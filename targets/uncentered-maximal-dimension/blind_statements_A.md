# Blind statements A — uncentered-maximal-dimension (N029), first pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`, `code_A/` or any
audit of them. You may read `NOTE.md` §1–§3 and cite published results (Lerner 2010 on the rising sun for the uncentered maximal function;
Ivanisvili–Jaye–Nazarov 2017; reverse Hardy inequalities; Newton's theorem / mean value property) and the in-project verified paper
`paper/maximal-lower-bound/main.tex` (problem N024: sharpness of $(p/(p-1))^{1/p}$ in dimension one and for parallelepipeds).

**Setting.** $K\subset\mathbb R^n$ a centrally symmetric convex body; $\mathcal K$ its shifts and dilates; for $\lambda\in[0,1]$,
$M_\lambda f(x)=\sup\{\frac1{|S|}\int_Sf:\ S\in\mathcal K,\ x\in\lambda S\}$ ($\lambda S$ = the homothetic copy of ratio $\lambda$ about the centre of $S$);
$M=M_1$ (uncentered). $R_p(f)=\|M_1f\|_p^p/\|f\|_p^p$ and $c_K(n,p)=\inf\{R_p(f):0\le f\in L^p,\ f\ne0\}=(1+\varepsilon^*(n,p,1))^p$. "Cube" = axis-parallel
cube ($K=[-1,1]^n$), "ball" = Euclidean ball. All functions are non-negative.

**R1 (cubes: monotonicity in $n$).** $c_{\rm cube}(n+1,p)\le c_{\rm cube}(n,p)$ for all $n\ge1$, $p>1$, and $c_{\rm cube}(1,p)=\frac p{p-1}$; hence
$\varepsilon^*_{\rm cube}(n,p,1)\le(\frac p{p-1})^{1/p}-1$ for every $n$.

**R2 (cubes: a fractional-partition criterion).** For a finite union $V$ of closed lattice cubes (a voxel set) let $\mathcal Q(V)$ be the closed
cubes $Q$ (any position and size) with $Q\not\subset\operatorname{int}V$. Say (FPL$_{n,C}$) holds if for every voxel set $V\subset\mathbb R^n$ and every
$\eta>0$ there are $Q_i\in\mathcal Q(V)$, $\lambda_i>0$ with $\sum_i\lambda_i1_{Q_i}\ge1$ a.e. on $V$ and $\sum_i\lambda_i|Q_i|\le(C+\eta)|V|$.
If (FPL$_{n,C}$) holds, then $\int_{\{Mf>t\}}f\le C\,t\,|\{Mf>t\}|$ for all $f\in C_c^+(\mathbb R^n)$, $t>0$, and consequently
$\|M_{\rm cube}f\|_p^p\ge\frac p{(p-1)C}\|f\|_p^p$ for all $f\in L^p$. In particular (FPL$_{n,1}$) implies $c_{\rm cube}(n,p)=\frac p{p-1}$ for every $p>1$.
Also: (FPL$_{1,1}$) holds.

**R3 (K-radial functions).** For every symmetric convex body $K$ and every $f=\varphi(\|x\|_K)$ with $\varphi$ non-increasing, $f\in L^p$:
$R_p(f)\ge\frac p{p-1}$.

**R4 (products, cubes).** For $g\ge0$ on $\mathbb R$ let $m_sg(y)=\sup\{\frac1{|I|}\int_Ig:\ |I|=s,\ y\in I\}$ and $\rho(g)=\sup_{s>0}\|m_sg\|_p^p/\|g\|_p^p$.
Then $R_p(g^{\otimes n})\ge\rho(g)^n$ for the cube basis, and $\rho(1_{[0,1]})=\frac{p+3}{p+1}$.

**R5 (balls: growth).** (a) If $f(x)=\varphi(|x|)$ with $\varphi$ non-increasing, then $M_{\rm ball}f(x)\ge\frac12f(x/\sqrt2)$, hence $R_p(f)\ge2^{n/2-p}$.
(b) For $f_R=1_{[0,1]}(x_1)1_{\{|x'|\le R\}}$: $\liminf_{R\to\infty}R_p(f_R)\ge2^{-p}\sqrt{(n+2)/2}$ for the ball basis.

**R6 (comparison in $\lambda$).** For every $K$ and $\lambda\in[0,1]$: $M_\lambda f\ge(\frac{1+\lambda}2)^nM_1f$ pointwise.

**R7 (balls, small $\lambda$).** Let $n\ge3$, $f=\min(1,|x|^{2-n})$, and
$\kappa_n(\lambda)=\max\{\max_{\lambda\le v\le1+\lambda}\frac12v^{n-2}(n-(n-2)(v-\lambda)^2),\ \frac n2\lambda^{n-2}\}$. Then $M_\lambda f\le\kappa_n(\lambda)f$ pointwise for the
ball basis; hence $\varepsilon^*(n,p,\lambda)\le\kappa_n(\lambda)-1$ for every $p>\frac n{n-2}$, and $\kappa_n(\lambda)=1+(n-2)\lambda+O(n^2\lambda^2)$ as $\lambda\to0$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis and check every
constant. Priority if time is short: R2, R1, R3, R5, R7, then R4, R6.
