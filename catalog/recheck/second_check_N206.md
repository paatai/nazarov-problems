Curated by Paata Ivanisvili

# Second check: N206 (sharp L¹ Poincaré constant √(2/π) on the Hamming cube)

Independent second check of the literature solution, done Dec 21, 2026 (evening, Pacific time), read-only for git. Papers, TeX sources and scripts were kept in `/tmp`. The verdict was written before the first check (`sweep2_G.md`) and the openness files were read; the comparison is in Section 7.

## 1. Verdict

**N206: SOLVED** (unrefereed preprint; the complete proof for q = 2 was verified here line by line and is reproduced in Section 5). For every n and every real f on {−1,1}ⁿ, √(2/π) E|f−Ef| ≤ E|∇f|, and the constant is optimal. No gap. Three routine details are supplied (Fubini in Theorem 4.5, a proof of Hurwitz's identity, unimodality of convolutions on ℤ).

Disclosure: the question comes from a paper co-authored by the curator of this project, and the curator has a public explanatory note (Oct 23, 2026) on the earlier proof by Tomar mentioned below. Neither was used as evidence.

## 2. Source

- B.-X. Han, Y.-H. Wang, *Fourier Positivity and Sharp Poincaré Inequalities on Graphs*, arXiv:2611.09620, v1, Nov 6, 2026, 27 pages (only version; TeX source read). Preprint, unrefereed, no journal reference. Automated assistance disclosed by the authors.
- **Priority.** T. S. Tomar, *The L¹ Poincaré constant of the Hamming cube*, self-archived preprint (Oct 2026; concept DOI 10.5281/zenodo.23524863), proved the same inequality earlier, with the same two key steps (removal of signs by a sampled Fejér kernel; exact formula for nonnegative coefficients). Han and Wang say in their closing section that they became aware of "an online preprint addressing the same sharp Hamming-cube inequality" and that "the overlap with our first draft is substantial". A sheet should cite both. I read Tomar's text as well (automated assistance disclosed there too), but the table below checks Han–Wang.

## 3. Match with the sheet

**Quoted.** Corollary 6.1: "For 1 ≤ q ≤ 2, the Beckmann Poincaré inequality ‖g−μ(g)‖_{L¹(μ)} ≤ 2^{2/q−1} C_q 𝖡_q(g), g: {−1,1}^N → ℝ, holds on all Hamming cubes {−1,1}^N. Moreover, the constant 2^{2/q−1}C_q is optimal uniformly over N." Theorem 5.2: C₂ = √(π/2). Since v = ∇g is admissible, 𝖡_q(g) ≤ E|∇_q g| (Section 2.2), and the introduction states the case of the question: E|f−μ(f)| ≤ (C_q/2) E(Σ_i |f(x^{⊕i})−f(x)|^q)^{1/q}.

| Item of the sheet | Paper, q = 2 | Match |
| --- | --- | --- |
| f: {−1,1}ⁿ → ℝ arbitrary, every n | g: {−1,1}^N → ℝ, every N | yes |
| ∂_j f = ½(f(x)−f(S_jx)), \|∇f\| = (Σ(∂_jf)²)^{1/2} | b(x,y) = μ(x)/2, so \|∇₂g\|(x) = ½(Σ(g(x^{⊕i})−g(x))²)^{1/2} | the same quantity |
| √(2/π) E\|f−Ef\| ≤ E\|∇f\| | ‖g−μ(g)‖₁ ≤ √(π/2) 𝖡₂(g) ≤ √(π/2) E\|∇₂g\| | yes (slightly stronger: Beckmann boundary) |
| constant cannot be improved | end of Section 6 (tanh(aS_N), central limit theorem) | yes; also classical |

Nothing of N206 stays open. (Not part of the question: complex-valued f, best constants for fixed n, 1 < p < 2.)

## 4. The proof, item by item (q = 2, cube)

| Item | Verdict | What was checked |
| --- | --- | --- |
| Definition 2.1, 𝖡_q ≤ E\|∇_q g\| | VALID | div v = Δg holds for v = ∇g; weights b = μ/2 recomputed |
| **Theorem 2.4** (duality) | VALID | On a finite graph every step is linear algebra: ΔR_∞f = μ(f)−f, ⟨g−μ(g),f⟩ = −⟨Δg,R_∞f⟩ = ⟨v,∇R_∞f⟩_b, then Hölder for the measure b/(2μ) at each vertex. Only (1)⇒(2) is needed for the inequality |
| Propositions 3.1, 3.2, Example 3.3 | VALID | Likelihood ratio (1−2s)(b−s)/(s(1−s)) checked for b = 0, 1; s = (1−e^{−t})/2, ds = ½e^{−t}dt; 1/(s(1−s)) = 1/s + 1/(1−s) and s ↔ 1−s give the bound ½ sup_{\|v\|₂(x)≤1} 𝔅(v) with ‖v‖_{ℓ²} ≤ 2. Integrand O(t^{−1/2}) at 0, exponentially small at ∞ |
| Lemma 4.1 (sine kernel) | VALID | ∫₀^T sin(as)sin(bs)ds/s = ½∫_{\|a−b\|T}^{(a+b)T}(1−cos r)dr/r |
| Fourier coefficients p_v(k) = (sin(rv/2)/(πk+rv/2))² | VALID | With ω = rv+2πk the coefficient is 2∫₀¹(1−s)cos(ωs)ds = (sin(ω/2)/(ω/2))²; also numerically, including rv > 2π and rv ∈ 2πℤ, error < 3·10⁻¹⁵ |
| Lemma 4.3 (p_X(n) ≤ p_X(−n), n ≥ 1) | VALID | p_v(n) for n ≥ 0 is nonincreasing and p_v(−n) ≥ p_v(n) since \|rv/2−πn\| ≤ rv/2+πn; expansion into S∗R as stated. Degenerate case rv ∈ 2πℤ: point mass at −rv/2π, fine. Needs: convolution of symmetric unimodal sequences on ℤ is symmetric unimodal (5.3 below) |
| **Theorem 4.2** (positivity) | VALID | c_X, c_Y ≤ 0, O(n^{−2}); \|sin(2πns)\| ≤ (2πns)^{1/2} makes the double series absolutely integrable against ds/s. Holds for every r > 0. Random test (20000 cases): always > 0 |
| **Theorem 4.5** (𝔅(v) ≤ 𝔅(\|v\|)) | VALID (Fubini not argued) | E\|X\| = (2/π)∫(1−E cos rX)dr/r² and cos(α−β)−cos(α+β) = 2 sin α sin β give the formula with factor 4/π; Fubini: 5.2 below |
| **Proposition 5.1** | VALID | Symmetry X_{1−t} = −X_t in law, EX_t = 0, Bernoulli integration by parts; intervals [v_A, v_A+v_i] ⊂ [0,1] as Σv_i = 1; Hurwitz's identity (5.4 below); final integration by parts, with −Π′(s)/s = Σv_i²e^{−s}∏_{j≠i}(1+v_js), Π = e^{−s}∏(1+v_js), and no boundary terms |
| **Theorem 5.2** | VALID | log(1+x) ≥ x−x²/2 for x ≥ 0; ∫₀^∞(1−e^{−as²})ds/s² = √(πa) |
| **Corollary 6.1**, upper bound, q = 2 | VALID | ½·√(π/2)·2 = √(π/2) |
| Sharpness for the gradient inequality | VALID | \|∂_ig − x_iN^{−1/2}h′(S_N)\| ≤ ‖h″‖_∞/N; E\|tanh(aZ)\| → 1 and E(a sech²(aZ)) → 2/√(2π) |

Sources of the cited facts: the semigroup formula (Ivanisvili–van Handel–Volberg, Lemma 2.1) and Hurwitz's identity (1902, Eq. (IV)) were re-derived instead of quoted. Not checked, because N206 does not need them: Theorem 2.2, the Poisson and Cayley graph parts, Theorems 5.3 and 5.5 (q < 2), and optimality for 𝖡_q.

## 5. Complete proof for the sheet (condensed, with the details supplied)

**5.1 Reduction.** Let P_t w_S = e^{−t|S|}w_S and |g| ≤ 1. Since −Δ = Σ∂_j and ∂_j² = ∂_j, E[(f−Ef)g] = E Σ_j ∂_jf·∫₀^∞∂_jP_tg dt. If B_j are independent Bernoulli(s) with s = (1−e^{−t})/2, then P_tg(x) = E g(x·(−1)^B), and flipping x_j replaces B_j by 1−B_j, so ∂_jP_tg(x) = −½ (e^{−t}/(s(1−s))) E[g(x·(−1)^B)(B_j−s)]. Hence, for each x and u = ∇f(x),

|Σ_j u_j∫₀^∞∂_jP_tg(x)dt| ≤ ∫₀^{1/2}E|Σu_j(B_j(s)−s)| ds/(s(1−s)) = ∫₀¹E|Σu_j(B_j(s)−s)| ds/s =: 𝔅(u).

So **E|f−Ef| ≤ E 𝔅(∇f)**, and it is enough to show 𝔅(u) ≤ √(π/2)|u|. (𝔅(u) is finite: the expectation is at most 2s(1−s)Σ|u_j|. An online machine review calls the integral divergent at s = 0; that is a misreading.)

**5.2 Signs.** Write Σu_j(B_j−s) = X⁺−X⁻ with X^± = Σu_j^±(B_j−s), independent. Then 𝔅(|u|)−𝔅(u) = (4/π)∫₀^∞(∫₀¹E sin(rX⁺)E sin(rX⁻)ds/s)dr/r². Fubini is justified by |E sin(rX^±)| = |E(sin(rX^±)−rX^±)| ≤ min(1, r²s|u|²/2) and ∫₀¹(ds/s)∫₀^∞min(1,ar²s)dr/r² = 2√a∫₀¹s^{−1/2}ds < ∞. The inner integral is ≥ 0 for each r: s ↦ E e^{irX^+} is continuous on ℝ/ℤ with nonnegative Fourier coefficients p = p_{u₁⁺}∗p_{u₂⁺}∗…, E sin(rX⁺) = Σ_{n≥1}(p(n)−p(−n))sin(2πns), all coefficients are ≤ 0, the same holds for X⁻, and ∫₀¹sin(2πns)sin(2πms)ds/s ≥ 0.

**5.3 Unimodality on ℤ.** A summable symmetric sequence that is nonincreasing on {0,1,2,…} is a mixture of uniform distributions on {−R,…,R}, R ≥ 0, and the convolution of two of these is a symmetric trapezoid. So convolutions of symmetric unimodal sequences on ℤ are symmetric unimodal.

**5.4 Hurwitz's identity.** For a finite set J, S_J(x,y) = Σ_{A⊂J}(x+v_A)^{|A|}(y−v_A)^{|J∖A|} equals R_J(x+y), R_J(z) = Σ_A|A|! v^A z^{|J∖A|}. Induction on |J|: differentiating along y = z−x gives Σ_j[S_{J∖j}(x+v_j, z−x−v_j) − S_{J∖j}(x, z−x)] = 0, so S_J depends only on z; ∂_yS_J = Σ_jS_{J∖j} and R_J′ = Σ_jR_{J∖j}; at z = 0, S_J(x,−x) = Σ_A(−1)^{|J∖A|}(x+v_A)^{|J|} = |J|!∏v_j = R_J(0). With x = t, y = 1−t this is the identity used in Proposition 5.1. (Also tested exactly on 300 random rational cases, |J| ≤ 7.)

**5.5 Positive coefficients.** For u ≥ 0, 𝔅(u) = ∫₀^∞(1−∏e^{−u_js}(1+u_js))ds/s² ≤ ∫₀^∞(1−e^{−s²|u|²/2})ds/s² = √(π/2)|u|. ∎

## 6. Attempts to refute; provenance and reception

- Exact rational arithmetic: 𝔅(v) ≤ 𝔅(|v|), strict for mixed signs, and Proposition 5.1 as an exact equality, for all 346 sorted integer vectors with small entries (N ≤ 5) and 400 random integer vectors (N ≤ 8, entries ≤ 12). S₁,…,S₅ = 1, 3/2, 17/9, 71/32, 1569/625, as in the paper's table.
- Direct maximization of E|f−Ef|/E|∇f| over f on {−1,1}ⁿ, n ≤ 8: largest value found 1.0000. For tanh(aS_n): 0.857, 1.020, 1.130, 1.192 for n = 10, 10², 10³, 10⁴, increasing towards 1.2533 from below, as predicted.
- Consistency: the known upper bound π/2−0.00013 (Ivanisvili–Stone) and the Gaussian lower bound √(π/2) are respected. Ivanisvili–Stone's remark that a fixed-time estimate cannot give √(π/2) is not contradicted, because here the direction u is fixed during the time integration (the sign comparison at a *fixed* s is in general false; Tomar, Remark 4.8). For Boolean f the better constant 1 is known (Durcik–Ivanisvili–Roos–Xie).
- Reception (Dec 21, 2026): one version, no erratum, no withdrawal, no published objection; the only criticism found is the machine review answered in 5.1. The public table maintained by T. Tao and collaborators (entry 11a) lists √(π/2) with a mark for "claim" and refers to Tomar.
- A public Lean 4 formalization of Tomar's proof exists (repository hamming-cube-poincare-lean, version of Dec 2, 2026). I read its formal statements: cube, average, D_j with the factor ½, Euclidean length of the gradient, and "for every n and f, avg|f−avg f| ≤ √(π/2)·avg|∇f|" are exactly N206; the best constant is stated as an infimum over all dimensions. I also **rebuilt it from source** (commit a414cc1b37, in `/tmp`): the build succeeds, and both theorems depend only on the three standard axioms (propext, Classical.choice, Quot.sound). This is additional evidence from an independent route; the verdict rests on Sections 4 and 5.
- Later citation: J. Fu, L. Gao, arXiv:2612.30314, introduction: "For real-valued functions, two recent preprints by Tomar and Han and Wang improved the bound π/2 to the sharp bound √(π/2)" (opened).

## 7. Comparison with the first check

First check: `sweep2_G.md`, block N206 (proposal SOLVED). Read after the text above was written.

- *Verdict:* the same. Its four-step outline agrees with Sections 4 and 5. It works with the operator ∇Δ^{−1}(f−Ef) through duality; I also give the direct route (5.1), which does not need Theorem 2.4.
- *Difference on priority:* the first check calls Tomar's preprint the "second proof". Tomar's proof is the earlier one: its version with the sharp constant was public by Oct 23, 2026, two weeks before Han–Wang. The sheet should name both. (Added Dec 21, 2026, 22:46 PT: the list of versions of the record settles the date. Version 1, with the bound 71/50, and version 2, with the sharp constant as Theorem 1.1, are both of Oct 21, 2026; version 3 is of Oct 27 and version 4 of Nov 28. The dual bound ‖∇Δ^{−1}(g−Eg)‖_∞ ≤ √(π/2)‖g‖_∞ is in Appendix A of version 4; opened.)
- *Where this check goes further:* the Fubini argument in Theorem 4.5, a proof of Hurwitz's identity and of unimodality on ℤ, exact rational tests, the answer to the online objection, and the rebuilt formal proof.
- *Open question noted in both checks:* the sharp constant for complex-valued f. It is not part of N206; the comparison of signs is the only step that uses real coefficients.

## 8. Proposed text for the sheet

*Literature status: SOLVED (preprints, checked twice in this project).* The conjecture is true: E|f−Ef| ≤ √(π/2) E|∇f| for all n and all real f. First proof: Tomar [Tom] (October 2026); independent write-up, with a stronger inequality for Beckmann boundaries: Han–Wang [HW, Corollary 6.1 with q = 2]. The semigroup formula of Ivanisvili–van Handel–Volberg gives E|f−Ef| ≤ E 𝔅(∇f), 𝔅(u) = ∫₀¹E|Σu_j(B_j(s)−s)|ds/s. A Fourier series argument in s shows 𝔅(u) ≤ 𝔅(|u|), and for u ≥ 0 one has 𝔅(u) = ∫₀^∞(1−∏(1+u_js)e^{−u_js})ds/s² ≤ √(π/2)|u|. Both preprints are unrefereed; automated assistance disclosed by the authors. Two independent checks found the proof complete (`catalog/recheck/second_check_N206.md`).

- [Tom] T. S. Tomar, *The L¹ Poincaré constant of the Hamming cube*, preprint (2026), DOI 10.5281/zenodo.23524863.
- [HW] B.-X. Han, Y.-H. Wang, *Fourier positivity and sharp Poincaré inequalities on graphs*, arXiv:2611.09620 (2026).
