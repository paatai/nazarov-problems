Curated by Paata Ivanisvili

# N130, fifth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). A function F with ||F|| <= 1 *has the level m with (E,Sigma)* (E, Sigma in R_- measurable) if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}. A >= 1 is a large absolute constant that you may choose; delta_1 := 10^{-6}/A.

**Theorem P (deletion with an additive loss).** There are absolute constants M_0, C_P such that the following holds. Let M >= M_0, M^{-1} log^4 M <= omega <= delta_1 M, k = ceil((A omega M)^{1/2}), h = ceil(M/(9k))+2, r_0 >= M^3, R = 4^h r_0. Let f have the level M with (E,Sigma), E, Sigma in (-X,0), log_2(X/r_0) <= e^{k/2}, and suppose that there are no x, y in E and no x, y in Sigma with |x| >= r_0/4 and omega/|x| <= |x-y| <= M^3/|x|.
Then there is F with ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, that has the level M-C_P k with (E cap (-2R,0), Sigma cap (-2R,0)). (The text has C_P = 35 and F = (1-a(D))[(1-a)f] with a smooth function a, a = 1 on (-infinity,-1.51R], a = 0 on [-1.49R,infinity).)

**Critical scales.** Let c_Q > 0 be a small absolute constant. An integer i with 2^i >= M^3 is N-critical (for E, Sigma, M) if there are x, y in E, or x, y in Sigma, with 2^i <= |x| < 2^{i+1} and c_Q M/((N+1)^2 |x|) <= |x-y| <= M^3/|x|.

**Theorem Q.** Let f in L^2(R), ||f|| <= 1, and suppose that for a sequence M -> infinity there are an integer N >= 0 and E, Sigma in (-X,0), log_2 X <= e^{M^{1/2}}, such that f has the level M with (E,Sigma), all N-critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 0 if N = 0), and (N+1)^2 (J+(N+1)^2) (1+|E|)(1+|Sigma|) <= M/log^5 M. Then f = 0.

**Corollary R.** Let 0 < theta < 1 and let f in L^2(R), f not 0, ||f|| <= 1. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0), log_2 X <= e^{M^{1/2}}, for which f has the level M with (E,Sigma) and (1+|E|)(1+|Sigma|) <= M^{1-theta}, there are at least M^{theta/4}/log^2 M integers i with 2^i >= M^3 such that E or Sigma contains x, y with 2^i <= |x| < 2^{i+1}, c_Q M^{1-theta/2}/|x| <= |x-y| <= M^3/|x|.

For Theorem Q you may use the following statement (T) (it is derived in the text from Section 6 of `targets/one-sided-distribution-3/constructor_A.md`) and Theorem 1 of that text, condition (T1) (see blind_statements_3.md, Theorem K).

**(T)** There are absolute constants c_3 in (0,1), C_3, M_2 such that the following holds. Let m >= M_2, let F have the level m with (E',Sigma'), |E'| <= a, |Sigma'| <= b, 1 <= a, b <= m, Y >= m^3, and let J' >= 1 be an integer with E', Sigma' in (-2^{J'-1}Y,0). Let kappa = 1+log(ceil(8m)) and L = kappa J' + (kappa^2 J' a b m^2)^{1/3}. If L <= c_3 m, then there is a function beta: R -> [0,1], beta = 1 on [-Y/2,infinity), beta = 0 on (-infinity,-Y], such that F' = beta(D)[beta F] has the level m-C_3 L with (E' cap (-Y,0), Sigma' cap (-Y,0)).
Multiplication by beta moves frequencies by at most C m log m/Y, up to an operator of the norm e^{-8m}; multiplication by the function 1-a of Theorem P moves frequencies by at most 1/128, up to e^{-3M}.

Hints (optional). (1) Measure all errors relative to the content c(r) = sup ||sigma(D)(rho f)|| over smooth rho, sigma that live on (-infinity,-r]: in the energy density of the content each noise term contains one factor c(r). (2) The transforms of the clusters are small on a half-line; use the harmonic measure of a slit disc. (3) Prove c(4r)^2 <= e^{Ck-M} c(r) + e^{-20k} c(r)^2 and iterate.
