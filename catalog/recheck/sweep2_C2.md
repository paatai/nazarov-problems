Curated by Paata Ivanisvili

# Second literature sweep, batch C2 (N086–N089, N091–N098, N225)

Working time: 21 December 2026, 19:17–21:05 PT. Verdicts are proposals. Everything other than NO CHANGE needs a second, independent check before a sheet is changed.

| Problem | Verdict | One line |
|---|---|---|
| N086 | CLAIMED (unchanged) | New reception: Xie–Zhang (arXiv:2610.28391v2, 1 Nov 2026) use the claimed counterexamples for n = 3, 4 as established. No human check of the proofs found. |
| N087 | NO CHANGE | No exponent below 15 in the literature. |
| N088 | NO CHANGE, but the sheet needs a correction | The exact form (a), Var = (b+o(1))n², is doubtful: a log factor is allowed by the experts' own conjecture, proved for two sister functionals, and predicted for N with an explicit constant (lead L2). |
| N089 | NO CHANGE | It is Arnold's problem on spherical functions. Karpushkin's bounds (1981–2010) are missing from the sheet; they do not beat Pleijel asymptotically. |
| N091 | NO CHANGE | Only a small averaged improvement of the trivial bound (lead L5). |
| N092 | PARTIAL – NEW RESULT BY COROLLARY (negative) | Reading (ii) is false for −Δ+V on the round sphere, for a C^∞-open set of arbitrarily small V: a positive proportion of the eigenfunctions have N(φ_j) ≤ (a/2)λ_j (lead L1; numerics confirm). For generic metrics in an open set near the round one the same follows by a sketch (lead L1b). |
| N093 | PARTIAL – NEW RESULT (three papers missing from the sheet) | Muirhead 2022: planar additive fields without positive correlation have bounded nodal domains. Rivera 2021: percolation for monochromatic waves in high dimension. Dewan–Muirhead 2023: explicit lower bound for the tail in the plane. |
| N094 | NO CHANGE | No variance or CLT for component counts on manifolds. |
| N095 | NO CHANGE | The two relevant 2026 papers are already on the sheet. |
| N096 | NO CHANGE | New: a rigorous inequality that reduces the conjectured lower bound n^{2−ε} to a statement about the mean (lead L2a, complete proof), and a conditional lower bound of order R² for the plane wave (lead L3). |
| N097 | Proposal: SOLVED (preprint), negative answer | I read the whole proof of Kukavica–Xu, Theorem 4, line by line: no gap. Nazarov's own counterexample (2024) is recorded in the refereed survey. |
| N098 | Proposal: SOLVED (preprint), negative answer | I read the whole proof of Frank–Ivanisvili line by line: no gap. The curator is an author, so the decision has to be taken by the coordinator. |
| N225 | NO CHANGE | Q5 is the "Sagdeev hypothesis" of plasma physics (Alexander's Conjecture 3.11). New: a dichotomy from two published theorems. Q2: leads L2–L3. |

---

## N092. Nodal components of high-energy eigenfunctions on a perturbed sphere

**Translations.** Quantum chaos: nodal count as a criterion for chaos. Semiclassical analysis: averaged potential, Radon/Funk transform on the space of geodesics, Bohr–Sommerfeld rules, quantum limits. Dynamical systems: KAM tori, quasimodes. Perturbation theory: avoided crossings of nodal lines.

**Searches.**
- Web search: "eigenfunctions of Schrödinger operator on sphere small potential averaged potential … nodal domains count" (5 results), "number of nodal domains … near-integrable … KAM tori" (5), "KAM Hamiltonians are not quantum ergodic" (5), "nodal domains of perturbed integrable system … avoided crossings" (5), Oberwolfach reports (5; report 36/2023 opened, nothing on this question); second round: "nodal count of eigenfunctions of perturbed integrable systems …" (5), "… drastically reduced … correlated avoided crossings" (5), "Counting nodal domains on surfaces of revolution" (5), "perturbed sphere KAM quasimodes nodal domains counting" (5), "generic metric sphere individual eigenfunctions number of nodal domains" (5).
- arXiv API: abs:"nodal domain" since June 2025 (39), abs:"nodal domains" in math.PR (21), abs:"nodal components" (17).
- MathOverflow: "eigenfunctions perturbation sphere" (0), "number of nodal domains" (4, irrelevant).

**Papers opened.**
- Y. Colin de Verdière, S. Vũ Ngọc, *Singular Bohr–Sommerfeld rules for 2D integrable systems*, Ann. Sci. ENS 36 (2003) 1–55, DOI 10.1016/S0012-9593(03)00002-8, arXiv:math/0005264. §3.3, Theorem 3.2 (after Weinstein, Duke 44 (1977) 883–892, and Guillemin, Adv. Math. 42 (1981) 248–282): −Δ+V on S² is unitarily conjugate to −Δ+Ĥ₂+R, with Ĥ₂ = ⊕Π_nVΠ_n, [Ĥ₂,Δ] = 0, principal symbol of Ĥ₂ = the average V^av of V over closed geodesics, R of order −2. So −Δ+V is a quantum *integrable* system up to small terms, however small V is.
- F. Macià, G. Rivière, *Observability and quantum limits for the Schrödinger equation on the sphere*, arXiv:1702.02066; the same authors, *Concentration and non-concentration for the Schrödinger evolution on Zoll manifolds*, CMP 345 (2016) 1019–1054, DOI 10.1007/s00220-015-2504-8. Every semiclassical measure of eigenfunctions of −½Δ+V on S^d is invariant under the Hamiltonian flow of V^av, a completely integrable system for d = 2.
- S. Gomes, *Generic KAM Hamiltonians are not quantum ergodic*, Anal. PDE 16 (2023) 119–171, DOI 10.2140/apde.2023.16.119 (arXiv:1811.07718). Theorem 1.1: for a one-parameter perturbation of a completely integrable *nondegenerate* Hamiltonian, with a mild condition (vi) on the averaged perturbation, quantum ergodicity fails for almost every small parameter. S. Gomes, A. Hassell, JEMS 24 (2022) 1769–1790, DOI 10.4171/JEMS/1146: scarring on individual KAM tori, dimension two.
- A. G. Monastra, U. Smilansky, S. Gnutzmann, *Avoided intersections of nodal lines*, J. Phys. A 36 (2003) 1845–1853, DOI 10.1088/0305-4470/36/7/304. Physics: for wave functions that are "classically integrable but quantum non-separable" the nodal picture differs from random waves. G. Blum, S. Gnutzmann, U. Smilansky, PRL 88 (2002) 114101: the nodal count separates integrable from chaotic systems.
- H. Aiba, T. Suzuki, *Nodal domain distribution for a nonintegrable two-dimensional anharmonic oscillator*, Phys. Rev. E 72 (2005) 066214, DOI 10.1103/PhysRevE.72.066214, arXiv:nlin/0508019. **The physics forerunner of what follows** (numerics and a perturbative argument, no theorem): for a quartic oscillator with coupling k, the peak of the histogram of (number of inner nodal domains)/(level number) "suddenly drops almost to zero as k becomes nonzero", because the avoided crossings are correlated; the ratio comes close to the Bogomolny–Schmit value only in the chaotic regime k ≈ 0.6.
- P. D. Karageorge, U. Smilansky, *Counting nodal domains on surfaces of revolution*, J. Phys. A 41 (2008) 205102, DOI 10.1088/1751-8113/41/20/205102, arXiv:0801.4873. For simple surfaces of revolution (ellipsoids of revolution, so metrics as close to the round one as we like) the real joint eigenfunctions have a checkerboard nodal pattern, and (number of nodal domains)/j has a non-degenerate limit law. The nodal set of every one with m ≠ 0 is connected (its meridians meet at the poles), so N(φ_j) = 1 for a density-one set of j: reading (ii) fails trivially here, and a genericity condition is indispensable.
- A. Uribe, S. Zelditch, *Spectral statistics on Zoll surfaces*, CMP 154 (1993) 313–346, DOI 10.1007/BF02097000 (record checked, not reread): eigenvalue statistics inside the clusters from the averaged potential.
- S. Zelditch, *Local and global analysis of nodal sets*, arXiv:1808.03342, section on lower bounds: "The question arises whether a (possibly generic) (M,g) possesses any sequence of eigenfunctions for which N(φ_{j_k}) → ∞. It seems like the answer should be 'yes' but so far the problem is open." So no asymptotic count of nodal domains was known to him for eigenfunctions of generic metrics.
- S. Maji, M. Mukherjee, S. Saha, arXiv:2507.04928v2, Theorem B: along an eigenbranch, a small perturbation cannot increase the number of nodal domains.

**What follows.** The expectation in the source ("It is tempting to expect that Theorem 5.7 models what is happening …") fails for individual eigenfunctions when the perturbation is a small potential. Three levels (the first follows from published theorems; the second rests on lead L1, which needs the second check):
1. *Immediate from the published theorems.* Let the even part of V be non-constant, so V^av is non-constant (the Funk transform is injective on even functions). An eigenfunction in the n-th cluster with eigenvalue n(n+1)+μ has all its semiclassical mass on {V^av = μ}. So no sequence of eigenfunctions equidistributes in phase space, and Berry's random wave model fails for *every* subsequence. Any proof of reading (ii) through local random-wave limits (Ingremeau; Romaniega–Sartori) is excluded.
2. *Reading (ii) itself fails* for a C^∞-open set of V that contains arbitrarily small potentials: lead L1 below (about one page; all ingredients are published).
3. *Metrics.* The same mechanism works near a triaxial ellipsoid that is close to the round sphere, with KAM tori instead of the exact normal form. It gives a non-empty open set U of metrics, containing metrics arbitrarily close to the round one, in which reading (ii) fails for generic (residually many) metrics: lead L1b, a sketch from published theorems. So the expectation of the source for "a generic Riemannian metric g that is sufficiently close (with several derivatives) to the constant one" should fail for individual eigenfunctions as well.

A remark for contrast: for V = 0, almost every orthonormal eigenbasis of the round sphere does satisfy N(φ_j) = (a+o(1))λ_j for all j → ∞ (each element of a Haar-random basis of H_n is uniform on the sphere of H_n; [NS09, Theorem 1.1] and Borel–Cantelli). A perturbation selects one special basis.

**Numerical check** (mine; float64, eigenfunctions of Π_nVΠ_n for V = random quadratic form + random quartic form; number D of nodal domains, grid 40 points per wavelength; domains whose peak is below 10⁻⁸ of the maximum are not counted, because they lie in the exponentially small region and are rounding noise):

| | n = 40 | n = 80 | n = 160 |
|---|---|---|---|
| random spherical harmonics, D/n² | 0.065 | 0.063 | 0.061 |
| eigenfunctions, mean of D/n² over 11 quantiles of the cluster | 0.012 | 0.0064 | 0.0032 |

So D ≈ 0.5 n, not a·n². The true eigenfunctions of −Δ+V (Galerkin in degrees n−4…n+4, sup|V| = 0.47, with an odd part) give 0.011–0.016 (n = 40) and 0.004–0.010 (n = 80).

**Verdict.** PARTIAL – NEW RESULT BY COROLLARY: reading (ii) has a negative answer for small potentials on the round sphere (L1, about one page) and, by the sketch L1b, for generic metrics in an open set that comes arbitrarily close to the round metric; reading (i) is unaffected. *Remains open:* reading (i) as on the sheet; for reading (ii), a written proof of L1 and L1b, and any positive statement (for instance for metrics far from integrable ones). The sentence on the sheet "Nothing unconditional is known, for perturbed spheres" should be replaced after L1 has been checked. No mathematical paper states the nodal-count conclusion; the effect was seen numerically by Aiba and Suzuki for another system.

---

## N093. Is the nodal domain containing the origin a.s. of finite volume?

**Translations.** Percolation without positive association; "no percolation at criticality". Plasma physics and turbulence: closed streamlines of random two-dimensional flows ("Sagdeev hypothesis"). Statistical topography: coastlines, contour loops. Additive random fields, corner percolation, additive Brownian motion.

**Searches.** Web: nodal lines of the random plane wave bounded (5), streamlines/level lines of random flows (5), planar percolation without positive association (5), Rivera's title (5), talks 2025–26 on critical percolation of the plane wave (5). arXiv: papers of Muirhead (38), Vanneuville (14), Severo (24), Beliaev (34), Rivera (16), Gayet (26), Tassion since 2024 (4), McAuley (10); abs:"percolation" AND abs:"FKG" since 2024 (12); abs:"level set percolation" since June 2025 (9). None of the hits below is on the sheet.

**Papers opened.**
1. **S. Muirhead, *Boundedness of the nodal domains of additive Gaussian fields*, Theory Probab. Math. Statist. 106 (2022) 143–155, DOI 10.1090/tpms/1169, arXiv:2111.09059v2 (18 Nov 2025, small correction of the published version).** Setting: f(x₁,x₂) = g₁(x₁)+g₂(x₂), g_i independent stationary centred Gaussian processes, a.s. C², K_i(x) log|x| → 0. Theorem 1.2: for ℓ ≤ 0 all components of {f ≤ ℓ} are bounded a.s.; for ℓ > 0 there is a unique unbounded component. Remark 1.3: no positivity is assumed (example K_i = cos(x)e^{−x²}); "the first examples of smooth non-positively-correlated Gaussian fields for which the boundedness of the nodal domains has been established rigorously". Theorem 1.5: for f = g₁+…+g_d, d ≥ 3, every {f ≤ ℓ}, ℓ ∈ ℝ, has an unbounded component. Theorem 1.8: box-crossing estimates at level 0 if and only if K₁(0) = K₂(0).
   *Match check.* The spectral measure is ρ₁⊗δ₀+δ₀⊗ρ₂. K_i → 0 excludes atoms, the support is not in a line, and the moment condition is (ρ1) up to regularity. (ρ4) holds for instance if supp ρ_i = ℝ: take û(x) = cos αx₁+cos βx₂−c with 0 < c < 2, whose positive set has bounded components. So part (a) is answered positively for a class of planar fields with sign-changing covariance, and negatively for these fields in every dimension m ≥ 3. The covariance does not tend to 0 along the axes, so the case κ → 0 with sign changes (random plane wave) is not covered.
2. **A. Rivera, *High-dimensional monochromatic random waves approximate the Bargmann–Fock field*, preprint, HAL hal-03320870 (16 Aug 2021).** Theorem 1.2 and Corollary 1.3: there are n₀ and ℓ̄ > 0 such that for n ≥ n₀ and |ℓ| ≤ ℓ̄ the monochromatic wave f_n on ℝⁿ has, a.s., an unbounded component of {f_n = ℓ} ∩ ℝ³, and {f_n+ℓ ≥ 0} ∩ ℝ³ percolates. So the answer to (a) is negative for monochromatic waves in all high dimensions. (Announced as Theorem 1.11 in Duminil-Copin–Rivera–Rodriguez–Vanneuville; the general case m ≥ 3 is Sarnak's conjecture, Conjecture 1.10 there.) Unrefereed, established author, cited by Severo (IMRN 2024) as proved.
3. **V. Dewan, S. Muirhead, *Upper bounds on the one-arm exponent for dependent percolation models*, Probab. Theory Related Fields 185 (2023) 41–88, DOI 10.1007/s00440-022-01176-3, arXiv:2102.12123v2.** Theorem 1.2: for planar f = q⋆W with q of bounded support, positive correlation and the symmetries of the paper, P(Λ₁ ↔ ∂Λ_R) ≥ cR^{−1/3} at the critical level 0; for rapidly decaying q (Bargmann–Fock) the exponent is again at most 1/3. This makes part (b) two-sided for these planar fields: with the Beffara–Gayet upper bound the tail of diam(G₀) is polynomial, with exponent at most 1/3.
4. K. S. Alexander, Ann. Probab. 24 (1996) 1653–1674, DOI 10.1214/aop/1041903201 (on the sheet for positive covariance only). Theorem 3.10: for a stationary C² planar Gaussian field with covariance → 0 and an absolutely continuous spectral part with a radial minorant that decays slower than exponentially (condition (3.5)), either all level lines are bounded or the field is "treelike". Conjecture 3.11: "No stationary Gaussian random field on ℝ² is treelike." So N093 (a) in the plane has been a published conjecture, for general covariance, since 1996.
5. F. R. Klausen, N. Kravitz, *Half-plane non-coexistence without FKG*, arXiv:2602.12261v2 (Aug 2026), and Á. Timár, arXiv:2603.13642v2 (Dec 2026): no coexistence in the half-plane for lattice models without positive association. R. Baldasso, arXiv:2607.13308 (July 2026): no infinite cluster at criticality in the plane, but positive association is assumed. None applies to the plane wave.
6. F. Severo, Ann. H. Lebesgue 2022, arXiv:2105.05219 (§1.3): local uniqueness, hence any tail of finite clusters in the supercritical regime m ≥ 3, is stated as open for Gaussian fields.

**A dichotomy from two published theorems** (complete derivation). Let F satisfy the hypotheses of [Ale96, Theorem 3.10] and of [Muirhead–Rivera–Vanneuville 2023, Theorem 1.3] (C³, non-degenerate, D₄-symmetric, κ → 0). Then either all components of Z(F) are bounded a.s., or a.s. {F > 0} and {F < 0} have exactly one unbounded component each and Z(F) has exactly one unbounded component. *Proof.* If F is treelike, there is a non-empty interval I of levels at which there is exactly one unbounded component of {F > a} and one of {F < a}. The second theorem excludes an unbounded component of {F ≥ a} for a > 0; by F ↦ −F, I = {0}. Now use [Ale96, Lemma 2.5(iv)]. ∎ This class contains fields with sign-changing covariance; the random plane wave is not in it (singular spectral measure).

**Verdict.** PARTIAL – NEW RESULT. Status stays PARTIALLY SOLVED. *Remains open:* (a) for planar fields with κ → 0 and sign changes, above all the random plane wave; (a) for monochromatic waves in moderate dimensions m ≥ 3; (b) for m ≥ 3.

---

## N097. Landis' conjecture, sharp exponential form, real potentials in the plane

**Translations.** Order of vanishing; quantitative unique continuation at infinity; observability constants with potentials (control theory); Meshkov-type constructions; pole removal for meromorphic functions.

**Searches.** arXiv: abs:"Landis" since Sept 2026 (8), abs:"vanishing order" since Sept 2026 (25), abs:"quantitative unique continuation" since Sept 2026 (6), abs:"real-valued potential" since June 2026 (20); all new postings of 12–19 December in 19 categories (3773 papers), screened for Landis / unique continuation / Carleman / vanishing order (15 hits, none on this question). MathOverflow and Math.SE "Landis conjecture" (0, 0). Web: sharpness of the planar result (5).

**Papers opened.**
- I. Kukavica, Q. Xu, *The sharp logarithmic loss in vanishing order for real planar Schrödinger equations*, arXiv:2611.33801v1 (25 Nov 2026; still v1). Read completely: Sections 2–4 and 6 line by line, Section 5 (surfaces, not needed here) quickly.
- A. Fernández-Bertolin, L. Roncal, D. Stan, *Landis' conjecture: a survey*, RIMS Kôkyûroku Bessatsu B99 (2026) 35–78, arXiv:2412.00788v2, Remark 5.1: "In a private communication after completing this manuscript, F. Nazarov sent us an example [LN24] of a real non-zero function satisfying |Δu| ≤ |u| and |u(x)| ≤ C exp[−c|x| log^{1/2}|x|], therefore showing the optimality of Theorem D and hence disproving the (strong) Landis' conjecture in the plane."

**Check of the proof of Theorem 4** (real u, V ∈ C^∞(ℝ²), Δu = Vu, |V| ≤ 1, 0 ≠ |u(x)| ≤ e^{−c|x|√log|x|}).
1. *Product.* P(z) = ∏_{i≥J}(1−(z/r_i)^i)^{−1}, r_i = i²/√log i. It converges, has no zeros, P(0) = 1, and simple poles at the i-th roots of unity times r_i. For |z| ≈ r_j the factors with i < j give |P| ≲ e^{−cj²}, since (r_j/r_i)^{i/2} ≥ 2^{j/8} for j/4 ≤ i ≤ j/2; and j² ≍ r_j√log r_j. Correct.
2. *Near a pole.* In w = z/r_j, with k = j², P = c(w−α)^{−1}e^{b(w−α)+h(w)}, |b| ≤ Ak, |h| ≤ A on a disc of radius ≍ k^{−1/2}; the poles are separated at this scale. The sums over i ≠ j converge geometrically. Correct.
3. *Removing the pole (Lemma 5).* (α) At distance s = √log k/k replace b by b_* with |b_*| ≤ 1/(2s). With ξ = s^{−1}(w−α)e^{−b_*(w−α)−h}, Re P becomes a multiple of |ξ|^{−2}Re(cξ̄); replace |ξ|^{−2} by q(|ξ|), constant near 0. Since Δ(q(|ξ|)ξ̄) = |ξ′|²(q″+3q′/|ξ|)ξ̄, this is Δu = Vu with |V| ≲ s^{−2} = k²/log k, and V is real. (β) Between radii 4s and ≍ k^{−1/2} let the frequency β(r) go from b_* back to b with a cutoff in log r, whose length is ≍ log k. Then ∂̄F/F = O(k/log k), |∇Re F| ≥ |β||F|/4, |Δ Re F| ≲ |F||β|k/log k. The factor e^g, g = −(Re F)(ΔRe F)/(2|∇Re F|²), turns this into Δu = Vu, V = Δg+|∇g|²−∇Re F·∇(ΔRe F/|∇Re F|²), also at the zeros of Re F, with |V| ≲ k|β|/log k ≤ Ck²/log k. All identities and orders verified.
4. *Rescaling.* |V| ≲ r_j^{−2}k²/log k = r_j^{−2}j⁴/(2 log j) = 1/2 up to the constant: bounded. Inside the pole discs |u| ≲ j e^{−cj²+Aj}. Correct. Translation of the maximum and scaling give |V| ≤ 1.

I also tested step 3(β) numerically (60 digits, h = 0, random angles): max|V| log k/k² = 75, 23, 16 for k = 10¹², 10¹⁶, 10²⁴, and |∇Re F|/(|F||β|) ≥ 0.65, so the bound is uniform once the annulus has length > 5 in log r.

*Match check.* Same equation up to the sign of V, V real and bounded by 1, whole plane. The conclusion contradicts the statement of the sheet for every C > 0. With LMNN's Theorem 1.1 the rate e^{−c|x|√log|x|} is optimal.

**Verdict.** Proposal: **SOLVED (preprint)**, negative answer. Reasons: (1) the counterexample was known to two authors of the source (Logunov–Nazarov, private communication 2024, recorded in the refereed survey); (2) the preprint has a short, readable, complete proof by an author established on exactly this question (Kukavica, Duke Math. J. 1998); (3) the check above. The authors acknowledge AI tools "to assist with the proofs and writing". If the coordinator keeps the December 5 policy without exception, the verdict is CLAIMED with an independent check recorded. *Remains open:* nothing of the question as stated; only the value of constants.

---

## N098. Landis' conjecture for real potentials, n ≥ 3

**Translations and searches.** As for N097; also abs:"Meshkov" (444, mostly irrelevant), web search for an independent construction in ℝ³ (5).

**Papers opened.** R. L. Frank, P. Ivanisvili, *Counterexamples to the Landis conjecture in dimensions three and higher*, arXiv:2608.00802v1 (1 Aug 2026; still v1), read completely. N. D. Filonov, S. T. Krymskii, *On the Landis conjecture in a cylinder*, Russ. J. Math. Phys. 31 (2024) 645–665, DOI 10.1134/S1061920824040058 (refereed; Theorem 0.4: real solutions on ℝ×𝕋^d, d ≥ 3, with decay e^{−Nw^{4/3}}). S. Feng, Z. Gan, R. Jiang, F. Lin, arXiv:2610.01615, use the localized oscillations of Frank–Ivanisvili.

**Check of the proof of Theorem 1** (every lemma of Sections 2–10; the sheet says that no verification of the construction was found).
1. *Profile.* A = (L⁶+|x|²)^{1/6}, E = exp(−¾(A⁴−L⁴)). |∇log E|² = A²−L⁶A^{−4} and Δlog E = O(A^{−2}); A changes by O(1/A) on balls of radius A, E by a bounded factor on balls of radius 1/A. Correct.
2. *Approximate solution.* q = Σχ_j cos(A_j t_j·(x−x_j)) on balls of radius 20κA_j, with unit vectors t_j ⟂ x_j. Δq+A²q = O(1), since |A²−A_j²| = O(1) and |∇χ_j|A_j = O(1); (x/A²)·∇q = O(1), since A_j|t_j·(x−x_j)|/A² = O(1). So |Δ(Eq)| ≤ C_nE(1+L⁶A^{−4}|q|), with C_n independent of L. Correct.
3. *Sparse small values.* The t_j of overlapping balls are chosen one after the other, δ_n-separated up to sign (caps in S^{n−2}; this needs n ≥ 3). After rescaling, q is C/L²-close to a sum of at most 42ⁿ cosines with separated frequencies and convex coefficients. This family is compact and contains no function that vanishes on an open set, so |{|q| < τ}∩B(x,ρ/A)| ≤ θ|B(x,ρ/A)| with τ = τ(n,ρ,θ) independent of L. Correct.
4. *Harmonic replacement.* On Ω = {|q| < τ} solve −Δw = Δ(Eq), w ∈ W₀^{1,2}(Ω). Poincaré's inequality on balls of radius ρ/A gives existence; the local maximum principle with contraction factor C_nθ ≤ ½ gives |w| ≤ (τ/20)E·L²/A². The constants are chosen in the order θ, ρ, τ, L: no circularity. Correct.
5. *Mollification* with a radial kernel of radius σ/A(x). Where |q| < τ/2 the function stays harmonic (mean value property); where |q| ≥ τ/2 it is at least cτE in absolute value; |ΔF| ≤ CE everywhere, because |∇ε||D²f|, |Δε||∇f| and A²·A^{−2}E are O(E). So V = ΔF/F, continued by 0, is real, smooth and bounded. Correct.

I found no gap. *Match check.* After scaling, |V| ≤ 1 and |u| ≤ C exp(−c|x|^{4/3}), u real, u ≢ 0. So the strong form fails for every C, and the weak form fails for every ε < 1/3; for ε > 1/3 it holds by Meshkov's theorem. There is no short derivation of the case ℝⁿ from the cylinder theorem alone: decay in all directions needs the radial version.

**Verdict.** Proposal: **SOLVED (preprint)**, negative answer, by the same standard as N097. The manuscript is by established authors, is not disputed, and is used or quoted as established by at least eight later papers of other authors: the six of the first sweep and of the sheet, and Y. Pan, Y. Zhang, arXiv:2608.22698 ("thereby providing a counterexample to the Landis conjecture in these dimensions"), S. Campagne, arXiv:2611.21874 ("the conjecture proved to be false in dimension ≥ 3"). None of them says that it checked the proof. Its acknowledgment reads: "The authors acknowledge the use of AI tools. All mathematical arguments and proofs in the final manuscript were checked and written by the authors." So it is not of the type "written mainly by AI tools". *Conflict of interest:* the curator of this collection is an author, and my reading is not an outside check. The change should therefore be decided by the coordinator with this fact recorded on the sheet; if the December 5 policy is kept without exception, the verdict is CLAIMED with a complete check recorded. *Remains open:* nothing of the question as stated (at ε = 1/3 only the value of a constant).

---

## N086. Yau's conjecture, upper bound

**Translations.** Average doubling index or growth exponent; frequency function; nodal sets of Steklov (Dirichlet-to-Neumann) eigenfunctions; propagation of smallness and spectral inequalities (control theory); complexity of zero sets of solutions of elliptic equations with smooth coefficients.

**Searches.** arXiv: abs:"nodal sets" since Sept 2026 (23), abs:"nodal set" (23), abs:"doubling index" since June 2026 (10), abs:"Yau" AND abs:"nodal" (55); papers of Logunov, Malinnikova, Cheng Zhang, Linfeng Li since 2024. New postings since 12 December: 63 hits for nodal/eigenfunction, none on smooth closed manifolds. DataCite list of the organizational author (734 records) and the AI-mathematics preprint server (19 queries): nothing new. Web: two searches on reactions and on papers citing the claims (5 results each); a public tracker checked on 21 Dec 2026 says "All three papers are unrefereed and unchanged since release … We found no specialist comment and no reported error."

**Papers opened.** G. Xie, C. Zhang, *Sharp bounds for nodal sets of Steklov eigenfunctions on smooth surfaces*, arXiv:2610.28391v2 (1 Nov 2026).
- Theorem 1.1: H¹(Z_u) ≤ C_{M,g}σ for Steklov eigenfunctions on smooth compact surfaces with boundary. Human-written, self-contained (conformal coordinates, harmonic functions, subdivision at the boundary). It does not imply the Laplace case, because there is no interior frequency.
- They cite two of the AI-generated preprints and write (p. 2): "For d ≥ 4, by taking products with an interval and flat tori, the smooth Laplace counterexamples in [34] rule out both conjectured linear upper bounds in (1.3) and (1.4) for general smooth metrics." This is the first use by specialists that I found. They do not say that they checked the proofs.
- Also seen: L. Li, arXiv:2611.37097v2 (Gevrey and Denjoy–Carleman metrics); Liu–Tian–Yang, arXiv:2612.16957 and 2612.22342 (Robin, Euclidean); Gu–Yau, arXiv:2612.03571 (critical points on smooth surfaces). None proves or disputes the claims.

**Verdict.** CLAIMED (unchanged). Suggested addition to the sheet: the Xie–Zhang sentence.

---

## N088. Variance ~ bn² and Gaussian fluctuations of N(f_n)

**Translations.** Wiener chaos and "Berry cancellation"; sample trispectrum; cluster-number fluctuations in critical percolation with long-range oscillating correlations; hyperuniformity; Betti-number statistics in topological data analysis and cosmology.

**Searches.** Web: variance of nodal counts (5), "n² log n" and fourth chaos (5), cluster numbers with long-range correlations (5), numerical variance of nodal counts (5+5), random waves versus percolation (5), polyspectra of random waves (5), positivity of the limiting variance for local functionals (5), averaged Cameron–Martin bounds for rotation-invariant functionals (5; nothing like lead L2a). arXiv: abs:"nodal" AND abs:"variance" since 2025 in math.PR (4), abs:"random spherical harmonics" since 2025 (2), abs:"persistent homology" AND "Gaussian random field" (5), abs:"Betti numbers" AND "Gaussian" since 2025 (11), abs:"excursion sets" since July 2025 (44).

**Papers opened.**
- D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys. 3 (2022) 105–144, DOI 10.2140/pmp.2022.3.105, §2.2.1: Conjecture 2.22 (generic levels R³, lower order at anomalous levels), (2.9) (nodal *length* of the plane wave: R² log R at level 0), Question 2.23(3): "What is the order of Var(N_ES(D_R,ℓ)) for ℓ ∈ L? … Is it always of order at least R²?"
- D. Beliaev, *Smooth Gaussian fields and percolation*, Probab. Surv. 20 (2023) 897–937, DOI 10.1214/23-PS24 (arXiv:2207.13448, Conjecture 6.5): "Show that the variance of the number of nodal domains in a box of size R grows as R² (possibly up to a polylogarithmic factor)."
- V. Cammarota, I. Wigman, *Fluctuations of the total number of critical points of random spherical harmonics*, Stochastic Process. Appl. 127 (2017) 3825–3869, DOI 10.1016/j.spa.2017.02.013, arXiv:1510.00339. Theorem 1.1: Var = (1/(27π²)) n² log n+O(n²) for the number of critical points; §1.3 discusses the Bogomolny–Schmit model, whose sites are the saddles, and calls this variance "crucial in determining the rigidity or flexibility of the (random) percolation sites". Not on the sheet.
- I. Wigman, CMP 298 (2010) 787–831: nodal length, Var ~ (1/32) log n. D. Marinucci, M. Rossi, I. Wigman, AIHP 56 (2020), DOI 10.1214/19-AIHP964: full correlation with the sample trispectrum ∫H₄(f_n).
- M. McAuley, S. Muirhead, arXiv:2501.14707v2, Theorem 1.4: for the Gaussian free field a *non-local* component count shows the same mechanism (d = 4: R⁴ log R when μ′(ℓ) = 0 ≠ μ″(ℓ)).
- L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842v3 (14 Dec 2026): limit fields for local observables of the plane wave at non-zero levels; no component counts.
- K. T. Konrad, *Asymptotic statistics of nodal domains of quantum chaotic billiards in the semiclassical limit*, senior thesis, Dartmouth College 2012, §3.3. Published numerics against the exact Bogomolny–Schmit variance: (variance of the count)/(Weyl count) = 0.0883 for random plane waves (wave numbers 100, 200, …, 1100 in the unit square, 100 samples each) and 0.107 for a Sinai billiard, against 0.0502 from the percolation model. No dependence on the wave number is discussed.
- L. Gass, *Spectral criteria for the asymptotics of local functionals of Gaussian fields and their application to nodal volumes and critical points*, arXiv:2501.07356v3, Theorem 1.4: a criterion for the positivity of the limiting variance of a chaos component of a local functional of a stationary field, without integrability of the covariance; Theorem 1.10: exact order R² log R (plane) and CLT for nodal length and critical points of random waves. Not on the sheets of N088, N096, N225. It does not apply to component counts, which are not local; see lead L2b.
- F. Grotto, L. Maini, A. P. Todino, Electron. Commun. Probab. 29 (2024), no. 9, DOI 10.1214/24-ECP578, arXiv:2303.09506, Theorem 1.3: the exact order of Var∫H_q(f_n) for every q: n^{−2}log n for q = 4, n^{−2} for q = 3 and q ≥ 5 (0 if q and n are odd). F. Grotto, arXiv:2606.06489 (June 2026): central limit theorems for local functionals of the plane wave in the missing case q = 3. No component counts.
- G. Foltin, *Counting nodal domains*, arXiv:nlin/0302049 (2003), (7): the signs at the saddle points, which are the bonds of the percolation model, have long-range correlations ~ cos(2πr)/√r with a very small prefactor; a crossover away from percolation behaviour "will take place at very large systems". G. Foltin, S. Gnutzmann, U. Smilansky, J. Phys. A 37 (2004) 11363–11371, DOI 10.1088/0305-4470/37/47/005: a statistic of nodal lines that separates random waves from short-range fields.

**Verdict.** NO CHANGE (no proof of (a) or (b)). Correction proposed for the sheet: the remark "the Bogomolny–Schmit prediction is a variance of volume order (R²) there" should be followed by Beliaev's "possibly up to a polylogarithmic factor" and by the critical-point theorem. By lead L2 the exact form (a) is probably false by a factor log n, while (b) is probably true.

---

## N096. Order of growth of Var N(f_n)

Translations, searches and papers as for N088; also P. Kurlberg, I. Wigman, *Variation of the Nazarov–Sodin constant for random plane waves and arithmetic random waves*, Adv. Math. 330 (2018) 516–552, DOI 10.1016/j.aim.2018.03.026, arXiv:1707.00766: Proposition 1.1, (1.4): E N(f_ρ;R) = c_NS(ρ)·4R²+O(R) with an *absolute* constant, for all spectral measures ρ in the unit disc; Theorem 1.3: c_NS is weak-* continuous; Conjecture 2.1: c_NS is maximal exactly at the uniform measure on the circle.

**Verdict.** NO CHANGE. The conjecture n^{2+o(1)} is compatible with L2. New for goal (b): lead L2a, a complete proof that Var N(f_n) ≥ n^{2−4ε} follows as soon as one added zonal harmonic of energy ≤ ε log n changes the mean of N by n^{−ε}; and lead L3, the lower bound R² for the plane wave under one non-degeneracy condition. Both hypotheses are numerically evident and unproved.

---

## N225. Large components and component-count variance (Q2, Q5)

**Translations.** Q5: "Sagdeev hypothesis" (bounded Lagrangian trajectories of typical two-dimensional incompressible flows), treelike random fields. Q2: as for N088.

**Searches.** As for N093 and N088.

**Papers opened.** See N093 (items 1–5) and N088. Alexander's introduction explains the plasma-physics name; his Conjecture 3.11 is Q5 for general stationary Gaussian fields. Muirhead's additive fields are the only sign-changing planar fields for which the analogue of Q5 is proved.

**Verdict.** NO CHANGE for the random plane wave (Q5, and the order of the variance in Q2). To add to the sheet: Muirhead 2022; Alexander's Theorem 3.10 and Conjecture 3.11; the dichotomy in the N093 block; Klausen–Kravitz and Timár as recent work without positive association.

---

## N089. Maximal number of nodal components of spherical harmonics

**Translations.** Arnold's problem on the zeros of spherical functions; ovals of real plane curves given by harmonic forms (Hilbert's 16th problem); eigenvectors of symmetric tensors; spectral minimal partitions of the sphere.

**Searches.** Web: ovals of harmonic curves (5), Karpushkin and Arnold's problem in English (5) and Russian (5), comments in Arnold's Problems (5), M-curves and harmonic polynomials 2025–26 (5; nothing on the round sphere). MathOverflow "ovals harmonic polynomial" (0), "harmonic polynomial number of connected components zero set" (0).

**Papers opened.**
- J. Leydold, Topology 35 (1996) 301–321: "This is Arnold's problem 1 in [2]."
- V. N. Karpushkin: Funct. Anal. Appl. 19 (1985) 295–299, 23 (1989) 218–220, 26 (1992) 300–302, 28 (1994) 116–118 (DOI 10.1007/BF01076499); Russian Math. Surveys 57 (2002) 1228–1229 (DOI 10.1070/RM2002v057n06ABEH000584; read in Russian): D(g) ≤ n²−2n+4 for even n and ≤ (n−1)²+4 for odd n, sharp for a wider class of curves; and Russian Math. Surveys 65 (2010) 783–784. Asymptotically n², so weaker than Pleijel's 0.6917n² for large n and better for small n. The component form N(g) ≤ n²−2n+2 (n even), (n−1)²+3 (n odd) is quoted by Eremenko–Jakobson–Nadirashvili (Ann. Inst. Fourier 57 (2007), arXiv:math/0611627, Remark 1.2), who are on the sheet.
- P. Bérard, B. Helffer, Monatsh. Math. 180 (2016) 435–468, DOI 10.1007/s00605-015-0788-6, §5: Conjecture 2, limsup D/n² ≤ 1/2, stated as open; Karpushkin's bound quoted.
- K. Kozhasov, thesis, SISSA 2017, and SIAM J. Appl. Algebra Geom. 2 (2018) 339–347 (DOI 10.1137/17M1145902): spherical harmonics with the maximal number 2(n²−n+1) of critical points exist; the nodal-domain question is "still open to our knowledge" for n > 6. The critical-point bound gives only D ≤ n²−n+2.

**Verdict.** NO CHANGE. To add to the sheet: Arnold's problem, Karpushkin's bounds, Bérard–Helffer 2016.

---

## N087. Improve ε^15 in the exponential concentration

**Translations.** Concentration of measure (Lévy, Gaussian isoperimetry), stability of topological counts, superconcentration, large deviations of Betti numbers.

**Searches.** Web: large deviations or exponential concentration for Betti numbers (5), variance and concentration of nodal counts (5). arXiv: abs:"nodal components" (17), Priya's papers (18 hits for the name, 4 relevant).

**Papers opened.** L. Priya (arXiv:2012.10302, exponents 15.625 and 16); M. McAuley (arXiv:2601.04002v2). Nothing with an exponent below 15.

**Verdict.** NO CHANGE.

---

## N091. Mean number of large nodal components

**Translations.** Cluster-size distribution n(s) ~ s^{−τ} at criticality; contour loops on random surfaces; macroscopic and mesoscopic ovals of random curves.

**Searches.** Web: macroscopic components of random waves (5; Sodin's Ascona slides pose the same question), number of long nodal lines at mesoscopic scales (5; Sodin's slides of 2020, Les Diablerets, Questions 2 and 2a: "We know nothing about domains of a large diameter that contain a given point"). arXiv: Kostlan since 2025 (5).

**Papers opened.** D. Vernotte, arXiv:2410.01453 (positively correlated fields: long nodal lines have length ≥ λ^{s₁}, s₁ > 1, which improves the length argument, but only with Russo–Seymour–Welsh estimates); Kişisel–Bayraktar, arXiv:2604.18350 (on the sheet). E. Bogomolny, C. Schmit, J. Phys. A 40 (2007) 14033 (arXiv:0708.4335): the heuristic τ = 187/91.

**Verdict.** NO CHANGE; lead L5 is a small observation.

---

## N094. Variance for tame ensembles on manifolds

**Translations.** Betti numbers of random real algebraic hypersurfaces; persistent Betti numbers; stabilization in stochastic geometry.

**Searches.** Web: variance and CLT for component counts of Kostlan hypersurfaces (5), the same for band-limited ensembles and trigonometric polynomials (5; nothing beyond the sheet). arXiv: all:Kostlan since 2025 (5), abs:"connected components" AND abs:"Gaussian field" since 2024 (1).

**Papers opened.** M. Ancona, L. Gass, T. Letendre, M. Stecconi, arXiv:2501.10226v2: cumulants and CLT for zeros and critical points, Kostlan included (Theorem 1.16); no component counts. M. Stecconi, A. P. Todino, arXiv:2607.09946v3: nodal volume of Riemannian waves, order 1/N for non-monochromatic windows on every compact manifold; no component counts.

**Verdict.** NO CHANGE.

---

## N095. Exponential concentration of the number of nodal components

**Translations.** Persistence and hole probabilities; overcrowding; large deviations.

**Searches.** As for N087; web: exponential concentration of the number of components for Kostlan's ensemble (5; nothing beyond the sheet); papers of Hegde (4); new postings (64 hits for Gaussian fields and percolation since 12 December, all titles read).

**Papers opened.** A. Hegde, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353 (8 Dec 2026), and N. Feldheim, O. Feldheim, S. Muirhead, arXiv:2605.20587 (May 2026). Both are already on the sheet. One statement could be added: by Hegde's Example 1.6 the monochromatic wave on ℝ^m satisfies P{N(R;F) = 0} ≥ exp(−CR^{m−1} log R) for every m ≥ 2, the higher-dimensional companion of item (23)(d).

**Verdict.** NO CHANGE.

---

# Promising leads

**L1 (N092): reading (ii) fails for small potentials.** *Statement.* There are a non-empty C^∞-open set 𝒱 of real potentials on S², with t𝒱 ⊂ 𝒱 for t > 0, and c₀ > 0 such that for V ∈ 𝒱 and n ≥ n₀(V) at least c₀(2n+1) of the eigenvalues of −Δ+V in the n-th cluster have the property: every real eigenfunction φ satisfies N(φ) ≤ (a/2)n². Hence N(φ_j) = (a+o(1))λ_j fails along every density-one subsequence.
*Derivation.*
1. Normal form (Weinstein; Guillemin; CdV–VN, Theorem 3.2): up to a pseudodifferential conjugation I+O(order −1) and small errors, eigenfunctions in the cluster are eigenfunctions of B_n, a self-adjoint operator on H_n with symbol h = V^av on the sphere of oriented geodesics (poles ω ∈ S²), h(−ω) = h(ω).
2. Take V near V₀+εW, V₀(x) = x^T D x with distinct eigenvalues d₁<d₂<d₃, W an even quartic form, ε small. Then h is close to const − ½ω^T Dω. For μ in a compact interval J near, but not at, the saddle value of h, {h = μ} = γ ∪ (−γ) with one closed curve γ. Bohr–Sommerfeld rules (Colin de Verdière, Math. Z. 171 (1980) 51–73; CdV–VN) give simple eigenvalues of spacing ≍ 1/n up to the pairing γ ↔ −γ by complex conjugation. So every real eigenfunction with μ ∈ J is, up to O(n^{−∞}), Re(cψ_γ) with a Lagrangian state ψ_γ. The proportion of such eigenvalues tends to |{h ∈ J}|/4π > 0.
3. Local form. A point x is allowed if the great circle x^⊥ meets γ; for a.e. allowed x it meets γ in exactly two points ω₁, ω₂. Near x, in the scale 1/n, φ = A₁cos(ξ₁·y+θ₁)+A₂cos(ξ₂·y+θ₂)+O(1/n) in C¹, with ξ₁, ξ₂ linearly independent unit vectors and A_i² = const/|∂_τh(ω_i)|, ∂_τ the derivative along x^⊥ (the Jacobian of the projection of the torus to S²).
4. For ε = 0 the two amplitudes are equal (Lamé harmonics, products). For W with a generic quartic part they differ for a.e. x: on x^⊥ write h = A+B cos 2(s−s₀)+εw(s), and let β(x) be the coefficient of sin 4(s−s₀) in w; the difference of |h′| at the two solutions at distance s_* from s₀ is 8εβ sin²(2s_*)+O(ε²).
5. If A₁ > A₂, then on the zero set |sin(ξ₁·y+θ₁)| is bounded below, so the derivative along the direction orthogonal to ξ₂ does not vanish there. So near x the nodal set consists of graphs transversal to a smooth non-vanishing direction field, and no closed nodal curve bounds a disc inside a compact set K of such points (Poincaré–Hopf). Hence at most C(K)n nodal domains meet K.
6. The other nodal domains lie in S² \ K; by Faber–Krahn for small area (Bérard–Meyer) their number is at most (4/j₀,₁²+o(1))·(|S² \ K|/4π)·n². As K exhausts the allowed region, limsup D(φ)/n² ≤ (4/j₀,₁²)·|forbidden region|/4π. By interlacing, for ε = 0 every x is allowed when μ is the saddle value, so the forbidden area is as small as we like for J close to it. Choose J and ε with the bound < a/2. All conditions are open in V, and t > 0 only rescales h. ∎
*To be written out:* uniformity in μ ∈ J, the case of degenerate nodal sets, and the count of domains meeting K. *Stronger statement suggested by the numerics:* N(φ) = O(n) for all φ in the cluster, which would need control of the exponentially small region (analytic V).

**L1b (N092): the same for metrics (sketch).** *Statement.* Every C^∞-neighbourhood of the round metric contains a non-empty open set U of metrics and a residual subset R ⊂ U such that for g ∈ R there are c > 0 and Λ_i → ∞ with #{j ≤ Λ_i : N(φ_j) ≤ (a/2)λ_j} ≥ cΛ_i. So N(φ_j) = (a+o(1))λ_j fails along every density-one subsequence for generic g ∈ U.
*Steps.* (1) Let g₁ be a triaxial ellipsoid close to the round sphere: its geodesic flow is integrable and separable, and isoenergetically nondegenerate off finitely many tori of each family. For g near g₁ the KAM tori fill at least 1−δ of the phase space, δ → 0 as g → g₁ (Pöschel, CPAM 35 (1982) 653–696), and carry quasimodes ψ_k with quasi-eigenvalues E_k and errors O(λ^{−∞}), in number at least (1−δ)·(Weyl) (Colin de Verdière, Invent. Math. 43 (1977) 15–52; Popov, Ann. Henri Poincaré 1 (2000) 249–279).
(2) *Isolation by counting.* Suppose that in a window with W eigenvalues all but ηW of the E_k are separated by 2λ^{−M} (apart from the pairs ψ_k, ψ̄_k). Each interval |E−E_k| ≤ λ^{−M} contains a true eigenvalue, so all but (δ+η)W of these intervals contain only the one that belongs to ψ_k (or to the pair). For these k the true real eigenfunction is Re(cψ_k)+O(λ^{−∞}). No information on the other eigenvalues is needed.
(3) *Separation for almost every t* in a family g+tq: ∂_tE_k/λ is the mean of the symbol of q over the torus k. Two quasi-eigenvalues whose means differ by at least η′ are 2λ^{−M}-close only for a set of t of measure O(λ^{−M−1}/η′); there are O(λ²) pairs, so Borel–Cantelli applies for M ≥ 2. The pairs with |E_k−E_l| ≤ 1 and nearly equal means are at most C√η′·W by lattice-point counting. Let η′ → 0.
(4) For tori near the separatrix of g₁ the forbidden region is as small as we like, and for generic q the two amplitudes differ almost everywhere; steps 3, 5 and 6 of L1 then give N(φ_j) ≤ (a/2)λ_j for a positive proportion of j.
(5) Simple eigenvalues and regular nodal sets are generic (Uhlenbeck, Amer. J. Math. 98 (1976) 1059–1078), and then N(φ_j) is locally constant in g. So the property in the statement holds on a G_δ set, which is dense in U by (3)–(4). ∎ (sketch)
*To be checked:* uniformity of the KAM and quasimode constructions near g₁ on compact families of tori, the smooth dependence of E_k on t (Whitney sense), and the counting of near-coincidences in (3).

**L2 (N088, N096, N225 Q2): Var N(f_n) ~ 16κ²·n² log n.** Let c_NS(ρ) be the Nazarov–Sodin constant (per unit area, wave number 1), ρ₀ the uniform measure on the circle, and κ = (d²/dτ²)|_{τ=0} c_NS((1−τ)ρ₀+τ·½(δ_e+δ_{−e})). *Prediction:* Var N(f_n) = 16κ²n² log n+O(n²); N(f_n) is asymptotically fully correlated with the sample trispectrum ∫H₄(f_n), hence with the nodal length, and Gaussian fluctuations follow. For the plane wave in a domain of area S: 2κ²·S·log R/π.
*Heuristic.* The second chaos of N vanishes (rotation and scale invariance). Two far points x, y at distance r share one plane-wave mode of relative energy (2/πr)^{1/2} in the direction x−y; the response of the density of N to a coherent plane wave of energy τ in the random wave is quadratic, ½·(κ/2)τ², and gives the covariance κ²/(π²r²).
*Test of the formula against theorems.* For nodal length, 16c″(0)² = 0.031250 = 1/32 (Wigman). For critical points, 16c″(0)² = 0.0038 against 1/(27π²) = 0.00375 (Cammarota–Wigman). So the recipe reproduces both known constants.
*Numerics for N.* The Fourier mode cos 2θ alone contributes (measured from E N for anisotropic coefficient variances, n = 20, 40, 80) 0.0061 to the coefficient. Monte Carlo for random spherical harmonics (20 grid points per wavelength):

| n | samples | Var N/n² | corr(N, ∫f⁴/(∫f²)²) | variance explained, /n² |
|---|---|---|---|---|
| 10 | 140000 | 0.1138 ± 0.0004 | −0.44 | 0.0220 |
| 20 | 90000 | 0.1202 ± 0.0006 | −0.48 | 0.0269 |
| 40 | 50000 | 0.1240 ± 0.0008 | −0.51 | 0.0321 |
| 80 | 24000 | 0.1285 ± 0.0012 | −0.54 | 0.0361 |
| 160 | 12000 | 0.1355 ± 0.0017 | – | – |

(The last two columns use separate runs of 20000, 16000, 12000 and 6000 samples.) For n ≥ 20 the fit a+b log n gives b = 0.0066 ± 0.0007 (χ² = 1.9 for 2 degrees of freedom), in agreement with the prediction; the fit a+b/n, i.e. no logarithm, is disfavoured (χ² = 14.5 for 2 degrees of freedom). The explained variance grows by about 0.005 at each doubling, as predicted. The Bogomolny–Schmit value for the sphere is 2 × 0.0502 = 0.100 (the antipodal symmetry doubles the variance). Independent published numerics for the plane wave in a square also lie above it: 0.0883 against 0.0502 (Konrad 2012, see N088); there the predicted extra term is 8κ² log(kL) ≈ 0.003·log(kL), i.e. 0.014–0.021 in his range, and boundary effects come on top.
*Task:* prove any part of it; L2a is a rigorous first step.

**L2a (N096 goal (b), N088): a lower bound for the variance from a single first moment (complete proof).** For w ∈ H_n write w = Σw_kY_k/√(2n+1), ⟨w,w′⟩ = Σw_kw′_k (so f_n has coefficients ξ_k i.i.d. N(0,1)), and D_n(w) = E N(f_n+w)−E N(f_n). *Statement.* For every n and every w ∈ H_n, w ≠ 0,

  Var N(f_n) ≥ D_n(w)² / ∫_{SO(3)} (cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩²) dg.  (∗)

*Proof.* Put Z = ∫_{SO(3)} exp(⟨ξ,gw⟩−½|w|²)dg. By the Cameron–Martin formula and rotation invariance, Cov(N,Z) = D_n(w). Since N(cf) = N(f) for all c ≠ 0, the components of N in the Wiener chaoses of odd order vanish. The component of order two is a rotation-invariant quadratic form, so it is β(|ξ|²−2n−1) because H_n is irreducible, and β = 0 because |ξ| and ξ/|ξ| are independent. So Cov(N,Z) = Cov(N,Z′), where Z′ is the part of Z in the chaoses of order 4, 6, 8, …; Var Z′ is the denominator. Cauchy–Schwarz. ∎ (The vanishing of the second chaos is known: Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076, Corollary 2.18, already cited in this project's paper on the upper bound. The averaged inequality (∗) and its use for lower bounds are not in the project's targets, and I did not find them in the literature.)
*Consequence.* Take w(x) = sP_n(⟨x,e⟩). Then ⟨w,gw⟩ = s²P_n(⟨e,ge⟩), and the denominator is (s⁸/16π²)·n^{−2}log n·(1+o(1)) for fixed s and at most n^{−2+ε+o(1)} for s² ≤ ε log n. Hence: *if for some s_n ≤ (ε log n)^{1/2} adding s_nP_n(⟨·,e⟩) changes E N(f_n) by at least n^{−ε}, then Var N(f_n) ≥ n^{2−4ε} for large n; if for one fixed s the change is at least c log n, then Var N(f_n) ≥ c′n² log n.* So the lower half of the conjecture n^{2+o(1)} is reduced to the question whether one added harmonic of bounded energy changes the *mean* number of components at all. L2 predicts the change (κ/π)s⁴ log n, and (∗) then returns exactly 16κ²n² log n.
*Tests.* (i) For the nodal length, with D_n from the Kac–Rice formula, (∗) gives 0.034, 0.065, 0.105, 0.142 at n = 50, 200, 1000, 4000; the slope in log n extrapolates to 0.030, against Wigman's exact 1/32 = 0.031. So (∗) is asymptotically sharp there. (ii) For N at n = 20 (Monte Carlo): D_n = −0.56 ± 0.06 for s = 3 and −1.53 ± 0.06 for s = 4; coefficient of s⁴ at s = 0: −0.0117 ± 0.0004. (For moderate n one should project Z on the functions of ξ/|ξ|, because N depends only on ξ/|ξ|: at n = 20 the fourth-order part then explains 0.027 of Var N/n² = 0.120 instead of 0.004. The asymptotic constant is the same.)
*Missing:* a lower bound for |D_n(w)|. For large s the disc of radius ≍ s²/n around the pole loses ≍ s⁴ components, since the nodal lines are nearly circles there; one has to exclude that the far field, where w is a weak plane wave, compensates this exactly. Idea: compare two harmonics w₁, w₂ with the same modulus of the far-field amplitude and different phases; for local counts the far fields then act alike, while the near fields can be given different numbers of components. The difficulty is the response of large components.

**L2b (N096, N225 Q2): components of bounded diameter (sketch, not checked in detail).** For fixed ρ let N_ρ(f_n) be the number of nodal components of diameter at most ρ/n. *Expected statement:* for every large fixed ρ, Var N_ρ(f_n) ≥ c_ρn² for n ≥ n₀(ρ), and the same with R² for the plane wave. *Reason.* N_ρ is local and has the invariances used for (∗), so (∗) holds for N_ρ. The density of such components is not constant under addition of a coherent plane wave A cos(⟨x,e⟩+θ): it tends to 0 as A → ∞. For local functionals the published criterion of Gass (arXiv:2501.07356, Theorem 1.4) says that the chaos component of order 2q has variance of at least volume order unless its kernel vanishes on the resonant set λ₁+…+λ_{2q} = 0, |λ_i| = 1; he states it for functions of finitely many derivatives and remarks that it extends to any local functional. *To be written out:* the extension to N_ρ, and the step from the non-constant response to a non-zero kernel (or to D(w) ≠ 0 for one fixed w, which gives n²/log n). *A concrete route:* let G(u) be the change of the density of these components when a coherent plane wave of energy u is added to the plane wave model (G(∞) < 0, G(u) = κ_ρu²/4+… at 0). For the zonal harmonic, D(sP_n) ≈ (4s⁴/π)∫_{s²/πn}^∞ G(u)u^{−3}du for large s. If κ_ρ ≠ 0 or if the integral does not vanish, w = sP_n does it. If κ_ρ = 0 and the integral vanishes, take w with the same modulus of the far-field amplitude and random phases on the angular scale 1/M: it keeps about c_NS·πM² components in a disc of radius M/n where the zonal wave has almost none, so D(w) ≠ 0. This would be the first lower bound of volume order (up to log n) for nodal components of spherical harmonics; passing from N_ρ to N again needs control of the large components.

**L3 (N096, N225 Q2): conditional lower bound of order R² for the random plane wave.** *Statement.* Let e be a smooth even function of mean zero on the circle, ρ_δ = (1+δe)ρ₀, and suppose |c_NS(ρ_δ)−c_NS(ρ₀)| ≥ κ₁δ² for small δ. Then Var N(R;F) ≥ cR² for all large R. If the inequality holds only along a sequence δ_j → 0, the bound holds along R_j ≍ δ_j^{−2}.
*Derivation.* Put δ = AR^{−1/2}. By Kurlberg–Wigman (1.4), |E_δN−E₀N| ≥ 4R²κ₁δ²−2C₀R = (4κ₁A²−2C₀)R. Realize the fields by white noise on the circle and project onto the angular modes |k| ≤ C₁R; the remainder is exponentially small on the disc. The projected laws are N(0,I) and N(0,I+δE) with ‖E‖_HS² ≤ C₂R, so χ² ≤ det(I−δ²E²)^{−1/2} ≤ e^{C₂A²}. The Hammersley–Chapman–Robbins inequality (already used for item (9) of N225) gives Var N ≥ e^{−C₂A²}(4κ₁A²−2C₀)²R²; take A large. ∎ The hypothesis is numerically evident (relative change of the mean about −6% at δ = ½ for the mode cos 2θ, stable for n = 20, 40, 80) and is implied by a quantitative form of Conjecture 2.1 of Kurlberg–Wigman. *Task:* prove non-degeneracy for one e. For f_n the same argument needs the error O(n) in the mean on the sphere; I only see O(n^{8/5}).

**L4 (N096): instability under anisotropy (unconditional).** For f_{n,s} = Σ_m(1+s·e(|m|/n))^{1/2}ξ_mY_{n,m} with e such that the limit of n^{−2}E N(f_{n,s}) is not constant in s ∈ [0,s₀], one has max_{s≤s₀} Var N(f_{n,s}) ≥ c n³. (Nazarov–Sodin 2016, Theorem 3, for the limit; Hammersley–Chapman–Robbins on steps n^{−1/2} in s.) So n² can only be a feature of the isotropic point.

**L5 (N091): averaged bound.** The nodal length of a spherical harmonic of degree n is at most Cn, and components with diameter in [2^{−k−1},2^{−k}], k ≤ log₂n, are disjoint for different k, so ∫₀¹ n^{−1−α}M_α(n)dα ≤ C/log n: the trivial bound n^{1+α} is off by log n for most α. If the plane wave has no unbounded nodal line (Q5), then M_α(n) = o(n^{1+α}) for every α ∈ (0,1).

**L6 (N093, N225 Q5): Alexander's dichotomy.** Complete derivation in the N093 block; it could be sharpened by excluding the treelike case at the single level 0 for one class of fields with sign-changing covariance and κ → 0 (for instance f = Σ_{i≤k}g_i(⟨x,v_i⟩), k ≥ 3, conjectured by Muirhead, or small perturbations of additive fields).

---

# Tools and limits

- arXiv API: all postings of 12–19 December 2026 in 19 categories (3773 papers) downloaded and screened by keyword; the listing of Monday 21 December (the latest one online at 20:12 PT) in 16 categories (850 entries, replacements included) screened as well: nothing on the problems of this batch. Author and abstract searches as listed. The API answered with 429 from about 20:01 PT.
- Crossref (metadata of the DOIs above), DataCite, MathOverflow and Math.StackExchange API (16 and 7 queries), an AI-mathematics preprint server (19 queries), about 50 web searches.
- Citing works (a second citation index, 20:45–21:00 PT) were scanned for Muirhead 2022 (0), Dewan–Muirhead (14), Alexander 1996 (31), Gass 2025 (9), Kurlberg–Wigman (24), Gomes (2), Macià–Rivière (27), Aiba–Suzuki (8), Nazarov–Sodin 2020 (14), Frank–Ivanisvili (8), Kukavica–Xu (0) and Xie–Zhang (1): nothing that answers a question of this batch. OpenAlex was not available (daily free budget of the shared address used up at 19:27 PT), zbMATH refused access after the first requests.
- Numerics: only small Monte Carlo and eigenfunction computations, to decide whether L1 and L2 are credible; the run for n = 160 was stopped after 12000 samples because the machine was overloaded. No verdict depends on them.
- Link check: HTTP 200 with matching title and authors for arXiv 2111.09059, 2102.12123, 2608.22698, 2611.21874, 1811.07718, 1811.11346, math/0005264, 1702.02066, 1908.10708, 2612.12353, 2605.20587, 2610.28391, 2602.12261, 2603.13642, 2607.13308, 2611.33801, 2608.00802, 2412.00788, 2207.13448, 1707.00766, 2010.11770, 2108.08008, 2606.07842, 2607.09946, 2507.04928, 0708.4335, 1510.00339, 2012.10302, 2105.05219, 2410.01453, 2604.18350, 2610.01615, 2612.03571, 2612.16957, 2612.22342, 2611.37097, 2501.14707, 2501.10226, 2601.04002, 2311.14491, 2501.07356, 2606.06489, 2303.09506, 2512.17076, 0801.4873, nlin/0508019, nlin/0302049, math/0611627, 1808.03342. The HAL page hal-03320870 shows a robot check to scripts; the text was read through a search cache. DOIs were checked through Crossref (title, authors, volume, pages).
