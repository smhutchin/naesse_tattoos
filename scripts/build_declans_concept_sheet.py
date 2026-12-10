from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-30\referenced-chatgpt-conversation-this-is-an")
CONCEPTS = ROOT / "outputs" / "Declans_Collarbone_Concepts"
OUT = CONCEPTS / "Declans_Collarbone_Script_Review.png"

ITEMS = [
    ("A", "COPPERPLATE FLOW", "A-Copperplate.png", "Traditional, fine and softly arched"),
    ("B", "ROMANTIC HANDWRITTEN", "B-Romantic-Handwritten.png", "Airy, personal and gently rising"),
    ("C", "MINIMAL SPENCERIAN", "C-Spencerian.png", "Cleanest and most reduction-friendly"),
    ("D", "MODERN SIGNATURE", "D-Modern-Flow.png", "Soft contemporary sweep with restrained entry stroke"),
]


def load_font(name: str, size: int):
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / name), size)


TITLE = load_font("georgia.ttf", 54)
SUB = load_font("georgia.ttf", 23)
LABEL = load_font("georgiab.ttf", 25)
BODY = load_font("georgia.ttf", 19)
ITALIC = load_font("georgiai.ttf", 18)


def center(draw, center_x, y, text, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    draw.text((center_x - (box[2] - box[0]) / 2, y), text, font=font, fill=fill)


def ink_crop(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    bbox = im.getchannel("A").getbbox()
    if bbox is None:
        raise RuntimeError(f"No visible design in {path}")
    return im.crop(bbox)


def main():
    width, height = 1600, 1420
    bg = "#f4efe7"
    sheet = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(sheet)

    center(draw, width // 2, 36, "DECLAN’S", TITLE, "#211e1b")
    center(draw, width // 2, 112, "DELICATE COLLARBONE SCRIPT CONCEPTS", SUB, "#655d55")
    draw.line((190, 168, 1410, 168), fill="#cfc4b8", width=2)
    center(draw, width // 2, 186, "Small, flowing and intentionally simple — the name remains the focus", ITALIC, "#746b63")

    row_top = 245
    row_h = 270
    for index, (letter, title, filename, description) in enumerate(ITEMS):
        y = row_top + index * row_h
        draw.rounded_rectangle((110, y, 1490, y + 230), radius=12, fill="#fbf8f3", outline="#d1c7bc", width=2)
        draw.ellipse((145, y + 79, 215, y + 149), fill="#2b2723")
        center(draw, 180, y + 91, letter, LABEL, "#fbf8f3")

        draw.text((250, y + 31), title, font=LABEL, fill="#2a2622")
        draw.text((250, y + 68), description, font=BODY, fill="#6d645c")

        art = ink_crop(CONCEPTS / "individuals" / filename)
        max_w, max_h = 840, 105
        scale = min(max_w / art.width, max_h / art.height)
        art = art.resize((round(art.width * scale), round(art.height * scale)), Image.Resampling.LANCZOS)
        px = 590 + (820 - art.width) // 2
        py = y + 104 + (100 - art.height) // 2
        sheet.paste(art, (px, py), art)

        # Suggested collarbone baseline guide, deliberately separate from the artwork.
        draw.arc((560, y + 116, 1435, y + 235), 200, 340, fill="#d8cec3", width=2)

    draw.line((190, 1340, 1410, 1340), fill="#cfc4b8", width=2)
    center(draw, width // 2, 1360, "Concept review only • exact spelling required: Declan’s", ITALIC, "#746b63")

    CONCEPTS.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, optimize=True)


if __name__ == "__main__":
    main()
