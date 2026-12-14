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

## Cập nhật V2 (Chốt cuối — KHÔNG dùng Google Flow, dựng cục bộ có chớp mắt & vi chuyển động)
- **Chỉ đạo mới nhất từ Founder (2026-12-14 14:17):** Bỏ hẳn Google Flow; dựng lại **Pilot Tập 1 V2** cục bộ ngay lập tức, **KHÔNG để hình khóa chết** — bắt buộc có **chớp mắt tự nhiên cho cả Minh và mèo Mỡ** kèm vi chuyển động stop-motion nhẹ (nhướn mày, tai mèo Mỡ giật nhẹ, nhịp thở/đầu/miệng theo câu thoại ở `12fps` đóng gói `24fps`).
- **Phụ đề 1 lớp duy nhất (Founder chốt):** **BỎ HẲN hộp thẻ tóm tắt `scene["card"]`** xếp chồng ở cả 8 cảnh — chỉ giữ **duy nhất 1 lớp phụ đề lời thoại** (Baloo 2 ExtraBold căn giữa tuyệt đối `x = 540`, rộng `≤ 760 px`, đáy `y ≤ 1440 px`) và chữ đạo cụ tự nhiên trong bối cảnh (`CÀ PHÊ SỮA ĐÁ`, giấy note `TIỀN TRỌ`, `ĐIỆN NƯỚC`, `TRẢ GÓP`, `1 TIN NHẮN MỚI`).
- **Âm thanh V2 đã Producer nghe xác nhận đạt:** Dùng bản mix V2 tại `revisions/v2/audio/` (`06-02.wav` đọc rõ chữ **"nhé"**, `sfx_comedy_pizzicato_drop.mp3` đã dời +70 ms sang `39,57s`, BGM `bgm_sly_bassoon_deadpan.mp3` `-22 dB` ngắt ở `0:42`, đủ 11 SFX Foley thật từ `assets/audio/`, tổng `-14 LUFS`, `TP ≤ -1.0 dBTP`).
- **Kiểm tra & bàn giao:** Xuất `production/2026-12-14-claymation-pilot-01/final_draft.mp4` (`1080×1920`, H.264, `12fps` trên `24fps`), kèm bảng khung hình chứng minh rõ **nhịp chớp mắt của Minh & Mỡ** và **phụ đề 1 lớp căn giữa `x = 540`** rồi tag GrowthQA kiểm duyệt ngay!

## Cập nhật V3 (Founder chốt 2026-12-14 15:03 — Voice mèo Mỡ tiếng Nhật `nya nya` + Vietsub)
- **Giữ nguyên 100% từ V2 đã duyệt:** Phần hình ảnh đất sét có chớp mắt & vi chuyển động, giọng tiếng Việt của Minh (Cảnh 1–6), BGM/11 Foley thật, và **phụ đề Vietsub 1 lớp duy nhất** (`Baloo 2 ExtraBold`, căn giữa `x = 540`, đáy `y ≤ 1440 px`).
- **Thay riêng giọng mèo Mỡ (Cảnh 7 & Cảnh 8) sang TTS tiếng Nhật kiểu mèo (`nya nya`, tỉnh rụi phán xét)**, giữ nguyên phụ đề Vietsub tiếng Việt hiện trên màn hình:
  - **Cảnh 7 (`0:42–0:49`):**
    - *Vietsub:* `"Lương về sống được năm phút."` / `"Còn họp năm phút thì kéo dài tới tối."`
    - *Lời đọc JP (`nya`):* `給料は五分しか持たないにゃ。` / `でも、五分の会議は夜まで続くにゃ。`
  - **Cảnh 8 (`0:49–0:54`):**
    - *Vietsub:* `"Tháng này, lương bạn trụ được mấy phút?"`
    - *Lời đọc JP (`nya`):* `今月、あんたの給料は何分持ったにゃ？`
- **Hậu kỳ V3:** Dùng TTS tiếng Nhật tự nhiên (ưu tiên giọng trầm/tỉnh rụi hoặc mèo biểu cảm như `edge-tts` `ja-JP` / `Kokoro-82M` JP), canh khớp thời lượng 7s (Cảnh 7) & 5s (Cảnh 8), giữ BGM tắt ở `0:42`, rimshot sau câu chốt Cảnh 7, mix tổng `-14 LUFS` (`TP ≤ -1.0 dBTP`).

## Cập nhật V5 (Founder chốt 2026-12-14 15:58 — Mỡ là MÈO ĐỰC: giọng nam Nhật dễ thương + thở dài + giàu cảm xúc)
- **Chỉ đạo trực tiếp từ Founder trên item 31:** *"Này mèo đực mà ta, giọng dễ thương 1 anh chàng mèo, kèm tiếng thở dài, có cảm xúc hơn."*
- **Điều chỉnh riêng thoại mèo Mỡ (Cảnh 7 & Cảnh 8 — 3 câu 15, 16, 17):**
  - **Giới tính & chất giọng:** Chuyển từ giọng nữ `jf_alpha` (V4) sang **giọng nam Nhật trẻ, dễ thương kiểu "một anh chàng mèo"** (*boyish / cute young male Japanese voice*, tuyệt đối không dùng giọng nữ và không quay về giọng nam trầm phẳng đơn điệu `jm_kumo`).
  - **Cảm xúc & tiếng thở dài (bắt buộc):**
    - Ngữ điệu phải **có cảm xúc, lên xuống sinh động** (nghe như anh chàng mèo ngán ngẩm nhưng đáng yêu đang phán xét đời văn phòng của Minh).
    - **Chèn tiếng thở dài nhẹ tự nhiên** (*はぁ… / ふぅ…*) mở đầu câu 15 (`00:42` lúc Mỡ bắt đầu lên tiếng sau cảnh sếp gọi họp 5 phút) — hoặc kết hợp thở dài nhẹ tự nhiên giữa nhịp thoại — sao cho mộc mạc, hài duyên và không làm hụt nhịp Vietsub.
  - **Đuôi `にゃー` (`nyaa`) rõ ràng ở cả 3 câu:**
    - Câu 15 (`00:42–00:44.8`): `[thở dài nhẹ] 給料は5分しか持たない、にゃー。` (*"Lương về sống được năm phút."*)
    - Câu 16 (`00:45.0–00:47.7`): `でも、5分の会議は夜まで続く、にゃー。` (*"Còn họp năm phút thì kéo dài tới tối."*)
    - Câu 17 (`00:49.8–00:52.8`): `今月、あんたの給料は何分持った、にゃー？` (*"Tháng này, lương bạn trụ được mấy phút?"*)
    - Tránh nén tốc độ quá gấp ở câu 15 (như +21% ở V4); căn chỉnh thoáng trong khung 7 giây của Cảnh 7 sao cho tiếng thở dài + câu 15 + câu 16 + rimshot tách sạch, tự nhiên.
- **Giữ nguyên 100% từ V2/V4:** Luồng hình đất sét `1080×1920` H.264 `12fps` trên `24fps` có chớp mắt Minh & Mỡ + vi chuyển động, giọng Minh tiếng Việt (Cảnh 1–6), 1 lớp Vietsub `Baloo 2 ExtraBold` căn giữa `x = 540` (đáy `y ≤ 1440 px`), BGM & 11 Foley thật, tổng loudness `-14 LUFS` (`TP ≤ -1.0 dBTP`).
- **Đầu ra bàn giao:** Lưu bản V4 vào `revisions/v4/`, xuất bản V5 tại `production/2026-12-14-claymation-pilot-01/final_draft.mp4` kèm tệp nghe thử `revisions/v5/audio/review_00-42_00-54.wav` cho Producer nghe kiểm tra trực tiếp trước khi chuyển GrowthQA.
