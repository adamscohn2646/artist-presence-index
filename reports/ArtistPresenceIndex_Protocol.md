# Artist Presence Index — name-on vs genre baseline (historical v1.0.0 design note)

> **Historical note:** This document captures the original v1.0.0 protocol (`{Artist} {Style}`, CLI runner, Shift 1.0, starter 8-artist roster). For the current locked **v2.0.0** protocol (`{Style} by {Artist}`, Draw Things HTTP API, Shift 3.0, LoRA 1.56, 16 artists × 21 Styles), see [`METHODOLOGY.md`](../METHODOLOGY.md) and [`scripts/artist_presence/PROCESS.md`](../scripts/artist_presence/PROCESS.md).

**Purpose:** Cheap screen for which artist names actually pull Krea (Raw or Turbo) away from a generic SF-illustration basin. Use before investing in style-body rewrites.

**Core pair (same seed, same settings):**

1. `{Artist} {Style}`
2. `{Style}`

That is the whole prompt. No body, no costume, no wreck — isolate the name knife.

**Style is a batch axis, not a fairness bug.** One index run locks one Style tag (e.g. `Science Fiction Illustration`). Re-run the same roster against other Styles to map where each name fires:

| Style batch | Why |
|-------------|-----|
| `Science Fiction Illustration` | Cover / color SF prior |
| `Black and White Science Fiction Illustration` | Ink-line / Traveller–MM prior |
| `Fantasy Illustration` | Sword-and-sorcery / Frazetta–TSR prior |
| `Black and White Fantasy Illustration` | Ink fantasy / MM prior |

**Automation:** [`scripts/artist_presence/`](../scripts/artist_presence/) — `run_batch.py` (draw-things-cli), `score_batch.py`, `report_batch.py`, `run_all.sh`.

**Turbo locked controls** (match completed SF batch): CFG **1.0**, Shift **1.0**, Steps **8**, `krea_2_turbo_i8x` + textfusion LoRA, seed_u32 **3007895901**. Suite report: [`ArtistPresenceIndex_Turbo_Styles.md`](ArtistPresenceIndex_Turbo_Styles.md).

---

## Why this works

Your SingleSeed run already showed the asymmetry: Elmore name moves the image; Parkinson name barely does. This index formalizes that as a 2-image A/B per artist so you can rank Caldwell / Easley / Foss / Trampier / Deitrick / … before deep mining.

Turbo is fine for the screen (faster, cheaper). Spot-check high scorers on Raw later — Turbo presence ≠ identical Raw behavior, but rank order is usually informative.

---

## Fixed controls (lock these)

| Knob | Recommendation |
|------|----------------|
| Seed | One shared seed for the whole index batch |
| Size / steps / CFG / Shift | Match whatever you use for Turbo screens; record in the sheet |
| Sampler / model | Same for all pairs in one index run |
| Negative | Empty or identical |
| Seeds per artist | **1 seed is enough for triage**; optional 3 seeds if you want a mean Δ |

Export naming:

```
exports/ArtistPresenceIndex/
  {ArtistSlug}__name_on__seed{N}.jpg
  {ArtistSlug}__name_off__seed{N}.jpg
```

Example: `Elmore__name_on__seed4503….jpg` / `Elmore__name_off__seed4503….jpg`

Baseline `name_off` is shared across artists in a batch (same file / same bytes). You only need one `Science Fiction illustration` image per seed; pair every artist’s `name_on` against it.

---

## Objective score (how much changed)

Run `scripts/compare_artist_pair.py` on each pair. Primary metrics:

| Metric | What it answers | Strong name signal |
|--------|-----------------|--------------------|
| **1 − SSIM** (structural) | Did layout / edges / masses move? | High |
| **LPIPS** (perceptual, if available) | Did it *look* different to a net? | High |
| **Mean abs pixel Δ** (0–1) | Raw RGB churn | Supportive |
| **Histogram Δ** (L1 on RGB hist) | Palette / value shift without layout change | High with low SSIMΔ = color-only pull |

**Presence score (simple):**

```
Δ = 0.5 * (1 − SSIM) + 0.5 * clip(mean_abs_Δ / 0.25, 0, 1)
```

Or use LPIPS alone when installed (`pip install lpips` + torch). Rank artists by Δ descending.

Rough triage bands (calibrate once on Elmore vs Parkinson):

| Band | Meaning |
|------|--------|
| **High Δ** | Name is a real knife — worth style-body exploration |
| **Mid Δ** | Partial prior — lean on body/lexicon more than name |
| **Low Δ** | Name ≈ genre baseline — treat as weak; body rewrite required or skip |

Elmore should land High; Parkinson should land Low/Mid on the same seed — that calibrates the bands for this model stack.

---

## Subjective pass (what changed)

For each pair, 30-second checklist — mark Y/N:

1. **Composition basin** changed? (camera, massing, horizon)
2. **Figure / costume grammar** shifted toward that artist?
3. **Craft / environment** shifted (Elmore hatch-exit vs Parkinson wreck, etc.)?
4. **Palette / lighting** only, with same staging?
5. Would you recognize the artist *without* reading the prompt?

Record one line in the sheet:

```
Elmore | Δ=0.41 | comp Y | costume Y | craft Y | palette Y | recognizable Y | explore
Parkinson | Δ=0.08 | comp N | costume N | craft N | palette weak | recognizable N | body-first
```

Objective ranks *how much*; subjective says *whether it moved toward the artist or just elsewhere*.

---

## Artist list (starter)

Roster (same across Style batches): Elmore, Parkinson, Caldwell, Easley, Foss, Trampier, Deitrick, Frazetta  

Do not drop ink or fantasy names from the SF batch — keep the roster fixed so cross-Style Δ tables are comparable.

---

## What this does *not* prove

- Not a training-count census (caption quality, name collisions, LoRA, Turbo vs Raw all confound).
- High Δ ≠ “good style match”; it only means the name moved the sample off baseline.
- Low Δ ≠ “unusable artist”; style-body prompts can still work (Parkinson lesson).

Use the index to **allocate exploration time**, not as a final quality grade.
