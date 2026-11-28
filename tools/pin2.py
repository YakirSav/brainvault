"""Modern BrainVault pin: who-it's-for chip, bold modern headline, what-it-is line,
real product image, 3 'what's inside' checks, a selling line, logo + CTA. 1000x1500."""
import sys; sys.path.insert(0, "/home/claude/tools")
from pinstyle import scene, cover, shadow, LOGO, SITE, W, H
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD = "/home/claude/fonts"
OUTFIT = f"{FD}/Outfit%5Bwght%5D.ttf"; JAK = f"{FD}/PlusJakartaSans%5Bwght%5D.ttf"
INK = (24, 26, 36); GREY = (84, 88, 100)
THEMES = {"xmas": dict(acc=(200, 30, 48), acc2=(22, 110, 64)), "senior": dict(acc=(28, 104, 112), acc2=(196, 92, 52))}

def F(path, size, w):
    f = ImageFont.truetype(path, size); f.set_variation_by_axes([w]); return f

def fit(d, text, path, size, w, maxw):
    f = F(path, size, w)
    while d.textlength(text, font=f) > maxw: size -= 2; f = F(path, size, w)
    return f

def check(d, x, y, r, col):
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.line((x - r * .45, y + r * .02, x - r * .1, y + r * .38, x + r * .5, y - r * .38), fill="white", width=max(3, r // 4), joint="curve")

def make(base, out, theme, who, h1, h2, what, bullets, sell, cta, hero=None, min_h=0):
    T = THEMES[theme]; acc = T["acc"]
    top, x0, x1 = 26, 40, W - 40
    dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    _s = min(fit(dd, h1, OUTFIT, 92, 800, x1 - x0 - 70).size, fit(dd, h2, OUTFIT, 92, 800, x1 - x0 - 70).size)
    ch = 98 + int(_s * 1.02) + int(_s * 1.12) + 4 + 40 + 34
    pad = max(0, min_h - ch) // 2; ch = max(ch, min_h)
    if hero:
        src = Image.open(base).convert("RGB").crop(hero)
        im = cover(Image.open(base).convert("RGB"), W, H).filter(ImageFilter.GaussianBlur(26))
        wy0, wy1 = top + ch + 6, 1036 - 6; wh = wy1 - wy0; ww = round(src.width * wh / src.height)
        if ww > W: ww = W; wh = round(src.height * W / src.width)
        src = src.resize((ww, wh), Image.LANCZOS)
        m = Image.new("L", (ww, wh), 0); md = ImageDraw.Draw(m); fe = 40
        for i in range(fe): md.rectangle((i, i, ww - 1 - i, wh - 1 - i), outline=int(255 * (i + 1) / fe))
        md.rectangle((fe, fe, ww - 1 - fe, wh - 1 - fe), fill=255)
        im.paste(src, ((W - ww) // 2, wy0 + (wy1 - wy0 - wh) // 2), m)
    else:
        im = scene(base)
    im = im.convert("RGBA"); d = ImageDraw.Draw(im)
    shadow(im, (x0, top, x1, top + ch), 30, 10, 22, 120); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, top, x1, top + ch), 30, fill=(255, 255, 255))
    fc = F(OUTFIT, 26, 700); tw = d.textlength(who, font=fc)
    d.rounded_rectangle((W / 2 - tw / 2 - 22, top + 30 + pad, W / 2 + tw / 2 + 22, top + 76 + pad), 23, fill=acc)
    d.text((W / 2, top + 54 + pad), who, font=fc, fill="white", anchor="mm")
    f1 = fit(d, h1, OUTFIT, 92, 800, x1 - x0 - 70); f2 = fit(d, h2, OUTFIT, 92, 800, x1 - x0 - 70)
    s = min(f1.size, f2.size); f1 = F(OUTFIT, s, 800); f2 = F(OUTFIT, s, 800)
    y = top + 98 + pad
    d.text((W / 2, y), h1, font=f1, fill=INK, anchor="ma"); y += int(s * 1.02)
    d.text((W / 2, y), h2, font=f2, fill=acc, anchor="ma"); y += int(s * 1.12)
    fw = fit(d, what, JAK, 32, 600, x1 - x0 - 70)
    d.text((W / 2, y + 4), what, font=fw, fill=GREY, anchor="ma")
    # bottom card
    by0, by1 = 1036, 1366
    shadow(im, (x0, by0, x1, by1), 30, 10, 22, 120); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, by0, x1, by1), 30, fill=(255, 255, 255))
    fb = F(JAK, 33, 700); y = by0 + 52
    for b in bullets:
        fb2 = fit(d, b, JAK, 33, 700, x1 - x0 - 150)
        check(d, x0 + 62, y, 20, T["acc2"]); d.text((x0 + 98, y), b, font=fb2, fill=INK, anchor="lm"); y += 62
    d.line((x0 + 40, y - 8, x1 - 40, y - 8), fill=(232, 228, 222), width=2)
    fs = fit(d, sell, OUTFIT, 38, 700, x1 - x0 - 70)
    d.text((W / 2, (y - 8 + by1) / 2), sell, font=fs, fill=acc, anchor="mm")
    # footer
    fy = 1392; shadow(im, (262, fy, W - 18, fy + 84), 42, 5, 10, 90); d = ImageDraw.Draw(im)
    d.rounded_rectangle((262, fy, W - 18, fy + 84), 42, fill=acc)
    fct = fit(d, cta, OUTFIT, 36, 800, W - 18 - 262 - 50)
    d.text(((262 + W - 18) / 2, fy + 43), cta, font=fct, fill="white", anchor="mm")
    m = Image.new("L", LOGO.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *LOGO.size), 46, fill=255)
    im.paste(LOGO, (16, 1386), m)
    im.convert("RGB").save(out, quality=91); return out
