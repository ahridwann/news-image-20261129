#!/usr/bin/env python3
"""Draw THE DAILY GLOBE for Sunday 29 November 2026. Fresh code for this entry.
Reads stories.json next to this file, writes entry.png (1024x1024, <1 MiB).
Deterministic: no randomness, no timestamps, no network."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (176, 42, 30)
GREY = (112, 108, 100)
RULE = (198, 192, 180)
SOFT = (238, 233, 220)

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_MAST = font("DejaVuSerif-Bold.ttf", 56)
F_DATE = font("DejaVuSans.ttf", 20)
F_NUM = font("DejaVuSans-Bold.ttf", 27)
F_NUML = font("DejaVuSans.ttf", 10)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_HERO = font("DejaVuSerif-Bold.ttf", 20)
F_DECK = font("DejaVuSans.ttf", 12)
F_SEC = font("DejaVuSans-Bold.ttf", 12)
F_TL = font("DejaVuSans.ttf", 12)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_HEAD = font("DejaVuSerif-Bold.ttf", 13)
F_GDECK = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 11)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(d, y, text, fnt, fill=INK):
    d.text(((W - fnt.getlength(text)) / 2, y), text, font=fnt, fill=fill)

def load():
    with open(os.path.join(HERE, "stories.json")) as f:
        return json.load(f)

def draw_masthead(d, s):
    center(d, 6, s["masthead"], F_MAST)
    center(d, 70, s["date"], F_DATE, fill=GREY)
    d.line([(24, 96), (1000, 96)], fill=RED, width=3)

def draw_numbers(d, s):
    nums = s["numbers"]
    assert len(nums) == 6
    cw = (1000 - 24) / 6
    y0 = 106
    for i, n in enumerate(nums):
        x = 24 + i * cw
        v = n["value"]
        d.text((x + (cw - F_NUM.getlength(v)) / 2, y0), v, font=F_NUM, fill=RED)
        lab = wrap(n["label"], F_NUML, cw - 10)
        assert len(lab) <= 2, f"numbers label too long: {n['label']}"
        ly = y0 + 34
        for ln in lab:
            d.text((x + (cw - F_NUML.getlength(ln)) / 2, ly), ln, font=F_NUML, fill=GREY)
            ly += 12
    d.line([(24, 156), (1000, 156)], fill=RULE, width=1)

def draw_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 205), outline=RULE)
    bx, by = x + w // 2 - 52, y + h - 62
    d.rectangle([bx, by, bx + 104, by + 52], fill=INK)
    d.rectangle([bx + 8, by - 26, bx + 96, by], fill=(255, 255, 255), outline=INK)
    d.line([(bx + 22, by - 12), (bx + 34, by - 2), (bx + 62, by - 22)], fill=RED, width=5)
    d.text((bx + 12, by + 16), "VOTE", font=F_KICK, fill=(255, 255, 255))
    d.ellipse([x + 14, y + 12, x + 30, y + 28], fill=RED)
    d.ellipse([x + w - 30, y + 12, x + w - 14, y + 28], fill=RED)

def draw_troops(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 206, 188), outline=RULE)
    # flag on a pole
    px = x + 30
    d.line([(px, y + 16), (px, y + h - 22)], fill=INK, width=4)
    d.polygon([(px, y + 16), (px + 62, y + 28), (px, y + 42)], fill=(0, 102, 51))
    d.text((px + 8, y + 22), "", font=F_KICK, fill=INK)
    # convoy: three vehicles
    for i in range(3):
        vx = x + 100 + i * 62
        vy = y + h - 58
        d.rectangle([vx, vy, vx + 52, vy + 26], fill=INK)
        d.rectangle([vx + 8, vy - 14, vx + 38, vy], fill=INK)
        d.ellipse([vx + 6, vy + 22, vx + 18, vy + 34], fill=(60, 60, 60))
        d.ellipse([vx + 34, vy + 22, vx + 46, vy + 34], fill=(60, 60, 60))
    # sun / sky line
    d.ellipse([x + w - 46, y + 12, x + w - 18, y + 40], fill=(214, 140, 40))

def draw_racecar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 205), outline=RULE)
    # track
    d.rectangle([x, y + h - 34, x + w, y + h - 26], fill=INK)
    for i in range(6):
        d.rectangle([x + 12 + i * 48, y + h - 32, x + 34 + i * 48, y + h - 28], fill=(255, 255, 255))
    # car body: low, flat F1 silhouette
    cx, cy = x + 40, y + h - 72
    d.polygon([(cx, cy + 30), (cx + 30, cy + 22), (cx + 60, cy + 18), (cx + 150, cy + 18),
               (cx + 208, cy + 24), (cx + 222, cy + 30)], fill=RED)
    d.polygon([(cx + 66, cy + 18), (cx + 80, cy - 2), (cx + 118, cy - 2), (cx + 132, cy + 18)], fill=(40, 40, 40))
    d.rectangle([cx + 190, cy - 2, cx + 198, cy + 18], fill=INK)
    d.rectangle([cx + 190, cy - 6, cx + 222, cy - 1], fill=INK)
    d.ellipse([cx + 26, cy + 24, cx + 60, cy + 58], fill=INK)
    d.ellipse([cx + 34, cy + 32, cx + 52, cy + 50], fill=(200, 200, 200))
    d.ellipse([cx + 164, cy + 24, cx + 198, cy + 58], fill=INK)
    d.ellipse([cx + 172, cy + 32, cx + 190, cy + 50], fill=(200, 200, 200))
    d.text((cx + 88, cy + 20), "20", font=F_KICK, fill=(255, 255, 255))

ART = {"ballot": draw_ballot, "troops": draw_troops, "racecar": draw_racecar}

def draw_heroes(d, s):
    heroes = s["heroes"]
    assert len(heroes) == 3
    y0 = 166
    cw = 312
    gap = 20
    for i, hs in enumerate(heroes):
        x = 24 + i * (cw + gap)
        d.text((x, y0), hs["kicker"], font=F_KICK, fill=RED)
        hl = wrap(hs["headline"], F_HERO, cw)
        assert len(hl) <= 3, f"hero headline too long: {hs['headline']}"
        hy = y0 + 16
        for ln in hl:
            d.text((x, hy), ln, font=F_HERO, fill=INK)
            hy += 24
        ay = hy + 4
        ART[hs["art"]](d, x, ay, cw, 92)
        dy = ay + 92 + 8
        dl = wrap(hs["deck"], F_DECK, cw)
        assert len(dl) <= 3, f"hero deck too long: {hs['deck']}"
        for ln in dl:
            d.text((x, dy), ln, font=F_DECK, fill=INK)
            dy += 15
        assert dy <= 386, f"hero {i} overflows: {dy}"
    d.line([(24, 388), (1000, 388)], fill=RULE, width=1)

def project(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (85.0 - lat) / 145.0 * mh
    return x, y

def draw_map_timeline(d, s):
    mx, my, mw, mh = 24, 410, 600, 150
    d.text((mx, 394), "THE WORLD ON 29 NOVEMBER", font=F_SEC, fill=INK)
    d.rectangle([mx, my, mx + mw, my + mh], fill=SOFT, outline=RULE)
    # graticule
    for lon in range(-150, 181, 30):
        x, _ = project(lon, 0, mx, my, mw, mh)
        d.line([(x, my), (x, my + mh)], fill=(222, 216, 202), width=1)
    for lat in (-30, 0, 30, 60):
        _, y = project(0, lat, mx, my, mw, mh)
        d.line([(mx, y), (mx + mw, y)], fill=(222, 216, 202), width=1)
    # rough continents as light blobs (schematic, not a traced map)
    blobs = [(70, 425, 150, 60), (300, 415, 130, 55), (330, 470, 120, 45),
             (470, 430, 110, 50), (180, 480, 90, 50), (470, 500, 70, 35),
             (60, 505, 80, 35)]
    for (bx, by, bw, bh) in blobs:
        d.ellipse([bx, by, bx + bw, by + bh], fill=(214, 206, 188))
    # place pins: compute label boxes first, drop failures (no orphan dots)
    placed = []
    boxes = []
    for p in s["pins"]:
        px, py = project(p["lon"], p["lat"], mx, my, mw, mh)
        lw = F_TAG.getlength(p["label"]) + 8
        # try label slots: right, left, above, below
        slots = [(px + 7, py - 6), (px - lw - 7, py - 6), (px - lw / 2, py - 18), (px - lw / 2, py + 8)]
        chosen = None
        for (lx, ly) in slots:
            if lx < mx or lx + lw > mx + mw or ly < my or ly + 13 > my + mh:
                continue
            box = (lx, ly, lx + lw, ly + 13)
            if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes):
                continue
            # label box must not cover any placed pin dot
            if any(box[0] - 4 <= qx <= box[2] + 4 and box[1] - 4 <= qy <= box[3] + 4 for (qx, qy) in placed):
                continue
            # label box must not cover this pin's own dot
            if box[0] - 4 <= px <= box[2] + 4 and box[1] - 4 <= py <= box[3] + 4:
                continue
            chosen = box
            break
        if chosen is None:
            s.setdefault("pins_dropped_by_geometry", []).append(p["label"])
            continue
        boxes.append(chosen)
        placed.append((px, py))
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=(255, 255, 255))
        d.rectangle(chosen, fill=(255, 255, 255), outline=RULE)
        d.text((chosen[0] + 4, chosen[1] + 1), p["label"], font=F_TAG, fill=INK)
    # timeline (right column)
    tx = 648
    d.text((tx, 394), "29 NOVEMBER IN UTC", font=F_SEC, fill=INK)
    d.line([(tx, 410), (tx, 560)], fill=RULE, width=1)
    ty = 412
    for item in s["timeline"]:
        t = item["time"]
        lines = wrap(item["text"], F_TL, 1000 - tx - 52)
        assert len(lines) <= 2, f"timeline text too long: {item['text']}"
        d.text((tx + 10, ty), t, font=F_KICK, fill=RED)
        d.text((tx + 52, ty), lines[0], font=F_TL, fill=INK)
        ty += 15
        if len(lines) > 1:
            d.text((tx + 52, ty), lines[1], font=F_TL, fill=INK)
            ty += 15
        ty += 6
        assert ty <= 566, f"timeline overflows: {ty}"
    d.line([(24, 574), (1000, 574)], fill=RULE, width=1)

def draw_grid(d, s):
    grid = s["grid"]
    assert len(grid) == 24, f"grid must hold 24 stories, has {len(grid)}"
    y0 = 584
    cw, chh, gap = 156, 88, 8
    for r in range(4):
        for c in range(6):
            st = grid[r * 6 + c]
            x = 24 + c * (cw + gap)
            y = y0 + r * (chh + 6)
            d.text((x, y), st["region"], font=F_TAG, fill=RED)
            hl = wrap(st["headline"], F_HEAD, cw)
            assert len(hl) <= 2, f"grid headline wraps to {len(hl)} lines: {st['headline']}"
            hy = y + 13
            for ln in hl:
                d.text((x, hy), ln, font=F_HEAD, fill=INK)
                hy += 16
            dl = wrap(st["deck"], F_GDECK, cw)
            assert len(dl) <= 3, f"grid deck too long: {st['deck']}"
            dy = hy + 2
            for ln in dl:
                d.text((x, dy), ln, font=F_GDECK, fill=GREY)
                dy += 12
    d.line([(24, 962), (1000, 962)], fill=RULE, width=1)

def draw_footer(d, s):
    txt = ("DATE CHECK — Every story above happened or was first reported on Sunday, "
           "29 November 2026. Research cut-off: " + s["cutoff"] + ".")
    lines = wrap(txt, F_FOOT, 976)
    assert len(lines) <= 2, "footer wraps to more than 2 lines"
    fy = 970
    for ln in lines:
        center(d, fy, ln, F_FOOT, fill=GREY)
        fy += 14
    center(d, 998, "THE DAILY GLOBE  •  One day, one image.", F_FOOT, fill=GREY)

def main():
    s = load()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d, s)
    draw_numbers(d, s)
    draw_heroes(d, s)
    draw_map_timeline(d, s)
    draw_grid(d, s)
    draw_footer(d, s)
    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
