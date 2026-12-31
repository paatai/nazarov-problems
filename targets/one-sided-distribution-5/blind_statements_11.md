Curated by Paata Ivanisvili

# N130, eleventh text: statements without proofs (for a blind reconstruction)

Notation as in blind_statements_10.md: Gamma a lattice in R x R^r (r >= 1), Gamma* its dual, g = (x_g,z_g), g -> x_g injective on Gamma and on Gamma*; W_1, W_2 compact convex with interior points; Lambda_1 = {x_g : g in Gamma, z_g in W_1}, Lambda_2 = {x_g : g in Gamma*, z_g in W_2}. "f has the level M with (E,Sigma)": ||f|| <= 1, ||f 1_{R_- \ E}|| <= e^{-M}, ||f^ 1_{R_- \ Sigma}|| <= e^{-M}.

**Lemma 1.** Let p >= 1, N_0, ..., N_r >= p^2 large, B = prod_i {0,...,N_i-1}, G in B with #(B \ G) <= 2^{-r-1} #B, Theta >= 1, m in Z^{r+1} with |m_i| <= Theta N_i. There are numbers tau(n), n in G, |tau(n)| <= (C Theta)^{(r+1)p}/#B, C absolute, with P(m) = sum_{n in G} tau(n) P(n) for all polynomials P that have a degree < p in each variable.

**Theorem Y1.** Let sigma >= 1 and let Gamma, W_1, W_2 be given. There are c > 0, C (depending on sigma, Gamma, W_1, W_2), and for every sufficiently large M a number r_*(M) >= M^4, such that the following holds. Let r_0 >= r_*(M), let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
1. dist(x, Lambda_1) <= sigma M/|x| for x in E, and dist(x, Lambda_2) <= sigma M/|x| for x in Sigma, if |x| >= r_0;
2. |E cap [-2D,-D]| <= cM and |Sigma cap [-2D,-D]| <= cM for all D >= r_0.
Then there are R <= C r_0 and a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/17 with (E cap (-2R,0), Sigma cap (-2R,0)).

**Corollary Y2.** Let log r_*(M) <= M^{1/2} for all large M. Let f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M/200}, for which f has the level M and 1. holds with r_0 = r_*(M), we have (1+|E|)(1+|Sigma|) >= M/(log^5 M log r_*(M)).

**Black boxes that may be used.** The sixth, ninth and tenth text and their methods; Theorem J and Proposition 8 of the third text; Theorem 1 of one-sided-distribution-3 as quoted in blind_statements_7.md.
