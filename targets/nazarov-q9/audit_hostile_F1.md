# nazarov-q9 — hostile audit of claim F1 (C(K) ≥ c ln K via the terminal diagonal)

Auditor: hostile auditor (fresh agent), 2026-12-06.

Version audited:
- `audit_hostile.md` §6 (317 lines, md5 ef521d458d1e464d4e8217c37625edb7): Proposition F1, its proof (Steps 0–4) and the
  span consequence;
- `constructor_A.md` §§1–4 (415 lines, md5 838e12bdf66722dbb38d2e161e61dee8): Lemma 1.1, (3.0)–(3.5), Lemma 3.1,
  Lemma 3.2, Corollary 4.1, which F1 uses;
- `NOTE.md` (md5 8822f924ed34369104e60c9c054fedbf), ledger §§6–7.

My independent code is in `/tmp/f1audit/` and is not part of the repository (§5). I did not use the previous auditor's code.

## 0. Verdict

**F1: VALID WITH FIXES.** The fixes are three cosmetic corrections of intermediate decimals (§4). None of them changes the
statement of Proposition F1 or its constants: p = 0.05, γ = 3·10⁻⁴, |{𝒮 ≥ γpm/2}| ≥ p/2, and
**C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ for all K ≥ 2**. Together with Prop. 2.1 this gives **C(K) ≍ log K**.

**Span consequence: follows.** Explicitly, C_span(Λ) ≥ 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷ (§2.7). With Prop. 2.2 the order in
the span version is **log log Λ**.

Key reasons:
- **Legitimacy of the terminal diagonal.** For each x, 𝒮(x) (and M(x)) is a supremum over a (over t) taken at that x
  alone. The bound used, 𝒮(x) ≥ Σ_j π_j(j − a − μ_j(x)), is a deterministic identity-plus-dropping for every x and every
  integer a. So a = a*(x) may depend on any digits of x. Lemma 3.1 and the computation in Lemma 3.2(i) are pointwise
  statements about the numbers π_j(z).
- **No hidden independence or conditioning.** The probabilistic part uses only:
  - unconditional probabilities under Lebesgue measure;
  - independence of two disjoint digit blocks;
  - Kolmogorov's maximal inequality;
  - Berry–Esseen;
  - linearity of expectation, EN = Σ P(G_k).

  The events G_k are strongly dependent across k, but only EN enters. Since 0 ≤ N ≤ m, P(N ≥ pm/2) ≥ p/2 follows
  without any independence. Nothing is conditioned on a rare event, and there is no selection-bias step: y_j(a*) is an
  explicit function of the digits, and its law is computed directly.
- **Every inequality re-derived; every constant recomputed at 40 digits.** Only three intermediate decimals are slightly
  off (rounded in the wrong direction).
- **K versus m.** At most T + 1 ≤ 2^{6m+29} labels are used, so m ≥ log₂K/7 for log₂K ≥ 245. This was checked exactly.
- **Numerics (evidence only) agree, with large margins.**
  - At the real parameters (m ≤ 10): P(G_k) = 0.28–0.41 in every phase; the proof uses ≥ 0.0536.
  - Exact toys, validated against brute force: the terminal diagonal gains 0.32–0.35 per early phase, using exact π_j.
  - Scale-free model up to m = 128: the gain of a* is 0.32·m, with 10% quantile 0.29·m. The share of a* in the supremum
    over all diagonals rises to 0.99 (supremum computed for m ≤ 32).

## 1. The claim, restated

Configuration of constructor_A §3.1 with m phases:
- s_k = 1000·2^{2m−k}, n_k = s_k² digits of weight 2s_k;
- then L = (18s_1)² digits of weight 1;
- τ = Σ w_i b_i, E_t = {τ = t}, f_t = 1_{E_t}, λ_t = 2^{−t}, t = 0..T.

**Proposition F1.**
- For every m ≥ 1, |{x ∈ [0,1) : 𝒮(x) ≥ γpm/2}| ≥ p/2, with p = 0.05 and γ = 3·10⁻⁴.
- Hence C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ for all K ≥ 2.
- Hence the span constant is ≥ c ln ln Λ − C′.

## 2. Line-by-line re-derivation

### 2.1 Step 0 (the terminal diagonal)
- a* := J_{m+1} − μ_{J_{m+1}} − m_{J_{m+1}}, with m_{J_{m+1}} = ½Σ_{i>J_{m+1}} w_i = L/2 ∈ Z (L = 81·10⁶·16^m is even).
  μ_{J_{m+1}} is an integer, so a* ∈ Z.
- y_j(a) := j − a − μ_j − m_j, so y_{J_{m+1}}(a*) = 0.
- For j ≤ J_{m+1}:
  - μ_{J_{m+1}} − μ_j = Σ_{j<i≤J_{m+1}} w_i b_i;
  - m_j = ½Σ_{j<i≤J_{m+1}} w_i + L/2.
- Hence y_j(a*) = −(J_{m+1} − j) + Σ_{j<i≤J_{m+1}} w_i(b_i − ½) = −(J_{m+1} − j) − Σ_{j<i≤J_{m+1}} ξ_i, with ξ_i = s_k(1 − 2b_i)
  in phase k. This is the formula in the text. It agrees with (3.3) summed backwards from y_{J_{m+1}}(a*) = 0.
- y_j(a*) depends only on b_{j+1}, …, b_{J_{m+1}}.

### 2.2 Why an x-dependent, non-adapted diagonal is allowed (the central point)
- **Lemma 1.1.** For every x ∈ [0,1) and every a ∈ Z, one fixed dilation 2^{−a} gives
  M(x) ≥ ½ Σ_{j≥0} dens(E_{j−a}, D_j(x)).
  - M(x) is a supremum over t > 0 at the point x alone. So for each x one may insert a = a*(x).
  - a* is typically ≈ −(8/7)s_1³ (a huge dilation 2^{|a*|}). That is allowed: t ranges over all of (0, ∞), and terms with
    j = t + a < 0 are dropped (they are ≥ 0).
  - Measurability of x ↦ a*(x) is not needed for a pointwise inequality. In any case a* is 𝓕_{J_{m+1}}-measurable.
- **(3.1).** dens(E_t, D_j(x)) = π_j(t − μ_j(x)) is an identity between numbers, valid for every x, every 0 ≤ j ≤ D and every
  t ∈ Z.
  - With t = j − a*(x) it remains an identity.
  - The "future" information in a*(x) only selects which label is read at level j. It does not change the density of that
    label in D_j(x), which is a fixed number.
  - So (3.2) holds with a = a*(x): 𝒮(x) ≥ Σ_{j≤D} π_j(j − a*(x) − μ_j(x)).
- **Lemma 3.1** is a statement about the deterministic function π_j on the integers z with |z − m_j| ≤ √V_j.
- **Lemma 3.2(i).** Its *proof* is a pointwise sum of Lemma 3.1 bounds over ηn_k + 1 levels. It uses neither the
  adaptedness of a nor the event G (the blind reconstruction already noted that G is not needed in (i)).
  - Lemma 3.2 as *stated* assumes a is 𝓕_{J_k}-measurable, which a* is not. So Step 1 must cite the computation, not the
    lemma.
  - The text does say "exactly as in Lemma 3.2(i)" and explains why future dependence is harmless. Presentational
    remark R1 in §4.

### 2.3 Step 1 (deterministic gain on G_k)
- h_k = J_k + ηn_k and G_k = {max_{J_k≤j≤h_k} |y_j(a*)| ≤ 0.91n_k}.
- On G_k, for j ∈ [J_k, h_k], the integer z = j − a* − μ_j satisfies |z − m_j| = |y_j(a*)| ≤ 0.91n_k ≤ 0.994n_k ≤ √V′_j ≤ √V_j,
  by (3.4).
- (3.4) re-derived for general m and 0 ≤ i ≤ ηn_k:
  - V_j = n_k(n_k − i) + Σ_{k′>k} n_{k′}² + L/4, which lies between 0.99n_k² and (1 + 1/15 + 2.025·10⁻⁵)n_k²;
  - √(1.066687) = 1.03281 ≤ 1.033.
- Lemma 3.1 gives π_j(z) ≥ 1/(32·1.033 n_k) = 1/(33.056 n_k). Over the ηn_k + 1 levels the sum is
  > 0.01/33.056 = 3.0252·10⁻⁴ ≥ γ.
- The ranges [J_k, h_k] are pairwise disjoint (h_k < J_{k+1}), and all terms are ≥ 0. Hence 𝒮(x) ≥ γN(x) with
  N = Σ_{k≤m} 1_{G_k}. Nothing is double-counted: one diagonal, disjoint level ranges.

### 2.4 Step 2 (P(G_k) ≥ 0.0536)
- **Decomposition.** For j = J_k + i, 0 ≤ i ≤ ηn_k: J_{m+1} − j = d_k + (ηn_k − i), and
  Σ_{j<i′≤J_{m+1}} ξ_{i′} = (Z_{ηn_k} − Z_i) + Q_k. So y_j(a*) = −d_k − Q_k − (ηn_k − i) − (Z_{ηn_k} − Z_i). Correct.
- **Inclusion.** On E¹_k ∩ E²_k: |y_j(a*)| ≤ 0.5n_k + 0.01n_k + 2·0.2n_k = 0.91n_k. Hence G_k ⊃ E¹_k ∩ E²_k. Correct.
- **Independence.** E¹_k depends on b_{h_k+1..J_{m+1}} (d_k is a constant), and E²_k on b_{J_k+1..h_k}. These are disjoint
  blocks of i.i.d. digits. Correct.
- **Kolmogorov.**
  - Hypotheses: independent, mean zero, square integrable summands. ✓.
  - P(max_{i≤ηn_k}|Z_i| ≥ 0.2n_k) ≤ ηn_k·s_k²/(0.04n_k²) = η/0.04 = 0.25, using s_k² = n_k.
  - So P(E²_k) ≥ 0.75.
- **Moments of Q_k.**
  - Var Q_k = 0.99n_k·s_k² + Σ_{k′>k} n_{k′}s_{k′}² = (0.99 + Σ_{q=1}^{m−k}16^{−q}) n_k² ∈ [0.99, 0.99 + 1/15) n_k².
  - d_k = 0.99n_k + Σ_{q=1}^{m−k} 4^{−q} n_k ∈ [0.99, 1.32334) n_k.
- **Window.**
  - Standardised length n_k/σ_Q > 1/√(0.99 + 1/15) = 0.9728167 ≥ 0.97281. The text writes the upper end of the range as
    1.0567, which only gives 0.972801; fix F-1.
  - The window lies on one side of 0: near endpoint ≥ 0.4767, far endpoint ≤ 1.8234/√0.99 = 1.832586 ≤ 1.8326.
  - φ is even and unimodal, so the Gaussian mass is ≥ length·φ(far endpoint) ≥ 0.97281·φ(1.8326) = 0.0723879. The text
    writes "= 0.072388", which is not a valid lower bound by 1.2·10⁻¹⁰; fix F-2.
- **Berry–Esseen.**
  - Hypotheses: independent, mean zero, non-identically distributed, bounded, σ > 0. ✓. C₀ ≤ 0.7975 (van Beek 1972) is the
    constant for the non-identically distributed case.
  - Σ E|ξ|³ ≤ s_k·Var Q_k because every |ξ| ≤ s_k. Hence Δ ≤ C₀s_k/σ_Q ≤ C₀/(√0.99·s_k).
  - With s_k ≥ s_m ≥ 2000: 2Δ ≤ 0.00080152 ≤ 0.000802.
  - The closed window costs 2Δ, since Φ is continuous.
- **Result.** P(E¹_k) ≥ 0.0723879 − 0.0008016 = 0.0715863 ≥ 0.07158, and P(G_k) ≥ 0.75·0.07158 = 0.053685 ≥ 0.0536 > p.
- **Sharpness (not needed).** The exact Gaussian mass of the E¹_k window, minimised over m ≤ 80 and k ≤ m, is 0.1735. So
  the bound 0.0716 is crude but valid. At the real parameters the true P(G_k) is ≈ 0.3 (§5).

### 2.5 Step 3 (bounded counts)
- EN = Σ_k P(G_k) ≥ 0.0536m ≥ pm and 0 ≤ N ≤ m. Then EN ≤ pm/2 + m·P(N ≥ pm/2), so P(N ≥ pm/2) ≥ p/2. Correct.
- This uses no independence and no correlation structure across phases.
- {N ≥ pm/2} is an explicit 𝓕_{J_{m+1}}-measurable set (a union of dyadic intervals of level J_{m+1}). On it,
  𝒮 ≥ γpm/2 pointwise.
- For m < 40 the threshold means N ≥ 1, and P(G_1) ≥ 0.0536 ≥ p/2 directly. Consistent.

### 2.6 Step 4 (K versus m, final constants)
- **Number of functions.** T = Σ_k 2s_k³ + 324s_1² < (16/7 + 1)s_1³ < 4s_1³ = 5·10⁸·2^{6m} < 2^{6m+29}. This was checked in
  exact integers for m = 1..30, and holds for all m by the displayed chain.
  - The configuration has at most T + 1 nonzero f_t (labels 0..T; some E_t may be empty, which only helps), and
    Σ‖f_t‖₁ = 1.
  - K counts nonzero functions. All λ_t are distinct, so it also counts distinct λ's.
- **Weak ratio.** By C1, M ≥ 𝒮/2 ≥ γpm/4 on a set of measure ≥ p/2. For every y < γpm/4, y·|{M > y}| ≥ y·p/2. Hence
  C(2^{6m+29}) ≥ γp²m/8 = 9.375·10⁻⁸·m.
- **Choice of m.** Given K with log₂K ≥ 245, let m = ⌊(log₂K − 29)/6⌋, the largest m with 2^{6m+29} ≤ K. Then
  m > (log₂K − 35)/6 ≥ log₂K/7 (checked on a grid of log₂K ∈ [245, 5000)). C(K) is nondecreasing in K, so
  C(K) ≥ 9.375·10⁻⁸·log₂K/7 = 1.3393·10⁻⁸ log₂K = 1.9322·10⁻⁸ ln K.
  - The text writes "1.34·10⁻⁸ log₂K"; fix F-3. Its "1.93·10⁻⁸ ln K" and the claimed 1.9·10⁻⁸ are correct.
- **Small K.** For log₂K < 245, 1.93·10⁻⁸ ln K ≤ 1.93·10⁻⁸·245 ln 2 = 3.28·10⁻⁶ < 10⁻⁵. The right side is then negative, and
  C(K) ≥ 0 trivially. Correct.
- **Conclusion.** With Prop. 2.1, 1.9·10⁻⁸ ln K − 10⁻⁵ ≤ C(K) ≤ C_HL(1 + (4/3) ln 4K), i.e. **C(K) ≍ log K**.

### 2.7 Span version: follows
Let C_span(Λ) be the best constant over all configurations (any number of functions) with λ_max/λ_min ≤ Λ.
- **Upper bound.** Prop. 2.2 gives C_span(Λ) ≤ 2C(⌊log₂Λ⌋ + 1) ≤ 2C_HL(1 + (4/3) ln(4(log₂Λ + 1))) = O(log log Λ).
- **Lower bound.**
  - The F1 configuration uses λ_t = 2^{−t}, t = 0..T. Both E_0 and E_T are nonempty dyadic intervals, so its span is
    exactly 2^T.
  - Given Λ with log₂log₂Λ ≥ 35, let m = ⌊(log₂log₂Λ − 29)/6⌋ ≥ 1. Then 2^T < 2^{2^{6m+29}} ≤ Λ, so the configuration is
    admissible.
  - Its weak ratio is ≥ 9.375·10⁻⁸·m > 9.375·10⁻⁸·(log₂log₂Λ − 35)/6.
  - Hence C_span(Λ) ≥ 1.5625·10⁻⁸ log₂log₂Λ − 5.47·10⁻⁷ for all Λ. The bound is trivial when its right side is negative.
- **Order.** C_span(Λ) ≍ log log Λ. This settles NOTE §4(e) item 2, which had the order between log log log Λ and
  log log Λ.
- **Note.** In the span version the extra f_k with f_k = 0 must not enlarge the span. Set their λ_k = 1, as allowed since
  they contribute nothing.

## 3. What I tried in order to break F1

| Attack | Result |
|---|---|
| Is a sup with x-dependent a allowed? Does a*'s dependence on digits after level j invalidate (3.1)–(3.2) or Lemma 3.1? | No (§2.2). All three are pointwise in x and in a; future dependence only selects the label. |
| Is Lemma 3.2(i) used outside its hypotheses? | Its statement assumes adapted a, but only its pointwise computation is used, which needs no hypothesis on a or G (R1). |
| Hidden independence across phases, or a hand-over chain as in Lemma 3.3? | None. G_k ⊃ E¹_k ∩ E²_k with E¹, E² independent *within* phase k. Across phases only EN is used. |
| Conditioning on events of small probability? | None. All probabilities are unconditional. |
| Selection bias ("pick the best diagonal, then use fixed-diagonal statistics")? | Not present. The law of y_j(a*) is computed from its explicit formula (§2.1). The fixed-diagonal walk statistics of Lemma 3.2(ii)–(iii) are not used. |
| Double counting of levels or diagonals | No: one diagonal, disjoint ranges [J_k, h_k]. |
| Integrality of z, a*, m_j | All integers for j ≤ J_{m+1} (L even, phase weights even). |
| Levels j > D, labels outside [0, T] | Only dropped (≥ 0) or zero on both sides of (3.1). |
| Phase k = m (no later phases) and k = 1 (many later phases) | Both extremes satisfy the bounds: exact window masses 0.244 and 0.1735. |
| Small m (pm/2 < 1) | Consistent (§2.5). |
| K counts labels: is T + 1 the right count? Does monotonicity in K hold? | Yes, and yes (§2.6). |
| Does F1 contradict a proved upper bound? | No. C7's tail bound 2·2^{−s/(3+(8/3)ln 4K)} with s = 7.5·10⁻⁶m and ln 4K ≈ 4.2m is ≈ 2, so vacuous. The weak-L¹ sum bound (1 + (4/3)ln 4K)/s is also vacuous. A Garsia–Neveu exponential tail for each *fixed* offset, union-bounded over ≈ 2^{6m} offsets, allows 𝒮 = O(m). So the "log log" heuristics of constructor_A (Remark 3.7, after Cor. 4.1) and of the blind reconstruction (§5 there) rest on adapted or fixed offsets and do not apply to a hindsight offset. |
| Arithmetic of every constant | 40-digit check (§5.1); three cosmetic slips (§4). |

Why the earlier heuristic failed, in one sentence. A hindsight diagonal is anchored at the end (y_{J_{m+1}} = 0). Its
position at the start of phase k is −(J_{m+1} − J_k) − Σξ, with mean ≈ −(4/3)n_k and standard deviation ≈ 1.03n_k. That is of
the order of the phase-k window, so it enters the window with probability bounded below in **every** phase, with no
hand-over from the previous phase required.

## 4. Issues

Fixes (all cosmetic; the statement and final constants are unchanged):
- **F-1** (§6 Step 2, "Var Q_k ∈ [0.99, 1.0567]·n_k²").
  - With the rounded upper end, the window length bound is 1/√1.0567 = 0.972801 < 0.97281.
  - Replace by "Var Q_k ∈ [0.99, 0.99 + 1/15)·n_k²". Then the length is > 0.9728167 ≥ 0.97281, as used.
- **F-2** (§6 Step 2, "0.97281·φ(1.8326) = 0.072388"). Replace by "≥ 0.0723879". Then
  P(E¹_k) ≥ 0.0723879 − 0.0008016 = 0.0715863 ≥ 0.07158, and the rest is unchanged.
- **F-3** (§6 Step 4, "C(K) ≥ 1.34·10⁻⁸ log₂K"). Replace by "≥ 1.339·10⁻⁸ log₂K" (= 9.375·10⁻⁸/7 = 1.33929·10⁻⁸). The next
  equality, "= 1.93·10⁻⁸ ln K", is correct, since 1.33929/ln 2 = 1.93218.

Remarks (no change needed for validity):
- **R1.** In Step 1, cite "the pointwise computation in the proof of Lemma 3.2(i)" rather than the lemma, because the
  lemma's hypotheses (𝓕_{J_k}-measurable a, G ∈ 𝓕_{J_k}) fail for a*. The computation needs neither.
- **R2.** §6 "Checks of F1" reports P(G_k) ∈ [0.32, 0.47] at m = 1..3 (exact walks). My runs give lower values, with good
  agreement among the three methods:
  - grid-resolved: 0.30–0.40;
  - conservative: 0.30–0.40;
  - step-by-step exact walks: 0.31–0.41.

  A Gaussian computation without the intra-window walk gives 0.44 for k = m. So 0.47 looks slightly high. This is evidence
  only and irrelevant to the proof.
- **R3.** The constants are crude but correct. Using the exact window mass 0.1735 would give P(G_k) ≥ 0.129. Using more
  of each phase would raise γ. Not needed for the order.
- **R4.** F1 gives only measure ≥ p/2 = 0.025 for {𝒮 ≥ γpm/2}. That suffices for weak type. The stronger
  "|{𝒮 ≥ cm}| → 1" remains unproved (numerically it holds: §5.5). It is not claimed.

## 5. Independent numerics (evidence only; code in `/tmp/f1audit/`)

1. **`f1_constants.py`: every F1 constant at 40 digits (mpmath).**
   - All pass except the three cosmetic slips F-1 to F-3.
   - Exact worst-case window mass of E¹_k (m ≤ 80) minus the exact Berry–Esseen term: 0.1735.
   - T + 1 ≤ 2^{6m+29} in exact integers for m ≤ 30. m ≥ log₂K/7 holds on [245, 5000).
2. **`f1_realparam_mc.py`: real parameters (s_k = 1000·2^{2m−k}), m = 1, 2, 3, 4, 6, 8, 10 (3000–20000 paths).**
   - Method: partial sums sampled exactly at grid points (binomial increments). G_k is evaluated on the grid and with a
     conservative 4-standard-deviation margin. A step-by-step exact check was done for (m,k) = (1,1), (2,2), (2,1), (3,3).
   - P(G_k), conservative: 0.28–0.40 in every phase and every m (proof: ≥ 0.0536). Step-by-step exact: 0.403, 0.410, 0.313,
     0.398.
   - P(E¹_k) = 0.16–0.26 (proof ≥ 0.0716); P(E²_k) = 0.90–0.93 (proof ≥ 0.75).
   - Local-CLT proxy of the a*-gain over the first ηn_k levels: minimum on G_k = 0.0027 (proof: ≥ 3·10⁻⁴).
   - Over a whole phase the proxy gain is 0.31–0.35 for k < m and 0.53 for k = m. Total a*-gain/m = 0.53, 0.44, 0.40, 0.38,
     0.36, 0.35, 0.345.
   - N/m ≈ 0.31. P(N ≥ 0.025m) increases from 0.39 (m = 1) to 0.96 (m = 10).
3. **`lemma31_check.py`: Lemma 3.1 exactly at the real parameters, m = 1 and 2.**
   - Exact finite sums of binomial probabilities. All k, i ∈ {0, ηn_k/2, ηn_k}; 90 integers z per case, including the
     window edges and 6 residues modulo the phase lattice.
   - min π_j(z)√V_j = 0.2420 = φ(1) in every case (claim ≥ 1/32 = 0.03125); max 0.3989. No lattice oscillation.
4. **`f1_exact_toy.py`: exact toy constructions** (s_k = s_1 2^{1−k}, n_k = s_k², weight 2s_k, then L unit digits).
   - Exact π_j, computed in centred coordinates by binomial-pair tables and FFT correlation (truncation at 8.5 standard
     deviations).
   - The full diagonal profile includes the tail levels and the levels j ≥ D. This gives the exact 𝒮 = sup_a, and the
     per-phase gain of a*.
   - **Validated** against brute-force enumeration of all 2^24 leaves (`brute_validate.py`, s = (4,2), L = 4, 12 points):
     S(a*), per-phase gains and sup agree to 4.4·10⁻¹⁶.
   - Results, 300 points each:

| family | m | per-phase a*-gain (k = 1..m) | P(G_k) | mean 𝒮 | mean S(a*)/𝒮 |
|---|---|---|---|---|---|
| s_m = 16, L = 4096 | 1 | 0.461 | 0.40 | 1.578 | 0.62 |
| | 2 | 0.346, 0.458 | 0.30, 0.40 | 1.772 | 0.74 |
| | 3 | 0.328, 0.348, 0.469 | 0.32, 0.35, 0.42 | 2.051 | 0.80 |
| | 4 | 0.323, 0.324, 0.347, 0.470 | 0.30, 0.27, 0.34, 0.40 | 2.341 | 0.84 |
| s_m = 8, L = 1024 | 1 | 0.424 | 0.43 | 1.602 | 0.60 |
| | 3 | 0.332, 0.346, 0.425 | 0.35, 0.37, 0.40 | 1.963 | 0.82 |
| | 5 | 0.317, 0.317, 0.321, 0.353, 0.424 | 0.31, 0.30, 0.25, 0.33, 0.45 | 2.575 | 0.87 |

   - The a*-gain per early phase is stationary, ≈ 0.32. 𝒮 grows by 0.12–0.19 with the second phase and by 0.25–0.33 with
     each later one, and a* takes a growing share.
   - The a*-gain is 0.44–0.56 on G_k and 0.26–0.41 off G_k. So the terminal diagonal also gains outside the proof's good
     event; no selection effect.
   - The toys do not satisfy Lemma 3.1's hypothesis √L = 18s_1. They test the mechanism, not the lemma.
5. **`f1_scalefree.py`: scale-free (s_k → ∞) Brownian model of the phases, m up to 128.**
   - In units of n_k: Y_k(θ) = Y_k(1) − (1−θ) − (W(1) − W(θ)); σ_k² = 1 − θ + Σ16^{−q} + tail; Y_k(1) = Y_{k+1}(0)/4;
     Y_m(1) = 0.
   - a*-gain per phase at the printed phases: 0.29–0.35 at k = 1 and k = m/2 (sampling noise around 0.32), 0.34–0.36 at
     k = m − 1, ≈ 0.52 at k = m.
   - a*-total/m = 0.381, 0.347, 0.335, 0.324, 0.317, 0.320 for m = 4, 8, 16, 32, 64, 128. The 10% quantile/m rises from 0.24
     to 0.29 (concentration).
   - P(G_k) ≈ 0.30. P(N ≥ 0.15m) = 0.77, 0.74, 0.88, 0.96, 1.00, 1.00.
   - Multi-resolution supremum over diagonals (m ≤ 32): 𝒮_model/m = 0.40, 0.35, 0.34, 0.325, with the share of a* rising
     0.93 → 0.99. So in this construction 𝒮 ≍ m ≍ log K, and the terminal diagonal is essentially optimal.

These numerics prove nothing. They support every step of F1 and indicate that the proof's constants are pessimistic by
factors of about 5 (P(G_k)) and 10³ (γ).

## 6. Consequences for the ledger (if the blind reconstruction also passes)
- C4 is upgraded to **c ln K − C′ ≤ C(K) ≤ C_HL(1 + (4/3) ln 4K)**, with c = 1.9·10⁻⁸ and C′ = 10⁻⁵: C(K) ≍ log K.
- Span version: **C_span(Λ) ≍ log log Λ**, with lower bound 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷ (§2.7).
- C9 (lower side) is resolved. The "missing lemma" (re-capture after a failed phase) is not needed: the hindsight diagonal
  avoids hand-over altogether.
- The "log log K" statements become obsolete: NOTE status bullet, §4(c), §4(e) items 1–2, §5 second bullet;
  constructor_A Remark 3.7 (last bullets), the heuristic after Cor. 4.1, and §7 first bullet. The same applies to the
  blind reconstruction's remark that its stages are "the source of the log log". That is true of its construction, but
  not a limit of the problem.
- Apply fixes F-1 to F-3 to `audit_hostile.md` §6 when F1 is copied into a ledger proof.
