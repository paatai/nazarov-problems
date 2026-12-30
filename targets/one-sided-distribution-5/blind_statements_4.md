Curated by Paata Ivanisvili

# N130, fourth text: statements without proofs (for a blind reconstruction)

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R). delta > 0 is the absolute constant of Theorem J below.

**Setting S(M,N).** M >= 1, N >= 0 an integer, M_* := 7^{-N-1} M; f in L^2(R), ||f|| <= 1; E, Sigma in (-X,0) measurable, log_2 X <= e^{M_*/50}, int_{R_- \ E}|f|^2 <= e^{-2M}, int_{R_- \ Sigma}|f^|^2 <= e^{-2M}.
An integer i with 2^i >= M^3 is a *critical scale* if there are x, y in E, or x, y in Sigma, with 2^i <= |x| < 2^{i+1} and delta M_*/|x| <= |x-y| <= M^3/|x|.

**Theorem N.** Let f in L^2(R), and suppose that for a sequence M -> infinity there are N, E, Sigma, X as in S(M,N) such that all critical scales are contained in a union of N non-empty disjoint intervals of integers with J elements altogether (J := 1 if N = 0), and 7^N J (1+|E|)(1+|Sigma|) <= M/log^5 M. Then f = 0.

**Corollary O.** Let 0 < theta < 1 and let f in L^2(R), f not 0. There is M_f such that for all M >= M_f and all E, Sigma in (-X,0) with log_2 X <= e^{M^{1/2}}, ||f|| <= 1, int_{R_- \ E}|f|^2 + int_{R_- \ Sigma}|f^|^2 <= e^{-2M} and (1+|E|)(1+|Sigma|) <= M^{1-theta},
the number of the scales i with 2^i >= M^3 for which E or Sigma contains x, y with 2^i <= |x| < 2^{i+1}, delta M^{1-theta/2}/|x| <= |x-y| <= M^3/|x|, is at least (theta/5) log M.

You may use the following two results.

**(J) Theorem J of `constructor_3.md`.** Let m be large, R >= m^2, E', Sigma' in (-X',0), log_2(X'/R) <= e^{m/50}, ||F|| <= 1, ||F 1_{R_- \ E'}|| <= e^{-m}, ||F^ 1_{R_- \ Sigma'}|| <= e^{-m}, and suppose that no x, y in E' and no x, y in Sigma' satisfy |x| >= R/2 and delta m/|x| <= |x-y| <= m^3/|x|. Then there is a function alpha: R -> [0,1],
alpha = 1 on [-1.49R,infinity), alpha = 0 on (-infinity,-1.51R], such that F' = alpha(D)[alpha F] satisfies ||F'|| <= 1, ||F' 1_{R_- \ (E' cap (-2R,0))}|| <= e^{-m/6}, ||F'^ 1_{R_- \ (Sigma' cap (-2R,0))}|| <= e^{-m/6}. Up to an operator of the norm e^{-2m} the multiplication by alpha moves frequencies by at most R/100.

**(3A) Sections 6 and 1 of `targets/one-sided-distribution-3/constructor_A.md`.** There are absolute c_0, c_1 in (0,1) with the following two properties. Let m be large, ||F|| <= 1, |E'| <= a, |Sigma'| <= b, a, b >= 1, ||F 1_{R_- \ E'}|| <= e^{-m}, ||F^ 1_{R_- \ Sigma'}|| <= e^{-m}.
(i) Let Y >= 10^9 a log m, let theta: R -> [0,1] be the fixed cut-off of that text (theta = 1 on (-infinity,-1], theta = 0 on [-1/2,infinity)), and suppose that E' is bounded and meets at most J of the columns [-2^{i+1}Y,-2^{i-1}Y], i = 0, 1, 2, ..., and that J a b log^2 m <= c_0 m, J log m <= c_0 m. Then the function theta(x/Y)F(x) has practically no negative frequencies: ||(theta(./Y)F)^||_{L^2(R_-)} <= e^{-0.95m}.
Multiplication by theta(x/Y) moves frequencies by at most C m log m/Y, up to an operator of the norm e^{-8m}.
(ii) (Theorem 1, (T1).) If J is at least 1 plus the number of the intervals [-2^{i+1}a,-2^i a), i >= 0, that E' meets, and J log(2+m) <= c_0 m, J a b log^2(2+m) <= c_0 m, then there is w: R -> [0,1] with w >= 1-e^{-c_1 m} on {|x| <= c_1 m/b} and int_{-b}^{b}|(wF)^|^2 <= e^{-2 c_1 m}.
