Curated by Paata Ivanisvili

# N110: log of the ideas of Constructor A (second attempt), with the failed ones

Problem id: N110. Started Tuesday 29 December 2026, 16:20 PT.

**Status: WORK IN PROGRESS.** (See the end of the file for the current ledger.)

Notation (as on the sheet): $C_u=S^2\cap u^\perp$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$,
$V_\varphi(u)=\int_{C_u}(\partial_u\varphi-m_u)^2$, $m_u$ the mean of $\partial_u\varphi$ over $C_u$. $H_k$: spherical harmonics of degree $k$.
Lemma V: $\varphi\in C^\infty(S^2)$ odd and $V_\varphi$ constant $\Rightarrow$ $\varphi\in H_1$.

## 0. Plan

Two routes. (1) Lemma V (proof or counterexample). (2) Global / non-smooth constructions in which every direction has at least two maximal sections, etc.

**Decision (18:35 PT).** The full question is not decided. Line chosen: *local rigidity in an infinite-dimensional class*. Notation: $Q_\rho=\{z\in\mathbb C^3:z\cdot z=1,|\operatorname{Im}z|<\sinh\rho\}$ (complex neighbourhood of $S^2$). Targets, proofs being written in Section 2:
- Theorem A: there is an absolute $\rho_0$ such that Lemma V holds for every odd $\varphi$ that is holomorphic on $Q_{\rho_0}$ (no bound assumed). Contains all polynomials and all entire functions.
- Theorem B: there are absolute $\rho_0,\varepsilon_0>0$ such that a convex body $K$ with constant $M_K,P_K$, $h_K=1+f$, $f$ holomorphic and $|f|\le\varepsilon_0$ on $Q_{\rho_0}$, is a ball. (The earlier theorem needed $f$ to be a spherical polynomial of degree $\le L$ and $\varepsilon=\varepsilon_L$.)
- Theorem C: for every $\rho>0$, Lemma V for real-analytic functions implies the same with $\rho$ in place of $\rho_0$ and $\varepsilon=\varepsilon(\rho)$; high frequencies are excluded without any hypothesis.
- Flexible side: smooth almost periodic solutions of the flat cell problem (Theorem S); non-smooth solutions of $V_\varphi=c$ (Theorem L).

Method for A--C: at the maximum of $|\varphi|$ on $\partial Q_t$ the restriction of $\varphi$ to the complex great circle through this point is a Gaussian $e^{-Ns^2/2}$, $N=d\log M/dt$ (Wiman--Valiron), and then $\int(\partial_u\varphi)^2\sim N^{3/2}M^2$ dominates $\frac1{2\pi}(\int\partial_u\varphi)^2\sim NM^2$, the constant, and the cubic
remainder of the exact equation; if $N$ is bounded, $\varphi$ is close to a polynomial of bounded degree.

## 1. Log of ideas (each with a tag)

Set-up used below. $x(\theta)=\varphi(\theta)\theta+\nabla\varphi(\theta)$ (even in $\theta$, because $\varphi$ is odd), $a(\theta,u)=\langle x(\theta),u\rangle-m_u$ for orthonormal $(\theta,u)$, $\tau=\theta\times u$.
On $SO(3)\ni(\theta,u,\tau)$ let $X,V,\mathcal H$ be the derivatives along rotations in the planes $(\theta,\tau)$, $(u,\tau)$, $(\theta,u)$. Then $a=\mathcal H\varphi-m$, $V\varphi=0$, $Xm=0$, and
$V_\varphi=c$ means: the average of $a^2$ over $X$-orbits is constant (the average of $a$ is $0$).

1. *Linear certificate* [fails: averaging]. A weight $w$ with $\int w=0$ and $\int wV_\varphi>0$ for all $\varphi$ does not exist: average over rotations.
2. *Maximum principle as in (A4)* [fails: transport term]. With $X=\Delta\varphi$, $D=2\langle\nabla\varphi,\nabla X\rangle+X^2+|\nabla^2\varphi|^2+2|\nabla\varphi|^2$, the equation is $D=c/\pi+2\pi C^{-1}(m^2)$. At a maximum of $|X|$ one has
$D\ge\frac32X^2$ and $c/\pi\le\frac1{12}\max X^2$ (a margin of a factor 18), but $C^{-1}(m^2)$ contains the term "low frequency of $m$ times high frequency of $m$", which acts on $X$ as a transport operator with the direction-dependent velocity $\nabla m(\xi/|\xi|)$; it does not vanish at the
maximum of $|X|$, and it is not bounded by $\max X^2$.
3. *Laminates* [heuristic]. For Lipschitz $\varphi$ the equation $V_\varphi=c$ is flexible (zigzag profiles: $a$ jumps from $b$ to $-b$ across a kink). So smoothness (at least $C^1$) must be used in a proof of Lemma V, and convex integration in $C^{1,\alpha}$ is not available, because the self-interaction of a
wave of profile $F$ is $(F')^2$, which has to be constant.
4. *Compactness for the real problem* [proved, easy; see 1.4]. For bodies of constant brightness the density $s$ of $S_K$ satisfies $s(v)+s(-v)=2$, so $0\le s\le2$: a weak-* compact set on which $K\mapsto M_K\in C(S^2)$ is continuous. So a counterexample exists iff there are bodies $K_N$ of constant brightness with
$\operatorname{proj}_nM_{K_N}=0$ for $2\le n\le N$ and a gap $c_2-\overline{M_{K_N}}\ge g_0>0$ independent of $N$. No regularity estimate is needed. (Not yet used.)
5. *Dynamics of the linearization* [heuristic]. $\psi\mapsto B(\varphi,\psi)$ is a Fourier integral operator of order $\frac12$ composed with a first order operator of real symbol $|\xi|a(\theta,\xi/|\xi|)$, i.e. $R\circ(\,(i|\xi|a)^w+\frac12(\varphi_{\tau\tau}-\varphi_{uu})\,)$. Its characteristic set is
$\Sigma=\{a=0\}\subset SO(3)$ with the characteristic foliation of the contact structure (Legendrian directions $X,V$, Reeb field $\mathcal H$). At an elliptic singular point of the foliation the threshold regularity is $s_*=\frac{t_2-t_1}{2t_2}$, $t_1=\varphi_{\tau\tau}+\partial_\theta m$, $t_2=\varphi_{uu}+\partial_\theta m$. At
points where $\nabla\varphi$ dominates (local maxima and minima of high-frequency waves) $s_*\in(0,\frac12)$. So in $C^\infty$ the linearized operator has, in general, an infinite-dimensional cokernel: smooth solutions of $V_\varphi=c$ are not to be expected, unless the foliation on $\Sigma$ has no such points (for example if
$\Sigma$ consists of tori with a nonsingular flow).
6. *Flat cell problem* [definition; to be tested]. A high-frequency pattern $\varphi=\varphi_0+\lambda^{-1}g(\lambda\,\cdot)$ of amplitude $O(1)$ in $C^1$ has to satisfy, in the limit $\lambda\to\infty$, the equation on $\mathbb R^2$: for every direction $u$ the averages of $(\partial_ug-m(u))^2$ over the lines orthogonal to $u$ do
not depend on the line; equivalently $\operatorname{div}\operatorname{div}(\nabla g\otimes\nabla g)=2T_mg$, $T_m$ the Fourier multiplier $i|\xi|^2\,|\xi|m(\xi/|\xi|)\cdot(-1)$, $m$ odd ($m(u)=\langle p,u\rangle$ gives $\langle p,\nabla\Delta g\rangle$). One-dimensional $g$: only zigzags. Question: are there smooth
doubly periodic solutions $(g,m)$? If yes, they could replace zigzags as building blocks for a smooth construction; if no, one gets compactness of the set of solutions of $V_\varphi=1$.
7. *Smooth cells seem to exist* [numerical, 17:05 PT]. `code_A/flat_cell.py`: least squares for odd $g$ on the square or hexagonal lattice with one free number $m(u)$ for each rational direction. The minimum of $\sum|\xi|^2E_\xi^2/(\text{mean}|\nabla g|^2)^2$ falls
from $2\cdot10^{-2}$ (frequencies $\le4$) to $3\cdot10^{-3}$ ($\le5$), $3\cdot10^{-6}$ ($\le6$), $2\cdot10^{-8}$ ($\le8$), and the spectrum of the minimizer decays exponentially. So the flat problem with free $m$ appears to have real-analytic solutions with $\nabla g$ of size one: the
obstruction "only zigzags" is an artefact of dimension one. The search of [BCS] on the sphere (degree $\le19$) may have stopped too early. Next: (a) prescribe a smooth function $m$; (b) search on the sphere with larger degree.
8. *Smooth $m$, and the sphere* [numerical, 17:20 PT]. With $m$ a trigonometric polynomial of degree 5, 9, 13, 17 the residual at $|\xi|\le8$ is $0.15$, $4\cdot10^{-3}$, $3\cdot10^{-3}$, $3\cdot10^{-4}$: smooth cells seem to need an $m$ with many zeros (many characteristic directions
at the same point). On the sphere (`code_A/sphere_lm.py`, classes $D_2,T$, degree $\le31$, weight $\sigma=1$) the minimum of the residual decreases only slowly ($11.3,8.8,8.0,6.9$ for degree $9,15,21,31$); no solution of moderate degree is visible.
9. *Small amplitude: $N$-wave system* [heuristic]. A wave pattern of small amplitude $\kappa$ on a background with $a_0(\theta,\cdot)$ lives in the zeros $u_1,\dots,u_N$ of $a_0(\theta,\cdot)$ ($N$ odd), with profiles $f_j$ and free detunings $a_j$:
$(f_j+a_j)^2+C_j[f]=\mathrm{const}$, $C_j$ the resonant interaction of the other waves (triads $k_i+k_l=k_j$). For one triad there is no continuous solution [proved: $C_j\le E_j$ in the equilateral case, so $(f+a)^2\ge a^2+E/2$ and the mean of $f$ cannot vanish]; with many triads per wave there are.
With slow variables one gets a stationary hyperbolic system $a_\psi\,\partial_{s_j}f_j+\partial_z(\frac12(f_j+a_j)^2+\frac12C_j)=0$ (Burgers terms and resonant triads), so waves cannot be switched off at will: they are transported along the leaves of $\Sigma$.
10. *Convex integration with smooth waves* [fails: the self-interaction $\frac12\kappa^2\cos(2n\Psi)$ of a wave has, after inversion of the Funk transform, the same size as the energy that the wave adds; there is no gain from stage to stage]. With zigzags the self-interaction is absent, but the
gradient jumps by $2|a|=O(1)$ in thin layers. So this method gives only Lipschitz solutions of $V_\varphi=c$.
11. *No polynomial certificate* [heuristic, strong]. For every smooth odd $\varphi_l$ and every phase-space distribution $\mu\ge0$ of high-frequency waves with $V_{\varphi_l}+R_2[E_\mu]=c$ there are smooth functions $\varphi_l+\psi_n$ with $V\to c$ uniformly. So an equivariant polynomial functional
that is positive on all $\varphi\notin H_1$ and vanishes for $V_\varphi=\mathrm{const}$ must be a function of $V_\varphi$ itself. So Lemma V cannot have a proof by one integral identity with a sign, as (A4) has.
12. *Zonal functions* [consequence of the earlier Part (iv)]. There are zonal odd $\varphi$, smooth except at the poles ($|\nabla\varphi|\sim\rho^{-1/2}$) and at the equator ($\partial_z\varphi\sim\log|z|$), with $V_\varphi(u)=c$ for all $u\ne\pm e$, $u\not\perp e$. The pole cannot be repaired by a smooth function: in the blow-up at
the pole $m=0$, and $\operatorname{div}\operatorname{div}(\nabla g\otimes\nabla g)=0$ on $\mathbb R^2$ with $\Delta g\to0$ at infinity has only affine solutions (maximum of $|\Delta g|$).
13. *Exact problem at frequencies $\gg1/\varepsilon$* [heuristic]. For a body $h=1+\varepsilon\varphi$ the linearization of $M_K$ on odd functions has the symbol $\sin(\varepsilon|\xi|a)$, so all levels $\{|\xi|a=\pi n/\varepsilon\}$ are characteristic; the relevant dynamics is the Reeb-type flow of $\alpha/a$ on
$\{a\ne0\}\subset SO(3)$. A counterexample near the ball needs a function $\varphi$ whose contact flow has only ends of high threshold regularity.
14. *Numerics with larger degree* [numerical, 18:10 PT; `code_A/sphere_lm.py`, `code_A/follow.py`]. $V$ normalized to mean $1$, $f_\sigma=\sum_{n\ge2}(n(n+1))^\sigma|V_n|^2$. The best minimizers found have $C_3$ symmetry. For $L=15,21,27,33,39$:
$f_0=1.9,1.0,0.64,0.45\cdot10^{-2}$ ($\sim L^{-1.9}$; the $L^2$ deviation of $V$ from its mean is $0.14,0.10,0.08,0.067\sim1/L$); $f_1=2.73,2.38,2.09,1.88,1.74$ ($\sim L^{-1/2}$, no saturation); $f_2=124.6,120.5,118.4,117.1$ (saturates). This is what one expects if
$V_\varphi=c$ has solutions of regularity $H^{3/2-}$ to $H^{7/4}$ (kinks, or singularities at the ends of leaves), and no solution of moderate complexity in $H^{5/2}$. In particular the inequality $\|V_\varphi-\overline{V_\varphi}\|_{H^1}\ge\kappa\|\nabla\varphi\|^2$ seems to be false, and the one with $H^2$ is consistent with the data.
16. *Entire functions* [proved, to be written in Section 2]. If $\varphi$ extends holomorphically to the complex sphere $Q=\{z\in\mathbb C^3:z\cdot z=1\}$ and $V_\varphi$ is constant, then $\varphi\in H_1$. Method: Wiman--Valiron asymptotics at the maximum of $|\varphi|$ on $\{|\operatorname{Im}z|=\sinh t\}$,
$t\to\infty$: $\int(\partial_u\varphi)^2\sim N^{3/2}M^2$ against $\frac1{2\pi}(\int\partial_u\varphi)^2\sim NM^2$. This contains the polynomial case and all restrictions of entire functions of $\mathbb C^3$ (for example of band-limited functions).
15. *Many coherent waves* [proof in Section 3 below]. For $n$ generic nearly collinear points $a_i$ and the wave vectors $a_i-a_j$ every wave is in $n-2$ triads, all with the same sign. Then the detuning is $n-2$ times the amplitude, the higher harmonics are of relative size $1/n$, and the cell problem of item 6 is
solved by a contraction: there are real-analytic almost periodic solutions $(g,m)$, $m$ bounded. So smooth high-frequency patterns are not excluded by local arguments.


17. *Analytic solutions with a finite radius* [heuristic, blow-up at the boundary of the tube]. Let $\varphi$ be a solution of $V_\varphi=c$ whose largest tube is $Q_\rho$, $\rho<\infty$. Rescale near a boundary point $z_0$ (normal direction $\delta$, complex tangential direction $\sqrt\delta$; the limit domain is a Siegel half-plane). If the oscillation of
$\partial_u\varphi$ at the scale $\delta$ is not $\ll\sqrt\delta+|a(z_0,u_0)|$, the limit equation is $\int(\tilde f+\tilde a)^2=\mathrm{const}$ over all translates of a parabola, so $(\tilde f+\tilde a)^2$ is constant and $\tilde f$ is constant (a holomorphic function cannot jump between two values: zigzags do not exist in the complex domain). So $\nabla\varphi$ should be Hölder
continuous of every order $<\frac12$ up to $\partial Q_\rho$, and $\varphi$ regular at all boundary points with $a=\partial_u\varphi-m\ne0$. At the points with $a=0$ singularities are transported along the complex leaves $\theta'=p\tau$, $u'=q\tau$ ($p=Va$, $q=Xa$), and such a leaf stays outside $Q_\rho$ only if $|A\pm iq/p|\le B$,
$A=\frac12(\coth\rho+\tanh\rho)$, $B=1/\sinh2\rho$. This does not give a contradiction.
18. *From here to the theorems.* Item 16 (entire functions) works with one good radius $t$ only; so an absolute radius of analyticity suffices (Theorem A), and for bodies the remainder of the exact equation is harmless because $M(t)\le\varepsilon e^{-cN}$ (Theorems B, C). See `constructor_A.md`.

## 19:05 PT — second file done
constructor_A2.md (all d>=3) finished and frozen; numerical check of its Lemma 7(c) for d=4 in code_A/check_lemma7_d4.py: remainder/eps^3 -> 0 for real and complex g (the remainder is O(eps^4) for odd f, by the symmetry K -> -K). [checked]

Scan of symmetry classes (sigma=2, spectral weight, V normalized to mean 1): none L=21: 120.50; C2 L=27: 121.67; C3 L=27: 118.39; C4: 123.22; C5: 123.22; C6, C7: 121.81; tetrahedral/D2/S4 larger (S4 / D2 around 1274). So the best smooth minimizers have C3 symmetry, value about 115-118, no sign of a decay in L for f_2. [numerical]

19. *New idea (19:20 PT): cohomogeneity one in other dimensions* [to be tested]. The question is open in every dimension $d\ge3$. A body that is invariant under a hyperplane reflection $u^\perp$ has $M_K(u)=P_K(u)$, which excludes bodies of revolution. But for the isoparametric foliations of $S^{d-1}$ with $g=3$ principal curvatures
($SO(3)$ on $\mathrm{Sym}_0(3,\mathbb R)=\mathbb R^5$, $SU(3)$ on $\mathbb R^8$, $Sp(3)$ on $\mathbb R^{14}$, $F_4$ on $\mathbb R^{26}$) the invariant bodies need not be symmetric about any hyperplane, and $-1$ acts on the orbit space $[0,\pi/3]$ as $t\mapsto\pi/3-t$. The problem $V_\varphi=c$ becomes a one-dimensional
quadratic integral equation for $\varphi(X)$, $X=\cos3t\in[-1,1]$, $\varphi$ odd. Index count: the symbol $a=\varphi'(\beta+\pi/6)-m(\beta)$ always vanishes at $\beta=\pi/6$ (there $u\sim-u$); a smooth solution is overdetermined by one condition; if one allows the homogeneous solution $|n|^p$ at the focal set
($d=5$: $p+1=m_1/(\kappa_2-m_1)$, $\kappa_2$ = second derivative of $\varphi$ at the focal set, $m_1$ = slope of the mean $m$ at $\beta=\pi/6$) the count is $0$, and isolated solutions may exist. For convex bodies $p\ge2$ is needed: $m_1/\kappa_2\in(3/4,1)$.
    Results for 19 (20:20 PT). `code_A/iso_build.py`: exact reduction for every multiplicity $m$ (also real $m$): $\int_{C_u}(\partial_u\varphi)^2=|S^{d-2}|\hat R(\Delta+n)^{-1}(\operatorname{div}\operatorname{div}T+\operatorname{tr}T)$, $T=\nabla\varphi\otimes\nabla\varphi$, in every dimension [proved: two scalar channels, checked against direct quadrature for $d=5$].
    The cubic $\varphi=X$ gives $V_\varphi=v_0+v_2G_2$ exactly, so the only defect on this branch is the coefficient $v_2$; $v_2/|\hat R_2|v_0=1.64,3.08,6.18,12.7$ for $m=1,2,4,8$, positive for all $m>0$ [numerical]. So no solution of the second-order equation near the cubic. All other minima found have low regularity, as for $d=3$.
    Corrected exponent of conormal singularities at an interior zero: $p(\kappa_2-m_1)=\frac12[(d-2)m_1-\varphi'H]$ ($H$ = mean curvature of the level set).
    *Next*: the exact (finite amplitude) problem for these families. The amplitude is a free parameter there, and the smooth problem is overdetermined by one condition only, so an isolated body far from the ball is possible if the defect changes sign before convexity is lost. To be computed for $d=5$.
