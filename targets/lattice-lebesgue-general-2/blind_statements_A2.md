Curated by Paata Ivanisvili

# Blind statements for `constructor_A2.md` (problem N223, second part: positive measure, typical translates, where the junk hurts)

Only definitions, hypotheses and conclusions. No proof ideas. (Key lemmas for a second level are in `blind_hints_A2.md`.)

## Definitions

$e(t)=e^{2\pi it}$; $\lVert t\rVert$ is the distance from $t\in\mathbb R$ to $\mathbb Z$. For a finite $R\subset\mathbb Z^n$ let $\lVert R\rVert=\int_{\mathbb T^n}\lvert\sum_{k\in R}e(k\cdot t)\rvert\,dt$. $C_0\in(0,1]$ is a constant such that $\int_{\mathbb T}\lvert\sum_{j=1}^Ma_je(n_jt)\rvert dt\ge C_0\sum_{j=1}^M\lvert a_j\rvert/j$ for all integers $n_1<\dots<n_M$ and all $a_j\in\mathbb C$ (McGehee–Pigno–Smith). A bounded set $W\subset\mathbb R^2$ satisfies (N) with the constant $c$ if $\lVert\mathbb Z^2\cap(NW+z)\rVert\ge c\ln^2N$ for all large real $N$ and all $z\in\mathbb R^2$. $\widehat f(\xi)=\int f(x)e(-x\cdot\xi)dx$.

For $W\subset\mathbb R^2$ and $s\in\mathbb R$: $W_s=\{x_2:(s,x_2)\in W\}$, $f(s)=\lvert W_s\rvert$, $\varrho(s)=\sup\{\lvert I\rvert:I\text{ an interval},\lvert I\setminus W_s\rvert=0\}$.

Window functions, weighted density $\delta_{a,d}(E,v)$, quadrants and matched edges at $v$ for $(a,d)$: as in `blind_statements_A.md`. Theorem Y(a), (b) and the sets $B(x,h)$, $\Omega$, $Q_0$: as in `blind_statements_A.md`.

## Theorem P1

Let $W\subset\mathbb R^2$ be bounded and measurable, $\lvert W\rvert>0$. For every $K$: $\lvert\{z\in[0,1)^2:\lVert\mathbb Z^2\cap(NW+z)\rVert\le K\ln N\}\rvert\to0$ as $N\to\infty$ through the reals.

## Theorem P2

Let $W\subset\mathbb R^2$ be bounded and measurable, $\lvert W\rvert>0$, and let $C\ge1$, $\gamma\in(0,1]$ with $\lvert\{s:f(s)>0,\varrho(s)<\delta\}\rvert\le C\delta^\gamma$ for $0<\delta\le1$. Then for every $\varepsilon>0$: $\lvert\{z\in[0,1)^2:\lVert\mathbb Z^2\cap(NW+z)\rVert\le(1-\varepsilon)\frac{C_0^2\gamma}8\ln^2N\}\rvert\to0$.

*Corollary.* If there are $\eta_0>0$, $N_j\to\infty$, $\varepsilon_j\to0$ with $\lvert\{z\in[0,1)^2:\lVert\mathbb Z^2\cap(N_jW+z)\rVert\le\varepsilon_j\ln^2N_j\}\rvert\ge\eta_0$ for all $j$, then for every $U\in GL_2(\mathbb Z)$ and every $\gamma>0$: $\sup_{0<\delta\le1}\delta^{-\gamma}\lvert\{s:\lvert(UW)_s\rvert>0,\varrho_{UW}(s)<\delta\}\rvert=\infty$.

## Theorem Y′

Let $W\subset\mathbb R^2$ be bounded and measurable, $p_0,r_0,Q_0$ as in Theorem Y. Suppose (a) $g,\lambda,\Lambda,\Omega,B(x,h)$ are as in Theorem Y(a) and for every $\epsilon>0$ there is $s\in(0,\frac{r_0}{64}]$ with $\lvert Q_0\cap(W\triangle\Omega)\cap B(x,h)\rvert\le\epsilon xh$ for all $0<x\le s$, $0<h\le x^2$; or (b) $\Omega=\{p_0+(\xi,\eta)\in Q_0:\xi,\eta\ge0\}$ and for every $\epsilon>0$ there is $s\in(0,\frac{r_0}4]$ with $\lvert(W\triangle\Omega)\cap\{\lvert x_i-p_{0,i}\rvert\le\ell_i,i=1,2\}\rvert\le\epsilon\ell_1\ell_2$ for all $0<\ell_1,\ell_2\le s$. Then $\lvert\{z\in[0,1)^2:\lVert\mathbb Z^2\cap(NW+z)\rVert<10^{-3}\ln^2N\}\rvert\to0$.

## Theorem M

Let $n\ge1$ and $\psi:[1,\infty)\to(0,\infty)$ nondecreasing with $\psi(N)\to\infty$. There is a bounded open $W\subset\mathbb R^n$ with $W\supset(-1,1)^n$, $\lvert\partial W\rvert=0$ and $\int_{[-N,N]^n}\lvert\widehat{1_W}\rvert\le\psi(N)$ for all large $N$. If $n=2$, $W$ can be chosen so that moreover every nonempty $W_s$ is an open interval containing $(-1,1)$; then $\lVert\mathbb Z^2\cap(NW+z)\rVert\ge C_0^2\ln^2N$ for all real $N\ge1$ and all $z\in\mathbb R^2$.

*Averaging inequality.* For bounded measurable $W\subset\mathbb R^n$ and $N>0$: $\int_{[0,1)^n}\lVert\mathbb Z^n\cap(NW+z)\rVert dz\ge\int_{[-N/2,N/2]^n}\lvert\widehat{1_W}(\xi)\rvert d\xi$.

## Proposition J

Let $W\subset\mathbb R^2$ be bounded and contain an open ball of radius $r$, $N_j\to\infty$, $z_j\in\mathbb R^2$, $\varepsilon_j\to0$ and $\lVert R_j\rVert\le\varepsilon_j\ln^2N_j$ for $R_j=\mathbb Z^2\cap(N_jW+z_j)$. Then: (a) for all $c,\gamma\in(0,1)$ there is $j_0$ such that for all $j\ge j_0$ and all primitive $e\in\mathbb Z^2$ with $\lvert e\rvert\le N_j^{1-c}$, more than $\lvert e\rvert N_j^{1-\gamma}$ lattice lines parallel to $e$ contain at least one and fewer than $N_j^{c/2}$ points of $R_j$. (b) (uses Theorem X) for every $U\in GL_2(\mathbb Z)$ at most $600\varepsilon_j\ln^2N_j$ pairs $(a,d)$ with $14\le a,d\le\log_2N_j$ admit a quadrant or matched edge $S$ at some $v$ with $\delta_{a,d}(UR_j\triangle S,v)\le10^{-4}$.

## Lemma S

$K_0=10^4$, $\epsilon_0=10^{-2}$. Let $a,d\ge14$, $L_1=2^a,L_2=2^d\ge K_0^2$, $v\in\mathbb Z^2$, $R\subset\mathbb Z^2$, $\theta\in[0,1]$ with $\lvert\#(R\cap Q)-\theta\#(\mathbb Z^2\cap Q)\rvert\le\epsilon_0\#(\mathbb Z^2\cap Q)$ for every box $Q=v+[\frac{m_1L_1}{K_0},\frac{(m_1+1)L_1}{K_0})\times[\frac{m_2L_2}{K_0},\frac{(m_2+1)L_2}{K_0})$, $-10K_0\le m_i<10K_0$. Then $\delta_{a,d}(R\triangle S,v)\ge1$ for every quadrant and matched edge $S$ at $v$ for $(a,d)$.

*Example.* Let $F\in C^1(\mathbb R^2)$, $F\not\equiv0$, have compact support and values in $[0,1]$, $\vartheta\in\mathbb R^2$ with $\operatorname{dist}(h\vartheta,\mathbb Z^2)\ge c_0h^{-s}$ for all integers $h\ge1$ (some $s\ge1$), $R=\{k:\{k\cdot\vartheta\}<F(\frac kN)\}$. For every $\varepsilon\in(0,\frac12)$ and large $N$ the hypothesis of Lemma S holds at every $v$ for all pairs with $N^\varepsilon\le2^a,2^d\le N^{1-\varepsilon}$; so the lower bound of Theorem X for $R$ (in every fixed lattice frame) is $\lesssim\varepsilon\ln^2N$.

## Corollary Z* (addendum, `constructor_A3.md`)

Setting and notation of Corollary Z in `blind_statements_A.md`: $\varphi(t)=te^{-1/t}$, data $(x_i,h_i,\epsilon_i)$ with $0<\lvert x_i\rvert<\frac14$, $0<h_i\le\frac1{64}$, condition (C1) with some $K\ge1$, the set $W_0$. Instead of (C2) assume

(C2*) $\varphi(h_i)<\lvert x_i\rvert$ for all $i$, and there is a nondecreasing $\omega:(0,\frac14]\to[0,10]$ with $\omega(t)\to0$ as $t\to0$ such that $\varphi(h_i)\log_2^3\frac4{h_i}\le\omega(\lvert x_i\rvert)\lvert x_i\rvert$ for all but finitely many $i$.

Then every bounded $W\subset\mathbb R^2$ that coincides with $W_0$ in $(0,1)+[-\frac12,\frac12]^2$ satisfies (N) with the constant $10^{-3}$. Moreover (C2) implies (C2*), and for a family with (C1) and all $x_i$ in a bounded interval, for almost every $q$ with $\lvert x_i-q\rvert>\varphi(h_i)$ for all $i$ the family $(x_i-q,h_i,\epsilon_i)$, restricted to $0<\lvert x_i-q\rvert<\frac14$, satisfies (C2*).
