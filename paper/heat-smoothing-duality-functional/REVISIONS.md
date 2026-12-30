Curated by Paata Ivanisvili

# REVISIONS: paper/heat-smoothing-duality-functional

## Version 0.9 (30 December 2026, 11:58 PT) to version 1.0 (30 December 2026, 12:50 PT)
Version 0.9: `main.tex` md5 911870d52b2502d7726788d02f530c05, 10 pages; read by both auditors. Version 1.0: 11 pages, `main.tex` md5 4099c182acb35d0a607db049eba7df9a. No number of a theorem, lemma or equation has changed. "Audit 1, issue x" is in `AUDIT_paper_1.md`, "audit 2, Fx or Ox" in `AUDIT_paper_2.md`. Reasons and the items that were not applied: `STATUS.md`. These are all changes:

**1. abstract** (audit 1, issue 1)

Old:
```latex
with equality for centred real Gaussian functions.
```
New:
```latex
with equality for $R(x)=c\,e^{-|x|^2/4v}$, $v>0$.
```

**2. references, [Gra81]** (audit 1, issue 2)

Old:
```latex
J.\ Math.\ Phys.\ \textbf{22} (1981), 303--305.
```
New:
```latex
J.\ Math.\ Phys.\ \textbf{22} (1981), no.~2, 303--305.
```

**3. references, [Gra86]** (audit 1, issue 2)

Old:
```latex
Rep.\ Math.\ Phys.\ \textbf{24} (1986), 327--331.
```
New:
```latex
Rep.\ Math.\ Phys.\ \textbf{24} (1986), no.~3, 327--331.
```

**4. references, [Weh79]** (audit 1, issue 2)

Old:
```latex
Rep.\ Math.\ Phys.\ \textbf{16} (1979), 353--358.
```
New:
```latex
Rep.\ Math.\ Phys.\ \textbf{16} (1979), no.~3, 353--358.
```

**5. Section 1.1, credits** (audit 2, F1)

Old:
```latex
The change of $W$ with the width $z$ seems not to have been considered in this form.
```
New:
```latex
The entropy of the density $(a,k)\mapsto|\ip{g_{a,k}}R|^2$, where the $g_{a,k}$ are the phase space translates of another state $g$, for example of a squeezed state, was studied by Bu\v{z}ek, Keitel and Knight \cite{BKK95}; for squeezed states they reduce the lower bound to the theorem of Lieb by a unitary transformation. We did not find a study of $W$ as a function of the complex width~$z$.
```

**6. references, [BKK95]** (audit 2, F1)

Old:
```latex
\bibitem[Car91]{Car91}
```
New:
```latex
\bibitem[BKK95]{BKK95} V.~Bu\v{z}ek, C.~H.~Keitel, P.~L.~Knight, \emph{Sampling entropies and operational phase-space measurement. I. General formalism}, Phys.\ Rev.\ A \textbf{51} (1995), no.~3, 2575--2593.

\bibitem[Car91]{Car91}
```

**7. Theorem 1.4(c)** (audit 2, O1)

Old:
```latex
For $p=4$ this is so for $m=6$.
```
New:
```latex
For $p=4$ this is so for $m=6$, and for every $p\ge6$ it is so for all $m\ge5$.
```

**8. Section 1.2, after Theorem 1.4** (consequence of O1 (merger))

Old:
```latex
the function $u$ in our proof of (c) is concentrated at two opposite points of the cube, and for $p=4$ it gives nothing for $m\le5$.
```
New:
```latex
for $p=4$ the function $u$ in our proof of (c) is concentrated at two opposite points of the cube, and it gives nothing for $m\le5$.
```

**9. Section 3.5, end** (audit 2, O1; first sentence, words with d=m, last sentence: merger)

Old:
```latex
(rounded; the numbers $\kappa_j$ were computed in rational arithmetic).
```
New:
```latex
(rounded; the numbers $\kappa_j$ were computed in rational arithmetic).

It remains to prove the statement for $p\ge6$ in Theorem~\ref{thm:M}(c). The numbers above belong to the function $u$ in the proof of Proposition~\ref{prop:char}, and for large $p$ another function is better. Let $m=5$, $\mathsf S=x_1+\dots+x_5$ and $\rho=e^{-\sigma}$, and let $u$ be the indicator function of the set $\{|\mathsf S|\ge3\}$. Then $\M u=\M u^2=\frac38$, and the Walsh coefficients of $u/\M u$ are $\frac13$ and $-\frac13$ at the sets with two and four elements, and $0$ at the sets with an odd number of elements. In $(P_\sigma u/\M u)^\alpha$ the coefficients at these sets are $\rho^2(\frac\alpha3+O(\rho))$ and $\rho^4\bigl(-\frac\alpha3+3\alpha(\alpha-1)\frac19+O(\rho)\bigr)$, since a set of four elements has three partitions into pairs. As in the proof of Proposition~\ref{prop:char} we get
\[
\liminf_{\sigma\to\infty}\bigl(M_f(\sigma)+5\sigma\bigr)\ge\frac12\log\Bigl(\bigl(\tfrac38\bigr)^\alpha q(\alpha)\Bigr),\qquad q(\alpha)=1+\frac{10}9\alpha^2+\frac59\alpha^2(2-\alpha)^2 .
\]
Here $q'=\frac{20}9\bigl(1-(1-\alpha)^3\bigr)$ and $q''=\frac{20}3(1-\alpha)^2$. For $\frac23\le\alpha\le1$ we have $q\,q''\le\frac83\cdot\frac{20}{27}<2$ and $(q')^2>4$, so $\log q(\alpha)-\alpha\log\frac83$ is concave on this interval. It is $0$ for $\alpha=1$, and it is positive for $\alpha=\frac23$, because $q(\frac23)^3=(\frac{1409}{729})^3>(\frac83)^2$. Hence $(\frac38)^\alpha q(\alpha)>1$ for $\frac23\le\alpha<1$, that is, for all $p\ge6$. So for $p\ge6$ inequality \eqref{eq:strong} with $d=m$ is false for $m=5$ and large $\sigma$. If it is false for $m$, then it is false for $m+1$: take the same $u$, and multiply $v$ by $x_{m+1}$. By Proposition~\ref{prop:chain}(a) $M_f$ is not convex in these cases.
```

**10. abstract** (audit 2, O2)

Old:
```latex
For these $f$ and even $m$ the decay of
```
New:
```latex
For these $f$ the decay of
```

**11. Theorem 1.4(d)** (audit 2, O2)

Old:
```latex
for all even $m$, $f=x_1x_2\cdots x_m$ and $\frac1m\le\sigma\le1$.
```
New:
```latex
for all $m\ge1$, $f=x_1x_2\cdots x_m$ and $\frac1m\le\sigma\le1$.
```

**12. Section 3.6, begin** (audit 2, O2)

Old:
```latex
Let $m$ be even, $f=x_1\cdots x_m$,
```
New:
```latex
First let $m$ be even, $f=x_1\cdots x_m$,
```

**13. Section 3.6, end** (audit 2, O2)

Old:
```latex
+C_\alpha\log k+\log2\le C_\alpha'\sqrt{m\sigma} .\qed
\]
```
New:
```latex
+C_\alpha\log k+\log2\le C_\alpha'\sqrt{m\sigma} .
\]
Now let $m$ be odd and $f'=x_1\cdots x_{m-1}$. If $u$ and $v'$ do not depend on $x_m$ and $v=x_mv'$, then $\M f(P_\sigma u)^\alpha P_\sigma v=e^{-\sigma}\M f'(P_\sigma u)^\alpha P_\sigma v'$. So $M_f(\sigma)\ge M_{f'}(\sigma)-\sigma$, and for $(m-1)\sigma\ge1$ the claim follows from the even case, since $\sigma\le\sqrt{m\sigma}$. If $(m-1)\sigma<1$, then $1\le m\sigma<2$, and the choice $u=1$, $v=f$ gives $M_f(\sigma)\ge-m\sigma\ge-2\sqrt{m\sigma}$.\qed
```

**14. Section 1.3** (audit 2, O3)

Old:
```latex
and \eqref{eq:SC} is an equality. Its analogue in Gauss space is true (Remark~\ref{rem:gaussSC}).
```
New:
```latex
and \eqref{eq:SC} is an equality. Its analogue in Gauss space is true (Remark~\ref{rem:gaussSC}). Since $\M|R|\,N|R|\le\M R\,NR$, inequality \eqref{eq:SC} would give $\M R\,NR\ge\frac d{1+\alpha}\M R^2$. This would remove the logarithms from the main estimate in \cite{Cort26}, which says that $\M R\,NR\ge\frac d{1024(1+\lfloor\log_2d\rfloor)^2}\,\M R^2$.
```

## Version 0.9 (30 December 2026, 11:58 PT)
First version, written by the integrator of `targets/heat-smoothing-7P`. Differences from the text `constructor_P_v2.md`: Theorem 2 is left out (it is contained in `paper/heat-smoothing-gauss-space`, Theorem 1.2(c)); Theorem 4(c) is left out (not used); the second step of the proof of Theorem 1 is new (Lemma 2.4); Theorem 1.2, Corollary 1.3, Theorem 1.4(d) and Proposition 1.5 are added. Sources of every proof: table in `targets/heat-smoothing-7P/AUDIT.md`.
