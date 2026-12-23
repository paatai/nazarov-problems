Curated by Paata Ivanisvili

# N114, two questions after Theorem 10: stability, and hyperplane sections in $\mathbb R^4$

Constructor A, 22 December 2026, 12:31 PT. Short note, no second reader. A4 = `constructor_A4.md`; [A2], [A3] = `constructor_A2.md`, `constructor_A3.md`. Nothing here belongs to the claims of A4.

**Answers.** (1) *Stability:* yes. Theorem 12 below has a short proof; it uses Theorem 10 only through a compactness argument, and near the ball the energy inequality of [A3]. (2) *Hyperplane sections in $\mathbb R^4$:* not in the present form. The pairing and the reduction carry over, but the pointwise inequalities already fail at $\rho=1$, $X\to0$ [numerical]. A new idea is needed.

## 1. Stability

> **Theorem 12.** [proved, given Theorem 10] There are $\varepsilon_0,C>0$ with the following property. Let $K\subset\mathbb R^3$ be an origin-symmetric convex body, $r>0$, $0<\varepsilon\le\varepsilon_0$, and $|\mathrm{per}_K(u)-2\pi r|\le2\pi r\varepsilon$ for all $u\in S^2$. Then
> $$\int_{S^2}|\nabla\log\rho_K|^2d\sigma\le C\varepsilon^{1/3},\qquad(1-\eta)rB\subset K\subset(1+\eta)rB,\quad\eta=C\varepsilon^{1/6}(\log\tfrac1\varepsilon)^{1/2}.$$
> The inclusions also hold for origin-symmetric convex bodies in $\mathbb R^n$, $n\ge3$, if the perimeters of all sections by two-dimensional subspaces satisfy the hypothesis.

$C$ is not explicit and the exponents are not optimal. If one cuts two opposite caps of angular radius $h$ from $B$, the perimeters change by at most $\frac23h^3$ and the radius by about $h^2/2$; so the exponent of $\varepsilon$ in $\eta$ cannot be larger than $\frac23$. The last sentence of the theorem follows from the first part, since every point lies in a three-dimensional subspace.

*Proof.* Let $r=1$, $f=\mathrm{per}_K-2\pi$, $\rho=e^y$, $p=e^{-y}$, $X=|\nabla y|^2$, $D=\mathrm{avg}X$, $Y=\mathrm{avg}\,y^2$, $\bar y=\mathrm{avg}\,y$.

*Step 1: $K$ is close to $B$.* Given $\kappa_0>0$, we have $\|y\|_\infty\le\kappa_0$ if $\varepsilon_0$ is small. Otherwise there are $K_j$ with $\varepsilon_j\to0$, $\|y_j\|_\infty>\kappa_0$. The proofs of [A2], (1.3), (1.4) give $0.56\le\rho_{K_j}\le M_*+C\varepsilon_j$ for large $j$: all lengths there change by factors $1+O(\varepsilon_j)$, and $3.1307<\pi$ is a strict inequality. A subsequence converges to a body with $\mathrm{per}\equiv2\pi$, which is $B$ by Theorem 10. Contradiction.

*Step 2: energy inequality with an error.* Let $b_\delta=\mathcal C^{-1}p_\delta$ ($p_\delta$ the mollifications of $p$) and $\mathcal E=\limsup_{\delta\to0}|\int fb_\delta\,d\sigma|$. In [A3], Section 6, with $n=3$ ($m=2$, $M=1$, $\omega=2\pi$), replace $s_K=2\pi$ by $2\pi+f$. With $\kappa=\kappa_0\log\frac1{\kappa_0}$, Step 1 there gives $\mathrm{avg}\,p\ge1+\frac12(1-C\kappa)D-C\mathcal E$, and Step 2 gives $1-\varepsilon-\frac14(1+C\kappa_0)D\le\mathrm{avg}\,e^y\le1+\varepsilon$. As in Step 3 there,
$$Y\ge(\tfrac14-C\kappa)D-C\kappa_0Y-C(\varepsilon+\mathcal E),\qquad Y\le(\tfrac16+C\kappa_0)D+C\kappa_0(Y+\varepsilon).$$
Fix $\kappa_0$ so small that this implies $D\le C(\varepsilon+\mathcal E)$. Also $|\bar y|\le C(\varepsilon+D+Y)$.

*Step 3: the smoothness of $p$ and of $\mathrm{per}_K$.* **Lemma 13.** Let $h$ be a Lipschitz function on $S^2$ whose Laplacian is a finite signed measure, $h_l$ its component of degree $l$. Then $\sum_{l\ge N}\|h_l\|_2^2\le CN^{-3}\|\nabla h\|_\infty|\Delta h|(S^2)$. *Proof.* Let $h^\tau=e^{\tau\Delta}h$, $\tau=N^{-2}$. Then $\|h-h^\tau\|_\infty\le C\sqrt\tau\|\nabla h\|_\infty$, so $\sum_ll(l+1)(1-e^{-\tau l(l+1)})\|h_l\|_2^2=-\int(h-h^\tau)\,d\Delta h\le CN^{-1}\|\nabla h\|_\infty|\Delta h|(S^2)$, and for $l\ge N$ the factor of $\|h_l\|_2^2$ is at least $\frac12N^2$. ∎
The lemma applies to $p$, since $\Delta p+2p=\operatorname{tr}(\nabla^2p+pg)$ is a nonnegative measure of mass $2\int p$. It applies to $\mathrm{per}_K$ with constants independent of $K$. For smooth $K$: by the first variation of length the derivative of $\mathrm{per}_K$ at $u$ in the direction $e$ is $-\int_{C_u}\rho C^{-3}Q_{\tau\tau}\langle\theta,e\rangle\langle\nabla y,u\rangle dt$, so $|\nabla\mathrm{per}_K|\le\|\nabla y\|_\infty\mathrm{per}_K\le C$ by A4, (2.3); by (2.2), $\int|\Delta\mathrm{per}_K|\le C\int_{S^2}(1+\operatorname{tr}Q+\det Q)\,d\sigma\le C$, because $\int\operatorname{tr}Q=\int(2+X)$, and (2.5) with $g=1$ bounds $\int\det Q$. General $K$ by approximation.

*Step 4: $\mathcal E\le C\varepsilon^{1/3}$.* $\mathcal C^{-1}=(\Delta+2)R^{-1}$, $R$ has the eigenvalues $2\pi P_l(0)$, $|P_l(0)|\ge c(1+l)^{-1/2}$ ($l$ even), and $\|(p_\delta)_l\|_2\le\|p_l\|_2$. Let $a_j$, $b_j$ be the $L^2$-norms of the parts of $f$, $p$ with degrees in $[2^j,2^{j+1})$. Then $b_j\le C2^{-3j/2}$, $a_j\le C\min(\varepsilon,2^{-3j/2})$ and
$$\mathcal E\le C\varepsilon+C\sum_{j\ge1}2^{5j/2}a_jb_j\le C\varepsilon+C\sum_j2^j\min(\varepsilon,2^{-3j/2})\le C\varepsilon^{1/3}.$$
With Step 2 this is the first claim.

*Step 5: the maximum norm.* Let $h=y-\bar y$, $H=\|h\|_\infty=|h(x_0)|$, $m(s)$ the mean of $h$ over the circle of radius $s$ about $x_0$. By the Cauchy–Schwarz inequality $|m(s_1)-m(s_2)|\le C\|\nabla h\|_2(\log\frac C{s_1})^{1/2}$ for $s_1\le1\le s_2\le2$; $|m(s_1)|\ge\frac H2$ for $s_1=\min(1,H/C)$; the mean of $|m|$ over $[1,2]$ is at most $C\|h\|_2\le C\|\nabla h\|_2$. So $H\le C(D\log(2+\frac1D))^{1/2}$, and $|\bar y|\le C\varepsilon^{1/3}$ by Step 2. ∎

*Remarks.* (a) If $K^\circ$ is a zonoid, then $b_\delta\ge0$ and $\int b_\delta\le C$, so $\mathcal E\le C\varepsilon$: the exponents $\frac13,\frac16$ become $1,\frac12$. (b) One can also insert $f$ in the proof of Theorem 9: for small $\varepsilon$ the rooms in (P) and (Q) remain, and $\frac t2\int X\le\limsup_\delta\int f\,(1+\mu-\Delta)R^{-1}w_\delta$, which Step 4 bounds in the same way. This avoids compactness, so $\varepsilon_0$ and $C$ could be made explicit. [sketch]

## 2. Hyperplane sections in $\mathbb R^4$

Let $K\subset\mathbb R^4$, let the surface area of every section $K\cap u^\perp$ be $4\pi$, $w=\rho-1$, $k=R^{-1}w$, $v=\nabla y=\sqrt X\,e_1$, $Q=g+v\otimes v-\nabla^2y\ge0$ (now $3\times3$), $P=\operatorname{cof}Q$; $u$ runs over the 2-sphere $S_\theta=S^3\cap\theta^\perp$.

**2.1 What carries over.** *Pairing* [proved]: for $u\in S_\theta$
$$k(u)=\frac{w(\theta)}{4\pi}-\frac1{16\pi^2}\Delta_uB_\theta(u),\qquad B_\theta(u)=\int_{S^3\cap u^\perp}\frac{w(x)-w(\theta)}{\sin^2r(x,\theta)}\,d\sigma(x),\tag{2.1}$$
$\Delta_u$ the Laplacian of $S_\theta$. (In the proof of [A3], Lemma 2, take $s=-3$, where $|t|^s/\Gamma(\frac{1+s}2)$ is $-\frac12\delta''$; the constant follows from one harmonic of degree 2. Checked exactly for $w=\langle x,a\rangle^4$.) So the nonlocal term at $\theta$ depends only on the three-dimensional sections through $\theta$, and all of them have surface area $4\pi$: (P) becomes an extremal problem for convex bodies $T\subset\mathbb R^3$ of surface area $4\pi$ through a given point.
*Identity.* The part of the surface area up to second order in the gradient has to be paired locally, as in [A3], because otherwise minors of $\nabla^2y$ appear without the factor $X$. The rest and the multipliers are as in A4. The result has the form $\int\{(\mu'-3)(\rho-1)^2(\rho+1)+X[\dots]\}d\sigma=0$ with $[\dots]$ affine in $Q,P,\det Q$. The approximation argument of Theorem 9 should carry over as well (not written out).

**2.2 What fails.** At $\rho=1$, $X\to0$ the bracket has the rows (free numbers $\mu'\ge3$, $g_a$, $g_b$, $F$, $e$, $e_2$; $n,m$ unit vectors; $\mathsf E(z)=-\frac1{16\pi^2}\int_{S_\theta}B_\theta\,\Delta z\,du$; $\tau=n_1-u_1\langle u,n\rangle$)
- constant: $1+5F+\mathsf E(z_0)$, $\ z_0=(\frac{\mu'}2-2+4g_a)(1-u_1^2)+2g_bu_1^2$;
- $Q=n\otimes n$: $\frac12(1-n_1^2)-F(1+2n_1^2)-e(4-2n_1^2)+\mathsf E(z_Q)$, $\ z_Q=\frac12(1-u_1^2)(1+3\langle u,n\rangle^2)+\tau^2-g_a[(1-u_1^2)(1-\langle u,n\rangle^2)+2\tau^2]-g_b[u_1^2(1-\langle u,n\rangle^2)+2u_1\langle u,n\rangle\tau]$;
- $P=m\otimes m$: $e(4-2m_1^2)-e_2(1+2m_1^2)+\mathsf E(z_P)$, $\ z_P=-\frac12(1-u_1^2)(1-\langle u,m\rangle^2)-\langle u\times e_1,m\rangle^2$; $\quad\det Q$: $5e_2$.

All rows must be $\ge0$ (take $Q=0$, and $Q$ large of rank 1 and 2). If only $L\le B_\theta/2\pi\le U$ is known, a linear program shows that this is possible only for $U-L\le0.61$. The real range is larger: among bodies $T$ with $\rho_T(\theta)=1$ and slope $0$ the double cone with radius $1.2496$ gives $-0.94$, and there are bodies of revolution with $+0.13$; so $U-L\ge1.07$ (simple a priori bounds as in A4, Section 1, do not seem to exclude this double cone). The same test in $\mathbb R^3$ gives the admissible range $1.53$, and the real one is about $1.06$. [numerical: `code_A5/r4_test.py`, `r4_range.py`; the expansion of the rows was compared with Lemma 1 of [A3].] Where the loss comes from: the row of $P$ with $m=e_1$ forces $e\ge0.14\,(U-L)$, and this costs $4e$ in the row of $Q$ with $n\perp e_1$; in $\mathbb R^3$ the corresponding numbers are $|e|\ge0.12\,(U-L)$ and a cost of $\frac32|e|$. This does not say that the theorem is false in $\mathbb R^4$; it says that these pointwise inequalities cannot prove it.

**2.3 What could help.**
1. *Other weights* $w=\varphi(\rho)$, $\varphi'(1)=1$. The rows at $\rho=1$ do not change, the range does: for $\varphi=(\rho^s-1)/s$ it is at least $1.24,1.15,1.07,1.01,0.96$ for $s=-1,0,1,2,3$, not enough. A function $\varphi$ that is almost constant away from $1$ lowers it further, but the gain is proportional to $\varphi'$ and is lost at other values of $\rho$. I have not examined this balance.
2. *Correlation of the sections.* $B_\theta(u_1)$ and $B_\theta(u_2)$ are not independent, since the two sections have a planar section in common. The right substitute of (P) is an extremal problem for the whole function $B_\theta$, that is, for a four-dimensional body.
3. Even the problem for a single $T\subset\mathbb R^3$ is harder than in the plane: if a vertex and its opposite move radially, the surface area is convex (a shadow system), but $\rho_T$ is not concave when a face at this vertex is not a triangle; so there is no vertex lemma.
4. *Special class.* For $K\subset\mathbb R^4$ whose polar is a zonoid the method of [A2] looks accessible: the linearized comparison is $\frac18+\frac16<\frac13$ (in $\mathbb R^3$: $\frac16+\frac14<\frac12$). A priori bounds and one inequality in two variables would be needed. [not proved]
