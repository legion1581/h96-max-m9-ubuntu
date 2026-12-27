# Ubuntu 24.04 for the H96 Max M9 / M9S

![Ubuntu 24.04 on the H96 Max M9](docs/images/hero.jpg)

Turn the H96 Max M9 or M9S TV box (Rockchip RK3576) into a small Ubuntu computer, with the GPU,
video hardware and NPU all working.

**[Download the image](../../releases/latest)** · **[Install guide](docs/INSTALL.md)**

> [!WARNING]
> Installing erases Android. Back it up first; the install guide shows how.
> Only for the **M9 and M9S**: other H96 Max models use different chips.

![A tour of the box: first start, Wi-Fi, Bluetooth, 4K video, OpenGL ES, Vulkan and an LLM on the NPU](docs/images/highlights.gif)

[Watch the full video](docs/images/h96-ubuntu-features.mp4)

## What works

| | |
|---|---|
| **Desktop** | Ubuntu 24.04 LTS, GNOME on Wayland, Linux 6.12 |
| **Graphics** | Mali-G52 with OpenGL ES 3.2 and Vulkan 1.3 |
| **Video** | 4K60 hardware decoding (H.264, HEVC, VP9, AV1) in Chromium and the Videos app; Kodi and mpv through apt |
| **Recording** | Hardware H.264 and HEVC encoding, including GNOME's screen recorder |
| **NPU** | 6 TOPS, runs vision models and small LLMs |
| **Connections** | Wi-Fi 6, Bluetooth, Gigabit Ethernet, USB 3 |
| **Sound** | HDMI, 3.5 mm jack, optical S/PDIF |
| **Remote** | Works with IR remotes, including sleep and wake |
| **Updates** | `sudo apt upgrade`, kernel included |

## Install

1. [Download](../../releases/latest) and unpack the image.
2. Connect the box to a computer with a USB A-to-A cable and enter Loader mode, by pressing the
   button inside the 3.5 mm jack with a toothpick.
3. Back up Android, then flash the image.
4. Follow Ubuntu's setup screens on the TV.
5. Run `sudo apt update && sudo apt upgrade` once, to get the newest Chromium and other fixes.

Each step is explained in the [install guide](docs/INSTALL.md), including the way back to Android.

## Good to know

- Updates are never installed automatically: run the same upgrade command now and then.
- Chromium and the video apps are our own builds, so their fixes arrive when we publish new ones.
- Desktop OpenGL apps need `gl4es`; the GPU driver itself has only OpenGL ES and Vulkan.

[All known limitations](docs/LIMITATIONS.md)

## More

- [Features in detail](docs/FEATURES.md)
- [Using the box](docs/USAGE.md): updates, extra apps, remotes, the built-in hardware test
- [Benchmarks](docs/BENCHMARKS.md)
- [Licenses](docs/LICENSES.md)

## Credits

Made by [RoboLegion](https://robolegion.com), on top of Ubuntu and Rockchip's Linux SDK. Scripts and
docs here are [MIT](LICENSE); the image contains software under
[other licenses](docs/LICENSES.md). Demo video: *Big Buck Bunny*, © Blender Foundation, CC BY 3.0.
