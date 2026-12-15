# Bài nộp cá nhân · Day 28 · Lê Thanh Tùng

- **Họ tên:** Lê Thanh Tùng.
- **Mã học viên:** `2A202603819`.
- **Lớp:** L3B · Track 3 · Day 28 · Capstone Product.
- **Hình thức:** cá nhân, một học viên phụ trách P1–P5, có khai báo trợ giúp AI.
- **Repo Public:** https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct
- **Mốc bài nộp:** [tag nop-d28](https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct/tree/nop-d28).

## Hồ sơ để chấm

| Nội dung | Tệp / bằng chứng |
|---|---|
| Phân tích cá nhân | [INDIVIDUAL/2202603819.md](INDIVIDUAL/2202603819.md) |
| Báo cáo CP0–CP6 | [REPORT.md](REPORT.md) |
| Hồ sơ sẵn sàng, giới hạn và rollback | [READINESS.md](READINESS.md) |
| Mở rộng ST2 | [STRETCH.md](STRETCH.md), `results/stretch_st2.json` |
| Kịch bản năm nhịp | [DEMO_SCRIPT.md](DEMO_SCRIPT.md) |
| Video minh họa 3 phút | [MP4 tại tag bài nộp](https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct/blob/nop-d28/submission/DEMO_BACKUP.mp4) |
| Khai báo AI | [AI_USAGE.md](AI_USAGE.md) |
| Kết quả kiểm chứng | [validation/integrity.json](validation/integrity.json), [pytest](validation/pytest.txt), [máy chấm công khai](validation/public_evaluate.txt), [submit-check gốc](validation/submit_check.txt) |

Tên tệp cá nhân `2202603819.md` dùng đúng quy tắc bỏ ký tự không phải số của CLI đề; mã học viên thực là `2A202603819` và chữ số cuối 9 vẫn chọn lát cắt poison.

## Kết quả kỹ thuật

175 test đạt (141 test gốc +34 ca biên bổ sung); D=70/70 trên máy chấm công khai P1/P2. Slice cá nhân có 40 ca ×3 seed =120 lượt, 40/40 ca đạt đủ ba seed, Wilson 95% [0,9124;1]. Cổng kỹ thuật READY; FROZEN và manifest giữ nguyên. Đây không phải điểm bộ ẩn hoặc kết quả vấn đáp của coach.

Lát cắt cá nhân poison gồm C-007/C-011/C-027: pass^3 từ 0/3 lên 3/3. ST2 sửa thêm 3 ca với McNemar p=0,25, không diễn giải là có ý nghĩa thống kê ở ngưỡng 0,05.

## Thông tin dùng khi nộp

Nộp URL repo kèm SHA 40 ký tự của tag `nop-d28`. Đọc SHA chính xác bằng:

```bash
git rev-parse 'nop-d28^{commit}'
```

Nội dung mô tả có thể dùng:

> Em nộp bài thực hành cá nhân Day 28 – Capstone Product, Lê Thanh Tùng – 2A202603819. Repo có source, trace trước/sau, báo cáo CP0–CP6, phân tích lát cắt poison, phần mở rộng ST2, hồ sơ readiness và video minh họa. Em khai báo trợ giúp AI trong báo cáo cá nhân và AI_USAGE.md. Tag nop-d28 là mốc mã nguồn dùng để chấm bản cá nhân.

## Phạm vi cá nhân

Học viên yêu cầu chốt bài cá nhân, nên TEAM ghi đúng một thành viên. `run.py submit-check` gốc vẫn báo thiếu điều kiện nhóm ≥3 thành viên; tất cả mục hồ sơ khác đạt. Tag chốt bài không thay kết quả kiểm tra nhóm hoặc xác nhận của coach. Không thay checker, không thêm người giả và chưa thao tác nộp LMS.

Video dự phòng được tạo tự động từ dữ liệu/lượt chạy thật, không có giọng trình bày của học viên. Kịch bản và lệnh replay được cung cấp để học viên tự trình bày khi cần.
