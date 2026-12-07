# Blind reconstruction (level 1) — sphere-skeletons, claims S1–S4

Status line (2026-12-07, 17:50 UTC): IN PROGRESS — §§0–2 written (setting, S2); S1 being written; S3, S4 next.
Inputs used: `blind_statements.md`, `NOTE.md` §§1–5 only, `paper/skeleton-topology/main.tex` [Iva3], general literature.
Not opened: `constructor_A.md`, `NOTE.md` §6, any audit file, `code_A/`. Level: **1** (statements only).
Own code: `code_blind/` (numerical evidence and exact sympy checks; single-threaded, tiny).

## 0. Verdicts (to be confirmed at the end)

| claim | verdict | one-line key idea |
|---|---|---|
| S1 | (pending) | |
| S2 | (pending) | |
| S3 | (pending) | |
| S4 | (pending) | |

## 1. Setting, notation, elementary formulae (my own derivations)

Points $a=(a_1,\dots,a_N)$, distinct, on $\widehat{\mathbb C}\cong S^2$ (unit sphere, stereographic chart, spherical metric
$ds=2|dz|/(1+|z|^2)$, area $dA=4\,dm/(1+|z|^2)^2$, total $4\pi$). Chordal distance $d(z,b)=2|z-b|/\sqrt{(1+|z|^2)(1+|b|^2)}$,
$d(z,\infty)=2/\sqrt{1+|z|^2}$. Put $V=V_a=\sum_i\log d(\cdot,a_i)$; it differs from $U_a$ of the statements by a constant
$C(a)$, so critical points, Hessians, flow lines and basins are the same. Hence $V$ is real-analytic on $S^2\setminus\{a_i\}$,
$V\to-\infty$ at each $a_i$, and $V_{\rho a}\circ\rho=V_a$ for every rotation $\rho$ (chordal distance is rotation invariant).

**(1.1) Chart formula.** If $\infty\notin a$, $V(z)=\log|p(z)|-\frac N2\log(1+|z|^2)+C$, $p=\prod(z-a_i)$. If $\infty=a_k$ the
same formula holds with $p=\prod_{i\ne k}(z-a_i)$ of degree $N-1$ (because $\log d(z,\infty)=\log2-\frac12\log(1+|z|^2)$).
In both cases, with $L=p'/p$,
$$\partial_zV=\tfrac12\Big(L-\frac{N\bar z}{1+|z|^2}\Big),\qquad \partial_z\partial_{\bar z}V=-\frac{N}{2(1+|z|^2)^2},\qquad
\partial_z^2V=\tfrac12\Big(L'+\frac{N\bar z^2}{(1+|z|^2)^2}\Big).$$
So $\Delta_{\rm flat}V=4\partial\bar\partial V=-2N/(1+|z|^2)^2$ and $\Delta_SV=\frac{(1+|z|^2)^2}{4}\Delta_{\rm flat}V=-N/2$ off the
$a_i$; in the sense of distributions $\Delta_SV=2\pi\sum_i\delta_{a_i}-\frac N2$.
The eigenvalues of the flat Hessian are $2(\partial\bar\partial V\pm|\partial^2V|)$ (write $u_{xx}+u_{yy}=4u_{z\bar z}$,
$u_{xx}-u_{yy}=4\,\mathrm{Re}\,u_{zz}$, $u_{xy}=-2\,\mathrm{Im}\,u_{zz}$). At a critical point the spherical Hessian is the flat one
(the metric is conformal and $dV=0$), with eigenvalues rescaled by a positive factor. Since $\partial\bar\partial V<0$:
a critical point is a nondegenerate maximum iff $|\partial^2V|<|\partial\bar\partial V|$, a nondegenerate saddle iff $>$,
degenerate iff $=$; there are no local minima off the $a_i$ (trace $<0$).

**(1.2) The point $\infty$ when $\infty\notin a$.** With $w=1/z$: $V=\sum_i\log|1-a_iw|-\frac N2\log(1+|w|^2)+C'$, so
$\partial_wV(0)=-\frac12\sum a_i$, $\partial_w^2V(0)=-\frac12\sum a_i^2$, $\partial_w\partial_{\bar w}V(0)=-\frac N2$. Thus $\infty$ is
critical iff $\sum a_i=0$, and then it is a nondegenerate max iff $|\sum a_i^2|<N$, a nondegenerate saddle iff $|\sum a_i^2|>N$.

**(1.3) Rotation symmetry.** If a rotation $\rho\ne{\rm id}$ maps the set $\{a_i\}$ onto itself and fixes $c\notin\{a_i\}$, then
$V\circ\rho=V$, so $\nabla_SV(c)$ is fixed by the rotation $d\rho_c\neq{\rm id}$ of $T_cS^2$, hence $c$ is critical; if $\rho$ has
order $k\ge3$, the symmetric matrix ${\rm Hess}_SV(c)$ commutes with a rotation by $2\pi/k\notin\{0,\pi\}$, so it is scalar, equal to
$\frac12\Delta_SV(c)\,I=-\frac N4 I$: $c$ is a **nondegenerate local maximum**. A reflection (mirror plane) preserving $\{a_i\}$
gives a mirror great circle $C$; $\nabla_SV$ is tangent to $C$ on $C$, so $C\setminus\{a_i\}$ is invariant, and critical points
of $V|_C$ are critical points of $V$.

**(1.4) A smooth model of the flow.** In $\mathbb R^3$, with $x_i\in S^2$ the points and $P_x=I-xx^{T}$, let
$$Y_a(x)=-P_x\sum_i (x-x_i)\prod_{j\ne i}|x-x_j|^2\qquad(x\in S^2).$$
This is a *polynomial* tangent vector field on $S^2$, depending polynomially on $a$. On $S^2\setminus\{x_j\}$,
$Y_a=-w\,\nabla_SV$ with $w=\prod_j|x-x_j|^2>0$ (because $V=\sum\log|x-x_i|$ and $\nabla_S=P_x\nabla$), so $Y_a$ and the descending
gradient field $X=-\nabla_SV$ have the same oriented trajectories off the $a_i$. At $x_k$: $Y_a(x_k)=0$ and
$DY_a(x_k)=-\prod_{j\ne k}|x_k-x_j|^2\,{\rm Id}$ (all other terms vanish to second order): a **hyperbolic sink**. At a critical point
$c$ of $V$: $DY_a(c)=-w(c){\rm Hess}_SV(c)$; so nondegenerate maxima are hyperbolic sources and nondegenerate saddles hyperbolic
saddles of $Y_a$. The zeros of $Y_a$ are exactly the $a_i$ and the critical points of $V$.
$\Psi=e^{2V}$ is smooth on $S^2$ and $\frac{d}{dt}\Psi=-2\Psi w|\nabla_SV|^2<0$ along non-constant orbits of $Y_a$ off the $a_i$
(strict Lyapunov function); in particular $Y_a$ has no closed orbits and its nonwandering set is its zero set.

Index sum (Poincaré–Hopf) when all zeros of $Y_a$ are isolated: $\sum{\rm ind}=\chi(S^2)=2$, sinks and sources have index $+1$,
hyperbolic saddles $-1$.

## 2. S2 (nondegeneracy) — proof

**Claim.** For Lebesgue-a.e. $a\in\mathbb C^N$ with distinct entries (hence for a.e. configuration of $N$ i.i.d. uniform points),
all critical points of $V_a$ on $S^2$ are nondegenerate.

*Proof.* Uniform points are a.s. finite and distinct, and the uniform law has density $\pi^{-1}(1+|z|^2)^{-2}$ in the chart, so it
suffices to prove the statement for Lebesgue-a.e. $a\in\mathbb C^N$.
Let $\Omega=\{(z,a)\in\mathbb C\times\mathbb C^N: a_i \text{ distinct},\ z\ne a_i\ \forall i\}$ and
$G(z,a)=2\partial_zV_a(z)=\sum_i\frac1{z-a_i}-\frac{N\bar z}{1+|z|^2}$, a real-analytic map $\Omega\to\mathbb C\cong\mathbb R^2$.
Its derivative in the $a_j$-direction is the complex-linear map $\alpha\mapsto\alpha/(z-a_j)^2$ (and $\partial G/\partial\bar a_j=0$),
which is onto $\mathbb C$. So $D G$ is onto at every point; $W=G^{-1}(0)$ is a real-analytic submanifold of dimension $2N$, and
$\pi:W\to\mathbb C^N$, $\pi(z,a)=a$, is smooth between manifolds of equal dimension. By Sard's theorem the critical values of $\pi$
form a null set. If $a$ is a regular value of $\pi$ and $G(z,a)=0$, then for every $\alpha\in\mathbb C^N$ there is $\zeta$ with
$D_zG\,\zeta+D_aG\,\alpha=0$; since $D_aG$ is onto, $D_zG$ (the real $2\times2$ Jacobian of $z\mapsto G(z,a)$) is onto, i.e.
invertible. Its determinant is $|\partial_zG|^2-|\partial_{\bar z}G|^2=4(|\partial^2V|^2-|\partial\bar\partial V|^2)$, so $z$ is a
nondegenerate critical point by (1.1). This covers all critical points in $\mathbb C$. The point $\infty$ is critical only if
$\sum a_i=0$ (1.2), a null set. $\square$

Remark. Nothing beyond Sard is needed; MS (absence of saddle connections) is *not* claimed in S2 and not proved here.
