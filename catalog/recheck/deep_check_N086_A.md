Curated by Paata Ivanisvili

# Deep check (first independent checker, A) of the claimed solutions of N086 (Yau's conjecture, upper bound)

Final version, Monday 21 December 2026, 23:02 PT (first version saved at 22:12 PT). All three manuscripts were read completely, and every statement was derived again. No formalization was used or looked at. The earlier project notes on N086 were read only after the verdicts had been written down; the files of the other checkers of N086 were not opened.

## 1. Verdicts

| Part of the question | Verdict | Basis |
|---|---|---|
| **n ≥ 3**: is H^{n−1}(Z_u) ≤ C(M,g)√λ for every closed smooth manifold? | **SOLVED, answer NO** (unrefereed manuscripts; complete human-readable proofs; no gap found; second check needed) | [C34], Theorem 1.1: smooth metrics on S³, arbitrarily close to the round one, with H²(Z)/√λ → ∞. Products with closed manifolds give every n ≥ 3. Two further proofs: [C34], Theorem 1.2 (S²×T², n = 4) and [C5], Theorem 1.1 (S⁴×S¹, n = 5, with a power excess λ^{ε₀}). |
| **n = 2**: is Length(Z_u) ≤ C(M,g)√λ on every closed smooth surface? | **SOLVED, answer YES** (unrefereed manuscript; complete human-readable proof, using one refereed theorem of Roy-Fortin; no gap found; second check needed) | [S], Theorem 1.1. Its Theorem 5.5 is the bounded mean doubling that Nazarov, Polterovich and Sodin asked for. |

The two answers do not contradict each other. The decisive use of the dimension is explained in Section 7, items 9–11.

## 2. Sources

- [C34] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, manuscript without named human authors, dated 23 September 2026, released 6 October 2026, 60 pages, DOI 10.83295/duty-da3s (PDF md5 54fcf6ed6f0c5c357c2441d58df56b73).
- [C5] *Power-law violations of Yau's nodal upper bound*, same source and dates, 34 pages, DOI 10.83295/pfjx-26d3 (PDF md5 34fb50258a68923ec1aeba6444940586).
- [S] *Sharp nodal length on smooth surfaces*, same source and dates, 26 pages, DOI 10.83295/hjra-nn68 (PDF md5 4156d6792e3c6f0f0795bea0de514fde).
- [RF] G. Roy-Fortin, *Nodal sets and growth exponents of Laplace eigenfunctions on surfaces*, Anal. PDE 8 (2015), 223–255, DOI 10.2140/apde.2015.8.223, arXiv:1408.7101. Refereed. TeX source opened.

I read the TeX sources, compiled them, and compared the result with the released PDFs: the texts agree. Only version 1 of each manuscript exists (21 December 2026). All three are unrefereed. Automated assistance is disclosed.

## 3. Match with the sheet

The sheet asks whether H^{n−1}(Z(u)) ≤ C(M,g)√λ for every eigenfunction with λ ≥ 1 on every closed C^∞ Riemannian n-manifold.

- [C34], Theorem 1.1, verbatim: "Let g_* be the round metric on S³. Every neighborhood of g_* in the C^∞ topology contains a smooth Riemannian metric g_∞ for which there are nonzero smooth real functions u_j and positive numbers λ_j satisfying −Δ_{g_∞}u_j = λ_j u_j, λ_j → ∞, H²_{g_∞}(Z_{u_j})/√λ_j → ∞." One metric, exact eigenfunctions: this is the negation for M = S³.
- All n > 3: take (S³,g_∞)×N with N closed of dimension n−3 and pull u_j back. The eigenvalue does not change, and H^{n−1}(Z_{u_j}×N) = vol(N)·H²(Z_{u_j}) because nodal sets are rectifiable.
- [C34], Theorem 1.2: the same on S²×T² with H³.
- [C5], Theorem 1.1, verbatim: "There exist a smooth Riemannian metric g on S⁴×S¹, a number ε₀ > 0, and nonzero real smooth functions u_j with positive eigenvalues λ_j such that −Δ_g u_j = λ_j u_j, λ_j → ∞, H⁴_g(Z(u_j))/λ_j^{1/2+ε₀} → ∞. The metric and ε₀ are fixed throughout the sequence."
- [S], Theorem 1.1, verbatim: "Let (M,g) be a closed connected C^∞ Riemannian surface. There is a finite constant C = C(M,g) such that every nonzero real Laplace eigenfunction satisfying −Δ_g u = λu, λ > 0, obeys H¹_g(Z_u) ≤ C√λ." This is the conjecture of the sheet for n = 2, also in multiple eigenspaces.

**Related questions on the sheet (n = 2), all answered positively.**
- B₁(λ) = O_g(1): from [S], Theorem 1.1, and the two-sided comparison (7.1), proved in [RF], Theorem 1.
- Covering form (Logunov–Malinnikova, §3.5): the average of N(B_i) over a cover by discs of radius C/√λ with multiplicity ≤ C₁ is O(1), with a constant depending on (M,g), C and C₁. Derivation (ours): [S], Theorem 5.5, bounds the average of E(q) = log(‖u‖_{L²(D_{1000s}(x_q))}/‖u‖_{L²(D_s(x_q))}) over a grid of squares q of side s = ε/√λ up to a bounded factor. Join a square q₀ with D_s(x_{q₀}) ⊂ B_i to the square where |u| is largest on 2B_i by a bounded chain of adjacent squares inside 4B_i. For neighbours q, q′ one has D_s(x_{q′}) ⊂ D_{1000s}(x_q), so N(B_i) ≤ C + C·Σ_{q⊂4B_i} E(q). Each q occurs for boundedly many i; sum over i. (Use root squares whose halves cover M.)
- The weak form (a fixed proportion of the B_i has bounded N) and quasi-symmetry follow from the covering form.
- For n ≥ 3 the average doubling exponent is unbounded in the examples.

**What stays open:** the optimal upper bound for smooth metrics when n ≥ 3 (known: a power of λ, Logunov), and whether a power excess occurs for n = 3, 4.

## 4. Tables of the proofs

Notation: k or n is the frequency; h or φ the envelope (|u| ≈ e^{kh}); p = ∇h, Q = √(1+|p|²). Condition **(J)**: Hess h(p,p) + Q²·Hess h(v,v) > 0 for *some* unit v ⊥ p.

### 4.1. [C34], the three-sphere (Theorem 1.1)

| Statement | Verdict | What was checked |
|---|---|---|
| Def. 2.1 (strict; full) | — | "Strict" is (J); "full" is (J) for every v ⊥ p. At p = 0 strict means that Hess h is positive in one direction. |
| Prop. 2.2 (gradient integral arbitrarily large, C⁰ change arbitrarily small) | VALID | Constants recomputed: full region ≥ (1/24)·mass, patch cores half of it, annuli a fraction p_F, so θ = p_h p_F/64; (1−t/16)(1+3t/8) ≥ 1+t/4 for t ≤ 1. The gain 1+η depends only on the fixed pattern. Finitely many cycles, so no limit of profiles is taken. |
| Lemma 2.3 (patches; averaging) | VALID | Lebesgue number and a fine grid; weak-* convergence of 1_E(N·) against the L¹ density of the push-forward. |
| Lemma 2.4 (preparation) | VALID | ds(∇φ) = 0 and ds(v) = 0, so the new Hessian term vanishes on v and is O(N^{−2}) on the new gradient, also where h″ < 0. Fullness where h″ > 1 by a Schur complement. Test N2. |
| **Lemma 2.5** (radial corrugation) | VALID | The key lemma. Recomputed: \|d_R(a_N)\| ≤ 4δAχf′+2\|e_N\|, A ≤ 3L_N, negative part ≤ 288Kδ²L²f′², and δ² ≤ 1/(9216KS₀) with f′² ≤ S₀f′/s leaves half of the good term L²f′/(16s). Zone t = χf′ → 0: \|dχ\| ≤ C√χ makes all errors O(t+√t+1/N), and *fullness* covers every direction b that the constraint d_R(b) = 0 may select. No lower bound for Nt is needed. Test N2. |
| Prop. 2.6 (profiles on S³) | VALID | Hess r² has eigenvalues 2−2r², 2−4r², −2r²; (J) holds for r ≤ 3/10 with margin ≥ 1+\|a\|²/2; critical points only at r = 0, where the Hessian does not depend on the metric; log t+r²−t²−log r changes sign only at r = t (it is negative at r = 1 for t ≤ 3/10). |
| Lemma 3.1 (phase Hessian) | VALID | Two prescribed columns of a symmetric D are compatible iff U(a,a)+U(b,b) = 0; case a = 0 separately; the continuation Q′ = P(z′)ᵀQP(z′), P(z′) = 1+z′z′ᵀ, never divides by \|a\|. |
| Lemma 3.2 (finite-order waves) | VALID | Right inverse of z·∂ on polynomials needs only \|z\| ≠ 0. Degree bookkeeping N_j = K+J−j, L_S = K+J+1 checked; "+2" in the transport operator comes from Λ = n²+2n; weighted residual n^{2+m−(K−m)/2} = n^{−D−1}. Test N3 with the true metric. |
| Prop. 3.3 (sign score 𝓕) | VALID | Lower semicontinuity by Fatou. 𝓕(f) ≤ C·H²(f = 0) by slicing into slabs and Lipschitz projection; sets are σ-compact, hence measurable. C does not depend on the profile, its subdivision or n. |
| **Lemma 3.4** (value and gradient do not vanish together) | VALID | Where rⁿ > n⁶e^{nφ} the beam dominates since w²+(n^{−1}∂_θw)² = r^{2n}. Elsewhere every unit functional of the normalized jet has standard deviation ≥ cn^{−13/2}; small-ball bound n^{28−4B}, net n^{3(B+10)}, total n^{58−B} with B = 110. The exponent does not depend on the profile or on the accuracy. Test N5. |
| Lemma 3.5 (expected score ≥ c·n∫Q) | VALID | The weights ω_Z are the same for the three axes, so Σ(1−ρ_i) ≥ c₀ε²/128 even if one carrier dominates; bivariate Gaussian density on a rectangle. Constants do not depend on the profile. |
| Prop. 3.6 (one good realization) | VALID | 𝓕 ≤ C_sign A_n deterministically, so E[𝓕·1_G] ≥ (c−C·P(Gᶜ))A_n; no independence used. |
| Lemma 4.1 (correction by a scalar conductivity b and density s) | VALID | Identity recomputed and tested (N4). In each differentiated quotient the powers of the weight W cancel, and W is never differentiated. Loss n^{Q_h} depends only on the number of derivatives and B. |
| Lemma 4.2 (metric with conductivity A) | VALID | det(dA^{−1}) = d³/d = d² in dimension 3. Tested (N4). |
| Lemma 4.3 (conjugating factor v ≈ 1) | VALID | −Δ_b v+Λb³v⁵−Λsv = 0 has linearization −Δ+4Λ, multiplier (1+μ)/(μ+4Λ) ≤ 1: no small divisors. Contraction in H^l on the ball of radius n^{−Q}. |
| **Prop. 4.4** (exact ordinary metric, exterior unchanged) | VALID | v is cut off only where U = w_n and g is round. The defect d−q³ lives in that annulus; there \|∇u\| ≥ cnrⁿ, and A = q[1+(√(d/q³)−1)P_⊥] keeps A∇u = q∇u and has det A = d. Loss n^k against n^{−P−k−10}. |
| Lemma 5.1 (nondegenerate form in a linear space of forms) | VALID | Maximal rank argument; the determinant on W⊕Rv is t·B(v,v)·det(A\|_W)+O(t²). |
| Prop. 5.2 (Λ_n made simple, u unchanged) | VALID | If dv ∥ du on an open round set then v = F(u); differentiating n²F″(r^{2n−2}−u²)+Λ(F−uF′) = 0 in r at fixed u gives F″ = 0, so v = cu there, and everywhere by unique continuation. K = χ(p⊗p−\|p\|²P/2) is trace-free with K∇u = 0 and ⟨K∇v,∇v⟩ = χ\|p\|⁴/2 (tested, N4), so volume, u and Λ_n are kept. A nondegenerate form on the complement of u excludes a second eigenfunction for small parameters. |
| Lemma 6.1 (persistence) | VALID | Min–max, uniform elliptic estimates, compactness; strict lower bound for a lower semicontinuous 𝓕 is an open condition. |
| Prop. 6.2 (one step) | VALID | Order of choices: tolerance, profile with c_wave·∫Q > 4C_area·A, accuracy orders, then n. 𝓕(u) = 𝓕(U) because the factor v is positive. Threshold C_area·A(n+1) and √λ_h < n+1 because Λ_n+1 = (n+1)². |
| **Theorem 1.1** | VALID | Nested closed balls in the complete metric of C^∞; the limit lies in every witness neighbourhood; the intervals (Λ_{n_j}−1, Λ_{n_j}+1) are disjoint; ratio > j. |

### 4.2. [C34], S²×T² (Theorem 1.2)

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 7.1 and strictness of f₀ = log sin p | VALID | Λ_k = k(k+1)+k²; \|du\|² = k²(sin^{2k}p+sin^{2k−2}p−2u²); the strictness expression equals cot²p > 0. |
| Lemma 7.2 (one-step gain 1+d_*) | VALID | One good direction e₂ is reserved, corrugation in the two remaining directions, ε = η³. All errors are O(η^{1/2}(1+T)), T = χs/ε. T large: tangential test vector. T bounded: e₂ has no component in the fast plane, so the new Hessian vanishes on it exactly. |
| Lemma 7.3 (gaps) | VALID | f₀+τ(2ζ−1) stays strict for small τ; later sup-changes < τ/4. |
| Prop. 8.1 (packets) | VALID | (dΦ)² = −2, and "+1" in the transport operator because Λ_k = 2k²+k. Telescoping right inverse of v·∂. Tapering degrees n_m = d+2(M−m): the source ΔA^{(m−1)} needs only coefficients already retained. Weighted errors k^{2+ℓ−(d−ℓ)/2} = k^{ℓ−M} = k^{−J−1}. |
| Lemma 8.2 (weighted residual) | VALID | Three sources: packets; (Δ_h−Δ_{g₀})u_k⁰, supported in U₀ where f > f₀+σ; the cutoff commutator, supported outside U₁ where f < f₀−σ. The last two are exponentially small. |
| Lemma 8.3 (noncancellation) | VALID | Five real columns; determinant ≥ ck^{−1/2} from a packet displaced by k^{−1/2} along ∇f, which is still of size e^{kf}; in the scale W it is ≥ ck^{−40−1/2}. Exponents 832+41−1000 = −127. |
| Lemma 9.2 (score ≤ C·H³) | VALID | The set of sign changes lies in (Z∩Q)−[0,ℓ]d_i; volume of backward sweeps of covering balls ≤ C(ℓr³+r⁴). |
| Lemma 9.3 (expected score) | VALID | Same weights for the four axes; P(opposite signs) = arccos(ρ)/π; the mean is e^{−kσ}, hence harmless. |
| Prop. 9.4 (one good realization) | VALID | 0 ≤ score ≤ 4T_k and T_k ≥ (k/2c₀)∫B. |
| Lemma 10.1 (realization by an ordinary metric) | VALID | Order of choices: even s > p+4, N = ⌈L⌉+p+4, ℓ = s+3, J = 1000(s+4)+N; all before k. |
| Lemma 10.2 (tensor and density correction) | VALID | Cutoff at \|u\| ≈ k^{−200}W: on supp γ one has \|du\| ≥ ck^{−199}W, on supp(1−γ) \|u\| ≥ k^{−200}W/4. The identity holds also at zeros of u. Losses 206 and 411 powers of k per derivative, so 1000(r+2) suffices. Tested (N4). |
| Lemma 10.3 (conformal factor) | VALID | Linearization Δ−2Λ. The nonlinear term carries Λ, which the inverse (norm ≤ 1/(2Λ) on H^s) cancels; so a ball of fixed small radius works. |
| Lemma 10.4 (determinant repair on the collar) | VALID | Dimension 4 requires det(A′h₁) = ρ²; the factor c_* on the rank-three bundle ker dt gives Ẑ⁸c_*³ = ρ² and keeps A′dt. The normalized covector dt/(ke^{kf₀}) is bounded below since df₀ ⊥ dφ. Tested (N4). |
| Lemma 11.1 (simplicity) | VALID | d\|du\|²∧du = k²H_k′(p)dp∧du ≠ 0 also for k = 1. Trace-free variation with factor 1/3 (rank three); the multiplicity drops by at least one at each of finitely many steps. |
| Lemma 11.2 (persistence) | VALID | Choose T between N√λ and c_H·score, and an interval inside (N,(T/N)²). |
| Prop. 11.3 (one step) | VALID | ∫B chosen with c_Hc_s∫B > 2√3·N; √Λ_k ≤ √3·k. |
| **Theorem 1.2** | VALID | Nested balls as for S³. The finite-stage metrics differ from g₀ in compact subsets of P; the limit need not, and this is not used. |

### 4.3. [C5], S⁴×S¹ with a power excess

| Statement | Verdict | What was checked |
|---|---|---|
| Framework (2.1), final warped circle | VALID | Tensor A and density ρ on S⁴ are independent; g = G+q²dφ², q = ρdμ/dvol_G, gives Δ_g f = ρ^{−1}div_μ(A df). Tested (N4). |
| Lemma 3.1 (seed) | VALID | Hess(−at) = 2a(t·g−dy·dy), \|∇t\|² = 4t(1−t); test vector in ker dy; J ≥ a/2−2a³. |
| **Lemma 3.2** (repeatable corrugation, gain 1+ζ, same constants for the children) | VALID | Radial wells in the three directions transverse to the frozen gradient. All error terms have the form ν²b with b = 0 where X = χu₀ = 0, so they are o(X+ν²) uniformly. X ≫ ν²: new directions; X = O(ν²): the rotated old good plane meets the new one, 2+2−3 = 1. ζ is fixed before ν and before the preparation constants: no circularity. Test N1. |
| Prop. 3.3 (envelope h_k) | VALID | log k generations: ‖h‖_{C^j} ≤ C_j k^{δ(j+1)}, margin ≥ ck^{−δ}, ∫√(1+\|∇h\|²) ≥ ck^γ. γ does not depend on derivative orders or accuracy. |
| Lemma 4.1 (phase Hessian, quantitative) | VALID | Case b ≥ k^{−12δ}: U = H−c₀; case b < k^{−12δ}: explicit U, D and Schur complement k^{−2δ} ≫ k^{−6δ}. Test N5. |
| Lemma 4.2 (inverse of q·∂) | VALID | 𝒦 lowers the degree in the other variables, so the Neumann series is finite; only \|q\| ≥ c is used. |
| Prop. 4.3 (packets with k-dependent envelope) | VALID | Scaling r₀ = k^{−100δ}: scaled envelope derivatives of order q ≥ 2 are ≤ k^{δ(101−99q)}. The deficit k^{−106δ}\|X\|² beats the cubic term for \|X\| ≤ 2k^{−1/3}; the cutoff error is e^{−2k^{1/4}}. Four packets span the real jets with σ_min ≥ ck^{−3/4} (test N5). The exponents of support, derivatives and jets do not depend on the accuracy M. |
| Lemma 4.4 (packets on a ball of radius 1/(kQ)) | VALID | κD_YX has a bounded inverse, amplitudes contribute o(1), so \|Im(dw/w)\| ≥ c; tails are bounded absolutely and stay negligible after summing k^{40} packets. |
| Lemma 5.1 (value and gradient do not vanish together) | VALID | Beam region W > k^{50}e^{kh}; elsewhere a net centre is near. Exponents 260−5D+4D+192 = 452−D, D = 500, independent of the packet orders. |
| Lemma 5.2 (sign certificates of size ≥ ck^{1+γ}) | VALID | Conditional variance of one derivative given the value is bounded below by the vectors c_v ⊥ z; Vitali packing with weights R_x³; success with probability ≥ p_* > 0, then intersect with Lemma 5.1. |
| Lemma 5.3 (exact correction) | VALID | div(δA du)+k²δρ·u = F(u²+\|du\|²) = −residual; exponent 2129+1088R recomputed. Tested (N4). |
| Lemma 5.4 (simplicity) | VALID | \|du\|² = N²((1−t)^{N−1}−u²), so differentiation in t at fixed u gives b″ = 0. E ≥ 0 with E du = 0 keeps u; the kernel of the form on the eigenspace is span(u). |
| Prop. 2.2 (the step) | VALID | Orders J = R+2, M ≥ 2131+1088R fixed before k; the collar width only changes the threshold; the certificate constant is fixed before k and is not touched by the two corrections. |
| Lemma 5.5 (persistence in a finite norm) | VALID | Uniform H⁴ bounds, compactness in H³ ⊂ C⁰ (dimension 4). |
| **Theorem 1.1** | VALID | c_jk_j^{γ/2} > j absorbs the stage-dependent constant; ε₀ = γ/4; budgets Σ_{j>i}2^{−(j−i+1)}ε_i = ε_i/2; k_{j} > 2k_{j−1} separates the eigenvalues; measure bound by projection of each cylinder onto its disc times an arc of the circle. |
| Cor. 5.6 (n > 5) | VALID | Product with a closed manifold. |

### 4.4. [S], surfaces

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 2.1 (logarithmic profile V of measures, scale S_j → ∞) | VALID | V(x) = inf of limits over basis neighbourhoods; upper bound on compact sets, lower bound on open sets, also with continuous weights. |
| **Lemma 2.3** (Carleman estimate with unbounded affine tilt) | VALID | T = −B·x−Sχ: gradient of size D = S+\|B\|, Hessian of size S. Commutator recomputed and tested (N6). X²+Y² ≤ CS(G²+D²), G² ≤ CD²+X give X+Y ≤ C√S·D. In the limit ∇v/D is orthogonal to a = lim∇T/D, so the commutator tends to 4\|a\|²·tr H > 0. **This is the decisive use of dimension 2.** The potential term is K²‖∇p‖/(SD) → 0. |
| Lemma 2.4 (exceptional gradient) | VALID | Maximizing V−h+te·x along an eigenvector with eigenvalue α < 0 gives a contact point whose test function has e-derivative αe·x_t−t < 0. Then harmonic comparison. |
| **Theorem 2.2** (V is subharmonic) | VALID | Caccioppoli gives the factor D for the commutator with the cutoff; D cancels before the logarithm is taken, so log D/S need not be small. The cases d = lim S/D = 0 and d > 0 are both covered. |
| Prop. 2.5 (‖u‖_M ≤ e^{Ck}‖u‖_G) | VALID | Profile with sup = 0 on M, strong maximum principle, contradiction on G. (Known: Donnelly–Fefferman.) |
| Lemma 3.2 (Riesz decomposition with uniform bounds) | VALID | A point of D̄₁ with V ≥ −1 and V ≤ 0 give ∫_{D₈}\|V\| ≤ 100π; then the mass, and the derivatives of the harmonic part. |
| Lemma 3.3 (affine correction; mean excess ≤ Cρ²(1+\|log ρ\|)) | VALID | Inner supremum ≥ inner mean; far sources by the Hessian of the logarithm; near sources (atoms allowed) cost at most log 3R+1/2; dyadic count of centres; mean of \|c_y\| bounded. Test N7. |
| **Prop. 3.4** (one subdivision step) | VALID | Contradiction and compactness; A and C₁ are fixed before C₀; no lower bound for K = ks is used, and \|B\|/S may be unbounded. |
| Lemma 4.1 (one step of descent) | VALID | S = E+C₀+Ks satisfies all hypotheses as soon as N > L or \|b\| > L, L = 2C₀(R+1). The floors f_Q = C₀/K+s sum geometrically from the bottom (K ≥ a₀) and from the top (s ≤ 1). |
| Lemma 4.2 (stopped descent) | VALID | M−m₀ ≤ (M+F)/2, so M ≤ 2m₀+F; the last increment is included; finite trees, so no convergence question. |
| Lemma 4.3 (large slope forces large growth) | VALID | The profile vanishes identically, so the untilted excess divided by S tends to at least R−1, against N/\|b\| ≤ L/j. |
| Prop. 4.4 (stability of steep growth) | VALID | Markov: failure probability ≤ C_st(σ+1/P)/γ ≤ 1/4, for any depth. |
| Lemma 5.2 (growth at an entry) | VALID | One step from the parent with b = 0, S = HK+C₀. |
| **Prop. 5.3** (after an entry, a nearby set of positive proportion has few further entries) | VALID | Limit profile is non-constant, V ∈ W^{1,1}; at a Lebesgue point with ∇V = c ≠ 0 the affine excess is o(r) (submean inequality turns the mean bound into a sup bound). Then Prop. 4.4 with tilt H_jc. m is fixed before j → ∞; area ≥ A^{2−2m}/2 and count ≤ m+1 contradict 1/H_j and ⌈H_j⌉. Squares outside the root contain no entry. |
| **Lemma 5.4** (packing with witnesses outside the squares) | VALID | Vitali at each rank; the mismatch between ancestry and membership is confined to collars of width (D+1)t, and the sum over scales is geometric; hence bounded overlap. |
| Theorem 5.5 (mean of N at the wavelength scale ≤ C) | VALID | Inactive paths: N ≤ H. Active ones: descent from the last entry, E[N_T] ≤ C(N(Q)+1), and Σ\|Q\| ≤ C\|Q₀\|. No conditioning on the active event. |
| Theorem 6.1 (cited) | cited correctly | It is Theorem 2.1.1 of [RF] with the same radii, the same β and smallness of ‖q‖_∞ only. Its proof there rests on Donnelly–Fefferman (1990). The same estimate is recorded in the review of Logunov–Malinnikova, arXiv:1908.01639, (4), with Donnelly–Fefferman (1990) as a source, so it does not depend on one paper. |
| Lemma 6.2 (length ≤ Cs(1+E)) | VALID | Scaling by 60s: radii 180s, 165s, 15s, s, all inside D_{1000s}; interior L^∞–L² estimate. |
| **Theorem 1.1** | VALID | a₀ = min(ε/A, k_min·s₀) is fixed before the constants of Sections 4 and 5; (s₀/s)²·Cs(1+Cks) ≤ C′k. |

## 5. The proof for n ≥ 3 in our own words

**Mechanism.** Let |u| have size e^{kh}. A local wave e^{kφ} with φ(z) = h(z), Re φ ≤ h and (Δ+k²)(e^{kφ}a) ≈ 0 must satisfy (∇φ)² = −1, so ∇φ(z) = p+iQv with v ⊥ p, |v| = 1: it oscillates with frequency **kQ**, not k. Differentiating the eikonal equation gives S(p+iQv) = 0 for S = Hess φ(z), so U = Re S satisfies U(p,p)+Q²U(v,v) = 0. Hence U < Hess h is possible exactly when (J) holds. If (J) holds everywhere, waves can be placed at all points, and the nodal volume is about k∫Q ≥ k∫|∇h|. The global doubling bound C√λ controls only the oscillation of h, not ∫|∇h|.

**Step 1: envelopes with large gradient integral.** On S³ ⊂ R⁴ put r² = x₁²+x₂² and φ₀ = log t+r²−t², 1/5 ≤ t ≤ 3/10. Condition (J) holds for r ≤ 3/10, for all metrics C²-close to the round one; φ₀ > log r for r < t and φ₀ < log r for r > t. In a small cube Ω with 1/20 < r < 1/8 we modify φ₀. One cycle:
- *(a) Preparation.* Take a local function s, constant along ∇φ, with ds(v) = 0 for a good direction v. Add CN^{−2}χh(Ns), h″ = 2cos 2π(·). The gradient changes by O(1/N), the Hessian by Cχh″ds⊗ds+O(1/N). The direction v stays good. Where h″ > 1 the other transverse direction becomes good too, so (J) holds for *all* v ⊥ p there.
- *(b) Corrugation.* On such patches take two functions y₁, y₂ constant along the gradient, and add (δA/N)χF(Ny), A ≈ |∇φ|, with F periodic, radial and nondecreasing in discs, constant elsewhere. The added gradient is orthogonal to the old one, so |∇φ| grows by a fixed factor on a fixed proportion of the mass and drops nowhere by more than O(1/N). In dimension 3 there is b orthogonal to the new gradient with no radial component. On b the new Hessian is N·δAχ(f′/s) > 0. The negative radial part acts only on the small radial component of the gradient; it is of relative size δ² and is absorbed. Where χf′ is small, the old profile, full on the patch, gives (J) for any b.

So each cycle multiplies ∫_Ω|∇φ| by at least 1+η with fixed η, at arbitrarily small cost in C⁰. After finitely many cycles the integral exceeds any given T.

**Step 2: waves.** Fix φ. For every centre z with r(z) ≤ t₁ (t < t₁ < 3/10) and several choices of v, solve the eikonal and transport equations up to a finite order by Taylor polynomials (only z·∂ has to be inverted on homogeneous polynomials), and cut off at a fixed small distance. This gives waves Z with |Z| ≤ Ce^{nφ−cn|x−z|²} and |∇^j(Δ+n(n+2))Z| ≤ n^{−D}e^{nφ}, D as large as we like.

**Step 3: a real function.** Let w = Re(x₁+ix₂)ⁿ, the exact beam of the round metric, and U = w+Σ Re(γ_Z Z) with independent Gaussian γ_Z and n³ centres. With W = e^{nφ}+rⁿ, a net argument gives |U|+n^{−1}|∇U| ≥ n^{−110}W everywhere, with probability → 1. The exponent does not depend on D. Compare the signs of U at x and at x+d·e_i, d = ε/(nQ): the correlation is bounded away from 1 for one of the axes, so the expected number of sign changes per unit volume is ≥ c·nQ. Hence some U has both properties, and any function with the same sign changes has nodal area ≥ c·n∫_ΩQ ≥ c·nT.

**Step 4: an exact eigenfunction of a metric.** Let R = (Δ+Λ)U, Λ = n(n+2), D = n²U²+|∇U|². Then b = 1−RU/D and s = 1−Λ^{−1}[n²RU/D−div((R/D)∇U)] satisfy div(b∇U)+ΛsU = 0 exactly, and b−1, s−1 are O(n^{−D+const}) in C^k: exponentially small factors cancel. A metric in dimension 3 needs density = det(conductivity). Replace U by u = U/v with v > 0: the pair becomes (bv², sv²+Λ^{−1}v div(b∇v)), and the condition is the equation −div(b∇v)+Λb³v⁵−Λsv = 0. Its linearization at 1 is −Δ+4Λ, so a solution v = 1+O(n^{−P}) exists. In an annulus where g is round and U = w, v is cut off to 1, and the determinant is repaired by changing the conductivity only on (∇u)^⊥, which does not affect the equation. The result is a smooth metric ĝ with ‖ĝ−g‖_{C^k} ≤ n^{−P}, round for r ≥ t₃, and an exact eigenfunction u with the signs of U.

**Step 5: simple eigenvalue.** In a round annulus perturb by trace-free symmetric K with K∇u = 0. Volume, u and Λ_n do not change, and all other eigenfunctions in the eigenspace leave it for small parameters.

**Step 6: one metric.** Since Λ_n is simple, for all metrics in a C^∞ neighbourhood there is an eigenfunction near u with nearly the same eigenvalue and with nodal area ≥ c·nT. Choose the next metric inside this neighbourhood, with T → ∞, n_j → ∞ and radii R_j ↑ 3/10. The metrics converge in C^∞, and the limit lies in all neighbourhoods. So one smooth metric has eigenfunctions u_j with H²(Z)/√λ_j > j. ∎

**S⁴×S¹.** Metric tensor and density are chosen independently on S⁴ and turned into a metric by the circle factor, so Step 4 is a two-line formula. In base dimension 4 the corrugation is self-similar: the children satisfy the same quantitative hypotheses as the parent. So log k generations are possible at frequency k, at the price of factors k^{δ(j+1)} in the derivatives, and ∫|∇h_k| ≥ ck^γ.

## 6. The proof for n = 2 in our own words

Use isothermal coordinates: Δu+k²pu = 0. For a square Q of side s and centre x_Q, a tilt b ∈ R² and R = 1000 put E(Q,b) = log(‖e^{−kb·x}u‖_{L²(D_{Rs}(x_Q))}/‖e^{−kb·x}u‖_{L²(D_s(x_Q))}), m = E/(ks), N(Q) = m(Q,0). So N is the mean slope of (1/k)log|u| at scale s. *Goal:* the average of N over squares with ks ≈ ε is O(1).

1. **Limits are subharmonic.** Let u_j be solutions with excess S_j → ∞ after a tilt B_j = kb_j (unit scale), and let K_j = o(S_j+|B_j|). The measures e^{−2B_j·x}|u_j|²dx have a limit profile V on the scale e^{2S_j·}. If a smooth χ with Δχ < 0 touched V from above, the weight −B_j·x−S_jχ would satisfy a Carleman estimate: on the characteristic set ∇v is orthogonal to the gradient a of the weight, and **in the plane** the commutator is 4|a|²·trace of the Hessian > 0. This contradicts the touching. So V is subharmonic, for any ratio |B_j|/S_j.
2. **Affine improvement.** A subharmonic V on D_R with V ≤ 0 and sup_{D₁}V ≥ −1 is harmonic plus a logarithmic potential of bounded mass. Cut the unit square into ρ^{−2} squares and subtract an affine function on each. The mean remaining oscillation is ≤ Cρ²(1+|log ρ|), much less than ρ, and the mean slope is ≤ C. By compactness: if E(Q,b) ≤ S with S and S+|kb| large compared with 1 and K, the children have tilts b_q with mean |b_q−b| ≤ C₁S/K and mean m(q,b_q) ≤ S/(2K).
3. **Descent.** While N > L or |b| > L this can be repeated. The expected sum of all m_i and of all changes of the tilt along a random path is ≤ C(m₀+1), for any stopping rule.
4. **Steepness is stable.** If |b| is large and m(Q,b) ≤ σ|b|, then with probability ≥ 1/2 the whole path below Q has N > L.
5. **Excursions.** An excursion starts when N exceeds H and ends when N ≤ L. At an entry N ≤ C(H). Blow-up at an entry gives a non-constant V. Near a point where ∇V = c ≠ 0 the profile is almost affine at small scale, so by step 4 a fixed proportion of a nearby region stays steep to the end and contains at most m+1 further entries.
6. **Packing.** These regions may lie outside the entry squares. Still Σ|entry squares| ≤ C|Q₀|: choose disjoint dilates at every nesting rank; the rank of Q differs from the number of entries above a witness point only if Q lies close to the boundary of a larger entry, and such collars have summable area.
7. **Mean growth.** Paths outside excursions have N ≤ H at the end. For the others apply step 3 from the last entry with b = 0: the mean of N is ≤ C on that entry. Sum with step 6.
8. **Length.** By [RF], Theorem 2.1.1, a square of side s ≈ ε/k contains nodal length ≤ Cs(1+E(Q,0)). Sum: s^{−2}·s·O(1) = O(k). ∎

## 7. Attacks

1. *Smoothness of the metric at accumulation points.* Perturbations do not shrink to a point. All stages act in the same region, and smoothness follows from convergence of Σ‖g_j−g_{j−1}‖_{C^k} for every k, since at stage j the change is small in C^{r_j} with r_j → ∞. No bad point.
2. *One metric for the whole sequence.* Yes. Frequencies are chosen after the tolerances of all earlier stages; the constants of stage j may be arbitrarily bad, and this is harmless.
3. *Exactness.* The equation holds exactly at each stage (identity, not approximation), and in the limit by simplicity and min–max, not by quasimodes.
4. *Stability of the nodal set.* No transversality is needed. The lower bound comes from strict sign changes on open sets of segments (or on finitely many pairs of discs), and this persists under C⁰-small changes.
5. *Analytic metrics (Donnelly–Fefferman).* The metrics on S³ are round on the open set r > 3/10. If such a metric were real-analytic, it would have constant curvature 1 everywhere, hence be round, and the bound would hold. So the examples are necessarily non-analytic.
6. *Gevrey and Denjoy–Carleman metrics (Hezari; Li).* The corrections at stage j have size n_j^{−P_j} only and vary on scales 1/n_j or finer. In a Gevrey class G^s the part of a function at frequency n is at most exp(−cn^{1/s}). So the constructions give no control in any Gevrey class, and there is no conflict with the bounds λ^{s/2}, λ^{p_s/2} for G^s.
7. *Logunov; Logunov–Malinnikova.* Compatible with the bound λ^{α(n)}, α(n) > 1/2: [C34] claims no rate, and the power excess in [C5] is tiny (the construction uses δ = 10^{−6}). The results of Logunov–Malinnikova for n = 2 (upper bound λ^{3/4−β}) and n = 3 (a lower bound) are not touched.
8. *Doubling index ≤ C√λ.* It says osc h ≤ C and holds in the examples. Local doubling at x at the scale 1/k is ≈ |∇h(x)|; its mean ∫|∇h| is what grows. Between scales it decays as it should: at scale ℓ = ν²S the product (slope × scale) is ν²√(1+a²f²) times that of the parent.
9. *Why dimension 2 is different (our check, independent of [S]).* With p = ∇h one has div(Qp/|p|) = (Q/|p|)·[ (|p|/Q)²h_{nn} + tr(Hess h on p^⊥) ]. In the plane p^⊥ has one direction, so (J) says div(Qp/|p|) ≥ 0. Test with χ²(h−min h): ∫χ²|p|² ≤ ∫χ²Q|p| ≤ 2 osc(h)∫χQ|∇χ|, hence ∫χ²|∇h|² ≤ C(osc h, χ) (isolated critical points contribute nothing since |Qp/|p|| = Q is bounded). So in the plane no envelope with bounded oscillation has a large gradient integral. For n ≥ 3, (J) asks for one direction only, not for the trace, and this bound disappears.
10. *An exact example of the gain (our check, independent of [C34], [C5]).* In R³ take u = e^{ksz}J_m(κr)cos mθ, κ² = k²(1+s²): Δu+k²u = 0. For r < r₀ = m/κ there are no zeros of J_m, and the nodal set consists of 2m half-planes: area density 2κ/π. The plane wave e^{ksz}cos κx, with the same envelope on r = r₀, has density κ/π. So a cylinder can be refilled with twice the nodal area, for every slope s. Heuristically, the wave inside is again locally a tilted plane wave with larger slope, and in dimension 3 smaller cylinders can be placed in it. In dimension 2 (s = 0, no z) there is no room for the next generation. For analytic metrics unlimited repetition is impossible (Donnelly–Fefferman); the manuscripts achieve it with smooth changes of the metric of size n^{−P}.
11. *Where the proof of [S] breaks for n ≥ 3.* In Lemma 2.3 the energy orthogonal to a may concentrate in one direction e with H(e,e) < 0. The counterexamples show that this is a real obstruction. (Isothermal coordinates, the logarithmic potential and the length theorem of [RF] are two-dimensional too.)
12. *[S] with |B| ≫ S and K ≫ S.* Formal expansion: the oscillating factor satisfies ∂̄ψ ≈ −K²p/(4S|B|)+…, so Re ψ is harmonic up to K²|∇p|/(S|B|). This is exactly the quantity assumed to be small; the constant part of p only gives an affine term.
13. *Examples.* Highest-weight harmonics have |∇h| ≈ 1/r near the poles: unbounded, with bounded mean. This agrees with [S], where only the mean is bounded.

## 8. Gaps, repairs, weakest points

**No gap was found, and no repair is needed.** Not checked: the historical remarks in the introductions. External facts used: isothermal coordinates, Aronszajn's unique continuation theorem, elliptic regularity, min–max, Sobolev algebra (all standard, hypotheses satisfied), and for n = 2 Theorem 2.1.1 of [RF], which I compared with its source but whose proof I did not re-derive (refereed).

Places where a second reader should look first:
- [C34]: Lemma 2.5 (the zones where χ or f′ vanishes); Lemma 3.4 (exponent B independent of the accuracy order); Lemma 4.3 and Prop. 4.4 (determinant relation in dimension 3, annulus).
- [C5]: Lemma 3.2 (uniformity in ν; the same preparation constants for children); Prop. 4.3 (exponents independent of M).
- [S]: Lemma 2.3 (unbounded tilt); Prop. 3.4 (order of the constants A, C₁, C₀); Prop. 5.3 (order m, then j); Lemma 5.4.

The shortest complete route to "false for every n ≥ 3" is Sections 2–6 of [C34] plus products.

## 9. Numerical tests (scripts kept outside the repository)

| Test | Result |
|---|---|
| N1. [C5], Lemma 3.2, flat R⁴, random points, cutoff edges, well edges; parent with two good directions (+0.2) and one bad (−1); slopes 0.1, 1, 100 | The minimum of max_v J, in units of slope/scale, tends to the inherited margin (0.1995, 0.175, 0.15) at ν = 0.003. It is negative for ν ≥ 0.03 at slopes 1 and 100, so the smallness of ν is really used. |
| N2. [C34], Lemmas 2.4, 2.5, explicit first integrals | Margin 0.600 of the parent: 0.5997 after preparation (N = 1000), where the core changes from −0.600 to +0.600 for the worst direction; 0.59–0.60 after corrugation (N = 3000, δ ≤ 0.1). |
| N3. [C34], Lemma 3.2 on the round S³ with the true metric, n up to 25600 | Localization Re S−φ−n^{−1/2}\|x\| ≤ −0.38\|x\|². Weighted residual decays at least as fast as predicted (observed exponents about −2.0 for J = 1, K = 6; about −3.7 for J = 2, K = 8 before rounding errors dominate). |
| N4. All exact identities of [C34], Section 4 and Section 10, and of [C5], Lemma 5.3 and the warped circle, random data, curved background | Exact (rational arithmetic) or 10^{−14}. |
| N5. Phase Hessian lemma, about 9000 random matrices, 60 digits; least singular values of the jet matrices | No violation; σ_min = 0.61·k^{−3/4} ([C5]) and 0.26·n^{−1/2} ([C34]). |
| N6. Commutator identity of [S], Lemma 2.3 | Both sides agree to 10 digits. |
| N7. [S], Lemma 3.3, random atomic measure (R = 4, A = 45…360) | mean excess/(ρ²(1+\|log ρ\|)) stays between 16 and 20. |
| N8. Items 9 and 10 of Section 7 | Identity symbolic; the density ratio is 2.000 for s = 0, 1, 3, 10. |

## 10. Provenance and reception

- Manuscripts without named human authors; automated assistance disclosed; unrefereed; one version each; no withdrawal and no correction found (21 December 2026).
- G. Xie, C. Zhang, arXiv:2610.28391v2 (1 November 2026), use the counterexamples as established: "For d ≥ 4, by taking products with an interval and flat tori, the smooth Laplace counterexamples in [34] rule out both conjectured linear upper bounds". They also cite [S]. They do not say that they checked the proofs.
- H. Liu, L. Tian, X. Yang, arXiv:2611.21193 (16 November 2026), write that "smooth counterexamples to the upper bound on S³ and S²×T²" were "reported".
- Searches (arXiv listings on nodal sets from October to December 2026, general web searches): no published objection and no public confirmation by a specialist. Proof-assistant formalizations are reported; they play no role in this check.

## 11. Comparison with the earlier project notes

The sweep note (`sweep2_C2.md`) lists N086 as CLAIMED because no human check of the proofs was known; it did not examine the proofs. This report supplies the first line-by-line check. There is no difference on facts. New here: the reading of all proofs, items 9 and 10 of Section 7, the derivation of the covering conjecture, and the citation arXiv:2611.21193.

## 12. Proposed text for the sheet (after a positive second check)

> **Literature status:** SOLVED (preprints): true for n = 2, false for every n ≥ 3.
>
> *Solution (2026).* **Surfaces: true.** On every closed C^∞ surface H¹(Z_u) ≤ C(M,g)√λ for all eigenfunctions [S26, Theorem 1.1]. The proof bounds the mean doubling exponent at scale λ^{−1/2} [S26, Theorem 5.5], so B₁(λ) = O_g(1), and the covering conjecture of [LM19, §3.5] holds too. **Dimension n ≥ 3: false.** Every C^∞ neighbourhood of the round metric on S³ contains a metric with eigenfunctions u_j, λ_j → ∞, H²(Z_{u_j})/√λ_j → ∞ [CE26, Theorem 1.1]; products give all n ≥ 3. On S⁴×S¹ there is a metric with H⁴(Z_{u_j}) ≥ λ_j^{1/2+ε₀} along a sequence, ε₀ > 0 [PL26, Theorem 1.1]. Preprints of 6 October 2026 without named human authors, unrefereed; proof checked independently twice by this project; automated assistance disclosed by the authors. Open: the optimal upper bound for smooth metrics when n ≥ 3 (known: a power of λ [Log18a]), and whether a power excess occurs for n = 3, 4.

Bibliography:
- [S26] *Sharp nodal length on smooth surfaces*, manuscript without named human authors, 6 October 2026, DOI 10.83295/hjra-nn68.
- [CE26] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, manuscript without named human authors, 6 October 2026, DOI 10.83295/duty-da3s.
- [PL26] *Power-law violations of Yau's nodal upper bound*, manuscript without named human authors, 6 October 2026, DOI 10.83295/pfjx-26d3.

If this text is adopted, the item "Claimed solution (why UNCLEAR)" and the three corresponding bibliography entries of the present sheet should be replaced by it. The items "Previous results" and "Most recent confirmation of openness" then describe the state before October 2026.
