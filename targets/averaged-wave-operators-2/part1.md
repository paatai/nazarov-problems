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
