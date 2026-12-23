Curated by Paata Ivanisvili

# Statements only (level 1): eigenfunctions of metrics close to the round one on $\mathbb S^2$

## Definitions

$\mathbb S\subset\mathbb R^3$ is the unit sphere, $g_0$ the round metric, $\sigma$ its area measure, $\Delta_g$ the Laplace–Beltrami operator of a metric $g$. For a smooth ($C^\infty$) metric $g$ on $\mathbb S$ let $0=\lambda_1(g)<\lambda_2(g)\le\lambda_3(g)\le\dots$ be the eigenvalues of $-\Delta_g$, repeated according to multiplicity. For a real function $\varphi\not\equiv0$ let $D(\varphi)$ be the number of its nodal domains, i.e. of the connected components of $\{\varphi\ne0\}$.

Let $\delta>0$. An eigenvalue $\lambda>0$ of $-\Delta_g$ is called *$\delta$-poor* if $D(\varphi)\le\delta\lambda$ for **every** real eigenfunction $\varphi\not\equiv0$ of $-\Delta_g$ with the eigenvalue $\lambda$. For $X>0$ let
$$\mathfrak p_\delta(g;X)=\frac{\#\{j:\ 0<\lambda_j(g)\le X,\ \lambda_j(g)\text{ is }\delta\text{-poor}\}}{\#\{j:\ \lambda_j(g)\le X\}} .$$
$\mathcal M$ is the space of $C^\infty$ metrics on $\mathbb S$ with the $C^\infty$ topology. A polynomial $f$ on $\mathbb R^3$ is even if $f(-x)=f(x)$; its restriction to $\mathbb S$ is also denoted by $f$.

For $f\in C(\mathbb S)$ and $\zeta\in\mathbb S$ let $\bar f(\zeta)$ be the mean of $f$ (with respect to arc length) over the great circle $C_\zeta=\{x\in\mathbb S:x\cdot\zeta=0\}$.

## Claims

**Theorem 1.** For every $\delta\in(0,1)$ there are a real even polynomial $f$ on $\mathbb R^3$ and a number $\varepsilon_0>0$ such that for (Lebesgue-)almost every $\varepsilon\in(0,\varepsilon_0)$ the metric $g_\varepsilon=e^{2\varepsilon f}g_0$ satisfies
$$\liminf_{X\to\infty}\mathfrak p_\delta(g_\varepsilon;X)\ge1-\delta .$$

**Theorem 2.** Let $\delta\in(0,1)$. There are $f$ and $\varepsilon_0$ as in Theorem 1 and an open set $\mathcal W\subset\mathcal M$ with $e^{2\varepsilon f}g_0\in\mathcal W$ for all $\varepsilon\in(0,\varepsilon_0)$ (so $g_0$ belongs to the closure of $\mathcal W$) such that

(a) for every $g\in\mathcal W$ there is $t_g>0$ such that $\liminf_{X\to\infty}\mathfrak p_\delta(e^{2tf}g;X)\ge1-\delta$ for almost every $t\in(-t_g,t_g)$;

(b) $\limsup_{X\to\infty}\mathfrak p_\delta(g;X)\ge1-\delta$ for all $g$ in a dense $G_\delta$ subset of $\mathcal W$.

**Theorem 3.** Let $d_1<d_2<d_3$ be real numbers and $\delta>0$. There is $s_0>0$ such that for every real $s$ with $0<|s|<s_0$ and for $f=d_1x_1^2+d_2x_2^2+d_3x_3^2+sx_1^4$ there are $c>0$ and $\varepsilon_0>0$ with
$$\liminf_{X\to\infty}\mathfrak p_\delta(e^{2\varepsilon f}g_0;X)\ge c\qquad\text{for almost every }\varepsilon\in(0,\varepsilon_0).$$

**Theorem 5 (most eigenfunctions live on one pair of invariant tori).** Let $\delta\in(0,1)$. In Theorem 1 one can choose $f$ and $\varepsilon_0$ such that for almost every $\varepsilon\in(0,\varepsilon_0)$ there is in addition a set $\mathsf M\subset\mathbb N$ of lower density at least $1-\delta$ with the following property. For $j\in\mathsf M$ let $\varphi_j$ be a real eigenfunction of $-\Delta_{g_\varepsilon}$ with the eigenvalue $\lambda_j(g_\varepsilon)$ and norm one in $L^2$. Then every semiclassical measure of a subsequence of $(\varphi_j)_{j\in\mathsf M}$, with the semiclassical parameter $h=\lambda_j^{-1/2}$, is of the form $\frac12(\mu_T+\mu_{-T})$, where $T\subset\{(x,\xi):|\xi|_{g_\varepsilon}=1\}$ is a Lagrangian torus that is invariant under the geodesic flow of $g_\varepsilon$, on which the flow is smoothly conjugate to a linear flow with a Diophantine frequency; $\mu_T$ is the invariant probability measure on $T$, $-T=\{(x,-\xi):(x,\xi)\in T\}$, and $T\cap(-T)=\emptyset$. (Numbering as in the report; Theorem 4 there is a technical criterion.)

Theorem 1 (with Theorem 2) is the main claim; Theorems 3 and 5 are secondary.

## Known (may be used)

- The corresponding results for the operators $-\Delta_{g_0}+V$ with small potentials $V$ on the round sphere: the project's paper `paper/nodal-count-small-potentials/main.pdf` (verified). All its lemmas may be quoted.
- KAM theory, for instance: D. A. Salamon, *The Kolmogorov–Arnold–Moser theorem*, Math. Phys. Electron. J. 10 (2004), Paper 3 (Theorem 2: persistence of one invariant torus with a given Diophantine frequency for Hamiltonians of finite differentiability, with estimates; Theorems 3, 4 and Lemma 6), or any other published KAM theorem, quoted with its hypotheses.
- Semiclassical analysis: pseudodifferential and Fourier integral operators, Egorov's theorem, quasimodes on invariant tori (Colin de Verdière 1977, Popov 2000), Weyl's law with the remainder $O(\sqrt X)$, elliptic regularity, Baire's theorem.

## What is not claimed

The property for all metrics of an open set; anything about metrics outside $\mathcal W$; lower bounds for the number of nodal domains; explicit values of $\varepsilon_0$; uniformity in $\varepsilon$ of the energy from which the bounds hold.
