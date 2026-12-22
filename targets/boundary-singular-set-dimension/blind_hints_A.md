Curated by Paata Ivanisvili

# Hints (level 2): intermediate statements, without proofs

To be used together with `blind_statements_A.md` (same setting and notation). Only definitions and statements; the order is the order in which they are used.

## Definitions

- A domain $D$ is *$\tau$-flat in $B(p,s)$*, $p\in\partial D$, if in some orthonormal frame centred at $p$: $D\cap B(p,s)=\{y\in B(p,s):y_d>g(y')\}$, $g(0)=0$, $\operatorname{Lip}g\le\tau$. ($C^1$ domain with modulus $\omega$ of $\nabla f$, $|\nabla f|\le L$: $2\omega(2s)$-flat in $B(p,s)$ for small $s$.)
- $u$ is *admissible* in $B(p,s)$ if $u\in C(\overline D)$, $u\not\equiv0$, $u$ is harmonic in $D$ and $u=0$ on $\partial D\cap B(p,s)$.
- $\lambda_0=(d+3)\log2$: between the index $(d+2)\log2$ of a homogeneous solution of degree $1$ in a half-space and the index $(d+4)\log2$ of degree $2$.
- For an index $N$ we write $N=2n\log2$ ("degree $n$").

## A. Convexity and its consequences

**A1.** Let $0<\tau\le\frac1{64}$, $D$ $\tau$-flat in $B(p,4R_1)$, $u$ admissible in $B(p,4R_1)$, $x_1=p+4\tau R_1e_d$. Then $t\mapsto\log H_u(x_1,e^t)$ is convex on $(-\infty,\log R_1)$.

**A2.** Let $D$ be $\tau$-flat in $B(p,64\rho)$, $\tau\le\frac1{128}$, $u$ admissible there. Then $N_u(p,\rho)\le(1+C_1\tau)N_u(p,2\rho)$ with an absolute constant $C_1$.

**A3 (nearly constant index gives a nearly pure power).** Let $R\ge16$, $a=16R\tau\le\frac18$, $D$ $\tau$-flat in $B(p,64R)$, $u$ admissible there, $w\in\partial D\cap B(p,1)$, $x_w=w+ae_d$, $N=2n\log2>0$, $0<\eta\le\frac14$, and
$$N_u(w,1)\ge(1-\eta)N,\qquad N_u(w,R)\le(1+\eta)N .$$
Then for $3\le s_1\le s_2\le R$
$$\Bigl|\log\frac{H_u(x_w,s_2)}{H_u(x_w,s_1)}-2n\log\frac{s_2}{s_1}\Bigr|\le2n(2\eta+10a)\log\frac{s_2}{s_1}.$$

## B. Small index

**B1.** There is $\delta=\delta(d)>0$: if $D\cap B_1=\{y_d>g(y')\}\cap B_1$, $g(0)=0$, $\operatorname{Lip}g\le\frac1{10}$, $w\in C(\overline{D\cap B_1})$ is harmonic in $D\cap B_1$, $w=0$ on $\partial D\cap B_1$, $w\ge-\delta$, and $w\ge1$ where $y_d-g(y')\ge\delta$, then $w>0$ in $D\cap B_{1/3}$.

**B2.** There are $\theta,\tau_1>0$ depending on $d$: if $D$ is $\tau_1$-flat in $B(p,2r)$, $u$ is admissible there and $N_u(p,r)\le\lambda_0$, then $u$ has no zero in $D\cap B(p,\theta r)$. Consequently $N_h(p,r)>\lambda_0$ for all small $r$ if $p\in\mathcal S(h)$.

## C. A Carleman inequality (interior, no boundary terms)

**C1.** Let $U\subset\mathbb R^d$ be bounded and open, $\phi\in C^4(\overline U)$ real, $|\nabla\phi|\ge m_0>0$, $\nu=\nabla\phi/|\nabla\phi|$, $\beta>0$, and
$$\phi''(\nu,\nu)+\phi''(\xi,\xi)\le-2\beta\quad\text{in }U\text{ for all unit vectors }\xi\perp\nu .$$
Then there are $n_1,c_2>0$, depending only on $d,m_0,\beta,\|\phi\|_{C^4}$, with $\int|\Delta w|^2e^{-2n\phi}\ge c_2n^3\int w^2e^{-2n\phi}$ for real $w\in C_c^\infty(U)$ and $n\ge n_1$.

(For $\phi=\log|x|$ the left side of the condition is $0$ for the worst $\xi$; the weight used is a small perturbation of $\log|x|$.)

## D. Proposition 4 for large $N$

Let $c\in(0,1]$. Suppose that $E$ is as in Proposition 4 with $N=2n\log2$ large, and that the conclusion fails for $q\in E$; put $q=0$. So for every unit $\xi\in\mathbb R^{d-1}$ there is $w\in E$ with $\xi\cdot w'>c$. One fixes $\rho=\rho(c,d)\gg1$ and then $\sigma\ll\rho^{-2}$, and $R\gg\rho$, and $\eta,\tau_0$ small, $N$ large.

**D1.** There is a number $A$ such that for all $w\in E$, $x\in D$ with $4\le|x-w|\le\frac R2$
$$\log|u(x)|\le\tfrac A2+n\log|x-w|+\sigma n,$$
and there is $x_*\in D$, $|x_*|\le\rho+\sigma$, with $\log|u(x_*)|\ge\frac A2+n\log\rho-\sigma n$.

**D2 (position of $x_*$).** $|x_*'|\le\frac3c$ and $0.9\rho\le(x_*)_d\le1.1\rho$. So $x_*$ is far from $\partial D$.

**D3.** For $x$ near the vertical axis, $|x'|\le\frac{25}c$, $|x_d-(x_*)_d|\le\frac\rho9$:
$$\log|u(x)|\le\tfrac A2+\tfrac n2\log\bigl(|x|^2-(2c|x'|-5)_+\bigr)+\sigma n .$$

**D4.** D1–D3 contradict C1 with the weight
$$\phi(x)=\log|x|-\kappa\frac{|x'|^2}{\rho^2}+\kappa'\frac{(x_d-(x_*)_d)^2}{\rho^2},\qquad 0<\kappa'\ll\kappa\ll c^2 ,$$
applied to $u$ times a cut-off function supported in $\{|x'|\le\frac{24}c,|x_d-(x_*)_d|\le\frac\rho{10}\}$.

## E. Proposition 4 for bounded $N$

**E1.** Let $\lambda_0\le N\le N_0$. In the limit $R\to\infty$, $\eta\to0$, $\tau_0R\to0$ the functions $u$ (normalized) converge to a harmonic polynomial $v$ in the half-space, zero on its boundary, which is homogeneous of one and the same degree $m\ge2$ about every point of the limit set $E_*$ of $E$. Such a $v$ is invariant under the translations by $w-\tilde w$, $w,\tilde w\in E_*$, so $E_*$ is contained in a $(d-2)$-dimensional plane.

## F. Covering and counting

**F1.** Let $F\subset\mathbb R^{d-1}$, $\operatorname{diam}F\le2$, $c_0\in(0,1]$, and for each $q\in F$ let there be a unit vector $\xi$ with $\xi\cdot(w-q)\le c_0$ for all $w\in F$. Then $F$ is covered by $C_dc_0^{-(d-2)}$ balls of radius $2c_0$.

**F2 (a common index).** Given $R=2^J$, $\eta$ and $\eta'=\frac\eta{20}$ there are $R'=2^{J'}\ge R$ and $\tau_2>0$ such that: if $D$ is $\tau_2$-flat in $B(p_0,64R')$, $u$ admissible there, $p\in\partial D\cap B(p_0,1)$ and $N_u(q,R')\le(1+\eta')N_u(q,1)$ for $q\in\{p_0,p\}$, then $N_u(p,1)\ge(1-\eta)N$ and $N_u(p,R)\le(1+\eta)N$ with $N=N_u(p_0,1)$.

**F3 (few bad scales).** Let $c=2^{-l}$, $\rho_k=c^k\rho_0$ with $\rho_0$ small. For $p\in\mathcal S(h)$ call $k$ *good* if $N_h(p,R'\rho_k)\le(1+\eta')N_h(p,\rho_k)$, otherwise *bad*. In a $C^1$ domain the number of bad $k<K$ is $o(K)$ as $K\to\infty$, uniformly in $p\in\mathcal S(h)$. In a Lipschitz domain with constant $\tau$ it is at most $C+C'\tau K$, where $C'$ depends only on $d,c,R',\eta'$. (The index is almost monotone by A2 and bounded below by $\lambda_0$.)

**F4 (counting).** For a sequence $\sigma\in\{\text{good},\text{bad}\}^K$ let $\mathcal S_\sigma$ be the set of $p\in\mathcal S(h)$ for which $k$ is of type $\sigma_k$, $k<K$. Inside a ball of radius $\frac12\rho_k$ the set $\mathcal S_\sigma$ is covered by $C_dc^{-(d-2)}$ balls of radius $\frac12\rho_{k+1}$ if $\sigma_k$ is good and by $C_dc^{-(d-1)}$ if $\sigma_k$ is bad; $C_d$ does not depend on $c$.
