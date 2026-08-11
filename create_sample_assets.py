"""
Generates synthetic, high-resolution visual pathology sample images
for one-click testing of AgriResilience AI diagnostic features.
"""

import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter

def create_sample_leaf_images(output_dir="static/samples"):
    os.makedirs(output_dir, exist_ok=True)
    random.seed(42)

    samples = [
        ("potato_late_blight.png", "Potato Late Blight", (40, 140, 45), "late_blight"),
        ("tomato_early_blight.png", "Tomato Early Blight", (45, 150, 50), "early_blight"),
        ("corn_common_rust.png", "Corn Common Rust", (70, 160, 45), "rust"),
        ("rice_blast.png", "Rice Blast", (50, 155, 60), "blast"),
        ("cotton_bacterial_blight.png", "Cotton Bacterial Blight", (40, 145, 40), "bacterial_angular"),
        ("wheat_stripe_rust.png", "Wheat Stripe Rust", (80, 165, 50), "stripe_rust"),
        ("healthy_foliage.png", "Healthy Vibrant Crop", (30, 160, 40), "healthy"),
    ]

    for filename, title, bg_green, pattern in samples:
        img = Image.new("RGB", (600, 600), (242, 245, 243))
        draw = ImageDraw.Draw(img)

        # Draw realistic leaf blade shape
        leaf_color = bg_green
        leaf_outline = (leaf_color[0] - 20, leaf_color[1] - 30, leaf_color[2] - 20)
        
        # Leaf polygon points
        points = [
            (300, 50),
            (380, 120),
            (460, 220),
            (490, 340),
            (460, 450),
            (380, 520),
            (300, 550),
            (220, 520),
            (140, 450),
            (110, 340),
            (140, 220),
            (220, 120),
        ]
        
        draw.polygon(points, fill=leaf_color, outline=leaf_outline)

        # Main central vein
        draw.line([(300, 50), (300, 550)], fill=(leaf_color[0] + 25, leaf_color[1] + 35, leaf_color[2] + 15), width=7)
        # Side veins
        for y_v in range(120, 500, 45):
            draw.line([(300, y_v), (180, y_v - 30)], fill=(leaf_color[0] + 18, leaf_color[1] + 25, leaf_color[2] + 10), width=3)
            draw.line([(300, y_v), (420, y_v - 30)], fill=(leaf_color[0] + 18, leaf_color[1] + 25, leaf_color[2] + 10), width=3)

        # Pathology specific patterns
        if pattern == "late_blight":
            # Dark brown water-soaked blotches with yellow halos
            for cx, cy, rad in [(250, 240, 55), (370, 310, 65), (280, 400, 70), (200, 350, 45)]:
                draw.ellipse([cx - rad - 12, cy - rad - 12, cx + rad + 12, cy + rad + 12], fill=(200, 190, 50))
                draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(65, 45, 30))
                draw.ellipse([cx - rad + 15, cy - rad + 15, cx + rad - 15, cy + rad - 15], fill=(35, 25, 18))
        elif pattern == "early_blight":
            # Concentric target bullseyes
            for cx, cy in [(230, 260), (360, 220), (280, 380), (380, 420)]:
                draw.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], fill=(210, 195, 60))
                draw.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(85, 55, 35))
                draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(130, 85, 45))
                draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(70, 40, 25))
                draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(45, 25, 15))
        elif pattern == "rust":
            # Cinnamon-brown & orange powdery pustules
            for _ in range(80):
                rx = random.randint(180, 420)
                ry = random.randint(120, 480)
                r_size = random.randint(5, 14)
                draw.ellipse([rx - r_size - 2, ry - r_size - 2, rx + r_size + 2, ry + r_size + 2], fill=(220, 175, 45))
                draw.ellipse([rx - r_size, ry - r_size, rx + r_size, ry + r_size], fill=(185, 75, 25))
        elif pattern == "blast":
            # Diamond/spindle shaped lesions
            for cx, cy in [(240, 220), (350, 260), (280, 340), (220, 420), (360, 400)]:
                draw.polygon([(cx, cy - 35), (cx + 25, cy), (cx, cy + 35), (cx - 25, cy)], fill=(120, 60, 30))
                draw.polygon([(cx, cy - 22), (cx + 14, cy), (cx, cy + 22), (cx - 14, cy)], fill=(215, 215, 210))
        elif pattern == "bacterial_angular":
            # Vein-bounded angular brown spots
            for cx, cy in [(220, 250), (350, 280), (260, 370), (370, 390)]:
                draw.polygon([(cx, cy), (cx + 40, cy + 10), (cx + 45, cy + 50), (cx + 10, cy + 45), (cx - 15, cy + 25)], fill=(195, 180, 50))
                draw.polygon([(cx + 5, cy + 5), (cx + 35, cy + 12), (cx + 38, cy + 42), (cx + 12, cy + 38)], fill=(75, 40, 25))
        elif pattern == "stripe_rust":
            # Parallel yellow/orange stripes along leaf veins
            for x_line in range(180, 430, 25):
                draw.line([(x_line, 100), (x_line, 500)], fill=(245, 195, 30), width=6)
                for y_dot in range(120, 480, 18):
                    draw.ellipse([x_line - 4, y_dot - 4, x_line + 4, y_dot + 4], fill=(225, 120, 20))

        # Soft blur for realistic organic blending
        img = img.filter(ImageFilter.SMOOTH_MORE)
        
        # Add badge banner
        draw_badge = ImageDraw.Draw(img)
        draw_badge.rectangle([20, 20, 340, 55], fill=(20, 30, 25))
        draw_badge.text((32, 28), f"Sample: {title}", fill=(255, 255, 255))

        out_path = os.path.join(output_dir, filename)
        img.save(out_path, "PNG")
        print(f"Generated sample: {out_path}")

if __name__ == "__main__":
    create_sample_leaf_images()
