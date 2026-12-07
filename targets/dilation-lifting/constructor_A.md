# Constructor A — N104 / P051-Q1: liftings, mixtures and the derivation of (K_κ) from (LC)

Author: Curated by Paata Ivanisvili. First pass, 2026-12-07. Notation and the derivation classes (Cyl), (Lin), (Push), (1D+)
are those of `NOTE.md` §2. [DT] = `paper/dilation-transport/main.tex`; [BN], [NSV] as in `NOTE.md`.
Every claim is tagged. "New" means: not in [BN], [NSV], [DT] as far as we know (no literature check done yet).

## 0. Summary

| # | Statement | Tag | New? |
|---|-----------|-----|------|
| A1 | Cylinder liftings are exact: (K̃∩P^{-1}A)_δ = K̃∩P^{-1}(A_δ) | [proved] | known in substance (NSV Claim; [DT] Prop. 8.1, Step 1); the equality for general linear P written here |
| A2 | (1.3) in all dimensions N ⟺ (K_{1/N}) for all 1/N-concave μ on R^n, n ≤ N; (LC) on cylinders = (LC) for marginals. Cyl transports each inequality without loss but never changes κ | [proved] | elementary; formulation new |
| A3 | Jensen barrier: every (Lin) derivation outputs at most μ(A_δ)^δ. Hence no (Lin) derivation gives (K_κ) for any κ ∈ (0,1], in particular not (1.3); the loss is strict at every configuration with 0 < μ(A_δ) < 1 | [proved] | new (simple) |
| A4 | κ < 0: the gamma (Laplace) mixture V^{−(m+1)} = Γ(m+1)^{−1}∫ s^m e^{−sV} ds, m = −1/κ, is lossless at the model ν_κ (each (LC) input and the mixing step are equalities) | [proved] | new |
| A5 | The naive mixture lemma (Lemma M of NOTE) is false: V = 1+|x|, κ = −1, δ = ½, b = −2 gives √2(π+2)/8 < 10/11 | [proved] (closed form) | new |
| A6 | Lemma M′ (Lemma M under the extra hypothesis "V nondecreasing on (b,β)") | [numerical] (675 structured + 36 255 random cases, no failure, equality only at the model) | — |
| A7 | Theorem: for κ < 0 and n = 1, (K_κ) follows in class (1D+) from (LC) for the log-concave measures e^{−sV}, by the gamma mixture | [conditional on Lemma M′] | new |
| A8 | Push in dimension one: core transfer for all A forces T affine (then Push ⊂ Cyl) | [proved] by citation of [DT, Prop. 8.3] (hostile-checked only) | — |
| A9 | Lemma M′ does not follow from Hölder in s with any coupling (the sufficient condition (Q) of §7 fails) | [proved] reduction, [numerical] failure of (Q) | new |

Main conclusion for the question as asked (κ = 1/n): within (Cyl), (Lin), (Push) the answer is **no** (A2, A3, A8). The
obstruction is Jensen's inequality for the concave map u ↦ u^δ, combined with the direction of the mixture relations between
the extremal measures: for κ < 0 the κ-model is a mixture of exponential models (A4); for κ > 0 the exponential model is a
mixture of κ-models (§6). For κ < 0 a derivation from (LC) is possible modulo one explicit lemma about one convex function (A7).

## 1. Conventions

K ⊂ R^n open convex (the supporting convex set), δ ∈ (0,1), φ_κ(u) = M_κ(u,1;δ), χ_κ(u) = 1 − φ_κ(1−u). For κ ≤ 1,
φ_κ is continuous, nondecreasing and concave on [0,1] with φ_κ(1) = 1 and φ_κ′(1) = δ, and χ_κ is convex, nondecreasing,
χ_κ(0) = 0 [DT, Lemma 2.1]. Hence χ_κ(u) ≥ χ_κ′(0+)u = δu. (1)
Power mean inequality: for 0 < u < 1, t ∈ (0,1), κ ↦ M_κ(u,1;t) is strictly increasing. (2)

## 2. Cylinder liftings (A1, A2)

**Lemma 2.1 [proved].** Let P: R^{n+m} → R^n be linear and surjective, K̃ ⊂ R^{n+m} convex with P(K̃) = K, A ⊂ K Borel and
à = K̃ ∩ P^{-1}(A). Then Ã_δ = K̃ ∩ P^{-1}(A_δ), the core of à computed in K̃.

*Proof.* Let x̃ ∈ K̃, x = P x̃, and let Δ̃ = [x̃, ỹ] ⊂ K̃ be a nondegenerate segment (endpoint form [BN p. 57]). Write
Δ̃(t) = x̃ + t(ỹ − x̃), t ∈ [0,1]. If P ỹ = x, then PΔ̃(t) = x for all t, so Δ̃ ⊂ à when x ∈ A and Δ̃ ∩ à = ∅ when x ∉ A.
If y := Pỹ ≠ x, then PΔ̃(t) = x + t(y − x) parametrizes the segment Δ = [x,y] ⊂ K affinely, and
mes(Ã∩Δ̃)/mes(Δ̃) = |{t ∈ [0,1] : x + t(y−x) ∈ A}| = mes(A∩Δ)/mes(Δ). (3)
(⊇) Let x ∈ A_δ and x̃ ∈ K̃ ∩ P^{-1}(x). Then x̃ ∈ Ã; for segments with Pỹ = x the ratio is 1, otherwise (3) and x ∈ A_δ give
ratio ≥ 1−δ. So x̃ ∈ Ã_δ. (⊆) Let x̃ ∈ Ã_δ; then x ∈ A. For y ∈ K, y ≠ x, pick ỹ ∈ K̃ with Pỹ = y (P(K̃) = K); the segment
[x̃,ỹ] ⊂ K̃ and (3) give mes(A∩[x,y]) ≥ (1−δ)|y − x|. By the endpoint form, x ∈ A_δ. ∎

**Proposition 2.2 [proved].** (a) For every log-concave ν with supporting convex set K̃ and the marginal μ = P_#ν, (LC) for
(ν, Ã) is literally the statement μ(A) ≥ μ(A_δ)^δ, and μ is log-concave (Prékopa; cf. [NSV §1, Remark]).
(b) (1.3) for all convex bodies in R^N, for every N, is equivalent to (K_{1/N}) for every 1/N-concave probability measure on
R^n, for every n ≤ N.

*Proof.* (a) ν(Ã) = μ(A) and ν(Ã_δ) = ν(K̃ ∩ P^{-1}A_δ) = μ(A_δ) by Lemma 2.1 (A_δ is universally measurable [BN p. 57], so the
last identity holds for the completion). (b) ⇐: the normalized volume on a convex body in R^N is 1/N-concave [BN p. 55].
⇒: let μ be 1/N-concave on R^n. If μ is not full-dimensional, replace R^n by its supporting affine subspace L, dim L = n′ ≤ n,
(the definition of A_δ uses only segments, and A_δ for A ⊂ K ⊂ L is the same computed in L); we may assume n′ = n. If n = N,
μ is uniform on a convex body [BN p. 59–60] and (K_{1/N}) is (1.3). If n < N, put m = N − n; by Borell's characterization
[BN Lemma 3.1] μ has a density p > 0 on an open convex K with p^{κ_n} concave, κ_n = (1/N)/(1 − n/N) = 1/m, and K is bounded
and p is bounded (κ > 0 forces compact support [BN p. 60]; a concave function on a bounded convex set is bounded above).
Let K̃ = {(x,y) ∈ K × R^m : |y| < p(x)^{1/m}}; it is convex (p^{1/m} concave), bounded, open, P(K̃) = K for the projection P,
and the fibre over x has volume ω_m p(x). So μ = P_# λ_{K̃} (λ_{K̃} = normalized volume). By Lemma 2.1, (1.3) for (K̃, Ã)
reads μ(A)^{1/N} ≥ δμ(A_δ)^{1/N} + 1 − δ, which is (K_{1/N}). ∎

So cylinder liftings move *each* inequality between dimensions without loss, but they never improve the exponent: (LC) lifted
is (LC). The missing step in the Brunn–Minkowski analogy is the analogue of homogeneity, (1.1) ⇒ (1.3) *in a fixed dimension*;
the affine group acts trivially on the normalized quantities μ(A), μ(A_δ) (affine maps commute with A ↦ A_δ), so there is no
free scaling parameter (this is the obstruction noted in the openness block, made precise).

## 3. The Jensen barrier for linear derivations (A3)

**Proposition 3.1 [proved].** Let μ be a probability measure on K, (Θ, π) a probability space, θ ↦ μ_θ a measurable family of
probability measures on K with μ = ∫ μ_θ π(dθ), and C ⊂ A ⊂ K with C universally measurable. Suppose the only information
used is μ_θ(A) ≥ μ_θ(C)^δ for all θ. Then the best lower bound for μ(A) obtainable by integrating it is
L := ∫ μ_θ(C)^δ π(dθ), and L ≤ μ(C)^δ, with equality iff θ ↦ μ_θ(C) is π-a.e. constant.

*Proof.* Integrate; then Jensen for the concave function u ↦ u^δ on [0,1]: ∫ f^δ dπ ≤ (∫ f dπ)^δ, f(θ) = μ_θ(C). Equality in
Jensen for a strictly concave function iff f is a.e. constant. ∎

**Corollary 3.2 [proved].** Every (Lin) derivation outputs a bound μ(A) ≥ L with L ≤ μ(A_δ)^δ. Consequently, for κ ∈ (0,1]
and every configuration (μ, A, δ) with 0 < μ(A_δ) < 1, the output is strictly smaller than φ_κ(μ(A_δ)). In particular no (Lin)
derivation gives (1.3), and at the extremal configurations of (1.3) (the cone with A = cone minus a slab at the base, [BN §6])
the output is strictly smaller than |A|/|K|.

*Proof.* In a (Lin) derivation, μ_θ := (P_θ)_#ν_θ satisfies μ_θ(A) = ν_θ(K_θ ∩ P_θ^{-1}A) and, by the admitted inclusion,
ν_θ((K_θ∩P_θ^{-1}A)_δ) ≥ ν_θ(K_θ ∩ P_θ^{-1}A_δ) = μ_θ(A_δ); so (LC) for ν_θ gives exactly μ_θ(A) ≥ μ_θ(A_δ)^δ and
μ = ∫ μ_θ π(dθ). Apply Proposition 3.1 with C = A_δ. Finally u^δ = M_0(u,1;δ) < M_κ(u,1;δ) = φ_κ(u) by (2). At the
extremal configuration |A|/|K| = φ_{1/n}(|A_δ|/|K|) [BN (6.1), p. 71] with 0 < |A_δ|/|K| < 1. ∎

*Remarks.* (i) The class (Lin) contains: (LC) for μ itself (if log-concave), for its normalized restrictions to convex
sub-bodies K′ ⊂ K (P_θ = id, K_θ = K′, using (A∩K′)_δ ⊇ A_δ ∩ K′), for all cylinder liftings (§2), for any change of
log-concave measure combined linearly, and arbitrary mixtures. (ii) Corollary 3.2 does not exclude derivations that combine
instances of (LC) nonlinearly (e.g. choose the measure depending on μ(A), μ(A_δ) and then use density bounds), nor applications
of (LC) to sets other than lifts of A (products, extensions K ⊂ K′, intersections); see §7.

## 4. κ < 0: the gamma mixture (A4, A5)

Let n = 1, κ = −1/m (m > 0). By Borell [BN Lemma 3.1], a κ-concave μ with supporting interval K = (α,β) has density
p = V^{−(m+1)}/Z_μ with V > 0 convex on K (κ_1 = κ/(1−κ) = −1/(m+1), p^{κ_1} = V/Z_μ^{κ_1} convex), Z_μ = ∫_K V^{−(m+1)}.
Since ∫_0^∞ s^m e^{−sv} ds = Γ(m+1) v^{−(m+1)} (v > 0), Tonelli gives

  μ = ∫_0^∞ ν_s π(ds),  ν_s(dx) = e^{−sV(x)} dx / Z(s),  Z(s) = ∫_K e^{−sV},  π(ds) = s^m Z(s) ds / (Γ(m+1) Z_μ). (4)

Each ν_s is a log-concave probability with supporting interval K (Z(s) < ∞: at an infinite end of K, integrability of
V^{−(m+1)} forces V unbounded, hence V(x) ≥ a|x| − c with a > 0 there, by convexity). The same holds for the normalized
restriction of μ to a subinterval K′ (replace K by K′ in (4)). Put G(b) = μ((b,β)), G_s(b) = ν_s((b,β)).

**Proposition 4.1 (A4) [proved].** For the model ν_κ (K = (0,∞), V(ξ) = 1 + ξ/m, Z_μ = 1) one has π = Gamma(m,1),
ν_s = Exp(s/m), and for every a > 0, with A = (a,∞) and A_δ = [a/δ,∞):
(i) ν_s(A) = ν_s(A_δ)^δ for every s (each (LC) input is an equality);
(ii) ∫ ν_s(A_δ)^δ π(ds) = φ_κ(ν_κ(A_δ)) = ν_κ(A) (the mixing step is an equality).

*Proof.* Z(s) = e^{−s} m/s, so π(ds) = m s^{m−1}e^{−s} ds/Γ(m+1) = s^{m−1}e^{−s} ds/Γ(m). ν_s ∝ e^{−sξ/m}. (i) e^{−sa/m} =
(e^{−sa/(mδ)})^δ. (ii) ∫ e^{−s a/m} π(ds) = (1 + a/m)^{−m} = ν_κ(A); ν_κ(A_δ) = (1 + a/(mδ))^{−m}, and
φ_κ((1+a/(mδ))^{−m}) = (δ(1 + a/(mδ)) + 1 − δ)^{−m} = (1 + a/m)^{−m}. ∎

So the Jensen barrier (Proposition 3.1) is not an obstruction for κ < 0 at the extremal configurations: θ ↦ μ_θ(A_δ) is not
constant, but now φ_κ(u) < u^δ leaves room, and the model uses exactly all of it.

**Lemma M (naive) is false (A5) [proved].** Let m = 1 (κ = −1), V(x) = 1 + |x| on K = R, δ = ½, b = −2. Then
∫ G_s(b)^δ π(ds) = √2(π+2)/8 ≈ 0.908914 < 10/11 = φ_κ(G(b)) ≈ 0.909091.

*Proof.* Z_μ = 2, G(−2) = (∫_{−2}^0 (1−x)^{−2}dx + ∫_0^∞ (1+x)^{−2}dx)/2 = (2/3 + 1)/2 = 5/6. Z(s) = 2e^{−s}/s, so
π(ds) = e^{−s}ds. ν_s((−2,∞)) = (∫_{−2}^0 e^{−s(1−x)}dx + ∫_0^∞ e^{−s(1+x)}dx)/Z(s) = 1 − e^{−2s}/2. With y = e^{−s},
∫_0^∞ (1 − e^{−2s}/2)^{1/2} e^{−s} ds = ∫_0^1 (1 − y²/2)^{1/2} dy = √2∫_0^{π/4} cos²θ dθ = √2(π/8 + 1/4) (y = √2 sin θ).
φ_{−1,1/2}(5/6) = (½·6/5 + ½)^{−1} = 10/11. Finally √2(π+2) < 1.41422 × 5.14160 < 7.2714 < 80/11 = 7.2727…. ∎

(High-precision check: `code_A/abs_exact.py`; the same failure occurs for all m ≥ 1 tested, for all b with V′(b) < 0 far
enough left, see its output.) Meaning: for the left boundary gap J = (−∞,−2) of a set whose closed core contains [−2,∞), the
mixture of the (LC) bounds ν_s(B′) ≤ 1 − G_s(−2)^δ gives μ(B′) ≤ 0.091086, while the gap bound needed in the reduction of
[BN Lemma 4.2] is μ(B′) ≤ χ_κ(μ(J)) = 1/11 ≈ 0.090909. In this example the density increases on J towards the core point,
and the elementary bound μ(B′) ≤ δμ(J) = 1/12 (BN (4.6)–(4.7)) is better than both. This is the origin of the hypothesis
in Lemma M′.

## 5. κ < 0: a derivation from (LC) modulo one lemma (A6, A7)

**Lemma M′ (missing lemma) [numerical].** Let m > 0, κ = −1/m, V > 0 convex on K = (α,β) with ∫_K V^{−(m+1)} < ∞, and
b ∈ K such that V is nondecreasing on (b,β). With (4),

  ∫_0^∞ G_s(b)^δ π(ds) ≥ φ_κ(G(b)) = (δ G(b)^{−1/m} + 1 − δ)^{−m}  for every δ ∈ (0,1).

Evidence (`code_A/lemmaM2.py`, output `code_A/lemmaM2_out.txt`; tanh/exp quadrature split at b and at kinks, quadrature
error ≤ 1.1e−10 in the normalizations): 15 convex functions V (affine, truncated affine, 1+x², 0.2+x², cosh, symmetric and
asymmetric |x|-type, kinks, constant-then-affine, bounded V-shapes, constant), m ∈ {0.5,1,2,3,10}, δ ∈ {0.1,0.5,0.9}, 2–4
values of b each: 675 cases, no failure; the difference vanishes (to 1e−10) exactly for the model and is positive otherwise.
Random stress test (`code_A/stress_M2.py`, seeds 1 and 2, outputs `stress_out1.txt`, `stress_out2.txt`): continuous convex
piecewise-linear V with 1–5 random pieces on (0,1), (0,∞) or R, min V ∈ (0.02, 2), three random b to the right of argmin V,
m ∈ {0.1, 0.25, 0.5, 1, 2, 5, 20} (bounded K) or {0.5, 1, 2, 5, 20} (unbounded K), δ ∈ {0.01, 0.1, 0.5, 0.9, 0.99};
x-integrals in closed form, s-integral by the trapezoid rule in log s, all in log space (a first run in linear scale produced
39 spurious failures with G < 1e−40, caused by underflow of G_s(b) for large s): 36 255 cases, no failure, normalization
error ≤ 4.1e−13, worst relative margin −3.0e−13, attained at single-piece (model) V.

**Theorem 5.1 (A7) [conditional on Lemma M′].** Let n = 1, κ < 0, μ κ-concave with supporting interval K, A ⊂ K Borel,
μ(A_δ) > 0. Then μ(A) ≥ φ_κ(μ(A_δ)), by an argument in class (1D+) whose only analytic inputs on the gaps are (LC) for the
log-concave measures e^{−sV}dx/Z restricted to subintervals, the gamma mixture (4), and Lemma M′.

*Proof.* Step 0 (elementary reductions, [DT] §3, [BN Lemma 4.2]). Let Ã be the closed core, B = K∖A; μ(A_δ) = μ(Ã),
Ã ≠ ∅, and it suffices to show μ(B∩J) ≤ χ_κ(μ(J)) for each gap J of Ã ([DT] Lemmas 3.1–3.3). Each gap is a left boundary
gap (α,b), a right boundary gap, or an interior gap (a,b), with the one-sided sparsity conditions (P_a), (S_b) of
[DT Lemma 3.2].

Step 1 (one side). Let K′ = (α′,β) ⊂ K be an open interval, μ′ the normalized restriction of μ to K′ (density ∝ V^{−(m+1)} on
K′, κ-concave [DT Lemma 2.4]), b ∈ K′, and B′ ⊂ (α′,b) Borel with |B′∩(y,b)| ≤ δ(b−y) for y ∈ (α′,b). Claim:
μ′(B′) ≤ 1 − φ_κ(μ′((b,β))) = χ_κ(μ′((α′,b))). (5)
Case (a): V′(b−) ≤ 0. By convexity V is nonincreasing on (α′,b), so the density p′ of μ′ is nondecreasing there. Write
p′(x) = p′(α′+) + σ((α′,x)) with σ ≥ 0 the Stieltjes measure of the left-continuous version; Tonelli gives
μ′(B′) = p′(α′+)|B′| + ∫ |B′ ∩ (y,b)| σ(dy) ≤ δ[p′(α′+)(b − α′) + ∫ (b−y) σ(dy)] = δ μ′((α′,b))
(if α′ = −∞ then p′(α′+) = 0 by integrability). By (1), δμ′((α′,b)) ≤ χ_κ(μ′((α′,b))).
Case (b): V′(b−) > 0. Then V′ ≥ V′(b−) > 0 on (b,β), so V is nondecreasing on (b,β). Let A′ = K′∖B′. Its core in K′ contains
[b,β): for x ≥ b, x ∉ B′; for y < x, |B′∩(y,x)| ≤ |B′∩(y,b)| ≤ δ(b−y) ≤ δ(x−y) when y < b (and = 0 when y ≥ b); segments
to the right of x do not meet B′; the endpoint form suffices [BN p. 57]. (LC) for the log-concave probability ν′_s ∝ e^{−sV} on
K′ gives ν′_s(A′) ≥ ν′_s([b,β))^δ, i.e. ν′_s(B′) ≤ 1 − G′_s(b)^δ. Integrating against π′ from (4) for K′ and applying Lemma M′
to V|_{K′}: μ′(B′) ≤ 1 − ∫ G′_s(b)^δ π′(ds) ≤ 1 − φ_κ(μ′((b,β))).
Right-hand versions follow by the reflection x ↦ −x (V(−x) is convex, κ-concavity and (LC) are reflection invariant).

Step 2 (gaps). Left boundary gap J = (α,b): (5) with K′ = K, B′ = B∩J (condition (S_b)) gives μ(B∩J) ≤ χ_κ(μ(J)).
Right boundary gaps: reflection. Interior gap J = (a,b): split at the transport centre z ([DT] Prop. 5.1: F(z) = u/s with
u = μ((α,a)), v = μ((b,β)), s = u+v); apply (5) to μ_R (K′ = (z,β), B′ = B∩(z,b)) and the reflected (5) to μ_L; then
μ(B∩J) ≤ (u/s + v/s)(1 − φ_κ(s)) = χ_κ(μ(J)) exactly as in [DT] Prop. 5.1. [DT] Lemma 3.3 concludes. ∎

*What is used where.* κ-concavity: only through the representation (4) (convexity of V) in Step 1(b) and in Lemma M′, and the
convexity of V in the case split. The dilation structure: only through (LC) for the measures ν′_s and the elementary
one-sided conditions. Not used: the transfer lemma and the bathtub comparison with ν_κ of [DT], localization, rearrangement.

*n ≥ 2 [conditional on Lemma M′].* [BN Lemma 3.3] (localization) reduces (K_κ) in R^n to n = 1 for κ-concave needles; with
Theorem 5.1 this gives (K_κ), κ < 0, in all dimensions. Localization is not a lifting; this is not a derivation in (Lin).

## 6. Why κ > 0 is different (mechanism)

(i) Equality in (LC) requires exponential-type configurations (in dimension one, the boundary-gap step is tight only for the
exponential model [DT, Prop. 4.3 and Lemma 2.2(d)]); for κ > 0 the κ-model is not exponential, and (LC) applied to it, or to
any lifting with the same marginal, loses (Corollary 3.2).
(ii) Mixture directions. For κ = −1/m the κ-model is a gamma mixture of exponential models (Proposition 4.1). For κ = 1/N the
exponential tail is a mixture of κ-model tails: if T ~ Gamma(N+1,1), then E[(1 − x/T)_+^N] = ∫_x^∞ (t−x)^N e^{−t} dt/N! = e^{−x}
[proved, one line]; that is, ν_0 is a mixture of the rescaled models ν_{1/N}(N·/T). So mixtures transport (K_{1/N}) towards
(LC) (the direction (1.3) ⇒ (1.1)), and by Proposition 3.1 never the other way.
(iii) The small-core jump. For κ > 0, (K_κ) gives μ(A) ≥ (1−δ)^{1/κ} as soon as μ(A_δ) > 0 (φ_κ(0+) = (1−δ)^{1/κ}). For
log-concave measures no such bound exists (exponential model, a → ∞). Any bound obtained by composing (LC)-type estimates that
are continuous at μ(A_δ) = 0 with value 0 cannot produce it. For the uniform measure on K ⊂ R^n the jump has the one-line
radial proof |A| ≥ (1−δ)^n|K| (polar coordinates around a point of A_δ, prefix condition on each ray, weight r^{n−1}
increasing) — a bathtub against the κ-model, i.e. a circular step in the sense of NOTE §5.

## 7. What remains open (smallest missing pieces)

1. **Lemma M′** (§5). A proof would make Theorem 5.1 a derivation of (K_κ), κ < 0, n = 1, from (LC). Structure available:
   with v = V(x), Z(s) = ∫ e^{−sv} dΛ(v), T(s) = ∫_b e^{−sV} = ∫ e^{−sv} dλ(v), where Λ(v) = |{V ≤ v}| and
   λ(v) = |{x > b : V(x) ≤ v}| are concave in v (sublevel sets of a convex function), λ vanishing below V(b); the model is
   Λ, λ affine. Lemma M′ says that, for fixed G(b), the model minimizes E_π[G_S(b)^δ]; a sufficient condition is the convex
   order G_S(b) ≤_cx G^{model}_S(b) (S ~ π, resp. Gamma(m,1)). Not yet tested.
   *Symmetric form [proved, algebra].* Since E_π[G_S(b)^δ] = ∫ s^m T^δ Z^{1−δ} ds / (Γ(m+1)Z_μ), Lemma M′ is the reverse
   Hölder inequality ∫_0^∞ (s^mT)^δ (s^mZ)^{1−δ} ds ≥ M_{−1/m}(∫ s^mT, ∫ s^mZ; δ), with equality for the model.
   *The Hölder route is insufficient [proved reduction + numerical].* For bounded K, Hölder's inequality in v for each s gives
   T(s)^δ Z(s)^{1−δ} ≥ R^δ|K|^{1−δ} E_γ[e^{−s(δV_1+(1−δ)V_0)}] for every coupling γ of the normalized laws of V on (b,β) and
   on K (R = β − b); integrating in s, Lemma M′ follows from
   (Q) R^δ|K|^{1−δ} ∫_0^1 (δ a(u) + (1−δ) c(u))^{−(m+1)} du ≥ M_{−1/m}(∫_b^β V^{−(m+1)}, ∫_K V^{−(m+1)}; δ),
   a(u) = V(b+uR), c = increasing rearrangement of V on K (rescaled to (0,1)); the comonotone coupling is the best one
   because (v_1,v_0) ↦ (δv_1+(1−δ)v_0)^{−(m+1)} is supermodular. (Q) is asymptotically an equality for truncated models, but
   it fails in 3 872 of 36 000 random piecewise-linear cases on (0,1) (`code_A/lemmaQ.py`, worst relative defect −0.83). So
   Lemma M′ is not a consequence of Hölder in s plus a one-dimensional inequality for quantile functions; a proof must keep
   the joint structure of T and Z.
2. For κ > 0 (the question as asked): derivations outside (Lin) — nonlinear use of (LC) (measure chosen depending on A),
   applications to products, extensions K ⊂ K′, or other sets built from A. No construction known; the natural candidates
   (tensor powers, extensions) lose in δ or create spill-over of B^δ outside K (NOTE §5).
