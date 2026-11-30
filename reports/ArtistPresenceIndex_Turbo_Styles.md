# Artist Presence Index — Turbo Style suite

**Model:** `krea_2_turbo_i8x.ckpt` + textfusion refusal LoRA  
**Seed (u32):** `3007895901` (full `3007895901`)  
**CFG:** 1.0 · **Shift:** 3.0 · **Steps:** 8 · **Size:** 1024×576  
**Prompt form:** `{Style} by {Artist}` vs Style-only baseline  

Δ = `0.5*(1−SSIM) + 0.5*clip(MAD/0.25, 0, 1)`

## Science Fiction Illustration

**Exports:** `exports/ArtistPresenceIndex/science_fiction_illustration` · baseline `00_baseline__ScienceFictionIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 0.726 | 0.613 | 0.209 |
| 2 | Frank Frazetta | 0.724 | 0.575 | 0.218 |
| 3 | Ed Emshwiller | 0.723 | 0.606 | 0.210 |
| 4 | Keith Parkinson | 0.718 | 0.587 | 0.212 |
| 5 | Larry Elmore | 0.700 | 0.575 | 0.206 |
| 6 | Greg Hildebrandt | 0.681 | 0.499 | 0.216 |
| 7 | Jeff Easley | 0.661 | 0.522 | 0.200 |
| 8 | David Trampier | 0.621 | 0.458 | 0.196 |
| 9 | Clyde Caldwell | 0.584 | 0.447 | 0.180 |
| 10 | Paul Lehr | 0.562 | 0.435 | 0.172 |
| 11 | Barbara Remington | 0.519 | 0.372 | 0.167 |
| 12 | David Deitrick | 0.500 | 0.349 | 0.163 |
| 13 | Jack Gaughan | 0.477 | 0.310 | 0.161 |
| 14 | John Schoenherr | 0.473 | 0.327 | 0.155 |
| 15 | Richard Powers | 0.472 | 0.318 | 0.157 |
| 16 | Chris Foss | 0.464 | 0.336 | 0.148 |

## Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fantasy_illustration` · baseline `00_baseline__FantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.947 | 0.893 | 0.291 |
| 2 | Paul Lehr | 0.905 | 0.810 | 0.282 |
| 3 | Jack Gaughan | 0.903 | 0.806 | 0.283 |
| 4 | John Schoenherr | 0.900 | 0.799 | 0.270 |
| 5 | Keith Parkinson | 0.890 | 0.780 | 0.280 |
| 6 | David Deitrick | 0.888 | 0.777 | 0.262 |
| 7 | David Trampier | 0.887 | 0.774 | 0.272 |
| 8 | Jeff Easley | 0.882 | 0.764 | 0.262 |
| 9 | Frank Kelly Freas | 0.881 | 0.762 | 0.270 |
| 10 | Richard Powers | 0.880 | 0.760 | 0.271 |
| 11 | Greg Hildebrandt | 0.867 | 0.734 | 0.251 |
| 12 | Clyde Caldwell | 0.865 | 0.731 | 0.255 |
| 13 | Chris Foss | 0.865 | 0.730 | 0.264 |
| 14 | Larry Elmore | 0.862 | 0.724 | 0.264 |
| 15 | Ed Emshwiller | 0.813 | 0.651 | 0.244 |
| 16 | Barbara Remington | 0.614 | 0.453 | 0.194 |

## Fantasy Illustration, Black and White line art

**Exports:** `exports/ArtistPresenceIndex/fantasy_illustration_bw_line_art` · baseline `00_baseline__FantasyIllustrationBlackandWhitelineart.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | David Deitrick | 0.992 | 0.984 | 0.363 |
| 2 | Barbara Remington | 0.978 | 0.956 | 0.363 |
| 3 | Jack Gaughan | 0.969 | 0.937 | 0.337 |
| 4 | John Schoenherr | 0.956 | 0.913 | 0.339 |
| 5 | Jeff Easley | 0.956 | 0.912 | 0.340 |
| 6 | Frank Frazetta | 0.943 | 0.887 | 0.308 |
| 7 | Larry Elmore | 0.923 | 0.845 | 0.311 |
| 8 | David Trampier | 0.911 | 0.822 | 0.323 |
| 9 | Keith Parkinson | 0.903 | 0.806 | 0.267 |
| 10 | Richard Powers | 0.878 | 0.756 | 0.266 |
| 11 | Chris Foss | 0.875 | 0.750 | 0.288 |
| 12 | Paul Lehr | 0.865 | 0.731 | 0.266 |
| 13 | Greg Hildebrandt | 0.861 | 0.722 | 0.263 |
| 14 | Frank Kelly Freas | 0.814 | 0.679 | 0.237 |
| 15 | Ed Emshwiller | 0.814 | 0.690 | 0.234 |
| 16 | Clyde Caldwell | 0.759 | 0.614 | 0.226 |

## Science Fiction Illustration, Black and White line art

**Exports:** `exports/ArtistPresenceIndex/science_fiction_illustration_bw_line_art` · baseline `00_baseline__ScienceFictionIllustrationBlackandWhitelineart.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 1.000 | 1.007 | 0.333 |
| 2 | Frank Frazetta | 0.999 | 0.998 | 0.361 |
| 3 | Clyde Caldwell | 0.990 | 0.980 | 0.332 |
| 4 | Ed Emshwiller | 0.984 | 0.968 | 0.320 |
| 5 | Richard Powers | 0.982 | 0.964 | 0.324 |
| 6 | Greg Hildebrandt | 0.974 | 0.947 | 0.305 |
| 7 | David Trampier | 0.970 | 0.940 | 0.312 |
| 8 | Jack Gaughan | 0.969 | 0.938 | 0.324 |
| 9 | Frank Kelly Freas | 0.966 | 0.933 | 0.319 |
| 10 | John Schoenherr | 0.957 | 0.914 | 0.318 |
| 11 | Chris Foss | 0.862 | 0.723 | 0.307 |
| 12 | Jeff Easley | 0.791 | 0.582 | 0.256 |
| 13 | Larry Elmore | 0.752 | 0.542 | 0.240 |
| 14 | Barbara Remington | 0.705 | 0.485 | 0.231 |
| 15 | Paul Lehr | 0.533 | 0.351 | 0.179 |
| 16 | David Deitrick | 0.382 | 0.226 | 0.135 |

## Pulp Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/pulp_fantasy_illustration` · baseline `00_baseline__PulpFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 0.896 | 0.791 | 0.305 |
| 2 | Frank Frazetta | 0.884 | 0.767 | 0.268 |
| 3 | Chris Foss | 0.883 | 0.765 | 0.278 |
| 4 | Jeff Easley | 0.868 | 0.737 | 0.264 |
| 5 | Clyde Caldwell | 0.864 | 0.729 | 0.262 |
| 6 | Ed Emshwiller | 0.844 | 0.687 | 0.306 |
| 7 | Jack Gaughan | 0.767 | 0.602 | 0.233 |
| 8 | Larry Elmore | 0.708 | 0.510 | 0.227 |
| 9 | Barbara Remington | 0.681 | 0.511 | 0.213 |
| 10 | Greg Hildebrandt | 0.675 | 0.420 | 0.233 |
| 11 | David Trampier | 0.659 | 0.474 | 0.211 |
| 12 | Keith Parkinson | 0.634 | 0.473 | 0.199 |
| 13 | Paul Lehr | 0.609 | 0.443 | 0.194 |
| 14 | Richard Powers | 0.545 | 0.379 | 0.178 |
| 15 | David Deitrick | 0.526 | 0.368 | 0.171 |
| 16 | John Schoenherr | 0.510 | 0.335 | 0.171 |

## Dark Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dark_fantasy_illustration` · baseline `00_baseline__DarkFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.567 | 0.746 | 0.097 |
| 2 | Chris Foss | 0.387 | 0.434 | 0.085 |
| 3 | Richard Powers | 0.308 | 0.349 | 0.067 |
| 4 | Barbara Remington | 0.239 | 0.236 | 0.061 |
| 5 | David Trampier | 0.231 | 0.223 | 0.060 |
| 6 | Keith Parkinson | 0.202 | 0.190 | 0.053 |
| 7 | Frank Kelly Freas | 0.191 | 0.165 | 0.055 |
| 8 | Greg Hildebrandt | 0.183 | 0.169 | 0.049 |
| 9 | Larry Elmore | 0.179 | 0.158 | 0.050 |
| 10 | Ed Emshwiller | 0.179 | 0.155 | 0.051 |
| 11 | John Schoenherr | 0.165 | 0.146 | 0.046 |
| 12 | Jeff Easley | 0.154 | 0.123 | 0.046 |
| 13 | Clyde Caldwell | 0.151 | 0.131 | 0.043 |
| 14 | Jack Gaughan | 0.145 | 0.127 | 0.041 |
| 15 | Paul Lehr | 0.144 | 0.124 | 0.041 |
| 16 | David Deitrick | 0.138 | 0.117 | 0.040 |

## High Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/high_fantasy_illustration` · baseline `00_baseline__HighFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.926 | 0.852 | 0.277 |
| 2 | Frank Kelly Freas | 0.916 | 0.833 | 0.269 |
| 3 | Chris Foss | 0.912 | 0.824 | 0.268 |
| 4 | Ed Emshwiller | 0.912 | 0.824 | 0.269 |
| 5 | Greg Hildebrandt | 0.910 | 0.820 | 0.265 |
| 6 | David Trampier | 0.892 | 0.784 | 0.261 |
| 7 | Larry Elmore | 0.890 | 0.781 | 0.261 |
| 8 | Clyde Caldwell | 0.860 | 0.745 | 0.244 |
| 9 | Keith Parkinson | 0.650 | 0.527 | 0.193 |
| 10 | Jeff Easley | 0.588 | 0.447 | 0.182 |
| 11 | Richard Powers | 0.582 | 0.457 | 0.177 |
| 12 | Paul Lehr | 0.575 | 0.444 | 0.177 |
| 13 | Barbara Remington | 0.515 | 0.392 | 0.160 |
| 14 | John Schoenherr | 0.466 | 0.323 | 0.152 |
| 15 | Jack Gaughan | 0.445 | 0.305 | 0.146 |
| 16 | David Deitrick | 0.258 | 0.145 | 0.093 |

## Fairytale Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairytale_fantasy_illustration` · baseline `00_baseline__FairytaleFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.776 | 0.602 | 0.237 |
| 2 | Barbara Remington | 0.761 | 0.614 | 0.227 |
| 3 | Greg Hildebrandt | 0.698 | 0.529 | 0.217 |
| 4 | Larry Elmore | 0.684 | 0.518 | 0.212 |
| 5 | Paul Lehr | 0.669 | 0.490 | 0.212 |
| 6 | Keith Parkinson | 0.650 | 0.472 | 0.207 |
| 7 | Jeff Easley | 0.644 | 0.457 | 0.208 |
| 8 | Ed Emshwiller | 0.636 | 0.435 | 0.209 |
| 9 | David Trampier | 0.634 | 0.457 | 0.203 |
| 10 | Chris Foss | 0.617 | 0.437 | 0.199 |
| 11 | Clyde Caldwell | 0.605 | 0.416 | 0.198 |
| 12 | Frank Kelly Freas | 0.604 | 0.405 | 0.201 |
| 13 | Richard Powers | 0.603 | 0.427 | 0.195 |
| 14 | Jack Gaughan | 0.593 | 0.427 | 0.190 |
| 15 | David Deitrick | 0.581 | 0.394 | 0.192 |
| 16 | John Schoenherr | 0.556 | 0.379 | 0.183 |

## Fairy Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairy_fantasy_illustration` · baseline `00_baseline__FairyFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.958 | 0.938 | 0.245 |
| 2 | Chris Foss | 0.718 | 0.605 | 0.208 |
| 3 | Frank Kelly Freas | 0.629 | 0.464 | 0.199 |
| 4 | Larry Elmore | 0.510 | 0.382 | 0.159 |
| 5 | Keith Parkinson | 0.483 | 0.361 | 0.151 |
| 6 | Richard Powers | 0.406 | 0.283 | 0.132 |
| 7 | Jeff Easley | 0.405 | 0.283 | 0.132 |
| 8 | David Deitrick | 0.401 | 0.276 | 0.131 |
| 9 | John Schoenherr | 0.398 | 0.280 | 0.129 |
| 10 | Paul Lehr | 0.382 | 0.262 | 0.125 |
| 11 | Ed Emshwiller | 0.350 | 0.225 | 0.119 |
| 12 | David Trampier | 0.327 | 0.210 | 0.111 |
| 13 | Barbara Remington | 0.307 | 0.162 | 0.113 |
| 14 | Greg Hildebrandt | 0.289 | 0.178 | 0.100 |
| 15 | Clyde Caldwell | 0.251 | 0.141 | 0.090 |
| 16 | Jack Gaughan | 0.247 | 0.142 | 0.088 |

## Dragon Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dragon_fantasy_illustration` · baseline `00_baseline__DragonFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Clyde Caldwell | 0.973 | 0.945 | 0.407 |
| 2 | Jack Gaughan | 0.967 | 0.934 | 0.387 |
| 3 | Barbara Remington | 0.965 | 0.930 | 0.410 |
| 4 | Richard Powers | 0.964 | 0.928 | 0.378 |
| 5 | Paul Lehr | 0.961 | 0.923 | 0.406 |
| 6 | David Deitrick | 0.957 | 0.914 | 0.354 |
| 7 | Jeff Easley | 0.939 | 0.879 | 0.351 |
| 8 | Keith Parkinson | 0.938 | 0.877 | 0.388 |
| 9 | Ed Emshwiller | 0.934 | 0.868 | 0.326 |
| 10 | Frank Kelly Freas | 0.905 | 0.810 | 0.379 |
| 11 | Larry Elmore | 0.866 | 0.733 | 0.251 |
| 12 | David Trampier | 0.797 | 0.595 | 0.284 |
| 13 | John Schoenherr | 0.746 | 0.520 | 0.243 |
| 14 | Frank Frazetta | 0.684 | 0.547 | 0.205 |
| 15 | Greg Hildebrandt | 0.534 | 0.412 | 0.164 |
| 16 | Chris Foss | 0.303 | 0.204 | 0.100 |

## Heroic Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/heroic_fantasy_illustration` · baseline `00_baseline__HeroicFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 0.853 | 0.757 | 0.237 |
| 2 | David Trampier | 0.779 | 0.704 | 0.214 |
| 3 | Frank Frazetta | 0.774 | 0.647 | 0.225 |
| 4 | Chris Foss | 0.746 | 0.672 | 0.205 |
| 5 | Larry Elmore | 0.664 | 0.593 | 0.184 |
| 6 | Barbara Remington | 0.651 | 0.569 | 0.183 |
| 7 | Clyde Caldwell | 0.651 | 0.580 | 0.181 |
| 8 | Ed Emshwiller | 0.643 | 0.578 | 0.177 |
| 9 | John Schoenherr | 0.584 | 0.519 | 0.162 |
| 10 | Keith Parkinson | 0.574 | 0.490 | 0.165 |
| 11 | David Deitrick | 0.539 | 0.463 | 0.154 |
| 12 | Richard Powers | 0.516 | 0.440 | 0.148 |
| 13 | Greg Hildebrandt | 0.484 | 0.398 | 0.143 |
| 14 | Jeff Easley | 0.391 | 0.321 | 0.115 |
| 15 | Paul Lehr | 0.384 | 0.320 | 0.112 |
| 16 | Jack Gaughan | 0.285 | 0.197 | 0.093 |

## Medieval Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/medieval_fantasy_illustration` · baseline `00_baseline__MedievalFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.847 | 0.760 | 0.233 |
| 2 | Frank Kelly Freas | 0.770 | 0.677 | 0.216 |
| 3 | David Deitrick | 0.767 | 0.649 | 0.221 |
| 4 | Larry Elmore | 0.765 | 0.682 | 0.212 |
| 5 | John Schoenherr | 0.760 | 0.639 | 0.221 |
| 6 | Jack Gaughan | 0.748 | 0.626 | 0.218 |
| 7 | Chris Foss | 0.748 | 0.665 | 0.208 |
| 8 | Keith Parkinson | 0.746 | 0.610 | 0.220 |
| 9 | Jeff Easley | 0.740 | 0.626 | 0.213 |
| 10 | Paul Lehr | 0.740 | 0.634 | 0.211 |
| 11 | Greg Hildebrandt | 0.733 | 0.631 | 0.209 |
| 12 | Clyde Caldwell | 0.726 | 0.601 | 0.213 |
| 13 | David Trampier | 0.724 | 0.633 | 0.204 |
| 14 | Ed Emshwiller | 0.722 | 0.641 | 0.201 |
| 15 | Barbara Remington | 0.704 | 0.598 | 0.202 |
| 16 | Richard Powers | 0.686 | 0.562 | 0.203 |

## Mythic Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/mythic_fantasy_illustration` · baseline `00_baseline__MythicFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 0.956 | 0.912 | 0.311 |
| 2 | Frank Frazetta | 0.900 | 0.800 | 0.257 |
| 3 | Larry Elmore | 0.879 | 0.783 | 0.244 |
| 4 | Chris Foss | 0.876 | 0.782 | 0.243 |
| 5 | Ed Emshwiller | 0.728 | 0.596 | 0.215 |
| 6 | Richard Powers | 0.663 | 0.551 | 0.194 |
| 7 | Greg Hildebrandt | 0.644 | 0.525 | 0.191 |
| 8 | Barbara Remington | 0.624 | 0.513 | 0.184 |
| 9 | David Trampier | 0.557 | 0.439 | 0.169 |
| 10 | Keith Parkinson | 0.482 | 0.345 | 0.155 |
| 11 | Paul Lehr | 0.416 | 0.306 | 0.131 |
| 12 | Jack Gaughan | 0.383 | 0.256 | 0.128 |
| 13 | John Schoenherr | 0.380 | 0.250 | 0.128 |
| 14 | David Deitrick | 0.351 | 0.239 | 0.116 |
| 15 | Jeff Easley | 0.350 | 0.228 | 0.118 |
| 16 | Clyde Caldwell | 0.317 | 0.196 | 0.109 |

## Abstract Painting

**Exports:** `exports/ArtistPresenceIndex/abstract_painting` · baseline `00_baseline__AbstractPainting.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 1.000 | 1.004 | 0.267 |
| 2 | Ed Emshwiller | 0.972 | 0.944 | 0.258 |
| 3 | Frank Frazetta | 0.767 | 0.713 | 0.205 |
| 4 | Jack Gaughan | 0.699 | 0.624 | 0.194 |
| 5 | John Schoenherr | 0.513 | 0.393 | 0.159 |
| 6 | Chris Foss | 0.450 | 0.362 | 0.134 |
| 7 | Greg Hildebrandt | 0.439 | 0.349 | 0.132 |
| 8 | Richard Powers | 0.431 | 0.343 | 0.130 |
| 9 | Jeff Easley | 0.395 | 0.276 | 0.129 |
| 10 | David Deitrick | 0.376 | 0.274 | 0.120 |
| 11 | David Trampier | 0.371 | 0.253 | 0.122 |
| 12 | Keith Parkinson | 0.371 | 0.267 | 0.118 |
| 13 | Larry Elmore | 0.370 | 0.261 | 0.120 |
| 14 | Barbara Remington | 0.345 | 0.219 | 0.118 |
| 15 | Clyde Caldwell | 0.193 | 0.100 | 0.072 |
| 16 | Paul Lehr | 0.172 | 0.079 | 0.066 |

## Figure Drawing

**Exports:** `exports/ArtistPresenceIndex/figure_drawing` · baseline `00_baseline__FigureDrawing.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.892 | 0.783 | 0.298 |
| 2 | Clyde Caldwell | 0.811 | 0.788 | 0.208 |
| 3 | Jeff Easley | 0.786 | 0.713 | 0.215 |
| 4 | Frank Kelly Freas | 0.744 | 0.791 | 0.174 |
| 5 | Chris Foss | 0.743 | 0.687 | 0.200 |
| 6 | Ed Emshwiller | 0.725 | 0.803 | 0.162 |
| 7 | Larry Elmore | 0.724 | 0.639 | 0.202 |
| 8 | Richard Powers | 0.708 | 0.759 | 0.164 |
| 9 | Keith Parkinson | 0.702 | 0.788 | 0.154 |
| 10 | David Trampier | 0.700 | 0.748 | 0.163 |
| 11 | Barbara Remington | 0.697 | 0.743 | 0.163 |
| 12 | John Schoenherr | 0.678 | 0.752 | 0.151 |
| 13 | Greg Hildebrandt | 0.660 | 0.650 | 0.167 |
| 14 | David Deitrick | 0.658 | 0.681 | 0.159 |
| 15 | Paul Lehr | 0.642 | 0.670 | 0.153 |
| 16 | Jack Gaughan | 0.611 | 0.662 | 0.140 |

## Still Life

**Exports:** `exports/ArtistPresenceIndex/still_life` · baseline `00_baseline__StillLife.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 0.550 | 0.498 | 0.151 |
| 2 | Clyde Caldwell | 0.539 | 0.479 | 0.150 |
| 3 | Chris Foss | 0.507 | 0.442 | 0.143 |
| 4 | Ed Emshwiller | 0.499 | 0.451 | 0.137 |
| 5 | Barbara Remington | 0.492 | 0.439 | 0.136 |
| 6 | David Trampier | 0.490 | 0.430 | 0.138 |
| 7 | Paul Lehr | 0.489 | 0.415 | 0.141 |
| 8 | Richard Powers | 0.474 | 0.419 | 0.132 |
| 9 | Jeff Easley | 0.469 | 0.429 | 0.127 |
| 10 | Jack Gaughan | 0.457 | 0.402 | 0.128 |
| 11 | Frank Frazetta | 0.448 | 0.390 | 0.126 |
| 12 | Keith Parkinson | 0.438 | 0.357 | 0.130 |
| 13 | Larry Elmore | 0.431 | 0.377 | 0.121 |
| 14 | David Deitrick | 0.408 | 0.346 | 0.118 |
| 15 | John Schoenherr | 0.395 | 0.336 | 0.113 |
| 16 | Greg Hildebrandt | 0.333 | 0.266 | 0.100 |

## Color Study

**Exports:** `exports/ArtistPresenceIndex/color_study` · baseline `00_baseline__ColorStudy.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Richard Powers | 1.000 | 1.093 | 0.468 |
| 2 | Paul Lehr | 1.000 | 1.001 | 0.447 |
| 3 | Clyde Caldwell | 0.984 | 0.968 | 0.455 |
| 4 | David Trampier | 0.984 | 0.968 | 0.414 |
| 5 | Ed Emshwiller | 0.976 | 0.953 | 0.411 |
| 6 | David Deitrick | 0.967 | 0.934 | 0.414 |
| 7 | Keith Parkinson | 0.961 | 0.923 | 0.419 |
| 8 | Chris Foss | 0.955 | 0.911 | 0.382 |
| 9 | Barbara Remington | 0.948 | 0.895 | 0.391 |
| 10 | Jeff Easley | 0.938 | 0.876 | 0.396 |
| 11 | Larry Elmore | 0.938 | 0.876 | 0.382 |
| 12 | Jack Gaughan | 0.935 | 0.870 | 0.386 |
| 13 | John Schoenherr | 0.930 | 0.861 | 0.380 |
| 14 | Frank Frazetta | 0.930 | 0.861 | 0.358 |
| 15 | Frank Kelly Freas | 0.923 | 0.846 | 0.361 |
| 16 | Greg Hildebrandt | 0.884 | 0.769 | 0.338 |

## Technical Drawing

**Exports:** `exports/ArtistPresenceIndex/technical_drawing` · baseline `00_baseline__TechnicalDrawing.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.916 | 0.833 | 0.270 |
| 2 | Chris Foss | 0.906 | 0.841 | 0.243 |
| 3 | Greg Hildebrandt | 0.894 | 0.839 | 0.237 |
| 4 | David Deitrick | 0.854 | 0.844 | 0.216 |
| 5 | Larry Elmore | 0.834 | 0.799 | 0.217 |
| 6 | Frank Kelly Freas | 0.833 | 0.846 | 0.205 |
| 7 | Ed Emshwiller | 0.829 | 0.841 | 0.204 |
| 8 | John Schoenherr | 0.826 | 0.823 | 0.207 |
| 9 | Barbara Remington | 0.807 | 0.803 | 0.203 |
| 10 | Paul Lehr | 0.807 | 0.827 | 0.197 |
| 11 | Clyde Caldwell | 0.804 | 0.828 | 0.195 |
| 12 | Jeff Easley | 0.804 | 0.785 | 0.206 |
| 13 | Richard Powers | 0.792 | 0.827 | 0.189 |
| 14 | Jack Gaughan | 0.785 | 0.851 | 0.180 |
| 15 | Keith Parkinson | 0.755 | 0.864 | 0.161 |
| 16 | David Trampier | 0.741 | 0.833 | 0.162 |

## Squash and Stretch Animation

**Exports:** `exports/ArtistPresenceIndex/squash_and_stretch_animation` · baseline `00_baseline__SquashandStretchAnimation.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Ed Emshwiller | 0.891 | 0.866 | 0.229 |
| 2 | Chris Foss | 0.856 | 0.818 | 0.223 |
| 3 | Jack Gaughan | 0.847 | 0.799 | 0.223 |
| 4 | Frank Frazetta | 0.836 | 0.727 | 0.236 |
| 5 | Frank Kelly Freas | 0.821 | 0.707 | 0.234 |
| 6 | Barbara Remington | 0.815 | 0.761 | 0.218 |
| 7 | Greg Hildebrandt | 0.771 | 0.703 | 0.210 |
| 8 | Jeff Easley | 0.683 | 0.562 | 0.201 |
| 9 | Richard Powers | 0.669 | 0.603 | 0.184 |
| 10 | Clyde Caldwell | 0.662 | 0.568 | 0.189 |
| 11 | Larry Elmore | 0.628 | 0.528 | 0.182 |
| 12 | Paul Lehr | 0.619 | 0.500 | 0.184 |
| 13 | Keith Parkinson | 0.610 | 0.514 | 0.176 |
| 14 | David Trampier | 0.608 | 0.510 | 0.176 |
| 15 | John Schoenherr | 0.592 | 0.497 | 0.172 |
| 16 | David Deitrick | 0.521 | 0.421 | 0.155 |

## Character Study

**Exports:** `exports/ArtistPresenceIndex/character_study` · baseline `00_baseline__CharacterStudy.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.841 | 0.681 | 0.356 |
| 2 | Clyde Caldwell | 0.839 | 0.679 | 0.391 |
| 3 | Chris Foss | 0.806 | 0.612 | 0.336 |
| 4 | Frank Kelly Freas | 0.748 | 0.508 | 0.247 |
| 5 | Keith Parkinson | 0.666 | 0.468 | 0.216 |
| 6 | Paul Lehr | 0.633 | 0.431 | 0.209 |
| 7 | Richard Powers | 0.607 | 0.393 | 0.205 |
| 8 | Jack Gaughan | 0.598 | 0.421 | 0.194 |
| 9 | Greg Hildebrandt | 0.571 | 0.376 | 0.191 |
| 10 | Jeff Easley | 0.568 | 0.393 | 0.186 |
| 11 | Ed Emshwiller | 0.525 | 0.342 | 0.177 |
| 12 | John Schoenherr | 0.431 | 0.282 | 0.145 |
| 13 | David Trampier | 0.411 | 0.275 | 0.137 |
| 14 | Barbara Remington | 0.406 | 0.273 | 0.135 |
| 15 | David Deitrick | 0.388 | 0.259 | 0.129 |
| 16 | Larry Elmore | 0.367 | 0.245 | 0.122 |

## Pastoral Scene

**Exports:** `exports/ArtistPresenceIndex/pastoral_scene` · baseline `00_baseline__PastoralScene.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Chris Foss | 0.870 | 0.775 | 0.241 |
| 2 | Frank Kelly Freas | 0.651 | 0.541 | 0.190 |
| 3 | Larry Elmore | 0.431 | 0.284 | 0.144 |
| 4 | Greg Hildebrandt | 0.426 | 0.303 | 0.137 |
| 5 | Frank Frazetta | 0.390 | 0.259 | 0.130 |
| 6 | Ed Emshwiller | 0.297 | 0.168 | 0.107 |
| 7 | Jeff Easley | 0.292 | 0.192 | 0.098 |
| 8 | Barbara Remington | 0.259 | 0.146 | 0.093 |
| 9 | Richard Powers | 0.252 | 0.150 | 0.089 |
| 10 | Jack Gaughan | 0.246 | 0.130 | 0.090 |
| 11 | David Deitrick | 0.246 | 0.147 | 0.086 |
| 12 | Paul Lehr | 0.245 | 0.148 | 0.086 |
| 13 | John Schoenherr | 0.240 | 0.138 | 0.085 |
| 14 | David Trampier | 0.238 | 0.129 | 0.087 |
| 15 | Keith Parkinson | 0.199 | 0.099 | 0.074 |
| 16 | Clyde Caldwell | 0.196 | 0.097 | 0.074 |

## Cross-Style top knives

| Style | #1 | #2 | #3 | Weakest |
|-------|----|----|----|---------|
| Science Fiction Illustration | Frank Kelly Freas (0.726) | Frank Frazetta (0.724) | Ed Emshwiller (0.723) | Chris Foss (0.464) |
| Fantasy Illustration | Frank Frazetta (0.947) | Paul Lehr (0.905) | Jack Gaughan (0.903) | Barbara Remington (0.614) |
| Fantasy Illustration, Black and White line art | David Deitrick (0.992) | Barbara Remington (0.978) | Jack Gaughan (0.969) | Clyde Caldwell (0.759) |
| Science Fiction Illustration, Black and White line art | Keith Parkinson (1.000) | Frank Frazetta (0.999) | Clyde Caldwell (0.990) | David Deitrick (0.382) |
| Pulp Fantasy Illustration | Frank Kelly Freas (0.896) | Frank Frazetta (0.884) | Chris Foss (0.883) | John Schoenherr (0.510) |
| Dark Fantasy Illustration | Frank Frazetta (0.567) | Chris Foss (0.387) | Richard Powers (0.308) | David Deitrick (0.138) |
| High Fantasy Illustration | Frank Frazetta (0.926) | Frank Kelly Freas (0.916) | Chris Foss (0.912) | David Deitrick (0.258) |
| Fairytale Fantasy Illustration | Frank Frazetta (0.776) | Barbara Remington (0.761) | Greg Hildebrandt (0.698) | John Schoenherr (0.556) |
| Fairy Fantasy Illustration | Frank Frazetta (0.958) | Chris Foss (0.718) | Frank Kelly Freas (0.629) | Jack Gaughan (0.247) |
| Dragon Fantasy Illustration | Clyde Caldwell (0.973) | Jack Gaughan (0.967) | Barbara Remington (0.965) | Chris Foss (0.303) |
| Heroic Fantasy Illustration | Frank Kelly Freas (0.853) | David Trampier (0.779) | Frank Frazetta (0.774) | Jack Gaughan (0.285) |
| Medieval Fantasy Illustration | Frank Frazetta (0.847) | Frank Kelly Freas (0.770) | David Deitrick (0.767) | Richard Powers (0.686) |
| Mythic Fantasy Illustration | Frank Kelly Freas (0.956) | Frank Frazetta (0.900) | Larry Elmore (0.879) | Clyde Caldwell (0.317) |
| Abstract Painting | Frank Kelly Freas (1.000) | Ed Emshwiller (0.972) | Frank Frazetta (0.767) | Paul Lehr (0.172) |
| Figure Drawing | Frank Frazetta (0.892) | Clyde Caldwell (0.811) | Jeff Easley (0.786) | Jack Gaughan (0.611) |
| Still Life | Frank Kelly Freas (0.550) | Clyde Caldwell (0.539) | Chris Foss (0.507) | Greg Hildebrandt (0.333) |
| Color Study | Richard Powers (1.000) | Paul Lehr (1.000) | Clyde Caldwell (0.984) | Greg Hildebrandt (0.884) |
| Technical Drawing | Frank Frazetta (0.916) | Chris Foss (0.906) | Greg Hildebrandt (0.894) | David Trampier (0.741) |
| Squash and Stretch Animation | Ed Emshwiller (0.891) | Chris Foss (0.856) | Jack Gaughan (0.847) | David Deitrick (0.521) |
| Character Study | Frank Frazetta (0.841) | Clyde Caldwell (0.839) | Chris Foss (0.806) | Larry Elmore (0.367) |
| Pastoral Scene | Chris Foss (0.870) | Frank Kelly Freas (0.651) | Larry Elmore (0.431) | Clyde Caldwell (0.196) |

