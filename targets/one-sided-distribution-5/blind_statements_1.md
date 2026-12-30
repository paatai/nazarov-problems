Curated by Paata Ivanisvili

# N130, target one-sided-distribution-5: setting and claims only (for a blind check)

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R), R_- = (-infinity,0), ||.|| = norm of L^2(R), |S| = Lebesgue measure. alpha is a fixed function with 0 <= alpha <= 1, alpha = 1 on (-infinity,-2], alpha = 0 on [-1,infinity), and alpha' in C_c^infinity with |alpha^{(j)}| <= K^{j+1}(j!)^2 (Gevrey class 2). alpha(D/R) is the Fourier multiplier with the symbol alpha(xi/R).

**Hypothesis H(M, lambda, R)** for f in L^2(R) and measurable E, Sigma in R_-:
* ||f|| <= 1, int_{R_- \ E} |f|^2 dx <= e^{-2M}, int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M};
* E cap (-infinity,-R/64) is covered by countably many disjoint intervals J_n in R_- with |J_n| <= delta M/|x| for all x in J_n, and any two of them have a distance >= lambda;
* Sigma cap (-infinity,-R/64) is covered by intervals J'_n with the same two properties.
(No hypothesis on |E|, |Sigma|, on the number of the intervals, or on E and Sigma in (-R/64,0).)

**Theorem A.** There are absolute constants delta > 0, C_1, M_0 such that: if M >= M_0, 0 < lambda <= 1, R >= C_1 M^2/lambda and H(M,lambda,R) holds, then F := (1 - alpha(D/R))[(1 - alpha(x/R)) f] satisfies ||F|| <= 1,
  int_{R_- \ E_0} |F|^2 <= e^{-M/20},  int_{R_- \ Sigma_0} |F^|^2 <= e^{-M/20},  E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0),
  ||f - F|| <= 2 ||f 1_{(-infinity,-R)}|| + ||f^ 1_{(-infinity,-R)}||.
(Any other absolute constants in the exponents would also be of interest.)

**Theorem B.** Let ||f|| <= 1, kappa >= 1, and suppose that for a sequence M_j -> infinity there are E_j, Sigma_j, lambda_j, R_j such that H(M_j,lambda_j,R_j) holds, C_1 M_j^2/lambda_j <= R_j <= M_j^kappa, and (1 + |E_j cap (-2R_j,0)|)(1 + |Sigma_j cap (-2R_j,0)|) <= M_j/log^5 M_j. Then f = 0.

**Allowed tool for Theorem B** (Theorem 1 of an earlier target of this project, audited; may be used without proof). For measurable E in R_-, a > 0 and
0 <= T <= infinity let

  J_E(a,T) = 1 + #{ i in {0,1,2,...} : 2^i a <= T and |E cap [-2^{i+1}a, -2^i a)| > 0 },

one plus the number of dyadic scales between a and T that E occupies. If E is contained in [-T,0], T >= a, then J_E(a,infinity) <= 2 + log_2(T/a).

> **Theorem 1.** There are absolute constants c_0, c_1 in (0,1) and C_0 >= 1 with the following property. Let M >= 1, a, b > 0, f in L^2(R), ||f|| <= 1, and let E, Sigma be measurable
> subsets of R_- with |E| <= a, |Sigma| <= b and
>
>   int_{R_- \ E} |f|^2 dx <= e^{-2M},   int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M}.        (1.1)
>
> Let J >= 1 be a number for which at least one of the following two conditions holds:
>
>   (T1) J >= J_E(a, infinity);
>   (T2) Sigma is contained in a union of at most N intervals (N >= 1) of total length at most b, and J >= J_E(a,T) with T = C_0 N M log(2+M)/b.
>
> If
>
>   J log(2+M) <= c_0 M   and   J ab log^2(2+M) <= c_0 M,        (1.2)
>
> then there is a function w: R -> [0,1], which depends only on M and b, with w >= 1 - e^{-c_1 M} on {|x| <= c_1 M/b}, w <= e^{-c_1 M} on {|x| >= M/b}, and
>
>   int_{-b}^{b} |(wf)^(xi)|^2 dxi <= e^{-2 c_1 M}.        (1.3)
>
>

For Theorem A no tool of this project is needed; if you use one, say which.
