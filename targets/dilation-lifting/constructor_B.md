# Constructor B — N104 / P051-Q1: gap-level certificates, a replacement lemma for κ < 0, and the κ > 0 barrier

Author: Curated by Paata Ivanisvili. Second pass, 2026-12-07 (started 16:16 UTC). Notation as in `NOTE.md` §2;
[DT] = `paper/dilation-transport/main.tex`; [BN], [NSV] as in `NOTE.md`; [FG] = M. Fradelizi, O. Guédon, *The extreme points of
subsets of s-concave probabilities and a geometric localization theorem*, Discrete Comput. Geom. 31 (2004) 327–335 (Theorem 2,
checked in a copy in /tmp). Code: `code_B/` (Python, numpy/scipy; LP solver HiGHS through `scipy.optimize.linprog`).

STATUS: DRAFT 2 (17:10 UTC). Sections 1–5 written; §6 (numerics) partly; §7 open.

## 0. Summary

Everything happens at one boundary gap, which is where the one-dimensional argument of (1D+) needs its analytic input. I replace
"the gamma mixture" (Lemma M / M′) by the *largest* family of linear certificates that (1D+) allows at a gap: an arbitrary
decomposition of μ, chosen after seeing μ, b and δ, into log-concave probability measures (each bounded by (LC)), a part with
nondecreasing density on the gap (bounded by the elementary step [BN (4.6)–(4.7)]), and a neutral part. Call this class (Mix⁺),
and (Mix) without the monotone part. Its best bound is an infinite linear program with an explicit dual.

- (§2) [proved] Soundness of (Mix⁺), weak duality, and: certificates built from sets (the dual of (LC) itself) can never show
  that the route fails, because (K_κ) is true; a failure proof needs a genuinely non-set dual function.
- (§2) [proved] Reduction (via [FG, Thm 2]) of the check of a dual certificate to a three-parameter family (log-affine
  densities on segments). This makes failures of the route verifiable by a finite-dimensional computation.
- (§3) [proved] At the κ-model, κ < 0, the gamma mixture is optimal in (Mix⁺): value exactly φ_κ(G(b)), dual 1_{[δb,∞)}.
- (§3) [proved] κ > 0, gap-level Jensen barrier: for every μ and b, (Mix) gives at most G(b)^δ < φ_κ(G(b)), whatever
  decomposition is chosen (this extends NOTE C3 from (Lin) to gap-dependent, data-dependent decompositions).
- (§4) [proved] **Combination Lemma**: a nondecreasing-density part plus a remainder that satisfies the boundary-gap
  inequality for its own normalization combine to the boundary-gap inequality for μ (all κ ≤ 1). This answers the objection
  "χ_κ is not additive" of `audit_hostile.md` §1: the combination is over *measures*, not over pieces of the gap.
- (§5) [proved] **Lemma T (transport decomposition; a correct replacement for Lemma M′ on a subclass).** κ = −1/m < 0. If the tail
  G of μ satisfies "(G^{−1/m})′ is log-concave on K", then μ is a gamma mixture of the log-concave measures ρ_s with tails
  exp(−s(G^{−1/m} − 1)), and integrating (LC) for the ρ_s gives the boundary-gap inequality μ(B′) ≤ χ_κ(μ(J)) for *every* left
  boundary gap, with no loss. The hypothesis is equivalent to: u ↦ u^{1−κ} j′(u) nonincreasing, j(u) = I(u)/u^{1−κ}, I = density
  in the tail variable. It covers non-monotone densities (explicit family), but fails for every density with a power-type left
  tail and for every density positive at a finite right end; so it does not cover the hostile counterexamples to Lemma M′.
- (§6) [numerical] LP experiments (cellwise relaxation, column generation; evidence only): (Mix⁺) beats the target on the two
  hostile counterexamples to Lemma M′ and on V = 1+|x|; (Mix) without monotone part appears to fail at δ = 0.01 on both
  hostile counterexamples (margins −1.2e−5, −2.1e−5, not certified); for κ = ½ at the model, (Mix⁺) gives 0.5343 < 0.5625.
- Open (smallest missing lemma, §7): **Lemma Mix⁺(κ)**: for every κ-concave μ (κ < 0) and every b, some (Mix⁺) certificate
  reaches φ_κ(G(b)). Evidence for: §6. Not proved.

## 1. Setting: one left boundary gap

μ is a probability on K = (α, β) (−∞ ≤ α < β ≤ ∞) with density p > 0 on K; b ∈ K; J = (α, b); G(b) = μ([b, β));
δ ∈ (0,1). The admissible sparse sets are

  𝓑_b = {B′ ⊂ J Borel : |B′ ∩ [y, b]| ≤ δ(b − y) for all y ∈ (α, b)}.

If A ⊂ K has a left boundary gap J of its closed core, with b in the closed core, then B′ = J ∖ A ∈ 𝓑_b (test the core
condition at b on the intervals [y,b]). The boundary-gap inequality is

  (BG_κ)  μ(B′) ≤ χ_κ(μ(J)) = 1 − φ_κ(G(b))  for all B′ ∈ 𝓑_b.

By the elementary steps of (1D+) (closed core, superadditivity of χ_κ [BN Lemma 4.2], splitting an interior gap at its
transport centre [DT Prop. 5.1], reflection x ↦ −x), (K_κ) for all κ-concave μ on intervals follows from (BG_κ) for all
κ-concave μ on intervals and all b (restrictions of κ-concave measures to subintervals are κ-concave). This is the reduction
used in constructor_A Thm 5.1 (audited VALID as an implication, `audit_hostile.md` A7).

Fact 1.1 [proved]. For every log-concave probability ρ on K and B′ ∈ 𝓑_b: ρ(B′) ≤ 1 − ρ([b,β))^δ.
Proof. Put A = K ∖ B′. Every x ∈ [b, β) lies in A_δ: for an interval [x, y] ⊂ K, B′ ∩ [x,y] = ∅; for [y, x] with y < b,
|B′ ∩ [y,x]| ≤ |B′ ∩ [y, b]| ≤ δ(b − y) ≤ δ(x − y) (for y ≥ b it is 0); endpoint intervals suffice [BN p. 57]. If ρ is
supported in a subinterval K_ρ, the core of A ∩ K_ρ relative to K_ρ contains A_δ ∩ K_ρ (fewer test intervals). (LC) [NSV §1,
Remark; BN (1.2)] gives ρ(A) ≥ ρ(A_δ)^δ ≥ ρ([b,β))^δ. ∎

Fact 1.2 [proved; BN (4.6)–(4.7), NOTE §2 amendment]. If λ is a finite measure on J with nondecreasing density g, then
λ(B′) ≤ δ λ(J) for all B′ ∈ 𝓑_b.
Proof. {g > t} = (y_t, b) (or [y_t, b)) with b − y_t = |{g > t}| < ∞ for t > 0, so λ(B′) = ∫_0^∞ |B′ ∩ {g > t}| dt ≤
δ ∫_0^∞ |{g > t}| dt = δ λ(J). ∎

## 2. The class (Mix⁺), its linear program, and dual certificates

Definition 2.1. A (Mix⁺) certificate for (μ, b, δ) is a representation

  μ = ∫ ρ w(dρ) + λ_inc + λ_0,

where w is a finite measure on the log-concave probability measures on K (Borel for the weak topology), λ_inc is a measure on J
with nondecreasing density, and λ_0 ≥ 0 is a measure on K. It certifies, by Facts 1.1–1.2 and λ_0(B′) ≤ λ_0(J),

  μ(B′) ≤ ∫ (1 − ρ([b,β))^δ) w(dρ) + δ λ_inc(J) + λ_0(J)  for all B′ ∈ 𝓑_b.   (2.1)

Since the total mass is 1, the right side of (2.1) equals 1 − val, with

  val = ∫ ρ([b,β))^δ w(dρ) + (1 − δ) λ_inc(J) + λ_0([b,β)).

Φ⁺(μ,b,δ) := sup val over all certificates; Φ(μ,b,δ) := the same with λ_inc = 0 (class (Mix)). The route proves (BG_κ) at
(μ, b, δ) iff some certificate has val ≥ φ_κ(G(b)).

Remarks. (a) The decomposition may depend on μ, b, δ (and on nothing else that matters: (2.1) is uniform in B′). (b) (Mix)
contains the gamma mixture (Lemma M) and every restriction to sub-bodies, change of log-concave measure, or (Lin)-type mixture
applied at this gap. (c) The bound is linear in (LC) instances at the *same* δ; data-dependent δ′, other sets and nonlinear
aggregation are outside (as in NOTE §2 and the hostile audit §3); see §7.

Proposition 2.2 (weak duality) [proved]. Let f: K → R be bounded and Borel with
(D1) ∫ f dρ ≥ ρ([b,β))^δ for every log-concave probability ρ on K;
(D2) ∫_y^b f(x) dx ≥ (1 − δ)(b − y) for every y ∈ (α, b);
(D3) f ≥ 1_{[b,β)} on K.
Then Φ⁺(μ,b,δ) ≤ ∫ f dμ. Without (D2), Φ(μ,b,δ) ≤ ∫ f dμ.
Proof. (D2) is equivalent to ∫ f dλ ≥ (1−δ)λ(J) for every λ on J with nondecreasing density (write λ = ∫ 1_{(y_t,b)} dt as in
Fact 1.2). Integrate f against the three parts and use (D1), (D2), (D3). ∎

Corollary 2.3 (set certificates cannot detect failure) [proved]. For B′ ∈ 𝓑_b, f_{B′} := 1 − 1_{B′} satisfies (D1) (Fact 1.1),
(D2) (∫_y^b f_{B′} = (b − y) − |B′ ∩ [y,b]|) and (D3). It gives Φ⁺ ≤ 1 − μ(B′), i.e. it reproduces (2.1). Since (K_κ) is true
[BN Thm 1.1], ∫ f dμ ≥ φ_κ(G(b)) for every f in the closed convex hull of {f_{B′}} plus nonnegative functions. Hence a proof that
the route fails at (μ, b, δ) must exhibit an f satisfying (D1)–(D3) that is not of this form.

Proposition 2.4 (reduction of (D1) to log-affine segments) [proved, using FG Thm 2]. Let K̄ = [α, β] be compact and let
f: K̄ → [0, ∞) be bounded and lower semicontinuous with f ≥ 1 on [b, β]. Then (D1) holds iff

  ∫ f dρ ≥ ρ([b,β])^δ for every probability ρ with density ∝ e^{ax} on a segment [s,t] ⊂ K̄ with s < b < t (a ∈ R).   (2.2)

Proof. Necessity is clear. Sufficiency: fix u ∈ (0,1] and apply [FG, Thm 2] (K̄ compact convex in R¹, s = 0, the constraint
function h_u = 1_{[b,β]} − u is upper semicontinuous, and Φ(ρ) = −∫ f dρ is linear, hence convex, and upper semicontinuous
because f is lower semicontinuous and bounded below). The supremum of Φ over P_u = {log-concave ρ supported in K̄ :
∫ h_u dρ ≥ 0} is attained at a Dirac mass δ_x with x ∈ [b,β] (where f(x) ≥ 1 ≥ u^δ), or at a log-affine probability on a
segment with ρ([b,β]) = u; segments inside [α,b) have ρ([b,β]) = 0 < u, segments inside [b,β] give ∫ f dρ ≥ 1. So
inf_{P_u} ∫ f dρ ≥ u^δ for each u, which is (D1) (take u = ρ([b,β]); u = 0 is trivial since f ≥ 0). ∎

So (D1) is a statement about a three-parameter family (s, t, a); for piecewise-constant f, ∫ f dρ is explicit. This is how the
failures in §6 can be certified (at present: numerical search over (s,t,a), see §6).

## 3. What the class can and cannot do at the models

Proposition 3.1 (κ < 0: the gamma mixture is optimal at the model) [proved]. κ = −1/m, ν_κ on (0,∞) with tail
S(ξ) = (1 + ξ/m)^{−m}, b > 0. Then Φ(ν_κ,b,δ) = Φ⁺(ν_κ,b,δ) = φ_κ(S(b)) = S(δb).
Proof. Primal: ν_κ = ∫ Exp(rate s/m) Γ(m,1)(ds) (since ∫ e^{−sξ/m} s^{m−1}e^{−s} ds/Γ(m) = S(ξ)); the value is
∫ e^{−sδb/m} Γ(m,1)(ds) = S(δb) = (1 + δb/m)^{−m} = (δ(1 + b/m) + 1 − δ)^{−m} = φ_κ(S(b)). Dual: f = 1_{[δb,∞)} = f_{(0,δb)} with
(0, δb) ∈ 𝓑_b, so (D1)–(D3) hold (Cor. 2.3) and ∫ f dν_κ = S(δb). ∎
(This re-proves NOTE C6 and adds optimality: no certificate, with or without monotone part, does better at the model. By
Laplace uniqueness the dual is unique on (0,∞): complementary slackness forces ∫ f dExp(λ) = e^{−λδb} for all λ > 0.)

Proposition 3.2 (κ > 0: gap-level Jensen barrier) [proved]. For every μ, b, δ and every (Mix) certificate,
val ≤ G(b)^δ. Hence Φ(μ,b,δ) ≤ G(b)^δ < φ_κ(G(b)) whenever κ > 0 and 0 < G(b) < 1.
Proof. With X = ∫ ρ([b,β)) w(dρ), Y = λ_0([b,β)): by Hölder (or concavity of t^δ),
∫ ρ([b,β))^δ w(dρ) ≤ |w|^{1−δ} X^δ and Y ≤ λ_0(K)^{1−δ} Y^δ; then a^{1−δ}x^δ + c^{1−δ}y^δ ≤ (a + c)^{1−δ}(x + y)^δ with
|w| + λ_0(K) = 1 and X + Y = G(b). Strictness: M_κ(u,1;δ) > M_0(u,1;δ) = u^δ for κ > 0, 0 < u < 1 (strict power-mean). ∎
Equivalently, f_t = (1−δ)t^δ + δ t^{δ−1} 1_{[b,β)} (t = G(b)) satisfies (D1) for *all* probabilities ρ (tangent line of u^δ)
and (D3), and ∫ f_t dμ = G(b)^δ. It violates (D2) when t < 1, which is why the monotone part can beat the barrier; but:
- if p is nondecreasing on J, (Mix⁺) proves (BG_κ) for every κ ≤ 1 (λ_inc = μ|_J gives val = 1 − δμ(J) ≥ φ_κ(G(b)), since
  φ_κ(u) ≤ M_1(u,1;δ) = 1 − δ(1 − u)); this is BN's easy case;
- if p is nonincreasing on J, every nondecreasing g ≤ p on J satisfies g ≤ p(b−) (g(x) ≤ g(y) ≤ p(y) for x < y < b), so with
  ℓ = λ_inc(J) ≤ ℓ_max := min(p(b−)|J|, μ(J)): val ≤ (1−δ)ℓ + (1−ℓ)^{1−δ}G^δ ≤ (1−δ)ℓ_max + (1−ℓ_max)^{1−δ}G(b)^δ
  [proved] (same Hölder step for the rest; the bound increases in ℓ because G ≤ 1 − ℓ). At the κ = ½ model on (0,2) with
  b = 1, δ = ½ this upper bound is 0.6036 > φ_κ(G) = 0.5625, so this simple bound does not decide the case; the LP suggests
  Φ⁺ ≈ 0.534 there (§6), i.e. failure.

## 4. Combination of the monotone part with a remainder

Lemma 4.1 (Combination Lemma) [proved]. Let κ ≤ 1. Suppose μ = λ_inc + ν with λ_inc a measure on J with nondecreasing density
and ν ≥ 0 with ν([b,β)) = G(b) (all mass of [b,β) is in ν), r := ν(K) > 0, and suppose

  ν(B′) ≤ r − M_κ(G(b), r; δ) = r χ_κ(ν(J)/r)  for all B′ ∈ 𝓑_b   (4.1)

(the boundary-gap inequality for ν/r). Then μ(B′) ≤ χ_κ(μ(J)) for all B′ ∈ 𝓑_b.
Proof. Put ℓ = λ_inc(J) = 1 − r and G = G(b) ≤ r. By Fact 1.2 and (4.1), μ(B′) ≤ δℓ + r − M_κ(G, r; δ), and we need this to be
≤ 1 − M_κ(G, 1; δ), i.e. M_κ(G,1;δ) − M_κ(G,r;δ) ≤ (1−δ)(1 − r). The function t ↦ M_κ(G,t;δ) is concave (κ ≤ 1), with
derivative (1−δ)(M_κ(G,t;δ)/t)^{1−κ} for G, t > 0, so the left side is ≤ (1−δ)(M_κ(G,r;δ)/r)^{1−κ}(1 − r) ≤ (1−δ)(1 − r),
because M_κ(G,r;δ) ≤ max(G,r) = r. (G = 0: both sides are trivial.) ∎

Comment. `audit_hostile.md` §1 notes that splitting J at the mode (monotone bound on one piece, mixture on the other) does not
combine to χ_κ(μ(J)) because χ_κ is not additive. Lemma 4.1 avoids that: the monotone part and the remainder share the whole gap;
only the measure is split, and the comparison with χ_κ is made once. What remains is to bound the remainder, see §5 and §7.
The perspective (r, v) ↦ rχ_κ(v/r) is convex and 1-homogeneous, hence subadditive: summing (4.1) over several remainders loses.
So Lemma 4.1 is special to the monotone part, whose bound δℓ is linear and smaller than its χ_κ-share.

## 5. Lemma T: transport decomposition (κ < 0)

Lemma 5.1 (Lemma T) [proved]. Let κ = −1/m < 0 and let ν be a probability on K = (α, β) with continuous density q > 0 and tail
G(x) = ν((x, β)). Put Ψ = G^{−1/m}: K → (1, ∞). Assume Ψ is convex and Ψ′ is log-concave on K. For s > 0 let ρ_s be the
probability on K with tail ρ_s((x,β)) = exp(−s(Ψ(x) − 1)). Then each ρ_s is log-concave, ν = ∫ ρ_s Γ(m,1)(ds), and for every
b ∈ K, δ ∈ (0,1), B′ ∈ 𝓑_b:

  ν(B′) ≤ ∫ (1 − ρ_s([b,β))^δ) Γ(m,1)(ds) = 1 − φ_κ(G(b)) = χ_κ(ν((α,b))).

Proof. Ψ increases continuously from 1 (x → α) to ∞ (x → β), so ρ_s is a probability on K with density
s Ψ′(x) exp(−s(Ψ(x) − 1)), log-concave as the product of the log-concave Ψ′ and the log-concave e^{−sΨ} (Ψ convex). By the
Laplace transform of Γ(m,1), ∫_0^∞ e^{−sθ} s^{m−1} e^{−s} ds/Γ(m) = (1 + θ)^{−m}; with θ = Ψ(x) − 1 this gives
∫ ρ_s((x,β)) Γ(m,1)(ds) = Ψ(x)^{−m} = G(x) for all x, so the mixture equals ν. Fact 1.1 for each ρ_s and integration give
ν(B′) ≤ 1 − ∫ e^{−sδ(Ψ(b)−1)} Γ(m,1)(ds) = 1 − (1 + δ(Ψ(b) − 1))^{−m} = 1 − (δG(b)^{−1/m} + 1 − δ)^{−m}. ∎

Remarks 5.2.
(a) [proved] If ν is κ-concave, Ψ = G^κ is automatically convex: half-lines are convex and
(tx+(1−t)y, β) ⊇ t(x,β) + (1−t)(y,β), so G(tx+(1−t)y) ≥ M_κ(G(x),G(y);t), i.e. G^κ is convex (κ < 0). Only "Ψ′ log-concave"
is an extra hypothesis.
(b) [proved] Tail-variable form. Write I(u) = q(G^{−1}(u)) and j(u) = I(u)/u^{1−κ} (j ≡ const for ν_κ). Then Ψ′(x) = j(G(x))/m and
(log Ψ′)″(x) = I(u) (u^{1−κ} j′(u))′ at u = G(x) (use d/dx = −I(u) d/du twice). So: Ψ′ log-concave ⟺ u ↦ u^{1−κ}j′(u) is
nonincreasing on (0,1). For comparison, ν is κ-concave ⟺ I^{1/(1−κ)} = u j^{1/(1−κ)} is concave on (0,1) (Borell's density
criterion q^{κ/(1−κ)} convex, rewritten in u by the same chain rule).
(c) [proved] Lemma T is not vacuous beyond monotone densities. Example: j(u) = 1 + M(1 − u), M > 1 − κ. Then
u^{1−κ}j′ = −M u^{1−κ} is decreasing, I^{1/(1−κ)} = u(1 + M(1−u))^{1/(1−κ)} is concave (product rule: 2g′ + ug″ < 0 with
g = (1 + M(1−u))^{1/(1−κ)}, g′ < 0, g″ < 0), so ν is κ-concave; the density near the left end α (finite, I(1) = 1) increases,
because I′(1) = (1−κ) − M < 0; the right tail is model-like (I(u) ~ (1+M)u^{1−κ}, u → 0). For such ν, every left boundary gap
is handled by Lemma T with no loss, whatever b.
(d) [proved] Limits of Lemma T. If I(u) ~ c(1 − u)^γ as u → 1 (behaviour of the density at the left end), then
u^{1−κ}j′(u) ~ −cγ(1−u)^{γ−1} near u = 1, which is nonincreasing only if γ ≤ 1. A power-type left tail (α = −∞, q ~ |x|^{−(m+1)}
as for κ-concave measures with this tail) has γ = 1 − κ > 1, so Lemma T fails for it; this includes both hostile counterexamples
to Lemma M′. If β < ∞ and q(β−) > 0, then Ψ′ ~ c(β − x)^{−1/m−1} near β, which is log-convex there; Lemma T fails again.
So Lemma T needs (roughly) β = ∞ with model-like right tail and a non-heavy left end.
(e) [proved] Lemma T and the monotone part do not combine through Lemma 4.1 in the obvious way: if λ_inc ≠ 0 has nondecreasing
density g on J, the remainder ν = μ − λ_inc has density jumping up by g(b−) > 0 at b, so log Ψ_ν′ jumps up at b and Ψ_ν′ is not
log-concave. A combined lemma needs a different remainder bound (this is the gap the LP fills numerically, §6).
(f) Lemma T is a (Lin)-derivation of all left-boundary-gap inequalities of ν at once (the decomposition does not depend on b or
δ). It is the pushforward of the exponential decomposition of ν_κ by the increasing map T = G^{−1} ∘ S, S(ξ) = (1+ξ/m)^{−m};
the hypothesis says exactly that the pushed exponential components stay log-concave. Lemma M′ used e^{−sV} instead, which keeps
log-concavity for free but does not transfer the tails exactly.

## 6. Numerics (evidence only)

Method (`code_B/gaplp.py`, `colgen.py`, `run_cg.py`, `run_m3.py`). μ is replaced by its masses on 60–120 cells (geometric near
long tails); a column is the vector of cell masses of a log-concave piece (exponential on [e_i, e_j], or two-slope concave-log
pieces, generated by random pricing), with value ρ([b,β))^δ; monotone columns are 1_{(e_i,b)}; the LP maximizes val subject to
"sum of columns ≤ cell masses". This is a relaxation in one direction (cell masses instead of densities) and a restriction in
the other (finitely many columns, heuristic pricing), so it is neither an upper nor a lower bound; it is evidence.

| case | δ | G(b) | target φ_κ(G) | gamma (Lemma M) | (Mix) LP | (Mix⁺) LP |
|---|---|---|---|---|---|---|
| CE1: V = max(1,1−x) on (−1000,5), m = 1, b = 0 | 0.5 | 0.8334721 | 0.9091735 | 0.9076604 | 0.9094720 (+3.0e−4) | — |
| CE1 with R = 10 | 0.01 | — | 0.9990020 | 0.9989460 | 0.9989812 (−2.1e−5) | — |
| CE2 (hostile, truncated at −1000) | 0.01 | 0.8999991 | 0.9988901 | 0.9988380 | 0.9988778 (−1.2e−5) | 0.9990000 (+1.1e−4) |
| V = 1+|x| on (−300,300), m = 1, b = 0.5 | 0.5 | 0.3327778 | 0.4993747 | — | — | 0.6231292 (+1.2e−1) |
| same, b = 1 | 0.5 | 0.2491667 | 0.3989326 | — | — | 0.5241543 (+1.3e−1) |
| same, b = 3 | 0.5 | 0.1237500 | 0.2202447 | — | — | 0.3201619 (+1.0e−1) |
| same, b = 0.5 | 0.1 | 0.3327778 | 0.8329857 | — | — | 0.9116795 (+7.9e−2) |
| same, b = 1 | 0.1 | 0.2491667 | 0.7684400 | — | — | 0.8730410 (+1.0e−1) |
| same, b = 3 | 0.1 | 0.1237500 | 0.5854524 | — | — | 0.7545635 (+1.7e−1) |
| κ = ½ model, density 1 − x/2 on (0,2), b = 1 | 0.5 | 0.25 | 0.5625 | — | G^δ = 0.5 (Prop. 3.2) | 0.5343144 (−2.8e−2) |

(Margins vs target in parentheses.) Readings: [numerical] the hostile counterexamples to Lemma M′ are not obstructions for
(Mix⁺) — the monotone part does almost all the work there (for CE2, val ≈ 1 − δμ(J)). [numerical] Without the monotone part, at
small δ, the best decomposition found stays below the target on both counterexamples; the margins are tiny and not certified.
[numerical] κ = ½: the monotone part lifts val above G^δ, but not to the target. The dual vector of this LP has a large spike
in the last cell before b (it pays for (D2) where p is smallest) and a decreasing profile on (0, 0.95).

## 7. Open, failed, next

- Open (task (c)): **Lemma Mix⁺(κ)**, κ < 0: for every κ-concave μ on K and b ∈ K, Φ⁺(μ,b,δ) ≥ φ_κ(G(b)). With §1 it would give
  (K_κ), n = 1, in (1D+) from (LC). Proved special cases: p nondecreasing on J (Prop. 3.2 remark), the model (Prop. 3.1),
  Lemma T's class (Lemma 5.1). Numerical support: §6.
- In progress: certify the κ = ½ failure via Prop. 2.4 (search over (s,t,a) for the LP dual).
- Failed routes (details to be added): gamma mixture (hostile); uniform decompositions; transport decomposition for heavy left
  tails (Remark 5.2(d)); naive combination of Lemma T with a monotone part (Remark 5.2(e)).
