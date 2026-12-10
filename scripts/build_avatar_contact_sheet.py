from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-30\referenced-chatgpt-conversation-this-is-an")
ASSET_DIR = ROOT / "outputs" / "Drogo_Infinity_Heart_SL_Tattoos"
BASE_PATH = ROOT / "work" / "avatar_back_mockup_base.png"
OUTPUT = ASSET_DIR / "A3_B1_Avatar_Placement_Contact_Sheet_Delicate.png"

SHEET_W, SHEET_H = 1800, 1500
PANEL_W, PANEL_H = 780, 505
PANEL_X = [90, 930]
PANEL_Y = [245, 835]

BG = "#f3eee6"
INK = "#201d1a"
MUTED = "#71685f"
RULE = "#cfc5b9"


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(Path(r"C:\Windows\Fonts") / name), size)


TITLE = font("georgia.ttf", 58)
SUBTITLE = font("georgia.ttf", 24)
LABEL = font("georgiab.ttf", 24)
SMALL = font("georgia.ttf", 18)
NOTE = font("georgiai.ttf", 18)


def centered(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, face, fill=INK) -> None:
    x, y = xy
    box = draw.textbbox((0, 0), text, font=face)
    draw.text((x - (box[2] - box[0]) / 2, y), text, font=face, fill=fill)


def prepare_panel(base: Image.Image) -> Image.Image:
    # Crop closely enough to emphasize both shoulder blades while retaining the drape.
    crop = base.crop((195, 90, 1340, 990)).convert("RGB")
    crop.thumbnail((PANEL_W, PANEL_H), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (PANEL_W, PANEL_H), "#b69a80")
    canvas.paste(crop, ((PANEL_W - crop.width) // 2, (PANEL_H - crop.height) // 2))
    return canvas


def tattoo_cutout(path: Path) -> Image.Image:
    texture = Image.open(path).convert("RGBA")
    bbox = texture.getchannel("A").getbbox()
    if bbox is None:
        raise RuntimeError(f"No ink found in {path}")
    ink = texture.crop(bbox)
    width = max(1, round(ink.width * 0.58))
    height = round(ink.height * width / ink.width)
    ink = ink.resize((width, height), Image.Resampling.LANCZOS)
    # A fractional blur makes the flat preview sit more naturally on rendered skin.
    alpha = ink.getchannel("A").filter(ImageFilter.GaussianBlur(0.22))
    ink.putalpha(alpha)
    return ink


def composite_preview(panel: Image.Image, texture_name: str, side: str) -> Image.Image:
    result = panel.convert("RGBA")
    tattoo = tattoo_cutout(ASSET_DIR / texture_name)

    # Coordinates are approximations on the generated avatar, not UV measurements.
    centers = {"left": (300, 278), "right": (485, 278)}
    cx, cy = centers[side]
    result.alpha_composite(tattoo, (round(cx - tattoo.width / 2), round(cy - tattoo.height / 2)))
    return result.convert("RGB")


def main() -> None:
    base = Image.open(BASE_PATH).convert("RGB")
    base = ImageEnhance.Color(base).enhance(0.94)
    panel_base = prepare_panel(base)

    entries = [
        ("A3 — LEFT SHOULDER", "A3-left-Delicate-Worn-2048-BOM.png", "left"),
        ("A3 — RIGHT SHOULDER", "A3-right-Delicate-Worn-2048-BOM.png", "right"),
        ("B1 DROGO — LEFT SHOULDER", "B1-Drogo-left-Delicate-Worn-2048-BOM.png", "left"),
        ("B1 DROGO — RIGHT SHOULDER", "B1-Drogo-right-Delicate-Worn-2048-BOM.png", "right"),
    ]

    sheet = Image.new("RGB", (SHEET_W, SHEET_H), BG)
    draw = ImageDraw.Draw(sheet)

    centered(draw, (SHEET_W // 2, 42), "UPPER BACK / SHOULDER BLADE", TITLE)
    centered(draw, (SHEET_W // 2, 120), "A3 + B1 DROGO  •  DELICATE WORN 2K BOM TEST SCALE", SUBTITLE, MUTED)
    draw.line((200, 174, 1600, 174), fill=RULE, width=2)
    centered(draw, (SHEET_W // 2, 188), "A3 at 115 px • B1 Drogo at 156 px on the 2048 canvas", NOTE, MUTED)

    for index, (label, texture_name, side) in enumerate(entries):
        row, col = divmod(index, 2)
        x, y = PANEL_X[col], PANEL_Y[row]
        preview = composite_preview(panel_base, texture_name, side)
        sheet.paste(preview, (x, y))
        draw.rectangle((x, y, x + PANEL_W, y + PANEL_H), outline="#b9aea2", width=2)
        centered(draw, (x + PANEL_W // 2, y + PANEL_H + 18), label, LABEL)
        centered(draw, (x + PANEL_W // 2, y + PANEL_H + 52), "Approx. 25° shoulder-following angle • Worn ink", SMALL, MUTED)

    draw.line((200, 1420, 1600, 1420), fill=RULE, width=2)
    centered(
        draw,
        (SHEET_W // 2, 1440),
        "Visual approximation only — confirm final side, scale, and position on the live Reborn shape.",
        NOTE,
        MUTED,
    )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUTPUT, optimize=True)


if __name__ == "__main__":
    main()
