import type { Route } from '../types';
import ProgressFileBox from './ProgressFileBox';

interface Props {
  route: Route;
  wrongCount: number;
  onNavigate: (r: Route) => void;
}

const ITEMS: { page: Route['page']; label: string; icon: string }[] = [
  { page: 'home', label: 'Trang chủ', icon: '🏠' },
  { page: 'wrong', label: 'Ôn câu sai', icon: '🎯' },
  { page: 'exam', label: 'Thi thử', icon: '📝' },
  { page: 'essays', label: 'Tự luận & phỏng vấn', icon: '💬' },
  { page: 'roadmap', label: 'Lộ trình', icon: '🗺️' },
];

export default function Sidebar({ route, wrongCount, onNavigate }: Props) {
  const active = route.page === 'chapter' || route.page === 'quiz' ? 'home' : route.page;
  return (
    <nav className="sidebar">
      <div className="brand">
        Ôn thi viên chức
        <small>Quản trị công sở — THPT Võ Văn Kiệt</small>
      </div>
      {ITEMS.map((it) => (
        <button
          key={it.page}
          className={'nav-item' + (active === it.page ? ' active' : '')}
          onClick={() => onNavigate({ page: it.page } as Route)}
        >
          <span className="nav-icon" aria-hidden="true">
            {it.icon}
          </span>
          <span className="nav-label">{it.label}</span>
          {it.page === 'wrong' && wrongCount > 0 && <span className="badge">{wrongCount}</span>}
        </button>
      ))}
      <ProgressFileBox />
    </nav>
  );
}
