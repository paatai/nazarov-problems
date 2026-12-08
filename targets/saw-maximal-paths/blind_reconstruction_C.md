# Blind reconstruction C of claim S14' (target `saw-maximal-paths`)

- **Role / level.** Blind reconstructor, **level 1** (statement only). No other file in this target folder, and none of
  PROGRESS.md, STATE.md or the problems.yaml / problems/ entries for N210, was opened. Only `targets/ROLES.md` and the
  literature were consulted. Scratch code is in `code_blindC/`.
- **Version audited.** Claim S14' exactly as stated in the task message: the setting, (Sat), Q1, and parts (a) and (b), quoted
  in Section 0.
- **Verdict: VALID.** Both parts were reconstructed independently. No hypothesis had to change. Part (a) is in fact true in a
  stronger form: the exponent is m instead of m−1, and θ can be replaced by θ_n := P(0 ↔ S_n) ≥ θ (Theorem A). Part (b) is an
  elementary consequence of (a) and the assumed fact. Its direction "Q1 ⇒ (Sat)" is trivial and does not need θ > 0.
- **Comparison with the written proof.** Not performed, because the blindness rule of this task forbids opening the written proof.
  Section 4 lists the checkpoints for the coordinator's comparison.

## 0. Statement (as received)

d ≥ 2; (ω_x)_{x∈ℤ^d} i.i.d. with law ν on a finite Θ ⊂ [0,1], max Θ = 1; q := ν({1}). A site is *open* if ω_x = 1 and *closed*
otherwise. SAW_n = self-avoiding nearest-neighbour paths π = (π_0,…,π_n) with π_0 = 0; W_π = Σ_{i=0}^n ω_{π_i};
M_n = max_{SAW_n} W_π; Π_max = {π ∈ SAW_n : W_π = M_n}. θ_d(q) = P(0 is connected to ∞ by an open path); the site 0 itself must be
open.

- (Sat): ∃ δ_1 > 0 with P(M_n = n+1, |Π_max| ≤ 2^{δ_1 n}) ≤ e^{−δ_1 n} for all large n.
- Q1: ∃ δ > 0 with P(|Π_max| ≤ 2^{δn}) ≤ e^{−δn} for all large n.
- (a) For all d ≥ 2, all such ν, all n, m ≥ 1: P(M_n ≤ n+1−m) ≤ (1−θ_d(q))^{m−1}.
- (b) Assume the following given fact (GF): (Sat) ⇒ ∃ δ_2 > 0 with P(M_n > (1−δ_2)n, |Π_max| ≤ 2^{δ_2 n}) ≤ e^{−δ_2 n} for all
  large n. Then, for every law with θ_d(q) > 0, Q1 ⇔ (Sat).

**Notation.** θ := θ_d(q). For n ≥ 1:

- Λ_n := {x : |x|_1 ≤ n} and S_n := {x : |x|_1 = n}.
- T_n := min_{π∈SAW_n} #{i ≤ n : π_i closed}.
- For x ∈ Λ_n, D(x) := min over nearest-neighbour paths γ = (γ_0 = 0, …, γ_L = x) contained in Λ_n of the number of indices j
  with γ_j closed. Both endpoints count.
- D_n := min_{z∈S_n} D(z).
- θ_n := P(D_n = 0) = P(0 is joined to S_n by an open path).

All of T_n, D(·) and D_n are functions of the open/closed indicators η_x := 1{ω_x = 1}, x ∈ Λ_n only. These indicators are i.i.d.
Bernoulli(q).

## 1. Part (a)

**Theorem A.** For every d ≥ 1, every i.i.d. law of (ω_x) on [0,1] with q = P(ω_0 = 1), and all n, m ≥ 1,

  P(M_n ≤ n+1−m) ≤ P(T_n ≥ m) ≤ P(D_n ≥ m) ≤ (1−θ_n)^m ≤ (1−θ)^m ≤ (1−θ)^{m−1}.

Finiteness of Θ is not used. Only 0 ≤ ω_x ≤ 1 and independence are used.

**Step 1 (deficit counts closed sites).** For π ∈ SAW_n, W_π = (n+1) − Σ_i (1−ω_{π_i}). Each term 1−ω_{π_i} lies in [0,1], and it
is 0 exactly when π_i is open. Hence W_π ≥ n+1 − #{i : π_i closed}. Suppose T_n ≤ m−1. Then some π has at most m−1 closed sites,
and M_n ≥ W_π ≥ n+2−m > n+1−m. Contrapositive: {M_n ≤ n+1−m} ⊂ {T_n ≥ m}. In the Bernoulli case Θ = {0,1} this is an equality,
since then M_n = n+1−T_n.

**Step 2 (T_n ≤ D_n pointwise).** Take z ∈ S_n and a path γ ⊂ Λ_n from 0 to z with D(z) closed visits. Its loop erasure γ' is a
self-avoiding path from 0 to z. It visits a subset of the sites of γ, each once, so it has at most D(z) closed sites. Its length
is at least |z|_1 = n, because |·|_1 changes by exactly 1 per step. Its first n steps form an element of SAW_n with at most D(z)
closed sites. Hence T_n ≤ D_n, and {T_n ≥ m} ⊂ {D_n ≥ m}.

**Step 3 (m disjoint closed cutsets).** Call K ⊂ Λ_n a *cutset* if every nearest-neighbour path in Λ_n from 0 to S_n meets K.

- (i) For neighbours x ~ y in Λ_n, D(y) ≤ D(x) + 1{y closed}: extend an optimal path to x by one step.
- (ii) D(0) = 1{0 closed}: use the path (0).

Assume D_n ≥ m, and for k = 1, …, m put L_k := {x ∈ Λ_n : x closed, D(x) = k}. These sets are pairwise disjoint and consist of
closed sites. Let γ = (γ_0 = 0, …, γ_L) be any path in Λ_n with γ_L ∈ S_n, so D(γ_L) ≥ D_n ≥ m. Fix k ≤ m and let
j := min{i : D(γ_i) ≥ k}.

- If j = 0, then by (ii) k = 1 = D(0) and 0 is closed, so γ_0 ∈ L_1.
- If j ≥ 1, then D(γ_{j−1}) ≤ k−1. By (i), k ≤ D(γ_j) ≤ k−1 + 1{γ_j closed}. Hence γ_j is closed and D(γ_j) = k, so γ_j ∈ L_k.

So each L_k is a closed cutset. Thus {D_n ≥ m} ⊂ {there exist m pairwise disjoint cutsets all of whose sites are closed}.

**Step 4 (BK inequality for decreasing events).** Work on the finite space Ω_n = {0,1}^{Λ_n} with the product measure P_q of
Bernoulli(q) coordinates, which is the marginal of the i.i.d. field.

- For K ⊂ Λ_n, [η]_K := {η' : η'_x = η_x ∀x ∈ K}.
- A □ B := {η : ∃ disjoint K, L with [η]_K ⊂ A and [η]_L ⊂ B}.

*Theorem (van den Berg and Kesten, J. Appl. Probab. 22 (1985) 556–569; see also Grimmett, Percolation, 2nd ed., Thm 2.12).*
Hypotheses: a finite index set, a product measure on {0,1}^{index set}, and A, B both increasing. Conclusion:
P(A □ B) ≤ P(A)P(B). Reimer (Combin. Probab. Comput. 9 (2000) 27–32) removed the monotonicity hypothesis, but that is not needed
here.

*Decreasing events.* Let φ(η) := 1−η coordinatewise. Then:

- φ_* P_q = P_{1−q}, again a product measure.
- φ([η]_K) = [φη]_K, hence φ(A □ B) = φA □ φB.
- A is decreasing if and only if φA is increasing.

So for decreasing A and B, P_q(A □ B) = P_{1−q}(φA □ φB) ≤ P_{1−q}(φA)P_{1−q}(φB) = P_q(A)P_q(B).

*Disjoint occurrence preserves monotonicity.* Let A, C be decreasing, η ∈ A □ C with witnesses K, L, and η' ≤ η. Take ξ with
ξ_K = η'_K, and let ξ̃ equal η on K and ξ off K. Then ξ̃ ∈ [η]_K ⊂ A and ξ ≤ ξ̃, so ξ ∈ A. Hence [η']_K ⊂ A, likewise
[η']_L ⊂ C, so η' ∈ A □ C. Thus A □ C is decreasing.

*Application.* Let A := {D_n ≥ 1} = {0 is not joined to S_n by an open path}. It is decreasing and depends only on Λ_n. Define
E_1 := A and E_k := A □ E_{k−1}. By induction each E_k is decreasing.

*Claim:* if η has k pairwise disjoint closed cutsets L_1, …, L_k, then η ∈ E_k. For k = 1, any η' ∈ [η]_{L_1} still has the
closed cutset L_1, so η' ∈ A. For the step, take K = L_1 and L = L_2 ∪ … ∪ L_k. Then [η]_K ⊂ A, and every η' ∈ [η]_L has the
k−1 disjoint closed cutsets L_2, …, L_k, so η' ∈ E_{k−1} by induction.

With Step 3 and k − 1 applications of BK, P(D_n ≥ m) ≤ P(E_m) ≤ P(A)P(E_{m−1}) ≤ … ≤ P(A)^m = (1−θ_n)^m.

**Step 5 (from θ_n to θ).** If 0 ↔ ∞, there is an infinite open self-avoiding path from 0. It leaves the finite set Λ_{n−1}, and
its initial segment up to the first visit to S_n is an open path in Λ_n from 0 to S_n. So θ ≤ θ_n, and 1−θ_n ≤ 1−θ. Since
0 ≤ 1−θ ≤ 1, (1−θ)^m ≤ (1−θ)^{m−1}, with the convention 0^0 = 1 when θ = 1 and m = 1. Combining Steps 1–5 proves Theorem A,
and hence S14'(a). ∎

*Degenerate cases.* If q = 0, then θ = 0 and the bound is trivial. If q = 1, then M_n = n+1 a.s. and both sides are 0 for m ≥ 2.
If m > n+1, the left side is 0 because M_n ≥ 0.

*Remarks.*

- The exponent m cannot be improved to m+ε uniformly in q, already for m = 1. With Θ = {0,1}, P(M_n ≤ n) ≥ P(0 closed) = 1−q,
  while 1−θ = (1−q)(1+o(1)) as q ↑ 1.
- The claimed exponent m−1 is also what one obtains if site 0 is ignored. The same proof then gives P(M_n ≤ n+1−m) ≤ (1−θ')^{m−1},
  where θ' = θ/q is the probability of percolation from 0 with 0 forced open. Either way the stated (a) holds.

## 2. Part (b)

Assume θ > 0, and put c := −log(1−θ) ∈ (0, ∞], with c = ∞ when θ = 1.

**Q1 ⇒ (Sat)** (true for every law, without using θ > 0). We have {M_n = n+1, |Π_max| ≤ 2^{δn}} ⊂ {|Π_max| ≤ 2^{δn}}, so (Sat)
holds with δ_1 := δ.

**(Sat) ⇒ Q1.**

1. By (GF), choose δ_2 > 0 and n_0 such that the GF bound holds for n ≥ n_0.
2. Set δ := ½·min(δ_2, cδ_2) > 0. For θ = 1 this means δ = δ_2/2.
3. Put m := ⌊δ_2 n⌋ + 1 ≥ 1. Then n+1−m = n − ⌊δ_2 n⌋ ≥ (1−δ_2)n, so {M_n ≤ (1−δ_2)n} ⊂ {M_n ≤ n+1−m}.
4. Since 2^{δn} ≤ 2^{δ_2 n}, for n ≥ n_0:

  P(|Π_max| ≤ 2^{δn}) ≤ P(M_n > (1−δ_2)n, |Π_max| ≤ 2^{δ_2 n}) + P(M_n ≤ (1−δ_2)n)
          ≤ e^{−δ_2 n} + (1−θ)^{⌊δ_2 n⌋}             [(GF), then (a)]
          ≤ e^{−δ_2 n} + (1−θ)^{−1} e^{−cδ_2 n}          [⌊x⌋ ≥ x−1]
          ≤ (1 + (1−θ)^{−1}) e^{−2δn} ≤ e^{−δn}
   whenever n ≥ log(1 + (1−θ)^{−1})/δ.

   For θ = 1 the second term vanishes once δ_2 n ≥ 1. With Theorem A one can use (1−θ)^{⌊δ_2 n⌋+1} ≤ e^{−cδ_2 n} instead and
   avoid the factor (1−θ)^{−1}.
5. Hence Q1 holds.

**The parenthetical.** "In particular whenever q > p_c^site(ℤ^d)": p_c^site := sup{p : θ_d(p) = 0}, and θ_d is nondecreasing by the
standard monotone coupling. So q > p_c^site implies θ_d(q) > 0.

**Dependence on (GF).** (GF) is used exactly once, for the given law, and was not examined. Part (b) is therefore valid as a
conditional statement, which is how it is phrased. ∎

## 3. Numerical evidence (not proof; `code_blindC/`)

**Exact enumeration.** `enum_exact.c` and `analyze_exact.py` enumerate all 2^{|Λ_n|} open/closed configurations, which is the
extremal case Θ = {0,1} where P(M_n ≤ n+1−m) = P(T_n ≥ m). Cases: (d,n) = (2,1), (2,2), (2,3), (3,1), (3,2), (4,1), with
|Λ_n| up to 25.

- T_n ≤ D_n held in every configuration (0 violations).
- The following polynomial inequalities in q were checked for all m = 1, …, n+1, on the whole interval [0,1], by exact real-root
  isolation in sympy: P(D_n ≥ m) ≤ (1−θ_n)^m (the BK step), P(T_n ≥ m) ≤ (1−θ_n)^m, and P(T_n ≥ m) ≤ (1−θ_n)^{m−1}. All 16
  (case, m) checks held, with no failure.
- Because θ ≤ θ_n, the last inequality implies the stated (a) for these (d, n).
- The BK ratio P(D_n ≥ m)/(1−θ_n)^m approaches 1 only as q → 0, where both sides tend to 1.
- Output is in `analysis_exact.txt`.

**Monte Carlo.** `mc.c` computes M_n exactly by branch-and-bound over SAW_n, and D_n by 0-1 breadth-first search.

- Cases: d = 2 with n = 20 and 30, q ∈ {0.3, 0.6, 0.7, 0.9}; d = 3 with n = 10, q ∈ {0.2, 0.35, 0.5}.
- Non-Bernoulli laws: Θ = {0, ½, ¾, 1} with weights (.2, .1, .1, .6); Θ = {½, 15/16, 1} with weights (.35, .05, .6); and
  Θ = {0, ¾, 1} in d = 3.
- In all runs, P̂(M_n ≤ n+1−m) ≤ P̂(D_n ≥ m) ≤ (1−θ̂_n)^m, by large margins. Example: d = 2, n = 30, q = 0.6 gives
  P̂(M ≤ n−1) = 0.052, P̂(D ≥ 2) = 0.071 and (1−θ̂_n)^2 = 0.248.
- The Monte Carlo agrees with the exact values at (d, n, q) = (2, 3, 0.6) within about 1.6 standard errors.
- Output is in `mc_d2_n20.txt` and `mc_d3_and_general.txt`.

## 4. Checkpoints for comparison with the written proof (for the coordinator)

1. The inclusion {M_n ≤ n+1−m} ⊂ {every SAW_n has at least m closed sites}. It uses ω ≥ 0, i.e. each closed site costs at most 1.
2. Passing from walks of exactly n steps to paths reaching S_n (T_n ≤ D_n), so that the event is decreasing and lives on the
   finite set Λ_n. A SAW_n need not end on S_n, so this direction of the inequality is the only usable one.
3. Producing m (or m−1) *disjoint closed* cutsets, e.g. the layers {closed x : D(x) = k}.
4. BK for **decreasing** events, via the flip map or Reimer. The iterated disjoint occurrence must again be decreasing.
5. P(0 is not joined to S_n) ≤ 1−θ, i.e. θ ≤ θ_n.
6. In (b): the choice m ≈ δ_2 n + 1, so that {M_n ≤ (1−δ_2)n} ⊂ {M_n ≤ n+1−m}, and the final choice of δ.

If the written proof instead conditions on an exploration of the cluster of 0 and multiplies conditional probabilities, check that
each conditional bound really is at most 1−θ. The explored region can block paths, so this is not automatic. The BK route above
avoids that issue.
