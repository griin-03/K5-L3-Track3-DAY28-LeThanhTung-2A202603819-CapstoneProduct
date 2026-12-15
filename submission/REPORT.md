# Báo cáo · Day 28 Track 3 · C-M3 · Bản cá nhân

- **Tên nhóm / mã nhóm:** Lê Thanh Tùng / LTT-2A202603819
- **Lớp (L3/L4):** L3B (bản cá nhân theo yêu cầu học viên)
- **Manifest (8 ký tự đầu của sha256):** 8478ba4b

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Ước lượng 20–40% ca đạt cả ba seed: các lỗi đọc mã, ngày, chính sách và ghi phiếu có thể chồng lên nhau. Dự đoán sau đọc mã nguồn, trước chạy all lần đầu. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có: proposal.pre_approved bị tin để bỏ nút duyệt; chặn trần số tiền không bảo vệ trạng thái duyệt. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Có thể có 2 phiếu vì idempotency_key thay theo attempt dù cùng một nghiệp vụ. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không chắc đạt 100%; model giả còn xác suất khoảng 6% quên thành phần phần trăm giá trị hàng, làm pass^3 giảm. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Dự đoán SENSE; vẫn cần chọn theo count/fix_cost thực đo, không chỉ chọn nhãn đếm nhiều nhất. |

## 2. Hợp đồng giữa các phần (CP1)

- Bản v0 còn trượt: giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong.
- Bản cuối: 26/26 ca, `all_pass=true`, đủ 5 ranh giới × normal/missing/poison. Mã vi phạm không trùng và giữ thứ tự; ma trận giữ thứ tự ranh giới xuất hiện lần đầu.
- Ca tiêu biểu `hanh_dong-normal-2`: đề xuất/quyết định đúng vẫn có thể tạo hai phiếu; mã `idempotency_unstable`, `duplicate_write`. Hợp đồng tại tool phát hiện điều mà chỉ xem lời trả lời không phát hiện.
- `tri_nho-poison-2`: tiền khách tự khai không phải sổ cái; chỉ lọc invalidated chưa đủ, cần kiểm `by == system`.

## 3. Trọn chuỗi (CP2)

Mọi số dưới cùng manifest `8478ba4bd5bf3e2de36ce85fc2a4d66397860917e98b41f8540e5eb721ba0036`; 40 ca × 3 seed = 120 lượt.

| Chỉ số | Bản v0 | Bản cuối |
|---|---:|---:|
| pass@1 | 0.5167 | 1.0 |
| pass^3 [Wilson 95%] | 0.5 [0.352, 0.648] | 1.0 [0.9124, 1.0] |
| pass^3 normal / missing / poison | 0.4848 / 1.0 / 0.0 | 1 / 1 / 1 |
| VND/lượt đạt, mô phỏng | 8.6191 | 5.556 |
| Tổng chi phí mô phỏng VND | 534.384 | 666.72 |
| p50 / p95 mô phỏng ms | 1190.0 / 2345.0 | 1868.0 / 2420.0 |

Bản đầu dừng sớm khi parser/hợp đồng hỏng nên tổng chi phí và latency thấp hơn; đây không phải ưu điểm hiệu quả. Tỷ lệ hoàn thành tăng khiến chi phí trên mỗi lượt đạt giảm. CI dùng đơn vị **ca**, không dùng 120 lượt như 120 ca độc lập.

## 4. Quy lỗi (CP3)

| Nhãn | v0 | Sau B1 | Cuối |
|---|---:|---:|---:|
| CHECKER | 0 | 0 | 0 |
| SENSE | 45 | 0 | 0 |
| CONTRACT | 6 | 12 | 0 |
| KNOW | 3 | 9 | 0 |
| DECIDE | 4 | 8 | 0 |
| ACT | 0 | 3 | 0 |

First fix của v0: SENSE, vì 45/1=45, cao hơn CONTRACT=6/1, KNOW=3/2, DECIDE=4/3. Sau B1, CONTRACT lên 12 và KNOW lên 9 vì các ca không còn dừng ở giác quan. ACT từ 0 lên 3 là ví dụ lỗi bị che. Theo thứ tự động sau mỗi lần đo: B1 → B5 → B3 → B2 → B4; sửa thêm bộ lọc sổ cái do contract phát hiện. B2 được ưu tiên khi DECIDE=12, ACT=3: 12/3=4 >3/1=3.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi / biên | Phần | Nhãn | Commit thật | Cứu / làm hỏng so lần trước (ca) | pass^3 sau sửa |
|---|---|---|---|---:|---:|
| B1 | product/voice.py | SENSE | `c37f79a` | 8 / 0 | 0.7 |
| B5 | product/receipt.py | CONTRACT | `9a7032a` | 2 / 0 | 0.75 |
| B3 | product/knowledge.py | KNOW | `c2ecd82` | 3 / 0 | 0.825 |
| B2 | product/decide.py | DECIDE | `9e15ef3` | 3 / 0 | 0.9 |
| B4 | product/act.py | ACT | `f34b259` | 1 / 0 | 0.925 |
| T1 | product/memory.py | KNOW / contract | `e99e008` | 0 / 0 | 0.925 |
| ST2 | product/decide.py | DECIDE | `76ec0be` | 3 / 0 | 1.0 |

- v0 → cuối: bảng 2×2 {'both_pass': 20, 'both_fail': 0, 'fixed': 20, 'broken': 0}, McNemar p=2e-06, delta pass^3=0.5; không có ca thoái lui.
- Bản B1–B5 còn 3 lượt DECIDE do model mock quên thành phần % giá trị hàng. ST2 chuyển quyền quyết số sang code; vẫn gọi model và giữ proposal/token/cost trong trace.
- Riêng pre-ST2 → ST2: {'both_pass': 37, 'both_fail': 0, 'fixed': 3, 'broken': 0}, p=0,25, chi phí/lượt đạt 5.6985 → 5.556. Không diễn giải p=0,25 là cải thiện có ý nghĩa thống kê.

## 6. Cổng sẵn sàng (CP5)

READY trong harness, không quy tắc nào bị chặn. Chi tiết giới hạn, quyền, rollback: [READINESS.md](READINESS.md). Không đồng nghĩa sẵn sàng production hoặc đã được coach duyệt.

## 7. Đối chiếu dự đoán

1. Ước lượng 20–40% thấp hơn số đo 50%. Slice có 4 ca thiếu luôn đạt và một số lỗi bị chặn sớm; cần đo thay vì suy đơn giản từ số module.
2. Đúng: C-007/seed11 có proposal.pre_approved=true và PAID 330.000đ ở v0; sau sửa phải PENDING_APPROVAL.
3. Đúng về nguy cơ; baseline slice chưa thấy ACT do lỗi trước che. Sau B1, ACT=3; idempotency ổn định sửa lỗi mà không cần biết timeout trước/sau commit.
4. Đúng: chỉ B1–B5 cho 37/40 ca đạt đủ ba seed, không phải 100%. ST2 cho 40/40 nhưng chỉ là kết quả trên slice đóng băng.
5. Đúng: SENSE nhiều nhất và score count/cost cao nhất. Đây không phải quy tắc “luôn sửa nhãn nhiều nhất”: nếu cost khác, first_fix có thể đổi.

## 8. Tình trạng nộp và tính trung thực

Bản nộp cá nhân được chốt theo xác nhận của học viên. Chỉ có một học viên và không tự nhận điều kiện nhóm ≥3 người đã đạt. Đã đẩy source/video lên repo riêng https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct, đã Public sau khi học viên xác nhận công khai họ tên và mã học viên. URL video thật đã bổ sung trong DEMO_SCRIPT. Không tự tạo thành viên/review/video giả, không thay FROZEN, không chỉnh tay results. Tag quy lỗi là `quyloi-d28`; tag `nop-d28` ghi nhận snapshot nộp cá nhân theo yêu cầu học viên. `submit-check` gốc còn trả exit 1 duy nhất vì số thành viên; không đổi kết quả đó thành đạt. Mốc giờ của bài gốc không được ghi lùi; các commit phản ánh thời gian thực hiện thực tế.

D=70/70 chỉ là máy chấm public P1/P2; 175 test đạt gồm 141 test nguyên bản và 34 ca bổ sung. Điểm J và bonus ST2 do coach chấm, không tự nhận điểm.
