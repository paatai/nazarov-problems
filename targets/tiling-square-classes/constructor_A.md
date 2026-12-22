Curated by Paata Ivanisvili

# N230: every square class is attained. Straight polyiamonds with an odd number of cells tile all large triangles

Problem id: N230 (W001-Q2). Constructor A. Started 21 December 2026, 22:05 PT.

**Status: PROVED** (this file is a complete proof; not yet audited). For every odd m ≥ 3 the straight polyiamond with m cells tiles every sufficiently large triangle of side N with m | N², every sufficiently large lattice trapezoid (angles 60°, 60°, 120°, 120°) of admissible area, and all sufficiently large scaled copies of itself. Consequence for N230: for every n ≥ 1 all but finitely many of the numbers n·j² (j = 1, 2, …) are admissible, with connected convex pieces. **Not claimed:** the determination of S; whether 7 ∈ S; explicit bounds.

## 1. Claims

> **Notation.** m = 2k+1 ≥ 3 is odd. P_m: union of m consecutive unit equilateral triangles in a row (isosceles trapezoid with parallel sides k+1, k and legs 1). D(R,L): isosceles trapezoid with parallel sides L, L+R, legs R, angles 60°, 60°, 120°, 120° (R, L ≥ 1 integers). T_N: equilateral triangle of side N. Areas in units of the unit triangle: m, R(R+2L), N². S: set of n such that an equilateral triangle is a union of n congruent, not necessarily connected polygons with disjoint interiors.
>
> **Theorem 1.** For every odd m ≥ 3 there are R_0, L_0 such that for all R ≥ R_0, L ≥ L_0: D(R,L) is tiled by copies of P_m iff m | R(R+2L).
>
> **Theorem 2.** For every odd m ≥ 3 there is N_0 such that for all N ≥ N_0: T_N is tiled by copies of P_m iff m | N².
>
> **Theorem 3.** For every odd m ≥ 3 there is λ_0 such that for all integers λ ≥ λ_0 the scaled copy λP_m is tiled by λ² copies of P_m.
>
> **Corollary 4.** For every n ≥ 1 there is k_0(n) such that for all j ≥ k_0(n) an equilateral triangle can be divided into exactly n·j² congruent convex polygons with at most four sides; in particular n·j² ∈ S for all j ≥ k_0(n).

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| A | Theorem A (row game, Section 4) | [proved] |
| 1–3 | Theorems 1–3 | [proved] |
| 4 | Corollary 4 | [proved] |
| V | Explicit certificates for m = 3, 5, 7, lifted to tilings of T_9, T_180, T_1071 and checked cell by cell | [verified by exact computation; a sanity check, not used in the proof] |
| G | Order of the group G of Section 6 is m² for m = 3, 5, 7, 9 (coset enumeration) | [verified by computation; a sanity check, not used in the proof] |

The "only if" parts are trivial: the number of tiles is the quotient of the areas. Only "if" has to be proved.

## 3. Geometry: filling a strip row by row

**Cells.** Put h = √3/2. For j ≥ 1 and i ∈ Z let q = i−j and let the *cell* (j,i) be
* for even i the up triangle with vertices (q/2, −jh), (q/2+1, −jh), (q/2+1/2, −(j−1)h);
* for odd i the down triangle with vertices (q/2, −(j−1)h), (q/2+1, −(j−1)h), (q/2+1/2, −jh).

These are all unit triangles of one triangular lattice that lie in y ≤ 0; row j is the strip −jh ≤ y ≤ −(j−1)h, and in it the cells are ordered from left to right by i. From the coordinates:

(a) (j,i) and (j,i+1) share an edge. For even i this edge is the segment from ((q+1)/2, −(j−1)h) to (q/2+1, −jh) ("direction \": going down one row moves right by 1/2). For odd i it is the segment from (q/2+1, −(j−1)h) to ((q+1)/2, −jh) ("direction /": going down one row moves left by 1/2).

(b) For even i the base of (j,i) is the top side of (j+1,i+1).

**Three kinds of rows of the lattice.** Horizontal rows: (j,i), (j,i+1), …. Rows in direction /: for even a the sequence …, (j,a+1), (j,a), (j+1,a+1), (j+1,a), (j+2,a+1), … ; consecutive cells share an edge by (a), (b), and all cells lie between the line that contains the edges between (j,a−1) and (j,a) and the line that contains the edges between (j,a+1) and (j,a+2) (j ∈ Z); these edges have direction /, and by the coordinates in (a) the edges for j and j+1 are adjacent segments of one line. Rows in direction \: for odd a the sequence …, (j,a), (j,a+1), (j+1,a+2), (j+1,a+3), (j+2,a+4), … ; consecutive cells share an edge by (a), (b) (note that a+1 is even), and they lie between two parallel lines of direction \. Hence **m consecutive cells of a horizontal row, or of one of these two sequences, form a copy of P_m.**

**Tiles used** (r is the first row; k = (m−1)/2):
* H: (j,i), …, (j,i+m−1), any j, i.
* M1 (a odd): (r+t, a+2t), (r+t, a+2t+1) for 0 ≤ t ≤ k−1, and (r+k, a+2k).
* M2 (a odd): (r, a+1), and (r+t, a+2t), (r+t, a+2t+1) for 1 ≤ t ≤ k.
* M3 (a even): (r, a), and (r+t, a), (r+t, a+1) for 1 ≤ t ≤ k.
* M4 (a even): (r+t, a), (r+t, a+1) for 0 ≤ t ≤ k−1, and (r+k, a+1).

M1 and M2 are 2k+1 consecutive cells of the sequence in direction \ (starting with (r,a), respectively (r,a+1)); M3 and M4 are 2k+1 consecutive cells of the sequence in direction / (M3: (r,a), (r+1,a+1), (r+1,a), …, (r+k,a+1), (r+k,a); M4: (r,a+1), (r,a), (r+1,a+1), …, (r+k−1,a), (r+k,a+1)). So all are copies of P_m.

**Filling.** Fix R ≥ 1 and use the rows 1, …, R. Let v⁰ = (1, 3, …, 2R−1). For v ∈ Z^R with v ≥ v⁰ let U(v) be the union of the cells (j,i), 1 ≤ j ≤ R, 2j−1 ≤ i < v_j. Call v *fillable* if U(v) is empty or tiled by copies of P_m. Then v⁰ is fillable and, by adding one tile to the right ends of the rows:

(F1) if v is fillable, then so is v + m·e_j for every j (tile H);

(F2) if v is fillable and the entries (v_r, …, v_{r+k}) are equal to the left side of one of the following lines, then the vector with these entries replaced by the right side is fillable:
```
M1, a odd :  (a, a+2, a+4, …, a+2k)      →  (a+2, a+4, …, a+2k, a+2k+1)
M2, a odd :  (a+1, a+2, a+4, …, a+2k)    →  (a+2, a+4, …, a+2k, a+2k+2)
M3, a even:  (a, a, …, a)                →  (a+1, a+2, …, a+2)
M4, a even:  (a, …, a, a+1)              →  (a+2, …, a+2, a+2)
```

**The target region.** Let M = 2(L+R) with L ≥ 1. Then U(M,…,M) consists of the cells 2j−1 ≤ i ≤ M−1 of the rows 1, …, R. Its left boundary consists of the edges between (j,2j−2) and (j,2j−1), which form the segment from (0,0) to (R/2, −Rh); its right boundary consists of the edges between (j,M−1) and (j,M), which form the segment from (L+R, 0) to (L+R−R/2, −Rh). So U(M,…,M) is a trapezoid with parallel sides L+R (top) and L (bottom) and legs R: **U(M,…,M) is a copy of D(R,L).**

**Blocks of rows.** For r_0 ≥ 0 the translation by r_0 units in direction \ maps the cell (j,i) to (j+r_0, i+2r_0); it maps the starting index 2j−1 of row j to the starting index 2(j+r_0)−1 of row j+r_0. So, if (M',…,M') is fillable for the strip of R' rows, then in a larger strip the rows r_0+1, …, r_0+R' can be filled up to the entry M'+2r_0, with tiles inside these rows.

## 4. The row game, and how Theorems 1–3 and Corollary 4 follow from it

**The game.** The states are the vectors w ∈ (Z/m)^R. The moves are M1–M4 of (F2), read modulo m, for every a ∈ Z/m (no parity condition) and on any k+1 consecutive entries. Write w → w' if w' is reached from w by finitely many moves (possibly none).

> **Theorem A.** For every odd m ≥ 3 there is R_0 ≥ m such that for all R ≥ R_0 and all c ∈ Z/m with R·c = R² in Z/m:  (1, 3, …, 2R−1) → (c, c, …, c).

(The condition on c is necessary: every move adds 2k+1 = m to the sum of the entries.) Theorem A is proved in Sections 5–7.

**Lemma 1 (lifting).** If (1,3,…,2R−1) → (c,…,c) in the game with R rows, then there is C = C(R,c) such that for every integer M ≥ C with M ≡ c (mod m) the vector (M,…,M) is fillable.

*Proof.* Let w⁰, w¹, …, w^ℓ be the states of the game. We construct fillable v^s ≡ w^s (mod m), starting with v⁰. Let v^s be given, and let the move from w^s to w^{s+1} be of type M_τ on the entries r, …, r+k with parameter a ∈ Z/m. As m is odd, there is an integer ã ≡ a (mod m) of the parity required in (F2) with ã ≥ max_j v^s_j. The entries of the left side of M_τ with parameter ã are ≥ ã and congruent to v^s_r, …, v^s_{r+k}. So by (F1) we can raise v^s_r, …, v^s_{r+k} to these entries, and then apply (F2). The result is v^{s+1}. Finally v^ℓ ≡ (c,…,c); put C = max_j v^ℓ_j and use (F1). ∎

**Proof of Theorem 1 from Theorem A.** Let R_0 be as in Theorem A, and let R_1 ≥ R_0 be a multiple of m. For every pair (R',c) with R' = R_1 and c ∈ Z/m arbitrary (allowed, because R_1 = 0 in Z/m), and for every pair with R_0 ≤ R' < R_0+R_1 and R'c = R'² in Z/m, Lemma 1 gives a constant C(R',c). These are finitely many pairs; let L_0 ≥ 1 be an integer with 2L_0 ≥ all these constants.

Let R ≥ R_0, L ≥ L_0, m | R(R+2L), and put M = 2(L+R). Write R = qR_1 + R' with q ≥ 0 and R_0 ≤ R' < R_0+R_1. Divide the R rows into q blocks of R_1 rows and a last block of R' rows. Consider a block with the rows r_0+1, …; here r_0 is a multiple of R_1, so r_0 ≡ 0 (mod m), and r_0 ≤ R−R'. By "Blocks of rows" it suffices that (M',…,M') with M' = M−2r_0 is fillable for the strip formed by this block alone. We have M' ≥ 2L+2R' ≥ 2L_0 and M' ≡ M (mod m). For a block of R_1 rows this follows from the choice of L_0 with c = M mod m. For the last block we need R'M ≡ R'² (mod m); since R' ≡ R, this is R·2(L+R) − R² = R(R+2L) ≡ 0, which is the hypothesis. So all rows can be filled up to the entry M, and D(R,L) = U(M,…,M) is tiled. ∎

**Proof of Theorem 2.** Let R_0, L_0 be as in Theorem 1. The triangle T_{3s} is the union of three copies of D(s,s) with disjoint interiors: in barycentric coordinates (α,β,γ), α+β+γ = 3s, α,β,γ ≥ 0, these are {β ≤ s, γ ≥ s}, {γ ≤ s, α ≥ s}, {α ≤ s, β ≥ s}. (If β ≤ s, a point lies in the first set or else γ < s and then α > s. If β > s, it lies in the third set or else α > s and then γ < s.) Let s_1 ≥ max(R_0,L_0) be a multiple of m and P = 3s_1. For every t ≥ 1, D(ts_1,ts_1) is tiled by Theorem 1, hence T_{tP} is tiled. Now let N ≥ N_0 := R_0+P+L_0 with m | N². Choose an integer t with R := N−tP ∈ [R_0, R_0+P), and put L := tP = N−R > N−R_0−P ≥ L_0; in particular t ≥ 1. A line parallel to a side cuts T_N into T_L and D(R,L). The first is tiled. For the second, R(R+2L) = (L+R)²−L² = N²−(tP)² is divisible by m, R ≥ R_0, L ≥ L_0, so it is tiled by Theorem 1. ∎

**Proof of Theorem 3.** λP_m = D(λ, kλ), and λ(λ+2kλ) = mλ². As k ≥ 1, Theorem 1 applies for λ ≥ max(R_0,L_0); the number of tiles is λ²m/m = λ². ∎

**Proof of Corollary 4.** Let n = 2^e·u with u odd.
*Case u ≥ 3, e = 2f.* Put N = u·2^f·j. Then u | N², and for large j Theorem 2 (m = u) gives a tiling of T_N by N²/u = u·4^f·j² = n·j² copies of P_u.
*Case u ≥ 3, e = 2f+1.* The same N gives u·4^f·j² copies of P_u; the axis of symmetry cuts each copy into two congruent right trapezoids, in total 2u·4^f·j² = n·j² pieces.
*Case u = 1.* If e = 2f, cut the triangle into (2^f j)² equilateral triangles; if e = 2f+1, cut each of them along an altitude. ∎

It remains to prove Theorem A.

## 5. Difference configurations and block moves

A *configuration* on an interval [α,β] of integers is a map d: [α,β] → Z/m. For w ∈ (Z/m)^R put w_0 = w_{R+1} = 0 and d_p = w_{p+1} − w_p for 0 ≤ p ≤ R. This is a bijection between (Z/m)^R and the configurations on [0,R] with Σ_p d_p = 0, and by summation by parts

(5.1)  Σ_{p=0}^{R} p·d_p = −Σ_{j=1}^{R} w_j.

A move on the entries w_{p+1}, …, w_{p+k+1} (so 0 ≤ p and p+k+1 ≤ R) becomes the following *move at p*:
```
M1: if d_{p+1} = … = d_{p+k} = 2             then d_p += 2,  d_{p+k} −= 1,  d_{p+k+1} −= 1
M2: if d_{p+1} = 1, d_{p+2} = … = d_{p+k} = 2 then d_p += 1,  d_{p+1} += 1,  d_{p+k+1} −= 2
M3: if d_{p+1} = … = d_{p+k} = 0             then d_p += 1,  d_{p+1} += 1,  d_{p+k+1} −= 2
M4: if d_{p+1} = … = d_{p+k−1} = 0, d_{p+k} = 1 then d_p += 2,  d_{p+k} −= 1,  d_{p+k+1} −= 1
```
Indeed the increments of the k+1 entries are (2,…,2,1) for M1 and M4 and (1,2,…,2) for M2 and M3. For p = 0 and for p+k+1 = R this is also correct because w_0 = w_{R+1} = 0 are fixed. No move asks for a condition on d_p or d_{p+k+1}. All moves preserve Σd_p and Σp·d_p in Z/m, because 2p−(p+k)−(p+k+1) = p+(p+1)−2(p+k+1) = −m.

We use the same moves for arbitrary configurations on arbitrary intervals [α,β] (a move at p needs α ≤ p and p+k+1 ≤ β), and write d → d' on [α,β]. The rules do not depend on the position (translation invariance), and moves on a subinterval can be carried out inside a larger interval, whatever the other values are.

**Lemma 2 (block moves).** Let d be a configuration on [α,β], α ≤ p, p+m ≤ β, and let ε ∈ {0,2}. If d_{p+1} = … = d_{p+m−1} = ε, then for every t ∈ Z/m: d → d + tδ_p − tδ_{p+m} on [α,β].

*Proof.* As 2 generates Z/m and the hypothesis is preserved, it suffices to treat t = 2. *ε = 2:* M1 at p gives d_p += 2 and changes d_{p+k}, d_{p+k+1} from 2 to 1. Now d_{p+k+1} = 1 and d_{p+k+2} = … = d_{p+2k} = 2, so M2 at p+k is possible; it changes d_{p+k}, d_{p+k+1} back to 2 and d_{p+2k+1} = d_{p+m} by −2. *ε = 0:* M3 at p+k is possible since d_{p+k+1} = … = d_{p+2k} = 0; it changes d_{p+k}, d_{p+k+1} from 0 to 1 and d_{p+m} by −2. Then M4 at p is possible; it gives d_p += 2 and changes d_{p+k}, d_{p+k+1} back to 0. ∎

(In the case ε = 0 with d_{p+1..p+m−1} = 0, a value e at p+m can be moved to p if d_p = 0, and conversely: "a charge jumps by m over zeros".)

## 6. The group behind the moves

Let F be the free product of the cyclic groups ⟨g_c | g_c^m = 1⟩, c ∈ Z/m. For p ∈ Z let g_p := g_{p mod m}. For a configuration d on [0,ℓ) := [0,ℓ−1] put

ev(d) = g_0^{d_0} g_1^{d_1} ⋯ g_{ℓ−1}^{d_{ℓ−1}} ∈ F.

Extending d by zeros to the right does not change ev(d). For f, f' ∈ F write f ⇒ f' if there are ℓ and configurations d, d' on [0,ℓ) with ev(d) = f, ev(d') = f' and d → d' on [0,ℓ).

**Lemma 3.** If d, d' are configurations on [0,ℓ) with ev(d) = ev(d'), then, after extension by zeros, d → d' on [0,ℓ') for all sufficiently large ℓ'.

*Proof.* Let ω = (c_1,a_1)…(c_n,a_n) be a finite word with c_i ∈ Z/m and a_i ∈ (Z/m)∖{0}. For an integer b ≥ 0 let σ_b(ω) be the configuration with the value a_i at the unique position P_i ∈ (b+2(i−1)m, b+2(i−1)m+m] with P_i ≡ c_i (mod m), 1 ≤ i ≤ n, and zero elsewhere. Note P_{i+1}−P_i > m.

(i) Let d be a configuration on [0,ℓ), let x_1 < … < x_n be the positions of its nonzero entries and ω its word (the residues of the positions and the values, from left to right). For every b ≥ ℓ, d can be transformed into σ_b(ω) by block moves with ε = 0: first the last entry jumps from x_n in steps of m to P_n > x_n (all positions to the right of x_n are zero); then the entry at x_{n−1} jumps in steps of m to P_{n−1}. Whenever it jumps from x to x+m ≤ P_{n−1} < P_n, the positions strictly between are zero, and so is x+m. Continue with x_{n−2}, etc.

(ii) If c_i = c_{i+1} for some i, then P_{i+1} = P_i+2m in σ_b(ω). Let the entry at P_i jump to P_i+m, and then apply Lemma 2 (ε = 0) at p = P_i+m with t = −a_i: the value at P_{i+1} becomes a_i+a_{i+1} and the value at P_i+m becomes 0. The word of the new configuration has fewer letters and the same value in F. Repeating (i) and (ii) we arrive at σ_b(ω') with ω' reduced (c_i ≠ c_{i+1} for all i); here b can be any sufficiently large integer.

By the normal form theorem for free products, ω' is determined by ev(d). So d and d' can both be transformed into the same σ_b(ω') by block moves with ε = 0. A block move (p,t) with ε = 0 is undone by the block move (p,−t), since the positions between p and p+m stay zero. Hence d → σ_b(ω') → d'. ∎

**Lemma 4.** ⇒ is reflexive and transitive, and f ⇒ f' implies ufv ⇒ uf'v for all u, v ∈ F.

*Proof.* Every element of F is ev of some configuration. Transitivity: if d → d', e → e' and ev(d') = ev(e), then d' → e on a long interval by Lemma 3, so d → e'. Multiplication: choose configurations for u, for the pair d → d', and for v on intervals whose lengths are multiples of m, and put them side by side. ∎

**The basic relations.** Apply one move to the configuration that has exactly the values required in the interior positions p+1, …, p+k and zero elsewhere. For every p ∈ Z/m this gives (for k = 1 empty products are 1)

(1)  g_{p+1}² g_{p+2}² ⋯ g_{p+k}²  ⇒  g_p² · g_{p+1}² ⋯ g_{p+k−1}² · g_{p+k} · g_{p+k+1}^{−1}        [M1]
(2)  g_{p+1} g_{p+2}² ⋯ g_{p+k}²  ⇒  g_p · g_{p+1}² g_{p+2}² ⋯ g_{p+k}² · g_{p+k+1}^{−2}           [M2]
(3)  1  ⇒  g_p g_{p+1} g_{p+k+1}^{−2}                                                        [M3]
(4)  g_{p+k}  ⇒  g_p² g_{p+k+1}^{−1}                                                       [M4]

(for (3), (4) all other required values are 0). A single move in an arbitrary configuration, with arbitrary values x at p and y at p+k+1, is of the form u g_p^x·(left side)·g_{p+k+1}^y v ⇒ u g_p^x·(right side)·g_{p+k+1}^y v; so every relation f ⇒ f' is obtained from (1)–(4) by Lemma 4.

**Lemma 5.** The relations (1)–(4) also hold with ⇐. Hence ⇒ is an equivalence relation, and there is a normal subgroup N of F such that f ⇒ f' if and only if f^{−1}f' ∈ N.

*Proof.* *(3) and (4).* Multiply (4) from the right by g_{p+k+1} g_p^{−2}: g_{p+k} g_{p+k+1} g_p^{−2} ⇒ 1. Since p ≡ (p+k)+k+1 (mod m), this is the reverse of (3) for the index p+k. Multiply (3) for the index p+k, that is 1 ⇒ g_{p+k} g_{p+k+1} g_p^{−2}, from the right by g_p² g_{p+k+1}^{−1}: g_p² g_{p+k+1}^{−1} ⇒ g_{p+k}, the reverse of (4).
*(1) and (2).* Let D_0 be the configuration with the value 2 at p+1, …, p+m−1 and zero elsewhere (on a long interval, p > 0). By the proof of Lemma 2, M1 at p leads to a configuration D_1 and then M2 at p+k leads to D_2 = D_0+2δ_p−2δ_{p+m}. By Lemma 2 (ε = 2, t = −2), D_2 → D_0. So D_1 → D_2 → D_0 and D_2 → D_0 → D_1. With A' := g_p² g_{p+1}² ⋯ g_{p+k−1}² g_{p+k} and E := g_{p+k+1}² ⋯ g_{p+2k}² we have

ev(D_0) = (g_{p+1}² ⋯ g_{p+k}²)·E,  ev(D_1) = A'·g_{p+k+1} g_{p+k+2}² ⋯ g_{p+2k}² = A' g_{p+k+1}^{−1}·E.

Now D_1 → D_0, and multiplication by E^{−1} from the right give the reverse of (1). Next, ev(D_1) = A'·(left side of (2) for the index p+k), and ev(D_2) = g_p² g_{p+1}² ⋯ g_{p+2k}² g_{p+m}^{−2} = A'·(g_{p+k} g_{p+k+1}² ⋯ g_{p+2k}² g_{p+2k+1}^{−2}) = A'·(right side of (2) for the index p+k). Now D_2 → D_1, and multiplication by A'^{−1} from the left give the reverse of (2).
So ⇒ is symmetric. An equivalence relation on a group that is compatible with left and right multiplication is congruence modulo a normal subgroup. ∎

Let G = F/N, and denote the images of g_c again by g_c. In G the relations (1)–(4) are equalities.

**Lemma 6.** G is abelian. If a_1+…+a_n = 0 and a_1c_1+…+a_nc_n = 0 in Z/m, then g_{c_1}^{a_1} ⋯ g_{c_n}^{a_n} = 1 in G.

*Proof.* *New indices.* For j ∈ Z/m let x_j := g_{(k+1)j}. As 2(k+1) = 1 in Z/m, g_c = x_{2c} and g_{c+k+1} = x_{2c+1}. Relation (3) reads g_c g_{c+1} = g_{c+k+1}², that is (with j = 2c, which runs through Z/m)

(6.1)  x_j x_{j+2} = x_{j+1}²  for all j ∈ Z/m.

*Relation (1).* Put a = 2p. Then g_p = x_a, g_{p+i} = x_{a+2i}, g_{p+k} = x_{a+2k} = x_{a−1}, g_{p+k+1} = x_{a+1}. With Q := x_{a+2}² x_{a+4}² ⋯ x_{a+2k−2}² (k−1 factors), (1) is Q x_{a−1}² = x_a² Q x_{a−1} x_{a+1}^{−1}. Multiply by x_{a+1} from the right and use x_{a−1}x_{a+1} = x_a²: (Q x_{a−1}) x_a² = x_a² (Q x_{a−1}).
*Relation (2).* With T := x_{a+4}² x_{a+6}² ⋯ x_{a+2k}² (k−1 factors), (2) is x_{a+2}T = x_a x_{a+2}² T x_{a+1}^{−2}, so x_{a+2}T x_{a+1}² = (x_a x_{a+2}) x_{a+2}T = x_{a+1}² x_{a+2}T. Replace a by a−1: x_a² commutes with x_{a+1}T', where T' := x_{a+3}² x_{a+5}² ⋯ x_{a+2k−1}² (k−1 factors).
Since x_a = (x_a²)^{k+1} (because x_a^m = 1 and 2(k+1) = m+1), we have for every a ∈ Z/m:

(6.2)  x_a commutes with Q x_{a−1} and with x_{a+1} T'.

*A product formula.* For r ≥ 1 and all j,

(6.3)  x_{j+1} x_{j+2} ⋯ x_{j+r} · x_{j+r} = x_j · x_{j+2} x_{j+3} ⋯ x_{j+r+1}.

For r = 1 this is (6.1). If it holds for r−1, then x_{j+1}⋯x_{j+r−1}·x_{j+r}² = (x_{j+1}⋯x_{j+r−1}·x_{j+r−1})·x_{j+r+1} = x_j·x_{j+2}⋯x_{j+r}·x_{j+r+1}. Next, for n ≥ 0 and all b,

(6.4)  x_{b+2}² x_{b+4}² ⋯ x_{b+2n}² = (x_{b+1} x_{b+2} ⋯ x_{b+n}) · (x_{b+n+2} x_{b+n+3} ⋯ x_{b+2n+1}).

For n = 0 both sides are 1 and for n = 1 this is (6.1). Let it hold for some n ≥ 1 and multiply by x_{b+2n+2}² = x_{b+2n+1}x_{b+2n+3} from the right. By (6.3) with j = b+n+1 and r = n, (x_{b+n+2}⋯x_{b+2n+1})·x_{b+2n+1} = x_{b+n+1}·x_{b+n+3}⋯x_{b+2n+2}. So the product is (x_{b+1}⋯x_{b+n}x_{b+n+1})·(x_{b+n+3}⋯x_{b+2n+2}x_{b+2n+3}), which is (6.4) for n+1.

*Conclusion.* Put U := x_{a+1} x_{a+2} ⋯ x_{a+k−1} and V := x_{a+k+2} x_{a+k+3} ⋯ x_{a+2k} (k−1 factors each). By (6.4) with b = a, n = k−1 and x_{a−1} = x_{a+2k}: Q x_{a−1} = U · (x_{a+k+1} ⋯ x_{a+2k−1}) x_{a+2k} = U x_{a+k+1} V. By (6.4) with b = a+1, n = k−1: x_{a+1}T' = x_{a+1}(x_{a+2} ⋯ x_{a+k})(x_{a+k+2} ⋯ x_{a+2k}) = U x_{a+k} V. By (6.2), x_a commutes with

(U x_{a+k+1} V)(U x_{a+k} V)^{−1} = U · x_{a+k+1} x_{a+k}^{−1} · U^{−1}.

Let y_j := x_j^{−1} x_{j+1}. By (6.1), x_{j+2} = x_j^{−1}x_{j+1}² = y_j x_{j+1}, so y_j = x_{j+2}x_{j+1}^{−1}. Therefore y_{j+1} = x_{j+1}^{−1}x_{j+2} = x_{j+1}^{−1} y_j x_{j+1}, i.e. y_j = x_{j+1} y_{j+1} x_{j+1}^{−1}. Iterating for j = a, a+1, …, a+k−2 we get y_a = U y_{a+k−1} U^{−1} = U x_{a+k+1}x_{a+k}^{−1} U^{−1}. So x_a commutes with y_a = x_a^{−1}x_{a+1}, and hence with x_{a+1}. This holds for every a. By (6.1), x_{j+2} = x_j^{−1}x_{j+1}², so G is generated by the commuting elements x_0 and x_1. Thus G is abelian.

In the abelian group G, (6.1) gives x_{j+2}x_{j+1}^{−1} = x_{j+1}x_j^{−1}; this element y does not depend on j, y^m = x_1^m x_0^{−m} = 1, and x_j = x_0 y^j. So g_c = x_{2c} = x_0 y^{2c}, and ∏ g_{c_i}^{a_i} = x_0^{Σa_i} y^{2Σa_ic_i} = 1 if both sums vanish in Z/m. ∎

(For k = 1 the products Q, T, T', U, V are empty and the argument reads: x_a commutes with x_{a−1} = x_{a+2} and with x_{a+1}.)

**Corollary 7 (a finite window).** There is ℓ_0 ≥ 2m, depending only on m, with the following properties on the interval [0,ℓ_0]; values that are not mentioned are zero.
(i) For all a, b, e ∈ Z/m and every position x ∈ [2,m+1]: the configuration with the values a at 0, b at 1, e at x can be transformed into the configuration with the values a+e−xe at 0 and b+xe at 1.
(ii) For all c ∈ Z/m and every position x ∈ [2,m+1]: the configuration with the values xc at 0 and −xc at 1 can be transformed into the configuration with the value c at 0 and −c at x.

*Proof.* In each case both configurations have the same Σd_p and Σp·d_p in Z/m. In (i): a+b+e and b+xe. In (ii): 0 and −xc. If f, f' are their values under ev, then f^{−1}f' is a product of powers of the g_c with vanishing total exponent and vanishing Σ(exponent·index). By Lemma 6 it lies in N, so f ⇒ f' by Lemma 5. Hence there are configurations d → d' with ev(d) = f, ev(d') = f', and Lemma 3 connects the first given configuration with d and d' with the second one, on [0,ℓ'] for some ℓ'. There are finitely many cases; take the largest ℓ'. ∎

## 7. Proof of Theorem A

Let ℓ_0 be as in Corollary 7 and put R_0 := mℓ_0+1. Let R ≥ R_0 and let c ∈ Z/m with Rc = R². The initial state (1,3,…,2R−1) corresponds to the configuration on [0,R] with d_0 = 1, d_1 = … = d_{R−1} = 2, d_R = 1−2R.

**Step 1: a long run of zeros.** *We can reach a configuration with d_1 = … = d_{ℓ_0} = 0.* Let n := ⌊(R−1)/m⌋ ≥ ℓ_0. For 1 ≤ s ≤ ℓ_0 put n_s := n−s+1 ≥ 1 and q_s := s+n_s m. Then q_1 = 1+nm ≤ R and q_{s−1}−q_s = m−1 > 0. Claim: after stage s we have d_1 = … = d_s = 0 and d_p = 2 for s < p < q_s. Before stage 1 we have d_p = 2 for 1 ≤ p < q_1, since q_1 ≤ R. Before stage s ≥ 2 we have d_p = 2 for s ≤ p < q_{s−1}, in particular for s ≤ p < q_s. *Stage s:* for i = 0, 1, …, n_s−1 (in this order) apply Lemma 2 with ε = 2, p = s+im, t = −2. This is possible: s+(i+1)m ≤ q_s ≤ R, and the positions strictly between s+im and s+(i+1)m have the value 2 and have not been changed in this stage. The effect of stage s is: d_s changes from 2 to 0; each d_{s+im}, 1 ≤ i ≤ n_s−1, changes from 2 to 4 and back to 2; d_{q_s} increases by 2. This proves the claim. For s = ℓ_0 we get Step 1.

**Step 2: sweeping.** *For every q with ℓ_0 ≤ q ≤ R we can reach a configuration with d_p = 0 for 2 ≤ p ≤ q.* For q = ℓ_0 this is Step 1. Suppose it holds for some q < R and let e = d_{q+1}. If e = 0, there is nothing to do. Otherwise let this value jump to the left in steps of m: as long as its position x satisfies x ≥ m+2, the positions x−m+1, …, x−1 and x−m ≥ 2 have the value 0, and Lemma 2 (ε = 0, base point x−m, t = e) moves the value e from x to x−m. At the end x ∈ [2,m+1], and all other values at positions in [2,q+1] are zero. As ℓ_0 ≤ q, we can apply Corollary 7 (i) on [0,ℓ_0]; it makes the value at x zero and changes only d_0 and d_1 in addition. So the claim holds for q+1.

**Step 3: the end.** For q = R we have a configuration on [0,R] with the values a at 0, b at 1 and zero elsewhere. Moves preserve Σd_p = 0 and Σp·d_p, which by (5.1) is −Σ_j(2j−1) = −R² = −Rc. So a = −b and b = −Rc. Let x ∈ [2,m+1] be the position with x ≡ R (mod m). Then a = xc and b = −xc, and Corollary 7 (ii) transforms the configuration into the one with c at 0 and −c at x. As R ≥ ℓ_0 ≥ m+1 ≥ x and R ≡ x (mod m), the value −c can jump to the right in steps of m to the position R (Lemma 2, ε = 0). The result, d_0 = c, d_R = −c and zero elsewhere, is the configuration of the constant vector (c,…,c). ∎

This completes the proofs of Theorem A, Theorems 1–3 and Corollary 4.

## 8. Checks

* `code_A/verify_tilings.py` (integer arithmetic): certificates (lists of moves) for m = 3 (3 rows, 2 moves), m = 5 (10 rows, 56 moves), m = 7 (21 rows, 812 moves). Each is checked move by move, lifted as in Lemma 1, repeated in blocks as in the proof of Theorem 1, assembled to T_{3q} as in the proof of Theorem 2, and the result is checked cell by cell: T_9 (27 tiles), T_180 (6480 tiles), T_1071 (163863 straight heptiamonds). Each tile is tested to be a straight polyiamond. The certificates were found by a search (`code_A/search_certificate.cpp`), not by the constructive proof.
* `code_A/group_order_check.py`: coset enumeration for the group with generators g_c and the relations g_c^m = 1, (1)–(4) gives the order m² for m = 3, 5, 7, 9, in agreement with Lemma 6 (the map g_c ↦ (1,c) ∈ (Z/m)² satisfies all relations, so the order is at least m²).
* Consistency with known explicit examples: the straight pentiamond tiles D(15,7) (15·29 divisible by 5) and all T_N with 5 | N ≥ 30; the straight heptiamond tiles D(21,203), D(35,128) (35·291 is divisible by 7) and T_N for all 7 | N ≥ 252 (sources in Section 10). Exhaustive search for m = 5: for 2 ≤ R ≤ 7 rows no constant vector is reachable; for R = 8 exactly the constant 3 is reachable, and 8·3 ≡ 8² (mod 5), as it must be; for R = 10 all five constants are reachable, as in Theorem A.
* Failure where it must fail: for small R the game can be stuck (m = 7, 4 ≤ R ≤ 14: by exhaustive search no constant vector is reachable), so some largeness condition on R is needed. The proof uses R ≥ mℓ_0+1.

## 9. Match with the sheet

Verbatim question: "For which integer n is it possible to divide an equilateral triangle into n congruent polygons (not necessarily connected)?"

* **Answered:** the question up to square factors. For every n there is a multiple n·j² ∈ S, and even n·j² ∈ S for all large j. So the square class of n never excludes n, no matter which n. The pieces are even connected, convex and have at most four sides. This is different from the situation for congruent *triangles*: there the square classes that occur are the "tiling numbers", which are governed by the rank of elliptic curves, and no prime N > 3 is possible for a tiling of the equilateral triangle into N congruent triangles (Beeson).
* **Consequences for the sheet:** S contains almost all members of each family {n j² : j ≥ 1}; before, this was documented only for the square classes of 1, 2, 3, 5, 6, 7, 10, 14, 15, 30 (and for single multiples in the classes from Laczkovich's theorem). In particular the classes of 11, 13, 17, 19, 22, 23, … are attained by explicit types of pieces.
* **Open:** the set S itself; whether 7, 11, 13, 14, 17, 19 ∈ S; explicit values of k_0(n). No impossibility result for general polygons is known.
* Lead 4 of the second sweep asked for a readable proof of the solvability of the row game for some R divisible by m. Theorem A proves it for all large R and all constants that are not excluded by the sum of the entries.

## 10. Literature and novelty

Searches (21 December 2026): arXiv (all fields: polyiamond, polyiamonds; equilateral triangle with trapezoid and tile; author search Chow with tiling), web search for "Reid conjecture straight polyiamond triangle", the pages of G. Sicherman and P. Kagey, MathOverflow 267095, the preprint of Z. He.

* T. Chow, MathOverflow 267095 (answer of 20 April 2017, edited 2023), reports from a talk of M. Reid (Duluth, July 2007): the straight pentiamond tiles T_N for 5 | N ≥ 30, and "Reid conjectures that every such tile tiles all sufficiently large equilateral triangles whose area is a multiple of the area of the tile, as well as all sufficiently large scaled copies of itself." **Theorems 2 and 3 are exactly this conjecture.** It is also Problem 78 of P. Kagey's list (Question and Related Question 4 for large trapezoids).
* G. Sicherman, *Tiling a Triangle with a Polyiamond* (web page, revised 17 December 2026) reports: "In 2026, Timothy Chow used an artificial intelligence to prove that every straight polyiamond with an odd number of cells can tile a triangle." No manuscript was found, so the claim cannot be compared. It concerns the existence of *some* triangle for each odd m. The proof above is independent of it.
* Explicit tilings: T. Sirgedas 2021 (D(21,203) for m = 7), C. Schwenke and J. Schwenke 2026 (D(35,128)), C. Cain 2026 (all T_N, 7 | N ≥ 252), see Sicherman's page.
* Z. He, *Odd trapezoid tiles: triangular counts and entropy, hexagon tests, and fixed-height thresholds*, 12 December 2026, DOI 10.5281/zenodo.25121319 (unrefereed): counting of tilings under the assumption that one exists; for a fixed height a least tileable base length or none in each residue class. No existence theorem for general m.
* Method: the group F/N is a relative of the tile homotopy group (J. H. Conway, J. C. Lagarias, *Tiling with polyominoes and combinatorial group theory*, J. Combin. Theory Ser. A 53 (1990), 183–208; M. Reid, *Tile homotopy groups*, Enseign. Math. (2) 49 (2003), 123–155). Usually such groups give obstructions; here "enough room" makes them sufficient. The strip-by-strip bookkeeping modulo m was proposed in lead 4 of the project's second sweep.

**Verdict:** Theorem 1, Theorem 2 (all large sides), Theorem 3 and Corollary 4: NEW AS FAR AS WE CAN TELL. The weaker statement "every odd straight polyiamond tiles some triangle" is claimed elsewhere (2026, no manuscript available); credit for the conjecture: M. Reid.

## 11. Where an auditor should attack

1. The five tile shapes and the rules (F2), including the parities (Section 3); the bijection with difference configurations at the two ends p = 0 and p+k+1 = R (Section 5).
2. Lemma 5: reversibility of (1), (2); the indices in ev(D_1), ev(D_2).
3. Lemma 6: the index bookkeeping modulo m = 2k+1, in particular x_{a+2k} = x_{a−1} and formula (6.4); the case k = 1.
4. Corollary 7: ℓ_0 depends on m only; it is used in Step 2 at most R times, always on the same window [0,ℓ_0] at the left end.
5. The proof of Theorem 1: the constants C(R',c) are needed only for finitely many pairs, so L_0 does not depend on R.

## 12. Proposed sheet text (LaTeX)

```latex
\textbf{Every square class is attained.} Let $m\ge3$ be odd and let $P_m$ be the straight polyiamond with $m$ cells (the trapezoid
with parallel sides $\frac{m+1}2,\frac{m-1}2$ and legs $1$). There is $N_0(m)$ such that for $N\ge N_0(m)$ the equilateral triangle of
side $N$ can be tiled by copies of $P_m$ if and only if $m\mid N^2$; the same holds for all large trapezoids with angles
$60^\circ,60^\circ,120^\circ,120^\circ$ and integer sides (condition: the area is divisible by $m$), in particular for all large scaled
copies of $P_m$. This is a conjecture of M.~Reid (2007, reported in \cite{MO}). \emph{Consequently, for every $n\ge1$ one has
$nj^2\in S$ for all sufficiently large $j$}, with convex pieces with at most four sides: take $N=uj2^f$ for $n=2^{2f}u$ or
$n=2^{2f+1}u$, $u$ odd, and halve the trapezoids in the second case.

\emph{Proof in brief.} Fill a strip of $R$ rows from left to right. Horizontal tiles change the length of a row by $m$, so only the
lengths modulo $m$ matter; a tilted tile changes $k+1$ consecutive lengths, $m=2k+1$. For the differences of consecutive lengths the
moves are local rules, in which a run of $m-1$ equal differences $0$ (or $2$) acts as a catalyst that moves charges by $m$ places. So,
given a long run of zeros, exactly those configurations can be transformed into each other that have the same value in the group
generated by $g_c$ ($c\in\mathbb Z/m$) with $g_c^m=1$ and the relations given by the four tilted tiles. This group is abelian (a short
computation), so the only invariants are the two obvious ones, and the constant vector can be reached from $(1,3,\dots,2R-1)$ for all
large $R$. A long run of zeros is created with the tiles of one direction only.

\emph{Open:} the set $S$ itself, in particular whether $7\in S$; explicit bounds for $N_0(m)$.
```

## Errata after the audit (22 December 2026, 00:36 PT)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found no mathematical error. The following additions concern the literature and the wording; the text above is otherwise unchanged.

1. **Reptiles (Sections 9, 10).** J. Heo and M. Laczkovich (*Reptile trapezoids*, Beitr. Algebra Geom. 66 (2025), 871–889) write in the abstract: "it is not known, e.g. if there are infinitely many nonsimilar reptile trapezoids other than the parallelograms". Theorem 3 answers this: every P_m with m ≥ 3 odd is a reptile. It also disproves Conjecture 3.8 of the preprint version (J. Heo, arXiv:2404.01411v2) for every m ≥ 5. If P_m tiles one triangle, then it is a reptile (audit, end of Section 5); so the result reported for 2026 would give the same answer.
2. **M. Reid's proven cases (Section 10)**, as reported on MathOverflow 267095: P_5 tiles T_N for all N ≥ 30 divisible by 5, and λP_5 for λ ≥ 2 exactly if λ ≥ 11. Unpublished.
3. **Earlier use of the row model (Section 10).** T. Sirgedas (Mathematics Stack Exchange, question 2215781, 2021) used the number of covered cells in each row modulo 7 as the state of a computer search for m = 7, and found that a tiled trapezoid needs at least 15 rows. The moves on differences, the group of Section 6 and the proof for all m were not found in the literature.
4. **Lemma 6 has a shorter proof** (audit, Section 3): by (6.1), Q·x_{a−1} = x_{a+2}·T′, so x_a commutes with (x_{a+2}T′)(x_{a+1}T′)^{−1} = x_{a+2}x_{a+1}^{−1} = x_a^{−1}x_{a+1}. Formulas (6.3) and (6.4) are not needed. The sheet uses this proof.
5. **Section 12 (sheet text)** is replaced by the wording accepted in Section 8 of the audit.
