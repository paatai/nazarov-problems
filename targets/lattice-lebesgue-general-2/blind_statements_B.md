Curated by Paata Ivanisvili

# Blind statements for `constructor_B.md` (problem N223, third part)

Only definitions, hypotheses and conclusions. No proof ideas. (Key lemmas for a second level are in `blind_hints_B.md`.)

## Definitions

$e(t)=e^{2\pi it}$; $\lVert R\rVert=\int_{\mathbb T^n}\lvert\sum_{k\in R}e(k\cdot t)\rvert dt$ for finite $R\subset\mathbb Z^n$. A bounded $W\subset\mathbb R^n$ *satisfies (N)* with the constant $c>0$ if there is $N_0$ with $\lVert\mathbb Z^n\cap(NW+b)\rVert\ge c\ln^nN$ for all real $N\ge N_0$ and all $b\in\mathbb R^n$. *Typical translates of $W$ satisfy the bound $f(N)$* if $\lvert\{b\in[0,1)^n:\lVert\mathbb Z^n\cap(NW+b)\rVert<f(N)\}\rvert\to0$ as $N\to\infty$ through the reals. $E_\eta$ is the set of all points at distance $\le\eta$ from $E$ (in $\mathbb R^n$ or in $\mathbb R^n\times\mathbb T^d$). A bounded $W\subset\mathbb R^n$ has a *regular boundary* with the exponent $\gamma\in(0,1]$ if $\lvert(\partial W)_\eta\rvert\le C_W\eta^\gamma$ for $0<\eta\le1$, with some $C_W$.

Known facts that may be used: the inequality of McGehee, Pigno and Smith, $\int_{\mathbb T}\lvert\sum_{j\le J}a_je(n_jt)\rvert dt\ge C_0\sum_j\lvert a_j\rvert/j$ ($n_1<\dots<n_J$ integers), and the following theorems on sets $W_0\subset\mathbb R^n$ (companion paper [I]): *(stability)* if a bounded $W_0$ satisfies (N) with the constant $c_1$ and $0<\varepsilon\le1$, then for all large $N$ and all $b$ every finite $R\subset\mathbb Z^n$ that differs from $\mathbb Z^n\cap(NW_0+b)$ in at most $N^{n-\varepsilon}$ points has $\lVert R\rVert\ge c_1(\frac\varepsilon{2n})^n\ln^nN$; *(tame sets)* every bounded set with interior points that is semialgebraic, subanalytic, or definable in a polynomially bounded o-minimal expansion of the real field satisfies (N).

## Theorem B1

Let $W\subset\mathbb R^n$ have a regular boundary with the exponent $\gamma$, $T\in GL_n(\mathbb R)$, $0<\kappa<\frac\gamma{n+\gamma}$, and $f:[1,\infty)\to[0,\infty)$ nondecreasing. If typical translates of $TW$ satisfy the bound $f(N)$, then there is $N_0$ with $\lVert\mathbb Z^n\cap(NW+b)\rVert\ge f(N^\kappa)$ for all real $N\ge N_0$ and all $b\in\mathbb R^n$.

## Theorem B2

Let $n\ge2$, and let $W\subset\mathbb R^n$ have a regular boundary and $\lvert W\rvert>0$. Then $\inf_{b\in\mathbb R^n}\lVert\mathbb Z^n\cap(NW+b)\rVert/\ln N\to\infty$.

## Theorem B3

Let $W\subset\mathbb R^2$ have a regular boundary and $\lvert W\rvert>0$. For a unit vector $\omega$ let $\ell_u$ be the line parallel to $\omega$ at the signed distance $u$ from $0$, and let $\tau_\omega(\delta)$ be the measure of the set of all $u$ for which $W\cap\ell_u$ has positive length but $\lvert I\setminus W\rvert>0$ for every segment $I\subset\ell_u$ of length $\delta$. If for some $\omega$, $a\in(0,1]$, $C',c'>0$ we have $\tau_\omega(\delta)\le C'\exp(-c'(\ln\frac1\delta)^a)$ for $0<\delta\le1$, then there is $c>0$ with $\lVert\mathbb Z^2\cap(NW+b)\rVert\ge c(\ln N)^{1+a}$ for all large real $N$ and all $b$.

## Theorem B4

Let $W\subset\mathbb R^2$ have a regular boundary, and suppose that for some $T\in GL_2(\mathbb R)$ the set $TW$ satisfies the hypothesis of Theorem Y′(a) or (b) in `blind_statements_A2.md`. Then $W$ satisfies (N). (Theorem Y′ may be used.)

## Corollary B7

Let $W\subset\mathbb R^2$ be a bounded, open and connected set with a regular boundary. For $\nu\in S^1$ let $u_-=\inf_{x\in W}\nu\cdot x$, and for $t>0$ let $\varrho_\nu(t)$ be the supremum of the lengths of the segments contained in $W\cap\{\nu\cdot x=u_-+t\}$. If for some $\nu$ there are $h,\gamma'>0$ and $C'$ with $\lvert\{t\in(0,h):\varrho_\nu(t)<\delta\}\rvert\le C'\delta^{\gamma'}$ for $0<\delta\le1$ (for example if $\varrho_\nu(t)\ge ct^A$ for small $t>0$), then $W$ satisfies (N).

## Theorem B5

Let $n,d\ge1$, $\theta_1,\dots,\theta_d\in\mathbb R^n$, $c_0>0$, $s\ge1$ with $\operatorname{dist}(l_1\theta_1+\dots+l_d\theta_d,\mathbb Z^n)\ge c_0\lvert l\rvert^{-s}$ for all $l\in\mathbb Z^d\setminus\{0\}$, and $\Theta k=(k\cdot\theta_1,\dots,k\cdot\theta_d)\in\mathbb T^d$ for $k\in\mathbb Z^n$. Let $\mathcal U\subset B(0,D)\times\mathbb T^d\subset\mathbb R^n\times\mathbb T^d$ satisfy $\lvert(\partial\,\mathcal U)_\eta\rvert\le C\eta^\gamma$ for $0<\eta\le1$, $0<\gamma\le1$, and let $\mathcal U^\sigma=\{x:(x,\sigma)\in\mathcal U\}$. For $N>0$, $b\in\mathbb R^n$, $\sigma_0\in\mathbb T^d$ let $R(N,b,\sigma_0)=\{k\in\mathbb Z^n:(\frac{k-b}N,\Theta k+\sigma_0)\in\mathcal U\}$.

(a) If $\mathcal U^\sigma$ satisfies (N), with a constant that may depend on $\sigma$, for all $\sigma$ in a set of positive outer measure, then there are $c>0$, $N_0$ with $\lVert R(N,b,\sigma_0)\rVert\ge c\ln^nN$ for all real $N\ge N_0$, all $b$ and all $\sigma_0$.
(b) If $n\ge2$ and $\lvert\mathcal U\rvert>0$, then $\inf_{b,\sigma_0}\lVert R(N,b,\sigma_0)\rVert/\ln N\to\infty$.

## Corollary B6

The conclusion of (a) holds if $\mathcal U$, as a subset of $\mathbb R^n\times[0,1)^d$, is bounded, has interior points and is semialgebraic, subanalytic, or definable in a polynomially bounded o-minimal expansion of the real field.
