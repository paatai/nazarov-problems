Curated by Paata Ivanisvili

# N130, eighth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}.

**Hypothesis SB(M, r_0, sigma, lambda, n, c).** sigma >= 1, e^{-M/2} <= lambda <= 1, n >= 1, c > 0, r_0 >= (M/lambda)^4, and
1. f has the level M with (E,Sigma); E, Sigma in (-X,0), log_2(X/r_0) <= e^{M/400};
2. if x, y in E and |x| >= r_0, then |x-y| <= sigma M/|x| or |x-y| >= lambda;
3. for x in E, |x| >= r_0, the cluster Q(x) = {y in E : |y-x| < lambda} is a union of at most n intervals (up to a null set);
4. |E cap [-2D,-D]| <= c lambda/n for all D >= r_0/2;
5. 2., 3., 4. hold for Sigma.

**Theorem X.** For every sigma >= 1 there are c = c(sigma) > 0, C = C(sigma), M_0 = M_0(sigma) such that: if M >= M_0 and SB(M,r_0,sigma,lambda,n,c) holds, then there are R <= C r_0 and a smooth function a (a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity), 0 <= a <= 1) such that F = (1-a(D))[(1-a)f] satisfies ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and F has the level M/120 with (E cap (-2R,0), Sigma cap (-2R,0)).

**Theorem Y.** Let sigma >= 1, f in L^2(R), and suppose that for a sequence M -> infinity f has the level M with sets E, Sigma in (-X,0), log_2 X <= e^{M/400}, such that for some lambda >= M^{-1/20} and r_0 = exp(M^{1/2})
- |x-y| <= sigma M/|x| or |x-y| >= lambda for x, y in E, |x| >= r_0; every cluster Q(x), |x| >= r_0, is a union of at most M^{1/20} intervals; the same for Sigma;
- |E cap [-2^{i+1},-2^i]| <= M^{1/20}/i and |Sigma cap [-2^{i+1},-2^i]| <= M^{1/20}/i for all i with 2^i >= r_0/4;
- (1+|E|)(1+|Sigma|) <= M^{1/4}.

Then f = 0.

**Black boxes that may be used.** The seventh text (Theorem V, where 3., 4. are replaced by |Q(x)-Q(x)| <= c lambda^2/|x| for every cluster, and its method), Lemma 1 of the sixth text, Theorem 1 of one-sided-distribution-3 (condition (T1)) as quoted in blind_statements_7.md.
