Curated by Paata Ivanisvili

# Paper audit 1 — paper/nodal-variance-manifolds

*The variance of the number of nodal components of Gaussian ensembles on closed manifolds* (N094). Final version, 22 December 2026, 07:24 PT; it replaces the short version of 07:15 PT.

**Audited file:** `main.tex`, md5 e56711e62a6feaad9b203b918933a06c at the start (06:58 PT) and at the end (07:24 PT); 31 pages; it compiles without warnings and overfull boxes.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 8

Every statement and every proof of Sections 2–10 was read line by line and the key steps were derived again. No gap was found. None of the eight fixes changes a theorem, except that Lemma 2.3 gets the hypothesis that its proof uses (its only application satisfies it).

| File in `code_audit1/` | md5 | Use |
|---|---|---|
| `fixes.diff` | 7c5340b24632e79c8e026ca713f7e4c2 | the eight fixes; `patch -p1` in the folder of the paper; result 31 pages, no warnings |
| `optional.diff` | 3c0527f52e2991b4aea69b53c326ba2c | steps A + B + C below, after `fixes.diff`; result 33 pages, no warnings |
| `optional_A_H3.diff`, `optional_B_clt.diff`, `optional_C_positivity.diff` | 54159e35…, a929cfed…, d2417c03… | the same three steps one by one, in this order (A, or A + B, can be used alone) |
| `optional_C_alone.diff` | fad6086207ba5f322cb955dbe5a9e848 | step C without A and B, directly after `fixes.diff`; 33 pages, no warnings |
| `check_cell.py`, `check_cell.txt` | | numerical test of the estimate behind Lemma 3.2 (evidence only) |

All diffs were tested on a copy of the audited file; every variant was compiled three times.

**Disclosure.** The auditor is the author of the reports [I] and [II] on which the paper is based, and of an alternative write-up (`targets/nodal-variance-general/alternative_writeup`). He did not write this text, and most of the printed proofs differ from those in [I] and [II]. But some passages follow [I] or [II] closely: Lemma 5.3, Section 7.6, Lemma 9.1, Lemma 10.3 and parts of Sections 7.3–7.5. For them this reading is not independent. Lemma 9.1, Lemma 10.3 and Sections 7.3–7.5 were checked twice before (hostile audit and blind reconstruction). Lemma 5.3 (from [I], Lemma 8.2; the blind reconstruction uses mollified marks instead) and Section 7.6 (from [I], Section 12) were checked by one hostile audit only. **For these two passages the independent second reading has to come from paper audit 2:** Lemma 5.3 with its proof (about one page) and Section 7.6 (nine lines).

## 1. The eight fixes

**F1 (abstract).** *Old:* "For the class of all tame ensembles in the sense of Nazarov and Sodin nothing better than o(L^{2m}) is true." *New:* "For tame ensembles in the sense of Nazarov and Sodin with sufficiently smooth kernels it is o(L^{2m}), and no better bound holds in this generality; without the additional smoothness it can be infinite if m ≥ 4." *Reason:* the old sentence says that o(L^{2m}) holds for all tame ensembles. Theorem 4(c) gives tame ensembles with infinite variance.

**F2 (Section 1.4, McAuley's theorem).** *Old:* "proved the central limit theorem if sup_{|y−x|≤1}|k(y)| is an integrable function of x". *New:* "proved the central limit theorem for fields with C⁴ paths for which sup_{|y−x|≤1}|k(y)| is an integrable function of x". *Reason:* C⁴ paths are part of the hypotheses of his Theorem 2.3 (arXiv:2601.04002v2, basic assumption).

**F3 (Section 1.4, covariance formula).** *Old:* "The covariance formula behind these results goes back to [BMR20, BMM25]". *New:* "The covariance formula used in [BMM25, McA26] goes back to [BMR20]". *Reason:* "these results" includes the central limit theorem of [BMM24], which is proved with martingale differences, not with this formula.

**F4 (Section 1.4, "Other points").** *Old:* [NS16, Section 1.2.1]. *New:* [NS16, Section 1.1.1]. *Reason:* the remarks on the condition (ρ2) are there; Section 1.2.1 is about the normalization (arXiv version).

**F5 (Section 1.4, "Local functionals", and bibliography).** *Added:* "For the mean number of components of random real algebraic hypersurfaces see [GW14, GW16]." with two items: D. Gayet, J.-Y. Welschinger, J. London Math. Soc. (2) 90 (2014), 105–120, and J. Eur. Math. Soc. 18 (2016), 733–772 (data compared with Crossref). *Reason:* Theorem 3(b) is about the number of components of these hypersurfaces, and the paper quotes only results on volumes, roots and critical points. These authors proved upper and lower bounds of the order d^{m/2} for the mean numbers of this kind.

**F6 (Lemma 2.3, last statement, and its proof).** *Old:* "If B' ⊃ B is another closed ball on which g is regular". *New:* "If B' is another closed ball with B ⊂ int B' on which g is regular". *Reason:* the proof applies the first part with Λ = int B', which needs B ⊂ int B'. The only application, step (3) in the proof of Lemma 9.1 with B̄_R ⊂ B̄(x,2R) and |x| < R, satisfies this.

**F7 (proof of Theorem 5, choice of p).** *Old:* "Let X' be the given set of positive measure". *New:* "Let X' be the intersection of the given set of positive measure with X°". *Reason:* the frames E_p are smooth in p only on the open set X° of full measure, and the proof uses this near p.

**F8 (Lemma 10.2, constants).** *Old:* "depend only on m, A and a". *New:* "depend only on X, A and a". *Reason:* (H1) in the charts of X enters the proof.

## 2. What was checked, statement by statement

"Correct" means: proof complete and correct. "New text" marks the parts that no target check has read in this form (STATUS.md); they were checked line by line, as the rules require.

| Part | Result |
|---|---|
| Lemma 2.1 (zero sets near a singular zero), Lemma 2.3 (the change is local), Lemma 2.4 (events) — new text | correct, with F6. Checked separately: independence of a^±, b^± of r and u; the equality b⁺ = b⁻; several events at the same time; boundary of the coordinate ball |
| Lemma 2.5 (nodal domains) — one source | correct (linear independence of the classes by intersection numbers) |
| Lemma 2.6 | quotation; statement compared with the companion paper |
| Lemma 2.7 (components that meet a small ball, pairs of critical points) — new text | correct, also for m = 2, where the sphere is a circle |
| Section 2.5 (semigroup), formula (2.4) | correct |
| Lemma 3.1, Lemma 3.2 (one cell), Lemma 3.3 (duality), Proposition 3.4, Theorem 1 | correct. The proof of Lemma 3.2 without determinants, p₁p₂p₃ ≤ C λ^{−1}(λ+ϱ)^{−m}, was derived again and tested numerically (Section 5) |
| Lemma 3.5 (ellipticity) | correct |
| Section 4: Proposition 7 = Proposition 4.1, Lemmas 4.2–4.4, Remark 4.5 | correct. Checked separately: measurability and invariance of the chains, positive density of bridges, the mass transport identity, the four steps after it. That y₁, y₂ lie in the two different parts is elementary: the hyperplane orthogonal to the positive eigenvector separates them; no change of the text is needed |
| Lemmas 5.1–5.3 — new combination; Lemma 5.3 follows [I], so for it this is not an independent reading (see the disclosure) | correct. The order of the choices (ε, then R, then the functions h_i, then L → ∞) is respected; the constants C_* never depend on L |
| Lemma 6.1, Lemma 6.2, Proposition 6.3, Lemma 6.6 and the end of the proof of Theorem 2 — new combination | correct, for coverings and nodal domains as well |
| Proposition 6.4 (the constant is the limiting variance in cubes) — adaptation | correct. It uses Lemmas 2.2, 2.4 and Theorem 4 of the companion paper [IvL]; numbers and hypotheses were compared with its current text (md5 44aec370…); the condition on components inside the cube is in Step 4 of the proof of its Lemma 2.2 |
| Lemma 7.1, Lemma 7.2, proofs of Theorem 3(a)–(d) | correct: quotient by the antipodal map for (a); normalization of the curvature metric and of the Bergman kernel for (b); heat kernel and Stone–Weierstrass argument, convergence of measures at points of continuity for (c); all powers of 2π |
| Section 7.6 (the second part of (H3) cannot be dropped) — one check so far; the source is [I], so this is not an independent reading (see the disclosure) | correct: for odd L the function comes from the quotient torus with half the volume, and the limit is 4 · ½ σ² = 2σ² |
| Theorem 4(a), first alternative; Theorem 4(b), (c) | correct |
| Theorem 4(a), second alternative ((H1)₃ and (H2)) — one source | correct: tightness in C², convergence of the numbers of critical points, dominated convergence for the pairs with the densities of Lemma 2.7 |
| Theorem 5: Lemma 9.1 (m = 2 and m ≥ 3), Proposition 9.2, Lemmas 9.3, 9.4, Remark 9.5 | correct, with F7. Checked separately: the vanishing moments of the wavelet, display (9.8), the bound for Var Y, the regularization near the diagonal, the final choice of θ |
| Theorem 6: Lemmas 10.1–10.3 | correct, with F8. Checked separately: the analytic continuation on the quadric in Lemma 10.1(c), the remainder of the local Weyl law in Lemma 10.3, κ_n for spherical harmonics on the projective space, the Bessel constant for (c) |

## 3. Citations and literature

- Statements and numbers compared with the sources (arXiv versions): [NS16] Theorems 1, 3, Definitions 2–6, §1.5.2, Section 2 (F4); [NS20]; [BMM24] Theorems 1.2, 1.3; [BMM25] Theorems 3, 4; [McA26] Theorem 2.3, §2.5 (F2); [Sev24] Theorem 1.1, Lemma 2.2; [CH18] displays (4), (5); [MM15] Theorem 0.1; [DLM06] Theorem 3.18′ of the arXiv version (4.18′ in print, as [MM15] quotes it); [Roz17] Theorem 1.3 with the rate ε^{(m+2)²−1}: the saving claimed in Section 1.4 follows.
- All bibliography items are cited and all citations are defined. Data were compared with Crossref, except [Hor68] (service limit).
- Not opened: [AW09], [NP12], [Iwa97], [Sze75], [BGV], [Mil64]. The numbers for [AW09] are the ones used in the companion paper [IvL]. Number and statement of [NP12, Theorem 2.9.1] agree with two papers that quote it (arXiv:2409.20546, display (2.11); Nourdin, Peccati and Viens, Stochastic Process. Appl. 124 (2014), 1566–1581).
- Short search on arXiv (07:13 PT) for the variance and the central limit theorem of nodal counts on manifolds, and for smooth and algebraic ensembles: no result that would change the claims of novelty.
- House style: first author line, acknowledgment, no other names of the project: correct.

## 4. Optional improvements (not needed for acceptance; each needs a second check before use)

Complete proofs are in the diffs.

**A. A weaker hypothesis (H3), shorter verification.** The second part of (H3) (a sum over separated sets of suprema of K_L², uniformly in p) is replaced by

lim_{b→∞} limsup_{L→∞} L^{−m} ∬_{d_L(p,q) ≥ b} K_L(p,q)² dV_L dV_L = 0.

The old condition implies the new one, so Theorem 2 becomes stronger. If (H4) holds and B_L is bounded, the new condition is equivalent to L^{−m}∬K_L² → ∫_X∫k_p² dx d vol(p) (new Lemma 7.1(c)). So the condition says that no part of the L² norm of K_L is lost in the local limits, and in Theorem 3(c), (d) it is checked by one formula (orthogonality and Plancherel) instead of m + 1 kernels. In Lemma 6.2 only one application of the Cauchy–Schwarz inequality changes. Remark 9.5 gets the assumption that K_L tends to 0 uniformly at large distances, which no longer follows from (H3). The source becomes slightly shorter.
*To check:* Lemma 6.2, Lemma 7.1(b), (c), the proofs of Theorem 3(c), (d), Remark 9.5.

**B. The central limit theorem without the second part of (H3).** New Proposition 6.7 (6.8 after step C): if (H1)₄, (H2), (H4) hold, B_L is bounded and Var N(f_L) ≥ cL^m, then (N(f_L) − E N(f_L))/(Var N(f_L))^{1/2} ⇒ N(0,1). By Remark 9.5 the lower bound holds if K_L → 0 uniformly at large distances. The proof is the one in the paper: Lemma 6.6 is stated along sequences for which the variance converges. The example of Section 7.6 shows that the variance itself need not have an asymptotic formula under these hypotheses. About fifteen more lines.
*To check:* that Sections 5 and 6 use the second part of (H3) only in Lemma 6.2 and Proposition 6.3; the new proposition; Remark 9.5.

**C. A direct proof that σ² > 0.** New Proposition 6.5: 𝓘^F(t) > 0 for every t ∈ (0,1), for every stationary field F as in the paper. It replaces the quotation of [IvL, Theorem 4]; from [IvL] only three elementary lemmas remain. It is also a stronger statement (every t, not only the integral). Idea: if 𝓘^F(t) = 0, then by Plancherel's formula on the open set O the derivative of the smoothed count in every direction with spectrum in O tends to 0; by the Cameron–Martin formula shifts by such functions do not change the mean count in large cubes; but before the shift by A₀cos(ξ₀·x), cut off smoothly to a cube of side M, the mean number of components in this cube is at least cM^m − C_{A₀}M^{m−1}, and after it at most C(1+A₀)^m e^{−cA₀²}M^m + C_{A₀}M^{m−1}. A little less than one page.
*To check:* Step 1 (limit of the derivative, uniformly for directions h(·−y)); Step 4(iii): the function h₁ is not in the Cameron–Martin space, but the lemma on events used there (Lemmas 2.2 and 2.4 of [IvL]) holds for arbitrary non-random C² shifts.

**Recommendation:** use A and C, because they make the hypotheses weaker and the paper independent of a theorem of an unpublished companion paper; B costs little after A. Theorem numbers do not change; in Section 6 the numbers after 6.4 shift by one after step C.

## 5. Numerical test (evidence only)

`check_cell.py`: for the fields with covariance e^{−|x|²/2} (m = 2, 3, 4) and for the isotropic plane waves (m = 2, 3) the density at 0 of (U_x(g¹), U_y(g²)), multiplied by λ(λ+|x−y|)^m, stays bounded for λ from 0.5 to 10^{−4} and |x−y| from 1 to 10^{−5}; without the factor λ it grows like 1/λ. This agrees with the proof of Lemma 3.2.
