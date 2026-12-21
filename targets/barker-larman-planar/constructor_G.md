STATUS (2026-12-21 02:22 PT, final): PARTIAL — (H_F) is neither proved nor refuted. Proved:
- G0: F3's strip-defect gap, repaired (s₀ = 0.024, ε₀ = 10⁻⁸¹);
- step-1 analysis G1–G4;
- G8 and G10;
- G9: Newton with sub-exponential losses;
- G11: Lemma M + (Fin) ⇒ exact counterexample;
- G13: M is necessary, so M ⟺ (H_F) on the iterate set, given (Fin).

The precise obstruction is Lemma M, uniform weighted Galerkin stabilisation above frequency 1000, i.e. the high-frequency part of
(H_F). The main unexcluded risk is a Stokes-type effect at the parabolic 4-cycle, at frequencies ~10⁵–10⁶ (R, §5.4). Numerically,
(H_F) holds at ρ̄ and at nearby bodies in a weighted-ℓ² analytic scale (G7, G12). Exact counterexample NOT proved.

# Constructor G (continuation run) — hypothesis (H_F) for N116 (planar Barker–Larman)

Curated by Paata Ivanisvili

Tags: [proved] / [computer-assisted, rigorous] / [conditional on X] / [numerical] / [failed]. [heuristic] marks evidence-only
reasoning that is not claimed, as in constructor E.
Notation: as in `constructor_E.md` (𝒢, I₀ = [0, π/2], χ = R⁻¹σ, ψ = σR⁻¹, τ = ψχ = σ², 𝒜_φG = G − G∘φ, S^φ orbit sums,
Fatou time t of χ, drift a(t)) and `constructor_F.md` (Theorem F1, Lemma F2, hypothesis (H_F), Theorem F3).
Code: `code_G/` (commands stated with each claim).

## Claims ledger (current)

| # | claim | tag | depends on |
|---|---|---|---|
| G0 | F3 uses the real-line defect as the strip-norm ε₀; repaired by three lines: F3 holds with s₀ = 0.024, ε₀ = 10⁻⁸¹ | [proved] | certificate (AUDIT); phase-2 Lemma 2 (D bounded by 4.53 on the strip of half-width 0.2) |
| G1 | DF(u)h = f ⟺ 𝒜_ψH − F₀ is R-even; equivalently the two-orbit-sum problem (P) for one π/2-periodic unknown E, with no end conditions | [proved] | E1, Lemma 1.2 of E |
| G2 | one-map cohomological equation for a north–south map, analytic, multiplicative width loss, bound C s⁻¹; constants uniform over maps C¹-close on thin strips | [proved] | — |
| G3 | (H_F) at u ⟺ (P) solvable with polynomial bounds and multiplicative loss (uniformly over the iterates) | [proved] | G1, G2, E4″ |
| G4 | distributional annihilator of DF(u) is span{δ₀ − δ_{π/2}} ⟂ W; so DF(u)(C^∞) is dense in W (C^∞ topology) | [proved] | needs τ ≠ id near 0 (true at ρ̄: c₂ ≠ 0, G5) |
| G5 | dynamics of σ at ρ̄: rotation number 1/4, one periodic orbit (a parabolic 4-cycle), λ = 0.79669…, c₂ = −0.03054…, d₂ = −0.03834… | [numerical] | `code_G/dynamics_G.py` |
| G6 | no analytic-functional (hyperfunction) annihilator | open (heuristic yes) | — |
| G7 | at ρ̄, DF has a right inverse W ∩ ℓ²_s → ℓ²_{s/γ} (weighted analytic scale) of norm ≈ 4.4–7.1, s ∈ [0, 0.04], γ ∈ [1.2, 3]; Galerkin constants flat in the truncation, Galerkin solutions converge | [numerical] | `code_G/weighted_inverse_G.py` |
| G8 | Galerkin principle: uniform approximate-Galerkin bounds at a body ⇒ (H_F) at that body (linear L, same constant) | [proved] | phase 2 Prop 7 (matrix of DF) |
| G9 | Newton (F1) still closes with right-inverse bounds C₁s^{−k}e^{C₃s^{−β}}, β < log 2/log(γ₁γ₂), L nonlinear allowed; the G0 defect suffices for moderate C₃ | [proved] | F1's setting |
| G10 | finite sections are stable: Galerkin bounds at ρ̄ transfer to every iterate for truncations Mt with s·Mt + 2 log Mt ≤ 90 | [proved] | Prop 7, §2.3 Remark (b) |
| G11 | M + (Fin) ⇒ (H_F) on the iterate set ⇒ exact counterexample (via F3 with G0), provided the resulting constants meet (C1)–(C2) of F1 (or of G9) | [proved, conditional on M and (Fin)] | G0, G3, G8, G10, F1, F2 |
| G12 | the weighted Galerkin constants are flat in the truncation and stable across bodies: ρ̄ + 10⁻³(cos 4φ + cos 8φ), δ = 0.12, δ = 0.2 (at δ = 0.2 up to 8× the threshold of E's open regime); C·δ ≈ 0.40–0.41 (s = 0.02) and ≈ 0.35 (s = 0.04) at all three δ | [numerical] | `weighted_inverse_G.py … conv` |
| G13 | M is also necessary: (H_F) on the iterate set ⇒ M. So, given (Fin), M ⟺ (H_F) on the iterate set | [proved] (modulo the non-stationary-phase bound of G10 step 4) | G8, G10 |
| M | uniform Galerkin stabilisation above N₀ = 1000, over the iterate set | **open (missing lemma)** | — |
| R | Stokes-type (Écalle–Voronin) effects at the parabolic 4-cycle would act at frequencies ≈ 2π/(|d₂|s²) ≈ 3·10⁵ (s = 0.024) and cost ≈ e^{164/s}; this is beyond the numerics, beyond G10, and beyond what G9 tolerates | [heuristic] (risk, not excluded; no claim) | G5 |
| (Fin) | σ₂ of the weighted level-1000 Galerkin matrix at ρ̄ bounded below for s ∈ (0, 0.024] | [numerical] (σ₂ ∈ [0.131, 0.153]); rigorous version not done | `weighted_inverse_G.py … fin` |

## 0. Log

- 00:54 PT: start. Read `targets/ROLES.md`, `NOTE.md`, `AUDIT.md` (incl. the coordinator note on constructor F), `constructor_F.md`,
  `constructor_E.md`, `constructor_A_phase2.md` §§0–5, `code_E/dynamics_E.py` and `code_E/dynamics_E.txt`, the sheet
  `problems/N116-*/problem.tex`.
- 01:12 PT: first save (readings, plan, G0).
- 01:32 PT: step-1 feasibility analysis (§2): G1–G6, dynamics data (`code_G/dynamics_G.py`, output `code_G/dynamics_G.txt`).
- 01:53 PT: §3.0, weighted-ℓ² Galerkin tests of (H_F) at ρ̄ (G7) and the Galerkin principle (G8). An over-constrained variant of the
  test (rows imposed above the unknown cutoff) first suggested failure; the diagnostics show that this was an artefact.
- 02:02 PT: §3.1 (no Neumann series; G10 finite-section stability) and §3.2 (Lemma M, Theorem G11).
- 02:05 PT: §4, Theorem G9 (sub-exponential losses), with the arithmetic of its conditions for the G0 data.
- 02:19 PT: G12 (uniformity numerics: perturbed ρ̄, δ = 0.12, δ = 0.2; output `code_G/weighted_inverse_unif_G.txt`); §5 (Step 4: M
  is necessary, G13; evidence for and against; Stokes-scale risk R) and §6 (sheet). Corrections from a self-audit: G10's entry count
  ((Mt + 2)² entries, so a factor 2 in its bound; the stated range is unchanged), and the frequency-ratio range in G10 step 4 is
  [λ₋, λ₊] = [0.7962, 1.2560], not [λ, 1/λ] (only λ₋ > 0, λ₊ < 2 is used).
- 02:22 PT: self-audit fix in G2 (the forward-sum domain now excludes only D(p₋, r/2), so it overlaps the backward-sum disc; constants
  unchanged up to a factor 2); two markdown tables repaired; final STATUS.

## 1. Readings (what is imported, and its status)

- Certified body ρ̄ (M256, δ = 0.08) [computer-assisted, rigorous; verified in AUDIT.md]: sup over **real** θ of |ℓ_K − ℓ_{R_{π/2}K}|
  ≤ 2.73·10⁻⁹¹; on the complex strip |Im θ| ≤ 0.2 the defect is only known to be bounded (phase 2, Lemma 2: |D| ≤ 4 sup|E| ≤ 4.53).
- Theorem F1 [proved in constructor_F, unaudited]: true Newton in an analytic scale with multiplicative width loss closes, given
  (H1) and (H2) = exact right inverses at every iterate. ε₀ in F1 is the defect in the **strip norm** |F(x̄)|_{s₀/γ₂}.
  The linearity of L(x) is never used in the proof of F1; a bounded (possibly nonlinear) right inverse suffices.
- Lemma F2 [proved in constructor_F, unaudited]: holomorphy of F near ρ̄ on strips of width ≤ 0.25 and (H1) with k = 2.
- Constructor E [proved, unaudited]: 𝒢-class, arc form E2, drift reduction (D), end-jet Lemma E4′ (C^∞ category), E4″ (x-symmetric
  solutions are automatically tangent to 𝒢), annihilator E5 (finite measures).

**G0 (a gap in Theorem F3 as written, and its repair)** [proved; elementary]. F3 applies F1 with ε₀ = 2.44·10⁻⁹⁰ and s₀ = 0.25, γ₂ = 1.2,
i.e. it uses |F(ρ̄)| ≤ 2.44·10⁻⁹⁰ on the complex strip |Im θ| < 0.208. The certificate gives this bound only on the real line. The repair:
D := ℓ_K − ℓ_{RK} = 2F(ρ̄) is holomorphic, π-periodic and bounded on the closed strip {|Im θ| ≤ 0.2} (phase 2, Lemma 2, verified:
|D| ≤ 4·1.1304 < 4.53), so by Hadamard's three-lines theorem (applied on {0 ≤ Im θ ≤ 0.2} and on its mirror image)
|D(x + iy)| ≤ (2.73·10⁻⁹¹)^{1−|y|/0.2}·4.53^{|y|/0.2}. At |y| ≤ 0.02 this is ≤ 3.7·10⁻⁸², so |F(ρ̄)| ≤ 1.9·10⁻⁸² on |Im θ| ≤ 0.02.
ρ̄ itself is not exactly in 𝒢 (ρ̄(π/4) − √2 = −3.05·10⁻⁹¹, G5); x̄ := ρ̄ + 3.05·10⁻⁹¹ (shift of c₀) is in 𝒢, and by the Cauchy estimate
from Lemma F2(a), |F(x̄) − F(ρ̄)|_{0.02} ≤ 2M·3.1·10⁻⁹¹/(2c₀·0.024) < 10⁻⁸⁴. So F3 holds with s₀ := 0.024 (s₀/γ₂ = 0.02), x̄ as above and
ε₀ := 10⁻⁸¹ in place of (0.25, 2.44·10⁻⁹⁰): with C₁ ≤ 10¹⁵, γ₁ ≤ 10 (q ≥ 1/12), k = 2, C₂ = 1.25·10⁶,
η₀ = C₂C₁²γ₂^{2k}q^{−4k}s₀^{−3k}ε₀ ≤ 1.25·10⁶·10³⁰·2.08·4.3·10⁸·5.3·10⁹·10⁻⁸¹ < 10⁻²⁶ ≤ 1/2 (C1), and
D₀ = C₁γ₂^k s₀^{−k}ε₀ ≤ 10¹⁵·1.44·1737·10⁻⁸¹ < 3·10⁻⁶³ ≤ min(c₀s₀q, ϱ′/2) = min(2·10⁻⁶, 5·10⁻⁶¹) (C2). (H_F) is then needed only for
s ∈ (0, 0.024]. Nothing else in F3 changes.
[numerical, for orientation only: the actual strip defect is much smaller than the three-lines bound — max over 21 sample points of
|D(x + iy)| is 1.7·10⁻⁸⁴, 2.9·10⁻⁷⁷, 1.0·10⁻⁶² at y = 0.05, 0.1, 0.2 (`code_G/dynamics_G.py`, 110 digits), i.e. |D| ≈ 10^{−91+145|y|}.]

## 2. Step 1: feasibility at ρ̄

### 2.1 Dynamics of σ at ρ̄ (G5) [numerical]

Command: `cd code_G && nice -n 10 python3 -u dynamics_G.py > dynamics_G.txt` (mpmath; 120 digits for the 𝒢-data, 40 digits for
derivatives, 25 digits for the grid; about 1 minute). Output:

| quantity | value |
|---|---|
| ρ̄(π/4) − √2 | −3.05·10⁻⁹¹ |
| σ̂(0) − π/2, σ̂(π/2) − π | −3.87·10⁻⁹¹, −4.86·10⁻⁹¹ |
| F(ρ̄)(0) = r(0) − r(π/2) | 9.9·10⁻⁹² |
| λ = χ′(0) = ψ′(π/2) = σ′(0) | 0.79669041291905243516 |
| 1/λ = χ′(π/2) = ψ′(0) = σ′(π/2) | 1.25519271197958396 (product − 1 = −1·10⁻⁴¹, i.e. zero to working precision; E3) |
| τ at 0: τ′(0) − 1, c₂ = τ″(0)/2, c₃ | 0 (to 40 digits), −0.0305443915388332, 9.33·10⁻⁴ |
| τ at π/2: τ′ − 1, d₂ = τ″(π/2)/2, d₃ | 0, −0.0383390976513943, 1.47·10⁻³ |
| χ″(0)/2, ψ″(0)/2 | −0.0121672, −0.0240615 |
| grid of 799 interior points of I₀ | max(χ − id) = −4.0·10⁻⁴ < 0, min(ψ − id) = 4.0·10⁻⁴ > 0, max(τ − id) = −1.2·10⁻⁷ < 0 |

Reading (with E3 and Lemma 1.2 of E, which are exact on 𝒢):
- On ℝ/2πℤ, σ is an analytic circle diffeomorphism with rotation number **1/4** and the 4-cycle 0 → π/2 → π → 3π/2 → 0.
  Its multipliers along the cycle are σ′ = λ, 1/λ, λ, 1/λ, so (σ⁴)′ = 1 at each point: the cycle is **parabolic**.
  Near 0, σ² = π + τ and σ⁴ − 2π = τ² = id + 2c₂x² + O(x³) with c₂ ≠ 0: multiplicity two (one attracting and one repelling direction).
- Since τ < id on (0, π/2) (grid; E's tables give the same at δ = 0.08, 0.12, 0.2, 0.25), σ⁴ − 2π has no other fixed points, so
  **the 4-cycle is the only periodic orbit of σ** (a circle diffeomorphism with rational rotation number has all periodic orbits of the
  same period). Every orbit is asymptotic to it, from one side.
- The factor maps on the arc are hyperbolic: χ is north–south on ℝ/πℤ (attractor 0 with multiplier λ, repeller π/2 with 1/λ), ψ the
  reverse; τ = ψχ is parabolic at both ends and moves every interior point of I₀ towards 0.
- Koenigs–Poincaré: in dimension one a fixed point with multiplier λ ∉ {0} ∪ S¹ is analytically linearisable; there are no resonances
  to check (λ^k = λ only for k = 1). The parabolic germs of τ are not linearisable; their formal invariant is c₂ ≠ 0 (and the résidu
  itératif), their analytic moduli are Écalle–Voronin data. They do not enter G1–G4. They are the main heuristic risk for the analytic
  problem: §5.4(b) estimates the frequency scale at which they could act.
- ρ̄ lies within ~10⁻⁹⁰ of 𝒢, as it must: off 𝒢, F(·)(0) moves at first order with coefficient (λ − 1) ≠ 0 (E4″).

These numbers are not interval enclosures. Only qualitative facts are used below: χ is north–south, τ ≠ id near 0 (c₂ ≠ 0).

### 2.2 The exact reformulation (G1) [proved]

Let u ∈ 𝒢 with C¹ boundary, h ∈ C(ℝ/πℤ) with mean m and a primitive H (so H(x + π) = H(x) + πm), f ∈ W, and F₀ the R-odd primitive
of f (odd, F₀(0) = F₀(π/2) = 0; E §2). Let ψ̂(x) := σ̂(x − π/2) (so σ̂ = ψ̂∘R, ψ̂(x + π) = ψ̂(x) + π, ψ̂(0) = 0, ψ̂(π/2) = π/2).

**Proposition G1.**
(i) DF(u)h = f ⟺ E := 𝒜_ψH − F₀ = H − H∘ψ̂ − F₀ is R-even (π/2-periodic). Automatically E(0) = 0.
(ii) Assume in addition that χ has no fixed point in (0, π/2) and λ = χ′(0) < 1. Given a π/2-periodic C^k (resp. real-analytic)
function E with E(0) = 0, there is a C^k (resp. real-analytic) quasi-periodic H with 𝒜_ψH = F₀ + E iff for some constants c₁, c₂:

  (P1) S^ψ(F₀ + E) ≡ c₁ on (0, π/2),  (P2) S^χ(E − F₀) ≡ c₂ on (0, π/2).

Then πm = c₂ − c₁, and h = H′ solves DF(u)h = f. (For C^k the hypothesis on E is C^{k+1}, as in E3′; analytic: Lemma G2.)

So the whole linear problem is: **find one π/2-periodic function E, vanishing at 0, whose ψ-orbit sums equal −S^ψF₀ and whose
χ-orbit sums equal S^χF₀, up to constants.** There are no matching conditions: E is a function on the circle ℝ/(π/2)ℤ, so its jets
at π/2 and at 0 agree by definition, and the orbit sums are conditions on the open arc only.

*Proof.* (i) By E1, DF(u)h = (Π_odd(H + H∘σ̂))′. Put G := H∘ψ̂; then H∘σ̂ = G∘R and G∘R² = G + πm, so
Π_odd(G∘R) = ½(G∘R − G∘R²) = −Π_odd G − πm/2. Hence Π_odd(H + H∘σ̂) = Π_odd(𝒜_ψH) − πm/2 and DF(u)h = (Π_odd 𝒜_ψH)′.
𝒜_ψH is π-periodic (H(x + π) − H(ψ̂x + π) = H(x) − H(ψ̂x)), so Π_odd 𝒜_ψH is R-odd. Thus DF(u)h = f iff Π_odd 𝒜_ψH − F₀ is a
constant; an R-odd constant is 0; and Π_odd(𝒜_ψH − F₀) = 0 means 𝒜_ψH − F₀ is R-even. E(0) = H(0) − H(ψ̂(0)) − F₀(0) = 0.
(ii) G := F₀ + E is π-periodic and vanishes at the fixed points 0, π/2 of ψ (F₀(π/2) = 0, E(π/2) = E(0) = 0). On ℝ/πℤ, ψ is
north–south with repeller 0 and attractor π/2 (ψ = RχR). By E3′ (resp. Lemma G2), 𝒜_ψH = G has a solution H on each of the two open
arcs, smooth (analytic) across the attractor π/2, iff S^ψG is constant on each arc; the solution is then smooth (analytic) up to the
repeller from each side, with a jump equal to the difference of the two constants, which is exactly the quasi-periodicity πm. On
J₁ = (0, π/2) the condition is (P1). On J₂ = R(J₁) we have ψ∘R = R∘χ on I₀, so S^ψG(x + π/2) = S^χ(G∘R)(x) and G∘R = E − F₀: this is (P2).
Telescoping (E3′) gives c₁ = H(0) − H(π/2) and c₂ = H(π) − H(π/2), so πm = c₂ − c₁. Then (i) gives DF(u)h = f. ∎

*Relation to E.* With H₀ := H|_{I₀}, (P1) is automatic for E₀ := 𝒜_ψH₀ − F₀, and (P2) becomes E's drift equation (D). In that
parametrisation the periodicity of E is a condition on H₀ — the germ (or jet) of H₀ at π/2 must be the solution of a hyperbolic
equation determined by the germ of H₀ at 0 — and this is E's jet relation (Lemma E4′). Constructor E's end-jet conditions are therefore
not constraints on the data f: they are the price of parametrising E by H₀. In the analytic category this matters: a Borel correction
supported near π/2 (E4′) does not exist, so one should solve for E directly.

*Symmetrisation and tangency.* If h solves DF(u)h = f with f ∈ W, so does 𝔰h := ((h∘σ)σ′)∘ι (the infinitesimal reflection in the
x-axis; F(ιK) = F(K)∘ι and f is even), and ½(h + 𝔰h) is x-symmetric; by E4″ it lies in T𝒢 because f(0) = 0. In analytic norms 𝔰 costs
one composition with σ (multiplicative width loss sup|σ′| on the strip). The change of variables h ↔ ρ̇ is h(θ) = M(θ)ρ̇(a(θ)) with
M analytic and non-vanishing (implicit differentiation of ρ(a)cos(a − θ) = 1), again one composition. So it suffices to solve with
arbitrary h and E.

### 2.3 One map, analytic (G2) [proved; standard]

**Lemma G2.** Let ψ̄ be a real-analytic north–south diffeomorphism of T = ℝ/πℤ (attractor p₊, repeller p₋, no other fixed points),
holomorphic on a strip S_{s̄}. There are r, s₁ > 0, θ < 1, N₀ ∈ ℕ, Λ ≥ 1, C and κ > 0 (depending on ψ̄) such that the following holds
for every 0 < s ≤ s₁ and every ψ holomorphic on S_s, real on ℝ, with the same fixed points and sup_{S_s}|ψ′ − ψ̄′| ≤ κ, sup_{S_s}|ψ − ψ̄| ≤ κs:
if G is holomorphic and bounded on S_s, real on ℝ, G(p±) = 0, and S^ψG is constant on each arc of T \ {p±}, then there is a quasi-periodic
H, holomorphic on S_{s/γ} with γ := 2Λ^{N₀}, with H − H∘ψ = G and sup_{S_{s/γ}}|H| ≤ C s⁻¹ sup_{S_s}|G|.

*Proof.*
1. *Constants.* Choose r ≤ s̄/4 with |ψ̄′| ≤ θ₀ < 1 on D(p₊, 2r) and |(ψ̄⁻¹)′| ≤ θ₀ on D(p₋, 2r); put θ := (1 + θ₀)/2 and κ so small
   that |ψ′| ≤ θ on D(p₊, 2r) ∩ S_s and |(ψ⁻¹)′| ≤ θ on D(p₋, 2r) ∩ S_s for every admissible ψ. Let Λ := 1 + sup_{S_{s̄/2}}|ψ̄′|.
   On the compact set K := T \ (D(p₋, r/2) ∪ D(p₊, r)) of the real circle, ψ̄ⁿ → p₊ uniformly (monotone convergence on each arc and Dini);
   choose N₀ with |ψ̄ⁿ(x) − p₊| ≤ r/4 for x ∈ K, n ≥ N₀, and shrink κ so that the same holds with r/2 for every admissible ψ (finitely
   many iterates). Put s₁ := r/4.
2. *Imaginary parts.* As ψ is real on ℝ, |Im ψ(z)| = |Im(ψ(z) − ψ(Re z))| ≤ |ψ(z) − ψ(Re z)| ≤ sup|ψ′|·|Im z| (integrate along the
   vertical segment). So for Re z ∈ K and |Im z| < s/γ, the points ψⁿz (n ≤ N₀) lie in S_{Λⁿs/γ} ⊂ S_{s/2}, and
   |ψ^{N₀}z − p₊| ≤ Λ^{N₀}|Im z| + r/2 < r.
3. *Near the attractor.* For w ∈ D(p₊, 2r) ∩ S_{s/2}: |ψw − p₊| ≤ θ|w − p₊| (segment [p₊, w]) and |Im ψw| ≤ θ|Im w| (vertical
   segment from Re w to w, which lies in D(p₊, 2r)). So ψⁿw ∈ D(p₊, 2θⁿr) ∩ S_{s/2}. By Cauchy on discs of radius s/2 and G(p₊) = 0:
   |G(w)| ≤ (2/s)·|w − p₊|·sup_{S_s}|G|.
4. *Forward sum.* Let Ω₊ := {|Im z| < s/γ, Re z ∉ D(p₋, r/2)}. If Re z ∈ K, then ψ^{N₀}z ∈ D(p₊, r) by step 2. If Re z ∈ D(p₊, r),
   then z ∈ D(p₊, r + s/γ) ⊂ D(p₊, 2r) already. So H₊(z) := Σ_{n≥0}G(ψⁿz) converges uniformly on Ω₊, with
   Σ|G(ψⁿz)| ≤ (N₀ + 4r/(s(1 − θ)))·sup_{S_s}|G|. Hence H₊ is holomorphic on Ω₊, real on ℝ, and H₊ − H₊∘ψ = G.
5. *Near the repeller.* By 3 applied to ψ⁻¹, B(z) := Σ_{n≥1}G(ψ⁻ⁿz) is holomorphic on D(p₋, r) ∩ S_{s/2}, with the same bound. On the
   real points of each arc near p₋, S^ψG = c_i means H₊ = c_i − B. The overlap Ω₊ ∩ D(p₋, r) ∩ S_{s/γ} =
   {r/2 ≤ |Re z − p₋|, |z − p₋| < r, |Im z| < s/γ} has two components, one on each side of p₋, each meeting ℝ. And
   Ω₊ ∪ (D(p₋, r) ∩ S_{s/γ}) = S_{s/γ}, since |z − p₋| < r/2 + s/γ < r when |Re z − p₋| < r/2. By the identity theorem,
   H := H₊ on Ω₊ and H := c_i − B on the i-th side extends to a
   holomorphic function on S_{s/γ} cut at the vertical through p₋, with jump c₂ − c₁ across the cut. Its lift to the strip in ℂ is
   holomorphic and quasi-periodic, and |c_i| ≤ the bound of step 4 (evaluate at a real point). ∎

*Remarks.* (a) The loss is **multiplicative** (s ↦ s/γ) because orbits from the bulk reach the contracting disc in a bounded number of
steps; points near the repeller are handled by backward sums, so no orbit with large cumulative expansion is ever used.
(b) The hypotheses on ψ involve only the C¹ size of ψ − ψ̄ on the thin strip S_s. For the Newton iterates of F1 they hold uniformly:
x_n − x̄ = Σ_{j<n}Δx_j with ‖Δx_j‖_{s_{j+1}} ≤ D₀q^{2kj}η₀^{2^j−1} (proof of F1), so on S_{s_n/2} ⊂ S_{s_{j+1}/2} the Cauchy estimates give
sup|∂^m(x_n − x̄)| ≤ m!D₀(2/(s₀q))^m Σ_j q^{(2k−m)j}η₀^{2^j−1} ≤ 3m!D₀(2/(s₀q))^m for m ≤ 15 (with η₀ < 10⁻²⁶, q ≥ 1/12, k = 2),
independently of n: < 2·10⁻⁵⁶ for m = 2 and < 10⁻⁵ for m = 15 with the numbers of G0. (With the corrected s₀ = 0.024 the C^{15} bound
of F3's last remark becomes 10⁻⁵ instead of 10⁻³⁰; only m ≤ 3 is used here.) So, as F remarks, (H2) is needed only on the set
𝒱_s := {u ∈ 𝒢 ∩ V_s : sup_{S_{s/2}}|∂^m(u − x̄)| ≤ 10⁻⁵⁰, m ≤ 3}, which contains every iterate x_n with s_n ≥ s; F1's proof uses (H2) only
at the iterates.

### 2.4 Consequence: what (H_F) is equivalent to (G3) [proved]

**Proposition G3.** Let u ∈ 𝒱_s (Remark (b)), 0 < s ≤ 0.024. The following are equivalent, with constants (γ₁, C₁, k) and
(γ, C, k′) controlling each other (γ₁ ≤ γ_*γ, C₁ ≤ C_*C, k ≤ k′ + 3, and conversely γ ≤ γ_*γ₁, C ≤ C_*C₁, k′ ≤ k + 1, where γ_*, C_*
depend only on ρ̄):
(a) (H_F) at u: a right inverse Y_s → T𝒢 ∩ X_{s/γ₁} of norm ≤ C₁s^{−k};
(b) for every R-odd odd F₀ holomorphic on S_s (F₀ = ∂⁻¹f, f ∈ Y_s) there is a π/2-periodic E holomorphic on S_{s/γ}, E(0) = 0,
with (P1)–(P2) and sup_{S_{s/γ}}|E| ≤ C s^{−k′} sup_{S_s}|F₀|.

*Proof.* (b) ⇒ (a): G1(ii) with Lemma G2 (applied to ψ_u, which is C¹-close to ψ_ρ̄ on the thin strip by Remark (b)) gives H on
S_{s/(γγ′)} with |H| ≤ C′s^{−1−k′}|F₀|_s; then h = H′ (Cauchy: one more s⁻¹ and a factor 2 in width), symmetrisation and the change
of variables to ρ̇ (bounded number of compositions with analytic diffeomorphisms whose derivatives on the strip are within 10⁻⁵⁰ of those
of ρ̄: a further fixed multiplicative factor), and |F₀|_s ≤ (π + 1)|f|_s. The norm ‖·‖_s of X_s involves ρ̇′, one more Cauchy
estimate. (a) ⇒ (b): given h = L(u)f, put E := 𝒜_ψH − F₀ (one composition with ψ̂). ∎

So (H_F) is exactly a quantitative solvability statement for (P) in analytic norms; everything else (orbit sums of one map,
symmetrisation, tangency, coordinates) costs only a fixed multiplicative width factor and powers of s⁻¹, uniformly over the iterates.

### 2.5 Annihilators (G4) [proved] and the analytic-functional question (G6) [open]

**Proposition G4.** Let u ∈ 𝒢 be C^∞, with χ north–south on I₀ (λ < 1, no interior fixed point) and τ − id not flat at 0 (for
analytic u: τ ≠ id; at ρ̄: c₂ ≠ 0). Let ν be an R-odd distribution on T = ℝ/πℤ with ⟨ν, Π_odd 𝒜_ψH⟩ = 0 for every quasi-periodic
C^∞ function H. Then ν = a(δ₀ − δ_{π/2}). Consequently DF(u) maps the x-symmetric C^∞ perturbations onto a dense subspace of
W^∞ := W ∩ C^∞ (C^∞ topology).

*Proof.*
1. *Invariance.* Since ν is R-odd, ⟨ν, Π_odd g⟩ = ⟨ν, g⟩, so ⟨ν, H∘ψ̂⟩ = ⟨ν, H⟩ for all H ∈ C^∞(T). With χ = RψR on T and
   ⟨ν, g∘R⟩ = −⟨ν, g⟩ this also gives ⟨ν, H∘χ⟩ = ⟨ν, H⟩. Hence ν is invariant under χ, ψ, τ and g_n := χ⁻ⁿτχⁿ.
2. *Infinitesimal invariance on the open arc.* Let κ: [0, π/2) → [0, ∞) be the Koenigs coordinate of χ at 0 (κ∘χ = λκ, analytic
   if u is; for C^∞ u, the C^∞ Sternberg linearisation suffices). In this coordinate τ(y) = y + c̃y^p + O(y^{p+1}) with c̃ ≠ 0, p ≥ 2
   (τ′(0) = 1 by E3, τ − id not flat), and g_n(y) = λ⁻ⁿτ(λⁿy) = y + c̃λ^{(p−1)n}y^p + O(λ^{pn}) in C^∞([0, Y]) for every Y. Hence for
   φ ∈ C_c^∞(0, π/2), (φ∘g_n − φ)/(c̃λ^{(p−1)n}) → y^p φ′(y) in C^∞ with supports in a fixed compact subset of (0, π/2), and
   ⟨ν, φ∘g_n − φ⟩ = 0 gives ⟨ν, y^pφ′⟩ = 0. So (y^pν)′ = 0 on (0, ∞) in the sense of distributions, i.e. ν = C y^{−p} dy there.
3. *χ-invariance kills it.* ⟨Cy^{−p}, φ(λy)⟩ = Cλ^{p−1}⟨y^{−p}, φ⟩, and λ^{p−1} ≠ 1, so C = 0. Thus ν = 0 on (0, π/2), and by
   R-oddness on (π/2, π): supp ν ⊂ {0, π/2}.
4. *Point supports.* ν = Σ_{k≤K}(a_kδ₀^{(k)} + b_kδ_{π/2}^{(k)}). The action of χ on k-jets at its fixed point 0 is triangular with
   diagonal λ^k, so invariance forces a_k(λ^k − 1) = 0 inductively from the top: a_k = 0 for k ≥ 1; likewise b_k = 0 for k ≥ 1
   (multiplier 1/λ). R-oddness gives b₀ = −a₀.
5. *Density.* If the closure of DF(u)(C^∞) missed some w ∈ W^∞, Hahn–Banach would give a distribution μ with μ(w) ≠ 0 vanishing on
   the range; its R-odd part does the same (range and W consist of R-odd functions). By G1, ⟨μ, DF(u)h⟩ = −⟨μ′, Π_odd 𝒜_ψH⟩, so
   ν := μ′ satisfies the hypothesis and ν = a(δ₀ − δ_{π/2}). Then μ = a(1_{(0,π/2)} − ½) (the R-odd primitive; constants are not
   R-odd), and μ(w) = a∫₀^{π/2}w = a(W₀(π/2) − W₀(0)) = 0 for w ∈ W (the R-odd primitive W₀ of w vanishes at 0 and π/2) — a
   contradiction. Restrict to x-symmetric h by the symmetrisation of §2.2 (continuous in C^∞). ∎

This extends E5 (finite measures) to all distributions. It excludes every **finite-order** obstruction: (H_F) at ρ̄ cannot fail
because of a cokernel of finite order, and constructor E's end-jet conditions do not hide one.

**G6 (analytic functionals) — open.** For (H_F) the relevant dual is the space of analytic functionals (hyperfunctions on T). An
R-odd analytic functional invariant under χ and ψ is, on each open arc, the pull-back of a hyperfunction Θ on the orbit circle, and it
extends across the ends (each orbit mode pulls back to x₊^{−1+iα_j}, α_j = 2πj/|log λ|, which is a distribution). Step 2 of the proof
above needs test functions supported away from π/2, where g_n does not converge to the identity (near the repeller π/2 of χ, g_n is
holomorphic only on a disc of radius ~λⁿ). For hyperfunctions I could not justify the passage from "(g_n)_*ν = ν for all n" to L_Vν = 0
(the maximum-principle argument needs control of the defining functions where the contour crosses the real axis). If L_Vν = 0 holds,
the rest of the proof goes through verbatim (hyperfunction solutions of a first-order ODE with analytic non-vanishing leading
coefficient are analytic). A non-zero hyperfunction annihilator would make (H_F) **false**; its absence would not make (H_F) true.

### 2.6 Step-1 verdict

- **Is DF(ρ̄) onto Y_s in analytic norms?** Not decided. By G3 it is equivalent (with bounds) to the analytic solvability of (P), i.e.
  to E's drift inversion in analytic norms. No obstruction exists at the formal level (no resonances; jets at the ends impose nothing,
  G1), at the level of measures (E5) or of distributions (G4). The analytic-functional level (G6) is open, with no evidence of an
  obstruction.
- **Do the "end jets matched at all orders" impose constraints?** No. In the formulation (P) the unknown is a function on the circle
  ℝ/(π/2)ℤ and there are no end conditions at all; E's jet relation is the H₀-parametrisation of the periodicity of E. For f ∈ W
  nothing is lost (G1, G4). In the analytic category the H₀-parametrisation should be abandoned, since its end correction (a Borel
  correction supported near π/2) has no analytic analogue.
- **Dynamics of σ at ρ̄:** rotation number 1/4; the unique periodic orbit is the 4-cycle {0, π/2, π, 3π/2}, parabolic of multiplicity
  two ((σ⁴)′ = 1, (σ⁴)″/2 = 2c₂ = −0.0611 at 0); the factor maps χ, ψ are hyperbolic north–south with multipliers λ = 0.796690…,
  1/λ = 1.255193…; τ = σ² (mod π) is parabolic at 0 and π/2 with c₂ = −0.030544, d₂ = −0.038339 (G5).
- **What remains** is purely quantitative: right inverses for (P) with polynomial loss, uniformly over the C^{15}-small analytic
  perturbations that the Newton iterates make. Step 2 (§3) examines what a structural construction requires.

## 3. Step 2: towards a structural L(ρ)

### 3.0 (H_F) at ρ̄ in a weighted-ℓ² analytic scale (G7) [numerical] and the Galerkin principle (G8) [proved]

**Scale.** In r-coordinates (h = ṙ, unknowns: even Fourier modes m; data: R-odd modes m′ ≡ 2 mod 4) put
|y|_s := ‖(e^{s|m′|}y_{m′})‖_{ℓ²} and ‖h‖_{s′} := ‖(e^{s′|m|}h_m)‖_{ℓ²}. For 0 < s″ < s these norms and the sup norms on strips satisfy
sup_{S_{s″}}|f| ≤ (Σ_m e^{−2(s−s″)|m|})^{1/2}‖f‖_s and ‖f‖_{s″} ≤ (Σ_m e^{−2(s−s″)|m|})^{1/2} sup_{S_s}|f| (contour shift:
|f_m| ≤ e^{−s|m|}sup_{S_s}|f|), and Σ_m e^{−2(s−s″)|m|} ≤ 1 + 1/(s − s″). So a right inverse W-data(ℓ²_s) → ℓ²_{s/γ} with norm C gives one
in sup norms with width loss γ(1 + ε) and an extra factor O_ε(s^{−1}); the scales are interchangeable for (H_F).

The matrix of DF(u) in these coordinates is J[m′, m] = δ_{m′m} + FT[e^{2im′ arctan r}](m′ − m) (phase 2, Prop 7; `code_A/jac_spectrum.py`).
Since |J[m′, m]| ≤ 2, each row functional ℓ_{m′}(h) := Σ_m J[m′, m]h_m is continuous on ℓ²_{s′} for every s′ > 0, and for h ∈ ℓ²_{s′}
(a function holomorphic on S_{s′}) the Fourier coefficients of DF(u)h are exactly ℓ_{m′}(h) (Parseval, both factors in ℓ²).

**Lemma G8 (Galerkin principle)** [proved]. Fix u, s > 0, γ ≥ 1 and C. Suppose that for every band D, every datum y ∈ W supported
in |m′| ≤ D and every Mt in a sequence tending to ∞ there is an *approximate Galerkin solution* h_Mt with ‖h_Mt‖_{s/γ} ≤ C|y|_s
and residuals r_{m′} := ℓ_{m′}(h_Mt) − y_{m′} (|m′| ≤ Mt) satisfying (Σ_{|m′|≤Mt}|r_{m′}|²)^{1/2} ≤ ε_Mt|y|_s with ε_Mt → 0.
Then there is a **linear** L: W ∩ ℓ²_s → ℓ²_{s/γ} with DF(u)Ly = y and ‖Ly‖_{s/γ} ≤ C|y|_s.

*Proof.*
1. *Band-limited data.* (h_Mt)_{Mt} is bounded in the Hilbert space ℓ²_{s/γ}, so a subsequence converges weakly to some h with
   ‖h‖_{s/γ} ≤ C|y|_s. Each ℓ_{m′} is continuous, and |ℓ_{m′}(h_Mt) − y_{m′}| ≤ ε_Mt|y|_s → 0 once Mt ≥ |m′|, so ℓ_{m′}(h) = y_{m′}
   for every m′.
2. *General data.* For y ∈ W ∩ ℓ²_s let y_n be the truncation to |m′| ≤ n minus (Σ_{|m′|≤n}y_{m′})·cos 2θ (cos 2θ is even, R-odd and
   equals 1 at 0, so y_n ∈ W). Since Σ_{m′}y_{m′} = y(0) = 0 and the series converges absolutely, y_n → y in ℓ²_s. Solutions h_n of
   step 1 are bounded by C|y_n|_s; a weak limit solves every row for y, with norm ≤ C|y|_s.
3. *Linearity.* The solution set S_y = ∩_{m′}{ℓ_{m′} = y_{m′}} is a closed affine subspace, a translate of N := ∩_{m′} ker ℓ_{m′}.
   Its minimal-norm element is P_{N^⊥}h for any h ∈ S_y, which is linear in y and has norm ≤ C|y|_s. ∎

Rows above the cutoff matter: in the Galerkin problem every imposed row m′ keeps its own unknown m = m′, so it is the truncation of
the infinite system. Imposing rows m′ > U with unknowns cut at U adds the spurious constraints (Th)_{m′} = 0 (T the composition
part), which are not consequences of the infinite system. With that design the optimal constant **grows with the unknown cutoff U at
fixed data** (D = 200, s = 0.01, γ = 1.5: 7.0, 11.3, 18.3 for U = 3D, 4D, 5D; `weighted_inverse_full_G.txt`,
`weighted_inverse_diag_G.txt`); this is an artefact of the spurious rows, not evidence against (H_F).

**G7 (numerics at ρ̄)** [numerical; float64; commands:
`cd code_G && OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -u weighted_inverse_G.py > weighted_inverse_G.txt` (≈ 20 s), and
`GD=50 GMTS=100,200,400,800,1200 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -u weighted_inverse_G.py ../code_A/hp_gn_coeffs_d0.08_M256.txt conv > weighted_inverse_conv50_G.txt`
(≈ 10 s, with `GMTS=100,200,400,800,1100`; `GD=100 GMTS=200,300,500,800` gives `weighted_inverse_conv_G.txt`)]. C_Mt(s, γ) is the
optimal approximate-Galerkin constant of G8 at u = ρ̄, data band D = Mt/2 (first table) or fixed D (second). The computed solutions
omit the near-cokernel singular direction of the truncated matrix, the truncation of the exact cokernel functional y ↦ y(0), which is
orthogonal to W. The resulting Galerkin residual is the ε_Mt of G8 and decays geometrically: ≤ 7.8·10⁻⁵, 6·10⁻⁶, 2.3·10⁻⁷, 1.3·10⁻¹⁰,
1·10⁻¹¹ at Mt = 100, 200, 400, 800, 1100 (D = 50, s = 0.02).

| s | γ | C_Mt, D = Mt/2: Mt = 250 / 500 / 1000 / 1500 |
|---|---|---|
| 0 | — | 6.35 / 6.69 / 6.96 / 7.10 |
| 0.005 | 1.5–3 | 6.02 / 6.19 / 6.24 / 6.25 |
| 0.01 | 1.5–3 | 5.71–5.80 (all Mt) |
| 0.02 | 1.5–3 | 5.17–5.21 (all Mt) |
| 0.04 | 1.5–3 | 4.38–4.44 (Mt ≤ 500; s·Mt ≤ 32 is the float64 limit) |

| D | s | γ | C_Mt, Mt = 100 / 200 / 400 / 800 / 1100 | fixed datum y: ‖h_Mt‖_{s/γ} divided by the norm of y, at the same Mt | ‖h_Mt − h_1100‖/‖h_1100‖, Mt = 100 / 200 / 400 / 800 |
|---|---|---|---|---|---|
| 50 | 0.02 | 1.2 | 5.0820 / 5.0842 / 5.0843 / 5.0843 / 5.0843 | 2.3493 / 2.3563 / 2.3567 / 2.3567 / 2.3567 | 7.9·10⁻² / 1.7·10⁻² / 7.0·10⁻⁴ / 1.8·10⁻⁶ |
| 50 | 0.02 | 2.0 | 5.0469 / 5.0483 / 5.0484 / 5.0484 / 5.0484 | 2.2896 / 2.2932 / 2.2937 / 2.2938 / 2.2938 | 6.0·10⁻² / 2.2·10⁻² / 3.0·10⁻³ / 6.7·10⁻⁵ |
| 50 | 0.04 | 2.0 | 4.3830 / 4.3837 / 4.3837 / 4.3837 / (float64 limit) | 1.2556 / 1.2606 / 1.2607 / 1.2607 / 1.2608 | 9.0·10⁻² / 1.5·10⁻² / 3.3·10⁻⁴ / 2.2·10⁻⁵ |

(The datum y is fixed by its Fourier modes, independent of Mt. At s = 0.04, γ = 1.2, Mt = 1100, i.e. s·Mt = 44, float64 breaks down
(C jumps to 18 with a spurious singular value 0.038); those entries are discarded.)

Reading [numerical]:
- At ρ̄, DF has a right inverse W ∩ ℓ²_s → ℓ²_{s/γ} of norm ≈ 4.4–7.1 for all tested s ∈ [0, 0.04] and γ ∈ [1.2, 3]. There is no
  visible s^{−k} loss, and the width loss can be taken arbitrarily close to 1.
- The Galerkin constants are flat in the truncation. For fixed data the Galerkin solutions converge geometrically in Mt (relative
  change ~10⁻⁶ by Mt = 16D), so the frequency cascade terminates.
- The constant is set by the low-frequency near-cokernel. The second singular value is 0.150–0.162 ≈ 1.9δ, the same mode as phase 2's
  1.65δ, and the constant does not come from high frequencies.
- So by G8 and G3, (H_F) **at ρ̄ itself** is numerically true with k = 1 (from the ℓ²/sup conversion) and any γ₁ > 1.
- This is float64 evidence on |m| ≤ 3000 only. For other bodies see G12 (§5.3); for what it cannot see, §5.4(b).

### 3.1 From ρ̄ to the Newton iterates: what perturbation gives and what it cannot give

F3 needs (H_F) at **every** iterate. The iterates lie in 𝒱 := ⋃_s 𝒱_s, where (§2.3, Remark (b)) 𝒱_s ⊂ {u ∈ 𝒢 ∩ V_s :
sup_{S_{s/2}}|∂^m(u − x̄)| ≤ 10⁻⁵⁰, m ≤ 3}; in particular η(u) := sup_ℝ|A(u) − A(ρ̄)| ≤ L_A·2·10⁻⁵⁰, where A(u) is the phase of
phase 2, Prop 7 (J_u[m′, m] = δ_{m′m} − FT[e^{im′A(u)}](m′ − m)) and L_A is the Lipschitz constant of u ↦ A(u) from C¹ to C⁰ near ρ̄.

(a) *No Neumann series in analytic scales* [proved; phase 2 §3(a) and F §2.2]. ‖C_{σ₁} − C_{σ₂}‖ ≥ c > 0 for composition operators
on every fixed space, however close σ₁, σ₂ are. In the scale: for y ∈ Y_s, L(ρ̄)y ∈ X_{s/γ}, and (DF(u) − DF(ρ̄))L(ρ̄)y is a
difference of compositions with σ_u and σ̄ of a function holomorphic on S_{s/γ}, so it lies in Y_{s/(γγ₂)} and not, in general, in Y_s.
So I − DF(u)L(ρ̄) is not an operator on Y_s, and L(u) cannot be obtained from L(ρ̄) by a Neumann series, whatever the size of u − ρ̄.
A frozen inverse is the chord method and fails after finitely many steps (F, Remark after F1).

(b) **Lemma G10 (finite sections are stable)** [proved, given Prop 7 of phase 2]. Let B_u^{(Mt)} be the weighted Galerkin matrix of G8
(rows |m′| ≤ Mt, unknowns |m| ≤ 2Mt, row weights e^{s|m′|}, column weights e^{−s|m|/γ}). Then

  ‖B_u^{(Mt)} − B_ρ̄^{(Mt)}‖ ≤ 2Mt²·e^{s·Mt}·η(u)  (Mt ≥ 2).

Consequently, if σ₂(B_ρ̄^{(Mt)}) ≥ σ (second-smallest singular value) and 2Mt²e^{s·Mt}η(u) ≤ σ/2, then σ₂(B_u^{(Mt)}) ≥ σ/2, and u
has approximate Galerkin solutions at level Mt with constant ≤ 2/σ and residual ≤ 4τ_Mt(u)/σ, where τ_Mt(u) is the truncation tail
defined in the proof. For u ∈ 𝒱, σ ≥ 10⁻⁵ and L_A ≤ 10⁵ this covers every Mt with s·Mt + 2 log Mt ≤ 90 (e.g. Mt ≤ 3000 at
s = 0.024), because then 2Mt²e^{s·Mt}η ≤ 2e^{90}·2·10⁻⁴⁵ < 4.9·10⁻⁶ ≤ σ/2.

*Proof.*
1. *Entries.* |J_u[m′, m] − J_ρ̄[m′, m]| ≤ sup_ℝ|e^{im′A(u)} − e^{im′A(ρ̄)}| ≤ |m′|η(u), because A is real on ℝ. So each weighted entry is
   at most e^{s|m′|}|m′|η(u) ≤ Mt·e^{s·Mt}η(u). There are at most (Mt/2 + 1)(2Mt + 1) ≤ (Mt + 2)² entries, so the Frobenius norm
   is ≤ (Mt + 2)Mt·e^{s·Mt}η(u) ≤ 2Mt²e^{s·Mt}η(u) for Mt ≥ 2, and the operator norm is at most that. Weyl's inequality gives the
   singular value statement.
2. *Construction of the solution.* The approximate Galerkin solution keeps every singular direction except the smallest. Its norm is
   ≤ |v|/σ₂, and its residual is the component of v along the smallest left singular vector u_min.
3. *The residual.* The data space V is exactly orthogonal to the truncated cokernel vector e₁ := (e^{−s|m′|})_{|m′|≤Mt}/‖·‖, because
   ⟨e₁, (e^{s|m′|}y_{m′})⟩ ∝ Σ_{|m′|≤Mt} y_{m′} = y(0) = 0 for y ∈ W supported in |m′| ≤ Mt. Put τ := ‖(B_u^{(Mt)})^T e₁‖.
   Write e₁ = c·u_min + w with w ⟂ u_min. Then τ ≥ ‖(B_u^{(Mt)})^T w‖ ≥ σ₂‖w‖, and, since v ⟂ e₁,
   |⟨u_min, v⟩| = |⟨w, v⟩|/|c| ≤ 2τ|v|/σ₂ when τ ≤ σ₂/2.
4. *The tail τ → 0.* The full column sums of J_u vanish, since (DF(u)e_m)(0) = 0. So the m-th entry of (B_u^{(Mt)})^Te₁ is
   −e^{−s|m|/γ}T_m/‖e^{−s|·|}‖ with T_m := Σ_{|m′|>Mt}J_u[m′, m].
   - *Small |m|.* The phase of FT[e^{im′A}](m′ − m) is m′(A(θ) − θ) + mθ, and 1 − A′ (the frequency ratio of the composition)
     takes values in [λ₋, λ₊] := [min(1 − A′), max(1 − A′)]. At ρ̄ this is [0.7962, 1.2560] [numerical, spectral derivative on
     2¹⁵ points]. It is slightly wider than [λ, 1/λ] = [0.7967, 1.2552], so the extremes are not at the 4-cycle. Over 𝒱 these
     bounds move by at most L′_A·10⁻⁵⁰, where L′_A is the Lipschitz constant of u ↦ A′(u) from C² to C⁰; this is negligible.
     Only 0 < λ₋ and λ₊ < 2 are used, here and in G13. For |m| ≤ λ′Mt with λ′ < λ₋, the phase is
     non-stationary with derivative ≥ (λ₋ − λ′)|m′|.
     Shifting the contour into the strip of analyticity of A gives |J_u[m′, m]| ≤ C e^{−c(λ₋|m′| − |m|)} for |m′| > Mt, so
     |T_m| ≤ C′e^{−c(λ₋Mt − |m|)}, which is small for |m| ≤ λ′Mt.
   - *All |m|.* |T_m| ≤ Σ_{m′}|J_u[m′, m]| ≤ C(1 + |m|)^{1/2}, by Cauchy–Schwarz over the O(|m|) in-band rows (column ℓ²-norms are
     bounded by Parseval) plus the off-band decay.
   - *Conclusion.* Take λ′ := λ₋/2 and split at |m| = λ′Mt:
     τ² ≤ C″Mt²(e^{−2c(λ₋ − λ′)Mt} + e^{−2sλ′Mt/γ}) → 0.
     Only τ → 0 is used, so these standard non-stationary-phase constants are not made explicit; for the numbers in §3.0 the residual
     is printed directly. ∎


### 3.2 Reduction to one missing lemma (Theorem G11)

Fix N₀ := 1000. Then s·N₀ + 2 log N₀ ≤ 38 for all s ≤ s₀ = 0.024, so G10 applies at level N₀ for every s ∈ (0, s₀] and u ∈ 𝒱. The
weights stay ≤ e^{24}, which keeps (Fin) below within double precision plus a posteriori bounds. The numerics show the Galerkin
constants already flat from Mt ≈ 200 (G7).

**Lemma M (uniform Galerkin stabilisation)** [open — this is the missing lemma]. There are γ ∈ (1, 2], k ≥ 0 and C_M ≥ 1 such that
for every u ∈ 𝒱, every s ∈ (0, s₀] and every Mt ≥ N₀, the following holds. If u has approximate Galerkin solutions (G8) at level
N₀ with constant C_{N₀}, then it has approximate Galerkin solutions at level Mt with constant ≤ C_M s^{−k}max(1, C_{N₀}), with
residuals ε_Mt → 0 as Mt → ∞.

In words: above a fixed finite frequency, the weighted right-inverse problem for DF(u) costs at most a fixed factor more than at
that frequency, uniformly over the iterate set. M is a statement about the high-frequency (FIO) part of DF(u) only.

**Theorem G11 (reduction)** [proved, conditional on M and on (Fin)]. Assume Lemma M and

- (Fin) inf_{0<s≤s₀} σ₂(B_ρ̄^{(N₀)}(s)) ≥ σ* > 0: the second-smallest singular value of one explicit matrix family at the certified
  body. Numerically, at N₀ = 1000, σ₂ = 0.1312 (s = 0; phase 2's 1.65δ = 0.132), 0.1396–0.1400 (s = 0.006), 0.1449–0.1454 (0.012),
  0.1490–0.1495 (0.018), 0.1527–0.1532 (0.024), for γ ∈ {1.2, 1.5, 2}; the approximate-Galerkin constant is 5.00–6.96 [numerical;
  `OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -u weighted_inverse_G.py ../code_A/hp_gn_coeffs_d0.08_M256.txt fin`
  → `weighted_inverse_fin_G.txt`, 7 s]. A rigorous version needs:
  - enclosures of the entries (FFT of e^{im′A(ρ̄)} with aliasing bounds from analyticity);
  - a verified lower bound for the second eigenvalue of the 500 × 500 Gram matrix BB* on a grid in s;
  - the Lipschitz bound |∂_sσ₂| ≤ ‖∂_sB‖ ≤ 2N₀‖B‖.

Then (H_F) holds at every u ∈ 𝒱, with γ₁ ≤ γ_*γ(1 + ε)², k_F ≤ k + 3 and C₁ ≤ C_ε C_* C_M max(1, 2/σ*) (γ_*, C_* from G3). If
γ₁ ≤ 10, k_F ≤ 3 and C₁ ≤ 10¹⁵, then Theorem F3 with the data of G0 (s₀ = 0.024, ε₀ = 10⁻⁸¹) gives a centrally symmetric convex body
K_∞ ≠ R_{π/2}K_∞ with ℓ_{K_∞} ≡ ℓ_{R_{π/2}K_∞}: a counterexample to (BL). For k_F = 3, η₀ ≤ 1.3·10⁻¹⁷ in (C1).

*Proof.*
1. *Level N₀ at every body.* Fix u ∈ 𝒱 and s ∈ (0, s₀]. By (Fin) and G10 at level N₀, u has approximate Galerkin solutions at
   level N₀ with constant ≤ 2/σ*.
2. *All levels and the ℓ² inverse.* By Lemma M, u has approximate Galerkin solutions at every level Mt ≥ N₀ with constant
   ≤ C_M s^{−k}max(1, 2/σ*) and residuals → 0. By G8 there is a linear right inverse W ∩ ℓ²_s → ℓ²_{s/γ} in r-coordinates with that
   bound. It maps real even data to real even h, by uniqueness of minimal-norm solutions and the symmetries θ ↦ −θ and complex
   conjugation of J_u.
3. *Back to sup norms.* The ℓ²/sup comparison of §3.0, applied on both sides with width ratios (1 + ε), costs C_ε s^{−1}; one Cauchy
   estimate for h′ in the X-norm costs C_ε s^{−1}.
4. *Into T𝒢.* The coordinate change ρ̇ ↔ ṙ, x-symmetrisation and tangency (E4″) are as in the proof of G3: a fixed multiplicative
   width factor γ_* and at most one more power of s⁻¹. This gives (H_F) as stated in constructor F, on the set of iterates, which is
   all that F1 uses (§2.3, Remark (b)).
5. *Constants.* With k_F = 3, γ₁γ₂ ≤ 12 and C₁ ≤ 10¹⁵:
   - η₀ = 1.25·10⁶·10³⁰·1.2⁶·12¹²·0.024⁻⁹·10⁻⁸¹ ≤ 1.3·10⁻¹⁷, so (C1) holds;
   - D₀ = C₁γ₂³s₀⁻³ε₀ ≤ 10¹⁵·1.73·7.3·10⁴·10⁻⁸¹ ≤ 1.3·10⁻⁶¹ ≤ min(c₀s₀q, ϱ′/2) = min(2·10⁻⁶, 5·10⁻⁶¹), so (C2) holds.

   F1 applies (H2) only at the iterates x_n, all of which lie in 𝒱 (§2.3, Remark (b)), so (H_F) on 𝒱 suffices (F, §2.2 last
   paragraph). ∎

What this leaves open is exactly Lemma M. Everything else is proved, or is the finite computation (Fin), which is routine but heavy and
was not done. Without (Fin), the conclusion holds [conditional on M and numerical (Fin)].


## 4. Step 3: weaker hypotheses — Newton with sub-exponential right-inverse bounds (G9)

The numerics (G7, (Fin)) do not suggest that (H_F) fails in analytic norms, so the premise of step 3 is not met at ρ̄. Still, a
structural proof of M may lose more than powers of s, e.g. through exponentially small (Stokes-type) effects at the parabolic cycle.
The following variant of F1 shows how much loss the Newton scheme tolerates.

**Theorem G9 (F1 with sub-exponential bounds)** [proved]. Keep the setting, the notation and (H1) of Theorem F1, and replace (H2) by:

- (H2′) for x ∈ V_s there is a map L(x): Y_s → X_{s/γ₁}, not necessarily linear, with DF(x)L(x)y = y and
  ‖L(x)y‖_{s/γ₁} ≤ C₁s^{−k}e^{C₃s^{−β}}|y|_s, where C₃ ≥ 0 and 0 ≤ β < log 2/log(γ₁γ₂).

Put:
- q := 1/(γ₁γ₂), θ := q^{−β} ∈ [1, 2), ℓ₀ := log(1/ε₀), D₀ := C₁γ₂^k s₀^{−k}ε₀;
- a := log⁺(C₂C₁²γ₂^{2k}q^{−k}s₀^{−3k}), b := 3k log(1/q), E := 2C₃γ₂^βs₀^{−β};
- K := a + b + E/(2 − θ), K″ := (k + 1)log(1/q) + log 2 + E/2.

Assume

  (C1′) μ := ℓ₀ − K − K″ > 0,  (C2′) D₀e^{E/2} ≤ min(c₀s₀q, ϱ/2).

Then the Newton sequence x_{n+1} = x_n − L(x_n)F(x_n) is defined, x_n ∈ V_{s₀qⁿ}, ‖x_{n+1} − x_n‖_{s₀q^{n+1}} ≤ D₀e^{E/2}(q/2)ⁿe^{−(2ⁿ−1)μ},
and |F(x_n)|_{s₀qⁿ/γ₂} ≤ ε₀e^{−(2ⁿ−1)(K″+μ)} → 0. All other conclusions of F1 hold, with 2D₀ replaced by 2D₀e^{E/2}: the limit
x_∞ ∈ X₀, F(x_∞) = 0 under the extension hypothesis, and x_∞ ∈ C^∞ for strip scales.

*Proof.* Put s_n := s₀qⁿ, ε_n := |F(x_n)|_{s_n/γ₂}, ℓ_n := log(1/ε_n) (if some ε_n = 0, stop: x_n is a zero),
c_j := a + bj + Eθ^j and S_n := Σ_{i<n}2^{n−1−i}c_i, so S₀ = 0 and S_{n+1} = 2S_n + c_n.
We prove by induction the statement I(n): x_j ∈ V_{s_j} and ℓ_j ≥ 2^jℓ₀ − S_j for all j ≤ n. I(0) is trivial. Assume I(n).
1. *The correction.* x_n ∈ V_{s_n} ⊂ V_{s_n/γ₂} and F(x_n) ∈ Y_{s_n/γ₂}. (H2′) at width s_n/γ₂ gives Δx_n := −L(x_n)F(x_n) ∈ X_{s_{n+1}}
   with DF(x_n)Δx_n = −F(x_n) and, since C₃(s_n/γ₂)^{−β} = (E/2)θⁿ,
   ‖Δx_n‖_{s_{n+1}} ≤ C₁γ₂^ks₀^{−k}q^{−kn}e^{(E/2)θⁿ}ε_n.
2. *Lower bound for ℓ_n.* S_n = (2ⁿ − 1)a + (2ⁿ − n − 1)b + E(2ⁿ − θⁿ)/(2 − θ) ≤ (2ⁿ − 1)K, because θⁿ ≥ 1. Hence
   ℓ_n ≥ 2ⁿℓ₀ − (2ⁿ − 1)K = ℓ₀ + (2ⁿ − 1)(K″ + μ).
3. *Size of the correction.* By steps 1 and 2, ‖Δx_n‖_{s_{n+1}} ≤ D₀exp(kn log(1/q) + (E/2)θⁿ − (2ⁿ − 1)(K″ + μ)). Since 2ⁿ − 1 ≥ n
   and 2ⁿ − 1 ≥ θⁿ − 1, (2ⁿ − 1)K″ ≥ n(k + 1)log(1/q) + n log 2 + (E/2)(θⁿ − 1). So
   ‖Δx_n‖_{s_{n+1}} ≤ D₀e^{E/2}(q/2)ⁿe^{−(2ⁿ−1)μ} =: δ_n.
4. *Admissibility.* By (C2′), δ_n ≤ D₀e^{E/2}qⁿ ≤ c₀s₀q^{n+1} = c₀s_{n+1}. By monotonicity of the norms in s,
   ‖x_{n+1} − x̄‖_{s_{n+1}} ≤ Σ_{j≤n}δ_j ≤ 2D₀e^{E/2} ≤ ϱ. So x_{n+1} ∈ V_{s_{n+1}} and x_n ∈ V_{s_{n+1}}.
5. *Quadratic step.* (H1) at width s_{n+1} and DF(x_n)Δx_n = −F(x_n) give
   ε_{n+1} ≤ C₂s_{n+1}^{−k}‖Δx_n‖²_{s_{n+1}} ≤ C₂C₁²γ₂^{2k}s₀^{−3k}q^{−k}·q^{−3kn}·e^{Eθⁿ}ε_n² ≤ e^{c_n}ε_n².
   So ℓ_{n+1} ≥ 2ℓ_n − c_n ≥ 2^{n+1}ℓ₀ − S_{n+1}, which completes I(n + 1).
6. *Conclusions.* By step 2, ε_n ≤ ε₀e^{−(2ⁿ−1)(K″+μ)}. Σ_n δ_n ≤ 2D₀e^{E/2}, so x_n → x_∞ in X₀. The rest is as in F1. For
   smoothness, sup_ℝ|∂^mΔx_n| ≤ m!s_{n+1}^{−m}δ_n = m!s₀^{−m}q^{−m(n+1)}D₀e^{E/2}(q/2)ⁿe^{−(2ⁿ−1)μ}, which is summable in n for every m
   because μ > 0. Linearity of L(x) was never used. ∎

*What (H2′) covers.* Suppose the inverse at frequency |m| costs e^{c|m|^α}, 0 < α < 1, on top of the multiplicative width loss.
Then the norm from Y_s to X_{s/γ₁} is sup_m exp(c|m|^α − s(1 − 1/γ′)|m|) ≤ exp(C₃s^{−α/(1−α)}). So G9 tolerates frequency costs
e^{c|m|^α} with α/(1 − α) < log 2/log(γ₁γ₂). For example, γ₁γ₂ ≤ 1.8 allows α < 0.54, and γ₁γ₂ ≤ 12 allows α < 0.21. The threshold
β < log 2/log(γ₁γ₂) is sharp for this argument: if θ ≥ 2, the factor e^{Eθⁿ} in step 5 eventually beats the quadratic gain.

*Does the defect suffice?* Use the data of G0: s₀ = 0.024, ε₀ = 10⁻⁸¹ (ℓ₀ = 186.5), γ₂ = 1.2, C₂ = 1.25·10⁶, c₀ = 10⁻³,
ϱ′ = 10⁻⁶⁰, k = 2.
- γ₁ = 2, C₁ = 10⁶, β = 1/4, C₃ = 1: K + K″ = 84.8, so μ = 101.7, and D₀e^{E/2} = 3.6·10⁻⁷¹. Both conditions hold.
- γ₁ = 10, C₁ = 10¹⁰, β = 1/4 (< 0.279), C₃ = 1: K + K″ = 152.2, so μ = 34.3, and D₀e^{E/2} = 3.6·10⁻⁶⁷ ≤ 5·10⁻⁶¹. Both
  conditions hold.
- γ₁ = 2, C₁ = 10⁶, β = 1/2, C₃ = 1: K + K″ = 113.5, so μ = 73.0. Both conditions hold.
So the certified defect, repaired by three lines (G0), leaves room for sub-exponential losses with moderate constants. The margin
(C1′) is exhausted at C₃ = 1.84 (γ₁ = 10, C₁ = 10¹⁰, β = 1/4), C₃ = 2.90 (γ₁ = 2, C₁ = 10⁶, β = 1/2) and C₃ = 11.5 (γ₁ = 2,
C₁ = 10⁶, β = 1/4) [elementary arithmetic; the term E/(2 − θ) dominates as θ → 2].

*Gevrey and C^∞ scales* [heuristic, not needed].
- In a Gevrey scale (weights e^{s|m|^{1/α′}}) the mechanism of F1/G9 is unchanged, since only multiplicative loss in s is used. But
  (H1) is no longer a Cauchy estimate: F2 uses holomorphy on complex strips, and Gevrey functions have none. A composition estimate
  would be needed. The defect is no obstacle, because analytic bounds (G0) imply Gevrey bounds.
- In tame C^∞ scales F1 does not apply. One needs smoothing and Nash–Moser (phase 2's L*₁, E6), and the missing high-frequency
  lemma is then E's L*_D in Sobolev form, which is the C^∞ analogue of M. The defect is ≤ k!(0.02)^{−k}·1.9·10⁻⁸² in C^k (Cauchy from
  G0), which is tiny for every k ≤ 40.
- Neither scale removes the need for M or its analogue. G9 is the useful weakening: it keeps the analytic scale, in which (H1) is
  free (F2), and relaxes only the right-inverse bound.

## 5. Step 4: the precise obstruction, and the strongest statement proved

### 5.1 What is proved

Unconditionally [proved]:
- G0: F3's analytic input, repaired (s₀ = 0.024, ε₀ = 10⁻⁸¹).
- G1: the linear problem is (P), with no end conditions.
- G2: analytic orbit sums of one north–south map, uniformly over the iterates.
- G3: (H_F) on the iterate set ⟺ quantitative analytic solvability of (P).
- G4: no distributional annihilator except δ₀ − δ_{π/2}, which is ⟂ W.
- G8: the Galerkin principle.
- G9: Newton with sub-exponential losses.
- G10: finite sections are stable on the iterate set when s·Mt + 2 log Mt ≤ 90.
- G13 (below): Lemma M is necessary. G13 is modulo the same non-stationary-phase bound as G10, step 4.

Conditionally [proved, conditional on M and (Fin)], the strongest statement is G11:

> If Lemma M and (Fin) hold, then (H_F) holds on the iterate set 𝒱 with γ₁ ≤ γ_*γ(1 + ε)², k_F ≤ k + 3 and
> C₁ ≤ C_εC_*C_M max(1, 2/σ*). If these constants satisfy (C1)–(C2) of F1 with the data of G0 (for instance γ₁ ≤ 10, k_F ≤ 3,
> C₁ ≤ 10¹⁵), the Newton iteration of F3 converges to a centrally symmetric convex body K_∞ ≠ R_{π/2}K_∞ with
> ℓ_{K_∞} ≡ ℓ_{R_{π/2}K_∞}. With G9 in place of F1, the same holds if M only gives C_M s^{−k}e^{C₃s^{−β}} with
> β < log 2/log(γ₁γ₂) and C₃ within the margins of §4.

Besides M, two finite pieces are not done. Neither is expected to be delicate.
- (Fin), rigorously. Numerically σ₂ ∈ [0.131, 0.153].
- The evaluation of the conversion constants γ_*, C_* of G3. They are finite, depend only on ρ̄, and come from G2's r, θ₀, N₀, Λ and
  the coordinate changes.

### 5.2 The missing lemma, and why it is the right one

Lemma M (§3.2) asks for γ ∈ (1, 2], k ≥ 0 and C_M with the following property, for every u ∈ 𝒱, s ∈ (0, s₀] and Mt ≥ N₀ = 1000.
If u has approximate Galerkin solutions at level N₀ with constant C_{N₀}, then it has them at level Mt with constant
≤ C_M s^{−k}max(1, C_{N₀}), and with residuals tending to 0.

**Proposition G13 (M is necessary)** [proved, modulo the non-stationary-phase bound of G10 step 4]. Suppose (H_F) holds on 𝒱 with
constants (γ₁, k_F, C₁). Then M holds with γ = γ_*γ₁(1 + ε)², k = k_F + 2 and C_M = C_εC_*C₁.

*Proof.*
1. *The weighted inverse.* The coordinate change h ↔ ρ̇ of §2.2 is one composition with an analytic diffeomorphism, costing a width
   factor γ_* and a constant C_*. With it and the ℓ²/sup comparison of §3.0 on both sides, (H_F) at u gives a right inverse
   L_u: W ∩ ℓ²_s → ℓ²_{s/γ} in r-coordinates with ‖L_u‖ ≤ C_M s^{−k}.
2. *Truncation.* For y ∈ W supported in |m′| ≤ D, and Mt ≥ D, put h := L_uy and h_Mt := P_{≤2Mt}h. Then
   ‖h_Mt‖_{s/γ} ≤ ‖h‖_{s/γ} ≤ C_M s^{−k}|y|_s.
3. *Residual.* For |m′| ≤ Mt the residual is r_{m′} = −Σ_{|m|>2Mt}J_u[m′, m]h_m. For |m| > 2|m′| the phase of J_u[m′, m]
   (G10 step 4) has derivative of modulus ≥ |m| − λ₊|m′| ≥ (1 − λ₊/2)|m| > 0, since λ₊ < 2. So |J_u[m′, m]| ≤ Ce^{−c|m|}.
   Cauchy–Schwarz gives |r_{m′}| ≤ C′e^{−2cMt}‖h‖_{s/γ}, and (Σ_{|m′|≤Mt}|r_{m′}|²)^{1/2} ≤ C′Mt^{1/2}e^{−2cMt}‖h‖_{s/γ} → 0.
   These are approximate Galerkin solutions in the sense of G8, at every level, with constant C_M s^{−k}. ∎

So, given (Fin), **M ⟺ (H_F) on 𝒱**, up to the changes of constants in G11 and G13. The reduction is sharp. Below N₀ everything is
perturbative (G10) and finite ((Fin)). Above N₀ the statement needed is exactly M, no more and no less. M is not a weaker substitute
for (H_F). It is (H_F) with its finite-dimensional part removed.

*In E's language.* By G1, G3 and E4, M is the analytic, 𝒱-uniform form of E's drift inversion L*_D at high frequency. E10 locates the
open regime of L*_D at orbit frequency |j| ≳ 0.18δ⁻², i.e. spatial frequency ≳ 0.8δ⁻³ ≈ 1.6·10³ at δ = 0.08. This lies above
N₀ = 1000, so M contains E's open regime, together with the analytic weights and uniformity over 𝒱.

### 5.3 Evidence for M

1. *At ρ̄* (G7, (Fin)) [numerical]:
   - the approximate-Galerkin constants are flat in Mt up to 1500 (s ≥ 0.005);
   - the Galerkin solutions converge geometrically;
   - σ₂ ∈ [0.131, 0.153] at N₀ = 1000 for s ∈ [0, 0.024].
2. *Uniformity across bodies* (G12) [numerical].
   Command: `cd code_G && for f in pert_coeffs_G.txt ../code_A/hp_gn_coeffs_d0.2_M256.txt ../code_A/hp_gn_coeffs_d0.12_M96.txt; do
   GD=50 GMTS=100,200,400,800 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -u weighted_inverse_G.py $f conv; done
   > weighted_inverse_unif_G.txt` (≈ 30 s). `pert_coeffs_G.txt` is ρ̄ + 10⁻³(cos 4φ + cos 8φ). The perturbation vanishes at φ = π/4,
   so it does not change the constraint Σ_{k≡0 (4)}(−1)^{k/4}c_k = √2 defining 𝒢. The perturbed body therefore satisfies it as well as
   ρ̄ does, to 3·10⁻⁹¹, but it is not a near-solution. Data band D = 50; the ρ̄ rows are from `weighted_inverse_conv50_G.txt`.

| body | s | γ | C_Mt, Mt = 100 / 200 / 400 / 800 | σ₂ | C_800·δ |
|---|---|---|---|---|---|
| ρ̄ (δ = 0.08) | 0.02 | 1.2 | 5.0820 / 5.0842 / 5.0843 / 5.0843 | 0.150 | 0.407 |
| ρ̄ + 10⁻³(cos 4φ + cos 8φ) | 0.02 | 1.2 | 5.0808 / 5.0831 / 5.0832 / 5.0832 | 0.150 | 0.407 |
| δ = 0.12 (M96) | 0.02 | 1.2 | 3.3759 / 3.3771 / 3.3772 / 3.3772 | 0.227 | 0.405 |
| δ = 0.2 (M256) | 0.02 | 1.2 | 2.0033 / 2.0044 / 2.0045 / 2.0045 | 0.34–0.39 | 0.401 |
| ρ̄ | 0.04 | 2 | 4.3830 / 4.3837 / 4.3837 / 4.3837 | 0.162 | 0.351 |
| δ = 0.12 | 0.04 | 2 | 2.9135 / 2.9138 / 2.9139 / 2.9139 | 0.244 | 0.350 |
| δ = 0.2 | 0.04 | 2 | 1.7338 / 1.7339 / 1.7339 / 1.7339 | 0.415 | 0.347 |

   The Galerkin residuals decay geometrically, to ≤ 10⁻⁷ by Mt = 400. At s·Mt = 32 (s = 0.04, Mt = 800) they rise to ≤ 2·10⁻⁵, which
   is the float64 limit.
   Reading:
   - A 10⁻³ perturbation, 47 orders of magnitude larger than the radius of 𝒱, changes the constant by 2·10⁻⁴ (relative).
   - At δ = 0.2, E's open regime starts at spatial frequency 0.8δ⁻³ = 100. There the weighted constants are flat up to Mt = 800,
     i.e. 8 times into E's open regime (1.7 times at δ = 0.12). At ρ̄ the numerics stop near the threshold (≈ 1.6·10³).
   - The constants scale like 1/δ: C·δ = 0.401–0.407 (s = 0.02) and 0.347–0.351 (s = 0.04) for δ ∈ {0.08, 0.12, 0.2}. Also
     σ₂ ≈ 1.7–1.9δ; at s = 0 it is 1.64δ, which is phase 2's 1.65δ. Both are on the scale of E's drift a_max ≈ 0.905δ (E9). So the
     constant is set by the low-frequency drift, not by high frequencies and not by the analytic weights.
3. *E9* [numerical]: the L² drift operator is better conditioned in the high orbit-frequency bands (up to 356j_* at δ = 0.2), with no
   trend.
4. *E11* [proved, qualitative]: band-wise twist non-invariance at high frequency, in L².
5. *G4* [proved]: there is no finite-order obstruction. Any annihilator of the range is invariant under χ, ψ and τ at once. In the
   distributional class, the rescaling χ⁻ⁿτχⁿ forces invariance under a whole flow, which χ-invariance then kills.
6. *Structure.* M concerns only the principal structure of J_u: the multipliers λ_u, the drift a_u, the lift of σ_u to T*S¹. Over 𝒱
   these vary by at most a Lipschitz constant times 10⁻⁵⁰, in C² on the strips (§2.3, Remark (b)); with Lipschitz constants ≤ 10⁵, as
   in G10, that is ≤ 10⁻⁴⁵.

### 5.4 Evidence against M, and risks

(a) *No quantitative estimate in the open regime is known, even in L².* E10/E11 are band-wise, with non-explicit constants and no
gluing across bands. The analytic weights do not help: J_u is unbounded between the relevant weighted spaces (composition with σ_u
loses width), so M cannot come from perturbation or compactness. Above Mt ≈ 3000, the end of G10's range at s = 0.024, there is no
perturbative control at all.

(b) *Parabolic (Stokes-type) scale* [heuristic; the arithmetic is elementary]. At the parabolic points of τ (c₂ = −0.0305 at 0,
d₂ = −0.0383 at π/2; G5), the analytic invariants of the germs (Écalle–Voronin) are carried, to leading order, by functionals of the
form ν_k(f) = ∮_{|z|=r} f(z)e^{2πik/(cz)}dz, with c ∈ {c₂, d₂} and leading-order Fatou coordinate −1/(cz).
- *Size of the coefficients.* For f = e^{imz} the residue gives ν_k(e^{imz}) = 2πiα Σ_{j≥0}(imα)^j/(j!(j+1)!), with α = 2πik/c.
  This is a Bessel function I₁(2√(imα)), so for one sign of m, |ν_k(e^{imz})| ≈ e^{2√(|α||m|)} up to algebraic factors.
- *Where it lives.* In the dual of ℓ²_s the mass of ν_k therefore sits at |m| ≈ m* := |α|/s², with size e^{|α|/s}. For k = 1 and
  |α| = 2π/|d₂| = 164, m* ≈ 2.9·10⁵ at s = 0.024 (4.1·10⁵ at s = 0.02, 1.6·10⁶ at s = 0.01), and e^{|α|/s} ≈ e^{6829} at s = 0.024.
- *Consequence.* Suppose a combination of such functionals, made invariant under χ and ψ, were a near-annihilator of the range of
  DF(u). Then M would fail as stated, since the right inverse would lose a factor of order e^{c/s} (β = 1) rather than a power of s.
- *This is outside F1 and G9.* For γ₁γ₂ ≥ 2, β = 1 is excluded outright. For γ₁γ₂ = 1.44 and C₁ = 10⁶, (C1′) of G9 needs
  C₃ ≤ 0.51, while the Stokes scale suggests c ≈ 164.
- *It is invisible here.* Such a near-annihilator would sit entirely above the tested truncations (Mt ≤ 1500; ≤ 800 in G12) and above
  G10's range. No numerics in this report can see it.
- Its exact version (an annihilator) is excluded if G6 holds; G6 is open. Against it: such an object must be invariant under χ, ψ and
  τ at once, and in the distributional class (G4) that invariance kills it.

(c) *The s = 0 constant creeps*: 6.35, 6.69, 6.96, 7.10 for Mt = 250, 500, 1000, 1500 (data band Mt/2), with decreasing increments.
This is consistent with convergence or with log Mt growth. A log(1/s) loss would be harmless for (H_F), being absorbed in s^{−k}. Still,
high frequencies are not free in ℓ².

(d) *G6 is open.* A nonzero analytic-functional annihilator would make (H_F) false outright, in every analytic scale.

### 5.5 What a proof of M would need [heuristic; no claim]

1. *Away from the 4-cycle: an analytic-microlocal (FBI-side) version of E11, with an explicit escape function* (E §6 suggests an
   escape function for L²).
   - J_u is a Fourier integral operator quantising the lift of σ_u to T*S¹. Under h ↦ (h∘σ)σ′ a wave packet at frequency ξ is moved
     to frequency ξ/(σ^{−n})′ after n steps.
   - Along every orbit off the 4-cycle, (σ^{±n})′ → 0 like n^{−2} (multiplicity-two parabolic cycle). So frequencies escape to
     infinity in both time directions, but only **polynomially**.
   - The trapped set is the cotangent fibres over the 4-cycle, where (σ⁴)′ = 1. The trapping is parabolic, which is degenerate.
     Normally hyperbolic trapping would give standard estimates with logarithmic losses; parabolic trapping does not.
2. *Near the 4-cycle: a separate normal-form analysis.* This could be Borel–Laplace or resurgent analysis of the formal solution of
   (P) in Fatou coordinates; E4′'s Borel correction has no analytic analogue. This is where risk (b) must be settled.
3. *Alternatively, avoid analytic weights altogether:* C^∞ Nash–Moser with E's tame L*_D. It needs only the real-line certificate,
   and neither G0 nor any strip bound. Its missing lemma is the Sobolev form of the same high-frequency estimate (§4, last remark).

### 5.6 Status of steps 1–4 of the task

- **Step 1** (§2) — answered.
  - Is DF(ρ̄) onto Y_s? Undecided. It is equivalent to the analytic solvability of (P) (G3). There is no formal, measure-theoretic or
    distributional obstruction (G1, E5, G4).
  - E's end jets impose nothing on the data (G1).
  - Dynamics: rotation number 1/4; the unique periodic orbit is a parabolic 4-cycle; χ and ψ are hyperbolic north–south maps with
    λ = 0.7967 (G5).
- **Step 2** (§3) — no structural L(ρ).
  - At ρ̄, numerically, there is a right inverse in a weighted-ℓ² analytic scale (G7). It has constant 4.4–7.1, any width loss
    γ > 1 (tested down to 1.2) and no s^{−k} loss; the scale is equivalent to the strip scale up to s⁻¹ and width factors.
  - On 𝒱 the problem is reduced to M + (Fin) (G11), and M is necessary (G13).
  - Analyticity of the gluing is not an issue: (P) has no end conditions (G1), and G2's orbit sums glue analytically by the
    identity theorem.
  - γ₁ ≤ γ_*γ(1 + ε)².
  - Only finitely many derivatives enter: G2 and G10 use C¹-closeness (C⁰ for A) on thin strips, and 𝒱 is defined by C³-closeness.
- **Step 3** (§4).
  - Failure in analytic norms is not observed.
  - G9 proves the modified Newton theorem for sub-exponential losses, β < log 2/log(γ₁γ₂).
  - The defect suffices: via G0, it is 10⁻⁸¹ on the strip of width 0.02, enough for C₃ up to 1.8–11.5 in the examples.
  - Stokes-type losses (β = 1, c ≈ 164) would not be covered.
- **Step 4** (this section) — the obstruction is M. The strongest statement is G11 together with G13.

## 6. What would change on the N116 sheet (proposal only; the sheet was not edited)

The sheet's "Still open" paragraph names, as the smallest missing step, "a tame right inverse, of the kind a Nash–Moser scheme
requires … together with explicit constants for that scheme". If this report survives audit, the paragraph could change as follows.
1. *Add the analytic route.* There is an alternative route in analytic strip scales: constructor F's F1/F3, a true Newton scheme with
   multiplicative width loss and no smoothing.
   - Its analytic input is available. The certified real-line defect 2.73·10⁻⁹¹, combined with |D| ≤ 4.53 on |Im θ| ≤ 0.2, gives by
     the three-lines theorem a defect ≤ 10⁻⁸¹ on |Im θ| ≤ 0.02 (G0).
   - F3 as written used the real-line value as a strip bound. This should be corrected wherever F3 is cited.
2. *The missing step in that route* is a right inverse with polynomial loss in strip norms, uniformly over a 10⁻⁵⁰-neighbourhood of
   the certified body.
   - It is equivalent to the analytic solvability of a two-orbit-sum problem with no end conditions (G1, G3).
   - It reduces to one high-frequency lemma (M), which is necessary and sufficient given a finite computation (G11, G13).
   - Losses e^{Cs^{−β}} with β < log 2/log(γ₁γ₂) are tolerated (G9).
   - The main unexcluded risk is a Stokes-type effect at the parabolic 4-cycle, at frequencies ≈ 10⁵–10⁶.
3. *Evidence* [numerical]. At the certified body, the right inverse exists in weighted-ℓ² analytic norms with constant ≈ 5 and no
   loss (G7). It is stable under perturbation and across δ ∈ {0.08, 0.12, 0.2}, with constant ≈ 0.4/δ (G12).
4. *Unchanged.*
   - "An exact counterexample … is not proved".
   - The progress label (partial result).
   - No new numbered item in "Our progress". G0–G4, G8–G10 and G13 are lemmas about the method, not about the question.
   - The sentence on compositions with the Poncelet map losing derivatives stays true. §3.1(a) adds that the loss persists in analytic
     scales (no Neumann series), so either route needs a right inverse at every iterate.
5. *End-jet conditions.* The sheet does not currently mention them. If a later version cites E's end-jet conditions as an obstruction,
   G1 shows that they are not constraints on the data.
