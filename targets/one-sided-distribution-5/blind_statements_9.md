Curated by Paata Ivanisvili

# N130, ninth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). "f has the level M with (E,Sigma)": ||f|| <= 1, ||f 1_{R_- \ E}|| <= e^{-M}, ||f^ 1_{R_- \ Sigma}|| <= e^{-M}; E, Sigma in R_- measurable.

**Theorem Z.** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that the following holds. Let M >= M_0, r_0 >= M^3, let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
1. |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= r_0;
2. |E cap [-2D,-D]| <= cM and |Sigma cap [-2D,-D]| <= cM for all D >= r_0.
Then there are R <= C r_0 and a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/17 with (E cap (-2R,0), Sigma cap (-2R,0)).

**Corollary Z1.** Let sigma >= 1, f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M/200}, for which f has the level M and |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= M^3, we have (1+|E|)(1+|Sigma|) >= M/log^6 M.

**Black boxes that may be used.** The sixth text (Theorem S and its method; there 2. is replaced by: at most c D/M cells C_nu = [-nu-1/2,-nu+1/2], nu in [D/2,4D], satisfy |E cap C_nu| > cM/D); Theorem J and Proposition 8 of the third text; the end of the proof of Theorem K there, as quoted in blind_statements_6.md.
