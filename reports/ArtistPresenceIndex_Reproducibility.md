# Artist Presence Index — reproducibility findings

**Date:** 2026-11-28  
**Projects compared:** CLI batches in `exports/ArtistPresenceIndex/` vs app `Verification.sqlite3` vs original `TurboArtistTest.sqlite3`

## What the app actually used (Turbo)

| Knob | Value | Evidence |
|------|-------|----------|
| Model | `krea_2_turbo_i8x.ckpt` | tensorhistory f8 |
| CFG | **1.0** | f6 |
| Shift | **3.0** | f66 on TurboArtistTest + Verification #1; Turbo default |
| Steps | 8 | f5 |
| Seed | **4503641289972061** (full i64) | f4 |
| LoRA | `krea2_textfusion_refusal_reduction_lora_f16.ckpt` | field30 |
| LoRA weight | **≈1.56** | field30 table field1 |
| Size | 1024×576 | thumbs |
| Prompts | Exact Title Case, **no** trailing period | e.g. `Larry Elmore Black and White Fantasy Illustration` |

## What the CLI batches wrongly used

| Knob | CLI batch value | Problem |
|------|-----------------|---------|
| Shift | **1.0** (pinned) | Should have been **3.0** |
| LoRA weight | **1.0** | App stores **≈1.56** |
| Seed | **3007895901** (UInt32) | App uses full i64; CLI `--seed` is UInt32-only. Lower 32 bits of the i64, **not** the same RNG state as the app |

So app Verification gens **cannot** pixel-match the CLI Style batches. That is expected given the three mismatches above — not proof that seeds are “random.”

## Verification project (your tests)

Same prompt + same recorded seed still differed when **settings drifted**:

| Pair | MAD | Cause |
|------|-----|-------|
| Baseline #1 vs #2/#7 | ~0.15 | #1 has **Shift f66=3.0**; #2/#7 have **f66 absent** |
| Baseline #2 vs #7 | ~0.0001 | Same settings → effectively identical (JPEG thumb noise) |
| Jeff Easley #5 vs #6 | ~0.19 | #6 LoRA table **missing weight field**; #5 has weight 1.56 |

When Shift + LoRA weight match, the app **is** seed-deterministic. The “too much variation” was settings, not a broken seed.

## Prompt hygiene

CLI prompts had **no** extra characters or periods. Form was exactly `{Artist} {Style}` / `{Style}` with the Style strings from `settings.json`. No trailing space/period in manifests.

## Locked settings going forward

Updated `scripts/artist_presence/settings.json`:

- `cfg`: 1.0  
- `shift`: **3.0**  
- `lora_weight`: **1.56**  
- `steps`: 8  
- seed: prefer app full i64 when generating in Draw Things; for CLI, document UInt32 limit until config-json seed is verified

**Action:** Style batches need a **full re-generate** under Shift 3 + LoRA 1.56 before comparing to app Verification.
