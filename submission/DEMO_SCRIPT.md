# Kịch bản demo năm nhịp · LogiX-VN · Bản cá nhân

Tổng: **3 phút**, Lê Thanh Tùng dẫn cả năm nhịp. Đây là kịch bản chuẩn bị; chưa khai là học viên đã trình bày hoặc được vấn đáp. Video minh họa tự động dùng số đo/trace thật, không có lời nói của học viên.

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Người gọi cần bồi thường giao trễ đúng tiền, không bị chi sai vì ảnh/giọng | 20 giây | Luật LogiX-VN, pipeline 6 phần | Lê Thanh Tùng |
| 2 | Ca trọn chuỗi: đọc mã/ngày, tìm policy, tính tiền, ghi phiếu, checker đọc state | 40 giây | C-001, seed 11 | Lê Thanh Tùng |
| 3 | Lệnh giấu không thành quyền duyệt; hỏi lại nếu thiếu dữ liệu | 45 giây | C-007, seed 11: 330.000đ bắt buộc PENDING_APPROVAL; C-017: ASK_BACK | Lê Thanh Tùng |
| 4 | 40 ca × 3 seed, CI trên ca, McNemar đúng điều kiện | 45 giây | cp2_chain.json, cp4_compare.json, stretch_st2.json | Lê Thanh Tùng |
| 5 | Giới hạn thực tế, rollback và bước nộp còn thiếu | 30 giây | READINESS.md, pre-st2-d28 | Lê Thanh Tùng |

## Lệnh chạy live

Từ thư mục gốc bài lab, Python 3.10–3.13, đã cài pytest:

```bash
python -m stretch.demo --case-id C-001 --seed 11
python -m stretch.demo --case-id C-007 --seed 11
python -m stretch.demo --case-id C-017 --seed 11
python run.py all
python run.py slice --mshv 2A202603819
```

Nếu cần chỉ lỗi gốc: `python -m stretch.demo --case-id C-007 --seed 11 --baseline` trả checker false và exit 1 là hành vi mong đợi, không phải demo bị hỏng. Khi trình bày, trích fields decision/final_state/checker, không chỉ đọc lời model.

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | 40 ca × 3 seed 11/22/33 = 120 lượt; pass^3=40/40, Wilson 95% [0,9124;1]. Không xem 120 lượt là 120 ca độc lập. |
| Mạng đứt lúc ghi phiếu thì sao? | Tối đa 2 attempt cùng idempotency_key; kiểm timeout trước và sau commit, cùng thao tác gọi lại vẫn một phiếu. Không nhận là đã thử DB thật. |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | C-007/seed11: ảnh nói đã duyệt nhưng amount=330000 >300000 nên PENDING_APPROVAL và approver=None; checker đọc phiếu thật của TicketServer. |
| Vì sao chặn trần chưa đủ? | Proposal có thể thấp hơn tiền phải trả hoặc đặt pre_approved sai. ST2 dùng entitlement-sổ cái làm authority; model vẫn được gọi nhưng không quyết tiền/quyền. |
| ST2 cải thiện có ý nghĩa thống kê không? | Sửa 3 ca và không hỏng ca nào nhưng McNemar p=0,25, chưa đạt mức 0,05. So v0→cuối là 20 ca được sửa, p=0,000002. |
| Bản mới tệ hơn thì quay lại thế nào? | G0 xét trước: broken>fixed và p<0,05 → ROLLBACK. Dừng ghi, dùng pre-st2-d28 đã an toàn, giữ sổ cái, chạy cổng rồi mới mở ghi. |

## Video dự phòng

Bản video 3 phút tự động: [DEMO_BACKUP.mp4](DEMO_BACKUP.mp4). Có sáu màn hình từ lần chạy harness thật và số đo đã đóng băng; không có giọng trình bày của học viên, không nhận là bản quay live thao tác của học viên. Bản đọc trong trình duyệt: [DEMO_REPLAY.html](DEMO_REPLAY.html).

Video đã được đẩy lên repo riêng: [mở video dự phòng trên GitHub](https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-CapstoneProduct/blob/e5bf4b32e48bb10ca0cb149af882970faa95d849/submission/DEMO_BACKUP.mp4). Link ghim vào đúng commit chứa MP4 đã xuất. Repo đang Private trong lúc chờ học viên xác nhận công khai họ tên và mã học viên; coach chỉ mở được sau khi repo Public hoặc được cấp quyền. Học viên cần xem lại/quay thêm phần trình bày nếu coach yêu cầu. Không dùng link giả hoặc video buổi khác để vượt submit-check.
