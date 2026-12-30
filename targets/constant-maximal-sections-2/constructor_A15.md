Curated by Paata Ivanisvili

# N110: $SU(4)$ acting on a subspace; bodies near the ball in $\mathbb R^{15}\oplus\mathbb R^k$

Problem id: N110. Constructor A, fifteenth file (short), Wednesday 30 December 2026, 7:05 AM PT. It continues `constructor_A14.md` ([A14]) and uses its notation and its results (2.2), (3.2), Lemma 53, Lemma 54, and `constructor_A13.md` ([A13]) for the corollary.

**Status: PARTIAL for N110.** The remark 3 in Section 5 of [A14], with the details.

## 0. Claims

$E\cong\mathbb R^{15}$ is the space of traceless Hermitian $4\times4$ matrices, $G=SU(4)$ acts on $E$ by conjugation, $\mathbb R^d=E\oplus F$ (orthogonal sum), $k=\dim F\ge1$, and $G$ acts trivially on $F$.

> **Theorem 55.** There is $\varepsilon=\varepsilon(d)>0$ such that every $G$-invariant convex body $K\subset\mathbb R^d$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ and with $P_K$ and $M_K$ constant is a ball.

> **Corollary 57.** Let $E\subset\mathbb R^d$ be a subspace, and let $G\subset O(E)$ be compact, connected, polar on $E$ and not trivial. Suppose that not all irreducible factors of $G$ are of one of the types $A_r$ ($r\ge3$), $D_{2j+1}$ ($j\ge2$), $E_6$, or that one factor has the type $A_3$ with multiplicity $2$. Then there is $\varepsilon>0$ such that the ball is the only convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ that is $G$-invariant ($G$ acting trivially on $E^\perp$) and has constant $P_K$ and $M_K$.

**Ledger.** Theorem 55 [proved, on the basis of the computer-assisted Lemma 54 of [A14]]. Corollary 57 [proved].

## 1. A bound for one slice

For a $G$-invariant convex body $L\subset E$ with non-empty interior the origin is an interior point (the centroid of $L$ is fixed by $G$, so it is $0$). Let $\rho$ be its radial function on $S=S^{14}$, $R=\max\rho$, $\theta_L(u)=\partial_tA_L(u,0)$, and let $\theta_1(L),\theta_B(L)$ be the coefficients of $\theta_L$ at $q$ as in [A14, Section 4]; by [A14, (3.2)]
$$\theta_1(L)=\tfrac{|S^{14}|}2\int_S\langle\nabla G_1,\rho^{12}\nabla\rho\rangle d\sigma,\qquad\theta_B(L)=\tfrac{|S^{14}|}2\int_S\langle\nabla G_B,\rho^{12}\nabla\rho\rangle d\sigma .\tag{1.1}$$

**Lemma 56.** *There is a constant $C$ such that for all these bodies $\theta_1(L)^2+\theta_B(L)^2\le C\,R^{12}\,(P_L-A_L)(q)$.*

*Proof.* Both sides are homogeneous of degree $26$ in $L$ ($P_L-A_L$ has degree $14$, $\theta_L$ has degree $13$). So let $R=1$. $L$ contains the convex hull of an orbit $Gx$, $|x|=1$; by irreducibility this hull contains a ball $c_0B$, and $c_0>0$ can be chosen independently of $x$ (compactness). So $c_0\le\rho\le1$, and $|\nabla\rho|\le C$ by convexity. By (1.1) and Lemma 54 (b) of [A14] $\theta_1^2+\theta_B^2\le C\int_S|\nabla\rho|^2$.
On the other hand, as in [A14, Section 4, *Lower bound of $g$*], $(P_L-A_L)(q)=\frac12\int_S\rho^{13}\big[f(\rho\theta'-\nabla\rho)-\langle\nabla f(\theta'),\rho\theta'-\nabla\rho\rangle\big]d\theta'$, where for almost all $\theta'$ in the open chamber the segment $z_s=\rho\theta'-s\nabla\rho$, $0\le s\le1$, is in the closed chamber. By Taylor's formula the bracket is $\int_0^1(1-s)\nabla^2f(z_s)(\nabla\rho,\nabla\rho)ds$.
$\nabla^2f(z)$ is homogeneous of degree $-1$ and annihilates $z$; so by Lemma 54 (a) $\nabla^2f(z_s)(\nabla\rho,\nabla\rho)\ge\frac{0.15}{|z_s|}|v_s|^2$, $v_s$ the component of $\nabla\rho$ orthogonal to $z_s$, and $|v_s|^2=|\nabla\rho|^2\frac{\rho^2}{\rho^2+s^2|\nabla\rho|^2}\ge c|\nabla\rho|^2$. So $(P_L-A_L)(q)\ge c\int_S|\nabla\rho|^2$. $\square$

## 2. Proof of Theorem 55

Let $K_i$ be $G$-invariant bodies with $P_{K_i},M_{K_i}$ constant, $g_i=c_2-c_1$, $K_i\to B$. We show $g_i=0$ for large $i$; then $P_{K_i}\equiv M_{K_i}$ and $K_i$ is a ball. We drop the index; $o(1)$ is for $i\to\infty$. For $y\in F$ let $K_y=\{x\in E:(x,y)\in K\}$, a $G$-invariant convex body in $E$. For almost all $y$ it is empty or has interior points. Only directions $u\in S(E)$ will be used. By Fubini's theorem, because the slices of the projection of $K$ along $u$ are the projections of the slices,
$$P_K(u)=\int_FP_{K_y}(u)dy,\qquad A_K(u,t)=\int_FA_{K_y}(u,t)dy\qquad(u\in S(E)).\tag{2.1}$$

*The relation.* By (2.1), Lemma 53 (a) of [A14] for the bodies $K_y$, and dominated convergence (the integrals $\int_S\chi_\varrho(P_{K_y}-A_{K_y})d\sigma$ are bounded by $C\mathcal H^{14}(\partial K_y)\le C'$), $\int_S\chi_\varrho(P_K-A_K)d\sigma\to0$ for $\varrho\to1$. On $S(E)$ $P_K$ is constant, and $A_K$ is a constant times the Funk transform on $S^{14}$ of the function $\int_F\rho_{K_y}^{14}dy$ on $S(E)$, which is Lipschitz (a rotation of $E$ by a small angle $\delta$ moves $\partial K$ by $O(\delta)$).
So $A_K|_{S(E)}\in H^{15/2}(S^{14})$, and as in [A14, (2.2), (4.1)], with $N=M_K-A_K$,
$$\tfrac{1425}2\,g=51N_{20}+57N_{02}-3N_{40}+3N_{22}-15N_{04},\qquad N(q)=0 .$$

*The Taylor polynomial of $N$.* For $u\in S(E)$ $A_K(u,t)$ is the Radon transform in $E$ of $h_K(x)=\operatorname{vol}_k\{y:(x,y)\in K\}$. The functions $1_K$ are bounded in $H^\alpha(\mathbb R^d)$, $\alpha<\frac12$, and converge to $1_B$; integration over $y$ (in a bounded set) is continuous from $H^\alpha(\mathbb R^d)$ to $H^\alpha(E)$. So, as in [A14, Section 4], $A_K(u,t)$ converges in $C^4$ of the slice near $(q,0)$ to $\kappa_{d-1}(1-t^2)^{(d-1)/2}$, and with
$\theta(u)=\partial_tA_K(u,0)$, $\lambda=|\partial_t^2A_K(q,0)|$ the same computation gives
$$\tfrac{1425}2\,g=\frac1{2\lambda}\,\theta_1\theta_B+o(1)\,\theta_1^2,\qquad\lambda=(1+o(1))\,|S^{13}|\int_{|y|<1}(1-|y|^2)^6dy .\tag{2.2}$$
(The second derivative at $t=0$ of $\kappa_{14}(R^2-t^2)^7$ is $-|S^{13}|R^{12}$, $|S^{13}|=14\kappa_{14}$; the ball $B$ has the slices of radius $R_y=(1-|y|^2)^{1/2}$.) By (2.1) $\theta_1=\int_F\theta_1(K_y)dy$, $\theta_B=\int_F\theta_B(K_y)dy$, and $g=(P_K-A_K)(q)=\int_Fg_y\,dy$, $g_y=(P_{K_y}-A_{K_y})(q)\ge0$.

*Large slices.* Let $0<\eta<1$. For $|y|\le1-\eta$ the slices $K_y$ converge to $R_yB$, uniformly in $y$, and $\sup|\nabla\rho_{K_y}|\to0$ uniformly. By [A14, Section 4] and homogeneity
$$g_y\ge\frac{0.15-o(1)}4|S^{14}|\,R_y^{12}\int_S|\nabla\rho_{K_y}|^2d\sigma,\qquad|\theta_1(K_y)|\le(1+o(1))\tfrac{|S^{14}|}2\sqrt{2.9}\;R_y^{12}\Big(\int_S|\nabla\rho_{K_y}|^2d\sigma\Big)^{1/2},$$
and the same for $\theta_B$ with $15000$ in place of $2.9$. So $|\theta_1(K_y)|\le(1+o(1))\sqrt{2.9}\,\big(\tfrac{|S^{14}|}{0.15}\big)^{1/2}R_y^6\,g_y^{1/2}$. With the Cauchy–Schwarz inequality in $y$, for the integrals $\theta_1',\theta_B'$ over $|y|\le1-\eta$,
$$|\theta_1'\theta_B'|\le(1+o(1))\,\sqrt{2.9\cdot15000}\;\frac{|S^{14}|}{0.15}\int_{|y|<1}R_y^{12}dy\;\,g .\tag{2.3}$$

*Small slices.* For $|y|>1-\eta$ the radius $\max\rho_{K_y}$ is at most $\delta=\delta(\eta)$ for large $i$, with $\delta(\eta)\to0$ for $\eta\to0$. By Lemma 56 and the Cauchy–Schwarz inequality the integrals $\theta_1'',\theta_B''$ over $|y|>1-\eta$ satisfy $|\theta_1''|^2+|\theta_B''|^2\le C\delta^{12}g$.

*Conclusion.* By (2.3) and the bounds for the single factors $|\theta_1|,|\theta_B|\le Cg^{1/2}$, so $\theta_1\theta_B\le|\theta_1'\theta_B'|+C\delta^6g$, and with (2.2)
$$\tfrac{1425}2\,g\le\Big(\frac{|S^{14}|}{|S^{13}|}\cdot\frac{\sqrt{2.9\cdot15000}}{2\cdot0.15}+C\delta^6+o(1)\Big)g\le(475+C\delta^6+o(1))\,g .$$
The number is the same as in [A14]. Choose $\eta$ such that $C\delta^6<100$. Then $g=0$ for large $i$. $\square$

## 3. Proof of Corollary 57

As in the proof of Corollary 50 in [A13], $K$ is invariant under every irreducible factor $G_j$, acting on $E_j$ and trivially on $E_j^\perp$. If some factor is not of the types in the list, $K$ is a ball by Corollary 50 (without closeness to the ball). Let one factor have the type $A_3$ with multiplicity $2$. By Dadok's theorem its orbits are those of the isotropy representation of an irreducible symmetric space of rank three with restricted root system $A_3$ and multiplicity $2$. This is the space $SU(4)\times SU(4)/SU(4)$ (or its dual), so the orbits are, up to an isometry of $E_j$, those of $SU(4)$ on the traceless Hermitian $4\times4$ matrices.
Theorem 55 (or Theorem 52 (b) of [A14], if $E_j=\mathbb R^d$) applies. $\square$

## 4. Steps that an auditor should attack

(1) (2.1) and the interchange of the $y$-integration with the Taylor coefficients at $q$ ($\int_F\|\theta_{K_y}\|_{H^{13/2}(S^{14})}dy<\infty$, because $\rho_{K_y}^{13}$ is bounded in $H^1(S^{14})$, by the argument of Lemma 56). (2) Lemma 56 for bodies that are not near a ball: the segment stays in the closed chamber, and the use of Lemma 54 (a) at all its points. (3) The classification used in Section 3.

## 5. Proposed sentence for the sheet

> The last statement (local uniqueness of the ball for $SU(4)$, $d=15$) holds also for bodies in $\mathbb R^{15}\oplus\mathbb R^k$ that are invariant under $SU(4)$ acting on the first summand.
