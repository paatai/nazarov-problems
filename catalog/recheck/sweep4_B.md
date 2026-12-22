Curated by Paata Ivanisvili

# Sweep 4, letter B: partial problems, newest postings (22 December 2026)

**First version (11:30 PT), searches not finished.** Start 10:56 PT. Only Pacific time in this file.

Problems: N010, N013, N017, N027, N028, N033, N034, N041, N045, N047, N050, N051, N052, N053, N054, N055, N058, N060, N141, N142, N149. Priority search for results of today: N056, N054, N149.

## 0. Result

- **No serious hit.** No complete proof of an open part was found, and no earlier or simultaneous proof of the results of today on N056, N054 and N149.
- One credit line is recommended (N013), one is optional (N028). No status changes.
- All other relevant new texts were already on the sheets or in our notes.

## 1. Hits that change something (credit lines only)

### 1.1 N013, recommended

C. Liaw, E. Saksman, S. Treil, *Analysis of the singular spectrum for general perturbations*, arXiv:2608.22563v1 [math.SP], 23 August 2026, 57 pages. Complete proofs, not refereed; no dispute found.

What is proved (statements read in the full text; proofs not checked):

- **Theorem 8.2.** Let A be self-adjoint and A_Γ = A + BΓB\*, and let M = B\*EB, M_Γ = B\*E_ΓB be the compressed spectral measures. If M and M_Γ are weak indefinite integrals (true if B is Hilbert–Schmidt, that is, for trace class perturbations, Remark 8.3), then their singular parts satisfy M_s ⊥ ΓM_{Γ,s}Γ (vector mutual singularity). The main step is Lemma 8.4: two operator measures with the operator A₂ condition and a common singular control measure σ have orthogonal ranges σ-almost everywhere.
- **Theorem 1.2.** If K ≥ 0 is of trace class and Ran K is cyclic for A, then for every singular measure σ the spectral measure of A + tK is singular with respect to σ for all real t outside a countable set.
- **Theorem 1.7.** The disintegration theorem of Aleksandrov, ∫ B\*E_tB dt = Γ⁻¹ ⊗ (Lebesgue measure), for all bounded Γ ≥ 0 with bounded inverse, without a condition on the rank.

Why it matters: the item "Perturbations of finite rank" in the section on previous results of the sheet stops at finite rank (Liaw and Treil 2020; Liaw, Martin and Treil 2021). The new paper extends the statement to trace class. For commutators of trace class on one space L²(μ) with singular μ the sheet already has the theorem of Kapustin (2010, Theorem 6.1), so nothing in our results changes. Our own notes cite Theorem 8.2 and Lemma 8.4 (`targets/singular-almost-intertwiners/blind_reconstruction_A.md`), but the sheet does not.

Proposed sentence for the sheet: "For trace class perturbations of self-adjoint operators the vector mutual singularity was proved by Liaw, Saksman and Treil (arXiv:2608.22563, Theorem 8.2)."

It does not touch the open part (testing conditions for commutators of rank at least 2).

### 1.2 N028, optional

D. Chung, *Scale profile, nesting, and the A₂ growth of dyadic paraproducts*, arXiv:2611.20497v1 [math.CA], 16 November 2026, 27 pages. Complete proofs, not refereed; no dispute found.

For one dyadic paraproduct π_b let Φ_b(Q) be the supremum of its norm on L²(w) over all w with dyadic A₂ constant at most Q. For the worst b it is of order Q. **Theorem 1.1:** if the part of b outside the scales |k| ≤ K has BMO norm at most C(1+K)^(−κ), then Φ_b(Q) is at most of order Q^(1−κ) for κ < 1/2, Q^(1/2) log Q for κ = 1/2, Q^(1/2) for κ > 1/2; the first exponent is sharp. **Theorem 1.2:** for a nested chain of intervals the growth is of the smallest possible order Q^(1/2) if and only if the dyadic square function of b is bounded; in general this is necessary.

Why it matters: a further example of information that is lost when one operator is replaced by sparse operators, but in another sense than on the sheet (supremum over all weights with a given constant, not one weight). The paper does not compare with sparse operators. It is cited in our target notes, not on the sheet. Action: optional line in the section on previous results; no effect on the open points.

## 2. Priority search: N056, N054, N149

| Problem | Result of today | Outcome |
|---|---|---|
| N056 | finitely many odd homogeneous kernels suffice for every non-integer s ∈ (1,d) | No earlier or simultaneous proof. |
| N054 | solutions without atoms are limits of algebraic ones; positive ones after small motions; complete description on a line; Lipschitz graphs | No earlier or simultaneous statement. |
| N149 | exact conditions for multiplicities at most 2, and at most 4 inside the interval | No earlier or simultaneous proof. |

**N056.** The source (arXiv:1604.02014) and three related papers (arXiv:1602.02821, 1612.04754 and the paper of Mateu, Prat and Verdera of 2005) were followed through their citing works since March 2026. Nearest texts, all with integer dimension or for other questions: M. Cao, *The David–Semmes problem in the Heisenberg group*, arXiv:2612.21895 (14 December); J. Li, C.-Y. Shen, A. Volberg, B. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079 (19 December; on the sheet N017); D. Dąbrowski, X. Tolsa, *The measures with L²-bounded Riesz transform and the Painlevé problem*, now published: Mem. Amer. Math. Soc. 321 (2026), no. 1634 (integer dimension n = d − 1).

**N054.** A. Koide, *Reflectionless measures and criticality with compact polar sets*, 5 December 2026, DOI 10.6084/m9.figshare.35233315, is on the sheet. All later records of this author until 22 December (figshare and Zenodo) were looked through; none is on this subject. L. Li, arXiv:2609.27133, is cited in its current version 3. No text on the approximation of solutions by algebraic ones, or on Lipschitz graphs.

**N149.** B. Missaoui, arXiv:2612.15714 (9 December), J. Yan, arXiv:2607.26419, and D. Piao, arXiv:2604.23032 and 2605.06722, are on the sheet. D. Piao, arXiv:2601.12332: in version 2 the author states that two proofs are incorrect. No newer text on sum rules for Jacobi matrices with zeros of higher order.

## 3. Near misses (no action)

- **N010, N028.** A. Limani, S. Pott, *The Bergman projection via averages of dyadic sparse operators*, arXiv:2612.24981v2 (15 December, version 2 of 21 December): weighted bounds with operator-valued weights and constants that do not depend on the dimension, for the Bergman projection only (on the sheet N031). A. Limani, K.-M. Perfekt, E. Rydhe, arXiv:2612.24626 (known).
- **N017.** J. Li, C.-Y. Shen, E. Sawyer and others, arXiv:2610.16123 (on the sheet) and arXiv:2610.15002v2 (compactness; one measure on a curve). E. Sawyer, arXiv:2302.13920v14 (6 December) is the newest version and is cited. Y. Wu, arXiv:2612.24322 (on the sheet N020). F. Jafari, arXiv:2612.25849 (16 December; a Carleson estimate on the bidisc; not related).
- **N027.** A. Osękowski, arXiv:2609.14430 (13 September): sharp weak-type constant for the dyadic square function with one weight. In our notes; another operator. F. Bu, D. Yang, W. Yuan, arXiv:2611.22671 (known).
- **N028.** P. Honzík, A. Lerner, arXiv:2612.32143 (19 December; on the sheet). Wu, arXiv:2612.26274; arXiv:2609.20531; arXiv:2610.08211; arXiv:2609.33560v2 (cited in the paper on matrix weights). No new loss for one operator on one weight.
- **N033, N034.** Ji Li, L. Wu, arXiv:2611.39248 and two related papers (known); J. Li, L. Wu, arXiv:2612.05950v3 (new version of 17 December; Poisson g-function): no sharp exponential constant for the dyadic square function.
- **N041, N045, N050, N058.** arXiv:2610.42142, 2610.40135, 2611.22866 (known). À. Martín-Agüera, L. Prat, arXiv:2612.16295 (10 December; capacities of the fractional heat operator, other kernels). V. Eiderman, arXiv:2612.00562 (30 November; Hausdorff measures of Cantor sets). X. Tolsa's survey arXiv:2607.16457v2 (cited).
- **N051, N052.** arXiv:2609.32179 (known). Two Zenodo preprints on stationary varifolds, 10.5281/zenodo.24271932 and 24464924, do not contain Riesz transforms of measures. arXiv:2612.24157 (15 December; uniform rectifiability in metric spaces; known).
- **N053.** Wang, 10.5281/zenodo.25473752 (known). **N047, N055:** nothing.
- **N060.** S.-S. Byun, Y. Lee, S. Yoo, arXiv:2608.11813 (12 August): equilibrium measures of Riesz gases in a half-space; finite measures with an external field, not reflectionless measures.
- **N141, N142.** D. Galicer, O. Ortega-Moreno, D. Pinasco, arXiv:2606.02567 (1 June; in our notes): weighted polarization inequality in Hilbert spaces. E. Bakaev, A. Yehudayoff, arXiv:2609.30409v3, and arXiv:2607.27483, 2611.00379, 2610.18770 (known). D. Krachun, A. Balitskiy, *Bang's conjecture is true*, hexagonmath.org 2612.01526v2, and Y. Wang, *Relative inradii of convex covers*, hexagonmath.org 2612.01977 (14 December): sums of widths (ℓ¹), while our core question is of ℓ² type; no consequence. M. Werman, arXiv:2612.32629 (discrete planks).

## 4. Table

To be completed (numbers of queries for each problem).

## 5. Sources and limits

To be completed.
