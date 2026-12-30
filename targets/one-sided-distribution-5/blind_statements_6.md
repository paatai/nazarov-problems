Curated by Paata Ivanisvili

# N130, sixth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}. The *cell* of the integer nu >= 1 is C_nu = [-nu-1/2, -nu+1/2].

**Hypothesis LB(M, r_0, sigma, c).** sigma >= 1, c in (0,1), r_0 >= M^3 and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2 X <= e^{M/200};
2. |x| dist(x,Z) <= sigma M for all x in E and all x in Sigma with |x| >= r_0;
3. for every D = 2^i >= r_0 at most c D/M integers nu in [D/2,4D] satisfy |E cap C_nu| > c M/D, and the same for Sigma.

**Lemma 1.** Let G in R, |G| = mu < infinity, F(y) = int_G g(u) e^{2 pi i u y} du with g in L^2(G), B = ||F||, Y >= 0, and ||F||_{L^2(Y,infinity)} <= eps <= B. Then ||F||_{L^2(-1,infinity)} <= 3 e^{20(Y+1)mu} B^{1/10} eps^{9/10}.

**Theorem S.** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that: if M >= M_0 and LB(M,r_0,sigma,c) holds, then there are R <= C r_0, sets E_0, Sigma_0 in (-2R,0) with |E_0| <= |E cap (-2R,0)| + 1, |Sigma_0| <= |Sigma cap (-2R,0)| + 1, and F which has the level M/20 with (E_0,Sigma_0) and satisfies ||9F - f|| <= C ( ||f 1_{(-inf,-r_0)}|| + ||f^ 1_{(-inf,-r_0)}|| ).

**Theorem T.** Let sigma >= 1, kappa >= 3, f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma, r_0 with LB(M,r_0,sigma,c(sigma)), r_0 <= M^kappa and (1+|E cap (-C r_0,0)|)(1+|Sigma cap (-C r_0,0)|) <= M/log^6 M, C = 2C(sigma). Then f = 0.

**Corollary U.** Let K, sigma >= 1 and f in L^2(R), ||f|| <= 1. Suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/200}, such that |x| dist(x,Z) <= sigma M for x in E or x in Sigma with |x| >= M^3, |E cap [-2^{i+1},-2^i]| <= K/i and |Sigma cap [-2^{i+1},-2^i]| <= K/i for i >= 1, and |E cap (-2,0)|, |Sigma cap (-2,0)| <= K. Then f = 0.

**Black boxes that may be used.** (1) Theorem J of the third text: if f has the level m with (E,Sigma), R >= m^2, E, Sigma in (-X,0) with log_2(X/R) <= e^{m/50}, m large, and no two points x, y of E (or of Sigma) with x <= -R/2 satisfy delta m/|x| <= |x-y| <= m^3/|x| (delta > 0 a certain absolute constant), then there is F with ||F|| <= 1, the level m/6 with (E cap (-2R,0), Sigma cap (-2R,0)) and ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||.
(2) The end of the proof of Theorem K of the third text: if F_M (M -> infinity along a sequence) have the levels cM with sets in (-M^kappa,0) whose measures satisfy (1+|E|)(1+|Sigma|) <= M/log^5 M, and F_M -> g in L^2, then g = 0.

