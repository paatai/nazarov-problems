Curated by Paata Ivanisvili

# N210, d >= 3: if the largest value percolates, there are exponentially many maximal paths, except with probability exp(-c n^{(d-1)/d})

Written on 22 December 2026 during hostile audit A of `targets/saw-maximal-paths-4`. **Status: complete proof, with the imported theorems of Section 2; read by nobody else so far. It needs its own hostile audit and blind reconstruction before it is used.** It contains Theorem 1(b) and Corollary 2 of `constructor_A.md` and is stronger in two ways: all p > p_c instead of p >= 1-q_0(d), and 2^{cn} maximal paths instead of 2^{c n^{(d-1)/d}/ln n}. The conjecture itself (failure probability e^{-cn}) is not proved.

## 1. Statements

Setting and notation as in `constructor_A.md`: site percolation on Z^d with parameter p = 1-q; paths have n sites and start at 0; N_n = number of open paths; C(0) = open cluster of 0; D(x) = least number of steps of an open path from 0 to x. Let p_c = p_c^{site}(Z^d).

**Theorem X.** Let d >= 3 and p_c < p < 1. There are c > 0 and n_0, depending on d and p, such that for n >= n_0
(a) P( some x in C(0) has D(x) >= n-1, and N_n < 2^{cn} ) <= e^{-cn} (for example if 0 is joined to distance n-1, or if C(0) is infinite);
(b) P( 1 <= N_n < 2^{cn} ) <= e^{-c n^{(d-1)/d}}.

**Corollary Y.** Let d >= 3, and let the law of w_0 have finite support with p_c < P(w_0 = max) < 1. There are c > 0 and n_0, depending on d and on the law, such that for n >= n_0 the number N^max_n of maximal paths satisfies
P( N^max_n < 2^{cn} ) <= e^{-c n^{(d-1)/d}}.
If P(w_0 = max) >= 1-q_0(d) with q_0(d) from `constructor_A.md`, then one may take 2^{n/(65d^2)} and exp(-n^{(d-1)/d}/2); here only Theorem 1 of `constructor_A.md` and Section 5 below are used, not Section 2.

*Consequence.* For the laws of Corollary Y the conjecture of N210 is equivalent to: there is delta > 0 with P(1 <= N_n <= 2^{delta n}, |C(0)| < infinity) <= e^{-delta n} for large n. (By item (4) of the sheet it is equivalent to (Sat), and Theorem X(a) treats the case |C(0)| = infinity.)

## 2. Imported facts (site percolation on Z^d, d >= 3, p_c < p < 1; alpha = alpha(d,p) > 0)

Let Lambda(r) = {x : |x| <= r}, |.| the sup-norm.
- (I1) P( 0 is joined to a site at sup-distance r by an open path, |C(0)| < infinity ) <= e^{-alpha r}. [GM, Section 5(b)]
- (I2) If x, y are sites and D is the smallest box that contains x+Lambda(K) and y+Lambda(K), then P( x and y lie in infinite open clusters and are not joined by an open path in D ) <= e^{-alpha K}. [GM, (5.1)]
- (I3) P( n <= |C(0)| < infinity ) <= exp(-alpha n^{(d-1)/d}). [KZ, Corollary 3, for p > critical probability of the half-space; this is p_c by GM, Theorem; stated in GM, Section 5(c)]
- (I4) P( none of the sites 0, e_1, 2e_1, ..., (j-1)e_1 lies in an infinite open cluster ) <= C e^{-alpha j}. [GM, proof of (5.7)]
- Harris' inequality, the van den Berg–Kesten inequality, Menger's theorem.

[GM] G. R. Grimmett, J. M. Marstrand, Proc. R. Soc. Lond. A 430 (1990), 439–457; the paper works with site percolation on Z^d. [KZ] H. Kesten, Y. Zhang, Ann. Probab. 18 (1990), 537–555; also site percolation.

## 3. Good blocks

For K >= 8 and z in Z^d let B_z = Kz+{0,...,K-1}^d, B'_z = Kz+{-K,...,2K-1}^d, B''_z = Kz+{-2K,...,3K-1}^d, M = (5K)^d = |B''_z|, r = ceil(K/4). Let ∂B'_z be the set of the sites of B'_z that have a neighbour outside. For a configuration ω and a site v let ω^v be ω with v closed. A site x is *far* in ω if an open path of ω joins x to a site at sup-distance >= r from x. Let l >= 1 be an integer that depends on d and p only (chosen in 3.1).

z is *good* if
(G1) there is a cube g_z = y+Lambda(l) contained in B_z with all sites open, and there are two disjoint open paths in B'_z, each from a site of g_z to a site of ∂B'_z;
(G2) for ω' = ω and for every ω' = ω^v, v in B''_z: any two sites of B'_z that are far in ω' are joined by an open path of ω' in B''_z.
Whether z is good depends only on the sites of B''_z (r <= K).

**Lemma 3.1.** For a suitable l, P(z is good) -> 1 as K -> infinity.
*Proof.* (G2): let U be the property in (G2) for ω' = ω. A far site is in an infinite cluster, except with probability e^{-alpha r} (I1). For x, y in B'_z the box D of (I2) is contained in B''_z. So P(U fails) <= (3K)^d e^{-alpha r} + (3K)^{2d} e^{-alpha K}. The event that U fails for ω^v does not depend on the state of v, and ω = ω^v if v is closed. So q·P(U fails for ω^v) <= P(U fails for ω). Hence P((G2) fails) <= (1+M/q) P(U fails) -> 0.
(G1): let p_c < p_1 < p, N > l, and let A be the event that an open path joins Lambda(l) to a site at sup-distance N from 0. Let I(A) be the event that A holds and still holds after any one site is closed. Couple the two parameters such that every site that is open for p_1 is open for p. If I(A) fails for p, there is a site v (or none is needed) such that A fails after v is closed; given the configuration for p, v is closed for p_1 with probability at least (p-p_1)/p. So P_p(I(A) fails) <= (p/(p-p_1)) P_{p_1}(A fails) <= (p/(p-p_1)) P_{p_1}(Lambda(l) meets no infinite cluster). The last number tends to 0 as l -> infinity. Fix l such that P_p(I(A)) >= 1/2 for all N > l. On I(A) there are two disjoint open paths from Lambda(l) to distance N, by Menger's theorem. By Harris' inequality, with probability >= p^{|Lambda(l)|}/2 all sites of Lambda(l) are open and there are two such paths. This event is decreasing in N, so with positive probability it occurs for all N. By ergodicity, with probability tending to 1 as K -> infinity it occurs for some translate y+Lambda(l) contained in B_z; for N = 3K the two paths leave B'_z, and we stop them at their first site in ∂B'_z. []

**Lemma 3.2.** K can be fixed such that for every v_0 >= 1, outside an event of probability at most 2e^{-2v_0}, every finite connected V in Z^d with 0 in V and |V| >= v_0 has at least |V|/2 good elements.
*Proof.* Let π = P(z is not good). If |z-z'| >= 5, then B''_z and B''_{z'} are disjoint. Let |V| = v. If more than v/2 elements are not good, there is a set S of such elements with |S| >= v/2, and one residue class mod 5 contains at least v/(2·5^d) of them. So for given S the probability is at most π^{v/(2·5^d)}. There are at most 2^v sets S and at most (2de)^v connected sets V. The sum is at most (4de π^{1/(2·5^d)})^v <= e^{-2v} if K is large. Sum over v >= v_0. []

From now on K and l are fixed.

## 4. Proof of Theorem X

**4.1 The geodesic.** Let some x in C(0) have D(x) >= n-1, and let γ = (s_1,...,s_n) be the first n sites of a shortest open path from 0 to x. So D(s_i) = i-1. Let m = floor(n/2), and let V be the set of the blocks z such that B_z contains one of s_1,...,s_m. V is connected and contains 0, and |V| >= m/K^d. By Lemma 3.2, outside an event of probability <= 2e^{-2m/K^d}, at least m/(2K^d) elements of V are good. For a good z in V choose i = i(z) <= m with s_i in B_z. Let n > M. Then γ is not contained in B'_z, so there is a piece γ' of γ in B'_z that joins s_i to a site s_j in ∂B'_z; |s_i-s_j| >= K.

**4.2 Two disjoint connections.** *Claim: in B''_z there are two disjoint open paths from g = g_z to γ.* (Paths from g to γ have only their first site in g and only their last site in γ; a common site of g and γ is such a path.)
If not, by Menger's theorem there is a site v in B''_z such that every open path in B''_z from g to γ contains v. Consider ω^v. One of the two paths in (G1) avoids v; it starts at a site a_0 of g and reaches ∂B'_z, at distance >= K, so a_0 is far in ω^v. The path γ' without v consists of at most two pieces, and one of them has two end sites at distance >= (K-2)/2 >= r; so γ' contains a site x' that is far in ω^v. By (G2) for ω^v, a_0 and x' are joined by an open path in B''_z that avoids v. This is a contradiction.

**4.3 The new piece.** *Case 1: |γ ∩ g| >= 2.* Let i_1 < i_2 be the smallest and the largest index with s_i in g, a = s_{i_1}, b = s_{i_2}, and let h be a shortest path in g from a to b. Put R_z = h.
*Case 2: |γ ∩ g| <= 1.* Take the two paths of 4.2. If γ ∩ g = {w}, one of them does not contain w; keep this one and replace the other one by the path {w}. Let a, b be the first sites and s_{i_1}, s_{i_2} the last sites, named such that i_1 < i_2. Let h be a shortest path in g from a to b. Let R_z go from s_{i_1} to a along the first path, to b along h, and to s_{i_2} along the second path.
In both cases a ≠ b, R_z is an open path in B''_z without repetitions from s_{i_1} to s_{i_2}, R_z ∩ g = h, and neither R_z nor g contains a site s_i with i < i_1 or i > i_2.
By (G2) for ω, s_i with i = i(z) and the sites of g lie in the same open cluster of B''_z (both s_i and a_0 are far). The same holds for s_{i_1} and s_{i_2}. Two sites of such a cluster are joined by an open path with at most M sites. Since D changes by at most 1 along each step of an open path, |i_1-i(z)| <= M and |i_2-i(z)| <= M.

**4.4 Many blocks.** Call two good elements z, z' of V in conflict if B''_z and B''_{z'} intersect or if the intervals [i_1(z),i_2(z)] and [i_1(z'),i_2(z')] intersect. The first is true for at most 9^d elements z'. The second implies |i(z)-i(z')| <= 2M, and z' is determined by i(z'); so it is true for at most 4M+1 elements. So there is a set Z of good elements without conflicts with |Z| >= (m/(2K^d))/(9^d+4M+1). We keep k_n = min(|Z|, floor(n/(32M))) >= c_2 n of them, c_2 = c_2(d,p) > 0.
Let γ* be γ with the piece from s_{i_1(z)} to s_{i_2(z)} replaced by R_z for all z in Z. By 4.3 and the choice of Z, γ* is an open path without repetitions from 0 to s_n, and γ* ∩ g_z = h_z for z in Z. Since D(s_n) = n-1, γ* has at least n sites. The sites of R_z have positions at most i_2(z)+k_n M <= m+M+n/32 in γ*.

**4.5 Bumps.** Let z in Z, let (a,a') be the first step of h_z, and b_1 = a'-a. For each of the d-1 >= 2 other coordinate directions there is a unit vector e with a+e in g_z, and then a'+e is in g_z. The site a+e is not in h_z, because h_z is a shortest path. If a'+e is in h_z, it is the third site of h_z; this excludes at most one e. So there is e with a+e, a'+e in g_z and not in γ*. Both are open. For J contained in Z let γ*_J be γ* with (a,a') replaced by (a,a+e,a'+e,a') for all z in J. The cubes g_z are disjoint, so γ*_J is an open path without repetitions. The inserted sites have positions at most m+M+n/32+2k_n <= n for large n, so the path t^J of its first n sites contains exactly the inserted sites that belong to J. So the 2^{k_n} paths t^J are different, and N_n >= 2^{k_n} >= 2^{c_2 n}. This proves (a).

**4.6 Proof of (b).** If N_n >= 1, then |C(0)| >= n. If C(0) is infinite, then D is unbounded on C(0), and (a) applies. Otherwise (I3) applies. []

## 5. Proof of Corollary Y

Normalise max = 1, min = 0; let c_T = 1-(second largest value), p = P(w_0 = 1), and call x open if w_x = 1. M_n is the maximal weight.

**Lemma 5.1 (raising, without loss for the number of paths).** For t > 0, u > 1 and k = t/c_T <= n:
P( M_n > n-t, N^max_n < u ) <= (en/k)^k p^{-k} P( 1 <= N_n < u ) (for k < 1 read (en)·p^{-1} for the factor).
*Proof.* Fix a total order of the paths with n sites from 0. For ω in the event on the left let σ = σ(ω) be the first maximal path, S = {x in σ : w_x < 1}, and let ω' be ω with the weights on S raised to 1. Then |S| c_T <= n-M_n < t. In ω' every path τ has the weight W(τ) + sum over S ∩ τ of (1-w) <= M_n + sum over S of (1-w) = n, with equality exactly if τ is maximal for ω and contains S. So the maximal paths of ω' are the maximal paths of ω that contain S. Hence 1 <= N_n(ω') < u. Moreover σ is one of them, and it is the first maximal path of ω, so it is the first maximal path of ω'. So σ is known from ω', and S is a subset of σ with at most k elements. For given S the configurations ω that lead to ω' agree with ω' outside S, so their probability is at most p^{-|S|} P(ω'). []

**Lemma 5.2 (low maximum).** For 1 <= m <= n: P( M_n <= n-m ) <= prod_{j=1}^{m-1} η_j, where η_j is the probability that no infinite open path starts in {|x|_1 <= j-1}.
*Proof.* If M_n <= n-m, every path with n sites from 0 has at least m closed sites. Let T(x) be the least number of closed sites on a lattice path from 0 to x, both ends included. Then T(x) >= m if |x|_1 >= n-1 (erase loops and take the first n sites). For 1 <= j <= m-1 the set A_j = {T <= j} is contained in {|x|_1 <= n-2} and contains {|x|_1 <= j-1}, since T(x) <= |x|_1+1. The sites outside A_j with a neighbour in A_j are closed and have T = j+1. So these m-1 sets of closed sites are pairwise disjoint, and the j-th one meets every path from {|x|_1 <= j-1} to {|x|_1 = n-1}. By the van den Berg–Kesten inequality the probability is at most the product of the probabilities that no open path joins {|x|_1 <= j-1} to {|x|_1 = n-1}, and these are at most η_j. []

**5.3 Conclusion.** By (I4), η_j <= min(1, C e^{-alpha j}), so P(M_n <= n-m) <= C' e^{-alpha m^2/4}. Let t = A n^{(d-1)/(2d)} with A so large that P(M_n <= n-t) <= e^{-n^{(d-1)/d}} for large n. With k = t/c_T we have k ln(en/k) + k ln(1/p) = O(n^{(d-1)/(2d)} ln n) = o(n^{(d-1)/d}). By Lemma 5.1 with u = 2^{cn} and Theorem X(b),
P( N^max_n < 2^{cn} ) <= e^{o(n^{(d-1)/d})} e^{-c n^{(d-1)/d}} + e^{-n^{(d-1)/d}},
and the claim follows with a smaller c. []

**5.4 The case q <= q_0(d), without Section 2.** Let q <= q_0(d); then e·3^d·q <= e^{-3}. In the proof of Lemma 5.2 replace the j-th set by its part G_j in the infinite component of the complement of A_j. By 3.4 of `constructor_A.md` G_j is *-connected, contains k e_1 for some 1 <= k <= |G_j|, and |G_j| >= |A_j|^{(d-1)/d} >= (j^d/d!)^{(d-1)/d} >= j^{d-1}/d!. The G_j are disjoint, so
P(M_n <= n-m) <= prod_{j=1}^{m-1} sum_{b >= max(1, j^{d-1}/d!)} b (e 3^d q)^b <= prod_{j=1}^{m-1} e^{-j^{d-1}/d!} <= exp(-(m-1)^d/(d·d!)),
because sum_b b e^{-2b} < 1. With t = 2+(d·d!)^{1/d} n^{(d-1)/d^2} the right side is at most e^{-n^{(d-1)/d}} for m = floor(t). The losses in Lemma 5.1 are exp(O(n^{(d-1)/d^2} ln n)). By 3.3 and 3.4 of `constructor_A.md`, P(1 <= N_n < 2^{n/(65d^2)}) <= e^{-n}+e^{-n^{(d-1)/d}}. Together: P(N^max_n < 2^{n/(65d^2)}) <= exp(-n^{(d-1)/d}/2) for n >= n_0(d,c_T). []

## 6. What stays open; novelty

Open for d >= 3: the failure probability e^{-cn} (only finite clusters C(0) with at least n sites are left), and all laws with P(w_0 = max) <= p_c (below p_c the conjecture follows from the statement (R_d) of the sheet).
The rate n^{(d-1)/d} cannot be improved by this method, since P(n <= |C(0)| < infinity) >= exp(-C n^{(d-1)/d}).
Novelty: I know no source. For *bond* percolation and p_c < p < critical probability of oriented percolation, a statement like (a) follows from A. Jacquet, arXiv:2310.04091, Theorem 1.4 (geodesics cross every pattern linearly often). Block arguments and rerouting through a good block are standard tools; closing one site to get two disjoint connections is a simple use of Menger's theorem and local uniqueness. New as far as I can tell.

## 7. Where to attack

1. Lemma 3.1, (G2) for all ω^v: the factor 1/q and the union over v.
2. 4.2: Menger's theorem with sites of g and γ allowed as separating sites; v in g; v = s_i.
3. 4.3, Case 2 with γ ∩ g = {w}.
4. 4.4: the distance between i(z) and i_1(z), i_2(z); pieces of γ that leave B''_z between s_{i_1} and s_{i_2}.
5. 4.5: d >= 3 is used only to find e.
6. Lemma 5.1: the first maximal path is the same for ω and ω'.
7. The imported facts are for site percolation and all p > p_c; (I2) is given in [GM] with a sketch of proof.

Tests: `check_extension.py` (4.2–4.5 on percolation clusters in Z^3, p = 0.40, 0.50, 0.65), `check_corollary2.py` and `exact_n4.c` (Lemmas 5.1 and 5.2, the boundaries in 5.4).
