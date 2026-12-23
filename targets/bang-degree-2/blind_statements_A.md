Curated by Paata Ivanisvili

# Statements only (target `bang-degree-2`, problems N144 and N145): calculus of the Bang degree

Prove or refute each claim from this file alone. No proof is given here. (Version of 22 December 2026: parts marked (+) were added to the first version of 21 December; the other claims are unchanged, except that q > 0 is now required in Theorem 8.)

## Setting
- ||.|| is the sup norm on [0,1], f^{(j)} the j-th derivative. [NSV] = F. Nazarov, M. Sodin, A. Volberg, *Lower bounds for quasianalytic functions, I. How to control smooth functions?*, Math. Scand. 95 (2004), 59-79,
  arXiv:math/0208233.
- A: {1,2,...} -> (0,oo) is nondecreasing; M_0 = 1, M_j = A(1)...A(j). (So M is log-convex.) C_A = set of real f in C^oo[0,1] with ||f^{(j)}|| <= M_j for all j >= 0. In particular ||f|| <= 1.
- For real l >= 0 and an integer N >= 0: S_A(l,N) = sum of 1/A(j) over the integers j with l < j <= N (empty sum = 0).
- For theta > 0 and 0 < eps <= 1: N_A^{(theta)}(eps) = the largest integer N >= 0 with S_A(log(1/eps), N) < theta (= +oo if there is no largest one). N_A = N_A^{(e)}, e = 2.718...
- **Bang degree** of f in C_A, f not 0: n_f = N_A(||f||), as in [NSV, (1.6)]. Note that log(1/||f||) need not be an integer. Always n_f > log(1/||f||) - 1.
- A is **quasianalytic** if sum 1/A(j) = oo; then n_f is finite for all f in C_A, f not 0.
- A is **regular with constant g >= 0** if A(j) <= (j/i)^g A(i) for all integers 1 <= i <= j.
- C_{sA} (s > 0) is the class with A replaced by sA (M_j by s^j M_j); n^{(2A)} is the Bang degree in C_{2A}. Note that the Bang degree of h in C_{sA} is N_A^{(se)}(||h||).
- phi is a real-analytic diffeomorphism of [0,1] onto itself (analytic in a neighbourhood of [0,1]), kappa = max |phi'|. If phi is not x or 1-x, then kappa > 1.
- A nondecreasing A': {1,2,...} -> (0,oo) with products M'_j is **admissible** for (A, phi) if f o phi is in C_{A'} for every f in C_A. A **linear bound** holds for (A, phi, A') if there are C, C' with
  N_{A'}(eps) <= C N_A(eps) + C' for all eps in (0,1]. (Equivalently: n_{f o phi}, computed in C_{A'}, is at most C n_f + C' for all f in C_A, f not 0.)

## Claims, part I (N144)

**Theorem 1 (flat points).** Let N >= 1, f in C_A, y in [0,1], f^{(j)}(y) = 0 for 0 <= j < N. Put h_i = (1/e) sum_{i < j <= N} 1/A(j). Then for k = 1, ..., N: |f(x)| <= e^{-k} for all x in [0,1] with |x-y| <= h_{k-1}.
The conclusion remains true if the hypothesis f^{(j)}(y) = 0 (0 <= j < N) is replaced by: A(j+1) <= L A(j) for 1 <= j <= N, L >= 1, and |f^{(j)}(y)| <= (6L)^{-1} e^{j-N} M_j for 0 <= j <= N.

**Theorem 2 (zeros).** Let f in C_A, f not 0, l = log(1/||f||), let x_0 be a point with |f(x_0)| = ||f||, d = min(x_0, 1-x_0), and let f have N zeros in [0,1], counted with multiplicity (N finite). Then
(a) S_A(l, N) < (1+d) e. In particular N <= n_f if |f| attains its maximum at 0 or at 1. Moreover: (b) the multiplicity of each single zero is at most n_f; (c) in general N <= n_f + [l] <= 2 n_f, where [l] is the integer part of l.

**Theorem 3 (Remez inequality with the unrounded degree).** For every g >= 0 there is C = C(g) such that for every A that is regular with constant g, every f in C_A, f not 0, with n_f finite, every interval I in [0,1] and every
measurable E in I with |E| > 0: ||f||_I <= (C |I|/|E|)^{2(n_f + C)} ||f||_E.

**Theorem 4 (products).** For every g >= 0 there is C = C(g) such that for every A regular with constant g and all nonzero f, h in C_A with n_f, n_h finite: f h is in C_{2A}, f h is not 0, and
log(1/||f h||) <= C (n_f + n_h + 1). Hence n^{(2A)}_{fh} <= N_A^{(2e)}(e^{-C(n_f+n_h+1)}).

**Theorem 5 (quotients).** (a) Let A(j)/j =: a_j be nondecreasing with a_j -> oo. For 0 < b <= 1 put Q_b = 2/b + sum_{m>=1} (2/b)^{m+1} a_1^m/(a_1 a_2 ... a_m) (finite). If f, h in C_A, f not 0, and |h| >= b on [0,1], then
f/(Q_b h) is in C_{2A}, and its Bang degree there is at most N_A^{(2e)}(e^{-(n_f+1)}/Q_b).
(b) Let A(j) = j/r, 0 < r <= 1. There is an absolute constant C such that for f, h in C_A, f not 0, |h| >= b > 0 on [0,1], and r' = b r/C: b f/(C h) is in C_{A'} with A'(j) = j/r', and its Bang degree there is at most
e^{e/r'} (n_f + log(1/b) + C).
(c) The lower bound for |h| cannot be omitted: for A(j) = j, f = 1/2 and h_t = (x^2+t^2)/4, 0 < t < 1, are in C_A with Bang degrees bounded independently of t, but for every nondecreasing A' such that q_t = (f/h_t)/||f/h_t|| is in
C_{A'}, the Bang degree of q_t in C_{A'} is at least exp(c/t) for 0 < t < t_0, with absolute c, t_0 > 0.
(d) (+) Suppose (M_i/i!)^{1/i} <= H (M_k/k!)^{1/k} for 1 <= i <= k, with some H >= 1. If f, h in C_A, f not 0, |h| >= b on [0,1], 0 < b <= 1, then b f/(2h) is in C_{sA} with s = 2H/b, and its Bang degree there is at most
N_A^{(se)}((b/2) e^{-(n_f+1)}). For an arbitrary nondecreasing A the same holds with H = 1 and with A replaced by A^(j) = j max_{i<=j} A(i)/i in the target class C_{sA^} and in the bound (n_f is computed in C_A).

**Theorem 6 (derivatives).** (a) (from f' to f) Let f in C_A, f' not 0, and let n be the Bang degree of f'/A(1) in the class of the shifted weight A(.+1), n finite. Then n_f <= N_A(e^{-l}) with
l = max{ 0, 2(n+1) + log(4A(2)/A(1)), n+1 + log(8/A(1)) }.
(b) (+) (from f to f') Let f in C_A be not constant and w = max f - min f. Then the Bang degree of f'/A(1) in the class of the weight A(.+1) is at most N_A(e^{-l}) - 1 with l = 1 + max(0,log A(1)) + max(0,log(1/w)).

**Theorem 11 (linear combinations) (+).** Let m >= 2, f_1, ..., f_m in C_A, W = det( f_i^{(j-1)} )_{1<=i,j<=m} (Wronskian), ||W|| > 0. There is a constant C depending only on m and A(1), ..., A(m) such that for all real c_1, ..., c_m with
sum |c_i| = 1 the function g = sum c_i f_i is in C_A and log(1/||g||) <= 2^{m-1} ( max(0, log(1/||W||)) + C ), hence n_g <= N_A(exp(-2^{m-1}(max(0,log(1/||W||)) + C))).
Conversely ||W|| <= C ( min{ ||sum c_i f_i|| : sum |c_i| = 1 } )^{2^{1-m}}.

## Claims, part II (N145). Here phi is not x and not 1-x.

**Theorem 7 (algebra weights).** Let A be quasianalytic and M_{i+j}/(i+j)! >= (M_i/i!)(M_j/j!) for all i, j >= 0. Then some admissible A' has a linear bound if and only if sup_j A(j)/j < oo, if and only if sup_k (M_k/k!)^{1/k} < oo.

**Theorem 8 (a lower bound for every weight).** Let M = (M_j) be any sequence of positive numbers and phi a C^oo diffeomorphism of [0,1], not x or 1-x, kappa = max|phi'|. For every 0 < q < kappa and every C there is j >= 0 with
sup{ ||(f o phi)^{(j)}|| : f in C^oo[0,1], ||f^{(i)}|| <= M_i for all i } > C q^j M_j.
(+) If M_j = A(1)...A(j) with A nondecreasing, then this supremum is at least (kappa/e)^j M_j for every j >= 0.

**Theorem 9 (large weights).** (a) For every phi there is C_1 = C_1(phi) such that: if A is quasianalytic, A(j) >= C_1 j for all large j, and sup_j A(j)/j = oo, then no admissible A' has a linear bound.
(b) (+) If A is quasianalytic, A(j) >= c j for all large j with some c > 0, sup_j A(j)/j = oo, and kappa > e + 1/c, then no admissible A' has a linear bound.

**Theorem 10 (no dichotomy for general log-convex weights).** (a) (+) For every phi there is a quasianalytic A with sup_k (M_k/k!)^{1/k} = oo (so sup_j A(j)/j = oo) for which some admissible A' has a linear bound.
(b) There are phi (not x, 1-x) and a quasianalytic A with sup_k (M_k/k!)^{1/k} = oo and 0 < liminf_j A(j)/j < oo for which some admissible A' has a linear bound. One can take phi(x) = x + x(1-x)/10.

## Published results that may be used as black boxes
- [NSV], Lemma 2.1 and Corollary 2.3 (Bang's inequality) and the argument of Section 4 (Theorem B). Do not use [NSV, Theorem A] or [NSV, Theorem B] in the printed form: Theorem 2 and Theorem 3 are statements about exactly this point.
- Elementary facts: V. A. Markov's inequality, Landau's inequality, Cauchy's estimates, the formula of Faa di Bruno, Fekete's lemma, Jensen's formula.
- For comparison (Theorem 5): K. Groechenig, A. Klotz, *Norm-controlled inversion in smooth Banach algebras, II*, Math. Nachr. 287 (2014), 917-937, arXiv:1211.2974, Theorem 2.14; J. A. Siddiqi, *Inverse-closed Carleman algebras of infinitely
  differentiable functions*, Proc. Amer. Math. Soc. 109 (1990), 357-367, Theorem 3 (a log-convex Carleman class is closed under division iff (M_k/k!)^{1/k} is almost increasing; needed only for the comment that (d) is optimal).
- For comparison (Theorems 7, 8): J. F. Feinstein, H. Kamowitz, *Compact endomorphisms of Banach algebras of infinitely differentiable functions*, J. London Math. Soc. (2) 69 (2004), 489-502, arXiv:math/0205020, Theorems A, 1.2.

## What is NOT claimed
- It is not claimed that [NSV, Theorem A] (N <= n_f without condition on x_0) is false; only that S_A(l,N) < (1+d)e holds.
- For sums and linear combinations only Theorem 11 is claimed. Nothing is claimed for products in classes that are not regular.
- No criterion is claimed for general log-convex weights with liminf A(j)/j < C_1(phi); Theorem 10 gives examples only.
- No constant is claimed to be good.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Order of priority: 1, 2, 3, 4, 9, 10, 7, 8, 5, 11, 6. Numerics are evidence only.
