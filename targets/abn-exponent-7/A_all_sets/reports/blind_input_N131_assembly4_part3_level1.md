Curated by Paata Ivanisvili

# N131, uniform constants, part three: three statements to be proved (level 1: statements only)

**Definitions.** For measurable S, Sigma in R of finite measure let P_S be the multiplication by 1_S and P_Sigma the Fourier multiplier with symbol 1_Sigma on L^2(R), f^(xi) = int f(x)e^{-2 pi i x xi}dx. Put
   delta(S,Sigma) = 1-||P_S P_Sigma||^2,  E(S,Sigma) = log(1/delta(S,Sigma)),  T = |S||Sigma|.
S_h = S+(-h/2,h/2) for h > 0, the same for Sigma.

**What may be used without proof.**
(N) [Nazarov 1993] E(S,Sigma) <= C_0|S||Sigma|+C for all S, Sigma of finite measure; also the lemmas of Remez-Turan-Nazarov type for exponential polynomials, and all other published theorems.
(FC) [a HYPOTHESIS, open] For all natural numbers M, N and all eps > 0 there is a constant C(M,N,eps) with E(S,Sigma) <= (pi+eps)|S||Sigma|+C(M,N,eps) for all unions S of at most M intervals and all unions Sigma of at most N intervals.
(T9) [a consequence of (FC) that another reader checks; may be used] There is an absolute constant c_* > 0 such that for every eps > 0 there is C(eps) with E(S,Sigma) <= (pi+eps)T+C(eps) for all pairs of finite unions of intervals with |S| = 1, |Sigma| = T for which all lengths of intervals, all gaps and the hulls lie in [e^{-R},e^R] for S and in T*[e^{-R},e^R] for Sigma, with R <= T^{c_*}.

**Theorem 10.** Assume (FC). For every eps in (0,1] there is C(eps) such that the following holds. Let S, Sigma be measurable sets of finite positive measure, T = |S||Sigma|, q = exp(-T^{c_*/2}). If |S_h| <= (1+eps/20)|S| for h = q|S| and |Sigma_g| <= (1+eps/20)|Sigma| for g = q|Sigma|, then E(S,Sigma) <= (pi+eps)T+C(eps).

**Corollary 11.** Assume (FC), with any constants C(M,N,eps). There is an absolute constant K, and for every eps in (0,1] a constant C(eps), such that E(S,Sigma) <= (pi+eps)|S||Sigma|+C(eps)(1+log N)^K for all unions S, Sigma of at most N intervals each (arbitrary lengths and gaps).

**Corollary 12.** Assume (FC). For all compact sets S, Sigma of positive measure: limsup_{r -> infinity} E(S,r Sigma)/(r|S||Sigma|) <= pi.

**Not claimed:** (FC); one constant C(eps) for all measurable sets.
