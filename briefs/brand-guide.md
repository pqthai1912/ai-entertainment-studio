# Brand Guide v2.0 — Studio Hoạt Hình Đất Sét (Claymation Sitcom — Minh & Mỡ)

- **Phiên bản:** v2.0 (Chuyển định hướng chính thức ngày 2026-12-14 theo chỉ đạo Founder; thay thế định hướng 3D Neon v1.0)
- **Kênh mục tiêu:** YouTube (`UCbVzBGNM0w2SbVeqP4L6Gqw` — hiện mang tên **Vũ Trụ 60s** / `@vutru60sstudio`, sẽ cập nhật banner/avatar đất sét đồng bộ sau khi Pilot Tập 1 được Founder duyệt)
- **Nghiên cứu xu hướng bắt buộc:** Kết hợp skill `last30days` (`~\.agents\skills\last30days`, từ `https://github.com/mvanhorn/last30days-skill`) để săn chủ đề, meme và nỗi đau thật của dân văn phòng / đời sống thành thị 30 ngày gần nhất trước khi chốt brief & kịch bản.

---

## 1. Định vị kênh & Khán giả
- **Thể loại:** Sitcom hoạt hình đất sét stop-motion (**45–60 giây/tập**).
- **Chủ đề cốt lõi:** Những tình huống dở khóc dở cười của dân văn phòng và đời sống thành thị Việt Nam (deadline, họp hành, lương về, cà phê vỉa hè, chuyện trọ).
- **Khán giả mục tiêu:** Người trẻ 22–35 tuổi đi làm tại Việt Nam, thích sự châm biếm duyên dáng, xem nhanh để giải tỏa căng thẳng.
- **Cảm giác thương hiệu:** Thủ công, ấm áp, gần gũi, hài tỉnh rụi (*deadpan humor*) — **tuyệt đối không giáo điều hay đạo lý**.

---

## 2. Dàn nhân vật cố định (Character Bible)
Mọi tập phim phải xoay quanh 2 nhân vật chính dưới đây để xây dựng IP. Studio **bắt buộc** giữ nguyên mô tả tiếng Anh khi viết prompt trong `storyboard.json`:

### Nhân vật 1: Minh (Nhân viên văn phòng)
- **Tính cách:** Hiền lành, hay cả nể, lúc nào cũng trong trạng thái hơi thiếu ngủ nhưng rất hay tự trấn an bản thân bằng những lý lẽ hài hước.
- **Visual Lock (EN):** `quirky 27-year-old Vietnamese male office worker made of sculpted plasticine clay, messy short black clay hair, round black-rimmed glasses, slightly wrinkled white button-up shirt with rolled-up sleeves, blue lanyard ID badge around neck, dark charcoal trousers, brown clay shoes, expressive slightly tired eyebrows`.

### Nhân vật 2: Mỡ (Mèo mướp vàng vỉa hè)
- **Tính cách:** Mèo mướp cam béo ú sống ở quán cà phê trước cửa công ty. Không nói nhiều (hoặc chỉ có suy nghĩ nội tâm bằng giọng trầm phán xét), chuyên nhìn Minh bằng ánh mắt khinh bỉ nhẹ nhưng vẫn hay ngồi cạnh nghe Minh than thở.
- **Visual Lock (EN):** `chubby orange tabby cat made of sculpted plasticine clay, thick sculpted fur strokes, half-closed judgmental eyes, tiny pink clay nose, white whiskers`.

### Bối cảnh lặp lại (Recurring Locations)
1. **Quán cà phê vỉa hè:** Ghế nhựa đỏ/xanh mini, ly cà phê sữa đá, tường vàng bong tróc, dây điện chằng chịt, biển bìa carton `"CÀ PHÊ SỮA ĐÁ"`.
2. **Bàn làm việc công sở:** Màn hình máy tính nhỏ bằng đất sét, cốc cà phê, giấy note vàng dán chi chít, ánh đèn huỳnh quang ấm.

---

## 3. Quy chuẩn Thị giác (Visual Style Lock cho Studio)
- **Mandatory Style Prefix (bắt buộc ở đầu mọi prompt ảnh/video):**
  `Handcrafted claymation stop-motion animation still, Aardman-inspired miniature diorama,`
- **Mandatory Style Suffix (bắt buộc ở cuối mọi prompt ảnh/video):**
  `visible thumbprints and matte sculpted plasticine texture, miniature handmade props, warm cozy tabletop studio lighting, shallow depth of field, vertical 9:16 framing.`
- **Bảng màu chủ đạo:** Vàng mù tạt (tường), đỏ nhựa (ghế), cam ấm (mèo Mỡ), trắng ngà & xám than (Minh).
- **Hiệu ứng Stop-motion khi dựng (FFmpeg):**
  - Xuất video cuối ở **`24fps`** nhưng hạ nhịp chuyển động nội dung xuống **`12fps`** (`fps=12` rồi duplicate frame lên `24fps`, ví dụ `-vf "...,fps=12,fps=24"` hoặc render bước nhảy `12fps` rồi xuất `24fps`) để tạo độ giật nhẹ đặc trưng của phim đất sét thủ công, xóa cảm giác "mượt giả tạo" của AI.
- **Danh sách CẤM (Negative Rules):**
  - Không dùng phong cách 3D bóng mượt kiểu Pixar/Disney.
  - Không dùng ánh sáng neon tím/xanh kiểu cyberpunk.
  - Không tạo khuôn mặt người thật hoặc da mịn không có vết nặn đất sét.

---

## 4. Cấu trúc Kịch bản & Thoại (Cho Writer)
Mỗi tập dài **45–60 giây** (tối đa **110–140 từ** lời thoại), chia đúng 4 nhịp:
1. **Hook (0–3s):** Mở thẳng vào tình huống oái oăm hoặc 1 câu thoại đắt giá gây đồng cảm ngay (không chào hỏi kiểu *"Xin chào các bạn"*).
2. **Leo thang (3–35s):** 3–4 cảnh ngắn (mỗi cảnh 5–8 giây) đẩy tình huống đi xa dần theo logic hài hước.
3. **Twist / Punchline (35–50s):** Cú bẻ lái bất ngờ hoặc sự thật phũ phàng mà ai đi làm cũng từng gặp.
4. **Kết & CTA (50–60s):** Cận cảnh biểu cảm phán xét của mèo Mỡ + 1 câu hỏi ngắn kích thích bình luận (ví dụ: *"Chỗ bạn có đồng nghiệp kiểu này không?"*).

**Quy tắc viết thoại TTS tiếng Việt:**
- Mỗi câu ngắn dưới 15 từ, ngắt nhịp rõ bằng dấu phẩy và dấu chấm.
- Dùng từ ngữ đời sống tự nhiên (tránh từ Hán-Việt nặng nề hoặc câu dịch cứng từ tiếng Anh).
- Nếu có thoại nội tâm của mèo Mỡ, ghi chú rõ `[MỠ — giọng trầm phán xét]` để Studio phân biệt với giọng Minh.

**Quy trình bắt trend bằng `last30days`:**
- Trước khi viết kịch bản mới, Writer chạy tra cứu xu hướng công khai 30 ngày gần nhất (không đọc cookie cá nhân) bằng `last30days` (ví dụ: chủ đề lương về, deadline cuối năm, họp hành vô nghĩa, cà phê vỉa hè, tăng ca) để lấy chất liệu đời thực sắc bén, sau đó chuyển hóa thành tình huống hài tỉnh rụi của **Minh & Mỡ**.

---

## 5. Quy chuẩn Kỹ thuật, Âm thanh & Kiểm duyệt (Cho Studio & GrowthQA)
- **Định dạng:** MP4 (H.264), **`1080×1920` (9:16)**, xuất **`24fps`** với nhịp chuyển động nội dung **`12fps`**.
- **Âm thanh (FIX LỖI CŨ — BẮT BUỘC):**
  - **CẤM tự tổng hợp nhạc/SFX bằng sóng sine NumPy (`np.sin`) hoặc tiếng ồn giả.**
  - Sử dụng bộ âm thanh thật đã chuẩn hóa trong **`assets/audio/`** (xem `assets/audio/MANIFEST.md`): nhạc nền acoustic/ukulele hoặc deadpan jazz ở mức **`-22 dB`** dưới thoại (ducking mượt), SFX Foley thật đặt tinh tế không đè phụ âm đầu của lời đọc.
  - Tổng thể loudness đạt **`-14 LUFS`** (±0.5 LU), true peak **`≤ -1.0 dBTP`**.
  - Nếu kịch bản cần SFX đặc thù ngoài 15 tệp có sẵn, Studio báo Producer lấy thêm từ ChatCut Library / `submit_sound` / `media-use` (hoặc dùng `media-use` nếu đã có key), không tự chế bằng NumPy.
- **Phụ đề (FIX LỖI LỆCH CENTER & BỎ CHỒNG 2 LỚP CHỮ — BẮT BUỘC):**
  - **CHỈ HIỂN THỊ DUY NHẤT 1 LỚP PHỤ ĐỀ LỜI THOẠI** (đồng bộ `.srt`). **BỎ HẲN hộp thẻ tóm tắt (`scene["card"]` / headline badge) xếp chồng lên phụ đề** ở mọi cảnh để không lặp chữ và không che bối cảnh đất sét. Chỉ giữ chữ đạo cụ tự nhiên gắn trong bối cảnh (biển `"CÀ PHÊ SỮA ĐÁ"`, giấy note `"TIỀN TRỌ"`...).
  - **Căn giữa ngang tuyệt đối tại `x = 540` (`W // 2` trên khung `1080×1920`)** — CẤM đặt lệch sang trái (`x=493` hay `x=500`).
  - Chiều rộng hộp phụ đề tối đa **`740–760 px`** (chừa đều hai bên trái/phải ≥ 160 px để vừa căn giữa chuẩn mắt vừa không đụng cột nút bên phải của Shorts/TikTok/Reels).
  - **Font tròn dày dễ đọc** (kiểu thủ công/comic nhẹ, hỗ trợ đầy đủ dấu tiếng Việt như `Baloo 2 Bold/ExtraBold`, `Nunito ExtraBold`, hoặc `Fredoka` có glyph Việt), viền tối dày, nền hộp tối ấm mờ nhẹ (tùy chọn).
  - **Vùng an toàn dọc:** Đáy hộp phụ đề đặt cách đáy màn hình **tối thiểu 25%** (`y_bottom ≤ 1440 px` trên chiều cao `1920 px`) để không bị UI YouTube Shorts / TikTok / Reels che.
- **Checklist nhất quán bắt buộc của GrowthQA trước khi báo Producer/Founder duyệt:**
  - [ ] Minh vẫn đeo kính tròn gọng đen và thẻ nhân viên dây xanh dương?
  - [ ] Mèo Mỡ đúng màu lông cam mướp, dáng béo tròn, ánh mắt phán xét?
  - [ ] Bề mặt nhân vật có chất liệu đất sét mờ (có dấu tay/vết nặn), KHÔNG bị biến thành 3D nhựa bóng hay neon?
  - [ ] Nhịp video đúng chất stop-motion `12fps` trên container `24fps`?
  - [ ] **Chỉ có duy nhất 1 lớp phụ đề lời thoại** (KHÔNG có thẻ tóm tắt `scene["card"]` xếp chồng), căn giữa chính xác `x = 540` (sai lệch đối xứng trái-phải ≤ 4 px), font tròn dày, đáy hộp `y ≤ 1440 px`, không sai chính tả tiếng Việt?
  - [ ] Âm thanh dùng BGM/SFX thật từ `assets/audio/` (không có tiếng beep/sóng sine tự chế), nhạc `-22 dB`, tổng `-14 LUFS`, phát âm rõ không bị SFX đè?
- **An toàn chính sách YouTube:** 100% kịch bản/nhân vật/âm thanh nguyên bản & an toàn thương mại, không bạo lực/nhạy cảm/phỉ báng thương hiệu thật.

---

## 6. Quy tắc dùng Google Flow MCP (Cách 2 — Hybrid tiết kiệm credit, dành cho Studio)

Khi MCP `google-flow` đã được Dev gắn vào agent của Studio và Founder đã đăng nhập `https://flow.google.com` trên Chrome Remote Debugging (`--remote-debugging-port=9222`, profile `~/.flow-chrome`):

1. **Khởi tạo IP 1 lần duy nhất (`assets/flow_characters.json`, trong project `Minh & Mỡ` — `project_id: 6fbb16d6-2d70-49da-b8a2-0334946a327d`):**
   - Trước khi dựng tập mới, kiểm tra tệp `assets/flow_characters.json`.
   - Theo quyết định của Founder ngày 2026-12-14 (item 35), **dùng 2 ảnh tham chiếu Nano Banana trong đúng project `Minh & Mỡ` thay cho Character Builder**. Xác minh và dùng lại ID đã lưu; khi Producer bàn giao khởi tạo, kiểm tra báo giá (`dry_run: true`, trần cộng dồn 20 credit) và chỉ tạo ảnh tham chiếu còn thiếu cho Minh và Mỡ theo mô tả EN ở mục 2 + Style Prefix/Suffix ở mục 3, rồi lưu `project_id` và ID ảnh tham chiếu thật vào `assets/flow_characters.json`.
2. **Chiến lược Hybrid tiết kiệm credit:**
   - Chỉ gắn `"motion": "hero"` cho **TỐI ĐA 3 cảnh/tập** (ưu tiên **Cảnh 1 Hook `0–3s`** và **Cảnh chốt Punchline**).
   - Các cảnh còn lại tạo ảnh tĩnh (**Nano Banana** trong Flow) rồi ghép zoom/pan bằng FFmpeg.
3. **Kiểm soát credit bắt buộc (Founder đã chốt ngày 2026-12-14):**
   - **Trần ngân sách mỗi tập:** Tối đa **60 credit/tập** (tính cả tối đa 3 clip `"motion": "hero"` 9:16 + các ảnh tĩnh Nano Banana).
   - **Ngân sách khởi tạo IP 1 lần (`assets/flow_characters.json` cho Minh & Mỡ):** Tối đa **20 credit** (tách riêng, không tính vào trần mỗi tập).
   - Chạy `dry_run: true` để xem báo giá trước mỗi lệnh tạo ảnh, video hoặc chân dung. Nếu thiếu báo giá hoặc vượt trần, dừng và báo Producer. Giữ nguyên mã cảnh khi đối soát một lệnh đã gửi.
4. **Hậu kỳ clip `"hero"` đồng bộ chất đất sét:**
   - Khi tạo clip `"hero"`, bắt buộc truyền `character_ids` của Minh và/hoặc Mỡ theo storyboard đã duyệt và chọn tỷ lệ **`9:16`**.
   - Sau khi export MP4, chạy `bash tools/claymation_post.sh INPUT OUTPUT.mp4` để lấy nhịp stop-motion (`fps=12,fps=24`). Dùng script trên bản ghép có audio để chuẩn hóa toàn tập về **`-14 LUFS`**.
5. **Xử lý lỗi an toàn (KHÔNG retry mù quáng):**
   - Nếu MCP báo lỗi **reCAPTCHA**, **mất phiên đăng nhập Google**, **hết credit**, hoặc **không tìm thấy nút trên UI** → **DỪNG NGAY lập tức** và tag Producer báo rõ lỗi để Founder xử lý trực tiếp trên Chrome (hoặc duyệt qua Orca Mobile). Tuyệt đối không tự vượt CAPTCHA hay lặp lệnh mù quáng.

Cấu hình máy, tham số từng công cụ và cách đối soát được ghi trong [hướng dẫn vận hành Flow cho Studio](flow-studio-runbook.md).
