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
  vertices of the tree, if the singleton terms are killed (as the lower-bound constructions do), then some set of 2^b
  old words has a likelihood coefficient at least prod_j (c/N_j)^{2^{b-j}}; consequently the chi-square distance of the
  surrogate laws of the new pair is at least S_b^{-d-2(b+1)-o(1)} when the old pair has exponent d. So one step of depth b
  can certify at most d -> d + 2(b+1) + o(1), while the length is raised to the power >= 2^b; over the whole iteration the
  certified exponent is at most (4 + o(1)) log_2 log n, i.e. log T of order (log n)(log log n) at most.
- **Proposition O3' and Corollary O4'** [proved in a model]. The same cap (d -> d + 2(b+2) + o(1) per step) holds in a model
  with *shared offsets* for siblings (V + H_u, as in QLB), for motif patterns with at least two vanishing moments and small
  singleton terms. The device: the two forced children carry identical subtrees, so their correlation is a square
  E_V[(E_H B(V+H))^2] and cannot be cancelled by the shared offset.
- QLB's step is of the type of the second model but differs in details (Section 4.3), so the cap is not a theorem about QLB;
  its proven gain (b-1)/4 - 0.05 per step is consistent with it. The variants that would give ternary forced trees (and
  exponent log_2 3) fail at the ends of the motifs (Section 5).

Not claimed: any statement about T(n) itself; that no other method can do better; that QLB's own step obeys the cap
(plausible, not proved here).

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
Y_I = Y'_I - floor(N_j/2) + floor(w_j/2) with Y'_I ~ Bin(N_j, 1/2) (the motif sits, on average, in the middle of the window),
all Y'_I independent. Types: the root has type tau in {+1,-1}; the child with label h of a vertex I of level j and type t_I
has type 1 - chi^(j)(h - Y_I) + sigma^(j)(h - Y_I) t_I. A leaf v of type t_v has negativity
n_v = (1 - t_v)/2. For a finite set S of leaves,
c(S) = E[Prod_{v in S} n_v | tau = +1] - E[Prod_{v in S} n_v | tau = -1].

(Words: a word of level j consists of words of level j-1; those in the motif part have types tau sigma_c times the type of the
parent, the others are plus-words; the observer sees a window of w_j words whose position relative to the motif is hidden.
If each leaf carries an independent observation with density 1 + n_v Z_v with respect to a reference law, Z_v centered and
E Z_v^2 = eps_0, then the two laws of all observations have densities G_tau = Sum_S P(S negative | tau) Prod_{v in S} Z_v and
||G_+ - G_-||^2_{L^2} = Sum_S c(S)^2 eps_0^{|S|}. This is the surrogate likelihood of QLB, without its shared offsets.)

### Proposition O3 [proved]
In model M let c_* be as in Theorem O1, beta_0 = 1/2 and beta_j = (c_*/(2N_j)) beta_{j-1}^2 for j = 1, ..., b. Suppose that
N_j >= N_0(L_j), w_j >= 4 sqrt(N_j) + 2L_j + 8, and that the singleton terms are small:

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
| Proposition O3', Corollary O4' | [proved] in model M' (shared offsets V + H, as in QLB) |
| QLB's step itself obeys the same cap | heuristic; QLB fits M' up to details (Section 4.3); consistent with QLB's proven gain and with the numerics of the deep check |
| Ternary forced trees by all-motif words, signed backgrounds, spacers, non-rigid motifs | [failed]: each reintroduces two-child terms (Section 5) |
| log T(n) >= (log n)^{1+c} by compositions | [failed]: capped at order (log n)(log log n) in models M and M' |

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
the maximum in Theorem O1 is attained by the two-point term, so |g_2^(j)(h, D_j)| >= c_*/N_j for some h, where now
g_2^(j) is computed with Y'_I ~ Bin(N_j, 1/2). The maximizers in the proof of Theorem O1 are h = floor(N/2) or
floor(N/2) + ceil(sqrt N); the corresponding label is h_j = h - floor(N_j/2) + floor(w_j/2), because h_j - Y_I = h - Y'_I.
So h_j and h_j + D_j lie in [floor(w_j/2), floor(w_j/2) + sqrt(N_j) + L_j + 1], inside the window.

For a vertex I in standard configuration of level j and incoming type t, let F_I(t) be the product of the negativities of
the leaves below I, and f_j(t) = E F_I(t) (expectation over the shifts of the subtree; it depends only on j by independence
and identity of the subtrees). Since F_I(t) is a product of indicators, f_j(t) is in [0,1]; write f_j(t) = A_j + B_j t.
For leaves f_0(t) = (1-t)/2, so A_0 = 1/2, B_0 = -1/2. For j >= 1, with xi = h_j - Y_I, xi' = xi + D_j, sigma = sigma^(j),
chi = chi^(j), and the independence of Y_I from the two subtrees,

    f_j(t) = E[ (A + B(1 - chi(xi) + sigma(xi) t)) (A + B(1 - chi(xi') + sigma(xi') t)) ],     (A, B) = (A_{j-1}, B_{j-1}).

The coefficient of t (using t^2 = 1) is

    B_j = (A + B) B (g_1(x_j) + g_1(x_j + D_j)) - B^2 g_2(x_j, D_j),     x_j = h_j + floor(N_j/2) - floor(w_j/2),

with g_1 = g_1^(j), g_2 = g_2^(j) computed for Y' ~ Bin(N_j, 1/2) (because h_j - Y_I = x_j - Y'_I; x_j is the maximizer h).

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

## 4. Shared offsets, as in QLB: Proposition O3' and Corollary O4' [proved]

In QLB the windows of the children of one vertex are moved by V + H_u with a common V and independent H_u; this is what gives
its gain of N^{-1/4} per level (the probability that two siblings are hit together). Model M has V = 0. The trick that
handles shared offsets is to give the two forced children *identical* subtrees: then the correlation of their odd parts is
a square, E_V[(E_H B(V + H))^2] >= 0, and it can be bounded below by elementary binomial estimates.

### Model M' (shared offsets)
As model M, except for the shifts: the root R has Y_R = Y'_R - floor(N_b/2) + floor(w_b/2) with Y'_R ~ Bin(N_b, 1/2); every
vertex P of level >= 2 has an offset V_P ~ Bin(M_j, 1/2), where j+1 is the level of P (M_j >= 0 an integer; Bin(0,1/2) = 0),
and every child u of P (level j) has the shift Y_u = V_P + H_u - floor(M_j/2) - floor(N_j/2) + floor(w_j/2) with
H_u ~ Bin(N_j, 1/2); all Y'_R, V_P, H_u are independent. (M_j = 0 gives model M.)

### Proposition O3' [proved]
In model M' assume, for every level j, that sigma^(j) has vanishing moments of orders 0, ..., s_j - 1 with 2 <= s_j <= L_j - 1,
that N_j >= N_1(L_j) (a constant depending only on L_j, from the proof), and that w_j >= 8 sqrt(M_j + N_j) + 2L_j + 8. Put
eta_j = C_{L_j,s_j} N_j^{-(s_j+1)/2} (the bound of Theorem O1 for the smoothed singleton terms),
lambda_j = c_4 (M_j + N_j)^{-1/2} N_j^{-3/2} with an absolute c_4 > 0 (from the proof), k^_0 = 1/4 and
k^_j = (1/4) k^_{j-1}^2 lambda_j. Suppose the singleton terms are small:

    4 eta_j^2 <= (1/4) k^_{j-1}^2 lambda_j   (1 <= j <= b-1),        2 eta_b <= k^_{b-1} c_*/(2N_b).

Then there is a set S of 2^b leaves with |c(S)| >= k^_{b-1} c_*/N_b.

### Corollary O4' [proved]
Under the hypotheses of Proposition O3', with leaf observations as in Corollary O4 (eps_0 = S_0^{-d}) and numbers
S_0 < ... < S_b with M_j + N_j <= w_j^2, w_j <= S_j/S_{j-1}, N_b <= S_b and S_j >= S_{j-1}^2:

    || G_+ - G_- ||^2_{L^2} >= S_b^{-d - 2(b+2)} exp(-C 2^b)     (C absolute).

So in model M' too, one step of depth b certifies at most d -> d + 2(b+2) + o(1), and the whole iteration at most
(6 + o(1)) log_2 log n.

### 4.1 Proof of Proposition O3'

*Three estimates for a binomial law psi = Bin(N, 1/2), N >= 900.* (a) psi(x) >= e^{-25} (4N)^{-1/2} for
|x - floor(N/2)| <= 2 ceil(sqrt N) + 2 (ratio estimate as in 3.1, now with t <= 2 sqrt N + 3, so 5t/N <= 1/2 and
t(t+1) <= 5N; the lower side by the symmetry psi(x) = psi(N - x)). (b) For x in I^- := [floor(N/2) - ceil(sqrt N), floor(N/2)]
estimate (a) holds, and |nabla psi(x)| <= K_1/N. (c) For x in I^+ := [floor(N/2) + ceil(sqrt N), floor(N/2) + 2 ceil(sqrt N)]:
|nabla psi(x)| = psi(x)|N - 2x + 1|/(N - x + 1) >= psi(x) N^{-1/2} >= c_5/N with c_5 = e^{-25}/2.

*The smoothed two-point function on an interval.* Fix j, write sigma = sigma^(j), N = N_j, psi the law of H ~ Bin(N, 1/2),
and choose D = D_j >= 1 with (M_0(D), M_1(D)) != (0,0) as in 3.1 (possible since s_j >= 2 gives equal moments of order 0, 1 at
D = 0; Proposition 3 of part 1). Let Gamma(z) = chi(z) sigma(z+D) + sigma(z) chi(z+D) and gamma(x) = E Gamma(x - H)
= -2 Sum_z Delta_D(z) psi(x - z). By the Taylor formula of 3.1, gamma(x) = -2(M_0 psi(x) - M_1 nabla psi(x)) + R(x),
|R(x)| <= 2L 2^L K' N^{-3/2}. If M_0 != 0 (so |M_0| >= 1/2), then on I := I^- we get
|gamma(x)| >= e^{-25}(4N)^{-1/2} - 2L^2 K_1/N - |R| >= c_2/N; if M_0 = 0 (so |M_1| >= 1/2), then on I := I^+ we get
|gamma(x)| >= 2|M_1| c_5/N - |R| >= c_5/(2N) = c_2/N; both for N >= N_1(L), with c_2 = c_5/2. In both cases I is an interval
of ceil(sqrt N) + 1 integers.

*Second moment over the shared offset.* Let M = M_j and phi_V = Bin(M, 1/2). For a vertex u of level j and a label h,
h - Y_u = x(h) - V - H with x(h) = h + floor(M/2) + floor(N/2) - floor(w_j/2). Choose the label h_j with
x_j := x(h_j) = floor(M/2) + a, where a is the left end of I; then h_j = floor(w_j/2) + a - floor(N/2) lies in
[floor(w_j/2) - ceil(sqrt N), floor(w_j/2) + ceil(sqrt N)], and h_j, h_j + D lie in the window because
w_j >= 8 sqrt(M+N) + 2L + 8. Put Q = E_V[gamma(x_j - V)^2]. The set {v : x_j - v in I} contains v = floor(M/2) - i for
0 <= i <= ceil(sqrt N). If M = 0, then V = 0 and Q = gamma(x_j)^2 >= (c_2/N)^2. If M >= 1, at least (1/2) min(sqrt N, sqrt M)
of these v lie in [0, M] and satisfy phi_V(v) >= c_6 (4M)^{-1/2}, with an absolute c_6 > 0 (estimate (a) for M >= 900, with
i <= 2 ceil(sqrt M); for M < 900 every v in [0, M] has phi_V(v) >= 2^{-900}, and there are at least floor(M/2) + 1 >= sqrt(M)/2
admissible i). Hence in all cases

    Q >= (1/2) min(sqrt N, sqrt M) c_6 (4M)^{-1/2} (c_2/N)^2 >= c_4 (M + N)^{-1/2} N^{-3/2} = lambda_j,     c_4 = c_6 c_2^2/4,

since min(sqrt(N/M), 1) >= (N/(M+N))^{1/2}.

*Standard configurations and the recursion.* As in 3.3, the standard configuration of level j is a vertex with two occupied
children, at labels h_j and h_j + D_j, carrying identical standard configurations of level j-1 (for the root, D_b and
x_b := h_b + floor(N_b/2) - floor(w_b/2) are chosen as a maximizer of |g_2^(b)| in Theorem O1 for Y'_R ~ Bin(N_b, 1/2), which
is possible because eta_b < c_*/N_b; as in 3.3 the label h_b lies in the window). For a standard vertex u of level j
let F_j(t; y) = A_j(y) + B_j(y) t be the expectation of the product of the negativities of its leaves, given its incoming type
t and its own shift Y_u = y; it depends only on j and y, and |B_j(y)| <= 1/2, |A_j(y)| <= 1, since F_j(+-1; y) is in [0,1].
For leaves, A_0 = 1/2 and B_0 = -1/2. The two children c, c' of a standard vertex of level j have shifts Y_c, Y_{c'}
(of the form V + H - const with a common V and i.i.d. H's), independent of y and exchangeable; put
kappa^{BB}_{j-1} = E B_{j-1}(Y_c) B_{j-1}(Y_{c'}) and kappa^{AB}_{j-1} = E A_{j-1}(Y_c) B_{j-1}(Y_{c'})
(= E A_{j-1}(Y_{c'}) B_{j-1}(Y_c)). Expanding the product of
A + B t_c and A' + B' t_{c'}, with t_c = 1 - chi(xi) + sigma(xi) t, xi = h_j - y, xi' = xi + D_j, and keeping the coefficient of t:

    B_j(y) = (kappa^{AB}_{j-1} + kappa^{BB}_{j-1}) (sigma(xi) + sigma(xi')) - kappa^{BB}_{j-1} Gamma_j(xi).

(For j = 1, kappa^{AB}_0 + kappa^{BB}_0 = -1/4 + 1/4 = 0.) Write k_j = kappa^{BB}_j. For a standard vertex u of level j
(a child of a standard vertex of level j+1), Y_u = V + H_u - const and xi = h_j - Y_u = x_j - V - H_u. Since the H's of the
two siblings are i.i.d. and independent of V, k_j = E_V[(E_H B_j(Y_u))^2] >= 0, and

    E_H B_j(Y_u) = (kappa^{AB}_{j-1} + k_{j-1}) (s_j(x_j - V) + s_j(x_j + D_j - V)) - k_{j-1} gamma_j(x_j - V),

where s_j(x) = E sigma^(j)(x - H) satisfies |s_j| <= eta_j (Theorem O1, remark) and |kappa^{AB}_{j-1}| + k_{j-1} <= 1/2 + 1/4.
So the error term e = (kappa^{AB}_{j-1} + k_{j-1})(s_j(x_j - V) + s_j(x_j + D_j - V)) has |e| <= (3/2) eta_j. Using
(a - e)^2 >= a^2/2 - e^2 with a = -k_{j-1} gamma_j(x_j - V) and taking E_V (so that E_V a^2 = k_{j-1}^2 Q_j):

    k_j >= (1/2) k_{j-1}^2 Q_j - (9/4) eta_j^2 >= (1/2) k_{j-1}^2 lambda_j - 4 eta_j^2.

By induction (k_0 = 1/4 = k^_0) and the hypothesis 4 eta_j^2 <= (1/4) k^_{j-1}^2 lambda_j, we get
k_j >= (1/2) k^_{j-1}^2 lambda_j - (1/4) k^_{j-1}^2 lambda_j = k^_j for j <= b-1.
At the root, h_b - Y_R = x_b - Y'_R, so c(S) = 2 E B_b(Y_R) = 2(kappa^{AB}_{b-1} + k_{b-1})(E sigma^(b)(x_b - Y'_R)
+ E sigma^(b)(x_b + D_b - Y'_R)) - 2 k_{b-1} g_2^(b)(x_b, D_b), hence
|c(S)| >= 2 k^_{b-1} c_*/N_b - 2 * (3/4) * 2 eta_b >= k^_{b-1} c_*/N_b by the hypothesis on eta_b. []

### 4.2 Proof of Corollary O4'

As in 3.4, ||G_+ - G_-||^2 >= c(S)^2 eps_0^{2^b}. Next log(1/k^_{b-1}) = 2^{b-1} log 4 + Sum_{j=1}^{b-1} 2^{b-1-j} log(4/lambda_j)
and log(4/lambda_j) <= log(4/c_4) + 2 log(M_j + N_j) <= log(4/c_4) + 4 log(S_j/S_{j-1}). As in 3.4,
Sum_{j=1}^{b} 2^{b-j} log(S_j/S_{j-1}) <= ((b+1)/2) log S_b, so log(1/k^_{b-1}) <= (b+1) log S_b + 2^b log(16/c_4). With
N_b <= S_b: -log c(S)^2 <= 2(b+2) log S_b + 2^{b+1} log(16/c_4) + 2 log(1/c_*), and eps_0^{2^b} >= S_b^{-d}. []

### 4.3 Relation to QLB

QLB's step is of the type of model M' (shared offsets V for the windows of the middle half, local offsets H, a root offset X;
Thue–Morse motifs of even order with M_0 != 0, for which the factor per level is of order (M N)^{-1/2} instead of
(M+N)^{-1/2} N^{-3/2}). The details differ (only the middle half shares V; the leaves are old words with clipped surrogate
scores; the observation also contains side reports), so Corollary O4' is not a theorem about QLB itself; but it shows that
the binary set with identical subtrees cannot be cancelled by the shared offsets, and the numerics recorded in the deep check of
QLB (`catalog/recheck/deep_check_N203_A.md`, Section 8: the leading (2,2)-term of one block equals
const J^{-1/2}(T_2 t_1)^{-1/2} t_1^{-1/2}, normalized constant 1.98–2.03) show that QLB's own estimate of this term is attained.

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

## 6a. Numerical check (evidence, not proof)

`code_A/check_O1.py` (output `code_A/check_O1.txt`): Thue–Morse motifs of order s = 2, 3, 4, shift Bin(N, 1/2),
N = 400, 1600, 6400, exact sums. max|g_1| N^{(s+1)/2} is constant (6.3; 68–70; 2030–2420), and max_{D >= 1}|g_2| behaves like
1.596 N^{-1/2} for even s (M_0 != 0) and like 7.7 N^{-1} for s = 3 (antisymmetric block, M_0 = 0 for all D), as Theorem O1
and its proof predict. `code_A/bnd.py`: for odd s all zeroth moments of the two-point arrays vanish and D = 1 is never a shift
with vanishing first moment. `code_A/check_typerule.py`: type rule of part 1 (now 30 random instances, b <= 3, rerun).
`code_A/check_O3prime.py`: the recursion of Section 4.1 (shared offsets, depth 2, random patterns in {-1,0,1}^{3 or 4},
random shift sizes and labels) agrees exactly with a brute-force evaluation of c(S) over all shifts, in 40 random cases.

## 7. Steps an auditor should attack

1. Theorem O1, the case distinction M_0 != 0 / M_0 = 0, and the estimate |nabla phi(y_1)| >= c_1/N.
2. Proposition O3: the recursion for B_j (independence of Y_I from the subtrees; identity of the two subtrees), and that the
   labels lie in the window. Proposition O3': the exchangeability of the siblings' shifts, the square
   k_j = E_V[(E_H B_j)^2], the lower bound Q_j >= lambda_j (the interval I on which |gamma| >= c_2/N, and the overlap with the
   bulk of V), and the treatment of the singleton terms through (a - e)^2 >= a^2/2 - e^2.
3. Corollary O4: the telescoping bound Sum_j 2^{b-j} log N_j <= (b+1) log S_b, and the hypotheses N_j <= w_j^2,
   w_j <= S_j/S_{j-1}, S_j >= S_{j-1}^2 (are they the right abstraction of "the shift stays in the window" and of Lemma O2?).
4. Whether model M captures enough of QLB to call this an obstruction to the method (Section 4).

## Errata after the audit (22 December 2026, 09:01 PT)

Audited text: everything above this line (md5 3e47ae20fe9c01bca982612e5ff6b1d4). No proof changes.

- **F1 (Corollaries O4 and O4').** Add S_0 >= 1; the last step of both proofs uses it. For S_0 < 1 the second inequality of O4 is false: b = 1, d = 0,
  sigma = (1,-1,-1,1), S_1 = 1, S_0 = 1/w_1, N_1 -> infinity (`blind_reconstruction_A2.md`, Section 4).
- **F2 (Proposition O3', Corollary O4').** Put M_b = 0, since the root has no shared offset. In Section 4.1(a) read t <= 2 sqrt N + 4.
- **F3 (Proposition O3, choice of (h_j, D_j)).** The D from the proof of O1 is not 0, because D = 0 would give |g_1| >= c_*/N_j at one of the two points used
  there, against the hypothesis on the singleton terms.
- **F4 (Section 4.3, differences to QLB).** Add: in QLB the numbers of hidden bits differ from vertex to vertex and the revealed bits add known displacements,
  so two siblings are not exchangeable once the report is fixed. The argument "the correlation is a square" is not proved for QLB itself.
- **F5 (Sections 3.4 and 4).** Read "the method certifies at most log T(n) <= ..." as "in the model the method cannot give a lower bound for log T(n)
  larger than ...". It is not an upper bound for T(n).
- **Improvement (blind reconstruction, Section 6; read by the recorder).** O4' holds with S_b^{-d-2(b+1)} in place of S_b^{-d-2(b+2)}. So the iteration in model M'
  gives at most (4+o(1)) (log n) log_2 log n in place of (6+o(1)) (log n) log_2 log n.
