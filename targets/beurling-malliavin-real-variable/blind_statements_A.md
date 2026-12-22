Curated by Paata Ivanisvili

# Blind statements (N151, target `beurling-malliavin-real-variable`)

Definitions, hypotheses and conclusions only. Please prove or refute each statement from scratch, without consulting any other file of this folder.

## Definitions

* $dP(x)=\dfrac{dx}{\pi(1+x^2)}$, $L^1(P)=L^1(\mathbb R,dP)$; $P_\varepsilon(s)=\dfrac{\varepsilon}{\pi(s^2+\varepsilon^2)}$ for $\varepsilon>0$, and $*$ is convolution on $\mathbb R$.
* $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; the spectrum of $f\in L^2(\mathbb R)$ is the support of $\hat f$.
* For $f\in L^1(P)\cap L^2_{loc}(\mathbb R)$: $\displaystyle hf(x)=\frac1\pi\,\mathrm{p.v.}\int_{\mathbb R}f(t)\Big(\frac1{x-t}+\frac t{1+t^2}\Big)dt$ (exists for a.e. $x$).
* For $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$ and $\eta\ge0$: "$(hu)'\ge-\eta$" means that $x\mapsto hu(x)+\eta x$ coincides a.e. with a nondecreasing function. (No upper bound for $(hu)'$ is meant.)
* For measurable $\Omega:\mathbb R\to[0,\infty)$: $\omega=e^{-\Omega}$, $\omega_\varepsilon=e^{-P_\varepsilon*\Omega}$, $L(\Omega)=\int\Omega\,dP$; with $k(x)=\Omega(x)/x$,
 $\displaystyle E(k)=\iint_{\mathbb R\times\mathbb R}\Big(\frac{k(x)-k(y)}{x-y}\Big)^2dx\,dy$ and $E_1(k)=\iint_{\{|x|\ge1,\,|y|\ge1\}}\Big(\frac{k(x)-k(y)}{x-y}\Big)^2dx\,dy$.
* Blocks: the intervals $[2^j,2^{j+1})$ and $[-2^{j+1},-2^j)$, $j=0,1,2,\dots$. Cells of an interval: the intervals obtained from it by repeated halving, itself included. For a cell $I$ with halves $I',I''$ and $\Omega\in L^1(I)$:
 $\langle\Omega\rangle_I=|I|^{-1}\int_I\Omega$, $\Delta_I=\frac12|\langle\Omega\rangle_{I'}-\langle\Omega\rangle_{I''}|$, $e_I=\big(\sum_{Q}\Delta_Q^2\big)^{1/2}$, where $Q$ runs over all cells of $I$.

## Statements

**S1 (one-sided test).** Let $u\ge0$, $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$, $\eta\ge0$, $(hu)'\ge-\eta$, $\sigma>\eta/\pi$, $M\ge1$. Then there is $f\in L^2(\mathbb R)$ with $|f|>0$ a.e. and spectrum in $[0,\sigma]$ such that
(a) for every $\varepsilon>0$ there is $C_\varepsilon<\infty$ with $|f(x)|\le C_\varepsilon(1+|x|)^{-M}e^{-P_\varepsilon*u(x)}$ for a.e. $x$;
(b) $\int_{\mathbb R}|f|^p\,e^{p\theta u}(1+|x|)^M\,dx<\infty$ for all $p\ge1$, $\theta\in[0,1]$ with $p\theta<1$.

**S2 (one-sided majorant).** There is an absolute constant $C$ with the following property. Let $\Omega\ge0$ be measurable on $\{|x|\ge1\}$ with $\int_{|x|\ge1}\Omega(x)x^{-2}dx<\infty$ and $E_1(\Omega/x)<\infty$. Let $\eta>0$, and let numbers $\kappa_j\in(0,1)$, $j\ge0$, be given.
Then there are $N\in\mathbb N$, a partition $\mathcal L$ of $(-\infty,-2^N)\cup[2^N,\infty)$ into cells of blocks, and a continuous function $\Omega_1:\mathbb R\to[0,\infty)$ in $L^1(P)$ such that $h\Omega_1$ is locally Lipschitz, $(h\Omega_1)'\ge-C\eta$ a.e., and for every
$I\in\mathcal L$ contained in a block of length $2^j$: $|I|\le\kappa_j$, $e_I\le\kappa_j$ and $\Omega_1\ge\langle\Omega\rangle_I$ on $I$.

**S3 (energy theorem).** Let $\Omega\ge0$ be measurable, $L(\Omega)<\infty$, $E(\Omega/x)<\infty$, $\sigma>0$, $1\le q<\infty$, $M\ge1$. Then there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ such that $\int|f|^p\omega^{-p}dx<\infty$ for all $p\in[1,q]$, and for every
$\varepsilon>0$ there is $C_\varepsilon<\infty$ with $|f(x)|\le C_\varepsilon(1+|x|)^{-M}\omega_\varepsilon(x)$ for a.e. $x$.

**S4 (Lipschitz case).** If $\Omega\ge0$ is Lipschitz on $\mathbb R$ and $L(\Omega)<\infty$, then for every $\sigma>0$ there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ and $|f|\le e^{-\Omega}$ a.e.

**S5 (exact majorant).** There is an absolute constant $C$ such that, if $\Omega\ge0$ is measurable, $\Omega=0$ a.e. on $[-1,1]$, $\int\Omega x^{-2}dx<\infty$, $E(\Omega/x)<\infty$ and $\eta:=C\big(\int\Omega x^{-2}dx+E(\Omega/x)^{1/2}\big)$, then there is $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$ with
$u\ge\Omega$ a.e., $(hu)'\ge-\eta$ and $\int u\,dP\le\int\Omega\,dP+\eta$.

## Remark on admissible tools

S3 and S4 are classical theorems (Beurling and Malliavin); what is claimed is a proof of a certain kind. A reconstruction of S1–S4 should use only: the Hilbert transform on $L^2(\mathbb R)$ (isometry, $H^2=-1$, principal values), covering lemmas, elementary real analysis and explicit constructions. It should not use
analytic, harmonic or superharmonic functions, potential theory, conformal maps, Dirichlet integrals of harmonic extensions, extremal problems solved by weak compactness, or any form of the Beurling–Malliavin theorems. For S5 functional analysis (separation, weak-* compactness) is allowed. If a statement can be reached only with other tools, please say
so and still report whether it is true.
