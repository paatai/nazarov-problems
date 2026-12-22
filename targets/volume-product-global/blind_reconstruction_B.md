Curated by Paata Ivanisvili

# Blind reconstruction B: target `volume-product-global` (fifth Busemann–Petty problem in high dimensions; volume product of intersection bodies)

**Log (Pacific time, 22 December 2026).** 11:27 start. Read: the rules, `blind_statements_A.md` (md5 94b186d535f207cf6142cfe07d3f7a0c) and `blind_hints_A.md` (md5 277d0f44e7b6e21f467b96750b957636); level 2 from the start, as asked. No other file of the target folder and none of the forbidden files was opened. 11:36 proof plan for both theorems complete. 11:37–11:41 numerical checks. 11:44 first complete version of this report. 11:44–11:54 own second reading of all steps (no change of a statement or of a proof; notation and one remark in Section 9 corrected), additional checks, and the literature search (only after the proofs were written; see the disclosure in Section 11).

## 0. Verdicts

| Claim | Verdict | What is proved |
|---|---|---|
| **Theorem 1** | **VALID** | complete proof (Sections 2–8); n₀ absolute; no smoothness of K |
| **Theorem 2** | **VALID** | complete proof (Sections 2–6), with a better power of the logarithm: \|IK\|·\|(IK)°\| ≥ (1−C(log n)²/n)κ_n² |

| Hint | Correct as formulated? | Remark |
|---|---|---|
| 1 (position) | yes | the moment is that of order −1 of \|TX\|; proof of "equivalent to the isotropic position" for n ≥ n₀ in Lemma 1 |
| 2 (kernel) | yes | all Taylor coefficients except the constant one are positive (n ≥ 5). The moment bounds need the position of step 1, and near t = ±1 one needs in addition a crude bound for thin cones |
| 3 (degree 4) | yes, in the position of step 1 | "for every K" must be read as "for every K in the position of step 1": the energy is not invariant under linear maps |
| 4 (energy) | yes | one more ingredient is needed and not mentioned: after the integration by parts a term ∫(ψ−φ)\|ΔG\| is left. I bound it by hypercontractivity (low degrees) and by step 2 (high degrees) |
| 5 (solutions) | yes | no iteration is needed: one inequality for the L¹ distance gives every power of n at once |
| 6 (end) | yes | 𝒮 ≤ Cn^{−3}D and D ≤ Cn𝒮 + (small)·D for D = ∫(r−1)²dσ |

## 1. Setting and tools

**1.1. Notation.** n ≥ n₀, where n₀ is an absolute constant that is increased finitely often. c, C > 0 are absolute constants that may change; C_p, C_B, … depend only on the indices. σ is the uniform probability on S = S^{n−1}, ‖·‖_p the norm of L^p(σ), and all integrals over S without a measure are with respect to σ. ∇ and Δ are the gradient and the Laplacian on S. ℋ_k is the space of spherical harmonics of degree k. For an even continuous f let ℛf(u) be the mean of f over the great subsphere S∩u^⊥. On ℋ_k, k even, ℛ is the multiplication by μ_k with
 (1.1) μ₀ = 1, |μ_k| = ∏_{i=1}^{k/2}(2i−1)/(n+2i−3).

K is an origin-symmetric convex body with the radial function ρ (positive, Lipschitz, even). Put m = ∫ρ^{n−1}, r = ρ^{n−1}/m, G = ℛr. Then r ≥ 0, ∫r = ∫G = 1 and A_K = κ_{n−1}m·G. Let r = Σ_{k even}r_k with r_k ∈ ℋ_k. So G = Σμ_kr_k. The energy, called S in the hints, is written 𝒮 here because S is the sphere:
 (1.2) 𝒮 := ∫|∇G|² = Σ_{k≥2}k(k+n−2)μ_k²‖r_k‖₂².
Let W, W′ be independent random points of S with the density r, and t = ⟨W,W′⟩. If Y is uniform in K, integration in polar coordinates gives for continuous f on S
 (1.3) E f(W) = ∫f r = a^{−1}E[|Y|^{−1}f(Y/|Y|)], a := E|Y|^{−1}.

**1.2. Linear invariance.** Extend A_K to ℝⁿ∖0 by Â_K(u) = |K∩u^⊥|/|u|. For T ∈ GL(n): h_{TK}(u) = h_K(Tᵗu) and Â_{TK}(u) = |det T|Â_K(Tᵗu). So the hypothesis of Theorem 1 passes from K to TK. Also I(TK) = |det T|T^{−ᵗ}(IK), so |IK|·|(IK)°| is invariant. In both theorems we may replace K by TK.

**1.3. Tools.**
- (T1) Borell: for a symmetric log-concave Y and p ≥ 1, E|⟨Y,θ⟩|^p ≤ C_p(E⟨Y,θ⟩²)^{p/2}.
- (T2) An isotropic log-concave density on ℝ^m is at most C_m. A symmetric log-concave density f on ℝ with variance v satisfies c ≤ √v·f(0) ≤ C. Marginals of log-concave measures are log-concave.
- (T3) Klartag, *Logarithmic bounds for isoperimetry and slices of convex sets* (2023), Theorem 1.2 and (1.4): Var g(X) ≤ C log n·E|∇g(X)|² for isotropic log-concave X in ℝⁿ, n ≥ 2, and locally Lipschitz g with E|∇g(X)|² < ∞.
- (T4) Carbery–Wright, Math. Res. Lett. 8 (2001), 233–248, Theorem 1 and its Corollary (stated for the uniform measure on a convex body, which is the case used here): for Y uniform in a convex body and a polynomial Q of degree ≤ k, (E|Q(Y)|^p)^{1/p} ≤ C_{k,p}E|Q(Y)|, p ≥ 1.
- (T5) If P is a sum of spherical harmonics of even degrees ≤ k, k even, and q ≥ 2, then ‖P‖_q ≤ (q−1)^{k/2}‖P‖₂. *Proof.* Multiply the components by powers of |x|²: P is the restriction of a homogeneous polynomial of degree k. Let g be a standard Gaussian vector. Then E|P(g)|^q = E|g|^{kq}·‖P‖_q^q, and Gaussian hypercontractivity gives (E|P(g)|^q)^{1/q} ≤ (q−1)^{k/2}(E|P(g)|²)^{1/2} = (q−1)^{k/2}(E|g|^{2k})^{1/2}‖P‖₂. Since (E|g|^{kq})^{1/q} ≥ (E|g|^{2k})^{1/2}, the claim follows. ∎
- (T6) Funk–Hecke: let dm(t) = const·(1−t²)^{(n−3)/2}dt be the law of ⟨w,w′⟩ under σ⊗σ, and P_k the Legendre polynomial of degree k in dimension n (P_k(1) = 1, |P_k| ≤ 1). If ∫|g|dm < ∞, the operator with the kernel g(⟨w,w′⟩) acts on ℋ_k as the number λ_k(g) = ∫gP_kdm.
- Busemann's theorem, the Brunn–Minkowski theorem and the Blaschke–Santaló inequality.

Only finitely many exponents (absolute numbers) will be used below. So conditions of the form n ≥ n(p) are all contained in n ≥ n₀.

## 2. The position (hint 1)

**Lemma 1.** There is T ∈ GL(n) such that the uniform random point Y of TK satisfies
(i) E|Y|^{−3}Y⊗Y = (a/n)·Id with a = E|Y|^{−1}; equivalently, r₂ = 0 for the body TK;
(ii) c ≤ E⟨Y,θ⟩² ≤ C for all θ ∈ S.

*Proof.* The equivalence in (i) is (1.3) for f(w) = w_iw_j. We may assume that K is isotropic, that is, X uniform in K has the covariance Id. For T ∈ SL(n) let 𝔣(T) = E|TX|^{−1}. Let s₁ ≥ … ≥ s_n > 0 be the singular values of T, Πs_i = 1. In a suitable orthonormal basis (θ_i) the coordinates of Y = TX are Y_i = s_iX_i, where (X_i) is an isotropic log-concave vector.

*A bound for 𝔣.* We claim
 (2.1) 𝔣(T) ≤ (C/s₁)(1+log(s₁/s₂)) ≤ (C/s₁)(1+2log s₁).
Indeed 𝔣(T) ≤ E(s₁²X₁²+s₂²X₂²)^{−1/2}. By (T2) the density of (X₁,X₂) and that of X₁ are bounded by C. The part |X₂| ≥ 1 is at most C∫_{−1}^1(s₁²x²+s₂²)^{−1/2}dx+1/s₁. The part |X₂| < 1, |X₁| ≥ 1 is at most 1/s₁. The part |X₁|,|X₂| < 1 is at most C∫₀¹∫₀¹(s₁²x²+s₂²y²)^{−1/2}dxdy = (C/s₁)∫₀¹arsinh(s₁/(s₂y))dy. As arsinh z ≤ 2+log z for z ≥ 1 and ∫₀¹log(1/y)dy = 1, the first inequality follows. Finally s₂^{n−1} ≥ Π_{i≥2}s_i = 1/s₁, so s₂ ≥ 1/s₁.

*Existence.* 𝔣 is continuous on SL(n), since |TX|^{−1} ≤ ‖T^{−1}‖|X|^{−1}. By (2.1) 𝔣(T) → 0 as s₁ → ∞, and the sets {s₁ ≤ const} in SL(n) are compact. So 𝔣 has a maximum point T. Let Y = TX. For a symmetric matrix A with trace 0 the function τ ↦ 𝔣(e^{τA}T) has the derivative −E|Y|^{−3}⟨AY,Y⟩ at τ = 0 (dominated convergence), and this is 0. So E|Y|^{−3}Y⊗Y is a multiple of Id, and the trace gives (i).

*Bounds.* Let V = E|Y|² = Σs_i².
(α) a = 𝔣(T) ≥ 𝔣(Id) ≥ (E|X|²)^{−1/2} = n^{−1/2}.
(β) a ≤ C(V−s₁²)^{−1/2}. Indeed |Y|² ≥ Σ_{j≤n/2}s_{2j}²(X_{2j−1}²+X_{2j}²) and 2Σ_js_{2j}² ≥ Σ_{i≥2}s_i² = V−s₁². As x ↦ x^{−1/2} is convex, a ≤ (Σs_{2j}²)^{−1/2}·max_jE(X_{2j−1}²+X_{2j}²)^{−1/2}, and the last factor is ≤ C by (T2).
(γ) a/n ≥ c s_i²V^{−3/2} for every i. Indeed P(|Y| > b√V) ≤ b^{−2} for b > 0 and E Y_i⁴ ≤ C s_i⁴, so E[Y_i²; |Y| ≤ b√V] ≥ s_i²(1−C/b) ≥ s_i²/2 for a large absolute b. By (i) a/n = E|Y|^{−3}Y_i² ≥ (b√V)^{−3}s_i²/2.
(δ) s₁² ≤ V/2. Otherwise (γ) gives a/n ≥ c/s₁, and with (2.1) n ≤ C(1+2log s₁). On the other hand (α) and (2.1) give s₁ ≤ C√n(1+2log s₁), so s₁ ≤ Cn. This is a contradiction for n ≥ n₀.
(ε) By (β), (δ) a ≤ CV^{−1/2}, so (α) gives V ≤ Cn, and (γ) gives s_i² ≤ CV/n ≤ C for all i. This is the upper bound in (ii).
(ζ) By the inequality between the means V ≥ n. As s_i² ≤ C, at least cn of the indices satisfy s_i² ≥ ½.
(η) For every integer p ≥ 1 and n ≥ n(p)
 (2.2) E|Y|^{−p} ≤ C_pn^{−p/2}.
Split the indices of (ζ) into L ≥ c_pn blocks J of p+1 elements. Then |Y|² ≥ ½Σ_J|X_J|², and by convexity E|Y|^{−p} ≤ (L/2)^{−p/2}max_JE|X_J|^{−p} ≤ C_pn^{−p/2}, since the density of X_J on ℝ^{p+1} is at most C_p.
(θ) By (i), (2.2) and (T1), a/n = E|Y|^{−3}Y_i² ≤ (E|Y|^{−6})^{1/2}(E Y_i⁴)^{1/2} ≤ Cn^{−3/2}s_i². With (α) s_i² ≥ c. ∎

**From now on K is in this position**, that is, TK is called K. Y is uniform in K.

**Lemma 2.** Let p, j ≥ 1 be integers and n ≥ n(p,j).
(a) E|Y|^p ≤ C_pn^{p/2}, E|Y|^{−p} ≤ C_pn^{−p/2}, a ≥ cn^{−1/2}, and E|⟨Y,θ⟩|^p ≤ C_p for θ ∈ S.
(b) c ≤ ρ ≤ Cn, c ≤ G ≤ C and r ≤ (Cn)^{n−1} on S.
(c) Var g(Y) ≤ Λ·E|∇g(Y)|² with Λ = C log n, for locally Lipschitz g.
(d) There is c₁ > 0 with P(|Y| ≤ c₁√n) ≤ C_pn^{−p}.
(e) E t^{2j} ≤ C_jn^{−j} and E[t^{2j}(1−t²)^{−7/2}] ≤ C_jn^{−j}.
(f) For a homogeneous polynomial Q of even degree k and n ≥ n(p,k): (∫|Q|^pr)^{1/p} ≤ C_{k,p}(∫Q²r)^{1/2}.

*Proof.* (a) follows from Lemma 1 (ii), (T1), (2.2) and a ≥ 1/E|Y|.
(b) Let f_u be the density of ⟨Y,u⟩. Then A_K(u)/|K| = f_u(0) ∈ [c,C] by (T2) and Lemma 1. Since ∫G = 1, G ∈ [c,C]. Next h_K(u) ≥ (E⟨Y,u⟩²)^{1/2} ≥ c, so K ⊃ cB and ρ ≥ c. By the Brunn–Minkowski theorem f_u^{1/(n−1)} is concave on [−h,h], h = h_K(u), so f_u(x) ≥ f_u(0)(1−|x|/h)^{n−1}, and E⟨Y,u⟩² ≥ 2f_u(0)∫₀^hx²(1−x/h)^{n−1}dx = 4f_u(0)h³/(n(n+1)(n+2)). So h ≤ Cn, and ρ ≤ max h_K ≤ Cn. Finally m ≥ c^{n−1}, so r ≤ (Cn)^{n−1}.
(c) Y = Σ^{1/2}X with X isotropic and ‖Σ‖ ≤ C. Apply (T3) to g∘Σ^{1/2}.
(d) Let ξ = |Y|−E|Y|. By (c) E ξ² ≤ Λ. For i ≥ 2 apply (c) to |ξ|^i: E|ξ|^{2i} ≤ (E|ξ|^i)²+i²ΛE|ξ|^{2i−2} ≤ (1+i²)ΛE|ξ|^{2i−2}, because (E|ξ|^i)² ≤ E ξ²·E|ξ|^{2i−2}. So E|ξ|^{2i} ≤ C_iΛ^i. As E|Y| ≥ 1/E|Y|^{−1} ≥ c√n, P(|Y| ≤ ½E|Y|) ≤ C_i(Λ/n)^i ≤ C_in^{−i/2}.
(e) By (1.3) E t^{2j} = a^{−2}E[|Y|^{−1−2j}|Y′|^{−1−2j}⟨Y,Y′⟩^{2j}] with an independent copy Y′. For fixed Y the mean over Y′ is at most |Y|^{−1−2j}(E|Y′|^{−2−4j})^{1/2}(E⟨Y,Y′⟩^{4j})^{1/2} ≤ C_jn^{−1/2−j}|Y|^{−1}. So E t^{2j} ≤ C_jn^{−1/2−j}/a ≤ C_jn^{−j}.
 For the second bound let ϑ ∈ [0,π/2] be the angle between W and the line ℝW′; so 1−t² = sin²ϑ ≥ (2ϑ/π)². A cap of the angle ϑ₁ ≤ π/2 has σ-measure at most ϑ₁^{n−1}. With (b), P(ϑ ≤ ϑ₁ | W′) ≤ 2(C₃nϑ₁)^{n−1}. Let ϑ₀ = 1/(4C₃n). The part ϑ < ϑ₀ of E(1−t²)^{−7/2} is at most Σ_{l≥0}C(2^{l+1}/ϑ₀)⁷·2(2^{−l}/4)^{n−1} ≤ Cn⁷4^{−n}. Where ϑ ≥ ϑ₀ and |t| ≥ ½ we have (1−t²)^{−7/2} ≤ Cn⁷, and P(|t| ≥ ½) ≤ 4^iE t^{2i} ≤ C_jn^{−j−7} for i = j+7. Where |t| < ½, (1−t²)^{−7/2} ≤ C. Add the three parts.
(f) By (1.3), Cauchy–Schwarz, (a) and (T4), ∫|Q|^pr = a^{−1}E|Y|^{−1−kp}|Q(Y)|^p ≤ a^{−1}(E|Y|^{−2−2kp})^{1/2}(E|Q(Y)|^{2p})^{1/2} ≤ Cn^{−kp/2}(E|Q(Y)|)^p. And E|Q(Y)| ≤ (E|Y|^{2k+1})^{1/2}(E|Y|^{−2k−1}Q(Y)²)^{1/2} = (E|Y|^{2k+1})^{1/2}(a∫Q²r)^{1/2} ≤ Cn^{k/2}(∫Q²r)^{1/2}, since a ≤ Cn^{−1/2}. ∎

## 3. The kernel (hint 2)

Let c_n = (∫(1−t²)^{−1/2}dm)^{−1} ≤ 1, H(t) = c_n(1−t²)^{−1/2} and F(t) = c_n(1−t²)^{−3/2}((n−3)t²−1).

**Lemma 3.** For even k: λ_k(H) = μ_k² and λ_k(F) = k(k+n−2)μ_k². Moreover F(t) = Σ_{j≥0}b_jt^{2j} with b₀ < 0 and 0 < b_j ≤ Cn√j for j ≥ 1. With λ_{k,j} = λ_k(t^{2j}) we have λ_{k,j} ≥ 0, λ_{k,j} = 0 for k > 2j, and
 (3.1) k(k+n−2)μ_k² = Σ_{j≥k/2}b_jλ_{k,j} (k ≥ 2 even), Σ_kλ_{k,j}‖r_k‖₂² = E t^{2j}.

*Proof.* If u is uniform on S∩w^⊥ and w′ uniform on S∩u^⊥, then ⟨w,w′⟩ has a density proportional to (1−t²)^{(n−4)/2} (w lies in the (n−1)-dimensional space u^⊥), and given ⟨w,w′⟩ the point w′ is uniform on its parallel. So ℛ² has the kernel H, and λ_k(H) = μ_k². The Laplacian of g(⟨w,w′⟩) in w is Lg = (1−t²)g″−(n−1)tg′. With H′ = c_nt(1−t²)^{−3/2} and H″ = c_n(1+2t²)(1−t²)^{−5/2} we get −LH = F. L is symmetric with respect to dm, and LP_k = −k(k+n−2)P_k. The boundary terms in ∫(LH)P_kdm are O((1−t²)^{(n−4)/2}), so they vanish and λ_k(F) = k(k+n−2)μ_k².
 Let (1−t²)^{−3/2} = Σa_jt^{2j}; a₀ = 1, a_j/a_{j−1} = 1+1/(2j), so a_{j−1} ≤ 2√j. Then b₀ = −c_n and b_j = c_n((n−3)a_{j−1}−a_j) for j ≥ 1, which is positive because a_j/a_{j−1} ≤ 3/2 < n−3, and at most na_{j−1}. The kernel t^{2j} = ⟨w^{⊗2j},w′^{⊗2j}⟩ is positive definite, so λ_{k,j} ≥ 0; on S it is a polynomial of degree 2j in w, so λ_{k,j} = 0 for k > 2j. Since Σ|b_j|∫t^{2j}dm = 2|b₀|+∫F dm < ∞ and |P_k| ≤ 1, we may integrate term by term; this is the first formula in (3.1), as λ_{k,0} = 0 for k ≥ 2. The second one is ∬r(w)r(w′)⟨w,w′⟩^{2j} in terms of harmonics. ∎

**Lemma 4.** (K in the position of Lemma 1.)
(a) 𝒮 ≤ Cn^{−3}‖r₄‖₂²+Cn^{−2}.
(b) For even k₀ ≥ 4 and n ≥ n(k₀): Σ_{k>k₀}k(k+n−2)μ_k²‖r_k‖₂² ≤ C_{k₀}n^{−k₀/2} and Σ_{k>k₀}(k(k+n−2)μ_k)²‖r_k‖₂² ≤ C_{k₀}n^{1−k₀/2}.

*Proof.* (a) As r₂ = 0, (1.2) and (3.1) give 𝒮 = Σ_{j≥2}b_jΣ_{4≤k≤2j}λ_{k,j}‖r_k‖² ≤ b₂λ_{4,2}‖r₄‖²+Σ_{j≥3}b_jE t^{2j}. Here λ_{4,2} = 24/(n(n+2)(n+4)(n+6)): for a harmonic quartic form Q, E[Q(g)⟨w,g⟩⁴] = 24Q(w) for a Gaussian g, and the left side is E|g|⁸·λ_{4,2}Q(w). Further Σ_{j≥3}√j t^{2j} ≤ Ct⁶(1−t²)^{−3/2}, and Lemma 2 (e) with j = 3 gives the bound Cn·n^{−3}.
(b) The first sum is at most Σ_{j>k₀/2}b_jE t^{2j} ≤ C_{k₀}n·E[t^{k₀+2}(1−t²)^{−7/2}] ≤ C_{k₀}n^{−k₀/2}. In the second sum use k(k+n−2) ≤ 2j(2j+n−2) ≤ 4j²n where λ_{k,j} ≠ 0: it is at most Σ_{j>k₀/2}4j²n·b_jE t^{2j} ≤ C_{k₀}n²E[t^{k₀+2}(1−t²)^{−7/2}], because Σ_{j>k₀/2}j^{5/2}t^{2j} ≤ C_{k₀}t^{k₀+2}(1−t²)^{−7/2}. ∎

In particular ΔG ∈ L²(σ), so G ∈ W^{2,2}(S). Smoothness of K is not needed for this.

## 4. Degree four (hint 3)

**Lemma 5.** ‖r₄‖₂ ≤ CΛ√n. Hence 𝒮 ≤ C(log n)²/n².

*Proof.* Let Q ∈ ℋ₄ with ‖Q‖₂ = 1 and ∫rQ = ‖r₄‖₂. Write Q(x) = Q(x,x,x,x) with a symmetric 4-linear form with the coefficients q_{abcd}. Harmonic means Σ_aq_{aacd} = 0. Let ‖Q‖² = Σq²_{abcd}. For a Gaussian g, E Q(g)² = 24‖Q‖² and E Q(g)² = E|g|⁸ = n(n+2)(n+4)(n+6), so ‖Q‖ ≤ Cn². By (1.3)
 (4.1) ‖r₄‖₂ = a^{−1}E|Y|^{−5}Q(Y).
Let V_i(x) = Q(x,x,x,e_i), P_{kl}(x) = Q(x,x,e_k,e_l), N(x)² = Σ_{kl}P_{kl}(x)² and q̂(x) = Σ_{mkl}Q(x,e_m,e_k,e_l)². Then
 Q(x) = Σx_iV_i(x), Σ|∇V_i|² = 9N², ΣV_i(x)² ≤ |x|²N², Σ_{kl}|∇P_{kl}|² = 4q̂, N(x) ≤ ‖Q‖|x|².

*Step 1.* Let p_{kl}(x) = |x|^{−3}P_{kl}(x). By Lemma 1 (i) and the trace condition, E p_{kl}(Y) = Σ_{ab}q_{abkl}E|Y|^{−3}Y_aY_b = (a/n)Σ_aq_{aakl} = 0. By the Poincaré inequality of Lemma 2 (c), summed over k, l,
 E|Y|^{−6}N(Y)² ≤ Λ·E[8|Y|^{−6}q̂(Y)+18|Y|^{−8}N(Y)²].
 (The functions are homogeneous of degree −1. Multiply them by cut-offs that vanish for |x| ≤ ε; the error is at most C·E[|Y|^{−4}; |Y| ≤ 2ε]·‖Q‖² → 0.) The form q̂ is quadratic, q̂(x) = Σ_iβ_i⟨x,θ_i⟩² with β_i ≥ 0 and Σβ_i = ‖Q‖², so E|Y|^{−6}q̂(Y) ≤ Σβ_i(E|Y|^{−12})^{1/2}(E⟨Y,θ_i⟩⁴)^{1/2} ≤ Cn^{−3}‖Q‖². With c₁ from Lemma 2 (d)
 (4.2) E|Y|^{−8}N² ≤ (c₁²n)^{−1}E|Y|^{−6}N²+‖Q‖²E[|Y|^{−4}; |Y| ≤ c₁√n] ≤ (C/n)E|Y|^{−6}N²+Cn^{−10}‖Q‖².
 Since Λ/n is small, the term with |Y|^{−8} is absorbed, and E|Y|^{−6}N(Y)² ≤ CΛn^{−3}‖Q‖². By (4.2) again E|Y|^{−8}N(Y)² ≤ CΛn^{−4}‖Q‖².

*Step 2.* Let v_i(x) = |x|^{−4}V_i(x). This function is odd, so E v_i(Y) = 0. As |∇v_i|² ≤ 2|x|^{−8}|∇V_i|²+32|x|^{−10}V_i², the Poincaré inequality gives ΣE v_i(Y)² ≤ 50ΛE|Y|^{−8}N(Y)² ≤ CΛ²n^{−4}‖Q‖².

*Step 3.* E|Y|^{−5}Q(Y) = E Σ_i(Y_i/|Y|)v_i(Y) ≤ (E ΣY_i²/|Y|²)^{1/2}(ΣE v_i²)^{1/2} ≤ CΛn^{−2}‖Q‖ ≤ CΛ. With (4.1) and a ≥ cn^{−1/2} the first claim follows. The second one is Lemma 4 (a). ∎

## 5. The energy inequality (hint 4)

By Busemann's theorem the star body with the radial function G, a multiple of IK, is convex. Call it M°, and let M be its polar. So h_M = 1/G. Let
 ψ = log h_M = −log G, φ = log ρ_M, δ = ψ−φ ≥ 0.
Then e^{−φ} = h_{M°} on S. The functions ψ, φ are Lipschitz, and δ ≤ max ψ−min ψ ≤ C by Lemma 2 (b), because ρ_M ≥ min h_M.

**Lemma 6.** For almost every u ∈ S: 1−e^{−δ(u)} ≤ ⟨∇ψ(u),∇φ(u)⟩.

*Proof.* For almost every u both support functions h_M and h_{M°} are differentiable at u. Then x = h_M(u)u+∇h_M(u) = e^ψ(u+∇ψ) is the boundary point of M with the outer normal u, and y = h_{M°}(u)u+∇h_{M°}(u) = e^{−φ}(u−∇φ) is the boundary point of M° with the outer normal u. As x ∈ M and y ∈ M°, 1 ≥ ⟨x,y⟩ = e^δ(1−⟨∇ψ,∇φ⟩). ∎

**Proposition 7.** (a) ∫δ ≤ C𝒮+C∫δ|ΔG|.
(b) For every B ≥ 2 and n ≥ n(B): ∫δ ≤ C_B(𝒮+n^{−B}).

*Proof.* (a) Since G ∈ W^{2,2}(S) is Lipschitz and G ≥ c, ψ ∈ W^{2,2}(S) and Δψ = −ΔG/G+|∇G|²/G². As δ is Lipschitz, we may integrate by parts:
 ∫(1−e^{−δ}) ≤ ∫⟨∇ψ,∇φ⟩ = ∫|∇ψ|²−∫⟨∇ψ,∇δ⟩ = ∫|∇ψ|²+∫δΔψ ≤ ∫(1+δ)|∇G|²/G²+∫δ|ΔG|/G.
 Here 1−e^{−δ} ≥ cδ because 0 ≤ δ ≤ C, and G ≥ c.
(b) If ∫δ ≤ n^{−B}, there is nothing to prove. So let ∫δ > n^{−B}. Let k₀ = 4B+4, q = 4B, and let T₁, T₂ be the parts of ΔG with the degrees ≤ k₀ and > k₀. By Lemma 4 (b) ‖T₂‖₂ ≤ C_Bn^{1/2−k₀/4} ≤ C_Bn^{−B}, so ∫δ|T₂| ≤ C_Bn^{−B}. By (1.2) ‖T₁‖₂² ≤ k₀(k₀+n−2)𝒮, so by (T5) and Lemma 5 ‖T₁‖_q ≤ C_B(n𝒮)^{1/2} ≤ C_Bn^{−1/2}log n. With 1/q′ = 1−1/q and δ ≤ C, ‖δ‖_{q′} ≤ C(∫δ)^{1−1/q} ≤ Cn^{B/q}∫δ = Cn^{1/4}∫δ. So ∫δ|T₁| ≤ C_Bn^{−1/4}log n·∫δ, and for n ≥ n(B) this term is absorbed in (a). ∎

## 6. Proof of Theorem 2

|M| = κ_n∫e^{nφ} and |M°| = κ_n∫h_M^{−n} = κ_n∫e^{−nψ}. M° is a multiple of IK. By Jensen's inequality
 |IK|·|(IK)°| = |M|·|M°| ≥ κ_n²exp(n∫φ−n∫ψ) = κ_n²exp(−n∫δ).
By Proposition 7 (b) with B = 2 and Lemma 5, ∫δ ≤ C(log n)²/n². So |IK|·|(IK)°| ≥ (1−C(log n)²/n)κ_n², which is stronger than the claim. ∎

## 7. Solutions: r is close to 1 in L¹ (hint 5)

Let K satisfy the hypothesis of Theorem 1. By 1.2 we may assume the position of Lemma 1. Then h_K = const/A_K = const·h_M, so K is a multiple of M, and
 (7.1) r = e^{(n−1)φ}/∫e^{(n−1)φ}.
Let ε = n∫δ and η = ∫|r−1|. By Section 6 ε ≤ C(log n)²/n.

**Lemma 8.** η ≤ C√ε.

*Proof.* The Blaschke–Santaló inequality is ∫e^{nφ}·∫e^{−nψ} ≤ 1. By Jensen's inequality ∫e^{nφ} ≤ e^{n∫ψ} = e^{n∫φ+ε}. So f = n(φ−∫φ) satisfies ∫f = 0 and ∫e^f ≤ e^ε ≤ 1+2ε. The function γ(x) = e^x−1−x is convex, γ(0) = 0, and γ(x) ≥ e^{−1}min(x²,|x|). So ∫γ(f) ≤ 2ε, and for f₁ = (1−1/n)f also ∫γ(f₁) ≤ 2ε. Hence ∫|f₁| ≤ C√ε, Z = ∫e^{f₁} ∈ [1,1+2ε] and ∫|e^{f₁}−1| ≤ ∫|f₁|+∫γ(f₁) ≤ C√ε. As r = e^{f₁}/Z, the claim follows. ∎

**Lemma 9.** Let k₀ ≥ 4 be even, p ≥ 2, n ≥ n(k₀,p) and η ≤ η₀(k₀). Then ‖r_k‖₂ ≤ C_{k₀,p}η^{1−1/p} for all even 4 ≤ k ≤ k₀.

*Proof.* Let Q ∈ ℋ_k, ‖Q‖₂ = 1, ∫rQ = ‖r_k‖₂, and A² = ∫Q²r. By (T5) ‖Q‖_p ≤ C and ‖Q‖₄ ≤ C, and by Lemma 2 (f) ∫Q⁴r ≤ CA⁴ and ∫|Q|^pr ≤ CA^p. As |r−1| ≤ r+1,
 |A²−1| ≤ ∫|r−1|Q² ≤ η^{1/2}(∫(r+1)Q⁴)^{1/2} ≤ C_{k₀}η^{1/2}(A²+1).
 If C_{k₀}η^{1/2} ≤ 1/3, then A² ≤ 2. So ‖r_k‖₂ = ∫(r−1)Q ≤ η^{1−1/p}(∫(r+1)|Q|^p)^{1/p} ≤ Cη^{1−1/p}. ∎

**Proposition 10.** η ≤ Cn^{−20}.

*Proof.* Let B = 41, k₀ = 2B, p = 20. By Lemma 8 η ≤ C n^{−1/2}log n, so Lemma 9 applies for n ≥ n₀. For 4 ≤ k ≤ k₀ we have k(k+n−2)μ_k² ≤ Cn^{1−k} ≤ Cn^{−3}. With Lemma 4 (b)
 𝒮 ≤ Cn^{−3}η^{2−2/p}+Cn^{−B}.
 By Lemma 8 and Proposition 7 (b), η² ≤ Cn∫δ ≤ C₄n^{−2}η^{2−2/p}+C₄n^{1−B}. If the second term is the larger one, η² ≤ 2C₄n^{−40}. Otherwise η^{2/p} ≤ 2C₄n^{−2}, that is, η ≤ (2C₄)^{10}n^{−20}. ∎

## 8. End of the proof of Theorem 1 (hint 6)

*Step 1: uniform closeness.* Let R₀ = m^{1/(n−1)}; so ρ = R₀r^{1/(n−1)}. Since 0 ≤ r ≤ (Cn)^{n−1}, |r^{n/(n−1)}−1| ≤ Cn|r−1|: for r ≤ 2 this is clear, and for r > 2 we have r^{n/(n−1)} ≤ r·Cn ≤ 2Cn(r−1). So |K△R₀B| = κ_nR₀ⁿ∫|r^{n/(n−1)}−1| ≤ τ|R₀B| with τ = Cnη ≤ Cn^{−19}. Hence the uniform probabilities on K and on R₀B differ by at most 2τ on every set. By Lemma 2 (a), (d), c√n ≤ |Y| ≤ C√n with probability at least 3/4, and a uniform point of R₀B has a norm in [R₀/2,R₀] with probability at least 1−2^{−n}. So c√n ≤ R₀ ≤ C√n.
 Let u ∈ S, and let f and f_B be the densities of ⟨·,u⟩ for the two bodies. Both are even and log-concave, with values at 0 in [c,C], and there is an absolute x₀ > 0 with f(x₀), f_B(x₀) ≥ c. (For f: the variance lies in [c,C], so for small x₀ and large C at least a quarter of the mass lies in x₀ ≤ |x| ≤ C, where f ≤ f(x₀). For f_B: f_B(x) = f_B(0)(1−x²/R₀²)^{(n−1)/2}.) By convexity of −log f, f(0) ≥ f(x) ≥ f(0)e^{−Cx} ≥ f(0)−Cx for 0 ≤ x ≤ x₀, and the same for f_B. Since |∫₀^x(f−f_B)| ≤ 2τ, |f(0)−f_B(0)| ≤ 2τ/x+Cx. With x = √τ we get |A_K(u)/|K|−f_B(0)| ≤ C√τ, and f_B(0) does not depend on u. As ∫G = 1, |G−1| ≤ C√τ ≤ Cn^{−9} on S.
 So h_M = 1/G = 1+O(n^{−9}). Since min h_M ≤ ρ_M ≤ h_M, also φ = O(n^{−9}), and therefore
 (8.1) ‖δ‖_∞ ≤ Cn^{−9}, ‖φ−∫φ‖_∞ ≤ Cn^{−9}.

*Step 2: 𝒮 and ΔG against D.* Let D = ∫(r−1)² = Σ_{k≥4}‖r_k‖₂². For even k ≥ 4 and n ≥ n₀ the numbers (k(k+n−2)μ_k)² decrease in k: the quotient of consecutive terms is ((k+2)(k+n)(k+1)/(k(k+n−2)(k+n−1)))² ≤ 1, because (k+1)(k+2) ≤ k(k+n−3) ≤ k(k+n−1)(k+n−2)/(k+n). For k = 4 the value is at most C/n². Hence
 (8.2) ‖ΔG‖₂² ≤ Cn^{−2}D, 𝒮 ≤ Cn^{−3}D, ∫(G−1)² ≤ Cn^{−4}D;
 the last two follow because k(k+n−2) ≥ 4(n+2) for k ≥ 4.
 By Proposition 7 (a), ∫δ ≤ C𝒮+C(‖δ‖_∞∫δ)^{1/2}‖ΔG‖₂, so ∫δ ≤ C𝒮+C‖δ‖_∞‖ΔG‖₂² ≤ Cn^{−3}D.

*Step 3: D against 𝒮.* Let g = (n−1)(φ−∫φ). By (8.1) |g| ≤ Cn^{−8}. By (7.1) r = e^g/∫e^g with ∫e^g ≥ 1, so D = Var(e^g)/(∫e^g)² ≤ ∫(e^g−1)² ≤ 2∫g² ≤ 2n²Var φ. As φ = ψ−δ, ψ = −log G and |log G| ≤ 2|G−1|,
 D ≤ 4n²(Var ψ+Var δ) ≤ 4n²(4∫(G−1)²+‖δ‖_∞∫δ) ≤ Cn²(n^{−4}+n^{−12})D ≤ Cn^{−2}D.
 For n ≥ n₀ this gives D = 0. So r = 1 almost everywhere, and everywhere because r is continuous. Hence ρ is constant, K (in the position of Lemma 1) is a ball, and the original body is an ellipsoid. ∎

All exponents used (p = 20, B = 2 and 41, k₀ ≤ 168, moments of a bounded order) are absolute numbers, so n₀ is an absolute constant.

## 9. The hints, step by step

See the second table in Section 0. In more detail:
1. Correct. r = ρ^{n−1}/m belongs to the moment of order −1: the Euler–Lagrange equation of E|TX|^{−1} is E|Y|^{−3}Y⊗Y ∝ Id, that is, r₂ = 0. Another negative moment −p would give the weight ρ^{n−p}.
2. Correct. The sign pattern is b₀ < 0 < b₁, b₂, …. The constant term is irrelevant, because 𝒮 contains only degrees ≥ 2. With r₂ = 0 the coefficient of t² does not contribute either.
3. Correct for K in the position of step 1. Moments alone give only 𝒮 ≤ C/n. The gain comes from two applications of the Poincaré inequality, to P_{kl} and to V_i.
4. Correct. Without a bound for ∫δ|ΔG| the integration by parts does not close. I do not see how to control this term by 𝒮 alone.
5. Correct. "Equality-free form" means the inequality of Blaschke–Santaló together with Jensen's inequality.
6. Correct. The order n^{−20} is more than enough: with η ≤ n^{−s} Step 1 gives |G−1| ≤ Cn^{(1−s)/2}, and Steps 2 and 3 work for every s > 3.

## 10. Special cases and numerical checks (evidence only)

- *Theorem 1 is not trivially true or false.* Ellipsoids satisfy the hypothesis in every dimension. For n = 2 the theorem is false: A_K(u) = 2ρ(u′) with u′ ⊥ u, and the bodies with h_K(u)ρ(u′) constant (Radon curves) need not be ellipses. So a lower bound for n is necessary.
- *Linearization.* For r = 1+εQ, Q ∈ ℋ_k, the equation h_KA_K = const reads 1 = −(n−1)μ_k to the first order. This holds for k = 2 (ellipsoids), and |(n−1)μ₄| = 3/(n+1) < 1. This agrees with the contraction D ≤ Cn^{−2}D in Section 8.
- *Ball.* For ellipsoids |IK|·|(IK)°| = κ_n², since IK is an ellipsoid then.
- *The power of n in Theorem 2 seems to be best possible (second-order computation, not proved).* The proof gives 1−CΛ²/n, where Λ is the Poincaré constant; a dimension-free Poincaré constant would give 1−C/n. For the cube the degree-4 part of G is about 1−0.15(Σu_i⁴−3/(n+2)), and for G = 1+(degree 4) the second-order expansion of the volume product is 1−n(n+4)Var ψ. This is about 1−0.54/n for large n (1−0.59/n for n = 80). The cube also shows that the order √n of ‖r₄‖₂ in Lemma 5 is right (‖r₄‖₂²/n ≈ 0.063 for n = 80; `second_order.py`).
- `code_blind_B/identities.py`: the kernel identities of Lemma 3 and the value of λ_{4,2} (n = 7, 10, 20, 60; k ≤ 12): no failure; b_j > 0 for j ≤ 20000; Lemma 6 at 72 points of 12 random bodies in ℝ³: satisfied.
- `code_blind_B/revolution.py`: bodies of revolution |x₁/A|^p+|x′|^p ≤ 1 (p = 1, 1.5, 4, ∞; n = 10, 20, 40, 80) in the position r₂ = 0. The quotient of the variances along and across the axis lies between 1.002 and 1.074 and tends to 1 (Lemma 1). The values of 𝒮 from G directly and from (1.2) agree within 0.3 %. ∫(1−e^{−δ}) ≤ ∫⟨∇ψ,∇φ⟩ holds in all 16 cases. n(1−|IK|·|(IK)°|/κ_n²) is between 0.003 and 0.25. *Note:* in a first run the grid for the section integral of the cylinder was too coarse; the two values of 𝒮 differed and the inequality seemed to fail for n = 40. With finer grids the discrepancy disappears; the refinement test is kept in `revolution.txt`.
- `code_blind_B/second_order.py`: the monotonicity in k used in Section 8, Step 2 (7 ≤ n < 400, k < 2000), the exponents of Propositions 7 and 10, and the cube.

## 11. Literature

Searched from 11:46 PT, after the proofs had been written down (first version of this report: 11:44 PT).

*Disclosure.* The first web search (between 11:46 and 11:48 PT) returned, among other results, a snippet of an older public copy of this repository: the row on problem N112 of its overview table. It speaks of faces of solutions and of bodies of revolution in even dimensions, and says nothing about the two theorems or about a method for them. I did not open the page (the search tool stored a copy of it automatically; I did not read it), stopped that search, and used only the arXiv interface and the named papers afterwards.

- **The question** is Problem 5 of Busemann and Petty (1956), for n ≥ 3. M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (arXiv:2101.08384) solve Problems 5 and 8 for bodies close to the ball in the Banach–Mazur distance. Their closeness depends on n, and the linearization is the contraction 3/(n+1) of Section 10. No global result in high dimensions was found on arXiv (queries: "Busemann–Petty" with "fifth"; "Busemann–Petty problems"; "intersection body/bodies" in titles, and with "polar" and "volume product" in abstracts).
- E. Milman, S. Shabelman, A. Yehudayoff (arXiv:2408.08171) prove for n ≥ 3 that I²K = cK only for ellipsoids. This is another equation: Problem 5 is K = c(IK)°.
- For Theorem 2 no lower bound of this kind was found. The upper bound |IK|·|(IK)°| ≤ κ_n² is the Blaschke–Santaló inequality.
- **Verdict:** Theorems 1 and 2 are new as far as I can tell. The ingredients (Klartag's theorem, Carbery–Wright, hypercontractivity, Funk–Hecke, Blaschke–Santaló) are known. A copy of the original paper of 1956 was not consulted.
- Checked in the sources: Klartag (arXiv:2303.14938v2), Theorem 1.2, (1.3), (1.4); Carbery–Wright, Theorem 1 with its Corollary. The other tools are textbook facts and were not looked up.
