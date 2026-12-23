Curated by Paata Ivanisvili

# Paper audit 2 — paper/nodal-variance-stationary

*The variance of the number of nodal and level components of stationary Gaussian fields* (N225). 22 December 2026, 08:15 PT.

**Audited file:** `main.tex`, md5 1624ef8a657194fa9b9d9bdb685ead3c, 25 pages; it compiles without warnings and overfull boxes. The file was changed twice after it had been handed over (9fbc9dd7… → 4265d49b… at 07:44:33 → 1624ef8a… at 07:45:27 PT). This report is about the last version. The change from the second to the third version (three clarifications) was read as well; the first version was not available to me any more.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 10

Every statement and every proof of Sections 2–8 was read line by line and the key steps were derived again. No gap was found in a theorem. Two of the fixes concern steps of proofs (F4, F9): the argument is right, but a hypothesis of a quoted lemma, respectively a case, is not mentioned. F1 removes a claim of the introduction that goes beyond the theorems, F2 is a slightly stronger consequence of what is proved.

| File in `code_audit2/` | md5 | Use |
|---|---|---|
| `fixes.diff` | 4434283c61a19a5febd2d2420d74c623 | the ten fixes; `patch -p1` in the folder of the paper; result 25 pages, no warnings |
| `check_level.py`, `check_level.txt` | | numerical test of the two-point estimate of Lemma 3.2 at levels ℓ = 0, 1, 3 (evidence only) |

**Disclosure.** The auditor is the author of the reports [A3] and [A4] on which the paper is based. He did not write this text. For the parts whose printed proof follows [A3] or [A4] his reading is not independent: Proposition 3, Theorem 4(a), Lemma 5.1, Theorem 7(a), Theorem 8 with Lemma 7.2, Lemma 7.1 for excursion sets, and Theorem 9(a), (b), (c), (e). All of these were checked twice before (hostile audit and blind reconstruction). **One statement has no independent check so far: Remark 6.3 (mixed spectra), whose source is a remark in [A4]. Its independent reading has to come from paper audit 1.** The parts that are new in this paper (Lemma 3.2, Proposition 4.1, Remark 2.2, Lemma 2.3(b), the second part of Remark 7.3, the arrangement of the proof of Theorem 9(d)) are not by the auditor; for them this reading is independent.

## 1. The ten fixes

**F1 (Section 1.1).** *Old:* "for all fields with C³ paths whose spectral measure has a mass of at most CR^{−m} on balls of radius 1/R and decays at infinity." *New:* "for all fields with C³ paths and a spectral density that satisfies (1.3) below, for instance a bounded density with compact support." *Reason:* the old sentence claims too much. The density in Remark 2.2 is bounded, it tends to 0 at infinity (it is at most C/|ξ|), and the paths are C³, but B(R) is unbounded; so Theorem 2 does not apply.

**F2 (after Theorem 9).** *Old:* "except those with ν′(ℓ) = ν″(ℓ) = 0 if α < 1." *New:* "except those with ν′(ℓ) = ν″(ℓ) = 0 if α < 2/3. (For 2/3 ≤ α < 1 the bound in (b) is O(R^{2+ε}), and Var N_R ≥ cR² by [IvL, Theorem 4].)" *Reason:* in the plane the error term in (b) is O(R^{4−3α+ε} + R^{2+ε}), and 4 − 3α ≤ 2 for α ≥ 2/3. So the exponent is known there.

**F3 (Section 1.4, Theorem 9, Section 8).** *Old:* 0 < α < min(2, m) (three times). *New:* 0 < α < 2. *Reason:* m ≥ 2 throughout.

**F4 (Lemma 7.1, last step for level sets).** *Old:* "Now [IvM, Lemma 2.3] with the open set Λ_R − x, respectively with a ball that contains B̄_ϱ and all bounded arms, shows that the number …" *New:* "Now we apply [IvM, Lemma 2.3]: for the first claim in ℝ^m, with a ball Λ that contains B̄_ϱ and all bounded arms; for the second claim with Λ = Λ_R − x, in a neighbourhood of Λ̄ in which g has no other critical point with the value 0. It shows that the number …" *Reason:* the quoted lemma needs zero sets that are locally path connected in the whole manifold Y. In the second claim u is only assumed to have one event in the closed window; outside it can have critical points at the level ℓ, and then the lemma cannot be applied with Y = ℝ^m. (The same point was fixed in the final version of [IvM], proof of Proposition 6.4.) A component of the zero set in Y that is contained in Λ is also a component in ℝ^m, because it is compact and open in the zero set; so the counts agree.

**F5 (Remark 7.3, second part).** *Old:* "In fact, for such a saddle point x the parts of {F > F(x)} ∩ D_R near x lie in two different components. Both of them meet ∂D_R, because otherwise …" *New:* "By definition these are the saddle points x for which the two parts of {F > F(x)} at x lie in different components of {F > F(x)} ∩ D_R, and the two parts of {F < F(x)} at x in different components of {F < F(x)} ∩ D_R. The first two components both meet ∂D_R, because otherwise …" *Reason:* the argument that follows uses the definition of [BMM22] (compared with the source), which was not stated.

**F6 (Section 1.7, question (2)).** *New text:* "(2) For strongly correlated fields: the order at levels with ν′(ℓ) = 0 if m ≥ 3 and 1 ≤ α < 2, where one can expect R^{2m−2α} for α < m/2 and R^m for α > m/2; the order at levels with ν′(ℓ) = ν″(ℓ) = 0 if α < 1; and asymptotic formulas for α ≥ 1 at levels with ν′(ℓ) = 0 in the plane." *Reason:* the old text names only 1 ≤ α < m/2. For m = 3 and 3/2 ≤ α < 2 the paper has only the bounds cR³ and CR^{4+ε}, and the levels with two vanishing derivatives are open as well.

**F7 (Section 1.5 and bibliography: missing credit).** *Added* before "We searched the literature": a paragraph on local functionals. For them the role of the first chaoses is well known: square integrable covariances [Gas25, Theorem 1.7]; dominance of the second chaos for monochromatic waves at generic levels [GPS26]; cancellation of the second chaos for the zero set; and, directly related to the last statement of Corollary 6, the second chaos of the number of nodal components of random spherical harmonics vanishes in every dimension [GMPPS25, Corollary 2.20]. Three bibliography items (arXiv:2501.07356, 2606.07842, 2512.17076). *Reason:* the sentence "apart from the cases that we mentioned they are new" is fair only with these references; the problem sheet and the companion paper [IvU] already have them. The first and the third source were opened; for the second one the abstract was compared.

**F8 (Section 1.1).** *Old:* "Nazarov and Sodin [NS09, NS16] proved that R^{−m}N(R;F) converges to a constant under mild assumptions." *New:* "Nazarov and Sodin [NS16] proved that … mild assumptions; for random spherical harmonics see their earlier paper [NS09]." In the next sentence "these are" becomes "the assumptions are". *Reason:* [NS09] treats spherical harmonics, not stationary fields.

**F9 (proof of Lemma 3.2).** *Added* after "This gives the second claim": "; the argument is the same if x and y belong to two different ones of the sets Λ_R and facets". *Reason:* the proof fixes one set 𝓛 for both points, but the second claim is used in Section 8.6(i) for a point in the window and a point on its boundary.

**F10 (source file).** The switch `\ifgeneral … \fi`, its comment in the preamble, the branch `\else` in Section 1.7, which is never printed, and two unused macros are removed. *Reason:* no unused parts; the switch was made for the case that the checks of [A4] would fail, and they are final. The printed text is the same with and without the switch (compared).

## 2. What was checked

"Correct" means: proof complete and correct. "New" marks what only the writer had read before (STATUS.md).

| Part | Result |
|---|---|
| Section 2.1 (consequences of (A)) | correct; that (A) contains no condition on ∂_v³F is enough for all later steps |
| Lemma 2.1, formula (1.2) | correct, with constants that depend only on m in (1.2); duality, the localization in frequency and Schur's test were derived again |
| Remark 2.2 (integrable covariance, B(R) unbounded) — new | correct: moment of order 8, ‖K‖_{L¹} ≤ C∑2^{−k}, and B(cn_k) ≥ c2^{−k}J_k^m = c2^{k(m−1)} |
| Lemma 2.3 (count along a path), part (b) for C¹ paths — new | correct; the claim in its proof is uniform over the set 𝒬, which is what (b) needs |
| Lemmas 2.4, 2.5 | correct |
| Lemma 3.1, (3.2) | correct |
| Lemma 3.2 (one cell, every level) — new | correct, with F9. The conditional means of the Hessians grow at most like 𝗊^{1/2}, and the density contains e^{−𝗊/2}; det Σ ≥ cλ²(λ+ϱ)^{2k} also on the sphere. Tested numerically at ℓ = 0, 1, 3: the normalized quantity stays bounded for λ from 10^{−1} to 10^{−5} |
| Theorem 1 | correct |
| Lemma 3.3 | correct |
| Proposition 3 (Section 4.1) | correct; also the bound that is uniform in all levels, which is needed for (4.1) |
| Proposition 4.1 (normal limits) — new | correct. Order of the limits: R → ∞, then ε → 0, then s → 1. ‖DT̃‖² ≤ C_*B(R)³R^m = C_*(B(R)/R^m)β_R², and B(R) = o(R^m) |
| Theorem 2 | correct; the lower bound is [IvL, Theorem 4], whose hypotheses (C² paths, μ not singular, open cube or ball) are satisfied |
| Lemma 5.1, Theorem 4, Remark 5.2 | correct; (5.3) uses B(R) → ∞, as stated |
| Corollary 5, Corollary 6 | correct. Cross-check: for the isotropic plane wave in discs (1.4) gives (8/3)ℓ²ν′(ℓ)²R³, which is [IvU, Theorem 1.4(c)] |
| Theorem 7, Lemma 6.1, Remark 6.2 | correct. Cross-check of (1.5): for μ_s = (1+s)μ it gives ν′(0) = ½ℓc_⋆(ℓ), as scaling does |
| Remark 6.3 (mixed spectra) | correct, but not an independent reading (see the disclosure) |
| Lemma 7.1, Lemma 7.2, Theorem 8, (7.2) | correct, with F4 |
| Remark 7.3, first part | correct |
| Remark 7.3, second part ([BMM22, Assumption 2.6]) — new | correct, with F5; both bounds in the assumption, δ_R R²(b′−a′) and CR, are proved |
| Section 8.1–8.3 (Lemmas 8.1, 8.2) | correct; powers of L₁, L₂, n and the constant p close to 1 were derived again |
| Section 8.4, 8.5, Theorem 9(a) | correct |
| Section 8.6, Theorem 9(b), (e) | correct; all exponents in (i)–(v) were derived again, with the three extreme points (λ, n) = (1,1), (1,R), (R,R) in (iv) |
| Theorem 9(c) | correct |
| Theorem 9(d) (existence of isotropic examples) | correct: uniformity in λ (only the component F is shifted), exchange of the limit and the sum, and the heat equation with ∂_τ = ½K(0)∂_ℓ² |

**Numbers quoted from the companion papers.** All agree with the final versions. [IvM], md5 9dc514f4… (07:32 PT): Section 2.5, (2.2), Definition 2.2, Lemmas 2.1, 2.3, 2.7, (4.2), Remark 4.5; the statements were compared as well. [IvL], md5 44aec370…: (2.1), Section 2.2, Lemmas 2.2, 2.3, 2.4, Theorems 2, 4, 6, Corollary 5. [IvU], md5 431c4769…: Theorems 1.1, 1.4.

**Other citations compared with the sources.** [BMM22] (arXiv version 2): Assumption 2.6, Conjectures 2.21, 2.22, Questions 2.23–2.25. [BMM25]: Section 1.2.1 with the literal quotation, Theorems 3, 4, Corollary 2, Question 1, Lemma 13 with Remark 14. [BMM24]: β > 9d. [McA26] (version 2): C⁴ paths, Theorem 2.3, Lemma 4.4. [MM25]: results at non-critical levels, limit that is not Gaussian for d = 3. The quotation of Question 2 and the hypotheses of [Sod16, Theorem 1] agree with the verified text on the problem sheet; the lecture notes themselves were not opened. [NP12, Theorem 2.9.1] agrees with two papers that quote it. Bibliographic data of the items that are not in [IvM] were compared with Crossref; no difference.

**Conjecture 2.21 of [BMM22].** The fields of Remark 6.3 satisfy its hypotheses (Assumptions 2.1, 2.5, 2.6), and for a set of s of positive measure the nodal count has a variance of the order R³. So the conjecture is not true for level sets as it is stated. The text says this in a careful form ("needs a condition on the whole spectral measure"); it depends on Remark 6.3.

**Literature.** Searches on arXiv (08:00–08:05 PT; components, nodal domains, excursion sets, monochromatic waves, long-range dependence; recent papers of the authors closest to the subject): no result that would change the claims of novelty.

**Claims.** The restrictions listed in STATUS.md are respected. Question 2 is not called solved, and the monochromatic wave at the nodal level is named as the main open case. The claims agree with Theorems C, D, E of the sheet; beyond the sheet are only the weaker condition (A), Remark 2.2, Remark 6.3 and the second part of Remark 7.3, all with proofs in the paper. House style (author line, acknowledgment, no other names): correct.
