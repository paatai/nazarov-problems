# Hostile audit B (with literature check) — dilation-lifting (N104 / P051-Q1): constructor_B, second pass

Author: Curated by Paata Ivanisvili. Role: hostile auditor + literature check (`targets/ROLES.md`).
Audited: `constructor_B.md` (marked COMPLETE 2026-12-07 18:05 UTC) and `code_B/` (as of 18:01 UTC).
Own code: `code_auditB/` (single-threaded Python; exact rationals, mpmath, numpy/scipy). Raw outputs: `/tmp/auditB_*`.

STATUS: IN PROGRESS (last save 2026-12-07 18:45 UTC; started 18:03). Draft verdict: no fatal error in any [proved]
theorem, proposition, lemma or corollary. One interpretive remark, Remark 3.4(e), is false as stated. §0 and §7.1 cite it as
an extension of Theorem 3.3, so it must be withdrawn. The title of Prop. 5.5 and its §0 bullet overclaim ("for every b").
Everything else needs only citation or wording fixes. Every number I spot-checked was reproduced independently.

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
  P1 = {ρ(B′) ≤ 1 − ρ([b,β))^δ : ρ log-concave, ρ ≤ μ} and P2 = {λ(B′) ≤ δλ(J) : λ ≤ μ|_J with nondecreasing density}.
  - *P2 alone already equals the sparse-set condition.* Take λ = c·1_{(y,b)} dx with 0 < c ≤ inf_{(y,b)} p; this is
    allowed, since a κ-concave p is continuous and > 0 inside K (at the κ-model, c = p(b) works for every y). It gives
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
  margin +1.0998757890e−4 and cap 1.0007e−7. Both agree with the constructor's "< 5·10^{−7}, +1.1e−4".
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
