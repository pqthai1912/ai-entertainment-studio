#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 2 || ! -f "$1" || "$2" != *.mp4 || -e "$2" ]]; then
  echo 'Usage: bash tools/claymation_post.sh INPUT OUTPUT.mp4 (output must be new)' >&2
  exit 2
fi

ffmpeg_bin="${FFMPEG_BIN:-ffmpeg}"
ffprobe_bin="${FFPROBE_BIN:-ffprobe}"
if ! command -v "$ffmpeg_bin" >/dev/null || ! command -v "$ffprobe_bin" >/dev/null; then
  if [[ -x /d/OpenMontage/.runtime/ffmpeg/ffmpeg.exe && -x /d/OpenMontage/.runtime/ffmpeg/ffprobe.exe ]]; then
    ffmpeg_bin=/d/OpenMontage/.runtime/ffmpeg/ffmpeg.exe
    ffprobe_bin=/d/OpenMontage/.runtime/ffmpeg/ffprobe.exe
  else
    echo 'Set FFMPEG_BIN and FFPROBE_BIN or put both programs on PATH.' >&2
    exit 1
  fi
fi

input="$1"
output="$2"
# A Windows native ffmpeg needs a native path for MSYS temporary directories.
native_path() {
  if command -v cygpath >/dev/null; then cygpath -am -- "$1"; else realpath -- "$1"; fi
}

work="$(mktemp -d -- "$(dirname -- "$output")/.claymation.XXXXXXXX")"
trap 'rm -f -- "$work/loudnorm.log" "$work/output.mp4"; rmdir -- "$work"' EXIT
src="$(native_path "$input")"
dst="$(native_path "$work/output.mp4")"
video_duration="$("$ffprobe_bin" -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 "$src" | tr -d '\r')"
if [[ ! "$video_duration" =~ ^[0-9]+([.][0-9]+)?$ ]]; then
  video_duration="$("$ffprobe_bin" -v error -show_entries format=duration -of csv=p=0 "$src" | tr -d '\r')"
fi
if [[ ! "$video_duration" =~ ^[0-9]+([.][0-9]+)?$ ]] || ! awk -v n="$video_duration" 'BEGIN { exit !(n > 0) }'; then
  echo 'Cannot determine the duration of the input video.' >&2
  exit 1
fi
audio_stream="$("$ffprobe_bin" -v error -select_streams a:0 -show_entries stream=index -of csv=p=0 "$src")"
audio=(-an)
if [[ -n "$audio_stream" ]]; then
  target='loudnorm=I=-14:TP=-1.5:LRA=11'
  "$ffmpeg_bin" -hide_banner -nostdin -v info -i "$src" -map 0:a:0 \
    -af "$target:print_format=json" -f null - 2>"$work/loudnorm.log"
  measured() {
    awk -F '"' -v key="$1" '$2 == key { value = $4 } END { if (value == "") exit 1; print value }' "$work/loudnorm.log"
  }
  input_i="$(measured input_i)"
  audio=(-map 0:a:0 -c:a aac -b:a 192k -ar 48000)
  if [[ "$input_i" != -inf ]]; then
    input_tp="$(measured input_tp)"
    input_lra="$(measured input_lra)"
    input_thresh="$(measured input_thresh)"
    offset="$(measured target_offset)"
    audio+=(-af "$target:measured_I=$input_i:measured_TP=$input_tp:measured_LRA=$input_lra:measured_thresh=$input_thresh:offset=$offset:linear=true")
  else
    echo 'Audio is below the loudness measurement gate and will be preserved.' >&2
  fi
fi

"$ffmpeg_bin" -hide_banner -nostdin -v error -n -i "$src" -map 0:v:0 \
  -vf "setpts=PTS-STARTPTS,fps=12:start_time=0,tpad=stop=2:stop_mode=clone,fps=24,trim=duration=$video_duration,scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" \
  -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "${audio[@]}" -movflags +faststart "$dst"

# mv -n preserves an output created by a concurrent invocation.
mv -n -- "$work/output.mp4" "$output"
if [[ -e "$work/output.mp4" ]]; then
  echo 'Output already exists.' >&2
  exit 1
fi

