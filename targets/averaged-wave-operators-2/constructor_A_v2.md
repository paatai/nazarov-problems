Curated by Paata Ivanisvili

# N013: averaged wave operators on the singular spectrum; for which measures does Kapustin's conjecture hold, and can the past and the future differ?

Problem: N013 (Nazarov–Volberg 2002, §7, item 1), items (a) and (b) of the list "Open" on the sheet. Role: constructor A. 22 December 2026. This is the final self-contained version. It replaces `constructor_A.md` (05:55 PT; the same theorems with rank at most five) and contains the proofs of `supplement_A3.md` and `supplement_B3.md`, so that only this file has to be audited.

**Status: PROVED (constructor's claim; not yet audited).** Two of the three open items of the sheet are settled, both with the optimal rank three.

1. *Item (a): "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?"* (that is, $\operatorname{rank}(XU-UX)=3$, and the averages of the past and of the future are not asymptotically equal). **No**, and Theorem A gives an exact criterion: for singular $U=$ multiplication by $z$ on $L^2(\mu)$ there is such an $X$ if and only if it is *not* true that $\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$. If this is true, the averages are asymptotically equal for *every* bounded $X$, whatever the commutator is.
2. *Item (b): "Can both averaged wave operators exist and be different?"* **Yes**, for every rank $r\ge3$ of the commutator (Theorem B): the averages of the past can converge weakly to $I$ and those of the future to $0$, just as for the Riesz projection and Lebesgue measure.

*Ranks one and two:* settled in the literature. For $\operatorname{rank}(XU_1-U_2X)\le2$ and singular $U_1,U_2$ the difference of the averages tends weakly to zero (Bessonov 2012, Theorem 1). So there is no counterexample of rank two, and three is optimal in Theorems A and B. *Not touched:* item (c) of the sheet (testing conditions for commutators of rank $\ge2$).

## 1. Claims (self-contained)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$ with the distance $|x-y|\le\pi$; $B(x,r)=\{y:|x-y|<r\}$. For a finite Borel measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z=e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n}\ (\text{past}),\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n\ (\text{future}),\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$

> **Theorem A.** For a finite Borel measure $\mu\ne0$ on $\mathbb T$ the following are equivalent.
> (a) $D_N(X)\to0$ in the weak operator topology for every bounded operator $X$ on $L^2(\mu)$.
> (b) $D_N(X)\to0$ in the weak operator topology for every bounded $X$ with $\operatorname{rank}(XU-UX)\le3$.
> (c) For every $\varepsilon>0$, $\mu\{x\in\operatorname{supp}\mu:\ \mu(B(x,2r))>(1+\varepsilon)\,\mu(B(x,r))\}\to0$ as $r\to0$.
> (d) For all $\varepsilon\in(0,1)$, $c\ge1$ and all $N\ge N_0(\varepsilon,c)$ there are finitely many compact sets $I_1,\dots,I_m$ of diameters at most $\varepsilon/N$ and with mutual distances at least $c/N$ such that $\mu(\mathbb T\setminus\bigcup I_j)\le\varepsilon$.
> If $\mu$ is singular, has no atoms and does not satisfy (c), then for every integer $r\ge3$ there is a bounded $X$ with $\operatorname{rank}(XU-UX)=r$ for which $D_N(X)$ does not tend weakly to $0$; for $r\le2$ there is none (Bessonov).

> **Corollary A′.** Let $U_1,U_2$ be unitary operators on separable Hilbert spaces $\mathcal H_1,\mathcal H_2$ with scalar spectral measures $\mu_1,\mu_2$ (of maximal type), and let $\mu_{12}$ be the restriction of $\mu_1+\mu_2$ to the set where both densities $d\mu_i/d(\mu_1+\mu_2)$ are positive. The averages of $U_2^nXU_1^{-n}-U_2^{-n}XU_1^n$ over $1\le n\le N$ tend weakly to $0$ for every bounded $X:\mathcal H_1\to\mathcal H_2$ if and only if they do so for every $X$ with $\operatorname{rank}(XU_1-U_2X)\le3$, if and only if $\mu_{12}=0$ or $\mu_{12}$ satisfies (c).

> **Corollary A″.** (i) Let $\xi_1,\xi_2,\dots$ be independent, $P(\xi_j=1)=\eta_j=1-P(\xi_j=0)$, $0<\eta_j\le\frac12$, $\eta_j\to0$, $\sum\eta_j=\infty$. The law of $2\pi\sum_j\xi_j2^{-j}$ is a singular measure without atoms that satisfies (c). So $D_N(X)\to0$ weakly for every bounded $X$ on $L^2$ of this measure. (ii) If $\mu$ satisfies (c), then $\int\log\frac1{\mu(B(x,r))}d\mu(x)=o(\log\frac1r)$ as $r\to0$. So if a singular measure $\mu$ satisfies $\liminf_{r\to0}\frac{\log\mu(B(x,r))}{\log r}>0$ on a set of positive $\mu$-measure, there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)\le3$ for which $D_N(X)$ does not tend weakly to $0$.

> **Theorem B.** There is a singular probability measure $\mu$ on $\mathbb T$ without atoms such that for every integer $r\ge3$ there is a bounded operator $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=r$ and, in the weak operator topology,
> $$W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad(N\to\infty).$$
> For $r\le2$ this is impossible for a singular $\mu$ (Bessonov).

## 2. Claim ledger and ideas

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem A, (c) ⟹ (d) ⟹ (a) | [proved], §4 |
| C2 | Theorem A, (b) ⟹ (c), with rank three for an arbitrary measure that violates (c); all ranks $r\ge3$ | [proved], §§5–6 |
| C3 | Corollaries A′, A″ | [proved], 6.8, 6.9 |
| C4 | Theorem B | [proved], §§7–12 |
| C5 | rank $\le2$: the difference of the averages tends to zero | known (Bessonov; Bessonov–Kapustin); proofs read; model case in §13 |
| C6 | checks on discrete models (`code_A/check_dual.py`, `check_rank3.py`, outputs `.txt`) | [numerical], §16 |

**Idea for Theorem A.** At the scale $1/N$ only the pairs of points at distances comparable with $1/N$ matter for $D_N$. If (c) holds, there are almost no such pairs: up to a small part the measure consists of clusters that are much shorter than $1/N$ and whose distances are much larger than $1/N$. Inside a cluster $U^n$, $n\le N$, is almost a scalar, so both averages reproduce the block diagonal part of $X$; between the clusters both averages are small, by a Schur multiplier argument.
Let (c) fail. Let $V=(I-2(\cdot,1)1)U$, a unitary perturbation of $U$ of rank one, and let $\nu$ be its spectral measure for the vector $1$ (the dual Clark measure). *If $T$ is bounded and $\operatorname{rank}(TV-VT)\le1$, then $\operatorname{rank}(TU-UT)\le3$.* On $L^2(\nu)$ we take a one-sided Cauchy operator $T$ with the kernel $\frac{i\beta(z)\alpha(w)}{1-e^{i(z-w)}}$, $\alpha,\beta\ge0$ with disjoint supports. (1) The places where $\mu$ is concentrated are negligible for $\nu$, because $\operatorname{Re}G_\mu\operatorname{Re}G_\nu\le1$ for the Herglotz functions. So operators that live near such places tend strongly to zero, and infinitely many of them, for a sparse sequence of scales, can be added. (2) There is an exact formula: $-\operatorname{Im}(D_N(X)1,1)$ is, up to $O(1/N)$, the integral of $\frac2N\beta(z)\alpha(w)(|P_N(w,z)|^2+|P_{N+1}(w,z)|^2)$, where $4P_N(w,z)$ is, up to a unimodular factor, the kernel of $U^N$ in $L^2(\nu)$. Everything is positive. (3) $|P_N|^2$ is estimated from below by writing the Hilbert–Schmidt norm of the commutator of $U^N$ with a function of $V$ once in $L^2(\nu)$ and once in $L^2(\mu)$.

**Idea for Theorem B.** The measure lives on a Cantor set with two alternating kinds of splittings. The kernel of the commutator is $c(y)-c(x)+p(x)(q(y)-q(x))$; its symmetric part $-\frac12\Delta p\Delta q$ gives an operator $X_s$ with $X_s^{\mathsf t}=-X_s$, its antisymmetric part an operator $X_a$ with $X_a^{\mathsf t}=X_a$. The function $p$ is found from the equation $X_s1=0$, which is quadratic and is solved by a contraction near an explicit approximate solution; $c$ is found from a triangular linear system, which makes $X_a1$ as small as necessary. Then the boundedness is elementary. The splittings at the even levels have two contraction ratios $\lambda_0,\lambda_1$ with $\log(\lambda\lambda_0)/\log(\lambda\lambda_1)$ irrational. So the scales at different places of the Cantor set are not synchronized, and by the renewal theorem the averages have no logarithmically periodic oscillation: they converge. $D_N(X_s)$ tends to a nonzero multiple of $I$ and $D_N(X_a)$ to $0$.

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

So (c) ⟹ (d) ⟹ (a): the first implication is Lemma 4.1, and the proof just given uses only (d). It uses nothing about the commutator, and the measure may have atoms.

## 5. (b) ⟹ (c): reduction and the splitting lemma

Suppose that (c) fails. We construct $X$ with $\operatorname{rank}(XU-UX)\le3$ for which $D_N(X)$ does not tend weakly to $0$.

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

## 6.1. The dual measure

Let $\mu$ be a probability measure on $\mathbb T$ without atoms (we may normalize). $x,y$ denote points for $\mu$, $w,z$ points for $\nu$; $e_n(x)=e^{inx}$, $c_n=\int e_nd\mu$. Let
$$V=(I-2(\cdot,1)1)\,U=U-2(\cdot,e_{-1})1 .$$
$V$ is unitary, and $U=(I-2(\cdot,1)1)V$. The closed span of $\{V^n1\}_{n\in\mathbb Z}$ contains $1$ and is invariant for $V^{\pm1}$, hence for $U^{\pm1}$; so it is $L^2(\mu)$. Let $\nu$ be the spectral measure of $V$ and $1$, a probability measure on $\mathbb T$, $M$ the multiplication by $e^{iw}$ on $L^2(\nu)$, and $\Phi:L^2(\nu)\to L^2(\mu)$ the unitary operator with $\Phi1=1$, $\Phi M=V\Phi$. Then
$$\Phi^*U\Phi=(I-2(\cdot,1)1)M=M+2(\cdot,\Phi^*e_{-1})1 . \tag{6.1.1}$$
So $(\mu,U,\Phi)$ and $(\nu,M,\Phi^*)$ play symmetric roles. For $u\in C^2(\mathbb T)$ let
$$C_u(w)=\int\bigl(u(x)-u(w)\bigr)\cot\tfrac{x-w}2\,d\mu(x),\qquad C_n=C_{e_n}.$$

**Lemma 6.1.** (a) $\Phi^*u=\int u\,d\mu-iC_u$ $\nu$-almost everywhere, $u\in C^2(\mathbb T)$. (b) If $u\in L^\infty(\mu)$ vanishes outside a closed set $B$, then $(\Phi^*u)(w)=2\int\frac{u(x)}{1-e^{i(w-x)}}d\mu(x)$ for $\nu$-almost all $w\notin B$. (c) With $G_\mu(\zeta)=\int\frac{e^{ix}+\zeta}{e^{ix}-\zeta}d\mu(x)$, $|\zeta|<1$, we have $G_\mu G_\nu=1$. (d) The same holds with $(\mu,\Phi^*)$ and $(\nu,\Phi)$ exchanged.

*Proof.* (a) Let $a_n=\Phi^*e_n$. By (6.1.1) $a_{n+1}=\Phi^*Ue_n=e^{iw}a_n+2(e_n,e_{-1})1=e^{iw}a_n+2c_{n+1}$, $n\in\mathbb Z$, and $a_0=1$. Let $b_n=c_n-iC_n$. From
$$(e^{ix}-e^{iw})\cot\tfrac{x-w}2=i(e^{ix}+e^{iw})$$
we get $C_{n+1}(w)-e^{iw}C_n(w)=\int e^{inx}\,i(e^{ix}+e^{iw})d\mu(x)=ic_{n+1}+ie^{iw}c_n$ for all $w\in\mathbb T$, that is
$$C_{n+1}(w)=e^{iw}\bigl(C_n(w)+ic_n\bigr)+ic_{n+1}. \tag{6.1.2}$$
So $b_{n+1}=c_{n+1}-ie^{iw}C_n+e^{iw}c_n+c_{n+1}=e^{iw}b_n+2c_{n+1}$, and $b_0=1$. Hence $a_n=b_n$ for all $n\in\mathbb Z$. For $u\in C^2$ sum the Fourier series; $|C_n|\le2|n|$.
(b) For $u\in C^2$ that vanishes near $w$ (a) gives $\int u(x)(1-i\cot\frac{x-w}2)d\mu(x)=2\int\frac{u(x)}{1-e^{i(w-x)}}d\mu(x)$, since $\frac2{1-e^{i\theta}}=1+i\cot\frac\theta2$. In general approximate $u$ in $L^2(\mu)$ by functions $u_n\in C^2$ that vanish outside the $\frac1n$-neighbourhood of $B$.
(c) If $(V-\zeta)g=1$, then $(U-\zeta)g=(1+2(Ug,1))1$, so $g=\kappa(U-\zeta)^{-1}1$ with $\kappa=1+2\kappa(U(U-\zeta)^{-1}1,1)=1+\kappa(G_\mu(\zeta)+1)$, that is $\kappa=-1/G_\mu(\zeta)$. Hence $G_\nu(\zeta)=1+2\zeta(g,1)=1+\kappa(G_\mu(\zeta)-1)=1/G_\mu(\zeta)$. (d) is the symmetry. ∎

**Kernels.** For $w\ne z$ and $n\ge0$ let
$$P_n(w,z)=\frac{C_n(w)-C_n(z)}{4\sin\frac{w-z}2},\qquad|P_n(w,z)|=|P_n(z,w)| .$$

**Lemma 6.2.** (a) For $n\ge1$, $\Phi^*U^n\Phi=M^n+{}$the integral operator on $L^2(\nu)$ with a continuous kernel $\kappa_n(z,w)$ ($z$: variable of the image), and $|\kappa_n(z,w)|=4|P_n(w,z)|$ for $w\ne z$. In particular $|P_1|=\frac12$.
(b) For $w\in\mathbb T$ and $n\ge1$ let $v_w(x)=\sum_{j=1}^ne^{ijx+i(n-j)w}$, so $|v_w(x)|=\bigl|\frac{e^{inx}-e^{inw}}{e^{ix}-e^{iw}}\bigr|\le\min\bigl(n,\frac\pi{|x-w|}\bigr)$. Then $|P_n(w,z)|=\frac12|(\Phi^*\overline{v_w})(z)|$ for $\nu$-almost all $z\ne w$; hence $\int_{z\ne w}|P_n(w,z)|^2d\nu(z)\le\frac14\int|v_w|^2d\mu$.
(c) Let $\varphi\in C^\infty(\mathbb T)$ be real, $\tilde C_\varphi(x)=\int(\varphi(w)-\varphi(x))\cot\frac{w-x}2d\nu(w)$ and $k_\varphi(x,y)=\frac{\tilde C_\varphi(x)-\tilde C_\varphi(y)}{\sin\frac{x-y}2}$. Then
$$16\iint_{w\ne z}|P_n(w,z)|^2|\varphi(w)-\varphi(z)|^2d\nu d\nu=\iint|e^{inx}-e^{iny}|^2\,|k_\varphi(x,y)|^2d\mu d\mu . \tag{6.1.3}$$
Moreover $k_{1-\varphi}=-k_\varphi$, and if $x,y\notin\operatorname{supp}\varphi$, then $|k_\varphi(x,y)|=\bigl|\int\frac{\varphi(w)\,d\nu(w)}{\sin\frac{w-x}2\sin\frac{w-y}2}\bigr|$.

*Proof.* (a) Let $\mathcal W_n=\Phi^*U^n\Phi$. By (6.1.1) $\mathcal W_n=M\mathcal W_{n-1}+2(\mathcal W_{n-1}\cdot,\Phi^*e_{-1})1=M\mathcal W_{n-1}+2(\cdot,a_{-n})1$, so $\mathcal W_n=M^n+2\sum_{j=1}^n(\cdot,a_{-j})e_{n-j}$ and $\kappa_n(z,w)=2\sum_{j=1}^ne^{i(n-j)z}\overline{a_{-j}(w)}$. Since $C_{-j}=\overline{C_j}$, $\overline{a_{-j}}=c_j+iC_j$, and by (6.1.2) $\overline{a_{-j}(w)}=i(C_j-ic_j)(w)=ie^{iw}(C_{j-1}(w)+ic_{j-1})$. *Claim:* $\kappa_n(z,w)=e^{i(w-z)/2}\frac{C_n(w)-C_n(z)}{\sin\frac{w-z}2}$. For $n=0$ both sides are $0$. By (6.1.2)
$$C_n(w)-C_n(z)-e^{iz}\bigl(C_{n-1}(w)-C_{n-1}(z)\bigr)=(e^{iw}-e^{iz})\bigl(C_{n-1}(w)+ic_{n-1}\bigr),$$
and $e^{i(w-z)/2}(e^{iw}-e^{iz})/\sin\frac{w-z}2=2ie^{iw}$; so the right-hand sides satisfy the same recursion $\kappa_n=e^{iz}\kappa_{n-1}+2\overline{a_{-n}(w)}$. For $n=1$: $\overline{a_{-1}(w)}=ie^{iw}\cdot i=-e^{iw}$, $|\kappa_1|=2$.
(b) $\kappa_n(w,z)=2\sum_je^{i(n-j)w}\overline{a_{-j}(z)}=2\,\overline{(\Phi^*\overline{v_w})(z)}$. Use $|e^{ix}-e^{iw}|\ge\frac2\pi|x-w|$.
(c) The kernel of $[\mathcal W_n,\varphi]$ on $L^2(\nu)$ is $\kappa_n(z,w)(\varphi(w)-\varphi(z))$, so the left-hand side is its squared Hilbert–Schmidt norm. This commutator is unitarily equivalent to $[U^n,\Phi\varphi\Phi^*]$ on $L^2(\mu)$. By (a) with exchanged roles $\Phi M^n\Phi^*=V^n$ is, for $n\ge0$ and by passage to adjoints for all $n\in\mathbb Z$, the sum of $U^n$ and of the integral operator with the kernel $e^{i(y-x)/2}\frac{\tilde C_{e_n}(y)-\tilde C_{e_n}(x)}{\sin\frac{y-x}2}$. Summing the Fourier series of $\varphi$ we see that $\Phi\varphi\Phi^*$ is the sum of the multiplication by $\varphi(x)$ and of an integral operator whose kernel has the absolute value $|k_\varphi|$. This gives (6.1.3). $\tilde C_1=0$ gives $k_{1-\varphi}=-k_\varphi$. The last formula follows from $\cot a-\cot b=\frac{\sin(b-a)}{\sin a\sin b}$. ∎

**The operators.** For bounded functions $\alpha,\beta\ge0$ on $\mathbb T$ whose closed supports are disjoint let $T_{\alpha,\beta}$ be the integral operator on $L^2(\nu)$ with the bounded kernel $\frac{i\beta(z)\alpha(w)}{1-e^{i(z-w)}}$, $X_{\alpha,\beta}=\Phi T_{\alpha,\beta}\Phi^*$ and
$$\Pi_n(\alpha,\beta)=\iint\beta(z)\alpha(w)\,|P_n(w,z)|^2d\nu(w)d\nu(z)\ge0 .$$

**Lemma 6.3.** (a) $T_{\alpha,\beta}M-MT_{\alpha,\beta}=i(\cdot,\alpha e_{-1})\beta$. (b) If $T$ is bounded on $L^2(\nu)$ and $\operatorname{rank}(TM-MT)\le1$, then $X=\Phi T\Phi^*$ satisfies $\operatorname{rank}(XU-UX)\le3$. (c) For $N\ge1$
$$-\operatorname{Im}(D_N(X_{\alpha,\beta})1,1)=\frac2N\bigl(\Pi_N+\Pi_{N+1}-\Pi_1\bigr)(\alpha,\beta),\qquad\Pi_1(\alpha,\beta)=\frac14\int\alpha\,d\nu\int\beta\,d\nu .$$

*Proof.* (a) $\frac{i(e^{iw}-e^{iz})}{1-e^{i(z-w)}}=ie^{iw}$. (b) $\Phi^*(XU-UX)\Phi=(TM-MT)+(TR-RT)$ with $R=2(\cdot,\Phi^*e_{-1})1$ of rank one, by (6.1.1). (c) Since $\Phi^*U^{\mp n}1=a_{\mp n}$, $(D_N(X)1,1)=\frac1N\sum_{n=1}^N\bigl((Ta_{-n},a_{-n})-(Ta_n,a_n)\bigr)$. The kernel of $T$ is $\frac12\beta(z)\alpha(w)(\cot\frac{w-z}2+i)$. Fix $n$ and write $c=c_n$, $C=C_n(w)$, $C'=C_n(z)$, $\vartheta=w-z$. As $a_n=c-iC_n$ and $a_{-n}=\bar c-i\overline{C_n}$,
$$a_{-n}(w)\overline{a_{-n}(z)}-a_n(w)\overline{a_n(z)}=-2\operatorname{Im}\bigl(\bar c(C+C')\bigr)-2i\operatorname{Im}(C\overline{C'}).$$
So $-\operatorname{Im}(D_N(X)1,1)=\frac1N\sum_{n=1}^N\iint\beta\alpha\bigl[\cot\frac\vartheta2\operatorname{Im}(C\overline{C'})+\operatorname{Im}(\bar c(C+C'))\bigr]d\nu d\nu$. By (6.1.2) $C_{n+1}(w)=e^{iw}(C+ic)+ic_{n+1}$ and $C_{n-1}(w)=e^{-iw}(C-ic)-ic_{n-1}$, hence
$$|C_{n+1}(w)-C_{n+1}(z)|^2-|C_{n-1}(w)-C_{n-1}(z)|^2=|e^{i\vartheta}(C+ic)-(C'+ic)|^2-|e^{-i\vartheta}(C-ic)-(C'-ic)|^2$$
$$=4(1-\cos\vartheta)\operatorname{Im}\bigl(\bar c(C+C')\bigr)+4\sin\vartheta\operatorname{Im}(C\overline{C'}).$$
(Use $|C+ic|^2-|C-ic|^2=4\operatorname{Im}(\bar cC)$.) Division by $8\sin^2\frac\vartheta2$ shows that the bracket is $2(|P_{n+1}|^2-|P_{n-1}|^2)$. The sum telescopes, and $P_0=0$. $\Pi_1$: Lemma 6.2 (a). ∎

*Poisson integrals.* For $x\in\mathbb T$ and $0<r\le\frac12$ let $\mathcal P_\mu(x,r)=\int\frac r{r^2+|x-y|^2}d\mu(y)$ and $\mathfrak m(x,r)=|G_\mu((1-r)e^{ix})|$. Since $\frac15(r^2+|x-y|^2)\le|e^{iy}-(1-r)e^{ix}|^2\le r^2+|x-y|^2$, we have $\mathcal P_\mu\le\operatorname{Re}G_\mu((1-r)e^{ix})\le10\mathcal P_\mu$, and the same holds for $\nu$. As $G_\nu=1/G_\mu$, $\operatorname{Re}G_\nu=\operatorname{Re}G_\mu/|G_\mu|^2$, so
$$\mathcal P_\mu(x,r)\le\mathfrak m(x,r),\qquad\mathcal P_\nu(x,r)\le\frac1{\mathfrak m(x,r)},\qquad\mathcal P_\mu(x,r)\,\mathcal P_\nu(x,r)\le1. \tag{6.1.4}$$
Moreover $\nu(\bar B(x,r))\le2r\mathcal P_\nu(x,r)$, $\int_{|w-x|\ge r}\frac{d\nu(w)}{|w-x|^2}\le\frac2r\mathcal P_\nu(x,r)$, and $\mathcal P_\nu(x,Lr)\le L\mathcal P_\nu(x,r)$ for $L\ge1$; the same for $\mu$. (6.1.5)

## 6.2. The local estimate

From now on $\mu$ is singular without atoms, $\mu(\mathbb T)=1$, and (c) fails; Section 5.1 reduces the general case to this one (if $\mu$ has an absolutely continuous part, there is an example of rank one). Let $\eta,\delta,s_j,A_j,\mathcal J_j,A_J,B_J$ be as in Lemma 5.1: $\mathcal J_j$ is a finite family of closed arcs $J$ of length $s_j\to0$ with mutual distances at least $s_j$, $\mu(J)\ge A_js_j$, $A_j\to\infty$, $\sum_{J\in\mathcal J_j}\mu(J)\ge\delta$, and $J$ contains an arc $A_J$ and a Borel set $B_J$ with $\operatorname{dist}(A_J,B_J)\ge\eta s_j$, $\mu(A_J),\mu(B_J)\ge\eta\mu(J)$.

$C,c>0$ denote constants that depend only on $\eta$ and $\delta$. We write $s=s_j$, $N=N_j=\lfloor1/s_j\rfloor$, so $\frac12\le Ns\le1$; $x_J$ is the centre of $J$, $\zeta_J=(1-s)e^{ix_J}$, $\rho_J=\mu(J)/s$ and $\mathfrak m_J=\mathfrak m(x_J,s)=|G_\mu(\zeta_J)|$. Let $K\ge1$, and later $\varepsilon_1\in(0,1)$, $L_1\ge6$, be constants. We consider the conditions
$$\text{(6.2.1)}\ \ \int\frac{s^2}{s^2+|x-x_J|^2}d\mu(x)\le K\mu(J),\qquad\text{(6.2.2)}\ \ \int_{|x-x_J|\ge L_1s}\frac{s^2}{|x-x_J|^2}d\mu(x)\le\varepsilon_1\mu(J).$$
*Few arcs violate them:* the points $x_J$ have mutual distances at least $2s$, so $\sum_J\frac{s^2}{s^2+|x-x_J|^2}\le C$ and $\sum_J\mathbf 1_{\{|x-x_J|\ge L_1s\}}\frac{s^2}{|x-x_J|^2}\le\frac C{L_1}$ for all $x$. Hence the arcs that violate (6.2.1) have total measure at most $C/K$, those that violate (6.2.2) at most $C/(\varepsilon_1L_1)$. We fix $K$ such that the first number is at most $\delta/8$. $\varepsilon_1$ will be chosen in Section 6.3 (depending on $\eta,\delta$ only), and then $L_1$ such that the second number is at most $\delta/8$.

If (6.2.1) holds, then $\frac45\rho_J\le\mathcal P_\mu(x_J,s)\le K\rho_J$, so by (6.1.4) and $\operatorname{Re}G_\nu=\operatorname{Re}G_\mu/|G_\mu|^2$
$$\mathfrak m_J\ge\tfrac45\rho_J,\qquad\frac{2\rho_J}{25\,\mathfrak m_J^2}\le\mathcal P_\nu(x_J,s)\le\frac{10K\rho_J}{\mathfrak m_J^2}. \tag{6.2.3}$$

**Lemma 6.4.** Let $j$ be large and let $J\in\mathcal J_j$ satisfy (6.2.1). There is $\varphi_J\in C^\infty(\mathbb T)$, $0\le\varphi_J\le1$, $\varphi_J=0$ outside $B(x_J,3s)$, $|\varphi_J'|\le C/s$, with
$$\Lambda_J:=\iint_{w\ne z}|P_N(w,z)|^2|\varphi_J(w)-\varphi_J(z)|^2d\nu d\nu\ \ge\ c\,(\rho_J/\mathfrak m_J)^2 .$$

*Proof.* For $x\in A_J$, $y\in B_J$ we have $\eta s\le|x-y|\le s$, so $\frac\eta2\le N|x-y|\le1$ and $|e^{iNx}-e^{iNy}|\ge\frac\eta\pi$. By (6.1.3)
$$16\Lambda_J\ge\frac{\eta^2}{\pi^2}\iint_{A_J\times B_J}|k_{\varphi_J}(x,y)|^2d\mu(x)d\mu(y). \tag{6.2.4}$$
Let $K_1\ge1$ and put $b=\frac2{25K_1^2}$. All functions $\varphi$ below are smooth, have values in $[0,1]$, vanish outside $B(x_J,3s)$ and satisfy $|\varphi'|\le C/s$; $\varphi_J$ is one of them.

*Case 1: $\mathfrak m_J\ge K_1\rho_J$.* Let $\varphi=1$ if $\operatorname{dist}(w,A_J)\le\frac{\eta s}4$ and $\varphi=0$ if $\operatorname{dist}(w,A_J)\ge\frac{\eta s}2$. Let $x\in A_J$. Since $\frac{e^{iw}+e^{ix}}{e^{iw}-e^{ix}}=-i\cot\frac{w-x}2$,
$$i\tilde C_\varphi(x)=\int(1-\varphi(w))\frac{e^{iw}+e^{ix}}{e^{iw}-e^{ix}}d\nu(w)=G_\nu(\zeta_J)-\int\varphi\,\frac{e^{iw}+\zeta_J}{e^{iw}-\zeta_J}d\nu+\int(1-\varphi)\frac{2e^{iw}(e^{ix}-\zeta_J)}{(e^{iw}-e^{ix})(e^{iw}-\zeta_J)}d\nu .$$
The second term is at most $\frac2s\nu(B(x_J,s))\le4\mathcal P_\nu(x_J,s)$. In the third one $|e^{ix}-\zeta_J|\le2s$, and $|w-x|\ge\frac{\eta s}4$ gives $|e^{iw}-e^{ix}|\,|e^{iw}-\zeta_J|\ge c\,(s^2+|w-x_J|^2)$; so it is at most $C\mathcal P_\nu(x_J,s)$. For $y\in B_J$ we have $\varphi(y)=0$ and $|w-y|\ge\frac{\eta s}2$ on $\operatorname{supp}\varphi$, so $|\tilde C_\varphi(y)|\le\frac4{\eta s}\nu(B(x_J,s))\le C\mathcal P_\nu(x_J,s)$. As $|G_\nu(\zeta_J)|=1/\mathfrak m_J$, (6.2.3) gives $|\tilde C_\varphi(x)-\tilde C_\varphi(y)|\ge\frac1{\mathfrak m_J}-\frac{C\rho_J}{\mathfrak m_J^2}\ge\frac1{2\mathfrak m_J}$ if $K_1$ is large; *we fix such a $K_1$, depending on $\eta,\delta$.* Since $|\sin\frac{x-y}2|\le\frac s2$, $|k_\varphi(x,y)|\ge\frac1{s\mathfrak m_J}$ and $16\Lambda_J\ge\frac{\eta^2}{\pi^2}\cdot\frac{\eta^2\mu(J)^2}{s^2\mathfrak m_J^2}$.

*Case 2: $\mathfrak m_J<K_1\rho_J$ and $\int_{|w-x_J|\ge2s}\frac s{s^2+|w-x_J|^2}d\nu(w)\ge\frac b{2\rho_J}$.* Let $\varphi=1-\varphi_\infty$, $\varphi_\infty=0$ for $|w-x_J|\le s$, $\varphi_\infty=1$ for $|w-x_J|\ge2s$, $0\le\varphi_\infty\le1$. Let $x,y\in J$. If $|w-x_J|\ge s$, then $0<\sin\frac{w-x}2\sin\frac{w-y}2\le\frac14|w-x||w-y|\le|w-x_J|^2$. By Lemma 6.2 (c)
$$|k_\varphi(x,y)|=|k_{\varphi_\infty}(x,y)|\ge\int_{|w-x_J|\ge2s}\frac{d\nu(w)}{|w-x_J|^2}\ge\frac b{2s\rho_J} .$$
So $16\Lambda_J\ge\frac{\eta^2}{\pi^2}\eta^2\mu(J)^2\frac{b^2}{4s^2\rho_J^2}=c\ge c'(\rho_J/\mathfrak m_J)^2$, by (6.2.3).

*Case 3: $\mathfrak m_J<K_1\rho_J$ and the integral in Case 2 is less than $\frac b{2\rho_J}$.* By (6.2.3) $\mathcal P_\nu(x_J,s)\ge\frac b{\rho_J}$, so $\nu(B(x_J,2s))\ge s\cdot\frac b{2\rho_J}$. Let $\varepsilon=\frac{\eta b}{126}$. We divide $B(x_J,2s)$ into at most $5/\varepsilon$ arcs of length at most $\varepsilon s$. Let $S$ be one with the largest $\nu$-measure, $\nu(S)\ge\frac{\varepsilon bs}{10\rho_J}$, $x_S$ its centre and $S^*=B(x_S,2\varepsilon s)$. *Then $\mu(A_J\cap S^*)\le\frac12\mu(A_J)$ and $\mu(B_J\cap S^*)\le\frac12\mu(B_J)$.* Otherwise $\mu(S^*)\ge\frac\eta2s\rho_J$, $\mathcal P_\mu(x_S,\varepsilon s)\ge\frac{\mu(S^*)}{5\varepsilon s}\ge\frac{\eta\rho_J}{10\varepsilon}$ and $\mathcal P_\nu(x_S,\varepsilon s)\ge\frac{4\nu(S)}{5\varepsilon s}\ge\frac{2b}{25\rho_J}$, and the product is $\frac{\eta b}{125\varepsilon}>1$, in contradiction to (6.1.4). Let $\varphi=1$ on $S$, $\varphi=0$ outside $B(x_S,\varepsilon s)$, $0\le\varphi\le1$. For $x\in A_J\setminus S^*$, $y\in B_J\setminus S^*$ the product $\sin\frac{w-x}2\sin\frac{w-y}2$ has a constant sign for $w\in B(x_S,\varepsilon s)$, and its absolute value is at most $\frac14(3s)^2$. By Lemma 6.2 (c) $|k_\varphi(x,y)|\ge\frac{4\nu(S)}{9s^2}\ge\frac c{s\rho_J}$, and (6.2.4) gives $\Lambda_J\ge c\,\mu(J)^2(s\rho_J)^{-2}=c$. ∎

## 6.3. The local operators

**Lemma 6.5.** The constants $\varepsilon_1$ and $L_1$ can be chosen such that for all large $j$ and all $J\in\mathcal J_j$ with (6.2.1), (6.2.2) there are $r_J\in[2L_1s,\frac12)$ and functions $\alpha_J,\beta_J\ge0$ with the following properties. Each of them is a constant multiple of the indicator function of a finite union of closed arcs, their supports are disjoint and contained in $\bar B(x_J,r_J)$, and
(i) $\int\alpha_J^2d\nu+\int\beta_J^2d\nu\le Cr_J$; (ii) the Hilbert–Schmidt norm of $T_{\alpha_J,\beta_J}$ is at most $C$; (iii) $\frac2N\Pi_N(\alpha_J,\beta_J)\ge c\,\mu(J)$; (iv) $\mu(B(x_J,50r_J))\le C\mu(J)$; (v) either $r_J=2L_1s$ or $r_J\,\mathfrak m(x_J,r_J)\le C\mu(J)$. Moreover $\max_Jr_J\to0$ as $j\to\infty$.

*Proof.* Let $S_J=\bar B(x_J,3s)$. *Upper bounds.* For $w\in S_J$, $|v_w(x)|^2\le\min(s^{-2},\pi^2|x-w|^{-2})\le\frac C{s^2+|x-x_J|^2}$. By Lemma 6.2 (b), (6.2.1), (6.1.5) and (6.2.3)
$$\int_{z\ne w}|P_N(w,z)|^2d\nu(z)\le\frac{C\rho_J}s\ (w\in S_J),\qquad\nu(S_J)\le18s\,\mathcal P_\nu(x_J,s)\le\frac{Cs\rho_J}{\mathfrak m_J^2}. \tag{6.3.1}$$
So the pairs with $w\in S_J$ and $|w-z|<\varepsilon_2s$ contribute to $\Lambda_J$ at most $C\varepsilon_2^2(\rho_J/\mathfrak m_J)^2$. $\Lambda_J$ is at most twice the integral over the pairs with $w\in S_J$. By Lemma 6.4 we can fix $\varepsilon_2\in(0,1)$ and $c_1>0$, depending on $\eta,\delta$, such that
$$\int_{S_J}d\nu(w)\int_{|z-w|\ge\varepsilon_2s}|P_N(w,z)|^2d\nu(z)\ge c_1(\rho_J/\mathfrak m_J)^2 . \tag{6.3.2}$$

*Distant points.* For $r\ge2L_1s$ let $F(r)=\int_{S_J}d\nu(w)\int_{|z-x_J|>r}|P_N(w,z)|^2d\nu(z)$. *There are $C_3$, depending on $\eta,\delta$, and $C(L_1)$ with*
$$F(r)\le C_3\Bigl(\frac{\rho_J}{\mathfrak m_J}\Bigr)^2\Bigl[\varepsilon_1+\frac{C(L_1)\,\mu(J)}{r\,\mathfrak m(x_J,r)}\Bigr]\qquad(2L_1s\le r\le\tfrac12). \tag{6.3.3}$$
Indeed, for $w\in S_J$ let $\overline{v_w}=v'+v''$, $v'=\overline{v_w}\mathbf 1_{B(x_J,L_1s)}$. By (6.2.2) $\int|\Phi^*v''|^2d\nu=\int|v''|^2d\mu\le C\varepsilon_1\mu(J)/s^2$. For $|z-x_J|\ge2L_1s$, by Lemma 6.1 (b), $|v_w|\le1/s$ and (6.2.1), $|(\Phi^*v')(z)|\le\frac C{|z-x_J|}\cdot\frac{\mu(B(x_J,L_1s))}s\le\frac{C(L_1)\rho_J}{|z-x_J|}$, and $\int_{|z-x_J|>r}\frac{d\nu(z)}{|z-x_J|^2}\le\frac2{r\mathfrak m(x_J,r)}$ by (6.1.4), (6.1.5). Multiply by $\nu(S_J)\le Cs\rho_J/\mathfrak m_J^2$.
We fix $\varepsilon_1$ with $C_3\varepsilon_1\le c_1/8$ and then $L_1$. From now on $C,c$ may depend on $L_1$, that is on $\eta$ and $\delta$.

*Case I: at least half of the left-hand side of (6.3.2) comes from $|z-x_J|\le2L_1s$.* Let $r_J=2L_1s$. We divide $\bar B(x_J,r_J)$ into at most $C$ closed arcs of length at most $\varepsilon_2s/4$. There are two of them, $Q_J$ and $Q'_J$, with $\operatorname{dist}(Q_J,Q_J')\ge\frac12\varepsilon_2s$ and $\int_{Q_J}d\nu(w)\int_{Q_J'}d\nu(z)|P_N(w,z)|^2\ge c(\rho_J/\mathfrak m_J)^2$. Let $\alpha_J=\mathfrak m_J\rho_J^{-1/2}\mathbf 1_{Q_J}$, $\beta_J=\mathfrak m_J\rho_J^{-1/2}\mathbf 1_{Q'_J}$. (i): $\nu(\bar B(x_J,r_J))\le2r_J\cdot2L_1\mathcal P_\nu(x_J,s)\le Cs\rho_J/\mathfrak m_J^2$. (ii): the norm is at most $\frac C{\varepsilon_2s}\|\alpha_J\|\|\beta_J\|\le C$. (iii): $\frac2N\ge2s$, and $\Pi_N(\alpha_J,\beta_J)\ge\mathfrak m_J^2\rho_J^{-1}\cdot c(\rho_J/\mathfrak m_J)^2=c\rho_J$. (iv) follows from (6.2.1).

*Case II: $F(2L_1s)\ge\frac12c_1(\rho_J/\mathfrak m_J)^2$.* $F$ is non-increasing and continuous from the right, and $F(r)=0$ for $r>\pi$. Let $r_J=\sup\{r\ge2L_1s:F(r)\ge\frac12F(2L_1s)\}$. Then $r_J>2L_1s$, and $F(r_J)\le\frac12F(2L_1s)$. For $2L_1s\le r<r_J$, $r\le\frac12$, (6.3.3) gives $\frac{c_1}4\le\frac{c_1}8+\frac{C\mu(J)}{r\mathfrak m(x_J,r)}$, so
$$r\,\mathfrak m(x_J,r)\le C_4\mu(J)\qquad(2L_1s\le r\le\min(r_J,\tfrac12)), \tag{6.3.4}$$
by continuity also at the right end. Since $\mathfrak m(x_J,r)\ge\mathcal P_\mu(x_J,r)\ge\frac r{r^2+\pi^2}\ge\frac r{11}$, we get $\min(r_J,\frac12)^2\le11C_4\mu(J)$, which tends to $0$ uniformly in $J$, because $\mu$ has no atoms. So $r_J<\frac12$ for large $j$ and $\max_Jr_J\to0$. (v) holds, and $\mu(B(x_J,50r_J))\le2501\,r_J\mathcal P_\mu(x_J,r_J)\le C\mu(J)$, which is (iv). Next, *$\mathfrak m_J\le C\rho_J$.* For $\zeta=(1-2L_1s)e^{ix_J}$ we have $|e^{iy}-\zeta_J|\le2|e^{iy}-\zeta|$, so
$$|G_\mu(\zeta_J)-G_\mu(\zeta)|\le\int\frac{2|\zeta_J-\zeta|}{|e^{iy}-\zeta_J||e^{iy}-\zeta|}d\mu(y)\le\int\frac{8L_1s}{|e^{iy}-\zeta_J|^2}d\mu(y)\le C\rho_J$$
by (6.2.1), and $|G_\mu(\zeta)|\le C\rho_J$ by (6.3.4) with $r=2L_1s$. Let
$$\alpha_J=r_J^{1/2}\,\mathfrak m_J\,\mu(J)^{-1/2}\,\mathbf 1_{S_J},\qquad\beta_J=r_J^{-1/2}\mu(J)^{1/2}\,\mathbf 1_{\{2L_1s\le|z-x_J|\le r_J\}} .$$
(i): $\int\alpha_J^2d\nu\le r_J\mathfrak m_J^2\mu(J)^{-1}\cdot Cs\rho_J\mathfrak m_J^{-2}=Cr_J$. As $\mathcal P_\mu(x_J,r_J)\ge\frac{\mu(J)}{2r_J}$, (6.1.4) and (6.1.5) give $\nu(\bar B(x_J,r_J))\le\frac{4r_J^2}{\mu(J)}$ and $\int\beta_J^2d\nu\le4r_J$. (ii): $|z-w|\ge\frac12|z-x_J|$ on the supports, so the square of the norm is at most
$$C\int\alpha_J^2d\nu\cdot\frac{\mu(J)}{r_J}\int_{|z-x_J|\ge2L_1s}\frac{d\nu(z)}{|z-x_J|^2}\le C\mu(J)\cdot\frac2{2L_1s\,\mathcal P_\mu(x_J,2L_1s)}\le C,$$
since $\mathcal P_\mu(x_J,2L_1s)\ge\frac{\mu(J)}{4L_1s}$. (iii): $\Pi_N(\alpha_J,\beta_J)=\mathfrak m_J\,(F(2L_1s)-F(r_J)+\dots)\ge\mathfrak m_J\cdot\frac12F(2L_1s)\ge c\,\rho_J^2/\mathfrak m_J\ge c\rho_J$, where the dots stand for the non-negative contribution of $|z-x_J|=2L_1s$; and $\frac2N\ge2s$. ∎

## 6.4. One scale

**Lemma 6.6.** Let $\mathcal J$ be a finite family of arcs as in Lemma 6.5 for which the arcs $B(x_J,10r_J)$ are pairwise disjoint, $\alpha=\sum_{J\in\mathcal J}\alpha_J$, $\beta=\sum_{J\in\mathcal J}\beta_J$. Then $\|T_{\alpha,\beta}\|\le C_0$ with a constant $C_0$ that depends only on $\eta$ and $\delta$.

*Proof.* Let $B_J=\bar B(x_J,r_J)$, $f,g\in L^2(\nu)$, $f_J=\|f\mathbf 1_{B_J}\|$, $g_J=\|g\mathbf 1_{B_J}\|$, $F_J=\int\alpha_Jf\,d\nu$, $G_J=\int\beta_J\bar g\,d\nu$. By Lemma 6.5 (i) $\int\alpha_J|f|d\nu\le Cr_J^{1/2}f_J$, $\int\beta_J|g|d\nu\le Cr_J^{1/2}g_J$, and $\|\alpha\|^2+\|\beta\|^2\le C\sum r_J\le C$. The kernel of $T_{\alpha,\beta}$ is $\frac12\beta(z)\alpha(w)(\cot\frac{w-z}2+i)$; the part with $i$ has a norm at most $C$. By Lemma 6.5 (ii) the operators $T_{\alpha_J,\beta_J}$ contribute at most $C\sum f_Jg_J\le C\|f\|\|g\|$ to $(T_{\alpha,\beta}f,g)$. It remains to estimate
$$\Sigma=\sum_{J\ne J'}\iint\beta_J(z)\overline{g(z)}\,\alpha_{J'}(w)f(w)\,\tfrac12\cot\tfrac{w-z}2\,d\nu(w)d\nu(z).$$
Let $\tilde f=\sum_JF_J(2r_J)^{-1}\mathbf 1_{B_J}$ and $\tilde g=\sum_JG_J(2r_J)^{-1}\mathbf 1_{B_J}$, functions in $L^2(\mathbb T,dx)$ with $\|\tilde f\|\le C\|f\|$, $\|\tilde g\|\le C\|g\|$. The principal value $\iint\tilde g(z)\tilde f(w)\frac12\cot\frac{w-z}2dwdz$ is at most $\pi\|\tilde f\|\|\tilde g\|$, since the conjugation operator has norm one in $L^2(\mathbb T)$; in it the contribution of $B_J\times B_J$ is $0$ by antisymmetry. If $J\ne J'$, then $|x_J-x_{J'}|\ge10(r_J+r_{J'})$, and the oscillation of $\cot\frac{w-z}2$ on $B_{J'}\times B_J$ is at most $C\frac{r_J+r_{J'}}{|x_J-x_{J'}|^2}$. So
$$|\Sigma|\le C\|f\|\|g\|+C\sum_{J\ne J'}\frac{(r_J+r_{J'})\,r_J^{1/2}r_{J'}^{1/2}}{|x_J-x_{J'}|^2}\,g_Jf_{J'} .$$
Consider the terms with $r_J\le r_{J'}$; the others are treated in the same way. Let $g^\sharp=\sum_Jr_J^{-1/2}g_J\mathbf 1_{B_J}$, $\|g^\sharp\|^2_{L^2(dx)}=2\sum g_J^2$, and let $\mathcal M$ be the maximal operator of Hardy and Littlewood. For fixed $J'$
$$\sum_{J\ne J',\,r_J\le r_{J'}}\frac{r_J^{1/2}g_J}{|x_J-x_{J'}|^2}\le C\int_{|x-x_{J'}|\ge5r_{J'}}\frac{g^\sharp(x)}{|x-x_{J'}|^2}dx\le\frac C{r_{J'}}\inf_{B_{J'}}\mathcal Mg^\sharp .$$
Hence these terms give at most $C\sum_{J'}f_{J'}r_{J'}^{1/2}\inf_{B_{J'}}\mathcal Mg^\sharp\le C\sum_{J'}f_{J'}\bigl(\int_{B_{J'}}(\mathcal Mg^\sharp)^2dx\bigr)^{1/2}\le C\|f\|\|g^\sharp\|\le C\|f\|\|g\|$. ∎

## 6.5. End of the proof

**6.5.1. $\nu\perp\mu$.** As $\mu$ is singular, $\frac1r\mu(B(x,r))\to\infty$ for $\mu$-almost all $x$. By (6.1.4), (6.1.5) and $\mathcal P_\mu(x,r)\ge\frac{\mu(B(x,r))}{2r}$, $\frac{\nu(B(x,r))}{\mu(B(x,r))}\le\frac{2r}{\mathcal P_\mu(x,r)\,\mu(B(x,r))}\le\frac{4r^2}{\mu(B(x,r))^2}\to0$ for $\mu$-almost all $x$. So $\nu\perp\mu$ by the differentiation theorem. Let $Z$ be a Borel set with $\mu(Z)=0$ and $\nu(\mathbb T\setminus Z)=0$.

**6.5.2. One stage.** Let $\Sigma\subset\mathbb T$ be closed with $\mu(\Sigma)=0$, and let $d>0$ be so small that $\mu\{\operatorname{dist}(\cdot,\Sigma)\le3d\}\le\frac\delta8$. *For every large $j$ there is a family $\mathcal J_j^0\subset\mathcal J_j$ such that $\alpha^{(j)}=\sum_{J\in\mathcal J_j^0}\alpha_J$, $\beta^{(j)}=\sum_{J\in\mathcal J_j^0}\beta_J$ and $\mathcal G_j=\bigcup_{J\in\mathcal J_j^0}\bar B(x_J,r_J)$ satisfy*
$$\|T_{\alpha^{(j)},\beta^{(j)}}\|\le C_0,\qquad\frac2{N_j}\Pi_{N_j}(\alpha^{(j)},\beta^{(j)})\ge4c_*,\qquad\operatorname{dist}(\mathcal G_j,\Sigma)\ge d, \tag{6.5.1}$$
*with a number $c_*>0$ that depends only on $\eta,\delta$, and $\nu(\mathcal G_j)+\|\alpha^{(j)}\|_{L^2(\nu)}+\|\beta^{(j)}\|_{L^2(\nu)}\to0$ as $j\to\infty$.* (6.5.2)
Let $r_j^*=\max_Jr_J\to0$. There are $\Lambda_j\to\infty$ such that $E_j=\{x:\mathcal P_\mu(x,r)\ge\Lambda_j\text{ for }0<r\le r_j^*\}$ satisfies $\mu(\mathbb T\setminus E_j)\to0$, because $\mathcal P_\mu(x,r)\to\infty$ $\mu$-almost everywhere as $r\to0$. We remove from $\mathcal J_j$ the arcs that violate (6.2.1) or (6.2.2), those that do not meet $E_j$, and those that meet $\{\operatorname{dist}(\cdot,\Sigma)\le2d\}$ (for $s_j\le d$ they are contained in $\{\operatorname{dist}(\cdot,\Sigma)\le3d\}$). For large $j$ the remaining arcs have total measure at least $\frac\delta2$. From them we choose, in the order of decreasing $r_J$, a maximal family $\mathcal J_j^0$ with pairwise disjoint $B(x_J,10r_J)$. Every remaining arc $J$ is contained in $B(x_{J'},20r_{J'}+s_j)\subset B(x_{J'},50r_{J'})$ for some $J'\in\mathcal J_j^0$. So Lemma 6.5 (iv) gives $\sum_{J\in\mathcal J_j^0}\mu(J)\ge c\delta$. Lemma 6.6 gives the first part of (6.5.1). Since all functions are non-negative, $\Pi_N(\alpha^{(j)},\beta^{(j)})\ge\sum_J\Pi_N(\alpha_J,\beta_J)$, and Lemma 6.5 (iii) gives the second part. The third is clear if $r_j^*+s_j\le d$. Let $x\in J\cap E_j$. Since $s_j\le r_J$, $\mathcal P_\mu(x_J,r_J)\ge\frac13\mathcal P_\mu(x,r_J)\ge\frac13\Lambda_j$. So by Lemma 6.5 (v) and $\mu(J)\ge A_js_j$ we have $r_J\le C\mu(J)/\min(A_j,\Lambda_j)$, and $\sum_{J\in\mathcal J_j^0}r_J\to0$. By Lemma 6.5 (i) $\|\alpha^{(j)}\|^2+\|\beta^{(j)}\|^2\le C\sum r_J$, and by (6.1.4), (6.1.5) $\nu(\bar B(x_J,r_J))\le\frac{2r_J}{\mathcal P_\mu(x_J,r_J)}\le\frac{6r_J}{\Lambda_j}$. This gives (6.5.2).

**6.5.3. The stages.** We choose one after the other $j_1<j_2<\dots$ and compact sets $K_m\subset Z\cap\mathcal G_{j_m}$ and put $\alpha_m=\alpha^{(j_m)}\mathbf 1_{K_m}$, $\beta_m=\beta^{(j_m)}\mathbf 1_{K_m}$, $T_m=T_{\alpha_m,\beta_m}$, $N_m=N_{j_m}$, $\Sigma_m=K_1\cup\dots\cup K_m$. So $\Sigma_m$ is closed and $\mu(\Sigma_m)=0$. If the stages before $m$ are chosen, we use 6.5.2 with $\Sigma=\Sigma_{m-1}$ and a suitable $d=d_m$, and take $j_m$ large and then $K_m$ large such that
(1) $\frac2{N_m}\Pi_{N_m}(\alpha_m,\beta_m)\ge2c_*$;
(2) $\|\alpha_m\|+\|\beta_m\|\le2^{-m}$, and the Hilbert–Schmidt norms of $T_{\alpha_m,\beta_l}$ and $T_{\alpha_l,\beta_m}$, $l<m$, are at most $4^{-m}$;
(3) $\|T_mT_l^*\|+\|T_m^*T_l\|\le16^{-m}$ for $l<m$;
(4) $|(D_N(\Phi T_m\Phi^*)1,1)|\le2^{-m}$ for $1\le N\le N_{m-1}$, and $N_m\ge2^m$, $N_m>N_{m-1}$.
*This is possible.* (1): $\nu(\mathbb T\setminus Z)=0$, inner regularity and monotone convergence. (2): the norms are at most $\frac C{d_m}\|\alpha_m\|\|\beta_l\|$ and $\frac C{d_m}\|\alpha_l\|\|\beta_m\|$; use (6.5.2). (3), (4): $T_m=\mathbf 1_{K_m}T_{\alpha^{(j_m)},\beta^{(j_m)}}\mathbf 1_{K_m}$, so $\|T_m\|\le C_0$ and $\|T_mf\|+\|T_m^*f\|\le2C_0\|\mathbf 1_{\mathcal G_{j_m}}f\|$, which tends to $0$ as $j_m\to\infty$ for every $f\in L^2(\nu)$, uniformly in the choice of $K_m$ and uniformly for $f$ in a compact set; the operators $T_l$ are compact.

**6.5.4. The operator.** Let $\alpha^{[M]}=\sum_{m\le M}\alpha_m$, $\beta^{[M]}=\sum_{m\le M}\beta_m$, $T^{(M)}=T_{\alpha^{[M]},\beta^{[M]}}=\sum_{m\le M}T_m+\sum_{l\ne m;\,l,m\le M}T_{\alpha_l,\beta_m}$. (The closed supports of $\alpha^{[M]}$ and $\beta^{[M]}$ are disjoint.) By (3), $\|T_m\|\le C_0$ and the lemma of Cotlar and Stein the first sum converges strongly to a bounded operator as $M\to\infty$; by (2) the second one converges in the Hilbert–Schmidt norm. So $T^{(M)}\to T$ strongly. By (2) $\alpha^{[M]}\to\alpha$, $\beta^{[M]}\to\beta$ in $L^2(\nu)$, and Lemma 6.3 (a) gives $TM-MT=i(\cdot,\alpha e_{-1})\beta$. *Let $X=\Phi T\Phi^*$.* By Lemma 6.3 (b) $\operatorname{rank}(XU-UX)\le3$.

*The averages.* Let $N=N_m$ and $X^{(m)}=\Phi T^{(m)}\Phi^*$. By Lemma 6.3 (c), positivity and (1)
$$-\operatorname{Im}(D_N(X^{(m)})1,1)\ge\frac2N\Pi_N(\alpha_m,\beta_m)-\frac2N\Pi_1(\alpha^{[m]},\beta^{[m]})\ge2c_*-\frac1{2N_m}.$$
$X-X^{(m)}$ is the sum of the operators $\Phi T_l\Phi^*$, $l>m$, and of operators with the sum of Hilbert–Schmidt norms at most $\sum_{l>m}2l4^{-l}$. By (4) $|(D_{N_m}(\Phi T_l\Phi^*)1,1)|\le2^{-l}$ for $l>m$. Hence $\liminf_{m\to\infty}-\operatorname{Im}(D_{N_m}(X)1,1)\ge2c_*>0$, and $D_N(X)$ does not tend weakly to $0$. So (b) implies (c). Since (c) ⟹ (d) ⟹ (a) is proved in Section 4 and (a) ⟹ (b) is trivial, the equivalence of (a)–(d) is proved.

**Remark 6.7 (larger ranks).** Let $\mu$ be singular without atoms and let $X$ be bounded with $\operatorname{rank}(XU-UX)=3$, so $XU-UX$ has a kernel $\sum_{i=1}^3b^i(x)a^i(y)$ with $a^i,b^i\in L^2(\mu)$. For $r>3$ let $F_1,F_2$ be disjoint compact sets of positive measure, and let $g_\nu$, $h_\nu$, $1\le\nu\le r-3$, be bounded functions supported in $F_1$, $F_2$ such that $b^1,b^2,b^3,g_1,\dots,g_{r-3}$ and also $a^1,a^2,a^3,h_1,\dots,h_{r-3}$ are linearly independent. Add to $X$ the Hilbert–Schmidt operator with the kernel $\sum_\nu\frac{g_\nu(x)h_\nu(y)}{z_y-z_x}$. The rank of the commutator becomes $r$. By (3.3), which holds in the same way for $W_N^\pm$, the limit behaviour of the averages does not change.

*Ranks in Theorem A.* If $\mu$ is singular without atoms and does not satisfy (c), the operator of 6.5.4 has a commutator of rank exactly three, by Bessonov's theorem. With Remark 6.7 we get every rank $r\ge3$. This completes the proof of Theorem A. ∎

**6.8. Proof of Corollary A′.** We may assume that $\mathcal H_i$ is a reducing subspace of the multiplication by $z$ on $L^2(\mu_i;\ell^2)$ and extend $X$ by zero. Let $\mu_1'$, $\mu_2'$ be the restrictions of $\mu_1$, $\mu_2$ to the complement of the set in the definition of $\mu_{12}$. Then $\mu_1',\mu_2',\mu_{12}$ are mutually singular, and $\mu_i$ is equivalent to $\mu_i'+\mu_{12}$. The multiplication with the square root of a density is a unitary map that commutes with the multiplication by $z$. So it is enough to consider matrix entries, that is, bounded operators $X:L^2(\nu_1)\to L^2(\nu_2)$ with $\nu_1\in\{\mu_1',\mu_{12}\}$, $\nu_2\in\{\mu_2',\mu_{12}\}$. If $\nu_1\perp\nu_2$, every weak limit point $Y$ of the averages of $U_2^{\pm n}XU_1^{\mp n}$ satisfies $YU_1=U_2Y$, hence $Y=0$, so the averages tend to $0$. If $\nu_1=\nu_2=\mu_{12}$, use Theorem A. Conversely, if $\mu_{12}\ne0$ does not satisfy (c), then $L^2(\mu_{12})$ is unitarily equivalent to reducing subspaces of $U_1$ and of $U_2$, and Theorem A (b) ⟹ (c) gives an operator between these subspaces; extend it by zero. ∎

**6.9. Proof of Corollary A″.** (i) *Clusters.* Let $\varepsilon\in(0,1)$, $c\ge1$, and let $q\ge3$ be an integer with $2^{-q}\cdot4\pi\le\varepsilon$, $2^{q}\ge c$. For large $N$ let $2^n\le N<2^{n+1}$. The probability that $\xi_j\ne0$ for some $j$ with $n-q<j\le n+q$ is at most $\sum_{n-q<j\le n+q}\eta_j$, which tends to $0$. If all these $\xi_j$ vanish, the point $2\pi\sum\xi_j2^{-j}$ belongs to one of the closed intervals of length $2\pi2^{-n-q}\le\varepsilon/N$ whose left end points are the numbers $2\pi m2^{-(n-q)}$, $m\in\mathbb Z$. The mutual distances of these intervals are at least $2\pi2^{-(n-q)}-2\pi2^{-n-q}\ge\pi2^{q-n}\ge c/N$. So (d) holds. The measure has no atoms, since $\sup_{\omega}\prod_jP(\xi_j=\omega_j)=\prod(1-\eta_j)=0$ and a point has at most two binary expansions; it is singular, because by Theorem A measures with an absolutely continuous part do not satisfy (d) (or by Kakutani's theorem).
(ii) Let $R_r(x)=\mu(B(x,2r))/\mu(B(x,r))$ for $x\in\operatorname{supp}\mu$, $0<r\le1$. *For $t\ge1$, $\mu\{R_r>t\}\le\frac{11}t\mu(\mathbb T)$.* Let $\mathcal D_r$ be the partition of $\mathbb T$ into half-open arcs of length $\frac{2\pi}{M}$, $M=\lceil4\pi/r\rceil$; their length is between $\frac25r$ and $\frac12r$. If $x\in I\in\mathcal D_r$, then $I\subset B(x,r)$ and $B(x,2r)\subset I^*$, the union of $I$ and the $5$ neighbouring arcs on each side. If $R_r(x)>t$, then $\mu(I)\le\mu(B(x,r))<\frac1t\mu(I^*)$. So $\mu\{R_r>t\}\le\sum_{\mu(I)<\mu(I^*)/t}\mu(I)\le\frac1t\sum_I\mu(I^*)\le\frac{11}t\mu(\mathbb T)$. Hence $\int\log R_r\,d\mu=\int_0^\infty\mu\{\log R_r>s\}ds$ with $\mu\{\log R_r>s\}\le11e^{-s}\mu(\mathbb T)$, and by (c) the integrand tends to $0$ for every $s>0$; so $\int\log R_r\,d\mu\to0$ as $r\to0$. For $r=2^{-n}$, $\log\frac{\mu(B(x,1))}{\mu(B(x,2^{-n}))}=\sum_{i=1}^{n}\log R_{2^{-i}}(x)$; integrate, divide by $n$. ($\int\log\frac1{\mu(B(x,1))}d\mu$ is finite, since $\mu(B(x,1))$ is bounded from below on $\operatorname{supp}\mu$.) If the $\liminf$ in the corollary is larger than $a>0$ on a set of positive measure, then by Fatou's lemma $\liminf\frac1n\int\log\frac1{\mu(B(x,2^{-n}))}d\mu>0$ (the functions are bounded from below by $-\frac1n\log^+\mu(\mathbb T)$), so (c) fails; now use Theorem A. ∎

## 7. Theorem B: the measure and the form of the operator

In Sections 7–12 $\delta\in(0,\frac1{100})$ is a small number, and $C$ denotes absolute constants, in particular independent of $\delta$; $C_\delta$ may depend on $\delta$. At the end $\delta$ is fixed so small that finitely many inequalities of the form $C\delta\le\frac12$ hold. "$A=O(B)$" means $|A|\le CB$.

**7.1. The tree.** $\Omega=\{0,1\}^{\mathbb N}$ with the uniform product probability $P$; $\omega_1,\omega_2,\dots$ are the digits of $\omega$; $\mathbb E_m$ is the conditional expectation with respect to $\omega_1,\dots,\omega_m$ ($\mathbb E_0$ is the mean), and $(F)_m=\mathbb E_mF-\mathbb E_{m-1}F$ for bounded $F$, $m\ge1$. For a finite word $v$ let $C_v$ be the cell of all $\omega$ that begin with $v$; $P(C_v)=2^{-|v|}$. $C_m(\omega)$ is the cell of level $m$ that contains $\omega$, and $\operatorname{osc}_mF(\omega)$ is the oscillation of $F$ on $C_m(\omega)$. We have $|(F)_m|\le\operatorname{osc}_{m-1}F$. For $\omega\ne\omega'$ let $\ell(\omega,\omega')$ be the first place where they differ. Let
$$\lambda=\tfrac14\delta^2,\qquad d=\tfrac12\delta,\qquad 0<\lambda_1<\lambda_0\le\tfrac1{16}\delta^4\ \text{ with }\ \frac{\log(\lambda\lambda_0)}{\log(\lambda\lambda_1)}\notin\mathbb Q .$$
Put $\varrho_0=d$, $\varrho_\ell=\lambda\varrho_{\ell-1}$ for odd $\ell$ and $\varrho_\ell=\lambda_{\omega_\ell}\varrho_{\ell-1}$ for even $\ell$, and
$$x(\omega)=\sum_{\ell\ge1}\omega_\ell\,\varrho_{\ell-1}(\omega),\qquad\kappa_\ell=2^{\ell-1}\varrho_{\ell-1},\qquad\theta_\ell=\omega_\ell-\tfrac12 .$$
$\varrho_{\ell-1}$ and $\kappa_\ell$ depend on $\omega_1,\dots,\omega_{\ell-1}$ only. A cell $C_v$ with $|v|=\ell-1$ is divided at the level $\ell$ into two cells whose images under $x$ have a distance close to $\varrho_v:=\varrho_{\ell-1}$ and diameters at most $\frac{11}{10}\lambda\varrho_v$. So $x$ is injective, $0\le x\le2d\le\frac1{100}$. *Let $\mu$ be the law of $e^{ix(\omega)}$.* It has no atoms, and it is singular, because $x(\Omega)$ is covered for every $m$ by $2^{2m}$ intervals of total length at most $2d(2\lambda)^m(\lambda_0+\lambda_1)^m$. We identify $L^2(\mu)$ with $L^2(P)$; $U$ is the multiplication by $z_\omega=e^{ix(\omega)}$.

*Sizes.* $\kappa_{\ell+1}=\frac{\delta^2}2\kappa_\ell$ for odd $\ell$ and $\kappa_{\ell+1}\le\frac{\delta^4}8\kappa_\ell$ for even $\ell$. Hence for $j>\ell$
$$\kappa_j^{1/2}\le\delta^{j-\ell}\kappa_\ell^{1/2},\qquad\text{and}\quad\kappa_j^{1/2}\le\delta^{j-\ell+1}\kappa_\ell^{1/2}\ \text{ if }\ell\text{ is even or }j\ge\ell+2. \tag{7.1}$$
*The denominator.* Let $D(\omega,\omega')=2\sin\frac{x(\omega)-x(\omega')}2$. If $\ell(\omega,\omega')=\ell$ and $\sigma=\omega_\ell-\omega'_\ell\in\{\pm1\}$, we write $\frac1{D(\omega,\omega')}=\frac\sigma{\varrho_{\ell-1}}(1+e(\omega,\omega'))$. As $t=x(\omega)-x(\omega')$ satisfies $|t-\sigma\varrho_{\ell-1}|\le\frac{\delta^2}3\varrho_{\ell-1}$ and $\varrho_{\ell-1}\le\frac\delta2$, we have $|e|\le\delta^2$. The function $\varrho/(2\sin\frac t2)$ has on $\frac\varrho2\le|t|\le2\varrho$ first and second derivatives of the orders $\varrho^{-1}$, $\varrho^{-2}$, and the image under $x$ of a cell of level $i\ge\ell$ in $C_{\ell-1}(\omega)$ has the diameter $\le2\varrho_{\ell-1}\delta^{2(i-\ell+1)}$. So for $i,i'\ge\ell$, if $\bar\omega\in C_i(\omega)$, $\bar\omega'\in C_{i'}(\omega')$,
$$|e(\omega,\omega')-e(\bar\omega,\omega')|\le C\delta^{2(i-\ell+1)},\qquad|e(\omega,\omega')-e(\bar\omega,\omega')-e(\omega,\bar\omega')+e(\bar\omega,\bar\omega')|\le C\delta^{2(i-\ell+1)+2(i'-\ell+1)}. \tag{7.2}$$

**7.2. The kernel.** For a function $f$ on $\Omega$ we write $\Delta f=f(\omega)-f(\omega')$. Let $a_1=\sum_{\ell\text{ odd}}\kappa_\ell^{1/2}\theta_\ell$; the series converges uniformly. We look for bounded real functions $p$ and $c$ on $\Omega$, put $q=p-\frac{2\sqrt2}\delta a_1$ and consider
$$k(\omega,\omega')=c(\omega')-c(\omega)+p(\omega)\bigl(q(\omega')-q(\omega)\bigr)=-\tfrac12\Delta p\,\Delta q-S(\omega,\omega'),\qquad S=\Delta c+\tfrac12\bigl(p(\omega)+p(\omega')\bigr)\Delta q . \tag{7.3}$$
Since $k(\omega,\omega')=c(\omega')-(c+pq)(\omega)+p(\omega)q(\omega')$, $k$ has rank at most three. $\Delta p\,\Delta q$ is symmetric and $S$ is antisymmetric in $(\omega,\omega')$. The operator $X_0$ will have the kernel $k/D$, and $X_0=X_s+X_a$, where the kernel $\mathcal K_s=-\frac12\Delta p\Delta q/D$ is antisymmetric and the kernel $\mathcal K_a=-S/D$ is symmetric. $p$ is chosen in Section 8 such that "$\int\mathcal K_s(\omega,\omega')dP(\omega')=0$", and $c$ in Section 11 such that $\int\mathcal K_a(\omega,\omega')dP(\omega')$ is cancelled as far as possible.
If $\ell(\omega,\omega')=\ell$, then both points belong to the same cell of level $\ell-1$. So for a bounded symmetric function $h(\omega,\omega')$
$$\mathbb E_{\ell-1}\int_{\ell(\omega,\omega')=\ell}\frac{h(\omega,\omega')}{D(\omega,\omega')}dP(\omega')=0 . \tag{7.5}$$

## 8. The functions $p$ and $q$

**8.1. Spaces.** A bounded function $F$ of $\omega_1,\dots,\omega_m$ with $\mathbb E_{m-1}F=0$ changes its sign if $\omega_m$ is replaced by $1-\omega_m$. (8.1) Let $\mathcal G$ be the Banach space of the sequences $g=(g_m)_{m\ge1}$ of such functions with $\|g\|=\sup_{m,\omega}|g_m|/\gamma_m<\infty$; we identify $g$ with the function $\sum g_m$. Let $\mathcal F$ be the space of the sequences $f=(f_m)$ of such functions with $\|f\|=\sup|f_m|<\infty$. From (7.1), for $j>\ell$,
$$\kappa_\ell^{-1/2}\gamma_j\le \varpi_{\ell j}:=\begin{cases}1,&\ell\text{ odd},\ j=\ell+1,\\\delta^{j-\ell}&\text{otherwise,}\end{cases}\qquad\kappa_\ell^{-1/2}\gamma_\ell\le \varpi_{\ell\ell}:=\begin{cases}1,&\ell\text{ odd},\\2/\delta,&\ell\text{ even.}\end{cases} \tag{8.2}$$
(For $j\ge\ell+2$, or $j=\ell+1$ and $\ell$ even, $\gamma_j=\kappa_{j'}^{1/2}$ with an odd $j'\in\{j-1,j\}$, $j'>\ell$, and $j'\ge\ell+2$ if $\ell$ is odd.)

**8.2. The equation.** We write $p=-\frac\delta{\sqrt2}g$ with $g\in\mathcal G$. Then
$$\Delta p\,\Delta q=(\Delta p)^2-\tfrac{2\sqrt2}\delta\Delta a_1\Delta p=\tfrac{\delta^2}2(\Delta g)^2+2\Delta a_1\Delta g. \tag{8.2a}$$
For $g,h\in\mathcal G$ and $\ell\ge1$ let
$$t_\ell[g](\omega)=2\int_{\ell(\omega,\omega')=\ell}\frac{\Delta a_1\Delta g}DdP(\omega'),\qquad b_\ell[g,h](\omega)=\frac{\delta^2}2\int_{\ell(\omega,\omega')=\ell}\frac{\Delta g\Delta h}DdP(\omega'),$$
$(\mathsf Lg)_m=\sum_{\ell\le m}(t_\ell[g])_m$ and $(\mathsf B(g,h))_m=\sum_{\ell\le m}(b_\ell[g,h])_m$. By (7.5) $\mathbb E_{\ell-1}t_\ell[g]=\mathbb E_{\ell-1}b_\ell[g,h]=0$. The main parts will be, with $\sigma_m=2\theta_m$,
$$(\mathsf L_0g)_m=\begin{cases}2\kappa_m^{-1/2}g_m&(m\text{ odd}),\\\kappa_{m-1}^{-1/2}g_m&(m\text{ even}),\end{cases}\qquad(\mathsf B_0(g,h))_m=\begin{cases}0&(m\text{ odd}),\\2\sigma_m\kappa_{m-1}^{-1}g_mh_m&(m\text{ even}).\end{cases}$$
$\sigma_mg_mh_m$ changes its sign with $\omega_m$, as it should; $\|\mathsf B_0(g,h)\|\le2\|g\|\|h\|$.

> **Proposition 8.3.** If $\delta$ is small enough, there is $g=\sum g_m\in\mathcal G$, $\|g\|\le1$, with
> (i) $g_m=-\kappa_{m-1}^{1/2}\theta_m+O(\delta\gamma_m)$ for even $m$ and $g_m=O(\delta\gamma_m)$ for odd $m$;
> (ii) $\mathsf Lg+\mathsf B(g,g)=0$, that is $\sum_{\ell\le m}\bigl(\int_{\ell(\omega,\omega')=\ell}\frac{\Delta p\Delta q}D\,dP(\omega')\bigr)_m=0$ for all $m\ge1$;
> (iii) (locality) for a word $u$ of even length let $\kappa_u=2^{|u|}\varrho_u$ and $g^u_m(\zeta)=\kappa_u^{-1/2}g_{|u|+m}(u\zeta)$, $\bar\gamma_m(\zeta)=\kappa_u^{-1/2}\gamma_{|u|+m}(u\zeta)$; the latter does not depend on $u$. For words $u,u'$ of even length $|g^u_m-g^{u'}_m|\le C_\delta\delta^{m/2}\bar\gamma_m$.

By (i) and $\kappa_m=\frac{\delta^2}2\kappa_{m-1}$ for even $m$, $p_m=\kappa_m^{1/2}\theta_m+O(\delta\kappa_m^{1/2})$ for even $m$ and $p_m=O(\delta^2\kappa_m^{1/2})$ for odd $m$. (8.6)

**Lemma 8.1.** (a) Let $g\in\mathcal G$ have only one component $g_j$ different from zero, $|g_j|\le\gamma_j$. Then $|((\mathsf L-\mathsf L_0)g)_m|\le C\delta^{\max(1,|m-j|)}$ for all $m\ge1$. (b) If $g\in\mathcal G$, $\|g\|\le1$ and $\ell<m$, then $|(t_\ell[g])_m|\le C\delta^{m-\ell-1}$.

*Proof.* Fix $\ell\le j$ (for $\ell>j$, $\Delta g=0$ and $t_\ell[g]=0$). For given $\omega$ let $\langle\cdot\rangle$ be the mean over $\omega'\in\{\ell(\omega,\omega')=\ell\}$, a cell of measure $2^{-\ell}$; a prime denotes the value at $\omega'$. Let $\hat g=\kappa_\ell^{-1/2}g_j$, $\hat A=\kappa_\ell^{-1/2}\sum_{i>\ell}(a_1)_i$, $o_\ell=1$ for odd and $o_\ell=0$ for even $\ell$. Since $2\cdot2^{-\ell}/\varrho_{\ell-1}=\kappa_\ell^{-1}$ and $\Delta a_1=\kappa_\ell^{1/2}(\sigma o_\ell+\hat A-\hat A')$,
$$t_\ell[g]=\sigma\bigl\langle(\sigma o_\ell+\hat A-\hat A')(\hat g-\hat g')(1+e)\bigr\rangle,\qquad\sigma=2\theta_\ell(\omega). \tag{8.3}$$
By (7.1) the $i$th component of $\hat A$ is at most $\frac12\delta^{i-\ell+1}$, so
$$|\hat A|\le\delta^2,\qquad\operatorname{osc}_i\hat A\le2\delta^{i-\ell+2}\quad(i\ge\ell). \tag{8.4}$$
Let $\mathsf w(\omega)=\langle1+e\rangle$; by (7.2) $|\mathsf w-1|\le\delta^2$, $\operatorname{osc}_i\mathsf w\le C\delta^{2(i-\ell+1)}$. If $h$ is a function with $\mathbb E_{i-1}h=0$, $i>\ell$, $|h|\le q$, that depends on $\omega_1,\dots,\omega_i$, then $\langle h'\rangle=0$, and by (7.2)
$$|\langle h'e\rangle|\le Cq\,\delta^{2(i-\ell)},\qquad\operatorname{osc}_r\langle h'e\rangle\le Cq\,\delta^{2(i-\ell)+2(r-\ell+1)}\quad(r\ge\ell). \tag{8.5}$$
In particular $|\langle\hat A'e\rangle|\le C\delta^4$ and $\operatorname{osc}_r\langle\hat A'e\rangle\le C\delta^{4+2(r-\ell+1)}$. Let $\varpi=\varpi_{\ell j}$.

*Case $j=\ell$.* By (8.1) $\hat g'=-\hat g$, so $t_\ell[g]=2\sigma\hat g\{(\sigma o_\ell+\hat A)\mathsf w-\langle\hat A'e\rangle\}$. For $m=\ell$: $(t_\ell[g])_\ell=\mathbb E_\ell t_\ell[g]$ by (7.5), and as $\mathbb E_\ell\hat A=0$, it differs from $2o_\ell\hat g$ by at most $2\varpi(o_\ell\delta^2+C\delta^4)\le C\delta^2$. The term $2o_\ell\hat g$ is $(\mathsf L_0g)_\ell$ for odd $\ell$. For $m>\ell$: $|(t_\ell[g])_m|\le2\varpi\operatorname{osc}_{m-1}\{\dots\}\le C\varpi(o_\ell\delta^{2(m-\ell)}+\delta^{m-\ell+1})$, which is at most $C\delta^{m-\ell+1}$ for odd and at most $C\delta^{m-\ell}$ for even $\ell$.

*Case $j>\ell$.* Since $\langle\hat g'\rangle=\langle\hat A'\rangle=0$,
$$t_\ell[g]=o_\ell\hat g\mathsf w+\sigma\hat A\hat g\mathsf w-(o_\ell+\sigma\hat A)\langle\hat g'e\rangle-\sigma\hat g\langle\hat A'e\rangle+\sigma\langle\hat A'\hat g'(1+e)\rangle .$$
We estimate the $m$th component of each of the five terms, $m\ge\ell$. If $H$ is bounded and $m<j$, then $|(\hat gH)_m|\le2\varpi\operatorname{osc}_{j-1}H$, because $\mathbb E_{j-1}(\hat g\,\mathbb E_{j-1}H)=0$; if $m>j$, then $(\hat gH)_m=\hat g(H)_m$ is at most $\varpi\operatorname{osc}_{m-1}H$; if $m=j$, it is at most $2\varpi\sup|H|$. The factor $\sigma$ depends on $\omega_\ell$ only.
(1) $o_\ell\hat g\mathsf w$: at $m=j$ it is $o_\ell\hat g$ with an error at most $C\varpi\delta^2$; for $m<j$ at most $C\varpi\delta^{2(j-\ell)}$; for $m>j$ at most $C\varpi\delta^{2(m-\ell)}$.
(2) $\sigma\hat A\hat g\mathsf w$: at most $C\varpi\delta^{j-\ell+1}$ for $m<j$, $C\varpi\delta^2$ for $m=j$, $C\varpi\delta^{m-\ell+1}$ for $m>j$, by (8.4).
(3) By (8.5): at most $C\varpi\delta^{2(j-\ell)+(m-\ell)}$.
(4) At most $C\varpi\delta^{4+2(j-\ell)}$, $C\varpi\delta^4$, $C\varpi\delta^{4+2(m-\ell)}$ in the three cases.
(5) $\hat g'$ has mean zero on the cells of level $j-1$, so the term is at most $\varpi\operatorname{osc}_{j-1}(\hat A'(1+e))\le C\varpi\delta^{j-\ell+1}$, and for $m>\ell$ its $m$th component is, by (7.2), at most $C\varpi\delta^{j-\ell+1+2(m-\ell)}$.
So for $m\ne j$ the sum is at most $C\varpi\delta^{\max(j,m)-\ell+1}$, and for $m=j$ it is $o_\ell\hat g+O(\varpi\delta^2)$. If $\ell=j-1$ is odd, $o_\ell\hat g=\kappa_{j-1}^{-1/2}g_j=(\mathsf L_0g)_j$; for odd $\ell\le j-2$, $|o_\ell\hat g|\le\delta^{j-\ell}$.

(b) follows by summation over $j\ge\ell$: the case $j=\ell$ gives at most $C\delta^{m-\ell}$, the $j$ with $\ell<j<m$ give at most $C\delta^{m-\ell+1}\sum_j\varpi_{\ell j}$, $j=m$ gives at most $\varpi_{\ell m}+C\delta^2\varpi_{\ell m}\le2\delta^{m-\ell-1}$, and the $j>m$ give at most $C\sum_{j>m}\delta^{j-\ell+1}$. For (a) we add the estimates over $\ell\le\min(j,m)$: the terms with $\ell<j$ give at most $C\delta^{j-m+1}$ for $m<j$, $C\delta^2$ for $m=j$ (after subtraction of $\mathsf L_0g$), $C\delta^{m-j+2}$ for $m>j$; the term with $\ell=j$ gives at most $C\delta^{\max(1,m-j)}$, $m\ge j$. ∎

**Lemma 8.2.** Let $\|g\|\le1$ and let $h$ have only one component $h_j$, $|h_j|\le\gamma_j$. Then $|(\mathsf B(g,h)-\mathsf B_0(g,h))_m|\le C\delta^{\max(1,|m-j|)}$. If $\|g\|,\|h\|\le1$ and $\ell<m$, then $|(b_\ell[g,h])_m|\le C\delta^{m-\ell}$.

*Proof.* As in (8.3), $b_\ell[g,h]=\frac{\delta^2}4\sigma\langle\Delta\hat g\,\Delta\hat h\,(1+e)\rangle$, where the hat is the factor $\kappa_\ell^{-1/2}$. Let $\ell\le j$ (otherwise $b_\ell[g,h]=0$), $\varpi_{\ell j}$ as in (8.2), $\nu=1$ for odd and $\nu=\delta^{-1}$ for even $\ell$. Let $\hat G=\sum_{i>\ell}\hat g_i$ and $H(\omega,\omega')=\Delta\hat g\,(1+e)=(2\hat g_\ell(\omega)+\hat G(\omega)-\hat G(\omega'))(1+e)$. By (8.2) $|\hat g_\ell|\le2\nu$, and for odd $\ell$ $|\hat G|\le2$, $\operatorname{osc}_i\hat G\le C\delta^{i-\ell}$, for even $\ell$ $|\hat G|\le2\delta$, $\operatorname{osc}_i\hat G\le C\delta^{i-\ell+1}$ $(i\ge\ell)$. With (7.2): $|H|\le C\nu$; the oscillation of $H$ in $\omega$, or in $\omega'$, over cells of level $i\ge\ell$ is at most $C\delta^{i-\ell}$ for odd and at most $C\delta^{i-\ell+1}$ for even $\ell$; the mixed second differences over cells of the levels $i$ and $i'$ are at most $C\delta^{(i-\ell)+(i'-\ell)+1}$.
*Case $j=\ell$.* $\Delta\hat h=2\hat h_\ell(\omega)$ and $b_\ell[g,h]=\frac{\delta^2}2\sigma\hat h_\ell\langle H\rangle$, $\langle H\rangle=(2\hat g_\ell+\hat G)\mathsf w-\langle\hat G'e\rangle$. At $m=\ell$ this is $\delta^2\sigma\hat g_\ell\hat h_\ell$ with an error at most $C\delta^2\nu(\nu\delta^2+\delta^2)\le C\delta^2$ (as $\mathbb E_\ell\hat G=0$); for even $\ell$ the main term is $(\mathsf B_0(g,h))_\ell$, for odd $\ell$ it is $O(\delta^2)$. For $m>\ell$ the $m$th component is at most $C\delta^2\nu\operatorname{osc}_{m-1}\langle H\rangle\le C\delta^{m-\ell+1}$ in both cases.
*Case $j>\ell$.* $b_\ell[g,h]=\frac{\delta^2}4\sigma\bigl(\hat h\langle H\rangle-\langle\hat h'H\rangle\bigr)$. As in the proof of Lemma 8.1 the $m$th component of $\hat h\langle H\rangle$ is at most $2\varpi_{\ell j}\operatorname{osc}_{j-1}\langle H\rangle$ for $m<j$, $2\varpi_{\ell j}\sup|\langle H\rangle|\le C$ for $m=j$ (because $\varpi_{\ell j}\nu\le1$), $\varpi_{\ell j}\operatorname{osc}_{m-1}\langle H\rangle$ for $m>j$; and, as $\hat h'$ has mean zero on the cells of level $j-1$, $|\langle\hat h'H\rangle|\le C\varpi_{\ell j}\delta^{j-1-\ell}$, and for $m>\ell$ its $m$th component is at most $C\varpi_{\ell j}\delta^{(j-1-\ell)+(m-1-\ell)+1}$. With the factor $\delta^2$ we get at most $C\delta^{\max(j,m)-\ell+1}$ for $m\ne j$ and $C\delta^2\varpi_{\ell j}\nu$ for $m=j$. Addition over $\ell\le\min(j,m)$ gives the first assertion ($\sum_{\ell<j}\varpi_{\ell j}\nu\le C$). The second one follows by summation over $j$. ∎

**8.4. Existence.** Let $g^*_m=-\kappa_{m-1}^{1/2}\theta_m$ for even and $g_m^*=0$ for odd $m$. As $\sigma_m\theta_m^2=\frac12\theta_m$, for even $m$ $(\mathsf L_0g^*+\mathsf B_0(g^*,g^*))_m=-\theta_m+2\sigma_m\theta_m^2=0$. For $h\in\mathcal G$ let $\mathsf M_0h=\mathsf L_0h+2\mathsf B_0(g^*,h)$. Since $\sigma_m\theta_m=\frac12$, $(\mathsf M_0h)_m=\kappa_{m-1}^{-1/2}h_m-4\sigma_m\theta_m\kappa_{m-1}^{-1/2}h_m=-\kappa_{m-1}^{-1/2}h_m$ for even $m$, and $(\mathsf M_0h)_m=2\kappa_m^{-1/2}h_m$ for odd $m$. So $\|\mathsf M_0^{-1}\|\le1$. With $g=g^*+h$ the equation $\mathsf Lg+\mathsf B(g,g)=0$ is
$$\mathsf M_0h=-(\mathsf L-\mathsf L_0)(g^*+h)-(\mathsf B-\mathsf B_0)(g^*+h,g^*+h)-\mathsf B_0(h,h).$$
By Lemmas 8.1 and 8.2 the first two terms have norms at most $C\delta$ and Lipschitz constants at most $C\delta$ for $\|h\|\le\frac12$. So for small $\delta$ the right-hand side composed with $\mathsf M_0^{-1}$ is a contraction of a ball $\{\|h\|\le C\delta\}$. Its fixed point gives (i) and (ii), and $\|g\|\le\frac12+C\delta\le1$.

**8.5. Locality.** Let $|u|$ be even. The numbers $\bar\kappa_m(\zeta)=\kappa_{|u|+m}(u\zeta)/\kappa_u$, $\bar\varrho_m(\zeta)=\varrho_{|u|+m}(u\zeta)/\varrho_u$, $\bar\gamma_m(\zeta)=\kappa_u^{-1/2}\gamma_{|u|+m}(u\zeta)$ and the differences $\kappa_u^{-1/2}(a_1(u\zeta)-a_1(u\zeta'))$ do not depend on $u$, because $|u|$ is even. Also $x(u\zeta)-x(u\zeta')=\varrho_u(\bar x(\zeta)-\bar x(\zeta'))$ with a function $\bar x$ that does not depend on $u$. Let $\bar e$ be defined by $\frac1{\bar x(\zeta)-\bar x(\zeta')}=\frac\sigma{\bar\varrho_{\ell-1}}(1+\bar e)$ for $\ell(\zeta,\zeta')=\ell$; it satisfies the estimates of 7.1. The function $\frac t{2\sin(t/2)}-1$ is smooth, even and of the order $t^2$. So $e(u\zeta,u\zeta')-\bar e(\zeta,\zeta')$ is at most $C\varrho_u^2\bar\varrho_{\ell-1}^2\le C\delta^{4(\ell-1)}$, and it satisfies (7.2) with this additional factor. Let $\bar{\mathsf L}$, $\bar{\mathsf B}$, $\bar{\mathsf L}_0$, $\bar{\mathsf B}_0$ be defined as $\mathsf L$, $\mathsf B$, $\mathsf L_0$, $\mathsf B_0$, but with $\bar\kappa$, $\bar e$ and $\kappa_u^{-1/2}\Delta a_1$ in place of $\kappa$, $e$, $\Delta a_1$; they do not depend on $u$, and Lemmas 8.1 and 8.2 hold for them with the same proofs.

Consider (ii) with $|u|+m$ in place of $m$ at the point $u\zeta$. The terms with $\ell>|u|$ give $(\bar{\mathsf L}g^u+\bar{\mathsf B}(g^u,g^u))_m+q_m$, where $q_m$ comes from $e-\bar e$; by the additional factor and the estimates in the proofs of Lemmas 8.1 and 8.2, $|q_m|\le C_\delta\sum_{\ell\le m}\delta^{4(\ell-1)}\delta^{m-\ell}\le C_\delta\delta^m$. The terms with $\ell\le|u|$ are together at most $C\sum_{\ell\le|u|}\delta^{|u|+m-\ell-1}\le C_\delta\delta^m$, by Lemma 8.1 (b) and the second part of Lemma 8.2. So $\bar{\mathsf L}g^u+\bar{\mathsf B}(g^u,g^u)=\rho^u$ with $|\rho^u_m|\le C_\delta\delta^m$. For two words $u,u'$ of even length $h=g^u-g^{u'}$ satisfies
$$\bar{\mathsf L}h+\bar{\mathsf B}(g^u+g^{u'},h)=\rho^u-\rho^{u'} .$$
By (i) $g^u+g^{u'}=2\bar g^*+O(\delta)$ in the norm of $\mathcal G$, where $\bar g^*_m=-\bar\kappa_{m-1}^{1/2}\theta_m$ for even and $\bar g_m^*=0$ for odd $m$. So $\bar{\mathsf L}_0h+2\bar{\mathsf B}_0(\bar g^*,h)$, whose $m$th component is $-\bar\kappa_{m-1}^{-1/2}h_m$ for even and $2\bar\kappa_m^{-1/2}h_m$ for odd $m$, is $\rho^u-\rho^{u'}$ plus terms whose $m$th component is at most $C\sum_j\delta^{\max(1,|m-j|)}\sup|h_j|/\bar\gamma_j$, by Lemmas 8.1 and 8.2. Let $\epsilon>0$, $R_m=\delta^{m/2}+\epsilon$ and $Q=\sup_m\sup|h_m|/(\bar\gamma_mR_m)$, which is finite. Since $R_j\le\delta^{-|m-j|/2}R_m$ and $\sum_j\delta^{\max(1,|m-j|)-|m-j|/2}\le C\delta^{1/2}$, we get $\sup|h_m|/\bar\gamma_m\le(C_\delta+C\delta^{1/2}Q)R_m$. So $Q\le2C_\delta$ for small $\delta$, and $\epsilon\to0$ gives (iii). ∎

*Consequence.* If $v=us$, $v'=u's$ with even $|u|,|u'|$, then for all $\zeta,\zeta'$, with $\kappa_v=2^{|v|}\varrho_v$,
$$\bigl|\kappa_v^{-1/2}(g(v\zeta)-g(v\zeta'))-\kappa_{v'}^{-1/2}(g(v'\zeta)-g(v'\zeta'))\bigr|\le C_\delta\,\delta^{|s|/2}, \tag{8.7}$$
because the left-hand side is at most $(\kappa_u/\kappa_v)^{1/2}\sum_{m>|s|}\bigl(|g_m^u-g_m^{u'}|(s\zeta)+|g_m^u-g_m^{u'}|(s\zeta')\bigr)$, $\kappa_u/\kappa_v$ depends only on $s$, and $(\kappa_u/\kappa_v)^{1/2}\sum_{m>|s|}\bar\gamma_m(s\,\cdot)\le C_\delta$ by (8.2).

## 9. Two lemmas on boundedness; the operator $X_s$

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

**Lemma 9.2.** Let $\mathcal K$ be a real function on $\{\omega\ne\omega'\}$ with $\mathcal K(\omega,\omega')=\mathcal K(\omega',\omega)$ and (9.1), let $X_n$ be the integral operator with the kernel $\mathcal K\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$ and $s_n=X_n\mathbf 1$. If $\mathbb E_0s_n=0$, $(s_n)_m=0$ for $1\le m<n$ and $|(s_n)_n|\le A$ for all $n\ge1$, then $\|X_n\|\le CA$, and $X_n$ converges in the weak operator topology to an operator $X$ with $X^{\mathsf t}=X$ and, for functions $f,h$ of the first $j$ digits, $j\ge1$,
$$(Xf,\bar h)=\iint_{\ell(\omega,\omega')\le j}\mathcal K(\omega,\omega')f(\omega')h(\omega)\,dPdP-\int fh\,s_j\,dP. \tag{9.3}$$

*Proof.* We follow the proof of Lemma 9.1; now $X_n^{\mathsf t}=X_n$. (9.2) holds. For $l=m=0$ we have $(X_nf_0,h_0)=f_0h_0\,\mathbb E_0s_n=0$. For $l<m$ the first part of $(X_nf_l,h_m)$ is estimated as there. The second parts give $\sum_{l<m}(f_ls_n,h_m)=((\mathbb E_{m-1}f)(s_n)_m,h_m)$, which is $0$ for $m<n$ and at most $CA\delta^{m-n}\|f\|\|h_m\|$ for $m\ge n$ (for $m>n$ by (9.2), with $\delta^{m-1-n}$, which is enough). For $l>m$ use the symmetry. For $l=m\ge1$ the pairs with $\ell(\omega,\omega')\le m$ are treated as there. The pairs with $m<\ell(\omega,\omega')\le n$ lie in one cell $C''$ of level $m$; they contribute $\sum_{C''}f_mh_m|_{C''}\int_{C''}(s_n-s_m)dP$. For $n>m$ we have $\mathbb E_ms_n=0$ and $\mathbb E_ms_m=(s_m)_m$, so this is $-\int f_mh_m(s_m)_mdP$, at most $A\|f_m\|\|h_m\|$. This gives the norm. If $f,h$ depend on the first $j$ digits and $n>j$, the pairs with $j<\ell(\omega,\omega')\le n$ contribute in the same way $\int fh\,\mathbb E_j(s_n-s_j)\,dP=-\int fh\,s_j\,dP$. So $(X_nf,\bar h)$ does not depend on $n>j$, which gives the convergence and (9.3). ∎

**9.3. The operator $X_s$.** Let $\mathcal K_s=-\frac12\Delta p\Delta q/D$, and let $\ell(\omega,\omega')=\ell$. By (7.1) and (8.2): $|\Delta a_1|\le2\kappa_\ell^{1/2}$ for odd and $\le2\delta^2\kappa_\ell^{1/2}$ for even $\ell$; $|\Delta g|\le5\kappa_\ell^{1/2}$ for odd and $\le5\delta^{-1}\kappa_\ell^{1/2}$ for even $\ell$. If $m\ge\ell$, then $\operatorname{osc}_ma_1\le C\delta^{m-\ell+1}\kappa_\ell^{1/2}$ and $\operatorname{osc}_mg\le2\sum_{j>m}\gamma_j\le C\delta^{m-\ell}\kappa_\ell^{1/2}$ on $C_\ell(\omega)$ and $C_\ell(\omega')$. So by (8.2a) $|\Delta p\Delta q|\le C\kappa_\ell$, and the oscillation of $\Delta p\Delta q$ in one variable over a cell of level $m$ is at most $C\kappa_\ell\delta^{m-\ell}$ (note $\delta^2|\Delta g|\operatorname{osc}_mg\le C\delta^{m-\ell+1}\kappa_\ell$). Since $|D|\ge\frac12\varrho_{\ell-1}$ and $\kappa_\ell/\varrho_{\ell-1}=2^{\ell-1}$, (9.1) follows with an absolute constant $A$; for $1/D$ use (7.2). Moreover $s_n=-\frac12\sum_{\ell\le n}(t_\ell[g]+b_\ell[g,g])$, and by (7.5) and Proposition 8.3 (ii) $(s_n)_m=0$ for $1\le m\le n$. So Lemma 9.1 gives a bounded operator $X_s$ on $L^2(\mu)$ with $X_s^{\mathsf t}=-X_s$.

*Commutators.* Let $k'$ be a bounded function, let $\mathcal K=k'/D$ be a kernel as in Lemma 9.1 or 9.2 and $X=\lim X_n$. As $z_{\omega'}-z_\omega=-ie^{i(x(\omega)+x(\omega'))/2}D(\omega,\omega')$, $X_nU-UX_n$ is the integral operator with the kernel $-ie^{i(x(\omega)+x(\omega'))/2}k'(\omega,\omega')\mathbf 1_{\{\ell(\omega,\omega')\le n\}}$. These kernels are uniformly bounded and converge almost everywhere. So
$$XU-UX=\text{the integral operator with the kernel }-ie^{i(x(\omega)+x(\omega'))/2}\,k'(\omega,\omega'). \tag{9.4}$$

## 10. The averages of $X_s$

**10.1. The kernel of $D_N(X_s)$.** Let $k_s=-\frac12\Delta p\Delta q$ and $K_s=X_sU-UX_s$. From $U^{j+1}X_sU^{-j-1}-U^jX_sU^{-j}=-U^jK_sU^{-j-1}$ we get $D_N(X_s)=-\frac1N\sum_{n=1}^N\sum_{j=-n}^{n-1}U^jK_sU^{-j-1}$, so $D_N(X_s)$ is an integral operator with a bounded kernel, and by (9.4) and the computation in Section 3 this kernel is $i\,k_s(\omega,\omega')\,G_N(x(\omega)-x(\omega'))$ for $\omega\ne\omega'$.

**10.2. Claim.** There is a real number $c_s\ne0$ such that for every function $\varphi$ of finitely many digits
$$I_N(\varphi):=\iint k_s(\omega,\omega')G_N(x(\omega)-x(\omega'))\varphi(\omega)\,dPdP\longrightarrow c_s\int\varphi\,dP\qquad(N\to\infty). \tag{10.1}$$

*Size of the levels.* $|G_N(t)|\le C\min(N,\frac1{Nt^2})$. So the pairs with $\ell(\omega,\omega')=\ell$ contribute to $\int k_s\,G_N\,dP(\omega')$ at most $C\kappa_\ell2^{-\ell}\min(N,N^{-1}\varrho_{\ell-1}^{-2})\le C\min(N\varrho_{\ell-1},\frac1{N\varrho_{\ell-1}})$. (10.2) For every $\omega$ the sum over $\ell$ is at most $C$, since $\varrho_\ell\le\delta^2\varrho_{\ell-1}$, and the sum over $\ell\le m_0$ tends to $0$ as $N\to\infty$, for every $m_0$.

*A simpler kernel.* Let $\Gamma(u,\tau)=\frac{4\sin^2(u\tau/2)}{u\tau^2}$, $u>0$. For $|t|\le1$ we have $|G_N(t)-\frac{4\sin^2(Nt/2)}{Nt^2}|\le C\min(1,\frac1{N|t|})+\frac CN$, because $\sin\frac{(N+1)t}2=\sin\frac{Nt}2\cos\frac t2+\cos\frac{Nt}2\sin\frac t2$ and $\frac{\cos h}{\sin^2h}-\frac1{h^2}$ is bounded. If we replace $G_N(t)$ by $\frac{4\sin^2(Nt/2)}{Nt^2}$, the change of the contribution of the level $\ell$ is at most $C\varrho_{\ell-1}\min(1,\frac1{N\varrho_{\ell-1}})+\frac CN\varrho_{\ell-1}$, and the sum over $\ell$ is at most $C\frac{\log(N+1)}N$. For $t=\varrho_v\tau$ and $u=N\varrho_v$ we have $\varrho_v\frac{4\sin^2(Nt/2)}{Nt^2}=\Gamma(u,\tau)$.

*One cell.* Let $|v|=\ell-1$. For independent uniformly distributed $\zeta,\zeta'\in\Omega$ let $\mathbb E'$ be the mean and
$$k^v(\zeta,\zeta')=\kappa_v^{-1}k_s(v\zeta,v\zeta'),\quad\tau_v(\zeta,\zeta')=\varrho_v^{-1}(x(v\zeta)-x(v\zeta')),\quad\Psi_v(u)=\mathbb E'\bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}k^v\,\Gamma(u,\tau_v)\bigr].$$
$\tau_v$ depends only on $\zeta,\zeta'$ and the parity of $|v|$, and $|\tau_v|\in[1-\delta^2,1+\delta^2]$ if $\zeta_1\ne\zeta'_1$. Since $\kappa_v2^{-|v|}=\varrho_v$, we get for $\varphi$ depending on the first $m_0$ digits
$$I_N(\varphi)=\sum_{\ell>m_1}\mathbb E\bigl[\varphi(\omega)\,\Psi_{\omega_1\dots\omega_{\ell-1}}(N\varrho_{\ell-1}(\omega))\bigr]+o(1)\qquad(N\to\infty)\quad\text{for every }m_1\ge m_0. \tag{10.3}$$
By 9.3 and $|\Gamma(u,\tau)|\le C\min(u,\frac1u)$ we have $|\Psi_v(u)|\le C\min(u,\frac1u)$.

*Finite range.* Let $L$ be an even number. Every word $v$ with $|v|\ge L$ has the form $v=us$ with $|u|$ even and $|s|\in\{L,L+1\}$. Let $\Psi^s=\Psi_v$ for $v=s$ (that is, $u$ is empty). The function $\kappa_v^{-1/2}\Delta a_1$ depends only on $\zeta,\zeta'$ and the parity of $|v|$. So (8.2a) and (8.7) give, for $v=us$ as above,
$$|\Psi_v(r)-\Psi^s(r)|\le C_\delta\delta^{L/2}\min(r,\tfrac1r)\qquad(r>0).$$
For $\ell-1\in\{2i,2i+1\}$ the word $u$ consists of the first $2(i-\frac L2)$ digits. Let $\xi_r=\log\frac1{\lambda\lambda_{\omega_{2r}}}$ and $S_i=\xi_1+\dots+\xi_i$. Then $\varrho_{2i}=de^{-S_i}$ and $\varrho_{2i+1}=\lambda de^{-S_i}$. The $\xi_r$ are independent and take the two values $\log\frac1{\lambda\lambda_0}$, $\log\frac1{\lambda\lambda_1}$ with probability $\frac12$; by the choice of $\lambda_0,\lambda_1$ their distribution is not arithmetic. Put $q=i-\frac L2$ and take the mean over the digits with numbers larger than $2q$: with a continuous function $\Phi_L$ on $\mathbb R$, $|\Phi_L(y)|\le C_{\delta,L}e^{-|y|}$,
$$I_N(\varphi)=\sum_{q\ge q_1}\mathbb E\bigl[\varphi(\omega)\,\Phi_L(\log N-S_q)\bigr]+O(C_\delta\delta^{L/2}\sup|\varphi|)+o(1).$$
We take $q_1\ge m_0$ and condition on the first $2q_1$ digits. $\Phi_L$ is directly Riemann integrable, so by the renewal theorem (Feller, An Introduction to Probability Theory and Its Applications, Vol. II, 2nd ed., Section XI.1: for a non-arithmetic distribution on $(0,\infty)$ with finite mean and directly Riemann integrable $\Phi$, $\sum_{q\ge0}\mathbb E\Phi(y-S_q)\to\frac1{\mathbb E\xi}\int\Phi$ as $y\to\infty$)
$$\limsup_{N\to\infty}\Bigl|I_N(\varphi)-c_L\int\varphi\,dP\Bigr|\le C_\delta\delta^{L/2}\sup|\varphi|,\qquad c_L=\frac1{\mathbb E\xi_1}\int_{\mathbb R}\Phi_L(y)\,dy .$$
With $\varphi=1$ we see that $(c_L)$ is a Cauchy sequence as $L\to\infty$. Let $c_s$ be its limit. This proves (10.1), and it remains to show $c_s\ne0$.

*The value of $c_s$.* By the definition of $\Phi_L$, $\int\Phi_L\,dy$ is the mean, over uniformly distributed $s$ with $|s|=L$ and over uniformly distributed $s$ with $|s|=L+1$, of $\int_0^\infty\Psi^s(u)\frac{du}u$, the two means being added. For $\tau\ne0$, $\int_0^\infty\Gamma(u,\tau)\frac{du}u=\int_0^\infty\frac{4\sin^2(u\tau/2)}{u^2\tau^2}du=\frac\pi{|\tau|}$. So for every $v$, $\int_0^\infty\Psi_v(u)\frac{du}u=\pi\,\mathbb E'\bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}k^v/|\tau_v|\bigr]$. *Let $\ell=|v|+1$ be even.* By (8.6) and $|\frac{2\sqrt2}\delta\Delta a_1|\le C\delta\kappa_\ell^{1/2}$ we have $\Delta p=\kappa_\ell^{1/2}(\sigma+O(\delta))$ and $\Delta q=\kappa_\ell^{1/2}(\sigma+O(\delta))$, so $k^v=-\frac12+O(\delta)$ and the mean is $-\frac14+O(\delta)$. *Let $\ell$ be odd.* Then $\frac{\delta^2}2(\Delta g)^2=O(\delta^2\kappa_\ell)$ and $\kappa_\ell^{-1/2}\Delta a_1=\sigma+O(\delta^2)$; $\Delta g=2g_\ell(\omega)+\sum_{j>\ell}\Delta g_j$ with $|g_\ell|\le C\delta\kappa_\ell^{1/2}$ by Proposition 8.3 (i), and $\sigma\sum_{j>\ell}\Delta g_j$ has mean zero for given $\zeta_1,\zeta_1'$; as $|\tau_v|=1+O(\delta^2)$ and $|\Delta g|\le5\kappa_\ell^{1/2}$, the mean of $k^v/|\tau_v|$ is $O(\delta)$. So
$$c_s=\frac\pi{\mathbb E\xi_1}\Bigl(-\frac14+O(\delta)\Bigr)<0\qquad\text{for small }\delta . \tag{10.4}$$

**10.3. Conclusion.** Let $f,h$ be functions of the first $m_0$ digits. If $\ell(\omega,\omega')>m_0$, then $f(\omega')\overline{h(\omega)}=f(\omega)\overline{h(\omega)}$, and the pairs with $\ell(\omega,\omega')\le m_0$ do not matter in the limit by (10.2). So $(D_N(X_s)f,h)=i\iint k_sG_Nf(\omega')\overline{h(\omega)}\,dPdP\to ic_s\,(f,h)$. Since $\|D_N(X_s)\|\le2\|X_s\|$, $D_N(X_s)\to ic_s\,I$ weakly.
Let $N_\nu\to\infty$ be a sequence for which $W^-_{N_\nu}(X_s)$ converges weakly, to $Y$. Since $\|UW_N^-(X_s)U^{-1}-W_N^-(X_s)\|\le\frac2N\|X_s\|$, $Y$ commutes with $U$; so $Y$ is a multiplication operator and $Y^{\mathsf t}=Y$. From $(U^nXU^{-n})^{\mathsf t}=U^{-n}X^{\mathsf t}U^n$ we get $W_N^+(X_s)=-W_N^-(X_s)^{\mathsf t}$. So $W_{N_\nu}^+(X_s)\to-Y$, $D_{N_\nu}(X_s)\to2Y$ and $Y=\frac{ic_s}2I$. Every sequence has a subsequence of this kind. Hence
$$W_N^-(X_s)\to\tfrac{ic_s}2I,\qquad W_N^+(X_s)\to-\tfrac{ic_s}2I\qquad\text{weakly}. \tag{10.5}$$

## 11. The function $c$

Let $P_m=\mathbb E_mp$, $q_m=(q)_m$, $\sigma_m=2\theta_m$. For bounded functions $\psi_m$ of $\omega_1,\dots,\omega_m$, $m\ge0$, $\sup_{m,\omega}|\psi_m|<\infty$, let
$$c=-\sum_{j\ge1}P_{j-1}q_j+c^\circ,\qquad c^\circ=\sum_{j\ge1}\sigma_j\kappa_j\psi_{j-1},\qquad S(\omega,\omega')=\Delta c+\tfrac12(p(\omega)+p(\omega'))\Delta q .$$
The series converge uniformly, and $S$ is antisymmetric.

**11.1. Scaling.** Let $\ell(\omega,\omega')=\ell$ and $\hat p=\kappa_\ell^{-1/2}(p-P_{\ell-1})$, $\hat q_j=\kappa_\ell^{-1/2}q_j$, $\hat q=\sum_{j\ge\ell}\hat q_j$ on the cell of level $\ell-1$ that contains both points. In $\Delta c$ the terms with $j<\ell$ vanish and the term $j=\ell$ is $-P_{\ell-1}\Delta q_\ell$; in $\frac12(p+p')\Delta q$ we split off $P_{\ell-1}\Delta q=P_{\ell-1}\sum_{j\ge\ell}\Delta q_j$. So the large terms cancel and
$$\kappa_\ell^{-1}S=F_\ell+\Delta\hat c,\qquad F_\ell=\tfrac12(\hat p+\hat p')\Delta\hat q-\Delta\Bigl(\sum_{j>\ell}(\mathbb E_{j-1}\hat p)\,\hat q_j\Bigr),\qquad\hat c=\sum_{j\ge\ell}\hat c_j,\quad\hat c_j=\sigma_j\frac{\kappa_j}{\kappa_\ell}\psi_{j-1}. \tag{11.1}$$
The $j$th components of $\hat p$ and $\hat q$ are at most $C_\delta\delta^{j-\ell}$. Hence $|F_\ell|\le C_\delta$, the oscillation of $F_\ell$ in one variable over a cell of level $m\ge\ell$ is at most $C_\delta\delta^{m-\ell}$; and $|\hat c_j|\le\delta^{2(j-\ell)}\sup|\psi|$. Let
$$e_\ell(\omega)=\int_{\ell(\omega,\omega')=\ell}\frac SD\,dP(\omega')=\frac{\sigma_\ell}2\bigl\langle\kappa_\ell^{-1}S\,(1+e)\bigr\rangle=e_\ell^F+e_\ell^c,\qquad E_n=\sum_{\ell\le n}e_\ell .$$
Here $e_\ell^F=\frac{\sigma_\ell}2\langle F_\ell(1+e)\rangle$ does not depend on $\psi$, and, since $\Delta\hat c_\ell=2\sigma_\ell\psi_{\ell-1}$ and $\langle\hat c_j'\rangle=0$ for $j>\ell$,
$$e_\ell^c=\psi_{\ell-1}\mathsf w_\ell+\frac{\sigma_\ell}2\sum_{j>\ell}\bigl(\hat c_j\mathsf w_\ell-\langle\hat c_j'e\rangle\bigr),\qquad\mathsf w_\ell=\langle1+e\rangle=1+O(\delta^2). \tag{11.2}$$

**Proposition 11.2.** For small $\delta$ there are functions $\psi_m$ with $\sup|\psi_m|\le C_\delta$ such that
$$\mathbb E_0e_1=0,\qquad\mathbb E_me_{m+1}=-(E_m)_m\quad(m\ge1). \tag{11.3}$$
Then for all $n\ge1$: $\mathbb E_0E_n=0$; $(E_n)_m=0$ for $1\le m<n$; $|(E_n)_n|\le C_\delta$; $|(E_n)_m|\le C_\delta\delta^{m-n}$ for $m>n$. (11.4) Moreover, for words $u,u'$ of even length and every word $s$, $|\psi(us)-\psi(u's)|\le C_\delta\delta^{|s|/4}$, where $\psi(v)=\psi_{|v|}(v)$. (11.5)

*Proof.* *The equation.* Let $\bar{\mathsf w}_m=\mathbb E_m\mathsf w_{m+1}=1+O(\delta^2)$. By (11.2) the relations (11.3) are equivalent to $\psi=\Upsilon(\psi)$ with
$$\Upsilon_m(\psi)=-\frac1{\bar{\mathsf w}_m}\Bigl[\mathbb E_me^F_{m+1}+\mathbb E_m\Bigl(\frac{\sigma_{m+1}}2\sum_{j>m+1}(\hat c_j\mathsf w_{m+1}-\langle\hat c_j'e\rangle)\Bigr)+(E_m)_m\Bigr]$$
(the last term is absent for $m=0$). $\Upsilon_m(\psi)$ is a function of $\omega_1,\dots,\omega_m$. $\Upsilon$ is affine, and *the coefficient of $\psi_i$ in $\Upsilon_m$ is at most $C\delta^{\max(2,|m-i|)}$.* (11.6) Proof of (11.6): since $\mathbb E_{j-1}\sigma_j=0$, by (7.2) and (8.5), for $j>\ell$,
$$|\mathbb E_{j-1}(\hat c_j\mathsf w_\ell)|\le\sup|\hat c_j|\operatorname{osc}_{j-1}\mathsf w_\ell\le C\delta^{4(j-\ell)}\sup|\psi_{j-1}|,\quad|\langle\hat c_j'e\rangle|\le C\delta^{4(j-\ell)}\sup|\psi_{j-1}|,\quad\operatorname{osc}_r\langle\hat c_j'e\rangle\le C\delta^{4(j-\ell)+2(r-\ell+1)}\sup|\psi_{j-1}|.$$
The second term of $\Upsilon_m$ ($\ell=m+1$) contains $\psi_i$ with $i=j-1\ge m+1$, with a coefficient at most $C\delta^{4(i-m)}$. In $(E_m)_m=\sum_{\ell\le m}(e_\ell)_m$: the term $\psi_{\ell-1}\mathsf w_\ell$ gives $\psi_i$, $i=\ell-1$, with the coefficient $|(\mathsf w_\ell)_m|\le C\delta^{\max(2,2(m-\ell))}=C\delta^{\max(2,2(m-1-i))}$; the terms with $\hat c_j$, $i=j-1$, give for $j=m$ at most $C\sum_{\ell<m}\delta^{2(m-\ell)}\le C\delta^2$, for $j>m$ at most $C\sum_{\ell\le m}\delta^{4(j-\ell)}\le C\delta^{4(j-m)}$, for $j<m$ at most $C\sum_{\ell<j}\delta^{2(j-\ell)+2(m-\ell)}\le C\delta^{4+2(m-j)}$. This proves (11.6).
So $\Upsilon$ is a contraction in the supremum norm for small $\delta$. The terms that do not contain $\psi$ are at most $C_\delta$, because $|e_\ell^F|\le C_\delta$ and $\operatorname{osc}_re_\ell^F\le C_\delta\delta^{r-\ell}$ for $r\ge\ell$. Hence there is a unique bounded solution, and $\sup|\psi_m|\le C_\delta$.

*(11.4).* For $\ell\ge2$ (11.3) says $\mathbb E_{\ell-1}e_\ell=-(E_{\ell-1})_{\ell-1}$, and $\mathbb E_{\ell-2}$ of the right-hand side is $0$. So $\mathbb E_0e_\ell=0$, $(e_\ell)_m=0$ for $1\le m\le\ell-2$ and $(e_\ell)_{\ell-1}=-(E_{\ell-1})_{\ell-1}$. Hence for $1\le m<n$
$$(E_n)_m=\sum_{\ell\le m}(e_\ell)_m+(e_{m+1})_m=(E_m)_m-(E_m)_m=0 .$$
The bounds for $m\ge n$ follow from $|(e_\ell)_m|\le\operatorname{osc}_{m-1}e_\ell\le C_\delta\delta^{m-1-\ell}$ for $m>\ell$ and $|(e_n)_n|\le2\sup|e_n|\le C_\delta$.

*(11.5).* Let $|u|,|u'|$ be even and $\psi^u_m(\zeta)=\psi(u\zeta_1\dots\zeta_m)$. We compare the equations $\psi=\Upsilon(\psi)$ with the index $|u|+m$ at $u\zeta$ and with $|u'|+m$ at $u'\zeta$. The numbers $\kappa_j/\kappa_\ell$ for the levels $\ell>|u|$ are the same. *Terms without $\psi$ from the levels $\ell=|u|+i$, $i\ge1$.* In $F_\ell$ occur only the components $\hat p_j,\hat q_j$, $j\ge\ell$, which are at most $C_\delta\delta^{j-\ell}$; if $u$ is replaced by $u'$, they change by at most $C_\delta\delta^{(j-|u|)/2}\delta^{j-\ell}$ by Proposition 8.3 (iii) (the components of $\kappa_\ell^{-1/2}a_1$ do not change). So $F_\ell$ changes by at most $C_\delta\delta^{i/2}$, and $e$ changes by at most $C\delta^{4(i-1)}$ (see 8.5). So the $m$th component of $e_{|u|+i}^F$ changes by at most $C_\delta\min(\delta^{i/2},\delta^{m-i})$, and the sum over $i\le m+1$ is at most $C_\delta\delta^{m/4}$ (consider $i\le\frac m2$ and $i>\frac m2$). *The levels $\ell\le|u|$* contribute to $(E_{|u|+m})_{|u|+m}$ at most $C_\delta\sum_{\ell\le|u|}\delta^{|u|+m-1-\ell}\le C_\delta\delta^{m}$. *Coefficients of $\psi$:* those with $\ell>|u|$ depend on $u$ only through $e$, so they change by at most $C_\delta\delta^{m/4}$ in total, and otherwise (11.6) holds. So $h_m=\psi^u_m-\psi^{u'}_m$ satisfies
$$\sup|h_m|\le C_\delta\delta^{m/4}+C\sum_{i\ge0}\delta^{\max(2,|m-i|)}\sup|h_i| .$$
Since $\sum_i\delta^{\max(2,|m-i|)-|m-i|/4}\le C\delta$, we get as in 8.5 $\sup|h_m|\le C_\delta\delta^{m/4}$ for small $\delta$. ∎

## 12. The operator $X_a$ and its averages; end of the proof of Theorem B

**12.1. The operator.** The kernel $\mathcal K_a=-S/D$ is symmetric. By (11.1) and the bounds after it, $\mathcal K_a$ satisfies (9.1) with $A=C_\delta$, and $s_n=-E_n$. By (11.4) Lemma 9.2 applies and gives a bounded operator $X_a$, $X_a^{\mathsf t}=X_a$. Let $X_0=X_s+X_a$. By (9.4) and (7.3) $X_0U-UX_0$ is the integral operator with the kernel $-ie^{i(x(\omega)+x(\omega'))/2}k(\omega,\omega')$, so
$$\operatorname{rank}(X_0U-UX_0)\le3. \tag{12.1}$$

**Proposition 12.2.** There is a real number $c_a$ with $W_N^-(X_a)\to\frac{c_a}2I$ and $W_N^+(X_a)\to\frac{c_a}2I$ weakly.

*Proof.* Let $\Sigma_N=W_N^-(X_a)+W_N^+(X_a)$. *It is enough to show that $\Sigma_N\to c_aI$ weakly.* If $W_{N_\nu}^-(X_a)\to Y$ weakly, then $Y$ is a multiplication operator (see 10.3), and $W_N^+(X_a)=W_N^-(X_a)^{\mathsf t}$ because $X_a^{\mathsf t}=X_a$; so $W_{N_\nu}^+(X_a)\to Y^{\mathsf t}=Y$ and $2Y=c_aI$.

*A formula.* From $U^{j+1}X_aU^{-j-1}-U^jX_aU^{-j}=-U^jK_aU^{-j-1}$, $K_a=X_aU-UX_a$, we see that $U^nX_aU^{-n}-X_a$ is, for $n\in\mathbb Z$, the integral operator with the kernel $\mathcal K_a(\omega,\omega')(e^{int}-1)$, $t=x(\omega)-x(\omega')$. So $\Sigma_N-2X_a$ has the kernel $\mathcal K_a(\omega,\omega')(C_N(t)-2)$, $C_N(t)=\frac2N\sum_{n=1}^N\cos nt$. Since $|C_N(t)-2|\le\min(4,N^2t^2)$ and $|\mathcal K_a|\le C_\delta2^\ell$, this kernel is absolutely integrable. We also have $|C_N(t)|\le\frac C{N|t|}$ for $0<|t|\le1$.
Let $f,h$ be real functions of the first $j$ digits, $\varphi=fh$. By (9.3)
$$(\Sigma_Nf,h)=2\iint_{\ell\le j}\mathcal K_af(\omega')h(\omega)-2\int\varphi s_j\,dP+\iint\mathcal K_a(C_N(t)-2)f(\omega')h(\omega)\,dPdP .$$
The pairs with $\ell(\omega,\omega')\le j$ give together $\iint_{\ell\le j}\mathcal K_aC_N(t)f(\omega')h(\omega)\to0$ as $N\to\infty$. For the other pairs $f(\omega')h(\omega)=\varphi(\omega)$. Let $\chi_\ell(\omega)=1$ if $N\varrho_{\ell-1}(\omega)>1$, and $0$ otherwise; it depends on $\omega_1,\dots,\omega_{\ell-1}$, and $\chi_\ell=1$ if and only if $\ell\le n_N(\omega):=\max\{\ell:N\varrho_{\ell-1}(\omega)>1\}$. For large $N$, $n_N>j$ everywhere. Since $\int_{\ell(\omega,\omega')=\ell}\mathcal K_adP(\omega')=s_\ell-s_{\ell-1}$,
$$\iint_{\ell>j}\mathcal K_a(C_N-2)\varphi=\sum_{\ell>j}\mathbb E\Bigl[\varphi\int_{\ell(\omega,\omega')=\ell}\mathcal K_a(C_N(t)-2+2\chi_\ell)dP(\omega')\Bigr]-2\,\mathbb E\bigl[\varphi\,(s_{n_N}-s_j)\bigr].$$
The terms with $s_j$ cancel, and
$$(\Sigma_Nf,h)=\sum_{\ell>j}\mathbb E\Bigl[\varphi\int_{\ell(\omega,\omega')=\ell}\mathcal K_a(C_N(t)-2+2\chi_\ell)dP(\omega')\Bigr]-2\,\mathbb E[\varphi\,s_{n_N}]+o(1). \tag{12.2}$$

*The second term.* $\{n_N=n\}=\{N\varrho_{n-1}>1\ge N\varrho_n\}$ depends on $\omega_1,\dots,\omega_n$, and $\mathbb E_ns_n=(s_n)_n$ by (11.4). So $\mathbb E[\varphi s_{n_N}]=\sum_{n>j}\mathbb E[\varphi\,\mathbf 1_{\{N\varrho_{n-1}>1\ge N\varrho_n\}}(s_n)_n]$, and by (11.3) $(s_n)_n=-(E_n)_n=\mathbb E_ne_{n+1}$.

*The first term.* $\frac2N\sum_{n\le N}\cos nt=\frac{\sin Nt}N\cot\frac t2+\frac{\cos Nt-1}N$, so $|C_N(t)-\frac{2\sin Nt}{Nt}|\le\frac CN$ for $0<|t|\le1$; for $N|t|\le1$ the difference is also at most $CN^2t^2$. If we replace $C_N(t)$ by $\frac{2\sin Nt}{Nt}$, the sum changes by at most $C_\delta\sum_\ell\mathbb E\min(\frac1N,N^2\varrho_{\ell-1}^2)\le C_\delta\frac{\log(N+1)}N$. After this replacement the $\ell$th term is $\mathbb E[\varphi\,\Theta_v(N\varrho_v)]$, $v=\omega_1\dots\omega_{\ell-1}$, where with the notation of 10.2
$$\Theta_v(r)=\mathbb E'\Bigl[\mathbf 1_{\{\zeta_1\ne\zeta_1'\}}\,\frac{-S(v\zeta,v\zeta')}{\kappa_v}\,\frac{\eta(\varrho_v\tau_v)}{\tau_v}\Bigl(\frac{2\sin r\tau_v}{r\tau_v}-2+2\cdot\mathbf 1_{\{r>1\}}\Bigr)\Bigr],\quad\eta(t)=\frac{t/2}{\sin(t/2)},\qquad|\Theta_v(r)|\le C_\delta\min(r,\tfrac1r)$$
(note $\kappa_v2^{-|v|}=\varrho_v$).

*Locality.* Let $v=us$ with even $|u|$. $\kappa_v^{-1}S(v\zeta,v\zeta')$ is, by (11.1), composed of $F_\ell$, $\ell=|v|+1$, and of the values $\psi(v\zeta_1\dots\zeta_i)$, $i\ge0$, with coefficients that do not depend on $u$. So by the estimate of the change of $F_\ell$ in the proof of (11.5) and by (11.5) itself $\Theta_v(r)$ differs from $\Theta_s(r)$ by at most $C_\delta\delta^{|s|/4}\min(r,\frac1r)$, and in the same way $\mathbb E_ne_{n+1}$ at $us$, $n=|us|$, differs from its value at $s$ by at most $C_\delta\delta^{|s|/4}$. ($\tau_v$ does not depend on $u$; $\eta(\varrho_v\tau_v)$ and $e$ change by at most $C\varrho_s^2\le C\delta^{4|s|}$.)

*Renewal theorem.* Now both sums in (12.2) are treated as in 10.2: we replace $v$ by its last $L$ or $L+1$ digits, with an error at most $C_\delta\delta^{L/4}\sup|\varphi|$ uniformly in $N$ (for the second sum note $\sum_n\mathbf 1_{\{n_N=n\}}=1$), and take the mean over these digits. In the second sum the condition $N\varrho_{n-1}>1\ge N\varrho_n$ is a condition on $\log N-S_q$ and on the last digits. The resulting functions of $\log N-S_q$ are bounded, have at most finitely many discontinuities and decay exponentially, or have bounded support; so they are directly Riemann integrable. Hence $(\Sigma_Nf,h)\to c_a\int fh\,dP$ with a real number $c_a$ that does not depend on $f,h$. As $\|\Sigma_N\|\le2\|X_a\|$ and functions of finitely many digits are dense, $\Sigma_N\to c_aI$ weakly. ∎

**12.3. End of the proof of Theorem B.** By (10.5) and Proposition 12.2 $W_N^-(X_0)\to w_-I$ and $W_N^+(X_0)\to w_+I$ weakly with $w_\pm=\frac{c_a}2\mp\frac{ic_s}2$ and $w_--w_+=ic_s\ne0$. Let $X=(X_0-w_+I)/(ic_s)$. Then $W_N^-(X)\to I$, $W_N^+(X)\to0$, and $\operatorname{rank}(XU-UX)=\operatorname{rank}(X_0U-UX_0)\le3$ by (12.1). By Bessonov's theorem the rank is not smaller than three. For $r>3$ add a Hilbert–Schmidt operator as in Remark 6.7; by (3.3) the limits do not change. ∎

## 13. Rank two, the model case

 Let $\mu$ be singular without atoms, $X$ bounded on $L^2(\mu)$ and $XU-UX$ the integral operator with the kernel $k(x,y)=v_1(x)u_1(y)-v_2(x)u_2(y)$, $u_i,v_i\in L^2(\mu)$ different from $0$ almost everywhere. By a theorem of Kapustin (2010, Theorem 6.1) $u_1v_1=u_2v_2$ almost everywhere. Let $\gamma=u_1/v_2=u_2/v_1$. Then $\gamma(x)k(x,y)=u_2(x)u_1(y)-u_1(x)u_2(y)$ is antisymmetric. Let $E$ be a set on which $u_i,v_i,\gamma$ are bounded, and $\varphi,\psi\in C^1(\mathbb T)$. For $f(y)=e^{iy/2}\varphi(y)\mathbf 1_E(y)$ and $\overline{h(x)}=e^{ix/2}\gamma(x)\psi(x)\mathbf 1_E(x)$ the formula of Section 3 gives, since $G_N$ is even,
$$(D_N(X)f,h)=-\frac12\iint_{E\times E}\gamma(x)k(x,y)\,G_N(x-y)\bigl(\varphi(y)\psi(x)-\varphi(x)\psi(y)\bigr)d\mu d\mu .$$
The integrand is at most $C_E\,|x-y||G_N(x-y)|\le C_E$ and tends to $0$ for $x\ne y$. So $(D_N(X)f,h)\to0$, and such $f$, $h$ span dense subspaces. (The formula for the kernel of $D_N(X)$ depends only on the commutator, see 10.1.) The general case of two singular unitary operators and rank at most two is Theorem 1 of Bessonov. This shows where rank three is different: there $k$ is not antisymmetric up to a multiplier.

## 14. Match with the sheet, and what stays open

*The verbatim question* is "what can be said about $Z$ if it almost intertwines two singular unitary operators?". The sheet lists three precise open items after the earlier passes.

* **(a)** "Does every unitary operator with a nontrivial singular continuous part admit an $X$ as in the first statement of Part B?" — No. For a singular $U$ on $L^2(\mu)$ there is such an $X$ (rank exactly three, the averages of the difference do not tend to zero) if and only if the singular continuous part of $\mu$ does not satisfy (c). If it satisfies (c), there is no such $X$ of any rank, not even without a condition on the commutator. For two operators $U_1,U_2$ see Corollary A′.
* **(b)** "Can both averaged wave operators exist and be different?" — Yes, for every rank $r\ge3$; not for $r\le2$.
* **(c)** testing conditions for $r\ge2$: not touched.

*The picture by the rank* of $K=XU_1-U_2X$, $U_1,U_2$ singular. Rank one: both averaged wave operators exist and coincide (Kapustin). Rank two: they need not exist (Kapustin), but the averages are asymptotically equal (Bessonov). Every rank $r\ge3$: the averages need not be asymptotically equal; this can happen exactly for the spectral types that violate (c) (Theorem A); exactly one of the two limits can exist (earlier pass, Part B of the sheet); and both can exist and be different (Theorem B).

*What stays open.* Item (c) of the sheet. For which $\mu$ do both averaged wave operators exist and differ for some $X$? (For this (c) has to fail at all small scales, by the proof in Section 4.)

## 15. Literature

*Read:* R. V. Bessonov, arXiv:1106.5203 (complete); R. Bessonov, V. Kapustin, arXiv:1504.03820 (introduction, theorem, lemma); the review of V. V. Kapustin, Funct. Anal. Appl. 46 (2012), 100–109 (for every unitary operator with a nontrivial singular continuous part there is a unitary perturbation of rank two for which the Abel means have no weak limit). This theorem does not contradict Theorem A: it concerns the convergence of one average, not the difference. C. Liaw, E. Saksman, S. Treil, arXiv:2608.22563 (abstract, introduction: mutual singularity for general perturbations; nothing on wave operators).
*Searched, 22 December 2026:* arXiv listings: "averaged wave operators" (1: Bessonov), "wave operators" with "singular spectrum" (2, unrelated), authors Kapustin (0 since 2020), Poltoratski, A. B. Aleksandrov, Bessonov, Frymark (0), Liaw, Treil since 2024; zbMATH: Kapustin since 2016 (nothing on this subject after 2016); DataCite (Zenodo, arXiv, other repositories): six queries, no hit; the index of the World Research State (12,195 titles, 17,678 answers; 05:57 PT): no hit; two web searches. No text on Kapustin's conjecture after Bessonov–Kapustin was found.

| Claim | Verdict |
|---|---|
| Theorem A, Corollaries A′, A″ | NEW AS FAR AS WE CAN TELL |
| Theorem B | NEW AS FAR AS WE CAN TELL |
| rank $\le2$ | KNOWN: Bessonov 2012, Theorem 1 |

*Credits for the tools.* The question and the averages: Kapustin, Bessonov. The dual measure, the unitary operator $\Phi$ and the identity $G_\mu G_\nu=1$ are classical (Clark, Aleksandrov; Aronszajn, Donoghue). Almost orthogonality: Cotlar, Knapp and Stein. The sparse sequence of scales was used in the earlier passes (`targets/singular-almost-intertwiners/`). The use of an operator with a commutator of rank one for a perturbation of $U$, the formula of Lemma 6.3 (c) and the comparison (6.1.3) are new here as far as we know. The proofs of Lemmas 9.1 and 9.2 are the standard proof of the $T1$ theorem in the simplest cases. The renewal theorem is used as for self-similar sets with incommensurable ratios (Lalley).

## 16. Numerical checks (evidence only)

`code_A/check_dual.py`, output `check_dual.txt`. Part 1: on random discrete measures the operator $\Phi$ is unitary, $G_\mu G_\nu=1$, $XU-UX$ has exactly three singular values different from zero, and the formulas (6.1.3) and Lemma 6.3 (c) hold up to rounding. Part 2: measures that consist of pairs of atoms at distance about $s$, where the masses of neighbouring pairs differ by factors up to $10^8$, with and without additional light atoms. For all arcs with (6.2.1), $K=10$, the best pair of atoms $w,z$ of $\nu$ near $J$, with $\int\alpha_J^2d\nu=\int\beta_J^2d\nu=|w-z|$, gives $\frac2N\Pi_N(\alpha_J,\beta_J)\ge0.047\,\mu(J)$ in all runs; the one-scale operators have norms less than $2$, and $-\operatorname{Im}(D_N(X)1,1)$ is at least $0.11$ times the measure of the arcs that were used.
`code_A/check_rank3.py`, output `check_rank3.txt`: the construction of Theorem B on trees of depth $2,4,6,8$. The iterations for $p$ and $\psi$ converge; the components $(E_n)_m$, $m<n$, vanish up to rounding and $(E_n)_n\approx0.27$; the norm of $X_0$ is $1.11$, $1.24$, $1.29$ for the depths $4,6,8$; $k$ has exactly three singular values different from zero.
(`check_theorem_A.py` and `check_theorem_B.py` belong to the constructions of `constructor_A.md`.)

## 17. The steps an auditor should attack hardest

*Theorem A.*
1. Lemma 5.1: that a failure of (c) gives arcs that split with a fixed constant (the claim about arcs $I$ with $|I|\le3s_j/q$), and the removal of the light arcs.
2. Lemma 6.1 (a): the formula for $\Phi^*$ on smooth functions, for all $n\in\mathbb Z$; Lemma 6.3 (b): the count of the rank ($1+1+1$).
3. Lemma 6.3 (c): the telescoping identity and the signs; that $\alpha,\beta\ge0$ gives a sum without cancellation.
4. (6.1.3): the two expressions of one Hilbert–Schmidt norm.
5. Lemma 6.4, Case 3: that $\mu$ and $\nu$ cannot both have a natural amount of mass in one arc of length $\varepsilon s$, by $\mathcal P_\mu\mathcal P_\nu\le1$.
6. Lemma 6.5, Case II: the definition of $r_J$ by the median, (6.3.3), and that $\mu(B(x_J,50r_J))\le C\mu(J)$. The order of the choice of the constants is $\eta,\delta;\ K;\ K_1,b,\varepsilon;\ \varepsilon_2,c_1,C_3;\ \varepsilon_1;\ L_1$.
7. Lemma 6.6: arcs of very different radii $r_J$ (maximal function). 6.5.2: $\sum r_J\to0$ and $\nu(\mathcal G_j)\to0$.

*Theorem B.*
8. Lemma 8.1: the five terms, in particular (2) for even $\ell$; Lemma 8.2 for even $\ell$, where $\hat g_\ell$ and $\hat h_\ell$ are of the order $\delta^{-1}$.
9. Section 8.4: the linearization $\mathsf M_0$, the factor $1-4\sigma_m\theta_m=-1$. Section 8.5: the terms with $\ell\le|u|$, and that words of even length are compared.
10. (11.1): the cancellation of the terms with $P_{\ell-1}$. Proposition 11.2: that (11.3) is a fixed point equation for all $\psi_m$ at once, and the telescoping in (11.4).
11. Section 10.2: the renewal theorem (the distribution of $\xi_r$ is not arithmetic), and the sign of $c_s$. Proposition 12.2: the cancellation of the terms with $s_j$ and the stopping time $n_N$.

## 18. Proposed text for the sheet

```latex
\medskip\noindent\textbf{C. For which spectral measures does the conjecture hold, and can the
past and the future differ?}
For a finite measure $\mu\ne0$ on $\mathbb T$ let $U$ be the multiplication by $z$ on $L^2(\mu)$ and
\[
W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n .
\]
\textbf{Criterion.} The following are equivalent:
(a)~$W_N^-(X)-W_N^+(X)\to0$ weakly for every bounded $X$ on $L^2(\mu)$;
(b)~the same for all bounded $X$ with $\operatorname{rank}(XU-UX)\le3$;
(c)~$\mu(B(x,2r))/\mu(B(x,r))\to1$ in $\mu$-measure as $r\to0$.
For two unitary operators $U_1,U_2$ the same holds with the common part of their spectral types in
place of $\mu$. The number $3$ is optimal: for singular $\mu$ and rank at most two the difference
always tends to zero, by Bessonov's theorem. There are singular measures without atoms with (c),
for example the law of $2\pi\sum_j\xi_j2^{-j}$ with independent $\xi_j\in\{0,1\}$,
$P(\xi_j=1)\to0$, $\sum_jP(\xi_j=1)=\infty$. A singular measure with
$\liminf_{r\to0}\log\mu(B(x,r))/\log r>0$ on a set of positive measure violates (c). So
Kapustin's conjecture holds for some singular continuous spectral types and fails for others, and
(c) decides which case occurs.

\textbf{Two different averaged wave operators.} There is a singular probability measure $\mu$ on
$\mathbb T$ without atoms such that for every $r\ge3$ there is a bounded $X$ on $L^2(\mu)$ with
$\operatorname{rank}(XU-UX)=r$ and
\[
W_N^-(X)\to I,\qquad W_N^+(X)\to0\qquad\text{weakly as }N\to\infty .
\]
For $r\le2$ this is impossible, by Bessonov's theorem.

\emph{Open.} Testing conditions for commutators of rank $r\ge2$.
```

## 19. Errata after the audit (22 December 2026)

The text above is the audited version (md5 6923084c56540f50c7b9ebb6c7a4045c). F, R = items of Section 6 of `audit_hostile_A_v2.md`; "rec." = found while recording. No proof changes. These corrections replace the sentences in question; the text on the sheet N013 is a new one and replaces Section 18. The supplements C, D, E are not changed; the corrections to them are listed here.

- **E1 (F1).** "Status", item 2: for the Riesz projection P₊ the averages of the past tend to 0 and those of the future to I. Read "just as for I − P₊, P₊ the Riesz projection, and Lebesgue measure".
- **E2 (F2).** Sections 10.2 and 12.2: the quoted form of the renewal theorem is for functions on [0,∞). For directly Riemann integrable functions on ℝ, as they are used here, it follows from Blackwell's theorem in the same way.
- **E3 (R1).** Section 6.1: ν can have atoms. In Lemma 6.1 (d), and wherever φ is integrated against ν, the function (φ(w) − φ(x))·cot((w − x)/2) is to be read as its continuous extension, with the value 2φ′(x) at w = x. The recursion holds for this extension.
- **E4 (R2).** In the proof of Lemma 6.6 B_J denotes the closed arc B̄(x_J, r_J), not the Borel set B_J of Lemma 5.1.
- **E5 (R3).** Section 15, credit: bounded functions q(V) of a perturbation V of U of rank one were used before by V. V. Kapustin (*Cauchy-type integrals and singular measures*, Algebra i Analiz 24 (2012), no. 5, 72–93; St. Petersburg Math. J. 24 (2013), 743–757). Their commutators with U have rank at most two, and by his Theorem 4.4 (2) the averages need not have a limit. The new step is the use of operators T with rank(TV − VT) = 1.
- **E6 (R4).** Section 15 mentions an index of titles and answers without a reference that a reader could follow. The sentence is no evidence and is not used on the sheet.
- **E7 (R5).** Section 14, last paragraph: the remark in brackets on the measures for which both averaged wave operators can exist and differ is superseded by Theorem C of `supplement_C.md`. For the homogeneous Cantor measures with ratio at most 1/3 the two limits never differ (Corollary C′, Theorem E).
- **E8 (supplement C).** Example after Lemma C: the convolution kernel is (1/2π)·Θ(t/r)·(1/2 + (i/2)cot(t/2)). The first summand has norm O(r) and was omitted.
- **E9 (supplement D).** After Corollary D2 read: "for every counterexample at least one of the functions m, b_j, α_j in (D1) is unbounded", in place of the sentence on cancelling singularities. Credit to be added: for truncated Toeplitz operators on finite-dimensional model spaces such a decomposition is known (J. A. Cima, W. T. Ross, W. R. Wogen, Oper. Matrices 2 (2008), 357–369, Theorem 1.18; see also D. Sarason, Oper. Matrices 1 (2007), 491–526, Section 12).
- **E10 (rec., supplement E).** The law of Σωᵢ3⁻ⁱ with ωᵢ ∈ {0,1} is the classical Cantor measure only up to the scaling x ↦ 2x. The theorem is about the law of e^{ix}, x = Σωᵢ3⁻ⁱ.
