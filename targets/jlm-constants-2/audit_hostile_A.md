Curated by Paata Ivanisvili

# Hostile audit A — target `jlm-constants-2` (problem N076, constants in the Jancovici–Lebowitz–Manificat law)

Audited file: `constructor_A.md`, md5 0f037cabbc70f9c81cb6f989be083db8 (checked before and after the audit). Also read: `blind_statements_A.md` (md5 1c99c8a10523aa7f94959d15f91eb810), `MAIN_READY.txt`, the note `constructor_A2.md` (21:56 PT; it changes no claim and no proof), the sheet `problems/N076-*/problem.tex`, block N076 of `catalog/recheck/sweep2_C1.md`. No other `blind_*` file and no `code_blind_*` folder was opened.
Time of the audit: Monday 21 December 2026, 21:46 PT to 23:50 PT.

Abbreviations: GN18 = Ghosh–Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268; GN19 = Ghosh–Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, arXiv:1609.00084; NS10 = the source (ICM 2010), arXiv:1003.4237; NSV08 = Nazarov–Sodin–Volberg, CMP 284 (2008), arXiv:0707.3863; Kr06 = Krishnapur, J. Stat. Phys. 124 (2006), arXiv:math/0510588; BNPS18 = Buckley–Nishry–Peled–Sodin, Probab. Theory Related Fields 171 (2018) 377–430, arXiv:1602.03076; FL22 = Fenzl–Lambert, IMRN 2022, no. 10, 7420–7494, arXiv:2003.07776; JLM93 = Jancovici–Lebowitz–Manificat, J. Stat. Phys. 72 (1993) 773–787.

## 1. Verdicts

| Claim | Mathematics | Novelty |
|---|---|---|
| **(1)** 1 < α < 2, δ > 0: both one-sided limits of r^{−(3α−2)} log P exist and equal −(2/3)δ³ | **VALID** (every line checked, no gap; numerics agree) | **1 < α ≤ 4/3: NEW AS FAR AS CAN BE DETERMINED** (the upper bound; the lower bound was announced without proof in GN19, GN18). 4/3 < α < 2: constant known (GN18 Thm 5.2, GN19 (8.1), stated for point probabilities; their upper bound is a bound for tail events, so the tail version is implicit) |
| **(2)** α = 2: tail limits −Z_p; L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}) for δ < 1, −Z_{1+δ} for δ ≥ 1 | **VALID**, but must be simplified: the minimum is always Z_{1+δ}, so **L(2,δ) = −Z_{1+δ} for every δ > 0** | **NOT NEW**: contained in GN19, Theorem 6 together with the proof of its upper bound (§4.4), which is carried out for the events {n(r) ≤ pr²} and {n(r) ≥ pr²} |
| Lemma 0, Lemmas 1–3, 5, Propositions 4, 6, (3.1)–(3.4) | **VALID** | known tools; Lemma 3 is a variant of BNPS18, §2.1 and Lemmas 10, 15 (not credited in the file) |
| "Stays open: α = 1 and α = ½" (§9 of the file) | **FIX**: α = ½ is not open | central limit theorem, NS10, Corollary 1.2 |

**Overall: VALID WITH FIXES.** All fixes concern credit, wording and simplification (section 7). No fix touches a proof.

## 2. Does it answer the question on the sheet?
Verbatim (NS10, §1.4.3, last paragraph; compared with the arXiv PDF): "For instance, to show that for α ≤ 2 and for δ > 0 there exists the limit lim_{r→∞} log P{|n(r)−r²| > δr^α}/r^{φ(α)} and to find its value." In §1.4.1: φ(α) = 2α−1 for ½ ≤ α ≤ 1, 3α−2 for 1 ≤ α ≤ 2, 2α for α ≥ 2. Theorem 1.3 there is for α ≥ ½. So the question is a tail question, two-sided, δ > 0 fixed, ½ ≤ α ≤ 2. The same question is in the last section of Nishry's paper arXiv:0903.4970 ("in terms of both α and δ").

| α | status after this target |
|---|---|
| α = ½ | not open: φ(½) = 0, n(r) is asymptotically normal (NS10, Cor. 1.2) and Var n(r) ~ c_1r, so L(½,δ) = log P{\|N(0,1)\| > δ/√c_1} |
| ½ < α < 1 | −δ²/(2c_1): the project's earlier theorem (not re-audited here) |
| α = 1 | **open** (existence and value) |
| 1 < α < 2 | −(2/3)δ³: this target |
| α = 2 | −Z_{1+δ}: follows from GN19; proved again here |
| α > 2 | not part of the question; the normalisation r^{φ(α)} is wrong there: log P{n(r) ≥ r²+γr^α} = −(α/2−1)γ²r^{2α}log r(1+o(1)) (Kr06, Theorem 3) |

The result matches the question (tail events, both signs, real r → ∞). It is not trivial: GN19 (§8.2) and GN18 (§5) say about 1 < a ≤ 4/3 only that the result is "plausible".

## 3. Line-by-line check of the proof
Every item was re-derived on paper.

1. **Lemma 0.** {ψ < ψ(p)} is an interval with ends p, q; integration by parts gives Z_p = ∫_a^b x log x dx; the boundary terms vanish, also at x = 0. q is unique, because x(log x−1) decreases from 0 to −1 on [0,1] and increases to 0 on [1,e]. Correct for p = 0 (q = e) and p ≥ e (q = 0).
2. **(3.1).** −log λ_k = r²ψ(k/r²)+½log(2πk)+ϑ_k: correct, and −log λ_0 = r² exactly.
3. **(3.2).** M_S ~ 2r√(2S) and Σ_S ~ 2(S·Y−Y³/(6r²)) with Y = r√(2S), which is (4√2/3)rS^{3/2}: correct. The error O(M_S·S·√S/r) = O(S²) is o(rS^{3/2}) exactly because S = o(r²).
4. **(3.3), (3.4).** Riemann sum of a function of bounded variation with step r^{−2}: error O(r^{−2}). ψ(1+x) ≤ x² for x ≥ 0: correct.
5. **Lemma 1.** Both signs correct. For the excess, n(t) ≥ n(r) ≥ m on r ≤ t ≤ ρ = √m gives A_ρ−A_r ≥ s_0. The radius ρ = √m is the optimal one. Tested on 1598 random samples (§5).
6. **Lemma 2.** Holds for every ρ > 0, so it may be used with ρ = √m > r. The level is r⁶ in both cases.
7. **Lemma 3.** (a) Averaging over the rotation φ and convexity of exp: correct; no discretisation error arises. (b) Γ is circulant with eigenvalues MΣ_{k≡l}λ_k; any block W of M consecutive integers k ≥ 0 meets each class once. (c) Expansion over subsets J, density of G_J ≤ (π^{|J|}det Γ_J)^{−1}, Fischer's and Hadamard's inequalities with Γ_jj = 1: det Γ ≤ det Γ_J. Correct. (d) ∫_{|w|≤1}|w|^{−τ} = 2π/(2−τ), τ = 2−1/s: gives (1+2s)^M and e^{−2Ms+M}. Correct. Checked against the exact moments for M = 1 and M = 2 (|ρ|² up to 0.99, τ up to 1.999): ratio exact/bound < 1 and → 1 as τ → 2.
8. **Proposition 4.** M ≥ r√(2s)−1 ≥ r needs r(√2−1) ≥ 1; fine for r ≥ 10. ½log(2πk) ≤ log r+C ≤ log M+C: correct, since k ≤ C_Kr² on W. The constant depends on K only. The error is C_K·M_{2s}(1+log s), uniformly in 1 ≤ s ≤ Kr².
9. **Upper bound for all α ∈ (1,2), in particular 1 < α ≤ 4/3.** s = s_0−3log r = (δ²/4)r^{2α−2}(1+o(1)) (uses α > 1), Σ_{2s} = (16/3)rs^{3/2}(1+o(1)) = (2/3)δ³r^{3α−2}(1+o(1)); the error M log s ≍ r^α log r is o(r^{3α−2}) if and only if α > 1. No union bound over radii, no increments of the argument and no independence of increments are used. The point 4/3 plays no role, because the number of sample points is ≍ r^α and not ≍ r².
10. **Lemma 5, Proposition 6.** π²/12 < 1; independence of the ζ_k is used for the product; P{|ζ| ≤ t} = 1−e^{−t²}. The far indices (k > C_2r²) and the indices with r²ψ(k/r²) > Q+(C_3+1)log r cost O(1) in total. The others cost Σ_Q+O(M log r). Correct, also for m = 0.
11. **Lower bounds.** m = ⌊r²+δr^α⌋+1 and m = ⌈r²−δr^α⌉−1 satisfy the strict inequalities. Q = (δ²/2)r^{2α−2}(1+o(1)), Σ_Q = (2/3)δ³r^{3α−2}(1+o(1)). Correct.
12. **Two-sided limit.** max ≤ sum ≤ 2max: correct.

No fatal error and no gap was found.

## 4. The point α = 2
- *Tail versus point probabilities.* {n(r) = ⌊pr²⌋} ⊂ {n(r) ≤ pr²} for p < 1, and {n(r) = ⌈pr²⌉} ⊂ {n(r) ≥ pr²} for p > 1; the upper bound is proved for the tail events. The passage from "≥ (1+δ)r²" to "> (1+δ)r²" uses the continuity of Z_p. Correct.
- *Monotonicity.* Z_p = Φ(ψ(p)) with Φ(c) = ∫_0^∞(c−ψ(x))_+dx, continuous and strictly increasing for c > 0. So Z_p decreases on [0,1] from e²/4 to 0 and increases on [1,∞).
- ***Which one is smaller?*** Always Z_{1+δ}: h(δ) = ψ(1−δ)−ψ(1+δ) has h(0) = 0 and h'(δ) = −log(1−δ²) > 0 on (0,1), hence ψ(1+δ) < ψ(1−δ) and **Z_{1+δ} < Z_{1−δ} for 0 < δ ≤ 1**. (Values: δ = 0.1: 0.000635 < 0.000702; δ = 0.5: 0.0670 < 0.1130; δ = 1: 0.4496 < 1.8473 = e²/4.) So the "min" and the case distinction at δ = 1 are superfluous: **L(2,δ) = −Z_{1+δ} for all δ > 0**; the excess of zeros is always cheaper than the deficiency.
- *δ ≥ 1.* {n(r) < (1−δ)r²} is empty (the inequality is strict, so the hole event does not count at δ = 1). Correct.
- *p = 0.* Z_0 = e²/4 (Nishry's constant). The upper bound by p' ↓ 0 is correct.
- *p ≥ e.* Z_p = ¼p²(2log p−1). Agrees with Kr06 in the formal limit p = r^{α−2}: Z_pr⁴ ~ (α/2−1)r^{2α}log r.

## 5. Numerical checks (own code, folder `code_audit_A/`)
1. **Constants** (`constants_check.py`). ∫(ψ(p)−ψ(x))_+dx, |∫_p^q x log x dx| and the closed form agree to 14 digits for 14 values of p from 0 to 10; Z_0 = e²/4; Z_{1±δ}/((2/3)δ³) → 1 as δ → 0; Z_{1+δ} < Z_{1−δ} for all tested δ ∈ (0,1].
2. **Explicit bracket from the lemmas** (`bracket.py`, exact sums, r ≤ 10⁴; `bracket_large_r.py`, integrals, r ≤ 10⁴⁰). The lemmas give explicit lower and upper bounds for −log P. Divided by (2/3)δ³r^{3α−2} they are (δ = 1, excess; the deficiency gives the same digits for large r):

   | α | r | lower bound (Lemmas 1–3, best M) | upper bound (Lemma 5) |
   |---|---|---|---|
   | 1.1 | 10¹² / 10²⁰ / 10³⁰ | 0.556 / 0.980 / 0.9997 | 2.782 / 1.062 / 1.0009 |
   | 1.2 | 10¹⁰ / 10¹² / 10¹⁶ | 0.987 / 0.9975 / 0.9999 | 1.034 / 1.0064 / 1.0002 |
   | 4/3 | 10⁴ / 10⁶ / 10⁸ | 0.856 / 0.990 / 0.9994 | 1.341 / 1.023 / 1.0014 |

   The convergence is slow for α near 1 (relative error ≍ r^{−(2α−2)}log r, as the proof says), and nothing happens at α = 4/3.
3. **Lemma tests** (`lemma_tests.py`, `check_sec8.py`). Lemma 1 on 1598 random samples: no violation (minimum of A_ρ−s_0−A_r is −1.7·10^{−4}, the quadrature error). Lemma 5 on 1200 samples of Ω_m (6 pairs (r,m)): n(r) = m always. Lemma 3 against exact moments for M = 1, 2: see §3, item 7.
4. **Tail probabilities without any lemma of the proof.** (a) Direct simulation at r = 2 (`direct_mc.py`, 4·10⁵ samples). (b) Multilevel splitting (`split.c`), r = 2, 3, 4: log P = −11.30 for {n(2) ≥ 8} (direct: −10.95 ± 0.38), −44.0 for {n(3) ≥ 18}, −106.8 for {n(3) = 0}, −128.9 for {n(4) ≥ 32}, −30.6 for {n(4) ≤ 8}. All lie inside the bracket of the lemmas; −log P divided by the finite sum T(r,m) = Σ_k(log λ_k−log λ_m)_+ is 1.15, 1.04, 1.04, 1.03, 1.32 (T/r⁴ → Z_p).
   (c) **Exact derivative, sampled in the space of zeros** (`zmc.c`). Scaling gives the identity d log P(E_t)/d log t = 2E[Σ_k k(|ζ_k|²−1) | E_t] for E_t = {n(t) ≥ m} or {n(t) ≤ m}. Conditional sampling is done with the joint density of the zeros of the truncated series, where E_t is a count of |z_j| < t. The claims predict the derivative ±(p−q)²t⁴ for α = 2 (p = m/t²; minus the derivative of Z_pt⁴ at fixed m) and ±4b² for t ≪ |b| ≪ t² (b = m−t²; minus the derivative of (2/3)|b|³/t²), with + for the excess and − for the deficiency. Results:

   | r | b = m−r² | b/r | G (Monte Carlo) | G / finite sum 2Σ_{λ_k>λ_m}(m−k) | G / (±(p−q)²r⁴) | G / (±4b²) |
   |---|---|---|---|---|---|---|
   | 10 | +50 / −50 | 5 | 8743 ± 40 / −11813 ± 46 | 1.000 / 0.985 | 1.016 / 0.971 | 0.874 / 1.181 |
   | 20 | +60 / −60 | 3 | 13600 ± 181 / −14534 ± 150 | 0.969 / 0.969 | 0.991 / 0.958 | 0.944 / 1.009 |
   | 20 | +100 / −100 | 5 | 37157 ± 177 / −43273 ± 244 | 0.992 / 0.995 | 1.005 / 0.989 | 0.929 / 1.082 |
   | 30 | +90 / −90 | 3 | 30380 ± 613 / −33063 ± 418 | 0.954 / 0.993 | 0.969 / 0.986 | 0.938 / 1.020 |
   | 30 | +150 / −150 | 5 | 85817 ± 292 / −94870 ± 685 | 0.996 / 1.003 | 1.006 / 0.995 | 0.954 / 1.054 |
   | 4, 6, 10 | p = 2 | r | 800 ± 4, 3985 ± 12, 30521 ± 79 | 0.985, 0.988, 1.002 | 1.035, 1.019, 1.011 | – |
   | 4, 6, 10 | p = 0 (hole) | r | −1646 ± 5, −8955 ± 22, −71936 ± 127 | 1.003, 1.003, 0.998 | 0.870, 0.935, 0.974 | – |

   Symmetrized over ±b (this removes the odd correction b/r²): (G_+−G_−)/(8b²) =
   1.005 ± 0.004 (r = 20, b = 100), 1.004 ± 0.004 (r = 30, b = 150), 0.977 ± 0.008 (r = 20, b = 60), 0.979 ± 0.012 (r = 30, b = 90). The value at b/r = 5 is 1 within half a percent; the 2 % at b/r = 3 are consistent with a relative correction of order r²/b².

   A constant 1 (lower bound of Kr06) or 1/6 (Ginibre ensemble, FL22, (1.2)) in place of ⅔ would give 1.5 or 0.25 here. For α = 2 the ratios in the sixth column tend to 1, also for the hole event (constant e²/4, not 3e²/4).
   (d) The integral of the measured derivative from r = 7 to r = 4 (`integrate.py`) gives log P{n(4) ≥ 32} = −127.3 ± 1.0; the independent splitting run in (b) gives −128.9 ± 0.6.
   The numerics are evidence only; the proof does not need them.
5. Item 7 of §8 of the audited file: with a finer grid in M the four ratios are 1.213, 1.076, 1.025, 1.008 (the file has 1.21, 1.08, 1.02, 1.00; the last two should read 1.03 and 1.01).

## 6. Novelty and credit
**What is in print (sources opened and read).**
- *α = 2, tail version: in GN19.* Theorem 6 is stated for {n(r) = ⌊pr²⌋}, but §4.4 ("The upper bound in Theorem 6") treats "Case 1. n(r) ≤ pr², where p ∈ [0,1)" and "Case 2. I: n(r) ≥ pr², where p ∈ (1,e). II: n(r) ≥ pr², where p ∈ [e,∞)", and ends with a bound for P[n(r) ≤ pr²] itself, (4.13) and the lines after it (for p > 1: "obtained in a similar way. We leave the details for the reader"). In §7 the events F(p;r) = {n(r) ≤ pr²}, M(p;r) = {n(r) ≥ pr²} are the conditioning events, and "−Z_pr⁴ ≤ log P[F(p;r)]+O(r²log²r)" is used after (7.7). So log P[F(p;r)] = −Z_pr⁴+O(r²log²r) is known, and L(2,δ) follows with the continuity of Z_p. **No uniformity in p is needed**, contrary to the present text of the sheet. Theorem 2 of the audited file is a second, shorter proof.
- *4/3 < α < 2:* GN19, §8.2, (8.1), and GN18, Theorem 5.2: point probabilities exp(−(2/3)|b|³r^{3a−2}(1+o(1))). The method is the same (upper bounds for the tail events with p = 1 ± ar^{b−2}), so the tail version is implicit, but it is not stated.
- *1 < α ≤ 4/3:* "We can actually obtain the lower bound for b ∈ (1,2)" and "It is plausible the result (8.1) holds in the whole range b ∈ (1,2)" (GN19, §8.2; the same in GN18, §5). No upper bound with a constant is in print. Kr06, Theorem 4, has the lower bound with the constant 1 instead of ⅔; NSV08 has exponents only.
- *Tools.* The estimate of P{A_r ≤ −s} by negative moments E Π_j|F(ω^jr)|^{−θ}, θ → 2, at N equidistant points, with a circulant covariance matrix and N adapted to the problem, is the method of **BNPS18** (§2.1, (10)–(12), Lemma 10 for the eigenvalues, Lemma 15 for the moment bound), used there for the hole probability of hyperbolic Gaussian analytic functions. Lemma 3 of the audited file is a variant (rotation averaged by convexity; Fischer–Hadamard instead of the maximal eigenvalue). The file credits only Sodin–Tsirelson 2005 and Nishry 2010. In fact Lemma 15 of BNPS18 also suffices here, since M^{M/(2s)} is harmless for s ≫ log r. The new step is the choice M ≍ r√s in the planar case for 1 ≪ s ≪ r², i.e. the result for 1 < α ≤ 4/3.

**Searches (21 December 2026).** Citing works: GN18 (32 in one index, 31 in a second), GN19 (25, 26), NSV08 (36, 42), Kr06 (50): titles read (in the second index those since 2018). arXiv search pages by abstract: "Gaussian entire function(s)" (22, newest 1 November 2026), Jancovici–Lebowitz–Manificat (5), overcrowding + zeros (4), "Gaussian analytic" + zeros + "large deviations" (3), "Gaussian analytic functions" + "large deviations" (6), "hole probability" + zeros (5), "disk counting statistics" (6), and the author listing of the second author of GN19 (22). zbMATH abstracts "Gaussian entire function" 2018–2026: 10. Crossref: 4 queries. DOI registry, descriptions: "Gaussian entire function" (18), "Jancovici" (30), "Manificat" (7); the newest entries (repository deposits of 10–15 December 2026 on zeros of the GEF) treat matchings, basins and signed charge, not these constants. Web: 12 queries. Full texts searched for the law: arXiv 2403.03603 (Nishry–Yakir, hierarchical Coulomb gas; quotes the GEF law with exponents only), 2209.05854 (Waknin), 2602.24193 (Du), 2605.18198 (Adhikari–Majumder, β-ensembles), 2604.12333 and 2512.10852 (Wu), 2406.19114 (Wu–Xie), 2609.06754, 2610.23697, 2508.20746, 2510.06821, 2412.06086, 1909.03238 (Tsirelson), 1310.7542, 2003.07776 (FL22: determinantal processes only). Not accessible in full: Nishry's lecture notes "Complex Gaussian zeros and eigenvalues" (LNM 2365, 2025); its reference list has GN18 but neither NSV08 nor Kr06. **No source has a constant for the GEF in 1 < α ≤ 4/3.**

**Verdict:** Theorem 1 for 1 < α ≤ 4/3: new as far as can be determined. Theorem 1 for 4/3 < α < 2: known constant, explicit tail statement new only in form. Theorem 2: known.

## 7. Required fixes
1. **Theorem 2 is not new.** Change §10 of the file, `MAIN_READY.txt` and the sheet: the tail limits at α = 2 are in GN19 (Theorem 6, §4.4, §7). Delete from the sheet "If the error term is locally uniform in p, this gives …" and "the tail versions (uniformity in b, resp. p)".
2. **Simplify L(2,δ):** L(2,δ) = −Z_{1+δ} for every δ > 0, because Z_{1+δ} < Z_{1−δ} for 0 < δ ≤ 1 (one-line proof in §4). Change Theorem 2, `MAIN_READY.txt` and the sheet text.
3. **Claim as new only 1 < α ≤ 4/3** (the upper bound, and a written proof of the lower bound announced in GN19). For 4/3 < α < 2 credit GN18/GN19.
4. **Credit BNPS18** for the method of Lemma 3 (§10 of the file: "the new point is the number of sample points in Lemma 3 and Proposition 4" must mention that BNPS18 already use N equidistant points with N adapted to the problem).
5. **α = ½ is not open** (§9 of the file): L(½,δ) = log P{|N(0,1)| > δ/√c_1} by NS10, Corollary 1.2, and Var n(r) ~ c_1r. Only α = 1 is left.
6. **Sheet, "Previous results", item ½ < α ≤ 1:** the sentence that for Coulomb systems the constant at α = 1 is missing (quoted from GN18, Remark 5.1) is not correct for the Ginibre ensemble: JLM93, equations (2.9a)–(2.9b), give the rate function at α = 1 for inverse temperature 2, and FL22, Proposition 1.2, prove it and compare with JLM93. For zeros of the GEF no value at α = 1 is known, not even a conjectural one.
7. *Minor:* in "Proof in brief" write O(M(1+log s)); in §8, item 7, the rounding (§5, item 5 above).

None of these changes touches a proof.

## 8. Wording I accept for the sheet
```latex
\textbf{Theorem.} Let $n(r)$ be the number of zeros of the Gaussian entire function in $\{|z|<r\}$. For every $1<\alpha<2$ and $\delta>0$,
\[
\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2>\delta r^\alpha\}}{r^{3\alpha-2}}
=\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2<-\delta r^\alpha\}}{r^{3\alpha-2}}=-\tfrac23\,\delta^3 ,
\]
so $L(\alpha,\delta)$ exists and equals $-\frac23\delta^3$ for every $\alpha\in(1,2)$. For $\frac43<\alpha<2$ this constant was found by
Ghosh and Nishry (\cite[Theorem~5.2]{GN18}, \cite[(8.1)]{GN19}, stated for the probabilities $\mathbb P\{n(r)=m\}$); they announced the lower
bound for all $\alpha\in(1,2)$. New as far as we can tell: the upper bound, and hence the limit, for $1<\alpha\le\frac43$.

\emph{The case $\alpha=2$} is contained in \cite{GN19}: Theorem~6 there and its proof (Section~4.4) give
$\log\mathbb P\{n(r)\le pr^2\}=-(Z_p+o(1))r^4$ for $0\le p<1$ and $\log\mathbb P\{n(r)\ge pr^2\}=-(Z_p+o(1))r^4$ for $p>1$. Since
$Z_{1+\delta}<Z_{1-\delta}$ for $0<\delta\le1$, this gives $L(2,\delta)=-Z_{1+\delta}$ for every $\delta>0$. (Our method gives a short second proof.)

\emph{Proof in brief.} Let $A_r$ be the mean of $\log|F|-\frac12r^2$ over $|z|=r$ and $\psi(x)=x\log x-x+1$. By Jensen's formula, $n(r)\ge m>r^2$ or
$n(r)\le m<r^2$ forces $A_r\le A_{\sqrt m}-\frac{r^2}2\psi(m/r^2)$, and $A_{\sqrt m}\le3\log r$ outside a negligible event. The probability of
$A_r\le-s$ is estimated, as in the work of Buckley, Nishry, Peled and Sodin (2018) on hole probabilities, by a negative moment of the values of $F$ at $M$
equidistant points, whose covariance matrix is circulant. With $M\asymp r\sqrt s$, the number of Taylor coefficients whose size matters, the bound is
$\exp\bigl(-\sum_k(2s-r^2\psi(k/r^2))_++O(M(1+\log s))\bigr)$, and the error is negligible for every $\alpha>1$. For the lower bound one Taylor term
dominates on the circle.

\emph{Status of the question.} $\alpha=\frac12$: central limit theorem \cite[Corollary~1.2]{NS10}; $\frac12<\alpha<1$: $-\delta^2/(2c_1)$ (earlier theorem of
this project); $1<\alpha<2$: $-\frac23\delta^3$; $\alpha=2$: $-Z_{1+\delta}$ (Ghosh--Nishry). \emph{Still open:} $\alpha=1$ (existence and value of the limit).
```
Replacements in "Previous results":
```latex
\item (for $\alpha=2$, instead of ``If the error term is locally uniform in $p$ \dots'') The upper bound in \cite[Theorem~6]{GN19} is proved for the tail events
  $\{n(r)\le pr^2\}$, $p<1$, and $\{n(r)\ge pr^2\}$, $p>1$ (Section~4.4 there). Hence $L(2,\delta)=-Z_{1+\delta}$ for every $\delta>0$; note that
  $Z_{1+\delta}<Z_{1-\delta}$ for $0<\delta\le1$.
\item (for $\alpha=1$, instead of ``Even in the \dots prediction \dots the constant at $\alpha=1$ is missing'') For the Ginibre ensemble the rate function at
  $\alpha=1$ is explicit (Jancovici--Lebowitz--Manificat \cite{JLM93}, (2.9a)--(2.9b); proof: M.~Fenzl and G.~Lambert, IMRN 2022, no.~10, 7420--7494,
  Proposition~1.2). For zeros of the GEF no value is known at $\alpha=1$.
\item (instead of ``What remains'') $\alpha=1$: existence and value of $L(1,\delta)$.
```
Literature status line: "PARTIALLY SOLVED (α = 2 and, for point probabilities, 4/3 < α < 2: Ghosh–Nishry)". Progress line: "all α ≠ 1 settled; α = 1 open" (after the blind reconstruction).

## 9. Files
`code_audit_A/`: `constants_check.py` (Z_p, comparison of Z_{1±δ}); `bracket.py`, `bracket_large_r.py` (explicit bounds of the lemmas); `lemma_tests.py`, `check_sec8.py` (unit tests); `direct_mc.py`, `split.c`, `compare.py` (tail probabilities at small r); `zmc.c`, `zmc_batch.py`, `zmc_compare.py`, `integrate.py` (Monte Carlo in the space of zeros); `*.out`, `split_runs.txt`, `zmc_runs*.txt` (outputs). One process at a time, `nice -n 10`.
