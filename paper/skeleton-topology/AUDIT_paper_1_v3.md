Curated by Paata Ivanisvili

# Paper audit 1 of version 3 — `paper/skeleton-topology` (problem N068)

Final version, 22 December 2026, 02:28 PT.

- Audited file: `main.tex`, md5 1e87f2c32cccc4dfd86e42ea29f9a6e8 (start and end of the audit), 44 pp. A copy compiles with four runs without warnings, overfull or underfull boxes.
- **Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6.**
- All fixes: `code_audit1_v3/fixes.diff` (`patch -p1` inside the paper folder; tested on a copy: 44 pp., no warnings).
- Separate and optional: `code_audit1_v3/optional_curvature.diff`, a new Proposition 2.7 with complete proof. It answers the question at the end of Section 12(3). It needs a second reader before it is used.
- The files of auditor 2 were not opened.
- **Disclosure.** The writer of this report also wrote `blind_reconstruction_A.md` and `check_additions_B.md` of the target `skeleton-topology-2`. So for Propositions 2.2 and 2.4, Theorem 1.7 and the proof of Theorem 1.13 this is not a first look by a fresh reader; the other auditor should read these parts with special care. Remarks 2.3, 2.6, 5.7, 5.8, Proposition 2.5(b), (c), Lemma 5.6 and Section 4.2 in their present form were new to him.

## 1. The statements that only one person had checked (STATUS.md, Section 2)

| Item | Verdict | What was checked |
|---|---|---|
| Remark 5.8 (bulb with exactly one zero; computer-assisted) | **proof complete and correct** | T_m, C_m and Q derived again; the argument "one zero of Q, change of sign, Q′ < −2\|Φ′\|²" gives a nondegenerate loop saddle; Runge and Lemma 5.2 used correctly; Kaplan's Theorems 1 and 2 opened: they say what is used. `cert_bulb.py` read line by line and rerun: output identical, "RESULT: CERTIFIED". Independent check without its code: Section 5 |
| Remark 2.6 (½ is best possible) | **proof complete and correct** | convexity of ψ, h′/ψ′ = 1−εw, c_m ≤ m^{−ε}, both sums, order of the limits (first β → 1, then r → 1) |
| Remark 5.7 (multiply connected domains) | **proof complete and correct** | the circle \|z\| = R lies in D_0, so the complement of D_0 has parts on both sides; γ̄ meets only one side. That D is connected is true but not said (fix F3) |
| Remark 2.3 (densities Σ\|Φ_k′\|², hyperbolic plane, minimal disks) | **proof complete and correct** | exchange of the sum over k with (2.6), positivity, transformation rule, both metrics; one half-sentence for infinite sums (fix F2) |
| Proposition 2.5(b), (c) | **proof complete and correct** | m, u′, the weak form, the factorisation of dv(−t)/dt, area 4πκ/(1+κ) |
| Section 11 (Theorem 1.13) | **proof complete and correct** | see Section 2 below |
| Section 4.2, proof of Theorem 1.6(b) | **proof complete and correct** | K∩Q = σ_*∪{m}: this set is open and closed in K∖{s}, and a path in K from x to s stays in Q until it reaches s through σ_*; case Q unbounded; ∂B(b) ⊂ ℓ and (P1) |
| Lemma 5.6 | **proof complete and correct** | covariance, tightness, choice of ε, variance; the use for Theorem 1.7(c) and Theorem 1.13 |

## 2. Main results

- **Theorem 1.5.** Lemma 2.1 (boundary terms, uniform bound), existence, uniqueness (limit r → 1), invariance (2.4), Proposition 2.2 with the limit N → ∞, part (b): correct. Proposition 2.4: Steps 1–4 correct (one wording, fix F1); nothing is used about ∂D at the sink.
- **Theorem 1.6(a).** The bulb satisfies the hypotheses of Proposition 2.4, also at the saddle, where the boundary is the local unstable manifold. Correct. The last statement of the theorem (Section 6) is correct: a vertex of degree one is interior by (T1).
- **Theorem 1.7.** Lemmas 5.1–5.3 correct. Proposition 5.4: signs of the three terms of u′, u″(0) = −¼+κ_n−8Rρ, mixed second derivative zero, trace −2: correct. Proposition 5.5: ℓ, k, (5.1), the order r, θ, δ, the bound y ≤ e^{9/4}y_δ, the domain 𝒪: correct.
- **Theorem 1.13, Section 11, line by line.** 11.1: reduction to connected Γ with an edge; every bounded face of H(Γ_0) contains one of H(Γ). Lemma 11.1: β ∈ C^{1,1}, κ ≥ ½ off the disks, the two definitions of G agree on 2ρ ≤ \|z−v\| ≤ (5/2)ρ, t_e ∈ (3ρ, ℓ_e−3ρ). Lemma 11.2: Kato's inequality. Lemma 11.3(a): the part of D(z_0,4η) outside O has a fixed proportion of the area, since it lies outside the strip and outside D(v,ρ); then Q ≤ (1−c)Q + Cη². Lemma 11.3(b): the barrier works because π²/16 > 1/4. Proposition 11.4: order of the choices ς, then η; one critical point in the box by monotonicity; the cones; constants near the vertices do not depend on ς; cyclic order at m_v; rotation principle with the right face at infinity. 11.5: choice of disks and paths before η; ν(∂Δ) = 0; supp ν_0 has positive distance from E; Δ lies in H(𝓕). All correct.
- **Sections 3, 7, 8, 9, 10.** Compared with version 2 word by word: Sections 3, 7, 8 are identical; in Section 9 only the announced edits; in Section 10 no new number. All cross-references are right, also in the comments of the programs. All 30 different references to places in [Iva1] were compared with its present text (numbers and content): right. [Iva2, Theorem 1]: right.
- **Abstract and introduction** claim nothing beyond the theorems. House style (author line, metadata, acknowledgments sentence, no internal words): right.

## 3. The question and the credits

- **Question 12.5.** The quotation agrees word for word with the source (arXiv version 3, §12.4), and so do the phrases from §12.3 and from the survey (§2.2.3).
- **Reading.** The source does not define "finite part". The paper reads it as a finite set of basins with the graph of their boundaries, says so in Section 1.2, and says there, in the abstract and in Remark 6.3 that the answer is different for finite subgraphs. This is fair, and "the answer is yes" is always tied to Question 1.3. Suggestion S2 gives one more reason for this reading.
- **Opened and found right:** Nazarov–Sodin–Volberg (Theorems 1.2, 1.4, Lemmas 2.4–2.6, Questions 12.5, 12.6); survey 2010; [JJT91, Theorems A and B] (their graph is the one of the paper after h = 1/f; their inequality n(C) < r(C) < n(C)+l(C) excludes loops); [AGM01, Proposition 2]; [Kap52, Theorems 1 and 2]; [Li26]; [DJYZ26] (two conditions on the sphere: closure in an open hemisphere, μ_2 > 2); [Hat25]; [Gre16]. [Pom92, Theorem 1.3, Corollary 1.4, Theorem 2.6] agree with the way other papers quote them; the book itself was not opened. [Moi77, Chapter 10] is the chapter on tame embeddings in the plane.
- **Missing:** H. Deng, X. Jiang, X. Yang, arXiv:2612.20931 (13 December 2026): no interior critical points for the first nonconstant Neumann eigenfunctions on simply connected Lipschitz domains in complete surfaces of nonpositive curvature. It belongs into the paragraph on hot spots and to Section 12(3), which asks "Is nonpositive curvature sufficient?" for the point sink (fix F5).
- No earlier or later answer to Question 12.5 and no earlier form of Theorem 1.5 was found (searches of 22 December 2026).
- **[Iva3].** The two passages on the sphere (Section 1.4, last sentence; Section 12(4)) state exactly what the audits of `skeleton-sphere-pendant` cover, but the present version 2.1 of `paper/sphere-skeletons` does not contain it. As STATUS.md says: release the new version of that paper first or together with this one, or delete the two passages.

## 4. Issues (all MINOR; exact texts in `fixes.diff`)

| No. | Place | Problem | Fix |
|---|---|---|---|
| F1 | Proposition 2.4, Step 1 | ∇V is said to be uniformly continuous on D̄∩supp g_i, but the comparison point (x,γ_i(x)) may lie outside supp g_i | "on compact subsets of D̄∖{a_0}" |
| F2 | Remark 2.3 | for countably many Φ_k nothing is said about the smoothness of p, which (2.6) needs near 0 | "by the mean value property the sum converges locally uniformly, so p is smooth" |
| F3 | Remark 5.7 | it is not said that D is connected | one sentence (the flow on B∖γ̄) |
| F4 | Lemma 6.2 | it is no longer used anywhere, because the sentences of version 2 that used it were deleted | use it in Section 12(1): the cut edge of Figure 1(d) would correspond to an isthmus of K |
| F5 | Section 1.4, Section 12(3), references | recent preprint missing (Section 3 above) | reference [DJY26], one clause in Section 1.4, one sentence in Section 12(3) |
| F6 | Section 12(3) | the question "Is nonpositive curvature sufficient?" has the answer yes, see Section 6 | after a second reading: `optional_curvature.diff`; until then the text of F5 |

Suggestions without a fix:
- S1. "With positive probability" can be strengthened in Theorems 1.8, 1.9 and 1.11. At the end of Section 7 one may add: "All these patches lie in D(0,R), so by Lemma 5.6, applied to the functions T_{3Rk}f, the configuration even occurs almost surely infinitely often, at pairwise disjoint places." (T_{3Rk}f has the law of f, so almost surely all these functions belong to 𝒫_1.)
- S2. In Section 1.2 one may add to the reason for the reading: "This agrees with the survey, which speaks of the topology of the random partition, and with the finite counterpart [NSV07, Question 12.6], which asks for complete skeletons."

## 5. Programs and own checks (`code_audit1_v3/`)

- `cert_bulb.py`: rerun, output identical to `cert_bulb.txt`. `constants.py`, `cert_triangular_theta.py`, `cert_tilings.py`, `cert_theta.py`: rerun; all end with their positive result, and the outputs agree with the stored ones up to running times.
- `check_onezero.py` (own code, reads only the data file): interval arithmetic for Q itself instead of a polynomial: Q > 0 on (0, π−8·10⁻⁶], Q < 0 on [π+8·10⁻⁶, 2π), Q′ < 0 in between, so exactly one zero; Q′+2\|Φ′\|² ∈ [−0.00212, −0.00203] there. Injectivity of Φ without Kaplan's theorem: (Φ(z)−Φ(w))/(z−w) ≠ 0 for \|z\| = \|w\| = 1 by a covering with 10 101 496 cells (double precision with a Lipschitz bound).
- `check_section2.py`: a second formula for the solution, v = −½\|Φ\|² + Re Σ T_mζ^m/m + 2Σn\|a_n\|²·log\|ζ−s_0\|; identity (2.5) to 10⁻¹⁵; Theorem 1.5(b) at 8000 random points; Remark 2.3 (hyperbolic metric, Enneper's surface), Proposition 2.5(b), Remark 2.6 (ratio 0.5013 for ε = 0.003).
- `check_section5.py`: Propositions 5.4 and 5.5. `check_section11.py`: Lemma 11.3 by finite differences, and the barrier.
- `check_curvature.py`: Proposition 2.7 of the optional diff.

The own checks are evidence; the verdicts rest on the line-by-line reading.

## 6. Optional: nonpositive curvature is sufficient (`optional_curvature.diff`, to be applied after `fixes.diff`)

**Proposition 2.7.** *Let p ≥ 0 on 𝔻, 0 < ∫p dA < ∞, and let \|ζ−s_0\|⁴p(ζ) be subharmonic; this holds if log p is subharmonic, that is, if the metric p\|dζ\|² has nonpositive curvature. Then the solution v of (1.1) with the density p is strictly decreasing along every geodesic that ends at s_0, and \|∇v(ζ)\| ≥ ½(1−\|ζ\|²)p(ζ).*

*Idea.* In the half-plane x > 0 with the sink at infinity the density is q = ¼\|ζ−s_0\|⁴p, and Δ(∂_xv + xq) = xΔq ≥ 0, while ∂_xv + xq vanishes for x = 0. So ∂_xv ≤ −xq, which is the claim. The diff contains a complete proof (half a page) that needs no boundary regularity and no decay of q at infinity: the inequality is tested with x·log\|(ω+1)/(ω−1)\| and cut-off functions.

- It contains Theorem 1.5(b) and Remark 2.3, with the same constant ½, and gives a second proof of them without Taylor coefficients.
- For the point 0 and p smooth up to the boundary the same computation gives the identity −dv(ts_0)/dt = ½p(0) + (1/4π)∫log(1/\|w\|)(1−\|w\|²)\|1−w̄s_0\|⁻²Δ(\|w−s_0\|⁴p)dA; for p = \|Φ′\|² this is (2.5). Checked numerically for 60 densities (relative error 3·10⁻¹¹ for the smooth ones, 9·10⁻³ with cone points, where the quadrature is crude).
- The diff also changes one sentence in Section 1.4, one in Section 1.10 and Section 12(3). No number of version 3 changes. Tested on a copy: 45 pp., no warnings.

## 7. Files (md5)

| File | md5 |
|---|---|
| `main.tex` | 1e87f2c32cccc4dfd86e42ea29f9a6e8 |
| `code_audit1_v3/check_curvature.out` | d29d69be9e694bb4ffa1abb2181026cb |
| `code_audit1_v3/check_curvature.py` | 55bed13c2168cabb1eba9348a5a67ec6 |
| `code_audit1_v3/check_onezero.out` | 010b89a05e6ac0e7524a38249c303de0 |
| `code_audit1_v3/check_onezero.py` | 927c19b76e685e69ac335bfff1ef42b8 |
| `code_audit1_v3/check_section11.out` | 56a2129ff2b077ad0769a43af42124e7 |
| `code_audit1_v3/check_section11.py` | 70efc8faa784f23d8c8a322700a0cd99 |
| `code_audit1_v3/check_section2.out` | 11602aa61b6442e6d9bebb19c1166be0 |
| `code_audit1_v3/check_section2.py` | 5ee5444feb075b6ea60803c0472adf5d |
| `code_audit1_v3/check_section5.out` | a7e9353099c2c3690717cf241665b6fb |
| `code_audit1_v3/check_section5.py` | 96b32bca35de273dbeb88db68cfb0bbe |
| `code_audit1_v3/fixes.diff` | d7e1d3180d6b901d82639f8b2685ea9e |
| `code_audit1_v3/optional_curvature.diff` | a8b00fe1a502ed7513972f5642678358 |
