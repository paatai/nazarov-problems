Curated by Paata Ivanisvili

# Priority check for five theorems of 22 December 2026 (N118, N056, N054, N114, N183)

Searches 22 December 2026, 08:06–08:39 PT; final version 08:39 PT. Question: is there an earlier proof, published or deposited anywhere, of one of the five theorems?

| Problem | Theorem | Verdict | Nearest earlier result |
|---|---|---|---|
| N118 | \|I_kK\| ≤ \|I_kB_K\| for all 1 ≤ k < n/2; sharp L^{n/(n−k)}(S) → L^{n/k}(S) inequality for homogeneous functions, all real 0 < k < n/2 | **no earlier proof found** | local theorem of Yaskin (2024); exponents 0 < k ≤ 1 with n/k an integer (Adamczak–Paouris–Pivovarov–Simanjuntak) |
| N056 | all homogeneous odd operators of non-integer dimension s bounded ⇒ Wolff energy condition, all s, d | **no earlier proof found** | the same for *all* smooth odd kernels (Jaye–Nazarov 2016, who pose the question); Riesz kernel alone for s < 1 and s > d−1 |
| N054 | measures with vanishing principal-value Cauchy transform = limits of finite-gap ones; criterion for comb-like domains | **no earlier proof found** | rectifiable comb-like domains (Melnikov–Poltoratski–Volberg 2008); approximation of reflectionless Jacobi matrices by periodic ones (Poltoratski–Remling 2011) |
| N114 | constant perimeter of central sections ⇒ ball: near the ball in all dimensions; for polars of zonoids in ℝ³ | **no earlier proof found** | rigidity under analytic deformations (Rusu 2008); bodies of revolution (Howard–Nazarov–Ryabogin–Zvavitch); polytopes (Yaskin 2010) |
| N183 | shock profile for hard spheres at every Mach number | **no earlier proof found** | weak shocks only (Caflisch–Nicolaenko 1982 and later) |

"No earlier proof found" is a statement about the searches of Section 6 and their limits (Section 7), not a proof of novelty.

Marks: [F] = the statement was read in the full text; [A] = abstract only; [T] = title only.

---

## 1. N118 (`targets/busemann-k-intersection-52`, `paper/busemann-k-intersection-full`)

**Theorem.** For real 0 < k < n/2, p = n/(n−k), q = n/k and F ∈ L^p(S^{n−1}), homogeneous of degree −n+k: ‖F̂‖_{L^q(S)} ≤ A_{n,k}‖F‖_{L^p(S)} with the best constant, equality only for F = c⟨Mx,x⟩^{−(n−k)/2}. Hence |I_kK| ≤ |I_kB_K| for 1 ≤ k < n/2, and the reverse inequality for k > n/2.

**Closest results.**

1. V. Yaskin, *On a generalization of Busemann's intersection inequality*, J. Funct. Anal. 287 (2024) 110561, arXiv:2208.03882 [F]. States the question of Koldobsky, Paouris and Zymonopoulou (J. Funct. Anal. 261 (2011), arXiv:1105.2629 [F]) for real exponents, ∫_S|(‖·‖_K^{−n+p})^∧|^{n/p} ≤ c_{n,p}|K|^{n/p−1} for p < n/2, the reverse for p > n/2. Proved there: K close to the ball in the Banach–Mazur distance; for all star bodies only with a constant that is not sharp (Stein interpolation).
2. R. Adamczak, G. Paouris, P. Pivovarov, P. Simanjuntak, *From intersection bodies to dual centroid bodies*, J. Eur. Math. Soc., DOI 10.4171/JEMS/1570, arXiv:2211.16263, Theorems 2.1–2.3 [F]: |Z_p(f)| ≤ |Z_p(f*)| for the dual L_p centroid bodies, 0 ≤ p < 1, and −1 ≤ p < 0 **if n/|p| is an integer**. In our notation: 0 < k ≤ 1 with n/k an integer. Page 9 of the journal version: "the condition that n/|p| ∈ ℕ when p < 0 is a by-product of our approach; we make no claim that it is a necessary condition and hope our work attracts interest in resolving the non-integer values." Our theorem does this.
3. D. Langharst, A. Manui, A. Zvavitch, *On the Fourier mean bodies of a convex body*, arXiv:2601.20117v3 (17 November 2026; accepted by Math. Ann. according to the home page of an author) [F]. Section 1.4 calls the range of item 2 "the current state-of-the-art" and says "It is natural to ask if Theorem 14 can hold for all p > −1"; Theorem 15 is the inequality for the Fourier mean bodies F_pK for p ∈ (0,1] with n/p ∈ ℕ, with the sentence "We do not know if (20) can hold for any p > 1." So on 17 November 2026 the inequality was not known to these authors even for 0 < k < 1 with n/k not an integer. Both questions are answered in part 2 of the target (`constructor_A2.md`, Theorem 3 for −1 < p < 2 and Corollary 4 for 0 < p ≤ n/2).
4. S. Ellmeyer, G. C. Hofstätter, *Complex L_p-intersection bodies*, Adv. Math. 431 (2023) 109247, arXiv:2304.00794, Theorem D [F]: the same inequality for the complex operators I_{C,p}, for 0 < p < 1 and for −1 ≤ p < 0 with n/|p| ∈ ℕ. For bodies in ℂⁿ that are invariant under multiplication by e^{it} this is again k = |p| ≤ 1 with integer quotient.
5. *Boundedness with the same exponents, no best constant.* P. T. Gressman, E. M. Stein, J. Anal. Math. 100 (2006) 211–222, Theorem 1 [F]. B. Rubin, *Fractional integrals associated with Radon transforms*, Forum Math. (2023), DOI 10.1515/forum-2023-0188, arXiv:2208.09080, Theorems 1.1 and 6.1 [F]: L^p(ℝ^d) → L^q for fractional integrals and derivatives of the Radon transform with p = (d+1)/(d+α), q = (d+1)/(1−α), (1−d)/2 ≤ α ≤ 1; after a central projection these are our exponents with n = d+1, k = 1−α. "Sharp" in his abstract means the range of exponents. M. Cowling, S. Meda, DOI 10.1017/S144678870001466X: L^p–L^{p'} bounds for intertwining operators of SL(n,ℝ) [A].
6. *Positive operators* (k = 1 and Grassmannian averages): Busemann 1953; M. Christ, arXiv:1106.0719, and Drouot, Flock (best constant and all extremizers for the endpoint inequality of the k-plane transform) [F, statement]; Saroglou–Wannerer, Math. Ann. 393 (2025), arXiv:2409.01057, Theorem 1.3 [F]; You, arXiv:2611.34157, Theorem 1.3 [F]; Lin–Xiong, arXiv:2510.26381 [A]; Nowicki, Zenodo 25199612 (Rubin's conjectures 2.4 and 4.2) [A]; Paouris–Pivovarov–Simanjuntak, arXiv:2608.06081 (new proof for k = 1) [A]; Lv, J. Geom. Anal. 31 (2021) 6274–6291 (functional version for k = 1) [A]. For k > 1 the operator F ↦ F̂ is not positive, and none of these results contains it.
7. Seen and different: Lu–Mao, Rocky Mountain J. Math. 40 (2010), Theorem 3.3 (p ≤ −1, a sign convention: these are polar centroid bodies) [F]; Eriksson, Zenodo 25249202 (15 December 2026; inclusions between the classes of k-intersection bodies, no volume inequality) [A]; sharp Hausdorff–Young inequalities on groups (arXiv:2611.02597, 2609.10424, Zenodo 25474073, 25460931) and their stability (Hexagon 2612.05871, dated today) [A]; Gardner, arXiv:2612.18950 (L^p-centroid bodies, p ≥ 1) [F, introduction].

**Citing works read (titles):** Koldobsky–Paouris–Zymonopoulou (21), Yaskin 2024 (3), Adamczak et al. (9), Rubin 2008 (22), Haberl 2008 (97), Lutwak–Zhang 1997 (180), Gressman–Stein (0 in the open index). None contains the inequality for 1 < k < n/2 or for non-integer n/k.

**Verdict: no earlier proof found.** *Optional additions to the paper:* the sentence of item 2 (page 9 of the journal version), which asks for exactly this; Ellmeyer–Hofstätter as the complex analogue. Everything else of this list is already credited there.

## 2. N056 (`targets/homogeneous-kernels-all-pairs`)

**Theorem.** 1 < s < d not an integer, μ non-atomic: if all operators with odd homogeneous kernels of degree −s are bounded on L²(μ) with one constant A, then W₂(μ,Q) ≤ CA²μ(Q) for all cubes; finitely many kernels Y_{lm}(u/|u|)|u|^{−s} suffice.

**Closest results.**

1. B. Jaye, F. Nazarov, arXiv:1604.02014, Theorem 1.1 [F]: for non-integer s, *all* smooth odd kernels are bounded on L²(μ) if and only if W₂(μ,Q) ≤ Cμ(Q) for all cubes. Introduction: "An interesting intermediate problem would be to show that the L²(μ) boundedness of all homogeneous CZOs is enough to conclude that (1.2) holds."
2. B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018) 60–112, arXiv:1612.04754, Theorem 1.3 [F]: equivalent are the boundedness for all smooth odd kernels, for all kernels x|x|^{−s−1}ψ(|x|) (Mattila–Preiss type), the boundedness of a square function, and, for non-integer s, the Wolff condition. So another proper subclass of kernels is known to suffice; it consists of modulated Riesz kernels, and among them only the multiples of the Riesz kernel are homogeneous.
3. Riesz kernel alone: J. Mateu, L. Prat, J. Verdera, J. Reine Angew. Math. 578 (2005) 201–223, for 0 < s < 1; B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, Mem. Amer. Math. Soc. 266 (2020) no. 1293, arXiv:1602.02821, Theorem 1.1, for d−1 < s < d [F]. "The case of s ∈ (1,d−1)∖ℤ remains open."
4. V. Chousionis, L. Prat, X. Tolsa, Int. Math. Res. Not. 2016, 2295–2319, arXiv:1410.5272 [F]: square functions with differences of densities against the Wolff energy for all non-integer s; no singular integrals.
5. V. Chousionis, L. Prat, Math. Z. 282 (2016) 435–460, arXiv:1401.6863, Theorem 1.1 [F]: for the homogeneous kernels x_i^{2n−1}/|x|^{2n−1+α} in the plane, 0 < α < 1, the capacity is comparable to C_{2(2−α)/3,3/2}. D. R. Adams, V. Eiderman, Int. Math. Res. Not. 2012, 5554–5584, arXiv:1012.2877, Theorems 2.1 and 2.3 [F]: lower bounds by the Wolff potential for kernels with concave gauge and exponent s < 1. Both use the positivity of a symmetrization over three points that is available only up to dimension 1.
6. Integer dimension or other settings: Dąbrowski–Tolsa, Mem. Amer. Math. Soc. 2026, arXiv:2402.08615; Dąbrowski, arXiv:2106.00303; Tolsa, arXiv:2512.14534, 2509.26547; Tolsa's lecture at the congress of 2026, arXiv:2607.16457, whose open questions (4.10: reflectionless measures for integer n) do not mention non-integer s [F, relevant section]; the manuscript without named human authors *Riesz transforms and uniform rectifiability in higher codimension* (24 September 2026, DOI 10.83295/x64v-efgw): AD-regular measures and integer dimension only, no Wolff energy [F, scanned]; Li–Shen–Volberg–Wick, arXiv:2612.32079 (19 December 2026, two-weight T1 theorem, Riesz transform of codimension 0) [A]; Hoffman–Jaye, arXiv:2510.26934 [A].

**Citing works read (titles):** Mateu–Prat–Verdera (6), Jaye–Nazarov–Reguera–Tolsa (2), Jaye–Nazarov–Tolsa (3), Eiderman–Nazarov–Volberg 2010 (25), Adams–Eiderman (3), Jaye–Nazarov, *Reflectionless measures II* (6 and 4 in two indices), Dąbrowski (5). The second index refused the requests for the arXiv numbers of items 1–3; the hostile audit of today (`audit_hostile_A.md`, Section 5) read the citing works of these and of Chousionis–Prat–Tolsa. None.

**Verdict: no earlier proof found.** No text claims the range 1 < s < d−1 for homogeneous kernels, for the Riesz kernel, or for finitely many kernels.

## 3. N054 (`targets/pv-cauchy-measures-3`)

**Theorem.** A finite complex measure without atoms has vanishing principal-value Cauchy transform almost everywhere if and only if it is a limit in total variation of explicit solutions P/ρ on finitely many arcs (Theorem 1); for positive measures on the line the comb-like domains {u > H(v)} that occur are exactly those with limsup_{v'→v}(H(v')−H(v))/|v'−v| ≤ 0 for almost every v (Theorem 3(b)); positive measures in the plane (Theorem 5).

**Closest results.**

1. M. Melnikov, A. Poltoratski, A. Volberg, Publ. Mat. 52 (2008) 289–314, arXiv:0704.0621 [F]. P. 290: "A full description of this class and the (disjoint) class of reflectionless measures remains an open problem." P. 306: "Question. Which comb-like domains correspond to reflectionless measures μ ∈ M₊(ℝ)?" Theorem 5.1 answers it for *rectifiable* domains: the measure is reflectionless if and only if at almost every boundary point the approximate tangent is vertical or horizontal. Remark 3: "For non-rectifiable domains we have no criteria to recognize which ones correspond to reflectionless measures."
2. A. Eremenko, P. Yuditskii, *Comb functions*, Contemp. Math. 578 (2012), arXiv:1109.1464 [F]. Theorem 5: bijection between regions {y > h(x)}, h upper semicontinuous, and functions with positive real part, so "every H occurs and determines the measure" is known. Theorem 4 (Green functions, so h = 0 almost everywhere): the measure is absolutely continuous if and only if sup_y h(y)/|y−x| < ∞ for almost every x. No statement on reflectionless measures. The criterion limsup ≤ 0 instead of limsup < ∞ is the new point.
3. A. Poltoratski, C. Remling, Int. Math. Res. Not. 2011, 3575–3617, arXiv:1005.2149, Theorem 1.1 [F]: "J ∈ R(B) if and only if there are R > 0 and periodic Jacobi operators J_n ∈ J_R with spectra σ(J_n) = P_n, such that d(J_n,J) → 0 and |BΔP_n| → 0." This is the analogue on the line for operators; the metric d corresponds to weak convergence of spectral measures, not to total variation, and measures in the plane do not occur.
4. B. Jaye, F. Nazarov, J. Anal. Math. 135 (2018), arXiv:1409.8556 [F, introduction]: "The full characterization of them is still unknown."
5. A. Martínez-Finkelshtein, E. A. Rakhmanov, Comm. Math. Phys. 302 (2011) 53–111, arXiv:0902.0193, Theorem 5.1 and Lemma 5.2 [F]: critical measures with a *finite* fixed set satisfy (C^μ+Φ′)² = R with a rational R and live on trajectories of a quadratic differential. All 70 works in the open index that cite it were read by title; no title points to general fixed sets. A. Koide, DOI 10.6084/m9.figshare.35233315 (5 December 2026), treats compact polar fixed sets by examples [F, scanned].
6. *Fixed set on the line.* H. Widom, Trans. Amer. Math. Soc. 97 (1960) 131–160, and K. Clancey, Trans. Amer. Math. Soc. 212 (1975) 347–354 [F, parts]: for bounded measurable E ⊂ ℝ the solutions g ∈ L^p(E), 1 < p < 2, of p.v.∫_E g(t)dt/(t−x) = 0 form a space of dimension m if E is a union of m intervals, and of infinite dimension otherwise. Existence, no description; the hostile audit (F4) already asks for this credit.
7. Constructions and uniqueness theorems: Tolsa–Verdera, Ann. Acad. Sci. Fenn. Math. 31 (2006) 479–494 [F]; Nazarov–Volberg–Yuditskii, arXiv:0711.0948; Long Li, arXiv:2609.27133v3; Hur–Remling, arXiv:1108.5370, Theorem 5.4 (ergodic matrices, weak limits of finite-gap data) [F]; arXiv:2610.18259 (quasiperiodic spectral measures as weak limits of finite-gap ones) [A]; Levin, arXiv:1911.05336 (Cauchy transform vanishing off a compact set, another question); stationary vortex sheets (arXiv:1906.03803, 2101.09570, 2108.07436; special solutions).

**Citing works read (titles):** Melnikov–Poltoratski–Volberg (16), Poltoratski–Remling (17), Martínez-Finkelshtein–Rakhmanov (70), Clancey (3), Widom (6), Tolsa 2007 (8). None.

**Verdict: no earlier proof found** for Theorems 1, 3(b), 5, 6. *Known parts to credit:* the bijection of item 2, the existence statement of item 6.

## 4. N114 (`targets/central-section-perimeters-3`)

**Theorem.** For every n ≥ 3 an origin-symmetric convex body close to a ball in the Hausdorff metric, with constant surface area of its central hyperplane sections (or i-dimensional sections, 2 ≤ i < n), is a ball (Theorem 7, Corollary 8). In ℝ³ a body with constant perimeters whose polar is a zonoid is a ball (Theorem 4), also near this class (Theorem 5).

**Closest results.**

1. R. J. Gardner, *Geometric Tomography, second edition, corrections and update*, version 3.0 (14 September 2026), on Problem 7.6 [F]: "The problem as stated, in all its versions, is still open." Listed as known: C¹ star bodies of revolution in ℝ³ (Howard, Nazarov, Ryabogin, Zvavitch), polytopes (V. Yaskin, J. Math. Anal. Appl. 371 (2010) 447–453), counterexamples without symmetry (D. Ryabogin, V. Yaskin, arXiv:1201.0544, Theorem 2.4).
2. M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, survey, after Problems 1–5 [F]: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
3. A. Rusu, thesis, University of South Carolina 2008, Theorem 7 [F]: if ρ_t is a one-parameter family, given by a power series in t that converges absolutely in C¹(S^{n−1}), of bodies that are star-shaped about 0 and symmetric, and all k-dimensional central sections have the perimeter of the sections of the unit ball, then ρ_t = 1. "Of course this is far short of settling Conjecture 2". This is infinitesimal rigidity: the linearization at the ball is the Funk transform, which is injective on even functions, but its inverse loses derivatives, so no neighbourhood follows.
4. Public problem page unsolvedmath.com, AIM-CONVEX_GEOMETRY-0016 (status of 1 August 2026, machine-generated, not refereed), Theorem 5.2 [F]: local uniqueness among bodies whose radial function has only even harmonics of degree ≤ 2m, in a neighbourhood that depends on m. The page says that the full local theorem is not proved.
5. *Maximal instead of central sections.* Z. He, Zenodo 24913750 = WRS-P004127 (7 December 2026) [A]: there are smooth strictly convex bodies arbitrarily close to the ball, not balls, whose maximal section perimeter is 2π in every direction. So the local statement is false for this neighbouring question; the bodies are not symmetric. A. Ferudun, Zenodo 23383407 (15 October 2026) [A]: symmetry for maximal sections if the odd part has bounded degree. J. Haddad, arXiv:2612.32525 (19 December 2026) [A]: in ℝ⁴ a symmetric body of revolution that is not a ball, with constant volume of the sections tangent to a ball.
6. Seen and different: Tao, arXiv:2612.32832 (20 December 2026; comparison problem for quermassintegrals of sections, negative) [A]; Diaz, Zenodo 25369770 (the radial body of the perimeters need not be convex) [A]; Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229 (parallel sections, volumes) [A]; de Melo, Zenodo 24842079 (constant centroid-section signature, the fifth Busemann–Petty problem, quotes the local theorem of 2021) [A]; Xie, Zenodo 24911243 (local rigidity for floating bodies) [A]; Lin–Xiong and Milman–Shabelman–Yehudayoff (fixed points of the intersection body operator) [A]; Haddad–Ryabogin, arXiv:2605.00299 (bodies of revolution in ℝ⁴ with constant volume of the sections tangent to a ball) [A]; Tanno, Kodai Math. J. 10 (1987) 343–361 (areas, Busemann–Petty problem) [F, introduction].

Nothing was found on perimeters of sections of polars of zonoids or of unit balls of subspaces of L¹.

**Citing works read (titles):** Yaskin 2010 (6 and 4 in two indices), Ryabogin–Yaskin 2013 (0 in the open index), Rusu's thesis (none in the indices). All 359 works with a DOI that cite Gardner's book in the open index were read by title: nothing on perimeters of central sections except the items above (Kurusa–Ódor, Beitr. Algebra Geom. 56 (2015) 459–471, characterizes balls by areas of sections and volumes of caps [A]).

**Verdict: no earlier proof found.** *Suggested additions to the paper or the sheet:* one sentence on item 4 (local uniqueness in a fixed finite band) next to Rusu; one on item 5 (He). For a symmetric body the central section has the largest perimeter among its parallels, because ½(K_t+K_{−t}) ⊂ K_0 and the perimeter is additive and monotone. So the local theorem is the symmetric case of the question on maximal sections, and He's bodies show that the symmetry cannot be omitted there.

## 5. N183 (`targets/boltzmann-shock-profiles`)

**Theorem.** For hard spheres and all end states with u_−² > (5/3)T_− there is a positive shock profile between the two Maxwellians (Theorem 5); it is continuous in x with values in L¹((1+|v|²)dv) and converges to M_± in this norm (`constructor_A4.md`, Theorem 6).

The search of this morning (`literature_A2.md`, 05:08–06 PT, 60 kB) covers arXiv, zbMATH, Crossref, DataCite, HAL, CiNii, 44 source papers with 1669 citing works, and 65 web queries. It found no existence proof beyond weak shocks for any collision kernel. The new searches (Section 6) agree.

**Closest results.**

1. Weak shocks: B. Nicolaenko, J. K. Thurber 1975; R. E. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982) 161–194, Theorem 2.1 ("with ε = c₀ − s > 0 sufficiently small") [F]; T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004) 133–179 (positivity); G. Métivier, K. Zumbrun, Kinet. Relat. Models 2 (2009) 667–705, Theorem 1.1 (|u₊−u₋| ≤ ε₀) [F]; A. Pogan, K. Zumbrun, J. Differential Equations 264 (2018), arXiv:1612.05676 [F]. The last paper calls the "existence and stability of large-amplitude kinetic shocks" "a further, very interesting open problem".
2. Other kernels, still weak shocks: Albritton–Bedrossian–Novack, Ars Inven. Anal. 2026, arXiv:2402.01581 (Landau) [F]; Wynter, arXiv:2411.00971 (no cutoff; positivity not proved) [F]; Duan–Li–Zhang, arXiv:2608.23056 (mixtures) [F].
3. Any amplitude, *if* the profile exists: Pogan–Zumbrun, Kinet. Relat. Models 12 (2019); F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022) [F].
4. Numerical: Roohi, arXiv:2612.19447 (11 December 2026), 2611.31996, 2612.01790 (hard spheres, Mach 3 to ∞) [A]; Theofilis, DOI 10.21203/rs.3.rs-11882906/v1 (2026, discrete velocities) [T]. No existence claim.
5. Older titles that sound like a proof: L. H. Holway, Phys. Fluids 7 (1964) 911–913 (convergence of moment expansions, limited to moderate Mach numbers and disputed by Weiss 1996), and the papers listed in Section 3 of `literature_A2.md`. None proves existence.
6. The problem is listed as open: entry 378 of "AIM — Open Applied Problems" (last checked by its authors 22 September 2026, file of 15 October 2026) = OP-00577 of clopen.solutions, status "Open" today at 08:13 and in the search copy of 08:34 PT.

**Verdict: no earlier proof found.**

## 6. Searches

All with several formulations by content (statement, method, objects) and not only by title. Lists of more than about 100 titles were first filtered by topic words; the hits were read, and the abstracts where a title left a doubt.

| Source | What | Result |
|---|---|---|
| Local corpus (Zenodo 74,701 records to 22 December, arXiv 29,413 from 1 September to 21 December, aixiv 17,819, HAL 12,417, WRS 12,195 with question and answer texts, Hexagon 7,799, airr 2,592, DOI prefix 10.83295 734; together 157,670) | two rounds of patterns on titles, abstracts and texts | 45 + 36, 31 + 10, 19 + 133, 75 + 53, 18 + 46 titles for N118, N056, N054, N114, N183; all read |
| arXiv | 109 queries (25, 20, 23, 19, 22) in abstracts and titles; 11 author queries; all 419 submissions of 19–21 December in eight subject classes, filtered by patterns on title and abstract | 96, 25, 122, 143, 155 different papers |
| Crossref | 42 formulations, each for all years and for records created since June 2026 | 321, 312, 282, 263, 316 titles |
| zbMATH | 36 queries | 72, 19, 80, 5, 140 records |
| DataCite | 31 queries, since 1 August 2026 | 47, 19, 16, 5, 44 records |
| Zenodo, own search | 26 queries, since 1 June 2026, newest first | nothing relevant beyond the local corpus |
| Hexagon | 129 works newer than the local copy, to 08:23 PT | none relevant |
| WRS | newest number on the site = newest number in the local copy (P012195) | complete |
| Citing works | open citation index (titles from Crossref) and a second index; sources named in Sections 1–4 | all titles read |
| General web search | 47 queries, one of them in Chinese | the sources above |

## 7. Limits

- Papers behind paywalls were seen only through abstracts or quotations where marked. Books were not searched.
- The second citation index refused some requests (among them the citing works of arXiv:1105.2629, 1604.02014, 1602.02821, 1612.04754, 1612.05676, 2402.01581); the open index and Crossref queries replace them only in part. OpenAlex was not available this morning (daily limit).
- arXiv submissions of 22 December are not public yet; DataCite and Zenodo show new deposits with a delay of minutes to hours. A last look at the new listings on the day of posting is advisable.
- The public page of item 4.4 was read at about 08:10 PT; a second request at 08:36 PT was refused by the server.
- No text of the older public copy of this repository appeared in any search.
