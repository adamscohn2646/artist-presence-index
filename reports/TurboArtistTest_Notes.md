# Turbo Artist Presence Index — first pass

**Project:** `TurboArtistTest`  
**Exports:** `exports/TurboArtistTest/`  
**Model:** `krea_2_turbo_i8x.ckpt` + textfusion refusal LoRA  
**Seed:** `4503641289972061` (same as SingleSeed) · CFG field6 **1.0**  
**Prompt form:** `{Artist} {Style}` — this run’s Style = `Science Fiction Illustration`  
**Baseline:** Style alone (no artist name), same seed

**Genre suite (planned):** each Style is its own index batch — same artist roster, same seed/settings, new baseline.

| Style tag | Baseline |
|-----------|----------|
| Science Fiction Illustration | *(this run)* |
| black and white science fiction illustration | next |
| Fantasy illustration | next |

---

## Roster (10 images)

| # | File | Prompt |
|---|------|--------|
| 01 | `01_LarryElmore__name_on.jpg` | Larry Elmore … |
| 02 | `02_baselineA__…` | Science Fiction Illustration |
| 03 | `03_KeithParkinson__name_on.jpg` | Keith Parkinson … |
| 04 | `04_JeffEasley__name_on.jpg` | Jeff Easley … |
| 05 | `05_baselineB__…` | Science Fiction Illustration (≈identical to A) |
| 06 | `06_ClydeCaldwell__name_on.jpg` | Clyde Caldwell … |
| 07 | `07_DavidDeitrick__name_on.jpg` | David Deitrick … |
| 08 | `08_ChrisFoss__name_on.jpg` | Chris Foss … |
| 09 | `09_DavidTrampier__name_on.jpg` | David Trampier … |
| 10 | `10_FrankFrazetta__name_on.jpg` | Frank Frazetta … |

Text-editor stubs still in DB (not used as gens): `Clyde  Science Fiction Illustration`, `Chriss Science Fiction Illustration`.

---

## Objective Δ vs baseline A

`Δ = 0.5*(1−SSIM) + 0.5*clip(MAD/0.25, 0, 1)`

| Rank | Artist | Δ≈ | 1−SSIM | MAD |
|------|--------|----|--------|-----|
| 1 | Elmore | 0.883 | 0.767 | 0.250 |
| 2 | Foss | 0.856 | 0.712 | 0.253 |
| 3 | Caldwell | 0.824 | 0.678 | 0.242 |
| 4 | **Frazetta** | **0.707** | 0.569 | 0.211 |
| 5 | Easley | 0.704 | 0.574 | 0.208 |
| 6 | Deitrick | 0.679 | 0.511 | 0.212 |
| 7 | **Trampier** | **0.655** | 0.481 | 0.207 |
| 8 | Parkinson | 0.637 | 0.496 | 0.195 |

---

## Subjective (quick)

- **Elmore — strong knife:** leaves the baseline ship/desert basin for a figure-forward cover (armed heroine). Recognizable pull.
- **Parkinson — weakest:** stays in desert/ship takeoff grammar near baseline; name moves paint, not identity. Matches Raw SingleSeed.
- **Foss / Caldwell — high Δ, ship redesign:** hard mechanical rewrite of the baseline craft; Foss especially “paperback hardware.”
- **Easley — mid:** still ship-led; less basin escape than Elmore/Foss.
- **Frazetta — mid-high Δ:** stays ship/desert but paint mass + aggressive craft + fake signature cue; not a sword-and-sorcery figure lock on this genre baseline.
- **Deitrick / Trampier — mid-low on this Style:** both go color comic/armor figure, not ink-line. Expect the B&W Style batch to re-rank them if their priors are ink-line.
- **Frazetta — mid on SF Style:** ship/desert + painterly mass; Fantasy Style batch is the fairer Frazetta knife test.

Keep the accidental cool frame; baseline B is a harmless duplicate.
