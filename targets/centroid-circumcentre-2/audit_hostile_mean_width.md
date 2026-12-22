Curated by Paata Ivanisvili

# Hostile audit of `targets/centroid-circumcentre-2/IDEA_mean_width.md` (N121; mean width for every d ≥ 4; Theorem 2 on |g−o|/R)

File audited: md5 d07d7bd7f34cabca6614989c20c963d1 (frozen by its author at 11:30 PT). Base, called [B]: `targets/centroid-circumcentre-3/blind_reconstruction_A2.md`, md5 3334b871830cb59d6b2289f762c14049, Sections 2 and 4. Tuesday 22 December 2026, start 11:27 PT, first version 11:33 PT, **FINAL 11:54 PT**. Programs: `code_audit_mean_width/`.

*Version.* I started with md5 b52d1ad25996baeff5c0450c977064cd (11:27 PT) and compared the two versions. Theorems 1 and 2 and Sections 2–5 are the same, except that the new version excludes r = 1 with a proof; I had found this gap independently. Section 6 (d = 3) no longer claims numerical evidence and now says "inconclusive".
*Disclosure.* I read [B] because the task names it as the base, and the verdict lines of `centroid-circumcentre/blind_reconstruction_A3.md` and `_B3.md` for the status of the bound c_dR. I am also the auditor of `centroid-circumcentre-3`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1: \|g−o\| < κ_d·w̄(K) for **every** convex body, d ≥ 7 ([B], Section 4) | **VALID**, by hand |
| Theorem 1, d = 4, 5, 6 | **VALID**, computer-assisted; every inequality proved again by my own program in ball arithmetic, on the whole parameter domain |
| Theorem 2 (a) (every d ≥ 2, also the sharper form with t) | **VALID**, by hand |
| Theorem 2 (b) (C_2,…,C_6) | **VALID WITH FIX F1**: the author's check of (3.2) is in double precision and is not a proof; `prove_poly.py` proves (3.2) rigorously with the same coefficients |

Novelty: new as far as I can tell (Section 6). N121 stays partial; for this pair and the mean width only d = 3 (and the sharp constant for d = 2) stays open.

## 2. The computer part

| Inequality | Author's check | My proof |
|---|---|---|
| (3.2), d = 2,…,6, all unit p, all \|y\| ≤ 1 | second order Taylor bounds on cells, **double precision**, margin 10^{−9} | `prove_poly.py`: exact rational Fourier coefficients, exact rational bounds of the second derivatives, value and gradient in ball arithmetic; both end points \|y\|² = 1 and \|y\|² = R²; angles [0,π]×[0,2π], R ∈ [0,1]. **P > 0 proved** in all ten cases (22 856 to 102 392 cells) |
| (5.2), Case 1, 1 ≤ r ≤ r_d(.05) | ball arithmetic | `prove_width.py`: interval Riemann sums for A_1, A_1′; the three pieces of [−1,1]. **Proved** |
| Case 2, r_d(.05) ≤ r ≤ r_c, −1+ε_d(r) ≤ τ ≤ 1 | ball arithmetic, closed form in m | `prove_width.py`: angle x = arccos τ, other primitives, values at 72 600 points, explicit Lipschitz constants in x and r. **Proved**, smallest margin .0035 |

*Boundary cases.* τ = 1 is the point x = 0 and is regular in my formulas. τ = −1 does not occur, since r > 1 gives ε_d(r) > 0; for τ → −1 the chord argument in Case 1 is right. The two cases overlap at r_d(.05) = 1.01006, 1.00838, 1.00717, and Case 2 is proved up to 1.1612, 1.1323, 1.1151, beyond r_c. The conditions of function 2 (s ≤ b′/(1−ϱ/d), σ < d) hold for r ≥ 1.
*The author's programs.* Both give the stored output again. `check_width.py` is rigorous; it ignores the flag for analyticity in the integration routine, but this does no harm: a rectangle that meets the cut of the power function contains the branch point, and then the enclosure is infinite and is rejected.

## 3. Line-by-line notes

**[B], Section 2.** Lemma 1: the four cases and the decomposition of the sum recomputed. Lemma 2: (2.2) recomputed, quadrature 2·10^{−11}. Lemma 3: series, monotonicity of I and D, the table (all 11 sums ≥ .0201 in ball arithmetic). Theorem A: the step |x| < 1. Lemma 4: right.
**[B], Section 4.** The three coefficients are positive exactly from d = 7 on (0.17·6 = 1.02 > 1; the best constant .1884 in Lemma 3 would give d ≥ 7 as well). ε = B = δ = 0 forces [−v,v] ⊂ K, and then M(K) > 1. Right. By-product: Proposition 6 of `centroid-circumcentre-3` holds with c_0 = 1/6.
**Section 2.** (2.1) also holds for p ∈ ∂K. (2.2) recomputed.
**Section 3 (a).** (3.1), Σλ_jw_jw_j^T ≤ I (trace of the part on v^⊥ ≤ 1), ⟨p_j−g,p_j−v⟩ = (1+G)(1−τ_j): right, also if some p_j = v.
**Section 3 (b).** F_p is linear in p, so the terms cancel; the sign of c_0 is right. P is affine in |y|² for fixed ⟨p,v⟩, ⟨y,v⟩, ⟨y,p⟩, so the two end points suffice.
**Section 4.** W is increasing in both variables, so the averaging of [B] applies. (4.2): both forms recomputed. Function 1: both cases recomputed. Function 2: g_+′, g_−′, the contact curve, and all four sign cases of the comparison recomputed. Tested at 400 000 points (α,β) for each of 16 pairs (d,r): no violation.
**Section 5.** r ≥ M(K) > 1 is contradicted in both cases. A(τ;r) increases in r and is convex in τ. The values c for the slopes need no proof, because Σλ_jτ_j = 0.
**Section 6.** Not a claim. No theorem uses it.

## 4. Tests on bodies (evidence only)

`check_bodies.py`: stochastic ascent for |g−o|/(κ_dw̄(K)) and for |g−o|/R with general contact sets: largest quotients .915, .951, .812, .666 for d = 3, 4, 5, 6 (claimed < 1 for d ≥ 4); Theorem 2 never violated. `check_lower_bound.py`: M(K) ≥ Σλ_jJ_φ(τ_j) for 24 000 bodies in R³ with exact formulas: no violation (up to 10^{−5}, quadrature).
*Disclosure:* a first version of this comparison gave −.015 in R³. The cause was my test: it used r = 1 for bodies with r < 1, and then the points q_j are not in K. With the true r the inequality holds.

## 5. Relation to the other results on N121

- *Mean width.* Theorem 1 contains Theorem 11 (a), (b) of `constructor_A_part5.md` (d ≥ 20, or diam K = 2R) and Theorem 5 (a), (b) of `centroid-circumcentre-3/constructor_A2.md` (d ≥ d_0). Optimality of κ_d (needles) and the counterexample for d = 2 are there and were audited.
- *Circumradius.* |g−o| < c_dR (c_4 = .68964, c_5 = .74812, c_6 = .78840) is stronger than Theorem 2 for d ≥ 3; it is Theorem 10 of `centroid-circumcentre/constructor_A3.md` (audit: valid) and, for d ≤ 9, Theorem 4 of `constructor_A_part2.md` (audit: valid). For d = 2 the sharp constant is known (Dutkevich, Scott). If that bound is recorded, Theorem 2 (b) is not needed: r_c becomes 1.149, 1.122, 1.104, inside the range that I proved. The form of (a) with t is needed in any case, for (5.1). Theorem 2 (a) improves √((d−1)/(d+1)) on the present sheet, with a short proof by hand.

## 6. Literature

Web search 11:45 PT, and the searches of this morning for the same pair: only the planar papers. The inclusion K−g ⊂ √(d(d+2))·(inertia ellipsoid) is known (Kannan–Lovász–Simonovits), as the text says. *Verdict:* Theorem 1: new as far as I can tell. Theorem 2: new for d ≥ 3 as far as I can tell, but not sharp.

## 7. Fixes and remarks

- **F1 (required).** For (3.2) cite `code_audit_mean_width/prove_poly.py` in place of the check in double precision.
- *For the record.* For 4 ≤ d ≤ 19 and general bodies there is so far **one** proof and this audit. A second, blind proof is needed before "verified" can stand on the sheet. (For d ≥ 20, part 5 is an independent proof.)

## 8. Accepted wording for the sheet

"Let d ≥ 4. For every convex body K ⊂ R^d, |g−o| < ((d−1)/(2(d+1)γ_d))·w̄(K). The constant is sharp (thin cones that converge to a segment). For d = 2 the inequality is false. For d = 4, 5, 6 the proof uses inequalities between elementary functions of at most three real variables that were verified in ball arithmetic. Open: d = 3, and the sharp constant for d = 2."
