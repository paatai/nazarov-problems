Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# STATUS: Power-law local asymmetry of Laplace eigenfunctions on smooth manifolds of dimension at least three (problem N084, part (b))

Version 1, 29 December 2026, 19:04 PT. 31 pages, `amsart`, 26 references. Problem N084 (P034-Q4), Nazarov, Polterovich and Sodin, Amer. J. Math. 127 (2005), Section 7.4, the question on eigenfunctions in dimension n ≥ 3, for smooth metrics.

`main.tex` md5 5d2ea16e4e096da46c2e8eec0a7229fc; `main.pdf` md5 bf2d658a4696e799a662926a08cca206 (changes with every build). Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed.

**Why a new paper.** `paper/positivity-volume-analytic` treats real-analytic metrics and harmonic functions; `paper/local-asymmetry-sharp` and `paper/quasisymmetry-scale` treat surfaces. The lower bound (log λ)^{−n}λ^{−(n−2)/4} for all smooth metrics (sheet N084, Theorem 4; `targets/centres-revolution-positivity`, Part C) has no paper. It is mentioned in Section 1.3 as a result whose proof will be published separately, and it is not used.

## Contents

* **Theorem 1.1.** n ≥ 3. There is c = c(n) > 0 such that every C^∞ neighbourhood of the round metric on S^n contains a smooth metric g with eigenfunctions f_j, eigenvalues λ_j → ∞, and metric balls D_j centred at zeros of f_j, with radii ϱ_j, ϱ_j√λ_j → 1/128, such that Vol({f_j>0}∩D_j) ≤ λ_j^{−c}Vol(D_j) for all j.
* **Corollary 1.2.** α_2 = 0 (Nazarov, Polterovich, Sodin) and 0 < c(n) ≤ α_n ≤ (n−1)/2 for n ≥ 3 (upper bound: Mangoubi), where α_n is the best exponent for the class of all smooth metrics.
* Section 2: the idea of the proof (two pages). Section 3: conventions and the order of the constants, stated once.
* **Theorem 4.2** (Part 1, Sections 4 to 10): stratified profiles of every small fineness τ with constants that depend only on n, volume outside the islands ≤ C_Vτ^{c_V}. Remark 10.2: for n = 2 there are none with small volume.
* **Proposition 11.1** (Part 2, Sections 11 to 16): one step of the construction. Section 17: persistence, one metric, proof of Theorem 1.1. Section 18: doubling exponents, open questions.

## Sources (md5)

| File in `targets/positivity-volume-smooth/` | md5 |
|---|---|
| `constructor_A.md` (Part I) | afb6911f71c2709fd44ecef46bcd4a01 |
| `audit_hostile_A.md` (VALID; C1–C7 cosmetic) | 3a3ff4bf20ee1c3c8661d28b37159fb0 |
| `blind_reconstruction_A.md` (PROVED, level 1) | 28df41da94fbc44a98e150e13814c3a1 |
| `constructor_B.md` (Part II) | cf1981f7b5a32c3edbc061a4e970c775 |
| `audit_hostile_B.md` (VALID; six cosmetic items) | 26e7801834a6bd50db2a1b3dc66e7b27 |
| `blind_reconstruction_B.md` (PROVED, level 1) | dc5b13c1de353d3d6f640783d07b77e7 |

The table "Which proof is used in the paper" (statement of the paper, source, remark) and the list of all cosmetic items with the places where they were carried out are in `targets/positivity-volume-smooth/AUDIT.md`.

## Readings before the paper audit

The writer derived every step again. The first complete version (md5 d1038f0a89dabbaf8e63f72aca6f9946, 30 pages) was then read line by line by two automated readers who had seen nothing else on the problem: Part 1, and Part 2 with Sections 1, 2, 18. Result: no fatal error, no gap; 19 and 13 minor points or misprints, all carried out in the present version. Their reports are `reader_report_part1.md` and `reader_report_part2.md` (line numbers of the first version). **A paper auditor should not open them before the own audit is finished.**

## Not in the audited texts word by word (please check first)

The paper merges two proofs, so several steps are combinations. All of them were derived again by the writer and read by one of the two readers.

1. **Definition 4.1.** One small parameter τ (scale of the derivatives, radius of the balls at the saddles, factor in the inequality for 𝒮_φ). (P4) requires that all positive eigenvalues at a saddle exceed the modulus of the negative one by c₀A_k. This is stronger than condition (S4) of the target and is proved in (I4).
2. **Lemma 6.1.** New exponents: σ = s^{1/16}, w = s^{3/4}, q_c ≈ s^{7/8}, q_r ≈ s^{23/8}; types s^{7/8} and s³; fraction s^{1/16}; potential with ℓ^{−ε/14}.
3. **Lemma 7.1.** The potential is radial in all n variables (proposal in Section 8 of the blind reconstruction of Part I). Then (7.4), (7.5), the critical points and the level sets are simpler.
4. **Lemma 9.1 and Section 10.1.** The potential only has to be nonincreasing, and the iteration ends by itself after about log₂(1/δ) steps, because the sides are halved. δ = τ^{1/5}, c_V = ε/70.
5. **Section 10.3.** (P3) with a constant scale; also the balls that enter an island.
6. **Section 12.1.** The function 𝔯 (r modified near one point of Σ at a fixed distance) replaces the interpolation at the scale 1/N of the constructor.
7. **Lemma 12.3.** All powers of N for ε₁ = ½, τ = N^{−1/40}.
8. **Lemmas 13.4, 13.5.** Waves at the saddles without a change of the profile near the saddles.
9. **Sections 14.2, 14.3.** The function U with the factor N^Γ on the islands and bounded real random coefficients; the numbers Γ and B.
10. **Remark 15.4.** For n = 2 the exact correction is possible as well (v = β^{−1/2}). So the statement in the hostile audit of Part II that it breaks down for n = 2 is not used; the obstruction for n = 2 is Remark 10.2.
11. **Exponent.** The paper states c = c(n) = c_V/84. The exponent (1−ε₁)min(1,c_V)/50 of the target (for a general power r^{ε₁}) is not stated.
12. Remark 1.3 (products), Section 18.1 (doubling exponents, upper bound only), the discussion of the literature in Section 1.3.

## What a paper auditor should attack first

1. Lemma 6.1, inequality (6.2): the four error exponents 2, 35/16, 31/16, 13/8 must exceed 3/2; the second and the third matrix vanish on (ξ,ξ).
2. Lemma 7.1: (7.4) and (7.5), in particular at the saddle point (where 1+∂₁ψ = 0) and in the annulus R ≤ |y| ≤ 2R; Step 3, one plane for a whole cube without a modulus of continuity of D²φ_Q.
3. Lemma 9.1: both cases with one ε; s₀ is chosen before ε.
4. Lemma 10.1: the highest derivative gets a factor < 1, also at the saddle points (this is why ρ₀ ≤ c₁/8).
5. Section 10.3, (P3): the lower bound of |∇φ| on the whole ball B(y,τ/2), also inside islands; the three kinds of cubes for 𝒮_φ ≥ τA.
6. Section 12.1: 𝔯, the matrix 𝖳, and that η₀ depends only on n.
7. Lemma 12.3: every centre is covered by one of the cases; margin cτ² in Case B; Kμ³ ≥ N^κ.
8. Lemma 13.3: the phase Hessian is bounded independently of the margin μ; the prescribed values and gradients at the centre.
9. Lemma 13.4: order of the choices J₂, J₃, κ₀; the third variable (n ≥ 3).
10. Proposition 14.3: B depends only on n, not on J, D, κ; no point of the sphere is left out.
11. Section 15: the identities (15.2), (15.5), det 𝖠 = σ₁^{n−2}, the count of derivatives.
12. Lemma 16.1 (Harnack), and Section 16.3 (order of the choices).

## References

Checked on 29 December 2026: Crossref records of all references with a DOI except [2], [3]; DataCite records of [2], [3] (titles, dates, abstracts); zbMATH record of [1]; arXiv texts opened at the quoted places: Nazarov–Polterovich–Sodin (Theorems 1.4, 1.5, Section 7.4), Mangoubi (Theorem 1.2, (5.1)), Charron–Mangoubi (Theorem 1.1), Charron (Theorem 1.1), Georgiev–Mukherjee (Section 4.3.3), Mukherjee (version 4, Section 3.1.2; version 5 of 27 November 2026 has no such section), Sogge–Zelditch (Proposition 2; there λ is the frequency), Muirhead–Wigman (Section 1.1, Theorem 1.3), Logunov (both abstracts and introductions); abstracts of Enciso–Peralta-Salas and Buhovsky–Logunov–Sodin. The theorem numbers of [11] (Gilbarg and Trudinger) are quoted from memory. Not opened: Sogge 1988 (quoted through Sogge–Zelditch), Donnelly–Fefferman 1988 (quoted through Nazarov–Polterovich–Sodin (1.3) and Mangoubi), Aronszajn 1957.

The two manuscripts [2], [3] could not be opened from the writer's machine (the site asks for a browser check). The section and lemma numbers quoted from them are those of the two line-by-line checks of this project (`catalog/recheck/deep_check_N086_A.md`, `deep_check_N086_B3.md`). A paper auditor who has the files should compare them.

No computation is used in the proofs. Sanity tests of the writer (not kept): the inequality of Lemma 6.1 with 120 digits for s = 10^{−16} to 10^{−60} (minimum of the trace divided by s^{3/2} between 0.906 and 1), the inequality of Lemma 7.1 for n = 3, 4, 5 on random data (minimum 0.4975 for |y| ≤ R, 0.957 in the annulus; needed: 1/4), symbolic checks of the right inverse in Lemma 13.4 (n = 3, 4), of (15.2), (15.5) and of the Hessian in Lemma 12.1.
