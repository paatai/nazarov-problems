# Hostile audit B: constructor_B.md (tilt inequality; N186, factory-moments)

Curated by Paata Ivanisvili

Audited file: `targets/factory-moments/constructor_B.md`, 144 lines, committed in c899c06c (2026-12-21 03:33 UTC),
SHA-256 prefix 09c877c9c581bfac. Role: hostile auditor (ROLES.md). Code and outputs: `code_hostile_B/`.
Notation as in constructor_B.md: θ0 = log(x0/(1−x0)), x_v = logistic(θ0+v), ψ(θ) = log(1+e^θ),
R(v) = ψ(θ0+v) − ψ(θ0) − x0 v, G(v) = f(x_v) − f(x0), T(n) = P_{x0}(N > n), M_n = E_{x0}[N 1{N ≤ n}],
q_m^b(p) = P_p(N = m, Y = b), Ψ_n^b = Σ_{m≤n} q_m^b, M_n^b = Σ_{m≤n} m q_m^b(x0).

## 0. Verdict

**Overall: VALID WITH FIXES.** I found no mathematical error. Every inequality was re-derived. The fixes are one
bookkeeping slip (Corollary 9 (iii)), the missing full proof of Corollary 9 (supplied in §8), the C^{1,1} step of
Corollary 10, the hypotheses of HNP Theorem 8 in the Remark, and wording. Exact numerical checks on 19 factories
(7 explicit, 12 random adaptive stopping trees; 20,900 cases) found no violation (§12).

**Novelty: largely anticipated.** A preprint posted on 12 December 2026, before this run, already contains the
moment consequences Corollaries 5–9 and the kink half of the Remark, in stronger forms (all orders; endpoints for
α < 1). It is C. D. Long, "Stopping-time moments of Bernoulli factories", hexagon:2612.01357v1, dated 11 December
2026 ([L], §11.1). The Lean archive [TT] contains Corollary 7 for 2α ∉ ℕ (§11.2). What remains new is the tilt
inequality itself (Theorem 3 and Corollary 4, and Lemma 2 in its general mean-zero form) and the explicit
second-difference inequality of Corollary 10. These give short, self-contained, independent proofs of the α < 1
interior statements of [L]. [L] is unrefereed; its disclosure says that the text is largely machine-generated and
that independent review of the proofs is pending. I did not audit [L]. Its key steps looked plausible on a first
reading (§11.1).

| Claim | Verdict | Novelty |
| --- | --- | --- |
| Lemma 1 (positive pieces) | VALID (recommended one-word clarification: auxiliary randomness independent of the p-coins) | standard |
| Lemma 2 (Jensen in the logistic tilt) | VALID | elementary; two-point log-convex form is used in [L] Lemma 2.6; general form not found |
| Theorem 3 (tilt inequality) | VALID | not found in any examined source |
| Corollary 4 (local error ≤ 6B) | VALID | not found |
| Corollary 5 (pointwise necessary condition, α < 1) | VALID | content anticipated by [L] Thm 2.1 (all α > 0, other error functional); new proof |
| Corollary 6 (uniform version) | VALID | anticipated by [L] Prop 2.4 (closed interval for α < 1) |
| Corollary 7 (cusps fail (P_α), α < 1) | VALID WITH FIXES (wording of what it settles; credit) | anticipated by [L] Thm 2.1 (all α ∉ ℕ) and, for 2α ∉ ℕ, by [TT]; new short proof |
| Corollary 8 ((P) not characterized by (E_k)) | VALID | anticipated by [L] Prop 2.8 (all α > 0) |
| Corollary 9 ("only if" half, interior, α < 1) | VALID WITH FIXES ((a), (b) true; full proof supplied in §8; bookkeeping slip in (iii)) | (b) anticipated and strengthened by [L] Prop 2.4; (a) follows from [L] Thm 2.1 plus the telescoping step in [L] Prop 2.4 |
| Corollary 10 (E N < ∞ ⇒ second-difference bound; (U_1) ⇒ C^{1,1}) | VALID WITH FIXES (C^{1,1} step; comparison wording) | explicit inequality appears new; qualitative (U_1) ⇒ C^{1,1} is superseded by [L] Prop 2.4 (C^2 in the interior), if [L] is correct |
| Remark (kink critical at α = 1/2) | VALID WITH FIXES (hypotheses of HNP Thm 8; α-dependence of the factory) | kink half anticipated by [L] Thm 2.1 (α = 1/2); not in [TT] |

## 1. Lemma 1 and the model — VALID

Model attack. B's §0 model has p-coin tosses X_1, X_2, ..., auxiliary randomness U whose law does not depend on p,
a stopping time N = number of p-tosses (N = 0 allowed), P_p(N < ∞) = 1 and P_p(Y = 1) = f(p) on (0,1). The proof
of Lemma 1 ("probability over the auxiliary randomness only, for the algorithm fed with ε") tacitly uses that U is
independent of (X_i). That is the standard meaning of auxiliary randomness.

- **Recommended clarification L1 (one word, not a gap).** Write "auxiliary randomness, independent of the p-coin
  tosses". Then {N = m, Y = b} ∈ σ(U, X_1..X_m), and
  q_m^b(p) = Σ_{w ∈ {0,1}^m} P(U ∈ A_{m,b,w}) p^{|w|}(1−p)^{m−|w|}, so c^b_{m,k} = Σ_{|w|=k} P(U ∈ A_{m,b,w}) ∈ [0, C(m,k)].
- HNP's round model is covered: the fair tosses are part of U, and rounds = p-tosses.
- N = 0 is harmless (q_0^b is a constant). The values f(0), f(1) are never used, since x_v ∈ (0,1) for every real v.

Free generalizations, optional:
- Theorem 3 does not need P(N < ∞) = 1 if T(n) := P_{x0}(N > n) counts N = ∞. At x_v the proof uses only
  f(x_v) = P(Y=1) ≥ Ψ_n^1(x_v) and 1 − f(x_v) ≥ P(Y=0) ≥ Ψ_n^0(x_v). At x0 it uses Ψ_n^1(x0) ≥ f(x0) − T(n) and
  Ψ_n^0(x0) = P(N ≤ n) − Ψ_n^1(x0) ≥ 1 − f(x0) − T(n).
- If the factory is exact only on an interval I ∋ x0, Theorem 3 holds for every μ with x_v ∈ I for μ-a.e. v.

## 2. Lemma 2 — VALID

The identity x_v^k(1−x_v)^{m−k} = x0^k(1−x0)^{m−k} exp(v(k − m x0) − mR(v)) holds because x_v^k(1−x_v)^{m−k} =
e^{k(θ0+v)}/(1+e^{θ0+v})^m and ψ'(θ0) = x0. The weights w_k = c_k x0^k(1−x0)^{m−k} are nonnegative.
Integrability for Jensen: μ has finite variance, so v ∈ L^1(μ), and 0 ≤ R(v) ≤ v²/8 (ψ'' = x(1−x) ≤ 1/4), so
h_k(v) = v(k − m x0) − mR(v) ∈ L^1(μ). Unbounded support is therefore fine. Jensen gives
∫ e^{h_k} dμ ≥ e^{∫h_k dμ} = e^{−m∫R dμ} ≥ e^{−mσ²/8}. So the sharper bound ∫q(x_v)dμ ≥ e^{−m∫R dμ} q(x0) also holds.
Sharpness: at x0 = 1/2, q = p^{m/2}(1−p)^{m/2}, μ = (δ_v + δ_{−v})/2, the ratio tends to 1 as v → 0 (§12), so
1/8 cannot be lowered. Negative controls (§12): the inequality fails with one negative Bernstein coefficient, and
fails for μ with nonzero mean. Both hypotheses are essential.

## 3. Theorem 3 — VALID

Every step re-derived:
1. Ψ_n^b is a finite sum of positive pieces. Lemma 2 and e^{−x} ≥ 1 − x give
   ∫Ψ_n^b(x_v) dμ ≥ Ψ_n^b(x0) − (σ²/8) M_n^b.
2. f(x_v) ≥ Ψ_n^1(x_v), and Ψ_n^1(x0) = f(x0) − P_{x0}(N > n, Y = 1) ≥ f(x0) − T(n).
   The Y = 0 side uses Ψ_n^0(x0) = 1 − f(x0) − P_{x0}(N > n, Y = 0) ≥ 1 − f(x0) − T(n), as B writes.
3. Hence −P_{x0}(N>n, Y=1) − (σ²/8)M_n^1 ≤ ∫F dμ − F(0) ≤ P_{x0}(N>n, Y=0) + (σ²/8)M_n^0, which implies the
   claim, since M_n^0, M_n^1 ≤ M_n.

The display above is a free sharpening (split by output). The identity M_n ≤ E[N ∧ n] = Σ_{m<n} T(m) used later
is correct. Exact checks: 20,900 (factory, x0, n, μ) cases, 0 failures for the theorem and for both one-sided
intermediate inequalities, largest lhs/rhs = 0.4996 (§12).

## 4. Corollary 4 — VALID

The two-point measure (wδ_v + vδ_{−w})/(v+w) has mean 0 and variance vw. (†) is therefore correct, and so is
|a − S(−σ)| ≤ 2B/σ. All four cases are correct; the pairs used, (v,σ), (v,σ²/v), (σ,σ²/v), (σ,w), (σ²/w,w) and
(σ²/w,σ), all satisfy vw ≤ σ². Case (iv): |S(−w) − a| ≤ B(w/σ² + 1/w) + B(w/σ² + 1/σ) + 2B/σ = B(2w/σ² + 1/w + 3/σ)
≤ 6Bw/σ² for w ≥ σ. The constant 6 is correct. Numerically, with the constructor's slope a = S(σ), e/(6B) ≤ 0.089
on all tested factories.

## 5. Corollaries 5 and 6 — VALID

Checked: 6·(σ²/8) = 3/4. For α < 1 and m ∈ [2^{j−1}, 2^j), m^{α−1} ≥ 2^{j(α−1)} and T(m) ≥ T(2^j), which gives
2^{jα}T(2^j) ≤ 2Σ_{2^{j−1} ≤ m < 2^j} m^{α−1}T(m). Next, Σ_{j: 2^j > m} 2^{−j(1−α)} ≤ C_α (m+1)^{α−1}.
Finally E N^α = Σ_m((m+1)^α − m^α)T(m) ≥ α Σ_m (m+1)^{α−1}T(m). x0 enters only through T and M_n, and
R ≤ v²/8 for every θ0, so C_α does not depend on x0 (Corollary 6).

## 6. Corollary 7 — VALID WITH FIXES (wording, credit)

Even cusp: at v = ±σ the weight is 1/2, so e ≥ max(|G(σ) − aσ|, |G(−σ) + aσ|)/2 ≥ |G(σ) + G(−σ)|/4. Since
x_{±σ} − x0 = ±x0(1−x0)σ(1 + O(σ)), we get G(σ) + G(−σ) = 2c(x0(1−x0)σ)^{2α}(1 + O(σ)), which is at least
|c|(x0(1−x0))^{2α}σ^{2α} for small σ. This includes 2α = 1 (kink).
Odd cusp: x_{σs} − x0 = x0(1−x0)σs(1 + O(σ)) uniformly for |s| ≤ 2, so G(σs) = Cσ^{2α}(g(s) + O(σ)) uniformly.
Writing aσ = bCσ^{2α} gives e ≥ |C|σ^{2α}(κ − O(σ)). κ > 0: the max is convex in b and → ∞ as |b| → ∞; it
vanishes only if g is linear on [−2,2], i.e. 2α = 1. Numerically, κ(α) > 0 for all tested α ≠ 1/2, and
κ ≈ 6·10^{−4} at α = 0.499. Also, e/σ^{2α} is stable in σ and above the claimed bounds (§12).

- **Fix C7a (what is settled).** Corollary 7 settles the instance "does the cusp f_0 satisfy (P_α) for
  0 < α < 1?" (sheet, "Still open"; manuscript Question 3, first part). It does not settle the characterization of
  (P), and the text should not suggest that it does.
- **Fix C7b.** Say why f_0 is a factory function: f_0 is continuous with values in [1/2, 1/2 + c4^{−α}] ⊂ (0,1)
  (Keane–O'Brien).
- **Fix C7c (credit).** [L] Theorem 2.1 already states the even cusp for every positive non-integer α, with no
  uniformity assumption. Its general statement gives the odd cusp by the same rescaling, because
  E_q(|t|^{2α} sign t; [−1,1]) > 0 when 2α is not an odd integer. [TT] covers 2α ∉ ℕ for any α, through one-sided
  power targets (§11.2).

## 7. Corollary 8 — VALID

f_1 (sheet item (2); VERIFIED per paper/factory-moments/STATUS.md) satisfies (U_α), hence (P_α). f_0 with c as in the
manuscript's Corollary C1 fails (P_α) by Corollary 7, and E_k(f_0) ≤ E_k(f_1) with both ≍ k^{−2α} (Proposition C,
Corollary C1, verified). So no monotone or ≍-invariant condition on (E_k) characterizes (P_α), 0 < α < 1.
Credit: [L] Proposition 2.8 proves the same separation for every α > 0, including integers, with f_0 = 1/2 + c(x−1/2)_+^{2α}.

## 8. Corollary 9 — statements (a), (b) TRUE; VALID WITH FIXES (complete proof below)

Fix 0 < α < 1, q ≥ 1, M ≥ 2, δ ∈ (0,1/2], p ∈ [δ, 1−δ]. Since e_n decreases in q, take q = 1. Put σ_ℓ = 2^{−ℓ/2},
E_ℓ = e(f;p;σ_ℓ) and K = Σ_ℓ 2^{ℓα}E_ℓ. By Corollary 5, K ≤ C_α(1 + E_pN^α); by Corollary 6, sup_p K ≤ C_α(1 + sup E N^α).

*Slopes.* a ↦ sup_v |G(v) − av|/(1+v²/σ²) is finite (|G| ≤ 1), convex and coercive, so a minimizer a_ℓ exists
(a near-minimizer with E_ℓ replaced by 2E_ℓ would do). Comparing ℓ and ℓ+1 at v = σ_{ℓ+1}:
|a_ℓ − a_{ℓ+1}|σ_{ℓ+1} ≤ E_ℓ(1 + 1/2) + 2E_{ℓ+1}. At v = 1: |a_0| ≤ 1 + 2E_0. Hence
|a_ℓ| ≤ 1 + 2E_0 + C Σ_{i≤ℓ+1} 2^{i/2}E_i ≤ C(1 + K 2^{ℓ(1/2−α)_+}).

*Test polynomial.* P(y) = f(p) + a_ℓ (y−p)/(p(1−p)). With v(y) = θ(y) − θ0,
f(y) − P(y) = [G(v) − a_ℓ v] + a_ℓ[v − (y−p)/(p(1−p))].
- Near region |y−p| ≤ p(1−p)/2. There y ∈ [δ/2, 1−δ/2], θ'(p) = 1/(p(1−p)) and |θ''| ≤ C_δ, so |v| ≤ C_δ|y−p|
  and |v − (y−p)/(p(1−p))| ≤ C_δ(y−p)². Hence |f(y) − P(y)| ≤ E_ℓ(1 + C_δ(y−p)²/σ_ℓ²) + C_δ|a_ℓ|(y−p)².
- Far region. |f(y) − P(y)| ≤ 1 + C_δ|a_ℓ|. This includes y ∈ {0,1} if f is defined there, since |f| ≤ 1.

*Weights.* Put Δ = Δ_{2^ℓ}(p) = max{(p(1−p)2^{−ℓ})^{1/2}, 2^{−ℓ}}. The only property needed is **Δ ≤ σ_ℓ for all ℓ
and all p**. Writing t = |y−p|/Δ and using M ≥ 2:
- (1 + (y−p)²/σ_ℓ²)(1+t)^{−M} ≤ (1+t²)(1+t)^{−M} ≤ 1;
- (y−p)²(1+t)^{−M} ≤ Δ² sup_t t²(1+t)^{−M} ≤ Δ² ≤ 2^{−ℓ};
- in the far region, (1+t)^{−M} ≤ (2Δ/(p(1−p)))^M ≤ C_δ 2^{−ℓM/2}.

Therefore e_{2^ℓ}(f;p) ≤ C_δ(E_ℓ + |a_ℓ|2^{−ℓ} + (1+|a_ℓ|)2^{−ℓM/2}).

*Summation.* Σ_ℓ 2^{ℓα}(|a_ℓ|2^{−ℓ} + (1+|a_ℓ|)2^{−ℓM/2}) ≤ C Σ_ℓ [(1+K)2^{ℓ(α−1)} + K2^{−ℓ/2}] ≤ C_α(1+K).
This uses α − 1 + (1/2−α)_+ ≤ max(α−1, −1/2) < 0. Hence Σ_ℓ 2^{ℓα}e_{2^ℓ}(f;p) ≤ C_{α,δ}(1 + K), which gives
(a) pointwise and (b) uniformly on [δ, 1−δ]. ∎

- **Fix C9a.** Replace "Δ = Δ_{2^ℓ}(p) ≍_δ σ_ℓ (ℓ large)" by "Δ_{2^ℓ}(p) ≤ σ_ℓ for every ℓ and p". Only this is
  used, and it holds without "ℓ large".
- **Fix C9b.** In (iii) the terms are O((1+K)2^{ℓ(α−1)} + K2^{−ℓ/2}), not O(2^{ℓ(α−1)} + K2^{−ℓ/2}): the K2^{ℓ(α−1)}
  term is missing when α ≥ 1/2. This does not affect summability.
- **Fix C9c.** Replace the "proof sketch" by the proof above and state the dependence
  Σ_ℓ 2^{ℓα}e_{2^ℓ}(f;p) ≤ C_{α,δ}(1 + E_pN^α).
- Endpoints. The argument genuinely fails near p ∈ {0,1}: the logistic scale √(p(1−p))σ loses against Δ_n(p) ≈ 1/n,
  and C_δ blows up. B's parenthesis "(The endpoints are not covered.)" is correct. [L] Proposition 2.4 claims the
  uniform statement on the whole closed interval for α < 1 by a different argument.

## 9. Corollary 10 — VALID WITH FIXES

As n → ∞ in Theorem 3, T(n) → 0 and M_n ↑ E_{x0}N. With μ = (δ_v + δ_{−v})/2 this gives
|Φ(θ0+v) + Φ(θ0−v) − 2Φ(θ0)| ≤ v² E_{x0}N/4. This bound is checked numerically; the largest ratio is 1/3 (§12).
- **Fix C10a (the C^{1,1} step).** "Mollify ... let ε → 0" needs a compactness step. Either use Arzelà–Ascoli:
  |Φ_ε'(θ)| ≤ 2 sup|Φ| + K/8 by Taylor on [θ, θ+1], and Φ_ε' is K/4-Lipschitz. Or, more simply: the hypothesis
  makes Φ + Kθ²/8 midpoint-convex and Φ − Kθ²/8 midpoint-concave, and both are continuous. So Φ is semiconvex and
  semiconcave with constant K/4, hence C^{1,1} with Lip(Φ') ≤ K/4.
- **Fix C10b (comparison wording).** The hypotheses differ from HNP's. (U_1) gives tails ≤ K/n by Markov, i.e. rate
  ≍ Δ_n² only on compacts. Say "a strictly stronger conclusion than the Lipschitz conclusion of Nacu–Peres and than
  'f' in the Zygmund class'", not "slightly sharper in form".
- Credit/novelty. The first-order analogue is Mendo's Theorem 3 (sequential Cramér–Rao, for fast factories):
  E_pN ≥ f'(p)²p(1−p)/(f(p)(1−f(p))). The explicit second-order inequality with linear dependence on E_{x0}N, no
  fastness assumption and constant 1/4 was not found anywhere. The qualitative consequence (U_1) ⇒ C^{1,1} on
  compacts is superseded, if [L] is correct. [L] Proposition 2.4 with α = 1, q = 2 gives
  sup_{p∈[δ,1−δ]} Σ_n n e_n(f;p) < ∞. That means summable local quadratic errors, hence f ∈ C²(0,1) by the
  standard telescoping of best local quadratics.

## 10. Remark (kink) — VALID WITH FIXES

The first half is Corollary 7's even case with 2α = 1. It extends to any f with f'(x0+) ≠ f'(x0−), because then
G(σ) + G(−σ) ≥ cσ. For the second half:
- **Fix R1.** HNP Theorem 8 needs f: [0,1] → (0,1) in C^β[0,1], β ∉ ℕ. So assume f is Lipschitz on all of
  [0,1] with values in (0,1); "a kink at x0" is not enough.
- **Fix R2.** "E_pN^α < ∞ for all α < 1/2 uniformly" should read "for each α < 1/2 there is a factory
  (depending on α, through β ∈ (2α,1)) with sup_p E_pN^α < ∞".
- Credit: the kink obstruction E_{x0}N^{1/2} = ∞ is the case α = 1/2 of [L] Theorem 2.1. It is not in [TT]
  (β = 1 is excluded there).

Section 7 of constructor_B.md (credit) must be rewritten to cite [L], [TT] and Mendo; see §11.

## 11. Literature and novelty

Searched: arXiv API (query "Bernoulli factory", by date), a citation-index query for works citing HNP
(arXiv:0808.1936), and web searches for moment lower bounds, cusps, change of measure/tilting and sequential
Cramér–Rao for Bernoulli factories. I also re-used the citing-works lists (HNP, Nacu–Peres) of the first hostile
audit (audit_hostile.md §10). I read the issue #1 manuscript and the five [TT] files, plus
NativeBernoulliFactoryCriticalMoment.lean from [TT]. In this session the arXiv API was rate-limited and the
citation-index query returned nothing; the web searches were productive.

### 11.1 [L] — the main prior work

C. D. Long, *Stopping-time moments of Bernoulli factories*, hexagon:2612.01357v1, dated 11 December 2026 (posted
12 December 2026), [abstract](https://hexagonmath.org/abs/2612.01357v1), [pdf](https://hexagonmath.org/pdf/2612.01357v1).
It responds to this project's 8 December manuscript (its reference [2]: "Theorems A and B, Conjecture D and the
four final questions"). Model: adaptive stopping, free auxiliary randomness, T = number of input tosses
(T = 0 allowed). The author says the arguments also work in HNP's paired-toss model. Claims relevant to B:

- **Thm 2.1 (pointwise).** If E_pT^α < ∞ at one p ∈ (0,1), the factory is exact near p, q+1 > 2α and H > 0, then
  Σ_{n dyadic} n^α E_q(f; [p − HΔ_n(p), p + HΔ_n(p)]) < ∞. Consequently, for every positive non-integer α the cusp
  1/2 + c|x−p|^{2α} has infinite α-moment at p for every exact factory. Proof: Cauchy–Schwarz on the likelihood
  ratio of the event {T > n}, R_n(y) ≤ (1 + (y−p)²/(p(1−p)))^{n/2}(R_n(p)R_n(z))^{1/2}; absorption over dyadic n;
  complex-circle bounds |P(z)| ≤ s^m P(|z|/s) for nonnegative Bernstein coefficients; Cauchy estimates.
  This implies B's Corollaries 5 and 7, including the odd cusp, and the kink half of the Remark, for all
  non-integer α. It also covers the sheet's open item "cusp for α ≥ 1 with 2α ∉ 2ℕ".
- **Prop 2.4 (uniform).** If sup_p E_p(1+T)^α = K < ∞ then sup_{0<p<1} Σ_{n: np(1−p) ≥ 1} n^α e_n(f;p) ≤ C_{q,α}K.
  For 0 < α < 1 this holds with all dyadic n and the supremum over the closed interval. This contains B's
  Corollaries 6 and 9(b), with endpoints. Its proof bounds e_n(f;p) ≤ C_q Σ_{m≤n}(m/n)^{q+1}b_m by telescoping local
  best approximants, pointwise in p. Combined with Thm 2.1 this gives B's 9(a).
- **Thm 2.2.** For every α ≥ 1 the necessity in Conjecture D fails, by endpoint examples.
  **Thm 2.5 / Prop 2.7.** Sufficiency fails for every α > 0, including on a residual set inside the interval.
  **Prop 2.8.** The separation f_0, f_1 holds for every α > 0 (contains B's Corollary 8).
  **Prop 2.3.** Answers the manuscript's Question 4.
- **Lemma 2.6.** Uses exactly B's mechanism in two-point form: θ ↦ e^{n_0ψ(θ)}R_{n_0}(ψ'(θ)) is a nonnegative
  combination of exponentials, hence log-convex, with ψ'' ≤ 1/4.

Nowhere in [L] is the tilt inequality for f itself (B's Theorem 3, with T(n) + σ²M_n/8), nor B's Corollary 4, nor
the explicit second-difference bound of Corollary 10. Status: unrefereed. Its disclosure states that the text is
largely machine-generated and that independent review of the proofs is pending. I checked the Cauchy–Schwarz
identity of Thm 2.1: the squared likelihood ratio times the p-law equals the z-law times
(1 + (y−p)²/(p(1−p)))^n. I did not audit the rest. **Recommendation:** the project must cite [L] and audit
Thm 2.1, Prop 2.4, Thm 2.2, Thm 2.5 and Prop 2.8 before claiming any of these items. Together they would close
most of the sheet's "Still open" list.

### 11.2 [TT] — what the Lean statements claim

[TT] is the public Lean archive github.com/the-omega-institute/trureturing (files committed 2026-10-12, automated
and unrefereed). Local copies are in /tmp/tt. They were not compiled; the imports StoppedLikelihoodAbsorption and
SeededBernoulliFactoryExecution are missing locally. No `sorry`, `axiom` or `admit` occurs in the five files.

- Model, all files: Law ν p = ν ⊗ Bernoulli(p)^ℕ. A private seed is visible at time 0 (free auxiliary randomness,
  independent of the coins). M is a stopping time of the seeded filtration and the cost is M (input tosses, M = ⊤
  allowed). The output is an event s in the stopped σ-algebra. This is B's general model.
- `bernoulli_logarithmic_common_endpoint_charge` (BernoulliCommonEndpointCharge.lean) is the general form. Fix
  p₀ ∈ (0,1) and a one-sided window p = p₀(1 − h/C), h ∈ (0, 1/4], left of p₀. Let G be any target with a
  one-sided 2m-th forward-difference signal |Δ^{2m}_{ρ/√n} G| ≥ S n^{−a} at dyadic n, with a < m. Suppose the
  procedure is δ-accurate for G on the window. Then E_{p₀}M^a ≥ k(S, m, a, p₀) log(1/δ). The calculus hypothesis
  is about the factory's truncated output and is discharged by BernoulliStoppedCoefficientBudget.lean.
- `bernoulli_power_target_logarithmic_endpoint` / `_uniform_cost` specialize this to G(h) = (1−h/C)/(2B) − h^β/16,
  i.e. affine(p) − const·(p₀ − p)^β, with β > 0, β ∉ ℕ, m > β/2. The conclusion is E_{p₀}M^{β/2} ≥ k log(1/δ),
  with the cost measured at the window endpoint p₀; the uniform version has the supremum of the cost over the
  window. Exactness (δ → 0) forces E_{p₀}M^{β/2} = ∞.
- `bernoulli_stopped_moment_bound` (SeededBernoulliStoppedMoment.lean): for a stopping time τ ≤ n and
  |p − p₀|√n/(p₀(1−p₀)) ≤ c_m (an explicit tiny constant), E_pτ^m ≤ 2E_{p₀}τ^m for integer m ≥ 1. This is moment
  transfer inside a 1/√n window by likelihood-ratio absorption, not a tilt inequality for outputs.
- BernoulliStoppedCoefficientBudget.lean: two-sided derivative budgets for stopped output probabilities via
  elementary symmetric polynomials of centered bits and stopped score moments.
- NonintegerForwardDifferenceSignal.lean: Δ^{2m}(u^β)(1) ≠ 0 for β ∉ ℕ, affine functions have zero 2m-th
  differences, and scaling.
- NativeBernoulliFactoryCriticalMoment.lean is cited by the issue #1 manuscript and was read additionally. It
  treats a two-source, two-cell output family and gives a uniform (supremum over worlds) log(1/δ) bound for
  β ∉ ℕ. It does not affect the comparison.

Comparison with B:
- (a) **Theorem 3.** [TT] has no tilt inequality for output probabilities with the error T(n) + σ²M_n/8. Its
  change-of-measure tools are window-restricted moment transfer and derivative budgets with very large constants.
- (b) **Corollary 7.** Applying the general theorem to G(h) = c(p₀h/C)^{2α} (one side of B's even or odd cusp)
  gives E_{x0}N^α = ∞ whenever 2α ∉ ℕ, for every α, using only target values on one side. So [TT] anticipates
  Corollary 7 except the kink (2α = 1). It also covers α ≥ 1 with 2α ∉ ℕ, but not 2α odd; [L] covers those.
- (c) **Corollary 9.** [TT] has no local approximation sums, and its one-sided anchored differences cannot see
  kinks, so it does not imply Corollary 9.
- (d) **Corollary 10.** The uniform C^{1,1} conclusion follows from [TT]'s m = 1 derivative budget in a few lines
  (not stated in [TT]). The pointwise all-v inequality with constant 1/4 is not in [TT].

Given [TT] alone, what remains new in B is: Lemma 2 (general form), Theorem 3, Corollaries 4, 5, 6, 9 and 10, and
the kink half of the Remark. Given [TT] and [L] together, only Theorem 3, Corollary 4, Lemma 2 (general form) and
the explicit inequality of Corollary 10 remain new.

### 11.3 Other sources

- Issue #1 manuscript ([EDGE-Public, nonadaptive-bernoulli-moment-characterization](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/nonadaptive-bernoulli-moment-characterization/paper.en.md)):
  nonadaptive model only (budget drawn before any coin, independent of x). It says adaptive stopping is outside
  its Theorem M. It contains no tilt inequality and no pointwise adaptive bound.
- L. Mendo, [arXiv:1612.08923](https://arxiv.org/abs/1612.08923), Theorem 3: sequential Cramér–Rao (Wolfowitz),
  first order, for fast factories. Related to Corollary 10, but a different (first-order) statement.
- HNP [arXiv:0808.1936](https://arxiv.org/abs/0808.1936) (Thm 8; converse theorems) and Nacu–Peres
  [math/0309222](https://arxiv.org/abs/math/0309222) (Lipschitz necessity): tail-rate statements, no tilt inequality.
- Taylor [arXiv:2610.38964](https://arxiv.org/abs/2610.38964): uniform query tails, upper bounds. A related
  nonadaptive preprint ([DOI 10.5281/zenodo.25066607](https://doi.org/10.5281/zenodo.25066607), 10 December 2026)
  covers the nonadaptive model only.
- Sequential analysis (Wald, Lorden, Lai: exponential families, log-convexity of e^{nψ}·P): the mechanism is
  classical, but no statement of B's tilt inequality was found. **Assessment:** Theorem 3 is elementary and
  folklore-level in mechanism. It appears new as a stated inequality for Bernoulli factories. UNRESOLVED: a full
  search of the sequential-estimation literature (Bhattacharyya-type bounds for stopped samples) was not possible
  in the time budget.

## 12. Numerical checks (all in `code_hostile_B/`, Python 3 with numpy/scipy; outputs in `*_out.txt`)

1. `check_lemma2.py`: 20,000 random trials. Settings: m ≤ 79; random nonnegative coefficients with random
   sparsity; x0 uniform in (0,1) and near 0 and near 1; μ two-point, random atoms (re-centered), Gaussian
   (Hermite nodes), symmetric heavy-tailed with finite variance, or symmetric, at scales 10^{−3}..10.
   **0 failures** of either form. The smallest log-ratio in nontrivial trials is +3.7·10^{−8}.
   Sharpness ratios 1.216, 1.0017, 1.00002, 1.0000002 for v = 1, 0.3, 0.1, 0.03.
   Negative controls fail as expected: a negative coefficient (K = 5, 8) and a nonzero mean (ratio 0.35).
2. `check_thm3.py`: exact pieces P_p(N = m, Y = b) for 7 explicit factories plus 12 random adaptive stopping trees
   of depth 3–7. The explicit factories:
   - p², always two tosses;
   - p², stop at the first tail;
   - 1 − (1−p)², stop at the first head;
   - (1+p)/2 with N = 0 allowed;
   - (1+p)/2 in HNP's round model;
   - p/(1+p), von Neumann type with unbounded N (tail p^n exact);
   - 1/(2−p) with a fair-coin geometric budget, N = 0 with probability 1/2 (tail 2^{−n−1}p^n exact).

   Grid: x0 ∈ {0.02, 0.2, 0.5, 0.8, 0.97}, n ∈ {0,1,2,3,5,8,13,21,34,55}, 22 mean-zero measures.
   **Theorem 3: 0 failures in 20,900 cases** (tolerance 10^{−12}); the one-sided intermediate inequalities also hold.
   Factory identities hold to 2·10^{−16}. The largest lhs/rhs is 0.4996.
   **Corollary 4:** e(f;x0;σ) evaluated at a = S(σ) is at most 0.089·6B (σ ∈ {0.03, 0.1, 0.3, 1}, n ≤ 32).
   **Corollary 10:** |Δ²_vΦ(θ0)|/(v²E N/4) ≤ 1/3 for v ∈ (0, 30].
3. `check_cor7_cor9.py`:
   - κ(α) for α = 0.05 ... 0.99 is positive except at α = 1/2 (κ = 0.64, 0.20, 0.067, 6.2·10^{−4}, 0.14, 0.29
     at α = 0.05, 0.25, 0.4, 0.499, 0.75, 0.99).
   - e/σ^{2α} at σ = 2^{−j/2}, j ≤ 24, computed by linear programming (a grid supremum, so a lower bound for e).
     It is stable in j and above the asserted asymptotic bounds: even cusp 0.161 (α=0.3) and 0.093 (α=0.7);
     odd cusp 0.018 and 0.0051; kink 0.048. The bounds are 0.074, 0.043, 0.0088, 0.0020, 0.024.
   - Corollary 9: the ratio e_{2^ℓ}(f;p)/(E_ℓ + |a_ℓ|2^{−ℓ} + (1+|a_ℓ|)2^{−2ℓ}) (q = 1, M = 4) stays ≤ 0.39 for
     ℓ ≤ 20 in all five cases: smooth p/(1+p); even cusp at its vertex; odd cusp at its vertex; kink; smooth at
     p = 0.1. This illustrates step (ii) of §8.

## 13. Consequences for the sheet and NOTE (for the coordinator; no file other than this one was changed)

- B's Corollary 7 settles "(P) for the cusp, 0 < α < 1" with a short proof. Priority belongs to [L] Thm 2.1
  (11 December 2026), and to [TT] for 2α ≠ 1.
- If [L] is correct:
  - the item "cusp for α ≥ 1 with 2α ∉ 2ℕ" is settled (pointwise, hence also uniformly);
  - Conjecture D is false: necessity fails for α ≥ 1 at an endpoint, and sufficiency fails for every α;
  - necessity holds for α < 1 on [0,1].

  B's tilt inequality independently confirms the interior α < 1 part of the necessity claim (Corollaries 5, 6, 9).
- [L] Prop 2.4 implies (if correct) that (U_1) forces f ∈ C²(0,1), which is stronger than B's C^{1,1}. Then
  (U_1) is not equivalent to E_k(f) = O(k^{−2}): f = 1/2 + c(x−1/2)_+² has E_k ≍ k^{−2} but is not C². B's
  Corollary 10 alone does not decide this example, since that f is C^{1,1}.
