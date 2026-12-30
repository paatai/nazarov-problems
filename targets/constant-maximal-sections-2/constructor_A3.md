Curated by Paata Ivanisvili

# N110: bodies with a rotational symmetry of high order; every radius of analyticity

> **Dated notes, 30 December 2026.** The notes in brackets **[Note of 30 December 2026, ...]** were inserted by the integrator. They carry out the hostile audit `audit_hostile_A346.md` and the blind reconstruction `blind_reconstruction_A346.md`. Nothing else was changed; both checks used the text with md5 a09c1a7cd0bf846654cacefb6615484b.

Problem id: N110. Constructor A, third file, Tuesday 29 December 2026, 21:00 PT. It continues `constructor_A2.md` (cited as [A2], md5 ef82d5b1f1b9dacd9549f57eb3e56340, not changed), whose notation is used: $Q_\rho$, $t(z)$, $M_\varphi(t)$, $N_\varphi(t)$, $V_\varphi$, $\mathcal V_\varphi(g)$, $C_u$.

**Status: PARTIAL.** In [A2] the local rigidity is proved for a fixed large radius of analyticity $\rho_d$; for small $\rho$ it is reduced to Lemma V on $Q_\rho$, which is open. Here Lemma V and the local rigidity are proved for **every** $\rho>0$ in the class of functions and bodies that have a rotational symmetry of sufficiently high order $n\ge n_0(\rho,d)$. (A body with a mirror hyperplane, in
particular a body of revolution, was excluded before; a body with an $n$-fold axis has in general no mirror symmetry.)

## 0. Claims

A *rotation of order $n$ in a plane $E$* ($E\subset\mathbb R^d$ a linear subspace of dimension $2$) is the map that rotates $E$ by the angle $2\pi/n$ and is the identity on $E^\perp$.

> **Theorem 9.** For every $d\ge3$ and $\rho>0$ there is $n_0=n_0(\rho,d)$ such that the following holds. Let $\varphi$ be a real odd function on $S^{d-1}$ that is holomorphic on $Q_\rho$, has constant $V_\varphi$, and is invariant under a rotation of order $n\ge n_0$ in some plane. Then $\varphi$ is linear.

> **Theorem 10.** For every $d\ge3$ and $\rho>0$ there are $n_0$ and $\varepsilon>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body that is invariant under a rotation of order $n\ge n_0$ in some plane, with $h_K=1+f$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$. If $M_K$ and $P_K$ are constant on a non-empty open subset of $S^{d-1}$, then $K$ is a ball.

> **Corollary 11 ($d=3$).** For every $\rho>0$ there are $N_0$ and $\varepsilon>0$ such that the following holds. Let $K\subset\mathbb R^3$ be a convex body with $h_K=1+f$, $f$ holomorphic on $Q_\rho$, $|f|\le\varepsilon$ on $Q_\rho$, and with constant $M_K$ and $P_K$. If there are at least $N_0$ isometries of $\mathbb R^3$ that map $K$ onto itself, then $K$ is a ball.

**Ledger.** Theorems 9, 10, Corollary 11, Proposition 12, Lemma 13 [proved], given [A2] (Lemmas 2 and 3, (1.4) and Section 5 of [A2]).

## 1. The a priori estimate

**Proposition 12.** *Let $d\ge3$, $0<t<\rho$. There is $B=B(t,\rho,d)$ such that $N_\varphi(t)\le B$, hence $M_\varphi(t)\le e^{Bt}\sup_{S^{d-1}}|\varphi|$, for every real odd $\varphi\not\equiv0$ that is holomorphic on $Q_\rho$ and has constant $V_\varphi\equiv c$.*

*Proof.* Let $\kappa_0=\min(1,\rho-t)$, $\delta=\min(1,t)/2$, let $c_1,N_3$ be the constants of [A2], Lemma 3, for $t_1=t$, and $B_0=1+|S|\delta^{-2}/c_1$. By [A2], (1.4) with $g=1$, $0\le c\le|S|\delta^{-2}M_\varphi(\delta)^2\le|S|\delta^{-2}M_\varphi(t)^2$. Suppose $N_\varphi(t)\ge\max(N_3,N_4(B_0,\kappa_0,d))$. By [A2], Lemma 2, applied to $\log M_\varphi$ on $[t,t+\kappa_0)$, there is
$t'\in[t,t+\kappa_0/2]$ that is good for $N_\varphi$, with $N_\varphi(t')^{3-d/2}M_\varphi(t')^2\ge B_0M_\varphi(t)^2$. By [A2], Lemma 3, there is $g$ with $d(g)=t'$ and $|\mathcal V_\varphi(g)|\ge c_1B_0M_\varphi(t)^2>|S|\delta^{-2}M_\varphi(t)^2\ge c$. But $\mathcal V_\varphi(g)=c$. This is a contradiction, so $N_\varphi(t)$ is bounded. The second statement follows, because
$N_\varphi$ is nondecreasing. $\square$

**Lemma 13.** *There is $\gamma=\gamma(d)>0$ with $\int_{S^{d-1}}V_\varphi\,d\sigma\ge\gamma\int_{S^{d-1}}\varphi^2d\sigma$ for every odd $\varphi\in C^1(S^{d-1})$ that is orthogonal to the linear functions.*

**[Note of 30 December 2026, audit issue 5: the constants $\gamma$, $\gamma_k$ of this lemma have nothing to do with the rotations $\gamma_n$, $\gamma_i$ in Sections 2 and 3; read $\mu$, $\mu_k$ here.]**

*Proof.* The left side is a rotation invariant quadratic form, so it is $\sum_{k\text{ odd}}\gamma_k\|\varphi_k\|^2$, where $\varphi_k$ is the component of degree $k$. (For $\varphi\in C^1$ by approximation; the form is bounded by $C\|\nabla\varphi\|^2_{L^2}$.) As $V\ge0$, $\gamma_k\ge0$. If $\gamma_k=0$, then $V_\varphi\equiv0$ for all $\varphi\in H_k$, so $\partial_u\varphi$ is constant on $C_u$ for all $u$; by
[A2], Lemma 4, $k=1$. Moreover the mean value of $\int_{C_u}(\partial_u\varphi)^2$ over $u$ is $\frac{|S|}{d-1}$ times the mean value of $|\nabla\varphi|^2$, that is $\frac{|S|}{d-1}k(k+d-2)$ times that of $\varphi^2$ if $\varphi\in H_k$, and $\frac1{|S|}(\int_{C_u}\partial_u\varphi)^2=|S|P_k'(0)^2\varphi(u)^2$ with $P_k$ the Legendre polynomial of degree $k$ in dimension $d$, $P_k(1)=1$,
and $P_k'(0)^2=O(k^{4-d})$. So $\gamma_k\to\infty$. Hence $\gamma=\min_{k\ge3\text{ odd}}\gamma_k>0$. $\square$

## 2. Proof of Theorem 9

Let $t=\rho/2$ and $B=B(t,\rho,d)$. Let $\varphi$ be as in Theorem 9, invariant under the rotation $\gamma_n$ of order $n$ in the plane $E$. The component of degree $1$ of $\varphi$ is also $\gamma_n$-invariant, and it does not change $V_\varphi$ if we subtract it. So we may assume that it is $0$. Suppose $\varphi\not\equiv0$, and normalize $\sup_{S^{d-1}}|\varphi|=1$. Constants $C,c>0$ below depend only on $\rho$ and $d$. By Proposition 12
$M_\varphi(t)\le C$.

*Lower bound for $c$.* By Cauchy's estimate $|\nabla\varphi|\le t^{-1}M_\varphi(t)\le C$ on $S^{d-1}$. So $|\varphi|\ge\frac12$ on a cap of radius $1/(2C)$, and $\int\varphi^2\ge c$. By Lemma 13 $V_\varphi\ge c>0$ (it is constant).

*Upper bound for $c$.* Let $R_\beta$ be the rotation by the angle $\beta$ in $E$, and $\varphi^{(j)}(z)=\frac1{2\pi}\int_0^{2\pi}\varphi(R_\beta z)e^{-ij\beta}d\beta$, $j\in\mathbb Z$. For $t(z)\le t/2$ the function $\beta\mapsto\varphi(R_\beta z)$ is holomorphic for $|\operatorname{Im}\beta|<t$ and bounded by $M_\varphi(t)$ for $|\operatorname{Im}\beta|\le t/2$ ([A2], 1.1(c)). The shift of the contour gives
$|\varphi^{(j)}(z)|\le e^{-|j|t/2}M_\varphi(t)$ for $t(z)\le t/2$, and by Cauchy's estimate $|\nabla\varphi^{(j)}|\le Ce^{-|j|t/2}$ on $S^{d-1}$. By the symmetry $\varphi^{(j)}=0$ unless $n$ divides $j$. So $\psi=\varphi-\varphi^{(0)}=\sum_{k\ne0}\varphi^{(kn)}$ satisfies $|\nabla\psi|\le Ce^{-nt/2}$ on $S^{d-1}$.

Let $u\in E$, $|u|=1$. $\varphi^{(0)}$ is invariant under all $R_\beta$, so $\varphi^{(0)}(x)$ depends only on the component of $x$ in $E^\perp$ and on the length of the component in $E$. Hence $\varphi^{(0)}$ is invariant under the reflection in the hyperplane $u^\perp$, and $\partial_u\varphi^{(0)}=0$ on $C_u$. Therefore
$$V_\varphi(u)\le\int_{C_u}(\partial_u\varphi)^2=\int_{C_u}(\partial_u\psi)^2\le Ce^{-nt}.$$
Together with $V_\varphi\ge c$ this gives $e^{-nt}\ge c/C$, so $n\le n_1(\rho,d)$. Take $n_0>n_1$. $\square$

## 3. Proof of Theorem 10 and Corollary 11

*Theorem 10.* Let $n_0$ be the number of Theorem 9. Suppose that there is no $\varepsilon$. Then there are convex bodies $K_i$, not balls, invariant under a rotation $\gamma_i$ of order $n_i\ge n_0$ in a plane $E_i$, with $M_{K_i}$, $P_{K_i}$ constant on non-empty open sets, $h_{K_i}=1+f_i$, $\sup_{Q_\rho}|f_i|\to0$. After rotations of $\mathbb R^d$, which preserve $Q_\rho$, $E_i=E$. We follow [A2], Section 5.
In the normalization there $K_i$ is translated by the vector that gives the component of degree $1$ of $f_i$; this component is invariant under $\gamma_i$, so the translated body is again invariant under $\gamma_i$. Claims 1 and 2 of [A2], Section 5, up to the last two sentences of the proof of Claim 2, do not use the hypothesis on $\rho$ in Theorem 3. They give a subsequence and numbers $p_i>0$ such that $f_i/p_i$ converges
locally uniformly on $Q_\rho$ to a real odd holomorphic function $\varphi$ with constant $V_\varphi$, without component of degree $1$, and $\sup_{S^{d-1}}|\varphi|=1$. If $n_i$ is bounded along a subsequence, then $n_i=n$ for infinitely many $i$, and $\varphi$ is invariant under the rotation of order $n\ge n_0$ in $E$. If $n_i\to\infty$, then $\varphi$ is invariant under all rotations in $E$ (every angle is a limit of multiples of
$2\pi/n_i$, and $\varphi$ is the uniform limit of $f_i/p_i$ on $S^{d-1}$), in particular under the one of order $n_0$. In both cases $\varphi$ is linear by Theorem 9, so $\varphi=0$, a contradiction. $\square$

**[Note of 30 December 2026: the paper `paper/constant-maximal-sections-rotations` has a shorter proof of Theorems 9 and 10, from the blind reconstruction: let $n_i\to\infty$ at once; the limit is invariant under all rotations in $E$, so $V_\varphi=0$ on $E\cap S^{d-1}$, hence $V_\varphi\equiv0$, and $\varphi$ is linear.]**

*Corollary 11.* The isometries that map $K$ onto itself fix the centroid $b$ of $K$, and $|b|\le C\sup|f|$ for small $\sup|f|$. Replacing $K$ by $K-b$ changes $f$ by a linear function, which is bounded by $C_\rho|b|$ on $Q_\rho$. So we may assume $b=0$; then the isometries form a closed subgroup $\Gamma\subset O(3)$, and $\Gamma^+=\Gamma\cap SO(3)$ has at least $N_0/2$ elements. If $\Gamma^+$ is infinite, it contains all
rotations around some axis. If it is finite, it is cyclic, dihedral, or has at most $60$ elements; so for $N_0>120$ it contains a rotation whose order is at least $N_0/4$. Take $N_0=\max(121,4n_0)$ and apply Theorem 10. $\square$

## 4. Remarks

1. The only property of the limit group (all rotations in $E$) that is used is that its invariant functions have a mirror hyperplane. In the same way, by compactness (Proposition 12): if $\Gamma_i\to\Gamma$ are closed subgroups of $O(d)$ (every element of $\Gamma$ is a limit of elements of $\Gamma_i$) and Lemma V holds on $Q_\rho$ for $\Gamma$-invariant functions, then it holds for $\Gamma_i$-invariant functions if $i$ is large.
2. $n_0(\rho,d)\to\infty$ as $\rho\to0$ is possible; nothing is claimed for functions that are only smooth.
3. For $d=3$ and small $\rho$ the theorem leaves the bodies with few symmetries: a counterexample near the ball with radius of analyticity $\ge\rho$ has fewer than $N_0(\rho)$ symmetries, and (by the results on mirror planes) its symmetry group is chiral or a group $S_{4m}$.

## 5. Steps that an auditor should attack

(1) Proposition 12: the constants are chosen in the order $t,\rho\to c_1,N_3\to B_0\to N_4$. (2) Theorem 9: the contour shift in $\beta$ in the complex domain, and that $\varphi^{(0)}$ has the mirror hyperplane $u^\perp$ for every $u\in E$. (3) Lemma 13: $\gamma_k>0$ for $k\ge3$. (4) Theorem 10: that the first part of [A2], Section 5, does not use Lemma V; the invariance after the normalization.

## 6. Proposed addition to the text for the sheet

> For every $\rho>0$ there are $N_0,\varepsilon>0$ such that a convex body $K\subset\mathbb R^3$ with constant $M_K$ and $P_K$, with $h_K=1+f$, $f$ holomorphic and $|f|\le\varepsilon$ on $Q_\rho$, is a ball if it has at least $N_0$ symmetries.
