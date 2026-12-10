from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from build_tattoo_assets import alpha_from_light_background, scale_alpha


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-27\referenced-chatgpt-conversation-this-is-an")
OUT = ROOT / "outputs" / "Declan_Kelly_EvoX_Head_Tattoo"
KIT = ROOT / "work" / "lelutka_evox_starter_kit"
SOURCE = OUT / "00_concepts" / "infinity_heart_D_concept_v1.png"

VARIANTS = {
    "Fresh": 0.95,
    "Worn": 0.70,
    "Faded": 0.45,
}

# Coordinates are on the official 2048x2048 EvoX face texture.
# Positive PIL rotation is counterclockwise: left side lower, right side higher.
PLACEMENTS = {
    "above_right_eyebrow_midheight_v5": ((625, 814, 150, 102), 10),
}

# Visual-only positions on the starter kit's frontal review image. These are
# not used for the upload textures; they simply make the two ideas easy to see.
MOCKUP_PLACEMENTS = {
    "Above right eyebrow — midpoint height": ((555, 367, 170, 116), 10),
}


def place(image: Image.Image, box: tuple[int, int, int, int], rotation: float) -> Image.Image:
    x, y, width, height = box
    rotated = image.rotate(rotation, resample=Image.Resampling.BICUBIC, expand=True)
    scale = min(width / rotated.width, height / rotated.height)
    scaled = rotated.resize(
        (max(1, round(rotated.width * scale)), max(1, round(rotated.height * scale))),
        Image.Resampling.LANCZOS,
    )
    canvas = Image.new("RGBA", (2048, 2048), (0, 0, 0, 0))
    px = x + (width - scaled.width) // 2
    py = y + (height - scaled.height) // 2
    canvas.alpha_composite(scaled, (px, py))
    return canvas


def tint_red(image: Image.Image) -> Image.Image:
    alpha = image.getchannel("A")
    result = Image.new("RGBA", image.size, (170, 25, 40, 0))
    result.putalpha(alpha.point(lambda value: round(value * 0.9)))
    return result


def make_contact_sheet(items: list[tuple[str, Image.Image]], destination: Path) -> None:
    width = 900
    image_height = 900
    label_height = 64
    sheet = Image.new("RGB", (width * len(items), image_height + label_height), "#f5f2ed")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=28)
    for index, (label, image) in enumerate(items):
        thumb = image.convert("RGB").resize((width, image_height), Image.Resampling.LANCZOS)
        x = index * width
        sheet.paste(thumb, (x, 0))
        draw.text((x + 18, image_height + 16), label, fill="#202020", font=font)
    destination.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(destination, optimize=True)


def main() -> None:
    isolated = alpha_from_light_background(SOURCE)

    master_dir = OUT / "00_masters" / "infinity_heart_D"
    master_dir.mkdir(parents=True, exist_ok=True)
    isolated.save(master_dir / "Master_Full_Ink.png", optimize=True)
    for name, factor in VARIANTS.items():
        scale_alpha(isolated, factor).save(master_dir / f"{name}.png", optimize=True)

    uv_guide = Image.open(KIT / "Evolution Extras composite.png").convert("RGBA")
    uv_previews: list[tuple[str, Image.Image]] = []
    for name, (box, rotation) in PLACEMENTS.items():
        placed = place(isolated, box, rotation)
        destination = OUT / "01_placements_2K_EvoX" / name
        destination.mkdir(parents=True, exist_ok=True)
        for variant, factor in VARIANTS.items():
            scale_alpha(placed, factor).save(destination / f"{variant}_2048.png", optimize=True)

        guide = uv_guide.copy()
        guide.alpha_composite(tint_red(scale_alpha(placed, VARIANTS["Worn"])))
        guide.save(destination / "UV_Preview_Worn.png", optimize=True)
        uv_previews.append((name.replace("_", " "), guide))

    make_contact_sheet(uv_previews, OUT / "02_previews" / "evox_uv_eyebrow_midheight_v5.png")

    face = Image.open(KIT / "Starter Kit composite.png").convert("RGBA")
    face_previews: list[tuple[str, Image.Image]] = []
    for label, (box, rotation) in MOCKUP_PLACEMENTS.items():
        placed = place(isolated, box, rotation)
        mockup = face.copy()
        mockup.alpha_composite(scale_alpha(placed, VARIANTS["Worn"]))
        face_previews.append((label + " — approximate preview", mockup))

    make_contact_sheet(face_previews, OUT / "02_previews" / "face_eyebrow_midheight_v5.png")


if __name__ == "__main__":
    main()
