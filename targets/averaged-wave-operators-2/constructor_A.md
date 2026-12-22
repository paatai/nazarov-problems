Curated by Paata Ivanisvili

# N013: averaged wave operators on the singular spectrum; for which measures does Kapustin's conjecture hold, and can the past and the future differ?

Problem: N013 (Nazarov–Volberg 2002, §7, item 1), items (a) and (b) of the list "Open" on the sheet. Role: constructor A. Started 03:54 PT, 22 December 2026; report complete 05:55 PT.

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
| C6 | Numerical checks: building blocks of Theorem A for very different masses (`code_A/check_theorem_A.py`, `.txt`); construction of Theorem B on finite trees (`code_A/check_theorem_B.py`, `.txt`) | [numerical] |

**Idea for Theorem A.** At the scale $1/N$ only the pairs of points at distances comparable with $1/N$ matter for $D_N$. If (c) holds, there are almost no such pairs: up to a small part the measure consists of clusters that are much shorter than $1/N$ and whose distances are much larger than $1/N$. Inside a cluster $U^n$, $n\le N$, is almost a scalar, so both averages reproduce the block diagonal part of $X$; between the clusters both averages are small, by a Schur multiplier argument. So the two averages are asymptotically equal, although they need not converge.
If (c) fails, there are arbitrarily small scales $s$ at which a fixed part of $\mu$ is contained in intervals $J$ of length $s$ that split into two separated parts $A_J$, $B_J$ of comparable measure. The operator with the kernel $\frac{b(x)a(y)}{z_y-z_x}$, $b=\sum\pm(s/\mu(J))^{1/2}\mathbf 1_{B_J}$, $a=\sum\pm(s/\mu(J))^{1/2}\mathbf 1_{A_J}$, is bounded *for every measure*, because after the normalization it is the discrete Hilbert transform on a subset of a grid. It makes a contribution of fixed size to $D_N$ for $N\approx1/s$. Infinitely many such operators can be added only if they are almost orthogonal, and for this their action on constants, $h=T1$ and $h'=T^{\mathsf t}1$, has to be cancelled. For a singular measure the field $\int\frac{\alpha(y)}{z_y-z_x}d\mu(y)$ of a small function $\alpha$ can be very large. Two more pairs of functions, $-h/(\text{field})$ and $-h'/(\text{field})$, cancel $h$ and $h'$, and they are small in $L^2$. This gives a kernel $c(y)-c(x)+b(x)\cdot(a(y)-a(x))$ with $a,b$ in $\mathbb C^3$, of rank at most five.

**Idea for Theorem B.** Take an antisymmetric operator, $X^{\mathsf t}=-X$, with the kernel $\frac{(\Delta a_0)^2+2\Delta a_1\Delta g}{2\sin((x-y)/2)}$, $\Delta f=f(x)-f(y)$; then $W_N^+(X)=-W_N^-(X)^{\mathsf t}$, and it is enough that $D_N(X)$ converges. The measure lives on a Cantor set with two alternating kinds of splittings; $a_0$ and $a_1$ jump at the even and at the odd levels, with the critical size. The function $g$ is determined by the linear equation $X1=0$, which is solved by a Neumann series, since the field of $a_1$ from the preceding level dominates. With $X1=0$ and antisymmetry the boundedness is elementary. The splittings at the even levels have two different contraction ratios $\lambda_0,\lambda_1$ with $\log(\lambda\lambda_0)/\log(\lambda\lambda_1)$ irrational. So the scales at different places of the Cantor set are not synchronized, and by the renewal theorem the function $N\mapsto(D_N(X)f,h)$ has no logarithmically periodic oscillation: it converges.

## 3. Conventions

$\mathbb T=\mathbb R/2\pi\mathbb Z$ with the distance $|x-y|\le\pi$; $z_x=e^{ix}$. $\mu$ is a finite Borel measure on $\mathbb T$, $\mu\ne0$; $U$ is the multiplication by $z$ on $L^2(\mu)$. Scalar products are linear in the first variable. $B(x,r)=\{y:|x-y|<r\}$. For a bounded operator $X$ and $N\ge1$
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n,\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$
So $\|D_N(X)\|\le2\|X\|$. $X^{\mathsf t}$ is the transposed operator, $\int(Xf)g\,d\mu=\int f\,X^{\mathsf t}g\,d\mu$; $X^{\mathsf t}f=\overline{X^*\bar f}$. $C$ denotes absolute constants. For vectors $u,v\in\mathbb C^n$ we write $u\cdot v=\sum u_iv_i$.

*Integral operators.* Let $k$ be a function on $\mathbb T\times\mathbb T$ with $|k(x,y)|\le L|x-y|$. $\mathrm{Op}(k)$ is the integral operator $f\mapsto\int\frac{k(x,y)}{z_y-z_x}f(y)\,d\mu(y)$, the kernel being $0$ for $x=y$. Since $|z_y-z_x|=2\sin\frac{|x-y|}2\ge\frac2\pi|x-y|$, the kernel is bounded by $\frac\pi2L$. We have
$$\mathrm{Op}(k)U-U\,\mathrm{Op}(k)=\text{the integral operator with the kernel }k. \tag{3.1}$$
*The kernel of $D_N$.* Represent $x,y$ by numbers in $(-\pi,\pi]$ and put
$$G_N(t)=\frac{\sin\frac{(N+1)t}2\,\sin\frac{Nt}2}{N\sin^2\frac t2}.$$
Then $D_N(\mathrm{Op}(k))$ is the integral operator with the kernel $-e^{-i(x+y)/2}k(x,y)G_N(x-y)$. Indeed, the kernel is $\frac{k(x,y)}{z_y-z_x}\cdot\frac{2i}N\sum_{n=1}^N\sin nt$, $t=x-y$, and $\sum_{n=1}^N\sin nt=\sin\frac{Nt}2\sin\frac{(N+1)t}2/\sin\frac t2$, $z_y-z_x=-2ie^{i(x+y)/2}\sin\frac t2$. Moreover
$$|G_N(x-y)|\le\frac{\pi^2}{N|x-y|^2},\qquad G_N(t)\ge\frac4{\pi^2}N\quad\text{for real }|t|\le\frac\pi{N+1}. \tag{3.2}$$
(The second inequality: $\sin u\ge\frac2\pi u$ on $[0,\frac\pi2]$ and $\sin^2\frac t2\le\frac{t^2}4$.)

*Compact operators.* If $\mu$ has no atoms and $Z$ is compact, then $D_N(Z)\to0$ weakly. (3.3) For $Z=(\cdot,u)v$ this follows from $|(U^{\pm n}ZU^{\mp n}f,g)|\le\|v\|\|g\|\,|\int z^{\mp n}f\bar u\,d\mu|$, the Cauchy–Schwarz inequality and Wiener's theorem ($f\bar u\mu$ has no atoms); in general approximate $Z$ in norm by operators of finite rank.

## 4. Slowly varying measures: proof of (c) ⟹ (a)

Condition (c) of Theorem A: for every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\mu(B(x,2r))>(1+\varepsilon)\mu(B(x,r))\}\to0$ as $r\to0$. Then for all $K\ge1$, $\varepsilon>0$
$$\mu\{x\in\operatorname{supp}\mu:\mu(B(x,Kr))>(1+\varepsilon)\mu(B(x,r))\}\to0\qquad(r\to0), \tag{4.1}$$
because for $K\le2^q$ the quotient $\mu(B(x,Kr))/\mu(B(x,r))$ is at most the product of the $q$ quotients at the radii $r,2r,\dots,2^{q-1}r$.

**Lemma 4.1.** Let $\mu$ satisfy (c), $0<\varepsilon<1$, $c\ge1$. For all large $N$ there are finitely many compact sets $I_1,\dots,I_m$ with $\operatorname{diam}I_j\le\varepsilon/N$, $\operatorname{dist}(I_j,I_k)\ge c/N$ for $j\ne k$, and $\mu(\mathbb T\setminus\bigcup I_j)\le\varepsilon$.

*Proof.* Let $r=\varepsilon/(2N)$, $K=5+2c/\varepsilon$, $F=\{x\in\operatorname{supp}\mu:\mu(B(x,Kr))\le\frac32\mu(B(x,r))\}$. By (4.1) $\mu(\mathbb T\setminus F)\le\varepsilon$ for large $N$. Let $x,y\in F$ and $2r\le|x-y|\le(K-1)r$. Then $B(x,r)$, $B(y,r)$ are disjoint and contained in $B(x,Kr)\cap B(y,Kr)$, so the sum of the positive numbers $\mu(B(x,r))$, $\mu(B(y,r))$ is at most $\frac32$ times the smaller one, which is impossible. So for $x,y\in F$ either $|x-y|<2r$ or $|x-y|>(K-1)r$. As $K-1\ge4$, the relation $|x-y|<2r$ is an equivalence relation on $F$; its classes have diameter at most $2r=\varepsilon/N$ and mutual distances at least $(K-1)r\ge c/N$; so there are finitely many. Take their closures. ∎

**Lemma 4.2.** There is an absolute constant $C$ with the following property. Let $N\ge1$, $c\ge1$, let $V=\sum_je^{it_j}Q_j$ be a unitary operator with finitely many eigenvalues, $|t_j-t_k|\ge c/N$ for $j\ne k$, and let $Y$ be bounded with $Q_jYQ_j=0$ for all $j$. Then $\|\frac1N\sum_{n=1}^NV^{n}YV^{-n}\|\le\frac Cc\|Y\|$, and the same holds with $V^{-1}$ in place of $V$.

*Proof.* We may assume that there are at least two eigenvalues, so $c/N\le\pi$. Let $\psi\in C^1(\mathbb T)$, $0\le\psi\le1$, $\psi(t)=0$ for $|t|\le\frac c{2N}$, $\psi(t)=1$ for $|t|\ge\frac cN$, $|\psi'|\le\frac{4N}c$, and $\beta(t)=\psi(t)/(e^{it}-1)$. Then $\beta(t)=0$ for $|t|<\frac c{2N}$, $|\beta(t)|\le C/|t|$, $|\beta'(t)|\le C/t^2$. So $\|\beta\|_2^2\le CN/c$ and $\|\beta'\|_2^2\le C(N/c)^3$, and by the Cauchy–Schwarz inequality, applied to $|l|\le N/c$ and to $|l|>N/c$, $\sum_l|\hat\beta(l)|\le CN/c$. For $t=t_j-t_k$, $j\ne k$,
$$\frac1N\sum_{n=1}^Ne^{int}=\frac1N\bigl(e^{i(N+1)t}-e^{it}\bigr)\beta(t)=\frac1N\sum_l\hat\beta(l)\bigl(e^{i(N+1+l)t}-e^{i(1+l)t}\bigr).$$
Hence $\frac1N\sum_{n=1}^NV^nYV^{-n}=\frac1N\sum_l\hat\beta(l)\bigl(V^{N+1+l}YV^{-N-1-l}-V^{1+l}YV^{-1-l}\bigr)$, and the norm is at most $\frac2N\sum_l|\hat\beta(l)|\,\|Y\|$. ∎

**Proof of (c) ⟹ (a).** Let $\|X\|\le1$, $0<\varepsilon<1$, $c\ge1$; take the sets $I_j$ of Lemma 4.1 for a large $N$, points $t_j\in I_j$, the projections $P_j$ (multiplication by $\mathbf 1_{I_j}$), $P=\sum P_j$, and $V=\sum_je^{it_j}P_j$ on $\operatorname{ran}P$. For $1\le n\le N$ we have $\|(U^{\pm n}-V^{\pm n})P\|\le n\varepsilon/N\le\varepsilon$. So for $Z=PZP$, $\|U^{\pm n}ZU^{\mp n}-V^{\pm n}ZV^{\mp n}\|\le2\varepsilon\|Z\|$. Let $PXP=Z_0+Z_1$, $Z_0=\sum_jP_jXP_j$. Since $V^nZ_0V^{-n}=Z_0$ and $\|Z_0\|\le1$, $\|D_N(Z_0)\|\le4\varepsilon$. Since $\|Z_1\|\le2$, Lemma 4.2 gives $\|D_N(Z_1)\|\le8\varepsilon+4C/c$. As $P$ commutes with $U$, $D_N(PXP)=PD_N(X)P$. So for bounded $f,g$
$$|(D_N(X)f,g)|\le(12\varepsilon+4C/c)\|f\|\|g\|+2\|f-Pf\|\|g\|+2\|f\|\|g-Pg\|,$$
and $\|f-Pf\|\le\varepsilon^{1/2}\|f\|_\infty$. Let $N\to\infty$, then $\varepsilon\to0$, $c\to\infty$. Bounded functions are dense and $\|D_N(X)\|\le2$. ∎

This part uses nothing about the commutator, and the measure may have atoms.

## 5. Preparations for (b) ⟹ (c)

Suppose that (c) fails. We construct $X$ with $\operatorname{rank}(XU-UX)\le5$ for which $D_N(X)$ does not tend weakly to $0$.

**5.1. Reduction to a singular measure without atoms.** Let $\mu=\mu_a+\mu_s+\mu_d$ (absolutely continuous, singular without atoms, discrete). If $\mu_a\ne0$, then $L^2(\mu_a)$ is, by multiplication with the square root of the density, unitarily equivalent to $L^2(E,dt)$, $|E|>0$. Let $X$ be the compression of the Riesz projection $P_+$ to $L^2(E,dt)$, and $0$ on $L^2(\mu_s+\mu_d)$. Since $P_+U-UP_+$ has rank one, $\operatorname{rank}(XU-UX)\le1$. As $U^{-n}P_+U^n\to I$ and $U^nP_+U^{-n}\to0$ strongly, $D_N(X)\to-I$ weakly on $L^2(E,dt)$. So let $\mu_a=0$. By the differentiation theorem for centred intervals $\mu_d(B(x,r))/\mu_s(B(x,r))\to0$ for $\mu_s$-almost all $x$, and $\mu(B(x,2r))/\mu(B(x,r))\to1$ at the atoms. So if $\mu_s$ satisfied (c), $\mu$ would satisfy (c). Hence $\mu_s$ does not satisfy (c), and if $X_s$ is an example for $\mu_s$, then $X_s\oplus0$ is one for $\mu$. *From now on $\mu$ is singular and has no atoms.* In particular
$$\sup\{\mu(J):J\text{ an arc},|J|\le s\}\to0\qquad(s\to0). \tag{5.1}$$

**Lemma 5.1 (splitting).** There are $\eta\in(0,\frac1{48})$, $\delta>0$, numbers $s_j\to0$, $A_j\to\infty$ and finite families $\mathcal J_j$ of closed arcs of length $s_j$ with
(i) $\operatorname{dist}(J,J')\ge s_j$ for different $J,J'\in\mathcal J_j$, and $-1\notin J$ (as a point of the unit circle);
(ii) $\mu(J)\ge A_js_j$ for $J\in\mathcal J_j$;
(iii) every $J\in\mathcal J_j$ contains an arc $A_J$ and a Borel set $B_J$ with $\operatorname{dist}(A_J,B_J)\ge\eta s_j$ and $\mu(A_J),\mu(B_J)\ge\eta\,\mu(J)$;
(iv) $\sum_{J\in\mathcal J_j}\mu(J)\ge\delta$.

*Proof.* As (c) fails, there are $\varepsilon_0,\delta_0\in(0,1)$ and $r_j\to0$ with $\mu(S_j)\ge\delta_0$ for $S_j=\{x\in\operatorname{supp}\mu:\mu(B(x,2r_j))>(1+\varepsilon_0)\mu(B(x,r_j))\}$. Let $s_j=2\pi/M_j$ with an even integer $M_j$ and $8r_j\le s_j\le16r_j$. Consider the arcs $[ls_j/2,\,ls_j/2+s_j]$, $0\le l<2M_j$. Their middle halves $J^*$ cover $\mathbb T$. Arcs whose numbers $l$ are congruent modulo $4$ have mutual distances at least $s_j$. So one residue class $\mathcal J$ satisfies $\sum_{J\in\mathcal J}\mu(S_j\cap J^*)\ge\delta_0/4$. Let $\theta=\delta_0/(8\mu(\mathbb T))$ and $\mathcal J'=\{J\in\mathcal J:\mu(J)>0,\ \mu(S_j\cap J^*)\ge\theta\mu(J)\}$. Then $\sum_{J\in\mathcal J'}\mu(J)\ge\delta_0/4-\theta\mu(\mathbb T)=\delta_0/8$.

Let $q$ be an integer with $q>48$, $\frac1q<\theta$, $(1-\frac1q)^{-1}\le1+\varepsilon_0$, and $\eta=\frac1q$. *Claim: if $J\in\mathcal J'$ and $I\subset J$ is an arc with $|I|\le3s_j/q$, then $\mu(I)<(1-\frac1q)\mu(J)$.* Otherwise $\mu(J\setminus I)\le\frac1q\mu(J)<\mu(S_j\cap J^*)$, so there is a point $x\in S_j\cap J^*\cap I$. Since $|I|\le48r_j/q<r_j$, $I\subset B(x,r_j)$; since $2r_j\le s_j/4$, $B(x,2r_j)\subset J$. So $\mu(B(x,2r_j))\le\mu(J)\le(1-\frac1q)^{-1}\mu(I)\le(1+\varepsilon_0)\mu(B(x,r_j))$, a contradiction to $x\in S_j$.

Divide $J\in\mathcal J'$ into $q$ arcs of length $s_j/q$, let $A_J$ be one with the largest measure, $I$ the union of $A_J$ and its neighbours in $J$, and $B_J=J\setminus I$. Then $\mu(A_J)\ge\frac1q\mu(J)$, by the claim $\mu(B_J)>\frac1q\mu(J)$, and $\operatorname{dist}(A_J,B_J)\ge s_j/q$. This is (iii).

*Light arcs.* For every $A>0$, $\sum\{\mu(J):J\in\mathcal J',\mu(J)\le As_j\}\to0$ as $j\to\infty$. Let $\epsilon>0$ and let $F$ be a compact set of Lebesgue measure zero with $\mu(\mathbb T\setminus F)\le\epsilon$. The arcs $J$ that do not meet $F$ have total measure at most $\epsilon$. The arcs that meet $F$ are contained in $\{\operatorname{dist}(\cdot,F)\le s_j\}$, whose Lebesgue measure $m_j$ tends to $0$; so the light ones among them have total measure at most $Am_j\to0$. Hence there are $A_j\to\infty$ such that the arcs with $\mu(J)\le A_js_j$ have total measure at most $\delta_0/32$ for large $j$. We drop these arcs and the arc that contains $-1$, whose measure tends to $0$ by (5.1). This gives (i)–(iv) with $\delta=\delta_0/16$, for large $j$. ∎

Let $\Omega_j=\bigcup_{J\in\mathcal J_j}J$. *Passing to a subsequence we assume that $\mathbf 1_{\Omega_j}\to w$ weakly in $L^2(\mu)$.* Then $0\le w\le1$, $\int w\,d\mu\ge\delta$, and
$$\liminf_{j\to\infty}\sum_{J\in\mathcal J_j}\int_{B_J}w\,d\mu\ \ge\ \eta\int w^2d\mu>0. \tag{5.2}$$
For the proof let $\tilde w$ be continuous, $0\le\tilde w\le1$, $\|w-\tilde w\|_{L^1(\mu)}\le\epsilon$, and let $o_j$ be the oscillation of $\tilde w$ on arcs of length $s_j$. The sum is at least $\sum_J(\min_J\tilde w)\mu(B_J)-\epsilon\ge\eta\sum_J(\min_J\tilde w)\mu(J)-\epsilon\ge\eta\int_{\Omega_j}\tilde w\,d\mu-o_j\mu(\mathbb T)-\epsilon\to\eta\int w\tilde w\,d\mu-\epsilon\ge\eta\int w^2d\mu-2\epsilon$. Put
$$\delta_1=\frac\eta8\int w^2d\mu. \tag{5.3}$$

*Cut-off functions.* For $J\in\mathcal J_j$ let $e_J^A,e_J^B\in C^\infty(\mathbb T)$ be functions with values in $[0,1]$, supported in the interior of $J$ and in the $\frac{\eta s_j}8$-neighbourhoods of $A_J$ and $B_J$, with $\int e_J^Ad\mu\ge\frac12\mu(A_J)$, $\int e_J^Bd\mu\ge\frac12\mu(B_J)$.

**Lemma 5.2 (Hilbert's inequality for arbitrary masses).** Let $\mathcal J$ be a finite family of arcs of length $s\le1$ with mutual distances at least $s$ and with $\mu(J)>0$, let $0<\eta<1$, and let $u=\sum_Ju_J$, $v=\sum_Jv_J$ with bounded Borel functions $u_J,v_J$ that vanish outside $J$, $|u_J|,|v_J|\le(s/\mu(J))^{1/2}$, and $|x-y|\ge\frac14\eta s$ if $u_J(x)v_J(y)\ne0$. Then $\|\mathrm{Op}(u(x)v(y))\|\le C/\eta$.

*Proof.* Let $t_J$ be the centre of $J$ and $\ell_J(f)=\int v_Jf\,d\mu$. Then $|\ell_J(f)|\le(s/\mu(J))^{1/2}\mu(J)^{1/2}\|f\mathbf 1_J\|=s^{1/2}\|f\mathbf 1_J\|$ and $\|u_J\|\le s^{1/2}$. For $x\in J$, $y\in J'\ne J$ we have $|x-y|\ge\frac13|t_J-t_{J'}|$ and
$$\Bigl|\frac1{z_y-z_x}-\frac1{z_{t_{J'}}-z_{t_J}}\Bigr|\le\frac{Cs}{|t_J-t_{J'}|^2}.$$
*Main part:* $f\mapsto\sum_Ju_J\sum_{J'\ne J}\ell_{J'}(f)(z_{t_{J'}}-z_{t_J})^{-1}$. The $u_J$ have disjoint supports, so its norm is at most $s$ times the norm of the matrix $((z_{t_{J'}}-z_{t_J})^{-1})_{J\ne J'}$ on $\ell^2$. Since $z_b-z_a=2ie^{i(a+b)/2}\sin\frac{b-a}2$, this norm is at most $C/s$ by Hilbert's inequality in the form of Montgomery and Vaughan (Hilbert's inequality, J. London Math. Soc. (2) 8 (1974), 73–82, Theorem 1: $|\sum_{r\ne q}\xi_r\bar\xi_q\operatorname{cosec}\pi(x_r-x_q)|\le\Delta^{-1}\sum|\xi_r|^2$ if $\|x_r-x_q\|\ge\Delta$ modulo $1$; the matrix is skew-symmetric, so the bound for the quadratic form gives the norm). *Error:* its norm is at most the norm of the matrix $(Cs^2|t_J-t_{J'}|^{-2})_{J\ne J'}$, which is at most $C$ by Schur's test. *Diagonal blocks:* the kernel is at most $\frac s{\mu(J)}\cdot\frac C{\eta s}$ on $J\times J$; so the norm is at most $C/\eta$. ∎

The point of Lemma 5.2 is that no relation between the masses $\mu(J)$ is needed.

**Lemma 5.3 (fields).** For all large $j$ there are real functions $\alpha_j,\beta_j\in C^\infty(\mathbb T)$ and an open set $G_j$ with positive distance from $\operatorname{supp}\alpha_j\cup\operatorname{supp}\beta_j$ such that, with $\mathcal A_j(x)=\int\frac{\alpha_j(y)}{z_y-z_x}d\mu(y)$ and $\mathcal B_j(y)=\int\frac{\beta_j(x)}{z_y-z_x}d\mu(x)$,
(F1) $|\mathcal A_j|,|\mathcal B_j|\ge\frac\eta8A_j^{1/2}$ on $G_j$;
(F2) $\|\alpha_j\|_2^2,\|\beta_j\|_2^2\le\mu(\mathbb T)/A_j$;
(F3) the operators $\Lambda_jf(x)=\frac{\mathbf 1_{G_j}(x)}{\mathcal A_j(x)}\int\frac{\alpha_j(y)f(y)}{z_y-z_x}d\mu(y)$ and $\Lambda_j'f(y)=\frac{\mathbf 1_{G_j}(y)}{\mathcal B_j(y)}\int\frac{\beta_j(x)f(x)}{z_y-z_x}d\mu(x)$ have norms at most $C/\eta^2$ on $L^2(\mu)$;
(F4) $\int_{G_j}w\,d\mu\ge\delta_1$.

*Proof.* Let $s=s_j\le1$, $\mathcal J=\mathcal J_j$. For signs $\varepsilon_J,\varepsilon_J'\in\{\pm1\}$ let $\alpha_j=\sum_J\varepsilon_J(s/\mu(J))^{1/2}e_J^A$, $\beta_j=\sum_J\varepsilon'_J(s/\mu(J))^{1/2}e_J^A$, and
$$G_j=\bigcup_J\Bigl\{x\in\operatorname{int}J:\operatorname{dist}(x,A_J)>\tfrac{\eta s}2,\ |\mathcal A_j(x)|>\tfrac\eta8\bigl(\tfrac{\mu(J)}s\bigr)^{1/2},\ |\mathcal B_j(x)|>\tfrac\eta8\bigl(\tfrac{\mu(J)}s\bigr)^{1/2}\Bigr\}.$$
(F1) follows from (ii), and (F2) from $\int\alpha_j^2d\mu\le\sum_J\frac s{\mu(J)}\mu(J)=s\,\#\mathcal J\le\mu(\mathbb T)/A_j$. (F3) follows from Lemma 5.2, because $|\mathbf 1_{G_j}/\mathcal A_j|\le\frac8\eta(s/\mu(J))^{1/2}$ on $J$ and the supports in $J$ have distance at least $\frac{\eta s}2-\frac{\eta s}8$. (F4) *Choice of the signs.* Let $x\in J$, $\operatorname{dist}(x,A_J)>\frac{\eta s}2$. The part of $\mathcal A_j(x)$ that comes from $J$ is $\varepsilon_Jo$ with $o=(s/\mu(J))^{1/2}\int\frac{e^A_J(y)}{z_y-z_x}d\mu(y)$. As $\operatorname{supp}e_J^A$ is contained in an arc that does not contain $x$, $\sin\frac{y-x}2$ has a constant sign there, and $e^{-i(x+y)/2}$ varies by at most $\frac12$; since $|z_y-z_x|\le s$, $|o|\ge(s/\mu(J))^{1/2}\cdot\frac1{2s}\int e_J^Ad\mu\ge\frac\eta4(\mu(J)/s)^{1/2}$. If $F$ is the part of the other arcs, then $\max(|F+o|,|F-o|)\ge|o|$. So for independent random signs $|\mathcal A_j(x)|>\frac\eta8(\mu(J)/s)^{1/2}$ with probability at least $\frac12$; the same holds for $\mathcal B_j(x)$, independently. So the mean of $\int_{G_j}w\,d\mu$ is at least $\frac14\sum_J\int_{B_J}w\,d\mu$, and by (5.2), (5.3) this is at least $\delta_1$ for large $j$. ∎

**Lemma 5.4 (jumps).** Let $G$ be open and $\int_Gw\,d\mu\ge\delta_1$. For all large $i$ there are real $a_i,b_i\in C^\infty(\mathbb T)$ with disjoint supports, both compact subsets of $G$, such that for $T_i=\mathrm{Op}(b_i(x)a_i(y))$, $h_i=T_i\mathbf 1$, $h_i'=T_i^{\mathsf t}\mathbf 1$ and $N_i=\lfloor\pi/s_i\rfloor-1$
(J1) $\|T_i\|\le C/\eta$; (J2) $\|a_i\|_2,\|b_i\|_2\to0$; (J3) $h_i\to0$ and $h_i'\to0$ weakly in $L^2(\mu)$;
(J4) $\iint b_i(x)a_i(y)G_{N_i}(x-y)\,d\mu(x)d\mu(y)\ge c_1:=\eta^2\delta_1/(4\pi^2)$.

*Proof.* Let $s=s_i$ and $\mathcal K=\{K\in\mathcal J_i:K\subset G\}$. Choose $\epsilon>0$ with $\int_{G'}w\,d\mu\ge\frac12\delta_1$, $G'=\{x\in G:\operatorname{dist}(x,\mathbb T\setminus G)>\epsilon\}$. For $s_i<\epsilon$ every $K\in\mathcal J_i$ that meets $G'$ belongs to $\mathcal K$. So $\sum_{K\in\mathcal K}\mu(K)\ge\mu(\Omega_i\cap G')\to\int_{G'}w\,d\mu\ge\frac12\delta_1$.
Let $\omega_K,o_K\in\{\pm1\}$ be independent random signs, $e_K^{(1)}=e_K^B$, $e_K^{(-1)}=e_K^A$, $\varrho_K=(s/\mu(K))^{1/2}$,
$$b_i=\sum_{K\in\mathcal K}\omega_K\varrho_Ke_K^{(o_K)},\qquad a_i=\sum_{K\in\mathcal K}\omega_K\varrho_Ke_K^{(-o_K)} .$$
(J1) is Lemma 5.2. (J2) holds as (F2) with $A_i$. In particular $\|h_i\|_2,\|h_i'\|_2\le C\mu(\mathbb T)^{1/2}/\eta$.

(J3) Let $\varphi\in C^1(\mathbb T)$. Then $\int h_i\varphi\,d\mu=\sum_{K,K'}\omega_K\omega_{K'}I_{KK'}$ with $I_{KK'}=\varrho_K\varrho_{K'}\iint\varphi(x)\frac{e_K^{(o_K)}(x)e_{K'}^{(-o_{K'})}(y)}{z_y-z_x}d\mu d\mu$. *Diagonal terms.* If $o_K$ is replaced by $-o_K$ and $x$, $y$ are exchanged, the denominator changes its sign. So the mean of $I_{KK}$ is $\frac12\varrho_K^2\iint(\varphi(x)-\varphi(y))\frac{e_K^B(x)e_K^A(y)}{z_y-z_x}d\mu d\mu$, which is at most $C\|\varphi'\|_\infty s\mu(K)$ in absolute value; the sum over $K$ tends to $0$. As $|I_{KK}|\le C\|\varphi\|_\infty\mu(K)/\eta$ and the $I_{KK}$ are independent, the variance of their sum is at most $C\|\varphi\|^2_\infty\eta^{-2}\max_K\mu(K)\,\mu(\mathbb T)\to0$ by (5.1). *Other terms.* For given $o$ the second moment of $\sum_{K\ne K'}\omega_K\omega_{K'}I_{KK'}$ is at most $2\sum_{K\ne K'}|I_{KK'}|^2$, and $|I_{KK'}|\le C\|\varphi\|_\infty s(\mu(K)\mu(K'))^{1/2}/|t_K-t_{K'}|$. Since $\sum_{K\ne K'}s^2/|t_K-t_{K'}|^2\le C$ for every $K'$, the second moment is at most $C\|\varphi\|_\infty^2\max_K\mu(K)\,\mu(\mathbb T)\to0$. So $\int h_i\varphi\,d\mu\to0$ in probability, and in the same way $\int h_i'\varphi\,d\mu\to0$.

(J4) $N_i+1\le\pi/s$ and $N_is\ge\pi-2s$. The function $G_N$ is even. By (3.2) the terms with $K=K'$ give at least $\sum_K\frac s{\mu(K)}\cdot\frac4{\pi^2}N_i\bigl(\frac\eta2\mu(K)\bigr)^2=\frac{\eta^2}{\pi^2}N_is\sum_K\mu(K)\ge\frac{\eta^2\delta_1}{\pi^2}$ for large $i$. The terms with $K\ne K'$ are $\omega_K\omega_{K'}$ times numbers of modulus at most $Cs(\mu(K)\mu(K'))^{1/2}N_i^{-1}|t_K-t_{K'}|^{-2}$; as before the second moment of their sum is at most $C(N_is)^{-2}\max_K\mu(K)\mu(\mathbb T)\to0$.

Let $\varphi_1,\varphi_2,\dots\in C^1(\mathbb T)$ be dense in $L^2(\mu)$. By what has been shown there are $q_i\to\infty$, $\epsilon_i\to0$ such that for large $i$ with positive probability $|\int h_i\varphi_ld\mu|+|\int h'_i\varphi_ld\mu|\le\epsilon_i$ for $l\le q_i$ and the sum of the terms with $K\ne K'$ in (J4) is at most $\frac12\eta^2\delta_1/\pi^2$ in absolute value. Fix such signs. As $\|h_i\|_2$, $\|h'_i\|_2$ are bounded, (J3) follows. ∎

## 6. The construction; end of the proof of Theorem A

**6.1. One stage.** Let $j$ be large and take $\alpha=\alpha_j$, $\beta=\beta_j$, $G=G_j$, $\mathcal A,\mathcal B,\Lambda,\Lambda'$ from Lemma 5.3. For large $i$ take $a^0=a_i$, $b^0=b_i$, $T=T_i$, $h=h_i$, $h'=h_i'$ from Lemma 5.4 for this $G$. The function $h(x)=b^0(x)\int\frac{a^0(y)}{z_y-z_x}d\mu(y)$ is smooth and $\operatorname{supp}h\subset\operatorname{supp}b^0\subset G$; in the same way $\operatorname{supp}h'\subset\operatorname{supp}a^0\subset G$. Put
$$b^1=-\frac h{\mathcal A},\quad a^2=-\frac{h'}{\mathcal B}\quad(\text{on }G;\ 0\text{ elsewhere}),\qquad S=\mathrm{Op}(b^1(x)\alpha(y)),\quad S'=\mathrm{Op}(\beta(x)a^2(y)),\quad Y=T+S+S'.$$
All these functions belong to $C^\infty(\mathbb T)$, and the kernels are bounded. So $Y=Y_{j,i}$ is a Hilbert–Schmidt operator.

**Lemma 6.1.** (a) There is a number $C_0$ that depends only on $\eta$ such that for every large $j$ we have $\|Y_{j,i}\|\le C_0$ if $i\ge i_0(j)$. (b) For every $f\in L^2(\mu)$ and $\epsilon>0$ there is $j_1$ such that for every $j\ge j_1$ we have $\|Y_{j,i}f\|+\|Y_{j,i}^{\mathsf t}f\|\le\epsilon$ if $i\ge i_1(j)$.

*Proof.* (i) Let $u$ be bounded on $G$ with $|u(x)-u(y)|\le L|x-y|$ for $x,y\in G$. Then $Tu=hu+\varrho$ with $\varrho(x)=b^0(x)\int a^0(y)\frac{u(y)-u(x)}{z_y-z_x}d\mu(y)$, so $\|\varrho\|\le\frac\pi2L\mu(\mathbb T)^{1/2}\|a^0\|\|b^0\|$ and
$$\|hu\|\le\|T\|\,\|u\mathbf 1_G\|+2L\mu(\mathbb T)^{1/2}\|a^0\|\|b^0\|. \tag{6.1}$$
The same holds for $T^{\mathsf t}$ and $h'$.
(ii) $Sf=-h\cdot\Lambda f$ and $S'^{\mathsf t}f=-h'\cdot\Lambda'f$. For $\|f\|\le1$ we have $\|\Lambda f\|\le C/\eta^2$, and $\Lambda f$ satisfies the Lipschitz condition in (i) with a constant $L_j$ that depends only on $j$: the closure of $G$ has a neighbourhood in which $\mathcal A$ is smooth and different from $0$ and whose distance from $\operatorname{supp}\alpha$ is positive. So by (6.1) and (J1), (J2) $\|S\|\le C\eta^{-3}+o(1)$ as $i\to\infty$, and the same holds for $S'$. This proves (a).
(iii) By (a) it is enough to prove (b) for $f\in C^1(\mathbb T)$. By (i) $Tf+Sf=h\,(f-\Lambda f)+\varrho$ with $\|\varrho\|\to0$ as $i\to\infty$. On $G$
$$|\Lambda f(x)-f(x)|=\frac1{|\mathcal A(x)|}\Bigl|\int\alpha(y)\frac{f(y)-f(x)}{z_y-z_x}d\mu(y)\Bigr|\le\frac8{\eta A_j^{1/2}}\cdot\frac\pi2\|f'\|_\infty\mu(\mathbb T)^{1/2}\|\alpha\|,$$
which tends to $0$ as $j\to\infty$, uniformly on $G$ and for all $i$; and $\|h\|\le C\mu(\mathbb T)^{1/2}/\eta$. Next, $S'f(x)=-\int\frac{\beta(x)f(y)}{\mathcal B(y)(z_y-z_x)}\mathbf 1_G(y)\,h'(y)\,d\mu(y)$. For fixed $j$ this is a Hilbert–Schmidt operator, which does not depend on $i$, applied to $h'=h'_i$; by (J3) it tends to $0$ in norm as $i\to\infty$. The transposed operators are treated in the same way: $T^{\mathsf t}f+S'^{\mathsf t}f=h'(f-\Lambda'f)+\varrho'$, and $S^{\mathsf t}f$ is a fixed Hilbert–Schmidt operator applied to $h$. ∎

**6.2. The choice of the parameters.** We choose $j_1,i_1,j_2,i_2,\dots$ one after the other and write $\alpha_m,\beta_m,G_m,a_m^0,b_m^0,b_m^1,a_m^2,T_m,S_m,S'_m,Y_m$ and $N_m=\lfloor\pi/s_{i_m}\rfloor-1$ for the objects of 6.1 with $j=j_m$, $i=i_m$. Let
$$a_{(2m-1)}=(0,\alpha_m,0),\quad b_{(2m-1)}=(0,0,\beta_m),\quad a_{(2m)}=(a_m^0,0,a_m^2),\quad b_{(2m)}=(b_m^0,b_m^1,0).$$
Then $b_{(t)}(x)\cdot a_{(t)}(x)=0$ for all $t$ and $x$. (6.2) Let $\Pi_m\ge1$ be larger than the sum of the suprema and of the Lipschitz constants of all $a_{(t)},b_{(t)}$ with $t\le2m$, $\Pi_0=1$. For $t'<t$ let
$$E_{t',t}=\mathrm{Op}\bigl((b_{(t')}(x)-b_{(t')}(y))\cdot a_{(t)}(y)\bigr),\qquad E'_{t',t}=\mathrm{Op}\bigl(b_{(t)}(x)\cdot(a_{(t')}(y)-a_{(t')}(x))\bigr).$$
If $t'\le2l$, the Hilbert–Schmidt norms of these operators are at most $C\Pi_l\mu(\mathbb T)^{1/2}\|a_{(t)}\|$ and $C\Pi_l\mu(\mathbb T)^{1/2}\|b_{(t)}\|$. For $t'=2m-1$, $t=2m$ (the same stage) they are $S'_m$ and $S_m$, because $\beta_m=0$ on $\operatorname{supp}a_m^2$ and $\alpha_m=0$ on $\operatorname{supp}b_m^1$. (6.3) Let $f_0(y)=e^{iy/2}$, $g_0(x)=e^{-ix/2}$ for $x,y\in(-\pi,\pi]$. Let $X_{m}$ be the sum of $Y_1,\dots,Y_m$ and of all $E_{t',t},E'_{t',t}$ with $t'<t\le2m$ that belong to different stages. We require for every $m$, with $X_0=0$:
(P1) $\|Y_m\|\le C_0$, and $\|Y_mY_l^*\|+\|Y_m^*Y_l\|\le16^{-m}$ for $l<m$;
(P2) $\|a_{(t)}\|+\|b_{(t)}\|\le2^{-m}/\Pi_{m-1}$ for $t\in\{2m-1,2m\}$;
(P3) $|(Y_mU^{-n}f_0,U^{-n}g_0)|\le2^{-m}$ for all $|n|\le N_{m-1}$ (for $m\ge2$);
(P4) $N_m>N_{m-1}$, $|(D_{N_m}(X_{m-1})f_0,g_0)|\le2^{-m}$ and $|(D_{N_m}(S_m+S'_m)f_0,g_0)|\le2^{-m}$;
(P5) (J4) holds for $a_m^0,b_m^0$ and $N_m$.

*This is possible.* Suppose that the stages before $m$ are fixed. By Lemma 6.1 (a), $\|Y_m\|\le C_0$ for large $i_m$. The operators $Y_l$, $l<m$, are compact, so $Y_l$ and $Y_l^*$ map the unit ball into relatively compact sets; by Lemma 6.1 (a), (b) and $Y_m^*f=\overline{Y_m^{\mathsf t}\bar f}$ we get (P1) and (P3) if $j_m$ is large and then $i_m$ is large. In (P2) $\|\alpha_m\|$, $\|\beta_m\|$ and $\|b_m^1\|\le\frac8{\eta A_{j_m}^{1/2}}\|h\|$, $\|a_m^2\|\le\frac8{\eta A_{j_m}^{1/2}}\|h'\|$ are small for large $j_m$, and $\|a_m^0\|$, $\|b_m^0\|$ for large $i_m$. As $i_m\to\infty$, $N_m\to\infty$. $X_{m-1}$ is a Hilbert–Schmidt operator, so the second part of (P4) follows from (3.3). By Section 3 and (3.2) $|(D_{N}(S_m)f_0,g_0)|\le\frac{\pi^2}{Nd^2}\|b_m^1\|_{L^1}\|\alpha_m\|_{L^1}$, where $d>0$ is the distance of $G_m$ from $\operatorname{supp}\alpha_m\cup\operatorname{supp}\beta_m$, which depends only on $j_m$; the same holds for $S'_m$.

**6.3. The operator.** By (P1) and the Cotlar–Stein lemma $\sum_mY_m$ converges in the strong operator topology. By (P2) the sum of the Hilbert–Schmidt norms of all $E_{t',t},E'_{t',t}$ with $t',t$ in different stages is at most $C\mu(\mathbb T)^{1/2}\sum_m2^{-m}$ (if $t\in\{2m-1,2m\}$, then $t'\le2m-2$, and the sum of the Lipschitz constants of all $a_{(t')},b_{(t')}$ with $t'\le2m-2$ is at most $\Pi_{m-1}$). So $X_m$ converges strongly to a bounded operator $X$, and
$$\|X-X_{m-1}-Y_m-\textstyle\sum_{l>m}Y_l\|\le C\mu(\mathbb T)^{1/2}2^{-m}. \tag{6.4}$$

*The commutator.* Let $a^{[m]}=\sum_{t\le2m}a_{(t)}$, $b^{[m]}=\sum_{t\le2m}b_{(t)}$, $c^{[m]}=-\sum_{t'<t\le2m}b_{(t')}\cdot a_{(t)}$ and
$$k^{[m]}(x,y)=c^{[m]}(y)-c^{[m]}(x)+b^{[m]}(x)\cdot\bigl(a^{[m]}(y)-a^{[m]}(x)\bigr). \tag{6.5}$$
We expand (6.5). By (6.2) the terms with $t'=t$ give $\sum_tb_{(t)}(x)\cdot a_{(t)}(y)$; for $t'<t$ we get
$$-b_{(t')}(y)\cdot a_{(t)}(y)+b_{(t')}(x)\cdot a_{(t)}(x)+b_{(t')}(x)\cdot\bigl(a_{(t)}(y)-a_{(t)}(x)\bigr)+b_{(t)}(x)\cdot\bigl(a_{(t')}(y)-a_{(t')}(x)\bigr)$$
$$=\bigl(b_{(t')}(x)-b_{(t')}(y)\bigr)\cdot a_{(t)}(y)+b_{(t)}(x)\cdot\bigl(a_{(t')}(y)-a_{(t')}(x)\bigr).$$
Since $b_{(2l-1)}(x)\cdot a_{(2l-1)}(y)=0$ and $b_{(2l)}(x)\cdot a_{(2l)}(y)=b_l^0(x)a_l^0(y)$, (6.3) shows $X_m=\mathrm{Op}(k^{[m]})$. By (3.1) $X_mU-UX_m$ is the integral operator with the kernel $k^{[m]}$. By (P2) $a^{[m]}\to a$ and $b^{[m]}\to b$ in $L^2(\mu;\mathbb C^3)$. For $t'<t$ in different stages, $t\in\{2l-1,2l\}$, the $L^2$-norms of $b_{(t')}\cdot a_{(t)}$ and $b_{(t)}\cdot a_{(t')}$ are at most $\|b_{(t')}\|_\infty\|a_{(t)}\|$ and $\|a_{(t')}\|_\infty\|b_{(t)}\|$, and the sum over $t'\le2l-2$ is at most $2^{-l}$; for $t'=2l-1$, $t=2l$ both products vanish, since $\beta_la_l^2=0$ and $b_l^1\alpha_l=0$. So $c^{[m]}\to c$ and $b^{[m]}\cdot a^{[m]}\to b\cdot a$ in $L^2(\mu)$, and $k^{[m]}\to k$ in $L^2(\mu\times\mu)$. Hence $XU-UX$ is the integral operator with the kernel
$$k(x,y)=c(y)-(c+b\cdot a)(x)+\sum_{i=1}^3b^i(x)a^i(y), \tag{6.6}$$
and its rank is at most five.

*The averages.* Let $N=N_m$. By (6.4) $(D_N(X)f_0,g_0)$ differs by at most $C\mu(\mathbb T)2^{-m}$ from
$$(D_N(X_{m-1})f_0,g_0)+(D_N(T_m)f_0,g_0)+(D_N(S_m+S'_m)f_0,g_0)+\sum_{l>m}(D_N(Y_l)f_0,g_0).$$
By (P4) the first and the third term are at most $2^{-m}$ in absolute value. For $l>m$ we have $N\le N_{l-1}$, so $|(D_N(Y_l)f_0,g_0)|\le2\cdot2^{-l}$ by (P3). By Section 3 and the choice of $f_0,g_0$ the second term is $-\iint b_m^0(x)a_m^0(y)G_{N}(x-y)d\mu d\mu\le-c_1$. So $\limsup_m\operatorname{Re}(D_{N_m}(X)f_0,g_0)\le-c_1<0$, and $D_N(X)$ does not tend weakly to $0$. This proves Theorem A. ∎

**Remark 6.2 (the rank).** By Bessonov's theorem the rank in this construction is at least three. For every $r\ge5$ there is an example of rank exactly $r$: let $q=\operatorname{rank}(XU-UX)\in\{3,4,5\}$ and add to $X$ a Hilbert–Schmidt operator with the kernel $\sum_{\nu\le r-q}\frac{g_\nu(x)h_\nu(y)}{z_y-z_x}$ on $F_1\times F_2$, where $F_1,F_2$ are disjoint compact sets of positive measure and $g_\nu$, $h_\nu$ are bounded functions supported in $F_1$, $F_2$ that are linearly independent of the functions in (6.6). By (3.3) this does not change the limit behaviour of $D_N$.
## 7. Theorem B: the measure and the operator

In Sections 7–10 $\delta\in(0,\frac1{100})$ is a small number, and $C$ denotes absolute constants, in particular independent of $\delta$; $C_\delta$ may depend on $\delta$. At the end $\delta$ is fixed so small that finitely many inequalities of the form $C\delta\le\frac12$ hold. "$A=O(B)$" means $|A|\le CB$.

**7.1. The tree.** $\Omega=\{0,1\}^{\mathbb N}$ with the uniform product probability $P$; $\omega_1,\omega_2,\dots$ are the digits of $\omega$; $\mathbb E_m$ is the conditional expectation with respect to $\omega_1,\dots,\omega_m$ ($\mathbb E_0$ is the mean), and $(F)_m=\mathbb E_mF-\mathbb E_{m-1}F$ for bounded $F$, $m\ge1$. For a finite word $v$ let $C_v$ be the cell of all $\omega$ that begin with $v$; $P(C_v)=2^{-|v|}$. $C_m(\omega)$ is the cell of level $m$ that contains $\omega$, and $\operatorname{osc}_mF(\omega)$ is the oscillation of $F$ on $C_m(\omega)$. We have $|(F)_m|\le\operatorname{osc}_{m-1}F$. For $\omega\ne\omega'$ let $\ell(\omega,\omega')$ be the first place where they differ. Let
$$\lambda=\tfrac14\delta^2,\qquad d=\tfrac12\delta,\qquad 0<\lambda_1<\lambda_0\le\tfrac1{16}\delta^4\ \text{ with }\ \frac{\log(\lambda\lambda_0)}{\log(\lambda\lambda_1)}\notin\mathbb Q .$$
Put $\varrho_0=d$, $\varrho_\ell=\lambda\varrho_{\ell-1}$ for odd $\ell$ and $\varrho_\ell=\lambda_{\omega_\ell}\varrho_{\ell-1}$ for even $\ell$, and
$$x(\omega)=\sum_{\ell\ge1}\omega_\ell\,\varrho_{\ell-1}(\omega),\qquad\kappa_\ell=2^{\ell-1}\varrho_{\ell-1},\qquad\theta_\ell=\omega_\ell-\tfrac12 .$$
$\varrho_{\ell-1}$ and $\kappa_\ell$ depend on $\omega_1,\dots,\omega_{\ell-1}$ only. A cell $C_v$ with $|v|=\ell-1$ is divided at the level $\ell$ into two cells whose images under $x$ have a distance close to $\varrho_v:=\varrho_{\ell-1}$ and diameters at most $\frac{11}{10}\lambda\varrho_v$. So $x$ is injective, $0\le x\le2d\le\frac1{100}$. *Let $\mu$ be the law of $e^{ix(\omega)}$.* It has no atoms, and it is singular, because $x(\Omega)$ is covered for every $m$ by $2^{2m}$ intervals of total length at most $2d(2\lambda)^m(\lambda_0+\lambda_1)^m$. We identify $L^2(\mu)$ with $L^2(P)$; $U$ is the multiplication by $z_\omega=e^{ix(\omega)}$.

*Sizes.* $\kappa_{\ell+1}=\frac{\delta^2}2\kappa_\ell$ for odd $\ell$ and $\kappa_{\ell+1}\le\frac{\delta^4}8\kappa_\ell$ for even $\ell$. Hence for $j>\ell$
$$\kappa_j^{1/2}\le\delta^{j-\ell}\kappa_\ell^{1/2},\qquad\text{and}\quad\kappa_j^{1/2}\le\delta^{j-\ell+1}\kappa_\ell^{1/2}\ \text{ if }\ell\text{ is even or }j\ge\ell+2. \tag{7.1}$$
*The denominator.* Let $D(\omega,\omega')=2\sin\frac{x(\omega)-x(\omega')}2$. If $\ell(\omega,\omega')=\ell$ and $\sigma=\omega_\ell-\omega'_\ell\in\{\pm1\}$, we write $\frac1{D(\omega,\omega')}=\frac\sigma{\varrho_{\ell-1}}(1+e(\omega,\omega'))$. As $t=x(\omega)-x(\omega')$ satisfies $|t-\sigma\varrho_{\ell-1}|\le\frac{\delta^2}3\varrho_{\ell-1}$ and $\varrho_{\ell-1}\le\frac\delta2$, we have $|e|\le\delta^2$. The function $\varrho/(2\sin\frac t2)$ has on $\frac\varrho2\le|t|\le2\varrho$ first and second derivatives of the orders $\varrho^{-1}$, $\varrho^{-2}$, and the image under $x$ of a cell of level $i\ge\ell$ in $C_{\ell-1}(\omega)$ has the diameter $\le2\varrho_{\ell-1}\delta^{2(i-\ell+1)}$. So for $i,i'\ge\ell$, if $\bar\omega\in C_i(\omega)$, $\bar\omega'\in C_{i'}(\omega')$,
$$|e(\omega,\omega')-e(\bar\omega,\omega')|\le C\delta^{2(i-\ell+1)},\qquad|e(\omega,\omega')-e(\bar\omega,\omega')-e(\omega,\bar\omega')+e(\bar\omega,\bar\omega')|\le C\delta^{2(i-\ell+1)+2(i'-\ell+1)}. \tag{7.2}$$

**7.2. The kernel.** Let
$$a_0=\sum_{\ell\text{ even}}\kappa_\ell^{1/2}\theta_\ell,\qquad a_1=\sum_{\ell\text{ odd}}\kappa_\ell^{1/2}\theta_\ell .$$
The series converge uniformly. For a function $f$ on $\Omega$ we write $\Delta f=f(\omega)-f(\omega')$. We look for a bounded real function $g$ and consider
$$k(\omega,\omega')=(\Delta a_0)^2+2\,\Delta a_1\,\Delta g,\qquad\mathcal K(\omega,\omega')=\frac{k(\omega,\omega')}{D(\omega,\omega')}. \tag{7.3}$$
$k$ is symmetric, $\mathcal K$ is antisymmetric. With $s=a_0^2+2a_1g$
$$k(\omega,\omega')=s(\omega)+s(\omega')-2a_0(\omega)a_0(\omega')-2a_1(\omega)g(\omega')-2g(\omega)a_1(\omega'), \tag{7.4}$$
so $k$ has rank at most five. The function $g$ will be chosen such that "$\int\mathcal K(\omega,\omega')dP(\omega')=0$". For $\ell\ge1$ let
$$t_\ell^0(\omega)=\int_{\ell(\omega,\omega')=\ell}\frac{(\Delta a_0)^2}DdP(\omega'),\qquad t_\ell[g](\omega)=2\int_{\ell(\omega,\omega')=\ell}\frac{\Delta a_1\Delta g}DdP(\omega').$$
If $\ell(\omega,\omega')=\ell$, then both points belong to the same cell of level $\ell-1$; as $D$ is antisymmetric, $\mathbb E_{\ell-1}t_\ell^0=\mathbb E_{\ell-1}t_\ell[g]=0$. (7.5)

> **Proposition 7.1.** If $\delta$ is small enough, there is a function $g=\sum_{m\ge1}g_m$, $g_m=(g)_m$, with
> (i) $|g_m|\le\gamma_m$, where $\gamma_m=\kappa_m^{1/2}$ for odd $m$ and $\gamma_m=\kappa_{m-1}^{1/2}$ for even $m$; moreover $|g_m|\le C\delta\gamma_m$ for odd $m$;
> (ii) $\sum_{\ell\le m}(t_\ell^0+t_\ell[g])_m=0$ for all $m\ge1$;
> (iii) (locality) let $u,u'$ be words of even length, $s$ a word and $v=us$, $v'=u's$, $\kappa_v=2^{|v|}\varrho_v$. Then for all $\zeta,\zeta'\in\Omega$
> $$\bigl|\kappa_v^{-1/2}(g(v\zeta)-g(v\zeta'))-\kappa_{v'}^{-1/2}(g(v'\zeta)-g(v'\zeta'))\bigr|\le C_\delta\,\delta^{|s|/2}.$$

## 8. Proof of Proposition 7.1

**8.1. Spaces.** A bounded function $F$ of $\omega_1,\dots,\omega_m$ with $\mathbb E_{m-1}F=0$ changes its sign if $\omega_m$ is replaced by $1-\omega_m$. (8.1) Let $\mathcal G$ be the Banach space of the sequences $g=(g_m)_{m\ge1}$ of such functions with $\|g\|=\sup_{m,\omega}|g_m|/\gamma_m<\infty$; we identify $g$ with the function $\sum g_m$. Let $\mathcal F$ be the space of the sequences $f=(f_m)$ of such functions with $\|f\|=\sup|f_m|<\infty$. From (7.1), for $j>\ell$,
$$\kappa_\ell^{-1/2}\gamma_j\le p_{\ell j}:=\begin{cases}1,&\ell\text{ odd},\ j=\ell+1,\\\delta^{j-\ell}&\text{otherwise,}\end{cases}\qquad\kappa_\ell^{-1/2}\gamma_\ell\le p_{\ell\ell}:=\begin{cases}1,&\ell\text{ odd},\\2/\delta,&\ell\text{ even.}\end{cases} \tag{8.2}$$
(For $j\ge\ell+2$, or $j=\ell+1$ and $\ell$ even, $\gamma_j=\kappa_{j'}^{1/2}$ with an odd $j'\in\{j-1,j\}$, $j'>\ell$, and $j'\ge\ell+2$ if $\ell$ is odd.)

Let $(\mathsf Lg)_m=\sum_{\ell\le m}(t_\ell[g])_m$, $f_m^0=\sum_{\ell\le m}(t_\ell^0)_m$, and
$$(\mathsf L_0g)_m=2\kappa_m^{-1/2}g_m\ (m\text{ odd}),\qquad(\mathsf L_0g)_m=\kappa_{m-1}^{-1/2}g_m\ (m\text{ even}).$$
$\mathsf L_0:\mathcal G\to\mathcal F$ is invertible and $\|\mathsf L_0^{-1}\|\le1$. (ii) is the equation $\mathsf Lg=-f^0$.

**Lemma 8.1.** (a) Let $g\in\mathcal G$ have only one component $g_j$ different from zero, $|g_j|\le\gamma_j$. Then $|((\mathsf L-\mathsf L_0)g)_m|\le C\delta^{\max(1,|m-j|)}$ for all $m\ge1$. (b) If $g\in\mathcal G$, $\|g\|\le1$ and $\ell<m$, then $|(t_\ell[g])_m|\le C\delta^{m-\ell-1}$.

*Proof.* Fix $\ell\le j$ (for $\ell>j$, $\Delta g=0$ and $t_\ell[g]=0$). For given $\omega$ let $\langle\cdot\rangle$ be the mean over $\omega'\in\{\ell(\omega,\omega')=\ell\}$, a cell of measure $2^{-\ell}$; a prime denotes the value at $\omega'$. Let $\hat g=\kappa_\ell^{-1/2}g_j$, $\hat A=\kappa_\ell^{-1/2}\sum_{i>\ell}(a_1)_i$, $o_\ell=1$ for odd and $o_\ell=0$ for even $\ell$. Since $2\cdot2^{-\ell}/\varrho_{\ell-1}=\kappa_\ell^{-1}$ and $\Delta a_1=\kappa_\ell^{1/2}(\sigma o_\ell+\hat A-\hat A')$,
$$t_\ell[g]=\sigma\bigl\langle(\sigma o_\ell+\hat A-\hat A')(\hat g-\hat g')(1+e)\bigr\rangle,\qquad\sigma=2\theta_\ell(\omega). \tag{8.3}$$
By (7.1) the $i$th component of $\hat A$ is at most $\frac12\delta^{i-\ell+1}$, so
$$|\hat A|\le\delta^2,\qquad\operatorname{osc}_i\hat A\le2\delta^{i-\ell+2}\quad(i\ge\ell). \tag{8.4}$$
Let $\mathsf w(\omega)=\langle1+e\rangle$; by (7.2) $|\mathsf w-1|\le\delta^2$, $\operatorname{osc}_i\mathsf w\le C\delta^{2(i-\ell+1)}$. If $h$ is a function with $\mathbb E_{i-1}h=0$, $i>\ell$, $|h|\le q$, that depends on $\omega_1,\dots,\omega_i$, then $\langle h'\rangle=0$, and by (7.2)
$$|\langle h'e\rangle|\le Cq\,\delta^{2(i-\ell)},\qquad\operatorname{osc}_r\langle h'e\rangle\le Cq\,\delta^{2(i-\ell)+2(r-\ell+1)}\quad(r\ge\ell). \tag{8.5}$$
In particular $|\langle\hat A'e\rangle|\le C\delta^4$ and $\operatorname{osc}_r\langle\hat A'e\rangle\le C\delta^{4+2(r-\ell+1)}$. Let $p=p_{\ell j}$.

*Case $j=\ell$.* By (8.1) $\hat g'=-\hat g$, so $t_\ell[g]=2\sigma\hat g\{(\sigma o_\ell+\hat A)\mathsf w-\langle\hat A'e\rangle\}$. For $m=\ell$: $(t_\ell[g])_\ell=\mathbb E_\ell t_\ell[g]$ by (7.5), and as $\mathbb E_\ell\hat A=0$, it differs from $2o_\ell\hat g$ by at most $2p(o_\ell\delta^2+C\delta^4)\le C\delta^2$. The term $2o_\ell\hat g$ is $(\mathsf L_0g)_\ell$ for odd $\ell$. For $m>\ell$: $|(t_\ell[g])_m|\le2p\operatorname{osc}_{m-1}\{\dots\}\le Cp(o_\ell\delta^{2(m-\ell)}+\delta^{m-\ell+1})$, which is at most $C\delta^{m-\ell+1}$ for odd and at most $C\delta^{m-\ell}$ for even $\ell$.

*Case $j>\ell$.* Since $\langle\hat g'\rangle=\langle\hat A'\rangle=0$,
$$t_\ell[g]=o_\ell\hat g\mathsf w+\sigma\hat A\hat g\mathsf w-(o_\ell+\sigma\hat A)\langle\hat g'e\rangle-\sigma\hat g\langle\hat A'e\rangle+\sigma\langle\hat A'\hat g'(1+e)\rangle .$$
We estimate the $m$th component of each of the five terms, $m\ge\ell$. If $H$ is bounded and $m<j$, then $|(\hat gH)_m|\le2p\operatorname{osc}_{j-1}H$, because $\mathbb E_{j-1}(\hat g\,\mathbb E_{j-1}H)=0$; if $m>j$, then $(\hat gH)_m=\hat g(H)_m$ is at most $p\operatorname{osc}_{m-1}H$; if $m=j$, it is at most $2p\sup|H|$. The factor $\sigma$ depends on $\omega_\ell$ only.
(1) $o_\ell\hat g\mathsf w$: at $m=j$ it is $o_\ell\hat g$ with an error at most $Cp\delta^2$; for $m<j$ at most $Cp\delta^{2(j-\ell)}$; for $m>j$ at most $Cp\delta^{2(m-\ell)}$.
(2) $\sigma\hat A\hat g\mathsf w$: at most $Cp\delta^{j-\ell+1}$ for $m<j$, $Cp\delta^2$ for $m=j$, $Cp\delta^{m-\ell+1}$ for $m>j$, by (8.4).
(3) By (8.5): at most $Cp\delta^{2(j-\ell)+(m-\ell)}$.
(4) At most $Cp\delta^{4+2(j-\ell)}$, $Cp\delta^4$, $Cp\delta^{4+2(m-\ell)}$ in the three cases.
(5) $\hat g'$ has mean zero on the cells of level $j-1$, so the term is at most $p\operatorname{osc}_{j-1}(\hat A'(1+e))\le Cp\delta^{j-\ell+1}$, and for $m>\ell$ its $m$th component is, by (7.2), at most $Cp\delta^{j-\ell+1+2(m-\ell)}$.
So for $m\ne j$ the sum is at most $Cp\delta^{\max(j,m)-\ell+1}$, and for $m=j$ it is $o_\ell\hat g+O(p\delta^2)$. If $\ell=j-1$ is odd, $o_\ell\hat g=\kappa_{j-1}^{-1/2}g_j=(\mathsf L_0g)_j$; for odd $\ell\le j-2$, $|o_\ell\hat g|\le\delta^{j-\ell}$.

(b) follows by summation over $j\ge\ell$: the case $j=\ell$ gives at most $C\delta^{m-\ell}$, the $j$ with $\ell<j<m$ give at most $C\delta^{m-\ell+1}\sum_jp_{\ell j}$, $j=m$ gives at most $p_{\ell m}+C\delta^2p_{\ell m}\le2\delta^{m-\ell-1}$, and the $j>m$ give at most $C\sum_{j>m}\delta^{j-\ell+1}$. For (a) we add the estimates over $\ell\le\min(j,m)$: the terms with $\ell<j$ give at most $C\delta^{j-m+1}$ for $m<j$, $C\delta^2$ for $m=j$ (after subtraction of $\mathsf L_0g$), $C\delta^{m-j+2}$ for $m>j$; the term with $\ell=j$ gives at most $C\delta^{\max(1,m-j)}$, $m\ge j$. ∎

**8.2. The right-hand side.** *We have $|f_m^0-\theta_m\mathbf 1_{\{m\text{ even}\}}|\le C\delta^2$, and $|(t_\ell^0)_m|\le C\delta^{m-\ell+1}$ for $m>\ell$.* Indeed $t_\ell^0=\frac\sigma{2\kappa_\ell}\langle(\Delta a_0)^2(1+e)\rangle$. Let $\hat B=\kappa_\ell^{-1/2}\sum_{i>\ell}(a_0)_i$. For even $\ell$ only $i\ge\ell+2$ occur, so $|\hat B|\le\delta^2$, $\operatorname{osc}_i\hat B\le2\delta^{i-\ell+2}$ and $t^0_\ell=\frac\sigma2\langle(\sigma+\hat B-\hat B')^2(1+e)\rangle$; so $(t_\ell^0)_\ell=\mathbb E_\ell t_\ell^0=\theta_\ell+O(\delta^2)$, and for $m>\ell$ $|(t_\ell^0)_m|\le C(\operatorname{osc}_{m-1}\hat B+\delta^{2(m-\ell)})\le C\delta^{m-\ell+1}$. For odd $\ell$: $|\hat B|\le\delta$, $\operatorname{osc}_i\hat B\le2\delta^{i-\ell+1}$, $t_\ell^0=\frac\sigma2\langle(\hat B-\hat B')^2(1+e)\rangle=O(\delta^2)$, and for $m>\ell$ $|(t_\ell^0)_m|\le C(\delta\operatorname{osc}_{m-1}\hat B+\delta^{2+2(m-\ell)})\le C\delta^{m-\ell+1}$. Add over $\ell\le m$.

**8.3. Existence.** By Lemma 8.1 $\|\mathsf L-\mathsf L_0\|\le C\sum_j\delta^{\max(1,|m-j|)}\le C\delta$. So for small $\delta$ $\mathsf L$ is invertible, and $g=-\mathsf L^{-1}f^0$ satisfies (ii). Moreover $\mathsf L_0g=-f^0-(\mathsf L-\mathsf L_0)g$ gives
$$g_m=-\kappa_{m-1}^{1/2}\theta_m+O(\delta\gamma_m)\ (m\text{ even}),\qquad g_m=O(\delta\gamma_m)\ (m\text{ odd}), \tag{8.6}$$
hence (i) for small $\delta$.

**8.4. Locality.** For a word $u$ of even length let $\kappa_u=2^{|u|}\varrho_u$ and $g^u_m(\zeta)=\kappa_u^{-1/2}g_{|u|+m}(u\zeta)$, $m\ge1$. The numbers $\bar\kappa_m(\zeta)=\kappa_{|u|+m}(u\zeta)/\kappa_u$, $\bar\varrho_m(\zeta)=\varrho_{|u|+m}(u\zeta)/\varrho_u$, $\bar\gamma_m(\zeta)=\kappa_u^{-1/2}\gamma_{|u|+m}(u\zeta)$ and the differences $\kappa_u^{-1/2}(a_i(u\zeta)-a_i(u\zeta'))$ do not depend on $u$, because $|u|$ is even. Also $x(u\zeta)-x(u\zeta')=\varrho_u(\bar x(\zeta)-\bar x(\zeta'))$ with a function $\bar x$ that does not depend on $u$. Let $\bar e$ be defined by $\frac1{\bar x(\zeta)-\bar x(\zeta')}=\frac\sigma{\bar\varrho_{\ell-1}}(1+\bar e)$ for $\ell(\zeta,\zeta')=\ell$; it satisfies the estimates of 7.1. The function $\frac t{2\sin(t/2)}-1$ is smooth, even and of the order $t^2$. So $e(u\zeta,u\zeta')-\bar e(\zeta,\zeta')$ is at most $C\varrho_u^2\bar\varrho_{\ell-1}^2\le C\delta^{4(\ell-1)}$, and it satisfies (7.2) with this additional factor. Let $\bar{\mathsf L}$, $\bar f^0$ be defined as $\mathsf L$, $f^0$, but with $\bar\kappa$, $\bar e$ and $\kappa_u^{-1/2}\Delta a_i$ in place of $\kappa$, $e$, $\Delta a_i$; they do not depend on $u$, and Lemma 8.1 holds for $\bar{\mathsf L}$ with the same proof.

Consider (ii) with $|u|+m$ in place of $m$ at the point $u\zeta$. The terms with $\ell>|u|$ give $(\bar{\mathsf L}g^u)_m+\bar f^0_m+q_m$, where $q_m$ comes from $e-\bar e$; by the additional factor and the estimates in 8.1 and 8.2, $|q_m|\le C_\delta\sum_{\ell\le m}\delta^{4(\ell-1)}\delta^{m-\ell}\le C_\delta\delta^m$. The terms with $\ell\le|u|$ give $r_m$ with $|r_m|\le C\sum_{\ell\le|u|}\delta^{|u|+m-\ell-1}\le C_\delta\delta^m$ by Lemma 8.1 (b) and 8.2. So for two words $u,u'$ of even length $h=g^u-g^{u'}$ satisfies
$$\bar{\mathsf L}h=\rho,\qquad|\rho_m|\le C_\delta\delta^m\le C_\delta\delta^{m/2} .$$
Let $\epsilon>0$, $R_m=\delta^{m/2}+\epsilon$ and $M=\sup_m|h_m|/(\bar\gamma_mR_m)$, which is finite. Since $R_j\le\delta^{-|m-j|/2}R_m$ and $\sum_j\delta^{\max(1,|m-j|)-|m-j|/2}\le C\delta^{1/2}$, Lemma 8.1 (a) gives $|h_m|/\bar\gamma_m\le|\rho_m|+CM\sum_j\delta^{\max(1,|m-j|)}R_j\le(C_\delta+C\delta^{1/2}M)R_m$. So $M\le2C_\delta$ for small $\delta$, and with $\epsilon\to0$ we get $|g_m^u-g_m^{u'}|\le2C_\delta\delta^{m/2}\bar\gamma_m$.
If $v=us$, then $\kappa_v^{-1/2}(g(v\zeta)-g(v\zeta'))=(\kappa_u/\kappa_v)^{1/2}\sum_{m>|s|}(g^u_m(s\zeta)-g^u_m(s\zeta'))$; here $\kappa_u/\kappa_v$ depends only on $s$, and $(\kappa_u/\kappa_v)^{1/2}\sum_{m>|s|}\bar\gamma_m(s\,\cdot)\le C_\delta$ by (8.2). This gives (iii). ∎

## 9. Boundedness

**Lemma 9.1.** Let $\mathcal K$ be a real function on $\{\omega\ne\omega'\}$, $\mathcal K(\omega,\omega')=-\mathcal K(\omega',\omega)$, and let $A\ge1$, $0<\delta\le\frac12$ be such that, with $\ell=\ell(\omega,\omega')$,
$$|\mathcal K(\omega,\omega')|\le A2^\ell,\qquad|\mathcal K(\omega,\omega')-\mathcal K(\bar\omega,\omega')|\le A2^\ell\delta^{m-\ell}\ \text{ if }m\ge\ell,\ \bar\omega\in C_m(\omega). \tag{9.1}$$
Let $X_n$ be the integral operator with the bounded kernel $\mathcal K\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$ and $s_n=X_n\mathbf 1$. If $(s_n)_m=0$ for $1\le m\le n$, then $\|X_n\|\le CA$, and $X_n$ converges in the weak operator topology.

*Proof.* $X_n^{\mathsf t}=-X_n$, $\mathbb E_0s_n=0$. For $m>n$, by (9.1),
$$|(s_n)_m|\le\operatorname{osc}_{m-1}s_n\le\sum_{\ell\le n}2^{-\ell}A2^\ell\delta^{m-1-\ell}\le2A\delta^{m-1-n}. \tag{9.2}$$
Let $f,h\in L^2(P)$ be real, $f_l=(f)_l$, $h_m=(h)_m$, $f_0=\mathbb E_0f$. *Let $0\le l<m$.* For $\omega$ in a cell $C'$ of level $m-1$, $f_l$ has a constant value $f_l(C')$ on $C_l(\omega)\supset C'$ (for $l=0$ on $\Omega$), so
$$(X_nf_l)(\omega)=\int_{\ell(\omega,\omega')\le\min(l,n)}\mathcal K(\omega,\omega')\,(f_l(\omega')-f_l(C'))\,dP(\omega')+f_l(C')s_n(\omega).$$
$h_m$ has mean zero on $C'$. By (9.1) the oscillation of the first term on $C'$ is at most $A\sum_{i\le l}\delta^{m-1-i}2^i\int_{\ell(\omega,\omega')=i}(|f_l(\omega')|+|f_l(C')|)dP(\omega')\le2A\sum_{i\le l}\delta^{m-1-i}(\mathbb E_{i-1}|f_l|+|f_l|)(\omega)$. So its contribution to $(X_nf_l,h_m)$ is at most $CA\delta^{m-1-l}\|f_l\|\|h_m\|$. The second terms give together $\sum_{l<m}(f_ls_n,h_m)=((\mathbb E_{m-1}f)\,(s_n)_m,h_m)$, which is $0$ for $m\le n$ and at most $2A\delta^{m-1-n}\|f\|\|h_m\|$ for $m>n$. *For $l>m$* use $(X_nf_l,h_m)=-(X_nh_m,f_l)$. *Let $l=m\ge1$.* The pairs with $\ell(\omega,\omega')>m$ contribute $0$: $f_m(\omega')h_m(\omega)$ is constant on $C''\times C''$ for each cell $C''$ of level $m$, and $\mathcal K$ is antisymmetric. The pairs with $\ell(\omega,\omega')=m$ contribute at most $A2^m\iint_{\ell=m}|f_m(\omega')||h_m(\omega)|\le2A\|f_m\|\|h_m\|$, since $2^m\int_{\ell(\omega,\omega')=m}|f_m(\omega')|dP(\omega')\le2\mathbb E_{m-1}|f_m|$. The pairs with $\ell(\omega,\omega')=i<m$ contribute, since $h_m$ has mean zero on the cells of level $m-1$, at most $2A\delta^{m-1-i}\|f_m\|\|h_m\|$. Altogether
$$|(X_nf,h)|\le CA\sum_{l,m}\delta^{(|l-m|-1)_+}\|f_l\|\|h_m\|+4A\sum_{m>n}\delta^{m-1-n}\|f\|\|h_m\|\le CA\|f\|\|h\| .$$
(The operator is real, so this gives the norm on the complex space.) Let $f,h$ depend on the first $j$ digits. For $n\ge j$ the pairs with $j<\ell(\omega,\omega')\le n$ contribute $0$ to $(X_nf,h)$, by antisymmetry. So $(X_nf,h)$ does not depend on $n\ge j$. As such functions are dense, $X_n$ converges weakly. ∎

**9.2. The operator $X$.** Take $g$ from Proposition 7.1, and $\mathcal K$ from (7.3). Let $\ell(\omega,\omega')=\ell$. By (7.1) and (8.2): $|\Delta a_0|\le2\kappa_\ell^{1/2}$; $|\Delta a_1|\le2\kappa_\ell^{1/2}$ for odd and $\le2\delta^2\kappa_\ell^{1/2}$ for even $\ell$; $|\Delta g|\le5\kappa_\ell^{1/2}$ for odd and $\le5\delta^{-1}\kappa_\ell^{1/2}$ for even $\ell$. If $m\ge\ell$, then $\operatorname{osc}_ma_0,\operatorname{osc}_ma_1\le C\delta^{m-\ell+1}\kappa_\ell^{1/2}$ and $\operatorname{osc}_mg\le2\sum_{j>m}\gamma_j\le C\delta^{m-\ell}\kappa_\ell^{1/2}$ on $C_{\ell}(\omega)$ and $C_\ell(\omega')$. So $|k|\le C\kappa_\ell$ and $|k(\omega,\omega')-k(\bar\omega,\omega')|\le C\kappa_\ell\delta^{m-\ell}$. Since $|D|\ge\frac12\varrho_{\ell-1}$ and $\kappa_\ell/\varrho_{\ell-1}=2^{\ell-1}$, (9.1) follows with an absolute constant $A$; for $1/D$ use (7.2). Moreover $s_n=\sum_{\ell\le n}(t_\ell^0+t_\ell[g])$, and by (7.5) and Proposition 7.1 (ii), $(s_n)_m=\sum_{\ell\le m}(t_\ell^0+t_\ell[g])_m=0$ for $m\le n$. So Lemma 9.1 gives a bounded operator $X=\lim X_n$ (weak limit) on $L^2(\mu)$ with $X^{\mathsf t}=-X$.

*The commutator.* As $z_{\omega'}-z_\omega=-ie^{i(x(\omega)+x(\omega'))/2}D(\omega,\omega')$, $X_nU-UX_n$ is the integral operator with the kernel $-ie^{i(x(\omega)+x(\omega'))/2}k(\omega,\omega')\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$. These kernels are uniformly bounded and converge almost everywhere. So
$$XU-UX=K,\quad K\text{ the integral operator with the kernel }-ie^{i(x(\omega)+x(\omega'))/2}k(\omega,\omega'), \tag{9.3}$$
and $\operatorname{rank}K\le5$ by (7.4).

## 10. The averages; end of the proof of Theorem B

**10.1. The kernel of $D_N(X)$.** From $U^{j+1}XU^{-j-1}-U^jXU^{-j}=-U^jKU^{-j-1}$ we get $D_N(X)=-\frac1N\sum_{n=1}^N\sum_{j=-n}^{n-1}U^jKU^{-j-1}$, so $D_N(X)$ is an integral operator with a bounded kernel, and by the computation in Section 3 this kernel is $i\,k(\omega,\omega')\,G_N(x(\omega)-x(\omega'))$ for $\omega\ne\omega'$.

**10.2. Claim.** There is a number $c>0$ such that for every function $\varphi$ of finitely many digits
$$I_N(\varphi):=\iint k(\omega,\omega')G_N(x(\omega)-x(\omega'))\varphi(\omega)\,dPdP\longrightarrow c\int\varphi\,dP\qquad(N\to\infty). \tag{10.1}$$

*Size of the levels.* $|G_N(t)|\le C\min(N,\frac1{Nt^2})$. So the pairs with $\ell(\omega,\omega')=\ell$ contribute to $\int k\,G_N\,dP(\omega')$ at most $C\kappa_\ell2^{-\ell}\min(N,N^{-1}\varrho_{\ell-1}^{-2})\le C\min(N\varrho_{\ell-1},\frac1{N\varrho_{\ell-1}})$. (10.2) For every $\omega$ the sum over $\ell$ is at most $C$, since $\varrho_\ell\le\delta^2\varrho_{\ell-1}$, and the sum over $\ell\le m_0$ tends to $0$ as $N\to\infty$, for every $m_0$.

*A simpler kernel.* Let $\Gamma(u,\tau)=\frac{4\sin^2(u\tau/2)}{u\tau^2}$, $u>0$. For $|t|\le1$ we have $|G_N(t)-\frac{4\sin^2(Nt/2)}{Nt^2}|\le C\min(1,\frac1{N|t|})+\frac CN$, because $\sin\frac{(N+1)t}2=\sin\frac{Nt}2\cos\frac t2+\cos\frac{Nt}2\sin\frac t2$ and $\frac{\cos h}{\sin^2h}-\frac1{h^2}$ is bounded. If we replace $G_N(t)$ by $\frac{4\sin^2(Nt/2)}{Nt^2}$, the change of the contribution of the level $\ell$ is at most $C\varrho_{\ell-1}\min(1,\frac1{N\varrho_{\ell-1}})+\frac CN\varrho_{\ell-1}$, and the sum over $\ell$ is at most $C\frac{\log(N+1)}N$. For $t=\varrho_v\tau$ and $u=N\varrho_v$ we have $\varrho_v\frac{4\sin^2(Nt/2)}{Nt^2}=\Gamma(u,\tau)$.

*One cell.* Let $|v|=\ell-1$. For independent uniformly distributed $\zeta,\zeta'\in\Omega$ let $\mathbb E'$ be the mean and
$$k^v(\zeta,\zeta')=\kappa_v^{-1}k(v\zeta,v\zeta'),\quad\tau_v(\zeta,\zeta')=\varrho_v^{-1}(x(v\zeta)-x(v\zeta')),\quad\Psi_v(u)=\mathbb E'\bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}k^v\,\Gamma(u,\tau_v)\bigr].$$
$\tau_v$ depends only on $\zeta,\zeta'$ and the parity of $|v|$, and $|\tau_v|\in[1-\delta^2,1+\delta^2]$ if $\zeta_1\ne\zeta'_1$. Since $\kappa_v2^{-|v|}=\varrho_v$, we get for $\varphi$ depending on the first $m_0$ digits
$$I_N(\varphi)=\sum_{\ell>m_1}\mathbb E\bigl[\varphi(\omega)\,\Psi_{\omega_1\dots\omega_{\ell-1}}(N\varrho_{\ell-1}(\omega))\bigr]+o(1)\qquad(N\to\infty)\quad\text{for every }m_1\ge m_0. \tag{10.3}$$
By 9.2 and $|\Gamma(u,\tau)|\le C\min(u,\frac1u)$ we have $|\Psi_v(u)|\le C\min(u,\frac1u)$.

*Finite range.* Let $L$ be an even number. Every word $v$ with $|v|\ge L$ has the form $v=us$ with $|u|$ even and $|s|\in\{L,L+1\}$. Let $\Psi^s=\Psi_v$ for $v=s$ (that is, $u$ is empty). The functions $\kappa_v^{-1/2}\Delta a_i$ depend only on $\zeta,\zeta'$ and the parity of $|v|$. So Proposition 7.1 (iii) gives, for $v=us$ as above,
$$|\Psi_v(r)-\Psi^s(r)|\le C_\delta\delta^{L/2}\min(r,\tfrac1r)\qquad(r>0).$$
For $\ell-1\in\{2i,2i+1\}$ the word $u$ consists of the first $2(i-\frac L2)$ digits. Let $\xi_r=\log\frac1{\lambda\lambda_{\omega_{2r}}}$ and $S_i=\xi_1+\dots+\xi_i$. Then $\varrho_{2i}=de^{-S_i}$ and $\varrho_{2i+1}=\lambda de^{-S_i}$. The $\xi_r$ are independent and take the two values $\log\frac1{\lambda\lambda_0}$, $\log\frac1{\lambda\lambda_1}$ with probability $\frac12$; by the choice of $\lambda_0,\lambda_1$ their distribution is not arithmetic. Put $q=i-\frac L2$ and take the mean over the digits with numbers larger than $2q$: with a continuous function $\Phi_L$ on $\mathbb R$, $|\Phi_L(y)|\le C_{\delta,L}e^{-|y|}$,
$$I_N(\varphi)=\sum_{q\ge q_1}\mathbb E\bigl[\varphi(\omega)\,\Phi_L(\log N-S_q)\bigr]+O(C_\delta\delta^{L/2}\sup|\varphi|)+o(1).$$
We take $q_1\ge m_0$ and condition on the first $2q_1$ digits. $\Phi_L$ is directly Riemann integrable, so by the renewal theorem (Feller, An Introduction to Probability Theory and Its Applications, Vol. II, 2nd ed., Section XI.1: for a non-arithmetic distribution on $(0,\infty)$ with finite mean and directly Riemann integrable $\Phi$, $\sum_{q\ge0}\mathbb E\Phi(y-S_q)\to\frac1{\mathbb E\xi}\int\Phi$ as $y\to\infty$)
$$\limsup_{N\to\infty}\Bigl|I_N(\varphi)-c_L\int\varphi\,dP\Bigr|\le C_\delta\delta^{L/2}\sup|\varphi|,\qquad c_L=\frac1{\mathbb E\xi_1}\int_{\mathbb R}\Phi_L(y)\,dy .$$
With $\varphi=1$ we see that $(c_L)$ is a Cauchy sequence as $L\to\infty$. Let $c$ be its limit. This proves (10.1), and it remains to show $c>0$.

*The value of $c$.* By the definition of $\Phi_L$, $\int\Phi_L\,dy$ is the mean, over uniformly distributed $s$ with $|s|=L$ and over uniformly distributed $s$ with $|s|=L+1$, of $\int_0^\infty\Psi^s(u)\frac{du}u$, the two means being added. For $\tau\ne0$, $\int_0^\infty\Gamma(u,\tau)\frac{du}u=\int_0^\infty\frac{4\sin^2(u\tau/2)}{u^2\tau^2}du=\frac\pi{|\tau|}$. So for every $v$, $\int_0^\infty\Psi_v(u)\frac{du}u=\pi\,\mathbb E'\bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}k^v/|\tau_v|\bigr]$. *Let $\ell=|v|+1$ be even.* Then $\kappa_\ell^{-1/2}\Delta a_0=\sigma+O(\delta^2)$ and $\kappa_\ell^{-1}\Delta a_1\Delta g=O(\delta)$ by 9.2, so $k^v=1+O(\delta)$ and the mean is $\frac12+O(\delta)$. *Let $\ell$ be odd.* Then $\kappa_\ell^{-1}(\Delta a_0)^2=O(\delta^2)$ and $\kappa_\ell^{-1/2}\Delta a_1=\sigma+O(\delta^2)$; $\Delta g=2g_\ell(\omega)+\sum_{j>\ell}\Delta g_j$ with $|g_\ell|\le C\delta\kappa_\ell^{1/2}$ by Proposition 7.1 (i), and $\sigma\sum_{j>\ell}\Delta g_j$ has mean zero for given $\zeta_1,\zeta_1'$; as $|\tau_v|=1+O(\delta^2)$ and $|\Delta g|\le5\kappa_\ell^{1/2}$, the mean of $k^v/|\tau_v|$ is $O(\delta)$. So
$$c=\frac\pi{\mathbb E\xi_1}\Bigl(\frac12+O(\delta)\Bigr)>0\qquad\text{for small }\delta . \tag{10.4}$$

**10.3. Conclusion.** Let $f,h$ be functions of the first $m_0$ digits. If $\ell(\omega,\omega')>m_0$, then $f(\omega')\overline{h(\omega)}=f(\omega)\overline{h(\omega)}$, and the pairs with $\ell(\omega,\omega')\le m_0$ do not matter in the limit by (10.2). So $(D_N(X)f,h)=i\iint kG_Nf(\omega')\overline{h(\omega)}\,dPdP\to ic\,(f,h)$. Since $\|D_N(X)\|\le2\|X\|$, *$D_N(X)\to ic\,I$ weakly.*

Let $N_\nu\to\infty$ be a sequence for which $W^-_{N_\nu}(X)$ converges weakly, to $Y$. Since $\|UW_N^-(X)U^{-1}-W_N^-(X)\|\le\frac2N\|X\|$, $Y$ commutes with $U$; so $Y$ is a multiplication operator and $Y^{\mathsf t}=Y$. From $(U^nXU^{-n})^{\mathsf t}=U^{-n}X^{\mathsf t}U^n=-U^{-n}XU^n$ we get $W_N^+(X)=-W_N^-(X)^{\mathsf t}$. So $W_{N_\nu}^+(X)\to-Y$, $D_{N_\nu}(X)\to2Y$ and $Y=\frac{ic}2I$. Every sequence has a subsequence of this kind. Hence
$$W_N^-(X)\to\frac{ic}2I,\qquad W_N^+(X)\to-\frac{ic}2I\qquad\text{weakly}. \tag{10.5}$$
For $X'=\frac12I+\frac1{ic}X$ we get $W_N^-(X')\to I$ and $W_N^+(X')\to0$, and $X'$ has a commutator of the same rank. This proves Theorem B for some rank $q\le5$; $q\ge3$ by Bessonov's theorem. For $r>q$ add a Hilbert–Schmidt operator as in Remark 6.2; by (3.3), which holds for $W_N^\pm$ as well, the limits do not change. ∎
## 11. Corollaries, examples, and the case of rank two

**11.1. Theorem A, the cycle.** (c) ⟹ (d) is Lemma 4.1; the proof of (c) ⟹ (a) in Section 4 uses only the conclusion of Lemma 4.1, so it proves (d) ⟹ (a); (a) ⟹ (b) is trivial; (b) ⟹ (c) is proved in Sections 5 and 6. ∎

**11.2. Proof of Corollary A′.** We may assume that $\mathcal H_i$ is a reducing subspace of the multiplication by $z$ on $L^2(\mu_i;\ell^2)$ and extend $X$ by zero. Let $\mu_1'$, $\mu_2'$ be the restrictions of $\mu_1$, $\mu_2$ to the complement of the set in the definition of $\mu_{12}$. Then $\mu_1',\mu_2',\mu_{12}$ are mutually singular, and $\mu_i$ is equivalent to $\mu_i'+\mu_{12}$. The multiplication with the square root of a density is a unitary map that commutes with the multiplication by $z$. So it is enough to consider matrix entries, that is, bounded operators $X:L^2(\nu_1)\to L^2(\nu_2)$ with $\nu_1\in\{\mu_1',\mu_{12}\}$, $\nu_2\in\{\mu_2',\mu_{12}\}$. If $\nu_1\perp\nu_2$, every weak limit point $Y$ of the averages of $U_2^{\pm n}XU_1^{\mp n}$ satisfies $YU_1=U_2Y$, hence $Y=0$, so the averages tend to $0$. If $\nu_1=\nu_2=\mu_{12}$, use Theorem A. Conversely, if $\mu_{12}\ne0$ does not satisfy (c), then $L^2(\mu_{12})$ is unitarily equivalent to reducing subspaces of $U_1$ and of $U_2$, and Theorem A (b) ⟹ (c) gives an operator between these subspaces; extend it by zero. ∎

**11.3. Proof of Corollary A″.** (i) *Clusters.* Let $\varepsilon\in(0,1)$, $c\ge1$, and let $q\ge3$ be an integer with $2^{-q}\cdot4\pi\le\varepsilon$, $2^{q}\ge c$. For large $N$ let $2^n\le N<2^{n+1}$. The probability that $\xi_j\ne0$ for some $j$ with $n-q<j\le n+q$ is at most $\sum_{n-q<j\le n+q}\eta_j$, which tends to $0$. If all these $\xi_j$ vanish, the point $2\pi\sum\xi_j2^{-j}$ belongs to one of the closed intervals of length $2\pi2^{-n-q}\le\varepsilon/N$ whose left end points are the numbers $2\pi m2^{-(n-q)}$, $m\in\mathbb Z$. The mutual distances of these intervals are at least $2\pi2^{-(n-q)}-2\pi2^{-n-q}\ge\pi2^{q-n}\ge c/N$. So (d) holds. The measure has no atoms, since $\sup_{\omega}\prod_jP(\xi_j=\omega_j)=\prod(1-\eta_j)=0$ and a point has at most two binary expansions; it is singular, because by Theorem A measures with an absolutely continuous part do not satisfy (d) (or by Kakutani's theorem).
(ii) Let $R_r(x)=\mu(B(x,2r))/\mu(B(x,r))$ for $x\in\operatorname{supp}\mu$, $0<r\le1$. *For $t\ge1$, $\mu\{R_r>t\}\le\frac{11}t\mu(\mathbb T)$.* Let $\mathcal D_r$ be the partition of $\mathbb T$ into half-open arcs of length $\frac{2\pi}{M}$, $M=\lceil4\pi/r\rceil$; their length is between $\frac25r$ and $\frac12r$. If $x\in I\in\mathcal D_r$, then $I\subset B(x,r)$ and $B(x,2r)\subset I^*$, the union of $I$ and the $5$ neighbouring arcs on each side. If $R_r(x)>t$, then $\mu(I)\le\mu(B(x,r))<\frac1t\mu(I^*)$. So $\mu\{R_r>t\}\le\sum_{\mu(I)<\mu(I^*)/t}\mu(I)\le\frac1t\sum_I\mu(I^*)\le\frac{11}t\mu(\mathbb T)$. Hence $\int\log R_r\,d\mu=\int_0^\infty\mu\{\log R_r>s\}ds$ with $\mu\{\log R_r>s\}\le11e^{-s}\mu(\mathbb T)$, and by (c) the integrand tends to $0$ for every $s>0$; so $\int\log R_r\,d\mu\to0$ as $r\to0$. For $r=2^{-n}$, $\log\frac{\mu(B(x,1))}{\mu(B(x,2^{-n}))}=\sum_{i=1}^{n}\log R_{2^{-i}}(x)$; integrate, divide by $n$. ($\int\log\frac1{\mu(B(x,1))}d\mu$ is finite, since $\mu(B(x,1))$ is bounded from below on $\operatorname{supp}\mu$.) If the $\liminf$ in the corollary is larger than $a>0$ on a set of positive measure, then by Fatou's lemma $\liminf\frac1n\int\log\frac1{\mu(B(x,2^{-n}))}d\mu>0$ (the functions are bounded from below by $-\frac1n\log^+\mu(\mathbb T)$), so (c) fails; now use Theorem A. ∎

**11.4. Rank two, the model case.** Let $\mu$ be singular without atoms, $X$ bounded on $L^2(\mu)$ and $XU-UX$ the integral operator with the kernel $k(x,y)=v_1(x)u_1(y)-v_2(x)u_2(y)$, $u_i,v_i\in L^2(\mu)$ different from $0$ almost everywhere. By a theorem of Kapustin (2010, Theorem 6.1) $u_1v_1=u_2v_2$ almost everywhere. Let $\gamma=u_1/v_2=u_2/v_1$. Then $\gamma(x)k(x,y)=u_2(x)u_1(y)-u_1(x)u_2(y)$ is antisymmetric. Let $E$ be a set on which $u_i,v_i,\gamma$ are bounded, and $\varphi,\psi\in C^1(\mathbb T)$. For $f(y)=e^{iy/2}\varphi(y)\mathbf 1_E(y)$ and $\overline{h(x)}=e^{ix/2}\gamma(x)\psi(x)\mathbf 1_E(x)$ the formula of Section 3 gives, since $G_N$ is even,
$$(D_N(X)f,h)=-\frac12\iint_{E\times E}\gamma(x)k(x,y)\,G_N(x-y)\bigl(\varphi(y)\psi(x)-\varphi(x)\psi(y)\bigr)d\mu d\mu .$$
The integrand is at most $C_E\,|x-y||G_N(x-y)|\le C_E$ and tends to $0$ for $x\ne y$. So $(D_N(X)f,h)\to0$, and such $f$, $h$ span dense subspaces. (The formula for the kernel of $D_N(X)$ depends only on the commutator, see 10.1.) The general case of two singular unitary operators and rank at most two is Theorem 1 of Bessonov. This shows where rank three is different: there $k$ is not antisymmetric up to a multiplier.

## 12. Match with the sheet, and what stays open

*The verbatim question* is "what can be said about $Z$ if it almost intertwines two singular unitary operators?". The sheet lists three precise open items after the earlier passes.

* **(a)** "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?" — Answered in the negative, with a necessary and sufficient condition on the spectral measure, if "rank three" is replaced by "finite rank". For the operators that satisfy (c) there is no such $X$ of any rank, not even without a condition on the commutator. For the others there is one of rank at most five.
* **(b)** "Can both averaged wave operators exist and be different?" — Yes.
* **(c)** testing conditions for $r\ge2$: not touched.

*What stays open.* The smallest rank: does every measure that violates (c) admit an example of rank three (or four)? In the construction of Theorem A for an arbitrary measure the masses of neighbouring intervals are not comparable, and this forces the supports of $a$ and $b$ on one scale to be disjoint; then two correcting pairs are needed. Is there an example of rank three or four in Theorem B?

*Consequences for the text of the sheet.* Together with the earlier results: for singular $U$ on $L^2(\mu)$ the three possibilities "the averages of the past and of the future are asymptotically equal", "exactly one of them converges", "both converge, to different limits" all occur for commutators of finite rank, and the first one is forced for all $X$ exactly by (c).

## 13. Literature

*Read:* R. V. Bessonov, arXiv:1106.5203 (complete); R. Bessonov, V. Kapustin, arXiv:1504.03820 (introduction, theorem, lemma); the review of V. V. Kapustin, Funct. Anal. Appl. 46 (2012), 100–109 (for every unitary operator with a nontrivial singular continuous part there is a unitary perturbation of rank two for which the Abel means have no weak limit). This theorem does not contradict Theorem A: it concerns the convergence of one average, not the difference. C. Liaw, E. Saksman, S. Treil, arXiv:2608.22563 (abstract, introduction: mutual singularity for general perturbations; nothing on wave operators).
*Searched, 22 December 2026:* arXiv listings: "averaged wave operators" (1: Bessonov), "wave operators" with "singular spectrum" (2, unrelated), authors Kapustin (0 since 2020), Poltoratski, A. B. Aleksandrov, Bessonov, Frymark (0), Liaw, Treil since 2024; zbMATH: Kapustin since 2016 (nothing on this subject after 2016); DataCite (Zenodo, arXiv, other repositories): six queries, no hit; two web searches. No text on Kapustin's conjecture after Bessonov–Kapustin was found.

| Claim | Verdict |
|---|---|
| Theorem A, Corollaries A′, A″ | NEW AS FAR AS WE CAN TELL |
| Theorem B | NEW AS FAR AS WE CAN TELL |
| rank $\le2$ | KNOWN: Bessonov 2012, Theorem 1 |

*Credits for the tools.* The question and the averages: Kapustin, Bessonov. Hilbert's inequality for separated points: Montgomery and Vaughan. Almost orthogonality: Cotlar, Knapp and Stein. The use of a large field of the preceding scale to cancel $T1$ is new here as far as we know; the sparse sequence of scales was used in the earlier passes (`targets/singular-almost-intertwiners/`). The proof of Lemma 9.1 is the standard proof of the $T1$ theorem in the simplest case $T1=0$, $T^{\mathsf t}=-T$. The renewal theorem is used as for self-similar sets with incommensurable ratios (Lalley).

## 14. The steps an auditor should attack hardest

1. Lemma 5.1: that a failure of (c) gives intervals that split with a fixed constant (the claim about arcs $I$ with $|I|\le3s_j/q$), and the removal of the light arcs.
2. Lemma 5.2: the normalization $|u_J|,|v_J|\le(s/\mu(J))^{1/2}$ makes the norm independent of the masses.
3. Lemma 5.3 (F4): the choice of the signs; the good set is taken in $B_J$, where $\alpha_j=\beta_j=0$.
4. Lemma 6.1 (b): the order of the limits (first $j\to\infty$, then $i\to\infty$); $Tf+Sf=h(f-\Lambda f)+\varrho$.
5. Section 6.3: the expansion of the kernel (6.5), in particular that $b_{(t)}\cdot a_{(t)}=0$ and that the same stage gives exactly $S_m$ and $S_m'$.
6. Lemma 8.1: the five terms, in particular (2) for even $\ell$, where $\hat g$ can be as large as $2/\delta$ (only in the case $j=\ell$).
7. Section 8.4: the terms with $\ell\le|u|$, and that words of even length are compared.
8. Section 10.2: the renewal theorem (the distribution of $\xi_r$ is not arithmetic), and the sign of $c$: the odd levels contribute only $O(\delta)$.
