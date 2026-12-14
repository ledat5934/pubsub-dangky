# Pub/Sub - thông báo đăng ký môn

Python + RabbitMQ (pika). Đăng ký gửi vào exchange fanout `dang-ky`, mỗi chương trình nhận có queue riêng.

```
docker run -d --name rabbit -p 5672:5672 -p 15672:15672 rabbitmq:4-management
pip install pika
python email_sv.py
python hoc_phi.py
python tkb.py
python dang_ky.py SV001 INT3105 3
```

`MODE=shared`: dùng chung 1 queue, `MODE=temp`: queue tạm, `MODE=noidem`: học phí không chống trùng.

## 1. Đăng ký 1 môn, cả 3 có nhận được không?

Có. Exchange fanout chép thông báo vào cả 3 queue nên cả 3 đều nhận.

![](screenshots/q1.png)

## 2. Cả 3 cùng đọc một hàng đợi?

Mỗi thông báo chỉ đến 1 chương trình (chia lần lượt). Một queue chỉ giao mỗi message cho một consumer, nhận xong là xoá, nên các bên còn lại không nhận được.

![](screenshots/q2.png)

## 3. Tắt Học phí, đăng ký 5 môn rồi bật lại?

Với queue tạm thì mất cả 5, vì tắt chương trình là queue bị xoá, lúc gửi không có queue nào của Học phí.

Sửa: dùng queue có tên cố định, durable, message persistent, ack thủ công. Queue vẫn giữ 5 message khi Học phí tắt, bật lại nhận đủ 5.

![](screenshots/q3_sai_queue_tam.png)
![](screenshots/q3_webui_hocphi_dang_tat.png)
![](screenshots/q3_dung_queue_durable.png)

## 4. Thêm Thống kê sĩ số có phải sửa Đăng ký không?

Không. Chỉ chạy thêm `thong_ke.py`, nó tạo queue riêng và bind vào exchange. `dang_ky.py` không đổi.

![](screenshots/q4.png)

## 5. Thông báo gửi 2 lần, học phí có bị cộng 2 lần?

Nếu không xử lý thì có. Sửa: Học phí lưu các `message_id` đã xử lý, gặp lại id cũ thì bỏ qua.

![](screenshots/q5_sai_khong_chong_trung.png)
![](screenshots/q5_dung_idempotent.png)
