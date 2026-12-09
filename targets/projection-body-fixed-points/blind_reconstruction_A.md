# Blind reconstruction A — projection-body-fixed-points (N108), statements R1–R7

Level 1 (statements only). Read: `blind_statements_A.md`, `NOTE.md` §1–§3, `ROLES.md`, published literature.
Not read: `constructor_A.md`, `code_A/`, any audit, git history. Scratch code and outputs: `code_blind_A/`.

STATUS (final, first pass): R1–R7 all reconstructed independently; no counterexample found. R6 is sharpened (one configuration fewer).
R7 is proved for the explicit operator $L$ derived in §R7. Summary table at the end.

## 0. Conventions and standard facts used
Bodies are convex bodies (compact, convex, non-empty interior). $\pi_E$ = orthogonal projection onto $E$; $K|E=\pi_EK$.
- $h_{\Pi K}(u)=\tfrac12\int|\langle u,v\rangle|\,dS_K(v)$; $\Pi(AK)=|\det A|A^{-t}\Pi K$; $\Pi(\lambda K)=\lambda^{d-1}\Pi K$; $\Pi(K+x)=\Pi K$.
- (F1) $V(K[d-1],\Pi L)=\frac1{2d}\iint|\langle u,v\rangle|\,dS_K(u)\,dS_L(v)=V(L[d-1],\Pi K)$ (Fubini; $V(K[d-1],M)=\frac1d\int h_M\,dS_K$).
- (F2) Minkowski's first inequality $V(K[d-1],L)^d\ge|K|^{d-1}|L|$ for convex bodies, equality iff $K,L$ are homothetic
  (Schneider, 2nd ed., Thm 7.2.1).
- (F3) Zonoids. $Z(\rho)$, $h_{Z(\rho)}(u)=\int|\langle u,v\rangle|\,d\rho(v)$, $\rho$ even finite Borel measure on $S^{d-1}$. The even generating
  measure is unique (injectivity of the cosine transform on even measures; Schneider §3.5). $Z(\rho)$ is full-dimensional iff $\rho$ is
  not concentrated on a great subsphere. Faces: differentiating under the integral and $h_{F(K,u)}=h_K'(u;\cdot)$ (Schneider Thm 1.7.2),
  $F(Z(\rho),u)=y_u+Z(\rho|_{u^\perp})$, $y_u=\int_{\langle u,v\rangle\ne0}\mathrm{sgn}\langle u,v\rangle\,v\,d\rho(v)$. In particular $F(Z(\rho),u)$ is a point iff
  $\rho(u^\perp\cap S^{d-1})=0$; so if $\rho$ charges no great subsphere, $Z(\rho)$ is strictly convex. $\Pi K=Z(\frac12S_K)$.
- (F4) $S_K(\{u\})=\mathcal H^{d-1}(F(K,u))$; $S_K(\omega)=\mathcal H^{d-1}(\tau(K,\omega))$, $\tau(K,\omega)$ = boundary points having an outer unit normal in
  $\omega$ (Schneider §4.2); $K\mapsto S_K$ is weakly continuous (Schneider Thm 4.2.1).
- (F5) Origin symmetry. If $K$ satisfies (P2) then $K=c^{-1}\Pi(\Pi K)$ is origin-symmetric; if (FP) then $K=T^{-1}\Pi K$ is. Since $\Pi^2(K+x)=\Pi^2K$,
  a translate $K+x$ of an origin-symmetric $K$ satisfies (P2) only if $x=0$. So in R2–R5 all factors/summands may be taken centred.

## R1 ((FP) ⇒ (P2))
**Status: PROVED.** No extra hypothesis; constant $c=|\Pi K|/|K|$ confirmed.

*Proof.* (F1) with $L=\Pi K$: $V(K[d-1],\Pi^2K)=V(\Pi K[d-1],\Pi K)=|\Pi K|$. (F2) with $L=\Pi^2K$ (a convex body, since $h_{\Pi M}>0$ on $S^{d-1}$
for every convex body $M$): $|\Pi K|^d\ge|K|^{d-1}|\Pi^2K|$, i.e. $P(\Pi K)\le P(K)$ for Petty's functional $P(M)=|\Pi M|\,|M|^{1-d}$, with equality
iff $\Pi^2K$ is homothetic to $K$. $P$ is $GL(d)$-invariant: $|\Pi(AM)|=|\det A|^d|\det A|^{-1}|\Pi M|$, $|AM|^{1-d}=|\det A|^{1-d}|M|^{1-d}$.
If $\Pi K=TK$ then $P(\Pi K)=P(TK)=P(K)$, so $\Pi^2K=cK+x$, $c>0$. Both $\Pi^2K$ and $K$ are origin-symmetric (F5), so $x=0$. Finally
$c|K|=V(K[d-1],cK)=V(K[d-1],\Pi^2K)=|\Pi K|$. ∎

Remark: the same identity shows that whenever (P2) holds, necessarily $c=|\Pi K|/|K|$.

## R2 (products)
**Status: PROVED.** Convention for $d_i=1$: for a segment $K_1=[\alpha,\beta]\subset\mathbb R$, $S_{K_1}=\delta_{1}+\delta_{-1}$ ($\mathcal H^0$ of the two endpoints),
so $\Pi K_1=[-1,1]$ and $|K_1|=\beta-\alpha$.

*Proof.* Let $K=K_1\times K_2$, $K_i\subset\mathbb R^{d_i}$, $d=d_1+d_2$. $\partial K=(\partial K_1\times K_2)\cup(K_1\times\partial K_2)$; at $(x_1,x_2)$ with
$x_1\in\partial K_1$, $x_2\in\mathrm{int}K_2$ the normal cone is $N(K_1,x_1)\times\{0\}$ (symmetrically for the other piece), and
$\partial K_1\times\partial K_2$ is $\mathcal H^{d-1}$-null (it is $(d-2)$-rectifiable). By (F4) and $\mathcal H^{d-1}(A\times B)=\mathcal H^{d_1-1}(A)\,\mathcal L^{d_2}(B)$ for
$A\subset\partial K_1$ Borel ($\partial K_1$ is locally a Lipschitz graph),
$S_K=|K_2|\,(\iota_1)_\#S_{K_1}+|K_1|\,(\iota_2)_\#S_{K_2}$, $\iota_1(v_1)=(v_1,0)$, $\iota_2(v_2)=(0,v_2)$. Hence for $u=(u_1,u_2)$:
$h_{\Pi K}(u)=|K_2|h_{\Pi K_1}(u_1)+|K_1|h_{\Pi K_2}(u_2)=h_{|K_2|\Pi K_1\times|K_1|\Pi K_2}(u)$. ∎

*Consequences.* Each admissible factor is a linear image of its projection body: segment $[-a,a]$: $\Pi=[-1,1]=a^{-1}[-a,a]$; planar
symmetric $C$: $\Pi C=R_{90}(C-C)=2R_{90}C$; ball $rB^k$: $\Pi(rB^k)=\kappa_{k-1}r^{k-2}(rB^k)$. By induction on the number of factors,
$\Pi(K_1\times\dots\times K_m)=\big(\prod_{j\ne i}|K_j|\cdot T_i\big)_{i}(K_1\times\dots\times K_m)$ with block-diagonal $T=\mathrm{diag}(\lambda_iT_i)$, so (FP) holds.
(FP) is $GL$-invariant: $\Pi(AK)=|\det A|A^{-t}TA^{-1}(AK)$. (P2) with $c=|\Pi K|/|K|$ follows from R1.

*Constant check (cylinder).* $C$ planar symmetric, $h>0$: $\Pi(C\times[-h,h])=(2h\cdot2R_{90}C)\times(|C|\,[-1,1])=(4hR_{90}C)\times[-|C|,|C|]$ (as stated).
Applying it again ($C'=4hR_{90}C$, $h'=|C|$, $|C'|=16h^2|C|$, $R_{180}C=C$): $\Pi^2(C\times[-h,h])=16h|C|\,(C\times[-h,h])$, and
$|\Pi K|/|K|=(16h^2|C|\cdot2|C|)/(2h|C|)=16h|C|$. ✓. Numerically (exact zonotope arithmetic, `code_blind_A/zonotope_checks.txt`): hexagon$\times$segment
and a random linear image of square$\times$segment$\times$hexagon in $\mathbb R^5$ satisfy $\Pi^2K=\frac{|\Pi K|}{|K|}K$ to $10^{-10}$ relative.

## R3 (zonotopes; Weil)
**Status: PROVED** (method: counting hyperplanes of the vector matroid + Greene's hyperplane theorem + Sylvester–Gallai). No metric
input is needed for (b)⇒(c): the count alone forces the product structure.

Setting: $Z=\sum_{i=1}^N[-v_i,v_i]$, $v_i$ pairwise non-parallel, spanning $\mathbb R^d$ (by (F5) a solution of (P2)/(FP) is centred; merge parallel
generators). $M(Z)$ = simple vector matroid of $\{v_i\}$ (rank $d$); $N(Z)=N$ its number of points; $\mathcal H(Z)$ = set of linear hyperplanes spanned
by generators (= hyperplanes of $M(Z)$), $h(Z)=|\mathcal H(Z)|$. $N(Z)$ is intrinsic: the even generating measure is unique (F3) (or: edges of $Z$
are exactly the translates of the $[-v_i,v_i]$).

**Lemma 3.1.** $\Pi Z=\sum_{H\in\mathcal H(Z)}[-|Z_H|n_H,\,|Z_H|n_H]$, $Z_H=\sum_{v_i\in H}[-v_i,v_i]$, $|Z_H|=\mathcal H^{d-1}(Z_H)>0$, $n_H\perp H$ unit. Hence
$N(\Pi Z)=h(Z)$ and $N(\Pi^2Z)=h(\Pi Z)$.
*Proof.* $F(Z,u)=\sum_{\langle u,v_i\rangle\ne0}\mathrm{sgn}\langle u,v_i\rangle v_i+\sum_{v_i\perp u}[-v_i,v_i]$ is $(d-1)$-dimensional iff $\{v_i\perp u\}$ spans $u^\perp$, i.e. $u^\perp\in\mathcal H(Z)$,
and then it is a translate of $Z_H$. So $S_Z=\sum_H|Z_H|(\delta_{n_H}+\delta_{-n_H})$ and $h_{\Pi Z}(u)=\sum_H|Z_H||\langle u,n_H\rangle|$. Distinct $H$ have
non-parallel normals. ∎

**Theorem (Greene 1970, J. Combin. Theory 9, 357–364; inequality also Basterfield–Kelly 1968, Proc. Cambridge Philos. Soc. 64, 585–588).**
In a finite geometric lattice (simple matroid) of rank $r\ge2$ the number of hyperplanes is at least the number of points, with equality iff
the lattice is modular, i.e. $r(X)+r(Y)=r(X\vee Y)+r(X\cap Y)$ for all flats $X,Y$.

**Lemma 3.2.** A simple modular matroid $M$ represented by vectors in $\mathbb R^d$ is a direct sum of matroids of rank $\le2$.
*Proof.* (i) *Rank-3 flats.* Let $P$ be a rank-3 flat. $M|P$ is modular, so two distinct lines (rank-2 flats) in $P$ meet in a point. The points
of $P$ are a finite non-collinear set in $\mathbb RP^2$; by Sylvester–Gallai there is an ordinary line $\{a,b\}$. Let $Q=P\setminus\{a,b\}\neq\emptyset$. For
$c\ne c'$ in $Q$ the line $cc'$ meets $ab$, so contains $a$ or $b$. If $|Q|\ge2$ pick $c\neq c'$, say $b\in cc'$. Any $c''\in Q$ off the line $bcc'$ has
$a\in c''c$ and $a\in c''c'$, so $c,c',c'',a$ are collinear, and that line also contains $b$ (it is the line $cc'$) — impossible as $ab=\{a,b\}$.
So $P=\{a\}\cup\ell$ with $\ell\ni b$ a line, $a\notin\ell$, and all other lines of $P$ are $\{a,x\}$. Hence **every rank-3 flat contains at most one
line with $\ge3$ points.**
(ii) *The relation* $e\approx f$ iff $e=f$ or the line $\mathrm{cl}\{e,f\}$ has $\ge3$ points, is transitive: if $a\approx b\approx c$ are distinct and $c\notin\mathrm{cl}\{a,b\}$,
the plane $\mathrm{cl}\{a,b,c\}$ contains two distinct $\ge3$-point lines, contradicting (i). By (i) again each $\approx$-class has rank $\le2$.
(iii) *Circuits have size 3.* Let $C=\{e_1,\dots,e_k\}$ be a circuit, $k\ge4$, $X=\mathrm{cl}\{e_1,e_2\}$, $Y=\mathrm{cl}(C\setminus\{e_1,e_2\})$. Then $r(X)=2$, $r(Y)=k-2$,
$r(X\vee Y)=k-1$, so modularity gives $r(X\cap Y)=1$: a point $p\in X\cap Y$, and $p\ne e_1,e_2$ because $C\setminus\{e_2\}$, $C\setminus\{e_1\}$ are independent.
So $e_1\approx e_2$, and likewise every pair in $C$; then $C$ lies in one $\approx$-class of rank $\le2$, but $r(C)=k-1\ge3$. Contradiction. Circuits of
size $3$ are collinear triples, inside one $\approx$-class; hence every connected component lies inside an $\approx$-class and has rank $\le2$, and
$M$ is the direct sum of its components. ∎

**Proof of R3.** (c)⇒(a): R2 (a planar symmetric polygon and a segment are admissible factors). (a)⇒(b): R1. (b)⇒(c): by Lemma 3.1, (P2) and
uniqueness of generators, $h(\Pi Z)=N(\Pi^2Z)=N(Z)$. Greene's inequality for $M(\Pi Z)$ and for $M(Z)$:
$N(Z)=h(\Pi Z)\ge N(\Pi Z)=h(Z)\ge N(Z)$. So $h(Z)=N(Z)$, $M(Z)$ is modular (Greene), hence (Lemma 3.2) $M(Z)=\bigoplus_jM_j$ with $r(M_j)\le2$.
Since $r(E)=\sum_jr(E_j)$, $\mathbb R^d=\bigoplus_jV_j$, $V_j=\mathrm{span}E_j$, and $Z=\sum_jZ_j$, $Z_j=\sum_{v_i\in E_j}[-v_i,v_i]\subset V_j$ (a segment or a planar
symmetric polygon). A linear map sending orthogonal coordinate blocks onto the $V_j$ exhibits $Z$ as a linear image of $\prod_jZ_j$. ($d=2$ is trivial.) ∎

*Numerical check* (`code_blind_A/zonotope_checks.txt`): all 5671 spanning subsets of size 3–7 of the 13 directions of $\{-1,0,1\}^3$ (random lengths),
and 571 random configurations in $\mathbb R^4$ (incl. 30 forced direct sums), computing $\Pi^2Z$ exactly: (P2) ⇔ $h=N$ ⇔ direct sum of rank $\le2$
pieces, 0 mismatches (691 resp. 230 positives).

## R4 (exclusions in $\mathbb R^3$)
**Status: PROVED** (no extra hypothesis; summands taken centred, by (F5)). Mechanism: at the normal $n$ of the planar face, compare
(α) the face $F(\Pi^2K,n)$, which is generated by $\frac12S_{\Pi K}|_{n^\perp}$ and turns out to be $4|C|R(\Pi K|n^\perp)$ plus explicit atoms, with
(β) the support value $h_{\Pi^2K}(n)=|\Pi K|n^\perp|$, and with
(γ) a direct formula $\Pi K|n^\perp=\Pi K_1|n^\perp+4h_K(n)RC$ for $K=K_1+C$.
(P2) turns (α),(β) into "$\Pi K|n^\perp$ is the homothet $4h_K(n)RC$", and (γ) then forces $\Pi K_1|n^\perp=\{0\}$, impossible when $K_1$ is 3-dimensional.
(For a prism $K_1=I$ is a segment and $\Pi I|n^\perp=\{0\}$: no contradiction, consistent with R2.)

Notation: $C\subset n^\perp$, $G=n^\perp\cap S^2$, $R$ = rotation by $90^\circ$ in $n^\perp$ (any orientation; $RC=R^{-1}C$ as $C=-C$). For a planar body $M$,
$S^{(2)}_M$ = its length (perimeter) measure on the unit circle of its plane. $I=[-aw,aw]$, $|w|=1$, $a>0$. $\mu$ = generating measure of $Z$
(diffuse: $\mu(\nu^\perp)=0$ for all $\nu$); $Z$ is 3-dimensional and strictly convex (F3); $\mu_C$ = generating measure of $C$ (supported on $G$,
atomless because $C$ is strictly convex).

**Lemma 4.1 (shadow boundary).** Let $Y\subset\mathbb R^3$ be a convex body, $\nu\in S^2$, $\pi=\pi_{\nu^\perp}$. Then
$\tau(Y,\nu^\perp\cap S^2)=\Sigma:=\bigcup_{p\in\partial\pi Y}\chi(p)$, $\chi(p)=Y\cap(p+\mathbb R\nu)$; every non-degenerate chord $\chi(p)$ is a segment parallel to $\nu$
contained in a face $F(Y,u)$ with $u\in\nu^\perp$; and the union of the degenerate chords is $\mathcal H^2$-null. Consequently
(a) if no face $F(Y,u)$, $u\in\nu^\perp\cap S^2$, contains a segment parallel to $\nu$, then $S_Y(\nu^\perp\cap S^2)=0$;
(b) if the faces $F(Y,u)$, $u\in\nu^\perp$, containing a segment parallel to $\nu$ are finitely many 2-faces $F(Y,u_1),\dots,F(Y,u_k)$, then
$S_Y|_{\nu^\perp}=\sum_i|F(Y,u_i)|\,\delta_{u_i}$. In particular a strictly convex body has $S_Y(\text{great circle})=0$.
*Proof.* If $u\perp\nu$ is a normal at $x$, then $\langle\pi y,u\rangle=\langle y,u\rangle\le\langle x,u\rangle=\langle\pi x,u\rangle$ for $y\in Y$, so $\pi x\in\partial\pi Y$; conversely a normal
$u\in\nu^\perp$ of $\pi Y$ at $\pi x$ is a normal of $Y$ at $x$, and $\chi(p)\subset F(Y,u)$. Let $\gamma:[0,P)\to\partial\pi Y$ be an arclength parametrisation and
$\Phi(s,z)=\gamma(s)+z\nu$; $\Phi$ is injective and Lipschitz with Jacobian $1$ a.e., so $\mathcal H^2(\Phi(E))=\mathcal L^2(E)$ (area formula). $E=\Phi^{-1}(\Sigma)$
is closed; by Tonelli $\mathcal L^2(E)=\int\mathcal L^1(E_s)\,ds$, and the $s$ with degenerate chord contribute $0$. (a),(b) follow with (F4). ∎

**Lemma 4.2 (segment summand).** For a convex body $M$ and $J=[-bn',bn']$ ($|n'|=1$): $S_{M+J}=S_M+2b\,S^{(2)}_{M|n'^\perp}$ (the last measure
living on $n'^\perp\cap S^2$).
*Proof.* For a polytope $M$: for $u\not\perp n'$, $F(M+J,u)$ is a translate of $F(M,u)$, and on each open hemisphere the whole reverse image is a
single translate; for $u\perp n'$, $|F(M,u)+J|=|F(M,u)|+2b\,\mathrm{length}(F(M,u)|n'^\perp)$ and $\mathrm{length}(F(M,u)|n'^\perp)=S^{(2)}_{M|n'^\perp}(\{u\})$. General $M$:
weak continuity (F4). (Check: cube $+J$ along $e_3$.) ∎

**Lemma 4.3 (planar zonoids).** For a symmetric planar body $M$ and $\lambda\ge0$, $Z^{(2)}(\lambda S^{(2)}_M)=4\lambda RM$.
*Proof.* $\int|\langle x,v\rangle|dS^{(2)}_M(v)=2\,\mathrm{length}(M|\mathbb R Rx)=4h_M(Rx)=4h_{R^{-1}M}(x)$ (2-D Cauchy formula). ∎

**Lemma 4.4 (projection of $\Pi K$ onto the face plane).** Let $K=K_1+C'$, $K_1$ origin-symmetric convex, $C'\subset n^\perp$ symmetric planar. For
$x\in n^\perp$: $h_{\Pi K}(x)=h_{\Pi K_1}(x)+4h_{K_1}(n)h_{C'}(Rx)$, i.e. $\Pi K|n^\perp=\Pi K_1|n^\perp+4h_K(n)\,RC'$.
*Proof.* For unit $x\in n^\perp$, $x^\perp=\mathrm{span}(n,e)$, $e=Rx$, and $C'|x^\perp=[-h_{C'}(e)e,h_{C'}(e)e]$. For a planar body $A$,
$|A+[-ye,ye]|=|A|+2y\,\mathrm{width}_A(e^\perp)$; here the width of $K_1|x^\perp$ in direction $n$ is $2h_{K_1}(n)$. Also $h_K(n)=h_{K_1}(n)$. ∎

**Case A: $K=Z+C+I$ with $I=\{0\}$ or $\langle w,n\rangle\neq0$** (covers $Z+C$ and the transversal position).
(A1) $F(K,\pm n)$ are translates of $C$ ($F(Z,n)$, $F(I,n)$ are points); for $u\ne\pm n$, $F(K,u)$ is a point, or a translate of $I$ (if $u\perp w$).
(A2) For $\nu\in G$, the faces with normal in $\nu^\perp$ containing a segment parallel to $\nu$ are only $F(K,\pm n)$ (translates of $I$ are not
parallel to $\nu\in n^\perp$). Lemma 4.1(b): $S_K|_{\nu^\perp}=|C|(\delta_n+\delta_{-n})$.
(A3) $\rho':=\frac12S_K-\frac{|C|}2(\delta_n+\delta_{-n})\ge0$ (as $S_K(\{\pm n\})=|C|$), $\rho'\ge\frac12S_Z$ (so $L':=Z(\rho')$ is 3-dimensional), and $\rho'(\nu^\perp)=0$
for every $\nu\in G$. So $L:=\Pi K=L'+J$, $J=[-|C|n,|C|n]$, and $F(L',u)$ is a point for all $u\in G$.
(A4) Lemma 4.1(a) for $L'$, $\nu=n$: $S_{L'}(G)=0$. Lemma 4.2: $S_L|_G=2|C|\,S^{(2)}_{L|n^\perp}$ (note $L'|n^\perp=L|n^\perp$).
(A5) Assume (P2): $\Pi L=cK$. By (F3), $\frac12S_L=c\rho_K$, $\rho_K=\mu+\mu_C+\frac a2(\delta_w+\delta_{-w})$; restricted to $G$: $\rho_K|_G=\mu_C$. So
$|C|S^{(2)}_{L|n^\perp}=c\mu_C$, and Lemma 4.3 + planar uniqueness give $4|C|R(L|n^\perp)=cC$, i.e. $L|n^\perp=\frac c{4|C|}RC$.
(A6) $h_{\Pi L}(n)=|L|n^\perp|=\frac{c^2}{16|C|}$ must equal $ch_K(n)$, so $\frac c{4|C|}=4h_K(n)$.
(A7) Lemma 4.4 with $K_1=Z+I$: $L|n^\perp=\Pi(Z+I)|n^\perp+4h_K(n)RC$. With (A5),(A6) and Minkowski cancellation, $\Pi(Z+I)|n^\perp=\{0\}$; but
$\Pi(Z+I)$ is a convex body. Contradiction. ∎

**Case B: $K=Z+C+I$ with $w\in n^\perp$.** Put $C'=C+I\subset n^\perp$, $e$ = unit vector of $n^\perp\cap w^\perp$, so $|C'|=|C|+4ah_C(e)$.
(B1) Lemma 4.2 ($M=Z+C$, segment $I$), Case A for $Z+C$, and additivity of $S^{(2)}$ ($C|w^\perp=[-h_C(e)e,h_C(e)e]$ has
$S^{(2)}=2h_C(e)\delta_{\pm n}$): $\frac12S_K=\frac{|C'|}2\delta_{\pm n}+\rho_0+aS^{(2)}_{Z|w^\perp}$, with $\rho_0$ charging no meridian circle $\nu^\perp$, $\nu\in G$,
and $\rho_0\ge\frac12S_Z$. So $L=\Pi K=J'+L''$, $J'=[-|C'|n,|C'|n]$, $L''=L_0+C''$, $L_0=Z(\rho_0)$, $C''=4aR_w(Z|w^\perp)\subset w^\perp$ (Lemma 4.3 in $w^\perp$),
strictly convex, $|C''|=16a^2|Z|w^\perp|>0$.
(B2) For $u\in G$, $F(L'',u)=F(L_0,u)+F(C'',u)$ is a point unless $u=\pm w$, where it is a translate of $C''$ (which contains segments parallel to
$n\in w^\perp$). Lemma 4.1(b): $S_{L''}|_G=|C''|\delta_{\pm w}$; Lemma 4.2: $\frac12S_L|_G=\frac{|C''|}2\delta_{\pm w}+|C'|S^{(2)}_{L|n^\perp}$.
(B3) (P2) on $G$: $\frac12S_L|_G=c\mu_C+\frac{ca}2\delta_{\pm w}$; generating planar zonoids: $[-|C''|w,|C''|w]+4|C'|R(L|n^\perp)=cC'$.
(B4) Lemma 4.4 ($K_1=Z$): $L|n^\perp=A+tRC'$, $A=\Pi Z|n^\perp$, $t=4h_Z(n)=4h_K(n)$; so $R(L|n^\perp)=RA+tC'$. $A$ is strictly convex
($\Pi Z=Z(\frac12S_Z)$ and $S_Z$ charges no great circle, Lemma 4.1), so its generating measure is atomless; so is $\mu_C$. Comparing atoms at $\pm w$
and atomless parts: $c=4|C'|t+16a|Z|w^\perp|$ and $RA=sC$, $s=\frac{4a|Z|w^\perp|}{|C'|}>0$.
(B5) Then $L|n^\perp=(s+t)RC+tRI$, $|L|n^\perp|=(s+t)^2|C|+(s+t)t\cdot4ah_C(e)$, while (P2) at $n$ requires $|L|n^\perp|=ch_K(n)=\frac{ct}4=(s+t)t|C'|$
$=(s+t)t|C|+(s+t)t\cdot4ah_C(e)$. Hence $(s+t)^2=(s+t)t$, $s=0$. Contradiction. ∎

**Case C: $K=Z+I$.** Lemma 4.2/4.3: $\Pi K=\Pi Z+4aR_w(Z|w^\perp)$; $\Pi Z=Z(\frac12S_Z)$ has a diffuse generating measure (Lemma 4.1) and is $\neq\{0\}$;
$4aR_w(Z|w^\perp)$ is strictly convex planar. If $K$ satisfied (P2), so would $\Pi K$ ($\Pi^2(\Pi K)=\Pi(cK)=c^2\Pi K$), contradicting Case A. ∎
(FP) fails in all cases by R1.

## R5 (bodies of revolution in $\mathbb R^3$)
**Status: PROVED** (uses R1, R4). Axis $e_3$, $SO(2)$ = rotations about $e_3$.

*Part 1.* Let $K$ satisfy (P2) (or (FP), then (P2) by R1). By (F5) $K=Z(\rho)$, and $\rho$ is $SO(2)$-invariant by uniqueness (F3), since
$\Pi$ commutes with rotations. Atoms of an invariant finite measure can only sit at $\pm e_3$. Disintegrating along latitudes, $\rho$ off the poles and
the equator is $\int\lambda_\theta\,d\sigma(\theta)$ ($\lambda_\theta$ uniform on the latitude circle $\theta$); a great circle other than the equator meets each latitude circle in
$\le2$ points, so carries no mass except polar atoms. Hence $\rho=\alpha(\delta_{e_3}+\delta_{-e_3})+\beta\lambda_{\pi/2}+\rho_d$ with $\rho_d$ diffuse, and
$K=[-2\alpha e_3,2\alpha e_3]+\frac{2\beta}\pi B^2+Z(\rho_d)$. If $\rho_d=0$, $K$ is a body only if $\alpha,\beta>0$: a linear image of $B^2\times[-1,1]$. If $\rho_d\ne0$:
$K$ is $Z(\rho_d)$ (strictly convex) or one of $Z+I$, $Z+C$, $Z+C+I$ with $C$ a disc — excluded by R4. ∎

*Part 2 ($T$ diagonal).* Let $\Pi K=TK$, $K$ not an ellipsoid. $G_K=\{A\in GL(3):AK=K\}$ is compact ($0\in\mathrm{int}K$), so it preserves an inner
product $Q$ (Haar averaging); $Q$ is $SO(2)$-invariant, hence $Q=q(x_1^2+x_2^2)+q'x_3^2$, and $D=\mathrm{diag}(\sqrt q,\sqrt q,\sqrt{q'})$ (commuting with
$SO(2)$) gives $DG_KD^{-1}\subset O(3)$. Its identity component is $SO(2)$ or $SO(3)$ (connected closed subgroups of $SO(3)$ containing a circle);
$SO(3)$ would make $DK$ a ball. So $G_K^0=SO(2)$. Since $\Pi K$ is $SO(2)$-invariant, $T^{-1}SO(2)T\subset G_K^0=SO(2)$, hence $T$ normalises
$SO(2)$: $T$ preserves the fixed axis and its orthogonal plane, $T=\mathrm{diag}(T_1,b)$, $T_1R_\phi T_1^{-1}=R_{\pm\phi}$, so $T_1=aU$, $a>0$, $U\in O(2)$.
$K$ is $O(2)\times\{\pm1\}$-invariant (a body of revolution depends only on $(|x'|,x_3)$, and $K=-K$), so $\Pi K=\mathrm{diag}(a,a,|b|)K$. ∎
In fact every admissible $T$ has the form $\mathrm{diag}(aU,b)$. (For ellipsoids of revolution a diagonal $T$ also exists, trivially.)

## R6 (non-strictly-convex fixed points in $\mathbb R^3$)
**Status: PROVED as stated, and slightly sharpened** (the "one atom and one circle" configuration is excluded by R4). Hypotheses exactly as
stated: (FP), $\mu$ with finitely many atoms.

*Decomposition.* $\mu=\mu_a+\mu_c+\mu_d$: $\mu_a$ atomic, atoms $\mathcal A\subset\mathbb RP^2$, $|\mathcal A|=n<\infty$; $\mathcal C$ = great circles $G$ with $(\mu-\mu_a)(G)>0$
(countable: distinct circles meet in an antipodal pair, which is $(\mu-\mu_a)$-null), $\mu_c=\sum_{G\in\mathcal C}(\mu-\mu_a)|_G$; $\mu_d$ charges no great circle.
$T\star$ maps atoms, circle parts and diffuse parts to atoms, circle parts (on $TG$) and diffuse parts. (FP) means $\frac12S_K=T\star\mu$, so
$\tfrac12S_K$ has exactly $n$ atom pairs, exactly $|\mathcal C|$ continuous circles ($T\mathcal C$), and diffuse part $T\star\mu_d$.

*Facts about $S_K$.* (F3),(F4): atoms of $S_K$ = normals of 2-faces; $F(K,u)$ is 2-dimensional iff $u^\perp\in\mathcal C\cup\mathcal L(\mathcal A)$ ($\mathcal L(\mathcal A)$ = great circles
through $\ge2$ atoms). 1-dimensional faces are translates of $I_a=[-2m_aa,2m_aa]$ ($a\in\mathcal A$). By Lemma 4.1, continuous mass of $S_K$ on $\nu^\perp$
needs 1-dimensional faces parallel to $\nu$, so $\nu\in\mathcal A$; for $a\in\mathcal A$, Lemma 4.2 with $K=K'_a+I_a$ gives that the continuous part of
$S_K|_{a^\perp}$ is that of $4m_aS^{(2)}_{K'_a|a^\perp}$, non-zero iff $K'_a|a^\perp$ is not a polygon, iff $\mu-m_a\delta_{\pm a}$ is not concentrated on finitely many
great circles through $a$. ($K'_a$ planar would make $K$ a prism.) Let $\mathcal A'$ be the set of such $a$. Diffuse part: by
$S(Z(m_1),Z(m_2))=4n_\#(|v\times v'|m_1\otimes m_2)$ (§R7), two distinct circles $G,G'\in\mathcal C$ give a non-zero diffuse summand of $S_K$.

*Constraints from (FP).* (i) $|\mathcal C\cup\mathcal L(\mathcal A)|=n$ (so $|\mathcal C|\le n$); (ii) $|\mathcal A'|=|\mathcal C|$; (iii) $\mu_d=0\Rightarrow|\mathcal C|\le1$.
*Case $\mu_d=0$.* $|\mathcal C|=0$: $K$ is a zonotope; R3 gives a linear image of $P\times I$ or $I\times I\times I$ — a prism. $|\mathcal C|=1$, $\mathcal C=\{G\}$: $\mathcal A'$ is the set of atoms off $G$,
so by (ii) exactly one atom $p\notin G$ and $K=Z(\mu|_G)+I_p$ — a linear image of a prism $C\times I$.
*Case $\mu_d\ne0$.* Then $\mathcal A'=\mathcal A$, so $|\mathcal C|=n$. If $n=0$, $\mu=\mu_d$ and $K$ is strictly convex. If $n\ge1$: exactly $n$ continuous circles, and
(i) gives (P) *every line through two atoms is in $\mathcal C$*. Applying the same to the image configuration ($T\mathcal A$ = poles of $\mathcal C$, $T\mathcal C$ = polars of $\mathcal A$;
the line through the poles of $G,G'$ is the polar of $G\cap G'$) gives the dual (L) *every intersection of two circles of $\mathcal C$ is an atom*.
Enumeration: if $\mathcal A$ is not collinear, de Bruijn–Erdős (equality case; projective planes excluded over $\mathbb R$ by Sylvester–Gallai) and
$|\mathcal L(\mathcal A)|\le n$ force a near-pencil with $\mathcal C=\mathcal L(\mathcal A)$. If $\mathcal A\subset\ell$ and $n\ge2$: $\ell\in\mathcal C$, and by (L) the other $n-1$ circles pass through
one common atom $a_0\in\ell$. If $n=1$: one atom, one circle — **excluded by R4** ($K=Z(\mu_d)+Z(\mu_c)+I_a$, $Z(\mu_c)$ strictly convex planar).

*What is proved.* Under (FP) with finitely many atoms: $K$ is strictly convex, or a linear image of $C\times I$, or $\mu_d\ne0$ and
$|\mathcal A|=|\mathcal C|=n\ge2$ in one of: (α) $n$ collinear atoms on $\ell\in\mathcal C$, all circles through one atom; (β) a near-pencil ($n\ge3$, circles = its
$n$ lines). Not proved: that (α),(β) are impossible. Also open: infinitely many atoms.

## R7 (linearisation at the cylinder)
**Status: PROVED** with $L$ as derived below. The statement defines $L$ only implicitly, so I give it explicitly. Numerically $r(L)=\sqrt2$:
the lower bound is sharp and the upper bound is not.

(7.1) $S(Z(m_1),Z(m_2))=4\,n_\#\big(|v\times v'|\,m_1(dv)\,m_2(dv')\big)$, $n=\frac{v\times v'}{|v\times v'|}$. Proof: for zonotopes each facet in a plane $H$ has
area $4\sum_{i<j,\ v_i,v_j\in H}|v_i\times v_j|$, which is the formula; then use polarisation and weak continuity.
(7.2) $K_0=Z(m_0)$, $m_0=\frac\pi2\lambda_{\rm eq}+\frac12\delta_{\pm e_3}$, and $T_0^{-1}\Pi K_0=K_0$ (R2). In $\frac12S_{K_\varepsilon}=\frac12S_{K_0}+\varepsilon S(K_0,Z(m))+O(\varepsilon^2)$, the measure
$\frac12S_{K_0}$ has no diffuse part. The $\delta_{\pm e_3}$ part of $S(K_0,Z(m))$ lives on the equator. The remaining part,
$2\pi n_\#(|v\times v'|\lambda_{\rm eq}\otimes m)$, is diffuse. So the first-order diffuse part is $\varepsilon Lm$ with
$Lm=T_0^{-1}\star[2\pi n_\#(|v\times v'|\lambda_{\rm eq}\otimes m)]$. It does not change if $T_0$ is replaced by any $T_\varepsilon=T_0+O(\varepsilon)$.
(7.3) Kernel. Write $\lambda_\alpha$ for the uniform measure on latitude $\alpha$ (even version) and put $x=|\tan\alpha|$. Then
$L\lambda_\alpha=\int_0^{2\pi}w(x,\psi)\,\lambda_{\Theta}\,d\psi$, where $w=\sqrt{\frac{1/16+x^2\sin^2\psi/\pi^2}{1+x^2}}$ and $|\tan\Theta|=\frac{\pi}{4x|\sin\psi|}$.
Derivation: $|v\times v'|^2=\cos^2\alpha+\sin^2\alpha\sin^2\psi$ and $|\cot\theta_n|=x|\sin\psi|$; also $T_0^{-1}\star\lambda_\theta=N(\theta)\lambda_{\theta'}$ with
$N=\sqrt{\sin^2\theta/16+\cos^2\theta/\pi^2}$ and $\tan\theta'=\frac\pi4\tan\theta$. Cross-check: the curvature formula $S(B^2,Z)=\frac12\rho_1^Z\,d\theta\,d\phi$ agrees to $<10^{-3}$ (binning error)
(`code_blind_A/R7_operator.txt`).
(7.4) Upper bound. $w\le\frac14$ because $\sin^2\psi/\pi^2<1/16$. Hence $\|L\lambda_\alpha\|\le\frac\pi2$ and $r(L)\le\|L\|\le\pi/2$. Also $w\ge|\sin\psi|/\pi$, so
$\|Lm\|\ge\frac4\pi\|m\|$ for every $m\ge0$; in particular $Lm=m$ has no solution $m\ge0$, $m\ne0$.
(7.5) Lower bound. Use $w\ge\frac1{4\sqrt{1+x^2}}$ at odd steps and $w\ge\frac{|\sin\psi|}\pi$ at even steps. This gives
$\|L^{2k}\lambda_{\alpha_0}\|\ge2^k\,\mathbb E\prod_{i<k}(1+x_{2i}^2)^{-1/2}$, where $\log x_{2i}=\log x_0+S_i$. Here $S_i$ is a random walk with i.i.d. steps
$\log|\sin\psi_{\rm odd}|-\log|\sin\psi_{\rm even}|$, with $\psi_{\rm odd}$ uniform and $\psi_{\rm even}\sim\frac{|\sin\psi|}4d\psi$. The mean step is $-\log2-(\log2-1)=1-2\log2<0$.
By the strong law of large numbers $\Sigma=\sum_ie^{2S_i}<\infty$ a.s., so the expectation is $\ge\mathbb E\,e^{-x_0^2\Sigma/2}>0$ uniformly in $k$. Hence $r(L)\ge\sqrt2$. ∎
(7.6) Numerics (`R7_two_step*.txt`). $\sup(L^*)^{2k}1/\sup(L^*)^{2k-2}1$ falls to $2.0058$ at $2k=40$, and truncated Perron roots are $\le1.351$.
Both are consistent with $r(L)=\sqrt2$ exactly. The constant test function does not give $\le\sqrt2$, since $\sup(L^*)^21=2.128$. The phrase "repels" is a
first-order heuristic, not a statement about fixed points.

## Summary and discrepancies
| | status | note |
|---|---|---|
| R1 | proved | $c=\vert\Pi K\vert/\vert K\vert$ confirmed |
| R2 | proved | constants for $C\times[-h,h]$ confirmed ($\Pi^2=16h\vert C\vert K$) |
| R3 | proved | Greene's theorem + Sylvester–Gallai; (b)⇒(c) uses counting only |
| R4 | proved | mechanism: face of $\Pi^2K$ and $h_{\Pi^2K}$ at $n$ vs Lemma 4.4 |
| R5 | proved | every admissible $T$ is $\mathrm{diag}(aU,b)$ |
| R6 | proved, sharpened | one atom + one circle excluded by R4; dual incidence condition (L) |
| R7 | proved (explicit $L$) | numerically $r(L)=\sqrt2$; $\Vert Lm\Vert\ge\frac4\pi\Vert m\Vert$ for $m\ge0$ |

Discrepancies and remarks (none of them invalidates a statement):
1. R6 lists "one atom and one circle" as a surviving configuration, but R4 rules it out.
2. R7 does not define $L$ explicitly; the operator in (7.2)–(7.3) is the natural one. Its numerical spectral radius is $\sqrt2$, so the upper bound $\pi/2$ is not sharp.
3. R5: "$T$ may be taken diagonal" is true in a stronger form: every $T$ has the form $\mathrm{diag}(aU,b)$ when $K$ is not an ellipsoid.
   For ellipsoids of revolution some diagonal $T$ also exists.
4. Setting line: solutions of (FP)/(P2) are origin-symmetric themselves, not merely translates (F5). This matters in R4 for non-centred $C$ or $I$,
   where (P2) fails trivially.
5. Cited results that I did not re-derive: Greene 1970 (equality case: modular), de Bruijn–Erdős 1948, Sylvester–Gallai, uniqueness of the
   even generating measure, Schneider Thms 1.7.2, 4.2.1, 7.2.1.
