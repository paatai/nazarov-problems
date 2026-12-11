# Blind reconstruction F′ — uncentered-maximal-dimension (N029), statements R1–R5 of `blind_statements_F.md`

Level: **1** (hypotheses and conclusions only; no proofs of R1–R5 were available to me).
Started 2026-12-10 23:56 UTC. Status: **complete** (final save 2026-12-11, about 00:30 UTC). Earlier saves held the header and
status table, then §0–§7. The status line of the §0–§7 save said "00:30 UTC"; that save was in fact made before 00:14 UTC.

Files read (all in `/tmp/n029_blindF/`, top level only): `blind_statements_F.md`, `ROLES.md`, `NOTE.md`, `AUDIT_upto_pass5.md`,
`constructor_D_verified.md`, `paper_v4_main.tex` (read in full except the certificate/numerics sections of §4–5 and §8–9, which
are not used), `IJN_source.tex` (§1–3, i.e. Theorem 1 and its proofs for λ = 1 and λ ∈ (0,1) with Lemma 1; Appendix: Besicovitch
Lemma and Stein's L log L lemma), `N029_problem_sheet.tex`.
Literature: only the classical facts stated with their hypotheses in §0–§1: Bourgain 1986 (Amer. J. Math. 108), Brunn–Minkowski,
Rademacher, the spherical-cap bound (K. Ball, *An elementary introduction to modern convex geometry*, Lemma 2.2), the Dirichlet
representation of the uniform measure on a simplex, Besicovitch for normed spaces (Füredi–Loeb), Dunford–Pettis.

## Status table

| Item | Verdict | Constants / hypotheses |
|---|---|---|
| R1 | **PROVED** | Out_λ(U) ≤ 29(1−λ)\|U\| for all n, all symmetric convex bodies K, λ ∈ [½,1), open U ⊊ ℝⁿ, \|U\| < ∞. No extra hypothesis. The order 1−λ is sharp (cubes: Out_λ ≥ ½(1−λ)\|U\|, Remark 8.1). |
| R2 | **PROVED** | Euclidean ball: ω_n(λ) = (8/λ)e^{−nλ²/32}; B₁ⁿ: ω_n(λ) = (8/λ)(e^{−nλ²/512} + e^{−0.19n}); every λ ∈ (0,1), every n. (General form: Out_λ(U) ≤ (8/λ)τ_K(λ/4)\|U\| for every K.) False for cubes (Remark 8.1), which R2 does not claim. |
| R3 | **PROVED** | c_K(n,p,λ) ≥ 1 + η, η = min{1, ε²/(8A_K²), ε/(2ω)} (ε/(2ω) := ∞ if ω = 0); a strictly monotone choice is η″ = ε²/(ε² + 8A_K² + 2ωε) ≤ η. No extra hypothesis. |
| R4 | **PROVED** | Balls and B₁ⁿ, every λ ∈ (0,1], p ∈ (1,∞). From R2 + R3 + Bourgain for n ≥ N(λ,p); IJN Theorem 1 (checked in §9: valid for every symmetric K and every λ ∈ (0,1], after a harmless correction and a measurability repair that I supply) for the finitely many n < N(λ,p); λ = 1 is paper Theorem E(b). |
| R5 | **PROVED** | λ_p = max{½, 1 − 1/(174(p−1))}; for λ ∈ [λ_p,1): c_K(n,p,λ) ≥ 1 + min{½, 1/(288A₀²(p−1)²)} for every n and K; λ = 1 is paper Theorem E(b). |

None of R1–R5 is false, and none needs an extra hypothesis. The single new tool is Lemma F (§2): the flow of the vector field
δ(w)θ along a fixed direction θ has Jacobian exactly δ(F_t c)/δ(c). Everything else is the paper's verified machinery (transport
identity, coverage ρ ≥ γ_n(λ), the L²-duality bound for the centred transport) used within its hypotheses.

---

## 0. Notation and the facts used (with exact hypotheses)

K ⊂ ℝⁿ: compact convex, int K ≠ ∅, K = −K; ‖·‖ = ‖·‖_K (a norm), ∂K = {‖θ‖ = 1}; h_K(η) = max_{x∈K}⟨η,x⟩ (dual norm).
U ⊊ ℝⁿ open, |U| < ∞, Z = ℝⁿ∖U (closed, non-empty). δ(c) = min_{z∈Z}‖c − z‖ is 1-Lipschitz for ‖·‖ (uses K = −K), positive
exactly on U, and δ(c) = 0 iff c ∈ Z. S_λ(c) = c + λ^{−1}δ(c)K; c + δ(c)·int K ⊂ U.

(P) *Polar decomposition* (paper eq. (polar)). σ_K = cone measure on ∂K. If X is uniform on K, then R = ‖X‖ and θ = X/‖X‖ are
independent, P(R ≤ r) = rⁿ, θ ∼ σ_K. Hence for c ∈ U
  |S_λ(c)∖U|/|S_λ(c)| = ∫_{∂K}∫₀¹ n r^{n−1} 1{c + (r/λ)δ(c)θ ∈ Z} dr dσ_K(θ),
and Out_λ(U) = ∫_U (that) dc.

(T) *Transport* (paper Lemma transport, λ ∈ (0,1], U open ≠ ℝⁿ): ρ = ρ_{U,K,λ} is Borel, ∫gρ = ∫_U⟨g⟩_{S_λ(c)}dc for Borel g ≥ 0,
∫ρ = |U|, and Out_λ(U) = ∫_Zρ.

(Cov) *Coverage* (paper Thm coverage: "for every λ ∈ (0,1] and every y ∈ U, ρ_{U,K,λ}(y) ≥ γ_n(λ)", every symmetric K, every open
U ⊊ ℝⁿ), and λ/(1+λ) < γ_n(λ) < 1 (paper eq. (kappa)).

(L2) *L² bound* (paper Lemma L2cov; its proof uses only that S_λ(c) is a dilate of K centred at c, hence holds verbatim for every
λ ∈ (0,1], as the paper's Remark rem:limits(1) states; I re-derived it): ∫_{ℝⁿ}ρ_{U,K,λ}² ≤ A_K²|U|, A_K = ‖M₀^K‖_{L²→L²}.
Proof: ρ_N = min(ρ,N); ∫ρ_N² ≤ ∫ρ_Nρ = ∫_U⟨ρ_N⟩_{S_λ(c)}dc ≤ ∫_U M₀ρ_N ≤ |U|^{1/2}A_K‖ρ_N‖₂, and ∫ρ_N² ≤ N|U| < ∞; let N → ∞.

(B) *Bourgain 1986* (Amer. J. Math. 108, 1467–1476; paper Thm bourgain): A_K ≤ A₀ absolute, for every n and every compact convex
symmetric K with non-empty interior. (Hypotheses checked: nothing else is required; for Euclidean balls Stein/Stein–Strömberg
also suffice.)

(LS) *Level sets of M_λ f* (paper proofs of Thm lsK and Cor Lp), 0 ≤ f ∈ L^p, λ ∈ (0,1], t > 0, U_t = {M_λ f > t}:
U_t is open (needs λ > 0); |U_t| < ∞ (M_λ ≤ M₁, bounded on L^p for each fixed n); M_λ f ≥ f a.e. (Lebesgue differentiation with
the admissible bodies x + rK); for c ∈ U_t, z_c ∈ c + δ(c)K = λS_λ(c) and z_c ∉ U_t, so ⟨f⟩_{S_λ(c)} ≤ M_λ f(z_c) ≤ t.

(R) *Rademacher*: δ is differentiable a.e.; at such w, D_θδ(w) = ⟨∇δ(w),θ⟩ for all θ, and h_K(±∇δ(w)) ≤ 1 (1-Lipschitz).

**Tail function of the cone measure.** τ_K(β) := sup{σ_K{θ ∈ ∂K : ⟨η,θ⟩ ≥ β} : h_K(η) ≤ 1}, 0 < β ≤ 1.
(β = 0 is excluded on purpose: η = 0 would give τ_K(0) = 1.)

## 1. Three facts about τ_K

**Lemma 1.1 (every body).** For 0 < β ≤ 1: τ_K(β) ≤ (1 − β + 1/n)/(2(1 − e^{−1})) < 0.791(1 − β + 1/n).
*Proof.* Let h_K(η) ≤ 1. If η = 0 the set {⟨η,θ⟩ ≥ β} is empty (β > 0). Otherwise replacing η by η/h_K(η) only enlarges the set,
so assume h_K(η) = 1. Let X be uniform on K. The density of ⟨η,X⟩ is proportional to the section function
A(u) = H^{n−1}(K ∩ {⟨η,·⟩ = u}),
supported on [−1,1]; by Brunn–Minkowski A^{1/(n−1)} is concave there, and A is even (K = −K), so A is non-increasing on [0,1]
(n = 1: ⟨η,X⟩ is uniform on [−1,1]). Hence for v ∈ [0,1], P(⟨η,X⟩ ≥ v) = ∫_v^1A/(2∫_0^1A) ≤ (1 − v)/2 (the mean of a
non-increasing function over [v,1] is at most its mean over [0,1]). By (P), for s ∈ [0,1) and β ≥ 0:
P(⟨η,X⟩ ≥ βs) ≥ P(R ≥ s)·σ_K{⟨η,θ⟩ ≥ β} = (1 − sⁿ)σ_K{⟨η,θ⟩ ≥ β}, so σ_K{⟨η,θ⟩ ≥ β} ≤ (1 − βs)/(2(1 − sⁿ)).
Take s = 1 − 1/n (s = 0 if n = 1): 1 − sⁿ ≥ 1 − e^{−1},
1 − βs ≤ 1 − β + 1/n. ∎

**Lemma 1.2 (Euclidean ball).** K = B₂ⁿ: σ_K is the normalized surface measure on S^{n−1}, h_K = |·|₂, and
τ(β) = σ{θ₁ ≥ β} ≤ e^{−nβ²/2} for 0 < β ≤ 1. This is the spherical cap bound (Ball, Lemma 2.2) for n ≥ 2 and β < 1; for β = 1
and n ≥ 2 the cap is a point; for n = 1 the left side is ½ ≤ e^{−1/2}. Only β = λ/4 is used.

**Lemma 1.3 (cross-polytope).** K = B₁ⁿ: τ(β) ≤ e^{−nβ²/32} + e^{−n(log 2 − 1/2)} ≤ e^{−nβ²/32} + e^{−0.19n} for 0 < β ≤ 1.
*Proof.* All facets of B₁ⁿ are at the same distance from 0, so σ_K is the normalized surface measure on ∂B₁ⁿ, i.e. the law of
θ = (ε_iE_i)_i/ΣE_j with E_i i.i.d. Exp(1), ε_i i.i.d. uniform signs (Dirichlet(1,…,1) on each facet, facets equally likely).
h_K(η) = ‖η‖_∞ ≤ 1. P(⟨η,θ⟩ ≥ β) ≤ P(Σ_iη_iε_iE_i ≥ βn/2) + P(ΣE_j < n/2). For |μ| ≤ ½: E e^{μη_iε_iE_i} = (1 − μ²η_i²)^{−1}
≤ e^{2μ²η_i²} (−log(1−x) ≤ 2x on [0,½]), so with μ = β/8 the first term is ≤ exp(−μβn/2 + 2μ²n) = e^{−nβ²/32}. The second is
≤ e^{n/2}E e^{−ΣE} = e^{n/2}2^{−n}. ∎

(For the cube K = [−1,1]ⁿ, τ(β) ≥ 1/(2n) + (1 − 1/n)(1 − β)/2 ≥ (1 − β)/2 for all n: no decay. Correspondingly R2 is false for
cubes, see Remark 8.1.)

## 2. The key lemma: a flow along a fixed direction

Fix θ ∈ ∂K. For c ∈ U let g_c(u) = δ(c + uθ) (u ∈ ℝ), a 1-Lipschitz function with g_c(0) = δ(c) > 0, and
u*(c) = inf{u > 0 : c + uθ ∈ Z} ∈ (0,∞] (first exit distance along θ); g_c > 0 on [0,u*), u* ≥ δ(c).

**Lemma F (flow).** Let F_t (t ≥ 0) be the flow of the Lipschitz vector field V(w) = δ(w)θ on ℝⁿ. Then:
(a) F_t(c) = c + v_c(t)θ, where v_c solves v' = g_c(v), v(0) = 0; v_c is C¹, strictly increasing, v_c(t) < u*(c) for all t,
and v_c(t) → u*(c) as t → ∞. In particular F_t(U) ⊂ U and F_t is injective on U.
(b) (Jacobian identity) For every Borel H ≥ 0 and t ≥ 0:
  ∫_U H(F_t c) · δ(F_t c)/δ(c) dc = ∫_{F_t(U)} H ≤ ∫_U H.
(c) Q_c(t) := δ(F_t c)/δ(c) satisfies ∫₀^∞ Q_c(t)dt = u*(c)/δ(c); log Q_c is Lipschitz with (log Q_c)'(t) = −s_c(t) for a.e. t,
where s_c(t) := −S_θ(F_t c) ∈ [−1,1] and S_θ(w) := limsup_{h→0}(δ(w + hθ) − δ(w))/h (a Borel function of (w,θ)); if u* < ∞ then
Q_c(t) → 0 and ∫₀^∞Q_c s_c dt = 1.

*Proof.* V is parallel to θ, so its flow moves along the lines parallel to θ, and on the line through x it is the flow Φ_t of the
one-dimensional ODE v' = g(v), g(v) = δ(x + vθ). (a) g is Lipschitz, so solutions are unique and global; zeros of g are equilibria,
so a solution started in a component I of {g > 0} stays in I and is strictly increasing; a bounded increasing solution converges to
a zero of g, which for the solution started at 0 is the first zero u* (if u* = ∞ the solution is unbounded). (b) On a component I
fix a ∈ I and G(v) = ∫_a^v dw/g(w), C¹ with G' = 1/g > 0; G(v) → +∞ as v ↑ sup I, because g is 1-Lipschitz: g(w) ≤ sup I − w if
sup I < ∞ (g vanishes there), and g(w) ≤ g(a) + (w − a) if sup I = ∞. Then G(Φ_t(v)) = G(v) + t, so Φ_t is C¹ on I, strictly increasing, with
∂_vΦ_t(v) = g(Φ_t v)/g(v). The one-dimensional change of variables gives ∫_I H(Φ_t v)·g(Φ_t v)/g(v) dv = ∫_{Φ_t(I)} H; integrate
over the components and over the lines (Fubini in the linear coordinates (x,v) ↦ x + vθ, x ∈ θ^⊥, whose Jacobian is a constant).
Joint measurability: F is continuous in (t,c) (Grönwall). (c) v_c(t) = ∫₀^t g_c(v_c) = δ(c)∫₀^tQ_c → u*. The function
t ↦ g_c(v_c(t)) is locally Lipschitz with |(d/dt)g_c(v_c(t))| ≤ v_c'(t) = g_c(v_c(t)) a.e., so g_c(v_c(t)) ≥ δ(c)e^{−t} and v_c is a
C¹ diffeomorphism of [0,T] onto [0,v_c(T)] with v_c' ≥ δ(c)e^{−T} > 0; hence g_c is differentiable at v_c(t) for a.e. t, and there
(log Q_c)' = g_c'(v_c)v_c'/g_c(v_c) = g_c'(v_c(t)) = S_θ(F_t c) ∈ [−1,1]. If u* < ∞, Q_c(t) = g_c(v_c(t))/δ(c) → g_c(u*)/δ(c) = 0,
and ∫₀^∞Q_cs_c = −∫₀^∞Q_c' = 1 (Q_c' = −Q_cs_c, |Q_c'| ≤ Q_c ∈ L¹). ∎

So the measure dc/δ(c) is invariant under F_t; this is what replaces the missing pointwise control of the geometry of U.

## 3. Proposition O (outside mass)

Let E(c,θ) be the event u*(c) ≤ δ(c)/λ (the segment from c of length δ(c)/λ in direction θ meets Z). By (P), if
c + (r/λ)δ(c)θ ∈ Z for some r ≤ 1 then E(c,θ) holds and r ≥ λu*/δ(c) ≥ λ; therefore

  (3.1) Out_λ(U) ≤ (1 − λⁿ) ∫_{∂K} |{c ∈ U : E(c,θ)}| dσ_K(θ) ≤ ∫_{∂K}|{c ∈ U : E(c,θ)}| dσ_K(θ).

(E is relatively closed in U × ∂K: E(c,θ) ⟺ min_{u∈[δ(c),δ(c)/λ]} δ(c + uθ) = 0, a continuous function of (c,θ).)

**Proposition O.** For every symmetric convex body K, λ ∈ (0,1] and open U ⊊ ℝⁿ with |U| < ∞:
(i) Out_λ(U) ≤ (8/λ) τ_K(λ/4) |U|;
(ii) if λ ∈ (4/5,1) and β := 1 − 4(1−λ)/λ ∈ (0,1), then Out_λ(U) ≤ 6(1 − λⁿ) τ_K(β) |U|.

*Proof.* Fix θ and c with E(c,θ); write Q = Q_c, s = s_c. By Lemma F(c), ∫₀^∞Q = u*/δ(c) ≤ 1/λ, ∫₀^∞Qs = 1, Q(0) = 1, Q → 0.
Let t₁ = inf{t : Q(t) ≤ ½}; then t₁ > 0, Q(t₁) = ½, Q > ½ on [0,t₁), and ∫₀^{t₁}Qs = Q(0) − Q(t₁) = ½.

(i) t₁/2 < ∫₀^{t₁}Q ≤ 1/λ, so t₁ < 2/λ. With β₀ = λ/4: ∫₀^{t₁}Q s 1{s<β₀} ≤ β₀∫₀^{t₁}Q ≤ ¼, so ∫₀^{t₁}Q s 1{s≥β₀} ≥ ¼, and
since s ≤ 1: **1_{E(c,θ)} ≤ 4∫₀^{2/λ} Q_c(t) 1{s_c(t) ≥ λ/4} dt.** Integrate over c ∈ U and use Lemma F(b) with
H = 1{−S_θ ≥ λ/4} (note s_c(t) = −S_θ(F_tc) and Q_c(t) = δ(F_tc)/δ(c); Tonelli in (c,t)):
  |{c : E(c,θ)}| ≤ 4∫₀^{2/λ}|F_t(U) ∩ {−S_θ ≥ λ/4}| dt ≤ (8/λ)|{w ∈ U : −S_θ(w) ≥ λ/4}|.
Integrate over θ ∼ σ_K (Tonelli; (w,θ) ↦ S_θ(w) is Borel, limsup over rational h) and use (R): for a.e. w ∈ U,
σ_K{θ : −S_θ(w) ≥ λ/4} = σ_K{θ : ⟨−∇δ(w),θ⟩ ≥ λ/4} ≤ τ_K(λ/4). With (3.1) this is (i).

(ii) Now ∫₀^∞Q(1 − s) = u*/δ − 1 ≤ (1−λ)/λ ≤ ¼, and Q(1 − s) ≥ 0. So ∫₀^{t₁}Q = ½ + ∫₀^{t₁}Q(1 − s) ≤ ½ + (1−λ)/λ, hence
t₁ < 1 + 2(1−λ)/λ < 3/2. Also ∫₀^{t₁}Q1{s<β} ≤ (1−β)^{−1}∫₀^{t₁}Q(1−s) ≤ ((1−λ)/λ)/(4(1−λ)/λ) = ¼ and
∫₀^{t₁}Q s 1{s<β} ≤ β∫₀^{t₁}Q1{s<β} ≤ ¼, so ∫₀^{t₁}Q1{s≥β} ≥ ∫₀^{t₁}Qs1{s≥β} ≥ ¼. Thus
1_{E(c,θ)} ≤ 4∫₀^{3/2}Q_c1{s_c ≥ β}dt, |{c : E(c,θ)}| ≤ 6|{w ∈ U : −S_θ(w) ≥ β}|, and the first inequality of (3.1) with the
same integration over θ gives (ii). ∎

## 4. R1 [PROVED, C = 29]

For λ ∈ (4/5,1): 1 − β = 4(1−λ)/λ < 5(1−λ) and, by Lemma 1.1 and Proposition O(ii),
Out_λ(U) ≤ 6(1 − λⁿ)·(5(1−λ) + 1/n)/(2(1 − e^{−1}))·|U| ≤ 4.75[5(1−λ) + (1 − λⁿ)/n]|U| ≤ 4.75·6(1−λ)|U| < 29(1−λ)|U|,
using 6/(2(1 − e^{−1})) = 3/(1 − e^{−1}) = 4.7459… < 4.75, 1 − λⁿ ≤ 1 and (1 − λⁿ)/n ≤ 1 − λ. For λ ∈ [½,4/5]:
Out_λ(U) ≤ |U| ≤ 5(1−λ)|U| (trivially, the fraction is ≤ 1). Hence **Out_λ(U) ≤ 29(1−λ)|U| for all n, K, λ ∈ [½,1), U.** ∎
(The factor 1 − λⁿ absorbs the 1/n term of Lemma 1.1, which is genuinely present: for the cube each facet carries cone measure
1/(2n), on which ⟨e_i,θ⟩ = 1.)

## 5. R2 [PROVED]

By Proposition O(i) with Lemmas 1.2 and 1.3, for every λ ∈ (0,1), every n and every open U ⊊ ℝⁿ with |U| < ∞:
- K = B₂ⁿ: Out_λ(U) ≤ ω_n(λ)|U|, ω_n(λ) = (8/λ)exp(−nλ²/32);
- K = B₁ⁿ: Out_λ(U) ≤ ω_n(λ)|U|, ω_n(λ) = (8/λ)(exp(−nλ²/512) + exp(−0.19n)).
Both tend to 0 as n → ∞ for fixed λ. ∎ (Proposition O(i) shows more generally: ω_n → 0 for any sequence of bodies K_n whose cone
measures concentrate linear functionals, i.e. τ_{K_n}(β) → 0 for each fixed β ∈ (0,1].)

## 6. R3 [PROVED, η = min{1, ε²/(8A_K²), ε/(2ω)}]

Let 0 ≤ f ∈ L^p, f ≠ 0, M = M_λ, U_t = {Mf > t}, E_t = {f > t}, Φ(t) = ∫(f − t)₊, I(t) = ∫_{U_t}(t − f)₊², ρ = ρ_{U_t,K,λ},
γ = γ_n(λ), A = A_K. Fix t with U_t ≠ ∅ (otherwise Φ(t) = 0 by (LS) and all terms below vanish).
By (T) and (LS): ∫fρ = ∫_{U_t}⟨f⟩_{S_λ(c)}dc ≤ t|U_t| = t∫ρ < ∞, so ∫(f − t)ρ ≤ 0. Split ℝⁿ = U_t ∪ Z_t:
∫_{U_t}(f − t)ρ ≤ ∫_{Z_t}(t − f)ρ ≤ t∫_{Z_t}ρ = t·Out_λ(U_t) ≤ tω|U_t| (f ≥ 0; hypothesis of R3 applied to the open set U_t).
Since (f − t)₊ = 0 a.e. off U_t and ρ ≥ γ on U_t (Cov): γΦ(t) ≤ ∫_{U_t}(f − t)₊ρ ≤ ∫_{U_t}(t − f)₊ρ + tω|U_t|, and by Cauchy–
Schwarz and (L2): ∫_{U_t}(t − f)₊ρ ≤ A|U_t|^{1/2}I(t)^{1/2}. So for every t > 0:

  γΦ(t) ≤ A|U_t|^{1/2}I(t)^{1/2} + ωt|U_t|.

Multiply by t^{p−2} = t^{(p−1)/2}t^{(p−3)/2}, integrate over t > 0, Hölder in t; with ∫₀^∞t^{p−2}Φ = ‖f‖_p^p/(p(p−1)),
∫₀^∞t^{p−1}|U_t| = ‖Mf‖_p^p/p and (Tonelli, M f ≥ f a.e., (t − f)² ≤ t²) ∫₀^∞t^{p−3}I(t)dt = ∫∫_{f}^{Mf}t^{p−3}(t − f)²dt dx
≤ (‖Mf‖_p^p − ‖f‖_p^p)/p, and X := ‖Mf‖_p^p/‖f‖_p^p ∈ [1,∞):

  γ/(p − 1) ≤ A√(X(X − 1)) + ωX.

If X < 1 + η with η = min{1, ε²/(8A²), ε/(2ω)}, then A√(X(X−1)) < A√(2η) ≤ ε/2 and ωX < ω + ωη ≤ ω + ε/2, so the right side
is < ω + ε = γ/(p − 1), a contradiction. Hence **c_K(n,p,λ) ≥ 1 + η**; η depends only on (ε, ω, A_K), is non-decreasing in ε and
non-increasing in ω and A_K. If strict monotonicity is wanted: η″ := ε²/(ε² + 8A_K² + 2ωε) = 1/(1 + 8A_K²/ε² + 2ω/ε) ≤ η is
strictly increasing in ε and strictly decreasing in ω and A_K, and c_K(n,p,λ) ≥ 1 + η″. ∎

## 7. R4 and R5 [PROVED]

**R4.** Fix λ ∈ (0,1], p ∈ (1,∞), and K_n = B₂ⁿ or K_n = B₁ⁿ. λ = 1 is paper Theorem E(b): c_K(n,p,1) ≥ 1 + 1/(1 + 64A₀²(p−1)²)
for every n and every symmetric K. For λ < 1 put ε₀ = λ/(2(1+λ)(p−1)) and let N = N(λ,p) be such that ω_n(λ) ≤ ε₀ for n ≥ N
(R2): for balls N = ⌈(32/λ²)log(8/(λε₀))⌉; for B₁ⁿ N = ⌈(512/λ²)log(16/(λε₀))⌉ (then each of e^{−nλ²/512}, e^{−0.19n} is
≤ λε₀/16, as λ²/512 < 0.19). For n ≥ N: γ_n(λ) > λ/(1+λ) gives ε = γ_n(λ)/(p−1) − ω_n(λ) > 2ε₀ − ε₀ = ε₀, and ε/(2ω_n) ≥ ½;
with A_{K_n} ≤ A₀ (Bourgain; K_n is a symmetric convex body), R3 gives
c_{K_n}(n,p,λ) ≥ 1 + min{½, ε₀²/(8A₀²)} =: 1 + η₀(λ,p). For the finitely many n < N, IJN Theorem 1 applied to the body K_n gives
ε*_{K_n}(n,p,λ) > 0 (checked in §9). Hence inf_n ε*_{K_n}(n,p,λ) ≥ min{(1+η₀)^{1/p} − 1, min_{n<N} ε*_{K_n}(n,p,λ)} > 0. ∎
(The same argument proves R4 for every sequence of symmetric convex bodies K_n ⊂ ℝⁿ with τ_{K_n}(β) → 0 for each β ∈ (0,1].)

**R5.** Let λ_p = max{½, 1 − 1/(174(p−1))}. For λ ∈ [λ_p,1): R1 gives ω = 29(1−λ) ≤ 1/(6(p−1)); γ_n(λ) > λ/(1+λ) ≥ ⅓, so
ε > 1/(3(p−1)) − 1/(6(p−1)) = 1/(6(p−1)) ≥ ω, and R3 with A_K ≤ A₀ gives c_K(n,p,λ) ≥ 1 + min{½, 1/(288A₀²(p−1)²)} for every n and
every K. For λ = 1, paper Theorem E(b) (= Corollary everyp) gives c_K ≥ 1 + 1/(1 + 64A₀²(p−1)²). Hence
inf_{n,K}ε*_K(n,p,λ) > 0 for all λ ∈ [λ_p,1]. ∎
(λ_p does not depend on n. By contrast, paper Theorem H(a) combined with Theorem E(b) gives a positive lower bound only when
((1+λ)/2)ⁿ(1 + ε*(n,p,1)) > 1, i.e. for 1 − λ ≲ (2/(np))log(1 + 1/(1+64A₀²(p−1)²)), a threshold that tends to 1 as n → ∞.)

## 8. Remarks

**8.1 (cubes: R1 is sharp in order, R2 fails).** K = [−1,1]ⁿ, U = (−1,1)ⁿ. For c ∈ U, δ(c) = 1 − ‖c‖_∞; let i* be a coordinate with
|c_{i*}| = ‖c‖_∞, say c_{i*} = 1 − δ. The interval c_{i*} + (δ/λ)[−1,1] has at most the length δ + δ/λ inside [−1,1], i.e. at most
the fraction (1+λ)/2 of its length; since S_λ(c) is a product of intervals, |S_λ(c) ∩ U|/|S_λ(c)| ≤ (1+λ)/2. Hence
Out_λ(U) ≥ ½(1−λ)|U| in every dimension. So the order 1−λ in R1 cannot be improved (C ≥ ½), and for cubes there is no
ω_n(λ) → 0: R2 cannot be extended to cubes, and question (a) for cubes with λ < λ_p is not reached by this method.
(Monte Carlo, §10: the cube ratio is ≈ 0.60, 0.33, 0.053 for λ = 0.25, 0.5, 0.9, flat in n from 2 to 1000.)

**8.2 (consistency).** (i) At fixed n, ε*(n,p,λ) → 0 as λ → 0 is necessary (IJN, §1; paper Theorem H(b)). Here N(λ,p) → ∞ and
η₀(λ,p) ≍ λ²/(A₀²(p−1)²) → 0 as λ → 0, as they must. (ii) Paper Theorem H(b) bounds ε*_ball(n,p,λ) ≤ ϑ_n(λ) − 1 with
ϑ_n(λ) ≥ 1 + (n−2)λ for small λ; this does not decay in n at fixed λ, so it is compatible with R4. (iii) The paper states that
lower bounds independent of n for fixed λ ∈ (0,1) and p ≥ 1+λ were open; R4 settles this for balls and B₁ⁿ, R5 for every body
when λ ≥ λ_p.

**8.3 (where the hypotheses enter).** Central symmetry: δ is 1-Lipschitz for ‖·‖; (Cov); Bourgain; evenness of the section
function in Lemma 1.1; the Taylor step of IJN Lemma 1 (§9). |U| < ∞: finiteness of Out_λ(U) and of ∫ρ. λ > 0: S_λ(c) is
defined, U_t is open, and two steps of IJN Lemma 1 (§9). Convexity: Brunn–Minkowski in Lemma 1.1; the transport and coverage
results of the paper.

## 9. IJN Theorem 1 (used only in R4, for finitely many n) — hypothesis check

*Statement (IJN Theorem 1).* Fix p ∈ (1,∞), n ≥ 1, λ ∈ (0,1] and a centrally symmetric convex body K (compact, convex, int K ≠ ∅;
𝒦 = translates of dilates of K). There is A(n,p,λ) > 1 with ‖M_λ f‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ). The proof also lets A
depend on K (through the dichotomy lemma); this is harmless for R4, where one body K_n is fixed in each dimension.

Every step of IJN §3 and of the appendix, with the hypotheses it uses:

(a) *Reduction to f ∈ C_c^+.* At fixed n, M_λ ≤ M₁ is bounded on L^p and |M_λ f − M_λ g| ≤ M_λ|f − g|, so ‖M_λ f_k‖_p → ‖M_λ f‖_p
when f_k → f in L^p. ✓

(b) *Besicovitch for 𝒦* (IJN Lemma bcl; Füredi–Loeb: valid for the balls of any norm on ℝⁿ, B(n) ≤ 5ⁿ). It needs bounded centres
and bounded diameters: for f ∈ C_c^+ and t > 0, a set S ∈ 𝒦 with ⟨f⟩_S = t meets supp f and has |S| ≤ ‖f‖₁/t. ✓

(c) *f(x) > t ⇒ ψ(x,t) ≥ 1.* s ↦ ⟨f⟩_{x+sK} is continuous on (0,∞), tends to f(x) as s → 0 (f continuous) and to 0 as s → ∞, so
x is the centre of a set of 𝒦(t), and the Besicovitch subfamily covers all such centres. ✓

(d) *(vspomnil), for every selected set S (not only those of the first subfamily).* If x ∈ S then x ∈ λ(λ^{−1}S) and
⟨f⟩_{λ^{−1}S} ≥ λⁿ⟨f⟩_S = λⁿt, so S ⊂ {M_λ f ≥ λⁿt}. Uses only λ > 0, f ≥ 0 and S ⊂ λ^{−1}S (same centre). ✓

(e) *Dichotomy (IJN Lemma 1).* For every ε ∈ (0,1) there is η = η(ε,λ,n,K) > 0 such that for every S ∈ 𝒦 and every
0 ≤ f ∈ L¹_loc, either ∫_S M_λ f ≥ (1+η)∫_S f, or M_λ f ≥ (1−ε)⟨f⟩_S on (1−ε)S. Steps:
- Affine invariance of 𝒦 and M_λ: fix K₀ = c₀ + r₀K with |K₀| = 1. ✓
- Replacing f_j by χ_{K₀}f_j/∫_{K₀}f_j keeps both failing properties, because M_λ(χf) ≤ M_λ f and the average over K₀ is
  unchanged (∫_{K₀}f_j > 0, since otherwise the second alternative holds trivially). ✓
- Stein's L log L (IJN appendix lemma): ∫_{K₀}f log⁺f ≤ 4ⁿB(n)∫_{K₀}M₀f for f supported in K₀ with ⟨f⟩_{K₀} = 1. The proof uses
  only three facts. Besicovitch. The inclusion S ⊂ x + 2rK for x ∈ S = c + rK, which uses K = −K. And |S ∩ K₀| ≥ 2^{−n}|S| for
  S = x + rK with x ∈ K₀ and r ≤ r₀: the translate x + (r/2)(c₀ − x)/r₀ + (r/2)K of ½S lies in both sets, by convexity. So it is
  valid for every symmetric K, and M₀ ≤ M_λ. ✓
- Uniform integrability, then Dunford–Pettis: f_j ⇀ f weakly in L¹(K₀), with ∫_{K₀}f = 1. ✓
- liminf_j M_λ f_j ≥ M_λ f everywhere, since each ⟨f_j⟩_S → ⟨f⟩_S (test function χ_{S∩K₀} ∈ L^∞). Then Fatou gives
  ∫_{K₀}M_λ f ≤ 1. Fatou applies because M_λ g is lower semicontinuous for λ > 0, hence Borel. Combined with M_λ f ≥ f a.e.
  (Lebesgue differentiation for the regular family x + rK), this gives M_λ f = f a.e. on K₀. ✓
- Smoothing: M_λ(f*φ_r) ≤ φ_r * M_λ f pointwise (translation invariance), and the right side equals f_r on
  K_r = {x ∈ K₀ : dist(x,∂K₀) > r}. Since f_r is continuous, M_λ f_r ≥ f_r, so M_λ f_r = f_r on K_r. ✓
- If f is not a.e. constant on K₀, then for small r there is x₀ ∈ K_r with ∇f_r(x₀) ≠ 0. For small s and every
  z ∈ x₀ + λsK ⊂ K_r: f_r(z) = M_λ f_r(z) ≥ ⟨f_r⟩_{x₀+sK} = f_r(x₀) + O(s²). The first-order term vanishes because x₀ + sK is
  centred at x₀, so central symmetry is used here. (IJN write ⟨f⟩_{sK'}; it should be ⟨f_r⟩_{sK'}.) Now take
  z = x₀ − λsκ∇f_r(x₀)/|∇f_r(x₀)|, with κB₂ⁿ ⊂ K. Then f_r(z) = f_r(x₀) − λsκ|∇f_r(x₀)| + O(s²), a contradiction for small s.
  **This step needs λ > 0**; for λ = 0 the conclusion is false, since M₀ has superharmonic fixed points. ✓
- Hence f = 1 a.e. on K₀. Cover the compact set (1−ε₀)K₀ by finitely many open sets x_ℓ + λε₀·int(K₀ − c₀) with
  x_ℓ ∈ (1−ε₀)K₀. Then K_ℓ := x_ℓ + ε₀(K₀ − c₀) ⊂ K₀ by convexity, and the dilates λK_ℓ cover (1−ε₀)K₀. Since ⟨f_j⟩_{K_ℓ} → 1,
  M_λ f_j ≥ 1 − ε₀ on (1−ε₀)K₀ for large j, a contradiction. (IJN write (1−ε)K₀; it is (1−ε₀)K₀.) **Needs λ > 0.** ✓

(f) *Final computation.* There are two defects; neither affects the conclusion.
- The factor λ^{−n(p−1)} is misplaced. From ψ₁ ≤ B(n) and (d), ∫₀^{λ^{−n}M_λ f}ψ₁t^{p−2}dt ≤ B(n)λ^{−n(p−1)}(M_λ f)^{p−1}/(p−1),
  so λ^{−n(p−1)} multiplies, whereas IJN put it in the denominator. In the final constant, p/(η(p−1)λ^{−n(p−1)}) should read
  pλ^{−n(p−1)}/(η(p−1)). It is still a finite positive constant.
- IJN integrate ψ(x,t) = Σ_jχ_{K_{t,j}}(x) over (x,t) ∈ ℝⁿ × (0,∞). The selection is made separately for each t, and the joint
  measurability of ψ is not addressed. *Repair:* a per-level version that integrates only measurable functions of t.
  Write ψ = ψ₁ + ψ₂ (the first and second alternatives of (e)), ψ₂^ε = Σ_{second}χ_{(1−ε)S}, and B = B(n). Let
  Φ(t) = ∫(f − t)₊ and G(t) = ∫_{M_λf ≥ λⁿt}(M_λ f − f). Then for every t > 0:
    Φ(t) ≤ ∫ψ(f−t)₊ = ∫ψ(t−f)₊ ≤ t∫ψ₁ + ∫ψ₂^ε(t−f)₊ + t(1−(1−ε)ⁿ)∫ψ₂
         ≤ (B/η)G(t) + B∫_{M_λf ≥ (1−ε)t}(t−f)₊ + (1−(1−ε)ⁿ)Bt|{M_λ f ≥ λⁿt}|.
  This uses the following facts:
  - every selected S has ∫_S(f − t) = 0;
  - ψ ≥ 1 on {f > t} (c);
  - the first alternative gives ηt|S| ≤ ∫_S(M_λ f − f);
  - ψ₂ − ψ₂^ε ≥ 0 and ∫(ψ₂ − ψ₂^ε) = (1 − (1−ε)ⁿ)∫ψ₂;
  - the second alternative makes ψ₂^ε vanish off {M_λ f ≥ (1−ε)t};
  - by (d), ψ vanishes off {M_λ f ≥ λⁿt};
  - ψ ≤ B and M_λ f ≥ f.

  Multiply by t^{p−2} and integrate, using Tonelli and (a−b)a^{p−1} ≤ a^p − b^p for a ≥ b ≥ 0. With
  X = ‖M_λ f‖_p^p/‖f‖_p^p:
    1/(p(p−1)) ≤ (Bλ^{−n(p−1)}/(η(p−1)))(X − 1) + (B/p)((1−ε)^{−p}X − 1) + (B/p)(1 − (1−ε)ⁿ)λ^{−np}X.
  Suppose X ≤ 2. Choose ε = ε(n,p,λ) with (1−ε)^{−p} − 1 + (1 − (1−ε)ⁿ)λ^{−np} ≤ 1/(4B(p−1)), and let η = η(ε,λ,n,K) come
  from (e). Then X − 1 ≥ (2p(p−1))^{−1}/(Bλ^{−n(p−1)}/(η(p−1)) + B/p) > 0. Hence X ≥ 1 + min{1, that}.

*Conclusion.* IJN Theorem 1 holds for every n, every centrally symmetric convex body K and every λ ∈ (0,1]. The constant A depends
on (n,p,λ,K). For λ = 1 it also follows from IJN §2, or from paper Theorem E. λ > 0 is used in (d) and twice in (e). This is all
that R4 needs: for each of the finitely many n < N(λ,p), ε*_{K_n}(n,p,λ) ≥ A(n,p,λ,K_n) − 1 > 0.

## 10. Numerical evidence (not used in any proof)

Code: `code/check_ray_flow.py` and `code/mc_outside_mass.py`. Each run used one thread and took under 80 s. Their outputs are in
`code/*_out.txt`.
- **Per-ray inequalities of Proposition O.** I tested 96,000 random piecewise-linear 1-Lipschitz profiles g with g(0) = 1 and
  first zero ≤ 1/λ, for λ ∈ {0.05, 0.1, 0.25, 0.5, 0.8, 0.9, 0.97, 0.995}. The profiles were of three kinds: generic, with
  plateaus and steep drops, and mostly efficient descent. The flow was solved exactly on each piece. The minimum of
  ∫₀^{2/λ}Q1{s ≥ λ/4} was 0.630 (proved: ≥ ¼). For λ ≥ 0.8 the minimum of ∫₀^{3/2}Q1{s ≥ β} was 0.536 (proved: ≥ ¼). The 1D
  Jacobian identity ∂Φ_t/∂v₀ = g(Φ_t v₀)/g(v₀) held with median relative error 1e−10 in 200 cases.
- **Out_λ(U)/|U| by Monte Carlo**, 40,000 samples, with U the unit ball of the same norm as K:

  | Body | λ | n = 2 | n = 10 | n = 50 | n = 200 | n = 1000 |
  |---|---|---|---|---|---|---|
  | Euclidean ball | 0.5 | 0.294 | 0.078 | 0.0001 | 0 | 0 |
  | B₁ⁿ | 0.5 | 0.326 | 0.166 | 0.0067 | 0 | 0 |
  | cube | 0.5 | 0.327 | 0.334 | 0.334 | 0.332 | 0.330 |
  | cube | 0.9 | 0.053 | 0.053 | 0.053 | 0.052 | 0.051 |

  The ball and B₁ⁿ ratios decay, as R2 predicts. The cube ratio is flat in n and at least (1−λ)/2, as Remark 8.1 predicts. All
  values are ≤ 29(1−λ), as R1 predicts.

## 11. Access disclosure

- **Files read.** Only the eight allowed files at the top level of `/tmp/n029_blindF/`, listed in the header. I also re-read my
  own report in `out2/`.
- **Directory listing.** At the start I ran one `ls -la /tmp/n029_blindF/` (names and sizes only) and `wc -l` on the allowed files.
  Besides the allowed files, the listing showed the subdirectory name `out`. I never opened, listed or searched it, and I saw no
  file name or content from it.
- **Searches.** Content searches were restricted to `paper_v4_main.tex` and `IJN_source.tex`. The search tool's output wrapper
  prints the default workspace path (`/workspace`) as metadata. Nothing under `/workspace` was opened, listed or searched.
- **Context compaction.** My working context was summarized once during the task. The summary held only material from the
  allowed files and my own work.
- **Other commands.** `date`, a Python version check, `mkdir` of `out2/code`, and running the two scripts above.
- **Writes and git.** I wrote only to `/tmp/n029_blindF/out2/` (this report and `code/`). I ran no git commands.
- **Outside text.** I saw no text from files other than the allowed ones.
- **Names.** No company names appear in any file I wrote.
