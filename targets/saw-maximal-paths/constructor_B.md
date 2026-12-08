# Constructor B — saw-maximal-paths, target (ML-Sat)

Status: complete first pass, written incrementally. Nothing here is audited.

## 0. Target and summary (updated at the end)
(ML-Sat): d = 2, site percolation with parameter q ≥ 0.99 (p := 1 − q ≤ 0.01; "open" = weight max Θ). N_n := number of
open SAWs of n steps from 0 (all n+1 sites open). Claim: ∃δ > 0 with P(1 ≤ N_n ≤ 2^{δn}) ≤ e^{−δn} for all large n.
By constructor A's S14, (ML-Sat) is equivalent to Q1 for every finite law with ν({max Θ}) ≥ 0.99.

Summary (details in §7):
- [proved] (ML-Sat) with an exponential rate on {0 ↔ ∂B_{⌊n/136⌋}} (Theorem B1).
- [proved] (ML-Sat) with rate e^{−2√n} (Corollary B2).
- [proved] For every law with ν({max Θ}) ≥ 0.99 in d = 2, there are at least 2^{c√n/ln n} maximal SAWs except with
  probability e^{−3c√n/ln n} (Theorem B10, a weak form of Q1).
- [proved] Reduction of (ML-Sat) to the confined case (Proposition B8).
- [proved] Local-move lemmas B9 and B11.
- Open: (ML-NM), the near-maximal fat confined case.
- [numerical] Evidence from exact enumeration in §4.

## 1. Notation, conventions, cited results
- Sites z ∈ ℤ². nn-adjacent: ‖z − z'‖_1 = 1; *-adjacent: ‖z − z'‖_∞ = 1. B_r := {z : ‖z‖_∞ ≤ r}. f(z) := z_1 + z_2.
- Sites are open independently with probability q ∈ [0.99, 1), p := 1 − q ∈ (0, 0.01]. (If q = 1, N_n = |SAW_n| ≥ 2^n.)
- A *path* is a sequence of sites with consecutive sites nn-adjacent (not necessarily self-avoiding); its *length* is the
  number of steps. *Open path*: all its sites open. N_n := #{open SAWs (π_0 = 0, …, π_n)}.
- C(0): the open nn-cluster of 0. {0 ↔ ∂B_R} := {there is an open path from 0 to some z with ‖z‖_∞ ≥ R} (implies 0 open).
- *Closed *-cluster*: a maximal *-connected set of closed sites. For a finite K ⊂ ℤ², O(K) := the unique infinite
  nn-component of ℤ² ∖ K; K *surrounds* 0 if 0 ∉ K ∪ O(K).
- NE path: a path whose steps are in {e_1, e_2}. Open_k(x) := set of open NE paths with k sites (k − 1 steps) starting at x.
  For a finite set A of open sites, F(A) := set of sites reachable from A by open NE paths (including A). F(A) is closed under
  *open forward steps*: w ∈ F(A), w + e_i open ⇒ w + e_i ∈ F(A).
- ρ_t := (t, 0), t ∈ ℤ (horizontal axis).

**Animal bound (A0)** [proved]. The number a(k) of *-connected sets of k sites containing a given site satisfies
a(k) ≤ (8e)^k. *Proof.* Fix an order of the 8 *-directions. Run breadth-first search inside the set from the given site and
record, for each processed site, the 8-bit word marking which *-neighbours are newly discovered members. The k words form a
string of 8k bits with exactly k − 1 ones, and the string determines the set. So a(k) ≤ C(8k, k−1) ≤ (8ek/(k−1))^{k−1} ≤
e(8e)^{k−1} ≤ (8e)^k for k ≥ 2 (using C(m,j) ≤ (em/j)^j and (1 + 1/(k−1))^{k−1} ≤ e); a(1) = 1. ∎
Below x_* := 8ep ≤ 8e/100 < 0.2175.

**Cited results (exact statements used).**
- [DKNPS, Thm 1] (arXiv v1, TeX line 236): "If (ω_x : x ∈ ℤ^d) are iid random variables taking values in a finite set
  Θ ⊂ ℝ, then there exists δ > 0 such that for every n large enough, P(|Π⃗^{(n)}_max| ≤ 2^{δn}) ≤ exp(−δn)." Here a directed
  path π = (π_1 = 0, …, π_n) has π_{i+1} − π_i ∈ {e_1, …, e_d}, its length n is its number of sites, and Π⃗^{(n)}_max is the
  set of directed paths of length n from 0 maximising W_π = Σ_{x∈π} ω_x.
- [T13, Lemma 2] (Á. Timár, *Boundary-connectivity via graph theory*, Proc. AMS 141 (2013) 475–480, Lemma 2, ℤ^d case;
  originally Deuschel–Pisztora 1996): if C ⊂ ℤ^d is finite and nn-connected, then the set of sites y ∉ C that are
  nn-adjacent to C and are the starting point of an infinite nn-path avoiding C is *-connected.
- [T13, Thm 4] (same paper, Theorem 4, second paragraph; originally Kesten 1986): "if C ⊂ ℤ^d is finite and *-connected,
  then the subset of its exterior outer boundary in ℤ^d_* that is accessible by an infinite path in ℤ^d ∖ C is
  ℤ^d-connected", i.e. ∂^ext_* C := {y ∉ C : y *-adjacent to C, y ∈ O(C)} is nn-connected.
- [U] Unicoherence of the 2-sphere (classical, e.g. Kuratowski, *Topology* II, §57): if S² = A ∪ B with A, B closed and
  connected, then A ∩ B is connected.
- [E] Euler: a finite digraph that is connected as an undirected graph and has in-degree = out-degree at every vertex has a
  closed walk using every edge exactly once.

## 2. The unconfined case [proved]

**Theorem B1.** Let 0.99 ≤ q < 1. There are δ_1 > 0 and n_1 such that for all n ≥ n_1, with R := ⌊n/136⌋,
  P(0 ↔ ∂B_R and N_n ≤ 2^{δ_1 n}) ≤ e^{−δ_1 n}.
One can take δ_1 := min(δ_D/2, 1/2000), with δ_D from Lemma B3.

### 2.1 Directed input
**Lemma B3** [proved, from DKNPS Thm 1]. There are δ_D > 0 and n_D such that for all x ∈ ℤ² and all k ≥ n_D,
P(Open_k(x) ≠ ∅ and |Open_k(x)| ≤ 2^{δ_D k}) ≤ e^{−δ_D k}.

*Proof.* Apply [DKNPS, Thm 1] with d = 2, Θ = {0,1}, ω_z := 1{z open} (i.i.d., Θ finite). If some NE path of k sites from 0
is open, the maximal weight among NE paths of length k is k, and Π⃗^{(k)}_max = Open_k(0). Hence the event in question (for
x = 0) is contained in {|Π⃗^{(k)}_max| ≤ 2^{δ_D k}}. For general x use that (ω_{x+z})_z has the same law as (ω_z)_z. ∎

### 2.2 Gluing
**Lemma B4 (gluing)** [proved]. Let P = (P_0 = 0, …, P_ℓ = b) be an open SAW with f(P_i) ≤ f(b) for all i, and let
γ = (γ_0 = b, γ_1, …, γ_m) be an open NE path. Then P ⊕ γ := (P_0, …, P_ℓ, γ_1, …, γ_m) is an open SAW of ℓ + m steps from
0, and γ ↦ P ⊕ γ is injective.

*Proof.* f(γ_j) = f(b) + j > f(b) ≥ f(P_i) for j ≥ 1, so γ_j ∉ P; the γ_j are distinct since f is strictly increasing
along γ. Injectivity is clear. ∎

**Lemma B5 (entering a half-plane)** [proved]. Let Q = (Q_0 = 0, …, Q_ℓ = a) be an open path and γ = (γ_0 = a, …, γ_M) an
open NE path with M ≥ ℓ + 1. Put t := max_i f(Q_i) − f(a) + 1 and b := γ_t. Then 1 ≤ t ≤ ℓ + 1, and there is an open SAW P
from 0 to b with |P| ≤ 2ℓ + 1 and f ≤ f(b) on P; b has the open NE path (γ_t, …, γ_M) of M − t steps.

*Proof.* f changes by ±1 per step and Q ends at a after ℓ steps, so 0 ≤ max_i f(Q_i) − f(a) ≤ ℓ. The concatenation
Q ⊕ (γ_1, …, γ_t) is an open path from 0 to b of length ℓ + t; its sites satisfy f ≤ f(a) + t − 1 < f(b) (sites of Q) or
f = f(a) + j ≤ f(b) (sites γ_j, j ≤ t). Let P be its loop erasure: a SAW from 0 to b whose sites are among those of the
concatenation (so open, with f ≤ f(b)) and whose length is at most ℓ + t ≤ 2ℓ + 1. ∎

### 2.3 A short open path to distance R
Let 𝒦 be the set of closed *-clusters meeting {ρ_0, …, ρ_R}, and Bad_1 := {Σ_{K∈𝒦} |K| ≥ 2R} (the sum is ∞ if some K is
infinite).

**Lemma B6** [proved]. (a) P(Bad_1) ≤ (8x_*²)^R ≤ 0.379^R.
(b) On {0 ↔ ∂B_R} ∖ Bad_1 there is an open path from 0 of length < 17R ending at ρ_t for some t ≥ R.

*Proof.* (a) Distinct clusters of 𝒦 are disjoint and each contains a first axis site ρ_j (j ∈ [0, R]); distinct clusters
have distinct j. On Bad_1, shrinking each cluster to a *-connected subset containing its first axis site (remove leaves of a
spanning tree), we find J ⊂ {0, …, R} and pairwise disjoint *-connected sets K_j ∋ ρ_j (j ∈ J) of closed sites with sizes
k_j ≥ 1, Σ_j k_j = 2R exactly. For fixed J and (k_j) there are at most Π_j a(k_j) ≤ (8e)^{2R} choices of the sets, each
closed with probability p^{2R}; there are ≤ 2^{R+1} sets J and ≤ C(2R−1, |J|−1) ≤ 2^{2R−1} size vectors. Hence
P(Bad_1) ≤ 2^{3R}(8ep)^{2R} = (8x_*²)^R, and 8x_*² < 8(0.2175)² < 0.379.

(b) Work on {0 ↔ ∂B_R} ∖ Bad_1; every K ∈ 𝒦 is finite with |K| < 2R.
*No K ∈ 𝒦 surrounds 0.* Suppose K surrounds 0. C(0) is nn-connected and avoids K, so C(0) ∩ O(K) = ∅. Take z ∈ C(0) with
‖z‖_∞ ≥ R, say |z_1| ≥ R (the case |z_2| ≥ R is the same with rows). An open path from 0 to z visits every column c between
0 and z_1 (R + 1 columns at least) at some site w ∉ O(K); the upward and the downward vertical rays from w are infinite
nn-paths, so each contains a site of K. Hence |K| ≥ 2(R + 1), a contradiction.
*Construction.* Start at ρ_0 = 0 with t = 0, and repeat while t < R. If ρ_{t+1} is open, step to it (t ← t+1). Otherwise
ρ_{t+1} lies in some K ∈ 𝒦 (since t + 1 ≤ R); let t' := 1 + max{s ≥ 0 : ρ_s ∈ K}. Then:
- ρ_t ∈ ∂^ext_* K: it is nn-adjacent to ρ_{t+1} ∈ K, not in K (open), and it is joined to 0 by the open path built so far,
  which avoids K; as 0 ∈ O(K), ρ_t ∈ O(K).
- ρ_{t'} ∈ ∂^ext_* K: it is not in K, it is nn-adjacent to ρ_{t'−1} ∈ K, so it is open (a closed site *-adjacent to K would
  belong to the closed *-cluster K), and the ray (ρ_s)_{s ≥ t'} avoids K, so ρ_{t'} ∈ O(K).
By [T13, Thm 4] there is a nn-path inside ∂^ext_* K from ρ_t to ρ_{t'} with at most |∂^ext_* K| − 1 ≤ 8|K| − 1 steps; its
sites are open (they are *-adjacent to K and not in K). Append it and set t ← t' (≥ t + 2). After jumping over K, all
later axis indices exceed those of K, so each K ∈ 𝒦 is used at most once. The procedure stops at some ρ_t with t ≥ R. The
axis steps number at most R, and the detours at most Σ_{K∈𝒦}(8|K| − 1) < 16R. ∎

### 2.4 Oriented contour
Let Bad_2 be the event that there is a finite nn-connected set A of open sites with 0 ∈ A, containing a site z with
|z_1| + |z_2| ≥ R, such that F(A) is finite.

**Lemma B7** [proved]. With β := 3p^{1/4} (≤ 3·10^{−1/2} < 0.9487),
P(Bad_2) ≤ (2/3) Σ_{L ≥ 2R+4} L β^L ≤ β^{2R+4}(26R + 300).

*Geometry.* Rotate: Φ(z) := (z_1 − z_2, z_1 + z_2) =: (u, s). Let D(z) := {y ∈ ℝ² : |y_1 − u| + |y_2 − s| ≤ 1} (the
"diamond" of z). The diamonds cover ℝ² with disjoint interiors; their vertices form V* := {(a, b) ∈ ℤ² : a + b odd}; every
edge [v, v + (±1, ±1)] lies in exactly two diamonds D(z), D(z') with z' − z ∈ {±e_1, ±e_2}; every vertex lies in exactly four
diamonds, cyclically ordered, consecutive ones sharing an edge. The two upper edges of D(z), [(u+1, s), (u, s+1)] and
[(u−1, s), (u, s+1)], are shared with D(z + e_1) and D(z + e_2): the forward neighbours. Traversed with D(z) on the left,
an upper edge has Δu = −1 (directions (−1, +1) and (−1, −1)) and a lower edge has Δu = +1.

*Proof.* Fix ω ∈ Bad_2 and A as in the definition. F := F(A) is finite, nn-connected (each site is joined to A by an NE path
inside F) and closed under open forward steps. W := ∪_{z∈F} D(z) is compact and connected. Let U be the unbounded component
of ℝ² ∖ W. Call a diamond D(w) with w ∉ F *outer* if int D(w) ⊂ U (int D(w) is connected and disjoint from W, so it lies in
one component). Let E be the set of edges D(z) ∩ D(w) with z ∈ F and D(w) outer, each oriented with D(z) on its left.

(i) *Balance.* A non-F, non-outer diamond cannot share an edge e with an outer one: the relative interior of e meets no
F-diamond, so it would join the two interiors inside ℝ² ∖ W. Around a vertex v, list the four diamonds counterclockwise.
An edge of E at v points into v if the F-diamond precedes the outer one in this order and out of v otherwise. Since outer
diamonds border only F-diamonds or outer diamonds, every maximal run of outer diamonds around v is entered from an
F-diamond and left to an F-diamond. So in-degree = out-degree at v.

(ii) *Connectedness.* ∂U = ∪_{e∈E} e. Indeed, e ∈ E lies in W and in the closure of int D(w) ⊂ U. Conversely, if y ∈ ∂U then
y ∈ W (otherwise y lies in an open component of ℝ² ∖ W, which is U or disjoint from the closure of U). A small disc around y is
covered by the diamonds containing y, and it meets U, hence meets the interior of some diamond D(w) ∋ y, which is outer;
y also lies in some F-diamond D(z). If D(z) ∩ D(w) is an edge, it is in E. If it is the vertex y, walk around y from D(w):
the first non-outer diamond is an F-diamond, and the edge before it is in E and contains y.
By [U] with A_0 := closure of U in S² (closed, connected) and B_0 := S² ∖ (U ∪ {∞}) = W ∪ (bounded components of ℝ² ∖ W)
(closed; connected because each bounded component has its boundary in W): A_0 ∩ B_0 = ∂U is connected. A finite union of
lattice edges is connected iff the graph (V(E), E) is connected.

(iii) By (i), (ii) and [E], E is traversed by one closed walk Γ of length L := |E| that never uses a segment twice, in
particular never reverses immediately. Γ determines E.

(iv) *Length.* For each integer c with min_W s ≤ c < max_W s, the line {s = c + ½} meets W in a nonempty compact set. The
open ray to the left of its leftmost point lies in U, so that point lies in the relative interior of an edge of E (the line
avoids V*); the same holds for the rightmost point, and the two edges differ. Distinct c give distinct edges. Hence
L ≥ 2(max_W s − min_W s), and likewise L ≥ 2(max_W u − min_W u). W contains D(0) and D(z), and
max(|z_1 − z_2|, |z_1 + z_2|) = |z_1| + |z_2| ≥ R, so L ≥ 2(R + 2).

(v) *Root.* Let s* := min{s : (0, s) ∈ W} ≤ −1. The ray below (0, s*) lies in U, so (0, s*) ∈ ∂U, and a point of an edge
with first coordinate 0 is a vertex; so Γ passes through the vertex (0, s*). By (iv), max_W s − min_W s ≤ L/2, and
(0, 1) ∈ D(0) ⊂ W, so 1 − L/2 ≤ s* ≤ −1: at most L/2 choices for the root (0, s*).

(vi) *Closed sites.* Σ Δu = 0 along Γ, so exactly L/2 edges of E are upper edges of their F-diamond D(z). The diamond across
is D(z + e_1) or D(z + e_2); it is outer, so its site is not in F although it is a forward neighbour of z ∈ F; hence it is
closed. Each diamond has two lower edges, so these sites form a set S(E) with |S(E)| ≥ L/4, determined by E.

(vii) The number of closed walks of length L from a given vertex that never reverse is ≤ 4·3^{L−1}. Summing over L ≥ 2R+4,
the root and Γ, P(Bad_2) ≤ Σ_L (L/2)·4·3^{L−1}·p^{L/4} = (2/3)Σ_L L β^L. Finally Σ_{L≥L_0} Lβ^L ≤ β^{L_0}(L_0/(1−β) +
β/(1−β)²) with 1/(1−β) < 19.5. ∎

(This is the classical contour argument for two-dimensional oriented percolation, as in Durrett, Ann. Probab. 12 (1984),
adapted to sites; the topological facts are made explicit above.)

### 2.5 Proof of Theorem B1
Let n be large, R = ⌊n/136⌋, so 17R ≤ n/8. Let Bad_3 be the union, over b with ‖b‖_1 ≤ n/4 + 1 and k ∈ [3n/4, n + 1], of
{Open_k(b) ≠ ∅, |Open_k(b)| ≤ 2^{δ_D k}}. By Lemma B3 (for 3n/4 ≥ n_D),
P(Bad_3) ≤ (n/2 + 3)²(n/4 + 2) e^{−(3/4)δ_D n}.

Fix ω ∈ {0 ↔ ∂B_R} ∖ (Bad_1 ∪ Bad_2 ∪ Bad_3).
1. Lemma B6(b) gives an open path Q* from 0 of length ℓ* < 17R ≤ n/8 ending at ρ_t with t ≥ R.
2. A := sites of Q* is finite, nn-connected, open, contains 0 and ρ_t with |t| + 0 ≥ R. As ω ∉ Bad_2, F(A) is infinite. As
   A is finite, F(A) contains sites w of level f(w) ≥ max_A f + 2n; the NE path from the corresponding a ∈ A to w has
   ≥ 2n steps. So some a ∈ A has an open NE path γ of M := 2n steps.
3. Let Q := Q* stopped at its first visit to a (length ℓ ≤ ℓ* < n/8). Lemma B5 gives b and an open SAW P from 0 to b with
   |P| ≤ 2ℓ + 1 < n/4 + 1, f ≤ f(b) on P, and an open NE path from b of 2n − t ≥ 2n − ℓ − 1 > n steps.
4. Put m := n − |P|, so 3n/4 − 1 < m ≤ n and Open_{m+1}(b) ≠ ∅. Since ‖b‖_1 ≤ |P| ≤ n/4 + 1 and ω ∉ Bad_3,
   |Open_{m+1}(b)| > 2^{δ_D (m+1)} ≥ 2^{(3/4)δ_D n}.
5. By Lemma B4, γ' ↦ P ⊕ γ' maps Open_{m+1}(b) injectively into the open SAWs of n steps from 0. So N_n > 2^{(3/4)δ_D n}.
Hence P(0 ↔ ∂B_R, N_n ≤ 2^{(3/4)δ_D n}) ≤ P(Bad_1) + P(Bad_2) + P(Bad_3) ≤ 0.379^R + β^{2R+4}(26R + 300) +
(n/2+3)²(n/4+2)e^{−(3/4)δ_D n}. With β² ≤ 0.9 and R ≥ n/136 − 1, the middle term is ≤ C n e^{−0.000775 n}, the first is
≤ C e^{−0.0071 n}. With δ_1 := min(δ_D/2, 1/2000) each term is ≤ e^{−δ_1 n}/3 for n large, and 2^{δ_1 n} ≤ 2^{(3/4)δ_D n}. ∎

*Remark.* Nothing in §2 uses q ≥ 0.99 beyond the two Peierls sums (x_* < 0.2175 in B6, β < 1 in B7); B7 needs p < 1/81.

## 3. The confined case: what is proved and the exact remaining statement

### 3.1 Stretched-exponential version of (ML-Sat)
**Corollary B2** [proved]. For 0.99 ≤ q < 1 and all large n,
P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−δ_1 n} + P(C(0) finite, |C(0)| ≥ n + 1) ≤ e^{−2√n}.

*Proof.* If N_n ≥ 1 then |C(0)| ≥ n + 1; if moreover {0 ↔ ∂B_R} fails, C(0) ⊂ B_{R−1} is finite. Theorem B1 handles
{0 ↔ ∂B_R}. On {C(0) finite, |C(0)| ≥ n+1} let Γ_0 be the set of sites y ∉ C(0), nn-adjacent to C(0), with y ∈ O(C(0)).
- Γ_0 is *-connected by [T13, Lemma 2] and consists of closed sites.
- Γ_0 surrounds 0: on an infinite nn-path from 0, the first site after the last visit to C(0) is in Γ_0.
- |Γ_0| ≥ 2√(n+1): for each column c meeting C(0), the site above the topmost C(0)-site of column c and the site below the
  bottommost one are in Γ_0 (the vertical rays beyond them avoid C(0)); so |Γ_0| ≥ 2·#columns, likewise ≥ 2·#rows, and
  #columns·#rows ≥ n + 1.
- Γ_0 meets the positive axis at some ρ_k and the negative axis at some ρ_{−k'} (k, k' ≥ 1); being *-connected,
  |Γ_0| ≥ k + k' + 1 > k.
By (A0), P(C(0) finite, |C(0)| ≥ n+1) ≤ Σ_{ℓ ≥ ℓ_0} ℓ a(ℓ) p^ℓ ≤ Σ_{ℓ≥ℓ_0} ℓ x_*^ℓ ≤ 1.64 ℓ_0 x_*^{ℓ_0}, ℓ_0 := ⌈2√(n+1)⌉,
and ln(1/x_*) > 1.52. ∎

So (ML-Sat) holds with failure probability e^{−2√n} instead of e^{−δn}, and with e^{−δ_1 n} on {0 ↔ ∂B_{⌊n/136⌋}}.
The rate √n is what the method can give: on {C(0) finite, |C(0)| ≥ n+1} the bound comes only from the confining circuit,
whose cost is e^{−O(√n)} [heuristic: a closed ring of length ≈ 4√(2n) around a box of area 2n with typical interior should
contain n-step open SAWs from 0 with probability bounded below; not proved here].

### 3.2 Exact remaining statement
**(ML-Conf)** There is δ > 0 with P(1 ≤ N_n ≤ 2^{δn}, C(0) finite) ≤ e^{−δn} for all large n.

**Proposition B8** [proved]. (i) Given Theorem B1, (ML-Sat) ⟺ (ML-Conf).
(ii) (ML-Conf) follows from the finite-volume statement
**(ML-Fin)** there are δ_F > 0 and n_F such that for all n ≥ n_F and every finite I ⊂ ℤ² with 0 ∈ I,
P(1 ≤ N^I_n ≤ 2^{δ_F n}) ≤ e^{−δ_F n}, where N^I_n := #{open n-step SAWs from 0 with all sites in I}
(a function of the sites of I only).
(iii) In (ii) it suffices to take the sets I = I(Γ) := the nn-component of 0 in ℤ² ∖ Γ, for *-connected sets Γ surrounding
0 with 2√(n+1) ≤ |Γ| ≤ ηn and Γ ⊂ B_R (any fixed η > 0).

*Proof.* (i) "⇒" is trivial. "⇐": {1 ≤ N_n ≤ 2^{δn}} ⊂ ({0 ↔ ∂B_R} ∩ {N_n ≤ 2^{δn}}) ∪ ({C(0) finite} ∩ {1 ≤ N_n ≤ 2^{δn}}).
(ii) Decompose {C(0) finite} according to Γ_0 = Γ (notation of B2). On {Γ_0 = Γ}: all sites of Γ are closed, and
C(0) ⊂ I(Γ), so N_n = N^{I(Γ)}_n, which depends only on the sites of I(Γ), disjoint from Γ. By independence,
P(Γ_0 = Γ, 1 ≤ N_n ≤ 2^{δn}) ≤ p^{|Γ|} P(1 ≤ N^{I(Γ)}_n ≤ 2^{δn}) ≤ p^{|Γ|} e^{−δ_F n} for δ ≤ δ_F. As in B2,
Σ_Γ p^{|Γ|} ≤ Σ_{ℓ≥1} ℓ x_*^ℓ = x_*/(1 − x_*)² < 0.36.
(iii) The Γ with |Γ| > ηn contribute ≤ Σ_{ℓ>ηn} ℓ x_*^ℓ ≤ e^{−ηn} for large n; |Γ_0| ≥ 2√(n+1) by B2; and on
{C(0) finite} ∖ {0 ↔ ∂B_R} one has Γ_0 ⊂ B_R. ∎

*Sanity checks on (ML-Fin)* [proved, elementary]. (a) If I induces a tree, N^I_n ≤ #{sites at ℓ¹-distance ≤ n} ≤ (2n+1)²,
so P(N^I_n ≥ 1) ≤ (2n+1)² q^{n+1}: (ML-Fin) holds for such I with any δ_F < −ln q ≈ 0.01. (b) For a width-1 corridor of
n + 1 sites, P(N^I_n = 1) = q^{n+1}: so δ_F ≤ −ln q is necessary; the exponent in (ML-Fin) is at most of order p.
(c) A naive "critical branching" counterexample (binary tree of open corridors with 2q^h = 1, for which P(N ≥ 1) decays
only polynomially while N stays polynomial) cannot be embedded in ℤ², by (a).

### 3.3 Local moves: the slack case
Let π = (π_0 = 0, …, π_n) be an open SAW.
- A *switch* at k ∈ [1, n−1]: π_k is a turn and y*_k := π_{k−1} + π_{k+1} − π_k is open and ∉ π.
  Support {π_{k−1}, π_k, π_{k+1}, y*_k}; effect: replace π_k by y*_k (length unchanged).
- A *bump* at i ∈ [0, n−1]: for some unit vector w ⊥ π_{i+1} − π_i, the sites a' := π_i + w, b' := π_{i+1} + w are open and
  ∉ π. Support {π_i, π_{i+1}, a', b'}; effect: replace the step π_i → π_{i+1} by π_i → a' → b' → π_{i+1} (length + 2).

**Lemma B9** [proved]. If π has k moves with pairwise disjoint supports, all supports contained in {π_0, …, π_{⌊n/2⌋}} ∪
(π^c), then N_n ≥ 2^{min(k, ⌊n/4⌋)}.

*Proof.* Keep k' := min(k, ⌊n/4⌋) of the moves. For a subset T, apply the moves of T. Disjoint supports mean that no
switched site is a neighbour (along π) of another switched site or an endpoint of a bumped step, so consecutive sites remain
adjacent; the new sites (y*'s, a', b') are off π and pairwise distinct, so the result π^T is an open SAW with
n + 2·#(bumps in T) ≤ n + n/2 steps. Let τ(T) be its first n steps. For T ≠ T', let μ be the move of T Δ T' that comes first
along π. π^T and π^{T'} coincide up to μ, and at μ one of them leaves π (to y* or a') while the other does not, at the same
index, which is ≤ n/2 + 2k' ≤ n. So τ(T) ≠ τ(T'). ∎

*Limits of B9.* An unused open site w adjacent to π_j gives a switch only if w is also adjacent to π_{j+2} or π_{j−2}.
Two unused open sites w, w' give a bump only if {w, w'} is the translate of some step {π_i, π_{i+1}} by a unit vector
perpendicular to it. Unused open sites can sit in
pockets that touch π only at single sites; then B9 gives nothing, and the remaining freedom (shortcut a pocket and extend
at the end, constructor A's "end reservoir") needs a free endpoint. In the *near-Hamiltonian* case (π covers all but o(n)
sites of C(0)) there are o(n) unused sites and B9 gives only 2^{o(n)} walks. Then counting must come from rearrangements
that keep the site set: 2×2 reversals (two parallel edges of a unit square traversed in the same direction), re-routing
inside fully open blocks traversed by a single strand (a 3×3 block entered and left at opposite corners has two
Hamiltonian traversals), and backbite moves at the free end. The boustrophedon of a box has none of the first two (rows are
traversed in alternating directions, every 3×3 block is crossed by three strands), so these moves cannot work for
*every* near-Hamiltonian walk; the count must come from some walks or from global counting.

**Lemma B11 (U-turn shortcuts)** [proved]. Let W = (W_0 = 0, …, W_L) be an open SAW. Call i a *U-turn* of W if W_{i+3} is
a nearest neighbour of W_i (then W_i, …, W_{i+3} are the four corners of a unit square). Let i_1 < … < i_k be U-turns with
i_{j+1} ≥ i_j + 3 and i_k ≤ n − 1, and let t ≥ 0 with L − 2t ≥ n. Then N_n ≥ Σ_{s ≤ min(k,t)} C(k, s).

*Proof.* For T ⊂ {1, …, k} with |T| ≤ t, delete W_{i_j+1}, W_{i_j+2} for every j ∈ T. The pairs deleted are disjoint and
never contain a W_{i_j} or W_{i_j+3}. Consecutive remaining sites are adjacent (W_{i_j} ~ W_{i_j+3}), and all sites are distinct
open sites of W. So W^T is an open SAW of L − 2|T| ≥ n steps; let τ(T) be its first n steps. For T ≠ T', let j be the least
element of T Δ T', say j ∈ T. Before W_{i_j} the two walks coincide, and W_{i_j} has the same index
i_j − 2|T ∩ [1, j)| ≤ n − 1 in both. The next site is W_{i_j+3} in W^T and W_{i_j+1} in W^{T'}, so τ(T) ≠ τ(T'). ∎

*Use.* B11 is the slack-case counterpart of B9: it turns slack L_max − n ≥ 2t into C(k, t) walks, which is exponential once
k ≥ c n and t ≥ c n. U-turns are abundant in near-space-filling walks built by doubling a comb-shaped spanning tree of a union
of open 2×2 blocks: each leaf block is traversed as a U-turn. The boustrophedon has only O(√n) U-turns (one per row end). So
in the slack case the remaining task is to *construct* a U-turn-rich open walk of length ≥ n + 2cn, with failure probability
e^{−δn}, in every fat region I(Γ). This is a coarse-graining statement (good = fully open 2×2 blocks, density ≥ q^4 ≥ 0.96)
that I expect to be provable but have not written [heuristic sketch, not proved]. It says nothing when L_max − n = o(n).

### 3.4 Consequence for Q1: a stretched-exponential form of Q1 [proved]
Setting of NOTE §2 / constructor A §1: d = 2, finite Θ normalised to max Θ = 1, p_1 := ν({1}) ≥ 0.99,
c_Θ := 1 − max(Θ ∖ {1}) > 0; a site is open iff its weight is 1 (so q = p_1, p = 1 − p_1 ≤ 0.01).

**Theorem B10** [proved; uses B2, constructor A's Lemma S5 (= DKNPS Lemma 6, finite space), the map of Lemma S8 with an
n-dependent δ, and S14(a); S5, S8, S14 are verified per NOTE]. Let t_n := c_Θ √n / ln n. For all large n,
P(|Π^{(n)}_max| ≤ 2^{t_n}) ≤ e^{−2√n} + 40^{−⌊t_n⌋} ≤ e^{−3 t_n}.

*Proof.* (1) Let ℰ_n := {M_n > n − t_n} ∩ {|Π_max| ≤ 2^{t_n}} and ℰ'_n := 𝒜_n ∩ {|Π_max| ≤ 2^{t_n}}, 𝒜_n = {M_n = n+1}.
The proof of S8 never uses that δ is constant. Take δ := t_n/n there:
- for ω ∈ ℰ_n and π ∈ Π_max(ω), S_π := {z ∈ π : ω_z < 1} has |S_π| ≤ s_n := (t_n + 1)/c_Θ, since
  Σ_{z∈π}(1 − ω_z) = n + 1 − M_n < t_n + 1;
- raising the weights on S_π to 1 gives ω' ∈ ℰ'_n, with Π_max(ω') = {σ ∈ Π_max(ω) : S_π ⊂ σ};
- the cost is ε = p_1^{s_n};
- |𝒯(ω')| ≤ 2^{t_n} Σ_{j≤s_n} C(n+1, j) ≤ 2^{t_n} (e(n+1)/s_n)^{s_n}, using C(N, j) ≤ (eN/j)^j and the fact that s ↦ (eN/s)^s
  increases on (0, N].
Lemma S5 gives P(ℰ_n) ≤ 2^{t_n} (e(n+1)/s_n)^{s_n} p_1^{−s_n} P(ℰ'_n). Here s_n = √n/ln n + 1/c_Θ, so
s_n ln(e(n+1)/s_n) ≤ (√n/ln n + 1/c_Θ)(½ ln n + ln ln n + 2) = ½√n + o(√n). Also t_n ln 2 = o(√n) and s_n ln(1/p_1) = o(√n).
On 𝒜_n the maximal SAWs are exactly the open SAWs, so ℰ'_n ⊂ {1 ≤ N_n ≤ 2^{δ_1 n}} once t_n ≤ δ_1 n. The proof of B2 bounds
the latter by e^{−δ_1 n} + 1.64 ℓ_0 x_*^{ℓ_0} ≤ 2e^{−3√n} for large n (ℓ_0 ≥ 2√(n+1), ln(1/x_*) > 1.52). Hence
P(ℰ_n) ≤ e^{(½+o(1))√n} · 2e^{−3√n} ≤ e^{−2√n}.
(2) S14(a) with m := ⌊t_n⌋ + 1 (so that n + 1 − m ≥ n − t_n) gives P(M_n ≤ n − t_n) ≤ 40^{−⌊t_n⌋}.
(3) {|Π_max| ≤ 2^{t_n}} ⊂ ℰ_n ∪ {M_n ≤ n − t_n}. The last inequality holds because 3.68(t_n − 1) − ln 2 > 3t_n for large n
and e^{−2√n} = o(e^{−3.1 t_n}). ∎

So for every finite law with ν({max Θ}) ≥ 0.99 in d = 2, the number of maximal n-step SAWs is at least exp(c√n/ln n),
except with probability exp(−c√n/ln n) (c = c_Θ ln 2 resp. 3c_Θ). This is a weak form of Q1, with 2^{δn} replaced by
2^{c√n/ln n} and e^{−δn} by e^{−3c√n/ln n}. Q1 itself does not follow: with failure probability e^{−2√n} in B2, the
S8 losses e^{s ln(en/s)} force s = O(√n/ln n). Any exponential rate in (ML-Conf) gives Q1 by S14(b).

## 4. Numerics on the confined, near-Hamiltonian case [numerical]
Code in `code_B/`:
- `nham.c`: exact DFS enumeration of open SAWs from a source in a rectangle with ≤ 64 sites and a given hole set (sites
  outside the rectangle closed). It prunes by the chessboard bound: from v, at most min(2B_opp, 2B_same + 1) further steps,
  where B_opp, B_same are the opposite- and same-colour sites in v's component of the unvisited open sites.
- `run_all.sh`: the runs. `summarize.py`: aggregation, output in `summary_B.txt`. Raw outputs are not kept.

Validation: the corner-start Hamiltonian path counts of the m×m grid, m = 2..7, come out as 2, 8, 52, 824, 22144, 1510446
(the known values). One 5×5 pattern (below) was rechecked by an independent unpruned brute force, with identical counts.
Notation: L_max is the longest open SAW from the source; N_k is the number of open k-step SAWs from the source;
r_j := log₂ N_{L_max−j} / (L_max − j).

### 4.1 Hole-free regions (N_{L_max} = number of Hamiltonian paths from the source)
| region, source | N_{L_max} | r_0 |
|---|---|---|
| m×m box, corner, m = 3, 4, 5, 6, 7 | 8, 52, 824, 22144, 1510446 | 0.375, 0.380, 0.404, 0.412, 0.428 |
| m×m box, centre, m = 5, 7 | 456, 946672 | 0.368, 0.414 |
| 2×L ladder, corner, L = 4, 8, 16, 24, 32 | L (exactly) | → 0 |
| 3×L strip, corner, L = 4, 8, 12, 16, 20 | 17, 332, 5552, 89792, 1440512 | 0.347 at L = 20 |
| 4×L strip, corner, L = 4, 8, 12 | 52, 3750, 204996 | 0.375 at L = 12 |

On the ladder, N_{L_max−1} = 7, 29, 121, 277, 497 and N_{L_max−2} = 10, 70, 590, 2070, 5022 are also polynomial. So width-2
regions are rigid, and fatness (|Γ| ≤ ηn, Proposition B8(iii)) is essential.

### 4.2 All hole sets of size h (exhaustive)
Minimum of N_{L_max} over all hole sets of size h (r_0 in brackets). "Centre" means (2,2) for m = 5, 6 and (3,3) for m = 7.
| box, source | h = 1 | h = 2 | h = 3 | h = 4 |
|---|---|---|---|---|
| 5×5 corner | 40 (0.23) | **1** | **1** | **1** |
| 5×5 centre | 90 (0.28) | 4 (0.09) | **1** | **1** |
| 6×6 corner | 590 (0.27) | 40 (0.16) | **1** | — |
| 6×6 centre | 396 (0.25) | 36 (0.16) | **1** | — |
| 7×7 corner | 24648 (0.31) | 439 (0.19) | — | — |
| 7×7 centre | 73308 (0.34) | — | — | — |

Medians of r_0: 6×6 corner, h = 1, 2, 3: 0.38, 0.34, 0.28; 7×7 corner, h = 1, 2: 0.41, 0.36. With two steps of slack, the
minima of r_2 are 0.24 for every 6×6 pattern with h = 3 and 0.41 for every 7×7 pattern with h = 2.

**Forcing examples (unique longest walk).** For the 5×5 box with source (0,0) and holes (2,0), (1,4), we get
L_max = 22 = |C(0)| − 1 and N_22, N_21, N_20 = 1, 14, 140. Rows top to bottom (S = source, # = hole):
`.#... / ..... / ..... / ..... / S.#..`
The site (0,4) has degree 1, so it is the last site. The site (1,0) has degree 2 and is not last, so S → (1,0) → (1,1) is
forced, and the forcing propagates through degree-2 constraints. The unique walk is
(0,0),(1,0),(1,1),(0,1),(0,2),(1,2),(2,2),(2,1),(3,1),(3,0),(4,0),(4,1),(4,2),(3,2),(3,3),(4,3),(4,4),(3,4),(2,4),(2,3),(1,3),
(0,3),(0,4).
6×6 examples with N_{L_max} = 1:
- source (0,0), holes (2,0), (2,3), (5,4);
- source (2,2), holes (0,2), (5,2), (1,0).
For a fixed number of holes, the minimum grows with the box: with h = 2 it is 1, 40, 439 for m = 5, 6, 7, and with h = 1 it is
40, 590, 24648.

### 4.3 Random holes (i.i.d. with density ρ)
r_0 lower decile / median, and median r_2. Samples: 400 (6×6), 60 (7×7), 200 (3×16 strip, corner source).
| region, source | ρ = 0.05 | ρ = 0.1 | ρ = 0.2 |
|---|---|---|---|
| 6×6 corner | 0.21 / 0.37; 0.50 | 0.13 / 0.27; 0.43 | 0.05 / 0.16; 0.33 |
| 6×6 centre | 0.22 / 0.33; 0.48 | 0.10 / 0.25; 0.42 | 0.04 / 0.15; 0.32 |
| 7×7 corner | 0.24 / 0.38; 0.49 | 0.13 / 0.29; 0.43 | 0.07 / 0.19; 0.33 |
| 7×7 centre | 0.24 / 0.33; 0.45 | 0.15 / 0.23; 0.38 | 0.06 / 0.16; 0.30 |
| 3×16 strip, corner (ρ = 0.02, 0.05, 0.1) | 0.19 / 0.34; 0.44 | 0.16 / 0.26; 0.38 | 0.12 / 0.20; 0.33 |

Share of samples with N_{L_max} = 1 (among those with L_max ≥ 8):
- 6×6: 0/398 and 1/400 at ρ = 0.05; 2/395 and 7/400 at ρ = 0.1; 26/373 and 36/399 at ρ = 0.2 (corner and centre);
- 7×7: 0/120 at ρ = 0.05 and 0.1; 4/115 at ρ = 0.2;
- 3×16 strip: 0, 0, 1 of about 200 at ρ = 0.02, 0.05, 0.1.
At ρ = 0.05, 40–51% of the samples have a Hamiltonian path of C(0); the rest lose sites to the chessboard imbalance.

### 4.4 Reading
1. The forcing examples show that no deterministic statement "few holes ⇒ many longest walks" holds at these sizes. Two or
   three holes next to the boundary create degree-1 and degree-2 sites, and the forced edges propagate through a 5×5 or 6×6
   box. In a proof, the confining boundary Γ plays the same role, since every site of I(Γ) next to Γ has reduced degree.
2. The forcing weakens as the box grows at fixed h (§4.2). With i.i.d. holes, the lower decile of r_0 stays at 0.2–0.24 for
   ρ = 0.05, with no visible downward trend from 6×6 to 7×7, and medians are close to the hole-free values. This is
   consistent with (ML-Fat) below with δ ≈ 0.1 at small density. At n ≤ 48, however, exponentially small failure
   probabilities cannot be tested.
3. Slack helps a lot (r_2 ≫ r_0 throughout), in line with Lemma B11. The hard case is n within o(n) of L_max.

## 5. The remaining gap: the smallest missing lemma
**Exact remaining statement.** (ML-Conf) (§3.2). By B8(i) it is equivalent to (ML-Sat), and by S14(b) to Q1 for every
finite law with ν({max Θ}) ≥ 0.99 in d = 2. It concerns only clusters enclosed by a closed *-circuit Γ_0 of length
between 2√(n+1) and ηn.

**Smallest sufficient finite-volume form.**
(ML-Fat) There are δ, η > 0 such that for all large n and every *-connected Γ ⊂ ℤ² ∖ {0} surrounding 0 with |Γ| ≤ ηn,
P(1 ≤ N^{I(Γ)}_n ≤ 2^{δn}) ≤ e^{−δn}, where I(Γ) is the nn-component of 0 in ℤ² ∖ Γ.

[proved] (ML-Fat) ⇒ (ML-Conf) ⇒ (ML-Sat), with rate min(δ, η)/2: this is the proof of B8(ii)–(iii).
Write s := L_max(C_{I}(0)) − n for the slack (C_I(0) is the open cluster of 0 in I). Then:
- **Slack case s ≥ εn.** By B11 it suffices to build, except with probability e^{−δn}, an open SAW from 0 of length
  ≥ n + εn with ≥ cn disjoint U-turns among its first n steps. [open; plausible via fully open 2×2 blocks and comb doubling,
  §3.3]
- **Near-maximal case s < εn: the core.**
  (ML-NM) There are δ, ε, η > 0 such that for Γ as above,
  P(N^{I(Γ)}_n ≤ 2^{δn}, n ≤ L_max(C_{I(Γ)}(0)) < n + εn) ≤ e^{−δn}.
  This is a statement about the number of near-longest paths from a fixed vertex in a random induced subgraph (holes of
  density ≤ 0.01) of a fat planar domain. It is the percolation analogue of Q1 restricted to space-filling walks.

**Evidence for (ML-NM).**
1. [numerical, §4.3] With i.i.d. holes of density 0.05 in 6×6 and 7×7 boxes, the lower decile of log₂N_{L_max}/L_max is
   about 0.2, and the median 0.33–0.38, close to the hole-free 0.40–0.43. Among the 120 7×7 samples at ρ ≤ 0.1, none
   has N_{L_max} = 1.
2. [numerical, §4.2] The worst case over all h-hole sets improves with box size at fixed h (h = 2: N_{L_max} ≥ 1, 40, 439
   for m = 5, 6, 7).
3. [heuristic] Given Γ, a violating family must have conditional probability e^{−o(n)}, so it must contain configurations
   whose holes have density ≈ p at all scales ≫ 1. Forcing in the bulk needs two holes next to a common site (density
   ≈ 6p² per site), so in a fat region forcing propagates only from the boundary layer along Γ, which has O(ηn) sites. The
   remaining bulk is a fully open region up to a sparse set of defects, and fully open boxes have ~2^{0.4n} Hamiltonian
   paths (§4.1).
4. [proved] The directed analogue (DKNPS Thm 1) and the unconfined case (B1) hold.

**Evidence against / obstacles.**
1. [numerical] Unique longest walks exist with only 2 holes (5×5) or 3 holes (6×6) (§4.2). So no deterministic "few
   holes" lemma exists at small sizes, and a proof must use that the holes are random and spread out, and must cope with
   the forced layer along Γ.
2. [numerical / proved] Rigid regions exist. Width-2 ladders have N_{L_max} = L (checked for L ≤ 32), and tree-like
   regions have polynomially many walks (§3.2(a)). They are excluded only through |Γ| ≤ ηn and the cost p^{Θ(length)} of thin
   interior parts.
3. [proved] The boustrophedon of a box is a Hamiltonian walk with no switch, no bump, no 2×2 reversal and only O(√n)
   U-turns. So a proof must select a good near-longest walk; it cannot argue for all of them.
4. [heuristic computation] The multi-valued map principle with "opening" maps (open s closed sites next to a walk to
   create switches) gives P(ℰ) ≤ 2^{δn+O(s)} C(O(n), s) (p/q)^s / C(#candidate closed sites, s). Typically there are ≍ pn
   candidate closed sites, so this is ≥ e^{−O(s)}: the information cost balances and gives no decay. A DKNPS-type argument
   alone does not close (ML-NM).

## 6. Ledger
| Claim | Where | Status |
|---|---|---|
| A0: lattice animals a(k) ≤ (8e)^k (nn/*-adjacency) | §1 | [proved] |
| B3: DKNPS input for directed open paths | §2.1 | [proved] from DKNPS Thm 1 |
| B4, B5: gluing; half-plane loop erasure | §2.2 | [proved] |
| B6: open path of length < 17R to the axis at distance ≥ R | §2.3 | [proved] (cites T13 Thm 4) |
| B7: oriented contour bound, p < 1/81 | §2.4 | [proved] (cites unicoherence, Euler) |
| **B1: (ML-Sat) on {0 ↔ ∂B_{⌊n/136⌋}}** | §2.5 | [proved] |
| **B2: P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−2√n}** | §3.1 | [proved] (cites T13 Lemma 2) |
| B8: (ML-Sat) ⟺ (ML-Conf); (ML-Fin) ⇒ (ML-Conf); reduction to I(Γ), \|Γ\| ≤ ηn | §3.2 | [proved] |
| Tree-like I: (ML-Fin) holds; the exponent in (ML-Fin) is at most of order p | §3.2 | [proved] |
| B9: k disjoint switches/bumps ⇒ N_n ≥ 2^{min(k, ⌊n/4⌋)} | §3.3 | [proved] |
| B11: U-turn shortcuts ⇒ N_n ≥ Σ_{s≤t} C(k, s) | §3.3 | [proved] |
| U-turn-rich long walks in fat regions (slack case of ML-Fat) | §3.3, §5 | [heuristic sketch] |
| **B10: d = 2, ν({max Θ}) ≥ 0.99: P(\|Π_max\| ≤ 2^{c_Θ√n/ln n}) ≤ e^{−3c_Θ√n/ln n}** | §3.4 | [proved] (uses S5, the S8 map, S14(a)) |
| Enumeration: boxes, ladders, strips, exhaustive and random holes | §4 | [numerical] |
| (ML-Fat), (ML-NM), (ML-Conf) ⟺ (ML-Sat) ⟺ Q1 (dominant top, d = 2) | §5 | open |

## 7. Summary
1. **[proved] Theorem B1.** (ML-Sat) holds with an exponential rate on {0 ↔ ∂B_{⌊n/136⌋}}. The ingredients are:
   - DKNPS Thm 1 for directed open paths;
   - an oriented-contour Peierls bound showing that the forward-reachable set of a large open set is infinite;
   - chemical-distance detours around closed *-clusters;
   - gluing a short SAW to a directed path in a half-plane.
2. **[proved] Corollary B2.** P(1 ≤ N_n ≤ 2^{δ_1 n}) ≤ e^{−2√n}, i.e. (ML-Sat) with a stretched-exponential rate. The
   whole remaining difficulty is the confined event {C(0) finite, |C(0)| > n}, of probability e^{−Θ(√n)}.
3. **[proved] Theorem B10 (weak Q1).** For every finite law with ν({max Θ}) ≥ 0.99 in d = 2,
   |Π^{(n)}_max| ≥ 2^{c_Θ√n/ln n} except with probability e^{−3c_Θ√n/ln n}. Q1 itself (exponential count and rate) does not
   follow for any class of laws.
4. **[proved] Proposition B8.** (ML-Sat) ⟺ (ML-Conf), and (ML-Fat) ⇒ (ML-Sat).
5. **[proved] Lemmas B9 and B11.** Local moves give exponentially many walks once there are linearly many disjoint
   switches/bumps, or linearly many U-turns together with linear slack.
6. **Smallest missing lemma: (ML-NM).** Near-longest open walks in a fat confined region (enclosing circuit of length
   ≤ ηn, slack < εn) are exponentially many, except with probability e^{−δn}.
7. **[numerical] Evidence.** For random holes the count is exponential in all boxes tested: the lower decile of
   log₂N/n is about 0.2 at density 0.05, and the worst case at fixed hole number improves with box size. Against: 2–3
   holes can force a unique longest walk in 5×5 and 6×6 boxes, ladders are rigid, and the multi-valued-map entropy balances
   exactly.
