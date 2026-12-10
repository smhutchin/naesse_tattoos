from __future__ import annotations

from pathlib import Path
from typing import Dict, Tuple

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-27\referenced-chatgpt-conversation-this-is-an")
OUT = ROOT / "outputs" / "Declan_Kelly_SL_Tattoo_Production"
GEN = Path(r"C:\Users\smhut\.codex\generated_images\01a046e6-b0d8-7260-86a0-e92eb76fb9fc")
TEMPLATES = ROOT / "work" / "sl-official-templates" / "All_Fashion_Design_Templates"

SOURCES = {
    "horizontal_interwoven": {
        "approved_ornate": GEN / "exec-f8d08bbc-96a1-46bb-94d7-42547bb81005.png",
        "simplified_fallback": GEN / "exec-720427a2-89bd-4d02-b178-c345c0149884.png",
    },
    "stacked_harmony": {
        "approved_ornate": GEN / "exec-10464ab2-e5f1-4fc7-8d5b-798251345f31.png",
        "simplified_fallback": GEN / "exec-907d8de8-8d9d-46cc-a912-7e1848a50a3e.png",
    },
}

VARIANTS = {
    "Fresh": 0.95,
    "Worn": 0.70,
    "Faded": 0.45,
}


def alpha_from_light_background(path: Path) -> Image.Image:
    """Convert black/gray art on white or checkerboard to clean black RGBA."""
    source = Image.open(path).convert("RGB")
    gray = ImageOps.grayscale(source)

    # Generated previews use white/light-gray checkerboards. Everything at or
    # above 232 is background; darker pixels become anti-aliased ink opacity.
    def to_alpha(value: int) -> int:
        if value >= 232:
            return 0
        normalized = (232 - value) / 232
        alpha = int((normalized ** 0.78) * 255)
        return 0 if alpha < 12 else min(255, alpha)

    alpha = gray.point(to_alpha)
    bbox = alpha.getbbox()
    if bbox is None:
        raise ValueError(f"No artwork found in {path}")

    x0, y0, x1, y1 = bbox
    pad = max(12, int(max(x1 - x0, y1 - y0) * 0.035))
    crop_box = (
        max(0, x0 - pad),
        max(0, y0 - pad),
        min(source.width, x1 + pad),
        min(source.height, y1 + pad),
    )
    alpha = alpha.crop(crop_box)
    ink = Image.new("RGBA", alpha.size, (20, 17, 18, 0))
    ink.putalpha(alpha)
    return ink


def contain(image: Image.Image, size: Tuple[int, int], padding: int = 96) -> Image.Image:
    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    available = (size[0] - padding * 2, size[1] - padding * 2)
    scale = min(available[0] / image.width, available[1] / image.height)
    scaled = image.resize(
        (max(1, round(image.width * scale)), max(1, round(image.height * scale))),
        Image.Resampling.LANCZOS,
    )
    x = (size[0] - scaled.width) // 2
    y = (size[1] - scaled.height) // 2
    canvas.alpha_composite(scaled, (x, y))
    return canvas


def scale_alpha(image: Image.Image, factor: float) -> Image.Image:
    result = image.copy()
    alpha = result.getchannel("A").point(lambda value: int(value * factor))
    result.putalpha(alpha)
    return result


def fit_into(image: Image.Image, box: Tuple[int, int, int, int], rotation: float = 0) -> Image.Image:
    x, y, width, height = box
    source = image.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=True) if rotation else image
    scale = min(width / source.width, height / source.height)
    scaled = source.resize(
        (max(1, round(source.width * scale)), max(1, round(source.height * scale))),
        Image.Resampling.LANCZOS,
    )
    canvas = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    px = x + (width - scaled.width) // 2
    py = y + (height - scaled.height) // 2
    canvas.alpha_composite(scaled, (px, py))
    return canvas


def template_preview(kind: str) -> Image.Image:
    filename = "Upper_body_template_Ver_1_1.psd" if kind == "upper" else "Lower_body_template_Ver_1_1.psd"
    template = Image.open(TEMPLATES / filename).convert("RGB")
    template = template.resize((2048, 2048), Image.Resampling.NEAREST)
    template = ImageEnhance.Contrast(template).enhance(0.65)
    template = ImageEnhance.Brightness(template).enhance(1.08)
    return template.convert("RGBA")


PLACEMENTS: Dict[str, Dict[str, Tuple[str, Tuple[int, int, int, int]]]] = {
    "horizontal_interwoven": {
        "upper_chest_collarbone": ("upper", (120, 175, 800, 330)),
        "upper_back_shoulders": ("upper", (1140, 190, 820, 340)),
        "lower_abdomen_front_hip": ("lower", (840, 360, 720, 300)),
        "upper_thigh_option_A": ("lower", (820, 900, 360, 165)),
        "upper_thigh_option_B": ("lower", (1240, 900, 360, 165)),
        "upper_thigh_option_A_higher_smaller": ("lower", (870, 760, 260, 120)),
        "upper_thigh_option_B_higher_smaller": ("lower", (1290, 760, 260, 120)),
        "upper_thigh_option_A_reference_height_v2": ("lower", (912, 480, 176, 82)),
        "upper_thigh_option_B_reference_height_v2": ("lower", (1332, 480, 176, 82)),
    },
    "stacked_harmony": {
        "upper_chest": ("upper", (300, 135, 440, 520)),
        "shoulder_blade_upper_back": ("upper", (1390, 175, 440, 520)),
        "front_hip_option_A": ("lower", (825, 330, 340, 440)),
        "front_hip_option_B": ("lower", (1250, 330, 340, 440)),
        "upper_thigh_option_A": ("lower", (835, 825, 330, 450)),
        "upper_thigh_option_B": ("lower", (1260, 825, 330, 450)),
        "upper_thigh_option_A_higher_smaller": ("lower", (880, 685, 248, 338)),
        "upper_thigh_option_B_higher_smaller": ("lower", (1305, 685, 248, 338)),
        "upper_thigh_option_A_reference_height_v2": ("lower", (918, 480, 174, 238)),
        "upper_thigh_option_B_reference_height_v2": ("lower", (1343, 480, 174, 238)),
        "upper_thigh_option_A_outer_rotated_v3": ("lower", (860, 410, 174, 238)),
        "upper_thigh_option_B_outer_rotated_v3": ("lower", (1400, 410, 174, 238)),
    },
}

PLACEMENT_ROTATIONS = {
    ("stacked_harmony", "upper_thigh_option_A_outer_rotated_v3"): 8,
    ("stacked_harmony", "upper_thigh_option_B_outer_rotated_v3"): -8,
}


def red_preview(uv: Image.Image, tattoo: Image.Image) -> Image.Image:
    alpha = tattoo.getchannel("A")
    red = Image.new("RGBA", tattoo.size, (175, 25, 35, 0))
    red.putalpha(alpha.point(lambda value: int(value * 0.82)))
    result = uv.copy()
    result.alpha_composite(red)
    return result


def contact_sheet(previews: list[Tuple[str, Image.Image]], path: Path) -> None:
    thumb_size = 500
    label_height = 54
    columns = 2
    rows = (len(previews) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * thumb_size, rows * (thumb_size + label_height)), "#f5f2ed")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=24)
    for index, (label, preview) in enumerate(previews):
        col = index % columns
        row = index // columns
        thumb = preview.convert("RGB").resize((thumb_size, thumb_size), Image.Resampling.LANCZOS)
        x = col * thumb_size
        y = row * (thumb_size + label_height)
        sheet.paste(thumb, (x, y))
        draw.text((x + 14, y + thumb_size + 12), label.replace("_", " "), fill="#202020", font=font)
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, optimize=True)


def main() -> None:
    masters: Dict[str, Dict[str, Image.Image]] = {}
    for design, versions in SOURCES.items():
        masters[design] = {}
        for version, source_path in versions.items():
            isolated = alpha_from_light_background(source_path)
            master_canvas = (2048, 1024) if design == "horizontal_interwoven" else (2048, 2048)
            master = contain(isolated, master_canvas)
            masters[design][version] = isolated

            destination = OUT / "00_masters" / design / version
            destination.mkdir(parents=True, exist_ok=True)
            master.save(destination / "Master_Full_Ink.png", optimize=True)
            for variant, factor in VARIANTS.items():
                scale_alpha(master, factor).save(destination / f"{variant}.png", optimize=True)

    for design, placements in PLACEMENTS.items():
        approved = masters[design]["approved_ornate"]
        preview_items: list[Tuple[str, Image.Image]] = []
        for placement, (uv_kind, box) in placements.items():
            rotation = PLACEMENT_ROTATIONS.get((design, placement), 0)
            placed = fit_into(approved, box, rotation=rotation)
            destination = OUT / "01_placements_2K_BOM" / design / placement
            destination.mkdir(parents=True, exist_ok=True)
            for variant, factor in VARIANTS.items():
                scale_alpha(placed, factor).save(destination / f"{variant}_2048.png", optimize=True)

            preview = red_preview(template_preview(uv_kind), scale_alpha(placed, VARIANTS["Worn"]))
            preview.save(destination / "UV_Preview_Worn.png", optimize=True)
            preview_items.append((placement, preview))

        contact_sheet(preview_items, OUT / "02_previews" / f"{design}_placement_map.png")


if __name__ == "__main__":
    main()
