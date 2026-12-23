Curated by Paata Ivanisvili

# Blind reconstruction of Theorem 3 (`blind_statements_A2.md`): the eighth Busemann–Petty problem in high dimensions

22 December 2026, final version (all times PT). Start 11:40, first version 12:20. Level 1 throughout. The first version had a gap in the proof of the position lemma: the comparison of Cov X with a multiple of I was not complete if Cov X has only one or two large eigenvalues. Lemma 2 below has a new proof; nothing else changed in the argument.

## Verdict

| Claim | Verdict | Level | Remark |
|---|---|---|---|
| Theorem 3 | **VALID**, complete proof below | 1 | no correction of the statement; n₀ is not computed |
| fact (a) (fifth problem) | not used | | the proof below gives it as well, see Section 9 |
| fact (b) (volume product of IK) | not used as a black box | | what I need from it is proved here (Lemmas 4–6) and gives (b) again |

Files read: the rules, `blind_statements_A2.md` (md5 f921135e07a16b8e1c092bca7be81b5b), and, as the task allows, `blind_statements_A.md` and `blind_hints_A.md` (fifth problem). From the latter I use the position, the kernel of a gradient energy, and the pair of boundary points in the energy inequality; all this is proved below. I did not open `blind_hints_A2.md` or any other file of the folder.

**Route.** Let G be the normalized section function of K. (1) Energy inequality: the volume product of IK is at least κ_n²·exp(−n·E D), D = log(h_{IK}/ρ_{IK}), and E D ≤ C‖ΔG‖₂². (2) For a solution, Minkowski's first inequality for K and the bodies conv(K ∪ tM), M a multiple of (IK)°, 0 < t < ∞, together with Jensen's inequality and Blaschke–Santaló, shows that K is close to M, and M is close to a ball, with an error that is quadratic in G−1. (3) The spherical Radon transform gains a factor 1/n on harmonics of degree ≥ 4. So ‖ΔG‖₂² ≤ (C/n)‖ΔG‖₂², hence G is constant.

## 0. Conventions and facts used

σ is the rotation invariant probability on S, E the mean with respect to σ, ‖·‖_p the norm of L^p(σ). H_k is the space of spherical harmonics of degree k, P_k the projection onto it, −ΔY = λ_kY for Y ∈ H_k, λ_k = k(k+n−2). C, c > 0 are absolute constants that may change from line to line; C_k, C_p may depend on the index. n is larger than an absolute constant.

R is the mean over great subspheres: (Rf)(u) is the mean of f over S∩u^⊥. By Funk–Hecke, R = r_k on H_k, r_k = 0 for odd k and |r_k| = 1·3···(k−1)/((n−1)(n+1)···(n+k−3)) for even k.

Facts on log-concave vectors: (F1) isotropic log-concave densities in dimension d are ≤ C_d; an even log-concave density on ℝ with variance s² has c/s ≤ f(0) ≤ C/s. (F2) (Borell) moments of a linear functional are comparable: ‖⟨Z,θ⟩‖_{L^p} ≤ C_p‖⟨Z,θ⟩‖_{L²}. (F3) (Carbery–Wright) for a polynomial p of degree ≤ k and a log-concave Z: P(|p(Z)| ≤ α) ≤ C_k(α/‖p(Z)‖_{L⁴})^{1/k}. (This is Theorem 8 of Carbery and Wright, Math. Res. Lett. 8 (2001), 233–248, with q = 4k; checked in the source.) So P(|p(Z)| ≤ α) ≥ 1/2 implies ‖p(Z)‖_{L⁴} ≤ C_kα; in particular ‖p(Z)‖_{L⁴} ≤ C_k‖p(Z)‖_{L²}. A nearly isotropic vector (Section 1) satisfies (F1), (F2) and (F4) with other constants. (F4) (Klartag) Var g(Z) ≤ C log n·E|∇g(Z)|² for isotropic Z in ℝⁿ.

X, X′ are independent and uniform in K. We write ρ for the radial function of K and
 r = ρ^{n−1}/E ρ^{n−1}, G = Rr = A_K/E A_K, so E G = 1.
In polar coordinates ∫ r g dσ = 𝐄[|X|^{−1}g(X/|X|)]/𝐄|X|^{−1}. (𝐄 is the mean over X.)

The hypothesis dS_K = c·A_K^{n+1}dσ is invariant under linear maps, so we may replace K by a linear image.

## 1. Position

A random vector X = TZ with Z isotropic log-concave and T, T^{−1} bounded by an absolute constant is called *nearly isotropic*.

**Lemma 1.** Let X be nearly isotropic in ℝⁿ, p ≥ 0, n ≥ n(p). Then 𝐄|X|^p ≤ C_pn^{p/2}, 𝐄|X|^{−p} ≤ C_pn^{−p/2} and 𝐄|P_{θ^⊥}X|^{−p} ≤ C_pn^{−p/2} for all θ ∈ S.

*Proof.* Positive moments: (F2) and Minkowski's inequality. Negative moments: let d be an integer > p. Divide an orthonormal basis (of ℝⁿ or of θ^⊥) into N ≥ cn/d groups of d vectors, with spans F. By convexity of y^{−p/2}, |X|^{−p} ≤ N^{−p/2}·(mean over F of |P_FX|^{−p}). The density of P_FX is ≤ C_d by (F1), so 𝐄|P_FX|^{−p} ≤ C_p. ∎

**Lemma 2.** For n ≥ n₂, K has a linear image for which X (uniform in K) is nearly isotropic and P₂r = 0.

*Proof.* Let K′ be the isotropic image of K, Z uniform in K′, Cov Z = I. For symmetric H with tr H = 0, ‖H‖_HS ≤ 1 let F(H) = 𝐄|e^HZ|^{−1}. F is continuous (dominated convergence, |e^HZ|^{−1} ≤ e|Z|^{−1}), so it has a maximum on this compact set.
*Claim: F(H) < F(0) if ‖H‖_HS = 1.* Let A = |e^HZ|²/n, B = |Z|²/n, V = A−B = ⟨(e^{2H}−I)Z,Z⟩/n. The eigenvalues h_i of H lie in [−1,1], Σh_i = 0, Σh_i² = 1, and e^{2h}−1−2h ≥ h² on [−1,1]; so 𝐄V = n^{−1}Σ(e^{2h_i}−1−2h_i) ≥ 1/n, and 𝐄V ≤ C/n. By (F4) Var V ≤ C log n·n^{−2}‖e^{2H}−I‖²_HS ≤ C log n/n² and Var B ≤ C log n/n. By Taylor's formula and A ≥ e^{−2}B
 A^{−1/2} ≤ B^{−1/2} − ½B^{−3/2}V + CB^{−5/2}V².
Here 𝐄B^{−5/2}V² ≤ (𝐄B^{−5})^{1/2}(𝐄V⁴)^{1/2} ≤ C𝐄V² ≤ C log n/n² by Lemma 1 and (F3). Next, (B^{−3/2}−1)² ≤ C(1+B^{−3})(B−1)² (consider B ≥ ½ and B < ½), so 𝐄(B^{−3/2}−1)² ≤ C(𝐄(B−1)⁴)^{1/2} ≤ C𝐄(B−1)² ≤ C log n/n by Lemma 1 and (F3), and |𝐄(B^{−3/2}−1)V| ≤ C(log n/n)^{1/2}(log n/n²)^{1/2} = C log n·n^{−3/2}. Together √n(F(H)−F(0)) ≤ −1/(2n) + C log n·n^{−3/2} < 0 for large n. This proves the claim.
So there is a maximum H₀ with ‖H₀‖_HS < 1. Let X = e^{H₀}Z and let S′ be symmetric with trace 0. The polar decomposition of e^{sS′}e^{H₀} is U_se^{H_s} with symmetric H_s, tr H_s = 0, H_s → H₀, and |e^{sS′}X| = |e^{H_s}Z|. So s ↦ 𝐄|e^{sS′}X|^{−1} has a local maximum at s = 0; its derivative is −𝐄|X|^{−3}⟨S′X,X⟩ = 0. Hence 𝐄|X|^{−3}X⊗X is a multiple of I. By the formula for ∫ r g dσ in Section 0 this says that ∫ r w⊗w dσ is a multiple of I, i.e. P₂r = 0. Replace K by e^{H₀}K′. ∎

From now on K is in this position.

**Corollary 3.** (i) c ≤ G ≤ C. (ii) With t = ⟨w,w′⟩, for 0 ≤ j ≤ 8, 0 ≤ q ≤ 6: ∬ r(w)r(w′)t^{2j}(1−t²)^{−q}dσdσ ≤ C n^{−j}.

*Proof.* (i) A_K(u)/|K| is the density of ⟨X,u⟩ at 0; use (F1). (ii) Let t be the cosine of the angle between X and X′. Then 1−t² = |P_{X^⊥}X′|²/|X′|², so |X′|^{−1}t^{2j}(1−t²)^{−q} = ⟨X/|X|,X′⟩^{2j}|X′|^{2q−2j−1}|P_{X^⊥}X′|^{−2q}. For fixed X the mean over X′ is ≤ C·n^{(2q−2j−1)/2}·n^{−q} = Cn^{−j−1/2} by Hölder, Lemma 1 and (F2). Multiply by |X|^{−1}, take the mean, divide by (𝐄|X|^{−1})² and use 𝐄|X|^{−1} ≥ (𝐄|X|²)^{−1/2} ≥ cn^{−1/2}. ∎

## 2. The kernel of ‖ΔRf‖²

**Lemma 4.** Let ν = n−4 ≥ 6 and a_j = binom(2j,j)4^{−j}. For even f ∈ L²(σ)
 ‖ΔRf‖₂² = Σ_kλ_k²r_k²‖P_kf‖₂² = ω_n∬ f(w)f(w′)Σ_{j≥0}e_jt^{2j}dσdσ, e_j = a_j(4j²ν² − (8j²+12j+2)ν + 1), ω_n → 1.
Here 0 ≤ e_j ≤ 4j²n² for j ≥ 1. For every even f ≥ 0 in L² we have
 Σ_{k≥4}λ_k²r_k²‖P_kf‖² ≤ λ₄²r₄²‖P₄f‖² + λ₆²r₆²‖P₆f‖² + Cn²∬ f(w)f(w′)t⁸(1−t²)^{−3}dσdσ, (2.1)
 Σ_{k≥8}λ_k²r_k²‖P_kf‖² ≤ Cn²∬ f(w)f(w′)t⁸(1−t²)^{−3}dσdσ. (2.2)
Moreover λ_k|r_k| is decreasing in even k ≥ 4, λ₄|r₄| ≤ C/n, λ₆|r₆| ≤ C/n².

*Proof.* The joint density at 0 of (⟨u,w⟩,⟨u,w′⟩), u uniform on S, is const·(1−t²)^{−1/2}. So ‖Rf‖² = ω_n∬ ff′Φ(t), Φ = (1−t²)^{−1/2} = Σa_jt^{2j}. On functions of t = ⟨w,w′⟩, Δ = (1−t²)∂² − (n−1)t∂. So −Δt^{2j} = 2j(n+2j−2)t^{2j} − 2j(2j−1)t^{2j−2}. With a_{j+1} = a_j(2j+1)/(2j+2) the coefficients of −ΔΦ are a_j(2jν−1), and those of Δ²Φ are
a_j[2j(ν+2j+2)(2jν−1) − (2j+1)²(2(j+1)ν−1)] = a_j[4j²ν² − (8j²+12j+2)ν + 1]. For j ≥ 1, 8j²+12j+2 ≤ 22j², so e_j ≥ 0 if ν ≥ 6, and e_j ≤ 4j²ν². The series is integrable against the law of t for large n.
The kernel t^{2j} is positive definite: t^{2j} = Σ_{k≤2j}c_{jk}Z_k(t), Z_k the reproducing kernel of H_k, c_{jk} ≥ 0. So λ_k²r_k² = ω_nΣ_{j≥k/2}e_jc_{jk} for k ≥ 2, with nonnegative terms. In Σ_{k≥4}λ_k²r_k²‖P_kf‖² = ω_nΣ_{j≥2}e_jΣ_{4≤k≤2j}c_{jk}‖P_kf‖² the terms with j = 2, 3 have only k = 4, 6 and are together at most the first two terms in (2.1). For j ≥ 4 we use Σ_kc_{jk}‖P_kf‖² = ∬ ff′t^{2j} and Σ_{j≥4}4j²n²t^{2j} ≤ Cn²t⁸(1−t²)^{−3}. In (2.2) only j ≥ 4 occurs. Finally λ_{k+2}|r_{k+2}|/(λ_k|r_k|) = (k+2)(k+1)(k+n)/(k(k+n−2)(k+n−1)) ≤ 1 for n ≥ 10. ∎

By Lemma 2, G−1 = R P_{≥4}r (r is even, P₂r = 0). So ‖G−1‖₂ ≤ ‖ΔG‖₂/λ₄ and ‖∇G‖₂² ≤ ‖ΔG‖₂²/λ₄, λ₄ = 4(n+2). All these numbers are finite, since r is bounded.

## 3. Energy inequality

Let L = IK. Up to the factor E A_K, which plays no role, ρ_L = G. Let D = log(h_L/ρ_L) ≥ 0. By Busemann's theorem L is convex; by Corollary 3(i) L lies between two balls with bounded ratio, so 0 ≤ D ≤ C.

**Lemma 5.** (i) |L||L°| ≥ κ_n²·exp(−n·E D). (ii) E D ≤ C‖∇G‖₂² + C·E(D|ΔG|). (iii) E D ≤ C‖ΔG‖₂².

*Proof.* (i) |L| = κ_nE G^n, |L°| = κ_nE h_L^{−n} = κ_nE G^{−n}e^{−nD}; use Jensen's inequality twice.
(ii) Let N = 1/ρ_L be the norm with unit ball L. For almost all u ∈ S the convex functions N and h_L are differentiable at u. Then ∇N(u) ∈ L° and ∇h_L(u) ∈ L, so ⟨∇N(u),∇h_L(u)⟩ ≤ 1. With ψ = log N, φ = log h_L on S this reads e^{ψ+φ}(1+⟨∇ψ,∇φ⟩) ≤ 1 (∇ is now the gradient on S), and ψ+φ = D. Hence
 1−e^{−D} ≤ −⟨∇ψ,∇φ⟩ = |∇ψ|² − ⟨∇ψ,∇D⟩.
Here ψ = −log G is in W^{2,2}(S) and Lipschitz, D is Lipschitz. We integrate by parts: E(1−e^{−D}) ≤ E|∇log G|² + E DΔψ, Δψ = −ΔG/G + |∇G|²/G². Since D ≤ C and G ≥ c, (ii) follows.
(iii) E D|ΔG| ≤ (E D²)^{1/2}‖ΔG‖₂ ≤ C(E D)^{1/2}‖ΔG‖₂, and ‖∇G‖₂ ≤ ‖ΔG‖₂. ∎

## 4. A priori bounds (every K)

Put x = n log G and
 **m = n·E D + E x².**
By Lemma 5(iii) and Lemma 4, with G ≥ c,
 m ≤ C n‖ΔG‖₂². (4.1)

**Lemma 6.** ‖ΔG‖₂² ≤ C(log n)²/n, E D ≤ C(log n)⁴/n², and m ≤ C(log n)⁴/n.

*Proof.* Let g₄ = ΔP₄G, g₆ = ΔP₆G, g₈ = Σ_{k≥8}ΔP_kG.
*g₈.* By (2.2) for f = r and Corollary 3(ii), ‖g₈‖₂² ≤ Cn²·n^{−4}.
*g₆.* ‖P₆r‖² = ∬ rr′Z₆(t), and the explicit Gegenbauer polynomial gives |Z₆(t)| ≤ Cn³Σ_{i≤3}(nt²)^i; so ‖P₆r‖² ≤ Cn³ and ‖g₆‖₂² ≤ Cn^{−4}n³ = C/n.
*g₄.* Let Y ∈ H₄, ‖Y‖₂ = 1, Y(x) = Θ(x,x,x,x) with a symmetric traceless 4-tensor Θ. Comparing E Y(Γ)² for a Gaussian vector Γ we get 24‖Θ‖² = n(n+2)(n+4)(n+6), ‖Θ‖ ≤ Cn². We have ∫ rY dσ = 𝐄|X|^{−5}Y(X)/𝐄|X|^{−1}, and |Y(X)| ≤ |X|·|Θ(X,X,X,·)|. By symmetry 𝐄Θ(X,X,X,·) = 0, so (F4), which holds for nearly isotropic X with another C, gives 𝐄|Θ(X,X,X,·)|² ≤ C log n·𝐄‖Θ(X,X,·,·)‖². Let ξ be a component of Θ(X,X,·,·). By Lemma 2 and tr Θ = 0, 𝐄|X|^{−3}ξ = 0. With h = |X|^{−3}/𝐄|X|^{−3}, 𝐄h² ≤ C, this gives |𝐄ξ| = |𝐄(ξ−𝐄ξ)h| ≤ C(Var ξ)^{1/2}, so 𝐄ξ² ≤ C Var ξ. By (F4) again 𝐄‖Θ(X,X,·,·)‖² ≤ C log n·𝐄‖Θ(X,·,·,·)‖² ≤ C log n‖Θ‖². Altogether 𝐄|X|^{−4}|Θ(X,X,X,·)| ≤ Cn^{−2}·C log n·n² and ∫ rY dσ ≤ C√n·log n. So ‖P₄r‖₂ ≤ C√n log n and ‖g₄‖₂² ≤ C(log n)²/n.
This is the first claim. *Fourth moments:* for Y ∈ H_k, Y(Γ) = |Γ|^kY(Γ/|Γ|) with independent factors, and Gaussian hypercontractivity gives E Y⁴ ≤ 9^k(E Y²)². So E g₄⁴ + E g₆⁴ ≤ C(log n)⁴/n².
In Lemma 5(ii) let κ > 0 be a small constant. Since D ≤ C, E D|ΔG| ≤ κE D + C E|ΔG|1_{|ΔG|>κ}. If |ΔG| > κ, then |ΔG| ≤ 3|g_i| and |g_i| > κ/3 for one i. So E|ΔG|1_{|ΔG|>κ} ≤ C(E g₄⁴+E g₆⁴+E g₈²) ≤ C(log n)⁴/n². Since ‖∇G‖₂² ≤ ‖ΔG‖₂²/(4n), the second claim follows. Finally E x² ≤ Cn²‖G−1‖₂² ≤ C‖ΔG‖₂². ∎

With Lemma 5(i) this is again fact (b).

## 5. Solutions are close to a ball, with a quadratic error

Now we use the hypothesis dS_K = const·G^{n+1}dσ. In this section we scale K so that |K| = κ_n; this does not change r, G, D, x, m. Let a = ρ^n, so E a = 1.

**Lemma 7.** There are b₀ ∈ [1, e^m] and even functions f_s, f_L with a/b₀ = 1+f_s+f_L, ‖f_s‖₂² ≤ Cm, |f_s| ≤ e³, f_L ≥ 0, ‖f_L‖₁ ≤ Cm; precisely f_s = min(a/b₀,e³)−1, f_L = (a/b₀−e³)₊.

*Proof.* *Step 1: a body M and Minkowski's inequality.* Let dq = G^ndσ/E G^n. For every convex body Q
 E_q(h_QG)/E_q(h_KG) = V₁(K,Q)/|K| ≥ (|Q|/|K|)^{1/n}. (5.1)
Define τ > 0 and χ by e^χ = τh_KG, E_qe^{−nχ} = 1, that is τ^n = E h_K^{−n}/E G^n. Let M be the body with support function 1/(τG); it is a multiple of L°. So h_K = e^χh_M. We have |L| = κ_nE G^n (normalization ρ_L = G) and |K°| = κ_nE h_K^{−n}, so |M| = τ^{−n}|L°| = |L||L°|/|K°|. By Jensen, E_qe^χ ≥ 1; put δ = n log E_qe^χ ≥ 0. (5.1) with Q = M gives |M| ≤ |K|e^{−δ}. On the other hand |M|/|K| = |L||L°|/(|K||K°|) ≥ |L||L°|/κ_n² ≥ e^{−nE D} by Blaschke–Santaló and Lemma 5. So
 e^{−m}|K| ≤ |M| ≤ |K|, 0 ≤ δ ≤ m. (5.2)
Let Θ(χ) = e^{−nχ}−1+n(e^χ−1) ≥ 0. Then E_qΘ(χ) = n(e^{δ/n}−1) ≤ 2m. With s = nχ: Θ ≥ s²/2 for s ≤ 0; Θ ≥ e^{−s}−1+s ≥ c·min(s²,s) for s ≥ 0, and n(e^χ−1) ≤ CΘ for s ≥ 1.

*Step 2: the bodies Q_t = conv(K∪tM).* h_{Q_t} = max(h_K,th_M), so (5.1) reads (|Q_t|/|K|)^{1/n} ≤ E_q max(e^χ,t)/E_qe^χ.
For t ≤ 1 the right side is ≤ 1+E_q(t−e^χ)₊. Since |Q_t| ≥ |K|+|tM∖K|, we get |tM∖K| ≤ |K|(e^{y_t}−1), y_t = nE_q(t−e^χ)₊ ≤ (E_qn²χ²1_{χ<0})^{1/2} ≤ C√m ≤ 1 for large n (Lemma 6).
For t ≥ 1 the right side is ≤ t(1+E_q(e^χ−t)₊). Since |Q_t| ≥ t^n|M|+|K∖tM|, (5.2) gives |K∖tM| ≤ t^n|K|(e^{z_t}−e^{−m}), z_t = nE_q(e^χ−t)₊ ≤ C√m ≤ 1.
Let b = ρ_M^n and v = log(b/a). Then |tM∖K| = κ_nE(t^nb−a)₊ and |K∖tM| = κ_nE(a−t^nb)₊. So for 0 ≤ s ≤ 1
 E(e^{−s}b−a)₊ ≤ 2y_{exp(−s/n)}, E(a−e^sb)₊ ≤ e^s(2z_{exp(s/n)}+m).
Integrate over s ∈ [0,1]. On the right, ∫₀¹n(e^{−s/n}−e^χ)₊ds ≤ min(n²χ²,n|χ|) for χ < 0, and ∫₀¹n(e^χ−e^{s/n})₊ds ≤ CΘ(χ) for χ > 0. So both right sides are ≤ Cm. On the left, ∫₀¹(e^{−s}b−a)₊ds ≥ c·b·min(v²,1) for v > 0; and ∫₀¹(a−e^sb)₊ds ≥ c·b v² for −1 ≤ v ≤ 0, ≥ c·a for v < −1. Hence
 E b·min(v²,1)1_{v>0} + E b v²1_{−1≤v≤0} + E a1_{v<−1} ≤ Cm. (5.3)

*Step 3: M and the ball.* ρ_M = 1/(τh_L) = 1/(τGe^D), so b = b₀e^{−y}, b₀ = τ^{−n}, y = x+nD. We have E G^n ≥ (E G)^n = 1 and E h_K^{−n} = |K||K°|/κ_n² ≤ 1, so b₀ ≥ 1. By (5.2) 1 ≥ E b = b₀E e^{−y} ≥ b₀e^{−E y}, and E x = nE log G ≤ 0, so E y ≤ nE D ≤ m and b₀ ≤ e^m. Also E e^{−y} ≤ 1/b₀ ≤ 1, so
 E(e^{−y}−1+y) ≤ E y ≤ m. (5.4)

*Step 4: conclusion.* a/b₀ = e^{−v−y}. Let 𝒜 = {|v| ≤ 1, |x| ≤ 1, nD ≤ 1}. On 𝒜, |v+y| ≤ 3, b ≥ e^{−2}, and |f_s|² = |a/b₀−1|² ≤ C(v²+x²+nD); by (5.3) E|f_s|²1_𝒜 ≤ Cm. Outside 𝒜, |f_s| ≤ e³, and σ(𝒜^c) ≤ E x²+nE D+e²E b1_{|v|>1} ≤ Cm by (5.3) (note b ≤ a if v < −1). If a/b₀ > e³, then v < −1 or y < −2. So E f_L ≤ E a1_{v<−1} + e·E e^{−y}1_{y<−2} ≤ Cm by (5.3) and (5.4), because e^{−y} ≤ C(e^{−y}−1+y) for y < −2. ∎

**Corollary.** ‖a−1‖₁ ≤ C√m. And r = N^{−1}(1+f₁′+f₂′) with a constant N ∈ [½,2], |f₁′| ≤ |f_s|, 0 ≤ f₂′ ≤ f_L, f₂′/N ≤ r. (Take p = 1−1/n, f₁′ = min(a/b₀,e³)^p−1, f₂′ = ((a/b₀)^p−e^{3p})₊ and use |ξ^p−1| ≤ |ξ−1|, ξ^p−η^p ≤ ξ−η for ξ ≥ η ≥ 1.)

## 6. Contraction

**Lemma 8.** For a solution K in the position of Lemma 2, ‖ΔG‖₂² ≤ C n^{−2}m.

*Proof.* (i) *Low degrees.* Let k ∈ {4,6}, Y ∈ H_k, ‖Y‖₂ = 1. Then ∫ rY²dσ ≤ C. To see this let X be nearly isotropic as in Lemma 2. The law of X/|X| has the density a with respect to σ. So P(|Y(X/|X|)| > 3) ≤ 1/9+‖a−1‖₁ ≤ 1/8 + 1/8 for large n, by the corollary and Lemma 6. Also P(|X| > C√n) ≤ 1/8. So |Y(X)| ≤ 3(C√n)^k with probability ≥ ½, and (F3) gives 𝐄Y(X)⁴ ≤ Cn^{2k}. Hence ∫ rY² = 𝐄|X|^{−1−2k}Y(X)²/𝐄|X|^{−1} ≤ C√n(𝐄|X|^{−2−4k})^{1/2}(𝐄Y(X)⁴)^{1/2} ≤ C.
(ii) By Lemma 2 and the corollary ΔG = ΔRP_{≥4}(f₁+f₂), f₁ = f₁′/N, f₂ = f₂′/N, with ‖f₁‖₂² ≤ Cm, 0 ≤ f₂ ≤ r, ‖f₂‖₁ ≤ Cm. By Lemma 4, ‖ΔRP_{≥4}f₁‖₂ ≤ (C/n)‖f₁‖₂ ≤ (C/n)√m. For f₂ we use (2.1). For k = 4, 6 and unit Y ∈ H_k, |∫ f₂Y| ≤ ‖f₂‖₁^{1/2}(∫ rY²)^{1/2} ≤ C√m, so ‖P_kf₂‖² ≤ Cm, and the first two terms are ≤ Cn^{−2}m. In the last term, by the Cauchy–Schwarz inequality and f₂ ≤ r,
 ∬ f₂f₂′t⁸(1−t²)^{−3} ≤ ‖f₂‖₁·(∬ rr′t^{16}(1−t²)^{−6})^{1/2} ≤ Cm·n^{−4}
by Corollary 3(ii) with j = 8, q = 6. So the last term is ≤ Cn²·n^{−4}m. ∎

## 7. End of the proof of Theorem 3

By Lemma 8 and (4.1), ‖ΔG‖₂² ≤ Cn^{−2}m ≤ (C/n)‖ΔG‖₂². For large n this gives ΔG = 0 and G = 1. So A_K is constant, dS_K/dσ is constant, and K is a ball by Minkowski's uniqueness theorem. The original body is a linear image of a ball. ∎

## 8. Where the hypothesis and the size of n are used

The hypothesis enters only in (5.1): the surface area measure of K is a multiple of G^{n+1}σ. The proof is a proof by contraction with factor C/n; no compactness and no regularity of K is used. The constant n₀ depends on the constants in (F1)–(F4).

## 9. Remarks

1. *Fact (a) by the same proof.* If h_KA_K is constant, then K = M up to a factor, (5.3) is trivial (v = const), and Lemma 7 (Steps 3, 4), Lemma 8 and Section 7 give that K is an ellipsoid. In detail: scale K so that |K| = κ_n; then h_K = 1/(τG), M = K, a = b = b₀e^{−y} with b₀ = τ^{−n}. By Blaschke–Santaló E e^{−y} = |L°|/κ_n ≤ κ_n/|L| = 1/E G^n ≤ 1, and E e^{−y} ≥ e^{−E y} ≥ e^{−m}; since E a = 1, b₀ ∈ [1,e^m], and (5.4) holds.
2. *Fact (b)* is Lemma 5(i) with Lemma 6.
3. The step |L||L°| ≤ |K||K°| in (5.2) (Minkowski's and Jensen's inequality for a body whose curvature function is a power of a support function) is of the type of Lutwak's inequalities for the curvature image. The new ingredient is to use the same inequality (5.1) for the bodies conv(K∪tM): it turns the small deficit into the bound (5.3) for the radial function of K, with an absolute constant and without a stability theorem.

## 10. Numerical checks (`code_blind_A2/checks.py`, output `checks.txt`)

No proof depends on them. All agree with the text.
- A: the coefficients e_j and the identity λ_k²r_k² = ω_nΣ_je_jc_{jk} for n = 14, 20, 40, 100 and k = 0, …, 10; signs of e_j and c_{jk}; monotonicity of λ_k|r_k|.
- B: the pointwise inequality in the proof of Lemma 5 and Lemma 5(i) for three bodies of revolution L (n = 10, 30, 60).
- C: Section 5 for five bodies of revolution K (n = 12, 30, 60) close to the ball, where G is defined by dS_K = const·G^{n+1}dσ; Section 5 uses only this and the convexity of 1/G, which holds in these cases. Checked: |M| = |L||L°|/|K°|, (5.2), both volume bounds of Step 2 for 11 values of t each, (5.4), and the size of the left side of (5.3), of ‖f_s‖₂² and of ‖ΔG_K‖₂² (G_K the section function of K) in units of m and m/n². These are small perturbations (m < 10^{−3}); the regions with |v| > 1 and f_L ≠ 0 do not occur in them.
- D, E: Monte Carlo illustrations for the cube: the claim in Lemma 2, and ∫ rY₄dσ, which is of order √n, so the bound in Lemma 6 has the right order up to the logarithm.

## 11. Literature (searched 12:26–12:27, after the proofs were written; four web searches)

- Alfonseca, Nazarov, Ryabogin, Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small neighborhood of the Euclidean ball*, arXiv:2101.08384: the statement of Theorem 3 for all n ≥ 3 and bodies close to the ball in the Banach–Mazur distance (depending on n); they also treat the hypothesis as a statement on the surface area measure.
- Milman, Shabelman, Yehudayoff, *Fixed and periodic points of the intersection body operator*, Invent. Math. 241 (2025), 509–558: I²K = cK only for ellipsoids, n ≥ 3. A different equation.
- Lutwak, *On some affine isoperimetric inequalities*, J. Differential Geom. 23 (1986): the curvature image and its inequalities (remark 9.3).
- I found no theorem on the eighth problem for all bodies, in any dimension n ≥ 3. So Theorem 3 is new as far as this short search can tell. No result from a copy of this repository appeared.
