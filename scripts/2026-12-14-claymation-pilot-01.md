# Kịch bản Pilot Tập 1 — Lương 5 phút, họp 5 phút (Claymation Sitcom: Minh & Mỡ)

## 1. Metadata
- **Mã tập / Slug:** `2026-12-14-claymation-pilot-01`
- **Kênh & Định dạng:** Vũ Trụ 60s (`@vutru60sstudio`) — Sitcom Hoạt Hình Đất Sét Stop-motion (`9:16`, `1080×1920`, nhịp chuyển động `12fps` đóng gói `24fps`)
- **Chủ đề & Góc bắt trend (`last30days` + tra cứu công khai tháng 12/2026):**
  - *Bối cảnh nghiên cứu:* Chạy `last30days` (nguồn công khai, `FROM_BROWSER=off`) kết hợp tra cứu web tiếng Việt 30 ngày gần nhất (14/11–14/12/2026). Tâm điểm thảo luận dân văn phòng Việt Nam tháng 12 xoay quanh 2 cú sốc song song: **lương tháng 12 vừa ting ting đã bay sạch cho hóa đơn cuối năm** và **"họp nhanh 5 phút"** thực chất kéo dài tới tối, cùng thói quen **trú ẩn bên ly cà phê sữa đá vỉa hè** tự trấn an.
- **Tiêu đề (3 phương án A/B):**
  - **Phương án A (Ưu tiên — Hài tỉnh rụi & tương phản mạnh):** Lương về sống được 5 phút, còn họp 5 phút thì tới tối
  - **Phương án B (Đánh thẳng nỗi đau cuối năm):** Lương tháng 12 vừa ting ting và cái kết bên ly cà phê vỉa hè
  - **Phương án C (Nhấn nhân vật Mỡ):** Mèo Mỡ nhìn Minh tự trấn an ngày lương về
- **Thời lượng mục tiêu:** **54 giây** (**138 từ** lời thoại tiếng Việt; mỗi câu dưới 15 từ, chuẩn TTS)
- **Tông giọng & Phân vai TTS:**
  - **Minh (cảnh 1–6):** Giọng nam 27 tuổi, điềm đạm, hơi mệt mỏi kiểu thiếu ngủ nhưng nói câu nào cũng tỉnh rụi (*deadpan*).
  - **Mỡ (cảnh 7–8, ghi chú `[MỠ — giọng trầm phán xét]`):** Giọng nam trầm, chậm hơn Minh một nhịp, nghe khô khan và hơi khinh bỉ nhẹ.
- **Âm thanh thật bắt buộc (theo `assets/audio/MANIFEST.md` — CẤM tự tổng hợp NumPy):**
  - **BGM chính:** `assets/audio/bgm/bgm_sly_bassoon_deadpan.mp3` (mức `-22 dB` dưới thoại, ducking mượt; ngắt gọn `0.15s` ngay trước câu chốt của Mỡ ở `0:42`).
  - **SFX Foley sử dụng:** `sfx_office_chat_ping.mp3`, `sfx_office_keyboard_tap.mp3`, `sfx_pop_cork.mp3`, `sfx_comedy_fail_trombone.mp3`, `sfx_transition_whoosh_soft.mp3`, `sfx_cafe_glass_clink.mp3`, `sfx_cat_purr_cozy.mp3`, `sfx_comedy_pizzicato_drop.mp3`, `sfx_cat_hiss_judge.mp3`, `sfx_comedy_rimshot.mp3`, `sfx_cat_mew_short.mp3`.
- **Dàn nhân vật & Bối cảnh lặp lại (khớp tuyệt đối `briefs/brand-guide.md` v2.0):**
  - **Minh:** `quirky 27-year-old Vietnamese male office worker made of sculpted plasticine clay, messy short black clay hair, round black-rimmed glasses, slightly wrinkled white button-up shirt with rolled-up sleeves, blue lanyard ID badge around neck, dark charcoal trousers, brown clay shoes, expressive slightly tired eyebrows`.
  - **Mỡ:** `chubby orange tabby cat made of sculpted plasticine clay, thick sculpted fur strokes, half-closed judgmental eyes, tiny pink clay nose, white whiskers`.
  - **Bối cảnh 1 (Cảnh 1–3):** Bàn làm việc công sở (màn hình máy tính đất sét, cốc cà phê, giấy note vàng dán chi chít, ánh đèn huỳnh quang ấm).
  - **Bối cảnh 2 (Cảnh 4–8):** Quán cà phê vỉa hè (ghế nhựa đỏ/xanh mini, ly cà phê sữa đá, tường vàng mù tạt bong tróc, dây điện chằng chịt, biển bìa carton `"CÀ PHÊ SỮA ĐÁ"`).

---

## 2. Hook (0–3s)
- **Lời mở đầu:** *"Lương tháng mười hai vừa về. Năm phút sau, ví mình trống trơn."*
- **Hình ảnh hút mắt:** Cận cảnh bàn tay đất sét của Minh đặt chiếc điện thoại đất sét xuống bàn làm việc dán đầy giấy note vàng; Minh đeo kính tròn gọng đen, thẻ nhân viên dây xanh dương, lông mày xệ xuống nhìn trân trân vào màn hình.

---

## 3. Bảng phân cảnh (Shot-by-shot — 4 nhịp chuẩn Claymation Sitcom)

> **Lưu ý cho Studio:** Mọi prompt ảnh/video trong `storyboard.json` bắt buộc có Style Prefix & Suffix đất sét Aardman (`brand-guide.md` mục 3), xuất `12fps` trên container `24fps`, phụ đề font tròn dày căn giữa tuyệt đối **`x = 540`**, rộng tối đa `740–760 px`, đáy hộp **`y ≤ 1440 px`**.

| STT cảnh | Nhịp & Thời lượng | Mô tả hình ảnh, bối cảnh & SFX (Claymation 9:16) | Lời thoại / Voiceover (Chuẩn TTS) | Text hiển thị trên màn hình (Căn giữa `x=540`) |
| :---: | :---: | :--- | :--- | :--- |
| **1** | **Hook**<br>`0:00–0:03`<br>(3.0s) | **Bàn làm việc công sở:** Cận cảnh Minh (kính tròn gọng đen, sơ mi trắng xắn tay, thẻ xanh dương) nhìn điện thoại với vẻ mặt thẫn thờ tỉnh rụi; nền màn hình máy tính đất sét dán chi chít giấy note vàng.<br>**SFX:** `sfx_office_chat_ping.mp3` (`0:00.2`) | Lương tháng mười hai vừa về. Năm phút sau, ví mình trống trơn. | LƯƠNG VỀ...<br>5 PHÚT SAU TRỐNG TRƠN |
| **2** | **Leo thang**<br>`0:03–0:11`<br>(8.0s) | **Bàn làm việc công sở:** Trung cảnh hồi tưởng 5 phút trước — Minh cười tít mắt đầy hy vọng bên màn hình máy tính đất sét và cốc cà phê; ngón tay đất sét gõ bàn phím hào hứng.<br>**SFX:** `sfx_office_keyboard_tap.mp3` (`0:04.0`) | Chín giờ sáng, điện thoại báo ting. Mình thấy đời bỗng đẹp lạ thường. Mình định chiều nay tự thưởng một bữa thật ngon. | 09:00 — ĐỜI BỖNG ĐẸP LẠ THƯỜNG |
| **3** | **Leo thang**<br>`0:11–0:19`<br>(8.0s) | **Bàn làm việc công sở:** Cận cảnh các tờ giấy note vàng đất sét lần lượt dán phủ kín màn hình (`TIỀN TRỌ`, `ĐIỆN NƯỚC`, `TRẢ GÓP`); cắt sang mặt Minh xịu hẳn xuống, vai rũ.<br>**SFX:** `sfx_pop_cork.mp3` (`0:11.5`, `0:13.0`), `sfx_comedy_fail_trombone.mp3` (`0:16.5`) | Nhưng tiền trọ gọi tên. Tiền điện, tiền mạng, tiền trả góp xếp hàng chờ sẵn. Đúng chín giờ năm phút, tài khoản còn vừa đủ ly cà phê. | 09:05 — CÒN ĐỦ LY CÀ PHÊ |
| **4** | **Leo thang**<br>`0:19–0:27`<br>(8.0s) | **Quán cà phê vỉa hè:** Toàn cảnh ấm áp tường vàng mù tạt bong tróc, dây điện chằng chịt, biển bìa carton `"CÀ PHÊ SỮA ĐÁ"`. Minh ngồi ghế nhựa đỏ đặt ly cà phê sữa đá; mèo Mỡ (mèo mướp cam béo ú) nằm gọn trên chiếc ghế nhựa xanh bên cạnh.<br>**SFX:** `sfx_transition_whoosh_soft.mp3` (`0:19.0`), `sfx_cafe_glass_clink.mp3` (`0:20.2`) | Mình ra vỉa hè ngồi với Mỡ. Tự nhủ, ít tiền thì sống tối giản cho nhẹ đầu. | ÍT TIỀN = SỐNG TỐI GIẢN |
| **5** | **Leo thang**<br>`0:27–0:35`<br>(8.0s) | **Quán cà phê vỉa hè:** Góc hai nhân vật (Two-shot) Minh nhấp ngụm cà phê sữa đá, gật gù tự trấn an tỉnh rụi; bên cạnh mèo Mỡ chỉ hơi giật tai, mắt vẫn khép hờ nhìn Minh.<br>**SFX:** `sfx_cat_purr_cozy.mp3` (`0:28.0`) | Tiền không mua được bình yên. Miễn là chiều nay không ai giục họp. | MIỄN CHIỀU NAY KHÔNG HỌP |
| **6** | **Twist**<br>`0:35–0:42`<br>(7.0s) | **Quán cà phê vỉa hè:** Điện thoại đất sét trên ghế nhựa sáng lên báo tin nhắn mới; Minh cúi nhìn, miệng vẫn ngậm ống hút nhựa, mặt đơ hoàn toàn không chớp mắt.<br>**SFX:** `sfx_office_chat_ping.mp3` (`0:35.5`, pitch +4%), `sfx_comedy_pizzicato_drop.mp3` (`0:39.5`) | Vừa dứt lời, sếp nhắn tới. Minh ơi, vào họp nhanh năm phút chốt báo cáo nhé. | SẾP: "HỌP NHANH 5 PHÚT NHÉ" |
| **7** | **Punchline**<br>`0:42–0:49`<br>(7.0s) | **Quán cà phê vỉa hè:** Cận cảnh mèo Mỡ béo ú ngồi ngay ngắn trên ghế nhựa xanh, mắt khép hờ liếc khinh bỉ từ ly cà phê sữa đá sang Minh (BGM ngắt gọn `0.15s` trước câu thoại).<br>**SFX:** `sfx_cat_hiss_judge.mp3` (`0:42.0`), `sfx_comedy_rimshot.mp3` (`0:48.2`) | `[MỠ — giọng trầm phán xét]` Lương về sống được năm phút. Còn họp năm phút thì kéo dài tới tối. | LƯƠNG SỐNG 5 PHÚT<br>HỌP 5 PHÚT TỚI TỐI |
| **8** | **Kết & CTA**<br>`0:49–0:54`<br>(5.0s) | **Quán cà phê vỉa hè:** Cận mặt mèo Mỡ quay sang nhìn thẳng ống kính đầy phán xét; phía sau mờ nhẹ cảnh Minh gục trán xuống bàn nhựa đỏ cạnh ly cà phê.<br>**SFX:** `sfx_cat_mew_short.mp3` (`0:49.5`) | `[MỠ — giọng trầm phán xét]` Tháng này, lương bạn trụ được mấy phút? | LƯƠNG BẠN TRỤ ĐƯỢC MẤY PHÚT? |

---

## 4. CTA cuối video, Caption & Hashtag

- **CTA cuối video (gắn trong thoại cảnh 8 của Mỡ):** *"Tháng này, lương bạn trụ được mấy phút?"*
- **Caption đề xuất:**
  > Sáng nhận lương còn tưởng mình sắp sống tối giản cho nhẹ đầu, ai ngờ sếp rủ "họp nhanh 5 phút" 😅 Tháng này lương bạn trụ được mấy phút trước khi bay sạch? Kể cho Mỡ nghe bên dưới nha! 🐱☕
- **5 Hashtag sát ngách:**
  `#MinhVaMo` `#VuTru60s` `#HoatHinhDatSet` `#DanVanPhong` `#ShortsVietNam`
