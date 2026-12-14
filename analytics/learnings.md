# Analytics & QA Learnings — Studio Hoạt Hình Đất Sét (`ai-entertainment-studio`)

Tài liệu tích lũy bài học hiệu suất & kiểm duyệt chất lượng (Producer cập nhật từ phản hồi Founder; GrowthQA cập nhật hằng tuần theo số liệu kênh).

## Day 1 — Phản hồi trực tiếp từ Founder (2026-12-14)
Sau vòng sản xuất thử 2 tập đầu theo hướng 3D Neon v1.0 (`2026-12-14-neu-noi-doi-bi-tru-1-trieu` và `2026-12-14-cong-ty-chi-tuyen-nguoi-noi-that` — **tạm dừng, KHÔNG đăng công khai**), Founder chỉ ra 3 điểm phải sửa triệt để ngay từ Pilot mới:

1. **Hiệu ứng âm thanh & nhạc nền (CRITICAL):**
   - *Lỗi cũ:* Studio tự tổng hợp nhạc và SFX bằng sóng `np.sin()` / noise trong `build_episode.py` -> nghe giả, chói, thiếu cảm giác giải trí thật.
   - *Khắc phục vĩnh viễn:* CẤM tự chế SFX/BGM bằng NumPy. Đã chuẩn hóa bộ **Claymation Sitcom Sound Kit** gồm 5 BGM acoustic/ukulele/deadpan jazz + 15 SFX Foley thật tại `assets/audio/` (`assets/audio/MANIFEST.md`).
2. **Phụ đề bị lệch trái & chồng 2 lớp chữ (CRITICAL):**
   - *Lỗi cũ:* Bản 3D đặt `x = 493` (lệch trái 47 px); bản Claymation Pilot V1 vẽ đồng thời cả `subtitle` (thoại) lẫn `scene["card"]` (thẻ tóm tắt) xếp chồng nhau gây rối và che bối cảnh đất sét.
   - *Khắc phục vĩnh viễn:* **Chỉ giữ duy nhất 1 lớp phụ đề lời thoại** (bỏ hẳn `scene["card"]` xếp chồng, chỉ giữ chữ đạo cụ tự nhiên trong bối cảnh), khóa trục ngang `x = 540` (`W // 2`), rộng tối đa `740–760 px`, font tròn dày (Baloo 2), đáy hộp `y ≤ 1440 px` (cách đáy ≥ 25%). GrowthQA bắt buộc kiểm cả 1-layer text lẫn đối xứng tâm trên khung hình trích xuất.
3. **Chuyển định vị sang Sitcom Hoạt Hình Đất Sét (`Minh & Mỡ`) + Bắt trend `last30days`:**
   - Phong cách Aardman claymation stop-motion (`12fps` trên `24fps`), 2 nhân vật IP cố định (**Minh** & **Mỡ**), 2 bối cảnh lặp lại (quán cà phê vỉa hè & bàn làm việc công sở), hài tỉnh rụi (*deadpan humor*), kết hợp skill `last30days` săn chủ đề văn phòng/đời sống thành thị 30 ngày gần nhất.

## Day 0 Baseline (2026-12-14)
- Kênh `UCbVzBGNM0w2SbVeqP4L6Gqw` đã dọn sạch 100% 13 video/livestream cũ (`Gacha&Gacha`) về Riêng tư và đổi sang **Vũ Trụ 60s** (`@vutru60sstudio`). Sẽ cập nhật lại avatar/banner theo phong cách đất sét đồng bộ sau khi Pilot Tập 1 được Founder duyệt.
