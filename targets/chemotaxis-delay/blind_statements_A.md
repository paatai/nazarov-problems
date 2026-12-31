Curated by Paata Ivanisvili

# Statement to be proved or refuted (N179, part (b))

**Setting.** For $\gamma>8$ let $H$ be the radial $C^{1,1}$ function on $\mathbb R^2$ with, $r=|x|$,
$$H=\tfrac{\gamma}{8}(1-\log2)\ \ (r<\tfrac1{\sqrt2}),\qquad H=\tfrac{\gamma}{4}(\log r+1-r^2)\ \ (\tfrac1{\sqrt2}\le r<1),\qquad H=-\tfrac{\gamma}{4}\log r\ \ (r\ge1),$$
$\mu=e^H\,dx$ (a finite measure). Let $f(x,t)$ be the solution of $\partial_tf=\Delta f+\nabla H\cdot\nabla f$ with $f(\cdot,0)=f_0\in L^\infty(\mathbb R^2)\cap L^2(\mu)$ (signed data are allowed),
$$\bar f=\frac{\int f_0\,d\mu}{\mu(\mathbb R^2)},\qquad Z(t)=\int(f(\cdot,t)-\bar f)^2\,d\mu .$$

**Known** (Kiselev, Nazarov, Ryzhik, Yao, J. Eur. Math. Soc. 25 (2023), Theorem 6.2; arXiv:2004.06441): there are absolute constants $C,c>0$ such that for large $\gamma$, every $\sigma\in(0,1)$ and $t_1=C(1+\log\sigma^{-1}+\log\gamma)$
$$Z(t)\le\max\Big\{\sigma e^{-H(0)}\|f_0\|_{L^1(\mu)}^2,\ (c\gamma(t-t_1))^{-(\gamma-8)/8}\|f_0\|_\infty^2\Big\}\qquad(t\ge t_1).\tag{1}$$
Also known (their Theorem 3.1): $\rho=fe^H$ satisfies $\|\rho(\cdot,t)\|_\infty\le C\max\{t^{-1},\gamma\}\|\rho(\cdot,0)\|_1$.
In Remark 6.3 the authors write that the $\log\gamma$ in $t_1$ "is likely not optimal". The bound $\|\rho(\cdot,t)\|_\infty\le C\|\rho(\cdot,0)\|_1$ for $t\ge1$, by which they hoped to remove it, is false (this project).

**Claim.** The $\log\gamma$ can be removed: there are absolute constants $\gamma_0,C,c>0$ such that (1) holds with
$$t_1=C(1+\log\sigma^{-1})$$
for all $\gamma\ge\gamma_0$, all $\sigma\in(0,1)$, all $f_0\in L^\infty\cap L^2(\mu)$ and all $t>t_1$.

**Task for the blind reader.** Prove the claim, or refute it, with complete arguments (level 1: from this page and the literature only). State what is used from the literature. No constant has to be computed, but every constant must be independent of $\gamma$, $\sigma$, $f_0$ and $t$.
