# Constructor B — reflectionless-growth (P104-Q3 / N055)

Target (NOTE §2): µ ≠ 0 Λ-nice reflectionless for R^s, d ≥ 3, s ∈ (1,d−1). Partial targets
(P_a) (some power, all large R), (P'_a) (some power, along a sequence), (U) (uniform version).
Mechanism of this file: Constructor A's cut-off virial identity (constructor_A.md, (7.1)) with a
*selected* transition set (random/pigeonholed cut), plus an elementary "cut lemma" on radial
cut energies of finite measures (valid for s < 2; Λ-nice versions for s ≥ 2), and (§8) a cut
placed far out, at T = τρ, under a slow-mass-profile hypothesis.

Status: complete draft, all claims audit pending. Section numbers below refer to this file unless
"A" (= constructor_A.md) is said.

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
| 7.1 | s = 2 cut lemma for Λ-nice ν, constant ≍ log(ΛL²/m) (log necessary) | [proved] |
| 7.2 | LAL at s = 2 with threshold η₂(D) ≍ (1+log₂(Λ/D))^{−1/2} | [proved] |
| 7.3 | s = 2: µ(B̄(p,R)) ≥ M₀ exp(κ[√(B+ln(R/ρ₀)−ln(λΛ/D₀)) − √B]) for R ≥ ρ₀λΛ/D₀, i.e. growth ≥ exp(c√log R); no power | [proved] |
| 7.4 | s > 2 cut lemma for Λ-nice ν with bound ≍ m^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)} (sharp) | [proved] |
| 7.5 | s > 2: LAL with threshold c₂(D/Λ)^{(s−2)/s} (improves A's Cor. 7.2); by itself gives no growth | [proved]; growth [failed] |
| 8.1 | Far-cut virial inequality under a slow mass profile (H_a), all s > 1 | [proved] |
| 8.2 | **Dichotomy with fixed exponent a < a*(s) = min{(s−1)/2, 1/s}**: either µ(B̄(p,t)) ≥ (t/ρ)^aµ(B̄(p,ρ)) for some t ∈ [2ρ,λρ/2], or the density jumps in [λρ/2, λρΛ/D] | [proved] |
| 8.3 | **(P'_a) for every a < a*(s); (P_b) and (U) for every s > 1**: b < (s−1)/(s+3) (s<2), b < 1/5 (s=2), b = a/q > 0 (s>2) | [proved] |
| 11 | Theorem 8.2 for some a > s/2 (would give (Q_JN) along sequences) | open |

Main result: Corollary 8.3, i.e. (P_a), (P'_a) and (U) for all d ≥ 3 and s ∈ (1,d−1). §§4–6 give
the same for 1 < s < 2 with tiny exponents (a₀(1.5) ≈ 1.5·10^{−4}) via the Light Annulus Lemma; §8
gives the exponents above (constants astronomically large but explicit). JN's s/2 + ε (Q_JN) and
(Q_s) remain open (§8.4, §11).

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
on most of [T₁,T₂] as N → ∞. At s = 2 the neighbour pairs give no blow-up, but summing over all
separated pairs (for t between atoms j₀ and j₀+1 there are h separated pairs at distance hL/N, for
h ≤ min(j₀+1, N−1−j₀)) gives Y_ν(t) ≥ m²L^{−2}Σ_{h≤N/4}h^{−1} ≳ m²L^{−2}log N on the middle half of
[T₁,T₂]; so the lemma fails at s = 2 too. Replacing the atoms by small Λ-dense balls gives the
Λ-nice versions (§7).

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

## 7. The case s ≥ 2

### 7.1 What breaks

In the proof of Theorem 4.1, s < 2 is used twice: in Proposition 3.1(ii) (first part of (1.2),
u^{1−s}min(1,u/g) ≤ g^{1−s}, true for s ≤ 2) and in the cut lemma (convergence of Σ_k 2^{−kβ/2},
β = 1−s/2). The first use is inessential: for every s ≥ 1, since |ψ_x−ψ_y| = |G|^{−1}∫_G 1{sep_t}dt
and |x−y|^{1−s} ≤ L|x−y|^{−s} for |x−y| < L,

  ¼∬_{A²}|x−y|^{1−s}|ψ_x−ψ_y| ≤ ¼|G|^{−1}∫_G [2L·Y_ν(t) + L^{1−s}m_A²] dt ≤ ρY* + ¼(2ρ)^{1−s}η²M²   (7.1)

(L = 2ρ). So for all s ≥ 1 Proposition 3.1(ii) holds in the form
|cross term| ≤ ρ^{1−s}M²(7/2)η + ¼(2ρ)^{1−s}η²M² + 7ρY*  [proved]. Everything reduces to the cut
energy Y*. The second use is essential: by Remark 2(c), for s > 2 the cut energy of a light annulus
can be large at every radius, and for s = 2 it can be logarithmically large.

### 7.2 s = 2: a logarithmic cut lemma and growth faster than every power of log R

**Lemma 7.1 (cut lemma, s = 2) [proved].** Let s = 2, ν a finite measure with ν(B(x,r)) ≤ Λr² for all
balls, m := ν(R^d) > 0, p ∈ R^d, T₁ < T₂, L := T₂−T₁, K := max(1, ⌈log₂(ΛL²/m)⌉) and
A₂ := 256 + 12800K. Then |{t ∈ [T₁,T₂] : Y_ν(t) > A₂m²L^{−2}}| ≤ L/2.

*Proof.* Notation of Lemma 2.1. Refining (2.1) with niceness (pairs with |x−y| < δ_k, x ∈ S_k(t),
have ν×ν-measure ≤ ∫_{S_k(t)}ν(B(x,δ_k))dν ≤ Λδ_k²ν(S_k(t))):
  Y(t) ≤ m²L^{−2} + H(t) + T(t),  H := 4Σ_{k<K}δ_k^{−2}ν(S_k(t))²,  T := 4ΛΣ_{k≥K}ν(S_k(t)).
Since 2^K ≥ ΛL²/m, δ_K ≤ m/(ΛL) and ∫T dt = 4ΛΣ_{k≥K}2δ_km = 16Λδ_Km ≤ 16m²/L, so by Chebyshev
|{T > A₂m²L^{−2}/4}| ≤ 64L/A₂ ≤ L/4. If Y(t) > A₂m²L^{−2} and T(t) ≤ A₂m²L^{−2}/4, then
H(t) > A₂m²L^{−2}/2 (A₂ ≥ 4), so some k = k(t) < K has ν(S_k(t)) > (A₂/(8K))^{1/2}mL^{−1}δ_k. The
intervals I_t := (t−δ_{k(t)}, t+δ_{k(t)}) have length ≤ 2L; by the Vitali covering lemma there are
disjoint I_{t_j} with ⋃_t I_t ⊂ ⋃_j 5I_{t_j}. The shells {z : r_z ∈ I_{t_j}} are disjoint, so
m ≥ Σ_j ν(S_{k(t_j)}(t_j)) > (A₂/(8K))^{1/2}mL^{−1}Σ_jδ_{k(t_j)}, while the set of such t has outer
measure ≤ 10Σ_jδ_{k(t_j)} < 10L(8K/A₂)^{1/2} ≤ L/4 because A₂ ≥ 12800K. ∎

(The logarithm is necessary: a radial segment of linear density σ, thickened to width ≈ σ/Λ,
has Y ≈ σ²log(ΛL/σ) at every interior radius; numerically, code_B/cut_lemma_check.py, the
normalised median for s = 2 chains of N atoms grows like log N: 2.7, 4.1, 5.4, 6.8 for
N = 16, 64, 256, 1024 [numerical].)

**Theorem 7.2 (LAL at s = 2 with a logarithmic threshold) [proved].** Let s = 2, µ Λ-nice
reflectionless for R², p ∈ R^d, ρ > 0, λ ≥ 16, M := µ(B̄(p,ρ)) > 0, D := D(p,ρ), ℓ := 1 + log₂(Λ/D)
(≥ 1), and
  η₂(D) := 10^{−4} ℓ^{−1/2}.
If µ(B̄(p,λρ/2)∖B̄(p,ρ)) ≤ η₂(D)M, then I_>(p,λρ/2) ≥ D/(256ρ) and D ≤ (1536/λ)S(p,λρ/2).

*Proof.* Proposition 3.1 holds for s = 2. Let m_A := µ(A) and η_a := m_A/M ≤ η₂(D) (the actual
ratio). If m_A = 0 all A²-terms vanish. Otherwise apply Lemma 7.1 to ν = µ|_A, L = 2ρ: it gives
G with |G| ≥ ρ and Y* ≤ A₂m_A²/(4ρ²), where K is computed from ΛL²/m_A = 4Λ/(η_aD). As ⌈x⌉ ≤ x+1,
  K ≤ 1 + log₂(4Λ/(η_aD)) = 2 + ℓ + log₂(1/η_a),   A₂ ≤ 256 + 12800(2 + ℓ + log₂(1/η_a)).
Proposition 3.1(ii) gives |cross| ≤ (M²/ρ)[(7/2)η_a + ¼η_a² + (3/2)A₂η_a²]. The function
η ↦ η²(a + b log₂(1/η)) (a, b ≥ 0) is increasing on (0, 0.6) (derivative
η(2a + 2b log₂(1/η) − b/ln 2) > 0 there), and η_a ≤ η₂(D) ≤ 10^{−4}; hence
  (3/2)A₂η_a² ≤ (3/2)η₂²[256 + 12800(2 + ℓ + log₂(1/η₂))].
Since log₂(1/η₂) = log₂(10⁴) + ½log₂ℓ ≤ 13.3 + ½ℓ, we get 2 + ℓ + log₂(1/η₂) ≤ 16.8ℓ and
(3/2)A₂η_a² ≤ (3/2)·10^{−8}ℓ^{−1}(256 + 215040ℓ) ≤ 3.3·10^{−3}. With (7/2)η_a + ¼η_a² ≤ 4·10^{−4},
|cross| ≤ 4·10^{−3}M²/ρ ≤ M²/(8ρ) = ¼(2ρ)^{−1}M². So the left side of (1.1) is ≥ 2^{−3}ρ^{−1}M², and
Proposition 3.1(iii) (1+16η_a ≤ 2) gives 2^{−3}ρ^{−1}M² ≤ 2^5ρ²M·I_>(p,λρ/2), i.e.
I_>(p,λρ/2) ≥ M/(256ρ³) = D/(256ρ). With (M2), D ≤ 2·3·256·S(p,λρ/2)/λ = 1536S(p,λρ/2)/λ. ∎

**Theorem 7.3 (s = 2: growth faster than every power of log R) [proved].** Let s = 2, µ ≠ 0 Λ-nice
reflectionless for R², p ∈ R^d, ρ₀ > 0, M₀ := µ(B̄(p,ρ₀)) > 0, D₀ := D(p,ρ₀), λ := 4096,
B := 1 + log₂(Λ/D₀), κ := 10^{−4}/(3 ln 2048). Then for all R ≥ ρ₀,

  µ(B̄(p,R)) ≥ M₀ exp( κ[ (B + max(0, ln(R/ρ₀) − ln(λΛ/D₀)))^{1/2} − B^{1/2} ] ).

In particular µ(B̄(p,R)) ≥ exp(c√(ln R)) for all large R (any c < κ); no power is obtained.

*Proof.* One move. For ρ with M := µ(B̄(p,ρ)) > 0, D := D(p,ρ): if the annulus
B̄(p,λρ/2)∖B̄(p,ρ) carries mass > η₂(D)M, put t := λρ/2; then µ(B̄(p,t)) > (1+η₂(D))M. Otherwise
Theorem 7.2 gives I_>(p,λρ/2) ≥ D/(256ρ), and the proof of Lemma 6.1 (with s = 2, c₁ = 1/256,
(3s+4)/c₁ = 2560 < λ) gives τ ∈ [λρ/2, λρΛ/D] with D(p,τ) > D, i.e. µ(B̄(p,τ)) > (τ/ρ)²M.
Iterate from t₀ := ρ₀; put u_i := ln(t_i/ρ₀) and v_i := ln(M_i/M₀), M_i := µ(B̄(p,t_i)) ≥ M₀. Since
D(p,t_i) ≥ M₀t_i^{−2} = D₀e^{−2u_i}, 1 + log₂(Λ/D(p,t_i)) ≤ B + 3u_i, so η₂(D(p,t_i)) ≥ 10^{−4}(B+3u_i)^{−1/2}.
Heavy move: u_{i+1} = u_i + ln 2048 and v_{i+1} ≥ v_i + ln(1+η₂) ≥ v_i + ½·10^{−4}(B+3u_i)^{−1/2}.
Light move: u_{i+1} = u_i + Δ with Δ ≥ ln 2048, and v_{i+1} ≥ v_i + 2Δ. Let φ(u) := κ(B+3u)^{1/2}
(concave, φ'(u) = (3κ/2)(B+3u)^{−1/2} ≤ 3κ/2). By induction v_i ≥ φ(u_i) − φ(0): a heavy move raises
φ by ≤ ln2048·φ'(u_i) = ½·10^{−4}(B+3u_i)^{−1/2}, a light move by ≤ Δ·3κ/2 ≤ 2Δ. Stall control
(Lemma 6.1): t_{i+1} ≤ λΛt_i/D(p,t_i) ≤ (λΛ/D₀)t_i³/ρ₀², i.e. u_{i+1} ≤ 3u_i + ln(λΛ/D₀). For R ≥ ρ₀
choose i with t_i ≤ R < t_{i+1}; then 3u_i ≥ ln(R/ρ₀) − ln(λΛ/D₀), and µ(B̄(p,R)) ≥ M_i ≥ M₀e^{φ(u_i)−φ(0)}. ∎

### 7.3 s > 2: what the method gives

**Lemma 7.4 (cut lemma, s > 2, Λ-nice) [proved].** Let s > 2, γ := s/2 − 1, ν a finite measure with
ν(B(x,r)) ≤ Λr^s, 0 < m := ν(R^d) ≤ ΛL^s, δ_* := (m/(ΛL))^{1/(s−1)} (≤ L), and
A'_s := max{2^{s+6}, 2^{2s+5}(1−2^{−γ})^{−1}(1−2^{−γ/2})^{−2}}. Then

  |{t ∈ [T₁,T₂] : Y_ν(t) > A'_s m^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)}}| ≤ L/2.

*Proof.* Put y := A'_s m²δ_*^{2−s}L^{−2}. From Λδ_*^{s−1} = m/L: m²δ_*^{2−s}L^{−2} =
m^{s/(s−1)}Λ^{(s−2)/(s−1)}L^{−s/(s−1)} and Λδ_*m/L = m²δ_*^{2−s}L^{−2}; also m²L^{−s} ≤ y/A'_s (δ_* ≤ L).
Let K ≥ 0 with δ_K = 2^{−K}L ∈ (δ_*/2, δ_*]. As in Lemma 7.1, Y ≤ m²L^{−s} + H + T with
H := 2^sΣ_{k<K}δ_k^{−s}ν(S_k)², T := 2^sΛΣ_{k≥K}ν(S_k), and ∫T dt = 2^{s+2}Λδ_Km ≤ 2^{s+2}yL/A'_s, so
|{T > y/4}| ≤ 2^{s+4}L/A'_s ≤ L/4. If Y(t) > y and T(t) ≤ y/4 then H(t) > y/2, so some k < K has
2^sδ_k^{−s}ν(S_k(t))² > c_ky/2, c_k := (1−2^{−γ})2^{−γ(K−1−k)} (Σ_{k<K}c_k ≤ 1). By Chebyshev that set of t
has measure ≤ 2δ_km(2^{−s−1}c_ky)^{−1/2}δ_k^{−s/2}; with δ_k = δ_K2^{K−k} this is
≤ 2^{(s+3)/2}(1−2^{−γ})^{−1/2}my^{−1/2}δ_K^{−γ}2^{−γ(K−k)/2}. Summing over k < K and using
δ_K^{−γ} ≤ 2^γδ_*^{−γ} and my^{−1/2}δ_*^{−γ} = LA'_s^{−1/2}, the total is
≤ 2^{s+1/2}(1−2^{−γ})^{−1/2}(1−2^{−γ/2})^{−1}LA'_s^{−1/2} ≤ L/4. ∎

The radial chain of n Λ-dense balls (Remark 2(c)) shows that the exponents in Lemma 7.4 are sharp.

**Theorem 7.5 (D-dependent LAL for s > 2) [proved].** Let s > 2, µ Λ-nice reflectionless for R^s,
λ ≥ 16, M = µ(B̄(p,ρ)) > 0, D = D(p,ρ). There is c₂(s) > 0 such that if
µ(B̄(p,λρ/2)∖B̄(p,ρ)) ≤ c₂(s)(D/Λ)^{(s−2)/s}M, then I_>(p,λρ/2) ≥ c₁D/ρ and D ≤ (C_*/λ)S(p,λρ/2).

*Proof.* Proposition 3.1 with (7.1): |cross| ≤ ρ^{1−s}M²[(7/2)η + ¼2^{1−s}η²] + 7ρY*. Lemma 7.4 for
ν = µ|_A, L = 2ρ (m_A ≤ ηM ≤ Λρ^s ≤ ΛL^s; its bound is increasing in m_A) gives G with |G| ≥ ρ and
7ρY* ≤ 7A'_s2^{−s/(s−1)}η^{s/(s−1)}(Λ/D)^{(s−2)/(s−1)}ρ^{1−s}M². For η ≤ c₂(D/Λ)^{(s−2)/s},
η^{s/(s−1)}(Λ/D)^{(s−2)/(s−1)} ≤ c₂^{s/(s−1)}; choose c₂ so that each of the three terms is
≤ (1/12)(2ρ)^{1−s}M², and conclude as in Theorem 4.1. ∎

This improves constructor_A.md Cor. 7.2 (threshold c(ρ/ρ₂)(D/Λ)) to c(D/Λ)^{(s−2)/s}, but gives no
growth [failed]: in the iteration of §5 a heavy step only multiplies the mass by
1 + c₂(D(p,t_i)/Λ)^{(s−2)/s}, and if µ(B̄(p,t)) ≲ t^a with a < s these factors have a convergent product.

### 7.4 The obstruction for s > 2: dense radial filaments (heuristic, no claim)

The configurations defeating Lemma 7.4-type bounds are radial filaments: chains of Λ-dense balls of
radius w along a ray, linear density σ ≈ Λw^{s−1}. Their cost is intrinsic to the virial method, not
to the cut: let F be any Lipschitz field with F = x − m on the core and F = 0 far away, and let
f(r) := e·F(p+re) along a straight uniform filament in direction e, with f going from ≈ ρ to 0. For
filament pairs, |x−y|^{−s−1}(x−y)·(F(x)−F(y)) ≈ |u−v|^{−s−1}(u−v)(f(u)−f(v)) (u, v radial coordinates),
and writing f(u) − f(v) = ∫_v^u f',
  ∬_{filament², |u−v|>w} ≈ 2σ²∫ f'(z) [∬_{v<z<u, u−v>w}(u−v)^{−s}du dv] dz = (2σ²w^{2−s}/(s−2)) ∫f' ≈ −2σ²w^{2−s}ρ/(s−2),
independently of how f decreases (sharp or smooth cut, any position). With σ ≈ Λw^{s−1} this is
≍ −σ^{s/(s−1)}Λ^{(s−2)/(s−1)}ρ: a fixed negative contribution to the left side of every identity of
type (1.1), which exceeds the main term ρ^{1−s}M² when D(p,ρ) ≪ Λ even if the filament mass is ≤ ηM.
For s < 2 the same computation gives ∫_w^L h^{1−s}dh ≈ L^{2−s}/(2−s) (long range dominates, L the
filament length), i.e. a cost ≈ σ²L^{2−s}ρ = (σL)²L^{−s}ρ controlled by the filament mass: this is
the mechanism behind Lemma 2.1. The far cut of §8 bypasses the obstruction: f then goes from ≍ T to
0 at radius T = τρ, and under the slow profile (H_a) a filament near radius T has linear density
σ ≲ τ^{a−1}M/ρ, so its cost ≍ σ^{s/(s−1)}Λ^{(s−2)/(s−1)}T ∝ τ^{(as−1)/(s−1)} decays when a < 1/s.

## 8. Far cut and slow profile: a power for every s > 1

In §§3–7 the transition sits at T ≍ ρ and the hypothesis is a light annulus. Here the transition
sits at T = τρ with τ ≫ 1, and the hypothesis is a *slow mass profile* on the whole range
[2ρ, λρ/2]. Mass near the transition is then at most (3τ)^aM and is seen with the decaying weight
T^{1−s}; the price, a moment of inertia ≍ τ^{2+a}ρ²M, is paid by taking λ ≍ τ^{2+a}. The heavy
alternative has the fixed exponent a whatever τ, λ are, so a D-dependent τ (needed for s ≥ 2) only
moves the location of the steps, which is controlled as in §6. This supersedes the growth parts of
§§4–7 (they remain correct, with smaller exponents).

Constants. a*(s) := min{(s−1)/2, 1/s} (= (s−1)/2 for s ≤ 2, = 1/s for s ≥ 2);
Q_s := 13·2^{2s+1} + 13·2^{s+3} = 2^{2+s}(13·2^{s−1} + 26). For T > 0 and 0 < m' ≤ ΛT^s put

  Y_c(s,m',T) := A_s m'² T^{−s}                                   (1 < s < 2),
                 (13056 + 12800 log₂(ΛT²/m')) m'² T^{−2}            (s = 2),
                 A'_s m'^{s/(s−1)} Λ^{(s−2)/(s−1)} T^{−s/(s−1)}       (s > 2).

(For s < 2 the restriction m' ≤ ΛT^s is not needed.)
Each is non-decreasing in m' ∈ (0, ΛT^s] (for s = 2: d/dm'[m'²(c₀ + c₁log₂(X/m'))] =
m'(2c₀ + 2c₁log₂(X/m') − c₁/ln 2) > 0 for m' ≤ X, as 2·13056 > 12800/ln 2). By Lemmas 2.1, 7.1, 7.4
(for s = 2: K ≤ 1 + log₂(ΛL²/m) when m ≤ ΛL², as ⌈x⌉ ≤ x + 1, so A₂ ≤ 13056 + 12800 log₂(ΛL²/m)),
every finite ν with ν(B(x,r)) ≤ Λr^s for all balls and 0 < m' := ν(R^d) ≤ ΛL^s satisfies
Y_ν ≤ Y_c(s,m',L) on a subset of measure ≥ L/2 of any interval [T₁, T₁+L].

**Proposition 8.1 (far-cut virial inequality) [proved].** Let s > 1, µ Λ-nice and reflectionless
for R^s, p ∈ R^d, ρ > 0, M := µ(B̄(p,ρ)) > 0, D := D(p,ρ), 0 < a < a*(s), τ ≥ 2, T := τρ,
λ ≥ 8τ, A := B̄(p,λρ/2)∖B̄(p,ρ), h(r) := µ(A ∩ B̄(p,r)). Assume

  (H_a)  µ(B̄(p,r)) < (r/ρ)^a M  for every r ∈ [2ρ, λρ/2].

Then there is a Borel set G ⊂ [T,2T] with |G| ≥ T/2 such that, with Ψ, ψ, m, F built from G as in
Proposition 3.1 and Lemma 1.1 applied with R₀ := 3T, R_Ω := λρ/2:
 (i)   main term of (1.1) ≥ 2^{−s}ρ^{1−s}M²;
 (ii)  |cross term| ≤ (9/2)T·Y_c(s,(3τ)^aM,T) + (13·2^{s−1} + 26)τ^{2a}T^{1−s}M²;
 (iii) |right side| ≤ s2^{s+1}(1 + 6τ^{2+a})ρ²M·I_>(p,λρ/2).

*Proof.* Profile. h(r) = 0 for r ≤ ρ; for ρ < r < 2ρ, h(r) ≤ h(2ρ) < (2^a−1)M ≤ (r/ρ)^aM; for
2ρ ≤ r ≤ λρ/2, h(r) = µ(B̄(p,r)) − M < (r/ρ)^aM; for r > λρ/2, h(r) = h(λρ/2). Hence

  h(r) ≤ (r/ρ)^a M  for all r > 0.                                                    (8.1)

With κ := (s−1)/(s−1−a) ≤ 2 (as a < (s−1)/2), Tonelli (∫_{(u,∞)}r^{1−s}dh(r) =
∫_u^∞(s−1)v^{−s}(h(v)−h(u))dv) and (8.1) give, for u > 0,

  ∫_{(u,∞)} r^{1−s} dh(r) ≤ (s−1)∫_u^∞ v^{−s}(v/ρ)^a M dv = κ ρ^{−a} u^{a+1−s} M.           (8.2)

Choice of G. Let ν' := µ|_{A∩B̄(p,3T)} and m' := h(3T) ≤ (3τ)^aM. If s ≥ 2 then a < 1/2 and
M ≤ Λρ^s give m' ≤ 3^aτ^{a−s}ΛT^s ≤ ΛT^s (τ^{s−a} ≥ 2^{3/2} > 3^a). If m' = 0 put G := [T,2T];
otherwise the statement after the definition of Y_c (L = T, interval [T,2T]) gives G with |G| ≥ T/2
and, by monotonicity, Y_{ν'}(t) ≤ Y_c(s,(3τ)^aM,T) =: Y_c for all t ∈ G.

Then ψ = 1 on B̄(p,T) ⊃ B̄(p,ρ), supp ψ ⊂ B̄(p,2T), ψ ∈ Lip_0, and m ∈ B̄(p,2T) (barycentre of a
measure carried by the convex set B̄(p,2T)), so |m−p| ≤ 2T; Lemma 1.1 applies as 3T < 4T ≤ λρ/2.
(i) is proved as Proposition 3.1(i).

(ii) The cross-term integrand c(x,y) is symmetric and vanishes unless ψ_x ≠ ψ_y; we use (1.2).
 * Mixed pairs, x ∈ B̄(p,ρ), y ∈ A (and the reverse order): c ≠ 0 forces r_y > T ≥ 2ρ, so
   |x−y| ≥ r_y − ρ ≥ r_y/2 and |x−m| ≤ ρ + 2T ≤ 3r_y; (1.2) gives
   |c| ≤ ¼(r_y/2)^{1−s} + (3/2)r_y(r_y/2)^{−s} = (13/4)2^{s−1}r_y^{1−s}. By (8.2) with u = T, both orders
   together contribute ≤ (13/2)2^{s−1}M·κρ^{−a}T^{a+1−s}M ≤ 13·2^{s−1}τ^aT^{1−s}M².
 * Pairs in A² with r_x < r_y and c ≠ 0 (the A²-integral is twice theirs; c = 0 if r_x = r_y).
   Then r_x < 2T (else ψ_x = ψ_y = 0) and r_y > T (else ψ_x = ψ_y = 1).
   Near pairs, |x−y| < T: r_y < r_x + T < 3T, so x, y ∈ supp ν'. With |x−y|^{1−s} ≤ T|x−y|^{−s},
   |ψ_x−ψ_y| = |G|^{−1}∫_G 1{r_x ≤ t < r_y}dt and |x−m| ≤ r_x + 2T ≤ t + 2T ≤ 4T on that event, (1.2)
   gives |c| ≤ (9/4)T|x−y|^{−s}|G|^{−1}∫_G 1{r_x ≤ t < r_y}dt; integrating (Tonelli), near pairs
   contribute ≤ (9/4)T|G|^{−1}∫_G Y_{ν'}(t)dt ≤ (9/4)T·Y_c.
   Far pairs, |x−y| ≥ T: |x−m| ≤ r_x + 2T < 4T ≤ 4|x−y|, so |c| ≤ (¼ + 2)|x−y|^{1−s}; moreover
   |x−y|^{1−s} ≤ T^{1−s} if r_y ≤ 4T, and ≤ 2^{s−1}r_y^{1−s} if r_y > 4T (then |x−y| ≥ r_y − 2T ≥ r_y/2).
   By (8.1), (8.2) with u = 4T, 4^a ≤ 2 and κ2^{s−1}4^{a+1−s} = κ2^{2a+1−s} ≤ 2, far pairs contribute
   ≤ (9/4)h(2T)[T^{1−s}h(4T) + 2^{s−1}∫_{(4T,∞)}r^{1−s}dh] ≤ (9/4)(2τ)^aM·4τ^aT^{1−s}M ≤ 13τ^{2a}T^{1−s}M².
 Doubling the A² contributions and using τ^a ≤ τ^{2a} gives (ii).

(iii) For |x−p| > λρ/2 ≥ 4T, (M3) with T replaced by 2T applies (y, m ∈ B̄(p,2T)), and
∫|y−m|²ψdµ ≤ ∫|y−p|²ψdµ ≤ ρ²M + (2T)²h(2T) ≤ (1 + 4·2^aτ^{2+a})ρ²M ≤ (1 + 6τ^{2+a})ρ²M. ∎

**Theorem 8.2 (dichotomy with a fixed exponent) [proved].** Let s > 1, 0 < a < a*(s), µ Λ-nice
and reflectionless for R^s, p ∈ R^d, ρ > 0, M := µ(B̄(p,ρ)) > 0, D := D(p,ρ). Let τ ≥ 2 satisfy

  (8.3)  τ^{s−1−2a} ≥ Q_s   and   (9/2)τρ·Y_c(s,(3τ)^aM,τρ) ≤ 2^{−2−s}ρ^{1−s}M²,

and put λ := (3s+4)s2^{2s+3}(1 + 6τ^{2+a}). Then there is t ∈ [2ρ, λρΛ/D] with
µ(B̄(p,t)) ≥ (t/ρ)^a M. Admissible τ (with ℓ := log₂(Λ/D) ≥ 0):
 * 1 < s < 2: τ = τ_{s,a} := max{2, (Q_s + 27·2^{s+1}A_s)^{1/(s−1−2a)}}, independent of D and Λ;
 * s = 2: any τ ≥ 2 with τ^{1−2a} ≥ Q₂ + 216(13056 + 12800ℓ + 25600 log₂τ); one may take
   τ = C_a(1+ℓ)^{1/(1−2a)} with C_a depending only on a;
 * s > 2: τ = max{2, Q_s^{1/(s−1−2a)}, (27·2^{s+1}A'_s)^{(s−1)/(1−as)}(Λ/D)^{(s−2)/(1−as)}}.

*Proof.* λ ≥ 8τ. If (H_a) fails, some r ∈ [2ρ, λρ/2] has µ(B̄(p,r)) ≥ (r/ρ)^aM; take t := r
(≤ λρ/2 ≤ λρΛ/D). If (H_a) holds, Proposition 8.1 and (8.3) give |cross| ≤ 2^{−2−s}ρ^{1−s}M² +
(13·2^{s−1}+26)τ^{2a+1−s}ρ^{1−s}M² ≤ 2^{−1−s}ρ^{1−s}M² (T^{1−s} = τ^{1−s}ρ^{1−s} and
(13·2^{s−1}+26)2^{2+s} = Q_s). So the left side of (1.1) is ≥ 2^{−1−s}ρ^{1−s}M², and (iii) gives
I_>(p,λρ/2) ≥ D/(s2^{2s+2}(1+6τ^{2+a})ρ) = 2(3s+4)D/(λρ). The layer-cake computation in the proof
of Lemma 6.1 (it uses only Λ-niceness) shows that D(p,r) ≤ D for all r ∈ [λρ/2, λρΛ/D] would force
I_>(p,λρ/2) ≤ (3s+4)D/(λρ). Hence D(p,t) > D for some t in that interval, i.e.
µ(B̄(p,t)) > (t/ρ)^sM ≥ (t/ρ)^aM.
Admissible τ. 1 < s < 2: 3^{2a} ≤ 3 gives (9/2)T·Y_c ≤ (27/2)A_sτ^{2a+1−s}ρ^{1−s}M².
s = 2: (3τ)^aM ≥ M gives log₂(ΛT²/((3τ)^aM)) ≤ ℓ + 2log₂τ, so (9/2)T·Y_c ≤
(27/2)(13056 + 12800ℓ + 25600log₂τ)τ^{2a−1}ρ^{−1}M², and the condition with 2^{−4} is the stated one.
For τ = C(1+ℓ)^{1/(1−2a)}, C ≥ 2: log₂τ ≤ log₂C + (1+ℓ)/(1−2a), so the right side is
≤ (1+ℓ)[K₀ + K₁log₂C] with K₀ := Q₂ + 216(25856 + 25600/(1−2a)), K₁ := 216·25600, while
τ^{1−2a} = C^{1−2a}(1+ℓ); choose C = C_a with C_a^{1−2a} ≥ K₀ + K₁log₂C_a.
s > 2: with M = Dρ^s, (9/2)T·Y_c = (9/2)A'_s 3^{as/(s−1)}(Λ/D)^{(s−2)/(s−1)}τ^{−(1−as)/(s−1)}ρ^{1−s}M²
and 3^{as/(s−1)} ≤ 3 (as < 1 < s−1). In each case also τ^{s−1−2a} ≥ Q_s. ∎

**Corollary 8.3 (power growth for every s > 1) [proved].** Let s > 1, µ ≠ 0 Λ-nice and
reflectionless for R^s, p ∈ R^d, ρ₀ > 0, M₀ := µ(B̄(p,ρ₀)) > 0, D₀ := D(p,ρ₀).
 (a) For every a ∈ (0, a*(s)) there are t_i → ∞ with µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^a M₀; so (P'_a).
 (b) 1 < s < 2, a ∈ (0,(s−1)/2), λ = λ(s,a) from τ_{s,a}, b := a/(1+s−a): for all R ≥ ρ₀,
     µ(B̄(p,R)) ≥ (D₀/(λΛ))^b (R/ρ₀)^b M₀. Hence (P_b) and (U) for every b < (s−1)/(s+3).
 (c) s = 2: for every b < 1/5 there is c = c(b,Λ,ρ₀,M₀,D₀) > 0 with µ(B̄(p,R)) ≥ cR^b for R ≥ ρ₀.
 (d) s > 2, a ∈ (0,1/s), e := (s−2)/(1−as), q := 1 + (s−a)(1 + (2+a)e): there is
     c = c(s,a,Λ,ρ₀,M₀) > 0 with µ(B̄(p,R)) ≥ cR^{a/q} for all R ≥ ρ₀.
 In (c), (d), with p = 0, ρ₀ = 1 and µ(B(0,1)) ≥ 1, c depends only on (s, a or b, Λ): (U) holds.
 So (P_b) and (U) hold for every s ∈ (1, d−1), with b = b(s) > 0 explicit.

*Proof.* (a) Iterate Theorem 8.2 from t₀ := ρ₀, with an admissible τ for D = D(p,t_i): t_{i+1} ∈
[2t_i, λ_iΛt_i/D(p,t_i)] and M_{i+1} ≥ (t_{i+1}/t_i)^aM_i, where M_i := µ(B̄(p,t_i)); so
M_i ≥ (t_i/ρ₀)^aM₀ and t_i ≥ 2^iρ₀.
(b) λ does not depend on D, and the proof of Theorem 6.2 applies verbatim with (a₀, λ(s)) replaced
by (a, λ(s,a)) (it uses only t_{i+1} ∈ [2t_i, λΛt_i/D(p,t_i)] and the mass bound); a/(1+s−a) increases
to (s−1)/(s+3) as a ↑ (s−1)/2.
(c), (d) Along the sequence D(p,t_i) ≥ M₀ρ₀^{−a}t_i^{a−s}, so Λ/D(p,t_i) ≤ κ₀t_i^{s−a} with
κ₀ := Λρ₀^a/M₀. For s > 2, Λ/D ≥ 1 gives τ ≤ τ̄(Λ/D)^e with τ̄ := max{2, Q_s^{1/(s−1−2a)},
(27·2^{s+1}A'_s)^{(s−1)/(1−as)}}, hence λ_i ≤ 7(3s+4)s2^{2s+3}τ̄^{2+a}(Λ/D(p,t_i))^{(2+a)e} and
t_{i+1} ≤ λ_iΛt_i/D(p,t_i) ≤ Ct_i^q, C = C(s,a,Λ,ρ₀,M₀). For R ≥ ρ₀ pick i with t_i ≤ R < t_{i+1};
then t_i > (R/C)^{1/q} and µ(B̄(p,R)) ≥ M_i ≥ M₀ρ₀^{−a}(R/C)^{a/q}. For s = 2,
λ_i ≤ 7·2560·C_a^{2+a}(1 + log₂(κ₀t_i^{2−a}))^{(2+a)/(1−2a)} (λ = 2560(1+6τ^{2+a}) at s = 2), so
t_{i+1} ≤ λ_iκ₀t_i^{3−a} ≤ C_εt_i^{3−a+ε} for every
ε > 0, and the same argument gives the exponent a/(3−a+ε); choose a < 1/2 and ε with
a/(3−a+ε) > b. (U): p = 0, ρ₀ = 1, µ(B̄(0,1)) ≥ µ(B(0,1)) ≥ 1 gives M₀, D₀ ≥ 1 and Λ ≥ 1, so all
constants depend only on (s, a, b, Λ); pass from B̄(0,R') to B(0,R) as in Corollary 6.3. ∎

Numerical size (code_B/farcut_constants.py, output farcut_constants.out): the constants are
astronomical (s = 1.5, a = 0.2: log₁₀τ ≈ 68, log₁₀λ ≈ 153), but finite. All-R exponents:
b → (s−1)/(s+3) for 1 < s < 2 (0.111 at s = 1.5, 0.167 at s = 1.8), b → 1/5 at s = 2, and for s > 2
the best a/q is ≈ 0.025 (s = 2.5), 0.010 (s = 3), 0.0033 (s = 4), 0.0008 (s = 6).

### 8.4 Exponents and what limits them

Along sequences the method gives every a < a*(s) = min{(s−1)/2, 1/s} < s/2, so it does not reach
JN's s/2 + ε. Two terms set a*: (1) far pairs and the cut of the slow profile cost ≍ (τ^aM)²T^{1−s},
to be compared with the core energy ρ^{1−s}M², which requires 2a < s−1. Heuristically this is a
scaling limit of a single radial cut: for a regular profile h(T) ≍ τ^aM, the cross term and the
self-energy of B̄(p,T) are both of order (τ^aM)²T^{1−s}, so the comparison must be won against the
core energy; (2) for s > 2, the Λ-nice cut lemma (filaments, §7.4) costs ≍ τ^{(as−1)/(s−1)}(Λ/D)^{(s−2)/(s−1)},
which requires a < 1/s. For all large R the stall control loses a further factor: b = a/(1+s−a)
for s < 2 and b = a/q for s > 2. Remark: the heavy alternative of Theorem 4.1 excludes homogeneous
cones µ(tE) = t^aµ(E) with vertex p and a < a₀, and Theorem 8.2 those with a < a*(s), consistent with
NOTE F6, which only says that dilation-invariant single-scale identities cannot by themselves give
the flat exponent.

## 9. Numerics (evidence only)

* code_B/constants.py: explicit constants. s = 1.5: A_s ≈ 4.1·10⁴, η₀ ≈ 1.0·10^{−3}, C_* = 480,
  λ = 1344, a₀ ≈ 1.5·10^{−4}, a₁ ≈ 6.2·10^{−5}. As s → 2: η₀ ≈ 2.6·10^{−6} at s = 1.99.
* code_B/cut_lemma_check.py (output in code_B/cut_lemma_check.out): exact computation of the
  piecewise constant Y_ν(t) for discrete measures in R³, median over t ∈ [2,4] normalised by m²L^{−s}.
  For s ∈ {1.2, 1.5, 1.8} and configurations (uniform annulus, radial chains of 2–1024 atoms, single
  dense blob, 20 and 200 dense blobs at random radii, a covering chain of blobs, a jittered tube)
  the normalised median is at most 3.3 (radial chains), far below A_s, consistent with Lemma 2.1
  and with the sharpness Remark 2(b). For s = 2 the normalised median of chains grows like log N
  (2.68, 4.06, 5.45, 6.84 for N = 16, 64, 256, 1024; increments ≈ ln 4); for s = 2.5 like N^{1/2}
  (7.6, 18.0, 38.9, 80.7), consistent with Lemma 7.1, Remark 2(c) and Lemma 7.4's sharpness.
* code_B/farcut_constants.py (output farcut_constants.out): τ, λ and the exponents of §8, and a
  check of the identity (13·2^{s−1}+26)2^{2+s} = Q_s. Examples: s = 1.5, a = 0.2: log₁₀τ ≈ 68,
  log₁₀λ ≈ 153, b ≈ 0.087; s = 1.95, a = 0.45: log₁₀τ ≈ 211, b ≈ 0.18; s = 3: best b ≈ 0.010.

## 10. Routes tried that fail or were not needed

10.1 [failed] Gradient test fields F = ∇Φ, Φ radial, slow transition. For close pairs the
integrand is ≈ |x−y|^{1−s}D²Φ[e,e]; the tangential eigenvalue Φ'/r is ≥ 0 and can dominate the radial
one Φ'' on most of the transition, so round dense blobs contribute positively. But radially aligned
pairs see Φ'' < 0, near the outer end of the transition Φ'/r → 0 while Φ'' stays negative, and the
filament computation of §7.4 shows the total radial cost is independent of the profile. Also a
gradient field must be mean-zero, which requires the centre to be a critical point of
p ↦ ∫(Φ(|x−p|) − Φ(∞))dµ, not available near a prescribed point. Not pursued.
10.2 [not needed] Multiscale/stopping-time treatment of dense light pieces (idea 3): for s < 2
the cut lemma makes it unnecessary; for s ≥ 2 the relevant dense pieces are radial filaments, which
are heavy around their own points, so LAL at their scale says nothing about them. The far cut of
§8 makes it unnecessary for every s > 1 (the multiscale information enters through (H_a) instead).
10.3 [failed] Averaging the cut uniformly over [T₁,T₂] (idea 1 literally). This equals the fixed
smooth profile with transition [T₁,T₂] and bounds the sharp-cut term by (T₂/L)×(energy of the
transition region), which reproduces A's obstruction (threshold ≍ (D/Λ)^{(s−1)/(s+1)}). The gain
comes only from restricting the transition to the good set G (pigeonhole, idea 2), i.e. from the
minimum, not the average, of the cut energy.
10.4 [resolved] "All large R from a sequence" (A §9.5): the stall ratio is bounded by Λ/D(p,t_i),
which is polynomial in t_i along the sequence; this suffices (Theorem 6.2), at the price of the
exponent a₁ = a₀/(1+s−a₀) instead of a₀.

## 11. Strongest proved statement and the remaining gap

**Strongest proved statement (Corollary 8.3; audit pending).** Let d ≥ 3, s ∈ (1, d−1) (the
proofs use only s > 1), Λ > 0, and let µ ≠ 0 be Λ-nice and reflectionless for the s-Riesz transform
in R^d. Then for every p ∈ R^d and ρ₀ > 0 with µ(B̄(p,ρ₀)) > 0:
 * along a sequence t_i → ∞: µ(B̄(p,t_i)) ≥ (t_i/ρ₀)^a µ(B̄(p,ρ₀)) for every a < a*(s) = min{(s−1)/2, 1/s};
 * for all R ≥ ρ₀: µ(B̄(p,R)) ≥ cR^b, for every b < (s−1)/(s+3) if 1 < s < 2, every b < 1/5 if
   s = 2, and b = a/q(s,a) > 0 (any a < 1/s) if s > 2; for 1 < s < 2 with the explicit constant
   c = (D(p,ρ₀)/(λΛ))^b ρ₀^{−b} µ(B̄(p,ρ₀)), where b = a/(1+s−a) and λ = λ(s,a);
 * uniformly: µ(B(0,1)) ≥ 1 ⇒ µ(B(0,R)) ≥ c(s,b,Λ)R^b for all R ≥ 1.
In particular (P'_a), (P_a) and (U) of NOTE §2 hold for every d ≥ 3 and s ∈ (1,d−1) (ledger A9
for these three items: claimed here, audit pending). (Q_JN) and (Q_s) remain open: a*(s) < s/2.
Ingredients: the cut lemma for radial cut energies (Lemma 2.1, with Λ-nice versions 7.1 and 7.4),
the selected transition set (Proposition 3.1), the far cut with the slow-profile dichotomy
(Proposition 8.1, Theorem 8.2), and the stall control (Lemma 6.1). Theorem 4.1 (constructor_A.md's
Light Annulus Lemma for 1 < s < 2) is also proved, but is no longer needed for (P_a).

**Remaining gap (exponents).** The smallest statement that would give (Q_JN) through the same
iteration is Theorem 8.2 for one exponent a > s/2:
 (D_a) there are λ, C (depending on d, s, Λ, a, and polynomially on Λ/D) such that, if
 µ(B̄(p,r)) < (r/ρ)^a µ(B̄(p,ρ)) for all r ∈ [2ρ, λρ/2], then D(p,t) > D(p,ρ) for some
 t ∈ [λρ/2, CλρΛ/D(p,ρ)].
Then (P'_a) with a > s/2 follows as in Corollary 8.3(a). For (Q_JN) itself (all large R), the stall
control of §6 with D-independent λ gives b = a/(1+s−a), which exceeds s/2 only if
a > s(s+1)/(s+2); otherwise a better control of the jump location is needed (e.g. t ≤ Cλρ).
 Evidence for: (D_a) is proved for a < a*(s); it holds trivially for flat measures (the hypothesis
 fails for a < s); it is equivalent in spirit to JN's question.
 Evidence against: the radial virial identity with one cut cannot reach a ≥ (s−1)/2 (§8.4: for a
 regular profile the cut cost and the self-energy inside the cut scale alike), and for s > 2 the
 filament configurations of §7.4 cap the method at 1/s. Reaching s/2 needs input beyond a single
 identity of type (1.1), for instance several test fields or the weak porosity of [JN2, §9].

**On the light-annulus route for s ≥ 2.** The Uniform Cut Energy statement (UCE) is no longer
needed for (P_a). UCE says: there are η₁, c > 0 such that a light annulus (µ(A) ≤ η₁µ(B̄(p,ρ))) has
Y_{µ|A}(t) ≤ 2^{−s−6}ρ^{−s}µ(B̄(p,ρ))² on a subset of [2ρ,4ρ] of measure ≥ cρ. With (7.1) it would
give LAL with constants independent of D for s ≥ 2. It is false for general Λ-nice measures
(filaments, Lemmas 7.1 and 7.4 are sharp), and the filament cost is intrinsic to test fields equal
to x − m on the core and cut at distance ≍ ρ (§7.4). It is open for reflectionless measures.
