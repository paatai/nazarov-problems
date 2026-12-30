Curated by Paata Ivanisvili

# N129, line P: statements without proofs (for a blind reconstruction)

Notation. I is a bounded interval, E in I is measurable, |E| > 0. For a list Lambda of n real numbers (repetitions allowed) H_Lambda is the span of the functions x^r e^{i lambda x}, 0 <= r < multiplicity of lambda. A block is a set of consecutive
integers. T is the unit circle, Delta(x) = prod_{i<j}(x_j-x_i), Wr = Wronski determinant.

**Proposition 2.1.** Let V be a k-dimensional space of polynomials in one complex variable, f_1..f_k a basis, Wr(f_1..f_k)(z) = kappa prod_{s=1}^d(z-tau_s), kappa != 0. Then for all COMPLEX numbers x_1..x_k
  |det(f_i(x_j))| <= |kappa| |Delta(x)|/(0!1!...(k-1)!) prod_{s=1}^d max_{1<=l<=k}|x_l-tau_s|.
(May be used: E. Mukhin, V. Tarasov, A. Varchenko, J. Phys. A 41 (2008) 194017, Theorem 7.1; S. N. Karp, E. Mukhin, V. Tarasov, arXiv:2405.20229v2, Theorem 4.1; the Harish-Chandra-Itzykson-Zuber series.)

**Proposition 3.2.** Let F_1..F_k be nonzero polynomials whose sets of exponents lie in disjoint blocks A_1 < ... < A_k, min A_1 = 0, P = F_1+...+F_k, k >= 2, N = sum|A_j|. The Wronskian of F_1..F_k is kappa w^{N_0}prod_{s=1}^d(w-tau_s), tau_s != 0, d <= N-k.
Let alpha, beta, w_1..w_k in T, w_l different, |w_l-alpha| <= eps, eps(N_0+sum_s1/|alpha-tau_s|) <= 1/8. Then
  |P(beta)| <= 2.3 max_l|P(w_l)| ( sum_l prod_{j != l}|beta-w_j|/|w_l-w_j| ) prod_{s=1}^d max(1,|beta-tau_s|/|alpha-tau_s|).

**Lemma 4.1.** h|I| <= 5/2, b in I, beta = e^{ihb}, tau_1..tau_d in C\{0}, d >= 1, B >= 4: |{x in I: prod_s max(1,|beta-tau_s|/|e^{ihx}-tau_s|) > B^d}| < 4|I|/B.
**Lemma 4.2.** beta in T, tau_s in C\{0}, d >= 1, B >= 2: {u in [0,2pi): prod_s max(1,|beta-tau_s|/|e^{iu}-tau_s|) > B^d} has measure <= 4 arcsin(2/B).

**Theorem L.** Let h > 0, c real, A in Z the union of k >= 1 disjoint blocks, N = |A|, S = h(max A-min A), p(x) = sum_{m in A}c_me^{i(c+hm)x}, c_m complex. Then
  sup_I|p| <= 8(4|I|/|E|)^{N-k}( 15(N+S|I|)|I|/|E| )^{4(k-1)} sup_E|p|,   and for k = 1: sup_I|p| <= (4|I|/|E|)^{N-1}sup_E|p|.
No relation between h and |I| is assumed; if h|I| > 5/2 the left side may be replaced by sup_R|p|.

**Theorem L+.** Let Lambda be a list of n real numbers with spread S such that all but m_0 of its elements are different elements of c+hA, A as in Theorem L (N points, k blocks), c+hA in an interval of length S. Then for p in H_Lambda
  sup_I|p| <= (4|I|/|E|)^{N-k}( C(N+n+S|I|)|I|/|E| )^{4k+4m_0} sup_E|p|, C absolute.

**Theorem D.** Let Lambda be symmetric, lambda_j+lambda_{n+1-j} = c, n >= 2, and suppose that for some eps > 0 every real valued q != 0 in e^{-icx/2}H_Lambda has at most n-1 zeros (with multiplicity) in every open interval of length |I|+eps. Then
  sup_I|p| <= (49/60)^{1/2}(4|I|/|E|)^{n-1} sup_E|p| for all p in H_Lambda.
The hypothesis holds if Lambda is a union (as a list) of finitely many progressions, each symmetric to c/2, with steps < 2 pi/|I|.
(May be used: the exact interval theorem sup_I|p| <= (49/60)^{1/2}(4|I|/|J|)^{n-1}sup_J|p| for intervals J in I.)

Not claimed: (T4), i.e. the constant 4 up to e^{o(n)}, for all lists.

## Theorem Z (all lists, small sets)

A sum of order m is p(x) = sum_j P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j nonzero polynomials, m+1 = sum_j(1+deg P_j). H_Lambda = span of x^k e^{i lambda x}, k < multiplicity of lambda in the list Lambda. For a list Lambda and an interval I let m_* = max{|B|-1 : B a set of consecutive elements of
Lambda with (largest minus smallest element of B) < 3(|B|-1)/|I|}, m_* = 0 if there is no such B.

**Theorem Z.** There are absolute constants C, delta_0 > 0 such that for all n >= 1, all lists Lambda of n real numbers (repetitions allowed), all bounded intervals I, all measurable E in I with 0 < |E| <= delta_0|I| and all p in H_Lambda, with L = log(|I|/|E|),
  sup_I|p| <= (4|I|/|E|)^{n-1} exp( C m_* L^{-1/2} - (n-1-m_*)/200 ) sup_E|p|.
**Corollary Z1.** For all lists of n real frequencies: sup_I|p| <= ((4+eps(|E|/|I|))|I|/|E|)^{n-1}sup_E|p|, eps(delta) = O((log 1/delta)^{-1/2}) -> 0 as delta -> 0. (4 is best possible.)
**Corollary Z2.** If all gaps of Lambda are >= 3/|I| and |E| <= delta_0|I|, then sup_I|p| <= e^{-(n-1)/200}(4|I|/|E|)^{n-1}sup_E|p|.

**Key lemma.** Let E be a finite union of disjoint closed intervals [a_i,b_i], delta = |E|, G = (T+1)/(T-1), T(z) = prod(z-a_i)/(z-b_i), dw_E = 1_E 2dx/(pi delta sqrt(1-G^2)) (a probability measure). If q(z) = sum_{j=1}^N 1/(z-zeta_j), Im zeta_j <= 0, and c is real, then int log|q-c|dw_E <= log(4N/delta+2|c|).
**Removal step.** There is an absolute delta_1 > 0: if p has order m >= 1 and spread S >= 3m, b real, p(b) != 0, then for one of the two extreme frequencies lambda of p, q = p'-i lambda p satisfies q(b) != 0 and for all finite unions E in [0,1] of disjoint intervals, |E| <= delta_1:
  log|p(b)| - int log|p|dw_E <= log|q(b)| - int log|q|dw_E + log(4/|E|) - 1/100.
