Curated by Paata Ivanisvili

# N114: the lower planar bound in (P)

22 December 2026. Notation of `PLANAR_INTERFACE.md`, version 2 (11:22 PT), and `Q_CHECK.md`, Section 1. Program: `code_PL/`. For $\mu>0$ let $\mathcal S_\mu(\rho_0)$ be the class $\mathcal S(\rho_0)$ of the interface file with $\mu_*=\mu$.

> **Theorem PL.**
> (a) $a(S)\ge L_{56}(\rho_0)-0.06$ for all $\rho_0\in[0.56,M_*]$ and $S\in\mathcal S_{0.56}(\rho_0)$, where $L_{56}$ is the linear interpolation of `code_Q2/lower_target_56.txt`.
> (b) $a(S)\ge L(\rho_0)$ for all $\rho_0\in[0.62,M_*]$ and $S\in\mathcal S_{0.62}(\rho_0)$, where $L$ is the function of `PLANAR_INTERFACE.md` (linear interpolation of $L_{\rm table}$ minus $0.02$).

(a) contains the statement (P-lower) of `Q_CHECK.md` ($L_{56}-0.10$), with a room of $0.04$; it does not need Lemma M. In (a) the inequality for the certificates 56c and 56d is strict with a uniform gap ($0.02$ and $0.04$), as Theorem 9 of the note requires.

**Status.** Sections 1 to 5 are a complete proof that Theorem PL follows from a finite computation. The computation was made in double precision with explicit bounds for all discretization errors; the rounding errors are estimated in Section 6. All cells were accepted: 291 of 291 for (a), 452 of 452 for (b).
One author. A second reader of Sections 1 to 6 and of the program is needed. (Another author has run the program with a table of his own for $\mu_*=0.56$, `Q_CHECK.md`, Section 1; this is no check of the proof.)

The proof does not use Lemma 4 of `NOTE_A4.md`. The last sentence of that lemma (an extra point $P$) is not correct as it stands, see the remark after Proposition 2.

## 1. Set-up

Coordinates $(z,s)$, $A_0=(0,\rho_0)$. The angle $r$ is measured from the $s$-axis, so the point with radius $x$ and angle $r$ is $x\,u(r)$, $u(r)=(\sin r,\cos r)$. For vectors $a,b$ let $a\times b=a_sb_z-a_zb_s$; it is positive if $b$ has the larger angle (difference less than $\pi$).

Since $S=-S$, the part $\Gamma$ of $S$ in $\{z\ge0\}$ is a convex arc from $A_0$ to $-A_0$ of length $\pi$, and
$$a(S)=\int_0^\pi\frac{\rho_S(r)-\rho_0}{\sin r}\,dr=:a(\Gamma).$$
For $\lambda>0$ let $F_\lambda(\Gamma)=\lambda|\Gamma|-a(\Gamma)$. Then $a(S)=\lambda\pi-F_\lambda(\Gamma)$, so upper bounds for $F_\lambda$ are needed.

**Polygonal arcs.** For the arc $A_0,V_1,\dots,V_k,-A_0$ with $V_j=(z_j,s_j)$, $z_j>0$, and increasing angles,
$$a=\rho_0\ln\frac{z_1}{2\rho_0}+\sum_{j<k}I(V_j,V_{j+1})+\rho_0\ln\frac{z_k}{2\rho_0},\qquad I(V,V')=(V\times V')\int_0^1\frac{du}{(1-u)z+uz'} .\tag{1.1}$$
($I(V,V')=\int\rho\,dr/\sin r$ over the edge; compare 6.3 of the note.)

**What we use about $S$.** Let $R=\max\rho_S=|V^*|$, $V^*\in S$. By symmetry ($S=-S$, and the reflection $s\mapsto-s$ does not change $a(S)$) we may assume $V^*=R\,u(r^*)$ with $0\le r^*\le\frac\pi2$. Let $w=r^*+\frac\pi2$.
- (a) $\max(1,\rho_0)\le R\le M_*$ (a convex curve in the disc of radius $R$ has length at most $2\pi R$).
- (b) $\rho_S(w)\ge\max(\beta(R),\mu_*)$ by (6.1) for $V=V^*$. Let $0<\beta'\le\max(\beta(R),\mu_*)$ and $P=\beta'u(w)$. So $\Gamma$ passes above $P$ (its radius at the angle $w$ is at least $\beta'$). The point $W=\rho_S(w)u(w)$ satisfies $(\ast)$ below, hence also $P$.
  *$\beta$ is increasing:* with $\alpha-\sin\alpha=\frac\pi2(1-\frac1b)$ we have $\frac{d}{db}(b\cos\alpha)=\cos\alpha-\frac\pi{2b}\cot\frac\alpha2\le0$ for $1\le b\le\frac\pi2$, $0<\alpha\le\frac\pi2$, and $b(\nu)$ is decreasing.
- (c) Let $s=\rho_0+tz$ be a supporting line at $A_0$; then $S$ lies between the lines $s=\pm\rho_0+tz$. The distance of the line from $0$ is at least $\mu_*$, so $|t|\le t_m:=(\rho_0^2/\mu_*^2-1)^{1/2}$. If $r^*>0$, then $V^*$ is below the line, so $t\ge(R\cos r^*-\rho_0)/(R\sin r^*)\ge-1$, because $R(\cos r^*+\sin r^*)\ge R\ge\rho_0$. If $r^*=0$, then $R=\rho_0$ and we take $t=0$. Hence all points of $\Gamma$ satisfy
$$(\ast)\ s\ge-\rho_0-z,\qquad(\ast\ast)\ s\le\rho_0+t_mz .$$
- (d) $-W$ and $V^*$ belong to $S$ and $A_0\in\partial S$ lies between their directions. So $A_0$ is not below the chord from $-W$ to $V^*$, nor below the chord from $-P$ to $V^*$. Hence $\frac1{\rho_0}\le\frac{\sin r^*}{\beta'}+\frac{\cos r^*}R$.

## 2. Convexity

For $V$ with neighbours $V_-,V_+$ let $e_1=V-V_-$, $e_2=V_+-V$ and
$$P_\mp=\int_0^1\frac{u\,du}{(1-u)z_\mp+uz},\qquad Q_\mp=\int_0^1\frac{u^2du}{((1-u)z_\mp+uz)^2},\qquad z=z(V),\ z_\mp=z(V_\mp).$$
We have $\frac u{(1-u)z_\mp+uz}\le\frac1z$, so $P_\mp\le\frac1z$ and $Q_\mp\le\frac{P_\mp}z$; also $Q_\mp\le\int_0^1\frac{du}{((1-u)z_\mp+uz)^2}=\frac1{zz_\mp}$.

**Lemma 1.** Let $V$ move and let the other vertices be fixed.
1. *(lines)* On $V+\tau d$: $-a'=-[(d\times e_1)P_-+(d\times e_2)P_+]$ and $-a''=d_z[(d\times e_1)Q_-+(d\times e_2)Q_+]$. This includes the neighbours $\pm A_0$ (with $z_\mp=0$).
2. *(radial moves)* $-a$ is convex in $|V|$; for a radial move each term $-I(V_-,V)$, $-I(V,V_+)$ is convex.
3. *(angular moves)* On $V=|V|u(r)$ with $|V|$ fixed, $-a''=T_-+T_+$ with
$T_-=|V||V_-|\sin(r-r_-)P_--|V|^2\cos r\,(|V|-|V_-|\cos(r-r_-))Q_-$,
$T_+=|V||V_+|\sin(r_+-r)P_++|V|^2\cos r\,(|V|-|V_+|\cos(r_+-r))Q_+$, and
$$T_-\ge\frac1{\sin^2r}\min(0,s_--s),\qquad T_+\ge\frac1{\sin^2r}\min(0,s-s_+).\tag{2.1}$$
4. The length is convex on lines, strictly unless $d$ is parallel to both edges. For the distance $\ell$ of $|V|u(r)$ from a fixed point, $\ell''\ge-\ell/4$ (derivatives in $r$).
5. For fixed angles, $F_\lambda$ is convex in $\rho_0$, and convex in the common radius of any set of vertices.

*Proof.* 1: differentiate (1.1); for the neighbour $A_0$ take the limit $z_-\to0$. 2: here $d=V/|V|$ and $\frac{d^2}{d\tau^2}I(V_-,V)=2d_z(V_-\times d)\int_0^1\frac u{z(u)^3}\big(uz-z(u)\big)du\le0$, $z(u)=(1-u)z_-+uz$. 3: the formula is 1 with $d=(|V|\cos r,-|V|\sin r)$ plus the term of the acceleration $-V$. If the second summand of $T_-$ is negative, insert $Q_-\le P_-/(|V|\sin r)$; the sum becomes $\frac{|V|P_-}{\sin r}\big[|V_-|\cos r_--|V|\cos r\big]$, and $P_-\le\frac1{|V|\sin r}$. The same for $T_+$.
4: with the foot of the perpendicular from $0$ to the line, $\ell''=-\ell_a\ell_b/\ell$ where $\ell_a+\ell_b=\ell$. 5: $x\ln x$ is convex, $-\ln$ is convex, $I$ is homogeneous of degree $1$ in a common factor of $V,V'$; for one of the two endpoints use 2. ∎

## 3. The extremal arcs

Fix $\rho_0,R,r^*,\beta'$ as in Section 1 and $\lambda>0$. Let $\mathcal K$ be the set of arcs $\mathcal C$ from $A_0$ to $-A_0$ in $\{z\ge0,\ |x|\le R\}$ that are convex polygonal arcs with at most $N$ vertices, contain $V^*$, pass above $P$, and satisfy $(\ast)$, $(\ast\ast)$. Inscribed polygons of $\Gamma$ (with $V^*$ and the point of $\Gamma$ at the angle $w$ among the vertices) belong to $\mathcal K$ and their values of $F_\lambda$ converge to $F_\lambda(\Gamma)$. By $(\ast)$ and $(\ast\ast)$ the set $\mathcal K$ is compact and $F_\lambda$ is continuous on it: near $r=0$ and $r=\pi$ the quotient $(\rho-\rho_0)/\sin r$ is bounded uniformly.

**Proposition 2.** The maximum of $F_\lambda$ over $\mathcal K$ is at most the supremum of $F_\lambda$ over arcs of the following types. "Circle vertex" means a vertex with $|V|=R$; $V^*$ is always one of them (or $V^*=A_0$).
- (A) All vertices are circle vertices, and the arc passes above $P$.
- (B) The vertices are circle vertices and $P$, and the arc is convex at $P$.
- (C) $\dots,U,P,V,-A_0$ with circle vertices up to $U$ ($U=A_0$ is possible if $V^*=A_0$) and $V=(\zeta,-\rho_0-\zeta)$, where $\zeta$ is any number that is not smaller than the parameter $\zeta_U>0$ of the point where the line from $U$ through $P$ meets the line $s=-\rho_0-z$; this type occurs only if this point exists in the disc and $P$ is above the chord from $U$ to $-A_0$.

If the chord from $V^*$ to $-A_0$ passes above $P$, then only type (A) without the condition at $P$ occurs.

*Proof.* Let $\mathcal C$ be a maximizer and let $V\ne V^*$ be a corner of $\mathcal C$ with $|V|<R$ ("free corner").

*Step 1.* $V=P$, or $P$ lies in the interior of an edge at $V$. Suppose not. If $V$ is not on the two lines of $(\ast)$, $(\ast\ast)$, then small radial moves of $V$ in both directions stay in $\mathcal K$, and $F_\lambda$ is strictly convex along them (Lemma 1); this contradicts maximality. If $V$ is on the line $s=\rho_0+t_mz$, then the edge from $A_0$ to $V$ lies on this line, $V$ and its other neighbour come before or at $V^*$, so $P$ is not on an edge at $V$ (if $V^*=A_0$, this line has no other points in the disc), and small moves of $V$ along the line are possible in both directions. Here $d_z>0$, $d\times e_1=0$, $d\times e_2>0$, so $F_\lambda$ is strictly convex: contradiction (this case is excluded for good). If $V$ is on the line $s=-\rho_0-z$, then the edge from $V$ to $-A_0$ lies on it, and the same argument applies.

So if $P$ is a corner, or if $P$ is not on an edge with a free endpoint, then $\mathcal C$ is of type (A) or (B). In the other case let $E$ be the edge with $P$ in its interior, with the endpoints $U_1,U_2$, $z(U_1)\ge z(P)\ge z(U_2)$. ($z(P)>0$, because for $r^*=\frac\pi2$ the condition at $P$ is void.)

*Step 2.* $U_1$ is a circle vertex or on the line $s=-\rho_0-z$. Otherwise move $U_1$ along the line of $E$, in both directions. $P$ stays on the edge. With $d$ pointing from $P$ to $U_1$ we have $d_z\ge0$, the cross product with $E$ is $0$, and the one with the other edge at $U_1$ is positive. So $F_\lambda$ is strictly convex: contradiction.

*Step 3.* $U_2$ is a circle vertex, or $U_2=A_0=V^*$, or $U_2$ is on the line $s=-\rho_0-z$. Suppose not. Again $U_2$ may be moved along the line of $E$ in both directions. Let $d$ be the unit vector from $P$ to $U_2$, let $Y$ be the other neighbour of $U_2$, $e=Y-U_2$, $\omega\in(0,\pi)$ the angle between $d$ and $e$, $z=z(U_2)$. If $d_z=0$, then $F_\lambda$ is strictly convex, so $d_z<0$. Consider first the case that $U_2$ comes after $P$. By Lemma 1 the conditions for a maximum are
$$\lambda(1-\cos\omega)=|e|\sin\omega\,P_Y,\qquad\lambda\frac{\sin^2\omega}{|e|}\le|d_z||e|\sin\omega\,Q_Y,\qquad Q_Y\le P_Y/z .$$
Together they give $(1+\cos\omega)\,z\le|d_z||e|$. Let $\theta_1,\theta_2=\theta_1+\omega$ be the angles of $d$ and $e$ with the direction $(0,-1)$, measured clockwise: $d=-(\sin\theta_1,\cos\theta_1)$, $e=-|e|(\sin\theta_2,\cos\theta_2)$. Along a convex arc $z$ is concave, so $z$ continues to decrease and $\theta_2<\pi$; and $z-|e|\sin\theta_2=z(Y)\ge0$. Hence $(1+\cos\omega)\sin\theta_2\le\sin\theta_1=\sin\theta_2\cos\omega-\cos\theta_2\sin\omega$, that is, $\sin\theta_2\le-\cos\theta_2\sin\omega\le-\cos\theta_2$ and $\theta_2\ge\frac{3\pi}4$. So
$$s(Y)-s(U_2)\ge z(U_2)-z(Y)>0.\tag{3.1}$$
$Y$ is not a circle vertex: if $s(U_2)\ge0$, or if $s(U_2)<0\le s(Y)$, then (3.1) contradicts that $Y$ has the larger angle; if $s(U_2),s(Y)<0$, then $|Y|<|U_2|<R$. $Y$ is not a free corner by Step 1 ($P$ is only on the edge $E$). So $Y=-A_0$, and (3.1) says $s(U_2)\le-\rho_0-z(U_2)$. By $(\ast)$, $U_2$ is on the line $s=-\rho_0-z$: contradiction.
If $U_2$ comes before $P$, reflect $s\mapsto-s$: then (3.1) becomes $s(U_2)-s(Y)\ge z(U_2)-z(Y)>0$, which is impossible for a circle vertex $Y$ with the smaller angle, by the same comparison. $Y=A_0$ is possible only if $V^*=A_0$, since $V^*$ comes before $P$ and $U_2\ne V^*$; then $|Y|=R$, and the comparison applies again.

*Step 4.* So either both endpoints of $E$ are circle vertices (or $A_0=V^*$), and $\mathcal C$ is of type (A), or one endpoint $V$ is on the line $s=-\rho_0-z$. Then $V=(\zeta_U,-\rho_0-\zeta_U)$ is the last corner, and the other endpoint $U$ of $E$ is as in (C). Insert $P$ as a vertex. For fixed $U,P$ the function $\zeta\mapsto F_\lambda(\dots,U,P,(\zeta,-\rho_0-\zeta),-A_0)$ is convex: $d=(1,-1)/\sqrt2$, $d\times e_2=0$, $d\times e_1=(z_P+\rho_0+s_P)/\sqrt2\ge0$ by $(\ast)$. For $\zeta\to0$ it tends to the value of the arc $\dots,U,P,-A_0$, which is convex at $P$, so of type (B). Hence $F_\lambda(\mathcal C)$ is at most the maximum of a value of type (B) and the value at any $\zeta\ge\zeta_U$.

The last statement of the proposition: every convex arc from $V^*$ to $-A_0$ is above the chord, so the condition at $P$ can be omitted; without it Step 1 says that there are no free corners. ∎

*Remark.* The case in Step 3 and type (C) are missing in Lemma 4 of the note ("$P$ is allowed as one more vertex"): a corner $V$ on the edge through $P$, on the side of the axis, can be a local maximum along this edge. In the computation type (C) does not influence the minimum.

## 4. Rounding of the angles

Let $\mathcal N=\{\varphi_0<\dots<\varphi_{2m}\}\subset(0,\pi)$ be a set of nodes with $\varphi_0=b_1=10^{-4}$, $\varphi_m=\frac\pi2$, $\varphi_{m+1+i}=\varphi_i+\frac\pi2$ and $\varphi_{2m}=\pi-b_1$. It is finer near $0,\frac\pi2,\pi$. Let $\delta_i$ be the larger one of the lengths of the two adjacent intervals.

**4.1 Vertices near the axis.** Remove all circle vertices with an angle in $(0,b_1)$ or $(\pi-b_1,\pi)$. The region becomes smaller, so $-a$ increases. By $(\ast\ast)$ the removed vertices near $A_0$ lie in a box of width $Rb_1$ and height at most $t_mRb_1+\rho_0b_1^2$ at $A_0$; the length decreases at most by $2Rb_1+3t_mRb_1+\rho_0b_1^2$ there, and by $5Rb_1+\rho_0b_1^2$ near $-A_0$. With $R\le M_*$ and $t_m\le1.92$ ($\mu_*=0.56$) the sum is less than $16\,b_1$. So $F_\lambda$ decreases by at most $16\lambda b_1$. (If $r^*<b_1$, also $V^*$ is removed.)

**4.2 The other angles.** After 4.1 we consider $F_\lambda$ as a function of the angles $r_1<\dots<r_k$ of the circle vertices and of the angle $w$ of $P$; $\beta'$, $R$, $\zeta$ are fixed.
- *Two adjacent circle vertices.* The chord has the length $R(x-\eta(x))$, $x=r_{j+1}-r_j$, $\eta(x)=x-2\sin\frac x2$. The function $\eta$ is convex, $0\le\eta\le\frac{x^3}{24}$, $\eta''\le\frac12\sin\frac x2$. If $r_j$ and $r_{j+1}$ are in the same or in adjacent node intervals, let $T=0$; otherwise let $T$ be the tangent of $\eta$ at the distance of the midpoints of the two intervals. Then $\eta-T\ge0$. Replace the length by $R(x-T(x))$.
- *Special neighbours* ($\pm A_0$, $P$, $V$). By (2.1) and Lemma 1.4 the second derivative of $F_\lambda$ in the angle is at least $-C$, where $C$ is the sum of $\frac\lambda4\ell$ for the special edges and of the terms (2.1). Between circle vertices the terms (2.1) vanish, because $s$ decreases along the circle. For the first circle vertex the term is $(R\cos r-\rho_0)_+/\sin^2r$, and by $(\ast\ast)$ for the actual vertex the numerator is at most $t_mR\sin r'+R(\cos r-\cos r')$ with some $r'$ in the same interval. For the last one it is the same with $\pi-r$ and $t_m$ replaced by $1$ (by $(\ast)$). For a circle vertex $U$ before $P$ it is $(R|\cos r|-\beta'|\cos w|)_+/\sin^2r$ for $r>\frac\pi2$, and for a circle vertex after $P$ it is $0$. For $P$ itself: at most $\beta'(R-\beta')/(z_U\sin w)$ from the left neighbour $U$ (with $\frac{z_U}R=\sin r_U$; use $Q\le\frac1{z_Uz_P}$), $0$ from a circle vertex on the right, $0$ from the left neighbour $A_0$, and at most $(\beta'|\cos w|-\rho_0)_+/\sin^2w$ from $-A_0$ or $V$ on the right; by $(\ast)$ for the actual $w'$ the numerator is at most $\beta'(\sin w'+|w-w'|)$. Add $\frac C2\big[(r-\varphi_i)(r-\varphi_{i+1})+\frac14(\varphi_{i+1}-\varphi_i)^2\big]\ge0$.

The new function $F^\flat\ge F_\lambda$ is convex in each angle separately, as long as the angle stays in its node interval. So the angles can be moved one after the other to an end of their interval, or until two circle vertices meet (then they are one vertex), and $F^\flat$ does not decrease. The number of angles that are not nodes decreases in each step. At the end all angles are nodes. $V^*$ is now at one of the two nodes next to $r^*$, and $P$ at one of the two nodes next to $w$. (During this process $P$ and a neighbour in the same interval can change their order; the formulas remain valid with the signed product $V\times V'$, and the program has extra terms for this case.)
Finally $F^\flat-F_\lambda$ at the nodes is at most
$$\sum_{(i,j)}\lambda R\,\max\Big(\tfrac14h_{ij}^2\sin\tfrac{x_{ij}+2h_{ij}}2,\ \tfrac{x_{ij}^3}{24}[j-i\le2]\Big)+\sum_{\rm special}\tfrac18C\delta^2,\qquad h_{ij}=\tfrac{\delta_i+\delta_j}2 .\tag{4.1}$$
In the program these numbers are added to the values of the edges.

**4.3 The conditions at $P$.** The radius of the chord between $x_1u(r_1)$ and $x_2u(r_2)$ at the angle $w$ is given by $\frac1X=\frac{\sin(r_2-w)}{x_1\sin(r_2-r_1)}+\frac{\sin(w-r_1)}{x_2\sin(r_2-r_1)}$; for two circle vertices $X=R\cos\frac{r_2-r_1}2/\cos(w-\frac{r_1+r_2}2)$. After the rounding an edge of type (A) from node $i$ to node $j$ is admitted if the supremum of $X$ over all positions that can be rounded to these nodes (and over the cell, Section 5) is at least $\beta'$, and a pair of neighbours of $P$ in type (B) is admitted if the infimum of $X$ is at most $\beta'$. For $\pm A_0$ also the positions removed in 4.1 are taken into account. For type (C) $\zeta$ is an upper bound of $\zeta_U$ over the same positions, by interval arithmetic in $\zeta_U=z_P-\tau(z_U-z_P)$, $\tau=\frac{\rho_0+z_P+s_P}{(s_U+z_U)-(s_P+z_P)}$. All these are supersets of what is needed.

## 5. The finite computation

**Cells.** $\rho_0\in[\rho^-,\rho^+]$, $R\in[R^-,R^+]\subset[\max(1,\rho^-),M_*]$, and $r^*$ in one of the intervals $[0,b_1]$, $[\varphi_i,\varphi_{i+1}]$ $(i<m)$. In a cell $\beta'=\max(\beta(R^-),\mu_*)$; this is allowed since $\beta$ is increasing. For the last interval $[\varphi_{m-1},\frac\pi2]$ the condition at $P$ is omitted. Cells that contradict (c) for $V^*$ or (d) are empty; nodes that cannot come from a vertex with $(\ast)$, $(\ast\ast)$ are not used.

**Reduction to corners.** After Section 4 an arc has fixed angles, and by Lemma 1.5 its value is convex in $R$ and in $\rho_0$ (in type (C) for fixed $\zeta$; $V$ moves with $-A_0$). The first sum in (4.1) is linear in $R$; the terms of the second sum are replaced by suprema over the cell, so they are constants. So for $\rho_0=(1-\theta)\rho^-+\theta\rho^+$
$$F_\lambda\le(1-\theta)\max_{R^\pm}F_\lambda(\rho^-,R^\pm)+\theta\max_{R^\pm}F_\lambda(\rho^+,R^\pm).$$
(The list of admitted node arcs is the same for the whole cell. An arc of type (A) is evaluated with its chord also at corners of the cell where the chord is below $P$, and an arc through $P$ also where it is not convex at $P$. So each arc has one convex function of $\rho_0$ and one of $R$, and the kinks that arise if one switches between the chord and $P$ inside a cell, see G3 and G4 in `audit_hostile_A4.md`, do not occur.)
$L$ is linear on every cell of $\rho_0$. Therefore it is sufficient to find for every cell one $\lambda$ with
$$\lambda\pi-16\lambda b_1-\max F_\lambda-10^{-6}\ge L\quad\text{at }(\rho^-,R^\pm)\text{ and at }(\rho^+,R^\pm),\tag{5.1}$$
where the maximum is over all node arcs of the types (A), (B), (C).

**Dynamic program.** The maximum over the node arcs is computed exactly. For circle vertices all edges have the factor $R$, so one table $B(i,j)$ (best chain from node $i$ to node $j$ on the unit circle, for every $\lambda$) serves all cells. With $V^*$ at node $v$ the maximum is the sum of the best chain from $A_0$ to $v$ and of the best continuation: chain to a node $i$, then an admitted edge $(i,j)$ over the angle $w$ (type (A)), or $i\to P\to j$ (type (B)), or $i\to P\to V\to-A_0$ (type (C)), then the best chain from $j$ to $-A_0$.

*Names in the program.* `cell(p,a,...)`: one cell, `a` = index of the interval of $r^*$ (`-1` for $[0,b_1]$); `be` $=\beta'$; `wl`, `wh` = ends of the interval of $w$; `ph`, `dh` = $\varphi_i,\delta_i$; `f1`, `Bt` = edges (with the first sum of (4.1)) and best chains on the unit circle; `G`, `H` = first and last edge with their terms of (4.1), `cA`, `cE` = their terms (2.1); `toA`, `fr` = best chains from $A_0$ and to $-A_0$; `jA`, `aEnd` = admitted edges of type (A); `jm`, `bEnd` = admitted right neighbours of $P$ (all $j\ge$ `jm` are taken); `ze` = $\zeta$; `voidP` = the chord from $V^*$ to $-A_0$ passes above $P$ in the whole cell.

**Result.** `code_PL/lower.cpp`, `code_PL/run_lower.sh`, input for (a) `cells_56.txt` (291 cells of $\rho_0$, width at most $0.005$ up to $1.1$, $0.001$ up to $1.14$, $0.0005$ up to $M_*$), for (b) `cells.txt` (452 cells, width at most $0.005$, $0.001$, $0.00025$), 32 values of $\lambda$ in $[0.4,4.4]$, cells of $R$ of width at most $0.02$, bisected if necessary. For (a) all 291 cells are accepted; the smallest number in (5.1), left side minus right side, is $0.0010$ (outputs `out56_?.txt`). For (b) all 452 cells are accepted, the smallest number is $0.00001$ (outputs `out_?.txt`; the rounding is already included). The runs take 5 to 15 minutes with 3 or 4 processes.

## 6. Rounding errors of the machine

All numbers are computed in double precision without reordering of operations (no fast-math options). Every value of an edge is computed with a bounded number of operations and of calls of sin, cos, log, log1p, hypot, sqrt, asin, whose errors are at most a few units in the last place. The quantities are at most $10$, except the factors $\frac1z\le2\cdot10^4$, which are multiplied by a product $V\times V'$ whose absolute error is at most $10^{-15}$, and the correction terms (4.1), where a relative error of $10^{-10}$ is harmless. So every edge value has an error below $10^{-10}$, an arc has at most $700$ edges, and the sum is below $10^{-7}$. In (5.1) $10^{-6}$ is subtracted, and all comparisons in 4.3 have a tolerance of $10^{-9}$ in the safe direction.

## 7. Checks (evidence only)

- `check_formulas.py`: the formulas of Lemma 1 for random triples, 40 digits.
- `direct_maximization.py` with `lower_test.cpp` (output `direct_maximization.txt`): for random $(\rho_0,R,r^*)$ and random $\lambda$, $F_\lambda$ was maximized directly over convex arcs of the class $\mathcal K$ with up to 4 free vertices (random starts and local search) and compared with the upper bound of the program for the same parameters. 2850 cases with $\mu_*=0.62$ and the bound with the term $16\lambda b_1$; 1800 cases with $\mu_*=0.56$ and without this term; 720 cases in two boxes near the critical configurations ($\rho_0\in[0.75,1]$, $R\ge1.17$, $r^*\in[60^\circ,88^\circ]$, where type (C) matters, and $\rho_0\in[1.05,1.2]$). The bound was never exceeded; in some cases it is sharp up to $10^{-5}$, the median of the difference is about $0.01$.
- `random_polygons.py`: $21\,934$ random admissible symmetric polygons, all vertices and as many other points as $A_0$: $a(S)-L\ge0.027$ for the $L$ of (b).
- The slack of four cells of $\rho_0$, computed in double and in extended precision (64 bit mantissa), agrees to $10^{-11}$ or better (`extended_precision.txt`).
- `Q_CHECK.md` (search over polygons by another reader): $\min_Sa(S)-L_{56}\ge-0.011$.

## 8. Remarks

1. The bound is not used at its limit for small $\rho_0$: the infimum is larger than $L_{\rm table}$ by about $0.08$ at $\rho_0=0.66$, $0.12$ at $0.72$, $0.07$ at $0.81$, $0.06$ at $0.90$, $0.05$ at $0.96$ (floating point). For $\rho_0\ge1.1$ it is within about $0.01$ of $L_{\rm table}$.
2. Only (a) to (d) of Section 1 are used. In particular (6.1) is used only for the farthest point $V^*$.
3. $\mu_*$ enters only through $t_m$ in (c) and through $\beta'\le\max(\beta(R),\mu_*)$ in (b).

## 9. Files (`code_PL/`)

| File | md5 | Content |
|---|---|---|
| `lower.cpp` | `cbd5538c2c3ba9bed9fb4bf488ff270d` | the program of Section 5; $\mu_*$ is the compile option `MUSTAR` |
| `cells_56.txt` | `a398e71bacea7094345eeea0fd408b83` | input for (a): cells of $\rho_0$ and $L_{56}-0.06$ (made by `make_cells.py` from `code_Q2/lower_target_56.txt`) |
| `cells.txt` | `2f0602bc2d8cdcb7a315956cd9105f78` | input for (b): cells of $\rho_0$ and $L_{\rm table}-0.02$ |
| `run_lower.sh` | | `run_lower.sh a`, `run_lower.sh b`: the complete runs |
| `out56_?.txt`, `out_?.txt` | | outputs of the complete runs with this version of the program (12:11 PT): one line for each cell of $\rho_0$ |
| `lower_test.cpp`, `direct_maximization.py`, `random_polygons.py`, `check_formulas.py` | | checks of Section 7, with outputs |

## Errata after the audit (appended by the recorder, 22 December 2026, 13:49 PT)

The text above is the version that was checked (md5 `0debe1657150233b28e2ae6dd9bc2867`); it was not changed. No theorem, lemma, number or program changes. References: H1, H2 are the fixes of `audit_hostile_A4.md`, Section 4; R1–R4 are the remarks in `check_planar_lower_1.md`, Section 9.

1. **Section 3, proof of Proposition 2, Step 4 (H1 = R1 = `ERRATA_A4.md`, item 7).** Add the case that the edge $E$ itself lies on the line $s=-\rho_0-z$; then $E=[V,-A_0]$ with a free corner $V$ and $P$ in the interior of $E$. *This case does not occur for a maximizer:* move $V$ along the line, in both directions. $P$ stays on $E$. With $d=(d_z,d_s)=(1,-1)/\sqrt2$ we have $d\times e_2=0$, $d_z>0$ and $d\times e_1=(\rho_0+z(V_-)+s(V_-))/\sqrt2>0$, because the neighbour $V_-$ lies above the line. By Lemma 1, parts 1 and 4, $F_\lambda$ is strictly convex along this movement, a contradiction.
2. **Section 4.2, the term of $P$ with the right neighbour $V$ in type (C) (H2 = R3).** In type (C) $\zeta$ is replaced by an upper bound of $\zeta_U$. Then $V=(\zeta,-\rho_0-\zeta)$ can have a *smaller* angle than $P$, and (2.1), which was proved for increasing angles, is not available for the movement of $P$. Add: *let $P\times V<0$. If the second summand of $T_+$ is negative, the proof of (2.1) does not use the order of the angles, and (2.1) holds. If it is not negative, then*
$$T_+\ \ge\ -\frac{|P\times V|}{z_P}\ \ge\ -\zeta\,|\cot w|\ \ge\ -\frac{\beta'}{\sin w},$$
*because $V$ is in the disc, so that $\zeta\le\frac12\big(\sqrt{2R^2-\rho_0^2}-\rho_0\big)\le0.53<\mu_*\le\beta'$.* (Here $|P\times V|=\beta'[\zeta(|\cos w|-\sin w)-\rho_0\sin w]$ was used. The bound does not need $(\ast)$ for $P$, so it remains true when $P$ is moved.) The program subtracts $\beta'(\max\sin w'+|w-w'|)/\min\sin^2w$ for $V$, which is larger than $\beta'/\sin w$; and it uses $\zeta\le\frac12(\sqrt{2R^2-\rho_0^2}-\rho_0)$ (variable `zc`). So the computation is not affected. For $\mu_*=0.62$, that is for part (b), $\zeta\le0.489<0.62$, and the same argument applies.
3. **Section 4.2, order of the movements in type (C) (R2).** The text says that $\zeta$ is fixed, but the program evaluates a node arc with a number $\zeta(p)$ that depends on the final node $p$ of $U$. Add: *let $p',p''$ be the ends of the node interval of $U$. Start with $\zeta=\min(\zeta(p'),\zeta(p''))\ge\zeta_U$, which is allowed by Proposition 2, and move $U$ first. When $U$ has reached a node $p$, use once more that $F_\lambda$ is convex in $\zeta$ ($P$ is still at its original place and satisfies $(\ast)$): the value is at most the larger one of the value for $\zeta(p)$ and the limit for $\zeta\to0$, which is an arc of type (B). Then move the other angles, with $\zeta=\zeta(p)$ fixed.* The program always evaluates both arcs.
4. **Section 3, proof of Proposition 2, Step 3 (R4).** "Along a convex arc $z$ is concave, so $z$ continues to decrease and $\theta_2<\pi$" is not correct as a statement on concavity in the arc length. What is used is correct: the directions of the edges after $U_2$ have angles between $\theta_1$ and $\pi$ (the closing segment from $-A_0$ to $A_0$ has the angle $\pi$), so $z$ decreases up to $-A_0$ and $\theta_2<\pi$.
5. **Status.** "A second reader of Sections 1 to 6 and of the program is needed": done. `audit_hostile_A4.md` (13:21 PT) and `check_planar_lower_1.md` (13:37 PT) read Sections 1–6 line by line, and each of them has an own program for part (a); see `AUDIT.md`, part 4. Part (b) (the second route, $\mu_*=0.62$) was not audited and is not used.
