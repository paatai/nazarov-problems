Curated by Paata Ivanisvili

# Hostile audit A — target `maxima-tail-exponential` (problem N067, part (b))

Audited: `constructor_A.md`, md5 d357f1d1d1828040059847be03a0f161 (written 02:58 PT; unchanged at the end of the audit), and the statements in `blind_statements_A.md`, md5 a325c5b2716367d99668469131bbd891. Audit: 22 December 2026, 02:54–03:42 PT. No file of the blind reconstruction was opened.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Theorem 3 (deterministic: F, S, tolerances) | **VALID** |
| Theorem 1: P⁰{M ≥ m} ≥ e^{−Cm}, m ≥ 1 | **VALID** |
| Theorem 2: e^{−Ca} ≤ P⁰{\|A(p)\| ≥ a} ≤ Ce^{−ca}, a ≥ 1 | **VALID** |
| With the verified upper bound (`../basin-counts-chains`): −log P⁰{M ≥ m} is of order m | **VALID**; it answers part (b) of the sheet |

No fix is needed for the claims. Three small corrections of wording or of a constant are in Section 6. I read the file twice line by line and re-derived every formula; the numbers of Lemma 4.1, which carry the construction, are proved again in ball arithmetic.

**Novelty:** new as far as I can tell (Section 7).

## 2. Is the construction possible at all? (independent consistency test, made before the proof was opened)

*Count.* In a tree in which every crest carries n side crests, a passage to a side crest costs a drop δ, and every junction forces the main crest to rise by r, the cost per unit of area is a constant times Σ_i n^{−i/2}e^{2i(δ+nr)}. It is finite iff δ+nr < ¼ log n. So one needs r < e^{−4δ} up to constants. Simple superposition of a side crest on the main crest gives r ≈ e^{−2δ} and fails.

*Lower bound for the trace of a side crest.* Let the main crest be ℝ with height 1, and let the function g of the side crest have height e^{−δ} at distance √δ and |g|e^{−|z|²/2} ≤ e^{αδ} everywhere. By the three lines theorem for ge^{−z²/2}, sup_ℝ|g|e^{−|z|²/2} ≥ e^{−(2+2√(1+α))δ}. In the construction α = −0.9 (Lemma 4.1(d): sup(ϑ−v²) = 0.1005), so the trace is at least e^{−2.632δ}; the text has e^{−2.137δ}. No conflict. With a disturbance of first order one would need α ≥ 0, i.e. side crests with hills as high as the main crest.

*Conclusion.* The two devices of the proof (the start function with zeros behind the start; the phase i, which makes the disturbance second order, e^{−4.27δ}) are exactly what passes the threshold e^{−4δ}. The interval 4 < 4.1 < 4.2 < 4.24 used for K, κ_* and the disturbance is not empty.

## 3. The points named in the task

1. **Where do the m basins come from?** From the area: all basins have area π, and almost every point of A(p) lies in a basin whose closure contains p. So M(p) ≥ |A(p)|/π, on the event itself, without any localization of zeros. With a = πm this is Theorem 1. Correct.
2. **Stability along long thin sets.** No error is propagated along the flow. The proof is static: ∇U_f points strictly into S at every boundary point, S contains no zero, and every critical point of U_f in S is a nondegenerate maximum. A crest of generation i has slopes ≥ 0.02/L_i ≥ e^{−2.3X²(i+1)}, and the tolerance is e^{−10X²(i+1)}. Correct for every admissible f.
3. **Cost of the constraint set.** Discs of radius ϱ_c = 4X(i+1)^{1/2}, at most L_i for a crest, cost ≤ Cϱ_c⁴ each; Σ_i(2K)^{J−i}(i+1)²L_i ≤ C(2K)^J. Šidák's inequality is used for the real and imaginary parts of the Taylor coefficients at all centres together; they form one centred Gaussian family, and the passage from finitely many conditions to all is a monotone limit. Correct.
4. **Other critical points.** Neck: at a critical point Δ = P/C would have to be close to a negative real number of size ≈ X^{−2}; there arg Δ = −π/2−ψ with ψ ∈ [−2.6,0.34], which excludes it. Strip: (6.10) and the comparison of exponents, see 4.3. Start of the root: the critical point exists by compactness, is a maximum by the sign of λ(ℓ'−λ), and is unique because S is connected and is the disjoint union of relatively open sets of attraction. Correct.
5. **Palm calculus.** The maximum satisfies |p| ≤ 2X, a fixed constant, so one fixed square Q suffices. Correct.
6. **Compatibility.** With e^{−m^{1+o(1)}}: the new bound is stronger than e^{−Cm log m}. With P⁰{M ≥ m} ≤ Ce^{−cm}: every unit of area of S costs a constant factor. With N066: the construction makes many curves start at one maximum and says nothing about curves ending at one zero.

## 4. Line-by-line reading: what was checked

**4.1 Section 4.** Lemma 4.1 (a)–(h): proved again with `code_audit_A/lemma41_arb.py` (each inequality reduced to one variable, then interval subdivision). Smallest margins: (e) −0.0245 against −0.02; (d) 0.146 against 0.15. Lemma 4.2: derived again; the condition Re ζ ≤ 0.51X in (b) has no restriction on Im ζ, which is needed in Lemma 5.5(c). Lemma 4.3: derivation correct (Laplace integral J, the hazard rate of the normal law gives (4.1)); numerically for X = 30, …, 10⁶: (2x+λ)/X ∈ [2.000, 2.159] for X ≥ 100, −λ' ≤ 3.01, Im λ/(yλ') → 1.

**4.2 Section 5.** Geometry (Lemma 5.3) correct, including twins: one of two non-adjacent crests that belong to twin subtrees is a proper descendant, at distance ≥ D_j from the line of the ancestor. (5.1): L_1 ≈ KD_1, so C_X contains K^{1/2}; harmless, K is fixed. Local form (5.4), (5.5): the factor −i, the reflection for down children and the choice of sign are correct. I evaluated the exact function F (ball arithmetic, J = 2; X = 30 and 14.1 with K = 1, X = 14.1 with K = 2) in the necks of all non-root crests: |F| and A_ce^{−y²}|C+P| agree to all digits of double precision for up and down children and for all four kinds of grandchildren. Lemma 5.5: see fix F1.

**4.3 Section 6.** Neck: (6.4)–(6.8) re-derived, all cases (A)–(C) on both sides; signs and constants correct. On the exact F the inward components are ≥ 0.096/X (upper side) and ≥ 0.106/X (lower side) for X = 14.1 and 30; on the model M = C+P for X = 30, …, 10⁶ they are ≥ 0.0999/X and ≥ 0.1099/X, and |∇U| ≥ 0.13/X in the neck. On the sides of the strips of the exact F the inward component is ≥ 0.148/X, U_x < 0 on every crest, also at the junctions, and U_x ≤ −0.25/X on the right sides (35 crests in three tests). Strip: (6.10) is second order in s̃ and first order only in P and n, because s̃/(ΨR_i) is imaginary on the crest. *Direct test* (`second_order.py`, up to 8600 bits): one pair of side crests on a crest whose own slopes are switched off gives

| X² | δ+1.1367X² | max log\|H'\|, factor i | same with factor 1 | needed log κ' | log κ_* |
|---|---|---|---|---|---|
| 100 | 261.2 | −518.2 | −260.7 | −517.6 | −420.0 |
| 200 | 497.7 | −990.6 | −496.8 | −993.2 | −840.0 |
| 400 | 958.6 | −1912.7 | −957.2 | −1914.3 | −1680.0 |

So the disturbance is of second order exactly as claimed, κ_* is sufficient, and with a real factor the construction would fail. Exponents: 0.04+0.034(k−½)₊²−0.02k² ≥ 0.0285 for all k ≥ 0.

**4.4 Section 7.** Corners of S, the common side of neck and parent strip, invariance, uniqueness: correct. (i): the number of crests within distance k of a point is ≤ C(1+k²)(k+1)², and the ratio per generation is e^{2δ}(3K)^{1/2}/(2K) = e^{−0.05X²+4Xt_1+2t_1²}, < ½ for X large. (ii), (iii) correct.

**4.5 Section 8.** Lemma 8.1, the shift inequality and the Palm formula: correct.

**4.6 Global test** (`flow.py`; X = 14.1, J = 2, exact F plus a random entire perturbation of relative size e^{−0.3X²}): ascending curves of U_f started at the far corner of the strip of each of the 7 crests (root, 2 children, 4 grandchildren) stay in S and all end at the same point p = 15.7318.

## 5. Attempts to break the proof
* *Exact flatness.* A crest that is exactly flat on an arc forces F = c·exp(quadratic) or c(z−b)ⁿe^{b̄z} (the Schwarz function of the arc must be a Möbius map). So no side crest can be attached without disturbing the main crest; the disturbance can only be made small compared with the prescribed slopes. The proof respects this: the slopes near a junction are ≥ 0.02κ_*/X.
* *Many junctions.* Kκ_* ≤ 2e^{−0.1X²}, so K junctions raise the main crest by a bounded amount.
* *High hills.* |F|e^{−|z|²/2} is larger than the crest by up to e^{0.1X²} beside the start of each side crest. These hills lie outside S (|v| ≈ 1, i.e. |y| ≈ X) and cost a constant factor.
* *Too large perturbations.* If |f−F| is not small compared with e^{−X²/4} times the height, the curves leave S (seen in a test run). The tolerance e^{−10X²(i+1)} of the theorem excludes this.
* *Hidden upper bounds on X.* All conditions have the form "X large"; none bounds X from above.

## 6. Corrections (none affects a claim)
* **F1 (Lemma 5.5(a), twin, x ≥ 2X²).** The estimate e^{y²}e^{X²/4−x²/2X²} ≤ e^{−X²−x²/8X²} fails by 0.0101X² in the exponent for x just above 2X². Replace: the bound 5e^{−1.9X²−0.95x²}, from Lemmas 4.2(b) and 4.1(h), holds for all x ≥ 0.49X; no second case is needed.
* **F2 (Section 10).** "X at least several hundred" describes the numerics, not the proof. Lemma 4.3(c) as written (3X^{−1.9}e^{1.9t_1−0.95} ≤ X^{−1.7}) needs log X ≥ 182. The sheet should only say that C is absolute and not explicit.
* **F3 (Section 5.4).** "|B|_♭ = const·(the effect of a motion)" should read: in the coordinate z_1, |F|_♭ restricted to the subtree of c_1 is a constant times |F_{i_1}|_♭.

## 7. Literature and novelty
Own searches, 22 December 2026, 03:23–03:28 PT: arXiv listings (Gaussian entire function; gravitational allocation; Morse–Smale and Gaussian; basins and random gradient flows; maxima of spectrograms), the 15 works citing Abreu 2022 in OpenAlex, the project's logs of 6, 21 and 22 December. Nothing on the tail of M, and nothing on large ascending sets. (The list of works citing the source paper could not be loaded today; it was screened on 6 December.) *Credit:* the crest e^{z²/2} is that of Nazarov–Sodin–Volberg, Section 9; the inequality M(p) ≥ |A(p)|/π is from `../basin-counts-chains`. New: the tree of crests with growing heights, the start function, the imaginary phases.

## 8. Accepted wording for the sheet
> **(b)** The tail is exponential: there are absolute constants C, c > 0 with e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for every integer m ≥ 1. So −log P⁰{M ≥ m} is of order m. The same holds for the area of the set A(p) of points whose gradient curve starts at p: e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ Ce^{−ca} for a ≥ 1.

Status: part (b) solved (order of decay of −log P⁰; new as far as we can tell). Not claimed: values of the constants, existence of lim m^{−1}log P⁰{M ≥ m}. The words "third pass", "claimed, audit pending" of the proposed text must go.

## 9. Files
`code_audit_A/`: `lemma41_arb.py` (rigorous), `neck_asymptotics.py`, `tree.py` (exact evaluation of F), `run_tree.py`, `second_order.py`, `flow.py`, with outputs `*.txt`.
