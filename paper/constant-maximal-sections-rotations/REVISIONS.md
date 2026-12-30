Curated by Paata Ivanisvili

# Revisions of paper/constant-maximal-sections-rotations

**Version 1.0 (final), 30 December 2026, 02:19 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). 17 changes, listed below with old and new text. No theorem, hypothesis, number of a statement or number of a formula has changed. One proof has a corrected constant (Theorem 1.10), one proof has an additional sentence (Proposition 3.2). `main.tex` md5 c56e2c9b4085e1a39feda4adef6277b4, 11 pages.

**Draft 1, 30 December 2026, 01:26 PT.** 10 pages, `main.tex` md5 6f03127b0ea6cb97023c8c329fa44a47; the object of both audits.

## Where the two reports differ, and how it was decided

1. *(F4).* Both ask for a remark that [RAP, (6.5)] is printed for holomorphic f. The text of audit 2 is taken: it is shorter and names the section with the derivation.
2. *Theorem 1.10, the number C_d.* The same remark in both reports; the wording of audit 2 ("the constant of") is taken.
3. *Factor 2 in the proof of Theorem 1.10.* The same text in both reports.
4. *Section 6 (2).* The new text of audit 2, together with its optional remark 6 (stability without a rate, if there is no counterexample). The merger checked the proof of this remark: Cauchy's formula fixes the surface area, the isoperimetric inequality bounds the volume, d·vol(K) ≥ D·ω_n bounds the diameter D, and the limit has constant P and M; as its diameter has the midpoint 0, it is the unit ball with the centre 0.
5. *Not applied:* audit 1, optional 2 (drop the hypothesis in Theorem 1.8(b) that φ is orthogonal to the linear functions): correct, but it would change the statement of a theorem, and only one report has it. Audit 2, optional 5 (Remark 2.2 holds for N = 2, too): both sides are 0 there, nothing is gained.

## All changes (A1 = audit 1, A2 = audit 2, with the number of the issue; opt = optional)

**1. 5.3 (iii)** (A1-1 = A2-3; line 415 of draft 1)
Old:
```latex
since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le A\delta$,
```
New:
```latex
since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le2\|f\|_{C^2}\le2A\delta$,
```

**2. Abstract (4)** (A1-2; line 50 of draft 1)
Old:
```latex
(4) Nonlinear solutions of the equation of second order that belongs to the question cannot be approximated well by spherical polynomials of any degree.
```
New:
```latex
(4) Odd solutions of the equation of second order that belongs to the question cannot be approximated well by spherical polynomials of any degree, unless they are linear.
```

**3. 1.7 (F4)** (A1-3 = A2-8; line 191 of draft 1)
Old:
```latex
if $\|f\|_{C^2}\le1$ \cite[(6.5)]{RAP}.
```
New:
```latex
if $\|f\|_{C^2}\le1$; see \cite[Section~6.2 and (6.5)]{RAP}, where only two derivatives of $f$ are used.
```

**4. Theorem 1.10** (A1-5 = A2-2; line 154 of draft 1)
Old:
```latex
For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```
New:
```latex
Let $C_d$ be the constant of Theorem~\ref{t:poly}. For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```

**5. 1.5** (A1-6; line 163 of draft 1)
Old:
```latex
The same is true for bodies with some other groups of symmetries \cite{CPMS,SYM}.
```
New:
```latex
Some other groups of symmetries are excluded, too \cite{CPMS,SYM}.
```

**6. Proof of Corollary 1.5** (A1-7; line 265 of draft 1)
Old:
```latex
Let $N_0'$ and $\eps'$ be the numbers $N_0$ and $\eps$ of Theorem~\ref{t:near} for $d=3$ and $\rho$.
```
New:
```latex
Let $N_0'$ and $\eps'$ be the numbers $N_0$ and $\eps$ of Theorem~\ref{t:near} for $d=3$ and $\rho$; we may assume that $N_0'\ge2$.
```

**7. 1.6** (A1-8; line 170 of draft 1)
Old:
```latex
converge to a solution of the equation of second order.
```
New:
```latex
converge, after passing to a subsequence, to a solution of the equation of second order.
```

**8. Proof of Proposition 3.2** (A2-1; line 257 of draft 1)
Old:
```latex
There $r_i$ is chosen such that $P_{r_i(K_i-b_i)}\equiv\omega_n$.
```
New:
```latex
There $r_i$ is chosen such that $P_{r_i(K_i-b_i)}\equiv\omega_n$, and $\tilde f_i$ is divided by the maximum $\pi_i$ of the suprema of its odd and of its even part. The even part is $O(\pi_i^2)$, so $\sup_{\Sd}|\tilde f_i|/\pi_i\to1$, and the limit is the same.
```

**9. 1.3, after Theorem 1.7** (A2-5; line 129 of draft 1)
Old:
```latex
A proof that there is no counterexample cannot rest on such an inequality, and for $d>2+2\alpha$ also not on an inequality with the $C^\alpha$ norm.
```
New:
```latex
A proof that there is no counterexample cannot rest on such an inequality, and for $d>2+2\alpha$ also not on the inequality $\|M_K-\min M_K\|_{C^\alpha}\ge\kappa\,(c_2-\min M_K)$. Inequalities that are not linear, for example with a power of the left side, are not excluded.
```

**10. 5.3 (iii)** (A2-6; line 415 of draft 1)
Old:
```latex
(iii) Let $p\in\cO_L$ be real and $\delta_1=\|f_o-p\|_{C^1}$.
```
New:
```latex
(iii) Let $p\in\cO_L$ and $\delta_1=\|f_o-p\|_{C^1}$. Taking real parts we may assume that $p$ is real.
```

**11. 6 (3)** (A2-7; line 427 of draft 1)
Old:
```latex
Indeed, for $\varphi\in C^\infty(\Sd)$ the partial sums $p$ of degree $L$ satisfy
```
New:
```latex
Indeed, we may subtract the linear part of $\varphi$; then for $\varphi\in C^\infty(\Sd)$ the partial sums $p\in\cO_L$ of the expansion into spherical harmonics satisfy
```

**12. 6 (2)** (A2-4 with A2-opt 6; line 425 of draft 1)
Old:
```latex
(2) Is the ball stable in a stronger norm? For $\alpha<\frac{d-2}2$ the gap $c_2-\min M_K$ cannot be bounded by a multiple of $\|M_K-\min M_K\|_{C^\alpha}$, by Theorem~\ref{t:almost}. We do not know whether this is possible for large $\alpha$. Such an inequality would imply that there is no counterexample near the ball.
```
New:
```latex
(2) Consider the bodies near the ball with $P_K\equiv c_2$. For $\alpha<\frac{d-2}2$ the gap $c_2-\min M_K$ cannot be bounded by a multiple of $\|M_K-\min M_K\|_{C^\alpha}$, by Theorem~\ref{t:almost}. We do not know whether this is possible for large $\alpha$, or for $\alpha=0$ with a power of the norm in place of the norm. Each of these inequalities would imply that there is no counterexample near the ball. Conversely, if there is no counterexample at all, then the ball is stable without a rate: if $P_{K_i}\equiv\omega_n$ and $\osc M_{K_i}\to0$, then the bodies $K_i$, suitably translated, tend to the unit ball. Indeed, let $D$ be the diameter of $K=K_i$, attained by a segment in $K$ with the direction $w$ and, after a translation, with the midpoint $0$. Then $h_K(\theta)\ge\frac D2|\ip w\theta|$, and for the surface area measure $S_K$ we get $d\vol_d(K)=\int h_K\dd S_K\ge\frac D2\int|\ip w\theta|\dd S_K(\theta)=D\,\omega_n$. By Cauchy's formula the surface area of $K$ is that of the unit ball. So $\vol_d(K)$ is bounded by the isoperimetric inequality, and $D$ is bounded. By Blaschke's selection theorem every subsequence has a convergent subsequence. For its limit both functions are constant, so it is the unit ball.
```

**13. Abstract (2)** (A2-opt 1; line 50 of draft 1)
Old:
```latex
(2) For every complex neighbourhood of the sphere of a fixed size the ball is locally unique among the bodies whose support functions
```
New:
```latex
(2) For every complex neighbourhood of the sphere of a fixed size there is, near the ball, no other body with constant $M_K$ and $P_K$ among the bodies whose support functions
```

**14. Abstract (3)** (A2-opt 2; line 50 of draft 1)
Old:
```latex
(3) In every dimension there are smooth convex bodies
```
New:
```latex
(3) In every dimension $d\ge3$ there are smooth convex bodies
```

**15. 1.4, after Theorem 1.8** (A2-opt 3; line 145 of draft 1)
Old:
```latex
The theorem in \cite{RAP} says that a function $\varphi$ as in (b) is not holomorphic on $Q_{\rho_d}$.
```
New:
```latex
By \cite[Theorem~1.3]{RAP} a function $\varphi$ as in (b) is not holomorphic on $Q_{\rho_d}$.
```

**16. 1.2, after Theorem 1.1** (A1-opt 1, A2-opt 4; line 81 of draft 1)
Old:
```latex
No smoothness and no closeness to a ball is assumed. For $N=2$ the theorem gives nothing.
```
New:
```latex
No smoothness and no closeness to a ball is assumed. Since $M_K$ and $P_K$ do not change under translations, the inequality $M_K(u)\ge\cos\frac\pi N\,P_K(u)$ holds also if the fixed subspace $E^\perp$ of the rotation is translated. For $N=2$ the theorem gives nothing. For $N\ge3$ Remark~\ref{r:sharp} gives the slightly better bound $c_2-c_1\le\tan^2\!\big(\frac\pi{2N}\big)\,c_2$, which for large $N$ is about half of $\frac{\pi^2}{2N^2}\,c_2$.
```

**17. 3.3, proof of Theorem 1.6** (A1-opt 3; line 272 of draft 1)
Old:
```latex
On the set of convex bodies with interior points $M_K(u)$ is a continuous function of $K$. Hence
```
New:
```latex
For fixed $u$ the number $M_K(u)$ is a continuous function of the convex body $K$: it is invariant under translations, monotone in $K$ and homogeneous of degree $n$, and if $0$ is an interior point of $K_\infty$, then $(1-\delta_i)K_\infty\subset K_i\subset(1+\delta_i)K_\infty$ with $\delta_i\to0$. Hence
```
