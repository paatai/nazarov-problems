# Constructor B — N104 / P051-Q1: gap-level certificates, a replacement lemma for κ < 0, and the κ > 0 barrier

Author: Curated by Paata Ivanisvili. Second pass, 2026-12-07 (started 16:16 UTC). Notation as in `NOTE.md` §2;
[DT] = `paper/dilation-transport/main.tex`; [BN], [NSV] as in `NOTE.md`; [FG] = M. Fradelizi, O. Guédon, *The extreme points of
subsets of s-concave probabilities and a geometric localization theorem*, Discrete Comput. Geom. 31 (2004) 327–335 (Theorem 2,
checked in a copy in /tmp). Code: `code_B/` (Python, numpy/scipy; LP solver HiGHS through `scipy.optimize.linprog`).

STATUS: COMPLETE (2026-12-07, 18:05 UTC). All sections written and cross-checked; §§5.3–5.4 (level splitting, two-piece
gamma validity, right-truncation transfer) are the main additions of the last hour.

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
- (§3) [proved] **Theorem 3.3 (main negative, task (b)).** For 0 < κ < 1 — in particular κ = 1/n, n ≥ 2, i.e. (1.3) at the cone —
  no (Mix⁺) certificate (with the monotone part and pieces on arbitrary subintervals; also with a per-piece δ′ and relative
  cores, and with n-dimensional pieces for cylinder sets, Remarks 3.4(b),(c)) reaches the target at the model configuration;
  for (Mix⁺) itself the optimal value is attained, hence strictly below the target, so no limit of certificates works
  either. Mechanism, now proved for this class: at the extremal configuration every (LC) instance used must be an equality,
  equality forces exponential pieces on a half-line, and the κ-model (κ > 0) has bounded support; the only other tight
  input, a uniform monotone piece, needs a constant density, which is the case κ = 1. [numerical] Size of the gap:
  Φ⁺ ≤ 0.5353 vs 0.5625 (n = 2) and Φ⁺ ≤ 0.3775 vs 0.4219 (n = 3), by cutting-plane dual certificates (§6).
- (§4) [proved] **Combination Lemma**: a nondecreasing-density part plus a remainder that satisfies the boundary-gap
  inequality for its own normalization combine to the boundary-gap inequality for μ (all κ ≤ 1). This answers the objection
  "χ_κ is not additive" of `audit_hostile.md` §1: the combination is over *measures*, not over pieces of the gap.
- (§5) [proved] **Lemma T (transport decomposition; a correct replacement for Lemma M′ on a subclass).** κ = −1/m < 0. If the tail
  G of μ satisfies "(G^{−1/m})′ is log-concave on K", then μ is a gamma mixture of the log-concave measures ρ_s with tails
  exp(−s(G^{−1/m} − 1)), and integrating (LC) for the ρ_s gives the boundary-gap inequality μ(B′) ≤ χ_κ(μ(J)) for *every* left
  boundary gap, with no loss. The hypothesis is equivalent to: u ↦ u^{1−κ} j′(u) nonincreasing, j(u) = I(u)/u^{1−κ}, I = density
  in the tail variable. It covers non-monotone densities (explicit family), but fails for every density with a power-type left
  tail and for every density positive at a finite right end; so it does not cover the hostile counterexamples to Lemma M′.
- (§5.3) [proved] **Level splitting (Prop. 5.3).** For p = V^{−(m+1)} and b right of the mode, μ = min(p,c)·1_J + min(p,c)·1_{[b,β)}
  + (p − c)_+, 0 ≤ c ≤ p(b), is a (Mix⁺) certificate: monotone part, neutral part, and the gamma mixture of the κ-concave
  measure (p − c)_+ (its V_c is convex). c = 0 is Lemma M′; c = p(b) is the monotone envelope, which proves (BG_κ) whenever the
  cap ∫_J (p − p(b))_+ is small (Cor. 5.4; covers Counterexample 2). Giving the level-c layer right of b to the neutral part
  removes the jump obstruction of Remark 5.2(e).
- (§5.3) [proved] **Prop. 5.5.** For V = max(1 − εx, 1 + ax) on the whole line (heavy left tail, where Lemma T fails), the gamma
  mixture is valid for every b and δ, strictly unless V is the model: its value is θ^δ(1 + δab)^{−m}, θ = ε/(ε+a).
- (§5.3) [numerical] **Conjecture H**: the best c in Prop. 5.3 always reaches φ_κ(G(b)). In a scan of 360 right-truncated
  configurations the gamma mixture (c = 0) fails in 96, the envelope (c = p(b)) in 89, both in one, the best c in none
  (smallest relative margin 0.11%). Conjecture H would give Lemma Mix⁺(κ), hence (K_κ), n = 1, in (1D+).
- (§5.4) [proved] **Right truncations can be removed (Lemma 5.6, Cor. 5.7).** Since χ_κ(t)/t is nondecreasing, the
  boundary-gap inequality passes from a measure to its normalized restriction to (α, β). Every κ-concave measure on (α, β) is
  a limit of such restrictions of κ-concave measures on (α, ∞) (affine continuation of V). So it suffices to derive (BG_κ) on
  half-lines (α, ∞); with Prop. 5.5 this proves (BG_κ) from (LC) for every right truncation of two-piece V, including
  Counterexample 2 of the hostile audit. [numerical] The gamma mixture alone still fails on some half-line measures (a long
  flat stretch after the mode; 119 of 648 three-piece configurations), where the level splitting succeeds (all 1296
  three-piece configurations, 3 of which need an interior level c).
- (§6) [numerical] LP experiments (cellwise relaxation, column generation; evidence only): (Mix⁺) reaches the target on the
  two hostile counterexamples to Lemma M′ (for the first one trivially: its density is nondecreasing on the gap), on V = 1+|x|,
  and on a near-model family with heavy left tail (V = max(1−εx, 1+x/m), ε up to 1000, δ down to 0.02), where the converged
  margins are small but positive (e.g. +5.3e−4, +2.7e−3) and shrink as ε → ∞; (Mix) without the monotone part appears to fail
  at δ = 0.01 on both hostile counterexamples (margins −1.2e−5, −2.1e−5, not certified); the gamma mixture of the measure
  itself stays below the target at Counterexample 2 also after any right truncation of the support (−4.0e−3 … −5.7e−5),
  whereas the gamma mixture of the untruncated extension succeeds (Cor. 5.7(ii)). Three random piecewise-linear V: (Mix⁺)
  converged with large margins.
- Open (smallest missing lemma, §7): **Lemma Mix⁺(κ)**: for every κ-concave μ (κ < 0) and every b, some (Mix⁺) certificate
  reaches φ_κ(G(b)); explicit form: Conjecture H; by Cor. 5.7(i) it is enough to prove either on half-lines (α, ∞). With §1 it
  would give (K_κ), n = 1, in (1D+) from (LC). Evidence for: §§5.3–5.4, 6. Not proved. The κ > 0 picture (Theorem 3.3) shows
  that this lemma is genuinely κ-sensitive: it is false for every κ ∈ (0,1) at the model.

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
used in constructor_A Thm 5.1 (audited VALID as an implication, `audit_hostile.md` A7). For κ < 0, half-lines (α, ∞) suffice
(Cor. 5.7(i)).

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
  b = 1, δ = ½ this upper bound is 0.6036 > φ_κ(G) = 0.5625, so this simple bound does not decide the case. Theorem 3.3 does.

Theorem 3.3 (κ ∈ (0,1): no (Mix⁺) certificate at the model) [proved; strictness uses the standard fact that weak limits of
log-concave probability measures are log-concave]. Let 0 < κ < 1, c = 1/κ, ν_κ the κ-model on (0,c) (density
p(x) = (1 − κx)^{1/κ−1}, tail S(x) = (1 − κx)^{1/κ}), b ∈ (0,c), δ ∈ (0,1). Then no (Mix⁺) certificate has
val ≥ φ_κ(S(b)); moreover the supremum Φ⁺(ν_κ,b,δ) is attained, so Φ⁺(ν_κ,b,δ) < φ_κ(S(b)) = ν_κ([δb, c)). In particular, for
κ = 1/n, n ≥ 2 (the cone marginal, i.e. (1.3) for A = cone minus a slab, via NOTE C1) no gap-level linear certificate of this
kind, nor any limit of such certificates, proves the inequality.

Proof. Put B′₀ = (0, δb) ∈ 𝓑_b. By [BN §6], ν_κ(K ∖ B′₀) = φ_κ(ν_κ([b,c))), i.e. ν_κ(B′₀) = χ_κ(ν_κ(J)). By (2.1),
val ≤ 1 − ν_κ(B′₀) = φ_κ(S(b)) for every certificate, so val ≥ φ_κ(S(b)) forces equality in (2.1) at B′ = B′₀, and since (2.1)
is a sum of the three inequalities ρ(B′₀) ≤ 1 − ρ([b,c))^δ (w-a.e.), λ_inc(B′₀) ≤ δλ_inc(J), λ_0(B′₀) ≤ λ_0(J), each is an
equality. We show this is impossible.
(i) Pieces. Let ρ be log-concave on [0,c] and not a Dirac mass, and T(x) = ρ([x,c]); T is log-concave (apply the definition
[BN (1.4)], κ = 0, to the half-lines [x,c], since [tx+(1−t)y, c] ⊇ t[x,c] + (1−t)[y,c]) and T(0) = 1. Equality reads
T(δb) = T(b)^δ T(0)^{1−δ}. If T(b) = 0 this says T(δb) = 0: ρ is supported in [0,δb]. If T(b) > 0, the concave function log T
meets its chord over [0,b] at the interior point δb, hence is affine on [0,b]: T(x) = e^{−λx} there, λ ≥ 0. If λ = 0, ρ is
supported in [b,c]. If λ > 0, ρ has density λe^{−λx} on (0,b), so its log-density has slope −λ there and, by concavity, its
density is ≤ λe^{−λx} on (b,c); then T(b) ≤ e^{−λb} − e^{−λc} < e^{−λb}, a contradiction (c < ∞). A Dirac mass δ_x is tight
only for 0 < x < δb or x ≥ b. So w-a.e. piece carries no mass in (δb, b).
(ii) Monotone part. With g nondecreasing on (0,b), ∫_0^{δb} g = δ∫_0^b g iff the averages of g over (0,δb) and (δb,b) agree,
iff g is a.e. constant (= θ) on (0,b).
(iii) Neutral part. λ_0(B′₀) = λ_0(J) means λ_0([δb, b)) = 0.
Hence ν_κ restricted to (δb, b) equals θ·Lebesgue, i.e. p is a.e. constant on (δb,b). But p is strictly decreasing for κ < 1.
Attainment. Certificates are triples (w, λ_inc, λ_0) with ∫ρ w(dρ) + λ_inc + λ_0 = ν_κ. Take a maximizing sequence. The set
𝓛̄ of log-concave probabilities on [0,c] (Diracs included) is weakly compact (closed in the compact P([0,c]) by the standard
fact quoted, which follows from Borell's set-function definition tested on open intervals and the portmanteau theorem); so along a subsequence w_n → w weakly as measures on 𝓛̄ (|w_n| ≤ 1). The densities g_n of λ_inc,n are
nondecreasing and ≤ p ≤ 1, so by Helly's theorem g_n → g a.e. along a further subsequence, and λ_inc,n → λ_inc in total
variation. Then λ_0 := ν_κ − ∫ρ w(dρ) − λ_inc ≥ 0 is the weak limit of λ_0,n, so (w, λ_inc, λ_0) is a certificate. Now
val_n = G + (1−δ)λ_inc,n(J) + ∫ h dw_n, h(ρ) = ρ([b,c])^δ − ρ([b,c]) (because λ_0,n([b,c]) = G − ∫ρ([b,c]) w_n(dρ)). The bounded
function h is continuous at every ρ with ρ({b}) = 0, and w-a.e. ρ has this property since ∫ρ({b}) w(dρ) ≤ ν_κ({b}) = 0. Hence
∫ h dw_n → ∫ h dw and val_n → val(w, λ_inc, λ_0). So the supremum is attained, and by the first part it is < φ_κ(S(b)). ∎

Remarks 3.4.
(a) [proved] κ = 1 is the boundary case: the model is uniform on (0,1), and the certificate λ_inc = μ|_J (θ = 1) is tight;
consistent with (ii). For κ ≤ 0 the model lives on a half-line and exponential pieces are tight (Prop. 3.1); the obstruction in
(i) is exactly c < ∞.
(b) [proved] The same proof works if each piece ρ, supported on [s,t], may use (LC) at its own δ′ ∈ (0,1) through the part of its
relative core that is guaranteed by the closed core: [b_{δ′}(s), t] with b_{δ′}(s) = s + (δ/δ′)(b − s) for δ′ ≤ δ (and [b,t] for
δ′ ≥ δ, which only weakens the bound). Tightness at B′₀ again forces log T affine on [s, b_{δ′}(s)] together with T constant on
[δb, δb + (1−δ)s] (note δb = δ′b_{δ′}(s) + (1−δ′)s − (1−δ)s), which leaves only pieces supported in [0,δb] or in [b,c].
(c) [proved] n-dimensional pieces add nothing for cylinder sets: if Ã = K̃ ∩ P^{-1}(A) and K_θ ⊂ K̃ is convex, the core of
Ã ∩ K_θ relative to K_θ is K_θ ∩ P^{-1}(core of A ∩ P(K_θ) relative to P(K_θ)) (along a segment the x-coordinate is affine, and
from any point of K_θ every x-value of P(K_θ) is reached by a segment in K_θ). So (LC) for an n-dimensional log-concave piece
ν_θ on K_θ is (LC) for its log-concave marginal on the interval P(K_θ) with its relative core: case (b).
(d) Coverings make the class degenerate. If one allows μ|_J ≤ (sum of pieces) instead of μ = (sum of pieces) (pieces need not be
parts of μ), the exact value sup_{B′∈𝓑_b} μ(B′) is always reached without any use of (LC): it is the value of the linear
program max{∫ h p : 0 ≤ h ≤ 1, ∫_y^b h ≤ δ(b−y)}, whose dual is min{∫ π + δ∫ g : p ≤ π + g, g nondecreasing} — a nondecreasing
"monotone piece" g (not ≤ p) plus a trivial part. At the κ-model (p decreasing) the dual optimum is g ≡ p(δb), π = (p − p(δb))_+:
this is the Lebesgue bathtub bound μ(B′) ≤ μ((0,δb)), and (BG_κ) then follows from κ-concavity of the tail alone
(S(δb) ≥ M_κ(S(b), S(0); δ)). So "covering" certificates carry no (LC) content; (Mix⁺) (decompositions of μ) is the natural
class in which "(LC) is the source of the inequality".
(e) Nonlinear combination does not help within the same premises: the best bound on μ(B′) obtainable from the premises
{ρ(B′) ≤ 1 − ρ([b,β))^δ for all log-concave ρ ≤ μ, λ(B′) ≤ δλ(J) for all monotone λ ≤ μ|_J} is the value of a linear program
whose dual is the (Mix⁺) program (cellwise this is finite-dimensional LP duality; in the continuum it is weak duality plus the
discretization, not proved here). So Theorem 3.3 covers every argument whose only inputs at the gap are these premises.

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
(d) [proved, under the stated regularity] Limits of Lemma T. If I(u) = c(1 − u)^γ(1 + o(1)) and I′(u) = −cγ(1−u)^{γ−1}(1 + o(1))
as u → 1 (behaviour of the density at the left end), then u^{1−κ}j′(u) = −cγ(1−u)^{γ−1}(1 + o(1)), which is nonincreasing near
u = 1 only if γ ≤ 1. A power-type left tail (α = −∞, q(x) = c′|x|^{−(m+1)}(1 + o(1)) with the derivative asymptotics, as for
V^{−(m+1)} with V affine at −∞) has γ = 1 − κ > 1, so Lemma T fails for it; this includes both hostile counterexamples to
Lemma M′. If β < ∞ and q extends to a C² function near β with q(β) > 0 (e.g. truncated models), then G(x) = q(β)(β−x)(1 + O(β−x))
and (log Ψ′)″ = (log q)″ + (1 + 1/m)(q′/G + q²/G²) → +∞ as x → β, so Ψ′ is not log-concave; Lemma T fails again.
So Lemma T needs (roughly) β = ∞ with model-like right tail and a non-heavy left end.
(e) [proved] Lemma T and the monotone part do not combine through Lemma 4.1 in the obvious way: if λ_inc ≠ 0 has nondecreasing
density g on J, the remainder ν = μ − λ_inc has density jumping up by g(b−) > 0 at b, so log Ψ_ν′ jumps up at b and Ψ_ν′ is not
log-concave. A combined lemma needs a different remainder bound (this is the gap the LP fills numerically, §6).
(f) Lemma T is a (Lin)-derivation of all left-boundary-gap inequalities of ν at once (the decomposition does not depend on b or
δ). It is the pushforward of the exponential decomposition of ν_κ by the increasing map T = G^{−1} ∘ S, S(ξ) = (1+ξ/m)^{−m};
the hypothesis says exactly that the pushed exponential components stay log-concave. Lemma M′ used e^{−sV} instead, which keeps
log-concavity for free but does not transfer the tails exactly.

### 5.3 Level splitting: an explicit one-parameter (Mix⁺) certificate

Every κ-concave probability on R with κ = −1/m has a density p = V^{−(m+1)} on its support interval K = (α,β) with V convex
(Borell's criterion [BN Lemma 3.1], κ_1 = κ/(1−κ) = −1/(m+1)). Let x_m be a minimum point of V (a mode of p). If b ≤ x_m, p is
nondecreasing on J and Fact 1.2 gives (BG_κ); so let b > x_m.

**Proposition 5.3 [proved].** Let 0 ≤ c ≤ p(b) and K_c = {x ∈ K : p(x) > c} (an interval). Then

  μ = λ_inc + λ_0 + ν_c,  λ_inc = min(p,c)·1_J,  λ_0 = min(p,c)·1_{[b,β)},  ν_c = (p − c)_+,

where λ_inc has nondecreasing density on J and ν_c = V_c^{−(m+1)} on K_c with V_c = φ_c ∘ V convex,
φ_c(v) = (v^{−(m+1)} − c)^{−1/(m+1)}. Hence ν_c = ∫ ρ_{c,s} W_c(ds) with log-concave ρ_{c,s} ∝ e^{−sV_c} on K_c and
W_c(ds) = Γ(m+1)^{−1} s^m Z_c(s) ds, Z_c(s) = ∫_{K_c} e^{−sV_c}, and for every B′ ∈ 𝓑_b

  1 − μ(B′) ≥ val(c) := (1−δ) λ_inc(J) + λ_0([b,β)) + ∫ ρ_{c,s}([b,β))^δ W_c(ds).

For c = 0 this is the gamma mixture of Lemma M′. For c = p(b), ν_c lives in J and val(p(b)) = 1 − δμ(J) − (1−δ)∫_J (p − p(b))_+.

Proof. On (α, x_m] p is nondecreasing, so min(p,c) is nondecreasing there and ≤ c; on [x_m, b) p ≥ p(b) ≥ c, so min(p,c) = c.
φ_c′(v) = (1 − c v^{m+1})^{−(m+2)/(m+1)} is positive and increasing on (0, c^{−1/(m+1)}), so φ_c is convex and increasing there,
and V_c = φ_c ∘ V is convex on K_c = {V < c^{−1/(m+1)}}; φ_c(V)^{−(m+1)} = V^{−(m+1)} − c. The mixture identity is
v^{−(m+1)} = Γ(m+1)^{−1}∫_0^∞ s^m e^{−sv} ds (Z_c(s) < ∞ for s > 0: K_c is bounded if c > 0, and V grows at least linearly at
an infinite end of K since ∫ V^{−(m+1)} < ∞). The bound is (2.1) for this certificate (Fact 1.1 for each ρ_{c,s}, Fact 1.2 for
λ_inc, λ_0(J) = 0). For c = p(b): p ≤ p(b) on [b, β) (unimodality), so ν_c(J^c) = 0, every ρ_{c,s} has no mass on
[b,β), λ_0([b,β)) = G(b) and λ_inc(J) = μ(J) − ν_c(J). ∎

The level-c layer on the right of b goes to the neutral part; this is what removes the jump of Remark 5.2(e): ν_c is again
κ-concave, so the gamma mixture applies to it.

**Corollary 5.4 [proved].** If (1−δ) ∫_J (p − p(b))_+ dx ≤ 1 − δμ(J) − φ_κ(G(b)), then (BG_κ) holds at (b, δ). This covers
Counterexample 2 of `audit_hostile.md` at δ = 0.01 (cap mass < 5·10^{−7}, margin +1.1e−4 [numerical, closed-form integrals]).

**Proposition 5.5 (the gamma mixture is valid for two-piece V on the line) [proved].** κ = −1/m, ε, a > 0,
μ ∝ max(1 − εx, 1 + ax)^{−(m+1)} on K = R. For every b ∈ R and δ ∈ (0,1), (BG_κ) holds at (b, δ) through (Mix⁺): for b ≤ 0 by
Fact 1.2, and for b ≥ 0 the gamma mixture (c = 0 in Prop. 5.3) has value θ^δ(1 + δab)^{−m} > φ_κ(G(b)), θ = ε/(ε + a) < 1
(equality only in the limit θ → 1, which is the model).
Proof. ρ_s ∝ e^{−sV} is a two-sided exponential law: mass ratio (1/(sε)) : (1/(sa)) on the two half-lines, so
ρ_s([b,∞)) = θ e^{−sab} for b ≥ 0. Z(s) = e^{−s}(1/ε + 1/a)/s and ∫V^{−(m+1)} = (1/ε + 1/a)/m, so
W(ds) = s^m Z(s) ds/(Γ(m+1)∫V^{−(m+1)}) = s^{m−1}e^{−s} ds/Γ(m) = Γ(m,1)(ds), independent of ε and a. With the Laplace
transform of Γ(m,1): val = θ^δ(1 + δab)^{−m} and G(b) = θ(1 + ab)^{−m}. Put t = θ^{−1/m} ≥ 1 and X = 1 + ab ≥ 1; then
val = (t^δ(1 − δ + δX))^{−m} and φ_κ(G) = (δtX + 1 − δ)^{−m}, so val ≥ φ_κ(G) iff h(t) := δtX + 1 − δ − t^δ(1 − δ + δX) ≥ 0.
h(1) = 0 and h′(t) = δX − δt^{δ−1}(1 − δ + δX) ≥ δX − δ(1 − δ + δX) = δ(1−δ)(X − 1) ≥ 0 for t ≥ 1; for X = 1, h(t) > 0 for
t > 1 by the weighted AM–GM inequality, and for X > 1, h′ > 0 on (1, ∞). ∎

This is the near-model family of §6 without the truncation at ±1000, so the small positive margins seen there are explained
(m = 1, ε = 100, a = 1, b = 1, δ = ½: val = θ^{1/2}/1.5 = 0.663358, φ_κ(G) = (1/θ + ½)^{−1} = 0.662252, margin +1.1e−3 on R,
against +1.2e−3 for the truncated version). By itself it does not cover right truncations, which the reduction of §1 needs
(restrictions to subintervals), and the gamma mixture of a right-truncated measure can fail: Counterexamples 1–2 have a
finite right end with p > 0 there, and so do all configurations of the scan below. §5.4 shows how to pass from Prop. 5.5 to
all right truncations of two-piece V.

**Conjecture H (sharpened smallest missing lemma).** κ = −1/m, μ κ-concave on an interval K, b ∈ K to the right of a mode,
δ ∈ (0,1): max_{0 ≤ c ≤ p(b)} val(c) ≥ φ_κ(G(b)). With Fact 1.2 (b left of the mode) and §1 it would give (K_κ), n = 1, in
(1D+); by Cor. 5.7(i) it is enough to prove it for half-lines K = (α, ∞).

[numerical, `code_B/hybrid.py`, `scan_hybrid.py`, `laplace_mix.py`, `test_halfline.py`] Evidence. (i) c = 0 alone (Lemma M′)
reaches the target on V = 1+|x|, on the near-model family of §6 (all eleven rows), on three random piecewise-linear V (§6) and
on 180 random half-line V (§5.4); it fails on right-truncated configurations of the hostile type and on half-line measures
with a long flat stretch after the mode (§5.4, remarks (a), (c)); it reproduces the hostile values (e.g. 0.9988380 at
Counterexample 2, δ = 0.01). (ii) Scan of
360 configurations V = max(1 − εx, 1 + ax), m = 1, K = (−1000, hi), ε ∈ {1, 3}, a ∈ {0.003, 0.01, 0.03, 0.1, 0.3},
b ∈ {0.003, 0.01, 0.03, 0.1, 0.3, 1}, δ ∈ {0.01, 0.05, 0.2}, hi ∈ {10, 1000}, c on a 9-point grid in [0, p(b)]: c = 0 fails in
96 configurations, c = p(b) fails in 89, both fail in one (ε = 3, a = 0.03, b = 0.1, δ = 0.01, hi = 10: −5.4e−6 and −6.7e−6),
and the best c reaches the target in all 360 (there +3.0e−5); the smallest relative margin (val − φ_κ)/(1 − φ_κ) is 0.11%
(ε = 3, a = b = 0.003, δ = 0.2, hi = 1000). Values at c = 0 and c = p(b) were re-checked in 40-digit arithmetic (agreement to
≈ 1e−11).

### 5.4 Right truncations can be removed

**Lemma 5.6 (right-truncation transfer) [proved].** κ ≤ 1. Let μ̃ be a probability on (α, β̃), α < b < β < β̃ ≤ ∞, with
Z = μ̃((α,β)) > 0, and μ = μ̃(· ∩ (α,β))/Z. If μ̃(B′) ≤ χ_κ(μ̃(J)) for all B′ ∈ 𝓑_b, then μ(B′) ≤ χ_κ(μ(J)) for all B′ ∈ 𝓑_b.
Proof. J = (α,b) and 𝓑_b are the same for μ and μ̃. φ_κ(G) = M_κ(G,1;δ) is concave in G (κ ≤ 1), so χ_κ(t) = 1 − φ_κ(1−t)
is convex on [0,1] with χ_κ(0) = 0, and χ_κ(t)/t is nondecreasing. With t = μ̃(J) ≤ v = μ(J) = t/Z (if t = 0 there is
nothing to prove): μ(B′) = μ̃(B′)/Z ≤ χ_κ(t)/Z = v · χ_κ(t)/t ≤ χ_κ(v). ∎

**Corollary 5.7 [proved].** κ = −1/m.
(i) If (BG_κ) follows from (LC) (through (Mix⁺) certificates, or any other argument whose analytic input is (LC)) for every
κ-concave probability on every interval (α, ∞), α ∈ [−∞, ∞), then it follows from (LC) for every κ-concave probability on
every interval.
(ii) (BG_κ) follows from (LC) for every restriction of μ_{ε,a} ∝ max(1 − εx, 1 + ax)^{−(m+1)} (ε, a > 0) to an interval
(−∞, R), every b < R and every δ: Prop. 5.5 for μ_{ε,a}, then Lemma 5.6. This includes Counterexample 2 of `audit_hostile.md`
(ε = 1, a = 0.01, R = 10), where the gamma mixture of μ itself fails. Likewise every right truncation of a measure in Lemma T's
class is covered.
Proof of (i). Let μ = V^{−(m+1)} (normalized) on (α, β), β < ∞, and b < β_k ↑ β. Let V_k = V on (α, β_k] and
V_k(x) = V(β_k) + a_k(x − β_k) for x > β_k, with a_k = max(V′_+(β_k), 1) (finite, β_k interior). V_k is convex and V_k^{−(m+1)}
is integrable on (α, ∞), so μ̃_k ∝ V_k^{−(m+1)} is κ-concave on (α, ∞) and its normalized restriction to (α, β_k) is μ_k, the
normalized restriction of μ. Lemma 5.6 gives (BG_κ) for μ_k. For fixed B′ ∈ 𝓑_b, μ_k(B′) → μ(B′) and μ_k(J) → μ(J), and χ_κ is
continuous. ∎

The transfer uses (LC) for log-concave pieces of μ̃_k, which are not pieces of μ; this is still a derivation from (LC) plus the
convexity of χ_κ (it is not a covering certificate in the sense of Remark 3.4(d): the dominating measure is itself κ-concave
and is bounded through (LC) only).

Remark 5.8 [proved]. Extensions do not circumvent Theorem 3.3. Let 0 < κ < 1 and let μ̃ be any probability on (0, β̃),
β̃ > c = 1/κ, whose normalized restriction to (0, c) is the κ-model ν_κ (μ̃ need not be κ-concave). In a (Mix⁺) certificate
for μ̃, no log-concave piece has mass on both sides of c: its density is ≤ Zp near c−, where p(c−) = 0, while a log-concave
density is continuous and positive inside its support interval. So the pieces split into pieces of Zν_κ and pieces on
[c, β̃), and the latter earn exactly their mass, like the neutral part. Writing val = Z·val_0 + (1 − Z), where val_0 is the
value of the induced certificate for ν_κ, the bound transferred by Lemma 5.6 is ν_κ(B′) ≤ (1 − val)/Z = 1 − val_0: no better
than a certificate for ν_κ itself, which Theorem 3.3 bounds. (The monotone part of μ̃ lives on J ⊂ (0, c) and is a monotone
part for Zν_κ.)

[numerical, `laplace_mix.py`] Two remarks on what remains. (a) The gamma mixture alone is not enough on (α, ∞): for
V = max(1 − x, 1 + 0.01x, 1.1 + A(x − 10)) on R (m = 1, b = 0.01, δ = 0.01) it misses the target by 3.5e−5 (A = 10) and
5.2e−5 (A = 100); as A → ∞ this tends to Counterexample 2. The level splitting with c ∈ [0.5, 1]·p(b) gives +1.1e−4 there.
(b) On 180 random piecewise-linear V on (α, ∞) (1–3 affine pieces on each side of the mode, κ ∈ {−1, −½, −⅓}, b log-uniform
in (0.01, 30), δ ∈ {0.5, 0.2, 0.05, 0.01}, 70 of them with a finite left end α where p(α) > 0) the gamma mixture alone reaches
the target in all cases; steep right kinks after a flat stretch, as in (a), are rare in such samples. (c) Three-piece
V = max(1 − εx, 1 + ax, 1 + aR + A(x − R)) on (−10^7, 10^7), m = 1 (`scan_kink.py`), ε ∈ {0.3, 1, 3}, a ∈ {0.003, 0.03, 0.3},
R ∈ {0.3, 3, 30}, A ∈ {3, 30, 300}, b ∈ {0.1, 0.5, 0.9, 2}·R, δ ∈ {0.01, 0.1}: 648 configurations; the gamma mixture and the
best c reach the target in all, the envelope fails in 205. With b ∈ {0.001, 0.003, 0.01, 0.03}·R instead (b near the mode,
after which comes a long flat stretch): 648 configurations; the gamma mixture fails in 119, the envelope in 66, both in 3
(e.g. ε = 3, a = 0.03, R = 30, A = 30, b = 0.09, δ = 0.01: −3.5e−7 and −8.0e−6), and the best c reaches the target in all
(there +6.6e−6); smallest relative margin 1.2%. So on half-lines the gamma mixture fails as soon as a long flat stretch
follows the mode, not only near Counterexample 2, and Conjecture H survives.
So, after Corollary 5.7(i), the smallest missing lemma is Conjecture H for κ-concave measures on half-lines (α, ∞).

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
| V = 1+|x| on (−300,300), m = 1, b = 0.5 | 0.5 | 0.3327778 | 0.4993747 | 0.5652140 | — | 0.6231292 (+1.2e−1) |
| same, b = 1 | 0.5 | 0.2491667 | 0.3989326 | 0.4706188 | — | 0.5241543 (+1.3e−1) |
| same, b = 3 | 0.5 | 0.1237500 | 0.2202447 | 0.2814284 | — | 0.3201619 (+1.0e−1) |
| same, b = 0.5 | 0.1 | 0.3327778 | 0.8329857 | 0.8884547 | — | 0.9116795 (+7.9e−2) |
| same, b = 1 | 0.1 | 0.2491667 | 0.7684400 | 0.8479291 | — | 0.8730410 (+1.0e−1) |
| same, b = 3 | 0.1 | 0.1237500 | 0.5854524 | 0.7169999 | — | 0.7545635 (+1.7e−1) |
| κ = ½ model, density 1 − x/2 on (0,2), b = 1 | 0.5 | 0.25 | 0.5625 | — | G^δ = 0.5 (Prop. 3.2) | 0.5343144 (−2.8e−2; see the certified bound below) |

(Margins vs target in parentheses.) Readings: [numerical] the hostile counterexamples to Lemma M′ are not obstructions for
(Mix⁺): for CE1 the density is nondecreasing on J, so Fact 1.2 alone gives (BG_κ) [proved]; for CE2 it is nondecreasing on
(−∞,0) and almost constant on (0, 0.01), and the LP value is ≈ 1 − δμ(J) (now proved in two ways: Cor. 5.4, Cor. 5.7(ii)).
[numerical] Without the monotone part, at small δ,
the best decomposition found stays below the target on both counterexamples; the margins are tiny and not certified (the
cutting-plane certification below did not converge for CE2: δ = 0.01 makes the (LC) constraints of pieces with minute right
mass binding at many scales).

Certified upper bounds at the κ-models (`code_B/certify.py`; cutting planes with the complete pricing of Prop. 2.4: after each
LP solve, the dual f = y + 1_{[b,c)} is tested against all log-affine segment pieces on a grid in (s, t, a) — about 120 × 120 ×
121 points, s and t also at all cell edges, |a| up to 3000 — followed by Nelder–Mead refinement; violated pieces become
columns). U = ∫ f dμ + max(0, −min slack) is an upper bound for Φ⁺ as soon as (D1) holds for all (s,t,a); (D2), (D3) hold
exactly (checked). L is the cellwise LP value (evidence for the true Φ⁺ from below).

| model | b | δ | target φ_κ(G) | G^δ | L | U | U − target |
|---|---|---|---|---|---|---|---|
| κ = ½ (n = 2), (0,2) | 1 | 0.5 | 0.5625 | 0.5 | 0.53454 | 0.53526 | −2.7e−2 |
| κ = ⅓ (n = 3), (0,3) | 1.5 | 0.5 | 0.421875 | 0.35355 | 0.37619 | 0.37745 | −4.4e−2 |

[numerical] So at the cone configurations for n = 2, 3 the best gap-level linear certificate misses (1.3) by a definite amount
(≈ 5% and ≈ 10% of the target), consistent with Theorem 3.3 (which proves strictness but gives no size). The optimal dual has
a large spike in the last cell before b (it pays for (D2) where p is smallest), a decreasing profile on (0, b), and a bump in
the last cell before c.

Stress test of Lemma Mix⁺(κ) near the model, κ = −1/m < 0 (`certify.py --case vee`): V(x) = max(1 − εx, 1 + x/m) on
(−1000, 1000), i.e. the κ-model on the right of the mode 0 and a heavy left tail of mass ≈ 1/(εm); b > 0. As ε → ∞ this tends
to the model, where (Mix⁺) is exactly tight (Prop. 3.1); Lemma T does not apply (Remark 5.2(d)), and the monotone part can only
take min(p, p(b)). "conv." = cutting planes converged (min slack > −1e−7, so L ≈ U). Last column: the gamma mixture of
Lemma M′ (= c = 0 in Prop. 5.3), exact value in closed form (`laplace_mix.py`, 30 digits), margin vs target in parentheses.

| m | ε | b | δ | target | L | U | L − target | gamma (c = 0) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3 | 1 | 0.5 | 0.207043 | 0.449709 | — | +2.4e−1 | 0.320206 (+1.1e−1) |
| 1 | 3 | 1 | 0.5 | 0.544992 | 0.594362 | 0.594962 | +4.9e−2 | 0.577035 (+3.2e−2) |
| 1 | 10 | 1 | 0.5 | 0.624535 | 0.640416 | 0.641036 | +1.6e−2 | 0.635310 (+1.1e−2) |
| 1 | 30 | 1 | 0.5 | 0.651721 | 0.657639 | conv. | +5.9e−3 | 0.655493 (+3.8e−3) |
| 1 | 100 | 1 | 0.5 | 0.661804 | 0.664173 | conv. | +2.4e−3 | 0.663025 (+1.2e−3) |
| 1 | 1000 | 1 | 0.5 | 0.665778 | 0.666166 | 0.666350 | +3.9e−4 | 0.666000 (+2.2e−4) |
| 1 | 0.3 | 1 | 0.1 | 0.566257 | 0.842619 | — | +2.8e−1 | — |
| 1 | 3 | 0.3 | 0.1 | 0.931607 | 0.947844 | — | +1.6e−2 | 0.943301 (+1.2e−2) |
| 1 | 100 | 0.3 | 0.1 | 0.969612 | 0.970139 | conv. | +5.3e−4 | 0.969878 (+2.7e−4) |
| 1 | 30 | 3 | 0.02 | 0.940806 | 0.943542 | conv. | +2.7e−3 | 0.942722 (+1.9e−3) |
| 1 | 100 | 1 | 0.01 | 0.989883 | 0.990010 | conv. | +1.3e−4 | 0.989991 (+1.1e−4) |
| 2 | 30 | 0.3 | 0.01 | 0.996817 | 0.996878 | conv. | +6.1e−5 | 0.996842 (+2.5e−5) |

[numerical] No failure of (Mix⁺) was found for κ < 0. Two early runs with few cutting-plane rounds showed L below the target
(−5.8e−4 and −1.4e−3); both rose above the target once the cutting planes converged (rows ε = 100, b = 0.3, δ = 0.1 and
ε = 30, b = 3, δ = 0.02). The margins shrink roughly like ε^{−0.8} as the configuration approaches the model, so the
conjecture is tight there, as it must be. On this family even the plain gamma mixture of Lemma M′ reaches the target.

Three piecewise-linear V (κ = −1/m; `certify.py --case pl`, K = (−1000, 1000), all converged, so L ≈ U), with the gamma
mixture's margins at δ = 0.5 / 0.1 / 0.01:

| V | m | b | δ | target | L | U | gamma margins (δ = 0.5 / 0.1 / 0.01) |
|---|---|---|---|---|---|---|---|
| max(−1.5−3x, 1−x/2, 1+0.3x, −2.4+2x) | 1 | 1 | 0.5 | 0.488907 | 0.618311 | 0.618311 | +7.3e−2 / +6.2e−2 / +8.7e−3 |
| same | 1 | 1 | 0.1 | 0.827078 | 0.912225 | 0.912225 | (as above) |
| max(−0.8−x, 1−0.1x, 1+x/2, −6.5+3x) | 2 | 2 | 0.3 | 0.215470 | 0.400983 | 0.400983 | +6.2e−2 / +1.6e−1 / +3.5e−2 |
| max(1−5x, 1+0.1x) | 1 | 5 | 0.2 | 0.902856 | 0.905123 | 0.905123 | +2.1e−3 / +1.1e−3 / +1.3e−4 |

## 7. Open, failed, next

### 7.1 Answer to the three tasks

- Task (a), positive derivation for κ > 0: not found, and excluded for the natural gap-level class by Theorem 3.3 (with the
  extensions in Remarks 3.4(b), (c), (e)). What Theorem 3.3 does *not* exclude: arguments whose premises are not (LC) for parts
  of μ (Remark 3.4(d) shows that allowing arbitrary dominating measures makes the class degenerate, because the exact
  constrained bathtub value is then reachable without (LC)); arguments that apply (LC) to sets built from A other than through
  the closed core (relative cores of the specific A, unions, products); and genuinely multi-dimensional sets (non-cylinders).
  The cone-minus-slab losslessness check of the task: in (Mix⁺) the loss at that configuration is strict (Theorem 3.3), about
  5% of the target for n = 2 and 10% for n = 3 [numerical].
- Task (b), negative for a broader class: Theorem 3.3 [proved]. It goes beyond NOTE C3 in four ways: the decomposition may
  depend on (μ, b, δ) (gap-level, data-dependent); the elementary monotone step is included; pieces may live on subintervals
  and use (LC) at their own δ′ with relative cores; limits of certificates are excluded (attainment). The mechanism
  ("equality forces exponential configurations") is proved for the inequalities that occur. Passing to an extension of the
  measure beyond the right end (Lemma 5.6, which does help for κ < 0) gives nothing at the κ > 0 model (Remark 5.8).
- Task (c), κ < 0: correct replacement lemmas on subclasses: Lemma T [proved]; the level-splitting certificates of Prop. 5.3
  with Cor. 5.4 (small cap) [proved]; Prop. 5.5 (two-piece V on the line, heavy left tail) [proved]; the right-truncation
  transfer, Lemma 5.6 and Cor. 5.7 [proved], which reduces everything to half-lines and settles both hostile counterexamples
  inside the (LC) framework (the first by Fact 1.2, the second by Prop. 5.5 + Lemma 5.6, or by Cor. 5.4). The Combination Lemma
  [proved] removes the additivity objection to mixing the monotone step with mixtures. The gamma mixture of μ itself fails at
  Counterexample 2 for every right truncation of the support, and also on some half-line measures [numerical]. The candidate
  that suffices is Conjecture H on half-lines (an explicit one-parameter certificate), open, with numerical support (no
  failure in 360 two-piece and 1296 three-piece scan configurations, nor in the LP tests). No configuration was found where
  every admissible decomposition loses; the near-model family is tight but positive.

### 7.2 Smallest missing lemma (κ < 0)

**Lemma Mix⁺(κ).** κ = −1/m < 0, μ κ-concave on K = (α, β), b ∈ K, δ ∈ (0,1). There is a decomposition
μ = ∫ρ w(dρ) + λ_inc + λ_0 (log-concave ρ; λ_inc with nondecreasing density on (α,b); λ_0 ≥ 0) with
∫ ρ([b,β))^δ w(dρ) + (1−δ)λ_inc((α,b)) + λ_0([b,β)) ≥ φ_κ(μ([b,β))).
Known cases [proved]: p nondecreasing on (α,b) (λ_inc = μ|_J); μ log-concave (w = δ_μ, since G^δ ≥ φ_κ(G)); the model (gamma);
Lemma T's class; small cap (Cor. 5.4); V = max(1 − εx, 1 + ax) on R (Prop. 5.5); and, through Lemma 5.6 (where the bound
comes from (LC) for pieces of an extension rather than from a decomposition of μ), every right truncation of these.
Explicit form to prove: Conjecture H (§5.3), max over 0 ≤ c ≤ p(b) of the level-splitting value, and by Cor. 5.7(i) only on
half-lines (α, ∞). The first open cases: three-piece V on R with a long flat stretch after the mode (§5.4, remarks (a), (c)),
where the gamma mixture fails and an interior or top level c is needed; and two-piece V with a finite left end α. In both,
the computation of Prop. 5.5 breaks: ρ_s([b,∞)) is no longer θe^{−sab} with θ independent of s, and the mixing law of
(p − c)_+ is no longer Γ(m,1). In the scan, one configuration (ε = 3, a = 0.03, b = 0.1, δ = 0.01, R = 10) needs an interior c.

### 7.3 Failed routes (all [failed] unless marked)

- The gamma mixture (Lemma M, M′): false (constructor_A, hostile audit); also with right truncations of K at Counterexample 2
  [numerical, `code_B/gamma_trunc.py`: margins −4.0e−3 (β′ = 0.02) … −5.7e−5 (β′ = 10)]; also on half-lines, so Cor. 5.7(i)
  does not rescue it as a universal certificate (§5.4, remark (a)) [numerical, closed form].
- Decomposition of a heavy left tail into uniform pieces [u, b + t]: first-order cost exceeds the gamma's
  (e.g. 0.1142 vs 0.1061 vs the needed 0.1 at Counterexample 1, R = 10) [numerical, closed-form integrals].
- Lemma T for heavy left tails or densities positive at a finite right end (Remark 5.2(d)) [proved failure of the hypothesis].
- Naive combination of Lemma T with a monotone part (Remark 5.2(e)) [proved failure of the hypothesis].
- Uniform-in-δ (dimension-free) decompositions for κ > 0: Prop. 3.2 [proved], Theorem 3.3 [proved].
- Certifying the failure of (Mix) without the monotone part at small δ for κ < 0: cutting planes did not converge (§6).
- "Covering" certificates: they reach the exact value, but without any (LC) input (Remark 3.4(d)); not a derivation.
