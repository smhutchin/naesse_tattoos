from pathlib import Path

from PIL import Image


ROOT = Path(r"C:\Users\smhut\Documents\Codex\2026-09-14\i-a")
OUT = ROOT / "outputs" / "Final_Tattoo_Collection" / "01_Drogo_Back_Right"
SOURCE = OUT / "B1-Drogo-right-Delicate-Worn-2048-BOM.png"

# The established tattoo set uses Fresh 95%, Worn 70%, and Faded 45%.
# Convert directly from the approved Worn alpha without touching RGB, scale,
# placement, rotation, or canvas dimensions.
VARIANTS = {
    "B1-Drogo-right-Delicate-Fresh-2048-BOM.png": 0.95 / 0.70,
    "B1-Drogo-right-Delicate-Faded-2048-BOM.png": 0.45 / 0.70,
}


def main() -> None:
    source = Image.open(SOURCE).convert("RGBA")
    source_alpha = source.getchannel("A")

    for filename, ratio in VARIANTS.items():
        result = source.copy()
        adjusted = source_alpha.point(lambda value: min(255, round(value * ratio)))
        result.putalpha(adjusted)
        result.save(OUT / filename, optimize=True)


if __name__ == "__main__":
    main()
