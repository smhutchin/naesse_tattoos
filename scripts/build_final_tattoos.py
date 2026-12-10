from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-30\referenced-chatgpt-conversation-this-is-an")
SOURCE = Path(r"C:\Users\smhut\AppData\Local\Temp\codex-clipboard-d6bf3e18-b357-4954-a68d-68cff3626e27.png")
OUT = ROOT / "outputs" / "Drogo_Infinity_Heart_SL_Tattoos"
TEMPLATE = Path(
    r"C:\Users\smhut\Documents\Codex\2026-08-27\referenced-chatgpt-conversation-this-is-an"
    r"\work\sl-official-templates\All_Fashion_Design_Templates\Upper_body_template_Ver_1_1.psd"
)

# Exact crops from the user-supplied approved sheet. They include the approved
# descending dot detail while excluding captions and neighboring designs.
CROPS = {
    "A3": (566, 230, 744, 376),
    "B1-Drogo": (872, 224, 1138, 378),
}

# Standard Upper BOM back island. Coordinates are on the 2048 canvas.
PLACEMENTS = {
    "left": {"center": (1325, 355), "rotation": 25},
    "right": {"center": (1740, 355), "rotation": -25},
}

TARGET_WIDTH = {
    "A3": 230,
    "B1-Drogo": 250,
}

DELICATE_TARGET_WIDTH = {
    "A3": 115,
    "B1-Drogo": 156,
}

INK = (20, 17, 18)
WORN_FACTOR = 0.70


def extract_exact_crop(sheet: Image.Image, crop_box: tuple[int, int, int, int]) -> Image.Image:
    """Extract dark approved ink from the warm paper without regenerating it."""
    crop = sheet.crop(crop_box).convert("RGB")
    # Work large so thin curls survive alpha extraction and later filtering.
    crop = crop.resize((crop.width * 6, crop.height * 6), Image.Resampling.LANCZOS)
    gray = ImageOps.grayscale(crop)

    # The presentation paper is near 239; approved ink is substantially darker.
    # A soft transfer preserves antialiasing while discarding paper texture.
    def make_alpha(value: int) -> int:
        if value >= 215:
            return 0
        normalized = (215 - value) / 185
        alpha = round(max(0.0, min(1.0, normalized)) ** 0.82 * 255)
        return 0 if alpha < 22 else alpha

    alpha = gray.point(make_alpha)
    bbox = alpha.getbbox()
    if bbox is None:
        raise RuntimeError("No approved ink found in crop")

    pad = 36
    x0, y0, x1, y1 = bbox
    box = (
        max(0, x0 - pad),
        max(0, y0 - pad),
        min(alpha.width, x1 + pad),
        min(alpha.height, y1 + pad),
    )
    alpha = alpha.crop(box)

    # Reinforce only the finest strokes by blending in a very light dilation.
    reinforced = alpha.filter(ImageFilter.MaxFilter(3))
    alpha = Image.blend(alpha, reinforced, 0.22)
    rgba = Image.new("RGBA", alpha.size, (*INK, 0))
    rgba.putalpha(alpha)
    return rgba


def worn(image: Image.Image) -> Image.Image:
    result = image.copy()
    result.putalpha(result.getchannel("A").point(lambda a: round(a * WORN_FACTOR)))
    return result


def place(master: Image.Image, width: int, center: tuple[int, int], rotation: float) -> Image.Image:
    height = max(1, round(master.height * width / master.width))
    scaled = master.resize((width, height), Image.Resampling.LANCZOS)
    rotated = scaled.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=True)
    canvas = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    x = round(center[0] - rotated.width / 2)
    y = round(center[1] - rotated.height / 2)
    canvas.alpha_composite(rotated, (x, y))
    return worn(canvas)


def make_uv_preview(tattoo: Image.Image) -> Image.Image:
    uv = Image.open(TEMPLATE).convert("RGB").resize((2048, 2048), Image.Resampling.NEAREST)
    uv = ImageEnhance.Contrast(uv).enhance(0.65)
    uv = ImageEnhance.Brightness(uv).enhance(1.08).convert("RGBA")
    alpha = tattoo.getchannel("A")
    red = Image.new("RGBA", tattoo.size, (176, 25, 36, 0))
    red.putalpha(alpha.point(lambda a: min(255, round(a * 1.15))))
    uv.alpha_composite(red)
    return uv


def make_master_canvas(master: Image.Image) -> Image.Image:
    canvas = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    max_width = 1450
    height = round(master.height * max_width / master.width)
    scaled = master.resize((max_width, height), Image.Resampling.LANCZOS)
    canvas.alpha_composite(scaled, ((2048 - scaled.width) // 2, (2048 - scaled.height) // 2))
    return canvas


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "masters").mkdir(exist_ok=True)
    (OUT / "previews").mkdir(exist_ok=True)
    sheet = Image.open(SOURCE).convert("RGB")

    for design, crop_box in CROPS.items():
        exact = extract_exact_crop(sheet, crop_box)
        master_canvas = make_master_canvas(exact)
        master_canvas.save(OUT / "masters" / f"{design}-approved-master.png", optimize=True)

        for side, spec in PLACEMENTS.items():
            placed = place(exact, TARGET_WIDTH[design], spec["center"], spec["rotation"])
            filename = f"{design}-{side}-Worn-2048-BOM.png"
            placed.save(OUT / filename, optimize=True)
            make_uv_preview(placed).save(OUT / "previews" / f"{design}-{side}-UV-preview.png", optimize=True)

            delicate = place(exact, DELICATE_TARGET_WIDTH[design], spec["center"], spec["rotation"])
            delicate_name = f"{design}-{side}-Delicate-Worn-2048-BOM.png"
            delicate.save(OUT / delicate_name, optimize=True)
            make_uv_preview(delicate).save(
                OUT / "previews" / f"{design}-{side}-Delicate-UV-preview.png",
                optimize=True,
            )


if __name__ == "__main__":
    main()
