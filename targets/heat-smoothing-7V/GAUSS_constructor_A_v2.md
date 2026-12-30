Curated by Paata Ivanisvili

# N213, constructor A: heat smoothing in Gauss space with the rate 2d/p

Problem: N213 (heat smoothing for tail spaces), Gauss space. Written in the folder `targets/heat-smoothing-7/`, now in `targets/heat-smoothing-7V/`. Found Wednesday 30 December 2026, 09:40 PT; this text 09:55 PT.

**Version 2, 30 December 2026 (integrator).** Base: the audited text `GAUSS_constructor_A.md`, md5 444873e83ee7b5fcb810672bbffde553. The issues 1 to 4 of the hostile audit are carried out at the places marked [issue 1] to [issue 4]; nothing else in the mathematics was changed.

**Status: COMPLETE PROOF for Gauss space; hostile audit VALID WITH FIXES, blind reconstruction PROVED at level 1 (`AUDIT.md`). NOT claimed: the cube.** The theorem is Theorem 1.1 of `paper/heat-smoothing-gauss-space` (final) and item (xii) of the sheet N213. This text found it a second time.
The method (dual norm over holomorphic functions, second variation, ∂̄-estimate with the weight of the extremal function itself) is Line W's: `heat-smoothing-7W/constructor_W.md`, cited as [W]. New here: the family of measures (holomorphic Hermite measures in Ornstein–Uhlenbeck time), for which the key inequality is again sharp, and which gives 2/p instead of 1/(p−1).

## 1. Claims
> Let γ be the standard Gaussian measure on ℝⁿ and N the number operator, N H_α = |α|H_α.
>
> **Theorem G.** Let p ≥ 2, n ≥ 1, d ≥ 0 and let f be a finite linear combination (complex coefficients) of Hermite polynomials H_α with |α| ≥ d. Then
>  (a) Re∫|f|^{p−2} f̄ Nf dγ ≥ (2d/p)∫|f|^p dγ;   (b) ‖e^{−tN}f‖_{L^p(γ)} ≤ e^{−2dt/p}‖f‖_{L^p(γ)} for all t ≥ 0.
>
> **Theorem G' (convexity).** Let 1 < p′ < 2, f ≠ 0 a polynomial on ℝⁿ. For σ > 0 put τ = (e^{2σ}−1)/2 and let ν_σ be the law of √(1+τ)X+i√τY on ℂⁿ (X, Y independent standard Gaussian vectors of ℝⁿ). Let N*_σ(f) be the supremum of |∫fK dγ| over all entire K on ℂⁿ with ∫|K|^{p′}dν_σ ≤ 1. Then σ ↦ log N*_σ(f) is convex on (0,∞).
>
> **Sharpness.** 2/p is best possible as a constant for all d, already for n = 1. By the proof of [Cor26, Theorem 5] there is for every d ≥ 1 a real function F_d ≠ 0 on the line, in the domain of N in L^p(γ) and orthogonal to all polynomials of degree < d, with ∫|F_d|^{p−2}F_dNF_d dγ ≤ (2/p+C_p(log(d+1)/d)^{1/2})·d·∫|F_d|^p dγ. By the extension to L^p(γ) below, no constant > 2/p is possible in (a) or (b). For a fixed d the best rate can be larger than 2d/p: for d = 1 and real f the rate (2p−2)/(p²−2p+2) is known (Heilman, Mossel and Oleszkiewicz). [issue 2]
>
> **Corollary (vector values).** Theorem G holds with the same constant for functions with values in a Hilbert space, and for values in any closed subspace of L^p(μ), with norms in L^p(γ;X).

(b) follows from (a) by (d/dt)‖f_t‖_p^p = −p Re∫|f_t|^{p−2}f̄_tNf_t. For p = 2 use orthogonality. From now on p > 2.
**Extension to L^p(γ).** (b) holds for every f ∈ L^p(γ) that is orthogonal to all polynomials of degree < d, and (a) for every such f in the domain of N in L^p(γ). *Proof.* Let Q_d be the orthogonal projection onto the polynomials of degree < d. It is bounded on L^p(γ), because all H_α are in L^{p′}(γ). Polynomials are dense in L^p(γ); if g_j are polynomials with g_j → f, then f_j = g_j−Q_dg_j → f−Q_df = f, and (b) holds for f_j. It passes to the limit, because e^{−tN} is a contraction on L^p(γ). If f is in the domain of N, then ‖e^{−tN}f‖_p^p has at t = 0+ the derivative −p Re∫|f|^{p−2}f̄Nf dγ, and (b) gives (a). ∎ The same holds for values in a Hilbert space. [issue 1]
Corollary W2 of [W] has 1/(p−1) in place of 2/p; 2/p > 1/(p−1) for p > 2.

## 2. Notation
p′ = p/(p−1) ∈ (1,2), s = p′/2 ∈ (½,1), a = p/2 = s/(2s−1) > 1. ζ = x+iy ∈ ℂⁿ, ∂_j = ∂/∂ζ_j, ∂̄_j = ∂/∂ζ̄_j, 𝒪 = holomorphic functions, B_R = {|ζ| < R}, 0 < R ≤ ∞.
τ = (e^{2σ}−1)/2, so 1+2τ = e^{2σ} and dτ/dσ = 1+2τ. ν_σ also denotes the density, ν_σ = e^{−ψ},
  ψ = |x|²/(2(1+τ))+|y|²/(2τ)+(n/2)log(τ(1+τ))+n log 2π.                                                     (2.1)
N_{σ,R}(K) = (∫_{B_R}|K|^{p′}dν_σ)^{1/p′}, N_σ = N_{σ,∞}.
Facts. (F1) ∂_τν_σ = ½(Δ_x+Δ_y)ν_σ = 2Σ∂_j∂̄_jν_σ. (F2) Integration by parts: ∫ζ_jg dν_σ = ∫[∂_j+(1+2τ)∂̄_j]g dν_σ, ∫ζ̄_jg dν_σ = ∫[∂̄_j+(1+2τ)∂_j]g dν_σ
 (from ∫x_jg = (1+τ)∫∂_{x_j}g, ∫y_jg = τ∫∂_{y_j}g).
(F3) If K ∈ 𝒪(B_R), N_{σ,R}(K) ≤ 1, then |K(ζ)| ≤ C exp( (|x|²/(1+τ)+|y|²/τ)/(2p′)+C|ζ| ) for |ζ| < R−1, C = C(n,σ), locally uniform in σ > 0 (sub-mean value property of |K|^{p′} on the unit ball around ζ). For R = ∞ derivatives have the same bound.
 So sets {N_{σ,R} ≤ 1} are normal families, and all integrals below converge absolutely, because 1/p′ < 1.

## 3. The two ends
Let f be as in Theorem G, ‖f‖_p = 1, Φ = f̄|f|^{p−2} (‖Φ‖_{p′} = 1, ∫fΦdγ = 1), k = Re∫ΦNf dγ.
> **Lemma 1.** N_σ(K) ≥ ‖K‖_{L^{p′}(γ)} for entire K, and σ ↦ N_σ(K) is non-decreasing. So N*_σ(f) ≤ 1.
*Proof.* ν_σ is the law of X+√τ(U+iV), U, V standard and independent of X. |K|^{p′} is plurisubharmonic and U+iV is invariant under rotations (e^{iθ_1},…,e^{iθ_n}). Then Hölder. ∎

> **Lemma 2.** N*_σ(f) ≥ Re∫Φe^{−aσN}f dγ = 1−(p/2)kσ+O_f(σ²), σ → 0.
*Proof.* K_σ := e^{−aσN}Φ. By Mehler's formula with ϱ = e^{−aσ} it is entire, and since |Φ| ≤ C(1+|x|)^m, |K_σ(ζ)| ≤ C(1+|x|)^m exp(ϱ²|y|²/(2(1−ϱ²))), and similarly for its derivatives. Integrability of |K_σ|^{p′} against ν_σ needs p′ϱ²τ < 1−ϱ², i.e. (p′/2)(e^{2σ}−1) < e^{pσ}−1: true.
 It is enough to show N_σ(K_σ) ≤ 1, because ∫fK_σdγ = ∫Φe^{−aσN}f dγ.
 (i) For ε > 0 let ψ_ε(U) = (U+ε)^s−ε^s, u = ψ_ε(|K_σ|²), J(σ) = ∫u dν_σ. On entire functions N = Σ(−∂_j²+ζ_j∂_j). With (F1), ∂_ju = ψ_ε′K̄∂_jK, ∂_j²u = ψ_ε′K̄∂_j²K+ψ_ε″K̄²(∂_jK)² and U = |K|²,
   J′ = 2(1+2τ)∫Σ∂_j∂̄_ju dν_σ + 2aReΣ∫[∂_j²u−ψ_ε″K̄²(∂_jK)²−ζ_j∂_ju]dν_σ.
 By (F2) ∫ζ_j∂_ju = ∫[∂_j²u+(1+2τ)∂_j∂̄_ju]. As ∂_j∂̄_ju = (ψ_ε′+Uψ_ε″)|∂_jK|² ≥ 0, a > 1, 1+2τ ≥ 1:
   J′ ≤ 2∫{(1−a)(ψ_ε′+Uψ_ε″)+aU|ψ_ε″|}|∂K|²dν_σ = 2s∫(U+ε)^{s−2}{(1−a)(sU+ε)+a(1−s)U}|∂K|²dν_σ = 2s∫(U+ε)^{s−2}(1−a)ε|∂K|²dν_σ ≤ 0,
 because s−a(2s−1) = 0. Let ε → 0: σ ↦ ∫|K_σ|^{p′}dν_σ is non-increasing.
 (ii) σ → 0: K_σ(√(1+τ)x+i√τv) = ∫(2π)^{−n/2}exp(−(w−iθv)²/2)Φ(ϱ√(1+τ)x+√(1−ϱ²)w)dw, θ² = ϱ²τ/(1−ϱ²) → 1/p. This tends to Φ(x) and is bounded by C(1+|x|)^me^{θ²|v|²/2}; p′θ² → p′/p < 1. By dominated convergence ∫|K_σ|^{p′}dν_σ → ∫|Φ|^{p′}dγ = 1. ∎

> **Lemma 3.** If f = Σ_{d≤|α|≤D}b_αH_α, then N*_σ(f) ≤ C_fe^{−dσ} for all σ > 0.
*Proof.* Let N_σ(K) ≤ 1 and F(t) = ∫K·conj(H_α)dν_t, 0 < t ≤ σ. By (F1) F′(t) = 2(1+2τ)Σ∫∂_jK·conj(∂_jH_α)dν_t. By (F2) for ζ̄_j and g = K·conj(∂_jH_α): |α|F = ∫K·conj(NH_α)dν_t = (1+2τ)Σ∫∂_jK·conj(∂_jH_α)dν_t. So F′ = 2|α|F. For t → 0, F(t) → ∫KH_αdγ (‖K‖_{L^{p′}(ν_t)} ≤ 1, p′ > 1: uniform integrability).
 Hence |∫KH_αdγ| = e^{−2|α|σ}|∫K·conj(H_α)dν_σ| ≤ e^{−2|α|σ}‖H_α‖_{L^p(ν_σ)} ≤ C_αe^{−|α|σ}, as |√(1+τ)X+i√τY| ≤ e^σ(|X|+|Y|). ∎

## 4. Second variation
Fix 2 < R < ∞, σ > 0, K_0 ∈ 𝒪(B_R), ∫_{B_R}|K_0|^{2s}dν_σ = 1, ⟨F⟩ = ∫_{B_R}F|K_0|^{2s}dν_σ. Let K_1 ∈ 𝒪(B_R), ∫_{B_R}|K_1|²|K_0|^{2s−2}dν_σ < ∞, g = K_1/K_0, E(z) = ∫_{B_R}|K_0+zK_1|^{2s}dν_{σ+Re z}.
> **Lemma 4.** (1/2π)∫_0^{2π}log E(re^{iθ})dθ = r²Λ+o(r²), r → 0, with Λ = Var(sg−½∂_σψ)−¼⟨∂_σ²ψ⟩, Var F = ⟨|F|²⟩−|⟨F⟩|².
*Proof.* This is Lemma 4 of [W] for a general smooth positive density on a bounded domain; the proof is the same: with G = ∂_σν/ν = −∂_σψ and ∂_σ²ν/ν = G²−∂_σ²ψ the mean of E−1 over the circle is r²{s²⟨|g|²⟩+sRe⟨gG⟩+¼⟨G²−∂_σ²ψ⟩}+o(r²), and E = 1+2Re(zc)+O(r²), c = ⟨sg+½G⟩, so the mean of log E is r²{⟨|sg+½G|²⟩−¼⟨∂_σ²ψ⟩−|c|²}+o(r²). ∎

## 5. The key inequality
**Pointwise identity.** With ψ_τ = ∂_τψ, ψ_ττ = ∂_τ²ψ, c_0 = (1+2τ)/(4τ(1+τ)), q = 1/(τ(1+τ)):
  c_0^{−1}Σ_j|∂̄_jψ_τ|² − (n/2)q² = ψ_ττ + (2/(1+2τ))ψ_τ    on ℂⁿ.                                            (5.1)
*Check.* ψ_τ = −|x|²/2(1+τ)²−|y|²/2τ²+(n/2)(1/(1+τ)+1/τ), |∂̄_jψ_τ|² = ¼(x_j²/(1+τ)⁴+y_j²/τ⁴), ψ_ττ = |x|²/(1+τ)³+|y|²/τ³−(n/2)(1/(1+τ)²+1/τ²).
 Coefficient of |x|²: left τ/((1+2τ)(1+τ)³); right 1/(1+τ)³−1/((1+2τ)(1+τ)²) = the same. Of |y|²: left (1+τ)/((1+2τ)τ³); right 1/τ³−1/((1+2τ)τ²) = the same. Constants: right −(n/2)(1+2τ+2τ²)/(τ²(1+τ)²)+n/(τ(1+τ)) = −(n/2)/(τ²(1+τ)²). ∎
Moreover ∂_σψ = (1+2τ)ψ_τ and ∂_σ²ψ = (1+2τ)²ψ_ττ+2(1+2τ)ψ_τ, i.e. ∂_σ²ψ = (1+2τ)²·[right side of (5.1)].                              (5.2)
Also ∂_j∂̄_kψ = c_0δ_jk and ∂̄_k∂̄_jψ_τ = c_0qδ_jk.

> **Lemma 5.** For every n, s and compact I ⊂ (0,∞) there is C such that for σ ∈ I, R > 2 and K_0 as in section 4 with m := ∫_{R−1<|ζ|<R}|K_0|^{2s}dν_σ ≤ ¼ there is K_1 as in section 4 with Λ(K_1) ≤ C√m.
*Proof.* By (5.2) it is enough to find w ∈ 𝒪(B_R) with
   ∫_{B_R}|ψ_τK_0−w|²|K_0|^{2s−2}dν_σ ≤ c_0^{−1}⟨Σ|∂̄_jψ_τ|²⟩−(n/2)q²+C√m;                                  (5.3)
 then K_1 := (1+2τ)w/(2s) gives sg−½∂_σψ = −½(1+2τ)(ψ_τ−w/K_0), so Λ ≤ ¼(1+2τ)²[(left side of (5.3))−⟨ψ_ττ+(2/(1+2τ))ψ_τ⟩] ≤ C√m by (5.1).
 The proof of (5.3) is that of [W, 5.2–5.5] with other constants. Let R−½ < R′ < R, Ω′ = B_{R′}, 0 < ε < 1, φ = (1−s)log(|K_0|²+ε)+ψ, e^{−φ} = (|K_0|²+ε)^{s−1}ν_σ, norms in L²(Ω′,e^{−φ}). (φ_{jk̄}) ≥ c_0Id, since log(|K_0|²+ε) is plurisubharmonic. Ω′ is a ball, so strongly pseudoconvex.
 Let u be the minimal solution of ∂̄u = α := ∂̄(ψ_τK_0) = K_0Σa_jdζ̄_j, a_j = ∂̄_jψ_τ. By Hörmander's density lemma and the Bochner–Kodaira–Morrey inequality ‖∂̄β‖²+‖∂̄*β‖² ≥ Σ_{j,k}‖∂̄_kβ_j‖²+c_0‖β‖²,
   ‖u‖² ≤ sup_β{2Re⟨α,β⟩−c_0‖β‖²−Σ_j‖∂̄_jβ_j‖²},   β smooth up to the boundary, in Dom ∂̄*.
 Put β = c_0^{−1}α+β′. As ∂̄_jα_j = c_0qK_0, we have ∂̄_jβ_j = qK_0+∂̄_jβ′_j and
   {…} = c_0^{−1}‖α‖²−nq²‖K_0‖²+Σ_jQ_j(β′_j),   Q_j(b) = −2qRe⟨∂̄_jb,K_0⟩−‖∂̄_jb‖²−c_0‖b‖².
 Let χ = χ(|ζ|) be a cut-off, χ = 1 for |ζ| ≤ R−1, χ = 0 for |ζ| ≥ R−½, |∇χ| ≤ 3, h = χK_0, 0 < θ ≤ ½, T = ∂̄_j with maximal domain. Then h ∈ Dom T*, and
   Q_j(b) ≤ (q²/θ)‖(1−χ)K_0‖²+q²⟨T*h,((1−θ)T*T+c_0)^{−1}T*h⟩ ≤ (q²/θ)‖(1−χ)K_0‖²+(q²/(1−θ))‖h‖²·τ_j/(τ_j+c_0),   τ_j = ‖T*h‖²/‖h‖²
 (Jensen for the concave function t/(t+c_0) and the spectral measure of h for TT*). As h has compact support, ‖T*h‖² = ∫φ_{jj̄}|h|²e^{−φ}+‖∂̄_jh‖² = c_0‖h‖²+δ_j(ε)+‖(∂̄_jχ)K_0‖²,
   δ_j(ε) = (1−s)∫χ²ε|∂_jK_0|²|K_0|²(|K_0|²+ε)^{s−3}dν_σ → 0 for ε → 0: the zeros of K_0 do not contribute (the integrand is ≤ |∂_jK_0|²|K_0|^{2s−2}, which is locally integrable, [W, 5.4]).
 With τ_j/(τ_j+c_0) ≤ ½+(τ_j−c_0)/(4c_0), ‖α‖² ≤ ⟨Σ|a_j|²⟩, ‖h‖² ≤ 1, ‖(1−χ)K_0‖² ≤ m, Σ‖(∂̄_jχ)K_0‖² ≤ (9/4)m, θ = √m (θ → 0 if m = 0) and ‖K_0‖² → 1 for ε → 0, R′ → R:
   ‖u‖² ≤ c_0^{−1}⟨Σ|a_j|²⟩−nq²+(n/2)q²+C√m+o(1).
 A weak limit of the u's and w = ψ_τK_0−u give (5.3), as in [W, 5.5]. ∎

## 6. Proof of Theorem G'
Let I ⊂ (0,∞) be compact, f ≠ 0 a polynomial. For R > 4 let ℓ_R(K) = ∫_{|x|<R/2}f(x)K(x)dγ(x) (K ∈ 𝒪(B_R)) and N*_{σ,R}(f) = sup{|ℓ_R(K)| : K ∈ 𝒪(B_R), N_{σ,R}(K) ≤ 1}, ϕ_R = log N*_{σ,R}(f), ϕ = log N*_σ(f). ℓ_R is continuous for locally uniform convergence; so extremal functions exist.
**6.1** For R < ∞ the quotient ν_σ̃/ν_σ is 1+O_R(|σ−σ̃|) on B_R, so ϕ_R is Lipschitz on I.
**6.2** Let σ_j → σ in I, R_j → ∞. Then N*_{σ_j,R_j}(f) → N*_σ(f).
 *Upper bound.* For extremals K_j a subsequence converges locally uniformly to an entire K, N_σ(K) ≤ 1 by Fatou, and ℓ_{R_j}(K_j) → ∫fKdγ, because by (F3) ∫_{A<|x|<R_j/2}|fK_j|dγ → 0 for A → ∞ uniformly in j (1/(p′(1+τ)) < 1).
 *Lower bound.* Let K be entire, N_σ(K) ≤ 1, 0 < r < 1, K^r(ζ) = K(rζ). For j large ν_{σ_j}(ζ) ≤ (1+o(1))ν_σ(rζ) on ℂⁿ, so N_{σ_j}(K^r)^{p′} ≤ (1+o(1))r^{−2n}, and liminf N*_{σ_j,R_j}(f) ≥ r^{2n/p′}|∫fK^rdγ|. For r → 1 the right side tends to |∫fKdγ| (locally uniform convergence and boundedness in L^{p′}(γ), p′ > 1).
 *No mass near the boundary.* Let m_R(σ) be the mass of |K|^{p′}ν_σ in R−1 < |ζ| < R for an extremal K of N*_{σ,R}(f). Then sup_I m_R → 0: otherwise a limit K of extremals would have N_σ(K)^{p′} ≤ 1−δ and |∫fKdγ| = N*_σ(f) > 0, a contradiction.
**6.3** Exactly as in [W, 6.3]: for σ_0 in the interior of I, K_0 extremal for N*_{σ_0,R}(f), K_1 from Lemma 5, K_z = K_0+zK_1:  ϕ_R(σ_0+Re z) ≥ log|ℓ_R(K_z)|−(1/p′)log E(z). Averages over |z| = r and Lemmas 4, 5 give
   (1/2π)∫ϕ_R(σ_0+r cosθ)dθ ≥ ϕ_R(σ_0)−(C/p′)√(m_R(σ_0))r²−o(r²).
 So ϕ_R+B_Rσ² is convex on I for suitable B_R → 0, and ϕ = lim ϕ_R is convex. ∎

## 7. Proof of Theorem G
ϕ(σ) = log N*_σ(f) is convex on (0,∞) (Theorem G'), ϕ ≤ 0 (Lemma 1), ϕ(σ) ≥ −(p/2)kσ+O(σ²) (Lemma 2). So ϕ(0+) = 0, ϕ′(0+) ≥ −(p/2)k and ϕ(σ) ≥ −(p/2)kσ for all σ > 0. By Lemma 3 ϕ(σ) ≤ log C_f−dσ. Divide by σ → ∞: d ≤ (p/2)k. ∎

## 8. Remarks
1. **Sharpness, second route.** [W, audit 3.3] proves that 1/(p−1) is sharp in flat space. Let F be a real trigonometric polynomial on 𝕋^m with frequencies |k|² ≥ d_0 and k_flat(F) ≤ (1/(p−1)+η)d_0‖F‖_p^p. For b < s′ < p′/2 the construction in the sheet ("Outline of the argument", item (b): weight dγ_{s′}/dγ_1 times F(rx) minus its projection to low levels, r → ∞) needs only s′ < p′/2, so it works for p > 2,
 and gives Gaussian tail functions of level D ~ br²d_0 with k/D → k_flat(F)/(bd_0). For b → p′/2 the limit is (2/p′)/(p−1) = 2/p: the two sharp constants fit together. [checked by hand, not written out]
2. The same measures ν_σ in the time τ (additive noise) are the case μ = γ of [W, notes_W W27 (d)], where log N*_τ is convex in τ. Convexity in σ = ½log(1+2τ) is stronger, because N* is decreasing; it is what gives the exact constant. (5.1) says that nothing is lost.
3. By the central limit theorem 2/p is also an upper bound for the constant on the cube. Whether 2/p (or any c_p > 0) holds on the cube is open.
4. *Proof of the corollary on vector values.* If X ⊂ L^p(μ), apply (b) to the scalar functions x ↦ f(x)(ω) for almost every ω and integrate over μ (Fubini). A separable Hilbert space is a subspace of L^p(μ), μ Gaussian: v ↦ Σ_iv_ig_i, E|Σv_ig_i|^p = c_p|v|^p (with complex Gaussian g_i if the scalars are complex). [issue 3] The same remark applies to Theorem W1 and Corollary W2 of [W]. For values in L^r, 2 < r ≠ p, this argument gives nothing.

## 9. Numerical checks (`code_A/gauss2p.py`)
Identity (5.1) by computer algebra: difference 0. n = 1, 14 random polynomials f of degree ≤ 4, p = 3, 4, 6, σ around .15, .4, .8: second differences of log N*_σ(f) in σ ≥ .15. n = 1, minimum of k/d over tail functions (levels d,…,d+6): p = 4: .875, .820, .769, .756 for d = 1, 2, 4, 6 (bound .5); p = 3: ≥ .860 (bound .667); p = 6: ≥ .664 (bound .333).

## 10. Hardest steps for an auditor
1. Lemma 2: the integration by parts (F2) and the use of 1+2τ ≥ 1. 2. Identity (5.1) and formula (5.2) (change of time). 3. Lemma 5: ∂̄_jα_j = c_0qK_0 with a constant q, the only place where the measure enters besides (5.1). 4. Section 6.2: the pairing ℓ_R on a ball and the lower bound by dilation.

## 11. Proposed text for the sheet
\item In Gauss space the full linear rate holds with the best constant: for $p\ge2$ and every $f$ orthogonal to all polynomials of degree less than $d$, $\|e^{-tN}f\|_{L^p(\gamma)}\le e^{-2dt/p}\|f\|_{L^p(\gamma)}$, in all dimensions, also for values in a Hilbert space; $2/p$ cannot be improved \cite[Theorem~5]{Cort26}. The proof shows that the dual norm of $f$ over entire functions with respect to the law of $\sqrt{1+\tau}X+i\sqrt\tau Y$ is log-convex in $\sigma=\frac12\log(1+2\tau)$.

## 12. Literature verdict
Known to me: 2/p is an upper bound for the constant ([Cor26, Theorem 5]); d/(log d)² ([Cor26]) and d/log(ed) (this project) were the best rates before [W]; [W] has 1/(p−1), and its audit states that the best constant lies in [1/(p−1),2/p]. For n = 1 the linear rate is known for all 1 < p < ∞, with a constant that is not specified, and in all dimensions for analytic polynomials (Eskenazis and Ivanisvili, Sharp growth of the Ornstein–Uhlenbeck operator on Gaussian tail spaces, arXiv:2011.01359, Corollary 2). For d = 1 see Heilman, Mossel and Oleszkiewicz. For 1 < p < 2 the linear rate is false in high dimension (Heilman and Ivanisvili, arXiv:2612.36345). No source for the linear rate in all dimensions for p > 2 was found. [issue 4]
