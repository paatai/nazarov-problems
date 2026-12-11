# Constructor H (eighth pass) — uncentered-maximal-dimension (N029): cubes, fixed λ ∈ (0,1): Lemma R, box and homogeneous level sets

Status: eighth pass, started 2026-12-11 02:59 UTC; this version 04:11 UTC. Unaudited; every proof below is single-pass.
Scratch code: `code_H/` (evidence only).

## 0. Summary

Setting: averaging body Q = [−1,1]ⁿ (the paper's K = Q; in §4c, K is instead the body whose dilates are the level sets of f),
λ ∈ (0,1) fixed, M_λf(x) = sup{⟨f⟩_S : S = c + rQ, x ∈ c + λrQ}; σ = 1/(2+λ),
α = (1+λ)σ, β = (1−λ)σ; γ = γ_n(λ) > λ/(1+λ) (paper, thm:coverage / eq:kappa; verified). For f ≥ 0: E_u = {f > u},
m(u) = |E_u|, D(u) = |{M_λf > u} \ E_u|. Main new notion: the **single-band inequality**
  (P_n)(θ, c₁):   ∫_{θt}^{t} D(u) du ≥ c₁·t·m(t)   for every t > 0.
It is p-free, involves one band of levels below t, and gives the gain at every p directly (H4).

1. [proved] **Proposition H1 (one band of levels for a drifted average on ℝ).** U with values in [−A, B], EU = −μ < 0, density;
   Tψ(y) = Eψ(y + U); ψ ≥ 0 non-increasing with ψ ≥ s on (−∞, y₀), ψ ≤ s on (y₀, ∞), and sup{ψ > θs} < ∞. Then the band
   gain of G = max{ψ, Tψ} over the levels [θs, s] is at least (μ/2 − θA)·s, both for the weight e^y (times e^{y₀}) and for
   Lebesgue measure. Proof: a potential P_φ = k∗φ of the clipped profile, which is ≥ (1−θ)μ at the edge by the drift and 0
   beyond the band; the part of ψ below the band costs at most θ(A − μ) (§2).
2. [proved] **Theorem H2 = Lemma R of constructor G, for every n ≥ 1 and n = ∞.** For every non-increasing ψ ≥ 0 with
   ∫ψ^pe^y < ∞ and every p > 1: Γ_n(ψ) = ∫[max{ψ, T_nψ}^p − ψ^p]e^y ≥ c(λ,p)∫ψ^pe^y, c(λ,p) = (λσ/4)(p−1)/(θ^{1−p} − 1),
   θ = λσ/(4 log(2+λ)) ≥ λ/14. Input **Lemma H0** [proved]: EU_n ≤ −λσ for every n ≥ 1 (Jensen; G4 had −λσ + 1/n).
3. [proved] **Theorem H7 (single band for box level sets).** If for every u ∈ [θt, t] the set {f > u} is an axis-parallel open
   box (any centres, any side lengths, nested) or empty, and 0 < θ < λ/(2+λ), then ∫_{θt}^tD ≥ ½(λ(1−θ)/2 − θ)·t·m(t), in
   every dimension. Proof: disjoint prisms over the 2n faces of E_t; on each prism the band profile is one-dimensional and the
   face-local cubes x − λse_j + s[−1,1]ⁿ realise the drifted average of H1 (unweighted); an exact identity (Lemma 4.1:
   Σ_j E min{1, min_{k≠j}(r_k/r_j)V_k} = 1) shows the face-local cubes carry total mass m(t)/2. **Theorem H7′** [proved]:
   the same for rotated boxes R(Π(a_k, b_k)) (one fixed orthogonal R, still axis-parallel averaging cubes), with constant
   ½(λ(1−θ)/2 − θ)/(1+λ); the face-local cubes are shifted by λs·sign(Re_j) and Lemma 4.1 is applied to r_k/‖Re_k‖₁.
4. [proved] **Corollary H8 (dimension-free gain).** For every n ≥ 1, p > 1, and f ∈ L^p(ℝⁿ), f ≥ 0, all of whose super-level sets
   are boxes: ‖M_λf‖_p^p ≥ (1 + (λ/8)(p−1)/((λ/6)^{1−p} − 1))‖f‖_p^p ≥ (1 + (λ/8)(p−1)(λ/6)^{p−1})‖f‖_p^p. The class contains
   all ℓ^∞-radial non-increasing f (Corollary H3, also proved separately through H2), f = min_k g_k(x_k) with unimodal g_k,
   off-centre pedestals Σa_k1_{B_k} (nested boxes), and the example of paper prop:tla; with c₁ = λ/16 it extends to f all of
   whose super-level sets are R-boxes for one fixed rotation R (H7′). Unconditional: no IJN, no Bourgain.
   This contains constructor G's G5, G6, G6′, G7, G12 (at a worse rate in p: (λ/6)^p against ((1+λ)/2)^p; constants not chased).
4′. [proved] **Theorem H9 (homogeneous level sets) and Corollary H10 (Euclidean balls).** For f = φ(‖x‖_K), K any convex body
   with 0 ∈ int K and φ non-increasing, choosing the averaging cube scale-covariantly (ρS₀(ω) at x = ρω) makes M_λ dominate an
   exact convolution in n log ρ in each direction ω, and H1 applies direction by direction: ∫_{θs}^sD ≥ E_ω[(c_ω(θ))_+]·s·m(s).
   For Euclidean balls (f = φ(|x|₂)), Jensen plus Paley–Zygmund give ∫_{θs}^sD ≥ (nλ²/1728)·s·m(s) with θ = λ/(48√3), for
   every n ≥ 1: a gain that grows with n. So (P_n) also holds for a class with curved level sets. **Corollary H11**: the same
   for cross-polytopes (f = φ(‖x‖₁)), ∫_{θs}^sD ≥ (nλ²/384)·s·m(s) with θ = λ/(16(1+λ)).
5. [proved] **Proposition H4.** (P_n)(θ, c₁) for f ⟹ ‖M_λf‖_p^p ≥ (1 + c₁(p−1)/(θ^{1−p} − 1))‖f‖_p^p for every p > 1.
6. [proved] **Proposition H5.** (P_n) with constants independent of n holds for every indicator 1_E (θ = λ/(2(1+λ)),
   c₁ = (log 2 − ½)λ/(1+λ), from paper cor:Lp(b)) and, via H1–H2, for ℓ^∞-radial non-increasing f.
7. [proved] **Proposition H6.** (a) G's Lemma L holds for every indicator 1_E (G11 had cubes), with κ = λ/(2(1+λ)), no Φ term.
   (b) "Lemma L⁺" (Lemma L plus a term C′tD(t)) still implies the target for every p (as in G10), and (P_n) ⟹ Lemma L⁺; so
   Lemma L⁺ holds for all indicators, all f with (rotated) box level sets, and all non-increasing functions of |x|₂ or ‖x‖₁.
8. **Not reached: general f.** Lemma L for general f is neither proved nor refuted; no counterexample was found. **Smallest
   missing lemma:** (P_n)(θ, c₁) for every f ∈ C_c^+, with θ, c₁ > 0 depending only on λ. By H4 it gives
   inf_n ε*_cube(n,p,λ) > 0 for every p > 1 (ε* ≳ θ^p), without Lemma L and without Bourgain; it is known for indicators of
   arbitrary sets, for (rotated) box level sets, and for f = φ(‖x‖_K) with K a cube, a Euclidean ball or a cross-polytope.
   The weakest sufficient condition known to us is Lemma L⁺. The prism argument of H7/H7′ needs flat, mutually orthogonal
   faces whose prisms stay disjoint, and level sets that only move these faces outward; H9 needs all level sets to be dilates
   of one body about one centre (§5).
9. [numerical] H1 on 2000 random non-increasing profiles per (λ, n, θ), λ ∈ {0.2, 1/3, 0.5, 0.8}, n ∈ {1, 2, 5, 20, 200, ∞},
   three θ each: the band gain exceeds the proved bound c(θ) by a factor ≥ 2.8 in all 72 cases; Lemma H0 checked in closed
   form; the potential identity (2.3) converges at rate O(h); Lemma 4.1 checked by Monte Carlo; Theorem H7 checked against a
   brute-force M_λ in the plane on random off-centre staircases (true band integral ≥ 19 times the bound), and likewise H7′
   (rotated rectangles) and H10 (discs); the inputs of H10 and H11 checked by Monte Carlo up to n = 1000 (§6).

## 1. The flat-face model (G2, G3 re-proved; G4 improved)

Throughout, f(x) = φ(‖x‖_∞) with φ : (0,∞) → [0,∞), and ‖·‖ = ‖·‖_∞.

**Lemma 1.1 (= G2, face-local cubes) [proved].** Let x ∈ ℝⁿ with x₁ = ρ = ‖x‖_∞ > max_{j≥2}|x_j|, and r = ρ − max_{j≥2}|x_j|
(r = ρ if n = 1). For 0 < s ≤ r/(2+λ), M_λf(x) ≥ A_sφ(ρ) := (2s)^{−1}∫_{ρ−(1+λ)s}^{ρ+(1−λ)s} φ(u) du. (φ need not be monotone.)
*Proof.* Let S = c + sQ, c = x − λse₁. Then x − c = λse₁ ∈ λsQ, so S is admissible at x. For y ∈ S, y₁ ∈ [ρ − (1+λ)s,
ρ + (1−λ)s] and y₁ ≥ ρ − (1+λ)s > 0, since (1+λ)s < (2+λ)s ≤ r ≤ ρ. For j ≥ 2, |y_j| ≤ |x_j| + s ≤ ρ − r + s ≤ ρ − (1+λ)s ≤ y₁,
using r ≥ (2+λ)s. So ‖y‖_∞ = y₁ and f(y) = φ(y₁) on S, and Fubini gives ⟨f⟩_S = A_sφ(ρ). ∎

**Lemma 1.2 (= G3, reduction) [proved].** Let n ≥ 1, f = φ(‖x‖_∞) ∈ L^p, p ≥ 1. Put y = n log ρ, ψ(y) = φ(e^{y/n}),
V uniform on [−α, β], U_n = n log(1 + V/n), T_nψ(y) = Eψ(y + U_n). Then
  ‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}2ⁿ Γ_n(ψ),   Γ_n(ψ) = ∫_ℝ [max{ψ, T_nψ}^p − ψ^p] e^y dy,   ‖f‖_p^p = 2ⁿ∫ψ^p e^y dy.
*Proof.* (i) M_λf ≥ f a.e.: the cubes x + rQ are admissible at x and shrink regularly to x (Lebesgue's differentiation
theorem; paper, proof of cor:Lp). So (M_λf)^p − f^p ≥ 0 a.e. (ii) Up to a null set, ℝⁿ is the disjoint union of the 2n regions
where one signed coordinate is the unique maximum of |x_j|; f and M_λf are invariant under the signed coordinate permutations
(they preserve Q). On the region {x₁ > max_{j≥2}|x_j|} write x = (ρ, ρθ′), θ′ ∈ (−1,1)^{n−1}; then dx = ρ^{n−1}dρ dθ′. So
∫h(x)dx = n2ⁿ∫₀^∞ E_{θ′}[h(ρ, ρθ′)] ρ^{n−1}dρ for h invariant under these symmetries, with θ′ uniform on (−1,1)^{n−1}.
In particular ‖f‖_p^p = n2ⁿ∫φ^pρ^{n−1}dρ. (iii) Let W = 1 − max_{j≥2}|θ′_j| = r/ρ (W ≡ 1 if n = 1). P(W ≥ 1/n) =
(1 − 1/n)^{n−1} ≥ e^{−1}, independently of ρ. On {W ≥ 1/n}, r ≥ ρ/n = (2+λ)s_n with s_n = ρ/((2+λ)n), and Lemma 1.1 gives
M_λf ≥ max{f, A_{s_n}φ(ρ)}. Hence ‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}n2ⁿ∫₀^∞[max{φ, A_{s_n}φ}^p − φ^p]ρ^{n−1}dρ.
(iv) The window [ρ − (1+λ)s_n, ρ + (1−λ)s_n] is ρ[1 − α/n, 1 + β/n] ⊂ (0,∞) (α < 1), so A_{s_n}φ(ρ) = Eφ(ρ(1 + V/n))
= Eψ(y + n log(1 + V/n)) = T_nψ(y). With ρ^{n−1}dρ = n^{−1}e^y dy both formulas follow. ∎

**Lemma H0 (the window) [proved].** Let n ≥ 1, U_n = n log(1 + V/n), V uniform on [−α, β]. Then:
(i) U_n has a density (∝ e^{u/n}) on [−α_n, β_n], α_n = −n log(1 − α/n), β_n = n log(1 + β/n);
(ii) EU_n ≤ −λσ;
(iii) α ≤ α_n ≤ α₁ = log(2+λ) and 0 < β_n ≤ β.
For n = ∞ (the limit model of G) U_∞ = V: EU_∞ = −λσ, A = α ≤ log(2+λ), B = β.
*Proof.* (i) v ↦ n log(1 + v/n) is smooth and strictly increasing on [−α, β]. (ii) EV = (β − α)/2 = −λσ. Since log is
concave, Jensen gives E log(1 + V/n) ≤ log(1 + EV/n) = log(1 − λσ/n) ≤ −λσ/n. (iii) −n log(1 − α/n) = Σ_{k≥1}α^k/(kn^{k−1})
is ≥ α and non-increasing in n; at n = 1 it is −log(1 − α) = log(2+λ) because 1 − α = 1/(2+λ). log(1 + x) ≤ x gives β_n ≤ β. ∎

(G4's bound EU_n ≤ −λσ + 1/n came from a variance estimate; Jensen gives the n-independent bound directly. This is what
removes the restriction n ≥ n₀(λ) and the appeal to IJN for small n.)

## 2. The single-band inequality (Proposition H1) [proved]

Hypotheses: U takes values in [−A, B], A, B > 0, has a density, and EU = −μ < 0. Tψ(y) = Eψ(y + U). (The density is used
only to say that P(U = B) = 0; for the windows of Lemma H0 it holds.) T is linear, positive, T1 = 1, and commutes with
translations and with multiplication by constants; if ψ is non-increasing so is Tψ, hence so is G = max{ψ, Tψ}.

For non-increasing ψ ≥ 0 the set {ψ > r} is a left half-line with supremum y(r), so its e^y dy-measure is e^{y(r)};
likewise for G, and G ≥ ψ gives Y(r) ≥ y(r), g(r) ≥ 0. By Tonelli (the integrand 1_{G>r} − 1_{ψ>r} is ≥ 0), for 0 ≤ a < b,
  (2.1)  ∫_a^b g(r)dr = ∫ [min{(G − a)_+, b − a} − min{(ψ − a)_+, b − a}] e^y dy,
  (2.2)  Γ := ∫[G^p − ψ^p]e^y dy = ∫₀^∞ p r^{p−1} g(r) dr,   ∫ψ^p e^y dy = ∫₀^∞ p r^{p−1} e^{y(r)} dr.

**Proposition H1.** Let 0 < θ < 1, s > 0, y(θs) < ∞, and let y₀ ∈ ℝ be such that ψ ≥ s on (−∞, y₀) and ψ ≤ s on (y₀, ∞)
(for instance y₀ = y(s) when y(s) ∈ ℝ). Put c(θ) = (1−θ)μ/2 − θ(A − μ) ≥ μ/2 − θA. Then
  (weighted)    ∫_{θs}^s g(r) dr ≥ c(θ)·s·e^{y₀},
  (unweighted)  ∫_{y₀}^∞ (min{Tψ, s} − max{ψ, θs})_+ dy ≥ c(θ)·s.
In particular ∫_{θs}^s g ≥ (μ/2 − θA)·s·e^{y(s)} whenever y(θs) < ∞ (trivial if y(s) = −∞).

*Proof.* *Normalisation.* ψ₁ = ψ(· + y₀)/s satisfies {ψ₁ > r} = {ψ > rs} − y₀, and the same for G (T commutes with
translation and scaling), so g_{ψ₁}(r) = e^{−y₀}g_ψ(rs) and ∫_θ^1 g_{ψ₁} = (se^{y₀})^{−1}∫_{θs}^s g_ψ; the unweighted integral is
multiplied by 1/s. So we may assume s = 1 and y₀ = 0: ψ ≥ 1 on (−∞,0), ψ ≤ 1 on (0,∞). The two forms are proved together;
the weight enters only in (2.4) below.

*Step 1 (only the band and only y > 0 matter).* Let clip(x) = min{(x − θ)_+, 1 − θ}, non-decreasing. By (2.1),
∫_θ^1 g = ∫[clip(G) − clip(ψ)]e^y. On (−∞,0), G ≥ ψ ≥ 1, so the integrand vanishes. On (0,∞), clip(G) − clip(ψ) ≥ 0 and
≥ clip(Tψ) − clip(ψ) = min{max{Tψ, θ}, 1} − max{ψ, θ} (as ψ ≤ 1 there). Hence clip(G) − clip(ψ) ≥ (min{Tψ, 1} − max{ψ, θ})_+
on (0,∞) (if Tψ < θ the right side is 0), and
  ∫_θ^1 g ≥ ∫_0^∞ (min{Tψ,1} − max{ψ,θ})_+ e^y dy.
*Step 2 (truncation).* Let ψ̃ = min{ψ, 1}: non-increasing, = 1 on (−∞,0), = ψ on (0,∞). Positivity of T gives Tψ ≥ Tψ̃,
and ψ̃ ≤ 1 gives Tψ̃ ≤ 1, so min{Tψ, 1} ≥ Tψ̃. Therefore
  ∫_θ^1 g ≥ Q := ∫_0^∞ (Tψ̃ − max{ψ̃, θ})_+ e^y dy,   and   ∫_0^∞(min{Tψ,1} − max{ψ,θ})_+ dy ≥ Q₀ := ∫_0^∞ (Tψ̃ − max{ψ̃, θ})_+ dy.
*Step 3 (decomposition).* Let Y = y(θ) = sup{ψ̃ > θ} ∈ [0, ∞) (finite by hypothesis; ≥ 0 because ψ̃ = 1 > θ on (−∞,0)).
Put φ = (ψ̃ − θ)_+ and ν = (θ − ψ̃)_+, so ψ̃ = θ + φ − ν. Then φ is non-increasing, φ = 1 − θ on (−∞,0), 0 ≤ φ ≤ 1 − θ, φ = 0 on
(Y,∞); and 0 ≤ ν ≤ θ, ν = 0 on (−∞,Y). Since T1 = 1 and max{ψ̃,θ} = θ + φ,
  Tψ̃ − max{ψ̃,θ} = a − w on ℝ,   a := Tφ − φ,   w := Tν ≥ 0.
(w1) w = 0 on (−∞, Y − B]: there y + U ≤ Y, and y + U < Y a.s. (P(U = B) = 0), where ν = 0.
(w2) ∫_{Y−B}^{Y+A} w ≤ θ(A − μ): w(y) ≤ θP(U ≥ Y − y), and with x = Y − y,
∫_{Y−B}^{Y+A}P(U ≥ Y − y)dy = ∫_{−A}^{B}P(U ≥ x)dx = E(U + A) = A − μ, because U ∈ [−A, B].
*Step 4 (the potential).* For c ∈ ℝ let
  P_φ(c) = ∫_0^∞ P(U < −x) φ(c − x) dx − ∫_0^∞ P(U > x) φ(c + x) dx
(integrands bounded and vanishing for x > A, resp. x > B). Equivalently P_φ(c) = ∫ k(c − z)φ(z)dz with
k(x) = 1_{x>0} − P(−U ≤ x) (a.e.), which vanishes outside [−B, A]. For c₁ < c₂, k(c₂ − z) − k(c₁ − z) = 1_{(c₁,c₂)}(z) −
P(c₁ < z − U ≤ c₂) for a.e. z, so by Fubini (all integrands bounded with z in a compact set)
  P_φ(c₂) − P_φ(c₁) = ∫_{c₁}^{c₂}φ − E∫1_{c₁<z−U≤c₂}φ(z)dz = ∫_{c₁}^{c₂}φ − ∫_{c₁}^{c₂}Eφ(y + U)dy,
that is,
  (2.3)  P_φ(c₁) − P_φ(c₂) = ∫_{c₁}^{c₂} a(y) dy.
Boundary values: P_φ(Y + A) = 0, since φ(Y + A − x) = 0 for 0 ≤ x < A and φ(Y + A + x) = 0 for x ≥ 0. And, since φ(−x) = 1 − θ
for x > 0 and φ ≤ 1 − θ,
  P_φ(0) ≥ (1 − θ)[∫_0^∞P(U < −x)dx − ∫_0^∞P(U > x)dx] = (1 − θ)(E U_− − E U_+) = (1 − θ)μ.
*Step 5 (three cases).* For 0 ≤ c₁ < c₂, since e^y ≥ e^{c₁} ≥ 1 on [c₁,c₂] and (a − w)_+ ≥ a − w, (2.3) gives
  (2.4)  Q ≥ ∫_{c₁}^{c₂}(a − w)_+e^y ≥ P_φ(c₁) − P_φ(c₂) − ∫_{c₁}^{c₂} w,   and the same lower bound for Q₀.
Below, every bound for Q comes from (2.4) only, so it holds for Q₀ as well.
Case 1: Y ≥ B and P_φ(Y − B) ≤ P_φ(0)/2. Take [c₁,c₂] = [0, Y − B]; w = 0 there by (w1): Q ≥ P_φ(0)/2 ≥ (1−θ)μ/2.
Case 2: Y ≥ B and P_φ(Y − B) > P_φ(0)/2. Take [c₁,c₂] = [Y − B, Y + A]; by (w2) and P_φ(Y+A) = 0,
Q ≥ P_φ(0)/2 − θ(A − μ) ≥ (1−θ)μ/2 − θ(A − μ).
Case 3: Y < B. Take [c₁,c₂] = [0, Y + A] ⊂ [Y − B, Y + A]; w ≥ 0 and (w2) give Q ≥ (1−θ)μ − θ(A − μ).
In every case Q ≥ c(θ) = (1−θ)μ/2 − θ(A − μ) = μ/2 − θA + θμ/2 ≥ μ/2 − θA. ∎

Remarks. (a) c(θ) > 0 iff θ < μ/(2A − μ). In the limit model (A = α, μ = λσ) this is θ < λ/(2+λ), valid for every λ ∈ (0,1).
(b) Only three properties of T are used: positivity with T1 = 1, translation invariance (for P_φ = k∗φ and (2.3)), and the
drift μ > 0 measured against the weight e^y (for P_φ(0) ≥ (1−θ)μ). The weight enters only through e^y ≥ 1 on [0,∞): the
band gain is counted to the right of the level set {ψ > s}, where the weight is at least its value at the edge.
(c) The hypothesis y(θs) < ∞ is automatic when ∫ψ^p e^y < ∞, since ψ > θs on (−∞, y(θs)).

## 3. Lemma R and ℓ^∞-radial functions

**Theorem H2 [proved].** Let A, B, μ be as in §2, 0 < θ < 1 with c(θ) > 0, p > 1, and ψ ≥ 0 non-increasing with
0 < ∫ψ^p e^y < ∞. Then Γ ≥ c(θ)(p−1)/(θ^{1−p} − 1)·∫ψ^p e^y dy. In the flat-face model (A = α_n, μ = −EU_n, every n ≥ 1
and n = ∞) one may take θ = λσ/(4 log(2+λ)) and c₁ = λσ/4 in place of c(θ), uniformly in n.
*Proof.* For every r > 0, y(θr) < ∞ (Remark (c)), so H1 gives e^{y(r)} ≤ (c(θ)r)^{−1}∫_{θr}^r g(r′)dr′ (trivial if y(r) = −∞).
By (2.2) and Tonelli (r′ ∈ [θr, r] iff r ∈ [r′, r′/θ]),
  ∫ψ^pe^y ≤ c(θ)^{−1}∫₀^∞ p r^{p−2}∫_{θr}^r g(r′)dr′dr = c(θ)^{−1}∫₀^∞ g(r′)·p∫_{r′}^{r′/θ}r^{p−2}dr dr′
          = c(θ)^{−1}·(θ^{1−p} − 1)/(p − 1)·∫₀^∞ p r′^{p−1}g(r′)dr′ = (θ^{1−p} − 1)/(c(θ)(p−1))·Γ.
Flat-face constants: by Lemma H0, μ ≥ λσ and A = α_n ≤ log(2+λ) for every n ≥ 1 (and for n = ∞). With θ = λσ/(4 log(2+λ)),
c(θ) ≥ μ/2 − θA ≥ λσ/2 − λσ/4 = λσ/4. Also θ ≥ (1/3)λ/(4 log 3) > λ/14. ∎

Note (p − 1)/(θ^{1−p} − 1) ≥ (p−1)θ^{p−1}, and it tends to 1/log(1/θ) as p ↓ 1, so c(λ,p) stays bounded below near p = 1.

**Corollary H3 [proved].** For every n ≥ 1, p > 1, λ ∈ (0,1) and f(x) = φ(‖x‖_∞) ∈ L^p(ℝⁿ), φ ≥ 0 non-increasing,
  ‖M_λf‖_p^p ≥ (1 + e^{−1}c(λ,p))‖f‖_p^p,   c(λ,p) = (λσ/4)(p − 1)/(θ^{1−p} − 1),   θ = λσ/(4 log(2+λ)).
Hence the infimum over all n of the best constant on this class exceeds 1 for every p > 1. The same holds for
f(x) = φ(‖(x − x₀)/R‖_∞) (M_λ commutes with translations and dilations).
*Proof.* ψ(y) = φ(e^{y/n}) is non-increasing and ∫ψ^p e^y = 2^{−n}‖f‖_p^p < ∞. Lemma 1.2 and Theorem H2 give
‖M_λf‖_p^p − ‖f‖_p^p ≥ e^{−1}2ⁿΓ_n(ψ) ≥ e^{−1}2ⁿc(λ,p)∫ψ^pe^y = e^{−1}c(λ,p)‖f‖_p^p. (If f = 0 there is nothing to prove.) ∎

Comparison with constructor G. G's Lemma R asked for this with some c(λ,p) and n ≥ n₁(λ); it is proved here for every n,
including the finitely many small n, so G7's "conditional on IJN Theorem 1 for n < n₀" is no longer needed for this class
(it contains G's class 𝒞). The rate in p is θ^{p−1} with θ ≈ λ/14, not the conjectured ((1+λ)/2)^p (G's numerics: the
infimum is ≈ (0.2–0.5)((1+λ)/2)^p/p); constants are not chased.

## 4. General f: a single-band inequality in ℝⁿ

Notation (paper §8 with M = M_λ): f ∈ C_c^+, U_t = {M_λf > t}, E_t = {f > t}, m(t) = |E_t|, D(t) = |U_t \ E_t|,
Φ(t) = ∫(f − t)_+, Ψ(t) = ∫_{Z_t}(t − f)_+ρ_t, Z_t = ℝⁿ \ U_t. Facts used: M_λf ≥ f (f continuous; small cubes x + rQ are
admissible at x), so E_t ⊂ U_t; |U_t| < ∞ (M_λ ≤ M₁, bounded on L^p); hence by the layer cake formula and Tonelli
  (4.1)  ‖M_λf‖_p^p − ‖f‖_p^p = ∫₀^∞ p t^{p−1}D(t) dt,   ‖f‖_p^p = ∫₀^∞ p t^{p−1}m(t) dt
(paper eq:layer, stated there for M₁; the proof only uses Mf ≥ f and |U_t| < ∞). For f = 1_E with 0 < |E| < ∞ the same
holds with E_t = E (t < 1), E ⊂ U_t up to a null set (density points), and |U_t| < ∞.

**Definition.** f satisfies (P_n)(θ, c₁) if ∫_{θt}^t D(u)du ≥ c₁·t·m(t) for every t > 0.

**Proposition H4 [proved].** If f ≥ 0, f ∈ L^p, M_λf ≥ f a.e., and f satisfies (P_n)(θ, c₁), then for every p > 1
  ‖M_λf‖_p^p ≥ (1 + c₁(p−1)/(θ^{1−p} − 1))‖f‖_p^p.
*Proof.* Exactly the computation of Theorem H2 with e^{y(r)} → m(r) and g → D, using (4.1):
‖f‖_p^p ≤ c₁^{−1}∫p t^{p−2}∫_{θt}^tD(u)du dt = (θ^{1−p} − 1)/(c₁(p−1))·∫p u^{p−1}D(u)du. ∎

**Proposition H5 [proved].** (a) Indicators. Let 0 < |E| < ∞, f = 1_E, and 0 < θ < γ = γ_n(λ). Then f satisfies
(P_n)(θ, c₁) with c₁ = γ log(γ/θ) − (γ − θ) > 0. Since c₁ is increasing in γ and γ > γ₀ := λ/(1+λ), the choice θ = γ₀/2
gives c₁ ≥ γ₀(log 2 − ½) for every n.
(b) ℓ^∞-radial functions. Let f = φ(‖x‖_∞) ∈ L^p(ℝⁿ), φ ≥ 0 non-increasing, n ≥ 1. Then D(u) ≥ e^{−1}2ⁿg_n(u) for every u > 0,
where g_n is the function g of §2 for ψ = φ(e^{·/n}) and T = T_n; hence f satisfies (P_n)(θ, e^{−1}λσ/4) with θ as in H2.
*Proof.* (a) For t ≥ 1, m(t) = 0. For 0 < t < 1 and 0 < u ≤ t: E_u = E, m(t) = |E|, and |U_u| ≥ γ|E|/u by paper
cor:Lp(b) (verified: third-pass Theorem C3/Corollary C4, hostile audit + blind reconstruction). As E ⊂ U_u up to a null set,
D(u) ≥ (γ/u − 1)_+|E| ≥ (γ/(u/t) − 1)_+|E|. Substituting u = tv, ∫_{θt}^tD ≥ t|E|∫_θ^γ(γ/v − 1)dv = t|E|(γ log(γ/θ) − γ + θ),
which is positive because log x > 1 − 1/x for x = γ/θ > 1. The derivative of γ log(γ/θ) − γ + θ in γ is log(γ/θ) > 0.
(b) In the notation of the proof of Lemma 1.2, for a.e. x in the region {x₁ > max_{j≥2}|x_j|} with W ≥ 1/n we have
M_λf(x) ≥ G(n log ρ), G = max{ψ, T_nψ}. Hence, up to null sets, U_u \ E_u contains the symmetrised set of such x with
G(n log ρ) > u ≥ ψ(n log ρ), and by the polar formula and P(W ≥ 1/n) ≥ e^{−1},
D(u) ≥ e^{−1}n2ⁿ∫1_{G>u≥ψ}(n log ρ)ρ^{n−1}dρ = e^{−1}2ⁿ∫1_{G>u≥ψ}e^y dy = e^{−1}2ⁿ(e^{Y(u)} − e^{y(u)}) = e^{−1}2ⁿg_n(u).
Also m(t) = 2ⁿe^{y(t)}. So ∫_{θt}^tD ≥ e^{−1}2ⁿ∫_{θt}^tg_n ≥ e^{−1}2ⁿ(λσ/4)te^{y(t)} = e^{−1}(λσ/4)t m(t) by H1 and H2. ∎

**Proposition H6 [proved].** (a) For every n ≥ 1, every measurable E with 0 < |E| < ∞, f = 1_E and every 0 < t < 1,
  Ψ(t) ≤ C_L∫_{κt}^t D(u)du,   κ = λ/(2(1+λ)),   C_L = ω/c₁ + ω/(1 − κ),   c₁ = (log 2 − ½)λ/(1+λ),
with ω = ω(λ) = min{1, (1−λ)(1+2λ)}. So G's Lemma L holds for all indicators, with no Φ term (G11: cubes only).
(b) Call Lemma L⁺ the inequality Ψ(t) ≤ (γ/2)Φ(t) + C_L∫_{κt}^tD(u)du + C′tD(t) (all f ∈ C_c^+, 0 < t < max f, κ, C_L, C′
depending only on λ). Lemma L⁺ implies inf_n ε*_cube(n,p,λ) > 0 for every p > 1. If f satisfies (P_n)(θ, c₁), then f satisfies
the inequality of Lemma L⁺ with κ = θ, C_L = ω/c₁, C′ = ω and no Φ term. In particular Lemma L⁺ holds for every f ∈ C_c^+
whose super-level sets are boxes (κ = λ/6, C_L = 8ω/λ, C′ = ω; Theorem H7), e.g. every continuous ℓ^∞-radial non-increasing f;
likewise for R-boxes (C_L = 16ω/λ; H7′) and for Euclidean-radial non-increasing f (κ = λ/(48√3), C_L = 1728ω/λ²; H10).
*Proof.* Ψ(t) = ∫_{Z_t}(t − f)_+ρ_t ≤ t∫_{Z_t}ρ_t = t·Out_λ(U_t) ≤ ωt|U_t| = ωt m(t) + ωtD(t) (paper eq:onelevel and cor:out(a),
verified, sixth pass; the first inequality uses only f ≥ 0, and for f = 1_E the set U_t, 0 < t < 1, is open with 0 < |U_t| < ∞
by the proofs of thm:lsK and cor:Lp, which is all cor:out(a) needs).
(b, second part) If (P_n)(θ, c₁) holds, ωt m(t) ≤ (ω/c₁)∫_{θt}^tD. (a) By H5(a), (P_n)(κ, c₁) holds for 1_E. For t < 1 and
u ∈ (0, t], D(u) = |U_u| − |E| is non-increasing in u (U_u decreases, E_u = E), so ωtD(t) ≤ (ω/(1−κ))∫_{κt}^tD.
Box level sets: Theorem H7 with θ = λ/6 gives (P_n)(λ/6, λ/8), as in Corollary H8; H7′ gives (P_n)(λ/6, λ/16) for R-boxes, and
H10 gives (P_n)(λ/(48√3), λ²/1728) for Euclidean-radial f.
(b, first part) As in G10: by Tonelli, ∫₀^∞t^{p−2}∫_{κt}^tD(u)du dt = ((κ^{1−p} − 1)/(p(p−1)))(X − 1)‖f‖_p^p and
∫₀^∞t^{p−2}·tD(t)dt = (X − 1)‖f‖_p^p/p, X = ‖M_λf‖_p^p/‖f‖_p^p, by (4.1). With ∫₀^∞t^{p−2}Φ = J = ‖f‖_p^p/(p(p−1)) (eq:layer),
Lemma L⁺ gives the estimate of paper prob:MLp, ∫₀^∞t^{p−2}Ψ ≤ (γ/2)J + C(X − 1)‖f‖_p^p, with C = C_L(κ^{1−p} − 1)/(p(p−1)) + C′/p.
The paper's computation after prob:MLp (verified, sixth pass) then applies: integrating eq:onelevel against t^{p−2} as in the proof
of thm:gainout gives γJ ≤ A_K(‖M_λf‖_p^p/p)^{1/2}((‖M_λf‖_p^p − ‖f‖_p^p)/p)^{1/2} + ∫t^{p−2}Ψ, hence
γ/(2p(p−1)) ≤ (A_K/p)√(X(X−1)) + C(X − 1); if X < 2 then √(X(X−1)) ≤ √2·√(X−1), and one of the two terms is ≥ γ/(4p(p−1)).
So X − 1 ≥ min{1, γ²/(32A₀²(p−1)²), γ/(4Cp(p−1))} with A_K ≤ A₀ (thm:bourgain) and γ > λ/(1+λ), for f ∈ C_c^+; Lemma density
extends this to L^p. ∎

Remarks. (1) G9 shows the band term cannot be dropped: no inequality Ψ ≤ aΦ + CtD holds. (2) (P_n) is more convenient
than Lemma L⁺: it is p-free, it involves only the level sets of f and M_λf, and H4 needs neither the transport nor
Bourgain's theorem. (3) We do not know whether Lemma L (or L⁺) implies (P_n).

### 4b. Functions whose level sets are boxes (not necessarily concentric) [proved]

A box means an open axis-parallel box Π_k(a_k, b_k), −∞ < a_k < b_k < ∞ (cubes are boxes). For a level t,
clip_t(v) := min{(v − θt)_+, (1−θ)t}; for real M, v: ∫_{θt}^t 1{M > u ≥ v} du = (clip_t(M) − clip_t(v))_+.

**Lemma 4.1 (a box identity) [proved].** For r₁, …, r_n > 0 and V_k i.i.d. uniform on (0,1),
  Σ_{j=1}^n E[min{1, min_{k≠j}(r_k/r_j)V_k}] = 1   (for n = 1 the inner minimum is +∞ and the sum is 1).
*Proof.* For Z ≥ 0, E min{1, Z} = ∫_0^1 P(Z > x)dx. With y = xr_j, the j-th term is r_j^{−1}∫_0^{r_j}Π_{k≠j}(1 − y/r_k)_+dy.
Let F(y) = Π_k(1 − y/r_k) on [0, r_min], r_min = min_k r_k. For y ≥ r_min some factor with k ≠ j vanishes unless r_j = r_min,
so every term is r_j^{−1}∫_0^{r_min}F(y)/(1 − y/r_j)dy (for ties the integrand is unchanged off a null set), and
  Σ_j r_j^{−1}F(y)/(1 − y/r_j) = F(y)Σ_j 1/(r_j − y) = −F′(y)   on [0, r_min).
Hence the sum is F(0) − F(r_min) = 1 − 0 = 1. ∎ (Monte Carlo check: `code_H/check_box_identity.py`.)

**Theorem H7 (single band for box level sets).** Let λ ∈ (0,1), n ≥ 1, 0 < θ < λ/(2+λ) and κ₁(θ) = λ(1−θ)/2 − θ > 0. Let f ≥ 0
be measurable and t > 0, and suppose that for every u ∈ [θt, t] the set E_u = {f > u} is a box or empty. Then
  ∫_{θt}^t D(u) du ≥ (κ₁(θ)/2)·t·m(t),   D(u) = |{M_λf > u} \ E_u|.
*Proof.* If E_t = ∅ there is nothing to prove. M_λ commutes with translations, so let E_t = Π_k(−r_k, r_k). For u ∈ [θt, t),
E_u ⊇ E_t is a box Π_k(a_k(u), b_k(u)) with a_k(u) ≤ −r_k and b_k(u) ≥ r_k, and a_k, b_k are monotone in u (nested boxes);
E_{θt} is bounded, so b_k(u) ≤ b_k(θt) < ∞.
*Prisms.* For j ≤ n and ± let P_j^± = {x : ±x_j > r_j, |x_k| < r_k for k ≠ j}. The 2n prisms are pairwise disjoint and disjoint
from E_t (two of them would force |x_j| > r_j and |x_j| < r_j for some j). We bound the contribution of P = P_1^+; for P_j^± the
argument is the same with coordinate j in place of 1 (and x_j ↦ −x_j, which preserves Q and commutes with M_λ, for the
minus sign). Write x = (x₁, x′), x′ ∈ Π_{k≥2}(−r_k, r_k).
*The band profile.* Let h(z) = t for z < r₁ and, for z ≥ r₁, h(z) = sup({u ∈ [θt, t) : z < b₁(u)} ∪ {0}). h is non-increasing,
since b₁ is non-increasing in u; h ≤ t on [r₁, ∞); sup{h > θt} ≤ b₁(θt) < ∞.
(i) For x ∈ P: f(x) ≥ h(x₁) and clip_t(f(x)) = clip_t(h(x₁)). Indeed, if u ∈ [θt, t) and x₁ < b₁(u), then
x ∈ Π_k(a_k(u), b_k(u)) = E_u (x₁ ∈ (r₁, b₁(u)), |x_k| < r_k), so f(x) > u; taking the supremum, f(x) ≥ h(x₁). Conversely, if
f(x) > θt, then f(x) ≤ t (x ∉ E_t), and every u ∈ [θt, f(x)) has x ∈ E_u, so x₁ < b₁(u) and h(x₁) ≥ u; thus h(x₁) = f(x). If
f(x) ≤ θt, then h(x₁) ≤ f(x) ≤ θt and both clips vanish.
(ii) Face-local cubes. For x ∈ P let s = s(x′) = ½min{r₁, min_{k≥2}(r_k − |x_k|)} > 0 and S = x − λse₁ + s[−1,1]ⁿ, which is
admissible at x. For y ∈ S: |y_k| ≤ |x_k| + s < r_k (k ≥ 2), and y₁ ≥ x₁ − (1+λ)s > r₁ − 2s ≥ 0 > −r₁. If y₁ < r₁, then y ∈ E_t
and f(y) > t = h(y₁). If y₁ ≥ r₁ and u ∈ [θt, t) with y₁ < b₁(u), then y ∈ E_u, so f(y) > u; hence f(y) ≥ h(y₁). Therefore
  M_λf(x) ≥ ⟨f⟩_S ≥ (2s)^{−1}∫_{x₁−(1+λ)s}^{x₁+(1−λ)s} h(z)dz = T_s h(x₁),   T_sh(z) := Eh(z + U^{(s)}),
with U^{(s)} uniform on [−(1+λ)s, (1−λ)s]: A = (1+λ)s, B = (1−λ)s, μ = −EU^{(s)} = λs, A − μ = s.
(iii) Counting. For u ∈ [θt, t), {x ∈ P : M_λf(x) > u ≥ f(x)} ⊂ {M_λf > u} \ E_u. By disjointness of the prisms and Tonelli,
∫_{θt}^tD ≥ Σ_{prisms}∫_{prism}(clip_t(M_λf) − clip_t(f))_+dx, and by (i), (ii) and monotonicity of clip_t, on P
  (clip_t(M_λf(x)) − clip_t(f(x)))_+ ≥ (clip_t(T_sh(x₁)) − clip_t(h(x₁)))_+ ≥ (min{T_sh(x₁), t} − max{h(x₁), θt})_+
(the last step because h ≤ t on (r₁,∞), so clip_t(h) = max{h, θt} − θt, and max{T_sh, θt} ≥ T_sh).
(iv) One line. For fixed x′, Proposition H1 (unweighted form) applies to ψ = h, level t, y₀ = r₁, and T = T_{s(x′)}
(U^{(s)} has a density; h ≥ t on (−∞, r₁), h ≤ t on (r₁, ∞); sup{h > θt} < ∞), with c(θ) = (1−θ)λs/2 − θs = s κ₁(θ):
  ∫_{r₁}^∞ (min{T_sh, t} − max{h, θt})_+ dz ≥ κ₁(θ)·s(x′)·t.
(v) Integration over the faces. If x_k is uniform on (−r_k, r_k), then r_k − |x_k| = r_kV_k with V_k uniform on (0,1); so
∫s(x′)dx′ = ½Π_{k≥2}(2r_k)·E min{r₁, min_{k≥2}r_kV_k} = ½Π_{k≥2}(2r_k)·r₁E[min{1, min_{k≥2}(r_k/r₁)V_k}]
= (m(t)/4)·E[min{1, min_{k≥2}(r_k/r₁)V_k}]. Summing over j and ± and using Lemma 4.1:
∫_{θt}^tD ≥ κ₁(θ)t·2·(m(t)/4)·Σ_j E[min{1, min_{k≠j}(r_k/r_j)V_k}] = (κ₁(θ)/2)·t·m(t). ∎

**Theorem H7′ (rotated boxes) [proved].** Let R be an orthogonal matrix, ν_k = Re_k, and call R(Π_k(a_k, b_k)) an R-box.
Under the hypotheses of H7 with "box" replaced by "R-box" (the same R for all u ∈ [θt, t]),
  ∫_{θt}^t D(u) du ≥ (κ₁(θ)/(2(1+λ)))·t·m(t).
The averaging bodies are still the axis-parallel cubes of M_λ; the result is not a change of variables of H7, since M_λ does
not commute with rotations.
*Proof.* Use the coordinates z = Rᵀy (measure preserving) and translate so that E_t = {|z_k| < r_k ∀k}. Prisms, disjointness,
the band profile h and step (i) are as in H7, written in z (for the face {z₁ = r₁}: P = {z₁ > r₁, |z_k| < r_k (k ≥ 2)}).
(ii′) For x ∈ P let σ ∈ {−1, 0, 1}ⁿ be the coordinatewise sign of ν₁ (so ν₁·σ = ‖ν₁‖₁ and |ν_k·σ| ≤ ‖ν_k‖₁), let
  s = s(x) = (1/(2(1+λ)))·min{2r₁/‖ν₁‖₁, min_{k≥2}(r_k − |z_k(x)|)/‖ν_k‖₁},
which depends only on z′ = (z₂, …, z_n), and S = x − λsσ + s[−1,1]ⁿ; |x − (x − λsσ)|_∞ ≤ λs, so S is admissible at x. For
y = x − λsσ + sv ∈ S (v ∈ [−1,1]ⁿ): z_k(y) = z_k(x) − λsν_k·σ + sν_k·v, so for k ≥ 2, |z_k(y)| ≤ |z_k(x)| + (1+λ)s‖ν_k‖₁ < r_k
(since s(1+λ)‖ν_k‖₁ ≤ ½(r_k − |z_k(x)|)), and z₁(y) ≥ z₁(x) − (1+λ)s‖ν₁‖₁ > r₁ − r₁ = 0 > −r₁. Exactly as in (ii), f(y) ≥ h(z₁(y))
on S. With y uniform in S, z₁(y) − z₁(x) = U := s(ν₁·v − λ‖ν₁‖₁), v uniform on [−1,1]ⁿ; U has a density (ν₁ ≠ 0), values in
[−(1+λ)s‖ν₁‖₁, (1−λ)s‖ν₁‖₁], and EU = −λs‖ν₁‖₁. Hence M_λf(x) ≥ Eh(z₁(x) + U), a fixed convolution along each line z′ = const.
(iii′), (iv′) As in H7, H1 (unweighted) with A = (1+λ)s‖ν₁‖₁, μ = λs‖ν₁‖₁, A − μ = s‖ν₁‖₁ gives a band gain ≥ κ₁(θ)·s‖ν₁‖₁·t
on each line.
(v′) Put ρ_k = r_k/‖ν_k‖₁ and r_k − |z_k| = r_kV_k (V_k i.i.d. uniform on (0,1) when z′ is uniform on the face). Then
s‖ν₁‖₁ = (1/(2(1+λ)))·min{2r₁, min_{k≥2}(ρ_k/ρ₁)r₁V_k} ≥ (r₁/(2(1+λ)))·min{1, min_{k≥2}(ρ_k/ρ₁)V_k}, so
∫s‖ν₁‖₁dz′ ≥ (m(t)/(4(1+λ)))·E min{1, min_{k≥2}(ρ_k/ρ₁)V_k}. Summing over the 2n faces and applying Lemma 4.1 to (ρ_k):
∫_{θt}^tD ≥ κ₁(θ)t·2·(m(t)/(4(1+λ)))·1 = (κ₁(θ)/(2(1+λ)))·t·m(t). ∎
For R = I one recovers H7 up to the factor 1/(1+λ) (H7 shifts only along e₁, so the factor is not needed there).

**Corollary H8 (dimension-free gain for box level sets).** Let λ ∈ (0,1), n ≥ 1, p > 1, and f ∈ L^p(ℝⁿ), f ≥ 0, such that every
super-level set {f > u}, u > 0, is a box or empty. Then, with θ = λ/6 and c₁ = λ/8,
  ‖M_λf‖_p^p ≥ (1 + c₁(p − 1)/(θ^{1−p} − 1))‖f‖_p^p ≥ (1 + (λ/8)(p−1)(λ/6)^{p−1})‖f‖_p^p.
*Proof.* θ = λ/6 < λ/(2+λ), and κ₁(λ/6) = λ/3 − λ²/12 ≥ λ/4, so Theorem H7 gives (P_n)(λ/6, λ/8) at every t > 0. M_λf ≥ f a.e.
(Lebesgue differentiation) and |{M_λf > u}| < ∞ (M_λ ≤ M₁), so Proposition H4 applies. ∎
If instead every super-level set is an R-box for one fixed orthogonal R, Theorem H7′ gives (P_n)(λ/6, λ/16) (as 1 + λ ≤ 2), and
the same conclusion holds with c₁ = λ/16; e.g. f(x) = φ(‖Rᵀx‖_∞) with φ non-increasing and left-continuous, or
f = min_k g_k(ν_k·x) with unimodal, lower semicontinuous g_k (as in Remark (a)).

Remarks. (a) The class of H8 contains: every ℓ^∞-radial non-increasing f (after changing φ at its countably many jumps to be
left-continuous, which changes f on a null set and changes neither ‖f‖_p nor M_λf), so H8 re-proves Corollary H3 with
better constants and without polar coordinates; anisotropic versions φ(max_k|x_k − c_k|/r_k); every f = min_k g_k(x_k) with
g_k ≥ 0 lower semicontinuous and unimodal (super-level sets open intervals), since {f > u} = Π_k{g_k > u}; every box
indicator; and every staircase Σ_k a_k1_{B_k}, a_k > 0, with nested boxes B₁ ⊇ B₂ ⊇ … of arbitrary centres and shapes
(off-centre pedestals). The example of paper prop:tla (f = max(φ_Q, hφ_W), W = RQ with a scalar R ≥ 3, φ_Q, φ_W functions of
dist_∞(x, Q), dist_∞(x, W)) is ℓ^∞-radial and non-increasing, so it is
covered: it defeats single-lower-level arguments but not the band argument.
(b) Theorem H7 only needs the box structure in the band [θt, t]; outside it, f is arbitrary at that level t.
(c) What the proof uses: the 2n prisms over the faces of E_t are disjoint; along each prism, f restricted to the band depends
only on the normal coordinate (so the face-local cube sees a one-dimensional non-increasing profile); and Lemma 4.1, which says
that the face-local cubes of half-size s(x′) carry exactly m(t)/2 in total. Theorem H7′ shows that alignment of the faces with
the axes of the averaging cubes is not needed, only their mutual orthogonality. For a general convex E_t the first two
properties fail (prisms over faces with acute dihedral angles overlap after the faces move, and f is not a function of the
normal coordinate there).

### 4c. Homogeneous level sets: Lemma R for every gauge, and Euclidean balls [proved]

Let K ⊂ ℝⁿ be a convex body with 0 ∈ int K, ‖·‖_K its gauge and σ_K its cone measure (the probability measure on ∂K with
σ_K(A) = |{τω : ω ∈ A, 0 ≤ τ ≤ 1}|/|K|), so that ∫F dx = n|K|∫₀^∞∫_{∂K}F(ρω)dσ_K(ω)ρ^{n−1}dρ for F ≥ 0. A *cube field* is a
measurable choice ω ↦ S₀(ω) = c₀(ω) + s₀(ω)Q (ω ∈ ∂K) of cubes admissible at ω (‖ω − c₀(ω)‖_∞ ≤ λs₀(ω)) with 0 ∉ S̄₀(ω).
For y₀ uniform in S₀(ω) put U_ω = n log‖y₀‖_K (bounded), μ_ω = −EU_ω, and let A_ω ≥ max{0, −ess inf U_ω}.

**Theorem H9 (homogeneous level sets).** Let 0 < θ < 1, f(x) = φ(‖x‖_K) with φ : (0,∞) → [0,∞) non-increasing, and s > 0 with
m(θs) < ∞. For every cube field,
  ∫_{θs}^s D(u) du ≥ E_{σ_K}[(c_ω(θ))_+]·s·m(s),   c_ω(θ) = (1−θ)μ_ω/2 − θ(A_ω − μ_ω).
*Proof.* Put ψ(y) = φ(e^{y/n}) (non-increasing) and y(r) = sup{ψ > r}. Since {‖x‖_K < e^{y(r)/n}} ⊂ {f > r} ⊂ {‖x‖_K ≤ e^{y(r)/n}}
and dilates of ∂K are null, m(r) = |K|e^{y(r)}; in particular y(θs) < ∞. For x = ρω (ρ > 0, ω ∈ ∂K) the cube ρS₀(ω) is
admissible at x (admissibility is scale invariant), and for y uniform in it, y = ρy₀ and f(y) = φ(ρ‖y₀‖_K) = ψ(n log ρ + U_ω).
Hence M_λf(x) ≥ T_ωψ(n log ρ), T_ωψ(z) := Eψ(z + U_ω): in each direction an exact convolution in z = n log ρ. With
G_ω = max{ψ, T_ωψ}, {ρω : G_ω(n log ρ) > u ≥ ψ(n log ρ)} ⊂ {M_λf > u} \ E_u, and polar coordinates with ρ^{n−1}dρ = n^{−1}e^z dz give
  D(u) ≥ |K|·E_{σ_K}[g_ω(u)],   g_ω(u) = ∫(1{G_ω > u} − 1{ψ > u})e^z dz = e^{Y_ω(u)} − e^{y(u)}.
Fix ω. If μ_ω ≤ 0 then c_ω(θ) ≤ 0 (A_ω ≥ 0 ≥ μ_ω) and there is nothing to prove. Otherwise A_ω ≥ −ess inf U_ω ≥ μ_ω > 0, and
with B_ω := 1 + max{0, ess sup U_ω}, U_ω takes values in [−A_ω, B_ω] and P(U_ω = B_ω) = 0, which is all that H1 uses of the
density (§2). H1 (weighted form, level s, y₀ = y(s)) gives ∫_{θs}^s g_ω ≥ c_ω(θ)·s·e^{y(s)} (trivial if m(s) = 0). Tonelli:
∫_{θs}^sD ≥ |K|E_{σ_K}∫_{θs}^s g_ω ≥ E_{σ_K}[(c_ω(θ))_+]·s·|K|e^{y(s)}. ∎
For K = Q and the cube field of Lemma 1.2 (on the face x_j = 1 with W ≥ 1/n: S₀ = ω − λs₁e_j + s₁Q, s₁ = 1/((2+λ)n), so that
U_ω has the law of U_n; σ_Q is uniform on each face, and σ_Q(W ≥ 1/n) ≥ e^{−1}), H9 is H5(b).

**Corollary H10 (Euclidean balls; gain growing with n) [proved].** Let n ≥ 1 and f(x) = φ(|x|₂) with φ ≥ 0 non-increasing.
With θ = λ/(48√3), for every s > 0 with m(θs) < ∞,
  ∫_{θs}^s D(u) du ≥ (nλ²/1728)·s·m(s).
Hence, by H4, ‖M_λf‖_p^p ≥ (1 + (nλ²/1728)(p−1)/(θ^{1−p} − 1))‖f‖_p^p for every such f ∈ L^p and every p > 1.
*Proof.* K = B₂ⁿ, σ = normalised surface measure. Let a = 1/(2√3), κ₀ = λa/2, s₀ = κ₀/√n, ε(ω)_i = 1 if ω_i ≥ 0 and −1
otherwise, and S₀(ω) = ω − λs₀ε(ω) + s₀Q (admissible: ‖ω − c₀‖_∞ = λs₀). For y₀ = ω − λs₀ε + s₀v, v ∈ [−1,1]ⁿ:
|y₀ − ω|₂ ≤ (1+λ)s₀√n = (1+λ)κ₀ ≤ λa < ½, so 0 ∉ S̄₀ and U_ω = n log|y₀| ≥ n log(1 − (1+λ)κ₀) ≥ −2n(1+λ)κ₀ ≥ −2nλa
(−log(1 − x) ≤ 2x on [0, ½]); take A_ω = 2nλa. For v uniform in [−1,1]ⁿ, since (ω_i − λs₀ε_i)² = (|ω_i| − λs₀)²,
  E|y₀|² = Σ_i[(|ω_i| − λs₀)² + s₀²/3] = 1 − 2λs₀‖ω‖₁ + ns₀²(λ² + ⅓).
On Ω₀ = {‖ω‖₁ ≥ a√n} this is ≤ 1 − 2λκ₀a + κ₀²(λ² + ⅓) ≤ 1 − λ²a² + λ²a²/3 = 1 − δ, δ = ⅔λ²a² (κ₀²(λ² + ⅓) ≤ (λ²a²/4)(4/3)).
Jensen (log is concave): EU_ω = (n/2)E log|y₀|² ≤ (n/2)log(1 − δ) ≤ −nδ/2, so μ_ω ≥ nλ²a²/3. As c_ω = μ_ω/2 − θA_ω + θμ_ω/2,
c_ω(θ) ≥ nλ²a²/6 − 2θnλa = nλ²a²/12 for θ = λa/24 = λ/(48√3), on Ω₀.
σ(Ω₀) ≥ 1/12: let Z = ‖ω‖₁. Eω₁² = 1/n, Eω₁⁴ = 3/(n(n+2)) (write ω = g/|g| with g standard Gaussian, independent of |g|), and
Hölder ((Eω₁²)³ ≤ (E|ω₁|)²Eω₁⁴) gives E|ω₁| ≥ √(n+2)/(√3·n) ≥ 1/√(3n), so EZ ≥ √(n/3); Z² ≤ n|ω|² = n. Paley–Zygmund:
σ(Z > EZ/2) ≥ ¼(EZ)²/EZ² ≥ 1/12, and Z > EZ/2 implies Z ≥ a√n.
So E_σ[(c_ω)_+] ≥ (1/12)·nλ²a²/12 = nλ²/1728, and Theorem H9 gives the claim. ∎

**Corollary H11 (cross-polytopes) [proved].** Let n ≥ 1 and f(x) = φ(‖x‖₁) with φ ≥ 0 non-increasing. With θ = λ/(16(1+λ)),
for every s > 0 with m(θs) < ∞,
  ∫_{θs}^s D(u) du ≥ (nλ²/384)·s·m(s),
and hence, by H4, ‖M_λf‖_p^p ≥ (1 + (nλ²/384)(p−1)/(θ^{1−p} − 1))‖f‖_p^p for every such f ∈ L^p and every p > 1.
*Proof.* K = B₁ⁿ. Up to a null set ∂K is the union of the 2ⁿ facets {ε∘w : w ∈ Δ}, ε ∈ {±1}ⁿ, Δ the standard simplex; the
cone measure gives each facet mass 2^{−n} and is uniform on it (all facets are at the same distance from 0), so w is uniform
on Δ and w₁ has density (n−1)(1−x)^{n−2} on [0,1] (w₁ = 1 if n = 1). Let κ = λ/(4(2λ+1)(1+λ)) (so (1+λ)κ ≤ ¼), s₀ = κ/n,
and S₀(ω) = ω − λs₀ε + s₀Q for ω = ε∘w (admissible). For y₀ = ω − λs₀ε + s₀v: ‖y₀ − ω‖₁ ≤ (1+λ)s₀n = (1+λ)κ ≤ ¼, so
0 ∉ S̄₀ and U_ω = n log‖y₀‖₁ ≥ n log(1 − (1+λ)κ) ≥ −2n(1+λ)κ =: −A_ω. Next, ε∘y₀ = w − λs₀𝟙 + s₀v′ with v′ = ε∘v uniform
on Q, so ‖y₀‖₁ = Σ_i|a_i + s₀v′_i|, a_i = w_i − λs₀. For a ∈ ℝ and v′ uniform on [−1,1], E|a + s₀v′| equals |a| if |a| ≥ s₀
and (a² + s₀²)/(2s₀) ≤ s₀ otherwise, so E|a + s₀v′| ≤ |a| + s₀1{|a| < s₀}. Also |a_i| ≤ w_i − λs₀ + 2λs₀1{w_i < λs₀}, and
|a_i| < s₀ implies w_i < (1+λ)s₀. With N(ω) = #{i : w_i < (1+λ)s₀}, summing over i (Σw_i = 1):
  E‖y₀‖₁ ≤ 1 − nλs₀ + (2λ + 1)s₀N(ω) = 1 − λκ + (2λ+1)(κ/n)N(ω).
EN = nP(w₁ < (1+λ)s₀) = n(1 − (1 − (1+λ)κ/n)^{n−1}) ≤ (n−1)(1+λ)κ ≤ n(1+λ)κ (Bernoulli), so by Markov the set
Ω₁ = {N < 2n(1+λ)κ} has σ(Ω₁) ≥ ½. On Ω₁, E‖y₀‖₁ ≤ 1 − λκ + 2(2λ+1)(1+λ)κ² = 1 − λκ/2, and Jensen gives
EU_ω ≤ n log(1 − λκ/2) ≤ −nλκ/2, i.e. μ_ω ≥ nλκ/2. Then c_ω(θ) ≥ μ_ω/2 − θA_ω ≥ nκ(λ/4 − 2θ(1+λ)) = nλκ/8 for
θ = λ/(16(1+λ)). Hence E_σ[(c_ω)_+] ≥ ½·nλκ/8 = nλ²/(64(2λ+1)(1+λ)) ≥ nλ²/384, and Theorem H9 gives the claim. ∎

Remarks. (a) The level sets here are as far from the averaging cubes as possible: the cube shifted by λs₀ toward the centre in
every coordinate lowers |y|² by a fixed fraction, which is n units of y = n log ρ; this is why the constant grows with n.
For box level sets (H7) the drift is one unit of y and the constant does not grow; heuristically (no claim), level sets
aligned with the averaging cubes are the hardest homogeneous case.
(b) By H9, (P_n) with dimension-free constants for all f = φ(‖x‖_K) reduces to a property of K alone: a cube field with
E_{σ_K}[(c_ω(θ))_+] ≥ c(λ) > 0. We have it for cubes (Lemma 1.2), Euclidean balls (H10) and cross-polytopes (H11); for
general convex K it is [open] (not checked for ℓ^q balls with q ∉ {1, 2, ∞}). The common mechanism: shift the cube by λs₀
toward the centre in every coordinate where the outer normal is non-zero, take s₀ as large as the facet structure allows,
and use Jensen (log concave) for the drift; what needs checking for a given K is that the convexity cost of the gauge over
the cube is smaller than the drift on a set of directions of measure bounded below.

## 5. What is missing for general f, and failed routes

**Smallest missing lemma (P_n)-general.** There are θ = θ(λ) ∈ (0,1) and c₁ = c₁(λ) > 0 such that for every n, every f ∈ C_c^+
and every t > 0: ∫_{θt}^t |{M_λf > u} \ {f > u}| du ≥ c₁·t·|{f > t}|. [open] By H4 it implies inf_n ε*_cube(n,p,λ) ≥
(1 + c₁(p−1)/(θ^{1−p}−1))^{1/p} − 1 > 0 for every p > 1 (Lemma density passes from C_c^+ to L^p). It is true for all
indicators (H5(a)), for all functions whose level sets are boxes or rotated boxes (H7, H7′), and for all non-increasing
functions of |x|₂ or of ‖x‖₁ (H10, H11), and it was not violated in any example we computed by
hand (one-dimensional plateaus with ramps, concave caps (1 − x²)_+, exponential tails, pedestals). Natural intermediate steps:
a version of H7 in which each level set in the band is a finite union of boxes, or a non-homogeneous family of convex bodies;
and, for homogeneous f, a cube field as in Remark (b) of §4c for every convex K. None is proved.

**Why the proof of H1 does not extend** [no claim]. H1 uses one fixed convolution T (the same window at every point) and the
drift of that window relative to the weight e^y; the potential P_φ = k∗φ and the identity (2.3) need translation invariance.
In ℝⁿ with Lebesgue measure, a fixed convolution has no drift; the drift of the flat-face model comes from choosing, at each
point, a cube shifted towards the centre of the level set (Lemma 1.1). For a general level set the useful shift direction
depends on x and on the level, and the convolution structure is lost. For homogeneous f, scale-covariant cubes restore it
in each direction (H9); for box level sets, the prisms restore it along each face normal (H7).

**Failed or abandoned routes** [failed].
(a) Weak-type bounds alone. From f ≥ s1_{E_s} and cor:Lp(b): |U_u| ≥ γ(s/u)m(s) for all s ≥ u. These bounds cannot give (P_n):
with m(u) = m(t) on [γt, t] and m(u) = γ(t/u)m(t) on [θt, γt] they give only D ≥ 0 on [θt, t]. The constant γ < 1 is the obstruction;
a strict gain must come from the geometry (the edge or the drift).
(b) Prisms for general level sets. The argument of Theorem H7 needs disjoint prisms over flat faces and a level structure in
which f depends only on the normal coordinate along each prism; for general convex level sets both fail (Remark (c) of §4b),
and for non-convex level sets the prisms already overlap at level t. (Homogeneous convex level sets are handled differently,
by H9.)
(c) Compactness. Minimising sequences for the model problem can escape to y → +∞ (profiles that are nearly flat over long
stretches), so a compactness argument for Lemma R needs a priori control that is as hard as H1.
(d) Crude edge bounds. Bounding the band gain only near the last drop of ψ (Lemma G4′-type estimates) gives positivity only for
θ < (3λ − 1)/(2λ), i.e. only for λ > 1/3; the potential P_φ removes this restriction.
(e) Face-adapted transport. Replacing the paper's bodies S_λ(c) = c + (δ(c)/λ)Q by face-local cubes (side ≍ ρ/n) gives no
admissible transport covering U_t: the face-local cubes only reach points within relative distance O(1/n) of the face, while
thm:coverage needs bodies of size δ(c)/λ.

## 6. Numerics [numerical] (evidence only)

All runs at nice 10 on one core; outputs in `code_H/*_out.txt`.
(a) `check_P.py` (weighted form of H1, ≈ 45 s). The model of §2 with the window of Lemma H0 is discretised with step h = 0.002 on
y ∈ [0, 12); normalised profiles (ψ > 1 on (−∞,0), ψ ≤ 1 on (0,∞), non-increasing: random staircases, rounded edges,
exponentials, random monotone); θ ∈ {0.5·μ/(2A − μ), 0.9·μ/(2A − μ), λσ/(4 log(2+λ))}; λ ∈ {0.2, 1/3, 0.5, 0.8};
n ∈ {1, 2, 5, 20, 200, ∞}; 2000 profiles per case. The minimum of (band gain)/c(θ) over each case lies between 2.80 (λ = 0.8,
θ = λσ/(4log(2+λ))) and 27.8; for the H2 choice of θ, c(θ) ≥ λσ/4 in every case; the indicator ψ = 1_{(−∞,0)} is always
within 10% of the minimum, and the minimisers are staircases. The grid mean of U_n differs from the exact one by O(h) because
the window endpoints are rounded to the grid (at n = ∞ the grid gives −0.2850 against the exact −λσ = −0.2857 for λ = 0.8).
(b) `check_H0.py`. Lemma H0 in closed form (E U_n = [F(β) − F(−α)]/(α+β), F(v) = n((n+v)log(1+v/n) − v)): EU_n + λσ < 0 for
λ ∈ {0.05, 0.2, 1/3, 0.5, 0.8, 0.99} and n ∈ {1, 2, 5, 20, 200, 2000, 10⁵} (values from −0.12 to −4·10^{−7}, ≈ −c/n).
The identity (2.3) for a fixed staircase (λ = 0.5, θ = 0.1, [c₁,c₂] = [0.2, 5]): P_φ(c₁) − P_φ(c₂) = 0.18011 at every h, while the
discretised ∫(Tφ − φ) is 0.18191, 0.18101, 0.18056, 0.18034 for h = 0.004, 0.002, 0.001, 0.0005 (error halving with h).
(c) `check_box_identity.py`. Lemma 4.1 by Monte Carlo (2·10⁵ samples) for 8 random boxes, n from 2 to 28, side ratios up to
e^{10.5}: the sum equals 1 within 0.0033.
(d) `check_H7_2d.py` (≈ 2 s). Theorem H7 against a brute-force M_λ in the plane: f = Σ_k a_k1_{B_k} with 1 to 4 random nested,
off-centre boxes in [−1,1]², grid 301² on [−3,3]²; M_λf as the maximum over half-sides r = j·dx of a box filter followed by a
maximum filter of half-width ⌊λj⌋ cells (a lower bound for the true M_λf, so the check is conservative); λ ∈ {0.25, 0.5, 0.8},
θ = λ/6, levels t just below each step and at 0.7 times it. In all 12 configurations (56 levels) the computed ∫_{θt}^tD exceeds
(κ₁(θ)/2)·t·m(t) by a factor between 19.5 and 618. In dimension 2 the bound is far from sharp; this checks only that no
factor in the proof is wrong.
(e) `check_H10.py` (≈ 2 s). The set Ω₀ = {‖ω‖₁ ≥ a√n} has σ-measure ≈ 1.00 for n ∈ {1, …, 1000} (the proof uses ≥ 1/12); for
λ ∈ {0.2, 0.5, 0.9}, n ∈ {1, 3, 10, 100, 1000} and random ω ∈ Ω₀, the exact E|y₀|² is ≤ 1 − δ, the Monte Carlo μ_ω is between
2.4 and 5.3 times nδ/2, and c_ω(θ) is between 5.9 and 10.8 times nλ²a²/12.
(f) `check_H7p_H10_2d.py` (≈ 3 s). The brute-force planar M_λ of (d) on nested rotated rectangles (one random rotation per
configuration, 10 configurations) and on Euclidean-radial staircases and caps (1 − |x|²)_+^q (8 configurations): the band
integral exceeds the bound of H7′ by a factor ≥ 31.8 and the bound of H10 (n = 2) by a factor ≥ 3500.
(g) `check_H11.py` (≈ 1 s). For λ ∈ {0.2, 0.5, 0.9} and n ∈ {1, 2, 5, 20, 100, 1000}: σ(Ω₁) ≥ 0.71 (the proof uses ≥ ½); on Ω₁
the Monte Carlo E‖y₀‖₁ stays below 1 − λκ/2, and c_ω(θ) is at least 2.37 times nλκ/8.

## 7. Ledger

| item | statement | status | depends on |
|---|---|---|---|
| 1.1 (= G2) | face-local cubes: M_λf(x) ≥ A_sφ(ρ) | [proved] (re-proved) | elementary |
| 1.2 (= G3) | radial gain ≥ e^{−1}2ⁿΓ_n(ψ) | [proved] (re-proved) | 1.1; Lebesgue differentiation |
| H0 | EU_n ≤ −λσ for all n ≥ 1; α_n ≤ log(2+λ) | [proved] | Jensen |
| H1 | single band: ∫_{θs}^s g ≥ (μ/2 − θA)se^{y(s)} | [proved] | elementary (potential k∗φ) |
| H2 (= Lemma R) | Γ_n(ψ) ≥ c(λ,p)∫ψ^pe^y, every n ≥ 1 and n = ∞ | [proved] | H0, H1 |
| H3 | ℓ^∞-radial non-increasing f: gain 1 + e^{−1}c(λ,p), every n | [proved] | 1.2, H2 |
| H4 | (P_n) ⟹ gain for every p | [proved] | layer cake |
| H5(a) | (P_n) for all indicators, θ = λ/(2(1+λ)) | [proved] | paper cor:Lp(b) (verified) |
| H5(b) | (P_n) for ℓ^∞-radial non-increasing f | [proved] | 1.2, H1, H2 |
| H6(a) | Lemma L for all indicators (no Φ term) | [proved] | H5(a); paper eq:onelevel, cor:out (verified) |
| H6(b) | Lemma L⁺ ⟹ target; (P_n) ⟹ Lemma L⁺ | [proved] | paper computation after prob:MLp, Bourgain, Lemma density (verified) |
| 4.1 | box identity Σ_j E min{1, min_{k≠j}(r_k/r_j)V_k} = 1 | [proved] | calculus |
| H7 | (P_n) for box level sets in the band, θ < λ/(2+λ) | [proved] | H1 (unweighted), 4.1 |
| H7′ | same for R-boxes (fixed rotation R), constant divided by 1 + λ | [proved] | H1 (unweighted), 4.1 |
| H8 | box level sets: gain 1 + (λ/8)(p−1)/((λ/6)^{1−p} − 1), every n; R-boxes with λ/16 | [proved] | H7, H7′, H4 |
| H9 | homogeneous f = φ(‖x‖_K): ∫_{θs}^sD ≥ E_ω[(c_ω(θ))_+]·s·m(s) for every cube field | [proved] | H1 (weighted), polar coordinates |
| H10 | Euclidean-radial f: (P_n)(λ/(48√3), nλ²/1728), every n; gain via H4 | [proved] | H9, Jensen, Paley–Zygmund, H4 |
| H11 | f = φ(‖x‖₁): (P_n)(λ/(16(1+λ)), nλ²/384), every n; gain via H4 | [proved] | H9, Jensen, Markov, H4 |
| (P_n)-general | single band for all f ∈ C_c^+ | open | — |
| Lemma L (general f) | G's conjecture | open; no counterexample | — |
| §6 | H1 on random profiles; H0; identity (2.3); Lemma 4.1; H7, H7′, H10 in the plane; inputs of H10, H11 | [numerical] | code_H |

Cited results and their status: paper v5 thm:coverage, thm:lsK, cor:Lp(b), eq:layer (third pass, verified by hostile audit and
blind reconstruction); eq:onelevel, cor:out (ω(λ)), thm:gainout with Bourgain's theorem thm:bourgain, Lemma density and the
computation after prob:MLp (sixth pass, verified). From the unaudited seventh pass: G1 and G10 are used only in H6(b), and
their content is re-derived there; G2/G3 are re-proved as Lemmas 1.1–1.2; G4 is replaced by Lemma H0. Theorems H7, H7′, H9
and Corollaries H8, H10, H11 use no result of the seventh pass and, from the paper, only Lebesgue differentiation
(M_λf ≥ f a.e.) and M_λ ≤ M₁. Standard facts used without proof: polar coordinates for a gauge (cone measure), the moments
Eω₁² = 1/n and Eω₁⁴ = 3/(n(n+2)) on S^{n−1}, the Beta(1, n−1) law of a coordinate of a uniform point of the simplex, Hölder,
Jensen, Markov, Bernoulli's inequality, and the Paley–Zygmund inequality.
