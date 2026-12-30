Curated by Paata Ivanisvili

# N129, lists with large gaps, second text (constructor C): Setting and Claims for a blind reconstruction

## Setting
A *sum* is p(x) = sum_j P_j(x)e^{i mu_j x} with different real mu_j and nonzero complex polynomials P_j. Its *exact list* contains mu_j with multiplicity 1+deg P_j; if it has m+1 elements, p has *order* m. S = max mu_j - min mu_j. For a list Lambda of real numbers (repetitions allowed) H_Lambda is the
span of x^k e^{i lambda x}, 0 <= k < multiplicity of lambda. A *block* of lambda_1 <= ... <= lambda_n is a sublist B = (lambda_i,...,lambda_j), |B| = j-i+1, spread(B) = lambda_j-lambda_i.
Efin: finite unions E of disjoint closed intervals [a_i,b_i] of positive length in [0,1]. With Phi(z) = prod(z-b_i)/(z-a_i), G = (1+Phi)/(1-Phi), e = |E|/2, the *canonical measure* is dw_E = 1_E dt/(pi e sqrt(1-G(t)^2)). D_E(p;b) := log|p(b)| - int log|p|dw_E  (p(b) != 0).

*May be quoted.* (Q1) G is rational, real on R, maps the upper half plane H into H, G(z) = z/e+O(1) at infinity, |G| <= 1 on R exactly on E, |{t in R: G(t) in A}| = e|A|; w_E is a probability measure; int log|t-z|dw_E(t) >= log(|E|/4) for all complex z. (Q2) Nazarov's lemma: sup_J|p| <= (316|J|/|F|)^m sup_F|p|, p of order m,
F in J measurable. (Q3) For intervals J in I: sup_I|p| <= n P_{n-1}(2|I|/|J|-1)sup_J|p| (P = Legendre polynomial, n = m+1). (Q4) p has at most m+Sl/(2pi) zeros in a vertical strip of width l; if all gaps of Lambda are <= pi/l, every nonzero p in H_Lambda (n = m+1 elements) has at most m zeros in such an open strip.
(Q5) Goluzin's inequality for univalent functions. (Q6) If q has k >= 2 different frequencies, nu terms (order nu-1), spread S, there are nu-k complex numbers t_s and a real c such that for real a != b, |a-b| <= 1, a not in {t_s}, 0 < rho <= 1:
|q(b)| <= max_{|z-a|<=rho}|e^{-icz}q(z)| (e(S+4nu)/((k-1)rho))^{k-1} prod_s max(1,|b-t_s|/|a-t_s|). (Q7) Let gaps of Lambda be <= 2.19/|I|. Then sup_I|p| <= n max_J max_q |q(x)|/sup_J|q| sup_E|p| over intervals J of length >= |E| (one-sided position), q in H_Lambda with n-1 zeros in J.

## Claims
**B.** For every eta > 0 there is K(eta) such that for p of order m >= 1 with S >= K(eta)m and real b with p(b) != 0 one of the two extreme frequencies lambda has: p~ = p'-i lambda p satisfies |p~(b)| >= (S/2)|p(b)| and, for ALL E in Efin,
D_E(p;b) <= D_E(p~;b) + log 2 + (1+delta)arcosh(1/delta) - sqrt(1-delta^2) + eta, delta = |E|. The constant (without eta) is <= log(4/delta)-0.23 for all delta in (0,1].

**C.** Lambda with m+1 >= 2 elements and all gaps <= 0.65: (i) if q in H_Lambda has m zeros t_k in (0,1], then |q(x)| >= |q(0)|prod|x-t_k| for x in [0,1]; (ii) D_E(p;0) <= m log(4/|E|) for all E in Efin, p in H_Lambda, p(0) != 0.
(iii) If all gaps are <= 0.65/|I| (I a bounded interval), then sup_I|p| <= (4|I|/|E|)^m sup_E|p| for all measurable E in I, |E| > 0.

**E.** For delta_0, eps in (0,1) there are K, kappa_0 > 0, kappa_1(q) > 0 (q in N) depending on delta_0, eps, and for every q_max an n_0, such that for n >= n_0: if every block B with |B| >= eps n of a list Lambda of n real numbers has one of the properties
(W) spread(B) >= K|B|/|I|; (G) all gaps in B <= 0.65/|I|; (F) at most kappa_0n different elements; (A) for some q <= q_max, q intervals of length <= kappa_1(q)n/|I| contain all but at most kappa_0n elements of B;
then sup_I|p| <= e^{C eps n}(4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I with |E| >= delta_0|I| and all p in H_Lambda; C absolute.

**E1.** There are absolute K_1, eta_1, c_1 > 0: if every block with |B| >= max(2,eta_1n) has spread(B) >= K_1|B|/|I|, then sup_I|p| <= e^{-c_1(n-1)}(4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I, |E| > 0.

**F.** g(delta) = arcosh(2/delta-1). With the gaps mu_j of Lambda, N = sum_j max(0,ceil(mu_j|I|/2.19)-1), delta = |E|/|I| < 1: sup_I|p| <= (n+N)^2e^{(n-1+N)g(delta)}sup_E|p|.

**G.** There are absolute c, C > 0: if eps = |I\E|/|I| <= c, then sup_I|p| <= n^4 exp(C(n-1)sqrt(eps)+C eps S|I|)sup_E|p| for all sums with n terms and spread S.
