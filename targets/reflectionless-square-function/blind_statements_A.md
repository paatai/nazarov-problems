Curated by Paata Ivanisvili

# Statements only: reflectionless measures for the s-Riesz transform (problems N052(a), N055, N047)

No proofs and no indication of the method. Level 2 hints are in the separate file `blind_hints_A.md`.

## 1. Definitions and normalisations

* d >= 2, 0 < s < d, K_s(v) = v|v|^{-s-1} for v in R^d\{0} (so |K_s(v)| = |v|^{-s}; no other constants). "Measure" = non-negative Borel measure on R^d that is finite on bounded sets. B(x,r) is the open ball. H^k is the k-dimensional Hausdorff measure. ⌈s⌉ is the smallest integer >= s.
* For a measure μ: θ_μ(x,r) = μ(B(x,r))/r^s. μ is **Λ-nice** if θ_μ(x,r) <= Λ for all x in R^d and all r > 0; **nice** if it is Λ-nice for some Λ < ∞. (No boundedness of a singular integral operator is assumed, and no lower bound for μ(B(x,r)).)
* Lip_0 = Lipschitz functions on R^d with compact support, ||f||_Lip = Lipschitz constant.
* For a nice μ and f, φ in Lip_0 put

      <R(fμ),φ>_μ = ∬ K_s(x-y) (1/2)[f(y)φ(x) - φ(y)f(x)] dμ(x)dμ(y)

  (absolutely convergent for nice μ). For f in Lip_0 with ∫f dμ = 0 put

      <R(fμ),1>_μ = <R(fμ),ψ>_μ + ∫ [ ∫K_s(x-y)f(y)dμ(y) ] (1-ψ(x)) dμ(x),

  where ψ in Lip_0 is any function that is 1 in a neighbourhood of supp f (the value does not depend on ψ; the outer integral converges absolutely because ∫f dμ = 0).
* A nice measure μ is **reflectionless** (for the s-Riesz transform) if <R(fμ),1>_μ = 0 for every f in Lip_0 with ∫f dμ = 0. The zero measure is reflectionless.
* For ρ bounded with compact support R^sρ = K_s*ρ, and for μ = ρdx, R^sμ = K_s*ρ (vector valued).

## 2. Condition on (s,d)

(P): s <= 3, or s >= d-3, or d <= 11.

## 3. Facts from the literature that may be used

**[JN18]** B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, arXiv:1409.8556 (numbering of the arXiv version). Here for the kernel K_s, with α = 1.
For δ > 0 let K_δ(v) = K_s(v)(|v|/max(δ,|v|))^{s+1}, K_δ(0) = 0, and K^δ = K_s - K_δ (so K^δ = 0 for |v| >= δ). For a nice μ and f, φ in Lip_0 (or φ = 1), <T^δ(fμ),φ>_μ = ∬K^δ(x-y)(1/2)[f(y)φ(x)-φ(y)f(x)]dμ(x)dμ(y).

(L1) *(Definition 3.4, (3.16), (3.18), (4.1), Lemma 7.1.)* Let μ be a non-zero Λ-nice reflectionless measure. There are continuous functions T̄_{μ,δ}(1): R^d -> R^d, δ > 0, such that
   (3.16)  T̄_{μ,δ}(1)(x) - T̄_{μ,δ}(1)(x') = ∫[K_δ(y-x) - K_δ(y-x')]dμ(y) for all x, x';
   (3.18)  T̄_{μ,δ}(1)(x) - T̄_{μ,Δ}(1)(x) = ∫_{B(x,Δ)}[K_δ(y-x) - K_Δ(y-x)]dμ(y) for 0 < δ <= Δ and all x;
   (4.1)   ∫T̄_{μ,δ}(1) f dμ = -<T^δ(fμ),1>_μ for all f in Lip_0;
   (Lemma 7.1)  sup_{δ>0}|T̄_{μ,δ}(1)(x)| <= C(s,d,Λ) for every x in R^d.

(L2) *(Lemma 5.2.)* If μ is Λ-nice, f in Lip_0, φ bounded and Lipschitz, then for δ > 0
   |<T^δ(fμ),φ>_μ| <= C δ (||f||_Lip||φ||_∞ + ||f||_∞||φ||_Lip) μ(supp f ∩ [supp φ]_δ), where [E]_δ is the closed δ-neighbourhood and C = C(s,d,Λ). In particular |∫T̄_{μ,δ}(1)f dμ| <= Cδ||f||_Lip μ(supp f) if μ is also reflectionless.

(L3) *(Lemma 8.2.)* If μ_k is a uniformly diffuse sequence of measures that converges weakly (against C_c(R^d)) to μ, then <R(fμ_k),φ>_{μ_k} -> <R(fμ),φ>_μ for all f, φ in Lip_0. (Every sequence of Λ-nice measures with a common Λ is uniformly diffuse and has uniformly restricted growth at infinity.)

(L4) *(Lemma 8.4.)* Let μ_k be a uniformly diffuse sequence of measures with uniformly restricted growth at infinity that converges weakly to μ; let γ_k >= 0, γ_k -> 0, and let R_k in (0,∞] converge to R in (0,∞]. If |<R(fμ_k),1>_{μ_k}| <= γ_k for every f in Lip_0(B(0,R_k)) with ||f||_Lip < 1 and ∫f dμ_k = 0, then <R(fμ),1>_μ = 0 for every f in Lip_0(B(0,R)) with ||f||_Lip < 1 and ∫f dμ = 0.
   In particular, a weak limit of Λ-nice reflectionless measures (common Λ) is reflectionless.

**[EN18]** V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform*, arXiv:1701.04500.
(L5) *(Lemma 2.2 and its consequence.)* Let μ be a measure with a continuous density and compact support and let 0 < s < d-1. Then for every ball B = B(x_0,r) with outer normal n and surface measure σ on ∂B,
   ∫_{∂B}(R^sμ·n)dσ ≈ r^{d-s-1}μ(B) + r^d∫_{|x-x_0|>=r}|x-x_0|^{-s-1}dμ(x) (comparable with constants depending on d and s; only the bound from below by c r^{d-s-1}μ(B) is needed).

Classical facts (Funk–Hecke formula, Hecke's identity, Stirling's formula, Hardy's inequalities, the Cauchy–Schwarz inequality, Schur's test) may be used.

## 4. Statements to be proved

**Theorem 1.** Let d >= 3 and 1 < s < 4/3. Every nice measure on R^d that is reflectionless for the s-Riesz transform is the zero measure.

**Theorem 2.** Let d >= 3, let s in (1,d-1) be not an integer, suppose (P), and put k = ⌈s⌉. Let μ be a non-zero nice reflectionless measure for the s-Riesz transform. Then
(a) liminf_{R->∞} R^{-g}μ(B(0,R)) = ∞ for every g < 2k/(3s+3-2k);
(b) limsup_{R->∞} R^{-g}μ(B(0,R)) = ∞ for every g < 2k/3;
(c) for μ-almost every x and every t < k, μ(B(x,r)) = o(r^t) as r -> 0.
(By Theorem 1 one may assume s >= 4/3. The exponent in (a) is larger than s/2 for s < (1+√97)/6, for 2 < s < (1+√17)/2 and for 3 < s < (5+√217)/6.)

**Theorem 3.** Let d >= 3 and 1 < s < 4/3. There is C = C(d,s) such that for every continuous ρ >= 0 with compact support and μ = ρdx: sup_{R^d}|R^sμ| <= C sup_{supp μ}|R^sμ|.

**Theorem 4.** Let 1 < s < d, 0 < κ < 2, s' = s+κ < d, σ = s+κ/2, and let ρ be bounded, real, with compact support, dρ = ρdx. Put w(y) = (1-s')^{-1}∫|y-z|^{1-s'}dρ(z), so ∇w = R^{s'}ρ, and

      Q_x(ρ) = ∫ [ (y-x)·∇w(y) - (1-κ/2)(w(y)-w(x)) ] |y-x|^{-s-1} dρ(y).

(a) ∫ R^sρ · R^{s'}ρ dρ = ∫ Q_x(ρ) dρ(x).
(b) Q_x(ρ) = Σ_{l,m} ∫_R β_l(ξ) | ∫|y-x|^{-σ-iξ}Y_{lm}((y-x)/|y-x|)dρ(y) |^2 dξ, where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l on S^{d-1},
   β_l(ξ) = c ξ Im k_l(ξ), c = π^{d/2-1}Γ((d+1-s')/2) / (2(s'-1)Γ((s'-1)/2)) > 0,
   k_l(ξ) = Γ((l+σ+iξ)/2)Γ((l-1+κ/2-iξ)/2) / [Γ((l+d-σ-iξ)/2)Γ((l+d+1-κ/2+iξ)/2)].
(c) If s <= 3, or s+κ >= d-3, or d <= 11, then β_l(ξ) > 0 for all l >= 0 and all real ξ != 0. In particular Q_x(ρ) >= 0 for every x.

**Theorem 5.** Let d >= 3.
(a) There is η_d > 0 such that Theorem 1 and Theorem 3 hold for all 1 < s < 4/3+η_d. In particular they hold for s = 4/3. (No explicit value of η_d is claimed.)
(b) Let 1 < s < 2, let μ be a 1-nice reflectionless measure for the s-Riesz transform, R > 0, χ in C_c^∞(B(0,2)) a fixed cut-off with 0 <= χ <= 1 and χ = 1 on B(0,1), χ_R = χ(·/R), and ν = χ_Rμ. Then

      ∫∫_0^∞ δ_ν(x,r)^2 (dr/r) dν(x) <= C(d,s) R^{-2(2-s)} μ(B(0,2R)).

   In particular δ_μ(x,r) -> 0 as r -> 0 for μ-almost every x.
   Here δ_ν is defined as follows. ν^{x,r}(F) = r^{-2}ν(x+rF) (the exponent is 2, not s). 𝓕 = {f in C^2(R^d): |∂^αf(y)| <= (1+|y|)^{-8} for |α| <= 2}, ||T||_* = sup{|∫f dT| : f in 𝓕}, N_ν(x,r) = ∫(1+|y|)^{-8}dν^{x,r}(y), and

      δ_ν(x,r)^2 = inf { ||ν^{x,r} - cH^2|_L||_*^2 + N_ν(x,r)∫|y''|^2(1+|y|)^{-10}dν^{x,r}(y) },

   where the infimum is over c >= 0 and all 2-dimensional linear subspaces L, and y'' is the component of y orthogonal to L.

## 5. Not claimed

Nothing is claimed for integer s, nor for N052(a) with non-integer s in [4/3+η_d, d-1).
