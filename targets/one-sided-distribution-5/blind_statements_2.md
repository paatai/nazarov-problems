Curated by Paata Ivanisvili

# N130, target one-sided-distribution-5, second text: setting and claims only (for a blind check)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). P_{<S} is the projection of L^2(R) onto the functions with f^ = 0 a.e. on (S,infinity). For T, S <= 0, m > 0 let S(T,S;m) be the statement: ||P_{<S}(f 1_{(-inf,T)})|| <= e^{-m} and ||1_{(-inf,T)} P_{<S} f|| <= e^{-m}.
Fix 0 < eps <= 1/4. There are an absolute constant delta > 0 and constants C_1 = C_1(eps), M_0 = M_0(eps) for which the following claims are made.

**Far hypothesis FH(M, lambda, R_*).** f in L^2(R), E, Sigma in R_- measurable, 0 < lambda <= 1, D_0 := C_1 M^{1+eps}/lambda <= R_*, and
1. ||f|| <= 1, int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M};
2. in (-infinity,-R_*/4) the set E coincides with a union of intervals J_n in R_- ("pieces"), any two of them at a distance >= lambda;
3. for every r >= R_*/4 the pieces J_n that meet [-2r,-r] and are longer than delta M/r have the total length <= delta M/D_0;
4. 2. and 3. hold for Sigma, with intervals J'_n.

**Proposition F.** Let M >= M_0, let FH(M,lambda,R_*) hold, E, Sigma in (-X,0), log_2 X <= e^{M/10}. If T, S <= -7R_*, T is not in the interior of a J_n, S is not in the interior of a J'_n, then S(T,S; M/10).

**Theorem D.** There is an absolute constant C_D: let M >= M_0, let FH(M,lambda,R_*) hold, E, Sigma in (-X,0), log_2 X <= e^{M/10}, a = |E|, b = |Sigma| finite, a_1 = |E cap (-9R_*,0)|, b_1 = |Sigma cap (-9R_*,0)|, M' := M exp(-C_D(1+(a b_1)^{1/2}+(a_1 b)^{1/2})) >= C_D(1+ab), 2000(a+b) <= A_0 <= R_*. Then there are T, S in [-A_0-200(a+b),-A_0] with S(T,S;M').

**Theorem E.** Let f in L^2(R), f not 0. There are an absolute constant c_E > 0 and M_f such that (1+a)(1+b_1)+(1+a_1)(1+b) >= c_E log^2 M for all M >= M_f and all E, Sigma, lambda, R_*, X as in Theorem D.

**Corollary G.** For every K >= 1 there is eps(K) > 0: let f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma in (-X,0), log_2 X <= M^K, with int_{R_- \ E}|f|^2 + int_{R_- \ Sigma}|f^|^2 <= e^{-2M}, |E cap [-2^{i+1},-2^i]| <= K/i and |Sigma cap [-2^{i+1},-2^i]| <= K/i for i >= 1, |E cap (-2,0)|, |Sigma cap (-2,0)| <= K, such that E cap (-inf,-1) and Sigma cap (-inf,-1) are unions of intervals with mutual distances >= M^{-eps(K)}. Then f = 0.

**Theorem H.** Let M >= M_0 and let FH(M,lambda,R) hold with R = R_* = D_0. Let phi be a smooth even probability density with support in [-R/128,R/128] (a fixed function, scaled; Gevrey class of order 1/(1-eps/2)), a = 1_{(-inf,-3R/2]} * phi, and F = (1-a(D))[(1-a) f], where a(D) is the Fourier multiplier with the symbol a(xi). Then ||F|| <= 1, ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||, and the L^2 norms of F on R_- \ (E cap (-2R,0)) and of F^ on R_- \ (Sigma cap (-2R,0)) are <= e^{-M/20}.

**Theorem I.** Let ||f|| <= 1, kappa >= 1, and suppose that for a sequence M -> infinity FH(M,lambda,R) holds with R = C_1 M^{1+eps}/lambda <= M^kappa and (1+|E cap (-2R,0)|)(1+|Sigma cap (-2R,0)|) <= M/log^5 M. Then f = 0.

Allowed tools (statements only): Section 5 (Lemma 6, Propositions 7, 8), Lemma 9 and the end of the proof of Theorem B in targets/one-sided-distribution-4B/constructor_B.md for D, E, G; Theorem 1 of targets/one-sided-distribution-3/constructor_A.md for I. Proposition F and Theorem H need no tool of this project.
