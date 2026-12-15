# Mở bài lab Day 28 · Lê Thanh Tùng

Repo đề bài: VinUni-AI20k/K5-L3L4-Track3-Day28-Capstone-Product, commit gốc `6555dc6`. Bản này làm cá nhân theo yêu cầu học viên, không sửa checker để bỏ quy định nhóm.

## Chạy lại

Cần Python **3.10–3.13**. Trên máy hiện tại có thể dùng Python 3.11 trong `../.venv/bin/python`; khi chuyển máy, tạo môi trường riêng:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py preflight
python run.py all
python run.py test
python -m pytest -q tests stretch/tests
python evaluate.py
python -m stretch.run_st2
python run.py slice --mshv 2A202603819
python run.py submit-check
```

**Không chạy lại gen-data hoặc chỉnh data/my_slice.** Dữ liệu đã sinh một lần và commit ở CP0. Không sửa FROZEN, không sửa tay results. `results/score_public.json` là đầu ra tạm bị gitignore theo đề.

## Nên đọc trước

1. [Báo cáo đầy đủ](REPORT.md), [hồ sơ sẵn sàng](READINESS.md).
2. [Phân tích cá nhân](INDIVIDUAL/2202603819.md), [khai báo AI](AI_USAGE.md).
3. [Kịch bản và lệnh demo](DEMO_SCRIPT.md), [video minh họa 3 phút](DEMO_BACKUP.mp4).
4. [ST2](STRETCH.md), `stretch/tests/test_edges.py`.

MSHV gốc `2A202603819`; CLI đề bài bỏ ký tự không phải số thành `2202603819` để tìm báo cáo. Lát cắt chữ số cuối 9 là poison.

## Tình trạng thật

- Kỹ thuật: 141 test gốc +34 test bổ sung đạt; public D=70/70, cổng kỹ thuật READY. Không tự nhận điểm bộ ẩn, điểm coach hay bonus.
- Hồ sơ được chốt theo yêu cầu nộp cá nhân. Checker gốc còn báo đúng một điều kiện nhóm ≥3 thành viên; báo cáo giữ kết quả này để coach đánh giá hình thức cá nhân.
- Video dự phòng có file cục bộ và URL GitHub ghim tag bài nộp trong DEMO_SCRIPT; repo đã Public để coach mở xem.
- Repo riêng: https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct. Source, video và tag đã push lên origin; upstream giữ nguyên repo đề. Repo đã Public sau xác nhận của học viên về công khai họ tên/mã học viên. Chưa nộp LMS.
- Tag `quyloi-d28` giữ baseline trước sửa, `pre-st2-d28` giữ bản an toàn trước mở rộng. Tag `nop-d28` chốt bản nộp cá nhân theo chỉ đạo của học viên; tag không đồng nghĩa checker nhóm đã đạt. Thông tin để nộp: [NOP_BAI.md](NOP_BAI.md).

Không dùng `git add .` tại thư mục VinAssess cha để tránh đưa hồ sơ cá nhân/PDF/CCCD vào repo lab. Bản lab là repository riêng, chỉ chứa mã giả lập và hồ sơ bài này.

## Bản ZIP bàn giao

ZIP có source cùng `HISTORY.bundle` để giữ lịch sử commit/tag, không chứa thư mục .git hoặc môi trường ảo. Muốn phục hồi repository từ bản ZIP, chạy `git clone HISTORY.bundle day28-restored` rồi vào thư mục mới. Sau khi clone bundle, đổi origin sang repo GitHub của học viên bằng `git remote set-url origin https://github.com/griin-03/K5-L3-Track3-DAY28-LeThanhTung-2A202603819-CapstoneProduct.git`. Repo đã Public để coach mở link.
