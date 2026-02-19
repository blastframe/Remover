#!/usr/bin/env python3
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main():
    project_root = Path(__file__).resolve().parent.parent
    output_path = project_root / "assets" / "logo-1024.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    image = Image.new("RGBA", (1024, 1024), "#0F172A")
    draw = ImageDraw.Draw(image)

    for i in range(1024):
        alpha = int(90 * (i / 1024))
        draw.line((0, i, 1024, i), fill=(30, 64, 175, alpha))

    margin = 120
    draw.rounded_rectangle(
        (margin, margin, 1024 - margin, 1024 - margin),
        radius=160,
        outline="#38BDF8",
        width=24,
        fill="#111827",
    )

    try:
        font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 420)
    except OSError:
        font = ImageFont.load_default()

    text = "R"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((1024 - tw) / 2, (1024 - th) / 2 - 30), text, fill="#E5E7EB", font=font)

    image.save(output_path)
    print(f"Created {output_path}")


if __name__ == "__main__":
    main()
