# Larry Elmore Test 01 — CFG × Shift Sweep (Krea Raw)

**Date:** 2026-11-26  
**App:** Draw Things  
**Model:** `krea_2_raw_q8p.ckpt`  
**LoRA:** `krea2_textfusion_refusal_reduction_lora_f16.ckpt`  
**Negative prompt:** `No words`  
**Steps:** 52  
**Resolution:** 1024 × 576  
**Images per condition:** 4 (different seeds)  
**Exports:** `exports/LarryElmoreTest_CFG_Shift/`

---

## Purpose

First controlled look at how **CFG (guidance)** and **Shift** affect variation vs. polish when generating concept images in a Larry Elmore–inspired sci-fi illustration style.

Goal for the broader experiment: learn which settings are better for **exploratory concept development** (more variation, less finish) vs. **polished hero comps** (tighter faces, composition, palette).

---

## Shared Prompt

```text
Larry Elmore science fiction illustration. Three figures exit a futuristic vehicle on an alien planet. They are on guard, ready for danger. Intricate and detailed futuristic clothing, sleek weapons.
```

---

## Run Matrix

| Run | CFG | Shift | Files | Notes |
|-----|-----|-------|-------|-------|
| A (baseline) | 3.5 | 1.0 | `LarryElmoreTest_CFG3.5_Shift1_1–4.jpg` | Stock-ish settings |
| B | 2.5 | 0.86 | `LarryElmoreTest_CFG2.5_Shift0.86_1–4.jpg` | Lower CFG + lower shift |
| C | 2.0 | 0.86 | `LarryElmoreTest_CFG2_Shift0.86_1–4.jpg` | Lowest CFG in this test + low shift |
| D | 2.0 | 1.0 | `LarryElmoreTest_CFG2_Shift1_1–4.jpg` | Low CFG, stock shift |
| E | 2.6 | 1.0 | `LarryElmoreTest_CFG2.6_Shift1_1–4.jpg` | Intended as ~2.5 / Shift 1; landed at 2.6 |
| F (matrix fill) | 3.5 | 0.86 | `LarryElmoreTest_CFG3.5_Shift0.86_1–4.jpg` | Completes high-CFG × low-shift cell |

**Design note:** Runs A–E were a partial factorial. **Run F** fills CFG 3.5 × Shift 0.86 so high-CFG can be compared with Shift 1.0 vs 0.86 at the same guidance. Remaining optional hole: true CFG 2.5 × Shift 1.0 (Run E was 2.6).

---

## Impressions (from notes)

### Run A — CFG 3.5 / Shift 1.0 (baseline)

All four results were **excellent**, with some seed-to-seed variation but **similar composition** and a **similar color palette**. Faces, anatomy, and overall finish stayed strong. This is the “safe polished hero shot” setting for this prompt.

### Lowering Shift (0.86)

Lowering shift **increased variation**, but at a cost to **facial structure** and **character composition**. That tradeoff is acceptable for concept exploration: useful when you want less-polished, more divergent options on purpose.

### Lowering CFG

Lowering CFG **independently** increased variation a lot — in **composition**, **character design**, and **color palette**. CFG appears to be the stronger lever for “how different do these four seeds feel from each other?”

### Prompt quality

Test 01 lessons (keep details loose; tune *steering* words):

- **“Intricate”** on clothing → non-Elmore patterning — avoid.
- Story beat: prefer **escape a crashed …** over vague **exit**.

**Follow-up (Test 02 functional):** crash + **vehicle** still failed (car-in-desert, no road; over-the-top guns). Fix was two tokens: **vehicle → spaceship**, drop **detailed** on weapons → four coherent gens. See `LarryElmoreTest_02_PromptMining_Notes.md`.

---

## Visual analysis (additional observations)

These are patterns visible across the exports that go beyond the notes above.

### 1. Vehicle design varies a lot — useful for mining

Even in Run A, the “futuristic vehicle” swings hard between seeds: sleek gull-wing craft, rounded shuttle, yellow/teal bulbous transport, later treaded armor, ribbed organic hulls, etc. That is **as large a source of perceived variation as CFG/Shift**. For this experiment that is a **feature**: deliberate under-specification lets the model reveal what it associates with the Elmore/sci-fi brief. (Lock vehicle identity only if a later test needs that control.)

### 2. Figure-count variation tracks high composition variation (interesting, not a defect)

Crew size does **not** need to stay fixed for this experiment — variation is desirable. Across runs you get different gender mixes and staging. At least one image with **four crew members** appears in the **highest composition-variation** condition. That is a useful finding: when composition opens up, the model may also invent extra figures, which can be a feature for concept exploration rather than a failure to follow “three figures.”

### 3. “On guard” is weakly obeyed

Many images read as **heroic book-cover poses** (standing, looking off-camera) rather than clearly tactical / on-guard. Crouches and aimed weapons appear more often at lower CFG, but readiness is inconsistent. If “on guard” is important, spell out posture (weapons up, scanning, cover near hatch, etc.).

### 4. Finish quality is not only faces — hands, weapons, and edges go first

When polish drops, **hands/weapons and edge blending** (figure into ship / ground) degrade before the whole image “falls apart.” Faces often still look OK while grips and peripheral limbs smear. Good early warning signal when scanning batches.

### 5. Style texture changes with settings

Lower settings often look **sketchier / more cross-hatched / more painterly-noisy**, not just more compositional. Higher CFG + Shift 1 stays cleaner and more “finished illustration.” That texture shift may matter as much as composition for “concept vs. final” use.

### 6. Palette: two attractors, then wider scatter

Run A mostly stays in a coherent **warm desert orange** or **cool purple/magenta alien dusk** family. Lower CFG spreads further (teal-glow tech, copper ships, mixed earth-tone kits). Shift-down batches also wander more in costume color language.

### 7. Negative prompt “No words” is mostly successful, not perfect

One Shift-down sample shows a faint marking / logo-like glyph on the hull. Rare, but worth watching if clean covers matter.

### 8. Run E (CFG 2.6 / Shift 1) sits between A and D

Visually closer to “still quite polished” than the Shift 0.86 runs, with more seed diversity than full 3.5. If you redo at true CFG 2.5 / Shift 1, expect a modest step toward D rather than a big jump — useful mid-point for “more options, still presentable.”

### 9. Run F — CFG 3.5 / Shift 0.86 (matrix fill)

Exported and reviewed. At **high CFG with lowered shift**:

- **Faces / polish stay strong** — closer to Run A than to the low-CFG Shift 0.86 batches (B/C). High guidance appears to protect facial structure even when shift drops.
- **Composition and vehicle variation open up vs Run A** — rear cargo-ramp silver lander, rounded tan hatch shuttle, white organic/bony craft with dual moons, wheeled cyan-accent rover. Same “exit vehicle on alien planet” beat, wider vehicle vocabulary.
- **Costume / cast** still reads as adventuring party with mixed hard/soft gear; less mush than B/C.
- **Takeaway:** Shift 0.86 at CFG 3.5 looks like a strong **concept-exploration** setting when you want more options without giving up cover-level face polish. Supports the earlier idea that CFG and Shift pull different levers (CFG → coherence/polish; Shift → compositional wander).

---

## Working conclusions

| Goal | Suggested direction (from this test) |
|------|--------------------------------------|
| Polished, shareable hero comps | CFG ~3.5, Shift 1.0 |
| More concept variation, still polished | CFG ~3.5, Shift ~0.86 (Run F) |
| More concept variation, still readable | Lower CFG first (toward ~2.0–2.6), keep Shift 1.0 |
| Maximum exploratory / less finished | Lower Shift (~0.86) **and** low CFG — accept face/composition softness |
| Next test priority | Prompt rewrite with more consistent Elmore sci-fi elements; optional true CFG 2.5 × Shift 1.0 |

---

## Next test ideas

1. **Matrix** — CFG 3.5 × Shift 0.86 **done (Run F)**. Optional: redo Run E at true CFG 2.5 × Shift 1.0.
2. **Prompt rewrite (later)** — more consistent Elmore sci-fi visual elements (see `research/LarryElmore_Style_Analysis.md`). How much “Larry Elmore” in the prompt alone carries style is part of what this experiment is testing — not a settled conclusion from Test 01.
3. **Matched seeds across batches** — next controlled test should still use **four random seeds**, but **reuse that same seed set in every CFG/Shift batch** so parameter effects are not confounded with seed luck. **Draw Things makes this awkward to do by hand** — flag for when test automation starts.
4. **Score rubric** — e.g. face coherence, composition/variation range, vehicle diversity, palette cohesion, “on guard” clarity, Elmore-likeness — so later tests compare cleanly. Cast/crew-count stability is **not** a success criterion here.

---

## File index

```
exports/LarryElmoreTest_CFG_Shift/
  LarryElmoreTest_CFG3.5_Shift1_{1-4}.jpg
  LarryElmoreTest_CFG3.5_Shift0.86_{1-4}.jpg
  LarryElmoreTest_CFG2.5_Shift0.86_{1-4}.jpg
  LarryElmoreTest_CFG2_Shift0.86_{1-4}.jpg
  LarryElmoreTest_CFG2_Shift1_{1-4}.jpg
  LarryElmoreTest_CFG2.6_Shift1_{1-4}.jpg
```
