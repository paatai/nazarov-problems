Curated by Paata Ivanisvili

# REVISIONS: paper/two-weight-no-finite-certificate

## Version 1.0 (30 December 2026), after two paper audits
12 changes against version 0.9 (md5 f6f29bbbcc492bd1411623af73547705). Every old text occurs exactly once in version 0.9. A1, A2: the two audits.

**1.** Abstract (A1-6; cosmetic): double negation.

Old:
```latex
characterizes the two-weight inequality, for no operator $T$ with a smooth homogeneous symbol that is not constant.
```
New:
```latex
characterizes the two-weight inequality for any operator $T$ with a smooth homogeneous symbol that is not constant.
```

**2.** Abstract (A1-1a; minor): hypothesis on the symbols of the auxiliary operators.

Old:
```latex
the images of $f$ under any finite number of other homogeneous multiplier operators.
```
New:
```latex
the images of $f$ under any finite number of other homogeneous multiplier operators whose symbols are smooth on an open dense set.
```

**3.** Abstract (A1-2; minor): growth condition (1.5).

Old:
```latex
that no local expression $\Phi(x,f(x),Tf(x))$, quadratic or not, whose integral is zero
```
New:
```latex
that no local expression $\Phi(x,f(x),Tf(x))$ of polynomial growth, quadratic or not, whose integral is zero
```

**4.** Section 1.1 (A1-3, A2-1; minor): what the companion paper [DC] proves.

Old:
```latex
In \cite{DC} it was shown that for one multiplier operator, for the vector of the Riesz transforms and for some other systems on $\R^n$, $n\ge2$, conditions of this form hold only for trivial pairs of weights. But for $n\ge3$ and the system of all Riesz transforms of order two they are not trivial \cite[Proposition~6.1]{DC}.
```
New:
```latex
In \cite{DC} it was shown that for one multiplier operator and for the vector of the Riesz transforms on $\R^n$, $n\ge2$, a condition of this form holds only if $v\le b\le Cu$ with a constant $b$, and that for systems with real-analytic symbols in the plane it holds only if $v$ is bounded on bounded sets. But for $n\ge3$ and the system of all Riesz transforms of order two it holds also for some unbounded weights $u=v$ \cite[Proposition~6.1 and Remark~6.2]{DC}.
```

**5.** Section 1.1 (A1-8; cosmetic): language.

Old:
```latex
This suggests to admit more operators in the vector $F$,
```
New:
```latex
This suggests admitting more operators in the vector $F$,
```

**6.** Section 1.2, after Corollary 1.3 (A1-1b; minor): the same hypothesis on the auxiliary operators.

Old:
```latex
So for no such operator $T$ on $\R^n$, $n\ge2$, the existence of a certificate with a given finite set of auxiliary operators is a criterion for the two-weight inequality,
```
New:
```latex
So for no such operator $T$ on $\R^n$, $n\ge2$, is the existence of a certificate with a given finite set of auxiliary operators of this kind a criterion for the two-weight inequality,
```

**7.** Section 1.2, after Corollary 1.3 (A1-O2, A2-O1; optional, both reports): stronger conclusion for u = |x|^(-a).

Old:
```latex
The weights in the corollary do not depend on the auxiliary operators.
```
New:
```latex
The weights in the corollary do not depend on the auxiliary operators. For $u=|x|^{-a}$ with $n-2<a<n$, $a>0$, there is no certificate for any weight $v\ne0$; see Section~\ref{ss:end}.
```

**8.** Section 1.2, after Corollary 1.3 (A1-4; cosmetic): the cones have to be symmetric.

Old:
```latex
directional Hilbert transforms, and projections onto finitely many cones in the frequency space.
```
New:
```latex
directional Hilbert transforms, and projections onto finitely many cones $\Lambda=-\Lambda$ with piecewise smooth boundaries in the frequency space.
```

**9.** Section 1.3, last sentence (A1-7; cosmetic): language.

Old:
```latex
and here the condition $a>n-2$ comes from.
```
New:
```latex
and this is where the condition $a>n-2$ comes from.
```

**10.** Section 1.4 (A2-2; cosmetic): what [DC] proves on annihilators.

Old:
```latex
In \cite{DC} all annihilators, that is all $N$ with \eqref{eq:a}, were determined for one operator, for the vector of the Riesz transforms, and for systems with real-analytic symbols in the plane, where they are polynomials.
```
New:
```latex
In \cite{DC} all annihilators, that is all $N$ with \eqref{eq:a} for all $f\in\cS_0$, were determined for one operator and for the vector of the Riesz transforms; for real-analytic symbols in the plane that are linearly independent together with $1$ it was shown that they are polynomials.
```

**11.** Section 2.3 (A1-5; cosmetic): where the restricted symbols are needed.

Old:
```latex
and let $T_j^\Pi$ be the operators on $\Pi=\R^2$ with the symbols $m_j|_\Pi$.
```
New:
```latex
and let $T_j^\Pi$ be the operators on $\Pi=\R^2$ with the symbols $m_j|_\Pi$. We apply them only to functions in $\cS_{V_\Pi}(\R^2)$; so only the values of $m_j$ on the cone over $V_\Pi\cup(-V_\Pi)$ are needed, where $m_j$ is smooth.
```

**12.** Section 2.5, after the proof of Theorem 1.2 (new paragraph) (A1-O2, A2-O1; optional, both reports): bound for the degree of P, and the proof of No. 7.

Old:
```latex
By Lemma~\ref{lem:poly} this is \eqref{eq:planes} with $P=|m_1'(\varphi_0)|^{-2}A_{\varphi_0}$. \qed
```
New:
```latex
By Lemma~\ref{lem:poly} this is \eqref{eq:planes} with $P=|m_1'(\varphi_0)|^{-2}A_{\varphi_0}$. \qed

The proof also gives a bound for the degree of $P$. By \eqref{eq:slab} $\int_\Pi|A_{\varphi_0}|(1+|x'|)^{-L}dx'<\infty$, so the degree is less than $L-2$, and $P=0$ if $L\le2$. Hence, if $\int_{\R^n}u(x)(1+|x'|)^{-2}dx<\infty$, then there is a certificate only for $v=0$. For $n-2<a<n$, $a>0$, the weight $u=|x|^{-a}$ has this property, because $\int_{\R^2}|x'|^{n-2-a}(1+|x'|)^{-2}dx'<\infty$.
```

## Version 0.9 (30 December 2026, 12:08 PT)
First version, 8 pages.
