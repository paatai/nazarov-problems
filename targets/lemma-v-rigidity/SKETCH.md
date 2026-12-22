Curated by Paata Ivanisvili

# SKETCH: Lemma V (N110, constant maximal sections and constant projections)

Taken by bc-80a7546c on 22 December 2026, 04:17 PT; this version 05:05 PT. Main problem: is every smooth odd $\varphi$ on $S^2$ with
$V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-\frac1{2\pi}(\int_{C_u}\partial_u\varphi)^2\equiv$ const linear? The parallel folders
(`central-section-perimeters-2`: N115; `centroid-circumcentre-2`: N121) do not work on this; `bonnesen-constant-2` ended with near-solutions.

## Ideas

1. **Opposite direction: non-linear solutions.** (a) $C^{1,\alpha}$ solutions by convex integration: the cross term of a new wave with the old function has
   size $\lambda^{-1/2}$, but the inverse Funk transform gives this back, so new waves must lie on the characteristic set $\{\partial_\nu\varphi=m_\nu\}$. Possible in low regularity,
   says nothing about smooth functions. (b) Smooth solutions: the linearized operator is of real principal type; smooth solutions start from both ends of the characteristics, so they are overdetermined.
2. **Riccati inequality.** Without the mean term the equation is local: $D[\varphi]:=\mathrm{div\,div}(\nabla\varphi\otimes\nabla\varphi)+|\nabla\varphi|^2=$ const, and with $X=\Delta\varphi$
   $$D[\varphi]=2\langle\nabla\varphi,\nabla X\rangle+\tfrac32X^2+|\nabla^2_0\varphi|^2+2|\nabla\varphi|^2 .$$
   At the maximum of $|X|$ this gives $\frac32\max X^2\le$ const $=$ mean of $|\nabla\varphi|^2\le\frac12$ mean of $X^2$: contradiction. So
   "$\int_{C_u}(\partial_u\varphi)^2$ constant" already forces $\varphi$ constant, and there is a lot of room (a factor 18 on odd functions orthogonal to linear ones).
   In the plane the same argument along the gradient flow gives a Liouville theorem.
3. **The mean term** adds $N=2\pi C^{-1}[m^2]$, $m(u)$ = mean of $\partial_u\varphi$ over $C_u$, a non-local term of the same order. Plan: replace the maximum by the multiplier $X^2$
   (integrated Riccati), where the derivative loss cancels, and prove $\int N X^2<\frac34\int X^4+\int(|\nabla_0^2\varphi|^2+2|\nabla\varphi|^2)X^2$.
4. **Real-analytic case**: singularities at the boundary of the maximal complex tube (generalizes the top-degree argument).

## State 05:45 PT

* Idea 3 fails: $\int(D[\varphi]-N-\text{mean})X^2$ is negative for a truncated $\varphi$ of degree 15 (a low part plus waves; the symbol of the first-order non-local operator in $N$
  does not cancel on triads of frequencies). Computation in /tmp, evidence only.
* Numerical minimum of $\|C^{-1}(V_\varphi-\bar V_\varphi)\|_{L^2}/\|\Delta\varphi\|_{L^2}^2$ over degrees $\le L\le25$: fits $a+b/L$ with $a>0$, minimizers are zonal. So Lemma V should be true, also for $\varphi\in H^2$.
* New for the local problem (no mean term): $D[\varphi]=\Delta|\nabla\varphi|^2+2\det\nabla^2\varphi$. At the maximum of $|\nabla\varphi|$ the determinant vanishes, so the constant is $\le0$. Two-line proof of rigidity.
* This is the second-order form of a companion question: sections (or chords) through a FIXED point constant, and projections constant. For chords in $\mathbb R^3$ this is Question 13
  (Gardner) of the survey of Ryabogin, Yaskin and Zvavitch, stated there directly after Bonnesen's question. Exact form for sections: with $\rho^{d-1}=1+y$, $y$ odd, the area vector of $K$ in
  direction $\theta$ is $(1+y)\theta-\nabla y/(d-1)$, linear in $y$. Now trying: ball characterization for both pairs, first near the ball, then globally.
