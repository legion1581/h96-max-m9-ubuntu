# Installing

The image is flashed over USB with the box in Rockchip **Loader** or **Maskrom** mode. Flashing
erases the box. The per-device data in Rockchip's vendor storage (Wi-Fi/Bluetooth MAC, serial
number) is not touched.

## What you need

- A **USB A-to-A cable**: the same flat USB-A plug on both ends (photo below).
- A **toothpick** for the button hidden inside the box's 3.5 mm jack. Wood or plastic, not metal.
- A USB port **directly on the computer**. USB hubs and front-panel ports often drop the
  connection mid-flash (`error -71` in `dmesg` on Linux).
- Rockchip's tools:
  - Linux: `rkdeveloptool` (backup and restore) and `upgrade_tool` (flashing the image, free from
    Rockchip's [rkbin repository](https://github.com/rockchip-linux/rkbin/tree/master/tools))
  - Windows: `RKDevTool` and Rockchip's `DriverAssistant`
- The image from the [releases](../../../releases), unpacked (see the release notes).

<img src="images/usb-a-to-a-cable.jpg" width="420" alt="A black USB cable with a USB-A plug on both ends">

<sub>USB A-to-A cable. Photo: [Matthius, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cable_USB_r%C3%A9seau_lien_local.png),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), cropped.</sub>

## 1. Enter Loader mode

### With the cable and a toothpick

This works both from H96's Android and from this Ubuntu image.

1. Unplug the box's power.
2. Connect the USB A-to-A cable: one end to the computer, the other to the USB 2.0 port on the back
   of the box.
3. Push the toothpick gently into the round 3.5 mm audio jack until you feel the button at the end
   click. Keep it pressed.
4. Plug the power back in and keep pressing for about 3 seconds, then let go.
5. Check that the computer sees the box: `sudo rkdeveloptool ld` lists a *Loader* device (USB
   `2207:350e`). On Windows, `RKDevTool` shows *Found One LOADER Device*.

If nothing shows up, repeat the steps with the box's other USB port, or another port on the computer.

### Without the button

- **From Android** (USB debugging on): `adb reboot loader`.
- **From this Ubuntu image:** `sudo reboot loader`.

### Loader or Maskrom

The list can also say *Maskrom*, the mode built into the chip itself. Both work for flashing. The
backup below needs Maskrom; `sudo rkdeveloptool rd 3` switches to it from Loader mode.

## 2. Back up the Android firmware

Make an image of the eMMC before anything else and keep it safe: it is the way back to Android
with your own box's data.

In Loader mode the box only lets the computer read the first 32 MB (everything beyond comes back
as filler), so the backup is read in **Maskrom** mode with the loader from
[`tools/loader-noreadlimit`](../tools/loader-noreadlimit):

```sh
sudo rkdeveloptool rd 3                       # Loader -> Maskrom (skip if already in Maskrom)
sudo rkdeveloptool db tools/loader-noreadlimit/rk3576-loader-noreadlimit.bin
sudo rkdeveloptool rl 0 10476544 h96-android-system.img    # 5.4 GB: everything but userdata
sudo rkdeveloptool rd                         # restart
```

That covers the boot loader, kernel, system and the box's settings partitions, but not Android's
`userdata` (installed apps and their data). If `db` reports a failure, run it again.

## 3. Flash

Linux:

```sh
unxz h96max-*ubuntu-24.04-*-update.img.xz
sudo ./upgrade_tool uf h96max-*ubuntu-24.04-*-update.img
```

Windows: in `RKDevTool` open *Upgrade Firmware*, choose *Firmware* → the `.img`, then *Upgrade*.

The tool writes all partitions and restarts the box (about 10 minutes). If it stops with a
communication error, move the cable to another port on the computer, enter Loader or Maskrom mode
again and repeat.

## 4. First start

The first start takes a minute longer: the system partition grows to its full size. Then Ubuntu's
setup screens ask for language, keyboard, time zone, Wi-Fi, and your user name and password. After
that the GNOME desktop starts.

- Update once: `sudo apt update && sudo apt upgrade`. It brings the newest Chromium and other fixes.
- `cat /etc/h96max-release` shows the image version.
- SSH: `ssh <your-user>@<box-ip>` with the password from the setup.

## Going back to Android

Enter Maskrom mode as in step 1 and write the backup back:

```sh
sudo rkdeveloptool db tools/loader-noreadlimit/rk3576-loader-noreadlimit.bin
sudo rkdeveloptool wl 0 h96-android-system.img
sudo rkdeveloptool rd
```

The `userdata` partition still holds Ubuntu's files, so Android may ask for a factory reset on its
first start; accept it. H96's stock firmware for the M9 (`H96_MAX_M9_RZX…IMG`) can also be
flashed like the Ubuntu image in step 3.

## If the box doesn't start

Enter Maskrom or Loader mode with the button (step 1) and flash the image again.
