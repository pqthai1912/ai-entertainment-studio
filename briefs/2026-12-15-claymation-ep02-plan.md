# Kế hoạch Tập 2 — Claymation Sitcom (Minh & Mỡ) — Slot 11:45 ngày 15/12/2026

- **Ngày lập:** 2026-12-14
- **Người lập:** Producer
- **Kênh xuất bản:** YouTube **Vũ Trụ 60s** (`@vutru60sstudio`, `UCbVzBGNM0w2SbVeqP4L6Gqw`)
- **Slot mục tiêu:** **11:45 trưa ngày 15/12/2026 (GMT+7)**
- **Chuẩn tham chiếu bắt buộc:** `briefs/brand-guide.md` (v2.0 + Voice Lock mèo đực Mỡ tại commit `6e98550`), `assets/audio/MANIFEST.md`, `analytics/learnings.md`
- **Slug & đường dẫn kịch bản:** `scripts/2026-12-15-claymation-ep02.md`
- **Thư mục sản xuất:** `production/2026-12-15-claymation-ep02/`

---

## 1. Mục tiêu sáng tạo & Bắt trend (`last30days`)
- **Yêu cầu bắt buộc với Writer:** Chạy tra cứu xu hướng công khai 30 ngày gần nhất (`~\.agents\skills\last30days`, `FROM_BROWSER=off`) về đời sống công sở / thành thị Việt Nam giữa tháng 12 để chọn **1 chủ đề mới hoàn toàn tách biệt với Tập 1** (*Tập 1 đã làm chủ đề lương về 5 phút & họp 5 phút*).
- **Gợi mở nhóm chủ đề giàu đồng cảm cho dân văn phòng VN 22–35 tuổi:**
  - *Thưởng Tết / KPI cuối năm / “công ty như gia đình”*
  - *Lời hẹn “làm nốt rồi nghỉ sớm” / tăng ca không lương cuối năm*
  - *Sáng thứ Hai / đi làm sớm để “yên tĩnh” nhưng vừa ngồi xuống đã nổ tin nhắn*
  - *Kế hoạch tiết kiệm / mang cơm nhà đi làm nhưng bị rủ trà sữa / cà phê vỉa hè*
- **Cảm xúc mục tiêu:** Hài tỉnh rụi (*deadpan humor*), ấm áp, gần gũi, dễ gây comment tranh luận vui — **tuyệt đối không giáo điều hay đạo lý**.

---

## 2. Khóa nhân vật, bối cảnh & giọng đọc (Đã duyệt qua Pilot V5)
- **Nhân vật cố định (giữ nguyên Visual Lock EN trong `briefs/brand-guide.md`):**
  - **Minh:** Nhân viên văn phòng 27 tuổi bằng đất sét (tóc đen ngắn rối, kính tròn gọng đen, sơ mi trắng xắn tay, thẻ nhân viên dây xanh dương). Giọng tiếng Việt nam tự nhiên (`Hải Đăng`).
  - **Mỡ:** Anh chàng mèo đực mướp cam béo ú ở quán cà phê vỉa hè. **Voice Lock bắt buộc:** **VOICEVOX Shirakami Kotarou (白上虎太郎)** — giọng nam Nhật trẻ, dễ thương kiểu “một anh chàng mèo”, ngữ điệu giàu cảm xúc (ngán ngẩm / nhấn hài / lên giọng hỏi), **kèm 1 nhịp thở dài nhẹ tự nhiên (`ふぅ…`)** và **nhấn rõ đuôi `にゃー` (`nya/nyaa`) ở cuối mọi câu thoại**.
  - **Bắt buộc bản quyền nguồn giọng:** Mọi tập có thoại Mỡ bằng VOICEVOX bắt buộc ghi dòng `VOICEVOX:白上虎太郎` trong phần mô tả YouTube (`publish-pack.md`).
- **Bối cảnh lặp lại:** Dùng đủ **Bàn làm việc công sở** & **Quán cà phê vỉa hè** (ghế nhựa đỏ/xanh mini, tường vàng mù tạt, ly cà phê sữa đá, biển bìa carton `"CÀ PHÊ SỮA ĐÁ"`).

---

## 3. Quy chuẩn kịch bản, hình ảnh, phụ đề & âm thanh (Khóa chuẩn Pilot V5)
- **Thời lượng & nhịp kịch bản:** **45–55 giây**, **110–140 từ** lời thoại (mỗi câu `< 15 từ`), đúng 4 nhịp: Hook (`0–3s`) → Leo thang (`3–35s`) → Twist/Punchline (`35–49s`) → Cận mặt phán xét của Mỡ + CTA kích bình luận (`49–55s`).
  - Với mọi câu của Mỡ, Writer ghi rõ cả **lời đọc tiếng Nhật (có đánh dấu nhịp thở dài `ふぅ…` và đuôi `にゃー`)** lẫn **bản Vietsub ngắn gọn** để hiển thị phụ đề.
- **Hình ảnh & Chuyển động (KHÔNG dùng Google Flow — dựng cục bộ 0 đồng):**
  - Đúng Style Prefix & Suffix đất sét Aardman (`1080×1920`, H.264, nhịp chuyển động **`12fps`** đóng gói trong **`24fps`**).
  - **KHÔNG để hình khóa chết:** Bắt buộc cả **Minh** và **mèo Mỡ** đều có **chớp mắt tự nhiên** + **vi chuyển động stop-motion** (mày, miệng, tai mèo, tư thế).
- **Phụ đề:** **CHỈ 1 LỚP PHỤ ĐỀ LỜI THOẠI (Vietsub) DUY NHẤT** (`Baloo 2 ExtraBold`, căn giữa tuyệt đối **`x = 540`**, rộng `≤ 760 px`, đáy **`y ≤ 1440 px`**). **BỎ HẲN** hộp thẻ tóm tắt `scene["card"]` xếp chồng; chỉ giữ chữ đạo cụ tự nhiên trong bối cảnh.
- **Âm thanh:** Chỉ dùng BGM & SFX Foley thật từ **`assets/audio/`** (CẤM NumPy sine SFX), BGM mức `-22 dB` duck mượt dưới thoại, tổng loudness **`-14 LUFS` (±0.5 LU)**, true peak **`≤ -1.0 dBTP`**.

---

## 4. Chuỗi bàn giao & Kiểm duyệt
1. **Writer:** Bắt trend `last30days` (công khai) → viết & commit `scripts/2026-12-15-claymation-ep02.md` → báo Producer duyệt định vị.
2. **Producer:** Duyệt kịch bản → giao Studio dựng `production/2026-12-15-claymation-ep02/final_draft.mp4` (kèm `qa_blinks.jpg`, `technical_qa.json` và tệp nghe thử đoạn thoại Mỡ `review_mo.wav`).
3. **Producer nghe duyệt trực tiếp giọng Mỡ** → chuyển **GrowthQA** đối soát kỹ thuật, phụ đề, chớp mắt và đóng gói `publish-pack.md` (có `VOICEVOX:白上虎太郎`).
4. **Producer** trình Founder duyệt cuối trước khi lên lịch đăng **11:45 trưa 15/12/2026**.
