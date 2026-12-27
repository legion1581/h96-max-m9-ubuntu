# Features

Back to the [README](../README.md). Measured numbers are in [BENCHMARKS.md](BENCHMARKS.md).

## Desktop and graphics

- **GNOME on Wayland**, drawn by the Mali-G52 GPU, with a hardware mouse cursor.
- **GPU:** OpenGL ES 3.2 and Vulkan 1.3 (Rockchip's Mali driver).
- **X11 too:** the "Ubuntu on Xorg" session runs Rockchip's patched X server, accelerated on the
  Mali; Weston is offered as a lighter session at the login screen.
- **Desktop OpenGL 2.1** for older apps and games: start them with `gl4es <app>` (gl4es on the
  Mali's OpenGL ES).

## Video

- **Hardware video decoding** up to 4K60: H.264, HEVC (also 10-bit), VP9, AV1 and JPEG, in
  GStreamer and in the browser.
- **Hardware video encoding:** H.264 and HEVC (two 4K streams at once) and JPEG.
- **Chromium with hardware video:** our own build with Rockchip's video patches. It plays 4K60
  H.264, HEVC, VP9 and AV1 on the hardware decoder, smoothly on a 4K desktop too, in fullscreen and
  in a window. Web pages run in Chromium's sandbox.
- **Videos app with hardware video:** GNOME's player (Totem) plays 4K60 on the video decoder and
  hands the frames straight to the desktop, with no copies (Rockchip's patches to GStreamer,
  mutter and Totem, rebuilt for Ubuntu 24.04).
- **10-bit video in the Videos app:** 4K 10-bit HEVC (HDR films) plays on the hardware decoder and
  is shown without conversion.
- **mpv and FFmpeg with hardware video:** Ubuntu's FFmpeg rebuilt with Rockchip's decoders
  (H.264, HEVC incl. 10-bit, VP9, AV1, MPEG-2, MJPEG), encoders (H.264, HEVC, MJPEG) and the RGA
  scaler, so FFmpeg-based apps decode on the hardware. mpv is patched to hand the decoded frames
  to the Mali GPU without copies and plays 4K60 smoothly (`sudo apt install mpv`).
- **Kodi with hardware video,** one command away: `sudo apt install robolegion-kodi`. Then pick
  "Kodi (TV mode)" at the login screen for Kodi on its own, full screen, with video sent straight
  to the display (4K HEVC 8- and 10-bit at about 20 % of one CPU core), or start Kodi from the app
  grid inside GNOME.
- **Screen recording on the video hardware:** GNOME's record button (Print or Ctrl+Shift+Alt+R,
  full screen or an area) records through the RGA and the H.264 encoder, with the desktop sound:
  30 fps from a 4K desktop with almost no CPU or GPU load.

## NPU

- **NPU:** 6 TOPS with Rockchip's RKNN runtime; runs LLMs with RKLLM (Qwen3.5-2B at 5–7 tokens/s;
  models are not included in the image).

## Connections, sound and remote

- **Wi-Fi 6 and Bluetooth**, Gigabit Ethernet, USB 3.
- **Sound:** HDMI, the 3.5 mm jack and the optical S/PDIF output, named as such in the Sound
  settings; HDMI is the default.
- **Any IR remote:** the UGOOS remote and the H96 remote codes from the stock firmware work out of
  the box; `sudo remote-learn` teaches it any other.
- **Sleep:** the remote's Power button puts the box to sleep and the front LED turns red; any
  remote button, or a USB keyboard or mouse, wakes it. Holding Power switches it off.

## System

- **First-boot setup:** Ubuntu's own setup screens for language, keyboard, time zone and your user.
  English is the default; German, French, Spanish, Italian, Portuguese, Russian, Ukrainian, Polish,
  Dutch, Turkish, Chinese, Japanese, Korean and Arabic are installed with their translations, all
  99 keyboard layouts, and input methods for Chinese (Pinyin, Chewing), Japanese (Mozc) and Korean
  (Hangul).
- **Boot splash:** the RoboLegion logo stays on screen until the login screen, with the image
  version and the current boot step in the corner.
- **Safe updates:** `apt upgrade` updates Ubuntu but never replaces Rockchip's drivers, kernel or
  boot loader with Ubuntu's.
- **Kernel updates through apt:** the Rockchip kernel is a package (`linux-image-rk3576`); a new
  one is written to the boot partition, checked, and the previous boot image kept
  (`sudo rk-boot-update --restore` goes back).
- **Kernel headers for module builds:** `sudo apt install linux-headers-rk3576` builds out-of-tree
  and DKMS modules on the box.
- **RoboLegion Test:** an app that checks every feature on your box (GPU, Vulkan, video, NPU,
  Wi-Fi, Bluetooth, sound, LED, remote, sleep) and shows live
  numbers; see [USAGE.md](USAGE.md#testing-your-box).
