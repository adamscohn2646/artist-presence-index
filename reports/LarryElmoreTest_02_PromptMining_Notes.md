# Larry Elmore Test 02 — Prompt Mining Notes (Functional Test)

**Date:** 2026-11-26  
**Draw Things project:** `ElmoreExperiment2`  
**Settings:** CFG **3.5** / Shift **1.0**, Steps **52**, 4 gens per prompt  
**Model:** `krea_2_raw` + `krea2_textfusion_refusal_reduction_lora`  
**Exports:** `exports/ElmoreExperiment2/`  
**Goal:** Mine variation on an Elmore sci-fi theme via a deliberately underdeveloped prompt — tune *steering words*, not technical lock-down.

---

## Method reminder

Variation is desirable. Details (exact ship type, cast, costume pattern) stay loose on purpose so the generator reveals what it associates with “Larry Elmore” + adjacent sci-fi. Word choice still matters: a few tokens can flip thematic coherence without adding specificity.

---

## Batch A — `vehicle` prompt (thematically incoherent)

**Files:** `ElmoreExp2_vehicle_CFG3.5_Shift1_{1–4}.jpg`

```text
Larry Elmore science fiction illustration. Three figures escape a crashed vehicle on a harsh alien planet with strange, detailed terrain. They are in different poses, all on guard and ready for danger. Bright-colored futuristic clothing with many small details, wielding varied weapons of complex, detailed construction.
```

### Results

- **Weird / thematically incoherent.**
- **Vehicle confusion:** craft reads as a **car / van / rover** crashed in desert sand — **no road** — so world-logic breaks. “Vehicle” pulls terrestrial priors harder than “alien planet” can override.
- **Weapons over the top:** busy, mosaic/greeble guns; “**detailed**” stacked on “complex construction” amplifies this.
- **Clothing:** bright but often covered in noisy micro-pattern / pointillist detail (not clean Elmore fabric/leather language).
- **Characters:** a bit odd overall; a few standouts.

### Takeaway

Clearer story beat (**escape a crashed …**) is not enough if the craft noun is too generic. **Vehicle** is a weak/ambiguous class word for this mining brief.

---

## Batch B — two-token fix → coherent batch

**Files:** `ElmoreExp2_spaceship_CFG3.5_Shift1_{1–4}.jpg`

**Edits vs A:**

1. `vehicle` → **`spaceship`**
2. Dropped **`detailed`** from weapons (`complex, detailed construction` → **`complex construction`**)
3. Also: `Bright-colored` → **`Bright`** (minor)

```text
Larry Elmore science fiction illustration. Three figures escape a crashed spaceship on a harsh alien planet with strange, detailed terrain. They are in different poses, all on guard and ready for danger. Bright futuristic clothing with many small details, wielding varied weapons of complex construction.
```

### Results

- **Four interesting, thematically consistent generations.**
- Craft clearly reads as **spaceship / shuttle** wrecks (angled crash, thrusters, canopy) — alien crash story holds.
- Terrain invents freely (spires, coral/fungal forms, badlands) while staying “harsh alien.”
- Costumes: bright jumpsuits + pouches/straps; more readable than Batch A’s noisy patterning.
- Weapons: still complex/varied, less “glitch mosaic” than A.

### Takeaway

For this model/stack, **spaceship** is a high-leverage genre anchor; **detailed** on weapons was a noise amplifier. Small lexical edits ≫ adding more descriptive clauses.

---

## Side-by-side (what flipped)

| Cue | Batch A | Batch B |
|-----|---------|---------|
| Craft noun | vehicle → car/rover-in-sand | spaceship → shuttle wreck |
| Weapons phrase | complex, **detailed** construction | complex construction |
| World coherence | broken (desert car, no road) | held (SF crash on alien world) |
| Usefulness for mining | low (confused priors) | high (theme-consistent variation) |

---

## Working prompt lexicon (Tests 01–02)

| Prefer | Avoid / watch | Why |
|--------|----------------|-----|
| **spaceship** | **vehicle** | Terrestrial car/crash-without-road priors |
| **escape a crashed …** | vague **exit** only | Stronger story beat |
| **many small details** (clothing) | **intricate** (clothing) | Non-Elmore patterning |
| **futuristic clothing** (neutral) | **bright** (clothing) | Steers Elmore *and* “Back to the Future” / 80s primary-jumpsuit space; showed up more on weaker prompts, still present on Prompt B |
| **complex construction** (weapons) | **detailed** + complex on weapons | Over-the-top / mosaic guns |
| **strange, detailed terrain** | over-specified geology | Invites terrain invention |

### Confirmed: `bright` is a real steering word (Parkinson stock A/B)

**Project:** `ParkinsonExperiment` · **Exports:** `exports/ParkinsonExperiment_BrightAB/`  
**Settings:** CFG **3.5** / Shift **1.0** / Steps **52** · **4+4** gens · name held at `Keith Parkinson` · body identical except one token.

| | With `Bright futuristic clothing…` | Without (`futuristic clothing…`) |
|--|-------------------------------------|-----------------------------------|
| Costume chroma | Primary / candy jumpsuits (blue–red–yellow–purple quilted party suits) | Earthier scavenged / layered tactical (creams, greens, cloaks, muted kits) with accents |
| Light / sky | Flat harsh daylight; pale–yellow “hot” skies | More atmospheric range (haze, golden hour, odd alien sky) |
| Overall read | 80s movie-suit / BTTF-adjacent pull competing with cover-illustration costume language | Closer to Parkinson adventure-illustration wardrobe; still SF crash coherent |

**Takeaway:** Difference is real at batch level — not subtle. Prefer drop **bright** unless deliberately testing chroma.

### Elmore Experiment 3 — no-bright × CFG (stock vs 2.0)

**Project:** `ElmoreExperiment3` · **Exports:** `exports/ElmoreExperiment3_NoBright_CFG/`  
**Prompt:** Elmore Prompt B with **`Bright` dropped** (`Futuristic clothing with many small details…`) · Shift **1.0** · Steps **52** · **4+4**

| | CFG **3.5** (stock) | CFG **2.0** |
|--|---------------------|-------------|
| Wardrobe | Cleaner heroic / quilted teal–blue jackets; still some punchy costume chroma | Earthier leather/canvas/scavenger kits; less jumpsuit energy |
| Surface | Solid Elmore cover read, tighter/cleaner | Stronger hand-drawn / colored-pencil hatch; less “plastic” |
| Variation | Coherent party-cover staging | Wider mood (night, thick orange air, odd terrain creatures) while theme holds |

**Verdict:** Dropping **bright** helps; **CFG 2.0** on that body looks *better* for Elmore mining — more illustration texture, less glam-poster lock. Prefer **no-bright + CFG 2.0** as the working baseline going forward (Shift 1 still fine for this pass).

---

## Next steps

- [x] Export both batches from `ElmoreExperiment2`
- [ ] Optional: matched-seed A/B (`vehicle` vs `spaceship`) when automation allows
- [ ] Optional: CFG/Shift sweep on **Batch B prompt** (coherent lexical baseline)
- [ ] Keep mining with minimal (1–2 token) edits; log here

---

## Canonical Prompt B′ (lexical baseline — keep for controls)

**Settings lean:** CFG **2.0** / Shift **1.0** (Exp3) — better illustration read than stock 3.5 on this body.

```text
Larry Elmore science fiction illustration. Three figures escape a crashed spaceship on a harsh alien planet with strange, detailed terrain. They are in different poses, all on guard and ready for danger. Futuristic clothing with many small details, wielding varied weapons of complex construction.
```

*(Prompt B with `Bright` kept is retained only as the historical Exp2 baseline / bright A/B control.)*

---

## Best practice — style-rewritten mining prompts (next)

**Finding:** Artist name alone is a **partial** knife. Shared crash-brief grammar dominates. Better practice: keep the name, but **rewrite the body from each artist’s trait checklist** — still under-specified (no ship class, cast list, or costume recipe), so variation stays mineable.

**Settings lean:** CFG **~2.0**, Shift **1.0** (or 0.86 for variation). Avoid `bright` / `intricate` / stacked `detailed` on weapons unless testing those knives.

### Elmore-steered (party cover + sculptural wreck)

Traits encoded loosely: whole-scene beat, triad staging, ornate-practical costume density, clear local color without the word *bright*, readable sculptural ship.

```text
Larry Elmore science fiction illustration. Three distinct adventurers escape a crashed spaceship on an alien world, staged like a book cover — clear lead figure, supporting cast, wreck as mass behind them. Readable sculptural ship silhouette with panel detail. Strange terrain and sky that still feel like a full painted place. Soft cover lighting, saturated local color on costumes with pouches, straps, and mixed hard and soft materials. Varied weapons of complex construction. On guard, ready for danger.
```

### Parkinson-steered (place + atmosphere + monumental hardware)

**Working prompt (user-tightened — early results good):**

```text
Keith Parkinson science fiction illustration. Three figures escape a giant wreck of a recently crashed spaceship onto the surface of a vast alien world. They are in different poses, all on guard and ready for danger. Fantastic clothing and weapons
```

**Why this works vs the long checklist draft / Prompt B′:**  
- **`giant wreck` + `vast alien world`** carries Parkinson place/scale without spelling out haze, low angle, or muted palette — conditioner + name pull those.  
- **`recently crashed`** keeps the story beat sharp.  
- **`Fantastic clothing and weapons`** stays under-specified (no `bright` / `detailed` / `futuristic` stack) so wardrobe and gear invent inside the Parkinson basin.  
- Shorter body = less competing grammar; more room for the name prior.

**Earlier long draft (retired — over-specified):** low camera / heat haze / muted earth / one accent / travel-worn… — useful as a trait checklist, weaker as a mining prompt.

**How to use:** Run as its own mining line (4 gens), CFG ~2.0. Optional hard test later: same body under `Larry Elmore` to see how much the wreck/vast-world body vs the name carries.
