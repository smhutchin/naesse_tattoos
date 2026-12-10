from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-30\referenced-chatgpt-conversation-this-is-an")
BASE = ROOT / "work" / "collarbone_mockup_base.png"
ART = ROOT / "outputs" / "Declans_Collarbone_Concepts" / "individuals" / "B-Romantic-Handwritten.png"
OUT = ROOT / "outputs" / "Declans_Collarbone_Concepts" / "Declans_B_Collarbone_Placement_Mockup_v3_compact.png"


def font(name: str, size: int):
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / name), size)


def center(draw, x, y, text, face, fill):
    box = draw.textbbox((0, 0), text, font=face)
    draw.text((x - (box[2] - box[0]) / 2, y), text, font=face, fill=fill)


def prepare_tattoo() -> Image.Image:
    art = Image.open(ART).convert("RGBA")
    bbox = art.getchannel("A").getbbox()
    if bbox is None:
        raise RuntimeError("No lettering found")
    art = art.crop(bbox)
    target_width = 154
    target_height = round(art.height * target_width / art.width)
    art = art.resize((target_width, target_height), Image.Resampling.LANCZOS)
    # Compact the lettering by 9% without reducing its vertical presence.
    art = art.resize((140, target_height), Image.Resampling.LANCZOS)
    art = art.rotate(7, resample=Image.Resampling.BICUBIC, expand=True)
    alpha = art.getchannel("A").point(lambda a: round(a * 0.68)).filter(ImageFilter.GaussianBlur(0.20))
    art.putalpha(alpha)
    return art


def main():
    base = Image.open(BASE).convert("RGBA")
    tattoo = prepare_tattoo()

    # Avatar's left collarbone is viewer-right in this front-facing mockup.
    cx, cy = 1005, 465
    base.alpha_composite(tattoo, (round(cx - tattoo.width / 2), round(cy - tattoo.height / 2)))

    sheet = Image.new("RGB", (1800, 1350), "#f3eee6")
    draw = ImageDraw.Draw(sheet)
    title = font("georgia.ttf", 50)
    subtitle = font("georgia.ttf", 23)
    label = font("georgiab.ttf", 24)
    note = font("georgiai.ttf", 18)

    center(draw, 900, 38, "DECLAN’S — CONCEPT B", title, "#211e1b")
    center(draw, 900, 106, "DELICATE LEFT-COLLARBONE PLACEMENT APPROXIMATION", subtitle, "#675f57")
    draw.line((210, 158, 1590, 158), fill="#ccc1b5", width=2)

    preview = base.convert("RGB").resize((1536, 1024), Image.Resampling.LANCZOS)
    sheet.paste(preview, (132, 195))
    draw.rectangle((132, 195, 1668, 1219), outline="#b8aca0", width=2)

    center(draw, 900, 1243, "Compact delicate scale • approximately 3.1–3.4 cm visual width", label, "#2a2622")
    center(draw, 900, 1282, "Worn appearance • top edge follows just below the collarbone • shallow 7° rise", note, "#746b63")
    center(draw, 900, 1310, "Mockup only — final scale and UV position should be confirmed in-world on Reborn.", note, "#746b63")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, optimize=True)


if __name__ == "__main__":
    main()
