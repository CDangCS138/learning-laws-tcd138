"""Thư viện dùng chung để thêm câu hỏi NĐ 259 vào chuong-01b-nd259.md.

append_items(path, part, prefix, items, seed, counts=None, keypoints=None, law=ND)
 - law: tên văn bản ghi ở đầu "source" (mặc định NĐ 259; Chương 2 dùng Luật Viên chức).
 - items: (level, article, src, question, correct, [nhiễu…], explanation)
   [nhiễu…] có 3 phương án sai, hoặc 6–8 (kho): 3 cái đầu vào options, phần còn lại vào "extraDistractors";
   app mỗi lần lấy ngẫu nhiên 3 phương án sai trong cả kho.
 - counts: dict chữ → số câu cần (nếu muốn cân bằng với phần đã có); mặc định chia đều.
 - Câu được xếp theo (part, thứ tự thêm) để giữ nguyên thứ tự điều trong phần.
"""
import json, random

ND = 'NĐ 259/2026/NĐ-CP'


def sequence(n, seed, counts=None, prev=()):
    if counts is None:
        base = (['A', 'B', 'C', 'D'] * ((n + 3) // 4))[:n]
    else:
        base = [k for k in 'ABCD' for _ in range(counts[k])]
        assert len(base) == n, (len(base), n)
    rnd = random.Random(seed)
    for _ in range(100000):
        seq = base[:]
        rnd.shuffle(seq)
        full = list(prev)[-2:] + seq
        if all(not (full[i] == full[i - 1] == full[i - 2]) for i in range(2, len(full))):
            return seq
    raise RuntimeError('không tìm được chuỗi đáp án')


def build(part, prefix, items, seed, counts=None, start=1, prev=(), law=ND):
    seq = sequence(len(items), seed, counts, prev)
    out = []
    for i, ((level, article, src, question, correct, distractors, expl), letter) in enumerate(zip(items, seq), start):
        assert len(distractors) >= 3, question
        texts = list(distractors[:3])
        texts.insert('ABCD'.index(letter), correct)
        norm = [t.strip().lower() for t in [correct, *distractors]]
        assert len(set(norm)) == len(norm), f'phương án trùng: {question}'
        q = {
            'id': f'{prefix}-q{i:03d}',
            'question': question,
            'options': [{'id': k, 'text': t} for k, t in zip('ABCD', texts)],
            'correctAnswer': letter,
        }
        if len(distractors) > 3:
            q['extraDistractors'] = list(distractors[3:])
        out.append({
            **q,
            'explanation': expl,
            'source': f'{law}, {src}',
            'level': level,
            'part': part,
            'article': article,
        })
    return out


def append_items(path, part, prefix, items, seed, counts=None, keypoints=None, law=ND):
    c = json.load(open(path, encoding='utf-8'))
    existing = [q for q in c['questions'] if q.get('part') == part]
    start = len(existing) + 1
    prev = [q['correctAnswer'] for q in existing]
    new = build(part, prefix, items, seed, counts, start, prev, law)
    ids = {q['id'] for q in c['questions']}
    assert not any(q['id'] in ids for q in new), 'id trùng'
    texts = {q['question'] for q in c['questions']}
    assert not any(q['question'] in texts for q in new), 'câu hỏi trùng nội dung với câu đã có (chạy lại script?)'
    c['questions'].extend(new)
    c['questions'].sort(key=lambda q: q.get('part', 0))  # sort ổn định: giữ thứ tự trong phần
    if keypoints:
        c['keyPoints'].extend(keypoints)
    open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(c, ensure_ascii=False, indent=2) + '\n')
    letters = ''.join(q['correctAnswer'] for q in c['questions'] if q.get('part') == part)
    print(f'Phần {part}: +{len(items)} câu (tổng phần {len(existing)+len(items)}); tổng {len(c["questions"])}; '
          + ' '.join(f'{k}{letters.count(k)}' for k in 'ABCD'))


def lencheck(items, show_all=False):
    """In ra các câu vi phạm độ dài phương án (tính cả kho) và xác suất đáp án đúng là phương án dài nhất."""
    from math import comb
    longest = 0.0
    for i, it in enumerate(items, 1):
        correct, ds = it[4], it[5]
        L = [len(correct)] + [len(d) for d in ds]
        mx, mn = max(L), min(L)
        bad = mn < 0.7 * mx and mx - mn > 5
        p = comb(sum(l < L[0] for l in L[1:]), 3) / comb(len(ds), 3)
        longest += p
        if bad or show_all or p >= 0.5:
            print(f'#{i:02d} {"BAD " if bad else "    "}{"CL" if p >= 0.5 else "  "} p={p:.2f} lens={L}')
    print(f'đúng-dài-nhất (kỳ vọng): {longest:.1f} / {len(items)} = {100 * longest / len(items):.0f}%')
