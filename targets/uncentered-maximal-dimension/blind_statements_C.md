# Blind statements C — uncentered-maximal-dimension (N029), third pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_C.md`, the scripts in `code_C/`
or any audit of them. You MAY read `NOTE.md`, `AUDIT.md` (first and second passes only, i.e. up to and including "Coordinator's verdict, second pass"),
the final paper `paper/uncentered-maximal-dimension/main.tex` (version 2), and published literature (Ivanisvili–Jaye–Nazarov 2017; Lerner 2010, 2026;
Besicovitch and Whitney-type covering arguments).

**Setting.** Cubes are closed and axis-parallel. A voxel set is a finite union of closed unit lattice cells of $\mathbb R^n$. For a voxel set $V$, a family of
closed cubes $Q_i\not\subset\operatorname{int}V$ with weights $\lambda_i>0$ (finitely or countably many) is a *$C$-cover* if $\sum_i\lambda_i1_{Q_i}\ge1$ a.e. on $V$ and
$\sum_i\lambda_i|Q_i|\le C|V|$. $V$ satisfies (FPL$_C$) if it has a $(C+\eta)$-cover for every $\eta>0$, and $C^{\rm cov}_n=\inf\{C:\text{every voxel set in }\mathbb R^n\text{ satisfies (FPL}_C)\}$.
Before this pass: $1+1.454\cdot10^{-5}\le C^{\rm cov}_n\le2^{n/2}$ for $n\ge2$.

For an open set $U\subsetneq\mathbb R^n$ let $\delta(c)=\operatorname{dist}_\infty(c,\mathbb R^n\setminus U)$, $B(c)=c+[-\delta(c),\delta(c)]^n$ for $c\in U$, and
$\rho_U(y)=\int_U1_{B(c)}(y)\,|B(c)|^{-1}\,dc$. Put $\kappa_n=\int_0^1\frac{nu^{n-1}}{1+u}\,du$ (so $\kappa_1=\log2$, $\kappa_2=2-2\log2$, and $\frac12<\kappa_n\le\frac12+\frac1{n+1}$).

For a centrally symmetric convex body $K\subset\mathbb R^n$ and $\lambda\in[0,1]$: $\mathcal K=\{c+rK\}$, $\lambda S=c+\lambda rK$ for $S=c+rK$, and
$M_\lambda f(x)=\sup\{|S|^{-1}\int_S|f|:S\in\mathcal K,\ x\in\lambda S\}$ ($M_1$ is the uncentered operator). Put
$\gamma_n(\lambda)=n\lambda^n\int_0^1t^{n-1}(1+\lambda-t)^{-n}\,dt$, so $\gamma_n(1)=\kappa_n$.

**R1 (pointwise coverage).** For every open $U\subsetneq\mathbb R^n$ (bounded or not, $|U|$ finite or not) and every $y\in U$: $\rho_U(y)\ge\kappa_n$. Equality holds when
$U$ is an open cube and $y$ its centre. (Check also measurability of $(c,y)\mapsto1_{B(c)}(y)$ and that $\int\rho_U=|U|$.)

**R2 (covering constant).** $C^{\rm cov}_n\le1/\kappa_n$ for every $n\ge1$; in particular $C^{\rm cov}_n<2$ for every $n$, $C^{\rm cov}_2\le1/(2-2\log2)=1.6294\ldots$ and
$C^{\rm cov}_3\le1/(3\log2-\frac32)=1.7258\ldots$. (The covering cubes must be closed cubes not contained in $\operatorname{int}V$, and the family must be finite or countable.)

**R3 (dimension-free level-set inequality).** For every centrally symmetric convex body $K\subset\mathbb R^n$, every $\lambda\in(0,1]$, every $t>0$ and every locally
integrable $f\ge0$ such that $U=\{M_\lambda f>t\}$ has finite measure:
$\int_Uf\le t|U|/\gamma_n(\lambda)$, and $\gamma_n(\lambda)>\lambda/(1+\lambda)$ for every $n$.

**R4 (consequences).** For every such $K$, $\lambda\in(0,1]$ and $1<p<\infty$:
(a) $\|M_\lambda f\|_p^p\ge\gamma_n(\lambda)\frac p{p-1}\|f\|_p^p$ for $0\le f\in L^p(\mathbb R^n)$; hence for $\lambda=1$ and $1<p<2$,
$\|M_1f\|_p\ge(\frac p{2(p-1)})^{1/p}\|f\|_p$ with a constant $>1$ that does not depend on $n$ or $K$ (cubes and Euclidean balls included);
(b) for measurable $E$ with $0<|E|<\infty$ and $0<t<1$: $|\{M_\lambda1_E>t\}|\ge\gamma_n(\lambda)|E|/t$, hence $\|M_\lambda1_E\|_p^p\ge(1+\gamma_n(\lambda)^p/(p-1))|E|$.

**R5 (sharpness for this kernel).** Let $r\ge1$, $m\ge r$ be integers, $L=2m+1$, $V=[0,L]^n$ with the $2n$ unit cells
$H_{i,\pm}=\{x:x_i\in[m\pm r,m\pm r+1],\ x_j\in[m,m+1]\ (j\ne i)\}$ removed, and $y=(m+\frac12,\dots,m+\frac12)$. Then $\rho_{\operatorname{int}V}(y)=\kappa_n$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R1, R3, R2, R4, then R5. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
