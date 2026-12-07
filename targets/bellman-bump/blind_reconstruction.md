# Blind reconstruction — target `bellman-bump` (level 1)

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions T0–T2 were given; no lemma
statements). Material read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; source TeX `data/src/P087/main.tex` (§§6, 7, 9).
NOT read (as instructed): `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.
Code: `code_blind/chain_check.py` (exact rational arithmetic, runs in about 2 s).

**Disclosure.** After all proofs, verdicts and exact checks below were complete, a keyword search over `NOTE.md`
(meant to locate a label in §2) unintentionally displayed a few one-line entries from §§4–6:
- claims-table rows C1, C4, C5, C6 and C9;
- open-problem items 1, 3 and 4.
No proof text was shown. Row C9 lists (W)_K for large K as open, with a heuristic threshold δ₁/c ≈ 4/K. That agrees
with Theorem S and Remark 1 below, which were derived before and independently of it. Nothing in this file was
changed in response to that content. Only this disclosure was added; Remark 2 was then given a cleaner proof that had
been planned beforehand, plus a corrected reference to the label Q-nod (NOTE §2).

## Verdicts (level 1)

| claim | verdict | how |
|---|---|---|
| T0 (smooth (27) ⟹ (a), (c), (d), and (e) on segments with relative interior in int Ω̂) | **VALID** | density plus mean-value theorem plus continuity (§T0) |
| T1 (no B with (a), (c), (d), (e) for δ₁ < 2c; so no smooth/locally concave (27) for δ₁ < 2c) | **VALID** | one-alive-branch "tower" cycle (§T1); also implied by Theorem S with K = 1 |
| T2 (no B with (a), (b), (c_K), (d), (e) for δ₁ < ρ_K c, ρ_K = 3K/(K+½)²) | **VALID** | implied by **Theorem S**: no B with (a), (c_K), (d), (e) for δ₁ < 4c/K; (b) is not needed, and ρ_K < 4/K for every K > 0 |

Additional result found during the reconstruction (stronger than T1 and T2, proved in §S, exact-arithmetic checked):
**Theorem S.** For all δ, P, c, K > 0 and 0 ≤ δ₁ < 4c/K there is no B: Ω̂ → ℝ with (a), (c_K), (d), (e).
In particular (K = 1) the authors' (27) is impossible for every δ₁ < 4c, and the threshold-K variant with δ₁ < c
is impossible for every K < 4.

Comparison with the written proof: not performed (reading `constructor_A.md` is forbidden for this role); left to
the coordinator. Since my results imply T1 and T2 as stated, they are consistent with them.

## 0. Setting and the four "moves"

Ω̂ = {(u,v,L,A): 0 ≤ A ≤ 1, u,v,L ≥ 0, uv ≤ δ, L ≤ P√(uv)}; int Ω̂ = {0 < A < 1, u,v,L > 0, uv < δ, L < P√(uv)}.
Note u = 0 or v = 0 forces L = 0.

All arguments are chains of the following inequalities, each of which is a literal restatement of a hypothesis:

* **(M-c)** [(c_K)] if K·uv ≤ L ≤ P√(uv) and 0 ≤ A' ≤ A ≤ 1: B(u,v,L,A) ≥ B(u,v,L,A') + c·u·L·(A − A').
* **(M-d)** [(d)] if u, v > 0 and 0 ≤ L' ≤ L ≤ P√(uv): B(u,v,L,A) ≥ B(u,v,L',A) − δ₁(L² − L'²)/(2v).
* **(M-e)** [(e)] if x = θy + (1−θ)z, θ ∈ (0,1], and the closed segment [y,z] ⊂ Ω̂: B(x) ≥ θB(y) + (1−θ)B(z).
* **(M-a)** [(a)] 0 ≤ B ≤ u; in particular B(z) = 0 if u(z) = 0.

**Splitting off a point with u = 0.** If x = θy + (1−θ)z with u(z) = 0 and [z,y] ⊂ Ω̂, then (M-e)+(M-a) give
B(x) ≥ θB(y), and u(y) = u(x)/θ. Writing g := B/u (defined for u > 0; 0 ≤ g ≤ 1 by (a)), this reads **g(x) ≥ g(y)**.
So the u-weighted bookkeeping loses nothing at such splits. This is the mechanism behind every chain below.

**Rescaling symmetry.** For κ > 0 let R_κ(u,v,L,A) = (κu, v/κ, L, A). R_κ maps Ω̂ onto Ω̂, segments to segments,
and preserves uv, L, A. Each move used below is valid at x iff it is valid at R_κx, and its gain or cost (cuLΔA,
resp. δ₁ΔL²/(2v)) gets multiplied by κ. Hence a chain proving g(x) ≥ g(R_κ x) + η also proves
g(R_κ^m x) ≥ g(R_κ^{m+1}x) + η for every m. Telescoping gives g(x) ≥ g(R_κ^M x) + Mη ≥ Mη for all M, which
contradicts g ≤ 1 whenever η > 0.
**So it suffices to exhibit one "cycle" from x to a rescaled copy R_κx with positive net η (in g-units).**

## T0. Smooth (27) ⟹ (a), (c), (d), and (e) on segments with relative interior in int Ω̂

**Claim.** Let B ∈ C(Ω̂) ∩ C²(int Ω̂) satisfy (27) at every point of int Ω̂. Then:
(a) holds on Ω̂; (c) holds on the closed region {uv ≤ L ≤ P√(uv)} (with the same proof, (c_K) holds if (27) is
assumed with the threshold Kuv); (d) holds on Ω̂; B is concave on every closed segment [y,z] ⊂ Ω̂ whose relative
interior (y,z) lies in int Ω̂.

**Proof.**
*Step 0 (Ω̂ = closure of int Ω̂).* Let x = (u,v,L,A) ∈ Ω̂ and pick A_n ∈ (0,1) with A_n → A. If uv > 0, take
u_n = u(1−1/n), v_n = v, and L_n ∈ (0, P√(u_n v)) with L_n → L. If uv = 0, then L = 0; take u_n = u + 1/n,
v_n = v + 1/n (so 0 < u_n v_n → 0 < δ) and L_n = ½P√(u_n v_n) → 0. All these points are interior.

*(a)*: 0 ≤ B ≤ u holds on int Ω̂, so it holds on Ω̂ by Step 0 and continuity.

*(c)*: Let (u,v,L) satisfy uv ≤ δ and uv ≤ L ≤ P√(uv), and put s = uv. Then s ≤ P² (from s ≤ P√s), so
s ≤ m := min(δ, P²). *Approximation:* choose u_n, v_n > 0 with s_n := u_n v_n ∈ (0, m) and s_n → s
(u_n = u(1−1/n), v_n = v if s > 0; u_n = u+1/n, v_n = v+1/n if s = 0). Then the interval I_n = (s_n, P√s_n) is
non-empty (s_n < P²) and its endpoints tend to s and P√s. So we can pick L_n ∈ I_n with L_n → L, e.g. the point
of [s_n + (P√s_n − s_n)/n, P√s_n − (P√s_n − s_n)/n] nearest to L. For A ∈ (0,1) the points (u_n,v_n,L_n,A) are
interior and satisfy u_n v_n ≤ L_n ≤ P√(u_n v_n), so (27) gives ∂_A[B − c u_n L_n A] ≥ 0 on (0,1). By the mean value
theorem, A ↦ B − c u_n L_n A is nondecreasing on (0,1). Let n → ∞ (continuity of B on Ω̂), then extend from (0,1)
to [0,1] by continuity.

*(d)*: Fix u, v > 0, A ∈ [0,1], 0 ≤ L₁ < L₂ ≤ P√(uv). Take u_n = u(1−1/n), A_n ∈ (0,1) → A, and
0 < L_{1,n} < L_{2,n} < P√(u_n v) with L_{i,n} → L_i. On the interior segment joining (u_n,v,L_{1,n},A_n) and
(u_n,v,L_{2,n},A_n), (27) gives u_n v B'_L ≥ −δ₁ u_n L, i.e. ∂_L[B + δ₁L²/(2v)] ≥ 0. Apply the mean value theorem,
then let n → ∞.

*(e)*: If (y,z) ⊂ int Ω̂, then φ(t) = B(y + t(z−y)) is C² on (0,1) with φ'' = (z−y)ᵀD²B(z−y) ≤ 0. So φ is concave
on (0,1), and by continuity on [0,1]. ∎

All segments used in §T1 and §S have relative interior in int Ω̂ (checked there), and those sections use (c)/(c_K)
only on the closed threshold region and (d), (a). So **T0 + T1 (resp. T0 + Theorem S) exclude every smooth B
satisfying (27) with δ₁ < 2c (resp. δ₁ < 4c)**. (b) is never used.

## T1. No B with (a), (c), (d), (e) when 0 ≤ δ₁ < 2c — VALID

**Idea (one-alive-branch tower).** This is the §6 dyadic dynamics x_I = ½(x_{I+}+x_{I−}) + a_I(0,0,uv,1), read with
the weights (1/λ, 1−1/λ) instead of (½, ½), with the second child at u = 0, and with the jump split into its A-part
and its L-part, which (W) allows to be applied separately. On the alive branch, u is multiplied by λ, L by λ, and A
can be raised to 1. Harvest the A-gain at the threshold uv = L, then pay (d) to bring L back. The end point is a
rescaled copy of the start.

**Proof.** Choose λ > 1 with δ₁(λ+1) < 2cλ (possible since 2cλ/(λ+1) ↑ 2c), and ℓ > 0 with λℓ ≤ P² and
(λ+1)²ℓ < 4δ. Put σ = λℓ; then σ < (λ+1)²ℓ/4 < δ because (λ+1)² > 4λ. For w > 0 let
  X(w) = (w, σ/w, ℓ, 1/λ),  Y(w) = (λw, ℓ/w, λℓ, 1),  Y'(w) = (λw, ℓ/w, λℓ, 1/λ),  Z(w) = (0, (λ+1)ℓ/w, 0, 0),
and note that X(λw) = (λw, ℓ/w, ℓ, 1/λ) = R_λX(w).
*Membership.* For X: uv = σ < δ and ℓ ≤ P√σ ⟺ ℓ ≤ λP². For Y and Y': uv = λℓ = L ≤ P√(λℓ) ⟺ λℓ ≤ P², so they lie
in the closed threshold region. For Z: u = L = 0.
*Barycentre.* (1/λ)Y(w) + (1−1/λ)Z(w) = X(w). For v: (1/λ)(ℓ/w) + ((λ−1)/λ)(λ+1)ℓ/w = λℓ/w.
*Segment.* The point of [Z(w), Y(w)] at parameter t is (tλw, [(λ+1) − tλ]ℓ/w, tλℓ, t). Its product is
uv = tλ[(λ+1) − tλ]ℓ ≤ (λ+1)²ℓ/4 < δ. The constraint L² ≤ P²uv reduces to tλℓ ≤ P²[(λ+1) − tλ], which holds because
tλℓ ≤ λℓ ≤ P² ≤ P²[(λ+1) − tλ]. For t ∈ (0,1) all the inequalities are strict, so the open segment is interior.
*Chain.* By (M-e)+(M-a), B(X(w)) ≥ (1/λ)B(Y(w)). By (M-c), B(Y(w)) ≥ B(Y'(w)) + cλ(λ−1)wℓ. By (M-d) at
(λw, ℓ/w, ·, 1/λ), B(Y'(w)) ≥ B(X(λw)) − δ₁(λ²−1)wℓ/2. Hence, with g = B/u,
  g(X(w)) ≥ g(X(λw)) + η,  η = (λ−1)ℓ[c − δ₁(λ+1)/(2λ)] > 0,
and the rescaling lemma of §0 gives a contradiction. ∎

Corollary (via T0): no smooth (or locally concave, in the sense of (W)) B satisfies (27) with δ₁ < 2c, in particular
none with δ₁ < c, which is the range the proof of the source's Theorem 6.1 needs ((c − δ₁)a_I u_I L_I > 0).
*Robustness:* if B is only C² on int Ω̂, replace A = 1 at Y by 1−ε′, take λℓ < P² strictly, and handle the endpoint
Z by the limit of the concave function t ↦ B(Z + t(Y−Z)) ≥ 0 on (0,1). The argument survives with
η = (λ−1)ℓ[c(1−ε′) − δ₁(λ+1)/(2λ)].
Exact check (`chain_check.py`, section "T1 tower"): four parameter sets, all identities, memberships and segment
conditions verified with Fractions, η > 0 equal to the closed form.

## S. Theorem S: no B with (a), (c_K), (d), (e) when 0 ≤ δ₁ < 4c/K

**Idea ("slide").** Besides the u = 0 point used in T1, use the origin (0,0,0,0) as the discarded endpoint. The
*radial tower* x = (1/λ)·(λu, λv, λL, 1) + (1−1/λ)·(0,0,0,0) (valid when A(x) = 1/λ) recharges A from 1/λ to 1 at
no cost in g, while (u,v,L) ↦ λ(u,v,L) keeps Φ := L²/(uv) fixed, multiplies L by λ, and divides r := L/(uv) by λ.
Alternate small harvests (A: 1 → 1/λ) with radial towers, starting at a huge r and sliding down to r = K. This
harvests about c·(increase of L) = cL_top. Then harvest A fully at the top (another cL_top), pay one reset
(≈ δ₁L_top²/(2·top product) = δ₁K·L_top/2), and close with a T1-type tower. Net ≈ L_top(2c − δ₁K/2).

**Proof.** Fix δ, P, c, K > 0 and 0 ≤ δ₁ < 4c/K. Put τ := 1 − δ₁K/(4c) ∈ (0,1], ε := τ/2, λ := 1/(1 − τ/4), let n
be the least integer with λⁿ ≥ 4/τ, and set Λ := λⁿ. Choose s_n := min{ε(1−ε)δ, P²/(2K²)}, s₀ := s_n/Λ²,
L₀ := KΛs₀, and fix u₀ > 0, v₀ := s₀/u₀.

Points (the cycle starts at y, the state just after a reset):
  y   = (Λu₀, Λv₀, εL₀, ε),
  y₊  = (Λu₀/ε, εv₀/Λ, L₀, 1),  y₋ = (0, v₋, 0, 0) with v₋ = (Λv₀ − ε²v₀/Λ)/(1−ε) > 0,
  x_k = λ^k·(Λu₀/ε, εv₀/Λ, L₀) with A-coordinate as indicated (k = 0..n; x₀ = y₊). The top point
  x_n = (Λ²u₀/ε, εv₀, ΛL₀) has product Λ²s₀ = s_n and L = ΛL₀ = K s_n.

1. *Closing tower* (weight ε, discarded endpoint y₋): y = ε·y₊ + (1−ε)·y₋. Check: u: Λu₀ ✓; v: ε·εv₀/Λ + (1−ε)v₋ = Λv₀ ✓;
   L: εL₀ ✓; A: ε ✓. Hence g(y) ≥ g(y₊).
2. *Slide*, for k = 0, …, n−1: at x_k the product is λ^{2k}s₀ and L = λ^kL₀, and K·λ^{2k}s₀ ≤ λ^kL₀ ⟺ λ^k ≤ Λ ✓.
   (M-c): g(x_k, A=1) ≥ g(x_k, A=1/λ) + cλ^kL₀(1 − 1/λ) [g-units, divided by u(x_k)].
   Radial tower: (x_k, 1/λ) = (1/λ)(x_{k+1}, 1) + (1−1/λ)(0,0,0,0), so g(x_k, 1/λ) ≥ g(x_{k+1}, 1).
3. *Final harvest* at x_n (threshold equality K·s_n = ΛL₀): g(x_n, 1) ≥ g(x_n, ε) + cΛL₀(1 − ε).
4. *Reset* at x_n (u = Λ²u₀/ε, v = εv₀), L from ΛL₀ down to εL₀, by (M-d):
   g(x_n, ε) ≥ g(Λ²u₀/ε, εv₀, εL₀, ε) − δ₁(Λ²L₀² − ε²L₀²)/(2·Λ²s₀).
   The end point equals R_κ y with κ = Λ/ε (check: κΛu₀ = Λ²u₀/ε and Λv₀/κ = εv₀).

Summing, with L₀/s₀ = KΛ,
  g(y) ≥ g(R_κ y) + η,  η = ΛL₀·{ c[(1 − 1/Λ)/λ + 1 − ε] − δ₁K(1 − ε²/Λ²)/2 }.
Since 1/λ = 1 − τ/4 and 1/Λ ≤ τ/4, we get (1 − 1/Λ)/λ ≥ (1 − τ/4)² ≥ 1 − τ/2, and δ₁K/2 = 2c(1 − τ). So the brace is
≥ c[1 − τ/2 + 1 − τ/2] − 2c(1 − τ) = cτ, and therefore **η ≥ cτ·ΛL₀ = cτK s_n > 0**. The rescaling lemma of §0
gives the contradiction.

*Domain and segment checks.*
- Points x_k: product ≤ s_n < δ. L² ≤ P²·product ⟺ K²s_n ≤ P², true since K²s_n ≤ P²/2. The point y: product
  s_n, L = εL₀ ≤ ΛL₀. The reset uses L ∈ [εL₀, ΛL₀] ⊂ [0, P√s_n].
- Radial segments [(0,0,0,0), (x_{k+1},1)]: the point at t is (t·x_{k+1}, A = t). Its product t²λ^{2k+2}s₀ ≤ s_n < δ.
  The constraint L² ≤ P²uv is homogeneous and strict since K²s_n < P². The open segment is interior.
- Closing segment [y₋, y₊]: the point at t is (tΛu₀/ε, (1−t)v₋ + tεv₀/Λ, tL₀, t). Its product is
  q(t) = t(1−t)s₀(Λ² − ε²)/(ε(1−ε)) + t²s₀ ≤ s_n/(4ε(1−ε)) + s₀ ≤ δ/4 + δ/4 < δ.
  Also P²q(t) − t²L₀² ≥ t[(1−t)P²s₀(Λ²−ε²)/(ε(1−ε)) + t(P²s₀ − L₀²)], and P²s₀ − L₀² = s₀(P² − K²s_n) > 0. This is
  ≥ 0 on [0,1] and > 0 on (0,1). Coordinates are positive and A = t ∈ (0,1) inside, so the open segment is interior. ∎

**Corollaries.**
* T2 holds, and (b) is superfluous: ρ_K = 3K/(K+½)² < 4/K ⟺ 3K² < 4K² + 4K + 1, true for all K > 0.
  (The simpler T1 tower alone gives 2c/K for (c_K); it covers T2 only for K ≤ 1 + √(3/2) ≈ 2.22, since
  2/K ≥ ρ_K ⟺ K² − 2K − ½ ≤ 0. The slide is what covers all K.)
* K = 1: no B with (a), (c), (d), (e) for δ₁ < 4c, which strengthens T1. With T0, no smooth B satisfies (27) for δ₁ < 4c.
* Threshold-K variants with δ₁ < c (the range relevant to the application) are excluded for all K < 4.
* Consistency check of the stated constants: the dyadic tower (λ = 2) gives exactly 2λ/(λ+1)·c = (4/3)c = ρ₁c at K = 1,
  and the dyadic slide (λ = 2) gives 3c/K in the limit, which is the large-K asymptotics of ρ_K c. I could not
  reproduce the exact form 3K/(K+½)², but it is implied in any case.

Exact check (`chain_check.py`, sections "slide scheme" and "general recipe"): with Fractions, every barycentre,
membership, (c_K)-threshold and segment condition (quadratics in t checked exactly on [0,1], strictness on (0,1)) is
verified. The net is checked against the closed form above, and against the lower bound cτKs_n for the recipe. Cases
include:
- K = 1 with δ₁ = 3c and 3.7c (> 2c);
- K = 3 with (c, δ₁) = (1/3, 0.4) (ρ₃c = 0.245 < δ₁ < 4c/3 = 0.444) and (1, 1.25) (ρ₃c = 0.735 < δ₁ < 4c/3 = 1.333,
  so δ₁ > c);
- K = 10 and K = 20 with δ₁ strictly between ρ_K c and 4c/K;
- the recipe at K = 1, 7, 20, run at two u-scales (u₀ = 1 and 7/3). The nets are identical, confirming the rescaling
  invariance.

## Remarks (not needed for the verdicts)

1. **[proved, for a restricted class] 4c/K is optimal for one-alive-branch cycles.** Consider cycles built only from
   (M-c), (M-d) and splits whose discarded endpoint has u = 0 (these are exactly the "towers"
   (s,L,A) ↦ (s', λL, A') with s' ≤ λ²s, A' ∈ [λA−(λ−1), λA]∩[0,1], in u-normalised variables s = uv). Put
   W/u := −Φ·g(A·r), with Φ = L²/(uv), r = L/(uv), and g(x) = 2c/K − cx/K² on [0,K], g(x) = c/x on [K,∞).
   W/u is a supersolution for all three moves when δ₁ ≥ 4c/K:
   - harvest needs −g'(x) ≥ c/max(K,x)² (equality holds);
   - reset needs (x²g)' ≤ δ₁x, i.e. 4c/K − 3cx/K² ≤ δ₁ on [0,K] and c ≤ δ₁x on [K,∞);
   - towers need g decreasing and x·g(x) nondecreasing.
   Since W/u is R_κ-invariant, no such cycle has positive net when δ₁ ≥ 4c/K. The potential is exactly tight on the slide's
   radial towers (x = A·r is unchanged by a radial tower from A = 1/λ to A = 1), and tight up to O(λ − 1) on its
   harvests. However W = −(L²/v)g(AL/(uv)) is **not** concave: it is 1-homogeneous in (v, L) with W_A ≠ 0, so
   Remark 2 applies. So cycles with two alive branches might beat 4c/K; this was not explored. Theorem S is not
   claimed sharp for (W).
2. **[proved, about an ansatz only]** Let B be C² and concave on int Ω̂, and suppose B − Cu is positively
   1-homogeneous in (v, L) for some constant C. Example: B = u(C − sψ(L/s, A)) with s = uv, which is the
   "scale-free" ansatz suggested by the R_κ symmetry. Then B_A ≡ 0, contradicting (c_K).
   *Proof.* For d = (0, v, L, 0), t ↦ B(x + td) is affine, so dᵀD²B d = 0. Since D²B ≤ 0, this gives D²B·d = 0. In
   particular 0 = ∂_A(vB_v + LB_L) = ∂_A(B − Cu) = B_A, by Euler's identity. ∎
   So any admissible B would have to break the (v,L)-scaling at small scales. **[heuristic]** The log-type ways of
   doing so seem to conflict with (d) and (a) (compare the divergence of the source's B₂ when ε ≡ 1). This suggests
   that nonexistence might hold for every δ₁ ≥ 0, which a negative answer to Q-nod in NOTE §2 would imply. I have
   **no proof** of that.

## Final summary (level 1)

T0 VALID; T1 VALID; T2 VALID. The key mechanism: split off a point with u = 0 (B = 0 there, so g = B/u does not
decrease), harvest (c) on the alive branch, pay (d) once, and land on a rescaled copy R_κ of the start; iterate.
The one-step tower gives 2c (T1). Interleaving harvests with radial towers λ(u,v,L) (the "slide") gives 4c/K for
(c_K) without (b), which implies T2 since ρ_K < 4/K.
