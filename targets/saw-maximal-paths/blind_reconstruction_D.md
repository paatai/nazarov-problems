# Blind reconstruction D — target `saw-maximal-paths`

- Role: blind reconstructor, **level 1** (statements C1–C4 only, as given in the task message).
- Files read: `targets/ROLES.md`, the source paper (DKNPS, `data/src/P121/exponentially-many-paths-finite5.tex`).
  No other file of `targets/saw-maximal-paths/` was opened. No comparison with the written proof was possible
  under the blindness rule; that comparison is left to the coordinator.
- Scratch code: `targets/saw-maximal-paths/code_blindD/` (numerics are evidence only).

## Verdicts (summary; details below)

| claim | verdict | remark |
|---|---|---|
| C4(a) | VALID | under the convention that the support of a move contains the path sites it is attached to (see §1.1); with a smaller support convention the proof breaks (see §1.3) |
| C4(b) | VALID | as stated |
| C3 | VALID | from C2 + (G1) + (G2); uses ε = 1 in (G1) because p_1 ≥ 1/2 |
| C2 | VALID | from C1 + a Peierls bound for finite clusters of ≥ n+1 sites (exponent ≈ 3.05√n > 2√n) |
| C1 | VALID | new independent proof (ray-with-detours + bumps + C4(a)), **not** using DKNPS Thm 1; constants uniform in q ∈ [0.99,1); the constant 136 can be replaced by any 1/ε, ε>0 |

Status of the write-up: in progress (saved incrementally).

---

## 0. Notation and standard facts used

- Sites of ℤ²; x ~ y (nn-adjacent) if ‖x−y‖₁ = 1; x ≈ y (*-adjacent) if 0 < ‖x−y‖_∞ ≤ 1. Every site has 4 nn-neighbours and 8 *-neighbours.
- p = 1−q ≤ 0.01, λ := 8e·p ≤ 0.08e < 0.21747, ln(1/λ) > 1.5258.
- For a closed site x, K(x) is its closed *-cluster (maximal *-connected set of closed sites containing x); K(x) = ∅ if x is open.
- a_s := number of *-connected sets of s sites containing a fixed site. Tool: a_s ≤ (8e)^s; trivially a_1 = 1.
- Every *-connected set A ∋ x with |A| ≥ s contains a *-connected subset of exactly s sites containing x (add sites one at a time
  along a breadth-first order of A from x). Hence (**Peierls**)  P(|K(x)| ≥ s) ≤ a_s p^s ≤ λ^s for s ≥ 1.
- For a finite set A, U(A) denotes the unique infinite nn-connected component of ℤ² ∖ A.
- (T1) [Timár 2013, Lemma 2, specialised to ℤ²] If A is finite and nn-connected, then
  ∂^out A := {y ∈ U(A) : y ~ a for some a ∈ A} is *-connected.
- (T2) [Timár 2013, Theorem 4, specialised to ℤ²] If K is finite and *-connected, then
  Δ(K) := {y ∈ U(K) : y ≈ k for some k ∈ K} is nn-connected.
  (Connectivity to infinity is in both cases through nn-paths in the complement. These are the standard ℤ² instances of the
  quoted statements "outer boundaries of finite connected sets are *-connected, resp. of *-connected sets are connected".)

## 1. C4 (combinatorial lemma)

### 1.1 Conventions for C4(a)
π = (π_0 = 0, …, π_n) is an open SAW.
- A **switch at j** (1 ≤ j ≤ n−1): π_j is a turn (π_{j+1}−π_j ⊥ π_j−π_{j−1}) and π_j^* := π_{j−1}+π_{j+1}−π_j is open and ∉ π.
  Its *path part* is P = {j−1, j, j+1}, its *new sites* N = {π_j^*}, its **support** {π_{j−1}, π_j, π_{j+1}, π_j^*}.
- A **bump at i** (0 ≤ i ≤ n−1): w is a unit vector ⊥ π_{i+1}−π_i, a' = π_i+w and b' = π_{i+1}+w are open and ∉ π.
  Path part P = {i, i+1}, new sites N = {a', b'}, **support** {π_i, π_{i+1}, a', b'}.

(I take the support of a move to consist of the path sites it is attached to plus its new sites; see §1.3 for what happens
with a smaller convention.) The hypothesis "supports pairwise disjoint and contained in {π_0,…,π_{⌊n/2⌋}} ∪ (ℤ²∖π)" means: the
path parts are pairwise disjoint index intervals contained in [0, ⌊n/2⌋], and the new sites of distinct moves are distinct.

Adjacency facts. Switch: π_j^*−π_{j−1} = π_{j+1}−π_j and π_{j+1}−π_j^* = π_j−π_{j−1} are unit vectors, so π_{j−1} ~ π_j^* ~ π_{j+1}.
Bump: a'−π_i = w, b'−a' = π_{i+1}−π_i, π_{i+1}−b' = −w are unit vectors, so π_i ~ a' ~ b' ~ π_{i+1}.

### 1.2 Proof of C4(a)  [VALID]
Let m := min(k, ⌊n/4⌋). If m = 0 then N_n ≥ 1 because π is counted. Let m ≥ 1 and fix m of the moves, μ_1,…,μ_m, labelled so
that their path parts satisfy P_1 < P_2 < … < P_m (disjoint integer intervals are linearly ordered). For A ⊆ {1,…,m} let π^A be the
sequence obtained from π by performing every μ_r, r ∈ A: for a switch at j replace π_j by π_j^*; for a bump at i insert a', b'
(in this order) between π_i and π_{i+1}. Let b(A) be the number of bumps in A.

*Claim 1. π^A is an open SAW from 0 with n + 2b(A) steps.*
(i) Consecutive entries are adjacent. If π_j is replaced (switch μ_r at j), then π_{j−1}, π_{j+1} lie in supp μ_r, so no other move
replaces them, and no other move inserts sites on the edges {π_{j−1},π_j}, {π_j,π_{j+1}} (a bump there would contain π_j in its
support). Hence π^A reads …, π_{j−1}, π_j^*, π_{j+1}, … there, which is a nn-walk by the adjacency facts. If a', b' are inserted
(bump μ_r at i), then π_i, π_{i+1} ∈ supp μ_r are not replaced by any other move and no other move inserts on the same edge, so
π^A reads …, π_i, a', b', π_{i+1}, … there. Every other consecutive pair of π^A is an edge of π.
(ii) Self-avoidance. The entries of π^A are the sites π_l with l not replaced (pairwise distinct, π is a SAW) together with the new
sites of the moves in A; new sites are off π, a' ≠ b', and new sites of different moves are distinct (disjoint supports).
(iii) All entries are open; π_0 = 0 is never replaced (a switch has j ≥ 1). The length is n + 2b(A).

*Claim 2. If A ≠ A', the first n steps of π^A and π^{A'} differ.* Let r = min(A △ A'), say r ∈ A∖A', and s := min P_r. Every
μ_{r'} with r' < r is performed in both or in neither walk, and its path part lies in [0, s−1]. Hence the two walks coincide up to
their (unique) visit of π_s, which happens in both at time τ = s + 2β, β := #{r' < r : r' ∈ A, μ_{r'} a bump} ≤ m−1.
(π_s is not replaced in either walk: if μ_r is a switch at j then s = j−1; if it is a bump at i then s = i.) At time τ+1 the walk
π^A is at π_{s+1}^* (switch) or at a' (bump), while π^{A'} is at π_{s+1} (π_{s+1} ∈ supp μ_r is touched by no other move, and
μ_r ∉ A'). These sites differ since new sites are off π. Finally τ+1 ≤ ⌊n/2⌋ + 2(⌊n/4⌋−1) ≤ n−2, because s+1 ≤ max P_r ≤ ⌊n/2⌋.

Since n + 2b(A) ≥ n, the first n steps of π^A form an open SAW of n steps from 0; by Claim 2 the 2^m sets A give distinct ones.
Hence N_n ≥ 2^m = 2^{min(k,⌊n/4⌋)}. ∎

### 1.3 Remark on the support convention
If the support of a switch were only {π_j, π_j^*} (without the path neighbours), then two switches at consecutive turns
π_j, π_{j+1} may have disjoint supports but cannot be performed together: with u = π_j−π_{j−1}, v = π_{j+1}−π_j, w = π_{j+2}−π_{j+1}
(u, w ⊥ v) one gets π_{j+1}^* − π_j^* = u − v + w, which is a unit vector only if w = −u, and in that case π_{j+1}^* = π_{j−1} ∈ π
(so the second switch is not admissible). For w = u (staircase) the two new sites are at ℓ¹-distance 3. So Claim 1 fails under
that convention, and **the inequality itself is then false**. Explicit counterexample (verified by exhaustive enumeration,
`code_blindD/c4_minimal_counterexample.py`, and by hand): n = 12,
π = (0,0),(1,0),(1,1),(2,1),(2,2),(2,3),…,(2,10); turns π_1, π_2, π_3 with switch sites (0,1), (2,0), (1,2); open set = π ∪ {(0,1),(2,0),(1,2)}.
The "small" supports {π_j, π_j^*} (j = 1,2,3) are pairwise disjoint and lie in {π_0,…,π_6} ∪ (ℤ²∖π), so that reading would give
N_12 ≥ 2^{min(3,3)} = 8; but N_12 = 7 (a 12-step SAW must leave the 8-site block [0,2]²∖{(0,2)} through (2,2) after j ∈ {4,6} steps:
5 directed walks for j = 4 and 2 zig-zag walks for j = 6; j = 8 is impossible by parity). Under the convention of §1.1 these three
switches pairwise overlap and C4(a) only claims N_12 ≥ 2. **Conclusion:** C4(a) is VALID exactly when "support" includes the path
neighbours of a switched site (for bumps, including π_i, π_{i+1} is what the proof uses). Any application of C4(a) must use moves whose
path parts {j−1,j,j+1} / {i,i+1} are pairwise disjoint; the application in §4 below does (it uses bumps only, at edges two apart).
Random tests of the §1.1 version (300 random configurations, n ≤ 16) and of C4(b) (200 configurations) found no violation
(`code_blindD/c4_check.py`).

### 1.4 Proof of C4(b)  [VALID]
W = (W_0 = 0, …, W_L) is an open SAW; a U-turn at i means W_{i+3} ~ W_i; U-turn indices i_1 < … < i_k satisfy i_{j+1} ≥ i_j + 3 and
i_k ≤ n−1; t ≥ 0 is an integer with L − 2t ≥ n. For A ⊆ {1,…,k} let W^A be W with the entries of index i_j+1, i_j+2 (j ∈ A) deleted.

*W^A is an open SAW from 0 with L − 2|A| steps.* The deleted index pairs are disjoint (spacing ≥ 3), and an index i_j or i_j+3 is
never deleted (i_j ∈ {i_{j'}+1, i_{j'}+2} or i_j+3 ∈ {i_{j'}+1, i_{j'}+2} would force 1 ≤ |i_j − i_{j'}| ≤ 2). So consecutive entries
of W^A are either W_l, W_{l+1} or W_{i_j}, W_{i_j+3} (j ∈ A), adjacent in both cases. W^A is a subsequence of W (hence self-avoiding
and open) and keeps W_0 = 0 (deleted indices are ≥ 1).

*Distinctness.* For |A|, |A'| ≤ t both walks have ≥ L − 2t ≥ n steps. If A ≠ A', let j = min(A △ A'), say j ∈ A∖A'. Both walks
agree up to their visit of W_{i_j}, at the common time τ = i_j − 2|{j' < j : j' ∈ A}| ≤ i_j ≤ n−1; at time τ+1 the first is at
W_{i_j+3} and the second at W_{i_j+1} (index i_j+1 can only be deleted by U-turn j), and W_{i_j+3} ≠ W_{i_j+1}. As τ+1 ≤ n, the
n-step truncations differ. Therefore N_n ≥ #{A ⊆ [k] : |A| ≤ t} = Σ_{s=0}^{min(k,t)} C(k,s). ∎

---

## 2. C3 from C2, (G1), (G2)  [VALID]

Setting: ω i.i.d. with law ν on a finite Θ, max Θ = 1, p_1 = ν({1}) ≥ 0.99, c_Θ = 1 − max(Θ∖{1}) > 0. Trivial cases: if
Θ = {1} or p_1 = 1, then a.s. every walk is maximal and |Π_max| = |SAW_n| ≥ 2^n, so the probability is 0 once 2^n > 2^{t_n}.
Assume p_1 ∈ [0.99, 1). Declare x *open* iff ω_x = 1; this is Bernoulli site percolation with q = p_1 ∈ [0.99,1), so C1–C2 apply
(with the δ_1, n_1 of C1 for this q; in my proof of C1 they are even uniform in q).

Facts. (F1) W_π = n+1 − Σ_{i=0}^n (1−ω_{π_i}) with every term ≥ 0, so M_n ≤ n+1, with equality iff some SAW_n is open; on
{M_n = n+1}, Π_max is exactly the set of open walks and |Π_max| = N_n. (F2) If π ∈ Π_max then
A_π := {π_i : ω_{π_i} ≠ 1} has |A_π| ≤ (n+1−M_n)/c_Θ, since each such site contributes 1−ω ≥ c_Θ.

Let m := ⌈t_n⌉, t_n = c_Θ√n/ln n. Then
{|Π_max| ≤ 2^{t_n}} ⊆ {M_n ≤ n+1−m} ∪ ℰ ∪ {1 ≤ N_n ≤ 2^{t_n}},  ℰ := {n+1−m < M_n < n+1, |Π_max| ≤ 2^{t_n}}.

*First and third events.* By (G2), P(M_n ≤ n+1−m) ≤ 40^{−(m−1)} ≤ e^{−3.688(t_n−1)}. For n large, t_n ≤ δ_1 n, so by C2
P(1 ≤ N_n ≤ 2^{t_n}) ≤ P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−2√n}.

*The event ℰ, via (G1).* All events involved depend only on ω restricted to B_n (finite probability space Θ^{B_n}). Take
ℱ := {(π, A) : π ∈ SAW_n, A ⊆ {π_0,…,π_n}}, 𝒮(ω) := {(π, A_π(ω)) : π ∈ Π_max(ω)} (so |𝒮(ω)| = |Π_max(ω)| ≥ 1),
T(ω,(π,A)) := the configuration equal to 1 on A and to ω elsewhere, and ℰ' := {1 ≤ N_n ≤ 2^{t_n}}.
- *T maps into ℰ'.* Let ω' = T(ω,(π,A)) with ω ∈ ℰ. π is ω'-open, so N_n(ω') ≥ 1. If π'' is any ω'-open SAW_n, then ω_z = 1 for
  z ∈ π''∖A and, by (F1) and A∩π'' ⊆ A, W_{π''}(ω) = n+1 − Σ_{z∈A∩π''}(1−ω_z) ≥ n+1 − Σ_{z∈A}(1−ω_z) = W_π(ω) = M_n(ω). So
  π'' ∈ Π_max(ω), whence N_n(ω') ≤ |Π_max(ω)| ≤ 2^{t_n}.
- *Condition of (G1) with ε = 1.* Fix ω' and F = (π, A). Every ω ∈ ℰ with F ∈ 𝒮(ω), T(ω,F) = ω' agrees with ω' off A and has
  ω_z ∈ Θ∖{1} on A. Hence P(those ω) ≤ P(ω'|_{B_n∖A})·(1−p_1)^{|A|} ≤ P(ω'|_{B_n∖A})·p_1^{|A|} = P(ω'), as p_1 ≥ 1/2.
- *Bound on 𝒯(ω').* If (π,A) ∈ 𝒯(ω'), then π is one of the N_n(ω') ≤ 2^{t_n} ω'-open walks, and A ⊆ π with
  |A| ≤ K := ⌈m/c_Θ⌉ − 1 < m/c_Θ by (F2) (on ℰ, n+1−M_n < m). So |𝒯(ω')| ≤ 2^{t_n} Σ_{i≤K} C(n+1,i) ≤ 2^{t_n}(n+2)^{K}
  (using Σ_{i≤K} C(N,i) ≤ Σ_{i≤K} N^i ≤ (N+1)^K).
(G1) gives P(ℰ) ≤ 2^{t_n}(n+2)^{m/c_Θ}·P(ℰ') ≤ exp(t_n ln 2 + (m/c_Θ) ln(n+2) − 2√n). Since m/c_Θ ≤ √n/ln n + 1/c_Θ and
ln(n+2)/ln n ≤ 1 + 2/(n ln n), the exponent is ≤ −√n + t_n ln 2 + 1 + ln(n+2)/c_Θ.

*Conclusion.* P(|Π_max| ≤ 2^{t_n}) ≤ e^{−3.688(t_n−1)} + e^{−√n + t_n ln 2 + 1 + ln(n+2)/c_Θ} + e^{−2√n}. Since t_n → ∞ and
t_n = o(√n), each term is ≤ e^{−3t_n}/3 for n ≥ n_0(ν) (first term: needs 0.688 t_n ≥ 3.688 + ln 3). ∎

Remarks. (i) The factor 2 in e^{−2√n} of C2 is what beats the entropy (n+2)^{m/c_Θ} ≈ e^{√n} of the positions of the non-1 sites;
with C2 in the weaker form e^{−c√n}, c ≤ 1, this argument would need a smaller t_n. (ii) The only property of p_1 used in (G1) is
p_1 ≥ 1/2 (ε = 1); p_1 ≥ 0.99 enters through C2 and (G2).

---

## 3. Finite clusters; C2 from C1  [VALID]

**Lemma B.** Suppose C := C(0) is finite and non-empty. Let h (resp. w) be the number of rows (resp. columns) of ℤ² that meet C,
and Γ := ∂^out C (notation of §0). Then (i) every site of Γ is closed; (ii) Γ is *-connected; (iii) |Γ| ≥ h + w;
(iv) Γ contains a site (−j, 0) with 1 ≤ j ≤ w.

*Proof.* (i) y ∈ Γ is nn-adjacent to C and y ∉ C; an open such y would belong to C. (ii) is (T1). (iii) For a row y meeting C let
x_L(y), x_R(y) be the smallest and largest abscissae of C in that row, and L_y := (x_L(y)−1, y), R_y := (x_R(y)+1, y). They are not
in C, are nn-adjacent to C, and the horizontal ray from L_y to the left (from R_y to the right) avoids C, so L_y, R_y ∈ Γ.
Likewise, for a column x meeting C, the sites T_x, B_x just above the highest and below the lowest site of C in that column are in
Γ. The 2h sites L_y, R_y are pairwise distinct, and so are the 2w sites T_x, B_x; a site of Γ equals at most one of the L/R sites
(they are indexed by its row, and L_y ≠ R_y) and at most one of the T/B sites. Hence 2h + 2w ≤ 2|Γ|. (iv) L_0 = (x_L(0)−1, 0)
with x_L(0) ≤ 0 (as 0 ∈ C) and x_L(0) ≥ min_x C ≥ −(w−1). ∎

**Corollary B.** For every integer r ≥ 1, P(|C(0)| < ∞ and h + w ≥ r) ≤ Σ_{ℓ≥r} ℓ λ^ℓ ≤ (r+1) λ^r/(1−λ)².

*Proof.* On this event Γ is a closed *-connected set of some size ℓ ≥ r containing a site (−j,0), 1 ≤ j ≤ w ≤ ℓ. For fixed ℓ
there are ≤ ℓ choices of that site and ≤ (8e)^ℓ *-connected sets of size ℓ containing it, each closed with probability p^ℓ.
(Σ_{ℓ≥r} ℓλ^ℓ = λ^r (r(1−λ)+λ)/(1−λ)².) ∎

**Proof of C2 (given C1).** Let n ≥ n_1, R = ⌊n/136⌋, F := {0 ↔ ∂B_R}. On F^c the cluster C(0) is contained in B_{R−1}, hence
finite; on {N_n ≥ 1} it contains the n+1 distinct sites of an open SAW, so n+1 ≤ |C(0)| ≤ hw and h + w ≥ 2√(hw) ≥ 2√(n+1).
Therefore, by C1 and Corollary B with r = ⌈2√(n+1)⌉,
P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ P(F, N_n ≤ 2^{δ_1 n}) + P(n+1 ≤ |C(0)| < ∞) ≤ e^{−δ_1 n} + (2√(n+1)+2)(1−λ)^{−2} e^{−1.5258·2√(n+1)}.
The last term is ≤ e^{−3√n} for n large (3.05 > 3), and e^{−δ_1 n} + e^{−3√n} ≤ e^{−2√n} for n large. ∎

(The constant 2 in C2 is not sharp for this argument: any constant < 2 ln(1/λ) ≈ 3.05 works, uniformly in q ∈ [0.99,1).)

---

## 4. C1  [VALID]

### 4.1 Reduction
Let F := {0 ↔ ∂B_R}. Then P(F, N_n ≤ 2^{δ_1 n}) ≤ P(F, |C(0)| < ∞) + P(|C(0)| = ∞, N_n ≤ 2^{δ_1 n}).
On F ∩ {|C(0)| < ∞}, C(0) contains 0 and a site z with ‖z‖_∞ ≥ R, so h ≥ R+1 or w ≥ R+1, whence h + w ≥ R+2, and Corollary B gives
**P(F, |C(0)| < ∞) ≤ (R+3) λ^{R+2}/(1−λ)².**
So C1 follows from:

**Proposition 4.1.** There is an absolute n_* such that for all q ∈ [0.99, 1) and n ≥ n_*,
P(|C(0)| = ∞, N_n < 2^{n/100}) ≤ e^{−n/400}.

Given Proposition 4.1, with δ_1 := 1/1000 and R = ⌊n/136⌋ (so R+2 ≥ n/136 + 1):
P(F, N_n ≤ 2^{n/1000}) ≤ (n/136+3)(1−λ)^{−2} e^{−1.5258(n/136+1)} + e^{−n/400} ≤ e^{−n/1000} for n ≥ n_1 (absolute).
Only the first term involves R: for R = ⌊εn⌋ with any fixed ε > 0 the same proof gives C1 with δ_1 = min(1/1000, ε). So the
constant 136 plays no role, and δ_1, n_1 are uniform in q ∈ [0.99, 1). (DKNPS Theorem 1 is not used.)

<!-- C1 proof continues below -->

