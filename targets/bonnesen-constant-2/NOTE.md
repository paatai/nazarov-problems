Curated by Paata Ivanisvili

# N110: constant maximal sections and constant projections. A near-solution at the natural scale, and where the attempts stop

Problem id: N110. Constructor A, 22 December 2026, 02:30–03:00 PT. Earlier work: `targets/bonnesen-constant-sections` (called [BCS] below).

**Status: OBSTRUCTION, with one proved proposition.** The question (is there a convex body in $\mathbb R^d$, $d\ge3$, not a ball, with $M_K\equiv c_1$, $P_K\equiv c_2$?) stays open. Proposition 1 shows that the two conditions can be satisfied with any prescribed accuracy *relative to the gap* $c_2-c_1$, by smooth convex bodies
arbitrarily close to the ball and in every dimension. So a positive answer cannot have a stability version, and "Lemma V" of [BCS] ($V_\varphi$ constant, $\varphi$ smooth and odd, implies $\varphi$ linear) cannot be proved by compactness or by any estimate $\inf_c\|V_\varphi-c\|\ge\gamma\|V_\varphi\|$. The mechanism that settled N109 does not settle
N110; section 3 says why.

Notation: $C_u=S^{d-1}\cap u^\perp$, $|C|$ its measure, and for $\varphi\in C^1(S^{d-1})$
$$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{|C|}\Big(\int_{C_u}\partial_u\varphi\Big)^2 .$$

## 1. Near-solutions [proved]

> **Proposition 1.** Let $d\ge3$, $\delta\in(0,1)$, and let $\mathcal W$ be a neighbourhood of $1$ in $C^\infty(S^{d-1})$. There is a convex body $K\subset\mathbb R^d$ with $h_K\in\mathcal W$ (so $\partial K$ is $C^\infty$ with positive curvature), not a ball, and there are constants $c_2$ and $g>0$ such that
> $$P_K(u)=c_2,\qquad(1-\delta)\,g\le c_2-M_K(u)\le(1+\delta)\,g\qquad\text{for all }u\in S^{d-1}.$$

*Proof. Step 1: an odd real-analytic $\varphi$ with $V_\varphi$ almost constant.* Let $\eta_1,\dots,\eta_J$ be the union of $J/d$ orthonormal bases of $\mathbb R^d$ in general position, so $\sum_j\eta_j\otimes\eta_j=\frac Jd\,\mathrm{Id}$, and the vectors of $\mathcal Z=\{2\eta_j\}\cup\{\eta_j\pm\eta_k:j<k\}$ are pairwise non-parallel. For $\lambda>0$ put
$$\varphi(\theta)=\frac1\lambda\sqrt{\frac dJ}\sum_{j=1}^J\sin(\lambda\langle\theta,\eta_j\rangle),\qquad\text{so}\quad\partial_u\varphi(\theta)=\sqrt{\frac dJ}\sum_j\langle\eta_j,u\rangle\cos(\lambda\langle\theta,\eta_j\rangle)\quad(\theta\perp u).$$
$\varphi$ is odd. Let $\mathbb E_u$ be the mean over $C_u$ and $j(r)=\mathbb E_u\cos(r\langle\theta,\omega\rangle)$ for a unit vector $\omega\perp u$; $|j|\le1$ and $|j(r)|\le c_d(1+r)^{-(d-2)/2}$. Expanding the square,
$$\mathbb E_u(\partial_u\varphi)^2=\frac d{2J}\sum_j\langle\eta_j,u\rangle^2+\mathcal R,\qquad|\mathcal R|\le\frac dJ\sum_{\zeta\in\mathcal Z}|j(\lambda|\zeta_u|)|,$$
where $\zeta_u$ is the projection of $\zeta$ to $u^\perp$. The first term is $\frac12$. As the vectors of $\mathcal Z$ are pairwise non-parallel, there is $\kappa>0$ (depending on the $\eta_j$) such that for every $u$ at most one $\zeta\in\mathcal Z$ has $|\zeta_u|<\kappa$. So $|\mathcal R|\le\frac dJ+\frac dJ\cdot J^2\cdot c_d(\lambda\kappa)^{-(d-2)/2}$. In the
same way (at most one $j$ has $|(\eta_j)_u|<\kappa/2$) $(\mathbb E_u\partial_u\varphi)^2\le\frac{2d}J+2dJ\,c_d^2(\lambda\kappa/2)^{-(d-2)}$. Choose first $J$ and then $\lambda$ large: $\big|V_\varphi(u)-\frac{|C|}2\big|\le\frac\delta4\cdot\frac{|C|}2$ for all $u$. Since $V_\varphi\not\equiv0$, $\varphi$ is not linear.

*Step 2: bodies.* Let $\omega=\Delta\varphi+(d-1)\varphi$, an odd smooth function orthogonal to linear functions. For small $\varepsilon>0$, $1+\varepsilon\omega>0$, and by the implicit function theorem in Hölder spaces ($\Delta+d-1$ is an isomorphism on the complement of linear functions; higher regularity is elliptic) there is a body $K_\varepsilon$ whose
surface area measure has the density $1+\varepsilon\omega$, with $h_{K_\varepsilon}=1+\varepsilon\varphi+O(\varepsilon^2)$ in every $C^k$, up to a translation. By Cauchy's formula $P_{K_\varepsilon}(u)=\frac12\int|\langle u,v\rangle|(1+\varepsilon\omega(v))dv$ does not depend on $u$ and $\varepsilon$.

*Step 3: $P-M=\frac{\varepsilon^2}2V_\varphi+O(\varepsilon^3)$ uniformly in $u$.* Let $h_K=1+f$ with $f$ small in $C^3$. In $u^\perp$ the projection has the support function $1+f(\theta)$, $\theta\in C_u$, and the section $K\cap(u^\perp+tu)$ (projected to $u^\perp$) has the support function
$\min_{|\alpha|<\pi/2}\big[\frac{h_K(\cos\alpha\,\theta+\sin\alpha\,u)}{\cos\alpha}-t\tan\alpha\big]=1+f(\theta)-\frac12(\partial_uf(\theta)-t)^2+O(\|f\|_{C^3}^3+|t|^3)$. Integrating the difference over $C_u$ (first variation of the volume at the unit ball of $u^\perp$) and minimizing over $t$, which gives $t=\mathbb E_u\partial_uf+O(\varepsilon^2)$, proves the claim (for $d=3$ this is in [BCS]).

So for small $\varepsilon$, with $g=\frac{\varepsilon^2}4|C|$, $|c_2-M_{K_\varepsilon}(u)-g|\le\delta g$. $K_\varepsilon$ is not a ball. ∎

`code_A/near_solutions.py` ($d=3$) illustrates Step 1: for $J=6,18,54,162$ and $\lambda=100,\dots,800$ the values of $V_\varphi/\pi$, also at the critical directions $\eta_j$, $\eta_j\pm\eta_k$, lie in $[0.05,1.86]$, $[0.68,1.42]$, $[0.82,1.26]$, $[0.87,1.14]$.

*Remark.* The bodies have constant brightness exactly. The numerical search of [BCS] (no solution of $V_\varphi=\mathrm{const}$ up to degree 19) is consistent with this: the degrees needed grow with $1/\delta$.

## 2. Why the near-solutions do not close up [heuristic]

Let $\varphi=\varphi_0+\lambda^{-1}F(\theta,\lambda\Psi(\theta))$ with $F$ periodic in the second variable. At $u=\nabla\Psi/|\nabla\Psi|$ the circle $C_u$ is tangent to the wave fronts, and the oscillating part of $V_\varphi$ is there, to leading order, $\lambda^{-(d-2)/2}$ times the oscillating part of $\big(\partial_u\varphi_0-m_u+|\nabla\Psi|\,\partial_sF\big)^2$. If it has to vanish,
$\partial_sF$ takes only two values: the profile is a zigzag, not a smooth function. This is the continuous version of the top-degree argument in [BCS] (the square of the top-degree part survives). Kinks could be smoothed at the scale $\varepsilon$ of the deviation from the ball, where the second-order model is not valid; but in the inner problem at that scale (two points $X,Y$ with
antipodal normals up to a lag) the condition for $M$ and the condition for $P$ give $G(X)=G(Y)$ and $X-Y=c-G(X)-G(Y)$ with $G$ the integrated density, which has no monotone transition between two different limits. So we see no layer that could replace a kink.

## 3. Why the method of N109 does not apply

* *Bodies of revolution* are excluded: at $u\perp e$ the mirror symmetry forces $M_K=P_K$ [BCS].
* *Linearization.* For a body near a near-solution, $g\mapsto DM_K[g]$ (restricted by $P$) is a difference of two Fourier integral operators that belong to the two ends of the maximal section. It is not elliptic: for every normal $\theta$ there is a direction $u\perp\theta$ with $\partial_u\varphi(\theta)=m_u$ (the difference is odd in $u$). For bodies of revolution this characteristic set is a finite set of latitudes, and N109 is solved
by making one of them a double zero with the right sign of the lower-order term ("$\nu>1$"), which gives surjectivity in the space of flat functions. In general the characteristic set is two-dimensional, waves travel along it, and surjectivity in smooth functions would need a sign condition for the lower-order term at all attractors and repellers of that flow, for a $\varphi$ that is at the
same time a near-solution. We do not know how to arrange this.
* *One-dimensional classes without mirrors.* The orbit spaces of $SO(3)$ on traceless symmetric $3\times3$ matrices ($\mathbb R^5$), and of the analogous groups in $\mathbb R^8,\mathbb R^{14},\mathbb R^{26}$, are intervals; the invariant bodies have no mirror hyperplanes and need not be centrally symmetric, so the mirror argument does not exclude them, and one gets one equation for one function of one variable. We looked at the
second-order equation $V_\varphi=\mathrm{const}$ there.
  - In $\mathbb R^8$ (traceless Hermitian $3\times3$ matrices, $K=\{X:\mathrm{spec}X\in D\}$, $D\subset\mathbb R^2$ convex with the symmetry $S_3$), the Harish-Chandra integral gives $\mathrm{vol}_7(K\cap\{\langle\cdot,u\rangle=t\})=\frac{\mathrm{const}}{\pi(u)}\int_{D\cap\{\langle u,Y\rangle<t\}}\pi(Y)(t-\langle u,Y\rangle)^2dY$, $\pi$ the product of the positive roots. So the equation is
an ordinary differential equation. With $\psi\in(0,\frac\pi6)$ the angle of $u$ from a wall, $p(\psi)=\varphi(\psi+\frac\pi2)$ and $\tau$ the (first-order) position of the maximal section: $p=\frac1{15}\tan3\psi\,(\tau''-8\tau)+\frac25\tau'$, and a second equation in which the highest derivative appears as $(p'+\tau)\,p'''$. Parity at $\psi=0$ leaves, up to scaling, two free parameters; at the
other end regularity needs three conditions ($\tau=0$ and the absence of two singular modes $p'\sim z^{-1/2},z^{-1}$, $z=\frac\pi6-\psi$), and every interior zero of $p'+\tau$ adds one more. So smooth solutions are not to be expected, and shooting showed none [numerical, not rigorous].
  - Truncated least squares in $\mathbb R^5$ and $\mathbb R^8$ (up to 10 or 11 odd harmonics) gives relative oscillation $6\cdot10^{-4}$ and $1.4\cdot10^{-4}$, decreasing only like a power of the number of harmonics, with spectra of functions with kinks or of single high harmonics [numerical].

## 4. Smallest missing step

Unchanged: Lemma V (or a counterexample to it). New information: it is a statement about exact solutions only; approximate solutions exist in every dimension (Proposition 1). A counterexample near the ball would need either (a) a smooth odd $\varphi$ with $V_\varphi=\mathrm{const}$ whose linearized operator $\psi\mapsto B(\varphi,\psi)$ is onto with estimates, or (b) bodies that are close to the ball
only in $C^1$, where the second-order model fails.

## 5. Literature

No new literature found (see section 10 of `targets/constant-sections-projections/constructor_A.md`). Proposition 1 is new as far as we can tell; its ingredients are standard.
