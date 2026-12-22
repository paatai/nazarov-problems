Curated by Paata Ivanisvili

# Statements only (second report on N193): invariant colourings and the method of coupled copies

$T_d$ is the $d$-regular tree with vertex set $V$ and a root $o$, $u\sim v$ means that $u$ and $v$ are adjacent. A random colouring $\varphi$ of $T_d$ is *invariant* if its law is invariant under $\mathrm{Aut}(T_d)$, or under a group $\Gamma$ that acts simply transitively on $V$ by automorphisms of $T_d$. $H$ is Shannon entropy with natural logarithm.

## Theorem 1

Let $d\ge3$, $k\ge2$, and let $\varphi$ be an invariant random proper $k$-colouring of $T_d$. Then there are colours $a\ne b$ with $\mathbb P(\varphi(o)\in\{a,b\})>0$ and
$$\mathbb E\bigl[\#\{u\sim o:\varphi(u)\in\{a,b\}\}\bigm|\varphi(o)\in\{a,b\}\bigr]\ge\frac d{k-1}.$$
If $k\le1+\frac d2$, then for such a pair the subgraph of $T_d$ induced by $\{v:\varphi(v)\in\{a,b\}\}$ has an infinite component with positive probability.

## Proposition 2

Let $(d,k)\in\{(5,3),(8,4),(9,4),(11,5),(12,5),(13,5)\}$ and $m\in\{2,3\}$. For $x\in[k]^m$ let $D(x)=\#\{(i,j):1\le i<j\le m,\ x_i\ne x_j\}$. For $s\in(0,1]$ let $\nu_s$ be the probability measure on $([k]^m)^2$ with
$$\nu_s(x,x')=\frac1{Z(s)}\,s^{D(x)+D(x')}\prod_{i=1}^m\mathbf 1\{x_i\ne x'_i\},$$
and let $\mu_s$ be the law of $x$ under $\nu_s$. Then for all $s\in(0,1]$
$$\frac d2H(\nu_s)-(d-1)H(\mu_s)\ \ge\ \frac12\Bigl(\log k+\frac d2\log\bigl(1-\tfrac1k\bigr)\Bigr)>0 .$$
Moreover $s\mapsto\mu_s(x_1=x_2)$ is continuous on $(0,1]$, is equal to $\frac1k$ at $s=1$, and tends to $1$ as $s\to0$.

(A computation with interval arithmetic is allowed. For $m=2$ the number of types of states is 2, for $m=3$ it is 3.)

## Proposition 3

Let $d\in\{5,7,8,9,10,11,12,13\}$, and let $I$ be the set of vertices with value $1$ in an $\mathrm{Aut}(T_d)$-FIID process with values in $\{0,1\}$ on $V$ in which adjacent vertices never both have the value $1$. Then $\mathbb P(o\in I)<\beta_d$ and
$$\mathbb E\bigl[\#\{u\sim o:u\notin I\}\bigm|o\notin I\bigr]>D_d,$$
with

| $d$ | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| $\beta_d$ | 0.38869 | 0.33944 | 0.32002 | 0.30310 | 0.28821 | 0.27497 | 0.26311 | 0.25241 |
| $D_d$ | 1.820 | 3.402 | 4.234 | 5.085 | 5.950 | 6.828 | 7.715 | 8.610 |

Known and to be used without proof: for every $\mathrm{Aut}(T_d)$-FIID process with finitely many values, the law $\nu$ of the pair of values at the ends of an edge and the law $\mu$ of the value at a vertex satisfy $\frac d2H(\nu)\ge(d-1)H(\mu)$ (Backhausz, Gerencsér and Harangi, Groups Geom. Dyn. 13 (2019), inequality (1)). The mass transport principle for invariant random subgraphs of $T_d$.
