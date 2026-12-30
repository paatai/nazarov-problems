Curated by Paata Ivanisvili

Blind statements, constructor H, fifth report (N055)

Let d >= 7 be an integer, 1 < s < d-1, K(v) = v|v|^{-s-1} on R^d. "Nice": mu >= 0 is a Borel measure on R^d with mu(B(x,r)) <= Cr^s for all x and all r > 0. "Reflectionless": as in Jaye-Nazarov (the s-Riesz transform of mu vanishes weakly against all Lipschitz functions with compact support and mu-mean zero).

S1. Let s > 5 be not an integer, s < d-1. Let mu != 0 be nice and reflectionless in R^d. Then R^{-g}mu(B(0,R)) -> infinity as R -> infinity, for every g < s/2+3/(2(s-2)).

S2 (weighted energies do not concentrate). Let s > 3, let n be an integer with s-1 < n <= s+1, n <= d, L an n-dimensional subspace of R^d, x_N the component of x orthogonal to L. Let C_0 >= 1, c_0 > 0. There are z in (0,1) depending only on n, s, C_0, c_0, and C_1 depending only on d, s, n, C_0, c_0, such that the following holds. Let T >= 1, let nu >= 0 be a measure on R^d with sup_{x,r} r^{-s}nu(B(x,r)) < infinity, let Omega be open and phi >= 0 a Lipschitz function with compact support in Omega, U_r(x) = int_{|x-y|<=r}|x-y|^{1-s}dnu(y). Suppose
 (w0) nu(B(x,r)) <= T^{C_0}r^s if phi(x) > 0, 0 < r <= 2;
 (w1) there is a vector field G on supp nu cap Omega with (1/2)int int_{|x-y|<=1}K(x-y).(X(x)-X(y))dnu dnu = -int G.X dnu for all Lipschitz X with compact support in Omega;
 (w2) int phi^2(1+U_2+|G|)dnu <= 1;
 (w3) int int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu dnu <= 1;
 (w4) int int_{|x-y|<=1}phi(x)^2|x_N-y_N|^2|x-y|^{-s-1}dnu dnu <= T^{-c_0}.
Then int phi^2U_r dnu <= C_1r^z for 0 < r <= 1.

May be used without proof (separate reports): (i) S2 of blind_statements_R4.md (thinness); (ii) S2 of blind_statements_H4.md; (iii) the case d <= 15 or s >= d-3 of S1.
