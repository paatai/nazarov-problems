# N123 — Constructor C (third pass): lowering the regularity in local rigidity

Curated by Paata Ivanisvili

Status: work in progress, written incrementally. Every claim is labelled
[proved] / [sketch] / [conjecture] / [numerical] / [failed]. A claims ledger
is at the end. The notation is that of the published v2 paper
`paper/flotation-homothety/main.tex` (cited as "the paper").

Scratch code is in `code_C/`. Each script `X.py` writes its output to `X.txt`.

---

## 0. Summary

- **m = 4 is proved [proved], with absolute explicit constants and no
  interpolation.** Theorem C4(b): every origin-symmetric K with K^D = λK,
  D ∈ (½ − 1/9, ½) and ‖h_{AK} − 1‖_{C⁴} < γ₄ = 3.8·10⁻⁷ for some
  A ∈ GL(2) is an ellipse. In normalised form, ‖v‖_{C⁴} ≤ Γ₄ = 1.37·10⁻⁴
  and λ ≤ 0.4 give K = B. A variant gives ε = 0.152 with γ₄ = 1.95·10⁻⁷.
- The new ingredient is **Proposition C′**. Its linear step needs only
  d₂ ≤ 0.026λ². The blind reconstruction needed in addition d₁ ≤ λ³/30,
  which forced C⁵ through interpolation. The improvement comes from duality
  on the degenerate modes k ≡ 2 (mod 4), 6 ≤ |k| ≤ π/β₀: there the
  endpoint-motion term costs d₁‖w′‖ instead of d₁/λ.
- The expansion step (Prop A, the blind's route) is re-proved in the
  paper's notation and normalisation, with explicit constants: rigorous
  interval arithmetic for the chord derivatives, and a sympy proof of the
  identity q·(q∘ψ) = F⁴/(1+e₁), which is the classical polar formula for
  centro-affine curvature in disguise. The result is d₂ ≤ 189.3λ²d₄.
- **m = 5 [proved] in two ways:** as a corollary of m = 4, and by the
  blind's own closing with explicit constants (c₀ = 0.2424, Landau
  constants 4, γ₅′ = 2.38·10⁻⁹).
- **Explicit normalisation constants [proved]:** C₄ ≤ 357.6, C₅ ≤ 1394,
  C₉ ≤ 1.74·10⁸. This also makes the paper's m = 9 theorem explicit,
  γ ≥ 1.15·10⁻¹⁴.
- **Lower m not reached.** At m = 3 the obstruction is exactly one power
  of λ, located at frequencies |k| ≍ 1/λ. The C³ versions of the expansion
  estimates are false (ratios ≍ 1/λ), so Prop A at C³ gives only
  d₂ ≲ λd₃, while Prop C′ needs d₂ ≲ λ² and its λ-power is sharp. What is
  missing is a two-scale (paradifferential) Prop C′ together with a
  low-frequency Prop A (§9.2). At m = 2 (Problem `prob:m2`) a heuristic
  shows no λ-uniform perturbative closing is possible without new
  structural input (§9.3).
- Openness: still open (§1).

---

## 1. Openness re-check (searches on 2026-12-09, for material newer than 2026-12-06)

- **arXiv API**, sorted by submission date. Queries: `flotation`,
  `"floating body"`, `"floating bodies"`, `"Radon curve(s)"`,
  `"polar intersection body"`, `"Busemann-Petty"`, `homothetic AND floating`,
  `centro-affine AND planar`. The only December 2026 hits are 2612.10838
  (mineral flotation statistics) and 2612.03982 (floating bodies in shallow
  water, fluid mechanics). Neither is relevant. The newest relevant items are
  still the ones constructor B listed (2611.18381, a pentagonal-rigidity Ulam
  problem; 2611.24618, illumination bodies; 2610.10229, section functions,
  n ≥ 3, homothety over an interval of densities). None of them concerns
  symmetric planar bodies with K^D = λK at a single density.
- **Web search** (two queries on the homothety conjecture, bodies of
  flotation, the announced survey, Radon curves, local rigidity). It returned:
  - the published 2026 journal version of the 2024–25 two-results paper
    (Theorem 1.1: compact density intervals, γ depending on the interval;
    Theorem 1.2: asymmetric counterexamples);
  - a 2026 workshop report whose Theorem 18 is a local rigidity result for
    the **body of buoyancy** (no symmetry, compact density interval), a
    different problem;
  - a 2026 preprint on flotation rigidity of polytopes (a different problem).

  The search engine's automatic synthesis also said that "local rigidity is
  established in the normalized C² class". That sentence cites no source:
  its reference number does not exist in the result list, and none of the
  retrieved documents contains it. I treat it as an artefact of the
  synthesis, not as a result.
- The survey on bodies of flotation announced for April 2027 is not available.

**Conclusion [numerical/bibliographic]:** N123 is still open. The m = 9
(v2 paper: m = 8) local rigidity theorem near ellipses for D ∈ (23/50, ½) is
the strongest published-in-repo statement on our side. Problem `prob:m2` (C²)
is open.

---

## 2. Lemma I (exact curvature identity) — symbolic proof

**Lemma I [proved].** Let K be a C²₊ convex body containing 0 in its
interior, with h ∈ C³. Put F = hρ(·+π/2) and g := F/h = ρ(·+π/2).
Assume F ∈ C². Then
- (a) q∘ψ = g⁶/(g² + 2g′² − gg″), and g² + 2g′² − gg″ > 0;
- (b) g² + 2g′² − gg″ = (F² r/h³)(1 + e₁), where
  e₁ := (2hF′² − hFF″ − 2h′FF′)/(F² r);
- (c) consequently q·(q∘ψ) = F⁴/(1 + e₁), with 1 + e₁ > 0.

*Proof.* The centro-affine curvature of a C² star curve z, parametrised in
the positive sense, is ϰ[z] = det(z′,z″)/det(z,z′)³. It is invariant under
orientation-preserving reparametrisation, since det(z′,z″) and det(z,z′)
pick up the factors ψ′³ and ψ′ (check (4) in `code_C/lemmaI_symbolic.py`).

For x = he + h′e′ we have det(x,x′) = rh and det(x′,x″) = r², so
ϰ[x](β) = 1/(rh³) = 1/q(β).

The boundary point in direction e′(θ) is y(θ) = ρ(θ+π/2)e′(θ) = g(θ)e′(θ) =
x(ψ(θ)), and ψ is increasing. So ϰ[y](θ) = 1/q(ψ(θ)).

Write y = g e′, so y′ = g′e′ − g e and y″ = g″e′ − 2g′e − g e′. Then:
- det(y,y′) = g²;
- det(y′,y″) = g² + 2g′² − gg″.

This gives (a). The positivity of g² + 2g′² − gg″ is that of 1/q∘ψ.

For (b), substitute g = F/h and expand. Check (3) of the script confirms
the identity as an exact polynomial identity in h, h′, h″, F, F′, F″.

Then (c) is (a) and (b) combined: q·(q∘ψ) = rh³·g⁶·h³/(F² r(1+e₁)) = F⁴/(1+e₁). ∎

*Remarks.*
- (a) is the classical formula for the centro-affine curvature of a curve in
  polar form r = g(φ) (curvature (g²+2g′²−gg″)/(g²+g′²)^{3/2} divided by
  the cube of the tangent distance g²/(g²+g′²)^{1/2}). Lemma I is that
  formula combined with F = hg.
- On a solution of Φ_λ ≡ c, the paper's identity F = c − λ²𝓔_λ
  (Lemma `lem:functionals`) turns e₁ into a quantity of size O(λ²) in C⁴
  (§5). This is the only place where the exact identity is used.

**Numerical check [numerical].** In `code_C/numerics_C.txt` (N1) the body
h = 1 + .012cos4θ + .004sin4θ − .006cos6θ + .004sin6θ + .003cos8θ is
convex (min r = 0.413) and far from Radon (osc F = 0.053, max|e₁| = 1.9).
On 2048 points with spectral derivatives:
- max|q·(q∘ψ)(1+e₁) − F⁴| = 3.4·10⁻¹⁰;
- max|(q∘ψ)(g²+2g′²−gg″) − g⁶| = 2.7·10⁻¹⁰.

The residual decreases spectrally with the grid (1.1·10⁻⁷ on 512 points).
Script: `code_C/lemmaI_symbolic.py` → `lemmaI_symbolic.txt` (all five
symbolic checks `True`).

---

## 3. Setting, standing assumptions, elementary bounds

Throughout, K is origin-symmetric with h = h_K = 1 + v, where v ∈ C^m(T) is
real and π-periodic (so v̂_k = 0 for odd k). We impose the **paper's
normalisation**

  (N) v̂₀ = v̂₂ = v̂₋₂ = 0,

and write d_j := ‖v‖_{C^j} = Σ_{i≤j}‖v^{(i)}‖ (sum norm, as in the paper).
Thus d₀ ≤ d₁ ≤ d₂ ≤ …. The paper's Lemma `lem:normalise` produces (N); its
constant is made explicit in §8.3.

**Standing assumptions (SA).** η₀ := 0.01 and λ₀ := 0.4. We assume
d₂ ≤ η₀ (for §7) or d₄ ≤ η₀ (for §§5–6), and 0 < λ ≤ λ₀. The derived
numbers below (all from `code_C/constants_C.txt`) are:

Constants in this file are quoted rounded. The scripts carry full
precision, and every final threshold (Γ₄, γ₄, c₀′, c₀, Γ₅, γ₅′) is quoted
rounded in the safe direction.


| symbol | definition | value |
|---|---|---|
| h_±, r_± | 1 ± η₀ (bounds for h and r = h+h″ = 1+v+v″) | 0.99, 1.01 |
| R_x | (h₊² + η₀²)^{1/2} ≥ max\|x\| ≥ max ρ | 1.01005 |
| u₀ | λ₀h₊ ≥ λσ for σ ∈ [0,h] | 0.404 |
| C₊, S₋ | u₀ + η₀, (1 − C₊²)^{1/2} | 0.414, 0.91028 |
| κ_S | C₊/S₋ | 0.45481 |
| F_±, Q_± | F ∈ [h₋², h₊R_x], Q ∈ [F₋³/q₊, F₊³/q₋] | [0.9801, 1.0202], [0.9047, 1.1053] |

For the chord at height u in direction θ (the paper's Lemma `lem:chord`) put
β = β₊(θ,u), S = sin(β−θ), C = cos(β−θ), P = r(β), P₁ = r′(β),
P₂ = r″(β), and
- B := b − PS = h′(β)C − h″(β)S;
- E := PC − u = h″(β)C + h′(β)S.

These two identities follow from b = h(β)S + h′(β)C and u = h(β)C − h′(β)S.

**(B1) [proved].** For |u| ≤ u₀ and v satisfying (SA) with d₂ ≤ η₀:
- (i) |C − u| ≤ d₁, hence |C| ≤ C₊ and S ≥ S₋;
- (ii) |β₊ − θ − arccos u| ≤ d₁/S₋;
- (iii) |S − (1−u²)^{1/2}| ≤ κ_S d₁;
- (iv) |B|, |E| ≤ d₂, |P − 1| ≤ d₂, |P₁| ≤ d₃, |P₂| ≤ d₄.

*Proof.*
- (i) C − u = (PC − u) − (P−1)C = h′(β)S − v(β)C, so |C − u| ≤ ‖v‖ + ‖v′‖.
- (ii) arccos is 1/S₋-Lipschitz on [−C₊, C₊].
- (iii) |S − S^B| = |C² − u²|/(S + S^B) ≤ d₁·2C₊/(2S₋).
- (iv) This is read off from the formulas, using |C|, |S| ≤ 1 and the sum
  norm. ∎

**Derivative rules [proved].** These are from the paper's Lemma `lem:chord`
and Lemma `lem:chordseg`(c), with ∂_θ b = Pβ_θC − u:
- β_θ = b/(PS) = 1 + B/(PS), β_u = −1/(PS);
- D_θ P = P₁β_θ, D_θ P₁ = P₂β_θ, D_θ S = C(β_θ−1), D_θ C = −S(β_θ−1),
  D_θ B = E − P₁β_θS;
- D_u P = P₁β_u, D_u P₁ = P₂β_u, D_u S = Cβ_u, D_u C = −Sβ_u.

Here D_θ B = Pβ_θC − u − P₁β_θS − PC(β_θ−1) = E − P₁β_θS.

---

## 4. Lemma D and Lemma S with explicit constants

**Lemma D [proved] (paper Remark `rem:defect`).** If K ∈ 𝒦(r,R,r₋,r₊),
then 0 ≤ F − F∘ψ ≤ C_* F′², where
- C_* = R r₊ Λ²/(2c₁² r⁴), Λ = R²/(r₋r);
- c₁ = sin(2γ₀)/(2γ₀), γ₀ = arccos(r/R).

I re-derived the remark step by step, and it agrees with the paper. Put
γ = θ+π, β = ψψθ and Δ = ψ − φ − π/2. Then:
- F − F∘ψ = ρ(θ+π/2)(h(γ) − ⟨x(β),e(γ)⟩) ≤ R(r₊/2)(γ−β)²;
- |γ − β| ≤ Λ|Δ|, because φ(γ) − φ(β) = −Δ and φ′ ≥ 1/Λ;
- F′ = −|x||y′| sin Δ, with |y′| = |y|²/h(ψ) ≥ r and |Δ| ≤ 2γ₀, so
  |F′| ≥ r²|sin Δ| ≥ c₁r²|Δ|.

Under (SA) (r → h₋, R → R_x, r_± → 1 ± η₀): **C_* = 0.6069**. Constructor
B's 1415 and the blind reconstruction's 0.75 correspond to weaker
standing assumptions.

**Lemma S [proved].** Assume (N), v ∈ C², and 6.0401·5.3146·d₀ < 1. Then
for every constant κ,

  d₂ ≤ C_S ‖q − κ‖,  where q = r h³ and C_S = 5.3146/(1 − 32.10 d₀) ≤ **7.83** when d₀ ≤ η₀.

*Proof.* q = 1 + 4v + v″ + Q_nl, with
Q_nl = 6v² + 4v³ + v⁴ + v″(3v + 3v² + v³). So
|Q_nl| ≤ (6 + 4d₀ + d₀²) d₀ (|v| + |v″|) ≤ c_nl d₀ d₂, with c_nl = 6.0401.

Let P be the projection deleting the modes 0, ±2, and let
g := q − κ − Q_nl. By (N), 4v + v″ = Pg. Also
‖Pg‖_∞ ≤ ‖g‖ + |ĝ₀| + |ĝ₂| + |ĝ₋₂| ≤ 4‖g‖, and ‖Pg‖_{L²} ≤ ‖g‖.

On the modes |k| ≥ 4 (even), v̂_k = (Pg)^_k/(4 − k²). By Cauchy–Schwarz,
‖v‖ ≤ σ₀‖g‖ and ‖v′‖ ≤ σ₁‖g‖, where

  σ₀² = Σ_{k even,|k|≥4}(k²−4)⁻² = (ζ(2)/2 − 11/16)/8 = 0.016871,
  σ₁² = Σ_{k even,|k|≥4} k²(k²−4)⁻² = Σ[(k²−4)⁻¹ + 4(k²−4)⁻²] = 3/8 + 4σ₀² = 0.442484.

These closed forms come from partial fractions; the script cross-checks
them by brute force. Then ‖v″‖ ≤ ‖Pg‖_∞ + 4‖v‖ ≤ (4 + 4σ₀)‖g‖. Hence
d₂ ≤ s_tot‖g‖ with s_tot = 4 + 5σ₀ + σ₁ = 5.3146, and
‖g‖ ≤ ‖q − κ‖ + c_nl d₀ d₂. ∎

(The blind reconstruction's Lemma S, with constant 12, uses its polar
normalisation and needs an extra leakage term for P_{±2}v. The paper's
normalisation (N) removes it.)

---

## 5. Chord-derivative bounds and the three expansion estimates (C⁴)

Write Λ(θ,u) := Ξ(θ,u) + Ξ(θ,−u) = ∂_u²ℓ(θ,u), with Ξ = ∂_u²b = −1/(PS³)
(the paper's Lemma `lem:chord`). By the paper's Lemma `lem:functionals`,

  𝓔(θ) := 𝓔_λ(θ) = ¼∫₀^{h(θ)} (h(θ)−σ)² Λ(θ,λσ) dσ,  Ψ₂(θ) = ¼∫₀^{h}(h−σ)²Λ(θ,0)dσ = h³Λ(θ,0)/12.

**Lemma X [proved, computer-assisted].** Under (SA) with d₄ ≤ η₀, for
|u| ≤ u₀:
- |Ξ| ≤ Ξ₀ := 1/(r₋S₋³) = 1.3392;
- |∂_θΞ| ≤ c₉ d₃, with c₉ = 3.3953;
- |∂_θ²Ξ| ≤ c₁₀ d₄, with c₁₀ = 5.5006;
- |∂_u²Ξ(θ,u) − ∂_u²Ξ^B(u)| ≤ c₁₁ d₄, with c₁₁ = 100.861, where
  ∂_u²Ξ^B(u) = d²/du²[−(1−u²)^{−3/2}] is the disc value.

*Proof.* By the derivative rules of §3:
- ∂_θΞ = [P₁β_θS³ + 3SCB]/(P²S⁶);
- ∂_θ²Ξ = D_θ(D_θΞ) and ∂_u²Ξ = D_u(D_uΞ).

These are explicit rational functions of (P,P₁,P₂,S,C,B,E). The script
computes them symbolically and checks them against finite differences of the
true Ξ on a test body: the error falls by a factor of 4 per halving of the
step, so the formulas are exact (`code_C/xi_fd_check.txt`).

- **c₉ and c₁₀.** ∂_θΞ and ∂_θ²Ξ vanish when P₁ = P₂ = B = E = 0. Written as
  polynomials in (P₁,P₂,B,E) with coefficients rational in (P,S,C), they have
  no constant term. Each coefficient is bounded by interval arithmetic
  (mpmath `iv`, outward rounding) over P ∈ [r₋,r₊] and S = sin α,
  C = cos α, with α ∈ [arccos C₊, π − arccos C₊] cut into 400 subintervals.
  A monomial of degree j is at most η₀^{j−1}·d₄ by (B1)(iv).
- **c₁₁.** This is the mean value theorem in the variables (P,P₁,P₂,α)
  between the actual point and the disc point (1,0,0,arccos u). We have
  |P−1| ≤ d₂, |P₁| ≤ d₃, |P₂| ≤ d₄ and |α − arccos u| ≤ d₁/S₋ by (B1).
  The four partial derivatives are bounded by interval arithmetic over the
  box (with P₁, P₂ ∈ [−η₀, η₀]): 33.29, 7.83, 1.67, and 52.87·(1/S₋). ∎

A random-sampling cross-check (2·10⁵ points) gives sampled maxima 3.13,
4.51 and 80.5, below c₉, c₁₀ and c₁₁ (`code_C/xi_sampling_check.txt`)
[numerical].

**Lemma E (expansion estimates) [proved].** Under (SA) with d₄ ≤ η₀:
- (E2) ‖𝓔′‖ ≤ C₂ d₃, with C₂ = h₊²Ξ₀/2 + h₊³c₉/6 = **1.2661**;
- (E3) ‖𝓔″‖ ≤ C₃ d₄, with C₃ = Ξ₀h₊η₀ + Ξ₀h₊² + 2c₉h₊²η₀ + c₁₀h₊³/6 = **2.3935**;
- (E4) osc(𝓔 − Ψ₂) ≤ C₄ λ² d₄, with C₄ = 2(c₁₁h₊⁵/120 + M₄^B h₊⁴/48) = **2.5690**,
  where M₄^B = 6(1+4u₀²)(1−u₀²)^{−7/2} = 18.503 = sup_{|u|≤u₀}|∂_u⁴ℓ^B|.

*Proof.*
- **(E2).** 𝓔′ = ¼∫₀^h[2(h−σ)h′Λ + (h−σ)²∂_θΛ]dσ (the boundary term
  vanishes). Use |Λ| ≤ 2Ξ₀, |∂_θΛ| ≤ 2c₉d₃, ∫₀^h(h−σ) = h²/2 and
  ∫₀^h(h−σ)² = h³/3.
- **(E3).** 𝓔″ = ¼∫₀^h[2h′²Λ + 2(h−σ)h″Λ + 4(h−σ)h′∂_θΛ + (h−σ)²∂_θ²Λ]dσ.
  Use |h′| ≤ d₁, |h″| ≤ d₂, d₁² ≤ η₀d₄ and d₁d₃ ≤ η₀d₄.
- **(E4).** Λ(θ,·) is even, so D(θ,w) := Λ(θ,w) − Λ(θ,0) = ∫₀^w(w−s)∂_u²Λ(θ,s)ds,
  and likewise D^B for the disc. Lemma X gives |D − D^B| ≤ c₁₁w²d₄. Put
  G_B(H) := ¼∫₀^H(H−σ)²D^B(λσ)dσ. Then
  |(𝓔−Ψ₂)(θ) − G_B(h(θ))| ≤ ¼c₁₁λ²d₄∫₀^h(h−σ)²σ²dσ = c₁₁λ²h⁵d₄/120.
  Next, G_B′(H) = ½∫₀^H(H−σ)D^B(λσ)dσ with |D^B(w)| ≤ M₄^Bw²/2, so
  |G_B′| ≤ λ²M₄^BH⁴/48 and |G_B(h(θ)) − G_B(1)| ≤ λ²M₄^Bh₊⁴d₀/48.
  The oscillation is at most twice the sum. ∎

(These are the C⁴ parts of the blind reconstruction's Lemma E, with explicit
constants. Its "C_E" is not explicit.)

---

## 6. Proposition A (the expansion step, C⁴) [proved]

**Proposition A.** Assume (N), (SA) with d₄ ≤ η₀, and λ ≤ λ₀. If
Φ_λ(K) ≡ c, then

  d₂ ≤ C_A′ λ² d₄,  C_A′ = **189.3** (computed value 189.21).

*Proof.* Put F = Φ₀(K). By the paper's Lemma `lem:functionals`(a),
F = c − λ²𝓔, so F′ = −λ²𝓔′ and F″ = −λ²𝓔″. Let Q := −6Ψ₂ = F³/(q∘ψ)
(Lemma `lem:psi2`). Fix θ₀ and put c′ := F(θ₀) ∈ [F₋, F₊].

**Step 1 (near-invariance of Q under ψ).** By Lemma D,
0 ≤ 𝓔∘ψ − 𝓔 = (F − F∘ψ)/λ² ≤ C_*λ²‖𝓔′‖². Since
Ψ₂∘ψ − Ψ₂ = (𝓔∘ψ − 𝓔) − [(𝓔−Ψ₂)∘ψ − (𝓔−Ψ₂)],

  ‖Q − Q∘ψ‖ ≤ 6[C_*λ²‖𝓔′‖² + osc(𝓔−Ψ₂)] ≤ 6(C_*C₂²η₀ + C₄) λ²d₄ =: A₁λ²d₄,  A₁ = 15.472.

**Step 2 (the exact identity).** Lemma I at the point ψ(θ) gives

  Q·(Q∘ψ) = F³(1 + e₁∘ψ)/(F∘ψ).

Here ‖e₁‖ ≤ E₁λ²d₄, with
E₁ = (2h₊λ₀²C₂²η₀ + h₊F₊C₃ + 2F₊C₂η₀)/(F₋²r₋) = 2.626, using
|F′| ≤ λ²C₂d₃ and |F″| ≤ λ²C₃d₄. Also
osc F = λ² osc 𝓔 ≤ λ²(π/2)‖𝓔′‖ ≤ (π/2)C₂λ²d₃, because 𝓔 is π-periodic.
So |F/c′ − 1| ≤ δ := (π/2)C₂λ²d₃/F₋. Then x³/y ∈ [(1−δ)³/(1+δ), (1+δ)³/(1−δ)]
for x = F/c′ and y = F∘ψ/c′, which gives

  ‖QQ∘ψ − c′²‖ ≤ c′²[κ₃δ + (1+κ₃δ)E₁λ²d₄] ≤ A₂λ²d₄,  κ₃ = 4.0228, A₂ = 11.264.

**Step 3 (Q ≈ c′).** From Q(Q∘ψ) − c′² = Q(Q∘ψ − Q) + (Q − c′)(Q + c′),

  ‖Q − c′‖ ≤ (A₂ + Q₊A₁)λ²d₄/(Q₋ + F₋) =: A₃λ²d₄,  A₃ = 15.049.

Then q∘ψ − c′² = [(F³ − c′³) + c′²(c′ − Q)]/Q. Since ψ is a bijection,

  ‖q − c′²‖ ≤ [3F₊²(π/2)C₂ + F₊²A₃]λ²d₄/Q₋ =: A₄λ²d₄,  A₄ = 24.173.

**Step 4.** Lemma S with κ = c′² gives d₂ ≤ C_S A₄ λ²d₄ = 189.21λ²d₄. ∎

*Variant used in §8.2.* Keeping d₃² separate in Step 1 (without absorbing
d₃ ≤ η₀) gives d₂ ≤ C_A λ²(d₄ + d₃²), with C_A = 188.9.

*Where the C⁴ is used.* Only in (E3) (F″ = O(λ²) in sup norm) and (E4)
(osc(𝓔 − Ψ₂) = O(λ²)). Both need ∂_θ²Ξ or ∂_u²Ξ, i.e. r″ = v″ + v⁗.
§9 shows that neither holds with d₃ in place of d₄.

---

## 7. The linear step: Lemma L, the multipliers, and the new Proposition C′

Let h_t = 1 + tv for t ∈ [0,1] and K_t the corresponding bodies. Under (SA)
with d₂ ≤ η₀, every K_t is convex with r_t = 1 + t(v+v″) ≥ 1 − η₀, and all
bounds of (B1) hold for K_t with the same d_j. Write u₁ := λh_t(θ) and
define the **endpoint angles**

  τ_t⁻(θ) := β₊^t(θ, u₁),  τ_t⁺(θ) := β₊^t(θ, −u₁),

so τ₀^∓(θ) = θ + π/2 ∓ β₀ with sin β₀ = λ.

**Lemma L [proved].**

  d/dt Φ_λ(K_t)(θ) = ½ ℓ_t(θ, λh_t(θ)) v(θ) + (1/(2λ)) ∫_{τ_t⁻(θ)}^{τ_t⁺(θ)} v(β) r_t(β) dβ.

*Proof.* Φ_λ(K_t) = ½∫₀^{h_t}ℓ_t(θ,λσ)dσ. Differentiating the upper limit
gives the first term. For the second, the paper's Lemma `lem:chordseg`(c)
gives ∂_t b_t(θ,u) = v(β₊^t)/S, so ∂_tℓ_t(θ,u) = v(β₊^t(θ,u))/S + (same at −u).
Substitute u = λσ, then β = β₊^t(θ,u), with dβ = −du/(r_tS). ∎

At t = 0 this is the paper's linearisation 𝓛_λ (Lemma `lem:multipliers`(c)),
with symbol m_k = cos β₀ + (−1)^{k/2} sin(kβ₀)/(k sin β₀) on even k. This
matches the blind reconstruction's Lemma L and its numerical check against
finite differences.

**Multipliers [proved] (paper Lemma `lem:multipliers`(b) and its proof),
for λ ≤ ½.** Put μ_* := √3/2 − 1/3 > 0.53.
- If k ≡ 0 (mod 4), |k| ≥ 4, then m_k ≥ μ_*.
- If k ≡ 2 (mod 4), |k| ≥ 6 and |k|β₀ > π, then m_k ≥ μ_*.
- If k ≡ 2 (mod 4), 6 ≤ |k| ≤ π/β₀, then m_k ≥ (k²−4)β₀²/(2π²) ≥ 16β₀²/π².
  The proof's inequality sinc(2β₀) − sinc(kβ₀) ≥ (k²−4)β₀²/(2π²) and
  m_k = (β₀/sin β₀)[sinc 2β₀ − sinc kβ₀] give this.

Accordingly split the even modes |k| ≥ 4 into
- S_low := {k ≡ 2 (4): 6 ≤ |k| ≤ π/β₀} (the degenerate modes), and
- S_high := the rest (m_k ≥ μ_*).

Let P_low, P_high be the projections.

**The remainder.** If Φ_λ(K₁) ≡ c, then m_k v̂_k + N̂_k = 0 for all k ≠ 0, where

  N := Φ_λ(K₁) − Φ_λ(B) − 𝓛_λ v = ∫₀¹ [d/dt Φ_λ(K_t) − 𝓛_λ v] dt = N₁ + N₂ + N₃,

- N₁ := ∫₀¹ ½[ℓ_t(θ,λh_t) − 2cos β₀] dt · v;
- N₂ := ∫₀¹ (1/(2λ))∫_{τ_t⁻}^{τ_t⁺} v (r_t − 1) dβ dt;
- N₃ := ∫₀¹ (A_t − A₀)v dt, with A_t v(θ) := (1/(2λ))∫_{τ_t⁻(θ)}^{τ_t⁺(θ)} v.

**Lemma R′ (pointwise geometry) [proved].** Under (SA) with d₂ ≤ η₀,
t ∈ [0,1] and λ ≤ λ₀:
- (a) |ℓ_t(θ,λh_t) − 2cos β₀| ≤ C_ℓ d₁, with C_ℓ = 2(1+κ_S) + λ₀²(2+η₀)/S₋ = 3.2629.
- (b) |τ_t^∓ − τ₀^∓| ≤ C_α d₁, with C_α = (1+λ₀)/S₋ = 1.5380.
- (c) |(τ_t^∓)′ − 1| ≤ δ_b := (1+λ₀)d₂/(r₋S₋).
- (d) |τ_t⁺ − τ_t⁻ − 2β₀| ≤ C_w λ d₂, with C_w = 2h₊(1+κ_S)/(r₋S₋²) + 2/S₋ = 5.7795.
- (e) Put δ^∓(β) := (τ_t^∓)⁻¹(β) − (τ₀^∓)⁻¹(β). Then |δ^∓| ≤ C_α d₁ and
  |δ⁻ − δ⁺| ≤ C_{αω} λ d₂, with C_{αω} = [C_w + 2(β₀/λ)(1+λ₀)/(r₋S₋)]/(1−δ_b).

*Proof.*
- (a) b_t(θ,u) = S + tv(β)S + tv′(β)C, so |b_t − (1−u²)^{1/2}| ≤ (1+κ_S)d₁ by
  (B1)(iii). Also 2|(1−u₁²)^{1/2} − (1−λ²)^{1/2}| ≤ λ²|h_t²−1|/S₋.
- (b) |β₊^t(θ,u₁) − θ − arccos u₁| ≤ d₁/S₋, and
  |arccos u₁ − arccos λ| ≤ λd₀/S₋.
- (c) (τ_t^∓)′ = ∂_θβ₊ ∓ λtv′ ∂_uβ₊ = (b ∓ λtv′)/(PS), so
  (τ_t^∓)′ − 1 = (B ∓ λtv′)/(PS) and |B| ≤ d₂.
- (d) τ_t⁺ − τ_t⁻ = ∫_{−u₁}^{u₁}du/(PS) and 2β₀ = ∫_{−λ}^{λ}du/(1−u²)^{1/2}.
  Use |1/(PS) − 1/S^B| ≤ (d₂ + κ_Sd₁)/(r₋S₋²) and |u₁ − λ| ≤ λd₀.
- (e) δ⁻(β) = τ₀⁻(θ) − τ_t⁻(θ) for θ = (τ_t⁻)⁻¹β, which gives the first bound.
  For the second, let θ₂ = (τ_t⁻)⁻¹β and θ₁ = (τ_t⁺)⁻¹β. Then
  τ_t⁺(θ₂) − τ_t⁺(θ₁) = (τ_t⁺ − τ_t⁻)(θ₂), so θ₂ − θ₁ = (τ_t⁺−τ_t⁻)(θ₂)/τ̄′
  with τ̄′ ∈ [1−δ_b, 1+δ_b]. Hence |(θ₂−θ₁) − 2β₀| ≤ (C_wλd₂ + 2β₀δ_b)/(1−δ_b),
  and δ⁻ − δ⁺ = (θ₂ − θ₁) − 2β₀. ∎

**Proposition C′ [proved; new].** Assume (N), v ∈ C², λ ≤ λ₀ and
d₂ ≤ min{η₀, c₀′λ²} with c₀′ = **0.0260**. If Φ_λ(1+v) ≡ const, then v = 0.

*Proof.* All norms are L² with ‖f‖² = Σ|f̂_k|². Then v = P_low v + P_high v,
because v̂₀ = v̂_{±2} = 0.

*(i) Bounds on N₁, N₂, N₃ in L².*
- ‖N₁‖ ≤ (C_ℓ/2)d₁‖v‖.
- The operator v ↦ ∫_{τ⁻(θ)}^{τ⁺(θ)}v has a 0/1 kernel. Its row lengths are
  τ⁺ − τ⁻ ≤ 2(β₀ + C_αd₁). Its column lengths are
  (τ⁻)⁻¹(β) − (τ⁺)⁻¹(β) ≤ 2(β₀ + C_αd₁)/(1−δ_b), by the argument in (e).
  The Schur test gives ‖N₂‖ ≤ (β₀ + C_αd₁)λ⁻¹(1−δ_b)^{−1/2} d₂‖v‖.
- (A_t − A₀)v = (1/(2λ))[∫_{τ₀⁺}^{τ_t⁺} − ∫_{τ₀⁻}^{τ_t⁻}]v. Each piece has
  row and column lengths ≤ C_αd₁ (by (b) and (e)), so ‖N₃‖ ≤ (C_αd₁/λ)‖v‖.

*(ii) High modes.* ‖P_high v‖ ≤ μ_*⁻¹‖N‖. With d₁ ≤ d₂ ≤ c₀′λ² and
d₁/λ ≤ c₀′λ₀:

  ‖P_high v‖ ≤ c₀′ μ_*⁻¹ [n₁₂λ₀² + C_αλ₀] ‖v‖,  n₁₂ := C_ℓ/2 + (β₀/λ + C_αc₀′λ₀)(1−δ_b)^{−1/2}.

*(iii) Low modes, by duality (no derivative of v is needed and no 1/λ is
lost on N₃).* For a unit φ ∈ span{e^{ikθ}: k ∈ S_low} put
w := Σ_{S_low}(φ̂_k/m_k)e^{ikθ}. Then ‖P_low v‖ = sup_φ |⟨N, w⟩|, and by the
multiplier bound and Cauchy–Schwarz:
- ‖w‖ ≤ π²/(16β₀²);
- ‖w‖_∞ ≤ (2π²/β₀²)σ_a;
- ‖w′‖_∞ ≤ (2π²/β₀²)σ_b.

Here σ_a² = Σ_{k≡2(4),|k|≥6}(k²−4)⁻² = (2ζ(2)−3)/128 = 0.0022646 and
σ_b² = Σ k²(k²−4)⁻² = 1/8 + 4σ_a² = 0.134058, so σ_a = 0.04759 and
σ_b = 0.36614.

For N₁ + N₂ use |⟨N₁+N₂, w⟩| ≤ ‖N₁+N₂‖·‖w‖. For N₃ use the adjoint:
⟨(A_t − A₀)v, w⟩ = ⟨v, (A_t^* − A₀^*)w⟩, where
A_t^*w(β) = (1/(2λ))∫_{(τ_t⁺)⁻¹β}^{(τ_t⁻)⁻¹β} w.

With p = (τ₀⁻)⁻¹β and s = (τ₀⁺)⁻¹β (so p − s = 2β₀) and a primitive W of w,

  2λ(A_t^* − A₀^*)w(β) = [W(p+δ⁻) − W(p)] − [W(s+δ⁺) − W(s)]
            = ∫₀¹ {δ⁻[w(p+τδ⁻) − w(s+τδ⁺)] + (δ⁻−δ⁺)w(s+τδ⁺)} dτ,

so |(A_t^* − A₀^*)w| ≤ (1/(2λ))[C_αd₁‖w′‖_∞(2β₀ + C_{αω}λd₂) + C_{αω}λd₂‖w‖_∞].

Since β₀ ≥ λ, this gives

  ‖P_low v‖ ≤ (d₂/λ²) K_low ‖v‖,
  K_low = (π²/16)n₁₂ + 2π²σ_bC_α + π²σ_bC_αC_{αω}c₀′λ₀² + π²σ_aC_{αω} = 17.22.

*(iv)* Hence ‖v‖ ≤ c₀′(K_low + 1.960)‖v‖ ≤ 0.499‖v‖, so v = 0. (Here 1.960
is μ_*⁻¹[n₁₂λ₀² + C_αλ₀] and C_{αω} = 9.0345.) ∎

**Why this is better than the blind reconstruction's Proposition C.** The
blind's Lemma R bounds ‖N‖ ≤ 6(d₂ + d₁/λ)‖v‖ on *all* modes and divides by
min m_k ≍ λ². This needs d₁ ≲ λ³, hence d₂ ≲ λ³d₅ by interpolation, hence C⁵.

Here the endpoint-motion term N₃ is only O(d₁/λ) against high-frequency
test functions, where m_k ≥ 0.53. Against the degenerate low modes, the test
function w is smooth at scale 1, so moving the endpoints by O(d₁) costs
O(d₁‖w′‖) and not O(d₁/λ·‖w‖). The net requirement is d₂ ≲ λ², which Prop A
supplies directly at C⁴.

Numerically (`code_C/numerics_C.txt`, N2), for a fixed v with modes
6, 8, 10, 14, the quantity ‖M⁻¹P_low N‖/‖v‖ behaves exactly like λ⁻²
(R·λ² → 5.5·10⁻⁴ while R·λ³ → 0 for λ = 0.3 … 0.025)
[numerical]. So the λ-power in Prop C′ is the true one.

**Proposition C (blind route, paper normalisation) [proved].** Under (N),
λ ≤ λ₀, d₂ ≤ c₀λ² and d₁ ≤ c₀λ³ with c₀ = **0.2424**, Φ_λ(1+v) ≡ const
implies v = 0.

*Proof.* ‖v‖ ≤ (π²/(16λ²))‖N‖, with all three bounds of (i). Then

  ‖v‖ ≤ (π²/16)c₀[C_ℓλ₀/2 + (β₀/λ + C_αc₀λ₀²)(1−δ_b)^{−1/2} + C_α]‖v‖ ≤ ½‖v‖. ∎

---

## 8. The theorems

### 8.1 Theorem C4 (m = 4) [proved]

**Theorem C4.**
- (a) *(normalised form)* Let K be origin-symmetric with h_K = 1 + v,
  v ∈ C⁴(T), v̂₀ = v̂_{±2} = 0, and ‖v‖_{C⁴} ≤ Γ₄ := **1.37·10⁻⁴**. If
  K^D = λK for some D ∈ (0,½) and λ ∈ (0, 0.4], then K = B.
- (b) *(GL(2) form)* Let γ₄ := **3.8·10⁻⁷**. If an origin-symmetric convex
  body K satisfies K^D = λK for some D ∈ (½ − 1/9, ½) and λ > 0, and
  ‖h_{AK} − 1‖_{C⁴} < γ₄ for some A ∈ GL(2), then K is an ellipse centred
  at the origin.

*Proof.*
- (a) By the paper's Proposition `prop:reform`, Φ_λ(K) ≡ c. Since
  Γ₄ ≤ η₀, Prop A gives d₂ ≤ 189.3λ²Γ₄ ≤ 0.0260λ² = c₀′λ². Prop C′ gives v = 0.
- (b) Let η := ‖h_{AK} − 1‖_{C⁴} < γ₄ ≤ 0.01. The paper's Lemma
  `lem:normalise` with M = 4 (constant C₄ ≤ 357.6 by §8.3) gives
  L′ = t e^Y AK with h_{L′} = 1 + f, (N), and ‖f‖_{C⁴} ≤ C₄η < 357.6·γ₄ ≤ Γ₄.
  Linear images preserve D and λ, since (TK)^D = T(K^D). Since
  (1−Γ₄)B ⊂ L′ ⊂ (1+Γ₄)B, the paper's Proposition `prop:limit`(b) gives
  λ ≤ π((1+Γ₄)/(1−Γ₄))²(½ − D) < π·1.0006/9 < 0.35 ≤ 0.4. By (a), L′ = B,
  so K = (te^YA)⁻¹B. ∎

Constants: Γ₄ = min{η₀, c₀′/C_A′} = 0.02604/189.21 = 1.376·10⁻⁴ and
γ₄ = Γ₄/C₄ = 3.848·10⁻⁷ (`code_C/constants_C.txt`). Everything in the chain
is explicit and absolute.

**Variant [proved].** With λ₀ = ½ (still within the multiplier lemma):
- C_A′ = 310.0, c₀′ = 0.0217, Γ₄ = 7.0·10⁻⁵;
- **ε = 0.152** (D ∈ (0.348, ½)), with γ₄ = 1.95·10⁻⁷
  (`code_C/constants_C_lam05.txt`).

**Remark (all D ∈ (D₁, ½)) [proved modulo the cited theorem, γ not
explicit].** For D in the compact interval [D₁, ½ − ε], the earlier
two-results paper (Theorem 1.1; Hausdorff closeness, no regularity) gives
rigidity with γ = γ(D₁). Combined with Theorem C4(b), as in the paper's
Corollary `cor:uniform`, the C⁴ statement holds on (D₁, ½) with
γ = γ(D₁) > 0.

**Remark (C^{3,1}) [sketch].** The proof uses v⁗ only through sup norms
inside integrals ((E3), (E4)) and the a.e. identity of Lemma I. With
v ∈ W^{4,∞} (= C^{3,1}) and ‖v‖_{C³} + Lip(v‴) ≤ Γ₄ the same chain runs
almost everywhere. This is only cosmetically weaker than C⁴. It does not
give C^{3,α} with α < 1; see §9.

### 8.2 Theorem C5 (m = 5): two independent closings [proved]

**Theorem C5.** Theorem C4(b) holds with C⁵ in place of C⁴, the same
ε = 1/9, and γ₅ = γ₄ = 3.8·10⁻⁷.

*First proof.* ‖·‖_{C⁴} ≤ ‖·‖_{C⁵}; apply Theorem C4(b). ∎

*Second proof (the blind route with explicit constants).* This uses Prop A
(variant d₂ ≤ C_Aλ²(d₄ + d₃²), C_A = 188.9), interpolation, and Prop C
instead of Prop C′.

Interpolation [proved]. For g ∈ C²(R) bounded, Taylor's formula at step H
and optimisation in H give Landau's inequality ‖g′‖ ≤ 2‖g‖^{1/2}‖g″‖^{1/2}.
Applying it twice to g = v″ gives
- ‖v‴‖ ≤ 4‖v″‖^{2/3}‖v⁽⁵⁾‖^{1/3};
- ‖v⁗‖ ≤ 4‖v″‖^{1/3}‖v⁽⁵⁾‖^{2/3}.

The sharp Kolmogorov constants (9/8)^{1/3} and 3^{1/3} could replace the 4s.
Hence, with d₂ ≤ d₅ and d₂ ≤ η₀:
- d₄ ≤ 9 d₂^{1/3}d₅^{2/3};
- d₃² ≤ 25 d₂^{4/3}d₅^{2/3} ≤ 25η₀ d₂^{1/3}d₅^{2/3}.

Prop A then gives d₂^{2/3} ≤ 9.25 C_A λ² d₅^{2/3}, i.e.
d₂ ≤ (9.25C_A)^{3/2}λ³d₅. If d₅ ≤ Γ₅ := c₀(9.25C_A)^{−3/2} = 3.31·10⁻⁶, then
d₂ ≤ c₀λ³ ≤ c₀λ² and d₁ ≤ d₂ ≤ c₀λ³, and Prop C gives v = 0.

The GL(2) form follows as in C4(b) with C₅ ≤ 1394 (§8.3):
γ₅′ = Γ₅/C₅ = 2.38·10⁻⁹. ∎

So m = 5 now has two closings. They share Proposition A, which is checked
three ways: the symbolic Ξ calculus, rigorous interval bounds, and sampling.

### 8.3 Explicit normalisation constants [proved]

The paper's Lemma `lem:normalise` leaves C_M non-explicit. Here are explicit
values for η ≤ 0.01; the paper's lemma has η ≤ 0.06.

Write e^Y with ‖Y‖ = ν ≤ 3η and Y's eigenvector at angle χ, and let
a = |e^Ye|. Then
- a² = 1 + w with w = (cosh2ν − 1) + sinh2ν cos(2θ − 2χ);
- ϑ′ = 1/a² (since det e^Y = 1).

On the strip |Im θ| ≤ s/2 we have |w| ≤ W := (cosh2ν − 1) + sinh2ν cosh s < 1.
Since Re√(1+w) ≥ √(1−W), this gives
|a − 1| ≤ W/(1+√(1−W)) and |ϑ′ − 1| ≤ W/(1−W). Cauchy's estimates (radius
s/2) then bound all derivatives of a − 1 and ϑ′ − 1. The same formulas with
s = 0 give the real-axis bounds.

Faà di Bruno with these bounds inserted in the incomplete Bell polynomials
gives ‖f₁∘ϑ‖_{C^M} ≤ β_M‖f₁‖_{C^M}, and Leibniz gives
‖a g‖_{C^M} ≤ L_M‖g‖_{C^M}. With t⁻¹ − 1 = mean(h_{e^YL} − 1), this yields
‖f‖_{C^M} ≤ [‖a−1‖_{C^M} + L_Mβ_Mη + m₀]/(1 − m₀), with
m₀ = ‖a−1‖_∞ + (1+‖a−1‖_∞)η. Each term divided by η is increasing in η, so
the value at η = 0.01 bounds all smaller η. Optimising over s:

  C₄ ≤ 357.6 (s = 2.65),  C₅ ≤ 1394 (s = 2.75),  C₉ ≤ 1.74·10⁸ (s = 2.80).

*By-product [proved].* The paper's Theorem `thm:local`(b) (m = 9,
ε = 1/25) holds with the explicit γ = min{0.06, 2·10⁻⁶/C₉} ≥ 1.15·10⁻¹⁴.

---

## 9. Where derivatives are lost; attempts at m = 3 and m = 2

### 9.1 Bookkeeping of the three routes

| route | expansion step | linear step | interpolation | m |
|---|---|---|---|---|
| paper (sign condition) | ∂_s²𝓔 involves r_f′, so Fourier bounds ∝ ‖f‖²_{C³} | inverts nothing; a sign condition plus ℓ^∞ bounds | ‖f‖_{C³} ≲ a^{1−4/M}Γ^{4/M}, closes iff M ≥ 8 | 9 (8) |
| blind (Prop A + Prop C) | d₂ ≲ λ²(d₄ + d₃²) | needs d₂ ≲ λ² **and d₁ ≲ λ³** (endpoint term N₃ costs d₁/λ on all modes) | d₂ ≲ λ³d₅ | 5 |
| this pass (Prop A + Prop C′) | d₂ ≲ λ²d₄ | needs d₂ ≲ λ² only (duality on degenerate modes) | none | **4** |

So the blind route lost one derivative in the linear step, not in the
expansion step. In the new chain the only derivative loss is in the
expansion step: (E3) and (E4) need r″, i.e. v⁗.

### 9.2 m = 3: what fails

**(a) The C³ versions of (E3) and (E4) are false [proved].**
Take v = A cos kθ, with k even and A → 0. By the paper's Lemma
`lem:multipliers`(c), the derivative at the disc of R_λ := Φ_λ − Φ₀ = λ²𝓔_λ
in direction cos kθ is (m_k − 1 − i^k)cos kθ. Hence
‖R_λ″‖ = A k²|m_k − 1 − i^k| + O(A²). Also d₃ = A(1+k+k²+k³).

Choose k even with kβ₀ ∈ [π − 2β₀, π]. Then m_k − 1 − i^k = −1 + O(β₀) if
i^k = 1, and = 1 + O(β₀) if i^k = −1. So

  lim_{A→0} ‖λ²𝓔″‖/(λ²d₃) = k²|m_k−1−i^k|/(λ²(1+k+k²+k³)) = (1+O(λ))/(λ²k) = (1+O(λ))/(πλ).

So no inequality ‖𝓔″‖ ≤ C d₃ with C independent of λ exists. The best
possible is ‖𝓔″‖ ≲ λ⁻¹d₃. The same computation with the linearisation of
Ψ₂ (multiplier −(1/6)[3 + i^k(k²−1)]) gives

  osc(𝓔−Ψ₂)/(λ²d₃) ≳ (|1 − π²/6|·2/π³)/λ ≈ 0.042/λ.

Exact multipliers, `code_C/numerics_C.txt` N3 [numerical]:
- sup_k ‖R″‖/(λ²d₃) = 1.53, 3.10, 6.28, 12.6, 25.4 for λ = 0.2, 0.1, 0.05,
  0.025, 0.0125 (i.e. ≈ 0.317/λ, argmax k ≈ 3.2/λ). The C⁴ ratio stays
  ≈ 0.16 (≤ C₃).
- sup_k osc E/(λ⁴d₃) ≈ 0.047/λ, while the C⁴ ratio stays ≈ 0.016 (≤ C₄).
- A nonlinear evaluation (λ = 0.05, k = 18, A = 10⁻⁶) reproduces the linear
  prediction to 10⁻³.

**(b) What the expansion chain gives at C³ [sketch].** The r″-term in
∂_θ²Ξ can be integrated by parts in β along the chord family, since
∂_uβ₊ = −1/(rS). This gains back one derivative at the cost of λ⁻¹, so
‖F″‖ = λ²‖𝓔″‖ ≲ λd₃. Similarly osc(𝓔−Ψ₂) ≲ λd₃, since Λ(θ,·) is even and
∂_uΛ needs only r′. Running Steps 1–4 of Prop A with these bounds gives

  d₂ ≲ λ d₃  (at C³),

which is sharp for v at frequencies |k| ≍ 1/λ, by (a).

**(c) The linear step cannot absorb this [proved for the stated
inequality; the scaling is numerical].** Prop C′ needs d₂ ≤ c₀′λ². Its
λ-power matches the size of the degenerate multipliers, m_k ≍ λ²k² on
S_low. N2 shows R(λ) := ‖M⁻¹P_low N‖/‖v‖ ∝ λ⁻² for fixed v. So with
d₂ ≍ λd₃ the low-mode bound reads ‖P_low v‖ ≲ (d₃/λ)‖v‖, which is useless.

The high-mode half of Prop C′ *does* survive at C³: by (b),
d₁/λ ≤ d₂/λ ≲ d₃, so ‖P_high v‖ ≲ d₃‖v‖ [sketch].

**Precise obstruction at m = 3.** The scheme is exactly one power of λ
short, and the deficit is carried by the frequency band |k| ≍ 1/λ.

Consider v_h at |k| ≍ 1/λ with amplitude ≍ γλ³ (so d₃ ≍ γ and d₂ ≍ γλ).
It is compatible with every inequality available at C³ ((b) and the high
half of Prop C′). The low-mode bound |⟨N,w⟩| ≲ d₂‖w‖_{W^{1,∞}}‖v‖ cannot
exclude it, because it charges the high band at the low-mode rate.
Heuristically, the high-high→low interaction in N has size ≍ γ²λ⁴. After
division by m_k ≍ λ², this forces a low part ≍ γ²λ², small enough for
Prop C′. So nothing suggests such solutions exist.

**Missing estimate [conjecture].** Write N = N(v_<,v_<) + 2N(v_<,v_>) + N(v_>,v_>)
with the cut at |k| = c/λ. The missing estimate is a two-scale
(paradifferential) version of Prop C′:

  |⟨N, w⟩| ≤ C(‖v_<‖_{C²} + λ d₃)·‖w‖_{W^{1,∞}}·‖v‖  for w ∈ span S_low,

together with a low-frequency version of Prop A, ‖v_<‖_{C²} ≲ λ²d₃.
Equivalently, the λ⁻¹ loss of (b) should occur only in the high band. With
these two estimates the m = 3 theorem would follow by the argument of §8.1.
I could not prove either estimate within this pass [failed].

Hölder spaces do not help: with C^{3,α}, components at |k| ≍ 1/λ have
amplitude ≲ γλ^{3+α}, and the argument of (b) yields d₂ ≲ γλ^{1+α}. That is
short of λ² for every α < 1. This is why §8.1 reaches C^{3,1} but not C^{3,α}
[sketch].

### 9.3 m = 2 (the paper's Problem `prob:m2`) [failed; heuristic obstruction]

At C², F = c − λ²𝓔 still holds with ‖𝓔‖ ≤ Ξ₀h₊³/6, since Ξ needs only r.
So K is O(λ²)-close to the Radon class in the sense ‖Φ₀(K) − c‖ = O(λ²). But
no derivative of F is controlled, so Lemma I (which needs F″) and Step 1 of
Prop A (which needs osc(𝓔−Ψ₂) = o(1)) are unavailable.

Heuristic obstruction. Take v_h at |k| ≍ 1/λ with amplitude γλ², so d₂ ≍ γ,
d₁/λ ≍ γ, and ‖N_low‖ ≍ γ²λ². The forced low response is then ≍ γ², which is
not ≲ λ². So no perturbation argument around the disc that is uniform in λ
can close at C² without new structural input. Possible inputs are a
quantitative C² rigidity of the Radon class at order λ², or a non-local
identity replacing Lemma I that uses only F. Problem `prob:m2` remains open.

---

## 10. Numerical and computer-assisted files (`code_C/`)

| script | output | content | role |
|---|---|---|---|
| `lemmaI_symbolic.py` | `lemmaI_symbolic.txt` | sympy proof of Lemma I (five identities, all True) | proof |
| `constants_C.py` | `constants_C.txt`, `constants_C_lam05.txt` | rigorous interval bounds Ξ₀, c₉, c₁₀, c₁₁; C₂, C₃, C₄; Lemma D/S; Prop A; Prop C′/C; Γ₄, Γ₅; normalisation C₄, C₅, C₉; final γ | proof (computer-assisted) |
| `xi_fd_check.py` | `xi_fd_check.txt` | finite differences with step halving: the Ξ_θ, Ξ_θθ, Ξ_uu formulas are exact (errors ∝ step²) | check |
| `xi_sampling_check.py` | `xi_sampling_check.txt` | 2·10⁵ random samples below the interval constants | check |
| `numerics_C.py` | `numerics_C.txt` | N1 Lemma I on a non-Radon body (3·10⁻¹⁰); N2 Prop C′ λ-scaling (R ∝ λ⁻²); N3 C³ failure of (E3)/(E4) (∝ 1/λ) | evidence |

All runs used `nice -n 10`, `timeout 600` and at most 2 cores. Each runs
in under 10 s.

---

## 11. Cross-check against `blind_reconstruction_B.md` and `constructor_B.md`

- **Lemma I.** This is the blind's Lemma I, with the same e₁. I confirmed it
  symbolically, and also checked det(y′,y″) = F²r(1+e₁)/h³. New: the polar
  form q∘ψ = g⁶/(g²+2g′²−gg″).
- **Lemma D.** The paper's Remark `rem:defect` agrees with my re-derivation.
  C_* = 0.607 under (SA); the blind has ≤ 0.75 and constructor B 1415.2,
  under their weaker standing assumptions. Consistent.
- **Lemma S.** The blind has 12 (polar isotropic normalisation P_{±2}(h⁻⁴) = 0,
  with a leakage term ‖P_{±2}v‖ ≤ 4.7d₀‖v‖); here 7.83 in the paper's
  normalisation (N), with no leakage. So the remark in the paper's
  `rem:m5` that the m = 5 route needs "a normalisation slightly different
  from that of Lemma `lem:normalise`" is not necessary: (N) works.
- **Lemma E / Lemma G(b).** The blind's constants (C_E, the jet argument) are
  not explicit. Lemma X and (E2)–(E4) replace them with rigorous
  interval-arithmetic constants. Only the C⁴ parts are needed.
- **Prop A.** Same chain as the blind's. Constants: C_A = 188.9 (d₄ + d₃²
  form) and C_A′ = 189.3 (d₄ form).
- **Prop C.** The blind needs d₂ ≤ λ²/30 and d₁ ≤ λ³/30; here
  c₀ = 0.2424 (paper normalisation, explicit geometry). The blind's
  Lemma R (‖N‖ ≤ 6(d₂ + d₁/λ)‖v‖) is consistent with (i) of Prop C′
  (C_ℓ/2 = 1.63, β₀/λ ≤ 1.03, C_α = 1.54).
- **Range of D.** The blind has ε = 1/25 (and ε ≤ 1/9 directly); here
  ε = 1/9 with λ₀ = 0.4, or ε = 0.152 with λ₀ = ½.
- **Constructor B.** Its route (sign condition 𝓖 = 𝓔∘ψ − 𝓔 ≥ 0, ℓ^∞
  Fourier bounds ∝ ‖f‖²_{C³}) is independent of Props A and C′. Its loss is
  in the Fourier/interpolation step (§9.1). §8.3 makes its γ explicit.
- **Discrepancy found and fixed in this pass.** The first version of my
  Prop C′ bound for N₂ omitted the Schur-test factor (1−δ_b)^{−1/2} (column
  lengths of the averaging kernel). It is now included; c₀′ is unchanged at
  four digits.

---

## 12. Claims ledger

| # | claim | label | where |
|---|---|---|---|
| 1 | N123 still open; nothing newer than 2026-12-06 settles it; survey unavailable | [numerical/bibliographic] | §1 |
| 2 | Lemma I: q·(q∘ψ) = F⁴/(1+e₁), 1+e₁ > 0; polar form q∘ψ = g⁶/(g²+2g′²−gg″) | [proved] (symbolic + hand) | §2 |
| 3 | Lemma I residual 3·10⁻¹⁰ on a non-Radon body | [numerical] | §2, N1 |
| 4 | (B1) elementary chord bounds under (SA) | [proved] | §3 |
| 5 | Lemma D with C_* = 0.607 under (SA) | [proved] | §4 |
| 6 | Lemma S with C_S = 7.83 in the paper normalisation | [proved] | §4 |
| 7 | Lemma X: Ξ₀ = 1.3392, c₉ = 3.3953, c₁₀ = 5.5006, c₁₁ = 100.861 | [proved] (interval arithmetic) | §5 |
| 8 | (E2) C₂ = 1.2661, (E3) C₃ = 2.3935, (E4) C₄ = 2.5690 | [proved] | §5 |
| 9 | Prop A: d₂ ≤ 189.3λ²d₄ (and ≤ 188.9λ²(d₄+d₃²)) | [proved] | §6 |
| 10 | Lemma L (variation formula) | [proved] | §7 |
| 11 | Lemma R′ (a)–(e) with C_ℓ, C_α, C_w, C_{αω} | [proved] | §7 |
| 12 | **Prop C′: d₂ ≤ 0.0260λ² ⟹ v = 0 (no condition on d₁/λ³)** | [proved] (new) | §7 |
| 13 | Prop C′ λ-power is the true one (R ∝ λ⁻²) | [numerical] | §7, N2 |
| 14 | Prop C (blind form) with c₀ = 0.2424 | [proved] | §7 |
| 15 | **Theorem C4(a): normalised, ‖v‖_{C⁴} ≤ 1.37·10⁻⁴, λ ≤ 0.4 ⟹ K = B** | [proved] | §8.1 |
| 16 | **Theorem C4(b): GL(2) form, D ∈ (½−1/9, ½), γ₄ = 3.8·10⁻⁷** | [proved] | §8.1 |
| 17 | Variant: ε = 0.152, γ₄ = 1.95·10⁻⁷ | [proved] | §8.1 |
| 18 | C⁴ statement on (D₁, ½) with γ(D₁) | [proved modulo the earlier two-results paper; γ not explicit] | §8.1 |
| 19 | C^{3,1} (W^{4,∞}) version | [sketch] | §8.1 |
| 20 | Theorem C5 (m = 5), γ₅ = 3.8·10⁻⁷; second closing via Prop A + Landau interpolation (constants 4) + Prop C, γ₅′ = 2.38·10⁻⁹ | [proved] | §8.2 |
| 21 | Explicit normalisation constants C₄ ≤ 357.6, C₅ ≤ 1394, C₉ ≤ 1.74·10⁸ (η ≤ 0.01) | [proved] | §8.3 |
| 22 | Paper's m = 9 theorem with explicit γ ≥ 1.15·10⁻¹⁴ | [proved] | §8.3 |
| 23 | C³ versions of (E3)/(E4) false: ratios ≳ 1/(πλ) and ≈ 0.042/λ | [proved] (asymptotic via exact linearisation) + [numerical] | §9.2(a) |
| 24 | Expansion chain at C³ gives only d₂ ≲ λd₃ | [sketch] | §9.2(b) |
| 25 | High-mode half of Prop C′ survives at C³ | [sketch] | §9.2(c) |
| 26 | m = 3 via two-scale Prop C′ plus low-frequency Prop A | [conjecture]; proof attempt [failed] | §9.2 |
| 27 | C^{3,α}, α < 1, not reachable by this scheme | [sketch] | §9.2 |
| 28 | m = 2: perturbative closing uniform in λ impossible without new structure (forced low response ≍ γ²) | [conjecture/heuristic]; attempt [failed] | §9.3 |
