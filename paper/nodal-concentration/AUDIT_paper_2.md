# Paper audit 2 — `paper/nodal-concentration/` (main.tex / main.pdf)

Auditor: paper auditor 2 (independent; no other paper audit was read). Date: 2026-12-06.
Version audited: working-tree `main.tex` / `main.pdf` of 2026-12-06 (PDF built 23:07 UTC, 18 pp.).
Verification record consulted: `targets/nodal-concentration/AUDIT.md` (hostile audit VALID WITH FIXES; blind reconstruction of the
power-9 theorem VALID at level 2; level-1 blind check of Lemma 7.4 VALID). Note that the blind reconstruction of Theorem 1.1 was level 2
and took the local count (Lemma 7.4) as given; that lemma was checked separately at level 1.

## Summary

The paper proves that in Nazarov–Sodin's concentration theorem one may take c(ε) = c_γ ε^{3+γ} (Theorem 1.1, via the bound
C'_m exp(−c_m ε^{3+6/m} n / log⁵(e/ε)) for each m ≥ 3), a shorter power-9 version with absolute constants (Theorem 1.2), and
Var N(f_n) ≤ C_γ n^{10/3+γ} (Corollary 1.3). I re-derived the whole chain line by line and found **no mathematical error**. The
bookkeeping of the exponent and of the logarithms is correct. The constants that depend on m or γ are tracked correctly, and no
statement claims a uniformity it lacks. The one exception is a wording issue in Remark 1.4(a), which says c_m is not effective when only
C'_m is (R2 below). There is also a notational clash between two different constants both written C_m / c_m (R1). Both fixes are
cosmetic or wording-level. The numerics reproduce exactly, and my own simulation agrees with them. The paper compiles cleanly. The
metadata and the writing rule are compliant.

## FINAL VERDICT: **PASS WITH MINOR REVISIONS**

## 1. Independent verification of the bookkeeping

**Exponent 3 + 6/m (Prop. 7.10 and Theorem 1.1).**
- *Cube root.* Lemma 4.2 gives ≤ C_N k^{1/3} n^{4/3} lines within 2/n of k points. I re-derived it with s = (n²/k)^{1/3}: long lines
  number ≤ C_1 n²/(2s), and short lines fit in D(z,(s+2)/n), giving ≤ (s+2)²/(4c_FK) per point. The k ≥ n² case and the
  (s+2)/n ≥ π case are both handled. Consequently the 2θ³n² "bad" centres in Prop. 7.10(ii) cost only 2^{1/3} C_N θ n². This is
  exactly why the small-ball and big events are taken at level θ' = θ³.
- *Small-ball exponent m.* η = ½(θ³/(16π²C_m))^{1/m}, so η² ∝ θ^{6/m}.
- *Gaussian isoperimetry cost.* τ_s² = θ'η²/(8M_4C_0²) = θ^{3+6/m}(16π²C_m)^{−2/m}/(32M_4C_0²). I checked this algebra, together with
  the Markov step (E# ≤ 4π²n²·C_m(2η)^m = θ'n²/4) and the perturbation count ≤ 4M_4C_0²n²τ_s²/η² = θ'n²/2.
- *E_big.* The exponent is θ³n/(100π²) ≥ θ^{3+6/m}n/(100π²). I checked the constants R = 38, K_3, 45√2 = 63.6 > 20π and M(1) = 22.
- *θ ≍ ε/log.* θ = ε/(AL). Then log(e/θ) = L + log A + log L ≤ (2+log A)L, so C^ML_m θ log(e/θ) ≤ ε once C^ML_m(2+log A)/A ≤ 1.
  Also θ^{3+6/m} ≥ ε^{3+6/m}/(AL)⁵ because 3+6/m ≤ 5 for m ≥ 3, which is exactly why m ≥ 3 is assumed.

**log⁵ and the other exponents.** α = α_*(θ/2) ≥ c_4 ε/(2A(3+log A)L²), so ρ² = α²θ/(2M_0C_0²) ≳ ε³/L⁵. Prop. 5.1 gives
δ³/log²(e/δ) ≥ ε³/(8A³(3+log A)²L⁵). Table 1 is consistent with these values. Its NS09 column (δ ≃ ε³, α ≃ ε⁶, ρ² ≃ τ² ≃ ε¹⁵)
agrees with NS09's own computation (`data/src/P040/main.tex`, lines 760–790: α = m^{1/2}ε^{−3/2}, τ = m^{1/2}, m ≃ ε¹⁵). The
prefactor 4 + 12 + 12 = 28 and C'_m = max(28, e^{c_m n_*}) are correct. For n < n_* the bound is trivial because ε^{3+6/m}/L⁵ ≤ 1.

**Prop. 5.1.** I checked every constant. The identities η = λ²/(6K) and τ² = c_2c_3²δ³/(432²C_0²K⁴) hold. The bounds
K_2² ≤ 64 log(e/δ') and E(H−b)_+² ≤ 2e^{−(b−1)²/2} hold, and √2e^{−5/4} ≈ 0.405 ≤ 0.41 ≤ K_2/(4π). In the greedy step, M(9) = 890
gives centres 9/n apart and points 7/n apart. The sizes of J_1, J_2, J_3, the Taylor bounds, and the chain A ≤ λ²/K, B ≤ 2λ,
AB² ≤ (2/9)c_3δs_0² < 3/4 all check. The small-value bounds (2.10) are correct, including E|∇f|² = n(n+1).

**Theorem 1.2.** I checked θ = (ε/C_N)³ and log(e/δ) ≤ (4+3 log C_N)L, which gives ρ² ≳ ε⁹/L², the exceptional-set bound ε⁹/L², and the
prefactor 16.

**Lemma 6.1 (concentration).** The use of radius ρ/2 together with the "2τ remark" is correct for both tails. The F_− tail correctly
applies the hypothesis with u = v ∉ E and w ∉ E_sing.

**Corollary 1.3.** I checked q = 3 + 6/m + 9γ/4 with q − 3 ≤ 9γ/2, the treatment of ε ≥ 1 through the ε = ½ bound, the scaling
∫2εe^{−cε^q n}dε = Cn^{−2/q}, and 4 − 2/q = 10/3 + 2(q−3)/(3q) ≤ 10/3 + γ. The general claim "rate ε^p with an ε-independent
prefactor gives n^{4−2/p}" is correct, as are the comparisons 4 − 2/9 > 7/2 and 10/3 < 7/2.

**Dependence on m and γ.** Theorem 1.1 has c_m and C'_m depending on m only, and the bound holds for all n ≥ 1 and ε ∈ (0,1).
Corollary 1.3 has C_γ depending on γ through m. Remark 1.4(b) is correct: c_m ≤ c^ML_m ≤ abs·C_m^{−2/m}. I re-derived
log C_m ≥ (¼ − o(1))m² log m from the circulant eigenvalues; at m = 20 the bound gives ≈ 65.6 against the actual value 65.88. Hence
c_γ ≤ exp(−(3−o(1))γ^{−1}log(1/γ)). The paper explicitly makes no ε^{3+o(1)} claim, which is correct.

## 2. Numerics

- I reran all scripts in /tmp on ≤ 2 cores. `lemma7_constants.py` and `small_ball_constants.py` reproduce their `.txt` outputs
  **byte-identically**. `multiplicity.py 40 20 2` (27 s) reproduces `multiplicity_n40.txt` **byte-identically**. I did not rerun
  n = 80 and n = 120 within the time box. Table 2 and Table 3 agree with the outputs. I checked by hand that C_J ≈ 10529, q ≈ 0.9139,
  R_* ≈ 35.958 and log C_M ≈ 31.156.
- *Own simulation* (a different method from the paper's: exact covariance P_n(cos d) on a 5×64 annulus grid, eigen-sampling, 4·10⁵
  samples). For n = 30 and n = 60, P(s_A ≤ 0.4) ≈ 1.5·10⁻⁵ and 1.25·10⁻⁵, matching Table 2 at n = 80 and 120 (1.55·10⁻⁵, 1.47·10⁻⁵).
  The n = 40 entry, 6.5·10⁻⁵, is inflated by one sample: 9 of its 26 disks come from neighbouring net points around the s_A = 0.25
  minimum. The effective local slope of log P against log η increases as η decreases (≈ 7 on [0.6, 1], ≈ 9 on [0.4, 0.6]). This is
  consistent with the qualitative claim P ≤ C_m η^m for moderate m. Evidence only.

## 3. Small-ball lemma (n ≥ n_m) and the radius of the local Bezout lemma

- The bound in Lemma 7.6 is indeed **false for 2n+1 < m**. For fixed n, s_A is a norm on H_n, so P(s_A ≤ η) ≍_n η^{2n+1} as
  η → 0. Numerically, det Σ_n ≈ 10⁻¹⁶ (that is, zero) for (m,n) = (4,1), (6,2) and (8,3), and det Σ_n > 0 for m = 2n+1.
- The paper handles this correctly. The lemma is stated only for n ≥ n_m, and Remark 7.7 notes n_m ≥ (m−1)/2. Lemma 7.8,
  Prop. 7.10 and Theorem 1.1 all assume n ≥ max(100, n_m), and the range n < n_* is absorbed into C'_m. No step uses the lemma
  below n_m.
- I checked the proof: law of cosines, Mehler–Heine convergence of Σ_n, positive definiteness via Jacobi–Anger and Parseval (DLMF
  10.12.1 with t = ie^{iϑ}), 0 < J_l(5/2) ≤ (5/4)^l/l! with term ratio ≤ 25/32, and the Vandermonde argument.
- *Lemma 7.4, radius 36/n.* I re-derived Step 3:
  - |Y| ≤ 3 sinh β/n and |X|² = 1 + sin²r sinh²y.
  - The angle between X and z is at most r cosh y, by concavity of arctan(c tan r).
  - The exact Taylor expansion of a polynomial together with the Cauchy estimate (3k/(2t))^k (Lemma 7.3; ∫|e·ν| = 2πt²) gives q < 1.
  - On B̄(X, κ/n), |p'|^n ≤ exp(κ + 9sinh²β/200) and d ≤ 100 arcsin(0.285) + 3 cosh 1.5 = 35.958 < 36 for n ≥ 100.

  The two-constants lemma 7.1 (strip Poisson kernel, Phragmén–Lindelöf with Re cosh, half-circle sub-mean-value bound) and the
  Jensen count of Lemma 7.2 ((2p+1)ℓ = π, β/(2ℓ) ≈ 2.149) are correct. Remark 7.5 (any R > 3) is correctly stated as irrelevant to
  the rest of the paper.

## 4. Citations, quotations, novelty

- The quotations of NS09 Theorem 1.1 and Remark 1.2 match `data/src/P040/main.tex` (lines 138–157) verbatim up to macros. The
  claim numbers 2.2, 2.3, 2.4, 2.7, 2.9, 2.11 and 2.12 match the claim order in the source, where claims share the equation counter.
- I did not re-verify the following within the 15-minute window:
  - the ICM 2010 quote ([NS10], Theorem 5.7 and §5.4, p. 25);
  - the NS20 statement that σ = 2/15 follows from ε¹⁵;
  - the journal data for BMM25, LP26 and Roz17;
  - Priya's "ε¹⁶ via covering" remark (§1.4.2).

  The hostile audit in `AUDIT.md` records a literature check with the result "NEW AS FAR AS WE CAN TELL". I ran no new literature
  search, and I have no evidence against novelty. The target folder has no separate `literature.md`; the literature check lives in
  `audit_hostile.md`.
- The companion preprint is cited as "Curated by Paata Ivanisvili, …, companion preprint, 2026", which complies with the rule.
- (Roz17) (d+2)² − 1 = 15 at d = 2 is arithmetically consistent.

## 5. Compilation, metadata, writing rule

- pdflatex ×3 in /tmp produces no errors and no overfull, underfull or undefined-reference messages. The only "warning" grep hit is
  the infwarerr package banner. The build has 18 pages.
- pdfinfo shows Author "Curated by Paata Ivanisvili", Creator and Producer empty, and the correct Title. `\author{\NoCaseChange{…}}`
  is used, with no affiliation or e-mail.
- Writing rule: a grep of main.tex, code/ and STATUS.md finds company or product names **only** in the final acknowledgment line
  (main.tex:733). Compliant.

## Required changes (minor)

- **R1 (notation clash).** In §1.3 item (b′) ("…at most 3e^{−c_mθ^{3+6/m}n} this improves to C_mθ log(e/θ) n²…") and in the first
  sentence of §7 ("…by C_mθ log(e/θ) n², outside an event of probability 3e^{−c_mθ^{3+6/m}n}"), replace C_m by C^{ML}_m and c_m by
  c^{ML}_m. As written, C_m collides with the small-ball constant of Lemma 7.6, Remark 1.4(b) and Table 3, and c_m collides with the
  constant of Theorem 1.1.
- **R2 (which constant is non-effective).** Remark 1.4(a) says "The constants c_m and C'_m in Theorem 1.1 are not effective, because
  they depend on a threshold n_m…". In the proof, c_m does not depend on n_m; only C'_m = max(28, e^{c_m n_*}) does. Replace with:
  "The constant c_m in Theorem 1.1 is explicit in terms of C_m (Lemma 7.6) and the constants C_0, C_1, c_FK, C_B, C_J. The
  prefactor C'_m is not effective, because it depends on a threshold n_m that comes from the Mehler–Heine asymptotics
  (Lemma 7.6)." Alternatively, keep "not effective" but attach it to C'_m only.

## Optional suggestions

1. The proof actually gives log^{3+6/m} instead of log⁵. Up to m-dependent constants, min(ε³/L⁵, (ε/AL)^{3+6/m}) is comparable to
   ε^{3+6/m}/L^{3+6/m}. A one-line remark after Theorem 1.1 would make this explicit; it is harmless to keep log⁵.
2. In §1.1, make explicit that n^{4−2/15} needs the median form, that is, a prefactor independent of ε (as the paper itself explains
   in the paragraph after Corollary 1.3). Example wording: "…the bound n^{4−2/15} that follows from the proof of [NS09] (c(ε) ≳ ε¹⁵
   with an ε-independent prefactor) [NS20, §1]".
3. In Lemma 7.1, "cosh(π(X−1)/(2β))" can simply be cosh(πX/(2β)), since Re ζ = ±X on the vertical sides. As written it is correct
   but puzzling.
4. Before submission, verify the NS10 quote and page against arXiv:1003.4237, and the journal data of LP26 (vol. 62, no. 3,
   1926–1968) and BMM25 (vol. 61, no. 1, 713–745). I could not do this within the time box.
5. Table 2: note that frequencies over overlapping disks of the same sample are strongly correlated. For example, the n = 40 entry
   for s_A ≤ 0.4 comes largely from one sample.

## Re-review

Date: 2026-12-06, 23:27 UTC and later. Version: revised `main.tex` / `main.pdf` (19 pp.), described in `REVISIONS.md`. I diffed the
new `main.tex` against my copy of the audited version (106 diff lines). Every changed passage was re-checked. No other paper audit was
read.

### Required items
- **R1 (C^{ML}_m, c^{ML}_m): DONE.** §1.3(b′) and the opening of §7 now use C^{ML}_m θ log(e/θ) n² and 3e^{−c^{ML}_m θ^{3+6/m} n}, and
  §7 now points to Prop. 7.10. A grep finds no remaining C_m θ or c_m θ.
- **R2 (Remark 1.4(a)): DONE.** The remark now uses my wording. It is correct: in the proof, c_m depends on A(m), C^{ML}_m, c^{ML}_m,
  c_4, c_5, M_0 and C_0, but not on n_m; only C'_m = max(28, e^{c_m n_*}) does.

### Other changed passages (all checked, no new errors)
- **Remark 1.4(c)** (prefactor depends on ε, non-effectively, after passing from a_n to a) is consistent with Lemma 6.3, where
  C(ε) = e^{κ(ε/2) n_0(ε)}, and is allowed by NS09 Theorem 1.1. Correct.
- **Log^{3+6/m} (Remark 1.4(d) and the new sentence in §8)** is correct.
  - For m ≥ 3, ε^{6/m} L^{2−6/m} is bounded on (0,1), so ε³/L⁵ ≥ c_m ε^{3+6/m}/L^{3+6/m}. This handles the ρ² term and the E_nd term.
  - The E_ML term already has θ^{3+6/m} ≥ A^{−5} ε^{3+6/m}/L^{3+6/m}.
  - The n < n_* case still works, because ε^{3+6/m}/L^{3+6/m} ≤ 1.
  - The statement of Theorem 1.1, Table 1 and Corollary 1.3 keep log⁵, which is consistent since log⁵ is the weaker form.
- **Rigorous p_* ≥ 0 (§9)** is correct. For ε < a − κ, the event {N < κn²} is contained in {|N/n² − a| > ε}. So
  e^{−C(κ)n} ≤ C(ε)e^{−c(ε)n} for all large n, hence c(ε) ≤ C(κ). If p < 0, then c_0 ε^p → ∞, which contradicts this bound, so
  p_* ≥ 0. The heuristic p_* ≥ ½ is now explicitly conditional.
- **Lemma 7.1 (cosh(πX/(2β)), "corners included")** is correct.
  - On the vertical sides, Re ζ = ±X gives w ≥ cosh(πX/(2β))/√2.
  - At the four corners, the limits at the horizontal sides apply. Approached from Q_X ⊂ S_+, h → log μ at the lower corners (since
    ±X ∉ J for large X) and h → log M_s at the upper corners, so the upper limits of v − h − tw there are ≤ 0.
  - Renaming the centre to b and the distance to d_0 is consistent in the statement, the proof (|x − Re ζ| ≤ d_0 + ℓ + s) and Lemma 7.2
    (b = φ_0 + 2jℓ, d_0 = 2|j|ℓ, which gives exactly K_j).
  - The bound cosh(πx/β) − cos(πy/β) ≤ 2e^{π|x|/β} is correct, and "strip" replaces "half-strip".
  - A grep finds no leftover D+ℓ, c±ℓ, cosh a or X−1.
- **Table 2 caption** is correct. In `code/multiplicity_n40.txt`, only sample 19 has min s_A ≤ 0.4 (0.2500); the next smallest
  minima are 0.4307 and 0.4404. So all 26 disks with s_A ≤ 0.4 come from that single sample. This is more precise than the "9 of 26"
  in §2 of my first report: those 9 are the disks with s_A ≤ 0.3, and all 26 come from the same sample.
- **§1.2 (n^{4−2/15})** is accurate on both points.
  - NS20 (`data/src/P127`, lines 170–176) records n^σ ≲ Var ≲ n^{4−σ} and says σ = 2/15 follows from NS09's concentration.
  - "With a prefactor independent of ε … around the median" is accurate *of the proof*. NS09 §4.2 bounds the exceptional set by
    2e^{−cτ²n}, an absolute prefactor. The C(ε) in NS09 §4.1 enters only through "for large n" (needing P(E) < ¾), which is removed
    by the same trivial case split as in Lemma 6.1 here.
- **§1.3 citations ([NS09, §§4.1 and 4.4]; "outcome of the optimisation in [NS09, §4.4]")** are correct: the parameter tuning and
  c(ε) ≃ min(ρ², τ²) ≃ ε¹⁵ are in NS09 §4.4 "Tuning the parameters", source lines 747–790.
- **Corollary 1.3 (q → p_γ)** is a consistent rename (6 occurrences, none left over), and the algebra is unchanged.
- **Lemma 4.2 (P → Q)** is renamed consistently in the lemma and in the proof of Theorem 1.2.
- **Lemma 7.6 ("no explicit value of n_m")** is correct.

### Build, metadata, scripts, writing rule
- A fresh pdflatex ×3 build in `/tmp` has a clean log (no errors, warnings, overfull or underfull boxes, or undefined references)
  and 19 pages.
- pdfinfo shows Author "Curated by Paata Ivanisvili", Creator and Producer empty, and the correct Title. The text of the repository
  `main.pdf` is identical to the fresh build.
- `code/` is unchanged: the scripts are byte-identical to my audited copies, and the stored outputs are byte-identical to my
  earlier reruns. So nothing needed rerunning.
- Writing rule: company or product names occur only in the final acknowledgment line (main.tex:735). `REVISIONS.md` and `STATUS.md`
  are clean.

### Final verdict (re-review): **PASS**
