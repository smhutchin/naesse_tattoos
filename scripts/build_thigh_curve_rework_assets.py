from __future__ import annotations

from pathlib import Path

from build_tattoo_assets import (
    VARIANTS,
    alpha_from_light_background,
    contact_sheet,
    contain,
    fit_into,
    red_preview,
    scale_alpha,
    template_preview,
)


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-08-27\referenced-chatgpt-conversation-this-is-an")
OUT = ROOT / "outputs" / "Declan_Kelly_SL_Tattoo_Production"
SOURCE = OUT / "04_concepts" / "thigh_rework_declan_kelly_concept_v2.png"
DESIGN = "thigh_curve_rework"
VERSION = "approved_v2"


# These boxes preserve the center points of the previously approved V3 outer-
# thigh placements. This clearer V2 keeps the same center points and tilt as
# the earlier small revision, but gives the lettering about 35% more pixels.
# Its horizontal aspect ratio still makes it substantially shorter than the
# former stacked/square thigh tattoo.
PLACEMENTS = {
    "upper_thigh_option_A_outer_rotated_clearer_v2": ((857, 429, 180, 200), 8),
    "upper_thigh_option_B_outer_rotated_clearer_v2": ((1397, 429, 180, 200), -8),
}


def main() -> None:
    isolated = alpha_from_light_background(SOURCE)
    master = contain(isolated, (2048, 1024))

    master_dir = OUT / "00_masters" / DESIGN / VERSION
    master_dir.mkdir(parents=True, exist_ok=True)
    master.save(master_dir / "Master_Full_Ink.png", optimize=True)
    for variant, factor in VARIANTS.items():
        scale_alpha(master, factor).save(master_dir / f"{variant}.png", optimize=True)

    preview_items = []
    for placement, (box, rotation) in PLACEMENTS.items():
        placed = fit_into(isolated, box, rotation=rotation)
        destination = OUT / "01_placements_2K_BOM" / DESIGN / placement
        destination.mkdir(parents=True, exist_ok=True)

        for variant, factor in VARIANTS.items():
            scale_alpha(placed, factor).save(
                destination / f"{variant}_2048.png", optimize=True
            )

        preview = red_preview(template_preview("lower"), scale_alpha(placed, VARIANTS["Worn"]))
        preview.save(destination / "UV_Preview_Worn.png", optimize=True)
        preview_items.append((placement, preview))

    contact_sheet(preview_items, OUT / "02_previews" / "thigh_curve_rework_placement_map.png")


if __name__ == "__main__":
    main()
