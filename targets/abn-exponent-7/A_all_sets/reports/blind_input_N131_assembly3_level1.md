Curated by Paata Ivanisvili

# N131, uniform constants: two statements to be proved (level 1: statements only)

**Definitions.** For measurable S, Sigma in R of finite measure let P_S be the multiplication by 1_S and P_Sigma the Fourier multiplier with symbol 1_Sigma on L^2(R), f^(xi) = int f(x)e^{-2 pi i x xi}dx. Put
   delta(S,Sigma) = 1-||P_S P_Sigma||^2 (> 0 for finite measures),  E(S,Sigma) = log(1/delta(S,Sigma)).
(The best constant C(S,Sigma) in ||f||^2 <= C(int_{R\S}|f|^2+int_{R\Sigma}|f^|^2) is 1/(1-||P_S P_Sigma||), so log C = E+O(1).) By dilation one may assume |S| = 1; then T = |Sigma| = |S||Sigma|.

**What may be used without proof.**
(N) [Nazarov 1993] E(S,Sigma) <= C_0|S||Sigma|+C for all S, Sigma of finite measure; also the lemmas of Remez-Turan-Nazarov type for exponential polynomials, and all other published theorems.
(FC) [a HYPOTHESIS, the "finite case"; it is open] For all natural numbers M, N and all eps > 0 there is a constant C(M,N,eps) with E(S,Sigma) <= (pi+eps)|S||Sigma|+C(M,N,eps) for all unions S of at most M intervals and all unions Sigma of at most N intervals.

**Theorem A.** Assume (FC). Then for every eps > 0 there is a constant C(eps) such that E(S,Sigma) <= (pi+eps)|S||Sigma|+C(eps) for all pairs of finite unions of intervals with |S| = 1, |Sigma| = T for which all lengths of intervals, all gaps between them and the length of the convex hull lie in [T^{-2/5},T^{2/5}] for S and in T*[T^{-2/5},T^{2/5}] for Sigma. (The numbers of intervals are not bounded by a constant.)

**Theorem 9.** Assume (FC). There is an absolute constant c_* > 0 such that for every eps > 0 there is a constant C(eps) such that E(S,Sigma) <= (pi+eps)|S||Sigma|+C(eps) for all pairs of finite unions of intervals with |S| = 1, |Sigma| = T for which all lengths, gaps and hulls lie in [e^{-R},e^R] for S and in T*[e^{-R},e^R] for Sigma, with R <= T^{c_*}.

**Not claimed:** (FC); larger ranges of scales; all measurable sets of finite measure.

If you cannot find a proof of Theorem 9 or of Theorem A, say so in your report with the line LEVEL 2 REQUEST and what you have; you then get a list of intermediate statements.
