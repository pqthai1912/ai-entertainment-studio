# Kế hoạch Pilot Tập 1 — Claymation Sitcom (Minh & Mỡ) — 2026-12-14

- **Ngày:** 2026-12-14
- **Người lập:** Producer
- **Chuẩn tham chiếu:** `briefs/brand-guide.md` (v2.0 — Claymation Sitcom), `assets/audio/MANIFEST.md`, `analytics/learnings.md`
- **Trạng thái 2 bản nháp 3D Neon cũ:** **Tạm dừng (HOLD — không đăng công khai)** để tập trung kiểm chứng định hướng mới **Claymation Sitcom (Minh & Mỡ)** theo chỉ đạo Founder.

---

## Pilot Tập 1 (Ưu tiên số 1 — Kiểm chứng chất lượng hình đất sét, âm thanh thật & phụ đề căn giữa)
- **Slug & đường dẫn kịch bản:** `scripts/2026-12-14-claymation-pilot-01.md`
- **Thư mục sản xuất dự kiến:** `production/2026-12-14-claymation-pilot-01/`
- **Chủ đề gợi mở (Writer bắt buộc kiểm chứng / đào thêm góc đời thực bằng skill `last30days` trước khi chốt):**
  - *Nhóm chủ đề nóng dân văn phòng Việt Nam cuối năm (tháng 12):* **Lương về chưa kịp ấm túi / Cuộc họp "nhanh 5 phút" kéo dài 2 tiếng / Cà phê vỉa hè tự trấn an trước deadline cuối năm.**
  - *Gợi ý trục kịch bản mạnh nhất để giới thiệu trọn vẹn IP **Minh & Mỡ** ngay Tập 1:*
    - Mở cảnh tại **bàn làm việc công sở** (hoặc **quán cà phê vỉa hè**) ngày nhận tin nhắn lương/deadline cuối năm; Minh tự trấn an bản thân bằng những lý lẽ hài tỉnh rụi (deadpan); sang quán cà phê vỉa hè ngồi ghế nhựa đỏ bên ly cà phê sữa đá than thở cùng **mèo Mỡ** — Mỡ chỉ liếc khinh bỉ 1 câu nội tâm trầm phán xét chốt hạ cú twist phũ phàng mà dân đi làm nào cũng thấy mình trong đó!
- **Dàn nhân vật bắt buộc:** Đúng 2 nhân vật IP **Minh** và **Mỡ** (giữ nguyên Visual Lock EN trong `briefs/brand-guide.md` mục 2).
- **Bối cảnh bắt buộc:** Dùng đủ 2 bối cảnh lặp lại (**Bàn làm việc công sở** & **Quán cà phê vỉa hè** có biển carton `"CÀ PHÊ SỮA ĐÁ"`).
- **Thời lượng & nhịp:** **45–55 giây**, **110–140 từ** lời thoại tiếng Việt tự nhiên (mỗi câu < 15 từ), chia đúng 4 nhịp: Hook (`0–3s`) → Leo thang (`3–35s`, 3–4 cảnh 5–8s/cảnh) → Twist/Punchline (`35–50s`) → Cận mặt phán xét của Mỡ + CTA kích bình luận (`50–55s`).
- **Âm thanh bắt buộc (cho Studio):**
  - Chọn BGM từ `assets/audio/bgm/` (ưu tiên `bgm_sly_bassoon_deadpan.mp3` hoặc `bgm_quad_morning_cafe.mp3` / `bgm_kitchen_banter_acoustic.mp3`) mức `-22 dB`.
  - Chọn SFX Foley thật từ `assets/audio/sfx/` (`sfx_office_chat_ping.mp3`, `sfx_office_keyboard_tap.mp3`, `sfx_cafe_glass_clink.mp3`, `sfx_cat_meow_gentle.mp3` / `sfx_cat_hiss_judge.mp3`, `sfx_comedy_pizzicato_drop.mp3`, `sfx_pop_cork.mp3`...) — **TUYỆT ĐỐI KHÔNG tự tổng hợp SFX bằng NumPy**.
  - Nếu kịch bản có thoại nội tâm của Mỡ, dùng giọng trầm hơn rõ rệt so với giọng Minh (hoặc thiết kế nhịp tiếng mèo + phụ đề nội tâm rõ).
- **Hình ảnh & phụ đề bắt buộc (cho Studio & GrowthQA):**
  - Bắt buộc giữ nguyên Style Prefix & Style Suffix Aardman claymation trong `briefs/brand-guide.md` mục 3.
  - Render stop-motion **`12fps` đóng gói trong `24fps`** (`1080×1920`, H.264).
  - Phụ đề **font tròn dày dễ đọc** (hỗ trợ đủ dấu tiếng Việt), **căn giữa ngang tuyệt đối `x = 540`**, rộng tối đa `740–760 px`, đáy hộp **`y ≤ 1440 px`** (cách đáy ≥ 25%).
- **Quy trình bàn giao:**
  1. Writer chạy `last30days` (tìm nguồn công khai), viết & commit `scripts/2026-12-14-claymation-pilot-01.md` → tag Producer duyệt định vị.
  2. Producer duyệt xong → tag Studio dựng `production/2026-12-14-claymation-pilot-01/final_draft.mp4`.
  3. Studio xong → tag GrowthQA kiểm duyệt đầy đủ checklist v2.0 (nhân vật, chất liệu đất sét, `12fps/24fps`, phụ đề căn giữa `x=540`, âm thanh thật `-14 LUFS`) → tag Producer trình Founder duyệt cuối.

---

## Cập nhật V2 — Nâng cấp 3 cảnh `"motion": "hero"` bằng Google Flow MCP (Founder đã duyệt trên Item 31)
- **Ngân sách đã khóa (Item 35):** Tối đa **20 credit** khởi tạo IP 1 lần (`assets/flow_characters.json`: Minh & Mỡ) + tối đa **60 credit/tập** (bắt buộc chạy `dry_run` trước khi bấm tạo thật).
- **3 cảnh `"motion": "hero"` (9:16, truyền `character_ids`):**
  1. **Cảnh 1 — Hook (`0:00–0:03`):** Minh tại bàn làm việc công sở nhìn điện thoại báo lương rồi ví trống trơn (`Minh`).
  2. **Cảnh 6 — Twist (`0:35–0:42`):** Minh ở quán cà phê vỉa hè ngậm ống hút nhận tin nhắn *"họp nhanh 5 phút"*, mặt đơ hoàn toàn (`Minh`, `Mỡ`).
  3. **Cảnh 7 — Punchline (`0:42–0:49`):** Cận cảnh mèo Mỡ liếc khinh bỉ phán xét chốt hạ *"Lương về sống được năm phút. Còn họp năm phút thì kéo dài tới tối."* (`Mỡ`).
- **5 cảnh còn lại (Cảnh 2, 3, 4, 5, 8):** Giữ ảnh tĩnh đất sét + zoom/pan FFmpeg để tiết kiệm credit.
- **Chỉnh sửa âm thanh kèm theo (từ vòng nghe trực tiếp V1):**
  - Thu lại hoặc đồng bộ câu thoại `06-02` (`0:36.9–0:39.6`) để chữ cuối đọc rõ **"nhé"** khớp phụ đề (bản V1 đọc thành `"nha"`), và dời `sfx_comedy_pizzicato_drop.mp3` sang sau khi dứt chữ `nhé` (+70 ms) tránh chồng 64 ms.
- **Hậu kỳ & phụ đề bắt buộc (Founder chốt):** Chạy `bash tools/claymation_post.sh` (hạ nhịp `fps=12,fps=24`, loudness `-14 LUFS`); **BỎ HẲN thẻ tóm tắt `scene["card"]`** xếp chồng trên mọi cảnh — chỉ hiển thị **duy nhất 1 lớp phụ đề lời thoại** (Baloo 2 căn giữa tuyệt đối `x = 540`, đáy `y ≤ 1440 px`) và giữ chữ đạo cụ tự nhiên trong bối cảnh (`CÀ PHÊ SỮA ĐÁ`, giấy note). **Chờ Dev setup xong Google Flow MCP + Chrome `9222` rồi mới dựng lại clip V2.**
