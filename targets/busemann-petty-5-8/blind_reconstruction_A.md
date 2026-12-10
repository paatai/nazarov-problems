# Blind reconstruction A — busemann-petty-5-8 (N112, N113)

Role: blind reconstructor (see `targets/ROLES.md`). Level: **1** (statements R1–R6 of `blind_statements_A.md` only).

Files read: `targets/ROLES.md`, `blind_statements_A.md`, `NOTE.md` §1–§3 (lines 1–82). Not read: `constructor_A.md`, `code_A/`,
any `audit_hostile_*.md`, git history. Scratch code: `code_blind_A/`.

STATUS (2026-12-10 00:38 UTC, final): all six items reconstructed at level 1; none found false. Comparison with the constructor's written
proofs is NOT done (I was not allowed to read `constructor_A.md`); verdicts below are on the statements.

| Item | Status | Extra hypotheses / dependence |
|---|---|---|
| R1 | proved (independent) | none; holds for every $n\ge3$ |
| R3 | proved (independent) | none; "$C^2$ at a point" can be weakened to "twice differentiable at that point" |
| R4 | proved (independent) + computer-algebra check | none; the "positive curvature" hypothesis is automatic (R3) |
| R5 | proved (independent) | none (only continuity of $\rho$ used) |
| R2 | proved modulo cited theorems (hypotheses checked) | Caffarelli (strict convexity, $C^{2,\alpha}$), Marini–De Philippis 2014 (Petty), MSY 2025 Thm 1.1 |
| R6 | holds as formal second-order statement (proved) + numerics | smooth perturbations $\rho=1+\epsilon\phi$ |

## R1 (faces of (BP5) bodies) — RECONSTRUCTED (no extra hypothesis)

**Conventions.** Extend $h$ (degree $1$) and $A(x):=|x|^{-1}\mathrm{vol}_{n-1}(K\cap x^\perp)$ (degree $-1$) to $\mathbb R^n\setminus\{0\}$; then (BP5) is
$h(x)A(x)=C$ for all $x\ne0$. $\|x\|=\|x\|_K$ is the gauge (an even norm, $\|x\|\le |x|/r$ if $rB^n\subset K$, so $\|\cdot\|$ is
$L$-Lipschitz with $L=1/r$), $\rho=1/\|\cdot\|$ (degree $-1$). One-sided derivatives: $\phi'(x;v)=\lim_{t\downarrow0}(\phi(x+tv)-\phi(x))/t$.
$F(K,u)=\{x\in K:\langle x,u\rangle=h(u)\}$; $S_u=S^{n-1}\cap u^\perp$, $\sigma_{n-2}$ its spherical measure.

**Fact 1.1** (Schneider, *Convex Bodies* 2nd ed., Thm 1.7.2). For every $u\ne0$ and $v\in\mathbb R^n$: $h'(u;v)=h_{F(K,u)}(v)$.

**Lemma 1.2 (one-sided derivative of the section function).** Let $u\in S^{n-1}$, $w\in u^\perp$. Then $A'(u;w)$ exists and
$$-A'(u;w)=\int_{S_u}\rho(\xi)^n\,\|\cdot\|'\big(\xi;-\langle \xi,w\rangle u\big)\,d\sigma_{n-2}(\xi)
=\langle z_u,w\rangle+\int_{S_u}|\langle\xi,w\rangle|\,f_u(\xi)\,d\sigma_{n-2}(\xi),$$
where $N_u(\xi)=\|\cdot\|'(\xi;u)$, $M_u(\xi)=\|\cdot\|'(\xi;-u)$, $f_u=\tfrac12\rho^n(N_u+M_u)$, $z_u=-\tfrac12\int_{S_u}\rho^n(N_u-M_u)\,\xi\,d\sigma_{n-2}$.
Moreover $0\le f_u\le \rho_{\max}^n L$ and $f_u$ is even.

*Proof.* (i) *Parametrization.* For $t\in\mathbb R$ the linear map $\phi_t(y)=y-t\langle y,w\rangle u$ maps $u^\perp$ onto $(u+tw)^\perp$, and
$|\phi_t(y)|^2=|y|^2+t^2\langle y,w\rangle^2$, so its Jacobian is $\sqrt{\det(I+t^2ww^{\mathsf T})}=\sqrt{1+t^2|w|^2}=|u+tw|$. Hence
$A(u+tw)=|u+tw|^{-1}\mathrm{vol}_{n-1}(K\cap(u+tw)^\perp)=\mathrm{vol}_{n-1}\{y\in u^\perp:\phi_t(y)\in K\}$. The last set is convex with $0$ in
its relative interior and radial function $\xi\mapsto\rho(\phi_t(\xi))$ on $S_u$, so
$$A(u+tw)=\frac1{n-1}\int_{S_u}\rho\big(\xi-t\langle\xi,w\rangle u\big)^{n-1}d\sigma_{n-2}(\xi).$$
(ii) *Differentiation.* Fix $\xi\in S_u$, $c=-\langle\xi,w\rangle$. $t\mapsto\|\xi+tcu\|$ is convex, so its right derivative at $0$ exists and
equals $\|\cdot\|'(\xi;cu)=c_+N_u(\xi)+c_-M_u(\xi)$ (positive homogeneity of $v\mapsto\|\cdot\|'(\xi;v)$). Since $\rho^{n-1}=\|\cdot\|^{1-n}$,
the right derivative of $t\mapsto\rho(\xi+tcu)^{n-1}$ at $0$ is $-(n-1)\rho(\xi)^n\|\cdot\|'(\xi;cu)$. The difference quotients are bounded
uniformly in $\xi$ for $0<t\le t_0$ ($\rho^{n-1}$ is Lipschitz on $\{|x|\ge 1/2\}$), so dominated convergence gives the first formula.
(iii) *Splitting.* $c_+N+c_-M=\tfrac12c(N-M)+\tfrac12|c|(N+M)$ gives the second formula. $N_u+M_u\ge\|\cdot\|'(\xi;0)=0$ by
sublinearity, and $|N_u|,|M_u|\le L$. Evenness of $\|\cdot\|$ gives $N_u(-\xi)=M_u(\xi)$, so $f_u$ is even. $\square$

(Checked on the double cone $\{|x_3|\le1-|x'|\}\subset\mathbb R^3$, $u=e_3$: $N=M=1$, $\rho=1$ on $S_u$, formula gives $-A'(e_3;w)=4|w|$;
direct computation $A(e_3+te_1)=\tfrac12\int_0^{2\pi}(1+t|\cos\phi|)^{-2}d\phi$ gives the same. Numerical check on a sheared, non-axial
double cone with $z_u\ne0$: `code_blind_A/r1_check.py`.)

**Theorem R1.** If $K$ satisfies (BP5) then for every $u\in S^{n-1}$
$$F(K,u)=h(u)\,u+\frac{h(u)}{A(u)}\big(z_u+Z_u\big),\qquad h_{Z_u}(w)=\int_{S_u}|\langle\xi,w\rangle|f_u(\xi)\,d\sigma_{n-2}(\xi)\ (w\in u^\perp),$$
i.e. every exposed face is a translate of a positive multiple of a zonoid $Z_u\subset u^\perp$ whose generating measure has the bounded
even density $f_u$. Consequently $F(K,u)$ is a point if $f_u=0$ $\sigma_{n-2}$-a.e., and otherwise an $(n-1)$-dimensional strictly convex body.

*Proof.* $A=C/h$ on $\mathbb R^n\setminus0$, $h>0$ continuous and $h'(u;\cdot)$ exists, so $A'(u;v)=-C h'(u;v)/h(u)^2$, i.e.
$h'(u;w)=-\frac{h(u)}{A(u)}A'(u;w)$. By Fact 1.1 and Lemma 1.2, for $w\in u^\perp$: $h_{F(K,u)}(w)=\frac{h(u)}{A(u)}(\langle z_u,w\rangle+h_{Z_u}(w))$.
Since $F(K,u)\subset\{\langle x,u\rangle=h(u)\}$, $h_{F(K,u)}(\lambda u+w)=\lambda h(u)+h_{F(K,u)}(w)$; the displayed set has the same support
function, hence equals $F(K,u)$. If $f_u\not\equiv0$: for $0\ne w\in u^\perp$ the width $h_{Z_u}(w)+h_{Z_u}(-w)=2\int|\langle\xi,w\rangle|f_u>0$
because $\{\xi:\langle\xi,w\rangle=0\}$ is $\sigma_{n-2}$-null, so $\dim Z_u=n-1$. Also $w\mapsto|\langle\xi,w\rangle|$ is differentiable at $w\neq 0$
for a.e. $\xi$ with difference quotients bounded by $|v|f_u(\xi)$; dominated convergence shows $h_{Z_u}'(w;v)=\int\mathrm{sgn}\langle\xi,w\rangle\langle\xi,v\rangle f_u$,
linear in $v$, so $h_{Z_u}$ is differentiable on $u^\perp\setminus0$; by Schneider Cor. 1.7.3 every face of $Z_u$ is a point, i.e. $Z_u$ is strictly convex. $\square$

**Corollaries.** (a) *No faces of dimension $1,\dots,n-2$.* Let $G$ be a face of $K$ with $1\le\dim G\le n-1$ and $x\in\mathrm{relint}\,G$. A
supporting hyperplane of $K$ at $x$ with normal $u$ satisfies $\max_G\langle\cdot,u\rangle=\langle x,u\rangle$ at a relative interior point,
so $\langle\cdot,u\rangle$ is constant on $G$ and $G\subset F(K,u)$; $G$ is then a face of $F(K,u)$. $F(K,u)$ is not a point, so it is
strictly convex $(n-1)$-dimensional; its faces other than itself lie in its relative boundary, which contains no segment, so $G=F(K,u)$
and $\dim G=n-1$. (b) *No polytope satisfies (BP5)* (any $n\ge3$): a polytope has edges, and $1\le n-2$. (c) *$C^1$ boundary ⇒ strictly convex:*
if $\partial K$ is $C^1$ the gauge is differentiable on $\mathbb R^n\setminus0$, so $N_u+M_u\equiv0$, $f_u\equiv0$ and every exposed face is a point.
(Equivalently: $\rho\in C^1\Rightarrow A\in C^1\Rightarrow h=C/A\in C^1$.)

**Remark.** $f_u\not\equiv0$ iff the subdifferential $\partial\|\cdot\|(\xi)$ has positive width in direction $u$ for a $\sigma_{n-2}$-positive
set of $\xi\in S_u$ ("$K$ has a ridge transversal to $u^\perp$ along a positive-measure part of $\partial K\cap u^\perp$"). Thus a facet of
a (BP5) body in direction $u$ forces a ridge along the "equator" $\partial K\cap u^\perp$ and vice versa. This coupling is what R3 exploits.

## R3 (bodies of revolution in R^4, low order) — RECONSTRUCTED (no extra hypothesis; "$C^2$ at a point" may even be weakened to "twice differentiable at that point")

**Setting.** $K\subset\mathbb R^4$ origin-symmetric, invariant under $O(3)$ acting on $e_4^\perp$. Since $-I_3\in O(3)$, $K$ is also
symmetric in the hyperplane $e_4^\perp$. Meridian body $K_2=K\cap\mathrm{span}(e_1,e_4)$, coordinates $(x,y)$; $K_2$ is symmetric in both
axes and equals the orthogonal projection of $K$ onto $\mathrm{span}(e_1,e_4)$ (for $p=(p',p_4)\in K$, $(p_1,p_4)$ lies on the segment
between $(\pm|p'|,p_4)\in K_2$). Hence for $\theta_\alpha:=\sin\alpha\,e_1+\cos\alpha\,e_4$ we have $h_K(\theta_\alpha)=h_{K_2}(\theta_\alpha)=:h(\alpha)$.
$\rho(\psi)$: radial function at angle $\psi$ from $e_4$. $R=\rho(\pi/2)=h(\pi/2)$, $Z=\rho(0)=h(0)$.
$g(z)=\rho(\arccos z)^3$ (continuous, positive, even on $[-1,1]$), $G(s)=\int_0^s g$, $H(s)=h(\arcsin s)$, $s\in[0,1]$.

**Lemma 3.1 (my reduction).** If $\theta$ makes angle $\alpha$ with $e_4$ and $s=\sin\alpha$, then $A(\theta)=\frac{4\pi}3\int_0^1 g(st)\,dt$. Hence
$$\text{(BP5)}\iff H(s)\,G(s)=C' s\quad(0\le s\le1)\ \text{ [at } s=0\text{: } H(0)g(0)=C'],\qquad C'=\tfrac{3C}{4\pi}=ZR^3,\quad G(1)=ZR^2 .$$
*Proof.* $A(\theta)=\frac13\int_{S^3\cap\theta^\perp}\rho^3$. For $\eta\in S^3\cap\theta^\perp$, $\langle\eta,e_4\rangle=\sin\alpha\,\langle\eta,\nu\rangle$ with $\nu$ the unit vector of
$\theta^\perp$ along the projection of $e_4$ (length $\sin\alpha$). By Archimedes, $\langle\eta,\nu\rangle$ is uniformly distributed on $[-1,1]$ with
total mass $4\pi$, so $A=\frac{2\pi}3\int_{-1}^1 g(st)dt=\frac{4\pi}3\int_0^1g(st)dt$ ($g$ even). (BP5) reads $H(s)\cdot\frac{4\pi}{3}\int_0^1g(st)dt=C$.
At $s=0$: $C'=Z\,g(0)=ZR^3$; at $s=1$: $R\,G(1)=ZR^3$. $\square$
Differentiated form: $\rho(\tfrac\pi2-\alpha)^3=g(\sin\alpha)=ZR^3\,\frac{d}{ds}\big[\frac{s}{H(s)}\big]_{s=\sin\alpha}$: the radial function in the meridian direction
*orthogonal to the normal* $\theta_\alpha$ is determined by $h$ near $\alpha$. In particular the equation couples
(radial function near the equator, $z\to0$) with (support function near the polar normal, $s\to0$), and
(radial function near the pole, $z\to1$) with (support function near the equatorial normal, $s\to1$).
Checks: Archimedes formula vs. direct quadrature over $S^3\cap\theta^\perp$, and $GH=ZR^3s$ for the ellipsoid $(R,R,R,Z)$ — exact to
$10^{-9}$ (`code_blind_A/r3_reduction_check.txt`; analytically $G(s)=R^3Zs/\sqrt{Z^2+(R^2-Z^2)s^2}=R^3Zs/H(s)$).

**Theorem R3.** Let $K\subset\mathbb R^4$ be a body of revolution satisfying (BP5). Then:
(a) $H=C's/G\in C^1(0,1]$; hence $h\in C^1$ on $(0,\pi)$ and the meridian contains no segment except possibly a horizontal one at the pole.
(b) The equator is not a ridge: the normal cone of $K$ at $Re_1$ is the ray $\mathbb R_+e_1$ (unique tangent of the meridian).
(c) $K$ has no polar facet: $F(K,\pm e_4)=\{\pm Ze_4\}$.
(d) $K$ is strictly convex.
(e) Without any smoothness assumption, $H'(1^-)=R-Z^2/R$, i.e. $h(\tfrac\pi2-\beta)=R\cos\beta+\frac{Z^2}{2R}\beta^2+o(\beta^2)$. If the meridian is twice
differentiable at $(R,0)$ (in particular if it is $C^2$ there), its curvature radius there is $Z^2/R$.
(f) If the meridian is twice differentiable at $(R,0)$, then $h(\alpha)=Z\cos\alpha+\frac{R^2}{2Z}\alpha^2+o(\alpha^2)$; if moreover it is twice differentiable
at $(0,Z)$, its curvature radius there is $R^2/Z$. (These are the values for the ellipse $E_{R,Z}$.)

*Proof.* (a) $g$ is continuous, so $G\in C^1[0,1]$, $G>0$ on $(0,1]$, and $H=C's/G\in C^1(0,1]$ (one-sided at $1$). For $\alpha\in(0,\pi/2]$,
$h(\alpha)=H(\sin\alpha)$, so $h\in C^1(0,\pi/2]$ with $h'(\pi/2^-)=H'(1^-)\cos(\pi/2)=0$; by the symmetry $h(\pi-\alpha)=h(\alpha)$, $h\in C^1(0,\pi)$. For a planar
convex body the length of the face with normal $\theta_\alpha$ is $h'(\alpha^+)-h'(\alpha^-)$, so all faces of $K_2$ with normal angle in $(0,\pi)$ are points.
(b) If the normal cone at $(R,0)$ is larger than a ray, by symmetry it contains $\theta_\alpha$ for $\alpha\in[\frac\pi2-\beta_0,\frac\pi2]$, $\beta_0>0$, so
$h(\alpha)=R\sin\alpha$ there, i.e. $H(s)=Rs$ on $[\cos\beta_0,1]$. Then $G=C'/R$ is constant there and $g=G'=0$ on $(\cos\beta_0,1)$, contradicting $g=\rho^3>0$.
(The 4D normal cone $N(K,Re_1)$ is a ray iff the 2D one of $K_2$ at $(R,0)$ is: $N(K,Re_1)$ is convex and invariant under the rotations of
$\mathrm{span}(e_2,e_3)$, so with $\theta$ it contains $(\theta_1,0,0,\theta_4)$; if $\theta_4=0$ then $\theta$ is normal to the 3-ball $K\cap e_4^\perp$ at $Re_1$, so $\theta\parallel e_1$.)
(c) By (b) the gauge is differentiable at $Re_1$; with the symmetry $\rho(\pi-\psi)=\rho(\psi)$ this gives $\rho'(\pi/2)=0$, so $g(z)=R^3+o(z)$ and
$G(s)/s=\int_0^1g(st)dt=R^3+o(s)$. By rotational symmetry $F(K,e_4)$ is a 3-ball of radius $r_0\ge0$ centred at $Ze_4$, and by Fact 1.1 and the
Lipschitz property of $h$, $H(s)=Z+r_0s+o(s)$. Then $ZR^3=H(s)G(s)/s=ZR^3+r_0R^3s+o(s)$, so $r_0=0$.
(Alternatively: by R1's remark, the zonoid $Z_{e_4}$ is the ball with generating density $f_{e_4}\equiv\frac12R^4(N+M)$ on the equatorial sphere,
nonzero iff the equator is a ridge; so (b) gives (c).)
(d) If $\partial K$ contains a segment, some exposed face $F(K,\theta)$ is not a point, hence by R1 it is 3-dimensional; by (c) $\theta\neq\pm e_4$. Then
the faces $F(K,Q\theta)=QF(K,\theta)$, $Q\in O(3)$, form an uncountable family of 3-dimensional faces with distinct normals; their relative
interiors are pairwise disjoint (a relative interior point of a facet has a unique normal) and each has the same positive $\mathcal H^3$-measure,
contradicting $\mathcal H^3(\partial K)<\infty$.
(e) From $H=C's/G$: $H'(1^-)=C'\,\frac{G(1)-G'(1)}{G(1)^2}=ZR^3\,\frac{ZR^2-Z^3}{Z^2R^4}=R-\frac{Z^2}R$ (using $G'(1)=g(1)=\rho(0)^3=Z^3$). With $s=\cos\beta$,
$H(s)-Rs=\frac{Z^2}{R}(1-s)+o(1-s)=\frac{Z^2}{2R}\beta^2+o(\beta^2)$, which is the displayed expansion.
*Lemma 3.2 (curvature from the support function).* Let a planar convex curve be the graph $x=R-\frac\kappa2y^2+o(y^2)$ near $(R,0)$, with $(R,0)$ the
unique point of normal $e_1$. If $\kappa>0$ then $h(\frac\pi2-\beta)=R\cos\beta+\frac{\beta^2}{2\kappa}+o(\beta^2)$; if $\kappa=0$ then $(h(\frac\pi2-\beta)-R\cos\beta)/\beta^2\to\infty$.
(Proof: maximisers of $x\cos\beta+y\sin\beta$ tend to $(R,0)$. Upper bound: for $|y|\le\delta$, $x\le R-(\frac\kappa2-\epsilon)y^2$, and
$\max_y[-(\frac\kappa2-\epsilon)y^2\cos\beta+y\sin\beta]=\frac{\sin^2\beta}{(2\kappa-4\epsilon)\cos\beta}$. Lower bound: test $y=\beta/\kappa$ (resp. $y=\beta/(2\epsilon)$ if $\kappa=0$).)
Comparing with (e) gives $1/\kappa=Z^2/R$. ($\kappa=0$ is excluded because by (e) $h(\frac\pi2-\beta)-R\cos\beta=O(\beta^2)$.)
(f) If $x=R-\frac{\kappa_e}2y^2+o(y^2)$ with $\kappa_e=R/Z^2$ (by (e)), then $\rho^2=x^2+y^2=R^2+(1-R\kappa_e)y^2+o(y^2)$ and $y=Rz+o(z)$, so
$g(z)=R^3\big(1+\frac32(1-\frac{R^2}{Z^2})z^2\big)+o(z^2)$ and $G(s)/s=R^3\big(1+\frac12(1-\frac{R^2}{Z^2})s^2\big)+o(s^2)$. Hence
$H=ZR^3s/G=Z\big(1-\frac12(1-\frac{R^2}{Z^2})s^2\big)+o(s^2)$ and, with $s^2=\alpha^2+O(\alpha^4)$, $h(\alpha)=Z\cos\alpha+\frac{R^2}{2Z}\alpha^2+o(\alpha^2)$. Lemma 3.2 at the pole
(applicable by (c)) gives curvature radius $R^2/Z$. $\square$

## R4 (bodies of revolution in R^4, all orders) — RECONSTRUCTED (no extra hypothesis beyond those stated)

Assume (R3 setting) the meridian is $C^\infty$ with positive curvature near $(R,0)$ and near $(0,Z)$. Near these points write it as graphs
$x=X(y)$, $y=Y(x)$, both $C^\infty$ and even (symmetries), with Taylor series $X\sim R+\sum_{k\ge1}a_ky^{2k}$, $Y\sim Z+\sum_{k\ge1}b_kx^{2k}$;
$r_e=-1/(2a_1)$, $r_p=-1/(2b_1)$ are the curvature radii, finite and positive. $[f]_j$ denotes the $j$-th Taylor coefficient at $0$.

**Lemma 4.1 (four triangular transforms).** All functions below are $C^\infty$ and even near $0$, and for $k\ge2$:
(E1) radial function near the equator, as a function of $z=\cos\psi$: $[g]_{2k}=3R^{2k+2}a_k+P_k(a_1,\dots,a_{k-1})$;
(E2) support function near the equatorial normal, $\tilde h_e(\beta)=h(\frac\pi2-\beta)$: $[\tilde h_e]_{2k}=r_e^{2k}a_k+Q_k(a_1,\dots,a_{k-1})$;
(P1) radial function near the pole: $[\rho^3]_{2k}=3Z^{2k+2}b_k+P'_k(b_1,\dots,b_{k-1})$;
(P2) support function near the polar normal: $[h]_{2k}=r_p^{2k}b_k+Q'_k(b_1,\dots,b_{k-1})$.
(The $P,Q$ are universal functions, also depending on $R$ resp. $Z$.)
*Proof.* (E1) $\rho(z)$ solves $F(\rho,z):=X(\rho z)-\rho\sqrt{1-z^2}=0$, $\partial_\rho F=zX'(\rho z)-\sqrt{1-z^2}=-1+O(z^2)$, so $\rho$ is $C^\infty$ (implicit
function theorem) and even. $a_j$ enters $F$ only through $a_j(\rho z)^{2j}=O(z^{2j})$, so $[\rho]_{2k}$ depends only on $a_1..a_k$, and replacing
$a_k$ by $0$ changes $\rho$ by $R^{2k}a_kz^{2k}+O(z^{2k+2})$. Thus $[\rho]_{2k}=R^{2k}a_k+\dots$, $[g]_{2k}=3R^2[\rho]_{2k}+\dots$.
(E2) Positive curvature: the maximiser $y(\beta)$ of $X(y)\cos\beta+y\sin\beta$ is the $C^\infty$ odd solution of $X'(y)=-\tan\beta$, $y=r_e\beta+O(\beta^3)$.
By the envelope theorem $\partial\tilde h_e/\partial a_k=y(\beta)^{2k}\cos\beta=r_e^{2k}\beta^{2k}+O(\beta^{2k+2})$, and $a_j$ ($j>k$) only enters at order $\ge 2j$.
(P1), (P2) are the same computations at the pole ($\rho\cos\psi=Y(\rho\sin\psi)$; maximiser of $x\sin\alpha+Y(x)\cos\alpha$). $\square$

**Lemma 4.2 (two coupled relations).** Put $\Phi(s)=G(s)/s=\int_0^1g(st)dt$ and $J(\beta)=G(1)-G(\cos\beta)=\int_0^\beta\rho(\psi)^3\sin\psi\,d\psi$. Lemma 3.1 gives
(i) $\Phi(s)H(s)=ZR^3$ near $s=0$ and (ii) $(ZR^2-J(\beta))\,\tilde h_e(\beta)=ZR^3\cos\beta$ near $\beta=0$; all factors are even $C^\infty$ functions, so the
identities hold for Taylor coefficients. With $[\Phi]_{2k}=[g]_{2k}/(2k+1)$, $[H]_{2k}=[h]_{2k}+(\text{lower } [h]_{2j})$, $[J]_{2k+2}=\frac{[\rho^3]_{2k}}{2k+2}+(\text{lower})$:
$$\text{(i)}_k:\quad \tfrac{3ZR^{2k+2}}{2k+1}\,a_k+R^3r_p^{2k}\,b_k=\mathcal F_k(a_{<k},b_{<k}),\qquad
\text{(ii)}_k:\quad ZR^2r_e^{2k}\,a_k-\tfrac{3RZ^{2k}}{2k}\,b_{k-1}=\mathcal F'_k(a_{<k},b_{<k-1})\qquad(k\ge2),$$
where (ii)$_k$ is the coefficient of $\beta^{2k}$ and (i)$_k$ that of $s^{2k}$. ((ii)$_1$ and (i)$_1$ are R3(e),(f).)

**Theorem R4.** (1) The Taylor series of $X$ and $Y$ coincide with those of the ellipse $E_{R,Z}$ ($X_E=R\sqrt{1-y^2/Z^2}$, $Y_E=Z\sqrt{1-x^2/R^2}$):
contact of infinite order at the equator and at the pole. (2) If the meridian is real-analytic, $K$ is the ellipsoid with semi-axes $R,R,R,Z$.
*Proof.* (1) Solve in the order $a_1,b_1,a_2,b_2,\dots$: $a_1$ by R3(e), $b_1$ by R3(f); for $k\ge2$, (ii)$_k$ determines $a_k$ (pivot $ZR^2r_e^{2k}\neq0$)
from $a_{<k},b_{\le k-1}$, then (i)$_k$ determines $b_k$ (pivot $R^3r_p^{2k}\ne0$) from $a_{\le k},b_{<k}$. So both jets are uniquely determined by
$(R,Z)$. The ellipsoid $\mathcal E=\{|x'|^2/R^2+x_4^2/Z^2\le1\}$ (a linear image of $B^4$, hence (BP5)) has the same $R,Z$ and an analytic meridian
of positive curvature, so its jets solve the same recursion; uniqueness gives equality. (2) A real-analytic meridian is $C^2$ at both points, so
by R3(e),(f) its curvatures there are $R/Z^2>0$, $Z/R^2>0$, hence positive nearby; by (1) $\rho$ and $\rho_{\mathcal E}$ (both real-analytic on the circle)
have the same Taylor series at $\psi=\pi/2$, so $\rho\equiv\rho_{\mathcal E}$. $\square$
*Computer-algebra check* (`code_blind_A/r4_jets.py`, `.txt`): with all coefficients symbolic, (ii)$_k$ involves exactly $a_1..a_k,b_1..b_{k-1}$ and (i)$_k$
exactly $a_1..a_k,b_1..b_k$ ($k\le3$), with pivots equal to $ZR^2r_e^{2k}$ and $R^3r_p^{2k}$; the sequential exact solve (unknown coefficients of
higher order set to random rationals, twice, to confirm they do not enter) reproduces the ellipse jets to order $y^{12}$/$x^{12}$ for $(R,Z)=(2,3)$
and to order $10$ for $(5,2)$; every step is linear in the new unknown (degree 1), including $a_1,b_1$ in these variables.
**Scope.** This gives no information on $C^\infty$ non-analytic meridians (flat perturbations away from the two points are not excluded by the
argument).

## R5 (Radon meridians) — RECONSTRUCTED (no extra hypothesis)

Planar (BP5) for $K_2$: $h_{K_2}(\theta)\cdot 2\rho_{K_2}(\theta^\perp)=c$. For $\theta=\theta_\alpha$, $\theta^\perp=(\cos\alpha,-\sin\alpha)$ makes angle $\psi$ with
$e_4$ where $|\cos\psi|=\sin\alpha=s$, so $\rho_{K_2}(\theta^\perp)^3=g(s)$; and $h_{K_2}(\theta_\alpha)=H(s)$. So the Radon condition is $H(s)\,g(s)^{1/3}=c/2$ on $[0,1]$.
With Lemma 3.1, $G(s)=C's/H(s)$ and $H=\frac c2 g^{-1/3}=\frac c2(G')^{-1/3}$, so on $(0,1]$: $G'=\kappa\,G^3/s^3$ with $\kappa=(c/(2C'))^3>0$.
Since $G\in C^1$, $G>0$ on $(0,1]$: $(G^{-2})'=-2G'/G^3=-2\kappa s^{-3}=(\kappa s^{-2})'$, so $G(s)^{-2}=\kappa s^{-2}+c_2$, i.e.
$G(s)=s(\kappa+c_2s^2)^{-1/2}$ with $\kappa+c_2s^2>0$ on $[0,1]$. Then $g=G'=\kappa(\kappa+c_2s^2)^{-3/2}$, i.e.
$\rho(\psi)^{-2}=\kappa^{-2/3}(\kappa+c_2\cos^2\psi)=\frac{\sin^2\psi}{R^2}+\frac{\cos^2\psi}{Z^2}$ with $R^{-2}=\kappa^{1/3}$, $Z^{-2}=\kappa^{-2/3}(\kappa+c_2)>0$.
This is the polar equation of the ellipse with semi-axes $R$ (horizontal), $Z$ (vertical); so $K$ is the ellipsoid of revolution $(R,R,R,Z)$. $\square$
(Only continuity of $\rho$ is used; R3/R4 are not needed.)

## R2 (regularity and relations) — RECONSTRUCTED, conditional only on the cited theorems below (hypotheses checked)

**Cited results (exact statements as published).**
- **[MdP]** M. Marini, G. De Philippis, *A note on Petty's theorem*, Kodai Math. J. 37 (2014) 586–594. Definition: a convex body $K\subset\mathbb R^N$
  *possesses a curvature function* if there is a **positive and continuous** $f_K:S^{N-1}\to\mathbb R$ with $S_K=f_K\,\mathcal H^{N-1}\llcorner S^{N-1}$.
  *Theorem 3.1:* if $K$ possesses a curvature function and $h_K$ is extended 1-homogeneously, then
  $\det\frac12D^2h_K^2=f_K(\frac x{|x|})\,h_K^{N+1}(\frac x{|x|})\,dx$ on $\mathbb R^N$ in the Aleksandrov sense.
  *Theorem 1.1:* if $K$ possesses a curvature function and $f_K=c_K h_K^{-N-1}$ on $S^{N-1}$ for a constant $c_K>0$, then $K$ is an ellipsoid.
  (The authors state that Petty, *Affine isoperimetric problems*, Ann. N.Y. Acad. Sci. 440 (1985) 113–127, proved this for $N\ge3$ under
  $C^2$-regularity or rotational symmetry; I could not access Petty's paper and rely on [MdP] for both statements.)
- **[C1]** Caffarelli, *A localization property of viscosity solutions to the Monge–Ampère equation and their strict convexity*, Ann. of Math.
  131 (1990) 129–134 (as stated in [MdP, Thm 2.3]): if $\Omega$ is open convex, $u$ convex with $\lambda\,dx\le\nu_u\le\Lambda\,dx$ ($\nu_u$ the Monge–Ampère
  measure), $x\in\Omega$, $p\in\partial u(x)$, and $\{y\in\Omega:u(y)=u(x)+p\cdot(y-x)\}$ has more than one point, then it has no extremal point in $\Omega$.
  Consequence [MdP, Cor. 2.4]: a convex $u:\mathbb R^N\to\mathbb R$ with $\lambda\,dx\le\nu_u\le\Lambda\,dx$ on $\mathbb R^N$ is strictly convex.
- **[C2]** Caffarelli, *Interior $W^{2,p}$ estimates for solutions of the Monge–Ampère equation*, Ann. of Math. 131 (1990) 135–150 (as stated in
  A. Figalli, *On the Monge–Ampère equation*, Séminaire Bourbaki Exp. 1148 (2018), arXiv:1805.05028, §3.4, and
  Figalli, *The Monge–Ampère equation and its applications*, EMS 2017, Thm 4.42 as cited there): if $\Omega$ is a normalized convex set, $\nu_u=f\,dx$ in $\Omega$,
  $u=0$ on $\partial\Omega$, $0<\lambda\le f\le1/\lambda$ and $f\in C^{0,\alpha}_{loc}(\Omega)$, then $u\in C^{2,\alpha}_{loc}(\Omega)$. For a strictly convex solution
  in any domain this applies (after an affine normalization) in every section $S(x,p,t)\Subset\Omega$, giving $u\in C^{2,\alpha}$ near $x$.
- **[GT]** Gilbarg–Trudinger, *Elliptic PDE of second order*, Lemma 17.16 (higher regularity for $F[u]=0$, $F\in C^{k,\alpha}$, $k\ge1$, $F$ elliptic at $u$):
  applied to $\log\det D^2u-\log F(x)=0$, a $C^{2,\alpha}$ solution with $D^2u>0$ and $F\in C^{k,\alpha}$ is $C^{k+2,\alpha}$.
- **[MSY]** Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025) 509–558 (arXiv:2408.08171), *Theorem 1.1*: Let $K$ be a star body in $\mathbb R^n$,
  $n\ge3$ (star body = star-shaped with **positive continuous** radial function; $\rho_{IK}(\theta)=|K\cap\theta^\perp|_{n-1}$, their (1.1)). Then $I^2K=cK$
  for some $c>0$ iff $K$ is a centred ellipsoid.

**(a) Every (BP8) body is $C^\infty$ with positive Gauss curvature.**
1. $\rho$ is Lipschitz on $S^{n-1}$ ($rB^n\subset K$), so $A(\theta)=\frac1{n-1}\int_{S^{n-2}}\rho^{n-1}(R_\theta\eta)d\eta$ ($R_\theta\in SO(n)$ smooth in $\theta$ locally,
   $R_\theta e_n=\theta$) is Lipschitz and positive. (BP8) says $S_K=C A^{n+1}\sigma$ with $CA^{n+1}$ positive and continuous: $K$ possesses the curvature
   function $f_K=CA^{n+1}$ in the sense of [MdP] (hypothesis checked).
2. [MdP, Thm 3.1]: $w=\frac12h^2$ solves $\nu_w=F\,dx$ on $\mathbb R^n$, $F(x)=(f_Kh^{n+1})(x/|x|)$, and $\lambda\le F\le\Lambda$ on $\mathbb R^n$ (continuous positive
   0-homogeneous). [MdP, Cor. 2.4] (from [C1]): $w$ is strictly convex on $\mathbb R^n$.
3. Near any $x_0\in S^{n-1}$, $F$ is Lipschitz (product of Lipschitz functions, composed with $x/|x|$), so [C2] in sections $S(x_0,p,t)$ contained in
   $B(x_0,\frac12)$ gives $w\in C^{2,\alpha}$ near $S^{n-1}$, hence $h\in C^{2,\alpha}(S^{n-1})$. Then $\det(\nabla^2h+h\,I)=f_K>0$ pointwise with $\nabla^2h+hI\ge0$,
   so it is positive definite: the inverse Gauss map $\nabla h|_{S^{n-1}}$ is a $C^{1,\alpha}$ diffeomorphism onto $\partial K$, whose unit normal is therefore
   $C^{1,\alpha}$; so $\partial K\in C^{2,\alpha}$ with positive curvature. (Remark: strict convexity of $w$ alone already shows normal cones are rays — if
   $\nu_1\ne\nu_2$ were normals at $p$ then $h\equiv1$ on $[\nu_1/h(\nu_1),\nu_2/h(\nu_2)]$, so $w$ would be constant on a segment.)
4. Bootstrap: $\partial K\in C^{k,\alpha}$ ⇒ $\rho\in C^{k,\alpha}$ (implicit function theorem; rays from $0$ are transversal to $\partial K$) ⇒ $A\in C^{k,\alpha}$
   (differentiate under the integral in step 1) ⇒ $F\in C^{k,\alpha}$ near $S^{n-1}$ ⇒ $w\in C^{k+2,\alpha}$ near $S^{n-1}$ by [GT] (the equation is uniformly
   elliptic since $D^2w$ is continuous and positive definite there) ⇒ $h\in C^{k+2,\alpha}$ ⇒ $\partial K\in C^{k+2,\alpha}$. Hence $\partial K\in C^\infty$, curvature $>0$. $\square$

**(b) (BP5) and (BP8) ⇒ ellipsoid.** $A=C_5/h$ everywhere, so $f_K=C_8A^{n+1}=C_8C_5^{n+1}h^{-(n+1)}$ on $S^{n-1}$, with $f_K$ positive continuous (step 1).
[MdP, Thm 1.1] applies verbatim ($c_K=C_8C_5^{n+1}>0$): $K$ is an ellipsoid, centred since $K=-K$. (Alternatively by (a) $K$ is $C^\infty_+$ and Petty's
$C^2$ version applies; in that case the argument is: $w=\frac12h^2$ has $\det D^2w=c$ on $\mathbb R^n\setminus0$, by [MdP] Thm 3.1 also on $\mathbb R^n$ in the
Aleksandrov sense, so $w$ is smooth (Cor. 2.4 + their Thm 2.2) and quadratic by Pogorelov's theorem.) $\square$

**(c) $K$ and $K^\circ$ both (BP5) ⇒ ellipsoid.** $IK=C_1K^\circ$ and $I(K^\circ)=C_2K$. Since $\rho_{I(\lambda L)}=\lambda^{n-1}\rho_{IL}$,
$I^2K=I(C_1K^\circ)=C_1^{n-1}C_2K$. $K$ is an origin-symmetric convex body, hence a star body in the sense of [MSY] (positive continuous radial
function), $n\ge3$, and their $I$ is the same operator. [MSY, Thm 1.1] gives that $K$ is a centred ellipsoid. $\square$

(Remark: (a) does not use (BP5); the Lipschitz regularity of $A$ for *every* convex body is what makes the bootstrap start without a $C^{1,\gamma}$ step.)

## R6 (Santaló functional, second order) — HOLDS as a formal second-order statement (proved; numerically confirmed)

**Setting.** $n\ge3$, $\phi\in C^\infty(S^{n-1})$ even, $\rho_{K_\epsilon}=1+\epsilon\phi$ (convex for small $|\epsilon|$), $\phi=\sum_{k\,\mathrm{even}}\phi_k$ (spherical
harmonics), $\langle f\rangle=\int f\,d\bar\sigma$ with $\bar\sigma$ the normalized measure, $\mathcal R$ the Funk transform normalized as an average over great
subspheres, $\lambda_k=P^{(n)}_k(0)$ its eigenvalue on $\mathcal H_k$ (Funk–Hecke).

**Claim.**
$$\Psi(IK_\epsilon)-\Psi(K_\epsilon)=\epsilon^2\,\Psi(B^n)\sum_{k\ge4\ \mathrm{even}}q_k\big(1-(n-1)^2\lambda_k^2\big)\langle\phi_k^2\rangle+O(\epsilon^3),\qquad
q_k=\tfrac n2\big(k(k+n-2)-2n\big),$$
and every coefficient is $>0$; so $\Psi(IK_\epsilon)>\Psi(K_\epsilon)$ for small $\epsilon\ne0$ unless $\phi\in\mathcal H_0\oplus\mathcal H_2$, i.e. unless $K_\epsilon$ is an
ellipsoid to first order (then the difference is $O(\epsilon^3)$).

*Proof.* (1) $h_{K_\epsilon}=1+\epsilon\phi+\frac{\epsilon^2}2|\nabla_S\phi|^2+O(\epsilon^3)$ uniformly: $h(u)=\max_\theta\rho(\theta)\langle\theta,u\rangle$; with $\theta=\exp_u(\xi)$,
$|\xi|=O(\epsilon)$, the function is $1+\epsilon\phi(u)+\epsilon\langle\nabla\phi(u),\xi\rangle-\frac12|\xi|^2+O(\epsilon^3)$, maximal at $\xi=\epsilon\nabla\phi(u)$.
(2) $\frac{\Psi(K)}{\Psi(B)}=\langle\rho^n\rangle\langle h^{-n}\rangle=\big(1+n\epsilon\langle\phi\rangle+\binom n2\epsilon^2\langle\phi^2\rangle\big)\big(1-n\epsilon\langle\phi\rangle+\frac{n(n+1)}2\epsilon^2\langle\phi^2\rangle-\frac n2\epsilon^2\langle|\nabla\phi|^2\rangle\big)+O(\epsilon^3)$
$=1+\epsilon^2\big[n^2(\langle\phi^2\rangle-\langle\phi\rangle^2)-\frac n2\langle|\nabla\phi|^2\rangle\big]+O(\epsilon^3)=1-\epsilon^2Q(\phi)+O(\epsilon^3)$, $Q(\phi)=\sum_{k\ge2}q_k\langle\phi_k^2\rangle$,
using $\langle|\nabla\phi_k|^2\rangle=k(k+n-2)\langle\phi_k^2\rangle$; the constant part $\phi_0$ drops out (only the variance enters: dilation invariance), $q_2=0$
($GL(n)$ invariance), $q_k>0$ for even $k\ge4$; there is no linear term.
(3) $\rho_{IK_\epsilon}=\frac{|S^{n-2}|}{n-1}\mathcal R[(1+\epsilon\phi)^{n-1}]=c_n\big(1+\epsilon(n-1)\mathcal R\phi+O(\epsilon^2)\big)$ in $C^1$, and $\mathcal R\phi_k=\lambda_k\phi_k$.
(4) $\Psi$ is dilation invariant and (2) has no linear term, so the $O(\epsilon^2)$ part of $\rho_{IK}/c_n-1$ enters only at $O(\epsilon^3)$:
$\Psi(IK_\epsilon)/\Psi(B)=1-\epsilon^2Q((n-1)\mathcal R\phi)+O(\epsilon^3)=1-\epsilon^2\sum_kq_k(n-1)^2\lambda_k^2\langle\phi_k^2\rangle+O(\epsilon^3)$.
(5) For even $k$: $\lambda_k=(-1)^{k/2}\frac{1\cdot3\cdots(k-1)}{(n-1)(n+1)\cdots(n+k-3)}$, so $(n-1)\lambda_0=n-1$, $(n-1)\lambda_2=-1$ (first-order ellipsoids go to first-order
polar ellipsoids), $(n-1)\lambda_4=\frac3{n+1}$, and $|\lambda_{k+2}/\lambda_k|=\frac{k+1}{n+k-1}<1$. Hence $(n-1)|\lambda_k|\le\frac3{n+1}<1$ for even $k\ge4$, $n\ge3$
($=1$ for $n=2$, consistent with Radon curves). Subtract (2) from (4). $\square$
*Numerics* (`code_blind_A/r6_check.txt`): multiplier formula checked against Gegenbauer values for $n\le10$, $k\le40$; in $\mathbb R^3$ with $\phi=P_k(\cos\psi)$
the computed second-order coefficients of $\Psi(K)/\Psi(B)$ and $\Psi(IK)/\Psi(B)$ are $-2.3333,-1.3124$ ($k=4$; predicted $-21/9$, $-21/16$) and
$-4.1532,-1.6225$ ($k=6$; predicted $-54/13$, $-1.6226$), and $\approx0$ for $k=2$.
*Scope.* This is a statement about the second variation only; it does not control the $O(\epsilon^3)$ remainder and does not by itself reprove
the local theorem. For a (BP5) body $\Psi(IK)=\Psi(CK^\circ)=\Psi(K)$, so a smooth family of (BP5) bodies through the ball is tangent to the
ellipsoids at first order.

## Discrepancies / notes for the coordinator

**Verdict (level 1).** All six statements were reconstructed independently; none is false. R1, R3, R4, R5, R6 are proved here from scratch;
R2 is proved modulo published theorems whose hypotheses I checked. **Agreement with the written proofs was not checked**, because this task
forbade reading `constructor_A.md`; the coordinator should compare (for example the zonoid density $f_u=\frac12\rho^n(N_u+M_u)$ in R1, the
meridian equation $H(s)G(s)=ZR^3s$ in R3–R5, and the triangular relations (i)$_k$, (ii)$_k$ in R4).

1. *R1* holds for every $n\ge3$. In particular "no polytope solves (BP5)" holds for $n=3$ too, which is stronger than the Zhang-based remark in
   `NOTE.md` §3 ($n\ge4$). The mechanism is the one suggested: Lemma 1.2 gives an explicit one-sided derivative of $A$.
2. *R3* is slightly stronger than stated. With no smoothness at all, $H'(1^-)=R-Z^2/R$, i.e. the support function has a second-order Peano
   expansion with curvature radius $Z^2/R$ at the equatorial normal. Pointwise twice differentiability suffices for both curvature claims, and
   twice differentiability at the equator alone already forces the Peano expansion $h(\alpha)=Z\cos\alpha+\frac{R^2}{2Z}\alpha^2+o(\alpha^2)$ at the pole.
3. *R4*: the hypothesis "positive curvature near the pole and the equator" is redundant. Any $C^2$ meridian has curvatures $R/Z^2$ and $Z/R^2$
   there by R3, hence positive curvature nearby. The argument says nothing about $C^\infty$ meridians that are not analytic.
4. *R2*, citations. `NOTE.md` §3 attributes "$f_Kh_K^{n+1}\equiv$ const ⇒ ellipsoid" to Petty 1985 / Calabi 1958 without a regularity hypothesis.
   According to Marini–De Philippis (Kodai Math. J. 37 (2014) 586–594), Petty proved it for $n\ge3$ only for $C^2$ bodies or bodies of revolution,
   and the regularity-free version (for bodies with a positive continuous curvature function) is their Theorem 1.1. Either version suffices for
   R2(b), because R2(a) gives $C^\infty_+$. I could not access Petty's paper itself. R2(a) does not use (BP5), and it needs no $C^{1,\gamma}$ step,
   because $A$ is Lipschitz for every convex body with $0$ in its interior, so $f_K=CA^{n+1}$ is Lipschitz from the start.
5. *R6* holds as a formal second-order statement with the explicit coefficient
   $\Psi(B)\sum_{k\ge4}q_k(1-(n-1)^2\lambda_k^2)\langle\phi_k^2\rangle$, $q_k=\frac n2(k(k+n-2)-2n)$, $(n-1)|\lambda_k|\le\frac3{n+1}$. It is not a nonperturbative statement.
6. Scratch outputs: `code_blind_A/r1_check.txt` (Lemma 1.2), `r3_reduction_check.txt` (ℝ⁴ reduction, ellipsoid identity, forced $H'(1^-)$),
   `r4_jets.txt` (jet recursion), `r6_check.txt` (multipliers and second variation). These are evidence only; the proofs above do not rely on them.
