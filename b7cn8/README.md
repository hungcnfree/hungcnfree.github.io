# Bài giảng E-learning: Công nghệ 8 — Bài 7: Truyền và biến đổi chuyển động

Bài giảng điện tử HTML5 tĩnh (không cần build step, chạy được trực tiếp qua `file://` hoặc trên GitHub Pages), tổng hợp nội dung cốt lõi SGK Kết nối tri thức với cuộc sống (đã hiệu đính công thức tỉ số truyền và đối chiếu cơ cấu máy khâu đạp chân) kết hợp với **Phiếu học tập tương tác 16:9**.

## Cách mở và trình chiếu
- **Trên máy tính / TV lớp học:** Nhấp đúp tệp `index.html`, bấm phím **F11** (hoặc nút Toàn màn hình ở thanh dưới) để trình chiếu 16:9. Điều khiển bằng phím `←` `→` `Space` `Home` `End`, hoặc `Esc` để đóng bảng/mục lục.
- **Trên điện thoại:** Mở `index.html` bằng Chrome/Safari (hoặc đưa lên GitHub Pages), hỗ trợ vuốt ngang để chuyển slide.
- **Làm Phiếu học tập tương tác & gửi ảnh Zalo:** Tại **Slide 12**, bấm nút **Mở Phiếu học tập tương tác (Thang 10 & Gửi Zalo)** hoặc mở trực tiếp `phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html`.

## Cấu trúc thư mục
- `index.html`: Toàn bộ giao diện 13 slide, mô phỏng SVG tương tác, hiệu ứng phản hồi và trình phát âm thanh mượt (`fade 0.5s`).
- `assets/img/`: Hình ảnh SGK và minh hoạ thực tế (kèm `credits.json` ghi nguồn Wikimedia Commons).
- `assets/audio/`: 13 file thoại hướng dẫn (`s01.mp3` – `s13.mp3`) và 4 clip phản hồi (`ok1.mp3`, `ok2.mp3`, `bad1.mp3`, `bad2.mp3`) tạo bằng CIT Voice Studio.
- `phieu-tuong-tac/`: Phiếu học tập tương tác 16:9 tự chấm thang điểm 10 và xuất ảnh PNG gửi Zalo.

## Hướng dẫn giáo viên tự chỉnh sửa
1. **Đổi chữ / câu hỏi / số liệu:** Mở `index.html` bằng trình soạn thảo (VS Code / Notepad++), tìm `<section class="slide" data-slide="...">` tương ứng và sửa nội dung HTML.
2. **Đổi ảnh:** Thay tệp ảnh cùng tên trong `assets/img/` (giữ kích thước rộng ≤ 1200px để tải nhanh).
3. **Đổi lời đọc:** Tạo file `.mp3` mới bằng CIT Voice Studio và ghi đè vào `assets/audio/s01.mp3` ... `s13.mp3`.

## Đưa lên GitHub Pages
```bash
git init
git add .
git commit -m "Publish CN8 Bai 7 E-learning"
git branch -M main
git remote add origin https://github.com/<tai-khoan>/b7cn8.git
git push -u origin main
```
Sau đó vào **Settings → Pages → Branch: `main` / `(root)` → Save**.

---
© 2026 Thầy Nông Văn Hùng & Cộng đồng AI Giáo dục Đồng Nai.
Biểu tượng giao diện dùng [Phosphor Icons](https://github.com/phosphor-icons/core) (giấy phép MIT). Ảnh minh hoạ Wikimedia Commons ghi nguồn trong `assets/img/credits.json` và `phieu-tuong-tac/assets/credits.json`.
