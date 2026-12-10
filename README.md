# Naesse Tattoos (`naesse_tattoos`)

Consolidated Second Life **2K Bakes on Mesh (BOM)** tattoo source library (`SLUV` Upper/Lower + `LeLutka EvoX` Head), high-resolution pre-BOM calligraphy & botanical masters, Python UV-placement generators, and AI visual-continuity stencil references.

---

## Chronological 5-Design Catalog

| # | Design Series | Wearable Slot & UV | Active / Preferred BOM File | High-Res Artwork Master |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Declan + Kelly — Stacked Harmony & Horizontal Interwoven (Original Thigh/Body Set)** | `Lower` (`SLUV` 2048, eBody Reborn 2.0) | `00_worn_collection/01_thigh_original_stacked_v3/Declan-Kelly-Thigh-V3-Option-B-Worn-2048.png` | `00_worn_collection/01_thigh_original_stacked_v3/Stacked_Harmony_Approved_Master.png` |
| **2** | **Declan + Kelly — Smaller Curved-Name Thigh Rework (V1 -> Clearer V2)** | `Lower` (`SLUV` 2048, Left Outer Upper Thigh) | `00_worn_collection/02_thigh_curved_rework_v2/Option_B_Left_Thigh/Worn_2048.png` | `00_worn_collection/_ai_continuity_masters/tattoo-left-thigh-declan-kelly-v2-master.png` |
| **3** | **Drogo — Delicate Infinity-Heart (`B1` & `A3` Shoulder Blade)** | `Upper` (`SLUV` 2048, Right Upper Back, `25°` shoulder flow, `156px` delicate width) | `00_worn_collection/03_shoulder_drogo_delicate_b1/B1-Drogo-right-Delicate-Worn-2048-BOM.png` | `00_worn_collection/_ai_continuity_masters/tattoo-right-upper-back-drogo-b1-master.png` |
| **4** | **Declan's — Romantic Handwritten Hairline Script (`V1 -> Reborn V4`)** | `Upper` (`SLUV` 2048, Left Collarbone, `14°` upward flow, `105x55px` hairline) | `00_worn_collection/04_collarbone_declans_hairline_v4/Declans-Left-Collarbone-Worn-2048-BOM.png` | `00_worn_collection/_ai_continuity_masters/tattoo-collarbone-declans-v4-master.png` |
| **5** | **Infinity Heart `D` — Face Tattoos (`V1 -> V4/V5`)** | `Head` (`LeLutka EvoX` 2048, Briannon Right Cheek Lowered & Above Right Eyebrow) | `00_worn_collection/05_face_evox_infinity_heart_d/Right_Cheek_Lowered_Smaller/Worn_2048.png` | `00_worn_collection/_ai_continuity_masters/tattoo-cheek-infinity-heart-d-master.png` |

---

## Repository Layout

- **`00_concept_boards/`** — All **5 complete original concept presentation sheets** & raw artwork options in one top-level gallery (including the `UPPER BACK / SHOULDER BLADE` `A1–A3 / B1 Drogo` presentation board recovered directly out of the compressed `.codex` `.jsonl.zst` session archive, `TWO FINALIST DESIGNS`, `DECLAN'S 4 Collarbone Script Concepts`, both Thigh Curve Rework concepts, and both `Infinity Heart D` Face Tattoo concepts).
- **`00_worn_collection/`** — Immediate ready-to-upload `2048x2048` BOM textures (`Fresh` 95%, `Worn` 70% default, `Faded` 45%) for all 5 designs, plus `_ai_continuity_masters/` (tightly cropped high-resolution transparent masters synced to `drogo-image-continuity` so AI vision encoders never downscale sparse `2048` BOM UV sheets into unreadable micro-specks).
- **`01_designs/`** — Complete historical design folders, concept calligraphy sheets (`A-Copperplate`, `B-Romantic-Handwritten`, `C-Spencerian`, `D-Modern-Flow`), UV red-line placement guides (`UV_Preview_Worn.png` — guides only, do not upload as wearables), and intermediate V1–V5 placement tests:
  - `01_declan_kelly_body_and_thigh_v1_v3/`
  - `02_declan_kelly_thigh_curve_rework/`
  - `03_drogo_shoulder_blade_infinity_heart/`
  - `04_declans_collarbone_script_v1_v4/`
  - `05_evox_face_infinity_heart_d_v1_v5/`
- **`scripts/`** — Pure-Python (`Pillow` / `numpy`) BOM placement, hairline-curve preservation, mockup contact-sheet, and multi-opacity builders recovered from the original `.codex` workspaces.
- **`templates/`** — Official Linden Lab `SLUV` avatar templates, `LeLutka EvoX` composite UV maps (local starter kit `.psd` files kept locally and ignored by Git due to GitHub's 100 MB file cap), and avatar back/collarbone placement mockup bases.
- **`docs/`** — Recovered `PROJECT_NOTES.md`, `VERSION_HISTORY.md`, and `FINAL_COLLECTION_NOTES.md`.

---

## Second Life BOM Upload Notes

1. Upload the chosen `*_2048.png` / `*-2048-BOM.png` file with **Lossless compression** enabled so transparent fine-line anti-aliased edges stay crisp over 2K Velour skins.
2. Start with **`Worn`** (`70%` master alpha), which is calibrated to read as settled natural ink under Second Life PBR/EEP lighting (`Fresh` = `95%`, `Faded` = `45%`).
3. Do **not** upload files named `*UV_Preview*` or inside `02_previews/` (those render red UV wireframe guides for alignment verification).
