Curated by Paata Ivanisvili

# SKETCH: Lemma V (N110), and the theorem that came out of it (constant chords or sections through a point, constant projections)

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
  (Gardner) of the survey of Ryabogin, Yaskin and Zvavitch, in the same section as Bonnesen's question (Question 10 there). Exact form for sections: with $\rho^{d-1}=1+y$, $y$ odd, the area vector of $K$ in
  direction $\theta$ is $(1+y)\theta-\nabla y/(d-1)$, linear in $y$. Now trying: ball characterization for both pairs, first near the ball, then globally.

## State 06:20 PT: a global theorem for the companion question

**Claim (to be written up).** Let $K\subset\mathbb R^3$ be a convex body with $o$ in its interior, all chords through $o$ of equal length, all projections of equal area. Then $K$ is a ball centred at $o$.
(Question 13 of the survey of Ryabogin, Yaskin, Zvavitch, asked by Gardner.) The same for central sections of equal area instead of chords.

Plan: $S_K+S_{-K}=2r^2\sigma$; $Q=\operatorname{ess\,sup}s_K/h_K^2$ ($s_K$ = product of the principal radii as a function of the normal). (A) $\Delta\log\rho\le2(1-Q^{-1/2})-(3Q^{-1/2}-1)|\nabla\log\rho|^2$;
isoperimetry on $S^2$ gives an upper bound $r^2-1\le D(Q)$ and $\rho\ge4^{-(1-Q^{-1/2})}$ for $Q\le9$. (B) At a normal where $Q$ is attained, the relation between the curvatures at the two ends of a chord gives a lower bound for
$r^2-1$, larger than $D(Q)$ for every $Q>1$. So $Q\le1$ and $K$ is a ball. Numerically the two bounds differ by a factor $\ge1.3$ for all $Q$.

## Final state 06:47 PT

* The claim above is proved, for chords and for central sections: `constructor_A.md`, Theorems 1 and 2; short claims in `MAIN_READY.txt`. For $Q\ge9$ the plan needed one more step, a lower bound for $\min\rho$ from the
  supersolution inequality for $\rho^{-\gamma}$, $\gamma=1-3Q^{-1/2}$ (Lemmas 7, 8). The final elementary inequality is checked by hand for chords (Table 1) and by interval arithmetic in both cases.
* Lemma V without the mean term, in all dimensions: Proposition 3.
* 07:10 PT: the method gives short exact estimates near a ball in all dimensions for sections of dimension $k>\frac{d-1}2$ through a point (Theorem 4); for hyperplane sections a mild lower bound for the inner ball is enough.
* Lemma V itself and N110 stay open; what was tried is in Section 9 of `constructor_A.md`.
