# Blind statements A — heat-smoothing-real (N213), first pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md` or any audit of
it. You may read `NOTE.md` §1–§3 (source, notation, known results) and cite the published results listed there (hypercontractivity,
Eskenazis–Ivanisvili, Ivanisvili–Nazarov Cor. 1.3, Clarkson's inequalities, Stein interpolation, Hahn–Banach), with exact references.

**Setting.** $\Omega_n=\{-1,1\}^n$ with uniform probability; $w_S=\prod_{j\in S}x_j$; $\Delta w_S=|S|w_S$; $e^{-t\Delta}w_S=e^{-t|S|}w_S$;
$\mathcal T^n_d$ = span of $w_S$ with $|S|\ge d$; $\mathcal P^n_k$ = span of $w_S$ with $|S|\le k$; $\sigma_i$ flips coordinate $i$;
$E_ig=\frac12(g+g\circ\sigma_i)$; $1<p<\infty$, $p'=p/(p-1)$, $r=\max\{p,p'\}$; $K_p=\max\{\sqrt{p-1},1/\sqrt{p-1}\}$;
$\alpha_p=1+\frac2\pi\arctan\frac{|p-2|}{2\sqrt{p-1}}$; $B_p(k)=\sup\{\|\Delta g\|_p/\|g\|_p:\ N\ge1,\ 0\ne g\in\mathcal P^N_k\}$; $T_m$ = Chebyshev polynomial.
(W): $\|\Delta f\|_p\ge c'd\|f\|_p$; (C1): $\|e^{-t\Delta}f\|_p\le e^{-cdt}\|f\|_p$; (C2): $\|e^{-t\Delta}f\|_p\le Ce^{-cdt}\|f\|_p$ (real $f\in\mathcal T^n_d$, constants depending only on $p$).

**R1 (weak form implies semigroup form).** Let $V\subset L^p(\Omega_n)$ be a $\Delta$-invariant subspace with $\|\Delta f\|_p\ge a\|f\|_p$ for all
$f\in V$, where $a>0$. Then $\|e^{-t\Delta}f\|_p\le C_pe^{-\kappa_pat}\|f\|_p$ for all $f\in V$, $t\ge0$, with $C_p,\kappa_p>0$ depending only on $p$
(not on $n$, $V$ or $a$). [The claimed values: $\theta_p=\pi\min\{\frac1p,\frac1{p'}\}$, $\kappa_p=\frac12\sin\frac{\theta_p}2$,
$C_p=\max\{e,\frac12+\frac1{\pi\sin(\theta_p/2)}\}$.] Consequently (W) and (C2) are equivalent.

**R2 (splitting inequality).** For every $g:\Omega_n\to\mathbb R$: $\|\Delta g\|_p^{\,r}+\|(n-\Delta)g\|_p^{\,r}\le n^r\|g\|_p^{\,r}$.

**R3 (weak form implies constant-one form with a loss).** If $1\le d\le n$, $a>0$ and $\|\Delta f\|_p\ge a\|f\|_p$ for all real $f\in\mathcal T^n_d$,
then $\|e^{-t\Delta}f\|_p\le e^{-\lambda t}\|f\|_p$ for all real $f\in\mathcal T^n_d$, $t\ge0$, with $\lambda=n-(n^r-a^r)^{1/r}\ge a^r/(rn^{r-1})$.
Consequently, for fixed $\theta\in(0,1]$ and the class $\{f\in\mathcal T^n_d: n\ge1,\ d\ge\theta n\}$, the statements (W), (C1), (C2) and
"$\|\Delta g\|_p\le(1-c)n\|g\|_p$ for all $g\in\mathcal P^n_k$, $k\le(1-\theta)n$" are equivalent (constants depending on each other, $p$, $\theta$).
Determine the constant in (C1) obtained from (W) with constant $c'$.

**R4 (top tails, sharp rate).** For $n\ge d$, real $f\in\mathcal T^n_d$, $t\ge0$: $\|e^{-t\Delta}f\|_p\le K_p^{\,n-d}e^{-dt}\|f\|_p$.

**R5 (top tails, constant one).** For real $f\in\mathcal T^n_d$: $\|e^{-t\Delta}f\|_p\le e^{-(n-B_p(n-d))t}\|f\|_p$ for all $t\ge0$. Hence, using
$B_p(k)\le10k^{\alpha_p}$ (Ivanisvili–Nazarov Cor. 1.3), (C1) holds with $c=\frac12$ whenever $n-d\le(n/20)^{1/\alpha_p}$.

**R6 (top tails, any Banach space).** For every Banach space $X$, $p\in[1,\infty]$, $f:\Omega_n\to X$ with Walsh spectrum in $\{|S|\ge d\}$,
$k=n-d$, $t\ge0$: $\|e^{-t\Delta}f\|_{L^p(X)}\le2^{\,n-d}e^{-dt}\|f\|_{L^p(X)}$ and $\|e^{-t\Delta}f\|_{L^p(X)}\le e^{-(n-k^2)t}\|f\|_{L^p(X)}$.

**R7 (narrow spectrum, any Banach space).** For every Banach space $X$, $p\in[1,\infty]$, $f:\Omega_n\to X$ with Walsh spectrum in
$\{d\le|S|\le d+m\}$, $t\ge0$: $\|e^{-t\Delta}f\|_{L^p(X)}\le T_m(3)e^{-dt/2}\|f\|_{L^p(X)}$; hence $\|\Delta f\|_{L^p(X)}\ge\frac d{2T_m(3)}\|f\|_{L^p(X)}$.

**R8 ($L^\infty$ Bernstein constant).** $\sup\{\|\Delta g\|_\infty/\|g\|_\infty:\ 0\ne g\in\mathcal P^n_k\}\ge n-\frac14-o(1)$ as $n\to\infty$ for
$k\ge\frac\pi2\sqrt n\,(1+o(1))$.

**R9 (barrier for the $L^p\to L^2$ route).** For $1<p<2$ and $\rho>\sqrt{p-1}$, and every fixed $d\ge1$:
$\sup_{n}\sup_{0\ne f\in\mathcal T^n_d}\|e^{-t\Delta}f\|_2/\|f\|_p=\infty$, where $\rho=e^{-t}$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis, and
check each constant.
