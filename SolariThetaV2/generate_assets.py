import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
B2_DIR = os.path.join(PROJECT_DIR, "assets", "balance2")
DIGITS_DIR = os.path.join(B2_DIR, "digits")
SEC_DIR = os.path.join(B2_DIR, "sec_digits")
SHARED_DIR = os.path.join(PROJECT_DIR, "assets")
os.makedirs(DIGITS_DIR, exist_ok=True)
os.makedirs(SEC_DIR, exist_ok=True)
os.makedirs(SHARED_DIR, exist_ok=True)

S = 2
W, H = 480 * S, 480 * S

BG_DARK = (24, 25, 26, 255)
PANEL_DARK = (32, 33, 35, 255)
TILE_TOP = (38, 39, 41, 255)
TILE_BOT = (31, 32, 34, 255)
RECESS = (12, 13, 14, 255)
BORDER_LIGHT = (68, 70, 72, 255)
BORDER_DARK = (16, 17, 18, 255)
HINGE_BRASS = (128, 106, 82, 255)
HINGE_DARK = (62, 50, 38, 255)
CREAM = (230, 224, 206, 255)
LABEL_ORANGE = (212, 92, 62, 255)
LABEL_MUTED = (182, 178, 168, 255)
RED_ACCENT = (216, 74, 47, 255)

def load_font(names, size):
    for name in names:
        p = f"C:/Windows/Fonts/{name}"
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_screw(draw, cx, cy, r=4):
    cx, cy, r = cx * S, cy * S, r * S
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(54, 56, 58, 255), outline=(18, 19, 20, 255), width=S)
    draw.line([cx - r * 0.6, cy + r * 0.4, cx + r * 0.6, cy - r * 0.4], fill=(22, 23, 24, 255), width=S)

def draw_flap_tile(draw, x, y, w, h, radius=6, stacked=False, hinges=True):
    x0, y0, x1, y1 = x * S, y * S, (x + w) * S, (y + h) * S
    r = radius * S
    draw.rounded_rectangle([x0 - 2*S, y0 - 2*S, x1 + 2*S, y1 + 2*S], radius=r + 2*S, fill=RECESS)

    if stacked:
        for i in range(3, 0, -1):
            off = i * 3 * S
            draw.rounded_rectangle(
                [x0 + S, y0 + off, x1 - S, y1 + off],
                radius=r, fill=(24 + i*2, 25 + i*2, 26 + i*2, 255), outline=BORDER_DARK, width=S
            )

    ym = (y0 + y1) // 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=TILE_BOT, outline=BORDER_LIGHT, width=S)
    draw.rounded_rectangle([x0 + S, y0 + S, x1 - S, ym], radius=max(1, r - S), fill=TILE_TOP)
    draw.line([x0 + S, ym, x1 - S, ym], fill=RECESS, width=2*S)

    if hinges:
        hw = max(2, int(w * 0.06)) * S
        hh = max(8, int(h * 0.14)) * S
        draw.rounded_rectangle([x0 - S, ym - hh//2, x0 + hw, ym + hh//2], radius=2*S, fill=HINGE_BRASS, outline=HINGE_DARK, width=S)
        draw.rounded_rectangle([x1 - hw, ym - hh//2, x1 + S, ym + hh//2], radius=2*S, fill=HINGE_BRASS, outline=HINGE_DARK, width=S)

def draw_weather_icon(draw, cx, cy):
    cx, cy = cx * S, cy * S
    draw.ellipse([cx - 2*S, cy - 11*S, cx + 8*S, cy - 1*S], fill=CREAM)
    draw.ellipse([cx - 10*S, cy - 5*S, cx, cy + 5*S], fill=CREAM)
    draw.ellipse([cx - 5*S, cy - 8*S, cx + 6*S, cy + 4*S], fill=CREAM)
    draw.ellipse([cx + 1*S, cy - 4*S, cx + 10*S, cy + 5*S], fill=CREAM)
    draw.rectangle([cx - 6*S, cy, cx + 6*S, cy + 5*S], fill=CREAM)

def draw_shoe_icon(draw, cx, cy):
    cx, cy = cx * S, cy * S
    pts = [
        (cx - 9*S, cy - 6*S), (cx - 2*S, cy - 6*S),
        (cx + 3*S, cy - 1*S), (cx + 10*S, cy + 1*S),
        (cx + 10*S, cy + 5*S), (cx - 9*S, cy + 5*S)
    ]
    draw.polygon(pts, fill=CREAM)

def draw_heart_icon(draw, cx, cy):
    cx, cy = cx * S, cy * S
    r = 4.5 * S
    draw.ellipse([cx - 2*r, cy - r - 2*S, cx, cy + r - 2*S], fill=RED_ACCENT)
    draw.ellipse([cx, cy - r - 2*S, cx + 2*r, cy + r - 2*S], fill=RED_ACCENT)
    draw.polygon([(cx - 2*r + S, cy - S), (cx + 2*r - S, cy - S), (cx, cy + 8*S)], fill=RED_ACCENT)

def generate_digit_sets():
    # Large HH:MM digits (64x118) with split seam baked in
    f_big = load_font(["bahnschrift.ttf", "arialbd.ttf"], 90 * S)
    big_out = {}
    for ch in "0123456789":
        im = Image.new("RGBA", (64 * S, 118 * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((32 * S, 59 * S), ch, fill=CREAM, font=f_big, anchor="mm")
        d.rectangle([3 * S, 58 * S, 61 * S, 61 * S], fill=RECESS)
        out = im.resize((64, 118), Image.Resampling.LANCZOS)
        out.save(os.path.join(DIGITS_DIR, f"{ch}.png"), format="PNG", optimize=True)
        big_out[ch] = out

    # Compact SS digits (26x38) right next to 10:10
    f_sec = load_font(["bahnschrift.ttf", "arialbd.ttf"], 27 * S)
    sec_out = {}
    for ch in "0123456789":
        im = Image.new("RGBA", (26 * S, 38 * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((13 * S, 19 * S), ch, fill=CREAM, font=f_sec, anchor="mm")
        d.rectangle([2 * S, 18 * S, 24 * S, 20 * S], fill=RECESS)
        out = im.resize((26, 38), Image.Resampling.LANCZOS)
        out.save(os.path.join(SEC_DIR, f"{ch}.png"), format="PNG", optimize=True)
        sec_out[ch] = out

    return big_out, sec_out

def build_bg():
    img = Image.new("RGBA", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    # Subtle top metallic gradient
    for y in range(95 * S):
        v = int(38 - (y / (95 * S)) * 14)
        draw.line([0, y, W, y], fill=(v, v + 1, v + 2, 255))

    # --- Top Header Strip (y=72..94) ---
    draw.rectangle([0, 72*S, W, 94*S], fill=(42, 43, 45, 255))
    draw.line([0, 72*S, W, 72*S], fill=BORDER_LIGHT, width=S)
    draw.line([0, 94*S, W, 94*S], fill=BORDER_DARK, width=2*S)
    draw_screw(draw, 94, 83, 4)
    draw_screw(draw, 386, 83, 4)
    f_hdr = load_font(["segoeuib.ttf", "arialbd.ttf"], 12 * S)
    draw.text((240 * S, 83 * S), "SOLARI - THETA    ATHENS • GREECE", fill=CREAM, font=f_hdr, anchor="mm")

    # --- Main Time Split-Flap Tiles (HH : MM) ---
    for tx in (74, 144, 232, 302):
        draw_flap_tile(draw, tx, 112, 64, 118, radius=6, stacked=True, hinges=True)

    # Center Colon Dots (between x=190 and x=214 -> x=202)
    for cy in (154, 188):
        draw.ellipse([215*S, (cy - 5)*S, 225*S, (cy + 5)*S], fill=CREAM)

    # --- Compact Seconds Tiles right next to MM (x=360, 389; y=116; 26x38) ---
    draw.rounded_rectangle([378*S, 188*S, 441*S, 234*S], radius=6*S, fill=RECESS, outline=BORDER_LIGHT, width=S)
    draw_flap_tile(draw, 382, 192, 26, 38, radius=3, stacked=False, hinges=True)
    draw_flap_tile(draw, 411, 192, 26, 38, radius=3, stacked=False, hinges=True)

    # --- Middle Divider Strip (y=248..270) ---
    draw.rectangle([0, 248*S, W, 270*S], fill=(40, 41, 43, 255))
    draw.line([0, 248*S, W, 248*S], fill=BORDER_LIGHT, width=S)
    draw.line([0, 270*S, W, 270*S], fill=BORDER_DARK, width=2*S)
    draw_screw(draw, 34, 259, 4)
    draw_screw(draw, 446, 259, 4)

    f_mid = load_font(["segoeuib.ttf", "arialbd.ttf"], 11 * S)
    draw.text((158 * S, 259 * S), "FLIGHT / TIME", fill=CREAM, font=f_mid, anchor="mm")
    draw.ellipse([226*S, 256*S, 232*S, 262*S], fill=RED_ACCENT)
    draw.ellipse([238*S, 256*S, 244*S, 262*S], fill=CREAM)
    draw.ellipse([250*S, 256*S, 256*S, 262*S], fill=(75, 77, 80, 255))
    f_hor = load_font(["segoeui.ttf", "arial.ttf"], 10 * S)
    draw.text((336 * S, 259 * S), "THETA HOROLOGY", fill=LABEL_MUTED, font=f_hor, anchor="mm")

    # --- Date Split-Flap Row (SAT 26 DEC) ---
    for dx in (64, 105, 146, 199, 240, 293, 334, 375):
        draw_flap_tile(draw, dx, 278, 38, 52, radius=5, stacked=False, hinges=True)

    # --- Bottom Stats Row (TEMP | STEPS | BPM) ---
    f_lbl = load_font(["segoeuib.ttf", "arialbd.ttf"], 9 * S)

    draw_flap_tile(draw, 74, 340, 66, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([143*S, 340*S, 176*S, 382*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_weather_icon(draw, 159, 355)
    draw.text((159.5 * S, 373 * S), "TEMP", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    draw_flap_tile(draw, 184, 340, 76, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([263*S, 340*S, 296*S, 382*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_shoe_icon(draw, 279, 355)
    draw.text((279.5 * S, 373 * S), "STEPS", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    draw_flap_tile(draw, 304, 340, 66, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([373*S, 340*S, 406*S, 382*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_heart_icon(draw, 389, 355)
    draw.text((389.5 * S, 373 * S), "BPM", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    # --- Bottom Battery Bar Housing (12 segments) ---
    draw.rounded_rectangle([113*S, 394*S, 266*S, 420*S], radius=5*S, fill=RECESS, outline=BORDER_LIGHT, width=S)
    for i in range(12):
        sx = (118 + i * 12) * S
        draw.rounded_rectangle([sx, 399*S, sx + 9*S, 415*S], radius=2*S, fill=(38, 40, 42, 255))

    draw.rounded_rectangle([274*S, 394*S, 366*S, 420*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)

    f_micro = load_font(["segoeui.ttf", "arial.ttf"], 9 * S)
    draw.text((240 * S, 438 * S), "MOD. SOLARI-Θ   REG. N. 1144540", fill=LABEL_MUTED, font=f_micro, anchor="mm")

    return img.resize((480, 480), Image.Resampling.LANCZOS)

def build_preview(bg, big_digits, sec_digits):
    img = bg.copy()
    draw = ImageDraw.Draw(img)

    # Paste 10:10 and side 36 seconds
    img.alpha_composite(big_digits["1"], (74, 112))
    img.alpha_composite(big_digits["0"], (144, 112))
    img.alpha_composite(big_digits["1"], (232, 112))
    img.alpha_composite(big_digits["0"], (302, 112))
    img.alpha_composite(sec_digits["3"], (382, 192))
    img.alpha_composite(sec_digits["6"], (411, 192))

    f_date = load_font(["bahnschrift.ttf", "arialbd.ttf"], 33)
    for dx, ch in zip((83, 124, 165, 218, 259, 312, 353, 394), "SAT26DEC"):
        draw.text((dx, 304), ch, fill=CREAM, font=f_date, anchor="mm")
        draw.rectangle([dx - 17, 303, dx + 17, 304], fill=(16, 17, 18, 255))

    f_stat = load_font(["bahnschrift.ttf", "arialbd.ttf"], 21)
    f_bat = load_font(["bahnschrift.ttf", "arialbd.ttf"], 16)
    draw.text((107, 361), "18°C", fill=CREAM, font=f_stat, anchor="mm")
    draw.text((222, 361), "8,420", fill=CREAM, font=f_stat, anchor="mm")
    draw.text((337, 361), "74", fill=CREAM, font=f_stat, anchor="mm")

    for i in range(10):
        sx = 118 + i * 12
        draw.rounded_rectangle([sx, 399, sx + 9, 415], radius=2, fill=RED_ACCENT)
    draw.text((320, 407), "BAT • 82%", fill=CREAM, font=f_bat, anchor="mm")

    mask = Image.new("L", (480, 480), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, 479, 479], fill=255)
    round_preview = Image.new("RGBA", (480, 480), (0, 0, 0, 0))
    round_preview.paste(img, (0, 0), mask)
    return round_preview

big_d, sec_d = generate_digit_sets()
bg = build_bg()
bg.save(os.path.join(B2_DIR, "bg.png"), format="PNG", optimize=True)

preview = build_preview(bg, big_d, sec_d)
preview_path = os.path.join(SHARED_DIR, "icon.png")
preview.save(preview_path, format="PNG", optimize=True)

icon100 = preview.resize((100, 100), Image.Resampling.LANCZOS)
icon100.save(os.path.join(B2_DIR, "icon.png"), format="PNG", optimize=True)

kb = os.path.getsize(preview_path) / 1024
print(f"Updated SolariThetaV2 (480x480) with side seconds! Preview: {preview_path} ({kb:.1f} KB)")