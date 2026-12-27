# RK3576 loader without the 32 MB read limit

`rk3576-loader-noreadlimit.bin` is Rockchip's RK3576 loader (DDR init v1.12) with a patched
**usbplug**, the small USB program the loader runs in Maskrom mode.

The stock usbplug answers every read beyond the first 32 MB of the eMMC with filler bytes, so
`rkdeveloptool rl` can't make a backup. The patch removes that limit; writing is unchanged.

The loader only runs in RAM (`rkdeveloptool db`). Nothing is written to the box unless you flash a
loader yourself (`rkdeveloptool ul` / `upgrade_tool ul`).

```sh
# box in Maskrom mode (from Loader mode: sudo rkdeveloptool rd 3)
sudo rkdeveloptool db rk3576-loader-noreadlimit.bin
sudo rkdeveloptool rl 0 10476544 h96-android-system.img
sudo rkdeveloptool rd
```

U-Boot's own download mode (Loader mode) in H96's Android firmware keeps the 32 MB limit; use
Maskrom for backups. The U-Boot in this Ubuntu image has the limit removed.
