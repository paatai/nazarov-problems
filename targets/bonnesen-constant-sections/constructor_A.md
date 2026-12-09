# Constructor A — bonnesen-constant-sections (N110), first pass

Curated by Paata Ivanisvili

Mechanisms assigned: (a) bodies of revolution in $\mathbb R^3$; (b) second-order perturbation of the ball.
Tags: [proved] = full proof written here (unaudited), [conditional on X], [numerical] (evidence only), [failed].
Code: `code_A/` (all runs at `nice -n 10`, at most 2 cores).

## 0. Results at a glance

| # | Statement | Tag | Novelty (§9) |
|---|---|---|---|
| T1 | $d\ge3$, $K$ any convex body, $M_K(u)=P_K(u)$ for all $u$ ⟹ $K$ is a ball | [proved] §2 | constant-value version KNOWN (Nazarov, via RYZ12); pointwise version with this proof NEW AS FAR AS WE CAN TELL (elementary) |
| T2 | $K$ has a mirror hyperplane and $M_K\equiv c_1$, $P_K\equiv c_2$ ⟹ $K$ ball. In particular **(Q) has no non-ball solutions among bodies of revolution (globally)**, any $d\ge3$ | [proved] §3 | NEW AS FAR AS WE CAN TELL (elementary) |
| P3 | Non-ball bodies of revolution of constant brightness exist ($d\ge3$) | [proved] §3 | KNOWN in substance (Minkowski-problem construction, Blaschke) |
| P4 | Profile formulas: $M_K,P_K$ of a body of revolution as 1-D transforms of the profile | [proved] §3 | KNOWN (NRZ13 §2 for sections) |
| P5 | Exact $P_K=\pi+Rf+\tfrac12R(f^2)-\tfrac12\int_{C_u}(\partial_\tau f)^2$ for $h_K=1+f$; defect $P_K-M_K=\tfrac12V_f+O(\varepsilon^3)$ | [proved] §4, [numerical] check | $M_K$ expansion KNOWN in substance (NRZ14); defect formula NEW AS FAR AS WE CAN TELL |
| T6 | Formal second order ⟺ $\varphi_{\rm even}$ const and $V_{\varphi_{\rm odd}}\equiv$ const; $V_\varphi\equiv0$ ⟺ $\varphi\in H_0\oplus H_1$ | [proved] §4 | NEW AS FAR AS WE CAN TELL |
| T7 | Polynomial rigidity: odd $\varphi$ with finite harmonic expansion, $V_\varphi\equiv$ const ⟹ $\varphi\in H_1$ (top degree: $\mathrm{proj}_{2L}V_\varphi=\beta_L\,\mathrm{proj}_{2L}(\varphi_L^2)$, $\beta_L>0$) | [proved] §5, [numerical] check | NEW AS FAR AS WE CAN TELL |
| T8 | Finite-dimensional local theorem: $h_K\in\bigoplus_{k\le L}H_k$, $\|h_K-1\|<\varepsilon_L$, $M_K,P_K$ const ⟹ ball | [proved] §6 | NEW AS FAR AS WE CAN TELL |
| F9 | Smooth families of solutions through the ball whose first non-zero (normalized) Taylor coefficient is a spherical polynomial are flat; real-analytic ones consist of balls | [proved] §8.1 (modulo routine $C^3$ remainder bound) | NEW AS FAR AS WE CAN TELL |
| I10 | Tensor Funk identity $\int_{C_u}T(u,u)=C[\operatorname{div}\operatorname{div}T+\operatorname{tr}T]$; closed form of $V_\varphi$ and equation (E) | [proved] §7, [numerical] check | NEW AS FAR AS WE CAN TELL in this application |
| L-V | **Lemma V**: odd $\varphi\in C^\infty(S^2)$, $V_\varphi\equiv$ const ⟹ $\varphi\in H_1$ — the smallest missing lemma | open; [numerical] §7 (no solution found up to degree 17–19) | — |
| C11 | Lemma V ⟹ local rigidity for bounded-frequency bodies; V-quant$_s$ ($\|V_\varphi-\bar V\|_{H^s}\ge\kappa\|\varphi\|^2_{L^2}$) ⟹ local rigidity in $C^m$-neighbourhoods of the ball | [conditional] §7, proof sketched | NEW AS FAR AS WE CAN TELL |
| N12 | $L^2$-coercivity fails numerically (high-frequency "compensator" near-solutions); $H^2$-weighted minimum stays ≈38–52 up to degree 17 | [numerical] §7 | — |

## 1. Setting and notation
$K\subset\mathbb R^d$ convex body; $A_K(u,t)=\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$, $M_K(u)=\max_tA_K(u,t)$, $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$.
The maximum exists: by the Brunn–Minkowski inequality $t\mapsto A_K(u,t)^{1/(d-1)}$ is concave on the closed support interval
$[-h_K(-u),h_K(u)]$, hence continuous inside and $\le$ its one-sided limits at the end points; the limit of sections is contained in the
end section, and volume is upper semicontinuous under Hausdorff convergence, so $A_K(u,\cdot)$ is continuous on the closed interval. Let
$T(u)\ne\emptyset$ be the set of maximizers. $F(v)=\{x\in K:\langle x,v\rangle=h_K(v)\}$ is the support set with outer normal $v$.

On $S^2$: $C_u=S^2\cap u^\perp$; for $\theta\in C_u$, $\tau$ denotes the unit tangent of $C_u$ and $u$ itself is the unit normal of $C_u$ inside
$S^2$; $\partial_uf(\theta)=\langle\nabla f(\theta),u\rangle$, $\partial_\tau f=\langle\nabla f,\tau\rangle$ ($\nabla$ = spherical gradient; for a
homogeneous extension $F$ of $f$ of any degree, $\partial_uf(\theta)=\langle\nabla_{\mathbb R^3}F(\theta),u\rangle$ because the radial part of
$\nabla F(\theta)$ is parallel to $\theta\perp u$). $Rf(u)=\int_{C_u}f$, $Cf(u)=\frac12\int_{S^2}|\langle u,v\rangle|f(v)dv$,
$Qf(u)=\int_{C_u}\partial_uf$. Multipliers on $H_k$ (Funk–Hecke; verified exactly in `code_A/multipliers.py`):
$R=2\pi P_k(0)$; $C=\pi\int_{-1}^1|t|P_k$; $\Delta+2=-(k-1)(k+2)$; **$R=C\circ(\Delta+2)$ on every $H_k$**; for odd $k$,
$Q=q_k=2\pi kP_{k-1}(0)$ (since $Qf(u)=-\int_{\{\langle v,u\rangle>0\}}\Delta f$ by the divergence theorem and
$\int_0^1P_k=P_{k-1}(0)/(k+1)$); for even $k$, $Q=0$.

## 2. Theorem 1: $M_K\equiv P_K$ pointwise forces a ball  [proved]

**Theorem 1.** Let $d\ge3$ and let $K\subset\mathbb R^d$ be a convex body with $M_K(u)=P_K(u)$ for every $u\in S^{d-1}$. Then $K$ is a
Euclidean ball. (No regularity, no constancy assumed.)

*Proof.* Step 1 (full shadows). Fix $u$ and $t\in T(u)$, $S=K\cap(u^\perp+tu)$. The orthogonal projection $S|u^\perp$ is a compact convex
subset of $K|u^\perp$ with $\mathrm{vol}_{d-1}(S|u^\perp)=\mathrm{vol}_{d-1}(S)=M_K(u)=P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$. If
$y\in K|u^\perp\setminus S|u^\perp$, a ball $B(y,r)$ misses the closed set $S|u^\perp$, and $B(y,r)\cap K|u^\perp$ has positive measure
($K|u^\perp$ is a convex body in $u^\perp$); contradiction. So $S|u^\perp=K|u^\perp$.

Step 2 (faces meet every maximal section). Let $v\perp u$, $t\in T(u)$, $S$ as above. For any set $A$ and $v\perp u$,
$h_{A|u^\perp}(v)=h_A(v)$. Hence $h_S(v)=h_{S|u^\perp}(v)=h_{K|u^\perp}(v)=h_K(v)$, and compactness of $S$ gives $x\in S$ with
$\langle x,v\rangle=h_K(v)$: $F(v)\cap(u^\perp+tu)\ne\emptyset$.

Step 3 (regular normals). Let $G=\{v\in S^{d-1}:F(v)=\{x(v)\}\text{ is a singleton}\}$. $F(v)$ is a singleton iff $h_K$ is differentiable at $v$
(Schneider, *Convex Bodies*, 2nd ed., Cor. 1.7.3), and then $x(v)=\nabla h_K(v)$. A convex function on $\mathbb R^d$ is differentiable a.e., and the
non-differentiability set of the 1-homogeneous $h_K$ is a cone, so $\sigma(S^{d-1}\setminus G)=0$.

Step 4. Let $v,w\in G$ be linearly independent and $u\in S^{d-1}\cap\{v,w\}^\perp$ (non-empty as $d\ge3$). For $t\in T(u)$, Step 2 gives
$\langle x(v),u\rangle=t=\langle x(w),u\rangle$. As $u$ ranges over the unit sphere of $\{v,w\}^\perp$:
$x(v)-x(w)\in\mathrm{span}\{v,w\}$.

Step 5 (algebra). Fix independent $v_1,v_2\in G$, write $x(v_1)-x(v_2)=\alpha v_1+\beta v_2$ and set $a=x(v_1)-\alpha v_1=x(v_2)+\beta v_2$. For
$v\in G'=G\setminus\mathrm{span}\{v_1,v_2\}$: $x(v)-x(v_1)=\lambda_1v+\mu_1v_1$, $x(v)-x(v_2)=\lambda_2v+\mu_2v_2$; subtracting,
$\alpha v_1+\beta v_2=(\lambda_2-\lambda_1)v+\mu_2v_2-\mu_1v_1$, and independence of $v,v_1,v_2$ gives $\lambda_1=\lambda_2$, $\mu_1=-\alpha$.
Thus $x(v)=a+\lambda_1v$ for all $v\in G'$, a set of full measure ($S^{d-1}\cap\mathrm{span}\{v_1,v_2\}$ is a great circle, null for $d\ge3$).

Step 6. $h'(y)=h_K(y)-\langle a,y\rangle$ is the support function of $K-a$; for $v\in G'$, $\nabla h'(v)=\lambda_1(v)v$, so the spherical gradient
of $h'|_{S^{d-1}}$ vanishes a.e. A Lipschitz function on a connected manifold with a.e. vanishing gradient is constant (in a chart it is absolutely
continuous with zero derivative on a.e. coordinate line, and continuous). Hence $h'\equiv r$ and $K=a+rB$. ∎

*Remarks.* (i) In $d=2$ Step 4 has no $u$, and indeed bodies of constant width satisfy $M_K\equiv P_K$. (ii) The same algebra proves the
infinitesimal version, Lemma 4.6 below. (iii) For $C^2_+$ bodies Theorem 1 also follows from Blaschke's theorem (all shadow boundaries planar ⟹
ellipsoid) plus the fact that the shadow-boundary plane must be $\perp u$; the proof above needs no regularity.

## 3. Mechanism (a): mirror hyperplanes and bodies of revolution

**Theorem 2.** Let $d\ge2$ and let $K$ be symmetric with respect to a hyperplane $\Pi=u_0^\perp+t_0u_0$. Then
$A_K(u_0,t_0)=M_K(u_0)=P_K(u_0)$. Consequently, if $d\ge3$, $M_K\equiv c_1$ and $P_K\equiv c_2$, then $c_1=c_2$ and $K$ is a ball. [proved]

*Proof.* Translate so that $t_0=0$, and let $\sigma x=x-2\langle x,u_0\rangle u_0$. For $x\in K$, $\sigma x\in K$, so the midpoint
$x-\langle x,u_0\rangle u_0=x|u_0^\perp$ lies in $K\cap u_0^\perp$. Hence $K|u_0^\perp\subseteq K\cap u_0^\perp\subseteq K|u_0^\perp$ and
$P_K(u_0)=A_K(u_0,0)\le M_K(u_0)\le P_K(u_0)$. If $M_K\equiv c_1$, $P_K\equiv c_2$, evaluating at $u_0$ gives $c_1=c_2$, so $M_K\equiv P_K$ and
Theorem 1 applies. ∎

**Corollary 2.1 (bodies of revolution, global).** A convex body of revolution in $\mathbb R^d$, $d\ge3$ (invariant under all rotations fixing an
axis $\ell$), with $M_K$ and $P_K$ constant is a ball: every hyperplane containing $\ell$ is a mirror hyperplane. [proved]
In particular the NRZ bodies of revolution with $M_K\equiv$ const (NRZ13 Thm 1, NRZ14) necessarily have non-constant $P_K$, and constant-brightness
bodies of revolution (P3) have non-constant $M_K$.

**Corollary 2.2 (symmetry of a counterexample).** If $K$ solves (Q) and is not a ball, its symmetry group (isometries of $\mathbb R^d$ preserving
$K$; they fix the centroid) contains no hyperplane reflection (Theorem 2) and no point reflection (Fact F1: central symmetry + constant $M_K$ ⟹ ball
by Brunn and Funk). In $\mathbb R^3$ it is therefore finite and either chiral ($C_n$, $D_n$, $T$, $O$, $I$) or a rotoreflection group $S_{4m}$
(the only finite improper point groups with neither mirror planes nor inversion); infinite closed groups contain $SO(2)$ about an axis, which
forces revolution symmetry and hence mirrors. [proved, given the classification of finite subgroups of $O(3)$]

**Proposition 2.3 (constant brightness alone does not force a ball among bodies of revolution).** Let $d\ge3$, $\gamma$ an odd continuous function
on $[-1,1]$ with $\sup|\gamma|<1$, $\gamma\not\equiv0$, $\int_{-1}^1\gamma(s)s(1-s^2)^{(d-3)/2}ds=0$, and $g(v)=\gamma(\langle v,e_1\rangle)$. There
is a convex body $K$, unique up to translation, with $S_K=(1+g)\sigma$; it has constant brightness, is not a ball, and (suitably translated) is a
body of revolution about $\mathbb Re_1$. Example: $d=3$, $g=\eta P_3(\langle v,e_1\rangle)$, $0<\eta<1$. [proved]

*Proof.* $\mu=(1+g)\sigma$ is a positive measure not concentrated on a great subsphere, and $\int v\,d\mu=\int vg\,d\sigma=0$ (the condition on
$\gamma$; components orthogonal to $e_1$ vanish by symmetry). Minkowski's existence and uniqueness theorem (Schneider, *Convex Bodies*, Thms 8.2.2
and 8.1.1) gives $K$, unique up to translation. $P_K(u)=\frac12\int|\langle u,v\rangle|d\mu(v)=\frac12\int|\langle u,v\rangle|d\sigma(v)
=\kappa_{d-1}$, because $|\langle u,\cdot\rangle|$ is even and $g$ odd. A ball of radius $r$ has $S=r^{d-1}\sigma\ne\mu$. For $\rho\in O(d)$ fixing
$e_1$, $S_{\rho K}=\rho_*\mu=\mu$, so $\rho K=K+\tau(\rho)$; translate $K$ so that its Steiner point is $0$; the Steiner point is equivariant under
rigid motions, so $0=s(\rho K)=s(K)+\tau(\rho)=\tau(\rho)$ and $\rho K=K$. For $g=\eta P_3$: $|P_3|\le1$ and $P_3\perp P_1$. ∎

**Proposition 2.4 (profile formulas, $d=3$).** Let $K=\{x:x_2^2+x_3^2\le f(x_1)^2,\ a\le x_1\le b\}$ with $f\ge0$ concave, $C^1$ inside.
(i) For $u(s)=(-s,1,0)/\sqrt{1+s^2}$ and the plane $\{x_2=sx_1+c\}=u(s)^\perp+\frac{c}{\sqrt{1+s^2}}u(s)$:
$$A_K\Big(u(s),\tfrac{c}{\sqrt{1+s^2}}\Big)=2\sqrt{1+s^2}\int_{I(s,c)}\sqrt{f(\xi)^2-(s\xi+c)^2}\,d\xi,\qquad I(s,c)=\{\xi:|s\xi+c|\le f(\xi)\},$$
$M_K(u(s))=\max_c$ of this, and an interior critical point satisfies $\int_{I}(s\xi+c)\,(f^2-(s\xi+c)^2)^{-1/2}d\xi=0$ (NRZ13, Lemmas 1–2 with $d=3$).
(ii) For $u=(\cos\alpha,\sin\alpha,0)$, with the surface parametrized by $(\xi,\omega)\mapsto(\xi,f\cos\omega,f\sin\omega)$, normal
$\nu=(-f',\cos\omega,\sin\omega)/\sqrt{1+f'^2}$, area element $f\sqrt{1+f'^2}\,d\xi d\omega$, Cauchy's formula $P_K(u)=\frac12\int|\langle u,\nu\rangle|dS$ gives
$$P_K(u)=\tfrac12\int_a^bf(\xi)\,k(f'(\xi),\alpha)\,d\xi+\tfrac{\pi}{2}|\cos\alpha|\,(f(a)^2+f(b)^2),\qquad k(p,\alpha)=\int_0^{2\pi}|\sin\alpha\cos\omega-p\cos\alpha|\,d\omega,$$
$k=4\sqrt{\sin^2\alpha-p^2\cos^2\alpha}+4p\cos\alpha\arcsin(p\cot\alpha)$ if $|p\cot\alpha|\le1$, $k=2\pi|p\cos\alpha|$ otherwise. Checks:
$\alpha=\frac\pi2$ gives $2\int f$ (the meridian region), $\alpha=0$ gives $\pi(\max f)^2$. Equivalently $P_K$ is the linear transform
$P_K(\alpha)=\frac12\int_0^\pi s(\vartheta)\,\mathcal K(\alpha,\vartheta)\sin\vartheta\,d\vartheta$ of the curvature function
$s=(h+h'')(h+h'\cot\vartheta)$, $\mathcal K(\alpha,\vartheta)=\int_0^{2\pi}|\cos\alpha\cos\vartheta+\sin\alpha\sin\vartheta\cos\omega|d\omega$. [proved; standard]

*Why mechanism (a) closes so quickly.* For $u=e_1$ (the axis direction) the sections $\{x_1=c\}$ are discs of radius $f(c)$ and the shadow is the
disc of radius $\max f$, so $M_K(e_1)=P_K(e_1)$ already from the profile formulas; Theorem 2 is the coordinate-free form (any mirror). No analysis of
the 1-D transforms is needed: within bodies of revolution (Q) is decided globally by T1 + T2.

## 4. Mechanism (b): second order at the ball ($d=3$)

Throughout, $h=h_K=1+f$, $f\in C^3(S^2)$, $\varepsilon:=\|f\|_{C^3}$ small; then $D^2h+hI>0$ and $K$ is a $C^2_+$ body. $O(\varepsilon^3)$ is
uniform in $u\in S^2$. (In §6 everything is finite-dimensional and real-analytic, so the remainders are rigorous there; in the general $C^3$
setting the remainder estimates are routine but are not needed for any [proved] claim except as stated.)

**Lemma 4.1 (exact projection formula).** $P_K(u)=\frac12\int_{C_u}(h^2-(\partial_\tau h)^2)=\pi+Rf(u)+\frac12R(f^2)(u)-\frac12\int_{C_u}(\partial_\tau f)^2.$
*Proof.* $K|u^\perp$ is the planar body in $u^\perp$ with support function $h|_{C_u}$, and a planar $C^2$ support function $p(\alpha)$ bounds area
$\frac12\int_0^{2\pi}p(p+p'')=\frac12\int(p^2-p'^2)$. ∎ (Equivalently $P_K=C[\det(D^2h+hI)]=\pi+Rf+C[\det(D^2f+fI)]$ using $R=C(\Delta+2)$;
comparing the two exact quadratic parts gives the identity $C[\det(D^2f+fI)]=\frac12R(f^2)-\frac12\int_{C_u}(\partial_\tau f)^2$.)

**Lemma 4.2 (radial function).** $\rho_K=h-\frac12|\nabla f|^2+O(\varepsilon^3)$.
*Proof.* The boundary point with normal $v$ is $X(v)=h(v)v+\nabla f(v)$, so $|X(v)|=h+\frac{|\nabla f|^2}{2h}+O(\varepsilon^4)$ and its direction is
$\omega(v)=v+\nabla f(v)/h+O(\varepsilon^2)$. Since $\rho(\omega(v))=|X(v)|$ and $\rho=h+O(\varepsilon^2)$ in $C^1$,
$\rho(v)=|X(v)|-\langle\nabla\rho(v),\omega(v)-v\rangle+O(\varepsilon^3)=h+\frac12|\nabla f|^2-|\nabla f|^2+O(\varepsilon^3)$. ∎
(Check: for $h=1+\langle a,v\rangle$ the exact $\rho=\langle a,\omega\rangle+\sqrt{1-|a|^2+\langle a,\omega\rangle^2}$ agrees to $O(|a|^4)$.)

**Lemma 4.3 (maximal sections).** $A_K(u,0)=\frac12\int_{C_u}\rho^2$, $\partial_tA_K(u,0)=\int_{C_u}\partial_u\rho$, $\partial_t^2A_K(u,t)=-2\pi+O(\varepsilon)$
for $|t|\le\frac12$; consequently, with $a_1=\partial_tA_K(u,0)=Qf(u)+O(\varepsilon^2)$,
$$M_K(u)=A_K(u,0)+\frac{a_1^2}{4\pi}+O(\varepsilon^3)=\pi+Rf+\tfrac12R(f^2-|\nabla f|^2)+\frac{(Qf)^2}{4\pi}+O(\varepsilon^3),\qquad
t^*(u)=\frac{Qf(u)}{2\pi}+O(\varepsilon^2).$$
*Proof.* In the plane $u^\perp+tu$ write the section in polar form around $tu$: $\{tu+s\theta:\theta\in C_u,0\le s\le R_t(\theta)\}$, area
$\frac12\int_{C_u}R_t^2$. The point $tu+s\theta$ has modulus $\sqrt{s^2+t^2}$ and direction $\theta+\frac tsu+O(t^2)$; on $\partial K$,
$s=\rho(\theta)+\frac t{\rho}\partial_u\rho(\theta)+O(t^2)$, so $\partial_tR_t|_0=\partial_u\rho/\rho$ and $\partial_tA_K(u,0)=\int\partial_u\rho$.
For the ball $A(u,t)=\pi(1-t^2)$; $C^2$-closeness gives $\partial_t^2A=-2\pi+O(\varepsilon)$ on $|t|\le\frac12$, while $A_K(u,t)\le\pi((1+\varepsilon)^2-\frac14)
<A_K(u,0)$ for $|t|\ge\frac12$. So the maximizer is the unique critical point $t^*$ in $(-\frac12,\frac12)$, $a_1-2\pi t^*+O(\varepsilon t^*)=0$,
$t^*=a_1/2\pi+O(\varepsilon^2)$, and $A(u,t^*)-A(u,0)=a_1t^*-\pi t^{*2}+O(\varepsilon^3)=a_1^2/4\pi+O(\varepsilon^3)$. Finally insert Lemma 4.2. ∎

**Proposition 4.4 (second-order defect).**
$$P_K(u)-M_K(u)=\tfrac12V_f(u)+O(\varepsilon^3),\qquad V_f(u):=\int_{C_u}(\partial_uf)^2-\frac1{2\pi}\Big(\int_{C_u}\partial_uf\Big)^2=\int_{C_u}(\partial_uf-m_u)^2,$$
$m_u=Qf(u)/2\pi$ the mean of $\partial_uf$ over $C_u$. [proved]
*Proof.* Subtract Lemma 4.3 from Lemma 4.1 and use $|\nabla f|^2=(\partial_\tau f)^2+(\partial_uf)^2$ on $C_u$. ∎
Geometric meaning: at first order the shadow boundary of $K$ in direction $u$ is the curve $\theta\mapsto\theta+\varepsilon\partial_uf(\theta)u$
($\theta\in C_u$) over the unit circle; the best section parallel to $u^\perp$ sits at the mean height $\varepsilon m_u$, and a unit-curvature body loses
area $\frac12(\text{height difference})^2$ per unit length. Only the mean (not a tilt) can be subtracted because sections must be parallel to $u^\perp$.
[numerical] `code_A/defect_check.py` (output `defect_check.out`): for $f$ = (degree-3 odd) + (degree-5 odd) + (degree-2 even) harmonics, exact
geometric computation of $M_K$ (Newton for boundary points, Brent in $t$) at 5 random $u$ and $\varepsilon=0.04,\dots,0.005$:
$(P-M)/\varepsilon^2-\frac12V_f=O(\varepsilon)$ with converging ratio (e.g. $u_0$: $2.21,1.15,0.59,0.30\times10^{-2}$), and
$t^*/\varepsilon\to Qf(u)/2\pi$ (e.g. $0.6157$ vs $0.6171$ at $\varepsilon=0.005$).

**Theorem 4.5 (formal second-order system).** Let $f=\varepsilon\varphi+\varepsilon^2\psi+O(\varepsilon^3)$ in $C^3$ ($\varphi,\psi\in C^\infty$). Then
$M_K$ and $P_K$ are both constant up to $O(\varepsilon^3)$ iff
(i) $\varphi_{\rm even}\in H_0$; (ii) $R\psi_{\rm even}+\frac12R(\varphi^2)-\frac12\int_{C_u}(\partial_\tau\varphi)^2\in\mathbb R$ (always solvable for
$\psi_{\rm even}\in C^\infty_{\rm even}$, since the left $\varphi$-part is an even smooth function of $u$ — it depends only on $C_u=C_{-u}$ — and
$R:C^\infty_{\rm even}\to C^\infty_{\rm even}$ is bijective, its multipliers $2\pi P_k(0)$ decaying like $k^{-1/2}$); (iii) $V_{\varphi_{\rm odd}}\equiv$ const.
$\psi_{\rm odd}$ is unconstrained at this order. [proved]
*Proof.* Lemma 4.1: $P_K=\pi+\varepsilon R\varphi+\varepsilon^2[R\psi+\frac12R\varphi^2-\frac12\int(\partial_\tau\varphi)^2]+O(\varepsilon^3)$; $R$ kills odd
functions and is injective on even ones (Funk), so constancy at order $\varepsilon$ is (i) and at order $\varepsilon^2$ is (ii). By Prop. 4.4,
$M_K=P_K-\frac{\varepsilon^2}2V_\varphi+O(\varepsilon^3)$ and $V_\varphi=V_{\varphi_{\rm odd}}$ when $\varphi_{\rm even}$ is constant. ∎
So **the problem at second order is exactly the quadratic equation $V_\varphi\equiv c$ for odd $\varphi$** ($c=2\lim(c_2-c_1)/\varepsilon^2\ge0$).

**Lemma 4.6 ($V\equiv0$).** For $\varphi\in C^1(S^2)$: $V_\varphi\equiv0$ iff $\varphi\in H_0\oplus H_1$. [proved]
*Proof.* $V_\varphi(u)=0$ iff $\partial_u\varphi$ is constant on $C_u$. Put $x(v)=\varphi(v)v+\nabla\varphi(v)$; for $\theta\in C_u$,
$\langle x(\theta),u\rangle=\partial_u\varphi(\theta)$. For independent $v,w$ and $u\perp v,w$ this gives $x(v)-x(w)\in\mathrm{span}\{v,w\}$; Step 5 of
Theorem 1 gives $x(v)=a+\lambda(v)v$ for all $v$ off a great circle, hence (continuity) for all $v$; the tangential part reads
$\nabla(\varphi-\langle a,\cdot\rangle)=0$. ∎

**Corollary 4.7 (symmetric or localized first-order terms fail).** If $\varphi$ is odd and $\partial_{u_0}\varphi$ is constant on some $C_{u_0}$ — e.g.
$\varphi\circ\sigma=\varphi$ for the reflection $\sigma$ in $u_0^\perp$ (then $\partial_{u_0}\varphi=-\partial_{u_0}\varphi$ on $C_{u_0}$), in particular zonal
$\varphi$; or $C_{u_0}\cap\mathrm{supp}\nabla\varphi=\emptyset$ — then $V_\varphi\equiv c$ forces $c=0$ and $\varphi\in H_1$. [proved]

## 5. Polynomial rigidity at second order  [proved]

Let $B(\varphi,\chi)(u)=\int_{C_u}\partial_u\varphi\,\partial_u\chi-\frac1{2\pi}\int_{C_u}\partial_u\varphi\int_{C_u}\partial_u\chi$ (symmetric bilinear,
$V_\varphi=B(\varphi,\varphi)$; extend complex-bilinearly). Properties:
- (B1) Equivariance: $B(\varphi\circ g^{-1},\chi\circ g^{-1})=B(\varphi,\chi)\circ g^{-1}$ for $g\in SO(3)$ (great circles and normal derivatives are
  rotation invariant). Also $B(\ell,\cdot)\equiv0$ for $\ell\in H_1$: $\partial_u\langle a,\cdot\rangle=\langle a,u\rangle$ is constant on $C_u$.
- (B2) Degree bound: $\varphi\in H_k$, $\chi\in H_l$ ⟹ $B(\varphi,\chi)\in\bigoplus_{n\le k+l}H_n$. *Proof.* With $\Phi,X$ the harmonic homogeneous
  extensions, $\partial_u\varphi(\theta)\partial_u\chi(\theta)=\sum_{i,j}u_iu_j\,\partial_i\Phi(\theta)\partial_jX(\theta)$ for $\theta\in C_u$, and
  $\partial_i\Phi\,\partial_jX$ is a polynomial of degree $k+l-2$; its restriction to $S^2$ lies in $\bigoplus_{n\le k+l-2}H_n$, which $R$ preserves
  degree by degree; multiplying by the quadratic $u_iu_j$ raises the degree by at most 2. Similarly
  $\int_{C_u}\partial_u\varphi=\sum_iu_iR[\partial_i\Phi](u)$ has degree $\le k$. ∎
- (B3) Top component: for $\varphi\in H_k$, $\chi\in H_l$,
  $\mathrm{proj}_{k+l}B(\varphi,\chi)=\beta_{k,l}\,\mathrm{proj}_{k+l}(\varphi\chi)$, $\beta_{k,l}=2\pi kl\,[P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0)]$.
  *Proof.* Both sides are $SO(3)$-equivariant bilinear maps $H_k\times H_l\to H_{k+l}$ (complexified). $H_{k+l}$ occurs in $H_k\otimes H_l$ with
  multiplicity one (Clebsch–Gordan), so such maps form a 1-dimensional space; $(\varphi,\chi)\mapsto\mathrm{proj}_{k+l}(\varphi\chi)$ is non-zero since
  $w^kw^l=w^{k+l}\in H_{k+l}$ ($w=x_1+ix_2$). The constant is read off at $(w^k,w^l)$: $u\cdot\nabla w^k=k\,w^{k-1}w(u)$ and
  $\int_{C_u}w^m=2\pi P_m(0)w(u)^m$ (Funk–Hecke, $w^m\in H_m$) give
  $B(w^k,w^l)(u)=kl\,w(u)^2\,2\pi P_{k+l-2}(0)w(u)^{k+l-2}-\frac1{2\pi}(2\pi kP_{k-1}(0)w(u)^k)(2\pi lP_{l-1}(0)w(u)^l)=\beta_{k,l}w(u)^{k+l}$. ∎
- (B4) For $0\ne\varphi\in H_L$ (real or complex), $\mathrm{proj}_{2L}(\varphi^2)\ne0$. *Proof.* Fischer decomposition $\Phi^2=h_{2L}+|x|^2q$ with
  $h_{2L}$ harmonic, and $\mathrm{proj}_{2L}(\varphi^2)=h_{2L}|_{S^2}$. If $h_{2L}=0$ then $|x|^2\mid\Phi^2$; $x_1^2+x_2^2+x_3^2$ is irreducible in
  $\mathbb C[x_1,x_2,x_3]$, hence prime, so $|x|^2\mid\Phi$; but harmonic polynomials are Fischer-orthogonal to $|x|^2\mathcal P_{L-2}$, so $\Phi=0$. ∎
- (B5) $\beta_L:=\beta_{L,L}=2\pi L^2[P_{2L-2}(0)-P_{L-1}(0)^2]>0$ for odd $L\ge3$ ($\beta_1=0$). *Proof.* $L=2j+1$, $P_{2m}(0)=(-1)^m\binom{2m}m4^{-m}$:
  $\beta_L=2\pi L^2\,16^{-j}\big[\binom{4j}{2j}-\binom{2j}j^2\big]$ and $\binom{4j}{2j}=\sum_{i=0}^{2j}\binom{2j}i^2>\binom{2j}j^2$ for $j\ge1$
  (Vandermonde). ∎ Values: $\beta_3=\frac{9\pi}4$, $\beta_5=\frac{425\pi}{64}$, $\beta_7=\frac{6419\pi}{512}$; $\beta_L\sim2\sqrt\pi\,L^{3/2}$
  (`code_A/multipliers.py`, exact for odd $L\le61$).

**Theorem 5.1 (polynomial rigidity).** Let $\varphi$ be an odd function on $S^2$ with a finite spherical-harmonic expansion. If $V_\varphi$ is constant,
then $\varphi\in H_1$. More precisely, if $\varphi=\sum_{k\le L}\varphi_k$ (odd $k$) with $\varphi_L\ne0$, $L\ge3$, then
$\mathrm{proj}_{2L}V_\varphi=\beta_L\,\mathrm{proj}_{2L}(\varphi_L^2)\ne0$.
*Proof.* $V_\varphi=\sum_{k,l\le L}B(\varphi_k,\varphi_l)$; by (B2) only $(k,l)=(L,L)$ reaches degree $2L$; apply (B3), (B5), (B4). As $2L\ge6>0$,
$V_\varphi$ is not constant. (The $H_1$ part does not enter, by (B1).) ∎
[numerical] cross-check of (B3) for $L=3,5,7$ with random mixtures in `code_A/topdegree_check.py` (see §7).

**Consequence.** Combined with Theorem 4.5: *a smooth one-parameter family of solutions $K_\varepsilon$ of (Q) through the ball whose first-order
term $\varphi$ has a finite harmonic expansion has $\varphi\in H_0\oplus H_1$* (a homothety plus a translation at first order). After renormalizing,
the leading odd term of the family is at order $\ge2$ and the same applies to it if it is a spherical polynomial. In particular **no polynomial family
$h_\varepsilon=1+\sum_{j\le N}\varepsilon^j\varphi_j$ with $\varphi_j\in\bigoplus_{k\le L}H_k$ of non-ball solutions exists** (by induction on the order of
the first odd term not in $H_1$; also immediate from Theorem 6.1). [proved]

## 6. Finite-dimensional local theorem  [proved]

**Theorem 6.1.** For every $L\in\mathbb N$ there is $\varepsilon_L>0$ with the following property. Let $K\subset\mathbb R^3$ be a convex body whose support
function with respect to some origin satisfies $h_K-1\in\mathcal P_L:=\bigoplus_{k\le L}H_k$ and $\|h_K-1\|_{L^2(S^2)}<\varepsilon_L$. If $M_K$ and $P_K$
are constant, then $K$ is a ball.

*Proof.* All norms on $\mathcal P_L$ are equivalent; $\|\cdot\|$ is the $L^2$ norm and $C$ denotes constants depending only on $L$.
(1) *Normalization.* Write $h_K-1=f_0+f_1+g$, $f_0\in H_0$, $f_1=\langle a,\cdot\rangle$, $g\in\mathcal W:=\bigoplus_{2\le k\le L}H_k$. The body
$K'=(1+f_0)^{-1}(K-a)$ has $h_{K'}=1+(1+f_0)^{-1}g$, still has constant $M,P$, and is a ball iff $K$ is. So assume $h=1+f$, $f\in\mathcal W$,
$\|f\|\le2\varepsilon_L$. Split $f=f_e+f_o$ (even degrees $2..L$, odd degrees $3..L$).
(2) *Smoothness.* For $\|f\|\le\delta_0$ ($\delta_0=\delta_0(L)$), $D^2h+hI>0$, so $h$ is the support function of a $C^\infty$ body with positive curvature.
$(f,u)\mapsto P_{K_f}(u)$ is a polynomial (Lemma 4.1). $(f,u,t)\mapsto A_{K_f}(u,t)$ is $C^\infty$ on $\{\|f\|<\delta_0\}\times S^2\times(-\frac12,\frac12)$
(the boundary point in direction $\theta$ from $tu$ solves a non-degenerate equation, implicit function theorem), $\partial_t^2A\le-\pi$ there, and the
maximizer is the unique critical point in this range (Lemma 4.3); hence $(f,u)\mapsto M_{K_f}(u)$ is $C^\infty$, and its second-order Taylor polynomial
in $f$ at $0$ is the one computed in Lemma 4.3. Compactness of $S^2$ gives, uniformly in $u$,
$|P_{K_f}(u)-M_{K_f}(u)-\frac12V_f(u)|\le C\|f\|^3$ (Prop. 4.4).
(3) *Even part.* $P_K\equiv c_2$ and Lemma 4.1 give $Rf_e=\mathrm{proj}_{[2,L]}\big[-\frac12R(f^2)+\frac12\int_{C_u}(\partial_\tau f)^2\big]$; $R$ is
invertible on the even part of $\mathcal W$ (multipliers $2\pi P_k(0)\ne0$), so $\|f_e\|\le C_1\|f\|^2\le2C_1(\|f_e\|^2+\|f_o\|^2)$, whence
$\|f_e\|\le4C_1\|f_o\|^2$ once $\|f\|\le1/(4C_1)$.
(4) *Odd part.* $P_K-M_K\equiv c_2-c_1$, (2), and $V_f=V_{f_o}+2B(f_o,f_e)+V_{f_e}$ with $|B(f_o,f_e)|\le C\|f_o\|\|f_e\|$, $|V_{f_e}|\le C\|f_e\|^2$,
give $\sup_u|V_{f_o}(u)-2(c_2-c_1)|\le C_2\|f_o\|^3$, so $\mathrm{osc}\,V_{f_o}\le2C_2\|f_o\|^3$.
(5) *Compactness.* $\kappa_L:=\min\{\mathrm{osc}\,V_g:\ g\in\mathcal O_L,\ \|g\|=1\}$, $\mathcal O_L=\bigoplus_{3\le k\le L,\ k\text{ odd}}H_k$, is the minimum
of a continuous function on a compact sphere, positive by Theorem 5.1 ($\kappa_L:=+\infty$ if $\mathcal O_L=0$). By homogeneity
$\mathrm{osc}\,V_g\ge\kappa_L\|g\|^2$.
(6) Hence $\kappa_L\|f_o\|^2\le2C_2\|f_o\|^3$, so $f_o=0$ when $\|f_o\|<\kappa_L/(2C_2)$; then $f_e=0$ by (3), i.e. $K'$ is the unit ball. Choose
$\varepsilon_L$ accordingly. ∎

*What Theorem 6.1 does not say.* $\varepsilon_L$ is not uniform in $L$; the proof gives $\varepsilon_L\lesssim\kappa_L/C_2(L)$ and $\kappa_L\to0$ is expected
(near-solutions, §7). It does not cover bodies with infinitely many harmonics, nor non-smooth bodies; (Q-loc) remains open.

## 7. The missing lemma (Lemma V) and what is known about it

**Lemma V (open).** If $\varphi\in C^\infty(S^2)$ is odd and $V_\varphi$ is constant, then $\varphi\in H_1$.

Proved cases: finite harmonic expansions (Thm 5.1); $\varphi$ invariant under a reflection, or $\nabla\varphi=0$ on some great circle
(Cor. 4.7). Equivalent: $V_{\varphi'}$ constant for some odd $\varphi'\perp H_1$ ⟹ $\varphi'=0$ (by (B1) the $H_1$ part never matters).

**Lemma 7.1 (tensor Funk identity).** For every $C^2$ symmetric 2-tensor field $T$ on $S^2$ and $u\in S^2$,
$$\int_{C_u}T(u,u)\,ds=\frac12\int_{S^2}|\langle u,\theta\rangle|\,(\operatorname{div}\operatorname{div}T+\operatorname{tr}T)(\theta)\,d\theta=:C[\operatorname{div}\operatorname{div}T+\operatorname{tr}T](u).$$
Consequently, for $\varphi\in C^3$: $\int_{C_u}(\partial_u\varphi)^2=C\big[(\Delta\varphi)^2+\langle\nabla\varphi,\nabla\Delta\varphi\rangle+\tfrac12(\Delta+2)|\nabla\varphi|^2\big](u)$
and $Q\varphi(u)=-\frac12\int_{S^2}\mathrm{sgn}\langle u,\theta\rangle\,\Delta\varphi(\theta)\,d\theta$. [proved]
*Proof.* Let $\ell(\theta)=\langle u,\theta\rangle$. On $S^2$, $\nabla\ell=u-\ell\theta$, $\nabla^2\ell=-\ell g$, and $|\nabla\ell|=1$ on $C_u=\{\ell=0\}$, so
$\langle\delta(\ell),F\rangle=\int_{C_u}F\,ds$. In the sense of distributions $\nabla|\ell|=\mathrm{sgn}(\ell)\nabla\ell$ and
$\nabla^2|\ell|=2\delta(\ell)\,\nabla\ell\otimes\nabla\ell-|\ell|\,g$. Pair with $T$ and integrate by parts twice on the closed surface $S^2$:
$\int_{C_u}T(\nabla\ell,\nabla\ell)=\frac12\int\langle T,\nabla^2|\ell|+|\ell|g\rangle=\frac12\int|\ell|(\operatorname{div}\operatorname{div}T+\operatorname{tr}T)$, and $\nabla\ell=u$ on $C_u$.
For $T=\nabla\varphi\otimes\nabla\varphi$: $\operatorname{div}T=\Delta\varphi\nabla\varphi+\frac12\nabla|\nabla\varphi|^2$,
$\operatorname{div}\operatorname{div}T=(\Delta\varphi)^2+\langle\nabla\varphi,\nabla\Delta\varphi\rangle+\frac12\Delta|\nabla\varphi|^2$. Likewise $\nabla\,\mathrm{sgn}(\ell)=2\delta(\ell)\nabla\ell$
gives $Q\varphi(u)=\int_{C_u}\langle\nabla\varphi,\nabla\ell\rangle=\frac12\int\langle\nabla\varphi,\nabla\mathrm{sgn}\,\ell\rangle=-\frac12\int\mathrm{sgn}(\ell)\Delta\varphi$. ∎
(Our normalization $C=\frac12\int|\langle u,\cdot\rangle|$ is the one with $R=C(\Delta+2)$, $C1=\pi$.) [numerical] `code_A/vformula_check.py`: the identity
holds to relative error $\le6\times10^{-13}$ for random odd $\varphi$ of degrees $\le3,5,7$.

**Consequences.** (i) *Equation (E).* Since $C$ is injective on even functions with $C^{-1}:C^\infty_{\rm even}\to C^\infty_{\rm even}$, for odd smooth $\varphi$:
$$V_\varphi\equiv c\iff \tfrac12(\Delta+2)|\nabla\varphi|^2+(\Delta\varphi)^2+\langle\nabla\varphi,\nabla\Delta\varphi\rangle-\tfrac1{2\pi}C^{-1}\big[(Q\varphi)^2\big]\equiv c/\pi .$$
A local third-order quadratic expression plus one non-local term ($C^{-1}$ has order $5/2$; $Q$, multipliers $q_k\sim\pm2\sqrt{2\pi k}$, is a
Fourier-integral-type operator of order $\frac12$, the hemispherical transform of $-\Delta\varphi$). [proved]
(ii) *Mean.* $\int_{S^2}V_\varphi=\pi\sum_kk\,[(k+1)-2kP_{k-1}(0)^2]\,\|\varphi_k\|^2$ (from (i), $C1=\pi$, $C$ self-adjoint), positive on odd $k\ge3$. [proved]
(iii) *Linearization.* At a solution $\varphi_0$ the linearized operator $\eta\mapsto 2B(\varphi_0,\eta)$ has order 3; its local part has principal symbol
$-2i\langle\nabla\varphi_0(\theta),\xi\rangle|\xi|^2$ and the non-local part is of the same order. At a critical point of $\varphi_0$ (odd functions always
have them) the local symbol vanishes in all directions, so no elliptic theory or implicit-function argument is available. [heuristic]
(iv) *High-frequency near-solutions.* For a random $\varphi\in H_L$, $V_\varphi=\frac{L^2}4\|\varphi\|^2(1+O(L^{-1/2}))$ in $L^2$ (the top coefficient $\beta_L\sim2\sqrt\pi L^{3/2}$
and the oscillation of $\varphi^2$ suggest relative oscillation $\asymp L^{-1/2}$). More generally one expects "$\varphi_3$ + incoherent
high-frequency compensator" near-solutions: a high-frequency $\chi$ with $V_\chi\approx c-V_{\varphi_3}$ and small cross term $B(\varphi_3,\chi)$. Hence no
estimate $\|V_\varphi-\bar V_\varphi\|_{L^2}\ge\kappa\|\nabla\varphi\|^2$ should hold. [heuristic; supported by the $s=0$ numerics below]
(v) *Single degree.* For $\varphi\in H_L$, $\|\mathrm{proj}_{2L}V_\varphi\|=\beta_L\|\mathrm{proj}_{2L}\varphi^2\|\ge\beta_Lc_L\|\varphi\|^2$ with $c_L>0$ (compactness + (B4)).
An explicit $c_L^2=\binom{2L}{L}^2/(4\pi\binom{4L}{2L})\asymp L^{-1/2}$ comes from Bombieri's product inequality for binary forms via the
spin-$L$ (Majorana) model of $H_L$ [sketch, not re-audited; numerically consistent: Nelder–Mead minima of
$\|\mathrm{proj}_{2L}\varphi^2\|/\|\varphi\|^2$ over $H_L$ are $0.2012\ge c_3=0.1856$ and $0.1856\ge c_5=0.1654$]; it gives $\|V_\varphi-\bar V\|\gtrsim L^{5/4}\|\varphi\|^2$ against $\bar V\asymp L^2\|\varphi\|^2$,
consistent with (iv).

**Numerical probe of Lemma V** [numerical]. `code_A/lemmaV_search.py` minimizes
$J_s(\varphi)=\sum_{n\ge2}(n(n+1))^s\|\mathrm{proj}_nV_\varphi\|^2/\|\nabla\varphi\|^4$ over odd $\varphi\in\bigoplus_{3\le k\le L}H_k$ (exact quadrature for the
degrees involved; L-BFGS, 6 random starts plus warm start from the previous $L$; results in `lemmaV_results_s{0,1,2}.txt`). A smooth non-trivial
solution of $V_\varphi\equiv c$ would force $\min J_s\to0$ as $L\to\infty$ for every $s$.

| $L$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
|---|---|---|---|---|---|---|---|---|---|
| $\min J_0$ | 5.36e-2 | 5.23e-2 | 3.09e-2 | 1.89e-2 | 1.32e-2 | 9.75e-3 | 7.81e-3 | – | – |
| $\min J_1$ | 1.569 | 1.474 | 1.422 | 1.141 | 1.083 | 1.053 | 0.937 | 0.891 | 0.867 |
| $\min J_2$ | 52.25 | 45.06 | 43.81 | 40.52 | 39.84 | 39.51 | 38.68 | 38.31 | – |
| degree-3 share of $\|\nabla\varphi\|^2$ at the $J_0$ / $J_1$ / $J_2$ minimizer | 1/1/1 | .90/.99/.99 | .66/.99/.99 | .43/.96/.99 | .43/.91/.99 | .47/.89/.99 | .45/.84/.98 | –/.83/.98 | –/.82/– |

Reading: $J_0\to0$ with minimizers keeping ≈45% of their energy in degree 3 and spreading the rest over all degrees — the compensator picture of
(iv); at these minimizers $V$ still has sup-norm oscillation $>1.1\times$ its mean, i.e. they are $L^2$- but not uniform near-solutions. $J_1$
decreases slowly (−5%, −3% per step at the end) and the data do not decide whether $\inf J_1>0$. $J_2$ decreases by only 1–2% per step for
$L\ge11$, with minimizers ≈98% degree 3 — consistent with $\inf J_2>0$ but not decisive. Nothing in the data indicates a smooth solution of
$V_\varphi\equiv c$ with $\varphi\notin H_1$. (L-BFGS finds local minima only; the values are upper bounds for the true minima.)

**Quantitative form.** *(V-quant$_s$)*: there is $\kappa>0$ with $\|V_\varphi-\bar V_\varphi\|_{H^s}\ge\kappa\|\varphi\|_{L^2}^2$ for all odd $\varphi\in C^\infty$,
$\varphi\perp H_1$. V-quant$_s$ ⟹ Lemma V; it is weaker for larger $s$; the $s=2$ data are consistent with it (with $\|\nabla\varphi\|^2\ge12\|\varphi\|^2$
on odd degrees $\ge3$), the $s=0$ data are not.

**Theorem 7.2 (conditional local theorems).** [conditional; proofs below are sketches: the tame remainder bounds (T) are standard in form but
not written out]
(a) Assume Lemma V for $C^3$ functions. For every $A$ there is $\varepsilon_A>0$: if $h_K=1+f$, $f\perp H_0\oplus H_1$, $\|f\|_{C^3}<\varepsilon_A$ and
$\|f\|_{C^{m}}\le A\|f\|_{C^3}$ ("bounded frequency"; $m$ a fixed integer, $m=8$ suffices for (T)), and $M_K,P_K$ are constant, then $K$ is a ball.
(b) Assume V-quant$_s$. There are $m=m(s)$ and $\varepsilon>0$ such that every convex body with $\|h_K-1\|_{C^m}<\varepsilon$ (some origin) and
$M_K,P_K$ constant is a ball. That is, V-quant$_s$ for one $s$ implies the local version (Q-loc) of the problem in $C^m$-neighbourhoods.
*Tame bounds (T).* For $\|f\|_{C^4}\le\delta_0$, $f\perp H_0\oplus H_1$, and every $r\ge0$ there are $a,b$ (depending on $r,s$) with
(T1) $\|f_e\|_{H^r}\le C\|f\|_{C^a}\|f\|_{H^{r+a}}$ when $P_K$ is constant (Lemma 4.1 is exact and $R^{-1}$ has order $\frac12$ on even functions);
(T2) $\|(P_K-M_K-\frac12V_f)-\mathrm{mean}\|_{H^s}\le C\|f\|^2_{C^b}\|f\|_{H^{s+b}}$ (the remainder of Lemma 4.3 is a smooth cubic-order function of $u$ and
of finitely many derivatives of $f$ along $C_u$); (T3) $\|B(f_o,f_e)\|_{H^s}+\|V_{f_e}\|_{H^s}\le C\|f\|_{C^b}\|f_e\|_{H^{s+b}}$.
*Sketch of (a).* As in Thm 6.1 with compactness of $\{\|\varphi\|_{C^m}\le A',\ \|\varphi\|_{C^3}=1\}$ in $C^3$ replacing finite dimensionality: if
$K_n$ were non-ball counterexamples, (T1) and bounded frequency give $\|f_{n,e}\|_{C^3}\lesssim\|f_n\|^2_{C^3}$, so $f_{n,o}\ne0$ and
$\varphi_n=f_{n,o}/\|f_{n,o}\|_{C^3}$ is bounded in $C^m$ with $\mathrm{osc}\,V_{\varphi_n}\to0$ by (T2)–(T3); a $C^3$-limit $\varphi$ is odd, $\perp H_1$,
$\|\varphi\|_{C^3}=1$ and $V_\varphi$ is constant, contradicting Lemma V.
*Sketch of (b).* Write $\|\cdot\|=\|\cdot\|_{L^2}$ and $\varepsilon\ge\|f\|_{H^M}$ ($M$ large, controlled by $C^m$). Interpolation
$\|f\|_{H^r}\le\|f\|^{1-r/M}\|f\|_{H^M}^{r/M}$ and Sobolev embedding turn (T1) into $\|f_e\|\le C\varepsilon^{\theta}\|f\|^{2-\theta}$ with $\theta<1$ once $M$ is
large, hence $\|f_e\|\le\frac12\|f\|$ and $\|f\|\le2\|f_o\|$ for small $\varepsilon$. Then V-quant$_s$, $V_f=V_{f_o}+2B(f_o,f_e)+V_{f_e}$, (T2), (T3) give
$\kappa\|f_o\|^2\le C\varepsilon^{\theta'}\|f\|^{3-\theta'}\le C'\varepsilon^{\theta'}\|f_o\|^{3-\theta'}$ with $\theta'<1$, so $f_o=0$ for small $\varepsilon$; then
$\|f_e\|\le C\varepsilon^\theta\|f_e\|^{2-\theta}$ forces $f_e=0$. ∎

## 8. What the second-order statements do and do not imply

1. *Families through the ball.* Let $K_\varepsilon$ be a family of solutions of (Q) with $h_{K_\varepsilon}$ smooth in $\varepsilon$ as a map into $C^3(S^2)$,
   $K_0=B^3$. Translating and scaling each $K_\varepsilon$ (smoothly in $\varepsilon$) we may assume $h_{K_\varepsilon}=1+f_\varepsilon$, $f_\varepsilon\perp H_0\oplus H_1$.
   If $f_\varepsilon\not\equiv0$ to infinite order, let $\varepsilon^j\varphi_j$ be its first non-zero Taylor term. Constancy of $P$ at order $\varepsilon^j$ gives
   $R(\varphi_j)_{\rm even}=$ const, so $(\varphi_j)_{\rm even}=0$; at order $\varepsilon^{2j}$, Prop. 4.4 and $\|f_{\varepsilon,e}\|=O(\varepsilon^{2j})$ give $V_{\varphi_j}\equiv$ const.
   Hence: **if $\varphi_j$ is a spherical polynomial, Theorem 5.1 gives $\varphi_j\in H_1$, i.e. $\varphi_j=0$ — a contradiction. So every such family whose
   first non-zero Taylor coefficient is a spherical polynomial is flat at $\varepsilon=0$, and every real-analytic such family consists of balls.**
   [proved, modulo the routine $C^3$ remainder bound of §4] With Lemma V the polynomial hypothesis can be dropped.
2. *Individual bodies.* Statements about jets of families say nothing directly about a single body near the ball: a non-ball solution need not
   lie on a smooth curve of solutions through the ball. For individual bodies we have Theorem 6.1 (finitely many harmonics, $\varepsilon_L$ depending
   on $L$) [proved] and Theorem 7.2 (bounded frequency, or full $C^m$-neighbourhoods) [conditional on Lemma V, resp. V-quant$_s$].
3. *Existence direction.* A smooth odd $\varphi\notin H_1$ with $V_\varphi\equiv c$ would give only a second-order formal solution. Continuing to higher
   orders requires solving, at each order, $2B(\varphi,\eta)=g$ modulo constants for the odd correction $\eta$ (the even corrections are always
   solvable since $R$ is bijective on $C^\infty_{\rm even}$); this linear operator has order 3 and is not elliptic (§7(iii)), so neither formal
   solvability nor convergence would follow. A failure of Lemma V would therefore not by itself produce a counterexample.
4. *Dimension.* Theorems 1, 2 and Corollaries 2.1–2.2 hold for all $d\ge3$. The second-order analysis (§4–§7) is written for $d=3$ only; the
   analogue in $d\ge4$ ($V_f(u)=\int_{S^{d-1}\cap u^\perp}(\partial_uf-m_u)^2$ weighted by the $(d-2)$-dimensional section geometry) was not checked.

## 9. Novelty check

Sources checked: NRZ13 (`data/src/P073`), ANRY23 (`data/pdf/P137.txt`, §6–7), NRZ14 (asymmetric bodies with constant maximal sections),
Ryabogin–Yaskin–Zvavitch 2012 survey (Question on $c_1=c_2$), Gardner, *Geometric Tomography* (2nd ed. 2006: Thm C.2.4, §3.3, Ch. 8 notes),
Howard (Adv. Math. 2006), Howard–Hug (Mathematika 2007); OpenAlex citing works of NRZ13 (8), ANRY23 (2), NRZ14 (13); arXiv abstracts of
the closest recent preprints (arXiv:2407.12310, arXiv:2608.29505). None of them states a result on (Q) beyond the facts listed in `NOTE.md` §3.
Neither NRZ13 nor ANRY23 mentions bodies of revolution or mirror symmetry in connection with Problem 1.

| Result | Verdict |
|---|---|
| T1 ($M_K\equiv P_K$ pointwise ⟹ ball) | Constant case $c_1=c_2$: KNOWN (Nazarov, via RYZ12). Pointwise version with this proof: NEW AS FAR AS WE CAN TELL (low novelty, elementary) |
| T2 / Cor. 2.1–2.2 (mirror hyperplane ⟹ ball; bodies of revolution; chirality of counterexamples) | NEW AS FAR AS WE CAN TELL (elementary; possibly known to experts, not stated in the sources) |
| P3 (non-ball constant-brightness bodies of revolution) | KNOWN in substance (Blaschke; Minkowski-problem construction, Gardner §3.3) |
| P4 (profile formulas) | KNOWN (NRZ13 §2, ANRY23 §6 for sections; projections elementary) |
| P5 (exact $P_K$ formula; $P_K-M_K=\frac12V_f+O(\varepsilon^3)$) | Second-order expansion of $M_K$ near the ball: KNOWN in substance (perturbative scheme of NRZ14). Defect formula and $V_f$: NEW AS FAR AS WE CAN TELL |
| T6 (second order ⟺ $V_{\varphi_{\rm odd}}\equiv$ const; $V\equiv0$ ⟺ $H_0\oplus H_1$) | NEW AS FAR AS WE CAN TELL |
| Lemma 7.1 (tensor Funk identity) | The scalar case $R=C(\Delta+2)$ is classical; the tensor form with $\operatorname{div}\operatorname{div}T+\operatorname{tr}T$ is probably known in integral geometry (we did not find it stated); NEW AS FAR AS WE CAN TELL in this application |
| T7 (polynomial rigidity, $\beta_L>0$) | NEW AS FAR AS WE CAN TELL |
| T8 (finite-dimensional local theorem) | NEW AS FAR AS WE CAN TELL |
| §8.1 (analytic families with polynomial leading term are trivial) | NEW AS FAR AS WE CAN TELL |
| Theorem 7.2 (conditional local theorems) | NEW AS FAR AS WE CAN TELL (conditional, sketch) |

## 10. Code index (`code_A/`)

| File | Content | Output |
|---|---|---|
| `multipliers.py` | exact sympy checks: $R=C(\Delta+2)$ ($k\le40$); hemispherical formula for $q_k$ (odd $k\le41$); $\beta_L$ exact, $>0$ for odd $3\le L\le61$; $\beta_{k,l}$ table and highest-weight check of (B3) for $k,l\le9$ | stdout |
| `defect_check.py` | geometric computation of $M_K$, $P_K$, $t^*$ for $h=1+\varepsilon f$; checks Prop. 4.4 and $t^*\approx\varepsilon Qf/2\pi$ | `defect_check.out` |
| `topdegree_check.py` | Thm 5.1 / (B2)–(B3) for random mixtures, $L=3,5,7$: no components above $2L$; top component $=\beta_L\mathrm{proj}_{2L}(\varphi_L^2)$ to $10^{-13}$ | `topdegree_check.out` |
| `vformula_check.py` | Lemma 7.1 for random odd $\varphi$, $L=3,5,7$ (relative error $\le6\times10^{-13}$) | `vformula_check.out` |
| `lemmaV_search.py`, `run_lemmaV.sh`, `run_lemmaV_s2.sh` | minimization of $J_s$ over odd $\varphi\in\bigoplus_{3\le k\le L}H_k$ | `lemmaV_results_s*.txt` |

All scripts run single-threaded under `nice -n 10`; total runtime of everything above is a few minutes.
