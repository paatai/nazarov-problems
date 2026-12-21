Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `natural-upper-tail-bf`, problem N095

**Independence note.** Read: `targets/ROLES.md`; the brief `targets/natural-upper-tail-bf/blind_statements_A.md` (md5 3286229d52bc8df95f15ae200151662a);
the problem sheet `problems/N095-*/problem.tex`; `targets/rm-upper-tail/constructor_A.md` (cited [UT]); from
`targets/kostlan-lower-tail/constructor_A.md` (cited [KL]) only the output of a text search for "9.1", "9.2", "Lemma 9". `targets/nodal-concentration-bf/constructor_B.md` was dumped to a
terminal file but not opened or used; `targets/analytic-upper-tail/constructor_A.md` was not opened. A directory listing showed the names `AUDIT.md`, `code_A`, `constructor_A.md` in the target
folder (a later listing also `audit_hostile_A.md`, `code_audit_A`); none of them was opened, and neither were any audit, `targets/NATURAL_SPEED_BRIEF.md`, the other `natural-upper-tail-*` folders, `STATE.md`,
`PROGRESS.md` or the git history. All proofs below are my own.

## 0. Verdicts and route

| Claim | Verdict | Where |
|---|---|---|
| P3 (i), (ii), every $m\ge2$, all cells (no separation), every field of P5, every level | **VALID** | Theorem 6.1 |
| P1 (main, $m=2$, speed $R^2$) | **VALID** | Theorem 8.6; second proof for Bargmann–Fock in 12.1 (Lemma U holds) |
| P2 (every $m\ge2$, speed $R^2$) | **VALID** | Theorem 8.6 |
| P6 (lower bound $\frac14e^{-CR^m}$; exact speed for $m=2$) | **VALID** | Theorem 10.1 |
| P8 (two-sided, $m=2$) | **VALID**, using the verified sheet item (16) | §11 |
| P5 (all levels, spectral densities (1.1)) | **VALID** | proved throughout; §11 |
| P4 (one box) | **VALID** | Theorem 7.1 |
| P7 (large components, $m\ge3$, speed $R^{2m/(m-1)}$) | **VALID** | Theorem 9.1; second proof for $m=3$ in 12.2 |
| P9 (literature) | **VALID as far as searches show** | §13 |

No corrections to the statements are needed (see §14 for remarks).

**Route.** (1) Count a component at its *peak*: a maximum point of $|F-\ell|$ in the nodal domain just inside it. (2) If a box of radius $r$ contains many peaks, all but a few of them have $|F-\ell|\le e^{-\lambda}$: approximate $F$ by its Taylor polynomial of degree $D\asymp\lambda/\log(\sqrt\lambda/r)$ and count critical points on the faces of the box by Bézout (Lemma 2.4). This is used on all scales
$0<r\lesssim\sqrt\lambda$, small and large. (3) For arbitrary points $y_i$ with exponents $j_i$ (meaning $|F(y_i)-\ell|\approx e^{-j_i}$, $\nabla F(y_i)=0$), explicit test functions in the Cameron–Martin space (products of squared affine functions times a Gaussian) bound the joint density by $\prod_iCe^{j_i/8}$, provided the logarithmic energy of the configuration at $y_i$ is $\le2\varepsilon_0j_i$
(Lemma 3.2). (4) By (2), a random subfamily of the peaks, taken with probability $\theta K^{2/m-1}/g(x)$ where $g(x)=\log(1/|F(x)-\ell|)$, has small energy and total exponent $\ge c\theta K^{2/m}$ (Lemmas 4.1–4.3). (5) A union bound over positions (a Kac–Rice limit) gives P3 and P4. (6) For P1, P2, P7: P3 for the field and for its restrictions to hyperplanes shows that, off an event
of probability $e^{-cR^2}$, few components are unstable under Cameron–Martin shifts of norm $\tau R^{m/2}$; then Gaussian isoperimetry and the mean give the upper tail.

## 1. Setting and field estimates

**1.0 Conventions.** Everything is proved for the general field of claim P5 and for every level; Bargmann–Fock is the case $\varrho(\xi)=(2\pi)^{-m/2}e^{-|\xi|^2/2}$,
$\mathfrak a=\mathfrak b=\frac12$, $\ell=0$. So: $m\ge2$; $\varrho$ even, measurable, with
$$c_\varrho e^{-\mathfrak a|\xi|^2}\le\varrho(\xi)\le C_\varrho e^{-\mathfrak b|\xi|^2}\ \text{a.e.},\qquad 0<\mathfrak b\le\mathfrak a;\tag{1.1}$$
$F$ is the real centred stationary Gaussian field with covariance $K(x-y)=\int e^{i\xi\cdot(x-y)}\varrho(\xi)d\xi$, $\ell\in\mathbb R$ and $f:=F-\ell$. $|\cdot|$ is the
Euclidean (Hermitian) norm on $\mathbb R^m$ ($\mathbb C^m$), $|\cdot|_\infty$ the sup norm. $Q_a=a+[0,1)^m$, and $a(x)\in\mathbb Z^m$ is defined by $x\in Q_{a(x)}$. Letters $C,c>0$ denote
constants depending only on $m$, the constants in (1.1) and the mesh $\delta_0$ of 1.5 (not on $\ell$, unless stated); they may change from line to line. In §§8–10 they may also depend on $\ell,\varepsilon,S,\delta_*$, never on $R$. $\mathbb P^*$ is outer probability; it is
countably subadditive, monotone, and $\mathbb P^*(\liminf_NE_N)\le\liminf_N\mathbb P(E_N)$ for measurable $E_N$.

**1.1 The Cameron–Martin space.** $H=\{h:\ h(x)=\int\hat h(\xi)e^{i\xi\cdot x}d\xi,\ \hat h(-\xi)=\overline{\hat h(\xi)},\ \|h\|_H^2:=\int|\hat h|^2/\varrho<\infty\}$ is the
reproducing kernel Hilbert space of $F$: $h(y)=\langle h,v_{y,0}\rangle$, $\partial_lh(y)=\langle h,v_{y,l}\rangle$ with $\hat v_{y,0}=e^{-i\xi\cdot y}\varrho$,
$\hat v_{y,l}=-i\xi_le^{-i\xi\cdot y}\varrho$, and $\operatorname{Cov}(\partial_lF(y),\partial_{l'}F(y'))=\langle v_{y,l},v_{y',l'}\rangle$ ($\partial_0:=\mathrm{id}$). If $h$ is entire on
$\mathbb C^m$, real on $\mathbb R^m$, with Gaussian decay in $\operatorname{Re}w$ locally uniformly in $\operatorname{Im}w$, then $u\mapsto h(u+iv)$ has Fourier coefficient
function $\hat h(\xi)e^{-\xi\cdot v}$, so by Plancherel and $\int e^{-2\xi\cdot v-|v|^2/\mathfrak a}dv=(\pi\mathfrak a)^{m/2}e^{\mathfrak a|\xi|^2}$,
$$\|h\|_H^2\le c_\varrho^{-1}\int|\hat h|^2e^{\mathfrak a|\xi|^2}d\xi=C\int_{\mathbb R^m}\int_{\mathbb R^m}|h(u+iv)|^2e^{-|v|^2/\mathfrak a}\,du\,dv.\tag{1.2}$$

**1.2 Complexification.** $F$ extends a.s. to an entire function on $\mathbb C^m$ with $\mathbb E|F(x+iy)|^2=\int e^{-2\xi\cdot y}\varrho\,d\xi\le Ce^{|y|^2/\mathfrak b}$ (by (1.1),
$\mathbb E|\partial^\beta F(0)|^2=\int|\xi^\beta|^2\varrho\,d\xi\le C^{|\beta|+1}\beta!$, so the Taylor series converges a.s. on $\mathbb C^m$; and $F(x+iy)=\int e^{i\xi\cdot(x+iy)}\sqrt\varrho\,dW$ with a Hermitian complex white noise $W$). For $a\in\mathbb Z^m$ let
$$\Xi_a:=\sup\{|F(x+iy)|e^{-2|y|^2/\mathfrak b}:x\in Q_a,\ y\in\mathbb R^m\},\qquad \Lambda_a:=\sup_{b\in\mathbb Z^m}\bigl(\log^+\Xi_b-|b-a|^2\bigr)_+ .$$

**Lemma 1.1.** There are $\lambda_0>0$, $C$ with $\mathbb E\exp(\lambda_0\sum_{b\in B}\Xi_b^2)\le C^{|B|}$ for every finite $B\subset\mathbb Z^m$.
*Proof.* Let $w(y)=e^{-2|y|^2/\mathfrak b}$. By plurisubharmonicity $|F(z)|^2\le C\int_{|z'-z|\le1}|F(z')|^2dz'$, and $|y'|\le|y|+1$ gives $e^{-4|y|^2/\mathfrak b}\le Cw(y')$. So
$\sum_B\Xi_b^2\le C\|G\|^2$, where $G$ is $F(x+iy)$ as a random element of $L^2(U_B\times\mathbb R^m,w(y)dxdy)$ (complex functions, real Hilbert space), $U_B=\bigcup_B(Q_b+B(0,1))$; the overlaps are bounded.
$\mathbb E\|G\|^2\le C\int_{U_B}\int e^{|y|^2/\mathfrak b}w(y)dydx\le C|B|$. For $\phi\in L^2(U_B\times\mathbb R^m,w)$ with norm 1, with $\hat\phi(\xi,y)=\int\phi(x,y)e^{-i\xi\cdot x}dx$,
$$\mathbb E\Bigl|\iint\bar\phi F(x+iy)w\Bigr|^2=\int\varrho(\xi)\Bigl|\int\overline{\hat\phi(\xi,y)}e^{-\xi\cdot y}w(y)dy\Bigr|^2d\xi\le\int\varrho(\xi)\Bigl(\int|\hat\phi(\xi,y)|^2w\,dy\Bigr)\Bigl(\int e^{-2\xi\cdot y}w\,dy\Bigr)d\xi\le C,$$
because $\int e^{-2\xi\cdot y}w(y)dy=(\pi\mathfrak b/2)^{m/2}e^{\mathfrak b|\xi|^2/2}$ and $\varrho e^{\mathfrak b|\xi|^2/2}\le C_\varrho$. So the covariance operator of $G$ has eigenvalues $\mu_j\le\mu_*=C$ and trace $\le C|B|$, and for
$\lambda\le1/(4\mu_*)$: $\mathbb Ee^{\lambda\|G\|^2}=\prod_j(1-2\lambda\mu_j)^{-1/2}\le e^{2\lambda\sum\mu_j}\le C^{|B|}$. $\square$

**Lemma 1.2 (joint tails).** For finite $A\subset\mathbb Z^m$ and $\lambda_a\ge0$: $\mathbb P\{\Lambda_a>\lambda_a\ \forall a\in A\}\le\prod_{a\in A}C\exp(-ce^{\lambda_a})$. More generally, for a finite family $(a_i)_{i\in J}$ in
$\mathbb Z^m$ in which every value is taken at most $N_0$ times and $\lambda_i\ge0$: $\mathbb P\{\Lambda_{a_i}>\lambda_i\ \forall i\}\le\prod_{i\in J}C\exp(-\frac c{N_0}e^{\lambda_i})$.
*Proof.* On the event there is $b:A\to\mathbb Z^m$ with $\Xi_{b(a)}>\exp(\lambda_a+|b(a)-a|^2)$. For fixed $b(\cdot)$ and $\beta\in b(A)$,
$\sum_{a:b(a)=\beta}e^{\lambda_a+|a-\beta|^2}\le\max_{a:b(a)=\beta}e^{2\lambda_a+2|a-\beta|^2}\cdot\sum_ae^{-|a-\beta|^2}\le C\,\Xi_\beta^2$. So $\sum_{\beta\in b(A)}\Xi_\beta^2\ge c\sum_Ae^{\lambda_a+|a-b(a)|^2}\ge c\sum_A(e^{\lambda_a}+|a-b(a)|^2)$, which by
Lemma 1.1 and Chebyshev has probability $\le\prod_AC\exp(-c'e^{\lambda_a}-c'|a-b(a)|^2)$. Sum over all maps $b$. For the second statement keep, for every value, the index with the largest $\lambda_i$. $\square$

**Lemma 1.3 (growth).** Let $x\in Q_a$. (i) For $\rho\ge1$: $\max\{|F(z)|:|z_l-x_l|\le\rho\ \forall l\}\le\exp(\Lambda_a+C_1\rho^2)$. (ii) $|\partial^\beta F(y)|\le Ce^{\Lambda_a}$ for $y\in\mathbb R^m$, $|y-x|_\infty\le2$, $|\beta|\le2$.
*Proof.* (i) $\operatorname{Re}z\in Q_b$ with $|b-a|_\infty\le\rho+1$, $|\operatorname{Im}z|^2\le m\rho^2$, so $|F(z)|\le\Xi_be^{2m\rho^2/\mathfrak b}$ and $\log^+\Xi_b\le\Lambda_a+m(\rho+1)^2$. (ii) (i) with $\rho=3$ and Cauchy's estimates. $\square$

**1.3 Density at a point.** $\operatorname{Var}(\alpha_0F(x)+\sum\alpha_l\partial_lF(x))=\int|\alpha_0+i\sum\alpha_l\xi_l|^2\varrho>0$ for $\alpha\ne0$, so $(F,\nabla F)(x)$ has a bounded density.
**1.4 Separated points.** There are $D_1,C$ such that for points $y_1,\dots,y_n$ at mutual distance $\ge D_1$ the vector $((F,\nabla F)(y_i))_i$ has density $\le C^n$, and so has every sub-vector. *Proof.* By (1.1) its covariance matrix is
$\ge c_\varrho$ times that of the field with spectral density $e^{-\mathfrak a|\xi|^2}$, whose diagonal blocks are a fixed positive definite matrix and whose off-diagonal entries are $\le C(1+|y_i-y_j|)^2e^{-|y_i-y_j|^2/(4\mathfrak a)}$; for $D_1$ large the
off-diagonal part has norm less than half the smallest eigenvalue of the diagonal part (Schur), so the matrix is $\ge c\,I$. $\square$

**1.5 Slices.** Fix $k\in\{2,\dots,m\}$, $I\subset\{1,\dots,m\}$ with $|I|=k$, and $\delta_0\in(0,1]$ with $1/\delta_0\in\mathbb N$. $\mathcal P$ is the family of planes $\Pi_v=\{x:x_l=v_l\ (l\notin I)\}$, $v\in(\delta_0\mathbb Z)^{I^c}$; for $k=m$ it consists of $\mathbb R^m$ alone. Every point $y$ of
$\bigcup\mathcal P$ lies in exactly one plane $\Pi(y)\in\mathcal P$. A *$k$-cell* is $Q=\{x\in\Pi_v:x_I\in a+[0,1)^I\}$, $a\in\mathbb Z^I$; $Q$ lies in one unit cell $Q_{a_Q}$ of $\mathbb R^m$, and at most $N_0:=\delta_0^{-(m-k)}$ $k$-cells lie in the same $Q_a$.
$\nabla_I$ is the gradient along $I$. The case $k=m$ is what P3 needs; $k=m-1$ is used for P2 and P7.

**Lemma 1.4 (regularity).** Almost surely, for every $\Pi\in\mathcal P$ (also for $k=1$), $\ell$ is a regular value of $F|_\Pi$, and only finitely many peaks (§2) lie in each bounded set.
*Proof.* Cover a unit cube of $\Pi$ by $n^k$ cubes of side $1/n$. If $F(x)=\ell$, $\nabla_IF(x)=0$ in one of them, with centre $x'$, then $|F(x')-\ell|,|\nabla_IF(x')|\le T/n$, where $T$ bounds the derivatives of order $\le2$ near the cube. By 1.3 the probability is
$\le\mathbb P\{T>t\}+n^kC(t/n)^{k+1}$; let $n\to\infty$, then $t\to\infty$. If infinitely many peaks lay in a bounded set, they would accumulate at a point $x$ where, by Lemma 2.3 below, $f(x)=0$ and $\nabla_If(x)=0$. $\square$

## 2. Peaks and their number in a box

**2.1 Definition of the peaks.** Work on the event of Lemma 1.4. Let $\Pi\in\mathcal P$, $u=f|_\Pi$, and let $\Gamma$ be a bounded component of $\{u=0\}$: a compact connected smooth hypersurface of $\Pi\cong\mathbb R^k$, $k\ge2$. By Jordan–Brouwer $\Pi\setminus\Gamma$ has one bounded component $\Omega_\Gamma$, and $\partial\Omega_\Gamma=\Gamma$. As
$\nabla u\ne0$ on $\Gamma$, $u$ has a constant sign on a thin inner collar of $\Gamma$, which is connected; let $W_\Gamma$ be the component of $\{u\ne0\}$ containing this collar. Then $W_\Gamma\subset\Omega_\Gamma$, $\Gamma\subset\partial W_\Gamma\subset\{u=0\}$, and $u$ has constant sign on $W_\Gamma$. The *peak* $x_\Gamma$ is a maximum point of
$|u|$ on $\overline{W_\Gamma}$ (chosen by a fixed rule). So $x_\Gamma\in W_\Gamma$, $\nabla_IF(x_\Gamma)=0$, $F(x_\Gamma)\ne\ell$.

**Lemma 2.1.** (i) If $\Gamma\ne\Gamma'$ in $\Pi$ then $W_\Gamma\cap W_{\Gamma'}=\varnothing$; so $x_\Gamma\ne x_{\Gamma'}$. (ii) $W_\Gamma\subset\Omega_\Gamma\subset\operatorname{conv}\Gamma$; so $x_\Gamma\in A$ whenever $\Gamma\subset A$, $A$ convex.
*Proof.* (ii) A line through $p\in\Omega_\Gamma$ leaves the bounded set $\Omega_\Gamma$ in both directions through $\Gamma$. (i) $W_\Gamma$, $W_{\Gamma'}$ are components of $\{u\ne0\}$, so disjoint or equal. If equal, $\Gamma\subset\overline{W_{\Gamma'}}\subset\Omega_{\Gamma'}\cup\Gamma'$, hence $\Gamma\subset\Omega_{\Gamma'}$, and
symmetrically $\Gamma'\subset\Omega_\Gamma$. The connected unbounded set $\Pi\setminus\overline{\Omega_{\Gamma'}}$ misses $\Gamma$, so it misses $\Omega_\Gamma$. But $\Omega_\Gamma$ is open and contains $\Gamma'$, every point of which is a limit of points of $\Pi\setminus\overline{\Omega_{\Gamma'}}$: contradiction. $\square$

For a $k$-cell or any $A\subset\Pi$, $N^*(A)$ is the number of peaks (of the slice $\Pi$) in $A$. For $k=m$ this is the $N^*$ of the brief for $f$. For a peak $x$ put
$$g(x):=\log\frac1{|F(x)-\ell|}\in\mathbb R .$$

**Lemma 2.2 (Bézout count).** Let $B\subset\Pi$ be a closed cube with sides parallel to the axes, $P$ a real polynomial on $\Pi$ of degree $\le D$, $D\ge1$, $|u-P|\le\tau$ on $B$. Then at most $(D+1)^k$ peaks $x\in B$ of $\Pi$ have $|u(x)|>2\tau$.
*Proof.* Let $x_1,\dots,x_q$ be such peaks, $W_i$ their domains (pairwise disjoint), $s_i=\operatorname{sign}u(x_i)$. For a small vector $e$ let $P_e=P-e\cdot x$ (coordinates of $\Pi$). For $|e|$ small, $s_iP_e(x_i)>\tau+\tau'$ and $|P_e|\le\tau+\tau'$ on $\partial W_i\cap B$, where $\tau'=\sup_B|e\cdot x|$. So the maximum of $s_iP_e$ on the
compact set $\overline{W_i}\cap B$ is attained at some $q_i\in W_i\cap B$, and $q_i$ is a local maximum of $s_iP_e$ relative to $B$. Let $\varphi_i$ be the face of $B$ containing $q_i$ in its relative interior. If $\dim\varphi_i=0$, $q_i$ is a vertex; otherwise $q_i$ is a critical point of $P_e|_{\varphi_i}$. By Sard we can choose $e$ so that for each face $\varphi$ of
dimension $j\ge1$ all critical points of $P_e|_{\operatorname{aff}\varphi}$ are nondegenerate, and there are none if $D=1$. These are nondegenerate solutions of $j$ polynomial equations of degree $\le D-1$ in $j$ variables, so there are at most $(D-1)^j$ of them (Milnor 1964, *On the Betti numbers of real varieties*, Lemma 1: a zero-dimensional real variety given by $j$ polynomial equations in $\mathbb R^j$ with linearly independent gradients has at most $\prod\deg$ points). The $q_i$ are distinct, so
$q\le\sum_{j=0}^k\binom kj2^{k-j}(D-1)^j=(D+1)^k$. $\square$

**Lemma 2.3 (pairs).** If $x\ne z$ are peaks of the same plane $\Pi$, then $|u(z)|\le\frac12|x-z|^2\sup_{[x,z]}\|D^2u\|$.
*Proof.* $z\in W_z$, $x\notin W_z$, so $[z,x]$ contains $q\in\partial W_z$, where $u(q)=0$; Taylor's formula at $z$ with $\nabla u(z)=0$ gives $0=u(z)+\frac12D^2u(\cdot)[q-z,q-z]$. $\square$

**2.2 Tame peaks.** Let $g_1\ge1$ be a constant fixed below (it depends only on the standing parameters). A peak $x$ is *tame* if $g(x)\ge\max(g_1,16m\Lambda_{a(x)})$.

**Lemma 2.4 (count).** There are $c_3\in(0,1]$ and $g_1'$ such that, if $g_1\ge g_1'$: for every peak $x_0$ of $\Pi\in\mathcal P$, $\lambda\ge g_1$ and $0<r\le c_3\sqrt\lambda$,
$$\#\{z\ \text{tame peak of}\ \Pi:\ z\ne x_0,\ |z-x_0|_\infty\le r,\ g(z)\le\lambda\}\le C_3\Bigl(\frac{\lambda}{1+\log(c_3\sqrt\lambda/r)}\Bigr)^k,\qquad C_3=4^k.\tag{2.1}$$
*Proof.* Suppose the set is non-empty and fix $z_0$ in it. Then $\Lambda:=\Lambda_{a(z_0)}\le g(z_0)/(16m)\le\lambda/32$. If $r\le e^{-\lambda}$, Lemma 2.3 and Lemma 1.3(ii) give $|u(z_0)|\le Cr^2e^{\Lambda}$, so $g(z_0)\ge2\lambda-\lambda/32-C>\lambda$ for $\lambda\ge g_1'$, a contradiction. So $r>e^{-\lambda}$. All points
counted lie in the cube $B=\{|z-z_0|_\infty\le2r\}\cap\Pi$. Let $\rho=c_4\sqrt\lambda$ with $c_4\in(0,1]$ such that $C_1c_4^2\le\frac1{16}$, $c_3:=c_4/(4e)$, and $\rho\ge1$ for $\lambda\ge g_1'$. By Lemma 1.3(i) $|F|\le S:=e^{\Lambda+C_1\rho^2}\le e^{\lambda/8}$ on the polydisc of radius $\rho$ in the complexification of
$\Pi$, centred at $z_0$. Let $P$ be the Taylor polynomial of $u$ at $z_0$ of degree $D\ge1$. By Cauchy's estimates and $4r\le\rho/e$, on $B$
$$|u-P|\le S\sum_{q>D}\binom{q+k-1}{k-1}\Bigl(\frac{2r}\rho\Bigr)^q\le S\Bigl(\frac{4r}\rho\Bigr)^{D+1}\sum_q\binom{q+k-1}{k-1}2^{-q}=2^kS\Bigl(\frac{4r}\rho\Bigr)^{D+1}=:\tau$$
(the constant $\ell$ only enters $P$). Let $D\ge1$ be minimal with $(D+1)\log\frac\rho{4r}\ge2\lambda$. Then $2\tau\le2^{k+1}e^{\lambda/8-2\lambda}<e^{-\lambda}$, so all counted points have $|u|>2\tau$ and Lemma 2.2 bounds their number by $(D+1)^k$. By minimality $D+1\le\max(2,1+2\lambda/\log\frac\rho{4r})$, and
$2\lambda/\log\frac\rho{4r}\ge1$ since $r>e^{-\lambda}$ (for $\lambda\ge g_1'$), so $D+1\le4\lambda/\log\frac\rho{4r}$; finally $\log\frac\rho{4r}=1+\log(c_3\sqrt\lambda/r)$. $\square$

**Lemma 2.5 (one cell).** If $g_1\ge g_1'$, $Q$ is a $k$-cell, $\lambda\ge g_1$ and $16m\Lambda_{a_Q}\le\lambda$, then at most $(4\lambda/\log(c_4\sqrt\lambda))^k\le(4\lambda)^k$ peaks $x\in Q$ have $g(x)\le\lambda$.
*Proof.* The same argument on $\bar Q$ with the Taylor polynomial at the centre of $Q$: $|u-P|\le2^kS\rho^{-(D+1)}$, $\rho=c_4\sqrt\lambda\ge e$, $S\le e^{\lambda/8}$, $D\ge1$ minimal with $(D+1)\log\rho\ge2\lambda$. $\square$

**Covering remark.** For $r\ge c_3\sqrt\lambda$ the set $\{z\in\Pi:|z-x_0|_\infty\le r\}$ is covered by $\le C(r/\sqrt\lambda)^k$ cubes of sup-diameter $\le c_3\sqrt\lambda$; a cube containing one tame peak with $g\le\lambda$ contains at most $1+C_3\lambda^k$ of them, by (2.1). So the number of tame peaks $z\in\Pi$ with $|z-x_0|_\infty\le r$, $g(z)\le\lambda$ is
$$\le C(r\sqrt\lambda)^k\qquad(r\ge c_3\sqrt\lambda,\ \lambda\ge g_1,\ x_0\in\Pi).\tag{2.2}$$

## 3. A determinant bound for arbitrary configurations

Fix $\alpha:=\frac1{5\mathfrak a}$, $\mathsf R:=\max(12/\alpha,6)$, $\varepsilon_0:=\frac1{80(m+1)}$ (so $\varepsilon_0\le\alpha\mathsf R/72$ and $10\varepsilon_0\le\frac12$).

**Definition 3.1.** Let $C_{10}\ge1$. A *configuration* is a finite family $(y_i,j_i)_{i\le n}$ with distinct $y_i\in\bigcup\mathcal P$ and integers $j_i\ge1$. Put $R_i:=(\mathsf Rj_i)^{1/2}$ and
$\mathcal N_i:=\{i'\ne i:\ y_{i'}\in\Pi(y_i),\ |y_{i'}-y_i|\le R_i,\ j_{i'}\le2j_i\}$. It is *admissible* if
(a) $\sum_{i'\in\mathcal N_i}\log\frac{eR_i}{|y_{i'}-y_i|}\le2\varepsilon_0j_i$ for every $i$; (b) $\#\{i:|y_i-z|\le(\mathsf R\lambda)^{1/2},\ j_i\le\lambda\}\le C_{10}\lambda^m$ for all $z\in\mathbb R^m$, $\lambda\ge1$.

**Lemma 3.2.** There are $C$, and $G_0$ depending also on $C_{10}$, such that for every admissible configuration with $j_i\ge G_0$ for all $i$, the covariance matrix $\Sigma$ of the vector $V=\bigl(F(y_i),\partial_lF(y_i)\ (l\in I)\bigr)_{i\le n}$ satisfies $(\det\Sigma)^{-1/2}\le\prod_iCe^{j_i/8}$.

*Proof.* **Step 1 (duality).** Let $h_{i,l}\in H$ ($i\le n$, $l\in I_0:=\{0\}\cup I$), $\mathcal A:=(\partial_{l'}h_{i,l}(y_{i'}))_{(i,l),(i',l')}=(\langle h_{i,l},v_{y_{i'},l'}\rangle)$. $\Sigma$ is the Gram matrix of the $v_{y_{i'},l'}$. By the Cauchy–Schwarz inequality in the exterior power of $H$ and Hadamard's inequality,
$$(\det\mathcal A)^2\le\det(\langle h_{i,l},h_{i',l'}\rangle)\,\det\Sigma\le\prod_{i,l}\|h_{i,l}\|_H^2\ \det\Sigma .\tag{3.1}$$
**Step 2 (the functions).** For $i\le n$ let $\mathcal T_i$ index the following factors $\ell_\tau(w)$, affine functions on $\mathbb C^m$ with $\ell_\tau(y_i)=1$:
for $i'\in\mathcal N_i$: $\ell_\tau(w)=\frac{(w-y_{i'})\cdot e}{t_\tau}$, $t_\tau=|y_i-y_{i'}|$, $e=(y_i-y_{i'})/t_\tau$; for $l\notin I$ and $v\in\delta_0\mathbb Z$ with $0<|v-(y_i)_l|\le R_i$: $\ell_\tau(w)=\frac{w_l-v}{(y_i)_l-v}$, $t_\tau=|(y_i)_l-v|$. In all cases $t_\tau\le R_i$ and
$|\ell_\tau(w)|\le1+|w-y_i|/t_\tau$. Put
$$h_i(w)=\prod_{\tau\in\mathcal T_i}\ell_\tau(w)^2\;e^{-\alpha(w-y_i)\cdot(w-y_i)},\quad b_i=\nabla h_i(y_i),\quad h_{i,0}=(1-b_i\cdot(w-y_i))h_i,\quad h_{i,l}=(w-y_i)_l\,h_i\ (l\in I).$$
They are entire and real on $\mathbb R^m$. *Size.* $L_i:=\sum_{\tau}\log\frac{eR_i}{t_\tau}\le2\varepsilon_0j_i+\sum_{l\notin I}2\sum_{1\le q\le R_i/\delta_0}\log\frac{eR_i}{q\delta_0}\le2\varepsilon_0j_i+4mR_i/\delta_0\le3\varepsilon_0j_i$ for $j_i\ge G_0$ (as $\sum_{q\le N}\log\frac{eN}q\le2N$). As each term is $\ge1$, $\#\mathcal T_i\le L_i$.
With $\omega=|w-y_i|/R_i$, $\log(1+\frac{|w-y_i|}{t_\tau})\le\log(1+\omega)+\log(1+\frac{R_i}{t_\tau})\le\omega+\log\frac{eR_i}{t_\tau}$. Hence, using $6\varepsilon_0j_i\omega=6\varepsilon_0(j_i/\mathsf R)^{1/2}|w-y_i|\le\frac\alpha8|w-y_i|^2+\frac{72\varepsilon_0^2}{\alpha\mathsf R}j_i$,
$$|h_i(w)|\le\exp\bigl(2L_i(1+\omega)-\alpha|\operatorname{Re}w-y_i|^2+\alpha|\operatorname{Im}w|^2\bigr)\le e^{7\varepsilon_0j_i}\exp\bigl(-\tfrac{7\alpha}8|\operatorname{Re}w-y_i|^2+\tfrac{9\alpha}8|\operatorname{Im}w|^2\bigr).$$
Also $|b_i|\le2\sum_\tau t_\tau^{-1}\le2\sum_\tau\frac{eR_i}{t_\tau}\le2e^{L_i}$ (as $R_i\ge1$ and $\sum x_\tau\le\prod x_\tau$ for numbers $x_\tau\ge2$; $b_i=0$ if $\mathcal T_i=\varnothing$). Therefore, for all $l\in I_0$,
$$|h_{i,l}(w)|\le Ce^{10\varepsilon_0j_i}\exp\bigl(-\tfrac{3\alpha}4|\operatorname{Re}w-y_i|^2+\tfrac{5\alpha}4|\operatorname{Im}w|^2\bigr).\tag{3.2}$$
By (1.2) and $\frac{5\alpha}2=\frac1{2\mathfrak a}<\frac1{\mathfrak a}$: $h_{i,l}\in H$ and $\|h_{i,l}\|_H\le Ce^{10\varepsilon_0j_i}$.

**Step 3 (the matrix).** *Diagonal blocks:* $h_i(y_i)=1$, so $\partial_{l'}h_{i,l}(y_i)=\delta_{l,l'}$ for $l,l'\in I_0$. *Killed points:* if $i'\in\mathcal N_i$, or if $y_{i'}\notin\Pi(y_i)$ and $|y_{i'}-y_i|\le R_i$, then some factor $\ell_\tau^2$ vanishes to second order at $y_{i'}$, so the $(i,\cdot),(i',\cdot)$ block is $0$. *All other* $i'\ne i$: by (3.2) and
Cauchy's estimates on the unit polydisc at $y_{i'}$ (there $|\operatorname{Re}w-y_i|^2\ge\frac23|y_{i'}-y_i|^2-2m$), the entries are at most $Ce^{10\varepsilon_0j_i-\frac\alpha2|y_{i'}-y_i|^2}$; and for these either ($\gamma$) $|y_{i'}-y_i|\le R_i$ and $j_{i'}>2j_i$, or ($\delta$) $|y_{i'}-y_i|>R_i$.
Let $\mathcal A'_{(i,l),(i',l')}=e^{j_i-j_{i'}}\mathcal A_{(i,l),(i',l')}$; this is a conjugation by a diagonal matrix, so $\det\mathcal A'=\det\mathcal A$, and the diagonal blocks are unchanged. Off-diagonal row sums:
($\gamma$) $e^{(1+10\varepsilon_0)j_i-j_{i'}}\le e^{-j_{i'}/4}$, and by (b) at most $C_{10}j^m$ indices $i'$ have $j_{i'}=j$ and $|y_{i'}-y_i|\le R_i\le(\mathsf Rj)^{1/2}$; the sum is $\le C\sum_{j\ge G_0}C_{10}j^me^{-j/4}$.
($\delta$) As $\frac\alpha4|y_{i'}-y_i|^2\ge\frac\alpha4\mathsf Rj_i\ge3j_i$, the entry of $\mathcal A'$ is $\le Ce^{(1+10\varepsilon_0-3)j_i-j_{i'}-\frac\alpha4|y_{i'}-y_i|^2}\le Ce^{-G_0}e^{-j_{i'}-\frac\alpha4|y_{i'}-y_i|^2}$. A unit cell $Q_b$ contains at most $C_{10}j^m$ points with $j_{i'}=j$ ($G_0\ge m$), so $\sum_{y_{i'}\in Q_b}e^{-j_{i'}}\le\sum_{j\ge G_0}C_{10}j^me^{-j}\le1$ and
$\sum_be^{-\frac\alpha4\operatorname{dist}(y_i,Q_b)^2}\le C$; the sum is $\le Ce^{-G_0}$. For $G_0$ large all off-diagonal absolute row sums of $\mathcal A'$ (there are $k+1\le m+1$ columns per point) are $\le\frac14$; by Gershgorin every eigenvalue of $\mathcal A'$ has modulus $\ge\frac34$, so $|\det\mathcal A|\ge(3/4)^{n(k+1)}$. With (3.1) and
$\|h_{i,l}\|_H\le Ce^{10\varepsilon_0j_i}$: $(\det\Sigma)^{-1/2}\le\prod_i(\frac43Ce^{10\varepsilon_0j_i})^{k+1}\le\prod_iC'e^{j_i/8}$, as $10\varepsilon_0(k+1)\le\frac18$. $\square$

*Remark.* No separation of the cells is assumed: arbitrary clusters inside a cell and arbitrary interaction between cells are allowed; what is used is (a), a bound for the logarithmic energy of the configuration by the size of the exponents $j_i$.

## 4. Choosing few peaks with small logarithmic energy

For a finite set $X\subset\bigcup\mathcal P$ of tame peaks, $x\in X$ and $Y\subset X$ put $R_x:=(\mathsf Rg(x))^{1/2}$, $X_x:=\{z\in X\cap\Pi(x):z\ne x,\ |z-x|\le2R_x,\ g(z)\le3g(x)\}$,
$L_Y(x):=\sum_{z\in Y\cap X_x}\log\frac{2eR_x}{|z-x|}$, and for $p:X\to[0,1]$, $S_p(x):=\sum_{z\in X_x}p(z)\log\frac{2eR_x}{|z-x|}$.

**Lemma 4.1 (random selection).** If $S_p(x)\le\frac{\varepsilon_0}2g(x)$ for all $x\in X$, there is $Y\subset X$ with $L_Y(x)\le\varepsilon_0g(x)$ for all $x\in Y$ and $\sum_{x\in Y}g(x)\ge\frac12\sum_{x\in X}p(x)g(x)$.
*Proof.* Let $Y_0$ contain each $z\in X$ independently with probability $p(z)$ (an auxiliary randomization, $X$ being fixed), $Y=\{x\in Y_0:L_{Y_0}(x)\le\varepsilon_0g(x)\}$. $L_{Y_0}(x)$ is independent of $\{x\in Y_0\}$ and has mean $S_p(x)$, so by Markov's inequality $\mathbb E\sum_Yg\ge\sum_Xp(x)g(x)(1-\frac12)$. Take a realization that is at
least the mean; $L_Y\le L_{Y_0}$. $\square$

**Lemma 4.2 (energy bounds).** There is $C_7$ such that $S_p(x)\le C_7\theta g(x)$ for all $x\in X$ and $\theta\in(0,1]$ in each of the following cases.
(I) $k=2$, $p=\theta/g$, and $X$ satisfies, with $c_*:=(2/c_3)^2$ and some constant $C_6$:
$$\sum_{z\in X\cap\Pi(x),\ |z-x|_\infty\le r,\ g(z)\le c_*r^2}\frac1{g(z)}\le C_6r^2\qquad(x\in X,\ r>0).\tag{4.1}$$
(II) $k\ge3$, $K:=|X|\ge1$, $p=\theta K^{2/k-1}/g$. (III) $k\ge2$, $\lambda_0\le g<2\lambda_0$ on $X$, $p=\theta\lambda_0^{1-k}$. ($C_7$ depends on $C_6$ in case (I).)

*Proof.* Fix $x$, $\lambda=g(x)$, $R=2R_x=2(\mathsf R\lambda)^{1/2}$, $t_z=|z-x|_\infty\le|z-x|$, so $\log\frac{eR}{|z-x|}\le\log\frac{eR}{t_z}=1+\int_{t_z}^R\frac{dr}r$. For $\lambda'=2^j$ let $\mathcal Z_{\lambda'}=\{z\in X_x:\lambda'/2<g(z)\le\lambda'\}$; only $g_1\le\lambda'\le6\lambda$ matter.

(I) *Far part*, $g(z)\le c_*t_z^2$: with $\Psi(r)=\sum_{t_z\le r,\,g(z)\le c_*t_z^2}g(z)^{-1}\le C_6r^2$ the contribution to $S_p(x)/\theta$ is $\Psi(R)+\int_0^R\Psi(r)\frac{dr}r\le\frac32C_6R^2\le C\lambda$. *Near part*, $g(z)>c_*t_z^2$: for $z\in\mathcal Z_{\lambda'}$, $t_z<(\lambda'/c_*)^{1/2}=\frac12c_3\sqrt{\lambda'}$, and by (2.1)
$$\sum_{z\in\mathcal Z_{\lambda'},\rm near}\log\frac{eR}{t_z}\le C_3\lambda'^2\log\frac{eR}{c_3\sqrt{\lambda'}}+\int_0^{c_3\sqrt{\lambda'}}\frac{C_3\lambda'^2}{(1+\log(c_3\sqrt{\lambda'}/r))^2}\frac{dr}r\le C\lambda'^2\Bigl(1+\log^+\frac\lambda{\lambda'}\Bigr).$$
Multiply by $2/\lambda'$ and sum over dyadic $\lambda'\le6\lambda$: $\le C\lambda$.

(II) Let $\mathsf N(r)=\#\{z\in\mathcal Z_{\lambda'}:t_z\le r\}$. By (2.1), (2.2): $\mathsf N(r)\le\min\{K,C\lambda'^k(1+\log\frac{c_3\sqrt{\lambda'}}r)^{-k}\}$ for $r\le c_3\sqrt{\lambda'}$, and $\mathsf N(r)\le\min\{K,C(r\sqrt{\lambda'})^k\}$ for $r\ge c_3\sqrt{\lambda'}$. With $s=\log(c_3\sqrt{\lambda'}/r)$,
$$\int_0^{c_3\sqrt{\lambda'}}\mathsf N\frac{dr}r\le\int_0^\infty\min\{K,C\lambda'^k(1+s)^{-k}\}ds\le C\min\{\lambda'^k,K^{1-\frac1k}\lambda'\},$$
[the second bound: if $U:=(C\lambda'^k/K)^{1/k}\ge1$ the integral is $\le KU+KU/(k-1)$; if $U<1$ it is $\le C\lambda'^k\le C'\lambda'K^{1-1/k}$], and, with $\mathcal Y=(\lambda\lambda')^{k/2}$, $\mathsf N(R)+\int_{c_3\sqrt{\lambda'}}^R\mathsf N\frac{dr}r\le C\min\{K,\mathcal Y\}(1+\log^+\frac{\mathcal Y}K)$. So
$$\frac{S_p(x)}\theta\le CK^{\frac2k-1}\sum_{\lambda'\le6\lambda}\frac1{\lambda'}\Bigl[\min\{\lambda'^k,K^{1-\frac1k}\lambda'\}+\min\{K,\mathcal Y\}\bigl(1+\log^+\tfrac{\mathcal Y}K\bigr)\Bigr].$$
First terms: $\sum_{\lambda'\le6\lambda}\min\{\lambda'^{k-1},K^{1-1/k}\}$ is $\le C\lambda^{k-1}$ if $6\lambda\le K^{1/k}$, and then the contribution is $\le C\lambda(\lambda K^{-1/k})^{k-2}\le C\lambda$; otherwise it is $\le CK^{1-1/k}(1+\log\frac{6\lambda}{K^{1/k}})$ and the contribution is $\le CK^{1/k}(1+\log\frac{6\lambda}{K^{1/k}})\le C\lambda$.
Second terms: with $q=\lambda\lambda'/K^{2/k}$ one has $\mathcal Y=q^{k/2}K$ and $K^{2/k}/\lambda'=\lambda/q$, so the contribution is $\le C\lambda\sum_qq^{-1}\min\{1,q^{k/2}\}(1+\log^+q)$ over a dyadic progression $q$, which is $\le C\lambda$ because $k/2>1$.

(III) All $z\in X_x$ have $g(z)\le2\lambda_0$, and $\lambda_0\le\lambda<2\lambda_0$; by (2.1), (2.2) with $2\lambda_0$, $\sum_{z\in X_x}\log\frac{eR}{t_z}\le C\lambda_0^k(1+\int_0^\infty\frac{ds}{(1+s)^k})\le C\lambda_0^k$; multiply by $p$. $\square$

**Lemma 4.3 (removing exceptional peaks, $k=2$).** Let $k=2$, $A_0:=8C_3c_*^2$, and let $X$ be a finite set of tame peaks such that $\#\{z\in X\cap\Pi(x):|z-x|_\infty\le1\}\ge A_0$ for each $x\in X$. There is $X'\subset X$ with $|X'|\ge\frac34|X|$ that satisfies (4.1) with $C_6$ depending only on the standing parameters.
*Proof.* Work in each plane separately; $B(x,r)=\{z\in\Pi(x):|z-x|_\infty\le r\}$, $n(\cdot)=\#(X\cap\cdot)$. For $x\in X$ let $r_x$ be the largest $r\ge1$ with $n(B(x,r))\ge A_0r^4$; it exists, and $n(B(x,r))<A_0r^4$ for $r>r_x$. Choose greedily by decreasing $r_x$ points $x_1,x_2,\dots$ with disjoint
$B_i=B(x_i,r_i)$, $r_i=r_{x_i}$, such that every $B(x,r_x)$ meets some $B_i$ with $r_i\ge r_x$; then $X\subset\bigcup B_i^*$, $B_i^*=B(x_i,2r_i)$, and $n(B_i^*)\le16A_0r_i^4$. Let $X'$ be the set of $x\in X$ that satisfy $g(x)>c_*r_i^2$ for every $i$ with $x\in B_i^*$. By (2.1) with $\lambda=c_*r_i^2$ (so $c_3\sqrt\lambda=2r_i$; if
$\lambda<g_1$ there is nothing to count), $\#\{z\in X\cap B_i^*:g(z)\le c_*r_i^2\}\le1+C_3c_*^2r_i^4\le\frac14A_0r_i^4\le\frac14n(B_i)$. As the $B_i$ are disjoint, $|X\setminus X'|\le\frac14|X|$. For $x\in X$, $r>0$: if $z\in X'\cap B(x,r)$, $g(z)\le c_*r^2$ and $z\in B_i^*$, then $r_i<r$ and
$B_i\subset B(x,4r)$. So the sum in (4.1) is $\le\sum_{i:B_i\subset B(x,4r)}\frac{16A_0r_i^4}{c_*r_i^2}\le\frac{4A_0}{c_*}\sum_{i:B_i\subset B(x,4r)}|B_i|\le Cr^2$, where $|B_i|=4r_i^2$ is the area. $\square$

**Constants.** From now on $\theta:=\min\{1,\varepsilon_0/(2C_7)\}$, so that Lemma 4.1 applies in the cases (I)–(III).

## 5. The union bound

**Constants.** By (2.1), (2.2) and the covering of a ball of radius $(\mathsf R\lambda)^{1/2}+1$ by $\le C\lambda^{(m-k)/2}$ planes of $\mathcal P$, there is $C_{10}$ (independent of $g_1\ge g_1'$) such that for every $z\in\mathbb R^m$ and $\lambda\ge1$ the number of tame peaks $x\in\bigcup\mathcal P$ with $|x-z|\le(\mathsf R\lambda)^{1/2}+1$,
$g(x)\le\lambda+1$ is $\le C\lambda^{\frac{m-k}2+k}\le C_{10}\lambda^m$ (it is $0$ if $\lambda+1<g_1$). Let $G_0$ be as in Lemma 3.2 for this $C_{10}$; we fix $g_1:=\max(g_1',G_0+1)$, an integer.
Order of choice (no circularity): $\alpha,\mathsf R,\varepsilon_0$; then $c_4,c_3,C_3,g_1'$ (Lemma 2.4); then $c_*,A_0,C_6,C_7,\theta$; then $C_{10}$; then $G_0$ and $g_1$; finally $\kappa_0$, resp. $M$, in §6.

**Lemma 5.1.** Let $\mathcal C$ be a finite non-empty set of $k$-cells, $\mathcal G\ge0$, $n_0\ge1$ an integer, $\gamma\ge g_1$ real. Let $E$ be the event that there is a finite set $Y\subset\bigcup\mathcal C$ of tame peaks with $|Y|\ge n_0$, $g\ge\gamma$ on $Y$, $\sum_Yg\ge\mathcal G$ and $L_Y(x)\le\varepsilon_0g(x)$ for all $x\in Y$. Then
$$\mathbb P^*(E)\le e^{-\mathcal G/4}\sum_{n\ge n_0}\frac1{n!}\bigl(C|\mathcal C|e^{-\gamma/4}\bigr)^n .$$
*Proof.* Let $\delta=1/N$, $N\ge2$, and let $E_N$ be the event that for some $n\ge n_0$ there are an admissible configuration $(y_i,j_i)_{i\le n}$ (Definition 3.1 with the above $C_{10}$) with $y_i\in\{x\in\Pi(y_i):x_I\in\delta\mathbb Z^I\}$ within sup-distance $\delta$ of a cell of $\mathcal C$ of the same plane, $j_i\ge\lfloor\gamma\rfloor$, $\sum(j_i+1)\ge\mathcal G$, and
$$|F(y_i)-\ell|\le2e^{-j_i},\qquad|\partial_lF(y_i)|\le C_{11}\,\delta\,e^{(j_i+1)/(16m)}\ \ (l\in I)\quad\text{for all }i\le n.\tag{5.1}$$
*$E\subset\liminf_NE_N$.* Given $\omega\in E$ and $Y=\{x_1,\dots,x_n\}$, let $j_i=\lfloor g(x_i)\rfloor$ and let $y_i$ be a point of the grid in $\Pi(x_i)$ nearest to $x_i$. For $N\ge N(\omega)$: the $y_i$ are distinct, $|y_i-y_{i'}|\ge\frac12|x_i-x_{i'}|$; by Lemma 1.3(ii), $\nabla_IF(x_i)=0$ and tameness ($\Lambda_{a(x_i)}\le\frac{g(x_i)}{16m}\le\frac{j_i+1}{16m}$),
$|\partial_lF(y_i)|\le C\delta e^{\Lambda_{a(x_i)}}$, and $|F(y_i)-\ell|\le e^{-j_i}+C\delta^2e^{\Lambda_{a(x_i)}}\le2e^{-j_i}$: this is (5.1). Condition (a): if $i'\in\mathcal N_i$, then $x_{i'}\in\Pi(x_i)$, $|x_{i'}-x_i|\le(\mathsf Rj_i)^{1/2}+2m\delta\le2R_{x_i}$, $g(x_{i'})<2j_i+1\le3g(x_i)$ and $\log\frac{eR_i}{|y_{i'}-y_i|}\le\log\frac{2eR_{x_i}}{|x_{i'}-x_i|}$, so
the sum in (a) is $\le L_Y(x_i)\le\varepsilon_0(j_i+1)\le2\varepsilon_0j_i$. Condition (b) holds by the choice of $C_{10}$, and $j_i\ge\lfloor\gamma\rfloor\ge G_0$.
*Bound for $\mathbb P(E_N)$.* For a fixed admissible configuration the vector $V$ has density $\le(2\pi)^{-n(k+1)/2}(\det\Sigma)^{-1/2}\le\prod_iCe^{j_i/8}$ (Lemma 3.2), and (5.1) describes a box of volume $\prod_i4e^{-j_i}(2C_{11}\delta e^{(j_i+1)/(16m)})^k\le\prod_iC\delta^ke^{-j_i+j_i/16}$. There are at most $C|\mathcal C|\delta^{-k}$
choices for each $y_i$. Summing over unordered configurations,
$$\mathbb P(E_N)\le\sum_{n\ge n_0}\frac1{n!}\sum_{j_1,\dots,j_n\ge\lfloor\gamma\rfloor,\ \sum(j_i+1)\ge\mathcal G}\ \prod_{i=1}^nC|\mathcal C|e^{-j_i/2}\le e^{-\mathcal G/4}\sum_{n\ge n_0}\frac1{n!}\Bigl(C|\mathcal C|\sum_{j\ge\lfloor\gamma\rfloor}e^{-j/4}\Bigr)^n,$$
because $\frac{j_i}2\ge\frac{j_i}4+\frac{j_i+1}4-\frac14$. The bound does not depend on $N$; use Fatou's lemma. $\square$

This is the limit of a Kac–Rice computation: the grid sum supplies $\delta^{-k}$, the $k$ gradient conditions $\delta^k$, and the gain is the smallness $e^{-g(x)}$ of the critical value; the density may blow up only through the logarithmic energy, which is controlled by the selection of Lemma 4.1.

## 6. Joint tails (claim P3)

**Theorem 6.1.** Let $2\le k\le m$ and let $\mathcal P$ be as in 1.5. The constants depend only on $m$, the constants of (1.1) and $\delta_0$ (and on $\eta$ in (i)); they do not depend on $\ell$.
(ii) For every finite non-empty set $\mathcal C$ of $k$-cells and integers $\kappa_Q\ge1$: $\mathbb P^*\{N^*(Q)\ge\kappa_Q\ \forall Q\in\mathcal C\}\le C^{|\mathcal C|}\exp\bigl(-c(\sum_{\mathcal C}\kappa_Q)^{2/k}\bigr)$.
(i) For every $\eta\in(0,1]$ there are $M\in\mathbb N$, $c>0$ with $\mathbb P^*\{\sum_{\mathcal C}N^*(Q)\mathbf 1[N^*(Q)\ge M]\ge\eta|\mathcal C|\}\le\exp(-c(\eta|\mathcal C|)^{2/k})$ for every finite non-empty $\mathcal C$ (hence also for $\eta>1$, by monotonicity).

For $k=m$ this is P3 for all cells (no separation), for every field (1.1) and every level. For $k=m=2$, (ii) is the joint exponential tail $\prod_aCe^{-c\kappa_a}$.

**6.1 Proof of (ii).** Let $\kappa_0$ be a large constant. Cells with $\kappa_Q<\kappa_0$ may be dropped: $(\sum_{\mathcal C}\kappa_Q)^{2/k}\le(\sum_{\kappa_Q\ge\kappa_0}\kappa_Q)^{2/k}+\kappa_0|\mathcal C|$, as $2/k\le1$. So let all $\kappa_Q\ge\kappa_0$, and put $\lambda_Q:=\frac18\kappa_Q^{1/k}\ge g_1$.
For $A\subset\mathcal C$ let $E_A$ be the event that $N^*(Q)\ge\kappa_Q$ for all $Q\in\mathcal C$ and $A=\{Q:16m\Lambda_{a_Q}>\lambda_Q\}$. By Lemma 1.2 (multiplicity $N_0$),
$$\mathbb P^*(E_A)\le\prod_{Q\in A}C\exp\Bigl(-\frac c{N_0}\exp\frac{\kappa_Q^{1/k}}{128m}\Bigr)\le C^{|A|}\exp\Bigl(-\sum_A\kappa_Q\Bigr).\tag{6.1}$$
Let $A\ne\mathcal C$ and $s=\sum_{\mathcal C\setminus A}\kappa_Q$. On $E_A$, for $Q\notin A$, Lemma 2.5 with $\lambda=\lambda_Q$ shows that at most $(4\lambda_Q)^k=2^{-k}\kappa_Q\le\frac14N^*(Q)$ peaks in $Q$ have $g\le\lambda_Q$; the others are tame. Let $X$ be the set of all these tame peaks, $Q\in\mathcal C\setminus A$; $|X|\ge\frac34s$, and
every $x\in X$ has at least $\frac34\kappa_0$ points of $X$ in its cell, hence at sup-distance $\le1$.
*If $k=2$*: for $\frac34\kappa_0\ge A_0$, Lemma 4.3 gives $X'\subset X$, $|X'|\ge\frac34|X|$, with (4.1); Lemmas 4.2(I) and 4.1 with $p=\theta/g$ on $X'$ give $Y\subset X'$ with $L_Y\le\varepsilon_0g$ on $Y$ and $\sum_Yg\ge\frac12\theta|X'|\ge\frac14\theta s$.
*If $k\ge3$*: Lemmas 4.2(II) and 4.1 with $p=\theta|X|^{2/k-1}/g$ give $Y$ with $L_Y\le\varepsilon_0g$ on $Y$ and $\sum_Yg\ge\frac12\theta|X|^{2/k}\ge\frac14\theta s^{2/k}$.
In both cases Lemma 5.1 with $\mathcal G=\frac14\theta s^{2/k}$, $n_0=1$, $\gamma=g_1$ gives $\mathbb P^*(E_A)\le C^{|\mathcal C|}\exp(-\frac\theta{16}s^{2/k})$. Together with (6.1), and since the minimum of two numbers is at most their geometric mean,
$$\mathbb P^*(E_A)\le C^{|\mathcal C|}\exp\Bigl(-\frac12\sum_A\kappa_Q-\frac\theta{32}\Bigl(\sum_{\mathcal C\setminus A}\kappa_Q\Bigr)^{2/k}\Bigr)\le C^{|\mathcal C|}\exp\Bigl(-c\Bigl(\sum_{\mathcal C}\kappa_Q\Bigr)^{2/k}\Bigr).$$
Sum over the $2^{|\mathcal C|}$ sets $A$. $\square$

**Lemma 6.2 (summation).** Let $(V_Q)_{Q\in\mathcal C}$ be $[0,\infty]$-valued functions on the probability space, $\mathcal C$ finite, with $\mathbb P^*\{V_Q\ge\kappa_Q\ \forall Q\in B\}\le C_0^{|B|}\exp(-c_0\sum_B\kappa_Q)$ for all non-empty $B\subset\mathcal C$ and integers $\kappa_Q\ge1$. For $\eta\in(0,1]$ there is $M_0(C_0,c_0,\eta)$ such that for integers $M\ge M_0$ and all
$s\ge\eta|\mathcal C|$, $s>0$: $\mathbb P^*\{\sum_QV_Q\mathbf 1[V_Q\ge M]\ge s\}\le e^{-c_0s/8}$.
*Proof.* Let $B=\{Q:V_Q\ge M\}$, $\kappa_Q=\lfloor V_Q\rfloor\ge M$ (finite off a null set); $\sum_B\kappa_Q\ge s/2$. By countable subadditivity the probability is at most
$\sum_{B\ne\varnothing}\sum_{\kappa_Q\ge M,\ \sum_B\kappa_Q\ge s/2}C_0^{|B|}e^{-c_0\sum_B\kappa_Q}\le e^{-c_0s/4}\bigl(1+C_0\sum_{\kappa\ge M}e^{-c_0\kappa/2}\bigr)^{|\mathcal C|}\le e^{-c_0s/4+\epsilon_M|\mathcal C|}$ with $\epsilon_M\to0$; take $\epsilon_M\le c_0\eta/8$. $\square$

**6.2 Proof of (i) for $k=2$.** By (ii), Lemma 6.2 applies to $V_Q=N^*(Q)$, with $s=\eta|\mathcal C|$. $\square$

**6.3 Proof of (i) for $k\ge3$.** Let $M$ be large (depending on $\eta$), $\mathfrak t:=\max(\eta|\mathcal C|,M)$, and let the event $E=\{\sum_{\mathcal C}N^*(Q)\mathbf 1[N^*(Q)\ge M]\ge\eta|\mathcal C|\}$ occur; then the sum, call it $K_0$, is $\ge\mathfrak t$. Call $Q$ *wild* if $V_Q:=(128m\Lambda_{a_Q})^k>N^*(Q)$. By Lemma 1.2 the $V_Q$ satisfy the hypothesis of Lemma 6.2, so
$$\mathbb P^*\Bigl\{\sum_{Q\ \rm wild,\ N^*(Q)\ge M}N^*(Q)\ge\frac{\mathfrak t}2\Bigr\}\le\mathbb P\Bigl\{\sum_QV_Q\mathbf 1[V_Q\ge M]\ge\frac{\mathfrak t}2\Bigr\}\le e^{-c\mathfrak t}\qquad(M\ge M(\eta)).$$
Off this event the non-wild $Q$ with $N^*(Q)\ge M$ carry at least $\frac12K_0\ge\frac12\mathfrak t$ peaks. For such $Q$, Lemma 2.5 with $\lambda=\frac18N^*(Q)^{1/k}$ (allowed, since $16m\Lambda_{a_Q}\le\lambda$) shows that at least $\frac34N^*(Q)$ peaks in $Q$ have $g>\frac18N^*(Q)^{1/k}\ge g_2:=\frac18M^{1/k}\ge g_1$; they are tame. Let $X$ be the set of all of
them, $K:=|X|\ge\frac14\mathfrak t$.

*Case 1: at least half of the $x\in X$ have $g(x)\ge K^{1/(2k)}$.* Let $X_1$ be the set of these, $|X_1|\ge\frac18\mathfrak t$. Lemmas 4.2(II), 4.1 with $p=\theta|X_1|^{2/k-1}/g$ on $X_1$ give $Y$ with $L_Y\le\varepsilon_0g$, $\sum_Yg\ge\mathcal G:=\frac12\theta(\mathfrak t/8)^{2/k}$ and $g\ge\gamma:=\max(g_2,(\mathfrak t/4)^{1/(2k)})$ on $Y$. By Lemma 5.1 the probability is
at most $e^{-\mathcal G/4}\exp(C|\mathcal C|e^{-\gamma/4})\le e^{1-\mathcal G/4}$, because $|\mathcal C|\le\mathfrak t/\eta$ and $\frac{C\mathfrak t}\eta\exp(-\frac14(\mathfrak t/4)^{1/(2k)})\le1$ for $\mathfrak t\ge M\ge M(\eta)$.

*Case 2: more than half of the $x\in X$ have $g(x)<K^{1/(2k)}$.* With $\lambda_j=2^jg_2$ and $X_j=\{x\in X:\lambda_j\le g(x)<2\lambda_j\}$ there is $j\ge0$ with $\lambda_j<K^{1/(2k)}$ and $|X_j|\ge2^{-j-2}K$ (otherwise the sets $X_j$ would contain fewer than $K/2$ points). Lemmas 4.2(III), 4.1 with $p=\theta\lambda_j^{1-k}$ on $X_j$ give $Y\subset X_j$ with $L_Y\le\varepsilon_0g$ on $Y$ and
$\sum_Yg\ge\frac12\theta\lambda_j^{2-k}2^{-j-2}K\ge\frac\theta8\lambda_j^{1-k}K$ (as $2^{-j}=g_2/\lambda_j\ge1/\lambda_j$), so $|Y|\ge\frac1{2\lambda_j}\sum_Yg\ge n_j:=\frac\theta{16}\lambda_j^{-k}K_j$, $K_j:=\max(\frac{\mathfrak t}4,\lambda_j^{2k})\le K$. For fixed $j$ use Lemma 5.1 with $\gamma=\lambda_j$, $n_0=\lceil n_j\rceil$, $\mathcal G=n_0\lambda_j$:
$$\mathbb P^*\le e^{-n_0\lambda_j/4}\sum_{n\ge n_0}\Bigl(\frac{eC|\mathcal C|e^{-\lambda_j/4}}n\Bigr)^n,\qquad\frac{|\mathcal C|}{n}\le\frac{\mathfrak t/\eta}{n_j}\le\frac{64}{\eta\theta}\lambda_j^k ,$$
so for $g_2\ge g_3(\eta)$ each base is $\le\frac12$ and the probability is $\le e^{-n_j\lambda_j/4}=\exp(-\frac\theta{64}\lambda_j^{1-k}K_j)$. As $\lambda_j\le K_j^{1/(2k)}$, $\lambda_j^{1-k}K_j\ge K_j^{(k+1)/(2k)}\ge(\mathfrak t/4)^{2/k}$ (here $k\ge3$ is used), and $\lambda_j^{1-k}K_j\ge\lambda_j^{k+1}$. So the sum over $j$ is at most
$\exp(-\frac\theta{128}(\frac{\mathfrak t}4)^{2/k})\sum_j\exp(-\frac\theta{128}\lambda_j^{k+1})\le\exp(-\frac\theta{128}(\frac{\mathfrak t}4)^{2/k})$ for $M$ large.

Altogether $\mathbb P^*(E)\le e^{-c\mathfrak t}+e^{1-c\mathfrak t^{2/k}}+e^{-c\mathfrak t^{2/k}}\le\exp(-c'\mathfrak t^{2/k})$ for $M$ large, and $\mathfrak t\ge\eta|\mathcal C|$. $\square$

*Why (i) needs its own proof for $k\ge3$.* The number of ways to choose the cells with $N^*\ge M$ and their counts is exponential in $\sum\kappa_Q$, while (ii) only gains $(\sum\kappa_Q)^{2/k}$. The selection above pays only for the cells that contain points of $Y$.

## 7. One box (claim P4)

**Theorem 7.1.** For all integers $\kappa\ge2$: $\mathbb P^*\{N^*(B(0,1))\ge\kappa\}\le C\exp(-c\kappa^{2/m}\log\kappa)$; the same holds with $B(0,1)$ replaced by a $k$-dimensional unit ball in a plane of $\mathcal P$ and $\kappa^{2/k}\log\kappa$.
*Proof.* The ball meets at most $3^k$ cells, so it suffices to bound $\mathbb P^*\{N^*(Q)\ge\kappa\}$ for one $k$-cell and large $\kappa$. Let $d=\kappa^{1/k}$ and $\lambda_*=c_5d\log d$, $c_5$ small. $\mathbb P\{16m\Lambda_{a_Q}>\lambda_*\}\le C\exp(-c\,e^{cd\log d})$ is negligible. Otherwise, by Lemma 2.5, at most
$(4\lambda_*/\log(c_4\sqrt{\lambda_*}))^k\le(16c_5d)^k\le\frac14\kappa$ peaks in $Q$ have $g\le\lambda_*$. Let $X$ consist of exactly $K:=\lceil\kappa/2\rceil$ of the others; they are tame. Put $p=\theta'(\log d)K^{2/k-1}/g$ on $X$; $p\le1$ for large $d$, since $g>c_5d\log d$ and $K^{2/k-1}\le1$.
*Energy.* Let $x\in X$, $\lambda=g(x)>\lambda_*$, $R=2R_x$. All $z\in X$ have $t_z=|z-x|_\infty\le1$. For dyadic $\lambda'\in[\lambda_*,6\lambda]$ and $\mathcal Z_{\lambda'}$, $\mathsf N$ as in the proof of Lemma 4.2,
$\sum_{\mathcal Z_{\lambda'}}\log\frac{eR}{t_z}=\mathsf N(1)\log(eR)+\int_0^1\mathsf N\frac{dr}r\le CK\log\lambda+CK^{1-1/k}\lambda'$. Since $K\asymp d^k$ and $\log\lambda\le C\log d+\log\frac\lambda{\lambda_*}$, dividing by $\lambda'$ and summing gives $\le CK\frac{\log\lambda}{\lambda_*}+CK^{1-1/k}(1+\log\frac\lambda{\lambda_*})\le Cd^{k-1}(1+\log\frac\lambda{\lambda_*})$. Hence
$S_p(x)\le C\theta'(\log d)d^{2-k}d^{k-1}(1+\log\frac\lambda{\lambda_*})=\frac{C\theta'}{c_5}\lambda_*(1+\log\frac\lambda{\lambda_*})\le C'\theta'\lambda$. With $\theta'=\min(1,\varepsilon_0/(2C'))$, Lemma 4.1 gives $Y$ with $L_Y\le\varepsilon_0g$ and $\sum_Yg\ge\frac12\theta'(\log d)K^{2/k}\ge c\,d^2\log d$. Apply Lemma 5.1 with $|\mathcal C|=1$. $\square$

## 8. The upper tail at speed $R^2$ (claims P1, P2, for every field (1.1) and every level)

For bounded open $U$, $N(\phi;U)$ is the number of components of $\{\phi=0\}$ contained in $U$; $f=F-\ell$, $N_S(R;f)=N(f;RS)$. $N(f;U)$ is a random variable ([KL] 9.2(d); $f$ is $C^2$ with $|f|+|\nabla f|>0$ a.s.), and $N(f;U)\ge\sum_iN(f;U_i)$ for disjoint open
$U_i\subset U$. By Lemma 2.1(ii), for convex $U$, $N(f;U)\le\sum_{a:Q_a\cap U\ne\varnothing}N^*(Q_a)$: no boundary term appears, because a component is counted at its peak.

**Lemma 8.1 (the constant).** $\nu=\nu(\varrho,\ell):=\lim_{t\to\infty}t^{-m}\mathbb EN(f;(0,t)^m)=\sup_{t>0}t^{-m}\mathbb EN(f;(0,t)^m)<\infty$, and $\limsup_{R\to\infty}\mathbb EN_S(R;f)/\operatorname{vol}(RS)\le\nu$ for every bounded open convex $S\ni0$.
*Proof.* Let $e(t)=\mathbb EN(f;(0,t)^m)$. By superadditivity and stationarity $e(t)\ge\lfloor t/s\rfloor^me(s)$, so $\lim t^{-m}e(t)=\sup_ss^{-m}e(s)$. For $t\in\mathbb N$, $N(f;(0,t)^m)\le\sum_{a\in\{0,\dots,t-1\}^m}N^*(Q_a)$ and Theorem 6.1(ii) with one cell bounds the upper expectation of $N^*(Q_a)$ by
$\sum_{\kappa\ge1}Ce^{-c\kappa^{2/m}}\le C$; so $\nu<\infty$. Given $S$ and $\epsilon'>0$, let $T=(-\frac t2,\frac t2)^m\supset R\bar S$ with $t=C_SR$, and $s$ with $e(s)\ge(\nu-\epsilon')s^m$. The disjoint cubes $si+(0,s)^m$, $i\in\mathbb Z^m$, contained in $T\setminus R\bar S$ have total volume $\ge\operatorname{vol}T-\operatorname{vol}(RS)-C_SsR^{m-1}$, so by superadditivity
$\nu t^m\ge\mathbb EN(f;T)\ge\mathbb EN_S(R;f)+(\nu-\epsilon')(t^m-\operatorname{vol}(RS)-C_SsR^{m-1})$. Divide by $\operatorname{vol}(RS)$, let $R\to\infty$ and then $\epsilon'\to0$. $\square$

**Lemma 8.2 (Plancherel–Pólya).** $\sum_{a\in\mathbb Z^m}\sup_{Q_a}|h|^2\le C_{PP}\|h\|_H^2$ for $h\in H$.
*Proof.* $h$ extends to the entire function $\int\hat he^{i\xi\cdot(x+iy)}d\xi$, and $\iint|h(x+iy)|^2e^{-2|y|^2/\mathfrak b}dxdy=C\int|\hat h|^2e^{\mathfrak b|\xi|^2/2}d\xi\le C'\int|\hat h|^2/\varrho$ by Plancherel in $x$ and $\varrho e^{\mathfrak b|\xi|^2/2}\le C_\varrho$. Bound $\sup_{Q_a}|h|^2$ by the mean value of $|h|^2$ over a complex unit neighbourhood of $Q_a$. $\square$

For $\mu>0$ let $\mathrm{Crit}_\mu(A)=\{x\in A:|f(x)|\le\mu,|\nabla f(x)|\le\mu\}$.

**Lemma 8.3 (few nearly critical cells).** For every $\delta\in(0,1]$ there are $\mu\in(0,1]$ and $C,c>0$ with $\mathbb P\{\#\{a\in\mathcal J:\mathrm{Crit}_\mu(\bar Q_a)\ne\varnothing\}\ge\delta|\mathcal J|\}\le Ce^{-c|\mathcal J|}$ for every finite non-empty $\mathcal J\subset\mathbb Z^m$.
*Proof.* Let $p_0=\lceil D_1\rceil+3$ and split $\mathbb Z^m$ into $P=p_0^m$ residue classes; points within sup-distance 1 of different cells of one class are at distance $\ge D_1$ (see 1.4). Let $T>0$ and let $B$ lie in one class. If $x\in\mathrm{Crit}_\mu(\bar Q_a)$ and $\Lambda_a\le T$, the nearest point $y\in\mu\mathbb Z^m$ has
$|F(y)-\ell|\le Ce^T\mu$, $|\partial_lF(y)|\le Ce^T\mu$ (Lemma 1.3(ii)). With the density bound 1.4 and $\le(C/\mu)^m$ grid points per cell, $\mathbb P\{\mathrm{Crit}_\mu(\bar Q_a)\ne\varnothing,\Lambda_a\le T\ \forall a\in B\}\le(C\mu^{-m}(e^T\mu)^{m+1})^{|B|}=(Ce^{(m+1)T}\mu)^{|B|}$; and $\mathbb P\{\Lambda_a>T\ \forall a\in B\}\le(C\exp(-ce^T))^{|B|}$. Let $q$ be the larger
of the two bases. If the event of the lemma holds, some class contains $\ge\delta|\mathcal J|/P$ of the cells counted, and at least half of these satisfy $\Lambda_a\le T$, or at least half satisfy $\Lambda_a>T$. So its probability is $\le2P\,2^{|\mathcal J|}q^{\delta|\mathcal J|/(2P)}$; choose $T$ and then $\mu$ with $q^{\delta/(2P)}\le\frac14$. $\square$

**Lemma 8.4 (zeros on segments).** There are $A_0,c$ (depending also on $\ell$) such that for every finite set $\mathcal S$ of closed unit segments $e=[p_e,p_e+e_{l(e)}]$, $p_e\in\mathbb Z^m$, and $A\ge A_0$: $\mathbb P\{\sum_{e\in\mathcal S}\#(e\cap\{f=0\})\ge A|\mathcal S|\}\le e^{-cA|\mathcal S|}$. (For Bargmann–Fock and $\ell=0$ this is [UT] Proposition 4.1.)
*Proof.* Let $c_e$ be the midpoint. Jensen's formula for $\zeta\mapsto F(c_e+\zeta e_{l(e)})-\ell$ in $|\zeta|\le1$ gives $\#(e\cap\{f=0\})\le C(\Lambda_{p_e}+C_\ell+\log^+|F(c_e)-\ell|^{-1})$. By Lemma 1.2, $\mathbb E\prod_{a\in B}e^{\Lambda_a}\le\prod_B(e+\sum_{j\ge1}e^{j+1}Ce^{-ce^j})\le C^{|B|}$. Split $\mathcal S$ into a bounded number $P'$ of classes with midpoints
$D_1$-separated in each class; by 1.4 the joint density of $(F(c_e))_e$ over a class is $\le C^n$, so $\mathbb P\{|F(c_e)-\ell|\le e^{-j_e}\ \forall e\}\le\prod Ce^{-j_e}$ and $\mathbb E\exp(\frac12\sum_e\log^+|F(c_e)-\ell|^{-1})\le C^n$ for a class. By Hölder's inequality $\mathbb E\exp(c_7\sum_{\mathcal S}\#(e\cap\{f=0\}))\le C_8^{|\mathcal S|}$; use Chebyshev. $\square$

**Lemma 8.5 (few large components).** Let $\mathsf L_w(R)$ be the number of components $\Gamma\subset RS$ of $\{f=0\}$ with $\operatorname{diam}\Gamma\ge w$, and $s_2:=2$, $s_m:=\frac{2m}{m-1}$ for $m\ge3$. There is $M_1$ (depending on $m$, (1.1), $\ell$) such that for all $w\ge2\sqrt m$, $R\ge R_0(S)$: $\mathbb P^*\{\mathsf L_w(R)\ge\frac{M_1}w\operatorname{vol}(RS)\}\le Ce^{-cR^{s_m}}$.
*Proof.* Let $\Pi_{l,v}=\{x_l=v\}$, $v\in\mathbb Z$. If $\operatorname{diam}\Gamma\ge w$, then for some $l$ the projection of the connected set $\Gamma$ to the $l$-th axis contains an interval of length $w/\sqrt m$, hence at least $\frac w{\sqrt m}-1\ge\frac w{2\sqrt m}$ integers $v$; for these $\Gamma\cap\Pi_{l,v}\ne\varnothing$.
*$m\ge3$.* Let $\Gamma_v$ be the component of $\{f|_{\Pi_{l,v}}=0\}$ through a point of $\Gamma\cap\Pi_{l,v}$. It is connected, so $\Gamma_v\subset\Gamma$: it is bounded, lies in $RS$, and its peak (slices with $k=m-1$, $\delta_0=1$) lies in the convex set $RS\cap\Pi_{l,v}$. Different pairs $(\Gamma,v)$ give different $\Gamma_v$. With $\mathcal C_l$ the set of $(m-1)$-cells of the
planes $\Pi_{l,v}$ that meet $RS$, $\frac w{2\sqrt m}\mathsf L_w(R)\le\sum_{l=1}^m\sum_{Q\in\mathcal C_l}N^*(Q)$. For $R\ge R_0$, $\frac12\operatorname{vol}(RS)\le|\mathcal C_l|\le2\operatorname{vol}(RS)$. By Theorem 6.1(i) with $k=m-1$, $\eta=1$, off an event of probability $\le m\exp(-c\operatorname{vol}(RS)^{2/(m-1)})$ each inner sum is $\le(M+1)|\mathcal C_l|$.
*$m=2$.* The same with points $z\in\Gamma\cap\Pi_{l,v}$ in place of $\Gamma_v$ and Lemma 8.4 for the unit segments of the lines $\Pi_{l,v}$ that meet $RS$, with $A=A_0$. $\square$

**Theorem 8.6 (P1, P2).** Let $m\ge2$, $F$ as in 1.0, $\ell\in\mathbb R$, $S$ a bounded open convex set with $0\in S$. For every $\varepsilon>0$ there are $C,c,R_0$ with $\mathbb P\{N_S(R;F-\ell)>(\nu(\varrho,\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^2}$ for $R\ge R_0$.

*Proof.* **Imported facts.** *(Stab)* [KL] 9.1 with $\lambda=\mu$: if $u\in C^2(\mathbb R^m)$, $g\in C(\mathbb R^m)$, $\Gamma$ is a compact component of $\{u=0\}$, $W=\{\operatorname{dist}(\cdot,\Gamma)<1\}$, every $x\in W$ has $|u(x)|>\mu$ or $|\nabla u(x)|>\mu$, and $\sup_W|g|<\mu$, then $\{u+g=0\}$ has a component $C_\Gamma\subset W$, and
$\Gamma\mapsto C_\Gamma$ is injective on the set of such $\Gamma$. *(Iso)* the Gaussian isoperimetric inequality (Borell 1975; Sudakov–Tsirelson 1974; Bogachev, *Gaussian Measures*, Thm 4.3.3): for a centred Radon Gaussian measure $\gamma$ on a separable Fréchet space with Cameron–Martin space $H$, unit ball $B_H$, and measurable $A$:
$\gamma_*(A+tB_H)\ge\Phi(\Phi^{-1}(\gamma(A))+t)$, $t\ge0$. We use it for the law $\gamma$ of $F$ on $C^2(\mathbb R^m)$, whose Cameron–Martin space is the space $H$ of 1.1.

**Constants.** $\mathcal J_R=\{a:Q_a\cap RS\ne\varnothing\}$, $\mathcal J_R^+=\{a:Q_a\cap(RS+B(0,1))\ne\varnothing\}$; for $R\ge R_0$ both have between $\operatorname{vol}(RS)$ and $2\operatorname{vol}(RS)$ elements. Let $\varepsilon\le1$, $\eta=\varepsilon/16$; $M=M(\eta)$ from Theorem 6.1(i) with $k=m$; $w\in\mathbb N$, $w\ge\max(2\sqrt m,8M_1/\varepsilon)$;
$\delta=\varepsilon/(32M(2w+5)^m)$; $\mu=\mu(\delta)$ from Lemma 8.3; $\tau_0>0$ with $C_{PP}\tau_0^2\le\delta\mu^2$; $t:=\tau_0|\mathcal J_R^+|^{1/2}$.

**Exceptional sets.** $\mathcal E_1=\{\sum_{\mathcal J_R}N^*(Q_a)\mathbf 1[N^*(Q_a)\ge M]\ge\eta|\mathcal J_R|\}$, $\mathcal E_2=\{\mathsf L_w(R)\ge\frac{M_1}w\operatorname{vol}(RS)\}$, $\mathcal E_3=\{\#\{a\in\mathcal J_R^+:\mathrm{Crit}_\mu(\bar Q_a)\ne\varnothing\}\ge\delta|\mathcal J_R^+|\}$ and a null set $\mathcal E_0$. By Theorem 6.1(i), Lemma 8.5, Lemma 8.3:
$\mathbb P^*(\mathcal E_1)\le\exp(-c(\eta|\mathcal J_R|)^{2/m})\le e^{-c'R^2}$, $\mathbb P^*(\mathcal E_2)\le Ce^{-cR^{s_m}}\le Ce^{-cR^2}$, $\mathbb P(\mathcal E_3)\le Ce^{-cR^m}$.

**Stability.** *Let $F\notin\bigcup\mathcal E_i$, $h\in H$, $\|h\|_H\le t$. Then $N(f+h;RS+B(0,1))\ge N(f;RS)-\frac38\varepsilon\operatorname{vol}(RS)$.*
Let $\mathcal B$ be the set of $a\in\mathcal J_R^+$ with $\mathrm{Crit}_\mu(\bar Q_a)\ne\varnothing$ or $\sup_{Q_a}|h|\ge\mu$. By Lemma 8.2, $|\mathcal B|\le\delta|\mathcal J_R^+|+C_{PP}t^2/\mu^2\le2\delta|\mathcal J_R^+|\le4\delta\operatorname{vol}(RS)$. Let $\Gamma\subset RS$ be a component of $\{f=0\}$ and $W_\Gamma^1$ its open 1-neighbourhood; $W^1_\Gamma\subset\bigcup_{\mathcal J_R^+}Q_a$. If $W_\Gamma^1$
meets no $Q_a$ with $a\in\mathcal B$, (Stab) with $u=f$, $g=h$ gives a component $C_\Gamma\subset W_\Gamma^1\subset RS+B(0,1)$ of $\{f+h=0\}$, injectively. The other $\Gamma$ either have $\operatorname{diam}\Gamma\ge w$: at most $\frac{M_1}w\operatorname{vol}(RS)\le\frac\varepsilon8\operatorname{vol}(RS)$ of them; or $\operatorname{diam}\Gamma<w$ and there are $y\in\Gamma$ and
$p\in Q_a$, $a\in\mathcal B$, with $|y-p|<1$. Then $x_\Gamma\in\operatorname{conv}\Gamma$, so $|x_\Gamma-p|<w+1$, and $x_\Gamma\in Q_{a'}$ with $|a'-a|_\infty\le w+2$, $a'\in\mathcal J_R$. There are at most $(2w+5)^m|\mathcal B|$ such $a'$, so the number of these $\Gamma$ is at most
$$\sum_{a'}N^*(Q_{a'})\le M(2w+5)^m|\mathcal B|+\sum_{\mathcal J_R}N^*(Q_{a'})\mathbf 1[N^*(Q_{a'})\ge M]\le4\delta M(2w+5)^m\operatorname{vol}(RS)+\eta|\mathcal J_R|\le\tfrac\varepsilon4\operatorname{vol}(RS).$$

**Conclusion.** Let $\rho_S$ be such that $B(0,1)\subset\rho_SS$; then $RS+B(0,1)\subset R'S$, $R'=R+\rho_S$. Let $\mathcal T=\{\phi\in C^2(\mathbb R^m):N(\phi-\ell;R'S)\ge(\nu+\frac\varepsilon2)\operatorname{vol}(R'S)\}$. It is $\gamma$-measurable ([KL] 9.2(c),(d); the $\phi$ for which $\ell$ is not a regular value on $R'\bar S$ form a null set). By Markov's inequality and Lemma 8.1, for $R\ge R_0$, $\gamma(\mathcal T)\le\frac{\nu+\varepsilon/4}{\nu+\varepsilon/2}=:1-q<1$.
If $N_S(R;f)>(\nu+\varepsilon)\operatorname{vol}(RS)$ and $F\notin\bigcup\mathcal E_i$, then for all $h$ with $\|h\|_H\le t$, $N(f+h;R'S)\ge(\nu+\frac58\varepsilon)\operatorname{vol}(RS)\ge(\nu+\frac\varepsilon2)\operatorname{vol}(R'S)$ ($R\ge R_0$), that is, $F+h\in\mathcal T$; so $F\notin\mathcal T^c+tB_H$. By (Iso) for $A=\mathcal T^c$, $\gamma(A)\ge q$,
$$\mathbb P\{N_S(R;f)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\le\sum_i\mathbb P^*(\mathcal E_i)+1-\Phi(\Phi^{-1}(q)+t)\le Ce^{-cR^2}+e^{-t^2/8}\qquad(t\ge2|\Phi^{-1}(q)|),$$
and $t^2\ge\tau_0^2\operatorname{vol}(S)R^m$. $\square$

For Bargmann–Fock and $\ell=0$, $\nu(\varrho,0)$ is the Nazarov–Sodin constant, by definition in the brief ([NS16] Theorem 1 gives the same limit in $L^1$). The case $m=2$ is P1; there all exceptional events have probability $\le Ce^{-cR^2}$, the speed of the volume. For $m\ge3$ the speed is limited by $\mathcal E_1$, that is, by the joint tails of the peaks in the $m$-dimensional cells. No law of large numbers, only the mean, is used.

## 9. Large components, $m\ge3$ (claim P7)

**Theorem 9.1.** Let $m\ge3$, $\delta_*\in(0,1]$, $\varepsilon>0$, $F,\ell,S$ as in Theorem 8.6, and let $N_S^{\ge\delta_*}(R;f)$ count the components of $\{f=0\}$ in $RS$ of diameter $\ge\delta_*$. Then $\mathbb P^*\{N_S^{\ge\delta_*}(R;f)>(\nu(\varrho,\ell)+\varepsilon)\operatorname{vol}(RS)\}\le Ce^{-cR^{2m/(m-1)}}$ for $R\ge R_0$.
*Proof.* Let $\delta_0=1/\lceil\sqrt m/\delta_*\rceil$, and for $l=1,\dots,m$ consider the planes $\{x_l=v\}$, $v\in\delta_0\mathbb Z$ (slices, $k=m-1\ge2$), and the set $\mathcal C_l$ of their $(m-1)$-cells that meet $RS$; $\frac1{2\delta_0}\operatorname{vol}(RS)\le|\mathcal C_l|\le\frac2{\delta_0}\operatorname{vol}(RS)$ for $R\ge R_0$. Repeat the proof of Theorem 8.6 with $\mathcal E_1$ replaced by
$$\mathcal E_4=\bigcup_{l=1}^m\Bigl\{\sum_{Q\in\mathcal C_l}N^*(Q)\mathbf 1[N^*(Q)\ge M']\ge\eta'|\mathcal C_l|\Bigr\},\qquad\eta'=\frac{\varepsilon\delta_0}{16m},\qquad\mathbb P^*(\mathcal E_4)\le m\exp\bigl(-c\,(\eta'\min_l|\mathcal C_l|)^{2/(m-1)}\bigr)\le Ce^{-cR^{2m/(m-1)}},$$
by Theorem 6.1(i) with $k=m-1$, and with $\delta=\varepsilon\delta_0/(32mM'(2w+5)^m)$. In the stability step count only the components with $\operatorname{diam}\Gamma\ge\delta_*$. Those with $\operatorname{diam}\Gamma\ge w$ are treated as before. Let $\Gamma$ be unstable with $\delta_*\le\operatorname{diam}\Gamma<w$. Some projection of $\Gamma$ to an axis $l$ contains an interval of length
$\delta_*/\sqrt m\ge\delta_0$, so $\Gamma$ meets a plane $\Pi=\{x_l=v\}$, $v\in\delta_0\mathbb Z$, and contains a component $\Gamma'$ of $\{f|_\Pi=0\}$ (choose one; $\Gamma\mapsto\Gamma'$ is injective). The peak of $\Gamma'$ lies in $\operatorname{conv}\Gamma'\subset\operatorname{conv}\Gamma\subset RS$, at distance $<w+1$ from a cell $Q_a$, $a\in\mathcal B$. So it lies in a cell $Q\in\mathcal C_l$ with
$Q\subset Q_{a'}$, $|a'-a|_\infty\le w+2$; for each $l$ there are at most $\delta_0^{-1}(2w+5)^m|\mathcal B|$ such $Q$. Hence the number of these $\Gamma$ is at most $mM'\delta_0^{-1}(2w+5)^m|\mathcal B|+\sum_l\eta'|\mathcal C_l|\le\frac\varepsilon4\operatorname{vol}(RS)$. So off the exceptional sets $N(f+h;R'S)\ge N_S^{\ge\delta_*}(R;f)-\frac38\varepsilon\operatorname{vol}(RS)$ for all
$\|h\|_H\le t$, and the conclusion of the proof of Theorem 8.6 applies verbatim (it bounds an outer probability; measurability of $N^{\ge\delta_*}_S$ is not used). The exceptional probabilities are $\le Ce^{-cR^{2m/(m-1)}}$ ($\mathcal E_4$, $\mathcal E_2$) and $\le Ce^{-cR^m}$, and $m\ge\frac{2m}{m-1}$ for $m\ge3$. $\square$

For $m=3$ the exponent is $3=m$, the speed of the volume. (For $m=2$ the same argument with Lemma 8.4 in place of Theorem 6.1 gives $e^{-cR^2}$, sheet item (6).)

## 10. Lower bound (claim P6)

**Theorem 10.1.** Let $m\ge2$ and $F,\ell,S$ as in Theorem 8.6. For every $\varepsilon>0$ there are $C,R_0$ with $\mathbb P\{N_S(R;f)>(\nu(\varrho,\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge\frac14e^{-CR^m}$ for $R\ge R_0$.
*Proof.* Choose $\omega\ge1$ with $\frac14(\frac\omega{2\pi})^m>\nu+\varepsilon$. Let $p(x)=\sum_{l=1}^m\cos(\omega x_l)-(m-\frac12)$, and for $z\in\frac{2\pi}\omega\mathbb Z^m$ let $B_z=z+(-\frac\pi{2\omega},\frac\pi{2\omega})^m$. Then $p(z)=\frac12$ and $p\le-\frac12$ on $\partial B_z$ (one cosine vanishes there); the $B_z$ are disjoint. Let
$\gamma_{\mathfrak a}(x)=(4\pi\mathfrak a)^{-m/2}e^{-|x|^2/(4\mathfrak a)}$ (Fourier transform $e^{-\mathfrak a|\xi|^2}$), $D_R=RS+B(0,L)$ with $\int_{|x|<L}\gamma_{\mathfrak a}\ge\frac12$, $\chi_R=\mathbf 1_{D_R}*\gamma_{\mathfrak a}$, and $h=A\,p\,\chi_R$, $A\ge1$.
*Cost.* $h$ is a finite combination of functions $e^{\pm i\omega x_l}\chi_R$ and $\chi_R$, and for $|\omega'|\le\omega$: $\int|\hat{\mathbf 1}_{D_R}(\xi-\omega')|^2e^{-2\mathfrak a|\xi-\omega'|^2}\varrho(\xi)^{-1}d\xi\le Ce^{2\mathfrak a\omega^2}\int|\hat{\mathbf 1}_{D_R}|^2d\xi\le C_\omega R^m$, since $\mathfrak a|\xi|^2\le2\mathfrak a|\xi-\omega'|^2+2\mathfrak a|\omega'|^2$. So $\|h\|_H^2\le C_{A,\omega}R^m$ for $R\ge1$.
*Components.* On $R\bar S$, $\frac12\le\chi_R\le1$. If $B_z\subset RS$ and $\sup_{\bar B_z}|F-\ell|<\frac A4$, then $f+h>0$ at $z$ and $f+h<0$ on $\partial B_z$. The component $V$ of $\{f+h>0\}$ containing $z$ has $\bar V\subset B_z$; almost surely $\ell$ is a regular value of $F+h$ (its law is equivalent to that of $F$), so each component of $\partial V\ne\varnothing$ is a component of $\{f+h=0\}$ in
$B_z$. For $R\ge R_0$ the number $n_R$ of $z$ with $B_z\subset RS$ is $\ge\frac12(\frac\omega{2\pi})^m\operatorname{vol}(RS)$. Choose $A$ with $\mathbb P\{\sup_{\bar B_0}|F-\ell|\ge\frac A4\}\le\frac1{16}$; by Markov's inequality, with probability $\ge\frac78$ at most $\frac12n_R$ of these $z$ fail, and then $N_S(R;f+h)\ge\frac12n_R>(\nu+\varepsilon)\operatorname{vol}(RS)$.
*Cameron–Martin.* With $\xi_h\sim N(0,\|h\|_H^2)$ the Gaussian variable associated with $h$, $\mathbb P\{F\in\mathcal A\}=\mathbb E\bigl[\mathbf 1\{F+h\in\mathcal A\}e^{-\xi_h-\|h\|_H^2/2}\bigr]\ge e^{-\|h\|_H-\|h\|_H^2/2}\bigl(\mathbb P\{F+h\in\mathcal A\}-\mathbb P\{\xi_h>\|h\|_H\}\bigr)\ge(\tfrac78-0.16)e^{-\|h\|_H-\|h\|_H^2/2}\ge\tfrac14e^{-\|h\|_H^2}$,
as $\|h\|_H\le\frac12+\frac12\|h\|_H^2$. $\square$

With Theorem 8.6: for $m=2$, $\log\mathbb P\{N_S(R;f)>(\nu+\varepsilon)\operatorname{vol}(RS)\}\asymp-R^2$, so the speed $R^2$ is exact.

## 11. Claims P5 and P8

**P5.** Everything above was proved for the fields (1.1) and every level $\ell$: P3 is Theorem 6.1, P4 is Theorem 7.1, P1 and P2 are Theorem 8.6, with $\nu(\varrho,\ell)$ of Lemma 8.1. (Also P6 and P7: Theorems 10.1, 9.1.) The constants of Theorems 6.1 and 7.1 do not depend on $\ell$.

**P8.** *For $m=2$, every $\varrho$ as in (1.1), $\ell\in\mathbb R$, $\varepsilon>0$ and $S$: $\mathbb P\{|N_S(R;F-\ell)-\nu(\varrho,\ell)\operatorname{vol}(RS)|>\varepsilon\operatorname{vol}(RS)\}\le Ce^{-cR^2}$, $R\ge R_0$.*
*Proof.* Upper half: Theorem 8.6. Lower half: sheet item (16) (verified) with $\kappa=\nu(\varrho,\ell)-\varepsilon$. Its hypotheses: $\int|\lambda|^{2+2\alpha}\varrho\,d\lambda<\infty$ for every $\alpha$, by the upper bound in (1.1); $\varrho\,d\lambda$ is not supported on a hyperplane, since $\varrho>0$ a.e.; the Cameron–Martin condition is Lemma 8.2 (it is also implied by
$\sum_j\operatorname{ess\,sup}_{j+[0,1)^m}\varrho<\infty$, as stated there). Its constant $\sup_{t>0}t^{-m}\mathbb EN(F-\ell;(-\frac t2,\frac t2)^m)$ equals $\nu(\varrho,\ell)$ by stationarity and Lemma 8.1. It gives $\mathbb P\{N_S(R;F-\ell)<\kappa\operatorname{vol}(RS)\}\le e^{-c\operatorname{vol}(RS)}$. $\square$
The same argument gives, for every $m\ge2$, two-sided concentration at speed $R^2$.

## 12. Cross-checks through verified conditional theorems

**12.1 Lemma U of sheet item (4) holds; second proof of P1 for Bargmann–Fock.** *For $m=2$ there are $\theta_0>0$, $C_U$ with $\mathbb E\exp(\theta_0\sum_{i\in\mathcal I}T_i)\le C_U^{|\mathcal I|}$ for every finite $\mathcal I\subset\mathbb Z^2$, where $T_i$ is the number of components of $\{F=0\}$ in the interior of $U_i=i+[0,1]^2$ plus $\#(\{F=0\}\cap\partial U_i)$.*
*Proof.* The first number is $\le N^*(Q_i)$ (Lemma 2.1(ii)). Expanding $\prod_{\mathcal I}\bigl(1+\sum_{\kappa\ge1}(e^{c\kappa/2}-e^{c(\kappa-1)/2})\mathbf 1[N_i\ge\kappa]\bigr)$, $N_i$ the first number, Theorem 6.1(ii) gives $\mathbb E\exp(\frac c2\sum N_i)\le\sum_{B\subset\mathcal I}\prod_B\sum_\kappa e^{c\kappa/2}Ce^{-c\kappa}\le C'^{|\mathcal I|}$. The second numbers have joint
exponential moments by the proof of Lemma 8.4 (each unit edge lies in at most two squares). Combine by the Cauchy–Schwarz inequality. $\square$
By sheet item (4) (verified: Lemma U implies the upper tail at speed $R^2$ for Bargmann–Fock), this gives P1 for Bargmann–Fock a second time, by the finite-range decomposition instead of isoperimetry. So P1 does not rest on §8 alone.

**12.2 Second proof of P7 for $m=3$ (Bargmann–Fock).** Theorem 6.1(ii) with $k=2$, for the three directions of coordinate planes and mesh $\delta_0$, together with Hölder's inequality over the directions, gives (OBT$_2$) of [UT] §7 (a face $\sigma$ of mesh $1/N$ lies in a 2-cell of the family with $\delta_0=1/N$, and separated faces lie in different cells). By
[UT] Proposition 7.2, which needs (OBT$_k$) for $2\le k\le m-1$ only, Theorem L of [UT] holds at speed $R^3$ for $m=3$.

## 13. Literature (claim P9)

*Searches (Dec 21, 2026; third-party texts in /tmp or tool caches only).* arXiv listing API, abstracts, newest first: "nodal components" with "concentration", "upper tail", "exponential"; "Bargmann-Fock"; "connected components" with "Gaussian field" and "concentration"; "Nazarov-Sodin"; "nodal" with "large deviations"; "critical points" with
"Gaussian field" and "concentration"; "overcrowding" with "Gaussian"; "exponential concentration" with "nodal". Three web searches (upper tail and exponential concentration for the nodal count of Bargmann–Fock; exponential moments of the number of critical points; overcrowding of critical points and Fock-space interpolation). Texts opened: arXiv:2601.04002, 2305.17586 (searched
for the relevant statements).
*Found.* (a) Exponential concentration for eigenfunction fields only: Nazarov–Sodin 2009, Rozenshein 2017, Lakshmi Priya 2026 (arXiv:2012.10302). (b) For general stationary fields: lower tails (Rivera–Vanneuville arXiv:1711.05009; Beliaev–Muirhead–Rivera arXiv:1811.08169) and limit theorems, variance and third moments (arXiv:2205.09085,
2303.07823, 2601.04002); none is an exponential upper tail. (c) Finiteness of all moments of the number of critical points, including Bargmann–Fock (Gass–Stecconi, arXiv:2305.17586), without tail bounds; cumulants (arXiv:2501.10226). (d) In one variable, overcrowding: for the number $n(r)$ of zeros of the planar Gaussian entire function in a disc of radius $r$,
$\mathbb P\{n(r)\ge d\}=e^{-\frac12d^2\log d\,(1+o(1))}$ (Krishnapur, J. Stat. Phys. 2006); P4 has the same form with $d=\kappa^{1/m}$. (e) For one-variable stationary processes, exponential concentration of zeros (Basu–Dembo–Feldheim–Zeitouni).
No statement of the type P1–P7 was found, and the problem sheet lists the upper tail at speed $R^2$, Lemma U and its analogues in dimensions $k\ge3$ as open. **Verdict: consistent with the claim** (a search cannot prove absence; no paywalled full texts were searched).
*Ingredients that are standard:* Bézout/Milnor counts with low-degree approximation (rarefaction literature: Gayet–Welschinger, Diatta–Lerario, Ancona), Gaussian isoperimetry as in Nazarov–Sodin 2009, determinants bounded by test functions in the Fock space. New as far as I can tell: the use of a sparse random subfamily of the peaks whose
logarithmic energy is dominated by the smallness of the field at the peaks, on all scales including scales $\gg1$, which gives joint bounds without any decoupling of the cells.

## 14. Remarks on the statements

1. *No correction is needed.* P3 holds as stated for all cells; the weaker version with separated cells is not needed. The constants in P3, P4 do not depend on the level.
2. The choice of the peaks matters in the proof: $x_\Gamma$ is a maximum point of $|F-\ell|$ in the nodal domain just inside $\Gamma$. This is used in Lemmas 2.2 and 2.3. I do not claim P3 for an arbitrary choice of critical points inside $\Gamma$ (the brief leaves the choice free).
3. P3(ii) for $m\ge3$ is weaker than a product of one-cell tails $\prod_aCe^{-c\kappa_a^{2/m}}$; the method does not give the product form, because the products of linear functions in Lemma 3.2 can kill only $O(R_x^2)$ points at distance $\le R_x$, less than the volume $R_x^m$. This is also why P2 stops at $R^2$. P4 is not claimed to be sharp: making all
Taylor coefficients of degree $<\kappa^{1/m}$ small costs $e^{-c\kappa^{1+1/m}\log\kappa}$.
4. For $m\ge2$ P2 and sheet item (16) give two-sided concentration at speed $R^2$ (for all fields (1.1) and levels).
5. *Numerics* (`code_blind_A/checks_blind_A.py`, output `checks_blind_A.out`; evidence only): for clustered configurations of 2–8 points in $\mathbb R^2$ at scales $1,\dots,10^{-6}$, $-\frac12\log\det\Sigma$ is at most about twice the logarithmic energy of Definition 3.1, as Lemma 3.2 predicts up to constants; and the majorant in Lemma 4.2(II) stays bounded for
$k=3,\dots,6$ over $K,\lambda\le10^{12}$, while for $k=2$ it grows with the number of dyadic scales, which is why Lemma 4.3 is needed there. `check_testfunctions_A.py` evaluates the explicit test functions of Lemma 3.2 for 1–5 random points
(Gauss–Hermite quadrature for the norm (1.2)) and confirms the inequality (3.1) in all cases tried.
