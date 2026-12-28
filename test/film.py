"""Puts the wallpaper's film and the recorded lamp colours into one drawn scene for the README.
Usage: python film.py <folder with sent.json, dusk.png and reef.png of aeri-room-ambience/test/film.py>
       <stack.mkv of aeri-wallpaper/test/film.py>   Makes all-in-one.gif in the folder."""
import os, subprocess, sys
work, film = map(os.path.abspath, sys.argv[1:3]); here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["room.py", work]; sys.path.insert(0, os.path.join(here, "../../aeri-room-ambience/test"))
from room import *
START, LEN, RATE, MW, MH, MX, MY = 3.75, 5.0, 12, 640, 360, 160, 92
big = {k: Image.open(os.path.join(work, k + ".png")) for k in ("dusk", "reef")}
def desk_at(im, t, k):
    """The desktop's own things in front of the film: icons and a plainly drawn player."""
    g = ImageDraw.Draw(im, "RGBA")
    for i, (n, c) in enumerate((("Notes", (240, 200, 90)), ("Photos", (110, 170, 240)), ("Games", (150, 220, 130)))):
        g.rounded_rectangle((18, 16 + i * 52, 44, 42 + i * 52), 6, fill=c + (235,)); g.text((31, 50 + i * 52), n, font=F(9), fill=(255, 255, 255, 230), anchor="mm")
    x, y, w, h = 396, 172, 236, 168
    g.rounded_rectangle((x - 3, y - 1, x + w + 3, y + h + 5), 12, fill=(0, 0, 0, 90)); g.rounded_rectangle((x, y, x + w, y + h), 10, fill=(24, 24, 30, 250)); g.text((x + 12, y + 13), "Aeri", font=F(10, True), fill=(210, 210, 220), anchor="lm")
    for i in range(3): g.ellipse((x + w - 42 + i * 12, y + 10, x + w - 36 + i * 12, y + 16), fill=(90, 90, 100))
    im.paste(Image.blend(big["dusk"], big["reef"], k).resize((72, 72), Image.LANCZOS), (x + 12, y + 28))
    g.text((x + 96, y + 38), "Paper Lanterns" if k < .5 else "Slow Current", font=F(13, True), fill=(240, 240, 245)); g.text((x + 96, y + 57), "The Example Band" if k < .5 else "Sample Artist", font=F(11), fill=(165, 165, 175))
    g.text((x + 96, y + 80), "Automix" if 0 < k < 1 else "Next: Slow Current" if k == 0 else "Next: Night Bloom", font=F(10), fill=(120, 220, 200) if 0 < k < 1 else (120, 120, 130))
    at = .93 + .01 * t if k < .5 else .02 + .006 * (t - START); g.rounded_rectangle((x + 12, y + 116, x + w - 12, y + 119), 1, fill=(70, 70, 80)); g.rounded_rectangle((x + 12, y + 116, x + 14 + (w - 26) * min(at, 1), y + 119), 1, fill=(235, 235, 240))
    c = x + w // 2; g.ellipse((c - 13, y + 129, c + 13, y + 155), fill=(235, 235, 240)); g.rectangle((c - 5, y + 136, c - 2, y + 148), fill=(24, 24, 30)); g.rectangle((c + 2, y + 136, c + 5, y + 148), fill=(24, 24, 30))
    for s in (-1, 1): g.polygon([(c + s * 32, y + 136), (c + s * 32, y + 148), (c + s * 42, y + 142)], fill=(200, 200, 210)); g.rectangle((c + s * 43 - 1, y + 136, c + s * 43 + 1, y + 148), fill=(200, 200, 210))
wall = Image.new("RGB", (W, H), (118, 114, 122)); r = ImageDraw.Draw(wall); r.rectangle((0, 494, W, H), fill=(92, 72, 60)); r.rectangle((0, 494, W, 497), fill=(130, 104, 88))
def tri2(x, up): return [(480 + (a - 467) * .8, 14 + (b - 112) * .8) for a, b in tri(x, up)]
def scene(t, frame):
    lt = d["lead"] + (t - START) * d["len"] / LEN; k = min(max((t - START) / LEN, 0), 1)
    cs, cl, cp = screen(strip(max(lt, 0))), screen(lamp(lt)), {n: screen(panel(n, lt)) for n, *_ in d["tri"]}
    light = Image.new("RGB", (W // S, H // S), (15, 14, 18)); q = lambda *v: tuple(x / S for x in v)
    def glow(shape, colour, blur, much):
        global light
        o = Image.new("RGB", (W // S, H // S)); shape(ImageDraw.Draw(o), tuple(int(v * much) for v in colour)); return ImageChops.add(light_[0], o.filter(ImageFilter.GaussianBlur(blur / S)))
    light_ = [light]
    light_[0] = glow(lambda g, c: g.rounded_rectangle(q(MX - 26, MY - 10, MX + MW + 26, MY + MH + 30), 8, fill=c), cs, 40, .8)
    light_[0] = glow(lambda g, c: g.ellipse(q(800, 210, 990, 480), fill=c), cl, 60, .8)
    for n, x, up in d["tri"]: light_[0] = glow(lambda g, c: g.polygon([(a / S, b / S) for a, b in tri2(x, up)], fill=c), cp[n], 30, .8)
    im = ImageChops.multiply(wall, light_[0].resize((W, H), Image.BICUBIC)); im = ImageChops.add(im, im.point(lambda v: int(v * .7))); g = ImageDraw.Draw(im)
    for n, x, up in d["tri"]:
        pts = tri2(x, up); cx, cy = sum(a for a, _ in pts) / 3, sum(b for _, b in pts) / 3; g.polygon([(cx + (a - cx) * .95, cy + (b - cy) * .95) for a, b in pts], fill=tuple(int(v * .92 + 12) for v in cp[n]))
    g.polygon([(MX + MW / 2 - 40, 494), (MX + MW / 2 + 40, 494), (MX + MW / 2 + 26, MY + MH), (MX + MW / 2 - 26, MY + MH)], fill=(20, 20, 24)); g.ellipse((MX + MW / 2 - 90, 486, MX + MW / 2 + 90, 502), fill=(24, 24, 28))
    g.rounded_rectangle((MX - 8, MY - 8, MX + MW + 8, MY + MH + 10), 8, fill=(16, 16, 19)); desktop = frame.resize((MW, MH), Image.LANCZOS); desk_at(desktop, t, k); im.paste(desktop, (MX, MY))
    g.rectangle((884, 340, 890, 490), fill=(40, 40, 44)); g.ellipse((858, 484, 916, 498), fill=(30, 30, 34)); g.polygon([(848, 340), (926, 340), (910, 276), (864, 276)], fill=tuple(int(v * .8 + 46) for v in cl))
    g.text((W - 14, H - 10), "Drawn scene with made-up songs", font=F(12), fill=(185, 175, 172), anchor="rs"); return im
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", film, "-vf", f"fps={RATE}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
gif = os.path.join(work, "all-in-one.gif"); mkv = gif[:-3] + "mkv"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RATE), "-i", "-", "-c:v", "libx264rgb", "-qp", "0", "-preset", "veryfast", mkv], stdin=subprocess.PIPE)
i = 0
while len(b := raw.stdout.read(960 * 540 * 3)) == 960 * 540 * 3:
    im = scene(i / RATE, Image.frombytes("RGB", (960, 540), b)); p.stdin.write(im.tobytes())
    if i in (6, 40, 74, 110): im.save(os.path.join(work, f"scene-{i}.png"))
    i += 1
p.stdin.close(); p.wait()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mkv, "-filter_complex", "hqdn3d=2:2:6:6,split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle", gif], check=True); print(i, os.path.getsize(gif) / 1e6, "MB")
