Curated by Paata Ivanisvili

# N058 for s > 1: null forms, fractional planes, and what a direct proof has to do (target `square-function-sio-direct`, constructor A, part 2)

Continues `constructor_A.md` (0<s≤1; audited and blindly reconstructed; the audited text has md5 fb9292ea41215b405debbfa1c20e5274, errata were added at its end). Notation as there; $d\ge2$, $1<s<d$ unless stated otherwise. Times: Section 10.

**Status.** For *good pairs* $(s,d)$ with $s>1$ (those of `targets/riesz-square-function/`, verified: e.g. $1<s\le3$ and any $d$, all $s$ for $d\le11$, $d-3\le s<d$), PROVED here (new, not yet audited): direct proofs of
* (iii)⇒($R^s_\mu$ bounded), and
* ($R^s_\mu$ bounded)⇒(all odd kernels of *homogeneous type* bounded): $K(u)=\sum_{n\text{ odd},m}\int\psi_{nm\sigma}(|u|)|u|^{-s-i\sigma}Y_{nm}(\frac u{|u|})d\sigma$ with $\psi_{nm\sigma}$ of bounded variation, summable with polynomial weights in $n,\sigma$; this contains all homogeneous odd kernels, and the Mattila–Preiss kernels $\frac u{|u|^{s+1}}\psi(|u|)$ with $\psi$ of bounded variation or $\psi(r)=r^{-i\sigma}$ (Theorem G, Corollary H).

Not covered: odd kernels whose radial behaviour is not of this type (general $\psi$ in (ii) and general kernels in (i): oscillation in $\log|u|$ with unbounded variation that is not a superposition of powers), and pairs that are not good. So for $s>1$ the source's question is answered for the Riesz transform and for homogeneous kernels, not in full generality.
Also proved, for all $s>1$: the structure of the "null form method" (Theorems A and A′), an obstruction showing that the Wolff energy cannot be reached by symmetrization (Theorem B), and Lemma D.

## 0. Answers to the three questions

1. *Which forms are null forms?* All forms $N=H-\frac13\operatorname{Sym}H$ (Section 1). The useful question is which symmetric functions of triangles are vertex sums of forms controlled at one vertex. Section 2: the shapes of triangles form the hyperbolic plane, the generators $L_x,L_y,L_z$ of `LEAD_null_forms.md` are the unit speed translations along the three sides of the ideal triangle $(0,1,\infty)$, and forms with cancellation in both variables around $x$ are the range of $(E+s)^2-L_x^2$, $E$ = scaling.
2. *Is there a positive combination after averaging over the profile?* For forms at one scale, yes, exactly when one functional vanishes. Theorem A (angles bounded below) and Theorem A′ (all triangles, including nearly collinear ones and two close points; needs $s>1$): a smooth form at one scale is a sum of forms with cancellation in both variables around $x$, $y$ and $z$ if and only if $\Phi_0(F)=\int F\,\mathrm{Area}^{s-3}dPdQdR$ and $\Phi_1(F)=\int F\log(\mathrm{Area})\mathrm{Area}^{s-3}dPdQdR$ vanish; in sums over all scales only $\Phi_0$ counts. For good pairs such forms are controlled by $\int|R^s\nu|^2$ (Corollaries A, A′). Near collinear triples nothing obstructs if $s>1$ (Section 7.3, Step 1); for $s=1$ the triangles of a line obstruct, which is why `constructor_A.md` needs the curvature. Two scales are reduced to one scale by Taylor's formula and Lemma D; this gives Theorem G.
3. *Is there a genuine obstruction?* For the energy of triples: yes, for every $s\in(1,d)$ (Theorem B). No form that the square function controls at every vertex has a symmetrization $\ge cL^{-2s}$, although "square function bounded ⇒ Wolff energy condition" is true for non-integer $s$ (Jaye–Nazarov–Tolsa, by compactness), and although for $s<1$ this is how `constructor_A.md`, Section 4, proves it. The obstruction is the "fractional $s$-plane" $\Phi_0$; for every $s\in(1,d)$ there is a non-negative measure that looks like a fractional $s$-plane from one point (Lemma 5.1).
   For odd kernels $\Phi_0$ and $\Phi_1$ vanish, and there is no obstruction for kernels of homogeneous type (Theorem G). For general radial dependence the method meets linear terms with scale dependent profiles, which do not telescope (8.8); whether this is a genuine obstruction is open.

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

## 6. Linear terms with dilation invariant profiles (Lemma D)

In `NOTE.md`, Section 2, the missing step was the control of products (average without cancellation at a coarse scale) × (average with cancellation at a finer scale), summed over the scales. If the profiles at all scales are dilates of each other, this is automatic.

> **Lemma D.** Let $a,c\in C_c^\infty((0,\infty))$ be complex valued, $\int_0^\infty c(\rho)\rho^{s-1}d\rho=0$, $l\ge0$, $\mu\ge0$. For a finite measure $\nu\ge0$ with compact support in $\mathbb R^d\setminus\{x\}$ let $V^a_t(x)=\big(\int t^{-s}a(\tfrac pt)Y_{lm}(\omega_y)d\nu(y)\big)_m$, $A_l(\tau)=\big(\int p^{-s-i\tau}Y_{lm}(\omega_y)d\nu(y)\big)_m$. Then
> $$\int_0^\infty\big\langle V^a_t(x),\overline{V^c_{e^{-\mu}t}(x)}\big\rangle\frac{dt}t=\frac1{2\pi}\int_{\mathbb R}\beta(\tau)|A_l(\tau)|^2d\tau,\qquad|\beta(\tau)+\beta(-\tau)|\le C(1+\mu)\min(\tau^2,|\tau|^{-N}),$$
> with $C$ depending on $N$ and on $C^{N+2}$ norms of $a,c$; so the left side equals $\frac1{4\pi}\int(\beta(\tau)+\beta(-\tau))|A_l(\tau)|^2d\tau$.

*Proof.* Let $\check a(\tau)=\int_0^\infty a(\rho)\rho^{s-1+i\tau}d\rho$, similarly $\check c$. By Mellin inversion $V^a_t=\frac1{2\pi}\int\check a(\tau)t^{i\tau}A_l(\tau)d\tau$, and by Plancherel in $\log t$ the left side is $\frac1{2\pi}\int\beta|A_l|^2$ with $\beta(\tau)=\check a(\tau)\overline{\check c(\tau)}e^{i\tau\mu}$. Since $\nu$ is real and $Y_{lm}$ are real, $|A_l(-\tau)|=|A_l(\tau)|$, so only the even part of $\beta$ counts. $\beta(0)=0$ because $\check c(0)=0$, so $\beta(\tau)+\beta(-\tau)=O(\sup_{|\tau'|\le|\tau|}|\beta''(\tau')|\,\tau^2)$, and $|\beta''(\tau')|\le C(1+\mu+\mu^2|\tau'|)$ since $\check a\bar{\check c}=O(|\tau'|)$. For $|\tau|\le\frac1{1+\mu}$ this gives $C(1+\mu)\tau^2$; for $|\tau|\ge\frac1{1+\mu}$ use $|\check a\check c|\le C|\tau|(1+|\tau|)^{-N-1}\le C(1+\mu)\tau^2(1+|\tau|)^{-N}$. $\square$

So, for good pairs, such products are controlled at every vertex by the square function of degree $l$ with cancellation, with a constant that grows linearly in the distance $\mu$ of the scales. A sum over the scales with arbitrary coefficients is not controlled in this way, and neither is a product of two averages *without* cancellation (multiplier $\check a(0)\bar{\check b}(0)\ne0$ at $\tau=0$). The latter are handled in the sum over the three vertices, if $\Phi_0$ vanishes on them: Corollary A for angles bounded below, Corollary A′ below in general.

---

## 7. Theorem A′: up to the boundary of the space of shapes, $s>1$

**7.1. Classes.** Let $0<a<b$. $\mathcal S(a,b)$ is the class of forms $F(x;y,z)=f(|x-y|,|x-z|,\cos\theta_x)$ with $f\in C^\infty$, supported in $(a,b)^2\times[-1,1]$: *smooth forms at one scale*, including nearly collinear triples and triples with $y$ close to $z$. Forms of this class with $y$ or $z$ as distinguished vertex are obtained by relabelling. For a vertex $v$ and a function $G$ of triangles let $g_v=(\ell_1\ell_2)^sG$, $\ell_1,\ell_2$ the two sides at $v$, as a function of $(u,u',c)=(\log\ell_1,\log\ell_2,\cos(\text{angle at }v))$. $\mathcal G_v$ is the class of $G$ with $g_v\in C^\infty(\mathbb R^2\times[-1,1])$ and $|\partial^\alpha g_v|\le C_\alpha e^{-\kappa(|u|+|u'|)}$ for some $\kappa>0$ (at the scale $1$; at the scale $t$ replace $u,u'$ by $u-\log t,u'-\log t$).

**7.2. Lemma (one vertex).** *If $G\in\mathcal G_x$, then for every $x$ and $A$:* $\big|\iint((E+s)^2-L_x^2)G\,d\nu(y)d\nu(z)\big|\le C_A\sum_l(1+l)^{-A}\sum_{i,i'}e^{-\kappa'(|i|+|i'|)}\,\mathcal U_{l,i}(x)\,\mathcal U_{l,i'}(x)$, $\kappa'>0$, *with $C_A$ depending on finitely many of the constants $C_\alpha$.* Proof as in 4.1: by (2.3) the form is $(pq)^{-s}\partial_u\partial_{u'}g_x$; decompose $g_x$ dyadically in $u$ and $u'$, expand in $P_l(c)$ ($g_x$ is smooth in $c\in[-1,1]$, so the coefficients decay faster than any power of $l$), expand each coefficient in products $a(u)b(u')$; each $\partial_u$ produces an average with cancellation. $\square$

> **Theorem A′.** Let $s>1$ and $F\in\mathcal S(a,b)$ with $\Phi_0(F)=\Phi_1(F)=0$. Then $F=\sum_{v\in\{x,y,z\}}\big((E+s)^2-L_v^2\big)G_v$ with $G_v\in\mathcal G_v$; the constants of $G_v$ are bounded by $C\|f\|_{C^{N'}}$, $N'$ depending on the order of the derivative.

> **Corollary A′.** Let $(s,d)$ be good and not exceptional, $s>1$, $\nu$ finite with growth $\Lambda$, $\delta>0$, $F\in\mathcal S(a,b)$ with $\Phi_0(F)=0$, and $F_t(x;y,z)=t^{-2s}F(\frac xt;\frac yt,\frac zt)$. Then, for $t_0\ge\delta$,
> $$\Big|\int_{t_0}^\infty\iiint F_t\,d\nu^3\,\frac{dt}t\Big|\le C\|f\|_{C^{N'}}\Big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big).$$

*Proof of the corollary.* As Corollary A(ii), with a continuous telescoping: fix $B\in\mathcal S(a,b)$ with $\Phi_0(B)=1$; then $\Phi_0(t\partial_tB_t)=0$ and $\Phi_1(t\partial_tB_t)=2$, and $F'=F-\frac{\Phi_1(F)}2(t\partial_tB_t)|_{t=1}$ has $\Phi_0=\Phi_1=0$. $\int_{t_0}^\infty F_t\frac{dt}t=\int_{t_0}^\infty F'_t\frac{dt}t-\frac{\Phi_1(F)}2B_{t_0}$; the last term contributes $O(\Lambda^2\nu(\mathbb R^d))$. Apply Theorem A′ to $F'$, 7.2 at the three vertices, integrate over $x$ and $t$, and use 4.2, 4.3 (all degrees $l$ with cancellation are controlled by $\int Q_{x,\delta}$ for good pairs). Scales below $16\delta$ give $O(\Lambda^2\nu(\mathbb R^d))$ by growth and the exponential decay. $\square$

**7.3. Proof of Theorem A′.** *Coordinates.* $\Lambda=\log|x-y|$, $w=\frac{z-x}{y-x}=\xi+i\eta$ with $\eta\ge0$ (after a reflection), $\zeta=\eta^2$. On the support of $F\in\mathcal S(a,b)$, $|w|=q/p\in(\frac ab,\frac ba)$, $\cos\theta_x=\frac\xi{|w|}$; so $F$ is a smooth function of $(\Lambda,\xi,\zeta)$ up to $\zeta=0$ (collinear triples; $\xi=1$ is $z=y$). $\mathrm{Area}=\frac12e^{2\Lambda}\eta$; so $\tilde F=\mathrm{Area}^sF=\eta^s\tilde a$ with $\tilde a$ smooth in $(\Lambda,\xi,\zeta)$, and $W=\log\mathrm{Area}=2\Lambda+\log\frac\eta2$.
In these coordinates $E=\frac12\partial_\Lambda$, $L_v=\operatorname{Re}v(w)\partial_\xi+\operatorname{Im}v(w)\partial_\eta-\frac12\operatorname{Re}v'(w)\partial_\Lambda$ with $v_x=-w$, $v_y=w-1$, $v_z=w-w^2$, and for $h$ smooth in $(\Lambda,\xi,\zeta)$
$$E(\eta^sh)=\eta^s\tfrac12\partial_\Lambda h,\qquad L_v(\eta^sh)=\eta^s\Big[v\,\partial_\xi h+\big(s-\tfrac12\partial_\Lambda\big)(v'h)+\zeta\big(2v'\partial_\zeta-\tfrac12v''\partial_\xi\big)h\Big]\quad(v=v(\xi)\text{ real}), \tag{7.1}$$
(`code_A2/check_boundary_operators.py`). $\mathcal K$ is the convolution with $-2e^{-|\Lambda|}$ in $\Lambda$. So the class $\mathcal H$ of functions $\eta^sh$, $h$ smooth in $(\Lambda,\xi,\zeta)$ up to $\zeta=0$, supported in $\{\frac ab\le|w|\le\frac{5b}a\}$ and exponentially decaying in $\Lambda$ with all derivatives, is preserved by $E,L_x,L_y,L_z,\mathcal K$.

*Step 1: $\tilde F=E^2H_0+\sum_vL_vH_v$ with $H_0,H_v\in\mathcal H$.* For fixed $W$ let
$$V^\eta(W,\xi,\eta)=\eta^2\int_0^\eta\tilde F(W,\xi,\eta')\frac{d\eta'}{\eta'^2}=\eta^{s+1}\rho(\Lambda,\xi,\zeta),\qquad\rho=2\int_\Lambda^\infty e^{-2(s-1)(\Lambda'-\Lambda)}\,\tilde a\big(\Lambda',\xi,e^{-4(\Lambda'-\Lambda)}\zeta\big)d\Lambda'$$
(substitute $\eta'=e^{-2(\Lambda'-\Lambda)}\eta$: at fixed $W$, $\eta'=2e^{W-2\Lambda'}$). For fixed $W$ the function $\tilde F(W,\cdot)$ has compact support in $\mathbb H$, so $V^\eta$ vanishes near $\eta=0$. $\rho$ is smooth up to $\zeta=0$, vanishes for $\Lambda\ge\log b$, and is $O(e^{2(s-1)\Lambda})$ with all derivatives as $\Lambda\to-\infty$ ($\tilde a$ is supported in $\Lambda'\in(\log a,\log b)$). **Here $s>1$ is used:** for $s=1$, $\rho\to2\int\tilde a(\Lambda',\xi,0)d\Lambda'$ as $\Lambda\to-\infty$, which is not $0$ in general. Let $\chi\in C^\infty(\mathbb R)$, $\chi=1$ on $[0,\frac{2b}a]$, $\chi=0$ on $[\frac{4b}a,\infty)$, and $V=\chi(\eta)V^\eta\partial_\eta$. Then, with respect to $dA=\frac{d\xi d\eta}{\eta^2}$ and at fixed $W$,
$$\operatorname{div}V=\eta^2\partial_\eta\big(\eta^{-2}\chi V^\eta\big)=\tilde F+\chi'(\eta)\,\eta^2m(W,\xi),\qquad m=\int_0^\infty\tilde F\,\frac{d\eta}{\eta^2} .$$
At fixed $W$, $L_x=-\xi\partial_\xi-\eta\partial_\eta$ and $L_y=(\xi-1)\partial_\xi+\eta\partial_\eta$, so $\eta\partial_\eta=(\xi-1)L_x+\xi L_y$ and
$$V=c_xL_x+c_yL_y,\qquad c_x=(\xi-1)\,\eta^s\rho\,\chi(\eta),\quad c_y=\xi\,\eta^s\rho\,\chi(\eta),\qquad c_x,c_y\in\mathcal H$$
(on $\operatorname{supp}V$, $|w|\ge\frac ab$). The $L_v$ are Killing fields; so $\operatorname{div}V=\sum_vL_vc_v$ and
$$\tilde F=\sum_vL_vc_v-\chi'(\eta)\,\eta^2m(W,\xi).$$
The last term is smooth, supported in a compact set of $w\in\mathbb H$, vanishes for large $W$ and is $O(e^{(s-1)W})$ with all derivatives as $W\to-\infty$ (there $\eta\sim e^W$ on $\operatorname{supp}\tilde F$). Its $\Phi_0$ and $\Phi_1$ vanish: those of $F$ do, and for every $W$, $\int_{\mathbb H}\operatorname{div}V\,dA=0$, since $V(W,\cdot)$ has compact support in $\mathbb H$. So Step 1 of the proof of Theorem A applies to it (exponential decay in $W$ instead of compact support), and gives $E^2H_0+\sum_vL_vH'_v$ with $H_0,H'_v$ smooth, supported in a compact subset of $\mathbb H$ (inside $\{\frac ab\le|w|\le\frac{5b}a\}$) and exponentially decaying in $W$. Put $H_v=c_v+H'_v$.

*Step 2.* As in Step 3 of the proof of Theorem A, $\tilde F=\sum_v(E^2-L_v^2)\tilde G_v$, where the $\tilde G_v$ are polynomials in $E,L_x,L_y,L_z$ applied to $\mathcal KH_0,\mathcal KH_v$; so $\tilde G_v\in\mathcal H$.

*Step 3: back to forms.* $G_v=\mathrm{Area}^{-s}\tilde G_v=2^se^{-2s\Lambda}\hat g_v$, $\hat g_v$ smooth in $(\Lambda,\xi,\zeta)$ and exponentially decaying in $\Lambda$. At $x$: $(pq)^sG_x=2^s|w|^s\hat g_x$, $\log p=\Lambda$, $\log q=\Lambda+\log|w|$, $\xi=|w|c$, $\zeta=|w|^2(1-c^2)$ with $|w|$ bounded above and below. At $y$: $(|y-x||y-z|)^sG_y=2^s|w-1|^s\hat g_y$, $|w-1|=\frac{|y-z|}{|y-x|}$, $1-w=|w-1|e^{\pm i\theta_y}$; so $g_y$ is smooth in $(\log|y-x|,\log|y-z|,\cos\theta_y)$, and it decays like $|w-1|^s$ when $z\to y$. At $z$: $(|z-x||z-y|)^sG_z=2^s|w|^s|w-1|^s\hat g_z$, and with $w'=\frac{|z-x|}{|z-y|}e^{\pm i\theta_z}=\frac w{w-1}$, $w=\frac{w'}{w'-1}$, $|w'-1|=|w-1|^{-1}\ge\frac a{6b}$. So in all cases $g_v\in C^\infty(\mathbb R^2\times[-1,1])$ with exponential decay: $G_v\in\mathcal G_v$. All steps are linear with bounds by finitely many derivatives of $f$. $\square$

*Remark ($s=1$).* For $s=1$ the functions $c_x,c_y$ do not decay as $\Lambda\to-\infty$ unless $\int\tilde a(\Lambda',\xi,0)d\Lambda'=0$ for all $\xi$; the $G_v$ would then spread over all smaller scales. The triangles of a line obstruct, in addition to $\Phi_0,\Phi_1$ (which are not defined for $s\le1$). This is where `constructor_A.md` (Sections 7, 8) needs the curvature and the null form on the line.

## 8. Theorem G: direct proofs for good pairs, $s>1$

> **Theorem G.** Let $(s,d)$ be good and not exceptional, $s>1$ (for instance $1<s\le3$ and any $d>s$, or $d\le11$). There are $C$, $N_*$, depending only on $d,s,\varphi$, such that for every finite measure $\nu$ with growth $\Lambda$ and every $\delta>0$:
> (a) $\displaystyle\int|R^s_\delta\nu|^2d\nu\le C\Big(\int S_\nu^2\,d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$;
> (b) for $K(u)=|u|^{-s-i\sigma}Y(\frac u{|u|})$, $Y$ a real spherical harmonic of odd degree $n$ with $\|Y\|_{L^2(S^{d-1})}=1$, $\sigma\in\mathbb R$:
> $\displaystyle\int|T_{K,\delta}\nu|^2d\nu\le C(1+|\sigma|+n)^{N_*}\Big(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big)$.

> **Corollary H.** Let $(s,d)$ be as in Theorem G and $\mu$ non-atomic, locally finite.
> (i) If $\mathcal S_\mu$ is bounded on $L^2(\mu)$, then $R^s_\mu$ is bounded on $L^2(\mu)$.
> (ii) If $R^s_\mu$ is bounded on $L^2(\mu)$, then so is every $T_K$ with
> $$K(u)=\sum_{n\text{ odd},\,m}\int_{\mathbb R}\psi_{nm\sigma}(|u|)\,|u|^{-s-i\sigma}\,Y_{nm}\Big(\frac u{|u|}\Big)d\sigma,\qquad\sum_{n,m}\int\Big(\|\psi_{nm\sigma}\|_\infty+\int_0^\infty|\psi_{nm\sigma}'(r)|dr\Big)(1+|\sigma|+n)^{N_*/2}d\sigma<\infty$$
> (or with a finite measure in place of $d\sigma$). This contains all homogeneous odd kernels $\Omega(\frac u{|u|})|u|^{-s}$, $\Omega\in C^{M}(S^{d-1})$, $M=M(d,s)$, their truncations, and the Mattila–Preiss kernels $\frac u{|u|^{s+1}}\psi(|u|)$ with $\psi$ of bounded variation, or $\psi(r)=\int g(\sigma)r^{-i\sigma}d\sigma$, $\int|g|(1+|\sigma|)^{N_*/2}<\infty$, and sums of products of these.
> The proofs use neither the Wolff nor the Jones energy, no approximation by planes, no compactness.

*Proof of Corollary H.* Growth: `constructor_A.md`, Section 2 (the argument does not use $s\le1$; for (ii) replace $\mathcal S_\mu$ by $R^s_\delta$). (i) Theorem G(a) with $\nu=\mathbf 1_Q\mu$ gives $\int_Q|R^s_\delta(\mathbf 1_Q\mu)|^2d\mu\le CN^2\mu(Q)$, and the $T1$ theorem applies as in Section 12 of `constructor_A.md` (for real growth exponents: Tolsa, Adv. Math. 164 (2001), Theorem 1.3; see the errata there, F6). (ii) The truncations $R^s_\rho$ are uniformly bounded on $L^2(\mu)$, by definition. By Theorem G(b) with $\nu=\mathbf 1_Q\mu$ and $\delta=\rho$, and the $T1$ theorem, for $K_{nm\sigma}=|u|^{-s-i\sigma}Y_{nm}$ the truncations $T_{K_{nm\sigma},\rho}$ are bounded on $L^2(\mu)$ with norm $\le C(1+|\sigma|+n)^{N_*/2}$, uniformly in $\rho>0$. For $\psi$ of bounded variation, exactly
$$T_{\psi K_{nm\sigma},\delta}=\psi(\delta)\,T_{K_{nm\sigma},\delta}+\int_\delta^\infty\psi'(\rho)\,T_{K_{nm\sigma},\rho}\,d\rho .$$
Sum over $n,m$ and integrate over $\sigma$. (No regularity of $K$ is needed at the end.) $\square$

**8.1. Set-up for (b).** Let $(Y_m)_{m\le D_n}$ be an orthonormal basis of the harmonics of degree $n$ containing $Y$, $K_m=|u|^{-s-i\sigma}Y_m$; it suffices to bound $\sum_m\int|T_{K_m,\delta}\nu|^2d\nu$, and $\sum_mK_m(u)\overline{K_m(u')}=D_n|u|^{-s-i\sigma}|u'|^{-s+i\sigma}P_n(\frac u{|u|}\cdot\frac{u'}{|u'|})$ is rotation invariant. Fix $\chi\in C_c^\infty((\frac12,2))$, $\chi\ge0$, $\int\chi(\rho)\frac{d\rho}\rho=1$, and let $K_{m,t}(u)=K_m(u)\chi(\frac{|u|}t)$, $K^{(\delta)}_m=\int_\delta^\infty K_{m,t}\frac{dt}t$. Then $K^{(\delta)}_m=K_m$ for $|u|\ge2\delta$, $=0$ for $|u|\le\frac\delta2$, so $|T_{K_m,\delta}\nu-T_{K^{(\delta)}_m}\nu|\le C\sqrt{D_n}\Lambda$. With $B(t,t')=\sum_m\int T_{K_{m,t}}\nu\,\overline{T_{K_{m,t'}}\nu}\,d\nu$,
$$\sum_m\int|T_{K^{(\delta)}_m}\nu|^2d\nu=2\operatorname{Re}\int_0^\infty W(\mu)\,d\mu,\qquad W(\mu)=\int_{\delta e^\mu}^\infty B(t,te^{-\mu})\frac{dt}t .$$
Let $\mathcal Q=\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)$. We show $|W(\mu)|\le C_n(1+\mu)^2e^{-\mu}\mathcal Q$ with $C_n\le C(1+|\sigma|+n)^{N_*}$. All constants below are polynomial in $(1+|\sigma|+n)$, because they depend polynomially on $C^N$ norms of the profiles and on $l\le n+K_0$ (Lemma 4.3).

**8.2. Small $\mu$.** For $\mu\le\log8$, $B(t,te^{-\mu})=\iiint F_t\,d\nu^3$ with a form $F_t\in\mathcal S(\frac t{16},2t)$ at the vertex $x$, odd in $\cos\theta_x$; so $\Phi_0(F)=0$, and Corollary A′ gives $|W(\mu)|\le C\mathcal Q$.

**8.3. Antisymmetry and Taylor's formula.** Let $\mu>\log8$, $t'=te^{-\mu}$. Exchanging $x$ and $z$ and using that $K_{m,t'}$ is odd,
$$B(t,t')=\frac12\sum_m\iiint\big[K_{m,t}(x-y)-K_{m,t}(z-y)\big]\overline{K_{m,t'}(x-z)}\,d\nu^3 .$$
Expand $K_{m,t}(z-y)=K_{m,t}((x-y)+(z-x))$ by Taylor's formula of order $K_0$ in $z-x$ ($K_0$ fixed below). Write $K_{m,t}(u)=t^{-s-i\sigma}\kappa_m(\frac ut)$, $\kappa_m(v)=|v|^{-s-i\sigma}\chi(|v|)Y_m(\frac v{|v|})$. The term of order $k\ge1$ is, at the vertex $x$, a product of two averages:
$$-\frac{e^{-(k+i\sigma)\mu}}{2\,k!}\sum_m\big\langle\check A^{(k)}_{m,t}(x),\check M^{(k)}_{m,t'}(x)\big\rangle,\quad\check A^{(k)}_{m,t}=\int t^{-s}(\nabla^k\kappa_m)(\tfrac{x-y}t)d\nu(y),\quad\check M^{(k)}_{m,\tau}=\int\tau^{-s}\Big(\tfrac{z-x}\tau\Big)^{\otimes k}\overline{\kappa_m(\tfrac{x-z}\tau)}\,d\nu(z).$$
The remainder is $\iiint R_{\mu,t}\,d\nu^3$ with a smooth form $R_{\mu,t}$, supported where $|x-y|\in(\frac t2,2t)$, $|x-z|\in(\frac{t'}2,2t')$. Summed over $m$, $R_{\mu,t}$ is a rotation invariant smooth function of the vectors $\frac{x-y}t$, $\frac{z-x}{t'}$, whose lengths are between two constants, times $t^{-2s}e^{(s-K_0-1)\mu}$; so it is a smooth function of $\frac{|x-y|^2}{t^2}$, $\frac{|z-x|^2}{t'^2}$, $\frac{(x-y)\cdot(z-x)}{tt'}$ (G. Schwarz), which are polynomials in $\frac{|y-x|^2}{t^2},\frac{|y-z|^2}{t^2},\frac{(y-x)\cdot(y-z)}{t^2}$ with coefficients $O(e^{2\mu})$. Hence $R_{\mu,t}$ is a form of the class $\mathcal S(\frac t4,4t)$ *at the vertex $y$*, and the $C^{N'}$ norm of $t^{2s}R_{\mu,t}$ in $(\frac{|y-x|}t,\frac{|y-z|}t,\cos\theta_y)$ is at most $Ce^{(s+2N'-K_0-1)\mu}$.

**8.4. $\Phi_0$.** The rotation invariant form of $B$ is odd in $\cos\theta_x$, so $\Phi_0$ vanishes on it and on its relabelling; hence on the antisymmetrized form. $\Phi_0$ of the $k$-th term is $e^{-(k+i\sigma)\mu}c_k$ with $c_k$ independent of $\mu$ and $t$ ($\Phi_0$ of a product of a function of $x-y$ at the scale $t$ and a function of $x-z$ at the scale $t'$ factorizes into radial integrals with the weight $\rho^{s-1}d\rho$ and an angular pairing; with the normalization above these do not depend on $t$, $t'$). And $|\Phi_0(R_{\mu,t})|\le Ce^{-(K_0+1)\mu}$. So $\sum_{k=1}^{K_0}c_ke^{-k\mu}=O(e^{-(K_0+1)\mu})$ for all large $\mu$, whence $c_k=0$ for all $k$, and $\Phi_0(R_{\mu,t})=0$.

**8.5. Telescoping.** $\check M^{(k)}_{m,\tau}$ has a profile that is a dilate of a fixed one. With $\check N^{(k)}_{m,\tau}=\tau\partial_\tau\check M^{(k)}_{m,\tau}$ (an average whose radial profiles have $s$-weighted integral $0$ in every direction),
$\check M^{(k)}_{m,te^{-\mu}}=\check M^{(k)}_{m,t}-\int_0^\mu\check N^{(k)}_{m,te^{-\lambda}}d\lambda$. So the $k$-th term of $W(\mu)$ is $-\frac{e^{-(k+i\sigma)\mu}}{2k!}(I_k-II_k)$ with
$$I_k=\int_{\delta e^\mu}^\infty\iiint F^{(k)}_t\,d\nu^3\frac{dt}t,\qquad II_k=\int_0^\mu\int_{\delta e^\mu}^\infty\int\sum_m\big\langle\check A^{(k)}_{m,t},\check N^{(k)}_{m,te^{-\lambda}}\big\rangle d\nu\frac{dt}t\,d\lambda,$$
where $F^{(k)}_t\in\mathcal S(\frac t2,2t)$ at $x$ is the form of $\sum_m\langle\check A^{(k)}_{m,t},\check M^{(k)}_{m,t}\rangle$; $\Phi_0(F^{(k)})=c_k=0$.

**8.6. Bounds.** $|I_k|\le C\mathcal Q$ by Corollary A′. For $II_k$: the contraction over $m$ and over the tensor indices is rotation invariant, so at every $x$ it is a finite sum, over degrees $l\le n+k$, of pairings $\langle V^a_t(x),\overline{V^c_{te^{-\lambda}}(x)}\rangle$ as in Lemma D, with $c$ of integral $0$. Restrict $\nu$ to $\{|\cdot-x|>\frac\delta4\}$ (this does not change the terms) and complete the integral to all $t>0$ (for each $\lambda$ the error is $\le C(1+\mu)\Lambda^2$ at every $x$). Lemma D and 4.2, 4.3 give $|II_k|\le C(1+\mu)^2\mathcal Q$. Finally $\big|\int_{\delta e^\mu}^\infty\iiint R_{\mu,t}d\nu^3\frac{dt}t\big|\le Ce^{(s+2N'-K_0-1)\mu}\mathcal Q$ by Corollary A′ at the vertex $y$ (with 8.4). With $K_0=\lceil s\rceil+2N'$:
$$|W(\mu)|\le C(1+\mu)^2e^{-\mu}\mathcal Q,\qquad\sum_m\int|T_{K_m,\delta}\nu|^2d\nu\le C\mathcal Q .\qquad\square\ \text{(b)}$$

**8.7. Proof of (a).** Let $K^\tau(u)=u|u|^{-s-1-i\tau}$ ($\mathbb R^d$-valued; its components are, up to constants, the case $n=1$, $\sigma=\tau$ of (b)), and $F(\tau)=\int|T_{K^{\tau}}^{(\delta)}\nu|^2d\nu$ with the truncation of 8.1. $F$ is even, since $T^{(\delta)}_{K^{-\tau}}\nu=\overline{T^{(\delta)}_{K^\tau}\nu}$. By 8.1–8.6, $F(\tau)=2\operatorname{Re}\int_0^\infty e^{-i\tau\mu}\hat W_\tau(\mu)d\mu$, where $\hat W_\tau(\mu)$ is bilinear in the two profiles, which depend smoothly on $\tau$; the bounds of 8.2–8.6 hold for their $\tau$-derivatives (the derivative of an odd profile is odd, and Lemma D, Corollary A′ do not need equal profiles). So $|F''(\tau)|\le C\mathcal Q$ for $|\tau|\le1$. By Lemma 3.1 of `constructor_A.md` (its proof does not use $s\le1$), with $h(u)=\int g_1(\tau)\cos(\tau u)d\tau$,
$$\int\varepsilon^{-1}g_1(\tau/\varepsilon)F(\tau)\,d\tau=\int\!\!\iint\phi(p)\phi(q)\,K^0(y-x)\cdot K^0(z-x)\,h\big(\varepsilon\log\tfrac pq\big)d\nu(y)d\nu(z)d\nu(x)\le C(\varepsilon)\Big(\int S_\nu^2d\nu+\Lambda^2\nu(\mathbb R^d)\Big),$$
$\phi(p)=\int_\delta^\infty\chi(p/t)\frac{dt}t$. Since $F$ is even, $F(0)\le\int\varepsilon^{-1}g_1(\tau/\varepsilon)F(\tau)d\tau+C\varepsilon^2\sup_{|\tau|\le\varepsilon}|F''|$. With $\int|R^s_\delta\nu|^2\le2F(0)+C\Lambda^2\nu(\mathbb R^d)$ and $\mathcal Q\le\int|R^s_\delta\nu|^2+\Lambda^2\nu(\mathbb R^d)$, choose $\varepsilon$ small and absorb ($\int|R^s_\delta\nu|^2<\infty$). $\square$

**8.8. What is not covered.** (1) Kernels whose radial behaviour is neither of bounded variation nor a superposition of powers $|u|^{-i\sigma}$ with integrable weights, for instance $\frac u{|u|^{s+1}}\psi(|u|)$ with $\psi(r)=\cos\big(v(1+\frac12\sin\log v)\big)$, $v=\log r$, $r>e$. For such kernels the profiles at different scales are not dilates of each other. *The only step that fails is Lemma D for the terms $II_k$ in 8.6.* Indeed, 8.4 is an identity for every pair of profiles (the numbers $c_k$ are bilinear in the two profiles, and the argument needs only that the profile at the finer scale is odd); the same argument with $\Phi_1$ in place of $\Phi_0$, using $\log\mathrm{Area}=\log p+\log q+\log\frac{\sin\theta}2$ and $c_k=0$, shows that $\Phi_1$ also vanishes on all Taylor terms and on the remainder. So the parts at one scale are controlled by Theorem A′ separately at every $t$, with profiles that depend on $t$; the terms $II_k$, linear in averages with cancellation and with scale dependent profiles, are not. A simple question of the same kind: for a good pair and a measure with growth, is $t\mapsto\int\big(\nu(B(x,t))t^{-s}\big)^2d\nu(x)$, $t\ge\delta$, of bounded variation, with a bound by $\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\mathbb R^d)$? (For non-integer $s$ yes: the variation is $\le C\int_{\delta}^\infty\int(\nu(B(x,t))t^{-s})^2d\nu\frac{dt}t$, and this is bounded by `targets/riesz-square-function/`, Theorem 4(a), which uses compactness. For integer $s$ we do not know.) So (iii)⇒(ii) and (ii)⇒(i) in the full generality of the source remain open for $s>1$ (as direct implications; both are true by [JNT18]). (2) Pairs that are not good: Theorems A, A′, B and Lemma D hold for all $s>1$, but the control of the square functions with cancellation of all degrees by $R^s$ (Section 4) is known only for good pairs. If a positive form with the properties (A1)–(A3) of `targets/riesz-null-forms-integer/blind_statements_A.md` exists for a pair $(s,d)$, with $c_l^{-1}$ polynomial and $N_l$ bounded in $l$, Theorem G holds for that pair with the same proof.

---

## 9. Literature

Three web searches (03:05–03:06 PT), after Sections 1–5 were written; abstracts and the quoted passages were read. Theorem A′ and Section 8 were found later; no further search was made for them.

* **Statements of Theorem G and Corollary H.** (iii)⇒(iv)⇒(i) is [JNT18, Theorems 1.1–1.3] with Mateu–Prat–Verdera ($s\notin\mathbb Z$) and Girela-Sarrión ($s\in\mathbb Z$); so Corollary H(i) is known. For good pairs, ($R^s_\mu$ bounded)⇒(all odd kernels bounded) follows from `targets/riesz-square-function/` (Theorems 4(b), 5(c), which use compactness and [JNT18, Theorem 3.2]) and the same two results. New here: the proofs, which are direct and quantitative (constants depend only on $d,s,\varphi$; no energies, no planes, no compactness). For $s\in(1,d-1)\setminus\mathbb Z$ the implication "$R^s_\mu$ bounded ⇒ Wolff energy condition" is called open in Jaye–Nazarov–Reguera–Tolsa (arXiv:1602.02821).
* **Positivity after symmetrization.** For $0<\alpha<1$ the symmetrized Riesz kernel is comparable to $L^{-2\alpha}$; for $\alpha>1$ it changes sign (L. Prat, IMRN 2004, no. 19, 937–981, Lemma 4.2; Mateu–Prat–Verdera, J. Reine Angew. Math. 578 (2005)). For integer $m\ge2$ no non-negative expression can be derived from the Riesz kernels in Melnikov's way (H. M. Farag, Publ. Mat. 43 (1999), 251–260). Theorem B concerns all forms that the square function controls at every vertex; it was not found, nor were the measures of Lemma 5.1.
* **The space of triangles.** Triangles of fixed area form the hyperbolic plane (Y. Saglam, Expo. Math. 40 (2022), 249–253). The functional $\mathrm{Area}^{s-d}$ and its role for null forms are in `LEAD_null_forms.md`. Theorems A and A′ were not found.
* **Linear terms.** The telescoping in Lemma D is the usual computation with Mellin multipliers; the statement was not looked for.

Verdicts: Theorems A, A′, B, Lemma D, and the direct proofs of Theorem G: NEW AS FAR AS WE CAN TELL. The statements of Corollary H: (i) KNOWN; (ii) known for good pairs through the file quoted (not published). Proposition C: simple; related to Farag's theorem.

---

## 10. Code, times

`code_A2/` (one thread; seconds to a minute; exact or high-precision checks, no step depends on them): `check_sl2.py` (relations (2.1), (2.3)); `ideal_certificate.py` (the identities (3.1), (3.2), exact rational arithmetic; also `check_ideal.py`, a dimension count modulo a prime); `check_certificate_operators.py` (the same identities as differential operators in $(P,Q,R)$, on random polynomials, exact); `check_boundary_operators.py` (formula (7.1), 40 digits; a wrong coefficient is detected); `check_gegenbauer_bl.py` ($\gamma_l$ in 5.3(d); the limit in Lemma 4.3); `check_sigma0_circle.py` (positivity of $\sigma_0$ in Lemma 5.1); `check_taylor_phi0.py` (8.4 for the Riesz kernel: $\Phi_0$ of the Taylor terms of order $1,3,5$ is $0$, relative error $10^{-8}$ and smaller for $s=2.5$).

**Times (PT, 22 December 2026).** 01:45–02:05 plan; 02:20–02:47 the identities (3.1), (3.2) found and checked; 02:59–03:21 Sections 1–6 and Theorem B; 03:40–04:28 Theorem A′, Theorem G (Sections 7, 8), with the check of (7.1) at 03:53; 04:30–04:45 re-read as a referee, corrections in 7.3 and Corollary H, check of 8.4.

---

## 11. Proposed sheet text for $s>1$ (LaTeX; to follow the text of `constructor_A.md`, Section 16)

```latex
\textbf{The range $s>1$.} Let $s>1$ and let $(s,d)$ be one of the pairs for which the Riesz energy has a positive representation
(for instance $1<s\le3$ and any $d>s$, or $d-3\le s<d$, or any $s$ if $d\le11$).
\begin{theorem*}
For every finite measure $\nu$ with $\nu(B(x,r))\le\Lambda r^s$ and every $\delta>0$
\[\int|R^s_\delta\nu|^2d\nu\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr),\qquad
\int|T_{K,\delta}\nu|^2d\nu\le C(1+|\sigma|+n)^{N}\Bigl(\int|R^s_\delta\nu|^2d\nu+\Lambda^2\nu(\R^d)\Bigr)\]
for $K(u)=|u|^{-s-i\sigma}Y(u/|u|)$, $Y$ a normalized spherical harmonic of odd degree $n$.
\end{theorem*}
Hence, directly: (iii) implies that $R^s_\mu$ is bounded, and if $R^s_\mu$ is bounded, then so are all operators whose kernels are superpositions, with weights
polynomially summable in $n$ and $\sigma$, of $|u|^{-s-i\sigma}Y_n(u/|u|)\psi(|u|)$ with $\psi$ of bounded variation; in particular all homogeneous odd kernels.
Neither energies nor planes nor compactness are used. For general radial factors the direct implications (iii)$\Rightarrow$(ii) and (ii)$\Rightarrow$(i) remain open for $s>1$.

\emph{Idea.} The shapes of triangles form the hyperbolic plane; scaling the two sides at one vertex in opposite directions is a translation along one side of an ideal triangle.
A form at one scale is a sum of forms with cancellation in both variables at the three vertices if and only if it vanishes on the ``fractional $s$-planes''
$\int F\,\mathrm{Area}^{s-3}\,d|x-y|^2d|x-z|^2d|y-z|^2$ and on their derivative in $s$; this follows from explicit identities in $U(\mathfrak{sl}_2)$.
Two scales of a homogeneous odd kernel are reduced to one scale by antisymmetry in the finer scale and Taylor's formula; every term vanishes on fractional $s$-planes.

\textbf{An obstruction.} For every $s\in(1,d)$ no form that the square function controls at every vertex has a symmetrization bounded below by $c\,L^{-2s}$,
$L$ the longest side. So the Wolff energy cannot be reached by comparing symmetrized forms triangle by triangle, although for non-integer $s$ the square function does control it \cite{JNT18}.
```

---

# Errata after the audit (22 December 2026)

From `audit_hostile_A2.md`, Section 4. The audited text has md5 266623ee0c39c1dd0711210fda02c67c; only this section was added. No proof changes. Sections 8.5–8.8 and Lemma D are superseded by `constructor_A3.md`.
1. **(F1) 8.3.** The remainder $R_{\mu,t}$ is supported where $|x-y|$ and $|y-z|$ are in $(\frac t4,\frac{9t}4)$, not $|x-y|\in(\frac t2,2t)$. The class $\mathcal S(\frac t4,4t)$ at $y$ is right.
2. **(F2) 4.1.** The window $(\frac1{16},16)$ does not contain $p/t_i$, $q/t_i$ for every support of $G$. Cut $a(u)$ into finitely many pieces, so that each derivative has integral $0$, and shift $i$ by a number that is bounded in terms of the support.
3. **(F3) Exceptional values.** "Not exceptional" means $s\ne s_d$ and $s\ne d-s_d$ ($d\ge12$).
4. **(F4) Theorem B** is about forms that are homogeneous of degree $-2s$ in the distances. 5.3(e) is only a sketch. A proof for forms that are not homogeneous, with a homogeneous bound for $|F|$, is in the audit, Section 5 (one check only).
5. **(F5) Theorem A′, converse.** $\Phi_0$ and $\Phi_1$ vanish on $((E+s)^2-L_v^2)G_v$, $G_v\in\mathcal G_v$: at $v$ the form is $(\ell_1\ell_2)^{-s}\partial_u\partial_{u'}g_v$; integrate by parts in $u$ and $u'$.
6. **(F6) Corollary H.** "All homogeneous odd kernels" means kernels $\Omega(u/|u|)|u|^{-s}$ with $\Omega\in C^M(S^{d-1})$.
7. **(F7)** The symmetry of the forms in $y,z$ is not used in Sections 3, 4 and 7.
8. **(F8) Lemma D.** It is enough that $\nu$ is finite, has growth, and vanishes near $x$.
9. **(F9) Corollary H(ii).** The $T1$ theorem is applied to the real and imaginary parts of the kernels.
