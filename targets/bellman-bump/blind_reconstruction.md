# Blind reconstruction — target `bellman-bump` (level 1)

Reconstructor: blind reconstructor, **level 1** (only hypotheses + claimed conclusions; no lemma statements given).
Material read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; source TeX `data/src/P087/main.tex` (§§6, 7, 9).
NOT read: `constructor_A.md`, `code_A/`, `NOTE.md` §§4–6, any audit file.

Status: work in progress (this file is saved incrementally).

## 0. Setting and notation

Ω̂ = {(u,v,L,A): 0 ≤ A ≤ 1, u,v,L ≥ 0, uv ≤ δ, L ≤ P√(uv)}, δ, P, c > 0, δ₁ ≥ 0.
(W): (a) 0 ≤ B ≤ u; (b) A ↦ B nondecreasing; (c) for uv ≤ L ≤ P√(uv): A ↦ B − cuLA nondecreasing on [0,1];
(d) for u,v > 0: L ↦ B + δ₁L²/(2v) nondecreasing on [0, P√(uv)]; (e) B concave on every closed segment ⊂ Ω̂.
(c_K): (c) required only for K·uv ≤ L ≤ P√(uv).

The three "moves" used below (all are direct restatements of (c), (d), (e), (a)):

* (M-c) if K·uv ≤ L ≤ P√(uv) and 0 ≤ A' ≤ A ≤ 1: B(u,v,L,A) ≥ B(u,v,L,A') + c·u·L·(A − A').
* (M-d) if u,v > 0 and 0 ≤ L' ≤ L ≤ P√(uv): B(u,v,L,A) ≥ B(u,v,L',A) − δ₁(L² − L'²)/(2v).
* (M-e) if x = θy + (1−θ)z, θ ∈ [0,1], and the closed segment [y,z] ⊂ Ω̂: B(x) ≥ θB(y) + (1−θ)B(z).
* (M-a) B ≥ 0 everywhere, B ≤ u everywhere; in particular B = 0 where u = 0.

## T0. Smooth (27) ⟹ (a), (c), (d), and (e) on segments with relative interior in int Ω̂

**Claim.** If B ∈ C(Ω̂) ∩ C²(int Ω̂) satisfies (27) at every point of int Ω̂, then B satisfies (a), (c), (d) on all
of Ω̂ and is concave on every closed segment [y,z] ⊂ Ω̂ whose relative interior (y,z) lies in int Ω̂.

**Proof.**
int Ω̂ = {0 < A < 1, u,v,L > 0, uv < δ, L < P√(uv)}.

*Step 0: Ω̂ = closure of int Ω̂.* Let x = (u,v,L,A) ∈ Ω̂. If uv > 0 take u_n = u(1−1/n), A_n ∈ (0,1), A_n → A,
L_n ∈ (0, P√(u_n v)) with L_n → L (possible since P√(u_n v) → P√(uv) ≥ L). If uv = 0 then L = 0; take
u_n = u + 1/n, v_n = v + 1/n (so u_n v_n → 0 < δ), L_n = ½P√(u_n v_n) → 0. All these points are interior.

*(a)*: 0 ≤ B ≤ u holds on int Ω̂, hence on Ω̂ by Step 0 and continuity of B and u.

*(c)*: Let R = {(u,v,L): u,v ≥ 0, uv ≤ δ, uv ≤ L ≤ P√(uv)} (note: uv ≤ P√(uv) forces uv ≤ P²) and
R° = {(u,v,L): u,v > 0, uv < δ, uv ≤ L < P√(uv)}. Every point of R is a limit of points of R°: with s = uv,
if s > 0 put u_n = u(1−1/n), s_n = u_n v < min(δ, P²), and L_n = L if L < P√(s_n)(1−1/n) and L_n = ½(s_n + P√s_n)
otherwise (then s_n ≤ L_n < P√s_n for n large and L_n → L in both cases, because if L is not eventually below
P√s_n(1−1/n) then L = P√s, and if moreover the midpoint is used, ½(s + P√s) = L forces s = P√s = L, while if s<P²
one may instead take L_n = P√s_n(1−1/n) ≥ s_n; in every case some choice works); if s = 0 then L = 0 and
u_n = u+1/n, v_n = v+1/n, L_n = ½(s_n + P√s_n) works. For (u_n,v_n,L_n) ∈ R° and A ∈ (0,1) the point is interior
and (27) gives ∂_A[B − c u_n L_n A] = B'_A − c u_n L_n ≥ 0, so A ↦ B − c u_n L_n A is nondecreasing on (0,1).
Letting n → ∞ (continuity of B on Ω̂) and then extending to A ∈ {0,1} by continuity gives (c) on R × [0,1].

*(d)*: Fix u,v > 0, A ∈ [0,1], 0 ≤ L₁ < L₂ ≤ P√(uv). Take u_n = u(1−1/n), A_n ∈ (0,1) → A,
0 < L_{1,n} < L_{2,n} < P√(u_n v), L_{i,n} → L_i. On the interior segment between (u_n,v,L_{1,n},A_n) and
(u_n,v,L_{2,n},A_n), (27) gives u_n v B'_L ≥ −δ₁ u_n L, i.e. ∂_L[B + δ₁L²/(2v)] = B'_L + δ₁L/v ≥ 0. Mean value theorem,
then n → ∞ by continuity of B.

*(e)*: If (y,z) ⊂ int Ω̂, φ(t) = B(y + t(z−y)) is C² on (0,1) with φ'' = (z−y)ᵀ D²B (z−y) ≤ 0, so φ is concave on
(0,1); φ is continuous on [0,1], hence concave on [0,1]. ∎

(The proof of T1 below only uses concavity on segments whose relative interior lies in int Ω̂, (c) on the closed
region uv ≤ L ≤ P√(uv), (d), and (a). So T0 + T1 rule out every smooth B as in (27) with δ₁ < 2c.)

**Verdict T0: VALID** (level 1; elementary). Remark: (b) is not needed anywhere in T0/T1.

## T1. No function with (a), (c), (d), (e) when 0 ≤ δ₁ < 2c

**Key idea (one-alive-branch "tower").** Split a point x into a point with u multiplied by λ (weight 1/λ) and a
point with u = 0 (weight 1 − 1/λ, where B = 0 and L must be 0). On the alive branch L is multiplied by λ and A can be
raised to 1; harvest the A-gain cuL(1 − 1/λ) there, at the threshold uv = L chosen as large as allowed, then pay
(d) to bring L back down. The resulting point is the λ-rescaled copy (λu, v/λ, L, A) of x, so the step can be
iterated; each step gains a fixed multiple of u in B/u, contradicting B ≤ u.
(This is the §6 dyadic dynamics x_I = ½(x_{I+}+x_{I−}) + a_I e(x_I) read with unequal weights and with the "jump"
split into its A-part and its L-part, which (W) allows to be applied separately.)

**Proof.** Fix δ, P, c > 0 and 0 ≤ δ₁ < 2c.

*Choice of parameters.* Choose λ > 1 with δ₁(λ+1) < 2cλ (possible since 2cλ/(λ+1) ↑ 2c > δ₁ as λ → ∞; e.g. any
λ > max{1, δ₁/(2c−δ₁)}). Choose ℓ > 0 with
  λℓ ≤ P²  and  (λ+1)²ℓ < 4δ.
Put σ = λℓ. Note σ < (λ+1)²ℓ/4 < δ since (λ+1)² > 4λ.

*Points.* For w > 0 put
  X(w)  = (w, σ/w, ℓ, 1/λ),
  Y(w)  = (λw, ℓ/w, λℓ, 1),
  Y'(w) = (λw, ℓ/w, λℓ, 1/λ),
  Z(w)  = (0, (λ+1)ℓ/w, 0, 0).
Note σ/(λw) = ℓ/w, so X(λw) = (λw, ℓ/w, ℓ, 1/λ): it differs from Y'(w) only in the L-coordinate.

*Membership.* X(w): uv = σ < δ, L = ℓ ≤ P√σ ⟺ ℓ ≤ λP², true as ℓ ≤ P²/λ ≤ λP². Y(w), Y'(w): uv = λℓ = σ < δ,
L = λℓ, and λℓ ≤ P√(λℓ) ⟺ λℓ ≤ P². So Y, Y' lie in the closed threshold region uv ≤ L ≤ P√(uv) (with uv = L).
Z(w): u = 0, L = 0. All in Ω̂.

*Barycentre.* (1/λ)Y(w) + (1−1/λ)Z(w) = X(w):
u: (1/λ)λw = w; v: (1/λ)(ℓ/w) + ((λ−1)/λ)(λ+1)ℓ/w = (ℓ/w)(1 + λ² − 1)/λ = λℓ/w = σ/w; L: (1/λ)λℓ = ℓ;
A: (1/λ)·1 = 1/λ.

*The segment [Z(w), Y(w)] lies in Ω̂, with relative interior in int Ω̂.* The point at parameter t ∈ [0,1] is
  (tλw, [(λ+1) − tλ]ℓ/w, tλℓ, t).
All coordinates are ≥ 0, A = t ∈ [0,1]. uv = p(t)ℓ with p(t) = tλ[(λ+1) − tλ], max_{[0,1]} p = p((λ+1)/(2λ))
= (λ+1)²/4, so uv ≤ (λ+1)²ℓ/4 < δ. The constraint L² ≤ P²uv reads t²λ²ℓ² ≤ P² tλ[(λ+1) − tλ]ℓ, i.e. (for t > 0)
tλℓ ≤ P²[(λ+1) − tλ]; this holds since tλℓ ≤ λℓ ≤ P² ≤ P²[(λ+1) − tλ] (as (λ+1) − tλ ≥ 1), and it is strict
for t ∈ (0,1). For t ∈ (0,1) also u, v, L > 0, A ∈ (0,1), uv < δ, so the open segment lies in int Ω̂.

*Chain of inequalities.*
(M-e)+(M-a): B(X(w)) ≥ (1/λ)B(Y(w)) + (1−1/λ)B(Z(w)) ≥ (1/λ)B(Y(w)).
(M-c) at (λw, ℓ/w, λℓ), A from 1 down to 1/λ: B(Y(w)) ≥ B(Y'(w)) + c(λw)(λℓ)(1 − 1/λ) = B(Y'(w)) + cλ(λ−1)wℓ.
(M-d) at (λw, ℓ/w, ·, 1/λ), L from λℓ down to ℓ (both in [0, P√(λℓ)]):
  B(Y'(w)) ≥ B(X(λw)) − δ₁((λℓ)² − ℓ²)/(2ℓ/w) = B(X(λw)) − δ₁(λ²−1)wℓ/2.
Hence
  B(X(w)) ≥ (1/λ)B(X(λw)) + (λ−1)wℓ·[c − δ₁(λ+1)/(2λ)].
Let g(w) = B(X(w))/w; by (a), 0 ≤ g ≤ 1. With η := (λ−1)ℓ[c − δ₁(λ+1)/(2λ)] > 0 (choice of λ):
  g(w) ≥ g(λw) + η,  so by induction  g(w) ≥ g(λⁿw) + nη ≥ nη  for every n ∈ ℕ,
contradicting g(w) ≤ 1 as soon as n > 1/η. ∎

**Corollary.** Via T0: no B ∈ C(Ω̂) ∩ C²(int Ω̂) satisfies (27) in int Ω̂ with δ₁ < 2c; in particular none with
δ₁ < c (the range needed in the proof of Theorem 6.1 of the source, where (c−δ₁)a_I u_I L_I must be positive).
The same proof applies to "locally concave" B as long as concavity holds on the single family of segments
[Z(w), Y(w)] (relative interior in int Ω̂).

*Robustness remark (no boundary continuity needed).* If B is only defined and C² on int Ω̂ with (27) there, run
the same chain with A-values a₁ := 1 − ε at Y and a₁/λ at X (gain cλ(λ−1)wℓ·a₁ instead of cλ(λ−1)wℓ),
λℓ < P² strictly, and handle the endpoint Z (u = 0) by the limit argument: φ(t) = B(Z + t(Y−Z)) is concave and ≥ 0
on (0,1), so for 0 < s < t₀ = 1/λ < t₁ < 1, φ(t₀) ≥ (t₀−s)φ(t₁)/(t₁−s) → (t₀/t₁)φ(t₁) as s → 0, and then
t₁ → 1 uses only continuity of the C² function B at the interior point Y. The threshold becomes
δ₁ < 2cλa₁/(λ+1) − (an O(1−a₁) term)… precisely η = (λ−1)ℓ[c·a₁ − δ₁(λ+1)/(2λ)], still > 0 for a₁ close to 1.

**Verdict T1: VALID** (level 1; complete independent proof above; uses only (a), (c), (d), (e); (b) is not used).

## T2. (W)_K with (b): threshold ρ_K = 3K/(K+½)²

(in progress)
