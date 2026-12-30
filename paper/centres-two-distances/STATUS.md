Curated by Paata Ivanisvili

# STATUS: paper/centres-two-distances

**Status: DRAFT, paper audit pending**

"On two distances between centres of a convex body in every dimension". Version 0.1, 30 December 2026, 04:45 PT. Problem N121, dimensions d ≥ 3: the pairs Steiner point, incentre and boundary centroid, circumcentre; sizes: circumradius and diameter.

| | |
|---|---|
| Pages | 16 |
| `main.tex` | md5 `ff4240fe5f7b2bd0ad9c0fcb5cd930c2` |
| `main.pdf` | md5 `b759785ee15e7a090b4219636f53b8a7` |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no undefined references, no overfull boxes |

## Results and sources

| Result | Source of the proof in the paper (md5) | Hostile audit | Blind reconstruction |
|---|---|---|---|
| Theorem 1 (s, i; R and diameter; every d ≥ 3; new: d ≥ 8) | the blind reader's proof, by hand: `targets/centres-steiner-incentre-all-dimensions/blind_reconstruction.md` (c926fc11d8ed141abf26203eb0c4cc66). The first proof (constructor, with ball arithmetic for 8 ≤ d ≤ 1001) is in `constructor_A.md` there | first proof VALID, two justifications of one line added in `ERRATA.md` of the target | PROVED, level 1 |
| Theorem 2 (b, o; circumradius) | lower bound: both sources agree; "attained": new short proof of Lemma 3.2; upper bound d/(d+1): constructor's second text, Theorem 5 (see item 0 below) | VALID (with the weaker upper bound (d²−d+√(2d))/(d²+1)) | PROVED, level 1 (the same) |
| Theorem 3 (b, o; diameter) | blind reader's vector field, simplified (see below); (c) both sources | VALID | PROVED, level 1 |
| Theorem 4 (extremal bodies) | (a), (b): constructor's identity (6.2) and estimates; (c): blind reader | VALID | PROVED, level 1 |

Theorems 2 to 4: `targets/centres-boundary-circumcentre/` (`constructor_A.md`, b837fbd374aa1eab6beca6daab2be2e1; `audit_hostile.md`, 82cd8898491835493e5c67d3ca0bbb5d; `blind_reconstruction.md`, 55385d002e00db2e26bec0f8b7401b79).

Quoted from other papers: `paper/centres-higher-dimensions` (draft, version 0.1, main.tex ca0748e54733ba67020b91bb4e8008cb): Theorem 4, Theorem 5(a) (sharpness, monotonicity of 𝓔_m), Theorem 5(b) (3 ≤ d ≤ 7), proof of Lemma 8.1, Table 2. `paper/centres-of-convex-bodies` (final): Theorem 2, Theorem 4, Section 10. `paper/centres-planar-table` (final): Theorem 1. The numbers of the theorems in the long paper must be compared again when its audit is finished.

## New proofs or steps that are in none of the audited texts

0. **Upper bound β_d < d/(d+1) in Theorem 2.** It is Theorem 5 of the constructor's second text (`constructor_A2.md`, md5 9a4303f6282060001a975897736a12bc, 04:22 PT). The hostile audit and the blind reconstruction of that text started at 04:40 PT. The proof has five lines (Section 4.1); the integrator derived it again. It is stronger than the bound in the audited text.
1. **Lemma 3.2 (bodies that become flat).** By Cauchy's formula b is a mean of centroids of projections; the audited texts use a density with a concave root instead (Lemma 1.1 of the constructor, Lemma D of the blind reader).
2. **Proposition 5.1.** The blind reader truncates the quadratic weights. Here only the contact points with ⟨p_j, v⟩ ≤ d^(−1/2) are used (idea of the constructor), the rest is absorbed by κa_*, and the function G has a bounded support. So no truncation and no moment estimates are needed.
3. **Remark 4.1.** Explicit lower bounds for β_3, …, β_6 from the wedges (program `code/wedge.py`, ball arithmetic).
4. **Section 6, remark.** The inequality ⟨x, v⟩ ≥ (d − 1)β_d/d on spherical parts is an addition of the hostile auditor (7.4 of his report), read by the integrator.

## Points for the auditor

1. Section 2.1: signs in Lemma 2.1, the case ϑ = α + π/2; the formulas (2.3) against (1.1).
2. Lemma 2.2: the first crossing argument on (π/4, π/3]; m = 7 is the critical case in (b).
3. Proposition 2.4: Step 2 (adding the point −e), Step 3 (for fixed κ the restriction of the support function belongs to a convex body in ℝ^(d−1)), Step 5 (the mean ½γ_dW).
4. Lemma 2.5: the three cases of parity. Lemma 2.7: the coupling of the two laws. Lemma 2.8: d = 10 is the closest case (0.5106 against 0.524).
5. Lemma 3.1 (degree argument, area formula) and Lemma 3.2 (uniformity in u; no use of the dimension of L except ≤ d − 1).
6. Section 4.1: the case of equality. Section 4.2: the orders in ε. Section 5: the three cases of (5.6), the estimates (i) to (iii), where A is bounded.
7. Section 6.2: (6.3) and the inequality for a_t. Section 6.3: the graph near p.
8. Quotations and theorem numbers.

## Checks made by the integrator

`code/numbers.py` (all explicit numbers of Section 2, ball arithmetic): ALL TRUE. `code/wedge.py`: ALL TRUE; for d = 3 the value 0.52573 agrees with the centroid of the surface of a convex hull of 192,802 points. The multiplier identity of Lemma 2.3 was compared numerically for m = 2, 3, 5, 7, 8, 12. The formula for div_T Y and the estimates (i) to (iii) in Section 5 were compared with finite differences at 200 random points. The values in Section 7.1 were computed again with an own program (0.5274, 0.6430, 0.7163, 0.7655).
