Curated by Paata Ivanisvili

# N110 — blind reconstruction A

22 December 2026, PT. Work began 10:23. **Level 1:** only `blind_statements_A.md` (md5 95b138cd3acfee1f904ed420b1bcc09d), the rules and the sheet N110 were read. The hints were not opened.

## 0. Verdicts

| Statement | Verdict | Place |
|---|---|---|
| Claim 1 | **VALID** | Sections 2–6 |
| Claim 2 | **VALID** | Section 7, from Claim 1 |
| Claim 3 | **VALID** | Section 1 |
| Claim 4 | **VALID** | Section 7, from the construction for Claim 1 |
| Question (b) | no source known | Section 9 |
| Question (c) | no | Section 8 |

**Route for Claim 1.** For a body of revolution in $\mathbb R^4$ both functions are local: $P_K\equiv$ const is a relation between the two boundary points with antipodal normals, and $M_K(u)$ depends only on the lengths $w(r)$ of the chords parallel to the axis at distance $r$ from it. The two conditions say that a curve in the plane is invariant under a composition of two involutions. Near the ball this map is $\mathrm{id}+O(\varepsilon)$, and it has smooth invariant curves close to the solutions of an ordinary differential equation that is solved explicitly. Two scalar conditions remain; they are satisfied with two free parameters.

**Conventions.** $d\ge3$, $e\in S^{d-1}$ is the axis, points of $\mathbb R^d$ are written $(x,y)$, $x\in\mathbb R$ the coordinate along $e$, $y\in\mathbb R^{d-1}$. The letter $C$ is a real parameter, $|C|\le\frac12$; $c_0,N_0,C_m,C_m'$ are positive constants that do not depend on $\varepsilon$ and $C$, and $O(\cdot)$ is uniform in the parameters. "Smooth" means $C^\infty$. A function "smooth up to $\varepsilon=0$" is smooth on a set of the form $\Omega\times[0,\varepsilon_0]$. If $G(q,\varepsilon)$ is such a function and $G(q,0)=0$, then $G/\varepsilon$ is also smooth up to $\varepsilon=0$ (Taylor's formula with integral remainder).

## 1. Claim 3

$M_K\le P_K$ always, because a section parallel to $u^\perp$ projects isometrically into $K|u^\perp$.

*$u\perp e$.* The reflection $T x=x-2\langle x,u\rangle u$ fixes $e$, so $TK=K$. For $x\in K$ the midpoint of $x$ and $Tx$ lies in $K$, and it is the projection of $x$ on $u^\perp$. So $K|u^\perp\subset K\cap u^\perp$ and $P_K(u)\le\mathrm{vol}_{d-1}(K\cap u^\perp)\le M_K(u)$.

*$u=\pm e$.* A section $K\cap(e^\perp+te)$ is compact, convex and invariant under the orthogonal group of $e^\perp$, $\dim e^\perp\ge2$; so it is a ball with a centre on the axis. The projections of these balls on $e^\perp$ are concentric, and $K|e^\perp$ is their union; since $K$ is compact, the largest radius is attained. So $P_K(e)=M_K(e)$. **Claim 3 is VALID.**

*Consequence.* If $K$ is a body of revolution with $P_K\equiv c_2$ and $M_K=c_1<c_2$ on some directions, then $M_K$ is not constant on $S^{d-1}$. So in Claim 1 the numbers $a_0=0$ and $a_1=1$ are not possible. Since $M_K$ is continuous, $M_K>c_1$ near $\pm e$ and near $e^\perp$, and $K$ must depend on $a_0,a_1$.

## 2. A family of bodies of revolution with constant $P_K$

Let $\varphi(v)=v(1-v^2)^{-1/2}$, $0\le v<1$. Fix $0<\alpha_0<\alpha_1<1$. Let $E\in C^\infty(\mathbb R)$ with $\mathrm{supp}\,E\subset[\alpha_0,\alpha_1]$, and
$$r_\pm(v)=\big(v^3\pm E(v)\big)^{1/3},\qquad 0\le v\le1 .\tag{2.1}$$
If $\|E\|_{C^1}$ is small (depending on $\alpha_0$), then $r_\pm$ are smooth, $r_\pm'>0$ on $[0,1]$, and $r_\pm(v)=v$ outside $[\alpha_0,\alpha_1]$. Let $v_\pm:[0,1]\to[0,1]$ be the inverse functions. Put, for $0\le r\le1$,
$$x_+(r)=\int_r^1\varphi(v_+(\rho))\,d\rho,\qquad x_-(r)=-\int_r^1\varphi(v_-(\rho))\,d\rho,\qquad w(r)=x_+(r)-x_-(r).\tag{2.2}$$
(The integrals converge, because $v_\pm(\rho)=\rho$ near $\rho=1$.) For $d\ge3$ let
$$K^{(d)}(E)=\{(x,y)\in\mathbb R\times\mathbb R^{d-1}:\ |y|\le1,\ x_-(|y|)\le x\le x_+(|y|)\}.$$
For $E=0$ this is the unit ball.

**Lemma 1.** (a) $K=K^{(d)}(E)$ is a convex body of revolution with the axis $\mathbb Re$, with smooth boundary of positive curvature. (b) If $E\to0$ in $C^\infty$ with $\mathrm{supp}\,E\subset[\alpha_0,\alpha_1]$, then $h_K\to1$ in $C^\infty(S^{d-1})$. (c) If $d=4$, then $P_K(u)=\frac{4\pi}3$ for all $u\in S^3$.

*Proof.* (a) $x_+'=-\varphi(v_+)$ is $\le0$ and decreasing, so $x_+$ is concave and non-increasing, and $y\mapsto x_+(|y|)$ is concave on the unit ball of $\mathbb R^{d-1}$; in the same way $x_-(|y|)$ is convex. So $K$ is convex. For $0\le\psi\le\pi$ let $v=\sin\psi$ and
$$c(\psi)=\big(x_+(r_+(v)),r_+(v)\big)\ \text{ if }\psi\le\tfrac\pi2,\qquad c(\psi)=\big(x_-(r_-(v)),r_-(v)\big)\ \text{ if }\psi\ge\tfrac\pi2 .$$
This is the upper half of the meridian. For $\psi<\frac\pi2$ we have $\frac{d}{d\psi}r_+(\sin\psi)=r_+'(v)\cos\psi$ and $\frac{d}{d\psi}x_+(r_+(\sin\psi))=-\varphi(v)r_+'(v)\cos\psi=-r_+'(v)\sin\psi$. For $\psi>\frac\pi2$ we have $\varphi(v)=-\sin\psi/\cos\psi$, and in the same way $c'=r_-'(v)(-\sin\psi,\cos\psi)$. So
$$c'(\psi)=\varrho(\psi)(-\sin\psi,\cos\psi),\qquad \varrho(\psi)=r_+'(\sin\psi)\ (\psi<\tfrac\pi2),\quad \varrho(\psi)=r_-'(\sin\psi)\ (\psi>\tfrac\pi2),\tag{2.3}$$
and $\varrho=1$ near $0,\frac\pi2,\pi$. Hence $\varrho$ is smooth and positive, $c$ is a smooth regular curve with the outer normal $(\cos\psi,\sin\psi)$ at $c(\psi)$ and the radius of curvature $\varrho(\psi)$. Near $\psi=0$ and $\psi=\pi$ it is an arc of a unit circle with the centre on the axis. So the boundary of $K$ is smooth; its principal radii of curvature at the point with the normal $\nu$, $\langle\nu,e\rangle=\cos\psi$, are $\varrho(\psi)$ (once) and $r/\sin\psi$ ($d-2$ times), where $r$ is the distance of the point from the axis ($r/\sin\psi=1$ near the poles). All are positive.

(b) $h_K(\nu)=h(\psi)$ with $h=\langle c,(\cos\psi,\sin\psi)\rangle$, $h'=\langle c,(-\sin\psi,\cos\psi)\rangle$, $h''+h=\varrho$. At $\psi=\frac\pi2$ we have $c=(0,1)$, so $h=1$, $h'=0$ and $h(\psi)-1=\int_{\pi/2}^\psi\sin(\psi-t)(\varrho(t)-1)\,dt$. So $h-1\to0$ in $C^\infty([0,\pi])$. For $\psi$ near $0$, $h(\psi)=1+a\cos\psi+b\sin\psi$, and $b=0$ because $\sin\psi=r=h\sin\psi+h'\cos\psi=\sin\psi+b$. So $h_K(\nu)=1+a\langle\nu,e\rangle$ near $e$, $|a|\to0$; the same holds near $-e$. This gives (b).

(c) The surface area measure of $K$ is $s(\nu)\,d\sigma(\nu)$, $s$ the product of the principal radii. For $\psi<\frac\pi2$ and $v=\sin\psi$, $s=r_+'(v)\,r_+(v)^2/v^2=(r_+^3)'(v)/(3v^2)=1+E'(v)/(3v^2)$. At $-\nu$ the angle is $\pi-\psi$, and $s(-\nu)=1-E'(v)/(3v^2)$. So $s(\nu)+s(-\nu)=2$ for almost all $\nu$, and Cauchy's formula gives
$$P_K(u)=\frac12\int_{S^3}|\langle u,\nu\rangle|s(\nu)\,d\sigma(\nu)=\frac14\int_{S^3}|\langle u,\nu\rangle|\big(s(\nu)+s(-\nu)\big)d\sigma(\nu)=\frac12\int_{S^3}|\langle u,\nu\rangle|\,d\sigma(\nu),$$
which is the value for the unit ball, $\frac{4\pi}3$. $\square$

## 3. Maximal sections of these bodies in $\mathbb R^4$

Let $d=4$, $K=K^{(4)}(E)$ and $V(r)=\int_r^12\rho\,w(\rho)\,d\rho$.

**Lemma 2.** Let $0<r<1$, $w=w(r)$, and let $u\in S^3$ with $|\langle u,e\rangle|=r\,(r^2+w^2/4)^{-1/2}$. Then
$$M_K(u)=\pi\Big(1+\frac{4r^2}{w^2}\Big)^{1/2}\Big(\frac23r^2w+V(r)\Big).$$

*Proof.* $K$ is invariant under rotations about the axis and $M_K(u)=M_K(-u)$. So let $u$ be proportional to $(-s,1,0,0)$, $s=2r/w$; then $|\langle u,e\rangle|=s(1+s^2)^{-1/2}$ is the given number. The hyperplanes orthogonal to $u$ are $y_1=sx+t$, $t\in\mathbb R$. Let $K=\{|y|\le f(x)\}$, so $\{f\ge\rho\}=[x_-(\rho),x_+(\rho)]$ for $0\le\rho\le1$. The section is parametrized by $(x,y_2,y_3)$ with $y_2^2+y_3^2\le f(x)^2-(sx+t)^2$; so its volume is
$$A(t)=\pi(1+s^2)^{1/2}\int\big(f(x)^2-(sx+t)^2\big)_+dx .$$
Let $m=\frac12(x_-(r)+x_+(r))$ and $t_0=-sm$. The line $y=s(x-m)$ passes through $(x_+(r),r)$ and $(x_-(r),-r)$, because $sw/2=r$. Both points are on the boundary of the planar convex set $\{|y|\le f(x)\}$, and the midpoint $(m,0)$ is in its interior. So $|s(x-m)|<f(x)$ exactly for $x_-(r)<x<x_+(r)$. By dominated convergence $A$ is differentiable at $t_0$ and
$$A'(t_0)=-2\pi(1+s^2)^{1/2}\int_{x_-(r)}^{x_+(r)}s(x-m)\,dx=0 .$$
By the Brunn–Minkowski inequality $A^{1/3}$ is concave on the interval where $A>0$. So $A(t_0)$ is the maximum. Finally $\int_{x_-(r)}^{x_+(r)}s^2(x-m)^2dx=s^2w^3/12=\frac13r^2w$, and
$\int_{x_-(r)}^{x_+(r)}f^2dx=r^2w+\int_r^12\rho\,|\{f\ge\rho\}|\,d\rho=r^2w+V(r)$. $\square$

**Lemma 3.** Let $0<r_0<r_1<R<1$ and suppose
$$w'(r)=-2r(R^2-r^2)^{-1/2}\ (r_0\le r\le r_1),\qquad w(r_1)=2(R^2-r_1^2)^{1/2},\qquad V(r_1)=\tfrac43(R^2-r_1^2)^{3/2}.\tag{3.1}$$
Then $M_K(u)=\frac{4\pi}3R^3$ for all $u$ with $r_0/R\le|\langle u,e\rangle|\le r_1/R$.

*Proof.* For $r_0\le r\le r_1$ we get $w(r)=2(R^2-r^2)^{1/2}$ and $V(r)=V(r_1)+\int_r^{r_1}4\rho(R^2-\rho^2)^{1/2}d\rho=\frac43(R^2-r^2)^{3/2}$. So $r^2+w^2/4=R^2$, the direction in Lemma 2 has $|\langle u,e\rangle|=r/R$, and
$M_K(u)=\pi R(R^2-r^2)^{-1/2}\cdot\frac43(R^2-r^2)^{1/2}\big(r^2+R^2-r^2\big)=\frac{4\pi}3R^3$. $\square$

Remark. Lemma 2 shows that $M_K$ depends only on $w$, that is, on the Steiner symmetral of $K$ with respect to $e^\perp$. For $M_K\equiv$ const on all directions $w$ is the function of a ball, and $x_\pm=g\pm w/2$ with a small function $g$ of $|y|$ gives non-spherical bodies with constant $M_K$ in $\mathbb R^4$ (known: Nazarov, Ryabogin, Zvavitch, see the sheet). They cannot have constant $P_K$: by Claim 3 the two constants would be equal, and then $K$ is a ball.

## 4. The two conditions as a map of the plane

Let $0<\varepsilon<1$, $R=(1-\varepsilon^2)^{1/2}$, $\varphi_R(r)=r(R^2-r^2)^{-1/2}$. In the plane of the pairs $(r,v)$ consider the two involutions
$$J_1(r,v)=\big((2v^3-r^3)^{1/3},\,v\big),\qquad J_2(r,v)=\big(r,\ \varphi^{-1}(2\varphi_R(r)-\varphi(v))\big).$$
For $E$ as in Section 2 let $\Gamma_\pm=\{(r_\pm(v),v)\}=\{(r,v_\pm(r))\}$. By (2.1), $r_+^3+r_-^3=2v^3$, that is, $J_1$ maps $(r_\pm(v),v)$ to $(r_\mp(v),v)$. By (2.2), $-w'=\varphi(v_+)+\varphi(v_-)$. So the first condition in (3.1) is
$$\varphi(v_+(r))+\varphi(v_-(r))=2\varphi_R(r)\quad(r_0\le r\le r_1),\tag{4.1}$$
that is, $J_2(r,v_-(r))=(r,v_+(r))$ for $r_0\le r\le r_1$. Let $F=J_2\circ J_1$. We look for a curve $\Gamma_+$ that is invariant under $F$ in the range $[r_0,r_1]$. We use the coordinates $(v,z)$ with $r=v+\varepsilon z$ and write $F_\varepsilon$ for $F$ in these coordinates.

**Lemma 4.** On every compact subset of $(0,1)\times(0,\infty)$ the map $F_\varepsilon$ is defined for small $\varepsilon$, and
$$F_\varepsilon(v,z)=\big(v-\varepsilon a(v,z,\varepsilon),\ z+\varepsilon b(v,z,\varepsilon)\big)$$
with $a,b$ smooth up to $\varepsilon=0$ and
$$a(v,z,0)=2z,\qquad b(v,z,0)=\frac{2z^2}v-v+\frac{3vz^2}{1-v^2}.$$

*Proof.* $J_1$ maps $(v,z)$ to $(v,z_1)$ with $(v+\varepsilon z_1)^3=2v^3-(v+\varepsilon z)^3$. The function $(2v^3-(v+\varepsilon z)^3)^{1/3}-v$ is smooth near $\varepsilon=0$ and vanishes at $\varepsilon=0$; so $z_1$ is smooth up to $\varepsilon=0$. From $3v^2\varepsilon z_1+3v\varepsilon^2z_1^2=-3v^2\varepsilon z-3v\varepsilon^2z^2+O(\varepsilon^3)$ we get $z_1=-z-2\varepsilon z^2/v+O(\varepsilon^2)$.
$J_2$ maps $(v,z_1)$ to $(v',z_2)$ with $v+\varepsilon z_1=r=v'+\varepsilon z_2$ and $\varphi(v')=2\varphi_R(r)-\varphi(v)$. At $\varepsilon=0$ we have $r=v$ and $v'=v$; so $(v'-v)/\varepsilon$ and $z_2=z_1-(v'-v)/\varepsilon$ are smooth up to $\varepsilon=0$. We have $\varphi_R(r)=\varphi(r)+\frac12\varepsilon^2r(1-r^2)^{-3/2}+O(\varepsilon^4)$, $\varphi'=(1-v^2)^{-3/2}$, $\varphi''=3v(1-v^2)^{-5/2}$. With $\Delta=v'-v$ and all derivatives at $v$,
$$\varphi'\Delta+\tfrac12\varphi''\Delta^2=2\varphi'\varepsilon z_1+\varphi''\varepsilon^2z_1^2+\varepsilon^2v\varphi'+O(\varepsilon^3).$$
So $\Delta=2\varepsilon z_1+\varepsilon^2\big(v-(\varphi''/\varphi')z_1^2\big)+O(\varepsilon^3)=2\varepsilon z_1+\varepsilon^2\big(v-\frac{3vz^2}{1-v^2}\big)+O(\varepsilon^3)$. Hence $v'=v-2\varepsilon z+O(\varepsilon^2)$ and
$z_2=z_1-\Delta/\varepsilon=-z_1-\varepsilon\big(v-\frac{3vz^2}{1-v^2}\big)+O(\varepsilon^2)=z+\varepsilon\big(\frac{2z^2}v-v+\frac{3vz^2}{1-v^2}\big)+O(\varepsilon^2)$. $\square$

**The differential equation.** The graph of a function $z(v)>0$ is invariant to first order if $z'=-b(v,z,0)/a(v,z,0)$, that is,
$$(z^2)'+\frac{2z^2}v+\frac{3vz^2}{1-v^2}=v,\qquad\text{or}\qquad\Big(\frac{v^2z^2}{(1-v^2)^{3/2}}\Big)'=\frac{v^3}{(1-v^2)^{3/2}}.$$
Since $\frac{d}{dv}\frac{2-v^2}{(1-v^2)^{1/2}}=\frac{v^3}{(1-v^2)^{3/2}}$, the functions
$$z_C(v)=\frac1v\Big((2-v^2)(1-v^2)+C(1-v^2)^{3/2}\Big)^{1/2},\qquad\frac{v^2z_C^2}{(1-v^2)^{3/2}}=\frac{2-v^2}{(1-v^2)^{1/2}}+C,\tag{4.2}$$
are solutions. For $|C|\le\frac12$ they are smooth and positive on $(0,1)$, because $2-v^2=1+(1-v^2)>\frac12(1-v^2)^{1/2}$.

## 5. Exact invariant curves

**Lemma 5.** Let $0<v_a<v_b<v_c<v_d<1$. For $0<\varepsilon\le\varepsilon_1$ and $|C|\le\frac12$ there are smooth functions $\zeta=\zeta_{\varepsilon,C}:[v_a,v_d]\to(0,\infty)$ with the following properties.
(i) If $v\in[v_a,v_b]$, $F_\varepsilon(v,\zeta(v))=(v',z')$ and $v'\ge v_a$, then $z'=\zeta(v')$.
(ii) For every $m$, $\sup_{|C|\le1/2}\|\zeta_{\varepsilon,C}-z_C\|_{C^m[v_a,v_d]}=O(\varepsilon)$ as $\varepsilon\to0$.
(iii) For fixed $\varepsilon$, $\zeta_{\varepsilon,C}(v)$ is continuous in $(v,C)$.

*Proof.* *Straightening.* Put $z=z_C(v)+y$. In the coordinates $(v,y)$ the map $F_\varepsilon$ is $(v,y)\mapsto(v-\varepsilon\hat a,\ y+\varepsilon\hat b)$ with
$$\hat a(v,y)=a(v,z_C(v)+y,\varepsilon),\qquad\hat b(v,y)=b(v,z_C(v)+y,\varepsilon)+\frac{z_C(v)-z_C(v-\varepsilon\hat a(v,y))}\varepsilon .$$
These functions are smooth in $(v,y,C)$, up to $\varepsilon=0$, for $v$ in a neighbourhood of $[v_a,v_d]$ and $|y|\le y_0$, $y_0$ small. At $\varepsilon=0$ and $y=0$, $\hat b=b(v,z_C,0)+z_C'\,a(v,z_C,0)=0$ by the differential equation. So $\hat b(v,0)=\varepsilon\beta$ with $\beta=\beta(v,\varepsilon,C)$ smooth up to $\varepsilon=0$. Also $\hat a\ge c_0>0$ for small $\varepsilon$ and $y_0$.

*Cut-off.* Let $\chi$ be smooth, $\chi=1$ for $v\le v_b$, $\chi=0$ for $v\ge v_c$, and
$$\widetilde F(v,y)=\big(v-\varepsilon\hat a(v,y),\ y+\varepsilon\tilde b(v,y)\big),\qquad\tilde b(v,y)=\hat b(v,y)-(1-\chi(v))\hat b(v,0).$$
So $\widetilde F=F_\varepsilon$ for $v\le v_b$, and $\widetilde F(v,0)=(v-\varepsilon\hat a(v,0),0)$ for $v\ge v_c$.

*Extension.* For a smooth function $Y$ on $[\alpha,v_d]$, $\alpha\le v_c$, with $\|Y\|_{C^1}\le y_0$ let $A(v)=v-\varepsilon\hat a(v,Y(v))$ and $B(v)=Y(v)+\varepsilon\tilde b(v,Y(v))$; so $\widetilde F(v,Y(v))=(A(v),B(v))$. For small $\varepsilon$, $A'>0$. We call $Y$ *invariant* if $B(v)=Y(A(v))$ for all $v\in[\alpha,v_d]$ with $A(v)\ge\alpha$. The function $Y=0$ on $[v_c,v_d]$ is invariant. Let $Y$ be invariant on $[\alpha,v_d]$. Define $Y$ on $[A(\alpha),A(v_d)]$ by $B\circ A^{-1}$. By the invariance the old and the new definition agree on $[\alpha,A(v_d)]$, which is an interval of length at least $\frac12(v_d-v_c)$ for small $\varepsilon$. So $Y$ is now a smooth function on $[A(\alpha),v_d]$. It is invariant again: if $v\in[A(\alpha),v_d]$ and $A(v)\ge A(\alpha)$, then $v\ge\alpha$, because $A$ is increasing, and $B(v)=Y(A(v))$ by definition. Every step moves the left end point by at least $c_0\varepsilon$ to the left. We stop when it is $<v_a$, that is, after at most $N_0/\varepsilon$ steps, and put $\zeta=z_C+Y$ on $[v_a,v_d]$. This gives (i), because $\widetilde F=F_\varepsilon$ for $v\le v_b$. In every step the new end point and the new values depend continuously on $(v,C)$, and one more step does not change $Y$ on $[v_a,v_d]$; this gives (iii).

*Estimates.* Let $\|Y\|_m=\max_{j\le m}\sup|Y^{(j)}|$, and suppose that $\|Y\|_m\le y_0\le1$ on $[\alpha,v_d]$. Then $\|A-\mathrm{id}\|_m\le C_m\varepsilon$, and so $\|A^{-1}-\mathrm{id}\|_m\le C_m\varepsilon$. We have $\tilde b(v,Y)=\chi(v)\hat b(v,0)+Y\,\hat b_1(v,Y)$ with a smooth function $\hat b_1$; so $\|B-Y\|_m\le C_m\varepsilon(\varepsilon+\|Y\|_m)$. By the chain rule, $(Y\circ A^{-1})^{(j)}$ is $(1+O(\varepsilon))\,Y^{(j)}\circ A^{-1}$ plus a sum of terms $O(\varepsilon)\,Y^{(i)}\circ A^{-1}$ with $i<j$. Together, the extended function satisfies
$$\|Y_{\rm new}\|_m\le(1+C_m\varepsilon)\|Y\|_m+C_m\varepsilon^2 .$$
We start with $Y=0$; after $k\le N_0/\varepsilon$ steps $\|Y\|_m\le\varepsilon\big((1+C_m\varepsilon)^k-1\big)\le C_m'\varepsilon$. For small $\varepsilon$ this is at most $y_0$, so the assumption $\|Y\|_m\le y_0$ is true in all steps. This proves (ii), and for $m=1$ it shows that the construction works. $\square$

## 6. Proof of Claim 1

**Choices.** Let $0<a_0<a_1<1$. Fix $0<v_a<v_a'<r_0<a_0$ and $a_1<r_1<v_b<v_c<v_d<\alpha_1<1$, and $\alpha_0=v_a$. Fix smooth functions $\chi_1,\beta_1$ with $0\le\chi_1\le1$, $\mathrm{supp}\,\chi_1\subset(v_a,v_d)$, $\chi_1=1$ on $[v_a',v_c]$; $\beta_1\ge0$, $\beta_1\not\equiv0$, $\mathrm{supp}\,\beta_1\subset(v_d,\alpha_1)$. For $|C|\le\frac12$, $0\le\lambda\le\Lambda$ ($\Lambda$ is chosen in Step 3) and small $\varepsilon$ let
$$E=E_{\varepsilon,C,\lambda}=\chi_1(v)\big((v+\varepsilon\zeta_{\varepsilon,C}(v))^3-v^3\big)+\varepsilon\lambda\beta_1(v)=:\varepsilon\,\eta_{\varepsilon,C,\lambda}(v).$$
By Lemma 5 (ii), $\eta_{\varepsilon,C,\lambda}\to\eta_{C,\lambda}:=3v^2z_C\chi_1+\lambda\beta_1$ in every $C^m$, with the error $O(\varepsilon)$, uniformly in $C,\lambda$. So for small $\varepsilon$ the body $K=K^{(4)}(E)$ of Section 2 is defined. On $[v_a',v_c]$ we have $r_+(v)=v+\varepsilon\zeta_{\varepsilon,C}(v)$.

**Step 1: (4.1) holds for small $\varepsilon$ and all $C,\lambda$.** All points below differ by $O(\varepsilon)$. Let $r_0\le r\le r_1$ and $v=v_-(r)$; then $v\in[v_a',v_b]$. The point $(r_+(v),v)$ of $\Gamma_+$ has the coordinates $(v,\zeta(v))$, and $J_1$ maps it to $(r_-(v),v)=(r,v)$. So $F$ maps it to $J_2(r,v)=:(r,v')$, where $v'\in[v_a',v_c]$. By Lemma 5 (i), $(r,v')$ has the coordinates $(v',\zeta(v'))$, that is, $r=v'+\varepsilon\zeta(v')=r_+(v')$ and $v'=v_+(r)$. By the definition of $J_2$, $\varphi(v_+(r))+\varphi(v_-(r))=2\varphi_R(r)$. This is (4.1), that is, the first condition in (3.1).

**Step 2: second-order expansion.** Let
$$D(r)=D_{C,\lambda}(r)=\frac{\eta_{C,\lambda}(r)^2}{9r^2(1-r^2)^{3/2}}\ (0<r<1),\qquad W=\int_{r_1}^1\rho^{-2}D'(\rho)\,d\rho .$$
*Uniformly in $C,\lambda$, as $\varepsilon\to0$,*
$$w(r_1)=2(1-r_1^2)^{1/2}+\varepsilon^2W+O(\varepsilon^3),\qquad V(r_1)=\tfrac43(1-r_1^2)^{3/2}-\varepsilon^2\big(D(r_1)+r_1^2W\big)+O(\varepsilon^3).\tag{6.1}$$
*Proof.* Put $p=r^3$, $q=v^3$, $\hat\eta(q)=\eta_{\varepsilon,C,\lambda}(q^{1/3})$, $\Phi(q)=\varphi(q^{1/3})$. Then $r_\pm^3=q\pm\varepsilon\hat\eta(q)$, and the inverse functions are $q_\pm(p)=p\mp\varepsilon\hat\eta(p)+\varepsilon^2\hat\eta\hat\eta'(p)+O(\varepsilon^3)$; outside a fixed compact subset of $(0,1)$, $q_\pm(p)=p$. So
$$-w'(r)=\Phi(q_+)+\Phi(q_-)=2\Phi(p)+\varepsilon^2\big(2\Phi'\hat\eta\hat\eta'+\Phi''\hat\eta^2\big)(p)+O(\varepsilon^3)=2\varphi(r)+\varepsilon^2\big(\Phi'\hat\eta^2\big)'(p)+O(\varepsilon^3).$$
Here $\Phi'(r^3)=\varphi'(r)/(3r^2)=(1-r^2)^{-3/2}/(3r^2)$ and $\frac d{dp}=\frac1{3r^2}\frac d{dr}$; so the coefficient of $\varepsilon^2$ is $r^{-2}D'(r)$, up to $O(\varepsilon)$ from the replacement of $\eta_{\varepsilon,C,\lambda}$ by $\eta_{C,\lambda}$. The error $O(\varepsilon^3)$ is uniform on $[0,1]$. Integration over $[r,1]$ gives $w(r)=2(1-r^2)^{1/2}+\varepsilon^2\int_r^1\rho^{-2}D'd\rho+O(\varepsilon^3)$, because $w(1)=0$. Then $V(r_1)=\int_{r_1}^12\rho w\,d\rho$ has the second-order coefficient
$\int_{r_1}^12\rho\int_\rho^1\sigma^{-2}D'(\sigma)\,d\sigma d\rho=\int_{r_1}^1\sigma^{-2}D'(\sigma)(\sigma^2-r_1^2)\,d\sigma=-D(r_1)-r_1^2W$ (note $D(1)=0$). This proves (6.1).

**Step 3: the two scalar conditions.** With $R^2=1-\varepsilon^2$ we have
$2(R^2-r_1^2)^{1/2}=2(1-r_1^2)^{1/2}-\varepsilon^2(1-r_1^2)^{-1/2}+O(\varepsilon^4)$ and $\frac43(R^2-r_1^2)^{3/2}=\frac43(1-r_1^2)^{3/2}-2\varepsilon^2(1-r_1^2)^{1/2}+O(\varepsilon^4)$. Let
$$G_\varepsilon^{(2)}(C,\lambda)=\varepsilon^{-2}\big[w(r_1)-2(R^2-r_1^2)^{1/2}\big],\qquad G_\varepsilon^{(1)}(C,\lambda)=-\varepsilon^{-2}\big[V(r_1)-\tfrac43(R^2-r_1^2)^{3/2}\big]-r_1^2G_\varepsilon^{(2)}(C,\lambda).$$
The last two conditions in (3.1) are equivalent to $G_\varepsilon^{(1)}=G_\varepsilon^{(2)}=0$. By Lemma 5 (iii) $G_\varepsilon$ is continuous in $(C,\lambda)$ for fixed $\varepsilon$ ($r_\pm$ and $v_\pm$ depend continuously on $(C,\lambda)$ in the sup norm, and $v_\pm(\rho)=\rho$ near $\rho=1$). By (6.1), uniformly in $(C,\lambda)$,
$$G^{(1)}_\varepsilon\to D(r_1)+r_1^2W-2(1-r_1^2)^{1/2}-r_1^2\big(W+(1-r_1^2)^{-1/2}\big)=D(r_1)-\frac{2-r_1^2}{(1-r_1^2)^{1/2}} .$$
On $[v_a',v_c]$ we have $\eta_{C,\lambda}=3v^2z_C$, so by (4.2)
$$D(r)=\frac{r^2z_C(r)^2}{(1-r^2)^{3/2}}=\frac{2-r^2}{(1-r^2)^{1/2}}+C\qquad(v_a'\le r\le v_c).\tag{6.2}$$
So $G^{(1)}_\varepsilon\to C$. Integration by parts gives $W=-r_1^{-2}D(r_1)+2\int_{r_1}^1\rho^{-3}D\,d\rho$, and with (6.2)
$$G^{(2)}_\varepsilon\to W+(1-r_1^2)^{-1/2}=g(C,\lambda):=2\int_{r_1}^1\rho^{-3}D_{C,\lambda}(\rho)\,d\rho-\frac{2(1-r_1^2)^{1/2}}{r_1^2}-\frac C{r_1^2}.$$
*The function $g(0,\cdot)$ has a simple change of sign.* The supports of $\chi_1$ and $\beta_1$ are disjoint, so $D_{0,\lambda}=\chi_1^2\,\frac{2-\rho^2}{(1-\rho^2)^{1/2}}+\lambda^2\frac{\beta_1^2}{9\rho^2(1-\rho^2)^{3/2}}$ on $[r_1,1)$. Since $-\frac d{d\rho}\frac{(1-\rho^2)^{1/2}}{\rho^2}=\frac{2-\rho^2}{\rho^3(1-\rho^2)^{1/2}}$, we have $\int_{r_1}^1\frac{2-\rho^2}{\rho^3(1-\rho^2)^{1/2}}d\rho=\frac{(1-r_1^2)^{1/2}}{r_1^2}$, and $\chi_1=0$ on $[v_d,1)$; so $g(0,0)<0$. Moreover $g(0,\lambda)=g(0,0)+\lambda^2\cdot$(a positive number). So there is exactly one $\lambda_*>0$ with $g(0,\lambda_*)=0$, and $g(0,\lambda)$ is strictly increasing for $\lambda\ge0$. Let $\Lambda=2\lambda_*$.
Fix $0<\delta_2<\lambda_*$, and then $0<\delta_1\le\frac12$ such that $g(C,\lambda_*-\delta_2)<0<g(C,\lambda_*+\delta_2)$ for $|C|\le\delta_1$. For small $\varepsilon$ the map $G_\varepsilon$ satisfies on the rectangle $|C|\le\delta_1$, $|\lambda-\lambda_*|\le\delta_2$ the hypotheses of the theorem of Poincaré and Miranda: $\pm G^{(1)}_\varepsilon>0$ for $C=\pm\delta_1$ and $\pm G_\varepsilon^{(2)}>0$ for $\lambda=\lambda_*\pm\delta_2$. So there is a point $(C,\lambda)=(C(\varepsilon),\lambda(\varepsilon))$ of the rectangle with $G_\varepsilon(C,\lambda)=0$.

**Step 4: end of the proof.** For these parameters all three conditions in (3.1) hold with $R=(1-\varepsilon^2)^{1/2}$ (and $r_1<R<1$ for small $\varepsilon$). By Lemma 3, $M_K(u)=c_1:=\frac{4\pi}3(1-\varepsilon^2)^{3/2}<\frac{4\pi}3$ for $r_0/R\le|\langle u,e\rangle|\le r_1/R$. For small $\varepsilon$ this interval contains $[a_0,a_1]$, because $r_0<a_0$ and $r_1>a_1$. By Lemma 1 (c), $P_K\equiv\frac{4\pi}3$. For a ball $M_K=P_K$; so $K$ is not a ball. Finally $E_{\varepsilon,C(\varepsilon),\lambda(\varepsilon)}=O(\varepsilon)$ in every $C^m$, with support in $[\alpha_0,\alpha_1]$; so $h_K\to1$ in $C^\infty(S^3)$ as $\varepsilon\to0$ by Lemma 1 (b), and $h_K\in\mathcal W$ for small $\varepsilon$. **Claim 1 is VALID.** The body also has a smooth boundary of positive curvature. $\square$

## 7. Claims 2 and 4

**Claim 2.** The sets $\{u\in S^3: a_0\le|\langle u,e\rangle|\le a_1\}$ are compact, and the measure of the complement tends to $0$ as $a_0\to0$, $a_1\to1$. So Claim 2 follows from Claim 1, with $c_2=\frac{4\pi}3$. **Claim 2 is VALID.**

**Claim 4.** Let $E$ be the function of Section 6 for $a_0,a_1$, and let $K=K^{(d)}(E)\subset\mathbb R^d$, $d\ge4$. By Lemma 1 (a) it is a convex body of revolution with smooth boundary of positive curvature. Let $H$ be a linear subspace, $\dim H=3$. Choose a linear subspace $L\supset H$ with $\dim L=4$ and $e\in L$ (if $e\notin H$, then $L=H+\mathbb Re$). By the definition of $K^{(d)}(E)$, $K\cap L$ is, in $L\cong\mathbb R^4$, a congruent copy of $K_4:=K^{(4)}(E)$ with the axis $\mathbb Re$. Let $T$ be the orthogonal map with $T=\mathrm{id}$ on $L$ and $T=-\mathrm{id}$ on $L^\perp$. Then $Te=e$, so $TK=K$.
*Projections.* For $x\in K$ the point $\frac12(x+Tx)=x|L$ is in $K$. So $K|L=K\cap L$ and $K|H=(K\cap L)|H$. Let $u\in L$ be a unit normal of $H$ in $L$. Then $\mathrm{vol}_3(K|H)=P_{K_4}(u)=\frac{4\pi}3=:c_2$.
*Sections.* Let $x=x_1+x_2$, $x_1\in L$, $x_2\in L^\perp$. $T$ maps $K\cap(H+x_1+x_2)$ onto $K\cap(H+x_1-x_2)$, and the half sum of these two sets is contained in $K\cap(H+x_1)$. By the Brunn–Minkowski inequality in dimension 3, $\mathrm{vol}_3(K\cap(H+x_1))\ge\mathrm{vol}_3(K\cap(H+x))$. So the maximum over $x\in\mathbb R^d$ is the maximum over $x\in L$, that is, $M_{K_4}(u)$. If $e\notin H$, then $\sin\angle(e,H)$ is the distance of $e$ from $H$, which is $|\langle e,u\rangle|$. If $e\in H$, then $\sin\angle(e,H)=0<a_0$. So the maximum is $c_1$ if $a_0\le\sin\angle(e,H)\le a_1$. $K$ is not a ball, because $c_1<c_2$. **Claim 4 is VALID.**

## 8. Question (c): the method does not give Claim 1 in $\mathbb R^3$

The condition on the projections is not the obstacle: in every dimension $P_K\equiv$ const for a body of revolution is the relation $r_+(v)^{d-1}+r_-(v)^{d-1}=2v^{d-1}$ between two points. The method needs that $M_K$ is local, and this is special for 3-dimensional sections. In $\mathbb R^3$ the area of the section by $y_1=L(x)=sx+t$ is $2(1+s^2)^{1/2}\int(f^2-L^2)_+^{1/2}dx$, and the largest one among the parallel sections is given by $\int L\,(f^2-L^2)^{-1/2}dx=0$ over the chord. So the position of the maximal section is not determined by the two end points of the chord, and $M_K$ depends on the whole arc of the meridian between them. The condition (4.1) becomes an integral equation of Abel type for the meridian, with the shift $r\mapsto r_\mp$ inside, and there is no map of the plane to which Lemma 5 could be applied. At second order one gets, for an odd zonal perturbation $\varepsilon g(\langle\nu,e\rangle)$ of $h$, the equation "$(1-b^2)\cdot$ variance of $g'(b\cos\alpha)$, $\alpha$ uniform on the circle, is constant for $b$ in an interval" (the equation $V_\varphi=$ const of the sheet, restricted to an interval). In $\mathbb R^4$ the point $b\cos\alpha$ is replaced by a uniformly distributed point of $[-b,b]$; then one differentiation in $b$ gives the pointwise relation $(bg'(b)-g(b))^2=\mathrm{const}\cdot b^2(1+b^2)(1-b^2)^{-2}$. Since $z=v(g-bg')$ with $b=(1-v^2)^{1/2}$, this is $z=z_0$ in (4.2), up to the normalization of $\varepsilon$ (an independent check of (4.2)). In $\mathbb R^3$ no such pointwise relation follows. I see no obstruction in $\mathbb R^3$ (this is not a proof), but an exact solution would need another argument (an implicit function theorem with loss of derivatives), which I do not have. In dimension $d\ge4$ the method gives statements on 3-dimensional sections and projections (Claim 4), not on hyperplane sections for $d\ge5$.

## 9. Numerical check and literature

**Numerical check** (not used in the proofs). `code_blind_A/check_body.py` builds the body of Section 6 with $a_0=0.5$, $a_1=0.7$, $r_0=0.48$, $r_1=0.72$: it iterates $\widetilde F$, solves the two scalar equations for $(C,\lambda)$, and then computes $M_K(u)$ by maximizing the volume of the section over $t$ numerically, and $P_K(u)$ from the support function of the projection. (In the program the supports of $\chi_1$ and $\beta_1$ overlap; this is not important.) Output in `code_blind_A/check_body.txt`:
for $\varepsilon=0.005$ and $0.0025$ the values $M_K(u)$, $|\langle u,e\rangle|=0.45,0.50,\dots,0.75$, agree with $\frac{4\pi}3(1-\varepsilon^2)^{3/2}$ up to $10^{-6}(c_2-c_1)$; at $|\langle u,e\rangle|=0.2$ and $0.9$ they differ by $0.68$ and $0.58$ of $c_2-c_1$. $|P_K-\frac{4\pi}3|\le10^{-7}$. The parameters are $(C,\lambda)=(-0.0271,1.7559)$ and $(-0.0135,1.7553)$; the limit predicted by Section 6 is $(0,\lambda_*)$ with $\lambda_*=1.7547$. `code_blind_A/check_formulas.py` checks the formulas of Lemma 4 (evaluation of the map with 60 digits), (4.2) and the relation for the variance in Section 8 (symbolically).

**Standard facts used:** the Brunn–Minkowski inequality; Cauchy's formula $P_K(u)=\frac12\int|\langle u,\nu\rangle|dS_K(\nu)$ for convex bodies; the theorem of Poincaré and Miranda (a continuous map of a rectangle to $\mathbb R^2$ whose $i$-th component has opposite signs on the two faces orthogonal to the $i$-th axis has a zero).

**Literature** (four searches after the proofs were written, 10:35–10:37 PT). I know no source that contains Claim 1 or Claim 2, and the searches found none. Closest results: F. Nazarov, D. Ryabogin, A. Zvavitch, *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*, Mathematika 59 (2013), arXiv:1112.3976: Theorem 1 (a body of revolution in $\mathbb R^4$, not a ball, with $M_K\equiv$ const), Theorem 2 (for even $d\ge4$ two different bodies of revolution with the same central sections, maximal sections and projections), and Theorem 3, which is the formula of Lemma 2 above (I found this only after I had written the proof; the formulas agree). The same authors, J. Amer. Math. Soc. 27 (2014), arXiv:1201.0393: bodies of revolution with $M_K\equiv$ const in every dimension $d\ge3$. In these papers $P_K$ is not constant together with $M_K$; the first one says that the compatibility of the two conditions on all directions with $c_1<c_2$ is not known. The tools for constant $P_K$ (the relation between antipodal points, Blaschke) are classical. I saw no text of this repository in the results. One automatic summary mentioned, without a link in the list, a "2026 paper" on bodies of revolution with constant tangent sections; this is another question, and I did not look for it.

