# Hostile audit B (with literature check) — dilation-lifting (N104 / P051-Q1): constructor_B, second pass

Author: Curated by Paata Ivanisvili. Role: hostile auditor + literature check (`targets/ROLES.md`).
Audited: `constructor_B.md` (marked COMPLETE 2026-12-07 18:05 UTC) and `code_B/` (as of 18:01 UTC).
Own code: `code_auditB/` (single-threaded Python; exact rationals, mpmath, numpy/scipy). Raw outputs: `/tmp/auditB_*`.

STATUS: COMPLETE (2026-12-07 18:52 UTC; started 18:03). Verdict: no fatal error in any [proved] theorem,
proposition, lemma or corollary. Theorem 3.3, the main negative result, is VALID; it needs only a citation for the
compactness step.
- **Remark 3.4(e) is INVALID as stated** (§2.3). With B′ a set, its "premises" are equivalent to B′ ∈ 𝓑_b and give the
  exact value without (LC); (Mix⁺) is dual only to the *signed* relaxation. §0 and §7.1 cite (e) as an extension of
  Theorem 3.3, so it must be withdrawn.
- The title of Prop. 5.5 and its §0 bullet overclaim ("for every b"): the gamma mixture fails for b < 0.

Everything else needs only citation or wording fixes. Every number I spot-checked was reproduced independently: the
Cor. 5.4 margin exactly; the Conjecture H scan counts and margins; the κ-model gap bounds to the third digit.

## 1. Verdict table

| # | Claim (constructor_B) | Verdict | Fix (details in §6) |
|---|---|---|---|
| 1 | Fact 1.1 ((LC) for pieces, relative cores) | VALID | — |
| 2 | Fact 1.2 (monotone step) | VALID | — |
| 3 | §1 reduction (K_κ) ⇐ (BG_κ); half-lines suffice for κ < 0 | VALID | — |
| 4 | Def. 2.1 / (2.1), Remarks (a)–(c) after it | VALID | F7 (uniformity remark) |
| 5 | Prop. 2.2 (weak duality) | VALID | — |
| 6 | Cor. 2.3 (set certificates cannot detect failure) | VALID | name the topology of the closed hull |
| 7 | Prop. 2.4 (reduction of (D1) via FG Thm 2) | VALID | F5 (lsc version of cellwise f; "verifiable" overstated) |
| 8 | Prop. 3.1 (gamma mixture optimal at κ < 0 model; uniqueness of dual) | VALID | — |
| 9 | Prop. 3.2 (Jensen barrier) and both bullets (0.6036) | VALID | — |
| 10 | Theorem 3.3 (no (Mix⁺) certificate at the κ-model, 0 < κ < 1; attainment) | VALID | F4 (cite Borell 1974 Thm 2.2) |
| 11 | Remark 3.4(a) | VALID | — |
| 12 | Remark 3.4(b) (per-piece δ′) | VALID (no-certificate part) | F3 (attainment not extended) |
| 13 | Remark 3.4(c) (n-dimensional pieces, cylinder sets) | VALID | — |
| 14 | Remark 3.4(d) (coverings degenerate) | VALID at the model | "always reached" needs LP value = set value |
| 15 | Remark 3.4(e) (nonlinear combination of the premises) | **INVALID** | F1 (withdraw; correct statement given in §2.3) |
| 16 | Lemma 4.1 (Combination Lemma), incl. κ ≤ 0 | VALID | — |
| 17 | Lemma 5.1 (Lemma T) | VALID | — |
| 18 | Remarks 5.2(a)–(f) | VALID ((d) under its stated regularity) | — |
| 19 | Prop. 5.3 (level splitting) | VALID | — |
| 20 | Cor. 5.4 (+ Counterexample 2 margin) | VALID; margin recomputed exactly, +1.0998758e−4 | — |
| 21 | Prop. 5.5 (two-piece V on R) | VALID as stated | F2 (title and §0: the gamma mixture fails for b < 0) |
| 22 | Lemma 5.6 (right-truncation transfer) | VALID | — |
| 23 | Cor. 5.7 (i), (ii) | VALID | — |
| 24 | Remark 5.8 (extensions do not help, κ > 0) | VALID WITH FIXES | F6 (Fatou argument; "right extensions") |
| 25 | §§5.4, 6, 7 numerical statements | correctly labelled; spot checks reproduced | F5, F8 (wording) |

## 2. Detailed checks

### 2.1 §1 (setting, Facts 1.1–1.2, reduction)

- **Fact 1.1.** Every x ≥ b lies in A = K ∖ B′. For an interval [y, x] with y < b,
  |B′ ∩ [y,x]| ≤ |B′ ∩ [y,b]| ≤ δ(b − y) ≤ δ(x − y). Intervals [x, z] miss B′. Two-sided intervals split at x, so endpoint
  intervals suffice. For a piece supported on a subinterval K_ρ, the relative-core form of (LC) follows from the form on R
  applied to A ∪ (R ∖ K_ρ): that set has the same ρ-measure, and its core in R contains the core of A ∩ K_ρ relative to K_ρ.
  VALID.
- **Fact 1.2.** This is the layer-cake formula. {g > t} is an interval with right end b, and finiteness of λ gives
  |{g > t}| < ∞ for t > 0. If the left end of {g > t} is a finite α, apply the constraint as y ↓ α. VALID.
- **Reduction.** The chain is: closed core; superadditivity of χ_κ (BN Lemma 4.2); splitting interior gaps at the transport
  centre ([DT] Prop. 5.1); reflection. It is the chain audited VALID as an implication in `audit_hostile.md` A7. Restrictions
  of κ-concave measures to subintervals remain κ-concave (Borell's density criterion), so the class is closed under every
  operation used. "Half-lines suffice" is Cor. 5.7(i), checked in §2.5; the half-lines include (−∞, ∞). VALID.

### 2.2 §2 (the class, weak duality, FG reduction)

- **(2.1) and the value.** (2.1) is Fact 1.1 integrated against w, plus Fact 1.2 for λ_inc, plus λ_0(B′) ≤ λ_0(J). Here
  ρ ↦ ρ(B′) is Borel for the weak topology (monotone class from open sets, which give lsc maps). The identity "right side
  = 1 − val" follows from |w| + λ_inc(J) + λ_0(K) = 1. VALID.
- **Prop. 2.2.** For a monotone part with density g, Fubini over the level sets (y_t, b) and (D2) give
  ∫ f g = ∫_0^∞ ∫_{y_t}^b f dx dt ≥ (1 − δ) ∫_0^∞ (b − y_t) dt = (1 − δ) λ_inc(J). (D3) contains f ≥ 0 on J, which is what
  the neutral part needs. VALID.
- **Cor. 2.3.** VALID. The "closed convex hull" should be taken in a topology in which f ↦ ∫ f dμ is continuous, for
  example bounded pointwise convergence or weak-* in L^∞(μ).
- **Prop. 2.4.** I checked FG 2004 Theorem 2 against a copy of the paper (DCG 31, p. 329). Verbatim: "if Φ: P(K) → R is a
  convex upper semi-continuous function, then sup{Φ(μ); μ ∈ P_f} is achieved at a probability ν such that ν = δ_x with
  f(x) ≥ 0 or ν is s-affine on a segment [a,b], ∫ f dν = 0 and ∫_a^x f dν > 0 on (a,b) or ∫_x^b f dν > 0 on (a,b)".
  The proof there rests on the w*-compactness of the s-concave probabilities supported in K (Borell, Ark. Mat. 12 (1974),
  Thm 2.2) and on Krein–Milman. The hypotheses hold:
  - K̄ is compact and convex in R, and s = 0.
  - h_u = 1_{[b,β]} − u is usc.
  - Φ = −∫ f dρ is affine and usc, because f is lsc and bounded below.

  The constructor's "segment with ρ([b,β]) = u" is FG's "∫ f dν = 0" (and ρ([b,β]) ≥ u would already suffice). Diracs on
  [b,β] are covered by f ≥ 1 there. VALID.
  Two remarks that do not change the verdict:
  1. Cellwise duals (§6) are not lsc. One must use their lsc versions (edge value = min of the adjacent values). This changes
     ∫ f dρ only for Diracs at edges. At the edge b the lsc value must still be ≥ 1; it is for the §6 duals, which have a
     spike in the last cell before b.
  2. "This makes failures of the route verifiable by a finite-dimensional computation" (§0) overstates. (2.2) is a continuum
     of constraints in (s, t, a) with a ∈ R unbounded, and §6 only searches it, as the constructor says in §2. See F5.

### 2.3 §3 (models, barrier, Theorem 3.3, Remarks 3.4)

- **Prop. 3.1.** Primal: the Γ(m,1)-mixture of Exp(rate s/m) has tail (1 + ξ/m)^{−m}, by the gamma Laplace transform. Its
  value is S(δb) = (1 + δb/m)^{−m} = φ_κ(S(b)), because S^κ is affine. Dual: 1_{[δb,∞)} = f_{(0,δb)}, and (0, δb) ∈ 𝓑_b.
  Uniqueness: let f be an optimal dual. Complementary slackness against the gamma certificate, whose mixing law has full
  support, gives ∫ f dExp(λ) = e^{−λδb} for a.e. λ. Continuity in λ (f bounded) extends this to all λ > 0, and Laplace
  uniqueness gives f = 1_{[δb,∞)} a.e. VALID.
- **Prop. 3.2.**
  - The Hölder step and the strict power-mean inequality are correct.
  - The tangent-line dual f_t is correct: u^δ ≤ (1−δ)t^δ + δt^{δ−1}u.
  - Bullet 1 is BN's easy case.
  - Bullet 2: g ≤ p(b−) is correct. The bound increases in ℓ, since its derivative is (1−δ)(1 − (G/(1−ℓ))^δ) ≥ 0 because
    G ≤ 1 − ℓ. Recomputed: 0.25 + 0.5^{1/2}·0.5 = 0.60355 > 0.5625.

  VALID.
- **Theorem 3.3.** Checked line by line.
  - *Tightness.* The BN §6 identity ν_κ(B′₀) = χ_κ(ν_κ(J)) for B′₀ = (0, δb) holds:
    S(δb) = (1 − κδb)^{1/κ} = M_κ(S(b), 1; δ), since S^κ is affine. So val ≥ target forces equality in all three
    inequalities.
  - *(i) Pieces.*
    - T(x) = ρ([x,c]) is log-concave, since [tx+(1−t)y, c] = t[x,c] + (1−t)[y,c].
    - The chord argument is correct.
    - Case λ > 0: the density is λe^{−λx} on (0,b). The log-density is concave with slope −λ there, so the density is
      ≤ λe^{−λx} beyond b, and T(b) ≤ e^{−λb} − e^{−λc} < e^{−λb}. This is the only place where c < ∞ is used.
    - If the support ends at b, then T(b) = 0, which is the first case.
    - Diracs: tight exactly on (0, δb) ∪ [b, c].
  - *(ii)* For nondecreasing g, average over (0,δb) ≤ g(δb−) ≤ g(δb+) ≤ average over (δb,b). Equality forces g to be constant.
  - *(iii)* Correct.
  - *Conclusion.* p would be constant on (δb, b), while p is strictly decreasing for κ < 1. Correct.
  - *Attainment.*
    - 𝓛̄ is weakly closed in P([0,c]). The sketch can be completed: for open intervals A, B the inequality passes to weak
      limits after shrinking A and B, and atoms force a Dirac. Alternatively cite Borell 1974, Thm 2.2, as FG do.
    - Prokhorov applies on the compact metrizable 𝓛̄.
    - Helly plus dominated convergence apply on the bounded J.
    - ∫ρ w_n(dρ) → ∫ρ w(dρ) weakly, and weak limits of measures ≤ ν_κ stay ≤ ν_κ (test on open sets), so λ_0 ≥ 0 and
      ∫ρ({b}) w(dρ) ≤ ν_κ({b}) = 0.
    - h is bounded and continuous at w-a.e. ρ (portmanteau, boundary {b}), so ∫ h dw_n → ∫ h dw.

    VALID. Fix F4: state the compactness citation.
- **Remark 3.4(a).** VALID.
- **Remark 3.4(b).** I checked that for δ′ ≤ δ the part of the δ′-relative core of A ∩ [s,t] guaranteed uniformly in
  B′ ∈ 𝓑_b is exactly [b_{δ′}(s), t]. The worst test interval is [s, x], and the set (s, s + δ(b − s)) ∈ 𝓑_b shows that
  nothing smaller is guaranteed. The identity δb = δ′b_{δ′}(s) + (1−δ′)s − (1−δ)s holds. The tightness analysis leaves
  only pieces in [0, δb] or [b, c]. VALID for "no certificate reaches the target". Attainment is *not* extended to this
  class: pairs (ρ, δ′) would need their own compactness and continuity argument, and the δ′-bound is discontinuous in s
  through b_{δ′}(s). §7.1 lists "limits of certificates are excluded (attainment)" next to the δ′ extension; it should say
  that attainment is proved for (Mix⁺) only (F3).
- **Remark 3.4(c).** VALID. The x-coordinate is affine along segments, and from any point of K_θ every x-value of P(K_θ) is
  reached by a segment in K_θ. So the relative core of a cylinder set is the cylinder over the relative core.
- **Remark 3.4(d).** VALID at the model, where the explicit primal–dual pair g ≡ p(δb), π = (p − p(δb))_+ gives
  μ((0, δb)). The general "the exact value sup_{B′} μ(B′) is always reached" needs LP value = set value, i.e. fractional h
  approximated by sets. This is plausible but unproved; the remark is untagged, so no verdict change.
- **Remark 3.4(e): INVALID.** The premises are
  P1 = {ρ(B′) ≤ 1 − ρ([b,β))^δ : ρ a log-concave probability with tρ ≤ μ for some t > 0} and
  P2 = {λ(B′) ≤ δλ(J) : λ ≤ μ|_J with nondecreasing density}.
  - *P2 alone already equals the sparse-set condition.* Take λ = γ·1_{(y,b)} dx with 0 < γ ≤ inf_{(y,b)} p. This is allowed,
    since a κ-concave p is continuous and > 0 inside K (at the κ-model, γ = p(b) works for every y). It gives
    |B′ ∩ (y,b)| ≤ δ(b − y). So a set B′ ⊂ J satisfies P2 iff B′ ∈ 𝓑_b, and by Facts 1.1–1.2 every B′ ∈ 𝓑_b also
    satisfies P1.
  - *So the bound is the true value.* The best bound on μ(B′) obtainable from the premises is sup_{𝓑_b} μ(B′). At the
    κ-model this equals μ(B′₀) = 1 − φ_κ(S(b)) (Lebesgue bathtub, Remark 3.4(d)), with no use of (LC). By Theorem 3.3,
    1 − Φ⁺ > 1 − φ_κ(S(b)), so the premise bound is *not* 1 − Φ⁺.
  - *What (Mix⁺) really is dual to.* A (Mix⁺) certificate adds premise instances with nonnegative weights whose left sides
    sum to μ(B′) identically in B′. Its bound therefore holds for every *signed* h ≤ 1 (in place of 1_{B′}) that satisfies
    P1, P2 and h ≤ 0 on [b, β). Writing f = 1 − h in (D1)–(D3) confirms that 1 − Φ⁺ is exactly the value of this signed
    relaxation.
  - *Adding h ≥ 0 gives the other class.* With 0 ≤ h ≤ 1 the dual acquires a nonnegative slack, giving
    μ|_J ≤ Σ pieces + λ_inc + π. That is the covering class of Remark 3.4(d), not (Mix⁺).

  So (e) is contradicted by (d) under either reading. The correct statement: Theorem 3.3 covers every argument that uses
  the premises *linearly with nonnegative multipliers*, equivalently every bound valid for the signed relaxation. Arguments
  that use the premises together with the fact that B′ is a set are degenerate, because they amount to proving (BG_κ) for
  𝓑_b by any means (e.g. BN's direct analysis). "Theorem 3.3 covers every argument whose only inputs at the gap are these
  premises" is false, and §0 and §7.1 must stop citing (e) (F1).

### 2.4 §4 (Combination Lemma)

- **Lemma 4.1.** t ↦ M_κ(G, t; δ) is concave for κ ≤ 1 (power means with exponent ≤ 1 are concave). Its derivative is
  (1−δ)(M_κ/t)^{1−κ}, which I re-derived, including κ < 0 and κ = 0 (where it is (1−δ)G^δ t^{−δ}). Moreover M_κ(G,r;δ) ≤ r
  because G ≤ r. The tangent inequality gives M(1) − M(r) ≤ (1−δ)(1 − r). The comment is also correct: the perspective is
  convex and 1-homogeneous, hence subadditive. VALID.

### 2.5 §5 (κ < 0: Lemma T, level splitting, two-piece V, truncations)

- **Lemma 5.1.** Ψ increases from 1 to ∞. ρ_s has density sΨ′e^{−s(Ψ−1)}, which is log-concave. The Γ(m,1) Laplace
  transform gives the mixture, and Fact 1.1 per piece plus integration gives the bound. VALID.
- **Remarks 5.2.**
  - (a) is correct.
  - (b): I re-derived (log Ψ′)″ = I(u)(u^{1−κ} j′(u))′ with d/dx = −I d/du. Correct.
  - (c): 2g′ + ug″ < 0, with g″ < 0 because κ < 0. I(1) = 1 (finite left end), and I′(1) = (1−κ) − M < 0. Correct.
  - (d): for power tails γ = 1 + 1/m = 1 − κ > 1, under the stated asymptotics. Correct.
  - (e) and (f) are correct.

  VALID.
- **Prop. 5.3.**
  - φ_c′(v) = (1 − cv^{m+1})^{−(m+2)/(m+1)} is increasing, so V_c = φ_c ∘ V is convex.
  - φ_c(V)^{−(m+1)} = V^{−(m+1)} − c.
  - Z_c(s) < ∞.
  - min(p,c) is nondecreasing on J for c ≤ p(b), by unimodality.
  - val(p(b)) = 1 − δμ(J) − (1−δ)∫_J (p − p(b))_+.

  VALID.
- **Cor. 5.4.** VALID. My recomputation of the Counterexample 2 numbers in exact rational arithmetic (§4, N1) gives
  margin +1.0998757890e−4 and cap 1.0007e−7. Both agree with the constructor's "< 5·10^{−7}, +1.1e−4". For m = 1 every
  quantity in the hypothesis of Cor. 5.4 is a rational number, so the application to Counterexample 2, tagged
  [numerical, closed-form integrals], is in fact a proof by exact arithmetic. It may be retagged [proved] with the rationals
  of N1 (`code_auditB/cor54_exact.py`).
- **Prop. 5.5.** Re-derived:
  - The pieces are two-sided exponentials with mass ratio (1/ε) : (1/a).
  - W = Γ(m,1), independent of ε and a.
  - val = θ^δ(1+δab)^{−m} and G = θ(1+ab)^{−m}.
  - h(1) = 0 and h′ ≥ δ(1−δ)(X − 1); strictness holds for θ < 1.
  - Example recomputed: 0.663358 vs 0.662252.

  VALID as stated: for b ≤ 0 the proof uses Fact 1.2 and not the gamma mixture. But the title ("the gamma mixture is valid
  for two-piece V on the line") and the §0 bullet ("the gamma mixture is valid for every b and δ") are false. V = 1 + |x| is
  the case ε = a = 1, and at b = −2, δ = ½, m = 1 the gamma mixture gives √2(π+2)/8 ≈ 0.908914 < 10/11 (A5, audited
  earlier) (F2).
- **Lemma 5.6.** χ_κ is convex with χ_κ(0) = 0, so χ_κ(t)/t is nondecreasing, and the chain of inequalities is correct.
  VALID.
- **Cor. 5.7.**
  - (i): the affine continuation with slope max(V′_+(β_k), 1) is convex, positive and integrable (m + 1 > 1). Moreover
    μ_k(B′) = μ(B′)/μ((α, β_k)) → μ(B′), and χ_κ is continuous.
  - (ii): Prop. 5.5 followed by Lemma 5.6. The last sentence (truncations of Lemma T's class) follows the same way.

  VALID. As the constructor states, these are derivations from (LC) for pieces of an *extension*, not (Mix⁺) certificates
  of μ.
- **Remark 5.8: VALID WITH FIXES.** "Its density is ≤ Zp near c−" is false for an individual piece of a continuous
  mixture; only the w-average is dominated. A correct argument: take x_k ↑ c in the full-measure set where
  ∫ρ(x) w(dρ) ≤ Zp(x). Fatou gives ∫ liminf ρ(x_k) w(dρ) ≤ liminf Zp(x_k) = 0. For a log-concave ρ with c in the interior
  of its support, liminf ρ(x_k) = ρ(c) > 0. So w-a.e. piece has c ∉ int supp ρ. Also "extensions" should read "right
  extensions", the only ones Lemma 5.6 transfers; left extensions change J (F6).

### 2.6 §§6–7: labelling of numerical statements

Every numerical statement is tagged [numerical], and none is used in a proof. Wording fixes:

1. §6 is headed "Certified upper bounds". U is an upper bound only if the (D1) search is exhaustive, which is not
   established. In my own run, searches with a finer slope grid found violations of order 1e−3 that coarser searches
   missed (§4, N3). Rename it "numerical upper bounds (not certified)" (F5).
2. §5.3 evidence (i) says "it reproduces the hostile values (e.g. 0.9988380 at Counterexample 2)". 0.9988380 is the value
   on (−1000, 10). The hostile's Counterexample 2 lives on (−∞, 10), with value 0.99883250946715175. I reproduce both
   (N1) (F8).
3. §7.2 lists right truncations "through Lemma 5.6" as "Known cases [proved]" of Lemma Mix⁺(κ). They are proofs of (BG_κ)
   from (LC), not (Mix⁺) certificates of μ, so they are not cases of the lemma as stated. The parenthesis half-says this;
   make it explicit (F8).
4. §0 says Theorem 3.3 holds "also with a per-piece δ′ and relative cores". It should say "relative cores as far as they
   are guaranteed by the closed core". With relative cores of the specific set the class is trivially complete (§3 (2c))
   (F7).

## 3. Fairness: what Theorem 3.3 answers, and what it does not

(1) **(Mix⁺) is an honest formalization of "the analytic input at a gap is (LC)", in its linear, B′-uniform form.**
Decompositions may depend on (μ, b, δ). Pieces may live on subintervals, use their own δ′ (3.4(b)), and be n-dimensional for
cylinder sets (3.4(c)). The monotone step is included, and limits of certificates are excluded (attainment, for (Mix⁺)
itself). This is much broader than NOTE C3 (fixed (Lin) mixtures). Within the class, Theorem 3.3 is an exact and meaningful
obstruction with an explicit mechanism: tightness forces exponential pieces on half-lines, and the κ > 0 model has bounded
support. The obstruction sits at the cone-minus-slab configuration, so it answers the "losslessness check" of the task for
this class. My independent numerical bound (§4, N3; not certified) puts the loss there at about 2.7e−2, i.e. 4.8% of the
target, for n = 2, and 4.5e−2 (10.6%) for n = 3.

(2) **B′-uniformity is essential, and the obvious enlargements are degenerate.** Each of the three enlargements below contains
trivially complete arguments, so no negative result of this type can hold for it:
- (a) *Coverings* (3.4(d)): the exact value is reached by the bathtub, without (LC).
- (b) *The premises applied to B′ as a set* (corrected 3.4(e), §2.3): this is equivalent to B′ ∈ 𝓑_b, i.e. to proving
  (BG_κ) itself.
- (c) *Decompositions adapted to the specific set, with relative cores of that set* (listed by the constructor in §7.1 as
  "not excluded"): these are trivially complete for κ > 0. Let A = K ∖ B′ be a finite union of intervals and decompose ν_κ
  into its normalized restrictions to the components of A and of B′. Each restriction is log-concave, since
  (1 − κx)^{1/κ−1} is log-concave. A piece on a component I of A has relative core I, so (LC) gives ρ(A) ≥ 1; a piece on a
  component of B′ gets the trivial bound 0. The certificate's bound is ν_κ(A) exactly, i.e. a tautology that reaches the
  target at B′₀. So this exclusion is not a weakness of Theorem 3.3: the class is not a derivation at all.

(3) **What Theorem 3.3 does not exclude.** The constructor's §7.1 list is accurate. I would add the following, all outside
(1D+) as formalized or degenerate:
- (LC) applied to sets other than K ∖ B′ cut to subintervals: other levels δ″ of the same gap, iterated cores, or several
  gaps at once.
- Tensorization: (LC) for μ^{⊗N} and product sets. This is a known way to improve non-sharp dilation inequalities (Bobkov
  2007, remark after Thm 4.1), and it is a non-cylinder use of (LC). NOTE §5 records that it loses in δ for non-convex sets.
- Nonlinear operations on the measure, such as the homogeneity/rescaling trick behind the log-concave Brunn–Minkowski
  variant that BN's question alludes to.
- For n ≥ 2: (LC) applied to non-cylinder subsets of the cone, e.g. homothetic copies of Ã about the apex. Remark 3.4(c)
  only excludes n-dimensional pieces applied to the cylinder set Ã itself.

So Theorem 3.3 is about as strong a negative statement as the (1D+) formalization allows. It does not settle P051-Q1 as BN
pose it, which is informal; the constructor says this correctly.

(4) **κ < 0.** The positive results are honest derivations from (LC), plus the convexity of χ_κ and the elementary monotone
step. Lemma 5.6 / Cor. 5.7 leave (Mix⁺) for μ (they use pieces of an extension), as stated. The open lemma (Conjecture H on
half-lines) is clearly labelled, and its numerical support is reproduced below.

## 4. Independent numerics (evidence only; nothing here is used as proof)

**N1. Cor. 5.4 at Counterexample 2, exact** (`code_auditB/cor54_exact.py`). Here m = 1, V = max(1 − x, 1 + x/100),
b = δ = 1/100, and all x-integrals are rational (Python fractions).

| K | G(b) | μ(J) | cap ∫_J (p − p(b))_+ | φ_κ(G) | 1 − δμ(J) − (1−δ)cap | margin |
|---|---|---|---|---|---|---|
| (−∞, 10) | 0.89991000899910009 | 0.10008999100089991 | 1.0007008e−7 | 0.99888901344171649 | 0.99899900102061668 | **+1.0998757890e−4** |
| (−1000, 10) | 0.89999910899999109 | 0.10000089100000891 | 1.0007998e−7 | 0.99889011111096339 | 0.99899989201081674 | +1.0978089985e−4 |

For comparison, the gamma mixture (c = 0) on the same data: 0.99883250946715175 on (−∞,10), which matches
`audit_hostile.md` to all digits shown there; and 0.99883801071931491 on (−1000,10), which matches the constructor's
0.9988380. The (−1000,10) value is cross-checked by a nested 2-D quadrature. Both are below the target (−5.650e−5 and
−5.210e−5).

**N2. Conjecture H scan** (`code_auditB/scanH_check.py`, written independently of `code_B/`). Family m = 1,
V = max(1 − εx, 1 + ax) on (−1000, hi), with the same 360-configuration grid as the constructor. Endpoints use closed forms
in x; interior levels use nested mpmath quadrature in v = V(x).
- c = 0 fails in 96 configurations, c = p(b) in 89, both in exactly 1: (ε, a, b, δ, hi) = (3, 0.03, 0.1, 0.01, 10), with
  margins −5.43904e−6 and −6.72072e−6. This reproduces the constructor's counts and values.
- Interior levels at that configuration, val(c) − target:

  | c/p(b) | 1e−6 | 0.1 | 0.25 | 0.5 | 0.75 | 0.9 | 0.97 | 0.99 |
  |---|---|---|---|---|---|---|---|---|
  | val(c) − target | −3.81e−6 | +2.461e−5 | +2.742e−5 | +2.894e−5 | +2.934e−5 | +2.949e−5 | +2.951e−5 | +2.941e−5 |

  The best is +2.95e−5; the claim is +3.0e−5. The nested quadrature at c = p(b) reproduces the closed form, −6.72072e−6.
- Smallest relative margin. I computed interior levels for all nine configurations whose endpoint relative margin is below
  0.108% (the others cannot go lower). The best-c relative margins are 0.1074%, 0.126%, 0.142%, 0.149%, 0.149%, 0.155%,
  0.156%, 0.445% and 5.2%. The minimum, 0.1074%, is at (3, 0.003, 0.003, 0.2, 1000), as claimed ("0.11%").

**N3. Upper bound for Φ⁺ at the κ-models** (`code_auditB/kappa_half_dual.py`, `verify_f.py`; my own cutting-plane dual).
- *Method.* f is piecewise constant on a graded mesh: 40 cells in J and 30 in [b, c), or 60 and 45. (D2) is imposed at all
  cell edges and (D3) by bounds. (D1) cuts come from log-affine pieces (s, t, a), by Prop. 2.4. The LP is solved by HiGHS.
- *Pricing.* Each round prices over a (s, t, a) grid plus a search over every pair (s-cell, t-cell): a grid in (s, t, z)
  with a = sinh z, |a| ≤ 1e5, then Nelder–Mead in the box.
- *Final check.* A 5 × 5 × 241 grid in every cell pair (1200 pairs for 70 cells, 2700 for 105 cells), with Nelder–Mead
  in every pair.
- U = ∫ f dμ + (largest violation found).

| model | cells | target | G^δ | ∫ f dμ | largest (D1) violation found, at (s, t, a) | U | U − target | constructor's U |
|---|---|---|---|---|---|---|---|---|
| κ = ½ (n = 2), (0, 2), b = 1, δ = ½ | 70 | 0.5625 | 0.5 | 0.5337335 | 1.746e−3 at (0.669375, 2, −14.37) | **0.5354798** | −2.70e−2 | 0.53526 |
| same | 105 | 0.5625 | 0.5 | 0.5337054 | 2.177e−3 at (0.812222, 1.97, −34.36) | 0.5358822 | −2.66e−2 | |
| κ = ⅓ (n = 3), (0, 3), b = 1.5, δ = ½ | 70 | 0.421875 | 0.35355 | 0.3748071 | 2.241e−3 at (0, 2.92, −1.51) | **0.3770479** | −4.48e−2 | 0.37745 |

Reading: the gap claims "Φ⁺ ≤ 0.5353 vs 0.5625" and "Φ⁺ ≤ 0.3775 vs 0.4219" are reproduced to the third digit by
independent code. The losses are about 4.8% (n = 2) and 10.6% (n = 3) of the target, against the constructor's "≈ 5%" and
"≈ 10%". Three cautions:
- *The searches are not exhaustive.* In every run the in-loop pricing converged, and then the final dense search still found
  a (D1) violation of about 2e−3. That violation is what fixes U (it lies at a cell edge, with a steep decreasing slope). The
  constructor's U may carry a similar unverified correction of order 1e−3. This is why these are numerical, not certified,
  bounds (F5). The qualitative conclusion, a loss of a few percent, is robust.
- *The dual has the shape the constructor describes.* There is a spike in the last J-cell (≈ 647 on 70 cells, ≈ 1457 on 105
  cells, so the spike's mass is what matters), a slowly varying profile of about 0.14–0.20 on (0, b), and values of about
  1.5–2.7 in the cells near c.
- *Theorem 3.3 is not tested here.* It proves strictness and needs no numerics; N3 only measures the size of the gap.

**N4. Hand checks.**
- Prop. 3.2 bullet: 0.60355.
- Prop. 5.5 example: θ^{1/2}/1.5 = 0.663358 and (1/θ + ½)^{−1} = 0.662252.
- A5 for b < 0: √2(π+2)/8 = 0.908914 < 10/11.
- BN §6 identity at the κ = ½ model: S(½) = 0.5625 = M_{1/2}(¼, 1; ½) = ((½)(½) + ½)² = 0.5625.

## 5. Literature

Sources read: BN (`data/pdf/P051_bobkov.txt`: (1.4), Thm 1.1, Lemmas 3.1, 3.3, 4.2, (4.6)–(4.7), §6, Lemma 6.1); Fradelizi
2009 (EJP 14, 2068–2090; full text); Fradelizi–Guédon 2004 (DCG 31, 327–335; Thm 2 and its proof); Bobkov 2007 (EJP 12,
1072–1100; Thm 4.1 and the tensorization remark); Bobkov–Melbourne (*Hyperbolic measures on infinite dimensional spaces*,
Probab. Surveys 13 (2016), arXiv:1405.2961; Thm 1.3 and its proof outline). I also checked abstracts or introductions of
Tsuji (AGMS 9 (2021), doi 10.1515/agms-2020-0128; and EJP 2024, doi 10.1214/24-ejp1122), Klartag (Mem. AMS 2017, needle
decompositions), Eskenazis–Nayar–Tkocz (Ann. Probab. 46 (2018), Gaussian mixtures), and the full list of the 20 works
citing BN in an open bibliographic citation index.

Findings:
- **No derivation of a κ ≠ 0 dilation (Remez-type) inequality from the κ = 0 case is in the literature I found.**
  - Every sharp proof proves the κ case directly by localization plus a one-dimensional analysis of κ-concave needles. This
    covers BN (Lovász–Simonovits bisection), Fradelizi 2009 (FG localization), Bobkov–Melbourne (infinite dimensions; they
    write "All proofs are essentially based on Theorem 1.1 or its modifications to reduce (1.8) to dimension one (although
    the one dimensional case appears to be rather delicate)") and Tsuji 2021 (CD(0,N) needles via Klartag).
  - Bobkov 2007 Thm 4.1 is non-sharp, proved by the Knothe map.
  - P051-Q1 appears open.
- **No LP-duality or certificate formulation of the boundary-gap step was found.** The nearest relatives:
  - FG's Krein–Milman localization, an extreme-point argument, used here (Prop. 2.4) to reduce the dual constraint.
  - Klartag's needle decomposition, which comes from L¹ optimal-transport (Kantorovich) duality. That decomposes the
    ambient measure into needles; it does not give a dual for the one-dimensional boundary-gap step.
  - Mixture transfer of inequalities in other contexts (e.g. Gaussian mixtures, ENT 2018). There, as in Prop. 3.2,
    linearity in the measure is what makes it work.
- **Equality and support facts behind Theorem 3.3 are partly known.**
  - Fradelizi 2009 (remarks after Theorem 1) gives the extremal measures as s-affine on a segment, with support
    [−1, a/s] for s > 0 and [−1, ∞) for s ≤ 0. He stresses that for s > 0 "the situation changes drastically" because
    s-concave probabilities have bounded support.
  - NSV's sharpness examples are exponential.
  - The extremal κ-models and the identity ν_κ(K ∖ B′₀) = φ_κ(ν_κ([b,c))) are BN §6.

| Claim | Status |
|---|---|
| Facts 1.1, 1.2; reduction to (BG_κ) | known (NSV/BN (1.2); BN (4.6)–(4.7), Lemma 4.2; the [DT] steps are project-internal) |
| Prop. 2.2, Cor. 2.3 | standard weak duality; the formulation is new as far as I found |
| Prop. 2.4 | direct application of FG 2004 Thm 2 (correctly attributed) |
| Prop. 3.1 | partly known: the exponential mixture of the κ < 0 model is a classical gamma/Laplace identity (NOTE C6). Optimality in the class and uniqueness of the dual: new as far as I found |
| Prop. 3.2 | elementary (Hölder); new as a statement as far as I found (extends NOTE C3) |
| Theorem 3.3 | new as far as I found; ingredients partly known (Fradelizi's extremals and bounded support; BN §6 models) |
| Lemma 4.1 | new as far as I found (elementary) |
| Lemma T (5.1), Prop. 5.3, Cor. 5.4, Prop. 5.5 | new as far as I found (elementary; the identity v^{−(m+1)} = Γ(m+1)^{−1}∫ s^m e^{−sv} ds is classical) |
| Lemma 5.6, Cor. 5.7 | new as far as I found (elementary; uses only the convexity of χ_κ, as in BN Lemma 4.2) |

Attributions in `constructor_B.md` are correct: FG Thm 2; BN (1.4), Lemma 3.1, (4.6)–(4.7), Lemma 4.2, §6; NSV for (LC).
One addition is needed: Borell 1974, Thm 2.2, for the compactness used in Theorem 3.3 (F4).

## 6. Required fixes

- **F1 (substantive).** Withdraw Remark 3.4(e) and replace it by the statement proved in §2.3: (Mix⁺) is dual to the
  *signed* relaxation (h ≤ 1, no lower bound). Using the premises with B′ a set (or 0 ≤ h ≤ 1) is equivalent to
  B′ ∈ 𝓑_b and gives the exact value, which is degenerate as in (d). Then:
  - delete "(e)" from the §0 Theorem 3.3 bullet and from §7.1 ("with the extensions in Remarks 3.4(b), (c), (e)");
  - in §7.1, describe the class as "nonnegative linear combinations of (LC) instances and monotone instances".
- **F2.** Prop. 5.5: change the title to "(BG_κ) through (Mix⁺) for two-piece V on the line; the gamma mixture for b ≥ 0".
  In the §0 bullet, replace "the gamma mixture is valid for every b and δ" by "for every b ≥ 0 (b ≤ 0: Fact 1.2)". The
  gamma mixture fails at b = −2 for V = 1 + |x| (A5).
- **F3.** Remark 3.4(b) and §7.1: attainment ("no limit of certificates works") is proved for (Mix⁺), not for the per-piece
  δ′ extension. Say so, or add the compactness and continuity argument.
- **F4.** Theorem 3.3: cite Borell, *Convex measures on locally convex spaces*, Ark. Mat. 12 (1974), Thm 2.2, for weak
  compactness of the log-concave probabilities on [0, c] (as FG do), or write out the portmanteau argument in full.
- **F5.** §0 ("verifiable by a finite-dimensional computation") and §6 ("Certified upper bounds"): replace with "numerical
  upper bounds, (D1) checked by search over (s, t, a), not certified". Add that cellwise f must be replaced by its lsc
  version for Prop. 2.4.
- **F6.** Remark 5.8: replace "its density is ≤ Zp near c−" by the Fatou argument of §2.5, and say "right extensions".
- **F7.** §0 Theorem 3.3 bullet: "relative cores" → "the part of the relative core guaranteed by the closed core (uniformly
  in B′)". In §7.1, add that set-adapted decompositions with relative cores of the specific set are tautological (§3 (2c)),
  so their exclusion is not a gap in Theorem 3.3.
- **F8.** §5.3 evidence (i): 0.9988380 is the (−1000, 10) value; the hostile's value on (−∞, 10) is 0.9988325. §7.2: the
  right truncations "through Lemma 5.6" are cases of (BG_κ)-from-(LC), not of Lemma Mix⁺(κ) as stated.
- Minor:
  - Cor. 2.3: name the topology of the closed convex hull.
  - Remark 3.4(d): tag "always reached" as unproved beyond the model, or add the approximation of fractional h by sets.
