# Blind reconstruction B (level 1) — bilipschitz-factorization (N082), second pass

Reconstructor: fresh agent, **level 1**. Read: `ROLES.md`, `blind_statements_B.md`, `NOTE.md`, the first-pass `AUDIT.md` (51 lines,
first pass only), the paper `paper/bilipschitz-factorization/main.tex` (= [P]), and lines 255–290 of the first-pass `audit_hostile.md`
(the "missing lemma" passage, to check that R1 is that lemma). Not read: `constructor_B.md`, `code_B/`, `audit_hostile_B.md`,
`code_hostile_B/`, second-pass sections of `AUDIT.md`. Code: `code_blind_B/` (evidence only). Status: COMPLETE (2026-12-10, about
13:30 UTC).

## Verdict summary
| | Result | Extra hypotheses | Discrepancy with the statement |
|---|---|---|---|
| R2 | **proved** (§2), C₁ = 2, r₁ = min(s/2, 2/√\|λ\|), O-constant C₂ = max(8, 36√\|λ\| + 33Λ_φ) | none | none; b = m(z*)e^{−2iα}; the bound holds for every 0 < δ ≤ r₁/2 |
| R1 | **proved** (§3) | none (φ(z*) ≠ 1 not needed; N = 1 allowed) | none; δ₀ also guarantees that F_δ/φ is non-constant, so that h_δ is defined |
| R3 | **proved** (§4), given R1 | φ(z*) ≠ 1 (as stated) | slightly stronger than stated: for N ≥ N₀(L) there is α such that the bound fails for **all** small δ, not only along a sequence |

Here Λ_φ := max_{D̄(z*,s/2)} |∇φ|/φ, k := sup_𝔻 |m| = (sup|μ_F|) < 1, K := (1+k)/(1−k), m = (1−φ²)/(1+φ²).

## 0. Setting, notation, tools

w = z − z*, ζ = w/δ, t = |w|², ψ = log φ (so |ψ_z| = |∇φ|/(2φ)). F_δ = Re S with S = Σ_{j=1}^N p_j δ^{−j} 𝓔_j, p_j = e^{iα}/j.
u = F_δ/φ, μ_F = m·conj(u_z)/u_z off Crit(u) (Definition def:nps). h_δ = NPS map: K-qc homeomorphism of 𝔻 onto 𝔻, h_δ(0) = 0,
∂_z̄ h_δ = μ_F ∂_z h_δ a.e. (S1). λ_δ = δ^{−1} max_{|z−z*|≤δ} |h_δ(z) − h_δ(z*)|.

**Results of [P] used (all audited in the first pass), with the hypotheses checked where used:**
- Lemma lem:helmholtz: for 0 ≤ t ≤ T, |E_j(t) − 1| ≤ (|λ|T/4)e^{|λ|T/4}, |E_j'(t)| ≤ (|λ|/4)e^{|λ|T/4} (all j ≥ 0, any real λ).
- Proposition E(a) with n = N, |b| < 1: H(w) = w(1 + b(w̄/w)^N)^{1/N} is a homeomorphism of ℂ, μ_H = b(w̄/w)^{N−1}, |DH| ≤ L_b,
  ℓ(DH) ≥ L_b^{−1} off 0, and (from its proof) |H(w)| = |w|·|1 + b e^{−2iNθ}|^{1/N} ∈ [(1−|b|)|w|, (1+|b|)|w|]. H is real-analytic on
  ℂ∖{0} with J_H > 0, hence a C^∞ diffeomorphism of ℂ∖{0} onto ℂ∖{0}.
- (S1) existence/uniqueness of h_F; (S2) Stoilow factorization; (S3) |Φ^μ(z) − z| ≤ C(k₀,R) for ‖μ‖_∞ ≤ k₀, μ = 0 off D(0,R);
  (S5) Koebe; (S6) Mori: a K-qc homeomorphism h of 𝔻 onto 𝔻 with h(0)=0 has |h(z₁)−h(z₂)| ≥ 16^{−K}|z₁−z₂|^K; area formula
  Area(h(E)) = ∬_E J_h.
- Lemma lem:holo (b),(c) (ν measurable, |ν| ≤ 1, ν = 0 off D(0,R₀), ν C^∞ in D(z_*,ρ)); Lemma lem:distortion (H K-qc of D(0,4) onto a
  bounded domain, g holomorphic injective); Lemma lem:limits (|μ_j|,|μ| ≤ k < 1, μ_j → μ a.e., H_j homeomorphic W^{1,2}_loc solutions
  converging locally uniformly to a homeomorphism onto a domain); Lemma lem:blowup(a) (λ, φ, z*, s as in Theorem A, P non-constant);
  Theorem C, (eq:ring): B_D ν_N(1) = 1 − H_N for every disc D ⊃ Z(G_N) ∪ {1}, N ≥ 2.

**Standard facts not in [P]:**
- (T1) *Chain rule.* If f is a C¹ diffeomorphism of an open V with J_f > 0 and h ∈ W^{1,2}_loc(V) with h_z̄ = μ_h h_z a.e., then
  g = h∘f^{−1} ∈ W^{1,2}_loc(f(V)) and g_ζ̄ = ν g_ζ a.e., ν(f(z)) = (f_z/conj(f_z))·(μ_h − μ_f)/(1 − conj(μ_f)μ_h) at z.
  (From h_z = g_ζ f_z + g_ζ̄ conj(f_z̄), h_z̄ = g_ζ f_z̄ + g_ζ̄ conj(f_z); the ℂ-linear map (g_ζ, g_ζ̄) ↦ (h_z, h_z̄) has determinant J_f ≠ 0
  and maps the line {g_ζ̄ = ν g_ζ} into the line {h_z̄ = μ_h h_z}.) For |μ_h|, |μ_f| ≤ k: |ν| ≤ |μ_h − μ_f|/(1 − k²) and |ν| ≤ 2k/(1+k²).
- (T4) *Teichmüller's ring theorem* ([Ah, Ch. III], [LV, Ch. II §1]): with R_T(P) = ℂ∖([−1,0] ∪ [P,∞)) and Ψ_T(P) = exp(2π mod R_T(P)),
  every ring domain separating {a₁, a₂} from {b₁, ∞} has modulus ≤ mod R_T(|b₁−a₁|/|a₂−a₁|); Ψ_T is continuous, increasing, Ψ_T(0+) = 1.
- (T5) For a K-qc map f (analytic definition) and a ring domain R in its domain: mod(R)/K ≤ mod f(R) ≤ K mod R ([Ah, Ch. I–II], [LV]).
- Arzelà–Ascoli; invariance of domain; Schwarz lemma (Borel–Carathéodory form); continuous W^{1,1}_loc functions are absolutely continuous
  on almost every line (here: almost every ray, in polar coordinates).

Convention: a ring domain R ⊂ ℂ has two complementary components E₀ (bounded) and E₁ (unbounded), both non-degenerate; it is conformally
equivalent to A(1, e^{2πM}), and mod R := M.

**Lemma M (length–area; proved here).**
(i) If a ∈ E₀ and the round annulus {d < |w−a| < D} lies in R, then log(D/d) ≤ 2π mod R.
(ii) If g is a homeomorphism of A' = A(0;ρ₁,ρ₂) onto R, g ∈ W^{1,2}_loc(A'), |μ_g| ≤ k' < 1 a.e., and g extends continuously to
D̄(0,ρ₂) ∖ D(0,ρ₁) with g(∂D(0,ρ₁)) ⊂ E₀, g(∂D(0,ρ₂)) ⊂ E₁, then
  4π² mod R ≤ ∬_{A'} K_g(ζ)|ζ|^{−2} dA(ζ),  K_g = (1+|μ_g|)/(1−|μ_g|).

*Proof.* Let Ψ: R → A(1,e^{2πM}) be conformal with |Ψ(w)| → 1 as dist(w,E₀) → 0 (boundary correspondence of ring domains).
(i) For d < τ < D the circle C_τ = {|w−a| = τ} ⊂ R separates E₀ from E₁ (E₀ ∋ a and E₁ are connected and miss C_τ), so Ψ(C_τ) is a
closed curve in A(1,e^{2πM}) separating its boundary circles, and 2π ≤ ∫_{Ψ(C_τ)}|dξ|/|ξ| = ∫_{C_τ}|Ψ'/Ψ||dw| ≤ (2πτ)^{1/2}(∫_{C_τ}|Ψ'/Ψ|²|dw|)^{1/2}.
So 2π/τ ≤ ∫_{C_τ}|Ψ'/Ψ|²|dw|; integrating over τ ∈ (d,D): 2π log(D/d) ≤ ∬_R |Ψ'|²/|Ψ|² dA = ∬_{A(1,e^{2πM})}|ξ|^{−2}dA = 4π²M.
(ii) G = Ψ∘g is a homeomorphism A' → A(1,e^{2πM}) in W^{1,2}_loc with μ_G = μ_g ((S2), converse part), and |G(ζ)| → 1, resp. e^{2πM},
uniformly as |ζ| → ρ₁, resp. ρ₂ (uniform continuity of g on the closed annulus and the boundary correspondence of Ψ). Let v = log|G|,
continuous and in W^{1,2}_loc(A'). For a.e. θ, r ↦ v(re^{iθ}) is locally absolutely continuous, so for ρ₁ < r_a < r_b < ρ₂
  2π(min_{|ζ|=r_b} v − max_{|ζ|=r_a} v) ≤ ∫_0^{2π}[v(r_b e^{iθ}) − v(r_a e^{iθ})]dθ = ∬_{r_a<|ζ|<r_b} ∂_r v |ζ|^{−1} dA
   ≤ (∬_{A'}|∇v|²/K_g dA)^{1/2}(∬_{A'}K_g|ζ|^{−2}dA)^{1/2}.
Locally v = Re Λ, Λ = log G, so |∇v| ≤ |Λ_z| + |Λ_z̄| = |DG|/|G| and |DG|² = K_g J_G a.e.; hence by the area formula (S6)
∬_{A'}|∇v|²/K_g ≤ ∬_{A'} J_G/|G|² = ∬_{A(1,e^{2πM})}|ξ|^{−2}dA = 4π²M. Letting r_a ↓ ρ₁, r_b ↑ ρ₂, the left side tends to 4π²M, so
4π²M ≤ (4π²M)^{1/2}(∬K_g|ζ|^{−2})^{1/2}. ∎ (For conformal g both (i) and (ii) are equalities for round annuli.)

## 1. Elementary estimates for F_δ (uniform in N and α)
Let r₁ := min(s/2, 2/√|λ|) and |w| ≤ r₁ (so t ≤ 4/|λ|, e^{|λ|t/4} ≤ e, and z ∈ D̄(z*,s/2)). By Lemma lem:helmholtz with T = t:
|E_j(t) − 1| ≤ (e|λ|/4)t, |E_j'(t)| ≤ e|λ|/4, |E_j(t)| ≤ 1 + e ≤ 4.
Since ∂_w𝓔_j = j w^{j−1}E_j + w^j w̄ E_j' and ∂_w̄𝓔_j = w^{j+1}E_j':
  S_z = e^{iα}δ^{−1} Σ_j ζ^{j−1}(E_j + (t/j)E_j'),  S_z̄ = e^{iα}δ^{−1} Σ_j (1/j)ζ^{j−1} w² E_j',  2F_z = S_z + conj(S_z̄).
For |ζ| ≥ 2: Σ_{j=1}^N |ζ|^{j−1} ≤ 2|ζ|^{N−1}, Σ_{j=1}^N |ζ|^j ≤ 2|ζ|^N, and G_N(ζ) = Σ_{j=1}^N ζ^{j−1} = ζ^{N−1}(1+ε₁) with
|ε₁| ≤ Σ_{i≥1}|ζ|^{−i} = 1/(|ζ|−1) ≤ 2/|ζ| = 2δ/|w|. Hence
- |S_z − e^{iα}δ^{−1}G_N(ζ)| ≤ δ^{−1}·2|ζ|^{N−1}·(e|λ|/2)t = δ^{−1}|ζ|^{N−1}·e|λ|t,
- |S_z̄| ≤ δ^{−1}|ζ|^{N−1}(e|λ|/2)t,
- |F_δ| ≤ |S| ≤ Σ_j (1/j)|ζ|^j|E_j| ≤ 8|ζ|^N.
Therefore, with u_z = (F_z − F ψ_z)/φ,
  **2φ u_z = e^{iα}δ^{−1}ζ^{N−1}(1 + ε),  |ε| ≤ 2δ/|w| + A|w|,  A := 9√|λ| + 8Λ_φ,**     (1.1)
where ε = ε₁ + ε₂ + ε₃, |ε₂| ≤ (3e/2)|λ|t ≤ 3e√|λ||w| (as |λ|t ≤ |λ|r₁|w| ≤ 2√|λ||w|) and |ε₃| = |2Fψ_z|/(δ^{−1}|ζ|^{N−1}) ≤ 16|ζ|δ|ψ_z| ≤ 8Λ_φ|w|.
No constant depends on N or α (N = 1 included, ε₁ = 0).

Also |∇m| = (4φ²/(1+φ²)²)|∇φ|/φ ≤ |∇φ|/φ, so |m(z) − m(z*)| ≤ Λ_φ|w| for |w| ≤ s/2.

## 2. R2 — proved
**Claim.** For N ≥ 1, α ∈ ℝ, 0 < δ ≤ r₁/2 and 2δ ≤ |w| ≤ r₁, with b := m(z*)e^{−2iα},
  |μ_F(z) − b(w̄/w)^{N−1}| ≤ C₂(δ/|w| + |w|),  C₂ := max(8, 4A + Λ_φ) = max(8, 36√|λ| + 33Λ_φ).
b(w̄/w)^{N−1} is the coefficient of the model map of Proposition E(a) with n = N centred at z* (H(z − z*)).

*Proof.* If |ε| ≤ 1/2, then u_z ≠ 0 by (1.1), and since φ > 0 and conj(ζ^{N−1})/ζ^{N−1} = (w̄/w)^{N−1},
μ_F(z) = m(z)e^{−2iα}(w̄/w)^{N−1}·conj(1+ε)/(1+ε), with |conj(1+ε)/(1+ε) − 1| = |ε̄ − ε|/|1+ε| ≤ 4|ε|. Hence
|μ_F − b(w̄/w)^{N−1}| ≤ |m(z)−m(z*)| + |m(z)|·4|ε| ≤ Λ_φ|w| + 8δ/|w| + 4A|w|.
If |ε| > 1/2, then 2δ/|w| + A|w| > 1/2 and |μ_F − b(w̄/w)^{N−1}| ≤ 2 < 4(2δ/|w| + A|w|) (this case also covers critical points of u,
where μ_F := 0). ∎

Remark: as a by-product, for δ ≤ δ_nc := min(r₁/8, 1/(32A)) the circle |w| = 8δ lies in the annulus and carries |ε| ≤ 1/4 + 8Aδ ≤ 1/2,
so u_z ≠ 0 there and **F_δ/φ is non-constant** (h_δ is defined), uniformly in N, α.

Numerics (`code_blind_B/r2_check.py`, output `r2_check.out`; λ = −4, φ = 1.2·I₀(2|z|), z* = 0.5, s = 0.45, m(z*) = −0.395):
the ratio Q = max_{2δ≤|w|≤r₁}|μ_F − b(w̄/w)^{N−1}|/(δ/|w| + |w|) is ≤ 0.98 for all N ∈ {1,2,3,4,8,16,32,64,128},
α ∈ {0, 0.4, 1.1, 2.5}, δ ∈ {0.05, 0.02, 0.005, 0.001} (the proof's C₂ is 110); Q does not grow with N. The scaled formula for u_z
agrees with finite differences of u = F/φ to 8·10^{−11}.

## 3. R1 — proved
**Claim.** Let δ₀ := min((1−k)r₁/(2(1+k)), δ_nc). For all N ≥ 1, α ∈ ℝ, 0 < δ < δ₀: λ_δ ≥ c₀ := (D₀/r₁)e^{−E₀}, where
D₀ := ((1−k)r₁/(16(1+k)))^K, C₃ := 2C₂/((1−k)(1−k²)), E₀ := (K²−1)log(2K) + 4C₃(1/2 + r₁)/(1−k)².
δ₀ and c₀ depend only on λ, k (= sup|μ|), s and Λ_φ. No bound on Dh_δ is used.

*Proof.* Fix N, α, δ; h := h_δ, a := h(z*), d := δλ_δ = max_{|z−z*|≤δ}|h(z) − a|. Let b = m(z*)e^{−2iα} (|b| ≤ k) and f(z) := H(z−z*)
with H the Proposition E(a) map (n = N). Put ρ₁ := (1−|b|)δ, ρ_m := 2(1+|b|)δ, ρ₂ := (1−|b|)r₁; δ < δ₀ gives ρ₁ < ρ_m < ρ₂.
A' := A(0;ρ₁,ρ₂).

*Geometry of f.* From (1−|b|)|w| ≤ |H(w)| ≤ (1+|b|)|w|: f^{−1}(D̄(0,ρ₁)) ⊂ D̄(z*,δ); f^{−1}(D̄(0,ρ₂)) ⊂ D̄(z*,r₁) ⊂ D(z*,s);
f^{−1}(D(0,ρ₂)) ⊃ D(z*,r₁') with r₁' := ρ₂/(1+|b|) ≥ (1−k)r₁/(1+k); and f(D(z*,s)) ⊃ D(0,(1−|b|)s) ⊃ D̄(0,ρ₂).

*The composed map.* g := h∘f^{−1} is a homeomorphism of V := f(D(z*,s)) onto h(D(z*,s)); on V∖{0} it is in W^{1,2}_loc and, by (T1)
with μ_h = μ_F a.e. and μ_f(z) = b(w̄/w)^{N−1}, |μ_g| ≤ k_g := 2k/(1+k²), so K_g ≤ K². For ζ ∈ A' with |ζ| ≥ ρ_m, z := f^{−1}(ζ)
satisfies 2δ ≤ |ζ|/(1+|b|) ≤ |w| ≤ |ζ|/(1−|b|) < r₁, so by R2 and (T1)
  |μ_g(ζ)| ≤ C₂(δ/|w| + |w|)/(1−k²) ≤ C₃(δ/|ζ| + |ζ|).
With K_g − 1 = 2|μ_g|/(1−|μ_g|) ≤ 4|μ_g|/(1−k)² (as 1 − k_g = (1−k)²/(1+k²)):
  ∬_{A'}K_g|ζ|^{−2}dA ≤ 2π log(ρ₂/ρ₁) + 2π(K²−1)log(ρ_m/ρ₁) + (4C₃/(1−k)²)·2π∫_{ρ_m}^{ρ₂}(δ/r² + 1)dr ≤ 2π[log(r₁/δ) + E₀],
using ρ₂/ρ₁ = r₁/δ, ρ_m/ρ₁ = 2(1+|b|)/(1−|b|) ≤ 2K and δ/ρ_m ≤ 1/2. The integral over dyadic scales converges: this is the
Teichmüller–Wittich–Belinskii-type summability δ/r + r around the exact model.

*The ring.* R := g(A') = h(f^{−1}(A')) is a ring domain (h is a homeomorphism of D(z*,s) ⊃ f^{−1}(D̄(0,ρ₂))), with
E₀ = h(f^{−1}(D̄(0,ρ₁))) ⊂ h(D̄(z*,δ)) ⊂ D̄(a,d) (a ∈ E₀) and E₁ = ℂ ∖ h(f^{−1}(D(0,ρ₂))) ⊂ (ℂ∖𝔻) ∪ h(𝔻 ∖ D(z*,r₁')).
g extends continuously to D̄(0,ρ₂) with g(∂D(0,ρ₁)) ⊂ E₀, g(∂D(0,ρ₂)) ⊂ E₁, so Lemma M(ii) gives 2π mod R ≤ log(r₁/δ) + E₀.

*Outer scale (Mori).* E₁ ∩ D(a,D₀) = ∅: if w = h(z) with |z−z*| ≥ r₁', then |w − a| ≥ 16^{−K}|z−z*|^K ≥ D₀ by (S6); and
dist(a, ∂𝔻) ≥ (s/16)^K ≥ D₀, because for w ∈ 𝔻 with |w| → 1 the points h^{−1}(w) tend to ∂𝔻 (h is a homeomorphism of 𝔻), so
liminf |h^{−1}(w) − z*| ≥ 1 − |z*| ≥ s.

*Conclusion.* If d < D₀, then {d < |w−a| < D₀} ⊂ R, and Lemma M(i) gives log(D₀/d) ≤ 2π mod R ≤ log(r₁/δ) + E₀, i.e.
d ≥ D₀ e^{−E₀} δ/r₁. If d ≥ D₀ this holds trivially. Hence λ_δ = d/δ ≥ c₀. ∎

## 4. R3 — proved (given R1)
**Claim.** Assume also φ(z*) ≠ 1; β := |m(z*)| ∈ (0,1), K_β := (1+β)/(1−β). For every L < ∞ there is N₀ (depending on L, c₀, β only)
such that for every N ≥ N₀ there are α ∈ ℝ and δ₁ > 0 with ess sup_{D(z*,s)}|Dh_δ| > L for all 0 < δ < δ₁.

*Proof.* Fix L and N ≥ 2 and suppose that for every α there are δ_i → 0 with |Dh_{δ_i}| ≤ L a.e. on D(z*,s). We derive
H_N − 1 ≤ 2M₁/β with M₁ independent of N; this is false for N ≥ N₀, which proves the claim (for N ≥ N₀ some α admits no such
sequence, i.e. the bound fails for all small δ).

*Step 1 (renormalized blow-ups).* Fix α; for δ = δ_i < δ₀ put H_i(ζ) := (λ_δδ)^{−1}(h_δ(z*+δζ) − h_δ(z*)), ζ ∈ D(0,s/δ). H_i is a K-qc
homeomorphism onto a domain, H_i(0) = 0, max_{|ζ|≤1}|H_i| = 1, μ_{H_i}(ζ) = μ_{F_δ}(z*+δζ) a.e., and by **R1**
|DH_i| = |Dh_δ(z*+δζ)|/λ_δ ≤ L/c₀ a.e.; so H_i is (L/c₀)-Lipschitz on the convex set D(0,s/δ).

*Step 2 (limit).* By Arzelà–Ascoli and a diagonal argument a subsequence converges locally uniformly on ℂ to an (L/c₀)-Lipschitz H̃
with H̃(0) = 0 and max_{|ζ|≤1}|H̃| = 1.

*Step 3 (H̃ is injective).* Suppose H̃(ζ₁) = H̃(ζ₂), ζ₁ ≠ ζ₂. Pick ζ₃ with H̃(ζ₃) ≠ H̃(ζ₁) (0 or a point where |H̃| = 1), T large, a
polygonal arc E from ζ₁ to ζ₃ avoiding ζ₂, and a polygonal arc γ from ζ₂ to ∂D(0,T) disjoint from E. R_s := D(0,T)∖(E ∪ γ) is a ring
domain, m₁ := mod R_s ∈ (0,∞). For large i, H_i(R_s) is a ring domain of modulus ≥ m₁/K (T5) separating {H_i(ζ₁), H_i(ζ₃)} from
{H_i(ζ₂), ∞}; by (T4) m₁/K ≤ (1/2π)log Ψ_T(|H_i(ζ₂)−H_i(ζ₁)|/|H_i(ζ₃)−H_i(ζ₁)|) → 0, a contradiction. So H̃ is a homeomorphism of ℂ
onto a domain (invariance of domain).

*Step 4 (equation).* By Lemma lem:blowup(a) with P(ζ) = e^{iα}Σ_{j≤N}ζ^j/j, P' = e^{iα}G_N: μ_{H_i} → m(z*)conj(P')/P' = bν_N a.e.,
b := m(z*)e^{−2iα}, |b| = β. Lemma lem:limits (in each D(0,T), |μ| ≤ k) gives H̃ ∈ W^{1,2}_loc(ℂ), H̃_z̄ = bν_N H̃_z a.e.; H̃ is K_β-qc.

*Step 5 (factorization).* Let Φ_b be the principal solution for bν_N1_{D(0,4)}. By (S2), g_b := H̃∘Φ_b^{−1} is holomorphic and injective in
Ω_b := Φ_b(D(0,4)). ν_N1_{D(0,4)} is C^∞ in D(0,ρ) and D(1,ρ), ρ = sin(π/N), so by Lemma lem:holo(b) Φ_b is C^∞ near 0 and 1 with
∂_zΦ_b ≠ 0; thus H̃ is C¹ near 1 and ∂_zH̃(1) = g_b'(Φ_b(1))∂_zΦ_b(1).

*Step 6 (one-sided bound at the gap point).* DH̃ is continuous near 1 and |DH̃| ≤ L/c₀ a.e., so (1+β)|∂_zH̃(1)| = |DH̃(1)| ≤ L/c₀.

*Step 7 (lower bound for |g_b'| at Φ_b(1)).* (a) The ring H̃(A(0;1,4)) has modulus ≥ log4/(2πK_β) (T5); its bounded complementary
component contains 0 and a point of modulus 1, its unbounded one a point at distance D₁ := dist(0,∂H̃(D(0,4))) and ∞; by (T4)
Ψ_T(D₁) ≥ 4^{1/K_β}, so D₁ ≥ c(β) := Ψ_T^{−1}(4^{1/K_β}) > 0. (b) By (S3), dist(Φ_b(0),∂Ω_b) ≤ |Φ_b(4) − Φ_b(0)| ≤ 4 + 2C(β,4).
(c) Koebe (S5) for z ↦ g_b^{−1}(D₁z) on 𝔻 gives |g_b'(Φ_b(0))| ≥ D₁/(4 dist(Φ_b(0),∂Ω_b)) ≥ c₂ := c(β)/(4(4+2C(β,4))).
(d) Lemma lem:distortion (H = Φ_b|_{D(0,4)}, K_β-qc onto the bounded Ω_b; g = g_b): |g_b'(Φ_b(1))| ≥ c₂e^{−C_{K_β}}.

*Step 8 (Borel–Carathéodory).* F_N(b) := log ∂_zΦ_b(1) (Lemma lem:holo(c): holomorphic and zero-free in |b| < 1; F_N(0) = 0) has
F_N'(0) = B_{D(0,4)}ν_N(1) = 1 − H_N (Theorem C). By Steps 6–7, Re F_N(b) ≤ M₁ := max{1, log(L/c₀) + C_{K_β} − log c₂} for
b = m(z*)e^{−2iα}, and these b fill the circle |b| = β as α ranges over ℝ (m(z*) real, ≠ 0). By the maximum principle Re F_N ≤ M₁ on
|b| ≤ β, and the Schwarz lemma for F_N/(2M₁ − F_N) gives |F_N'(0)| ≤ 2M₁/β. So H_N − 1 ≤ 2M₁/β, with M₁ independent of N. ∎

**Consequence (Problem prob:lip has a negative answer for the NPS map).** Let 0 < |λ| < ε₀ with c₁|λ| < 1, q ≡ λ, φ the solution of
NPS Lemma 3.3 (1 − c₁|λ| ≤ φ ≤ 1, smooth, so k < 1 and Λ_φ < ∞). φ ≢ 1 on ½𝔻 (else Δφ + λφ = λ ≠ 0), so pick z* ∈ ½𝔻 with
φ(z*) ≠ 1 and s with D(z*,s) ⊂ ½𝔻. For each L, R3 gives F = F_δ (F/φ non-constant by §2) with ‖Dh_F‖_{L^∞(½𝔻)} ≥
‖Dh_F‖_{L^∞(D(z*,s))} > L. Hence sup_F ‖Dh_F‖_{L^∞(½𝔻)} = ∞ for every such λ, and no ε₁, L as in Problem prob:lip exist. This
concerns the NPS map only; (Lip) and (BL) themselves (free φ and h) are untouched.

## 5. Numerical evidence for R1 (and the R3 mechanism)
`code_blind_B/r1_scale.py` (output `r1_scale.out`), `r1_scale_more.py` (outputs `r1_more_*.out`). Same setting as §2 (λ = −4,
φ = c·I₀(2|z|), z* = 0.5). The principal solution Φ of Φ_z̄ = μ_F 1_𝔻 Φ_z is computed by a periodic spectral method on [−2,2)²,
2048² points (step 0.002), with Neumann iteration to sup-change < 10^{−6}. The NPS map is A∘Φ with A conformal, and |A'| near Φ(z*) is
bounded above and below in terms of K and s (Koebe). So a uniform lower bound for lam := δ^{−1}max_{|z−z*|≤δ}|Φ(z)−Φ(z*)| is
equivalent to R1. Sanity check: for constant μ = 0.5 on 𝔻 the code gives lam = 1.498 (exact 1.5). Periodization errors are a few
per cent. "gap" = |DΦ(z*+δ)|/lam, the R3 mechanism; z* + δ is the gap point ζ = 1 of the ring of zeros of G_N.

c = 1.2 (m(z*) = −0.395, sup|m| = 0.764):

| δ \ N | 1 | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| 0.2, α=0: lam (gap) | 1.06 (1.04) | 1.30 (1.43) | 1.28 (2.08) | 1.32 (2.97) | 1.33 (4.31) | 1.34 (6.23) | 1.34 (9.14) |
| 0.2, α=π/2: lam (gap) | 1.43 (1.22) | 1.19 (1.11) | 1.30 (0.79) | 1.41 (0.54) | 1.47 (0.37) | 1.50 (0.25) | |
| 0.1, α=0 | 1.05 (1.02) | 1.27 (1.35) | 1.26 (1.88) | 1.31 (2.53) | 1.33 (3.48) | | |
| 0.1, α=π/2 | 1.29 (1.10) | 1.09 (1.05) | 1.34 (0.71) | 1.45 (0.51) | 1.51 (0.37) | | |
| 0.05, α=0 | 1.03 (1.03) | 1.26 (1.32) | 1.25 (1.80) | 1.31 (2.37) | 1.31 (3.27) | | |
| 0.05, α=π/2 | 1.22 (1.07) | 1.09 (0.99) | 1.36 (0.67) | 1.46 (0.50) | 1.54 (0.37) | | |

(N = 32, 64 at δ = 0.1: lam = 1.34, 1.34 (gap 4.81, 7.78) for α = 0; 1.55, 1.56 (gap 0.29, 0.17) for α = π/2.)

c = 2 (m(z*) = −0.730, sup|m| = 0.908, so K ≈ 21), `r1_more_b.out`:

| δ | α | N=1 | N=4 | N=16 | N=32 |
|---|---|---|---|---|---|
| 0.2 | 0 | 1.21 (1.02) | 1.52 (3.35) | 1.60 (9.94) | 1.61 (18.2) |
| 0.2 | π/2 | 1.68 (1.24) | 1.74 (0.56) | 2.03 (0.18) | 2.11 (0.09) |
| 0.05 | 0 | 1.17 (1.02) | 1.49 (3.08) | 1.58 (10.9) | 1.58 (18.5) |
| 0.05 | π/2 | 1.41 (1.07) | 1.80 (0.47) | 2.12 (0.37) | 2.23 (0.24) |

Resolution check (`r1_more_res.out`, 1024² against 2048², c = 1.2, N ∈ {4,16}, δ ∈ {0.2,0.05}): lam changes by ≤ 0.033, and the gap
value by ≤ 10%. The gap values for N ≥ 16, δ = 0.05, α = π/2 are under-resolved: the compressed region near the gap point has radius
≈ δ sin(π/N), only a few grid steps.

lam stays in [1.03, 2.23] for all N ≤ 64 and δ ∈ {0.2, 0.1, 0.05}, in both amplitude settings, with no downward trend in N. This is
consistent with R1.
The min over the circle |z−z*| = δ stays in [0.38, 0.64]·δ. For α = 0 (b = m(z*) < 0) the relative derivative at the gap point grows
roughly like N^{0.5}. This is the expansion that R3 exploits: once lam is bounded below, the upper bound on |Dh_δ| must fail. For
α = π/2 (b > 0) it decays like N^{−0.5} (compression), which is why one-sided bounds needed R1.

## 7. Comparison with [P] and remarks (no constructor_B text was read)
1. **R3 is Remark rem:missing of [P] with the missing lemma supplied.** Steps 5–8 follow the sketch in rem:missing (Koebe at Φ_b(0),
   Lemma lem:distortion to move to Φ_b(1), Borel–Carathéodory). Two points that the sketch asserts without proof are proved here:
   the injectivity of the limit H̃ (Step 3; with only an upper Lipschitz bound, the argument of Lemma lem:blowup(b) is not available)
   and dist(0, ∂H̃(D(0,4))) ≥ c(K_β) (Step 7(a)). Both use Teichmüller's ring theorem (T4) and (T5). They are standard.
2. **R1 is the lemma named as missing in the first pass** (`audit_hostile.md`, lines 263–285; [P], rem:missing). The route is the one
   sketched there: compose with the exact model and use Dini summability over dyadic scales. Lemma M(ii) is the
   Reich–Walczak / Teichmüller–Wittich–Belinskii length–area inequality with weight K_g (not the angular dilatation). This suffices,
   because after composing with the model, K_g − 1 = O(δ/|ζ| + |ζ|) is integrable against dA/|ζ|². NOTE §5 warns that such modulus
   inequalities fail "alone"; that warning concerns the coefficient μ_F itself, whose |μ| is not small. Here they are applied to
   g = h_δ∘f^{−1}, whose coefficient is small on most scales.
3. The proof of R1 uses no derivative bound and no lower bound on |Dh_δ|. It does not use φ(z*) ≠ 1, holds for N = 1, and holds for
   every α. Its only inputs about the outer scale are Mori's theorem and the normalization h_δ(𝔻) = 𝔻, h_δ(0) = 0.
4. R1 needs h_δ to be defined, i.e. F_δ/φ non-constant. §2 gives this for δ < δ_nc uniformly in N and α, and δ₀ includes δ_nc.
   (Lemma lem:blowup(a) gives it only for δ small depending on P, i.e. on N.)
5. R2 holds for every 0 < δ ≤ r₁/2 with explicit C₂. The error term δ/|w| comes only from the lower-order terms of G_N
   (|ε₁| ≤ 1/(|ζ|−1)). The |w| term comes from E_j − 1, E_j', ∇φ and ∇m.
6. In R3, N₀ depends only on L, β and c₀ (hence on λ, k, s, Λ_φ). For N ≥ N₀ the bad α can be taken among those with
   m(z*)e^{−2iα} on the circle |b| = β; the proof does not identify it. To first order it is the α with Re(b(1 − H_N)) > 0, i.e.
   b ≈ −β: numerically α = 0 for m(z*) < 0 (§5).
8. As instructed, `constructor_B.md` was not read. The comparison is therefore only with [P] (Remark rem:missing, Lemma lem:blowup,
   §subsec:firstproof) and with the first-pass sketch in `audit_hostile.md`; both agree with the route taken here. The coordinator
   should compare this file with constructor B's written proof.

## Verdict (blind reconstruction, level 1)
- **R1: proved** (VALID as stated; constants depend only on λ, sup|μ|, s, Λ_φ; no derivative bound used).
- **R3: proved** (VALID as stated, in a slightly stronger form), given R1 and audited lemmas of [P] plus standard qc facts (T1, T4, T5).
- **R2: proved** (VALID as stated; C₁ = 2, r₁ = min(s/2, 2/√|λ|)).
No discrepancy with `blind_statements_B.md`. The proofs use only standard facts and results of [P] audited in the first pass.
7. No error found in the audited lemmas of [P] used here. Their hypotheses are checked at each use (§0, §3, §4).
