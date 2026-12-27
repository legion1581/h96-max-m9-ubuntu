# Measured on the box

Back to the [README](../README.md).

| Test | Result |
|---|---|
| Video decode, 4K (MPP) | H.264 118 fps · HEVC 188 fps · HEVC 10-bit 167 fps · VP9 179 fps · AV1 155 fps |
| Video encode (MPP) | H.264 / HEVC 1080p ~69 fps, 4K ~23 fps per stream; JPEG 4K 34 fps |
| GPU | glmark2-es2 1143 · vkmark 2132 |
| NPU (Rockchip's rknn_benchmark) | MobileNet v1 411 fps · YOLOv5s 640×640 48 fps on one core, 84 fps with a job per core; 24 → 47 fps from 300 to 950 MHz |
| NPU, LLM (RKLLM 1.3.1, W4A16) | Qwen3.5-0.8B 12.5 tokens/s · Qwen3.5-2B 6.9 tokens/s on short answers, 4.9 on long ones |
| Chromium, 4K60 clips | H.264 / HEVC / VP9 / AV1 on the hardware decoder, 0–2 % of frames dropped on a 4K desktop |
| Videos (Totem), 4K60 clips | H.264 / HEVC / VP9 / AV1 on the hardware decoder, zero-copy to the desktop |
| FFmpeg, 4K (`-hwaccel rkmpp`) | decode H.264 109 fps · HEVC 187 · HEVC 10-bit 169 · VP9 185 · AV1 155; HEVC → H.264 transcode 34 fps; 4K → 1080p on RGA 137 fps |
| mpv, 4K60 clips | H.264 / HEVC / HEVC 10-bit / VP9 / AV1, 0–1 frames dropped, ~35 % of one core |
| Kodi, 4K60 clips | H.264 / HEVC / VP9 / AV1 on the hardware decoder, straight to a display plane, ~60 fps; HEVC 10-bit at 61 Mbit/s ~30 % of one core (TV mode) |
| Desktop OpenGL via gl4es | OpenGL 2.1, glxgears at the 60 Hz refresh rate |
