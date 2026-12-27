#!/usr/bin/env python3
"""Feature video (1080p30 H.264 MP4) from screen recordings made on the H96.

usage: make_video.py RECORDINGS_DIR OUT.mp4

The recordings are the box's own scanout captured over DRM (ffmpeg kmsgrab -> h264_rkmpp on the box),
so nothing on screen was slowed down by the recording. Names, as in SCENES below:
  01-setup.mkv   first start (GNOME Initial Setup), 1080p; idle frames are dropped
  sysinfo.mkv    terminal, 4K (cropped around the terminal)
  wifi.mkv bt.mkv cr_hevc.mkv cr_av1.mkv cr_vp9.mkv gl.mkv vk.mkv npu.mkv   1080p
Private names (Wi-Fi network, nearby Bluetooth devices) are pixelated; the boxes are in output (cropped, scaled) pixels.
Fonts: Barlow Condensed (OFL) from ./fonts or $FONTS, like make_hero.py.

The README GIF is this video at double speed:
  ffmpeg -i h96-ubuntu-features.mp4 -vf "setpts=PTS/2,fps=10,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" highlights.gif
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

REC, OUT = sys.argv[1], sys.argv[2]
FONTS = os.environ.get('FONTS', os.path.dirname(os.path.abspath(__file__)) + '/fonts/')
W, H, FPS, XF = 1920, 1080, 30, 0.45          # output size, rate, crossfade seconds
ACC = (233, 84, 32)                           # Ubuntu orange, as in the hero
f = lambda n, s: ImageFont.truetype(FONTS + n, s)
MARK = 'H96 MAX M9 / M9S  ·  UBUNTU 24.04'

# file, start, end (s in the recording), speed, crop w:h:x:y (or None), pixelate boxes, tag, headline, drop idle frames
# optional 'side': caption in a left column instead of across the bottom, so a whole window stays visible (the crop leaves
# about 520 px free on the left)
SCENES = [
    ('01-setup.mkv', 0, None, 1.0, '1600:900:0:130', [], 'FIRST START', 'Language, time zone and your account, like any Ubuntu', True, 'side'),
    ('sysinfo.mkv', 1.0, 6.5, 1.0, '1280:720:1312:735', [], 'UBUNTU 24.04 · KERNEL 6.12', 'Rockchip RK3576, GNOME on Wayland', False),
    ('wifi.mkv', 1.0, 5.0, 1.0, '1600:900:70:106', [(950, 668, 196, 52)], 'WI-FI 6', 'Wi-Fi in the standard GNOME Settings', False, 'side'),
    ('bt.mkv', 1.0, 5.5, 1.0, '1600:900:70:106', [(916, 372, 304, 450)], 'BLUETOOTH 5', 'Bluetooth in the standard GNOME Settings', False, 'side'),
    ('cr_hevc.mkv', 2.0, 8.0, 1.0, None, [], 'CHROMIUM · HARDWARE VIDEO', '4K60 HEVC decoded by the VPU in the browser', False),
    ('cr_av1.mkv', 2.0, 8.0, 1.0, None, [], 'CHROMIUM · HARDWARE VIDEO', 'AV1 4K60 on the same hardware decoder', False),
    ('cr_vp9.mkv', 2.0, 7.0, 1.0, None, [], 'CHROMIUM · HARDWARE VIDEO', 'VP9 4K60 too', False),
    ('gl.mkv', 0.5, 12.5, 1.0, None, [], 'OPENGL ES 3.2', 'Mali-G52 GPU, glmark2 score 338', False),
    ('vk.mkv', 0.5, 10.5, 1.0, None, [], 'VULKAN 1.3', 'Mali-G52 Vulkan driver, vkmark score 1460', False),
    ('npu.mkv', 2.0, 42.0, 1.7, None, [], 'NPU · 6 TOPS', 'Qwen3.5-2B chatting locally on the NPU, 7 tokens/s', False),
]


def caption_side(d, tag, head):
    for x in range(520):                                   # left gradient, gone before the window starts
        d.line((x, 0, x, H), fill=(10, 8, 12, int(150 * (1 - x / 520))))
    ft, fh, fm = f('BarlowCondensed-SemiBold.ttf', 38), f('BarlowCondensed-Black.ttf', 76), f('BarlowCondensed-SemiBold.ttf', 34)
    lines = ['']
    for w in head.split():
        t = (lines[-1] + ' ' + w).strip()
        if d.textlength(t, font=fh) <= 430: lines[-1] = t
        else: lines.append(w)
    y = (H - 90 - 80 * len(lines)) // 2
    tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((52, y, 52 + tw + 52, y + 56), 16, fill=ACC)
    d.text((78, y + 28), tag, font=ft, fill='white', anchor='lm')
    for k, t in enumerate(lines):
        d.text((50, y + 150 + 80 * k), t, font=fh, fill=(246, 244, 242), anchor='ls')
    d.text((52, 54), MARK, font=fm, fill=(235, 233, 230), anchor='lm')


def caption_png(path, tag, head, side=False):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, 'RGBA')
    if side:
        caption_side(d, tag, head); im.save(path); return
    for y in range(300):                                   # bottom gradient for legibility
        d.line((0, H - 300 + y, W, H - 300 + y), fill=(10, 8, 12, int(225 * (y / 300) ** 1.3)))
    ft, fh, fm = f('BarlowCondensed-SemiBold.ttf', 38), f('BarlowCondensed-Black.ttf', 76), f('BarlowCondensed-SemiBold.ttf', 34)
    tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((56, H - 208, 56 + tw + 52, H - 152), 16, fill=ACC)
    d.text((82, H - 180), tag, font=ft, fill='white', anchor='lm')
    d.text((52, H - 56), head, font=fh, fill=(246, 244, 242), anchor='ls')
    mw = d.textlength(MARK, font=fm)
    d.rounded_rectangle((W - mw - 80, 28, W - 28, 80), 14, fill=(0, 0, 0, 150))
    d.text((W - 54 - mw, 54), MARK, font=fm, fill=(235, 233, 230), anchor='lm')
    im.save(path)


def run(*a):
    subprocess.run(a, check=True)


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


tmp = tempfile.mkdtemp(prefix='h96vid-')
segs = []
for i, (fn, t0, t1, speed, crop, boxes, tag, head, decimate, *lay) in enumerate(SCENES):
    cap = os.path.join(tmp, 'cap%d.png' % i); caption_png(cap, tag, head, 'side' in lay)
    seg = os.path.join(tmp, 'seg%d.mp4' % i)
    trim = 'trim=start=%s%s,setpts=PTS-STARTPTS' % (t0, ':end=%s' % t1 if t1 else '')
    chain = [trim]
    if decimate: chain.append('mpdecimate=hi=64*12:lo=64*5:frac=0.33,setpts=N/%d/TB' % FPS)
    if speed != 1.0: chain.append('setpts=PTS/%s' % speed)
    chain.append('fps=%d' % FPS)
    if crop: chain.append('crop=%s' % crop)
    chain.append('scale=%d:%d:flags=lanczos,setsar=1' % (W, H))
    g = '[0:v]%s[b0]' % ','.join(chain); last = 'b0'
    for k, (x, y, w, h) in enumerate(boxes):              # pixelate: shrink + nearest-neighbour blow-up of the box
        g += ';[%s]split[m%d][p%d];[p%d]crop=%d:%d:%d:%d,scale=%d:%d,scale=%d:%d:flags=neighbor[q%d];[m%d][q%d]overlay=%d:%d[o%d]' % (
            last, k, k, k, w, h, x, y, max(1, w // 14), max(1, h // 14), w, h, k, k, k, x, y, k)
        last = 'o%d' % k
    g += ';[1:v]format=rgba,fade=t=in:st=0.25:d=0.35:alpha=1[c];[%s][c]overlay=0:0:shortest=1,format=yuv420p[v]' % last
    run('ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', os.path.join(REC, fn), '-loop', '1', '-i', cap,
        '-filter_complex', g, '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', seg)
    segs.append((seg, dur(seg))); print('%-14s %5.1f s' % (fn, segs[-1][1]), flush=True)

# join with crossfades, fade in from / out to black
args = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
for s, _ in segs: args += ['-i', s]
g, prev, off = '', '0:v', 0.0
for k in range(1, len(segs)):
    off += segs[k - 1][1] - XF
    g += '[%s][%d:v]xfade=transition=fade:duration=%s:offset=%.3f[x%d];' % (prev, k, XF, off, k); prev = 'x%d' % k
total = sum(d for _, d in segs) - XF * (len(segs) - 1)
g += '[%s]fade=t=in:st=0:d=0.6,fade=t=out:st=%.3f:d=0.8,format=yuv420p[v]' % (prev, total - 0.8)
args += ['-filter_complex', g, '-map', '[v]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-profile:v', 'high',
         '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT]
run(*args)
print(OUT, '%.1f s' % dur(OUT), os.path.getsize(OUT) // 1024, 'KiB')
