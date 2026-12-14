# Claymation Sitcom Sound Kit — `assets/audio/`

- **Nguồn:** Thư viện thương mại ChatCut Desktop (dự án `Vũ Trụ 60s – Claymation Sound Kit`), đã xuất cục bộ để toàn bộ đội ngũ (đặc biệt là Studio) dùng trực tiếp bằng FFmpeg/Python.
- **QUY TẮC BẮT BUỘC:** **CẤM tuyệt đối** tự tổng hợp nhạc nền hoặc SFX bằng sóng `np.sin()` / white noise trong Python. Mọi tập Claymation Sitcom phải dùng tệp âm thanh thật trong bộ này (hoặc xin Producer bổ sung từ ChatCut Library / `submit_sound` / `media-use` / ElevenLabs `sound-effects` nếu kịch bản cần tiếng Foley đặc thù chưa có).

---

## 1. Nhạc nền — `assets/audio/bgm/` (Mức chuẩn: `-22 dB` dưới thoại, ducking mượt khi có thoại)

| Tệp | Phong cách & Cảm xúc | Dùng tốt nhất cho |
| :--- | :--- | :--- |
| `assets/audio/bgm/bgm_sly_bassoon_deadpan.mp3` | Pizzicato khô duyên, bassoon hóm hỉnh, groove acoustic nhẹ | **Mặc định số 1** cho hài tỉnh rụi (deadpan humor) & ánh mắt phán xét của mèo Mỡ |
| `assets/audio/bgm/bgm_sunny_ukulele.mp3` | Ukulele tươi sáng, vỗ tay nhẹ, piano nảy | Mở đầu buổi sáng vui vẻ, cảnh lương về / cà phê vỉa hè tích cực |
| `assets/audio/bgm/bgm_kitchen_banter_acoustic.mp3` | Guitar gảy ấm áp & bộ gõ tay nhẹ | Đối thoại đời thường gần gũi, chuyện trọ / đồng nghiệp |
| `assets/audio/bgm/bgm_breezy_pluck_craft.mp3` | Guitar acoustic mộc mạc, cảm giác thủ công | Kể chuyện nhẹ nhàng, cảnh bàn làm việc / thủ công đất sét |
| `assets/audio/bgm/bgm_quad_morning_cafe.mp3` | Indie-acoustic lo-fi nhẹ, trống chổi dịu | Quán cà phê vỉa hè sáng sớm, trạng thái thiếu ngủ của Minh |

---

## 2. Hiệu ứng Foley & Hài — `assets/audio/sfx/`

### Mèo Mỡ (`Mỡ`)
- `assets/audio/sfx/sfx_cat_meow_gentle.mp3` — Tiếng mèo kêu ấm, sạch (Mỡ mở lời / xuất hiện).
- `assets/audio/sfx/sfx_cat_mew_short.mp3` — Tiếng mew ngắn gọn (phản ứng chớp nhoáng / nhướn mắt).
- `assets/audio/sfx/sfx_cat_purr_cozy.mp3` — Tiếng mèo rừ rừ ấm áp (ngồi cạnh Minh ở quán cà phê).
- `assets/audio/sfx/sfx_cat_hiss_judge.mp3` — Tiếng khè nhẹ phán xét (Mỡ khinh bỉ câu tự trấn an của Minh).

### Quán cà phê vỉa hè & Văn phòng
- `assets/audio/sfx/sfx_cafe_glass_clink.mp3` — Tiếng chạm ly thủy tinh (đặt ly cà phê sữa đá).
- `assets/audio/sfx/sfx_office_chat_ping.mp3` — Tiếng tin nhắn đến (sếp nhắn deadline / thông báo công việc).
- `assets/audio/sfx/sfx_office_keyboard_tap.mp3` — Tiếng gõ phím ngắn (bàn làm việc công sở).
- `assets/audio/sfx/sfx_office_mouse_click.mp3` — Tiếng click chuột rõ nét.

### Nhịp hài, chuyển cảnh & cú Twist (dùng tiết chế, KHÔNG lạm dụng)
- `assets/audio/sfx/sfx_comedy_guitar_pluck.mp3` — Gảy guitar acoustic nảy nhịp (chuyển ý hài).
- `assets/audio/sfx/sfx_comedy_pizzicato_drop.mp3` — 4 nốt pizzicato rơi nhẹ (cú hụt / sự thật phũ phàng).
- `assets/audio/sfx/sfx_comedy_woodblock_slip.mp3` — Gõ gỗ xylophone trượt ngắn (lỡ lời / lúng túng).
- `assets/audio/sfx/sfx_comedy_rimshot.mp3` — Ba-dum-tss gọn (chốt punchline).
- `assets/audio/sfx/sfx_comedy_fail_trombone.mp3` — Trombone hụt hơi nhẹ (tẽn tò / bay màu lương).
- `assets/audio/sfx/sfx_pop_cork.mp3` — Tiếng bật nút chai sạch (hiện giấy note / pop-up chữ).
- `assets/audio/sfx/sfx_transition_whoosh_soft.mp3` — Tiếng whoosh nhẹ thoáng (chuyển cảnh êm).

---

## 3. Quy chuẩn Mix & Ducking (Tham chiếu `audio-design`)
1. **3 bus độc lập:** `Voiceover` (ưu tiên rõ chữ 100%) + `BGM` (`-22 dB` dưới voice, duck nhẹ thêm `-3 dB` lúc câu thoại nhấn mạnh, ngắt gọn `0.15s` trước cú punchline nếu kịch bản yêu cầu) + `SFX` (đặt mức `-10` đến `-16 dB` dưới peak thoại, **không bao giờ đè mất phụ âm đầu** của lời đọc).
2. **Đầu ra tổng thể:** Loudness đạt **`-14 LUFS` (±0.5 LU)**, true peak **`≤ -1.0 dBTP`**, 48 kHz stereo AAC.
3. **Biến thiên SFX:** Nếu lặp cùng 1 SFX trong 1 tập, biến thiên nhẹ pitch/tốc độ ±3–5% hoặc gain ±1.5 dB để không nghe như máy lặp.
