Curated by Paata Ivanisvili

# AUDIT — target `positivity-volume-smooth` (problem N084, part (b), smooth metrics; 29 December 2026, PT)

**Subject.** Nazarov, Polterovich and Sodin (Amer. J. Math. 127 (2005), Section 7.4) ask to extend their Theorem 1.4 and to explore the local asymmetry of the sign of eigenfunctions in higher dimensions. Sheet N084, part (b): the optimal lower bound, in terms of λ, for Vol({f_λ>0}∩D)/Vol(D) over all metric balls D with {f_λ>0}∩½D ≠ ∅, n ≥ 3. Real-analytic metrics: (log λ)^{1−n}, sharp (target `positivity-volume-analytic`). This target: smooth metrics.

## Verdict: VERIFIED (hostile audit and blind reconstruction passed, both parts)

**Result.** For every n ≥ 3 every C^∞ neighbourhood of the round metric on S^n contains a smooth metric with eigenfunctions f_j, eigenvalues λ_j → ∞, and metric balls D_j centred at zeros of f_j, with radii (1+o(1))λ_j^{−1/2}/128, such that Vol({f_j>0}∩D_j) ≤ λ_j^{−c}Vol(D_j), c = c(n) > 0. So the logarithmic bound of the real-analytic case (and of dimension two) is false for smooth metrics.

| Claim | Statement | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|---|
| P1 | Part I, Theorem 1: for every small τ a stratified profile of fineness τ with constants independent of τ and volume outside the islands ≤ C τ^{c_V} | VALID, no fix needed | PROVED (with a constant scale function) |
| P2 | Part I, Corollary 2: finite version | VALID | PROVED |
| P3 | Part I, literature | confirmed by a short search | not checked |
| R.1 | Part II, Theorem R(1): realization, finite version | VALID | PROVED |
| R.2 | Theorem R(2): power version, exponent (1−ε₁)min(1,c_V)/50 | VALID | PROVED, with the stated exponent |
| R.3 | Theorem R(3): one profile gives C_n V | VALID | PROVED |

Part I together with R.2 gives the result. No statement had to be corrected.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | afb6911f71c2709fd44ecef46bcd4a01 | Part I, audited text (14:48 PT) |
| `audit_hostile_A.md` | 3a3ff4bf20ee1c3c8661d28b37159fb0 | hostile audit of Part I, 15:17 to 17:05 PT; cosmetic remarks C1–C7 |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | b5ea82ceca05950aa0274d567426fd74, 28df41da94fbc44a98e150e13814c3a1 | statements for the blind reader; blind reconstruction, 15:38 to 16:44 PT |
| `constructor_B.md` | cf1981f7b5a32c3edbc061a4e970c775 | Part II, audited text (15:11 PT) |
| `audit_hostile_B.md` | 26e7801834a6bd50db2a1b3dc66e7b27 | hostile audit of Part II, 15:17 to 16:00 PT; six cosmetic items |
| `blind_statements_B.md`, `blind_reconstruction_B.md` | 0320b53aaac96195ae762f4a38b04be5, dc5b13c1de353d3d6f640783d07b77e7 | statements for the blind reader; blind reconstruction |
| `paper/positivity-volume-smooth/main.tex` | see its STATUS.md | merged proof |

## Which proof is used in the paper

For every step the shorter one was taken. A, B = constructors; HA, HB = hostile audits; RA, RB = blind reconstructions.

| Paper | Source | Remark |
|---|---|---|
| Definition 4.1, Theorem 4.2 | A Theorem 1, B Definition 1.1 | one small parameter τ instead of τ, ρ(y), ρ_*; the exponent of r and the radius of the first tube are fixed (½ and ⅛), so all constants depend only on n; the condition at the saddles is a little stronger (all positive eigenvalues exceed the modulus of the negative one) |
| Lemma 5.1, Definition 5.2 | A 4.2–4.4; HA Lemma A1 for part (b) | |
| Lemma 6.1 (corrugation) | A Lemma R with the exact formula of HA 3.1 | other exponents (σ = s^{1/16}, q_c ≈ s^{7/8}, q_r ≈ s^{23/8}): reserve s^{1/8} instead of s^{1/20} |
| Lemma 7.1 (island) | A Lemma I, simplified as proposed in RA Section 8 | the potential is radial in all n variables; the bump μ(y″) and the estimates at the edge of its support are not needed |
| Lemmas 8.1, 8.2, 9.1 | A Lemmas W, 0, P | the factor of the potential only has to be ≤ 1 |
| Section 10 | A Section 9; RA 4.3, 5.4, 6 | the iteration stops by itself because the sides are halved; constants of all derivatives fixed once (RA 4.3); size of the gradient (RA 5.4); constant scale (RA 6) instead of the function ρ of A 11.3 |
| Remark 10.2 (n = 2) | HA 6.1 (item C5) | |
| Section 12.1, 12.2 | B 4.1 | the function r is modified near one point of Σ at a fixed distance; this replaces the interpolation in B 4.2 |
| Lemma 12.1 | B Lemma 4.2 | |
| Lemma 12.2 | RB Lemma 4.2 | shorter than B Lemmas 4.3, 4.4 |
| Lemma 12.3 | B Lemma 4.5 | three cases |
| Lemmas 13.1–13.3 | RB Lemmas 2.1, 2.2 (one phase, n amplitudes); localization from B Lemma 5.3 | |
| Lemmas 13.4, 13.5, Proposition 13.6 | RB Lemma 2.4, Proposition 4.4 | because of the stronger condition at the saddles the change of φ in RB Lemma 4.1 and Section 6 of B are not needed |
| Lemma 14.1 | B Lemma 7.1 | |
| Section 14.2, 14.3 | RB Section 5 | factor N^Γ on the islands, so that U < 0 on the whole islands; bounded random coefficients; B Sections 9, 10 (four regions, boundary layers) are not needed |
| Section 15 | B Section 11 | Λ in place of N² (RB) |
| Lemma 16.1 | B Lemma 13.1 | RB Lemmas 7.1, 7.2 (Morse theory) are longer |
| Section 16.2, Section 17 | B Sections 12, 14 | |

## Cosmetic items of the audits and where they were carried out

No fix was required for the validity. All proposals were taken into account:

| Item | Content | Carried out |
|---|---|---|
| HA C1 | direct reason why the ball contains no saddle point | not needed: the scale function is constant (Section 10.3) |
| HA C2 | λ_max+λ_min of the model is ≥ β/2, not only β/40 | Lemma 7.1, (7.4): β/3 for the simplified potential |
| HA C3 | c₃ < ½ in the choice of ρ_* | not needed: 2τ is compared with dist(q,I) and dist(q,∂Q′) from (I2) |
| HA C4 | points on common faces: choose one cube | Section 10.3: "let j be the largest index such that x lies in a cube Q"; the changes in the other cubes vanish near x |
| HA C5 | dimension two: P1, P2 are false, proof | Remark 10.2, Section 2.7 |
| HA C6 | the remark on Krylov and Safonov is a heuristic | not in the paper; after Theorem 4.2 the paper says that we do not know whether the factor τ can be improved |
| HA C7 | small reserve s^{1/20} in one term | other exponents in Lemma 6.1 |
| HB 1 | doubling exponent of f_j on D_j | Section 18.1: the upper bound N^{1/2}, with proof; no lower bound is stated |
| HB 2 | definition of the set 𝒜₂ | not needed: another decomposition (Section 14.3) |
| HB 3 | precise meaning of "between two negative powers" | Corollary 1.2 (number α_n), sheet N084 |
| HB 4 | references [Georgiev–Mukherjee], [Mukherjee] | Section 1.3, sheet N084; both places read at the source |
| HB 5 | shorter reason why no nodal domain lies in D_j | Section 1.3, "Single nodal domains" |
| HB 6 | dependence of E₅, η₀ | Section 11.1 (η₀ is the smallest of the needed numbers); E₅ is replaced by the explicit number 16(B+2Γ+5) in Lemma 16.1 |

## Statements: changes against the audited texts

1. The paper states the result with c = c(n) > 0 (in fact c = c_V/84) and fixes the exponent ½ of the envelope near Σ. The target has a free exponent ε₁ and c = (1−ε₁)min(1,c_V)/50. This is a different normalization, not a correction.
2. Theorem R(1) (finite version) and R(3) (one profile) are not stated separately; they are special cases of the construction.
3. "The optimal bound lies between two negative powers of λ" is stated for the class of all smooth metrics, by the number α_n: 0 < c(n) ≤ α_n ≤ (n−1)/2 (Mangoubi), and ≤ (n−2)/4 by Part C of the target `centres-revolution-positivity`.

## Third reading (integrator, 29 December 2026, 17:05 to 19:04 PT)

I derived every step of the merged proof again while writing. Result: no error in the constructors' texts, the audits or the blind reconstructions that affects a claim. Observations:

1. In the hostile audit of Part II the table of Section 5 says that for n = 2 the proof breaks down at two places, one of them the relation d = q^{n/(n−2)} in the exact correction. The second place is no obstruction: for n = 2 one takes the positive factor β^{−1/2}, and the density is free (Remark 15.4). For n = 2 the proof breaks down in Part I (Remark 10.2) and at the saddles (Lemma 13.4). No claim is affected.
2. With a potential that is radial in all variables (proposal of the blind reader of Part I) the Hessian at a saddle has n−1 nearly equal positive eigenvalues and a negative one of about half their size. This makes the treatment of the saddles in Part II short: no change of the profile near the saddles (RB Lemma 4.1) and no separate saddle functions with an extra weight (B Section 6).
3. It is enough that the potential does not increase. The number of generations is automatically at most about log₂(1/δ).
4. The former Theorem 3 of the sheet N084 (lower bound for all smooth metrics) is not superseded by the new theorem, which is an upper bound for special metrics. Both are kept.

**Two fresh readers of the merged text.** Because the paper combines two proofs, the integrator had the first complete version (`main.tex` md5 d1038f0a89dabbaf8e63f72aca6f9946) read line by line by two automated readers who had seen nothing else on this problem: one for Part 1 (Sections 3 to 10), one for Part 2 (Sections 11 to 17, and the statements in Sections 1, 2, 18). Both found the proofs complete and correct: no fatal error and no gap. They proposed 19 and 13 small changes (explanations, order of the list of constants, wording of remarks) and some single sentences. All were carried out, except where another sentence says the same. Two changes concern statements outside the proofs: the remark after Theorem 4.2 (every positive power τ^{5/m} is possible in the place of τ), and the reason why the metrics are not real-analytic (the eigenvalues λ_j are simple, those of the round metric are not; so S(h;N,ε) in Section 17 now contains "simple"). Reports: `paper/positivity-volume-smooth/reader_report_part1.md`, `reader_report_part2.md`. These readings do not replace the two paper audits.

## Credits

Method: the two unrefereed manuscripts of September 2026, DOI 10.83295/duty-da3s ([A1]) and 10.83295/pfjx-26d3 ([A2]): envelope with a strict inequality for two second derivatives, corrugation that preserves it, complex waves and their random sum, scalar correction, positive factor, repair in an annulus, simplicity, iteration. The paper credits them in the abstract, in Section 1.4 and at each place where the method is used. New as far as we can tell: the islands and the iteration that exhausts the volume, the envelope r^{1/2} at a sphere of codimension two, the waves at saddle points, the correction in all dimensions, the conclusion about signs. Expected answer in the literature: Georgiev and Mukherjee (Calc. Var. 58 (2019), Section 4.3.3), Mukherjee (arXiv:2103.11633v4, Section 3.1.2).

## What is settled, and what is not

Settled (after both checks): for smooth metrics and every n ≥ 3 no bound of logarithmic type and no bound λ^{−o(1)} holds in part (b) of the sheet. Not settled: the best exponent; given or generic smooth metrics, Gevrey and quasi-analytic classes; manifolds other than S^n and products S^n × M′; balls of radius much larger than λ^{−1/2}, in particular a fixed ball and large λ.

All checks were made by automated readers. The status of the problem is decided later by independent readers and not by this record. The paper itself has not been audited yet. *(Added on 31 December 2026: it has been audited since then. `paper/positivity-volume-smooth` is final, version 3, 29 December 2026, 20:40 PT; both paper auditors derived all proofs of Sections 4 to 17 again. Appendix A, which was written at the merge, was read afterwards by auditor 1, see `appendixA_reading.md` there.)*

**31 December 2026, 05:27 PT: label of N084 back to partial.** From 29 December, 20:50 PT, to this day N084 was recorded as solved (three readers of the printed passage, 3 of 3). Two new readers with the stricter rule of 30 December voted for partial (`catalog/recheck/strict_1231_4.md`, 65:35; `strict_1231_6.md`, 70:30), because part (b) of the sheet asks for the optimal bound for smooth metrics, and only the range 0 < c(n) ≤ α_n ≤ (n − 2)/4 of its exponent is known. The verdicts of this record do not change: Theorem 3 stands as proved and checked. Open: the value of α_n, already for n = 3.
