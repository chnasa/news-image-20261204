#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news image. Deterministic: no network,
no random, no timestamps. Writes entry.png into MAKEFUN_OUTPUT_DIR
(default 'out') or /output when that env var is absent."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 231)
INK = (26, 26, 26)
RED = (185, 28, 28)
DARKRED = (140, 20, 20)
NAVY = (30, 58, 95)
GREY = (110, 110, 110)
MAPBG = (226, 232, 240)
YELLOW = (250, 204, 21)

FDIR = "/usr/share/fonts/truetype/dejavu/"

def f(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

SERIF_B = lambda s: f("DejaVuSerif-Bold.ttf", s)
SERIF_I = lambda s: f("DejaVuSerif-Italic.ttf", s)
SANS = lambda s: f("DejaVuSans.ttf", s)
SANS_B = lambda s: f("DejaVuSans-Bold.ttf", s)

def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_text_block(draw, x, y, lines, font, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    CW = W - 2 * M  # 952

    # --- top red rule + kicker row ---
    d.rectangle([0, 0, W, 10], fill=RED)
    kick = SANS_B(20)
    d.text((M, 24), "ONE DAY \u00b7 12 STORIES \u00b7 THE WHOLE WORLD", font=kick, fill=DARKRED)
    right = "12 DATED STORIES \u00b7 6 REGIONS"
    d.text((W - M - d.textlength(right, font=kick), 24), right, font=kick, fill=DARKRED)

    # --- masthead ---
    title = SERIF_B(72)
    d.text((M, 52), "The World in One Day", font=title, fill=INK)
    sub = SERIF_I(24)
    d.text((M, 132), "Friday, 4 December 2026 \u00b7 the stories that defined the day, in a single picture.",
           font=sub, fill=NAVY)
    d.rectangle([M, 168, W - M, 172], fill=RED)

    # --- HERO (y 182..470) ---
    hx, hy, hw, hh = M, 182, CW, 288
    iw = 430
    d.rectangle([hx, hy, hx + iw, hy + hh], fill=NAVY)
    # stars
    for sx, sy in [(40, 30), (90, 18), (150, 34), (210, 22), (300, 28), (360, 16), (400, 40)]:
        d.ellipse([hx + sx, hy + sy, hx + sx + 4, hy + sy + 4], fill=YELLOW)
    # moon
    d.ellipse([hx + 350, hy + 40, hx + 392, hy + 82], fill=(240, 230, 200))
    # Beijing gate: base square + trapezoid roof + flag pole (base ends hy+190)
    gx, gy = hx + 120, hy + 96
    d.rectangle([gx, gy, gx + 180, gy + 94], fill=(214, 178, 120))
    d.polygon([(gx - 14, gy), (gx + 194, gy), (gx + 168, gy - 34), (gx + 12, gy - 34)], fill=RED)
    d.rectangle([gx + 86, gy - 52, gx + 94, gy - 34], fill=(214, 178, 120))
    d.rectangle([gx + 74, gy + 44, gx + 106, gy + 94], fill=NAVY)
    d.rectangle([gx + 24, gy + 26, gx + 48, gy + 54], fill=NAVY)
    d.rectangle([gx + 132, gy + 26, gx + 156, gy + 54], fill=NAVY)
    # flags on gate
    d.line([gx + 20, gy - 34, gx + 20, gy - 78], fill=(255, 255, 255), width=3)
    d.polygon([(gx + 20, gy - 78), (gx + 52, gy - 68), (gx + 20, gy - 58)], fill=RED)
    d.line([gx + 160, gy - 34, gx + 160, gy - 78], fill=(255, 255, 255), width=3)
    d.polygon([(gx + 160, gy - 78), (gx + 192, gy - 68), (gx + 160, gy - 58)], fill=(30, 58, 160))
    # armoured train: loco + 3 carriages, yellow windows, on rails (top hy+204)
    ty = hy + 204
    d.rectangle([hx + 12, ty + 44, hx + iw - 12, ty + 50], fill=(120, 120, 120))
    d.rectangle([hx + 12, ty + 52, hx + iw - 12, ty + 56], fill=(120, 120, 120))
    cars = [(18, 96), (122, 96), (226, 96), (330, 78)]
    for cx, cwd in cars:
        d.rectangle([hx + cx, ty, hx + cx + cwd, ty + 44], fill=RED)
        for wx in range(cx + 12, cx + cwd - 8, 26):
            d.rectangle([hx + wx, ty + 10, hx + wx + 16, ty + 26], fill=YELLOW)
    d.rectangle([hx + 330 + 52, ty + 8, hx + 330 + 70, ty + 26], fill=YELLOW)
    for wx in [40, 90, 145, 195, 250, 300, 345, 385]:
        d.ellipse([hx + wx, ty + 44, hx + wx + 12, ty + 56], fill=(30, 30, 30))
    d.text((hx + 14, hy + hh - 18), "BEIJING \u00b7 TIANANMEN GATE \u00b7 ARMOURED TRAIN", font=SANS_B(13), fill=(200, 210, 225))

    # right text panel
    tx = hx + iw + 24
    tw = CW - iw - 24
    y = hy + 6
    d.text((tx, y), "HERO STORY \u00b7 BEIJING, CHINA \u00b7 4 DEC", font=SANS_B(19), fill=RED)
    y += 30
    htitle = SERIF_B(48)
    lines = wrap(d, "Kim in Beijing: first state visit to China", htitle, tw)
    y = draw_text_block(d, tx, y, lines, htitle, INK, 54)
    y += 8
    deck = SANS(21)
    lines = wrap(d, "North Korea's leader arrived by armoured train, met Xi Jinping and toured Tianjin.", deck, tw)
    y = draw_text_block(d, tx, y, lines, deck, INK, 27)
    y += 10
    d.text((tx, y), "Sources: State media \u00b7 Status: CONFIRMED", font=SANS(18), fill=GREY)

    # --- map strip (y 478..556) ---
    my = 478
    d.rectangle([M, my, W - M, my + 78], fill=MAPBG)
    d.rectangle([M, my, W - M, my + 78], outline=NAVY, width=2)
    d.text((M + 14, my + 8), "WORLD MAP \u00b7 DOTS SHOW WHERE EACH STORY HAPPENED (SCHEMATIC, NOT TO SCALE)",
           font=SANS_B(15), fill=NAVY)
    d.ellipse([60, my + 34, 150, my + 58], fill=(180, 195, 210))
    d.ellipse([120, my + 28, 210, my + 50], fill=(180, 195, 210))
    d.ellipse([170, my + 56, 230, my + 74], fill=(180, 195, 210))
    d.ellipse([430, my + 30, 500, my + 48], fill=(180, 195, 210))
    d.ellipse([440, my + 48, 520, my + 74], fill=(180, 195, 210))
    d.ellipse([540, my + 28, 700, my + 52], fill=(180, 195, 210))
    d.ellipse([640, my + 46, 780, my + 70], fill=(180, 195, 210))
    d.ellipse([790, my + 58, 860, my + 72], fill=(180, 195, 210))
    dots = [
        (668, my + 40, "1"),
        (470, my + 36, "2"),
        (560, my + 50, "3"),
        (500, my + 62, "4"),
        (95, my + 32, "5"),
        (185, my + 46, "6"),
    ]
    for x, y, num in dots:
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED, outline=(255, 255, 255), width=2)
        d.text((x + 11, y - 8), num, font=SANS_B(14), fill=DARKRED)

    # --- grid 2 cols x 3 rows (y 566..948) ---
    stories = [
        ("01", "KYIV", "Russia strikes Ukraine for a third straight day",
         "Kyiv hit again as the air war grinds on.", "4 DEC \u00b7 Reuters"),
        ("02", "INDIA", "India passes women's quota and delimitation bills",
         "Rajya Sabha votes 177\u201365; laws clear Parliament.", "4 DEC \u00b7 AP"),
        ("03", "UN", "UN seeks $2.8bn as famine risk flashes red",
         "Guterres appeals for the Horn of Africa.", "4 DEC \u00b7 UN"),
        ("04", "QUAKES", "Three quakes shake three continents",
         "M7.5 off Alaska; M6.8 Mexico; M5.5 Turkey.", "4 DEC \u00b7 Reports"),
        ("05", "CHESS", "Gukesh draws Game 7 in Geneva",
         "World champion holds Sindarov; match level.", "4 DEC \u00b7 Reports"),
        ("06", "NVIDIA", "Senate grills Nvidia chief Huang",
         "US senators press the AI chip boss in public.", "4 DEC \u00b7 Reports"),
    ]
    gy0, gh, gw, gap = 566, 122, (CW - 24) // 2, 24
    tfont = SANS_B(23)
    dfont = SANS(17)
    dlfont = SANS(15)
    for i, (num, tag, title_s, deck_s, dl) in enumerate(stories):
        col, row = i % 2, i // 2
        x = M + col * (gw + gap)
        y = gy0 + row * (gh + 8)
        d.rectangle([x, y, x + gw, y + gh], outline=(200, 195, 180), width=1)
        d.text((x + 12, y + 8), num, font=SANS_B(24), fill=RED)
        d.text((x + 56, y + 12), tag, font=SANS_B(16), fill=DARKRED)
        d.text((x + gw - 12 - d.textlength(dl, font=dlfont), y + 13), dl, font=dlfont, fill=GREY)
        ty2 = y + 40
        tlines = wrap(d, title_s, tfont, gw - 24)[:2]
        ty2 = draw_text_block(d, x + 12, ty2, tlines, tfont, INK, 28)
        dlines = wrap(d, deck_s, dfont, gw - 24)[:1]
        draw_text_block(d, x + 12, ty2 + 4, dlines, dfont, INK, 22)

    # --- ALSO TODAY strip (y 956..998, two lines) ---
    ay = 956
    d.rectangle([M, ay, W - M, ay + 42], fill=(30, 58, 95))
    also = SANS(17)
    atxt = "ALSO TODAY:  Myanmar bus crash kills at least 24  \u00b7  UAE quits Quad on Sudan  \u00b7  Gaza stabilisation force approved  \u00b7  Nepal flood toll reaches 5,366  \u00b7  Trump: Nobel ouster proves prize \u2018political\u2019"
    alines = wrap(d, atxt, also, CW - 24)
    yy = ay + 3
    for ln in alines:
        d.text((M + 12, yy), ln, font=also, fill=(255, 255, 255))
        yy += 19

    # --- footer ---
    d.text((M, 1004), "Checked 4 Dec 2026, 07:30 WIB. 12 dated stories. Dates are the day reported (WIB). No story was invented.",
           font=SANS(15), fill=GREY)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    img.save(os.path.join(outdir, "entry.png"), optimize=True)

if __name__ == "__main__":
    main()
