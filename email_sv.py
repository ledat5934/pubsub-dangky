from common import subscribe
subscribe("email", lambda m: print(f"[Email] Đã gửi email cho SV {m['ma_sv']}: đăng ký thành công môn {m['ma_mon']} (id={m['message_id'][:8]})"))
