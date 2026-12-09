# Constructor A — fixed points of the projection body operator (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

Mechanisms: (1) bodies of revolution; (2) local structure near the cylinder/prisms/cube; (3) zonoids via generating
measures (atoms, mass on great circles, diffuse part), including a matroid proof of Weil's theorem; (4) numerics.
Notation as in `NOTE.md` §2. Tags: [proved] (complete proof written here, unaudited), [conditional on X], [numerical],
[failed], [heuristic]. Novelty: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches in §7).

## Summary

- **(FP) ⇒ (P2)** [proved, Prop. 1.5]: if $\Pi K=TK$ then $\Pi^2K=\frac{|\Pi K|}{|K|}K$ (equality case of Schneider's class
  reduction, since Petty's functional is affine invariant). So the fixed points modulo $GL(d)$ are a subclass of the
  solutions of $\Pi^2K=cK$. Elementary consequence of a KNOWN inequality; the implication itself not found stated.
- **Products** [proved, Prop. 1.1–1.4]: $\Pi(K_1\times K_2)=|K_2|\Pi K_1\times|K_1|\Pi K_2$. Hence linear images of products of
  segments, planar symmetric bodies and balls solve (FP) and (P2) (for (P2) one needs $c=|\Pi K|/|K|$). The prism formula is
  $\Pi(C\times[-h,h])=(4hR_{90}C)\times[-|C|,|C|]$: the constant is $4$, not $2$ as in the task's sketch (checked numerically
  to $4\cdot10^{-16}$). KNOWN in substance ("Weil bodies", Saroglou 2015; elementary).
- **Weil's theorem via matroids** [proved, Thm 2.2]: for zonotopes, hence for polytopes, in every dimension, (FP) ⇔ (P2) ⇔
  linear image of a product of segments and planar symmetric polygons. The proof uses Greene's theorem (#hyperplanes ≥ #points,
  with equality iff the lattice of flats is modular) and Sylvester–Gallai. The result is KNOWN (Weil 1971); this proof is
  NEW AS FAR AS WE CAN TELL (Weil's paper not accessed).
- **$\mathbb R^3$, non-strictly-convex fixed points** [proved, Thm 3.3]: let $\Pi K=TK$, and suppose the generating measure
  of $K$ has finitely many atoms. Then $K$ is strictly convex, or a linear image of a prism $C\times I$, or of an explicit
  "mixed" type. Mixed means a nonzero diffuse part plus a self-dual configuration of $n$ atoms and $n$ great circles carrying
  continuous mass. NEW AS FAR AS WE CAN TELL.
- **Exclusion of the one-atom and atom-free mixed types** [proved, Thm 3.5, Cor. 3.6]: (P2), and hence (FP), has no solution of the form
  $Z+C$, $Z+I$ or $Z+C+I$, for any position of the segment $I$. Here $Z\ne\{0\}$ is a strictly convex zonoid, $C$ a strictly
  convex planar body and $I$ a segment. The proof evaluates $h_{\Pi^2K}$ at the normal of the planar face and uses mixed areas.
  NEW AS FAR AS WE CAN TELL.
- **Bodies of revolution in $\mathbb R^3$** [proved, Thm 4.1]: every body of revolution solving (P2), in particular every
  solution of (FP), is a cylinder $B^2\times I$ (up to linear maps) or strictly convex. NEW AS FAR AS WE CAN TELL. Within
  strictly convex bodies of revolution: [numerical] only the ellipsoids were found (13 iterated orbits all converge to the ball;
  6 damped Newton searches all return the ball).
- **Cylinder, linearisation** [proved bounds, Prop. 4.2; numerical value]: within bodies of revolution, the linearised
  normalised $\Pi$-map at the cylinder, in the direction of a small strictly convex summand, has growth rate
  $r\in[\sqrt2,\pi/2]$ [proved]. The lower bound comes from a pole↔equator 2-cycle that multiplies mass by $2$. Numerically
  $r\approx1.4144$ (extrapolated), consistent with $r=\sqrt2$ [numerical]. So the cylinder repels small strictly convex
  summands. NEW AS FAR AS WE CAN TELL.
- **Cube** [proved at first order, §5]: the first variation of $\Pi$ at the cube is supported on the three coordinate great
  circles. The tangent space of fixed points contains the tangent spaces of the three prism families through the cube. Whether
  non-prism fixed points branch off the cube is decided at second order (a nonlinear eigenvalue condition) [heuristic, open].
- **Smallest missing lemma** (§8): **Lemma S** — a strictly convex zonoid of revolution $Z\subset\mathbb R^3$ with
  $\Pi Z=\mathrm{diag}(a,a,b)Z$ is an ellipsoid. With Thm 4.1, Lemma S would classify all bodies of revolution: only ellipsoids
  and cylinders. Also open (Lemma M): the mixed configurations $[\mathrm{col}_n]$, $[\mathrm{np}_n]$ of Thm 3.3 with $n\ge2$ atoms.

## 0. Standing facts on zonoids (all classical; references: R. Schneider, *Convex Bodies: the Brunn–Minkowski Theory*, 2nd ed.,
CUP 2014, §§1.7, 3.5, 5.3; Schneider–Weil, *Zonoids and related topics*, 1983)

- (Z1) **Generating measure.** An origin-symmetric zonoid $Z\subset\mathbb R^d$ has a unique even finite Borel measure $\mu=\mu_Z$
  on $S^{d-1}$ with $h_Z(u)=\int|\langle u,v\rangle|\,d\mu(v)$ (uniqueness = injectivity of the cosine transform on even measures,
  Schneider Thm 3.5.4). Write $Z=Z(\mu)$. $Z(\mu+\mu')=Z(\mu)+Z(\mu')$. A segment $[-tp,tp]$ ($|p|=1$) is $Z(\frac t2(\delta_p+\delta_{-p}))$;
  a disc of radius $r$ in the plane $e_3^\perp$ is $Z(\frac{r}{4}\lambda_E)$, $\lambda_E$ = arc length on the equator $E$.
- (Z2) **Cauchy.** $\Pi K=Z(\frac12S_K)$. Every solution of (FP) or (P2) is (a translate of) a zonoid. From now on $K=Z(\mu)$ is
  origin-symmetric.
- (Z3) **Linear images.** $TZ(\mu)=Z(T\star\mu)$, $(T\star\mu)(f)=\int f(Tv/|Tv|)\,|Tv|\,d\mu(v)$, since $h_{TZ}(u)=h_Z(T^tu)$.
- (Z4) **$\Pi$ of a zonoid.** $h_{\Pi Z(\mu)}(u)=\frac{2^{d-1}}{(d-1)!}\int\cdots\int|\det(v_1,\dots,v_{d-1},u)|\,d\mu(v_1)\cdots d\mu(v_{d-1})$.
  Proof: for $\mu=\sum_i|a_i|\delta_{a_i/|a_i|}$ (zonotope $\sum[-a_i,a_i]$) this is the volume formula
  $\mathrm{vol}_{d-1}(\sum[-b_i,b_i])=2^{d-1}\sum_{|J|=d-1}|\det b_J|$ applied to $b_i=a_i|u^\perp$ (ordered tuples count each $J$
  $(d-1)!$ times; repeated indices give $0$); both sides are weakly continuous in $\mu$ and $\Pi$ is Hausdorff continuous.
  In $\mathbb R^3$: **$\Pi Z(\mu)=Z(\nu)$ with $\nu=2\,\Phi_\#(|v\times w|\,\mu\otimes\mu)$**, $\Phi(v,w)=(v\times w)/|v\times w|$.
  For a planar zonoid $C=Z(\rho)$ ($\rho$ on a great circle): $|C|=2\iint|v\times w|\,d\rho\,d\rho$.
- (Z5) **Faces.** $h_{F(Z,u)}=h_Z'(u;\cdot)$ (Schneider Thm 1.7.2); differentiating under the integral,
  $F(Z(\mu),u)=x_u+Z(\mu|_{u^\perp})$ for some vector $x_u$. In $\mathbb R^3$ therefore: $\dim F(K,u)=2$ iff $\mu|_{u^\perp}$ is not
  concentrated on one antipodal pair; and $K$ is strictly convex iff $\mu(u^\perp)=0$ for all $u$.
- (Z6) **Mixed areas** (plane): $V(\cdot,\cdot)$ is symmetric, Minkowski-additive, monotone, $\ge0$, $V(A,A)=|A|$,
  $V(MA,MB)=|\det M|V(A,B)$, $|A+B|=|A|+2V(A,B)+|B|$. For a segment $\sigma=[-c,c]w$: $2V(A,\sigma)=2c\cdot w_A(w^\perp)$, where
  $w_A(w^\perp)=2h_A(w^\perp)$ is the width of $A$ in the direction $w^\perp$.
- (Z7) **Minkowski's first inequality** $V(K[d-1],L)^d\ge|K|^{d-1}|L|$, with equality iff $K,L$ are homothetic; and the symmetry
  $V(K[d-1],\Pi L)=V(L[d-1],\Pi K)$ (Fubini in the Cauchy formula).

## 1. Products, the known family, and (FP) ⇒ (P2)

**Proposition 1.1 (product formula) [proved].** Let $K_i\subset\mathbb R^{d_i}$ be convex bodies ($d_i\ge1$) and $K=K_1\times K_2$. Then
$\Pi K=(|K_2|\,\Pi K_1)\times(|K_1|\,\Pi K_2)$, where $\Pi$ on the right is taken in $\mathbb R^{d_i}$ and, for $d_i=1$, $\Pi[-a,a]=[-1,1]$.

*Proof.* Up to an $\mathcal H^{d-1}$-null set, $\partial K=(\partial K_1\times\mathrm{int}K_2)\cup(\mathrm{int}K_1\times\partial K_2)$. The outer normal at
$(x_1,x_2)\in\partial K_1\times\mathrm{int}K_2$ is $(n_1(x_1),0)$, and symmetrically. Hence $S_K=|K_2|\,\iota_{1\#}S_{K_1}+|K_1|\,\iota_{2\#}S_{K_2}$,
with $\iota_i:S^{d_i-1}\hookrightarrow S^{d-1}$ (for $d_i=1$, $S_{K_i}=\delta_1+\delta_{-1}$). By Cauchy,
$h_{\Pi K}(u_1,u_2)=|K_2|\frac12\int|\langle u_1,v_1\rangle|dS_{K_1}+|K_1|\frac12\int|\langle u_2,v_2\rangle|dS_{K_2}=|K_2|h_{\Pi K_1}(u_1)+|K_1|h_{\Pi K_2}(u_2)$.
This is the support function of the product. $\square$

**Corollary 1.2 (prisms) [proved].** For a planar centrally symmetric $C$, $h_{\Pi C}(u)=|C|u^\perp|_1=2h_C(Ru)$ ($R$ = rotation by
$90^\circ$), so $\Pi C=2RC$. Therefore $\Pi(C\times[-h,h])=(4hRC)\times[-|C|,|C|]=\mathrm{diag}(4hR,\ |C|/h)\,(C\times[-h,h])$.
For the unit cube this gives $4Q$, as it should. (The task's formula $|C||u_3|+2h_C(Ru')$ has the lateral factor $2$; the correct
one is $4$, because the lateral faces have height $2$. Check: `code_A/zonotope_checks.py`, relative error $4.5\cdot10^{-16}$.)

**Proposition 1.3 [proved].** (i) If $\Pi^2K=cK$, then $c=|\Pi K|/|K|$. (ii) $\Pi^2(TK)=|\det T|^{d-2}\,T\,\Pi^2K$ for $T\in GL(d)$, so the
class (P2) is $GL(d)$-invariant (as is (FP)). (iii) If $\Pi K_i=T_iK_i$ ($i=1,2$), then $\Pi(K_1\times K_2)=\mathrm{diag}(|K_2|T_1,|K_1|T_2)(K_1\times K_2)$.
(iv) If $\Pi^2K_i=c_iK_i$, then $\Pi^2(K_1\times K_2)=c(K_1\times K_2)$ with $c=|\Pi(K_1\times K_2)|/|K_1\times K_2|$.

*Proof.* (i) By (Z7) with $L=\Pi K$: $c|K|=V(K[d-1],\Pi^2K)=V(\Pi K[d-1],\Pi K)=|\Pi K|$. (ii) $\Pi(TK)=|\det T|T^{-t}\Pi K$, applied
twice. (iii) Prop. 1.1. (iv) Apply Prop. 1.1 twice, with $A=|K_2|\Pi K_1$, $B=|K_1|\Pi K_2$:
$\Pi^2K=(|B|\Pi A)\times(|A|\Pi B)=(\alpha_1K_1)\times(\alpha_2K_2)$, where $\alpha_1=|K_1|^{d_2}|\Pi K_2||K_2|^{d_1-1}c_1$ and
$\alpha_2=|K_2|^{d_1}|\Pi K_1||K_1|^{d_2-1}c_2$. Then $\alpha_1/\alpha_2=\frac{c_1|K_1|/|\Pi K_1|}{c_2|K_2|/|\Pi K_2|}=1$ by (i). $\square$

**Corollary 1.4 [proved; KNOWN in substance].** Every linear image of a product $K_1\times\dots\times K_m$ in which each factor is a
segment, a planar centrally symmetric convex body, a Euclidean ball $B^k$ ($k\ge3$), or more generally any lower-dimensional
solution, solves (FP) and (P2). (Saroglou, Adv. Appl. Math. 2015, arXiv:1409.4347, §1, calls the products of symmetric bodies of
dimension 1 and 2 "Weil bodies", and the 3-dimensional ones "symmetric cylinders".) In $\mathbb R^3$ the known solutions are thus the
ellipsoids and the linear images of prisms $C\times I$ (Conjecture C3 of `NOTE.md`).

**Proposition 1.5 ((FP) ⇒ (P2)) [proved].** If $\Pi K=TK$ for some $T\in GL(d)$, then $\Pi^2K=\frac{|\Pi K|}{|K|}K$. In particular
$T^{-t}T$ maps $K$ onto a dilate of $K$.

*Proof.* Let $P(L)=|\Pi L|/|L|^{d-1}$. $P$ is $GL(d)$-invariant, because $|\Pi(TL)|=|\det T|^{d-1}|\Pi L|$. Schneider's class reduction:
by (Z7), $|\Pi K|=V(\Pi K[d-1],\Pi K)=V(K[d-1],\Pi^2K)\ge|K|^{(d-1)/d}|\Pi^2K|^{1/d}$, i.e. $P(\Pi K)\le P(K)$, with equality iff
$\Pi^2K$ is homothetic to $K$. Under (FP), $P(\Pi K)=P(TK)=P(K)$, so $\Pi^2K=cK+x$. Both bodies are origin-symmetric ($K$ is a
symmetric zonoid by (Z2)), so $x=0$. Then $c=|\Pi K|/|K|$ by Prop. 1.3(i). Finally $\Pi^2K=\Pi(TK)=|\det T|T^{-t}TK$. $\square$

*Remark.* The converse (P2) ⇒ (FP) is open; it holds for zonotopes (Thm 2.2) and for bodies of revolution if Lemma S holds.

## 2. Weil's theorem through matroid theory (all $d\ge2$)

Let $Z=\sum_{i=1}^N[-a_i,a_i]\subset\mathbb R^d$ be a full-dimensional zonotope with pairwise non-parallel generators (merge any
parallel ones). Let $\mathcal A=\{[a_i]\}\subset\mathbb{RP}^{d-1}$ ($N$ points), and let $\mathcal H(\mathcal A)$ be the set of linear
hyperplanes spanned by subsets of $\{a_i\}$. These are the hyperplanes of the simple matroid $M(\mathcal A)$ of rank $d$.

**Lemma 2.1 [proved].** $\Pi Z=\sum_{H\in\mathcal H(\mathcal A)}w_H[-n_H,n_H]$, with $n_H$ a unit normal of $H$ and
$w_H=2^{d-1}\sum\{|\det(a_J,n_H)|:\ |J|=d-1,\ \mathrm{span}\,a_J=H\}>0$. The generator directions of $\Pi Z$ are therefore exactly the
$|\mathcal H(\mathcal A)|$ pairwise non-parallel normals $n_H$.

*Proof.* (Z4) gives $h_{\Pi Z}(u)=2^{d-1}\sum_{|J|=d-1}|\det(a_J,u)|$. For dependent $J$ the term vanishes. For independent $J$ with
$\mathrm{span}\,a_J=H$, $u\mapsto\det(a_J,u)$ is linear and vanishes on $H$, so it equals $\pm|\det(a_J,n_H)|\langle n_H,u\rangle$.
Grouping the $J$ by $H$ gives the formula. $\square$

**Theorem 2.2 (Weil 1971; new proof) [proved].** For a full-dimensional zonotope $Z\subset\mathbb R^d$ the following are equivalent:
(a) $\Pi Z=TZ$ for some $T\in GL(d)$; (b) $\Pi^2Z=cZ$; (c) $Z$ is a linear image of a product of segments and planar centrally
symmetric polygons. Since a polytope solving (FP) or (P2) equals a dilate or linear image of a projection body, it is a zonotope.
Hence the same classification holds for polytopes.

*Proof.* (c)⇒(a),(b): Prop. 1.3. (a)⇒(b): Prop. 1.5; we use only (b). By (Z1), (Z3) and Lemma 2.1, the generator directions of
$\Pi^2Z$ are the normals of the hyperplanes of $\mathcal B=\{[n_H]\}$, which spans because $\Pi Z$ is full-dimensional. Those of $cZ$
are $\mathcal A$. Hence $|\mathcal H(\mathcal B)|=N$.

*Greene's theorem* (C. Greene, J. Combin. Theory 9 (1970) 357–364; for real points also Motzkin 1951 and Basterfield–Kelly,
Proc. Cambridge Philos. Soc. 64 (1968) 585–588; statements as recalled, not re-checked): in a finite geometric lattice of rank
$\ge2$, the number of hyperplanes is at least the number of points, with equality iff the lattice is modular. Applying it twice:
$N=|\mathcal H(\mathcal B)|\ge|\mathcal B|=|\mathcal H(\mathcal A)|\ge|\mathcal A|=N$. So $|\mathcal H(\mathcal A)|=|\mathcal A|$, and the lattice of
flats of $M(\mathcal A)$ is modular.

A modular geometric lattice is a direct product of connected ones. Each connected factor is a point, a line (rank 2), or a projective
geometry of rank $\ge3$ (Birkhoff; Veblen–Young). A projective geometry of rank $\ge3$ has a projective plane as a rank-3 flat. If
$M(\mathcal A)$ had one, its points would be a finite non-collinear set in a real projective plane in which every line spanned by two of
the points contains at least $3$ of them. Sylvester–Gallai forbids this. So every connected component $\mathcal A_k$ has rank $\le2$.

For a vector matroid, $M=M_1\oplus M_2$ means $r(E_1)+r(E_2)=r(E)$. Hence the spans $V_k$ of the components form a direct sum
$\mathbb R^d=\bigoplus_kV_k$, $\dim V_k\in\{1,2\}$, and $Z=\sum_kZ_k$ with $Z_k=\sum_{a_i\in V_k}[-a_i,a_i]\subset V_k$ a segment or a
planar symmetric polygon. A linear map taking the $V_k$ to coordinate subspaces turns the sum into a product. $\square$

*Remarks.*
- In $\mathbb R^3$ the equality case is de Bruijn–Erdős: $N$ points determine $N$ lines iff they form a near-pencil. The
  near-pencil is exactly the generator configuration of a prism.
- The iteration counts in `code_A/zonotope_checks.json` illustrate this. Under $\Pi$ the number of generator directions is constant
  for the cube ($3$) and a hexagonal prism ($4$), and grows for the rhombic dodecahedron ($4\to6\to7$), a generic zonotope
  ($5\to10\to20$) and "prism + one extra generator" ($5\to6\to7$). [numerical illustration]
- Novelty: the result is KNOWN (W. Weil, *Über die Projektionenkörper konvexer Polytope*, Arch. Math. 22 (1971) 664–672, as
  stated in SZ17 §1 and MSY25 §9.2; we did not access Weil's paper). The matroid route (Greene + Sylvester–Gallai) is NEW AS FAR
  AS WE CAN TELL. Its natural extension is the incidence analysis of §3.

## 3. $\mathbb R^3$: atoms, lines and the diffuse part

Let $\mu$ be an even finite measure on $S^2$ (we identify $\pm v$ and speak of projective points and lines, i.e. great circles).

- $\mathcal A(\mu)$ = set of atoms $[p]$, with masses $m_p=\mu(\{\pm p\})$.
- $\mu_c=\mu-\mu_a$ = non-atomic part.
- $\mathcal R(\mu)$ = set of **rich lines**: great circles $\ell$ such that $\mu|_\ell$ is not carried by one antipodal pair. By (Z5)
  these are the lines whose poles are normals of 2-dimensional faces of $Z(\mu)$.
- $\mathcal L_c(\mu)=\{\ell:\ \mu_c(\ell)>0\}\subset\mathcal R(\mu)$.
- $\mu_\ell=\mu_c|_{\bigcup\mathcal L_c}$ and $\mu_d=\mu_c-\mu_\ell$. Then $\mu_d$ gives zero mass to every great circle (**diffuse part**),
  and $\mu=\mu_a+\mu_\ell+\mu_d$.

**Lemma 3.1 [proved].** Let $\nu=2\Phi_\#(|v\times w|\mu\otimes\mu)$ be the generating measure of $\Pi Z(\mu)$ (Z4).
1. $\nu(\{\pm n\})=|Z(\mu|_{n^\perp})|$. Hence $\mathcal A(\nu)=\{\text{poles of }\ell\in\mathcal R(\mu)\}$; and $\mathcal R(\mu)$, $\mathcal A(\mu)$, $\mathcal L_c(\mu)$
   are countable.
2. Let $m=z^\perp$ be a line. If $[z]\notin\mathcal A(\mu)$, then $\nu|_m$ is purely atomic. If $[z]\in\mathcal A(\mu)$, the non-atomic part of
   $\nu|_m$ is $4m_z\,(\pi_z)_\#\big(|z\times w|\,\mu|_{S^2\setminus U_z}(dw)\big)$, where $\pi_z(w)=\frac{z\times w}{|z\times w|}$ and $U_z$ is
   the union of the rich lines through $z$. Consequently
   $\mathcal L_c(\nu)=\{z^\perp:\ [z]\in\mathcal A(\mu),\ \mu(S^2\setminus U_z)>0\}$.
3. If $\ell_1\ne\ell_2\in\mathcal L_c(\mu)$, then $\nu_d\ge2\Phi_\#(|v\times w|(\mu_c|_{\ell_1}\otimes\mu_c|_{\ell_2}+\mu_c|_{\ell_2}\otimes\mu_c|_{\ell_1}))\ne0$.
4. If $\mu_d\neq0$, then $\nu_d\ne0$.

*Proof.* (1) $\Phi(v,w)=\pm n$ iff $v,w\in n^\perp$ are independent. By (Z4) the mass is $2\iint_{n^\perp\times n^\perp}|v\times w|=|Z(\mu|_{n^\perp})|$,
which is positive iff $n^\perp$ is rich. A finite measure has countably many atoms; $\mathcal A(\mu)\subset$ atoms; and each
$\ell\in\mathcal L_c$ is rich.

(2) $\Phi(v,w)\in m$ iff $z\in\mathrm{span}(v,w)$. Split $\mu\otimes\mu$ on this set according to whether $v$ or $w$ equals $\pm z$.
- If $v,w\neq\pm z$, the pair $(v,w)$ lies on the line $L=\mathrm{span}(z,v)$. Pairs on a fixed line $L$ map to the single point
  pole$(L)$. Only countably many $L$ carry $\mu\otimes\mu$-mass of the set $\{v,w\in L\}$, namely the rich ones. So this part is
  atomic, supported on the poles of rich lines through $z$.
- If $v=\pm z$ (mass $m_z$) and $w$ is arbitrary, the image is $\pi_z(w)$, with weight $|z\times w|$. The part of $w$ on a rich
  line through $z$ maps to its pole (atomic). The rest is the stated measure. It is non-atomic: $\pi_z^{-1}(y)$ is a line $\ell'$
  through $z$ minus $\{\pm z\}$; if $\ell'$ is not rich, then $\mu|_{\ell'}$ is carried by $\pm z$ (an atom on $\ell'$), so
  $\mu(\ell'\setminus\{\pm z\})=0$. The factor $4=2\cdot2$ counts $(v,w)$ and $(w,v)$.

(3) Let $\rho=\mu_c|_{\ell_1}\otimes\mu_c|_{\ell_2}$ and fix a line $m=z^\perp$. For $v\in\ell_1$ with $v\ne\pm z$ and $v\notin\ell_2$, the
set $\{w\in\ell_2:\ z\in\mathrm{span}(v,w)\}=\ell_2\cap\mathrm{span}(v,z)$ is one antipodal pair, which is $\mu_c$-null. The excluded $v$ form
a $\mu_c$-null set. By Fubini, $\Phi_\#(|v\times w|\rho)$ charges no line, and its mass $\iint|v\times w|\,d\rho>0$. A measure
$\le\nu$ that charges no line is $\le\nu_d$, because $\nu_a+\nu_\ell$ is carried by a countable union of lines.

(4) The same argument applies to $\mu_d\otimes\mu_d$: for fixed $v\ne\pm z$, $\{w:\ z\in\mathrm{span}(v,w)\}$ is the great circle
$\mathrm{span}(v,z)\cap S^2$, which is $\mu_d$-null. $\square$

**Lemma 3.2 [proved].** $T\star$ maps atoms to atoms, measures carried by a line $\ell$ to measures carried by $T\ell$, and diffuse
measures to diffuse measures. Hence under (FP) ($\nu=T\star\mu$): $\mathcal A(\nu)=T\mathcal A(\mu)$, $\mathcal R(\nu)=T\mathcal R(\mu)$,
$\mathcal L_c(\nu)=T\mathcal L_c(\mu)$, $\nu_d=T\star\mu_d$. In particular, by Lemma 3.1(1), $|\mathcal A(\mu)|=|\mathcal R(\mu)|$.
*Proof.* $(T\star\mu)(S^2\cap P)=\int_{T^{-1}P}|Tv|\,d\mu$ for every plane $P$. $\square$

**Theorem 3.3 (trichotomy) [proved].** Let $K=Z(\mu)\subset\mathbb R^3$ satisfy $\Pi K=TK$, with $\mathcal A(\mu)$ finite. Then exactly one
of the following holds.
- (a) $K$ is strictly convex ($\mu=\mu_d$).
- (b) $\mu_d=0$, and $K$ is a linear image of a prism $C\times I$; the cube is the case where $C$ is a parallelogram.
- (c) $\mu_d\ne0$ and $n:=|\mathcal A(\mu)|\ge1$. Then $|\mathcal L_c(\mu)|=n$, $\mathcal R(\mu)=\mathcal L_c(\mu)$, every line spanned by two atoms
  carries continuous mass, and the incidence structure (atoms, $\mathcal L_c$) is one of:
  - $[1_\perp]$ / $[1_\parallel]$: one atom $p$ and one line $\ell$, with $p\notin\ell$ / $p\in\ell$;
  - $[\mathrm{col}_n]$, $n\ge2$: the atoms lie on one line $L\in\mathcal L_c$, and all $n$ lines of $\mathcal L_c$ pass through one atom $z_*\in L$;
  - $[\mathrm{np}_n]$, $n\ge3$: the atoms form a near-pencil ($n-1$ on a line, plus one off it), and $\mathcal L_c$ is the set of the $n$
    lines they span.

*Proof.* A line containing two atoms is rich, and a rich line without continuous mass contains $\ge2$ atoms. So
$\mathcal A=\emptyset=\mathcal L_c$ forces $\mathcal R=\emptyset$, i.e. $\mu=\mu_d$, which is (a).

*Case $\mu_d=0$, not (a).* By Lemma 3.1(3), two lines in $\mathcal L_c(\mu)$ would give $\nu_d\ne0=T\star\mu_d$, so $|\mathcal L_c(\mu)|\le1$.
- If $\mathcal L_c=\emptyset$, $K$ is a zonotope, and Thm 2.2 gives (b).
- If $\mathcal L_c=\{\ell_0\}$, use Lemma 3.1(2).
  - For an atom $z\in\ell_0$: $U_z\supset\ell_0\cup\bigcup_{q\in\mathcal A}(z\vee q)$, which carries all of $\mu=\mu_a+\mu_c|_{\ell_0}$; so
    $z^\perp\notin\mathcal L_c(\nu)$.
  - For an atom $z\notin\ell_0$: $U_z\cap\ell_0$ is countable and $\mu_c|_{\ell_0}$ is non-atomic; so $z^\perp\in\mathcal L_c(\nu)$.
  - Hence $1=|\mathcal L_c(\mu)|=|\mathcal L_c(\nu)|=|\mathcal A\setminus\ell_0|$, say $\mathcal A\setminus\ell_0=\{p\}$. Then
    $K=Z(\mu|_{\ell_0})+m_p[-p,p]$, a planar body plus a transversal segment, i.e. a linear image of a prism.

*Case $\mu_d\ne0$, not (a).* For every atom $z$, $\mu_d(S^2\setminus U_z)=\mu_d(S^2)>0$, because $U_z$ is a countable union of
lines. So Lemma 3.1(2) gives $\mathcal L_c(\nu)=\{z^\perp:z\in\mathcal A(\mu)\}$, and $|\mathcal L_c(\mu)|=|\mathcal L_c(\nu)|=|\mathcal A(\mu)|=n$
(Lemma 3.2). If $n=0$ then $\mathcal L_c=\emptyset$, which is (a); so $n\ge1$.

By Lemma 3.2, $|\mathcal R(\mu)|=n=|\mathcal L_c(\mu)|$ and $\mathcal L_c\subset\mathcal R$, so $\mathcal R=\mathcal L_c$: every line spanned by two atoms
carries continuous mass.
- $n=1$ gives $[1_\perp]$ or $[1_\parallel]$.
- Let $n\ge2$.
  - If the atoms are not collinear, de Bruijn–Erdős says they span $\ge n$ lines, with equality iff they form a near-pencil. Since
    all spanned lines lie in $\mathcal L_c$, which has $n$ elements, we get $[\mathrm{np}_n]$ (the case $n=3$ is a triangle, a
    degenerate near-pencil).
  - If the atoms are collinear on $L$, then $L\in\mathcal L_c$. $T$ maps atoms to atoms, $\mathcal A(\nu)=\{\mathrm{pole}(\ell):\ell\in\mathcal R(\mu)\}$
    (Lemma 3.1(1)), and $T$ maps $\mathcal L_c(\mu)$ onto $\mathcal L_c(\nu)=\{z^\perp:z\in\mathcal A(\mu)\}$, preserving incidence. Since all
    $n$ atoms of $\mu$ lie on $L$, all $n$ atoms of $\nu$ lie on the line $TL\in\mathcal L_c(\nu)$; say $TL=z_*^\perp$.
  - Thus $\mathrm{pole}(\ell)\in z_*^\perp$, i.e. $z_*\in\ell$, for every $\ell\in\mathcal R(\mu)=\mathcal L_c(\mu)$. This is $[\mathrm{col}_n]$
    ($z_*\in L$ because $L\in\mathcal L_c$). $\square$

*Remarks.*
- In case $[1_\perp]$/$[1_\parallel]$, $K=Z+C+I$ with $Z=Z(\mu_d)$ strictly convex, $C=Z(\mu_c|_\ell)$ a strictly convex planar body
  (an atom-free measure on a circle generates a strictly convex disc-like zonoid), and $I=m_p[-p,p]$, transversal or parallel to
  the plane of $C$. Both are excluded by Thm 3.5 below.
- Conversely, the configurations $[\mathrm{col}_n]$ and $[\mathrm{np}_n]$ are self-dual: under polarity (point $z\mapsto$ line $z^\perp$) they
  are mapped to configurations of the same type. So incidence counting alone cannot exclude them; this is Lemma M of §8.
- The method extends to countably many atoms, provided the counting $|\mathcal A|=|\mathcal R|$ is replaced by the bijection
  $T:\mathcal A(\mu)\to\mathrm{poles}(\mathcal R(\mu))$. We have not carried this out [open].

**Theorem 3.5 (exclusions by evaluation at a face normal) [proved].** Let $Z\ne\{0\}$ be a strictly convex zonoid (diffuse
generating measure), $C$ a strictly convex centrally symmetric planar body, and $I=s[-p,p]$ a segment, $s>0$. None of the
following satisfies $\Pi^2K=cK$, and hence (Prop. 1.5) none satisfies $\Pi K=TK$:
- (i) $K=Z+C$;
- (ii) $K=Z+I$;
- (iii) $K=Z+C+I$ with $p\notin\mathrm{span}\,C$;
- (iv) $K=Z+C+I$ with $p\in\mathrm{span}\,C$.

*Notation.* By $GL$-invariance, $\mathrm{span}\,C=E=e_3^\perp$; in (ii),(iii) $p=e_3$; in (iv) $p=e_1$. Put $\eta=h_Z(e_3)>0$, $X|E$ =
orthogonal projection, and let $J$ be the rotation by $90^\circ$ in $E$ (for symmetric sets $JA=J^{-1}A$). Two facts are used
repeatedly.
- Since $\mu_Z$ charges no great circle, $Z$ and $\Pi Z$ are full-dimensional, so $(\Pi Z)|E\ne\{0\}$.
- For $u\in E$ and a horizontal segment $\sigma$ along $Ju$ of half-length $\gamma$:
  $|(Z+\sigma)|u^\perp|=|Z|u^\perp|+4\gamma\eta$ (Z6). The width of $Z|u^\perp$ in the direction $e_3$ is $2\eta$.

*Proof of (i).*
- Structure (Lemma 3.1). $\mu=\mu_Z+\mu_C$. The only rich line is $E$, giving the atom $\nu(\{\pm e_3\})=|C|$. There are no line
  parts (no atoms in $\mu$). The rest is diffuse (Lemma 3.1(3),(4) arguments). So $\Pi K=W+I'$ with $I'=|C|[-e_3,e_3]$ and $W$
  strictly convex.
- Applying the lemma again: $\Pi^2K=W''+C''$ with $C''=4|C|\,J(W|E)$ (the line part from the atom $e_3$ paired with $W$) and $W''$
  diffuse.
- By uniqueness of the generating measure and of its decomposition, $\Pi^2K=cK$ gives $C''=cC$, i.e. $W|E=\kappa JC$ with
  $\kappa=\frac{c}{4|C|}$.
- Evaluate at $e_3$: $c\eta=h_{cK}(e_3)=h_{\Pi^2K}(e_3)=|\Pi K|E|=|W|E|=\kappa^2|C|=\frac{c^2}{16|C|}$. Hence $c=16|C|\eta$ and
  $\kappa=4\eta$.
- Direct computation, for $u\in E$: $h_W(u)=h_{\Pi K}(u)-h_{I'}(u)=|K|u^\perp|-0=|Z|u^\perp|+4\eta h_C(Ju)$. So
  $W|E=(\Pi Z)|E+4\eta JC$.
- Then $(\Pi Z)|E+4\eta JC=4\eta JC$, and the cancellation law gives $(\Pi Z)|E=\{0\}$. Contradiction.

*Proof of (ii).* $\mu=\mu_Z+\frac s2(\delta_{e_3}+\delta_{-e_3})$. There are no rich lines, hence no atoms in $\nu$. The line part on $E$ is
$C'=4sJ(Z|E)$, strictly convex. So $\Pi K=W+C'$ with $W\ne\{0\}$ strictly convex. If $\Pi^2K=cK$, then
$\Pi^2(\Pi K)=\Pi(cK)=c^2\Pi K$, so $\Pi K$ is a (P2) solution of type (i). Contradiction.

*Proof of (iii).*
- Structure. The only rich line is $E$ (atom $|C|$ at $e_3$). The atom $e_3$ (mass $s$) lies on no rich line, and pairs with
  $\mu_Z+\mu_C$ into the line part $C'=4sJ(Z|E+C)$ on $E$. The rest is diffuse. So $\Pi K=W+C'+I'$ with $I'=|C|[-e_3,e_3]$; this is the
  same type as $K$.
- Again $\Pi^2K=W''+C''+I''$ with $C''=4|C|\,J(W|E+C')$. Matching line parts: $W|E+C'=\kappa JC$ with $\kappa=c/(4|C|)$.
- Evaluate at $e_3$: $c(\eta+s)=|\Pi K|E|=|W|E+C'|=\kappa^2|C|$. Hence $\kappa=4(\eta+s)$.
- Direct computation, for $u\in E$. In $u^\perp=\mathrm{span}(Ju,e_3)$ the set $C|u^\perp+I$ is a rectangle with half-sides $\gamma=h_C(Ju)$
  and $s$. So $|K|u^\perp|=|Z|u^\perp|+4\eta\gamma+4sh_Z(Ju)+4s\gamma$, and
  $h_W(u)=|K|u^\perp|-h_{C'}(u)=|K|u^\perp|-4s(h_Z(Ju)+h_C(Ju))=|Z|u^\perp|+4\eta h_C(Ju)$.
- Hence $W|E+C'=(\Pi Z)|E+4sJ(Z|E)+4(\eta+s)JC=4(\eta+s)JC$. Cancellation gives $(\Pi Z)|E=\{0\}$. Contradiction.

*Proof of (iv).*
- Structure. $E$ is the only rich line; it carries $\mu_C$ and the atom $e_1$, giving the atom $\nu(\{\pm e_3\})=|C+I|$. The atom
  $e_1$ pairs with $\mu_Z$ (the pairs with $\mu_C$ stay on the rich line $E\ni e_1$ and go to the atom). This gives the line part
  $G=4s\,J_1(Z|e_1^\perp)$ on $e_1^\perp$, where $J_1$ is the rotation by $90^\circ$ in $e_1^\perp$. The rest is diffuse.
- So $\Pi K=W+G+I'$, with $I'=|C+I|[-e_3,e_3]$ parallel to the plane $e_1^\perp$ of $G$: the same type as $K$.
- Next, $\Pi^2K=W''+C''+I''$. The line part on $E$ comes from the atom $e_3$ (mass $|C+I|$) paired with $W$ only, since
  $e_1^\perp\ni e_3$ is rich: $C''=4|C+I|J(W|E)$. Matching gives $W|E=\kappa JC$ with $\kappa=\frac{c}{4|C+I|}$.
- Evaluate at $e_3$. $G\subset\mathrm{span}(e_2,e_3)$ and $h_G(e_2)=4sh_Z(e_3)=4s\eta$, so $G|E=[-4s\eta,4s\eta]e_2$. By (Z6),
  $c\eta=|\Pi K|E|=|W|E+G|E|=\kappa^2|C|+16s\eta\,\kappa\,h_C(e_2)$.
- With $c=4\kappa|C+I|$ and $|C+I|=|C|+4sh_C(e_2)$ this gives $4\eta|C|=\kappa|C|$, i.e. $\kappa=4\eta$.
- Direct computation, for $u=(u_1,u_2,0)$. $C|u^\perp+I|u^\perp$ is a segment along $Ju$ of half-length
  $h_C(Ju)+s|\langle e_1,Ju\rangle|=h_C(Ju)+s|u_2|$, and $h_G(u)=4s\eta|u_2|$. So
  $h_W(u)=|Z|u^\perp|+4\eta(h_C(Ju)+s|u_2|)-4s\eta|u_2|=|Z|u^\perp|+4\eta h_C(Ju)$.
- Hence $(\Pi Z)|E+4\eta JC=4\eta JC$, so $(\Pi Z)|E=\{0\}$. Contradiction. $\square$

**Corollary 3.6 [proved].** Let $K\subset\mathbb R^3$ satisfy $\Pi K=TK$, and suppose its generating measure has finitely many atoms. Then
$K$ is strictly convex, or a linear image of a prism, or of type $[\mathrm{col}_n]$ ($n\ge2$) or $[\mathrm{np}_n]$ ($n\ge3$) of Thm 3.3.
(Thm 3.3 combined with Thm 3.5(iii),(iv).)

*Remarks.*
- The mechanism behind Thm 3.5: at the normal $e$ of a 2-face, $h_{\Pi^2K}(e)=|\Pi K|e^\perp|$. Matching the 2-face of $\Pi^2K$ with
  normal $e$ pins down $(\Pi K)|e^\perp$ up to a dilation, and the evaluation then fixes the dilation. The diffuse part $Z$
  contributes the extra summand $(\Pi Z)|e^\perp$, which cannot be cancelled.
- For the types $[\mathrm{col}_n]$, $[\mathrm{np}_n]$ the same computation involves several faces and several segment directions
  at once. We did not finish it (Lemma M, §8).
- Fixed points with infinitely many atoms (countably many segment summands plus diffuse and line parts) are not covered.

## 4. Bodies of revolution in $\mathbb R^3$ (mechanism 1)

Let $K$ be invariant under the rotations about $e_3$. Its generating measure $\mu$ is then rotation invariant, so:
- atoms can only sit at $\pm e_3$ (any other atom would have a whole orbit of atoms of equal mass);
- $\mathcal L_c\subset\{E\}$ (an uncountable family of great circles of equal positive $\mu_c$-mass, pairwise meeting in $\mu_c$-null sets, is
  impossible).

Hence $\mu=\frac A2(\delta_{e_3}+\delta_{-e_3})+\frac{B}{2\pi}\lambda_E+\mu_d$: a segment $A[-e_3,e_3]$, a disc of radius $2B/\pi$ in $E$, and a
diffuse rotation-invariant part $\mu_d$. The latter is described by its polar-angle distribution $m$ on $(0,\pi/2)$ (antipodes
folded).

**Theorem 4.1 [proved].** If a body of revolution $K\subset\mathbb R^3$ satisfies $\Pi^2K=cK$, or $\Pi K=TK$, then either $K$ is a linear
image of the cylinder $B^2\times[-1,1]$, or $K$ is strictly convex.

*Proof.* If $\mu_d=0$, then $K=A[-e_3,e_3]+\frac{2B}{\pi}(B^2\times\{0\})$ is a cylinder ($A,B>0$, since $K$ is a body). If $\mu_d\ne0$ and
$(A,B)\ne(0,0)$, then $K$ is of type (i), (ii) or (iii) of Thm 3.5, with $C$ a disc. These are excluded. (FP) reduces to (P2) by
Prop. 1.5. $\square$

*Remarks.*
- Mielke-Sulz (arXiv:2609.13517) prove Petty's projection inequality for bodies of revolution, with equality cases. That gives
  the minimisers of $P$ within the class (ellipsoids); it does not classify the critical points. By the class reduction (Prop. 1.5)
  every (P2) solution is a fixed point of the map $K\mapsto\Pi K$ on $P$-level sets. It is not a critical point of $P$ in any
  obvious sense, so their result does not settle Lemma S.
- **Normal form of $T$ [proved].** If $K$ is a body of revolution but not an ellipsoid and $\Pi K=TK$, we may take
  $T=\mathrm{diag}(a,a,b)$.
  - After a map $\mathrm{diag}(\alpha,\alpha,\beta)$ the John ellipsoid of $K$ is a ball, so $\mathrm{Sym}(K)\subset O(3)$ and
    $\mathrm{Sym}(K)\supseteq SO(2)_{e_3}$.
  - $\mathrm{Sym}(K)\not\supseteq SO(3)$ (otherwise $K$ is a ball), so $\mathrm{Sym}(K)$ fixes the axis. $\Pi K$ is rotation invariant too,
    and $T^{-1}SO(2)_{e_3}T\subset\mathrm{Sym}(K)$ is a connected 1-dimensional compact subgroup, hence equal to $SO(2)_{e_3}$.
  - So $T$ normalises $SO(2)_{e_3}$, i.e. $T=\mathrm{diag}(aR,b)$ with $R\in O(2)$, and $RK=K$.
- **Reduced equation.** For strictly convex $K=Z(m)$ the remaining problem is the one-function equation
  $$\mathrm{diag}(a,a,b)\star m \;=\; Q(m):=\text{polar distribution of }2\Phi_\#(|v\times w|\,m\otimes m),\qquad(\star)$$
  with $h_{Z(m)}(\psi)=\int k(\psi,\theta)\,dm(\theta)$. Here $k(\psi,\theta)=\frac2\pi\big[\sqrt{\beta^2-\alpha^2}+\alpha\arcsin\frac\alpha\beta\big]$ if
  $|\alpha|<\beta$ and $k=|\alpha|$ otherwise, with $\alpha=\cos\psi\cos\theta$, $\beta=\sin\psi\sin\theta$ (the azimuthal average of
  $|\langle u,v\rangle|$). Ellipsoids solve $(\star)$. Lemma S (§8) asks that they be the only solutions.

**Proposition 4.2 (the cylinder repels strictly convex summands) [proved bounds; numerical value].**
- Setup. Take $K_\varepsilon=B^2\times[-1,1]+\varepsilon Z(m)$ with $m\ge0$ diffuse. We have $\Pi(B^2\times[-1,1])=T_0(B^2\times[-1,1])$ with
  $T_0=\mathrm{diag}(4,4,\pi)$. To first order in $\varepsilon$, the diffuse part of the generating measure of $T_0^{-1}\Pi K_\varepsilon$ is
  $\varepsilon\,Lm$. Here $Lm=T_0^{-1}\star\big[4\cdot\frac{\pi}{2}\cdot\Phi_\#(|v\times w|\,\bar\lambda_E\otimes m)\big]$, $\bar\lambda_E$ the uniform
  probability on $E$; the other first-order terms change only the atom and the equatorial part.
- [proved] $L$ is a positive operator with column sums
  $L^*1(\theta)=\int_0^{2\pi}\sqrt{\cos^2\theta/16+\sin^2\theta\sin^2\varphi/\pi^2}\,d\varphi$. As a function of $t=\sin^2\theta$ this is concave
  with negative derivative at $t=0$, so it decreases from $\pi/2$ ($\theta=0$) to $4/\pi$ ($\theta=\pi/2$). Since
  $\|L^n\|=\sup_\theta(L^*)^n1(\theta)$ on finite measures, $(4/\pi)^n\le\|L^n\|\le(\pi/2)^n$. In particular $r(L)>1$: under the
  normalised iteration $K\mapsto T^{-1}\Pi K$ a small strictly convex summand of a cylinder grows relative to the cylinder.
- [proved] $r(L)\ge\sqrt2$. Mass at $\theta=0$ (the pole) is mapped by $L$ onto $\theta=\pi/2$ (directions $v\times e_3\in E$),
  multiplied by $L^*1(0)=\pi/2$. Mass at $\theta=\pi/2$ is mapped onto the pole ($v\times w=\pm|v\times w|e_3$ for $v,w\in E$),
  multiplied by $L^*1(\pi/2)=4/\pi$. The kernel $\theta\mapsto L\delta_\theta$ is weakly continuous on $[0,\pi/2]$. By induction every
  $(L^*)^k1$ is continuous, and $(L^*)^{2n}1(\theta)\to(\frac\pi2\cdot\frac4\pi)^n=2^n$ as $\theta\to0$. So $\|L^{2n}\|\ge2^n$.
  Hence $r(L)\in[\sqrt2,\pi/2]$.
- [numerical] Perron eigenvalue of the discretised $L$ (`code_A/cyl_linear.py`): $1.41731$, $1.41587$, $1.41522$ at
  $N=60,120,200$ polar cells. Richardson extrapolation in $1/N$ gives $\approx1.4144$. The Perron eigenvector concentrates in the
  first polar cell more and more as $N$ grows; it rides the pole↔equator 2-cycle. This suggests $r(L)=\sqrt2$, with the top
  of the spectrum non-isolated (no genuine eigenvector in the limit). The second discrete eigenvalue is $\approx1.32$.
- This is dynamical information. The classification statement (cylinder + strictly convex summand is never a solution) is
  Thm 3.5/4.1.

## 5. Near the cube (mechanism 2)

Let $Q=[-1,1]^3$, $\mu_Q=\sum_i\frac12(\delta_{e_i}+\delta_{-e_i})$, $\Pi Q=4Q$. Perturb $\mu=\mu_Q+\varepsilon\mu_1+\varepsilon^2\mu_2+\dots$ ($\mu_1$
signed, with negative part on the atoms) and $T=4(g+\varepsilon T_1+\dots)$ with $g\in\mathrm{Sym}(Q)$.

- **First variation [proved].** By Lemma 3.1(2) with $m_{e_i}=1$, $\delta\nu=4\sum_i(\pi_{e_i})_\#(|e_i\times w|\,\mu_1(dw))$. It is supported
  on the three coordinate circles $E_i=e_i^\perp$. On $E_3$ its non-atomic part is $4R_{90}(\mu_1|_{E_3})^c$: for $w\in E_3$,
  $\pi_{e_3}(w)=R_{90}w$, and the pairs with $e_1,e_2$ go to atoms.
- **First-order kernel [proved, formal].** Matching with $T\star\mu$ at order $\varepsilon$ ($T_1$ only moves and reweights the atoms of
  $\mu_Q$) forces $\mu_1$ to live on $\bigcup E_i$ plus atoms, with $R_{90}(\mu_1|_{E_{gi}})^c=g\star(\mu_1|_{E_i})^c$.
  - For $g$ = the rotation by $90^\circ$ about $e_3$, every non-atomic $\mu_1$ on $E_3$ is allowed. This is the tangent space of the
    prism family $C\times[-1,1]$ through $Q$.
  - For $g=\mathrm{id}$, $90^\circ$-invariant non-atomic measures on all three circles are allowed simultaneously. These directions are
    not tangent to any known family.
- **Second order [heuristic].** If $\mu_1$ has continuous parts on two different circles, Lemma 3.1(3) creates a diffuse part
  $X\ne0$ at order $\varepsilon^2$, which forces $\mu_{2,d}=\frac14g^{-1}\star X$. At order $\varepsilon^2$ the line parts on the $E_i$
  must then satisfy $(R_{90}-g\star)\mu_2|_{E_i}=-(\pi_{e_i})_\#(|e_i\times w|\mu_{2,d})+(T_1\text{-terms})$.
  - The operator $R_{90}-g\star$ has the $90^\circ$-invariant measures as cokernel. Solvability is a quadratic condition on $\mu_1$
    (the $90^\circ$-average of the right side must vanish), which generically fails.
  - Expected picture (not proved): fixed points near the cube, in the Hausdorff metric, are exactly the linear images of prisms,
    i.e. the cube is isolated modulo the three prism families. A rigorous version needs an implicit-function argument in a space
    of measures where $\Pi$ is not smooth. We did not attempt it.

## 6. Numerics (mechanism 4) — details in `code_A/README.md`

All runs use bodies of revolution described by (segment mass $A$, equator mass $B$, polar distribution $m$ on $N$ cells), and the
exact pair formula (Z4) discretised in azimuth. Settings: `nice -n 10`, 2 threads.

| experiment | result | tag |
|---|---|---|
| sanity: $\Pi B^3$, $\Pi(B^2\times[-1,1])$ | $h\approx\pi$ (error $\le3\cdot10^{-4}$); the cylinder maps to $(1,\pi/2,0)$ with $(a,b)=(4,\pi)$ exactly | [numerical] |
| normalised iteration $K\mapsto T^{-1}\Pi K$, 13 starts, 40 steps: ball–cylinder mixtures $t\in\{0.02,0.1,0.3,0.6,0.9\}$, ball+disc, ball+segment, cylinder$+10^{-3}$ball, 3 random smooth, spindle, lens | all converge to the ball; $\max|h-1|$ reaches the discretisation floor $\approx1.2\cdot10^{-4}$; the singular fraction $(A+B)/\text{mass}\to0$; the near-cylinder start first moves away from the cylinder, then converges | [numerical] |
| damped least squares for zeros of $\log F(m)-\log m$ ($N=60$), 6 random starts up to a factor $e^{\pm3}$ from the ball | all return the discrete ball (residual $\sim2\cdot10^{-14}$, distance to ball $\sim4\cdot10^{-13}$) | [numerical] |
| first attempt: undamped Newton–Krylov ($N=80$) | overflow (NaN); replaced by the damped solver | [failed] |
| linearisation at the cylinder | Perron eigenvalue $1.4152$ ($N=200$), extrapolated $\approx1.4144$; consistent with $r(L)=\sqrt2$ | [numerical] |
| zonotopes: generator-direction counts under $\Pi$ | constant exactly for prisms/cube, strictly increasing otherwise | [numerical illustration of Thm 2.2] |
| prism formula with constant $4$ | relative error $4.5\cdot10^{-16}$ | [numerical check of Cor. 1.2] |

The numerics support Lemma S (only ellipsoids among strictly convex bodies of revolution), and show that the ball attracts all
tested bodies of revolution under the normalised iteration. In particular they found no non-ellipsoidal strictly convex fixed
point. This is evidence only: the search is confined to bodies of revolution and to discretisations with $N\le200$.

## 7. Literature and novelty

Searches: arXiv listing API and full-text fetches of the papers below; abstracts and introductions read for the rest. The
references are those of `NOTE.md` §3.

- Weil 1971 (polytopes): KNOWN classification; not accessed, statement taken from SZ17 §1 and MSY25 §9.2.
- Saroglou–Zvavitch (JFA 2017, arXiv:1511.03381); Ivaki (2017/2018); Ortega-Moreno–Schuster (2021, arXiv:2112.03729,
  iterations of Minkowski valuations near the ball): local rigidity of ellipsoids only. SZ17 §1 states that no other description
  of the fixed points is known.
- Saroglou (Adv. Appl. Math. 2015, arXiv:1409.4347): for zonoids in $\mathbb R^3$, $\Pi^2K\subseteq 8V(K)K$, with equality only for
  "symmetric cylinders" (linear images of prisms). Also $P(K)\le8$ for 3-dimensional zonoids and a reverse inclusion for symmetric
  bodies. These are extremal statements, not classifications of fixed points. They contain the product examples ("Weil bodies").
- Mielke-Sulz (arXiv:2609.13517): Petty's projection inequality, with equality cases, for bodies of revolution. It cites
  Weil/Ivaki/OMS for $\Pi^2K=cK$ but does not classify.
- Milman–Shabelman–Yehudayoff (2025) §9.2: confirms openness. Gardner's 2026 update (Problem 4.4 of *Geometric Tomography*):
  as quoted on the problem sheet, it lists only local results. Lutwak's survey: not separately accessed.
- Brauner–Ortega-Moreno (arXiv:2302.11973), Lin–Xing (arXiv:2605.25666, $L_p$ analogues), and an unrefereed 2026 preprint on
  fixed points of the polar projection operator and its square: related operators, no classification for $\Pi$.
- Matroid side: Greene 1970, Basterfield–Kelly 1968, de Bruijn–Erdős 1948, Sylvester–Gallai. We found no use of these in
  connection with projection bodies.

| result | label |
|---|---|
| Prop. 1.1–1.4 products, prism constant 4 | KNOWN in substance (Weil bodies; Saroglou 2015) — elementary |
| Prop. 1.5 (FP) ⇒ (P2) | elementary from Schneider's class reduction (KNOWN); implication not found stated — NEW AS FAR AS WE CAN TELL (minor) |
| Thm 2.2 Weil via Greene's theorem | result KNOWN (Weil 1971); proof NEW AS FAR AS WE CAN TELL |
| Lemmas 3.1–3.2, Thm 3.3 (trichotomy), Thm 3.5, Cor. 3.6 | NEW AS FAR AS WE CAN TELL |
| Thm 4.1 (bodies of revolution: cylinder or strictly convex) | NEW AS FAR AS WE CAN TELL |
| Prop. 4.2 (cylinder repels; $r(L)\in[\sqrt2,\pi/2]$) | NEW AS FAR AS WE CAN TELL |
| §5 cube first variation | NEW AS FAR AS WE CAN TELL (formal); second order heuristic |

## 8. Smallest missing lemma

**Lemma S (strictly convex bodies of revolution).** If $Z\subset\mathbb R^3$ is a strictly convex zonoid of revolution and
$\Pi Z=\mathrm{diag}(a,a,b)Z$, then $Z$ is an ellipsoid. Equivalently, the only positive diffuse solutions of the one-variable equation
$(\star)$ of §4 are the generating measures of ellipsoids.

With Thm 4.1 and the normal form of $T$, Lemma S gives [conditional on Lemma S]: the bodies of revolution in $\mathbb R^3$ solving
(FP) are exactly the ellipsoids of revolution and the cylinders. This is the d = 3 revolution case of Conjecture C3. The same holds
for (P2) if Lemma S is proved in the form $\Pi^2Z=cZ$. Evidence: §6 (no other solutions found; the ball attracts everything tested).
Possible routes:
- a maximum principle for $(\star)$ at the extreme polar angles: the pole↔equator 2-cycle of §4 controls the singular
  directions;
- a monotone quantity along $K\mapsto T^{-1}\Pi K$ within the class, stronger than Petty's $P$, whose equality case in the
  class reduction gives exactly (P2).

**Lemma M (mixed configurations, $\mathbb R^3$).** No $K=Z+\sum_{\ell\in\mathcal L_c}C_\ell+\sum_{p\in\mathcal A}I_p$ of type $[\mathrm{col}_n]$
($n\ge2$) or $[\mathrm{np}_n]$ ($n\ge3$) satisfies (P2). Given Cor. 3.6, Lemma M implies [conditional on Lemma M]: every
non-strictly-convex (FP) solution in $\mathbb R^3$ with finitely many atoms is a linear image of a prism. That is the
non-smooth half of Conjecture C3 for these bodies. The evaluation method of Thm 3.5 is the natural tool; each case needs the
2-face structure of $\Pi K$ and $\Pi^2K$ to be tracked through several faces.

Beyond both lemmas, the core difficulty stays the general strictly convex case (no symmetry): show that a strictly convex $K$ with
$\Pi^2K=cK$ is an ellipsoid. Only local versions are known (SZ17, Ivaki, OMS21).

