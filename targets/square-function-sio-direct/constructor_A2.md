Curated by Paata Ivanisvili

# N058 for s > 1: null forms, fractional planes, and what a direct proof has to do (target `square-function-sio-direct`, constructor A, part 2)

Continues `constructor_A.md` (0<s≤1, frozen, md5 fb9292ea41215b405debbfa1c20e5274). Notation as there; $d\ge2$, $1<s<d$ unless stated otherwise. Times (PT, 22 December 2026): begun 01:45; this version: see the end.

**Status: PARTIAL.** For $s>1$ no implication of the source is proved here. Proved: a complete description of the "null form method" on triangles whose angles are bounded below (Theorem A) with its consequence for good pairs (Corollary A); an obstruction which shows that, for *every* $s\in(1,d)$, no symmetrization argument can bound the triple energy ($\approx$ Wolff energy) by the square function (Theorem B);
a lemma that removes the "linear" terms for homogeneous kernels (Lemma D). Section 6 reduces (iii)⇒(i) for good pairs to one statement about nearly collinear triangles, which is open.

## 0. Answers to the three questions

1. *Which forms are null forms?* All forms $N=H-\frac13\operatorname{Sym}H$ (Section 1). The useful question is which symmetric functions of triangles are vertex sums of forms controlled at one vertex. Section 2: the shapes of triangles form the hyperbolic plane, the generators $L_x,L_y,L_z$ of `LEAD_null_forms.md` are the unit speed translations along the three sides of the ideal triangle $(0,1,\infty)$, and forms with cancellation in both variables around $x$ are the range of $(E+s)^2-L_x^2$, $E$ = scaling.
2. *Is there a positive combination after averaging over the profile?* On triangles with angles bounded below the answer is complete (Theorem A): a form is a sum of forms with double cancellation at the three vertices if and only if two explicit functionals vanish on it, $\Phi_0(F)=\int F\,\mathrm{Area}^{s-3}dPdQdR$ and $\Phi_1(F)=\int F\log(\mathrm{Area})\mathrm{Area}^{s-3}dPdQdR$. Both vanish on the forms $K(y-x)\cdot K(z-x)$ of every odd kernel. In sums over all scales only $\Phi_0$ counts.
3. *Is there a genuine obstruction?* For the energy of triples: yes, for every $s\in(1,d)$ (Theorem B). $\Phi_0$ is the "fractional $s$-plane" (for integer $s$: the triangles of an $s$-plane). It is $\ge0$ on every form that is non-negative at each vertex, $0$ on every form of odd degree (in particular on everything controlled by the square function), and $>0$ on every non-negative symmetric energy. So the square function cannot control $\iiint L^{-2s}$ by symmetrization if $s>1$, although this inequality is true for non-integer $s$ (Jaye–Nazarov–Tolsa, by compactness), and although for $s<1$ symmetrization proves it (`constructor_A.md`, Section 4).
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

So on triangles with angles bounded below, *double cancellation and null forms reach exactly the forms that vanish on fractional planes and on their first derivative with respect to the dimension*. ($\Phi_1$ is, up to a multiple of $\Phi_0$, the derivative of $\Phi_0$ with respect to $s$.)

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
