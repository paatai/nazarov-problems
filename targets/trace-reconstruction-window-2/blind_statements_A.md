Curated by Paata Ivanisvili

# N203, window 2, constructor A: statements for a blind reconstruction (setting and claims only)

Logarithms are natural unless written log_2. C denotes absolute constants (possibly different).

## Setting
Deletion channel with deletion probability q in [0,1), p = 1-q: each letter of x in {0,1}^n is deleted independently with
probability q; the trace is the word of the retained letters in order. T(n,q,delta) = least N such that some (possibly randomized)
function of N independent traces equals x with probability >= 1-delta for every x in {0,1}^n.
X(n,q) = 1 + log n/(1 + log(1/q)) for q > 0, X(n,0) = 1.
For a set of ranks I = {l_1 < ... < l_k} let T_I be the product of the letters of the trace at the places l_1, ..., l_k (0 if the
trace is shorter than l_k), and E_x its expectation when the original word is x.

## Claims
**Theorem M.** There is an absolute constant C with log T(n,q,1/3) <= C (1-q)^{-1} (log n) X(n,q)^{1.55} for all n >= 2, 0 <= q < 1.
In particular log T(n,q,delta) <= C_{q,delta} (log n)^{2.55} for fixed q, delta in (0,1) and n >= 3.

**Proposition S.** There are absolute constants C, H such that for all n >= 2, 0 < q < 1 and x != y in {0,1}^n there is a set I of
at most 4^{ceil(log_2 Y) + H} ranks with |E_x T_I - E_y T_I| > exp(-C p^{-1}(log n) X^{1.55}). Here Y = 1 + (log n)/(1+log(1/q_*)),
q_* = max(q,1/n).

The proof changes two steps of the manuscript [UB2] "Uniform quasipolynomial-time trace reconstruction" (without named human
authors, 5 Oct 2026, DOI 10.83295/wutv-gb4e). In the notation of [UB2], for two words (Delta[P] = P(y) - P(x)):

**Proposition 5.1 (one multiscale step).** [UB2, Proposition 3.1] holds with e^{-5.84E} in place of e^{-7.98E}.

Its two new ingredients in abstract form:

**Lemma A.** Let |w| <= 2.0023, dmu = dt/(pi(1+(t-w)^2)) on R, let g,q: R -> [0,50] be measurable with int (g+q) dmu <= 1.002,
G = int g dmu, R = 2G/0.715. (i) For every real y with |y| <= 2.12 there are t, t' with t - t' = y, |t|, |t'| <= 2600,
g(t) + g(t') <= R. (ii) There is lambda in [-2.12, 2.12] with 2g(lambda) <= 5.79 and q(lambda) <= 5.79 - R - max(g(lambda), R).

**Lemma B.** Let F_1, F_2: R -> C be measurable with |F_1|, |F_2| <= U, 1 <= U <= e^{0.001E}, E >= 10^4, and let 0 < b <= 1 with
log(1 + 2.2/b) <= 0.001E. Suppose int_R log(U/|F_2 - F_1|) dmu <= 1.001E for a measure mu as in Lemma A. Then there are m in {1,2,3,4}, reals t_1,...,t_m in [-2600,2600] and signs s_r in
{1,-1} with |sum s_r t_r| <= b such that |prod F_2(t_r)^{(s_r)} - prod F_1(t_r)^{(s_r)}| >= e^{-5.8E}, where z^{(1)} = z,
z^{(-1)} = conj z.

**Lemma C (transfer without a factor n per letter).** Let 0 < q < 1, x != y in {0,1}^n, 1 <= k <= n, and
F(Z) = sum_{1<=i_1<...<i_k<=n} (prod_r y_{i_r} - prod_r x_{i_r}) Z_0^{i_1} prod_{r=1}^{k-1} Z_r^{i_{r+1}-i_r}. Let Z* be a point with
|Z_r*| < 1 and Re((1+Z_r*)/(1-Z_r*)) >= kappa > 0 for all r, and |F(Z*)| >= e^{-a}. Then
max_{1<=|I|<=k} |E_x T_I - E_y T_I| >= exp( -C (1 + q/(p kappa)) (a + k + sum_r log(1/(1-|Z_r*|))) ).
