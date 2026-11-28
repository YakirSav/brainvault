"""BrainVault pins in the approved photo style: scene image, cream headline panel,
ribbon subtitle, optional gold badge, logo pill + red CTA bar. 1000x1500."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SITE = "/home/claude/brainvault"
SERIF = f"{SITE}/fonts/Fraunces.ttf"; SANS = f"{SITE}/fonts/PlusJakartaSans.ttf"
CREAM = (251, 247, 238); RED = (178, 36, 52); GREEN = (28, 96, 58); GOLD = (224, 180, 92)
W, H = 1000, 1500

def serif(size, wght=700):
    f = ImageFont.truetype(SERIF, size); f.set_variation_by_axes([72, wght, 50, 0]); return f
def sans(size, wght=800):
    f = ImageFont.truetype(SANS, size); f.set_variation_by_axes([wght]); return f

def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

def cover(img, w, h, cx=0.5, cy=0.5):
    s = max(w / img.width, h / img.height); img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = int((img.width - w) * cx); y = int((img.height - h) * cy); return img.crop((x, y, x + w, y + h))

def scene(src, hero_box=None, hero_y=0, cx=0.5, cy=0.5):
    """Full-bleed scene. If hero_box given, the crop is placed at full width at hero_y over a blurred fill."""
    im = Image.open(src).convert("RGB")
    if hero_box is None: return cover(im, W, H, cx, cy)
    bg = cover(im, W, H).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (20, 30, 24)), 0.15)
    hero = im.crop(hero_box); s = W / hero.width; hero = hero.resize((W, round(hero.height * s)), Image.LANCZOS)
    m = Image.new("L", hero.size, 255); dm = ImageDraw.Draw(m); fade = 90
    for i in range(fade):
        a = int(255 * i / fade); dm.line((0, i, W, i), fill=a); dm.line((0, hero.height - 1 - i, W, hero.height - 1 - i), fill=a)
    bg.paste(hero, (0, hero_y), m); return bg

def shadow(base, box, r, off=10, blur=18, alpha=110):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + off, x1, y1 + off), r, fill=(0, 0, 0, alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def ribbon(d, cx, y, text, fill, f):
    tw = d.textlength(text, font=f); h = 66; x0 = cx - tw / 2 - 34; x1 = cx + tw / 2 + 34
    d.polygon([(x0 - 22, y), (x0, y + h / 2), (x0 - 22, y + h), (x0 + 10, y + h), (x0 + 10, y)], fill=tuple(int(c * .75) for c in fill))
    d.polygon([(x1 + 22, y), (x1, y + h / 2), (x1 + 22, y + h), (x1 - 10, y + h), (x1 - 10, y)], fill=tuple(int(c * .75) for c in fill))
    d.rectangle((x0, y, x1, y + h), fill=fill); d.text((cx, y + h / 2 + 1), text, font=f, fill="white", anchor="mm")

def panel(im, title, sub, sub_fill=RED, top=34, tsize=78, min_h=0):
    im = im.convert("RGBA"); d = ImageDraw.Draw(im)
    ft = serif(tsize); fs = sans(34)
    lines = wrap(d, title, ft, W - 200)
    lh = int(tsize * 1.08); ph = max(min_h, 46 + len(lines) * lh + 24 + 66 + 34)
    extra = (ph - (46 + len(lines) * lh + 24 + 66 + 34)) // 2
    box = (48, top, W - 48, top + ph); shadow(im, box, 26)
    d = ImageDraw.Draw(im); d.rounded_rectangle(box, 26, fill=CREAM, outline=GOLD, width=4)
    y = top + 40 + extra
    for l in lines: d.text((W / 2, y), l, font=ft, fill=RED, anchor="ma"); y += lh
    ribbon(d, W / 2, y + 18, sub, sub_fill, fs)
    return im, top + ph

def badge(im, cx, cy, small1, big, small2, r=104):
    d = ImageDraw.Draw(im); shadow(im, (cx - r, cy - r, cx + r, cy + r), r, 8, 14, 120); d = ImageDraw.Draw(im)
    pts = []
    import math
    for i in range(48):
        a = math.pi * 2 * i / 48; rr = r if i % 2 == 0 else r - 9; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=(236, 190, 88)); d.ellipse((cx - r + 16, cy - r + 16, cx + r - 16, cy + r - 16), outline=(196, 146, 52), width=3)
    d.text((cx, cy - 46), small1, font=sans(22), fill=(110, 40, 30), anchor="mm")
    d.text((cx, cy + 4), big, font=serif(62 if len(big) < 4 else 44), fill=(130, 24, 34), anchor="mm")
    d.text((cx, cy + 50), small2, font=sans(22), fill=(110, 40, 30), anchor="mm")

LOGO = Image.open(f"{SITE}/pins/bingo30_a.jpg").convert("RGB").crop((14, 1380, 246, 1476))

def footer(im, cta):
    d = ImageDraw.Draw(im); y = 1386
    shadow(im, (260, y, W - 18, y + 86), 43, 6, 10, 90); d = ImageDraw.Draw(im)
    d.rounded_rectangle((260, y, W - 18, y + 86), 43, fill=RED)
    f = sans(34)
    while d.textlength(cta, font=f) > W - 18 - 260 - 50: f = sans(f.size - 1)
    d.text(((260 + W - 18) / 2, y + 44), cta, font=f, fill="white", anchor="mm")
    m = Image.new("L", LOGO.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *LOGO.size), 46, fill=255)
    im.paste(LOGO, (14, 1380), m)

def pill(im, cx, y, text, fill=GREEN):
    d = ImageDraw.Draw(im); f = sans(32); tw = d.textlength(text, font=f)
    box = (cx - tw / 2 - 30, y, cx + tw / 2 + 30, y + 62); shadow(im, box, 31, 5, 10, 90); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 31, fill=fill); d.text((cx, y + 32), text, font=f, fill="white", anchor="mm")
