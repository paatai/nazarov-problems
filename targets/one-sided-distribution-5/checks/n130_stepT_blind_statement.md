Curated by Paata Ivanisvili

# N130: removal of the outermost dyadic intervals of the exceptional sets (statement for a blind reconstruction)

Prove or refute the statement. Nothing about the proof is given here. Please do not open the folders `targets/one-sided-distribution-3` and `targets/one-sided-distribution-5` or other reports on N130.

## Setting

f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R); R_- = (-infinity,0); |S| is the Lebesgue measure of S; ||.|| is the norm of L^2(R); log is the natural logarithm.
A function F with ||F|| <= 1 *has the level m with (E,Sigma)*, where E, Sigma in R_- are measurable, if ||F 1_{R_- \ E}|| <= e^{-m} and ||F^ 1_{R_- \ Sigma}|| <= e^{-m}.
For a bounded function beta the operator beta(D) is given by (beta(D)g)^ = beta g^.

A result that may be used without proof (it is proved in another report of this project): there is an absolute constant C_A >= 1 such that the following holds. Let h in H^2(D) (Hardy space of the unit disc, normalized measure on the circle), ||h||_2 <= 1, let N >= 0 be an integer such that at most n of the coefficients h^(k), 0 <= k < N, are nonzero, let G be a measurable subset of the circle, |G| >= 1 - s, and int_G |h|^2 <= rho^2, 0 < rho <= 1. Then |h^(N)| <= e^{C_A(n+1)} rho^{1 - C_A s}.

## Claim

**(T)** There are absolute constants c_3 in (0,1), C_3 and M_2 such that the following holds. Let m >= M_2, 1 <= a, b <= m, Y >= m^3, let J >= 1 be an integer, and let F have the level m with (E,Sigma), where |E| <= a, |Sigma| <= b and E, Sigma are contained in (-2^{J-1} Y, 0). Put kappa = 1 + log(8m+1) and

  L = kappa J + (kappa^2 J a b m^2)^{1/3}.

If L <= c_3 m, then there is a continuous function beta: R -> [0,1], beta = 1 on [-Y/2, infinity), beta = 0 on (-infinity,-Y], which depends only on m and Y, such that F' = beta(D)[beta F] has the level m - C_3 L with (E cap (-Y,0), Sigma cap (-Y,0)).

If you find a proof only for another L (another power of J, of ab or of the logarithm), please state exactly what you get; this is also useful. The case without additivity (level c m in place of m - C_3 L, under the condition J a b log^2 m <= c m, J log m <= c m) is a weaker result that is useful, too.
