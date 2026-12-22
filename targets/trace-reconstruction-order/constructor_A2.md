Curated by Paata Ivanisvili

# N203, order of log T(n) at fixed q: unrestricted estimators — an obstruction for lower bounds by composition (constructor A, part 2)

Work on 22 December 2026 from 06:12 PT. Part 1 (`constructor_A.md`, `blind_statements_A.md`) is frozen since 06:12 PT; its
results (Theorem 1, Theorem 1', Corollary 2, Proposition 3) are quoted, not changed. Statements of this part for a blind
reconstruction: `blind_statements_A2.md`.

**Status: OBSTRUCTION.** No new bound for log T(n) with unrestricted estimators is proved. What is proved is a quantitative
reason why lower bounds by *composition* (two-type words on a tree of scales, rigid motifs, hidden shifts produced by
deletions, and a likelihood expansion in the scores of the old words — the method of the manuscript QLB) give only
log T(n) of order (log n)(log log n):

- **Theorem O1** [proved]. For a rigid motif (a nonzero sign pattern sigma in {-1,0,1}^L inside a pure background) and a
  hidden shift Y ~ Bin(N, 1/2), the one- and two-point statistics of the negative places cannot both be matched to better
  than order 1/N, although the one-point statistics alone can be matched to order N^{-(s+1)/2} for every s.
- **Lemma O2** [proved]. Hiding a shift of one copy of a word of length m by a pair of runs w^k, w^{k+1} whose traces overlap
  with mass omega needs runs of length at least about omega m^2 p/q. So every scale at least squares the length.
- **Proposition O3 and Corollary O4** [proved in a model]. In a composition model with independent binomial shifts at the
  vertices of the tree, if the singleton terms are killed (as every lower-bound construction must do), then some set of 2^b
  old words has a likelihood coefficient at least prod_j (c/N_j)^{2^{b-j}}; consequently the chi-square distance of the
  surrogate laws of the new pair is at least S_b^{-d-2(b+1)-o(1)} when the old pair has exponent d. So one step of depth b
  can certify at most d -> d + 2(b+1) + o(1), while the length is raised to the power >= 2^b; over the whole iteration the
  certified exponent is at most (4 + o(1)) log_2 log n, i.e. log T of order (log n)(log log n) at most.
- QLB's own step uses shared offsets for siblings, which this model does not cover; its proven gain (b-1)/4 - 0.05 per step
  is consistent with the cap. The variants that would give ternary forced trees (and exponent log_2 3) fail at the ends of
  the motifs (Section 5).

Not claimed: any statement about T(n) itself; that no other method can do better; that QLB's own step obeys the cap of
Corollary O4 (plausible, not proved here).

## 1. Claims

All logarithms natural unless written log_2; q in (0,1), p = 1 - q.

### Theorem O1 [proved]
Let L >= 1, sigma in {-1,0,1}^L with sigma != 0, extended by 0 outside {0, ..., L-1}, chi = |sigma|, and let Y ~ Bin(N, 1/2).
For integers h, D put

    g_1(h) = E sigma(h - Y),     g_2(h, D) = E[ sigma(h-Y) chi(h+D-Y) + chi(h-Y) sigma(h+D-Y) ].

There are an absolute constant c_* > 0 and N_0(L) such that for N >= N_0(L):

    max( max_h |g_1(h)|,  max_{h, D >= 1} |g_2(h, D)| ) >= c_*/N.

Meaning: let B^+ = {z : sigma_z = -1}, B^- = {z : sigma_z = +1} (the negative places of a motif of type +1 or -1) and
A^tau = Y + B^tau. Then P(l in A^+) - P(l in A^-) = -g_1(l) and P(l, l+D in A^+) - P(l, l+D in A^-) = -g_2(l, D)/2.
If sigma has vanishing moments of orders 0, ..., s-1 (1 <= s <= L-1), then max_h |g_1(h)| <= C_{L,s} N^{-(s+1)/2} with
C_{L,s} depending only on L and s; so for such patterns (s >= 2) the bound is attained by the two-point term.

### Lemma O2 [proved]
For every word w of length m >= 1 and every integer k >= 1, the traces of w^k and w^{k+1} under deletion probability q satisfy
1 - TV(Tr(w^k), Tr(w^{k+1})) <= 4(2k+1) q/(mp). In particular, if this overlap is at least omega > 0, then
k >= (omega m p/(4q) - 1)/2, and the run w^k has length at least m (omega m p/(4q) - 1)/2.

### Model M (composition with independent shifts)
Depth b >= 1. For each level j = 1, ..., b: a nonzero pattern sigma^(j) in {-1,0,1}^{L_j} (extended by 0, chi^(j) = |sigma^(j)|),
a window size w_j and a shift size N_j. The root has level b; a vertex of level j >= 1 has children with labels
0, ..., w_j - 1, which are vertices of level j-1; vertices of level 0 are leaves. Every vertex I of level j >= 1 has a shift
Y_I ~ Bin(N_j, 1/2), all shifts independent. Types: the root has type tau in {+1,-1}; the child with label h of a vertex I of
level j and type t_I has type 1 - chi^(j)(h - Y_I) + sigma^(j)(h - Y_I) t_I. A leaf v of type t_v has negativity
n_v = (1 - t_v)/2. For a finite set S of leaves,
c(S) = E[Prod_{v in S} n_v | tau = +1] - E[Prod_{v in S} n_v | tau = -1].

(Words: a word of level j consists of words of level j-1; those in the motif part have types tau sigma_c times the type of the
parent, the others are plus-words; the observer sees a window of w_j words whose position relative to the motif is hidden.
If each leaf carries an independent observation with density 1 + n_v Z_v with respect to a reference law, Z_v centered and
E Z_v^2 = eps_0, then the two laws of all observations have densities G_tau = Sum_S P(S negative | tau) Prod_{v in S} Z_v and
||G_+ - G_-||^2_{L^2} = Sum_S c(S)^2 eps_0^{|S|}. This is the surrogate likelihood of QLB, without its shared offsets.)

### Proposition O3 [proved]
In model M let c_* be as in Theorem O1, beta_0 = 1/2 and beta_j = (c_*/(2N_j)) beta_{j-1}^2 for j = 1, ..., b. Suppose that
N_j >= N_0(L_j), w_j >= N_j + 2L_j + 1, and that the singleton terms are small:

    |E sigma^(j)(h - Y)| <= beta_{j-1} c_*/(4 N_j)   for all h, all j, with Y ~ Bin(N_j, 1/2).

Then there is a set S of 2^b leaves with |c(S)| >= 2 beta_b = 2^{1-2^b} Prod_{j=1}^{b} (c_*/(2N_j))^{2^{b-j}}.

### Corollary O4 [proved]
In the situation of Proposition O3 with leaf observations as above (eps_0 <= 1), ||G_+ - G_-||^2_{L^2} >= 4 beta_b^2 eps_0^{2^b}.
If moreover the model comes from words of lengths S_0 < S_1 < ... < S_b with w_j <= S_j/S_{j-1} (windows inside words),
N_j <= w_j^2 (the spread of the shift does not exceed the window), S_j >= S_{j-1}^2 (Lemma O2) and eps_0 = S_0^{-d}, then

    ||G_+ - G_-||^2_{L^2} >= S_b^{-d - 2(b+1)} (c_*/4)^{2^{b+1}}.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem O1 | [proved] (uses Proposition 3 of part 1) |
| Lemma O2 | [proved] |
| Proposition O3, Corollary O4 | [proved] in model M (independent shifts) |
| QLB's step (shared offsets) obeys the same cap | heuristic; consistent with QLB's proven gain and with the numerics of the deep check |
| Ternary forced trees by all-motif words, signed backgrounds, spacers, non-rigid motifs | [failed]: each reintroduces two-child terms (Section 5) |
| log T(n) >= (log n)^{1+c} by compositions | [failed]: capped at order (log n)(log log n) in model M |

## 3. Proofs

### 3.1 Proof of Theorem O1

*Reduction to pair moments.* Let f = 1_{B^+} = (chi - sigma)/2 and g = 1_{B^-} = (chi + sigma)/2; f != g as sigma != 0. For
D in Z let Delta_D(z) = f(z)f(z+D) - g(z)g(z+D). A direct computation gives Delta_D = -(chi(z)sigma(z+D) + sigma(z)chi(z+D))/2,
and Delta_0 = f - g = -sigma. Writing phi for the law of Y,

    g_1(h) = Sum_z sigma(z) phi(h-z) = -Sum_z Delta_0(z) phi(h-z),    g_2(h,D) = -2 Sum_z Delta_D(z) phi(h-z).

Let M_0(D) = Sum_z Delta_D(z) and M_1(D) = Sum_z z Delta_D(z). By Proposition 3 of part 1 (two different finite 0/1
sequences cannot have equal zeroth and first moments of all pair products) there is D with (M_0(D), M_1(D)) != (0,0). As
Delta_{-D}(z) = Delta_D(z-D), we have M_0(-D) = M_0(D) and M_1(-D) = M_1(D) + D M_0(D); so we may take D >= 0. The values of
Delta_D lie in {0, +-1/2, +-1}, so a nonzero M_i(D) has |M_i(D)| >= 1/2; also |M_1(D)| <= L^2, and Delta_D vanishes outside
{0, ..., L-1}.

*Discrete Taylor formula.* With the backward difference (nabla u)(y) = u(y) - u(y-1), the shift by -z is (1 - nabla)^z, so for
0 <= z <= L-1: phi(h-z) = Sum_{i=0}^{z} C(z,i) (-1)^i nabla^i phi(h). Hence

    Sum_z Delta_D(z) phi(h-z) = M_0(D) phi(h) - M_1(D) nabla phi(h) + R,    |R| <= L 2^L max_{2 <= i < L} ||nabla^i phi||_inf.

*Binomial estimates.* (a) nabla^i phi(y) = (2pi)^{-1} Int_{-pi}^{pi} (1 - e^{i theta})^i ((1 + e^{i theta})/2)^N e^{-i y theta} d theta,
and |(1 + e^{i theta})/2| = |cos(theta/2)| <= exp(-theta^2/8) for |theta| <= pi; so ||nabla^i phi||_inf <= K_i N^{-(i+1)/2} with
K_i = (2pi)^{-1} Int_R |theta|^i e^{-theta^2/8} d theta. (b) phi(floor(N/2)) >= (4N)^{-1/2} (from C(2m,m) >= 4^m/(2 sqrt m)).
(c) Let N >= 400, t = ceil(sqrt N) and y_1 = floor(N/2) + t (so 5t/N <= 1/2). From phi(y-1)/phi(y) = y/(N-y+1),
nabla phi(y) = phi(y) (N - 2y + 1)/(N - y + 1); at y_1, |N - 2y_1 + 1| >= 2 sqrt N - 2 >= sqrt N and N - y_1 + 1 <= N, so
|nabla phi(y_1)| >= phi(y_1) N^{-1/2}. Further phi(y_1)/phi(floor(N/2)) = Prod_{i<t} (N - floor(N/2) - i)/(floor(N/2) + i + 1)
>= Prod_{i<t} (1 - 5(i+1)/N) >= exp(-10 Sum_{i<t} (i+1)/N) >= e^{-15}, using (N - a - i)/(a + i + 1) >= 1 - (2i+1)/(a+1)
>= 1 - 5(i+1)/N for a = floor(N/2), then 1 - x >= e^{-2x} for 0 <= x <= 1/2, and t(t+1) <= 3N. So |nabla phi(y_1)| >= c_1/N
with c_1 = e^{-15}/2.

*Conclusion.* If M_0(D) != 0, take h = floor(N/2): |Sum_z Delta_D phi(h-z)| >= (1/2)(4N)^{-1/2} - L^2 K_1/N - L 2^L K' N^{-3/2}
>= N^{-1/2}/8 for N >= N_0(L), with K' = max_{i<L} K_i. If M_0(D) = 0, then M_1(D) != 0; take h = y_1:
|Sum_z Delta_D phi(h-z)| >= c_1/(2N) - L 2^L K' N^{-3/2} >= c_1/(4N) for N >= N_0(L). For D = 0 this bounds |g_1(h)|, for
D >= 1 it bounds |g_2(h,D)|/2. So c_* = c_1/4 works (note N^{-1/2}/8 >= c_1/(4N)).

*The remark.* If Sum_z sigma_z z^i = 0 for i < s (s <= L-1), Lemma 4.5 of part 1 (Newton's formula; with backward differences
the proof is the same) gives |g_1(h)| <= ||sigma||_1 C(L-2,s-1) Sum_l |nabla^s phi(h-l)| <= L^2 C(L,s) K_s N^{-(s+1)/2}
(here C(L,s) is the binomial coefficient), which is the claim with C_{L,s} = L^2 C(L,s) K_s. []

### 3.2 Proof of Lemma O2

Data processing for the length: TV(Tr(w^k), Tr(w^{k+1})) >= TV(Bin(km,p), Bin((k+1)m,p)). Let X ~ Bin(km,p),
X' ~ Bin((k+1)m,p) and t = (k + 1/2) m p. By Chebyshev, P(X >= t) <= kmpq/(mp/2)^2 = 4kq/(mp) and
P(X' < t) <= 4(k+1)q/(mp). Hence TV >= P(X' >= t) - P(X >= t) >= 1 - 4(2k+1)q/(mp). []

(The same holds for any way of hiding by deletions: the number of retained letters of a region of length R has variance Rpq,
so a hidden shift of one copy of w, i.e. of about mp trace letters, needs R of order at least m^2 p/q.)

### 3.3 Proof of Proposition O3

Choose recursively a *standard configuration* of each level j: for j = 0 it is a single leaf; for j >= 1 it is a vertex of
level j with exactly two occupied children, at labels h_j and h_j + D_j (D_j >= 1), each carrying the standard configuration
of level j-1. Here (h_j, D_j) is chosen by Theorem O1 for sigma^(j), N_j: since |g_1^(j)| <= beta_{j-1} c_*/(4N_j) < c_*/N_j,
the maximum in Theorem O1 is attained by the two-point term, so |g_2^(j)(h_j, D_j)| >= c_*/N_j; the labels lie in the window
because max of the relevant h is at most N_j + L_j and h + D_j < N_j + 2L_j + 1 (both maximizers in the proof of Theorem O1
are at most N/2 + sqrt N + 1, and D <= L - 1).

For a vertex I in standard configuration of level j and incoming type t, let F_I(t) be the product of the negativities of
the leaves below I, and f_j(t) = E F_I(t) (expectation over the shifts of the subtree; it depends only on j by independence
and identity of the subtrees). Since F_I(t) is a product of indicators, f_j(t) is in [0,1]; write f_j(t) = A_j + B_j t.
For leaves f_0(t) = (1-t)/2, so A_0 = 1/2, B_0 = -1/2. For j >= 1, with xi = h_j - Y_I, xi' = xi + D_j, sigma = sigma^(j),
chi = chi^(j), and the independence of Y_I from the two subtrees,

    f_j(t) = E[ (A + B(1 - chi(xi) + sigma(xi) t)) (A + B(1 - chi(xi') + sigma(xi') t)) ],     (A, B) = (A_{j-1}, B_{j-1}).

The coefficient of t (using t^2 = 1) is

    B_j = (A + B) B (g_1(h_j) + g_1(h_j + D_j)) - B^2 g_2(h_j, D_j).

Here |A + B| = f_{j-1}(1) <= 1. By induction |B_{j-1}| >= beta_{j-1}, hence
|B_j| >= B^2 c_*/N_j - 2|B| beta_{j-1} c_*/(4N_j) >= B^2 c_*/N_j - B^2 c_*/(2N_j) = B^2 c_*/(2N_j) >= beta_j.
For the root, S = the leaves of the standard configuration of level b, |S| = 2^b, and c(S) = f_b(+1) - f_b(-1) = 2B_b. []

### 3.4 Proof of Corollary O4

The observations at different leaves are independent given the types, so G_tau = E Prod_v (1 + n_v Z_v)
= Sum_S P(all v in S negative | tau) Prod_{v in S} Z_v, and the monomials Prod_{v in S} Z_v are orthogonal in L^2 of the
reference law, with squared norm eps_0^{|S|}. So ||G_+ - G_-||^2 = Sum_S c(S)^2 eps_0^{|S|} >= 4 beta_b^2 eps_0^{2^b}.
Next, -log beta_b = Sum_{j=1}^{b} 2^{b-j} log(2N_j/c_*) + 2^b log 2. With log N_j <= 2 log w_j <= 2(log S_j - log S_{j-1}):

    Sum_j 2^{b-j} log N_j <= 2 log S_b + Sum_{j=1}^{b-1} 2^{b-j} log S_j - 2^b log S_0 <= (b+1) log S_b,

because log S_j <= 2^{j-b} log S_b (from S_{i+1} >= S_i^2). Also Sum_j 2^{b-j} log(2/c_*) + 2^b log 2 <= 2^b log(4/c_*). So
4 beta_b^2 >= S_b^{-2(b+1)} (c_*/4)^{2^{b+1}}, and eps_0^{2^b} = S_0^{-d 2^b} >= S_b^{-d}. []

*What Corollary O4 means for the method.* In QLB the bound on T comes from the surrogate laws: TV of m traces <= m^{1/2}
times the L^2 norm of the score, after a clipping that makes the densities lie in [1/2, 2]; for such densities the squared
Hellinger distance and the chi-square distance are comparable. Corollary O4 says that, in model M, the chi-square distance of
the new surrogate laws is at least S_b^{-d-2(b+1)-o(1)} (for log S_b much larger than 2^b): no estimate of the score can give
an exponent above d + 2(b+1) + o(1) for the new pair. Each step raises the length to a power >= 2^b (Lemma O2 and
S_j >= S_{j-1}^2), so along steps of depths b_1, b_2, ... with Sum b_i <= log_2 log n + O(1) the certified exponent is at most
d_0 + 2 Sum (b_i + 1) <= d_0 + 4 log_2 log n + O(1). So the method certifies at most log T(n) <= (4 + o(1)) (log n) log_2 log n.
(QLB certifies (1/(4 log 2)) (log n) log log n.)

## 4. QLB's shared offsets (heuristic)

In QLB the windows of the children of one vertex are moved by V + H_u with a common V and independent H_u; this is what gives
its gain of N^{-1/4} per level (the probability that two siblings are hit together). Model M has V = 0. With shared offsets,
if the two forced children carry identical subtrees, the coefficient of the binary set S contains the factor
E_V[(E_H B(V + H))^2] >= 0, a square, where B(v) is the odd part of a child as a function of its offset; by Theorem O1
applied one level lower, B is not negligible after smoothing (its zeroth or first moment is nonzero), and the square is of
polynomial size in the scales. So the same cap (exponent +O(b) per step) should hold; the numerics recorded in the deep check
of QLB (`catalog/recheck/deep_check_N203_A.md`, Section 8: the leading (2,2)-term of one block equals
const J^{-1/2}(T_2 t_1)^{-1/2} t_1^{-1/2}, normalized constant 1.98–2.03) show that QLB's estimate of this term is attained.
Not proved here.

## 5. Variants that would give ternary trees, and why they fail

A lower bound (log n)^{1+c} by composition needs surviving terms with at least three active children at every odd vertex
(3^b old scores while log N grows by 2^b gives exponent log_2 3). The two-child terms come from the ends of the motif
(Theorem O1: the function xi -> sigma(xi)chi(xi+D) + chi(xi)sigma(xi+D) is supported where one child is inside and one outside
the motif).
1. *All-motif words* (every child signed, no pure background): inside, the odd vertices have an odd number of signed
   children, so singletons or at least three. But the word is finite: near its ends (and near the ends of every block whose
   shift must stay inside its parent) the two-child terms return with coefficient of order 1/W (W = spread of the shift),
   only polynomially small. This is the same as in QLB.
2. *Signed backgrounds* (background children of types sigma'_c independent of tau): there are no chi-choices, but the even
   part of a child depends on whether it lies in the motif, and the boundary terms become sigma(xi) sigma'(xi+D)(1-chi(xi+D));
   for D = 1 this is a single point mass sigma(L-1) sigma'(L) != 0.
3. *Spacers of zeros between children*: a cluster of trace positions around one child must be blurred over a whole child
   period, which needs a separation of order (period)^2 from the other positions; the spacers would have to be that long,
   which is a background again.
4. *Non-rigid motifs* (independent shifts between consecutive motif elements): by Lemma O2 a gadget hiding one element has
   length about (element length)^2, so the blur is much smaller than the spacing and the observer knows which element is
   which; the motif is effectively a pure background with isolated signed words.
5. *Channel randomness instead of gadgets* (as in part 1, Theorem 1): good for statistics of few coordinates, but an
   unrestricted estimator sees all letters, and a surrogate that reveals the cuts between the traces of the old words removes
   these shifts; so gadgets are needed, and their shifts are binomial.

*Smallest missing lemma.* A hiding mechanism for two-type words in which the two-point statistics of the leaf types are
matched to order o(N^{-1})·(polynomial losses) while the length grows at most like the square per level. By Theorem O1 and
Lemma O2 this is impossible with rigid motifs and binomial shifts; it would need hidden randomness that is not a shift of a
rigid block. We know no candidate.

*Evidence in the other direction.* The cap suggests, but does not prove, that log T(n) might be (log n)^{1+o(1)}. For the
upper bound this would need a latest-anchor induction with cost factor 2 per squaring of the scale instead of 8 (part 1,
Section 5.3); part 1, Theorem 1' shows that the test statistics of such an algorithm must have degree at least of order
log n/log log n.

## 6. Literature and credit

Theorem O1 is elementary (Proposition 3 of part 1, discrete Taylor formula, standard binomial estimates). The composition
method, the parity expansion and the forced binary tree are those of QLB (unrefereed manuscript of September 2026); the model M
is a simplification of its surrogate (independent instead of shared offsets). We found no discussion of limits of this method.
Verdict: no claim of novelty beyond the observations themselves; they are recorded as an obstruction.

## 7. Steps an auditor should attack

1. Theorem O1, the case distinction M_0 != 0 / M_0 = 0, and the estimate |nabla phi(y_1)| >= c_1/N.
2. Proposition O3: the recursion for B_j (independence of Y_I from the subtrees; identity of the two subtrees), and that the
   labels lie in the window.
3. Corollary O4: the telescoping bound Sum_j 2^{b-j} log N_j <= (b+1) log S_b, and the hypotheses N_j <= w_j^2,
   w_j <= S_j/S_{j-1}, S_j >= S_{j-1}^2 (are they the right abstraction of "the shift stays in the window" and of Lemma O2?).
4. Whether model M captures enough of QLB to call this an obstruction to the method (Section 4).
