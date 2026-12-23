Curated by Paata Ivanisvili

# N162, part (ii): the exact obstruction, and the exact list of what remains open

22 December 2026, about 00:40-00:50 PT. Companion of `constructor_A.md` (same folder), whose notation is used: K satisfies (H), c = cap K, l0 = log(1/tau), M_n = log(||w_n||_K/c^n),
Delta_n = c' n^{-1/b} (separation of the nodes, [LC2, (3.1)]), D(x,r) = {|t-x| < r}. [LC2] = `targets/leja-complex-2/constructor_A.md`, [SC] = `targets/leja-smooth-curves/constructor_A.md`.
Every item below is tagged [proved], [numerical] or [heuristic].

## 1. Status of the question after all results of this round

| Class of K (tau-Leja, any start unless stated) | Bound for Lambda_n | Status |
|---|---|---|
| K in R with (H) | polynomial | Andrievskii-Nazarov 2022; Pouchol 2026 |
| K in a circle with (H) | polynomial | this project (paper on the Moebius transfer) |
| T in K in the closed disc D^ | polynomial, exponent depends only on tau | [LC2, Theorem A], audited |
| outer boundary = finite union of disjoint C^infinity Jordan curves and arcs; nodes x_j, j >= 1, on the outer boundary (automatic for tau = 1) | polynomial | [SC, Theorem 1], audit in progress |
| every K with (H), in particular every uniformly perfect K | exp(C n^{1/2} log n); norms ||w_n||_K <= c^n exp(C log^2 n) | [LC2, Theorems B, C], audited |
| every K with (H) | ||L_{k,n}||_K <= N^{C/eps} for all but eps N^2 pairs k < n <= N; geometric mean of ||L_{k,n}||_K over k at most exp(C log^2 n) for every n | Theorem D (this folder) |

## 2. The obstruction in exact form

**(2.1) Criterion [proved].** Let R >= diam K and, for k < n,
D_{n,k}(r) = #{j < n : j != k, |x_j-x_k| < r} - (n-1) mu(D(x_k,r)).
Then log|w_n'(x_k)| = (n-1) log c - int_0^R D_{n,k}(r) dr/r. Hence A_{n,k} := log(||w_n||_K/|w_n'(x_k)|) = M_n + log c + int_0^R D_{n,k}(r) dr/r, and, by Proposition F:
Lambda_n is polynomially bounded if and only if **(a)** M_n <= C log n for all n >= 2 and **(b)** int_0^R D_{n,k}(r) dr/r <= C log n for all n >= 2 and k < n.
*Proof.* For 0 < |t-x_k| <= R: log|t-x_k| = log R - int_{|t-x_k|}^R dr/r. Sum over the nodes t = x_j, j != k, and integrate over mu (int log|x_k-t| d mu(t) = log c, because x_k in K). Subtract. For the equivalence: if (a), (b) hold, then A_{n,k} <= C log n and Lambda_n is polynomial by F.2.
If Lambda_n is polynomial, then (a) holds by F.1, and A_{n,k} <= C log n by F.2; since M_n >= 0, this gives (b). QED
In words: (b) says that around every node, the number of other nodes within distance r exceeds the number expected from mu by O(1) on average over the scales r from n^{-1/b} to 1. (For r < Delta_n the integrand is <= 0.) This is a one-sided local law for the nodes, at all scales, and at every node. On the line it is a consequence of the Key Lemma of Andrievskii and Nazarov.

**(2.2) The reset inequality [proved].** For k < i put O_i(k) = sum_{l<i, l!=k} log(|x_i-x_l|/|x_k-x_l|). Then |w_{i+1}'(x_k)| = |w_i(x_i)| e^{-O_i(k)} >= tau ||w_i||_K e^{-O_i(k)}.
*Proof.* |w_i(x_i)| = |x_i-x_k| prod_{l<i, l!=k} |x_i-x_l|, and |w_{i+1}'(x_k)| = |x_k-x_i| prod_{l<i, l!=k} |x_k-x_l|. Divide. QED
Consequence: with O_k(k) := 0 and S_{i,n}(k) = sum_{i<j<n} (log c - log|x_k-x_j|), for every i in [k, n):
A_{n,k} <= M_n + l0 + log c + O_i(k) + S_{i,n}(k).   (2.3)
So a new node x_i near x_k "resets" the derivative at x_k, if the rest of the polynomial changes little between x_k and x_i (O_i(k) small), and if the later nodes are not much nearer to x_k than c on the logarithmic average (S small). On the line, the two-sided references of Andrievskii and Nazarov combine several such resets, on both sides of x_k, with weights for which the first-order parts of the changes cancel and the second-order parts have a sign.
In the plane the second-order part is -Re(m_2/(2 z^2)), z = x_l - x_k and m_2 the second moment of the references: it is positive for z in the cone |arg(z^2/m_2)| > pi/2. So each node in this cone at distance r costs about (scale of the references / r)^2, and there is no bound for the number of such nodes that appear between two changes of the references. The missing information is exactly (b), in time windows and at the scale of the references.

**(2.4) Equidistribution that is available, and why it is not enough [proved / heuristic].** Theorem E.3 gives, for every time window [m,n) and every signed measure lambda with |lambda| <= B mu, the error 2B(M_m+M_n) = O(B log^2 n). A test function that is about 1 on D(x,r) and about 0 away from it needs a measure lambda of total mass about 1 on a set of mu-mass about mu(D(x,r)), so B is at least about 1/mu(D(x,r)) (heuristic).
Then the error log^2 n/mu(D(x,r)) is smaller than the main term n mu(D(x,r)) only if mu(D(x,r)) is much larger than n^{-1/2} log n, while (b) is needed down to scales where n mu(D(x,r)) is of order 1. The energy method (Pritsker's theorem) gives an error of size n^{1/2} log n for such test functions, with the same limit.

**(2.5) The norms: two families of block inequalities, and why they give only log^2 n.**
(i) [LC2, Lemma 3]: sum_{s<=j<m} M_j <= (m-s) M_s + (m-s) L_{m-s}.
(ii) [proved] For 0 <= s < m <= t, t >= 2: 2 sum_{s<=j<m} M_j + sum_{m<=j<t} M_j <= (t-s) M_s + (m-s) M_t + C (t-s) log t.
*Proof of (ii).* Let q = m-s, T = t-m, B = [s,m), D_j = log|w_j(x_j)| (>= j log c + M_j - l0). By the proof of Lemma 1 in `constructor_A.md`, |w_t'(x_i)| <= ||w_t/(z-x_i)||_K <= e^A t^{1/b} ||w_t||_K for i < t, so sum_{i in B} log|w_t'(x_i)| <= q(t log c + M_t + C log t).
On the other hand sum_{i in B} log|w_t'(x_i)| = sum_{i in B} log|w_s(x_i)| + 2 disc(B) + sum_{m<=l<t} log|w_B(x_l)|, where w_B = prod_{i in B}(z-x_i) and disc(B) = sum_{i<l in B} log|x_i-x_l|. Since sum_{j in B} D_j = sum_{j in B} log|w_s(x_j)| + disc(B), the first two terms are 2 sum_B D_j - sum_{i in B} log|w_s(x_i)| >= 2 sum_B D_j - q(s log c + M_s).
For m <= l < t, D_l = log|w_s(x_l)| + log|w_B(x_l)| + sum_{m<=i<l} log|x_l-x_i|, so sum_l log|w_B(x_l)| >= sum_l D_l - T(s log c + M_s) - (T^2/2) log c - C T log t by [LC2, Lemma 2]. Insert D_j >= j log c + M_j - l0 (also true for j = 0). The terms with log c cancel up to (q + T/2) log c (use t = s + q + T), the terms with l0, A and log t are O((t-s) log t); this gives (ii). QED
(iii) [numerical] Both families are compatible with M_n of size log^2 n: the symmetric staircase, in which M rises by log(N 2^{-i}) (slope 1) at the beginning of windows of length N 2^{-i} (i = 1, 2, ...) before N and falls in the same way after N, satisfies (i) and (ii), with L_q and C log t replaced by C log(q+1) and C log(t+1), with C <= 2 and C <= 3 for N <= 1024
(`code_A/stair.py`; the smallest constants still grow slowly with N, by 0.06 and 0.12 in the last step, which suggests convergence).
So improving Theorem C to M_n = O(log n), which is necessary by (a), needs information beyond these inequalities. A staircase would mean that, at some time, many places of K have the same large deficit of nodes at the same scale; no mechanism for this is known, and it is not seen numerically.

## 3. Ideas that were tried and where they stop
1. Random reference paths with laws nu_j (exact identity log||w_n||_K = sum_j [log|X_j-x_j| - g_K(X_j)] + sum_j [H_j(X_j) - H_j(X_{j-1})], references inside or outside K). References outside K are equivalent to their harmonic measures on the outer boundary, so they give nothing new. Stops at (2.2)-(2.4).
2. More references with vanishing moments around x_k: impossible when x_k is an extreme point of K, and the number of near-maximum points in suitable positions is not controlled.
3. Compact subsets of Lipschitz graphs with small slope: the first moment of two references is of size (slope) x (their scale), and gives costs of order (slope)^2 (scale/r) without a sign for far nodes. Stops for the same reason.
4. Improving Theorem C first: stops at (2.5)(iii).
5. A counterexample: see section 5.
6. [heuristic] The geometry itself does not seem to be the obstacle, if a local law in time windows is given. With two references at scale A on both sides of x_k, a node in the bad cone at distance r costs about (A/r)^2. If every window contains about the expected number of nodes in each region, then a window without a node within A of x_k has length about 1/mu(D(x_k,A)), and costs about
   sum over dyadic r >= A of (mu(D(x_k,r))/mu(D(x_k,A))) (A/r)^2. This is bounded if mu(D(x_k,r)) <= C (r/A)^{2-delta} mu(D(x_k,A)), for example on the boundary of a square or of a convex set (exterior angles at least pi give growth at most linear). Where the exterior is a narrow inlet at x_k, mu grows faster than r^2, and references with more vanishing moments, or with a tilted first moment, would be needed.
   So the missing point is the local law itself: the numbers of nodes in the relevant regions during every such time window.

## 4. The exact list of what remains open in N162

1. **Main question.** For every uniformly perfect K in C and tau in (0,1]: is Lambda_n <= n^{C(K,tau)} for every tau-Leja sequence? Open; also open: Lambda_n <= exp(C log^C n) for general uniformly perfect K (best known: exp(C n^{1/2} log n)).
2. **Norms.** For every uniformly perfect K: is ||w_n||_K <= (cap K)^n n^C for tau-Leja sequences? This is necessary for a positive answer to 1 (Prop. F.1); best known: (cap K)^n exp(C log^2 n). It is known where the polynomial bound for Lambda_n is known.
3. **Smallest open cases for tau = 1** (not covered by any result above): the boundary of a square (corners); the cross [-1,1] u i[-1,1]; the planar Cantor set with four corners and ratio 1/3; the Koch curve; a union of Cantor subsets of two disjoint segments that do not lie on one line (each part is on a line, but the costs of the far part have no sign).
4. **tau < 1 with interior nodes**: K with C^infinity outer boundary and nodes inside the hull (for the disc this is [LC2, Theorem A]); [SC] requires x_j on the outer boundary for j >= 1.
5. **Key Lemma variants** (from the sheet): the Key Lemma for separated points on two circles and on analytic curves; a Key Lemma restricted to configurations generated by tau-Leja sequences, for tau = 1, and for tau < 1 with constants depending on K.
6. **Regular sets that are not uniformly perfect**: an explicit subexponential bound for Lambda_n in terms of G(delta) = max{g_K : dist <= 2 delta} for all regular K in C (Totik 2023 gives Lambda_n^{1/n} -> 1 without a rate; for K in R the rate is in Andrievskii-Nazarov, Theorem 1). The proof of [LC2, Theorem B] does not give this in general: its error terms contain n (G(rho/n) log(1/rho))^{1/2}, with rho below the separation scale tau delta e^{-n G(delta)} (delta free), and this is o(n) only if G decays fast enough; for example, G(delta) = O(log(1/delta)^{-3}) suffices [heuristic count, not written down].

## 5. Evidence for and against polynomial growth

*Numerical* (one process; circle, interval and ternary Cantor set with n <= 2000, planar Cantor sets with four corners and ratios 1/3 and 1/5, a self-similar set with three maps and golden-angle rotation, the Koch curve with n <= 1600, an L-shape and a cross with n <= 800; sets discretized with 4096 to 20000 points; scripts in `code_A/`): tau = 1, and adversaries with tau = 0.5, 0.3, 0.2, 0.1 that choose, among all points with |w_m| >= tau ||w_m||_K, the point nearest to the most crowded node (smallest |w_m'(x_k)|), nearest to x_0, nearest to an earlier node, or the point that maximizes the next norm. In all runs max_k A_{n,k} stayed in [-6.2, 6.2] and showed no growth with n. By (2.1), polynomial growth needs only max_k A_{n,k} = O(log n); so the numerics show much more than polynomial growth on these sets.
*Heuristic.* Each time a node is placed, the potential log|w_m| near it is within l0 of its maximum. A surplus of S nodes at scale r near a point lowers the potential there by about S log(1/r), so for a given scale the surplus should stay of size O(1 + l0/log(1/r)), and (b) would follow after summation over the scales. This is only a heuristic: it ignores the interaction of different scales, which is what (2.5)(iii) and the missing local law are about.
*Against.* For tau < 1 the stacks of circles on the sheet show that a comparison with node references only (the quantity I_tau) fails, but on sets K that depend on the stack. A counterexample to polynomial growth of Lambda_n itself on a fixed uniformly perfect K would have to violate (b) at a sequence of scales. No candidate was found.
