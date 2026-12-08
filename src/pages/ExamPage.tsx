import { useEffect, useMemo, useRef, useState } from 'react';
import ConfirmBox from '../components/ConfirmBox';
import QuestionView from '../components/QuestionView';
import type { Chapter, OptionId, QuestionWithChapter } from '../types';
import {
	chapterLabel,
	formatTime,
	fromLayout,
	isTyping,
	keyToIndex,
	layoutOf,
	percent,
	prepare,
	questionsOf,
	shuffle,
	withChapter,
	type PreparedQuestion,
} from '../utils/quiz';
import { KEYS, markAnswer, readStored, removeStored, writeStored } from '../utils/storage';

interface Props {
	chapters: Chapter[];
	/** mở sẵn đề "Tổng hợp" cho một chương / một phần (từ trang chương) */
	presetChapterId?: string;
	presetPart?: number;
}

/** chương được chọn → 'all' (cả chương) hoặc số phần */
type Selection = Record<string, number | 'all'>;

interface ExamConfig {
	title: string;
	selection: Selection;
	count: number;
	minutes: number;
	passPercent: number;
	timer: boolean;
}

interface RunningExam {
	config: ExamConfig;
	items: PreparedQuestion[];
	requested: number;
	startedAt: number;
}

interface ExamResult {
	exam: RunningExam;
	answers: Record<string, OptionId>;
	usedSeconds: number;
	autoSubmitted: boolean;
}

/** Bài thi đang làm dở, lưu để khôi phục khi tải lại trang. Giờ hết hạn tính từ startedAt nên đồng hồ vẫn chạy khi vắng mặt. */
interface ExamSnapshot {
	config: ExamConfig;
	requested: number;
	startedAt: number;
	/** layout = layoutOf (bản mới); opts = id phương án theo thứ tự hiện (bản cũ) */
	items: { id: string; layout?: string; opts?: string[] }[];
	answers: Record<string, OptionId>;
	index: number;
}

function loadExam(chapters: Chapter[]): { exam: RunningExam; answers: Record<string, OptionId>; index: number } | null {
	const s = readStored<ExamSnapshot | null>(KEYS.exam, null);
	if (!s || !Array.isArray(s.items) || !s.config) return null;
	const byId = new Map(chapters.flatMap((c) => withChapter(c)).map((q) => [q.id, q]));
	const items: PreparedQuestion[] = [];
	for (const it of s.items) {
		const q = byId.get(it.id);
		if (!q) return null; // dữ liệu đã đổi → bỏ bài cũ
		const layout = it.layout ?? (it.opts ?? []).map((id) => `${id}${q.options.findIndex((o) => o.id === id)}`).join('');
		const item = fromLayout(q, layout);
		if (!item) return null;
		items.push(item);
	}
	if (items.length === 0) return null;
	return {
		exam: { config: s.config, items, requested: s.requested, startedAt: s.startedAt },
		answers: s.answers ?? {},
		index: Math.min(s.index ?? 0, items.length - 1),
	};
}

function saveExam(exam: RunningExam, answers: Record<string, OptionId>, index: number): void {
	const snap: ExamSnapshot = {
		config: exam.config,
		requested: exam.requested,
		startedAt: exam.startedAt,
		items: exam.items.map((it) => ({ id: it.question.id, layout: layoutOf(it) })),
		answers,
		index,
	};
	writeStored(KEYS.exam, snap);
}

function poolOf(chapters: Chapter[], selection: Selection): QuestionWithChapter[] {
	return chapters
		.filter((c) => selection[c.id] !== undefined)
		.flatMap((c) => {
			const sel = selection[c.id];
			return withChapter(c, questionsOf(c, sel === 'all' ? undefined : sel));
		});
}

export default function ExamPage({ chapters, presetChapterId, presetPart }: Props) {
	const [resumed] = useState(() => loadExam(chapters));
	const [running, setRunning] = useState<RunningExam | null>(resumed?.exam ?? null);
	const [result, setResult] = useState<ExamResult | null>(null);

	function start(config: ExamConfig) {
		const picked = shuffle(poolOf(chapters, config.selection)).slice(0, config.count);
		setResult(null);
		const exam: RunningExam = { config, items: prepare(picked), requested: config.count, startedAt: Date.now() };
		saveExam(exam, {}, 0);
		setRunning(exam);
	}

	function submit(answers: Record<string, OptionId>, autoSubmitted: boolean) {
		if (!running) return;
		removeStored(KEYS.exam);
		for (const it of running.items) {
			if (answers[it.question.id] !== it.question.correctAnswer) markAnswer(it.question.id, false, false);
		}
		setResult({
			exam: running,
			answers,
			usedSeconds: Math.round((Date.now() - running.startedAt) / 1000),
			autoSubmitted,
		});
		setRunning(null);
	}

	if (result) return <ExamResultView result={result} onAgain={() => setResult(null)} />;
	if (running) return <ExamRunner exam={running} onSubmit={submit} initialAnswers={resumed?.exam === running ? resumed.answers : undefined} initialIndex={resumed?.exam === running ? resumed.index : 0} />;
	return <ExamSetup chapters={chapters} presetChapterId={presetChapterId} presetPart={presetPart} onStart={start} />;
}

/* ───────────── Chọn đề ───────────── */

function ExamSetup({
	chapters,
	presetChapterId,
	presetPart,
	onStart,
}: {
	chapters: Chapter[];
	presetChapterId?: string;
	presetPart?: number;
	onStart: (c: ExamConfig) => void;
}) {
	const withQuestions = chapters.filter((c) => c.questions.length > 0);
	const round1 = withQuestions.filter((c) => c.round === 'Vòng 1');
	const round1Label = `Vòng 1 (Chương ${round1.map((c) => chapterLabel(c.order)).join(', ')})`;
	const preset = withQuestions.find((c) => c.id === presetChapterId);

	const [mode, setMode] = useState<'vong1' | 'custom'>(preset ? 'custom' : 'vong1');
	const [selection, setSelection] = useState<Selection>(() =>
		preset
			? { [preset.id]: presetPart ?? 'all' }
			: Object.fromEntries(withQuestions.map((c) => [c.id, 'all' as const])),
	);
	const presetCount = preset ? Math.min(60, poolOf(chapters, selection).length) : 60;
	const [count, setCount] = useState(presetCount);
	const [minutes, setMinutes] = useState(presetCount); // mặc định 1 phút / câu như Vòng 1
	const [passPercent, setPassPercent] = useState(50);
	const [timer, setTimer] = useState(true);

	const activeSelection: Selection =
		mode === 'vong1' ? Object.fromEntries(round1.map((c) => [c.id, 'all' as const])) : selection;
	const wanted = mode === 'vong1' ? 60 : count;
	const available = poolOf(chapters, activeSelection).length;

	function toggle(id: string) {
		setSelection((s) => {
			const next = { ...s };
			if (next[id] === undefined) next[id] = 'all';
			else delete next[id];
			return next;
		});
	}

	function setPart(id: string, value: string) {
		setSelection((s) => ({ ...s, [id]: value === 'all' ? 'all' : Number(value) }));
	}

	function customTitle(): string {
		const ids = Object.keys(selection);
		if (ids.length !== 1) return 'Thi thử tổng hợp';
		const c = withQuestions.find((x) => x.id === ids[0]);
		if (!c) return 'Thi thử tổng hợp';
		const sel = selection[c.id];
		const part = sel === 'all' ? '' : ` — ${c.parts?.find((p) => p.part === sel)?.title ?? `Phần ${sel}`}`;
		return `Thi thử Chương ${chapterLabel(c.order)}${part}`;
	}

	function begin() {
		if (mode === 'vong1') {
			onStart({ title: `Thi thử ${round1Label}`, selection: activeSelection, count: 60, minutes: 60, passPercent: 50, timer });
		} else {
			onStart({
				title: customTitle(),
				selection,
				count: Math.max(1, count),
				minutes: Math.max(1, minutes),
				passPercent: Math.min(100, Math.max(0, passPercent)),
				timer,
			});
		}
	}

	return (
		<div>
			<h1>Thi thử</h1>
			<div className='card'>
				<label className='check'>
					<input type='radio' name='mode' checked={mode === 'vong1'} onChange={() => setMode('vong1')} />
					<span>
						<strong>{round1Label}</strong>: 60 câu / 60 phút / đạt từ 50%
					</span>
				</label>
				<label className='check'>
					<input type='radio' name='mode' checked={mode === 'custom'} onChange={() => setMode('custom')} />
					<span>
						<strong>Tổng hợp</strong> (tự chọn chương, phần)
					</span>
				</label>

				{mode === 'custom' && (
					<div className='sub-settings'>
						{withQuestions.map((c) => {
							const parts = (c.parts ?? []).filter((p) => questionsOf(c, p.part).length > 0);
							const sel = selection[c.id];
							return (
								<div key={c.id} className='row tight'>
									<label className='check'>
										<input type='checkbox' checked={sel !== undefined} onChange={() => toggle(c.id)} />
										Chương {chapterLabel(c.order)}: {c.title} ({questionsOf(c, sel === undefined || sel === 'all' ? undefined : sel).length} câu)
									</label>
									{sel !== undefined && parts.length > 0 && (
										<select value={String(sel)} onChange={(e) => setPart(c.id, e.target.value)}>
											<option value='all'>Tất cả các phần</option>
											{parts.map((p) => (
												<option key={p.part} value={p.part}>
													{p.title}
												</option>
											))}
										</select>
									)}
								</div>
							);
						})}
						<div className='row'>
							<label>
								Số câu <input type='number' min={1} value={count} onChange={(e) => setCount(Number(e.target.value))} />
							</label>
							<label>
								Thời gian (phút){' '}
								<input type='number' min={1} value={minutes} onChange={(e) => setMinutes(Number(e.target.value))} />
							</label>
							<label>
								Đạt từ (%){' '}
								<input
									type='number'
									min={0}
									max={100}
									value={passPercent}
									onChange={(e) => setPassPercent(Number(e.target.value))}
								/>
							</label>
						</div>
					</div>
				)}

				<label className='check'>
					<input type='checkbox' checked={timer} onChange={(e) => setTimer(e.target.checked)} />
					Bấm giờ (hết giờ tự nộp bài)
				</label>

				<p className='muted'>Ngân hàng câu hỏi đã chọn: {available} câu.</p>
				{available > 0 && available < wanted && (
					<p className='hint-box'>
						Ngân hàng chỉ có {available} câu (ít hơn {wanted} câu yêu cầu) — đề sẽ dùng tất cả {available} câu.
					</p>
				)}
				<button className='btn primary' disabled={available === 0} onClick={begin}>
					Bắt đầu làm bài
				</button>
			</div>
		</div>
	);
}

/* ───────────── Làm bài ───────────── */

function ExamRunner({
	exam,
	onSubmit,
	initialAnswers,
	initialIndex,
}: {
	exam: RunningExam;
	onSubmit: (answers: Record<string, OptionId>, auto: boolean) => void;
	initialAnswers?: Record<string, OptionId>;
	initialIndex: number;
}) {
	const { config, items } = exam;
	const [index, setIndex] = useState(initialIndex);
	const [answers, setAnswers] = useState<Record<string, OptionId>>(initialAnswers ?? {});
	const [confirm, setConfirm] = useState(false);
	const deadline = useRef(exam.startedAt + config.minutes * 60_000);
	const [remaining, setRemaining] = useState(config.minutes * 60);
	const answersRef = useRef(answers);
	answersRef.current = answers;
	const submitted = useRef(false);

	// lưu bài đang làm mỗi khi đổi đáp án / câu đang xem
	useEffect(() => {
		if (!submitted.current) saveExam(exam, answers, index);
	}, [answers, index]);

	function finish(auto: boolean) {
		if (submitted.current) return;
		submitted.current = true;
		onSubmit(answersRef.current, auto);
	}

	useEffect(() => {
		if (!config.timer) return;
		const t = setInterval(() => {
			const left = Math.round((deadline.current - Date.now()) / 1000);
			setRemaining(left);
			if (left <= 0) finish(true);
		}, 500);
		return () => clearInterval(t);
		// finish dùng ref nên không cần phụ thuộc
	}, [config.timer]);

	const item = items[index];

	function choose(id: OptionId) {
		setAnswers((a) => ({ ...a, [item.question.id]: id }));
	}

	useEffect(() => {
		const onKey = (e: KeyboardEvent) => {
			if (confirm || isTyping(e)) return;
			if (e.key === 'Enter') {
				e.preventDefault();
				if (index + 1 < items.length) setIndex(index + 1);
				else setConfirm(true);
				return;
			}
			const i = keyToIndex(e.key);
			if (i >= 0 && i < item.options.length) choose(item.options[i].id);
		};
		window.addEventListener('keydown', onKey);
		return () => window.removeEventListener('keydown', onKey);
	});

	const unanswered = items.filter((it) => !answers[it.question.id]).length;

	return (
		<div>
			<div className='exam-header'>
				<h1>{config.title}</h1>
				{config.timer && (
					<div className={'timer' + (remaining <= 300 ? ' urgent' : '')}>Còn lại: {formatTime(remaining)}</div>
				)}
			</div>
			{items.length < exam.requested && (
				<p className='hint-box'>
					Ngân hàng chỉ có {items.length} câu nên đề gồm {items.length}/{exam.requested} câu.
				</p>
			)}
			<div className='exam-layout'>
				<div className='card'>
					<QuestionView
						item={item}
						number={index + 1}
						selected={answers[item.question.id] ?? null}
						revealed={false}
						onSelect={choose}
					/>
					<div className='row space-between'>
						<button className='btn' disabled={index === 0} onClick={() => setIndex(index - 1)}>
							← Câu trước
						</button>
						<span className='hint'>1–4 / A–D chọn · Enter sang câu tiếp</span>
						{index + 1 < items.length ? (
							<button className='btn primary' onClick={() => setIndex(index + 1)}>
								Câu tiếp →
							</button>
						) : (
							<button className='btn primary' onClick={() => setConfirm(true)}>
								Nộp bài
							</button>
						)}
					</div>
				</div>
				<aside className='card nav-panel'>
					<div className='muted small'>
						Đã làm {items.length - unanswered}/{items.length} · Ô viền đỏ: chưa làm
					</div>
					<div className='nav-grid'>
						{items.map((it, i) => (
							<button
								key={it.question.id}
								className={'nav-cell' + (i === index ? ' current' : '') + (answers[it.question.id] ? ' done' : ' todo')}
								onClick={() => setIndex(i)}
							>
								{i + 1}
							</button>
						))}
					</div>
					<button className='btn primary full' onClick={() => setConfirm(true)}>
						Nộp bài
					</button>
				</aside>
			</div>
			{confirm && (
				<ConfirmBox
					message={
						unanswered > 0
							? `Còn ${unanswered} câu chưa làm. Bạn vẫn muốn nộp bài?`
							: 'Bạn đã làm hết các câu. Nộp bài?'
					}
					confirmLabel='Nộp bài'
					onCancel={() => setConfirm(false)}
					onConfirm={() => finish(false)}
				/>
			)}
		</div>
	);
}

/* ───────────── Kết quả ───────────── */

function ExamResultView({ result, onAgain }: { result: ExamResult; onAgain: () => void }) {
	const { exam, answers } = result;
	const [onlyWrong, setOnlyWrong] = useState(false);
	const correct = exam.items.filter((it) => answers[it.question.id] === it.question.correctAnswer).length;
	const total = exam.items.length;
	const p = percent(correct, total);
	const passed = total > 0 && (correct / total) * 100 >= exam.config.passPercent;
	const shown = useMemo(
		() =>
			exam.items
				.map((it, i) => ({ it, i }))
				.filter(({ it }) => !onlyWrong || answers[it.question.id] !== it.question.correctAnswer),
		[exam.items, answers, onlyWrong],
	);

	return (
		<div>
			<h1>Kết quả: {exam.config.title}</h1>
			<div className='card result'>
				<p className='big'>
					{correct}/{total} câu đúng — {p}%
				</p>
				<p className={passed ? 'text-ok big' : 'text-bad big'}>
					{passed ? 'ĐẠT' : 'CHƯA ĐẠT'} (ngưỡng {exam.config.passPercent}%)
				</p>
				<p className='muted'>
					Thời gian làm bài: {formatTime(result.usedSeconds)}
					{result.autoSubmitted && ' · Hết giờ, bài được tự động nộp'}
					{total < exam.requested && ` · Đề chỉ có ${total}/${exam.requested} câu do ngân hàng chưa đủ`}
				</p>
				<p className='muted small'>Các câu sai / chưa làm đã được thêm vào mục "Ôn câu sai".</p>
				<div className='row'>
					<button className='btn primary' onClick={onAgain}>
						Làm đề khác
					</button>
					<label className='check'>
						<input type='checkbox' checked={onlyWrong} onChange={(e) => setOnlyWrong(e.target.checked)} />
						Chỉ xem câu sai / chưa làm
					</label>
				</div>
			</div>
			<h2>Xem lại toàn bộ bài</h2>
			{shown.map(({ it, i }) => (
				<div className='card' key={it.question.id}>
					<QuestionView item={it} number={i + 1} selected={answers[it.question.id] ?? null} revealed showChapter />
				</div>
			))}
		</div>
	);
}
