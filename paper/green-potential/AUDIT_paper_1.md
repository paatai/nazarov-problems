# Paper audit 1 — `paper/green-potential/`

Audited version: `main.tex` md5 383f2998ae9acf7055572f369b8f9257, `main.pdf` md5 d8672b881952f4331906b05aed772bfd (18 pp.).
Auditor: paper auditor 1 (of two). Scope: blind checks of `STATUS.md` items 1, 2, 3, 4, 6, 10, 11 (and item 12 as "idea only"),
line-by-line check of all other proofs, labelling, citations, build and hygiene.

Status of this file: **in progress** (saved incrementally).

---

## Part I. Blind derivations (written from the statements only, before reading the paper's proofs)

Discipline: for each item I read only the statement in `main.tex` (lines given), derived it, and wrote the derivation below
before opening the corresponding proof. For Remark 3.2 I used only the one-line description in `STATUS.md` ("for the conjugate
function alone there is no bound sup wv ≤ C‖f ↦ f̃‖²; example: two small opposite arcs").

Notation as in the paper: m = normalized arc length, Poisson extension denoted by the same letter, u' = ∂u/∂z,
G(F)(z) = ∫ G(z,ζ)F(ζ) dA(ζ), Lemma 2.1: s ∈ C², s ≥ 0, Δs ≤ 0 ⟹ G(−Δs) ≤ 2πs.

### B1. Remark 3.2 (item 1) — conjugate function alone does not control sup wv

Kernels. For f ∈ L¹(T), Hf = f̃ − i f̂(0), f̃(e^{iθ}) = (1/2π) p.v.∫ f(e^{iτ}) cot((θ−τ)/2) dτ, so
Hf(x) = p.v.∫ f(ξ) (cot((θ−τ)/2) − i) dm(ξ) = p.v.∫ f(ξ) · 2iξ/(x−ξ) dm(ξ), and |cot α − i| = 1/|sin α|.

Example. 0 < ε < π/2, I = {|τ| < ε}, J = {|θ−π| < ε}, w = 1_I, v = 1_J. For f ∈ L²(w^{-1}) (so f = 0 off I) and
e^{iθ} ∈ J: θ − τ ∈ (π−2ε, π+2ε), hence |cot((θ−τ)/2)| ≤ tan ε, and
|f̃(e^{iθ})| ≤ tan ε ∫_I |f| dm ≤ tan ε · m(I)^{1/2} ‖f‖_{L²(w^{-1})}. Therefore
‖f ↦ f̃‖²_{L²(w^{-1})→L²(v)} ≤ tan²ε · m(I) m(J), while sup_D wv ≥ w(0)v(0) = m(I)m(J).
So sup_D wv / ‖f ↦ f̃‖² ≥ cot²ε → ∞ as ε → 0: no inequality sup wv ≤ C‖f ↦ f̃‖² holds.
(The kernel of the conjugate function vanishes at antipodal points; H does not have this defect: |kernel of H| = 1/|sin|,
and Theorem A gives ‖H‖² ≥ w(0)v(0).) **Blind result: statement true.**

### B2. Proposition 4.2 (item 2) — explicit constants (1 + 2/d) and 8π/d²

Statement (l. 354–357): w, v supported in closed arcs I, J, d = dist(I,J) > 0 (Euclidean).

(H) For f ∈ L²(w^{-1}) (f = 0 a.e. off I) and x = e^{iθ} ∈ J the integral for Hf(x) is absolutely convergent and
|Hf(x)| ≤ ∫_I |f(ξ)| · 2/|x−ξ| dm(ξ) ≤ (2/d)‖f‖_{L¹} ≤ (2/d)‖w‖₁^{1/2}‖f‖_{L²(w^{-1})} (by (2.2)). Hence
‖Hf‖²_{L²(v)} ≤ (4/d²)‖w‖₁‖v‖₁‖f‖². So ‖H‖ ≤ (2/d)(‖w‖₁‖v‖₁)^{1/2}; the stated (1 + 2/d) (|cot| ≤ 2/d plus |f̂(0)| ≤ ‖f‖₁)
is weaker and also true.

(H₀) w(z) = Re∫ (t+z)/(t−z) w(t) dm(t), hence w'(z) = ∫ t w(t)/(t−z)² dm(t), |w'(z)| ≤ w(z)/(1−|z|²); same for v. So
h(s,t) = ∫_D P_z(s)P_z(t)|w'/w||v'/v|(1−|z|) dA ≤ ∫_D (1−|z|)/(|s−z|²|t−z|²) dA(z).
For s ∈ I, t ∈ J we have |s−t| ≥ d, so D ⊂ {|z−t| ≥ d/2} ∪ {|z−s| ≥ d/2}, and with 1−|z| ≤ 1−|z|² and
∫_D (1−|z|²)/|s−z|² dA(z) = ∫_0^1 2πr dr = π (mean of the Poisson kernel on each circle is 1):
h(s,t) ≤ (4/d²)(π + π) = 8π/d². Since f ∈ L²(w^{-1}) lives on I and g ∈ L²(v^{-1}) lives on J,
(H₀f,g) = ∬ h f g ≤ (8π/d²)‖f‖₁‖g‖₁ ≤ (8π/d²)(‖w‖₁‖v‖₁)^{1/2}‖f‖_{L²(w^{-1})}‖g‖_{L²(v^{-1})}.
**Blind result: both constants confirmed** (the first is even improvable to 2/d).

### B3. Proposition 4.3 (item 3) — 1 ≤ wv ≤ Q on D

(a) Bellman function. T(x,y) = x^{-2}y^{-1} on x, y > 0:
d²T[h,h] = x^{-2}y^{-1}(6α² + 4αβ + 2β²), α = h₁/x, β = h₂/y; min over α (at α = −β/3) is (4/3)β². So
d²T[h,h] ≥ (4/3)(xy)^{-2} h₂²/y ≥ (4/3)Q^{-2}h₂²/y on {1 ≤ xy ≤ Q}, and 0 < T = y/(xy)² ≤ y there.
Put s = v − w^{-2}v^{-1} (C^∞ on D, w, v > 0 harmonic). Then 0 ≤ s ≤ v, and by Lemma 2.2(a)
−Δs = Δ(T(w,v)) ≥ (4/3)Q^{-2}|∇v|²/v = (16/3)Q^{-2}|v'|²/v. Lemma 2.1: (16/3)Q^{-2}G(|v'|²/v) ≤ 2πs ≤ 2πv, i.e.
G(|v'|²/v) ≤ (3π/8)Q²v. Symmetrically G(|w'|²/w) ≤ (3π/8)Q²w. **Constant 3π/8 confirmed.**

(b) G(|v'|²w) = G((|v'|²/v)·wv) ≤ Q·G(|v'|²/v) ≤ (3π/8)Q³v; same for (8.3). **Confirmed.**

(c) W = w + (w − v^{-2}w^{-1}) = 2w − v^{-2}w^{-1}: w ≤ W ≤ 2w (because v²w² ≥ 1) and −ΔW ≥ (16/3)Q^{-2}|w'|²/w.
 Lemma 2.3 with Λ = 2, c = (16/3)Q^{-2}, ϱ = 1/w: ∫ log(1/|z|) f²|w'|²w^{-3} dA ≤ (3π/2)Q²‖f‖²_{L²(w^{-1})}; same for g, v.
 Then (H₀f,g) = ∫ [f|w'|w^{-3/2}][g|v'|v^{-3/2}](wv)^{1/2}(1−|z|) dA ≤ Q^{1/2}(3π/2)Q²‖f‖‖g‖. So ‖H₀‖ ≤ (3π/2)Q^{5/2}
 ≤ (3π/2)Q³. (Choosing ϱ = v/Q instead, via 1/w ≥ v/Q, gives exactly (3π/2)Q³.) **Stated constant confirmed.**

(d) log(wv) argument: s = log w + log v ≥ 0 (as wv ≥ 1), −Δs = 4|w'|²/w² + 4|v'|²/v² ≥ 8|w'||v'|/(wv) (Lemma 2.2(c),
AM–GM). Lemma 2.1: G(|w'v'|/(wv)) ≤ (π/4)log(wv) ≤ (π/4)log Q, hence K = G(wv·|w'v'|/(wv)) ≤ (π/4)Q log Q.
 For (8.5): |w'||v'|/v ≤ ½(|w'|²/w + w|v'|²/v²). G(|w'|²/w) ≤ (3π/8)Q²w by (a); and with s = w − 1/v ≥ 0,
 Δ(1/v) = 8|v'|²/v³, Lemma 2.1 gives G(|v'|²/v³) ≤ (π/4)w, so G(w|v'|²/v²) ≤ Q·G(|v'|²/v³) ≤ (π/4)Qw. Hence
 M ≤ sup K · G(|w'||v'|/v) ≤ (π/4)Q log Q · ½((3π/8)Q² + (π/4)Q) w = (π²/64)Q²(3Q+2)log Q · w. Same for N. **Constant
 confirmed exactly.**

One-weight clause: P_z v · P_z v^{-1} ≥ (∫P_z dm)² = 1 (Cauchy–Schwarz), and for w = v^{-1}, L²(w^{-1}) = L²(v), so
Theorem A gives wv ≤ ‖H‖². **Confirmed.**

### B4. Proposition 4.4 (item 4) — (8.2), (8.3) with C and inf_D wv = c > 0 ⟹ ‖H₀‖ ≤ (1+C)²c^{-1/2}

F = |w'|²v ∈ C^∞(D). Regularity: G(F)(0) ≤ Cw(0) < ∞ gives ∫(1−|ζ|)F dA < ∞. Near z₀, split F = χF + (1−χ)F with χ ∈ C_c^∞
equal to 1 near z₀: G((1−χ)F) is harmonic near z₀ (differentiation under the integral, |∂_z^k G(z,ζ)| ≲ 1−|ζ| for ζ off
supp χ, z near z₀), and G(χF) = (log-potential of χF) + (harmonic term ∫ log|1−z̄ζ| χF), the former C^∞ with Laplacian
−2πχF. So G(F) ∈ C^∞(D), −ΔG(F) = 2πF. W = w + G(F): w ≤ W ≤ (1+C)w by (8.3), −ΔW = 2π|w'|²v. Lemma 2.3 (Λ = 1+C,
c = 2π, ϱ = v): ∫ log(1/|z|) f²|w'|²v w^{-2} dA ≤ (1+C)²‖f‖²; symmetric for g by (8.2). Cauchy–Schwarz with
(wv)^{-1/2} ≤ c^{-1/2} and 1−|z| ≤ log(1/|z|): (H₀f,g) ≤ c^{-1/2}(1+C)²‖f‖‖g‖. **Confirmed, including regularity.**

### B6. Remark 5.5 and §1.3 (item 6) — memberships of the Theorem C pair

From the definitions (l. 435–439): ν([1−r,1)) = m(r) = (log(e/r))^{-1/2}, no atoms, ν([0,1)) = 1.
- On T, P_ρ(t) ≥ (1−ρ)/(1+ρ); restrict to ρ < ½: w₀(t) ≥ (1/3)ν([0,½)) = (1/3)(1 − m(½)) = c₁ ≈ 0.0772 > 0, so
  w ≥ w₀ ≥ c₁ (the term |1+t|²/4 is ≥ 0). Hence w^{-1} ≤ 1/c₁: (R3).
- ‖w‖₁ = ν([0,1)) + ½ = 3/2 (Tonelli). log w ∈ L¹: log c₁ ≤ log w ≤ w.
- v = sin²(θ/2): ∫ log v dm = −2 log 2, finite, so log v ∈ L¹; v > 0 except at θ = 0. So (R2) and (R5).
- (R4) fails exactly because v^{-1} = sin^{-2}(θ/2) ∉ L¹ (≈ 4/θ²); w^{±1}, v ∈ L¹.
- (R1): boundedness from Lemma 5.2(a)/5.1. Trigonometric polynomials lie in L²(w^{-1}) (w^{-1} ∈ L^∞), so H is bounded on
  them (restriction), the literal setting of NTV.
- Theorem D pair: vanishes on sets of positive measure ⟹ not (R2), hence not (R3), (R4), (R5) — for (R3) because
  w^{-1} ∈ L¹ forces w > 0 a.e. (the Theorem D w itself vanishes on intervals).
**Blind result: memberships confirmed.** Side finding (definitions, §1.2): (R3) is defined as "w^{-1} ∈ L¹" only, so the
sentence "(R3) and (R5) are contained in (R2)" (l. 111) is false as written for (R3) (v may vanish on a set of positive
measure). See required change R-list.

### B10. Lemma 8.1, Corollary 8.2, remark after it (item 10)

Lemma 8.1. f = A·1_I, I = {|θ−θ₀| ≤ δ}: f = 0 off I ⊂ {w ≥ A}, ‖f‖²_{L²(w^{-1})} ≤ A m(I) = Aδ/π = a. f real, so
|Hf| ≥ |f̃|. For θ = θ₀ + s, 2δ ≤ |s| ≤ 1: f̃ = (A/2π)∫_{|s|−δ}^{|s|+δ} cot(u/2) du · sign(s) = ±(A/π)g(|s|),
g(s) = ∫_{s−δ}^{s+δ} ½cot(u/2) du. On 0 < u ≤ 5/4, (u/2)cot(u/2) ≥ (5/8)cot(5/8) > 0.86 (x cot x decreasing), so
g(s) ≥ 0.86·log((s+δ)/(s−δ)) ≥ 1.72 δ/s. E = {2δ ≤ |θ−θ₀| ≤ 1}: ∫_E |Hf| dm ≥ 2∫_{2δ}^1 (A/π)(1.72δ/s) ds/(2π)
= (1.72a/π) log(1/(2δ)). Cauchy–Schwarz: (∫_E|Hf|)² ≤ ‖Hf‖²_{L²(v)}∫_E v^{-1} ≤ B²a ∫_E v^{-1}. Hence
∫_E v^{-1} dm ≥ 2.9·a log²(1/(2δ))/(π²B²) ≥ (4a/(9π²B²)) log²(1/(2δ)). (If v = 0 on a non-null part of E the left side is
∞.) **Stated constant confirmed (with room).**

Corollary 8.2. For |θ| ≤ δ and ρ ≤ 1−δ (r = 1−ρ ≥ δ): |1−ρe^{iθ}|² ≤ r² + θ² ≤ 2r², so P_ρ ≥ 1/(2r). With
ν(1−ρ ∈ [δ,2δ]) = m(2δ) − m(δ) ≥ (log 2/2)(log(e/δ))^{-3/2}: w ≥ A(δ) := (log 2/(8δ))(log(e/δ))^{-3/2} on |θ| ≤ δ, so
a ≥ (log 2/(8π))(log(e/δ))^{-3/2}, and Lemma 8.1 gives ∫_{2δ≤|θ|≤1} v^{-1} ≳ B^{-2}(log 1/δ)^{1/2} → ∞. **Confirmed.**

Remark (l. 884–888). The display follows from Lemma 8.1 by ∫_E ≤ ∫_T and algebra (4a/(9π²) = 4Aδ/(9π³)). The Theorem C
weight has Aδ log²(1/δ) ≍ (log 1/δ)^{1/2} → ∞, so in (R4) such concentrations are excluded; the rest ("would need a different
mechanism; ... seem to be needed") is heuristic and worded as such. **Confirmed.**

### B11. Lemma 2.6 (item 11) — transfer constants

Kernel identity: 2iξ/(x−ξ) with x = Φ(t), ξ = Φ(s): x − ξ = 2i(t−s)/((t+i)(s+i)), so 2iξ/(x−ξ) = (s−i)(t+i)/(t−s); with
dm(ξ) = ds/(π(1+s²)) and (s−i)/(1+s²) = 1/(s+i), and 1/(s+i) = 1/(t+i) + (t−s)/((s+i)(t+i)):
(Hf)∘Φ = (1/π)(ℋF + c_F), F = f∘Φ, c_F = ∫F(s)/(s+i) ds (for nice f; in general by Kolmogorov continuity / a.e. p.v.).
(i) F = φW, ‖φ‖²_{L²(W)} = ∫F²/W ≤ 2π‖f‖²_{L²(w^{-1})} (on [0,1], 1/(π(1+t²)) ≥ 1/(2π)); |c_F| ≤ ‖F‖₁ ≤ ‖W‖₁^{1/2}‖φ‖;
‖Hf‖²_{L²(v)} ≤ (1/π)·(1/π²)‖ℋF + c_F‖²_{L²(V)} ≤ π^{-3}(B + (‖W‖₁‖V‖₁)^{1/2})²·2π‖f‖² ≤ (4/π²)(B² + ‖W‖₁‖V‖₁)‖f‖².
So ‖H‖ ≤ (2/π)(B² + ‖W‖₁‖V‖₁)^{1/2}. **Confirmed.**
(ii) Conformal invariance of harmonic measure gives w∘Φ = 𝒲. With z = Φ(ζ), dA(z) = |Φ'|²dA(ζ), |w'(z)| = |𝒲'(ζ)|/|Φ'(ζ)|:
(H₀f,g) = ∫_ℍ P_ℍ[F]P_ℍ[G](|𝒲'|/𝒲)(|𝒱'|/𝒱)(1−|Φ(ζ)|) dA(ζ), and 1−|Φ| ≥ ½(1−|Φ|²) = 2η/|ζ+i|² ≥ 2η/9 for |ζ| ≤ 2.
Norms: ‖f‖²_{L²(w^{-1})} = ∫F²W^{-1} dt/(π(1+t²)) ≤ (1/π)∫F²W^{-1}. **Factor 2/9 and 1/π confirmed.**

### B12. §8 four-pair splitting remark (item 12)

The only assertion is elementary and true: f₁ = fw/(w+U), f₂ = fU/(w+U) have ‖f₁‖_{L²(w^{-1})}, ‖f₂‖_{L²(U^{-1})} ≤
‖f‖_{L²((w+U)^{-1})}, and ‖Hf‖²_{L²(v+U)} = ‖Hf‖²_{L²(v)} + ‖Hf‖²_{L²(U)}, so boundedness for the four pairs implies
boundedness for (w+U, v+U). (To be compared with the text, l. 897–898.)

---

## Part II. Comparison with the paper's proofs (read after Part I was saved)

| Item | Paper's argument vs. blind derivation | Verdict |
|---|---|---|
| 1. Remark 3.2 (l. 325–327) | Same example up to normalization: I = {\|θ\| ≤ δ}, w = 1_I/m(I), v = 1_{−I}/m(I), \|cot\| ≤ tan δ on I × (−I), so ‖f ↦ f̃‖ ≤ tan δ while w(0)v(0) = 1. The norm (w(0)v(0))^{1/2} of f ↦ f̂(0), the identity \|Hf\|² = \|f̃\|² + \|f̂(0)\|² for real f, and "(8.1) is still necessary for f ↦ f̃" (the rank-one term is bounded) are all correct. | **VALID** |
| 2. Prop. 4.2 (l. 354–366) | Identical H₀ argument (\|u'\| ≤ u/(1−\|z\|²), density ≤ (1−\|z\|²)^{-1}, max(\|s−z\|,\|t−z\|) ≥ d/2, ∫_D P_z(s) dA = π). For H the paper bounds \|cot\| ≤ 2/d and \|f̂(0)\| ≤ ‖f‖₁ separately, giving 1 + 2/d; the exact kernel \|cot α − i\| = 1/\|sin α\| gives 2/d (optional O-item). | **VALID** |
| 3. Prop. 4.3 (l. 368–406) | Same Bellman function: paper's B(x,y) = x − x^{-1}y^{-2}, s = B(v,w) = v − v^{-1}w^{-2} (mine: v − T(w,v), T = x^{-2}y^{-1}); derivatives, the completed square (h₁ + ah₂)² + 2a²h₂², the minimum 4/(3x³y²)·h₁², and 0 ≤ B ≤ x for xy ≥ 1 all re-checked. (b) identical. (c) paper uses ϱ = v via 1/w ≥ v/Q and (vw)^{-1/2} ≤ 1, giving (3π/2)Q³; ϱ = 1/w and (wv)^{1/2} ≤ Q^{1/2} gives (3π/2)Q^{5/2} (optional). (d) identical: log(wv) ∈ [0, log Q], G(\|w'\|²/w² + \|v'\|²/v²) ≤ (π/2) log Q, \|w'v'\| ≤ (Q/2)(…), s = w − 1/v, the AM–GM split and the product (π/4)Q log Q · (π/16)Q(3Q+2) = (π²/64)Q²(3Q+2) log Q. One-weight clause identical. | **VALID** |
| 4. Prop. 4.4 (l. 410–416) | Identical: W = w + G(\|w'\|²v), regularity by a cutoff χ: G(F(1−χ)) is a positive superposition of positive harmonic functions on D' finite at a point (Harnack), and G(Fχ) = log-potential of a C_c^∞ function + harmonic term. Lemma 2.3 with Λ = 1 + C, c = 2π, ϱ = v. | **VALID** |
| 6. Remark 5.5, §1.3 table, Lemma 5.2(a) lower bound (l. 446, 456, 532–534, 140–150) | w ≥ c₁ = (1/3)(1 − m(½)) via P_ρ ≥ (1−ρ)/(1+ρ) ≥ 1/3 for ρ < ½ (same as mine), ‖w‖₁ = 3/2, v > 0 off t = 1, (R4) fails only by v^{-1} ∉ L¹. The remark asserts log w, log v ∈ L¹ without the (one-line) reason; correct (log c₁ ≤ log w ≤ w; ∫ log sin²(θ/2) dm = −2 log 2). Theorem D row: correct. **But** the inclusion "(R3) ... contained in (R2)" in §1.2, l. 111, is false for the class as defined (R3 constrains only w); see R1 below. | **VALID** (memberships); class-inclusion sentence needs R1 |
| 10. Lemma 8.1, Cor. 8.2, remark (l. 846–888) | Lemma 8.1: same test function f = A·1_I; paper uses x cot x ≥ cot 1 > ½ on (0,1] to get cot((θ−τ)/2) ≥ 2/(3θ), hence f̃ ≥ 2a/(3θ) on 2δ ≤ θ ≤ 1 and the constant 4/9 (mine: ≈ 2.9 in place of 4/9; same structure). Every step re-checked: ‖f‖² ≤ a, (θ−τ)/2 ∈ (0, 5/8], ∫_Γ dm/\|θ\| = π^{-1}log(1/(2δ)), Cauchy–Schwarz. Cor. 8.2: ρ ∈ [1−δ, 1−δ/2): \|1−ρe^{iθ}\|² ≤ 2δ², 1−ρ² ≥ δ/2, P_ρ ≥ 1/(4δ); ν([1−δ,1−δ/2)) = m(δ) − m(δ/2) ≥ log 2/(2^{5/2}L^{3/2}) (uses L ≥ log 2); log 2/(16√2) = 0.0306 ≥ 1/36; a = 1/(36πL^{3/2}); right side ≍ (log 1/δ)^{1/2} → ∞. Remark: display = Lemma 8.1 with ∫_Γ ≤ ∫_T; the rest is worded heuristically ("seem to be needed"). The degenerate cases (v = 0 on a non-null part of Γ, or B = 0) make the left side infinite and are harmless. | **VALID** |
| 11. Lemma 2.6 (l. 262–295) | Same identity (Hf)∘Φ = π^{-1}ℋF + c_F with c_F = π^{-1}∫F(t)(t−i)/(1+t²) dt = π^{-1}∫F/(t+i) (re-derived from t = −cot(τ/2), cot((θ−τ)/2) = (1+tx)/(x−t), and the partial fraction). Everywhere-validity for smooth F (asymmetric truncation error ≤ ‖F‖_∞ log(δ₊/δ₋) → 0) and extension by Kolmogorov / weak (1,1) continuity are correct. (i): paper uses \|a+b\|² ≤ 2\|a\|² + 2\|b\|²; same final constant (2/π)(B² + ‖W‖₁‖V‖₁)^{1/2}. (ii): P_{Φ(ζ)}(Φ(t)) = η(1+t²)/\|t−ζ\|², invariance of \|w'/w\|\|v'/v\| dA, 1−\|Φ\| ≥ 2η/9 on \|ζ\| ≤ 2, norm factor 1/π: all confirmed. | **VALID** |
| 12. §8 splitting remark (l. 897–898) | Stated as "a natural approach", with the elementary (correct) splitting observation, and "We have not carried this out." Sketch S3 of `audit_hostile.md` is not claimed anywhere (grep: no "S3" in `main.tex`). | **Idea only — OK** |

---

## Part III. Line-by-line check of the other proofs

All proofs not covered by Part II were read line by line (for auditor 2's items 5, 7, 8, 9 only after Part I was saved).
Every inequality and constant below was re-derived by hand; the numerical ones were also recomputed (Part IV).

- **§2.** Lemma 2.1 (Green representation on D_r, G_r ↑ G, monotone convergence): correct. Lemma 2.2(a)–(c): re-derived
  (in (b), Δ(x²/W) expanded with Δx = 0). Lemma 2.3: p = P[f²/w] − f²/W ≥ 0 by Cauchy–Schwarz (uses f = 0 on {w = 0}),
  Δp ≤ −(c/Λ²)f²|w'|²ϱ/w² from W ≤ Λw, Lemma 2.1 at 0; correct. (2.1): log(1/y) ≥ (1−y²)/2 and the identity for 1−y²;
  correct. Definition 2.4, (2.2), Lemma 2.5 (Fatou along an a.e. subsequence; Fejér means dominated by 4‖g‖²_∞w^{-1}): correct.
  Definition of ‖H₀‖ and the duality remark: correct.
- **Prop. 3.1.** Expansion b(t) = −z + (1−|z|²)Σ z̄^{j−1}t^j, coefficient of t^l in bf₋, ∫f₊k = 0, extension to L¹ by
  continuity in measure, the test function f = k̄w, ‖f‖² = ∫fk = w(z)/(1−|z|²): all correct.
- **Prop. 4.1.** (i)–(iii) correct (s = ‖v‖_∞v − v², W = w + κ(P[w²] − w²) with w ≤ W ≤ 2w, 2πΛ²/c = π‖w‖_∞).
- **Lemma 5.1.** P₊(tf) = f̂(−1) + tP₊f, (1−t)Hf = H((1−t)f) − 2if̂(−1), ‖(1−t)f‖₂² ≤ Λ‖f‖²: correct.
- **Lemma 5.2.** (a) Λ ≤ 5 from \|1−t\| ≤ 2\|t−ρ\|, \|1−ρt\| = \|t−ρ\|, \|1−t²\|²/4 ≤ 1; ‖H‖ ≤ ½(√5+√6) ≈ 2.343 < 5/2.
  (b) u_ρ = Re((1+ρz)/(1−ρz)), ∂u_ρ = ρ(1−ρz)^{-2}: correct.
- **Lemma 5.3.** (a) 1−\|ζ\|² = 2r cos α − r² ≥ r for r ≤ ½; (b) v = ½ r cos α; (c) arg(1−ρζ) ∈ [0, α], Re(1−ρζ)^{-2} ≥ ½\|1−ρζ\|^{-2},
  \|1−ρζ\| ≤ 2r for ρ ≥ 1−r; (d) w ≤ 4/r + 1 ≤ 5/r; (e) area of A = πr²/2, \|1−ζ̄ζ'\| ≤ 3r, G ≥ 1/18,
  18·64·4·2 = 9216: all correct.
- **Thm 5.4.** (ii): (π/3)(√3/2048)∫m² dr/r = ∞; (iii): density ≥ c_K m²/(64r²), πc_K/192; (i): Fourier computation
  ∫_D P(ζ,1)u_ρ dA = πΣρ^{\|k\|}/(\|k\|+1) ≥ π log(1/(1−ρ)), layer cake ∫(1+λ)^{-1/2} dλ = ∞; (iv): πc_K/960. All correct.
- **Cor. 5.6.** w_n ≤ 2n+1, Λ ≤ 5, ‖w_n‖₁ ≤ 3/2, monotone convergence for (8.2), Fatou at z = 0 for (8.3): correct.
- **Lemma 6.1.** Rightmost generation-(k+7) interval of L has mass 2^{-k-7} within 2·3^{-6}\|G\| of x; R and E∖Q
  contribute ≤ 3(3/2)^k each; (3/4)(3/2)^6 = 8.54 > 6: correct, c₀ = 3^{-6}.
- **(6.1), atom facts.** δ_z = dist(z, ∂G_z) ∈ [c₀\|G_z\|, \|G_z\|/2]; σ(Q) = (9/5)(2/9)^ℓ; (K1), (K2) and the consequence: correct.
- **Lemma 6.2.** (G1) at most two generation-j intervals meet B(y,t) (three would force length ≥ 3^{1−j} > 2t), layer cake
  for both integrals; (G2) m least with 3^{-m} ≤ 6t/c₀, (2/9)^m = (3^{-m})^{2−α}; (G3) sum ≤ 3(1+c₀^{-1})(2/3)^k;
  (G4) masses (4/5)(2/9)^k and (7/5)(2/9)^m, 36/5 + 63/5 = 99/5: all correct.
- **Thm 6.3.** Statement compared with the source (Part V).
- **Prop. 6.4.** A₂: (x−c_I)² + \|I\|² ≤ 2(\|I\|² + dist²), reduction to π²P_ℍ[σ]P_ℍ[ω] ≤ 8C'/(2−α), the three atom ranges
  ((2/α)C_σ, 4C_σ, 8C_σ), R ≥ 1 case: correct; A₂ ≤ 32C'/(2−α). Testing σ: least generation k₀, ω(I) ≤ 2^{-k₀}, (G3) summed,
  2^{-k₀}(4/9)^{k₀} = s_{k₀} ≤ σ(I): correct. Testing ω: h_z(S) + h_z(ℝ∖S) = −ℋω(z) = 0; (6.2); boundary atoms (≤ 2 per
  generation, split at k_*, 8√(AB') = 36C_F c₀^{α−2}); bulk atoms (maximal Q ⊂ I disjoint, e_I(z) ≥ \|Q\|, both cases r ≥ \|Q\|
  and r < \|Q\|, 9/5 ≤ 81/20): correct; T² ≤ max(81(1+c₀^{-1})², 4C_Σ).
- **Cor. 6.5.** For x ∈ E, ε < min δ_z and δ > 1 the truncation is inactive: correct.
- **Lemma 7.1.** J_z ⊂ G_z, disjointness, separation ≥ d_N/2, \|1/(x−y) − 1/(x−z)\| ≤ 4ε_N/d_N² = ¼, \|F(x+u) − F(x)\| ≤ (1/8)·…,
  Minkowski, (3/8)(9/5)^{1/2} ≈ 0.503 < 1: correct.
- **Lemma 7.2, (7.1), (7.2), Prop. 7.3.** a.e. identification of ℋ(φW) on L_m via weak (1,1); Cauchy–Schwarz in n; left end
  of L_n minus right end of L_m ≥ 2^{-n-1} − (25/128)8^{-n} ≥ 2^{-n-2}; dilation invariance of ℋ; Σ ≤ 288/525 < 1;
  ‖W‖₁ ≤ 9/35, ‖V‖₁ = 1/7: correct.
- **(7.3)–(7.5), Lemma 7.4.** h_μ' formula for a smeared atom, (16/17 ≥ 4/5), ∂_η of the Poisson kernel ≥ 12/(25(ξ−t)²);
  distance estimates (i)–(iii) (uses λ ≤ 2^{-N-3} and N ≥ 2); 4C₃ρ²/9 = 11/80 exactly; other copies ≤ 4608/(35π) < 42;
  ρ = 1/5832 < 10^{-3}; 4/5 − 11/80 − 1/20 = 49/80 ≥ ½; 16/9 + 11/80 + 1/20 < 3; (b) and (d) constants; disjointness of Ŝ_z
  and ∫_{Ŝ_z} ηr^{-2} dA = √2(ρλ\|G_z\| − 4λε) ≥ ρλ\|G_z\|/√2 (8ε ≤ ρ\|G_z\| ⟺ c₀3^{-N} ≤ ¼): correct.
- **Prop. 7.5.** ∫φ²Ŵ_N = λN, ∫V̂_N = λ, product of the constants = c₄/9 (3072/3375000 = 128/140625), sum = N,
  ‖f‖‖g‖ ≤ λ√N/π: correct, c⋆ = πc₄ρ/(27√2).
- **Proofs of Thms D and E.** Correct (single copy: ‖Ŵ_N‖₁‖V̂_N‖₁ < 1, so ‖H‖ ≤ (2/π)((𝔑+1)²+1)^{1/2}).

No mathematical error found.

---
