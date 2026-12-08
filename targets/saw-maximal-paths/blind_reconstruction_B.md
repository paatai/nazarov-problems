# Blind reconstruction B — target `saw-maximal-paths` (level 1: statements only)

Reconstructor: blind reconstructor B. Level: **1** (statements of B1–B6 only; no proofs seen).
Sources read: `targets/ROLES.md`; the source paper (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, Ann. Probab. 48 (2020),
arXiv:1801.05777, directed last-passage version; cited below as DKNPS). No other file of this target was opened. So the comparison
with the written proofs is left to the coordinator; the proofs below are independent reconstructions.
Scratch code: `code_blindB/` (brute force; evidence only, except for B5, which is a finite check).

## Verdicts (summary)
| claim | verdict |
|---|---|
| B1 (a)–(f) | **VALID** |
| B2 | **VALID** (cosmetic: Ψ as described is a partial operation; extend it by the identity to get a map SAW_n → SAW_n) |
| B3 | **VALID** |
| B4 | **VALID** |
| B5 | **INVALID as stated.** Every numerical fact holds, but the sub-claim "σ is not a switch at y of any ω-maximal walk" is **false** (verified): σ = τ^y for three ω-maximal walks τ. Corrected wording in §B5 |
| B6 | **VALID**: the implication (Sat)+(ML-A)+(ML-B) ⇒ Q1, and the unconditional bifurcation claim. **But the hypothesis (ML-B) is false as stated** (verified counterexamples in §B6.4, already for S = {y}), so the implication currently proves nothing. (ML-A) and (Sat) are not checked |

## 0. Conventions and elementary facts
`d ≥ 2`; ν is a law on the finite set Θ ⊂ [0,1], min Θ = 0, max Θ = 1, p_min = min_θ ν({θ}) > 0 (Θ is the support of ν).
A walk σ is identified with its vertex set when summing weights: since σ is self-avoiding, W_σ = Σ_{z∈σ} ω_z.
Fix ω and π ∈ Π_max(ω); then D(σ) = W_π − W_σ ≥ 0 for every σ ∈ SAW_n.

**Fact 0 (geometry of a turn).** If π_k (0<k<n) is a turn of a self-avoiding walk, the steps u = π_k − π_{k−1} and
v = π_{k+1} − π_k are orthogonal unit vectors (v ≠ u by definition; v ≠ −u since π_{k+1} ≠ π_{k−1}). Hence π_{k−1}, π_k, π_{k+1},
y* = π_{k−1} + v are the four corners of a unit square: y* ~ π_{k−1}, y* ~ π_{k+1}, ‖y* − π_k‖_∞ = 1, and π_k, y* are the only
two common neighbours of π_{k−1} and π_{k+1}.

**Fact 1 (switch inequality).** If π ∈ Π_max(ω) and z = π_j is a free turn of π, then ω_z ≥ ω_{z*}.
*Proof.* By Fact 0 and z* ∉ π, π^z ∈ SAW_n, and W_{π^z} = W_π − ω_z + ω_{z*} ≤ M_n = W_π. ∎

---------------------------------------------------------------------------------------------------------------------------------
## B1 — VALID

Setting: π ∈ Π_max(ω), y = π_k a free turn, ω_y > ω_{y*}, B a finite box containing y, y*, π_{k±1}; ω' as in the statement.
Write O := B ∖ (π ∪ {y*}). Since y ∈ π ∩ B and y* ∈ B ∖ π (y is free), B is the disjoint union
B = C ⊔ {y} ⊔ {y*} ⊔ O, with π ∩ B = C ⊔ {y}. The difference ω' − ω vanishes off B, and on B it equals
1 − ω_z on C, −ω_y at y, −ω_{y*} at y*, and −ω_z on O. Note ℒ(σ) ≥ 0 because all weights lie in [0,1].

**(a)** For σ ∈ SAW_n,
W'_σ − W_σ = Σ_{z∈σ∩C}(1−ω_z) − ω_y·1{y∈σ} − ω_{y*}·1{y*∈σ} − Σ_{z∈σ∩O} ω_z,
and for σ = π (π ∩ B = C ∪ {y}): W'_π − W_π = Σ_{z∈C}(1−ω_z) − ω_y. Subtracting,
W'_σ − W'_π = (W_σ − W_π) − Σ_{z∈C∖σ}(1−ω_z) + ω_y(1 − 1{y∈σ}) − ω_{y*}1{y*∈σ} − Σ_{z∈σ∩O}ω_z = −D(σ) − ℒ(σ) + ω_y·1{y∉σ}. ∎

**(b)** π ∈ Π_max(ω') ⟺ W'_σ ≤ W'_π for all σ ∈ SAW_n ⟺ (by (a)) D(σ) + ℒ(σ) ≥ ω_y·1{y∉σ} for all σ. For σ ∋ y this reads
D + ℒ ≥ 0, which always holds. ∎

**(c)** "Turn" and "free" are properties of the walk π alone. π ∈ Π_max(ω') is assumed, and ω'_y = 0 = ω'_{y*}. ∎

**(d)** Under π ∈ Π_max(ω'), M_n(ω') = W'_π. If σ ∈ Π_max(ω') and y ∈ σ, then by (a), 0 = W'_σ − W'_π = −D(σ) − ℒ(σ). Both terms
are ≥ 0, so D(σ) = 0, i.e. W_σ = W_π = M_n(ω), so σ ∈ Π_max(ω). ∎

**(e)** Let σ ∈ Π_max(ω') with (σ_{j−1}, σ_j, σ_{j+1}) = (π_{k−1}, y*, π_{k+1}) or (π_{k+1}, y*, π_{k−1}), where 1 ≤ j ≤ n−1.
If y ∈ σ, then σ ∈ Π_max(ω) by (d). If y ∉ σ, let σ̃ be σ with σ_j = y* replaced by y. Then:
* σ̃ is a nearest-neighbour walk (y ~ π_{k±1});
* it is self-avoiding (y ∉ σ, and y* occurs in σ only at index j);
* σ̃_0 = σ_0 = 0 (j ≥ 1).
So σ̃ ∈ SAW_n passes through (π_{k−1}, y, π_{k+1}) consecutively, in the same orientation as σ. Moreover y = σ̃_j is a turn of σ̃ with
corner σ̃_{j−1} + σ̃_{j+1} − σ̃_j = π_{k−1} + π_{k+1} − π_k = y* ∉ σ̃. So y is a free turn of σ̃ and σ̃^y = σ.
For the weights: D(σ̃) = D(σ) − ω_y + ω_{y*}, and (a) together with W'_σ = W'_π and y ∉ σ gives D(σ) + ℒ(σ) = ω_y. Hence
D(σ̃) = −(ℒ(σ) − ω_{y*}) = −[Σ_{C∖σ}(1−ω_z) + Σ_{σ∩O}ω_z] ≤ 0, using y* ∈ σ. Since also D(σ̃) ≥ 0, D(σ̃) = 0, so
σ̃ ∈ Π_max(ω). ∎ (In this case σ ∉ Π_max(ω), since D(σ) = ω_y − ω_{y*} > 0.)

**(f)** If σ ∈ Π_max(ω') falls under neither (d) nor (e), then y ∉ σ and σ does not contain (π_{k−1}, y*, π_{k+1}) consecutively in
either order. By (a), W'_σ = W'_π gives D(σ) + ℒ(σ) = ω_y. ∎

Remarks. (a)–(f) use only π ∈ Π_max(ω) and that y is a free turn; ω_y > ω_{y*} is needed only for the parenthetical remark in (e)
(and to make the surgery non-trivial). B need not be a box: any finite set containing y, y*, π_{k±1} works.

Numerics (evidence). `check_B1_B2_random.py`, d = 2, n ∈ {8, 10}: 9,932 random instances (Θ mixed, sparse {0,1}, and "ones on π"
modes; random boxes). Each instance checks identity (a) for **all** σ ∈ SAW_n and the equivalence (b). In the 9,393 instances where π
stays ω'-maximal, the classification (d)/(e)/(f) of all of Π_max(ω') was also checked. There were 0 failures.

---------------------------------------------------------------------------------------------------------------------------------
## B2 — VALID

Hypotheses: π ∈ Π_max(ω'); σ ∈ Π_max(ω') is of type (f), so y ∉ σ and D(σ) + ℒ(σ) = ω_y. The walk σ contains π_{k−1}, π_{k+1}
at indices a < b. P = (σ_a, …, σ_b) has b − a = 2 + 2s steps, and its interior P° = {σ_{a+1}, …, σ_{b−1}} lies in
O = B ∖ (π ∪ {y*}). E = (e_1, …, e_{2s}) satisfies σ_n ~ e_1 and e_i ~ e_{i+1}, the e_i are distinct, and
e_i ∉ (σ ∖ P°) ∪ {y}.
(The condition s ≥ 1 is automatic. By bipartiteness b − a is even, and b − a = 2 would force P° to be a common neighbour of
π_{k±1}, i.e. y or y* (Fact 0), both excluded.)

Put σ̃ := (σ_0, …, σ_a, y, σ_b, …, σ_n, e_1, …, e_{2s}).

*Step 1: σ̃ ∈ SAW_n.* The number of steps is a + 2 + (n − b) + 2s = n. Nearest-neighbour: σ_a ~ y ~ σ_b, since y = π_k is adjacent to
π_{k±1}, and σ_n ~ e_1. The endpoints σ_0 and σ_n of σ are not interior points of the sub-path P (0 ≤ a, b ≤ n), so σ̃ still starts at
σ_0 = 0. The vertex set is (σ ∖ P°) ⊔ {y} ⊔ {e_1, …, e_{2s}}. Here σ ∖ P° has distinct vertices, y ∉ σ, and the e_i are distinct and
avoid (σ ∖ P°) ∪ {y}. So σ̃ is self-avoiding.

*Step 2: σ̃ ∈ Π_max(ω).* W_σ̃ = W_σ − Σ_{P°}ω_z + ω_y + Σ_i ω_{e_i}. As P° ⊂ σ ∩ O, ℒ(σ) ≥ Σ_{z∈σ∩O}ω_z ≥ Σ_{P°}ω_z. Then
ω_y = D(σ) + ℒ(σ) ≥ W_π − W_σ + Σ_{P°}ω_z, hence W_σ̃ ≥ W_π + Σ_i ω_{e_i} ≥ W_π = M_n(ω). Since W_σ̃ ≤ M_n(ω), equality holds and
σ̃ ∈ Π_max(ω). As by-products, ω_{e_i} = 0 for all i, ℒ(σ) = Σ_{P°}ω_z, and D(σ) = ω_y − Σ_{P°}ω_z.

*Step 3: the maps Ψ.* For an oriented triple (u, y, v) ∈ {(π_{k−1}, y, π_{k+1}), (π_{k+1}, y, π_{k−1})} and a path
P = (u, p_1, …, p_{2s+1}, v), define Ψ_{u,P} : SAW_n → SAW_n as follows.
* If τ has τ_j = y with (τ_{j−1}, τ_{j+1}) = (u, v), let τ'' := (τ_0, …, τ_{j−1}, p_1, …, p_{2s+1}, τ_{j+1}, …, τ_n), truncated
  to its first n+1 vertices. If τ'' is self-avoiding, set Ψ(τ) := τ''.
* Otherwise set Ψ(τ) := τ.

In σ̃ the triple (σ_a, y, σ_b) sits at indices a, a+1, a+2. Replacing y by P° gives (σ_0, …, σ_n, e_1, …, e_{2s}), whose truncation
is σ, and σ is self-avoiding. So Ψ_{σ_a,P}(σ̃) = σ.
Ψ is determined by the orientation (2 choices) and by P, a self-avoiding path contained in B. So the number of maps is at most
2·N(B), where N(B) ≤ |B|·(2d)^{|B|} is the number of self-avoiding paths inside B. This bound depends only on |B| and d: not on n,
and not even on π or k once B is fixed. ∎

Cosmetic point: "Ψ replaces the sub-path (π_{k−1}, y, π_{k+1}) by P and deletes the last 2s steps" is only a partial operation on
SAW_n; extending it by the identity, as above, makes it a map SAW_n → SAW_n without changing any count.

Numerics (evidence). There were 188 instances where B2's hypotheses hold (n = 8, 10), with 9,121 continuations E checked (capped at
50 per instance). In every case σ̃ is ω-maximal and Ψ(σ̃) = σ. The configuration E2 of B5 is such an instance: P = (2,0),(2,−1),(3,−1),(4,−1),(4,0),(4,1),(3,1), s = 2,
E = (3,4),(3,5),(3,6),(3,7), and σ̃ = π.

---------------------------------------------------------------------------------------------------------------------------------
## B3 — VALID

Let h_0 := 0 and h_i := Σ_{l≤i}(−1)^{l+1}a_l, and ε_i := (−1)^{i+1}e_2. Run i (1 ≤ i ≤ m) lies in column i−1: it goes from
(i−1, h_{i−1}) to (i−1, h_i) in a_i steps of ε_i. For i < m it is followed by one step +e_1, from (i−1, h_i) to (i, h_i). The number of
steps is Σa_i + m − 1 = n.

*Self-avoiding.* The vertices of κ(a) with first coordinate i−1 are exactly those of run i, including its first vertex (the origin, or
the endpoint of the preceding horizontal step). These are a_i + 1 distinct points of a vertical segment, and different columns are
disjoint.

*All turns closed.* A vertex in the interior of a vertical run has both steps equal to ε_i, so it is not a turn. Horizontal steps are
isolated (a_i ≥ 1). So the turns are exactly u_i := (i−1, h_i) and v_i := (i, h_i) for 1 ≤ i ≤ m−1. These are interior vertices:
the index of u_i is ≥ a_1 ≥ 1, and the index of v_i is ≤ n − a_{i+1} ≤ n − 1.
* At u_i, the previous vertex is u_i − ε_i and the next is v_i. So u_i* = v_i − ε_i = v_i + ε_{i+1}, the second vertex of run i+1
  (it exists since a_{i+1} ≥ 1).
* At v_i, the previous vertex is u_i and the next is v_i − ε_i. So v_i* = u_i − ε_i, the second-to-last vertex of run i (it exists
  since a_i ≥ 1).

Both corners lie on κ(a).

*Count.* κ(a) is determined by its word of n letters in {V, H} (vertical step / +e_1 step), because the direction of each vertical
step is fixed by the parity of its run. So a ↦ κ(a) is a bijection between the admissible (m; a_1, …, a_m) and the words of length n
that begin and end with V and contain no HH. Let G_n be the number of such words. G_1 = 1 (V) and G_2 = 1 (VV). For n ≥ 3, delete
the final V. If the remaining word ends in V, it is an admissible word of length n−1. Otherwise it ends in H, preceded by a V (no HH,
n−2 ≥ 1), and deleting that H leaves an admissible word of length n−2. Both operations are reversible, so G_n = G_{n−1} + G_{n−2} and
G_n = F_n. Finally, F_n ≥ φ^{n−2}: F_1 = 1 ≥ φ^{−1}, F_2 = 1 = φ^0, and F_n ≥ φ^{n−3} + φ^{n−4} = φ^{n−4}(φ+1) = φ^{n−2}. ∎

Numerics: for n = 1, …, 22 all combs were generated (`check_B3_B4.py`). They are SAWs, have no free turn, and number exactly F_n.

Context remark: B3 shows that in the self-avoiding setting, walks with *no* free turn are exponentially numerous. So the directed-case
union bound behind "every maximal path has ≥ κn turns" (DKNPS Proposition 4) does not transfer verbatim from turns to free turns.

---------------------------------------------------------------------------------------------------------------------------------
## B4 — VALID

The tree 𝕋 has a root ρ with 2d children, and every other vertex has b = 2d − 1 ≥ 3 children (no leaves). The n-step paths from ρ
are (ρ, v_1, …, v_n), and there are 2d·b^{n−1} of them. Since ω_ρ is common to all paths, maximality concerns
W° := Σ_{i=1}^n ω_{v_i}. Let M° be its maximum, so Π^𝕋_max = {paths with W° = M°}.

Large-deviation facts (S_L = sum of L i.i.d. ν-variables, Λ(θ) = log E e^{θω}, I(a) = sup_θ(θa − Λ(θ)); Cramér's theorem for bounded
i.i.d. variables and its Chernoff bound):
* (LD1) P(S_L ≥ aL) ≤ e^{−L·I(a)} for every a ≥ Eω and L ≥ 1.
* (LD2) (1/L) log P(S_L ≥ aL) → −I(a) for a ∈ (Eω, 1).
* (LD3) I is convex and lower semicontinuous, and finite on [0,1] (the convex hull of the finite support). Hence it is continuous on
  [0,1]: on the interior by convexity, and at the endpoints by convexity plus lower semicontinuity. Also I(Eω) = 0, I is strictly
  increasing on [Eω, 1] (convex, vanishing only at Eω), and I(1) = lim_{θ→∞}(θ − Λ(θ)) = −log q.

Since bq < 1, we have I(Eω) = 0 < log b < −log q = I(1). By continuity there is γ ∈ (Eω, 1) with I(γ) = log b.
Fix δ > 0, choose ε ∈ (0, γ − Eω) with I(γ) − I(γ−ε) ≤ (δ ln 2)/2, and set a := γ − ε/2.

*Upper bound.* Let Z_n := #{n-step paths with W° ≥ (γ−ε)n}. The n non-root vertices of a path are distinct, so by (LD1)
E Z_n = 2d·b^{n−1}·P(S_n ≥ (γ−ε)n) ≤ (2d/b)·exp(n(log b − I(γ−ε))) = (2d/b)·exp(n(I(γ) − I(γ−ε))) ≤ (2d/b)·2^{δn/2}.
By Markov's inequality, P(Z_n > 2^{δn}) ≤ (2d/b)·2^{−δn/2}.

*Lower bound on M°.* Since I(a) < I(γ) = log b, (LD2) gives (1/L) log(b^L P(S_L ≥ aL)) → log b − I(a) > 0. Fix L with
m := b^L·P(S_L ≥ aL) > 1.
* For a non-root vertex u, call a descendant w at L levels below u *good for u* if the L vertices below u on the path u → w (w
  included) carry weight ≥ aL.
* Fix a non-root u_0, and set G_0 = {u_0}, G_{t+1} = {w : w good for some u ∈ G_t}.
* G_0, …, G_t are determined by the weights at depths ≤ depth(u_0) + tL. The numbers of good descendants of the distinct u ∈ G_t are
  functions of the weights in the disjoint L-level blocks below them. Each such block is a b-ary tree, so these numbers are i.i.d.
  with mean m.
* Hence (|G_t|) is a Galton–Watson process with mean m > 1 (offspring ≤ b^L), and it survives with some probability ρ_L > 0. On
  survival, every t has some w ∈ G_t, i.e. a path of tL steps below u_0 with weight ≥ taL.

Now fix j ≥ 1. The 2d·b^{j−1} vertices at depth j root disjoint subtrees, so their processes are independent, and all die out with
probability (1 − ρ_L)^{2d b^{j−1}}. If the process of some u at depth j survives, take t = ⌊(n−j)/L⌋ and w ∈ G_t(u), and extend
ρ → u → w arbitrarily to n steps (weights ≥ 0). This gives M° ≥ taL ≥ a(n − j − L) ≥ (γ−ε)n as soon as n ≥ 2a(j+L)/ε. Hence
limsup_n P(M° < (γ−ε)n) ≤ (1−ρ_L)^{2d b^{j−1}} for every j, and so P(M° < (γ−ε)n) → 0.

*Conclusion.* On {M° ≥ (γ−ε)n}, every maximal path has W° ≥ (γ−ε)n, so |Π^𝕋_max| ≤ Z_n. Therefore
P(|Π^𝕋_max| > 2^{δn}) ≤ P(M° < (γ−ε)n) + (2d/b)2^{−δn/2} → 0. ∎

Remarks.
1. bq < 1 is used exactly to put γ strictly below 1, where I is continuous and the equation I(γ) = log b is solvable. If bq > 1, the
   ones-only subtree is a supercritical Galton–Watson tree with mean bq, so with positive probability there are about (bq)^n maximal
   paths.
2. The proof gives log|Π^𝕋_max| = o(n) in probability but no rate.
3. Population-dynamics evidence (`check_B3_B4.py`, b = 3, {0,1} weights, pool of 10^5): as n goes from 10 to 80, the median of
   log₂N/n falls from 0.23 to 0.04 for q = 0.2 and from 0.28 to 0.06 for q = 0.3. For q = 0.5 (bq = 1.5) it stays near 0.6 (0.65 to
   0.59). Evidence only.

---------------------------------------------------------------------------------------------------------------------------------
## B5 — INVALID as stated (one false sub-claim); all numbers verified

Two independent enumerations were used: `check_B5.py` (vectorised) and `recount_B5.py` (pure Python, different enumeration). Both find
#SAW_8 = 5916 and #SAW_10 = 44100, the known values.

**E1 (n = 8): all TRUE.**
* π ∈ SAW_8, and ω has exactly 7 ones, all on π. So M_8(ω) = 7 = W_π, π ∈ Π_max(ω), and **|Π_max(ω)| = 19**.
* y = π_3 = (3,0) is a free turn with y* = (2,1). In ω^D the ones are (0,0),(1,0),(2,0),(3,0),(3,1),(2,1),(3,2),(4,2).
* The walk (0,0),(1,0),(2,0),(3,0),(3,1),(2,1),(2,2),(3,2),(4,2) collects all 8 ones, so M_8(ω^D) = 8. π misses y*, so W^D_π = 7, and
  π ∉ Π_max(ω^D). Also |Π_max(ω^D)| = 2.

**E2 (n = 10): every numerical claim TRUE.**
* ω has exactly 6 ones, all on π, so M_10(ω) = 6 and π ∈ Π_max(ω); **|Π_max(ω)| = 230**. Every ω-maximal walk visits y = (3,0),
  because it must collect all six ones.
* After the surgery, ω' has its ones exactly at (0,0),(1,0),(2,0),(3,1),(3,2),(3,3), all six on π. So M_10(ω') = 6 = W'_π and
  π ∈ Π_max(ω'); **|Π_max(ω')| = 364**.
* y is a free turn with ω'_y = ω'_{y*} = 0, so it is a bifurcation of π in ω'.
* σ is a 10-step SAW that collects all six ω'-ones, so it is ω'-maximal. It avoids y and y* = (2,1), and W_σ = 5 < 6, so
  σ ∉ Π_max(ω).
* Classification of Π_max(ω'):
  * 210 walks contain y; all are in Π_max(ω), as B1(d) predicts.
  * 138 contain (π_2, y*, π_4) consecutively; all are switches σ̃^y, as B1(e) predicts.
  * 16 are of class (f).

**FALSE sub-claim: "σ is not a switch at y of any ω-maximal walk (indeed every ω-maximal walk visits y)".** The setting defines the
switch of a walk τ at its free turn y = τ_j as replacing τ_j by τ's *own* corner τ_{j−1} + τ_{j+1} − τ_j. With that definition,
σ = τ^y for each of the three ω-maximal walks
* τ_1 = (0,0),(1,0),(2,0),(3,0),(3,−1),(4,−1),(4,0),(4,1),(3,1),(3,2),(3,3) (corner of τ_1 at y: (2,−1));
* τ_2 = (0,0),(1,0),(2,0),(2,−1),(3,−1),(3,0),(4,0),(4,1),(3,1),(3,2),(3,3) (corner (4,−1));
* τ_3 = (0,0),(1,0),(2,0),(2,−1),(3,−1),(4,−1),(4,0),(3,0),(3,1),(3,2),(3,3) (corner (4,1)).

Hand check for τ_1: it is self-avoiding and collects all six ones of ω (weight 6 = M_10(ω)). At y = (τ_1)_3 the steps are +e_1 then
−e_2 (a turn), and the corner (2,0)+(3,−1)−(3,0) = (2,−1) ∉ τ_1. Replacing (3,0) by (2,−1) gives exactly σ. The parenthetical reason
is true but irrelevant: *every* switch at y avoids y.

**What is true, and presumably intended (proposed corrected wording).** "σ is ω'-maximal, avoids y and y*, is not ω-maximal, and is
not of the form σ̃^y with σ̃ ∈ Π_max(ω) passing through (π_2, y, π_4). (Every such switch contains y*.) That is, σ is of class (f):
D(σ) = 1, ℒ(σ) = 0, D + ℒ = ω_y." It also violates DKNPS locality (their Definition 7, item 2). Its excursion off π between
z_0 = (2,0) and z_1 = (3,1) is {(2,−1),(3,−1),(4,−1),(4,0),(4,1)}, of ω-weight 0. This differs from the ω-weight 1 of π(z_0,z_1) =
{(3,0)}, and the excursion is not {y*}.
If one wants an ω'-maximal walk that is not τ^y for *any* ω-maximal τ, the same configuration has 14 of them (all of class (f)), e.g.
(0,0),(1,0),(2,0),(2,1),(1,1),(1,2),(2,2),(2,3),(3,3),(3,2),(3,1). Each of the 14 has ω-weight 5 and misses exactly one ω-one,
namely y. A single switch τ^z = σ' of an ω-maximal τ would therefore need z = y, which the enumeration excludes. So these 14 are not
single switches of ω-maximal walks at *any* vertex. All 14 pass through y*, though never between π_2 and π_4; σ is the only
class-(f) walk avoiding both y and y*.

---------------------------------------------------------------------------------------------------------------------------------
## B6 — VALID

### B6.1 Unconditional claim: bifurcations outside S
Setting: π ∈ Π_max(ω); S a set of free turns of π with ‖y − y'‖_∞ > 2R+2 for distinct y, y' ∈ S; ω' is the neutralising surgery in
each B_R(y), y ∈ S. The boxes are pairwise disjoint, so ω' is well defined. Let U := ∪_{y∈S} B_R(y). From the definition:
* for v ∈ B_R(y) with y ∈ S: ω'_v = 1 if v ∈ π ∖ {y}, and ω'_v = 0 if v = y, v = y*, or v ∉ π;
* ω'_v = ω_v for v ∉ U.

In particular **every non-π vertex of U has ω'-weight 0, and every π-vertex of U ∖ S has ω'-weight 1.**

**Claim.** Assume π ∈ Π_max(ω'). If z = π_j ∉ S is a bifurcation of π in ω' (a free turn with ω'_z = ω'_{z*}), then ω_z = ω_{z*}.
*Proof.* z* ∉ π because z is free.
* Case 1: z ∉ U and z* ∉ U. Then ω_z = ω'_z = ω'_{z*} = ω_{z*}.
* Case 2: z ∈ U. Since z ∈ π ∖ S, ω'_z = 1, so ω'_{z*} = 1. As z* ∉ π, z* ∈ U would give ω'_{z*} = 0; hence z* ∉ U and
  ω_{z*} = ω'_{z*} = 1. Fact 1 (π ∈ Π_max(ω)) gives ω_z ≥ ω_{z*} = 1, so ω_z = 1 = ω_{z*}.
* Case 3: z ∉ U and z* ∈ U. Then ω'_{z*} = 0 (z* ∉ π), so ω_z = ω'_z = 0, and Fact 1 gives 0 ≤ ω_{z*} ≤ ω_z = 0. ∎

Every y ∈ S is a bifurcation of π in ω': y is a free turn, ω'_y = ω'_{y*} = 0, and π ∈ Π_max(ω'). So in this setting **(L1) is
equivalent to π ∈ Π_max(ω')**. The separation is used only for the well-definedness of ω'; R-cleanness, g_y ≥ ω_y and ω_y > ω_{y*}
are not used.
Numerics (evidence): `check_B6_multibox.py` (n = 12 with R = 1, and n = 10 with R = 2; 294 instances with ≥ 2 boxes) checked
866 bifurcations of π in ω' outside S, 138 of them with exactly one of z, z* inside U. There were 0 failures. The single-box version
inside `check_B1_B2_random.py` checked 4,600 more, also with 0 failures.

### B6.2 The implication (Sat) + (ML-A) + (ML-B) ⇒ Q1
Inputs used: (i), (ii), (iii) as given; (ML-A) and (ML-B) for the fixed R. Constants:
* δ_2 from (Sat) via (i);
* c = c(δ_2) from (ML-A);
* K = K(R,d) from (ML-B);
* c' := c / (2(4R+5)^d), A := 2^{2d+3}·K·p_min^{−(2R+1)^d} ≥ 1;
* δ > 0 with δ ≤ min{δ_2, c/(2(2d+1)), c'e^{−2}/A}. Then δ < c' ≤ c.

*Finite probability space.* All events below depend only on ω restricted to Λ := [−(n+R+1), n+R+1]^d. Paths of n steps from 0 stay in
[−n,n]^d, and the surgery boxes stay within R of them. So we work on Θ^Λ, where P(ω) = Π_{z∈Λ}ν(ω_z) and the multi-valued map principle
(DKNPS Lemma 6, a statement about a discrete probability space) applies verbatim.

*Decomposition.* Let G_n := {∃π ∈ Π_max having ≥ cn R-clean free turns y with g_y ≥ ω_y}. Since δ ≤ δ_2,
{|Π_max| ≤ 2^{δn}} ⊂ A_1 ∪ A_2 ∪ ℰ, where
* A_1 := {M_n > (1−δ_2)n, |Π_max| ≤ 2^{δ_2 n}}, with P(A_1) ≤ e^{−δ_2 n} by (i);
* A_2 := {M_n ≤ (1−δ_2)n} ∖ G_n, with P(A_2) ≤ e^{−cn} by (ML-A);
* ℰ := {|Π_max| ≤ 2^{δn}} ∩ G_n.

*Selecting S.* Let ω ∈ ℰ and let π ∈ Π_max(ω) be a path given by G_n, with Y_π its set of ≥ cn turns as in (ML-A).
* By (ii) and |Π_max(ω)| ≤ 2^{δn}, π has at most (2d+1)δn bifurcations: 2^{⌈k/(2d+1)⌉} ≤ 2^{δn} forces k ≤ (2d+1)δn.
* For every other y ∈ Y_π we have ω_y ≠ ω_{y*}, hence ω_y > ω_{y*} by Fact 1. So Y'_π := {y ∈ Y_π : ω_y > ω_{y*}} has
  |Y'_π| ≥ (c − (2d+1)δ)n ≥ cn/2.
* A greedy maximal subset A_π ⊂ Y'_π with pairwise ℓ^∞-distances > 2R+2 satisfies |A_π| ≥ |Y'_π|/(4R+5)^d ≥ c'n. Indeed, every point of
  Y'_π is within ℓ^∞-distance 2R+2 of A_π, and each point has (4R+5)^d lattice points within that distance.

*Multi-valued map.*
* ℰ' := Θ^Λ (everything).
* 𝒮(ω) := {(π, S) : π ∈ Π_max(ω) with the (ML-A) property, S ⊂ Y'_π, |S| = ⌊δn⌋, S pairwise at ℓ^∞-distance > 2R+2}.
* T(ω, π, S) := ω' (the surgery in each B_R(y), y ∈ S). Its values 0 and 1 lie in Θ, so ω' ∈ Θ^Λ.

Then:
* |𝒮(ω)| ≥ C(⌈c'n⌉, ⌊δn⌋) ≥ (c'/δ)^{⌊δn⌋} for ω ∈ ℰ (all ⌊δn⌋-subsets of A_π qualify).
* *Condition of Lemma 6.* For fixed F = (π, S) and ω', put U = ∪_{y∈S}B_R(y), so |U| = |S|(2R+1)^d. Then
  {ω : T(ω,F) = ω'} ⊂ {ω : ω|_{Λ∖U} = ω'|_{Λ∖U}}, whose probability is Π_{z∈Λ∖U}ν(ω'_z) ≤ P(ω')·p_min^{−|U|}. So the condition holds
  with ε = p_min^{(2R+1)^d δn}.
* *Counting.* By (ML-B), T is SAW-local with K options on every (ω, π, S) with ω ∈ ℰ and (π,S) ∈ 𝒮(ω). Also |Π_max(ω)| ≤ 2^{δn} and
  |S| ≤ δn. So (iii) gives |𝒯(ω')| ≤ 2^{(2d+3+log₂K)δn}.
* *Conclusion of Lemma 6.* P(ℰ) ≤ 2^{(2d+3+log₂K)δn}·p_min^{−(2R+1)^d δn}·(δ/c')^{⌊δn⌋} ≤ (c'/δ)·(Aδ/c')^{δn} ≤ (c'/δ)e^{−2δn}.
  This is ≤ e^{−δn} for n large. (We used δ/c' < 1 and ⌊δn⌋ ≥ δn − 1.)

Altogether, P(|Π_max| ≤ 2^{δn}) ≤ e^{−δ_2 n} + e^{−cn} + e^{−δn} ≤ 3e^{−δn}, using δ ≤ min(δ_2, c). With δ* := δ/2:
P(|Π_max| ≤ 2^{δ* n}) ≤ 3e^{−δn} ≤ e^{−δ* n} for all large n, which is Q1. The constants are chosen in the order R → δ_2 → c → K → δ,
so there is no circularity. ∎

### B6.3 Sanity checks of the given ingredients (not required; all consistent)
* **(iii)**, re-derived. Fix ω' and one preimage (ω^0, π^0, S^0). By (L2), |Π_max(ω')| ≤ K^{δn}·2^{δn}, and (L1) puts every admissible
  π in Π_max(ω'). For a fixed π and a preimage (ω^1, π, S^1), (L1) gives Bif_{ω'}(π) ⊂ S^1 ∪ Bif_{ω^1}(π), which has size
  ≤ δn + (2d+1)δn by (ii). Every admissible S is contained in Bif_{ω'}(π), giving ≤ 2^{(2d+2)δn} choices. The product is
  2^{(2d+3+log₂K)δn}.
* **(ii)**, re-derived. Build the conflict graph on the k bifurcations of π: π_j conflicts with π_{j±1}, and with any bifurcation that
  has the same corner.
  * If π_{j'} has corner c = π_j*, then π_{j'±1} are π-neighbours of c. The pairs {j'−1, j'+1} are distinct edges of a graph on the set
    N of indices of π-vertices adjacent to c, where each edge joins i and i+2. That graph is a disjoint union of paths, so it has at most
    |N| − 1 ≤ 2d − 1 edges. Hence at most 2d − 2 other bifurcations share c.
  * So the maximum degree is ≤ 2d, and a greedy independent set has ≥ ⌈k/(2d+1)⌉ elements. Any subset of it can be switched
    simultaneously: the corners are distinct and off π, and no two switched indices are adjacent. Every such switched walk is
    self-avoiding with weight W_π, giving 2^{⌈k/(2d+1)⌉} distinct maximal walks.
* **(i)**: the proof of DKNPS Lemma 10 transfers. Set every sub-1 weight of π to 1. If σ is ω'-maximal it uses only ω'-ones, so
  W_σ ≥ (n+1) − Σ_{z∈π, ω_z<1}(1−ω_z) = W_π; hence maximal walks of ω' are ω-maximal. At most (δn+1)/c_Θ sites change, where
  c_Θ = 1 − (second largest element of Θ), and (Sat) bounds P(ℰ'). In the point-to-anywhere setting, the cone part of that proof is
  not needed.

### What B6 does *not* establish
(Sat), (ML-A) and (ML-B) are assumptions. By B6.1, the content of (ML-B) is: π ∈ Π_max(ω') (part of (L1)), plus the K^{|S|}-map
representation (L2) of *all* of Π_max(ω'). E2 and B2 show that (L2) must handle class-(f) walks (detours inside the box, compensated
at the end of the walk), which are neither ω-maximal nor switches σ̃^y. Whether a bounded family of maps always suffices was not
examined. The first part, π ∈ Π_max(ω'), is **false** in general under the stated hypotheses (B6.4).

### B6.4 (ML-B) is false as stated: verified counterexamples
This goes beyond the claims I was asked to check, but it decides the route. With S = {y}, (L1) demands π ∈ Π_max(ω'). By B1(b) this
fails iff some σ ∌ y has D(σ) + ℒ(σ) < ω_y. The hypothesis g_y ≥ ω_y controls only the competitors that miss the whole corridor
(for those, ℒ(σ) ≥ g_y). A competitor that passes through the deficit sites of the corridor gets those deficits refilled too, and it
does not pay the loss ω_y at y.

**Counterexample 1** (`counterexample_MLB.py`; d = 2, R = 2, n = 10, Θ = {0,1}).
* π = (0,0),(1,0),(2,0),(3,0),(4,0),(4,1),…,(4,6).
* ω = 1 exactly on (0,0),(1,0),(3,0),(4,0),(4,1),(4,2),(2,−5),(2,−6),(2,−7),(2,−8).
* y = π_4 = (4,0), y* = (3,1), B_2(y) = [2,6]×[−2,2].

Checks:
* π ∩ B_2(y) = {π_2, …, π_6} is a single strand that contains neither π_0 nor π_n, and 2 < k = 4 < n − 2. So y is a 2-clean free
  turn.
* g_y = (1 − ω_{(2,0)}) + 0 + 0 + 0 = 1 ≥ ω_y = 1 > ω_{y*} = 0.
* M_10(ω) = 6 = W_π, by exhaustive search with both enumerations; |Π_max(ω)| = 269.
* σ = (0,0),(1,0),(2,0),(2,−1),(2,−2),…,(2,−8) has W_σ = 6 and avoids y. It passes through the only deficit site (2,0) of the
  corridor, and its other box vertices (2,−1),(2,−2) carry ω = 0. Hence D(σ) = 0 and ℒ(σ) = 0 < ω_y.
* After the surgery, W'_π = 6 + 1 − 1 = 6 while W'_σ = 7 = M_10(ω'). So π ∉ Π_max(ω'), and (L1) fails for S = {y}.

**Counterexample 2: the two-sided repair also fails.** Files: `uturn_example.json`, checked by `verify_dump.py` (pure Python); found
by `search_MLB_L1.py 13 10 2 1500 twosided_inner`.
* The natural repair, in the spirit of the paper's R-good turns, requires a deficit ≥ ω_y on *each* side of y within the strand,
  and a strand avoiding π_0 and π_n.
* In the random search this lowers the failure rate (plain conditions: 291 of 16,153 qualifying turns; two-sided: 1 of 8,732;
  two-sided and inner: 1 of 3,023; n = 12, two-sided and inner: 0 of 1,268), but not to zero.
* Example: π = (0,0),(1,0),(1,−1),(2,−1),(3,−1),(3,0),(3,1),(2,1),(1,1),(0,1),(−1,1), y = π_6 = (3,1), R = 2. The strand is π_1…π_8,
  with deficit 1 before and 1 after y; ω is a random {0,1} configuration stored in the JSON file.
* M_10(ω) = 9 = W_π, and M_10(ω') = 11 > 10 = W'_π.
* The ω'-maximal walk (0,0),(0,1),(1,1),(1,0),(1,−1),(2,−1),(3,−1),(3,−2),(4,−2),(5,−2),(6,−2) is ω-maximal and avoids y. It enters
  the strand at its far end π_8 = (1,1), hops across to the geometrically adjacent π_1 = (1,0), and follows the first half (a
  "U-turn"), so it collects both deficits.
* With π and σ fixed, there is no instance where ω is supported on π ∪ σ, ω_y = 1 and the deficits sit at (1,0) and (1,1).
  `counterexample_MLB_twosided.py` checks all 4,096 such configurations. So this failure relies on ω-structure off π ∪ σ, which
  fits how rare it is in the search.

**Consequence.** (ML-B) as stated is false, already for |S| = 1. The implication in B6.2 is still correct, but as formulated it
rests on a false hypothesis. The smallest missing lemma is a cleanliness condition (deterministic, or holding for the turns
selected by (ML-A)) that guarantees D(σ) + ℒ(σ) ≥ ω_y for every σ ∌ y. Neither g_y ≥ ω_y nor two-sided deficits is enough.

---------------------------------------------------------------------------------------------------------------------------------
## Issues found (for the coordinator)
1. **B5/E2, false sub-claim** (verified by two independent enumerations and by hand): σ = τ^y for three ω-maximal walks τ (corners
   (2,−1), (4,−1), (4,1)). Replace "is not a switch at y of any ω-maximal walk (indeed every ω-maximal walk visits y)" by "is not a
   switch σ̃^y of an ω-maximal σ̃ passing through (π_2, y, π_4) (it avoids y*), and is not ω-maximal (every ω-maximal walk visits y)". If
   E2 is used anywhere as evidence that the neutralising surgery is "not local", note that this σ *is* the image of an ω-maximal walk
   under the single map "switch at the vertex y". What survives is the failure of DKNPS-type locality (excursion of weight 0 ≠ 1).
2. **(ML-B) is false as stated** (§B6.4; verified by exhaustive enumeration with two independent codes). An R-clean free turn with
   g_y ≥ ω_y > ω_{y*} can have π ∉ Π_max(ω') after the surgery, because an ω-maximal competitor that avoids y but passes through the
   corridor's deficit sites gains from the refill. The two-sided-deficit variant also fails (U-turn example). B6's implication is
   therefore conditional on a false lemma; the smallest missing lemma is stated at the end of §B6.4.
3. B2 (cosmetic): Ψ must be extended to a total map SAW_n → SAW_n (e.g. by the identity) to fit (L2).
4. B6: (L1) reduces to π ∈ Π_max(ω') (B6.1). The separation > 2R+2 is only needed to make ω' well defined.
5. No issue with B1, B3, B4. B4 needs only bq < 1 and the finiteness of Θ (through Cramér's theorem).

## Reproduction
```
cd targets/saw-maximal-paths/code_blindB
python3 check_B5.py; python3 recount_B5.py; python3 check_B5_classf.py
python3 check_B1_B2_random.py 1 8 400; python3 check_B1_B2_random.py 5 10 1500 onpi; python3 check_B1_B2_random.py 3 10 1500 sparse
python3 check_B6_multibox.py 7 12 1 1500; python3 check_B6_multibox.py 8 10 2 1500
python3 check_B3_B4.py
python3 counterexample_MLB.py; python3 search_MLB_L1.py 11 10 2 1500
python3 search_MLB_L1.py 13 10 2 1500 twosided_inner uturn_example.json; python3 verify_dump.py uturn_example.json
```
