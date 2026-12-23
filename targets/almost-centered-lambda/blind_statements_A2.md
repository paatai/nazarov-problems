Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1), addendum: superlevel sets of positive superharmonic functions

This file contains statements only. A reader should be able to prove or refute them from this file alone.

**Notation.** $n\ge3$, $p_0=\frac n{n-2}$, $|E|$ is Lebesgue measure on $\mathbb R^n$. A superharmonic function on $\mathbb R^n$ is lower semicontinuous, with values in $(-\infty,\infty]$, not identically $\infty$, and at every point at least its average over every ball with this centre. For a centrally symmetric convex body $K\subset\mathbb R^n$, $M_0^Kf(x)=\sup_{r>0}|rK|^{-1}\int_{x+rK}f$ is the centred maximal operator.

**Theorem S.** Let $f\ge0$ be a superharmonic function on $\mathbb R^n$, $n\ge3$. Then the function $t\mapsto t^{p_0}\,|\{f>t\}|$, with values in $[0,\infty]$, is non-increasing on $(0,\infty)$. In other words
$$|\{f>s\}|\ \ge\ \Bigl(\frac ts\Bigr)^{\frac n{n-2}}\,|\{f>t\}|\qquad(0<s<t).$$
(For $f(x)=\min(1,|x|^{2-n})$ there is equality for all $0<s<t<1$.)

**Corollary S1.** Let $\Omega\subset\mathbb R^n$, $n\ge3$, be a bounded open set with smooth boundary, and let $u$ be its equilibrium potential: $u=1$ on $\overline\Omega$, $u$ is harmonic in $\mathbb R^n\setminus\overline\Omega$, continuous, and $u(x)\to0$ as $|x|\to\infty$. Let $\partial_\nu u<0$ be the outer normal derivative on $\partial\Omega$, taken from outside. Then
$$\int_{\partial\Omega}\frac{dS}{|\partial_\nu u|}\ \ge\ \frac n{n-2}\,|\Omega| ,$$
with equality for balls.

**Corollary S2.** Let $K\subset\mathbb R^n$, $n\ge3$, be a centrally symmetric convex body and let $0\le f\in L^1_{\rm loc}(\mathbb R^n)$ satisfy $M_0^Kf=f$ a.e. Then $t\mapsto t^{p_0}|\{f>t\}|$ is non-increasing on $(0,\infty)$.

**What may be used:** classical potential theory (Riesz decomposition, mollification of superharmonic functions, Green's identities), Sard's theorem, the coarea formula.
