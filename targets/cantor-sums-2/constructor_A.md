Curated by Paata Ivanisvili

# Sums of two central Cantor sets: a named pair below the thickness line, and the pair (1/3, 1/4) (problem N190)

Constructor A. Monday 21 December 2026; computations from 22:07 PT on, last revision of the text 22:55 PT.

**Status: PROVED** (to be audited). Theorem 1 is computer-assisted: the finite check was done in exact rational arithmetic and, by a second program with its own search, in integer interval arithmetic with outward rounding. Theorem 2 is proved without a computer; the published theorem on which it rests is proved here again, so nothing is used as a black box. Nothing is claimed about Leb(C_{1/3}+C_{1/4}), and nothing about pairs other than those named.

---

## 1. Claims

> **Setting.** For 0 < a < 1/2 let C_a = {(1−a)Σ_{j≥0}ω_ja^j : ω_j ∈ {0,1}} ⊂ [0,1], d_a = dim_HC_a = log 2/log(1/a), τ(a) = a/(1−2a) (thickness). C_a+λC_b = {x+λy : x ∈ C_a, y ∈ C_b}; Leb = Lebesgue measure.
>
> **Theorem 1.** Let a = 0.2826 = 1413/5000 and b = 0.3755 = 751/2000. Then
> (i) d_a+d_b > 1, log b/log a is irrational, and τ(a)τ(b) < 1;
> (ii) C_a+C_b ⊃ [0.7, 1.3] (in fact ⊃ [0.68, 1.32]);
> (iii) for every real λ ≠ 0 the set C_a+λC_b contains a nondegenerate interval; in particular Leb(C_a+λC_b) > 0.
>
> **Theorem 2.** The set Z = {λ ∈ ℝ∖{0} : Leb(C_{1/3}+λC_{1/4}) = 0} is a G_δ set and dense in ℝ. In particular Z∩(0,∞) is uncountable, and the same holds for the set of λ > 0 with Leb(C_{1/4}+λC_{1/3}) = 0, although d_{1/3}+d_{1/4} > 1 and log 3/log 4 is irrational.

**Claim ledger**

| Item | Content | Tag |
|---|---|---|
| Lemma 1 | returns to a set L imply t ∈ C_a−sC_b | [proved] |
| Lemma 2 | words act affinely, it suffices to check four corners | [proved] |
| Proposition 3 | the set L of 3 275 104 cells has the return property | [proved], by a finite computation in exact arithmetic (`code_A/verify_words.py`), independently by `code_A/verify_independent.cpp` |
| Theorem 1 | | [proved], using Proposition 3 |
| Lemma 4 | the lower density of {Σε_k3^k}+{Σε_k4^k} is 0 (published theorem, proof repeated) | [proved] |
| Theorem 2 | | [proved] |
| `code_A/direct_test.py` | level intervals of C_a+C_b cover [0.68,1.32]; densities | [numerical], not used |
| other pairs | a set L for a pair of Pisot numbers 1/a, 1/b with τ(a)τ(b) < 1 | [failed], see Section 7, item 7 |

---

## 2. Return property (Theorem 1)

Fix 0 < a, b < 1/2. C_a is the attractor of f_0(x) = ax, f_1(x) = ax+1−a, and C_b of g_0(y) = by, g_1(y) = by+1−b. Both contain 0.

For s > 0 and t ∈ ℝ: t ∈ C_a−sC_b if and only if C_a meets sC_b+t. We consider pairs (s,t) and the four **moves**
  M_0(s,t) = (s/a, t/a), M_1(s,t) = (s/a, (t−1+a)/a), M_2(s,t) = (bs, t), M_3(s,t) = (bs, t+(1−b)s).
(M_0, M_1: C_a is replaced by one of its two halves f_0(C_a), f_1(C_a), and the picture is rescaled by the inverse map. M_2, M_3: C_b is replaced by one of its halves.) A **word** is a finite sequence of moves, applied from left to right.

**Lemma 1.** *Let 0 < s_min < s_max and let L ⊂ {(s,t) : s_min ≤ s ≤ s_max, −s ≤ t ≤ 1} be a set such that for every point of L there is a nonempty word that maps it into L. Then t ∈ C_a−sC_b for every (s,t) ∈ L.*

**Proof.** Let (s_0,t_0) ∈ L. Applying the hypothesis again and again we get an infinite sequence of moves; let (s_k,t_k) be the result of the first k of them. (s_k,t_k) ∈ L for infinitely many k ("return times"). Let m(k), n(k) be the numbers of moves among the first k that belong to {M_0,M_1}, {M_2,M_3}, respectively; m(k)+n(k) = k and s_k = s_0a^{−m(k)}b^{n(k)}.

*There are F_k, a composition of m(k) of the maps f_0, f_1, and G_k, a composition of n(k) of the maps g_0, g_1, with*
  s_0G_k(y)+t_0 = F_k(s_ky+t_k) for all y ∈ ℝ. (2.1)
For k = 0 take the identity maps. If (2.1) holds for k, let the next move be M_0: then f_0(s_{k+1}y+t_{k+1}) = s_ky+t_k, so F_{k+1} = F_k∘f_0, G_{k+1} = G_k do it. For M_1: f_1(s_{k+1}y+t_{k+1}) = a(s_ky+t_k−1+a)/a+1−a = s_ky+t_k, so F_{k+1} = F_k∘f_1, G_{k+1} = G_k. For M_2: s_0G_k(g_0(y))+t_0 = F_k(s_kby+t_k), so G_{k+1} = G_k∘g_0, F_{k+1} = F_k. For M_3: s_0G_k(g_1(y))+t_0 = F_k(s_k(by+1−b)+t_k) = F_k(s_{k+1}y+t_{k+1}), so G_{k+1} = G_k∘g_1, F_{k+1} = F_k.

At a return time −s_k ≤ t_k ≤ 1, so [t_k,t_k+s_k] meets [0,1]: there is y_k ∈ [0,1] with z_k = s_ky_k+t_k ∈ [0,1]. By (2.1), s_0G_k(y_k)+t_0 = F_k(z_k). F_k contracts by a^{m(k)} and G_k by b^{n(k)}. Therefore
  |F_k(0)−s_0G_k(0)−t_0| ≤ a^{m(k)}+s_0b^{n(k)}. (2.2)
Here F_k(0) ∈ C_a and G_k(0) ∈ C_b. Along the return times m(k) → ∞ and n(k) → ∞: if m(k) stayed bounded along a subsequence, then n(k) → ∞ and s_k → 0 along it, contradicting s_k ≥ s_min; if n(k) stayed bounded, then s_k → ∞, contradicting s_k ≤ s_max. So by (2.2) t_0 is a limit of points of C_a−s_0C_b, which is compact. ∎

**Coordinates and boxes.** For s > 0 put x = (t+s)/(1+s), i.e. t = x(1+s)−s. Then −s ≤ t ≤ 1 if and only if 0 ≤ x ≤ 1. For 0 < s_1 < s_2 and x_1 < x_2 let
  Q[s_1,s_2;x_1,x_2] = {(s,t) : s_1 ≤ s ≤ s_2, x_1 ≤ x ≤ x_2}. We call these sets boxes.

**Lemma 2.** *(a) In the (s,t)-plane the box Q[s_1,s_2;x_1,x_2] is the convex hull of its four corners (s_i, x_j(1+s_i)−s_i). (b) A word acts as an affine map (s,t) ↦ (cs, αt+βs+δ) with c, α > 0. It maps a box Q into a box Q′ if and only if it maps the four corners of Q into Q′.*

**Proof.** (a) x ≥ x_1 means t ≥ x_1(1+s)−s, and x ≤ x_2 means t ≤ x_2(1+s)−s. So the box is bounded by two vertical lines and by two lines which do not cross for s > −1: it is a trapezoid. (b) Each move is affine of this form, hence so is each word. The image of Q is the convex hull of the images of the corners, and Q′ is convex. ∎

---

## 3. The certificate (Theorem 1)

**The set L.** Let a = 1413/5000, b = 751/2000, N_s = 5120, N_x = 640. Let S_0 < S_1 < … < S_{N_s} be the numbers in the second line of the file `code_A/certificate.txt.xz` divided by 10⁶ (S_0 = 0.4186, S_{5120} = 4.1255; they are the numbers S_0(S_{5120}/S_0)^{i/5120} rounded to six decimals), and X_j = 0.34+0.32j/640 (0 ≤ j ≤ 640). The **cells** are the boxes Q[S_i,S_{i+1};X_j,X_{j+1}], 0 ≤ i < 5120, 0 ≤ j < 640. The file lists 1696 **deleted cells** (0.052 %). L is the union of the other 3 275 104 cells (closed sets).

**Proposition 3.** *(a) Every cell of L is a union of finitely many closed boxes, and for each of these boxes there is a nonempty word that maps it into L. (b) For every i there is a cell of L with s-range [S_i,S_{i+1}]. (c) {(s,t) : s = 1, 0.34 ≤ x ≤ 0.66} ⊂ L.*

**Proof (computation).** The rest of the file describes, for each of the 160×20 blocks of 32×32 cells, a tree of boxes: a box is divided into four boxes (along grid lines if it consists of more than one cell, at the arithmetic means of its s- and x-range if it lies in one cell) until a word is given for it, or until all its cells are deleted. The program `verify_words.py` reads this file and checks, with integers and rational numbers only, for each of the 28 900 boxes with a word w:
 – w is not empty; the affine map of w is computed exactly (rational c, α, β, δ);
 – the images of the four corners are computed; with their exact smallest and largest s- and x-coordinates it determines i_1 < i_2, j_1 < j_2 with S_{i_1} ≤ s ≤ S_{i_2}, X_{j_1} ≤ x ≤ X_{j_2} for the four images, and checks that all cells (i,j), i_1 ≤ i < i_2, j_1 ≤ j < j_2, belong to L. By Lemma 2, w maps the box into the union of these cells, which is a box.
It also checks that the boxes with words and the deleted cells exhaust all cells, and it checks (b) and (c) (the row with S_i ≤ 1 ≤ S_{i+1} is i = 1948; none of its cells is deleted). Output: `verify_words.out`; longest word: 17 moves; a cell is subdivided at most 5 times; every row contains at least 616 cells of L. ∎

*Second proof of Proposition 3.* `verify_independent.cpp` reads only the numbers S_i and the list of deleted cells, not the words. It searches words and subdivisions of its own (29 332 boxes, words of length at most 16) and works in the coordinates (s,x) with the formulas
  M_0: x ↦ Ax; M_1: 1−x ↦ A(1−x), A = (1+s)/(a+s); M_2: 1−x ↦ B(1−x); M_3: x ↦ Bx, B = (1+s)/(1+bs); (3.1)
A is decreasing and B increasing in s. All numbers are intervals whose end points are integer multiples of 2^{−52}, all operations are rounded outwards (128-bit integers). The run proves (a)–(c) again. (Formulas (3.1): with x = (t+s)/(1+s), 1−x = (1−t)/(1+s): after M_0, (t/a+s/a)/(1+s/a) = (t+s)/(a+s); after M_1, 1−t is divided by a, so 1−x becomes (1−t)/(a+s); after M_2, 1−x becomes (1−t)/(1+bs); after M_3, t+(1−b)s+bs = t+s, so x becomes (t+s)/(1+bs).)

*Negative controls.* If the list of deleted cells is emptied, both programs fail; if one digit of a word is changed, `verify_words.py` fails; if the pair is replaced by (1/4,1/3), `verify_independent.cpp` fails. The words were found by `search_words.cpp` (floating point; not part of the proof).

---

## 4. Proof of Theorem 1

**(i)** a > 1/4 and b > 1/4, so d_a, d_b > 1/2. If log b/log a were rational, then a^m = b^n for some integers m, n ≥ 1, because both logarithms are negative. 751 is a prime number; it divides neither 1413 = 3²·157 nor 5000 nor 2000. So the exponent of 751 is 0 in a^m and n ≥ 1 in b^n, a contradiction. Finally τ(a)τ(b) = ab/((1−2a)(1−2b)) = 353721/360884 = 0.98015… < 1.

**(ii)** By Proposition 3 and Lemma 1 (L is contained in {S_0 ≤ s ≤ S_{5120}, 0 ≤ x ≤ 1}), t ∈ C_a−sC_b for every (s,t) ∈ L. For s = 1 we have t = 2x−1, and (c) gives C_a−C_b ⊃ [−0.32, 0.32]. Since C_b = 1−C_b, C_a+C_b = C_a−C_b+1 ⊃ [0.68, 1.32].

**(iii)** *First let S_0 ≤ s ≤ S_{5120}.* Then s ∈ [S_i,S_{i+1}] for some i, and by (b) there is j such that (s,t) ∈ L for all t with X_j ≤ x ≤ X_{j+1}. So C_a−sC_b contains the interval [X_j(1+s)−s, X_{j+1}(1+s)−s], whose length is (1+s)/2000 > 0.
*Now let s > 0 be arbitrary.* For m, n ≥ 0 we have a^mC_a ⊂ C_a (a^mC_a = f_0^m(C_a)) and b^nC_b ⊂ C_b, so
  C_a−sC_b ⊃ a^mC_a−sb^nC_b = a^m(C_a−(a^{−m}b^ns)C_b).
If s < S_0, multiply s by 1/a = 3.538… until the product is ≥ S_0 for the first time; it is then < S_0/a < S_{5120}, because S_{5120}/S_0 = 9.855… > 1/a. If s > S_{5120}, multiply by b until the product is ≤ S_{5120} for the first time; it is then > bS_{5120} > S_0. So C_a−sC_b contains a nondegenerate interval for every s > 0.
*Signs.* For λ < 0, C_a+λC_b = C_a−|λ|C_b. For λ > 0, C_b = 1−C_b gives C_a+λC_b = λ+(C_a−λC_b). ∎(Theorem 1)

---

## 5. The lower density theorem

Let A = {Σ_{k≥0}ε_k3^k}, B = {Σ_{k≥0}ε_k4^k} (ε_k ∈ {0,1}, finitely many nonzero) and R(x) = #((A+B)∩[0,x)).

**Lemma 4** (Tsoukalas et al., Science 394 (2026), 234–239; Appendix B.4 of arXiv:2605.22763v2). lim inf_{x→∞}R(x)/x = 0.

**Proof** (that of the source, repeated for completeness). Let N_0 ≥ 1, k, m ≥ 0 be integers and M = min(3^k,4^m). Every element of A has the form 3^ka′+a″ with a′ ∈ A and 0 ≤ a″ ≤ 1+3+…+3^{k−1} = (3^k−1)/2, every element of B the form 4^mb′+b″ with b′ ∈ B and 0 ≤ b″ ≤ (4^m−1)/3. Let z = 3^ka′+a″+4^mb′+b″ < MN_0. Then y = a′+b′ ∈ A+B and y ≤ z/M < N_0. Moreover z = My+c with the integer
  c = (3^k−M)a′+(4^m−M)b′+a″+b″ ∈ [0,C], C = |4^m−3^k|N_0+(3^k−1)/2+(4^m−1)/3
(one of the first two terms is 0). So z is determined by y ∈ (A+B)∩[0,N_0) and c, and R(MN_0) ≤ R(N_0)(C+1). Hence
  R(MN_0)/(MN_0) ≤ (R(N_0)/N_0)·(C+1)/M.
Since log 4/log 3 is irrational, there are k, m → ∞ with 4^m/3^k → 1. For these (C+1)/M → 1/2+1/3 = 5/6. So for every N_0 there is N_1 > N_0 with R(N_1)/N_1 ≤ (9/10)R(N_0)/N_0 (N_1 = MN_0). Iterate. ∎

---

## 6. Proof of Theorem 2

Let C₃ = {Σ_{i≥1}ε_i3^{−i}} ⊂ [0,1/2], C₄ = {Σ_{i≥1}ε_i4^{−i}} ⊂ [0,1/3] (ε_i ∈ {0,1}). Since (2/3)Σ_{j≥0}ω_j3^{−j} = 2Σ_{i≥1}ω_{i−1}3^{−i} and (3/4)Σ_{j≥0}ω_j4^{−j} = 3Σ_{i≥1}ω_{i−1}4^{−i}, we have C_{1/3} = 2C₃ and C_{1/4} = 3C₄. For τ > 0 let g(τ) = Leb(C₃+τC₄).

**Step 1: inf_{1/4<τ<3}g(τ) = 0.** Let N ≥ 1 be an integer, 3^k ≤ N < 3^{k+1}, 4^m ≤ N < 4^{m+1} and τ = 4^m/3^k. As N/3 < 3^k ≤ N and N/4 < 4^m ≤ N, τ ∈ (1/4,3). Multiplication by 3^k moves the first k digits of a point of C₃ in front of the point: 3^kC₃ ⊂ (A∩[0,3^k))+C₃. In the same way 4^mC₄ ⊂ (B∩[0,4^m))+C₄. The elements of A∩[0,3^k) are at most (3^k−1)/2 and those of B∩[0,4^m) at most (4^m−1)/3, so their sums are less than N. Hence
  3^k(C₃+τC₄) = 3^kC₃+4^mC₄ ⊂ ((A+B)∩[0,N))+[0,5/6],
and g(τ) ≤ (5/6)3^{−k}R(N) ≤ (5/2)·R(N)/N, because 3^{−k} < 3/N. By Lemma 4 the right side is arbitrarily small for suitable integers N.

**Step 2: self-similarity.** 3C₃ = C₃∪(1+C₃) ⊃ C₃ and 4C₄ = C₄∪(1+C₄) ⊃ C₄. So for σ > 0
 – C₃+3σC₄ ⊂ 3C₃+3σC₄, hence g(3σ) ≤ 3g(σ);
 – (1/4)C₄ ⊂ C₄, hence g(σ/4) ≤ g(σ);
 – C₃+4σC₄ = (C₃+σC₄)∪(σ+C₃+σC₄), hence g(4σ) ≤ 2g(σ).
Therefore g(3^i4^{−j}σ) ≤ 3^i2^{|j|}g(σ) for i ≥ 0, j ∈ ℤ. (6.1)

**Step 3: U_η = {τ > 0 : g(τ) < η} is open and dense in (0,∞) for every η > 0.** *Open:* if τ_n → τ, then for every δ > 0 the set C₃+τ_nC₄ lies in the δ-neighbourhood of the compact set C₃+τC₄ for large n, and the measure of these neighbourhoods tends to g(τ) as δ → 0. So lim sup g(τ_n) ≤ g(τ). *Dense:* let J be an open interval whose closure is a compact subset of (0,∞). Because log 3/log 4 is irrational, the numbers i log 3 (i = 0,1,2,…) are dense modulo log 4. So for every τ₀ ∈ [1/4,3] there are i ≥ 0 and j ∈ ℤ with 3^i4^{−j}τ₀ ∈ J, and the same (i,j) works for all points near τ₀. By compactness finitely many pairs (i,j) suffice for all τ₀ ∈ [1/4,3]; let I and c be the maxima of i and |j| over these pairs. By Step 1 there is τ₀ ∈ (1/4,3) with g(τ₀) < η3^{−I}2^{−c}. For the corresponding (i,j), (6.1) gives g(3^i4^{−j}τ₀) < η, so J∩U_η ≠ ∅.

**Step 4: conclusion.** By Baire's theorem in (0,∞), {τ > 0 : g(τ) = 0} = ∩_{r≥1}U_{1/r} is a dense G_δ set. For λ > 0
  Leb(C_{1/3}+λC_{1/4}) = Leb(2C₃+3λC₄) = 2g(3λ/2),
so Z∩(0,∞) is a dense G_δ subset of (0,∞). For λ < 0, C_{1/4} = 1−C_{1/4} gives C_{1/3}+λC_{1/4} = λ+(C_{1/3}+|λ|C_{1/4}); so Z = −Z. Hence Z is a G_δ set in ℝ∖{0}, thus in ℝ, and dense in ℝ. A dense G_δ subset of (0,∞) is uncountable (otherwise (0,∞) would be a countable union of nowhere dense sets). Finally C_{1/4}+λC_{1/3} = λ(C_{1/3}+λ^{−1}C_{1/4}) for λ > 0, so Leb(C_{1/4}+λC_{1/3}) = 0 if and only if 1/λ ∈ Z; λ ↦ 1/λ is a homeomorphism of (0,∞). d_{1/3}+d_{1/4} = 0.6309…+0.5 > 1, and log 3/log 4 is irrational because 3^m = 4^n is impossible for (m,n) ≠ (0,0). ∎(Theorem 2)

---

## 7. Edge cases and sanity checks

1. *Boundary points of cells* belong to several cells; L is a union of closed cells, and Lemma 1 only needs one word for every point.
2. *Points where s leaves [S_0,S_{5120}] inside a word:* allowed in Lemma 1; only the end point of the word must be in L. (In the certificate it does not happen: moves on C_a commute with moves on C_b, so the order can be chosen such that s stays in the range.)
3. *Why cells must be deleted.* For s < 1−2a = 0.4348 the set sC_b fits into the central gap of C_a, and for s > 1/(1−2b) = 4.016 C_a fits into the central gap of sC_b; there C_a and sC_b+t are disjoint for x = ½ (t = (1−s)/2). The deleted cells lie around these two gaps (s ≤ 0.4350 and s ≥ 4.0128, |x−½| ≤ 0.006) and around preimages of them (3.0187 ≤ s ≤ 3.0855).
4. *Direct test* (`direct_test.py`, floating point): the 2²² intervals of the levels (10,12) of C_a+C_b, of length 1.1·10⁻⁵, leave no gap in [0.68, 1.32]; for the pair (1/4,1/3) the same test finds 14 340 gaps.
5. *Theorem 2, Step 1,* for N < 3^{15} the smallest quotient R(N)/N for N > 1000 is 0.763; the convergence to 0 along a subsequence is very slow, so Theorem 2 cannot be seen numerically at this scale.
6. *Consistency of the two theorems.* By (iii) no λ ≠ 0 gives measure zero for the pair of Theorem 1. This agrees with the expectation of the source, which concerns Pisot numbers 1/a, 1/b: here 1/a = 5000/1413 is not an algebraic integer.
7. *Failed attempt (floating point, nothing follows from it).* The same search with the x-range [0.3,0.7], correspondingly chosen s-ranges and the grid 5120×640 was made for eight pairs of Pisot numbers (1/a,1/b) with thickness products between 0.973 and 0.998, for example (1+√2, 2+√6) (for this pair also with 10240×1280 cells), and for six pairs of decimal numbers with products between 0.980 and 0.998. For all Pisot pairs and for five of the six other pairs cells continued to be deleted until the run was stopped after 20–40 seconds; the sixth, (1/a,1/b) = (3.53857, 2.663109), is close to the pair of Theorem 1 and was successful. The pair of Theorem 1 is favourable because log b/log a = 0.77508… is close to 31/40: up to small errors a and b are powers of one number (Pourbarat's γ^{−1}).

---

## 8. Match with the sheet

*Verbatim question:* "In [PS] it was asked whether C_a+C_b has positive Lebesgue measure whenever d_a+d_b > 1 and log b/log a ∉ ℚ. Theorem 4.1 suggests that C_a+λC_b may have zero Lebesgue measure for some nonzero values of λ if 1/a and 1/b are Pisot numbers, but we do not have a proof."
- **Part (a) of the sheet** (Leb(C_a+C_b) > 0?): Theorem 1 answers it, for every λ, for one explicitly named pair in the region between d_a+d_b > 1 and the thickness condition τ(a)τ(b) ≥ 1. So the sentence of the sheet that part (a) is open "for every explicitly given pair in the region between d_a+d_b > 1 and the thickness condition" has to be corrected. *Open:* part (a) in general; by Shmerkin's theorem only pairs with a and b both in a set E of dimension zero are in question.
- **Part (b)** (λ ≠ 0 with Leb(C_a+λC_b) = 0 for Pisot numbers 1/a, 1/b, e.g. a = 1/4, b = 1/3): Theorem 2 answers it for the pair of the source, in both orders. *Open:* λ = 1 for this pair, and every explicitly given λ.

## 9. Novelty and credit

- **Theorem 1.** M. Pourbarat, *Stable intersection of middle-α Cantor sets*, Commun. Contemp. Math. 17 (2015), no. 5, 1550030, DOI 10.1142/S0219199715500303, arXiv:1306.5879, proved by an explicit recurrent compact set that the pair a₀ = γ^{−40}, b₀ = γ^{−31}, γ = 1.0321 (a₀ ≈ 0.28257, b₀ ≈ 0.37551, thickness product 0.98006) has stable intersection and that C_{a₀}−λC_{b₀} contains an interval for every λ ≠ 0. For that pair log b₀/log a₀ = 31/40 is rational; by stability there is a nonempty open set of pairs with the same property. Our pair is close to his; whether it lies in his open set is not known, since no size is given. New here: a named rational pair with log b/log a irrational and a certificate in exact arithmetic. The method (recurrent compact sets) is due to C. G. Moreira and J.-C. Yoccoz, Ann. of Math. 154 (2001), 45–96. Shmerkin (Geom. Funct. Anal. 24 (2014), 946–958) proved positive measure for all pairs outside E×E; the set E is not explicit.
- **Theorem 2** follows from the refereed theorem quoted in Lemma 4; the derivation (Steps 1–4) is ours. The statement itself is also contained in two unrefereed preprints of December 2026 (both cited on the sheet: J. Branch, and an anonymous one) and in the project's own result on the sheet, with a different proof (sets of type H). So Theorem 2 is not a new statement; new is that it follows from a refereed theorem.
- *Searches (sweep of 21 December 2026):* arXiv, zbMATH and web searches for stable intersections, sums of affine and homogeneous Cantor sets, sums of integers with restricted digits, Erdős problem 125; citing works of the source and of Pourbarat's papers. Most recent statement of openness of part (a): A. Gorodetski, A. Luna, W. Wood, arXiv:2610.17005 (12 October 2026), Introduction.

## 10. What an auditor should attack hardest

1. Lemma 1: formula (2.1), and that both m(k) and n(k) tend to infinity along the return times.
2. Lemma 2: convexity of blocks of cells in the (s,t)-plane (the check uses only four corners).
3. The programs: does `verify_words.py` really check that every cell not deleted is covered? An auditor should write a third program that uses only the grid and the list of deleted cells (as `verify_independent.cpp` does).
4. Theorem 2, Step 3: the uniformity of I and c in τ₀.

## 11. Proposed sheet text (LaTeX)

```latex
\item[(iii)] \emph{A named pair below the thickness line.} Let $a=0.2826$ and $b=0.3755$. Then $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$ and
$\frac{ab}{(1-2a)(1-2b)}=0.98\ldots<1$, but $C_a+C_b\supset[0.68,1.32]$, and $C_a+\lambda C_b$ contains a non-degenerate interval for every
$\lambda\ne0$. The proof is computer-assisted (exact rational arithmetic): we give a set $L$ of pairs $(s,t)$, a union of $3\,275\,104$ cells,
such that every $(s,t)\in L$ is mapped into $L$ by passing to suitable smaller pieces of $C_a$ and of $sC_b+t$; hence these sets
intersect for all $(s,t)\in L$. This is the method of recurrent compact sets of Moreira and Yoccoz \cite{MY}; Pourbarat \cite{Pou15} used it for the pair
$(\gamma^{-40},\gamma^{-31})$, $\gamma=1.0321$, which has $\log b/\log a=\frac{31}{40}$, and for a non-explicit neighbourhood of it.
\item[(iv)] \emph{The pair $(\frac13,\frac14)$ from a published theorem.} Let $A$ and $B$ be the sets of integers with digits $0,1$ in base $3$ and in base
$4$. By \cite{Tso26} the lower density of $A+B$ is $0$. Rescaling $(A+B)\cap[0,N)$ to $C_{1/3}+\lambda C_{1/4}$ for suitable $N$ gives
$\inf_\lambda\mathrm{Leb}(C_{1/3}+\lambda C_{1/4})=0$ over a compact range of $\lambda$; self-similarity, upper semicontinuity and Baire's theorem then
give $\mathrm{Leb}(C_{1/3}+\lambda C_{1/4})=0$ for a dense $G_\delta$ set of $\lambda$.

\bibitem{MY} C.~G.~Moreira, J.-C.~Yoccoz, \emph{Stable intersections of regular Cantor sets with large Hausdorff dimensions}, Ann.\ of Math.\ (2) \textbf{154} (2001), 45--96.
\bibitem{Pou15} M.~Pourbarat, \emph{Stable intersection of middle-$\alpha$ Cantor sets}, Commun.\ Contemp.\ Math.\ \textbf{17} (2015), no.~5, 1550030; DOI 10.1142/S0219199715500303, arXiv:1306.5879.
\bibitem{Tso26} G.~Tsoukalas et al., Science \textbf{394} (2026), no.~6820, 234--239; DOI 10.1126/science.aej2213; statement and proof in Appendix B.4 of arXiv:2605.22763v2.
```

---

## Errata after the audit (22 December 2026)

No step of a proof changes. The points below come from `audit_hostile_A.md` (F1–F5) and from `blind_reconstruction_A.md`.

1. **Credits (F1; Section 9 and sheet text (iii)).** To be added: P. Mendes, F. Oliveira, Nonlinearity 7 (1994), 329–343, Theorem D, and M. Pourbarat, Discrete Contin. Dyn. Syst. 38 (2018), 4259–4278, Theorem 2. For rational log b/log a the sum C_a+C_b can be the full interval [0,2] below the thickness line; for irrational log b/log a it never is, so C_a+C_b ≠ [0,2] for the pair of Theorem 1. M. Pourbarat, Ergodic Theory Dynam. Systems 43 (2023), 1712–1736, Example 2, has an explicit pair of homogeneous Cantor sets with irrational ratio and thickness product 2/3, but one of these sets has eight pieces. So the word "new" in Theorem 1 refers to an explicit pair of *central* Cantor sets C_a, C_b with irrational log b/log a.
2. **Sheet text (iv) (F2)** was not used: the derivation of Theorem 2 from the published density theorem was already on the sheet, among the previous results.
3. **Section 8 (F3)** quotes an older version of the sheet.
4. **Section 7, item 7 (F4).** The failure of the search proves nothing about pairs of Pisot numbers.
5. **Theorem 1 (ii) can be strengthened:** C_a+C_b ⊃ [0.0002, 1.9998]. This is proved in `blind_reconstruction_A.md`, Section 4, with another set, and was checked again by `code_audit_A/check_blind_R.py`. The sheet has this version.
6. **Earlier work in this project (F5).** Theorem 1 was already proved, for the same pair, in `targets/cantor-sums-measure` (9 December 2026, both checks positive), with C_a+C_b ⊃ [0.01, 1.98997], together with the pair (0.283, 0.375) and a box of half-width 10^{−7}. It was judged known in kind (Pourbarat 2015) and not a partial answer to question (a). This judgement stands; Sections 8 and 9 above must be read with it.
