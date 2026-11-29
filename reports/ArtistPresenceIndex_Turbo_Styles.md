# Artist Presence Index — Turbo Style suite

**Model:** `krea_2_turbo_i8x.ckpt` + textfusion refusal LoRA  
**Seed (u32):** `3007895901` (full `3007895901`)  
**CFG:** 1.0 · **Shift:** 3.0 · **Steps:** 8 · **Size:** 1024×576  
**Prompt form:** `{Artist} {Style}` vs Style-only baseline  

Δ = `0.5*(1−SSIM) + 0.5*clip(MAD/0.25, 0, 1)`

## Science Fiction Illustration

**Exports:** `exports/TurboArtistTest` · baseline `02_baselineA__ScienceFictionIllustration.jpg`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Larry Elmore | 0.912 | 0.824 | 0.250 |
| 2 | Chris Foss | 0.874 | 0.748 | 0.253 |
| 3 | Clyde Caldwell | 0.845 | 0.722 | 0.242 |
| 4 | Jeff Easley | 0.717 | 0.601 | 0.208 |
| 5 | Frank Frazetta | 0.705 | 0.564 | 0.211 |
| 6 | David Deitrick | 0.684 | 0.521 | 0.212 |
| 7 | David Trampier | 0.659 | 0.488 | 0.207 |
| 8 | Keith Parkinson | 0.647 | 0.515 | 0.195 |

## Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fantasy_illustration` · baseline `00_baseline__FantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Clyde Caldwell | 0.914 | 0.827 | 0.261 |
| 2 | Frank Frazetta | 0.894 | 0.789 | 0.272 |
| 3 | Chris Foss | 0.872 | 0.745 | 0.262 |
| 4 | David Deitrick | 0.800 | 0.619 | 0.245 |
| 5 | David Trampier | 0.757 | 0.629 | 0.221 |
| 6 | Keith Parkinson | 0.716 | 0.536 | 0.224 |
| 7 | Jeff Easley | 0.703 | 0.531 | 0.219 |
| 8 | Larry Elmore | 0.652 | 0.516 | 0.197 |

## Fantasy Illustration, Black and White line art

**Exports:** `exports/ArtistPresenceIndex/fantasy_illustration_bw_line_art` · baseline `00_baseline__FantasyIllustrationBlackandWhitelineart.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 0.943 | 0.886 | 0.253 |
| 2 | David Deitrick | 0.917 | 0.834 | 0.271 |
| 3 | Frank Frazetta | 0.913 | 0.825 | 0.271 |
| 4 | Chris Foss | 0.905 | 0.810 | 0.261 |
| 5 | David Trampier | 0.896 | 0.793 | 0.251 |
| 6 | Clyde Caldwell | 0.863 | 0.725 | 0.251 |
| 7 | Jeff Easley | 0.855 | 0.738 | 0.243 |
| 8 | Larry Elmore | 0.702 | 0.582 | 0.205 |

## Science Fiction Illustration, Black and White line art

**Exports:** `exports/ArtistPresenceIndex/science_fiction_illustration_bw_line_art` · baseline `00_baseline__ScienceFictionIllustrationBlackandWhitelineart.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 0.998 | 0.997 | 0.323 |
| 2 | Frank Frazetta | 0.962 | 0.923 | 0.299 |
| 3 | David Trampier | 0.951 | 0.901 | 0.315 |
| 4 | Larry Elmore | 0.938 | 0.876 | 0.315 |
| 5 | David Deitrick | 0.903 | 0.807 | 0.320 |
| 6 | Clyde Caldwell | 0.874 | 0.748 | 0.308 |
| 7 | Jeff Easley | 0.846 | 0.693 | 0.279 |
| 8 | Chris Foss | 0.661 | 0.468 | 0.214 |

## Pulp Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/pulp_fantasy_illustration` · baseline `00_baseline__PulpFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.868 | 0.736 | 0.275 |
| 2 | Keith Parkinson | 0.867 | 0.734 | 0.358 |
| 3 | Chris Foss | 0.861 | 0.722 | 0.272 |
| 4 | Larry Elmore | 0.781 | 0.614 | 0.237 |
| 5 | Clyde Caldwell | 0.765 | 0.531 | 0.260 |
| 6 | David Trampier | 0.652 | 0.471 | 0.208 |
| 7 | David Deitrick | 0.630 | 0.446 | 0.203 |
| 8 | Jeff Easley | 0.552 | 0.383 | 0.180 |

## Dark Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dark_fantasy_illustration` · baseline `00_baseline__DarkFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Larry Elmore | 0.742 | 0.965 | 0.130 |
| 2 | David Trampier | 0.383 | 0.341 | 0.106 |
| 3 | Frank Frazetta | 0.378 | 0.344 | 0.103 |
| 4 | Keith Parkinson | 0.375 | 0.361 | 0.097 |
| 5 | Jeff Easley | 0.366 | 0.342 | 0.098 |
| 6 | David Deitrick | 0.357 | 0.330 | 0.096 |
| 7 | Clyde Caldwell | 0.259 | 0.223 | 0.074 |
| 8 | Chris Foss | 0.258 | 0.252 | 0.066 |

## High Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/high_fantasy_illustration` · baseline `00_baseline__HighFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Chris Foss | 0.924 | 0.849 | 0.271 |
| 2 | Frank Frazetta | 0.780 | 0.655 | 0.226 |
| 3 | Jeff Easley | 0.764 | 0.592 | 0.234 |
| 4 | Larry Elmore | 0.727 | 0.601 | 0.213 |
| 5 | David Trampier | 0.689 | 0.523 | 0.214 |
| 6 | Clyde Caldwell | 0.643 | 0.511 | 0.194 |
| 7 | David Deitrick | 0.638 | 0.493 | 0.196 |
| 8 | Keith Parkinson | 0.478 | 0.335 | 0.155 |

## Fairytale Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairytale_fantasy_illustration` · baseline `00_baseline__FairytaleFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 0.882 | 0.763 | 0.258 |
| 2 | Frank Frazetta | 0.768 | 0.569 | 0.242 |
| 3 | Chris Foss | 0.766 | 0.568 | 0.241 |
| 4 | David Trampier | 0.742 | 0.580 | 0.226 |
| 5 | David Deitrick | 0.730 | 0.576 | 0.221 |
| 6 | Clyde Caldwell | 0.654 | 0.442 | 0.217 |
| 7 | Jeff Easley | 0.563 | 0.383 | 0.186 |
| 8 | Larry Elmore | 0.511 | 0.346 | 0.169 |

## Fairy Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairy_fantasy_illustration` · baseline `00_baseline__FairyFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Clyde Caldwell | 0.819 | 0.732 | 0.226 |
| 2 | Frank Frazetta | 0.698 | 0.576 | 0.205 |
| 3 | Jeff Easley | 0.559 | 0.422 | 0.174 |
| 4 | Keith Parkinson | 0.513 | 0.366 | 0.165 |
| 5 | Chris Foss | 0.458 | 0.327 | 0.147 |
| 6 | David Deitrick | 0.408 | 0.283 | 0.133 |
| 7 | David Trampier | 0.386 | 0.259 | 0.128 |
| 8 | Larry Elmore | 0.360 | 0.240 | 0.120 |

## Dragon Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dragon_fantasy_illustration` · baseline `00_baseline__DragonFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Jeff Easley | 0.975 | 0.951 | 0.425 |
| 2 | David Deitrick | 0.974 | 0.947 | 0.419 |
| 3 | David Trampier | 0.971 | 0.941 | 0.428 |
| 4 | Larry Elmore | 0.969 | 0.938 | 0.426 |
| 5 | Clyde Caldwell | 0.956 | 0.913 | 0.393 |
| 6 | Frank Frazetta | 0.799 | 0.693 | 0.226 |
| 7 | Keith Parkinson | 0.600 | 0.443 | 0.189 |
| 8 | Chris Foss | 0.315 | 0.197 | 0.108 |

## Heroic Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/heroic_fantasy_illustration` · baseline `00_baseline__HeroicFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.832 | 0.722 | 0.235 |
| 2 | Chris Foss | 0.754 | 0.685 | 0.206 |
| 3 | Clyde Caldwell | 0.754 | 0.696 | 0.203 |
| 4 | Keith Parkinson | 0.665 | 0.585 | 0.186 |
| 5 | Jeff Easley | 0.594 | 0.512 | 0.169 |
| 6 | David Trampier | 0.588 | 0.496 | 0.170 |
| 7 | Larry Elmore | 0.552 | 0.466 | 0.159 |
| 8 | David Deitrick | 0.383 | 0.308 | 0.115 |

## Medieval Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/medieval_fantasy_illustration` · baseline `00_baseline__MedievalFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 0.942 | 0.883 | 0.266 |
| 2 | Larry Elmore | 0.909 | 0.822 | 0.249 |
| 3 | David Deitrick | 0.899 | 0.798 | 0.253 |
| 4 | Jeff Easley | 0.898 | 0.807 | 0.247 |
| 5 | David Trampier | 0.843 | 0.742 | 0.236 |
| 6 | Frank Frazetta | 0.796 | 0.684 | 0.227 |
| 7 | Clyde Caldwell | 0.766 | 0.692 | 0.210 |
| 8 | Chris Foss | 0.689 | 0.588 | 0.198 |

## Mythic Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/mythic_fantasy_illustration` · baseline `00_baseline__MythicFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.882 | 0.806 | 0.239 |
| 2 | Clyde Caldwell | 0.740 | 0.670 | 0.203 |
| 3 | Chris Foss | 0.720 | 0.620 | 0.205 |
| 4 | David Trampier | 0.668 | 0.550 | 0.196 |
| 5 | Jeff Easley | 0.617 | 0.481 | 0.188 |
| 6 | Keith Parkinson | 0.484 | 0.336 | 0.158 |
| 7 | David Deitrick | 0.449 | 0.309 | 0.147 |
| 8 | Larry Elmore | 0.414 | 0.282 | 0.136 |

## Cross-Style top knives

| Style | #1 | #2 | #3 | Weakest |
|-------|----|----|----|---------|
| Science Fiction Illustration | Larry Elmore (0.912) | Chris Foss (0.874) | Clyde Caldwell (0.845) | Keith Parkinson (0.647) |
| Fantasy Illustration | Clyde Caldwell (0.914) | Frank Frazetta (0.894) | Chris Foss (0.872) | Larry Elmore (0.652) |
| Fantasy Illustration, Black and White line art | Keith Parkinson (0.943) | David Deitrick (0.917) | Frank Frazetta (0.913) | Larry Elmore (0.702) |
| Science Fiction Illustration, Black and White line art | Keith Parkinson (0.998) | Frank Frazetta (0.962) | David Trampier (0.951) | Chris Foss (0.661) |
| Pulp Fantasy Illustration | Frank Frazetta (0.868) | Keith Parkinson (0.867) | Chris Foss (0.861) | Jeff Easley (0.552) |
| Dark Fantasy Illustration | Larry Elmore (0.742) | David Trampier (0.383) | Frank Frazetta (0.378) | Chris Foss (0.258) |
| High Fantasy Illustration | Chris Foss (0.924) | Frank Frazetta (0.780) | Jeff Easley (0.764) | Keith Parkinson (0.478) |
| Fairytale Fantasy Illustration | Keith Parkinson (0.882) | Frank Frazetta (0.768) | Chris Foss (0.766) | Larry Elmore (0.511) |
| Fairy Fantasy Illustration | Clyde Caldwell (0.819) | Frank Frazetta (0.698) | Jeff Easley (0.559) | Larry Elmore (0.360) |
| Dragon Fantasy Illustration | Jeff Easley (0.975) | David Deitrick (0.974) | David Trampier (0.971) | Chris Foss (0.315) |
| Heroic Fantasy Illustration | Frank Frazetta (0.832) | Chris Foss (0.754) | Clyde Caldwell (0.754) | David Deitrick (0.383) |
| Medieval Fantasy Illustration | Keith Parkinson (0.942) | Larry Elmore (0.909) | David Deitrick (0.899) | Chris Foss (0.689) |
| Mythic Fantasy Illustration | Frank Frazetta (0.882) | Clyde Caldwell (0.740) | Chris Foss (0.720) | Larry Elmore (0.414) |

