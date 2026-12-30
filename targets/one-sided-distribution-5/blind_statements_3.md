Curated by Paata Ivanisvili

# N130, third text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R), |S| = Lebesgue measure. delta > 0 is a small absolute constant that you may choose (the text has delta = 10^{-6} e^{-800}). M_0 is an absolute constant.

**Hypothesis NL(M,R).** f in L^2(R), E, Sigma in R_- measurable, R >= M^2, and
1. ||f|| <= 1, int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M};
2. if x, y in E and x <= -R/2, then |x-y| < delta M/|x| or |x-y| > M^3/|x|;
3. the same for Sigma;
4. E, Sigma in (-X,0) for some X with log_2(X/R) <= e^{M/50}.

Put E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0).

**Theorem J.** Let M >= M_0 and let NL(M,R) hold. Then there is F in L^2(R) with ||F|| <= 1,
  ||f-F|| <= 2||f 1_{(-inf,-R)}|| + ||f^ 1_{(-inf,-R)}||,
  ||F 1_{R_- \ E_0}|| <= e^{-M/6}, ||F^ 1_{R_- \ Sigma_0}|| <= e^{-M/6}.
(Any absolute constant in place of 6 is fine.)

**Theorem K.** Let f in L^2(R), kappa >= 2, and suppose that for a sequence M -> infinity there are E, Sigma, R with NL(M,R), M^2 <= R <= M^kappa and (1+|E_0|)(1+|Sigma_0|) <= M/log^5 M. Then f = 0.
You may use (T1): there are absolute c_0, c_1 in (0,1) such that the following holds. Let M' >= 1, a, b > 0, ||F|| <= 1, |E_0| <= a, |Sigma_0| <= b, int_{R_- \ E_0}|F|^2 <= e^{-2M'}, int_{R_- \ Sigma_0}|F^|^2 <= e^{-2M'}, and let J be at least 1 plus the number of the intervals [-2^{i+1}a,-2^i a), i >= 0, that E_0 meets in positive measure.
If J log(2+M') <= c_0 M' and J a b log^2(2+M') <= c_0 M', then there is w: R -> [0,1] with w >= 1-e^{-c_1 M'} on {|x| <= c_1 M'/b} and int_{-b}^{b}|(wF)^|^2 <= e^{-2 c_1 M'}.

**Theorem L.** There is an absolute constant c_L > 0 such that the following holds. Let f in L^2(R), and suppose that for a sequence M -> infinity there are E, Sigma, R with NL(M,R) and (1+|E_0|)(1+|Sigma_0|) <= c_L log^2 M. Then f = 0.
You may use (C): there is an absolute constant C_1 >= 1 such that the following holds. Let ||F|| <= 1, |E_0| <= a, |Sigma_0| <= b, M_1 >= exp(C_1(1+(ab)^{1/2})), int_{R_- \ E_0}|F|^2 <= e^{-2M_1}, int_{R_- \ Sigma_0}|F^|^2 <= e^{-2M_1}, A_0 >= 2000a, B_0 >= 2000b. Then there are T in [-A_0-200a,-A_0], S in [-B_0-200b,-B_0] and a decomposition F = g+h such that, with M' = M_1 exp(-C_1(1+(ab)^{1/2})),
g^ = 0 a.e. on (-inf,S), ||g|| <= 2, ||g 1_{(-inf,T)}|| <= 2e^{-M'}, ||h|| <= ||F 1_{(-inf,T)}|| + ||F^ 1_{(-inf,S)}||.

**Corollary M.** For every K >= 1 there is c(K) > 0 with the following property. Let f in L^2(R), f not 0, and suppose that for a sequence M -> infinity there are E, Sigma in (-X,0), log_2 X <= M^K, with 1. and |E cap [-2^{i+1},-2^i]| <= K/i, |Sigma cap [-2^{i+1},-2^i]| <= K/i (i >= 1), |E cap (-2,0)|, |Sigma cap (-2,0)| <= K.
Then for every sufficiently large M of the sequence there are x, y in E, or x, y in Sigma, with |x| >= exp(M^{c(K)}) and delta M/|x| <= |x-y| <= M^3/|x|.
