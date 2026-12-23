Curated by Paata Ivanisvili

# Statements (target reflectionless-growth-3, constructor A; problem N060)

Statements only. Prove or refute each of them from the definitions below. The constructor's report and the hints file are not to be read before the reconstruction is finished.

## Definitions

Let 0 < beta < 1, k(t) = sign(t) |t|^{-beta} for t != 0, k(0) = 0.

- A locally finite positive Borel measure nu on R has restricted growth if int (1+|t|)^{-1-beta} dnu(t) < infinity. For compactly supported Lipschitz g, psi put H_{g,psi}(t,tau) = (1/2) [ g(tau) psi(t) - psi(tau) g(t) ] and B_nu(g,psi) = double integral of k(t-tau) H_{g,psi}(t,tau) dnu(t) dnu(tau). nu is k-reflectionless if it has restricted growth and, for every compactly supported Lipschitz g with int g dnu = 0,
  B_nu(g,psi) + int ( int k(t-tau) g(tau) dnu(tau) ) (1 - psi(t)) dnu(t) = 0,
  where psi is compactly supported, Lipschitz and equal to 1 near supp g (the value does not depend on psi).
- You may use without proof the following criterion. If nu = sum_j w_j delta_{p_j}, w_j > 0, with distinct points p_j without finite accumulation point, and nu has restricted growth, then nu is k-reflectionless if and only if
  sum_j w_j [ k(p_i - p_j) - k(p_{i'} - p_j) ] = 0 for all i, i' (these sums converge absolutely).
- You may also use: a nonzero finite k-reflectionless measure is a single atom.
- An increasing affine map is x -> a + b x with b > 0. The image of a k-reflectionless measure under such a map is k-reflectionless.
- For d >= 2, s in (d-1,d), beta = s-d+1: the measure m_{d-1} (x) nu on R^d (Lebesgue measure on R^{d-1} times nu) is reflectionless for the s-Riesz transform if and only if nu is k-reflectionless (known; you may use it).

## Theorem 1 (half-lines: complete description of the discrete case)

Let w = (w_0, w_1, w_2, ...) be a sequence of positive numbers.

(a) If sum_j w_j = infinity, then there are points p_0 < p_1 < p_2 < ... with p_j -> infinity such that sum_j w_j delta_{p_j} is k-reflectionless. If sum_j w_j < infinity, there are no such points.

(b) The points are unique up to an increasing affine map: if sum_j w_j delta_{p_j} and sum_j w_j delta_{q_j} are both k-reflectionless, with p_0 < p_1 < ... -> infinity and q_0 < q_1 < ... -> infinity, then there are a in R and b > 0 with q_j = a + b p_j for all j.

(c) Denote by P(w) = (P_j(w))_{j >= 0} the solution of (a) with P_0(w) = 0 and P_1(w) = 1. If w^{(n)} and w are positive sequences with infinite sums and w^{(n)}_j -> w_j for every j, then P_j(w^{(n)}) -> P_j(w) for every j.

(d) For n >= 1 let (x^{(n)}_0 < ... < x^{(n)}_n) be the unique solution of sum_{j <= n, j != i} w_j k(x_i - x_j) = x_i, i = 0, ..., n (existence and uniqueness are part of the claim). If sum_j w_j = infinity, then for every i >= 0
  (x^{(n)}_{i+1} - x^{(n)}_i) / (x^{(n)}_1 - x^{(n)}_0)  >=  P_{i+1}(w) - P_i(w)  for every n >= i+1, with convergence as n -> infinity.

So (w, a, b) -> sum_j w_j delta_{a + b P_j(w)} is a bijection from the set of triples (w, a, b), w a positive sequence with infinite sum, a in R, b > 0, onto the set of all k-reflectionless measures whose support is an infinite set, bounded below, without finite accumulation points.

## Theorem 2 (the whole line: existence)

Let (w_j), j in Z, be positive numbers with sum_{j<0} w_j = sum_{j>0} w_j = infinity. Then there are points ... < p_{-1} < p_0 < p_1 < ... with p_j -> +infinity as j -> +infinity and p_j -> -infinity as j -> -infinity such that sum_j w_j delta_{p_j} is k-reflectionless.

## Corollary 3

Let d >= 2, s in (d-1,d), let L be a hyperplane in R^d with unit normal v, and let w_0, w_1, ... be positive numbers with infinite sum. There are 0 = p_0 < p_1 < ... -> infinity such that sum_j w_j H^{d-1}|_{L + p_j v} is reflectionless for the s-Riesz transform, and the sequence (p_j) is unique up to multiplication by a positive constant.
