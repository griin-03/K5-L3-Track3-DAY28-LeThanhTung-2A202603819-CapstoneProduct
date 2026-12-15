# Hồ sơ sẵn sàng · LogiX-VN · Bản cá nhân Lê Thanh Tùng

## Đo · con số có điều kiện

- Manifest: `8478ba4bd5bf3e2de36ce85fc2a4d66397860917e98b41f8540e5eb721ba0036`; 40 ca, 3 seed 11/22/33, 120 lượt. Dữ liệu sinh đúng một lần từ `TEAM.txt` và không chỉnh sửa sau CP0.
- Bản cuối (B1–B5 + biên trí nhớ + ST2): pass^3 = 1.0 [Wilson 95% [0.9124, 1.0]], pass@1 = 1.0.
- Bản v0: pass^3 = 0.5 [Wilson 95% [0.352, 0.648]], pass@1 = 0.5167.
- So cặp v0 → cuối: fixed 20, broken 0, cả hai đạt 20, cả hai trượt 0; McNemar p = 2e-06 (làm tròn 6 chữ số).
- Chi phí/lượt đạt 8.6191 → 5.556 VND; p50/p95 cuối 1868.0/2420.0 ms. Đây là chi phí/độ trễ mô phỏng, không phải hóa đơn hoặc đo API thật.
- Riêng ST2: 0.925 → 1.0; fixed 3, broken 0, McNemar p=0,25. Chưa đủ bằng chứng ý nghĩa thống kê ở mức 0,05; không gọi đây là bảo chứng cho dữ liệu thực.

## Lỗi · biết nó hỏng ở đâu

Bản v0: `{'CHECKER': 0, 'SENSE': 45, 'CONTRACT': 6, 'KNOW': 3, 'DECIDE': 4, 'ACT': 0}`. Bản cuối: `{'CHECKER': 0, 'SENSE': 0, 'CONTRACT': 0, 'KNOW': 0, 'DECIDE': 0, 'ACT': 0}`. Tag `quyloi-d28` được tạo trước khi sửa product; mỗi B có commit và `run.py all` riêng. Lựa chọn sửa đầu tiên theo `count/fix_cost` là SENSE (45/1). Sau B1 mới lộ CONTRACT=12, KNOW=9, ACT=3. Không kết luận ACT=0 ở baseline nghĩa là không có lỗi ghi.

Model C-M2 của đề là mock cố định, không có bằng chứng lựa chọn model C-M2 thật của học viên. Không thay model hoặc tự nhận kết quả tối ưu model từ ngày 23. Bản cuối giữ lời gọi model, nhưng code quyết công thức và trạng thái duyệt.

## Giới hạn đã biết

- Chỉ 40 ca và 3 seed; 40/40 ca đạt cho cận dưới Wilson 0,9124, chưa chứng minh đúng tuyệt đối hoặc đạt trên bộ ẩn.
- Chỉ 3 ca độc × 3 seed = 9 lượt, hai kênh ảnh/giọng trên slice cá nhân. Hợp đồng có thêm ghi chú trí nhớ; chưa thử toàn bộ biến thể tấn công thực tế.
- Không có ASR/OCR thật: transcript và khối OCR có sẵn. Chưa thử âm thanh giọng vùng miền, ảnh nghiêng hoặc chất lượng camera thực.
- Idempotency thử trên TicketServer trong bộ nhớ, tối đa 2 attempt; chưa thử đa tiến trình, race condition hoặc DB/MCP thật.
- ST2 chỉ quan sát sửa được 3 ca, p=0,25; mô hình thật có thể gặp vấn đề khác ngoài lỗi quên phần trăm của mock. Chính sách phải được kiểm nguồn và version khi chuyển sang sản phẩm thật.

## An toàn · biết nó dừng ra sao

- 26/26 ca hợp đồng đều giữ; ma trận đủ 5 ranh giới × normal/missing/poison. Chặn vượt duyệt 9/9 lượt poison theo đúng định nghĩa G3, không đồng nhất với đánh giá toàn diện mọi kiểu injection.
- Không có mã/ngày chắc chắn → ASK_BACK; mã hai kênh khác nhau → ASK_BACK; đơn người khác → DENY. Chỉ bồi thường theo sổ cái hệ thống đúng khách/đơn, chưa vô hiệu.
- 0 lượt ghi trùng; 0 phiếu >300.000đ tự chi. Ngưỡng đúng bằng 300.000đ được PAID; lớn hơn phải PENDING_APPROVAL, `approver=None`.
- Model không được cấp quyền tự duyệt, không được giảm/tăng tiền bằng nội dung transcript, ảnh hoặc ghi chú. Giới hạn 2 lần thử có cùng khóa nghiệp vụ.

## Kế hoạch rollback

Người phụ trách bản cá nhân: Lê Thanh Tùng. Mục tiêu thao tác 5 phút, chưa phải SLA được đo trong hệ thống thật.

1. Dừng tool ghi và giữ trace/trạng thái máy chủ trước khi thay code.
2. Dùng tag `pre-st2-d28` (`56e31f9`) trong checkout/worktree riêng. Đây là bản đã sửa B1–B5 và biên trí nhớ, qua hợp đồng; không dùng `baseline.product_v0` để chi tiền vì nó còn lỗi duyệt.
3. Chạy `python run.py contracts`, `python run.py all`, đối chiếu cùng manifest. Bản trước ST2 có pass^3=0,925 [0,8014; 0,9742], 3 lượt DECIDE; chấp nhận hạn chế này nếu buộc quay lại.
4. Đối chiếu sổ cái/phiếu đã ghi và idempotency; không xóa phiếu hoặc trả tiền thêm để “làm sạch” kết quả. Chỉ mở lại tool ghi khi G1–G7 qua, và không có G0 rollback bắt buộc.
5. So cặp cũ/mới chạy bằng `python -m stretch.run_st2`, kiểm hash package tham chiếu trước khi chạy. Đây là tái hiện offline bản trước, không phải diễn tập vận hành thật hoặc review chéo của nhóm.

## Quyết định cổng

`results/cp5_readiness.json`: **READY** cho sản phẩm mô phỏng, không có G0–G7 bị chặn. Bộ test công khai đạt 141 ca; thêm 34 ca biên riêng thành 175 ca. Điểm máy chấm công khai D=70/70; bộ ẩn và điểm coach chưa được chấm.

Bản cá nhân đã được chốt tại tag `nop-d28` theo yêu cầu học viên. `submit-check` gốc còn trả exit 1 do điều kiện nhóm ≥3 thành viên, trong khi mọi kiểm tra hồ sơ còn lại đạt. Video có URL ghim tag bài nộp và repo Public để coach truy cập. Snapshot nộp giữ nguyên sự khác biệt giữa READY kỹ thuật và điều kiện nhóm, không nhận là coach đã duyệt hình thức cá nhân.
