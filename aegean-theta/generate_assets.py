import math
import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r"C:\Users\theoc\bip6-faces\aegean-theta\assets\390x450-amazfit-bip-6"
os.makedirs(OUT_DIR, exist_ok=True)

S = 2  # 2x supersampling for crisp anti-aliasing
W, H = 390 * S, 450 * S
CX, CY = 195 * S, 225 * S

def load_font(name, size):
    paths = [
        f"C:/Windows/Fonts/{name}",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_sunburst_bg(img):
    px = img.load()
    for y in range(H):
        dy = y - CY
        for x in range(W):
            dx = x - CX
            dist = math.hypot(dx, dy) / (260 * S)
            ang = math.atan2(dy, dx)
            # Subtle brushed sunburst sheen
            sheen = 0.5 + 0.5 * math.cos(2 * ang - 0.7)
            ray = 0.5 + 0.5 * math.sin(60 * ang) * 0.08
            vignette = max(0.0, 1.0 - dist * 0.55)
            b_val = (0.35 + 0.45 * vignette + 0.18 * sheen) * (0.95 + 0.05 * ray)
            r = int(max(0, min(255, 14 + 36 * b_val)))
            g = int(max(0, min(255, 48 + 78 * b_val)))
            b = int(max(0, min(255, 92 + 105 * b_val)))
            px[x, y] = (r, g, b, 255)

def draw_rounded_subdial(draw, cx, cy, size, ticks=24):
    half = size // 2
    r = 22 * S
    # Outer metallic bevel
    draw.rounded_rectangle(
        [cx - half - 3*S, cy - half - 3*S, cx + half + 3*S, cy + half + 3*S],
        radius=r + 2*S, fill=(140, 155, 170, 255), outline=(40, 55, 75, 255), width=2*S
    )
    # Inner silver-white plate
    draw.rounded_rectangle(
        [cx - half, cy - half, cx + half, cy + half],
        radius=r, fill=(232, 234, 236, 255)
    )
    # Sub-dial perimeter ticks
    for i in range(ticks):
        ang = math.radians(i * (360 / ticks) - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        # Project ray to rounded-square inner edge
        max_c = max(abs(ca), abs(sa))
        r_outer = (half - 4*S) / max_c
        r_outer = min(r_outer, half * 1.18)
        r_inner = r_outer - (7*S if i % 3 == 0 else 4*S)
        w = 2*S if i % 3 == 0 else 1*S
        col = (35, 35, 35, 255) if i % 3 == 0 else (110, 110, 110, 255)
        draw.line(
            [cx + ca * r_inner, cy + sa * r_inner, cx + ca * r_outer, cy + sa * r_outer],
            fill=col, width=w
        )

def generate_bg():
    img = Image.new("RGBA", (W, H), (12, 36, 70, 255))
    draw_sunburst_bg(img)
    draw = ImageDraw.Draw(img)

    # Outer minute track (radius 176)
    R_TRACK = 176 * S
    for i in range(120):
        ang = math.radians(i * 3 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        if i % 10 == 0:
            # Red 5-minute accent bar
            draw.line(
                [CX + ca*(R_TRACK - 16*S), CY + sa*(R_TRACK - 16*S),
                 CX + ca*(R_TRACK - 4*S), CY + sa*(R_TRACK - 4*S)],
                fill=(215, 45, 45, 255), width=3*S
            )
            # Lume dot with red ring
            dx, dy = CX + ca*(R_TRACK + 2*S), CY + sa*(R_TRACK + 2*S)
            draw.ellipse([dx-5*S, dy-5*S, dx+5*S, dy+5*S], fill=(215, 45, 45, 255))
            draw.ellipse([dx-3*S, dy-3*S, dx+3*S, dy+3*S], fill=(242, 240, 225, 255))
        elif i % 2 == 0:
            draw.line(
                [CX + ca*(R_TRACK - 9*S), CY + sa*(R_TRACK - 9*S),
                 CX + ca*(R_TRACK + 1*S), CY + sa*(R_TRACK + 1*S)],
                fill=(220, 226, 232, 230), width=2*S
            )
        else:
            draw.line(
                [CX + ca*(R_TRACK - 5*S), CY + sa*(R_TRACK - 5*S),
                 CX + ca*(R_TRACK + 1*S), CY + sa*(R_TRACK + 1*S)],
                fill=(185, 198, 212, 180), width=1*S
            )

    # Metallic hour batons around perimeter
    for h in range(12):
        ang = math.radians(h * 30 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        px_v, py_v = -sa, ca
        if h == 0:
            # Double baton at 12 o'clock
            for offset in (-7*S, 7*S):
                x0 = CX + offset - 3*S
                draw.rectangle([x0, 56*S, x0 + 6*S, 92*S], fill=(215, 222, 228, 255), outline=(80, 92, 105, 255), width=1*S)
            # Top square cap
            draw.rectangle([CX - 6*S, 12*S, CX + 6*S, 28*S], fill=(225, 230, 235, 255), outline=(90, 100, 110, 255), width=1*S)
        else:
            r1, r2 = 186 * S, 216 * S
            bw = 5 * S
            poly = [
                (CX + ca*r1 - px_v*bw, CY + sa*r1 - py_v*bw),
                (CX + ca*r1 + px_v*bw, CY + sa*r1 + py_v*bw),
                (CX + ca*r2 + px_v*bw, CY + sa*r2 + py_v*bw),
                (CX + ca*r2 - px_v*bw, CY + sa*r2 - py_v*bw),
            ]
            draw.polygon(poly, fill=(215, 222, 228, 255), outline=(75, 88, 100, 255))

    # Theta Logo + CHRONOGRAPH
    logo_y = 122 * S
    draw.ellipse([CX - 13*S, logo_y - 16*S, CX + 13*S, logo_y + 16*S], outline=(230, 235, 240, 255), width=3*S)
    draw.line([CX - 8*S, logo_y, CX + 8*S, logo_y], fill=(230, 235, 240, 255), width=3*S)

    f_chrono = load_font("arial.ttf", 12 * S)
    draw.text((CX, 150 * S), "CHRONOGRAPH", fill=(210, 220, 232, 235), font=f_chrono, anchor="mm")

    # Left & Right Sub-dials
    draw_rounded_subdial(draw, 92 * S, 225 * S, 112 * S, ticks=16)
    draw_rounded_subdial(draw, 298 * S, 225 * S, 112 * S, ticks=36)

    # Bottom "STEPS" label inside right sub-dial
    f_steps = load_font("arialbd.ttf", 11 * S)
    draw.text((298 * S, 260 * S), "STEPS", fill=(45, 45, 45, 255), font=f_steps, anchor="mm")

    # Bottom Date Window (Center: 195, 372)
    dx, dy = 195 * S, 372 * S
    draw.rectangle([dx - 27*S, dy - 30*S, dx + 27*S, dy + 30*S], fill=(185, 195, 205, 255), outline=(50, 65, 85, 255), width=2*S)
    draw.rectangle([dx - 23*S, dy - 26*S, dx + 23*S, dy + 26*S], fill=(242, 244, 246, 255), outline=(35, 55, 85, 255), width=2*S)

    # Bottom dial text
    f_bot = load_font("arial.ttf", 10 * S)
    draw.text((CX, 434 * S), "AUTOMATIC / SWISS INSPIRED", fill=(205, 218, 232, 220), font=f_bot, anchor="mm")

    out = img.resize((390, 450), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "bg.png"))
    return out

def generate_hour_hand():
    # 24x140, pivot at (12, 115)
    w, h = 24 * S, 140 * S
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, py = 12 * S, 115 * S
    # Metallic outer body
    body = [(cx, 6*S), (cx + 7*S, 20*S), (cx + 7*S, 134*S), (cx - 7*S, 134*S), (cx - 7*S, 20*S)]
    d.polygon(body, fill=(205, 212, 218, 255), outline=(70, 78, 86, 255))
    # Lume infill
    d.rectangle([cx - 3*S, 22*S, cx + 3*S, 95*S], fill=(242, 245, 225, 255))
    out = img.resize((24, 140), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "hand_hour.png"))
    return out

def generate_minute_hand():
    # 20x185, pivot at (10, 160)
    w, h = 20 * S, 185 * S
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = 10 * S
    body = [(cx, 4*S), (cx + 5*S, 18*S), (cx + 5*S, 180*S), (cx - 5*S, 180*S), (cx - 5*S, 18*S)]
    d.polygon(body, fill=(215, 222, 228, 255), outline=(70, 78, 86, 255))
    d.rectangle([cx - 2*S, 20*S, cx + 2*S, 138*S], fill=(242, 245, 225, 255))
    out = img.resize((20, 185), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "hand_minute.png"))
    return out

def generate_second_hand():
    # 16x220, pivot at (8, 175)
    w, h = 16 * S, 220 * S
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, py = 8 * S, 175 * S
    # Red needle
    d.polygon([(cx - 1.5*S, 6*S), (cx + 1.5*S, 6*S), (cx + 2.5*S, 216*S), (cx - 2.5*S, 216*S)], fill=(225, 38, 38, 255))
    # Center cap
    d.ellipse([cx - 7*S, py - 7*S, cx + 7*S, py + 7*S], fill=(225, 38, 38, 255), outline=(140, 20, 20, 255), width=1*S)
    d.ellipse([cx - 3*S, py - 3*S, cx + 3*S, py + 3*S], fill=(190, 196, 202, 255))
    out = img.resize((16, 220), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "hand_second.png"))
    return out

def generate_sub_hand():
    # 12x56, pivot at (6, 50)
    w, h = 12 * S, 56 * S
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, py = 6 * S, 50 * S
    d.polygon([(cx, 4*S), (cx + 2.5*S, py), (cx - 2.5*S, py)], fill=(35, 38, 42, 255))
    d.ellipse([cx - 5*S, py - 5*S, cx + 5*S, py + 5*S], fill=(40, 44, 48, 255))
    d.ellipse([cx - 2*S, py - 2*S, cx + 2*S, py + 2*S], fill=(160, 165, 170, 255))
    out = img.resize((12, 56), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "sub_hand.png"))
    return out

def generate_icon(bg):
    # Square crop centered on dial, resized to 100x100
    crop = bg.crop((0, 30, 390, 420)).resize((100, 100), Image.Resampling.LANCZOS)
    crop.save(os.path.join(OUT_DIR, "icon.png"))

bg = generate_bg()
generate_hour_hand()
generate_minute_hand()
generate_second_hand()
generate_sub_hand()
generate_icon(bg)
print("All 6 assets generated successfully in:", OUT_DIR)
