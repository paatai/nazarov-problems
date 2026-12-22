Curated by Paata Ivanisvili

# SKETCH: N110, constant maximal sections and constant projections, after `ball-chords-brightness`

Started 22 December 2026, 09:00 PT; this version 10:06 PT. Notation: $M_K$ maximal section function, $P_K$ projection function, $d$ the dimension, $C_u=S^{d-1}\cap u^\perp$, $V_\varphi(u)=\int_{C_u}(\partial_u\varphi-m_u)^2$.

## What the theorems of `ball-chords-brightness` give for N110, and what remains

* If $M_K\equiv c_1$, $P_K\equiv c_2$ and $K$ is not a ball, then no point is equichordal ($d=3$), and the central sections through a fixed point are never constant. Lemma V holds without the mean term $m_u$.
* Remaining: the mean term. For every $a$: $\int_{C_u}(\partial_u(\varphi-\langle a,\cdot\rangle))^2=V_\varphi(u)+2\pi(m_u-\langle a,u\rangle)^2$, so the inequality "$M_K\ge$ section through a fixed point" has the right direction, but equality holds only on a curve of directions.

## Ideas and how they ended

1. **Pointwise technique for Lemma V.** The mean term is a first-order non-local operator with the symbol $|\xi|m(\xi/|\xi|)$; the maximum principle needs a vector field. Dead for general $\varphi$.
2. **Mean values (integral geometry).** Dead: by Proposition 1 of `bonnesen-constant-2` there are bodies with $P_K\equiv c_2$ and $(1-\delta)g\le c_2-M_K\le(1+\delta)g$; every argument that is stable under small relative errors of $c_2-M_K$ would exclude them too.
3. **Implicit function theorem at the ball.** The kernel of the linearization consists of all odd harmonics of degree $\ge3$; the second-order condition is $V_\varphi=$ const, without polynomial solutions.
4. **Counterexample of finite smoothness.** The linearized operator has the principal symbol $|\xi|(\partial_\nu\varphi(\theta)-m_\nu)$. Zeros of it with a favourable subprincipal symbol are no obstruction in $C^k$. Tested in $\mathbb R^8$ (spectral bodies, one variable, an ordinary differential equation): favourable zeros exist in principle, but no solution [numerical].
5. **Alive: bodies of revolution on almost all directions.** At $u=\pm e$ and $u\perp e$ the mirror symmetry gives $M_K=P_K$. Is this the only obstruction? In $\mathbb R^4$ both conditions are local. With $p=\tan\phi$ ($\phi$ = angle of the normal with the axis) and
   $w=y^3$ ($y$ = distance from the axis), $P_K\equiv$ const is $w_1+w_2=2\sin^3\phi$ at equal $\phi$, and $M_K\equiv c_1$ on a range of directions is $p_1+p_2=2y/\sqrt{r_1^2-y^2}$ at equal $y$ (plus two scalar conditions). So solutions are invariant curves of a product of two involutions of the plane.
   Near the ball this map is close to the identity, and smooth invariant curves exist over every compact range. Expected theorem: for every $\delta>0$ there are smooth bodies of revolution near the ball with $P_K\equiv c_2$ everywhere and $M_K=c_1<c_2$ for all $u$ outside a set of measure $\delta$.

## State 10:20 PT

* Idea 5 is proved for hyperplanes in $\mathbb R^4$ and for 3-dimensional sections and projections in all $\mathbb R^d$, $d\ge4$: `constructor_A.md`, Theorems 1 and 3. The level curve $\mathcal C=0$ of the first integral is forced by one of the two scalar conditions.
* Next: hyperplanes in $\mathbb R^3$. There the condition on $M_K$ is an integral equation of order one half; the limiting problem has a regular solution [numerical]. If it works out, it goes into `constructor_A2.md`.
