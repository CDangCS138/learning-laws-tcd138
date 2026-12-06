import { useMemo, useState } from 'react';
import ErrorScreen from './components/ErrorScreen';
import Sidebar from './components/Sidebar';
import ChapterPage from './pages/ChapterPage';
import EssaysPage from './pages/EssaysPage';
import ExamPage from './pages/ExamPage';
import HomePage from './pages/HomePage';
import QuizPage from './pages/QuizPage';
import RoadmapPage from './pages/RoadmapPage';
import WrongPage from './pages/WrongPage';
import type { Route } from './types';
import { loadAppData } from './utils/loadData';
import { KEYS, readStored, useStored, writeStored } from './utils/storage';

const data = loadAppData();

export default function App() {
  const [route, setRoute] = useState<Route>(() => {
    // mở lại đúng trang đang xem (nếu chương còn tồn tại)
    const saved = readStored<Route | null>(KEYS.route, null);
    if (!saved || typeof saved.page !== 'string') return { page: 'home' };
    if ((saved.page === 'chapter' || saved.page === 'quiz') && !data.chapters.some((c) => c.id === saved.chapterId)) {
      return { page: 'home' };
    }
    return saved;
  });
  const [examKey, setExamKey] = useState(0); // bấm "Thi thử" lần nữa → về màn hình chọn đề
  const [wrongIds] = useStored<string[]>(KEYS.incorrect, []);

  const knownIds = useMemo(() => new Set(data.chapters.flatMap((c) => c.questions.map((q) => q.id))), []);
  const wrongCount = wrongIds.filter((id) => knownIds.has(id)).length;

  if (data.errors.length > 0) return <ErrorScreen errors={data.errors} />;

  function navigate(r: Route) {
    setRoute(r);
    writeStored(KEYS.route, r);
    if (r.page === 'exam') setExamKey((k) => k + 1);
    document.querySelector('.content')?.scrollTo(0, 0);
  }

  const chapter =
    route.page === 'chapter' || route.page === 'quiz' ? data.chapters.find((c) => c.id === route.chapterId) : undefined;

  let page;
  switch (route.page) {
    case 'chapter':
      page = chapter ? <ChapterPage chapter={chapter} onNavigate={navigate} /> : null;
      break;
    case 'quiz':
      page = chapter ? (
        <QuizPage key={`${chapter.id}-${route.page === 'quiz' ? route.part : ''}`} chapter={chapter} part={route.page === 'quiz' ? route.part : undefined} onNavigate={navigate} />
      ) : null;
      break;
    case 'wrong':
      page = <WrongPage chapters={data.chapters} onNavigate={navigate} />;
      break;
    case 'exam':
      page = (
        <ExamPage
          key={`${route.chapterId ?? ''}-${route.part ?? ''}-${examKey}`}
          chapters={data.chapters}
          presetChapterId={route.chapterId}
          presetPart={route.part}
        />
      );
      break;
    case 'essays':
      page = <EssaysPage chapters={data.chapters} essayId={route.essayId} onNavigate={navigate} />;
      break;
    case 'roadmap':
      page = <RoadmapPage roadmap={data.roadmap} />;
      break;
    default:
      page = <HomePage chapters={data.chapters} roadmap={data.roadmap} wrongCount={wrongCount} onNavigate={navigate} />;
  }

  return (
    <div className="layout">
      <Sidebar route={route} wrongCount={wrongCount} onNavigate={navigate} />
      <main className="content">{page}</main>
    </div>
  );
}
