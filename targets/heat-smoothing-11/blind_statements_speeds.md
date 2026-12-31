Curated by Paata Ivanisvili

# Statements to be proved without hints (text NO_FIELD_AND_SPEEDS.md)

p > 2, phi(x) = |x|^{p-2}x. For a symmetric Markov semigroup e^{-tN} with invariant expectation E, a function with the levels lam_1 < ... < lam_L is f = Sum f_i, Nf_i = lam_i f_i, lam_1 > 0. c(L) = the largest c with E phi(f)Nf >= c lam_1 E|f|^p for all symmetric Markov semigroups (finite reversible chains, or diffusions on an interval with reflecting ends) and all real f with at most L levels.

S1. There are c_p, C_p > 0 with c_p (L log(eL))^{-(1-2/p)} <= c(L) <= C_p (log(eL))^{-2} for all L >= 1.

S2. There is C_p such that for every D >= 1 there is X with: for all x_1 >= X there is a finite sum f of eigenfunctions of N = -d^2+x d on [0,x_1] (reflecting ends, measure e^{-x^2/2}dx) with eigenvalues >= d = D x_1^2 and E phi(f)Nf <= (C_p/D) d E|f|^p.

S3. (May be used: for polynomials f on R^n without Hermite components of degree < d, ||e^{-tN}f||_p <= e^{-2dt/p}||f||_p, p >= 2, N the number operator of the standard Gaussian measure.) Let a in [0,oo)^n, N_a = Sum a_jN_j, and a.alpha >= d for all alpha in the Hermite support of f. Then ||e^{-tN_a}f||_p <= e^{-2dt/p}||f||_p. For every polynomial f != 0 the vector (E phi(f)N_jf/E|f|^p)_j lies in (2/p)(conv supp f^ + [0,oo)^n).

S4. On the cubes {-1,1}^n, E_if = (f(x)-f(x^i))/2, c > 0, are equivalent: (i) ||P_tf||_p <= e^{-cdt}||f||_p for all n, d, t >= 0 and all f with f^(S) = 0 for |S| < d; (ii) Sum a_iE phi(f)E_if >= c min{a(S): f^(S) != 0} E|f|^p for all n, f, a in [0,oo)^n; (iii) for all n and f != 0 there is a probability measure b on supp f^ with c b{S: i in S} <= E phi(f)E_if/E|f|^p for all i.

S5. Let 0 < alpha < 1. Suppose there is c > 0 such that ||e^{-t Sum|d_j|^alpha}F||_p <= e^{-cdt}||F||_p for all n, all real d > 0 and all F on the torus T^n with Sum|m_j|^alpha >= d on supp F^. Then S4(i) holds with some constant c' > 0. If the same is supposed for alpha = 1, then ||P_tf||_p <= exp(-c'dt/log(e/t))||f||_p on the cube, 0 < t <= 1, f^(S) = 0 for |S| < d.

S6. (May be used: for tau > 0 and 1 < r < 2 let w_tau be the Gaussian law on C^n = {y+i eta} with variances (e^{2tau}+1)/2 of y_j and (e^{2tau}-1)/2 of eta_j, N_tau(K) = (int|K|^r w_tau)^{1/r}, N*_tau(f) = sup{|E fK|: K entire, N_tau(K) <= 1}, E = standard Gaussian mean on R^n. Then log N*_tau(f) is convex in tau for every polynomial f, and N_tau(e^{-p tau N/2}G) <= ||G||_r for polynomials G, 1/p+1/r = 1.) Let p >= 2, f != 0 a polynomial on R^n, I_p(f) = Re E|f|^{p-2} conj(f) Nf/E|f|^p. Then ||e^{-tN}f||_p >= exp(-p t I_p(f)) ||f||_p for all t >= 0.

S7. On a finite reversible chain with generator -N let F > 0, p > 1. Then ||e^{-tN}F||_p >= exp(-t p^2/(4(p-1)) I_p(F)) ||F||_p, I_p(F) = E F^{p-1}NF/E F^p.

S8. Let p > 2, x_1 = (1/2)log(p-1), I_p(f) = E|f|^{p-2}f Nf/E|f|^p on the cube {-1,1}^n, N = number operator, P_t = e^{-tN}. Suppose there is c > 0 with E|h|^{p-2}h Nh >= c d E|h|^p for all n, d and all real h with h^(S) = 0 for |S| < d. Then ||P_tf||_p >= exp(-((t+x_1)/c) I_p(f)) ||f||_p for all n, all real f != 0 and all t >= 0. Conversely, if there is C with ||P_1f||_p >= exp(-C I_p(f)) ||f||_p for all n and all real f != 0, then the first inequality holds with some c > 0.
