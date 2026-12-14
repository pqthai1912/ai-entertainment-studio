# Bàn giao Tập 2 — Công ty chỉ tuyển người nói thật

Bản dựng dọc từ `scripts/2026-12-14-cong-ty-chi-tuyen-nguoi-noi-that.md`, commit Producer duyệt `5ed16bf`. Bản V2 cập nhật lời đọc và phụ đề cảnh 05 theo commit dddc782 của Writer. V1 lưu ở revisions/v1/final_draft.mp4.

| Tệp | Nội dung |
| --- | --- |
| `final_draft.mp4` | Bản dọc 49 giây có phụ đề tiếng Việt gắn vào hình. |
| `storyboard.json`, `subtitles.srt` | 14 cảnh, mốc thoại, nội dung từng lớp chữ, prompt tiếng Anh và 14 cue phụ đề. |
| `visuals/A1.png` đến `visuals/D4.png` | 16 khung hình ImageGen. Tập này giữ nhận diện nhân vật từ Tập 1, đổi Minh sang sơ mi trắng theo kịch bản và đưa cả ba vào cùng phòng phỏng vấn. |
| `clips/01.mp4` đến `clips/14.mp4` | 14 clip có chuyển động máy ảo, cắt cận chi tiết và hiệu ứng lớp. Kim máy, đèn cảnh báo và đám khói hoạt hình được dựng riêng. |
| `audio/voiceover.wav`, `audio/voice_timing.json`, `audio/tts/` | Lời đọc Hải Đăng từ VieNeu-TTS v3 Turbo và mốc âm thanh theo từng cảnh. |
| `audio/music.wav`, `audio/sfx.wav`, `audio/mix.wav` | Nhạc jazz/funk và hiệu ứng tạo riêng cho tập, nhạc dừng từ 30,00 giây. |
| `technical_qa.json`, `qa_frames.jpg` | Số đo trên file xuất, SHA-256 và ảnh rà các mốc chính. |
| `build_episode.py`, `generate_voice.py`, `fonts/` | Script dựng và tạo giọng, cùng phông Work Sans và giấy phép OFL. |

Giọng đọc dùng preset Hải Đăng, cùng preset với Tập 1. [Trang mô hình VieNeu-TTS v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)

Dựng lại bằng `python build_episode.py --force-clips` từ thư mục này với Python có Pillow, NumPy và FFmpeg/FFprobe trong PATH. Lệnh dựng dùng các WAV nguồn đã lưu.

