# Licenses

Back to the [README](../README.md).

The firmware image is a bundle of software from many projects, each under its own license:

| Component | License |
|---|---|
| Ubuntu 24.04 packages | each package's own license (mostly GPL, LGPL, MIT, BSD) |
| Linux kernel 6.12, U-Boot | GPL-2.0 |
| GNOME | GPL / LGPL |
| Chromium | BSD-3-Clause and others |
| FFmpeg 6.1 with ffmpeg-rockchip (rebuilt) | GPL-3.0-or-later (version-3 build, needed for Rockchip MPP) |
| Rockchip boot loaders, DDR init, BL31/OP-TEE, Mali GPU driver, RKNN runtime | Rockchip, binary only |
| AIC8800 Wi-Fi/Bluetooth firmware | AICSemi, binary only |
| vkmark (with RoboLegion's FPS box patch) | LGPL-2.1 |
| rknn_benchmark (Rockchip's rknpu2 example) | Apache-2.0 |
| YOLOv5s test model (Ultralytics, via Rockchip's rknpu2 examples) | AGPL-3.0 |

RoboLegion's own parts (the scripts, tools and docs in this repo) are under the
[MIT License](../LICENSE).
The cable photo in the install guide is by Matthius, CC BY-SA 4.0.
