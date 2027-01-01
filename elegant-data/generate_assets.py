import math
import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = "/home/tanasto/Documents/projects/watchfaces/elegant-data"
BIP6_DIR = os.path.join(PROJECT_DIR, "assets", "bip6")
WEATHER_DIR = os.path.join(BIP6_DIR, "weather")
os.makedirs(WEATHER_DIR, exist_ok=True)

S = 2
W, H = 390 * S, 450 * S

def load_font(size, bold=True):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_recessed_subdial(d, cx, cy, r):
    d.ellipse([cx - r - 2*S, cy - r - 2*S, cx + r + 2*S, cy + r + 2*S],
              fill=(34, 36, 40, 255), outline=(58, 61, 66, 255), width=1*S)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(10, 11, 13, 255))
    for rr in range(r - 4*S, 6*S, -5*S):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(22, 23, 26, 255), width=1*S)

def generate_bg():
    # Full-bleed dark charcoal dial (no black bezels, no outer circle)
    img = Image.new("RGBA", (W, H), (14, 15, 18, 255))
    d = ImageDraw.Draw(img)

    cx, cy = 195 * S, 225 * S

    # Subtle inner recessed oval center
    d.ellipse([cx - 134*S, cy - 160*S, cx + 134*S, cy + 160*S], fill=(18, 19, 22, 255))

    # Fine dark grey elliptical minute tick track filling 390x450
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        rx_out, ry_out = 128 * S, 154 * S
        rx_in = (112 if i % 5 == 0 else 118) * S
        ry_in = (136 if i % 5 == 0 else 142) * S
        col = (72, 75, 82, 255) if i % 5 == 0 else (46, 48, 54, 255)
        d.line([cx + ca * rx_in, cy + sa * ry_in, cx + ca * rx_out, cy + sa * ry_out],
               fill=col, width=(2*S if i % 5 == 0 else 1*S))

    # Recessed concentric subdials (pushed out to use full 450px height)
    draw_recessed_subdial(d, 195 * S, 86 * S, 54 * S)
    draw_recessed_subdial(d, 195 * S, 366 * S, 44 * S)

    # Brushed metallic silver Arabic numerals hugging the full 390x450 perimeter
    f_num = load_font(42 * S, bold=True)
    rx_num, ry_num = 162 * S, 192 * S
    for h in (1, 2, 4, 5, 7, 8, 10, 11):
        ang = math.radians(h * 30 - 90)
        nx = cx + math.cos(ang) * rx_num
        ny = cy + math.sin(ang) * ry_num
        d.text((nx + 1*S, ny + 1*S), str(h), fill=(36, 38, 42, 255), font=f_num, anchor="mm")
        d.text((nx, ny), str(h), fill=(204, 208, 216, 255), font=f_num, anchor="mm")

    # Right 3 o'clock "STEPS" label
    f_lbl = load_font(12 * S, bold=True)
    d.text((341 * S, 207 * S), "STEPS", fill=(145, 148, 156, 255), font=f_lbl, anchor="mm")

    out = img.resize((390, 450), Image.Resampling.LANCZOS)
    out.save(os.path.join(BIP6_DIR, "bg.png"), optimize=True)
    return out

def generate_hands():
    img = Image.new("RGBA", (20*S, 114*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(10*S, 4*S), (16*S, 92*S), (10*S, 108*S)], fill=(175, 180, 190, 255))
    d.polygon([(10*S, 4*S), (4*S, 92*S), (10*S, 108*S)], fill=(235, 238, 244, 255))
    h_out = img.resize((20, 114), Image.Resampling.LANCZOS)
    h_out.save(os.path.join(BIP6_DIR, "hand_hour.png"))

    img = Image.new("RGBA", (16*S, 166*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(8*S, 2*S), (13*S, 142*S), (8*S, 160*S)], fill=(214, 96, 36, 255))
    d.polygon([(8*S, 2*S), (3*S, 142*S), (8*S, 160*S)], fill=(252, 146, 78, 255))
    m_out = img.resize((16, 166), Image.Resampling.LANCZOS)
    m_out.save(os.path.join(BIP6_DIR, "hand_minute.png"))

    img = Image.new("RGBA", (12*S, 186*S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([5*S, 4*S, 7*S, 180*S], fill=(215, 220, 228, 255))
    d.ellipse([1*S, 143*S, 11*S, 153*S], fill=(225, 228, 234, 255), outline=(70, 74, 80, 255), width=1*S)
    d.ellipse([4*S, 146*S, 8*S, 150*S], fill=(30, 32, 36, 255))
    s_out = img.resize((12, 186), Image.Resampling.LANCZOS)
    s_out.save(os.path.join(BIP6_DIR, "hand_second.png"))
    return h_out, m_out, s_out

def draw_dot_grid(pixels, w=44, h=34):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for (gx, gy) in pixels:
        x0, y0 = 4 + gx * 3, 3 + gy * 3
        d.rectangle([x0, y0, x0 + 1, y0 + 1], fill=(242, 244, 248, 255))
    return img

def generate_weather_icons():
    sun = [(6,1),(6,2),(6,8),(6,9),(2,5),(3,5),(9,5),(10,5),(3,2),(9,2),(3,8),(9,8),
           (5,4),(6,4),(7,4),(5,5),(6,5),(7,5),(5,6),(6,6),(7,6)]
    cloud = [(4,4),(5,4),(6,4),(3,5),(7,5),(2,6),(8,6),(9,6),(1,7),(10,7),
             (1,8),(2,8),(3,8),(4,8),(5,8),(6,8),(7,8),(8,8),(9,8),(10,8)]
    partly = [(8,1),(10,2),(11,4),(7,2),(8,2),(9,2),(9,3),(10,3)] + cloud
    rain = cloud + [(3,10),(6,10),(9,10)]
    snow = cloud + [(2,10),(5,10),(8,10),(4,9),(7,9)]
    storm = cloud + [(6,9),(5,10),(6,10)]

    out_imgs = []
    for idx, pts in enumerate([sun, partly, cloud, rain, snow, storm]):
        im = draw_dot_grid(pts)
        im.save(os.path.join(WEATHER_DIR, f"{idx}.png"), optimize=True)
        out_imgs.append(im)
    return out_imgs

def paste_hand(base, hand, px, py, tx, ty, angle_cw):
    sz = 380
    c = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    c.paste(hand, (sz // 2 - px, sz // 2 - py), hand)
    rot = c.rotate(-angle_cw, resample=Image.Resampling.BICUBIC)
    base.paste(rot, (tx - sz // 2, ty - sz // 2), rot)

def generate_icon(bg, hands, weather_imgs):
    img = bg.copy()
    d = ImageDraw.Draw(img)

    f_day = load_font(34, bold=True)
    f_wk = load_font(22, bold=True)
    f_val = load_font(22, bold=True)
    d.text((195, 65), "1", fill=(245, 246, 248, 255), font=f_day, anchor="mm")
    d.text((195, 102), "FRI", fill=(245, 246, 248, 255), font=f_wk, anchor="mm")

    for i in range(5):
        col = (232, 234, 239, 255) if i < 4 else (58, 61, 66, 255)
        d.rectangle([16 + i*12, 204, 16 + i*12 + 9, 216], fill=col)
    d.text((46, 235), "85", fill=(245, 246, 248, 255), font=f_val, anchor="mm")
    d.text((341, 234), "4210", fill=(245, 246, 248, 255), font=f_val, anchor="mm")

    img.alpha_composite(weather_imgs[1], (173, 329))
    d.text((195, 381), "22°", fill=(245, 246, 248, 255), font=f_val, anchor="mm")

    h_out, m_out, s_out = hands
    paste_hand(img, h_out, 10, 96, 195, 225, 305)
    paste_hand(img, m_out, 8, 146, 195, 225, 122)
    paste_hand(img, s_out, 6, 148, 195, 225, 25)

    rgb = img.convert("RGB")
    for p in (os.path.join(PROJECT_DIR, "assets", "icon.png"), os.path.join(BIP6_DIR, "icon.png")):
        rgb.save(p, format="PNG", optimize=True)
    print("Regenerated full-bleed 390x450 assets + icon.png")

bg = generate_bg()
hands = generate_hands()
w_imgs = generate_weather_icons()
generate_icon(bg, hands, w_imgs)
