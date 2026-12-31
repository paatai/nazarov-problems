Curated by Paata Ivanisvili

# STATUS: target centres-diameter-circumcentre (problem N121, centroid and circumcentre relative to the diameter)

30 December 2026, 17:43 PT. N121 is **partial**. The entry c(K), o, diam K in Table 2 of the sheet stays **open for every d ≥ 4**. All checks were made by automated readers, not by human referees.

Notation: g centroid, o centre and R radius of the smallest ball that contains K; Δ_d = sup |g−o|/diam K; h*_d is the number in Theorem K of the sheet; c_d is the sharp constant in |g−o| < c_d R. Contact points are the points of K on the boundary of this ball. "Level 1": the blind reader had only statements.

| Text | What it proves | Hostile audit | Blind reader | Where |
|---|---|---|---|---|
| `constructor_A.md` (Part 1) | every d ≥ 2: h*_d is the sharp constant for the component of g−o that is orthogonal to contact points with o in their convex hull; so Δ_d ≥ h*_d | valid; four remarks corrected | level 1 | sheet, Theorem K(a) to (c); `paper/centres-circumcentre-high-dimensions`, Theorem 5 (final) |
| `constructor_A_part2.md` | h*_d ≤ Δ_d ≤ 1.05 h*_d for every d ≥ 4; d = 4: \|g−o\| < (c_4/2) diam K if (diam K)² ≤ 2.8 R². **Computer-assisted** for 4 ≤ d ≤ 48 (certificates in exact arithmetic) | valid | level 1, own certificates | sheet, Theorem K(d), (e); not in a paper |
| `constructor_A_part3.md` | d = 4: the same bound if diam K ≥ (2−ε_0)R; ε_0 is not explicit | valid | level 1, another proof | sheet, Theorem K(e); not in a paper |
| `constructor_A_part4.md` | d = 4: the same bound if o is in the convex hull of at most three contact points (Theorem 19). **Computer-assisted** | valid; all 31 032 certificates verified in exact arithmetic | level 1, another proof, computer-assisted (interval arithmetic) | sheet, Theorem K(e); not in a paper |

## What is open

- **d = 4.** Is Δ_4 = c_4/2 = 0.3448…? We know 0.3448 < Δ_4 ≤ 0.3620. If a body has a larger quotient than c_4/2, then o is not in the convex hull of three of its contact points, so four or five are necessary, and 2.8 R² < (diam K)² < (2−ε_0)² R².
- **d ≥ 5.** The exact value of Δ_d. It is not known whether Δ_d = h*_d for any d ≥ 4.
- The case of five contact points does not follow from a theorem on four contact points (see below).

## Dated correction

30 December 2026, 16:40 PT. The title of Lemma 28 in Part 4, "from five to four contact points", is wrong. The lemma gives four points of a new body inside the ball, not contact points. The lemma itself is right, and the proof of Theorem 19 does not use it. Details: `ERRATA.md`, W.

Verdicts of all checks, md5 sums, runs: `AUDIT.md`. What went where: `INTEGRATION.md`.
