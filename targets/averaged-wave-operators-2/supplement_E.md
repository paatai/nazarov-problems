Curated by Paata Ivanisvili

# Supplement E to `constructor_A_v2.md` (N013): the classical Cantor measure

Role: constructor A. 22 December 2026, 07:25–07:45 PT. The proof uses Lemma C and the notation of `supplement_C.md` (Section C1). It settles the case $\lambda=\frac13$ that is called open in Section C4 there.

> **Theorem E.** Let $\mu$ be the classical Cantor measure, the law of $\sum_{i\ge1}\omega_i3^{-i}$ with independent $\omega_i$, $P(\omega_i=0)=P(\omega_i=1)=\frac12$, regarded as a measure on $\mathbb T$. Let $X$ be a bounded operator on $L^2(\mu)$ for which $D_N(X)$ converges weakly to an operator $Y$. Then $Y=0$. In particular, if both averaged wave operators $\lim W_N^-(X)$, $\lim W_N^+(X)$ exist, they coincide.

So Corollary C′ (ii) holds for $0<\lambda\le\frac13$. As in Corollary C′ (i), there is an $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=3$ for which $D_N(X)$ does not tend to $0$ (Theorem A). For $\lambda=\frac13$ Theorem C gives no obstruction, since the distances of the points of the Cantor set fill the whole scale. There is a second obstruction: if the odd part of $X$ has the same mean density $\frac{ds}s$ at all scales, as Lemma C demands, then $X$ transports in the mean a fixed amount of the digit sum $\sum\omega_i$ on every scale, and this is impossible for a bounded operator.

**Status:** PROVED (constructor's claim, not audited).

## Proof

$X^{\mathsf t}$ is the transposed operator, $\int(Xf)g\,d\mu=\int fX^{\mathsf t}g\,d\mu$. We identify the points with their digits. $C_v$ is the cell of all $\omega$ that begin with the word $v$, $\mu(C_v)=2^{-|v|}$, $P_v$ is the multiplication by $\mathbf 1_{C_v}$, $\tilde\omega_n=\omega_n-\frac12$. If $\ell$ is the first place where $x$ and $y$ differ and $\omega_\ell(x)=1$, then
$$3^\ell(x-y)=1+\sum_{i\ge1}d_i3^{-i}\in[\tfrac12,\tfrac32],\qquad d_i=\omega_{\ell+i}(x)-\omega_{\ell+i}(y)\in\{-1,0,1\}. \tag{E1}$$

**Step 0.** $D_N(X^{\mathsf t})=-D_N(X)^{\mathsf t}$, and $Y$ is the multiplication by a function $y\in L^\infty(\mu)$, so $Y^{\mathsf t}=Y$. Hence $D_N(\frac12(X-X^{\mathsf t}))\to Y$, and we may assume $X^{\mathsf t}=-X$. Let $\varphi$ be a real function of the first $j$ digits. We show $\int y\varphi\,d\mu=0$.

**Step 1 (levels).** Let $E_k(X)=\sum_{|v|=k}P_vXP_v$, $\|E_k(X)\|\le\|X\|$, $E_0(X)=X$, $X^{(\ell)}=E_{\ell-1}(X)-E_\ell(X)$ and $Q_\ell=\sum_{|v|=\ell-1}P_{v1}XP_{v0}$. Then $\|Q_\ell\|\le\|X\|$ and $X^{(\ell)}=Q_\ell-Q_\ell^{\mathsf t}$. If $\ell>j$, then $\varphi$ is constant on the cells of level $\ell-1$, so for $n\ge\ell$
$$\int(X^{(\ell)}1)\,\varphi\tilde\omega_n\,d\mu=\int(Q_\ell1)\varphi\tilde\omega_n\,d\mu-\int Q_\ell(\varphi\tilde\omega_n)\,d\mu=\int\bigl((\omega_nQ_\ell-Q_\ell\omega_n)1\bigr)\varphi\,d\mu=:b_{\ell,n-\ell}. \tag{E2}$$

**Step 2 (one level).** Let $D(u)\in\{-1,0,1\}$ be congruent modulo $3$ to the integer next to $u$, and $\varrho_i=\int_{3^i/2}^{3^{i+1}/2}D(u)\frac{du}u$, $i\ge0$. *For every $i\ge0$*
$$\lim_{\ell\to\infty}b_{\ell,i}=-\frac i{2\pi}\,\varrho_i\int y\varphi\,d\mu \tag{E3}$$
(the first $i$ on the right is the imaginary unit). *Proof.* Let $q(t)=D(3^it)$ for $\frac12<t<\frac32$. By (E1), $q(t)=d_i$ for $t=3^\ell(x-y)$, with $d_0=1$; $q$ has at most $3^i+1$ jumps, all at points of $3^{-i}(\mathbb Z+\frac12)$, including the end points. Let $n>i$ and $\varepsilon=3^{-n}$. Let $\Theta$ be an odd smooth function with support in $\pm[\frac12,\frac32]$, $|\Theta|\le1$, $|\Theta'|\le C/\varepsilon$, $\Theta=q$ on $(\frac12,\frac32)$ outside the $\varepsilon$-neighbourhoods of the jumps. Let $r=3^{-\ell}$. Distances of points whose first difference is at a place $\ell'\ne\ell$ are not in $3^{-\ell}(\frac12,\frac32)$, so by (C2) $\Theta_r[X]=\Theta_r[Q_\ell]-\Theta_r[Q_\ell^{\mathsf t}]$. Since $\Theta$ is odd, $-\Theta_r[Q_\ell^{\mathsf t}]=(\Theta_r[Q_\ell])^{\mathsf t}$, so for $\ell>j$ $\int(\Theta_r[X]1)\varphi\,d\mu=2\int(\Theta_r[Q_\ell]1)\varphi\,d\mu$, and Lemma C gives
$$\int(\Theta_r[Q_\ell]1)\varphi\,d\mu\to-\frac i{2\pi}\int_0^\infty\Theta(s)\frac{ds}s\int y\varphi\,d\mu\qquad(\ell\to\infty).$$
Let $R_\ell=\omega_{\ell+i}Q_\ell-Q_\ell\omega_{\ell+i}-\Theta_r[Q_\ell]$. Consider cells $C_w\subset C_{v1}$, $C_{w'}\subset C_{v0}$ of level $\ell+n$. The values $3^\ell(x-y)$, $x\in C_w$, $y\in C_{w'}$, lie in an interval of length $3^{-n}$ with the centre $t_c=1+\sum_{m\le n}d_m3^{-m}$. If this interval does not meet the $\varepsilon$-neighbourhood of a jump, then $\Theta(3^\ell(x-y))=q=d_i$ on it, and $P_wR_\ell P_{w'}=0$ (apply (C2) to $\Theta$ minus a constant). Otherwise $|t_c-t_0|\le\frac32\cdot3^{-n}$ for a jump $t_0$; as $t_c\in3^{-n}\mathbb Z$ and $t_0\in3^{-n}(\mathbb Z+\frac12)$, there are at most $4$ possible $t_c$ for each $t_0$, each belongs to one string $(d_1,\dots,d_n)$, and since $t_0$ is a common end point of two triadic intervals of length $3^{-i}$, at most one of the digits $d_{i+1},\dots,d_n$ is $0$. A string with $z$ zeros belongs to $2^z$ pairs of words. So for each $v$ at most $C_i$ pairs $(w,w')$ contribute, and
$$\Bigl|\int(R_\ell1)\varphi\,d\mu\Bigr|\le2^{\ell-1}C_i\,2^{-\ell-n}\|R_\ell\|\sup|\varphi|\le C_i2^{-n}\bigl(1+\|\hat\Theta\|_{L^1}\bigr)\|X\|\sup|\varphi|+o(1).$$
Here $\|\hat\Theta\|_{L^1}\le C\|\Theta\|_2^{1/2}\|\Theta'\|_2^{1/2}\le C_i\varepsilon^{-1/4}=C_i3^{n/4}$, and $3^{1/4}<2$. So the right-hand side tends to $0$ as $n\to\infty$, and $\int_0^\infty\Theta\frac{ds}s\to\int_{1/2}^{3/2}D(3^it)\frac{dt}t=\varrho_i$. ∎

**Step 3 (the digit sum).** $S_m:=\sum_{i<m}\varrho_i=\int_{1/2}^{3^m/2}D(u)\frac{du}u$ converges as $m\to\infty$ to
$$\log\prod_{k\ge0}\frac{(3k+\frac32)^2}{(3k+\frac12)(3k+\frac52)}=\log\frac{\Gamma(\frac16)\Gamma(\frac56)}{\Gamma(\frac12)^2}=\log\frac1{\sin(\pi/6)}=\log2\ne0 . \tag{E4}$$

**Step 4 (conclusion).** Let $B_n=\int(X1)\varphi\tilde\omega_nd\mu$. Since $\varphi\tilde\omega_n\to0$ weakly in $L^2(\mu)$, $B_n\to0$. For $n\ge j$, $\varphi\tilde\omega_n$ is constant on the cells of level $n$, and $\int(P_vXP_v1)d\mu=0$ by antisymmetry; so $\int(E_n(X)1)\varphi\tilde\omega_nd\mu=0$ and $B_n=\sum_{\ell\le n}\int(X^{(\ell)}1)\varphi\tilde\omega_nd\mu$. Fix $m$. For large $n$
$$B_n=\sum_{i<m}b_{n-i,i}+T_m(n),\qquad T_m(n)=\int H_{n-m}\,\varphi\tilde\omega_n\,d\mu,\qquad H_k=(X-E_k(X))1 .$$
By (E3) $\lim_{n\to\infty}T_m(n)=\frac i{2\pi}S_m\int y\varphi\,d\mu$. On the other hand, for fixed $k$ the functions $2\tilde\omega_{k+m}$, $m\ge1$, are orthonormal, and by Bessel's inequality $\sum_{m\ge1}|T_m(k+m)|^2\le\frac14\|H_k\varphi\|^2\le\|X\|^2\sup|\varphi|^2$. We take the sum over $L<m\le2L$ and let $k\to\infty$:
$$\sum_{L<m\le2L}\frac{S_m^2}{4\pi^2}\Bigl|\int y\varphi\,d\mu\Bigr|^2\le\|X\|^2\sup|\varphi|^2\qquad\text{for every }L .$$
As $S_m\to\log2$, this is possible only if $\int y\varphi\,d\mu=0$. Functions of finitely many digits are dense, so $y=0$. ∎

## Numerical check, open points

The partial sums of $\log3+\sum_{i\ge1}\varrho_i$ are $1.0986,\ 0.8391,\ 0.7424,\ 0.7096,\ 0.6986,\dots,\ 0.693147$ ($m=1,\dots,15$).
*Open:* the homogeneous Cantor measures with $\frac13<\lambda<\frac12$. There a distance can belong to two different levels, so that both obstructions disappear.
*To attack:* the constant and the claim about the zeros in Step 2; the passage to the limit $k\to\infty$ for fixed $L$ in Step 4.
