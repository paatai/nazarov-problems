# Constructor C — factory-moments (N186): finite α-th moments of the number of tosses

Curated by Paata Ivanisvili. Continuation run, 2026-12-20. Tags: [proved] = complete proof written here (unaudited);
[conditional on X]; [numerical]; [failed]; [to prove]. STOPPED by the coordinator at 20:08 PT (see Status).

## Status (one paragraph)

The attack was stopped on the coordinator's instruction. The items of this task are claimed in two unrefereed, primarily
machine-generated sources. One is a public Lean archive, cited as [TT] by the issue #1 manuscript (repository
"the-omega-institute/trureturing", files committed 2026-10-12; we have not compiled it). The other is the preprint [L] of
C. D. Long, "Stopping-time moments of Bernoulli factories", preprint 2612.01357v1 (12 Dec 2026), which I have not read. [L]
claims: Thm 2.1, the pointwise cusp obstruction for every non-integer α, including the kink; Prop. 2.4, necessity in
Conjecture D for α < 1, including the endpoints; Thm 2.2, that necessity fails for α ≥ 1; and Thm 2.5 / Prop. 2.7, that
sufficiency fails for every α > 0. Under the project policy these items are not attacked further in either direction.
What this file contains:
- §1: a line-by-line check of constructor B's tilt inequality and Corollaries 4, 5, 7. No error found.
- §2: a human-readable, independently checked proof of the [TT] mechanism in our setting (exact factory, interior point).
  It uses the published Burkholder square-function inequality. Consequences: every factory for
  ½ + c|x−½|^{2α}, 2α ∉ 2ℕ, has E_{1/2}N^α = ∞, including odd 2α by a two-sided stencil. This settles NOTE FM6 and the "(P)
  for the cusp" item, but the result is claimed by [L] Thm 2.1, and the mechanism is [TT]'s. The section also gives a window
  form of the "only if" half of Conjecture D for all α, without weights.
- T1 (sufficiency), T2 and T3 (endpoints) were not attempted. There are no claims on them.

## 0. Error report on constructor_B.md

None found. Checked in full: Lemma 1, Lemma 2, Theorem 3 (tilt inequality), Corollary 4 (all four cases, including the
admissibility vw ≤ σ² of every two-point measure used), Corollary 5 (the dyadic summations; they need α < 1, as stated), and
Corollary 7 (even and odd cusps). Corollary 9 was checked only at the level of its sketch: steps (i)–(iii) are correct,
including the slope chaining |a_ℓ − a_{ℓ+1}|σ_{ℓ+1} ≤ (3/2)E_ℓ + 2E_{ℓ+1} and the summability for α < 1. A full write-up is
still owed. Verdict on these items: VALID by my check [proved, as a check of B's proofs].

## 1. Setting

A factory has: a seed U whose law does not depend on p (fair coins are absorbed into U); i.i.d. Bernoulli(p) bits b_0, b_1, …;
the filtration F_k = σ(U, b_0, …, b_{k−1}); a stopping time N, with P_p(N < ∞) = 1; and an F_N-measurable output Y with
P_p(Y = 1) = f(p). HNP's rounds are a special case, with N = rounds = p-tosses. Fix n ≥ 1, let τ := N ∧ n ≤ n, and let
V_n(p) := E_p τ^m. The event A_n := {N ≤ n, Y = 1} lies in F_τ. Indeed {τ = k} ∩ A_n = {N = k, Y = 1} ∈ F_k for k ≤ n.

**Likelihood.** For p, p_1 ∈ (0,1), P_p has density L_τ = ∏_{i<τ} r(b_i) with respect to P_{p_1} on F_τ, where r(1) = p/p_1 and
r(0) = (1−p)/(1−p_1). Proof: A ∩ {τ = k} ∈ F_k, and on F_k the density is ∏_{i<k} r(b_i), because U is independent of the
bits and has a p-free law.
With X_i := b_i − p_1, q_1 := 1/(p_1(1−p_1)) and p = p_1 + s, one has r(b_i) = 1 + s q_1 X_i (check both values of b_i).

**Burkholder's inequality** [cited: Burkholder 1966, Thm 9, with Doob's maximal inequality]. For r ∈ (1,∞) there is C_r such
that every martingale M_k = Σ_{i<k} d_i satisfies E max_{k≤K}|M_k|^r ≤ C_r E(Σ_{i<K} d_i²)^{r/2}.

## 2. The [TT] mechanism, human-readable (proofs mine; mechanism due to [TT])

**W1 (polynomial identity)** [proved]. For A ∈ F_τ, p ↦ P_p(A) is a polynomial, and
d^{2m}/dp^{2m} P_p(A) at p = p_1 equals (2m)! q_1^{2m} E_{p_1}[1_A e_{2m}(X_0, …, X_{τ−1})], where e_r is the elementary
symmetric polynomial.
*Proof.* P_{p_1+s}(A) = E_{p_1}[1_A ∏_{i<τ}(1 + s q_1 X_i)] = Σ_r s^r q_1^r E_{p_1}[1_A e_r(X_0, …, X_{τ−1})]. This is a polynomial
of degree ≤ n. ∎

**W2 (Newton bound)** [proved]. If v ∈ [−1,1]^k and k ≥ 1, then |e_r(v)| ≤ x^r with x := max{|Σv_i|, √k}. In particular
|e_{2m}(v)| ≤ |Σv_i|^{2m} + k^m. For k = 0, e_{2m} = 0.
*Proof.* Let p_j := Σv_i^j. Then |p_1| ≤ x, and for j ≥ 2, |p_j| ≤ k ≤ x² ≤ x^j (as x ≥ 1). Newton's identity
r e_r = Σ_{i=1}^r (−1)^{i−1} e_{r−i} p_i and induction give r|e_r| ≤ Σ_i x^{r−i}x^i = r x^r. ∎

**W3 (window comparison)** [proved, using Burkholder]. Let p_0 ∈ (0,1), m ≥ 1, θ_m := (2·4^m C_{2m})^{−1/(2m)} and
λ := (p − p_0)/(p_0(1−p_0)). If |λ|√n ≤ θ_m, then E_p τ^m ≤ (1 + |λ|√n/θ_m) E_{p_0} τ^m ≤ 2 E_{p_0} τ^m.
*Proof.*
- Set X_i = b_i − p_0, L_k = ∏_{i<k}(1 + λX_i) and M_k = (L_{k∧τ} − 1)/λ = Σ_{i<k∧τ} L_i X_i. Under P_{p_0} this is a martingale
  (E[X_k | F_k] = 0). Let M* = max_{k≤n}|M_k|; every quantity is bounded, so E M*^{2m} < ∞.
- Burkholder, with L_i = 1 + λM_i for i < τ and (a+b)^m ≤ 2^{m−1}(a^m + b^m): Σ_{i<τ} L_i² ≤ 2τ(1 + λ²M*²), so
  E M*^{2m} ≤ 4^m C_{2m}(E τ^m + (λ²n)^m E M*^{2m}).
- Since 4^m C_{2m}(λ²n)^m ≤ 1/2, the last term absorbs: E M*^{2m} ≤ θ_m^{−2m} E τ^m.
- Then E_p τ^m = E_{p_0}[τ^m L_τ] = E_{p_0}τ^m + λ E_{p_0}[τ^m M_τ].
- Hölder with exponents (2m/(2m−1), 2m), and τ^{2m²/(2m−1)} ≤ n^{m/(2m−1)} τ^m, give
  E[τ^m M*] ≤ (n^{m/(2m−1)} E τ^m)^{(2m−1)/(2m)} (θ_m^{−2m} E τ^m)^{1/(2m)} = √n θ_m^{−1} E τ^m. ∎

(This is my own route. [TT]'s absorption file was not available. [TT] states the same conclusion with an explicit θ.)

**W4 (derivative budget)** [proved]. For A ∈ F_τ and p_1 ∈ (0,1):
|d^{2m}/dp^{2m} P_p(A)|_{p_1}| ≤ (2m)!(C_{2m} + 1)(p_1(1−p_1))^{−2m} E_{p_1} τ^m.
*Proof.* Combine W1 and W2. Burkholder under P_{p_1}, applied to S_{k∧τ} with |X_i| ≤ 1, gives E|S_τ|^{2m} ≤ C_{2m} E τ^m. ∎

Notation: Δ^{2m}_h F(x) := Σ_{i=0}^{2m} (−1)^{i} C(2m,i) F(x + ih).

**Theorem T (pointwise obstruction from a 2m-th difference signal)** [proved, using Burkholder; mechanism of [TT]].
- *Hypotheses.* f is a factory function, p_0 ∈ (0,1), β > 0, m is an integer with m > β/2, and K ≥ 0. There are steps
  h_j ↓ 0 and points x_j with |x_j − p_0| ≤ K h_j and |Δ^{2m}_{h_j} f(x_j)| ≥ c h_j^β, for some c > 0.
- *Conclusion.* Every factory for f has E_{p_0} N^{β/2} = ∞.

*Proof.*
- **Setup.** Put a := β/2, θ := min{θ_m, 1/4}, r_n := θ p_0(1−p_0)/√n, and let |y − p_0| ≤ r_n.
  1. W3 gives E_y τ^m ≤ 2V_n(p_0).
  2. Markov's inequality gives P_y(N > n) ≤ n^{−m} E_y τ^m ≤ 2n^{−m} V_n(p_0).
  3. |y(1−y) − p_0(1−p_0)| ≤ |y − p_0| ≤ p_0(1−p_0)/4.
- **Estimates on the window.** Let g_n(y) := P_y(A_n). By W4 and item 3, |g_n^{(2m)}(y)| ≤ D_m (p_0(1−p_0))^{−2m} V_n(p_0),
  with D_m := 2(2m)!(C_{2m}+1)(4/3)^{2m}. Also |f(y) − g_n(y)| = P_y(N > n, Y = 1) ≤ 2n^{−m} V_n(p_0).
- **Choice of n.** Take n_j := ⌊(θ p_0(1−p_0)/((K+2m)h_j))²⌋, which is ≥ 1 for large j. The stencil
  {x_j + i h_j : 0 ≤ i ≤ 2m} then lies in the window, and h_j^{2m}(p_0(1−p_0))^{−2m} ≤ n_j^{−m}. The mean value theorem for
  differences gives
  c h_j^β ≤ h_j^{2m} sup|g_n^{(2m)}| + 2^{2m}·2n^{−m}V_n ≤ (D_m + 2^{2m+1}) n_j^{−m} V_{n_j}(p_0).
- **Lower bound on V_n.** Since h_j ≥ θ p_0(1−p_0)/(2(K+2m)√n_j), this yields V_{n_j}(p_0) ≥ c′ n_j^{m−a} with c′ > 0
  independent of j.
- **Contradiction.** Suppose E_{p_0} N^a < ∞. Then (N∧n)^m ≤ N^a (N∧n)^{m−a}, so n^{a−m} V_n ≤ E[N^a ((N∧n)/n)^{m−a}] → 0 by
  dominated convergence. This contradicts the lower bound along n_j → ∞. ∎

**Corollary T1 (cusps of every non-even order)** [proved, given Theorem T]. Let f = A + c|x − x_0|^β (c ≠ 0, β ∉ 2ℕ), or
f = A + c|x − x_0|^β sgn(x − x_0) (β ∉ 2ℕ − 1), near some x_0 ∈ (0,1). Then every factory for f has E_{x_0} N^{β/2} = ∞.
In particular, ½ + c|x − ½|^{2α} fails (P_α), hence (U_α), for every α > 0 with 2α ∉ 2ℕ.
*Proof.* Take m > β/2 and nodes x_0 + (i − s)h; by homogeneity Δ^{2m}_h f(x_0 − sh) = c κ_s h^β.
- *β ∉ ℕ, s = −1.* All nodes lie on one side, so κ_{−1} = Δ^{2m}_1 u^β(1) = β(β−1)⋯(β−2m+1) ξ^{β−2m} ≠ 0 for some
  ξ ∈ (1, 2m+1).
- *β an odd integer < 2m (even cusp), s = 1.* Since Δ^{2m} annihilates u^β, κ_1 = Σ_i (−1)^i C(2m,i)(|i−1|^β − (i−1)^β).
  Only the term i = 0 survives, so κ_1 = 2.
- *Odd cusp with β an even integer, s = 1.* The same computation gives κ_1 = −2.
Apply Theorem T with K = 1. ∎

**Corollary T2 (window form of the "only if" half, all α)** [proved, given W3 and W4].
- *Definition.* For α > 0, an integer m > α and θ as above, put
  ω_ℓ(f;p_0) := inf_{deg P ≤ 2m−1} sup_{|y−p_0| ≤ θ p_0(1−p_0) 2^{−ℓ/2}} |f(y) − P(y)|.
- *Statement.* Every factory satisfies Σ_{ℓ≥0} 2^{ℓα} ω_ℓ(f;p_0) ≤ C_{α,m} E_{p_0} N^α. Here
  C_{α,m} = (2 + θ^{2m} D_m/(2m)!)(2^α/(2^α − 1) + 1/(1 − 2^{α−m})), uniform in p_0 and f.
- *Consequence.* (U_α) implies sup_{p_0 ∈ [δ,1−δ]} Σ_ℓ 2^{ℓα} ω_ℓ(f;p_0) < ∞ for every δ ∈ (0, ½).

*Proof.*
- Take n = 2^ℓ and P := the Taylor polynomial of g_n of degree 2m−1 at p_0. On the window, the proof of Theorem T gives
  |f − P| ≤ (2 + θ^{2m} D_m/(2m)!) 2^{−ℓm} E_{p_0}(N ∧ 2^ℓ)^m.
- Dyadic kernel ([TT]): for t ≥ 1, Σ_ℓ 2^{ℓ(α−m)} min(t, 2^ℓ)^m ≤ (2^α/(2^α−1) + 1/(1−2^{α−m})) t^α. To see this, split the sum
  at 2^ℓ = t; both parts are geometric.
- Take expectations. ∎

*Relation to Conjecture D.* Corollary T2 differs from the sheet's e_n in three ways:
- it uses degree 2m − 1 ≥ ⌊2α⌋ rather than q = ⌊2α⌋;
- it has no polynomial weight over [0,1];
- its window radius is ≍ √(p_0(1−p_0)) Δ_{2^ℓ}(p_0), which shrinks at the endpoints.
Passing to the weighted, degree-q form needs a chaining lemma across scales (as in B's Corollary 9). That lemma is [to prove].
[L] Thm 2.2 claims that the weighted form of necessity fails for α ≥ 1; this does not contradict Corollary T2.

## 3. What is due to [TT], and what is written here

Due to [TT] (as stated in their files):
- the likelihood-polynomial expansion of stopped outputs, and the even-coefficient bound via elementary symmetric
  polynomials and the stopped score moment;
- the window moment comparison E_p τ^m ≤ 2E_{p_0} τ^m;
- the forward-difference signal at step ≍ n^{−1/2} for one-sided non-integer powers;
- the dyadic kernel;
- the logarithmic lower bound on E_{p_0} N^{β/2} for δ-accurate stopping rules. Letting δ → 0 gives the exact-factory
  statement.

Written here:
- a self-contained human-readable proof in our setting. It uses Burkholder's inequality, and my own Hölder–absorption proof
  of W3.
- the direct conclusion E N^{β/2} = ∞ for exact factories, via the o(n^{m−a}) argument;
- general 2m-th difference signals and the two-sided stencil. This covers odd integer 2α (the kink α = ½, and α = 3/2, 5/2, …)
  and odd cusps, which [TT]'s non-integer hypothesis excludes.
- the window necessity of Corollary T2.

All of this is unaudited, and its main consequence (Corollary T1) is claimed by [L] Thm 2.1.

## 4. Ledger

| item | claim | tag |
|---|---|---|
| B-check | constructor B's Thm 3 and Cors 4, 5, 7 correct; Cor 9 correct at sketch level | [proved] (check), Cor 9 full write-up [to prove] |
| W1–W4 | likelihood identity, Newton bound, window comparison, derivative budget | [proved] (Burkholder cited; mechanism [TT]) |
| T | 2m-th difference signal of order h^β at p_0 ⇒ E_{p_0}N^{β/2} = ∞ | [proved] (unaudited; claimed in [TT]/[L]) |
| T1 | cusps with 2α ∉ 2ℕ (incl. odd 2α) fail (P_α); settles FM6 and "(P) for the cusp" | [proved] (unaudited; claimed by [L] Thm 2.1) |
| T2 | window form of the "only if" half of Conjecture D, all α | [proved] (unaudited) |
| D-weighted | weighted, degree-q necessity for all α | [to prove]; [L] claims it fails for α ≥ 1 |
| T1-task | sufficiency (L_α) ⇒ (U_α) | not attempted |
| T2/T3-task | pointwise sufficiency; endpoint necessity | not attempted |
