Curated by Paata Ivanisvili

# N130, tenth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0). "f has the level M with (E,Sigma)": ||f|| <= 1, ||f 1_{R_- \ E}|| <= e^{-M}, ||f^ 1_{R_- \ Sigma}|| <= e^{-M}.

Let r >= 1, Gamma a lattice in R x R^r, Gamma* = {g' : <g,g'> in Z for all g in Gamma}, g = (x_g,z_g); g -> x_g is injective on Gamma and on Gamma*. W_1, W_2 in R^r are compact convex sets with interior points, Lambda_1 = {x_g : g in Gamma, z_g in W_1}, Lambda_2 = {x_g : g in Gamma*, z_g in W_2}; different points of Lambda_i have a distance >= lambda_0, lambda_0 in (0,1].

**Theorem Q.** For every sigma >= 1 there is c = c(sigma) > 0 with the following property. For every sufficiently large M (depending on sigma, Gamma, W_1, W_2) there is a number r_*(M) >= M^4 (depending also on sigma, Gamma, W_1, W_2) such that the following holds. Let r_0 >= r_*(M), let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2 X <= e^{M/200}, and suppose that
1. dist(x, Lambda_1) <= sigma M/|x| for x in E, and dist(x, Lambda_2) <= sigma M/|x| for x in Sigma, if |x| >= r_0;
2. |E cap [l - lambda_0/4, l + lambda_0/4]| <= cM/|l| for l in Lambda_1, and |Sigma cap [l - lambda_0/4, l + lambda_0/4]| <= cM/|l| for l in Lambda_2, if l <= -r_0.
Then there are R <= C(sigma) r_0 and F with the level M/20 with (E cap (-2R,0), Sigma cap (-2R,0)) and ||F - f|| <= C(||f 1_{(-inf,-r_0)}|| + ||f^ 1_{(-inf,-r_0)}||).

**Corollary Q1.** Let f in L^2(R), and suppose that for a sequence M -> infinity 1. and 2. hold with r_0 = r_*(M) <= exp(M^{1/2}) and (1+|E|)(1+|Sigma|) <= M^{1/4}. Then f = 0.

**Black boxes that may be used.** The sixth text (the case of a lattice) and its method; Theorem J of the third text; Theorem 1 of one-sided-distribution-3 as quoted in blind_statements_7.md.
