#!/usr/bin/env python3
"""Stick War: Magnet Arena ikonu v2 - koyu siluet stickman + mıknatıs"""
from PIL import Image, ImageDraw
import math, os

S = 1024
OUT = "/home/ubuntu/stickwar-apk/app/src/main/res"

def gradient_bg():
    img = Image.new("RGB", (S, S))
    top = (23, 32, 48)
    bot = (9, 12, 19)
    d = ImageDraw.Draw(img)
    for y in range(S):
        t = y / S
        c = tuple(int(top[i] + (bot[i]-top[i])*t) for i in range(3))
        d.line([(0, y), (S, y)], fill=c)
    return img

def draw_scene(foreground_only=False):
    if foreground_only:
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        sc = 0.70
    else:
        img = gradient_bg().convert("RGBA")
        sc = 1.0
    d = ImageDraw.Draw(img, "RGBA")
    off = (S - S*sc)/2
    def P(x, y):
        return (off + x*sc, off + y*sc)
    def W(w):
        return max(4, int(w*sc))

    if not foreground_only:
        # altın arena halkası / güneş
        cx, cy = P(470, 460)
        r = 335*sc
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(245, 158, 11, 255))
        r2 = r*0.82
        d.ellipse([cx-r2, cy-r2, cx+r2, cy+r2], fill=(251, 191, 36, 255))
        # zemin
        _, fy = P(0, 838)
        d.rectangle([0, fy, S, S], fill=(13, 17, 24, 255))
        d.line([(0, fy), (S, fy)], fill=(245, 158, 11, 255), width=W(12))

    DARK = (15, 23, 42, 255)   # siluet
    lw = W(30)

    # arka kol (yumruk, arkada)
    a = P(405, 450); b = P(280, 520); c = P(200, 440)
    d.line([a, b, c], fill=DARK, width=lw, joint="curve")
    fx, fy = c
    d.ellipse([fx-34*sc, fy-34*sc, fx+34*sc, fy+34*sc], fill=DARK)

    # arka bacak
    hip = P(390, 580); kn = P(310, 710); ft = P(250, 830)
    d.line([hip, kn, ft], fill=DARK, width=lw, joint="curve")
    fx, fy = ft
    d.line([(fx, fy), (fx+78*sc, fy)], fill=DARK, width=W(22))

    # gövde
    neck = P(415, 400)
    d.line([neck, hip], fill=DARK, width=W(34))

    # kafa
    hx, hy = P(425, 305); hr = 92*sc
    d.ellipse([hx-hr, hy-hr, hx+hr, hy+hr], outline=DARK, width=W(26))
    ex = hx + 30*sc
    d.ellipse([ex-10*sc, hy-16*sc, ex+10*sc, hy+4*sc], fill=(245, 158, 11, 255))

    # ön kol - ileri yumruk
    a = P(418, 455); b = P(560, 490); c = P(670, 425)
    d.line([a, b, c], fill=DARK, width=lw, joint="curve")
    fx, fy = c
    d.ellipse([fx-36*sc, fy-36*sc, fx+36*sc, fy+36*sc], fill=DARK)

    # ön bacak - tekme
    kn = P(540, 660); ft = P(710, 610)
    d.line([hip, kn, ft], fill=DARK, width=lw, joint="curve")
    fx, fy = ft
    d.line([(fx, fy), (fx+84*sc, fy-8*sc)], fill=DARK, width=W(22))

    # --- mıknatıs (yumruğun önünde, sağ üst) ---
    mx, my = P(760, 340)
    mw, mh = 105*sc, 105*sc
    bbox = [mx-mw, my-mh, mx+mw, my+mh]
    d.arc(bbox, start=180, end=360, fill=(220, 38, 38, 255), width=W(56))
    d.arc(bbox, start=205, end=335, fill=(248, 250, 252, 255), width=W(15))
    tw = W(56)
    for tx in (mx-mw, mx+mw):
        d.rectangle([tx-tw/2, my, tx+tw/2, my+mh*0.95], fill=(226, 232, 240, 255))
        d.rectangle([tx-tw/2, my+mh*0.58, tx+tw/2, my+mh*0.95], fill=(148, 163, 184, 255))
    # mavi kıvılcımlar
    for ang, ln in [(25, 64), (-20, 56), (70, 50), (-65, 54), (115, 46)]:
        a1 = math.radians(ang)
        x1 = mx + (mw+34*sc)*math.cos(a1); y1 = my - 20*sc - (mh*0.4)*math.sin(a1)
        x2 = mx + (mw+34*sc+ln*sc)*math.cos(a1); y2 = y1 - ln*0.4*sc
        d.line([(x1, y1), (x2, y2)], fill=(56, 189, 248, 255), width=W(14))
    # çekim halkaları (mıknatıs çevresinde, taşmayan)
    for rr, al in [(165, 110), (205, 55)]:
        d.ellipse([mx-rr*sc, my-rr*sc, mx+rr*sc, my+rr*sc], outline=(56, 189, 248, al), width=W(7))

    return img

sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
full = draw_scene(False)
fg = draw_scene(True)
for dens, px in sizes.items():
    ddir = os.path.join(OUT, f"mipmap-{dens}")
    os.makedirs(ddir, exist_ok=True)
    full.resize((px, px), Image.LANCZOS).save(os.path.join(ddir, "ic_launcher.png"))
    full.resize((px, px), Image.LANCZOS).save(os.path.join(ddir, "ic_launcher_round.png"))
    fg.resize((px, px), Image.LANCZOS).save(os.path.join(ddir, "ic_launcher_foreground.png"))

prev_dir = "/home/ubuntu/stickwar-apk/preview"
os.makedirs(prev_dir, exist_ok=True)
full.resize((512, 512), Image.LANCZOS).save(os.path.join(prev_dir, "icon-512.png"))
print("ICON_V2_OK")
