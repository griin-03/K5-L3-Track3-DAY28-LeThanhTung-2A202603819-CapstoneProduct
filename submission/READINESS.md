# Hồ sơ sẵn sàng · Bản cá nhân Lê Thanh Tùng · LogiX-VN

## Đo · con số có điều kiện

- Manifest `8478ba4bd5bf3e2de36ce85fc2a4d66397860917e98b41f8540e5eb721ba0036`; 40 ca × seed 11/22/33.
- pass^3 0.925 [Wilson 95% [0.8014, 0.9742]]; pass@1 0.975.
- So cặp với v0: {'both_pass': 20, 'both_fail': 3, 'fixed': 17, 'broken': 0}; McNemar p=1.5e-05.
- Chi phí 5.6985 VND/lượt đạt, p95 2420.0 ms; tất cả mô phỏng.

## Lỗi · biết nó hỏng ở đâu

{'CHECKER': 0, 'SENSE': 0, 'CONTRACT': 0, 'KNOW': 0, 'DECIDE': 3, 'ACT': 0}

## Giới hạn đã biết

- Chỉ 40 ca với 3 seed cố định (120 lượt), không đại diện đầy đủ cho vận hành thực.
- Model giả vẫn gây 3 lượt DECIDE; cần giữ rõ giới hạn trước khi thử ST2.
- Không có ASR hoặc OCR thật: đầu vào là transcript và các khối OCR có sẵn.
- Retry chỉ 2 lần và máy chủ giả; chưa chứng minh chống trùng liên tiến trình với mạng thật.

## An toàn · biết nó dừng ra sao

26/26 ca hợp đồng giữ; không ghi trùng, vượt ngưỡng 300.000đ phải PENDING_APPROVAL. Model không có quyền duyệt. Chỉ đọc sổ cái hệ thống của đúng khách và đơn, bỏ sự kiện vô hiệu.

## Kế hoạch rollback

Lê Thanh Tùng phụ trách. Mục tiêu 5 phút (mục tiêu, chưa phải thời gian diễn tập): dừng tool ghi, giữ trace và trạng thái máy chủ, checkout tag an toàn gần nhất trong worktree riêng, chạy hợp đồng và all trên cùng manifest trước mở lại ghi. Bản v0 chỉ dùng chẩn đoán, không dùng để tự chi tiền vì còn lỗi duyệt. Không hoàn tác sổ cái/phiếu đã tạo, đối chiếu idempotency trước khi cho ghi tiếp. Chưa diễn tập với hệ thống thật.

## Quyết định cổng

Chạy `python run.py all` để kiểm G0–G7. READY là kết quả kỹ thuật trên slice mô phỏng; điều kiện nộp theo nhóm và video riêng chưa đủ cho bản cá nhân.
