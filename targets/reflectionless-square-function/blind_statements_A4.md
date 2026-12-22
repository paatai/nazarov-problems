Curated by Paata Ivanisvili

# Statements only: conditional reductions for N052(a), 4/3 <= s < 3/2, and a negative result on the natural correction

No proofs and no indication of the method. This file is self-contained for the three statements of `constructor_A4.md` that are proved there; it uses results of `constructor_A.md` ([A], audited text md5 5b7bfee3...) as facts. The definitions of nice, Λ-nice, reflectionless, K_s, θ_μ, spherical harmonics and nice measures are those of `blind_statements_A.md`, Section 1.

## 1. Definitions

* d >= 3, 1 < s < 3/2, κ_c = 2(2-s) in (1,2). χ_R, φ_ε, ν = χ_Rμ, m = ν(R^d), Φ(r) = ∫θ_ν(x,r)^2dν(x) as in `blind_statements_A.md`; ν_ε = ν*φ_ε.
* *Running system.* 0 < κ_1 < κ_c, s < κ_2 < 3-s, W:(0,∞) -> (-∞,0) smooth with W' > 0, W(∞) = 0 and, for all j >= 0, |(r d/dr)^jW'(r)| <= C_jr^{-s-κ_1} for r <= 1 and <= C_jr^{-s-κ_2} for r >= 1. K_W(z) = W'(|z|)z/|z|. Ψ:(0,∞)^2 -> R Borel, with some a < d such that |Ψ(p,q)| <= C_Tp^{-a}q^{-a} for 0 < p,q <= T, for every T > 0.
* For y,z in R^d\{0}, y != z:
      𝒦(y,z) = ½[ |y|^{-s-1}y·K_W(y-z) + |z|^{-s-1}z·K_W(z-y) ] + ½[ Ψ(|y|,|y-z|) - Ψ(|y|,|z|) + Ψ(|z|,|y-z|) - Ψ(|z|,|y|) ],
  and 𝒬_x(ρ) = ∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz for ρ bounded with compact support (absolutely convergent).
* *(RF) for (s,d):* there are a running system (W,Ψ) and 0 < a_0 < b_0 with
  (P1) 𝒬_0(ρ) >= 0 for all real ρ in C_c^∞(R^d);
  (P2) for every φ in C_c^∞((a_0,b_0)) with ∫_0^∞φ(t)t dt = 0 and every spherical harmonic Y there is c(φ,Y) > 0 with 𝒬_0(ρ) >= c(φ,Y)∫_1^2|∫φ(|y|/r)Y(y/|y|)ρ(y)dy|^2dr/r for all real ρ in C_c^∞(R^d).
* *Homogeneous forms and (HF).* For 0 < Re κ < 3-s let W_κ(r) = -r^{1-s-κ}/(s+κ-1); for a function h_κ on (0,∞) let Ψ_κ(p,u) = p^{-2s-κ}h_κ(u/p). For real κ and suitable h_κ the form 𝒬_0 with (W_κ,Ψ_κ) (homogeneous, rotation invariant) is 𝒬_0(ρ) = Σ_{l,m}∫_RM_l(ξ;κ)|∫|y|^{-s-κ/2-iξ}Y_{lm}(y/|y|)ρ(y)dy|^2dξ.
  *(HF) for (s,d)*, d >= 3, 1 < s < 3/2: there are 0 < κ_- < κ_c, s < κ_+ < 3-s, b in [0,κ_-/2), N_0, δ in (0,1/2] with δ > (κ_+-κ_-)/4, and functions h_κ for κ in S = {κ_- < Re κ < κ_+} such that
  (a) κ -> h_κ(x) is analytic, h_κ is locally Lipschitz in x and real for real κ, |h_κ(x)|+x|h_κ'(x)| <= C(1+|Im κ|)^{N_0}x^{1-s-Re κ}(1+x)^b;
  (b) the multipliers M_l(ξ;κ) extend analytically to |Im ξ| < δ, κ in S, and M_l(i(κ-κ_c)/2;κ) = 0 for all even l if |κ-κ_c|/2 < δ;
  (c) with N_l = M_l/(ξ^2+(κ-κ_c)^2/4) for even l, N_l = M_l for odd l, ⟨ξ⟩ = (1+l^2+ξ^2)^{1/2}, μ_l(ξ) = ⟨ξ⟩^{s-d-3} for even l and (1+ξ^2)⟨ξ⟩^{s-d-3} for odd l, and N_l = ⟨ξ⟩^κν_l: |∂_ξ^jν_l(ξ;κ)| <= C_j(1+|Im κ|)^{N_j}μ_l(Re ξ)(1+|ξ|)^{-j} for |Im ξ| < δ, κ in S, j >= 0, and ν_l(ξ;κ) >= c_0μ_l(ξ) for real ξ and real κ in S, with constants independent of l.
* *The natural correction:* V(u) = ½[(1+s)W(u)+uW'(u)], Ψ(p,u) = -p^{-s-1}V(u). (For W(r) = -r^{1-s-κ}/(s+κ-1) this gives V = (1-κ/2)W.)

## 2. Facts that may be used (from [A])

(G1) *Finiteness and main estimate.* If μ is a 1-nice reflectionless measure for the s-Riesz transform and 0 < κ < κ_c, then ∫∫_0^∞θ_ν(x,r)^2r^{-κ}(dr/r)dν(x) <= C(d,s,κ)mR^{-κ} for all R > 0.
(G2) *Mollification.* Let 0 < κ < 2, s+κ < d, and let K be an odd C^1 kernel on R^d\{0} with |K(z)| <= C|z|^{-s-κ}, |∇K(z)| <= C|z|^{-s-κ-1}. For a 1-nice μ, F = K*φ_ε*φ_ε*ν and J_K = ½∬K_s(a-b)·[F(a)-F(b)]dν(a)dν(b),
      | ∫R^sν_ε·(K*ν_ε)dν_ε - J_K | <= C ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r,   ω_κ(t) = t for t <= 1, t^{-1-κ/2+(2-κ)/4} for t >= 1,
  and the right side tends to 0 along some sequence ε_j -> 0 if ∫∫_0^∞θ_ν^2r^{-κ}(dr/r)dν < ∞.
(G3) *The reflectionless property.* In (G2), if μ is also reflectionless, J_K = lim_{δ->0}½∬(K*φ_ε*φ_ε)(x-z)·[V_δ(x)-V_δ(z)]dν(x)dν(z), where for x,z in B(0,2R) and ϱ = |x-z| >= δ, |V_δ(x)-V_δ(z)| <= C(ϱ/R)(1+log^+(R/ϱ)), and the pairs with |x-z| < δ contribute 0 in the limit.
(G4) *Rigidity.* If λ != 0 is a measure, σ > 0, and ∫φ(|z-y|)Y((z-y)/|z-y|)dλ(z) = 0 for all y in supp λ, all spherical harmonics Y and all φ in C_c^∞(0,∞) with ∫_0^∞φ(t)t^{σ-1}dt = 0, then λ is a multiple of a point mass, or σ is an integer and λ = cH^σ on an affine σ-plane.
(G5) *The homogeneous form.* Let 0 < κ < 2, s+κ < d, W_κ(r) = -r^{1-s-κ}/(s+κ-1), and let 𝒬_0^κ be the form above with W = W_κ and the natural correction. Then for bounded real ρ with compact support 𝒬_0^κ(ρ) = Σ_{l,m}∫_Rβ_l(ξ;κ)|∫|y|^{-s-κ/2-iξ}Y_{lm}(y/|y|)ρ(y)dy|^2dξ with
      β_l(ξ;κ) = c ξ Im k_l(ξ;κ),   c = π^{d/2-1}Γ((d+1-s-κ)/2)/(2(s+κ-1)Γ((s+κ-1)/2)),
      k_l(ξ;κ) = Γ((l+s+κ/2+iξ)/2)Γ((l-1+κ/2-iξ)/2)/[Γ((l+d-s-κ/2-iξ)/2)Γ((l+d+1-κ/2+iξ)/2)],
  and β_l(ξ;κ) >= c_l min(ξ^2,|ξ|^{-d}) with c_l > 0 depending on d, s, κ, l, because s < 3.

(G6) *Weyl calculus* (Hörmander, *The analysis of linear partial differential operators III*, Sections 18.4–18.6; Bony–Chemin 1994 for the Wiener property): composition and L^2 boundedness of Weyl operators with symbols in S(m;g), and the Wiener property of Op^W(S(1;g)), for slowly varying temperate metrics g on R^2 with uncertainty parameter h <= 1 and admissible weights m; the constants depend only on the structure constants of g and m and on finitely many seminorms of the symbols.

## 3. Statements to be proved

**Theorem A4.1.** Let d >= 3, 1 < s < 3/2, and suppose (RF) for (s,d). Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

**Proposition A4.2.** Let d >= 3, 1 < s < 3/2, let (W,Ψ) be a running system with the natural correction Ψ. Then (P1) fails; moreover, for every l >= 0 and every real spherical harmonic Y of degree l there is a real g in C_c^∞(0,∞) with 𝒬_0(g(|y|)Y(y/|y|)) < 0.

**Proposition A4.3.** Let d >= 3, 1 < s < 3/2, and suppose (HF) for (s,d). Then (RF) holds for (s,d); in particular every nice reflectionless measure for the s-Riesz transform in R^d is zero.

## 4. Not claimed

(RF) or (HF) for any pair (s,d) with s >= 4/3; so nothing about N052(a) itself for s in [4/3+η_d,3/2).
