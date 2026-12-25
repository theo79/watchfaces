import os
from PIL import Image, ImageDraw, ImageFont

PROJECT_DIR = r"C:\Users\theoc\bip6-faces\aegean-theta"
ASSET_DIR = os.path.join(PROJECT_DIR, "assets", "390x450-amazfit-bip-6")
OUT_PATH = os.path.join(PROJECT_DIR, "preview_390x450.png")

def load_font(name, size):
    for p in (f"C:/Windows/Fonts/{name}", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def paste_rotated_hand(base, hand_path, pivot_x, pivot_y, target_x, target_y, angle_cw):
    hand = Image.open(hand_path).convert("RGBA")
    size = 460
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(hand, (size // 2 - pivot_x, size // 2 - pivot_y), hand)
    rotated = canvas.rotate(-angle_cw, resample=Image.Resampling.BICUBIC)
    base.paste(rotated, (target_x - size // 2, target_y - size // 2), rotated)

# 1. Base dial (390x450)
img = Image.open(os.path.join(ASSET_DIR, "bg.png")).convert("RGBA")
draw = ImageDraw.Draw(img)

# 2. Sample dynamic text matching watchface/index.js
f_val = load_font("arialbd.ttf", 21)
f_bat = load_font("arialbd.ttf", 19)
f_week = load_font("arialbd.ttf", 15)
f_day = load_font("arialbd.ttf", 23)

draw.text((92, 198), "24°C", fill=(17, 17, 17, 255), font=f_val, anchor="mm")
draw.text((92, 251), "82%", fill=(17, 17, 17, 255), font=f_bat, anchor="mm")
draw.text((298, 198), "8,420", fill=(17, 17, 17, 255), font=f_val, anchor="mm")
draw.text((195, 359), "SUN", fill=(211, 47, 47, 255), font=f_week, anchor="mm")
draw.text((195, 384), "25", fill=(17, 17, 17, 255), font=f_day, anchor="mm")

# 3. Sub-dial hands (angled to avoid overlapping text)
sub_hand = os.path.join(ASSET_DIR, "sub_hand.png")
paste_rotated_hand(img, sub_hand, 6, 50, 92, 225, 245)   # Left sub-dial
paste_rotated_hand(img, sub_hand, 6, 50, 298, 225, 135)  # Right sub-dial

# 4. Main analog hands (10:10:36)
paste_rotated_hand(img, os.path.join(ASSET_DIR, "hand_hour.png"), 12, 115, 195, 225, 305)
paste_rotated_hand(img, os.path.join(ASSET_DIR, "hand_minute.png"), 10, 160, 195, 225, 58)
paste_rotated_hand(img, os.path.join(ASSET_DIR, "hand_second.png"), 8, 175, 195, 225, 218)

# 5. Save optimized RGB PNG (390x450, well under 1MB)
img.convert("RGB").save(OUT_PATH, format="PNG", optimize=True)
kb = os.path.getsize(OUT_PATH) / 1024
print(f"Saved: {OUT_PATH} | Size: {img.size[0]}x{img.size[1]} | {kb:.1f} KB")
