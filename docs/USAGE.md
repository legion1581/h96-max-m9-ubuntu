# Using the box

Back to the [README](../README.md).

## First start

The box starts in Ubuntu's setup screens: language, keyboard, time zone, Wi-Fi, then your user
name and password. That user is an administrator (`sudo`). Root has no password and no SSH key.

```sh
ssh <your-user>@<box-ip>          # after the setup, with the password you chose
```

## Extra apps

```sh
sudo apt install robolegion-kodi          # Kodi; pick "Kodi (TV mode)" at the login screen
sudo apt install mpv                      # mpv with hardware video
sudo apt install linux-headers-rk3576     # build kernel modules on the box
gl4es <app>                               # run an older desktop-OpenGL app
```

## Updates

Nothing is fetched or installed in the background, and there is no update popup. Update by hand when
you choose:

```sh
sudo apt update && sudo apt upgrade
```

- **Where packages come from:** Ubuntu's archive plus the RoboLegion repository
  (`apt.home.robolegion.com`). Ours carries Rockchip's packages (Mali driver, MPP, RGA, GStreamer
  plugin, camera, Chromium, gl4es) and the Ubuntu packages rebuilt with Rockchip's patches
  (GStreamer, FFmpeg, mpv, libva, mutter, Totem, the X server; version suffix `+rk1`). apt always
  prefers our builds.
- **What is blocked:** Ubuntu's kernels, GRUB, U-Boot, flash-kernel, snapd and Mesa's Vulkan
  drivers, so an upgrade can't replace the Rockchip parts.
- **Kernel:** `linux-image-rk3576` comes from our repository. Installing a new one writes the boot
  partition; `sudo rk-boot-update --restore` puts the previous boot image back.
- **Don't run `do-release-upgrade`** to a newer Ubuntu.
- **Image version:** `cat /etc/h96max-release`. New images are published as
  [releases](../../../releases).

## Remotes

```sh
sudo remote-learn --show           # print the codes an unknown remote sends
sudo remote-learn myremote         # learn a remote button by button; it stays active
```

## Testing your box

Open **RoboLegion Test** in the app grid (or run `sudo robolegion-test`) and pick **0** to run
everything, about 6 minutes. The GPU tests open a 1280×720 window with the frame rate on screen,
the video tests count frames live and play each clip on the TV, and the NPU test runs Rockchip's
benchmark on each NPU core while showing their load, clock and voltage. A few tests need you: the
sound outputs, the LED, the remote and sleep. Each run saves a report in `/var/log/robolegion-test/`.

```sh
sudo robolegion-test --list        # the tests
sudo robolegion-test gpu npu       # just these
sudo robolegion-test --auto        # only the ones that need nobody at the box
```
