Curated by Paata Ivanisvili

# The three-point method cannot cover all pairs (s,d): for large s and large codimension only the trivial decomposition exists

Constructor A. Tuesday 22 December 2026; frozen at 03:05 PT. New results after the freeze of `constructor_A.md` (called [A] below; its notation is used, except where stated). `targets/riesz-square-function/constructor_A.md` is called [I], as in [A].

**Status: PROVED** (to be audited): Theorems 4–6. The finite part (positivity of explicit polynomials) is done in exact rational arithmetic by `code_A2/verify_dual.py` (standard library).
**Not claimed:** anything about the truth of the problems N037, N041, N045, N046, N050, N056 for the pairs of Theorem 6. The result is an obstruction for the *method* of [I] and [A], not for the problems.

**Answer to the question "are all pairs positive?":** No. There is no sequence of positive pairs with s → ∞ and d−s → ∞. For s ≥ 62 and d−s ≥ 36, and for s ≥ 32 and d−s ≥ 60, if p_s is written as a sum over the three vertices of kernels of order s (as in [A]: functions of P,Q,R, homogeneous of degree −s) that are positive semi-definite in the other two points and not larger than C(Mμ)^{−s}, then this is the trivial decomposition into the three terms K(x−y)·K(x−z), K(y−x)·K(y−z), K(z−x)·K(z−y), i.e. nothing more than ∭p_sdν³ = 3∫|R^sν|²dν is obtained.

---

# 1. Statements

> **Definition (dual certificate).** Let 1 < s < d, d an integer, and δ := d−s. A *dual certificate* for (s,d) is a finite real linear combination Φ of the symmetric functions
>  S_a(P,Q,R) = Σ_π P^{−a_{π(1)}}Q^{−a_{π(2)}}R^{−a_{π(3)}} (sum over the distinct permutations of a = (a₁,a₂,a₃)), a_j ∈ (0,δ/2), a₁+a₂+a₃ = δ,
> such that the functions
>  ψ̂_l(τ) = ∫_ℝ∫_{S^{d−1}} Φ(e^t,e^{−t},2cosh t−2ω·e)P_l(ω·e)e^{−iτt} dσ(ω)dt, l = 0,1,2,…
> (e ∈ S^{d−1} fixed, P_l the Gegenbauer polynomial for ℝ^d with P_l(1) = 1) satisfy
>  (D1) ψ̂_l(τ) ≥ 0 for all l ≥ 0 and all real τ, and ψ̂_l(τ) > 0 for some l and some τ ≠ 0; (D2) ψ̂_1(0) = 0.
> It is *strict* if ψ̂_l(τ) > 0 for all (l,τ) ≠ (1,0).
>
> **Theorem 4.** (i) If (s,d) has a dual certificate, then (s,d) is not positive in the sense of [A]; more precisely, there is no kernel B of order s with (A1), (A2) and with b_l ≥ 0 for all l and b_l(τ) > 0 for all l and τ ≠ 0.
> (ii) (Rigidity.) If (s,d) has a strict dual certificate and B is a kernel of order s with (A1), with |B| ≤ C(Mμ)^{−s} (M, μ = longest, shortest side), and with ∬B_x(y,z)ρ(y)ρ(z)dydz ≥ 0 for all real ρ ∈ C_c^∞(ℝ^d∖{x}), then B = c_B·T, T(P,Q,R) = K(x−y)·K(x−z).
>
> **Theorem 5 (propagation).** Let (s,d) be a pair with s = s₀ and d ≥ d₀, or with s ≥ s₀+1 (s real) and d−s ≥ d₀−s₀.
> (i) If (s₀,d₀) is not positive, then (s,d) is not positive. (ii) If (s₀,d₀) has a strict dual certificate, then the rigidity statement of Theorem 4(ii) holds for (s,d).
>
> **Theorem 6.** The pairs of Table 3 have strict dual certificates. In particular no pair (s,d) with s ≥ 62 and d−s ≥ 36, and no pair with s ≥ 32 and d−s ≥ 60, is positive, and there is no sequence of positive pairs (s_k,d_k) with s_k → ∞ and d_k−s_k → ∞.

**Table 3** (strict dual certificates, verified exactly)

| s₀ | d₀ | d₀−s₀ | number of coefficients | not positive (Theorem 5) |
|---|---|---|---|---|
| 31 | 91 | 60 | 48 | s ≥ 32, d−s ≥ 60 |
| 61 | 97 | 36 | 27 | s ≥ 62, d−s ≥ 36 |
| 101 | 202 | 101 | 7 | (contained in the second row; the simplest certificate, printed in Section 5) |

**What is known now about the set 𝒟 of positive pairs.** 𝒟 is a down-set in the coordinates (s, d−s) (with steps ≥ 1 in s, Theorem 3 of [A]). It contains all pairs with s ≤ 13, or d ≤ 50, or d−s ≤ 3, and the rectangles of Table 2 of [A]; it contains no pair with s ≥ 62 and d−s ≥ 36, and none with s ≥ 32 and d−s ≥ 60. So the method gives results for all pairs in which one of the numbers s, d−s is small, and for bounded d; it cannot give them when both are large.

---

# 2. Setup

**2.1. The cylinder.** G := ℝ×S^{d−1} with dG = dt dσ(ω). A function f(t,C), |C| ≤ 2, (t,C) ≠ (0,2), defines the zonal function f(t,2ω·e) on G∖{(0,e)}. Its transform is f̂_l(τ) = ∫_G f(t,2ω·e)P_l(ω·e)e^{−iτt}dG, l ≥ 0. N(l) is the dimension of the space of spherical harmonics of degree l, |S| the area of S^{d−1}. For a kernel B of order s, β(t,C) = B(e^t,e^{−t},2cosh t−C); β is even in t. If (A2) holds, β ∈ L¹(G) and b̂_l = β̂_l = 2πb_l ([A], 2.2). For Φ as in the definition, ψ(t,C) = Φ(e^t,e^{−t},2cosh t−C), also even in t.

**2.2. Notation for the multipliers.** Δ = d/2+1, x_l = (l−1)/2, η = τ/2, c(n) = Γ(Δ−n)/Γ(n−1), G_u = G_u(l,τ) = Γ(x_l+u+iη)/Γ(x_l+Δ−u−iη). To exponents a₁,a₂,a₃ ∈ (0,δ/2) with sum δ belong u_j = (δ+1)/2−a_j ∈ (½,(δ+1)/2); u₁+u₂+u₃ = (δ+3)/2, and a₃ = u₁+u₂−1.

**Lemma 1 (multipliers of the test functions).** ψ ∈ L¹(G). The monomial P^{−a₁}Q^{−a₂}R^{−a₃} has the transform π^{d/2}c(u₁+u₂)·conj(G_{u₁})·G_{u₂}. Hence S_a has the transform
 2π^{d/2}Re[c(u₁+u₂)conj(G_{u₁})G_{u₂}+c(u₂+u₃)conj(G_{u₂})G_{u₃}+c(u₃+u₁)conj(G_{u₃})G_{u₁}] if a₁,a₂,a₃ are distinct; (2.1)
if two or three of them are equal, the right side of (2.1) has to be divided by 2 or by 6.

*Proof.* On the cylinder the monomial is m(t,C) = e^{(a₂−a₁)t}(2cosh t−C)^{−a₃} > 0. 2cosh t−2ω·e ≥ c·dist((t,ω),(0,e))² near (0,e), so m ≤ C dist^{−2a₃} there, and 2a₃ < δ < d. For |t| ≥ 1, m ≤ Ce^{−(a₃−|a₂−a₁|)|t|}, and a₃−|a₂−a₁| = δ−2max(a₁,a₂) > 0. So m ∈ L¹(G).
For (t,ω) ≠ (0,e) we have (2cosh t−C)^{−a₃} = Σ_{n≥0}((a₃)_n/n!)C^n(2cosh t)^{−a₃−n}. By Funk–Hecke, ∫_S(2ω·e)^nP_l(ω·e)dσ = A_{l,n} ≥ 0, with A_{l,l+2k} = 2π^{d/2}(l+2k)!/(k!Γ(l+k+d/2)) and A_{l,n} = 0 otherwise ([A], proof of Lemma 2.4). As |P_l| ≤ 1 and m ≥ 0, for t ≠ 0
  ∫_S m(t,2ω·e)P_l(ω·e)dσ = Σ_{k≥0}((a₃)_{l+2k}/(l+2k)!)A_{l,l+2k}e^{(a₂−a₁)t}(2cosh t)^{−a₃−l−2k},
a series of non-negative functions whose sum is at most ∫_S m(t,·)dσ ∈ L¹(dt). So its Fourier transform may be computed term by term. The Fourier transform of e^{αt}(2cosh t)^{−ν}, ν > |α|, is ½Γ((ν+α−iτ)/2)Γ((ν−α+iτ)/2)/Γ(ν) ([A], proof of Lemma 2.3); here α = a₂−a₁, ν = a₃+n, n = l+2k, and a₃ > |α|. Since a₃+a₂−a₁ = δ−2a₁, the arguments are x_l+u₁−iη+k and x_l+u₂+iη+k. With (a₃)_n/Γ(a₃+n) = 1/Γ(a₃) the sum is
  (π^{d/2}/Γ(a₃))Σ_kΓ(p+k)Γ(q+k)/(k!Γ(r+k)), p = x_l+u₁−iη, q = x_l+u₂+iη, r = l+d/2,
absolutely convergent because r−p−q = d/2−a₃ > 0. By Gauss' formula it is (π^{d/2}/Γ(a₃))Γ(p)Γ(q)Γ(d/2−a₃)/(Γ(r−p)Γ(r−q)), and r−p = x_l+Δ−u₁+iη, r−q = x_l+Δ−u₂−iη. This is π^{d/2}c(u₁+u₂)conj(G_{u₁})G_{u₂}, because c(u₁+u₂) = Γ(d/2−a₃)/Γ(a₃).
The six permutations of a give, in pairs, c(u₁+u₂)(conj(G_{u₁})G_{u₂}+conj(G_{u₂})G_{u₁}) = 2c(u₁+u₂)Re(conj(G_{u₁})G_{u₂}), etc. ∎

---

# 3. Proof of Theorem 4

**Lemma 2 (pairing).** *Let B be a kernel of order s with (A1) and |B| ≤ C(Mμ)^{−s}. Then βψ ∈ L¹(G) and*
  ∫_G βψ dG = c_B·ψ̂_1(0). (3.1)
*(By (A2), |B| ≤ CM^{−s−1}μ^{1−s} ≤ C(Mμ)^{−s}. The kernel T also satisfies |T| ≤ C(Mμ)^{−s}.)*

*Proof.* Consider F := BΦ as a function of (y,z) ∈ ℝ^{2d}, x = 0, P = |y|², Q = |z|², R = |y−z|². F is homogeneous of degree −2s−2δ = −2d. On the unit sphere Σ of ℝ^{2d} at most one of |y|,|z|,|y−z| can be small, and then the other two are ≍ 1. Near |y| = 0: |F| ≤ C|y|^{−s−2max a_j}, and s+2max a_j < s+δ = d; the same holds near |z| = 0 and, in the variable y−z, near y = z. So F ∈ L¹(Σ).
Let N be continuous on ℝ^{2d}∖{0}, positive, homogeneous of degree 2, and let g ≥ 0 on (0,∞) with ∫_0^∞g(r)dr/r = 2. In polar coordinates ∬F(y,z)g(N(y,z))dydz = ∫_ΣF dσ_Σ, whatever N is. Call this number ⟨F⟩.
*Symmetrization.* Take N = P+Q+R. The linear map (y,z) ↦ (−y,z−y) has determinant ±1 and maps the triangle (0,y,z) to (0,−y,z−y), with squared sides |−y|² = P, |z−y|² = R, |z|² = Q; N is invariant. As Φ is symmetric, ⟨BΦ⟩ = ⟨B(P,R,Q)Φ⟩; with the map (y,z) ↦ (z,y) one obtains the other permutations. So 3⟨BΦ⟩ = ⟨(B(P,Q,R)+B(P,R,Q)+B(Q,R,P))Φ⟩ = c_B⟨p_sΦ⟩. The same applied to T (whose vertex sum is p_s) gives 3⟨TΦ⟩ = ⟨p_sΦ⟩. Hence ⟨BΦ⟩ = c_B⟨TΦ⟩.
*The cylinder.* Take N = |y|². With y = pω, z = qω′, t = log(p/q), C = 2ω·ω′ we have P = pqe^t, Q = pqe^{−t}, R = pq(2cosh t−C), hence F = (pq)^{−d}β(t,C)ψ(t,C), dydz = (pq)^{d−1}dpdqdσdσ′, and for fixed p, dq/q = −dt. So ⟨BΦ⟩ = ∫g(p²)dp/p·|S|∫_Gβψ dG = |S|∫_Gβψ dG. T corresponds to T = (pq)^{−s}ω·ω′, i.e. to the function C/2 = P_1(ω·e), so ⟨TΦ⟩ = |S|∫_GP_1(ω·e)ψ dG = |S|ψ̂_1(0). ∎

**Lemma 3 (Parseval with signs).** *Let B be a kernel of order s with (A2) and b_l ≥ 0 for all l. If ψ̂_l ≥ 0 for all l, then*
  ∫_Gβψ dG = (2π|S|)^{−1}Σ_{l≥0}N(l)∫_ℝb̂_l(τ)ψ̂_l(τ)dτ (3.2)
*(all terms on the right are ≥ 0).*

*Proof.* Let k_ε, ε > 0, be the heat kernel of G: k_ε > 0, ∫k_ε = 1, zonal, with transforms e^{−ελ_l(τ)}, λ_l(τ) = τ²+l(l+d−2). For zonal functions on G the convolution is commutative and the transforms multiply (Funk–Hecke). Since |ψ̂_l| ≤ ‖ψ‖₁, the series (2π|S|)^{−1}Σ_lN(l)P_l(ω·e)∫ψ̂_l(τ)e^{−ελ_l(τ)+iτt}dτ converges absolutely and uniformly; it is the continuous function ψ∗k_ε. Hence, by Fubini and since β is even in t,
  ∫_Gβ(ψ∗k_ε)dG = (2π|S|)^{−1}Σ_lN(l)∫b̂_l(τ)ψ̂_l(τ)e^{−ελ_l(τ)}dτ,
which increases to the right side of (3.2) as ε → 0. The left side is ∫_G(β∗k_ε)ψ dG. Put r = dist((t,ω),(0,e)) and β* = (1+r^{1−s})e^{−|t|}. By [A, (2.4)], |β| ≤ Cβ*. The heat kernel satisfies k_ε(g) ≤ Cε^{−d/2}e^{−r(g)²/(5ε)} for 0 < ε ≤ 1, and its marginal in t is the one-dimensional heat kernel. By the standard estimates (r^{−α}∗k_ε ≤ Cr^{−α} near (0,e) for 0 < α < d, here α = s−1; e^{−|t|}∗k_ε ≤ Ce^{−|t|}) we get β*∗k_ε ≤ C₁β* for 0 < ε ≤ 1.
Moreover β*|ψ| ∈ L¹(G): near (0,e) it is at most Cr^{1−s−2max a_j}, and s−1+2max a_j < d−1. β is continuous on G∖{(0,e)}, so β∗k_ε → β there. By dominated convergence ∫(β∗k_ε)ψ → ∫βψ. ∎

**Proof of Theorem 4(i).** Let Φ be a dual certificate and B a kernel as in (i). By (3.1), (D2) and (3.2), Σ_lN(l)∫b̂_lψ̂_ldτ = 2π|S|c_Bψ̂_1(0) = 0. All terms are ≥ 0, so b̂_lψ̂_l = 0 for all l and τ (both are continuous). By (D1) there are l and τ₀ ≠ 0 with ψ̂_l(τ₀) > 0, and b̂_l(τ₀) = 2πb_l(τ₀) > 0: a contradiction. (By (A3) every positive pair has such a kernel.) ∎

**Proof of Theorem 4(ii).** Let B be as in (ii). Now β may be of order r^{−s} near (0,e) and is only bounded for |t| ≥ 1. The hypothesis means ∬β(t−t′,2ω·ω′)h(t,ω)h(t′,ω′)dG dG ≥ 0 for h ∈ C_c^∞(G) (take h(t,ω) = e^{(d−s)t}ρ(x+e^tω)). By approximation the same holds for h∗k_{ε/2} (which decays faster than exponentially in t; β is bounded for |t| ≥ 1 and locally integrable). Since zonal functions commute and k_ε = k_{ε/2}∗k_{ε/2}, the form of β_ε := β∗k_ε at h is the form of β at h∗k_{ε/2}. So β_ε is a continuous, bounded, zonal, positive definite function on G. By Bochner's theorem for the Gelfand pair (ℝ×SO(d),SO(d−1)) there are positive measures ν_l^ε on ℝ with Σ_lν_l^ε(ℝ) < ∞ and β_ε(t,ω) = Σ_lP_l(ω·e)∫e^{iτt}dν_l^ε(τ). Since β_ε∗k_{ε′} = β_{ε′}∗k_ε, dν_l^ε = e^{−ελ_l}dν_l with a positive measure ν_l that does not depend on ε.
By Fubini ∫_Gβ_εψ dG = Σ_l∫ψ̂_l(τ)e^{−ελ_l(τ)}dν_l(τ) → Σ_l∫ψ̂_ldν_l (monotone convergence). As in the proof of Lemma 3, with β* = 1+r^{−s} (|β| ≤ Cβ*, β*∗k_ε ≤ C₁β* because s < d, and β*|ψ| ∈ L¹(G) because s+2max a_j < d), the left side tends to ∫_Gβψ dG = c_Bψ̂_1(0) = 0 (Lemma 2). So ∫ψ̂_ldν_l = 0 for all l. By strictness ν_l = 0 for l ≠ 1 and ν_1 = m·δ_0 with m ≥ 0. Hence β_ε(t,ω) = me^{−ελ_1(0)}P_1(ω·e), and with ε → 0, β(t,C) = mC/2, i.e. B = mT. By (A1), m = c_B. ∎
(If B also satisfies (A2), then B = 0, because T does not satisfy (A2): |T| ≍ μ^{−s} as x → y, while (A2) allows only μ^{1−s}.)

---

# 4. Dual certificates as polynomials

**4.1.** Let 0 ≤ sh ≤ 2 be an integer, u₀ = ((δ+3)/2−sh)/3 and u_i = u₀+i for i ∈ ℤ. Consider triples t = (i,j,k), i ≤ j ≤ k, of integers with i+j+k = sh and u_i > ½ (so that all exponents a = (δ+1)/2−u lie in (0,δ/2), 2.2). Let m be the smallest index that occurs. Since G_{u+1} = (x_l+u+iη)(x_l+Δ−1−u−iη)G_u and (x_l+u)(x_l+Δ−1−u) = X_l+u(h−u), with h = d/2 and X_l = (l−1)(l+d−1)/4,
  G_{u_{i+1}} = A_iG_{u_i}, A_i = X_l+e+u_i(h−u_i)+iη(h−2u_i), e = η² = τ²/4. (4.1)
Put ρ(n) = c(2u₀+n)/c(2u₀) (so ρ(n+1)/ρ(n) = 1/((h−2u₀−n)(2u₀+n−1))), Rot(t) = the set of the distinct cyclic rotations of t, and
  Q_t(X,e) = Σ_{(a,b,c)∈Rot(t)}ρ(a+b)·∏_{m≤j<min(a,b)}|A_j|²·Re∏_{min(a,b)≤j<max(a,b)}A_j. (4.2)
Q_t is a polynomial in X and e with rational coefficients (if s is rational). By Lemma 1, for real κ_t, the symmetric function Φ = Σ_tκ_tε_tS_{a(t)} (ε_t = ½, 1, 1 if t has three, two or one distinct entries, respectively) has the transforms
  ψ̂_l(τ) = π^{d/2}c(2u₀)|G_{u_m}(l,τ)|²·P(X_l,τ²/4), P = Σ_tκ_tQ_t. (4.3)
The factor in front is positive for all l ≥ 0 and τ: c(2u₀) > 0 if 1 < 2u₀ < Δ (which the program checks; it holds for sh = 0), and x_l+u_m > 0. X_1 = 0. **So Φ is a strict dual certificate if and only if**
  P(0,0) = 0 and P(X_l,e) > 0 for all integers l ≥ 0 and e ≥ 0, (l,e) ≠ (1,0). (4.4)

**4.2. Verification.** `code_A2/verify_dual.py` reads the data (s, d, sh, κ_t) from `code_A2/certificates_dual.json`, computes P by (4.2) in exact rational arithmetic and checks (4.4): P(0,0) = 0; for l = 0,…,5 the polynomial e ↦ P(X_l,e) (for l = 1: P(0,e)/e) has a positive value at 0, a positive leading coefficient and no zero in (0,∞) (Sturm's theorem); for l ≥ 6 it shows P(X,e) > 0 for all real X ≥ X_6 and e ≥ 0. For this the quadrant is divided into boxes [x₀,x₁)×[e₀,e₁) (x₁, e₁ may be ∞). For each box the substitution X = (x₀+x₁y)/(1+y) (or X = x₀+y if x₁ = ∞), and the same for e, turns P, multiplied by the powers of 1+y that clear the denominators, into a polynomial with non-negative coefficients and positive constant term. This shows P > 0 on the box. The boxes cover the quadrant; since each box contains its lower edges, every point is in a box.
The output is `code_A2/verify_dual.out`.

**4.3. Proof of Theorem 5.** (i) Let (s,d) be positive. If s = s₀ and d > d₀, then (s₀,d₀) is positive by Theorem 3(i) of [A]. If s ≥ s₀+1 and d−s ≥ d₀−s₀, let j = s−s₀ ≥ 1. Then d−d₀ ≥ j ≥ 1, so (s₀,d₀) = (s−j,d₀) is positive by Theorem 3(ii) of [A].

(ii) Let B be a kernel of order s as in Theorem 4(ii), positive semi-definite in dimension d. *Case s = s₀.* B, as a function of P,Q,R, is positive semi-definite in dimension d₀ as well: the proof of Lemma 3.1 of [A] (functions concentrated near ℝ^{d₀} ⊂ ℝ^d) uses only |B_0(Y,Z)| ≤ C(1+|Y−Z|^{−s}) on compact subsets of ℝ^d∖{0} and s < d₀. By Theorem 4(ii) for (s₀,d₀), B = c_BT.
*Case s ≥ s₀+1.* Let j = s−s₀ ≥ 1 and j′ = d−d₀ ≥ j. If j = 1, restrict B first to dimension d₀+1 (as in the first case; s < d₀+1), so that j′ = 1. Then:
 (a) By Lemma 3.2 of [A] with A = E = s > j, I_jB converges absolutely and |I_jB| ≤ C(Mμ)^{−s₀}. By the proof of Lemma 3.3 of [A], I_jB is a kernel of order s₀ with (A1) with c = c_Bπ^jΓ(H₀)²Γ(H)^{−2}, H₀ = (s₀+1)/2, H = (s+1)/2.
 (b) By the proof of Lemma 3.4 of [A], for f ∈ C_c^∞(ℝ^{d₀}∖{0}), ∬I_jB f f = κΣ_i∬_{ℝ^d×ℝ^d}B_0(Y,Z)f(y)g_i(t)f(z)g_i(t′)dYdZ (Y = (y,t), Z = (z,t′)), absolutely convergent, all terms ≥ 0, g_0(t) = |t|^{−(j′−j)}. (For j = 1 there is one term, g_0 = 1.) So I_jB is positive semi-definite in dimension d₀, and by Theorem 4(ii) for (s₀,d₀), I_jB = c′T_{s₀}, where T_{s₀} is the kernel T for s₀.
 (c) Let h be a real harmonic homogeneous polynomial of degree l on ℝ^{d₀}, φ ∈ C_c^∞(0,∞) and f(y) = φ(|y|)h(y)|y|^{−l}. Then ∬T_{s₀}ff = |∫y|y|^{−s₀−1}f(y)dy|² = 0 if l ≠ 1, or if l = 1 and ∫_0^∞φ(r)r^{d₀−1−s₀}dr = 0. In these cases every term in (b) is 0, in particular the one with g_0.
 (d) By the proof of Theorem 4(ii) (before the dual certificate is used), there are positive measures ν_l on ℝ with ∬B_0ρρ = Σ_{l,m}(|S^{d−1}|/N(l))∫|ρ̂_{lm}(τ)|²dν_l(τ), ρ̂_{lm}(τ) = ∫|y|^{−s−iτ}Y_{lm}(y/|y|)ρ(y)dy, for ρ ∈ C_c^∞(ℝ^d∖{0}), hence also for bounded ρ with compact support in ℝ^d∖{0}. Apply this to ρ = f g_0 1_{1/N<|t|<N} and keep only the spherical harmonic Y_{lm} = c h(y)/|Y|^l (h is harmonic on ℝ^d). As N → ∞, by Fatou's lemma and (c), ∫|γ_l(τ)|²|∫_0^∞φ(r)r^{d₀−1−s₀−iτ}dr|²dν_l(τ) = 0 with γ_l(τ) ≠ 0 as in Lemma 3.4 of [A].
  If l ≠ 1, this holds for all φ, so ν_l = 0. If l = 1, it holds for all φ with ∫φ(r)r^{d₀−1−s₀}dr = 0, so ν_1 is supported in {0}. As in the proof of Theorem 4(ii) it follows that B = mT and m = c_B. ∎

**4.4. Proof of Theorem 6.** (4.4) for the pairs of Table 3 is verified by the program. Apply Theorem 4(i), or Theorem 5(i). A sequence of pairs with s_k → ∞, d_k−s_k → ∞ has members with s_k ≥ 62, d_k−s_k ≥ 36. ∎

---

# 5. The simplest certificate

(s,d) = (101,202), δ = 101, sh = 0, u₀ = 52/3, seven triples:

| t | (−2,−2,4) | (−2,−1,3) | (−2,0,2) | (−2,1,1) | (−1,−1,2) | (−1,0,1) | (0,0,0) |
|---|---|---|---|---|---|---|---|
| κ_t | 617/10000 | −1449/5000 | −323/1000 | 4971/10000 | 167/200 | determined by P(0,0) = 0 | 1977/1000 |

P has degree 6, and the verification needs 9 boxes.

---

# 6. Checks

1. *Formula of Lemma 1* [numerical]: direct two-dimensional quadrature of the monomials for (d,δ) = (9,4.7), (12,6.5), l = 0,1,2, τ = 0, 0.7, 2.3 agrees with the Gamma-function formula (relative error 10⁻¹⁴ to 3·10⁻⁶; the larger ones for an exponent close to δ/2, where the integrand decays slowly).
2. *Identities (3.1), (3.2)* [numerical]: for the kernel of [I] and for the form of order 5 of [A, Prop. 4.1] (c_B = 8) and test functions with three different exponents, (s,d) = (5,9), (5,12): Σ_lN(l)∫b̂_lψ̂_ldτ and 2π|S|c_Bψ̂_1(0) agree up to the truncation error (relative 5·10⁻⁶ to 7·10⁻⁴ with cut-offs l < 1500 and |τ| ≤ 800 or 1500; with smaller cut-offs the difference is larger, and it decreases as expected). This tests the symmetrization, the multipliers of B, and Lemma 1 at the same time.
3. *Consistency with [A]:* at the positive pairs (15,56), (21,53), (37,53) linear programming on a grid finds no dual certificate of the form 4.1, and at (21,93), where it finds one, linear programming finds no positive form of the type K = 0 of [A] [numerical]. The polynomial P and the direct sum of Gamma functions (2.1) agree to 50 digits at test points for the certificates of Table 3 [numerical].
4. *What the numerics suggest beyond Theorem 6* [numerical, linear programming on grids]: dual certificates of the form 4.1 exist also for (25,97), (21,121), (41,89), and for d−s = 28, 30 at s = 10001; none was found at (21,81), (41,77), (201,225). Exact certificates for further pairs can be added with more computing time.

---

# 7. Meaning for the problems

- Every kernel obtained from the kernel of [I] by adding null forms of any kind, by a change of dimension or of order (Section 3 of [A]), or in any other way, satisfies (A1). If it is positive semi-definite and |B| ≤ C(Mμ)^{−s}, it is a multiple of T for the pairs of Theorem 6. So for these pairs the square functions of [I] cannot be obtained from the identity ∫|R^sν|²dν = ⅓∭p_s dν³ by writing p_s as a sum over the vertices of positive semi-definite kernels.
- This does not decide N037, N041, N045, N046, N050, N056 for these pairs. A proof must use more information: forms that depend on four or more points, kernels that depend on ν, or another method.
- Limit problems: because 𝒟 is a down-set, it would have been enough to find positive pairs (s_k,d_k) with s_k → ∞ and d_k−s_k → ∞. By Theorem 6 such a sequence does not exist, so there is no positive solution of a limit problem in which both s and d−s tend to infinity.

---

# 8. What an auditor should attack hardest

1. Lemma 2: the absolute integrability of BΦ (exponents < δ/2) and the independence of the gauge N; the invariance of the measure under (y,z) → (−y,z−y).
2. Lemma 1: exchange of sum and integral; the Beta integral for a₃ > |a₂−a₁|; the constants in Gauss' formula.
3. Lemma 3 and the proof of Theorem 4(ii): the majorant for the heat kernel, Bochner's theorem for zonal functions on ℝ×S^{d−1}.
4. The program: an auditor should write his own program from (4.2) and read only the κ_t; the polynomial P can be compared with the direct formula (2.1).
5. Theorem 5 uses only Theorem 3 of [A] (Lemmas 3.1–3.4 there).

---

# 9. Proposed text for the sheets (LaTeX)

Common to N037, N041, N045, N046, N050, N056:

```latex
\smallskip\noindent\emph{Limits of the method.} For large $s$ and large codimension the approach cannot work: if $s\ge62$ and $d-s\ge36$, or $s\ge32$ and $d-s\ge60$, then the only
decomposition $p_s(x,y,z)=B_x(y,z)+B_y(x,z)+B_z(x,y)$ with kernels $B_x$ that are homogeneous, invariant under rotations about $x$, positive semi-definite and of size at most
$C(|x-y||x-z||y-z|)^{-s}\max(|x-y|,|x-z|,|y-z|)^{s}$ is the trivial one, $B_x(y,z)=K(x-y)\cdot K(x-z)$. This follows from a symmetric function $\Phi$ of the triangle that is
positive definite in $(y,z)$ for each vertex $x$ and orthogonal to $p_s$; it was found by linear programming and verified in exact arithmetic. For these pairs the problem is open.
```

Remark: the size condition in the text is |B| ≤ C(Mμ)^{−s}, written with the three sides.

---

# Errata after the audit (22 December 2026, 04:35 PT)

From `audit_hostile_A2.md`, Section 1, and the third reading for the record. No proof changes.
1. *Lemma 2, second paragraph.* The gauge N is used with N = |y|², which vanishes for y = 0. Read "positive outside a null set of Σ".
2. *Theorem 4(ii).* For d = 2 use O(d) instead of SO(d). (Irrelevant for Table 3.)
3. *Section 1, last paragraph.* The method is neither proved nor disproved for d ≥ 51 and: s ≥ 62, 3 < d−s < 36; 32 ≤ s < 62, 3 < d−s < 60; 13 < s < 32, d−s > 3 (minus the pairs of Table 2 of [A] and minus s = 31, d ≥ 91 and s = 61, d ≥ 97).
4. *Sections 1, 7, 9 (scope).* "Positive semi-definite" means ≥ 0 for all real ρ, of any sign. For the applications it would be enough that ∬B_xdνdν ≥ 0 (with a lower bound by square functions) for *positive* measures ν. Theorems 4–6 do not exclude kernels with this weaker property. So in Section 9 write "positive semi-definite", not "non-negative on measures".
5. *Section 6, item 4.* The numerical remark on (21,121) was not reproduced by the auditor. No theorem uses it.
6. *Credit.* The form of the argument (a symmetric function of the triangle that is positive definite for each vertex and orthogonal to p_s) is the duality of three-point bounds (Bachoc–Vallentin 2008, Cohn–Woo 2012).
