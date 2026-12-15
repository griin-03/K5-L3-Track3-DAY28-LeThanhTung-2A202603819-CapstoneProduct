# Tái tạo video minh họa tự động

Bản MP4 3 phút không có giọng học viên: sáu màn hình 30 giây/màn, lấy số liệu từ results và chạy lại ca qua harness gốc. Không gọi đây là quay màn hình thao tác live của học viên.

Nguồn tùy chọn cho macOS: Python có PyMuPDF, font Arial hệ thống, Swift/AVFoundation có encoder H.264. Không là dependency của run.py all.

```bash
python stretch/video/build_frames.py /tmp/day28-video
swiftc -module-cache-path /tmp/day28-swift-cache stretch/video/encode.swift -o /tmp/day28-video/encode
/tmp/day28-video/encode /tmp/day28-video submission/DEMO_BACKUP.mp4
```

Đích MP4 phải chưa tồn tại khi AVAssetWriter chạy. Có thể thay đường dẫn đầu ra; không ghi đè video đã được học viên chỉnh sửa. Môi trường sandbox có thể cần cho phép encoder hệ thống. Video hiện có URL GitHub thật trong submission/DEMO_SCRIPT.md; repo đã Public để coach truy cập. Không thêm URL giả để vượt submit-check.
