# Blind statements D — chemotaxis-bound (N178), fourth pass

Level 1: hypotheses and conclusions only. Reconstruct proofs independently, without reading `constructor_D.md`, `code_D/` or any audit of
them. You MAY read `NOTE.md`, `AUDIT.md` (up to and including "Coordinator's verdict, third pass"), the verified earlier write-ups
`constructor_A.md`, `constructor_B.md`, `constructor_C.md`, the paper `paper/chemotaxis-bound/main.tex`, and the published literature
(Revuz–Yor; Kiselev–Nazarov–Ryzhik–Yao, arXiv:2004.06441).

**Setting** (as in `NOTE.md` §2). $r_1=2^{-1/2}$; $H$ is the radial potential (4.11) of the source with parameter $\gamma$ ($H\in C^{1,1}$,
$\nabla H=0$ on $B_{r_1}$, $H'(r)=-\gamma(r^2-r_1^2)/(2r)$ on $[r_1,1]$, $H'(r)=-\gamma/(4r)$ for $r\ge1$). $X$ solves $dX=\nabla H(X)\,dt+\sqrt2\,dB$ in
$\mathbb R^2$; $p_t(x,y)$ is the density at $y$ of $X_t$ started at $x$; $\|P_t\|_{1\to\infty}=\operatorname{ess\,sup}_{x,y}p_t(x,y)$ and
$N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}$. $R=|X|$; $D_t(r_0,r)$ is the density of $R_t$ with respect to $r\,dr$ when $R_0=r_0$ (so $D_t/2\pi$ is
the planar density of $X_t$ started uniformly on the circle of radius $r_0$). Put $A_t=\int_0^tR_u^{-2}\,du$ and $\vartheta(a)=\sum_{l\in\mathbb Z}e^{-l^2a}$.

**Verified results you may use as black boxes** (third pass, `constructor_C.md`; first pass, `constructor_A.md`):
(C5.1) for $\gamma\ge100$ and $t\ge1$: $D_t(r_0,r)\le K_\gamma:=\max\{640\pi,\,66.9+60.9\gamma^{1/4}\}$ for all $r_0,r>0$;
the first-passage and on-diagonal estimates of `constructor_C.md` §§2–5 (Theorem 4.1, Corollary 4.2, Lemmas 4.3 and 4.5, Remark 2.3);
Proposition C of `constructor_A.md` (interior bound, any data); Theorem A1 of `constructor_A.md` (lower bound $\|P_{t_*}\|_{1\to\infty}\ge c\gamma^{1/2}/T$ at some
$t_*\in[T,T(1+12\gamma^{-1/2})]$ for $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$).

**R1 (skew product).** For $x\ne0$, a.s. $X_t\ne0$ for all $t$; given the radial path, $\arg X_t-\arg X_0$ is a centred Gaussian with variance $2A_t$.
Hence for Borel $f\ge0$ and $0\le s\le t$: $\mathbb E_xf(X_t)\le\frac1{2\pi}\mathbb E_{|x|}\big[\vartheta(A_s)\int_0^{2\pi}f(R_te^{i\theta})\,d\theta\big]$.

**R2 (angular–radial domination).** For $\gamma\ge100$, $s>0$, $t\ge s+1$ and $x\ne0$, for a.e. $y$:
$p_t(x,y)\le\frac1{2\pi}\mathbb E_{|x|}\big[\vartheta(A_s)\,D_{t-s}(R_s,|y|)\big]\le\frac{K_\gamma}{2\pi}\,\mathbb E_{|x|}[\vartheta(A_s)]\le\frac{K_\gamma}{2\pi}\big(C_1+C_2|x|/\sqrt s\big)$
with absolute constants $C_1,C_2$ (the write-up has $12.2$ and $1.78$; any absolute constants suffice).

**R3 (data in a ball).** For $\gamma\ge100$, $t\ge2$, $\rho\ge0$ and $\rho_0\in L^1$ supported in $\bar B_\rho$: $\|P_t\rho_0\|_\infty\le C\gamma^{1/4}(1+\rho)\|\rho_0\|_1$ with
an absolute constant $C$. In particular non-radial data in a fixed ball obey the radial order $O(\gamma^{1/4})$.

**R4 (all data).** For $\gamma\ge100$ and $t\ge2$: $\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$ with an absolute constant $C$ (the write-up has $10^3$).

**R5 (exponent).** Consequently, with Theorem A1, the exponent $\beta_2$ defined by $N(\gamma,2)=\gamma^{\beta_2+o(1)}$ (if it exists; otherwise the lim inf and
lim sup of $\log N(\gamma,2)/\log\gamma$) lies in $[\frac12,\frac34]$, compared with the source's bound $N(\gamma,1)\le C\gamma$.

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis you need.
Priority: R4, R2, R1, R3, R5. Numerics are allowed as evidence only (one or two threads, each run under 10 minutes).
