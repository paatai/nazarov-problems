Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — upper tail of the nodal count of Kostlan's ensemble at speed n (N095)

Started 14:19 PT, Mon Dec 21 2026. Read: the brief, the role description, `targets/kostlan-upper-tail/constructor_A.md` (version 2, cited **[KU]**), the statement of Theorem A of `targets/kostlan-lower-tail/constructor_A.md` (**[KL]**).
No other file of the target was opened. All proofs below are my own; [KU] is used only for its decomposition of $N(f_n)$ into cells, whose single slow event is replaced.

## Verdict table (kept current)

| Claim | Verdict | Where |
|---|---|---|
| P1 ($m=2$, speed $n$) | **VALID** | §7 (from Theorem M, $k=m=2$) |
| P2 (all $m$, speed $n$) | **VALID** | §7 (Theorem M for $k=m$ and for $2\le k\le m-1$ on the cell boundaries) |
| P3 (joint tails) | **VALID**, for all $m\ge2$ with the stated right sides | §6 |
| P4 (core estimate) | **VALID** | §5 (Theorem M, $k=m$) |
| P5 (every level) | **VALID**, written as a list of changes to P1–P4 and to [KU] | §9 |
| P6 (optimality) | **VALID** | §8 |
| P7 (two-sided) | **VALID** | §8 (P2 and [KL] Theorem A) |
| P8 (literature) | consistent with a short search (negative statement, not provable) | §10 |

**Route in five lines.** (1) In a ball of (scaled) radius $r\ge1$ that contains $\ge Mr^{2m}$ peaks, all but a small fraction of the peaks have $|f|\le e^{-\Lambda r^2}$ (Taylor polynomials of degree $\Lambda r^2$
and Milnor's bound). (2) Among them one can choose $r^2$ points for which the singular part of the joint density of (values, gradients) is at most $\prod|f(x_i)|^{-1/2}$: an energy estimate over all dyadic scales, in which every
clustering of peaks pays for itself by smaller values. (3) The joint density at $\sum r_a^2$ points in many far-apart balls is bounded by explicit test functions: products of $1-(w\cdot e/D)^4$, admissible when the points have
small *two-dimensional* density. (4) A Vitali selection and a "4-ary subtree" lemma choose such balls with $\sum r_a^4\gtrsim n$ and with small entropy. (5) The total cost is $e^{-c\Lambda\sum r_a^4}\le e^{-cn}$.

## 0. Conventions

$m\ge2$, $n\ge1$, $f=f_n$. $\delta(x,y)=\arccos|x\cdot y|$, $\Delta(x,y)=\sqrt n\,\delta(x,y)$ (a metric on projective space, bounded by $\frac\pi2\sqrt n$), $B(x,r)=\{y\in\mathbb S^m:\Delta(x,y)\le r\}$. Sets of zeros, nodal domains
and peaks are taken in $\mathbb S^m/\pm$. $C,c$ denote positive constants depending only on $(m,k,A_1)$ (the last two are introduced in 0.3); dependence on other parameters is always shown. $\mathbb P^*$ is outer probability; it is countably subadditive,
monotone, continuous along increasing sequences, and $\mathbb P^*(X\cap Y)\le(\mathbb P^*(X)\mathbb P^*(Y))^{1/2}$. All events below are bounded by inclusion in countable unions of measurable ones.

**0.1 Hilbert space.** $H$ = homogeneous real polynomials of degree $n$ on $\mathbb R^{m+1}$ with $\|g\|^2=\sum_\alpha\frac{\alpha!}{n!}g_\alpha^2$, $g=\sum g_\alpha x^\alpha$. $f=\sum_\alpha\xi_\alpha(n!/\alpha!)^{1/2}x^\alpha$ is the standard Gaussian
vector of $H$: for linear functionals $e,e'$ on $H$, $\mathbb E\,e(f)e'(f)=\langle e,e'\rangle_{H^*}$. The norm is $O(m+1)$-invariant.

**0.2 Charts.** For $c\in\mathbb S^m$ and an isometry $O:\mathbb R^m\to c^\perp$: $\psi_c(u)=(c+Ou/\sqrt n)/|\cdot|$, $P_c(w)=f(c+Ow/\sqrt n)$ ($w\in\mathbb C^m$), $F_c(u)=f(\psi_c(u))=\varrho(u)P_c(u)$, $\varrho(u)=(1+|u|^2/n)^{-n/2}\in[e^{-|u|^2/2},1]$, $u\in\mathbb R^m$.
$|u|=\sqrt n\tan\delta(\psi_c(u),c)$, so $\Delta(\psi_c(u),c)\le|u|$, and $|u|\le1.6\,\Delta(\psi_c(u),c)$ if $\Delta\le\sqrt n$ ($\tan1<1.6$). $\psi_c$ is $n^{-1/2}$-Lipschitz, so $\Delta(\psi_c(u),\psi_c(u'))\le|u-u'|$. It maps affine $k$-planes into great $k$-spheres, and
a great $k$-sphere meets the open hemisphere $\{x\cdot c>0\}$ in the image of an affine $k$-plane (or not at all). For $g\in H$ let $g^{[c]}(w)=g(c+Ow/\sqrt n)=\sum_{|\beta|\le n}a_\beta w^\beta$. By invariance (take $c=e_0$) and direct computation
$$\|g\|^2=\sum_{|\beta|\le n}|a_\beta|^2\beta!\,\frac{(n-|\beta|)!\,n^{|\beta|}}{n!},\qquad P_c\overset d=\sum_{|\beta|\le n}\Big(\frac{n!}{(n-|\beta|)!n^{|\beta|}}\Big)^{1/2}\xi_\beta\frac{w^\beta}{\sqrt{\beta!}},\qquad\mathbb E|P_c(w)|^2=(1+|w|^2/n)^n\le e^{|w|^2}.\tag{0.1}$$

**0.3 $k$-systems.** Let $2\le k\le m$, $A_1\ge1$. A *$k$-system with constant $A_1$* is a finite set $\mathcal V$ of great $k$-spheres in $\mathbb S^m$ and a closed symmetric set $\mathbb F\subset\mathbb S^m$ such that for every $x\in\mathbb S^m$:
at most one $V\in\mathcal V$ meets $\mathbb F\cap B(x,1/A_1)$, and at most $A_1(1+t)^{m-k}$ of the $V\in\mathcal V$ meet $\mathbb F\cap B(x,t)$, $t>0$. For $V\in\mathcal V$ let $Y_V$ be a set containing for every nodal domain of $f|_V$ (component of $\{x\in V:f\ne0\}/\pm$) exactly one
maximum point of $|f|$ on its closure, and
$$Y=\{(y,V):V\in\mathcal V,\ y\in Y_V\cap\mathbb F\},\qquad\kappa(x,r)=\#\{(y,V)\in Y:y\in B(x,r)\}.$$
For $k=m$, $\mathcal V=\{\mathbb S^m\}$, $\mathbb F=\mathbb S^m$, $A_1=1$, this is the set $Y$ of the brief. (The case $k<m$ is needed only for P2, $m\ge3$.) Put $p=m+k\in[4,2m]$.
A.s. $f|_V$ has no singular zero for any $V\in\mathcal V$ ([KL] Lemma 10.2 in dimension $k$, since $f|_V$ is the Kostlan polynomial of $V\cong\mathbb S^k$); we work on this event. A peak $y$ is an interior point of its domain, so the gradient of $f|_V$ at $y$ vanishes, $f(y)\ne0$.
Two different pairs have different first components (otherwise two $V$'s meet a small ball).

**0.4 Milnor's bound** (J. Milnor, *On the Betti numbers of real varieties*, Proc. AMS 15 (1964), Theorem 3): if $X\subset\mathbb R^k$ is defined by polynomial inequalities $p_1\ge0,\dots,p_l\ge0$ and $d=\sum\deg p_i$, then the sum of the Betti numbers of $X$ is at most
$\frac12(2+d)(1+d)^{k-1}$. In particular $X$ has at most that many components. Consequence: $f|_V$ has at most $C n^k$ nodal domains (every nodal domain in $V/\pm$ is open, so it meets the affine chart $\mathbb R^k$ of $V/\pm$; if there were $q$ domains, choose a point in each inside the chart and
$\epsilon>0$ below all values $|P|$ there; the $q$ points lie in different components of $\{P\ge\epsilon\}$ or of $\{-P\ge\epsilon\}$, so $q\le(2+n)(1+n)^{k-1}$). With $t=\frac\pi2\sqrt n$ in 0.3,
$$\#Y\le C_0n^{(m-k)/2+k}=C_0n^{p/2}.\tag{0.2}$$

**0.5 Components and peaks.** *Let $(c,O)$ be a chart, $E\subset\mathbb R^k$ compact convex in the $k$-plane $L$ of $V$, $k\ge2$, and suppose $f|_V$ has no singular zero. The number $N(P_c|_L;E)$ of components of $Z(P_c|_L)$ contained in $E$ is at most the number of peaks of $f|_V$ in $\psi_c(E)$.*
Proof. Let $\Gamma_1,\dots,\Gamma_N$ be these components, compact connected smooth hypersurfaces of $\mathbb R^k$. By the Jordan–Brouwer theorem $\mathbb R^k\setminus\Gamma_i=D_i\sqcup U_i$, $D_i$ bounded, $U_i$ unbounded, both connected with boundary $\Gamma_i$. $\mathbb R^k\setminus E$ is connected,
unbounded and misses $\Gamma_i$, so $D_i\subset E$. A one-sided collar of $\Gamma_i$ in $D_i$ is connected and free of zeros; let $\Omega_i\subset D_i$ be the component of $\{P_c\ne0\}$ containing it. Its closure is a compact subset of $E$, so it is a nodal domain of $f|_V$ and its peak
lies in $\psi_c(E)$. The $\Omega_i$ are distinct: if $\Omega_i=\Omega_j$, $i\ne j$, then $\Gamma_i\subset\bar\Omega_i\subset\bar D_j$ and $\Gamma_i\cap\Gamma_j=\varnothing$ give $\Gamma_i\subset D_j$, and likewise $\Gamma_j\subset D_i$; but $U_j\cup\Gamma_j$ is connected, unbounded and misses
$\Gamma_i\subset D_j$, so $\Gamma_j\subset U_i$, a contradiction. $\square$

## 1. Two probabilistic lemmas

**Lemma 1 (local norms).** Let $\Psi_c=\sup_{w\in\mathbb C^m}|P_c(w)|e^{-4|w|^2}$. There is $C_1\ge1$ (depending on $m$) such that $\mathbb E\Psi_c\le C_1$, and for all charts $c_a$, $a\in B$, with pairwise $\Delta(c_a,c_b)\ge2$ and all $s_a\ge2C_1$: $\mathbb P\{\Psi_{c_a}>s_a\ \forall a\in B\}\le\prod_Be^{-s_a^2/C_1}$.

*Proof.* $|P_c|^2$ is plurisubharmonic, so $\sup_{|w-w_0|\le1}|P_c|^2\le C\int_{|w-w_0|\le2}|P_c|^2$, whose mean is $\le Ce^{(|w_0|+2)^2}$ by (0.1). Cover $\mathbb C^m$ by unit balls centred at a lattice: $\mathbb E\Psi_c^2\le\sum_{w_0}Ce^{(|w_0|+2)^2-8(|w_0|-1)_+^2}<\infty$.
*Covariances.* Let $z=c+Ow/\sqrt n$, $z'=c'+O'w'/\sqrt n$, $\delta=\delta(c,c')$, $s=\max(|w|,|w'|)/\sqrt n$. As $|O'^{\mathsf T}c|=|O^{\mathsf T}c'|=\sin\delta$, both $|z\cdot\bar z'|$ and $|z\cdot z'|$ are $\le q:=\cos\delta+2s\sin\delta+s^2$. Now
$\log q-4s^2\le q-1-4s^2\le-(1-\cos\delta)+2s\sin\delta-3s^2\le-(1-\cos\delta)+\tfrac13\sin^2\delta\le-\tfrac13(1-\cos\delta)\le-\tfrac{2\delta^2}{3\pi^2}$ (last step: $1-\cos\delta=2\sin^2\frac\delta2\ge2\delta^2/\pi^2$). Since $\mathbb Ef(z)\overline{f(z')}=(z\cdot\bar z')^n$, $\mathbb Ef(z)f(z')=(z\cdot z')^n$,
the real Gaussian variables $X_a(w,\varphi)=\operatorname{Re}(e^{i\varphi}P_{c_a}(w))e^{-4|w|^2}$ satisfy $|\operatorname{Cov}(X_a(w,\varphi),X_b(w',\varphi'))|\le e^{-2\Delta(c_a,c_b)^2/(3\pi^2)}$, also for $a=b$.
*Tail.* Let $T^2=\sum s_a^2$, $\Upsilon=\sum_a(s_a/T)\Psi_{c_a}$: the supremum of the centred Gaussian family $\sum_a(s_a/T)X_a(w_a,\varphi_a)$ (countable dense parameters), with variances $\le\sup_a\sum_be^{-2\Delta(c_a,c_b)^2/(3\pi^2)}\le C$ (Schur test; packing: at most $C(1+t)^m$ of the $c_b$ satisfy
$\Delta(c_a,c_b)\le t$). $\mathbb E\Upsilon\le\sum s_a\mathbb E\Psi_{c_a}/T\le\sum s_a^2/(2T)=T/2$, while on the event in question $\Upsilon>\sum s_a^2/T=T$. Borell–TIS gives $\mathbb P\{\Upsilon>T\}\le e^{-T^2/(8C)}$; enlarge $C_1$. $\square$

**Admissible families.** Fix $c_0=1/600$. A finite family $(c_a,r_a)_{a\in S}$, $c_a\in\mathbb S^m$, $r_a\in\{1,2,4,\dots\}$, is *admissible* if $r_a^2\le c_0n$ and for all $a\ne b$ in $S$ and all $t>0$
$$\Delta(c_a,c_b)\ge12(r_a+r_b),\qquad\sum_{b\in S\setminus\{a\},\ \Delta(c_a,c_b)\le t}r_b^2\le c_0t^2.\tag{1.1}$$
Subfamilies of admissible families are admissible. Note that the exponent in (1.1) is 2 for every $m$.

**Lemma 2 (joint density).** Let $(c_a,r_a)_{a\in S}$ be admissible, $N_a=r_a^2$; for $a\in S$ let $x_{a,1},\dots,x_{a,N_a}$ be distinct points of $\mathbb R^m$ with $|x_{a,i}|\le3r_a$ and $L_{a,i}\subset\mathbb R^m$ linear subspaces of dimension $k$ with orthonormal bases $(v_{a,i,l})_{l\le k}$. Then the
Gaussian vector $\big(F_{c_a}(x_{a,i}),\ \partial_{v_{a,i,l}}F_{c_a}(x_{a,i})\big)_{a\in S,i\le N_a,l\le k}$ has a density bounded everywhere by
$$\prod_{a\in S}\exp\Big(C_2r_a^4+2(k+1)\sum_{i<j\le N_a}\log\frac{4r_a}{|x_{a,i}-x_{a,j}|}\Big).$$

*Proof.* Let $e_1,\dots,e_K$ be the functionals on $H$ in question, ordered cluster by cluster, inside a cluster by $i$, and for each $i$ first the value and then the $k$ derivatives. The covariance matrix is their Gram matrix in $H^*$, its determinant is $\prod_K\operatorname{dist}(e_K,\operatorname{span}_{J<K}e_J)^2$, and
$$\operatorname{dist}(e_K,\operatorname{span}_{J<K}e_J)\ge|e_K(G)|/\|G\|\quad\text{for every }G\in H\setminus0\text{ with }e_J(G)=0\ (J<K).$$
*Test functions.* Fix $a,i$, write $r=r_a$, $c=c_a$, $x_j=x_{a,j}$, and let $e\in\mathbb R^m$ be a unit vector (chosen at the end) with $e\cdot(x_i-x_j)\ne0$. Let $\mathcal Y$ be the family of all points $y=\psi_{c_b}(x_{b,i'})$, $b\ne a$, $i'\le N_b$. Write $\pm y=\cos\delta_yc+\sin\delta_yO\hat e_y$ with
$\delta_y=\delta(c,y)$, $\hat e_y\in\mathbb R^m$ a unit vector, and $D_y=\sqrt n\tan\delta_y\in(0,\infty]$. For $\mathsf L\in\{1\}\cup\{v_{a,i,l}\cdot(w-x_i)\}_l$ let
$$g(w)=\prod_{j<i}\Big(\frac{e\cdot(w-x_j)}{e\cdot(x_i-x_j)}\Big)^2\prod_{y\in\mathcal Y}q_y(w)^2\;\mathsf L(w),\qquad q_y(w)=1-\Big(\frac{w\cdot\hat e_y}{D_y}\Big)^4 .$$
(a) *Degree and vanishing.* By (1.1) with $t=\frac\pi2\sqrt n$, $\#\mathcal Y\le2.5c_0n$, and $N_a\le c_0n$. So $2(i-1)+1+8\#\mathcal Y\le22c_0n\le n$, and $g=G^{[c]}$ for the homogeneous polynomial
$G(x)=(x\cdot c)^{n-d}\prod_y((x\cdot c)^4-\cot^4\!\delta_y\,(x\cdot O\hat e_y)^4)^2\times(\text{homogenised remaining factors})$. $G$ vanishes to second order at every $y\in\mathcal Y$ (if $\delta_y=\frac\pi2$ the $y$-factor is $(x\cdot c)^8$ and $y\cdot c=0$) and at $\psi_c(x_j)$, $j<i$; so it is annihilated by all functionals of the other
clusters and of $x_j$, $j<i$. For $\mathsf L=1$: $e(G)=\varrho(x_i)g(x_i)$ for the value functional. For $\mathsf L=v_l\cdot(w-x_i)$: $g(x_i)=0$, and $\partial_{v_{l'}}(\varrho g)(x_i)=\varrho(x_i)\delta_{ll'}\prod_yq_y(x_i)^2$. So each functional has a test function annihilated by the previous ones.
(b) *Counting.* For $y=\psi_{c_b}(x_{b,i'})$: $\Delta(c_b,y)\le3r_b$, so by (1.1) $\Delta(c,y)\ge\max(12r_a,\frac12\Delta(c_a,c_b))$; and $D_y\ge\Delta(c,y)$. Hence $\mathsf n(t):=\#\{y:D_y\le t\}\le\sum_{b\ne a,\Delta(c_a,c_b)\le2t}r_b^2\le4c_0t^2$, and $\mathsf n(t)=0$ for $t<12r$.
(c) *Lower bound.* $|x_i\cdot\hat e_y|/D_y\le\frac14$, so $q_y(x_i)\ge\frac12$ and $\prod_yq_y(x_i)^2\ge\exp(-4\sum_y(3r/D_y)^4)$; $\sum_yD_y^{-4}=\int4t^{-5}\mathsf n(t)dt\le16c_0\int_{12r}^\infty t^{-3}dt=\frac{8c_0}{144r^2}$. So $|e(G)|\ge\varrho(x_i)e^{-20c_0r^2}\ge e^{-5r^2}$.
(d) *Upper bound.* For $w\in\mathbb C^m$, $\sum_y\log(1+(|w|/D_y)^4)=\int_0^\infty\mathsf n(t)\frac{4|w|^4t^{-5}}{1+|w|^4t^{-4}}dt\le4c_0\pi|w|^2$. The own factors (without denominators) are at most $(|w|+3r)^{2i-1}\le(3r)^{2i-1}e^{(2i-1)|w|/(3r)}\le(3r)^{2i-1}e^{|w|^2/20}e^{20(2i-1)^2/(36r^2)}$ and
$(2i-1)^2\le4N_a^2=4r^4$. So
$$|g(w)|\le A_ge^{B|w|^2},\quad B=\tfrac1{20}+8\pi c_0\le\tfrac1{10},\quad A_g=(3r)^{2i-1}e^{3r^2}\prod_{j<i}|e\cdot(x_i-x_j)|^{-2}.$$
(e) *Norm.* If $g$ is a polynomial of degree $\le n$ with $|g(w)|\le A_ge^{B|w|^2}$, $B\le\frac1{10}$, then $\|G\|\le CA_g$. Let $g=\sum_{d\le n}g_d$ be the homogeneous decomposition. By Cauchy, $\sup_{|w|=1}|g_d|\le\inf_\rho\rho^{-d}A_ge^{B\rho^2}=A_g(2Be/d)^{d/2}$. For homogeneous $g_d=\sum a_\beta w^\beta$,
$\sum|a_\beta|^2\beta!=\pi^{-m}\int|g_d|^2e^{-|w|^2}\le\frac{(d+m-1)!}{(m-1)!}\sup_{|w|=1}|g_d|^2\le CA_g^2(d+1)^m(2B)^d$. And $\frac{(n-d)!n^d}{n!}=\prod_{j<d}(1-\frac jn)^{-1}\le\exp(-n\int_0^{d/n}\log(1-x)dx)\le e^d$. By (0.1) $\|G\|^2\le CA_g^2\sum_d(d+1)^m(2eB)^d$, and $2eB\le0.55$.
*Conclusion.* The inverse distance for each of the $k+1$ functionals at $x_{a,i}$ is at most $C e^{8r^2}\cdot3r\prod_{j<i}\big(3r/|e\cdot(x_i-x_j)|\big)^2$. For a unit vector $\hat e$ the average of $\log(1/|e\cdot\hat e|)$ over $e\in S^{m-1}$ is a constant $\chi_m<\infty$; so for each cluster there is $e=e_a$ with
$\sum_{j<i\le N_a}\log\frac1{|e\cdot(x_i-x_j)|}\le\sum_{j<i}\log\frac1{|x_i-x_j|}+\chi_mN_a^2$. Multiply over $i\le N_a=r_a^2$ and the $k+1$ functionals and over $a$; $N_a\log(3r_a)$, $r_a^2N_a$, $N_a^2$ are all $\le Cr_a^4$. The density is at most $(2\pi)^{-K/2}\prod\operatorname{dist}^{-1}$. $\square$

## 2. Choosing points in one overloaded ball (deterministic)

Fix a $k$-system. $\Lambda\ge1$ is an integer (large, chosen last), $\varepsilon_1=\frac1{100m}$, and $M_0=M_0(\Lambda):=\lceil C_3\Lambda^{k+1}\rceil$ with $C_3$ large, depending on $(m,k,A_1)$ only. "$\Lambda$ large" means $\Lambda\ge\Lambda_0(m,k,A_1)$.
A ball $B(c,r)$, $r\in\{1,2,4,\dots\}$, is *heavy* if $\kappa(c,r)\ge M_0r^{p}$, $p=m+k$.

**Lemma 3.** Let $\Lambda$ be large, $r^2\le c_0n$, $B(c,r)$ heavy, $\Psi_c\le e^{\varepsilon_1\Lambda r^2}$. Then there are $N=r^2$ pairs $(y_i,V_i)\in Y$, $y_i\in B(c,r)$, with distinct chart points $x_i=\psi_c^{-1}(\pm y_i)$, $|x_i|\le1.6r$, such that with $G_i:=\log(1/|F_c(x_i)|)$
$$G_i\ge\Lambda r^2,\qquad2(k+1)\sum_{i<j\le N}\log\frac{4r}{|x_i-x_j|}\le\frac12\sum_{i\le N}G_i .$$

*Proof.* Write $P=P_c$, $F=F_c$, $\Psi=\Psi_c$, $D=\Lambda r^2$, and let $\mathcal P\subset\{|x|\le1.6r\}$ be the set of chart points of the peaks in $B(c,r)$, $\#\mathcal P=\kappa(c,r)$ (representatives in the hemisphere of $c$). $G(x)=\log(1/|F(x)|)<\infty$ on $\mathcal P$; $|F|\le|P|$. For $x\in\mathcal P$ coming from $V$
let $L_V$ be the affine $k$-plane of $V$ in the chart; $\nabla_{L_V}F(x)=0$.

**(2.1) Dyadic cubes and Taylor polynomials.** $\mathsf Q_0=[-2r,2r)^m$; the cubes of level $l\ge0$ have side $\ell_l=4r2^{-l}$; for a cube $\mathsf Q$ of side $\ell$ with centre $x_{\mathsf Q}$ ($|x_{\mathsf Q}|\le2\sqrt mr$) let $3\mathsf Q$ be the union of the $3^m$ cubes of its level around it and $\hat B_{\mathsf Q}=\{|x-x_{\mathsf Q}|\le\varrho_{\mathsf Q}\}\supset3\mathsf Q$,
$\varrho_{\mathsf Q}=\frac32\sqrt m\,\ell$. Let $d\ge1$ be an integer with $d\ge72m\ell^2$ $(=32\varrho_{\mathsf Q}^2)$ and $T$ the Taylor polynomial of $P$ at $x_{\mathsf Q}$ of degree $\le d-1$. For $x\in\hat B_{\mathsf Q}$ the polynomial $\zeta\mapsto P(x_{\mathsf Q}+\zeta(x-x_{\mathsf Q}))$ is at most $\Psi e^{8|x_{\mathsf Q}|^2+8\Theta^2\varrho_{\mathsf Q}^2}$ on $|\zeta|\le\Theta$; Cauchy's
estimates with $\Theta^2=d/(8\varrho_{\mathsf Q}^2)\ge4$ give
$$|P-T|\le2\Theta^{-d}\Psi e^{32mr^2+d}=:\tau(\ell,d)=2\Psi e^{32mr^2}\Big(\frac{C_5\ell^2}{d}\Big)^{d/2}\ \text{ on }\hat B_{\mathsf Q},\qquad C_5=18e^2m.$$
**(2.2) Exceptional peaks.** *For every $\mathcal P'\subset\mathcal P$ and $d$ as above, $\#\{x\in\mathcal P'\cap\hat B_{\mathsf Q}:|P(x)|>2\tau(\ell,d)\}\le a(\ell)C_6d^k$*, $C_6=4\cdot3^{k-1}$, where $a(\ell)=1$ if $\varrho_{\mathsf Q}\le1/A_1$ and $a(\ell)=A_1(1+\varrho_{\mathsf Q})^{m-k}$ otherwise. Indeed $\psi_c(\hat B_{\mathsf Q})\subset B(\psi_c(x_{\mathsf Q}),\varrho_{\mathsf Q})$, so at most
$a(\ell)$ spheres $V$ contribute. Fix $V$, consider those $x$ with $P(x)>2\tau$; then $T(x)>\tau$; let $\tau'>\tau$ be a lower bound for these finitely many values $T(x)$. The component $K_x$ of $\{u\in L_V\cap\hat B_{\mathsf Q}:T(u)\ge\tau'\}$ containing $x$ satisfies $P\ge T-\tau>0$ on $K_x$, so $\psi_c(K_x)$ lies in the nodal domain
of $f|_V$ of the peak $x$. Different peaks have different domains, so the $K_x$ are different components; by 0.4 (total degree $\le(d-1)+2$) there are at most $\frac12(d+3)(d+2)^{k-1}\le2\cdot3^{k-1}d^k$. The same for $P(x)<-2\tau$.

**(2.3) Top scale.** Take $\mathsf Q=\mathsf Q_0$ ($\ell=4r$), $d=D$. For $\Lambda$ large, $2\tau(4r,D)\le4e^{\varepsilon_1D+32mr^2}(16C_5/\Lambda)^{D/2}\le e^{-D}$. So all but $a(4r)C_6D^k\le C\Lambda^kr^{m-k+2k}=C\Lambda^kr^p$ points of $\mathcal P$ satisfy $G(x)\ge D$. Put $\mathcal P'=\{x\in\mathcal P:G(x)\ge D\}$, $\kappa'=\#\mathcal P'$. If $C_3$ is large, $\kappa'\ge\frac12M_0r^p$.

**(2.4) Energy.** For $x\in\mathcal P'$ let $\mathsf Q_l(x)$ be its cube of level $l$, $\kappa_l(x)=\#(\mathcal P'\cap3\mathsf Q_l(x))$, $e_l(x)=\kappa_l(x)1[\kappa_l(x)\ge2]$, $\mathcal E=\sum_{x\in\mathcal P'}\sum_{l\ge0}e_l(x)$ (a finite sum, since the points are distinct). If $x\ne x'$ are in $\mathcal P'$ then
$|x-x'|<4r$, the number of $l\ge0$ with $|x-x'|\le\ell_l$ is at least $\log_2(4r/|x-x'|)$, and for these $l$, $x'\in3\mathsf Q_l(x)$. Hence
$$\sum_{x\ne x'\in\mathcal P'}\log\frac{4r}{|x-x'|}\le\mathcal E .\tag{2.5}$$
**Claim.** $\mathcal E\le30\,\frac{\kappa'}D\sum_{x\in\mathcal P'}G(x)$.

Let $\varepsilon_0=1/(8\cdot9^m)$, $c_2=(\varepsilon_0/C_6)^{1/k}<1$, and for $(x,l)$ with $\kappa_l(x)\ge2$ put $\ell=\ell_l$, $d=\lfloor c_2(\kappa_l(x)/a(\ell))^{1/k}\rfloor$ (it depends only on the cube $\mathsf Q_l(x)$). Let $\ell_*=\ell_*(m,A_1)\in(0,1]$ be such that $a(\ell)=1$ and $72m\ell^2\le1$ for $\ell<\ell_*$. Four cases.

*(B) $d\ge\max(1,72m\ell^2)$ and $|P(x)|>2\tau(\ell,d)$.* For a fixed cube $\mathsf Q$ of level $l$ there are at most $a(\ell)C_6d^k\le\varepsilon_0\kappa(3\mathsf Q)$ such $x\in\mathsf Q$, where $\kappa(\cdot)=\#(\mathcal P'\cap\cdot)$; so they contribute at most $\varepsilon_0\kappa(3\mathsf Q)^2$. As $d\ge1$, $\kappa(3\mathsf Q)\ge C_6/\varepsilon_0\ge8\cdot9^m$. By
Cauchy–Schwarz $\kappa(3\mathsf Q)^2\le3^m\sum_{\mathsf Q'\subset3\mathsf Q}\kappa(\mathsf Q')^2$, and the $\mathsf Q'$ with $\kappa(\mathsf Q')\le1$ contribute at most $9^m\le\frac12\kappa(3\mathsf Q)^2$; so $\kappa(3\mathsf Q)^2\le2\cdot3^m\sum_{\mathsf Q'\subset3\mathsf Q,\kappa(\mathsf Q')\ge2}\kappa(\mathsf Q')^2\le2\cdot3^m\sum_{\mathsf Q'\subset3\mathsf Q}\sum_{x\in\mathcal P'\cap\mathsf Q'}e_l(x)$.
Each $\mathsf Q'$ occurs for $3^m$ cubes $\mathsf Q$. Summing over $\mathsf Q$ and $l$, case (B) contributes at most $2\cdot9^m\varepsilon_0\mathcal E=\frac14\mathcal E$.

*(C) $d<\max(1,72m\ell^2)$ and $\ell\ge\ell_*$.* Then $\kappa_l(x)\le a(\ell)((2+72m\ell^2)/c_2)^k\le C(1+\ell)^{m-k+2k}=C(1+\ell)^p$. Summing over the levels with $\ell_l\ge\ell_*$: at most $Cr^p\le\kappa'$ for each $x$, if $C_3$ is large.

*(D) $d<\max(1,72m\ell^2)$ and $\ell<\ell_*$.* Then $d=0$ and $2\le\kappa_l(x)\le c_2^{-k}$. As $a(\ell)=1$, all points of $\mathcal P'\cap3\mathsf Q_l(x)$ come from the same $V$; let $x'\ne x$ be one of them. The segment $[x,x']\subset L_V$ joins points of different nodal domains of $f|_V$, so it contains a zero $z$ of $F$. As
$\nabla_{L_V}F(x)=0$, $|F(x)|\le\frac12K|x-z|^2\le\frac92mK\ell^2$ with $K=\sup_{|u|\le1.6r}\|D^2F(u)\|$. By Cauchy's estimates on unit polydiscs and $|\nabla\varrho|\le|u|$, $|D^2\varrho|\le C(1+|u|^2)$,
$$\sup_{|u|\le3r}\|D^2F(u)\|\le Cr^2\Psi e^{4(3r+\sqrt m)^2}\le e^{2\varepsilon_1\Lambda r^2}\qquad(\Lambda\text{ large}).\tag{2.6}$$
So $2\log(1/\ell_l)\le G(x)+2\varepsilon_1D+\log(5m)\le2G(x)$, i.e. $l\log2\le G(x)+\log(4r)\le2G(x)$: there are at most $4G(x)$ such levels, contributing at most $4c_2^{-k}G(x)\le\kappa'G(x)/D$, because $\kappa'\ge\frac12M_0r^p\ge4c_2^{-k}\Lambda r^2$ ($C_3$ large, $p\ge2$).

*(A) $d\ge\max(1,72m\ell^2)$ and $|P(x)|\le2\tau(\ell,d)$.* Then $\frac d2\log\frac d{C_5\ell^2}\le G(x)+\log(4\Psi e^{32mr^2})\le2G(x)$ ($\Lambda$ large, $G(x)\ge D=\Lambda r^2$). Put $z=d/D$, $g=G(x)/D\ge1$. As $\ell=4r2^{-l}$, $\frac d{C_5\ell^2}=z4^l\frac\Lambda{16C_5}\ge e^4z4^l$. If $z\ge2^{-l}$ the logarithm is $\ge4+l\log2\ge\frac12(1+l)$, so
$z\le8g/(1+l)$. So in all cases $d\le D\max(2^{-l},\frac{8g}{1+l})$. Since $d\ge1$, $\kappa_l(x)\le a(\ell)(2d/c_2)^k\le Cr^{m-k}D^k\max(\cdot)^k=C\Lambda^kr^p\max(\cdot)^k\le\kappa'\max(\cdot)^k$ if $C_3$ is large; also $\kappa_l(x)\le\kappa'$. As $k\ge2$,
$$\sum_{l\text{ in (A)}}\kappa_l(x)\le\kappa'\sum_{l\ge0}\Big[4^{-l}+\min\Big(1,\Big(\frac{8g}{1+l}\Big)^2\Big)\Big]\le\kappa'(2+8g+10g)\le20\kappa'g .$$
Altogether $\mathcal E\le\frac14\mathcal E+\sum_{x\in\mathcal P'}\kappa'(20g+1+g)\le\frac14\mathcal E+22\frac{\kappa'}D\sum_{\mathcal P'}G(x)$, and $\mathcal E<\infty$. This proves the claim.

**(2.7) Random choice.** By (2.5) and the claim, the average of $\log\frac{4r}{|x-x'|}$ over ordered pairs of distinct points of $\mathcal P'$ is at most $\frac{30\kappa'}{D(\kappa'-1)}\bar G\le60\bar G/D$, $\bar G$ = average of $G$ over $\mathcal P'$. Choose an $N$-element subset of $\mathcal P'$ uniformly at random ($N=r^2\le\kappa'$). The expectation of
$2(k+1)\sum_{i<j}\log\frac{4r}{|x_i-x_j|}$ is at most $(k+1)N^2\cdot60\bar G/D=\frac{60(k+1)}\Lambda N\bar G$ ($N/D=1/\Lambda$), and that of $\frac12\sum G(x_i)$ is $\frac12N\bar G$. For $\Lambda\ge120(k+1)$ some subset has the required property. $\square$

## 3. Many overloaded balls: the probability for a fixed admissible family

**Proposition 1.** For $\Lambda\ge\Lambda_0(m,k,A_1)$, all $n\ge1$, every $k$-system with constant $A_1$ and every admissible family $(c_a,r_a)_{a\in S}$:
$$\mathbb P^*\{B(c_a,r_a)\text{ is heavy for every }a\in S\}\le\prod_{a\in S}2e^{-\Lambda r_a^4/8}.$$

*Proof.* Write $F_a=F_{c_a}$, $\Psi_a=\Psi_{c_a}$, $D_a=\Lambda r_a^2$, $N_a=r_a^2$. For $\mathcal B\subset S$ let $X_{\mathcal B}=\{\Psi_a>e^{\varepsilon_1D_a}\ \forall a\in\mathcal B\}$, and for $\mathcal G\subset S$ let $Z_{\mathcal G}$ be the event that for every $a\in\mathcal G$: $\Psi_a\le e^{\varepsilon_1D_a}$ and there are points $x_{a,i}$, $i\le N_a$, as in Lemma 3. By Lemma 3 the event in
question lies in $\bigcup_{\mathcal B\sqcup\mathcal G=S}X_{\mathcal B}\cap Z_{\mathcal G}$.
*$X_{\mathcal B}$.* By Lemma 1 (the centres are 24-separated), $\mathbb P(X_{\mathcal B})\le\prod_{\mathcal B}\exp(-e^{2\varepsilon_1D_a}/C_1)\le\prod_{\mathcal B}e^{-\Lambda r_a^4/4}$ for $\Lambda$ large.
*$Z_{\mathcal G}$.* For integers $g_{a,i}\ge D_a$ and $q\in\mathbb N$ let $Z(g,q)\subset Z_{\mathcal G}$ be the event that the points can be chosen with $\lfloor G_{a,i}\rfloor=g_{a,i}$ and $|x_{a,i}-x_{a,j}|\ge2^{-q}$ for $i\ne j$. So $Z_{\mathcal G}=\bigcup_g\bigcup_qZ(g,q)$, increasing in $q$. Fix $g,q$ and a small $h>0$ (depending on
$g,q$, the $r_a$, $\Lambda$). For each $a$ at most $A_1(1+1.6r_a)^{m-k}$ of the $V\in\mathcal V$ meet $\mathbb F$ in the region $|x|\le1.6r_a$ of the chart $c_a$; in $L_V\cap\{|x|\le1.6r_a\}$ choose an $h$-net with at most $(Cr_a/h)^k$ points. On $Z(g,q)$ let $y_{a,i}$ be net points on the plane of $x_{a,i}$ with
$|y_{a,i}-x_{a,i}|\le h$, and $\bar K_a=e^{2\varepsilon_1D_a}$. By (2.6), since $\nabla_{L_V}F_a(x_{a,i})=0$: $|F_a(y_{a,i})|\le e^{-g_{a,i}}+\frac12\bar K_ah^2\le2e^{-g_{a,i}}$ and $|\partial_vF_a(y_{a,i})|\le\bar K_ah$ for unit $v$ parallel to $L_V$. Also, for $h$ small, the $y_{a,i}$ are distinct for each $a$ and
$2(k+1)\sum_{i<j}\log\frac{4r_a}{|y_{a,i}-y_{a,j}|}\le\frac12\sum_i(g_{a,i}+1)+1$. For a fixed configuration of net points with this last property, Lemma 2 bounds the probability of these inequalities by
$\prod_{a}\big[\exp(C_2r_a^4+\frac12\sum_i(g_{a,i}+1)+1)\prod_i4e^{-g_{a,i}}(2\bar K_ah)^k\big]$. Multiply by the number of configurations, $\prod_a\prod_iA_1(1+1.6r_a)^{m-k}(Cr_a/h)^k$; $h$ cancels:
$$\mathbb P^*(Z(g,q))\le\prod_{a\in\mathcal G}e^{Cr_a^4}\prod_{i\le N_a}Cr_a^m\bar K_a^ke^{-g_{a,i}/2}.$$
The bound does not depend on $q$; let $q\to\infty$, and sum over $g_{a,i}\ge D_a$ ($\sum e^{-g/2}\le3e^{-D_a/2}$). As $\bar K_a^k\le e^{D_a/50}$ and $r_a^4+N_a\log r_a\le Cr_a^4=CN_aD_a/\Lambda$, for $\Lambda$ large $\mathbb P^*(Z_{\mathcal G})\le\prod_{\mathcal G}e^{-N_aD_a/4}=\prod_{\mathcal G}e^{-\Lambda r_a^4/4}$.
*Conclusion.* $\mathbb P^*(X_{\mathcal B}\cap Z_{\mathcal G})\le(\mathbb P(X_{\mathcal B})\mathbb P^*(Z_{\mathcal G}))^{1/2}\le\prod_Se^{-\Lambda r_a^4/8}$, and there are $2^{|S|}$ splittings. $\square$

## 4. Selecting the balls (deterministic)

Let $\lambda_2\ge1$, $\lambda_1\ge12$ be powers of 2 depending only on $m$ with $\lambda_2^2\ge2^{m+4}(1+m)^2/c_0$ and $\lambda_1\ge\sqrt m\,\lambda_2$. Let $(c_j)_{j\in J}$ be a finite family in $\mathbb S^m$, $R\ge1$, $A\ge1$, with at most $A$ of the $c_j$ in every $B(x,R)$. $R_1$ = least power of 2 with $R_1\ge R$,
$$M:=M_0(\Lambda)R_1^p,\qquad\kappa_j:=\kappa(c_j,R),\qquad J_+:=\{j:\kappa_j\ge M\}.$$

**Lemma 4 (subtree lemma).** Let $\mathcal Q$ be a finite non-empty family of pairwise disjoint dyadic subcubes of a cube $\mathsf Q_{\rm rt}\subset\mathbb R^m$, with weights $X_{\mathsf Q}\ge0$. There is $\mathcal Q'\subset\mathcal Q$ such that $\sum_{\mathcal Q'}X_{\mathsf Q}^{2/m}\ge(\sum_{\mathcal Q}X_{\mathsf Q})^{2/m}$ and every dyadic cube which properly contains a cube of $\mathcal Q'$ has at most 4 children
that contain a cube of $\mathcal Q'$. Consequently $\sum_{\mathsf Q\in\mathcal Q',\mathsf Q\subset\hat{\mathsf Q}}\operatorname{side}(\mathsf Q)^2\le\operatorname{side}(\hat{\mathsf Q})^2$ for every dyadic $\hat{\mathsf Q}\subset\mathsf Q_{\rm rt}$.

*Proof.* Induction on the number of generations between $\mathsf Q_{\rm rt}$ and the smallest cube of $\mathcal Q$. If $\mathcal Q=\{\mathsf Q_{\rm rt}\}$ take $\mathcal Q'=\mathcal Q$. Otherwise apply the induction hypothesis in the $2^m$ children, let $b_1\ge b_2\ge\dots\ge b_{2^m}\ge0$ be the numbers $(\sum_{\mathsf Q\subset\text{child}}X_{\mathsf Q})^{2/m}$ in decreasing order and keep the four children with the
largest values. It remains to see that $b_1+b_2+b_3+b_4\ge(\sum_{i\le2^m}b_i^{q})^{1/q}$, $q=\frac m2\ge1$. Let $s=b_1+\dots+b_4$. As $b_i\le b_4$ for $i>4$, $\sum b_i^q\le\Theta(b_1,\dots,b_4):=\sum_{i\le4}b_i^q+(2^m-4)b_4^q$, a convex function; the set $\{b_1\ge b_2\ge b_3\ge b_4\ge0,\sum=s\}$ is the convex hull of the four points
$\frac sh(1,\dots,1,0,\dots)$ ($h$ ones, $1\le h\le4$), where $\Theta=h(s/h)^q\le s^q$ for $h\le3$ and $\Theta=2^m(s/4)^q=s^q$ for $h=4$. The last claim: induction again, with $4(\operatorname{side}/2)^2=\operatorname{side}^2$. $\square$

**Proposition 2.** If $C_3$ (in the definition of $M_0$) is large enough, then a.s., whenever $J_+\ne\varnothing$, there are a subset $S'\subset J_+$ and radii $r_a\in\{1,2,4,\dots\}$, $a\in S'$, such that $(c_a,r_a)_{a\in S'}$ is admissible, every $B(c_a,r_a)$, $a\in S'$, is heavy, and
$$\sum_{a\in S'}r_a^4\ \ge\ \Big(\frac{\sum_{j\in J_+}\kappa_j}{(m+1)A(4\lambda_1)^pM_0}\Big)^{2/m}.\tag{4.1}$$
*Moreover there are a face index $i\in\{0,\dots,m\}$ and pairwise disjoint dyadic subcubes $\mathsf Q_a$ of $\mathsf Q_{\rm rt}=-\sqrt n\mathbf 1+[0,L_0)^m$ ($L_0$ the power of 2 in $(2\sqrt n,4\sqrt n]$) with $\operatorname{side}(\mathsf Q_a)=\lambda_2r_a$, $c_a=\pm\varphi_i(u_a)$, $u_a\in\mathsf Q_a$, such that $\{\mathsf Q_a\}_{a\in S'}$ has the 4-children property of Lemma 4.* Here
$\varphi_i(u)=(e_i+u/\sqrt n)/|\cdot|$, $u\in[-\sqrt n,\sqrt n]^m\subset e_i^\perp$.

*Proof.* *Maximal radii.* For $j\in J_+$, $\kappa(c_j,R_1)\ge\kappa_j\ge M_0R_1^p$, so $B(c_j,R_1)$ is heavy. Let $r_j$ be the largest power of 2, $r_j\ge R_1$, with $B(c_j,r_j)$ heavy; by (0.2) $M_0r_j^p\le C_0n^{p/2}$, so $r_j$ exists and $r_j^2\le(C_0/M_0)^{2/p}n\le c_0n/\lambda_1^2$ if $C_3$ is large. For every power of 2 $r>r_j$: $\kappa(c_j,r)<M_0r^p$.
*Vitali.* Go through $J_+$ in the order of decreasing $r_j$ and select $j$ if $\Delta(c_j,c_a)\ge\lambda_1(r_j+r_a)$ for all $a$ selected before. Let $S$ be the selected set. For each $j\in J_+$ there is $a\in S$ with $r_a\ge r_j$, $\Delta(c_j,c_a)\le2\lambda_1r_a$, so $B(c_j,R)\subset B(c_a,4\lambda_1r_a)$, and $\kappa(c_a,4\lambda_1r_a)<M_0(4\lambda_1r_a)^p$. Every pair $(y,V)\in Y$ is counted in at most
$A$ of the $\kappa_j$. So $\sum_{J_+}\kappa_j\le AM_0(4\lambda_1)^p\sum_Sr_a^p$.
*One face.* Projective space is the union of the sets $\{\pm\varphi_i(u)\}$, $0\le i\le m$ (coordinate of largest modulus). Assign each $c_a$ to one $i$; for some $i$ the $a\in S$ assigned to $i$, forming $S_i$, have $\sum_{S_i}r_a^p\ge\frac1{m+1}\sum_Sr_a^p$. For $u,u'\in[-\sqrt n,\sqrt n]^m$
$$\frac{|u-u'|}{1+m}\le\Delta(\varphi_i(u),\varphi_i(u'))\le|u-u'|:\tag{4.2}$$
with $v=u/\sqrt n$, $v'=u'/\sqrt n$, $\delta\ge\sin\delta=\big(\frac{|v-v'|^2+|v\wedge v'|^2}{(1+|v|^2)(1+|v'|^2)}\big)^{1/2}\ge\frac{|v-v'|}{1+m}$, and the gnomonic map is 1-Lipschitz.
*Cubes.* For $a\in S_i$ let $\mathsf Q_a$ be the dyadic subcube of $\mathsf Q_{\rm rt}$ of side $\lambda_2r_a$ containing $u_a$ ($\lambda_2r_a\le\lambda_1r_a\le\sqrt{c_0n}<L_0$). If $\mathsf Q_a\cap\mathsf Q_b\ne\varnothing$, $a\ne b$, the cubes are nested and $\Delta(c_a,c_b)\le|u_a-u_b|\le\sqrt m\lambda_2\max(r_a,r_b)<\lambda_1(r_a+r_b)$, a contradiction. Apply Lemma 4 to $\{\mathsf Q_a\}_{S_i}$ with
$X_a=r_a^{2m}$: this gives $S'\subset S_i$ with $\sum_{S'}r_a^4\ge(\sum_{S_i}r_a^{2m})^{2/m}\ge(\sum_{S_i}r_a^p)^{2/m}$ ($p\le2m$, $r_a\ge1$). This is (4.1).
*Admissibility.* $\Delta(c_a,c_b)\ge\lambda_1(r_a+r_b)\ge12(r_a+r_b)$. Let $a\in S'$, $t>0$ and $S'_t=\{b\in S'\setminus\{a\}:\Delta(c_a,c_b)\le t\}\neq\varnothing$. For $b\in S'_t$, $|u_a-u_b|\le(1+m)t$, so $u_b$ lies in one of at most $2^m$ dyadic cubes $\hat{\mathsf Q}$ of side $L\in[2(1+m)t,4(1+m)t)$ (if $L>L_0$ use $\mathsf Q_{\rm rt}$ alone). $\operatorname{side}(\mathsf Q_b)=\lambda_2r_b\le\lambda_1r_b\le t\le L$, so
$\mathsf Q_b\subset\hat{\mathsf Q}$. By Lemma 4, $\lambda_2^2\sum_{S'_t}r_b^2\le2^m16(1+m)^2t^2$, hence $\sum_{S'_t}r_b^2\le c_0t^2$. $\square$

*Remark.* For $m=2$ every dyadic cube has 4 children and Lemma 4 is void ($S'=S_i$). For $m\ge3$ it is the step that reduces $m$-dimensional families to 2-dimensional ones; it is sharp for full cubes, and this is where the speed $n$ (not $n^{m/2}$) comes from.

## 5. Theorem M; proof of P4

> **Theorem M.** Let $2\le k\le m$, $A_1,A,R\ge1$, $\eta>0$. There are $M\in\mathbb N$, $c>0$, $C<\infty$ depending only on $(m,k,A_1,A,R,\eta)$ such that for all $n\ge1$, every $k$-system with constant $A_1$ and every finite family $(c_j)_{j\in J}$ with at most $A$ of the $c_j$ in every ball $B(x,R)$:
> $$\mathbb P^*\Big\{\sum_{j\in J}(\kappa(c_j,R)-M)_+\ge\eta n^{m/2}\Big\}\le Ce^{-cn}.$$

*Proof.* Let $\eta\le1$, $M=M_0(\Lambda)R_1^p$. On the event, $\sum_{J_+}\kappa_j\ge\eta n^{m/2}$, so by Proposition 2 there is $(c_a,r_a)_{a\in S'}$ with all $B(c_a,r_a)$ heavy and $\mathcal Z:=\sum_{S'}r_a^4\ge z_0n$, $z_0:=\big(\eta/((m+1)A(4\lambda_1)^pM_0(\Lambda))\big)^{2/m}\le1$. By Proposition 1 the probability is at most
$$\sum_{(c_a,r_a)_{S'}:\ \mathcal Z\ge z_0n}\ \prod_{a\in S'}2e^{-\Lambda r_a^4/8},$$
the sum over all families that can occur in Proposition 2. *Counting them.* Let $\mathcal T$ be the set of all dyadic subcubes of $\mathsf Q_{\rm rt}$ that contain some $\mathsf Q_a$, $a\in S'$ (a rooted tree with leaves $\mathsf Q_a$). The number of trees $\mathcal T$ with $v$ elements is at most $2^{2^mv}$ (list the nodes generation by generation and record for each its set of
children). Given $i$ and $\mathcal T$, the $r_a=\operatorname{side}(\mathsf Q_a)/\lambda_2$ are determined, and $c_a$ is one of the $c_j$ with a representative in $\varphi_i(\mathsf Q_a)$, a set of $\Delta$-diameter $\le\sqrt m\lambda_2r_a$: at most $CAr_a^m$ choices ($C=C(m)$; cover by balls of radius $R\ge1$). For $\Lambda\ge\Lambda_1(A,m)$, $CAr^m\cdot2e^{-\Lambda r^4/16}\le1$ for all $r\ge1$. So the sum is at
most $(m+1)\sum_{\mathcal T:\mathcal Z\ge z_0n}e^{-\Lambda\mathcal Z/16}$.
*Size of $\mathcal T$.* In generation $l$ (side $L_02^{-l}$, $0\le l\le\log_2L_0$, as $\lambda_2r_a\ge1$) $\mathcal T$ has at most $\min(|S'|,4^l)$ elements. Hence, with $|S'|\le\sum r_a^2\le L_0^2/\lambda_2^2\le n$ (Lemma 4 for $\mathsf Q_{\rm rt}$),
$$v=\#\mathcal T\le\tfrac43|S'|+|S'|\Big(1+\log_4\frac{L_0^2}{|S'|}\Big)\le3|S'|\Big(1+\log\frac{16n}{|S'|}\Big).$$
$x\mapsto x(1+\log\frac{16n}x)$ increases on $(0,16n]$, $|S'|\le X:=\min(\mathcal Z,n)$ and $X\ge z_0n$, so $v\le3X(1+\log\frac{16}{z_0})\le3\mathcal Z(1+\log\frac{16}{z_0})$. Therefore
$$\sum_{\mathcal T:\mathcal Z\ge z_0n}e^{-\Lambda\mathcal Z/16}\le e^{-\Lambda z_0n/32}\sum_{v\ge1}2^{2^mv}\exp\Big(-\frac{\Lambda v}{96(1+\log(16/z_0))}\Big)\le e^{-\Lambda z_0n/32},$$
provided $\Lambda\ge96(1+\log\frac{16}{z_0})(2^m+1)$. *Choice of $\Lambda$.* $M_0(\Lambda)=\lceil C_3\Lambda^{k+1}\rceil$ is polynomial in $\Lambda$, so $\log(1/z_0)\le C(1+\log\Lambda+\log A+\log\frac1\eta)$, and the last condition holds for all $\Lambda\ge\Lambda_2(m,k,A_1,A,\eta)$. Fix such a $\Lambda\ge\max(\Lambda_0,\Lambda_1,\Lambda_2)$. $\blacksquare$

**P4 is Theorem M with $k=m$**, $\mathcal V=\{\mathbb S^m\}$, $\mathbb F=\mathbb S^m$, $A_1=1$, because $\mathfrak B_R(c)\subset B(c,R)$ ($\delta\le\tan\delta$) and the hypothesis on $(c_j)$ is the same. **P4: VALID.** (Here $M$, $c$, $C$ depend on $(m,R,A,\eta)$ only; $R$ enters only through $M=M_0R_1^{2m}$.)

## 6. P3

**Theorem (P3, all $m\ge2$).** Let $R\ge1$. There are $C<\infty$, $c>0$ depending only on $(m,R)$ such that for all $n\ge1$, finite families of charts $(c_a,O_a)_{a\in\mathcal S}$ with pairwise $\Delta(c_a,c_b)\ge2$, compact convex $E_a\subset\{|u|\le R\}$ and integers $\kappa_a\ge1$: $\mathbb P\{N(P_{c_a,O_a};E_a)\ge\kappa_a\ \forall a\}\le C^{|\mathcal S|}\exp(-c(\sum_a\kappa_a)^{2/m})$.

*Proof.* Take the $k$-system with $k=m$. By 0.5 the event implies $\kappa(c_a,R)\ge\kappa_a$ for all $a$. Packing gives at most $A=A(m,R)$ of the $c_a$ in a ball $B(x,R)$. Fix $\Lambda=\Lambda(m)$ such that Propositions 1, 2 hold and $\sum_{r=1,2,4,\dots}2e^{-\Lambda r^4/16}\le1$; put
$M=M_0R_1^{2m}$ and $\mathcal S_+=\{a:\kappa_a\ge M\}$, a deterministic set. If $\sum_{\mathcal S_+}\kappa_a<\frac12\sum\kappa_a$ then $\sum\kappa_a\le2M|\mathcal S|$ and, since $(\sum\kappa_a)^{2/m}\le\sum\kappa_a$, the claim holds with $c\le1$, $C\ge e^{2M}$. Otherwise apply Proposition 2 to the family $(c_a)_{a\in\mathcal S_+}$: on the event there are $S'\subset\mathcal S_+$ and an admissible family
$(c_a,r_a)_{S'}$ of heavy balls with $\sum_{S'}r_a^4\ge Z_0:=c'(\sum_{\mathcal S}\kappa_a)^{2/m}$, $c'=c'(m,R)>0$. By Proposition 1 and a union bound over $S'\subset\mathcal S$ and $(r_a)$,
$$\mathbb P\le\sum_{S'\subset\mathcal S}\sum_{(r_a)}1[\textstyle\sum r_a^4\ge Z_0]\prod_{S'}2e^{-\Lambda r_a^4/8}\le e^{-\Lambda Z_0/16}\prod_{a\in\mathcal S}\Big(1+\sum_r2e^{-\Lambda r^4/16}\Big)\le2^{|\mathcal S|}e^{-\Lambda c'(\sum\kappa_a)^{2/m}/16}.\qquad\blacksquare$$
For $m=2$ the right side is $\prod_aCe^{-c\kappa_a}$. **P3: VALID** (for $m=2$ and $m\ge3$). For $m=2$ these are the joint tails asked for in [KU] Remark 10.2, so P1 also follows from P3 by that remark; below I use Theorem M instead.

## 7. P1 and P2

I use the decomposition of [KU] (§§9, 10, 12), which I checked for the points used here. Notation of [KU]: cells $C_j$, $j\in J$, of scaled size $s$, $|J|=(m+1)K^m$, $K=\lceil2\sqrt n/s\rceil$, centres $c_j\in C_j$, charts $\psi_j$, convex sets $K_j=\psi_j^{-1}(C_j)$ with $K_j^{+2}\subset\{|u|\le R_s\}$, $R_s=\sqrt ms+3$;
$v_{\min}=(1+m)^{-(m+1)/2}(s/2)^m$; $S_j=N(P_{c_j};K_j^{+2})$; truncated variables $\tilde X_j\in[0,M]$; $B_1,B_2,B_3$ numbers of bad cells. [KU] (9.1)–(9.3), (12.1): a.s.
$$N(f)\le2\sum_J\tilde X_j+2\sum_J(S_j-M)_++2M(B_1+B_2+B_3)+\mathcal R,\qquad\mathcal R=2\sum_{e\in\mathcal E_{\rm co}}\#(Z(f)\cap e)\ (m=2),\quad\mathcal R=2(m-1)!\sum_{k=1}^{m-1}\sum_{G\in\mathcal G^{(k)}}N^\circ(G)\ (m\ge3).\tag{7.1}$$
Note $v_{\min}|J|\ge c_mn^{m/2}$ with $c_m>0$ **independent of $s$**, and $2v_{\min}|J|\le V_n$.
*Check of the boundary term for $m\ge3$.* A component of $Z(f)$ is contained in some $\pm\operatorname{int}C_j$ or meets the image $\chi(\Phi)$ of an $(m-1)$-cube $\Phi$ of the subdivided facets; in the second case it contains a component of $Z(f)\cap\chi(\Phi)$, and disjoint components contain different ones. For a closed $k$-cube $\Phi$, a component $\Lambda'$ of $Z(f)\cap\chi(\Phi)$ either
lies in $\operatorname{relint}\chi(\Phi)$, and then it is a component of $Z(f|_V)$, $V$ the great $k$-sphere of $\chi(\Phi)$, counted by $N^\circ(\chi(\Phi))$; or it meets the image of a facet $\Phi'$ and contains a component of $Z(f)\cap\chi(\Phi')$, again injectively. Induction on $k$ (a.s. $f\ne0$ at the vertices), with $(k-l)!$ chains of faces from an $l$-face to $\Phi$, gives
at most $(m-1)!\sum_{\Phi'}N^\circ(\chi(\Phi'))$ over the faces of dimension $\ge1$.

**P1.** In the proof of [KU] Theorem A₊ all exceptional events except (E3) $=\{\sum_J(S_j-M)_+\ge\eta v_{\min}|J|\}$ have probability $\le Ce^{-c|J|}\le Ce^{-c'n}$ ([KU] §10: (E1), (E2), (E4)–(E6); Remark 10.2). Replace the treatment of (E3) and the choice of $M$ there by the following. $S_j\le\kappa(c_j,R_s)$ by 0.5 ($k=m=2$). The family $(c_j)_{j\in J}$
has at most $A=A_m(2R_s/s+2\sqrt m)^m$ members in a ball $B(x,R_s)$ ([KU] (3.7); $c_j\in C_j$). So with $M\ge\max(\eta v_{\min},M_*)$, $M_*$ from Theorem M for $k=m$, $A$, $R=R_s$ and $c_m\eta$ in place of $\eta$, $\mathbb P\text{(E3)}\le Ce^{-cn}$. $M_*$ depends on $\eta$ and $s$, which are chosen before $M$ in [KU] §10; $\bar\delta,\mu,r,n_0$
are chosen after $M$ exactly as there (Lemma H of that file and its conditions on $P_1$ are not needed any more). The conclusion $N(f)\le(\nu+7\eta)V_n$ outside the exceptional events is unchanged. For $n<n_0$ enlarge $C$. **P1: VALID.** $\blacksquare$

**P2, $m\ge3$.** Use the proof of [KU] Theorem C ([KU] §12.7) in the same way. (E3) is treated as for P1 (Theorem M, $k=m$). The remaining slow events are, for $2\le k\le m-1$,
$$(\mathrm E1_k)\quad\sum_{G\in\mathcal G^{(k)}}N^\circ(G)>x:=\frac{\eta v_{\min}|J|}{(m-1)(m-1)!}\ \ (\ge c_m'\eta n^{m/2},\ c_m'>0\text{ independent of }s).$$
*The $k$-systems.* $\mathcal G^{(k)}$ consists of the pieces $G=y_i(\Phi'/\sqrt n)$, $\Phi'$ a $k$-dimensional face of a cube of the lattice $-\sqrt n\mathbf1+\sigma\mathbb Z^m$, $\sigma=s'/\lceil s'\rceil\in[\frac89,1]$, inside $[-\sqrt n,\sqrt n]^m$; $N^\circ(G)$ counts the components of $Z(f|_{V})$ inside $\operatorname{relint}G$, $V=\mathbb S_G$ the great $k$-sphere of $G$.
Split $\mathcal G^{(k)}$ into the $(m+1)\binom mk$ classes $\mathcal G_{i,I}$ (face $i$, direction $\mathbb R^I$ of $\Phi'$, $|I|=k$). For one class let $\mathcal V_{i,I}$ be the set of the great spheres $V=\mathbb S_G$ and $\mathbb F_i=\pm y_i([-1,1]^m)$. The spheres correspond to parallel $k$-planes $\{u_{I^c}=\text{const}\}$ with constants in a translate of $\sigma\mathbb Z^{m-k}$.
If $V$, $V'$ meet $\mathbb F_i\cap B(x,t)$ then by (4.2) there are points $u,u'$ of the two planes in $[-\sqrt n,\sqrt n]^m$ with $|u-u'|\le2(1+m)t$. So for $t=1/A_1<\frac4{9(1+m)}$ the planes coincide, and for $t>0$ at most $C(1+t)^{m-k}$ planes occur. So $(\mathcal V_{i,I},\mathbb F_i)$ is a $k$-system with a constant $A_1=A_1(m)$.
*The estimate.* By [KU] (12.3), $G=\psi_{c_G,O_G}(E_G)$ with $E_G$ compact convex in $\{|u|\le\sqrt m\}\subset\mathbb R^k$; so $G\subset B(c_G,\sqrt m)$, and by 0.5 $N^\circ(G)\le\#\{(y,V)\in Y:V=\mathbb S_G,y\in G\}\le\kappa(c_G,\sqrt m)$. By [KU] (12.4) at most $A=A_{\mathcal G}(1+\sqrt m)^m$ of the centres lie in a ball $B(x,\sqrt m)$, $A=A(m)$ independent of $s,n$.
Let $M_k$ be the number $M$ of Theorem M for $(m,k,A_1(m),A(m),\sqrt m)$ and $\eta'=c_m'\eta/(2(m+1)2^m)$; it depends on $m,\eta$ only, **not on $s$**. Outside an event of probability $Ce^{-cn}$,
$$\sum_{\mathcal G^{(k)}}N^\circ(G)\le M_k|\mathcal G^{(k)}|+\sum_{i,I}\sum_{\mathcal G_{i,I}}(\kappa(c_G,\sqrt m)-M_k)_+\le M_k\,2m3^{m-1}(s+1)^{m-1}|J|+\tfrac x2$$
([KU] (12.2)). Since $v_{\min}\asymp s^m$, the first term is $\le\frac x2$ if $s\ge s_1(m,\eta)$. So the order of choice is: $\eta$; $M_k$ ($2\le k\le m-1$); $s$ (with the conditions of [KU] and $s\ge s_1$); $M$; $\bar\delta,\mu,r,n_0$. Now every exceptional event has probability $\le Ce^{-cn}$ (those of [KU] at speed $|J|\asymp n^{m/2}\ge cn$), and outside them
$N(f)\le(\nu+7\eta)V_n$ as in [KU] §12.7. **P2: VALID.** $\blacksquare$

## 8. P6 and P7

**P6.** Let $m\ge2$, $\Lambda_*<\infty$. *There are $C,n_0$ with $\mathbb P\{N(f_n)\ge\Lambda_*V_n\}\ge e^{-Cn^{m/2}}$ for $n\ge n_0$.*

*Proof.* *Model polynomial.* For $D\ge2$ let $\mathsf q(u)=\prod_{l\le m}T_D(u_l)^2-\frac12$ ($T_D$ Chebyshev), of degree $2mD$. The zeros of $T_D$ divide $(-1,1)$ into $D+1$ intervals, $D-1$ of them between consecutive zeros, each containing a point with $|T_D|=1$. So $[-1,1]^m$ contains $(D-1)^m$ boxes with disjoint interiors on whose boundary $\mathsf q=-\frac12$ and in each of
which $\mathsf q=\frac12$ somewhere. If $g$ is continuous and $|g-\mathsf q|\le\frac14$ on $[-1,1]^m$, then $g<0$ on the boundary of each box and $g>0$ somewhere inside, so at least one component of $Z(g)$ lies in the open box: $g$ has at least $(D-1)^m$ components of its zero set inside $(-1,1)^m$. As $|T_D(z)|\le(1+2|z|)^D$, $|\mathsf q(w)|\le2(2+2|w|)^{2mD}$ on $\mathbb C^m$.
*Superposition.* Let $L\ge4\sqrt m$ and $(c_j)_{j\in\mathcal J}$ a maximal family with pairwise $\Delta\ge L$; so $c(\sqrt n/L)^m\le\#\mathcal J\le Cn^{m/2}$ for $n\ge L^2$. For $n\ge8mD$ let $h_j\in H$ be the polynomial with $h_j(c_j+O_jw/\sqrt n)=\mathsf A\,\mathsf q(w)$, $\mathsf A>0$, and $h=\sum_jh_j$. For $z\in\mathbb C^{m+1}$, by homogeneity,
$|h_j(z)|\le2\mathsf A|z\cdot c_j|^{n-2mD}(2|z\cdot c_j|+2\sqrt n|P_{c_j^\perp}z|)^{2mD}$. Let $z=c_l+O_lw/\sqrt n$, $w\in\mathbb C^m$, $|w|\le\sqrt m$, $\Delta=\Delta(c_j,c_l)=\sqrt n\delta$. Then $|z\cdot c_j|\le\cos\delta+\sqrt m\sin\delta/\sqrt n$ and $\sqrt n|P_{c_j^\perp}z|\le\Delta+\sqrt m$; with $1-\cos\delta\ge2\delta^2/\pi^2$ and $n-2mD\ge\frac34n$:
$$|h_j(z)|\le2\mathsf A\,e^{-\frac{3}{2\pi^2}\Delta^2+\sqrt m\Delta}(4+2\sqrt m+2\Delta)^{2mD}\cdot C .\tag{8.1}$$
So there is $L(D)=C_m\sqrt{D\log(D+1)}$ such that for $\Delta\ge L(D)$ the right side is $\le\mathsf Ae^{-\Delta^2/C_m'}$, and for $L=L(D)$ ($C_m$ large), by packing, $\sum_{j\ne l}|h_j(c_l+O_lw/\sqrt n)|\le\mathsf A/16$ for all $l$ and $|w|\le\sqrt m$.
*Norm.* By (0.1) in the chart $c_l$, $\langle h_l,G\rangle=\sum_{|\beta|\le2mD}a_\beta(h_l)a_\beta(G)\beta!\frac{(n-|\beta|)!n^{|\beta|}}{n!}$, so $|\langle h_l,G\rangle|\le C(D,m)\mathsf A\sup_{|w|\le1}|G(c_l+O_lw/\sqrt n)|$ (Cauchy). With $G=h_j$ and the decay just proved, $\|h\|^2\le\sum_{j,l}|\langle h_l,h_j\rangle|\le C(D,m)\mathsf A^2\#\mathcal J$.
*Cameron–Martin.* If $U=-U\subset H$ is measurable, $\mathbb P\{f-h\in U\}=e^{-\|h\|^2/2}\mathbb E[1_U(f)e^{-\langle h,f\rangle}]\ge e^{-\|h\|^2/2}\mathbb P\{f\in U\}$. Let $U=\{f:\sup_{|u|\le\sqrt m}|P_{c_j}(u)|\le K_0\text{ for at least half of the }j\in\mathcal J\}$, $K_0=4\sup_n\mathbb E\sup_{|u|\le\sqrt m}|P_c(u)|<\infty$ (Lemma 1). By Markov $\mathbb P\{f\in U\}\ge\frac12$.
If $f-h\in U$ and $\mathsf A=16K_0$, then for at least half of the $j$, $|P_{c_j}-\mathsf A\mathsf q|\le K_0+\mathsf A/16\le\mathsf A/8$ on $[-1,1]^m$, so $f$ has at least $(D-1)^m$ nodal components in $\psi_{c_j}((-1,1)^m)$; these sets are disjoint. Hence with probability $\ge\frac12e^{-C(D,m)n^{m/2}}$
$$N(f_n)\ge\tfrac12\#\mathcal J(D-1)^m\ge c\,n^{m/2}\Big(\frac{D-1}{L(D)}\Big)^m,\qquad\Big(\frac{D-1}{L(D)}\Big)^m\asymp\Big(\frac{D}{\log D}\Big)^{m/2}\to\infty\ (D\to\infty).$$
Choose $D=D(\Lambda_*,m)$. $\square$ For $m=2$ and $\Lambda_*>\nu+\varepsilon$ this shows that $e^{-cn}$ in P1 cannot be replaced by $e^{-n\omega_n}$, $\omega_n\to\infty$. **P6: VALID.** (For $m\ge3$ there is a gap between the speed $n$ of P2 and the lower bound at speed $n^{m/2}$; nothing here says that $n$ is optimal for $m\ge3$.)

**P7.** [KL] Theorem A: for $m\ge1$, $\varepsilon>0$: $\mathbb P\{N(f_n)<(\nu-\varepsilon)V_n\}\le Ce^{-cn^{m/2}}$ for all $n\ge1$. With P2 and $n^{m/2}\ge n$ for $m\ge2$, $\mathbb P\{|N(f_n)-\nu V_n|>\varepsilon V_n\}\le Ce^{-cn}$. For $m=2$ the upper side is optimal by P6. **P7: VALID.**

## 9. P5: every level

Fix $t\in\mathbb R$; constants may depend on $t$. $N_t(f)$ counts the components of $\{x\in\mathbb S^m:f(x)=t\}$. $\nu_t=\lim_\rho\mathbb EN_t(F;\{|u|<\rho\})/\operatorname{vol}\{|u|<\rho\}$ for the Bargmann–Fock field $F$ (covariance $e^{-|u-u'|^2/2}$), $N_t(F;U)$ = number of components of $\{F=t\}$ contained in $U$; $\nu_t=\nu_{-t}$.
Since $f(-x)=(-1)^nf(x)$, components of $\{f=t\}$ in $-U$ are the antipodes of components of $\{f=(-1)^nt\}$ in $U$. So two levels $\sigma\in\{t,(-1)^nt\}$ are treated in projective charts. The proof is written as changes to §§0–7.

**9.1 Theorem M at level $\sigma$.** *Peaks.* For $V\in\mathcal V$ let $Y_V^\sigma\subset V$ contain, for each component of $\{x\in V:f(x)\ne\sigma\}$ (on the sphere $V$, not modulo $\pm$), one maximum point of $|f-\sigma|$ on its closure; $Y^\sigma=\{(y,V):y\in Y^\sigma_V\cap\mathbb F\}$, $\kappa^\sigma(x,r)=\#\{(y,V)\in Y^\sigma:y\in B(x,r)\}$
($B(x,r)$ is still a projective ball). A.s. $\{f|_V=\sigma\}$ has no singular point (Bulinskaya's lemma: $(f,\nabla f)|_V$ has a bounded density and $f$ is smooth). 0.5 holds with $\{P_c=0\}$ replaced by $\{F_c=\sigma\}$ (same proof).
*Total number.* $\#Y^\sigma\le C_0n^{p/2}$: in an open hemisphere of $V$, $\{f=\sigma\}$ is $\{P(u)=\sigma(1+|u|^2/n)^{n/2}\}$. For $\sigma>0$ (the case $\sigma<0$ is symmetric) $\{f>\sigma\}=\{P>0,P^2>\sigma^2(1+|u|^2/n)^n\}$ and $\{f<\sigma\}=\{P<0\}\cup\{P^2<\sigma^2(1+|u|^2/n)^n\}$; by 0.4 (as there, with $\ge\epsilon$) each of these three sets has at most $Cn^k$
components, and the number of components of a union is at most the sum. Every component of $\{f|_V\ne\sigma\}$ is open and meets one of the two open hemispheres of $V$.
*Lemma 3 at level $\sigma$.* Let $M_0(\Lambda):=\lceil C_3\Lambda^{2m}\rceil$ (this only strengthens the earlier requirement; $M_0$ is still polynomial in $\Lambda$) and call $B(c,r)$ heavy if $\kappa^\sigma(c,r)\ge2M_0r^p$. Then for one of the two choices $c'=\pm c$ at least $M_0r^p$ of the peaks in $B(c,r)$ satisfy $y\cdot c'>0$; use the chart $c'$
and these peaks only. Replace $F$ by $F-\sigma$ and $P$ by $P^\sigma(w)=P(w)-\sigma(1+w\cdot w/n)^{n/2}$, holomorphic in $|w|<\sqrt n$, where $|P^\sigma(w)|\le(\Psi+|\sigma|)e^{4|w|^2}$; on $\mathbb R^m$, $F-\sigma=\varrho P^\sigma$. In (2.1) Cauchy's estimates use $|w|\le2\sqrt mr+\sqrt{d/8}$, so they are legitimate if $d\le n$ and $r^2\le n/(100m)$; the second condition
holds in Proposition 2 ($C_3$ large), and also $D=\Lambda r^2\le\Lambda(C_0/M_0)^{2/p}n\le n$ because $\Lambda\cdot\Lambda^{-4m/p}\le\Lambda^{-1}$. In (2.4) put $d=\min(n,\lfloor c_2(\kappa_l(x)/a(\ell))^{1/k}\rfloor)$. If the minimum is $n$, then, since each $V$ carries at most $Cn^k$ peaks, $\kappa_l(x)\le a(\ell)Cn^k=a(\ell)Cd^k$; so in case (A) the inequality
$\kappa_l(x)\le a(\ell)Cd^k$ holds in all cases, and cases (B), (C), (D) are unchanged (in (C), (D) $d<\max(1,72m\ell^2)\le n$ for the scales $\ell\le4r$ in question). In (2.2) and (D) "nodal domain of $f|_V$" is replaced by "component of $\{f|_V\ne\sigma\}$", "zero of $F$" by "zero of $F-\sigma$"; $\nabla_{L_V}F(x)=0$ at the peaks as before. With
$\Psi\le e^{\varepsilon_1D}$ and $\Lambda\ge\Lambda_0(\cdot,t)$ all inequalities remain true, with $G(x)=\log(1/|F(x)-\sigma|)$.
*Proposition 1.* The net argument gives $|F_a(y_{a,i})-\sigma|\le2e^{-g_{a,i}}$, $|\partial_vF_a(y_{a,i})|\le\bar K_ah$; the density bound of Lemma 2 holds at every point of $\mathbb R^K$, so the estimate is the same; the choice of signs $c'_a=\pm c_a$ costs a factor $2^{|S|}$. So the probability is at most $\prod_S4e^{-\Lambda r_a^4/8}$. *Proposition 2 and Theorem M* are unchanged (they use only
heaviness, (0.2) and Proposition 1). Result: **Theorem M holds for $\kappa^\sigma$**, with constants depending also on $t$.

**9.2 The decomposition at level $t$.** In [KU] §9 replace $\mathrm{Crit}_\mu(u;E)$ by $\mathrm{Crit}^\sigma_\mu(u;E)=\{x\in E:|u(x)-\sigma|\le\mu,|\nabla u(x)|\le\mu\}$ and counts of components of zero sets by counts of components of level sets $\sigma$: $\tilde Y_j^\sigma,\tilde X_j^\sigma,S_j^\sigma,B_i^\sigma$. The stability lemma ([KL] 9.1) is applied to $u=f_j-\sigma$ and
$u=F_{r,j}-\sigma$. This gives, as (7.1),
$$N_t(f)\le\sum_{\sigma\in\{t,(-1)^nt\}}\Big[\sum_J\tilde X^\sigma_j+\sum_J(S^\sigma_j-M)_++M(B_1^\sigma+B_2^\sigma+B_3^\sigma)+\mathcal R^\sigma\Big]\tag{9.1}$$
(two terms if $t=(-1)^nt$ are counted twice), $\mathcal R^\sigma$ = number of points of $\{f=\sigma\}$ on the arcs of $\mathcal E_{\rm co}$ for $m=2$, and $(m-1)!\sum_{k}\sum_{\mathcal G^{(k)}}N^{\circ,\sigma}(G)$ for $m\ge3$ ([KU] Lemma 12.1 is a statement about closed sets and its proof does not use the level).
- *Fluctuations* (E2): $\tilde X_j^\sigma$ is a bounded function of $F_r|_{\psi_j(K_j^{+2})}$; Hoeffding over the classes, unchanged.
- *Bad cells* (E4)–(E6): (9.6) of [KU] and Lemma 10.2′ use only that $(f^{c,O}(u),\nabla f^{c,O}(u))$ has a density bounded *everywhere*; unchanged. Lemma 9.7: discretize $F_{c_j}$ instead of $P_{c_j}$; the vector $(F_{c_j}(y_j),\nabla F_{c_j}(y_j))_j$ has a density $\le C(\rho)^{|S|}$ everywhere (Lemma N3 of [KU] and the triangular change of variables
  $F=\varrho P$, $\nabla F=\varrho\nabla P+P\nabla\varrho$ with determinant $\varrho^{m+1}$), and the rest is the same. $B_3$ does not involve the level.
- *Truncation* (E3): $S_j^\sigma\le\kappa^\sigma(c_j,R_s)$ and Theorem M at level $\sigma$, speed $n$.
- *Boundary, $k\ge2$*: as in §7 with Theorem M at level $\sigma$ for the same $k$-systems.
- *Boundary, $k=1$ (arcs)*: Proposition E$_K$ of [KU] for $\#(\{f=\sigma\}\cap e)$. With $\phi_e(\zeta)=f(c_e+\zeta b_e/\sqrt n)$ the points of $\{f=\sigma\}\cap e$ are zeros $|\tau|\le0.55$ of $\phi_e(\zeta)-\sigma(1+\zeta^2/n)^{n/2}$, holomorphic in $|\zeta|\le2$ ($n\ge400$), of modulus at most $\Psi_e^*+e^2|\sigma|\le(1+e^2|\sigma|)(1+\Psi^*_e)$ there, and equal to $f(c_e)-\sigma$ at $0$. Jensen's formula
  gives $\#\le\log_2\frac{(1+e^2|\sigma|)(1+\Psi_e^*)}{|f(c_e)-\sigma|}$. The first factor in the proof of Proposition E$_K$ changes by a constant per arc ($\Phi^2$ is replaced by $\sum_e(1+\Psi_e^*)^2\le2N+2\Phi^2$), the second uses only that the subvectors of $(f(c_e))$ in a class have densities $\le\pi^{-|S|/2}$ everywhere. So
  Proposition E$_K$ holds with constants depending on $(A,m,t)$, not on $s$.

**9.3 Means.** *For $s\ge s_2(m,\eta,t)$, every $M$, $\mu$, every $r$ large, and $n\ge n_0(s,M,\mu,r)$: $\mathbb E\tilde X_j^\sigma\le\nu_t\operatorname{vol}_n(C_j)+\eta v_{\min}$ for all $j$.* (This replaces [KU] Lemmas 9.4 and 12.6 and the use of the NS16 asymptotics.)
(i) *For every compact $K\subset\mathbb R^m$, $\mathbb EN_\sigma(F;K)\le\nu_t\operatorname{vol}(K)$.* Let $K\subset\{|u|<\rho_0\}$. For a component $\Gamma$ of $\{F=\sigma\}$ pick $p_\Gamma\in\Gamma$; $\{x:\Gamma\subset K+x\}\subset p_\Gamma-K$ has measure $\le\operatorname{vol}K$. So $\int_{|x|<\rho}N_\sigma(F;K+x)dx\le\operatorname{vol}(K)N_\sigma(F;\{|u|<\rho+\rho_0\})$ (only $\Gamma\subset\{|u|<\rho+\rho_0\}$ occur). Take
expectations, use stationarity, divide by $\operatorname{vol}\{|u|<\rho\}$ and let $\rho\to\infty$.
(ii) By [KU] (9.2) (second statement) $\mathbb E\tilde X_j^\sigma\le\mathbb E\min(N_\sigma(f_j;K_j^{+2}),M)+M\,\mathbb P\{\sup_{K_j^{+2}}|G_{r,j}|\ge\mu\}$, and the last term is $\le\frac\eta4v_{\min}$ for $r\ge r_0(\mu,M,s)$ ([KU] Lemma 10.1′).
(iii) *$\limsup_n\sup_j\big[\mathbb E\min(N_\sigma(f_j;K_j^{+2}),M)-\nu_t\operatorname{vol}(K_j^{+2})\big]\le0$.* The law of $f_j=F_{c_j}$ is that of $F^{(n)}(u)=\varrho_n(u)\sum_{|\beta|\le n}c_{n,\beta}\xi_\beta u^\beta/\sqrt{\beta!}$ by (0.1); with fixed $\xi_\beta$, $F^{(n)}\to F(u)=e^{-|u|^2/2}\sum_\beta\xi_\beta u^\beta/\sqrt{\beta!}$ a.s. in $C^1_{\rm loc}$ (dominated convergence of the series on a complex
neighbourhood). Suppose the claim fails along $n_l\to\infty$, $j_l$. The compact convex sets $K_{j_l}^{+2}\subset\{|u|\le R_s\}$ converge along a subsequence in the Hausdorff metric to $K_\infty$, and $\operatorname{vol}(K_{j_l}^{+2})\to\operatorname{vol}(K_\infty)$. Let $\epsilon>0$. For large $l$, $K_{j_l}^{+2}\subset K_\infty^{+\epsilon}$, and, since a.s. $\{F=\sigma\}$ has no singular point, the stability
lemma ([KL] 9.1 with $\ell=\epsilon$) gives a.s. for large $l$ $N_\sigma(F^{(n_l)};K_\infty^{+\epsilon})\le N_\sigma(F;K_\infty^{+2\epsilon})$. By bounded convergence and (i) the limsup of the first terms is $\le\nu_t\operatorname{vol}(K_\infty^{+2\epsilon})$; let $\epsilon\to0$: a contradiction.
(iv) $\operatorname{vol}(K_j^{+2})\le\operatorname{vol}(K_j)+C(s+1)^{m-1}$ (Steiner) and $\operatorname{vol}(K_j)\le(1+R_s^2/n)^{(m+1)/2}\operatorname{vol}_n(C_j)$ (Jacobian of $\psi_j$). As $v_{\min}\asymp s^m$, the claim follows for $s$ large and then $n$ large.

**9.4 Conclusion.** Choose the parameters in the order $\eta$; $M_k$ ($2\le k<m$); $s$; $M$; $\bar\delta,\mu,r,n_0$ as in §7. Outside events of total probability $Ce^{-cn}$, (9.1) and 9.3 give, since $\sum_J\operatorname{vol}_n(C_j)=\frac12V_n$, $N_t(f)\le2\cdot\nu_t\cdot\frac12V_n+C_m\eta v_{\min}|J|\le(\nu_t+C_m\eta)V_n$. Take $\eta=\varepsilon/C_m$. **P5: VALID** (written as a list of changes; it
relies on the lemmas of [KU] and [KL] quoted above). For $t=0$ this is a second proof of P1 and P2 that does not use NS16 Theorem 3 for the mean. $\blacksquare$

## 10. P8: literature

Short search, 15:01–15:03 PT: two general web searches and one on Kostlan curves with many ovals; arXiv API sorted by date for (Kostlan, components), (Kostlan, concentration), ("nodal components", concentration), ("upper tail", nodal), ("nodal domains", concentration), ("connected components", "Gaussian fields", "large deviations"),
("critical points", Gaussian, "exponential moment"). Found:
- counts far above the mean: Gayet–Welschinger (Publ. IHES 2011; curves with nearly the maximal number of ovals), Diatta–Lerario (FoCM 2022; more than $\alpha n^m$ components, probability $\le c_1e^{-c_2n}$);
- one variable: Aguirre–Nguyen–Wang, arXiv:2402.08773; polynomial systems of growing dimension: Subag, arXiv:2303.11924;
- $m=2$, no concentration near the mean: arXiv:2604.18350 (expected number of large components and nests), arXiv:2406.09659 (giant component of excursion sets);
- eigenfunction ensembles, where small components do not exist: Nazarov–Sodin 2009, Rozenshein, arXiv:2012.10302;
- general fields: Rivera–Vanneuville arXiv:1711.05009, McAuley arXiv:2601.04002 (limit theorems for non-local functionals; the paper also notes that the Nazarov–Sodin law of large numbers holds at every level). A search-engine summary attributed exponential concentration of nodal counts for general fields to the last paper; I did not
  verify any such statement there and the problem sheet records only super-polynomial bounds from it.

None of these contains P1–P6. The previous upper tail recorded for Kostlan's ensemble is the bound $e^{-c\sqrt n}$ of [KU] (sheet, part (b)). **P8: consistent with what I found** (negative statement; a short search cannot prove it).

## 11. Remarks, corrections, where to attack

**Corrections and precisions to the statements.** None of P1–P7 needs a correction. Precisions: (1) $c,C$ in P1, P2, P5, P7 depend on $(m,\varepsilon)$ and in P5 also on $t$. (2) P3 holds with one proof for all $m\ge2$, and in the stronger form where $N(P_a;E_a)$ is replaced by the number of peaks in $\mathfrak B_R(c_a)$. (3) Theorem M is slightly stronger than P4: it also covers
restrictions to families of great $k$-spheres; for P2, $m\ge3$, this (or a substitute) is needed for components that meet the cell boundaries, so P2 does not follow from P4 alone by the argument of [KU]. (4) For $m\ge3$ nothing here suggests that the speed $n$ is optimal; P6 leaves the range between $n$ and $n^{m/2}$. (5) In P5 the existence of $\nu_t$ is part of the
statement (the proof of the Nazarov–Sodin theorem is level-independent); I use only the definition of $\nu_t$ as the limit of the mean density in balls.

**Attempts to refute.** (a) *Many balls with a bounded overload* ($m\ge3$): $\eta n^{m/2}/M$ unit balls each with $M$ peaks. One-variable test functions control only 2-dimensional densities, and a union bound over unstructured sparse subsets costs $e^{cn\log n}$; this looked fatal for P4 with $m\ge3$. The subtree lemma repairs it: entropy per selected ball $\asymp\log(M/\eta)$
against a gain $\Lambda\asymp M^{1/(k+1)}$. (b) *Clusters at very different scales* (peaks at distance $e^{-\text{large}}$): the density blows up, but $|f|$ at the peaks is smaller by more than the needed factor (Lemma 3). For $m=1$ the corresponding energy sum would diverge logarithmically (the exponent $k\ge2$ in case (A) is used). (c) *One ball with all peaks*: $n^{m}$ peaks
in a unit ball are allowed by Bezout; the bound gives $e^{-cn^2}$, consistent with $\dim H$ and with prescribing a degree-$n$ polynomial locally.

**Steps to attack first.** Lemma 2 (a)–(e): admissibility exponent 2, second-order vanishing at all other clusters, the norm bound with $2eB<1$. Lemma 3: absorption in case (B) and the exponent $k\ge2$ in case (A). Proposition 1: cancellation of the mesh $h$ (it needs *all* $k$ tangential derivatives at each point). Proposition 2: (4.1) with $p=m+k\le2m$. Theorem M: polynomial growth
of $M_0(\Lambda)$ against the linear gain in $\Lambda$. P2: $M_k$ is chosen before $s$.

**Imported results used** (hypotheses checked above): Milnor 1964, Theorem 3; Jordan–Brouwer for smooth compact hypersurfaces; Borell–TIS; Cameron–Martin for symmetric sets; [KU] §§9, 10, 12.4–12.7 and [KL] Lemma 10.2, 9.1, Theorem A.

## 12. Numerical sanity checks (evidence only)

`code_blind_A/check_blind_A.py`, output `code_blind_A/check_blind_A.out` (one process, niced, 3 seconds). (1) The covariance inequality of Lemma 1, $\log(\cos\delta+2s\sin\delta+s^2)-4s^2\le-\frac{2\delta^2}{3\pi^2}$: maximum of the difference on a grid is $0$ (attained at $\delta=s=0$). (2) The four-term inequality of Lemma 4 for $m=2,\dots,6$, $2\cdot10^4$ random
vectors each: smallest ratio $1.000$; exact optimization of 4-ary subtrees for random leaf sets ($m=3$, 4 generations; $m=4$, 3 generations): (leaves caught)$/|S|^{2/m}\ge1.000$. (3) Lemma 2 for one cluster, $m=k=2$, $n=4\cdot10^4$, exact covariance in 120-digit arithmetic, $r=1,2,3$ with $1,4,9$ points, random, collinear and clustered at scales down to
$10^{-12}$: $\big(-\frac12\log\det\Sigma-6\sum_{i<j}\log\frac{4r}{|x_i-x_j|}\big)/r^4$ stays below $0$, so the bound holds there with $C_2=0$. (4) The norm bound (e) for the explicit test functions with 5 far points: $\log\|G\|-\log A_g\le-17$.

## 13. What is not done

- No constant is explicit. P5 is written as a list of changes to P1–P4 and to [KU], not as a self-contained text. P1, P2, P5 quote [KU] for the cell geometry, the stability step and the events (E1), (E2), (E4)–(E6); I read these proofs and re-derived the boundary recursion, but not every constant.
- For $m\ge3$ the natural speed $n^{m/2}$ is not addressed: the test functions in Lemma 2 need 2-dimensional density of the points, and Lemma 4 is sharp, so this method stops at speed $n$.
- P8 rests on a search of a few minutes.
