# Single-Seed Artist Test — Elmore vs Parkinson (3 prompt versions × 2 bodies)

**Date:** 2026-11-28  
**Project:** `SingleSeed_ArtistTest`  
**Exports:** `exports/SingleSeed_ArtistTest/`  
**Controls:** **Same seed** `4503641289972061` · CFG **3.5** · Shift **1.0** · Steps **52** · 6 images  

---

## Design

Two bodies × three name conditions:

| # | File | Name condition | Body |
|---|------|----------------|------|
| 01 | `01_ElmoreName__ElmoreBody__vehicle_intricate.jpg` | `Larry Elmore science fiction illustration.` | Elmore (vehicle / intricate / sleek) |
| 02 | `02_NoArtist__ElmoreBody__scifi_illustration_prefix.jpg` | `science fiction illustration.` | Elmore |
| 03 | `03_BodyOnly__ElmoreBody__no_prefix.jpg` | *(none)* | Elmore |
| 04 | `04_ParkinsonName__ParkinsonBody__giant_wreck.jpg` | `Keith Parkinson science fiction illustration.` | Parkinson (giant wreck / vast world / fantastic) |
| 05 | `05_NoArtist__ParkinsonBody__scifi_illustration_prefix.jpg` | `science fiction illustration.` | Parkinson |
| 06 | `06_BodyOnly__ParkinsonBody__no_prefix.jpg` | *(none)* | Parkinson |

---

## Observation (supports denser Elmore prior)

**Within Parkinson body (04–06):** same-seed images stay in nearly the same composition basin (angled wreck, trio on red desert, central red-cloak figure, moon, purple arches). Adding `Keith Parkinson` barely moves the needle vs body-only / generic “science fiction illustration.”

**Within Elmore body (01–03):** shared seed staging (hatch exit / craft mass) but **Elmore name** locks a cleaner party-cover + sculptural-ship read; stripping the name lets costume/craft identity drift more.

**Cross-body:** bodies still dominate craft grammar (exit/vehicle-ish vs giant wreck escape) — as expected. The artist-name knife is **asymmetric**: Elmore name behaves like a stronger conditioner pull than Parkinson name on this stack.

### Interpretation (careful)

Consistent with **Elmore being better represented / more sharply clustered** in the text–image prior than Parkinson — or with a large shared “80s SF cover illustration” mass that Elmore’s name anchors and Parkinson’s name does not uniquely redirect. Matched seed makes the weak Parkinson name delta especially visible.

Not proof of training-count alone (could be caption quality, name collisions, LoRA interaction), but it matches the earlier name-swap finding: Parkinson = **partial knife**; body + lexical cues do more work.

---

## X posting

Use the numbered filenames in `exports/SingleSeed_ArtistTest/`; legend in `README_legend.txt`.
