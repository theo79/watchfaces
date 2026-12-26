import math
import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = r"C:\Users\theoc\Documents\projects\watchfaces\simple-digital-theta"
BIP6_DIR = os.path.join(PROJECT_DIR, "assets", "bip6")
DIGITS_DIR = os.path.join(BIP6_DIR, "digits")
SHARED_DIR = os.path.join(PROJECT_DIR, "assets")
os.makedirs(DIGITS_DIR, exist_ok=True)
os.makedirs(SHARED_DIR, exist_ok=True)

S = 2  # 2x supersampling
W, H = 390 * S, 450 * S

BLACK = (0, 0, 0, 255)
WHITE = (255, 255, 255, 255)
MUTED = (156, 163, 175, 255)
TRACK = (38, 42, 48, 255)
STEP_COLOR = (52, 211, 153, 255)
BAT_COLOR = (56, 189, 248, 255)
TEMP_COLOR = (251, 146, 60, 255)

def load_font(names, size):
    for name in names:
        p = f"C:/Windows/Fonts/{name}"
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_arc_rounded(draw, cx, cy, r, start_deg_12, end_deg_12, width, color):
    # Convert 12-o'clock-based clockwise degrees to PIL 3-o'clock-based degrees
    if end_deg_12 <= start_deg_12:
        return
    pil_start = start_deg_12 - 90
    pil_end = end_deg_12 - 90
    bbox = [cx - r, cy - r, cx + r, cy + r]
    draw.arc(bbox, start=pil_start, end=pil_end, fill=color, width=width)
    # Rounded end caps
    cap_r = width / 2.0
    for deg in (pil_start, pil_end):
        rad = math.radians(deg)
        ex = cx + (r - cap_r) * math.cos(rad)
        ey = cy + (r - cap_r) * math.sin(rad)
        draw.ellipse([ex - cap_r, ey - cap_r, ex + cap_r, ey + cap_r], fill=color)

def draw_shoe_icon(draw, cx, cy, color):
    cx, cy = cx * S, cy * S
    pts = [
        (cx - 8*S, cy - 5*S), (cx - 2*S, cy - 5*S),
        (cx + 3*S, cy - 1*S), (cx + 9*S, cy + 1*S),
        (cx + 9*S, cy + 4*S), (cx - 8*S, cy + 4*S)
    ]
    draw.polygon(pts, fill=color)

def draw_bolt_icon(draw, cx, cy, color):
    cx, cy = cx * S, cy * S
    pts = [
        (cx + 2*S, cy - 8*S), (cx - 5*S, cy + 1*S),
        (cx, cy + 1*S), (cx - 2*S, cy + 8*S),
        (cx + 5*S, cy - 1*S), (cx, cy - 1*S)
    ]
    draw.polygon(pts, fill=color)

def generate_digits():
    # Generate tall condensed white digits (76x190) and colon (30x190)
    # Using Bahnschrift Condensed / Arial Narrow, then vertically refined for exact Apple-style proportion
    font = load_font(["bahnschrift.ttf", "arialnb.ttf", "arialbd.ttf"], 210 * S)
    dw, dh = 76 * S, 190 * S
    digits_out = {}

    for ch in "0123456789":
        # Render slightly wider then condense cleanly to match tall narrow look
        tmp = Image.new("RGBA", (110 * S, dh), (0, 0, 0, 0))
        td = ImageDraw.Draw(tmp)
        td.text((55 * S, dh // 2 + 6 * S), ch, fill=WHITE, font=font, anchor="mm")
        condensed = tmp.resize((dw, dh), Image.Resampling.LANCZOS)
        out = condensed.resize((76, 190), Image.Resampling.LANCZOS)
        out.save(os.path.join(DIGITS_DIR, f"{ch}.png"), format="PNG", optimize=True)
        digits_out[ch] = out

    # Colon (30x190)
    c_img = Image.new("RGBA", (30 * S, dh), (0, 0, 0, 0))
    cd = ImageDraw.Draw(c_img)
    r = 7 * S
    for cy in (int(dh * 0.36), int(dh * 0.64)):
        cd.ellipse([15*S - r, cy - r, 15*S + r, cy + r], fill=WHITE)
    colon_out = c_img.resize((30, 190), Image.Resampling.LANCZOS)
    colon_out.save(os.path.join(DIGITS_DIR, "colon.png"), format="PNG", optimize=True)
    digits_out[":"] = colon_out
    return digits_out

def build_bg():
    img = Image.new("RGBA", (W, H), BLACK)
    draw = ImageDraw.Draw(img)

    # 3 dark gauge background tracks (270-deg open at bottom)
    for cx in (72, 195, 318):
        draw_arc_rounded(draw, cx * S, 357 * S, 53 * S, -135, 135, 9 * S, TRACK)

    # Subtle bottom-gap icons for Steps & Battery
    draw_shoe_icon(draw, 72, 402, STEP_COLOR)
    draw_bolt_icon(draw, 195, 402, BAT_COLOR)

    out = img.resize((390, 450), Image.Resampling.LANCZOS)
    out.save(os.path.join(BIP6_DIR, "bg.png"), format="PNG", optimize=True)
    return out

def build_preview(bg, digits):
    # Render 2x supersampled preview then downsample to crisp 390x450
    img = bg.resize((W, H), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(img)

    # Date
    f_date = load_font(["segoeuib.ttf", "arialbd.ttf"], 23 * S)
    draw.text((195 * S, 43 * S), "SAT DEC 26", fill=MUTED, font=f_date, anchor="mm")

    # Active arcs: Steps 84%, Battery 82%, Temp 18C (~51%)
    draw_arc_rounded(draw, 72 * S, 357 * S, 53 * S, -135, -135 + int(0.84 * 270), 9 * S, STEP_COLOR)
    draw_arc_rounded(draw, 195 * S, 357 * S, 53 * S, -135, -135 + int(0.82 * 270), 9 * S, BAT_COLOR)
    draw_arc_rounded(draw, 318 * S, 357 * S, 53 * S, -135, -135 + int(0.55 * 270), 9 * S, TEMP_COLOR)

    # Circle values
    f_val = load_font(["segoeuib.ttf", "arialbd.ttf"], 25 * S)
    f_rng = load_font(["segoeuib.ttf", "arialbd.ttf"], 15 * S)
    draw.text((72 * S, 355 * S), "8.4k", fill=WHITE, font=f_val, anchor="mm")
    draw.text((195 * S, 355 * S), "82%", fill=WHITE, font=f_val, anchor="mm")
    draw.text((318 * S, 355 * S), "18°", fill=WHITE, font=f_val, anchor="mm")
    draw.text((318 * S, 401 * S), "12°  21°", fill=MUTED, font=f_rng, anchor="mm")

    out = img.resize((390, 450), Image.Resampling.LANCZOS)

    # Paste 10:10 condensed digits
    out.alpha_composite(digits["1"], (20, 76))
    out.alpha_composite(digits["0"], (100, 76))
    out.alpha_composite(digits[":"], (180, 76))
    out.alpha_composite(digits["1"], (214, 76))
    out.alpha_composite(digits["0"], (294, 76))

    preview_path = os.path.join(SHARED_DIR, "icon.png")
    out.convert("RGB").save(preview_path, format="PNG", optimize=True)

    icon100 = out.crop((0, 30, 390, 420)).resize((100, 100), Image.Resampling.LANCZOS)
    icon100.save(os.path.join(BIP6_DIR, "icon.png"), format="PNG", optimize=True)

    kb = os.path.getsize(preview_path) / 1024
    print(f"Generated simple-digital-theta assets! Preview: {preview_path} ({kb:.1f} KB)")

digits = generate_digits()
bg = build_bg()
build_preview(bg, digits)