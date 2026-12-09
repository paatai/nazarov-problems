STATUS (2026-12-09 06:09 PT): second pass VERIFIED (hostile B + blind B): Theorem R / Corollary R′ (sharp inequality in n = 1 from one global transference plan; answers the source's 'even in dimension one'), K2 (planar Knothe class), V (interval-certified); K′ valid but known route (Klartag; Tsuji 2021) and localization. N105 PARTIAL (stronger); n ≥ 2 by plans open.
# N105 / P051-Q2 — A transport proof of the sharp dilation inequalities

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-07). Catalogue: `problems/N105-*/problem.tex`,
`problems/N104-*/problem.tex` (definitions), `catalog/papers/P051.md` (P051-Q2), `catalog/openness/D_convex.md` (block "P051-Q2",
STILL OPEN as of 2026-12-06). Texts used (kept outside the repository or in git-ignored `data/`): Bobkov–Nazarov, Zapiski PDF
(`data/pdf/P051_bobkov.pdf`, pages = Zapiski pages); Nazarov–Sodin–Volberg arXiv:math/0108212v2 TeX (`data/src/P020/main.tex`);
Bobkov 2003 and Bobkov 2007 PDFs from the author's homepage, Fradelizi arXiv:0807.0080v1 (all in /tmp).

## 1. Source

[BN] S. G. Bobkov, F. L. Nazarov, *Sharp dilation-type inequalities with fixed parameter of convexity*, Zap. Nauchn. Sem. POMI 351
(2007), 54–78; J. Math. Sci. (N.Y.) 152 (2008), no. 6, 826–839. No arXiv version. §1 (Introduction), p. 56:

> Using a transportation argument, somewhat weaker forms of (1.2)–(1.3) and (1.5), including suitable functional formulations,
> similar to (1.6), were derived in [1–2]. [...] It is, however, not known whether one may reach sharp dilation-type inequalities
> by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma
> and with some modifications involve the arguments, proposed in [15] for the log-concave case in dimension one.

([1] = Bobkov 2003, [2] = Bobkov 2007, [15] = NSV, see §3.) Earlier forms of the same question, by the author of the transport method:
- Bobkov 2003, Remark 2.3, p. 156 (after quoting the sharp NSV inequality (2.9) and Guédon's (2.10)): "We do not know whether the
  argument based on the transference plans can appropriately be modified to reach the sharp forms (2.9)-(2.10)."
- Bobkov 2007, §4, p. 1080, after Theorem 4.1: "we do not know whether the more general inequality (4.1) can be sharpened in a
  similar manner as μ(F) ≥ (δμ(F_δ)^κ + (1−δ))^{1/κ}." (The inequality itself was then proved in [BN] and [Fr] by localization.)

## 2. Precise statement

**Notation.** K ⊂ R^n open convex, A ⊂ K Borel, δ ∈ (0,1) (δ ∈ {0,1} are trivial, [BN §2, pp. 57–58]),
A_δ = {x ∈ A : mes(A∩Δ) ≥ (1−δ) mes(Δ) for every interval Δ ⊂ K with x ∈ Δ} ([BN p. 54]; mes = length on the segment Δ; Δ may be
taken with x as an endpoint [NSV, Remark after the Proposition in §1]). A probability μ is κ-concave (−∞ ≤ κ ≤ 1) if
μ(tA+(1−t)B) ≥ M_κ(μ(A),μ(B);t) := (tμ(A)^κ+(1−t)μ(B)^κ)^{1/κ} ([BN (1.4)], κ = 0: geometric mean). On an interval, μ is κ-concave
iff it has a density p > 0 on an open interval K with p^{κ/(1−κ)} concave (0<κ<1), log p concave (κ=0), p^{κ/(1−κ)} convex (κ<0),
p constant (κ=1) [BN Lemma 3.1, p. 59; Borell]. Put φ(u) = φ_{κ,δ}(u) = (δu^κ+1−δ)^{1/κ} (φ(u) = u^δ for κ = 0).

**Theorem ([BN, Thm 1.1, p. 55]).** μ κ-concave with supporting convex set K, −∞ < κ ≤ 1, A ⊂ K Borel, δ ∈ [0,1], μ(A_δ) > 0 ⟹
μ(A) ≥ φ(μ(A_δ)).  (1.5)

**Sharpness ([BN §6, pp. 71–72]).** Model measure ν_κ on (0,c_κ) (c_κ = 1/κ if κ>0, +∞ if κ ≤ 0): ν_κ((x,c_κ)) = (1−κx)^{1/κ}
(κ = 0: e^{−x}), density p_κ(x) = (1−κx)^{1/κ−1}, decreasing. For A = (a,c_κ) one has A_δ = [a/δ,c_κ) and equality in (1.5); so
for every κ, δ and every value of μ(A_δ) ∈ (0,1) the function φ_{κ,δ} cannot be improved. "Sharp form" = (1.5) with exactly φ_{κ,δ}.

**What we attack.**
- **(Q1, main, n = 1).** Prove (1.5) for every κ-concave probability μ on an open interval K ⊂ R, every Borel A ⊂ K, every
  δ ∈ (0,1) with μ(A_δ) > 0, by a transport argument.
- **(Q2, n ≥ 2).** Extend as far as possible (Knothe maps; or localization/needles + the 1D transport argument), saying exactly
  which steps are transport steps.
- **(Q3, obstruction).** For natural classes of transport arguments, decide whether the sharp form is reachable; give concrete
  counterexamples where not.

**Interpretation fixed ("what counts as a transport proof").** The question is methodological. We distinguish:
- **(BB) Bourgain–Bobkov scheme** [Bob03 Thm 2.1; Bob07 Thm 4.1]: a single plan T pushing μ_C := μ(·∩C)/μ(C) (C = A_δ, or a regular
  subset) to μ (Knothe map; in 1D the monotone map), interpolations T_t = t·id + (1−t)T, κ-concavity through the Jacobian of T_t,
  and the only information on A used is the δ-property **along the transport segments**:
  (H_T) |A∩[x,T(x)]| ≥ (1−δ)|x−T(x)| for x ∈ C.
- **(MT) Model transport**: (1.5) for μ is deduced from the equality case for the model ν_κ through monotone maps between ν_κ and μ
  (or normalized restrictions of μ to subintervals), κ-concavity entering only through the concavity of these maps; elementary
  interval combinatorics (decomposing K∖A_δ into intervals, convexity of explicit functions) is allowed; localization and
  rearrangements are not.
- A proof of type (MT) answers Q1 "by means of transport maps pushing μ to a model measure" (the wording of the problem sheet);
  it is not a single global plan as in (BB). Any claim must say which.

## 3. Known results (verified in the sources)

- [NSV] F. Nazarov, M. Sodin, A. Volberg, Algebra i Analiz 14:2 (2002) 214–234 (St. Petersburg Math. J. 14 (2003) 351–366),
  arXiv:math/0108212: κ = 0 (uniform measure on a convex body and log-concave μ), (1.1)–(1.2): μ(A) ≥ μ(A_δ)^δ. Proof: localization
  (bisection) + a 1D lemma proved in the Appendix by: decomposition of (0,1)∖E_{λ,I} into intervals I_j, "regular" intervals
  (monotone density, one-sided constraint) by integration by parts, one "exceptional" interval (contains the mode) by a surgery of
  the set and the **decreasing rearrangement** f*, then comparison with a decreasing exponential (identity). NSV call their proof
  "completely natural" but lacking "in elegance" and invite a nicer one (§1, p. 4 of the arXiv PDF).
- [BN] all −∞ < κ ≤ 1: Lemma 3.3 (pp. 61–62, reduction of nD to 1D via the LS localization lemma, Lemma 3.2), Prop. 4.1 + Lemma 4.2
  (pp. 63–66, NSV interval argument; Lemma 4.2 = reduction to single intervals I_j via subadditivity of the concave
  ψ(u) = φ(1−u)−(1−u)), §5 (decreasing rearrangement preserves κ-concavity, Lemma 5.3, p. 69), §6 Lemma 6.1 (p. 72):
  μ(δa,c) ≥ φ(μ(a,c)) for κ-concave μ on (0,c), proved by a **transport step**: the increasing map T with T_#ν_κ = μ is concave
  (from (1.4) applied to half-lines), T(0+) = 0, hence T(δξ) ≥ δT(ξ). So the BN 1D proof is NSV surgery + rearrangement + one transport
  step for half-lines.
- [Fr] M. Fradelizi, EJP 14 (2009) no. 71, 2068–2090, arXiv:0807.0080: same theorem (in dilation form) for s-concave μ, s ≤ 1;
  localization by extreme points [Fradelizi–Guédon] reduces to s-affine needles (monotone density) for s ≤ 1/2; 1D step for monotone
  densities by 1D Brunn–Minkowski and integration by parts; for s > 1/2 refers to NSV's proof. Not a direct 1D proof for arbitrary
  densities.
- [Bob03] S. G. Bobkov, *Large deviations via transference plans*, Adv. Math. Res. 2 (2003) 151–175, Thm 2.1 (κ = 0):
  P{|f|>λε} ≥ γP{|f|>λ}^{δ/(1−γ)}, γ ∈ (0,1−δ]. [Bob07] EJP 12 (2007) 1072–1100, Thm 4.1 (all κ): μ(F) ≥ c·M_κ(μ(F_δ),1;t),
  t = δ/(1−c), 0 ≤ c ≤ 1−δ. Both: Knothe map T: μ_A → μ, T_t, average over t of μ_A(T_t ∈ G) ≥ 1−δ, then pigeonhole in t (the loss).
  Bobkov 2007 p. 1080: tensorization recovers the sharp κ = 0 bound only for convex F.
- Needles: Klartag, Mem. AMS 249 (2017) no. 1180 (arXiv:1408.6322), localization by L¹ optimal transport; Tsuji, AGMS 9 (2021)
  (arXiv:2104.04705), Remark 4.2: Klartag's needles + the NSV/BN decreasing rearrangement recover the theorem. Tsuji, EJP 29 (2024)
  (arXiv:2305.07268): no transport proof. Openness check (D_convex.md): no 2022–2026 transport proof found.

## 4. Case split (n = 1)

Reduce to the closed "core" Ã ⊃ A_δ (|Ã∖A| = 0) and the gaps J_k (components of K∖Ã); by [BN Lemma 4.2] it suffices to show for each
gap J and B = K∖A: μ(B∩J) ≤ χ(μ(J)), χ(u) := 1−φ(1−u) (convex, χ(0)=0).
- (S1) boundary gap J = (inf K, x0), constraint |B∩(y,x0)| ≤ δ(x0−y) (and its mirror image). Density may be non-monotone on J
  (this is where NSV/BN need surgery + rearrangement).
- (S2) interior gap J = (a,b), constraints from both ends.
- (S3) n ≥ 2: cylindrical sets (Knothe first coordinate, NSV "Claim"); general sets via localization.
- (S4) obstruction for (BB): does (H_T) + κ-concavity imply (1.5)?

## 5. Forbidden / false routes

- Set transfer under a monotone map: T^{-1}(A_δ) ⊂ (T^{-1}A)_δ for all A fails unless T is affine (two-sided δ-condition is not
  preserved by non-affine maps). Only one-sided constraints can survive (and only for the right sign of T'').
- Minkowski inclusion A ⊃ δA_δ+(1−δ)K is false (A = K minus a small ball); BBL/Brunn–Minkowski cannot be applied to (A_δ,K) directly.
- BB with one fixed time t: the image T_δ(C) of the core leaves a hole H = δJ+(1−δ)z* at the transport center z* of a gap J; if
  B∩J ⊄ H, the step fails; Bobkov's pigeonhole over t provably loses (only ∫_0^1 μ_C(T_t ∈ A)dt ≥ 1−δ is used).
- Tensorization (product measures) works only for convex sets [Bob07 p. 1080].

## 6. Claims ledger

| # | Claim | Status (planned → constructor A, pending audit) |
|---|-------|--------|
| C1 | Transfer lemma: one-sided (suffix) δ-sparsity is preserved by the inverse of a concave increasing map | [to prove] → [proved] (constructor A, L2, §3) |
| C2 | (S1) boundary gaps: μ(B∩J) ≤ 1−φ(μ(K∖J)) via the monotone map ν_κ → μ | [to prove] → [proved] (P3, §4) |
| C3 | (S2) interior gaps: split J at the transport center z* and apply C2 on both sides | [to prove] → [proved] (P4, §5) |
| C4 | Theorem (1.5) for n = 1, all κ ∈ (−∞,1], all Borel A, by (MT) (no localization, no rearrangement) | [to prove] → [proved] (T1, §6) |
| C5 | n ≥ 2: (1.5) from C4 + localization ([BN Lemma 3.3]); cylindrical sets by Knothe's first coordinate alone | [to prove] → [proved] by citation of [BN Lemma 3.3] (localization, not transport); cylindrical sets [proved] (P6); variant with Klartag needles [conditional on the hypotheses of Klartag's theorem] (R5') (§8) |
| C6 | Obstruction: (H_T) for the BB plan + κ-concavity does not imply (1.5) | [to test] → [proved] for κ = 0, every δ, also for Knothe/Brenier plans of product measures in R^n (P7, §9); [numerical] for cones, κ = 1/2, 1/3, 1/4 (N7) |
| C7 | Naive set transfer (§5, first item) forces T affine | [to prove] → [proved] for C² increasing T (P8, §10); non-smooth T not treated |
| C8 | One global transference plan (1D, or Knothe/Brenier in R^n) giving the sharp form | [open] (constructor A §12) |

(Statuses after "→" are constructor A's claims in `constructor_A.md`; they become final only after audit.)

## Verification outcome (2026-12-07 02:33 PT)
T1 and P7 verified (hostile VALID + blind VALID, level 1); P6 (fixes applied), P8, the product extension of P7: hostile only;
C5 by citation; R5′ conditional. N105 recorded as partially answered. Post-audit fixes in `constructor_A.md`.

