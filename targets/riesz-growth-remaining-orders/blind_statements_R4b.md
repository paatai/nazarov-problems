Curated by Paata Ivanisvili

# Blind statement, constructor R, supplement R4b (N055): thinness on the second level, integers s, all d

Self-contained. No other text is needed. (Asked: is the claim true? If yes, a proof; if not, where does it fail?)

## Setting

s >= 2 is an integer, d >= s+2, K(v) = v|v|^{-s-1} for v in R^d minus {0}. mu is a measure on R^d, mu != 0, with mu(B(x,r)) <= r^s for all x in R^d, r > 0. E = supp mu, and 0 in E. mu is reflectionless for the s-Riesz transform; this is used in the following (equivalent) form: for every n > 0 there is a vector q_n in R^d such that for all Lipschitz fields X : R^d -> R^d with compact support in B(0,n/2)
(LE) (1/2) int int_{|x|<n,|x'|<n} K(x-x').(X(x)-X(x')) dmu(x)dmu(x') = - int (q_n+F_n).X dmu,
F_n(x) = int_{|y|>=n}[K(x-y)-K(-y)]dmu(y).

For T > 0 put q = q_{T/8}, F = F_{T/8}, and
- M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu(y), t = (M/a)^{1/(s+1)}. (One has 0 < a <= C(s)/T.)
- **A** = int_{|y|>=T/8}|y|^{-s-1}[Id-(s+1)|y|^{-2} y y^tr]dmu(y): a symmetric d x d matrix, the derivative of F at 0. (Elementary: its eigenvalues are <= a, |F(x)-**A**x| <= C(s)a|x|^2/T for |x| <= T/16, and the trace of **A** on every subspace of dimension s+1 is >= 0.)
- p(x) = int_{|x-x'|<T/8}|x-x'|^{1-s}dmu(x').

*Data of the first level (these are hypotheses; their existence is not part of the claim).* Let 0 < eps_1 < eps_2 < eps_* < 1 and C_1 >= 1. Let L_1 be a subspace of R^d with dim L_1 = s+1 and **A**L_1 in L_1, N_1 its orthogonal complement (so **A**N_1 in N_1). x_{L_1}, x_{N_1}, q_{L_1}, q_{N_1} are orthogonal projections. Let b_1 in N_1 be a vector with **A**b_1 = -q_{N_1}, and suppose
(H1) |x_{N_1}-b_1| <= C_1T^{eps_1-1}r^2 for all r in [T^{eps_1}t,T^{1-eps_1}] and all x in E with |x| <= r.
Let lam a be the largest eigenvalue of **A** restricted to L_1. (So 0 <= lam <= 1, and all eigenvalues of **A** on L_1 lie in [-s lam a,lam a].) Suppose lam > 0, put
varpi = lam a, t_2 = (M/varpi)^{1/(s+1)} (>= t), T_2 = lam T^{1-3eps_1},
and suppose
(H2) lam T >= T^{eps_*}t_2.

## Claim (Theorem C)

There is e_2 = e_2(d,s,eps_*) > 0 such that for every eps_2 in (0,e_2] there is e_1 = e_1(d,s,eps_*,eps_2) > 0 such that for every eps_1 in (0,e_1] and every C_1 >= 1 there is T_0 = T_0(mu,d,s,eps_*,eps_2,eps_1,C_1) with the following property. If T >= T_0 and L_1, b_1 satisfy the hypotheses above for this T, then there are a subspace L_2 of L_1 with dim L_2 <= s and a vector b_2 in N_2 := {x in L_1 : x orthogonal to L_2} with

(C1) |x_{N_2}-b_2| <= T^{4eps_1}r^2/(lam T) for all r in [T^{eps_2}t_2,T_2] and all x in E with |x| <= r;
(C2) every x in E with |x| <= T^{eps_2}t_2 has a distance <= T^{5eps_1+2eps_2}t_2^2/(lam T) from L_2;
(C3) |q_{L_1}| <= T^{eps_2}varpi t_2;
(C4) int_{B(0,r/2)}p dmu <= T^{-c}varpi r^2mu(B(0,r)) for r in [T^{eps_2}t_2,T^{-eps_2}T_2], where c = c(eps_2) > 0.

In words: on the first level the support is close to an (s+1)-plane; if the largest eigenvalue of the exterior field on this plane is not too small, then in the ball B(0,t_2) the support is even close to an s-plane, with the thickness t_2^2/(lam T) (up to small powers of T), which is a power of T smaller than t_2.

*Weaker form, which is all that is used later:* for every eps > 0 (eps_2, eps_1 small depending on eps, eps_*) and all large T: E cap B(0,t_2) lies in the T^{eps}t_2^2/(lam T)-neighbourhood of an affine plane of dimension <= s. No positivity condition on (s,d) and no pointwise bound of the potential p are assumed.
