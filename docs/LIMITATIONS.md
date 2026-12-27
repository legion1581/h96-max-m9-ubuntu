# Known limitations

Back to the [README](../README.md).

## Updates

- **Nothing updates by itself.** Run `sudo apt update && sudo apt upgrade` right after setup and now
  and then after that. The 1.0.14 image ships an older Chromium without the sandbox and with
  dropped frames on a 4K desktop; the first upgrade replaces it.
- **Our own builds follow later.** Chromium, GStreamer, FFmpeg, mpv, libva, mutter, Totem and the X
  server get security and other fixes only after we rebuild and publish them.

## Chromium

- **Sandbox:** web pages run in it. The graphics and network processes don't, because hardware
  video needs direct access to the video devices.
- **Video calls** encode in software.
- **Leaving fullscreen video** on a 4K desktop freezes the picture for 0.2 to 0.3 seconds.

## Other video players and OpenGL

- **mpv** uses its fast scaling profile (`/etc/mpv/mpv.conf`): the high-quality scalers drop frames
  at 4K. Its newer `gpu-next` output shows a purple picture on this GPU.
- **VLC** (not included) decodes 4K in software and stutters; use Videos, mpv or Kodi.
- **Desktop OpenGL** works only through `gl4es`, which copies each frame to the window, so it suits
  older and lighter apps.

## Hardware

- **Sleep** is the light kind, so that any IR remote, USB keyboard or mouse can wake the box. Deep
  sleep would save more power but wakes only from the remote, so it isn't used.
- **No real-time clock:** the time is set from the network at every boot.
- **Storage:** the system partition is 14 GB; the rest of the eMMC is mounted at `/userdata`.
- **Bluetooth remotes** pair in GNOME's Bluetooth settings; there is no automatic pairing screen
  like on Android.
- **Log messages:** HDMI audio logs a burst of channel-map errors when the sound service starts.
  They're harmless.
