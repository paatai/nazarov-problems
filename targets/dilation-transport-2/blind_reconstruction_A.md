Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): transference plans and the sharp dilation inequality in dimension at least two

22 December 2026, Pacific time. Input: `blind_statements_A.md` only.

## 0. Verdicts, route, disclosures

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 (Knothe plans) | **VALID**, with $c=1/96$ | Sections 2, 3, 5 |
| Theorem 2 (Brenier plans) | **VALID**, with $c=1/96$ | Sections 2, 4, 5 |
| Corollary 3 | **VALID** | Section 6 |

No correction of the statements is needed. The proof gives a little more than was asked:

- the sets $C_N$ do not depend on $\delta$; the threshold $N_0$ depends on $\delta$ only (not on $n$);
- in Theorem 2 the disc can be replaced by the square, hence $\mathbb D\times(0,1)^{n-2}$ by the cube $(0,1)^n$ (Section 7, complete proof).

**Route.** (1) A model problem in the half-plane: a triangular hole $H$ over the line $Z=0$, and the map $T_0(X,Z)=(X+1,Z-V(X))$, which lets the mass above the hole fall into it while it drifts to the right with constant speed. On the right side of the hole the transport segments spread out, so the late halves of the segments (a set $F$) have larger area than the early halves (a set $E$). Condition (I) is a condition on *initial* pieces only, so it allows to move a part of $B$ from $E$ to $F$. This gives $|B_0|\ge(\delta+\theta/48)|H|$, $\theta=\min(\delta,1-\delta)$ (Lemmas 1, 2). (2) By compactness the example is stable under small perturbations of the segments (Lemma 3), and (I) is invariant under affine maps. (3) Knothe map: explicit thin holes along the line $x_2=1/2$; a thin layer without a hole at the left end produces the drift. (4) Brenier map: an explicit convex potential $\Phi(y)=A(y_1)+y_2^2/(2L(y_1))$ with constant $\det D^2\Phi$ in each of many thin sectors, glued with nonnegative jumps of the normal derivative. (5) Products for $n\ge3$, and a Taylor expansion at $u=1$ for the corollary.

**Disclosures.**

- At about 00:06 PT I listed the target folder in the same step in which I opened the rules, that is, before I had read the line that forbids this. The listing showed only file names and sizes (`blind_statements_A.md`, `code_A`, `constructor_A.md`, `MAIN_READY.txt`). I opened none of them except the statements file.
- No file on problem N105, no constructor or audit file of this target and no paper on the subject was read before the proofs below were written down and saved (00:32 PT). The web search came after that (00:39–00:41 PT, Section 9). Its result lists showed excerpts from the introduction of the paper of Bobkov and Nazarov. I did not open that paper. No result came from a public copy of this repository.
- The numerical checks in Section 8 are only a control. No step of the proof depends on them.

## 1. Conventions

$|\cdot|$ is the Euclidean norm of a vector and the area of a planar set. $\theta=\min(\delta,1-\delta)\in(0,\frac12]$.

**(1.1) Affine invariance.** Let $x\ne y$ and let $B$ be a Borel set. For $\lambda\in[0,1]$ and $z=x+\lambda(y-x)$,
$$\operatorname{mes}(B\cap[x,z])=|x-y|\cdot\operatorname{mes}\{\tau\in[0,\lambda]:x+\tau(y-x)\in B\}.$$
So "$\operatorname{mes}(B\cap[x,z])\le\delta|x-z|$ for all $z\in[x,y]$" is equivalent to
$$\operatorname{mes}\{\tau\in[0,\lambda]:x+\tau(y-x)\in B\}\le\delta\lambda\qquad(0\le\lambda\le1).$$
This form does not change if an affine bijection is applied to $x$, $y$ and $B$. If $x=y$, there is nothing to check.

## 2. The model problem

### 2.1 Definitions

$$V(X)=(3-|X|)_+,\qquad H=\{(X,Z):0<Z<V(X)\},\qquad C_0=\{(X,Z):Z\ge V(X)\},$$
$$T_0:C_0\to\{Z\ge0\},\qquad T_0(X,Z)=(X+1,\,Z-V(X)).$$
$H$ is an open triangle, $|H|=9$; $C_0$ is closed; $T_0$ is continuous; $1\le|T_0(x)-x|=\sqrt{1+V(X)^2}\le\sqrt{10}$. For $x=(X,Z)\in C_0$ the *path* of $x$ is
$$p(t)=x+t(T_0(x)-x)=(X+t,\ Z-tV(X)),\qquad 0\le t\le1 .$$

*Leaves.* For $0<X<2$, $0<t<1$ put $\Psi(X,t)=(X+t,(1-t)(3-X))$. For fixed $X$ this is the path of the boundary point $(X,V(X))$. For real $\xi$ put
$$h_\xi(X)=(1-\xi+X)(3-X),\qquad\text{so that }\Psi(X,t)=(\xi,h_\xi(X)),\ \xi=X+t .$$
Since $h_\xi'(X)=(2-X)+(\xi-X)$,

**(2.1)** $h_\xi$ is strictly increasing on $\{X:X\le\min(\xi,2)\}$.

Hence $\Psi$ is injective on $(0,2)\times(0,1)$. Its Jacobian determinant is $-(2-X+t)\neq0$. Its values lie in $H$, because $(1-t)(3-X)>0$ and $(3-X-t)-(1-t)(3-X)=t(2-X)>0$. Put
$$E=\Psi\bigl((\tfrac12,2)\times(0,\tfrac12)\bigr),\qquad F=\Psi\bigl((\tfrac12,2)\times(\tfrac12,1)\bigr).$$
These are disjoint open subsets of $H$, with
$$|E|=\int_{1/2}^2\!\int_0^{1/2}(2-X+t)\,dt\,dX=\frac34,\qquad |F|=\int_{1/2}^2\!\int_{1/2}^1(2-X+t)\,dt\,dX=\frac98,\qquad |F|-|E|=\frac38=\frac{|H|}{24}.$$

*Shape.* $\Psi$ is affine in each variable. It maps the boundary of the first rectangle onto the boundary of the triangle $\Delta_E$ with vertices $(\frac12,\frac52),(\frac52,\frac12),(1,\frac54)$ (the side $t=0$ and the side $X=2$ both lie on the line $X+Z=3$), and the boundary of the second rectangle onto the boundary of the quadrilateral $\Delta_F$ with vertices $(1,\frac54),(\frac52,\frac12),(3,0),(\frac32,0)$, which is convex. $E$ is open and its closure is $E\cup\partial\Delta_E$; so $E\setminus\partial\Delta_E$ is open and closed in $\mathbb R^2\setminus\partial\Delta_E$, bounded and nonempty, hence it is the interior of $\Delta_E$; and since $E$ is open and contained in the closed triangle, $E=\operatorname{int}\Delta_E$. In the same way $F=\operatorname{int}\Delta_F$. So **$E$ and $F$ are open convex polygons.**

### 2.2 Lemma 1 (domination)

**Lemma 1.** Let $x\in C_0$ and let $p$ be its path. For every $t\in[0,1]$
$$\operatorname{mes}\{t'\in[0,t]:p(t')\in F\}\le\operatorname{mes}\{t'\in[0,t]:p(t')\in C_0\cup E\}.$$

*Proof.* We may assume that $p(t_1)\in F$ for some $t_1\in[0,1]$. Let $x=(X,Z)$.

*(a) $0<X<2$.* Every point of $F$ has first coordinate larger than $\frac12+\frac12=1$, so $X+t_1>1$ and $X>0$. Suppose $X\ge2$. If $X\ge3$, then $V(X)=V(X+t)=0$ and the path stays in $C_0$. If $2\le X<3$, the height of $p(t)$ is at least $(1-t)(3-X)\ge0$ and $(1-t)(3-X)-(3-X-t)=t(X-2)\ge0$, so the height is at least $V(X+t)$, and the path stays in $C_0$ again. Both contradict $p(t_1)\in F\subset H$.

So $V(X)=3-X$, $Z\ge3-X$, and the height of $p(t)$ satisfies, with $\xi=X+t$,

**(2.2)** $\ Z-t(3-X)\ge(1-t)(3-X)=h_\xi(X)$.

*(b) If $p(t)\in F$, then $t>\frac12$.* Write $p(t)=\Psi(X_*,t_*)$ with $X_*\in(\frac12,2)$, $t_*\in(\frac12,1)$ and $\xi=X+t=X_*+t_*$. By (2.2), $h_\xi(X_*)\ge h_\xi(X)$. Both $X$ and $X_*$ are $\le\min(\xi,2)$, so $X_*\ge X$ by (2.1), and $t=\xi-X\ge\xi-X_*=t_*>\frac12$.

*(c) $p(t')\in C_0\cup E$ for every $t'\in[0,\frac12)$.* Let $t'\in[0,\frac12)$ and $p(t')=(\xi',z')\notin C_0$. Then $t'>0$, $\xi'=X+t'$, and by (2.2) $0<h_{\xi'}(X)\le z'<V(\xi')$. Let $m=\min(\xi',2)$, so $X<m$. Then $h_{\xi'}(m)=3-\xi'=V(\xi')$ in both cases $m=\xi'$ and $m=2$ (note $0<\xi'<3$). By (2.1) there is a unique $X'\in[X,m)$ with $h_{\xi'}(X')=z'$. In other words
$$p(t')=\Psi(X',s'),\qquad s'=\xi'-X'\in(0,t']\subset(0,\tfrac12),\qquad X'\in(0,2).$$
It remains to show $X'>\frac12$. Suppose $X'\le\frac12$. By (b), $t_1>\frac12>t'$. The path has slope $-(3-X)\le-(3-X')$, and $-(3-X')$ is the slope of the leaf of $X'$. Both pass through $p(t')$. So the height of $p(t_1)$ is at most the height of the line containing the leaf of $X'$ at the first coordinate $\xi_1=X+t_1$, which is $h_{\xi_1}(X')$. On the other hand $p(t_1)=\Psi(X_1,\tau_1)$ with $X_1\in(\frac12,2)$, so its height is $h_{\xi_1}(X_1)$. Thus $h_{\xi_1}(X_1)\le h_{\xi_1}(X')$, where $X_1,X'\le\min(\xi_1,2)$. By (2.1) $X_1\le X'\le\frac12$, a contradiction. Hence $p(t')\in E$.

*(d) Conclusion.* If $t\le\frac12$, the left side of the claim is $0$ by (b). If $t>\frac12$, the left side is at most $t-\frac12\le\frac12$ by (b), and the right side is at least $\frac12$ by (c). $\square$

**Consequence.** For $0<\delta<1$, $\theta=\min(\delta,1-\delta)$ and $\beta=\delta\mathbf 1_H+\theta(\mathbf 1_F-\mathbf 1_E)$ we have $0\le\beta\le1$ and, for every path and every $t\in[0,1]$,

**(2.3)** $\displaystyle\int_0^t\beta(p(t'))\,dt'\le\delta\operatorname{mes}\{t'\le t:p\in H\}+\theta\operatorname{mes}\{t'\le t:p\in C_0\}\le\delta t,$

because $\theta\le\delta$ and $H\cap C_0=\emptyset$. Moreover $\int\beta=9\delta+\frac38\theta=9(\delta+\frac\theta{24})$.

### 2.3 Lemma 2 (from the density to a set)

**Lemma 2.** For every $\delta\in(0,1)$ there is a compact set $B_0\subset H$ with $|B_0|\ge9\bigl(\delta+\frac{\theta}{48}\bigr)$ and
$$\operatorname{mes}(B_0\cap[x,y])<\delta|x-y|\qquad\text{for all }x\in C_0,\ y\in[x,T_0(x)],\ y\ne x .$$

*Proof.* Let $0<\delta'<\delta$ and $\theta'=\min(\delta',1-\delta')$. Let $G=H\setminus(\overline E\cup\overline F)$ and
$$d_G=\delta',\qquad d_E=\delta'-\theta'\in[0,1),\qquad d_F=\delta'+\theta'\in(0,1].$$
$E,F,G$ are disjoint, open and bounded, and they fill $H$ up to a null set. For $h>0$ let $Q_d=\bigcup_{i\in\mathbb Z}[ih,ih+dh]$ if $d\in(0,1]$, and $Q_0=\emptyset$. For every bounded interval $I$

**(2.4)** $\ \operatorname{mes}(Q_d\cap I)\le d|I|+h$,

since $\operatorname{mes}(Q_d\cap I')=d|I'|$ if $|I'|\in h\mathbb Z$. For $\rho>0$ and $R\in\{E,F,G\}$ let
$$B_R=\{(\xi,z)\in\mathbb R^2:\ \operatorname{dist}((\xi,z),\mathbb R^2\setminus R)\ge\rho,\ \xi\in Q_{d_R}\},\qquad B_0=B_E\cup B_F\cup B_G .$$
$B_R$ is a compact subset of $R$. So $B_0$ is a compact subset of $H$, and $\operatorname{dist}(B_0,C_0)\ge\rho$.

Let $p$ be the path of $x\in C_0$. Since $|p(t)-x|\le\sqrt{10}\,t$, we have $p(t)\notin B_0$ for $t<t_0:=\rho/\sqrt{10}$. The sets $\{t\in[0,1]:p(t)\in E\}$, $\{p\in F\}$, $\{p\in H\}$ are intervals (convexity), and $\{p\in G\}$ is an interval minus two intervals, so it consists of at most three intervals. The first coordinate of $p(t)$ is $X+t$. So (2.4), applied to at most five intervals, and (2.3) for $\delta'$ give
$$\operatorname{mes}\{t'\le t:p(t')\in B_0\}\le\sum_Rd_R\operatorname{mes}\{t'\le t:p(t')\in R\}+5h\le\delta't+5h .$$
If $5h<(\delta-\delta')t_0$, the right side is $<\delta t$ for $t\ge t_0$. For $0<t<t_0$ the left side is $0<\delta t$. By (1.1) this is the asserted inequality.

Area: let first $h\to0$ (the indicator of $\{\xi\in Q_d\}$ tends weakly to $d$), then $\rho\to0$, then $\delta'\to\delta$. Then $|B_0|$ tends to $\delta'|H|+\theta'(|F|-|E|)=9(\delta'+\theta'/24)$ after the first two limits, and to $9(\delta+\theta/24)$ after the third. So $|B_0|\ge9(\delta+\theta/48)$ for a suitable choice of $\delta'$, then $\rho$, then $h$ (where $h$ also satisfies $5h<(\delta-\delta')\rho/\sqrt{10}$). $\square$

*Remark.* The margin $\rho$ around the common boundaries of $E,F,G$ guarantees that a path which runs along a boundary leaf causes no problem, and that the inequality is strict.

From now on, for each $\delta$ we fix a set $B_0=B_0(\delta)$ as in Lemma 2 and put $\rho=\rho(\delta)=\operatorname{dist}(B_0,C_0)>0$. Since the points $(\pm3,Z)$, $Z\ge0$, belong to $C_0$,

**(2.5)** $\ B_0\subset\{(X,Z):\ |X|\le3-\rho,\ 0<Z<3\}$.

### 2.4 Lemma 3 (stability)

**Lemma 3.** There is $r=r(\delta)\in(0,\rho)$ with the following property. If $x\in C_0$, $|x'-x|\le r$ and $|y'-T_0(x)|\le r$, then $\operatorname{mes}(B_0\cap[x',z])\le\delta|x'-z|$ for all $z\in[x',y']$.

*Proof.* Otherwise there are $x_k\in C_0$ and $x_k',y_k'$, $z_k\in[x_k',y_k']$ with $|x_k'-x_k|\le\frac1k$, $|y_k'-T_0(x_k)|\le\frac1k$ and $\operatorname{mes}(B_0\cap[x'_k,z_k])>\delta|x'_k-z_k|$. The segments $[x_k',z_k]$ meet the bounded set $B_0$ and have length at most $\sqrt{10}+2$. So we can pass to a subsequence with $x_k\to x\in C_0$, $x_k'\to x$, $y_k'\to T_0(x)$, $z_k\to z\in[x,T_0(x)]$. Since $[x_k',z_k]$ meets $B_0$ and $\operatorname{dist}(x_k',B_0)\ge\rho-\frac1k$, we have $|x-z|\ge\rho>0$. As $B_0$ is closed, $\limsup_k\mathbf 1_{B_0}(q_k)\le\mathbf 1_{B_0}(q)$ if $q_k\to q$. By Fatou's lemma for $1-\mathbf 1_{B_0}$,
$$\delta\le\limsup_k\int_0^1\mathbf 1_{B_0}(x_k'+\tau(z_k-x_k'))\,d\tau\le\int_0^1\mathbf 1_{B_0}(x+\tau(z-x))\,d\tau=\frac{\operatorname{mes}(B_0\cap[x,z])}{|x-z|},$$
which contradicts Lemma 2. $\square$

## 3. Theorem 1 for $n=2$

### 3.1 The set $C_N$

Let $V_{\rm per}$ be the $8$-periodic function that equals $V$ on $[-4,4]$. It equals $V$ on $[-5,5]$, and its mean value is $\frac98$. Let
$$\eta=\frac1N,\quad J=N^2,\quad\varepsilon=\frac98\eta,\quad w=\Bigl(8J+\frac{2(1-\varepsilon)}{\varepsilon}\Bigr)^{-1},\quad b_1=\frac{w(1-\varepsilon)}{\varepsilon},\quad\sigma=\frac{w}{14N}.$$
Then $8wJ+2b_1=1$, $w\le\frac1{8N^2}$ and $b_1\le\frac w\varepsilon\le\frac1{9N}$. Let $c_j=b_1+8w(j-\frac12)$ and $I_j=[c_j-4w,c_j+4w]$, $j=1,\dots,J$; these intervals fill $[b_1,1-b_1]$. Define a continuous function $g:[0,1]\to[0,4\varepsilon]$ by
$$g=0\ \text{on }[0,b_1],\qquad g(x_1)=\eta V\Bigl(\frac{x_1-c_j}w\Bigr)\ \text{on }I_j,\qquad g(x_1)=4\varepsilon\,\frac{x_1-(1-b_1)}{b_1}\ \text{on }[1-b_1,1].$$
Then $\int_0^1g=9Jw\eta+2\varepsilon b_1=\varepsilon(8wJ+2b_1)=\varepsilon$. Let
$$C_N=\bigl\{(x_1,x_2)\in[\sigma,1-\sigma]^2:\ |x_2-\tfrac12|\ge\tfrac12g(x_1)\bigr\}.$$
This is a compact subset of $(0,1)^2$. The section at $x_1$ has length $\ell(x_1)=1-2\sigma-g(x_1)$, which is $\ge\frac12$ for $N\ge10$. So $s_N:=\mu(C_N)=\int_\sigma^{1-\sigma}(1-2\sigma-g)$, and

**(3.1)** $\ 1-\varepsilon-4\sigma\le s_N\le1-\varepsilon,\qquad\text{so } \varepsilon\le1-\mu(C_N)\le\varepsilon+4\sigma\le\varepsilon\,(1+\tfrac1N).$

In particular $\mu(C_N)<1$ and $\mu(C_N)\to1$. The set $C_N$ does not depend on $\delta$.

### 3.2 The Knothe map

For $x\in C_N$ put
$$T_1(x_1)=\frac1{s_N}\int_\sigma^{x_1}(1-2\sigma-g),\qquad T_2(x_1,x_2)=\begin{cases}\dfrac{x_2-\sigma}{\ell(x_1)},&x_2\le\frac12-\frac12g(x_1),\\[2mm]1-\dfrac{1-\sigma-x_2}{\ell(x_1)},&x_2\ge\frac12+\frac12g(x_1).\end{cases}$$
If both conditions hold, then $g(x_1)=0$, $x_2=\frac12$, and both formulas give $\frac12$. So $T=(T_1,T_2)$ is well defined and continuous on $C_N$ (two closed pieces). $T_1$ is increasing and maps $[\sigma,1-\sigma]$ onto $[0,1]$. For fixed $x_1$, $T_2(x_1,\cdot)$ is nondecreasing and pushes the uniform distribution on the section of $C_N$ to the uniform distribution on $(0,1)$ (the two parts are mapped affinely, with slope $1/\ell$, onto $[0,\frac12]$ and $[\frac12,1]$). Hence for bounded Borel $f$
$$\int f\circ T\,d\mu_{C_N}=\frac1{s_N}\int_\sigma^{1-\sigma}\ell(x_1)\int_0^1f(T_1(x_1),y_2)\,dy_2\,dx_1=\int_0^1\!\int_0^1f(y_1,y_2)\,dy_2\,dy_1 .$$
So $T$ is a continuous representative of the Knothe map. It satisfies $T_2(x_1,1-x_2)=1-T_2(x_1,x_2)$ and maps $C_N\cap\{x_2\le\frac12\}$ into $\{y_2\le\frac12\}$.

**The drift.** Let $T_1^0(x_1)=\frac1{1-\varepsilon}\int_0^{x_1}(1-g)$ and $u^0(x_1)=T_1^0(x_1)-x_1=\frac1{1-\varepsilon}\int_0^{x_1}(\varepsilon-g)$. The numerators of $T_1$ and $T_1^0$ differ by at most $3\sigma$, the denominators by at most $4\sigma$, and $s_N\ge\frac12$. So
$$|T_1-T_1^0|\le\frac{3\sigma}{s_N}+\frac{4\sigma}{s_N}\le14\sigma=\frac wN\qquad\text{on }[\sigma,1-\sigma].$$
Further:

- on $[0,b_1]$: $u^0=\frac{\varepsilon x_1}{1-\varepsilon}\in[0,w]$, and $u^0(b_1)=w$;
- on $I_j$: since $\int_{I_i}(\varepsilon-g)=8w\varepsilon-9w\eta=0$ for each $i$, $u^0=w$ at the ends of $I_j$, and $|u^0-w|\le\frac{8w\cdot3\eta}{1-\varepsilon}\le\frac{48w}N$ on $I_j$;
- on $[1-b_1,1]$: $u^0$ is concave (its derivative $\frac{\varepsilon-g}{1-\varepsilon}$ decreases), $u^0(1-b_1)=w$, $u^0(1)=0$, so $u^0\ge0$.

So for $u=T_1-x_1$:

**(3.2)** $\ \bigl|\frac uw-1\bigr|\le\frac{49}N$ on $\bigcup_jI_j$; $\quad x_1+u\le b_1+w(1+\frac1N)$ on $[\sigma,b_1]$; $\quad x_1+u\ge1-b_1-\frac wN$ on $[1-b_1,1-\sigma]$.

### 3.3 The set $B_N$

Let $\mathcal A_j^\pm(X,Z)=(c_j+wX,\ \frac12\pm\frac\eta2Z)$ and $B_N=\bigcup_{j=1}^J\bigl(\mathcal A_j^+(B_0)\cup\mathcal A_j^-(B_0)\bigr)$. If $(x_1,x_2)\in\mathcal A_j^\pm(H)$, then $x_1\in I_j$ and $0<|x_2-\frac12|<\frac\eta2V((x_1-c_j)/w)=\frac12g(x_1)$. So $B_N\subset K\setminus C_N$ for $N\ge4$. The $2J$ sets are disjoint compact sets, and
$$\mu(B_N)=2J\cdot\frac{w\eta}2|B_0|\ge9Jw\eta\Bigl(\delta+\frac\theta{48}\Bigr)=(1-2b_1)\,\varepsilon\Bigl(\delta+\frac\theta{48}\Bigr).$$
With (3.1) and $b_1\le\frac1{9N}$,

**(3.3)** $\displaystyle\ \frac{\mu(B_N)}{1-\mu(C_N)}\ge\frac{1-\frac{2}{9N}}{1+\frac1N}\Bigl(\delta+\frac\theta{48}\Bigr)\ge\Bigl(1-\frac2N\Bigr)\Bigl(\delta+\frac\theta{48}\Bigr),$

and the right side is $\ge\delta+\frac\theta{96}$ for $N\ge N_0(\delta)$.

### 3.4 Condition (I)

Let $x\in C_N$ and $y=T(x)$. By the symmetry $x_2\mapsto1-x_2$ we may assume $x_2\le\frac12$. Then $[x,y]\subset\{x_2\le\frac12\}$ and only the sets $\mathcal A_j^-(B_0)$ can meet $[x,y]$. By (2.5), $\mathcal A_j^-(B_0)\subset\{|x_1-c_j|\le(3-\rho)w\}$. Let $N>49\max(1,1/\rho)$.

*$x_1<b_1$.* By (3.2) $[x,y]$ lies in $\{x_1\le b_1+w(1+\frac1N)\}$, while $B_N\subset\{x_1\ge c_1-(3-\rho)w\}=\{x_1\ge b_1+(1+\rho)w\}$. So $[x,y]\cap B_N=\emptyset$.

*$x_1>1-b_1$.* By (3.2) $[x,y]$ lies in $\{x_1\ge1-b_1-\frac wN\}$, while $B_N\subset\{x_1\le1-b_1-w\}$. So $[x,y]\cap B_N=\emptyset$.

*$x_1\in I_j$.* Put $\tilde x=(\mathcal A_j^-)^{-1}(x)=(X,Z)$ and $\tilde y=(\mathcal A_j^-)^{-1}(y)$. Then $|X|\le4$ and $Z=\frac2\eta(\frac12-x_2)\ge\frac1\eta g(x_1)=V(X)$, so $\tilde x\in C_0$. Since $\frac12-y_2=\frac{\frac12-x_2-\frac12g(x_1)}{\ell(x_1)}$,
$$\tilde y=\Bigl(X+\frac uw,\ \frac{Z-V(X)}{\ell(x_1)}\Bigr),\qquad\ell(x_1)=1-2\sigma-\eta V(X)\in\bigl[1-\tfrac4N,1\bigr].$$
The first coordinates of $[\tilde x,\tilde y]$ lie in $[-4,5+\frac{49}N]$. In these coordinates the neighbouring sets $\mathcal A_{j\pm1}^-(B_0)$ lie in $\{5+\rho\le\pm X\le11-\rho\}$. So $[x,y]\cap B_N=[x,y]\cap\mathcal A_j^-(B_0)$.

- If $Z>10$, both end points have second coordinate $>7$, so $[\tilde x,\tilde y]\cap B_0=\emptyset$.
- If $Z\le10$, then for $N\ge8$
$$|\tilde y-T_0(\tilde x)|\le\Bigl|\frac uw-1\Bigr|+(Z-V(X))\Bigl(\frac1{\ell(x_1)}-1\Bigr)\le\frac{49}N+10\cdot\frac8N=\frac{129}N .$$
For $N\ge129/r$ Lemma 3 (with $x=x'=\tilde x$, $y'=\tilde y$) gives $\operatorname{mes}(B_0\cap[\tilde x,z])\le\delta|\tilde x-z|$ for all $z\in[\tilde x,\tilde y]$. By (1.1) this is (I) for $x$.

So $B_N$ satisfies (I) for all $N\ge N_0(\delta)$. Together with (3.3) this proves Theorem 1 for $n=2$ with $c=\frac1{96}$. $\square$

## 4. Theorem 2 for $n=2$ (the disc)

### 4.1 Two general lemmas

**Lemma 4 (gluing).** Let $\Omega\subset\mathbb R^2$ be a bounded open convex set, $\Gamma_1,\dots,\Gamma_m$ closed segments, $P$ a finite set and $\Phi:\overline\Omega\to\mathbb R$ continuous. Assume that $\Phi$ is $C^2$ in $\Omega\setminus\bigcup\Gamma_i$ with $D^2\Phi\ge m_0I$ there, $m_0>0$. Assume also that every point $q\in\Omega\cap\bigcup\Gamma_i$, $q\notin P$, has a neighbourhood that is divided by exactly one $\Gamma_i$ into two parts $O^-,O^+$, that $\nabla\Phi$ extends continuously to $\Gamma_i$ from both sides, and that $\langle\nabla\Phi^+(q)-\nabla\Phi^-(q),\nu\rangle\ge0$, where $\nu$ is the unit normal of $\Gamma_i$ pointing from $O^-$ to $O^+$. Then $f=\Phi-\frac{m_0}2|y|^2$ is convex on $\overline\Omega$.

*Proof.* Let $p,q\in\Omega$ be such that $[p,q]$ contains no point of $P$ and is not parallel to any $\Gamma_i$. Then $\varphi(\tau)=f(p+\tau(q-p))$ is continuous, $C^2$ outside a finite set, and $\varphi''\ge0$ outside this set. At a crossing point with $\Gamma_i$, from $O^-$ to $O^+$, the tangential derivatives of $\Phi$ from both sides agree because $\Phi$ is continuous. So $\nabla\Phi^+-\nabla\Phi^-=\lambda\nu$ with $\lambda\ge0$, and $\varphi'$ jumps by $\lambda\langle\nu,q-p\rangle\ge0$. Hence $\varphi$ is convex. The pairs $(p,q)$ of this kind are dense in $\Omega\times\Omega$: the excluded pairs lie in finitely many sets of the form $\{\det(p-e,q-e)=0\}$, $\{\det(q-p,v)=0\}$. Since $f$ is continuous, it is convex on $\overline\Omega$. $\square$

**Lemma 5 (the inverse map).** Let $\Omega,\Phi$ be as in Lemma 4. Assume that $\Omega\setminus\bigcup\Gamma_i$ has finitely many components $U_i$ ("cells") with $|\partial U_i|=0$, that $S=\nabla\Phi$ on $U_i$ extends to a $C^1$ map $S_i$ in a neighbourhood of $\overline{U_i}$, and that $\det DS=s\in(0,1)$ in all cells. Let
$$\Phi^*(x)=\max_{y\in\overline\Omega}(\langle x,y\rangle-\Phi(y)),\quad x\in\mathbb R^2,\qquad C=\bigcup_iS_i(\overline{U_i}).$$
Then $\Phi^*$ is a finite convex $C^1$ function on $\mathbb R^2$, $T=\nabla\Phi^*:\mathbb R^2\to\overline\Omega$ is Lipschitz, $T(S_i(y))=y$ for $y\in\overline{U_i}$, and $C$ is compact with $|C|=s|\Omega|$. If $C\subset\Omega$ and $\mu$ is the normalized Lebesgue measure on $\Omega$, then $\mu(C)=s$ and $T$ is a continuous representative of the Brenier map from $\mu_C$ to $\mu$.

*Proof.* By Lemma 4 the function $y\mapsto\langle x,y\rangle-\Phi(y)$ is strongly concave on $\overline\Omega$. So it has a unique maximum point $T(x)$, and for $y=T(x)$, $y'=T(x')$
$$\langle x,y\rangle-\Phi(y)\ge\langle x,y'\rangle-\Phi(y')+\tfrac{m_0}2|y-y'|^2,\qquad\langle x',y'\rangle-\Phi(y')\ge\langle x',y\rangle-\Phi(y)+\tfrac{m_0}2|y-y'|^2 .$$
Adding, $m_0|y-y'|^2\le\langle x-x',y-y'\rangle$, so $|T(x)-T(x')|\le|x-x'|/m_0$. By the definition of $\Phi^*$ as a maximum,
$$0\le\Phi^*(x')-\Phi^*(x)-\langle x'-x,T(x)\rangle\le\langle x'-x,T(x')-T(x)\rangle\le|x'-x|^2/m_0,$$
so $\nabla\Phi^*=T$. If $y\in U_i$, then $\Phi$ is convex on $\overline\Omega$ and differentiable at $y$, so $y$ maximizes $\langle S(y),\cdot\rangle-\Phi$, that is, $T(S(y))=y$. By continuity $T\circ S_i=\mathrm{id}$ on $\overline{U_i}$. In particular $S$ is injective on $\bigcup U_i$. So $|S(\bigcup U_i)|=s\sum|U_i|=s|\Omega|$, and $C\setminus S(\bigcup U_i)\subset\bigcup S_i(\partial U_i)$ is a null set. For a Borel set $M\subset\Omega$ the set $\{x\in C:T(x)\in M\}$ equals $S(M\cap\bigcup U_i)$ up to a null set, so it has area $s|M|$. Hence $T_\#\mu_C=\mu$. Since $T$ is the gradient of a finite convex function on $\mathbb R^2$, it is the Brenier map. $\square$

### 4.2 Parameters and the potential

Let $\eta=\frac1N$, $\alpha=N^{-1/2}$, $w=N^{-4}$, $b=\frac1N$, and
$$s=\Bigl(1+\eta\bigl(\tfrac98+\alpha\bigr)\Bigr)^{-1},\qquad b_1=\frac{2w}{3(1-\sqrt s)} .$$
For $N\ge3$ we have $\eta(\frac98+\alpha)\le1$, so $1-\sqrt s\ge\frac{1-s}2\ge\frac{9\eta}{32}\ge\frac\eta4$. Hence $b_1\le\frac{8w}{3\eta}\le3N^{-3}$ and $2b_1<b$.

*The function $L$.* $L:[0,1]\to[1,\infty)$ is defined by
$$L=\tfrac1{\sqrt s}\text{ on }[0,b_1],\quad L\text{ affine on }[b_1,2b_1],\quad L=\tfrac1s\text{ on }[2b_1,b],\quad L(y_1)=1+\eta\Bigl(V_{\rm per}\bigl(\tfrac{y_1-b}w-\tfrac{15}8\bigr)+\alpha\Bigr)\text{ on }[b,1].$$
It is continuous ($V_{\rm per}(-\frac{15}8)=\frac98$) and piecewise affine. Let $n_b$ be the number of its breakpoints in $(0,1)$ (including $b_1,2b_1,b$) and $\Gamma=\sup|(1/L)'|\in(0,\infty)$. These numbers depend only on $N$.

*The number $M$ of sectors.* Let $t=\tan\frac\pi M$ (in Section 4 the letter $t$ denotes this number, not the time parameter of Section 2), where $M=M_N$ is so large that

**(4.1)** $\ t^2\le w,\qquad 2n_b\Gamma t^2\le\frac wN .$

*The function $A$.* $A$ is continuous on $[0,1]$, $A(0)=0$, $A'(0+)=0$, $A''=sL$ between consecutive breakpoints, and at each breakpoint $A'$ jumps by $\gamma:=2\Gamma t^2$. Let
$$d(y_1)=y_1-A'(y_1),\qquad d_0(y_1)=\int_0^{y_1}(1-sL).$$
Then $d=d_0-\gamma\cdot\#\{\text{breakpoints below }y_1\}$, so $d_0-\frac wN\le d\le d_0$. (At breakpoints $d$ has two one-sided values. We always use the value that belongs to the cell under consideration.)

**(4.2) Values of $d_0$.** On $[0,b_1]$: $d_0=(1-\sqrt s)y_1$, so $d_0(b_1)=\frac23w$. On $[b_1,2b_1]$ the function $1-sL$ decreases affinely from $1-\sqrt s$ to $0$, so $d_0$ increases from $\frac23w$ to $\frac32(1-\sqrt s)b_1=w$. On $[2b_1,b]$: $d_0=w$. On $[b,1]$: $1-sL=s\eta(\frac98-V_{\rm per})$, which has integral $0$ over each period of length $8w$ and absolute value at most $\frac{15}8\eta$; so $|d_0-w|\le15\eta w$. In particular, for $N\ge30$, $0\le d_0\le w(1+\frac{15}N)\le2w$ on $[0,1]$ and $d_0\ge\frac w2$ on $[b_1,1]$.

**(4.3) Claim.** $\psi(y_1):=y_1\bigl(1-\frac1{L(y_1)}\bigr)-d_0(y_1)\ge0$ on $[0,1]$.

*Proof.* On $[0,b_1]$, $\psi=0$. On $[b_1,2b_1]$: $\frac1L\le\sqrt s$, and $d_0\le(1-\sqrt s)y_1$ because $1-sL\le1-\sqrt s$ on $[0,2b_1]$. On $[2b_1,b]$: $\psi=y_1(1-s)-w\ge2b_1(1-s)-w=\frac43(1+\sqrt s)w-w>0$. On $[b,1]$: $1-\frac1L\ge\frac{\eta\alpha}{1+\eta\alpha}\ge\frac{\eta\alpha}2$, so $\psi\ge\frac{b\eta\alpha}2-2w=\frac12N^{-5/2}-2N^{-4}>0$ for $N\ge3$. $\square$

*The potential.* Let $\Sigma=\{y:y_1>0,\ |y_2|<ty_1\}$, a sector with opening angle $2\pi/M$, and let $R$ be the rotation by $2\pi/M$. Let
$$\Phi(y)=A(y_1)+\frac{y_2^2}{2L(y_1)}\quad\text{on }\overline\Sigma\cap\overline{\mathbb D},\qquad\Phi(R^iy)=\Phi(y),\quad i=1,\dots,M-1 .$$
This is well defined and continuous on $\overline{\mathbb D}$, because $\Phi$ is even in $y_2$ and $R$ maps the ray $y_2=-ty_1$ onto the ray $y_2=ty_1$ and preserves $|y|$, hence $y_1$. $\Phi$ is invariant under the dihedral group $\mathcal D_M$ of order $2M$ generated by $R$ and $(y_1,y_2)\mapsto(y_1,-y_2)$. The interfaces are the $M$ rays $R^i\{y_2=ty_1\}$ and the segments $R^i\{y_1=\beta,|y_2|\le t\beta\}$, $\beta$ a breakpoint; $P$ is the set of their end points and common points. The cells in $\Sigma$ are the sets $\Sigma\cap\mathbb D\cap\{\beta<y_1<\beta'\}$ with consecutive breakpoints (or $0$, $1$) $\beta<\beta'$.

### 4.3 Convexity

In a cell in $\Sigma$, where $L$ is affine,
$$S=\nabla\Phi=\Bigl(A'+\omega,\ \frac{y_2}L\Bigr),\quad\omega=\Bigl(\frac1L\Bigr)'\frac{y_2^2}2,\qquad D^2\Phi=\begin{pmatrix}sL+\dfrac{L'^2y_2^2}{L^3}&-\dfrac{L'y_2}{L^2}\\[2mm]-\dfrac{L'y_2}{L^2}&\dfrac1L\end{pmatrix},\qquad\det D^2\Phi=s .$$
The trace is positive and bounded by some $\Lambda=\Lambda(N,M)$. So $D^2\Phi\ge m_0I$ with $m_0=s/\Lambda$. Also $|\omega|\le\frac12\Gamma t^2\le\frac wN$, and $\omega=0$ in the cells with $y_1<b_1$.

*Jumps at $y_1=\beta$.* $S_2$ is continuous, and $S_1$ jumps (from left to right) by $\gamma+\bigl[(\frac1L)'\bigr]\frac{y_2^2}2\ge2\Gamma t^2-2\Gamma\cdot\frac{t^2}2>0$.

*Jumps at the rays.* Let $Q=\{y:0\le y_2\le ty_1\}$. On a closed cell, intersected with $Q$, we have $S_2\ge0$ and

**(4.4)** $\ tS_1-S_2\ge t\Bigl(y_1-d+\omega-\frac{y_1}L\Bigr)=t(\psi+d_0-d+\omega)\ge0.$

Indeed $\psi\ge0$; if the cell has $y_1<b_1$, then $d=d_0$ and $\omega=0$; for all other cells $d_0-d\ge\gamma=2\Gamma t^2\ge|\omega|$. So **$S$ maps (each closed cell) $\cap\,Q$ into $Q$.** On the ray $y_2=ty_1$ the unit normal that points out of $\Sigma$ is $\nu=(-\sin\frac\pi M,\cos\frac\pi M)$, and $\langle S,\nu\rangle=\cos\frac\pi M\,(S_2-tS_1)\le0$ from the side of $\Sigma$. The reflection in the line of this ray belongs to $\mathcal D_M$, so on the other side the derivative in the direction $\nu$ is $-\langle S,\nu\rangle$. The jump is $-2\langle S,\nu\rangle\ge0$. By symmetry the same holds at all rays.

So Lemmas 4 and 5 apply with $\Omega=\mathbb D$. We get the map $T$ and the compact set $C=C_N$ with $|C|=s\pi$.

*$C_N\subset\mathbb D$.* By symmetry consider $S(y)$ on closed cells in $\overline\Sigma$. If the cell has $y_1\le b_1$, then $S(y)=\sqrt s\,y$ and $|S(y)|\le\sqrt s<1$. Otherwise $S_1\ge0$ by (4.4), and for $N\ge12$ by (4.2)
$$S_1=y_1-d+\omega\le y_1-\frac w2+\frac wN+\frac wN\le y_1-\frac w4 .$$
(Here $d\ge d_0-\frac wN\ge\frac w2-\frac wN$; for $N\ge12$, $\frac12-\frac2N\ge\frac13$.) So $|S(y)|^2\le(y_1-\frac w4)^2+y_2^2<|y|^2\le1$. Hence $C_N\subset\mathbb D$, and by Lemma 5 $T$ is a continuous representative of the Brenier map from $\mu_{C_N}$ to $\mu$, with $\mu(C_N)=s<1$ and
$$1-\mu(C_N)=1-s\le\eta\bigl(\tfrac98+\alpha\bigr)\to0 .$$
$C_N$ does not depend on $\delta$. Since $\Phi\circ g=\Phi$ for $g\in\mathcal D_M$, we have $T\circ g=g\circ T$ and $g(C_N)=C_N$.

### 4.4 The set $B_N$

For $j\ge1$ let $\hat y_j=b+w(8j+\frac{15}8)$, $\mathcal J=\{j\ge1:\hat y_j\le1-10w\}$, and let $\mathcal A_j$ be the affine bijection
$$\mathcal A_j(p)=\Bigl(\frac{p_1-\hat y_j}w+1,\ \frac{tp_1-p_2}{\eta t\hat y_j}\Bigr),\qquad B_j=\mathcal A_j^{-1}(B_0),\qquad B_N=\bigcup_{g\in\mathcal D_M}\bigcup_{j\in\mathcal J}g(B_j).$$
If $p\in B_j$, then $p_1\in(\hat y_j-4w,\hat y_j+2w)$ and $tp_1-p_2\in(0,3\eta t\hat y_j)$. So $p_2<tp_1$, $p_2>t\hat y_j(1-\frac{4w}b-3\eta)>0$ (for $N\ge4$), and $|p|\le p_1\sqrt{1+t^2}\le(1-8w)(1+\frac w2)<1$. So $B_j\subset\mathbb D\cap\operatorname{int}Q$. The sets $g(B_j)$ are compact and pairwise disjoint: the intervals $(\hat y_j-4w,\hat y_j+2w)$ are disjoint and have mutual distance at least $2w$, and the $2M$ half-sectors $gQ$ have disjoint interiors.

*Measure.* $|B_j|=w\eta t\hat y_j|B_0|$, and $M\tan\frac\pi M\ge\pi$. If $j_{\max}=\max\mathcal J$, then $\hat y_{j_{\max}}>1-18w$, and since $8w\hat y_j\ge\int_{\hat y_{j-1}}^{\hat y_j}\xi\,d\xi$ (with $\hat y_0=b+\frac{15}8w$),
$$\sum_{j\in\mathcal J}8w\hat y_j\ge\tfrac12\bigl(\hat y_{j_{\max}}^2-\hat y_0^2\bigr)\ge\tfrac12\bigl((1-18w)^2-(b+2w)^2\bigr).$$
Hence
$$\mu(B_N)=\frac{2Mt}\pi\cdot\frac{\eta|B_0|}8\sum_{j\in\mathcal J}8w\hat y_j\ge\frac98\eta\Bigl(\delta+\frac\theta{48}\Bigr)\bigl((1-18w)^2-(b+2w)^2\bigr),$$

**(4.5)** $\displaystyle\ \frac{\mu(B_N)}{1-\mu(C_N)}\ge\Bigl(\delta+\frac\theta{48}\Bigr)\cdot\frac{\frac98\bigl((1-18w)^2-(b+2w)^2\bigr)}{\frac98+\alpha}\longrightarrow\delta+\frac\theta{48}\quad(N\to\infty),$

so the ratio is $\ge\delta+\frac\theta{96}$ for $N\ge N_0(\delta)$.

### 4.5 Condition (I) and $B_N\cap C_N=\emptyset$

Let $x\in C_N$ and $y=T(x)$. By Lemma 5, $x=S_i(y)$ for a closed cell $\overline{U_i}\ni y$. By the symmetry under $\mathcal D_M$ we may assume that the cell lies in $\overline\Sigma$ and $y\in Q$. Then $x\in Q$ by (4.4), and $[x,y]\subset Q$ since $Q$ is convex. So only the sets $B_j$, $j\in\mathcal J$ (with $g=\mathrm{id}$), can meet $[x,y]$. We have $x_1=y_1-d+\omega$ and $x_2=y_2/L$. By (4.2),

**(4.6)** $\ -\frac{2w}N\le y_1-x_1=d-\omega\le w\bigl(1+\frac{16}N\bigr).$

So for $N>16$ $[x,y]$ meets at most one of the sets $B_j$, because the distance between two of them in the direction $x_1$ is at least $2w$.

**Claim.** If $[x,y]$ meets $B_j$, $j\in\mathcal J$, then there is $x^0\in C_0$ with $\mathcal A_j(y)=T_0(x^0)$ and $|\mathcal A_j(x)-x^0|\le\frac{95}N+N^{-1/2}$.

*Proof.* Let $\mathcal A_j(y)=(Y,\zeta)$ and $\mathcal A_j(x)=(X,Z)$. Then $\zeta\ge0$ since $y\in Q$. Let $p\in[x,y]\cap B_j$. The first coordinate $\frac{p_1-\hat y_j}w+1$ of $\mathcal A_j(p)$ lies in $(-3,3)$, and by (4.6) $p_1\le\max(x_1,y_1)\le y_1+\frac{2w}N$ and $p_1\ge\min(x_1,y_1)\ge y_1-w(1+\frac{16}N)$. So
$$-3-\tfrac2N\le Y\le4+\tfrac{16}N,\qquad Y-1\in[-5,5]\ \ (N\ge8).$$
Put $V'=V(Y-1)$. We have $y_1=\hat y_j+w(Y-1)\ge b+w(8+\frac{15}8-5)>b$, and $\frac{y_1-b}w-\frac{15}8=8j+(Y-1)$. So $L(y_1)=1+\eta(V'+\alpha)$, with $V'+\alpha\le4$. Put
$$x^0=(Y-1,\ \zeta+V')\in C_0,\qquad T_0(x^0)=(Y,\zeta)=\mathcal A_j(y).$$
*First coordinate.* $X=Y-\frac{d-\omega}w$, so $|X-(Y-1)|\le\frac{|d_0-w|+|d-d_0|+|\omega|}w\le\frac{17}N$.

*Second coordinate.* Since $y_2=ty_1-\eta t\hat y_j\zeta$,
$$tx_1-x_2=t(y_1-d+\omega)-\frac{ty_1-\eta t\hat y_j\zeta}L,\qquad\text{so}\qquad Z=\frac\zeta L+\frac{y_1}{\hat y_j}\cdot\frac{V'+\alpha}L-\frac{d-\omega}{\eta\hat y_j},$$
where we used $1-\frac1L=\frac{\eta(V'+\alpha)}L$. Now $1-\frac1L\le\frac4N$, $\bigl|\frac{y_1}{\hat y_j}-1\bigr|\le\frac{5w}b=5N^{-3}$ and $\frac{|d-\omega|}{\eta\hat y_j}\le\frac{2w}{\eta b}=2N^{-2}$. Therefore
$$|Z-(\zeta+V')|\le\frac{4\zeta}N+\alpha+4\Bigl(5N^{-3}+\frac4N\Bigr)+2N^{-2}\le\frac{4\zeta}N+\alpha+\frac{38}N .$$
If $\zeta\ge10$, then $Z\ge\frac{10}{1+4/N}-2N^{-2}>3$ for $N\ge4$, and $[\mathcal A_j(x),\mathcal A_j(y)]$ lies in $\{Z>3\}$ and does not meet $B_0$, a contradiction. So $\zeta<10$ and $|Z-(\zeta+V')|\le\frac{78}N+\alpha$. $\square$

Let $N$ be so large that $\frac{95}N+N^{-1/2}\le r(\delta)$.

*(I).* If $[x,y]$ meets no $B_j$, there is nothing to prove. If it meets $B_j$, then $[x,y]\cap B_N=[x,y]\cap B_j$, and by the claim and Lemma 3, applied with $x^0$, $x'=\mathcal A_j(x)$, $y'=\mathcal A_j(y)=T_0(x^0)$, we have $\operatorname{mes}(B_0\cap[\mathcal A_j(x),z])\le\delta|\mathcal A_j(x)-z|$ for all $z\in[\mathcal A_j(x),\mathcal A_j(y)]$. By (1.1) this is (I) for $x$.

*Disjointness.* Suppose $x\in C_N\cap B_N$. By symmetry $x\in B_j\subset\operatorname{int}Q$ for some $j\in\mathcal J$. Then $y=T(x)$ lies in a closed cell with $x=S_i(y)$; as $S$ maps each half-sector $gQ$ into itself and $x\in\operatorname{int}Q$, we have $y\in Q$. The claim gives $x^0\in C_0$ with $|\mathcal A_j(x)-x^0|\le r<\rho=\operatorname{dist}(B_0,C_0)$, but $\mathcal A_j(x)\in B_0$, a contradiction. So $B_N\subset\mathbb D\setminus C_N$.

With (4.5) this proves Theorem 2 for $n=2$ with $c=\frac1{96}$. $\square$

## 5. Dimension $n\ge3$

Let $K_2=(0,1)^2$ (Theorem 1) or $K_2=\mathbb D$ (Theorem 2), with normalized Lebesgue measure $\mu_2$, and let $C_N,B_N,T^{(2)}$ be the objects constructed above. Let $K=K_2\times(0,1)^{n-2}$. Choose $\sigma'=\sigma'_{N,n}\in(0,\frac14)$ with $2(n-2)\sigma'\le\frac1N(1-\mu_2(C_N))$ and put
$$C=C_N\times[\sigma',1-\sigma']^{n-2},\quad B=B_N\times(0,1)^{n-2},\quad T(x)=\bigl(T^{(2)}(x_1,x_2),\chi(x_3),\dots,\chi(x_n)\bigr),\quad\chi(\tau)=\frac{\tau-\sigma'}{1-2\sigma'} .$$

- $C\subset K$ is compact, $B\subset K\setminus C$, and $T$ is continuous on $C$. $\mu_C$ and $\mu$ are product measures and $\chi$ pushes the uniform distribution on $[\sigma',1-\sigma']$ to the one on $(0,1)$. So $T_\#\mu_C=\mu$.
- *Knothe:* $T$ is triangular and each $T_i$ is nondecreasing in $x_i$. *Brenier:* $T$ is the gradient of the convex function $\Phi^*(x_1,x_2)+\sum_{i\ge3}\frac{x_i^2/2-\sigma'x_i}{1-2\sigma'}$ on $\mathbb R^n$.
- *(I):* let $x\in C$, $y=T(x)$, and let $x',y'\in\mathbb R^2$ be the projections to the first two coordinates. Then $x'\in C_N$, $y'=T^{(2)}(x')$, and for $\lambda\in[0,1]$
$$\{\tau\in[0,\lambda]:x+\tau(y-x)\in B\}\subset\{\tau\in[0,\lambda]:x'+\tau(y'-x')\in B_N\}.$$
If $x'\ne y'$, the right side has measure $\le\delta\lambda$ by (I) for $B_N$ and (1.1). If $x'=y'$, it is empty since $x'\notin B_N$. By (1.1), which holds in $\mathbb R^n$ as well, $B$ satisfies (I) for $T$.
- *Measure:* $\mu(B)=\mu_2(B_N)$ and $1-\mu(C)=1-\mu_2(C_N)(1-2\sigma')^{n-2}\le1-\mu_2(C_N)+2(n-2)\sigma'\le(1+\frac1N)(1-\mu_2(C_N))$. So the ratio $\mu(B)/(1-\mu(C))$ is at least the two-dimensional ratio divided by $1+\frac1N$. By (3.3) and (4.5) it is $\ge\delta+\frac\theta{96}$ for $N\ge N_0(\delta)$, with $N_0(\delta)$ independent of $n$. Also $\mu(C)<1$ and $\mu(C)\to1$ as $N\to\infty$.

This proves Theorems 1 and 2 for all $n\ge2$ with $c=\frac1{96}$. $\square$

## 6. Corollary 3

Fix $n$, $\delta$ and $\kappa\in(-\infty,1]$. The function $\varphi=\varphi_{\kappa,\delta}$ is $C^1$ in a neighbourhood of $u=1$, $\varphi(1)=1$ and $\varphi'(1)=\delta$: for $\kappa\ne0$, $\varphi'(u)=\delta u^{\kappa-1}(\delta u^\kappa+1-\delta)^{\frac1\kappa-1}$, and for $\kappa=0$, $\varphi'(u)=\delta u^{\delta-1}$. So $\varphi(u)=1-\delta(1-u)+o(1-u)$ as $u\uparrow1$. Take $C=C_N$, $B=B_N$, $T=T_N$ from Theorem 1 or Theorem 2, $A=K\setminus B_N\supset C_N$, and $u_N=\mu(C_N)\in(0,1)$, $u_N\to1$. Then
$$\mu(A)=1-\mu(B_N)\le1-(\delta+c\,\theta)(1-u_N)=\varphi(u_N)-c\,\theta(1-u_N)+o(1-u_N)<\varphi(u_N)$$
for all large $N$. $\square$

## 7. Addition: Brenier maps in the cube

**Theorem 2′.** Theorem 2 holds with $K=(0,1)^n$ in place of $\mathbb D\times(0,1)^{n-2}$, with the same constant.

*Proof.* By Section 5 it is enough to treat $n=2$, $\Omega=(0,1)^2$. The proof is that of Section 4 with sectors replaced by horizontal strips. It is simpler, because the claim (4.3) is not needed.

*Parameters.* $\eta=\frac1N$, $\alpha=N^{-1/2}$, $s=(1+\eta(\frac98+\alpha))^{-1}$, $J=N^2$, $w=\bigl(8J+\frac{16}{9s\eta}\bigr)^{-1}$, $b_1=\frac{16w}{9s\eta}$. So $b_1+8wJ=1$, $w\le b_1\le\frac{2}{9sN}\to0$. Let
$$L=1+\eta\alpha\text{ on }[0,b_1],\qquad L(y_1)=1+\eta\bigl(V_{\rm per}(\tfrac{y_1-b_1}w-4)+\alpha\bigr)\text{ on }[b_1,1],$$
$n_b$ and $\Gamma$ as before; $\ell=\frac1{2\mathcal P}$ with an integer $\mathcal P$ so large that $2n_b\Gamma\ell^2\le\frac wN$; $\gamma=2\Gamma\ell^2$. Let $A$ be continuous, $A''=sL$ between breakpoints, $A'(0)=w$, with jumps $\gamma$ of $A'$ at the breakpoints. Let $d=y_1-A'$ and $d_0(y_1)=-w+\int_0^{y_1}(1-sL)$, so $d_0-\frac wN\le d\le d_0$. On $[0,b_1]$ we have $1-sL=\frac98s\eta$, so $d_0$ increases from $-w$ to $-w+\frac98s\eta b_1=w$. On $[b_1,1]$ $|d_0-w|\le15\eta w$ and $d_0(1)=w$, as in (4.2). On $[b_1-w,b_1]$ also $|d_0-w|\le\frac98\eta w$.

*Potential.* Let $m_k=(2k+1)\ell$, $k=0,\dots,\mathcal P-1$, and on $[0,1]\times[2k\ell,(2k+2)\ell]$
$$\Phi(y)=A(y_1)+m_ky_2-2k(k+1)\ell^2+\frac{(y_2-m_k)^2}{2L(y_1)} .$$
At $y_2=2k\ell$ the values from the strips $k-1$ and $k$ agree, since $m_{k-1}2k\ell-2(k-1)k\ell^2=m_k2k\ell-2k(k+1)\ell^2$. So $\Phi$ is continuous. In the cells
$$S_1=A'+\omega,\quad\omega=\Bigl(\frac1L\Bigr)'\frac{(y_2-m_k)^2}2,\quad S_2=m_k+\frac{y_2-m_k}L,\quad\det D^2\Phi=s .$$
At $y_2=2k\ell$ the component $S_1$ is continuous and $S_2$ jumps upwards by $2\ell(1-\frac1L)>0$. At a breakpoint $S_2$ is continuous and $S_1$ jumps by at least $\gamma-\Gamma\ell^2>0$. So Lemmas 4 and 5 apply. Since $L>1$, $S_2$ takes values in $(2k\ell,(2k+2)\ell)$ on the closed strip $k$. Since $A'$ is increasing, $A'(0)=w$, $A'(1)=1-d(1)\le1-w+\frac wN$ and $|\omega|\le\frac wN$, we have $S_1\in[w-\frac wN,1-w+\frac{2w}N]\subset(0,1)$ for $N\ge3$. So $C_N$ is a compact subset of $(0,1)^2$ with $\mu(C_N)=s$.

*The set $B_N$.* Let $\hat y_j=b_1+w(8j+4)$, $j=0,\dots,J-1$. In the upper half $Q=\{m_k\le y_2\le m_k+\ell\}$ of the strip $k$ use the coordinates $\mathcal A(p)=\bigl(\frac{p_1-\hat y_j}w+1,\frac{m_k+\ell-p_2}{\eta\ell}\bigr)$, and in the lower half the mirror image with respect to $y_2=m_k$ ($S$ commutes with this reflection on the strip $k$). $S$ maps each half-strip into itself. $B_N$ is the union of the $2\mathcal PJ=J/\ell$ copies $\mathcal A^{-1}(B_0)$. They lie in $\{b_1<p_1<1-2w\}$ and in the interiors of the half-strips (for $N\ge4$), and are disjoint. $\mu(B_N)=\frac J\ell w\eta\ell|B_0|=(1-b_1)\frac{\eta|B_0|}8\ge(1-b_1)\frac98\eta(\delta+\frac\theta{48})$. As $1-s\le\eta(\frac98+\alpha)$, the ratio $\mu(B_N)/(1-\mu(C_N))$ is at least $(1-b_1)\frac{9/8}{9/8+\alpha}(\delta+\frac\theta{48})\ge\delta+\frac\theta{96}$ for large $N$.

*Condition (I).* Let $x=S_i(y)\in C_N$, $y=T(x)\in Q$. If $y_1\le b_1-w$, then $\max(x_1,y_1)\le y_1+w+\frac{2w}N\le b_1+\frac{2w}N$, while $B_N\subset\{p_1\ge b_1+\rho w\}$ by (2.5). So $[x,y]\cap B_N=\emptyset$ for $N>2/\rho$. If $y_1>b_1-w$, then $0\le d_0\le w(1+\frac{15}N)$ for $N\ge15$, so (4.6) holds, and $[x,y]$ meets at most one copy for $N>16$. If $[x,y]$ meets the copy $j$, then as in Section 4.5 $\mathcal A(y)=(Y,\zeta)$ satisfies $\zeta\ge0$, $Y-1\in[-5,5]$, and $L(y_1)=1+\eta(V'+\alpha)$ with $V'=V(Y-1)$ (for $j=0$ and $y_1<b_1$ both sides equal $1+\eta\alpha$). With $x^0=(Y-1,\zeta+V')\in C_0$ we have $T_0(x^0)=\mathcal A(y)$, and $\mathcal A(x)=(X,Z)$ with
$$|X-(Y-1)|\le\frac{17}N,\qquad Z=\frac{\zeta+V'+\alpha}L,\qquad|Z-(\zeta+V')|\le\alpha+\frac4N(\zeta+4).$$
If $\zeta\ge10$, the segment stays above height $3$. So $\zeta<10$, and Lemma 3 gives (I) for large $N$. The relation $B_N\cap C_N=\emptyset$ follows as in Section 4.5. $\square$

So for the cube both classical plans fail, the Knothe plan and the Brenier plan.

## 8. Checks

**Special cases and consistency.**

- *The constant.* $B_N\subset K\setminus C_N$ forces $\delta+c\min(\delta,1-\delta)\le1$. This holds for $c\le1$. For $\delta\to0$ the claim is a gain by the factor $1+c$; for $\delta\to1$ the claim says that $B_N$ misses only $(1-c)(1-\delta)$ of the free space. In the model the densities are $0,\delta,2\delta$ in $E,G,F$ for $\delta\le\frac12$ and $2\delta-1,\delta,1$ for $\delta\ge\frac12$.
- *Where dimension two enters.* Without the drift, $T_0(X,Z)=(X,Z-V(X))$, all paths are vertical. The path that starts at $(X,V(X))$ then covers the whole vertical section of $H$, so (I) gives $|B\cap H|\le\delta|H|$ and there is no gain, in agreement with the one-dimensional inequality quoted in the statement file. With the drift, the gain comes from the area element $|\det D\Psi|=2-X+t$ of the leaves, which increases with the time $t$.
- *One-sidedness.* On the left side of the hole ($-3<X<0$) the leaves are $(X+t,(1-t)(3+X))$, with area element $4+X-t$, which decreases with $t$. There one would like to move $B$ to early times, and (I) forbids this. If (I) were required also for the final pieces $[y,T(x)]$ of the transport segments, the set $B_0$ would not be admissible, because the final pieces of the leaves in $F$ have density about $\delta+\theta$.
- *No conflict with the theorem of Bobkov and Nazarov.* $C_N\not\subset A_\delta$: in the model, a segment that starts at a boundary point $(X,3-X)$, $\frac52<X<3$, of $C_0$ and runs from there into $F$ has density about $\delta+\theta$ in its part inside $F$. Such a segment is not an initial piece of a transport segment.
- *Every $x\in C$, not almost every.* In both constructions (I) is checked for every point of $C$, including the boundary points of the holes. This is the reason for the strict inequality in Lemma 2 and for Lemma 3.

**Numerical control** (one process, not used in the proof).

- Lemma 1: random paths, about $2.7\cdot10^4$ of them meeting $F$. The maximum of $\operatorname{mes}\{F\}-\operatorname{mes}\{C_0\cup E\}$ over all initial pieces was $0$. Monte Carlo areas: $|H|\approx8.995$, $|E|\approx0.748$, $|F|\approx1.125$.
- Section 3 with exact formulas for $T$, and with the density $\beta$ of (2.3) with *no* safety margin: the maximal excess of $\int_0^t\beta$ over $\delta t$ was $3.6\cdot10^{-3}$, $4\cdot10^{-4}$, $<10^{-14}$ for $N=50,500,5000$ at $\delta=0.1$, and at most $2\cdot10^{-2}$, $2\cdot10^{-3}$, $<10^{-14}$ over $\delta\in\{0.1,0.5,0.9\}$. This is the expected behaviour ($O(1/N)$ perturbation of the model).
- Section 4: $\Phi$ was programmed for finite parameters. Second difference quotients on random triples at scales from $1$ to $10^{-4}$ were positive for $M=7$ and $M=60$ sectors. When the jumps $\gamma$ were removed, they became strongly negative. So the jumps are needed and they are sufficient. The distance of the rescaled map to the model was about $1.0,\ 0.10,\ 0.025$ for three sets of parameters with $N=20,200,1000$, and the excess in (2.3) decreased from $1.4\cdot10^{-2}$ to the resolution of the grid, $7\cdot10^{-4}$.
- Section 7: the same control for the square. The second difference quotients were positive for $4$ and $40$ strips. For $N=20,200,2000$ the distance to the model was $0.8,\ 0.08,\ 0.005$ and the largest excess was $0.28,\ 2\cdot10^{-3},\ <10^{-14}$. (For $N=20$ the starting points are still far inside the hole of the model, so the first value has no meaning beyond the trend.)
- End to end, with the actual set $B_0$ and not only its density: $\delta=\frac12$, $\delta'=0.495$, $\rho=0.003$, $h=10^{-7}$, for which $|B_0|\ge0.510\,|H|$. The lengths of $B_0$ on initial pieces were computed exactly up to rounding (intervals and stripes, compared with a brute-force count on coarse stripes). On $12507$ segments, many of them starting near the critical points $X=\frac12$, $X=2$, $\frac52<X<3$, all initial pieces had density at most $0.495<\delta$, for $T_0$, for the exact Knothe map with $N=10^3,10^5,10^7$, and for segments with the errors of Section 4.5 for $N=10^4,10^7,10^{10}$. As a negative control, final pieces reached the density $0.99$.

## 9. Imported theorem and literature

**Imported theorem.** Only the uniqueness part of Brenier's theorem is used, in order to call $T$ "the" Brenier map. The version checked in the source is the Main Theorem of R. J. McCann, *Existence and uniqueness of monotone measure-preserving maps*, Duke Math. J. 80 (1995), 309–323: if $\mu,\nu$ are Borel probability measures on $\mathbb R^d$ and $\mu$ vanishes on all Borel sets of Hausdorff dimension $d-1$, then there is a convex function $\psi$ on $\mathbb R^d$ whose gradient pushes $\mu$ forward to $\nu$, and $\nabla\psi$ is uniquely determined $\mu$-almost everywhere. The hypothesis holds here, because $\mu_C$ is absolutely continuous. In our examples the existence is explicit. For the Knothe map nothing is imported: $T_1$ is the monotone map between two one-dimensional distributions without atoms, and so are the maps $T_i(x_1,\dots,x_{i-1},\cdot)$ between the conditional distributions, which gives the uniqueness almost everywhere.

**Search** (after Sections 1–8 were written). Queries: transport proofs of dilation inequalities, Knothe and Brenier maps, counterexamples, later papers that quote the sharp inequality.

- S. G. Bobkov, *Large deviations via transference plans*, Adv. Math. Res. 2 (2003), 151–175. A dilation-type inequality with non-sharp constants is proved with the Knothe map, from the information on the full segments $[x,T(x)]$ only. Remark 2.2 notes that the Brenier map can be used in the same way. Remark 2.3 says: "We do not know whether the argument based on the transference plans can appropriately be modified to reach the sharp forms".
- S. G. Bobkov, *Large deviations and isoperimetry over convex probability measures with heavy tails*, Electron. J. Probab. 12 (2007), no. 39, 1072–1100. The same method for $\kappa$-concave measures, again with weaker constants.
- M. Fradelizi, *Concentration inequalities for $s$-concave measures of dilations of Borel sets and applications*, Electron. J. Probab. 14 (2009), 2068–2090, arXiv:0807.0080. The sharp inequality for all $s$-concave measures by localization. The introduction says that the results obtained with the Knothe map "are not optimal".
- H. Tsuji, *Dilation type inequalities for strongly-convex sets in weighted Riemannian manifolds*, arXiv:2104.04705 (2021). The same description of the two methods; the proofs use needle decompositions.

**Literature verdict.** I found no paper that states or contradicts Theorem 1, Theorem 2 or Corollary 3. The question behind them is stated as open in the first paper of the list. The statements are consistent with everything found. They do not say that no transference plan can give the sharp inequality; they say that for the Knothe plan and for the Brenier plan the information (I) alone is not sufficient if $n\ge2$.
