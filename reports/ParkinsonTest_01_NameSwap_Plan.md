# Parkinson Test 01 — Artist-Name Swap (vs Elmore Prompt B)

**Date planned:** 2026-11-27  
**Question:** Is the artist name a useful **embedding-space knife** in this model/stack?  
**Method:** Hold everything constant; change **only** `Larry Elmore` → `Keith Parkinson`.

---

## Hypothesis

If “Keith Parkinson” is a strong, distinct prior (vs Elmore), the same sci-fi crash brief should shift toward Parkinson-like traits documented in `research/KeithParkinson_Style_Analysis.md`:

| Expected shift (vs Elmore Prompt B batch) | Parkinson cue |
|---------------------------------------------|---------------|
| **Wider vistas / more landscape weight** | Place as co-star; huge sky; figures smaller in frame |
| **More atmospheric effects** | Fog, mist, heat haze, dust, rim light, soft depth |
| **Different color key** | More muted / environmental washes + one accent (less primary jumpsuit chroma) |
| **Different technical surface** | Weathered metal, grit, tactile terrain — not necessarily “better,” but *heavier / more textured* |
| **Compositional mood** | More cinematic distance or quiet menace; less bright party-cover glamour |

**Falsification / weak knife:** If results look like near-duplicates of the Elmore spaceship batch (same staging, palette, atmosphere), the name token is weak relative to the rest of the prompt for this model — still a useful finding.

---

## Controls

| Factor | Value |
|--------|--------|
| Prompt body | Identical to Elmore Experiment 2 **Prompt B** (spaceship), name only swapped |
| CFG / Shift | **3.5 / 1.0** (same functional-test defaults) |
| Steps / size / model / LoRA | Match ElmoreExperiment2 |
| Images | **4** per artist name |
| Seeds | Ideal: **same four seeds** as Elmore Exp2 spaceship batch (hard in Draw Things by hand — note for automation). If not matched, treat as “same settings, different seeds” and judge at **batch** level. |

---

## Prompts

### Elmore (baseline already run — Exp2 Batch B)

```text
Larry Elmore science fiction illustration. Three figures escape a crashed spaceship on a harsh alien planet with strange, detailed terrain. They are in different poses, all on guard and ready for danger. Bright futuristic clothing with many small details, wielding varied weapons of complex construction.
```

### Parkinson (this test)

```text
Keith Parkinson science fiction illustration. Three figures escape a crashed spaceship on a harsh alien planet with strange, detailed terrain. They are in different poses, all on guard and ready for danger. Bright futuristic clothing with many small details, wielding varied weapons of complex construction.
```

---

## Caveats (so we don’t over-claim)

1. **Prompt body is Elmore-tuned** (`Bright futuristic clothing…`). That may partially override a Parkinson prior — and **bright** also pulls a generic 80s / “Back to the Future” jumpsuit prior seen in the Elmore runs. A strong name knife still shows through; a weak one gets drowned — both outcomes teach something. Optional cleaner A/B later: drop **bright** on *both* artist names so the body is less Elmore/BTTF-steering.
2. **“Better technical details”** is evaluative. Score instead: weathered hardware, terrain texture, atmospheric depth, scale of vista — not a quality contest with Elmore.
3. This brief won’t summon Parkinson’s fantasy specialties (dragons, gothic undead). Expect deltas **inside** the crash/escape genre.
4. Unmatched seeds add noise; look for **batch-level** pattern shifts, not 1:1 image pairs (unless seeds are matched later).

---

## Scoring checklist (batch-level)

Mark vs Elmore at matched body when possible (prefer **no-bright** comparisons; bright drowns the name):

- [x] Wider / deeper landscape read? — **partial** (more at CFG≤2.5 / Shift 0.86)
- [x] Clear atmospheric effects (haze/fog/dust/rim)? — **yes** (dusty/hazy more often than Elmore party-cover)
- [x] Palette shift (muted env vs bright primaries)? — **yes once bright dropped**; with bright, primaries win anyway
- [x] Ship/gear surfaces more weathered / tactile? — **partial** (grit present; not a night-and-day delta vs Elmore B′)
- [x] Staging shift (figures smaller, more cinematic)? — **partial / weak** (trio+wreck grammar still dominates)
- [x] Overall: **strong knife** / **partial** / **weak**? → **partial**

---

## Results — run complete (2026-11-27)

**Project:** `ParkinsonExperiment`  
**Exports:** `exports/ParkinsonExperiment/` (28 images)  
**Prompt body (after bright side-study):** B′ — `Futuristic clothing…` (no `Bright`), name = `Keith Parkinson`  
**Model stack:** same as Elmore runs (`krea_2_raw` + refusal text-fusion LoRA)

### Matrix inventory

| Lineage | Prompt | CFG | Shift | n |
|---------|--------|-----|-------|---|
| L0 | **bright** | 3.5 | 1.0 | 4 |
| L1 | nobright | 3.5 | 1.0 | 4 |
| L2 | nobright | 2.5 | 1.0 | 4 |
| L3 | nobright | 2.0 | 1.0 | 4 |
| L4 | nobright | 2.0 | 0.86 | 4 |
| L5 | nobright | 2.5 | 0.86 | 4 |
| L6 | nobright | 3.5 | 0.86 | 4 |

### 1) `bright` knife (already logged)

Confirmed real. With `Bright` → primary quilted jumpsuits / hot yellow skies / BTTF-adjacent costume energy. Without → earthier scavenger kits, muted chroma. **Bigger than the artist-name knife** on this brief.

### 2) Artist-name knife (Parkinson vs Elmore)

Compared Parkinson nobright batches especially to `ElmoreExperiment3` nobright CFG 2.0 and Exp2 bright spaceship.

- Shared spine (both names): trio escape + wreck + hatch/stipple illustration texture + alien desert. The **scene grammar of the prompt body** dominates.
- Parkinson-leaning deltas (batch-level, clearest at **nobright + CFG 2.0**): more haze/dust, greener/sickly or ochre atmospheres, scavenger grit, place/terrain competing harder with the figures, less glam party-cover lock than Elmore stock-bright runs.
- Not a strong knife: you would not always blind-ID “Parkinson” vs “Elmore” from a single image on this crash brief. Name moves the **mood basin**; body + `bright` + CFG decide most of the costume/chroma story.

**Verdict: partial knife.** Useful, not decisive. Soften body further (or Parkinson-leaning atmosphere tokens) if you want a stronger name test.

### 3) CFG × Shift on Parkinson (nobright)

Mirrors Elmore Test 01 / Exp3 patterns:

| Knob | Effect on Parkinson B′ |
|------|-------------------------|
| **CFG 3.5** | Tighter heroic staging; punchier costumes; occasional glam/BTTF face bleed even without `bright` |
| **CFG 2.5** | Middle ground; some extreme rim/glow + dense texture |
| **CFG 2.0** | Best illustration read — muted, hatched, atmospheric; theme still holds |
| **Shift 0.86** | More compositional/mood variation (wider desert, odd wreck angles, atmospheric quirks); some structure softness — fine for concept mining |

**Working lean for Parkinson mining:** same as Elmore — **nobright + CFG ~2.0**, Shift 1 for polish or 0.86 for variation.

### Comparable Elmore refs

- Bright name-swap control: Exp2 spaceship CFG 3.5 / Shift 1  
- Cleaner name compare: `exports/ElmoreExperiment3_NoBright_CFG/` CFG 2.0 vs `ParkinsonExp_nobright_CFG2_Shift1_*`

---

## Optional follow-ups (later)

- Matched-seed automation for true 1:1 pairs.
- Reverse test: Parkinson-leaning body (haze/vista/weathered) with **Elmore** name — prompt vs name.
- Drop more Elmore-tuned body tokens beyond `bright` and re-score the name knife.

### Best practice adopted

Rework the prompt body from each artist’s style checklist rather than name-swap on an Elmore-tuned brief. Drafts in `LarryElmoreTest_02_PromptMining_Notes.md`.

**Parkinson working prompt (tightened, early results good):**

```text
Keith Parkinson science fiction illustration. Three figures escape a giant wreck of a recently crashed spaceship onto the surface of a vast alien world. They are in different poses, all on guard and ready for danger. Fantastic clothing and weapons
```
