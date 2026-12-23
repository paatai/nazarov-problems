Curated by Paata Ivanisvili

# Shock profiles at every Mach number for the BGK model of the Boltzmann equation, and at every amplitude for finite velocity models (N183)

Constructor A. Started 02:44 PT, main result complete 04:00 PT, Tuesday 22 December 2026.

**Status: PROVED for the BGK equation (Theorem 1), audit and blind reconstruction pending; PARTIAL for the question of the sheet.** Theorem 1: the BGK model of the Boltzmann equation on $\mathbb R^d$, $d\ge1$, has a positive shock profile for every pair of states that satisfies the jump conditions and the Lax condition, i.e. at every Mach number larger than $1$. Theorems 2–4: a general theorem for finite systems (no continuation from weak shocks), and shock profiles of every amplitude for discrete velocity models with the BGK collision term, and with the Boltzmann collision term under an exact condition on boundary equilibria.
**Not claimed:** anything about the Boltzmann equation itself for strong shocks (Section 10 says what is missing); uniqueness, stability or monotonicity of the profiles; the BGK model with a collision frequency that depends on $v$.

---

## 1. Claims

*Notation.* $v=(\xi,v')\in\mathbb R\times\mathbb R^{d-1}$, $e_1=(1,0)$. For $f=f(v)\ge0$ with $0<\int f<\infty$ and finite energy let $\rho=\int f$, $\rho u=\int\xi f$, $d\rho T=\int|v-ue_1|^2f$, and
$$M[f](v)=\frac{\rho}{(2\pi T)^{d/2}}\,e^{-|v-ue_1|^2/2T}.$$
The stationary BGK equation in the frame of the shock is

(1) $\xi\,\partial_xf(x,v)=\nu(\rho,u,T)\,\big(M[f]-f\big),\qquad x\in\mathbb R,\ v\in\mathbb R^d,$

where $\nu:(0,\infty)\times\mathbb R\times(0,\infty)\to(0,\infty)$ is any continuous function of the local density, velocity and temperature. Let $\gamma=\frac{d+2}d$. The Mach number of a state $(\rho,u,T)$ is $|u|/\sqrt{\gamma T}$.

> **Theorem 1.** Let $\rho_-,u_-,T_->0$ and $u_-^2>\gamma T_-$ (Mach number larger than $1$, no other restriction). Let $(\rho_+,u_+,T_+)$ be the other solution of the jump conditions
> $$\rho_+u_+=\rho_-u_-,\quad\rho_+(u_+^2+T_+)=\rho_-(u_-^2+T_-),\quad u_+^2+(d+2)T_+=u_-^2+(d+2)T_-,$$
> and let $M_\pm$ be the Maxwellians with the parameters $(\rho_\pm,u_\pm,T_\pm)$. Then (1) has a solution $f>0$ on $\mathbb R\times\mathbb R^d$ with $f(x,\cdot)\to M_-$ as $x\to-\infty$ and $f(x,\cdot)\to M_+$ as $x\to+\infty$. More precisely:
> (a) $\sup_ve^{c|v|^2}|f(x,v)-M_\pm(v)|\to0$ as $x\to\pm\infty$ for some $c>0$; $f$ depends on $v'$ only through $|v'|$; $\ C^{-1}e^{-C|v|^2}\le f\le Ce^{-c|v|^2}$. If $\nu\equiv1$, then $f\in C^\infty(\mathbb R\times\mathbb R^d)$.
> (b) The entropy flux $\int\xi f\log f\,dv$ is nonincreasing in $x$ and not constant.
> (c) With $a=u_-+\frac{T_-}{u_-}$ the density, velocity and temperature satisfy for all $x$
> $$\rho(x)\ge\frac{\rho_-u_-}a,\qquad0<u(x)\le a,\qquad0<T(x)\le\frac{a^2}4 .$$

The same proof gives the theorem for the reduced equations of a gas with internal degrees of freedom (every real number $\delta\ge0$ in (4.1), $\gamma=\frac{3+\delta}{1+\delta}$).

> **Theorem 2 (finite systems).** Let $K$ be a finite set, $\xi_k\ne0$ real, not all positive, $\varphi_k\in\mathbb R^m$ spanning $\mathbb R^m$ ($k\in K$), $J=\sum_kg_k\varphi_k$ with some $g_k>0$. Assume that $\mathcal K=\{f\in[0,\infty)^K:\sum\xi_kf_k\varphi_k=J\}$ is bounded. Consider $\xi_kf_k'=\mathcal N_k(f)$ with $\mathcal N\in C^1$ near $\mathcal K$, $\sum_k\mathcal N_k\varphi_k=0$, $\mathcal N_k(f)>0$ if $f\in\mathcal K$, $f_k=0$, and assume that a $C^1$ function $h$ on $\{f\in\mathcal K:f>0\}$ is strictly decreasing along the flow except at rest points. If there are only finitely many rest points in $\mathcal K$, then every hyperbolic rest point is joined to another rest point by an orbit in $\{f\in\mathcal K:f>0\}$. So if there are exactly two and one of them is hyperbolic, there is a heteroclinic orbit between them.

*Finite velocity models.* $V=\{v_1,\dots,v_n\}\subset\mathbb R^d$, $\xi_i\neq0$ the first coordinate of $v_i$ (in the frame of the shock), both signs occur. $\varphi:V\to\mathbb R^m$ is a system of invariants: its components are linearly independent functions on $V$ whose span contains the functions $1$ and $\xi$. (Example: a basis of the span of $1,v,|v|^2$.) Maxwellians are $M=(e^{\alpha\cdot\varphi_i})_i$, $\alpha\in\mathbb R^m$; $M$ has the flux $J$ if $\sum\xi_iM_i\varphi_i=J$; it is nondegenerate if the matrix $\sum\xi_iM_i\varphi_i\otimes\varphi_i$ is invertible. $h(f)=\sum\xi_i(f_i\log f_i-f_i)$. $J$ is *admissible* if $J=\sum g_i\varphi_i$ with some $g_i>0$.

> **Theorem 3 (discrete velocities, BGK term).** Let $J$ be admissible and let exactly two Maxwellians $M_-,M_+$ have the flux $J$, one of them nondegenerate, $h(M_-)\ge h(M_+)$. Then $h(M_-)>h(M_+)$, and $\xi_if_i'=M_i[f]-f_i$, where $M[f]$ is the Maxwellian with $\sum M_i\varphi_i=\sum f_i\varphi_i$, has a solution $f>0$ on $\mathbb R$ with $f(\mp\infty)=M_\mp$. (More generally, if finitely many Maxwellians have the flux $J$, every nondegenerate one is joined to another one.) Velocities with $\xi_i=0$ may be added without any change.

> **Theorem 4 (discrete velocities, Boltzmann term).** Let $Q_i(f)=\sum_{j,k,l}\Gamma_{ij}^{kl}(f_kf_l-f_if_j)$ with $\Gamma_{ij}^{kl}=\Gamma_{ji}^{kl}=\Gamma_{kl}^{ij}\ge0$, such that the functions $\psi$ on $V$ with $\psi_i+\psi_j=\psi_k+\psi_l$ whenever $\Gamma^{kl}_{ij}>0$ are exactly the functions $\alpha\cdot\varphi$. Let $J,M_\pm$ be as in Theorem 3 and assume
> (E) there is no $f\in[0,\infty)^V$ with flux $J$, at least one zero component, $Q(f)=0$ and $h(M_+)\le h(f)\le h(M_-)$.
> Then $\xi_if_i'=Q_i(f)$ has a solution $f>0$ on $\mathbb R$ with $f(\mp\infty)=M_\mp$. If for every proper subset $A\subset V$ that is closed under collisions ($\Gamma_{ij}^{kl}>0$, $k,l\in A$ imply $i,j\in A$) the vectors $\varphi_i$, $i\in A$, do not span $\mathbb R^m$, then (E) holds for all $J$ outside finitely many hyperplanes.

There is no smallness assumption in Theorems 1–4.

## 2. Claim ledger and idea

| Claim | Tag |
|---|---|
| Theorem 2 (Section 3) | [proved] |
| Finite system with exact fluxes, block $G\le\delta\Theta F$ (Section 5) | [proved] |
| Bounds for $\rho,u,T$ uniform in the discretization (Section 6) | [proved] |
| Theorem 1 (Sections 7, 8) | [proved] |
| Theorems 3 and 4 (Section 9) | [proved] |
| Boltzmann equation for hard spheres at large Mach number | open; Section 10 lists the missing estimates |
| The bounds (c) of Theorem 1 at Mach numbers 3 and 8 ($d=3$) | consistent with a short time-stepping computation, `code_A/`; not used |

*Idea.* (i) Finite systems. For fixed fluxes the nonnegative states form a compact polytope $\mathcal K$. The flow enters through the facets $f_k=0$ with $\xi_k>0$ and leaves through those with $\xi_k<0$. There is a point $y$ of the flux leaf with $\xi_ky_k>0$ for all $k$; from $y$ one sees exactly the exit facets, so the exit set is a deformation retract of $\mathcal K$. Hence the set of the bounded orbits has a trivial index, and a hyperbolic rest point (index = sphere) cannot stay alone. (ii) BGK. The transverse temperature obeys a maximum principle: it is an average of $T$ along the backward free flight. Together with the exact formula $P/\rho-u^2$ for the longitudinal temperature this gives $T\le(P/2j)^2$, already for the discretized system, and makes the polytope compact. (iii) The flux of energy relative to the local mean velocity is at least $E-P^2/j>0$ at every $x$; fast particles cannot carry it, so the pressure $\rho T$ is bounded below. (iv) The density: at the maximum $R$ of $\rho$ most particles have a speed at least $cR^{-1/2}$, so $\rho\ge cR$ on an interval of length $cR^{-1/2}$; on it the entropy production per particle is $O(R^{-1/2})$ at some point; there the gas is close to a cold equilibrium, which cannot carry the energy flux. So $R$ is bounded. (v) These bounds do not depend on the discretization, and one passes to the limit.

---

## 3. Finite systems: every nondegenerate rest point is connected to another one

*Setting (F).* $K$ is a finite set, $\xi_k\in\mathbb R\setminus\{0\}$ and $\varphi_k\in\mathbb R^m$ ($k\in K$) are given, the $\varphi_k$ span $\mathbb R^m$, and at least one $\xi_k$ is negative. $J\in\mathbb R^m$ satisfies

(3.1) $J=\sum_kg_k\varphi_k$ for some $g\in(0,\infty)^K$.

$\Lambda=\{f\in\mathbb R^K:\sum_k\xi_kf_k\varphi_k=J\}$ is an affine space, $\mathcal K=\Lambda\cap[0,\infty)^K$, and $\mathcal K^\circ=\Lambda\cap(0,\infty)^K$. We assume that $\mathcal K$ is bounded. $\mathcal N=(\mathcal N_k)$ is a $C^1$ map from a neighbourhood of $\mathcal K$ in $\Lambda$ to $\mathbb R^K$ with

(3.2) $\sum_k\mathcal N_k(f)\varphi_k=0$, and $\mathcal N_k(f)>0$ for all $f\in\mathcal K$, $k\in K$ with $f_k=0$.

We consider the equation

(3.3) $\xi_kf_k'=\mathcal N_k(f)$, $k\in K$.

(Main example: $\mathcal N=\mathcal M(f)-f$ with $\mathcal M_k(f)>0$ on $\mathcal K$ and $\sum_k\mathcal M_k(f)\varphi_k=\sum_kf_k\varphi_k$.) By (3.2) the vector field $X_k(f)=\mathcal N_k(f)/\xi_k$ is tangent to $\Lambda$. Outside a small neighbourhood of $\mathcal K$ in $\Lambda$ we cut $X$ off, so that there is a global flow $\phi^t$ on $\Lambda$. An *orbit in $\mathcal K$* is a solution $f:\mathbb R\to\mathcal K$ of (3.3). Finally $h:\mathcal K^\circ\to\mathbb R$ is a $C^1$ function with $\nabla h\cdot X<0$ at every point of $\mathcal K^\circ$ that is not a rest point.

**Theorem 2.** *In the setting (F) let the set $\mathcal R$ of the rest points in $\mathcal K$ be finite. Let $M\in\mathcal R$ be hyperbolic (no eigenvalue of $DX(M)$ on the tangent space of $\Lambda$ is purely imaginary or zero). Then there is an orbit $f$ in $\mathcal K$ that is not constant, stays in $\mathcal K^\circ$, tends to $M$ at one end ($x\to-\infty$ or $x\to+\infty$) and to another rest point at the other end. In particular, if $\mathcal R=\{M_1,M_2\}$ and one of the two is hyperbolic, then $h(M_1)\ne h(M_2)$, and if $h(M_1)>h(M_2)$ there is an orbit in $\mathcal K$ with $f(-\infty)=M_1$, $f(+\infty)=M_2$.*

The proof occupies the rest of this section. $\mathcal R\subset\mathcal K^\circ$ by (3.2).

**3.1. Boundary of $\mathcal K$.** Let $z\in\mathcal K$ with $z_k=0$. Then $X_k(z)=\mathcal N_k(z)/\xi_k$ has the sign of $\xi_k$. Put
$$\mathcal K^-=\{z\in\mathcal K: z_k=0\text{ for some }k\text{ with }\xi_k<0\}.$$
So: (i) if $z\in\mathcal K^-$ then $\phi^t(z)\notin\mathcal K$ for small $t>0$; (ii) if $z\in\mathcal K\setminus\mathcal K^-$ then $\phi^t(z)\in\mathcal K^\circ$ for small $t>0$, and there are $t_1>0$ and a neighbourhood $O$ of $z$ with $\phi^{[0,t_1]}(O\cap\mathcal K)\subset\mathcal K$ (coordinates with $z_k=0$ have $\xi_k>0$ and increase, the other ones stay positive); (iii) if $z_k=0$ for some $k$ with $\xi_k>0$ then $\phi^{-t}(z)\notin\mathcal K$ for small $t>0$. By (i) and (iii) *every orbit in $\mathcal K$ stays in $\mathcal K^\circ$.*

**3.2. The exit set is a strong deformation retract of $\mathcal K$.** Put $y_k=g_k/\xi_k$ with $g$ from (3.1). Then $\sum\xi_ky_k\varphi_k=J$, so $y\in\Lambda$, and $y_k$ has the sign of $\xi_k$. For $z\in\mathcal K$ let
$$t(z)=\max_{\xi_k<0}\frac{|y_k|}{z_k+|y_k|}\in(0,1],\qquad r(z)=y+t(z)(z-y)\in\Lambda .$$
If $\xi_k>0$, then $r(z)_k=(1-t)y_k+tz_k\ge0$. If $\xi_k<0$, then $r(z)_k=t(z_k+|y_k|)-|y_k|\ge0$, with equality for the index where the maximum is attained. So $r(z)\in\mathcal K^-$. If $z\in\mathcal K^-$ then $t(z)=1$ and $r(z)=z$. The map $r$ is continuous and $\mathcal K$ is convex, hence $(z,s)\mapsto(1-s)z+sr(z)$ is a strong deformation retraction of $\mathcal K$ onto $\mathcal K^-$. (In words: from the point $y$ one sees exactly the facets through which the flow leaves $\mathcal K$.) In particular $\mathcal K^-\neq\emptyset$ if $\mathcal K\ne\emptyset$.

**3.3. The set of the points that never leave.** Let $Z=\{z\in\mathcal K:\phi^t(z)\in\mathcal K\ \forall t\ge0\}$ and $W=\mathcal K\setminus Z$. For $z\in W$ let $\tau(z)=\sup\{t\ge0:\phi^{[0,t]}(z)\subset\mathcal K\}<\infty$.

*$W$ is open in $\mathcal K$ and $\tau$ is continuous on $W$.* By (ii), $\phi^{\tau(z)}(z)\in\mathcal K^-$. By (i), for small $t>0$ the point $\phi^{\tau(z)+t}(z)$ is not in the closed set $\mathcal K$, so $\tau(z')<\tau(z)+t$ for $z'\in\mathcal K$ close to $z$. This gives openness and upper semicontinuity. If $\tau(z)>0$, then $z\notin\mathcal K^-$, and $\phi^s(z)\in\mathcal K^\circ$ for $0<s<\tau(z)$ by (i) and (iii). With (ii) and compactness, $\tau(z')\ge t$ for every $t<\tau(z)$ and $z'\in\mathcal K$ close to $z$.

So $(z,s)\mapsto\phi^{s\tau(z)}(z)$ is a strong deformation retraction of $W$ onto $\mathcal K^-$ (Ważewski). With 3.2 the inclusions $\mathcal K^-\subset W$ and $\mathcal K^-\subset\mathcal K$ are homotopy equivalences, hence so is $W\subset\mathcal K$. In singular homology with integer coefficients

(3.4) $H_*(\mathcal K,\mathcal K\setminus Z)=0$.

*Limits.* Let $z\in Z$. Its $\omega$-limit set is a nonempty compact connected invariant set in $\mathcal K$, so it consists of orbits in $\mathcal K$ and lies in $\mathcal K^\circ$. Since $h$ decreases along $\phi^t(z)$ for large $t$, $h$ is constant on the $\omega$-limit set, which therefore consists of rest points; as $\mathcal R$ is finite, $\phi^t(z)$ converges to a rest point. In the same way an orbit in $\mathcal K$ converges to a rest point as $t\to-\infty$; if it is not constant, the value of $h$ at the limit for $t\to-\infty$ is larger than at the limit for $t\to+\infty$. For $E,E'\in\mathcal R$ write $E\to E'$ if there is a nonconstant orbit in $\mathcal K$ from $E$ (at $-\infty$) to $E'$ (at $+\infty$); then $h(E)>h(E')$.

**3.4. Suppose that $M$ is not connected:** neither $M\to E$ nor $E\to M$ for any $E\in\mathcal R$. We derive a contradiction. Fix $\varrho>0$ such that the closed balls $\overline B(E,\varrho)\subset\Lambda$, $E\in\mathcal R$, are disjoint and lie in $\mathcal K^\circ$.

*Lemma 3.1. Let $E\in\mathcal R$, $z_n\in Z$, $z_n\to E$, and assume that $\phi^t(z_n)$ does not converge to $E$ as $t\to\infty$, for every $n$. Then, along a subsequence, there are $s_n\ge0$ such that $\phi^{s_n}(z_n)\to w\in Z$, $w\neq E$, and $w$ lies on an orbit in $\mathcal K$ that tends to $E$ as $t\to-\infty$.*

*Proof.* For large $n$ let $s_n$ be the first time with $\phi^{s_n}(z_n)\in\partial B(E,\varrho)$; it exists, because $\phi^t(z_n)$ converges to a rest point outside the ball. $s_n\to\infty$, since $E$ is a rest point. Let $\phi^{s_n}(z_n)\to w$. For $t\ge0$ we have $\phi^{-t}(w)=\lim\phi^{s_n-t}(z_n)\in\overline B(E,\varrho)\cap Z$ ($Z$ is closed and positively invariant). So the orbit of $w$ is an orbit in $\mathcal K$, and its limit for $t\to-\infty$ is a rest point in $\overline B(E,\varrho)$. $\square$

Let $A=\{z\in Z:\phi^t(z)\to M\ (t\to\infty)\}$.

*$A$ is open in $Z$.* Otherwise there are $z\in A$ and $z_n\in Z\setminus A$ with $z_n\to z$. Choosing times $t_n\to\infty$ slowly enough, $\phi^{t_n}(z_n)\to M$. By Lemma 3.1 (with $E=M$) $M\to E'$ for some $E'\in\mathcal R$. Contradiction.

*$A$ is closed.* Otherwise there are $z_n\in A$ with $z_n\to z\in Z\setminus A$, and $\phi^t(z)\to E_1\ne M$. As before $\phi^{t_n}(z_n)\to E_1$ for suitable $t_n$, and these points belong to $A$. By Lemma 3.1 there are points $z_n^1\in A$ on the forward orbits of the $z_n$ that converge to a point $w_1\in Z$ on an orbit from $E_1$ to some $E_2\in\mathcal R$, $h(E_2)<h(E_1)$. If $E_2=M$, then $E_1\to M$, a contradiction. If $E_2\ne M$, then $w_1\in Z\setminus A$ is a limit of points of $A$, and we repeat the argument. Since $h(E_i)$ decreases strictly and $\mathcal R$ is finite, the procedure must stop, i.e. $E_i\to M$ for some $i$. Contradiction.

So $Z$ is the union of the disjoint compact sets $A$ and $Z'=Z\setminus A$. Let $O\supset A$ and $O'\supset Z'$ be disjoint open subsets of $\mathcal K$. By excision $H_*(\mathcal K,\mathcal K\setminus Z)\cong H_*(O,O\setminus A)\oplus H_*(O',O'\setminus Z')$. With (3.4):

(3.5) $H_*(O,O\setminus A)=0$ for all sufficiently small open neighbourhoods $O$ of $A$ in $\mathcal K$.

**3.5. The contradiction.** Let $L=DX(M)$ on the tangent space $T$ of $\Lambda$, $T=T^s\oplus T^u$ the splitting into the stable and the unstable subspace, $k=\dim T^u\ge0$. By the stable manifold theorem there are an open neighbourhood $U\subset\mathcal K^\circ$ of $M$ and a $C^1$ map $\pi:U\to T^u$ such that $D\pi(M)$ is the projection onto $T^u$ along $T^s$ and $S:=\{z\in U:\pi(z)=0\}$ is the set of all $z\in U$ with $\phi^t(z)\in U$ for all $t\ge0$; moreover $\phi^t(z)\to M$ for $z\in S$.

*There is $t_0$ with $\phi^{t_0}(A)\subset S$.* For $z\in A$ there is $t(z)$ with $\phi^t(z)\in B(M,\varrho')$ for $t\ge t(z)$, where $\overline B(M,\varrho')\subset U$, $\varrho'\leq\varrho$. We claim that $\phi^t(z')\in U$ for all $t\ge t(z)$ if $z'\in A$ is close enough to $z$. If not, there are $z_n\in A$, $z_n\to z$, and times $t(z)\leq\theta_n$ with $\phi^{\theta_n}(z_n)\notin U$; then $\theta_n\to\infty$. For suitable $t_n<\theta_n$, $t_n\to\infty$, we have $\phi^{t_n}(z_n)\to M$, and the argument of Lemma 3.1 with $\varrho'$ instead of $\varrho$ (the forward orbit of $\phi^{t_n}(z_n)$ meets $\partial B(M,\varrho')$) gives $M\to E'$ for some $E'\in\mathcal R$, a contradiction. So $\phi^t(z')\in S$ for $t\ge t(z)$ and $z'\in A$ near $z$; now use the compactness of $A$.

$A\cap\mathcal K^-=\emptyset$. By 3.1(ii), 3.3 and compactness there is an open neighbourhood $O$ of $A$ in $\mathcal K$ with $\phi^{[0,t_0]}(O)\subset\mathcal K$ and $\phi^{t_0}(O)\subset U$. Define $\Phi=\pi\circ\phi^{t_0}:O\to T^u$. If $z\in A$ then $\Phi(z)=0$. If $z\in O$ and $\Phi(z)=0$, then $\phi^{t_0}(z)\in S$, so $\phi^t(z)\in\mathcal K$ for all $t\ge0$ and $\phi^t(z)\to M$, i.e. $z\in A$. So $\Phi$ is a map of pairs $(O,O\setminus A)\to(T^u,T^u\setminus\{0\})$. Let $B$ be a small closed ball in $T^u$ with centre $0$ and $\sigma:B\to O$, $\sigma(b)=M+b$. The derivative of $\Phi\circ\sigma$ at $0$ is $e^{t_0L}|_{T^u}$, which is invertible; so for small $B$ the map $\Phi\circ\sigma:(B,B\setminus\{0\})\to(T^u,T^u\setminus\{0\})$ induces an isomorphism of $H_k(B,B\setminus\{0\})\cong\mathbb Z$ onto $H_k(T^u,T^u\setminus\{0\})\cong\mathbb Z$. But it factors through $H_k(O,O\setminus A)$, which is $0$ by (3.5). This contradiction proves the first statement of Theorem 2. The second one follows from the first and 3.3 (*Limits*). $\blacksquare$

*Remark.* This is the Conley index in elementary form: $\mathcal K$ is an isolating block with exit set $\mathcal K^-$, its index is trivial by 3.2, the index of a hyperbolic rest point is a sphere. No continuation in $J$ and no comparison with weak shocks is used.

---

## 4. The BGK equation: reductions

**4.1. $\nu\equiv1$ is enough.** Let $f$ be a solution of (1) with $\nu\equiv1$ for which $(\rho,u,T)(x)$ stays in a compact subset of $(0,\infty)\times\mathbb R\times(0,\infty)$. For a continuous $\nu>0$ let $x(y)=\int_0^y\frac{dy'}{\nu(\rho,u,T)(y')}$, a $C^1$ bijection of $\mathbb R$. Then $\tilde f(x(y),v)=f(y,v)$ solves (1) with $\nu$. So from now on $\nu\equiv1$.

**4.2. Reduced system.** Let $\delta\ge0$ be real. For functions $F,G\ge0$ of $\xi\in\mathbb R$ put $\rho=\int F$, $\rho u=\int\xi F$, $(1+\delta)\rho T=\int\big((\xi-u)^2F+G\big)$, and $M(\xi)=\rho g_{u,T}(\xi)$, $g_{u,T}(\xi)=(2\pi T)^{-1/2}e^{-(\xi-u)^2/2T}$. The reduced BGK system is

(4.1) $\xi\,\partial_xF=M-F,\qquad \xi\,\partial_xG=\delta TM-G.$

If $\delta=d-1$ and $f$ solves (1) with $\nu\equiv1$, then $F=\int f\,dv'$, $G=\int|v'|^2f\,dv'$ solve (4.1). Conversely let $(F,G)$ be a bounded solution of (4.1) with $\delta=d-1$ and with $(\rho,u,T)$ in a compact set as in 4.1. Put $M(x,v)=\rho(2\pi T)^{-d/2}e^{-|v-ue_1|^2/2T}$ and $f(x,v)=\int_0^\infty e^{-t}M(x-t\xi,v)\,dt$. Then $\xi\partial_xf=M-f$, and $\int f\,dv'=F$, $\int|v'|^2f\,dv'=G$ (bounded solutions of $\xi\partial_xF=M-F$ on $\mathbb R$ are unique). So $f$ has the moments $\rho,u,T$, i.e. $M=M[f]$, and $f$ solves (1). For $d=1$ we have $\delta=0$, $G\equiv0$. (A real $\delta>d-1$ describes a gas with internal degrees of freedom.)

**4.3. Jump conditions.** Fluxes of (4.1): $j=\int\xi F$, $P=\int\xi^2F$, $E=\int\xi(\xi^2F+G)$; they do not depend on $x$. For the Maxwellian $(M,\delta TM)$ they are $\Psi(\rho,u,T)=\big(\rho u,\ \rho(u^2+T),\ \rho u(u^2+(3+\delta)T)\big)$. Put $\gamma=\frac{3+\delta}{1+\delta}$ (so $\gamma=\frac{d+2}d$ for $\delta=d-1$).

**Lemma 4.1.** *Let $(\rho_-,u_-,T_-)\in(0,\infty)^3$, $u_-^2>\gamma T_-$, $(j,P,E)=\Psi(\rho_-,u_-,T_-)$, $a=P/j$. Then*

(4.2) $c_0:=E-P^2/j>0$,

*the equation $\Psi(\rho,u,T)=(j,P,E)$ has exactly two solutions with $\rho,T>0$: $(\rho_-,u_-,T_-)$ and one more, $(\rho_+,u_+,T_+)$. We have $0<u_+<u_*<u_-<a$, $u_*=\frac{(3+\delta)a}{2(2+\delta)}$, $\rho_-<\rho_+$, $u_+^2<\gamma T_+$, and $D\Psi$ is invertible at both solutions. Let $\mathsf h(\rho,u,T)=\rho u\,(\log\rho-\frac{1+\delta}2\log T)$. Then $\mathsf h(\rho_-,u_-,T_-)>\mathsf h(\rho_+,u_+,T_+)$.*

*Proof.* $E/j-a^2=u_-^2+(3+\delta)T_--(u_-+T_-/u_-)^2=T_-(1+\delta-T_-/u_-^2)>0$, since $u_-^2>\gamma T_->\frac{T_-}{1+\delta}$. The first two equations mean $\rho=j/u$, $T=u(a-u)$, so $0<u<a$, and the third one is $e(u)=E/j$ with $e(u)=(3+\delta)au-(2+\delta)u^2$, $e'(u)=2(2+\delta)(u_*-u)$. The two roots satisfy $u_-+u_+=2u_*$. The condition $u^2>\gamma T$ is $u>\gamma(a-u)$, i.e. $u>\frac{\gamma a}{1+\gamma}=u_*$. So $u_->u_*>u_+$, and $u_+=2u_*-u_->2u_*-a=\frac a{2+\delta}>0$. In the coordinates $(j,P,u)$ of the set $\{\rho,u>0\}$ the map $\Psi$ is $(j,P,je(u;P/j))$; hence $D\Psi$ is invertible iff $u\ne u_*$. Finally, along $\rho=j/u$, $T=u(a-u)$ we get $\frac{d}{du}\mathsf h=-\frac{je'(u)}{2T(u)}$ (direct computation: $\frac{d}{du}\big(-\log u-\frac{1+\delta}2\log(u(a-u))\big)=-\frac{(3+\delta)a-2(2+\delta)u}{2u(a-u)}$). With $b=u_--u_*$,
$$\mathsf h(u_-)-\mathsf h(u_+)=(2+\delta)j\int_0^b s\Big(\frac1{T(u_*+s)}-\frac1{T(u_*-s)}\Big)ds>0,$$
because $T(u_*-s)-T(u_*+s)=2s(2u_*-a)>0$. $\square$

**4.4. Entropy.** For $F,G>0$ let $\eta(F,G)=F\log F-\frac\delta2F\log\frac GF$ (for $\delta=0$: $\eta(F)=F\log F$). For $\delta>0$ the Hessian of $\eta$ has the entries $\eta_{FF}=(1+\frac\delta2)\frac1F$, $\eta_{FG}=-\frac\delta{2G}$, $\eta_{GG}=\frac{\delta F}{2G^2}$ and the determinant $\frac\delta{2G^2}>0$, so $\eta$ is strictly convex. If $M=e^{\alpha+\beta\xi-\xi^2/2T}$, then

(4.3) $\nabla\eta(M,\delta TM)=\big(\alpha'+\beta\xi-\tfrac{\xi^2}{2T},\,-\tfrac1{2T}\big)$, with $\alpha'$ independent of $\xi$.

For $F,G>0$ a computation gives, with $\lambda(s)=s-1-\log s\ge0$,

(4.4) $\eta(F,G)-\eta(M,\delta TM)-\langle\nabla\eta(M,\delta TM),(F-M,G-\delta TM)\rangle=F\log\frac FM-F+M+\frac\delta2F\,\lambda\big(\tfrac{G}{\delta TF}\big)\ \ge0.$

Since $\langle\nabla\eta(b)-\nabla\eta(a),b-a\rangle\ge\eta(a)-\eta(b)-\langle\nabla\eta(b),a-b\rangle$ for a convex function $\eta$, we also have

(4.5) $\big\langle\nabla\eta(M,\delta TM)-\nabla\eta(F,G),(M-F,\delta TM-G)\big\rangle\ \ge\ F\log\frac FM-F+M+\frac\delta2F\,\lambda\big(\tfrac{G}{\delta TF}\big),$

with equality to $0$ on the left only if $(F,G)=(M,\delta TM)$.

---

## 5. A finite system that keeps all three fluxes

Fix $\delta\ge0$ and $(j,P,E)$ with $j,P>0$ and $c_0=E-P^2/j>0$. Put $a=P/j$ and
$$\Theta=\tfrac12a^2 .$$
"$N$ large" means $N\ge N_0$ with $N_0$ depending only on $(j,P,E,\delta)$. $C,c>0$ are absolute constants.

**5.1. Grid and discrete Gaussians.** Let $\varepsilon=1/N$, $X=X_N=\{(i+\frac12)\varepsilon:i\in\mathbb Z\}\cap(-N,N)$ and $\mu=\mu_N=\varepsilon\sum_{\xi\in X}\delta_\xi$. For an interval $I$: $\mu(I)\le|I|+\varepsilon$, and $\mu(I)\ge|I|-\varepsilon$ if $I\subset[-N,N]$. Moreover

(5.1) $\mu(\{|\xi|<r\})\le4r$ for all $r>0$, and $|\xi|\ge\varepsilon/2$ on $X$.

For $w\in\mathbb R$, $T>0$ let $p_{w,T}(\xi)=e^{-(\xi-w)^2/2T}\big/\int e^{-(\zeta-w)^2/2T}d\mu(\zeta)$ on $X$, and
$$s=s(T)=\sqrt{T+\varepsilon^2}.$$

**Lemma 5.1.** *Let $0<T\le\Theta$ and $|w|\le N-2-\sqrt\Theta$. Then $p_{w,T}(\xi)\le\frac3s\,e^{-(\xi-w)^2/4s^2}$ on $X$. Hence $\int(\xi-w)^2p_{w,T}\,d\mu\le Cs^2$ and $\int e^{(\xi-w)^2/8s^2}p_{w,T}\,d\mu\le C$.*

*Proof.* If $T\ge\varepsilon^2$, then $T\le s^2\le2T$, the interval $[w-\sqrt T,w+\sqrt T]$ has measure at least $2\sqrt T-\varepsilon\ge\sqrt T$, so the denominator is at least $\sqrt Te^{-1/2}$ and $p_{w,T}(\xi)\le e^{1/2}T^{-1/2}e^{-(\xi-w)^2/2T}\le\frac{\sqrt{2e}}se^{-(\xi-w)^2/2s^2}$. If $T<\varepsilon^2$, then $\varepsilon\le s\le\sqrt2\varepsilon$, and there is a node at distance at most $\varepsilon/2$ from $w$, so the denominator is at least $\varepsilon e^{-\varepsilon^2/8T}$. For $|\xi-w|\ge\varepsilon$ we have $(\xi-w)^2-\frac{\varepsilon^2}4\ge\frac34(\xi-w)^2$ and $p_{w,T}(\xi)\le\varepsilon^{-1}e^{-3(\xi-w)^2/8T}\le\frac{\sqrt2}se^{-3(\xi-w)^2/8s^2}$. For $|\xi-w|<\varepsilon$ use $p_{w,T}(\xi)\le\varepsilon^{-1}\le\frac{\sqrt2}s$ and $e^{-(\xi-w)^2/4s^2}\ge e^{-1/4}$. The integrals: the set $\{ks\le|\xi-w|<(k+1)s\}$ has measure at most $2(s+\varepsilon)\le4s$; sum over $k\ge0$. $\square$

**Lemma 5.2.** *For $N$ large the following holds for all $u\in(0,a+\frac12]$, $T\in(0,\Theta]$.*
*(i) There is exactly one $w=w_N(u,T)\in\mathbb R$ with $\int\xi p_{w,T}\,d\mu=u$, and $0<w<a+2$. Put $g^N_{u,T}=p_{w,T}$ and $V_N(u,T)=\int(\xi-u)^2g^N_{u,T}\,d\mu$. These are $C^\infty$ functions of $(u,T)$.*
*(ii) $V_N\le Cs^2$, $\partial_TV_N>0$, and $V_N(u,T)\to V^0_N(u):=(u-\zeta_-)(\zeta_+-u)$ as $T\to0$, where $\zeta_-\le u<\zeta_+$ are neighbours in $X$. $V_N^0(u)$ is the least variance of a probability measure on $X$ with mean $u$, and it is attained only by a measure on $\{\zeta_-,\zeta_+\}$.*
*(iii) Let $0<T_0<\Theta$. As $N\to\infty$, $w_N(u,T)\to u$ and $V_N(u,T)\to T$ together with their first derivatives, and $\sup_{\xi\in X}|g^N_{u,T}(\xi)-g_{u,T}(\xi)|\to0$, uniformly for $0<u\le a+\frac12$, $T_0\le T\le\Theta$.*

*Proof.* (i) $\frac{\partial}{\partial w}\int\xi p_{w,T}d\mu=\frac1T\operatorname{Var}(p_{w,T})>0$. For $w=0$ the mean is $0$ by symmetry. Let $w_0\in\mathbb Z\cap[a+1,a+2)$. The reflection $\xi\mapsto2w_0-\xi$ maps $X\cap(2w_0-N,N)$ onto itself. So $\int(\xi-w_0)p_{w_0,T}d\mu\ge-\int_{|\xi-w_0|\ge N-w_0}|\xi-w_0|p_{w_0,T}d\mu$, and by Lemma 5.1 the last integral is at most $Cs\,e^{-(N-w_0)^2/8s^2}\le\frac14$ for $N$ large ($s^2\le\Theta+1$). So the mean for $w=w_0$ is larger than $a+\frac12$, and $0<w<w_0$. Smoothness: implicit function theorem.
(ii) $V_N\le\int(\xi-w)^2p_{w,T}d\mu\le Cs^2$. With $\kappa=1/T$ the density is proportional to $e^{\beta\xi-\kappa\xi^2/2}$, and at fixed mean $\partial_\kappa\int\xi^2g\,d\mu=-\frac12\big(\operatorname{Var}(\xi^2)-\operatorname{Cov}(\xi^2,\xi)^2/\operatorname{Var}(\xi)\big)<0$, because $1,\xi,\xi^2$ are linearly independent on $X$. For a probability measure $q$ on $X$ with mean $u$ integrate $(\xi-\zeta_-)(\xi-\zeta_+)\ge0$: the variance is at least $V_N^0(u)$, with equality iff $q$ lives on $\{\zeta_-,\zeta_+\}$. As $T\to0$ (with $u$ fixed, $w\in(0,a+2)$) every limit of $p_{w,T}$ lives on one node or on two neighbouring nodes and has mean $u$, so its variance is $V_N^0(u)$.
(iii) $\int\xi^kp_{w,T}d\mu$ and its derivatives in $(w,T)$ are quotients of Riemann sums and converge to the values for the Gaussian density, uniformly for $(w,T)$ in compact subsets of $\mathbb R\times(0,\infty)$. Use the implicit function theorem. $\square$

**5.2. The polytope.** For $\delta>0$ let $\mathcal K_N$ be the set of all pairs $(F,G)$ of functions on $X$ with

(5.2) $0\le G\le\delta\Theta F$, $\quad\int\xi F\,d\mu=j$, $\quad\int\xi^2F\,d\mu=P$, $\quad\int\xi(\xi^2F+G)\,d\mu=E.$

For $\delta=0$ we put $G\equiv0$ and require $F\ge0$. For $(F,G)\in\mathcal K_N$ let $\rho=\int F\,d\mu$, $u=j/\rho$ and $\rho e=\int\big((\xi-u)^2F+G\big)d\mu$. By Cauchy–Schwarz $j^2\le\rho P$, so

(5.3) $\rho\ge j^2/P$, $\quad0<u\le a$, $\quad\frac1\rho\int(\xi-u)^2F\,d\mu=\frac P\rho-u^2=u(a-u)\le\frac{a^2}4=\frac\Theta2.$

**Lemma 5.3.** *Let $N$ be large. For every $(F,G)\in\mathcal K_N$ there is exactly one $T=T[F,G]\in(0,\Theta)$ with*

(5.4) $V_N(u,T)+\delta T=e$;

*$T$ is a $C^\infty$ function on a neighbourhood of $\mathcal K_N$.*

*Proof.* By Lemma 5.2(iii) $V_N(u,\Theta)>\frac\Theta2$ for all $u\in(0,a]$, if $N$ is large. By (5.3) and $G\le\delta\Theta F$: $e\le\frac\Theta2+\delta\Theta<V_N(u,\Theta)+\delta\Theta$. On the other side $e\ge V_N^0(u)$. Equality would mean $G\equiv0$ and $F=0$ outside $\{\zeta_-,\zeta_+\}$; then $0=\int\xi(\xi-\zeta_-)(\xi-\zeta_+)F\,d\mu=E-2\sigma P+(\sigma^2-\frac{\varepsilon^2}4)j$ with $\sigma=\frac{\zeta_-+\zeta_+}2$, so $E\le\frac{P^2}j+\frac{\varepsilon^2j}4$, which is false for large $N$ by (4.2). So $e>V_N^0(u)$, and the claim follows from the monotonicity of $V_N(u,\cdot)+\delta\,\cdot$ and the implicit function theorem. $\square$

This is the point where a bound for the temperature enters: *the restriction $G\le\delta\Theta F$ is preserved because it forces $T<\Theta$.*

**5.3. The system.** For $(F,G)\in\mathcal K_N$ put $M=\rho g^N_{u,T}$, $T=T[F,G]$, and consider

(5.5) $\xi F'=M-F,\qquad\xi G'=\delta TM-G\qquad$ on $X$, $'=\frac d{dx}$.

By (5.4), $\int(M-F)d\mu=\int\xi(M-F)d\mu=\int\big(\xi^2(M-F)+(\delta TM-G)\big)d\mu=0$.

**Lemma 5.4.** *For $N$ large (5.5) is a system as in setting (F) of Section 3, with $\Lambda$ given by the three flux equations in (5.2), $\mathcal K=\mathcal K_N$, and with the function*
$$h_N(F,G)=\int\xi\,\eta(F,G)\,d\mu,\qquad \nabla h_N\cdot X=-D,\qquad D=\int\big\langle\nabla\eta(M,\delta TM)-\nabla\eta(F,G),(M-F,\delta TM-G)\big\rangle d\mu .$$
*A rest point $(M,\delta TM)$, $M=\rho g^N_{u,T}$, is hyperbolic if the derivative of*
$$\Psi_N(\rho,u,T)=\Big(\rho u,\ \rho\big(u^2+V_N(u,T)\big),\ \rho\int\xi(\xi^2+\delta T)g^N_{u,T}\,d\mu\Big)$$
*at $(\rho,u,T)$ is invertible.*

*Proof.* Let $\delta>0$. Take $K=X\times\{0,1\}$, both elements $(\xi,0),(\xi,1)$ with the number $\xi$, $\varphi_{(\xi,i)}=(1,\xi,\xi^2+i\delta\Theta)$, and
$$f_{(\xi,1)}=\tfrac{\varepsilon G(\xi)}{\delta\Theta},\quad f_{(\xi,0)}=\varepsilon\big(F(\xi)-\tfrac{G(\xi)}{\delta\Theta}\big),\quad\mathcal M_{(\xi,1)}=\varepsilon\tfrac T\Theta M(\xi),\quad\mathcal M_{(\xi,0)}=\varepsilon\big(1-\tfrac T\Theta\big)M(\xi).$$
Then (5.5) is (3.3) with $\mathcal N=\mathcal M-f$, $\mathcal K$ is given by $f\ge0$ and the fluxes, (3.2) holds because of $0<T<\Theta$ and (5.4), and $\mathcal K$ is bounded because $\int\xi^2F\,d\mu=P$. Condition (3.1): the lower boundary of the convex hull of $\{(\xi,\xi^2):\xi\in X\}$ over $t$ is $t^2+V^0_N(t)\le t^2+\frac{\varepsilon^2}4$ and its upper boundary is a horizontal segment at a height that tends to $\infty$ with $N$; so for large $N$ the point $(a,E/j)$ is an interior point (as $E/j-a^2=c_0/j>0$). An interior point of the convex hull of a finite set is a convex combination of all its points with positive weights, and this remains true if points are added to the set. This gives (3.1). For $\delta=0$ take $K=X$, $f=\varepsilon F$.
By (4.3) and the three identities after (5.5) $\int\langle\nabla\eta(M,\delta TM),(M-F,\delta TM-G)\rangle d\mu=0$. This gives the formula for $\nabla h_N\cdot X$, and by (4.5) $D>0$ except at rest points.
*Hyperbolicity.* At the rest point let $\mathsf B(\xi)$ be the Hessian of $\eta$ at $(M(\xi),\delta TM(\xi))$ and $\langle Y,Y'\rangle=\int Y^\top\mathsf BY'\,d\mu$ for pairs $Y=(\tilde F,\tilde G)$ of functions on $X$ (for $\delta=0$ only $\tilde F$). Let $\psi_0=(1,0)$, $\psi_1=(\xi,0)$, $\psi_2=(\xi^2,1)$. By (4.3) $\nabla\eta$ is a linear combination of $\psi_0,\psi_1,\psi_2$ at every point of the three-dimensional manifold of the Maxwellians $(M,\delta TM)$, and the three coefficients are local coordinates on it; so its tangent space is $\mathcal T=\{\mathsf B^{-1}\sum b_i\psi_i:b\in\mathbb R^3\}$. The derivative of $(F,G)\mapsto(M,\delta TM)$ maps $Y$ to the $\tau\in\mathcal T$ with $\int\psi_i\cdot(\tau-Y)d\mu=0$, $i=0,1,2$, i.e. $\langle\tau',\tau-Y\rangle=0$ for all $\tau'\in\mathcal T$. So it is the orthogonal projection $\Pi$ onto $\mathcal T$, and the linearized equation is $\xi Y'=\Pi Y-Y$ on the space of the $Y$ with $\int\xi\psi_i\cdot Y\,d\mu=0$ ($i=0,1,2$). Let $i\omega$, $\omega\in\mathbb R$, be an eigenvalue with (complex) eigenvector $Y$. Then $i\omega\langle\xi Y,Y\rangle=-\|Y-\Pi Y\|^2$ for the hermitian extension of the scalar product; the left side is imaginary, the right side is real. Hence $Y=\Pi Y$ and $\omega\xi Y=0$. If $\omega\ne0$ then $Y=0$. If $\omega=0$, then $Y\in\mathcal T\otimes\mathbb C$ is tangent to the manifold of Maxwellians and all fluxes of $Y$ vanish, i.e. $D\Psi_N$ has a nontrivial kernel. $\square$

---

## 6. A priori bounds, uniform in $N$

In this section $N$ is large and $(F,G)=(F,G)(x,\xi)$ is an orbit in $\mathcal K_N$ (defined for all $x\in\mathbb R$); $\rho,u,T,M,e$ are functions of $x$; $w(x)=w_N(u,T)\in(0,a+2)$ and $s(x)=\sqrt{T(x)+\varepsilon^2}$. $C_1,C_2,\dots$ and $c_1$ are positive constants that depend only on $(j,P,E,\delta)$, not on $N$ and not on the orbit. The orbit is bounded, so

(6.1) $F(x,\xi)=\int_0^\infty e^{-t}M(x-t\xi,\xi)\,dt,\qquad G(x,\xi)=\delta\int_0^\infty e^{-t}\,T(x-t\xi)\,M(x-t\xi,\xi)\,dt.$

**Lemma 6.1 (large velocities).** *For $k=1,2,3$ there is a function $\vartheta_k$, depending only on $k,P,a$, with $\vartheta_k(B)\to0$ as $B\to\infty$ and*
$$\int_{|\xi|>B}|\xi|^kF(x,\xi)\,d\mu\le\vartheta_k(B)\qquad(x\in\mathbb R).$$

*Proof.* Let $I(y)=\int_{[a+2,a+3]}M(y,\zeta)\,d\mu(\zeta)$. By (6.1) (put $t=\tau/\xi$)
$$P\ge\int_{[a+2,a+3]}\xi^2F(x,\xi)d\mu\ge\int_{[a+2,a+3]}\xi\int_0^1e^{-\tau/\xi}M(x-\tau,\xi)\,d\tau\,d\mu\ge e^{-1}\int_0^1I(x-\tau)\,d\tau .$$
Let $\zeta\in[a+2,a+3]$ and $\xi\ge a+3$ be nodes. Since $w<\zeta\le\xi$, $(\xi-w)^2-(\zeta-w)^2=(\xi-\zeta)(\xi+\zeta-2w)\ge(\xi-\zeta)^2\ge(\xi-a-3)^2$, so $M(y,\xi)\le e^{-(\xi-a-3)^2/2\Theta}M(y,\zeta)$. Average over $\zeta$ ($\mu([a+2,a+3])\ge\frac12$): $M(y,\xi)\le2e^{-(\xi-a-3)^2/2\Theta}I(y)$. Hence for $B\ge a+3$
$$\int_{\xi>B}\xi^kF(x,\xi)d\mu=\int_{\xi>B}\xi^{k-1}\!\int_0^\infty e^{-\tau/\xi}M(x-\tau,\xi)d\tau d\mu\le\int_{\xi>B}2\xi^{k-1}e^{-(\xi-a-3)^2/2\Theta}\sum_{i\ge0}e^{-i/\xi}\!\int_0^1I(x-i-\tau)d\tau d\mu,$$
and the right side is at most $2eP\int_{\xi>B}\xi^{k-1}(1+\xi)e^{-(\xi-a-3)^2/2\Theta}d\mu$, because $\sum_ie^{-i/\xi}\le1+\xi$. This tends to $0$ as $B\to\infty$, uniformly in $N$. For $\xi<0$ use in the same way the nodes $\zeta\in[-2,-1]$ and $\xi\le-2$: now $\xi\le\zeta<0<w$, $(\xi-w)^2-(\zeta-w)^2=(\zeta-\xi)(2w-\xi-\zeta)\ge(\zeta-\xi)^2$, and $P\ge\int_{[-2,-1]}\xi^2F(x,\xi)d\mu\ge e^{-1}\int_0^1\int_{[-2,-1]}M(x+\tau,\zeta)d\mu d\tau$. $\square$

**Lemma 6.2 (lower bound for the pressure).** *$\rho(x)\,\big(T(x)+\varepsilon^2\big)\ge c_1$ for all $x$. Consequently $M(x,\xi)\le C_1\rho(x)^{3/2}$ for all $\xi\in X$.*

*Proof.* By (5.2), for every $x$,

(6.2) $\displaystyle\int\xi\big((\xi-u)^2F+G\big)d\mu=E-2uP+u^2j=c_0+j(u-a)^2\ge c_0 .$

The part with $\xi<0$ is not positive. For $\xi>B\ge a$ we have $(\xi-u)^2\le\xi^2$, and $G\le\delta\Theta F$. So $c_0\le B\rho e+\vartheta_3(B)+\delta\Theta\vartheta_1(B)$. Choose $B=B_0$ so large that the last two terms together are at most $c_0/2$. Then $\rho e\ge c_0/2B_0$. By (5.4) and Lemma 5.2(ii) $e=V_N(u,T)+\delta T\le(C+\delta)s^2$. This proves the first claim, and with Lemma 5.1 $M\le3\rho/s\le3c_1^{-1/2}\rho^{3/2}$. $\square$

**Proposition 6.3 (upper bound for the density).** *Let $\int_{\mathbb R}D\,dx\le H$. Then $\rho(x)\le R$ for all $x$, where $R$ depends only on $(j,P,E,\delta)$ and $H$.*

*Proof.* Let $R=\sup_x\rho(x)$, which is finite because $\mathcal K_N$ is compact. We show that $R$ cannot be too large. Constants $C_i$ may now depend also on $H$; $o(1)$ is a quantity that is bounded by a function of $R$ tending to $0$ as $R\to\infty$, this function depending only on $(j,P,E,\delta,H)$.

*Step 1: a point with small relative entropy per particle and large density.* Choose $x_0$ with $\rho(x_0)\ge R/2$. By Lemma 6.2 and (6.1) $F(x_0,\xi)\le C_1R^{3/2}$. Let $r_0=R^{-1/2}/(32C_1)$. By (5.1) $\int_{|\xi|<r_0}F(x_0,\xi)d\mu\le4r_0C_1R^{3/2}=R/8$. So $\int_{|\xi|\ge r_0}F(x_0,\xi)d\mu\ge\frac38R$, and at least one of the parts $\xi\ge r_0$, $\xi\le-r_0$ of the integral is at least $\frac3{16}R$; let it be the first one (the other case is symmetric). Since $\xi F'\ge-F$, we have $F(x_0+z,\xi)\ge e^{-z/\xi}F(x_0,\xi)\ge e^{-1}F(x_0,\xi)$ for $0\le z\le r_0\le\xi$. Hence $\rho\ge\frac3{16e}R\ge\frac R{16}$ on $[x_0,x_0+r_0]$. On this interval there is a point $x_1$ with $D(x_1)\le H/r_0=32C_1HR^{1/2}$. From now on all quantities are taken at $x_1$. By (4.5) and $\int(M-F)d\mu=0$, with $\hat F=F/\rho$, $\hat G=G/\rho$, $g=g^N_{u,T}=M/\rho$,

(6.3) $\displaystyle\int\hat F\log\frac{\hat F}g\,d\mu\le\kappa,\qquad\frac\delta2\int\hat F\,\lambda\Big(\frac{\hat G}{\delta T\hat F}\Big)d\mu\le\kappa,\qquad\kappa:=\frac{D(x_1)}{\rho(x_1)}\le C_2R^{-1/2},\qquad\rho\ge\frac R{16}.$

*Step 2: $s^2\le C_3/\rho$.* By (5.3) $\int(\xi-u)^2\hat F\,d\mu\le P/\rho$, and $\varepsilon^2\le4P/\rho$, because $|\xi|\ge\varepsilon/2$ and $\int\xi^2F\,d\mu=P$. Let $S=\{\xi\in X:|\xi-u|\le2\sqrt{P/\rho}\}$. Then $\hat F(S):=\int_S\hat Fd\mu\ge\frac34$ and, by Lemma 5.1, $g(S)\le\frac3s\big(4\sqrt{P/\rho}+\varepsilon\big)\le\frac{18}s\sqrt{P/\rho}$. By the log-sum inequality
$$\kappa\ge\hat F(S)\log\frac{\hat F(S)}{g(S)}+\hat F(S^c)\log\frac{\hat F(S^c)}{g(S^c)}\ge\tfrac34\log\frac1{g(S)}-\log2 .$$
For $\kappa\le1$ this gives $g(S)\ge e^{-3}$, so $s\le18e^3\sqrt{P/\rho}$. In particular $T\le C_3/\rho$ and, by Lemma 5.2(ii), $\rho e\le(C+\delta)\rho s^2\le C_4$.

*Step 3: there is little energy far from the mean velocity.* Let $r>0$ be fixed. The mean of $g$ is $u$, so $(w-u)^2\le\int(\xi-w)^2g\,d\mu\le Cs^2$, and $\frac{(\xi-u)^2}{16s^2}\le\frac{(\xi-w)^2}{8s^2}+C$. By Lemma 5.1 $\int e^{(\xi-u)^2/16s^2}g\,d\mu\le C$. The Gibbs variational inequality $\int\psi\hat Fd\mu\le\int\hat F\log\frac{\hat F}gd\mu+\log\int e^\psi g\,d\mu$ with $\psi=\frac{(\xi-u)^2}{32s^2}\mathbf 1_{\{|\xi-u|>r\}}$ gives
$$\int_{|\xi-u|>r}(\xi-u)^2\hat F\,d\mu\le32s^2\Big(\kappa+\log\big(1+e^{-r^2/32s^2}\!\int e^{(\xi-u)^2/16s^2}g\,d\mu\big)\Big)\le32s^2\big(\kappa+Ce^{-r^2/32s^2}\big).$$
(For $\delta=0$ there is no $G$ and we go to Step 4.) Since $t\le4\lambda(t)+4$ for $t>0$, the function $\theta=\hat G/(\delta\hat F)$ satisfies $\theta\le4T\big(1+\lambda(\theta/T)\big)$, and
$$\int_{|\xi-u|>r}\hat G\,d\mu\le4\delta T\Big(\int_{|\xi-u|>r}\hat Fd\mu+\frac{2\kappa}\delta\Big)\le4T\Big(\frac{\delta P}{\rho r^2}+2\kappa\Big).$$
Multiply by $\rho$ and use Step 2 and (6.3): $\int_{|\xi-u|>r}\big((\xi-u)^2F+G\big)d\mu=o(1)$ for every fixed $r>0$.

*Step 4: contradiction for large $R$.* In (6.2) at $x_1$ the part with $\xi>B$ is at most $\vartheta_3(B)+\delta\Theta\vartheta_1(B)\le\frac{c_0}4$ for a suitable $B=B_1$. The part $|\xi-u|\le r$, $\xi>0$ is at most $(u+r)\rho e\le(u+r)C_4$, and the part $|\xi-u|>r$, $0<\xi\le B_1$ is at most $B_1o(1)$. Take $r=c_0/(4C_4)$; since $u=j/\rho\le16j/R$, we get $c_0\le\frac{c_0}4+\frac{c_0}4+o(1)$. This is false if $R$ is larger than a number that depends only on $(j,P,E,\delta,H)$. $\square$

*What the proof says.* The density could become large only in a cold dense region ($T\sim1/\rho$). The flux of energy (6.2) must then be carried by few fast particles. This is far from equilibrium, but at the scale $R^{-1/2}$ of such a region the entropy production available per particle is only $O(R^{-1/2})$.

**Corollary 6.4.** *Let $\int D\,dx\le H$. There are $R,T_*>0$, depending only on $(j,P,E,\delta,H)$, such that for $N\ge N_1(j,P,E,\delta,H)$*

(6.4) $\displaystyle\big(\rho(x),u(x),T(x)\big)\in Q:=\big[\tfrac{j^2}P,R\big]\times\big[\tfrac jR,a\big]\times[T_*,\Theta]\qquad(x\in\mathbb R).$

*Proof.* (5.3), Proposition 6.3, Lemma 5.3, and Lemma 6.2 with $T_*=c_1/2R$, $\varepsilon^2\le c_1/2R$. $\square$

---

## 7. Orbits of the finite system

Now let $(\rho_-,u_-,T_-)$ be as in Theorem 1, $\delta=d-1$ (or any real $\delta\ge0$ with $u_-^2>\frac{3+\delta}{1+\delta}T_-$), $(j,P,E)=\Psi(\rho_-,u_-,T_-)$, and let $(\rho_+,u_+,T_+)$ be as in Lemma 4.1. We have $c_0>0$, so Sections 5 and 6 apply.

**Lemma 7.1.** *For $N$ large $\mathcal K_N$ contains exactly two rest points of (5.5), $\mathsf M^N_\pm=(M,\delta TM)$ with parameters $(\rho^N_\pm,u^N_\pm,T^N_\pm)\to(\rho_\pm,u_\pm,T_\pm)$. Both are hyperbolic, and $h_N(\mathsf M^N_-)-h_N(\mathsf M^N_+)\to\mathsf h(\rho_-,u_-,T_-)-\mathsf h(\rho_+,u_+,T_+)>0$.*

*Proof.* A rest point is a constant orbit with $D=0$. By Corollary 6.4 with $H=0$ its parameters lie in a compact set $Q$ that does not depend on $N$; we may enlarge $R$ and diminish $T_*$ so that $(\rho_\pm,u_\pm,T_\pm)$ are interior points relative to $(0,\infty)\times(0,a)\times(0,\Theta)$ (recall $T_\pm=u_\pm(a-u_\pm)\le\frac{a^2}4<\Theta$ and $u_\pm<a$). The rest points in $\mathcal K_N$ with parameters in $Q$ correspond to the solutions of $\Psi_N(\rho,u,T)=(j,P,E)$ in $Q$. By Lemma 5.2(iii) $\Psi_N\to\Psi$ in $C^1$ on a neighbourhood of $Q$. By Lemma 4.1 $\Psi=(j,P,E)$ has exactly the two solutions $(\rho_\pm,u_\pm,T_\pm)$ and $D\Psi$ is invertible there. So for large $N$ there are exactly two solutions, they converge to $(\rho_\pm,u_\pm,T_\pm)$, and $D\Psi_N$ is invertible there; use Lemma 5.4. Finally $h_N(M,\delta TM)=\int\xi M\big(\log M-\frac\delta2\log(\delta T)\big)d\mu$ converges to the integral with $d\xi$, which is $\mathsf h(\rho,u,T)$ plus a constant times $j$ (for $\delta=0$ omit the term with $\log(\delta T)$; use $\int\xi(\xi-u)^2g_{u,T}d\xi=uT$). $\square$

By Theorem 2 there is, for every large $N$, an orbit $(F_N,G_N)$ in $\mathcal K_N$ with $(F_N,G_N)\to\mathsf M_-^N$ as $x\to-\infty$ and $\to\mathsf M^N_+$ as $x\to+\infty$. Its total entropy production is $h_N(\mathsf M^N_-)-h_N(\mathsf M_+^N)\le H:=\mathsf h(\rho_-,u_-,T_-)-\mathsf h(\rho_+,u_+,T_+)+1$. So Corollary 6.4 holds for these orbits with a set $Q$ that does not depend on $N$. Since $\rho_-<\rho_+$, we can shift the orbit so that

(7.1) $\rho_N(0)=\bar\rho:=\frac12(\rho_-+\rho_+)$.

---

## 8. Limit $N\to\infty$ and proof of Theorem 1

$C,c>0$ denote constants that do not depend on $N$ and $x$.

**8.1. Compactness.** By (6.4) and Lemma 5.1, $M_N(x,\xi)\le\Gamma(\xi):=Ce^{-c\xi^2}$; by (6.1) $F_N\le\Gamma$ and $G_N\le\delta\Theta\Gamma$. For $|\xi|\ge r$ we have $|\partial_xF_N|\le\Gamma(\xi)/r$. So for $|z|\le1$, by (5.1),
$$|\rho_N(x+z)-\rho_N(x)|\le\int_{|\xi|<r}\Gamma\,d\mu+\frac{|z|}r\int\Gamma\,d\mu\le C\Big(r+\frac{|z|}r\Big)=2C|z|^{1/2}\quad\text{for }r=|z|^{1/2},$$
and the same estimate holds for $\int G_Nd\mu$. Since $u_N=j/\rho_N$ and, by Lemma 5.2(iii), $T_N$ is a function of $(u_N,e_N)$ with a Lipschitz constant that does not depend on $N$ (for $(u_N,T_N)\in[\frac jR,a]\times[T_*,\Theta]$), the functions $\rho_N,u_N,T_N$ are bounded in $C^{1/2}(\mathbb R)$. Along a subsequence they converge locally uniformly to functions $\rho,u,T\in C^{1/2}(\mathbb R)$ with values in $Q$.

**8.2. The limit is a solution.** Let $M(x,\xi)=\rho(x)g_{u(x),T(x)}(\xi)$, $\xi\in\mathbb R$, and define $F,G$ by (6.1). By Lemma 5.2(iii) $M_N(x,\xi)-M(x,\xi)\to0$ uniformly for $|x|\le Y$, $\xi\in X_N$, for every $Y$; hence the same is true for $F_N-F$ and $G_N-G$, uniformly for $|x|\le Y$, $|\xi|\le B$, $\xi\in X_N$. $F$ and $G$ are continuous on $\mathbb R\times\mathbb R$ and bounded by $C\Gamma$. So Riemann sums converge: $\int\xi^kF_Nd\mu_N\to\int\xi^kF\,d\xi$ for $k\le3$ and $\int\xi^kG_Nd\mu_N\to\int\xi^kG\,d\xi$ for $k\le1$, for every $x$. In particular $\int F\,d\xi=\rho$, $\int\xi F\,d\xi=j=\rho u$, $\int\xi^2F\,d\xi=P$, $\int\xi(\xi^2F+G)d\xi=E$, and (5.4) becomes $\int\big((\xi-u)^2F+G\big)d\xi=(1+\delta)\rho T$. So $M$ is the Maxwellian built from the moments of $(F,G)$, and by (6.1) $\xi\partial_xF=M-F$, $\xi\partial_xG=\delta TM-G$ for $\xi\ne0$. Thus $(F,G)$ solves (4.1), and

(8.1) $\rho(0)=\bar\rho$.

**8.3. Entropy.** Since $(\rho,u,T)\in Q$, $ce^{-C\xi^2}\le M\le\Gamma$, so also $ce^{-C\xi^2}\le F\le\Gamma$; and $\delta T_*\le G/F\le\delta\Theta$. So $|\nabla\eta(F,G)|\le C(1+\xi^2)$, and we may differentiate under the integral sign: for $h(x)=\int\xi\,\eta(F,G)\,d\xi$ we get, as in Lemma 5.4,

(8.2) $\displaystyle h'(x)=-D(x),\qquad D=\int\big\langle\nabla\eta(M,\delta TM)-\nabla\eta(F,G),(M-F,\delta TM-G)\big\rangle d\xi\ge0,$

and $D(x)=0$ only if $(F,G)(x,\cdot)=(M,\delta TM)(x,\cdot)$. $h$ is bounded, so the limits $h(\pm\infty)$ exist.

**8.4. Limits at $\pm\infty$.** Let $x_n\to+\infty$ or $x_n\to-\infty$. The functions $(\rho,u,T)(x_n+\cdot)$ are bounded in $C^{1/2}$ with values in $Q$. As in 8.2 a subsequence of $(F,G)(x_n+\cdot,\cdot)$ converges locally uniformly to a solution $(F^\infty,G^\infty)$ of (4.1) with the same fluxes $(j,P,E)$ and the same bounds. By 8.3 and dominated convergence its entropy flux is $\lim h(x_n+x)$, a constant. So $D^\infty\equiv0$, i.e. $F^\infty=M^\infty$ and $G^\infty=\delta T^\infty M^\infty$ for all $x$. Then $\partial_xF^\infty=0$, and $(F^\infty,G^\infty)$ is a constant Maxwellian with fluxes $(j,P,E)$. By Lemma 4.1 it is $\mathsf M_-$ or $\mathsf M_+$, where $\mathsf M_\pm=(M_\pm,\delta T_\pm M_\pm)$, $M_\pm=\rho_\pm g_{u_\pm,T_\pm}$. The entropy fluxes of $\mathsf M_-$ and $\mathsf M_+$ are different, and the entropy flux of $(F^\infty,G^\infty)$ is $h(+\infty)$ (or $h(-\infty)$); so the limit does not depend on the sequence.

If $h(-\infty)=h(+\infty)$, then $D\equiv0$, and as above $(F,G)$ is a constant Maxwellian $\mathsf M_\pm$; but this contradicts (8.1). So $h(-\infty)>h(+\infty)$. By Lemma 4.1 $h(\mathsf M_-)>h(\mathsf M_+)$, hence
$$(F,G)(x,\cdot)\to\mathsf M_-\ (x\to-\infty),\qquad(F,G)(x,\cdot)\to\mathsf M_+\ (x\to+\infty),$$
locally uniformly in $\xi$. $\blacksquare$ (reduced system)

**8.5. The solution on $\mathbb R^d$.** For $\delta=d-1$ let $f$ be the function of 4.2. It solves (1) with $\nu\equiv1$, it is positive, depends on $v'$ only through $|v'|$, and $ce^{-C|v|^2}\le f\le Ce^{-c|v|^2}$. By 8.4 $(\rho,u,T)(x)\to(\rho_\pm,u_\pm,T_\pm)$ as $x\to\pm\infty$; so $M[f](x+z,v)\to M_\pm(v)$ locally uniformly in $(z,v)$, and by the formula in 4.2 $f(x,v)\to M_\pm(v)$ locally uniformly in $v$. With the Gaussian bound, $\sup_ve^{c'|v|^2}|f(x,v)-M_\pm(v)|\to0$ for every $c'<c$. For general $\nu$ use 4.1.

**8.6. Bounds.** $\rho\ge j^2/P$ and $0<u\le a$ are (5.3) (which holds for the limit). For the temperature let $\bar T=\sup_xT(x)\le\Theta$ and let $T_1=\frac1\rho\int(\xi-u)^2F\,d\xi=u(a-u)\le\frac{a^2}4$. By (6.1) $\frac1\rho\int G\,d\xi\le\delta\bar T\cdot\frac1\rho\int\!\int_0^\infty e^{-t}M(x-t\xi,\xi)\,dt\,d\xi=\delta\bar T$. So $(1+\delta)T(x)=T_1(x)+\frac1\rho\int G\,d\xi\le\frac{a^2}4+\delta\bar T$; taking the supremum, $\bar T\le\frac{a^2}4$. The entropy inequality in Theorem 1(b) is (8.2) for $\delta=d-1$ or, directly, the classical computation for $f$ (all integrals converge by 8.5).

**8.7. Smoothness for $\nu\equiv1$.** Let $m(x)=\int(1,\xi,|v|^2)f\,dv$. Claim: if $m\in C^k$ with bounded derivatives, $k\ge0$, then $m\in C^{k+1}$ with bounded derivatives. Let $f_k=\partial_x^kf=\int_0^\infty e^{-t}(\partial_x^kM)(x-t\xi,v)dt$. It has a bound $Ce^{-c|v|^2}$ and satisfies $\xi\partial_xf_k=\partial_x^kM-f_k$. As in 8.1 it follows that $\partial_x^km\in C^{1/2}$ with bounded norm, so $|\partial_x^kM(x,v)-\partial_x^kM(x',v)|\le C|x-x'|^{1/2}e^{-c|v|^2}$. So $|\partial_x^kM(x,v)-f_k(x,v)|\le\int_0^\infty e^{-t}|\partial_x^kM(x,v)-\partial_x^kM(x-t\xi,v)|dt\le C|\xi|^{1/2}e^{-c|v|^2}$, hence $|\partial_xf_k|\le C|\xi|^{-1/2}e^{-c|v|^2}$, which is integrable. So $\partial_x^km$ is $C^1$ with bounded derivative. By induction $m\in C^\infty$, all derivatives are bounded, and $f(x,v)=\int_0^\infty e^{-t}M(x-t\xi,v)dt$ is $C^\infty$ on $\mathbb R\times\mathbb R^d$. This completes the proof of Theorem 1. $\blacksquare$

---

## 9. Finite velocity models (Theorems 3 and 4)

Notation of Section 1. $\mathcal K_J=\{f\in[0,\infty)^V:\sum\xi_if_i\varphi_i=J\}$ is compact, because the function $\xi$ is in the span of $\varphi$, so $\sum\xi_i^2f_i$ is fixed by $J$. $\mathcal C^\circ=\{\sum g_i\varphi_i:g_i>0\}$ is an open convex cone in $\mathbb R^m$, and "$J$ admissible" means $J\in\mathcal C^\circ$.

**9.1. Maxwellian of $f\in\mathcal K_J$.** *Let $J\in\mathcal C^\circ$ and $f\in\mathcal K_J$. Then $\mathsf m=\sum f_i\varphi_i\in\mathcal C^\circ$, and there is exactly one $\alpha\in\mathbb R^m$ with $\sum e^{\alpha\cdot\varphi_i}\varphi_i=\mathsf m$; it is a $C^\infty$ function of $f$.*
Suppose $\mathsf m\notin\mathcal C^\circ$. By separation there is $b\ne0$ with $b\cdot\mathsf m\le0$ and $b\cdot\varphi_i\ge0$ for all $i$, not all of these numbers $0$. So $f_i=0$ whenever $b\cdot\varphi_i>0$, and $b\cdot J=\sum\xi_if_i\,b\cdot\varphi_i=0$. But $b\cdot J=\sum g_i\,b\cdot\varphi_i>0$. Contradiction. For $\mathsf m\in\mathcal C^\circ$ the function $\alpha\mapsto\sum e^{\alpha\cdot\varphi_i}-\alpha\cdot\mathsf m$ is strictly convex, and it tends to $+\infty$ along every ray $t\beta$: if $\beta\cdot\varphi_i>0$ for some $i$ because of the exponential, otherwise because $\beta\cdot\mathsf m<0$. So it has exactly one critical point; smoothness follows from the implicit function theorem.

This is the place where positivity comes for free: *for the BGK term no component can vanish on a bounded orbit.*

**9.2. Proof of Theorem 3.** Take $K=V$, $\mathcal N=M[f]-f$. (3.1), (3.2) hold. For $f>0$
$$\nabla h\cdot X=\sum(M_i-f_i)\log f_i=-\sum(M_i-f_i)(\log M_i-\log f_i)\le0,$$
because $\log M_i=\alpha\cdot\varphi_i$; equality only for $f=M[f]$. The rest points in $\mathcal K_J$ are the Maxwellians with flux $J$. *Hyperbolicity:* with $\langle Y,Y'\rangle=\sum Y_iY_i'/M_i$ and $\mathcal T=\{(M_i\,b\cdot\varphi_i)_i\}$ the linearized equation at $M$ is $\xi Y'=\Pi Y-Y$ on $\{Y:\sum\xi_iY_i\varphi_i=0\}$, $\Pi$ the orthogonal projection onto $\mathcal T$. As in the proof of Lemma 5.4 an eigenvalue on the imaginary axis gives $Y\in\mathcal T$, $Y=(M_ib\cdot\varphi_i)$ with $\sum\xi_iM_i(b\cdot\varphi_i)\varphi_i=0$, $b\ne0$; this is excluded if $M$ is nondegenerate. Theorem 2 gives all claims. If there are velocities $v_i$ with $\xi_i=0$, the equation for them is $f_i=M_i[f]$. Then $\sum_{\xi_i\ne0}(M_i-f_i)\varphi_i=0$, so $M[f]$ is determined by the components with $\xi_i\neq0$ alone (we assume that the corresponding $\varphi_i$ span $\mathbb R^m$); solve the system for these and put $f_i=M_i[f]$ for the others. $\square$

**9.3. Proof of Theorem 4.** For $\kappa>0$ let $\mathcal N^\kappa=Q(f)+\kappa(M[f]-f)$. If $f\in\mathcal K_J$ and $f_i=0$, then $\mathcal N_i^\kappa\ge\kappa M_i[f]>0$. For $f>0$
$$\sum Q_i(f)\log f_i=-\frac14\sum_{i,j,k,l}\Gamma_{ij}^{kl}(f_kf_l-f_if_j)\log\frac{f_kf_l}{f_if_j}\le0,$$
so $\nabla h\cdot X\le\kappa\sum(M_i-f_i)\log f_i\le0$ with equality only for $f=M[f]$. Since $Q(M)=0$, the rest points of the $\kappa$-system in $\mathcal K_J$ are again $M_-$ and $M_+$. The linearization at $M_\pm$ is $\xi Y'=-\mathcal LY-\kappa(Y-\Pi Y)$ with $\mathcal L$ symmetric and nonnegative for $\langle\cdot,\cdot\rangle$; an eigenvalue $i\omega$ gives $\Pi Y=Y$ as before, so the nondegenerate one of $M_\pm$ is hyperbolic. By Theorem 2 $h(M_-)>h(M_+)$ and there is a solution $f^\kappa>0$ in $\mathcal K_J$ from $M_-$ to $M_+$.
Fix $c\in(h(M_+),h(M_-))$ and shift so that $h(f^\kappa(0))=c$. $\mathcal K_J$ is compact and $f^\kappa$ is uniformly Lipschitz; for $\kappa\to0$ along a subsequence $f^\kappa\to f$ locally uniformly, $\xi_if_i'=Q_i(f)$, $f(x)\in\mathcal K_J$. The function $h$ is continuous on $\mathcal K_J$ ($0\log0=0$), so $h(f(0))=c$ and $h(f(x))$ is nonincreasing with values in $[h(M_+),h(M_-)]$.

*(P) If $g:\mathbb R\to\mathcal K_J$ is a solution of $\xi_ig_i'=Q_i(g)$, then for each $i$ either $g_i>0$ on $\mathbb R$ or $g_i\equiv0$.* Write $Q_i=G_i-L_ig_i$ with $G_i,L_i\ge0$. If $\xi_i>0$ and $g_i(x_1)=0$, then $0=g_i(x_1)\ge e^{-C(x_1-y)}g_i(y)$ for $y\le x_1$, so $g_i=0$ on $(-\infty,x_1]$, and $g_i\equiv0$ because solutions are real analytic. The case $\xi_i<0$ is symmetric.

*(Q) If moreover $h(g(x))$ is constant, then $Q(g)=0$.* Let $A=\{i:g_i>0\}$. For $i\notin A$ we have $G_i\equiv0$, so $\Gamma_{ij}^{kl}=0$ if $k,l\in A$ and $i\notin A$ (for every $j$). Hence in $\frac{d}{dx}h(g)=\sum_{i\in A}Q_i(g)\log g_i$ only collisions with $i,j,k,l\in A$ contribute, and it is $-\frac14\sum_A\Gamma_{ij}^{kl}(g_kg_l-g_ig_j)\log\frac{g_kg_l}{g_ig_j}$. It vanishes only if $g_kg_l=g_ig_j$ for all these collisions, and then $Q(g)=0$ (all other terms of $Q(g)$ are $0$).

The $\omega$-limit set of $f$ consists of solutions $g$ in $\mathcal K_J$ with $h(g)$ constant, so by (Q) of equilibria with $h(M_+)\le h(g)\le c$. By (E) they have no zero component. Then $\log g$ is a collision invariant, so $g$ is a Maxwellian with flux $J$, and $h(g)\le c<h(M_-)$ gives $g=M_+$. In the same way $f(x)\to M_-$ as $x\to-\infty$. By (P) $f>0$.
*The last claim.* If $f\in\mathcal K_J$, $Q(f)=0$ and $A=\{f_i>0\}\ne V$, then $A$ is closed under collisions (from $0=Q_i(f)\geq\Gamma_{ij}^{kl}f_kf_l$ for $i\notin A$), and $J=\sum_{i\in A}\xi_if_i\varphi_i$ lies in the proper subspace spanned by $\varphi_i$, $i\in A$. There are finitely many sets $A$. $\square$

**9.4. Remarks.** 1. *A correction of the first plan.* It is not true in general that nonnegative nontrivial solutions of a normal discrete Boltzmann equation are strictly positive: every single velocity, and every pair of velocities that has no other pair with the same sum and the same energy, is a proper closed set $A$, and Maxwellians on $A$ are boundary equilibria for the corresponding $J$. This is why (E) is there. If (E) fails, the proof still gives for every $c\in(h(M_+),h(M_-))$ a solution or a boundary equilibrium on the level $h=c$; the profile may break into a chain $M_-\to E\to M_+$.
2. *Lattices.* Let $V_N=\{(i+\frac12)/N\}^d\cap(-N,N)^d$ and let $J=(j,P,0,E)$ be the flux (of $1,\xi,v',|v|^2$) of the shock of Theorem 1. For $N$ large there are exactly two Maxwellians on $V_N$ with flux $J$, they are nondegenerate, and Theorem 3 applies: the lattice BGK model has the shock profile. (A Maxwellian on $V_N$ is a product of discrete Gaussians with the same parameter $\kappa=1/T\in\mathbb R$; $\sum\xi_iM_iv_i'=0$ and $j\ne0$ make the factors in the transverse directions symmetric. By (5.3) the longitudinal variance is at most $a^2/4$, so $0<T<\Theta$ for large $N$ by monotonicity, and the proofs of Lemmas 6.1, 6.2, 6.3 for constant orbits and of Lemma 7.1 apply, with $\delta T$ replaced by the transverse energy $\int|\zeta|^2$ of the discrete Gaussians, which converges to $(d-1)T$ and is at most $C(T+\varepsilon^2)$.)
3. For weak shocks of discrete velocity models see Bose–Illner–Ukai and Bernhoff–Bobylev (Section 11); the count $\dim W^u(M)=n^--k^-$, $\dim W^s(M)=n^+-k^+$ ($n^\pm$ = number of the $i$ with $\xi_i\gtrless0$, $(k^+,k^-)$ the signature of $\sum\xi_iM_i\varphi_i\otimes\varphi_i$) is theirs; it is not needed here.

---

## 10. Bearing on the question of the sheet, and what stays open

The question asks for shock profiles of the *Boltzmann* equation (hard spheres or hard cut-off potentials) at every Mach number, and for a description of their structure. Theorem 1 answers it completely (existence) for the BGK collision term, the standard model with the same conservation laws, the same Maxwellians, the same jump conditions and the H-theorem, with genuine continuous velocities. For the Boltzmann collision term nothing is claimed for strong shocks. The parts of the proof and what happens to them:

| step | BGK | Boltzmann, hard spheres |
|---|---|---|
| nonnegative states with given fluxes, exit set | Section 3, 5 | same (finite velocity sets), but boundary equilibria exist (9.4) |
| $\sup T<\infty$ | maximum principle for $\int\lvert v'\rvert^2f/\rho$ along free flights | *missing.* The gain term does not factorize in $\xi$ and $v'$; the momentum flux $P$ controls the energy only on average over a mean free path |
| tail of the energy flux $\int\xi\lvert v\rvert^2f$ | Gaussian comparison (Lemma 6.1) | *missing* without the bound for $T$; with it one could use moment production for hard spheres |
| $\rho T\ge c>0$ | identity (6.2) and the tail estimate | follows in the same way from the tail estimate |
| $\sup\rho<\infty$ | Proposition 6.3; uses $M\le C\rho^{3/2}$ for slow particles and $D\ge$ relative entropy | *missing.* The entropy production of the Boltzmann operator does not control the relative entropy uniformly, and there is no pointwise bound for the gain near $\xi=0$ |
| limit in the collision term | strong compactness of $(\rho,u,T)$ | weak compactness by entropy production and averaging lemmas |

So for the Boltzmann equation the first missing estimate is a bound, uniform in the approximation, for the transverse energy $\int|v'|^2f\,dv$ and for the density of the particles with small $|\xi|$, in terms of the three fluxes and the total entropy production.

*Structure.* For BGK we get the bounds (c) of Theorem 1. In particular the temperature never exceeds $\frac14\big(u_-+\frac{T_-}{u_-}\big)^2$; for infinite Mach number and $d=3$ this is $\frac43T_+$. So the overshoot of the temperature, if there is one, is at most one third. We do not know whether $\rho$ is monotone.

---

## 11. Literature

Searches (22 December 2026, web and arXiv): existence of shock profiles for the BGK equation at large or arbitrary Mach number; for discrete velocity models at every amplitude; Conley index for kinetic models; large-amplitude relaxation profiles; stationary BGK and Boltzmann equations in a slab.

*Boltzmann equation, weak shocks.* R. Caflisch, B. Nicolaenko, Comm. Math. Phys. 86 (1982) 161–194; T.-P. Liu, S.-H. Yu, Comm. Math. Phys. 246 (2004) 133–179; G. Métivier, K. Zumbrun, Kinet. Relat. Models 2 (2009); A. Pogan, K. Zumbrun, J. Differential Equations 264 (2018); non-cutoff and Landau: arXiv:2411.00971, arXiv:2402.01581. That profiles of large amplitude are open is said, e.g., in A. Pogan, K. Zumbrun, arXiv:1607.03028, Section 1.3 ("one of the fundamental open problems in the theory"), and in F. Nazarov, K. Zumbrun, Kinet. Relat. Models 15 (2022) 729–752.

*Every amplitude, before this note:* Broadwell model (R. Caflisch, Comm. Pure Appl. Math. 32 (1979) 521–554, explicit solutions); kinetic models of *scalar* conservation laws (F. Golse 1998; C. Cuesta, C. Schmeiser 2007). The review of C. Cuesta, S. Hittmeir, C. Schmeiser, "Kinetic shock profiles for nonlinear hyperbolic conservation laws" says: "For systems of nonlinear conservation laws only results for small amplitude shock waves are available."

*BGK equation and shocks.* Numerical: H. Liepmann, R. Narasimha, M. Chahine, Phys. Fluids 5 (1962) 1313–1324, and many later papers. L. Holway, "Existence of kinetic theory solutions to the shock structure problem", Phys. Fluids 7 (1964) 911–913, is about the convergence of Grad's moment expansion at large Mach number (see W. Weiss, Phys. Fluids 8 (1996) 1689–1690, and arXiv:1909.06157), not about existence for the kinetic equation. A. Kh. Khachatryan, Kh. A. Khachatryan, "Solvability of a nonlinear model Boltzmann equation in the problem of a plane shock wave", Theoret. and Math. Phys. 189 (2016) 1609–1623, study the integral equations of the BGK shock. They say in the introduction that the problem of the shock structure has not been solved so far, and they construct an approximate solution: outside an interval $[-r,r]$ the unknowns are replaced by constants, in the equation for $T$ the velocity is frozen, and the resulting *decoupled* scalar equations are solved (Theorems 1–4 there); the coupled system on the line is not treated. Stationary BGK equation in a slab with large boundary data: S. Ukai, Transport Theory Statist. Phys. 21 (1992) 487–500, and later papers; there the lower bound for the energy at fixed fluxes plays a role similar to Lemma 6.2.

*Discrete velocity models.* R. Gatignol, Phys. Fluids 18 (1975) 153–161 (six coplanar velocities); C. Bose, R. Illner, S. Ukai, Transport Theory Statist. Phys. 27 (1998) 35–66, and N. Bernhoff, A. Bobylev, Commun. Math. Sci. 5 (2007) 815–832: weak shocks for general models, dimensions of the stable and unstable manifolds. B. Kaźmierczak, K. Piechór, Math. Comput. Modelling 31 (2000), no. 13, 77–92 (Part I) and Part II (2002): Conley index for a four-velocity model of a van der Waals gas. H. Cornille (1991) and others: explicit special solutions.

*Method.* Existence of shock structure by index and isolating blocks: C. Conley, J. Smoller; D. Gilbarg (1951) for the Navier–Stokes profile. T. Ważewski's principle and C. Conley, "Isolated invariant sets and the Morse index", CBMS 38 (1978).

*Verdict.* Theorem 1: NEW AS FAR AS WE CAN TELL. Theorems 3 and 4 (every amplitude, general models): NEW AS FAR AS WE CAN TELL; the count of dimensions and the weak case are known. Theorem 2: the index argument is standard; the computation of the exit set by visibility from a point of the flux leaf, without continuation, was not found.

---

## 12. Steps that an auditor should attack hardest

1. Section 3.2–3.5: the visibility argument, (3.4), the splitting (3.5) under the assumption that $M$ is not connected, and the claim $\Phi^{-1}(0)=A$ near $A$.
2. Lemma 5.3 and Lemma 5.4: that $T<\Theta$ on the whole polytope and that (5.5) keeps $0\le G\le\delta\Theta F$.
3. Lemma 6.1: it must not use a bound for $\rho$. Lemma 6.2: the sign of the part $\xi<0$.
4. Proposition 6.3: the choice $r_0\sim R^{-1/2}$, the point $x_1$, the use of the entropy production (6.3), and uniformity in $N$ in the regime $T\lesssim\varepsilon^2$, where the discrete Gaussians are not close to Gaussians.
5. Lemma 7.1: no spurious Maxwellians in $\mathcal K_N$ for large $N$.
6. Section 8.4: the limit is not constant because of (8.1).

## 13. Proposed text for the sheet (LaTeX)

```latex
\paragraph{Known results and partial progress.}
For the BGK model of the Boltzmann equation the question has a positive answer.

\begin{theorem}
Let $d\ge1$, let $\nu(\rho,u,T)>0$ be continuous, and let $M_-$, $M_+$ be Maxwellians on $\mathbb R^d$ whose
parameters satisfy the jump conditions, with $u_->0$ and $u_-^2>\frac{d+2}dT_-$. Then the equation
$v_1\partial_xf=\nu(\rho,u,T)\,(M[f]-f)$ has a solution $f>0$ on $\mathbb R\times\mathbb R^d$ with
$f(x,\cdot)\to M_\pm$ as $x\to\pm\infty$. There is no restriction on the Mach number. Moreover
$T(x)\le\frac14\bigl(u_-+T_-/u_-\bigr)^2$ for all $x$.
\end{theorem}

\emph{Idea of the proof.} The equation is discretized in $v_1$ so that the fluxes of mass, momentum and energy are
conserved. For fixed fluxes the nonnegative states form a compact polytope. The flow leaves it exactly through the facets
that are visible from a point of the flux space, so the exit set is a deformation retract of the polytope, and by an
index argument the two Maxwellians must be joined by an orbit, without any smallness. The temperature is bounded by a
maximum principle for the transverse temperature, the pressure is bounded below by the flux of energy, and the density is
bounded above by the entropy production near a point of maximal density. These bounds do not depend on the
discretization.

The same index argument gives shock profiles of every amplitude for discrete velocity models with the BGK collision term,
and for the discrete Boltzmann equation if no boundary equilibrium has an entropy flux between those of the two Maxwellians.

\emph{What remains.} Existence for the Boltzmann equation (hard spheres, hard cut-off potentials) at large Mach number.
Missing are bounds for the energy of the transverse motion and for the density of slow particles in terms of the fluxes and
of the entropy production.
```

Bibliography for the sheet: the entries of Section 11 (Caflisch 1979; Caflisch–Nicolaenko 1982; Cuesta–Hittmeir–Schmeiser; Bose–Illner–Ukai 1998; Bernhoff–Bobylev 2007; Kaźmierczak–Piechór 2000; Ukai 1992; Khachatryan–Khachatryan 2016).

---

## Errata after the audit

*Added on 22 December 2026, 04:58 PT. The version that was audited and is quoted in the reports has the md5 b511e44d9949eb1b91339e7752fcdb05; nothing above this line was changed.*

The hostile audit (`audit_hostile_A.md`, 04:55 PT) and the blind reconstruction of level 1 (`blind_reconstruction_A.md`, 04:45 PT; another proof of Theorem 1) confirm Theorems 1–4. No step of a proof changes. The status line at the top ("audit and blind reconstruction pending") is superseded: the results are **verified**. F1–F6 are the numbers of the audit.

1. **F1 (8.6, last sentence; proof of Theorem 1(b)).** (8.2) is the inequality for the entropy $\eta$ of the reduced pair $(F,G)$, which is not the entropy of $f$. The proof of (b) is the direct computation: by 8.5 all integrals converge and one may differentiate under the integral sign; $\log M[f]$ is a combination of $1,\xi,|v|^2$, so
$$\frac d{dx}\int\xi f\log f\,dv=\int(M[f]-f)\log f\,dv=-\int(M[f]-f)\log\frac{M[f]}f\,dv\le0 .$$
If the entropy flux were constant, then $f=M[f]$ for all $x$, hence $\partial_xf=0$, a contradiction. For general $\nu$ multiply by $\nu$.
2. **F2 (Theorem 3, last sentence).** "Velocities with $\xi_i=0$ may be added without any change" holds if the vectors $\varphi_i$ with $\xi_i\ne0$ span $\mathbb R^m$ and satisfy the other hypotheses by themselves (as said in 9.2).
3. **F3 (header; `MAIN_READY.txt`).** Read "under an explicit sufficient condition on boundary equilibria" instead of "under an exact condition on boundary equilibria". It is not proved that (E) is necessary.
4. **F4 (Section 11, "Every amplitude, before this note"; `MAIN_READY.txt`).** Shock structures of every strength were known not only for the Broadwell model but for some models with few velocities, for which the system can be integrated: J. E. Broadwell, Phys. Fluids 7 (1964) 1243–1247 (infinite Mach number); R. Gatignol, Phys. Fluids 18 (1975) 153–161 (six coplanar velocities); R. Caflisch 1979; N. Bernhoff, Int. J. Differ. Equ. 2016, 5801728.
5. **F5 (Section 13).** Read "the existence question has a positive answer for the BGK model" instead of "the question has a positive answer". The sheet uses the wording of Section 6 of the audit.
6. **F6 (5.1).** $N$ is an integer (used for the reflection $\xi\mapsto2w_0-\xi$ in Lemma 5.2).

*Remark 2 in 9.4 (lattices)* is only sketched; a short direct argument is in Section 3 of the audit. It is not on the sheet.
