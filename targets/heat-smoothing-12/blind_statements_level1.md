Curated by Paata Ivanisvili

# N213, heat smoothing on product spaces: input for a blind reader (level 1, statements only)

**Setting.** (Omega_i, nu_i), i <= n: arbitrary probability spaces; on the product E_i = integration in the i-th variable, N = sum_i (I-E_i), P_t = e^{-tN}. T_d = {f in L^p : all Efron-Stein components of order < d vanish} (complex valued f). The discrete cube {-1,1}^n with the uniform measure is the case of fair bits. p > 2; k >= 1 is the integer with 2^k < p <= 2^{k+1}; t_p = pi(p-2)/(2(p-1)^{1/2}).

**Theorem 1 (equivalence).** Let c_0 = c_0(p) be the largest c such that ||P_t f||_p <= e^{-cdt}||f||_p for all n >= d >= 1, all f in T_d on the cube and all t >= 0 (c_0 may be 0). Then the same inequality holds with c = c_0 (a) on every product of probability spaces, whatever the factors are (for example biased bits, uniformly in the bias); (b) on Poisson space, for the Ornstein-Uhlenbeck semigroup of the Poisson process (N = number operator, T_d = orthogonal to all chaoses of order < d).

**Theorem 2 (rate with logarithms, no hypercontractivity).**
(a) ||P_t f||_p <= e^{-d(t-t_p)}||f||_p for f in T_d and t >= t_p, on every product space.
(b) There is c_p > 0, independent of n, d and of the spaces, with ||P_t f||_p <= exp(-c_p d t/(1+log(1/t))^k)||f||_p for f in T_d, 0 < t <= 1. In particular, for 2 < p <= 4: Re E|f|^{p-2} conj(f) N f >= c'_p (d/log(ed)) E|f|^p.
(c) (a) and (b) hold on Poisson space with the number operator.

**Theorem 3 (cube, every p > 2).** For every p > 2 there is c_p > 0 with Re E|f|^{p-2}conj(f)Nf >= c_p d(1+log d)^{-2} E|f|^p for f in T_d on the cube. [The rate is known, L. Cortooms, December 2026; the task is a proof from the standard facts below.]

**May be used without proof.** Contractivity of symmetric Markov semigroups on L^p and in the sector |arg z| <= arctan(2(p-1)^{1/2}/(p-2)) (Liskevich-Perelmuter, Kriegler, Carbonaro-Dragicevic); hypercontractivity on the cube; fixed time smoothing on the cube (||P_1f||_p <= e^{-c(p)d}||f||_p, Mendel-Naor); the inequality of Stroock and Varopoulos; the variational formula of Donsker and Varadhan; the Efron-Stein decomposition; the L^p Poincare inequality.

**Task.** Prove Theorem 1, Theorem 2 and Theorem 3, or show that a statement is false or needs a further hypothesis. Order of importance: Theorem 2(b) for biased bits with a constant that does not depend on the bias; Theorem 1(a); then the rest.
