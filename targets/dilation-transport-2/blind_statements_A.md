Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): transference plans and the sharp dilation inequality in dimension at least two

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Definitions

- $K\subset\mathbb R^n$ is a bounded open convex set and $\mu$ is the normalized Lebesgue measure on $K$. $\operatorname{mes}$ is one-dimensional Lebesgue measure on a segment.
- For $\delta\in(0,1)$ and $\kappa\in(-\infty,1]$ put $\varphi_{\kappa,\delta}(u)=(\delta u^\kappa+1-\delta)^{1/\kappa}$, $0<u\le1$ (for $\kappa=0$: $\varphi_{0,\delta}(u)=u^\delta$).
- *Background (not to be proved).* For a Borel set $A\subset K$ let $A_\delta$ be the set of all $x\in A$ with $\operatorname{mes}(A\cap\Delta)\ge(1-\delta)\operatorname{mes}(\Delta)$ for every segment $\Delta\subset K$ that contains $x$. Bobkov and Nazarov proved $\mu(A)\ge\varphi_{1/n,\delta}(\mu(A_\delta))$ if $\mu(A_\delta)>0$ (and the analogous inequality for all $\kappa$-concave probability measures).
- Let $C\subset K$ be compact, $s=\mu(C)\in(0,1)$, and $\mu_C=\frac1s\mu(\,\cdot\cap C)$.
  - The *Knothe map* from $\mu_C$ to $\mu$ is the ($\mu_C$-a.e. unique) map $T(x)=(T_1(x_1),T_2(x_1,x_2),\dots,T_n(x_1,\dots,x_n))$ with $T_\#\mu_C=\mu$ for which every $T_i$ is nondecreasing in $x_i$.
  - The *Brenier map* from $\mu_C$ to $\mu$ is the ($\mu_C$-a.e. unique) map $T$ with $T_\#\mu_C=\mu$ that is the gradient of a convex function on $\mathbb R^n$ (the optimal map for the cost $|x-y|^2$).
- **Condition (I).** Let $T:C\to\overline K$ be continuous and $B\subset K\setminus C$ a Borel set. We say that $B$ satisfies (I) for $T$ with parameter $\delta$ if
$$\operatorname{mes}(B\cap[x,y])\le\delta\,|x-y|\qquad\text{for every }x\in C\text{ and every }y\in[x,T(x)] .$$
(With $A=K\setminus B\supset C$: the set $A$ has density at least $1-\delta$ in every initial piece $[x,y]$ of every transport segment $[x,T(x)]$.)

In dimension one, for the monotone map $T$, condition (I) is known to imply $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$ for every $\kappa$-concave probability measure $\mu$ on an interval. The question is whether this remains true for $n\ge2$.

## 2. Statements

**Theorem 1 (Knothe plans).** There is an absolute constant $c>0$ such that the following holds for every $n\ge2$ and every $\delta\in(0,1)$. Let $K=(0,1)^n$ and let $\mu$ be the Lebesgue measure on $K$. There are compact sets $C_N\subset K$, $N\ge N_0$, with $\mu(C_N)<1$ and $\mu(C_N)\to1$ as $N\to\infty$, such that the Knothe map $T_N$ from $\mu_{C_N}$ to $\mu$ has a continuous representative on $C_N$, and there are Borel sets $B_N\subset K\setminus C_N$ that satisfy (I) for this representative with parameter $\delta$ and
$$\mu(B_N)\ \ge\ \bigl(\delta+c\min(\delta,1-\delta)\bigr)\bigl(1-\mu(C_N)\bigr).$$

**Theorem 2 (Brenier plans).** The same statement holds for $K=\mathbb D\times(0,1)^{n-2}$ ($\mathbb D$ the open unit disc in $\mathbb R^2$; for $n=2$, $K=\mathbb D$), $\mu$ the normalized Lebesgue measure on $K$, and the Brenier map in place of the Knothe map.

**Corollary 3.** Let $n\ge2$, $\delta\in(0,1)$ and $\kappa\in(-\infty,1]$. There are a compact set $C\subset(0,1)^n$ and a Borel set $A$, $C\subset A\subset(0,1)^n$, such that $B=(0,1)^n\setminus A$ satisfies (I) for the Knothe map from $\mu_C$ to the Lebesgue measure $\mu$ on $(0,1)^n$, but
$$\mu(A)<\varphi_{\kappa,\delta}(\mu(C)) .$$
The same is true for $\mathbb D\times(0,1)^{n-2}$, its normalized Lebesgue measure and the Brenier map.

## 3. What may be used

Brenier's theorem (existence, uniqueness and optimality of the gradient of a convex function pushing $\mu_C$ to $\mu$). Everything else should be proved.

## 4. What is not claimed

- Nothing is claimed about maps that are optimal for the cost $|x-y|$, or about other plans.
- It is not claimed that $C\subset A_\delta$ in the examples; by the theorem of Bobkov and Nazarov this is impossible. The statements concern only the information contained in condition (I).
- No explicit values of the constants are claimed.
