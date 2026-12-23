Curated by Paata Ivanisvili

# Blind statements (N150, target `beurling-malliavin-common-method`)

Definitions, hypotheses and conclusions only. Please prove or refute each statement from scratch, without consulting any other file of this folder or of the folder `beurling-malliavin-real-variable`.

## Definitions

* $dP(x)=\dfrac{dx}{\pi(1+x^2)}$, $L^1(P)=L^1(\mathbb R,dP)$; $P_\varepsilon(s)=\dfrac{\varepsilon}{\pi(s^2+\varepsilon^2)}$, $\varepsilon>0$; $*$ is convolution on $\mathbb R$.
* $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; the spectrum of $f\in L^2(\mathbb R)$ is the support of $\hat f$. If it is compact, $f$ is a.e. equal to a $C^\infty$ function, and this representative is meant.
* For $f\in L^1(P)\cap L^2_{loc}(\mathbb R)$: $\displaystyle hf(x)=\frac1\pi\,\mathrm{p.v.}\int_{\mathbb R}f(t)\Big(\frac1{x-t}+\frac t{1+t^2}\Big)dt$ (exists a.e.).
* For $\Omega\ge0$ measurable: $\omega=e^{-\Omega}$, $\omega_\varepsilon=e^{-P_\varepsilon*\Omega}$, $L(\Omega)=\int\Omega\,dP$, and $E(k)=\iint_{\mathbb R^2}\big(\frac{k(x)-k(y)}{x-y}\big)^2dx\,dy$ for $k=\Omega/x$.
* A function $\omega\ge0$ on $\mathbb R$ is $\sigma$-admissible if some $f\in L^2(\mathbb R)$, $f\ne0$, has spectrum in $[0,\sigma]$ and $|f|\le\omega$ a.e.; it is fully admissible if this holds for every $\sigma>0$.
* $\Lambda$ is a locally finite multiset of real numbers, $\#(\Lambda\cap I)$ counts multiplicities, $n_\Lambda$ is a nondecreasing right-continuous step function that jumps at every $\lambda\in\Lambda$ by the multiplicity of $\lambda$. "$f$ vanishes on $\Lambda$": at every $\lambda\in\Lambda$ to order at least its multiplicity.
* A countable family of pairwise disjoint bounded intervals $I$ is *short* if $\sum\frac{|I|^2}{1+\operatorname{dist}(0,I)^2}<\infty$, otherwise *long*. $D^*(\Lambda)$ is the supremum of all $d\ge0$ for which there is a long family with $\#(\Lambda\cap I)\ge d|I|$ for all its members.
* Blocks: $[2^j,2^{j+1})$ and $[-2^{j+1},-2^j)$, $j=0,1,2,\dots$. Cells of a block: the intervals obtained from it by repeated halving, itself included.
* For a bounded interval $I$ and a bounded measurable $g:I\to[0,\infty)$: $m_I(g)$ is the infimum of $\mu(\bar I)$ over all positive measures $\mu$ on $\bar I$ with $\int_{\bar I}\log\frac{4|I|}{|x-t|}\,d\mu(t)\ge g(x)$ for a.e. $x\in I$.
* $\Omega^\flat$ is the function equal to $\int_n^{n+1}\Omega$ on $[n,n+1)$, $n\in\mathbb Z$. For $\delta>0$, $\mathcal A_\delta$ is the family of the maximal elements (with respect to inclusion) of the set of all cells $c$ of blocks with $|c|\ge1$ and $m_c(\Omega^\flat)\ge\delta|c|$.

## Statements

**S1 (test with prescribed zeros).** Let $u\ge0$, $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$, $\eta\ge0$, and suppose that $hu(x)+\eta x-\pi n_\Lambda(x)$ coincides a.e. with a nondecreasing function. Let $\sigma>\eta/\pi$, $M\ge1$. Then there is $f\in L^2(\mathbb R)$ with $|f|>0$ a.e. and spectrum in $[0,\sigma]$ that vanishes on $\Lambda$ and satisfies:
(a) for every $\varepsilon>0$ there is $C_\varepsilon$ with $|f(x)|\le C_\varepsilon(1+|x|)^{-M}e^{-P_\varepsilon*u(x)}$ for a.e. $x$; (b) $\int|f|^pe^{p\theta u}(1+|x|)^Mdx<\infty$ for all $p\ge1$, $\theta\in[0,1]$ with $p\theta<1$.

**S2 (majorant for prescribed zeros).** If $D^*(\Lambda)<\sigma'<\infty$, there is $u\ge0$ in $L^1(P)\cap L^2_{loc}(\mathbb R)$ such that $hu(x)+\pi\sigma'x-\pi n_\Lambda(x)$ coincides a.e. with a nondecreasing function.

**S3.** If $D^*(\Lambda)<\sigma<\infty$ and $M\ge1$, there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$ and $|f(x)|\le C(1+|x|)^{-M}$, that vanishes on $\Lambda$.

**S4.** Let $D^*(\Lambda)<\sigma<\infty$, $M\ge1$, $\Omega\ge0$, $L(\Omega)<\infty$. (a) If $\Omega$ is Lipschitz, there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies $|f(x)|\le(1+|x|)^{-M}e^{-\Omega(x)}$ on $\mathbb R$.
(b) If $E(\Omega/x)<\infty$ and $1\le q<\infty$, there is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies $\int|f|^p\omega^{-p}dx<\infty$ for $1\le p\le q$ and, for every $\varepsilon>0$, $|f|\le C_\varepsilon\omega_\varepsilon$ a.e.

**S5 (criterion).** Let $\Omega\ge0$, $L(\Omega)<\infty$. Equivalent are: (1) $\omega_\varepsilon$ is fully admissible for some $\varepsilon>0$; (2) $\omega_\varepsilon$ is fully admissible for every $\varepsilon>0$; (3) for every $\delta>0$ the family $\mathcal A_\delta$ is short.
If, moreover, there are $\alpha\ge1$, $b\ge0$, $l>0$ such that every $x\in\mathbb R$ lies in an interval $J_x$ of length $l$ with $\Omega(x)\le\alpha\Omega(y)+b$ for a.e. $y\in J_x$, then (1)–(3) are also equivalent to: (4) $e^{-\Omega}$ is fully admissible.

## Remark on admissible tools

S3 and S4 are classical in substance (Beurling and Malliavin); what is claimed is a proof of a certain kind. A reconstruction of S1–S4 and of (3)⇒(2), (3)⇒(4) in S5 should use only the $L^2$ theory of the Hilbert transform, covering lemmas, elementary real analysis and explicit constructions; in particular
**no form of the first Beurling–Malliavin theorem, of the multiplier theorem or of the completeness theorem.** For (1)⇒(3) and (4)⇒(1) the classical facts on band-limited functions may be used (integrability of $\log|f|$ against $dP$; for $f\ne0$ with spectrum in $[0,\sigma]$ the function $\pi\sigma x-h\log|f|$ is a.e. nondecreasing;
$|f(x+i)|\le e^{P_1*\log|f|(x)}$). If a statement can be reached only with other tools, please say so and still report whether it is true.
