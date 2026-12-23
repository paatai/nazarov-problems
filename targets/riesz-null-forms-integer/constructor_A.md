Curated by Paata Ivanisvili

# The s-Riesz transform as a sum of square functions: all s ≤ 13 in every dimension, and all s in dimensions d ≤ 50 (N037, N041, N045, N046, N050, N056)

Constructor A. Tuesday 22 December 2026. Computations from 23:20 PT (21 December); last revision of the text 01:09 PT.

**Status: PROVED for the pairs (s,d) of Theorem 1** (to be audited): every real s with 1 < s ≤ 13 and every integer d > s; every d ≤ 50 and every s ∈ (1,d); the rectangles of Table 2. For these pairs all consequences of `targets/riesz-square-function/constructor_A.md` (called [I] below) hold. [I] had them for d ≤ 11 and, for d ≥ 12, only for min(s,d−s) ≤ s_d (s_d decreases to 3).
The finite computations are done in exact rational arithmetic; the two verification programs use only the standard library and take less than a minute. **Not claimed:** anything for the pairs outside Theorem 1, that is d ≥ 51, s > 13, d−s > 3 and not in Table 2.

**What is new compared with [I]:** (1) the kernel of [I] can be changed by *null forms*, kernels whose sum over the three vertices is zero; (2) *integration over extra dimensions* turns a positive form for (s′,d′) into one for (s′−j,d) for real j ≥ 1, d ≤ d′−j; so ONE form of order 13 that is positive in all dimensions gives every s ≤ 13, integer or not;
(3) for odd integers s the multipliers are Gamma factors times polynomials with rational coefficients, so positivity is a finite exact computation. The null forms of the type V(λR), λ antisymmetric, were found by the auditor of [I] (audit, Section 7); see Section 10 for credit.

---

# 1. Claims

> **Notation.** d ≥ 2 an integer, s real, 1 < s < d, K(u) = u|u|^{−s−1}. For three distinct points x,y,z: P = |x−y|², Q = |x−z|², R = |y−z|²; M and μ are the largest and the smallest of the three *distances*. H = (s+1)/2 and
>  p_s(P,Q,R) = K(x−y)·K(x−z)+K(y−x)·K(y−z)+K(z−x)·K(z−y) = ½[(P+Q−R)(PQ)^{−H}+(P+R−Q)(PR)^{−H}+(Q+R−P)(QR)^{−H}].
> A *kernel of order s* is a continuous function B(P,Q,R) = B(Q,P,R) on the set 𝒯 of the triples of squared distances of three distinct points, homogeneous of degree −s. B_x(y,z) := B(P,Q,R).
>
> **Definition.** (s,d) is *positive* if there is a kernel B of order s with
>  (A1) B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = c_B p_s(P,Q,R), c_B > 0;
>  (A2) |B(P,Q,R)| ≤ C M^{−s−1}μ^{1−s};
>  (A3) for all bounded real ρ with compact support in ℝ^d and all x: ∬B_x(y,z)ρ(y)ρ(z)dydz = Σ_{l,m}∫_ℝ b_l(τ)|∫|y−x|^{−s−iτ}Y_{lm}((y−x)/|y−x|)ρ(y)dy|²dτ (absolutely convergent) with continuous, bounded, even functions b_l such that b_l(τ) ≥ c_lτ²(1+|τ|)^{−N_l} for all l and τ, and b_1(τ) ≥ c_1(1+|τ|)^{−N_1}, with constants c_l > 0, N_l. ((Y_{lm})_m: orthonormal basis of the spherical harmonics of degree l on S^{d−1}.)
>
> **Theorem 1.** (s,d) is positive in each of the following cases: (a) 1 < s ≤ 13, every integer d > s; (b) d ≤ 50, every s ∈ (1,d); (c) d−s ≤ 3; (d) s ≤ s₁−1 or s = s₁, and d−s ≤ d₁−s₁, for one of the 14 pairs (s₁,d₁) of Table 2.
>
> **Theorem 2.** For every positive pair (s,d) the Theorems 2′ (with B in place of the kernel there), 3, 4, 5, 6 and Corollary 7 of [I] hold. In particular, for a non-negative measure ν on ℝ^d:
>  (i) if s ∉ ℤ, ν finite with growth Λ (ν(B(x,r)) ≤ Λr^s), then ∫∫_0^∞(ν(B(x,r))r^{−s})²(dr/r)dν(x) ≤ C(liminf_{ε→0}∫|R^s_εν|²dν+Λ²ν(ℝ^d));
>  (ii) if s ∉ ℤ, ν non-atomic and R^s_ν bounded on L²(ν), then ∫_Q∫_0^∞(ν(Q∩B(x,r))r^{−s})²(dr/r)dν(x) ≤ C‖R^s_ν‖²ν(Q) for all cubes Q, and γ_{s,+} ≤ C·C_{2(d−s)/3,3/2}; if also ν is finite and H^s(supp ν) < ∞, then ν = 0;
>  (iii) if s = n ∈ ℤ, ν is n-AD-regular and R^n_ν bounded on L²(ν), then ν is uniformly n-rectifiable; if 0 < H^n(E) < ∞ and R^n is bounded on L²(H^n|_E), then E is n-rectifiable; if ν is non-atomic and R^n_ν is bounded on L²(ν), then the Jones energy condition of [I, Theorem 5(c)] holds.
>
> **Theorem 3.** (i) If (s,d′) is positive and s < d < d′, then (s,d) is positive. (ii) If (s′,d′) is positive, d < d′ is an integer, j is real, 1 ≤ j ≤ d′−d and s′−j > 1, then (s′−j,d) is positive.

**Table 2** (forms of odd order s₁ that are positive in dimension d₁; Section 5)

| s₁ | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 29 | 31 | 33 | 35 | 37 | 43 | 49 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d₁ | 56 | 56 | 56 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 53 | 57 | 57 |

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemmas 2.1–2.4, Propositions 2.5, 2.6 | algebraic kernels, bounds, multipliers | [proved] |
| Lemmas 3.1–3.5 | change of dimension and of order | [proved] |
| Theorem 3 | | [proved] |
| Proposition 4.1 | a form of order 13 (and forms of order 5, 7, 9, 11), positive in all dimensions | [proved], exact computation `code_A/verify_alldim.py` |
| Proposition 5.1 | the 14 pairs of Table 2 | [proved], exact computation `code_A/verify_fd.py` |
| Theorem 1 | | [proved], using 4.1, 5.1; (c) is Theorem 1 of [I] |
| Theorem 2 | | [proved], by the proofs of [I]; the places where the kernel enters are listed in Section 7 |
| Section 8, items 4, 5 | quadrature tests; what linear programming says outside Theorem 1 | [numerical], not used |

**Black boxes used:** none for Theorems 1(a),(b),(d) and 3, except textbook facts (Funk–Hecke formula, Gegenbauer polynomials, Beta integral, Gauss' formula for ₂F₁(1), Stirling, Plancherel, Abel's theorem). [I] for Theorem 1(c) and for Theorem 2, with the published theorems that are used there.

---

# 2. Algebraic kernels and their multipliers

**2.1. The operator V.** V = P∂_P−Q∂_Q+(P−Q)∂_R. Put C = P+Q−R (= 2(y−x)·(z−x)). V is a derivation with V(PQ) = 0 and V(C) = 0. On the curve P = e^t, Q = e^{−t}, R = 2cosh t−C (C fixed) V is d/dt. Exchanging P and Q changes the sign of V.
Let s = 2H−1 with an integer H ≥ 2, and

  L = Σ_{(u,v)}β(u,v)(P^{u−H}Q^{v−H}−P^{v−H}Q^{u−H})R^{1−u−v}, (2.1)

a finite sum over pairs of integers u > v with real β(u,v). L is antisymmetric in P,Q and homogeneous of degree 1−2H = −s, so B := VL satisfies B(P,Q,R) = B(Q,P,R) and is homogeneous of degree −s. Let D = P²+Q²+R²−2PQ−2QR−2RP = C²−4PQ (= −16·area²). We consider L with

  (K1) VL satisfies (A1);
  (K2) L = (P−Q)(PQ)^{−H}R^{1−H}Σ_{k=0}^{K}(D/(PQR))^kW_k(P,Q,R), where W_k is a polynomial, symmetric in P and Q, homogeneous of degree H−1+k, with W_k(1,0,1) = 0. (2.2)

*Example.* The kernel of [I] is B = VL₀, L₀ = (Q^{−H}−P^{−H})R^{1−H}−(P−Q)(PQ)^{−H}, that is β(H,0) = 1, β(1,0) = −1. Here K = 0, W_0 = Σ_{i<H}P^iQ^{H−1−i}−R^{H−1}, W_0(1,0,1) = 0, and c_B = 2(s−1).
*Remark (2.3).* If all pairs in (2.1) satisfy v ≥ 0, u+v ≤ H, and if Σ_uβ(u,0) = 0, then (K2) holds with K = 0: (PQ)^HR^{H−1}L = Σβ(u,v)(P^uQ^v−P^vQ^u)R^{H−u−v} is a polynomial, antisymmetric in P,Q, so it is (P−Q)W_0; and its value at (1,0,1) is Σ_uβ(u,0).
From (K2), u+v ≤ H+K for all pairs with β(u,v) ≠ 0, because R occurs in L with exponents ≥ 1−H−K.

**Lemma 2.1 (bounds).** *Let L satisfy (K2), H ≥ 2, B = VL and □ = ∂_P∂_Q+∂_Q∂_R+∂_R∂_P. There is C with, for all (P,Q,R) ∈ 𝒯,*
  |B| ≤ C M^{−s−1}μ^{1−s}, |∂_RB| ≤ C M^{−s−1}μ^{−s−1}, |□B| ≤ C M^{−s−3}μ^{−s−1}.

*Proof.* By homogeneity let M = 1. If μ ≥ 1/4, the triples form a compact set in (0,∞)³ and there is nothing to prove. B, □ and the right sides are symmetric in P,Q; in the case where |x−z| is the shortest distance use this symmetry (∂_RB is also symmetric). So there are two cases. g denotes different smooth functions on a neighbourhood of the relevant compact set.

*Case μ = |y−z| < 1/4.* Then |x−y|,|x−z| ∈ [3/4,1] and (P−Q)² ≤ 4R. Let 𝒯_w be the set of finite sums of terms (P−Q)^aR^bg(P,Q,R), a ≥ 0 and b integers, g smooth near [9/16,1]²×[0,1/16], b+a/2 ≥ w. Elements of 𝒯_w are O(R^w). Since D/(PQR) = ((P−Q)²R^{−1}+R−2P−2Q)/(PQ), L = (P−Q)T, where T is a sum of terms (P−Q)^{2i}R^bg, b+i ≥ 1−H, g symmetric in P,Q.
V[(P−Q)T] = (P+Q)T+(P−Q)VT. In (P−Q)VT, V differentiates (P−Q)^{2i}, giving 2i(P+Q)(P−Q)^{2i−1}, or g, or R^b, giving b(P−Q)R^{b−1}. After multiplication by P−Q the weight b+a/2 is not smaller than before in each case. So B ∈ 𝒯_{1−H} and |B| ≤ CR^{1−H} = Cμ^{1−s}. ∂_R lowers the weight by at most 1.
Write □ = ∂_P∂_Q+∂_R(∂_P+∂_Q). ∂_P∂_Q lowers the weight by at most 1; ∂_P+∂_Q does not act on (P−Q)^a and does not lower it, and ∂_R lowers it by at most 1. So |∂_RB|,|□B| ≤ CR^{−H} = Cμ^{−s−1}.

*Case μ = |x−y| < 1/4.* Then |x−z|,|y−z| ∈ [3/4,1] and (Q−R)² ≤ 4P. Let 𝒯′_w be the set of finite sums of terms (Q−R)^aP^bg(P,Q,R), g smooth near [0,1/16]×[9/16,1]², b+a/2 ≥ w; they are O(P^w). Now D/(PQR) = ((Q−R)²P^{−1}+P−2Q−2R)/(QR). By symmetry and homogeneity W_k(0,Q,Q) = Q^{H−1+k}W_k(1,0,1) = 0, so W_k = (Q−R)f_k(Q,R)+Pf′_k(P,Q,R) with polynomials f_k,f′_k.
So L is a sum of terms P^{−H−i}(Q−R)^{2i+1}g and elements of 𝒯′_{1−H}. In the former terms replace g(P,Q,R) by h(Q) := g(0,Q,Q); the error is in 𝒯′_{1−H}. All functions can be taken homogeneous, so h(Q) = κ_iQ^{−H−i} (the degree of L is 1−2H). Also Q−R = C−P and C = (Q−R)+P ∈ 𝒯′_{1/2}, so (Q−R)^{2i+1} = C^{2i+1}+𝒯′_{i+1}. Hence
  L = Σ_iκ_iC^{2i+1}(PQ)^{−H−i}+T′, T′ ∈ 𝒯′_{1−H}.
V annihilates C and PQ, so B = VT′. Since V = P∂_P−Q(∂_Q+∂_R)+P∂_R and ∂_Q+∂_R does not act on (Q−R)^a, V does not lower the weight. So B ∈ 𝒯′_{1−H}, |B| ≤ CP^{1−H} = Cμ^{1−s}. As before ∂_R and □ = ∂_Q∂_R+∂_P(∂_Q+∂_R) lower the weight by at most 1. ∎

**2.2. The cylinder.** For a kernel B of order s put β(t,C) = B(e^t,e^{−t},2cosh t−C). For y−x = pω, z−x = qω′ (|ω| = |ω′| = 1) we have B_x(y,z) = (pq)^{−s}β(log(p/q),2ω·ω′). By (A2), for real |C| ≤ 2, with R = 2cosh t−C,

  |β(t,C)| ≤ C′(1+R^{(1−s)/2}) for |t| ≤ 1, |β(t,C)| ≤ C′e^{−|t|} for |t| ≥ 1 (2.4)

(for |t| ≥ 1, M ≍ e^{|t|/2} and μ ≍ e^{−|t|/2}). On ℝ×S^{d−1} with the measure dt dσ the singularity at t = 0, ω = ω′ is of order dist^{1−s}, and s−1 < d; so β is integrable. As in [I, 4.3]: with h(t,ω) = e^{(d−s)t}ρ(x+e^tω) ∈ L¹∩L², ∬B_xρρ = ∬∬β(t−t′,2ω·ω′)h h, and by the Funk–Hecke formula and Plancherel the identity in (A3) holds, absolutely convergent, with b_l = b̂_l/(2π),

  b̂_l(τ) = ∫_ℝβ_l(t)e^{−iτt}dt, β_l(t) = ∫_{S^{d−1}}β(t,2ω·ω′)P_l(ω·ω′)dσ(ω′), (2.5)

P_l the Gegenbauer polynomial of degree l for ℝ^d with P_l(1) = 1. b̂_l is continuous and bounded (uniformly in l), and even because β is even in t. **So a kernel with (A1), (A2) makes (s,d) positive if and only if the lower bounds in (A3) hold.** We write (A3)_d if they hold in dimension d.

**2.3. Coefficients of the powers of C.** Let L satisfy (K2), ℓ(t,C) = L(e^t,e^{−t},2cosh t−C), β = ∂_tℓ.

**Lemma 2.2.** *For 0 < θ < 1 there is C_θ with |β(t,C)| ≤ C_θe^{−|t|} for all real t and all complex C with |C| ≤ 2θ.*
*Proof.* ℓ is odd in t. Let t ≥ 1, u = e^{−t} ≤ 1/e. At P = 1/u, Q = u, R = (1−Cu+u²)/u we have PQ = 1, D = C²−4, so ℓ = u^{−1}F(u,C), F = (1−u²)Σ_k(C²−4)^k(1−Cu+u²)^{1−H−k}W_k(1,u²,1−Cu+u²). F is analytic for |u| ≤ 1/e, |C| ≤ 2 (|Cu|+|u|² < 0.88), and F(0,C) = Σ_k(C²−4)^kW_k(1,0,1) = 0. So ℓ is an analytic function of (u,C), and β = −u∂_uℓ = O(u). For |t| ≤ 1 use |R| ≥ 2−2θ. ∎

So β(t,C) = Σ_{n≥0}C^nβ_n(t) for |C| < 2, with |β_n(t)| ≤ C_θ(2θ)^{−n}e^{−|t|} for every θ < 1. Let m_n(τ) = ∫β_n(t)e^{−iτt}dt, x_n = (n−1)/2 and η = τ/2.

**Lemma 2.3.** *For τ ≠ 0*
  m_n(τ) = (τ/n!)Σ_{(u,v)}β(u,v)·Im[Γ(x_n+v−iη)Γ(x_n+u+iη)]/Γ(u+v−1), 1/Γ(k) := 0 for k = 0,−1,−2,… (2.6)

*Proof.* Let q = u+v−1, α = u−v. Since (T−C)^{−q} = Σ_n((q)_n/n!)C^nT^{−q−n} (|C| < T), β_n = ℓ_n′ with ℓ_n(t) = Σβ(u,v)((q)_n/n!)(e^{αt}−e^{−αt})(2cosh t)^{−q−n}. So β_n is a finite sum f = Σa_ie^{α_it}(2cosh t)^{−ν_i} with integers α_i,ν_i, and |f(t)| ≤ Ce^{−|t|}. For ν > |α| the Beta integral gives
  ∫e^{αt}(2cosh t)^{−ν}e^{−iτt}dt = Φ(α,ν) := ½Γ((ν+α−iτ)/2)Γ((ν−α+iτ)/2)/Γ(ν).
Let f_ζ = f·(2cosh t)^{−ζ}. For large real ζ, f̂_ζ(τ) = Σa_iΦ(α_i,ν_i+ζ). Both sides are analytic in ζ for Re ζ > −1, |Im ζ| < |τ| (there the Gamma functions in the numerator have no poles, since their arguments are not real). So the formula holds at ζ = 0: f̂(τ) = Σa_iΦ(α_i,ν_i).
The derivative of e^{αt}(2cosh t)^{−ν} is αe^{αt}(2cosh t)^{−ν}−ν(e^{(α+1)t}−e^{(α−1)t})(2cosh t)^{−ν−1}, and αΦ(α,ν)−νΦ(α+1,ν+1)+νΦ(α−1,ν+1) = iτΦ(α,ν): with a = (ν+α−iτ)/2, b = (ν−α+iτ)/2, a+b = ν, this is α−(a−b) = iτ, by Γ(a+1) = aΓ(a), ν/Γ(ν+1) = 1/Γ(ν). Hence m_n(τ) = iτΣβ(u,v)((q)_n/n!)[Φ(α,q+n)−Φ(−α,q+n)].
Here (q+n±α)/2 is x_n+u or x_n+v. With Y = Γ(x_n+v−iη)Γ(x_n+u+iη) the bracket is ½(Ȳ−Y)/Γ(q+n) = −i Im Y/Γ(q+n), and (q)_n/Γ(q+n) = 1/Γ(q) for every integer q (both sides are 0 if q ≤ 0). ∎

Let v ≥ −K for all pairs. As Γ(z+1) = zΓ(z), (2.6) is

  m_n(τ) = τη|Γ(x_n−K+iη)|²Π(x_n,η²)/(n!Γ(H−1)), (2.7)
  Π(x,e) = Σ_{u+v≥2}β(u,v)[Γ(H−1)/Γ(u+v−1)]∏_{j=−K}^{v−1}((x+j)²+e)·η^{−1}Im∏_{j=v}^{u−1}(x+j+iη), e = η²,

a polynomial in x and e whose coefficients are rational if the β(u,v) are rational.

**Lemma 2.4 (dimension d).** *Let L satisfy (K2), and A_{l,n} = 2π^{d/2}n!/(k!Γ(l+k+d/2)) for n = l+2k, k ≥ 0. Then for d > s and all τ*
  b̂_l(τ) = lim_{θ→1−}Σ_{k≥0}θ^{l+2k}A_{l,l+2k}m_{l+2k}(τ). (2.8)
*Consequently: (i) if m_n(τ) ≥ 0 for all n, then b̂_l(τ) = Σ_kA_{l,l+2k}m_{l+2k}(τ) ≥ A_{l,l}m_l(τ). (ii) If u+v < Δ := d/2+1 for all pairs with β(u,v) ≠ 0, then for τ ≠ 0*
  b̂_l(τ) = 2π^{d/2}τΣ_{u+v≥2}β(u,v)[Γ(Δ−u−v)/Γ(u+v−1)]Im(G̅_vG_u), G_u = Γ(x_l+u+iη)/Γ(x_l+Δ−u−iη). (2.9)

*Proof.* By the Funk–Hecke formula ∫(2ω·ω′)^nP_l(ω·ω′)dσ(ω′) = 2^n·2π^{(d−1)/2}n!Γ((n−l+1)/2)/(2^l(n−l)!Γ((n+l+d)/2)) = A_{l,n} if n−l is even and ≥ 0, and 0 otherwise. Let β^θ(t,C) = β(t,θC). By Lemma 2.2 with √θ, Σ_nθ^n2^n|β_n(t)| ≤ C′_θe^{−|t|}; so the numbers b̂_l formed with β^θ are the sums in (2.8). As θ → 1, β(t,2θc) → β(t,2c) for (t,c) ≠ (0,1).
By (2.4) at (e^t,e^{−t},R_θ), R_θ = 2cosh t−2θc ≥ R/2, |β(t,2θc)| ≤ C″(1+R^{(1−s)/2}) for |t| ≤ 1 and ≤ C″e^{−|t|} for |t| ≥ 1. Dominated convergence gives (2.8). (i) is monotone convergence. (ii) With x_{l+2k} = x_l+k and (2.6), A_{l,l+2k}m_{l+2k}(τ) = 2π^{d/2}τΣβ(u,v)Im[Γ(a+k)Γ(b+k)]/(k!Γ(c+k)Γ(u+v−1)), a = x_l+v−iη, b = x_l+u+iη, c = l+d/2.
By Gauss' formula Σ_kΓ(a+k)Γ(b+k)/(k!Γ(c+k)) = Γ(a)Γ(b)Γ(c−a−b)/(Γ(c−a)Γ(c−b)), absolutely convergent since c−a−b = Δ−u−v > 0. Moreover c−a = x_l+Δ−v+iη and c−b = x_l+Δ−u−iη. By Abel's theorem the limit in (2.8) is the sum. ∎

**2.4. Fixed dimension: a polynomial in two variables.** Let K = 0 and let all pairs satisfy v ≥ 0, u+v ≤ H (< Δ, as s < d). Since G_{j+1} = a_jG_j with a_j = (x_l+j+iη)(x_l+Δ−j−1−iη) = X_l+e+j(d/2−j)+iη(d/2−2j), X_l = (l−1)(l+d−1)/4, e = η², (2.9) becomes

  b̂_l(τ) = 2π^{d/2}[Γ(Δ−H)/Γ(H−1)]·τη|G_0|²·𝒫(X_l,e), (2.10)
  𝒫(X,e) = Σ_{u+v≥2}β(u,v)r(u+v)∏_{j<v}|a_j|²·η^{−1}Im∏_{j=v}^{u−1}a_j, r(n) = ∏_{i=n}^{H−1}(d/2−i)(i−1),

with a_j = X+e+j(d/2−j)+iη(d/2−2j) for general X. 𝒫 is a polynomial in X and e.

**Proposition 2.5 (positivity in all dimensions).** *Let L satisfy (K1), (K2), and let Π(x_n,e) > 0 for all integers n ≥ 0 and all e ≥ 0. Then m_n(τ) > 0 for all n and all τ ≠ 0, and (A3)_d holds for B = VL and every integer d > max(s,s+2K−1).*
*Proof.* m_n(τ) > 0 by (2.7), as τη > 0. By (i), b̂_l(τ) ≥ A_{l,l}m_l(τ) > 0 for τ ≠ 0. As τ → 0, τη|Γ(x_l−K+iη)|² is bounded below by cτ², and by c > 0 if x_l−K ∈ {0,−1,−2,…}, in particular if l = 1. This gives the bounds of (A3) for |τ| ≤ 1. The condition on d means H+K < Δ, so (2.9) holds. With G_{−K} as reference, b̂_l(τ) = τη|G_{−K}|²p_l(η²) with a polynomial p_l (G_u = G_{−K}∏_{−K≤j<u}a_j).
p_l > 0 on (0,∞), so p_l ≥ c > 0 on [1/4,∞); and by Stirling's formula |G_{−K}|² ≥ c|τ|^{−N} for |τ| ≥ 1. ∎

**Proposition 2.6 (fixed dimension).** *Let d > s and let L satisfy (K1), v ≥ 0, u+v ≤ H, Σ_uβ(u,0) = 0. If 𝒫(X_l,e) > 0 for all integers l ≥ 0 and all e ≥ 0, then (A3)_d holds for B = VL, and (s,d) is positive.*
*Proof.* (K2) holds by Remark (2.3), so (A2) holds by Lemma 2.1. By (2.10) b̂_l(τ) > 0 for τ ≠ 0. Since 𝒫(X_l,·) is a polynomial, positive on [0,∞), it is ≥ c > 0. |G_0|² has a positive limit at τ = 0 if l ≠ 1 and is ≥ cη^{−2} near 0 if l = 1 (x_1 = 0); for |τ| ≥ 1 it is ≥ c|τ|^{−N}. ∎

---

# 3. Change of dimension

**Lemma 3.1 (restriction).** *Let B be a kernel of order s with (A2) and (A3)_{d′}, and s < d < d′. Then (A3)_d holds for B, with b̂_l^{(d)} ≥ c_lb̂_l^{(d′)}, c_l > 0. So Theorem 3(i) is true.*
*Proof.* Let x = 0, let h be a harmonic homogeneous polynomial of degree l on ℝ^d, h ≠ 0, φ ∈ C_c^∞(0,∞), f(y) = φ(|y|)h(y)|y|^{−l}. Let f_ε(y,t) = f(y)ε^{−(d′−d)}χ(t/ε) on ℝ^{d′} = ℝ^d×ℝ^{d′−d}, 0 ≤ χ ∈ C_c^∞, ∫χ = 1. For Y = (y,t), Z = (z,t′) with |Y|,|Z| in a compact subset of (0,∞), |B_0(Y,Z)| ≤ C(1+|Y−Z|^{1−s}) ≤ C(1+|y−z|^{1−s}). As s−1 < d, dominated convergence gives ∬B_0f_εf_ε → ∬B_0ff.
h, viewed as a function of (y,t), is a harmonic homogeneous polynomial of degree l on ℝ^{d′}. In the sum (A3)_{d′} for f_ε all terms are ≥ 0; keep only the term with Y_{lm} = c h/|Y|^l. By Fatou's lemma, ∬B_0ff ≥ c∫b̂_l^{(d′)}(τ)|∫|y|^{−s−l−iτ}h(y)f(y)dy|²dτ. The left side is c′∫b̂_l^{(d)}(τ)|∫_0^∞φ(r)r^{d−1−s−iτ}dr|²dτ, and the inner integral on the right is ‖h‖²_{L²(S)}∫_0^∞φ(r)r^{d−1−s−iτ}dr.
Take φ(r) = r^{s−d}cos(τ₀log r)χ₁(ε′log r), ε′ → 0: both sides concentrate at ±τ₀, b̂_l is even, so b̂_l^{(d)}(τ₀) ≥ c_lb̂_l^{(d′)}(τ₀). ∎

**3.1. Integration over fibres.** Let F(a,b,g) = 2ab+2bg+2ga−a²−b²−g² and let Ω be the set of (a,b,g) with a,b,g > 0, F > 0, i.e. √a,√b,√g are the sides of a non-degenerate triangle. F, Ω and dadbdg are invariant under permutations. For real j > 1 and a function G on 𝒯 put

  I_jG(P,Q,R) = (π^{j−1}/Γ(j−1))∫_ΩG(P+a,Q+b,R+g)F(a,b,g)^{(j−3)/2}dadbdg. (3.1)

With a = ϱ², b = ϱ′², g = ϱ²+ϱ′²−2ϱϱ′ξ (−1 < ξ < 1): F = 4ϱ²ϱ′²(1−ξ²), dadbdg = 8ϱ²ϱ′²dϱdϱ′dξ, so

  I_jG = (2^jπ^{j−1}/Γ(j−1))∫_0^∞∫_0^∞(ϱϱ′)^{j−1}∫_{−1}^1G(P+ϱ²,Q+ϱ′²,R+ϱ²+ϱ′²−2ϱϱ′ξ)(1−ξ²)^{(j−3)/2}dξdϱdϱ′. (3.2)

For integers j ≥ 2 this is ∬_{ℝ^j×ℝ^j}G(P+|t|²,Q+|t′|²,R+|t−t′|²)dtdt′ (polar coordinates; |S^{j−1}||S^{j−2}| = 2^jπ^{j−1}/Γ(j−1) by the duplication formula). For j = 1 we *define* I_1G by this double integral over ℝ×ℝ; it is also invariant (substitute (t,t′) → (−t,t′−t)). In particular (P+a,Q+b,R+g) ∈ 𝒯: these are the squared distances of (x,0),(y,t),(z,t′).
For J > 1 and measurable f₁,f₂ ≥ 0

  ∫_Ωf₁(a)f₂(g)F^{(J−3)/2}dadbdg = C_J∫_0^∞f₁(a)a^{J/2−1}da∫_0^∞f₂(g)g^{J/2−1}dg, (3.3)

because F = 4ag−(b−a−g)². By symmetry the same holds for the other two pairs of variables.

**Lemma 3.2 (bounds).** *Let J ≥ 1, A > J, E > J and |G| ≤ M^{−A}μ^{−E} on 𝒯. Then the integral I_J|G| converges and I_J|G| ≤ C M^{−A+J}μ^{−E+J}.*
*Proof.* Let M₁,μ₁ be the largest and smallest distance for (P+a,Q+b,R+g). Then M₁² ≥ max(M²,a,b,g) and μ₁^{−E} ≤ (P+a)^{−E/2}+(Q+b)^{−E/2}+(R+g)^{−E/2}. For the third term use M₁² ≥ (M²+a)/2 and (3.3) (for J = 1 directly): the contribution is at most C∫(M²+a)^{−A/2}a^{J/2−1}da∫(R+g)^{−E/2}g^{J/2−1}dg = C′M^{−A+J}R^{(−E+J)/2} ≤ C′M^{−A+J}μ^{−E+J}. The other two terms are treated in the same way with another variable in place of a. ∎

**Lemma 3.3 (order).** *Let B′ be a kernel of order s′ with (A1), (A2), and let j ≥ 1 be real, s := s′−j > 1. Then B = I_jB′ is a kernel of order s with (A1), (A2).*
*Proof.* (A2): Lemma 3.2 with A = s′+1, E = s′−1; continuity by dominated convergence; the degree of homogeneity is −s′+3+(j−3) = −s; symmetry is clear. (A1): by the invariance of F dadbdg the vertex sum of I_jB′ is I_j of the vertex sum of B′, i.e. c I_jp_{s′}. Let H′ = (s′+1)/2, H = (s+1)/2 = H′−j/2. In the first term of p_{s′}, P+Q−R becomes P+Q−R+2ϱϱ′ξ, and the integral of the odd function ξ is 0.
The rest factorizes: with ∫_0^∞ϱ^{j−1}(P+ϱ²)^{−H′}dϱ = ½P^{−H}Γ(j/2)Γ(H)/Γ(H′) and ∫(1−ξ²)^{(j−3)/2}dξ = π^{1/2}Γ((j−1)/2)/Γ(j/2) one gets
  I_jp_{s′} = π^jΓ(H)²Γ(H′)^{−2}p_s. (3.4)
(The integrals converge since H′ > j/2. For j = 1 the same computation in ℝ×ℝ.) ∎

**Lemma 3.4 (positivity, j ≥ 1).** *Let B′ satisfy (A2) and (A3)_{d′} with order s′; let d < d′ be an integer and 1 ≤ j ≤ d′−d real with s = s′−j > 1. Then (A3)_d holds for B = I_jB′. So Theorem 3(ii) is true.*
*Proof.* Let j′ = d′−d; if j = 1, use Lemma 3.1 and replace d′ by d+1, so j′ = 1. Write Y = (y,t), Z = (z,t′) ∈ ℝ^d×ℝ^{j′}. By (3.1) for j and j′ (if j < j′ both are > 1), with x = 0,
  I_jB′(y,z) = κ∬_{ℝ^{j′}×ℝ^{j′}}B′_0(Y,Z)ω(t,t′)dtdt′, κ > 0, ω = F(|t|²,|t′|²,|t−t′|²)^{−(j′−j)/2} = (2|t||t′|)^{−(j′−j)}(1−ξ²)^{−(j′−j)/2}, ξ = t·t′/(|t||t′|). (3.5)
By the binomial series ω = Σ_{k≥0}w_k(|t||t′|)^{−(j′−j)−2k}(t·t′)^{2k} with w_k ≥ 0, w_0 > 0, and (t·t′)^{2k} is a finite sum of products g(t)g(t′) of equal monomials with positive coefficients. So ω is a sum of kernels of the form g_i(t)g_i(t′), and one of them is w_0g_0(t)g_0(t′), g_0(t) = |t|^{−(j′−j)}.
Let f be bounded with compact support in ℝ^d∖{0}. ∬I_j|B′||f||f| < ∞ by Lemma 3.2 (I_j|B′| ≤ C(1+|y−z|^{1−s}) on supp f), and for every i, |g_i(t)g_i(t′)| ≤ C_i(|t||t′|)^{−(j′−j)} ≤ C_i′ω. So all integrals below converge absolutely and
  ∬I_jB′ff = κΣ_i∬_{ℝ^{d′}×ℝ^{d′}}B′_0(Y,Z)f(y)g_i(t)f(z)g_i(t′)dYdZ
(the sum over i may be exchanged with the integral because ω is the sum of the non-negative kernels w_k(|t||t′|)^{−(j′−j)}ξ^{2k}). Each summand is ≥ 0: for fg_i restricted to 1/N < |t| < N this is (A3)_{d′}; let N → ∞. So ∬I_jB′ff ≥ κw_0∬B′_0(fg_0)(fg_0).
Now let f = φ(|y|)h(y)|y|^{−l} as in the proof of Lemma 3.1. By (A3)_{d′} for fg_0 (truncated, then N → ∞ with Fatou's lemma), keeping only the term with Y_{lm} = c h(y)/|Y|^l,
  ∬I_jB′ff ≥ c∫b̂_l^{(d′)}(τ)|∫∫(|y|²+|t|²)^{−(s′+l+iτ)/2}h(y)f(y)|t|^{−(j′−j)}dtdy|²dτ = c∫b̂_l^{(d′)}(τ)|γ_l(τ)|²|∫|y|^{−s−l−iτ}h(y)f(y)dy|²dτ,
  γ_l(τ) = |S^{j′−1}|∫_0^∞ϱ^{j−1}(1+ϱ²)^{−(s′+l+iτ)/2}dϱ = ½|S^{j′−1}|Γ(j/2)Γ((s+l+iτ)/2)/Γ((s′+l+iτ)/2).
As in Lemma 3.1, b̂_l^{(d)}(τ) ≥ c_l|γ_l(τ)|²b̂_l^{(d′)}(τ) for all τ. γ_l has no zeros and |γ_l(τ)| ≥ c(1+|τ|)^{−j/2}. ∎

**Lemma 3.5 (0 < j < 1).** *Let L satisfy (K1), (K2) with order s′ = 2H′−1 > 5, B′ = VL, and suppose m′_n(τ) ≥ 0 for all n and τ, and (A3)_{d+3} for B′. Let 0 < j < 1, s = s′−j and d > s an integer. Then (s,d) is positive, with the kernel B = π^{−2}I_{j+2}(□B′).*
*Proof.* *Step 1: a formula.* For fixed (P,Q,R) ∈ 𝒯 and 0 < Re j < s′−1 let
  J_j = (2^jπ^{j−1}j/Γ(j))∫_0^∞∫_0^∞(ϱϱ′)^{j−1}∫_{−1}^1[B′+j^{−1}ξ∂_ξB′](1−ξ²)^{(j−1)/2}dξdϱdϱ′, (3.6)
B′ taken at (P+ϱ²,Q+ϱ′²,R+ϱ²+ϱ′²−2ϱϱ′ξ). *Claim: I_jB′ = J_j for 1 < j < s′−1, and π^{−2}I_{j+2}(□B′) = J_j for 0 < j < s′−1.*
For j > 1, integration by parts in ξ gives ∫[h+j^{−1}ξh′](1−ξ²)^{(j−1)/2}dξ = ((j−1)/j)∫h(1−ξ²)^{(j−3)/2}dξ, which is the first statement. For the second one let G(a,b,g) = B′(P+a,Q+b,R+g) and κ = (j−1)/2. A computation gives □F = 6, F_aF_b+F_bF_g+F_gF_a = 4F, hence
  □F^κ = 2κ(2κ+1)F^{κ−1}. (3.7)
Let 3 < j < s′−1, so κ > 1, and F^κ, extended by 0 outside Ω, is C¹ with a locally integrable second derivative. Integrating by parts twice, ∫_Ω(□G)F^κ = ∫_ΩG□F^κ = (j−1)j∫_ΩGF^{(j−3)/2}. (At infinity use cut-off functions χ(·/N): since |∇F| ≤ C(a+b+g) and F ≤ C(a+b+g)² the error terms are at most C∫_{a+b+g≥N}|G|F^{κ−1} → 0 after moving all derivatives from G.)
With the constants in (3.1), I_{j+2}(□B′) = π²I_jB′ for 3 < j < s′−1. Both sides of π^{−2}I_{j+2}(□B′) = J_j are analytic in j for 0 < Re j < s′−1: for I_{j+2} by Lemmas 2.1 and 3.2 (A = s′+3, E = s′+1, J = Re j+2); for J_j because R > 0 is fixed and the integrals converge absolutely, locally uniformly in j, by Lemma 2.1 (ξ∂_ξB′ = −2ϱϱ′ξ∂_RB′; for ϱ,ϱ′ → ∞ the inner integral of |∂_RB′|ϱϱ′(1−ξ²)^{(Re j−1)/2} is at most Cϱ^{−s′−1}ϱ²(ϱ²)^{−(Re j+1)/2}(1+|ϱ−ϱ′|)^{Re j−s′}). So they are equal for 0 < j < s′−1.
*Step 2: (A1), (A2).* By Lemma 2.1, Lemma 3.2 gives |B| ≤ C M^{−s−1}μ^{1−s}. □ and I_{j+2} commute with permutations of (P,Q,R), and Step 1 holds for the kernels B′(P,R,Q) and B′(Q,R,P) as well. So for 3 < j < s′−1 the vertex sum of π^{−2}I_{j+2}(□B′) is I_j of the vertex sum of B′, that is cI_jp_{s′} = cπ^jΓ(H′−j/2)²Γ(H′)^{−2}p_{s′−j} by (3.4). For fixed (P,Q,R) the vertex sum and the right side are analytic in j for 0 < Re j < s′−1 (p_{s′−j} is entire in j). So the identity holds for 0 < j < 1.
*Step 3: positivity.* By Step 1, with polar coordinates in ℝ³×ℝ³ (dtdt′ = 8π²ϱ²ϱ′²dϱdϱ′dξ after integration of functions of ϱ,ϱ′,ξ), and Y = (y,t), Z = (z,t′) ∈ ℝ^{d+3},
  B_0(y,z) = c_j∬_{ℝ³×ℝ³}[B′_0(Y,Z)+j^{−1}2(t·t′)E(Y,Z)]ω(t,t′)dtdt′, E = −∂_RB′, ω = (|t||t′|)^{j−3}(1−ξ²)^{−(1−j)/2}, c_j > 0.
As before ω is a sum of kernels g_i(t)g_i(t′), among them w_0(|t||t′|)^{j−3}. Let f be bounded with compact support in ℝ^d∖{0}. The part with B′_0 is treated exactly as in Lemma 3.4 (with d′ = d+3): it is at least c∫b̂_l^{(d+3)}[B′]|γ_l|²|∫|y|^{−s−l−iτ}hf|²dτ for f = φ(|y|)h(y)|y|^{−l}, γ_l(τ) = |S²|∫_0^∞ϱ^{j−1}(1+ϱ²)^{−(s′+l+iτ)/2}dϱ. (Absolute convergence of ∬|B′_0|ω|f||f|: with w = t′−t and w_⊥ as below, on supp f the integrand is at most C(1+|t|+|t′|)^{−s′−1}(1+|(y−z,w)|^{1−s′})|t|^{j−3}|t′|^{−2}|w_⊥|^{−(1−j)}. The orders of the singularities are: 3−j < 3 at t = 0; 2+(1−j) < 3 at t′ = 0; (s′−1)+(1−j) = s < d+3 at (y−z,w) = 0; 6−2j < 6 at t = t′ = 0; (s′−1)+6−2j < d+6 at y = z, t = t′ = 0, because s′−j = s < d.) It remains to show that the part with E is ≥ 0.
For 0 < θ < 1 let E_θ(P,Q,R) = Σ_{n≥1}nθ^nC^{n−1}k_n(P,Q), where B′ = Σ_nC^nk_n(P,Q), C = P+Q−R, k_n(P,Q) = (PQ)^{−(s′+n)/2}β′_n(½log(P/Q)). Then E_θ(P,Q,R) = θE(P,Q,P+Q−θC). By Lemma 2.2 the series converges absolutely, Σnθ^n|C|^{n−1}|k_n| ≤ C_θ(PQ)^{−(s′+1)/2}min(P/Q,Q/P)^{1/2}. With C = 2Y·Z and k_n = (2π)^{−1}∫m′_n(σ)(|Y||Z|)^{−s′−n}(|Y|/|Z|)^{iσ}dσ, m′_n ≥ 0 (m′_n is integrable by (2.7)), each kernel 2(t·t′)C^{n−1}k_nω is an integral of kernels G(Y)G̅(Z) with positive weights. On the support of f(y)f(z) the majorant just given is at most C_θ(1+|t|)^{−s′−1}(1+|t′|)^{−s′−1}, and |t||t′|ω = (|t||t′|)^{j−2}(1−ξ²)^{−(1−j)/2}; so everything converges absolutely, and
∬2(t·t′)E_θωf(y)f(z)dYdZ ≥ 0. Let θ → 1. (P,Q,P+Q−θC) ∈ 𝒯 since |θC| ≤ 2(PQ)^{1/2}, and P+Q−θC ≥ R/2; so by Lemma 2.1 |E_θ| ≤ C M^{−s′−1}μ^{−s′−1} with M,μ belonging to (Y,Z). By dominated convergence it is enough that
  ∬|t||t′|M^{−s′−1}μ^{−s′−1}ω|f(y)||f(z)|dYdZ < ∞. (3.8)
Let supp f ⊂ {a₀ ≤ |y| ≤ b₀}. Then |Y|,|Z| ≥ a₀, so μ^{−s′−1} ≤ C(1+|Y−Z|^{−s′−1}), and M ≥ c(1+|t|+|t′|). With w = t′−t and w_⊥ its component orthogonal to t, (1−ξ²)^{1/2} = |w_⊥|/|t′|. So |t||t′|ω = |t|^{j−2}|t′|^{−1}|w_⊥|^{−(1−j)}. The integral over (z,w) of (1+|t|+|t′|)^{−s′−1}(1+|(y−z,w)|^{−s′−1})|t′|^{−1}|w_⊥|^{−(1−j)}, |z| ≤ b₀, converges and is at most C(1+|t|)^{−s′+2}: near (y−z,w) = 0 the integrand is of order at most s′+1+1+(1−j) = s+3 < d+3, uniformly for |t| ≤ 1; the singularities |t′|^{−1} and |w_⊥|^{−(1−j)} are integrable in ℝ³; for |t| ≥ 1 the first factor gives the decay.
Since ∫_{ℝ³}|t|^{j−2}(1+|t|)^{−s′+2}dt < ∞ (s′ > 5 and j < 1), (3.8) holds. So b̂_l^{(d)}[B] ≥ c_l|γ_l|²b̂_l^{(d+3)}[B′], and (A3)_d follows as in Lemma 3.4. ∎

*Remark 3.6 (not used).* In terms of the coefficients of the powers of C the operation I_j is m_n = Σ_{k≥0}w_{n,k}m′_{n+2k}, w_{n,k}(τ) = π^j[(n+2k)!/(n!k!)](j/2)_k|Γ((s+n−iτ)/2)|²/|Γ((s′+n+2k−iτ)/2)|² > 0. This formula is used in the numerical tests.

---

# 4. A form of order 13 that is positive in all dimensions

**Proposition 4.1.** *For s = 5, 7, 9, 11, 13 there is L with rational coefficients that satisfies (K1) with c_B = 2(s−1), (K2) with K = 0 (s ≤ 11), K = 1 (s = 13), and Π(x_n,e) > 0 for all integers n ≥ 0 and all e ≥ 0.*

The coefficients β(u,v) and the polynomials W_k are in `code_A/forms_alldim.json`. `code_A/verify_alldim.py` checks, in exact rational arithmetic: (K1) as an identity between Laurent polynomials; (K2) as an identity, with the symmetry, the degrees and W_k(1,0,1) = 0; it computes Π from (2.7) and proves its positivity as follows (output in `verify_alldim.out`).

*Orders 5 to 11.* For s = 5: L = L₀+(3/2)(P−Q)(P−R)(Q−R)R(PQR)^{−3} and Π = ½[(3x+1)²+e]. This is positive for all x_n, since x_n ≠ −1/3. For s = 7: 15Π = 2ex+65e+122x³−7x²−42x+12; 15Π = 64e+16 at n = 0, 65e+12 at n = 1, and at x = 1/2+X all coefficients are positive. For s = 9: 8Π = 14e²−(40x²+96x−29)e+74x⁴+256x³+93x²+56x+48;
the first and the last coefficient (as a polynomial in e) and 4·14·(74x⁴+…+48)−(40x²+96x−29)² = 2544x⁴+6656x³−1688x²+8704x+1847 are positive for x ≥ 0, and at n = 0 8Π = 14e²+67e+127/8. For s = 11: 10Π = (54x+119)e²−(148x³+582x²+300x−455)e+118x⁵+739x⁴+740x³−865x²−40x+360, with the same argument for x ≥ 1/2 (discriminant: 3584x⁶+43520x⁵+84080x⁴−49120x³+19240x²+331720x−35665); at n = 0,1 all coefficients are positive.
(Positivity of polynomials in one variable is proved by Sturm sequences.)

*Order 13.* Π has degree 4 in e and 8 in x. For n = 0,…,4 the polynomial Π(x_n,e) in e has a positive constant term and no zero in [0,∞) (Sturm). For x ≥ 2 a sum-of-squares identity is verified:
  Π(2+X,e) = q₀(X,e)+Xq₁(X,e)+e q₂(X,e)+Xe q₃(X,e), q_i = v_i^TG_iv_i,
v_i vectors of monomials, G_i symmetric rational matrices of sizes 9, 8, 6, 6, positive definite (all pivots of the exact LDL^T decomposition are positive). As the monomial 1 occurs in v₀, Π(2+X,e) > 0 for X,e ≥ 0. ∎

*Consequence.* By Proposition 2.5 the form of order 13 satisfies (A3)_d for every d ≥ 15, and m′_n(τ) > 0 for all n and τ ≠ 0.

*How the coefficients were found (not part of the proof; scripts in `code_A/search/`).* The L with vertex sum 0 form a linear space that is computed by linear algebra; positivity on a grid is a linear programme; the solution was rounded; the matrices G_i come from semidefinite programming with exact correction of the rounding errors.

---

# 5. Forms in fixed dimension

**Proposition 5.1.** *For each of the 14 pairs (s₁,d₁) of Table 2 there is L of order s₁ with rational coefficients that satisfies the hypotheses of Proposition 2.6 in dimension d₁. So these pairs are positive.*

The coefficients β(u,v) (19 to 169 numbers with two or three decimals) are in `code_A/certificates_fd.json`. For each pair `code_A/verify_fd.py` checks in exact rational arithmetic (output `verify_fd.out`): v ≥ 0, u+v ≤ H, Σ_uβ(u,0) = 0; (K1) with c_B = 2(s₁−1); it computes 𝒫(X,e) from (2.10) and, with integers l₀ and k and a rational c > 0 given in the file,
 – for l ≥ l₀: the polynomial (X′+e′+c)^k𝒫(X_{l₀}+δX′,δe′), δ = d₁²/4, has only non-negative coefficients and a positive constant term. Since X_l ≥ X_{l₀} for l ≥ l₀, 𝒫(X_l,e) > 0 for all l ≥ l₀ and e ≥ 0;
 – for each l < l₀: (e′+c)^k𝒫(X_l,δe′) has only non-negative coefficients and a positive constant term, so 𝒫(X_l,e) > 0 for e ≥ 0.
Here 3 ≤ l₀ ≤ 6 and 0 ≤ k ≤ 40 (k = 0 for s₁ = 37, 43, 49). ∎

---

# 6. Proof of Theorems 1 and 3

Theorem 3 is contained in Lemmas 3.1, 3.3 and 3.4 (if (s′,d′) is positive with B′, then B = I_jB′ satisfies (A1), (A2), (A3)_d).

*(c)* is [I, Theorems 1 and 2]: for d−s ≤ 3, and also for s ≤ 3, the kernel VL₀ of [I] satisfies (A1), (A2) ([I, (5.2)] is equivalent to (A2)) and (A3) ([I, Theorem 2(b),(c)]; the exceptional case of equality in condition (G) does not occur, since for min(s,d−s) ≤ 3 the inequality (G) is strict).

*(a)* Let B′ be the form of order 13. If s = 13: for d ≥ 15 use Proposition 2.5, for d = 14 use (c). If 1 < s ≤ 12: let j = 13−s ≥ 1 and let d′ ≥ 15 be an integer with d′−d ≥ j. B′ satisfies (A1), (A2) and (A3)_{d′}; by Lemmas 3.3 and 3.4 I_jB′ makes (s,d) positive. If 12 < s < 13: d ≥ 13; if d = 13, 14 or 15, then d−s ≤ 3 and (c) applies; if d ≥ 16, use Lemma 3.5 with j = 13−s (s′ = 13 ≤ d, d+3 ≥ 15).

*(d)* Let s = s₁: d ≤ d₁ and Lemma 3.1 (or d = d₁). Let s ≤ s₁−1, j = s₁−s ≥ 1 and d−s ≤ d₁−s₁. Then d₁−d ≥ s₁−s = j, and Theorem 3(ii) applies.

*(b)* Let d ≤ 50. If s ≤ 13 use (a), if d−s ≤ 3 use (c). Otherwise 13 < s < 47. Take the smallest s₁ of Table 2 with s ≤ s₁−1. The intervals are: s₁ = 15: (13,14]; s₁ = 17, 19, …, 37: (s₁−3,s₁−1]; s₁ = 43: (36,42]; s₁ = 49: (42,48]. With σ the left end point, d−s < 50−σ, and 50−σ ≤ d₁−s₁ in all cases:

| s₁ | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 29 | 31 | 33 | 35 | 37 | 43 | 49 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 50−σ | 37 | 36 | 34 | 32 | 30 | 28 | 26 | 24 | 22 | 20 | 18 | 16 | 14 | 8 |
| d₁−s₁ | 41 | 39 | 37 | 32 | 30 | 28 | 26 | 24 | 22 | 20 | 18 | 16 | 14 | 8 |

So (d) applies. ∎

---

# 7. Proof of Theorem 2

Let B be the kernel of a positive pair, divided by c_B/(2(s−1)), so that the vertex sum is 2(s−1)p_s as for the kernel of [I]. The proofs of [I, Sections 4.9 and 5–9] use the following properties of the kernel B_x and of the functions b_l, and no others. (Good pairs are to be replaced by positive pairs everywhere.)

1. *∫∬B_xdν³ = 2(s−1)∫|R^sν|²dν for dν = ρdx, ρ ∈ L¹∩L^∞* [I, Theorem 2(a)]. By (A2) ∭|B_x||ρρρ| < ∞: if r = |y−z| is the smallest distance then |B_x| ≤ Cp^{−s−1}r^{1−s} with p = |x−y|, q ≍ p, and ∫_{r≤2p}r^{1−s}|ρ(z)|dz ≤ C min(p^{d+1−s},1), so the integral over y,z is at most C∫min(p^{d−2s},p^{−s−1})|ρ(y)|dy < ∞, uniformly in x (d−2s > −d). If p is the smallest distance, |B_x| ≤ Cq^{−s−1}p^{1−s}, r ≍ q, and the argument is the same with y,z in other roles.
So the triple integral may be symmetrized: it is ⅓·2(s−1)∭p_sdν³ = 2(s−1)∫|R^sν|²dν.
2. *The bounds [I, (5.2)]:* |B_x(y,z)| ≤ Cp^{−s−1}r^{1−s} if 1/e ≤ p/q ≤ e, and ≤ C(pq)^{−s}min(p/q,q/p) otherwise. They follow from (A2): in the first case M ≍ p and μ ≥ cr; in the second case, say p < q/e, M ≍ q and μ ≍ p. From them [I, (5.3)] follows (growth), and the bound |B_x(y,z)| ≤ C(δ)(1+|y−z|^{1−s}) for |y−x|,|z−x| ≥ δ/2, which is the majorant in [I, 5.3]. B is continuous on 𝒯.
3. *The first part of [I, Theorem 2′].* On U = {p,q,r > δ}, which is invariant under permutations, ∭_UB_xdν³ = ⅓∭_U2(s−1)p_sdν³ = 2(s−1)∭_UK(x−y)·K(x−z)dν³. On E = {p,q > δ, r ≤ δ} only the bounds of item 2 are used.
4. *The second part (Q_{x,δ} is a sum of squares, hence ≥ 0)* and [I, Lemma 4.9] use (A3), b_l ≥ 0, item 2 and the completeness of ⊕L²(b_ldτ).
5. *[I, Theorem 3]* uses |φ̃(τ)|² ≤ C(ψ)b_l(τ) for all τ, where φ̃(τ) = ∫φ(t)t^{s+iτ}dt/t decreases faster than every power, and φ̃(0) = 0 if l ≠ 1. This follows from the lower bounds in (A3). (No exceptional case occurs.)
6. [I, Sections 6–8] use only Theorems 2′ and 3 of [I], growth, and published theorems on square functions. [I, Section 9] uses Theorem 2′ and Q_{x,δ} ≥ 0.

This proves Theorem 2. (For the last statement of (iii) see [I, 8.2]; for the second one [I, 8.3] with [I₂, Lemma A.4], I₂ = `constructor_A2.md` of the same folder.) ∎

---

# 8. Edge cases and sanity checks

1. *Degenerate triangles* (collinear points) are allowed in 𝒯; D = 0 there and nothing is singular.
2. *τ = 0.* For K = 0 b_l(0) = 0 for all l ≠ 1. For the form of order 13 (K = 1) also b_3(0) > 0 (x_3−1 = 0). This is no contradiction to the fact that s-planes must be in the null space for integer s: planes have only components of even degree l.
3. *The old obstruction.* For (6,12) the kernel of [I] has b_0(τ) < 0 for small τ. The null forms have b_l(0) = 0 for even l, but they change the coefficient of τ² at 0.
4. *Numerical tests* (`code_A/check_numeric.py`, output `check_numeric.out`; floating point): (A) for s = 5, 7, 9, 11, 13 and d = 9, 14, 13, 16, 17, l = 0,1,2,5, τ = 0.6, 4: direct quadrature of the kernel, formula (2.9) and the series (2.8) agree (relative difference of quadrature at most 5·10⁻⁶; (2.8) and (2.9) agree in all printed digits). (B) The kernels I_3B′ and I_{2.5}B′ for the form B′ of order 9, i.e. s = 6 and s = 6.5, computed by three-dimensional quadrature:
 the vertex sum is the multiple (3.4) of p_s (relative error at most 3·10⁻⁴), and the multipliers in dimension 12 are positive and agree with Remark 3.6 within the accuracy of the coarse grid (about 6 % for the smallest value, about 1 % or less for the others). So a form for the pair (6,12), where the kernel of [I] is not positive, has been tested without using any formula of Sections 2–4.
5. *Outside Theorem 1* [numerical; linear programming on grids]. For s = 15 no form of the type (K1), (K2) that is positive in all dimensions was found for K ≤ 4 (the best margin tends to about −0.005 in a normalization in which it is +0.05 for s = 13, K = 2); this suggests, but does not prove, that this class ends between s = 13 and s = 15 if d → ∞. In fixed dimension, K = 0, the pairs (15,60), (19,50), (23,60), (27,54), (31,62) are feasible on the grid, (15,100) and (19,76) are not.
 So Table 2 can be enlarged somewhat with more work, but the method in this form does not give all pairs.
6. *Is something hidden in s > 13?* Nothing in the proofs of Section 2 or 3 depends on s ≤ 13; the restriction comes only from the existence of the certificates.

---

# 9. Match with the sheets

"Proved range" now: **1 < s < d with s ≤ 13, or d ≤ 50, or d−s ≤ 3, or (s,d) in one of the rectangles (d); and, by [I], min(s,d−s) ≤ s_d.** Open range: d ≥ 51, s > 13, d−s > 3, except the rectangles.

| Sheet | Question | Answered now | Open |
|---|---|---|---|
| N041 | bounded R^s_ν ⟹ Wolff energy; comparability of γ_{s,+} and the Riesz capacity, s ∉ ℤ | proved range, in all seven formulations of the sheet | open range |
| N045 | no non-zero finite measure with H^s(supp ν) < ∞ and bounded R^s_ν, s ∉ ℤ | proved range | open range |
| N050 | R^n bounded on L²(H^n|_E), 0 < H^n(E) < ∞ ⟹ E n-rectifiable | all integers n ≤ 13 in every dimension; all n if d ≤ 50; d−n ≤ 3 | integers n ≥ 14, d−n ≥ 4, d ≥ 51, except the rectangles |
| N046 | n-AD-regular, bounded R^n_ν ⟹ uniformly rectifiable | the same integer pairs (independent of the preprint quoted on the sheet) | — |
| N037 | geometric criterion for R^m_ν | the same integer pairs, both criteria | as N050 |
| N056 | all homogeneous kernels bounded ⟹ Wolff energy | proved range (the Riesz kernels suffice) | open range |

---

# 10. Novelty and credit

- *Null forms.* The null forms V(λR) with an antisymmetric λ, their multipliers, and the numerical observation that they repair the bad pairs are due to the auditor of [I] (`targets/riesz-square-function/audit_hostile_A.md`, Section 7, and `code_audit_A/lead_null_forms.py`); the explicit positive form for s = 5 (triple (0,1,2)) is due to the coordinator. New here: the larger class (2.1), (K2) (L antisymmetric only in P,Q; powers of D/(PQR)), Lemmas 2.1–2.4 for it, and the certificates.
- *Change of dimension* (Section 3) and with it the reduction of all real s to odd integers: new here. The idea of integrating out variables is classical; the observation that F^{−κ}, κ > 0, is a positive definite kernel on the fibres makes it work for real j.
- *Theorem 2* is the chain of [I]; credit for its parts is given there.
- *Literature.* [I] contains the search record of 21 December 2026 for identities of this type; no earlier decomposition of ∫|R^sν|²dν into non-negative terms for s > 1 was found. For this file no further search was made. Verdict for Theorems 1–3: NEW AS FAR AS WE CAN TELL.

---

# 11. What an auditor should attack hardest

1. Lemma 2.1, second case: the leading part of L is annihilated by V. This is where W_k(1,0,1) = 0 is used, and it is what makes the kernel as small as in (A2) near x = y.
2. Lemma 2.3: the analytic continuation in ζ, in particular for small n, where the single terms are not integrable.
3. Lemma 2.4: the Abel limit and the domination; (2.9) for l = 0, 1.
4. Lemma 3.4: absolute convergence and the exchange of sum and integral in the expansion of ω; the case j = 1.
5. Lemma 3.5: analytic continuation in j, and the integrability (3.8).
6. The programs. An auditor should write his own program from (2.7) and (2.10) and read only the numbers β(u,v). For Table 2 it is enough to recompute 𝒫(X,e) and the signs.
7. Section 7: whether some property of the kernel of [I] was overlooked.

---

# 12. Proposed sheet text (LaTeX)

For N041; the other sheets need only the new definition of the ranges.

```latex
\newcommand{\provedrange}{if $s\le13$ (in every dimension $d>s$), if $d\le50$, and if $d-s\le3$}
\newcommand{\openrange}{$d\ge51$, $s>13$ and $d-s>3$ (some of these pairs are also settled)}

\smallskip\noindent\emph{More pairs.} The kernel $B_x$ can be changed without changing the triple integral: one may add every kernel $N_x(y,z)$, symmetric in $y,z$, with
$N_x(y,z)+N_y(x,z)+N_z(x,y)=0$. With $P=|x-y|^2$, $Q=|x-z|^2$, $R=|y-z|^2$ and $V=P\partial_P-Q\partial_Q+(P-Q)\partial_R$ such kernels are obtained as $N=VL$ from suitable
Laurent polynomials $L$ in $P,Q,R$, antisymmetric in $P,Q$. For odd integers $s$ the multipliers of $B_x+N_x$ are products of Gamma functions and polynomials with rational coefficients, so their positivity is a finite computation in
exact arithmetic. In this way we find a kernel for $s=13$ that is positive in all dimensions, and kernels for $14$ further pairs $(s_1,d_1)$ with $15\le s_1\le49$, $53\le d_1\le57$. Moreover, integration over $j$ additional variables turns
a positive kernel for $(s',d')$ into a positive kernel for $(s'-j,d)$, $d\le d'-j$; with the density $(16\,\mathrm{area}^2)^{(j-3)/2}$ this makes sense for real $j$. Hence all real $s\le13$ and all $d\le50$ are covered, and the
theorem holds for these pairs with the same proof.
```

References: [I] and the audit record in `targets/riesz-square-function/`; no new entries in the bibliography are needed.

---

# Errata after the audit (22 December 2026, 04:35 PT)

From `audit_hostile_A.md`, Section 1, and `blind_reconstruction_A.md`, Section 6 (item 1 was found by both). No proof changes.
1. *Theorem 3(ii) and Lemma 3.4.* Add the hypothesis s′−j < d. (Without it (s′−j,d) is not an admissible pair; example (s′,d′) = (10,11), d = 2, j = 1.) In Section 6 it always holds.
2. *After (2.7).* "v ≥ −K for all pairs" is no extra assumption; it follows from (K2).
3. *Sections 9 and 12.* For d ≥ 51 the pairs with 3 < d−s ≤ s_d of [I] are also settled (s_51 = 3.19…; no integers). The open range is d ≥ 51, s > 13, d−s > s_d, minus the rectangles of Theorem 1(d). For integers s = n the rectangles cover all pairs with d ≤ 52; the first open one is (20,53).
4. *Section 12, sheets.* For the new pairs the identity of N041 and the criterion of Menger curvature type of N037 hold with the kernel B_x+N_x, not with B_x.
5. *Section 8, item 5.* The remark that the class of kernels ends between s = 13 and s = 15 concerns integer exponents u, v only. Where the method ends is treated in `constructor_A2.md`: no pair with s ≥ 62, d−s ≥ 36, or with s ≥ 32, d−s ≥ 60, is positive.
6. *Credit.* Operations that change the dimension of positive definite functions by integration are classical (Matheron's "montée" and "descente").
