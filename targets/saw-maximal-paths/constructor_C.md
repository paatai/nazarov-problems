# Constructor C (third pass) — saw-maximal-paths, condition (NM) and the large-slack case

Status: written incrementally (2026-12-08). Nothing here is audited. Notation as in `paper/saw-maximal-paths/main.tex` §9.

## 0. Openness re-check (Step 0)
Searches run 2026-12-08: web/arXiv for "maximal self-avoiding paths random environment", "non-directed DKNPS
generalization", "number of open self-avoiding paths supercritical percolation lower tail", "greedy lattice paths number of
maximizers". Results: DKNPS (arXiv:1801.05777; AoP 2020), Nakajima 2019 (FPP), Lacoin 2014 (quenched connective constant),
Berger–Torri (path-constrained LPP, not a counting result), Chang–Zheng 2022/2024 (LLN for greedy lattice paths with
general weights), a recent arXiv preprint on sub-ballisticity of SAW (no random environment), and a 2024 LLN for greedy
animals in ergodic environments. None of them counts maximal self-avoiding paths or proves (Sat), (Conf), (Fat) or (NM).
**As far as we can tell, Q1 and (NM) are still open; nothing newer than 2026-12-06 changes this.** [numerical: literature search, not a proof]

## Summary of this pass
* **Counting mechanism (§2–§3, [proved])**:
  - A *block hypercube lemma* (Lemma 2.1): if every element of a set system has k neighbours in the system whose symmetric
    differences with it are nonempty and pairwise disjoint, the system has at least 2^k elements.
  - An *averaged* version (Lemma 2.2, entropy chain rule): log₂|S| ≥ the average over S of the number of blocks of a fixed
    partition in which the element can be changed within S.
  - A *prefix-preservation lemma* (Lemma 3.2): re-linking a longest open path inside a window that it fully covers, before
    time n and away from its endpoints, gives another longest path whose n-prefix differs exactly in the re-linked edges.
  Together (Propositions 3.4–3.5) they reduce lower bounds on N_n^I to the *local flexibility of longest paths*. No site is
  opened, so there is no DKNPS opening map (whose entropy balance fails at small slack, constructor B) and no locality
  claim.
* **Staircase obstruction (§5.3, [proved])**: there are Hamiltonian paths (diagonal staircases) with *no* re-linkage in any
  window, of any shape or size, inside their bulk (Theorem 5.3: their internal edges are forced by the degrees). So the
  hypothesis "every longest path has ≥ κn local moves" is false in general, and so is our first candidate lemma LocFlex
  (Corollary 5.4). This sharpens the paper's remark that a proof must select good paths. It also shows that
  `lem:uturn` cannot be applied pathwise, because staircases have no U-turns in the bulk.
* **Tight regions (§4)**: suppose |I(Γ)| ≤ (1+a)n and |Γ| ≤ ηn with (2K+1)²(a+η) ≤ 1/2. Then every longest path has
  linearly many admissible tiles [proved, Lemma 4.1], and (NM) and (Fat) hold for such Γ (for every ε)
  [conditional on AvgFlex]. AvgFlex says that, outside an event of probability e^{−δ₀n}, the n-prefixes of longest paths
  have on average ≥ cn tiles with moves (§4.3). This is the smallest missing lemma we can isolate. The staircase does not
  refute it.
* **The boustrophedon is not locally rigid (§5.1, [proved])**: it has no switch and no bump (paper §9), but it has a
  split–merge re-linkage in every interior 3×3 window across three consecutive rows. That gives ⌊(m−2)/3⌋·⌊m/3⌋ moves with
  pairwise disjoint differences in an m×m box.
* **Negative computations ([failed]/[numerical])**: a fully covered K×K window with fixed crossing edges need not be
  re-linkable. Among admissible (crossing pattern, outside pairing) pairs the unique-linkage fractions are 92% (K=2),
  61% (K=3) and 19% (K=4).
* **Not proved**: AvgFlex; (NM) for general fat Γ, which also needs room, i.e. a thickness estimate, with only its
  extreme-q part proved (§6); the large-slack part (§7).

## 1. Setting and notation
d = 2, sites open independently with probability q ≥ 0.99, p = 1−q. For finite I ∋ 0: N_n^I is the number of open
paths in SAW_n with all sites in I; L^I is the largest length of an open SAW from 0 in I (L^I = −1 if 0 is closed). So
N_n^I ≥ 1 ⇔ L^I ≥ n. A path π = (π_0, …, π_L) has vertex set V(π) and edge set E(π) = {{π_{t−1}, π_t} : 1 ≤ t ≤ L}. A SAW
from a given starting site is determined by its edge set, because the edge set is a path graph and the start fixes the
orientation. For B ⊂ ℤ², E_B is the set of nearest-neighbour edges with both ends in B. A *longest path* (for I and ω) is
an open SAW from 0 in I with L^I steps.

Fix I, ω and n with L := L^I ≥ n ≥ 1. Let 𝓛 be the set of longest paths, and let
S := {E(π_{[0,n]}) : π ∈ 𝓛} be the set of edge sets of their n-prefixes. Each n-prefix is an open path in SAW_n inside I,
and distinct prefixes have distinct edge sets, so

  (1.1)  N_n^I ≥ |S|.

## 2. The block hypercube lemma

**Lemma 2.1 (block hypercube lemma) [proved].** Let E be a finite set, S ⊂ 2^E nonempty and k ≥ 0 an integer. Suppose
that for every x ∈ S there are y_1, …, y_k ∈ S such that the sets x Δ y_1, …, x Δ y_k are nonempty and pairwise disjoint.
Then |S| ≥ 2^k.

*Proof.* Induction on |E|. If E = ∅, then S = {∅}, and nonempty differences are impossible, so k = 0 and |S| = 1 = 2^0.
Let |E| ≥ 1 and fix e ∈ E. Put S_0 = {x ∈ S : e ∉ x}, S_1 = {x ∈ S : e ∈ x}, and E' = E∖{e}. The maps x ↦ x∖{e} are
injective on S_0 and on S_1 and preserve symmetric differences within each class.

(a) Both classes are nonempty. Let x ∈ S_j. Since the k differences are pairwise disjoint, at most one of them contains e.
The others, at least k−1 of them, avoid e, so the corresponding y_i lie in S_j. Hence the image of S_j in 2^{E'}
satisfies the hypothesis with k−1 (if k ≥ 1). By induction |S_j| ≥ 2^{k−1} for j = 0,1, so |S| ≥ 2^k. If k = 0 there is
nothing to prove.

(b) Only one class is nonempty, say S = S_j. All elements agree at e, so no difference contains e, and all k neighbours
stay in S_j. The image of S_j in 2^{E'} satisfies the hypothesis with the same k, so |S| = |S_j| ≥ 2^k by induction. ∎

**Lemma 2.2 (averaged block lemma) [proved].** Let E be finite, S ⊂ 2^E nonempty, and E = E_1 ⊔ … ⊔ E_m a fixed
partition. For x ∈ S let F(x) := #{i : there is y ∈ S with y ≠ x and y Δ x ⊂ E_i}. Then

  log₂|S| ≥ (1/|S|)·Σ_{x∈S} F(x).

*Proof.* Let X be uniform on S, X_i := X ∩ E_i and X_{−i} := X ∖ E_i. By the chain rule,
H(X) = Σ_i H(X_i | X_1,…,X_{i−1}) ≥ Σ_i H(X_i | X_{−i}), because X_{−i} determines X_1,…,X_{i−1} and conditioning on
more information does not increase entropy. Given X_{−i} = z, X is uniform on the fibre S_i(z) := {y ∈ S : y∖E_i = z}.
So H(X_i | X_{−i} = z) = log₂|S_i(z)| ≥ 1[|S_i(z)| ≥ 2], and H(X_i | X_{−i}) ≥ P(|S_i(X_{−i})| ≥ 2). The event
{|S_i(X_{−i})| ≥ 2} is exactly {∃ y ∈ S, y ≠ X, y Δ X ⊂ E_i}. Summing over i gives H(X) ≥ E F(X), and
H(X) = log₂|S|. ∎

Lemma 2.2 tolerates rigid elements: it needs flexibility only *on average over S*. By §5.3 this matters, because some
Hamiltonian paths have no local re-linkage at all.

*Remarks.* (i) Lemma 2.1 is sharp: take S = {0,1}^k with E split into k blocks. (ii) Only the differences need to be
disjoint. The "supports" of the moves may overlap, and the neighbours of different x may be unrelated. This is what makes
the lemma usable for longest paths: we never need to compose two moves, nor to know that the result of one move again has
moves. We only need each longest path to have many moves of its own. (iii) Compare paper Lemma `lem:moves`, which needs
switches and bumps with disjoint supports (including π_{j±1}) on a single path and constructs the 2^k paths explicitly.
Lemma 2.1 instead asks for moves at every element of S.

## 3. Prefix preservation for local re-linkages

**Definition 3.1.** Let π ∈ 𝓛 and B ⊂ ℤ². We call B *admissible for π* if
 (i) B ⊂ V(π);
 (ii) π_0 ∉ B and π_L ∉ B;
 (iii) τ_B := max{t : π_t ∈ B} < n.
A *move of π in B* is a π' ∈ 𝓛 with ∅ ≠ E(π) Δ E(π') ⊂ E_B.

**Lemma 3.2 (prefix preservation) [proved].** Let B be admissible for π ∈ 𝓛, and let π' be a move of π in B. Then
V(π') = V(π), π' ends at π_L, π'_t = π_t for t ∉ (σ_B, τ_B) where σ_B := min{t : π_t ∈ B}, and

  E(π'_{[0,n]}) Δ E(π_{[0,n]}) = E(π') Δ E(π) ≠ ∅.

In particular the n-prefixes of π and π' are different elements of S. Their difference is contained in E_B.

*Proof.* Let D := E(π) Δ E(π') ⊂ E_B. An edge at a site v ∉ B is not in E_B. So for v ∉ B, the edges of π' at v are
exactly the edges of π at v.
* *Vertex set.* If v ∉ V(π), then v ∉ B by (i), so v has no π'-edge and v ∉ V(π') (note L ≥ n ≥ 1). Hence
  V(π') ⊂ V(π). Both paths have L+1 sites, so V(π') = V(π).
* *Endpoints.* π_0, π_L ∉ B by (ii), so they have degree 1 in E(π'), as in E(π). The endpoints of the path graph E(π') are
  exactly its degree-1 vertices, so π' runs from π_0 = 0 to π_L.
* *Agreement before σ_B.* Induction on t < σ_B: if π'_s = π_s for s ≤ t, then π_t ∉ B and its π'-edges are its π-edges,
  namely {π_{t−1},π_t} (absent if t = 0) and {π_t,π_{t+1}}. Since π' arrived from π_{t−1}, it continues to π_{t+1}.
  So π'_t = π_t for t ≤ σ_B. The same argument from the end gives π'_t = π_t for t ≥ τ_B, using that both paths have
  exactly L steps.
* *Differences.* All edges of E_B used by π, or by π', are traversed between the times σ_B and τ_B, because outside
  [σ_B, τ_B] both paths are at sites ∉ B. Since τ_B < n by (iii),
  E(π'_{[0,n]}) Δ E(π_{[0,n]}) = E(π'_{[σ_B,τ_B]}) Δ E(π_{[σ_B,τ_B]}) = E(π') Δ E(π) = D ≠ ∅. ∎

**Remark 3.3.** π' need not be a "switch" or "bump". Any re-linkage counts, including composite moves (split into a path
and a cycle, then merge) and moves that reverse a segment inside B. The only requirement is that B is fully covered,
visited before time n, and contains no endpoint. If π is a Hamiltonian path of V := V(π) and π' is any Hamiltonian path
of V with ∅ ≠ E(π)ΔE(π') ⊂ E_B (call it a *re-linkage of π in B*), then π' is automatically a move: it has L steps, it
starts at 0 (proof above), and all its sites are open and in I because V(π') = V(π). **No new site is opened or used.
This is why no DKNPS-type opening map, and no locality claim (L2), is needed.**

**Proposition 3.4 [proved].** Suppose that for every π ∈ 𝓛 there are admissible sets B_1, …, B_k for π and moves π^i of
π in B_i such that the differences E(π) Δ E(π^i) are pairwise disjoint (for instance, because the B_i are pairwise
disjoint). Then N_n^I ≥ 2^k.

*Proof.* Let x ∈ S, and choose π ∈ 𝓛 with E(π_{[0,n]}) = x. Put y_i := E(π^i_{[0,n]}) ∈ S. By Lemma 3.2,
x Δ y_i = E(π) Δ E(π^i). These are nonempty and pairwise disjoint. Lemma 2.1 gives |S| ≥ 2^k, and (1.1) finishes. ∎

**Proposition 3.5 (averaged form) [proved].** Fix K ≥ 2 and the tiling 𝒯_K = {Kz + {0,…,K−1}² : z ∈ ℤ²}. For x ∈ S let
Flex(x) be the number of tiles W ∈ 𝒯_K such that some π ∈ 𝓛 with E(π_{[0,n]}) = x has a move in W and W is admissible for
π. Then

  log₂ N_n^I ≥ log₂|S| ≥ (1/|S|)·Σ_{x∈S} Flex(x).

*Proof.* Partition the edge set of ℤ² restricted to I into the blocks E_W ∩ E(I), W ∈ 𝒯_K, plus one block for the
edges between different tiles. If W is counted in Flex(x), with π and its move π', then y := E(π'_{[0,n]}) ∈ S satisfies
∅ ≠ y Δ x ⊂ E_W by Lemma 3.2. So Flex(x) ≤ F(x), and Lemma 2.2 and (1.1) give the claim. ∎

## 4. Tight regions: reduction of (NM) to average local flexibility

### 4.1 Pointwise local flexibility is false
For A ⊂ ℤ² and r ≥ 0 let D_r(A) := {v ∈ A : v + {−r,…,r}² ⊂ A} (the sites of depth > r). A *box of side ≤ K₀* is a set
{x,…,x+a−1} × {y,…,y+b−1} with 1 ≤ a,b ≤ K₀.

**LocFlex(K₀, c) — FALSE for every K₀ and every c > 0 [proved, Theorem 5.3].** This was the statement: there is C₁ < ∞
such that for every finite V ⊂ ℤ², every Hamiltonian path π of V and every A ⊂ V ∖ {endpoints of π}, there are pairwise
disjoint boxes B_1, …, B_k ⊂ A of side ≤ K₀, each admitting a re-linkage of π (Remark 3.3), with
k ≥ c·|D_{K₀}(A)| − C₁.

This was our first candidate for the smallest missing lemma. It would have made the tight case of (NM) deterministic
through Proposition 3.4. Theorem 5.3 refutes it. The *staircase path*, built from diagonal strips each traversed R,U,R,U,…,
has no re-linkage in any window, of any shape or size, inside its bulk, while its bulk has a quadratic number of deep
sites. So **no argument that gives every longest path many local moves can work in general.** This makes precise, for
re-linkages, the paper's remark that "a proof has to select good near-longest paths". We therefore use the averaged
Proposition 3.5.

### 4.2 Admissible room in tight regions
**Lemma 4.1 (deep part of the prefix) [proved].** Let Γ ⊂ ℤ²∖{0} with I := I(Γ) finite, let ω satisfy L := L^I ≥ n, let π
be a longest path, and let A := U ∖ {0} with U := {π_0, …, π_{n−1}}. Then A ⊂ V(π) ∖ {π_0, π_L}, every box contained in A
is admissible for π (Definition 3.1), and

  |D_{K₀}(A)| ≥ n − (2K₀+1)²·(|I| − n + |Γ| + 1).

Moreover, at least |D_{K₀}(A)|/K₀² tiles of 𝒯_{K₀} are contained in A.

*Proof.* π_L ∉ U since L ≥ n, and π_0 ∉ A by definition. A box B ⊂ A satisfies (i) and (ii), and also (iii), because every
site of U is visited exactly once, at a time ≤ n−1. Now let v ∈ U ∖ D_{K₀}(A). Then v = 0, or the box
Q_v := v + {−K₀,…,K₀}² contains 0 or a site w ∉ U. Two cases:
* If w ∈ I, then w ∈ I∖U.
* If w ∉ I, follow a nearest-neighbour path inside the box Q_v from v ∈ I to w. Its first site outside I is adjacent to a
  site of I = I(Γ). So it lies in Γ, since otherwise it would belong to the component of 0 in ℤ²∖Γ.
In every case Q_v contains a site of Z := (I∖U) ∪ Γ ∪ {0}. A site z lies in Q_v for at most (2K₀+1)² sites v. Hence
|U ∖ D_{K₀}(A)| ≤ (2K₀+1)²|Z| ≤ (2K₀+1)²(|I| − n + |Γ| + 1), because |U| = n and U ⊂ I. This gives the first claim, since
D_{K₀}(A) ⊂ U.

For the last claim: the tile W ∋ v of a site v ∈ D_{K₀}(A) lies in v + {−K₀+1,…,K₀−1}² ⊂ A. Each tile contains at most
K₀² sites. ∎

### 4.3 The tight-region theorem
In a tight region, Lemma 4.1 gives *every* longest path at least (n/2 − (2K+1)²)/K² admissible tiles. Below,
(2K+1)²(a+η) ≤ 1/2. What is missing is that a positive fraction of these tiles carry moves, on average over S:

**AvgFlex(K, c, δ₀) (NOT proved; smallest missing lemma for tight regions).** For all large n and all Γ ⊂ ℤ²∖{0} with
|Γ| ≤ ηn and |I(Γ)| ≤ (1+a)n,
  P( L^{I(Γ)} ≥ n and (1/|S|)·Σ_{x∈S} Flex(x) < cn ) ≤ e^{−δ₀n},
with Flex as in Proposition 3.5 (tiling 𝒯_K).

**Theorem 4.2 (tight regions) [conditional on AvgFlex(K,c,δ₀)].** Under AvgFlex, with δ := min(c/2, δ₀),
P(N_n^{I(Γ)} ≤ 2^{δn}, L^{I(Γ)} ≥ n) ≤ e^{−δ₀n} ≤ e^{−δn} for all large n and all Γ as in AvgFlex. So (NM), for every
ε > 0, and the bound in (Fat) hold for these Γ. ∗-connectivity of Γ and the lower bound |Γ| ≥ 2√(n+1) are not used.

*Proof.* On {L ≥ n, (1/|S|)Σ Flex ≥ cn}, Proposition 3.5 gives N_n^{I(Γ)} ≥ 2^{cn} > 2^{δn}. The complementary part of
{L ≥ n} has probability ≤ e^{−δ₀n}. ∎

*Remarks.*
(a) The theorem is short because the work is in Lemmas 2.2 and 3.2. Counting is reduced to the average local
flexibility of n-prefixes of longest paths, which is a property of S alone. No opening map, no locality claim and no bound
on the slack L − n is used; Lemma 4.1 holds for every L ≥ n.
(b) The staircase (Theorem 5.3) does not refute AvgFlex. In the hole-free region V_{J,J} we expect it to be one
Hamiltonian path among exponentially many with the same start; we have not counted them. AvgFlex fails for a configuration
only if rigid elements dominate S. Table 1 shows that a few holes can
force a unique longest path in 5×5 and 6×6 boxes. So AvgFlex must be probabilistic: rigidity forced throughout a region
of n sites should cost e^{−δ₀n}, because it requires holes arranged at positive density in specific patterns. We have no
proof of this.
(c) A deterministic substitute: AvgFlex holds with δ₀ = ∞ (deterministically) if, for every tight configuration, at
least half of the elements of S have Flex(x) ≥ 2cn. We have no proof of this either.
(d) *Restricted class.* For a lattice square I = {0,…,s−1}² − v ∋ 0 with Γ its outer ∗-boundary (|Γ| = 4s+4), the
hypotheses hold when n+1 ≤ s² ≤ (1+a)n and 4s+4 ≤ ηn. So for squares, (NM) reduces to AvgFlex for squares.
(e) The holes examples of Table 1 fall outside the theorem: there |Γ| > n (e.g. 5×5 box: |Γ| = 24, n = 22).

## 5. Local re-linkages of Hamiltonian paths: what exists and what fails

### 5.1 The boustrophedon is not locally rigid
Let π be the boustrophedon of the box {0,…,m−1}²: row j is traversed left to right if j is even and right to left if j is
odd, with turns at the right end between rows 2i and 2i+1 and at the left end between rows 2i+1 and 2i+2.

**Lemma 5.1 [proved].** Let r be even with r+2 ≤ m−1, and let 1 ≤ x ≤ m−4. Let B := {x,x+1,x+2} × {r,r+1,r+2}. Remove the
four edges
 (x,r)–(x+1,r), (x,r+1)–(x+1,r+1), (x+1,r+1)–(x+2,r+1), (x+1,r+2)–(x+2,r+2)
and add the four edges
 (x,r)–(x,r+1), (x+1,r)–(x+1,r+1), (x+1,r+1)–(x+1,r+2), (x+2,r+1)–(x+2,r+2).
The result π' is a Hamiltonian path of the box with the same endpoints, and ∅ ≠ E(π)ΔE(π') ⊂ E_B. The mirror image
(x ↦ m−1−x) gives the same for odd r.

*Proof.* Each of the nine sites of B keeps degree 2: for each site, the number of removed edges equals the number of added
edges, and the other sites are untouched. Follow π' from the start. Rows < r are unchanged. Then:
* row r from the left up to (x,r), then up to (x,r+1);
* row r+1 leftwards to its left end, then (old left turn) row r+2 from the left up to (x+1,r+2);
* down to (x+1,r+1) and (x+1,r);
* row r from (x+2,r) to the right end, then (old right turn) row r+1 from the right end leftwards to (x+2,r+1);
* up to (x+2,r+2), then row r+2 to the right end, and from there as before.
Each site of rows r, r+1, r+2 is visited exactly once. So π' is one path through all sites, with the old endpoints. The
condition 1 ≤ x ≤ m−4 keeps B off columns 0 and m−1, so B contains no endpoint and no turn. ∎

*Consequence [proved].* Taking x ∈ {1,4,7,…} and r ∈ {0,3,6,…} gives ⌊(m−2)/3⌋·⌊m/3⌋ windows with pairwise disjoint
difference sets. So the paper's model obstruction (§9: "admits no switch and no bump inside the box") is rigid only for
switches and bumps, not for re-linkages. In the setting of Theorem 4.2, a boustrophedon-like longest path is harmless: it
has a positive density of moves.

The move is a *split–merge*. Exchanging the two horizontal edges of the unit cell {x,x+1}×{r,r+1}, which are traversed in
opposite directions, for its vertical sides splits π into a path and a cycle. Exchanging the two horizontals of the cell
{x+1,x+2}×{r+1,r+2}, one on the cycle and one on the path, merges them again. In general:

**Lemma 5.2 (2-opt and split–merge) [proved].** Let π be a Hamiltonian path of V, and let Q = {a,b,c,d} be a unit square with
a~b, c~d, a~c, b~d, where ab, cd ∈ E(π) and ac, bd ∉ E(π).
(a) If π traverses ab and cd "in the same direction" (π visits a before b and c before d, or b before a and d before c),
then E(π) − {ab,cd} + {ac,bd} is a Hamiltonian path of V with the same endpoints. This is 2-opt: the segment between the
two edges is reversed.
(b) Otherwise the same exchange gives a path P' and a cycle C with V(P') ⊔ V(C) = V. If some unit square Q' has one side
uv ∈ E(P') and the opposite side u'v' ∈ E(C), with u~u', v~v', then E(P') ∪ E(C) − {uv,u'v'} + {uu',vv'} is a Hamiltonian
path of V with the endpoints of π. Its difference from E(π) lies in E_{Q∪Q'}; it is nonempty unless the second exchange
undoes the first.

*Proof.* (a) Say π = (…, a, b, …, c, d, …). Then π' = (…, a, c, [reversed segment from c back to b], b, d, …), i.e. ac,
the reversed segment, then bd. (b) Say π = (…, a, b, …, d, c, …). Removing ab and dc leaves the pieces
[start…a], [b…d], [c…end]. The edge ac joins the first and third pieces into P', and bd closes the second piece into C.
For the merge, removing uv cuts P' into a piece ending at u and a piece starting at v. Removing u'v' turns C into a
Hamiltonian path of V(C) from u' to v'. The edges uu' and vv' join the three into one path with the endpoints of P', which
are those of π. ∎

### 5.2 Exhaustive and sampled computations (`code_C/`)
**(W_K) is false [failed, numerical]: a fully covered K×K window with fixed crossing edges need not be re-linkable.**
`window_relink.py` enumerates, for a K×K window:
* every internal edge set E (a linear forest: maximum degree 2, no cycle);
* every set X of crossing edges that gives every site of the window total degree 2;
* every outside structure M (two free ends plus a non-crossing pairing of the remaining ports) that turns the inside
  strands into one path.
A pair (X,M) is a *violation* if exactly one internal edge set is compatible with it. Results
(`window_relink_out.txt`, `wk4_out.txt`):

| K | internal edge sets | crossing patterns X | admissible (X,M) | violations | fraction |
|---|---|---|---|---|---|
| 2 | 15 | 65 | 400 | 368 | 0.92 |
| 3 | 434 | 868 | 34 896 | 21 280 | 0.61 |
| 4 | 28 005 | 12 363 | 3 145 432 | 594 044 | 0.19 |

So window-by-window flexibility (every fully covered box of side K is re-linkable) is false for K ≤ 4. The violation
fraction falls quickly with K. These counts are unweighted: they do not say how often each (X,M) occurs in actual longest
paths. A typical K=3 violation, checkable by hand, on the window {0,1,2}²:
* crossing edges: (0,2) to the left, (1,2) up, (2,0) right, (2,1) right, and (2,2) both up and right (a pass-through);
* the degree constraints leave exactly three internal linkages (a short case check):
  L1 = {(0,2)–(0,1)–(0,0)–(1,0)–(2,0), (1,2)–(1,1)–(2,1)},
  L2 = {(0,2)–(0,1)–(0,0)–(1,0)–(1,1)–(1,2), (2,0)–(2,1)},
  L3 = {(0,2)–(1,2), (2,1)–(1,1)–(0,1)–(0,0)–(1,0)–(2,0)};
* take the outside structure: a U-turn joining the right ports of (2,0) and (2,1), an arc joining the up ports of (1,2)
  and (2,2), and the path's ends at the left port of (0,2) and the right port of (2,2).
Then L1 gives one path. L2 and L3 both join (2,0) to (2,1) inside the window, so with the outside U-turn they close a
cycle. So the linkage is unique (checked by `k3_example.py`, `k3_example_out.txt`). In a larger window the U-turn is inside and can be moved.

**Path families [numerical].** `local_moves.py` (`local_moves_out.txt`) counts the boxes of side ≤ 4 that are
re-linkable for Hamiltonian paths of the 13×12 box (156 sites), and the size of a greedy family of such boxes with
pairwise disjoint sites:

| path | re-linkable 2×2 / 3×3 / 4×4 boxes | greedy disjoint family |
|---|---|---|
| boustrophedon | 0 / 108 / 88 | 16 |
| zigzag strips (two-row zigzags joined boustrophedon-style) | 0 / 108 / 88 | 22 |
| spiral | 108 / 100 / 73 | 32 |
| three random paths (20 000 backbite moves) | 5–12 / 60–64 / 61–78 | 15–16 |

Every tested family has a positive density of disjoint re-linkable boxes (≈ 0.1–0.2 per site). Contrast this with the
staircase of §5.3, which has none.

### 5.3 The staircase: a Hamiltonian path with no local re-linkage at any scale
Write e₁ = (1,0), e₂ = (0,1), and call s = x+y the *level* of v = (x,y). Let π be a Hamiltonian path of a finite V ⊂ ℤ². A
site v ∈ V is a *staircase site* of π if its two π-edges go to v−e₂ and v+e₁ when s is even, and to v−e₁ and v+e₂ when s is
odd. (Locally π then turns at every step, alternately left and right, along diagonal strips.)

**Theorem 5.3 (degree rigidity of staircases) [proved].** Let B ⊂ V be any set of staircase sites of π. If F ⊂ E_B
satisfies deg_F(v) = deg_{E(π)∩E_B}(v) for all v ∈ B, then F = E(π) ∩ E_B. In particular π has no re-linkage in B. This
holds for every shape and size of B.

*Proof.* Put h(v) := y − x. Every edge of E_B has the form {v, v+e₁} or {v, v−e₂}, where v is its endpoint with the
larger h. Call these the *right* and *down* edges of v. We show, by induction over B in decreasing order of h, that F
and π agree on the right and down edges of every v ∈ B. Fix v and assume the claim for all sites of B with larger h. The
sites v−e₁ and v+e₂ have h larger by 1. Hence, if they lie in B, the edges {v−e₁,v} (the right edge of v−e₁) and
{v,v+e₂} (the down edge of v+e₂) are already known to agree with π. Let P_v and F_v be the sets of
edges at v in E(π)∩E_B and in F.
* *s even.* π has no edge from v to v−e₁ or v+e₂, so neither has F. Hence F_v consists of right/down edges of v lying in
  E_B, and |F_v| = |P_v| = #({v+e₁, v−e₂} ∩ B). So F_v contains all such candidates, which are exactly P_v.
* *s odd.* P_v consists of the edges from v to those of v−e₁, v+e₂ that lie in B. They are already known to be in F, so
  F_v ⊃ P_v. Then |F_v| = |P_v| leaves no room for right or down edges at v, and π has none either.
This completes the induction, and F = E(π) ∩ E_B. For a re-linkage π' in B, F := E(π') ∩ E_B has the degrees of
E(π)∩E_B, because both paths have degree 2 at every site of B and agree outside E_B. So E(π') = E(π). ∎

**The staircase region [proved, and checked by `code_C/staircase.py`].** For J, M ≥ 1 and k = 0,…,2J let
σ_k(s) := ((s+d)/2, (s−d)/2) with d = 2k + (s mod 2), the site of strip {x−y ∈ {2k,2k+1}} on level s. Traverse
σ_k(0), …, σ_k(2M+1) for even k and σ_k(2M+2), …, σ_k(1) for odd k, concatenated in the order of k. Within a strip,
consecutive sites differ by e₁ or e₂. The junctions are σ_k(2M+1) → σ_k(2M+1)+e₁ = σ_{k+1}(2M+2) (k even) and
σ_k(1) → σ_k(1)−e₂ = σ_{k+1}(0) (k odd). Distinct (k,s) give distinct sites. So this is a Hamiltonian path π_{J,M} of its
vertex set V_{J,M}, with |V_{J,M}| = (2J+1)(2M+2). Every σ_k(s) with 1 ≤ s ≤ 2M (k even) or 2 ≤ s ≤ 2M+1 (k odd) is a
staircase site, so all but 2(2J+1) sites are staircase sites.

**Corollary 5.4 [proved].** LocFlex(K₀, c) (§4.1) is false for every K₀ and c > 0. Moreover π_{J,M} has at most 4J+2
re-linkable windows with pairwise disjoint site sets, because by Theorem 5.3 each must contain a non-staircase site.
Take J = M, translate so that π_{J,J} starts at 0, let I(Γ) = V_{J,J} with Γ its outer ∗-boundary (|Γ| = O(J) = O(√n)),
and open all sites. Then n := |V| − 1 ≍ 4J², and π_{J,J} is a longest path with O(√n) local moves. So any argument
that needs an *arbitrary* longest path to have ≥ κn local moves fails here. Examples are the hypothesis of Proposition 3.4,
and paper Lemma `lem:moves` applied to an arbitrarily chosen longest path.

*Proof.* Let A be the set of staircase sites of π_{J,M}, so A ⊂ V ∖ {endpoints}. By Theorem 5.3 no box B ⊂ A admits a
re-linkage. A site of V outside D_{K₀}(A) lies within ℓ^∞-distance K₀ of a site w ∉ A, and w is either one of the 4J+2
non-staircase sites of V, or a site outside V within distance K₀ of V, of which there are O(K₀(J+M)). Hence
|D_{K₀}(A)| ≥ (2J+1)(2M+2) − (2K₀+1)²·O(K₀(J+M)) → ∞ as J,M → ∞ with K₀ fixed. So k = 0 < c|D_{K₀}(A)| − C₁ for large
J,M. ∎

*Numerical cross-checks [numerical].* `staircase.py` checks every box of side 2–8 in the deep part of V_{10,10}
(4018 boxes): none is re-linkable (`staircase_out.txt`). An independent brute force over all subsets of internal edges,
`staircase_check.py`, finds exactly one linkage for each of the 191 fully covered 3×3, 3×4 and 4×3 boxes of V_{5,5},
boundary boxes included. Simulated annealing over Hamiltonian paths of the 14×14 box (`frozen_search.py`, minimising the
greedy disjoint family of re-linkable boxes of side ≤ 3 in the central 10×10) did not go below 5 (`frozen_14_s*.txt`). On
the 18×18 box (central 14×14, 196 deep sites) it did not go below 12 and 13 (`frozen_18_s*.txt`). So annealing with
backbite moves from random paths does not find staircase-like frozen paths: staircases are rare, not absent.

**Interpretation.** The staircase is a stronger model obstruction than the boustrophedon. It admits no switch, no bump and
no re-linkage in its bulk, and since its turns alternate it has no U-turn in the bulk either. We expect it not to be a
unique longest path: V_{J,J} should have exponentially many Hamiltonian paths from the same start. This is not proved; the
corner counts of Table 1 for square boxes point the same way. If so, the staircase defeats pointwise arguments but not
averaged ones. This is why we formulate Proposition 3.5 and AvgFlex as averages.


## 6. General fat Γ: what is needed beyond tightness

Proposition 3.5 holds for every Γ. So, for every Γ as in (Fat), (NM) follows from

**AvgFlex-gen(K, c, δ₀) (NOT proved).** P(n ≤ L^{I(Γ)} < n+εn and (1/|S|)Σ_{x∈S} Flex(x) < cn) ≤ e^{−δ₀n} for all large n
and all Γ as in (Fat).

That implication is [proved]: it is Proposition 3.5. A prerequisite for AvgFlex-gen is *room*: every longest path must
have linearly many admissible tiles. In tight regions room is automatic (Lemma 4.1). In general it is not. Let π ∈ 𝓛,
U := {π_0,…,π_{n−1}}, and define the *K₀-defect* Def(π) := |{w ∉ U : ‖w − v‖_∞ ≤ K₀ for some v ∈ U}|. The counting of
Lemma 4.1 gives, for every Γ [proved]:

  (6.1)  |D_{K₀}(U∖{0})| ≥ n − (2K₀+1)²(Def(π) + 1),

so π has at least (n/2 − (2K₀+1)²)/K₀² admissible tiles as soon as Def(π) ≤ n/(2(2K₀+1)²) − 1. Each w counted in Def(π)
is of one of four kinds:
1. outside I(Γ): at most (2K₀+1)²|Γ| ≤ (2K₀+1)²ηn sites [proved, as in Lemma 4.1];
2. on π after time n−1: at most L − n + 1 ≤ εn + 1 sites on the (NM) event [proved]. **Small slack helps here.**
3. closed sites of I(Γ) within distance K₀ of U;
4. open sites of I(Γ) within distance K₀ of U that π never visits (*skipped* sites).

So room for general Γ follows from:

**Thick(K₀, β) (NOT proved).** There are δ' > 0 and n₂ such that for all n ≥ n₂ and all Γ as in (Fat),
P(L^{I(Γ)} ∈ [n, n+εn) and some longest path has more than βn sites of kinds 3–4 within distance K₀ of its n-prefix)
≤ e^{−δ'n}, where β + (2K₀+1)²η + ε ≤ 1/(2(2K₀+1)²) − 2/n.

Status of the two parts:
* *Kind 3 by a plain union bound [proved for q extremely close to 1 only; useless at q = 0.99].* U is a connected set of
  n sites containing 0. In a graph of maximal degree Δ = 4 there are at most (e(Δ−1))^{n−1} ≤ 8.2^n such sets (the
  standard bound for connected sets through a fixed vertex). The K₀-neighbourhood of U has at most u·n sites,
  u := (2K₀+1)². So the probability that some U has ≥ βn closed sites in its neighbourhood is at most
  8.2^n·C(un, βn)·p^{βn} ≤ [8.2·(eup/β)^β]^n, using C(N,k) ≤ (eN/k)^k. With β = 1/(4u) this is exponentially small if
  p < 8.2^{−4u}/(4eu²). For K₀ = 2 that means p < 10^{−95}. At q = 0.99 the union bound
  fails: the animal entropy beats the closed-site cost.
* *Kind 3, better route [failed: not carried out; open].* Closed sites on the outer boundary of the open cluster of 0 in I(Γ) form a ∗-connected
  set together with part of Γ (paper Lemma `lem:outer`). Peierls with λ = 8ep < 0.22 controls them when β ≳ 3η, because
  log(1/p)/log(1/λ) < 3.1 for q ≥ 0.99. Closed sites inside the filled cluster need a binomial large deviation for a
  region chosen by its boundary. The rate at p = 0.01 is positive for any fixed β' > p (e.g. ≈ 0.041 per site for
  β' = 0.05), but it must beat the boundary entropy. We have not carried this out. It is a standard but nontrivial
  coarse-graining.
* *Kind 4 (skipped open sites) [failed: open].* This needs a *patching lemma*: in a finite connected open set C ∋ 0 with filled
  region F, some open SAW from 0 in C covers at least |C| − C_P·(|F∖C| + |∂^{out}F|) sites. Then every longest path
  skips at most that many sites. Parity alone forces skips, but only about as many as the colour imbalance of C, which is
  at most |F∖C| + O(|∂^{out}F|). Table 1 (one skipped site for 2 holes in 5×5) is consistent with this. Itai–Papadimitriou–
  Szwarcfiter (1982, Hamiltonian paths in rectangular grid graphs between colour-compatible ends) is the natural starting
  point. With holes the problem is NP-hard in general, so a proof must use that holes are sparse (an e^{−δn}-probable
  exception is allowed).

## 7. The large-slack case (L^{I(Γ)} ≥ n + εn)

Paper Lemma `lem:uturn` turns linearly many well-separated U-turns in the first n steps of a longest path into
exponentially many n-step open paths. **Theorem 4.2 already covers large slack in tight regions [conditional on AvgFlex]**,
because AvgFlex and Lemma 4.1 only assume L ≥ n. For general Γ, the route of §6 loses kind 2: π may visit up to L − n sites
near U after time n. Three remarks:
* [proved, by the definition of Def] Kind-2 sites count only when they lie within distance K₀ of U. If π_{[n,L]} keeps
  distance > K₀ from most of U, (6.1) is unaffected. So large slack is harmful only when the path returns close to its
  prefix many times.
* [proved] Lemma `lem:uturn` cannot be applied pathwise either: the staircase path π_{J,M} has no U-turn at any staircase
  site, because its turns alternate. A staircase-like longest path with L ≥ n+εn has U-turns only near its O(J) strip
  ends. So the large-slack argument must also select paths, or average as in Lemma 2.2. The paper's hypothesis ("long open
  paths with many U-turns except with probability e^{−δn}") is about the existence of good paths, which is consistent
  with this.
* [failed: sketch only, not a proof] A direct U-turn construction: coarse-grain into 2×2 blocks (a block is good if all 4 sites are
  open, probability ≥ 0.99⁴ > 0.96), take a spanning tree of good blocks in a roomy region, and follow its contour. This
  gives a Hamiltonian-like cycle of the good blocks with a U-turn at every leaf. Making this an e^{−δn} statement for
  general Γ runs into necks: Γ may pinch I(Γ) into a chain of regions joined by corridors of width O(1). There the tree
  is a path, it has no leaves, and the U-turns must come from elsewhere. We did not resolve this.

## 8. The smallest missing lemma, and the evidence for it

**For tight regions** (|I(Γ)| ≤ (1+a)n, |Γ| ≤ ηn, (2K+1)²(a+η) ≤ 1/2), (NM) reduces exactly to AvgFlex(K,c,δ₀) (§4.3) by
Theorem 4.2. Every longest path already has ≥ (n/2 − (2K+1)²)/K² admissible tiles (Lemma 4.1). What is missing is that,
outside an event of probability e^{−δ₀n}, a uniform n-prefix in S has moves in a fixed fraction of its tiles, on average.

AvgFlex never changes the environment: it compares longest paths of one fixed configuration. It is therefore unrelated
to the refuted hypothesis (ML-B) of S15. (ML-B) asked that a weight surgery near turns keep π maximal with bounded
multiplicity, and audit H1/H1'' shows that it fails. Nothing here uses (ML-A), (ML-B) or a neutralising surgery.

**For general fat Γ**, two further inputs are needed: AvgFlex-gen (§6) and the room estimate Thick(K₀,β). Thick needs
(a) a coarse-grained bound on closed sites near the prefix of a longest path, which we expect to be standard but did not
carry out at q = 0.99, and (b) a patching lemma bounding the open sites skipped by longest paths by C_P·(holes + boundary).

**Evidence and limits.**
* [proved] AvgFlex cannot be strengthened to a pointwise statement (Theorem 5.3, Corollary 5.4). Any proof must average
  over S or select paths.
* [proved] Room is automatic in tight regions (Lemma 4.1). The boustrophedon, the most-cited rigid example, has
  ⌊(m−2)/3⌋·⌊m/3⌋ disjoint moves (Lemma 5.1).
* [numerical] Hamiltonian paths of the 13×12 box obtained from 20 000 backbite moves have 15–16 disjoint re-linkable boxes
  of side ≤ 4 per 156 sites. The spiral has 32 and the zigzag strips 22. Annealing aimed at destroying flexibility stays
  at ≥ 5 disjoint re-linkable boxes per 100 deep sites (14×14) and ≥ 12 per 196 (18×18). Hole-free square boxes have many Hamiltonian paths from
  a corner (Table 1 of the paper: 824, 22 144 and 1 510 446 for 5×5, 6×6 and 7×7), so there a single rigid path is a
  vanishing fraction of S. For the staircase region V_{J,J} we have not counted.
* [numerical] The unique-linkage fraction of a fixed window drops from 92% (K=2) to 61% (K=3) to 19% (K=4). In the K=3
  violations we inspected by hand, the cause is a U-turn just outside the window.
* **Honest assessment.** AvgFlex is sufficient, and it is more local than (NM), since the probability enters only through
  the structure of S. It is not obviously easier. A proof must rule out configurations where holes at density ≤ a force
  most longest paths to be staircase-like in most of the region. Table 1 shows that 2–3 holes can force a unique longest
  path in small boxes, so the bound must come from the e^{−δ₀n} allowance, not from determinism. A natural route would
  compare, tile by tile, rigid and flexible prefixes through bounded-multiplicity surgeries in a K'-neighbourhood of the
  tile. Theorem 5.3 shows that such surgeries cannot exist inside a staircase bulk, so they would have to be non-local, or
  be applied only to non-staircase parts. We did not find such an argument.

## 9. Corrections to earlier readings (no existing file edited)
* Paper §9 and constructor B treat the boustrophedon as the model rigid path. It has no switch and no bump, but it has
  many local re-linkages (Lemma 5.1), so it is not rigid for the counting method of §2–§3. The genuinely rigid model is
  the staircase (Theorem 5.3).
* The first version of this file conditioned the tight case on the pointwise LocFlex. Theorem 5.3 refutes LocFlex, and §4
  now conditions on AvgFlex instead.

## Claims ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | No newer result settles Q1, (Sat), (Conf), (Fat) or (NM) | §0 | [numerical: literature search] |
| 2 | Block hypercube lemma: k disjoint nonempty differences at every element ⇒ \|S\| ≥ 2^k | Lemma 2.1 | [proved] |
| 3 | Averaged block lemma: log₂\|S\| ≥ E_{Unif(S)} F | Lemma 2.2 | [proved] |
| 4 | Prefix preservation: a move in an admissible window changes the n-prefix exactly by E(π)ΔE(π') | Lemma 3.2 | [proved] |
| 5 | Re-linkages of a Hamiltonian path of V(π) are moves; no site is opened | Remark 3.3 | [proved] |
| 6 | N_n^I ≥ 2^k if every longest path has k admissible moves with disjoint differences | Prop. 3.4 | [proved] |
| 7 | log₂ N_n^I ≥ average over S of the number of flexible tiles | Prop. 3.5 | [proved] |
| 8 | Pointwise local flexibility LocFlex(K₀,c) | §4.1 | [failed]: false for all K₀, c (Cor. 5.4) |
| 9 | Room: in tight regions every longest path has ≥ (n/2 − (2K+1)²)/K² admissible tiles | Lemma 4.1 | [proved] |
| 10 | (NM) and (Fat) for tight Γ (\|I(Γ)\| ≤ (1+a)n, \|Γ\| ≤ ηn, (2K+1)²(a+η) ≤ 1/2), any ε | Thm 4.2 | [conditional on AvgFlex] |
| 11 | (NM) for lattice squares of area in [n+1,(1+a)n] | §4.3(d) | [conditional on AvgFlex for squares] |
| 12 | The boustrophedon has a split–merge re-linkage in every interior 3×3 window across three consecutive rows | Lemma 5.1 | [proved] |
| 13 | 2-opt and split–merge give re-linkages | Lemma 5.2 | [proved] |
| 14 | Staircase sites are degree-rigid: no re-linkage in any window of staircase sites, any shape or size | Thm 5.3 | [proved] |
| 15 | The staircase path π_{J,M} exists and has ≤ 4J+2 disjoint re-linkable windows | §5.3, Cor. 5.4 | [proved] (also code-checked) |
| 16 | A fixed K×K window with fixed crossing edges need not be re-linkable; fractions 92/61/19% for K=2/3/4 | §5.2 | [failed] hypothesis (W_K); fractions [numerical] |
| 17 | Positive density of disjoint re-linkable boxes for the boustrophedon, zigzag, spiral and backbite paths | §5.2 | [numerical] |
| 18 | Annealing does not find frozen paths: ≥ 5 disjoint re-linkable boxes per 100 deep sites (14×14), ≥ 12 per 196 (18×18) | §5.3 | [numerical] |
| 19 | (6.1): deep sites ≥ n − (2K₀+1)²(Def+1); defect kinds 1–2 bounded by (2K₀+1)²ηn and εn+1 | §6 | [proved] |
| 20 | Kind-3 defect (closed sites near the prefix) is e^{−δn}-unlikely above βn by a union bound | §6 | [proved] only for p < 8.2^{−4u}/(4eu²) (e.g. p < 10^{−95} for K₀ = 2); [failed] at q = 0.99 |
| 21 | Kind-3 defect at q = 0.99 by coarse-graining; kind-4 (skipped sites) by a patching lemma | §6 | [failed]: not carried out, open |
| 22 | (NM) for general fat Γ | §6 | [conditional on AvgFlex-gen] (room needs Thick, not proved) |
| 23 | Staircases have no bulk U-turn, so `lem:uturn` cannot be applied pathwise | §7 | [proved] |
| 24 | Large-slack case via 2×2 coarse-graining and tree contours | §7 | [failed]: sketch only, necks unresolved |
| 25 | The boustrophedon is not rigid for re-linkages (correction to the obstruction reading) | §9 | [proved] |

Code and outputs (all in `code_C/`, each < 10 kB): `window_relink.py` (→ `window_relink_out.txt`, `wk4_out.txt`),
`k3_example.py` (→ `k3_example_out.txt`), `local_moves.py` (→ `local_moves_out.txt`), `staircase.py`
(→ `staircase_out.txt`), `staircase_check.py` (→ `staircase_check_out.txt`), `frozen_search.py` (→ `frozen_14_s*.txt`,
`frozen_18_s*.txt`; seeded, so the best paths are reproducible). At most two cores, at `nice -n 10`.
