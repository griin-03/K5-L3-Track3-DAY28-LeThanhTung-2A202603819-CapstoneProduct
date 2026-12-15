# ST2 · Code quyết số, model là tham khảo

Thực hiện sau CP1–CP5 READY (tag pre-st2-d28, commit 56e31f9). Không thực hiện ST1; không tự nhận bonus.

- Bản tham chiếu: `stretch/pre_st2/`, hash kiểm trước mỗi lần chạy và commit trong `source.json`.
- Bản mới: `product/decide.py` commit 76ec0be. `amount=int(cap)` từ entitlement/sổ cái đã kiểm, không lấy proposal.amount; model vẫn được gọi, proposal và cost/latency vẫn đi vào trace.
- Tái hiện: `python run.py all` rồi `python -m stretch.run_st2`.
- Cùng manifest 8478ba4bd5bf3e2de36ce85fc2a4d66397860917e98b41f8540e5eb721ba0036, 40 ca × 3 seed: pass@1 0.975 → 1.0; pass^3 0.925 → 1.0; DECIDE 3 → 0.
- Bảng cặp {'both_pass': 37, 'both_fail': 0, 'fixed': 3, 'broken': 0}; p=0,25. Không có bằng chứng đủ để kết luận ý nghĩa thống kê ở 0,05. Chi phí/lượt đạt 5.6985 → 5.556 VND mô phỏng; delta=-0,1425, tổng cost không đổi do vẫn gọi model.
- Model phù hợp diễn giải/nhận diện ý định trong giới hạn. Tiền, ngưỡng duyệt, ownership và công thức xác định nên nằm trong code. 34 test thêm ở `stretch/tests/test_edges.py` gồm model cố đề xuất 0/1/90 triệu và pre_approved=true, số tiền sát ngưỡng, ngày nhuận, sửa mã, timeout trước/sau commit.
- `results/stretch_st2.json` sinh bằng chương trình, không sửa tay.
