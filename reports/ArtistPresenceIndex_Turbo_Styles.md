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
| 11 | Gino D'Achille | 0.539 | 0.382 | 0.174 |
| 12 | Barbara Remington | 0.519 | 0.372 | 0.167 |
| 13 | John Berkeley | 0.515 | 0.369 | 0.165 |
| 14 | David Deitrick | 0.500 | 0.349 | 0.163 |
| 15 | Rick Guidice | 0.494 | 0.331 | 0.164 |
| 16 | Jack Gaughan | 0.477 | 0.310 | 0.161 |
| 17 | John Schoenherr | 0.473 | 0.327 | 0.155 |
| 18 | Richard Powers | 0.472 | 0.318 | 0.157 |
| 19 | Chris Foss | 0.464 | 0.336 | 0.148 |
| 20 | Don Davis | 0.459 | 0.303 | 0.154 |

## Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fantasy_illustration` · baseline `00_baseline__FantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.947 | 0.893 | 0.291 |
| 2 | John Berkeley | 0.908 | 0.817 | 0.286 |
| 3 | Paul Lehr | 0.905 | 0.810 | 0.282 |
| 4 | Jack Gaughan | 0.903 | 0.806 | 0.283 |
| 5 | John Schoenherr | 0.900 | 0.799 | 0.270 |
| 6 | Rick Guidice | 0.898 | 0.795 | 0.264 |
| 7 | Keith Parkinson | 0.890 | 0.780 | 0.280 |
| 8 | David Deitrick | 0.888 | 0.777 | 0.262 |
| 9 | David Trampier | 0.887 | 0.774 | 0.272 |
| 10 | Jeff Easley | 0.882 | 0.764 | 0.262 |
| 11 | Don Davis | 0.881 | 0.762 | 0.270 |
| 12 | Frank Kelly Freas | 0.881 | 0.762 | 0.270 |
| 13 | Richard Powers | 0.880 | 0.760 | 0.271 |
| 14 | Greg Hildebrandt | 0.867 | 0.734 | 0.251 |
| 15 | Clyde Caldwell | 0.865 | 0.731 | 0.255 |
| 16 | Chris Foss | 0.865 | 0.730 | 0.264 |
| 17 | Larry Elmore | 0.862 | 0.724 | 0.264 |
| 18 | Ed Emshwiller | 0.813 | 0.651 | 0.244 |
| 19 | Barbara Remington | 0.614 | 0.453 | 0.194 |
| 20 | Gino D'Achille | 0.458 | 0.307 | 0.152 |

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
| 7 | Rick Guidice | 0.936 | 0.872 | 0.349 |
| 8 | Larry Elmore | 0.923 | 0.845 | 0.311 |
| 9 | David Trampier | 0.911 | 0.822 | 0.323 |
| 10 | Keith Parkinson | 0.903 | 0.806 | 0.267 |
| 11 | Don Davis | 0.901 | 0.802 | 0.277 |
| 12 | Richard Powers | 0.878 | 0.756 | 0.266 |
| 13 | Chris Foss | 0.875 | 0.750 | 0.288 |
| 14 | Paul Lehr | 0.865 | 0.731 | 0.266 |
| 15 | Greg Hildebrandt | 0.861 | 0.722 | 0.263 |
| 16 | John Berkeley | 0.861 | 0.732 | 0.247 |
| 17 | Gino D'Achille | 0.855 | 0.709 | 0.301 |
| 18 | Frank Kelly Freas | 0.814 | 0.679 | 0.237 |
| 19 | Ed Emshwiller | 0.814 | 0.690 | 0.234 |
| 20 | Clyde Caldwell | 0.759 | 0.614 | 0.226 |

## Science Fiction Illustration, Black and White line art

**Exports:** `exports/ArtistPresenceIndex/science_fiction_illustration_bw_line_art` · baseline `00_baseline__ScienceFictionIllustrationBlackandWhitelineart.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Keith Parkinson | 1.000 | 1.007 | 0.333 |
| 2 | Frank Frazetta | 0.999 | 0.998 | 0.361 |
| 3 | Clyde Caldwell | 0.990 | 0.980 | 0.332 |
| 4 | Ed Emshwiller | 0.984 | 0.968 | 0.320 |
| 5 | John Berkeley | 0.984 | 0.967 | 0.321 |
| 6 | Richard Powers | 0.982 | 0.964 | 0.324 |
| 7 | Greg Hildebrandt | 0.974 | 0.947 | 0.305 |
| 8 | David Trampier | 0.970 | 0.940 | 0.312 |
| 9 | Jack Gaughan | 0.969 | 0.938 | 0.324 |
| 10 | Frank Kelly Freas | 0.966 | 0.933 | 0.319 |
| 11 | John Schoenherr | 0.957 | 0.914 | 0.318 |
| 12 | Gino D'Achille | 0.887 | 0.774 | 0.294 |
| 13 | Chris Foss | 0.862 | 0.723 | 0.307 |
| 14 | Jeff Easley | 0.791 | 0.582 | 0.256 |
| 15 | Larry Elmore | 0.752 | 0.542 | 0.240 |
| 16 | Barbara Remington | 0.705 | 0.485 | 0.231 |
| 17 | Don Davis | 0.580 | 0.376 | 0.196 |
| 18 | Paul Lehr | 0.533 | 0.351 | 0.179 |
| 19 | Rick Guidice | 0.508 | 0.343 | 0.168 |
| 20 | David Deitrick | 0.382 | 0.226 | 0.135 |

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
| 7 | John Berkeley | 0.840 | 0.679 | 0.250 |
| 8 | Jack Gaughan | 0.767 | 0.602 | 0.233 |
| 9 | Larry Elmore | 0.708 | 0.510 | 0.227 |
| 10 | Barbara Remington | 0.681 | 0.511 | 0.213 |
| 11 | Greg Hildebrandt | 0.675 | 0.420 | 0.233 |
| 12 | David Trampier | 0.659 | 0.474 | 0.211 |
| 13 | Keith Parkinson | 0.634 | 0.473 | 0.199 |
| 14 | Paul Lehr | 0.609 | 0.443 | 0.194 |
| 15 | Rick Guidice | 0.592 | 0.432 | 0.188 |
| 16 | Richard Powers | 0.545 | 0.379 | 0.178 |
| 17 | David Deitrick | 0.526 | 0.368 | 0.171 |
| 18 | John Schoenherr | 0.510 | 0.335 | 0.171 |
| 19 | Don Davis | 0.438 | 0.288 | 0.147 |
| 20 | Gino D'Achille | 0.417 | 0.269 | 0.141 |

## Dark Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dark_fantasy_illustration` · baseline `00_baseline__DarkFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.567 | 0.746 | 0.097 |
| 2 | Chris Foss | 0.387 | 0.434 | 0.085 |
| 3 | Richard Powers | 0.308 | 0.349 | 0.067 |
| 4 | Gino D'Achille | 0.263 | 0.247 | 0.070 |
| 5 | Barbara Remington | 0.239 | 0.236 | 0.061 |
| 6 | David Trampier | 0.231 | 0.223 | 0.060 |
| 7 | Keith Parkinson | 0.202 | 0.190 | 0.053 |
| 8 | Frank Kelly Freas | 0.191 | 0.165 | 0.055 |
| 9 | Greg Hildebrandt | 0.183 | 0.169 | 0.049 |
| 10 | Larry Elmore | 0.179 | 0.158 | 0.050 |
| 11 | Ed Emshwiller | 0.179 | 0.155 | 0.051 |
| 12 | Rick Guidice | 0.171 | 0.155 | 0.047 |
| 13 | John Schoenherr | 0.165 | 0.146 | 0.046 |
| 14 | Don Davis | 0.164 | 0.147 | 0.045 |
| 15 | John Berkeley | 0.156 | 0.137 | 0.044 |
| 16 | Jeff Easley | 0.154 | 0.123 | 0.046 |
| 17 | Clyde Caldwell | 0.151 | 0.131 | 0.043 |
| 18 | Jack Gaughan | 0.145 | 0.127 | 0.041 |
| 19 | Paul Lehr | 0.144 | 0.124 | 0.041 |
| 20 | David Deitrick | 0.138 | 0.117 | 0.040 |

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
| 14 | John Berkeley | 0.493 | 0.353 | 0.158 |
| 15 | John Schoenherr | 0.466 | 0.323 | 0.152 |
| 16 | Jack Gaughan | 0.445 | 0.305 | 0.146 |
| 17 | Rick Guidice | 0.404 | 0.273 | 0.134 |
| 18 | Don Davis | 0.289 | 0.166 | 0.103 |
| 19 | Gino D'Achille | 0.275 | 0.160 | 0.098 |
| 20 | David Deitrick | 0.258 | 0.145 | 0.093 |

## Fairytale Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairytale_fantasy_illustration` · baseline `00_baseline__FairytaleFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.776 | 0.602 | 0.237 |
| 2 | Barbara Remington | 0.761 | 0.614 | 0.227 |
| 3 | Greg Hildebrandt | 0.698 | 0.529 | 0.217 |
| 4 | Larry Elmore | 0.684 | 0.518 | 0.212 |
| 5 | Paul Lehr | 0.669 | 0.490 | 0.212 |
| 6 | John Berkeley | 0.653 | 0.463 | 0.211 |
| 7 | Keith Parkinson | 0.650 | 0.472 | 0.207 |
| 8 | Jeff Easley | 0.644 | 0.457 | 0.208 |
| 9 | Rick Guidice | 0.641 | 0.470 | 0.203 |
| 10 | Ed Emshwiller | 0.636 | 0.435 | 0.209 |
| 11 | David Trampier | 0.634 | 0.457 | 0.203 |
| 12 | Chris Foss | 0.617 | 0.437 | 0.199 |
| 13 | Clyde Caldwell | 0.605 | 0.416 | 0.198 |
| 14 | Frank Kelly Freas | 0.604 | 0.405 | 0.201 |
| 15 | Richard Powers | 0.603 | 0.427 | 0.195 |
| 16 | Jack Gaughan | 0.593 | 0.427 | 0.190 |
| 17 | David Deitrick | 0.581 | 0.394 | 0.192 |
| 18 | John Schoenherr | 0.556 | 0.379 | 0.183 |
| 19 | Don Davis | 0.556 | 0.393 | 0.180 |
| 20 | Gino D'Achille | 0.555 | 0.386 | 0.181 |

## Fairy Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/fairy_fantasy_illustration` · baseline `00_baseline__FairyFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.958 | 0.938 | 0.245 |
| 2 | Chris Foss | 0.718 | 0.605 | 0.208 |
| 3 | Frank Kelly Freas | 0.629 | 0.464 | 0.199 |
| 4 | Larry Elmore | 0.510 | 0.382 | 0.159 |
| 5 | Keith Parkinson | 0.483 | 0.361 | 0.151 |
| 6 | John Berkeley | 0.442 | 0.309 | 0.144 |
| 7 | Rick Guidice | 0.433 | 0.308 | 0.139 |
| 8 | Richard Powers | 0.406 | 0.283 | 0.132 |
| 9 | Jeff Easley | 0.405 | 0.283 | 0.132 |
| 10 | David Deitrick | 0.401 | 0.276 | 0.131 |
| 11 | John Schoenherr | 0.398 | 0.280 | 0.129 |
| 12 | Paul Lehr | 0.382 | 0.262 | 0.125 |
| 13 | Don Davis | 0.379 | 0.252 | 0.126 |
| 14 | Ed Emshwiller | 0.350 | 0.225 | 0.119 |
| 15 | Gino D'Achille | 0.335 | 0.218 | 0.113 |
| 16 | David Trampier | 0.327 | 0.210 | 0.111 |
| 17 | Barbara Remington | 0.307 | 0.162 | 0.113 |
| 18 | Greg Hildebrandt | 0.289 | 0.178 | 0.100 |
| 19 | Clyde Caldwell | 0.251 | 0.141 | 0.090 |
| 20 | Jack Gaughan | 0.247 | 0.142 | 0.088 |

## Dragon Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/dragon_fantasy_illustration` · baseline `00_baseline__DragonFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Clyde Caldwell | 0.973 | 0.945 | 0.407 |
| 2 | Jack Gaughan | 0.967 | 0.934 | 0.387 |
| 3 | Barbara Remington | 0.965 | 0.930 | 0.410 |
| 4 | Richard Powers | 0.964 | 0.928 | 0.378 |
| 5 | John Berkeley | 0.961 | 0.923 | 0.409 |
| 6 | Paul Lehr | 0.961 | 0.923 | 0.406 |
| 7 | David Deitrick | 0.957 | 0.914 | 0.354 |
| 8 | Don Davis | 0.952 | 0.904 | 0.395 |
| 9 | Jeff Easley | 0.939 | 0.879 | 0.351 |
| 10 | Keith Parkinson | 0.938 | 0.877 | 0.388 |
| 11 | Ed Emshwiller | 0.934 | 0.868 | 0.326 |
| 12 | Frank Kelly Freas | 0.905 | 0.810 | 0.379 |
| 13 | Larry Elmore | 0.866 | 0.733 | 0.251 |
| 14 | David Trampier | 0.797 | 0.595 | 0.284 |
| 15 | John Schoenherr | 0.746 | 0.520 | 0.243 |
| 16 | Frank Frazetta | 0.684 | 0.547 | 0.205 |
| 17 | Greg Hildebrandt | 0.534 | 0.412 | 0.164 |
| 18 | Rick Guidice | 0.364 | 0.263 | 0.116 |
| 19 | Chris Foss | 0.303 | 0.204 | 0.100 |
| 20 | Gino D'Achille | 0.208 | 0.107 | 0.077 |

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
| 9 | Gino D'Achille | 0.599 | 0.522 | 0.169 |
| 10 | John Berkeley | 0.595 | 0.515 | 0.169 |
| 11 | John Schoenherr | 0.584 | 0.519 | 0.162 |
| 12 | Keith Parkinson | 0.574 | 0.490 | 0.165 |
| 13 | Rick Guidice | 0.570 | 0.493 | 0.162 |
| 14 | David Deitrick | 0.539 | 0.463 | 0.154 |
| 15 | Richard Powers | 0.516 | 0.440 | 0.148 |
| 16 | Greg Hildebrandt | 0.484 | 0.398 | 0.143 |
| 17 | Don Davis | 0.396 | 0.304 | 0.122 |
| 18 | Jeff Easley | 0.391 | 0.321 | 0.115 |
| 19 | Paul Lehr | 0.384 | 0.320 | 0.112 |
| 20 | Jack Gaughan | 0.285 | 0.197 | 0.093 |

## Medieval Fantasy Illustration

**Exports:** `exports/ArtistPresenceIndex/medieval_fantasy_illustration` · baseline `00_baseline__MedievalFantasyIllustration.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.847 | 0.760 | 0.233 |
| 2 | Don Davis | 0.784 | 0.654 | 0.229 |
| 3 | Frank Kelly Freas | 0.770 | 0.677 | 0.216 |
| 4 | Rick Guidice | 0.767 | 0.637 | 0.224 |
| 5 | David Deitrick | 0.767 | 0.649 | 0.221 |
| 6 | Larry Elmore | 0.765 | 0.682 | 0.212 |
| 7 | John Schoenherr | 0.760 | 0.639 | 0.221 |
| 8 | John Berkeley | 0.756 | 0.625 | 0.222 |
| 9 | Jack Gaughan | 0.748 | 0.626 | 0.218 |
| 10 | Chris Foss | 0.748 | 0.665 | 0.208 |
| 11 | Keith Parkinson | 0.746 | 0.610 | 0.220 |
| 12 | Jeff Easley | 0.740 | 0.626 | 0.213 |
| 13 | Paul Lehr | 0.740 | 0.634 | 0.211 |
| 14 | Greg Hildebrandt | 0.733 | 0.631 | 0.209 |
| 15 | Clyde Caldwell | 0.726 | 0.601 | 0.213 |
| 16 | David Trampier | 0.724 | 0.633 | 0.204 |
| 17 | Ed Emshwiller | 0.722 | 0.641 | 0.201 |
| 18 | Gino D'Achille | 0.705 | 0.579 | 0.208 |
| 19 | Barbara Remington | 0.704 | 0.598 | 0.202 |
| 20 | Richard Powers | 0.686 | 0.562 | 0.203 |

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
| 9 | Rick Guidice | 0.607 | 0.489 | 0.181 |
| 10 | David Trampier | 0.557 | 0.439 | 0.169 |
| 11 | Keith Parkinson | 0.482 | 0.345 | 0.155 |
| 12 | Paul Lehr | 0.416 | 0.306 | 0.131 |
| 13 | Jack Gaughan | 0.383 | 0.256 | 0.128 |
| 14 | John Schoenherr | 0.380 | 0.250 | 0.128 |
| 15 | Don Davis | 0.353 | 0.240 | 0.117 |
| 16 | David Deitrick | 0.351 | 0.239 | 0.116 |
| 17 | Jeff Easley | 0.350 | 0.228 | 0.118 |
| 18 | Gino D'Achille | 0.330 | 0.201 | 0.115 |
| 19 | John Berkeley | 0.330 | 0.206 | 0.113 |
| 20 | Clyde Caldwell | 0.317 | 0.196 | 0.109 |

## Abstract Painting

**Exports:** `exports/ArtistPresenceIndex/abstract_painting` · baseline `00_baseline__AbstractPainting.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Kelly Freas | 1.000 | 1.004 | 0.267 |
| 2 | Ed Emshwiller | 0.972 | 0.944 | 0.258 |
| 3 | Frank Frazetta | 0.767 | 0.713 | 0.205 |
| 4 | Jack Gaughan | 0.699 | 0.624 | 0.194 |
| 5 | Gino D'Achille | 0.637 | 0.525 | 0.187 |
| 6 | John Schoenherr | 0.513 | 0.393 | 0.159 |
| 7 | Chris Foss | 0.450 | 0.362 | 0.134 |
| 8 | Greg Hildebrandt | 0.439 | 0.349 | 0.132 |
| 9 | Richard Powers | 0.431 | 0.343 | 0.130 |
| 10 | Jeff Easley | 0.395 | 0.276 | 0.129 |
| 11 | David Deitrick | 0.376 | 0.274 | 0.120 |
| 12 | David Trampier | 0.371 | 0.253 | 0.122 |
| 13 | Keith Parkinson | 0.371 | 0.267 | 0.118 |
| 14 | Larry Elmore | 0.370 | 0.261 | 0.120 |
| 15 | John Berkeley | 0.348 | 0.257 | 0.110 |
| 16 | Barbara Remington | 0.345 | 0.219 | 0.118 |
| 17 | Rick Guidice | 0.293 | 0.202 | 0.096 |
| 18 | Don Davis | 0.258 | 0.155 | 0.090 |
| 19 | Clyde Caldwell | 0.193 | 0.100 | 0.072 |
| 20 | Paul Lehr | 0.172 | 0.079 | 0.066 |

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
| 8 | Rick Guidice | 0.709 | 0.751 | 0.167 |
| 9 | Richard Powers | 0.708 | 0.759 | 0.164 |
| 10 | John Berkeley | 0.703 | 0.733 | 0.168 |
| 11 | Keith Parkinson | 0.702 | 0.788 | 0.154 |
| 12 | David Trampier | 0.700 | 0.748 | 0.163 |
| 13 | Barbara Remington | 0.697 | 0.743 | 0.163 |
| 14 | Gino D'Achille | 0.697 | 0.650 | 0.186 |
| 15 | John Schoenherr | 0.678 | 0.752 | 0.151 |
| 16 | Don Davis | 0.662 | 0.717 | 0.151 |
| 17 | Greg Hildebrandt | 0.660 | 0.650 | 0.167 |
| 18 | David Deitrick | 0.658 | 0.681 | 0.159 |
| 19 | Paul Lehr | 0.642 | 0.670 | 0.153 |
| 20 | Jack Gaughan | 0.611 | 0.662 | 0.140 |

## Still Life

**Exports:** `exports/ArtistPresenceIndex/still_life` · baseline `00_baseline__StillLife.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Gino D'Achille | 0.582 | 0.533 | 0.158 |
| 2 | Frank Kelly Freas | 0.550 | 0.498 | 0.151 |
| 3 | Clyde Caldwell | 0.539 | 0.479 | 0.150 |
| 4 | Don Davis | 0.527 | 0.453 | 0.150 |
| 5 | Chris Foss | 0.507 | 0.442 | 0.143 |
| 6 | Ed Emshwiller | 0.499 | 0.451 | 0.137 |
| 7 | Barbara Remington | 0.492 | 0.439 | 0.136 |
| 8 | David Trampier | 0.490 | 0.430 | 0.138 |
| 9 | Paul Lehr | 0.489 | 0.415 | 0.141 |
| 10 | Richard Powers | 0.474 | 0.419 | 0.132 |
| 11 | Jeff Easley | 0.469 | 0.429 | 0.127 |
| 12 | Jack Gaughan | 0.457 | 0.402 | 0.128 |
| 13 | John Berkeley | 0.454 | 0.398 | 0.128 |
| 14 | Frank Frazetta | 0.448 | 0.390 | 0.126 |
| 15 | Keith Parkinson | 0.438 | 0.357 | 0.130 |
| 16 | Larry Elmore | 0.431 | 0.377 | 0.121 |
| 17 | David Deitrick | 0.408 | 0.346 | 0.118 |
| 18 | John Schoenherr | 0.395 | 0.336 | 0.113 |
| 19 | Rick Guidice | 0.377 | 0.309 | 0.111 |
| 20 | Greg Hildebrandt | 0.333 | 0.266 | 0.100 |

## Color Study

**Exports:** `exports/ArtistPresenceIndex/color_study` · baseline `00_baseline__ColorStudy.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | John Berkeley | 1.000 | 1.033 | 0.459 |
| 2 | Richard Powers | 1.000 | 1.093 | 0.468 |
| 3 | Paul Lehr | 1.000 | 1.001 | 0.447 |
| 4 | Don Davis | 0.999 | 0.998 | 0.439 |
| 5 | Clyde Caldwell | 0.984 | 0.968 | 0.455 |
| 6 | David Trampier | 0.984 | 0.968 | 0.414 |
| 7 | Ed Emshwiller | 0.976 | 0.953 | 0.411 |
| 8 | Gino D'Achille | 0.968 | 0.935 | 0.414 |
| 9 | David Deitrick | 0.967 | 0.934 | 0.414 |
| 10 | Keith Parkinson | 0.961 | 0.923 | 0.419 |
| 11 | Chris Foss | 0.955 | 0.911 | 0.382 |
| 12 | Barbara Remington | 0.948 | 0.895 | 0.391 |
| 13 | Jeff Easley | 0.938 | 0.876 | 0.396 |
| 14 | Larry Elmore | 0.938 | 0.876 | 0.382 |
| 15 | Jack Gaughan | 0.935 | 0.870 | 0.386 |
| 16 | John Schoenherr | 0.930 | 0.861 | 0.380 |
| 17 | Frank Frazetta | 0.930 | 0.861 | 0.358 |
| 18 | Rick Guidice | 0.929 | 0.858 | 0.391 |
| 19 | Frank Kelly Freas | 0.923 | 0.846 | 0.361 |
| 20 | Greg Hildebrandt | 0.884 | 0.769 | 0.338 |

## Technical Drawing

**Exports:** `exports/ArtistPresenceIndex/technical_drawing` · baseline `00_baseline__TechnicalDrawing.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.916 | 0.833 | 0.270 |
| 2 | Chris Foss | 0.906 | 0.841 | 0.243 |
| 3 | Greg Hildebrandt | 0.894 | 0.839 | 0.237 |
| 4 | David Deitrick | 0.854 | 0.844 | 0.216 |
| 5 | John Berkeley | 0.835 | 0.831 | 0.210 |
| 6 | Larry Elmore | 0.834 | 0.799 | 0.217 |
| 7 | Frank Kelly Freas | 0.833 | 0.846 | 0.205 |
| 8 | Ed Emshwiller | 0.829 | 0.841 | 0.204 |
| 9 | John Schoenherr | 0.826 | 0.823 | 0.207 |
| 10 | Barbara Remington | 0.807 | 0.803 | 0.203 |
| 11 | Paul Lehr | 0.807 | 0.827 | 0.197 |
| 12 | Don Davis | 0.806 | 0.819 | 0.198 |
| 13 | Clyde Caldwell | 0.804 | 0.828 | 0.195 |
| 14 | Jeff Easley | 0.804 | 0.785 | 0.206 |
| 15 | Richard Powers | 0.792 | 0.827 | 0.189 |
| 16 | Jack Gaughan | 0.785 | 0.851 | 0.180 |
| 17 | Gino D'Achille | 0.775 | 0.797 | 0.188 |
| 18 | Rick Guidice | 0.774 | 0.798 | 0.188 |
| 19 | Keith Parkinson | 0.755 | 0.864 | 0.161 |
| 20 | David Trampier | 0.741 | 0.833 | 0.162 |

## Squash and Stretch Animation

**Exports:** `exports/ArtistPresenceIndex/squash_and_stretch_animation` · baseline `00_baseline__SquashandStretchAnimation.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Ed Emshwiller | 0.891 | 0.866 | 0.229 |
| 2 | Chris Foss | 0.856 | 0.818 | 0.223 |
| 3 | Jack Gaughan | 0.847 | 0.799 | 0.223 |
| 4 | Frank Frazetta | 0.836 | 0.727 | 0.236 |
| 5 | Gino D'Achille | 0.823 | 0.725 | 0.230 |
| 6 | Frank Kelly Freas | 0.821 | 0.707 | 0.234 |
| 7 | Barbara Remington | 0.815 | 0.761 | 0.218 |
| 8 | Greg Hildebrandt | 0.771 | 0.703 | 0.210 |
| 9 | John Berkeley | 0.765 | 0.667 | 0.216 |
| 10 | Rick Guidice | 0.752 | 0.682 | 0.205 |
| 11 | Jeff Easley | 0.683 | 0.562 | 0.201 |
| 12 | Richard Powers | 0.669 | 0.603 | 0.184 |
| 13 | Clyde Caldwell | 0.662 | 0.568 | 0.189 |
| 14 | Larry Elmore | 0.628 | 0.528 | 0.182 |
| 15 | Paul Lehr | 0.619 | 0.500 | 0.184 |
| 16 | Keith Parkinson | 0.610 | 0.514 | 0.176 |
| 17 | David Trampier | 0.608 | 0.510 | 0.176 |
| 18 | John Schoenherr | 0.592 | 0.497 | 0.172 |
| 19 | Don Davis | 0.580 | 0.466 | 0.173 |
| 20 | David Deitrick | 0.521 | 0.421 | 0.155 |

## Character Study

**Exports:** `exports/ArtistPresenceIndex/character_study` · baseline `00_baseline__CharacterStudy.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Frank Frazetta | 0.841 | 0.681 | 0.356 |
| 2 | Clyde Caldwell | 0.839 | 0.679 | 0.391 |
| 3 | Chris Foss | 0.806 | 0.612 | 0.336 |
| 4 | Frank Kelly Freas | 0.748 | 0.508 | 0.247 |
| 5 | Keith Parkinson | 0.666 | 0.468 | 0.216 |
| 6 | Don Davis | 0.643 | 0.429 | 0.214 |
| 7 | Paul Lehr | 0.633 | 0.431 | 0.209 |
| 8 | Richard Powers | 0.607 | 0.393 | 0.205 |
| 9 | Jack Gaughan | 0.598 | 0.421 | 0.194 |
| 10 | Greg Hildebrandt | 0.571 | 0.376 | 0.191 |
| 11 | Jeff Easley | 0.568 | 0.393 | 0.186 |
| 12 | Ed Emshwiller | 0.525 | 0.342 | 0.177 |
| 13 | John Berkeley | 0.484 | 0.304 | 0.166 |
| 14 | Gino D'Achille | 0.477 | 0.317 | 0.159 |
| 15 | John Schoenherr | 0.431 | 0.282 | 0.145 |
| 16 | David Trampier | 0.411 | 0.275 | 0.137 |
| 17 | Barbara Remington | 0.406 | 0.273 | 0.135 |
| 18 | David Deitrick | 0.388 | 0.259 | 0.129 |
| 19 | Larry Elmore | 0.367 | 0.245 | 0.122 |
| 20 | Rick Guidice | 0.359 | 0.234 | 0.121 |

## Pastoral Scene

**Exports:** `exports/ArtistPresenceIndex/pastoral_scene` · baseline `00_baseline__PastoralScene.png`

| Rank | Artist | Δ | 1−SSIM | MAD |
|------|--------|-----|--------|-------|
| 1 | Chris Foss | 0.870 | 0.775 | 0.241 |
| 2 | Frank Kelly Freas | 0.651 | 0.541 | 0.190 |
| 3 | Larry Elmore | 0.431 | 0.284 | 0.144 |
| 4 | Greg Hildebrandt | 0.426 | 0.303 | 0.137 |
| 5 | Frank Frazetta | 0.390 | 0.259 | 0.130 |
| 6 | Rick Guidice | 0.329 | 0.208 | 0.112 |
| 7 | Ed Emshwiller | 0.297 | 0.168 | 0.107 |
| 8 | Jeff Easley | 0.292 | 0.192 | 0.098 |
| 9 | Barbara Remington | 0.259 | 0.146 | 0.093 |
| 10 | Richard Powers | 0.252 | 0.150 | 0.089 |
| 11 | John Berkeley | 0.246 | 0.150 | 0.086 |
| 12 | Jack Gaughan | 0.246 | 0.130 | 0.090 |
| 13 | David Deitrick | 0.246 | 0.147 | 0.086 |
| 14 | Paul Lehr | 0.245 | 0.148 | 0.086 |
| 15 | John Schoenherr | 0.240 | 0.138 | 0.085 |
| 16 | David Trampier | 0.238 | 0.129 | 0.087 |
| 17 | Gino D'Achille | 0.238 | 0.133 | 0.086 |
| 18 | Don Davis | 0.210 | 0.110 | 0.078 |
| 19 | Keith Parkinson | 0.199 | 0.099 | 0.074 |
| 20 | Clyde Caldwell | 0.196 | 0.097 | 0.074 |

## Cross-Style top knives

| Style | #1 | #2 | #3 | Weakest |
|-------|----|----|----|---------|
| Science Fiction Illustration | Frank Kelly Freas (0.726) | Frank Frazetta (0.724) | Ed Emshwiller (0.723) | Don Davis (0.459) |
| Fantasy Illustration | Frank Frazetta (0.947) | John Berkeley (0.908) | Paul Lehr (0.905) | Gino D'Achille (0.458) |
| Fantasy Illustration, Black and White line art | David Deitrick (0.992) | Barbara Remington (0.978) | Jack Gaughan (0.969) | Clyde Caldwell (0.759) |
| Science Fiction Illustration, Black and White line art | Keith Parkinson (1.000) | Frank Frazetta (0.999) | Clyde Caldwell (0.990) | David Deitrick (0.382) |
| Pulp Fantasy Illustration | Frank Kelly Freas (0.896) | Frank Frazetta (0.884) | Chris Foss (0.883) | Gino D'Achille (0.417) |
| Dark Fantasy Illustration | Frank Frazetta (0.567) | Chris Foss (0.387) | Richard Powers (0.308) | David Deitrick (0.138) |
| High Fantasy Illustration | Frank Frazetta (0.926) | Frank Kelly Freas (0.916) | Chris Foss (0.912) | David Deitrick (0.258) |
| Fairytale Fantasy Illustration | Frank Frazetta (0.776) | Barbara Remington (0.761) | Greg Hildebrandt (0.698) | Gino D'Achille (0.555) |
| Fairy Fantasy Illustration | Frank Frazetta (0.958) | Chris Foss (0.718) | Frank Kelly Freas (0.629) | Jack Gaughan (0.247) |
| Dragon Fantasy Illustration | Clyde Caldwell (0.973) | Jack Gaughan (0.967) | Barbara Remington (0.965) | Gino D'Achille (0.208) |
| Heroic Fantasy Illustration | Frank Kelly Freas (0.853) | David Trampier (0.779) | Frank Frazetta (0.774) | Jack Gaughan (0.285) |
| Medieval Fantasy Illustration | Frank Frazetta (0.847) | Don Davis (0.784) | Frank Kelly Freas (0.770) | Richard Powers (0.686) |
| Mythic Fantasy Illustration | Frank Kelly Freas (0.956) | Frank Frazetta (0.900) | Larry Elmore (0.879) | Clyde Caldwell (0.317) |
| Abstract Painting | Frank Kelly Freas (1.000) | Ed Emshwiller (0.972) | Frank Frazetta (0.767) | Paul Lehr (0.172) |
| Figure Drawing | Frank Frazetta (0.892) | Clyde Caldwell (0.811) | Jeff Easley (0.786) | Jack Gaughan (0.611) |
| Still Life | Gino D'Achille (0.582) | Frank Kelly Freas (0.550) | Clyde Caldwell (0.539) | Greg Hildebrandt (0.333) |
| Color Study | John Berkeley (1.000) | Richard Powers (1.000) | Paul Lehr (1.000) | Greg Hildebrandt (0.884) |
| Technical Drawing | Frank Frazetta (0.916) | Chris Foss (0.906) | Greg Hildebrandt (0.894) | David Trampier (0.741) |
| Squash and Stretch Animation | Ed Emshwiller (0.891) | Chris Foss (0.856) | Jack Gaughan (0.847) | David Deitrick (0.521) |
| Character Study | Frank Frazetta (0.841) | Clyde Caldwell (0.839) | Chris Foss (0.806) | Rick Guidice (0.359) |
| Pastoral Scene | Chris Foss (0.870) | Frank Kelly Freas (0.651) | Larry Elmore (0.431) | Clyde Caldwell (0.196) |

