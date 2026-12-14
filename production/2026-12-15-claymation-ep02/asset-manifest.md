# Minh & Mỡ · Tập 2 — Mang cơm nhà tiết kiệm 40 nghìn

Nguồn thoại và nhịp tám cảnh lấy từ kịch bản `6ff217a`. Hình nguồn được tạo từ ảnh tham chiếu nhân vật, ánh sáng và đạo cụ của Pilot V5 bằng ImageGen. Tám ảnh dựng được lưu trong `visuals/`, kèm prompt và vị trí từng cảnh trong `storyboard.json`. Mi mắt, tai, tay và chuyển động máy được dựng tại máy theo các mốc trong `motion.json`.

| Tệp | Nội dung |
| --- | --- |
| `final_draft.mp4` | Bản dựng 51 giây, 1080×1920, H.264, 12 nhịp chuyển động mỗi giây trong video 24 fps. |
| `subtitles.srt`, `audio/voice_timing.json` | 14 cue Vietsub, một lớp Baloo 2 ExtraBold. |
| `qa_blinks.jpg`, `qa_frames.jpg` | Khung trích từ bản xuất để rà chớp mắt và hình của tám cảnh. |
| `technical_qa.json`, `review_00-39_00-51.wav` | Báo cáo kỹ thuật và đoạn nghe 12 giây trích từ bản MP4. |

## Giọng và âm thanh

- Minh dùng **Hải Đăng** từ VieNeu-TTS cục bộ. Ba câu tiếng Nhật của Pilot đã khóa danh tính giọng Mỡ cho series. Tập này dùng hai câu thoại của **Shirakami Kotarou** từ VOICEVOX 0.16.4, giữ một tiếng thở «ふぅ…» trước câu chốt và để tiếng mèo kêu mở cảnh CTA.
- Dòng ghi công cho mô tả YouTube là `VOICEVOX:白上虎太郎`. [Điều khoản thư viện giọng](https://github.com/VOICEVOX/voicevox_vvm#白上虎太郎)
- Nhạc nền `bgm_kitchen_banter_acoustic.mp3` ở mức −22 dB dưới thoại, giảm dần về im lặng từ 39,70 đến 39,85 giây.
- Foley văn phòng gồm `sfx_pop_cork.mp3`, `sfx_office_keyboard_tap.mp3`, `sfx_office_mouse_click.mp3`, `sfx_comedy_guitar_pluck.mp3` và `sfx_office_chat_ping.mp3`.
- Foley quán và kết tập gồm `sfx_transition_whoosh_soft.mp3`, `sfx_cafe_glass_clink.mp3`, `sfx_cat_purr_cozy.mp3`, `sfx_comedy_woodblock_slip.mp3`, `sfx_comedy_pizzicato_drop.mp3`, `sfx_comedy_rimshot.mp3` và `sfx_cat_mew_short.mp3`. [Danh mục nguồn BGM và Foley](../../assets/audio/MANIFEST.md)

Chạy `build_ep02.py` từ thư mục tập bằng Python có NumPy, Pillow và FFmpeg/FFprobe trong PATH. Nếu cần tái tạo Vietsub, timeline và track thoại từ các WAV nguồn đang lưu trong `audio/takes/`, chạy `prepare_ep02.py` trước bước dựng.
