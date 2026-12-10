# Blind reconstruction B (level 1) — poincare-cube-lp (N205), second pass

Role: blind reconstructor, level 1. Read: `targets/ROLES.md`, `blind_statements_B.md`, `NOTE.md`, `AUDIT.md` (first pass only),
`paper/poincare-cube-lp/main.tex` (κ_p^G, Problem prob:gauss, and the cube lemmas). Not read: `constructor_B.md`, `code_B/`,
`audit_hostile_B.md`, `code_hostile_B/`, second-pass sections of `AUDIT.md`. Code: `code_blind_B/`.

Notation as in `blind_statements_B.md`: γ_n, Z ~ γ_1, δ = 2 − p, Ent_p(u) = ∫|u|^p − |∫u|^p, Φ_p(u) = ∫|∇u|^p − Ent_p(u).
Also φ = standard normal density, φ_N its product on ℝ^N, Φ̄(s) = γ_1((s,∞)), I = φ∘Φ̄^{-1} on (0,1), I(0) = I(1) = 0 (the
Gaussian isoperimetric profile; I(y) = φ(Φ^{-1}(y)) by symmetry, and (Φ̄^{-1})′(y) = −1/I(y)).

## Summary (level 1)
| | status | extra hypotheses | constants: mine vs claimed |
|---|---|---|---|
| R1 | **proved** | none (1 < p < ∞, sign-changing allowed) | — |
| R3 | **proved conditionally on R2** (immediate from R1 + R2) | R2 | same p₀ as R2 |
| R2 | **not reconstructed** | — | numerics: inf ratio = 1 + 0.349δ (p = 1.9) … 1 + 0.363δ (p = 1.99); claimed p₀ = 2 − 10⁻⁶ and c = 0.00285 consistent |
| R5 | **proved** | none | 0.205δ on [1.9, 2) (δ/2 for \|a\| ≥ 1) vs claimed 0.0228δ; true min 0.3468δ at p = 1.9, a = 0 |
| R4 | **proved** on [1.769, 2] | none (no monotonicity) | Ent_p ≤ 0.886 E\|ψ′\|^p vs claimed Ent_p ≤ E\|ψ′\|^p; method suggests down to p ≈ 1.5 |

Isoperimetric/coarea inputs for R1: Bobkov's functional Gaussian isoperimetric inequality (for C^∞ functions with values in
[0,1]) and the coarea formula for C¹ functions without critical points; critical points are removed by adding an independent
Gaussian coordinate (v_ε = u(x) + εy). No discrepancy found with any claimed statement or constant; R2 (hence R3) remains
unverified by this reconstruction. Verdict for R2/R3: INCONCLUSIVE at level 1.

## R1 (dimension reduction) — PROVED (no extra hypotheses)

### Results used (exact statements)
- **(GI) Gaussian isoperimetry, functional form (Bobkov).** For every N ≥ 1 and every C¹ function f : ℝ^N → [0,1],
  I(∫f dγ_N) ≤ ∫ (I(f)² + |∇f|²)^{1/2} dγ_N (the right side may be +∞).
  [S. G. Bobkov, *An isoperimetric inequality on the discrete cube, and an elementary proof of the isoperimetric inequality in
  Gauss space*, Ann. Probab. 25 (1997) 206–214; equivalent to the Sudakov–Tsirelson (1974) / Borell (1975) inequality
  γ_N^+(A) ≥ I(γ_N(A)).] We use it only for C^∞ f, and only in the weakened form I(∫f) ≤ ∫I(f) + ∫|∇f| (as √(x²+y²) ≤ x+y).
- **(CA) Coarea formula for C¹ functions without critical points.** If v ∈ C¹(ℝ^N) and ∇v(x) ≠ 0 for every x, then for every
  Borel g : ℝ^N → [0,∞], the map t ↦ ∫_{v^{-1}(t)} g dH^{N−1} is Borel and ∫_{ℝ^N} g|∇v| dx = ∫_ℝ (∫_{v^{-1}(t)} g dH^{N−1}) dt.
  [Special case of Federer's coarea formula for locally Lipschitz maps (Federer 1959; Evans–Gariepy, Thm 3.11, applied on balls
  and summed); for C¹ v with ∇v ≠ 0 it is Fubini in local coordinates straightening the level sets plus a partition of unity.]
- Real analysis only otherwise: Lebesgue differentiation, Hölder, dominated/monotone convergence, weak compactness of bounded
  sets in L^p(J), 1 < p < ∞. No sets of finite perimeter, no Sard theorem, no equality cases are needed.

### Step 0: the rearrangement
For Borel u on (ℝ^n, γ_n) let μ_u(t) = γ_n(u > t) (nonincreasing, right-continuous) and
u^♯(s) = inf{t : μ_u(t) ≤ Φ̄(s)}, s ∈ ℝ. By right-continuity {t : μ_u(t) ≤ Φ̄(s)} = [u^♯(s), ∞), so u^♯(s) > t ⟺ μ_u(t) > Φ̄(s),
hence γ_1(u^♯ > t) = μ_u(t) for all t: u^♯ is nondecreasing and equimeasurable with u. In particular ∫|u^♯|^p dγ_1 = ∫|u|^p dγ_n,
∫u^♯ dγ_1 = ∫u dγ_n, **Ent_p(u^♯) = Ent_p(u)** (sign changes are irrelevant: the law of u itself is rearranged), and u^♯ is
non-constant iff u is.

**Lemma 0.1 (stability).** If u_k → u in γ_n-probability, then u_k^♯(s) → u^♯(s) at every continuity point s of u^♯ (all but
countably many s). *Proof.* μ_{u_k}(t) → μ_u(t) at continuity points t of μ_u. Let t_0 = u^♯(s), η > 0, and pick continuity
points t_1 ∈ (t_0 − η, t_0), t_2 ∈ (t_0, t_0 + η) of μ_u. Then μ_u(t_1) > Φ̄(s). Also μ_u(t_2) < Φ̄(s): otherwise μ_u ≡ Φ̄(s) on
[t_0, t_2], so u^♯(s″) ≥ t_2 for every s″ > s, contradicting continuity of u^♯ at s. For large k, μ_{u_k}(t_1) > Φ̄(s) > μ_{u_k}(t_2),
i.e. t_1 ≤ u_k^♯(s) ≤ t_2. ∎

**Lemma 0.2 (lower semicontinuity).** Let 1 < p < ∞, ψ_k, ψ : ℝ → ℝ with ψ_k ∈ W^{1,1}_loc, ψ_k → ψ a.e., and
Λ := liminf_k ∫|ψ_k′|^p dγ_1 < ∞. Then ψ has a locally absolutely continuous representative and ∫|ψ′|^p dγ_1 ≤ Λ.
*Proof.* Pass to a subsequence realizing Λ. On J_M = (−M, M), φ ≥ φ(M) > 0, so (ψ_k′) is bounded in L^p(J_M); by reflexivity and a
diagonal argument a further subsequence has ψ_k′ ⇀ h weakly in L^p(J_M) for every M (the limits agree on overlaps). For a.e.
s_0 < s (points of convergence), ψ(s) − ψ(s_0) = lim ∫_{s_0}^s ψ_k′ = ∫_{s_0}^s h (test against 1_{[s_0,s]} ∈ L^{p′}), so ψ is a.e.
equal to a locally AC function with derivative h. The functional h ↦ ∫_{J_M}|h|^p φ is convex and strongly continuous on
L^p(J_M), hence weakly l.s.c.: ∫_{J_M}|h|^p φ ≤ liminf ∫_{J_M}|ψ_k′|^p φ ≤ Λ. Let M → ∞. ∎

### Step 1: smooth functions without critical points and with a positive continuous law density
**Lemma 1.** Let N ≥ 1, 1 < p < ∞, v ∈ C^∞(ℝ^N) with ∇v ≠ 0 everywhere, |∇v| ∈ L^p(γ_N), and suppose the law of v under γ_N has a
continuous density ρ > 0 on ℝ. Then v^♯ ∈ C¹, (v^♯)′ > 0 and ∫|(v^♯)′|^p dγ_1 ≤ ∫|∇v|^p dγ_N.

*Proof.* μ(t) := μ_v(t) = ∫_t^∞ ρ is C¹ with μ′ = −ρ < 0 and values in (0,1). T := Φ̄^{-1}∘μ is a C¹ increasing bijection ℝ → ℝ with
T′(t) = ρ(t)/I(μ(t)) > 0, and v^♯(s) = inf{t : T(t) ≥ s} = T^{-1}(s); so ψ := v^♯ ∈ C¹, ψ′(T(t)) = 1/T′(t).
Put, for t ∈ ℝ (all integrals over v^{-1}(t) w.r.t. dH^{N−1}):
 m(t) = ∫ φ_N |∇v|^{-1}, P(t) = ∫ φ_N, G(t) = ∫ φ_N |∇v|^{p−1}.
(a) (CA) with g = 1_{v>t} φ_N |∇v|^{-1}: μ(t) = ∫_t^∞ m, hence m = ρ a.e.
(b) Fix t, h ∈ (0,1); let θ ∈ C^∞(ℝ) be nondecreasing, θ = 0 on (−∞,t], θ = 1 on [t+h,∞), 0 ≤ θ′ ≤ (1+h)/h, and f = θ∘v. By (GI),
 I(∫f dγ_N) ≤ ∫I(f) dγ_N + ∫θ′(v)|∇v| dγ_N ≤ (2π)^{-1/2} γ_N(t < v < t+h) + ((1+h)/h) ∫_t^{t+h} P(τ) dτ,
 using I(0) = I(1) = 0, I ≤ (2π)^{-1/2}, and (CA) with g = θ′(v)φ_N. Since μ(t+h) ≤ ∫f ≤ μ(t), μ and I are continuous, and
 P ∈ L¹(ℝ) (∫P = ∫|∇v| dγ_N < ∞ by (CA)), letting h ↓ 0 at Lebesgue points of P gives **I(μ(t)) ≤ P(t) for a.e. t**.
(c) Hölder on (v^{-1}(t), φ_N dH^{N−1}) with exponents p′ = p/(p−1) and p: P = ∫|∇v|^{-1/p′}|∇v|^{1/p′} ≤ m^{1/p′} G^{1/p}.
 So for a.e. t (where also m(t) = ρ(t) ∈ (0,∞)): G(t) ≥ P(t)^p m(t)^{1−p} ≥ I(μ(t))^p ρ(t)^{1−p}.
(d) (CA) with g = φ_N|∇v|^{p−1}: ∫|∇v|^p dγ_N = ∫_ℝ G ≥ ∫_ℝ I(μ)^p ρ^{1−p} dt.
(e) Substituting s = T(t): ∫|ψ′(s)|^p φ(s) ds = ∫ T′(t)^{1−p} φ(T(t)) dt = ∫ (ρ/I(μ))^{1−p} I(μ) dt = ∫ I(μ)^p ρ^{1−p} dt,
 since φ(T(t)) = φ(Φ̄^{-1}(μ(t))) = I(μ(t)). Combine with (d). ∎

### Step 2: smooth u, by adding an independent Gaussian coordinate
Let u ∈ C^∞(ℝ^n), u, |∇u| ∈ L^p(γ_n). For ε ∈ (0,1] put v_ε(x,y) = u(x) + εy on ℝ^{n+1}. Then ∇v_ε = (∇u, ε) never vanishes,
|∇v_ε| = (|∇u|² + ε²)^{1/2} ∈ L^p(γ_{n+1}), and the law of v_ε is (law of u) ∗ N(0,ε²), with continuous density
ρ_ε(t) = ∫ ε^{-1}φ((t − u(x))/ε) dγ_n(x) > 0. Lemma 1: ∫|(v_ε^♯)′|^p dγ_1 ≤ ∫(|∇u|² + ε²)^{p/2} dγ_n → ∫|∇u|^p dγ_n (dominated
convergence). As ε → 0, v_ε → u(x) in L^p(γ_{n+1}), hence in probability, and u(x) has the same law on (ℝ^{n+1}, γ_{n+1}) as u on
(ℝ^n, γ_n), so the same rearrangement u^♯. Lemmas 0.1 and 0.2 give u^♯ ∈ W^{1,1}_loc and ∫|(u^♯)′|^p dγ_1 ≤ ∫|∇u|^p dγ_n.

### Step 3: general u ∈ W^{1,p}(γ_n)
C_c^∞(ℝ^n) is dense in W^{1,p}(γ_n) for the norm (∫|u|^p + ∫|∇u|^p)^{1/p}: with χ_R(x) = χ(x/R) (χ ∈ C_c^∞, χ = 1 on B_1,
0 ≤ χ ≤ 1), χ_R u ∈ W^{1,1}_loc, ∇(χ_R u) = χ_R∇u + u∇χ_R, |∇χ_R| ≤ C/R, so χ_R u → u in W^{1,p}(γ_n) (dominated convergence);
χ_R u is supported in B_{2R}, where φ_n is bounded above and below, so mollification converges in W^{1,p}(γ_n). Take u_k ∈ C_c^∞
with u_k → u in W^{1,p}(γ_n). Step 2: ∫|(u_k^♯)′|^p ≤ ∫|∇u_k|^p → ∫|∇u|^p; u_k → u in probability; Lemmas 0.1, 0.2 give
**u^♯ ∈ W^{1,p}(γ_1) (as ∫|u^♯|^p dγ_1 = ∫|u|^p dγ_n < ∞) and ∫|(u^♯)′|^p dγ_1 ≤ ∫|∇u|^p dγ_n.** ∎

### Consequence
Let κ_{p,n}^p = inf{∫|∇u|^p dγ_n / Ent_p(u) : u ∈ W^{1,p}(γ_n) non-constant} (Ent_p(u) > 0 for non-constant u by strict convexity).
Functions of x_1 alone give κ_{p,n} ≤ κ_{p,1}; Step 3 with Ent_p(u^♯) = Ent_p(u) gives that κ_{p,n}^p ≥ the infimum of the same
ratio over nondecreasing non-constant ψ ∈ W^{1,p}(γ_1). Hence **κ_{p,n} = κ_{p,1} for all n, and the infimum may be taken over
nondecreasing functions of one variable**, for every 1 < p < ∞, sign-changing u allowed. In particular Φ_p(u) ≥ Φ_p(u^♯) for all u.
Where p > 1 is used: Hölder in (c) and reflexivity in Lemma 0.2 (for p = 1 one would get a BV statement instead).

Comparison: R1 as stated is reconstructed exactly, with no extra hypotheses.

## R3 (from R1 and R2) — PROVED CONDITIONALLY ON R2 (see the R2 section for its status)
Let p ∈ [p₀, 2) with p₀ > 1 the exponent of R2, n ≥ 1, φ ∈ W^{1,p}(γ_n). By R1, φ^♯ ∈ W^{1,p}(γ_1), Ent_p(φ^♯) = Ent_p(φ) and
∫|(φ^♯)′|^p dγ_1 ≤ ∫|∇φ|^p dγ_n, so Φ_p(φ) ≥ Φ_p(φ^♯) ≥ 0 by R2 applied to ψ = φ^♯. Nothing else is needed: R2 is only needed for
nondecreasing ψ (and R1 with n = 1 reduces every ψ ∈ W^{1,p}(γ_1) to that case). Same p₀ as R2.

## R5 (affine functions) — PROVED, with constant 0.205 (claimed 0.0228)
**Claim.** For p ∈ [1.9, 2) and every a ∈ ℝ, A(a,p) := 1 + |a|^p − E|a+Z|^p ≥ 0.205 δ. (Φ_p(a + x) = A(a,p), since the derivative
is 1 and E(a+Z) = a.) More precisely A(a,p) ≥ δ/2 for |a| ≥ 1 and A(a,p) ≥ δ((2−γ−log 2)/2 − 1.6 δ) for |a| ≤ 1, any δ ∈ (0, 0.1].

*Proof.* Let X = (a+Z)², so E|a+Z|^p = E X^{p/2} and EX = 1 + a².
(i) |a| ≥ 1: t ↦ t^{p/2} is concave, so E X^{p/2} ≤ (1+a²)^{p/2} = |a|^p(1 + a^{−2})^{p/2} ≤ |a|^p(1 + (p/2)a^{−2}) (Bernoulli), hence
 A ≥ 1 − (p/2)|a|^{−δ} ≥ 1 − p/2 = δ/2.
(ii) |a| ≤ 1: X^{p/2} = X e^{−y}, y = (δ/2) log X. Taylor: e^{−y} = 1 − y + (y²/2)e^{−ξ}, ξ between 0 and y, so
 e^{−ξ} ≤ max(1, e^{−y}) = max(1, X^{−δ/2}) and X^{p/2} ≤ X − (δ/2) X log X + (δ²/8) X log²X · max(1, X^{−δ/2}). Hence
 A ≥ (|a|^p − a²) + (δ/2) E[X log X] − (δ²/8) M(a), M(a) := E[X log²X max(1, X^{−δ/2})], and |a|^p − a² ≥ 0 for |a| ≤ 1.
 * E[X log X] ≥ 2 − γ − log 2 = 0.729637…: with G(y) = y² log y², G′ = 4y log|y| + 2y is locally AC with G″ = 4 log|y| + 6 ∈ L¹_loc,
 so E G(a+Z) = E G(Z) + a E G′(Z) + ∫_0^a (a−s) E G″(s+Z) ds (Fubini). E G′(Z) = 0 (G′ odd). ℓ(s) := E log|s+Z| is even and
 ℓ′(s) = E[Z log|s+Z|] = ∫_0^∞ z (log|s+z| − log|s−z|) φ(z) dz ≥ 0 for s ≥ 0, so ℓ(s) ≥ ℓ(0) = −(γ + log 2)/2 and
 E G″(s+Z) ≥ 6 − 2(γ + log 2) = 3.459 > 0. Thus E G(a+Z) ≥ E G(Z) = E Z² log Z² = 2 − γ − log 2.
 * M(a) ≤ 12.78 for |a| ≤ 1, δ ≤ 0.1: on {X < 1}, X^{1−δ/2} log²X ≤ sup_{0<x<1} x^{0.95} log²x = (2/0.95)² e^{−2} ≤ 0.600; on {X ≥ 1},
 X log²X = 4y² log²|y| ≤ (16/e²)|y|³ (as log²r ≤ (4/e²) r for r ≥ 1), with y = a+Z, and E|a+Z|³ ≤ (a⁴ + 6a² + 3)^{3/4} ≤ 10^{3/4}.
 So M ≤ 0.600 + 2.1654 · 5.6235 ≤ 12.78.
 Therefore A ≥ δ(0.36481 − 12.78 δ/8) ≥ δ(0.36481 − 0.1598) ≥ 0.205 δ for δ ≤ 0.1. ∎

Constants: proved 0.205 δ (and δ/2 for |a| ≥ 1); claimed 0.0228 δ — the claim is true and weaker. As δ → 0 the bound tends to
(2−γ−log 2)/2 · δ = 0.36481 δ, which is sharp at a = 0 to first order (A(0,p) = 1 − E|Z|^p = 0.36481 δ + O(δ²)).
[numerical] min_a A(a,p)/δ = 0.34680 (p = 1.9), 0.35573 (1.95), 0.36299 (1.99), 0.36464 (1.999), attained at a = 0; A/δ increases
in |a| (e.g. 1.25 at a = 1, 3.2 at a = 10 for p = 1.9); max_{|a|≤1} M(a) = 4.97 at δ = 0.1. Scripts `code_blind_B/r5_affine_scan.py`,
`r5_constants_check.py` (outputs `*_output.txt`; the large-a column of the first script is unreliable quadrature, superseded by the
stable evaluation in the second).

## R4 (mean-zero derivative) — PROVED on [1.769, 2], in the stronger form Ent_p(ψ) ≤ 0.886 E|ψ′|^p
**Claim.** If p ∈ [1.769, 2], ψ ∈ W^{1,p}(γ_1) and Eψ′(Z) = 0, then Ent_p(ψ) ≤ θ_p E|ψ′|^p with
θ_p := (1 + 0.795 δ) · ½ · (2B)^δ ≤ 0.886, B := 2.865; so Φ_p(ψ) ≥ (1 − θ_p) E|ψ′|^p ≥ 0.114 E|ψ′|^p. (No monotonicity needed.)

*Proof.* Let m = Eψ, f = ψ − m. Gaussian integration by parts (valid for ψ ∈ W^{1,p}(γ_1): Zψ ∈ L¹ since ψ ∈ L^p, Z ∈ L^{p′}, and
the boundary terms ψφ vanish along sequences x → ±∞ because ∫|x||ψ|φ dx < ∞) gives E[Zf] = E f′ = Eψ′ = 0, and Ef = 0.
**Step 1 (pointwise).** Since Ef = 0, Ent_p(ψ) = E[|m+f|^p − |m|^p − p|m|^{p−2}m f] ≤ C_p E|f|^p, where
C_p := sup_{s≠0} (|1+s|^p − 1 − ps)/|s|^p (homogeneity; for m = 0 the integrand is |f|^p). Bound on C_p:
* s ≥ 0: k(s) = s^p + 1 + ps − (1+s)^p has k(0) = 0, k′ = p(s^{p−1} + 1 − (1+s)^{p−1}) ≥ 0 (subadditivity of t^{p−1}); ratio ≤ 1.
* s = −t ∈ [−1, 0): k(t) = t^p + 1 − pt − (1−t)^p has k(0) = 0, k′ = p(t^{p−1} + (1−t)^{p−1} − 1) ≥ 0; ratio ≤ 1.
* s = −1/u, u ∈ (0,1): ratio = ρ_p(u) := (1−u)^p − u^p + p u^{p−1}, and the identity
 ρ_p(u) − 1 = (1−u)²((1−u)^{−δ} − 1) + u(p − u)(u^{−δ} − 1) − δu, with x^{−δ} − 1 ≤ δ log(1/x) x^{−δ} (0 < x ≤ 1), gives for δ ≤ 0.231
 ρ_p(u) − 1 ≤ δ S(u), S(u) := (1−u)^{1.769} log(1/(1−u)) + (2−u) u^{0.769} log(1/u) − u.
 **sup_{(0,1]} S ≤ 0.795** (interval arithmetic on [0.01, 1] with 20000 cells: ≤ 0.79479, near u = 0.1775; analytic bound 0.277 on
 (0, 0.01]); script `code_blind_B/r4_certify_S.py`. Hence C_p ≤ 1 + 0.795 δ. [numerical: C_{1.769} = 1.1291, C_{1.9} = 1.0538.]
**Step 2 (L^p spectral gap for the non-affine part).** f = T(f′), where for g ∈ L¹(γ_1), Tg(x) := ∫ K(x,y) g(y) dγ_1(y),
K(x,y) := (1_{x>y} − Φ̄(y))/φ(y) − x; indeed Tg is the antiderivative of g − Eg with mean 0 (Fubini), and Ef′ = 0.
* L²: for g ∈ L²(γ_1), Tg ⊥ 1, x and (Tg)′ = g − Eg, so by the Hermite expansion (Σ_{k≥2} c_k² ≤ ½ Σ_{k≥2} k c_k²)
 ‖Tg‖_2² ≤ ½‖g − Eg‖_2² ≤ ½‖g‖_2² (first for polynomials; K(x,·) ∈ L²(γ_1) for each x gives the extension by density).
* L¹: ‖T‖_{L¹→L¹} = sup_y ∫|K(x,y)| dγ_1(x) ≤ sup_y 2Φ(y)Φ̄(y)/φ(y) + E|Z| ≤ 2.0664 + 0.7979 ≤ B = 2.865, using
 ΦΦ̄ ≤ ¼, φ ≥ φ(1) on |y| ≤ 1 and Mills' ratio Φ̄(y) ≤ φ(y)/y on y ≥ 1 (and symmetry). [numerical: the true value is
 sup_y E|K(Z,y)| = 1.1686, at y ≈ 2.24.]
* Riesz–Thorin for the complexification (its L¹ and L² norms equal the real ones: integral kernel, resp. Hilbert space; and the real
 L^p norm is at most the complex one), with 1/p = (1−θ) + θ/2, θ = 2(p−1)/p:
 E|Tg|^p ≤ B^{p(1−θ)} 2^{−pθ/2} E|g|^p = B^{2−p} 2^{1−p} E|g|^p = ½ (2B)^δ E|g|^p
 (first for simple g; for g ∈ L^p(γ_1) ⊂ L¹(γ_1) take simple g_j → g in L^p, then Tg_j → Tg in L¹ and Fatou along an a.e.
 convergent subsequence).
So Ent_p(ψ) ≤ C_p · ½(2B)^δ · E|ψ′|^p ≤ θ_p E|ψ′|^p, and θ_p is increasing in δ with θ_p ≤ 0.8858 at δ = 0.231. ∎

Comparison: claimed range p ≥ 1.769 is covered. With the numerical values B₁ = 1.1686 and the true C_p (not certified) the same
argument gives C_p B₁^{δ} 2^{δ−1} = 0.687 at p = 1.769, 0.999 at p = 1.5 (`r4_constants.py`), i.e. the method suggests R4 holds down
to about p = 1.5; this extension is NOT claimed as proved here.
[numerical] min of E|ψ′|^p/Ent_p(ψ) over piecewise-linear ψ on [−7,7] (70 cells, 8 starts, L-BFGS) with Eψ′ = 0: 1.983 (p = 1.769),
1.864 (p = 1.5) — far above 1 and above the proved 1/θ_p ≥ 1.129; the threshold 1.769 is an artefact of the method, not sharp
(`r2_r4_infimum.py`, output `r4_infimum_output.txt`).

## R2 (one-dimensional inequality near p = 2) — NOT RECONSTRUCTED (level 1)
### What is reduced / proved
* By R1 with n = 1 it suffices to treat nondecreasing ψ, and by homogeneity Eψ′ = 1: ψ = a + x + f with a = Eψ, f ⊥ 1, x
 (E f = 0, E f′ = 0), V := f′ ≥ −1. Then Φ_p(ψ) = A(a,p) + E Λ_p(V) − p E[|a+Z|^{p−2}(a+Z) f] − E R_p(a+Z, f), where
 Λ_p(V) = |1+V|^p − 1 − pV ≥ (p(p−1)/2) V² (1+|V|)^{−δ}, R_p(y,h) = |y+h|^p − |y|^p − p|y|^{p−2}y h ≤ C_p h² max(|y|,|h|)^{−δ}
 (tangent-line bound (p/2)|y|^{−δ}h² of the concave t ↦ t^{p/2} when |h| ≤ |y|, Step 1 of R4 when |h| > |y|), A(a,p) ≥ 0.205δ (R5),
 and the linear term is O(δ)‖f‖_2 after subtracting the projection of |a+Z|^{p−2}(a+Z) onto span{1, Z}.
* Two regimes are therefore under control separately: (i) f with |V| ≲ 1 everywhere (all weights are 1 + O(δ log), and the Hermite
 gap E f² ≤ ½ E V² absorbs everything for δ small); (ii) f "large" (|V| ≫ 1 on the bulk): the R4 bound E R_p ≤ C_p E|f|^p ≤ θ_p E|V|^p
 with θ_p ≈ ½ absorbs everything. The missing piece is the mixed regime.
### Smallest missing lemma (what I could not prove)
A modular ("Orlicz") Poincaré inequality with constant below 1 for the non-affine part, uniformly near p = 2: there are δ₀ > 0,
η > 0 such that for δ ≤ δ₀, all a ∈ ℝ and all f ⊥ 1, x with f′ ≥ −1,
 E[f² max(|a+Z|, |f|)^{−δ}] ≤ (1 − η) E[f′² (1+|f′|)^{−δ}] + O(δ²) .
Splitting f′ = V1_{|V|≤1} + V1_{|V|>1} and using convexity, R(y, h₁+h₂) ≤ (1−λ)R(y, h₁/(1−λ)) + λR(y, h₂/λ), loses exactly the
factor 2 that each regime gains (Hermite ½, resp. θ_p ≈ ½), so it fails already at first order in δ: the small part needs
λ ≤ ½ − 0.85δ (from (p/2)/(2(1−λ)) ≤ (p(p−1)/2)2^{−δ}), the large part needs λ^{1−p} C_p ½(2B)^δ < 1, i.e. λ ≥ ½ + cδ with c > 0,
because C_p ≥ 1 and B ≥ B₁ > 1. A proof must use the orthogonality of the two pieces (as the Hermite argument does at p = 2) rather
than convexity. [numerical, `code_blind_B/r2_modular_probe.py`: min over piecewise-linear f ⊥ 1, x, f′ ≥ −1, all a and scales, of
E[f′²(1+|f′|)^{−δ}] / E[f² max(|a+Z|,|f|)^{−δ}] is 2.003 (δ = 0.01), 1.997 (δ = 0.05), 1.968 (δ = 0.1), i.e. the lemma appears to hold
with η ≈ ½; a grid of 70 cells on [−7, 7] cannot resolve very narrow spikes, so this is weak evidence for the spike regime.] A non-explicit route that I believe works, but did not
complete: existence of a nondecreasing minimizer of E|ψ′|^p/Ent_p(ψ) (compactness of W^{1,p}(γ_1) ⊂ L^p(γ_1) plus the fact that
|Eψ| → ∞ forces Ent_p → 0), the Euler–Lagrange equation (φ|ψ′|^{p−2}ψ′)′ = −λφ(|ψ|^{p−2}ψ − |m|^{p−2}m), whose integrated form
ψ′(x)^{p−1} = (λ/φ(x)) ∫_x^∞ φ(|ψ|^{p−2}ψ − |m|^{p−2}m) excludes gradient spikes, then C¹_loc convergence of normalized minimizers to
affine functions as p → 2 and a first-order argument using R5's margin (as in the cube Theorem B, with no dictator case).
Remark (sketch only, not proved here): in the "no spike" class ψ′ ≤ (1+M) Eψ′ the argument closes for δ ≤ δ_M, using
Λ_p(V) ≥ (p(p−1)/2)(2+M)^{−δ}V², the tangent bound, a local Sobolev bound for the singular weight |a+Z|^{−δ} on an interval of length
2/(1+|a|) around −a, the uniform estimate dist_{L²}(|a+Z|^{p−2}(a+Z), span{1,Z}) = O(δ), and the margin A(a,p) ≥ 0.205δ; the AM–GM
step needs δ ≲ 1/C² with C from the linear term. So the only obstruction I found is the gradient-spike / mixed regime.
### Numerical evidence (not proof)
min of E|ψ′|^p/Ent_p(ψ) over nondecreasing piecewise-linear ψ (70 cells on [−7,7], 8 starts, L-BFGS): 1.034883 (p = 1.9),
1.017861 (p = 1.95), 1.003634 (p = 1.99), i.e. 1 + 0.349δ, 1 + 0.357δ, 1 + 0.363δ, slightly below the linear value
1/E|Z|^p = 1.035926, 1.018109, 1.003643. Consistent with the paper's "1 + 0.365δ + O(δ²)" and with κ_p^G > 1 near 2; the optimal
constant in "Ent_p ≤ (1 − cδ)E|ψ′|^p" appears to be c ≈ 0.35–0.36, so the claimed c = 0.00285 (non-explicit δ₀) and
p₀ = 2 − 10⁻⁶ are plausible and far from sharp. (`r2_r4_infimum.py`, output `r2_infimum_output.txt`; refinement to 128 cells on
[−8, 8] gives 1.034875 (p = 1.9), 1.003634 (p = 1.99), output `r2_infimum_fine_output.txt`.)
### Failed route (recorded)
Decoupling at c = ψ(0): Ent_p(ψ) ≤ E D_p(ψ, ψ(0)) (Bregman divergence of |·|^p) splits the problem into two half-line inequalities
∫_0^∞ F_c(h)φ ≤ ∫_0^∞ h′^p φ (h ≥ 0 nondecreasing, h(0) = 0, F_c(s) = |c+s|^p − |c|^p − p|c|^{p−2}cs). This is sharp at p = 2 (it is a
proof of the 1D Gaussian Poincaré inequality) but FALSE for p < 2: already h = x, c ≈ −0.23 violates it by 0.0051 (p = 1.9) and
0.00043 (p = 1.99), i.e. by ≈ 0.05δ; minimizing over piecewise-linear h for c = −1 gives −0.0116 (p = 1.9), −0.00087 (p = 1.99)
[numerical, `code_blind_B/r2_halfline_test.py`]. For c ≥ 0 it holds numerically (margins 0.034–0.047 at p = 1.9).
