Curated by Paata Ivanisvili

# Paper audit 1: `paper/distributional-uncertainty-tail` (draft 1)

Final version, 05:43 PT, 22 December 2026. Audited: `main.tex`, md5 12df677e896e23afa67562e8f088fed3 (the same at the start and at the end). The report of audit 2 was not opened.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 6 MINOR)

All statements are correct as printed. I derived every step again by hand and found no gap and no wrong constant. The fixes concern the wording of the abstract, one credit, and small precisions (`code_audit1/fixes.diff`).

**Optional, needs a second check:** `code_audit1/optional.diff` proves Theorem 3 with C = π² instead of C > π². This answers the question at the end of Section 1.5 (Section 5 below).

## 1. The statements that had only one proof check so far

| Statement | Proof in the paper |
|---|---|
| Theorem 1, (1.3), with the term K(a+b); C = 4π² is admissible | complete and correct |
| Theorem 1, (1.4), exceptional sets in ℝ, with the term K(a+b/a); C = π² is admissible | complete and correct |
| Theorem 2, (1.5) and (1.6), along prescribed sequences, for every K_k → ∞ | complete and correct |
| Theorem 3 | complete and correct |
| Corollary 4 (i)–(iv), Corollary 5 | complete and correct |

The statements that the sheet N130 already has (constants > 4π², < 4π²) are contained in these.

## 2. Line by line
- **Section 1.1.** The two definitions of a majorant (here and in the source) are equivalent. α_f(a) is the smallest possible ∫_a^∞ Φ².
- **Lemma 2.1.** Jensen on each G_i and P_z ≤ 1/(πy); the entropy of (ω_i) is at most log(m+1). Sets with ω_i = 0 do no harm.
- **Lemma 2.2.** (i) The norm of h_k on G_k is at most e^{−M_k}. (ii) The order is right: i is fixed, k → ∞ along the bad subsequence, where (i) and M_k/b_k → ∞ give ω_z(G_k) → 0; only then i → ∞, and M_iω_z(G_i) ≥ 2πb_iy − S → ∞.
- **Lemma 2.3.** Orientation of the contour, the limit s → 0, and the majorant y^{−1/2}e^S on the vertical sides: correct.
- **Lemma 2.4.** Support, conjugation and harmonic measure of (−∞,−b): correct; M is arbitrary if σ_f(b) = 0, so this case is included.
- **Lemma 3.1.** (i) a ≥ 2|x| gives |x| ≤ a+x, for both signs of x. (ii) d ≤ (a−d)/2 gives ρ ≥ λ between the two points; 4a/(a²−d²) ≥ (4/a)(1+d²/a²); the cubic terms are at most 18/a³, so −9/2 would do in place of −5.
- **Section 3.1.** The three terms before (3.1) computed again; x < 0 is used in 1 − a_k/(a_k+x) ≤ x/a_k. Nothing is assumed about b_k/a_k.
- **Section 3.2.** 8M_k/(πa_k) = 4πb_k − (8K/π)(1+θ_k). The right side is at most 8K/π + 1 − 4πθ_k + θ_k ≤ 2K_1, uniformly in θ_k. The passage to the subsequence for one index j is correct.
- **Proposition 4.1.** f = QΓ_1 has no frequencies below −b, and |Q| = 1 on supp F gives f − F = −QΓ_2. Constants: (case 1) 6.7 and 7.1 ≤ 9; (case 2) 25.5 and 51.6 ≤ 58. β < b if b > 2β_0. The choice of K covers all terms.
- **Theorem 2.** Open, dense, Baire: correct; K_k − K > 0 and a_k + b_k/a_k → ∞ suffice.
- **Lemma 5.1.** Density of the strip, Poisson formula in both half-planes: correct.
- **Lemma 5.2.** κ is a measure preserving contraction of D into D*, κ(s) ≥ s, so both inequalities (5.3) have the right direction. In (5.4) the error is exponentially small and 𝔼N* ≤ C/c, so c → 0 is allowed for fixed δ. G and h have the stated boundary values.
- **Section 5.2.** With ρ = x+1 the main terms are πa_kb_k^{1/2} and −(1−ε)C′a_kb_k^{1/2}/π. The modulation step (β_g ≤ β_f) is correct.
- **Corollary 4.** g = conjugate of f̂ exchanges the roles. a_k = b_k = k, K_k = √k is admissible in Theorem 2.

## 3. Source, citations, credits
- **The question (N130).** Compared with the English file of 1992 (archived copy) and with the Russian original: the three quotations, Corollary 2.3 (1/130, e^{−66ab}), Theorem 2.4 (97 ab log ab) and the statement of Section 2.5 are exact. The text says clearly that both questions stay open. It claims more than the sheet only in the points of Section 1.
- **[OSM].** Theorem M holds for tails ∫_{−∞}^{−r}|f| and majorants for large t. With p = 2 it gives C/2 > π, that is C > 2π, as stated; the Gaussian satisfies the bound with C = 2π. Proposition 3.1: correct.
- **[SOS].** Propositions 1.1 (> π), 4.3 (> 32), 9.5 (> 512/π²) and the open problem (Section 11 (3)): correct for the present version. *A version 4 seems to be in preparation: check the numbers and the sentence "posed there as an open problem" when it is ready.*
- **[Mal, Theorem A]:** correct (reflected). [Dem, Section 1.6]: as quoted in [OSM]. "To appear" for [Mal] was not verified by me. [Ga], [Ru], [HJ] were not opened; the facts used are standard.
- **Missing credit.** Step 2 of Lemma 5.2 is close to Beurling's theorem on slits ("shove theorem", thesis 1933): moving slits on a radius of a disc together, away from the centre, decreases their harmonic measure. After a conformal map this contains the second inequality of (5.3) in the limit c → 0. See A. R. Pruss, Ark. Mat. 37 (1999), 183–210 (opened; it also discusses random walks). Fix 4.
- Four web searches for the main statements: nothing found.

## 4. MINOR fixes (all in `fixes.diff`)
1. Abstract: "If in addition the sets E may lie anywhere on the line" is not what is meant, because the integral must be over ℝ∖E, not over (−∞,0)∖E.
2. After Theorem 2: the generic set depends on the sequence of pairs. "For generic f … along every given sequence" can be read the other way.
3. Before Corollary 5: "the complement" is the complement in ℝ₋.
4. Section 1.3 and references: credit for Beurling's theorem [Pr].
5. Section 3.2: say that ‖f‖ = 1 is again a normalization.
6. Section 5.2: Lemma 5.1 needs φ_k ≢ 0; true for large k.

Build with the fixes: 10 pages, no warnings, abstract 1548 characters. Author line, disclosure sentence and Acknowledgments are correct; no other names.

## 5. Optional: C = π² is admissible in Theorem 3
**Statement.** If f ∈ L²(ℝ), f ≢ 0, then e^{π²ab}(T̃_f(a)+β_f(b)) → ∞. So C is admissible for T̃_f(a)+β_f(b) and for T_f(a)+β_f(b) if and only if C ≥ π², as in the other cases.

**Proof (complete in the diff; it replaces Lemma 5.2 and Section 5.2).**
1. The random walk is stopped at [0,∞), starts from any ξ ∈ ℂ∖[0,∞), and uses ∫|φ|² ≤ 1 instead of the bound Λ = a^{1/2}, which costs ½ log a. The result is log|φ(ξ)| ≤ A(ξ) + πaG_b(ξ*) − Mh_b(ξ*) with an explicit A independent of a, b, M.
2. For M ≈ ½π²ab the main term is −(2π/3)ab^{−1/2}Re(−ξ*)^{3/2}.
3. If a_kb_k^{−1/2} → ∞, then f̂ = 0 on ℝ₋, against (1.4). If it tends to 0, the φ_k converge to a polynomial in L²(ℝ), against f ≢ 0.
4. If it tends to λ ∈ (0,∞), the φ_k converge to an entire function F with |F| = |f̂| on ℝ. The hypothesis for a fixed earlier pair (a_i,b_i) improves the bound on a large part of (−3b_i/2, 0), since π²/2 > (2π/3)(3/2)^{3/2}. The gain at a fixed point is of order λb_i → ∞, so F ≡ 0.

**What a second reader should check first:** the comparison for complex starting points (the map κ and ξ*), Step 4 of the lemma (the term A), the locally uniform bound for φ_k, and the lower bound for p_i(iτ).

**Tests** (evidence only): `check_complex_points.py` (279 points, 14 random sets: W_D ≤ W*, equality for the interval) and `check_lemma_walk.py` (the lemma for 17600 points and band-limited functions: smallest margin 1.07, and −0.06 without A, so the main term is nearly sharp).

Build with both diffs: 11 pages, no warnings. If the diff is used, the sheet texts and the notes for the older papers in STATUS.md (Section 6) change: "for Theorem F with q = 1 it is not known whether C = π² itself is admissible" becomes "C = π² is admissible". If it is not used, nothing else depends on it.

## 6. Files
| File in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` (`patch -p1` in the paper folder) | 9b5eebda268bb8697bb0db90ff4e10f7 |
| `optional.diff` (after `fixes.diff`) | 3230999c2e4b09d2cda8440f363c3c0e |
| `check_complex_points.py`, `.txt` | d96ee32e04d0998995a68a17abbe5839 |
| `check_lemma_walk.py`, `.txt` | 154be9fd8d3fd91cd20979c1d6bf3282 |
