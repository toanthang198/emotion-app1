# English Happy Adventure – V3.0

Ứng dụng học tiếng Anh ngoại tuyến dành cho học sinh lớp 1–5, viết bằng Python 3.12 và Kivy 2.3.1. Nâng cấp từ V2.0: 500 từ/cụm từ, 50 chủ đề, 500 thẻ hình, 550 âm thanh, 300 hoạt động học tập và 5 thử thách tổng hợp.

## Chạy trên Windows
1. Giải nén toàn bộ ZIP, không chạy từ trong ZIP.
2. Cài Python 3.12 từ https://www.python.org/downloads/ (chọn Add Python to PATH nếu có).
3. Mở thư mục EnglishHappy_Adventure, nhấn đúp `run_windows.bat`. Lần đầu cần Internet để tải Kivy.
4. Hoặc mở CMD trong thư mục chứa main.py và chạy lần lượt:

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

Sau khi cài thư viện, chạy `python main.py` trong môi trường đã kích hoạt, không cần mạng để học.

## Hành trình
- Lớp 1: Đảo Cầu Vồng; lớp 2: Làng Hạnh Phúc; lớp 3: Vương quốc Kỳ Thú; lớp 4: Thành phố Khám Phá; lớp 5: Hành tinh Tương Lai.
- Mỗi lớp có 10 chặng, mở chặng đầu ngay lập tức. Chọn lớp tự do, không cần hoàn thành lớp trước.
- Mở chặng tiếp theo: xem hết 10 thẻ từ và đạt ít nhất 2 sao (5/10 câu đúng ngay lần đầu) ở **Chọn nghĩa** hoặc **Luyện nghe** của chặng hiện tại.
- Mỗi chặng còn có ghép chữ, đọc hiểu và mẫu câu. Kho từ vựng tự do không bị khóa, nhưng xem qua kho từ không được tính là hoàn thành nhiệm vụ thẻ từ.
- Sau 3, 6, 10 chặng nhận huy hiệu. Vượt hết 10 chặng mở thử thách kho báu (5 câu nghe, 5 câu chọn nghĩa). Đạt ít nhất 5/10 câu đúng lần đầu để nhận huy chương của vùng đất. Có thể thử lại, không mất sao hay bị giới hạn lượt.
- 20 huy hiệu, tối đa 900 sao học tập + 15 sao thử thách. Không có tiền thật, quảng cáo, tài khoản, bảng xếp hạng hay thu thập dữ liệu.
- Tiến độ lưu trên thiết bị trong `progress_v3.json` và `adventure_review_v3.json` tại thư mục `App.user_data_dir` của Kivy. Nếu `progress_v2.json` có trong cùng thư mục dữ liệu, phiên bản mới sao chép một lần, không ghi đè V2. Nếu hai phiên bản dùng thư mục dữ liệu khác nhau, hãy sao lưu và chép file tiến độ V2 vào thư mục dữ liệu V3 trước khi mở ứng dụng lần đầu (hoặc trước khi phát sinh progress_v3.json). Không xóa dữ liệu cũ.

## Đóng gói Android
Từ Ubuntu/WSL2 có Buildozer, JDK và các phụ thuộc Android đã được thiết lập theo hướng dẫn chính thức https://buildozer.readthedocs.io/ :

```bash
cd /duong/dan/EnglishHappy_Adventure
buildozer android debug
```

APK nằm ở `bin/` nếu đóng gói thành công. Trên WSL nên đặt dự án trong hệ thống tệp Linux. Mã nguồn dùng cùng package ID như V2; việc cài đè APK phụ thuộc khóa ký tương thích. Chưa thử build APK hoặc chạy trên Android tại môi trường tạo dự án.

## Cấu trúc mã nguồn
- `main.py`: màn hình phiêu lưu, bản đồ, thử thách, huy hiệu.
- `adventure.py`: tên vùng đất, lời kể, luật mở khóa, tạo câu ôn tập.
- `core_ui.py`: giao diện bài học Kivy giữ lại từ V2, có thể sửa màu, cỡ chữ.
- `content.py`: dữ liệu và luật chấm điểm.
- `lessons.txt`, `grammar.txt`: nội dung; `vocabulary/`: danh sách từ theo lớp.
- `assets/`: hình ảnh, âm thanh và 23 đồ họa phiêu lưu mới.
- `make_adventure_art.py`: mã vẽ đồ họa mới (Pillow, chỉ dùng để phát triển).
- `buildozer.spec`, `run_windows.bat`: cấu hình và khởi động.

## Kiểm tra
```bash
python -m pip install Pillow
python -m unittest -v test_content test_adventure
python -m py_compile main.py core_ui.py content.py adventure.py
```
Kết quả: 10 bài kiểm thử tự động đạt tại môi trường tạo dự án. Chưa chạy giao diện thực tế do chưa có Kivy, chưa kiểm tra APK. Nội dung học tự biên soạn, chưa đối chiếu toàn bộ SGK, chưa có nhận dạng/chấm phát âm. Thẻ từ và âm thanh kế thừa V2.0; hình phiêu lưu là đồ họa vector tự vẽ, không phải tranh hoạt hình 3D. Tài liệu cấp phép tài nguyên kế thừa xem ASSET_CREDITS.txt.
