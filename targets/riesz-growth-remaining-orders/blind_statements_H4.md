Curated by Paata Ivanisvili

Blind statements, constructor H, fourth report (N055)

Let d >= 5 be an integer, 1 < s < d-1, K(v) = v|v|^{-s-1} on R^d. "Nice": mu >= 0 is a Borel measure on R^d with mu(B(x,r)) <= Cr^s for all x and all r > 0. "Reflectionless": as in Jaye-Nazarov (the s-Riesz transform of mu vanishes weakly against all Lipschitz functions with compact support and mu-mean zero).

S1. Let s >= 6 be an integer and d >= s+2. Let mu != 0 be nice and reflectionless in R^d. Then R^{-g}mu(B(0,R)) -> infinity as R -> infinity, for every g < s/2+3/(s^2-7).

S2 (no concentration of energy in thin clusters). Let s > 3, let n be an integer with s-1 < n <= s+1, n <= d, let L be an n-dimensional subspace of R^d, N its orthogonal complement, x_N the N-component of x. Let C_0, c_0 > 0, Lambda_0 >= 1. There are z = z(n,s,C_0,c_0) in (0,1) and C_1 depending only on d, s, n, C_0, c_0, Lambda_0 with the following property. Let T >= 1 and let nu >= 0 be a measure on R^d with
 (e1) nu(B(x,r)) <= T^{C_0}r^s for |x| < 4, 0 < r <= 1;
 (e2) there is a vector field G on supp nu cap B(0,2) with |G| <= Lambda_0(1+1/nu(B(0,2))) and
   (1/2)int int_{B(0,4)^2} K(x-y).(X(x)-X(y))dnu(x)dnu(y) = -int G.X dnu for all Lipschitz X with compact support in B(0,2);
 (e3) nu(B(0,4))+int int_{B(0,4)^2}|x-y|^{1-s}dnu dnu <= Lambda_0;
 (e4) int int_{B(0,4)^2}|x_N-y_N|^2|x-y|^{-s-1}dnu dnu <= Lambda_0T^{-c_0}.
Then int int_{B(0,1)^2, |x-y|<=r}|x-y|^{1-s}dnu dnu <= C_1r^z for 0 < r <= 1.

May be used without proof (separate reports): (i) S2 of blind_statements_R4.md (thinness) and its second-level version; (ii) the case d <= 15 or s >= d-3 of S1.
