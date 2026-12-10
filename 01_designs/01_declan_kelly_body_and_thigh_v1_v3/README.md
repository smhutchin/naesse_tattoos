# Declan + Kelly — Second Life Tattoo Production Set

This package preserves both approved finalist designs:

1. **Horizontal Interwoven** — ornate horizontal flow with an interwoven heart/infinity and extended botanical work.
2. **Stacked Harmony** — compact stacked names with a strong heart/infinity connection and an embracing botanical flourish.

The approved ornamental masters are the primary versions for **Reborn 2.0 + 2K BOM/high-definition skins**. The cleaner reconstructed masters are retained as fallback options for very small placements or situations where viewer filtering makes the finest ornamentation indistinct.

## Folder guide

- `00_masters/` — clean transparent artwork, independent of body placement.
  - `approved_ornate/` — extracted from the actual approved finalist sheet.
  - `simplified_fallback/` — cleaner versions with fewer tiny details.
  - `Worn.png` is the preferred/default master.
- `01_placements_2K_BOM/` — upload-ready 2048×2048 transparent PNGs placed on the official Second Life upper or lower body BOM UV.
- `02_previews/` — red placement diagrams on Linden Lab's UV templates. These are guides only; do not upload them as tattoo textures.
- `03_source_reference/` — the approved two-finalist presentation sheet.

## Darkness levels

- **Fresh:** 95% of master alpha
- **Worn:** 70% of master alpha — primary/default
- **Faded:** 45% of master alpha

These are deliberately separate image files because a standard BOM tattoo wearable does not provide a dependable per-layer opacity control. If Velour Angel or your lighting makes Worn slightly too dark/light, the alpha values can be adjusted without changing the design.

## Placement recommendations

### Horizontal Interwoven

- Best: upper chest/collarbone or upper back/shoulders.
- Also useful: lower abdomen/front hip.
- Upper-thigh options are included, but the design must remain wide enough for the names and ornamental details to stay legible.

### Stacked Harmony

- Best: upper chest, shoulder blade/upper back, front hip, or upper thigh.
- Its compact proportions tolerate a smaller physical tattoo better than the horizontal design.

`option_A` and `option_B` are the two front-side UV islands. Try both in-world; flat avatar UVs make intuitive left/right naming unreliable, and your Reborn shape can change how the design reads.

Folders ending in `higher_smaller` are revised thigh candidates at approximately 75% of the original scale and shifted upward toward the hip. The original thigh files remain available as controls.

Folders ending in `reference_height_v2` are the next revision based on the opposite-thigh reference screenshot. They are approximately two-thirds of the `higher_smaller` scale and sit substantially higher, just below the hip region.

The stacked-harmony folders ending in `outer_rotated_v3` keep the V2 scale, sit slightly higher, shift toward the outer thigh, and use a gentle mirrored 8-degree outward tilt for the two thigh options.

### Curved-name thigh rework

`thigh_curve_rework` is the approved smaller redesign based on the shoulder-blade tattoo language. Declan follows the upper-left inside curve and Kelly follows the lower-right inside curve. The `outer_rotated_smaller_v1` folders contain the initial compact version. The `outer_rotated_clearer_v2` folders preserve the same center and tilt but enlarge the artwork about 35% to give the fine script more pixels and reduce in-world filtering blur. The V2 design remains substantially shorter than the former square tattoo. Use **Worn** first.

## Reborn / BOM workflow

These diffuse tattoo files use Second Life's standard BOM upper/lower bake channels. A separate proprietary Reborn UV is not required for these chest, back, hip, and thigh tattoo wearables. Linden Lab's official upper/lower avatar templates were used for the placement canvases.

Reborn 2.0 supports the newer high-definition/2K BOM workflow, so the placement files are 2048×2048. The actual in-world result still depends on your Reborn shape, breast/hip sliders, lighting, viewer filtering, and exact Velour Angel tone.

The front-hip candidates stay inside a single front UV island. A truly lateral tattoo that wraps around the side seam should be tested on the live Reborn body (or painted on an authorized Reborn developer mesh) before it is treated as final.

## Import and use in Second Life

1. In the viewer, upload the desired PNG from `01_placements_2K_BOM/`. Start with `Worn_2048.png`.
2. Confirm the upload preview shows transparency around the ink.
3. Enable BOM on the Reborn 2.0 body.
4. Create or edit a **Tattoo** wearable in Appearance/Edit Outfit.
5. Put an upper-body placement in the wearable's **Upper** texture slot, or a hip/thigh placement in its **Lower** texture slot.
6. Save the wearable with a clear name such as `Declan Kelly — Stacked — Upper Chest — Worn` and wear it over the Velour Angel skin.
7. Test at normal camera distance and under your usual lighting. Compare Worn first, then Fresh or Faded.

Do not upload files named `UV_Preview_Worn.png` or anything in `02_previews/`; those contain the template guide.

## Verification sources

- Linden Lab official clothing/skin templates: <https://wiki.secondlife.com/wiki/Clothing_Tutorials>
- Linden Lab Bakes on Mesh release notes: <https://releasenotes.secondlife.com/viewer/6.3.0.530115.html>
- Linden Lab 2K texture release notes: <https://releasenotes.secondlife.com/viewer/7.1.8.9375512768.html>

Reborn 2.0's 2K/asymmetric support was cross-checked against current Reborn 2.0 product documentation and current 2K BOM products tested on Reborn. Final placement validation must still be done on your exact body and shape.
