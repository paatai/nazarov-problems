# Blind reconstruction D — target `saw-maximal-paths`

- Role: blind reconstructor, **level 1** (statements C1–C4 only, as given in the task message).
- Files read: `targets/ROLES.md`, the source paper (DKNPS, `data/src/P121/exponentially-many-paths-finite5.tex`).
  No other file of `targets/saw-maximal-paths/` was opened. No comparison with the written proof was possible
  under the blindness rule; that comparison is left to the coordinator.
- Scratch code: `targets/saw-maximal-paths/code_blindD/` (numerics are evidence only).

## Verdicts (summary; details below)

| claim | verdict | remark |
|---|---|---|
| C4(a) | VALID | under the convention that the support of a move contains the path sites it is attached to (switch: π_{k−1},π_k,π_{k+1},π_k^*; bump: π_i,π_{i+1},a',b'; §1.1). If a switch's support is only {π_k, π_k^*}, the statement is FALSE: verified counterexample with n = 12, k = 3, N_12 = 7 < 8 (§1.3) |
| C4(b) | VALID | as stated |
| C3 | VALID | from C2 + (G1) + (G2); uses ε = 1 in (G1) because p_1 ≥ 1/2 |
| C2 | VALID | from C1 + a Peierls bound for finite clusters of ≥ n+1 sites (exponent ≈ 3.05√n > 2√n) |
| C1 | VALID | new independent proof (ray-with-detours + bumps + C4(a)), **not** using DKNPS Thm 1; constants uniform in q ∈ [0.99,1); the constant 136 can be replaced by any 1/ε, ε>0 |

Status of the write-up: complete (level 1 sufficed; no level-2 lemma statements were needed).

---

## 0. Notation and standard facts used

- Sites of ℤ²; x ~ y (nn-adjacent) if ‖x−y‖₁ = 1; x ≈ y (*-adjacent) if 0 < ‖x−y‖_∞ ≤ 1. Every site has 4 nn-neighbours and 8 *-neighbours.
- p = 1−q ≤ 0.01, λ := 8e·p ≤ 0.08e < 0.21747, ln(1/λ) ≥ 1.5257.
- For a closed site x, K(x) is its closed *-cluster (maximal *-connected set of closed sites containing x); K(x) = ∅ if x is open.
- a_s := number of *-connected sets of s sites containing a fixed site. Tool: a_s ≤ (8e)^s; trivially a_1 = 1.
- Every *-connected set A ∋ x with |A| ≥ s contains a *-connected subset of exactly s sites containing x (add sites one at a time
  along a breadth-first order of A from x). Hence (**Peierls**)  P(|K(x)| ≥ s) ≤ a_s p^s ≤ λ^s for s ≥ 1.
- For a finite set A, U(A) denotes the unique infinite nn-connected component of ℤ² ∖ A.
- (T1) [Timár 2013, Lemma 2, specialised to ℤ²] If A is finite and nn-connected, then
  ∂^out A := {y ∈ U(A) : y ~ a for some a ∈ A} is *-connected.
- (T2) [Timár 2013, Theorem 4, specialised to ℤ²] If K is finite and *-connected, then
  Δ(K) := {y ∈ U(K) : y ≈ k for some k ∈ K} is nn-connected.
  (Connectivity to infinity is in both cases through nn-paths in the complement. Checked against the arXiv version of Timár's
  paper (arXiv:0711.1713): Lemma 2, "in particular, any finite connected subset of ℤ^d has a *-connected exterior ℤ^d-boundary",
  where the exterior part consists of boundary vertices starting an infinite path with no vertex in the set; Theorem 4, "in
  particular, if C ⊂ ℤ^d is finite and *-connected, then the subset of its exterior outer boundary in ℤ^{d*} that is accessible
  by an infinite path in ℤ^d∖C is ℤ^d-connected". These are exactly (T1) and (T2).)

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
N_12 ≥ 2^{min(3,3)} = 8; but N_12 = 7 (a 12-step SAW cannot stay in the 8-site block [0,2]²∖{(0,2)}, so it reaches (2,2) at some
step j and then runs up the dead-end tail, which forces 4 ≤ j ≤ 7 and j even (parity), i.e. j ∈ {4,6}: 5 directed walks for j = 4
and 2 zig-zag walks for j = 6). Under the convention of §1.1 these three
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
P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ P(F, N_n ≤ 2^{δ_1 n}) + P(n+1 ≤ |C(0)| < ∞) ≤ e^{−δ_1 n} + (2√(n+1)+2)(1−λ)^{−2} e^{−1.5257·2√(n+1)}.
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
P(F, N_n ≤ 2^{n/1000}) ≤ (n/136+3)(1−λ)^{−2} e^{−1.5257(n/136+1)} + e^{−n/400} ≤ e^{−n/1000} for n ≥ n_1 (absolute).
Only the first term involves R: for R = ⌊εn⌋ with any fixed ε > 0 the same proof gives C1 with δ_1 = min(1/1000, ε). So the
constant 136 plays no role, and δ_1, n_1 are uniform in q ∈ [0.99, 1). (DKNPS Theorem 1 is not used.)

### 4.2 Two counting estimates
**Lemma S.** Let L be a set of N sites and S_L := Σ |K|, the sum over the distinct closed *-clusters K meeting L. Then
P(S_L ≥ N/2) ≤ e^{−0.0432 N}.

*Proof.* A.s. every closed *-cluster is finite (P(|K(x)| ≥ s) ≤ λ^s → 0). If S_L ≥ N/2, let K_1,…,K_j be the distinct clusters
meeting L and x_i ∈ K_i ∩ L (distinct, since the K_i are disjoint). So there exist j ≤ N, distinct x_1,…,x_j ∈ L, and pairwise
disjoint *-connected sets K_i ∋ x_i of sizes s_i ≥ 1 with Σ s_i ≥ N/2, all closed; for given disjoint sets the probability that all
are closed is p^{Σ s_i}. Given x_i and s_i there are a_{s_i} choices of K_i. Using 𝟙{Σ s_i ≥ N/2} ≤ e^{θ(Σ s_i − N/2)},
P(S_L ≥ N/2) ≤ e^{−θN/2} Σ_{j} C(N,j) G^j = e^{−θN/2}(1+G)^N,  G := Σ_{s≥1} a_s p^s e^{θs} ≤ p e^θ + Σ_{s≥2} (λe^θ)^s
(a_1 = 1 and a_s p^s ≤ λ^s). With e^θ = 3/2, p ≤ 0.01, λ ≤ 0.21747: λe^θ ≤ 0.32620, G ≤ 0.015 + 0.32620²/0.67380 ≤ 0.17292,
ln(1+G) ≤ 0.1595, θ/2 ≥ 0.20273; so the bound is ≤ e^{−0.0432N}. ∎

**Binomial bound.** If Z is the number of closed sites in a fixed set of N sites, P(Z ≥ N/20) ≤ C(N,k)p^k with k = ⌈N/20⌉,
≤ (eNp/k)^k ≤ (20ep)^k ≤ (0.2e)^{N/20} = e^{−0.03047N}.

### 4.3 The ray walk with detours
Write r_x := (x,0) and, for a finite set K, I_K := {min_x K − 1, …, max_x K + 1} (min_x, max_x = extreme abscissae). Since the
abscissae of a *-connected set form an integer interval, the number of columns met by K, ext(K) := max_x K − min_x K + 1, is ≤ |K|.
Every site of Δ(K) has abscissa in I_K.

Fix n and assume **(H)**: |C(0)| = ∞ and every closed *-cluster meeting {r_0,…,r_n} is finite. Define a finite walk ψ:
put f_0 := 0. Given an open ray site r_{f_{i−1}} with f_{i−1} < n already reached: if r_x is open for all f_{i−1} ≤ x ≤ n, walk right
to r_n and stop. Otherwise let c_i := min{x > f_{i−1} : r_x closed} (≤ n), K_i := K(r_{c_i}), g_i := max{x : r_x ∈ K_i}, f_i := g_i + 1;
walk right from r_{f_{i−1}} to r_{c_i−1}, then follow a path D_i inside Δ(K_i) from r_{c_i−1} to r_{f_i} (fixed deterministic rule,
e.g. lexicographically first shortest path); stop if f_i ≥ n, otherwise continue. As c_{i+1} > f_i > c_i the procedure stops.

*Validity.* (a) r_0 = 0 is open (|C(0)| = ∞). (b) r_{c_i−1} ∈ Δ(K_i): it is open (ray sites in [f_{i−1}, c_i−1] are open by the choice
of c_i), nn-adjacent to r_{c_i} ∈ K_i, and joined to 0 by the open walk built so far, so it lies in C(0); C(0) is nn-connected,
infinite and disjoint from K_i, hence C(0) ⊆ U(K_i). (c) r_{f_i} ∈ Δ(K_i) and is open: r_{f_i} ∉ K_i (maximality of g_i), it is
nn-adjacent to r_{g_i} ∈ K_i, a closed site *-adjacent to K_i would belong to K_i, and the ray {r_x : x ≥ f_i} avoids K_i, so
r_{f_i} ∈ U(K_i). (d) Δ(K_i) is nn-connected by (T2) and consists of open sites (same maximality argument), so D_i exists, is open, and
has at most |Δ(K_i)| − 1 ≤ 8|K_i| steps. (e) The K_i are pairwise distinct (r_{c_{i+1}} lies to the right of every ray site of
K_1,…,K_i) and all meet {r_0,…,r_n}.

So ψ is an open nn-walk from 0 to a ray site r_X with X ≥ n. Its ray sites are visited only during the "ray segments"
[f_{i−1}, c_i−1] (and the final one), traversed left to right; the skipped ray positions [c_i, g_i] lie in I_{K_i}; the detour D_i lies
in the columns of I_{K_i}, and I_{K_i} ∋ c_i − 1, c_i, f_i.

**Lemma 4.2 (clean positions).** Let x ≥ 0 with x+1 ≤ n and x, x+1 ∉ ∪_i I_{K_i}. Then (i) ψ visits r_x and r_{x+1} exactly once, at
consecutive times τ, τ+1; (ii) ψ[0,τ] lies in {abscissa ≤ x}, ψ[τ+1, end] lies in {abscissa ≥ x+1}, and the only sites of ψ in
the columns x, x+1 are r_x and r_{x+1}; (iii) τ+1 ≤ (x+1) + 8 Σ_{i : c_i ≤ x} |K_i|.

*Proof.* x is not a skipped position, so it lies in a ray segment [f_{i−1}, c_i − 1] (or the final one); x ≠ c_i − 1 since otherwise
x+1 = c_i ∈ I_{K_i}; so x+1 lies in the same segment and ψ steps r_x → r_{x+1}. Each I_{K_l} is an integer interval avoiding x and
x+1: for l < i it contains f_l ≤ x, hence I_{K_l} ⊆ (−∞, x−1]; for l ≥ i it contains c_l ≥ c_i ≥ x+2, hence I_{K_l} ⊆ [x+2, ∞).
Detours D_l with l < i occur before time τ and lie in columns ≤ x−1; those with l ≥ i occur after τ+1 and lie in columns ≥ x+2;
ray segments before τ (after τ+1) lie at positions ≤ x (≥ x+1). This gives (i) and (ii). For (iii), the ray steps before time τ+1
are ≤ x+1 in number (disjoint sub-intervals of [0, x+1]) and the detours before are D_l, l < i, each with ≤ 8|K_l| steps; for
l < i one has c_l ≤ g_l < f_l ≤ f_{i−1} ≤ x, and conversely c_l ≤ x forces l < i (as c_i ≥ x+2). ∎

**Lemma 4.3 (loop erasure).** Let LE(ψ) be the chronological loop erasure: LE_0 = ψ_0, σ_k := max{t : ψ_t = LE_k},
LE_{k+1} := ψ_{σ_k+1}, until LE_k = ψ_end. It is an open SAW from 0 to r_X, so it has ≥ n steps, and σ_0 < σ_1 < …, so the
LE-index k of a site is ≤ σ_k. If x is as in Lemma 4.2, then r_x, r_{x+1} are consecutive in LE(ψ), the LE-index of r_{x+1} is
≤ τ+1, and (x,1), (x+1,1) ∉ LE(ψ).

*Proof.* Let k be the first index with σ_k ≥ τ. If k = 0, all visits of ψ_0 = 0 lie in ψ[0,τ] by Lemma 4.2(ii), so σ_0 ≤ τ. If k ≥ 1,
then σ_{k−1}+1 ≤ τ, so LE_k ∈ ψ[0,τ] and again all its visits are ≤ τ (Lemma 4.2(ii): ψ[0,τ] and ψ[τ+1,end] are disjoint). Hence
σ_k = τ, LE_k = r_x, LE_{k+1} = ψ_{τ+1} = r_{x+1} and σ_{k+1} = τ+1 (single visit). The last statement follows from Lemma 4.2(ii)
since LE(ψ) ⊆ ψ. ∎

### 4.4 Proof of Proposition 4.1
Parameters: s_0 := ⌈n/200⌉, ℓ := ⌊(⌊n/2⌋ − 4s_0 − 12)/5⌋, ℓ_2 := ℓ + s_0 + 2, N_2 := ℓ_2 + 1. Good event 𝒢:
- (g1) every closed *-cluster meeting {r_0,…,r_n} has fewer than s_0 sites;
- (g2) S := Σ |K| over the closed *-clusters K meeting {r_0,…,r_{ℓ_2}} satisfies S < N_2/2;
- (g3) Z_0 := #closed sites in {r_0,…,r_{ℓ_2}} satisfies Z_0 < N_2/20;
- (g4) Z_1 := #closed sites in {(x,1) : 0 ≤ x ≤ ℓ} satisfies Z_1 < (ℓ+1)/20.

*Probability.* By Peierls, Lemma S and the binomial bound,
P(𝒢^c) ≤ (n+1)λ^{s_0} + e^{−0.0432N_2} + e^{−0.03047N_2} + e^{−0.03047(ℓ+1)}. For n ≥ 10^4: s_0 ≥ n/200, ℓ ≥ 0.096n − 4.3,
N_2 ≥ 0.101n − 1.3, so P(𝒢^c) ≤ (n+1)e^{−0.00762n} + e^{−0.00436n+0.06} + e^{−0.00307n+0.04} + e^{−0.00292n+0.11} ≤ e^{−n/400}
for n ≥ n_* (absolute; nothing depends on q beyond p ≤ 0.01).

*Deterministic part.* Assume 𝒢 ∩ {|C(0)| = ∞}; then (H) holds by (g1), and ψ, LE(ψ) are defined. Let π be the first n steps of
LE(ψ) (an open SAW of n steps from 0). Call x ∈ {0,…,ℓ−1} *clean* if x, x+1 ∉ ∪_i I_{K_i} and (x,1), (x+1,1) are open.
1. *Far clusters are harmless.* If c_i > ℓ_2 then, by (g1), min_x K_i ≥ max_x K_i − (|K_i|−1) ≥ c_i − s_0 + 2 ≥ ℓ + 5, so
   I_{K_i} ⊆ [ℓ+4, ∞) contains no x, x+1 ≤ ℓ. The K_i with c_i ≤ ℓ_2 are among the clusters meeting {r_0,…,r_{ℓ_2}}.
2. *Counting.* A cluster K excludes at most |I_K| + 1 = ext(K) + 3 ≤ |K| + 3 values of x (those with x ∈ I_K or x+1 ∈ I_K); the
   number of clusters meeting {r_0,…,r_{ℓ_2}} is ≤ Z_0; a closed site (y,1) excludes ≤ 2 values. Hence
   #clean ≥ ℓ − S − 3Z_0 − 2Z_1 ≥ ℓ − 0.65 N_2 − 0.1(ℓ+1) ≥ 0.25ℓ − 0.00325n − 2.7 ≥ 0.02075n − 3.8   (n ≥ 10^4).
3. *Early position.* For clean x, Lemma 4.2(iii), (g2) and item 1 give τ+1 ≤ ℓ + 8S ≤ ℓ + 4N_2 = 5ℓ + 4s_0 + 12 ≤ ⌊n/2⌋. By
   Lemma 4.3, r_x = π_i, r_{x+1} = π_{i+1} for some i with i+1 ≤ ⌊n/2⌋, and (x,1), (x+1,1) are open and off π.
4. *Moves.* For clean x the bump at i with w = e_2 (⊥ π_{i+1} − π_i = e_1), a' = (x,1), b' = (x+1,1), is admissible, with support
   {r_x, r_{x+1}, (x,1), (x+1,1)} ⊆ {π_0,…,π_{⌊n/2⌋}} ∪ (ℤ²∖π). Choosing clean positions pairwise ≥ 2 apart (every second one in
   increasing order) gives k ≥ #clean/2 ≥ 0.0103n − 1.9 bumps with pairwise disjoint supports (in the sense of §1.1, path parts
   {i,i+1} disjoint).
5. By C4(a), N_n ≥ 2^{min(k,⌊n/4⌋)} ≥ 2^{n/100} for n ≥ 10^4.

Hence {|C(0)| = ∞, N_n < 2^{n/100}} ⊆ 𝒢^c for n ≥ n_*, and Proposition 4.1 follows. With §4.1 this proves C1 (δ_1 = 10^{−3},
any R = ⌊εn⌋, in particular R = ⌊n/136⌋). ∎

Arithmetic check of item 2: with s_0 ≤ n/200 + 1, N_2 = ℓ + s_0 + 3 ≤ ℓ + n/200 + 4, so
ℓ − 0.65N_2 − 0.1(ℓ+1) ≥ 0.25ℓ − 0.65(n/200 + 4) − 0.1, and ℓ ≥ (n/2 − 1/2 − 4(n/200+1) − 12)/5 − 1 = 0.096n − 4.3.
Item 3: S < N_2/2 gives 8S < 4N_2. Item 5: k ≥ (0.02075n − 3.8)/2 ≥ 0.010375n − 1.9 ≥ n/100 for n ≥ 5100, and ⌊n/4⌋ ≥ n/100;
so items 2–5 hold for all n ≥ 10^4.

### 4.5 Remarks on C1
- What is really proved: P(|C(0)| = ∞, N_n < 2^{n/100}) ≤ e^{−n/400} (uniformly in q ∈ [0.99,1)); the event {0 ↔ ∂B_R} enters
  only through P(0 ↔ ∂B_R, |C(0)| < ∞) ≤ poly(R)·λ^{R}. So the "136" is inessential, and C1 holds with R = ⌊εn⌋ for every ε > 0.
- Tools used: Peierls with the (8e)^k animal bound, (T1), (T2), independence (union bounds over disjoint closed sets — BK is not
  needed), and C4(a) with bumps only. DKNPS Theorem 1 is not needed (it would only give a q-dependent δ).
- The constants (1/100, 1/400, 1/1000) are crude; the Monte Carlo in §5 shows the actual fraction of usable bumps is much larger.

---

## 5. Numerics (evidence only; code in `code_blindD/`)
- `c4_minimal_counterexample.py`: exhaustive enumeration of the §1.3 example: N_12 = 7 < 8 (the 7 walks are listed).
- `c4_check.py`: (A) staircases with r = 2,…,5 (k = 2r−1 consecutive switches, small-support convention): N_n = 7, 24, 81, 274
  versus 2^k = 8, 32, 128, 512, i.e. that reading of C4(a) fails in every case (growth ≈ 3.4 per two turns, below 4). (B) 300 random
  configurations with the §1.1 convention: no violation of C4(a). (C) 200 random straight-line-with-U-turn walks: no violation
  of C4(b).
- `ray_detour_sim.py`: the construction of §4.3 at q = 0.99 (the worst q allowed), 20 samples each for n = 2000 and n = 20000:
  the construction never failed, every clean position gave an admissible bump (asserted in the code), and the number of chosen
  bumps in the first half was k ≥ 0.22n in all samples (the proof only guarantees n/100). Loop erasure removed almost nothing
  (mean |ψ| = 20398, mean |LE(ψ)| = 20394 for n = 20000).

## 6. Points a referee should check / possible weak spots
1. The meaning of "support" in C4(a) (§1.3): the statement is false with the small convention. My proof of C1 only uses bumps
   whose path parts {i,i+1} are pairwise disjoint, so it is unaffected; an official proof that uses switches at adjacent turns
   would not be.
2. (T2) is applied to closed *-clusters K and requires the starting/ending sites of each detour to be in U(K); this is where
   |C(0)| = ∞ is used (§4.3 (b)); without it (finite C(0)) the detour may not exist, which is why C1 needs the event
   {0 ↔ ∂B_R} and the separate bound P(0 ↔ ∂B_R, |C(0)| < ∞) ≤ poly(R)λ^R.
3. Loop erasure: Lemma 4.3 uses only that ψ[0,τ] and ψ[τ+1,end] are disjoint, which Lemma 4.2(ii) gives via the column
   separation; far-away clusters are excluded by (g1) (item 1 of §4.4).
4. C3 relies on the exact constant 2 in C2 (Remark (i) of §2); my C2 proof gives any constant < 3.05.
5. Uniformity: all constants in C1–C2 are uniform in q ∈ [0.99,1) (only p ≤ 0.01 is used); in C3 the threshold n_0 depends on
   ν through c_Θ.

