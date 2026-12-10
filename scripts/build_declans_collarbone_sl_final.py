from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-30\referenced-chatgpt-conversation-this-is-an")
SOURCE = ROOT / "outputs" / "Declans_Collarbone_Concepts" / "individuals" / "B-Romantic-Handwritten.png"
OUT = ROOT / "outputs" / "Declans_Collarbone_SL_V4_Both_Sides"
TEMPLATE = Path(
    r"C:\Users\smhut\Documents\Codex\2026-08-27\referenced-chatgpt-conversation-this-is-an"
    r"\work\sl-official-templates\All_Fashion_Design_Templates\Upper_body_template_Ver_1_1.psd"
)

CANVAS_SIZE = (2048, 2048)
TARGET_WIDTH = 113  # final rotated footprint; a clear 25% reduction from V3's art setting
PLACEMENTS = {
    "Left-Collarbone": ((700, 170), 14),
    "Right-Collarbone": ((324, 170), -14),
}
INK = (20, 17, 18)
VARIANTS = {"Fresh": 0.95, "Worn": 0.70, "Faded": 0.45}


def prepare_compact_art() -> Image.Image:
    source = Image.open(SOURCE).convert("RGBA")
    bbox = source.getchannel("A").getbbox()
    if bbox is None:
        raise RuntimeError("No lettering found in approved Concept B")
    art = source.crop(bbox)

    # Preserve Concept B's height while compacting the width by the approved 9%.
    compact_width = round(art.width * 0.91)
    art = art.resize((compact_width, art.height), Image.Resampling.LANCZOS)

    # Apply one uniform hairline treatment to the entire word. The gentle alpha
    # curve strengthens low-opacity antialiasing without changing any letter's
    # geometry or giving the D a different line weight.
    alpha = art.getchannel("A")
    reinforced = alpha.filter(ImageFilter.MaxFilter(3))
    alpha = Image.blend(alpha, reinforced, 0.06)
    alpha = alpha.point(
        lambda a: 0 if a == 0 else min(255, round(255 * ((a / 255) ** 0.72)))
    )
    black = Image.new("RGBA", art.size, (*INK, 0))
    black.putalpha(alpha)
    return black


def placement_canvas(
    art: Image.Image,
    center: tuple[int, int],
    rotation: int,
) -> Image.Image:
    # Rotate before the single production downsample. TARGET_WIDTH now controls
    # the real completed footprint rather than an unrotated intermediate width.
    rotated = art.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=True)
    target_height = round(rotated.height * TARGET_WIDTH / rotated.width)
    scaled = rotated.resize((TARGET_WIDTH, target_height), Image.Resampling.LANCZOS)
    final_alpha = scaled.getchannel("A").point(
        lambda a: 0 if a == 0 else min(255, round(255 * ((a / 255) ** 0.78)))
    )
    scaled.putalpha(final_alpha)
    canvas = Image.new("RGBA", CANVAS_SIZE, (0, 0, 0, 0))
    x = round(center[0] - scaled.width / 2)
    y = round(center[1] - scaled.height / 2)
    canvas.alpha_composite(scaled, (x, y))
    return canvas


def scale_alpha(image: Image.Image, factor: float) -> Image.Image:
    result = image.copy()
    result.putalpha(result.getchannel("A").point(lambda a: round(a * factor)))
    return result


def uv_preview(tattoo: Image.Image) -> Image.Image:
    uv = Image.open(TEMPLATE).convert("RGB").resize(CANVAS_SIZE, Image.Resampling.NEAREST)
    uv = ImageEnhance.Contrast(uv).enhance(0.65)
    uv = ImageEnhance.Brightness(uv).enhance(1.08).convert("RGBA")
    red = Image.new("RGBA", CANVAS_SIZE, (176, 25, 36, 0))
    red.putalpha(tattoo.getchannel("A").point(lambda a: min(255, round(a * 1.2))))
    uv.alpha_composite(red)
    return uv


def master_canvas(art: Image.Image) -> Image.Image:
    canvas = Image.new("RGBA", CANVAS_SIZE, (0, 0, 0, 0))
    width = 1500
    height = round(art.height * width / art.width)
    large = art.resize((width, height), Image.Resampling.LANCZOS)
    canvas.alpha_composite(large, ((2048 - width) // 2, (2048 - height) // 2))
    return canvas


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    art = prepare_compact_art()
    master_canvas(art).save(OUT / "Declans-Compact-Approved-Master.png", optimize=True)

    for placement_name, (center, rotation) in PLACEMENTS.items():
        placed = placement_canvas(art, center, rotation)
        for name, factor in VARIANTS.items():
            texture = scale_alpha(placed, factor)
            texture.save(
                OUT / f"Declans-{placement_name}-{name}-2048-BOM.png",
                optimize=True,
            )

        uv_preview(scale_alpha(placed, VARIANTS["Worn"])).save(
            OUT / f"Declans-{placement_name}-Worn-UV-Preview.png",
            optimize=True,
        )


if __name__ == "__main__":
    main()
