Curated by Paata Ivanisvili

# N130, seventh text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}. Q-Q = {x-y : x, y in Q}.

**Hypothesis SC(M, R, sigma, lambda, c).** sigma >= 1, 0 < lambda <= 1, c > 0, R >= (M/lambda)^4, lambda >= e^{-M/2}, and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2(X/R) <= e^{M/400};
2. if x, y in E and |x| >= R/8, then |x-y| <= sigma M/|x| or |x-y| >= lambda;
3. for x in E, |x| >= R/8, let Q(x) = {y in E : |y-x| < lambda}; then |Q(x)-Q(x)| <= c lambda^2/|x|;
4. 2. and 3. hold for Sigma.

**Theorem V.** For every sigma >= 1 there are c = c(sigma) > 0, M_0 = M_0(sigma) such that: if M >= M_0 and SC(M,R,sigma,lambda,c) holds, then there is a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/40 with (E cap (-2R,0), Sigma cap (-2R,0)).

**Theorem W.** Let sigma >= 1, f in L^2(R), and suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/400}, such that for some lambda >= M^{-1/20} and r_0 = exp(M^{1/2}):
- |x-y| <= sigma M/|x| or |x-y| >= lambda for x, y in E, |x| >= r_0, and the same for Sigma;
- every cluster Q(x), x in E (or x in Sigma), |x| >= r_0, is a union of at most M^{1/20} intervals of total length at most M^{1/20}/(|x| log|x|);
- (1+|E|)(1+|Sigma|) <= M^{1/4}.

Then f = 0.

**Black boxes that may be used.** (1) Lemma 1 of the sixth text: if F(y) = int_G g(u) e^{2 pi i u y} du with g in L^2(G), |G| = mu, B = ||F||, and ||F||_{L^2(Y,infinity)} <= eps <= B, Y, Z >= 0, then ||F||_{L^2(-Z,infinity)} <= 3 e^{20(Y+Z)mu} B^{1/10} eps^{9/10}.
(2) The third text (energy form, telescoping, the last steps of the proof of Theorem J).
(3) Theorem 1 of one-sided-distribution-3, condition (T1): there are absolute c_0, c_1 in (0,1) such that: if M' >= 1, a, b > 0, ||F|| <= 1, |E_0| <= a, |Sigma_0| <= b, int_{R_- \ E_0}|F|^2 <= e^{-2M'}, int_{R_- \ Sigma_0}|F^|^2 <= e^{-2M'}, J >= 1 + #{i >= 0 : |E_0 cap [-2^{i+1}a,-2^i a)| > 0}, J log(2+M') <= c_0 M', J a b log^2(2+M') <= c_0 M', then there is w : R -> [0,1] with w >= 1-e^{-c_1 M'} on {|x| <= c_1 M'/b} and int_{-b}^b |(wF)^|^2 <= e^{-2 c_1 M'}.

