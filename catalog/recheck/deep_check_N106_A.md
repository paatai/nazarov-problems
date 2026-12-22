Curated by Paata Ivanisvili

# Deep check A (first independent check): N106, the symmetric Mahler conjecture

**Verdict: SOLVED (first of the two checks required by the status policy).** The manuscript contains a complete human-readable proof of $|K||K^\circ|\ge 4^n/n!$ for all $n$ and all origin-symmetric convex bodies. I re-derived every step; no gap was found. The machine-checked formalization was not used.
First version: Monday 21 December 2026, PT (start 22:01 PT). *Work in progress: numerical tests and the reception section are being extended.*

## 1. Citation
*The symmetric Mahler conjecture and its equality cases*, manuscript without named human authors, dated 22 September 2026, made public on 6 October 2026, 26 pages, TeX source public. One version only (the file of the first release and the current file are identical, md5 `3c90158ddc070a787ad1219f3c007bd4`). Not refereed, not on arXiv.
The proof of the theorem uses no other unrefereed manuscript: the companion manuscript on general convex bodies is cited for comparison only.

## 2. Match with the question
Theorem 1.1 (verbatim): "For every integer $n\ge1$ and every origin-symmetric convex body $K\subset\mathbb R^n$, $|K|\,|K^\circ|\ge\frac{4^n}{n!}$. Equality holds if and only if $K$ is a linear Hanner body." Convex body = compact, convex, non-empty interior; $K^\circ=\{y:\langle x,y\rangle\le1\ \forall x\in K\}$; linear Hanner body = invertible linear image of a Hanner polytope. This is the question of the sheet word by word ($\mathcal P(B^n_\infty)=4^n/n!$), and it adds the equality cases.

## 3. The proof, statement by statement
| statement | verdict | what was checked |
|---|---|---|
| Lemma 2.1 (polars, volumes of the two sums) | VALID | fibre of $A\oplus_1A'$ over $x$ is $(1-p_A(x))A'$; $k\int_0^1t^{k-1}(1-t)^l\,dt=k!\,l!/(k+l)!$ |
| Lemma 2.2 (Hanner bodies have $P=4^d/d!$) | VALID | $\frac{4^k}{k!}\frac{4^l}{l!}\binom{k+l}k^{-1}=\frac{4^{k+l}}{(k+l)!}$ |
| Lemma 3.1 (planar lens) | VALID | all formulas re-derived and confirmed with 30 digits, see Section 4 |
| Lemma 3.2 (endpoint scaling) | VALID | $\lambda(1-\eta)=\frac2\pi\int_0^\eta\log\cot\frac{\pi s}4ds$; the constant of the $O(\eta)$ term is $\frac2\pi(1+\log\frac4\pi)$ |
| **Lemma 4.1** (holomorphic mass) | VALID | every sign and constant of the Stokes argument; see Section 4 |
| **Lemma 5.1** ($S\ge1$) | VALID | hypotheses of Lemma 4.1 for $f_k$; Jacobians; the substitution $u=\rho^{1/k}e^{i\theta}$; upper Fatou lemma |
| Lemma 5.2 (extra equalities have probability zero) | VALID | $b_jB_I^{-1}$ has two non-zero entries; $\det(\gamma'(\theta_a),\gamma'(\theta_b))$ vanishes for at most two $\theta_b$; inverse image of a planar null set under a local diffeomorphism |
| **Proposition 6.1** ($S=\frac{d!}{4^d}\int_A\lvert\Sigma_X\rvert dX$) | VALID | $dt_I=\lvert\det B_I\rvert dX$; each sign pattern has measure $4^{-d}dt_I$; interiors of the simplices are disjoint; measurability |
| **Corollary 6.2** (all bodies) | VALID | $(1-\delta_j)Q\subset Q_j\subset Q$, polarity, volumes converge |
| Proposition 7.1 (optimal representation, equality case) | VALID | the inequality $D_j\to0$ gives points $(X_k,e_k)\to(X,e)$; compactness of $Y_k$, rows and weights |
| Proposition 8.1 (metric medians) | VALID | all identities for $A_\pm$, $c$, the two costs, separation |
| Lemma 8.2 (three balls) | VALID | $d_j+t\le r_j$ |
| Theorem 8.3 (Hansen–Lima, cited) | statement confirmed in the source | Acta Math. 146 (1981), Corollary 7.4 (refereed) |
| Proposition 8.4, Theorem 1.1 | VALID | polarity exchanges the two sums |

## 4. The proof in my own words
**Notation.** $A=\{X\in\mathbb R^d:|b_jX|\le1,\ j\le m\}$, the rows $b_j$ span and no two are parallel, $C=A^\circ=\operatorname{conv}\{\pm b_j\}$.

**Step 1 (lens).** $F(z)=\frac8{\pi^2}\sum_j\frac{(-1)^jz^{2j+1}}{(2j+1)^2}$, so $F'(z)=\frac8{\pi^2}\frac{\arctan z}z$. With $w=\arctan z$ one gets $1+zF''/F'=\frac{\sin2w}{2w}$, whose real part is positive because $|\operatorname{Re}w|<\pi/4$. So $F$ maps the disc conformally onto a convex domain $D$. On $z=e^{is}$, $|s|<\pi/2$, $\arctan z=\frac\pi4+\frac i2\operatorname{artanh}(\sin s)$, hence $\frac d{ds}F(e^{is})=-\frac4{\pi^2}\operatorname{artanh}(\sin s)+\frac{2i}\pi$: *the imaginary part of the boundary point is uniformly distributed on $[-1,1]$*. $\overline D=\{v+it:|t|\le1,|v|\le\lambda(t)\}$, $\lambda$ even, concave, $\lambda(\pm1)=0$.

**Step 2 (mass).** If $f:\mathcal U\subset\mathbb C^d\to\mathbb C^N$ is holomorphic, vanishes only at $0$, has a homogeneous leading part $H$ of degree $k$ with $H\ne0$ off the origin, and the sets $\{|f|^2\le s\}$, $s<1$, are compact, then $\int_{|f|<1}\sum_{|I|=d}|\det\partial f_I|^2\ge(\pi k)^d/d!$. Proof: with $\tau=|f|^2$, $s^{-d}\int_{\tau<s}(dd^c\tau)^d$ is the flux of $\gamma\wedge(d\gamma)^{d-1}$, $\gamma=d^c\log\tau$, through $\{\tau=s\}$. As $\log\tau$ is plurisubharmonic, the flux is at least the flux through small spheres, which tends to the flux for $\log|H|^2$. The latter equals the flux for $k\log|z|^2$, because $\log|H|^2-k\log|z|^2$ is invariant under $z\mapsto\zeta z$, $\zeta\in\mathbb C\setminus0$. That flux is $k^dd!\operatorname{vol}(B^{2d})=(\pi k)^d$.

**Step 3 ($k\to\infty$).** Let $g=F^{-1}$, $\Omega=\{z\in\mathbb C^d:b_jz\in D\ \forall j\}$, $f_k=(g(b_jz)^k)_{j\le m}$. Step 2 applies. For a set $I$ of $d$ independent rows substitute $u_i=g(b_iz)$ and then $u_i=\rho_i^{1/k}e^{i\theta_i}$; the integral of the minor $I$ is $k^d$ times the measure (for $\prod\rho_id\rho_id\theta_i$ on $\sum\rho_i^2<1$, total mass $\pi^d/d!$) of a set of $(\rho,\theta)$, which for $k\to\infty$ is asymptotically contained in $\{\theta:b_jZ_I(\theta)\in\overline D\ \forall j\}$, $Z_I(\theta)=B_I^{-1}(F(e^{i\theta_i}))_i$. Division by $k^d\pi^d/d!$ gives
$$S:=\sum_IP_I\ge1,\qquad P_I=\operatorname{Prob}\{b_jZ_I(\theta)\in\overline D\ \forall j\}.$$

**Step 4 (back to real volumes).** Write $Z_I=Y+iX$. By Step 1, $b_iX=t_i$ is uniform on $[-1,1]$ and $b_iY=\varepsilon_i\lambda(t_i)$ with independent signs. So $P_I=\frac{|\det B_I|}{4^d}\int_A\#\{\varepsilon:Y_{I,\varepsilon}(X)\in L_X\}\,dX$, $L_X=\{Y:|b_jY|\le\lambda(b_jX)\ \forall j\}$. For almost all $X$ the vectors $Y_{I,\varepsilon}(X)\in L_X$ are different vertices of the polytope $L_X$ and exactly the rows $\varepsilon_ib_i$, $i\in I$, are tight there. The simplices $T_{I,\varepsilon}=\operatorname{conv}(0,\varepsilon_ib_i:i\in I)$ lie in the normal cones of these vertices, so their interiors are disjoint, they have volume $|\det B_I|/d!$, and all of them lie in $C$. With $\Sigma_X=\bigcup T_{I,\varepsilon}\subset C$,
$$1\le S=\frac{d!}{4^d}\int_A|\Sigma_X|\,dX\le\frac{d!}{4^d}|A||C|.$$

**Step 5 (general $K$).** $K^\circ$ is a limit of symmetric polytopes from inside, $(1-\delta)K^\circ\subset Q_\delta\subset K^\circ$, and both volumes are continuous. This is the conjecture.

**Equality.** (Not part of the question.) If $P(K)=4^n/n!$, the same holds for $B=K\oplus_1[-1,1]$, $B^\circ=K^\circ\times[-1,1]$; so for polytopes $B_j\to B$ the uncovered volume $\int(|C_j|-|\Sigma_{j,X}|)dX$ tends to $0$. By compactness every direction $\xi$ has, for every $X\in\operatorname{int}B$, a representation by rows from $K^\circ\times\{\pm1\}$ that minimizes $\sum\alpha_i\lambda(c_i\cdot X)$. For $X\to(0,1)$, $\lambda(1-\delta c)/\lambda(1-\delta)\to c$; comparing two representations gives a metric median for every triple of points in the norm with unit ball $K^\circ$, hence the 3.2 intersection property, and the theorem of Hansen and Lima applies.

## 5. Gaps and repairs
None found so far.

## 6. Attacks
* $n=1$: $S=1$. Parallelepipeds: one basis, $S=1$, equality.
* Random symmetric polytopes, $d=2,3,4$, up to 9 pairs of facets: $S$ computed in two independent ways (sampling the angles; integrating $|\Sigma_X|$ over $A$): equal within the statistical error, $1\le S\le1.15$, never below $1$.
* Disc instead of lens in Step 3: here $\max\log|b_jz|$ is homogeneous and equality $S=1$ must hold; confirmed ($S=1.000\pm0.002$ in 16 random cases, $d\le4$). This is a sharp test of the constant in Steps 2 and 3.
* Non-symmetric bodies: a uniform boundary law on $[-\alpha,\beta]$ and $F(0)=0$ force $\alpha=\beta$ (mean value property), so the argument needs strips centred at a common point, i.e. central symmetry. For a triangle $T$ ($P=27/4<8$) it says something about $T\cap(-T)$ only. Nothing false follows.

## 7. Provenance and reception
Manuscript without named human authors; automated generation disclosed at the release. (To be completed.)

## 8. Proposed text for the sheet
(To be completed.)
