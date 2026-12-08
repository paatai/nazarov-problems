# Constructor B — reflectionless-growth (P104-Q3 / N055)

Target (NOTE §2): µ ≠ 0 Λ-nice reflectionless for R^s, d ≥ 3, s ∈ (1,d−1). Partial targets
(P_a) (some power, all large R), (P'_a) (some power, along a sequence), (U) (uniform version).
Mechanism of this file: Constructor A's cut-off virial identity (constructor_A.md, (7.1)) with a
*selected* transition set (random/pigeonholed cut), plus an elementary "cut lemma" on radial
cut energies of finite measures, valid for s < 2.

Status: WORK IN PROGRESS (saved incrementally). All claims audit pending.

## 0. Summary

| # | statement | tag |
|---|-----------|-----|
| 1.1 | General radial virial identity (A's (7.1) for an arbitrary Lipschitz profile) | [proved] (A's proof) |
| 2.1 | Cut lemma: for s ∈ (0,2), every finite ν has radial cut energy Y(t) ≤ A_s ν(R^d)² L^{−s} for at least half of t ∈ [T₁,T₂] | [proved] |
| 2.3 | Cut lemma fails for s ≥ 2 without a density bound; with Λ-niceness it holds only with a Λ-dependent constant (sharp examples) | [proved] (examples) |
| 3.1 | Virial inequality with a selected transition set G | [proved] |
| 4.1 | **Light Annulus Lemma (LAL) for s ∈ (1,2)**, quantitative form, η₀, C_* depending only on s | [proved] |
| 5.1 | **(P'_{a₀}) for s ∈ (1,2)**: limsup µ(B(0,R))/R^{a₀} > 0, a₀ = a₀(s) > 0 | [proved] (4.1 + A's Thm 8.1) |
| 6.1 | Stall bound: in the light case the density jump occurs before radius λρΛ/D(p,ρ) | [proved] |
| 6.2 | **(P_{a₁}) and (U) for s ∈ (1,2)**: µ(B̄(p,R)) ≥ (D(p,ρ₀)/(λΛ))^{a₁}(R/ρ₀)^{a₁}µ(B̄(p,ρ₀)) for all R ≥ ρ₀, a₁ = a₀/(1+s−a₀) | [proved] |

For d = 3 the range s ∈ (1,2) is the whole range (1,d−1) of the question. The exponents are tiny
(a₀ ≈ 10^{−4}·…, see §5) and far from JN's s/2 + ε. The case s ∈ [2,d−1) is not closed (§7).

## 1. Setting, conventions, the identity used

Definitions as in NOTE §2 ([JN2, §2.1, §2.3]). K(x) = x|x|^{−s−1}, µ Λ-nice and reflectionless for
R^s, s ≥ 1 unless said otherwise. r_z := |z−p| for a fixed centre p. D(p,t) := µ(B̄(p,t))/t^s,
S(p,t) := sup_{τ≥t} D(p,τ) ≤ Λ, I_>(p,R) := ∫_{|x−p|>R} |x−p|^{−s−1} dµ(x).

Facts used (all elementary, proved in constructor_A.md §1, re-checked here):
* (K1) DK(w) = |w|^{−s−1}(I − (s+1)ŵŵ^T), eigenvalues |w|^{−s−1} (mult. d−1) and −s|w|^{−s−1};
  so ‖DK(w)‖ = s|w|^{−s−1} for s ≥ 1.
* (M1) ∫_{B(x,r)}|x−y|^{1−s}dµ(y) ≤ sΛr (s > 1). In particular |x−y|^{1−s} ∈ L¹_loc(µ×µ).
* (M2) I_>(p,R) ≤ ∫_{|x−p|≥R}|x−p|^{−s−1}dµ ≤ (s+1)S(p,R)/R ≤ (s+1)Λ/R.
  (Layer cake: ∫_0^{R^{−s−1}} µ({R ≤ r_x < τ^{−1/(s+1)}})dτ ≤ ∫_0^{R^{−s−1}} S(p,R)τ^{−s/(s+1)}dτ.)
* (M3) If y, m ∈ B̄(p,T) and |x−p| ≥ 2T, then |K(x−y) − K(x−m)| ≤ s2^{s+1}|x−p|^{−s−1}|y−m|
  (every w ∈ [y,m] has |x−w| ≥ |x−p| − T ≥ |x−p|/2; mean value theorem with (K1)).

**Lemma 1.1 (radial virial identity) [proved; this is the proof of constructor_A.md (7.1)].**
Let µ be Λ-nice and reflectionless for R^s, s ≥ 1. Let p ∈ R^d, 0 < R₀ < R_Ω, and let
ψ ∈ Lip_0(R^d) with 0 ≤ ψ ≤ 1, supp ψ ⊂ B(p,R₀), ∫ψ dµ > 0. Put m := ∫yψ dµ / ∫ψ dµ,
F(y) := (y−m)ψ(y), Ω := B̄(p,R_Ω). Then all integrals below converge absolutely and

  ¼∬_{Ω²}|x−y|^{1−s}(ψ(x)+ψ(y)) dµdµ + ¼∬_{Ω²}|x−y|^{−s−1}(|x−m|²−|y−m|²)(ψ(x)−ψ(y)) dµdµ
     = ∫_{R^d∖Ω} R(Fµ)(x) dµ(x),       R(Fµ)(x) := ∫ K(x−y)·F(y) dµ(y).                  (1.1)

*Proof.* Each component F_k ∈ Lip_0 has ∫F_k dµ = 0, so ⟨R(F_kµ),1⟩_µ = 0 by the definition of
reflectionless measures. Let θ(x) := min(1, max(0, R_Ω + 1 − |x−p|)) ∈ Lip_0; {θ = 1} = Ω, and
Ω contains the neighbourhood B(p,R_Ω) of supp F. The splitting formula (constructor_A.md, Lemma 3.1;
it only uses the definition of the pairing in NOTE §2 and Fubini) gives, for the k-th component,
0 = ½∬_{Ω²}K_k(x−y)(F_k(y)−F_k(x))dµdµ + ∫_{Ω^c}R_k(F_kµ)dµ. Summing over k:
½∬_{Ω²}|x−y|^{−s−1}(x−y)·(F(x)−F(y)) = ∫_{Ω^c}R(Fµ)dµ. With a := x−m, b := y−m (so x−y = a−b),
the algebraic identity (a−b)·(aψ_x−bψ_y) = ½|a−b|²(ψ_x+ψ_y) + ½(|a|²−|b|²)(ψ_x−ψ_y) (expand both
sides: each equals |a|²ψ_x + |b|²ψ_y − a·b(ψ_x+ψ_y)) gives (1.1). Absolute convergence: on Ω² both
integrands are bounded by C_ψ|x−y|^{1−s} (|ψ_x−ψ_y| ≤ ‖ψ‖_Lip|x−y|, ||a|²−|b|²| ≤ |x−y|(|a|+|b|)),
which is integrable on the bounded set Ω² by (M1). On Ω^c, by ∫F dµ = 0 and (M3) (T = R₀,
|x−p| > R_Ω; for |x−p| < 2R₀ use instead dist(x, supp F) ≥ R_Ω − R₀ > 0),
|R(Fµ)(x)| ≤ C(1+|x|)^{−s−1}, integrable by (M2). ∎

In (1.1) the first term ("main term") is ≥ 0; the second ("cross term") is where all difficulty lies:
there is no nonzero compactly supported monotone field (if (x−y)·(F(x)−F(y)) ≥ 0 for all x,y and
F(y) = 0 for |y| large, then F(x)·(x−y) ≥ 0 for all far y in all directions, so F(x) = 0).

**Pointwise bound for the cross term [proved].** For all x, y, with c(x,y) the integrand of the
cross term in (1.1) (including the factor ¼),

  |c(x,y)| ≤ ¼|x−y|^{1−s}|ψ_x−ψ_y| + ½ min(|x−m|,|y−m|) |x−y|^{−s} |ψ_x−ψ_y|.                (1.2)

*Proof.* ||x−m|²−|y−m|²| = ||x−m|−|y−m||·(|x−m|+|y−m|) ≤ |x−y|(|x−y| + 2min(|x−m|,|y−m|)). ∎

The first part of (1.2) is harmless when s ≤ 2 and ψ varies slowly (§3). The second part is the
"sharp-cut" part: for a radial profile it is controlled by the energy of pairs separated by spheres
S(p,t), t in the transition region. Constructor A bounded it by the full local energy of the
transition region, which can be huge when the annulus contains light but locally dense pieces.
The cut lemma (§2) shows that for s < 2 such pieces cannot make the separated-pair energy large for
most radii t unless they carry a lot of mass.

## 2. The cut lemma

For a finite positive Borel measure ν on R^d, p ∈ R^d and t ∈ R define the radial cut energy

  Y_ν(t) := ∬ 1{r_x ≤ t < r_y} |x−y|^{−s} dν(x)dν(y) ∈ [0, ∞]       (r_z = |z−p|).

(Pairs with x = y never satisfy r_x ≤ t < r_y, so atoms are allowed.) Y_ν is a Borel function of t
(Tonelli).

**Lemma 2.1 (cut lemma) [proved].** Let s ∈ (0,2), β := 1 − s/2 ∈ (0,1), and

  A_s := 1 + 2^{4+s} / ((1−2^{−β})(1−2^{−β/2})²).

Let ν be a finite positive Borel measure on R^d with m := ν(R^d), p ∈ R^d, T₁ < T₂, L := T₂ − T₁.
Then
  |{t ∈ [T₁,T₂] : Y_ν(t) > A_s m² L^{−s}}| ≤ L/2.

No density (niceness) assumption on ν is needed.

*Proof.* If m = 0 there is nothing to prove. Put δ_k := 2^{−k}L (k ≥ 0) and
S_k(t) := {z : |r_z − t| < δ_k}.

Step 1 (pointwise bound). For every t,
  Y_ν(t) ≤ m²L^{−s} + 2^s Σ_{k≥0} δ_k^{−s} ν(S_k(t))².                                          (2.1)
Indeed, pairs with |x−y| ≥ L contribute at most L^{−s}ν×ν(R^d×R^d) = m²L^{−s}. If r_x ≤ t < r_y and
δ_{k+1} ≤ |x−y| < δ_k, then 0 ≤ t − r_x ≤ r_y − r_x ≤ |x−y| < δ_k and 0 < r_y − t ≤ r_y − r_x < δ_k, so
x, y ∈ S_k(t), and |x−y|^{−s} ≤ δ_{k+1}^{−s} = 2^sδ_k^{−s}; these pairs contribute at most
2^sδ_k^{−s}ν(S_k(t))². Every pair with x ≠ y and |x−y| < L lies in exactly one dyadic range.

Step 2. By Tonelli, ∫_R ν(S_k(t)) dt = ∫ |{t : |r_z−t| < δ_k}| dν(z) = 2δ_k m.

Step 3. Let c_k := (1−2^{−β})2^{−βk}, so Σ_{k≥0} c_k = 1, and
θ_k := (2^{−s}c_k(A_s−1))^{1/2} m L^{−s/2} δ_k^{s/2}, E_k := {t ∈ [T₁,T₂] : ν(S_k(t)) > θ_k}.
If Y_ν(t) > A_s m²L^{−s}, then by (2.1) Σ_k 2^sδ_k^{−s}ν(S_k(t))² > (A_s−1)m²L^{−s} = Σ_k c_k(A_s−1)m²L^{−s},
so for some k, 2^sδ_k^{−s}ν(S_k(t))² > c_k(A_s−1)m²L^{−s}, i.e. t ∈ E_k. By Chebyshev and Step 2,

  |E_k| ≤ 2δ_k m/θ_k = 2^{1+s/2}(c_k(A_s−1))^{−1/2} L^{s/2} δ_k^{1−s/2}
        = 2^{1+s/2}(A_s−1)^{−1/2}(1−2^{−β})^{−1/2} L 2^{−kβ/2}

(using δ_k^{1−s/2} = L^β 2^{−kβ} and c_k^{−1/2} = (1−2^{−β})^{−1/2}2^{kβ/2}). Summing over k ≥ 0,

  |{Y_ν > A_s m²L^{−s}} ∩ [T₁,T₂]| ≤ Σ_k |E_k| ≤ 2^{1+s/2}(A_s−1)^{−1/2}(1−2^{−β})^{−1/2}(1−2^{−β/2})^{−1} L = L/2

by the choice of A_s ((A_s−1)^{1/2} = 2^{2+s/2}(1−2^{−β})^{−1/2}(1−2^{−β/2})^{−1}). ∎

Remarks. (a) Order of magnitude: A_{1.5} ≈ 4.1·10⁴; A_s ≍ (2−s)^{−3} as s → 2.
(b) The form m²L^{−s} is sharp up to the constant. Radial chain: N atoms of mass m/N at the points
p + (T₁ + (j+½)L/N)e, j = 0,…,N−1 (e a unit vector). For t between two consecutive atoms the
pair of neighbours is separated, so Y_ν(t) ≥ (m/N)²(L/N)^{−s} = m²L^{−s}N^{s−2} for all
t ∈ [T₁+L/(2N), T₂−L/(2N)). For N = 2 this is 2^{s−2}m²L^{−s} on the middle half of [T₁,T₂].
(c) The same example shows that for s > 2 the lemma fails: at fixed mass, Y_ν ≥ m²L^{−s}N^{s−2} → ∞
on most of [T₁,T₂] as N → ∞. At s = 2 it gives no blow-up, but a self-similar version (a thin radial
tube) gives a logarithm. Replacing the atoms by small Λ-dense balls gives the Λ-nice versions (§7).

## 3. The virial inequality with a selected transition set

**Proposition 3.1 [proved].** Let µ be Λ-nice and reflectionless for R^s, s ∈ (1,2]. Let p ∈ R^d,
ρ > 0, λ ≥ 16, M := µ(B̄(p,ρ)) > 0, A := B̄(p,λρ/2)∖B̄(p,ρ), m_A := µ(A) =: ηM, and assume η ≤ 1/16.
Put T₁ := 2ρ, T₂ := 4ρ, L := 2ρ, ν := µ|_A (finite), let G ⊂ [T₁,T₂] be any Borel set with |G| ≥ ρ,
and put Y* := sup_{t∈G} Y_ν(t) (centre p). Define

  Ψ(r) := |G ∩ [r,∞)| / |G|,   ψ(x) := Ψ(|x−p|),   m := ∫yψdµ/∫ψdµ,   F(y) := (y−m)ψ(y),

and apply Lemma 1.1 with R₀ := 5ρ, R_Ω := λρ/2 (≥ 8ρ), Ω = B̄(p,λρ/2) = B̄(p,ρ) ∪ A. Then

 (i)   main term of (1.1) ≥ ½E(µ|_{B̄(p,ρ)}) ≥ ½(2ρ)^{1−s}M²;
 (ii)  |cross term of (1.1)| ≤ ρ^{1−s}M²[(7/2)η + ¼η²] + 6ρ·Y*;
 (iii) |right side of (1.1)| ≤ s2^{s+1}(1+16η)ρ²M·I_>(p,λρ/2).

*Proof.* Properties of Ψ: non-increasing; Ψ = 1 on [0,T₁] (G ⊂ [T₁,∞)); Ψ = 0 on [T₂,∞); for
r < r', Ψ(r) − Ψ(r') = |G∩[r,r')|/|G| = |G|^{−1}∫_G 1{r ≤ t < r'}dt ≤ min(1, (r'−r)/|G|). Hence
ψ ∈ Lip_0, 0 ≤ ψ ≤ 1, ψ = 1 on B̄(p,2ρ), supp ψ ⊂ B̄(p,4ρ) ⊂ B(p,R₀), ∫ψdµ ≥ M > 0, and Lemma 1.1
applies. Since ∫ψdµ ≥ M and ∫|y−p|ψdµ ≤ ρM + T₂m_A,

  |m−p| ≤ ρ(1+4η) ≤ 2ρ,   and m ∈ B̄(p,T₂) (an average of points of the convex set B̄(p,T₂)).

(i) ψ = 1 on B̄(p,ρ) and the integrand is ≥ 0, so the main term is ≥ ¼∬_{B̄(p,ρ)²}2|x−y|^{1−s}
≥ ½(2ρ)^{1−s}M² (|x−y| ≤ 2ρ, 1−s < 0).

(ii) Split Ω² = B̄(p,ρ)² ∪ [B̄(p,ρ)×A ∪ A×B̄(p,ρ)] ∪ A² and use (1.2).
 * On B̄(p,ρ)²: ψ_x = ψ_y = 1, the integrand vanishes.
 * Mixed pairs, say x ∈ B̄(p,ρ), y ∈ A: a nonzero integrand needs ψ_y < 1, i.e. r_y > T₁ = 2ρ, so
   |x−y| ≥ r_y − r_x > ρ; also min(|x−m|,|y−m|) ≤ |x−m| ≤ ρ + 2ρ. By (1.2) and |ψ_x−ψ_y| ≤ 1,
   |c(x,y)| ≤ ¼ρ^{1−s} + ½·3ρ·ρ^{−s} = (7/4)ρ^{1−s}. Both orders together: ≤ 2Mm_A(7/4)ρ^{1−s}
   = (7/2)ηρ^{1−s}M².
 * A², first part of (1.2): |ψ_x−ψ_y| ≤ min(1, |r_x−r_y|/|G|) ≤ min(1, |x−y|/|G|), and for 1 ≤ s ≤ 2
   one has u^{1−s}min(1,u/g) ≤ g^{1−s} for all u, g > 0 (if u ≥ g: u^{1−s} ≤ g^{1−s} as s ≥ 1; if u < g:
   u^{2−s}/g ≤ g^{1−s} as s ≤ 2). Hence this part is ≤ ¼|G|^{1−s}m_A² ≤ ¼ρ^{1−s}η²M² (|G| ≥ ρ).
   **This is the only place where s ≤ 2 enters Proposition 3.1.**
 * A², second part of (1.2): write |ψ_x−ψ_y| = |G|^{−1}∫_G 1{min(r_x,r_y) ≤ t < max(r_x,r_y)}dt. On
   that event min(|x−m|,|y−m|) ≤ min(r_x,r_y) + |p−m| ≤ t + 2ρ ≤ 6ρ. By Tonelli, and since the event
   is the disjoint union of {r_x ≤ t < r_y} and {r_y ≤ t < r_x},
   ∬_{A²} ½min(|x−m|,|y−m|)|x−y|^{−s}|ψ_x−ψ_y| ≤ 3ρ|G|^{−1}∫_G 2Y_ν(t)dt ≤ 6ρY*.

(iii) Let |x−p| > λρ/2 ≥ 8ρ = 2T₂. Since ∫(y−m)ψ dµ = 0, R(Fµ)(x) = ∫[K(x−y)−K(x−m)]·(y−m)ψ(y)dµ(y),
and y, m ∈ B̄(p,T₂), so (M3) gives |R(Fµ)(x)| ≤ s2^{s+1}|x−p|^{−s−1}∫|y−m|²ψdµ. As m minimises
z ↦ ∫|y−z|²ψdµ, ∫|y−m|²ψdµ ≤ ∫|y−p|²ψdµ ≤ ρ²M + T₂²m_A = (1+16η)ρ²M. Integrate over Ω^c. ∎

The choice of G is free. A fixed G = [T₁,T₂] reproduces Constructor A's inequality (7.2) (up to
constants), whose term Y* can be of the order of the full local energy of A. The point is to choose
G by the cut lemma.

## 4. The Light Annulus Lemma for s ∈ (1,2)

Constants (depending only on s ∈ (1,2)):

  η₀(s) := min{ 2^{−s}/14 , ( 2^{−2−s} / (¼ + 6·2^{−s}A_s) )^{1/2} },
  c₁(s) := 1/(s 2^{2s+3}),     C_*(s) := s(s+1)2^{2s+4}.

**Theorem 4.1 (LAL for 1 < s < 2) [proved].** Let µ be Λ-nice and reflectionless for R^s, 1 < s < 2,
p ∈ R^d, ρ > 0, λ ≥ 16, µ(B̄(p,ρ)) > 0 and

  µ(B̄(p,λρ/2)∖B̄(p,ρ)) ≤ η₀(s) µ(B̄(p,ρ)).

Then
 (a) I_>(p,λρ/2) ≥ c₁ D(p,ρ)/ρ    (quantitative form), and
 (b) D(p,ρ) ≤ (C_*/λ) S(p,λρ/2)  (LAL of constructor_A.md §8, with η = η₀, for every λ ≥ 16).

*Proof.* Notation of Proposition 3.1 (η ≤ η₀ < 1/16). By Lemma 2.1 applied to ν = µ|_A, centre p and
[T₁,T₂] = [2ρ,4ρ], the Borel set G := {t ∈ [2ρ,4ρ] : Y_ν(t) ≤ A_s m_A²L^{−s}} has |G| ≥ L/2 = ρ, and
Y* ≤ A_s m_A²(2ρ)^{−s} = 2^{−s}A_sη²ρ^{−s}M². Proposition 3.1(ii) gives

  |cross term| ≤ ρ^{1−s}M²[(7/2)η + (¼ + 6·2^{−s}A_s)η²] ≤ ρ^{1−s}M²[2^{−2−s} + 2^{−2−s}] = ¼(2ρ)^{1−s}M²,

because (7/2)η ≤ (7/2)2^{−s}/14 = 2^{−2−s} and (¼ + 6·2^{−s}A_s)η² ≤ 2^{−2−s} by the definition of η₀.
With (i), the left side of (1.1) is ≥ ¼(2ρ)^{1−s}M² = 2^{−1−s}ρ^{1−s}M², and by (iii) (1+16η ≤ 2)

  2^{−1−s}ρ^{1−s}M² ≤ s2^{s+2}ρ²M·I_>(p,λρ/2),

which is (a). By (M2), I_>(p,λρ/2) ≤ (s+1)S(p,λρ/2)/(λρ/2); inserting this in (a) gives (b). ∎

Remarks. (1) Nothing depends on d, on Λ (Λ-niceness is used only to make the pairing and (1.1)
meaningful), or on s < d−1. (2) The proof works verbatim for λ ∈ [8,16) with T₁ = 5ρ/4, T₂ = 2ρ
(worse constants); not needed below. (3) Compared with constructor_A.md: Cor. 7.2 needed the
threshold c(ρ/ρ₂)(D/Λ) and Cor. 7.3 a diffuse-annulus hypothesis; Theorem 4.1 needs neither. The
locally dense light pieces identified by A as the obstruction are harmless for s < 2 because the
cut can be placed (on a set G of radii of measure ≥ ρ) where they are not cut "in bulk": by the
cut lemma, a light annulus can force large cut energy on at most half of the radii in [2ρ,4ρ].
(4) Numerical size (code_B/constants.py): η₀(1.5) ≈ 1.0·10^{−3}; η₀(s) ≍ (2−s)^{3/2} as s → 2.

## 5. Power growth along a sequence for 1 < s < 2

Fix 1 < s < 2 and put

  λ = λ(s) := s(s+2)2^{2s+5}  (> C_*(s), ≥ 384),     a₀ = a₀(s) := log(1+η₀(s)) / log(λ/2).

Since 1+η₀ ≤ 2 ≤ λ/2 ≤ (λ/2)^s, 0 < a₀ ≤ 1 < s.

**Theorem 5.1 [proved].** Let µ ≠ 0 be Λ-nice and reflectionless for R^s, 1 < s < 2, p ∈ R^d,
ρ₀ > 0 with µ(B̄(p,ρ₀)) > 0. There are t_i → ∞ with t_{i+1} ≥ (λ/2)t_i and
µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^{a₀}µ(B̄(p,ρ₀)). In particular limsup_{R→∞} µ(B(0,R))/R^{a₀} > 0, i.e. (P'_{a₀}).

*Proof.* This is the proof of constructor_A.md Theorem 8.1 with LAL supplied by Theorem 4.1(b).
Claim: for every ρ with M := µ(B̄(p,ρ)) > 0 there is t ≥ λρ/2 with µ(B̄(p,t)) ≥ (t/ρ)^{a₀}M.
Heavy case, µ(B̄(p,λρ/2)∖B̄(p,ρ)) > η₀M: take t = λρ/2; µ(B̄(p,t)) > (1+η₀)M = (t/ρ)^{a₀}M.
Light case: Theorem 4.1(b) gives S(p,λρ/2) ≥ (λ/C_*)D(p,ρ) > D(p,ρ), so some τ ≥ λρ/2 has
D(p,τ) > D(p,ρ), i.e. µ(B̄(p,τ)) > (τ/ρ)^sM ≥ (τ/ρ)^{a₀}M. Iterate from t₀ = ρ₀ and multiply.
For centre 0: B̄(p,R) ⊂ B(0,R+|p|+1). ∎

## 6. Controlling the stalls: power growth for all large R, 1 < s < 2

Constructor A (§9.5) observed that the light alternative produces a jump at an uncontrolled radius.
The quantitative form 4.1(a) controls it, and a polynomial control suffices.

**Lemma 6.1 (one step with controlled location) [proved].** Let µ, s, λ = λ(s), a₀ be as in §5,
p ∈ R^d, ρ > 0, M := µ(B̄(p,ρ)) > 0, D₀ := D(p,ρ). Then there is t with

  λρ/2 ≤ t ≤ λρΛ/D₀   and   µ(B̄(p,t)) ≥ (t/ρ)^{a₀} M.

*Proof.* Note D₀ ≤ Λ. Heavy case: t = λρ/2 as in §5. Light case: put R := λρ/2 and N := 2Λ/D₀ ≥ 2.
Suppose D(p,r) ≤ D₀ for all r ∈ [R,NR]. By (M2), ∫_{r_x>NR}r_x^{−s−1}dµ ≤ (s+1)Λ/(NR) = (s+1)D₀/(2R).
By the layer-cake formula,
  ∫_{R<r_x≤NR} r_x^{−s−1}dµ = ∫_0^{R^{−s−1}} µ({R < r_x ≤ min(NR, τ^{−1/(s+1)})}) dτ
   ≤ (NR)^{−s−1}µ(B̄(p,NR)) + ∫_{(NR)^{−s−1}}^{R^{−s−1}} D₀ τ^{−s/(s+1)} dτ ≤ D₀/(NR) + (s+1)D₀/R,
using µ(B̄(p,r)) ≤ D₀r^s for r ∈ [R,NR]. Since D₀/(NR) = D₀²/(2ΛR) ≤ D₀/(2R),
I_>(p,R) ≤ [½ + (s+1) + (s+1)/2]D₀/R = (3s+4)D₀/(2R) = (3s+4)D₀/(λρ). Theorem 4.1(a) gives
c₁D₀/ρ ≤ (3s+4)D₀/(λρ), i.e. λ ≤ (3s+4)/c₁ = (3s+4)s2^{2s+3}. But λ = (4s+8)s2^{2s+3}, a
contradiction. So some τ ∈ [R,NR] has D(p,τ) > D₀, whence µ(B̄(p,τ)) > (τ/ρ)^sM ≥ (τ/ρ)^{a₀}M, and
τ ≤ NR = λρΛ/D₀. ∎

**Theorem 6.2 [proved].** Let µ ≠ 0 be Λ-nice and reflectionless for R^s, 1 < s < 2, and put
a₁ = a₁(s) := a₀/(1+s−a₀) > 0. For every p ∈ R^d and ρ₀ > 0 with µ(B̄(p,ρ₀)) > 0, and every R ≥ ρ₀,

  µ(B̄(p,R)) ≥ ( D(p,ρ₀)/(λΛ) )^{a₁} (R/ρ₀)^{a₁} µ(B̄(p,ρ₀)).

*Proof.* Put M₀ := µ(B̄(p,ρ₀)), D₀ := D(p,ρ₀), t₀ := ρ₀. Iterating Lemma 6.1 gives
t_{i+1} ∈ [λt_i/2, λΛt_i/D(p,t_i)] with M_{i+1} ≥ (t_{i+1}/t_i)^{a₀}M_i, where M_i := µ(B̄(p,t_i)).
Hence M_i ≥ M₀(t_i/ρ₀)^{a₀} and D(p,t_i) = M_i t_i^{−s} ≥ M₀ρ₀^{−a₀}t_i^{a₀−s}.
Therefore t_{i+1} ≤ λΛρ₀^{a₀}M₀^{−1} t_i^{1+s−a₀}. Since t_{i+1} ≥ 8t_i, t_i → ∞; given R ≥ ρ₀ pick i
with t_i ≤ R < t_{i+1}. Then t_i^{1+s−a₀} > RM₀/(λΛρ₀^{a₀}) and

  µ(B̄(p,R)) ≥ M_i ≥ M₀ρ₀^{−a₀} t_i^{a₀} ≥ M₀ρ₀^{−a₀}(RM₀/(λΛρ₀^{a₀}))^{a₁}.

With M₀ = D₀ρ₀^s and a₁(1+s−a₀) = a₀ the right side equals M₀(D₀/(λΛ))^{a₁}(R/ρ₀)^{a₁}. ∎

**Corollary 6.3 [proved].** For 1 < s < 2 (any d ≥ 3; for d = 3 this is the full range of the
question):
 (P_{a₁}) every nonzero Λ-nice reflectionless µ satisfies µ(B(0,R)) ≥ cR^{a₁} for all large R
   (c > 0 depending on µ), with a₁ = a₁(s) depending only on s;
 (U) if µ(B(0,1)) ≥ 1, then µ(B(0,R)) ≥ (λ(s)Λ)^{−a₁}R^{a₁} for all R ≥ 1.

*Proof.* (P): Theorem 6.2 with any p, ρ₀ such that µ(B̄(p,ρ₀)) > 0, and B̄(p,R/2) ⊂ B(0,R) for
R > 2|p|. (U): apply Theorem 6.2 with p = 0, ρ₀ = 1: M₀ = D₀ = µ(B̄(0,1)) ≥ 1, so
µ(B̄(0,R')) ≥ (λΛ)^{−a₁}R'^{a₁} for R' ≥ 1; µ(B(0,R)) ≥ µ(B̄(0,R')) for 1 ≤ R' < R; let R' ↑ R. ∎

Numerical size (code_B/constants.py): for s = 1.5, λ = 1344, η₀ ≈ 1.0·10^{−3}, a₀ ≈ 1.5·10^{−4},
a₁ ≈ 6·10^{−5}. The method gives no exponent close to s/2 (§8).
