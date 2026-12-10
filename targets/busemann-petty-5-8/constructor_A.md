# Constructor A: fifth and eighth Busemann–Petty problems

Curated by Paata Ivanisvili

STATUS: both problems remain OPEN. Partial results: structural theorems for (BP5) in all $n\ge3$; regularity for (BP8); a
reduction for bodies of revolution with a complete jet-level result in $\mathbb R^4$ (analytic case proved); a candidate global
Lyapunov functional with numerical evidence. No counterexample found. Nothing here is audited.

Tags: [proved] = proof written here (unaudited); [proved, given X] = proof uses the cited theorem X; [sketch] = argument outlined,
details missing; [numerical]; [failed] = route checked and abandoned. Novelty labels are from the searches in §7.

## Summary

1. **Faces of (BP5) bodies (all $n\ge3$).** [proved] Differentiating $h_KA_K\equiv C$ one-sidedly at a non-smooth direction $u$ gives the
   kink-balance identity $F(K,u)-h(u)u=\frac{h}{2A}Z_u-\frac hA b_u$. Here $Z_u$ is a zonoid in $u^\perp$ whose generating measure is
   absolutely continuous, so it is strictly convex (Theorem 1.2). Consequences: every face is a point or a strictly convex facet; there are
   no faces of dimension $1,\dots,n-2$; there are no polytopes, cylinders or double cones; $C^1$ solutions are strictly convex
   (Cor. 1.4–1.6). NEW AS FAR AS WE CAN TELL, except that no polytope solves (BP5) for $n\ge4$, which already follows from Zhang 1999.
2. **(BP8) is regular and relations between the problems.** [proved, given Caffarelli / Petty / MSY] (BP8) solutions are $C^\infty_+$
   (Prop. 2.1). (BP5)∧(BP8) ⇒ ellipsoid (Cor. 2.3). $K$ and $K^\circ$ both (BP5) ⇒ ellipsoid (Cor. 2.4). These are elementary and
   were not found stated.
3. **Bodies of revolution.** (BP5) reduces to the Volterra equation $H(s)\,\mathcal A_n[\rho^{n-1}](s)=C$ (3.1). For even $n$ it is local
   (Lemma 3.3); for $n=4$ it reads $\rho(\text{elev}\,\alpha)^3h(\alpha)^2\cos\alpha=C'Y_z(\alpha)$. In $\mathbb R^4$ [proved]: (BP5) bodies of
   revolution are strictly convex. If $C^2$ at the pole and equator, their curvatures there are those of the ellipse with the same
   axes. If $C^\infty$ with positive curvature there, their jets agree with that ellipse to all orders. **Real-analytic (BP5) bodies of revolution in $\mathbb R^4$ are ellipsoids**
   (Theorems 3.5, 3.6). A Radon meridian forces an ellipse (Prop. 3.8). NEW AS FAR AS WE CAN TELL. The argument fails for odd $n$
   (nonlocal) and for $n\ge6$ (too many free jets).
4. **Lyapunov functionals.** [failed] The Banach–Mazur distance to the ball can increase under $I$ (Prop. 2.6, numerical).
   [proved to second order; numerical] The Santaló functional $\Psi=\mathrm{vol}\,K\,\mathrm{vol}\,K^\circ$ increases: the second-order
   formula is Prop. 2.7, and there are 271/271 numerical cases (bodies of revolution with $n=3$–$6$, and cube, octahedron, $\ell_p$ balls and random polytopes in $\mathbb R^3$). This gives **Conjecture S:
   $\Psi(IK)\ge\Psi(K)$, with equality only for ellipsoids**. It implies (BP5) and MSY. NEW AS FAR AS WE CAN TELL.
5. **Numerics** [numerical]. On bodies of revolution ($n=3,4$), the iteration $K\mapsto(IK)^\circ$, normalised, converges to the ball from
   every start, at the predicted rate $3/(n+1)$. A least-squares search from 30 random starts, which can also find repelling
   solutions, found only the ball. No non-ellipsoidal solution was found.
6. **Quantitative local result.** Not achieved; a $C^2$-topology sketch with explicit spectral gap $1-\frac{15}{(n+1)(n+3)}$ is in §5.

**Smallest missing lemma** (§6). *Lemma F:* a (BP5) meridian in $\mathbb R^4$ that is $C^\infty$ near the pole and the equator, with
infinite-order contact with the ellipse $E_{R,Z}$ there, equals $E_{R,Z}$. With Theorem 3.6 this would settle (BP5) for smooth
bodies of revolution in $\mathbb R^4$. The globally decisive (larger) statement is Conjecture S.

Contents: §1 faces (kink balance); §2 (BP8) regularity, relations, Lyapunov functionals; §3 bodies of revolution; §4 numerics; §5
quantitative remarks; §6 missing lemma; §7 novelty audit; §8 references. Notation as in `NOTE.md` §2.

## 1. Faces of solutions of (BP5): the kink-balance identity

Notation as in `NOTE.md` §2. Throughout $K\subset\mathbb R^n$, $n\ge3$, is an origin-symmetric convex body, $\|\cdot\|=\|\cdot\|_K$,
$\rho=1/\|\cdot\|$ (extended $(-1)$-homogeneously), $\sigma$ the unnormalised measure on $S^{n-1}\cap u^\perp$, and
$$A(\theta)=\tfrac1{n-1}\int_{S^{n-1}\cap\theta^\perp}\rho^{n-1}\,d\sigma .$$
For $\xi\ne0$ let $\partial\|\xi\|$ be the subdifferential of the norm at $\xi$ (a compact convex set; $\langle y,\xi\rangle=\|\xi\|$ for
$y\in\partial\|\xi\|$; $\partial\|t\xi\|=\partial\|\xi\|$ for $t>0$; $\partial\|-\xi\|=-\partial\|\xi\|$). For $u\in S^{n-1}$ put
$$m_u^\pm(\xi)=\max/\min_{y\in\partial\|\xi\|}\langle y,u\rangle,\qquad \omega_u=m_u^+-m_u^-\ \ge0,\qquad \bar m_u=\tfrac12(m_u^++m_u^-).$$
$\omega_u(\xi)>0$ means: the boundary point $\rho(\xi)\xi$ of $K$ is a singular point (more than one outer normal), and the normals
there do not all have the same $u$-component after the normalisation $\langle y,\xi\rangle=\|\xi\|$. All three functions are
bounded: $|y|\le 1/r_K$ for $y\in\partial\|\xi\|$, $|\xi|=1$, where $r_KB^n\subset K$.

For $u\perp w$, $|u|=|w|=1$, let $R_t$ be the rotation by angle $t$ in the plane $\mathrm{span}(u,w)$ with $R_tu=u\cos t+w\sin t=:\theta_t$,
fixing $\mathrm{span}(u,w)^\perp$. $F(K,u)=\{x\in K:\langle x,u\rangle=h(u)\}$ is the face with outer normal $u$ and
$F'_u=F(K,u)-h(u)u\subset u^\perp$.

**Lemma 1.1 (one-sided derivatives).** For all $u\perp w$ as above:
(a) $\displaystyle\frac{d^+}{dt}\Big|_{t=0}h(\theta_t)=h_{F'_u}(w)$;
(b) $\displaystyle\frac{d^+}{dt}\Big|_{t=0}A(\theta_t)=\int_{S^{n-1}\cap u^\perp}\rho^n\,\big(\langle\xi,w\rangle\,\bar m_u-\tfrac12|\langle\xi,w\rangle|\,\omega_u\big)\,d\sigma(\xi).$

*Proof.* (a) $h$ is convex and $1$-homogeneous, so its directional derivative at $u$ is $h'(u;v)=\max_{x\in F(K,u)}\langle x,v\rangle$
(Schneider 2014, Thm 1.7.2). Since $\theta_t=u+tw+O(t^2)$ and $h$ is Lipschitz, $h(\theta_t)=h(u)+t\,h'(u;w)+o(t)$, and
$h'(u;w)=h_{F(K,u)}(w)=h_{F'_u}(w)$ because $w\perp u$.

(b) $R_t$ maps $u^\perp$ isometrically onto $\theta_t^\perp$, so $A(\theta_t)=\frac1{n-1}\int_{S^{n-1}\cap u^\perp}\rho(R_t\xi)^{n-1}d\sigma(\xi)$.
For $\xi\in u^\perp$ write $\xi=aw+\eta$ with $a=\langle\xi,w\rangle$, $\eta\perp u,w$; then $R_t\xi=a(-u\sin t+w\cos t)+\eta=\xi-atu+O(t^2)$.
The norm is convex and finite, hence has one-sided directional derivatives $\|\cdot\|'(\xi;v)=\max_{y\in\partial\|\xi\|}\langle y,v\rangle$
(Schneider 2014, Thm 1.7.2 applied to $h_{K^\circ}=\|\cdot\|$); $\rho$ is locally Lipschitz on $\mathbb R^n\setminus\{0\}$. Hence
$$\rho(R_t\xi)=\frac1{\|\xi\|+t\|\cdot\|'(\xi;-au)+o(t)}=\rho(\xi)-t\rho(\xi)^2\|\cdot\|'(\xi;-au)+o(t).$$
Now $\|\cdot\|'(\xi;-au)=\max_y(-a\langle y,u\rangle)$ equals $-a\,m_u^-$ if $a\ge0$ and $|a|\,m_u^+$ if $a<0$; so
$-\|\cdot\|'(\xi;-au)=a^+m_u^--a^-m_u^+=a\bar m_u-\frac12|a|\omega_u$. The difference quotients
$t^{-1}(\rho(R_t\xi)^{n-1}-\rho(\xi)^{n-1})$ are bounded uniformly in $\xi$ and $t\in(0,1]$ (Lipschitz bound times $|R_t\xi-\xi|/t\le1$),
so dominated convergence gives (b) (the factor $\frac1{n-1}$ cancels against $(n-1)\rho^{n-2}$). ∎

**Theorem 1.2 (kink balance; faces).** Let $K$ satisfy (BP5): $h\,A\equiv C$. Then for every $u\in S^{n-1}$:
$$F'_u=\frac{h(u)}{2A(u)}\,Z_u-\frac{h(u)}{A(u)}\,b_u ,\tag{1.1}$$
where $b_u=\int_{S^{n-1}\cap u^\perp}\rho^n\bar m_u\,\xi\,d\sigma(\xi)\in u^\perp$ and $Z_u\subset u^\perp$ is the zonoid
$$h_{Z_u}(w)=\int_{S^{n-1}\cap u^\perp}|\langle\xi,w\rangle|\,\rho(\xi)^n\omega_u(\xi)\,d\sigma(\xi)\qquad(w\in u^\perp).$$
Consequently:
(i) every face $F(K,u)$ is either a single point (iff $\omega_u=0$ $\sigma$-a.e. on $S^{n-1}\cap u^\perp$) or an $(n-1)$-dimensional
**strictly convex** body, a translate of $\frac{h(u)}{2A(u)}Z_u$;
(ii) $K$ has no faces of dimension $1,\dots,n-2$;
(iii) $F(K,u)$ is $(n-1)$-dimensional iff the set of singular boundary points of $K$ lying in $u^\perp$ with $\omega_u>0$ has
positive $\mathcal H^{n-2}$-measure (radially projected: positive $\sigma$-measure in $S^{n-1}\cap u^\perp$).

*Proof.* Fix $u$ and a unit $w\perp u$. $h$ and $A$ are continuous with one-sided derivatives along $t\mapsto\theta_t$ (Lemma 1.1),
so $0=\frac{d^+}{dt}|_0(hA)(\theta_t)=A(u)\,h_{F'_u}(w)+h(u)\big(\langle b_u,w\rangle-\frac12h_{Z_u}(w)\big)$. Both sides of
$h_{F'_u}(w)=\frac{h(u)}{A(u)}\big(\frac12h_{Z_u}(w)-\langle b_u,w\rangle\big)$ are positively $1$-homogeneous in $w\in u^\perp$, so the
identity holds on $u^\perp$; it is an identity of support functions of compact convex subsets of $u^\perp$, which gives (1.1).
$Z_u$ is the zonoid with even generating measure $\mu_u=\rho^n\omega_u\,\sigma$, which is absolutely continuous with bounded density on
the $(n-2)$-sphere $S^{n-1}\cap u^\perp$.
If $\mu_u=0$, $Z_u=\{0\}$ and $F(K,u)$ is a point. If $\mu_u\neq0$: for every $w\in u^\perp\setminus\{0\}$ the great subsphere
$w^\perp\cap S^{n-1}\cap u^\perp$ is $\sigma$-null, so $h_{Z_u}(w)+h_{Z_u}(-w)=2\int|\langle\xi,w\rangle|d\mu_u>0$: $Z_u$ has positive width in
every direction of $u^\perp$, hence is $(n-1)$-dimensional. Moreover the directional derivative of $h_{Z_u}$ at $w$ is
$h_{Z_u}'(w;v)=\int_{\langle\xi,w\rangle\ne0}\mathrm{sgn}\langle\xi,w\rangle\langle\xi,v\rangle\,d\mu_u+\int_{\langle\xi,w\rangle=0}|\langle\xi,v\rangle|\,d\mu_u$, and
the second integral vanishes because $\mu_u(w^\perp)=0$; so $h_{Z_u}$ is differentiable on $u^\perp\setminus\{0\}$ and $Z_u$ is
strictly convex (Schneider 2014, Cor. 1.7.3). This proves (i); (ii) follows; (iii) is the statement $\mu_u\neq0$. ∎

**Remark 1.3 (sanity check, the cube).** For $K=[-1,1]^3$, $u=(1,1,0)/\sqrt2$, $w=e_3$: the edges $\{(1,-1,z)\},\{(-1,1,z)\}$ lie in
$u^\perp$ and carry $\omega_u=\sqrt2$; Lemma 1.1(b) gives the kink $\lim_{t\downarrow0}t^{-1}(A(\theta_t)+A(\theta_{-t})-2A(u))=-h_{Z_u}(e_3)=-4$,
which agrees with the closed form $A(\theta_t)=(4-|\varepsilon|)\sqrt{2+\varepsilon^2}$, $\varepsilon=\sqrt2\tan t$ (direct computation of the
section $\{x+y+\varepsilon z=0\}\cap[-1,1]^3$, whose projection to the $xz$-plane is $\{|x|\le1,|z|\le1,|x+\varepsilon z|\le1\}$ of area $4-|\varepsilon|$).
So the section function of the cube is not $C^1$; it has only concave kinks, as Lemma 1.1 predicts in general
($A(\theta_t)+A(\theta_{-t})-2A(u)=-t\,h_{Z_u}(w)+o(t)$).

**Corollary 1.4.** No convex polytope in $\mathbb R^n$, $n\ge3$, satisfies (BP5). More generally (BP5) fails for every $K$ that has a
face of dimension between $1$ and $n-2$ (cylinders $B\times[-1,1]$, double cones $\mathrm{conv}(B\cup\{\pm e_n\})$, bodies of
revolution whose meridian contains a non-horizontal segment), for every $K$ with a facet that is not strictly convex, and for
every $K$ with a facet $F(K,u)$ such that $\partial K$ has no singular points in $u^\perp$ (e.g. $K=F+rB^n$-type rounded bodies).
*Proof.* Facets of polytopes are $(n-1)$-polytopes, not strictly convex for $n-1\ge2$; the other cases are Theorem 1.2(i)–(iii). ∎

**Corollary 1.5 (smooth or strictly convex).** If $K$ satisfies (BP5) and $\partial K$ is $C^1$, then $K$ is strictly convex. If $K$
satisfies (BP5) and is strictly convex, then for every $u$ the singular points of $\partial K$ in $u^\perp$ with $\omega_u>0$ form an
$\mathcal H^{n-2}$-null set. *Proof.* Theorem 1.2(i),(iii). ∎

**Corollary 1.6 (bodies of revolution in $\mathbb R^3$).** If a body of revolution $K\subset\mathbb R^3$ satisfies (BP5), its meridian
curve is strictly convex except possibly for horizontal segments at the poles. If there is a polar disc of radius $r_F>0$ at height
$Z=h(e_3)$, then the equator is a ridge of half-opening angle $\nu_0\in(0,\pi/2)$ (outer normals at the equator make angles
$\le\nu_0$ with the horizontal), and $r_F=\frac4\pi Z\tan\nu_0$.
*Proof.* A planar $2$-face of a convex body of revolution lies in a plane invariant under the rotations fixing its normal, hence is a
disc orthogonal to the axis centred on it; segments of the meridian that are not horizontal would give $1$-dimensional faces,
excluded by Theorem 1.2(ii). For $u=e_3$: $\omega_{e_3}$ is constant on the equator by symmetry; at $x=(R,0)$ (meridian coordinates)
the subgradients are $y=n/\langle n,x\rangle=(1,\tan\nu)/R$, $|\nu|\le\nu_0$, so $\omega=2\tan\nu_0/R$, $h_{Z_{e_3}}(w)=R^3\omega\int_0^{2\pi}|\cos t|\,dt=8R^2\tan\nu_0$,
$A(e_3)=\pi R^2$, and (1.1) gives $r_F=\frac{Z}{2\pi R^2}\,8R^2\tan\nu_0$. If $\nu_0=0$ there is no ridge and no disc. ∎

*Novelty.* Theorem 1.2 and Corollaries 1.4–1.6: NEW AS FAR AS WE CAN TELL (searches in §7), except that for polytopes with
$n\ge4$ the conclusion also follows from Zhang 1999 (see Remark 2.5). The one-sided derivative formula of
Lemma 1.1(b) is elementary; we did not find it stated.

**What Theorem 1.2 does not give.** It is a first-order statement at the directions where $h$ is not differentiable. It does not
exclude smooth strictly convex non-ellipsoidal solutions, nor bodies with strictly convex facets $F(K,u)$ matched by ridges of $K$ in
$u^\perp$ (Corollary 1.6 shows the matching condition can be met numerically by a one-parameter choice). Corners of $K$ are matched by
faces of $IK$ (since $IK=CK^\circ$), which is tautological and gives nothing.

## 2. Regularity for (BP8); relations between the problems; Lyapunov functionals

**Cited theorem C (regularity for the Minkowski problem; Caffarelli).** Let $L\subset\mathbb R^n$ be a convex body with
$S_L=f\,\sigma$. (a) If $0<\lambda\le f\le\Lambda$, then $L$ is strictly convex and smooth (unique supporting hyperplane at each
boundary point), and $h_L\in C^{1,\beta}(S^{n-1})$ for some $\beta>0$. (b) If moreover $f\in C^{k,\alpha}(S^{n-1})$, $k\ge0$,
$0<\alpha<1$, then $h_L\in C^{k+2,\alpha}$ and $\nabla^2h_L+h_L\mathrm{Id}>0$.
(L. Caffarelli, Ann. of Math. 131 (1990) 129–134 and 135–150; Comm. Pure Appl. Math. 44 (1991) 965–969; for the Minkowski
problem as stated here see the survey of Trudinger–Wang, *The Monge–Ampère equation and its geometric applications*, Handbook of
Geometric Analysis I (2008), §4, and Cheng–Yau, CPAM 29 (1976) 495–516 for (b) with smooth positive $f$.) We use C as a black
box; the exact form of (a) should be checked by the auditor.

**Proposition 2.1 ((BP8) solutions are $C^\infty_+$).** If $K$ satisfies (BP8), then $\partial K$ is $C^\infty$ with positive Gauss
curvature. [proved, given C]
*Proof.* $r_KB^n\subset K\subset R_KB^n$ gives $\kappa_{n-1}r_K^{n-1}\le A_K\le\kappa_{n-1}R_K^{n-1}$, so $f=CA_K^{n+1}$ is bounded
between positive constants; by C(a) $K$ is smooth and strictly convex, hence $\|\cdot\|_K$ is $C^1$ on $\mathbb R^n\setminus\{0\}$ and
$\rho\in C^1(S^{n-1})$. The Funk–Radon transform commutes with rotations, so it maps $C^{k,\alpha}$ into $C^{k,\alpha}$ (derivatives
along the Killing fields of $S^{n-1}$ commute with it); hence $A_K\in C^{1}$ and $f\in C^{0,\alpha}$. By C(b) $h\in C^{2,\alpha}$ with
$\nabla^2h+h\,\mathrm{Id}>0$, so $\partial K$ is $C^{2,\alpha}$ with positive curvature and $\rho\in C^{2,\alpha}$. Inductively
$\rho\in C^{k,\alpha}\Rightarrow f\in C^{k,\alpha}\Rightarrow h\in C^{k+2,\alpha}\Rightarrow\rho\in C^{k+2,\alpha}$ (positive curvature
makes $h\leftrightarrow\rho$ regularity-preserving). ∎
*Novelty:* folklore-level consequence of C; we did not find it stated (ANRY21 avoid it by a perturbative construction near the ball).

**Proposition 2.2 (reformulation of (BP8)).** For $C^2_+$ bodies, (BP8) $\iff$ $f_Kh_K^{n+1}=C\,(h_KA_K)^{n+1}$. Thus (BP8) says that
the centro-affine curvature $f_Kh_K^{n+1}$ is a power of the (BP5) quantity $h_KA_K$. [proved: algebra]

**Corollary 2.3.** If $K$ satisfies both (BP5) and (BP8), then $K$ is an ellipsoid. [proved, given Petty's theorem]
*Proof.* By Prop. 2.1 $K$ is $C^\infty_+$; by Prop. 2.2 $f_Kh_K^{n+1}$ is constant; an origin-symmetric $C^2_+$ body with
$f_Kh_K^{n+1}\equiv$ const is a centred ellipsoid (Petty 1985, *Affine isoperimetric problems*, Ann. N.Y. Acad. Sci. 440,
113–127; equivalently the uniqueness of elliptic affine spheres, Calabi 1958). ∎ *Novelty:* elementary; KNOWN in substance.

**Corollary 2.4.** If $K$ and $K^\circ$ both satisfy (BP5), then $K$ is an ellipsoid. [proved, given MSY]
*Proof.* $IK=CK^\circ$ and $I(K^\circ)=C'K$ give $I^2K=C^{n-1}I(K^\circ)=C^{n-1}C'K$; by Milman–Shabelman–Yehudayoff (Invent. Math.
241 (2025), main theorem: for $n\ge3$, $I^2K=cK$ for a star body $K$ iff $K$ is a centred ellipsoid) $K$ is an ellipsoid. ∎
*Novelty:* immediate from MSY; not found stated.

**Remark 2.5 (intersection-body obstruction).** (BP5) says $K^\circ=C^{-1}IK$ is the intersection body of a star body; by Koldobsky's
characterisation $1/h_K(x)$ (the $(-1)$-homogeneous extension) is then a positive definite distribution on $\mathbb R^n$. For
$n\le4$ this is automatic (every origin-symmetric convex body is an intersection body: Gardner, Ann. of Math. 140 (1994) for $n=3$;
Zhang, Ann. of Math. 149 (1999) for $n=4$); for $n\ge5$ it
excludes e.g. $K=B_p^n$, $1\le p<2$ (Koldobsky: $B_q^n$, $q>2$, is not an intersection body for $n\ge5$). It also excludes polytopes
for $n\ge4$: $K^\circ$ would be a polytope that is the intersection body of the star body $C^{-1/(n-1)}K$, and no origin-symmetric
polytope in $\mathbb R^n$, $n\ge4$, is the intersection body of a star body (G. Zhang, Mathematika 46 (1999) 29–34). Otherwise weak;
recorded for completeness. [proved, given the cited characterisations]

**Proposition 2.6 (no Banach–Mazur monotonicity).** The map $K\mapsto IK$ (equivalently $K\mapsto(IK)^\circ$, which has the same
Banach–Mazur distance to $B^n$) does not decrease the distance to the ball: there are convex bodies of revolution $K\subset\mathbb R^3$
arbitrarily close to $B^3$ with $d(IK,B)-1\approx1.6\,(d(K,B)-1)$. [numerical; heuristic proof]
*Heuristic.* For $\rho=1+\varepsilon\phi(z)$ with $\phi$ a bump of width $w$ around the equator ($\varepsilon\ll w^2$ keeps convexity),
$\rho_{IK}\approx1+2\varepsilon R\phi$ and $2R\phi(\theta)\approx\min(2,\,4w/(\pi\sin\alpha))$ is a spike at the poles of height $\approx2$,
which a degree-$2$ correction (the only freedom of the position) cannot flatten; the oscillation of $\rho_K-1$ is $\varepsilon$.
*Numerics* (`code_A/lyapunov_test.py`, `lyapunov_test.txt`; $d_{rev}$ = minimum over positions $\mathrm{diag}(1,\dots,1,\lambda)$). For a
body of revolution this is the Banach–Mazur distance to the ball: the set of inner products $S$ with
$a^2\|x\|_K^2\le\langle Sx,x\rangle\le b^2\|x\|_K^2$ is convex and invariant under the symmetry group, so averaging gives an optimal
invariant $S$.
band $\varepsilon=2\cdot10^{-4}$, $w=0.08$: $d_{rev}(K)-1=1.92\cdot10^{-4}$, $d_{rev}(IK)-1=3.04\cdot10^{-4}$ ($n=3$), $4.1\cdot10^{-4}$ ($n=4$);
also one random polytope-like body. Consequence: an attractor argument for $K\mapsto(IK)^\circ$ cannot use the Banach–Mazur
distance as Lyapunov function. [failed route]

**Proposition 2.7 (Santaló functional: local monotonicity).** Let $\Psi(K)=\mathrm{vol}(K)\mathrm{vol}(K^\circ)/\kappa_n^2\le1$
(Blaschke–Santaló; $=1$ iff ellipsoid). For $\rho_K=1+\varepsilon f$, $f=\sum_{m\ \mathrm{even}}f_m$ smooth,
$$\Psi(K)=1-\tfrac n2\varepsilon^2\sum_{m\ge4}\big(m(m+n-2)-2n\big)\|f_m\|^2+O(\varepsilon^3),\qquad
\Psi(IK)=1-\tfrac n2\varepsilon^2\sum_{m\ge4}\big(m(m+n-2)-2n\big)\mu_m^2\|f_m\|^2+O(\varepsilon^3),$$
with $\|\cdot\|$ the normalised $L^2(S^{n-1})$ norm and $\mu_m=-(n-1)\mathcal R_m$ the ANRY multipliers ($|\mu_m|<1$ for $m\ge4$, $n\ge3$).
So $\Psi(IK)>\Psi(K)$ at second order unless $K$ is an ellipsoid to first order. [proved as a formal second-order expansion; the
$O(\varepsilon^3)$ remainder is uniform for $\|f\|_{C^2}\le1$; the comparison of the two quadratic forms against the remainder is
not done]
*Derivation.* $h=1+\varepsilon f+\frac{\varepsilon^2}2|\nabla f|^2+O(\varepsilon^3)$ (maximise $(1+\varepsilon f(u+\delta))\cos|\delta|$ over
$\delta\perp u$; optimum $\delta=\varepsilon\nabla f$). Then $\mathrm{vol}K/\kappa_n=\langle1+n\varepsilon f+\binom n2\varepsilon^2f^2\rangle$,
$\mathrm{vol}K^\circ/\kappa_n=\langle1-n\varepsilon f-\frac n2\varepsilon^2|\nabla f|^2+\frac{n(n+1)}2\varepsilon^2f^2\rangle$, and the product is
$1+\varepsilon^2[n^2(\langle f^2\rangle-\langle f\rangle^2)-\frac n2\langle|\nabla f|^2\rangle]$; use $\langle|\nabla f_m|^2\rangle=m(m+n-2)\|f_m\|^2$. For $IK$:
$\Psi(IK)=\Psi((IK)^\circ)$ and $\rho_{(IK)^\circ}=1/h_{IK}=1-(n-1)\varepsilon\mathcal Rf+O(\varepsilon^2)$, whose degree-$m$ part is
$\mu_mf_m$ ($m\ge2$). The $O(\varepsilon^2)$ part of $\rho_{(IK)^\circ}$ only enters $\Psi$ at order $\varepsilon^3$ because $\Psi$ is
stationary at the ball. ∎

**Conjecture S (Santaló monotonicity of the intersection body operator).** For $n\ge3$ and every origin-symmetric convex body $K$,
$\mathrm{vol}(IK)\,\mathrm{vol}((IK)^\circ)\ge\mathrm{vol}(K)\,\mathrm{vol}(K^\circ)$, with equality only for ellipsoids.
*Consequences:* (BP5) ($IK=CK^\circ$ forces equality) and MSY's theorem ($I^2K=cK$ forces $\Psi(K)\le\Psi(IK)\le\Psi(I^2K)=\Psi(K)$).
*Evidence:* Prop. 2.7 (second order at the ball); $n=2$ is the equality case for all $K$ ($IK=2R_{90}K$), consistent with planar
Radon curves; all 271 non-ellipsoidal test bodies satisfy it (§4.3: bodies of revolution with $n=3$–$6$; cube, octahedron,
$\ell_p$ balls and random polytopes in $\mathbb R^3$). For example the cube goes from $\Psi=0.608$ to $0.810$. [numerical]
Not a "small" lemma: it implies MSY. Recorded as the natural global Lyapunov candidate.

## 3. Bodies of revolution

Axis $e_n$; $K$ origin-symmetric and rotation-invariant, hence also symmetric in $e_n^\perp$. Its meridian section $M$ (in the
$(r,z)$-plane) is a planar convex body symmetric in both axes; $h_K$, $\rho_K$ in meridian directions are $h_M$, $\rho_M$.
$R=\rho(\text{equator})=h(\text{horizontal})$ and $Z=\rho(\text{pole})=h(e_n)$ (the maxima of $|r|$ and $|z|$ on $M$ are attained on
the axes, by concavity and evenness of the width functions). Notation: $\psi$ polar angle of a radial direction, $\varphi=\frac\pi2-\psi$
its elevation, $\alpha$ polar angle of a normal; $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$.

**Lemma 3.1 (section function).** For $\theta$ at polar angle $\alpha$ and $s=\sin\alpha$,
$$A(\theta)=c_n\int_0^1g(sx)(1-x^2)^{\frac{n-4}2}dx=c_n\,s^{3-n}\int_0^sg(z)(s^2-z^2)^{\frac{n-4}2}dz,\qquad c_n=\frac{2|S^{n-3}|}{n-1}.$$
*Proof.* Take $\theta=e_1\sin\alpha+e_n\cos\alpha$. $S^{n-1}\cap\theta^\perp=\{\xi=w\cos t+\eta\sin t\}$ with $w=e_1\cos\alpha-e_n\sin\alpha$,
$\eta\in S^{n-3}\subset\mathrm{span}(e_2,\dots,e_{n-1})$, $t\in[0,\pi]$, $d\sigma_{n-2}=\sin^{n-3}t\,dt\,d\sigma_{n-3}(\eta)$; $|\langle\xi,e_n\rangle|=s|\cos t|$
and $\rho(\xi)$ depends only on $|\langle\xi,e_n\rangle|$. So $A=\frac{|S^{n-3}|}{n-1}\int_0^\pi g(s|\cos t|)\sin^{n-3}t\,dt$; substitute $x=\cos t$. ∎
(Checked numerically against closed forms for cylinders: `code_A/test_rev.py`, error $3\cdot10^{-9}$.)

So (BP5) for bodies of revolution is the one-variable equation
$$H(s)\cdot\mathcal A_n[g](s)=C\quad(0\le s\le1),\qquad \mathcal A_n[g](s)=c_n\int_0^1g(sx)(1-x^2)^{\frac{n-4}2}dx .\tag{3.1}$$
$\mathcal A_n[g](s)$ depends on $g$ on $[0,s]$ only (radial directions within angle $\alpha$ of the equator): a Volterra (Abel)
operator. The formula makes sense for real $n>2$, and as $n\downarrow2$ the probability measure $\propto(1-x^2)^{(n-4)/2}dx$ on $[0,1]$
tends to $\delta_1$, so (3.1) tends to $H(s)\rho(\arccos s)=C$, the planar Radon-curve equation $h(\alpha)\rho(\frac\pi2-\alpha)=C$.

**Lemma 3.2 (Birkhoff-conjugate pairing).** The radial direction at elevation $\alpha$ is the mirror image (in the $r$-axis) of the
tangent direction of $M$ at the support point $Y(\alpha)$ with normal at polar angle $\alpha$. So (3.1) couples $h$ at $Y(\alpha)$
with $\rho$ on the arc of directions between the equator and the direction conjugate (Birkhoff-orthogonal, in the norm with unit ball
$M$) to $Y(\alpha)$. *Proof.* The normal at $Y(\alpha)$ is $(\sin\alpha,\cos\alpha)$, the tangent $(\cos\alpha,-\sin\alpha)$; $\rho$ is
even in $z$. ∎

**Lemma 3.3 (even dimensions: local form).** Let $n=2k+2$, $k\ge1$, and $D_k=\frac d{ds}\big(\frac1{2s}\frac d{ds}\big)^{k-1}$. Then
$g(s)=\frac{1}{c_n(k-1)!}D_k\big[s^{n-3}\mathcal A_n[g](s)\big]$, so (3.1) is equivalent to
$$\rho(\arccos s)^{n-1}=\frac{C}{c_n(k-1)!}\,D_k\Big[\frac{s^{n-3}}{H(s)}\Big],\qquad 0<s<1,\tag{3.2}$$
a local functional-differential relation of order $k$ between $\rho$ at elevation $\alpha$ and $h$ at normal angle $\alpha$
($s=\sin\alpha$). For $n=4$: $\rho(\text{elev}\,\alpha)^3\,h(\alpha)^2\cos\alpha=\frac{C}{c_4}\,Y_z(\alpha)$, where $Y_z(\alpha)$ is the height of
the support point $Y(\alpha)$. For odd $n$ (3.1) is a half-integer Abel equation and is nonlocal.
*Proof.* $I_j(s)=\int_0^sg(z)(s^2-z^2)^{j-1}dz$ satisfies $I_j'=2s(j-1)I_{j-1}$ ($j\ge2$), $I_1'=g$. For $n=4$:
$\frac d{ds}\frac s{H}=\frac{H-sH'}{H^2}$, $H'(s)=h'(\alpha)/\cos\alpha$, and $h-h'\tan\alpha=Y_z/\cos\alpha$ since
$Y=h\,(\sin\alpha,\cos\alpha)+h'(\cos\alpha,-\sin\alpha)$. ∎

**Proposition 3.4 (endpoint identities, all $n$).** If (3.1) holds then $Z\,\kappa_{n-1}R^{n-1}=C=R\,\mathrm{vol}_{n-1}(K\cap e_1^\perp)$; in
particular for $n=3$, $\mathrm{area}(M)=\pi RZ$ (the area of the ellipse with the same axes). [proved: evaluate (3.1) at $s=0$ and $s=1$]

**Theorem 3.5 ($n=4$: strict convexity, endpoint curvatures).** Let $K\subset\mathbb R^4$ be a body of revolution satisfying (BP5). Then
(a) $h(\frac\pi2-\nu)=\cos\nu\,\big(R+\frac{Z^2}{2R}\nu^2+o(\nu^2)\big)$ as $\nu\downarrow0$; hence the equator is not a ridge, and if $M$ is
$C^2$ there its curvature radius is $Z^2/R$;
(b) $K$ has no polar facets, hence (Theorem 1.2) $K$ is strictly convex;
(c) if $M$ is $C^2$ near the equator and near the pole, the curvature radius at the pole is $R^2/Z$.
All three are the values of the ellipse with semi-axes $R,Z$. [proved, unaudited]
*Proof.* Integrated form of (3.2) with $k=1$: $G(s):=\int_0^sg=C's/H(s)$, $C'=C/c_4$. At $s\to0$: $g(0)=R^3$, $H(0)=Z$, so $C'=R^3Z$.
(a) Put $s=\cos\nu$ and $\Phi(\nu)=h(\frac\pi2-\nu)/\cos\nu-R\ge0$ (as $H(s)=h(\frac\pi2-\nu)$). Then
$C'\big(\frac1R-\frac1{R+\Phi}\big)=\int_{\cos\nu}^1g=Z^3(1-\cos\nu)+o(\nu^2)$ by continuity of $g$ at $1$ ($g(1)=Z^3$). So
$\Phi(\nu)=\frac{R^2Z^3}{2C'}\nu^2(1+o(1))=\frac{Z^2}{2R}\nu^2(1+o(1))$. A ridge would give $h(\frac\pi2-\nu)=R\cos\nu$, i.e. $\Phi\equiv0$, near $\nu=0$.
For a $C^2$ meridian with radius $r_{eq}$ at $(R,0)$, $Y(\frac\pi2-\nu)=(R-r_{eq}\nu^2/2,\ r_{eq}\nu)+o(\nu^2)$, so $\Phi=r_{eq}\nu^2/2+o(\nu^2)$.
(b) A convex body has at most countably many facets (each carries positive surface area), and the rotation orbit of a non-polar
normal is uncountable, so only $\pm e_4$ can be facet normals. A polar facet needs $\omega_{e_4}>0$ on a set of positive measure of the
equatorial sphere (Theorem 1.2(iii)); by symmetry $\omega_{e_4}$ is constant there, so this means a ridge along the whole equator,
excluded by (a). Faces of dimension $1,2$ are excluded by Theorem 1.2(ii). So all faces are points.
(c) Near the equator $\rho(\text{elev }\varphi)=R+\frac R2(1-\frac R{r_{eq}})\varphi^2+o(\varphi^2)$ (from $r=R-z^2/(2r_{eq})$), so
$g(z)=R^3+\frac32R^3(1-\frac R{r_{eq}})z^2+o(z^2)$; near the pole $H(s)=Z+\frac{r_p-Z}2s^2+o(s^2)$ ($h''+h=r_p$ at $\alpha=0$). Comparing
the $s^3$ terms of $G(s)=C's/H(s)$: $\frac{R^3}2(1-\frac R{r_{eq}})=-\frac{R^3}{2Z}(r_p-Z)$, i.e. $r_p/Z=R/r_{eq}=R^2/Z^2$. ∎

**Theorem 3.6 ($n=4$: infinite-order contact; analytic case).** Let $K\subset\mathbb R^4$ be a body of revolution satisfying (BP5) whose
meridian is $C^\infty$ with positive curvature near the pole and near the equator. Then at the pole and at the equator $M$ has contact of
infinite order with the ellipse $E_{R,Z}$ of semi-axes $R,Z$. If the meridian is real-analytic, $K$ is the ellipsoid of revolution
$E_{R,Z}$. [proved, unaudited]
*Proof.* Write the germs as power series: at the equator $g(z)=\sum_j\hat e_jz^{2j}$ ($z=\sin\varphi$) and $H$ as a series
$\sum_jE_jw^{2j}$ in $w=\cos\alpha$; at the pole $g=\sum_j\hat p_jy^{2j}$ ($y=\sin\psi$) and $H(s)=\sum_j\hat P_js^{2j}$. (Positive curvature
makes $h$ smooth at these points; evenness comes from the symmetries.) The integrated relation $G(s)=C's/H(s)$ gives two power-series
identities:
(i) at $s\to0$: $\frac{\hat e_m}{2m+1}=C'\big(-\hat P_m/\hat P_0^2+\text{poly}(\hat P_0,\dots,\hat P_{m-1})\big)$ (coefficient of $s^{2m+1}$);
(ii) at $s\to1$, using $\int_s^1g\,dz=\int_0^w g(\sqrt{1-y^2})\,\frac{y\,dy}{\sqrt{1-y^2}}$ and $s=\sqrt{1-w^2}$: the coefficient of $w^{2m}$ reads
$C'\big(E_m/E_0^2+\text{poly}(E_0,\dots,E_{m-1})\big)=\text{poly}(\hat p_0,\dots,\hat p_{m-1})$.
At each of the two points the jets of $h$ and of $\rho$ determine each other (the meridian germ determines both; conversely at a
point of positive curvature $h$ determines the germ, and $\rho$ always does), and the $j$-th coefficient of one depends only on the
coefficients of order $\le j$ of the other. Hence the recursion
$$\hat e_0=R^3,\ \hat P_0=Z,\ C'=R^3Z,\ E_0=R,\ \hat p_0=Z^3;\qquad
(\hat p_{\le m-1},E_{<m})\xrightarrow{\rm(ii)}E_m\xrightarrow{\rm duality}\hat e_m\xrightarrow{\rm(i)}\hat P_m\xrightarrow{\rm duality}\hat p_m$$
determines all jets from $(R,Z)$; the pivots $C'/E_0^2$, $C'/\hat P_0^2$ never vanish. $E_{R,Z}$ satisfies (BP5) and has the same $(R,Z)$,
so the jets agree. If the meridian is analytic, $\rho_M$ is analytic on $[0,\frac\pi2]$ (the meridian avoids the origin) and agrees with
$\rho_{E_{R,Z}}$ to infinite order at $\psi=\frac\pi2$; by the identity theorem they agree. (Positive curvature at the two points is
automatic in the analytic case by Theorem 3.5(a),(c).) ∎
*Check against the linearisation.* At the ball, with $f$ the zonal perturbation as a function of $t=\cos\psi$, $a(s)=f(s)$,
$b(s)=f(\sqrt{1-s^2})$, the linearised (3.2) is the system $sb'=c-3a-b$, $\frac{1-s^2}sa'=3b+a-c$, whose power-series recursion
$b_k=-\frac{3a_k}{2k+1}$, $a_{k+1}=\frac{(2k+1)^2-9}{2(k+1)(2k+1)}a_k$ ($k\ge1$) terminates at $k=1$: the only regular solutions are
$a_0+a_1t^2$ (scaling and the ellipsoid direction), in agreement with the ANRY multipliers $1-\mu_m=1+\frac{3(-1)^{m/2}}{m+1}\ne0$ for
$m\ge4$ (Chebyshev $U_m$ are the zonal harmonics on $S^3$; $\frac d{ds}[sU_m(\sqrt{1-s^2})]=(-1)^{m/2}(m+1)U_m(s)$).
*Why only $n=4$.* For odd $n$ the relation at $s\to1$ is nonlocal (the jet of $\rho$ at the pole depends on $A$ on all of $[0,1]$).
For $n=2k+2\ge6$, (ii) determines $E_{m+k-1}$ from $\hat p_{\le m-1}$, leaving $E_1,\dots,E_{k-1}$ free: the formal jet space has
dimension $k+1>2$, larger than the ellipsoid family, so the argument does not close (formal count, not written out). *Novelty:*
Lemma 3.3, Theorems 3.5, 3.6 NEW AS FAR AS WE CAN TELL.

**Remark 3.7 (why the reduction does not trivialise for $n=4$).** For small $\alpha$, (3.2) pairs support data of $M$ near the pole
with radial data near the equator; for $\alpha$ near $\frac\pi2$ it is the other way round. The two regimes meet at $\alpha_*$, where
$Y(\alpha_*)$ has elevation $\alpha_*$. So (BP5) becomes a fixed-point problem for the composition of the integrated form of (3.2) on
$[0,\sin\alpha_*]$, the support-to-radial duality on the polar arc, the integrated form on $[\sin\alpha_*,1]$, and the duality on the
equatorial arc; $\alpha_*$ is a free boundary. In the plane ($n=2$) the composition is the identity (polarity), which is why every
arc on a quarter extends to a Radon curve. For $n=4$ we found no contraction or monotonicity for the composition beyond the
linearised level (the ODE system above); this is where a global proof for $\mathbb R^4$ bodies of revolution would have to start.

**Proposition 3.8 ($n=4$: Radon meridians).** If a body of revolution $K\subset\mathbb R^4$ satisfies (BP5) and its meridian $M$ is a
Radon curve (i.e. $M$ satisfies the planar (BP5): $H(s)\rho(\arccos s)=C_2$), then $K$ is an ellipsoid. [proved]
*Proof.* Insert $\rho(\arccos s)=C_2/H$ into (3.2) with $k=1$: $C_2^3/H^3=C'(H-sH')/H^2$, i.e. $u-\frac s2u'=k$ for $u=H^2$, $k=C_2^3/C'$.
So $u=k+\lambda s^2$ and $h(\alpha)=\sqrt{k\cos^2\alpha+(k+\lambda)\sin^2\alpha}$, the support function of an ellipse. ∎
So for $n=4$, (BP5) for bodies of revolution is equivalent to: *the meridian of every (BP5) body of revolution is a Radon curve.*
Lemma 3.2 explains the link: (3.2) pairs $X$ (elevation $\alpha$) with $Y(\alpha)$ via reflected Birkhoff orthogonality, and this pairing is
an involution of $M$ exactly when $M$ is a Radon curve. The doubled pairing $\Phi_M$ fixes the pole and the equator; Theorem 3.6 is
the jet computation at these two fixed points.

## 4. Numerics on bodies of revolution [numerical]

All scripts are in `code_A/` (see `code_A/README.md`). Discretisation: radial function on a uniform grid of 4001 polar angles
$\psi\in[0,\frac\pi2]$, support function by direct maximisation with parabolic refinement, section function by (3.1) with a 300-node
Gauss–Jacobi rule (weight $(1-x^2)^{(n-4)/2}$). All runs use one core at `nice -n 10`.

**4.1 Validation** (`test_rev.py` → `test_rev.json`). (BP5) residual $\max|hA/\overline{hA}-1|$ of ellipsoids $\le10^{-7}$ for
$n=2.5,3,4,5$ (axes $1\times2$, $1\times0.4$). Cylinder in $\mathbb R^3$: $A$ matches the closed form ($1/\cos\alpha$ for $\alpha\le\frac\pi4$)
to $3\cdot10^{-9}$, and $A(\frac\pi2)=4/\pi$ to $3\cdot10^{-6}$. $T(\text{ellipse})$, normalised, is the ball to $8\cdot10^{-8}$.

**4.2 Iterating $T:K\mapsto(IK)^\circ$, normalised by the diagonal map making $\rho(0)=\rho(\frac\pi2)=1$** (`rev_iterate.py` →
`rev_iterate_3_4.txt`, `rev_iterate_3.0_4.0.json`). Fifteen starts: cylinders ($1\times1$, $1\times3$), double cone, superellipsoids
$p\in\{1.2,1.5,3,8\}$, two zonal bumps, and six random polytope-like bodies (superellipsoid cut by random meridian half-planes). In
$n=3$ and $n=4$ every start converges to the ball, and the (BP5) residual decays geometrically at the rate $|\mu_4|=3/(n+1)$ predicted by
the ANRY multipliers. Cylinder, $n=3$: residual $0.367,\ 0.084,\ 0.0167,\ 0.0041,\ 9.5\cdot10^{-4},\dots,\ 3.0\cdot10^{-6}$ every 5 steps
(ratio $\approx0.23\approx0.75^5$). For $n=4$ all residuals are below $10^{-9}$ after 40 steps ($0.6^{40}\approx1.3\cdot10^{-9}$). All iterates are
convex to discretisation accuracy (convex-hull test). *Reading:* on bodies of revolution in $\mathbb R^3,\mathbb R^4$ the ball is a global
attractor of $T$ modulo $GL$. No non-ellipsoidal attracting fixed point exists in the explored region. A repelling fixed point would be
invisible to this test; §4.5 covers that case.

**4.3 Santaló functional** (`lyapunov_test.py` → `lyapunov_test.txt`: 32 cases, $n=3,4$; `santalo_random.py` →
`santalo_random.txt`/`.json`: 56 non-ellipsoidal bodies $\times$ $n\in\{3,4,5,6\}$ = 224 cases, plus ellipsoid controls). The bodies are
cylinder, double cone, superellipsoids $p\in\{1.05,1.5,2.5,4,16\}$, capped balls, $\mathrm{conv}(B\cup\{\pm Ze_n\})$, rounded discs, lenses,
zonal bumps, a thin band, and 32 random polytope-like bodies. Results:
- $\Psi(IK)>\Psi(K)$ in all 256 non-ellipsoidal bodies-of-revolution cases. The smallest margin is $7.1\cdot10^{-6}$ (thin band, $n=3$); the ellipsoid
  controls give $|\Psi(IK)-\Psi(K)|\le5.2\cdot10^{-9}$ (worst case $n=6$, axes $1\times0.3$).
- $q=\log\Psi(IK)/\log\Psi(K)$ is at most $0.593,\ 0.385,\ 0.270,\ 0.199$ for $n=3,4,5,6$, attained by the rounded disc
  $B^{n-1}+\frac12B^n$. This is slightly above the near-ball value $\mu_4^2=9/(n+1)^2=0.5625,\ 0.36,\ 0.25,\ 0.184$ of Prop. 2.7. A degree-4
  bump gives $q=0.5596$ at $n=3$, matching the prediction.

- *Not of revolution, $\mathbb R^3$* (`santalo_3d.py` → `santalo_3d.txt`/`.json`; Fibonacci grids with 6000 quadrature points and
  40000 points for $h_{IK}$). For the cube $\Psi$ goes from $0.6079$ to $0.8103$; octahedron $0.6079\to0.7372$; cuboctahedron
  $0.7599\to0.8627$; hexagonal prism $0.6839\to0.8702$; $\ell_{1.2}$ $0.8230\to0.8915$; $\ell_{1.5}$ $0.9554\to0.9747$; $\ell_3$
  $0.9554\to0.9775$; $\ell_6$ $0.8230\to0.9137$; six random polytopes with margins $0.13$–$0.18$. Ball and ellipsoid controls are
  exact to $2.1\cdot10^{-4}$ (the bias is upward), and the cylinder agrees with the 1D code to $1.4\cdot10^{-4}$. All 15 margins
  exceed $0.019$. The largest ratio is $q=0.613$ (octahedron).

So the data (271/271 non-ellipsoidal cases) support Conjecture S in the quantitative form $1-\Psi(IK)\le c_n(1-\Psi(K))$ with
$c_n<1$; on this sample $c_3\approx0.62$.

**4.4 Banach–Mazur distance** (Prop. 2.6): it increases under $I$ for thin equatorial bands and for one random body [numerical].

**4.5 Least-squares (Levenberg–Marquardt) search** (`newton_rev.py` → `newton_rev.txt`/`.json`, `newton_rev_restart.txt`). This
search can also find fixed points that repel under $T$. Unknown: $h(\alpha)=1+\sum_{j=1}^{8}c_j\cos2j\alpha$. Residual: (BP5) on 61
angles, a penalty for $h''+h<0$, and the normalisation $h(0)=h(\frac\pi2)$, which leaves the ball as the only ellipsoid in the search
space. There were 15 random starts in each of $n=3,4$, with amplitudes up to $0.15$ (many of them non-convex). 28 of 30 runs reached
the ball (residual $\le4\cdot10^{-16}$). One more ($n=3$) did after a restart. The last ($n=4$, trial 5) stalls on the boundary of the
convexity constraint ($\min(h''+h)\approx10^{-7}$, an incipient corner). Its residual stays at $7.5\cdot10^{-3}$ when refined to
$J=16$, the convex body it defines has true residual $8.1\cdot10^{-3}$, and $T$ iterates that body to the ball. We read it as a local
minimum of the penalised problem, not a solution. No non-ellipsoidal solution was found. [numerical]

## 5. Quantitative local result: not achieved

ANRY's neighbourhood is in the Banach–Mazur metric, and its size comes from non-explicit constants: $\delta_0(\varepsilon,l)$ in the
maximal-function lemma, $C(l)$, and the Calderón–Zygmund constants. We did not make these explicit. In the stronger $C^2$ topology a
short explicit argument seems available; it is sketched here and not carried out. [sketch]
Put $K$ in isotropic position (this kills the degree-2 part of $\rho^{n+2}$) with $\langle\rho\rangle=1$, and write $\rho=1+f$ with
$\|f\|_{C^2}\le\delta$. Then $h=1+f+q$ with $0\le q\le C_1|\nabla f|^2$ and $\|q\|_{H^1}\le C_2\delta\|f\|_{H^1}$. On harmonics of degree
$m\ge4$, (BP5) becomes $(1-\mu_m)f_m=(\text{quadratic})_m$. The degree-2 part is quadratic by the choice of position. With
$\gamma_n=\min_{m\ge4}(1-\mu_m)=1-\frac{15}{(n+1)(n+3)}$ (the largest positive multiplier is $\mu_6$; $\gamma_3=0.375$, $\gamma_4=0.571$), this
gives $\|f-\langle f\rangle\|_{H^1}\le C_3\gamma_n^{-1}\delta\|f-\langle f\rangle\|_{H^1}$, so $K$ is a ball once $\delta<\gamma_n/C_3$. The constants
$C_1,C_2,C_3$ are elementary but were not computed. KNOWN in substance: this is the easy case of ANRY §9.

## 6. The smallest missing lemma

**Lemma F (flat perturbations; $n=4$, bodies of revolution).** Let $M$ be the meridian of a body of revolution $K\subset\mathbb R^4$
satisfying (BP5). Assume $M$ is $C^\infty$ near the pole and the equator and has infinite-order contact there with the ellipse
$E_{R,Z}$ (Theorem 3.6). Then $M=E_{R,Z}$.

With Theorems 3.5–3.6, Lemma F gives: *every (BP5) body of revolution in $\mathbb R^4$ that is $C^\infty$ near its poles and equator
is an ellipsoid.* The analytic case is already proved. Equivalent forms are Prop. 3.8 (the meridian is a Radon curve) and Remark 3.7
(the fixed-point problem for the composed arc map). The linearised version of Lemma F holds: the linearised (3.2) is a regular-singular
ODE system, whose $C^\infty$ solutions are analytic, so its kernel is the ellipsoid directions. What is missing is a nonlinear
unique-continuation or monotonicity argument along the orbits of the doubled conjugacy map $\Phi_M$. Its fixed points are the pole and
the equator, and $\Phi_M=\mathrm{id}$ exactly for Radon meridians.

Global candidate (larger): **Conjecture S** (§2), $\mathrm{vol}(IK)\mathrm{vol}((IK)^\circ)\ge\mathrm{vol}(K)\mathrm{vol}(K^\circ)$ with equality only
for ellipsoids. It implies (BP5) and MSY's theorem, it holds to second order at the ball, and it holds in 271/271 numerical cases, including cube, octahedron and random polytopes in $\mathbb R^3$.

Also missing, for (BP5) in general: a regularity lemma "(BP5) $\Rightarrow\partial K\in C^1$". Theorem 1.2 reduces the possible
singularities to matched pairs of a strictly convex facet and a ridge set of positive measure in $u^\perp$. For $\mathbb R^4$ bodies of
revolution this pair is excluded (Theorem 3.5); in $\mathbb R^3$ it is not, because of the one-parameter matching in Cor. 1.6.

## 7. Novelty audit

Searches (December 2026): "fifth Busemann–Petty problem" (+ polytope / bodies of revolution / Radon / intersection body polar);
"eighth Busemann–Petty problem" (+ regularity / surface area measure); "volume product intersection body / Santaló"; "Busemann
normality symmetric polytope"; "intersection body polytope"; ANRY21 (arXiv 2101.08384, full text); ANRY23 survey (*Analysis and
geometry near the unit ball*, Adv. Anal. Geom. 9, De Gruyter 2023); MSY 2025 (Invent. Math., full text, §9); Reuter 2024 (arXiv
2312.10574, centroid-body operators); Yaskin, JFA 287 (2024) 110561 (local Busemann-type inequality, ANRY method; not about
Problems 5/8 directly); Zawalski 2025 (arXiv 2507.11850, planar flotation; notes that the planar BP8 proof in [BP]
was never published and cites Balestro–Martini–Shonoda 2019, Thm 6.2); dual Problem 5 (Alfonseca–Nazarov–Ryabogin–Yaskin, ICERM
Dec 2024 talk and MCA 2025 abstract: local result near the ball; no preprint found); Zhang 1999 (*Intersection bodies and polytopes*,
Mathematika 46); Gardner 1994 (TAMS 342); Koldobsky's book; Ryabogin's publication list. The 2026 update of Gardner's book was not
accessible.

| result | status |
|---|---|
| Lemma 1.1, Theorem 1.2 (kink balance; faces are points or strictly convex facets), Cor. 1.4–1.6 | NEW AS FAR AS WE CAN TELL |
| no polytope satisfies (BP5), $n\ge4$ | KNOWN in substance: $K^\circ=C^{-1}IK$ would be a polytope that is the intersection body of a star body, impossible for $n\ge4$ by Zhang 1999 |
| no polytope satisfies (BP5), $n=3$; no cylinders, double cones, or faces of dimension $1..n-2$, all $n$ | NEW AS FAR AS WE CAN TELL |
| Prop. 2.1 ((BP8) ⇒ $C^\infty_+$) | folklore consequence of Caffarelli; not found stated |
| Cor. 2.3 (BP5 ∧ BP8 ⇒ ellipsoid), Cor. 2.4 ($K$ and $K^\circ$ both BP5 ⇒ ellipsoid) | elementary consequences of Petty 1985 and MSY 2025; not found stated |
| Remark 2.5 (intersection-body obstruction) | KNOWN ingredients (Koldobsky; Gardner 1994; Zhang 1999) |
| Prop. 2.6 (Banach–Mazur distance not monotone under $I$) | NEW AS FAR AS WE CAN TELL [numerical] |
| Prop. 2.7, Conjecture S (Santaló monotonicity of $I$) | NEW AS FAR AS WE CAN TELL; MSY §9 use Steiner-monotone functionals, not this one |
| Lemma 3.1, (3.1) | standard computation |
| Lemma 3.3 (even $n$: local form; $n=4$ geometric form), Prop. 3.4 | NEW AS FAR AS WE CAN TELL |
| Theorem 3.5 (strict convexity, endpoint curvatures, $n=4$), Theorem 3.6 (jets; analytic $\mathbb R^4$ bodies of revolution are ellipsoids), Prop. 3.8 (Radon meridian ⇒ ellipsoid) | NEW AS FAR AS WE CAN TELL |
| Linearised $n=4$ ODE; multipliers | KNOWN (ANRY21 multipliers); the ODE form is a re-derivation |
| Numerics §4 | NEW AS FAR AS WE CAN TELL [numerical] |

## 8. References (exact items used)

- [ANRY21] M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *A solution to the fifth and the eighth Busemann–Petty problems in a small
  neighborhood of the Euclidean ball*, Adv. Math. 390 (2021) 107920; arXiv:2101.08384 (`data/src/P130/BP58-arxiv.tex`).
- [ANRY23] same authors, *Analysis and geometry near the unit ball: proofs, counterexamples and open questions*, in Harmonic Analysis and
  Convexity, Adv. Anal. Geom. 9, De Gruyter (2023) 445–468, §5 (`data/pdf/P137_kent.txt`).
- [BP] H. Busemann, C. M. Petty, *Problems on convex bodies*, Math. Scand. 4 (1956) 88–94.
- [MSY] E. Milman, S. Shabelman, A. Yehudayoff, *Fixed and periodic points of the intersection body operator*, Invent. Math. (2025),
  doi:10.1007/s00222-025-01342-z; Thm 1.1, §9.
- [Pe85] C. M. Petty, *Affine isoperimetric problems*, Ann. New York Acad. Sci. 440 (1985) 113–127.
- [Pe55] C. M. Petty, *On the geometry of the Minkowski plane*, Riv. Mat. Univ. Parma 6 (1955) 269–292, Thm 5.6 (planar BP8).
- [D] M. M. Day, *Some characterizations of inner-product spaces*, Trans. AMS 62 (1947) 320–337 (Radon curves).
- [BMS] V. Balestro, H. Martini, E. Shonoda, *Concepts of curvatures in normed planes*, Expo. Math. 37 (2019) 347–381, Thm 6.2.
- [Z99] G. Zhang, *Intersection bodies and polytopes*, Mathematika 46 (1999) 29–34.
- [G94] R. J. Gardner, *Intersection bodies and the Busemann–Petty problem*, Trans. AMS 342 (1994) 435–445.
- [Ca] L. Caffarelli, Ann. of Math. 131 (1990) 129–134, 135–150; Comm. Pure Appl. Math. 44 (1991) 965–969.
- [Sch] R. Schneider, *Convex Bodies: the Brunn–Minkowski Theory*, 2nd ed., CUP 2014 (Thm 1.7.2, Cor. 1.7.3).
- [Ko] A. Koldobsky, *Fourier Analysis in Convex Geometry*, AMS 2005.
- [Re] C. Reuter, *Local fixed point results for centroid body operators*, arXiv:2312.10574 (2024).
- [Za] B. Zawalski, *On the homothety conjecture for the body of flotation and the body of buoyancy on a plane*, arXiv:2507.11850 (2025).
