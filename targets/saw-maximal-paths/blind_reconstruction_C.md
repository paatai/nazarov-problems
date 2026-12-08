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

---

# Third pass — blind reconstruction C of H1 (disjoint-differences counting) and H2 (rigid staircase path)

**Level 1.** I received only the statements of H1 and H2 (task message). Following the blindness rules, I did not read
`constructor_C.md`, `audit_hostile_C.md`, `code_C/`, or the third-pass part of `AUDIT.md`. I read `targets/ROLES.md`, `NOTE.md`,
the paper `paper/saw-maximal-paths/main.tex` (definitions, Section 9 "The remaining gap", condition (NM)), and the earlier part of
this file (the second-pass reconstruction above, which concerns a different claim). Scratch code: `code_blind_C/`.
The earlier sections of this file are kept unchanged; this section is the whole of the third-pass reconstruction.

## Verdicts (level 1)

| Statement | Verdict |
|---|---|
| H1 (uniform form) | **VALID**, with one trivial fix: 𝒮 must be nonempty (the empty family satisfies the hypothesis vacuously and has 0 < 2^k members). Complete proof in §1.1. |
| H1, averaged form "log₂\|𝒮\| ≥ κ" | **INCONCLUSIVE.** Not proved. No counterexample in exhaustive and random searches (§1.3). The naive induction provably fails, and the exact hypercube (Harper) bound fails at N = 11. |
| H2 (rigid Hamiltonian path for every m, every bulk window) | **INCONCLUSIVE.** True for m ≤ 7 by exhaustive search. The rigidity mechanism of the diagonal staircase packing is proved for windows of every size and shape (§2.2). But a Hamiltonian path of the m×m grid cannot follow the staircase packing up to bounded distance from the boundary: this is proved (§2.3, colour-charge obstruction). So the staircase construction cannot give H2 in the whole bulk for large m. I could neither find another construction nor refute H2. |

## 1. H1

**Setting.** 𝒮 is a finite family of sets. For S ∈ 𝒮, k(S) = k_𝒮(S) is the largest k such that there are S_1, …, S_k ∈ 𝒮 whose
differences D_i = S △ S_i are nonempty and pairwise disjoint (such S_i are automatically distinct). The hypothesis of H1 is
k_𝒮(S) ≥ k for all S ∈ 𝒮.

### 1.1 Proof of H1 (for 𝒮 ≠ ∅) [proved]

*Key observation.* Fix an element e. Let 𝒮_0 = {S ∈ 𝒮 : e ∉ S} and 𝒮_1 = {S ∈ 𝒮 : e ∈ S}. If S ∈ 𝒮_i, then
k_{𝒮_i}(S) ≥ k_𝒮(S) − 1. Indeed, take witnesses S_1, …, S_k with pairwise disjoint nonempty D_j = S △ S_j. At most one D_j
contains e, by disjointness. For every other j, e ∉ D_j, so e ∈ S_j ⟺ e ∈ S, that is S_j ∈ 𝒮_i. These k − 1 (or k) witnesses
lie in 𝒮_i and still have pairwise disjoint nonempty differences.

*Induction on k.* For k = 0 the claim is |𝒮| ≥ 1, which holds since 𝒮 ≠ ∅. Let k ≥ 1 and let 𝒮 ≠ ∅ satisfy the hypothesis with k.
Pick S ∈ 𝒮. It has a witness S_1 with S △ S_1 ≠ ∅; pick e ∈ S △ S_1. Then one of S, S_1 lies in 𝒮_0 and the other in 𝒮_1, so
both are nonempty. By the key observation, each 𝒮_i satisfies the hypothesis with k − 1. By induction,
|𝒮| = |𝒮_0| + |𝒮_1| ≥ 2·2^{k−1} = 2^k. ∎

*Remarks.* (i) Nothing requires the sets to be finite; only the family is finite. (ii) The bound is sharp: take 𝒮 = all subsets
of a k-set. (iii) The same induction (on |𝒮|, splitting at any e that separates two members) proves the stronger Kraft-type
inequality

  **Σ_{S∈𝒮} 2^{−k_𝒮(S)} ≥ 1** for every finite nonempty 𝒮 [proved].

Proof: if |𝒮| = 1 the sum is 2^0 = 1. Otherwise pick e separating two members. Then 2^{−k_𝒮(S)} ≥ ½·2^{−k_{𝒮_i}(S)}, and
induction on 𝒮_0, 𝒮_1 gives a sum ≥ ½ + ½. H1 follows, since the sum is at most |𝒮|·2^{−k}. This inequality does **not**
bound the average of k: a single member with k(S) = 0 already makes the sum ≥ 1.

### 1.2 The averaged version: precise statement

The natural averaged statement is

  **(Avg)** Σ_{S∈𝒮} k_𝒮(S) ≤ |𝒮| log₂|𝒮|, equivalently κ := average of k_𝒮(S) ≤ log₂|𝒮|.

(Avg) is the "disjoint-differences" analogue of the edge-isoperimetric inequality of the hypercube (for A ⊆ {0,1}^n,
Σ_x deg_A(x) ≤ |A| log₂|A|). It is sharp for subcubes. Reduction used in the numerics: only the "cuts" matter, i.e. the
partitions {𝒯, 𝒮∖𝒯} induced by single elements. Two elements inducing the same cut lie in exactly the same differences. So
every family is equivalent, for all k-values, to a set A ⊆ {0,1}^c, where c is the number of distinct cuts and
k_A(x) = max number of y ∈ A∖{x} whose supports supp(x ⊕ y) are pairwise disjoint.

### 1.3 What I could and could not do for (Avg)

- **Numerics** [numerical] (`code_blind_C/h1_check.c`, outputs `h1_exhaustive_out.txt`, `h1_climb_out.txt`):
  - Exhaustive over all nonempty A ⊆ {0,1}^c for c ≤ 4 (65,535 families for c = 4): no failure of H1, and
    max (Σk − N log₂N) = 0, attained by subcubes.
  - Hill climbing for c = 5, 6 found no positive slack.
- **The naive induction fails** [proved by computation, `h1_split.c`, `h1_bad_examples.py`, outputs `h1_split_out.txt`,
  `h1_bad_examples_out.txt`]. Splitting at e gives Σ_𝒮 k ≤ Σ_{𝒮_0} k + Σ_{𝒮_1} k + L_e, where L_e is the number of S whose k
  drops. Closing the induction needs some e with L_e ≤ N·h(a_e/N), where a_e = |𝒮_1| and h is the binary entropy. For 128
  families with c = 4 no such e exists. Example: 𝒮 ≅ {0000, 0101, 0110, 1001, 1010}. All five sets have k = 2, so Σk = 10 ≤
  5 log₂5 ≈ 11.61, yet every split loses L_e = 5 > 4.85. A proof must use slack in the subfamilies. The entropy route also falls
  short. Chain rule plus the Madiman–Tetali packing inequality Σ_B α_B H(X_B | X_{B^c}) ≤ H(X), with minimal differences as
  blocks (each minimal-difference pair is a fibre of size 2), would need a fractional packing with Σ_B α_B·2m_B/N ≥ Σk/N = 2.
  Here m_B is the number of pairs with difference B. On this example the best fractional packing gives only 1.6.
- **The exact hypercube bound fails** [numerical, `h1_harper.py`, output `h1_harper_out.txt`]. The extremal value of Σ deg over
  N-subsets of a cube is 2Σ_{i<N} s(i) (Harper), where s(i) is the binary digit sum of i. For c ≤ 4 the maximum of Σk equals
  this for every N ≤ 16 except **N = 11, where max Σk = 35 > 34**. (Avg) still holds there (35 ≤ 38.05). So (Avg) cannot be
  proved by reducing to the classical hypercube statement.
- **Useful structural facts** [proved; used in my attempts]. (a) Witnesses may be taken with inclusion-minimal differences
  (shrinking a difference keeps disjointness). (b) Minimality is symmetric: if ∅ ≠ T △ U ⊊ T △ S, then S △ U is a nonempty
  proper subset of S △ T. (c) If D = S △ T is minimal, the D-fibre of S, {U : U △ S ⊆ D}, is exactly {S, T}.
- **Smallest missing lemma.** A splitting rule or potential that controls the loss on average, i.e. (Avg) itself. Equivalently:
  E[k(X)] ≤ H(X) for X uniform on 𝒮.

**Consequence for the application.** In the counting step, H1 needs a uniform lower bound k(S) ≥ k for *every* member, for
example every near-longest path. A bound on the average of k would need (Avg), which is unproved.

## 2. H2

### 2.1 Definitions used

G is the m×m grid graph and P a Hamiltonian path. A *window* is a sub-square W = [x_0, x_0+s−1] × [y_0, y_0+s−1]. E(G[W]) is the
set of edges with both ends in W.
- **Notion A** (re-linkage inside W): a Hamiltonian path P' ≠ P with E(P') ∖ E(G[W]) = E(P) ∖ E(G[W]). The path enters and
  leaves W along the same edges; only edges inside W change.
- **Notion B** (more permissive): only the edges with both ends outside W are kept; edges crossing ∂W may change.
- Bulk with margin μ: windows with μ ≤ x_0, x_0+s−1 ≤ m−1−μ, and the same for y. The task leaves the margin open; I report μ = 1
  and larger μ.
- Optional: fixed ends (P' has the same two endpoints) or free ends.

Every notion-B re-linkage of W is a notion-A re-linkage of the vertex set W ∪ N(W). So notion-A rigidity of all finite vertex
sets inside a region R gives notion-B rigidity of every W with W ∪ N(W) ⊆ R.

**Diagonal staircase packing (phase p ∈ {0,1}).** For a site v = (x, y) put c(v) = x − y + p. If c(v) is even, join v to (x+1, y)
and (x, y−1). If c(v) is odd, join v to (x−1, y) and (x, y+1). This is consistent: (x+1, y) and (x, y−1) have odd c and point
back to v. The edges form the vertex-disjoint staircases T_j = {c ∈ {2j, 2j+1}}, with steps right, up, right, up, …. Every turn
is blocked, and every unit square contains exactly two packing edges, forming an "L".

### 2.2 Local rigidity of the staircase packing [proved]

**Theorem.** Let W ⊂ ℤ² be any finite set (not necessarily a square). Let E_pk be the packing edges, and for v ∈ W put
r(v) = #{packing edges at v with the other end in W}. Then the only subgraph F of the grid graph on W with deg_F(v) = r(v) for
all v ∈ W is F = E_pk ∩ E(G[W]). No acyclicity or global condition is needed.

**Proof.** Order W by rows from bottom to top, and within a row from right to left. Process the sites in this order; at site v,
decide the edges from v to its left neighbour and to its upper neighbour (when they lie in W). When v is processed, its edges to
the right neighbour and to the lower neighbour have already been decided, at those neighbours. Induction hypothesis: all
decisions so far agree with the packing. Let ρ(v) be r(v) minus the number of already chosen edges at v, which are packing edges
by the hypothesis.
- c(v) even: the packing edges at v go right and down. All of those lying in W are already decided and present, so ρ(v) = 0 and
  both the left and up edges are forced absent. This agrees with the packing.
- c(v) odd: the packing edges at v go left and up. The right and lower neighbours are not packing neighbours of v (their
  packing edges go elsewhere), so no edge at v has been chosen and ρ(v) = r(v) = #({left, up} ∩ W). This equals the number of
  available options, so all of them are forced present. This agrees with the packing.

The decision at each site is therefore forced and equals the packing, and the induction closes. ∎

**Corollary.** Let P be a Hamiltonian path of the m×m grid and R a set of sites of the box such that every site of R has exactly
its two packing edges in P (so R contains no endpoint of P). Then:
- no finite W ⊆ R, of any size or shape, admits a notion-A re-linkage, with fixed or free ends. P' keeps every degree outside
  W, so it keeps P's two degree-1 vertices, which lie outside W; hence deg_{P'∩G[W]} = r on W, and the Theorem gives
  P'∩G[W] = P∩G[W];
- no W with W ∪ N(W) ⊆ R admits a notion-B re-linkage.

Checks [numerical] (`window_model.c`, output `window_model_out.txt`). For the packing seen through an s×s window, s = 2, …, 24,
both phases, the number of degree-constrained acyclic covers is 1. With the outside replaced by serpentine links between
consecutive strands, the number of Hamiltonian completions is also 1.

### 2.3 Obstruction: a staircase path cannot fill the bulk [proved]

**Charge identity.** Let σ(v) = (−1)^{x+y}. Let U be a set of sites and P a Hamiltonian path. Internal edges of P have ends of
opposite colours, so they cancel, and

  Σ_{e ∈ P crossing ∂U} σ(v_e) = Σ_{v∈U} σ(v) deg_P(v) = 2Σ_{v∈U} σ(v) − Σ_{v∈U, v an end of P} σ(v),

where v_e is the end of e in U. Hence |Σ_{crossing} σ(v_e)| ≤ 2|Σ_{U} σ| + 2.

**Proposition.** If m ≥ 4w + 8, no Hamiltonian path of the m×m grid has every site of R = [w, m−1−w]² equipped with exactly its
packing edges, for either phase.

*Proof.* Let L = m − 2w be the side of R. Take the L-shaped part of the boundary layer
U = ([w, m−1] × [0, w−1]) ∪ ([m−w, m−1] × [w, m−1−w]).
- *Edges from U into R.* A site of R carries only its packing edges. So the P-edges between U and R are exactly:
  - (x, w) – (x, w−1) for x ∈ [w, m−1−w] with c(x, w) even;
  - (m−1−w, y) – (m−w, y) for y ∈ [w, m−1−w] with c(m−1−w, y) even.

  There are at least 2⌊L/2⌋ ≥ L − 1 of them. Their ends in U all have the same colour: (x + w − 1) ≡ p + 1 for the first kind
  and (m − w + y) ≡ p + 1 (mod 2) for the second.
- *Other crossing edges of U.* There are at most w across the column x = w − 1 and at most w across the row y = m − w. There are
  none across the box boundary.
- *Colour sum of U.* U is the union of two rectangles, each with |Σσ| ≤ 1, so |Σ_U σ| ≤ 2.

The charge identity gives L − 1 − 2w ≤ 2·2 + 2, i.e. m ≤ 4w + 7. ∎

So any Hamiltonian path that follows the staircase packing on a centred square leaves a boundary layer of width ≥ (m − 7)/4, and
the packed square has side ≤ (m + 7)/2. The same mechanism kills the packing near any side of the box: along a side, all strand
ends have one colour.

SAT check [numerical] (`staircase_sat.py`: degree constraints plus lazy subtour cuts; outputs `sat_out_1.txt`, `sat_out_2.txt`,
paths `path_m*_w*_p*.txt`). The exact thresholds are even lower than the Proposition's bound:
- completions exist for (m, w) = (8, 3), (9, 3), (12, 4), (12, 5), (14, 5), (12, 6), (14, 6), (16, 6), (17, 6), both phases;
- even the degree constraints are UNSAT for w = 3, m ∈ {10, …, 13}; w = 4, m ∈ {14, 16, 17}; w = 5, m ∈ {16, 17};
- a plain DFS (`staircase_search.c`, logs `sc_log_*`) proved w = 2 impossible for m = 8, 9, 10; the searches ran to completion.
  The SAT model confirms this: even the degree constraints are UNSAT (`sat_out_w2_check.txt`).

The 17×17 path with w = 6 is rigid in all 30 windows inside R under notions A and B, as the Corollary predicts. But 143 of its 509
windows of size ≤ 4 in the margin-1 bulk are re-linkable, under notion A with fixed ends (`test_m17_out.txt`).

### 2.4 Exhaustive and other tests [numerical]

Code: `relink.h` (exact re-linkage test by edge-by-edge backtracking with union-find and degree pruning), `enum_all.c`,
`test_path.c`. The enumerator reproduces the known numbers of Hamiltonian paths: 20, 276, 4,324, 229,348 and 13,535,280 for
m = 3, …, 7.

| m | bulk (margin 1) | notion | ends | rigid paths / all |
|---|---|---|---|---|
| 5 | windows in [1,3]², s ≤ 3 | A | fixed | 1,584 / 4,324 |
| 6 | windows in [1,4]², s ≤ 4 | A | fixed | 10,172 / 229,348 |
| 6 | same | A | free | 2,452 / 229,348 |
| 6 | same | B | free | 620 / 229,348 |
| 7 | windows in [1,5]², s ≤ 5 | B | free | 408 / 13,535,280 |

Outputs: `enum6_*.txt`, `enum7_B_free_a.txt`, `enum7_B_free_b.txt`. So for m ≤ 7, H2 holds even in its strongest reading (margin
1, notion B, free ends). The rigid 7×7 paths are not pure staircases; they mix short staircases with horizontal runs of length 3.

The row boustrophedon is never rigid. For m = 8, every bulk 3×3 and 4×4 window is re-linkable (`test_path 8 serp`). The
explicit 3×3 re-linkage (rows r, r+1, r+2, columns a, a+1, a+2, rows traversed alternately) is:
- (a, r) – (a, r+1);
- (a, r+2) → (a+1, r+2) → (a+1, r+1) → (a+1, r) → (a+2, r);
- (a+2, r+1) – (a+2, r+2).

Together with the outside U-turns this gives one Hamiltonian path.

### 2.5 Where I am stuck on H2, and checkpoints for the comparison

- H2 for large m needs a Hamiltonian path that is rigid in every window up to bounded distance from the boundary.
  - The staircase packing gives rigidity only inside a central square of side ≤ (m + 7)/2 (§2.3).
  - Any construction must keep the crossing edges of every boundary strip of bounded width colour-balanced up to O(width), by the
    charge identity. The packing violates this along every side.
  - A candidate route: mix orientations or phases, e.g. NE and NW staircases, so that colours balance along each side, and prove
    rigidity of windows that cross the interfaces. I did not attempt it.
  - Conversely, I have no argument that every large Hamiltonian path has a re-linkable bulk window.
- **Checkpoints for the coordinator** (I have not seen the written proof):
  1. If the written H2 proof uses a "staircase" path whose bulk, up to bounded distance from the boundary, is the diagonal
     staircase packing, then it contradicts the Proposition of §2.3 for m ≥ 4w + 8.
  2. Check which re-linkage notion (A or B), which margin, and whether endpoints are fixed.
  3. If the written rigidity proof is a forcing argument, compare it with §2.2. There the forcing order is bottom-to-top,
     right-to-left, and no acyclicity or global connectivity is used.
  4. For H1, compare with §1.1, which uses one splitting element per step and induction on k. Note the empty-family fix.
  5. If an averaged H1 is claimed as proved, check it against the N = 11 example (35 > 34). That example rules out any
     reduction to the hypercube edge-isoperimetric bound. Check also that the argument does not rely on the naive splitting
     induction, which fails on the 5-set example of §1.3.

*(Status: complete for this pass.)*
