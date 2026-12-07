# Paper audit 1 — `paper/green-potential/`

Audited version: `main.tex` md5 383f2998ae9acf7055572f369b8f9257, `main.pdf` md5 d8672b881952f4331906b05aed772bfd (18 pp.).
Auditor: paper auditor 1 (of two). Scope: blind checks of `STATUS.md` items 1, 2, 3, 4, 6, 10, 11 (and item 12 as "idea only"),
line-by-line check of all other proofs, labelling, citations, build and hygiene.

Status of this file: **final**.

**Verdict: PASS WITH MINOR REVISIONS** (required changes R1, R2 in Part VIII; no mathematical error found).
**Re-review (round 1), last section: PASS** (main.tex md5 a4c64725…, main.pdf md5 69db8f08…).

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

## Part IV. Constants and code

- `code/check_constants.py` rerun single-threaded (`OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`), twice:
  output identical to the committed `code/check_constants.txt` (empty diff), 47 checks `[OK ]`, 0 failures,
  "ALL CHECKS PASSED", 0.87 s.
- The checks are meaningful, not tautological: exact rational arithmetic for the constants of Lemmas 5.2–5.3, Thm 5.4,
  Prop. 4.3, (G1)–(G4), Prop. 6.4, (7.1), Prop. 7.3, Lemma 7.4, (7.4), (7.5), Prop. 7.5, Lemma 8.1, Cor. 8.2; grid checks of
  the elementary inequalities (x cot x decreasing, the (7.5) bound, the Cor. 8.2 bound); the commutator identities of
  Lemma 5.1 and (3.1) on random trigonometric polynomials (errors 0 and 1.2e-14); and an independent location of the zeros of
  ℋω in the 15 gaps of generations 0–3, using a generation-17 approximation of ω (sign change at a + c₀|G| and b − c₀|G|;
  the observed min dist(z, ℝ∖G)/|G| = 0.3067 is far above c₀ = 3^{-6} ≈ 1.37e-3).
- Every constant not covered by the script was re-derived by hand (Parts I–III). All agree with the paper.

---

## Part V. Citations, quotations, misprints, bibliography

Sources used: `data/src/P011/main.tex` and `data/pdf/P011_arxiv.txt` (NTV97); arXiv sources of 1201.4319 (LSSU) and
1001.4043 (LSUT) in `/tmp`; the arXiv source of 1003.1596 (NTV05), downloaded to `/tmp/audit1/ntv05`; arXiv metadata for all
four preprints (`/tmp/audit1/arxiv_meta.xml`).

- **Quotation (l. 97–98).** Verbatim against source l. 2024–2026, including the source's grammar ("our list represent",
  "completely different of"). Location "Section 8, p. 29" correct (arXiv PDF p. 29; Theorems 8.2, 8.3 on p. 30, so "just
  before the two theorems" is right). Context (l. 100: Zheng's η-condition with the Poisson-extension convention, Nazarov's
  counterexample to Sarason's question, η = 0 not allowed) matches source l. 2009–2026.
- **Numbering.** The source has `\setcounter{section}{-1}` and `\numberwithin{equation}{section}`; the two theorems carry the
  only numbered displays of §8, printed (8.1)–(8.6) in the arXiv PDF. The paper's tags (8.1)–(8.6) and Theorems 8.2, 8.3
  are correct; Theorem 0.3 (source l. 357–372) is the dyadic theorem for T₀. The paraphrase at l. 92 matches the source remark
  (l. 2094–2101: "In the discrete case considered in Sections 1-7 ... we can immitate Theorem 0.3 and prove") and l. 2118
  ("We leave Theorem 8.3 to the reader"). "Their proof of Theorem 8.2 works with continuous test functions" (l. 103): source
  l. 2120. Correct.
- **The two misprints (l. 94).** Confirmed: source l. 2030 prints the Poisson kernel with denominator |1 − z̄t| (no square),
  and l. 2036 says ΔG(μ) = μ. With G(z,ζ) = log|(1−z̄ζ)/(z−ζ)| one has ΔG(μ) = −2πμ, as the paper says. Neither affects the
  conditions (all carry a free constant C; the unsquared kernel is not harmonic, so the intended one is clear).
- **Attribution of the M_v^{1/2}·M_w^{1/2} formulation (l. 103 and l. 231): inaccurate.** The introduction of NTV97
  (source l. 232–247) states the reformulation "uniform boundedness of the operators M_v^{1/2} T_σ M_w^{1/2} in usual
  (non-weighted) L²" for their dyadic Haar multipliers T_σ, not for H. In §8 the source defines H on trigonometric
  polynomials (l. 1971–1972) and does not restate the problem in this form. The paper twice attributes
  "M_v^{1/2} H M_w^{1/2}" to NTV97. The mathematics is unaffected; the wording must be corrected (R2).
- **[LSSU, Theorem 1.3] (Theorem 6.3, l. 614–622).** In arXiv:1201.4319 the theorem counter is shared with equations:
  (1.1) is the two-weight inequality, (1.2) the Poisson average, and the main theorem `t:main` is Theorem 1.3. Hypotheses:
  σ, w locally finite positive Borel measures on ℝ with no common point masses. P(σ,I) = ∫|I|/(|I|² + dist(x,I)²) dσ is
  identical to the paper's P(μ,I). The truncations H_{ε,δ}ν(x) = ∫_{ε<|y−x|<δ} dν(y)/(y−x) have the paper's sign
  convention. The inequality is uniform over truncations; LSSU suppress the truncation parameters in the testing
  conditions, and the paper assumes testing for every truncation, which is at least as strong, as the paper says at l. 622.
  Conclusion 𝒩 ≈ 𝒜₂^{1/2} + 𝒯, so C₀ is absolute. "The sufficiency proof is divided between [LSSU] and [L]" agrees with the
  LSSU abstract. Application in Cor. 6.5: σ purely atomic and ω non-atomic, so there are no common point masses. Correct.
- **[LSUT, Theorem 10.1] (l. 156).** In arXiv:1001.4043, §10 is "A Counterexample to the Pivotal Conditions". The theorem
  `t.example` is its first numbered item, hence Theorem 10.1 (shared counter). It gives a pair (ω, σ) satisfying
  ‖H(σf)‖_{L²(ω)} ≲ ‖f‖_{L²(σ)} and failing the dual pivotal condition: ω is the Cantor measure,
  σ = Σ s_j^k δ_{z_k^j}, s_j^k = (1/3)^k(2/3)^k = (2/9)^k, z_k^j the zero of Hω in the gap G_j^k. This is the paper's §6 pair,
  with the same roles (μ = σ, ν = ω). "We prove this result by appealing to our Theorem [main]" supports "deduced ... from
  their main theorem". LSUT attribute the pivotal condition to arXiv:1003.1596 = [NTV05]. Correct.
- **[NTV05, Section 3] (l. 154).** §3 of arXiv:1003.1596 is "Necessity in the Main Theorem". For finite measures μ, ν on T
  it considers T_{μ,a} = H_μ − M_{b̄_a} H_μ M_{b_a} (b_a a Blaschke factor), whose kernel is (1−|a|²)/((1−aζ̄)(1−āz)). It
  shows that T_{μ,a} is rank one with norm (P_μ(a)P_ν(a))^{1/2}. This is the argument of Prop. 3.1 for measures, so the
  credit is correct. The arXiv comment ("written in 2005 and subsequently lost", posted March 2010) supports
  "preprint, 2005; arXiv:1003.1596, 2010".
- **[Sa] (Treil's argument recorded by Sarason).** The book chapter is not available here, so not independently verified.
  It is consistent with NTV05 §3 and with the target's literature audit (`targets/green-potential/AUDIT.md`).
- **Other attributions.** Hunt–Muckenhoupt–Wheeden (H bounded on L²(v) iff v ∈ A₂) and Kolmogorov's weak (1,1) theorem in
  [Ga, Ch. III] are standard. The Petermichl–Wittwer credit is "known in substance", which is how the target audit records
  it. Hytönen [Hy] removed the no-common-point-mass restriction. All correct.
- **Bibliography (14 items, l. 903–947).** All entries are plausible and internally consistent. Matches against the
  metadata: LSSU journal reference "Duke Math. J. 163, no. 15 (2014), 2795–2820" (exact); NTV97 = arXiv:math/9711209
  (Nov. 1997); NTV05 as above. [N] and [Zh] agree with NTV97's own bibliography (source l. 2493–2494, 2539–2542). [TVZ]
  appears there as "to appear in Revista Mat. Iberoamericana", consistent with 13 (1997), 319–360. Standard data:
  [HMW] Trans. AMS 176 (1973) 227–251; [L] Duke 163 (2014) 2821–2840; [LSUT] JFA 263 (2012) 305–363; [NTV99] JAMS 12 (1999)
  909–928; [PW] Michigan Math. J. 50 (2002) 71–87; [Hy] PLMS 117 (2018) 483–526; [Ga] GTM 236 (2007); [Sa] LNM 1573 (1994).
  These are correct as far as I know. Minor: the arXiv records of LSSU and LSUT have 11 and 7 versions (LSUT's v6 withdrew an
  earlier claimed characterization). Naming the version would make "theorem numbers refer to the arXiv version" stable (O5).

---

## Part VI. Labelling versus the verified record

Compared with `STATUS.md` and the verdict in `targets/green-potential/AUDIT.md`. That verdict verifies, by hostile audit
and blind reconstruction: (1) (8.1) necessary (known); (2) one-weight A₂ pairs satisfy all conditions (known in substance);
(3) (8.2), (8.3), (8.5), (8.6) not necessary, even for weights positive a.e.; (4) (8.4) not necessary in NTV's formulation
with weights that may vanish; (5) bounded weights satisfy (8.4). It leaves open (8.4) for weights positive a.e. or doubling.

- **Theorem A** = (1), credited as known (Treil, recorded by Sarason; NTV05 §3). Correct and not overstated.
- **Theorem B(i)** = (2), with the more general hypothesis 1 ≤ wv ≤ Q and explicit constants (beyond-list item 3, VALID
  here). Credited to Petermichl–Wittwer "in substance". Correct.
- **Theorem B(ii)** (proved in Prop. 4.1) contains (5). Called "elementary", with no novelty claim. The record calls the (8.4) part new as
  far as known, so the paper understates it, which is acceptable.
- **Theorem C** = (3), using the blind-reconstructed pair. The memberships w ≥ c, log w, log v ∈ L¹ (classes (R3), (R5))
  were auditor-only strengthenings in the record and beyond-list item 6 in `STATUS.md`. They are now blind-checked VALID (B6).
- **Theorem D** = (4). The pair is credited to LSUT. The A₂ and testing verification on all intervals and truncations is
  claimed as the paper's own (§6), and it was checked here line by line.
- **Theorem E** is beyond the record's list (Cor. 5.6 for (8.2), (8.3); Prop. 7.5 with a single copy for H₀). It was
  checked line by line (Part III), and it is consistent with the record's quantitative claim C5.
- **Novelty.** "Theorems C, D and E are new as far as we can tell" and "as far as we can tell the necessity of the latter
  has not been studied" (both l. 156) are supported by the target's literature check ("No prior work studies the
  necessity question"; 273 citing works scanned, per `NOTE.md`). For Theorem D the novelty is correctly placed in the
  failure of (8.4), not in the pair.
- **Open problems.** Problems 8.3 and 8.4 are posed as questions. l. 151 ("We do not know whether ...") and the last sentence
  of the abstract state the open part. The four-pair splitting (item 12) is presented as an approach that was not carried
  out, and sketch S3 of the hostile audit is not used or claimed.
- **Answer to the source's question.** Stated exactly as far as proved, by weight class (l. 151): (8.1) necessary in every
  class; (8.2), (8.3), (8.5), (8.6) not necessary in (R1)–(R3) and (R5); (8.4) not necessary in (R1); open otherwise. The
  abstract's "none of the other conditions is" is qualified two sentences later ("Here the weights vanish on sets of
  positive measure", and the open question for weights positive a.e.). That is acceptable; O6 suggests tightening it.
  The class definitions need R1 (the inclusion sentence l. 111 is false for (R3)); the claims by class are unaffected.
- Nothing in the paper is stronger than what is proved or verified.

---

## Part VII. Build and hygiene

- **Build.** Copied `main.tex` to `/tmp/audit1/build` and ran three LaTeX passes. No errors, no warnings, no undefined
  references or citations, no over- or underfull boxes, no rerun request after pass 3, 18 pages. The rebuilt PDF agrees with
  the committed `main.pdf` (text identical; files identical after removing creation dates and document IDs). So the
  committed PDF is current.
- **Metadata** (`pdfinfo main.pdf`): Author exactly "Curated by Paata Ivanisvili"; Creator and Producer empty; Title
  correct. There is no engine banner in the file.
- **Author line** (l. 40): exactly "Curated by Paata Ivanisvili".
- **Acknowledgment** (l. 900–901): matches the required sentence exactly.
- **Name scan.** I scanned `main.tex`, the PDF text, `code/` and this report for company, lab and product names and for
  email domains. The only hits are the two words required in the acknowledgment sentence.
- **Repository hygiene.** There are no auxiliary files (.aux, .log, .out, …) in `paper/green-potential/`. All files are
  < 1 MB (`main.pdf` 479 kB). There are no third-party sources in the paper directory; my downloads are under `/tmp` only.
  `main.tex` and `main.pdf` were not modified (md5 unchanged at the end of the audit), and no git write command was run.

---

## Part VIII. Verdict and changes

**PASS WITH MINOR REVISIONS.**

Blind checks: item 1 (Remark 3.2) VALID; item 2 (Prop. 4.2) VALID; item 3 (Prop. 4.3) VALID; item 4 (Prop. 4.4) VALID;
item 6 (memberships, Remark 5.5 and the table) VALID, but the class-inclusion sentence needs R1; item 10 (Lemma 8.1,
Cor. 8.2, remark) VALID; item 11 (Lemma 2.6) VALID; item 12 is an idea only, with no claim, which is OK. The other proofs
(including auditor 2's items 5, 7, 8, 9, read after Part I) contain no error. The constants script reproduces exactly.

### Required changes

- **R1 (l. 111, class (R3) defined at l. 107).** "(R3) and (R5) are contained in (R2)" is false for (R3) as defined: the
  condition w^{-1} ∈ L¹ says nothing about v. For example, w ≡ 1 and v = 1_J (J an arc) is a bounded pair in (R3) that is
  not in (R2). Replace the sentence by:
  "Clearly (R4) is contained in (R3) and in (R5), and (R5) is contained in (R2); in (R3) the weight $w$ is positive almost
  everywhere."
  Alternatively, define (R3) at l. 107 as "$w^{-1}\in L^1$ and $v>0$ almost everywhere". Either way the table
  (l. 140–148), the summary (l. 151), Remark 5.5 (l. 533) and Problem 8.3 (l. 891) stay correct without change.
- **R2 (l. 103 and l. 231).** The introduction of NTV97 states the M_v^{1/2}·M_w^{1/2} reformulation for the Haar
  multipliers T_σ (source l. 232–247), not for H.
  At l. 103, replace "In their introduction Nazarov, Treil and Volberg formulate the two-weight problem as the boundedness on
  $L^2$ of $M_v^{1/2}HM_w^{1/2}$, where $M_u$ is multiplication by $u$; this makes sense for weights that vanish on sets of
  positive measure." by:
  "In their introduction Nazarov, Treil and Volberg formulate the two-weight problem for their dyadic model operators
  $T_\sigma$ as the boundedness on $L^2$ of $M_v^{1/2}T_\sigma M_w^{1/2}$, where $M_u$ is multiplication by $u$; the same
  formulation for $H$ makes sense for weights that vanish on sets of positive measure."
  At l. 231, replace "which is the formulation of~\cite{NTV97}." by "which is the formulation used in the introduction of
  \cite{NTV97} for their dyadic model operators."

### Optional suggestions

- **O1 (Prop. 4.2, l. 355 and 359).** The kernel of H is 2iξ/(x−ξ), of modulus 2/|x−ξ| ≤ 2/d. This gives
  ‖H‖ ≤ (2/d)(‖w‖₁‖v‖₁)^{1/2}; the stated 1 + 2/d is correct but not sharp.
- **O2 (Prop. 4.3(c)).** Taking ϱ = 1/w in Lemma 2.3 and using (wv)^{1/2} ≤ Q^{1/2} gives ‖H₀‖ ≤ (3π/2)Q^{5/2} instead of
  (3π/2)Q³.
- **O3 (Remark 5.5, l. 533).** Give the one-line reason for log w, log v ∈ L¹: log c₁ ≤ log w ≤ w, and
  ∫ log sin²(θ/2) dm = −2 log 2.
- **O4.** The tags (8.1)–(8.6) of NTV's conditions coexist with the paper's Lemma 8.1, Corollary 8.2 and Problems 8.3, 8.4
  (for example "Problem 8.3" next to "(8.3)"). A short remark, or unnumbered or differently numbered §8 items, would avoid
  confusion.
- **O5 (l. 917–918 and l. 920–921).** Name the arXiv versions of [LSSU] and [LSUT] for which the theorem numbers are given.
- **O6 (abstract, l. 46).** Consider "... and that none of the other conditions is, the last one for weights that may
  vanish on sets of positive measure", so the scope sits in the same sentence as the claim.

---

## Re-review (round 1)

Re-reviewed version: `main.tex` md5 a4c64725207ee0f67f8387c6a9cbc71e, `main.pdf` md5 69db8f08bf549512e0018b2c69854ac8
(19 pp.), with `REVISIONS.md` and the updated `STATUS.md`. Status of this section: **final**.

**Re-review verdict: PASS.** No required change remains. Both strengthenings are VALID.

The audited version (git `a13bef9`, md5 383f2998…) was compared word by word with the current file. There are 18 changed
lines plus the new Remark 7.6 (ll. 846–852), and nothing else changed. This matches `REVISIONS.md`.

### RR-A. Blind derivations of the two strengthenings (written before reading the revised text)

**(1) Proposition 4.2 with the constant 2/d.** Claim: if w, v are supported in closed arcs I, J with Euclidean
distance d = dist(I,J) > 0, then ‖H‖_{L²(w^{-1})→L²(v)} ≤ (2/d)(‖w‖₁‖v‖₁)^{1/2}.

- Kernel. For x = e^{iθ}, ξ = e^{iτ} and α = (θ−τ)/2 we have e^{2iα} = x/ξ, so cot α = i(x+ξ)/(x−ξ) and
  cot α − i = 2iξ/(x−ξ), of modulus 2/|x−ξ| = 1/|sin α|. Since Hf = f̃ − i f̂(0) and
  f̃(x) = p.v.∫ f(ξ) cot α dm(ξ), we get Hf(x) = p.v.∫ f(ξ)·2iξ/(x−ξ) dm(ξ) for a.e. x.
- Absolute convergence off the support. A function f ∈ L²(w^{-1}) vanishes a.e. on {w = 0}, hence a.e. off I, and
  ‖f‖₁ ≤ ‖w‖₁^{1/2}‖f‖_{L²(w^{-1})} by Cauchy–Schwarz. For x ∈ J, f vanishes a.e. on the disc of radius d around x, so the
  principal value is an absolutely convergent integral. With |x − ξ| ≥ d this gives
  |Hf(x)| ≤ (2/d)‖f‖₁ ≤ (2/d)‖w‖₁^{1/2}‖f‖_{L²(w^{-1})}.
- Norm. v vanishes a.e. off J, so ‖Hf‖²_{L²(v)} = ∫_J |Hf|² v dm ≤ (4/d²)‖w‖₁‖v‖₁‖f‖²_{L²(w^{-1})}.

So the constant 2/d is correct. (The old 1 + 2/d bounded |cot α| ≤ 2/d and |f̂(0)| ≤ ‖f‖₁ separately.)

**(2) Theorem E for weights bounded below.** Claim: for every C there are weights w, v with w, v ≥ ε > 0 a.e. (and
bounded) with ‖H‖ ≤ B + 1 and best constant in (8.2) > C; the same for (8.3) and ‖H₀‖. Derivation: take a bounded pair
(w, v) of Theorem E, so ‖H‖ ≤ B and the relevant quantity is > C, and put w_ε = w + ε, v_ε = v + ε. Their Poisson extensions
are w + ε and v + ε, and the derivatives are unchanged.

- Norm. Let f ∈ L²(w_ε^{-1}). Split f = f₁ + f₂ with f₁ = f w/w_ε and f₂ = f ε/w_ε. Then
  ‖f₁‖²_{L²(w^{-1})} = ∫|f|² w/w_ε² ≤ ‖f‖²_{L²(w_ε^{-1})}, ∫|f₁|² ≤ ‖w‖_∞‖f‖²_{L²(w_ε^{-1})}, and
  ∫|f₂|² ≤ ε‖f‖²_{L²(w_ε^{-1})}. Since H is unitary on L²,
  ‖Hf₁‖²_{L²(v_ε)} = ‖Hf₁‖²_{L²(v)} + ε‖f₁‖²₂ ≤ (B² + ε‖w‖_∞)‖f‖² and
  ‖Hf₂‖²_{L²(v_ε)} ≤ (‖v‖_∞ + ε)‖f₂‖²₂ ≤ ε(‖v‖_∞ + ε)‖f‖².
  Hence ‖H‖_{L²(w_ε^{-1})→L²(v_ε)} ≤ (B² + ε‖w‖_∞)^{1/2} + (ε(‖v‖_∞ + ε))^{1/2}, which tends to B as ε → 0. So it is
  ≤ B + 1 for small ε, because ‖w‖_∞, ‖v‖_∞ < ∞.
- (8.2). The best constant for (w_ε, v_ε) is sup_z G(|v'|²(w+ε))(z)/(v(z)+ε) ≥ G(|v'|²w)(z)/(v(z)+ε) for each z. As ε → 0
  this tends to G(|v'|²w)(z)/v(z), using v(z) > 0 on D. So the liminf of the best constant is at least the best constant
  of (w, v), which is > C. (8.3) is symmetric.
- ‖H₀‖. The kernel is positive, so ‖H₀‖ is the supremum over f, g ≥ 0. For fixed f, g ≥ 0 we have
  ‖f‖_{L²(w_ε^{-1})} ≤ ‖f‖_{L²(w^{-1})}, ‖g‖_{L²(v_ε^{-1})} ≤ ‖g‖_{L²(v^{-1})}, and the density
  f(z)g(z)|w'||v'|(1−|z|)/((w+ε)(v+ε)) increases to the unperturbed one as ε ↓ 0. Monotone convergence then gives
  liminf ‖H₀^{(ε)}‖ ≥ ‖H₀‖ > C.
- The perturbed weights satisfy ε ≤ w_ε ≤ ‖w‖_∞ + ε, and likewise for v_ε.

So the claim holds (indeed with B + η for every η > 0), by an elementary perturbation argument.

### RR-B. Comparison with the revised text

- **Prop. 4.2 (l. 355 statement, l. 359 proof): VALID.** The proof is my derivation: 2|sin((θ−τ)/2)| = |e^{iθ} − e^{iτ}| ≥ d,
  |cot((θ−τ)/2) − i| = |sin((θ−τ)/2)|^{-1} ≤ 2/d, Hf = f̃ − i f̂(0) written as one integral without principal value on J,
  |Hf| ≤ (2/d)‖f‖₁ on J, then (2.2). The H₀ bound is unchanged. The constant is used nowhere else; l. 906 uses Prop. 4.2
  only qualitatively. The PDF prints ‖H‖ ≤ (2/d)‖w‖_{L¹}^{1/2}‖v‖_{L¹}^{1/2}.
- **Remark 7.6 (ll. 846–852) and the clause at l. 138: VALID.** The argument is the one I derived (RR-A (2)), and every
  step is right:
  - the splitting f₁ = fw/(w+ε), f₂ = fε/(w+ε) and the bounds on their norms;
  - ‖Hf_j‖²_{L²(v+ε)} = ‖Hf_j‖²_{L²(v)} + ε‖f_j‖²₂ (f_j ∈ L² by the stated bounds, H unitary);
  - the bounds ‖f₁‖²₂ ≤ ‖w‖_∞‖f₁‖²_{L²(w^{-1})} and ‖Hf₂‖²_{L²(v)} ≤ ε‖v‖_∞‖f₂‖²_{L²(ε^{-1})};
  - the displayed norm bound (re-derived term by term);
  - the pointwise lower limit for the (8.2) and (8.3) ratios.
  "Admissible in the definition of ‖H₀‖" refers to l. 247 (f, g ≥ 0 in L¹ with norms ≤ 1), and such f, g stay admissible
  for (w+ε, v+ε) because 1/(w+ε) ≤ 1/w. Monotone convergence applies because the integrand increases as ε ↓ 0 and
  w(z), v(z) > 0 on D.
  The pairs in the proof of Theorem E are bounded: w_n ≤ 2n+1 and v ≤ 1 in Cor. 5.6, and the single copy by the new sentence
  at l. 693. So "B + 1 in place of B" holds for small ε. Weights bounded above and below lie in (R4), so the "in particular"
  sentence is right. It concerns constants, not necessity, so it is consistent with Problem 8.4 (open), the summary at
  l. 151, and the heuristic remark at l. 896. `STATUS.md` also says it does not settle Problem 8.4.

### RR-C. Required changes of both audits

- **Audit 1 R1 (l. 111): applied correctly** (first option; (R3) unchanged). The new sentence is true: (R4) ⊂ (R3) and
  (R4) ⊂ (R5) (|log w| ≤ w + w^{-1}), (R5) ⊂ (R2), and in (R3) only w > 0 a.e. is forced. I re-checked every mention of the
  classes:
  - definitions ll. 105–109;
  - table ll. 143–147: Theorem C is yes for (R1)–(R3) and (R5) and no for (R4); Theorem D is no for (R2)–(R5), because w
    vanishes on a set of positive measure, which excludes (R3) and (R5) directly;
  - the summary at l. 151, Remark 5.5 (l. 533), Remark 7.6 (l. 847), l. 856, l. 896, and Problem 8.3 (l. 899), where the
    (R3) question is not presented as a special case of the (R2) question.
  All are correct.
- **Audit 1 R2 = audit 2 R1 (ll. 103, 107, 231, and the same phrase in Remark 5.5, l. 533): applied correctly and
  completely.** The text matches the source TeX:
  - The M_v^{1/2}·M_w^{1/2} equivalence is stated for T_σ uniformly in σ (source ll. 232–239, 245–247) and for T₀
    (Theorem 0.2(4), ll. 348–350, "or, equivalently, the operator M_v^{1/2}T₀M_w^{1/2} is bounded in L²"), both in the
    introduction. Naming both operators is accurate.
  - §8 uses "H from L²(w^{-1}) to L²(v)" (ll. 2013, 2083, 2109) and never writes M_v or M_w (grep over ll. 1969–2260).
  - H is "defined first on trigonometric polynomials" (ll. 1971–1972), and the proof of Theorem 8.2 takes "continuous real
    valued functions" (l. 2120).
  - "For H the formulation of their introduction becomes ..." is clearly the paper's own transcription.
  - The (R3) equivalence for continuous functions follows from Lemma 2.5 (any dense subset suffices, and continuous functions
    contain the trigonometric polynomials and lie in L²(w^{-1})).
  - No "literal setting" or "formulation of [NTV97]" remains (grep).
- **Audit 2 R2 (l. 100): applied correctly.** Zheng's condition, Sarason's question, Nazarov's counterexample and [TVZ] form
  the paragraph at source ll. 2009–2022. The quoted sentence starts the next paragraph (l. 2024), so "preceding paragraph"
  is right.

### RR-D. Other applied optional changes (correct; no further claim)

- **Abstract (l. 46).** The scope is now in the same sentence ("the condition on H₀ for weights that may vanish on sets of
  positive measure"), and the credit reads "Lacey, Sawyer, Shen and Uriarte-Tuero, completed by Lacey". The same credit
  wording is used at l. 156 and l. 612.
- **l. 94.** The sentence separating the tags (8.1)–(8.6) from Lemma 8.1, Corollary 8.2 and Problems 8.3, 8.4 is correct;
  the PDF renders all of them with the right numbers and has no "??".
- **Remark 5.5 (l. 533).** The reasons for log w, log v ∈ L¹ are correct: log c₁ ≤ log w ≤ w, v ≤ 1, and
  ∫ log sin²(θ/2) dm = (2/π)∫₀^π log sin u du = −2 log 2.
- **Lemma 7.1(a) (l. 693).** W_N ≤ 1/(2ε_N) follows from the disjoint J_z and s_z ≤ 1. V_N ≤ 1/(2ε_N) follows from
  V_N(x) = ω([x−ε_N, x+ε_N])/(2ε_N) and ω(ℝ) = 1 (definitions at l. 682).
- **l. 723.** Both scaling identities were re-derived from dy = 8^{-n}dt, x₀ − y = 8^{-n}(x − t), Ŵ_n∘T_n = W_n and
  V̂_n∘T_n = V_n.
- **l. 843.** ‖Ŵ_N‖₁‖V̂_N‖₁ ≤ (9/5)8^{-N}·8^{-N} = (9/5)64^{-N} < 1.
- **Bibliography (ll. 926, 929).** The versions v11 and v7 are the latest arXiv versions (arXiv API, fetched in the first
  round), and the theorem numbers (Theorem 1.3, Theorem 10.1) were checked in those sources.

### RR-E. Declined items

- **Audit 1 O2 (Q^{5/2}).** The reason is sound: the exponent plays no role, and the ϱ = v, (vw)^{-1/2} form is reused in
  Prop. 4.4 ("Conclude as in the proof of Proposition 4.3(c), using (vw)^{-1/2} ≤ c^{-1/2}", l. 415) and at l. 408.
- **Audit 2 O4 ((G2) "at most two" → "at most one").** The reason is sound: "at most two" is true as written (l. 600), only
  the finiteness of C_σ matters, and the verified constants stay as they are.

### RR-F. Build, metadata, writing rule, code

- **Build.** Three LaTeX passes of the current `main.tex` in `/tmp`. Pass 3 has 0 warnings, 0 over- or underfull boxes and
  0 undefined references or citations, with no rerun request (`main.out` unchanged); output 19 pages, 484 890 bytes. The
  committed `main.pdf` has identical text and is identical after removing creation dates and IDs, so it is current. The
  auxiliary files were removed afterwards, and there are none in `paper/green-potential/`.
- **Metadata.** Author "Curated by Paata Ivanisvili", Creator and Producer empty, no engine banner. The author line (l. 40)
  is unchanged.
- **Writing rule.** The acknowledgment (now l. 909) matches the required sentence exactly. A name scan of `main.tex`, the PDF
  text, `REVISIONS.md`, `STATUS.md` and this report finds no other company, lab or product names, and no email domains.
- **Code.** `code/check_constants.py` (unchanged) was rerun single-threaded: output byte-identical to
  `code/check_constants.txt`, 47 `[OK ]`, 0 failures, 0.84 s.
- **Hygiene note.** `/tmp/audit1` turned out to be a scratch directory shared with other agents. I removed only the build
  files I had created there (my first-round build directory `/tmp/audit1/build` and my files in `/tmp/audit1/rr1/build`);
  my remaining re-review scratch is in `/tmp/gp_audit1_rr1`.
- `main.tex` and `main.pdf` were not edited (md5 unchanged), and no git write command was run.

### RR-G. Verdict (round 1)

**PASS.** No required change remains.
- Prop. 4.2 with 2/d: VALID.
- Remark 7.6 (Theorem E for weights bounded below, with B + 1): VALID.
- Both audits' required changes are applied correctly, and every statement about (R1)–(R5) is correct.
- Optional, not required: the results table and the beyond-list items of `STATUS.md` still describe the audited version (the
  1 + 2/d constant and 18 pp.). Its §Status says so explicitly. When the paper is marked final, the table could record the
  2/d constant and Remark 7.6, which this re-review has now verified.
