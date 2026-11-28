import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
def tall(ref, aspect, top_frac=0.0, crop_bottom=None):
    r = Image.open(ref).convert("RGB")
    if crop_bottom: r = r.crop((0, 0, r.width, int(r.height * crop_bottom)))
    H = int(r.width / aspect)
    if H <= r.height:
        return r.crop((0, 0, r.width, H))
    c = Image.new("RGB", (r.width, H), (255, 255, 255)); c.paste(r, (0, int((H - r.height) * top_frac))); return c
def warp(pin, quad, src, protect=None, shade=True):
    """quad: TL,TR,BR,BL in pin coords. src: PIL image mapped onto quad. protect: list of ('circle',cx,cy,r)|('poly',[pts]) kept from original."""
    P = np.array(pin.convert("RGB")).astype(np.float32)
    S = np.array(src.convert("RGB"))
    h, w = S.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]), np.float32(quad))
    out = cv2.warpPerspective(S, M, (P.shape[1], P.shape[0]), flags=cv2.INTER_AREA).astype(np.float32)
    m = Image.new("L", (P.shape[1], P.shape[0]), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in quad], fill=255)
    md = ImageDraw.Draw(m)
    for pr in (protect or []):
        if pr[0] == "circle": _, cx, cy, r = pr; md.ellipse((cx-r, cy-r, cx+r, cy+r), fill=0)
        else: md.polygon(pr[1], fill=0)
    m = np.array(m.filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)[..., None] / 255
    if shade:
        # keep the original paper lighting: multiply by the luminance of the original paper (smoothed)
        g = cv2.cvtColor(P.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        g = cv2.dilate(g, np.ones((15,15), np.uint8)); g = cv2.GaussianBlur(g, (0,0), 25)
        light = np.clip(g / 250.0, 0.80, 1.0)[..., None]
        out = out * light
    R = P * (1 - m) + out * m
    return Image.fromarray(np.clip(R, 0, 255).astype(np.uint8))
def sticker_mask(pin, cx, cy, r):
    a = np.array(pin.convert("RGB")); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    gold = ((hsv[...,1] > 140) & (hsv[...,2] > 170) & (hsv[...,0] > 8) & (hsv[...,0] < 40)).astype(np.uint8) * 255
    circ = np.zeros_like(gold); cv2.circle(circ, (cx, cy), r, 255, -1); gold &= circ
    gold = cv2.morphologyEx(gold, cv2.MORPH_CLOSE, np.ones((7,7), np.uint8))
    cnts, _ = cv2.findContours(gold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    big = max(cnts, key=cv2.contourArea); hull = cv2.convexHull(big)
    return [tuple(int(v) for v in p[0]) for p in hull]
def find_h(pin_path, ref_path, roi, ref_scale=0.25):
    P = cv2.imread(pin_path, 0); R = cv2.imread(ref_path, 0)
    R = cv2.resize(R, None, fx=ref_scale, fy=ref_scale, interpolation=cv2.INTER_AREA)
    x0, y0, x1, y1 = roi; Pm = np.zeros_like(P); Pm[y0:y1, x0:x1] = 255
    sift = cv2.SIFT_create(8000)
    k1, d1 = sift.detectAndCompute(R, None); k2, d2 = sift.detectAndCompute(P, Pm)
    m = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    good = [a for a, b in m if a.distance < 0.8 * b.distance]
    src = np.float32([k1[g.queryIdx].pt for g in good]) / ref_scale; dst = np.float32([k2[g.trainIdx].pt for g in good])
    Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 4.0)
    return Hm, int(inl.sum()), len(good)
def warp_h(pin, Hm, ref_path, protect_polys, extra_mask=None):
    P = np.array(pin.convert("RGB")).astype(np.float32); R = np.array(Image.open(ref_path).convert("RGB"))
    h, w = R.shape[:2]
    out = cv2.warpPerspective(R, Hm, (P.shape[1], P.shape[0]), flags=cv2.INTER_AREA).astype(np.float32)
    quad = cv2.perspectiveTransform(np.float32([[[0,0]],[[w,0]],[[w,h]],[[0,h]]]), Hm).reshape(-1,2)
    m = Image.new("L", (P.shape[1], P.shape[0]), 0); md = ImageDraw.Draw(m); md.polygon([tuple(p) for p in quad], fill=255)
    for poly in protect_polys: md.polygon(poly, fill=0)
    m = np.array(m.filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)[..., None] / 255
    if extra_mask is not None: m = m * extra_mask[..., None]
    g = cv2.cvtColor(P.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = cv2.dilate(g, np.ones((15,15), np.uint8)); g = cv2.GaussianBlur(g, (0,0), 25)
    out = out * np.clip(g / 250.0, 0.80, 1.0)[..., None]
    return Image.fromarray(np.clip(P * (1 - m) + out * m, 0, 255).astype(np.uint8)), quad
def object_hulls(pin, quad, min_area=1500, sat=80):
    a = np.array(pin.convert("RGB")); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    m = ((hsv[...,1] > sat) & (hsv[...,2] > 60)).astype(np.uint8) * 255
    q = np.zeros_like(m); cv2.fillPoly(q, [np.int32(quad)], 255)
    big = cv2.dilate(q, np.ones((41,41), np.uint8))
    m &= big
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5,5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    polys = []
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= min_area:
            cnts, _ = cv2.findContours((lab == i).astype(np.uint8) * 255, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            hull = cv2.convexHull(max(cnts, key=cv2.contourArea))
            polys.append([tuple(int(v) for v in p[0]) for p in hull])
    return polys
