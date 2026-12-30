Curated by Paata Ivanisvili

# N130, constructor B: setting and claims only (for a blind check)

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R), R_- = (-infinity,0), |S| = Lebesgue measure, ||.|| = norm of L^2(R). For f in L^2(R) and a, b > 0

  alpha_f(a) = inf{ int_{R_- \ E} |f|^2 dx : E in R_-, |E| <= a },  beta_f(b) = inf{ int_{R_- \ Sigma} |f^|^2 dxi : Sigma in R_-, |Sigma| <= b }.

P_{<S} is the orthogonal projection of L^2(R) onto the functions whose Fourier transform vanishes a.e. on (S,infinity).

**Theorem B.** There is an absolute constant C_* such that: if f in L^2(R) and liminf_{a,b -> infinity} exp(exp(C_* (ab)^{1/2})) (alpha_f(a) + beta_f(b)) = 0, then f = 0.
More precisely, let A(M) = inf{a > 0 : alpha_f(a) <= e^{-2M}}, B(M) = inf{b > 0 : beta_f(b) <= e^{-2M}}. If f is not 0, then liminf_{M -> infinity} (1+A(M))(1+B(M))/log^2 M >= c_* with an absolute constant c_* > 0.

**Theorem C.** There is an absolute constant C_1 >= 1 with the following property. Let ||f|| <= 1, E, Sigma in R_- measurable, |E| <= a, |Sigma| <= b, M >= exp(C_1(1+(ab)^{1/2})), int_{R_- \ E} |f|^2 <= e^{-2M}, int_{R_- \ Sigma} |f^|^2 <= e^{-2M}.
Let A_0 >= 2000a, B_0 >= 2000b. Then there are T in [-A_0-200a,-A_0], S in [-B_0-200b,-B_0] such that with M' = M exp(-C_1(1+(ab)^{1/2}))
  || P_{<S}(f 1_{(-inf,T)}) || <= e^{-M'} and || 1_{(-inf,T)} P_{<S} f || <= e^{-M'}.
Consequently f = g+h with g^ = 0 on (-inf,S), ||g|| <= 2, ||g 1_{(-inf,T)}|| <= 2e^{-M'}, ||h|| <= ||f 1_{(-inf,T)}|| + ||f^ 1_{(-inf,S)}||.

**Corollary D.** If |f| and |f^| are majorized in distribution on R_- by decreasing functions Phi(t) = O(exp(-exp(eps t^p))), Psi(t) = O(exp(-exp(eps t^q))), eps > 0, p, q > 0, 1/p+1/q < 2, then f = 0.

Allowed tools: corona theorem in H^2(C_+) for countably many functions with a power bound C delta^{-C}; maximal theorem; Jensen's inequality; outer functions.
Hint (only if needed): cut E and Sigma at points of small density into pieces E_i, Sigma_j with |E_i||Sigma_j| <= c and use induction over the "corners" (T_i,S_j).
