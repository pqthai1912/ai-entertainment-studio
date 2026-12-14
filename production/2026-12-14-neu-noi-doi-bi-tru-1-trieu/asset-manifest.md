# Bàn giao Tập 1 — Nếu mỗi lần nói dối bị trừ 1 triệu đồng?

Bản V2 dành cho GrowthQA. Tại cảnh 05, nhãn sau bong bóng kẹt xe đổi thành “Suýt mất 1 triệu”. Bản V1 lưu tại revisions/v1/final_draft.mp4. Kịch bản duyệt tại `scripts/2026-12-14-neu-noi-doi-bi-tru-1-trieu.md`.

| Tệp | Nội dung |
| --- | --- |
| `final_draft.mp4` | Bản dọc 49 giây, phụ đề tiếng Việt gắn vào hình. |
| `storyboard.json` | 14 cảnh có mốc vào/ra, lời đọc và prompt hình ảnh bằng tiếng Anh. |
| `subtitles.srt` | 14 cue được tính từ những đoạn lời đọc thực tế. |
| `visuals/A1.png` đến `visuals/D4.png` | 16 khung hình từ ImageGen. Loạt A giữ căn phòng của Minh, B là văn phòng, C là pantry, cổng tòa nhà và cảnh CTA, D là các khung giờ 23:00 và cảnh cận của cú lật. B3 được làm sạch để dựng bong bóng kẹt xe thành lớp chuyển động riêng. |
| `clips/01.mp4` đến `clips/14.mp4` | 14 clip từng cảnh. Chuyển động thực hiện bằng camera ảo, cắt sang chi tiết và hiệu ứng đồ họa trên khung hình phong cách 3D. |
| `audio/voiceover.wav`, `audio/voice_timing.json`, `audio/tts/` | Giọng tổng hợp VieNeu-TTS v3 Turbo, preset Hải Đăng, và các câu nguồn cùng mốc ghép. |
| `audio/music.wav`, `audio/sfx.wav`, `audio/mix.wav` | Nhạc pizzicato/funk và hiệu ứng âm thanh tổng hợp riêng cho tập. Nhạc kết thúc ở 38,00 giây. |
| `fonts/WorkSans-*.ttf`, `fonts/WorkSans-OFL.txt` | Phông Work Sans và giấy phép OFL dùng cho phụ đề và chữ trong cảnh. |
| `technical_qa.json`, `qa_frames.jpg` | Thông số đo, SHA-256 và 18 khung hình trích trực tiếp từ bản MP4. |
| `build_episode.py`, `generate_voice.py` | Mã dựng Python/FFmpeg và mã tạo/tính thời điểm cho lời đọc. |

Preset giọng đi kèm mô hình được tác giả cho phép sử dụng cho nội dung thương mại theo Apache-2.0. [VieNeu-TTS v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)

## Dựng lại

Dùng Python có Pillow và NumPy, cùng FFmpeg và FFprobe trong PATH. Từ thư mục này chạy `python build_episode.py --force-clips` để render lại và kiểm tra bản MP4. Khi làm lại phần giọng, chạy `generate_voice.py` bằng Python có VieNeu-TTS và mô hình v3 Turbo ONNX.


