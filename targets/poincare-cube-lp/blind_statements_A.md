# Blind statements A — poincare-cube-lp (N205)

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`,
`NOTE.md`'s ledger, or any audit.

**Setting.** On $\{-1,1\}^n$ with uniform measure, $|\nabla f|^2(x)=\sum_{y\sim x}\big(\frac{f(x)-f(y)}2\big)^2$ (neighbours differ in one
coordinate). For $1<p<2$ put $R_p(f)=\mathbb E|\nabla f|^p/(\mathbb E|f|^p-|\mathbb Ef|^p)$ for non-constant $f$,
$\kappa_{p,n}^p=\inf_fR_p(f)$ over non-constant $f$ on $\{-1,1\}^n$, and $\kappa_p=\inf_n\kappa_{p,n}$ (the best constant in
$\kappa_p(\mathbb E|f|^p-|\mathbb Ef|^p)^{1/p}\le(\mathbb E|\nabla f|^p)^{1/p}$). Let $s_\alpha$ be the smallest positive zero of
$N_\alpha(x)={}_1F_1(-\frac\alpha2;\frac12;\frac{x^2}2)$, $p'=p/(p-1)$, $\delta=2-p$. Known (Ivanisvili–Nazarov–Volberg): $\kappa_p\ge s_{p'}$.
Note $R_p(x_1)=1$, so $\kappa_p\le1$.

**R1.** As $\delta\to0^+$, $1-s_{p'}=\sigma\delta+O(\delta^2)$ with $\sigma=\frac12\big(e^{1/2}\int_0^1e^{-t^2/2}dt-1\big)=0.20534\ldots$

**R2 (local minimality of the dictator, uniformly in $n$).** There are $\delta_0>0$ and $\eta_0>0$ such that for every
$p\in[2-\delta_0,2)$, every $n\ge1$ and every $g:\{-1,1\}^n\to\mathbb R$ with $\mathbb E[x_1g]=0$, $\|g\|_\infty\le\eta_0$ and
$\max_x|\nabla g|(x)\le\eta_0$, one has $R_p(x_1+g)\ge1$, with equality iff $g\equiv0$. (Also decide whether, for $p\le1.5$, one may
take $\eta_0=\frac12$.)

**R3 (fixed dimension).** For every $n\ge1$ there is $p_n<2$ such that $\kappa_{p,n}=1$ for all $p\in[p_n,2)$; that is,
$\mathbb E|f|^p-|\mathbb Ef|^p\le\mathbb E|\nabla f|^p$ for all $f$ on $\{-1,1\}^n$ and $p\in[p_n,2)$. In particular $\kappa_{p,n}>s_{p'}$ there.

**R4 (ceiling of the two-point method).** Let $1<p<2$ and let $M:\mathbb R\times[0,\infty)\to\mathbb R$ satisfy
$M(x,u)\ge\frac12\big[M(x+a,\sqrt{a^2+u^2})+M(x-a,\sqrt{a^2+u^2})\big]$ for all $x,a\in\mathbb R$, $u\ge0$, together with
$M(x,u)\ge C(|x|^p-\kappa^{-p}u^p)$ for some $C,\kappa>0$, and $M(0,0)\le0$. Then $\kappa\le1/s_p$, where $s_p>1$ is Davis' sharp constant in
$\|B_\tau\|_p\le s_p\|\tau^{1/2}\|_p$ for Brownian motion stopped at stopping times $\tau$. Moreover $1/s_p=1-\sigma\delta+O(\delta^2)$ with
the same $\sigma$ as in R1.

**R5.** $\kappa_p<1$ for every $p\in[1,1.1122]$ (at $p=1$ read the inequality with $p=1$). A rigorous (e.g. computer-assisted,
interval-arithmetic) verification is acceptable.

**R6.** For $2\log_2\frac32\le p\le2$ and every $f:\{-1,1\}^n\to\{-1,1\}$, $R_p(f)\ge1$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis
or citation you needed (with exact hypotheses).
