Curated by Paata Ivanisvili

# Blind statement, constructor S3 (N055, s = 3, codimension one): a stationary measure on R^4 whose density decays like r^{-3/4} is zero

Self-contained. (Asked: is Theorem S3 true? If yes, a proof; if not, where does it fail?)

## Setting

N = 4, s = 3, m = 1/4. K(x) = x|x|^{-4} on R^4; B(p,r) open balls. Measures are non-negative Radon measures on R^4. Lip_0 = Lipschitz maps with compact support.
Radial square function: Phi in C_c^infinity((1/2,4)), 0 <= Phi <= 1, Phi = 1 on [1,2]; F_r[nu](y) = r^{-3} int Phi(|y-z|/r) dnu(z); U_r[nu] = -r d/dr F_r[nu]. chi in C_c^1(B(0,2)), 0 <= chi <= 1, chi = 1 on B(0,1); chi_R = chi(./R).

## Theorem S3

Let nu be a measure on R^4 such that
(i) (stationary) int int K(x-z).(X(x)-X(z)) dnu(x) dnu(z) = 0 for all X in Lip_0(R^4;R^4);
(ii) (growth) there are C_0 and A < 1 with nu(B(p,r)) <= C_0 rho^{2+m} (r/rho)^{3-A} for |p| <= rho, 0 < r <= rho, rho >= 1;
(iii) (small scales, qualitative) int int_0^1 |U_r[chi_R nu]|^2 (dr/r) chi_R dnu < infinity for every R >= 1.
Then nu = 0.

(By (ii) the integral in (i) converges absolutely. In particular nu(B(0,rho)) <= C rho^{9/4} for rho >= 1.)

## Fact that may be used without proof

(F) There are absolute constants beta in (0,1/4] and C such that for every measure nu on R^4 with (i) and (ii), all p in R^4 and 0 < r <= R
theta(p,r) <= C D_p(R) (R/r)^{1-beta}, where theta(p,r) = r^{-3} nu(B(p,r)), D_p(R) = sum_{i>=0} 2^{-i} theta(p,2^i R).
(It is part of another text with its own checks. If you can avoid it, say so.)

## Remarks

Published papers may be used (for example B. Jaye, F. Nazarov, Reflectionless measures for Calderon-Zygmund operators I, II; S. Eilertsen, J. Funct. Anal. 185 (2001)). Smaller values of m than 1/4 in (ii) give a weaker theorem; if you can only do m < m_0 with some m_0 in (2/9,1/4], that is still enough for the application and should be reported.
