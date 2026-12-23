Curated by Paata Ivanisvili

# Paper audit 2 of `paper/nodal-count-variance-upper`

"The variance of the number of nodal and level components of random waves: an upper bound and exact asymptotics", version 1.0, 19 pages. Started Tuesday 22 December 2026, 03:49 PT.

**Audited text.** `main.tex` md5 `6b700d58831568fd246594c4b835825b`. The task named md5 `2112466d3fe4a9aa9e9e4cdff2e7153f` (18 pages). That is an earlier commit; the file changed twice before I started. Following the rules I audited the current text. New since the named version: the lower bound in Theorem 1.3(c) with its proof (Lemma 6.6) and the real analyticity of nu_rho (Lemma 6.4(b)).
**The first auditor's files were not opened.**

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 9.** All theorems are correct as stated and all proofs are complete. The fixes concern credit, one definition, two sentences on numerics and a few words; they are in `code_audit2/fixes.diff` (tested: applies with `patch -p1`, three runs of pdflatex without warnings, 20 pages).

The task describes the proof of Theorem 1.1 by a covariance formula along an interpolation and a pivotal event. The paper contains no such argument. Its proof sorts the components by diameter and expands the count of each size in Wiener chaoses. I audited the proof that is in the paper.

## 2. Statement by statement

"Correct" means: I re-derived every step by hand and found the statement true as printed and the proof complete.

| Statement | Verdict | What was checked |
|---|---|---|
| 2.1 Conventions, (2.1) | correct | scaling, variances 1, 1/2, 1/2, Courant's bound N(f_n) <= n^2 |
| Lemma 2.1 | correct | value of P_n^(k)(1), the product formula for (n+k)!/(n-k)!, choice of C_0 |
| Lemma 2.2 (two points) | correct | L_+ E_k, both recurrences, t_11, energy argument in (b) with delta <= 1/(4K), induction in (c). Numerically: (2.4), (2.5) against quadrature on the sphere, error 1e-13; (2.6) with the constant 0.38, uniformly in n and near the antipode |
| Lemma 2.3 (correlations) | correct | the slot argument; Phi_j = 0 unless sum j = 0 is what gives tau. Numerically: the largest ratio to the bound found by alternating maximization (K <= 4) is 0.98 for isotropic tensors and 5 without isotropy. So the hypothesis is needed and the bound is nearly sharp for q = 2 |
| Lemma 2.4 | correct | all three integrals, both cases of the second minimum, antipodal region |
| Lemma 3.1 | correct | E\|f\|^2 at complex times, Jensen's formula, Crofton's formula |
| Lemma 3.2 | correct | exponents 3.97, 1.9 and 2.9 theta - 2.5 |
| Lemma 3.3 | correct | |
| Lemma 3.4 | correct; fix 6 | flow argument, net argument. int gamma was defined only for diam <= nb/10, but the lemma speaks of longer curves |
| Proposition 3.5 | correct | the cut-off at H = 2^(K/100), the four terms, the rate 1/400 |
| Proposition 4.1 | correct | the sum over K_i, both estimates |
| **Theorem 1.1(a)** | correct | orders 1, 2, 3 vanish; large components; the two sums in (4.4), both of order n^(5/4) |
| **Theorem 1.2** | correct | comparison of m(L) and m_n(L); the three cases |
| Lemma 5.1 | correct | sum of sigma_k^2, both weighted sums, scaling identity and passage to the limit. No percolation is needed |
| Lemma 5.2 | correct | dx dy = \|s-t\| ds dt dp dphi, M_A(r) <= C R^(3/2) r^(-5/2) (also numerically, disc and rectangle), constant 1/(4 pi) |
| Proposition 5.3 | correct | bijection between components and curves (holes, excursion sets), boundary term, rate R^(5/4) log R. **Not covered by earlier checks; proof complete** |
| **Theorem 1.1(b), Theorem 1.4** | correct | Var of the energy = 4 I(Omega) R^3 + O(R^2 log R) (numerically 32/3 R^3 for the disc), tau_1 <= CR, Lyapunov |
| Remarks 5.4, 5.5 | correct | **not covered by earlier checks; proofs complete** |
| Lemma 6.1 | correct | null vectors, constant c_(n,k), n^(1/4) terms of size n^(-1/2) |
| Lemma 6.2 | correct | disjoint nodal domains and Faber-Krahn; the pair condition (6.2): C eta^(-3) (Q eta)^4 = C eps^(2/5); both correlation coefficients; (d) |
| (6.3) | correct | |
| Lemma 6.3, (6.5)-(6.8) | correct | 9 \|b\|^2, 16/pi log n, 4 pi * 9 * 16/pi = 576. Numerically for random isotropic A_k: the remainder divided by n^2 converges. **(6.8) complete** |
| Lemma 6.4 | correct | Cameron-Martin, coefficients b_q/(2^q ((q/2)!)^2), two-constants theorem with c independent of T_0. Numerically for a functional of u and grad u, q = 0, 2, 4, 6: agreement to 8 decimals |
| Lemma 6.5 | correct | contractions of order 1, 2, 3 |
| Lemma 6.6 | correct | all three steps; nu_rho(T) -> 0, dominated convergence with the factor 2 for the antipodal hemisphere, density at 0 |
| **Theorem 1.3** | correct | (a)-(d) |
| Proposition 7.1 | correct | beta_L, limit of s_L^(n), 4 pi^2 l^2 nu'^2. **Not covered by earlier checks; proof complete** |
| Section 7.1, 7.3 (numerics) | fixes 7, 8 | compared with the outputs in `code`; the programs were not rerun |

**Uniformity of the local limits.** All constants before Section 6 are uniform in n: the variances of (f, grad f) do not depend on n, the bound e^(2|Im t|) and (2.6) are uniform. In Section 6 the densities are bounded for n >= n_0(rho) because the correlation coefficients converge uniformly on [rho/2, 2 rho + 1] to J_0(s) and 2J_1(s)/s, both below 1 in modulus. In Proposition 7.1 only the limit for fixed L is used, together with the bound C L^(-1/2), which is uniform in n.

**Nodal domains and components.** N is the number of components of the zero set everywhere. On the sphere the number of domains is N + 1, as stated. In the plane the bijection in the proof of 5.3 shows that the number of nodal domains contained in R Omega equals N(R). No statement mixes the two.

## 3. Issues (all MINOR), with replacements in `fixes.diff`

1. **Credit, levels l != 0** (the most important fix). Two preprints of June 2026 on the random plane wave are not cited: L. Gass, G. Peccati, M. Stecconi, arXiv:2606.07842 (Proposition 2.4.3: area of excursion sets, length of level sets, critical points and local maxima above a level u != 0 have the same scaling limit as the energy), and D. Beliaev, A. Hegde, arXiv:2606.15630 (the area). They do not treat numbers of components, so Theorem 1.4 is not anticipated, but they are the closest recent work on "all fluctuations come from the energy".
2. **Credit, bounded diameter.** I. Nourdin, G. Peccati, M. Rossi, Comm. Math. Phys. 369 (2019), 99-151, is missing: dominance of the part of order 4 and the central limit theorem for the nodal length of the random plane wave in convex domains.
3. **Section 1.1.** The exponent 4 - 2/15 is attributed to [NS09, Remark 1.2] alone. That remark contains only c(eps) >~ eps^15; the variance bound is stated in [NS20, Section 1]. Cite both.
4. **Section 1.6.** "Part (a) of Theorem 1.4 also follows from [BMM20, Theorem 2.11] and [MRV23, Theorem 1.3]" needs one more step, because Theorem 2.11 has a condition on the field conditioned to have a critical point at 0 at level l. Added: "by a short argument". The argument: in the modes at 0 the conditioned field is l E_0 + sum_(|k|>=2) a_k E_k, where the law of a_(+-2) is changed to an equivalent one; it differs from g by a combination of E_0, E_(+-1), which tends to 0 at infinity. By [MRV23], almost surely all components of {g >= q} are bounded for all rational q > 0. Outside a large disc the excursion set of the conditioned field at the level l > 0 is contained in {g >= l/2}. So its components are bounded, and a saddle at 0 is not infinite four-arm. For l < 0 use symmetry.
5. **Section 1.4.** "It answers [BMM22, Question 2.24] and [BMM22, Question 2.25]": the second question is asked for general fields. Added: "For the random plane wave".
6. **Section 3.** int gamma is defined for diam gamma <= nb/10, but Lemma 3.4(a) uses it (through the sign varsigma) for all level curves in a disc of radius up to nb/10 + 1/2, whose diameter can be larger. (In the applications the diameters are small, so no proof is affected.) Replace nb/10 by nb/2 in the definition; it stays meaningful, because a closed disc of radius nb/2 has a connected complement.
7. **Section 7.1.** The agreement on the sphere is reported for rho >= 6 only. For rho = 5.5 the output `fit_b.out` shows a deviation (rate -0.44(12) against 576 b = -0.79(8)). It should be stated. Also "change" instead of "grow" (the numbers are negative).
8. **Section 7.3.** The text divides by |X| = 4 pi n(n+1), the program by 4 pi n^2. With the normalization of the text the range is 5.0 to 6.8, not 4.9 to 6.7. (The program maximizes over all tensors, the text speaks of functionals in the chaos of order 4, that is, symmetric tensors. I computed the maximum over symmetric tensors separately for eleven pairs (n, K), K <= 8; it is the same.)
9. **Bibliography.** Pages of [DST26]: 275-299.

## 4. Abstract, introduction, novelty

- The abstract and the introduction claim what is proved, with the points above. The restriction in the comparison with Conjecture 2.22 of [BMM22] is fair: that conjecture has the factor Area(D)^(3/2), and the true constant depends on the shape.
- Comments that rest on the problem sheets (b_rho < 0 near 2j_0; an exponent 5/2 - c) are marked as such, agree with the sheets N088, N091 and N096, and are used in no proof. I did not check the proofs on these sheets.
- Titles and claims of the three companion papers agree with their files.
- **Searches** (22 December, 03:57-04:27 PT): arXiv, Crossref, zbMATH Open, HAL, DataCite (with Zenodo and the arXiv records), the servers Hexagon and World Research State, and the lists of works that cite [NS09] (since June 2023), [NS20], [BMM22], [BMM25] and [MM25]. Nothing anticipates Theorems 1.1-1.4. Limits: the citation list of [LP26] could not be loaded; Hexagon was searched by single words, World Research State by titles and keywords.

**Citations in the originals.** Statements read (arXiv versions): NS09 (Theorem 1.1, Remarks 1.2, 1.3), NS10 (Sections 5.3, 5.4), NS20 (Section 1; the quotation is exact), BMM20 (Theorem 2.11, Proposition 2.20), BMM22 (Theorem 2.15, Corollary 2.17, Conjecture 2.22, Questions 2.23-2.26), BMM25 (Theorem 4, Corollary 2), MRV23 (Theorem 1.3), GMPPS25 (Corollaries 2.18-2.20), MW14 (Lemmas 3.2, 3.3, Proposition 3.4), NP09 (Theorem 3.1, Proposition 3.2), Gas25 (Theorem 1.1). Abstract or introduction only: BMM24, CM22, CW17, DST26, LP26, McA26, MM25, MRW20, Wig10. Not opened: BS02 (abstract only) and the book Sz75; formula (2.6), for which it is used, was tested numerically. Volume, year and pages of the journal articles agree with Crossref.

## 5. House style

Author line and pdfauthor correct; the disclosure sentence occurs exactly once, in an unnumbered Acknowledgments subsection; no other names of tools, models or companies, no e-mail addresses; no unused references; no overfull lines.

## 6. Files

`code_audit2/`: `fixes.diff`; `two_point.py` (Section 2.3), `corr_lemma.py` (Lemma 2.3, Section 7.3), `order4_sym.py` (Lemma 6.3, Section 7.3), `constants.py` (Sections 5, 6), each with its output. These computations are evidence only.
