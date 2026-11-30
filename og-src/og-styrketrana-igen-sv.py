"""Render the Swedish guide's 1200×630 share image with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ASSETS = Path(__file__).resolve().parents[1] / "assets"
PALETTE = {
    "background": "#FBF8F1",
    "ink": "#2A322A",
    "brand": "#4A5A3D",
    "secondary": "#5A6155",
    "border": "#E5DFD0",
    "surface": "#FFFDF7",
}


def font(family, size, weight):
    face = ImageFont.truetype(str(ASSETS / "fonts" / family), size)
    face.set_variation_by_axes([weight])
    return face


def main():
    serif = "fraunces-latin-wght-normal.woff2"
    sans = "inter-latin-wght-normal.woff2"
    image = Image.new("RGB", (1200, 630), PALETTE["background"])
    draw = ImageDraw.Draw(image)

    draw.rectangle((0, 0, 1200, 12), fill=PALETTE["brand"])
    draw.text((76, 80), "Tavana", font=font(serif, 42, 500), fill=PALETTE["brand"])
    draw.multiline_text(
        (76, 190), "Börja styrketräna\nigen",
        font=font(serif, 76, 450), fill=PALETTE["ink"], spacing=2,
    )
    draw.text((78, 403), "Två gympass för första veckan.", font=font(sans, 28, 450), fill=PALETTE["secondary"])
    draw.text((78, 539), "tavana.app", font=font(sans, 21, 600), fill=PALETTE["brand"])

    draw.rounded_rectangle((738, 147, 1124, 481), radius=25, fill=PALETTE["surface"], outline=PALETTE["border"], width=2)
    draw.text((772, 174), "Har du en kvart?", font=font(serif, 36, 500), fill=PALETTE["brand"])
    draw.text((773, 227), "Ett arbetsset per övning", font=font(sans, 22, 400), fill=PALETTE["secondary"])
    for idx, exercise in enumerate(("Benpress", "Bröstpress i maskin", "Sittande kabelrodd"), start=1):
        y = 273 + 57 * (idx - 1)
        draw.line((773, y, 1089, y), fill=PALETTE["border"], width=1)
        draw.text((774, y + 15), f"{idx}.  {exercise}", font=font(sans, 23, 550), fill=PALETTE["ink"])

    image.save(ASSETS / "og-styrketrana-igen-sv.png", optimize=True)


if __name__ == "__main__":
    main()
