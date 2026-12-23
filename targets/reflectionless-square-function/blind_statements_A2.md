Curated by Paata Ivanisvili

# Statements only: small-scale planarity and the endpoint of the growth theorem for reflectionless measures (problems N055, N052(a))

No proofs and no indication of the method. This file is self-contained for the two theorems of `constructor_A2.md`; it uses results of `constructor_A.md` ([A], md5 5b7bfee3...), which are under a separate audit, as facts. The definitions of nice, reflectionless, K_s, θ_μ and the condition (P) are those of `blind_statements_A.md`, Sections 1 and 2.

## 1. Definitions

* d >= 3; s in (1,d-1) not an integer; k = ⌈s⌉, so 2 <= k <= d-1; κ_c = 2(k-s) in (0,2). (P): s <= 3, or s >= d-3, or d <= 11.
* χ in C_c^∞(B(0,2)), 0 <= χ <= 1, χ = 1 on B(0,1), fixed; χ_R = χ(·/R). For a measure μ and R > 0: ν = χ_Rμ, m = ν(R^d).
* h_κ(R) = ∫∫_0^∞ θ_ν(x,r)^2 r^{-κ} (dr/r) dν(x) with ν = χ_Rμ.
* For ν on R^d: ν^{x,r}(F) = r^{-k}ν(x+rF), D_ν(x,r) = r^{-k}ν(B(x,r)), M = 2k+6,
   𝓕_k = {f in C^2(R^d): |∂^αf(y)| <= (1+|y|)^{-M}, |α| <= 2}, ||T||_* = sup{|∫f dT| : f in 𝓕_k}, N_ν(x,r) = ∫(1+|y|)^{-M}dν^{x,r}(y),
   δ_ν(x,r)^2 = inf over c >= 0 and k-dimensional linear subspaces L of { ||ν^{x,r}-cH^k|_L||_*^2 + N_ν(x,r)∫|y''|^2(1+|y|)^{-M-2}dν^{x,r}(y) },
   y'' the component of y orthogonal to L.
* For κ in (0,κ_c): the functions ψ = φ(|u|)Y(u/|u|), φ in C_c^∞(0,∞), Y a spherical harmonic, with the moment condition ∫_0^∞φ(t)t^{s+κ/2-1}dt = 0; V^ψ_rν(x) = r^{-s}∫ψ((y-x)/r)dν(y).

## 2. Facts that may be used (from [A]; μ is a 1-nice reflectionless measure for the s-Riesz transform, (P) holds, 0 < κ < κ_c)

(F1) *Finiteness and main estimate [A, 6.2, 6.3(a)].* h_κ(R) <= C(d,s,κ) m R^{-κ} for all R > 0 (in particular h_κ(R) is finite), and h_κ(R) <= C m R^{-κ} a^p(1+log(1/a))^2 with a = min(1,mR^{-s}), p = (2-κ)/(s+1).
(F2) *Slow growth [A, 6.3(b), with the remark constructor_A2.md, 3.0].* If 0 < g < s, C_1 > 0 and μ(B(0,t)) <= C_1t^g for all t >= 1, then for R >= 1 and η in (0,1]: h_κ(R) <= C(d,s,κ,g){ η^2h_κ(4R)+C_1^3η^{-2s}R^{3g-2s-κ} }.
(F3) *A one-sided bound for square functions [A, 3.5, 4.1(a), 6.1].* There is a number J(κ,ε,R) for 0 < ε <= R with: for finitely many ψ as above, Σ_ψ∫∫_0^∞|V^ψ_rν(x)|^2r^{-κ}(dr/r)dν(x) <= C sup_{0<ε<=R}|J(κ,ε,R)|; the constant depends on d, s and the chosen ψ, but is uniform for κ in (0,κ_c) if the ψ depend continuously on κ (in C^k for all k, with supports in a fixed compact set of R^d\{0}).
(F4) *Upper bound for J [A, 4.4].* |J(κ,ε,R)| <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}(1+log^+(R/r))dr/r, C = C(d,s) uniformly in κ in (0,κ_c).
(F5) *Upper bound for J under slow growth [A, 4.5].* If μ(B(0,t)) <= C_1t^g for t >= 1 with g < s, then for R >= 1, |J(κ,ε,R)| <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}N_1(x,r)dr/r with N_1(x,r) = ∫_{r/4}^∞θ_μ(x,t)dt/t + r^{-1}∫_0^{6r}θ_μ(x,t)dt; C = C(d,s,g) uniformly in κ in (0,κ_c).
(F6) *Rigidity [A, 5.1].* If λ != 0 is a measure and ∫φ(|z-y|)Y((z-y)/|z-y|)dλ(z) = 0 for all y in supp λ, all spherical harmonics Y and all φ in C_c^∞(0,∞) with ∫_0^∞φ(t)t^{σ-1}dt = 0, then λ is a multiple of a point mass, or σ is an integer and λ = cH^σ on an affine σ-plane.
(F7) For s < 4/3 and for s = 4/3 every nice reflectionless measure is zero ([A, Theorems 1 and 5(a)]).

## 3. Statements to be proved

**Theorem A2.1.** Let d >= 3, let s in (1,d-1) be not an integer, k = ⌈s⌉, and suppose (P). Let μ be a 1-nice reflectionless measure for the s-Riesz transform, R > 0 and ν = χ_Rμ. Then

      ∫∫_0^∞ δ_ν(x,r)^2 (dr/r) dν(x) <= C(d,s) R^{-2(k-s)} μ(B(0,2R)).

In particular δ_μ(x,r) -> 0 as r -> 0 for μ-almost every x.

**Theorem A2.2.** Let d >= 3, let s in (1,d-1) be not an integer, k = ⌈s⌉, and suppose (P). If μ is a nice reflectionless measure for the s-Riesz transform with limsup_{R->∞}R^{-2k/3}μ(B(0,R)) < ∞, then μ = 0. Equivalently, limsup_{R->∞}R^{-2k/3}μ(B(0,R)) = ∞ for every non-zero nice reflectionless μ.

## 4. Not claimed

Nothing for integer s, and nothing about the lower limit (all large R) at its critical exponent.
