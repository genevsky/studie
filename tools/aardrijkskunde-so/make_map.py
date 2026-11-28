"""Maakt de schone oefenkaart uit de foto van de topografiekaart van de docent.
Draait de foto recht (180 graden), zoekt elk symbool (punt, driehoek, rondje, vierkant) bij de plek uit punten.py,
haalt de ingevulde nummers uit de symbolen en de potloodrondjes weg, snijdt bij en verkleint naar 2000 px breed.
Gebruik: python make_map.py <foto.jpg> <modulemap>   (schrijft kaart.jpg en punten.json; heeft opencv nodig)"""
import cv2, numpy as np, json, sys, os
from PIL import Image, ImageOps
SRC, MOD = sys.argv[1], sys.argv[2]
exec(open(os.path.join(os.path.dirname(__file__), 'punten.py')).read())
pil = ImageOps.exif_transpose(Image.open(SRC)).convert('RGB').rotate(180)
im = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
bright = ((hsv[..., 2] > 145) & (hsv[..., 1] < 42)).astype(np.uint8)
out = im.copy(); info = {}

def snap_dot(x, y, r=45):
    win = (g[y - r:y + r, x - r:x + r] < 85).astype(np.uint8)
    k, lab, st, cen = cv2.connectedComponentsWithStats(win, 8)
    best = None
    for i in range(1, k):
        if 150 < st[i][4] < 1600:
            d = (cen[i][0] - r) ** 2 + (cen[i][1] - r) ** 2
            if best is None or d < best[0]: best = (d, cen[i])
    return (int(x - r + best[1][0]), int(y - r + best[1][1])) if best else (x, y)

def clean_pencil(cx, cy, bw, bh):
    """potloodrondjes rond een vierkant: donkerder dan de omgeving, niet blauw, niet zwart -> inkleuren vanuit de omgeving"""
    global out
    R = 125; sub = out[cy - R:cy + R, cx - R:cx + R].copy()
    yy, xx = np.mgrid[-R:R, -R:R]; dist = np.hypot(xx, yy)
    box = (abs(xx) < bw / 2 + 6) & (abs(yy) < bh / 2 + 6)
    for _ in range(3):
        sg = cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY).astype(int); sh = cv2.cvtColor(sub, cv2.COLOR_BGR2HSV)
        bg = cv2.medianBlur(cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY), 41).astype(int)
        pen = (dist < 118) & ~box & (bg - sg > 7) & (sh[..., 1] < 95) & (sg > 62)
        sub = cv2.inpaint(sub, cv2.dilate(pen.astype(np.uint8) * 255, np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA)
    out[cy - R:cy + R, cx - R:cx + R] = sub

MANUAL = {'Veluwe': (1693, 1946, 1767, 2019)}  # vierkant in een gestippeld gebied: vast kader
for n, t, x, y in PTS:
    if t == 'p':
        x, y = snap_dot(x, y); info[n] = {'t': t, 'x': x, 'y': y}; continue
    if n in MANUAL:
        bx0, by0, bx1, by1 = MANUAL[n]; reg = im[by0 + 5:by1 - 5, bx0 + 5:bx1 - 5].reshape(-1, 3)
        out[by0 + 4:by1 - 4, bx0 + 4:bx1 - 4] = np.median(reg[reg.sum(1) > np.percentile(reg.sum(1), 75)], 0)
        info[n] = {'t': t, 'x': (bx0 + bx1) // 2, 'y': (by0 + by1) // 2}; continue
    r = 85; x0, y0 = x - r, y - r
    win = bright[y0:y + r, x0:x + r]
    k, lab, st, cen = cv2.connectedComponentsWithStats(win, 4)
    seed = np.zeros_like(win); cv2.circle(seed, (r, r), 42 if n == "Schiermonnikoog" else 30, 1, -1)
    m = np.zeros_like(win)
    for i in range(1, k):
        if st[i][4] < 9000 and st[i][2] < 120 and st[i][3] < 120 and seed[lab == i].any(): m[lab == i] = 255
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cs: info[n] = {'t': t, 'x': x, 'y': y}; continue   # leeg symbool zonder handschrift
    hull = cv2.convexHull(np.vstack(cs)) + [x0, y0]
    bx, by, bw, bh = cv2.boundingRect(hull)
    assert 35 < bw < 120 and 35 < bh < 120, (n, bw, bh)
    info[n] = {'t': t, 'x': int(bx + bw / 2), 'y': int(by + bh / 2)}
    full = np.zeros(g.shape, np.uint8); cv2.drawContours(full, [hull], -1, 255, -1)
    if t == 'g': full[:] = 0; full[by + 1:by + bh - 1, bx + 1:bx + bw - 1] = 255   # vierkant: het hele kader vullen
    out[cv2.erode(full, np.ones((5, 5), np.uint8)) > 0] = np.median(im[(full > 0) & (bright > 0)], 0)
    if n in ('Rijnmond', 'Biesbosch', 'Vaalserberg'): clean_pencil(int(bx + bw / 2), int(by + bh / 2), bw, bh)

# bijsnijden tot het papier en verkleinen
CX0, CY0, CX1, CY1 = 95, 0, 2930, 3950
W = 2000; f = W / (CX1 - CX0)
crop = cv2.resize(out[CY0:CY1, CX0:CX1], (W, round((CY1 - CY0) * f)), interpolation=cv2.INTER_AREA)
cv2.imwrite(f'{MOD}/kaart.jpg', crop, [cv2.IMWRITE_JPEG_QUALITY, 80])
pts = {n: {'t': v['t'], 'x': round((v['x'] - CX0) * f), 'y': round((v['y'] - CY0) * f)} for n, v in info.items()}
json.dump({'w': W, 'h': crop.shape[0], 'pts': pts}, open(os.path.join(os.path.dirname(__file__), 'punten.json'), 'w'), ensure_ascii=False, indent=0)
print(len(pts), 'plekken', crop.shape)
