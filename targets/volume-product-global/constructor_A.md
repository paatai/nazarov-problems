Curated by Paata Ivanisvili

# N112: the fifth Busemann–Petty problem has a positive answer in all sufficiently high dimensions

**Target:** volume-product-global (N112 = fifth, N113 = eighth Busemann–Petty problem). **Constructor pass A.** Tuesday 22 December 2026, started 09:25 PT.

**STATUS: PROVED (to be audited)** for n ≥ n₀, n₀ an absolute constant that is not computed. (1) If n ≥ n₀ and K ⊂ ℝⁿ is an origin-symmetric convex body for which h_K(u)·|K∩u^⊥| does not depend on u, then K is an ellipsoid. No smoothness and no closeness to an ellipsoid is assumed. (2) For *every* origin-symmetric convex K ⊂ ℝⁿ, |IK||(IK)°| ≥ (1−C(log n)⁴/n)κ_n². So Conjecture S (|IK||(IK)°| ≥ |K||K°|) holds for all K whose volume product is not within the factor 1−C(log n)⁴/n of that of the ball.
**Not claimed:** anything for a specific dimension; Conjecture S for all bodies; Problem 8 (see the last section).

---

# 1. Claims

> **Notation.** S = S^{n−1}, σ the uniform probability measure on S, E the mean over S. K ⊂ ℝⁿ is an origin-symmetric convex body, h_K, ρ_K the support and the radial function, K° the polar body, |·| volume, κ_m = |B^m|, A_K(u) = |K∩u^⊥| for u ∈ S. IK is the intersection body, ρ_{IK} = A_K on S.
>
> **Theorem 1.** There is an absolute constant n₀ such that for n ≥ n₀ the following holds. If K ⊂ ℝⁿ is an origin-symmetric convex body and h_K(u)A_K(u) = c for all u ∈ S with a constant c, then K is an ellipsoid.
>
> **Theorem 2.** There are absolute constants C, n₁ such that for n ≥ n₁ and every origin-symmetric convex body K ⊂ ℝⁿ
>  |IK||(IK)°| ≥ (1−C(log n)⁴/n)·κ_n².

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemma 1 | a linear position of K, equivalent to the isotropic one | [proved] |
| Lemmas 2, 3 | the measure ρ_K^{n−1}dσ; two positive kernels | [proved] |
| Lemma 4 | the part of degree 4 | [proved], uses the bound P ≤ C log n of Klartag |
| Lemma 5 | the energy inequality for (IK)° | [proved] |
| Theorem 2 | | [proved], from Lemmas 1–5 |
| Theorem 1 | | [proved], from Lemmas 1–5, Section 6 |

**Black boxes** (all published): Busemann's theorem (IK is convex); the Blaschke–Santaló inequality; Borell's lemma (moments of linear functionals of log-concave vectors); the bound for the maximum of an isotropic log-concave density in fixed dimension; (KLS) Klartag's theorem: the Poincaré constant of an isotropic log-concave measure on ℝⁿ is at most C log n (B. Klartag, *Logarithmic bounds for isoperimetry and slices of convex sets*, Ars Inveniendi Analytica 2023, Paper No. 4); (CW) the Carbery–Wright inequality: if X is log-concave in ℝⁿ, Y a polynomial of degree k, p ≥ 1, and P(|Y(X)| ≤ λ) ≥ ½, then (E|Y(X)|^p)^{1/p} ≤ C_{k,p}λ (Math. Res. Lett. 8 (2001), 233–248, Theorem 8). For Theorem 1 any bound P ≤ n^{1/5} instead of C log n would be enough.

**Conventions.** C, c > 0 are absolute constants, C_k, C_{k,q}, … depend only on the indices; they may change from line to line. n is always larger than a suitable constant (depending on the indices k₀, q, which are fixed numbers at the end).

**Idea.** Let r = ρ_K^{n−1}/Eρ_K^{n−1} and G = Rr, R the spherical Radon transform (mean over great subspheres); so A_K is a multiple of G. R multiplies harmonics of degree k by λ_k ~ n^{−k/2}. In the position in which r has no part of degree 2, log-concavity shows for *every* K that S := E|∇G|² ≤ C(log n)²/n². The body M with h_M = 1/G, a multiple of (IK)°, therefore has an almost constant support function in the H¹ sense, and convexity turns this into nE(log h_M − log ρ_M) ≤ C(log n)⁴/n. This is Theorem 2. If K solves Problem 5, then K is a multiple of M. So K itself is almost a ball in the sense of volume; hence r is close to 1, so S is much smaller, so K is much closer to a ball, and so on. A self-improving inequality gives in one step that K is closer to a ball than any fixed power of 1/n; in this range the problem is linear, and the linear operator is a contraction with the factor C/n.

---

# 2. The position

X is uniformly distributed in K. For an even log-concave random vector Z in ℝⁿ with covariance Σ let Z′ be Gaussian, centred, with the same covariance.

**(2.1)** *For integers 1 ≤ k < n: E|Z|^{−k} ≤ C_kE|Z′|^{−k}.* Indeed, let f be the density of Z. By polar coordinates ∫|z|^{−k}f(z)dz = (|S^{n−1}|/|S^{n−k−1}|)·∫_{G_{n,k}}(∫_{F^⊥}f)dν(F), ν the invariant probability measure on the Grassmannian, and ∫_{F^⊥}f is the density at 0 of the projection P_FZ. For an even log-concave density g on ℝ^k with covariance Σ_F one has g(0) ≤ C_k(det Σ_F)^{−1/2}, and for the Gaussian density with this covariance g(0) = (2π)^{−k/2}(det Σ_F)^{−1/2}. The same formula for Z′ gives (2.1).

**(2.2)** *Let s_i² be the eigenvalues of Σ and τ² = Σs_i² = E|Z|². If max s_i² ≤ τ²/(2k+2), then E|Z|^{−k} ≤ C_kτ^{−k}.* Indeed E|Z′|^{−k} = Γ(k/2)^{−1}∫_0^∞t^{k/2−1}∏_i(1+2ts_i²)^{−1/2}dt. With m = k+1, ∏(1+2ts_i²) ≥ 1+(2t)^me_m(s_1²,…,s_n²), and m!·e_m ≥ ∏_{j<m}(τ²−j·max s_i²) ≥ (τ²/2)^m. So the integral is at most ∫t^{k/2−1}(1+c_k(tτ²)^{k+1})^{−1/2}dt = C_kτ^{−k}.

**Lemma 1.** *Let n ≥ n₁. Every origin-symmetric convex body in ℝⁿ has a linear image K such that, with X uniform in K,*
 (P) E[X⊗X|X|^{−3}] = (Λ/n)·Id, Λ = E|X|^{−1}; and c ≤ E⟨X,e⟩² ≤ C for all e ∈ S.

*Proof.* Let X₀ be uniform in a linear image with covariance Id. For T ∈ SL(n) put Λ(T) = E|TX₀|^{−1}; it is finite and continuous in T. Let s_i² be the eigenvalues of TT^t = Cov(TX₀), τ² = Σs_i² ≥ n (as ∏s_i² = 1). By (2.1) with k = 1, Λ(T) ≤ C∫_0^∞t^{−1/2}∏(1+2ts_i²)^{−1/2}dt. For t ≤ 1 the product is ≥ 1+2tτ², for t ≥ 1 it is ≥ ∏2ts_i² = (2t)ⁿ. Hence
 Λ(T) ≤ C(1+log τ)/τ + C2^{−n/2}. (2.3)
Since Λ(Id) ≥ (E|X₀|²)^{−1/2} = n^{−1/2}, (2.3) shows that Λ has a maximum on SL(n), at T₀ say, and that τ ≤ C√n log n for T₀. Let X = T₀X₀, K the corresponding body. For symmetric N with trace 0 the function t ↦ E|e^{tN}X|^{−1} has a maximum at 0, so E⟨NX,X⟩|X|^{−3} = 0 (the second derivative in t of |e^{tN}x|^{−1} is at most C_N|x|^{−1}). This is the first part of (P).
*Upper bound.* Let e ∈ S, s_e² = E⟨X,e⟩². By Borell's lemma E⟨X,e⟩⁴ ≤ Cs_e⁴, and P(|X| > aτ) ≤ a^{−2}; so for a suitable absolute a, E⟨X,e⟩²1_{|X|≤aτ} ≥ s_e²/2, and Λ/n = E⟨X,e⟩²|X|^{−3} ≥ s_e²/(2a³τ³), i.e.
 s_e² ≤ Cτ³Λ/n. (2.4)
With (2.3) and τ ≤ C√n log n this gives s_e² ≤ Cτ²log n/n; so max s_i² is much smaller than τ², and (2.2) with k = 1 improves (2.3) to Λ ≤ C/τ. As Λ ≥ n^{−1/2}, τ ≤ C√n, and (2.4) gives s_e² ≤ Cτ²/n ≤ C.
*Lower bound.* By (2.2) with k = 6 and τ ≥ √n, Λ/n ≤ (E⟨X,e⟩⁴)^{1/2}(E|X|^{−6})^{1/2} ≤ Cs_e²n^{−3/2}. So s_e² ≥ cn^{1/2}Λ ≥ c. ∎

**From now on K is in the position of Lemma 1.** Consequences, for fixed p ≥ 1 and k ∈ ℕ and all u ∈ S:
 E|⟨X,u⟩|^p ≤ C_p, E|X|^p ≤ C_pn^{p/2}, E|X|^{−k} ≤ C_kn^{−k/2}, E|P_{u^⊥}X|^{−k} ≤ C_kn^{−k/2}, Λ ≥ cn^{−1/2}. (2.5)
(Borell's lemma; Minkowski's inequality in L^{p/2}; (2.2) for X and for the log-concave vector P_{u^⊥}X in u^⊥; Jensen's inequality.)
Let P be the Poincaré constant of K: Var F(X) ≤ P·E|∇F(X)|². By (KLS), P ≤ C log n (apply it to Σ^{−1/2}X, Σ = Cov X ≤ C·Id). We may assume P ≥ 1. For F with mean 0, EF⁴ = Var F²+(EF²)² ≤ 4P(EF⁴)^{1/2}(E|∇F|⁴)^{1/2}+P²E|∇F|⁴, so EF⁴ ≤ CP²E|∇F|⁴. For F = |X|²−τ², τ² = E|X|²: EF² ≤ CPn, EF⁴ ≤ CP²n². Consequently, for j = 3, 5,
 E ξ_j² ≤ CP/n, ξ_j := (τ/|X|)^j−1. (2.6)
[With s = |X|²/τ²: |s^{−j/2}−1| ≤ C|s−1| for s ≥ ½; and E s^{−j}1_{s<1/2} ≤ (E s^{−2j})^{1/2}P(|s−1| > ½)^{1/2} ≤ C(E|s−1|⁴)^{1/2} ≤ CP/n.]

---

# 3. The measure rdσ and two kernels

Let ρ = ρ_K, r = ρ^{n−1}/Eρ^{n−1}; so Er = 1. For f ∈ L²(σ), f_k is its projection to the harmonics H_k of degree k, ‖f‖² = Ef², E_k = k(k+n−2). R f(u) is the mean of f over S∩u^⊥; R = λ_k on H_k, λ_k = (−1)^{k/2}(k−1)!!/((n−1)(n+1)⋯(n+k−3)) for even k, λ_k = 0 for odd k. Put
 G = Rr. Then A_K = κ_{n−1}(Eρ^{n−1})·G and EG = 1.

**Lemma 2.** (a) *For Borel functions F ≥ 0 on S: E[rF] = E[F(X/|X|)|X|^{−1}]/Λ.* (b) *E[r w⊗w] = Id/n; so r_2 = 0.* (c) *For u ∈ S and fixed p: E_w[r(w)|⟨w,u⟩|^p] ≤ C_pn^{−p/2} and E_w[r(w)(1−⟨w,u⟩²)^{−p}] ≤ C_p (4p ∈ ℕ).* (d) *c ≤ G ≤ C on S.*

*Proof.* (a) Polar coordinates: ∫_KF(x/|x|)|x|^{−1}dx = |S|·E[Fρ^{n−1}]/(n−1). (b) (a) with F = w⊗w, and (P). (c) By (a) and (2.5), E[r|⟨w,u⟩|^p] = Λ^{−1}E|⟨X,u⟩|^p|X|^{−p−1} ≤ C√n(E|⟨X,u⟩|^{2p})^{1/2}(E|X|^{−2p−2})^{1/2} (for p ∈ ½ℕ; otherwise interpolate), and 1−⟨w,u⟩² = |P_{u^⊥}X|²/|X|² for w = X/|X|, so the second mean is Λ^{−1}E|X|^{2p−1}|P_{u^⊥}X|^{−2p} ≤ C√n(E|X|^{4p−2})^{1/2}(E|P_{u^⊥}X|^{−4p})^{1/2} ≤ C_p. (d) A_K(u)/|K| = f_u(0), f_u the density of ⟨X,u⟩, an even log-concave function with variance s_u² ∈ [c,C]. For such densities 1/12 ≤ f_u(0)²s_u² ≤ ½ (compare with the uniform density of the same maximum, and with f_u(0)e^{−2f_u(0)|t|}). So max G/min G ≤ C, and EG = 1. ∎

**3.1. The kernels.** Let z = 1−t², c_n = ∫_{−1}^1z^{(n−3)/2}dt/∫_{−1}^1z^{(n−4)/2}dt < 1, and
 𝒦₁(t) = c_n[(n−4)z^{−3/2}−(n−3)z^{−1/2}], 𝒦₂(t) = c_n[3(n−4)(n−6)z^{−5/2}−(n−4)(4n−18)z^{−3/2}+(n−3)²z^{−1/2}].
*For f ∈ L^∞(S):* E|∇Rf|² = ΣE_kλ_k²‖f_k‖² = E_wE_{w′}f(w)f(w′)𝒦₁(⟨w,w′⟩) *and* E(ΔRf)² = ΣE_k²λ_k²‖f_k‖² = E_wE_{w′}f(w)f(w′)𝒦₂(⟨w,w′⟩).
*Proof.* R²f(w) is the mean over ζ ∈ S∩w^⊥ of the mean of f over S∩ζ^⊥. For a random w′ chosen in this way ⟨w,w′⟩ has a density proportional to z^{(n−4)/2}, for w′ uniform on S to z^{(n−3)/2}. So R² has the kernel q(⟨w,w′⟩), q = c_nz^{−1/2}. For zonal functions Δq(t) = (1−t²)q″−(n−1)tq′, which gives −Δz^{−a} = 2a(n−3−2a)z^{−a−1}−2a(n−2−2a)z^{−a}. Hence 𝒦₁ = −Δq, 𝒦₂ = −Δ𝒦₁. The singularities at t = ±1 are of the order dist^{−3}, dist^{−5} on a manifold of dimension n−1 > 7, so there are no boundary terms, and −Δ acts on H_k as E_k. ∎

*Taylor coefficients.* As z^{−a} = Σ_m((a)_m/m!)t^{2m} and (3/2)_m = (2m+1)(½)_m, (5/2)_m = ⅓(2m+1)(2m+3)(½)_m, the coefficients of t^{2m} in 𝒦₁/c_n and 𝒦₂/c_n are (½)_m/m! times
 (n−4)(2m+1)−(n−3) and (n−4)(n−6)(2m+1)(2m+3)−(n−4)(4n−18)(2m+1)+(n−3)².
For n ≥ 10 and m ≥ 1 both are **positive** (for m = 1 they are 2n−9 and 4n²−54n+153; for m ≥ 2 use (2m+3)(n−6) ≥ 7(n−6) ≥ 4n−18), and the coefficients are at most n(3/2)_m/m! and 3n²(5/2)_m/m!.

**Lemma 3.** *For every even k₀ ≥ 4 and n ≥ n(k₀):*
 Σ_{k≥k₀}E_kλ_k²‖r_k‖² ≤ C_{k₀}n^{1−k₀/2}, Σ_{k≥k₀}E_k²λ_k²‖r_k‖² ≤ C_{k₀}n^{2−k₀/2}.
*Proof.* E_wE_{w′}f(w)f(w′)⟨w,w′⟩^{2m} = |E f(w)w^{⊗2m}|² ≥ 0 equals Σ_kγ_{m,k}‖f_k‖² with γ_{m,k} ≥ 0, and γ_{m,k} = 0 for k > 2m, because ⟨w,·⟩^{2m} is a polynomial of degree 2m. Let q_m be the Taylor coefficients of 𝒦₁. Then E_kλ_k² = Σ_mq_mγ_{m,k} for all k, and for k ≥ k₀ only m ≥ M := k₀/2 contribute. As q_m, γ_{m,k} ≥ 0 for m ≥ 1,
 Σ_{k≥k₀}E_kλ_k²‖r_k‖² ≤ Σ_{m≥M}q_mΣ_kγ_{m,k}‖r_k‖² = E_wE_{w′}r(w)r(w′)Σ_{m≥M}q_m⟨w,w′⟩^{2m} ≤ C_Mn·E_wE_{w′}r(w)r(w′)t^{2M}(1−t²)^{−3/2}, t = ⟨w,w′⟩,
since (3/2)_{M+i}/(M+i)! ≤ C_M(3/2)_i/i!. By the Cauchy–Schwarz inequality and Lemma 2(c) the mean over w is ≤ C_Mn^{−M}, for each w′; and Er = 1. The second inequality is proved in the same way with 𝒦₂. ∎

**3.2.** For fixed even k: E_kλ_k² ≤ C_kn^{1−k}. For all even k ≥ 4: E_kλ_k² ≤ E_4λ_4² ≤ Cn^{−3}. [With a_k = E_kλ_k², a_{k+2}/a_k = (1+2/k)(1+2/(n+k−2))((k+1)/(n+k−1))². This decreases in n; for n = 8 its logarithm is ≤ 2/k+2/(k+6)−2log((k+7)/(k+1)) ≤ 6/(k+4)−12/(k+4) < 0 for k ≥ 4.]

---

# 4. The part of degree 4, and S = E|∇G|² for every body

**Lemma 4.** ‖r_4‖² ≤ CP²n. *Consequently*
 S := E|∇G|² ≤ CP²n^{−2}. (4.1)

*Proof.* ‖r_4‖ is the supremum of E[rg] over g ∈ H_4 with Eg² = 1. Such g is the restriction to S of a harmonic form T(x) = T(x,x,x,x), T a symmetric 4-tensor on ℝⁿ with all traces 0. For a standard Gaussian vector N, E T(N)² = 4!‖T‖² (‖·‖ is the Hilbert–Schmidt norm of tensors), and E T(N)² = E|N|⁸·Eg². So ‖T‖² = n(n+2)(n+4)(n+6)/24 ≤ Cn⁴. By Lemma 2(a), with τ² = E|X|² ∈ [cn,Cn] and (2.6),
 E[rg] = Λ^{−1}E T(X)|X|^{−5} = Λ^{−1}τ^{−5}(E T(X)+E T(X)ξ_5). (4.2)

(i) *E‖T(X,X,·,·)‖² ≤ CP‖T‖².* Let T_{kl} be the matrix (T_{ijkl})_{ij}, tr T_{kl} = 0. Then E⟨T_{kl}X,X⟩² = Var⟨T_{kl}X,X⟩+(tr T_{kl}Σ)² ≤ 4P·E|T_{kl}X|²+(tr T_{kl}Σ)², Σ = Cov X. The first term is ≤ CP‖T_{kl}‖². By (P), for e ∈ S, Λ/n = E⟨X,e⟩²|X|^{−3} = τ^{−3}(E⟨X,e⟩²+E⟨X,e⟩²ξ_3), and |E⟨X,e⟩²ξ_3| ≤ C(P/n)^{1/2} by (2.6). So with κ = Λτ³/n the operator norm of Σ−κId is ≤ C(P/n)^{1/2}, its Hilbert–Schmidt norm is ≤ CP^{1/2}, and |tr T_{kl}Σ| = |tr T_{kl}(Σ−κId)| ≤ CP^{1/2}‖T_{kl}‖. Sum over k,l.

(ii) *|E T(X)| ≤ CPn^{1/2}‖T‖.* For i = 1,…,n let F_i ∈ H¹(K) be the solution with mean 0 of E⟨∇F_i(X),∇g(X)⟩ = E X_ig(X) for all g ∈ H¹(K); it exists by the Poincaré inequality and Riesz' theorem. E|∇F_i|² = E X_iF_i ≤ (E X_i²)^{1/2}(P·E|∇F_i|²)^{1/2}, so Σ_iE|∇F_i|² ≤ P·E|X|² ≤ CPn. By Euler's relation and ∂_i∂_jT(x) = 12T(x,x,e_i,e_j),
 4E T(X) = Σ_iE X_i∂_iT(X) = Σ_iE⟨∇F_i,∇∂_iT(X)⟩ ≤ (CPn)^{1/2}·12(E‖T(X,X,·,·)‖²)^{1/2} ≤ CPn^{1/2}‖T‖.

(iii) *E T(X)² ≤ C(P³+P²n)‖T‖².* Var T(X) ≤ 16P·E|T(X,X,X,·)|². Each component T(X,X,X,e_l) is odd in X, so it has mean 0 and its variance is ≤ 9P·E|T(X,X,·,e_l)|²; summing over l and using (i) we get Var T(X) ≤ CP³‖T‖². Add (ii).

By (2.6) and (iii), |E T(X)ξ_5| ≤ C(P^{3/2}+Pn^{1/2})(P/n)^{1/2}‖T‖ ≤ CPn^{1/2}‖T‖, as 1 ≤ P ≤ n. So |E[rg]| ≤ Cn^{1/2}·n^{−5/2}·Pn^{1/2}·n² = CPn^{1/2}.

By Lemma 2(b), G = 1+Σ_{k≥4}λ_kr_k, so S = Σ_{k≥4}E_kλ_k²‖r_k‖² ≤ E_4λ_4²‖r_4‖²+Cn^{1−3} ≤ Cn^{−3}·P²n+Cn^{−2}, by Lemma 3 with k₀ = 6 and 3.2. ∎

---

# 5. The energy inequality, and proof of Theorem 2

By Busemann's theorem N(x) = |x|/G(x/|x|) is a norm on ℝⁿ. Let M be the origin-symmetric convex body with h_M = N; it is a multiple of (IK)°. On S put
 ψ = log h_M = −log G, φ = log ρ_M, d = ψ−φ ≥ 0, b = Ed.
By Lemma 2(d), M lies between two balls whose radii have a quotient ≤ C. So d ≤ C, φ and ψ are Lipschitz functions, and |∇φ| ≤ C, |∇ψ| ≤ C almost everywhere. By Lemma 3 (k₀ = 4) ΔG ∈ L²(S), so Δψ = −ΔG/G+|∇G|²/G² ∈ L²(S).

**Lemma 5.** *Let k₀ ≥ 4 be even. Then*
 (a) 1−e^{−d} ≤ ⟨∇ψ,∇φ⟩ *almost everywhere on S;*
 (b) b ≤ CnS;
 (c) b ≤ C_{k₀}(S+(nS)²+n^{1−k₀/4}).

*Proof.* (a) Let w ∈ S be a point where φ and ψ are differentiable. The gradient of h_M at w is x = h_M(w)(w+∇ψ(w)); it is a point of M. The gradient of the gauge ‖·‖_M = h_{M°} at w is y = ρ_M(w)^{−1}(w−∇φ(w)); it is a point of M°. So 1 ≥ ⟨x,y⟩ = e^{d(w)}(1−⟨∇ψ(w),∇φ(w)⟩).

As 0 ≤ d ≤ C, (a) gives d ≤ C(1−e^{−d}) ≤ C⟨∇ψ,∇φ⟩, so
 b ≤ C·E⟨∇ψ,∇φ⟩. (5.1)

(b) The gauge ‖·‖_M is convex and homogeneous of degree 1, so (Δ+n−1)e^{−φ} ≥ 0 on S in the sense of distributions, that is Δφ ≤ n−1+|∇φ|² ≤ Cn (as measures). As d ≥ 0, E|∇φ|² = E⟨∇φ,∇ψ⟩−E⟨∇φ,∇d⟩ = E⟨∇φ,∇ψ⟩+∫d·Δφ ≤ E⟨∇φ,∇ψ⟩+Cnb ≤ CnE⟨∇φ,∇ψ⟩ ≤ Cn(E|∇φ|²)^{1/2}(E|∇ψ|²)^{1/2}. So E|∇φ|² ≤ Cn²E|∇ψ|², and by (5.1) b ≤ C(E|∇ψ|²)^{1/2}(E|∇φ|²)^{1/2} ≤ CnE|∇ψ|² ≤ CnS, since |∇ψ| = |∇G|/G.

(c) E⟨∇ψ,∇φ⟩ = E|∇ψ|²−E⟨∇ψ,∇d⟩ = E|∇ψ|²+E[dΔψ] ≤ CS+C·E[d|ΔG|]. Write ΔG = L+H, L = −Σ_{4≤k<k₀}E_kλ_kr_k, H the rest. By Lemma 3, E[d|H|] ≤ C(EH²)^{1/2} ≤ C_{k₀}n^{1−k₀/4}. For ϑ ∈ (0,1), E[d|L|] ≤ ϑb+CE|L|1_{|L|>ϑ} ≤ ϑb+Cϑ^{−3}E L⁴. L is a spherical polynomial of degree < k₀ with even degrees, so EL⁴ ≤ C_{k₀}(EL²)² with a constant independent of n [multiply the parts by powers of |x|² to get a homogeneous polynomial L̃; for a Gaussian vector N, |N| and N/|N| are independent, so (E L⁴)^{1/4} = (E L̃(N)⁴)^{1/4}(E|N|^{4j})^{−1/4} ≤ 3^{j/2}(E L̃(N)²)^{1/2}(E|N|^{4j})^{−1/4} ≤ 3^{j/2}(EL²)^{1/2}, j = deg L̃, by Gaussian hypercontractivity], and EL² ≤ E_{k₀}·S ≤ C_{k₀}nS. With (5.1), b ≤ C(S+ϑb+C_{k₀}ϑ^{−3}(nS)²+C_{k₀}n^{1−k₀/4}). Take ϑ = 1/(2C). ∎

**Proof of Theorem 2.** The two sides of the inequality are invariant under linear maps of K, so K may be taken in the position of Lemma 1. The volume product of IK is that of (IK)°, so of M. By Jensen's inequality
 |M||M°|/κ_n² = E e^{nφ}·E e^{−nψ} ≥ e^{nEφ−nEψ} = e^{−nb}.
By (4.1) and Lemma 5(c) with k₀ = 12, b ≤ C(P²n^{−2}+P⁴n^{−2}+n^{−2}) ≤ CP⁴n^{−2}, so nb ≤ C(log n)⁴/n. ∎

---

# 6. Proof of Theorem 1

Let K satisfy h_KA_K = const on S. This property is invariant under linear maps, so K may be taken in the position of Lemma 1. Then h_K is a multiple of 1/A_K, so of 1/G = h_M: **K is a multiple of M.** Multiplying K by a constant changes neither (P) nor r, G, d. So we may assume that K = M up to a factor for which Eψ = 0, where now
 ψ = log h_K, φ = log ρ_K, d = ψ−φ, |∇ψ| = |∇G|/G, r = e^{(n−1)φ}/E e^{(n−1)φ}, c ≤ ρ_K ≤ h_K ≤ C. (6.1)
Lemma 5 holds for these functions. By the proof of Theorem 2, nb → 0 as n → ∞, uniformly in K.

**Step 1: K is close to B in volume.** By the Blaschke–Santaló inequality E e^{nφ}·E e^{−nψ} ≤ 1, and E e^{−nψ} ≥ e^{−nEψ} = 1. So E e^{nφ} ≤ 1, while E nφ = −nb. Hence E(e^{nφ}−1−nφ) ≤ nb. As e^t−1−t ≥ c·min(t²,|t|), E min(|nφ|²,|nφ|) ≤ Cnb, so E|nφ| ≤ C(nb)^{1/2}, and
 δ := E|e^{nφ}−1| ≤ E(e^{nφ}−1−nφ)+E|nφ| ≤ C(nb)^{1/2}. (6.2)
Since |x^θ−1| ≤ |x−1| for x ≥ 0, 0 < θ < 1, also E|e^{(n−1)φ}−1| ≤ δ, and E|r−1| ≤ Cδ, E|r_*−1| ≤ Cδ with r_* = e^{nφ}/E e^{nφ}. r_*dσ is the distribution of X/|X|.

**Step 2: the harmonics of r of low degree.** Let q ≥ 2 be an integer, 4 ≤ k < k₀ even. *If δ ≤ c, then* ‖r_k‖ ≤ C_{k,q}δ^{1−1/q}.
Proof. Let g ∈ H_k, Eg² = 1. Then E[rg] = E[(r−1)g] and |E[(r−1)g]| ≤ (E|r−1|)^{1−1/q}(E|r−1||g|^q)^{1/q} ≤ (Cδ)^{1−1/q}(E|g|^q+E r|g|^q)^{1/q}. By hypercontractivity (as in the proof of Lemma 5) E|g|^q ≤ C_{k,q}. Let Y(x) = |x|^kg(x/|x|), a homogeneous polynomial of degree k. By (6.2) P(|g(X/|X|)| > 10) ≤ σ(|g| > 10)+Cδ ≤ 1/100+Cδ ≤ 1/4, and P(|X| > C√n) ≤ 1/4. So P(|Y(X)| ≤ C_kn^{k/2}) ≥ ½, and (CW) gives E|Y(X)|^{2q} ≤ C_{k,q}n^{kq}. By Lemma 2(a) and (2.5)
 E r|g|^q = Λ^{−1}E|Y(X)|^q|X|^{−kq−1} ≤ C√n(E|Y(X)|^{2q})^{1/2}(E|X|^{−2kq−2})^{1/2} ≤ C_{k,q}.

**Step 3: δ is smaller than any power of 1/n.** By Step 2, 3.2 and Lemma 3,
 S = Σ_{k≥4}E_kλ_k²‖r_k‖² ≤ C_{k₀,q}n^{−3}δ^{2−2/q}+C_{k₀}n^{1−k₀/2}. (6.3)
Insert this in Lemma 5(c) and then in (6.2). As δ ≤ 1 and (n·n^{1−k₀/2})² ≤ n^{1−k₀/4},
 δ² ≤ Cnb ≤ C_{k₀,q}(n^{−2}δ^{2−2/q}+n^{2−k₀/4}).
So δ² ≤ 2C_{k₀,q}n^{2−k₀/4} or δ^{2/q} ≤ 2C_{k₀,q}n^{−2}. Fix q = 20 and k₀ = 180. Then for n ≥ n₀
 δ ≤ n^{−19}. (6.4)

**Step 4: K is close to B uniformly.** *For all u ∈ S: |A_K(u)/κ_{n−1}−1| ≤ n^{−8}.*
Proof. By (6.2) and (6.4), |K△B| = κ_nE|e^{nφ}−1| = κ_nδ. Let f(t) = |K∩{⟨x,u⟩ = t}| and g(t) = κ_{n−1}(1−t²)_+^{(n−1)/2}; ∫|f−g|dt ≤ κ_nδ ≤ κ_{n−1}δ. By the Brunn–Minkowski theorem f^{1/(n−1)} is concave on [−h_K(u),h_K(u)]; f is even, so it does not increase on [0,∞).
Lower bound: with s = δ^{1/3}, f(0) ≥ s^{−1}∫_0^sf ≥ g(s)−κ_{n−1}δ/s ≥ κ_{n−1}(1−ns²−δ^{2/3}) ≥ κ_{n−1}(1−Cn^{−11}).
Upper bound: for 0 ≤ t ≤ h_K(u) concavity gives f(t) ≥ f(0)(1−t/h_K(u))^{n−1} ≥ f(0)(1−Cnt), as h_K ≥ c. With s = δ^{1/2}: sf(0)(1−Cns) ≤ ∫_0^sf ≤ sκ_{n−1}+κ_{n−1}δ, so f(0) ≤ κ_{n−1}(1+δ^{1/2})(1−Cnδ^{1/2})^{−1} ≤ κ_{n−1}(1+Cn^{−8.5}).

As h_KA_K is constant and Eψ = 0, Step 4 gives |ψ| ≤ ε on S with ε = Cn^{−8}. As min ρ_K = min h_K and max ρ_K = max h_K, also |φ| ≤ ε.

**Step 5: the linear regime.** We have nε ≤ 1, so |e^{(n−1)φ}−1| ≤ 2n|φ| and E(r−1)² ≤ Cn²Eφ². Now φ = ψ−d, Eψ = 0, ψ is even, 0 ≤ d ≤ 2ε, and the smallest positive eigenvalue of −Δ on even functions is 2n. So by Lemma 5(b) and E|∇ψ|² ≤ CS
 Eφ² ≤ 2Eψ²+2Ed² ≤ n^{−1}E|∇ψ|²+4εb ≤ C(n^{−1}+εn)S ≤ Cn^{−1}S,
hence E(r−1)² ≤ CnS. On the other hand, by 3.2,
 S = Σ_{k≥4}E_kλ_k²‖r_k‖² ≤ Cn^{−3}E(r−1)² ≤ Cn^{−2}S.
For n ≥ n₀ this forces S = 0. So G is constant, A_K is constant, h_K is constant, and K is a ball. ∎

---

# 7. What this settles, and what stays open

- *N112.* The question is asked for every n ≥ 3. Theorem 1 answers it (yes) for all n ≥ n₀. Open: 3 ≤ n < n₀, for bodies that are not linear images of bodies invariant under some O(p)×O(q). The constant n₀ is not computed; it depends on the constants in (KLS), (CW), Borell's lemma and on k₀ = 180, q = 20, and it is large.
- *Conjecture S.* Theorem 2 proves |IK||(IK)°| ≥ |K||K°| for n ≥ n₁ for all K with |K||K°| ≤ (1−C(log n)⁴/n)κ_n². For the remaining K, those that are almost extremal in the Blaschke–Santaló inequality, one needs a stability version of that inequality with constants that are polynomial in n. This is not done here.
- *N113 (Problem 8).* A solution of Problem 8 satisfies |IK||(IK)°| ≤ |K||K°| (sheet N113, item (ii)). So by Theorem 2 every solution in dimension n ≥ n₁ has |K||K°| ≥ (1−C(log n)⁴/n)κ_n². This is only a consequence, not a solution.
- The dimension n = 2 (Radon curves) is no contradiction: the proof needs n large in every section, first of all in E_4λ_4² ≤ Cn^{−3} (for n = 2 all |λ_k| are 1).

*Sanity checks.* (1) The multipliers of 𝒦₁, 𝒦₂ and the signs of the Taylor coefficients were checked by numerical integration (n = 8, 12; k = 0, 2, 4, 6) and in exact arithmetic (n < 200); the inequality of Lemma 5(a) was tested on random norms in ℝ³ (`code_A/check_kernels.py`; not used in the proof). (2) *Cube.* K = [−1,1]ⁿ is in the position of Lemma 1. There log A_K(u) = const−(3/20)Σu_i⁴+… for typical u, so S ≈ C/n²; so (4.1) is sharp up to the logarithm, and |IK||(IK)°|/κ_n² ≥ 1−C/n is consistent with |K||K°|/κ_n² → 0. (3) *Where the equation is used.* For general K the function r is not close to 1; only in Section 6 is K identified with M. (4) *Ellipsoids* are solutions; in the position of Lemma 1 the only ellipsoids are balls, by (P).

---

# 8. Literature

*Read or checked:* the sheets N112, N113; `targets/volume-product-intersection-body/` (local theorem for Conjecture S; Problem 8 in ℝ³); Zhang, arXiv:2611.17926; Fei, DOI 10.5281/zenodo.25217521; bibliographic data of Klartag 2023 (arXiv:2303.14938; Ars Inveniendi Analytica) and Carbery–Wright (Math. Res. Lett. 8 (2001), no. 3, 233–248, DOI 10.4310/MRL.2001.v8.n3.a1). *Searched* on 22 December 2026, 11:21 PT: six arXiv queries (fifth Busemann–Petty problem; intersection body with volume product, with fixed points, with Blaschke–Santaló; polar intersection body; Busemann–Petty problems in high dimensions). Found only the local theorem of Alfonseca, Nazarov, Ryabogin and Yaskin (2021), Reuter (local results for centroid body operators), Spektor (arXiv:2607.09412, stability near the ball) and Fish, Nazarov, Ryabogin and Zvavitch.

*Verdicts.* Theorem 1: NEW AS FAR AS WE CAN TELL (before: near the ball, with a neighbourhood that is not explicit in n; bodies with the symmetry O(p)×O(q)). Theorem 2: NEW AS FAR AS WE CAN TELL.
*Credit.* The two-point formula for E|∇Rr|² is standard harmonic analysis; that intersection bodies are almost round in high dimensions "in most directions" is in the spirit of Klartag's central limit theorem. The construction in Lemma 4(ii) is the Stein kernel of a log-concave measure (Courtade, Fathi and Pananjady). The inequality of Lemma 5(a) is elementary; its use for the pair (IK)°, and the self-improving scheme of Section 6, are new here. The coordinator proposed to look at n ≥ n₀ with the central limit theorem for sections.

---

# 9. What an auditor should attack hardest

1. Lemma 3: that the forms with the kernels ⟨w,w′⟩^{2m} have non-negative multipliers, that all Taylor coefficients of order ≥ 1 of 𝒦₁, 𝒦₂ are positive, and hence that the high degrees are controlled by E_wE_{w′}r r′t^{k₀}(1−t²)^{−3/2}, although r may vary by a factor that is exponential in n.
2. Lemma 1: the maximum of E|TX|^{−1} over SL(n) and the comparison with the isotropic position (in particular (2.1)).
3. Lemma 4(i),(ii): the position (P) is used to bound tr(T_{kl}Σ); the vector fields F_i.
4. Lemma 5(c): the integration by parts with Δψ ∈ L², and that the constants do not depend on n.
5. Section 6, Step 2: reverse Hölder for polynomials with respect to r dσ, from closeness in total variation; Step 3: the exponents.
6. Step 4: closeness of volumes implies closeness of all central sections.

---

# 10. Proposed sheet text (LaTeX)

For N112, header line "Our progress": *in all dimensions n ≥ n₀ (n₀ an absolute constant, not computed) every solution of (1) is an ellipsoid.*

```latex
\item[(xii)] \emph{High dimensions.} \emph{There is an absolute constant $n_0$ such that for $n\ge n_0$ every origin-symmetric convex body $K\subset\R^n$ satisfying (1) is
an ellipsoid.} No smoothness and no closeness to an ellipsoid is assumed; $n_0$ is not computed. Moreover, for every origin-symmetric convex body $K\subset\R^n$,
$n\ge n_0$, $|IK|\,|(IK)^\circ|\ge\bigl(1-C(\log n)^4/n\bigr)\kappa_n^2$; so the inequality of item (iii) holds unless the volume product of $K$ is almost maximal.

\emph{Idea of the proof.} Let $r=\varrho_K^{n-1}$, normalized to mean $1$ on the sphere, and $G=\mathcal Rr$ (mean over great subspheres), so that $|K\cap u^\perp|=\mathrm{const}\cdot G(u)$.
In a linear position that is equivalent to the isotropic one, $r$ has no harmonic part of degree $2$. The quantity $S=\int|\nabla G|^2d\sigma$ is a double integral of
$r(w)r(w')$ against an explicit function of $\langle w,w'\rangle$ whose Taylor coefficients of positive order are all positive. With moment bounds for log-concave
measures this controls all harmonics of degree $\ge6$, and Klartag's bound for the Poincar\'e constant controls the degree $4$: $S\le C(\log n)^2/n^2$ for every $K$. Let $M$ be the
body with support function $1/G$, a multiple of $(IK)^\circ$, and let $\psi$, $\varphi$ be the logarithms of its support function and its radial function. Convexity gives
$1-e^{-(\psi-\varphi)}\le\langle\nabla\psi,\nabla\varphi\rangle$ almost everywhere; integration by parts then bounds $b=\int(\psi-\varphi)d\sigma$ by $C(S+(nS)^2)$ up to a negligible
term, and $|M||M^\circ|\ge\kappa_n^2e^{-nb}$. If $K$ solves (1), then $K$ is a multiple of $M$, and the Blaschke--Santal\'o inequality shows that
$\delta=\int|r-1|d\sigma\le C\sqrt{nb}$ is small. Then the harmonics of $r$ of low degree are at most $C\delta^{1-1/q}$, and one gets
$\delta^2\le C(n^{-2}\delta^{2-2/q}+n^{-q})$, so $\delta\le Cn^{-q}$ for every fixed $q$. Now all central sections of $K$ are almost equal, $K$ is uniformly close to a ball, the
problem is linear, and $S\le Cn^{-2}S$ gives $S=0$.
```

New bibliography entries: B. Klartag, *Logarithmic bounds for isoperimetry and slices of convex sets*, Ars Inveniendi Analytica (2023), Paper No. 4, arXiv:2303.14938; A. Carbery, J. Wright, *Distributional and L^q norm inequalities for polynomials over convex bodies in ℝⁿ*, Math. Res. Lett. 8 (2001), 233–248, DOI 10.4310/MRL.2001.v8.n3.a1.

---

# Errata after the audit (22 December 2026; appended by the recorder, nothing above was changed)

- **E1 (Theorem 2, better error).** (log n)⁴ can be replaced by (log n)²: |IK||(IK)°| ≥ (1−C(log n)²/n)κ_n². In Lemma 5(c) treat the low part L of ΔG as follows. Let B ≥ 2, k₀ = 4B+6, q = 4B, and let b > n^{−B} (otherwise there is nothing to prove). By hypercontractivity and (4.1), (E|L|^q)^{1/q} ≤ C_B(nS)^{1/2} ≤ C_Bn^{−1/2}log n. By Hölder's inequality, 0 ≤ d ≤ C and b^{−1/q} ≤ n^{1/4}, E[d|L|] ≤ C_Bb^{1−1/q}n^{−1/2}log n ≤ C_Bn^{−1/4}(log n)·b, which is absorbed for n ≥ n(B). So b ≤ C_B(S+n^{−B}), and nb ≤ C(log n)²/n. (Blind reconstruction B, Proposition 7(b); blind reconstruction A has another proof of the same exponent. Checked by the auditor.)
- **E2 (Section 10, sheet text, last paragraph).** In "δ² ≤ C(n^{−2}δ^{2−2/q}+n^{−q})" read n^{−2q} for n^{−q}. Section 6 itself is right.
- **E3 (Section 8, credits).** Add M. A. Alfonseca, J. Kim, Canad. J. Math. 67 (2015), 3–27, Theorem 4.1 and Remark 4.2 (for bodies of revolution I²K is close to an ellipsoid in the Banach–Mazur distance if n is large; for IK this is false), and D. Hensley, Proc. Amer. Math. Soc. 79 (1980), 619–625 (IK is within an absolute constant of an ellipsoid).
- **E4 (black box KLS).** The bound for the Poincaré constant is Theorem 1.2 of Klartag's paper together with its formula (1.4).
- **E5 (Lemma 4(ii), a simpler proof).** The fields F_i are not needed: E T(X) = E⟨X,T(X,X,X,·)⟩ ≤ (E|X|²)^{1/2}(E|T(X,X,X,·)|²)^{1/2} ≤ CPn^{1/2}‖T‖, by the first step of (iii). (Both blind reconstructions.)
