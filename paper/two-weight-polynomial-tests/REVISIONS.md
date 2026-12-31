Curated by Paata Ivanisvili

# REVISIONS: paper/two-weight-polynomial-tests

**Version 1.02 (final), 30 December 2026, 19:47 PT.** Dated note. `main.tex` md5 55e469c6a9efdcf67048fa11c25ad86b, 8 pages, 13 references. 1 change against version 1.01; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `targets/two-weight-all-exponents/AUDIT.md`, texts B13, B14 (hostile audit and blind reconstruction).

*Section 1.5, “Zeros that are not covered”.*
Old:
```latex
for example for $\Omega(\theta)=\theta_1^2$ and $p=3$.
```
New:
```latex
for example for $\Omega(\theta)=\theta_1^2$ and $p=3$. (Note of 30~December 2026: if $\Omega$ does not change its sign and is comparable near each zero with a finite sum of powers of linear functions, then a characterization is known for all $1<p<\infty$ and all pairs of measures. It uses tests on $\one_Q$ and on such powers times $\one_Q$, one cube at a time, and one-sided zeros are allowed. So for $p=2$ tests on polynomials are sufficient for $\Omega(\theta)=1-\theta_1$. For functions $\Omega$ that change their sign these questions are still open. The proof is not contained in this paper.)
```

**Version 1.01 (final), 30 December 2026, 16:53 PT.** Dated note. `main.tex` md5 8ac5d24333b2eb8c6b5f669e1eea1100, 8 pages, 13 references. 1 change against version 1.0; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `targets/two-weight-all-exponents/constructor_B10_v3.md`, Theorem B21 (hostile audit and blind reconstruction).

*Section 1.5.*
Old:
```latex
We do not know whether tests on such functions are sufficient.
```
New:
```latex
We do not know in general whether tests on such functions are sufficient. (Note of 30~December 2026: for one Riesz transform and $p\ne2$ tests on $\one_Q$ and on the functions $|y_1-c|^{p'-2}(y_1-c)\one_Q$ are not sufficient. The proof is not contained in this paper.)
```

## Version 1.0 (30 December 2026), after two paper audits
8 changes against version 0.9 (md5 9f81508944641ad7a35aa5f49ea7a895). Every old text occurs exactly once in version 0.9. A1, A2: the two audits.

**1.** Section 1.1 (A1-1a; minor, credit): the positive results are theorems of the companion paper.

Old:
```latex
Two positive results are known.
```
New:
```latex
Two positive results are proved in the companion paper \cite{IT}.
```

**2.** Section 1.1, (P1) (A1-1b, A2-1; minor, credit): for the vector of the Riesz transforms the theorem is due to others.

Old:
```latex
This is also true for vector-valued $\Omega$, for example for the vector of the Riesz transforms.
```
New:
```latex
This is also true for vector-valued $\Omega$, for example for the vector of the Riesz transforms, where it is due to Li, Shen, Volberg and Wick \cite{LSVW} for $p=2$ and to Li, Sawyer, Shen and Wick \cite{LSSW} for all $p$.
```

**3.** References (A1-1c, A2-1; minor, credit): new entries [LSSW], [LSVW].

Old:
```latex
\bibitem[RSW]{RSW} R.~Rahm,
```
New:
```latex
\bibitem[LSSW]{LSSW} J.~Li, E.~T. Sawyer, C.-Y. Shen, and B.~D. Wick, \emph{Quadratic testing for the Hilbert transform and the Riesz transforms}, preprint (22~December 2026), arXiv:2612.37913v1.
\bibitem[LSVW]{LSVW} J.~Li, C.-Y. Shen, A.~Volberg, and B.~D. Wick, \emph{Two-weight $T1$ theorem for the Riesz transform}, preprint (19~December 2026), arXiv:2612.32079v1.
\bibitem[RSW]{RSW} R.~Rahm,
```

**4.** Section 1.5, "Other test functions" (A2-2; minor): in each example the norm is seen by these functions for one of the two operators, not always for both.

Old:
```latex
In all examples the norm is seen by the functions $\one_Q(y)|k(x_0,y)|^{p'-2}k(x_0,y)$, $x_0\notin2Q$, for $T$, and by the corresponding functions for $T^*$.
```
New:
```latex
In each of our examples the norm is seen by functions $\one_Q(y)|k(x_0,y)|^{p'-2}k(x_0,y)$, $x_0\notin2Q$, for $T$, or by the corresponding functions for $T^*$.
```

**5.** Section 1.1, definition of the truncated kernels (A2-4; cosmetic): value of the kernel for x = y; common point masses are allowed.

Old:
```latex
$k_{a,b}(x,y)=\chi(\frac{|x-y|}a)\chi(\frac b{|x-y|})k(x,y)$ and
```
New:
```latex
$k_{a,b}(x,y)=\chi(\frac{|x-y|}a)\chi(\frac b{|x-y|})k(x,y)$ for $x\ne y$, $k_{a,b}(x,x)=0$, and
```

**6.** Section 1.2, after Corollary 1.7 (A1-3, A2-5; cosmetic): the condition that p is not 2 is contained in the other one.

Old:
```latex
it is enough that $p\ne2$ and that some zero of $\Omega$ has on some great circle an order $m$ for which $m(p-1)$ and $\frac m{p-1}$ are not both integers.
```
New:
```latex
it is enough that some zero of $\Omega$ has on some great circle an order $m$ for which $m(p-1)$ and $\frac m{p-1}$ are not both integers. (For $p=2$ this never happens, because $m$ is an integer.)
```

**7.** Section 1.4 (A1-2; cosmetic): [GK, Theorem 1.4] is for p = 2.

Old:
```latex
For kernels that are not homogeneous it is known that no criterion
```
New:
```latex
For $p=2$ and kernels that are not homogeneous it is known that no criterion
```

**8.** Proof of Lemma 5.1 (A2-3; cosmetic): which arc is meant.

Old:
```latex
otherwise it belongs to an arc of zeros, and $\theta_0$ is an end point of this arc.
```
New:
```latex
otherwise it belongs to a maximal arc of zeros of positive length, and $\theta_0$ is an end point of this arc.
```

## Version 0.9 (30 December 2026, 12:08 PT)
First version, 8 pages.
