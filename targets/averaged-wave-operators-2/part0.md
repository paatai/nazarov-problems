Curated by Paata Ivanisvili

# N013: averaged wave operators on the singular spectrum; for which measures does Kapustin's conjecture hold, and can the past and the future differ?

Problem: N013 (Nazarov–Volberg 2002, §7, item 1), items (a) and (b) of the list "Open" on the sheet. Role: constructor A. Started 03:54 PT, 22 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** Two of the open items are settled.

1. *Item (a): "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?"* **No.** There is an exact criterion (Theorem A): for a finite measure $\mu$ and $U=$ multiplication by $z$ on $L^2(\mu)$, the difference of the averages of the past and of the future tends weakly to zero for every $X$ with a commutator $XU-UX$ of finite rank if and only if $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$. If this holds, the difference tends to zero for *every* bounded $X$, whatever the commutator is. If it fails, there is a counterexample of rank at most five. There are singular continuous measures of both kinds; every singular measure of positive dimension is of the second kind.
2. *Item (b): "Can both averaged wave operators exist and be different?"* **Yes** (Theorem B). There are a singular continuous measure $\mu$ (explicit, self-similar) and a bounded $X$ with $\operatorname{rank}(XU-UX)\le5$ for which the averages of the past converge weakly to $I$ and the averages of the future converge weakly to $0$, just as for the Riesz projection and Lebesgue measure.

*Ranks one and two* (first question of the task): settled in the literature. For $\operatorname{rank}(XU_1-U_2X)\le2$ and singular $U_1,U_2$ the difference of the averages tends weakly to zero (Bessonov 2012, Theorem 1). I read this proof and the second proof in Bessonov–Kapustin 2015; a third short argument for the model case is in Section 11.4. So there is no counterexample of rank two, and in rank two both averaged wave operators can only exist together and coincide.

*Not claimed:* that rank three or four suffices in Theorem A (for measures that violate the criterion) or in Theorem B; anything about testing conditions for commutators of rank $\ge2$ (item (c) of the sheet).

## 1. Claims (self-contained)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$ with the distance $|x-y|\le\pi$; $B(x,r)=\{y:|x-y|<r\}$. For a finite Borel measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z=e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n}\ (\text{past}),\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n\ (\text{future}),\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$

> **Theorem A.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the following are equivalent.
> (a) $D_N(X)\to0$ in the weak operator topology for every bounded operator $X$ on $L^2(\mu)$.
> (b) $D_N(X)\to0$ in the weak operator topology for every bounded $X$ with $\operatorname{rank}(XU-UX)\le5$.
> (c) For every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\ \mu(B(x,2r))>(1+\varepsilon)\,\mu(B(x,r))\}\to0$ as $r\to0$.
> (d) For all $\varepsilon\in(0,1)$, $c\ge1$ and all $N\ge N_0(\varepsilon,c)$ there are finitely many compact sets $I_1,\dots,I_m$ of diameters at most $\varepsilon/N$ and with mutual distances at least $c/N$ such that $\mu(\mathbb T\setminus\bigcup I_j)\le\varepsilon$.

> **Corollary A′.** Let $U_1,U_2$ be unitary operators on separable Hilbert spaces $\mathcal H_1,\mathcal H_2$ with scalar spectral measures $\mu_1,\mu_2$ (of maximal type), and let $\mu_{12}$ be the restriction of $\mu_1+\mu_2$ to the set where both densities $d\mu_i/d(\mu_1+\mu_2)$ are positive. The averages of $U_2^nXU_1^{-n}-U_2^{-n}XU_1^n$ over $1\le n\le N$ tend weakly to $0$ for every bounded $X:\mathcal H_1\to\mathcal H_2$ if and only if they do so for every $X$ with $\operatorname{rank}(XU_1-U_2X)\le5$, if and only if $\mu_{12}=0$ or $\mu_{12}$ satisfies (c).

> **Corollary A″.** (i) Let $\xi_1,\xi_2,\dots$ be independent, $P(\xi_j=1)=\eta_j=1-P(\xi_j=0)$, $0<\eta_j\le\frac12$, $\eta_j\to0$, $\sum\eta_j=\infty$. The law of $2\pi\sum_j\xi_j2^{-j}$ is a singular measure without atoms that satisfies (c). So $D_N(X)\to0$ weakly for every bounded $X$ on $L^2$ of this measure. (ii) If $\mu$ satisfies (c), then $\int\log\frac1{\mu(B(x,r))}d\mu(x)=o(\log\frac1r)$ as $r\to0$. So if a singular measure $\mu$ satisfies $\liminf_{r\to0}\frac{\log\mu(B(x,r))}{\log r}>0$ on a set of positive $\mu$-measure, there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le5$ for which $D_N(X)$ does not tend weakly to $0$.

> **Theorem B.** There are a singular probability measure $\mu$ on $\mathbb T$ without atoms and a number $q\in\{3,4,5\}$ such that for every integer $r\ge q$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ and, in the weak operator topology,
> $$W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad(N\to\infty).$$

## 2. Claim ledger and ideas

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem A, (c) ⟹ (d) ⟹ (a) | [proved], §4 |
| C2 | Theorem A, (b) ⟹ (c): construction for an arbitrary measure that violates (c) | [proved], §§5–6 |
| C3 | Corollaries A′, A″ | [proved], §11 |
| C4 | Theorem B | [proved], §§7–10 |
| C5 | Rank $\le2$: the difference of the averages tends to zero | known (Bessonov; Bessonov–Kapustin); proofs read |
| C6 | Numerical check of the construction in Theorem B on finite trees (`code_A/check_theorem_B.py`, `.txt`) | [numerical] |

**Idea for Theorem A.** At the scale $1/N$ only the pairs of points at distances comparable with $1/N$ matter for $D_N$. If (c) holds, there are almost no such pairs: up to a small part the measure consists of clusters that are much shorter than $1/N$ and whose distances are much larger than $1/N$. Inside a cluster $U^n$, $n\le N$, is almost a scalar, so both averages reproduce the block diagonal part of $X$; between the clusters both averages are small, by a Schur multiplier argument. So the two averages are asymptotically equal, although they need not converge.
If (c) fails, there are arbitrarily small scales $s$ at which a fixed part of $\mu$ is contained in intervals $J$ of length $s$ that split into two separated parts $A_J$, $B_J$ of comparable measure. The operator with the kernel $\frac{b(x)a(y)}{z_y-z_x}$, $b=\sum\pm(s/\mu(J))^{1/2}\mathbf 1_{B_J}$, $a=\sum\pm(s/\mu(J))^{1/2}\mathbf 1_{A_J}$, is bounded *for every measure*, because after the normalization it is the discrete Hilbert transform on a subset of a grid. It makes a contribution of fixed size to $D_N$ for $N\approx1/s$. Infinitely many such operators can be added only if they are almost orthogonal, and for this their action on constants, $h=T1$ and $h'=T^{\mathsf t}1$, has to be cancelled. For a singular measure the field $\int\frac{\alpha(y)}{z_y-z_x}d\mu(y)$ of a small function $\alpha$ can be very large. Two more pairs of functions, $-h/(\text{field})$ and $-h'/(\text{field})$, cancel $h$ and $h'$, and they are small in $L^2$. This gives a kernel $c(y)-c(x)+b(x)\cdot(a(y)-a(x))$ with $a,b$ in $\mathbb C^3$, of rank at most five.

**Idea for Theorem B.** Take an antisymmetric operator, $X^{\mathsf t}=-X$, with the kernel $\frac{(\Delta a_0)^2+2\Delta a_1\Delta g}{2\sin((x-y)/2)}$, $\Delta f=f(x)-f(y)$; then $W_N^+(X)=-W_N^-(X)^{\mathsf t}$, and it is enough that $D_N(X)$ converges. The measure lives on a Cantor set with two alternating kinds of splittings; $a_0$ and $a_1$ jump at the even and at the odd levels, with the critical size. The function $g$ is determined by the linear equation $X1=0$, which is solved by a Neumann series, since the field of $a_1$ from the preceding level dominates. With $X1=0$ and antisymmetry the boundedness is elementary. The splittings at the even levels have two different contraction ratios $\lambda_0,\lambda_1$ with $\log(\lambda\lambda_0)/\log(\lambda\lambda_1)$ irrational. So the scales at different places of the Cantor set are not synchronized, and by the renewal theorem the function $N\mapsto(D_N(X)f,h)$ has no logarithmically periodic oscillation: it converges.

