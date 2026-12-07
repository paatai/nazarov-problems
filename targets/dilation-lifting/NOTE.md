# N104 / P051-Q1 — Deriving the sharp dimensional dilation inequality from the dimension-free one

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue:
`problems/N104-deriving-the-sharp-dimensional-dilation-inequali/problem.tex`, `catalog/papers/P051.md` (item P051-Q1),
`catalog/openness/D_convex.md` (block "P051-Q1", status UNCLEAR as of 2026-12-06). Texts used (git-ignored `data/pdf/`):
Bobkov–Nazarov, Zapiski version (`data/pdf/P051_bobkov.txt`, page numbers = Zapiski pages); Nazarov–Sodin–Volberg,
arXiv:math/0108212 (`data/pdf/P020_arxiv.txt`). Background in this repository (not re-derived): `targets/dilation-transport/`,
`paper/dilation-transport/main.tex` (cited below as [DT]).

## 1. Source

[BN] S. G. Bobkov, F. L. Nazarov, *Sharp dilation-type inequalities with fixed parameter of convexity*, Zap. Nauchn. Sem. POMI
351 (2007), 54–78; J. Math. Sci. (N.Y.) 152 (2008), no. 6, 826–839, DOI 10.1007/s10958-008-9100-9. §1, pp. 54–55 (checked
against `data/pdf/P051_bobkov.txt`, lines 24–40):

> As a basic example, let us recall the following theorem, recently established in [15]: If K is a convex body, then
> |A| ≥ |A_δ|^δ |K|^{1−δ}, (1.1) where |·| denotes the n-dimensional volume. More generally, for any log-concave probability
> measure μ, supported on K, it was shown that μ(A) ≥ μ(A_δ)^δ. (1.2)
> While (1.1) is sharp to serve all dimensions n, it may still be sharpened for any fixed dimension. Namely, as we will see, the
> actual sharp relation is |A|^{1/n} ≥ δ|A_δ|^{1/n} + (1 − δ)|K|^{1/n} (1.3) which becomes (1.1) in the limit as n → ∞.
> Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very
> similar to that between the Brunn–Minkowski inequality and its log-concave variant.

([15] = NSV. "opposit" is the original spelling.) Nobody has restated the question (openness block).

## 2. Precise statements

**Notation.** K ⊂ R^n convex, A ⊂ K Borel, δ ∈ (0,1) (δ ∈ {0,1} are trivial, [BN pp. 57–58]).
A_δ = {x ∈ A : mes(A∩Δ) ≥ (1−δ) mes(Δ) for every interval Δ ⊂ K with x ∈ Δ} [BN p. 54]; intervals are closed segments [a,b],
a,b ∈ K; it suffices to take x as an endpoint [BN p. 57; NSV §1, Remark after the Proposition]. A_δ is universally measurable
[BN p. 57]. Dual form: B = K∖A, B^δ = ∪{Δ ⊂ K : mes(B∩Δ) > δ mes Δ}, K∖A_δ = B^δ [BN (2.1), p. 58].
A probability μ is κ-concave (−∞ ≤ κ ≤ 1) if μ_*(tX+(1−t)Y) ≥ M_κ(μ(X),μ(Y);t) := (tμ(X)^κ+(1−t)μ(Y)^κ)^{1/κ} [BN (1.4), p. 55].
Borell [BN Lemma 3.1, p. 59]: a full-dimensional μ on R^n is κ-concave (κ ≤ 1/n) iff it has a density p > 0 on an open convex K
with p(tx+(1−t)y) ≥ M_{κ_n}(p(x),p(y);t), κ_n = κ/(1−nκ). Put φ_κ(u) = φ_{κ,δ}(u) = M_κ(u,1;δ) = (δu^κ+1−δ)^{1/κ}, φ_0(u) = u^δ.

**The two theorems.**
- (LC) [NSV §1, Proposition and the Remark after its proof; BN (1.1)–(1.2)]: μ(A) ≥ μ(A_δ)^δ for every log-concave probability μ
  with supporting convex set K, in every dimension. (NSV state it for compact convex F, closed E, as μ(E_{λ,F})/μ(F) ≤
  (μ(E)/μ(F))^λ, λ = 1/δ.)
- (K_κ) [BN Thm 1.1, p. 55]: for κ-concave μ with supporting convex set K, −∞ < κ ≤ 1, μ(A_δ) > 0: μ(A) ≥ φ_κ(μ(A_δ)).
  κ = 1/n, μ = normalized volume on a convex body: (1.3). Also [Fr] M. Fradelizi, EJP 14 (2009) no. 71, 2068–2090.
- Order: M_κ is increasing in κ, so for κ > 0, φ_κ(u) > u^δ (0<u<1): (K_κ) is stronger than (LC); for κ < 0, φ_κ(u) < u^δ and
  (K_κ) is weaker than (LC) for log-concave μ, but applies to the larger class of κ-concave μ.

**Model (sharpness) [BN §6, pp. 71–72].** ν_κ on (0,c_κ) (c_κ = 1/κ for κ>0, ∞ for κ ≤ 0), tail S_κ(ξ) = (1−κξ)^{1/κ}
(e^{−ξ} for κ=0). A = (a,c_κ) ⇒ A_δ = [a/δ,c_κ) and ν_κ(A) = φ_κ(ν_κ(A_δ)). For κ = 1/n this is the x-marginal of the uniform
measure on a cone in R^n with A = cone minus a slab at the base.

**Formalization of "deduce" (fixed for this target).** Since (K_κ) is a theorem, "deduce" must refer to a restricted class of
arguments. We fix the following classes; claims must say which.
- (Cyl) *cylinder (Borell) liftings*: μ = P_#ν for a log-concave (or κ'-concave) ν on a convex K̃ ⊂ R^{n+m}, P linear with
  P(K̃) = K, and (LC) is applied to à = K̃ ∩ P^{-1}(A).
- (Lin) *linear (mixture) derivations*: μ = ∫ (P_θ)_#ν_θ π(dθ) with log-concave ν_θ on convex K_θ ⊂ R^{N_θ}, affine P_θ with
  P_θ(K_θ) ⊂ K; the only inputs are (LC) for (ν_θ, K_θ ∩ P_θ^{-1}A) and the inclusions (K_θ ∩ P_θ^{-1}A)_δ ⊇ K_θ ∩ P_θ^{-1}(A_δ);
  output: μ(A) ≥ ∫ ((P_θ)_#ν_θ)(A_δ)^δ π(dθ). (Contains Cyl, restriction to convex sub-bodies K′ ⊂ K, changes of log-concave
  measure, and mixtures; e.g. for κ < 0 the Laplace/gamma mixture V^{−β} = Γ(β)^{−1}∫ s^{β−1}e^{−sV} ds.)
- (Push) *pushforward liftings*: T: U → K, U ⊂ R^N convex, T_#ν = μ with ν log-concave, and the core transfer
  T^{-1}(A_δ) ⊂ (T^{-1}A)_δ assumed for all Borel A.
- (1D+) for n = 1: the elementary steps of [DT] (closed core, gaps, the convexity of χ_κ(u) = 1−φ_κ(1−u) [BN Lemma 4.2],
  splitting an interior gap at its transport centre) are allowed; the analytic input on each gap must be (LC) for log-concave
  measures (no transfer lemma, no bathtub against ν_κ, no rearrangement). Amended after constructor_A §4: also allowed is the
  elementary bound μ(B′) ≤ δμ(J) for a one-sided sparse B′ ⊂ J when the density is nondecreasing towards the core point
  ([BN (4.6)–(4.7)]; it uses monotonicity only, no concavity and no comparison with ν_κ).

**What we attack.**
- (Q1) For (1.3) (κ = 1/n) and every κ > 0: is a derivation in (Cyl), (Lin), (Push) possible? Expected: no (prove).
- (Q2) For κ < 0: is (K_κ) derivable from (LC) by the gamma mixture? In n = 1 within (1D+), this reduces to a lemma about one
  convex function V (no sets):
  **Lemma M.** m > 0, κ = −1/m, V > 0 convex on an open interval K = (α,β) with ∫_K V^{−(m+1)} < ∞; ν_s ∝ e^{−sV} on K,
  G_s(b) = ν_s((b,β)), π(ds) ∝ s^m Z(s) ds with Z(s) = ∫_K e^{−sV}, G(b) = ∫ G_s(b) π(ds) = μ((b,β)) for μ ∝ V^{−(m+1)}.
  Then ∫ G_s(b)^δ π(ds) ≥ φ_κ(G(b)) for all b ∈ K, δ ∈ (0,1).
  Status: Lemma M is **false** in this generality (constructor_A §4, A5: V = 1+|x|, m = 1, δ = ½, b = −2). The working
  replacement is **Lemma M′** = Lemma M under the extra hypothesis "V nondecreasing on (b,β)" (constructor_A §5); the other
  case is covered by the amended elementary step of (1D+).
- (Q3) Precise negative statements for (1.3): which class, and the mechanism (Jensen; exponential equality cases; the jump
  φ_κ(0+) = (1−δ)^{1/κ} > 0 for κ > 0).

## 3. Known results (verified in the sources unless stated)
- (LC): NSV §1 (uniform measure, compact convex F, closed E) and the Remark after the proof (log-concave measures); BN (1.1)–(1.2).
- (K_κ): BN Thm 1.1 (p. 55), proof by LS localization (Lemma 3.3, p. 61), NSV interval argument (Prop. 4.1, Lemma 4.2,
  pp. 63–64), rearrangement (§5), Lemma 6.1 (p. 72). Fradelizi 2009 (not re-checked here; see the openness block).
- (K_κ) ⇒ (LC): κ → 0 (and (1.3) ⇒ (1.1) as n → ∞) [BN p. 55]; (1.3) ⇒ (1.1) in each dimension by AM–GM.
- Cylinder identity: NSV §1 "Claim": for E = F ∩ P^{-1}(E′), P the projection to a line, E_{λ,F} = F ∩ P^{-1}(E′_{λ,I}).
  General linear P: [DT, Prop. 8.1, Step 1] (inclusion ⊂).
- One-dimensional transport proof of (K_κ) [DT, Thm 1.2] (no localization, no rearrangement); naive transfer
  T^{-1}(A_δ) ⊂ (T^{-1}A)_δ fails for every non-affine C² increasing T [DT, Prop. 8.3].
- Bobkov 2007 p. 1080 (via [DT] §1.3): tensorization recovers the sharp κ = 0 bound only for convex F.

## 4. Case split
- (S1) κ > 0, in particular κ = 1/n ((1.3)): negative results expected (Jensen barrier for Lin; neutrality of Cyl; Push forces
  affine T). Mechanism to isolate: equality in (LC) needs exponential-type configurations, the κ-model is a *mixture of*
  exponential models only for κ < 0 (Laplace), while for κ > 0 the exponential model is a mixture of κ-models (Williamson).
- (S2) κ < 0: positive route via Lemma M (n = 1, class 1D+), then n ≥ 2 by BN Lemma 3.3 (localization, not a lifting).
- (S3) n = 1 first; n ≥ 2 via localization only.

## 5. Forbidden / false routes
- Minkowski inclusion A ⊇ δA_δ + (1−δ)K is false (A = K minus a small ball) [DT NOTE §5]; BM cannot be applied to (A_δ, K).
- Naive set transfer by non-affine maps [DT Prop. 8.3]; projective (cone) liftings distort segment parametrizations by Möbius
  weights, so cores do not transfer.
- Products/tensor powers: (A×A′)_{δ+δ′} ⊇ A_δ × A′_{δ′} only; this loses in δ.
- Circularity: any step that uses (K_κ) itself (including the small-core bound μ(A) ≥ (1−δ)^{1/κ}, κ > 0, or the bathtub against
  ν_κ) is not a derivation from (LC).

## 6. Claims ledger
| # | Claim | Status |
|---|-------|--------|
| C1 | Cyl is exact and neutral: (K̃∩P^{-1}A)_δ = K̃∩P^{-1}(A_δ); (LC) on cylinders = (LC) for the marginal | [proved] (constructor_A Lemma 2.1, Prop. 2.2(a)) |
| C2 | (1.3) in all dimensions N ⟺ (K_{1/N}) for all 1/N-concave μ on R^n, n ≤ N; so the missing step is (1.1) ⇒ (1.3) in a fixed dimension | [proved] (constructor_A Prop. 2.2(b)) |
| C3 | Jensen barrier: every Lin derivation outputs at most μ(A_δ)^δ; hence no Lin derivation of (K_κ), κ ∈ (0,1] (in particular of (1.3)); strict loss whenever 0 < μ(A_δ) < 1 | [proved] (constructor_A Prop. 3.1, Cor. 3.2) |
| C4 | Push, n = N = 1, C² increasing diffeomorphisms: core transfer for all A forces T affine (hence Push ⊂ Cyl, neutral) | [proved] by citation of [DT Prop. 8.3]; n ≥ 2 not claimed |
| C5 | Lemma M as stated in §2 | [failed] (exact counterexample, constructor_A §4) |
| C5′ | Lemma M′ (V nondecreasing on (b,β)) | [numerical] (675 structured + 36 255 random cases, constructor_A §5) |
| C5″ | (K_κ), κ < 0, n = 1, derived in class (1D+) from (LC) via the gamma mixture | [conditional on Lemma M′] (constructor_A Thm 5.1) |
| C6 | Gamma mixture is lossless at the model ν_κ, κ < 0 | [proved] (constructor_A Prop. 4.1) |
| C7 | Hölder in s + comonotone coupling (condition (Q)) does not prove Lemma M′ | [numerical] (constructor_A §7) |

## Second pass: verified results and fixes (2026-12-07 10:51 PT)
- VERIFIED (hostile B + blind B): constructor B Theorem 3.3, Props 3.1, 3.2, Lemma 4.1, Lemma 5.1, Props 5.3, 5.5, Lemma 5.6, Cor. 5.7.
- WITHDRAWN: Remark 3.4(e) (nonlinear combination of the premises) — false as stated (hostile B, F1).
- Fixes: Prop. 5.5's title should read "(BG_κ) for two-piece V on the line" (the gamma mixture alone fails for b < 0); Remark 3.4(b): attainment
  not extended to per-piece δ′; Remark 5.8 needs a Fatou argument; cite Borell 1974 Thm 2.2 for the compactness in Theorem 3.3; §6 "certified"
  → numerical.
- Open: Conjecture H (some level c ∈ [0, p(b)] reaches φ_κ(G(b)) for κ-concave μ on half-lines) ⇒ (K_κ), n = 1, κ < 0, from (LC) within (1D+).

