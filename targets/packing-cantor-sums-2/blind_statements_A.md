Curated by Paata Ivanisvili

# Statements for blind reconstruction (packing-cantor-sums-2, constructor A)

Please prove or refute the statements R1–R5 from the definitions below. No hint of the constructor's proof is given.

## Definitions

- $0<a,b<\frac12$. $C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j:\omega_j\in\{0,1\}\}$, and $\mu_a$ is the law of
  $(1-a)\sum_{j\ge0}\omega_ja^j$ for i.i.d. fair bits $\omega_j$; the same with $b$. $d_a=\log2/\log(1/a)$, $d_b=\log2/\log(1/b)$,
  $s=d_a+d_b$.
- For $\lambda>0$: $K_\lambda=C_a+\lambda C_b=\{x+\lambda y:x\in C_a,y\in C_b\}$, and $\nu^\lambda$ is the law of $x+\lambda y$, where
  $x\sim\mu_a$ and $y\sim\mu_b$ are independent. $\nu=\nu^1=\mu_a*\mu_b$. $\eta=\mu_a\times\mu_b$ on $C_a\times C_b$.
- Balls $B(z,r)=[z-r,z+r]$ are closed. For a finite Borel measure $\mu$ on $\mathbb R$:
  $\Theta^s_*(\mu,z)=\liminf_{r\to0}\mu(B(z,r))/(2r)^s\in[0,\infty]$. Convention $1/\infty=0$.
- Packing measure: $P^s_\delta(F)=\sup\sum_i(2r_i)^s$ over countable families of pairwise disjoint balls $B(x_i,r_i)$ with
  $x_i\in F$ and $2r_i\le\delta$; $P^s_0(F)=\lim_{\delta\to0}P^s_\delta(F)$; $P^s(F)=\inf\{\sum_iP^s_0(F_i):F\subset\bigcup_iF_i\}$.
- $C_\nu(r)=(\nu\times\nu)\{(z,z'):|z-z'|\le r\}$. $\|t\|$ is the distance of $t$ to the nearest integer.

You may use standard facts on packing measure (Borel measure, scaling, the density theorem for packing measures: Mattila,
*Geometry of sets and measures in Euclidean spaces*, Theorems 6.10–6.11, and the Besicovitch differentiation theorem), and the
published literature. Results of the project paper `paper/packing-cantor-sums/main.pdf` (verified earlier) may be used, if they
help; state exactly which ones you use.

## R1 (density formula)
Let $0<a,b<\frac12$ with $s\le1$ and let $\lambda>0$. Then for every Borel set $B\subset\mathbb R$,
$$P^s(K_\lambda\cap B)=\int_B\frac{d\nu^\lambda(z)}{\Theta^s_*(\nu^\lambda,z)},$$
and $1/\Theta^s_*(\nu^\lambda,z)\le4^{1+s}\lambda^{d_b}$ for $\nu^\lambda$-almost every $z$. In particular $P^s(K_\lambda)>0$ if and only if
$\nu^\lambda\{z:\Theta^s_*(\nu^\lambda,z)<\infty\}>0$.

## R2 (typical points)
For $n\ge0$ let $k(n)=\min\{k\ge0:b^k\le a^n\}$, and let $\mathcal Q_n$ be the $2^{n+k(n)}$ rectangles $I\times I'$ where $I$ is an interval of
generation $n$ of the construction of $C_a$ (length $a^n$) and $I'$ one of generation $k(n)$ of the construction of $C_b$ (length
$b^{k(n)}$). For $p=(x,y)\in C_a\times C_b$ let $M_n(p)$ be the number of $Q=I\times I'\in\mathcal Q_n$ such that the interval $I+I'$ has
distance $\le a^n$ from $x+y$. If $s\le1$, then: $P^s(C_a+C_b)=0$ if and only if $\lim_{n\to\infty}M_n(p)=\infty$ for $\eta$-almost every
$p$.

## R3 (almost every dilation)
Let $s<1$ and $\log a/\log b\notin\mathbb Q$. There is a constant $F^*\in(0,4^{1+s}]$, depending only on $a$ and $b$, such that for
Lebesgue-almost every $\lambda>0$: $P^s(K_\lambda)=F^*\lambda^{d_b}$, the restriction of $P^s$ to $K_\lambda$ equals $F^*\lambda^{d_b}\nu^\lambda$, and
$\Theta^s_*(\nu^\lambda,z)=\lambda^{-d_b}/F^*$ for $\nu^\lambda$-almost every $z$. Moreover the set $\{\lambda>0:P^s(K_\lambda)=0\}$ has Lebesgue measure
zero, is invariant under $\lambda\mapsto\lambda a^ib^j$ for all $i,j\in\mathbb Z$, and is either empty or dense in $(0,\infty)$.

## R4 (Baire category)
Let $0<a<\frac12$ and let $b^*\in(0,\frac12)$ satisfy $d_a+d_{b^*}=1$. The set
$\{b\in(0,b^*):P^{d_a+d_b}(C_a+C_b)>0\}$ contains a dense $G_\delta$ subset of $(0,b^*)$.

## R5 (Liouville ratios)
For every $a\in(0,\frac12)$ there is a set of $b\in(0,b^*)$, comeager in $(0,b^*)$, such that for each such $b$, with
$\alpha=\log a/\log b$ and $s=d_a+d_b$: $\alpha\notin\mathbb Q$, $\limsup_{q\to\infty}q^{-1}\log(1/\|q\alpha\|)=\infty$,
$\sup_{n\ge1}a^{-ns}C_\nu(a^n)=\infty$, and $P^s(C_a+C_b)>0$.
