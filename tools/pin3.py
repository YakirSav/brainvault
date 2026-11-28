"""BrainVault pins per PIN_RULES.md (2026-11-28): big number-led headline, real product hero,
3 stat circles, short CTA, logo bottom-left, sticker for guides. 1000x1500."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
SITE = "/home/claude/brainvault"; FD = "/home/claude/fonts"
FRED = f"{FD}/Fredoka%5Bwdth%2Cwght%5D.ttf"; OUT = f"{FD}/Outfit%5Bwght%5D.ttf"; JAK = f"{FD}/PlusJakartaSans%5Bwght%5D.ttf"
W, H = 1000, 1500
RED = (178, 22, 40); RED2 = (120, 10, 24); GREEN = (20, 104, 60); CREAM = (255, 248, 236); GOLD = (240, 192, 80)
FOREST = (30, 72, 56); NAVY = (28, 44, 74); TERRA = (178, 84, 52)

def font(p, s, w=700):
    f = ImageFont.truetype(p, s)
    try:
        axes = f.get_variation_axes()
        vals = [w if a['name'] in (b'Weight', 'Weight') else a['default'] for a in axes]
        f.set_variation_by_axes(vals)
    except Exception: pass
    return f

def rgba(im): return im.convert("RGBA")

def shadow(base, box, r=20, off=12, blur=18, a=120):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + off, box[2], box[3] + off), r, fill=(0, 0, 0, a))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def place(base, img, cx, cy, w, angle=0, border=0, radius=10, sh=True):
    img = img.convert("RGB"); h = round(img.height * w / img.width); img = img.resize((w, h), Image.LANCZOS)
    if border:
        b = Image.new("RGB", (w + 2 * border, h + 2 * border), "white"); b.paste(img, (border, border)); img = b
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), radius, fill=255)
    t = Image.new("RGBA", img.size); t.paste(img, (0, 0), m)
    t = t.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = int(cx - t.width / 2), int(cy - t.height / 2)
    if sh:
        s = Image.new("RGBA", base.size, (0, 0, 0, 0)); a = t.split()[3].point(lambda v: v * 0.55)
        blk = Image.new("RGBA", t.size, (0, 0, 0, 255)); blk.putalpha(a); s.alpha_composite(blk, (x + 8, y + 16))
        base.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(t, (x, y)); return (x, y, x + t.width, y + t.height)

def text_c(d, xy, s, f, fill, stroke=0, sfill=None, anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def headline(im, lines, y, f, fill, stroke=0, sfill=None, lh=1.0, shade=True):
    d = ImageDraw.Draw(im)
    for l in lines:
        if shade:
            s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).text((W / 2 + 4, y + 8), l, font=f, fill=(0, 0, 0, 110), anchor="ma", stroke_width=stroke, stroke_fill=(0, 0, 0, 110))
            im.alpha_composite(s.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
        d.text((W / 2, y), l, font=f, fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=sfill); y += int(f.size * lh)
    return y

def ribbon(im, cy, s, f, bg, fg):
    d = ImageDraw.Draw(im); tw = d.textlength(s, font=f); h = f.size + 30; x0, x1 = W / 2 - tw / 2 - 40, W / 2 + tw / 2 + 40
    dark = tuple(int(c * .72) for c in bg)
    for sgn, x in ((-1, x0), (1, x1)):
        d.polygon([(x - sgn * 4, cy - h / 2 + 10), (x + sgn * 34, cy - h / 2 + 10), (x + sgn * 18, cy + 10), (x + sgn * 34, cy + h / 2 + 10), (x - sgn * 4, cy + h / 2 + 10)], fill=dark)
    shadow(im, (x0, cy - h / 2, x1, cy + h / 2), 8, 6, 8, 80); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, cy - h / 2, x1, cy + h / 2), 8, fill=bg); d.text((W / 2, cy + 2), s, font=f, fill=fg, anchor="mm")

def sticker(im, cx, cy, l1, l2, l3, r=108, fill=GOLD, ink=RED2, angle=-10):
    st = Image.new("RGBA", (r * 2 + 40, r * 2 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(st); c = r + 20
    pts = [(c + (r if i % 2 == 0 else r - 12) * math.cos(math.pi * i / 24), c + (r if i % 2 == 0 else r - 12) * math.sin(math.pi * i / 24)) for i in range(48)]
    d.polygon(pts, fill=fill); d.ellipse((c - r + 22, c - r + 22, c + r - 22, c + r - 22), outline=tuple(int(v * .8) for v in fill), width=3)
    d.text((c, c - 44), l1, font=font(FRED, 30, 600), fill=ink, anchor="mm")
    d.text((c, c + 2), l2, font=font(FRED, 50 if len(l2) <= 6 else 40, 700), fill=ink, anchor="mm")
    d.text((c, c + 46), l3, font=font(FRED, 26, 600), fill=ink, anchor="mm")
    st = st.rotate(angle, resample=Image.BICUBIC)
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); a = st.split()[3].point(lambda v: v * .5); b = Image.new("RGBA", st.size, (0, 0, 0, 255)); b.putalpha(a)
    s.alpha_composite(b, (int(cx - c + 5), int(cy - c + 10))); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(st, (int(cx - c), int(cy - c)))

def stats(im, y, items, ring, num_col, fnum, flab, bg=(255, 255, 255)):
    d = ImageDraw.Draw(im); r = 92
    for i, (n, lab) in enumerate(items):
        cx = W / 2 + (i - 1) * 300
        shadow(im, (cx - r, y - r, cx + r, y + r), r, 6, 10, 90); d = ImageDraw.Draw(im)
        d.ellipse((cx - r, y - r, cx + r, y + r), fill=bg, outline=ring, width=7)
        fn = fnum
        while d.textlength(n, font=fn) > 2 * r - 34: fn = font(fn.path, fn.size - 4, 700)
        d.text((cx, y - 16), n, font=fn, fill=num_col, anchor="mm")
        ls = lab.split("\n")
        for j, l in enumerate(ls): d.text((cx, y + 30 + j * 26 - (len(ls) - 1) * 6), l, font=flab, fill=(60, 60, 70), anchor="mm")

LOGO = Image.open(f"{SITE}/pins/bingo30_a.jpg").convert("RGB").crop((14, 1380, 246, 1476))
def footer(im, cta, bg, fg="white", f=None):
    d = ImageDraw.Draw(im); y = 1392
    shadow(im, (270, y, W - 24, y + 84), 42, 6, 10, 100); d = ImageDraw.Draw(im)
    d.rounded_rectangle((270, y, W - 24, y + 84), 42, fill=bg)
    d.text(((270 + W - 24) / 2, y + 42), cta, font=f, fill=fg, anchor="mm")
    d = ImageDraw.Draw(im); shadow(im, (20, 1390, 256, 1478), 44, 5, 8, 90); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 1390, 256, 1478), 44, fill=(250, 245, 236), outline=(214, 190, 140), width=2)
    inner = LOGO.crop((22, 12, 212, 84)); im.paste(inner, (138 - inner.width // 2, 1434 - inner.height // 2))

def xmas_bg():
    g = Image.new("RGB", (W, H)); d = ImageDraw.Draw(g)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=tuple(int(RED[i] * (1 - t) + RED2[i] * t) for i in range(3)))
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-300, -200, W + 300, H + 200), fill=255)
    g = Image.composite(g, Image.new("RGB", (W, H), (90, 6, 16)), v.filter(ImageFilter.GaussianBlur(160)))
    im = rgba(g)
    # snow dots
    import random; random.seed(7); s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    for _ in range(140):
        x, y, r = random.randint(0, W), random.randint(0, H), random.choice([2, 2, 3, 4])
        sd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, random.randint(40, 110)))
    im.alpha_composite(s)
    # garland from a real photo, background keyed out
    src = Image.open(f"{SITE}/img/seniors.jpg").convert("RGB").crop((0, 0, 1200, 112)).resize((W, 94), Image.LANCZOS)
    px = src.load(); m = Image.new("L", src.size); mp = m.load()
    for yy in range(src.height):
        for xx in range(src.width):
            r_, g_, b_ = px[xx, yy]; light = min(r_, g_, b_) > 196 and max(r_, g_, b_) - min(r_, g_, b_) < 26
            mp[xx, yy] = 0 if light else 255
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    gl = Image.new("RGBA", src.size); gl.paste(src, (0, 0), m)
    big = gl.resize((W + 120, 113), Image.LANCZOS); big = fade(big)
    s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); a = big.split()[3]; b = Image.new("RGBA", big.size, (0, 0, 0, 255)); b.putalpha(a.point(lambda v: v * .6))
    s.alpha_composite(b, (-60, 6)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(8)))
    im.alpha_composite(big, (-60, -8))
    return im

def senior_bg(src=f"{SITE}/img/cognitive.jpg"):
    from pinstyle import cover
    b = cover(Image.open(src).convert("RGB"), W, H).filter(ImageFilter.GaussianBlur(30))
    b = Image.blend(b, Image.new("RGB", (W, H), (246, 239, 226)), 0.80)
    return rgba(b)

PLUM = (110, 52, 86)
def conv_card(topic, q, orr, no, pill=(246, 221, 228), w=450, h=None):
    fq = font(JAK, 38, 800); tmp = ImageDraw.Draw(Image.new("RGB", (5, 5)))
    words = q.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tmp.textlength(t, font=fq) < w - 80: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur)
    h = 110 + len(lines) * 48 + 26 + 50 + 64
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=(252, 247, 238), outline=PLUM, width=4)
    d.rounded_rectangle((12, 12, w - 13, h - 13), 22, outline=(200, 160, 170), width=2)
    fp = font(JAK, 24, 800); tw = d.textlength(topic, font=fp)
    d.rounded_rectangle((w / 2 - tw / 2 - 24, 36, w / 2 + tw / 2 + 24, 82), 23, fill=pill, outline=PLUM, width=2)
    d.text((w / 2, 60), topic, font=fp, fill=PLUM, anchor="mm")
    y = 110 + 24
    for l in lines: d.text((w / 2, y), l, font=fq, fill=(40, 30, 40), anchor="mm"); y += 48
    y += 2; d.line((w / 2 - 60, y, w / 2 + 60, y), fill=PLUM, width=2); d.ellipse((w / 2 - 5, y - 5, w / 2 + 5, y + 5), fill=PLUM)
    fo = font(JAK, 30, 800); fo2 = font(JAK, 30, 500); a = "Or: "; tw = d.textlength(a, font=fo) + d.textlength(orr, font=fo2)
    y += 38
    d.text((w / 2 - tw / 2, y), a, font=fo, fill=(40, 30, 40), anchor="lm"); d.text((w / 2 - tw / 2 + d.textlength(a, font=fo), y), orr, font=fo2, fill=(40, 30, 40), anchor="lm")
    ff = font(JAK, 19, 700); d.text((w / 2, h - 36), f"No. {no} / 72  ·  HOLIDAYS & TRADITIONS", font=ff, fill=(70, 50, 64), anchor="mm")
    return im

def garland():
    src = Image.open(f"{SITE}/img/seniors.jpg").convert("RGB").crop((0, 0, 1200, 112)).resize((W, 94), Image.LANCZOS)
    px = src.load(); m = Image.new("L", src.size); mp = m.load()
    for yy in range(src.height):
        for xx in range(src.width):
            r_, g_, b_ = px[xx, yy]; mp[xx, yy] = 0 if (min(r_, g_, b_) > 196 and max(r_, g_, b_) - min(r_, g_, b_) < 26) else 255
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    gl = Image.new("RGBA", src.size); gl.paste(src, (0, 0), m); return fade(gl.resize((W + 120, 113), Image.LANCZOS))

def fade(g):
    a = g.split()[3]; m = Image.new("L", g.size, 255); dm = ImageDraw.Draw(m)
    for i in range(40): dm.line((0, g.height - 1 - i, g.width, g.height - 1 - i), fill=int(255 * i / 40))
    from PIL import ImageChops
    g.putalpha(ImageChops.multiply(a, m)); return g
