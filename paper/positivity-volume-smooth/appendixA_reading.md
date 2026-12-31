Curated by Paata Ivanisvili

# Reading of Appendix A (Theorem A.1) of paper/positivity-volume-smooth, version 2

**Verdict: ACCEPT WITH FIXES.** Theorem A.1 is proved as stated: for every closed connected smooth (M,g), n >= 3, the fraction is at least a(log lambda)^{-n-1} lambda^{-(n-2)/4}. No fatal and no major issue. Two minor and two cosmetic additions of half a sentence each; no formula changes.

Read: main.tex md5 ad581c7565ade3fb949efa194c9976ae, Appendix A (pages 31-34), and the passages outside it that refer to it. Reader: paper auditor 1. 29 December 2026, 20:27 to 20:51 PT. Every step was derived again; the longer audited proofs were not needed (only their statement, C2 in targets/centres-revolution-positivity/AUDIT.md, was compared).

| Step | What I checked | Result |
|---|---|---|
| Reduction, (A.1) | both ranges of the radius; sum over disjoint balls; lambda in [1,3) by g/3 (eigenvalue 3 lambda, same balls); R^2 <= kappa | VALID, fix 3 |
| (A.2) | Hessian of rho^2/2; int F^2 <= sH + s^2 int grad^2 needs n-1 >= 2; m >= -kappa s^2; T'; m' = 2sv + O(kappa s)(1+m) with all terms | VALID, fix 1 |
| (A.3) | divergence identity, (n-2) int grad^2, boundary term s(grad^2 - 2F_nu^2), error O(kappa)(H + s abs(I)) | VALID |
| (A.4), (A.5) | Gronwall; m(s') >= -1/4; local boundedness | VALID |
| Step 2, (A.6) | doubling twice; 1+m(0,1) <= C sqrt(lambda); existence of i; A^{(n-2)/2} = b^{-n}; b^{in} in both cases; log N <= C log lambda; R = O(1/N) | VALID |
| Lemma A.2 | norm of P phi: m^2+O(N), uses R m = O(1); Dirichlet's principle for u (Euclidean) and for F (kappa below the first eigenvalue), hence <P phi, phi> = m+O(1); variance O(N); (A.7) | VALID |
| L^p step | Sogge on S^{n-1}: critical p = 2n/(n-2), exponent (n-2)/(2n); sum N^{2 sigma-1/2}; Hoelder: theta/(1-theta) = n/2; (sigma+1/4)n/2 = (3n-4)/8 | VALID |
| Poisson kernel, set E | uses F(0) >= 0 and abs(z) <= 2^{-8} < s; measure c beta; threshold c beta^{1/2} e^T | VALID |
| (A.8) | the four comparisons of T; lower bound c/A N - C, so C_2 is chosen after A and before the constant of the second case; no circle | VALID |
| Choice of r, K, Z; (A.9) | Fubini, Chebyshev; exponent range [r-1/10, r+1/N] in [1/4,5/8] | VALID, fix 2 |
| Coarea, Theta_x, J | both gradients have length 1; Cauchy-Schwarz; beta^2 N^{n-1} = N^{-(n-2)/2} | VALID |
| Change of variables, (A.10) | density 2^{n-1} eta^{n-2}(1-eta^2)^{(n-3)/2} (invariance on pairs of orthogonal vectors; Monte Carlo n = 3..6); eta <= 0.0105+o(1) <= 1/50 | VALID |
| (A.11) | near-minimum point omega_1; one of the two signs; (A.9) applies because eta <= 1/50; symmetric set, cone volume t/(n-1); polar body; projection with factor 7/8 | VALID, fix 4 |
| Summation | cut at t = N^{-n} and eta = N^{-2}; eps^{n-1}(log N)^2 = (log N)^{n+1} N^{-(n-1)} | VALID |
| Abstract, Sections 1.2, 1.3, 1.5, 18.2; sheet, Theorem 4 and outline | agree with Theorem A.1 (power n+1; the longer proof has n) | VALID |

## Fixes (old / new)

**Fix 1 (minor), Step 1.** m, T and v contain a division by H, but H > 0 is not said.

Old:
```latex
These are functions of $z$ and $s$; a prime denotes $\partial_s$. We claim that
```
New:
```latex
These are functions of $z$ and $s$; a prime denotes $\partial_s$. Here $H>0$: if $F=0$ on $S_s(z)$, then $F=0$ in $B_s(z)$, because $\kappa$ is smaller than the first Dirichlet eigenvalue of $B_s(z)$, and this contradicts unique continuation \cite{Ar}. We claim that
```

**Fix 2 (minor), Step 4.** Lemma A.2 has three hypotheses with K; the text chooses K only for the second one.

Old:
```latex
such that the set $\mathcal Z=\{z:|z|\le2^{-8},\ \mathsf v(z,r)\le KN\}$ has measure at least $c$.
```
New:
```latex
such that the set $\mathcal Z=\{z:|z|\le2^{-8},\ \mathsf v(z,r)\le KN\}$ has measure at least $c$. We take $K$ so large that also $1+\mathsf m(z,r)\le KN$ for $|z|\le2^{-8}$ and $R\le K/N$; this is possible by \eqref{eq:centresgrowth} and because $N\le C\sqrt\lambda$.
```

**Fix 3 (cosmetic), reduction.** The fact about the zeros has no reason.

Old:
```latex
There is $C_1\ge1$ such that every ball of radius $C_1\lambda^{-1/2}$ contains a zero of $f$.
```
New:
```latex
There is $C_1\ge1$ such that every ball of radius $C_1\lambda^{-1/2}$ contains a zero of $f$, because its first Dirichlet eigenvalue is smaller than $\lambda$.
```

**Fix 4 (cosmetic), Step 5.** Why the lower bound of F(x(omega)) does not depend on omega.

Old:
```latex
so $F(x(\omega))$ is bounded from below by a positive number that does not depend on $\omega$.
```
New:
```latex
so $F(x(\omega))$ is bounded from below by a positive number that does not depend on $\omega$, because $T(\cdot,r)$ is continuous.
```

## Tests

Own program, flat metric, n = 3, 60 random solutions with kappa in (0.001, 0.05): the first formula of (A.2) is exact there; error of the second one <= 0.66 kappa s(1+m); error of (A.3) <= 0.34 kappa(H + s abs(I)); the variance of the degree about m is at most s^2 v + 1 + abs(m) in the nine printed cases. The three programs of code_audit2 for the appendix were run again: appendix_A_frequency.py and appendix_A_pairs.py give what is described; appendix_A_double_counting.py reproduces the recorded values for N = 20, 40, 80 (10.89, 8.42, 9.80); the run for N = 160 was not finished here. No proof uses these numbers.

## The corrected copy

EX/merge/positivity-volume-smooth-2/: main.tex with fixes 1-4 (date line: Version 3), main.pdf (35 pages, no warnings, no overfull boxes), STATUS.md (FINAL, section on Appendix A rewritten), this report as appendixA_reading.md, and the sheet N084 without the words "which was written after the paper audits and is read separately" (tex and pdf). All other files of the paper folder are unchanged and are not repeated there.
