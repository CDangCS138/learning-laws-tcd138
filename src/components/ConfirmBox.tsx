interface Props {
  message: string;
  confirmLabel?: string;
  danger?: boolean;
  onConfirm: () => void;
  onCancel: () => void;
}

/** Hộp xác nhận ngay trong ứng dụng (không dùng window.confirm). */
export default function ConfirmBox({ message, confirmLabel = 'Đồng ý', danger, onConfirm, onCancel }: Props) {
  return (
    <div className="overlay" role="dialog" aria-modal="true">
      <div className="dialog">
        <p>{message}</p>
        <div className="row end">
          <button className="btn" onClick={onCancel} autoFocus>
            Hủy
          </button>
          <button className={'btn ' + (danger ? 'danger' : 'primary')} onClick={onConfirm}>
            {confirmLabel}
          </button>
        </div>
      </div>
    </div>
  );
}
