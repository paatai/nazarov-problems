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
