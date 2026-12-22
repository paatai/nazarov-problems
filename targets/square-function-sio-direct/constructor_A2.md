Curated by Paata Ivanisvili

# N058 for s > 1: null forms, fractional planes, and what a direct proof has to do (target `square-function-sio-direct`, constructor A, part 2)

Continues `constructor_A.md` (0<s≤1, frozen, md5 fb9292ea41215b405debbfa1c20e5274). Notation as there; $d\ge2$, $1<s<d$ unless stated otherwise. Times: see Section 8.

**Status: PARTIAL.** For $s>1$ no implication of the source is proved here. Proved: a complete description of the "null form method" on triangles whose angles are bounded below (Theorem A) with its consequence for good pairs (Corollary A); an obstruction which shows that, for *every* $s\in(1,d)$, the triple energy ($\approx$ Wolff energy) cannot be bounded by the square function through any comparison of symmetrized forms, triangle by triangle, that uses only forms controlled at each vertex (Theorem B);
a lemma that removes the "linear" terms for homogeneous kernels (Lemma D). Section 6 reduces (iii)⇒(i) for good pairs to one statement about nearly collinear triangles, which is open.

## 0. Answers to the three questions

1. *Which forms are null forms?* All forms $N=H-\frac13\operatorname{Sym}H$ (Section 1). The useful question is which symmetric functions of triangles are vertex sums of forms controlled at one vertex. Section 2: the shapes of triangles form the hyperbolic plane, the generators $L_x,L_y,L_z$ of `LEAD_null_forms.md` are the unit speed translations along the three sides of the ideal triangle $(0,1,\infty)$, and forms with cancellation in both variables around $x$ are the range of $(E+s)^2-L_x^2$, $E$ = scaling.
2. *Is there a positive combination after averaging over the profile?* On triangles with angles bounded below the answer is complete (Theorem A): a form is a sum of forms with double cancellation at the three vertices if and only if two explicit functionals vanish on it, $\Phi_0(F)=\int F\,\mathrm{Area}^{s-3}dPdQdR$ and $\Phi_1(F)=\int F\log(\mathrm{Area})\mathrm{Area}^{s-3}dPdQdR$. Both vanish on the localized pieces of $K(y-x)\cdot K(z-x)$ for every odd kernel $K$. In sums over all scales only $\Phi_0$ counts. For good pairs such forms are then controlled by $R^s$ (Corollary A).
3. *Is there a genuine obstruction?* For the energy of triples: yes, for every $s\in(1,d)$ (Theorem B). No form that the square function controls at every vertex has a symmetrization $\ge cL^{-2s}$, although "square function bounded ⇒ Wolff energy condition" is true for non-integer $s$ (Jaye–Nazarov–Tolsa, by compactness), and although for $s<1$ this is how `constructor_A.md`, Section 4, proves it. The obstruction is the "fractional $s$-plane" $\Phi_0$. For every $s\in(1,d)$ there is a non-negative measure that looks like a fractional $s$-plane from one point (Lemma 5.1): there its square function is $0$ and its energy is infinite. A comparison at single triangles cannot see that it does not look like this from its other points.
   For odd kernels: $\Phi_0$, $\Phi_1$ do not obstruct, and by Theorem A nothing else obstructs in the interior of the space of shapes. What is not understood is its boundary: triangles that are nearly collinear.

---

## 1. Forms and null forms

A *form* is a function $F(x;y,z)$ of triples, symmetric in $y,z$, invariant under isometries; it is a function of $P=|x-y|^2$, $Q=|x-z|^2$, $R=|y-z|^2$ (with $F(P,Q,R)=F(Q,P,R)$). $\operatorname{Sym}F(x,y,z)=F(x;y,z)+F(y;z,x)+F(z;x,y)$, and $\iiint F\,d\nu^3=\frac13\iiint\operatorname{Sym}F\,d\nu^3$. $F$ is a *null form* if $\operatorname{Sym}F=0$.

**1.1.** *$N$ is a null form if and only if $N=H-\frac13\operatorname{Sym}H$ for some form $H$.* Indeed $\operatorname{Sym}(H-\frac13\operatorname{Sym}H)=\operatorname{Sym}H-\operatorname{Sym}H=0$ since $\operatorname{Sym}H$ is a symmetric function, and if $\operatorname{Sym}N=0$ take $H=N$. The two families of `LEAD_null_forms.md` ($N=L_x(R\lambda)$ and $N=L_x(L_y-L_z-2)\lambda$ with antisymmetric $\lambda$) are the null forms with extra structure (multipliers that vanish at $\tau=0$).

**1.2. The method.** Let $\mathcal D$ be a class of forms that are *controlled at one vertex*: $\iint F(x;y,z)d\nu(y)d\nu(z)\le C(\text{controlled quantity at }x)$ for all $\nu$. If $\operatorname{Sym}T\le\operatorname{Sym}F$ on all triangles (or $=$) for some $F\in\mathcal D$, then $\iiint T\,d\nu^3\le C\int(\dots)d\nu$. Adding null forms to $F$ does not change $\operatorname{Sym}F$; their use is to pass from $F$ to a form that is controlled at one vertex.

---

## 2. The space of triangles

**2.1. Vector fields.** On functions of $(P,Q,R)$ let $E=P\partial_P+Q\partial_Q+R\partial_R$,
$$L_x=P\partial_P-Q\partial_Q+(P-Q)\partial_R,\quad L_y=R\partial_R-P\partial_P+(R-P)\partial_Q,\quad L_z=Q\partial_Q-R\partial_R+(Q-R)\partial_P$$
($L_y,L_z$ are the cyclic images of $L_x$ under $x\to y\to z\to x$, i.e. $P\to R\to Q\to P$). With $p=|x-y|$, $q=|x-z|$ and the angle $\theta$ at $x$ fixed, $L_x=\partial/\partial t$, $t=\log(p/q)$ (at fixed $pq$). One checks directly
$$[L_x,L_y]=L_x+L_y,\ [L_y,L_z]=L_y+L_z,\ [L_z,L_x]=L_z+L_x,\quad[E,L_v]=0,\quad L_v(\mathrm{Area})=0,\ E(\mathrm{Area})=\mathrm{Area}, \tag{2.1}$$
$\operatorname{div}L_v=0$, $\operatorname{div}E=3$ with respect to $dPdQdR$ (`code_A2/check_sl2.py`).

**2.2. Shapes form the hyperbolic plane.** Move $x$ to $0$ and $y$ to $1$ by a similarity; $z$ goes to a point $w$ of the upper half plane $\mathbb H$ (triangles are considered up to reflections). So the labelled triangles are $\{(W,w):W\in\mathbb R,\ w\in\mathbb H\}$, $W=\log\mathrm{Area}$. By (2.1) $E=\partial_W$, and $L_x,L_y,L_z$ act on $w$ only. $L_x$ moves $|w|$ at fixed $\arg w$: its flow is $w\mapsto e^{-a}w$, the hyperbolic translation with unit speed along the geodesic $(0,\infty)$. In the same way $L_y$ and $L_z$ are the unit speed translations along $(1,\infty)$ and $(0,1)$: *the three generators are the translations along the sides of the ideal triangle $(0,1,\infty)$*; they span the Lie algebra $\mathfrak{sl}_2(\mathbb R)$ of the isometries of $\mathbb H$ and act transitively. The measure $\mathrm{Area}^{-3}dPdQdR$ is invariant under scaling and under the flows of $L_v$, hence
$$\mathrm{Area}^{-3}\,dPdQdR=c\,dW\,dA(w),\qquad dA=\text{hyperbolic area}. \tag{2.2}$$
Collinear triples are the points of $\partial\mathbb H$, and the points $0,1,\infty$ correspond to $z=x$, $z=y$, $y=x$ (relative to the third side).

**2.3. Forms with double cancellation.** Let $D_y=\partial_{\log p}$ (move $y$ radially about $x$) and $D_z=\partial_{\log q}$. In the coordinates $(P,Q,R)$: $D_y=2P\partial_P+(P-Q+R)\partial_R$, $D_z=2Q\partial_Q+(Q-P+R)\partial_R$, so $D_y+D_z=2E$, $D_y-D_z=2L_x$, and
$$\big((E+s)^2-L_x^2\big)G=(D_y+s)(D_z+s)G=(pq)^{-s}\,\partial_{\log p}\,\partial_{\log q}\big[(pq)^sG\big]. \tag{2.3}$$
We say that $((E+s)^2-L_x^2)G$ has *double cancellation at $x$*. If $g=(pq)^sG$ is smooth and of compact support in $(\log\frac pq,\theta)$, $\theta\in(0,\pi)$, and decays in $\log pq$, then at every $x$ the integral $\iint((E+s)^2-L_x^2)G\,d\nu(y)d\nu(z)$ is bounded by sums of squares of averages of $\nu$ around $x$ with cancellation: averages $\int t^{-s}\eta(\frac pt)Y(\omega_y)d\nu(y)$ with a spherical harmonic $Y$ and $\int_0^\infty\eta(\rho)\rho^{s-1}d\rho=0$ (proof in 4.1). Such averages vanish on $s$-dimensional planes (integer $s$).
A form $((E+s)^2-L_y^2)G$ has double cancellation at $y$; its triple integral is that of a relabelled form with double cancellation at its first vertex.

---

## 3. Theorem A: which forms are controlled, on triangles with angles bounded below

$$\Phi_0(F)=\int F\,\mathrm{Area}^{s-3}dPdQdR,\qquad\Phi_1(F)=\int F\,\log(\mathrm{Area})\,\mathrm{Area}^{s-3}dPdQdR.$$
With $x$ as vertex, $\mathrm{Area}^{s-3}dPdQdR=c\,(pq)^{s-1}\sin^{s-2}\theta\,dp\,dq\,d\theta$. For integer $s\geq 2$, $\Phi_0(F)=c\iint_{V\times V}F(0;y,z)d\mathcal H^s(y)d\mathcal H^s(z)$ for every $s$-dimensional plane $V\ni0$: triangles in an $s$-plane. For non-integer $s$ we call $\Phi_0$ the *fractional $s$-plane*.

> **Theorem A.** Let $s\in\mathbb R$ and let $F$ be a smooth function of non-degenerate triangles with compact support (all sides between positive constants, all angles bounded below on the support). The following are equivalent.
> (a) $\Phi_0(F)=\Phi_1(F)=0$.
> (b) $F=\sum_{v\in\{x,y,z\}}\big((E+s)^2-L_v^2\big)G_v$ with smooth $G_v$, whose supports have angles bounded below, and $|\partial^\alpha G_v|\le C_\alpha\mathrm{Area}^{-s}e^{-|\log\mathrm{Area}|/2}$ (derivatives in $\log p,\log q,\theta$).
>
> The $G_v$ in (a)⇒(b) are given by explicit formulas.

So on triangles with angles bounded below, *double cancellation and null forms reach exactly the forms that vanish on fractional planes and on their first derivative with respect to the dimension*. ($\Phi_1=\partial\Phi_0/\partial s$ for fixed $F$.)

*Proof.* Write $F=\mathrm{Area}^{-s}\tilde F$, $G_v=\mathrm{Area}^{-s}\tilde G_v$. By (2.1) $((E+s)^2-L_v^2)G_v=\mathrm{Area}^{-s}(E^2-L_v^2)\tilde G_v$, and by (2.2) $\Phi_0(F)=c\iint\tilde F\,dWdA$, $\Phi_1(F)=c\iint\tilde F\,W\,dWdA$.

(b)⇒(a). Integrate $(E^2-L_v^2)\tilde G_v=(\partial_W^2-L_v^2)\tilde G_v$ against $W^k$, $k=0,1$. The decay allows to integrate by parts in $W$: $\int\partial_W^2\tilde G_v\,W^kdW=0$. $L_v$ is a Killing field, so $\operatorname{div}L_v=0$ with respect to $dA$, and $\int_{\mathbb H}L_v(L_v\tilde G_v)dA=0$, since $L_v\tilde G_v$ has compact support in $w$.

(a)⇒(b). *Step 1: $\tilde F=E^2H_0+\sum_vL_vH_v$ with $H_0,H_v\in C_c^\infty(\mathbb R\times\mathbb H)$.* Let $\bar F(W)=\int_{\mathbb H}\tilde F(W,\cdot)dA$. By (a) $\int\bar FdW=\int W\bar FdW=0$, so $\bar F=h''$ with $h\in C_c^\infty(\mathbb R)$. Let $\chi\in C_c^\infty(\mathbb H)$, $\int\chi dA=1$. For every $W$ the function $\tilde F(W,\cdot)-h''(W)\chi$ has integral $0$ and support in a fixed compact set. On a connected surface such a function is $\operatorname{div}V$ with a smooth compactly supported vector field $V$, and $V$ can be chosen by a fixed linear operator, so it depends smoothly on $W$. Since $L_x,L_y,L_z$ span the tangent plane at every point, $V=\sum_vc_vL_v$ with smooth compactly supported $c_v$, and $\operatorname{div}V=\sum_vL_vc_v$. Put $H_0=h\chi$, $H_v=c_v$.

*Step 2: two identities.* In the algebra generated by $E$ and $L_x,L_y,L_z$ with the relations (2.1) (a product $AB$ means: first $B$, then $A$)
$$\begin{aligned}(E^2-\tfrac14)L_x=\ &(E^2-L_x^2)\big[\tfrac12L_z+\tfrac12L_y+\tfrac18L_z^2-\tfrac18L_y^2\big]\\&+(E^2-L_y^2)\big[1-\tfrac12L_z+\tfrac12L_x-\tfrac14E^2+\tfrac18L_z^2+\tfrac18L_x^2\big]\\&+(E^2-L_z^2)\big[-1-\tfrac12L_y+\tfrac12L_x+\tfrac14E^2-\tfrac18L_y^2-\tfrac18L_x^2\big],\end{aligned} \tag{3.1}$$
$$\begin{aligned}(E^2-\tfrac14)E^2=\ &(E^2-L_x^2)\big[L_z+\tfrac12L_z^2-\tfrac12L_yL_z-\tfrac14L_zE^2+\tfrac18L_z^3+\tfrac18L_y^2L_z\big]\\&+(E^2-L_y^2)\big[-L_z+\tfrac12L_z^2-\tfrac12L_xL_z+\tfrac14L_zE^2-\tfrac18L_z^3-\tfrac18L_x^2L_z\big]\\&+(E^2-L_z^2)\big[-\tfrac14+E^2+\tfrac12L_yL_z+\tfrac12L_xL_z+\tfrac18L_y^2L_z-\tfrac18L_x^2L_z\big].\end{aligned} \tag{3.2}$$
The identities for $(E^2-\frac14)L_y$ and $(E^2-\frac14)L_z$ follow from (3.1) by the cyclic substitution $x\to y\to z\to x$, which preserves (2.1). They are finite computations with normal forms in the enveloping algebra; they were found and checked in exact rational arithmetic (`code_A2/ideal_certificate.py`), and checked independently as identities of differential operators in $(P,Q,R)$ on random polynomials with rational coefficients (`code_A2/check_certificate_operators.py`).

*Step 3.* Let $\mathcal Kf(W,w)=-\int e^{-|W-W'|/2}f(W',w)dW'$. Then $(E^2-\frac14)\mathcal Kf=f$, and $\mathcal K$ commutes with $E$ and the $L_v$. By Step 1,
$$\tilde F=(E^2-\tfrac14)E^2\,\mathcal KH_0+\sum_v(E^2-\tfrac14)L_v\,\mathcal KH_v .$$
Insert (3.1), (3.2) and their cyclic images: $\tilde F=\sum_v(E^2-L_v^2)\tilde G_v$, where $\tilde G_v$ is a sum of polynomials of degree $\le3$ in $E,L_x,L_y,L_z$ applied to $\mathcal KH_0,\mathcal KH_x,\mathcal KH_y,\mathcal KH_z$. These functions are smooth, have compact support in $w$, and all their derivatives are $O(e^{-|W|/2})$. $\square$

---

## 4. Consequences: control by the Riesz transform for good pairs

*Good pairs* are those of `targets/riesz-square-function/constructor_A.md` (verified): for them the form $Q_{x,\delta}(\nu)$ with $\int Q_{x,\delta}(\nu)d\nu=2(s-1)\int|R^s_\delta\nu|^2d\nu+O(\Lambda^2\nu(\mathbb R^d))$ is a sum of squares, $Q_{x,\delta}(\nu)=\sum_{l,m}\int b_l(\tau)|A_{lm}(\tau)|^2d\tau$, with $b_l(\tau)\ge c_l\min(\tau^2,|\tau|^{-(d+1-s)})$ for $l\ne1$, $b_1(\tau)\ge c_1\min(1,|\tau|^{-(d+1-s)})$.
($1<s\le3$ or $d-3\le s<d$ or $d\le11$, and more; we exclude the exceptional $s_d$ of that file, where $b_0(\tau)\sim\tau^4$.) Here $A_{lm}(\tau)=\int_{p>\delta}p^{-s-i\tau}Y_{lm}(\omega_y)d\nu(y)$.

**4.1. Double cancellation at one vertex.** Let $\mathcal U_{l,i}(x)=\sup_\eta\big|\big(\int t_i^{-s}\eta(\tfrac p{t_i})Y_{lm}(\omega_y)d\nu(y)\big)_m\big|$, $t_i=2^{-i}$, the supremum over $\eta\in C_c^N((\frac1{16},16))$, $\|\eta\|_{C^N}\le1$, $\int_0^\infty\eta(\rho)\rho^{s-1}d\rho=0$. Let $G$ be as in Theorem A (b), at the scale $t_{i_0}$ (that is, $|\partial^\alpha[(pq)^sG]|\le C_\alpha\min(\frac t{t_{i_0}},\frac{t_{i_0}}t)$, $t=(pq)^{1/2}$). Then for every $x$ and every $A$
$$\Big|\iint\big((E+s)^2-L_x^2\big)G\,d\nu(y)d\nu(z)\Big|\le C_A\sum_{l\ge0}(1+l)^{-A}\sum_{i\in\mathbb Z}2^{-|i-i_0|}\,\mathcal U_{l,i}(x)^2 .$$
*Proof.* By (2.3) the form is $(pq)^{-s}\partial_u\partial_v g$, $g=(pq)^sG$, $u=\log p$, $v=\log q$. Decompose $g=\sum_ig_i$ smoothly according to $t\sim t_i$; $\|g_i\|_{C^N}\le C2^{-|i-i_0|}$. The angle $\theta$ stays in a compact subset of $(0,\pi)$ on the support, so $(\omega,\omega')\mapsto g_i(u,v,\arccos\omega\cdot\omega')$ is smooth on $S\times S$ and $g_i=\sum_lg_{i,l}(u,v)P_l(\cos\theta)$ with $\|g_{i,l}\|_{C^N}\le C_A2^{-|i-i_0|}(1+l)^{-A}$. Expand $g_{i,l}$ in products $a(u)b(v)$ (Fourier series) and use $P_l(\omega\cdot\omega')=D_l^{-1}\sum_mY_{lm}(\omega)Y_{lm}(\omega')$. The factors are $\int p^{-s}a'(\log p)Y_{lm}(\omega_y)d\nu(y)$, and $\int\rho^{-s}a'(\log\rho)\rho^{s-1}d\rho=\int a'=0$. $\square$

**4.2.** As in Lemma 6.1 of `constructor_A.md` (Plancherel for the image of $p^{-s}Y_{lm}(\omega_y)\mathbf 1_{p>\delta}d\nu$ under $\log p$, and Fourier series to handle the supremum), for good pairs
$$\sum_{i:\,t_i\ge16\delta}\int\mathcal U_{l,i}^2\,d\nu\le C(1+l)^{C}\Big(\int Q_{x,\delta}(\nu)d\nu+\Lambda^2\nu(\mathbb R^d)\Big),$$
because the constants $c_l$ decay only polynomially (4.3). For $t_i<16\delta$ we use $\mathcal U_{l,i}\le C(1+l)^{C}\Lambda$ and the geometric weights.

**4.3. Lemma.** *Let $1<s<d$. There are $L_0$ and $c>0$ such that $b_l(\tau)\ge c\,(1+l+|\tau|)^{-(d+3-s)}\tau^2$ for all $l\ge L_0$ and all real $\tau$.* (For $l<L_0$, $l\neq1$, use the bounds quoted above; so $b_l(\tau)\ge c(1+l)^{-C}\min(\tau^2,|\tau|^{-C})$ for all $l\ne1$.)
*Proof.* $b_l(\tau)=c(s,d)\,\tau\operatorname{Im}k_l(\tau)$ with $k_l(\tau)=\frac{\Gamma(\zeta+\frac s2)\Gamma(\bar\zeta-\frac12)}{\Gamma(\zeta+\frac{d+1}2)\Gamma(\bar\zeta+\frac{d-s}2)}$, $\zeta=\frac{l+i\tau}2$ (Theorem 2(b) of the file quoted), $\tau>0$. By Stirling's formula, uniformly in $\operatorname{Re}\zeta\ge1$, $\log\Gamma(\zeta+a)-\log\Gamma(\zeta+b)=(a-b)\log\zeta+\frac{(a-b)(a+b-1)}{2\zeta}+O(|\zeta|^{-2})$. With $\kappa=d+1-s$, both differences $a-b$ equal $-\frac\kappa2$, and
$$\log k_l=-\kappa\log|\zeta|-\frac\kappa8\Big(\frac{s+d-1}\zeta+\frac{d-s-3}{\bar\zeta}\Big)+\mathcal E,\qquad\operatorname{Im}\log k_l=\frac{\kappa(s+1)}{8}\,\frac{\tau}{|\zeta|^2}+\operatorname{Im}\mathcal E .$$
$\mathcal E=O(|\zeta|^{-2})$, and it is real for $\tau=0$ and analytic in $\tau$ for $|\tau|<\frac l2$; so $|\operatorname{Im}\mathcal E|\le C\tau|\zeta|^{-3}$ for $\tau\le\frac l4$, and $|\operatorname{Im}\mathcal E|\le C|\zeta|^{-2}\le C\tau|\zeta|^{-3}$ for $\tau\ge\frac l4$. So for $l\ge L_0$, $\operatorname{Im}\log k_l$ is between $\frac{c\tau}{|\zeta|^2}$ and $\frac C{|\zeta|}\le\frac\pi2$, and $\operatorname{Im}k_l\ge\frac2\pi|k_l|\operatorname{Im}\log k_l\ge c\tau|\zeta|^{-\kappa-2}$. $\square$ (Numerically $b_l(\tau)\tau^{-2}l^{d+3-s}\to2^{\kappa-1}\kappa(s+1)c(s,d)$ as $l\to\infty$, $\tau\to0$, in agreement: `code_A2/check_gegenbauer_bl.py`.)

> **Corollary A.** Let $(s,d)$ be good and not exceptional, $\nu$ finite with growth $\Lambda$, $\delta>0$. Let $F$ be as in Theorem A, with support at scales $\ge C\delta$.
> (i) If $\Phi_0(F)=\Phi_1(F)=0$, then $\big|\iiint F\,d\nu^3\big|\le C_F\big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\big)$.
> (ii) If only $\Phi_0(F)=0$, the same bound holds, with $C_F$ independent of $J$, for $\sum_{j\in J}\iiint F_{(j)}d\nu^3$, $F_{(j)}(x;y,z)=2^{2sj}F(2^jx;2^jy,2^jz)$, where $J$ is an interval of integers such that all $F_{(j)}$ have support at scales $\ge C\delta$.

*Proof.* (i) Theorem A, 4.1 (after relabelling, for the vertices $y$ and $z$), 4.2; $\int Q_{x,\delta}d\nu\le C\int|R^s_\delta\nu|^2d\nu+C\Lambda^2\nu(\mathbb R^d)$. All integrals converge absolutely: on triangles with angles bounded below and scale $\rho$ the integrand is $O(\rho^{-2s}\min(\rho/t_{i_0},t_{i_0}/\rho))$, and the triple measure is $\le C\Lambda^2\rho^{2s}\nu(\mathbb R^d)$. (ii) $\Phi_0(F_{(j)})=\Phi_0(F)$ and $\Phi_1(F_{(j)})=\Phi_1(F)-2j\log2\,\Phi_0(F)$. Fix $B$ as in Theorem A with $\Phi_0(B)=1$, and let $F'=F+\frac{\Phi_1(F)}{2\log2}(B_{(1)}-B)$. Then $\Phi_0(F')=\Phi_1(F')=0$, and
$\sum_{j\in J}F_{(j)}=\sum_{j\in J}F'_{(j)}-\frac{\Phi_1(F)}{2\log2}\big(B_{(j_2+1)}-B_{(j_1)}\big)$, $J=[j_1,j_2]$. The last terms contribute at most $C\Lambda^2\nu(\mathbb R^d)$. For the first sum use 4.1 for every $j$ and $\sum_j2^{-|i-j|}\le3$. $\square$

*Remark.* (ii) shows why $\Phi_1$ disappears: in a complete sum over scales the part of $F$ that $\Phi_1$ sees telescopes. With coefficients $\epsilon_j=\pm1$ in front of $F_{(j)}$ the argument still controls $\sum_j\epsilon_j\iiint F'_{(j)}d\nu^3$, but the telescoping of the terms $B_{(j+1)}-B_{(j)}$ is lost.

---

## 5. Theorem B: symmetrization cannot reach the energy for any $s\in(1,d)$

**5.1. Homogeneous forms.** Let $F(x;y,z)=(pq)^{-s}f(\log\frac pq,\cos\theta)$, $f(t,c)=f(-t,c)$, with $\int_{\mathbb R}\int_{-1}^1|f(t,c)|(1-c^2)^{\frac{s-3}2}dc\,dt<\infty$, and
$$\varphi_0(F)=\int_{\mathbb R}\int_{-1}^1f(t,c)(1-c^2)^{\frac{s-3}2}dc\,dt .$$
Let $\mathcal D^+$ be the class of these $F$ for which there is $C$ with
$$\iint F(x;y,z)\,d\nu(y)d\nu(z)\le C\big(S_\nu(x)^2+\Lambda(\nu)^2\big),\qquad\Lambda(\nu)=\sup_{y\in\mathbb R^d,\,r>0}r^{-s}\nu(B(y,r)), \tag{5.1}$$
for all $x$ and all finite $\nu\ge0$ with growth and with support in $\mathbb R^d\setminus\{x\}$: *the forms that the square function controls at every vertex.* If $f=\sum_lf_l(t)P_l(c)$ converges absolutely in $L^1(dt;C[-1,1])$, then $\iint F\,d\nu d\nu=\sum_l\frac1{2\pi D_l}\int\hat f_l(\tau)\sum_m|A_{lm}(\tau)|^2d\tau$, and the forms with $\hat f_l\le0$ for $l\ne1$, $\hat f_1\le C|m|^2$ ($m$ from Lemma 3.1 of `constructor_A.md`) are in $\mathcal D^+$; $\mathcal D^+$ is larger, since (5.1) is required only for $\nu\ge0$.

> **Lemma 5.1 (fractional planes seen from one point).** Let $1<s<d$. There is a measure $\nu_s\ge0$ on $\mathbb R^d$, homogeneous of degree $s$, with $\nu_s(-A)=\nu_s(A)$, $\nu_s(B(0,1))<\infty$, such that the image of $\nu_s\otimes\nu_s$ under $(y,z)\mapsto(P,Q,M)=(|y|^2,|z|^2,y\cdot z)$ has the density $c\,(PQ-M^2)^{\frac{s-3}2}$ on $\{PQ>M^2\}$.

> *Regularization:* there are symmetric homogeneous measures $\nu_s^\epsilon\ge0$ of degree $s$ with $\Lambda(\nu_s^\epsilon)<\infty$ whose densities of $(P,Q,M)$ are $\le C(PQ-M^2)^{\frac{s-3}2}$ with $C$ independent of $\epsilon$, and converge to $c(PQ-M^2)^{\frac{s-3}2}$ a.e. as $\epsilon\to0$.

(For integer $s\ge2$ take Lebesgue measure on an $s$-plane, $\nu_s^\epsilon=\nu_s$. $PQ-M^2=4\,\mathrm{Area}(0,y,z)^2$: from the point $0$, $\nu_s$ looks like a fractional $s$-plane. For non-integer $s$, $\nu_s$ itself has no growth of order $s$ at other points; this is why the regularization is needed.)

*Proof.* *Step 1: $1<s<2$, in $\mathbb R^2$.* Let $a_{2k}$ be the Fourier coefficients of $|\sin\delta|^{s-2}$ on the circle (the odd ones vanish). With $\beta=s-2\in(-1,0)$, $\frac{a_{2k}}{a_{2k-2}}=\frac{k-1-\beta/2}{k+\beta/2}=1-\frac{s-1}{k+\beta/2}$ for $k\ge1$; so $a_{2k}>0$, and the ratios increase to $1$. Let $c_k=(a_{2k}/a_0)^{1/2}$. Then $c_{k+1}/c_k$ increases, so $(c_k)_{k\ge0}$ is log-convex, hence convex, decreasing, and it tends to $0$ since $\sum_k\frac{s-1}{k+\beta/2}=\infty$.
For such sequences $\sum_{k\in\mathbb Z}c_{|k|}e^{2ik\phi}$ is the Fourier series of a function $\sigma_0\ge0$ in $L^1$ (a sum of Fejér kernels with coefficients $\ge0$). Its autocorrelation $\int\sigma_0(\phi+\delta)\sigma_0(\phi)d\phi$ has the coefficients $c_k^2$, so it is $c|\sin\delta|^{s-2}$. Let $\nu_s=\rho^{s-1}d\rho\,\sigma_0(\phi)d\phi$ in polar coordinates of $\mathbb R^2$. The image of $\nu_s\otimes\nu_s$ under $(\rho,\rho',\delta)$ has the density $c(\rho\rho')^{s-1}|\sin\delta|^{s-2}$, and with $P=\rho^2$, $Q=\rho'^2$, $M=\rho\rho'\cos\delta$ this is $c(PQ-M^2)^{\frac{s-3}2}dPdQdM$. $\sigma_0$ is invariant under $\phi\mapsto\phi+\pi$.
For $\nu_s^\epsilon$ replace $\sigma_0$ by $\sigma_0*\eta_\epsilon$, $\eta_\epsilon$ a standard even mollifier; the autocorrelation becomes $|\sin\delta|^{s-2}*\eta_\epsilon*\eta_\epsilon\le C|\sin\delta|^{s-2}$. The density of $\nu_s^\epsilon$ with respect to Lebesgue measure is $\rho^{s-2}(\sigma_0*\eta_\epsilon)(\phi)\le C_\epsilon\rho^{s-2}$, so $\nu_s^\epsilon(B(y,r))\le C_\epsilon r^2|y|^{s-2}\le C_\epsilon r^s$ if $r\le\frac12|y|$, and $\le\nu_s^\epsilon(B(0,3r))\le C_\epsilon r^s$ otherwise.
*Step 2: if $\nu'$ on $\mathbb R^n$ has the density $c(P'Q'-M'^2)^{\frac{s'-3}2}$, $s'>1$, then $dx_1\otimes\nu'$ on $\mathbb R^{n+1}$ has the density $c'(PQ-M^2)^{\frac{s'+1-3}2}$.* For $y=(a,u)$, $z=(b,v)$: $P=a^2+P'$, $Q=b^2+Q'$, $M=ab+M'$ and $(P-a^2)(Q-b^2)-(M-ab)^2=D-(Qa^2-2Mab+Pb^2)$, $D=PQ-M^2$. The quadratic form has determinant $D$; so for fixed $(P,Q,M)$
$$\iint\big(D-Qa^2+2Mab-Pb^2\big)_+^{\frac{s'-3}2}da\,db=D^{-1/2}\int_{|w|^2<D}(D-|w|^2)^{\frac{s'-3}2}dw=\frac{2\pi}{s'-1}D^{\frac{s'-2}2}.$$
*Step 3.* For integer $s$ take an $s$-plane. For $s\in(k,k+1)$, $1\le k\le d-1$, apply Step 2 $k-1$ times to the measures of Step 1 for $s-k+1\in(1,2)$; the results live on $\mathbb R^{k+1}\subset\mathbb R^d$. Step 2 is linear and monotone in the density of $\nu'$, so the bound and the convergence for $\nu_s^\epsilon$ are preserved, and $\Lambda(dx_1\otimes\nu')\le C\Lambda(\nu')$. $\square$

**Lemma 5.2.** *(a) $\varphi_0(F)\le0$ for every $F\in\mathcal D^+$. (b) $\varphi_0(F\circ\sigma)=\varphi_0(F)$ for every relabelling $\sigma$ of the vertices; so $\varphi_0(\operatorname{Sym}F)=3\varphi_0(F)$. (c) If $T\ge0$ is a symmetric function of triangles, homogeneous of degree $-2s$ in the distances and not a.e. $0$, then $\varphi_0(T)>0$.*
*Proof.* (a) Apply (5.1) at $x=0$ to $\nu=\nu_s^\epsilon$ restricted to $\{\delta<|y|<R\}$; $\Lambda(\nu)\le\Lambda(\nu_s^\epsilon)$. Since $\nu$ is invariant under $y\mapsto-y$ and the restriction is radial, $R_t\nu(0)=0$ for all $t$, so $S_\nu(0)=0$. $\nu_s^\epsilon$ is homogeneous; so the density of $(\rho,\rho',\cos\angle(y,z))$, $\rho=|y|$, $\rho'=|z|$, is $(\rho\rho')^{s-1}h_\epsilon(\log\frac\rho{\rho'},c)$ with $0\le h_\epsilon\le C(1-c^2)^{\frac{s-3}2}$ and $h_\epsilon\to c_0(1-c^2)^{\frac{s-3}2}$ a.e., $c_0>0$. Hence
$$\iint F\,d\nu d\nu=\int_{\mathbb R}\int_{-1}^1f(t,c)h_\epsilon(t,c)\big(\log\tfrac R\delta-|t|\big)_+dc\,dt\le C\Lambda(\nu_s^\epsilon)^2 .$$
Divide by $\log\frac R\delta$ and let $\frac R\delta\to\infty$, then $\epsilon\to0$ (dominated convergence, twice): $\varphi_0(F)\le0$. (b) For $\chi\in C_c(\mathbb R)$, with $t=\log\frac pq$, $\varsigma=\log(pq)$,
$\int F\,\chi(\log\mathrm{Area})\,\mathrm{Area}^{s-3}dPdQdR=c\iiint f(t,\cos\theta)\chi(\varsigma+\log\tfrac{\sin\theta}2)\sin^{s-2}\theta\,dt\,d\varsigma\,d\theta=c\,\varphi_0(F)\int\chi$,
and the left side does not change if the vertices are relabelled. (c) $T=(pq)^{-s}\tau(t,\cos\theta)$, $\tau\ge0$, and the weight is positive. $\square$

> **Theorem B.** Let $1<s<d$. Let $T\ge0$ be a symmetric function of triangles, homogeneous of degree $-2s$ in the distances and not a.e. $0$; for instance $T=L^{-2s}$, $L$ the longest side. There is no $F\in\mathcal D^+$ with $\operatorname{Sym}F\ge T$ a.e. In particular, no form $F$ that the square function controls at every vertex and no null form $N$ satisfy $\operatorname{Sym}(F+N)\ge c\,L^{-2s}$, $c>0$.

*Proof.* Otherwise $0<\varphi_0(T)\le\varphi_0(\operatorname{Sym}F)=3\varphi_0(F)\le0$. $\square$

**5.3. Discussion.** (a) $\iiint_{p,q,r>\delta}L^{-2s}d\nu^3$ is comparable to the truncated Wolff energy. For $s<1$ the opposite of Theorem B holds: `constructor_A.md`, Lemma 4.2, gives a form controlled at every vertex with $\operatorname{Sym}F\ge cL^{-2s}$. For $s\le1$ the density $(PQ-M^2)^{\frac{s-3}2}$ is not integrable near collinear triples, so there are no fractional $s$-planes. For $s=1$ the energy is infinite for a line.
(b) For integer $s$, Theorem B is plain: $\mathcal H^s$ on an $s$-plane has square function $0$ and infinite Wolff energy. For non-integer $s$ the implication "square function bounded ⇒ Wolff energy condition" is *true* [JNT18, Theorem 1.1]; Theorem B says that it cannot be proved by comparing symmetrized forms triangle by triangle, however the forms are chosen. The reason is visible: $\nu_s$ is a non-negative measure that looks like an $s$-plane from the point $0$ (it has square function $0$ there and infinite energy at $0$), and nothing in a comparison at single triangles sees that it does not look like this from other points. (In accordance with [JNT18], a measure cannot look like a fractional $s$-plane from most of its points at most scales.)
(c) *Odd kernels are not obstructed.* If $K$ is odd, the rotation average of $K(y-x)\cdot K(z-x)$, and of every piece of it that is localized in $p$ and $q$, contains only odd $P_l$; so $\Phi_0=\Phi_1=0$ on these pieces. Theorem B does not obstruct (iii)⇒(i); it only says that a proof cannot pass through the energy.
(d) *Certificates.* Let $F=\sum_l(pq)^{-s}f_l(t)P_l(\cos\theta)$ (absolutely convergent as in 5.1) be a form with $\hat f_l\le0$ for $l\ne1$ whose vertex sum is that of a form with $\varphi_0=0$, for instance of the Riesz form. Then $\sum_{l\text{ even}}\hat f_l(0)\gamma_l=\varphi_0(F)=0$, where $\gamma_l=\int_{-1}^1P_l(c)(1-c^2)^{\frac{s-3}2}dc$. For even $l$, $\gamma_l>0$: write $(1-c^2)^{\frac{s-3}2}=(1-c^2)^{\frac{d-3}2}\sum_j\frac{(\frac{d-s}2)_j}{j!}c^{2j}$; the coefficients $\int c^{2j}P_l(c)(1-c^2)^{\frac{d-3}2}dc$ are $\ge0$ (Schoenberg: $(\omega\cdot\omega')^{2j}$ is positive definite), and $>0$ for $2j\ge l$ (the expansion of $c^{2j}$ in the $P_l$ has positive coefficients). So $\hat f_l(0)=0$ for all even $l$. This is the condition at $\tau=0$ of `LEAD_null_forms.md`, Section 2; the Riesz form satisfies it.
(e) *Non-homogeneous forms* controlled at every vertex: average over dilations and rotations; the bound $\Lambda_x^2$ is lost against the number of scales, and the limit is homogeneous and in $\mathcal D^+$. (Sketch.)

> **Proposition C.** Let $s\ge2$ be an integer. If $T\ge0$ is a symmetric function of triangles that vanishes on almost all triangles contained in $s$-dimensional planes, then $T=0$ almost everywhere.

*Proof.* Every triangle lies in an $s$-plane, and the triangles in random $s$-planes have the density $c\,\mathrm{Area}^{s-3}dPdQdR>0$. $\square$ So for integer $s\ge2$ there is no analogue of the Menger curvature, i.e. no non-negative triple density that detects planes (Farag, Publ. Mat. 43 (1999), had shown that the symmetrized Riesz kernels are not non-negative). For $s=1$ the triangles in lines are degenerate, and the curvature exists.

---

## 6. What remains: linear terms, and nearly collinear triangles

**6.1. Linear terms with dilation invariant profiles.** In `NOTE.md`, Section 2, the missing step was the control of products (average without cancellation at a coarse scale) × (average with cancellation at a fine scale), summed over the scales. If the profiles at all scales are dilates of each other, this is automatic:

> **Lemma D.** Let $a,c\in C_c^\infty((0,\infty))$ be real, $\int_0^\infty c(\rho)\rho^{s-1}d\rho=0$, $l\ge0$, $m\ge0$. For a finite measure $\nu$ with compact support in $\mathbb R^d\setminus\{x\}$ let $V^a_t(x)=\int t^{-s}a(\tfrac pt)Y_l(\omega_y)d\nu(y)\in\mathbb R^{D_l}$ and $A_l(\tau)=\int p^{-s-i\tau}Y_l(\omega_y)d\nu(y)$. Then
> $$\int_0^\infty\big\langle V^a_t(x),V^c_{2^{-m}t}(x)\big\rangle\frac{dt}t=\frac1{2\pi}\int w(\tau)|A_l(\tau)|^2d\tau,\qquad|w(\tau)|\le C(1+m)\min(\tau^2,|\tau|^{-N}) .$$

*Proof.* Let $\check a(\tau)=\int_0^\infty a(\rho)\rho^{s-1+i\tau}d\rho$, similarly $\check c$. By Mellin inversion $V^a_t=\frac1{2\pi}\int\check a(\tau)t^{i\tau}A_l(\tau)d\tau$ and $V^c_{2^{-m}t}=\frac1{2\pi}\int\check c(\tau)2^{-im\tau}t^{i\tau}A_l(\tau)d\tau$; by Plancherel in $\log t$, and since $|A_l(-\tau)|=|A_l(\tau)|$, $\check a(-\tau)=\overline{\check a(\tau)}$, the left side is $\frac1{2\pi}\int\operatorname{Re}\big[\check a(\tau)\overline{\check c(\tau)}2^{im\tau}\big]|A_l(\tau)|^2d\tau$. Near $\tau=0$: $\check a(0)\in\mathbb R$, $\check c(0)=0$ and $\check c'(0)=i\int c(\rho)\log\rho\,\rho^{s-1}d\rho\in i\mathbb R$. So the bracket is $\check a(0)\overline{\check c'(0)}\tau+O((1+m)\tau^2+m^2|\tau|^3)$, and its first term is imaginary. For $|\tau|\le\frac1{1+m}$ this gives the bound; for $|\tau|\ge\frac1{1+m}$ use $|\check a\check c|\le C|\tau|(1+|\tau|)^{-N-1}\le C(1+m)\tau^2(1+|\tau|)^{-N}$. $\square$

So, for good pairs, such products are controlled at every vertex by $\sum_i\mathcal U_{l,i}(x)^2$, with a constant that grows only linearly in the distance $m$ of the scales. A single product, or a sum with arbitrary coefficients, is not controlled in this way. Two averages *without* cancellation, of the same degree $l\ne1$, are not controlled at a vertex either: their multiplier is $\check a(0)\check b(0)\ne0$ at $\tau=0$. They are controlled in the sum over the three vertices if $\Phi_0$ vanishes on them, as far as angles are bounded below (Corollary A(ii)).

**6.2. A reduction (sketch, not a proof).** Let $(s,d)$ be good and not exceptional, $K(u)=|u|^{-s-i\sigma}Y_n(u/|u|)$, $n$ odd; for $n=1$, $\sigma=0$ this is the Riesz kernel. Write $K=\int_0^\infty K_t\frac{dt}t$ with pieces that are analytic and concentrated (Gaussian in $\log|u|$) at the scale $t$, all dilates of each other.
1. *Two scales* $t$ and $2^{-m}t$, $m\ge m_0$. The kernel at the fine scale is odd; antisymmetrize in $x\leftrightarrow z$ and expand $K_t(y-x)-K_t(y-z)$ in powers of $z-x$. The $k$-th term ($k\ge1$) is a product $\langle V^{(k)}_t(x),M^{(k)}_{2^{-m}t}(x)\rangle$ of averages of even or odd degree at $x$, with a factor $(C2^{-m})^k$. Write $M^{(k)}_{2^{-m}t}=M^{(k)}_t+(\text{averages with cancellation at intermediate scales})$ and use Lemma D for the differences. What remains is $\langle V^{(k)}_t,M^{(k)}_t\rangle$, at one scale.
2. All terms that were discarded have $\Phi_0=0$, and so have the original pieces (odd degree). So what remains is $\int F_t\frac{dt}t$ with one smooth form $F_t$ at the scale $t$, $F_t(x;y,z)=t^{-2s}f(\frac pt,\frac qt,\theta)$, and $\Phi_0(F_t)=0$.
3. The part of $F_t$ on triangles with angles bounded below, corrected by a multiple of a fixed bump so that $\Phi_0=0$, is controlled by Corollary A(ii).
4. Triangles with $y$ close to $z$, $|y-z|\sim2^{-i}t$, $i\ge i_0$: expand at the vertex $y$ in powers of $z-y$. The terms are $2^{-i(k+s)}\langle V'^{(k)}_t(y),M'^{(k)}_{2^{-i}t}(y)\rangle$, $k\ge0$. By Lemma D they reduce to forms at one scale with coefficients $O(2^{-i_0s})$, i.e. to the same problem with a small factor, and are absorbed for large $i_0$ (all quantities are finite for a finite measure and truncated scales).
5. **What remains: nearly collinear triangles** at one scale, no two of the points close to each other.

> **Problem (nearly collinear triangles).** Let $1<s<d$, $(s,d)$ good. Let $F$ be a smooth form at the scale $1$, supported on triangles with all sides between two constants and with all angles outside $[\epsilon,\pi-\epsilon]$ — so nearly collinear — and $\Phi_0(F)=0$. Is
> $\big|\sum_{j\in J}\iiint F_{(j)}d\nu^3\big|\le C_F\big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\big)$ for all $\nu$ and all intervals $J$?

A positive answer, with a constant that is polynomial in the norms of $F$, would give, by the steps above, direct proofs of ($R^s_\mu$ bounded)⇒(all kernels $|u|^{-s-i\sigma}Y_n(\frac u{|u|})$, $n$ odd, bounded), and of (iii)⇒($R^s_\mu$ bounded) (as in `constructor_A.md`, Section 10, with the additional factor $1-h(\varepsilon\log\frac pq)$, which is again dilation invariant), for all good pairs. For $s=1$ the corresponding statement is the content of Sections 7 and 8 of `constructor_A.md`: the curvature controls the deviation from collinear triples, and the null form on the line controls the forms on collinear triples.
For $s>1$ the triple measure of nearly collinear triangles at one scale is $O(\epsilon^{s-1})$ by growth, but such a bound cannot be summed over the scales; and Theorem A does not apply near the boundary of the hyperbolic plane, where the vector fields $L_v$ are large and its explicit formulas lose powers of $1/\sin\theta$.

---

## 7. Literature

Three web searches (03:05–03:06 PT), after Sections 1–6 were written; read: abstracts and the quoted passages only.

* **Positivity after symmetrization.** For $0<\alpha<1$ the symmetrized Riesz kernel is comparable to $L^{-2\alpha}$; for $\alpha>1$ it changes sign (L. Prat, IMRN 2004, no. 19, 937–981, Lemma 4.2 and the text around it; Mateu–Prat–Verdera, J. Reine Angew. Math. 578 (2005)). For integer $m\ge2$ no non-negative expression can be derived from the Riesz kernels in Melnikov's way (H. M. Farag, Publ. Mat. 43 (1999), 251–260). The absence of a curvature for $s>1$ is often quoted as the main difficulty.
  Theorem B says more and something different: *no* form that the square function controls at every vertex (for non-negative measures; null forms included) has a symmetrization bounded below by the triple energy, for any $s\in(1,d)$, integer or not. It was not found; nor were the measures of Lemma 5.1.
* **The space of triangles.** That triangles of fixed area form the hyperbolic plane with the action of $SL_2(\mathbb R)$ is known (Y. Saglam, Expo. Math. 40 (2022), 249–253). The functional $\mathrm{Area}^{s-d}$, "fractional $s$-planes", and its vanishing on null forms with non-negative even degrees are in `LEAD_null_forms.md`. Theorem A (the two functionals are the only obstructions for angles bounded below, with explicit identities) and the role of $\Phi_1$ were not found.
* **$s\in(1,d-1)\setminus\mathbb Z$.** The implication "$R^s_\mu$ bounded ⇒ Wolff energy condition" is stated as open in Jaye–Nazarov–Reguera–Tolsa (arXiv:1602.02821); `targets/riesz-square-function/` proves it for good pairs, by compactness.

Verdicts: Theorem A, Corollary A, Theorem B, Lemma D: NEW AS FAR AS WE CAN TELL. Proposition C: simple; related to Farag's theorem.

---

## 8. Code and times

`code_A2/` (one thread, seconds to a minute; numerical or exact checks): `check_sl2.py` (relations (2.1), (2.3)); `ideal_certificate.py` (the identities (3.1), (3.2), exact rational arithmetic); `check_certificate_operators.py` (the same identities as differential operators in $(P,Q,R)$, on random polynomials, exact); `check_ideal.py` (dimension count modulo a prime); `check_gegenbauer_bl.py` ($\gamma_l$ in 5.3(d); the limit in Lemma 4.3); `check_sigma0_circle.py` (positivity of $\sigma_0$ in Lemma 5.1).

**Times (PT, 22 December 2026).** 01:45–02:05 plan (`SKETCH_A2.md`); 02:20–02:47 identities found and checked; 02:57 numerical checks; Sections 0–7 written 02:59–03:07.
