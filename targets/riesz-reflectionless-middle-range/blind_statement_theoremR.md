Curated by Paata Ivanisvili

# Statement for a blind reader: a condition under which there is no nonzero reflectionless measure (d = 3, 1 < s < 2)

Please prove or refute Theorem R. Do not open the folders `targets/riesz-reflectionless-middle-range/`, `n047_R10_audit_version/`, nor any report on them. Work from this statement; general literature may be used with precise citations.

**Definitions.** 1 < s < 2, K(v) = v|v|^{-s-1} for v in R^3. A positive measure mu on R^3 with mu(B(x,r)) <= r^s for all x and all r > 0 is *reflectionless* if int R_s(f mu) dmu = 0 (in the usual symmetric sense) for all Lipschitz f with compact support and int f dmu = 0. Sym_{y,z} F(y,z) = (F(y,z)+F(z,y))/2. All functions are Borel; Y is vector-valued, Phi is scalar.

**Theorem R (d = 3).** Let 1 < s < sigma < 2, s < D < (2+2s)/3, A = 3D, b_0 = A-2 sigma. (Here A-2s = 3D-2s lies in (s,2).) For distinct points x_1, x_2, x_3 != 0 with |x_1| <= |x_2| <= |x_3| = R and distances r_1 <= r_2 <= r_3 let MM be (for some eta > 0, s <= e_0 < sigma, theta > s, 0 <= tau < A-2s): R^{-b_0}(r_1r_2)^{-sigma}(r_1/r_2)^eta if |x_2| >= R/8 and |x_1| >= R/16; R^{-A}(R/|x_1|)^tau(R/|x_2-x_3|)^{e_0} if |x_2| >= R/8 and |x_1| < R/16; R^{-theta}|x_2|^{theta-A}q if |x_2| < R/8, with q = (|x_2|/|x_1-x_2|)^{e_0} if |x_1| >= |x_2|/8 and q = (|x_2|/|x_1|)^tau otherwise.
Suppose that b(x;y,z) = Sym_{y,z}(G_2+G_5), G_2 = Y(y,z).[K(y-x)-K(z-x)], G_5 = Phi(x,y;z) = -Phi(y,x;z), |G_2|, |G_5| <= C MM, b continuous in (y,z) for distinct points, and that there is a continuous h(x,y) > 0 with int int [b(x;y,z)-h(x,y)h(x,z)]rho(y)rho(z)dydz >= 0 for all x != 0 and all rho in C_c(R^3 minus {0,x}). Then the only reflectionless mu >= 0 with mu(B(x,r)) <= r^s is 0.

**Allowed facts** (paper/reflectionless-cubic-identity, final; Theorem on small balls and the main proposition there). Let mu be reflectionless with mu(B(x,r)) <= r^s, d = 3, 1 < s < 2.
(F1) For mu-almost every x and every t < 2: mu(B(x,r)) = o(r^t) as r -> 0.
(F2) For every sigma in (s,2), all R > 0 and all p in R^3: int_{B(p,R)} int_0^{8R} (r^{-sigma}mu(B(y,r)))^2 dr/r dmu(y) <= C R^{-2(sigma-s)} mu(B(p,18R)), C depends on s, sigma.
You may also use the usual facts on reflectionless measures (existence of the transform of mu modulo constants, its value is a constant mu-almost everywhere in the sense of principal values where they exist) if you state them precisely and prove them or cite them.
