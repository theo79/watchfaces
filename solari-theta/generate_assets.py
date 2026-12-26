import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = r"C:\Users\theoc\Documents\projects\watchfaces\solari-theta"
BIP6_DIR = os.path.join(PROJECT_DIR, "assets", "bip6")
SHARED_DIR = os.path.join(PROJECT_DIR, "assets")
os.makedirs(BIP6_DIR, exist_ok=True)
os.makedirs(SHARED_DIR, exist_ok=True)

S = 2  # 2x supersampling
W, H = 390 * S, 450 * S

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

def draw_screw(draw, cx, cy, r=5):
    cx, cy, r = cx * S, cy * S, r * S
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(54, 56, 58, 255), outline=(18, 19, 20, 255), width=S)
    draw.line([cx - r * 0.6, cy + r * 0.4, cx + r * 0.6, cy - r * 0.4], fill=(22, 23, 24, 255), width=S)

def draw_flap_tile(draw, x, y, w, h, radius=6, stacked=False, hinges=True):
    x0, y0, x1, y1 = x * S, y * S, (x + w) * S, (y + h) * S
    r = radius * S

    # Outer recessed shadow
    draw.rounded_rectangle([x0 - 2*S, y0 - 2*S, x1 + 2*S, y1 + 2*S], radius=r + 2*S, fill=RECESS)

    # Stacked flap edges at bottom for large time tiles
    if stacked:
        for i in range(3, 0, -1):
            off = i * 3 * S
            draw.rounded_rectangle(
                [x0 + S, y0 + off, x1 - S, y1 + off],
                radius=r, fill=(24 + i*2, 25 + i*2, 26 + i*2, 255), outline=BORDER_DARK, width=S
            )

    # Top half & bottom half of flap
    ym = (y0 + y1) // 2
    draw.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=TILE_BOT, outline=BORDER_LIGHT, width=S)
    draw.rounded_rectangle([x0 + S, y0 + S, x1 - S, ym], radius=max(1, r - S), fill=TILE_TOP)

    # Horizontal split seam
    draw.line([x0 + S, ym, x1 - S, ym], fill=RECESS, width=2*S)

    # Side hinges
    if hinges:
        hw = max(3, int(w * 0.06)) * S
        hh = max(10, int(h * 0.14)) * S
        # Left hinge
        draw.rounded_rectangle([x0 - S, ym - hh//2, x0 + hw, ym + hh//2], radius=2*S, fill=HINGE_BRASS, outline=HINGE_DARK, width=S)
        # Right hinge
        draw.rounded_rectangle([x1 - hw, ym - hh//2, x1 + S, ym + hh//2], radius=2*S, fill=HINGE_BRASS, outline=HINGE_DARK, width=S)

def draw_weather_icon(draw, cx, cy):
    cx, cy = cx * S, cy * S
    # Small sun behind cloud
    draw.ellipse([cx - 2*S, cy - 11*S, cx + 8*S, cy - 1*S], fill=CREAM)
    # Cloud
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

def build_bg():
    img = Image.new("RGBA", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    # Subtle matte metallic panel backdrop
    draw.rectangle([0, 0, W, H], fill=BG_DARK)
    # Top subtle highlight gradient
    for y in range(70 * S):
        v = int(38 - (y / (70 * S)) * 14)
        draw.line([0, y, W, y], fill=(v, v + 1, v + 2, 255))

    # --- Top Header Strip ---
    draw.rectangle([0, 44*S, W, 68*S], fill=(42, 43, 45, 255))
    draw.line([0, 44*S, W, 44*S], fill=BORDER_LIGHT, width=S)
    draw.line([0, 68*S, W, 68*S], fill=BORDER_DARK, width=2*S)
    draw_screw(draw, 11, 56, 4)
    draw_screw(draw, 379, 56, 4)

    f_hdr = load_font(["segoeuib.ttf", "arialbd.ttf"], 12 * S)
    draw.text((148 * S, 56 * S), "SOLARI - THETA    ATHENS • GREECE", fill=CREAM, font=f_hdr, anchor="mm")

    # Top-Right Seconds Housing (2 tiles)
    draw.rounded_rectangle([294*S, 14*S, 372*S, 72*S], radius=7*S, fill=RECESS, outline=BORDER_LIGHT, width=S)
    draw_flap_tile(draw, 298, 17, 34, 52, radius=4, stacked=False, hinges=True)
    draw_flap_tile(draw, 334, 17, 34, 52, radius=4, stacked=False, hinges=True)

    # --- Main Time Split-Flap Tiles (HH : MM) ---
    for tx in (18, 100, 214, 296):
        draw_flap_tile(draw, tx, 78, 76, 144, radius=7, stacked=True, hinges=True)

    # Center Colon Dots
    for cy in (132, 170):
        draw.ellipse([189*S, (cy - 6)*S, 201*S, (cy + 6)*S], fill=CREAM)

    # --- Middle Divider Strip ---
    draw.rectangle([0, 238*S, W, 262*S], fill=(40, 41, 43, 255))
    draw.line([0, 238*S, W, 238*S], fill=BORDER_LIGHT, width=S)
    draw.line([0, 262*S, W, 262*S], fill=BORDER_DARK, width=2*S)
    draw_screw(draw, 11, 250, 4)
    draw_screw(draw, 379, 250, 4)

    f_mid = load_font(["segoeuib.ttf", "arialbd.ttf"], 11 * S)
    draw.text((146 * S, 250 * S), "FLIGHT / TIME", fill=CREAM, font=f_mid, anchor="mm")
    # Three status dots
    draw.ellipse([195*S, 247*S, 201*S, 253*S], fill=RED_ACCENT)
    draw.ellipse([207*S, 247*S, 213*S, 253*S], fill=CREAM)
    draw.ellipse([219*S, 247*S, 225*S, 253*S], fill=(75, 77, 80, 255))
    f_hor = load_font(["segoeui.ttf", "arial.ttf"], 10 * S)
    draw.text((322 * S, 250 * S), "THETA HOROLOGY", fill=LABEL_MUTED, font=f_hor, anchor="mm")

    # --- Date Split-Flap Row (SAT 26 DEC) ---
    for dx in (18, 59, 100, 154, 195, 249, 290, 331):
        draw_flap_tile(draw, dx, 270, 38, 62, radius=5, stacked=False, hinges=True)

    # Subtle separator line above stats
    draw.line([14*S, 338*S, 376*S, 338*S], fill=(48, 50, 52, 255), width=S)

    # --- Bottom Stats Row ---
    # 1. TEMP
    draw_flap_tile(draw, 18, 344, 74, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([95*S, 344*S, 130*S, 386*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_weather_icon(draw, 112, 359)
    f_lbl = load_font(["segoeuib.ttf", "arialbd.ttf"], 9 * S)
    draw.text((112.5 * S, 377 * S), "TEMP", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    # 2. STEPS
    draw_flap_tile(draw, 138, 344, 92, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([233*S, 344*S, 266*S, 386*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_shoe_icon(draw, 249, 359)
    draw.text((249.5 * S, 377 * S), "STEPS", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    # 3. HEART RATE
    draw_flap_tile(draw, 274, 344, 60, 42, radius=5, stacked=False, hinges=True)
    draw.rounded_rectangle([337*S, 344*S, 372*S, 386*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)
    draw_heart_icon(draw, 354, 359)
    draw.text((354.5 * S, 377 * S), "BPM", fill=LABEL_ORANGE, font=f_lbl, anchor="mm")

    # --- Bottom Battery Bar Housing ---
    draw.rounded_rectangle([18*S, 399*S, 248*S, 425*S], radius=5*S, fill=RECESS, outline=BORDER_LIGHT, width=S)
    for i in range(16):
        sx = (23 + i * 14) * S
        draw.rounded_rectangle([sx, 404*S, sx + 11*S, 420*S], radius=2*S, fill=(38, 40, 42, 255))

    # Right Battery Text Box
    draw.rounded_rectangle([256*S, 399*S, 372*S, 425*S], radius=5*S, fill=PANEL_DARK, outline=BORDER_LIGHT, width=S)

    # --- Bottom Micro Text ---
    f_micro = load_font(["segoeui.ttf", "arial.ttf"], 9 * S)
    draw.text((195 * S, 438 * S), "MOD. SOLARI-Θ    REG. N. 1144118", fill=LABEL_MUTED, font=f_micro, anchor="mm")

    return img.resize((390, 450), Image.Resampling.LANCZOS)

def build_preview(bg):
    img = bg.copy()
    draw = ImageDraw.Draw(img)

    f_sec = load_font(["bahnschrift.ttf", "arialbd.ttf"], 34)
    f_time = load_font(["bahnschrift.ttf", "arialbd.ttf"], 108)
    f_date = load_font(["bahnschrift.ttf", "arialbd.ttf"], 38)
    f_stat = load_font(["bahnschrift.ttf", "arialbd.ttf"], 23)
    f_bat = load_font(["bahnschrift.ttf", "arialbd.ttf"], 19)

    # Seconds: 36
    draw.text((315, 43), "3", fill=CREAM, font=f_sec, anchor="mm")
    draw.text((351, 43), "6", fill=CREAM, font=f_sec, anchor="mm")
    draw.rectangle([299, 42, 331, 43], fill=(16, 17, 18, 255))
    draw.rectangle([335, 42, 367, 43], fill=(16, 17, 18, 255))

    # Time: 10:10
    for tx, ch in zip((56, 138, 252, 334), ("1", "0", "1", "0")):
        draw.text((tx, 150), ch, fill=CREAM, font=f_time, anchor="mm")
        draw.rectangle([tx - 34, 149, tx + 34, 151], fill=(16, 17, 18, 255))

    # Date: SAT 26 DEC
    for dx, ch in zip((37, 78, 119, 173, 214, 268, 309, 350), "SAT26DEC"):
        draw.text((dx, 301), ch, fill=CREAM, font=f_date, anchor="mm")
        draw.rectangle([dx - 17, 300, dx + 17, 301], fill=(16, 17, 18, 255))

    # Bottom stats
    draw.text((55, 365), "18°C", fill=CREAM, font=f_stat, anchor="mm")
    draw.text((184, 365), "8,420", fill=CREAM, font=f_stat, anchor="mm")
    draw.text((304, 365), "74", fill=CREAM, font=f_stat, anchor="mm")

    # Battery bar (82% -> 13/16 segments lit)
    for i in range(13):
        sx = 23 + i * 14
        draw.rounded_rectangle([sx, 404, sx + 11, 420], radius=2, fill=RED_ACCENT)
    draw.text((314, 412), "BAT • 82%", fill=CREAM, font=f_bat, anchor="mm")

    return img

bg = build_bg()
bg.save(os.path.join(BIP6_DIR, "bg.png"), format="PNG", optimize=True)

preview = build_preview(bg)
preview_path = os.path.join(SHARED_DIR, "icon.png")
preview.convert("RGB").save(preview_path, format="PNG", optimize=True)

# 100x100 icon inside assets/bip6/
icon100 = preview.crop((0, 30, 390, 420)).resize((100, 100), Image.Resampling.LANCZOS)
icon100.save(os.path.join(BIP6_DIR, "icon.png"), format="PNG", optimize=True)

kb = os.path.getsize(preview_path) / 1024
print(f"Generated Solari-theta assets! Preview: {preview_path} ({kb:.1f} KB)")