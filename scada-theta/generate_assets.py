import math
import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = r"C:\Users\theoc\Documents\projects\watchfaces\scada-theta"
BIP6_DIR = os.path.join(PROJECT_DIR, "assets", "bip6")
TURBINE_DIR = os.path.join(BIP6_DIR, "turbine")
FLOW_DIR = os.path.join(BIP6_DIR, "flow")
for d in (BIP6_DIR, TURBINE_DIR, FLOW_DIR):
    os.makedirs(d, exist_ok=True)

S = 2
W, H = 390 * S, 450 * S

def load_font(name, size):
    for p in (f"C:/Windows/Fonts/{name}", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_pylon(draw, cx, top_y, scale=1.0, col=(68, 86, 102, 165)):
    h = int(72 * S * scale)
    w_base = int(14 * S * scale)
    w_top = int(4 * S * scale)
    # Main legs
    draw.line([cx - w_top, top_y, cx - w_base, top_y + h], fill=col, width=max(1, int(1.5 * S)))
    draw.line([cx + w_top, top_y, cx + w_base, top_y + h], fill=col, width=max(1, int(1.5 * S)))
    # Crossarms
    for frac, arm_w in ((0.22, 16), (0.48, 20)):
        y = int(top_y + h * frac)
        aw = int(arm_w * S * scale)
        draw.line([cx - aw, y, cx + aw, y], fill=col, width=max(1, int(1.5 * S)))
    # Lattice X-braces
    for i in range(4):
        y0 = int(top_y + h * (i * 0.25))
        y1 = int(top_y + h * ((i + 1) * 0.25))
        x0 = int(w_top + (w_base - w_top) * (i * 0.25))
        x1 = int(w_top + (w_base - w_top) * ((i + 1) * 0.25))
        draw.line([cx - x0, y0, cx + x1, y1], fill=col, width=1 * S)
        draw.line([cx + x0, y0, cx - x1, y1], fill=col, width=1 * S)

def draw_gauge(draw, cx, cy, r, label, sublabel=None):
    # Outer metallic bezel
    draw.ellipse([cx - r - 4*S, cy - r - 4*S, cx + r + 4*S, cy + r + 4*S],
                 fill=(95, 112, 128, 255), outline=(42, 54, 66, 255), width=2*S)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                 fill=(22, 31, 41, 255), outline=(140, 158, 174, 255), width=1*S)
    # Ticks from -120 to +120 deg
    for i in range(25):
        ang = math.radians(-120 + i * 10 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        r_out = r - 4 * S
        r_in = r - (10 * S if i % 4 == 0 else 6 * S)
        col = (255, 165, 60, 255) if i >= 20 else (180, 195, 210, 220)
        draw.line([cx + ca * r_in, cy + sa * r_in, cx + ca * r_out, cy + sa * r_out],
                  fill=col, width=(2 * S if i % 4 == 0 else 1 * S))
    f_lbl = load_font("arialbd.ttf", 9 * S)
    draw.text((cx, cy - 18 * S), label, fill=(210, 222, 232, 255), font=f_lbl, anchor="mm")
    if sublabel:
        f_sub = load_font("arial.ttf", 7 * S)
        draw.text((cx, cy + 32 * S), sublabel, fill=(140, 155, 170, 230), font=f_sub, anchor="mm")

def generate_bg():
    img = Image.new("RGBA", (W, H), (13, 21, 29, 255))
    d = ImageDraw.Draw(img)

    # Outer frame
    d.rounded_rectangle([8*S, 8*S, W - 8*S, H - 8*S], radius=14*S, outline=(46, 62, 78, 255), width=2*S)

    # Subtle top-middle Theta logo
    lx, ly = 195 * S, 24 * S
    d.ellipse([lx - 7*S, ly - 9*S, lx + 7*S, ly + 9*S], outline=(215, 225, 235, 255), width=2*S)
    d.line([lx - 4*S, ly, lx + 4*S, ly], fill=(215, 225, 235, 255), width=2*S)

    # Background transmission pylons
    for px_pos, sc in ((36*S, 0.95), (84*S, 0.78), (306*S, 0.78), (354*S, 0.95)):
        draw_pylon(d, px_pos, 52*S, scale=sc)

    # Orange & Blue static SCADA bus lines
    ORANGE = (245, 158, 45, 220)
    BLUE = (72, 168, 235, 220)
    # Left orange bus
    d.line([(114*S, 128*S), (46*S, 128*S), (46*S, 232*S), (168*S, 232*S), (168*S, 294*S)], fill=ORANGE, width=2*S)
    d.line([(125*S, 232*S), (125*S, 286*S), (108*S, 286*S)], fill=ORANGE, width=2*S)
    # Right orange bus
    d.line([(276*S, 128*S), (344*S, 128*S), (344*S, 232*S), (195*S, 232*S), (195*S, 294*S)], fill=ORANGE, width=2*S)
    # Left blue bus
    d.line([(114*S, 142*S), (64*S, 142*S), (64*S, 220*S), (180*S, 220*S), (180*S, 294*S)], fill=BLUE, width=2*S)
    # Right blue bus
    d.line([(276*S, 142*S), (326*S, 142*S), (326*S, 220*S), (210*S, 220*S), (210*S, 294*S)], fill=BLUE, width=2*S)
    d.line([(262*S, 220*S), (262*S, 286*S), (282*S, 286*S)], fill=BLUE, width=2*S)

    # Main Analog Clock Dial (Center: 195, 118, R=78)
    cx, cy, r = 195 * S, 118 * S, 78 * S
    d.ellipse([cx - r - 5*S, cy - r - 5*S, cx + r + 5*S, cy + r + 5*S],
              fill=(115, 130, 145, 255), outline=(45, 58, 70, 255), width=2*S)
    d.ellipse([cx - r, cy - r, cx + r, cy + r],
              fill=(24, 34, 44, 255), outline=(165, 178, 192, 255), width=2*S)
    # Subtle pylon silhouette inside clock
    draw_pylon(d, cx - 20*S, cy - 34*S, scale=0.62, col=(72, 92, 112, 130))
    draw_pylon(d, cx + 20*S, cy - 34*S, scale=0.62, col=(72, 92, 112, 130))

    # Hour & minute markers
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        if i % 5 == 0:
            r_in, r_out = r - 15*S, r - 4*S
            w = 4*S if i == 0 else 3*S
            d.line([cx + ca*r_in, cy + sa*r_in, cx + ca*r_out, cy + sa*r_out], fill=(220, 228, 236, 255), width=w)
        else:
            r_in, r_out = r - 8*S, r - 4*S
            d.line([cx + ca*r_in, cy + sa*r_in, cx + ca*r_out, cy + sa*r_out], fill=(130, 146, 162, 200), width=1*S)

    # Digital time window box inside clock
    d.rounded_rectangle([cx - 44*S, cy + 28*S, cx + 44*S, cy + 52*S], radius=4*S,
                        fill=(14, 20, 26, 255), outline=(72, 88, 104, 255), width=1*S)

    # Left & Right Gauges
    draw_gauge(d, 68*S, 305*S, 48*S, "BATTERY")
    draw_gauge(d, 322*S, 305*S, 48*S, "STEPS", "/ 10k target")

    # Bottom-left & Bottom-right status boxes
    d.rounded_rectangle([14*S, 412*S, 134*S, 442*S], radius=6*S, fill=(18, 27, 36, 255), outline=(58, 76, 94, 255), width=1*S)
    d.rounded_rectangle([256*S, 412*S, 376*S, 442*S], radius=6*S, fill=(18, 27, 36, 255), outline=(58, 76, 94, 255), width=1*S)

    out = img.resize((390, 450), Image.Resampling.LANCZOS)
    out.save(os.path.join(BIP6_DIR, "bg.png"), optimize=True)
    return out

def generate_turbine_frames():
    # 12 seamless frames (120x120) with rotating blades + counter-rotating meshing gear
    size = 120 * S
    cx, cy = size // 2, size // 2
    first_frame = None
    for f in range(12):
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)

        # Outer stator ring
        r_out = 56 * S
        d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out],
                  fill=(82, 96, 110, 255), outline=(36, 46, 56, 255), width=2*S)
        d.ellipse([cx - 48*S, cy - 48*S, cx + 48*S, cy + 48*S],
                  fill=(20, 28, 36, 255), outline=(145, 160, 175, 255), width=1*S)

        # Copper electromagnetic coils around ring
        for c in range(12):
            ang = math.radians(c * 30)
            px = cx + math.cos(ang) * 36 * S
            py = cy + math.sin(ang) * 36 * S
            d.ellipse([px - 7*S, py - 7*S, px + 7*S, py + 7*S],
                      fill=(178, 96, 42, 255), outline=(235, 152, 78, 255), width=1*S)

        # Rotating turbine blades (12 blades, 30 deg symmetry -> 2.5 deg/frame)
        base_ang = f * (30.0 / 12.0)
        d.ellipse([cx - 26*S, cy - 26*S, cx + 26*S, cy + 26*S], fill=(32, 42, 52, 255))
        for b in range(12):
            a0 = math.radians(base_ang + b * 30)
            a1 = math.radians(base_ang + b * 30 + 16)
            p1 = (cx + math.cos(a0) * 9 * S, cy + math.sin(a0) * 9 * S)
            p2 = (cx + math.cos(a1) * 25 * S, cy + math.sin(a1) * 25 * S)
            p3 = (cx + math.cos(a0) * 25 * S, cy + math.sin(a0) * 25 * S)
            d.polygon([p1, p2, p3], fill=(155, 170, 185, 255), outline=(65, 78, 90, 255))

        # Center hub
        d.ellipse([cx - 10*S, cy - 10*S, cx + 10*S, cy + 10*S],
                  fill=(185, 198, 210, 255), outline=(60, 72, 84, 255), width=2*S)

        # Counter-rotating small gear at 4:30 position
        gx, gy = cx + 32 * S, cy + 24 * S
        gear_ang = -f * (360.0 / 12.0) / 3.0
        for t in range(8):
            ta = math.radians(gear_ang + t * 45)
            tx, ty = gx + math.cos(ta) * 11 * S, gy + math.sin(ta) * 11 * S
            d.ellipse([tx - 2.5*S, ty - 2.5*S, tx + 2.5*S, ty + 2.5*S], fill=(165, 178, 190, 255))
        d.ellipse([gx - 9*S, gy - 9*S, gx + 9*S, gy + 9*S],
                  fill=(130, 144, 158, 255), outline=(45, 56, 68, 255), width=1*S)
        d.ellipse([gx - 4*S, gy - 4*S, gx + 4*S, gy + 4*S], fill=(28, 38, 48, 255))

        out = img.resize((120, 120), Image.Resampling.LANCZOS)
        out.save(os.path.join(TURBINE_DIR, f"turbine_{f}.png"), optimize=True)
        if f == 0:
            first_frame = out
    return first_frame

def generate_flow_frames():
    # 6 frames (342x170) positioned at (24, 120) animating orange & blue energy pulses
    fw, fh = 342 * S, 170 * S
    first_frame = None
    for f in range(6):
        img = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        shift = f * 8 * S

        # Orange horizontal pulses along y=232 (local y=112)
        for x_base in range(40*S, 140*S, 28*S):
            x = x_base + (shift % (28*S))
            d.polygon([(x, 108*S), (x + 7*S, 112*S), (x, 116*S)], fill=(255, 195, 75, 255))
        for x_base in range(300*S, 200*S, -28*S):
            x = x_base - (shift % (28*S))
            d.polygon([(x, 108*S), (x - 7*S, 112*S), (x, 116*S)], fill=(255, 195, 75, 255))

        # Center vertical orange surge into turbine (x=195 -> local x=171)
        for y_base in range(114*S, 162*S, 16*S):
            y = y_base + (shift % (16*S))
            if y < 164*S:
                d.polygon([(167*S, y), (171*S, y + 6*S), (175*S, y)], fill=(255, 205, 90, 255))

        # Blue vertical pulses on left/right drops (local x=40 and x=302)
        for y_base in range(28*S, 92*S, 22*S):
            y = y_base + (shift % (22*S))
            d.polygon([(36*S, y), (40*S, y + 6*S), (44*S, y)], fill=(110, 210, 255, 255))
            d.polygon([(298*S, y), (302*S, y + 6*S), (306*S, y)], fill=(110, 210, 255, 255))

        out = img.resize((342, 170), Image.Resampling.LANCZOS)
        out.save(os.path.join(FLOW_DIR, f"flow_{f}.png"), optimize=True)
        if f == 0:
            first_frame = out
    return first_frame

def generate_hands():
    # Hour hand: 16x60, pivot (8, 48)
    img = Image.new("RGBA", (16*S, 60*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(8*S, 4*S), (12*S, 12*S), (12*S, 56*S), (4*S, 56*S), (4*S, 12*S)],
              fill=(220, 226, 232, 255), outline=(60, 70, 80, 255))
    d.rectangle([6*S, 14*S, 10*S, 40*S], fill=(255, 168, 55, 255))
    h_out = img.resize((16, 60), Image.Resampling.LANCZOS)
    h_out.save(os.path.join(BIP6_DIR, "hand_hour.png"))

    # Minute hand: 12x78, pivot (6, 66)
    img = Image.new("RGBA", (12*S, 78*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(6*S, 2*S), (9*S, 10*S), (9*S, 74*S), (3*S, 74*S), (3*S, 10*S)],
              fill=(232, 238, 244, 255), outline=(60, 70, 80, 255))
    m_out = img.resize((12, 78), Image.Resampling.LANCZOS)
    m_out.save(os.path.join(BIP6_DIR, "hand_minute.png"))

    # Second hand: 10x92, pivot (5, 74)
    img = Image.new("RGBA", (10*S, 92*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([4*S, 4*S, 6*S, 88*S], fill=(235, 48, 48, 255))
    d.ellipse([1*S, 70*S, 9*S, 78*S], fill=(235, 48, 48, 255))
    s_out = img.resize((10, 92), Image.Resampling.LANCZOS)
    s_out.save(os.path.join(BIP6_DIR, "hand_second.png"))

    # Sub-gauge needle: 8x42, pivot (4, 36)
    img = Image.new("RGBA", (8*S, 42*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(4*S, 2*S), (6*S, 36*S), (2*S, 36*S)], fill=(255, 165, 50, 255))
    d.ellipse([1*S, 33*S, 7*S, 39*S], fill=(210, 220, 230, 255))
    sub_out = img.resize((8, 42), Image.Resampling.LANCZOS)
    sub_out.save(os.path.join(BIP6_DIR, "sub_hand.png"))
    return h_out, m_out, s_out, sub_out

def paste_hand(base, hand, px, py, tx, ty, angle_cw):
    sz = 220
    c = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    c.paste(hand, (sz // 2 - px, sz // 2 - py), hand)
    rot = c.rotate(-angle_cw, resample=Image.Resampling.BICUBIC)
    base.paste(rot, (tx - sz // 2, ty - sz // 2), rot)

def generate_icon_390x450(bg, turbine0, flow0, hands):
    img = bg.copy()
    img.alpha_composite(flow0, (24, 120))
    img.alpha_composite(turbine0, (135, 294))
    d = ImageDraw.Draw(img)
    f18 = load_font("arialbd.ttf", 18)
    f16 = load_font("arialbd.ttf", 16)
    d.text((195, 159), "10:10:36", fill=(255, 159, 28, 255), font=f18, anchor="mm")
    d.text((68, 338), "82%", fill=(255, 179, 71, 255), font=f18, anchor="mm")
    d.text((322, 333), "8,420", fill=(255, 179, 71, 255), font=f16, anchor="mm")
    d.text((74, 427), "TEMP 24°C", fill=(255, 179, 71, 255), font=f16, anchor="mm")
    d.text((316, 427), "FRI DEC 25", fill=(216, 226, 236, 255), font=f16, anchor="mm")

    h_out, m_out, s_out, sub_out = hands
    paste_hand(img, sub_out, 4, 36, 68, 305, 76)
    paste_hand(img, sub_out, 4, 36, 322, 305, 82)
    paste_hand(img, h_out, 8, 48, 195, 118, 305)
    paste_hand(img, m_out, 6, 66, 195, 118, 58)
    paste_hand(img, s_out, 5, 74, 195, 118, 218)

    # Save 390x450 icon.png to both assets/ and assets/bip6/
    rgb = img.convert("RGB")
    for path in (
        os.path.join(PROJECT_DIR, "assets", "icon.png"),
        os.path.join(BIP6_DIR, "icon.png"),
    ):
        rgb.save(path, format="PNG", optimize=True)
    kb = os.path.getsize(os.path.join(PROJECT_DIR, "assets", "icon.png")) / 1024
    print(f"Generated SCADA-theta assets + 390x450 icon.png ({kb:.1f} KB)")

bg = generate_bg()
t0 = generate_turbine_frames()
f0 = generate_flow_frames()
hands = generate_hands()
generate_icon_390x450(bg, t0, f0, hands)
