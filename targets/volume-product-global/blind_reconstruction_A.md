Curated by Paata Ivanisvili

# Blind reconstruction A: the fifth Busemann–Petty problem in high dimensions, and the volume product of intersection bodies

**State of this file: FINAL, 22 December 2026, 12:01 PT** (first version with the complete proofs: 11:43 PT; since then no argument changed; added: the idea, Sections 7 and 8, small corrections of wording). Statements: `blind_statements_A.md`, md5 94b186d535f207cf6142cfe07d3f7a0c.

| statement | verdict | level | where |
|---|---|---|---|
| **Theorem 1** (h_K·A_K constant, n ≥ n₀ ⇒ K is an ellipsoid) | **VALID**, complete proof | 1 | Section 5 |
| **Theorem 2** (volume product of IK) | **VALID**, complete proof, with the better error C(log n)²/n | 1 | Section 4 |

*Corrections to the statements:* none is needed. The proof gives (log n)² in place of (log n)⁴ in Theorem 2. More exactly the error is CΛ²/n, where Λ is the largest Poincaré constant of isotropic log-concave measures on ℝⁿ, and Theorem 1 needs only Λ = o(n^{1/14}).

**The idea in one paragraph.** Put K in isotropic position. The function f(u) = |K∩u^⊥|/|K| is a smoothing of a power of the radial function of K; its harmonics of degree k are damped by a factor of the order n^{−k/2}. With the bound of Klartag for the Poincaré constant one gets ⟨(Δf)²⟩ ≤ C(log n)²/n on the sphere (Section 2). For a convex body L with a = log ρ_L such a bound controls both the volume product and ⟨log h_L−log ρ_L⟩, with constants that do not depend on n (Section 3): one transports the measure of the sphere by the normal map of L, uses Jensen's inequality, and the terms of order n|∇a|² cancel. This is Theorem 2. If h_KA_K is constant, then IK is a dilate of K°, so e = ⟨log h_K−log ρ_K⟩ is the same number for K and for IK. The Blaschke–Santaló inequality bounds the oscillation of ρ_K^n by ne; the smoothing gives back ⟨(Δf)²⟩ ≤ o(1)·e, and Section 3 gives e ≤ C⟨(Δf)²⟩. So e = 0 (Section 5).

## 0. What was read, and what I knew before

Read for this task: `RULES_BLIND2.md` and `blind_statements_A.md`; nothing else. The hints file was not opened. The proofs were found between 11:28 and 11:41 PT.

*Disclosure.* Earlier today (10:23–10:57 PT) I was the hostile auditor of the file `constructor_A2.md` in `targets/volume-product-intersection-body`, a folder that is on the forbidden list of this task; I also saw the first lines of `constructor_A.md` there and the sheets N112 and N113. I did not open that folder again. From that audit I knew: the notation φ = log ρ_K, ψ = log h_K and the quantity ⟨ψ−φ⟩; that (n−1)R has the eigenvalues −1, 3/(n+1), … on harmonics of degree 2, 4, …; and that the inequality |IK||(IK)°| ≥ |K||K°| holds near ellipsoids for fixed n, by a compactness argument with constants like 7^{−n}. That argument says nothing about large n. Apart from elementary facts (|∇log ρ_K| = tan α as in 2.1, the polar formulas for |K| and |K°|) none of its steps is used below. The statements of the present file, the use of log-concave measures, the Jacobian inequality of Section 3 and the closing argument of Section 5 were not in the material that I had seen.

## 1. Conventions and tools

C, c > 0 are absolute constants, which may change from line to line; C_q depends on q only. n is larger than an absolute constant. σ is the rotation-invariant probability measure on S, ⟨w⟩ = ∫_S w dσ, ‖w‖₂² = ⟨w²⟩. ∇, ∇², Δ are the gradient, Hessian and Laplacian of S, ‖·‖ of a matrix or tensor is the Hilbert–Schmidt norm. All functions on S are even unless stated otherwise.

**1.1 Harmonics.** w_k is the projection of w to the spherical harmonics H_k of degree k, −Δw_k = μ_kw_k, μ_k = k(k+n−2). R is the spherical Radon transform with R1 = 1. By the Funk–Hecke formula Rw_k = λ_kw_k, λ_k = (−1)^{k/2}(k−1)!!/((n−1)(n+1)⋯(n+k−3)) for even k. So |μ₂λ₂| = 2n/(n−1) ≤ 3, and

(1.1) |μ_kλ_k| ≤ |μ₄λ₄| = 12(n+2)/(n²−1) ≤ 20/n for even k ≥ 4, n ≥ 7,

because |μ_{k+2}λ_{k+2}|/|μ_kλ_k| = ((k+2)(k+1)/k)·((k+n)/((k+n−2)(k+n−1))) ≤ (k+3.5)/(k+n−3) < 1.

For w ∈ H²(S) Bochner's formula on S (Ricci curvature n−2) gives

(1.2) ⟨(Δw)²⟩ = ⟨‖∇²w‖²⟩ + (n−2)⟨|∇w|²⟩,

and for even w, since μ_k ≥ 2n for k ≥ 2,

(1.3) ⟨|∇w|²⟩ ≤ ⟨(Δw)²⟩/(2n), ⟨(w−⟨w⟩)²⟩ ≤ ⟨(Δw)²⟩/(4n²).

**1.2 The kernel of Δ²R².** Let P_k be the Legendre polynomial of dimension n (P_k(1) = 1), N_k = dim H_k, ϖ the law of ⟨θ,e⟩ under σ; its density is proportional to (1−t²)^{(n−3)/2}. R² has the kernel c'(1−t²)^{−1/2}, t = ⟨θ,θ'⟩, c' = (∫(1−t²)^{−1/2}dϖ)^{−1} ≤ 1: if u is uniform in S∩θ^⊥ and θ' uniform in S∩u^⊥, then t has a density proportional to (1−t²)^{(n−4)/2}. With q = 1−t² one has Δq^{−s} = 2s(n−2−2s)q^{−s} − 2s(n−3−2s)q^{−s−1}. So Δ²R² has for n ≥ 8 the integrable kernel

𝒦(t) = c'[(n−3)²q^{−1/2} − (n−4)(4n−18)q^{−3/2} + 3(n−4)(n−6)q^{−5/2}]

(the singularities at t = ±1 are of the order −5 in the distance and do not contribute to the distributional derivatives). For even m let 𝒦_m = 𝒦 − Σ_{k<m, k even}μ_k²λ_k²N_kP_k. Then for bounded functions w, w' on S

(1.4) Σ_{k≥m}μ_k²λ_k²⟨w_kw'_k⟩ = ∬w(θ)w'(θ')𝒦_m(⟨θ,θ'⟩)dσdσ.

**Lemma 1.** For m = 6, 8 and n large, |𝒦_m(t)| ≤ C n^{2−m/2}(1+(√n|t|)^m)(1−t²)^{−5/2}.

*Proof.* Taylor's formula gives q^{−s} = (polynomial of degree ≤ m−2 in t) + O(|t|^mq^{−s}). So 𝒦_m = π + r, π an even polynomial of degree ≤ m−2, |r| ≤ C n²|t|^mq^{−5/2}. As ∫𝒦P_kdϖ = μ_k²λ_k² and ∫P_k²dϖ = 1/N_k, 𝒦_m is orthogonal in L²(ϖ) to all polynomials of degree < m. Hence ‖π‖² = −(π,r) in L²(ϖ) and ‖π‖ ≤ ‖r‖ ≤ C n²·n^{−m/2}. The law of √n t under ϖ tends to the standard Gaussian law, so on polynomials in √n t of degree ≤ m−2 the L²(ϖ) norm is equivalent, uniformly in n, to the norm of the coefficients. So |π(t)| ≤ C n^{2−m/2}(1+(√n|t|)^{m−2}). ∎

**1.3 Isotropic bodies.** Both theorems are invariant under K ↦ TK, T ∈ GL(n), since I(TK) = |det T|T^{−T}IK and h_{TK}(u)A_{TK}(u) at the normal T^{−T}u/|T^{−T}u| is |det T| times the value of h_KA_K at u. So let K be *isotropic*: the random vector X, uniform in K, has the covariance matrix I. X' is an independent copy, θ = X/|X|, θ' = X'/|X'|, t = ⟨θ,θ'⟩. Expectation and L^q norms with respect to X, X' are denoted by E and ‖·‖_{L^q}. Facts that are used:

* **(P)** Var F(X) ≤ ΛE|∇F(X)|², 1 ≤ Λ ≤ C log n (B. Klartag, *Logarithmic bounds for isoperimetry and slices of convex sets*, Ars Inveniendi Analytica 2023, Paper 4, Theorem 1.2 with (1.4); F linear shows Λ ≥ 1).
* **(CW)** ‖p(X)‖_{L^q} ≤ C_{d,q}‖p(X)‖_{L²} for polynomials p of degree ≤ d (Carbery–Wright).
* **(D)** A marginal of X in a subspace of fixed dimension d has a density ≤ C_d; for d = 1 the density at 0 of ⟨X,u⟩, u ∈ S, is between two absolute constants c₁, c₂ > 0 (it is symmetric, log-concave and has variance 1).
* **(N)** E|X|^{−j} ≤ C_jn^{−j/2} for n ≥ n(j). *Proof:* split ⌊n/(j+1)⌋(j+1) coordinates into blocks of length j+1, with projections P_i. By convexity of s ↦ s^{−j/2}, |X|^{−j} ≤ (C_j/n)^{j/2} times the average of |P_iX|^{−j}, and E|P_iX|^{−j} ≤ C_j by (D). The same holds for the projection of X to a hyperplane.
* **(M)** ‖|X|²−n‖_{L^q} ≤ C_q(Λn)^{1/2}, by (P) (Var|X|² ≤ 4Λn) and (CW). With s = |X|²/n and |s^{−i/2}−1| ≤ C_i|s−1|(1+s^{−i/2−1}), |log s| ≤ |s−1|(1+1/s) and (N) this gives ‖|X|^{−i}−n^{−i/2}‖_{L^q} ≤ C_{i,q}Λ^{1/2}n^{−(i+1)/2} and ‖log(|X|²/n)‖_{L^q} ≤ C_q(Λ/n)^{1/2}.
* **(T)** E[(√n|t|)^q(1−t²)^{−j}] ≤ C_{q,j}. *Proof:* given X', ⟨X,X'⟩ is a one-dimensional log-concave variable of variance |X'|², so E|⟨X,X'⟩|^q ≤ C_qn^{q/2}; and 1−t² = |QX|²/|X|², Q the projection to X'^⊥. Use (N) for |X|, |X'|, |QX| and Hölder's inequality. In the same way E[|X|^{−i}|X'|^{−i}(√n|t|)^q(1−t²)^{−j}] ≤ C n^{−i}.

**Lemma 2.** Let k ∈ {2,4,6}, let T be a symmetric traceless k-tensor on ℝⁿ and p(x) = T(x,…,x). Then
(a) E p(X)² ≤ CΛ‖T‖² (k = 2), ≤ C nΛ²‖T‖² (k = 4), ≤ C n²Λ³‖T‖² (k = 6);
(b) ⟨p²⟩ = k!‖T‖²/(n(n+2)⋯(n+2k−2)).

*Proof.* (b) For a standard Gaussian vector G, E p(G)² = k!‖T‖², because T is traceless, and E p(G)² = E|G|^{2k}⟨p²⟩. (a) Let T(x^r,·) be the (k−r)-tensor obtained by inserting x in r places, and V_r(T) = E‖T(X^r,·)‖². The gradient of x ↦ T(x^r,·) is r T(x^{r−1},·,·); so by (P), applied to every component, V_r ≤ ‖E T(X^r,·)‖² + r²ΛV_{r−1}, and V₁ = ‖T‖². E T(X²,·) = 0, since T is traceless and Cov X = I. The expectations for odd r vanish, since X and −X have the same law. So V₂ ≤ 4Λ‖T‖², V₃ ≤ 36Λ²‖T‖². For a (k−4)-tensor U with ‖U‖ = 1 let T^U be the contraction of T with U in the last k−4 places, a symmetric traceless 4-tensor with ‖T^U‖ ≤ ‖T‖. Then

|⟨E T(X⁴,·),U⟩| = |E⟨X,T^U(X³,·)⟩| ≤ (E|X|²)^{1/2}V₃(T^U)^{1/2} ≤ 6n^{1/2}Λ‖T‖.

So V₄ ≤ 36nΛ²‖T‖² + 16Λ·36Λ²‖T‖² ≤ C nΛ²‖T‖², V₅ ≤ 25ΛV₄ ≤ C nΛ³‖T‖², and for k = 6, |E T(X⁶)| = |E⟨X,T(X⁵,·)⟩| ≤ n^{1/2}V₅^{1/2}, hence V₆ ≤ nV₅ + 36ΛV₅ ≤ C n²Λ³‖T‖². ∎

Every Y ∈ H_k is the restriction of such a p; if ‖Y‖₂ = 1, then ‖T‖ ≤ C n^{k/2} by (b).

## 2. The section function of an isotropic body

Let f(u) = |K∩u^⊥|/|K|, the density of ⟨X,u⟩ at 0, and let L be the star body with ρ_L = f. L is a dilate of IK, so it is convex; by (D), c₁B ⊂ L ⊂ c₂B.

**2.1.** *|∇f| ≤ C almost everywhere.* At a point v of differentiability let u be the normal of L at f(v)v. The angle α between u and v satisfies cos α = h_L(u)/f(v) ≥ c₁/c₂, and |∇log f(v)| = tan α.

**2.2.** Let g = ρ_K^{n−1}/⟨ρ_K^{n−1}⟩. Integration in polar coordinates gives E[|X|^{−1}w(θ)] = E|X|^{−1}·⟨gw⟩ for w on S, and f = γRg with γ = ⟨f⟩ ∈ [c₁,c₂]. So f_k = γλ_kg_k. For fixed K the function g is bounded; by (1.1) f ∈ H²(S), and then log f ∈ H²(S). As (E|X|^{−1})^{−1} ≤ (E|X|²)^{1/2} = n^{1/2},

(2.1) ‖g_k‖₂ = sup{⟨gY⟩ : Y ∈ H_k, ‖Y‖₂ = 1} ≤ n^{1/2}sup_Y|E[|X|^{−1}Y(θ)]|.

**Proposition 1.** ‖Δf₂‖₂² + ‖Δf₄‖₂² ≤ CΛ²/n, and Σ_{k≥6}‖Δf_k‖₂² ≤ CΛ³/n².

*Proof.* Let Y = p|_S as in Lemma 2, so |X|^{−1}Y(θ) = |X|^{−k−1}p(X).
k = 2: E p(X) = tr T = 0, so |E|X|^{−3}p(X)| = |E(|X|^{−3}−n^{−3/2})p(X)| ≤ CΛ^{1/2}n^{−2}·(CΛ)^{1/2}·C n by (M) and Lemma 2; ‖g₂‖₂ ≤ CΛn^{−1/2}, and ‖Δf₂‖₂ ≤ 3γ‖g₂‖₂.
k = 4: |E|X|^{−5}p(X)| ≤ C n^{−5/2}·C n^{1/2}Λ·C n² = CΛ; ‖g₄‖₂ ≤ C n^{1/2}Λ, and ‖Δf₄‖₂ ≤ (C/n)‖g₄‖₂.
k = 6: |E|X|^{−7}p(X)| ≤ C n^{−7/2}·C nΛ^{3/2}·C n³; ‖g₆‖₂ ≤ C nΛ^{3/2}, and |μ₆λ₆| ≤ C n^{−2}, so ‖Δf₆‖₂ ≤ CΛ^{3/2}/n.
k ≥ 8: by (1.4) with w = w' = g, Lemma 1 and (T), Σ_{k≥8}‖Δf_k‖₂² = γ²(E|X|^{−1})^{−2}E[|X|^{−1}|X'|^{−1}𝒦₈(t)] ≤ C n·n^{−2}·n^{−1} = C n^{−2}. ∎

## 3. A Jacobian inequality

**Proposition 2.** Let c₁B ⊂ L ⊂ c₂B be an origin-symmetric convex body in ℝⁿ with a = log ρ_L ∈ H²(S). Let b = log h_L, ā = ⟨a⟩, η = ⟨(Δa)²⟩ and Z = |Δa| + ‖∇²a‖ + n^{1/2}|∇a|. There are c₀, C > 0, depending only on c₁, c₂, such that η ≤ c₀ implies
(i) ⟨e^{−n(b−ā)}⟩ ≥ 1−Cη, and hence |L||L°| ≥ (1−Cη)κ_n²;
(ii) 0 ≤ ⟨b−a⟩ ≤ C(η/n + min{η, ⟨min(Z²,Z³)⟩}).

*Proof.* **The normal map.** The gauge of L is convex, so by Alexandrov's theorem a is twice differentiable at almost every v ∈ S; the pointwise Hessian is the weak one, because a ∈ H². Let p = ∇a(v), H = ∇²a(v) and M = H − p⊗p (on the tangent space). The outer unit normal of L at ρ_L(v)v is ν(v) = (v−p)/(1+|p|²)^{1/2}. If e_i is an orthonormal basis of the tangent space, the derivative of the vector field v−∇a(v) in the direction e_i is e_i − He_i + p_iv; so the Jacobian of ν: S → S is

(3.1) J = det(I−M)·(1+|p|²)^{−n/2}, and b(ν(v)) = log⟨ρ_L(v)v,ν(v)⟩ = a(v) − ½log(1+|p|²).

I−M is positive semidefinite, because L is convex. ν is differentiable at almost every point of S and, for almost every u ∈ S, only one point of ∂L has the normal u. So by the area formula ∫_{ν(G)}w dσ = ⟨(w∘ν)J1_G⟩ for measurable G and bounded w.

**The good set.** Let G be the set of v with ‖M‖ ≤ ½, |Δa| ≤ 1, n|p|² ≤ 1. By 2.1 (whose proof applies to L) |p| ≤ C, so ‖M‖² ≤ 2‖H‖²+C|p|², and (1.2), (1.3), Chebyshev's inequality give

(3.2) ⟨‖M‖²⟩ ≤ Cη, σ(S∖G) ≤ Cη, ‖a−ā‖₂ ≤ η^{1/2}/(2n).

On G we have log det(I−M) ≥ −tr M − ‖M‖² and tr M = Δa−|p|² ≤ Δa. As ⟨Δa⟩ = 0, ⟨−Δa·1_G⟩ = ⟨Δa·1_{S∖G}⟩ ≥ −η^{1/2}σ(S∖G)^{1/2}. So, with ⟨w⟩_G = ⟨w1_G⟩/σ(G),

(3.3) ⟨log det(I−M)⟩_G ≥ −Cη, ⟨log J⟩_G ≥ −Cη, log σ(G) ≥ −Cη.

**(i)** Let m be the image under ν of the measure σ restricted to G and divided by σ(G). Its density at u = ν(v) is 1/(σ(G)J(v)). By Jensen's inequality, ⟨e^F⟩ ≥ exp(∫F dm − ∫log(dm/dσ)dm). For F = −n(b−ā) this and (3.1) give

log⟨e^{−n(b−ā)}⟩ ≥ −n⟨a−ā⟩_G + (n/2)⟨log(1+|p|²)⟩_G + log σ(G) + ⟨log J⟩_G = −n⟨a−ā⟩_G + log σ(G) + ⟨log det(I−M)⟩_G.

The terms with log(1+|p|²) cancel. Moreover −n⟨a−ā⟩_G = nσ(G)^{−1}⟨(a−ā)1_{S∖G}⟩ ≥ −2n·η^{1/2}(2n)^{−1}·(Cη)^{1/2} = −Cη. With (3.3) the first claim follows. Finally |L||L°| = κ_n²⟨e^{na}⟩⟨e^{−nb}⟩ = κ_n²⟨e^{n(a−ā)}⟩⟨e^{−n(b−ā)}⟩, and ⟨e^{n(a−ā)}⟩ ≥ 1 by Jensen's inequality.

**(ii)** b ≥ a is clear. Let τ = σ(S∖ν(G)) = 1−⟨J1_G⟩ ≥ 0. As b∘ν ≤ a and |b−ā| ≤ log(c₂/c₁),

⟨b−ā⟩ ≤ ⟨(a−ā)J1_G⟩ + Cτ = ⟨(a−ā)(J−1)1_G⟩ − ⟨(a−ā)1_{S∖G}⟩ + Cτ ≤ ‖a−ā‖₂(‖(J−1)1_G‖₂ + (Cη)^{1/2}) + Cτ.

On G, |log J| ≤ |Δa|+|p|²+‖M‖²+n|p|² ≤ C, so (J−1)² ≤ C(|Δa|²+‖M‖²+n|p|²) and ‖(J−1)1_G‖₂² ≤ Cη. So ⟨b−a⟩ = ⟨b−ā⟩ ≤ Cη/n + Cτ. By Jensen's inequality and (3.3), ⟨J1_G⟩ ≥ σ(G)exp⟨log J⟩_G ≥ 1−Cη; so τ ≤ Cη.

For the other bound of τ we expand. On G we have Z ≤ C, |p| ≤ Z n^{−1/2}, and log det(I−M) = −tr M − ½‖M‖² + O(‖M‖³), log(1+|p|²) = |p|²+O(|p|⁴). With tr M = Δa−|p|² and ‖M‖² = ‖H‖²+O(Z³) this gives log J = −Δa − ½‖H‖² − ½(n−2)|p|² + O(Z³), and so

J = 1 + Q + O(Z³) on G, Q = −Δa + ½[(Δa)² − ‖H‖² − (n−2)|p|²].

By (1.2) ⟨Q⟩ = 0. Hence τ = 1−⟨J1_G⟩ = σ(S∖G) + ⟨Q1_{S∖G}⟩ + O(⟨Z³1_G⟩). Outside G we have Z ≥ c, so σ(S∖G) + ⟨|Q|1_{S∖G}⟩ ≤ C⟨Z²1_{Z≥c}⟩; on G, Z³ ≤ C min(Z²,Z³). So τ ≤ C⟨min(Z²,Z³)⟩. ∎

## 4. Proof of Theorem 2

Let K be isotropic, and f, L as in Section 2, a = log f. Then Δa = f^{−1}Δf − f^{−2}|∇f|², and by 2.1 and (1.3)

(4.1) η = ⟨(Δa)²⟩ ≤ C⟨(Δf)²⟩ + C⟨|∇f|²⟩ ≤ C⟨(Δf)²⟩.

By Proposition 1, η ≤ CΛ²/n ≤ C(log n)²/n, which is smaller than c₀ for large n. Proposition 2(i) and the invariance of the volume product under dilations give

|IK||(IK)°| = |L||L°| ≥ (1−C(log n)²/n)κ_n². ∎

## 5. Proof of Theorem 1

Let h_KA_K be constant, K isotropic, f, L, a, b, ā as before. Let e = ⟨b−a⟩ = ⟨b−ā⟩ ≥ 0 and δ = ne.

**5.1 A first bound: δ ≤ CΛ³n^{−1/2}.** (This holds for every isotropic K.) For a function w put Z(w) = |Δw|+‖∇²w‖+n^{1/2}|∇w|. As |∇f| ≤ C, Z(a) ≤ C Z(f) ≤ C(Z₁+Z₂), Z₁ = Z(f₂+f₄), Z₂ = Z(Σ_{k≥6}f_k). If Z₁ ≥ Z₂, then min(Z(a)²,Z(a)³) ≤ C Z₁³, otherwise it is ≤ C Z₂². So Proposition 2(ii) gives

e ≤ C(η/n + ⟨Z₁³⟩ + ⟨Z₂²⟩).

Here η/n ≤ CΛ²/n², and ⟨Z₂²⟩ ≤ CΛ³/n² by (1.2), (1.3) and Proposition 1. Further ⟨Z₁⁴⟩^{1/2} ≤ C(‖Δf₂‖₂²+‖Δf₄‖₂²) ≤ CΛ²/n. *Proof:* a homogeneous polynomial P of degree d satisfies ⟨P⁴⟩ ≤ 9^d⟨P²⟩², by Gaussian hypercontractivity and E|G|^{4d} ≥ (E|G|^{2d})²; hence ⟨(ΣP_i²)²⟩^{1/2} ≤ Σ⟨P_i⁴⟩^{1/2} ≤ 3^dΣ⟨P_i²⟩ for finitely many P_i of degree d. Let Y ∈ H_k, k ∈ {2,4}, let F be its harmonic homogeneous extension and D the gradient of ℝⁿ. On S, |∇Y| ≤ |DF| and ‖∇²Y‖ ≤ ‖D²F‖ + k n^{1/2}|F|, and by Lemma 2(b), ⟨|DF|²⟩ = k(n+2k−2)⟨Y²⟩ and ⟨‖D²F‖²⟩ = k(k−1)(n+2k−2)(n+2k−4)⟨Y²⟩. So ⟨Z(Y)⁴⟩^{1/2} ≤ C n²⟨Y²⟩ ≤ C⟨(ΔY)²⟩. Therefore ⟨Z₁³⟩ ≤ ⟨Z₁⁴⟩^{3/4} ≤ CΛ³n^{−3/2}, and e ≤ CΛ³n^{−3/2}.

**5.2 The equation.** h_Kf is a constant κ'. So ρ_L = f = κ'/h_K = κ'ρ_{K°}, that is L = κ'K°, and h_L = κ'/ρ_K. Put ξ = n(ā−b). Then

(5.1) ρ_K = r e^{ξ/n} with r = κ'e^{−ā}, h_K = κ'e^{−a}, ⟨ξ⟩ = −δ, |ξ| ≤ C n.

By the Blaschke–Santaló inequality for K, 1 ≥ |K||K°|/κ_n² = ⟨ρ_K^n⟩⟨h_K^{−n}⟩ = ⟨e^ξ⟩⟨e^{n(a−ā)}⟩ ≥ ⟨e^ξ⟩. With Φ(x) = e^x−1−x ≥ 0 this says

(5.2) ⟨Φ(ξ)⟩ ≤ δ.

Since Φ(x) ≥ c min(x²,|x|) for x ≤ 1 and Φ(x) ≥ c e^x for x ≥ 1,

(5.3) σ{|ξ| > 1} ≤ Cδ, ⟨min(ξ²,1)1_{ξ≤1}⟩ ≤ Cδ, ⟨e^ξ1_{ξ>1}⟩ ≤ Cδ.

The direction θ of X has the density e^ξ/⟨e^ξ⟩ with respect to σ, and 1 ≥ ⟨e^ξ⟩ ≥ 1−δ ≥ ½. So P(ξ(θ) > 1) ≤ Cδ.

**5.3 The size of ξ(θ).** ‖ξ(θ)‖_{L^q} ≤ C_q(Λn)^{1/2}. *Proof.* |X| = ρ_K(θ)U^{1/n}, U uniform in (0,1) and independent of θ. So log ρ_K(θ) = log|X| + n^{−1}log(1/U), and ‖log ρ_K(θ) − ½log n‖_{L^q} ≤ C_q(Λ/n)^{1/2} by (M). It remains to see that |log r − ½log n| ≤ C(Λ/n)^{1/2}. By (5.3) P(|ξ(θ)| ≤ 1) ≥ e^{−1}(1−Cδ) ≥ ¼, and on this event |log ρ_K(θ)−log r| ≤ 1/n; the event |log ρ_K(θ)−½log n| ≤ C(Λ/n)^{1/2} has probability > ¾ if C is large. So both occur for some θ. ∎

**5.4 Estimate of η by δ.** We have g = e^{sξ}/⟨e^{sξ}⟩, s = (n−1)/n, and ⟨e^{sξ}⟩ ≥ 1−δ ≥ ½. By (4.1) and f_k = γλ_kg_k,

η ≤ CΣ_{k≥2}μ_k²λ_k²‖(e^{sξ})_k‖₂².

*Degrees k ≥ 4.* Write e^{sξ} = 1+w₁+w₂, w₁ = (e^{sξ}−1)1_{ξ≤1}, w₂ = (e^{sξ}−1)1_{ξ>1}. By (5.3) ‖w₁‖₂² ≤ Cδ, so by (1.1) w₁ contributes at most Cδ/n². Further 0 ≤ w₂ ≤ e^ξ1_{ξ>1}. Let Y = p|_S ∈ H₄, ‖Y‖₂ = 1. By (N), (CW) and Lemma 2, ‖Y(θ)‖_{L⁴} ≤ ‖|X|^{−4}‖_{L⁸}‖p(X)‖_{L⁸} ≤ C n^{−2}·C n^{1/2}Λ·n² = C n^{1/2}Λ, and

⟨w₂Y⟩ ≤ E[|Y(θ)|1_{ξ(θ)>1}] ≤ ‖Y(θ)‖_{L⁴}(Cδ)^{3/4} ≤ C n^{1/2}Λδ^{3/4}.

So the degree 4 of w₂ contributes at most (C/n²)·nΛ²δ^{3/2}. By (1.4), Lemma 1 for m = 6 and (T), the degrees k ≥ 6 of w₂ contribute

∬w₂(θ)w₂(θ')𝒦₆(⟨θ,θ'⟩)dσdσ ≤ E[|𝒦₆(t)|1_{ξ(θ)>1}1_{ξ(θ')>1}] ≤ ‖𝒦₆(t)‖_{L⁴}(Cδ)^{3/2} ≤ (C/n)δ^{3/2}.

*Degree k = 2.* Let Y = p|_S ∈ H₂, ‖Y‖₂ = 1. K is isotropic, so 0 = E p(X) = E|X|²Y(θ), which is a multiple of ⟨ρ_K^{n+2}Y⟩; hence ⟨e^{(n+2)ξ/n}Y⟩ = 0 and ⟨e^{sξ}Y⟩ = ⟨e^{sξ}(1−e^{3ξ/n})Y⟩. As |ξ| ≤ C n, |1−e^{3ξ/n}| ≤ C|ξ|/n. On {ξ ≤ 1}, e^{sξ}|ξ| ≤ C min(|ξ|,1); this part is at most (C/n)δ^{1/2}. On {ξ > 1} we use ‖Y(θ)‖_{L⁸} ≤ ‖|X|^{−2}‖_{L^{16}}‖p(X)‖_{L^{16}} ≤ C n^{−1}·CΛ^{1/2}n = CΛ^{1/2} and 5.3: this part is at most

(C/n)E[|ξ(θ)||Y(θ)|1_{ξ(θ)>1}] ≤ (C/n)(Λn)^{1/2}Λ^{1/2}(Cδ)^{3/4} = CΛn^{−1/2}δ^{3/4}.

Since |μ₂λ₂| ≤ 3, the degree 2 contributes at most C(δ/n² + Λ²δ^{3/2}/n). Altogether, by 5.1,

(5.4) η ≤ C(δ/n² + Λ²δ^{3/2}/n) ≤ C(δ/n)(n^{−1} + Λ^{7/2}n^{−1/4}).

**5.5 Conclusion.** Proposition 2(ii) gives δ/n = e ≤ Cη. With (5.4), δ ≤ Cδ(n^{−1}+Λ^{7/2}n^{−1/4}). As Λ ≤ C log n, the factor of δ on the right is smaller than 1 for n ≥ n₀. So δ = 0, by (5.2) ξ = 0 almost everywhere, and ρ_K is constant. The isotropic body K is a ball; so the original body is an ellipsoid. ∎

## 6. Where the hypotheses enter

* *Convexity of K:* (P), (CW), (D) for X; the Blaschke–Santaló inequality; convexity of IK in Proposition 2.
* *Large n:* the contraction of the degree 4 (|μ₄λ₄| ≤ 20/n), and 5.1. For n = 2 the statement of Theorem 1 is false (Radon curves); there the multipliers of R have absolute value 1 and there is no gain.
* *The equation* is used twice: h_L = κ'/ρ_K turns ⟨b−a⟩ into the quantity that controls ρ_K^n in L¹ by (5.2), and ρ_L = f is a smoothing of ρ_K^{n−1}.
* The logarithm of the dimension enters only through Λ. Theorem 1 follows from Λ ≤ n^{1/14−ε}, for instance from Λ = n^{o(1)}, which was known before the logarithmic bound (Chen 2021, quoted in the paper of Klartag).
* *The order 1/n in Theorem 2 is right up to the power of the logarithm.* For the cube a = const − (3/20)Σu_i⁴ + smaller terms, and the second order term of −log(|IK||(IK)°|/κ_n²) is (n/2)(μ₄−2n)Var a₄ ≈ 0.54/n (formal computation; numerically confirmed in Section 7).

## 7. Tests (evidence only; programs in `code_blind_A/`)

* `check_formulas.py`: the Jacobian (3.1) agrees with finite differences for random functions in dimension 3, 4, 6, 9 (six digits); the formula for 𝒦 (symbolically); ∫𝒦P_kdϖ = μ_k²λ_k² for k = 2, …, 8; the quotient in Lemma 1 stays bounded for n = 20, 50, 100, 200; (1.1).
* `check_prop2.py`: 48 bodies of revolution in dimension 5, 20, 80, 300, up to the boundary of convexity. With D = −log(|L||L°|/κ_n²): D/η ≤ 0.15 and n⟨b−a⟩/η ≤ 1.1, with no growth in n; ⟨J⟩ = 1.
* `check_cube.py`: K a cube, Monte Carlo over directions u in dimension n = 20, 40, 80, 160. n·D = 0.47, 0.51, 0.53, 0.47 (sampling error about 0.07 for n = 160; predicted limit 0.54), and n²⟨b−a⟩ = 0.90, 0.99, 1.00, 1.06 (predicted limit 1.08).

## 8. Literature (searched 11:50–11:54 PT, after the proofs were on file)

Eight arXiv queries (Busemann–Petty problems in high or large dimension, fifth problem, intersection bodies of isotropic bodies and of log-concave measures, volume product in high dimension), two OpenAlex searches (a third one failed), two web searches. No result came from a copy of this repository. *Verdict:* no earlier proof of Theorem 1 or Theorem 2 found; new as far as I can tell. Known are the local theorem (Alfonseca, Nazarov, Ryabogin, Yaskin, Adv. Math. 390 (2021), 107920: for fixed n ≥ 3 ellipsoids are the only solutions in a Banach–Mazur neighbourhood of the ball) and L² estimates near the ball in C² (Zenodo, DOI 10.5281/zenodo.24842078, December 2026, which calls the global problem open). That |K∩u^⊥| is almost constant for most directions u, if K is isotropic, is known in principle (central limit theorem for convex bodies); I found no estimate of its Laplacian and no use for the volume product.
