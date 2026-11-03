"""
Starter product images for Harbour & Co — flat-lay illustrations in the brand palette, drawn
with Pillow (deterministic, no API key needed). Learners replace them with the photos they
generate in ChatGPT during Lab 2; these keep every lab runnable when image generation is slow.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NAVY = "#1B2A41"; SEA = "#5FA8A0"; SAND = "#EFE6D8"; CORAL = "#E4774F"; WHITE = "#FFFFFF"
S = 2  # supersampling factor

def _font(size, bold=False):
    for p in ["/System/Library/Fonts/Helvetica.ttc",
              "/Library/Fonts/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size, index=(1 if bold else 0) if p.endswith(".ttc") else 0)
            except Exception: continue
    return ImageFont.load_default()

def _shade(hexc, f):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if f < 1: r, g, b = (int(c * f) for c in (r, g, b))
    else: r, g, b = (int(c + (255 - c) * (f - 1)) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"

def _canvas(w, h, bg=SAND):
    im = Image.new("RGB", (w * S, h * S), bg)
    d = ImageDraw.Draw(im)
    # soft vignette
    for i in range(0, min(40, min(w, h) // 14)):
        a = i / 40
        d.rectangle([i * 6 * S, i * 6 * S, w * S - i * 6 * S, h * S - i * 6 * S], outline=_shade(bg, 0.985 + 0.015 * a))
    return im, d

def _sc(pts, k=1.0, ox=0, oy=0):
    return [((x * k + ox) * S, (y * k + oy) * S) for x, y in pts]

def _shadow(im, poly_list, blur=18):
    sh = Image.new("L", im.size, 0); sd = ImageDraw.Draw(sh)
    for poly in poly_list:
        sd.polygon([(x + 14 * S, y + 22 * S) for x, y in poly], fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S))
    dark = Image.new("RGB", im.size, "#2a2418")
    im.paste(dark, (0, 0), sh.point(lambda v: int(v * 0.55)))

def _wordmark(d, w, h, color=NAVY):
    f = _font(26 * S, True)
    t = "HARBOUR & CO"
    tw = d.textlength(t, font=f)
    d.text(((w * S - tw) / 2, h * S - 70 * S), t, fill=color, font=f)

# ---------------------------------------------------------------- garments (on a 1000 x 1000 grid)
def tee_poly(long=False, sleeve=False):
    hem = 860 if long else 820
    if sleeve:  # long sleeves
        return [(330, 200), (420, 165), (580, 165), (670, 200), (800, 300), (900, 760), (820, 790), (690, 420),
                (690, hem), (310, hem), (310, 420), (180, 790), (100, 760), (200, 300)]
    return [(330, 200), (420, 165), (580, 165), (670, 200), (830, 330), (765, 435), (680, 385),
            (680, hem), (320, hem), (320, 385), (235, 435), (170, 330)]

def draw_top(im, d, colour, kind="tee", print_colour=None):
    long = kind in ("shirt", "resort", "jacket"); sleeve = kind == "jacket"
    poly = _sc(tee_poly(long, sleeve))
    _shadow(im, [poly])
    d.polygon(poly, fill=colour, outline=_shade(colour, 0.82), width=3 * S)
    dark = _shade(colour, 0.8)
    if kind == "tee":
        d.chord([(420 * S, 125 * S), (580 * S, 235 * S)], 0, 180, fill=_shade(colour, 0.86))
    if kind in ("polo", "shirt", "resort", "jacket"):
        # collar
        d.polygon(_sc([(420, 165), (500, 245), (455, 290), (390, 190)]), fill=_shade(colour, 0.92), outline=dark, width=2 * S)
        d.polygon(_sc([(580, 165), (500, 245), (545, 290), (610, 190)]), fill=_shade(colour, 0.92), outline=dark, width=2 * S)
        top, bot = (245, 380) if kind == "polo" else (245, 840)
        d.line(_sc([(500, top), (500, bot)]), fill=dark, width=3 * S)
        n = 2 if kind == "polo" else 6
        for i in range(n):
            y = top + 30 + i * ((bot - top - 40) / max(1, n - 1) if n > 1 else 0)
            d.ellipse([(492 * S, (y - 8) * S), (508 * S, (y + 8) * S)], fill=_shade(colour, 0.7) if kind != "jacket" else "#C08A4A")
    if kind == "polo":
        d.line(_sc([(320, 800), (680, 800)]), fill=dark, width=2 * S)
    if kind in ("shirt", "resort"):
        rnd = random.Random(7)
        for _ in range(14 if kind == "shirt" else 0):
            y = rnd.randint(300, 830); d.line(_sc([(330, y), (670, y)]), fill=_shade(colour, 0.95), width=1 * S)
    if kind == "resort":
        rnd = random.Random(3)
        for _ in range(26):
            cx, cy = rnd.randint(340, 660), rnd.randint(300, 830)
            ang = rnd.uniform(0, math.pi)
            pts = []
            for t in range(0, 360, 20):
                r = 28 if t % 40 == 0 else 10
                a = math.radians(t)
                x, y = math.cos(a) * r * 1.6, math.sin(a) * r * 0.55
                pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
            d.polygon(_sc(pts), fill=print_colour or SEA)
    if kind == "jacket":
        for x in (350, 560):
            d.rectangle(_sc([(x, 300), (x + 90, 390)]), outline=_shade(colour, 0.7), width=3 * S)
            d.line(_sc([(x, 330), (x + 90, 330)]), fill=_shade(colour, 0.7), width=2 * S)
        for seg in range(0, 520, 18):
            d.line(_sc([(330, 860 - seg), (330, 850 - seg)]), fill="#C99A5B", width=2 * S)
            d.line(_sc([(670, 860 - seg), (670, 850 - seg)]), fill="#C99A5B", width=2 * S)
        d.rectangle(_sc([(310, 820), (690, 860)]), outline=_shade(colour, 0.72), width=3 * S)

def draw_trousers(im, d, colour):
    l = _sc([(330, 170), (500, 170), (490, 300), (455, 870), (285, 870), (300, 300)])
    r = _sc([(500, 170), (670, 170), (700, 300), (715, 870), (545, 870), (510, 300)])
    _shadow(im, [l, r])
    for poly in (l, r): d.polygon(poly, fill=colour, outline=_shade(colour, 0.85), width=3 * S)
    d.rectangle(_sc([(325, 150), (675, 200)]), fill=_shade(colour, 0.93), outline=_shade(colour, 0.82), width=2 * S)
    for x in (380, 620): d.arc(_sc([(x - 50, 200), (x + 50, 300)]), 0, 180, fill=_shade(colour, 0.8), width=3 * S)

def draw_skirt(im, d, colour):
    poly = _sc([(360, 190), (640, 190), (780, 840), (220, 840)])
    _shadow(im, [poly]); d.polygon(poly, fill=colour)
    for i in range(1, 12):
        t = i / 12
        d.line(_sc([(360 + 280 * t, 230), (220 + 560 * t, 840)]), fill=_shade(colour, 1.25 if i % 2 else 0.8), width=3 * S)
    d.rectangle(_sc([(350, 160), (650, 230)]), fill=_shade(colour, 1.15))

def draw_cap(im, d, colour):
    pts = [(500 + 260 * math.cos(math.radians(a)), 560 - 260 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    brim = [(240, 560), (760, 560), (840, 640), (640, 700), (400, 690), (240, 600)]
    _shadow(im, [_sc(pts), _sc(brim)])
    d.polygon(_sc(brim), fill=_shade(colour, 0.85))
    d.polygon(_sc(pts), fill=colour, outline=_shade(colour, 0.75), width=3 * S)
    for a in (55, 125):
        d.line(_sc([(500, 300), (500 + 230 * math.cos(math.radians(a)) * 1.25, 560)]), fill=_shade(colour, 0.8), width=2 * S)
    d.ellipse(_sc([(485, 285), (515, 315)]), fill=_shade(colour, 0.7))
    d.line(_sc([(500, 300), (500, 560)]), fill=_shade(colour, 0.8), width=2 * S)

def draw_tote(im, d, colour):
    body = _sc([(270, 360), (730, 360), (750, 860), (250, 860)])
    _shadow(im, [body])
    for x in (370, 560):
        d.arc(_sc([(x, 140), (x + 70 + 0, 460)]), 180, 360, fill=_shade(colour, 0.62), width=26 * S)
    d.polygon(body, fill=colour, outline=_shade(colour, 0.8), width=3 * S)
    d.rectangle(_sc([(410, 560), (590, 660)]), outline=NAVY, width=3 * S)
    f = _font(34 * S, True); d.text((432 * S, 590 * S), "H & CO", fill=NAVY, font=f)

def draw_scarf(im, d, colour):
    a = _sc([(260, 180), (420, 150), (640, 820), (480, 860)])
    b = _sc([(560, 160), (720, 190), (560, 860), (400, 830)])
    _shadow(im, [a, b])
    d.polygon(a, fill=colour); d.polygon(b, fill=_shade(colour, 0.9))
    for i in range(0, 160, 14):
        d.line(_sc([(480 + i, 860 - i * 0.25), (470 + i, 910 - i * 0.25)]), fill=_shade(colour, 0.8), width=3 * S)
    for i in range(8):
        d.line(_sc([(275 + i * 18, 200 - i * 4), (500 + i * 18, 840 - i * 4)]), fill=_shade(colour, 1.08), width=2 * S)

def draw_belt(im, d, colour):
    pts = []
    for t in range(0, 720, 8):
        r = 300 - t * 0.28
        a = math.radians(t)
        pts.append((500 + r * math.cos(a), 520 + r * math.sin(a) * 0.75))
    _shadow(im, [_sc(pts)])
    d.line(_sc(pts), fill=colour, width=58 * S, joint="curve")
    d.line(_sc(pts), fill=_shade(colour, 1.15), width=4 * S)
    d.rectangle(_sc([(770, 470), (850, 570)]), outline="#B8BDC4", width=12 * S)

def draw_rattan(im, d, colour):
    d.arc(_sc([(280, 110), (720, 720)]), 180, 360, fill="#6B4A33", width=14 * S)
    circ = _sc([(250, 330), (750, 830)])
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).ellipse([(x + 14 * S, y + 22 * S) for x, y in circ], fill=110)
    im.paste(Image.new("RGB", im.size, "#2a2418"), (0, 0), sh.filter(ImageFilter.GaussianBlur(18 * S)).point(lambda v: int(v * .55)))
    d.ellipse(circ, fill=colour, outline=_shade(colour, 0.7), width=6 * S)
    for r in range(30, 250, 22):
        d.ellipse(_sc([(500 - r, 580 - r), (500 + r, 580 + r)]), outline=_shade(colour, 0.82), width=3 * S)
    for a in range(0, 360, 15):
        d.line(_sc([(500, 580), (500 + 240 * math.cos(math.radians(a)), 580 + 240 * math.sin(math.radians(a)))]), fill=_shade(colour, 0.88), width=2 * S)
    d.ellipse(_sc([(485, 335), (515, 365)]), fill="#B8BDC4")

ART = {"tee": lambda im, d, p, c: draw_top(im, d, c, "tee"),
       "polo": lambda im, d, p, c: draw_top(im, d, c, "polo"),
       "shirt": lambda im, d, p, c: draw_top(im, d, c, "shirt"),
       "resort": lambda im, d, p, c: draw_top(im, d, c, "resort", p.get("alt_colour")),
       "jacket": lambda im, d, p, c: draw_top(im, d, c, "jacket"),
       "trousers": lambda im, d, p, c: draw_trousers(im, d, c),
       "skirt": lambda im, d, p, c: draw_skirt(im, d, c),
       "cap": lambda im, d, p, c: draw_cap(im, d, c),
       "tote": lambda im, d, p, c: draw_tote(im, d, c),
       "scarf": lambda im, d, p, c: draw_scarf(im, d, c),
       "belt": lambda im, d, p, c: draw_belt(im, d, c),
       "rattan": lambda im, d, p, c: draw_rattan(im, d, c)}

def product_image(p, path, colour=None, size=1000):
    im, d = _canvas(1000, 1000)
    ART[p["art"]](im, d, p, colour or p["colour"])
    _wordmark(d, 1000, 1000)
    im.resize((size, size), Image.LANCZOS).save(path, quality=90)
    return path

def logo(path, light=False):
    w, h = 900, 260
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, col in enumerate((SEA, WHITE if light else NAVY)):
        pts = [(40 + x, 150 + i * 34 + 22 * math.sin(x / 26)) for x in range(0, 170, 4)]
        d.line([(x * S, y * S) for x, y in pts], fill=col, width=16 * S, joint="curve")
    d.text((250 * S, 70 * S), "HARBOUR & CO", fill=WHITE if light else NAVY, font=_font(84 * S, True))
    d.text((254 * S, 170 * S), "CITY WEAR FOR THE TROPICS", fill=SEA, font=_font(30 * S, True))
    im.resize((w, h), Image.LANCZOS).save(path)
    return path

def scene(path, items, w=1600, h=900, bg=SAND, title=None, sub=None, badge=None, dark=False):
    """Composite of several garments (hero banner, social post, newsletter header)."""
    im, d = _canvas(w, h, NAVY if dark else bg)
    if dark:
        d.ellipse([(w * 0.62 * S, -h * 0.25 * S), (w * 1.15 * S, h * 0.7 * S)], fill=SEA)
        d.ellipse([(w * 0.78 * S, h * 0.55 * S), (w * 1.1 * S, h * 1.2 * S)], fill=CORAL)
    n = len(items); cell = min(h * 0.86, (w * (0.55 if title else 0.95)) / n)
    x0 = w - n * cell - 40 if title else (w - n * cell) / 2
    for i, (p, colour) in enumerate(items):
        tile = Image.new("RGB", (1000 * S, 1000 * S), NAVY if dark else bg); td = ImageDraw.Draw(tile)
        ART[p["art"]](tile, td, p, colour or p["colour"])
        tile = tile.resize((int(cell * S), int(cell * S)), Image.LANCZOS)
        from PIL import ImageChops
        bgc = Image.new("RGB", tile.size, NAVY if dark else bg)
        mask = ImageChops.difference(tile, bgc).convert("L").point(lambda v: 255 if v > 10 else 0).filter(ImageFilter.GaussianBlur(1))
        im.paste(tile, (int((x0 + i * cell) * S), int((h - cell) / 2 * S)), mask)
    if title:
        tc = WHITE if dark else NAVY
        d.text((70 * S, h * 0.22 * S), title, fill=tc, font=_font(int(h * 0.11) * S, True))
        if sub: d.multiline_text((74 * S, h * 0.45 * S), sub, fill=SEA if not dark else SAND, font=_font(int(h * 0.05) * S, True), spacing=14 * S)
        if badge:
            bx, by = 74 * S, h * 0.70 * S
            f = _font(int(h * 0.05) * S, True); tw = d.textlength(badge, font=f)
            d.rounded_rectangle([(bx, by), (bx + tw + 60 * S, by + h * 0.1 * S)], radius=20 * S, fill=CORAL)
            d.text((bx + 30 * S, by + h * 0.022 * S), badge, fill=WHITE, font=f)
    im.resize((w, h), Image.LANCZOS).save(path, quality=90)
    return path
