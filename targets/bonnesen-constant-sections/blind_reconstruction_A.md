# Blind reconstruction A — `bonnesen-constant-sections` (N110)

**Level reached: 1.**

Files read: `targets/ROLES.md`, `targets/bonnesen-constant-sections/blind_statements_A.md`, and
`problems/N110-constant-maximal-sections-together-with-constant/problem.tex` up to "Our progress". I did not open
`constructor_A.md`, `NOTE.md`, any audit file, or any other code folder, so I made no comparison with the written proof. The
verdicts below come from the independent reconstruction alone. Code and outputs are in `code_blind_A/` (run at `nice -n 10`, with at most 2 threads).

## Summary of verdicts

| | verdict | extra hypotheses / precise reading |
|---|---|---|
| R1 | **[proved]** | None. The proof uses only the consequence (W) of $M_K=P_K$ (see below). $d\ge3$ is used only in the last step; for $d=2$ the same argument gives exactly "constant width". |
| R2 | **[proved]** | None. Uses R1, Brunn's theorem, Funk's (or Aleksandrov's) uniqueness theorem, and the classification of finite subgroups of $O(3)$. |
| R3 | **[proved]** | None. Only $\Vert f\Vert_{C^2}\le\varepsilon\le\varepsilon_0$ is used, and the $O(\varepsilon^3)$ constant is absolute. The "consequently" clause is proved in the reading of §3.6, where condition (ii) is $R\psi_{\rm e}=c-\tfrac12R(\varphi_{\rm o}^2)+\tfrac12T(\varphi_{\rm o})$. |
| R4 | **[proved]** | None. $V_\varphi\in\bigoplus_{j\le 2L,\ j\ \rm even}H_j$ and $\pi_{2L}V_\varphi=\kappa_L\,\pi_{2L}(\varphi_L^2)$, where $\kappa_L=2\pi L^2\big(P_{2L-2}(0)-P_{L-1}(0)^2\big)=\frac{2\pi L^2}{16^{a}}\big[\binom{4a}{2a}-\binom{2a}{a}^2\big]>0$ for $L=2a+1\ge3$; also $\pi_{2L}(Y^2)\ne0$ for every $0\ne Y\in H_L$. |
| R5 | **[proved]** | None. $\varepsilon_L$ is obtained by contradiction and is not explicit. |
| R6 | **[proved]** | Normalization made explicit: $h_{K_\varepsilon}-1\perp H_0\oplus H_1$, i.e. mean width $2$ and Steiner point at $0$. "Real-analytic such family" is read as real-analytic in $\varepsilon$, as a $C^3(S^2)$-valued map on an interval containing $0$, and satisfying the hypotheses of R6. |

Dependencies: R2 relies on R1; R5 and R6 rely on R3 and R4.

---

## 0. Notation, conventions, standard facts

$B^d$ is the unit ball, $h_K(x)=\max_{y\in K}\langle x,y\rangle$, $F(K,v)=\{y\in K:\langle y,v\rangle=h_K(v)\}$,
$H_{u,t}=\{x:\langle x,u\rangle=t\}$, $\pi_u$ is the orthogonal projection onto $u^\perp$, and $DK=K+(-K)$. A *convex body* is a compact convex
set with interior points. On $S^2$: $C_u=S^2\cap u^\perp$ with arc length $ds$ ($|C_u|=2\pi$). For $v\in C_u$,
$\partial_uf(v)=\langle\nabla_Sf(v),u\rangle$ ($u$ is tangent to $S^2$ at $v$ and normal to $C_u$), and
$\partial_\tau f(v)=\langle\nabla_Sf(v),\tau\rangle$ with $\tau$ the unit tangent of $C_u$ at $v$. $\pi_j$ is the $L^2$-orthogonal projection onto $H_j$.
For $f$ on $S^2$ let $\bar f(x)=f(x/|x|)$; then $\nabla_Sf(v)=\nabla\bar f(v)$ for $v\in S^2$. Put
$$\Vert f\Vert_{C^2}:=\max\{\sup_{S^2}|f|,\ \sup_{S^2}|\nabla\bar f|,\ \sup_{S^2}\Vert\nabla^2\bar f\Vert_{\rm op}\}$$
(this is equivalent to any standard $C^2$ norm up to absolute constants, and $\Vert f\Vert_{C^2}\le C\Vert f\Vert_{C^3}$). For a unit-speed great circle $\gamma$ and $F=f\circ\gamma$
this gives $|F|,|F'|\le\Vert f\Vert_{C^2}$ and $|F''|\le2\Vert f\Vert_{C^2}$. If $\tau$ is a unit vector orthogonal to the plane of $\gamma$, then
$\alpha\mapsto\langle\nabla\bar f(\gamma(\alpha)),\tau\rangle$ is $\Vert f\Vert_{C^2}$-Lipschitz.

**(F1) Faces.** $F(A+B,v)=F(A,v)+F(B,v)$, because $\langle a+b,v\rangle\le h_A(v)+h_B(v)$ with equality iff both terms are extremal. Also
$F(-K,v)=-F(K,-v)$. $h_K$ is differentiable at $v\neq0$ iff $F(K,v)$ is a single point $x$, and then $\nabla h_K(v)=x$
[Schneider, *Convex Bodies*, 2nd ed., §1.7, Cor. 1.7.3]. For convex functions on $\mathbb R^d$, differentiability at a point is Fréchet
differentiability [Rockafellar, *Convex Analysis*, Thm 25.2].

**(F2) $C^2$ support functions.** Let $h\in C^2(\mathbb R^d\setminus\{0\})$ be positively 1-homogeneous with $\nabla^2h\ge0$ off $0$. Then $h$ is
convex: along segments avoiding $0$ this follows from the Hessian, and along the others by approximation and continuity. Hence $h=h_K$ for
$K=\{x:\langle x,v\rangle\le h(v)\ \forall v\}$ [Schneider, Thm 1.7.1]. For unit $v$: $\nabla h(v)=h(v)v+\nabla_Sh(v)$, $\nabla^2h(v)v=0$, and for
$h=|x|(1+\bar f)$ one computes $\nabla^2h(v)|_{v^\perp}=(1+f(v))\,\mathrm{Id}+\nabla^2\bar f(v)|_{v^\perp}$.

**(F3) Planar area.** If a planar convex body has a $C^2$ support function $p(\theta)$ (with respect to any origin), its area is
$\frac12\int_0^{2\pi}(p^2-p'^2)\,d\theta$. Indeed $x(\theta)=p\,e(\theta)+p'\,e'(\theta)$ is the support point in direction $e(\theta)=(\cos\theta,\sin\theta)$
(it is the gradient of the homogeneous extension), $x'=(p+p'')e'$, and $\frac12\oint\det(x,x')\,d\theta=\frac12\int p(p+p'')=\frac12\int(p^2-p'^2)$.

**(F4) Funk–Hecke on $S^2$.** If $Y\in H_n$ then $\int_{C_u}Y\,ds=\lambda_nY(u)$ with $\lambda_n=2\pi P_n(0)$, where $P_n(0)=0$ for $n$ odd and
$P_{2j}(0)=(-1)^j\binom{2j}{j}4^{-j}\ne0$ [Groemer, *Geometric applications of Fourier series and spherical harmonics*, §3.4; Gardner,
*Geometric Tomography*, App. C]. Consequently $R$ kills odd functions, is injective on even continuous functions, maps $H_0^\perp$ into
itself, and is a bijection of $C^\infty_{\rm even}(S^2)$. For the last claim: $\binom{2j}{j}4^{-j}\ge(2\sqrt j)^{-1}$, so $R^{-1}$ multiplies the
$H_{2j}$-component by $O(\sqrt j)$, and smooth functions are exactly those with rapidly decaying components.

**(F5) Brunn.** For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$, $t\mapsto A_K(u,t)^{1/(d-1)}$ is concave on $[-h_K(-u),h_K(u)]$.

**(F6) Uniqueness for $o$-symmetric bodies, $d\ge3$.** An $o$-symmetric star body is determined by its central section function
(Funk; Gardner, *Geometric Tomography*, Cor. 7.2.7). An $o$-symmetric convex body is determined by its brightness function (Aleksandrov;
Gardner, Thm 3.3.6).

**(F7) Finite subgroups of $O(3)$.** Every finite subgroup of $SO(3)$ is conjugate to some $C_n$, $D_n$, $T$, $O$ or $I$. Let $G\subset O(3)$ be finite
with $G^+=G\cap SO(3)$. Then either $G=G^+$; or $-I\in G$ and $G=G^+\times\{\pm I\}$; or $-I\notin G\ne G^+$. In the last case
$g\mapsto(\det g)\,g$ is an injective homomorphism onto a finite $H\subset SO(3)$ containing $G^+$ with index $2$, and
$G=G^+\cup(-I)(H\setminus G^+)$. Since $T$ and $I$ have no subgroup of index 2, the index-2 pairs $(H,G^+)$ are $(C_{2n},C_n)$, $(D_n,C_n)$,
$(D_{2n},D_n)$ and $(O,T)$ [e.g. Conway–Smith, *On Quaternions and Octonions*, Ch. 3; Grove–Benson, *Finite Reflection Groups*].

**(F8) Fischer decomposition.** Over $\mathbb R$ or $\mathbb C$, $\mathcal P_n=\mathcal H_n\oplus|x|^2\mathcal P_{n-2}$, where $\mathcal P_n$ denotes homogeneous polynomials of degree $n$ on $\mathbb R^3$ and $\mathcal H_n$ the harmonic ones
[Axler–Bourdon–Ramey, *Harmonic Function Theory*, Ch. 5]. Writing $p=p_n+|x|^2p_{n-2}+\dots$, we get $p|_{S^2}\in\bigoplus_{j\le n,\ j\equiv n\ (2)}H_j$ and
$\pi_n(p|_{S^2})=p_n|_{S^2}$. Moreover $p_n=0\iff q\mid p$, where $q=|x|^2=x_1^2+x_2^2+x_3^2$. Since $q$ has rank 3 it is irreducible, hence prime in
$\mathbb C[x_1,x_2,x_3]$. By the Nullstellensatz, $q\mid p$ iff $p$ vanishes on the null cone $\mathcal N=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=0\}$.
Therefore **$\pi_n(p|_{S^2})$ is determined by $p|_{\mathcal N}$.**

**Lemma L (linear algebra on great spheres).** Let $d\ge3$, $G:S^{d-1}\to\mathbb R^d$ and $m:S^{d-1}\to\mathbb R$ satisfy $\langle G(v),u\rangle=m(u)$
for all $u,v\in S^{d-1}$ with $u\perp v$. Then there is $z\in\mathbb R^d$ with $m(u)=\langle z,u\rangle$ for all $u$ and $G(v)-z\in\mathbb Rv$ for
all $v$.

*Proof.* Set $\tilde m(0)=0$ and $\tilde m(x)=|x|\,m(x/|x|)$. For fixed $v$ and $0\ne x\in v^\perp$, $x/|x|$ is a unit vector orthogonal to $v$, so
$\tilde m(x)=\langle G(v),x\rangle$. Thus $\tilde m|_{v^\perp}$ is linear for every $v$. Given $x,y\in\mathbb R^d$ and $\alpha,\beta\in\mathbb R$, choose a unit
$v\perp x,y$, which is possible because $d\ge3$. Then $x,y,\alpha x+\beta y\in v^\perp$, so $\tilde m(\alpha x+\beta y)=\alpha\tilde m(x)+\beta\tilde m(y)$. Hence $\tilde m=\langle z,\cdot\rangle$.
Then $\langle G(v)-z,u\rangle=0$ for all $u\perp v$, i.e. $G(v)-z\in\mathbb Rv$. $\square$

---

## R1. $M_K\equiv P_K$ pointwise $\Rightarrow$ ball ($d\ge3$, no regularity)

**Verdict: [proved].** No extra hypothesis. The proof uses only

> **(W)** for every $u\in S^{d-1}$ there is $t(u)\in\mathbb R$ such that the hyperplane $H_{u,t(u)}$ meets every face $F(K,v)$ with
> $v\in S^{d-1}\cap u^\perp$.

Any maximizer may be used as $t(u)$; maximizers need not be unique, and no regularity of $K$ is needed.

**Step 0 (the maximum in $M_K$ is attained).** Fix $u$ and let $a(t)=A_K(u,t)$. If $t_n\to t$ and $\delta>0$, then
$\pi_u(K\cap H_{u,t_n})\subset S+\delta B$ for large $n$, where $S=\pi_u(K\cap H_{u,t})$. Otherwise, along a subsequence, there are points
$x_n\in K\cap H_{u,t_n}$ with $\mathrm{dist}(\pi_ux_n,S)\ge\delta$, and a limit point $x\in K\cap H_{u,t}$ would satisfy $\mathrm{dist}(\pi_ux,S)\ge\delta$. This is absurd
because $\pi_ux\in S$. So $\limsup a(t_n)\le\mathrm{vol}_{d-1}(S+\delta B)\downarrow\mathrm{vol}_{d-1}(S)$ as
$\delta\to0$. Thus $a$ is upper semicontinuous and vanishes outside a compact interval, so its maximum is attained.

**Step 1.** Let $t$ be any maximizer, so $A_K(u,t)=M_K(u)=P_K(u)$. Put $S=\pi_u(K\cap H_{u,t})\subset P=\pi_uK$. Both are compact convex,
$\pi_u|_{H_{u,t}}$ is an isometry, and $\mathrm{vol}_{d-1}(S)=\mathrm{vol}_{d-1}(P)>0$ because $K$ has interior points. If $y\in\mathrm{relint}\,P\setminus S$, a small
ball of $u^\perp$ around $y$ would lie in $P\setminus S$ ($S$ is closed), which is impossible. So $\mathrm{relint}\,P\subset S$ and
$P=\overline{\mathrm{relint}\,P}\subset S$, i.e. $S=P$.

**Step 2 (W).** Let $v\in S^{d-1}\cap u^\perp$. Since $\langle\pi_ux,v\rangle=\langle x,v\rangle$, we have $h_P(v)=h_K(v)$; pick $y\in P$ with
$\langle y,v\rangle=h_K(v)$. By Step 1, $y=\pi_ux$ with $x\in K\cap H_{u,t}$, and $\langle x,v\rangle=h_K(v)$. Hence $x\in F(K,v)\cap H_{u,t}$.

**Step 3 ($K$ has constant width; valid for every $d\ge2$).** Fix $v\in S^{d-1}$ and a unit $u\perp v$. Both $v$ and $-v$ are orthogonal to $u$, so (W)
gives $x\in F(K,v)\cap H_{u,t(u)}$ and $y\in F(K,-v)\cap H_{u,t(u)}$, with the same $t(u)$. By (F1),
$x-y\in F(K,v)+F(-K,v)=F(DK,v)$, and $\langle x-y,u\rangle=0$. Hence $h_{F(DK,v)}(u)\ge0$ for every unit $u\perp v$.

Let $\Gamma=F(DK,v)-h_{DK}(v)v$, a compact convex subset of $v^\perp$. If $0\notin\Gamma$, strict separation inside $v^\perp$ would give a unit
$u\in v^\perp$ with $h_\Gamma(u)<0$. But $h_\Gamma(u)=h_{F(DK,v)}(u)\ge0$. Hence $\phi(v)v\in DK$ for all $v$, where $\phi:=h_{DK}|_{S^{d-1}}>0$.

Consequently $\phi(w)\ge\langle\phi(v)v,w\rangle=\phi(v)\cos\theta$ for all $v,w\in S^{d-1}$, with $\theta=\angle(v,w)$, and symmetrically. So
$|\phi(v)-\phi(w)|\le\max\phi\,(1-\cos\theta)\le\tfrac12\max\phi\,\theta^2$. Dividing a great-circle arc from $v$ to $w$ into $N$ equal pieces gives
$|\phi(v)-\phi(w)|\le N\cdot\tfrac12\max\phi\,(\pi/N)^2\to0$. So $h_K(v)+h_K(-v)\equiv w_0$, i.e. $DK=w_0B^d$.

**Step 4 (strict convexity and the gradient identity).** $F(DK,v)=\{w_0v\}$, while $F(DK,v)=F(K,v)+(-F(K,-v))$. A set $A+(-B)$ with
$A,B$ nonempty is a single point only if $A$ and $B$ are points, so every $F(K,v)$ is a point. By (F1), $h_K$ is differentiable on $\mathbb R^d\setminus\{0\}$ with
$\nabla h_K(v)\in F(K,v)$. Now (W) gives $\langle\nabla h_K(v),u\rangle=t(u)$ for all $u\in S^{d-1}$ and all unit $v\perp u$. In particular $t(u)$ is unique.

**Step 5 ($d\ge3$).** Lemma L with $G=\nabla h_K|_{S^{d-1}}$ and $m=t$ gives $z$ with $\nabla h_K(v)-z\in\mathbb Rv$. Let $k=h_K-\langle z,\cdot\rangle$. For
every $C^1$ curve $\gamma$ in $S^{d-1}$ we have $\gamma'\perp\gamma$, so $(k\circ\gamma)'=\langle\nabla k(\gamma),\gamma'\rangle=0$ by the chain rule, which applies by Fréchet
differentiability. As $S^{d-1}$ is $C^1$-path connected, $k\equiv r$ on $S^{d-1}$, i.e. $h_K=r+\langle z,\cdot\rangle$, so $K=z+rB^d$ with $r>0$. $\square$

*Remark.* For $d=2$, Steps 0–4 hold verbatim and give constant width. This is consistent with the planar examples (bodies of constant width have $M_K=P_K$).
Only Lemma L needs $d\ge3$.

---

## R2. Hyperplane symmetry; bodies of revolution; symmetry group in $\mathbb R^3$

**Verdict: [proved].** No extra hypothesis.

**(a) Main claim.** After a translation, $K=\sigma K$, where $\sigma x=x-2\langle x,e\rangle e$ is the reflection in $e^\perp$. For $x\in K$ we have
$\sigma x\in K$, so $\pi_ex=\frac12(x+\sigma x)\in K\cap e^\perp$. Hence $\pi_eK=K\cap e^\perp$ and
$P_K(e)=A_K(e,0)\le M_K(e)\le P_K(e)$. So $c_1=M_K(e)=P_K(e)=c_2$, i.e. $M_K\equiv P_K$, and R1 gives a ball. Only $M_K(e)=P_K(e)$ and the
constancy of $M_K$ and $P_K$ are used.

**(b) Bodies of revolution ($d\ge3$).** Suppose $K$ is invariant under all rotations fixing an axis $\ell$ (it suffices that it is invariant under the $SO(d-1)$ acting on $\ell^\perp$). Let $\Pi\supset\ell$ be a hyperplane. For each $x$,
the mirror image $\sigma_\Pi x$ has the same $\ell$-coordinate and the same distance to $\ell$. As $SO(d-1)$ is transitive on spheres of $\mathbb R^{d-1}$
($d-1\ge2$), $\sigma_\Pi x$ lies in the orbit of $x$. Hence $\sigma_\Pi K=K$, and (a) applies.

**(c) Symmetry group in $\mathbb R^3$.** Let $K$ be a non-ball with $M_K,P_K$ constant and $\mathrm{Sym}(K)=\{g\in\mathrm{Isom}(\mathbb R^3):gK=K\}$. Each
$g$ fixes the centroid $c$, so $G:=\{A\in O(3):A(K-c)=K-c\}$ is a closed subgroup of $O(3)$ isomorphic to $\mathrm{Sym}(K)$.
* *No plane reflection:* a plane reflection in $G$ is a hyperplane symmetry of $K$, which is excluded by (a).
* *No point reflection:* if $-I\in G$, then $K-c$ is $o$-symmetric. Brunn (F5) and evenness give
$A(u,0)^{1/2}\ge\frac12\big(A(u,t)^{1/2}+A(u,-t)^{1/2}\big)=A(u,t)^{1/2}$, so $M_K(u)=A_{K-c}(u,0)$ is constant. By Funk (F6), comparing with a
ball having the same central sections, $K-c$ is a ball. Alternatively, Aleksandrov's theorem with $P_K\equiv c_2$ gives the same.
* *Finite:* $G$ is a compact Lie group with finitely many components. If $G$ were infinite, its identity component $G_0\subset SO(3)$ would have
positive dimension and contain $\{\exp(sX)\}_{s\in\mathbb R}$ for some skew $X\ne0$. That is the full rotation group about the axis $\ker X$, so $K$ would be a body of
revolution, which (b) excludes.
* *Type:* by (F7), $G\subset SO(3)$ (chiral), or $G=G^+\cup(-I)(H\setminus G^+)$ for one of the four index-2 pairs, since $-I\notin G$ by the previous bullet.
For $(D_n,C_n)$, $(D_{2n},D_n)$ and $(O,T)$, the set $H\setminus G^+$ contains a half-turn about some axis $a$, and $-(\text{half-turn})$ is the reflection in
$a^\perp$, which is excluded. For $(C_{2n},C_n)$, $G=\{R_{2k\pi/n}\}\cup\{-R_{(2k+1)\pi/n}\}$, where $R_\beta$ is the rotation by $\beta$ about the axis.
The rotations in $G$ are not reflections. An element $-R_\beta$ with $\beta=(2k+1)\pi/n$ is a reflection iff $\beta\equiv\pi\pmod{2\pi}$, i.e. iff
$n\mid2k+1$, which is possible iff $n$ is odd. It never equals $-I$, because $(2k+1)/n$ is never an even integer, as the mixed construction guarantees. So for $n$ odd $G$
contains the horizontal reflection $-R_\pi$ (this is $C_{nh}$). For $n$ even, $G$ is cyclic, generated by the rotoreflection
$-R_{\pi/n}=\sigma_hR_{(n+1)\pi/n}$ with $\gcd(n+1,2n)=1$, i.e. $G=S_{2n}$ with $2n=4m$; it contains no reflection and no $-I$. Hence $G$ is chiral or
$S_{4m}$. $\square$

(Brute-force check of the last bullet for all $H$ of order $\le 60$: `code_blind_A/check_R2_groups.py`. The only reflection-free and $-I$-free mixed groups found are
$(C_{4m},C_{2m})$, i.e. $S_{4m}$.)

---

## R3. Second-order defect in $d=3$

**Verdict: [proved].** No extra hypothesis. Only $\varepsilon:=\Vert f\Vert_{C^2}$ enters, and $\Vert f\Vert_{C^2}\le C\Vert f\Vert_{C^3}$. Below,
$C,c_0,\varepsilon_0$ denote absolute constants.

### 3.1 Set-up
For $\varepsilon\le\varepsilon_0$, $h(x)=|x|(1+\bar f(x))$ has $\nabla^2h(v)|_{v^\perp}=(1+f)\mathrm{Id}+\nabla^2\bar f|_{v^\perp}\ge(1-2\varepsilon)\mathrm{Id}>0$. By (F2),
$h=h_K$ for a convex body $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ and $h\in C^2(\mathbb R^3\setminus0)$. In particular $K$ is strictly
convex, and $\nabla h(v)=(1+f(v))v+\nabla_Sf(v)$ is the unique point of $F(K,v)$.

### 3.2 Projection (exact)
$\pi_uK$ has support function $h|_{u^\perp}$, so by (F3)
$$P_K(u)=\tfrac12\int_{C_u}\big((1+f)^2-(\partial_\tau f)^2\big)ds=\pi+Rf(u)+\tfrac12\int_{C_u}\big(f^2-(\partial_\tau f)^2\big)ds .$$

### 3.3 Lemma (sections)
*For $\varepsilon\le\varepsilon_0$, $|t|\le c_0$ and $u\in S^2$:*
$$A_K(u,t)=P_K(u)-\tfrac12\int_{C_u}(t-\partial_uf)^2ds+E(u,t),\qquad |E(u,t)|\le C(|t|+\varepsilon)^3 .$$

*Proof.* Fix $u$ and an orthonormal pair $e_1,e_2\perp u$; let $w(\theta)=\cos\theta e_1+\sin\theta e_2$ and $\tau=w'$. The section
$L_t=K\cap H_{u,t}$ is a strictly convex planar body containing $tu$ in its relative interior. Its support function is
$p_t(\theta)=\max_{x\in L_t}\langle x,w\rangle$; it is the same measured from $tu$ or from $0$.

*(i) Duality.* Let $g_\theta(s)=h(w+su)-st$. For $x\in L_t$, $\langle x,w\rangle=\langle x,w+su\rangle-st\le g_\theta(s)$, so $p_t\le\inf g_\theta$. Next,
$g_\theta''(s)=\langle\nabla^2h(w+su)u,u\rangle>0$, since $u$ is not radial at $w+su$. Also $g_\theta(s)/|s|\to h(\pm u)\mp t\ge1-\varepsilon-|t|>0$ as $s\to\pm\infty$.
So $g_\theta$ has a unique minimizer $s^*$, characterized by $\langle\nabla h(w+s^*u),u\rangle=t$. Then $x^*:=\nabla h(w+s^*u)\in K\cap H_{u,t}$, and by
Euler's identity $\langle x^*,w\rangle=h(w+s^*u)-s^*t=g_\theta(s^*)$. Hence $p_t(\theta)=\min_sg_\theta(s)$, and $x^*$ is the unique support point of $L_t$ in direction $w$.

*(ii) Regularity and envelope formula.* By the implicit function theorem $s^*(\theta)$ is $C^1$. Then $p_t'(\theta)=\partial_\theta g_\theta(s^*)=\langle x^*(\theta),\tau\rangle$, which is $C^1$, so $p_t\in C^2$ and
(F3) applies: $A_K(u,t)=\frac12\int_0^{2\pi}(p_t^2-p_t'^2)d\theta$. Since $\nabla h$ is 0-homogeneous, $x^*=\nabla h(n^*)$ with
$n^*=\cos\alpha^*w+\sin\alpha^*u$ and $\alpha^*=\arctan s^*$. As $n^*\perp\tau$, this gives $p_t'(\theta)=\langle\nabla\bar f(n^*),\tau\rangle$.

*(iii) Expansion.* In the variable $\alpha=\arctan s$,
$g_\theta(\tan\alpha)=G(\alpha):=\dfrac{1+F(\alpha)-t\sin\alpha}{\cos\alpha}$ with $F(\alpha)=f(\cos\alpha\,w+\sin\alpha\,u)$ and $F'(0)=\partial_uf(w)$. For
$|\alpha|\le\pi/4$:
$$\Big|G(\alpha)-\big(1+f(w)-q\alpha+\tfrac{\alpha^2}2\big)\Big|\le C(\alpha^4+\varepsilon\alpha^2+|t||\alpha|^3),\qquad q:=t-\partial_uf(w).$$
This combines $|\sec\alpha-1-\alpha^2/2|\le C\alpha^4$, $|F||\sec\alpha-1|\le C\varepsilon\alpha^2$, $|F(\alpha)-F(0)-\alpha F'(0)|\le\varepsilon\alpha^2$ and
$|\tan\alpha-\alpha|\le C|\alpha|^3$. Let $\eta=|t|+\varepsilon$, so $|q|\le\eta$. On $|\alpha|\le4\eta$ the error is at most $C_1\eta^3$.

*(iv) Localization.* $G(q)\le1+f-\frac{q^2}2+C_1\eta^3$, while $G(\pm4\eta)\ge1+f-4\eta|q|+8\eta^2-C_1\eta^3\ge1+f+4\eta^2-C_1\eta^3$. For
$\eta\le\eta_0$ small enough, $G(\pm4\eta)>G(q)$. Since $g_\theta$ is strictly convex in $s$ and $\tan$ is increasing, $G$ decreases and then increases, so
$|\alpha^*|<4\eta$. The minimum of the quadratic model over $|\alpha|\le4\eta$ equals $1+f-\frac{q^2}2$, attained at $\alpha=q$. Two functions within $C_1\eta^3$ of each other have minima within $C_1\eta^3$, so
$$p_t(\theta)=1+f(w)-\tfrac12\big(t-\partial_uf(w)\big)^2+r,\qquad |r|\le C_1\eta^3 .$$
For the derivative, $\alpha\mapsto\langle\nabla\bar f(\gamma(\alpha)),\tau\rangle$ is $\varepsilon$-Lipschitz along $\gamma(\alpha)=\cos\alpha w+\sin\alpha u$. Hence
$p_t'(\theta)=\partial_\tau f(w)+r_1$ with $|r_1|\le\varepsilon|\alpha^*|\le4\varepsilon\eta$.

*(v) Area.* Using $|f|,|\partial_\tau f|\le\varepsilon$:
$p_t^2=(1+f)^2-q^2+O(\varepsilon\eta^2+\eta^3)$ and $p_t'^2=(\partial_\tau f)^2+O(\varepsilon^2\eta)$, both $=\ldots+O(\eta^3)$. Integrating and
using 3.2 gives the lemma. Take $c_0,\varepsilon_0$ so small that $\eta\le\eta_0$. $\square$

### 3.4 Proposition (the defect)
*For $\Vert f\Vert_{C^2}\le\varepsilon\le\varepsilon_0$ and all $u\in S^2$: $\ \big|P_K(u)-M_K(u)-\tfrac12V_f(u)\big|\le C\varepsilon^3$.*

*Proof.* $\frac12\int_{C_u}(t-\partial_uf)^2ds=\pi(t-m_u)^2+\frac12V_f(u)$, so for $|t|\le c_0$
$$A_K(u,t)=P_K(u)-\tfrac12V_f(u)-\pi(t-m_u)^2+E(u,t),$$
with $|m_u|\le\varepsilon$ and $V_f\le\int_{C_u}(\partial_uf)^2\le2\pi\varepsilon^2$. We locate the maximizer in three ranges.
- $|t|\ge c_0$: $A_K(u,t)\le\pi((1+\varepsilon)^2-t^2)<\pi(1-\varepsilon)^2\le A_K(u,0)$ once $4\varepsilon<c_0^2$.
- $5\varepsilon\le|t|\le c_0$: $|t-m_u|\ge\frac45|t|$ and $|t|+\varepsilon\le\frac65|t|$. So $A\le P-\frac{16\pi}{25}t^2+C|t|^3\le P-\frac\pi2t^2\le P-\frac{25\pi}2\varepsilon^2$
(shrinking $c_0$ if needed). But $A(u,m_u)\ge P-\pi\varepsilon^2-8C\varepsilon^3$ is larger.
- Hence every maximizer satisfies $|t^*|<5\varepsilon$. There $|E|\le C(6\varepsilon)^3$, giving
$P-\frac12V_f-8C\varepsilon^3\le A(u,m_u)\le M_K(u)=A(u,t^*)\le P-\frac12V_f+216C\varepsilon^3$. $\square$

So $P_K-M_K=\frac12V_f+O(\varepsilon^3)$ uniformly in $u$, with an absolute constant. This is exactly the stated form: $V_f(u)=\int_{C_u}(\partial_uf-m_u)^2ds$,
$m_u=\frac1{2\pi}\int_{C_u}\partial_uf\,ds$, factor $\frac12$. Two cross-checks:
- For an ellipsoid with $h^2=\sum(1+2\delta_i)v_i^2$, the exact $P/M=\big(\sum a_i^2u_i^2\sum u_i^2/a_i^2\big)^{1/2}$ gives
$P-M=2\pi(|Du|^2-\langle Du,u\rangle^2)+O(\delta^3)=\frac12V_f+O(\delta^3)$, with $D=\mathrm{diag}(\delta_i)$.
- Numerically (`check_R3_defect.py`): $(P-M-\frac12V_f)/\varepsilon^3$ stays bounded and converges as $\varepsilon\downarrow0$. For odd $f$ the remainder is in fact $O(\varepsilon^4)$, as
expected from $K\mapsto-K$.

### 3.5 Lemma: $V_\varphi\equiv0\iff\varphi\in H_0\oplus H_1$ ($\varphi\in C^1(S^2)$)
If $V_\varphi\equiv0$, continuity gives $\langle\nabla_S\varphi(v),u\rangle=m_u$ for all $u\perp v$. Lemma L ($d=3$) gives $z$ with
$\nabla_S\varphi(v)-z\in\mathbb Rv$. As $\nabla_S\varphi(v)\perp v$, $\nabla_S\varphi(v)=z-\langle z,v\rangle v=\nabla_S\langle z,\cdot\rangle(v)$, so
$\varphi-\langle z,\cdot\rangle$ is constant. Conversely, for $\varphi=c+\langle z,\cdot\rangle$, $\partial_u\varphi\equiv\langle z,u\rangle$ on $C_u$. $\square$

### 3.6 The "consequently" clause (precise reading)
Consider a family $h_{K_\varepsilon}=1+f_\varepsilon$ with $f_\varepsilon=\varepsilon\varphi+\varepsilon^2\psi+\rho_\varepsilon$, where $\Vert\rho_\varepsilon\Vert_{C^2}\le C\varepsilon^3$ and $\varphi,\psi$ are smooth. (The
statement assumes the remainder in $C^3$, which is stronger.)
Say a family of functions $G_\varepsilon$ is *constant up to $O(\varepsilon^3)$* if $\operatorname{osc}_uG_\varepsilon=O(\varepsilon^3)$. Put $T(g)(u)=\int_{C_u}(\partial_\tau g)^2ds$.
By 3.2 and 3.4 (and since $V$ is a quadratic form, bounded on $C^1$), uniformly in $u$:
$$P_{K_\varepsilon}=\pi+\varepsilon R\varphi+\varepsilon^2S_2+O(\varepsilon^3),\quad S_2=R\psi+\tfrac12R(\varphi^2)-\tfrac12T(\varphi),\qquad M_{K_\varepsilon}=P_{K_\varepsilon}-\tfrac{\varepsilon^2}2V_\varphi+O(\varepsilon^3).$$
A function $\varepsilon a+\varepsilon^2b+O(\varepsilon^3)$ (with $a,b$ fixed) is constant up to $O(\varepsilon^3)$ iff $a$ and $b$ are constant: divide the oscillation by $\varepsilon$, let $\varepsilon\to0$,
then divide by $\varepsilon^2$. Hence both $M$ and $P$ are constant up to $O(\varepsilon^3)$ iff $R\varphi$, $S_2$ and $V_\varphi$ are constant, i.e. iff:
- (i) $\varphi_{\rm e}$ is constant (Funk injectivity (F4));
- (ii) given (i), $R\psi_{\rm e}=c-\tfrac12R(\varphi_{\rm o}^2)+\tfrac12T(\varphi_{\rm o})$ for some constant $c$. Here we used that $R$ kills the odd cross term, that $T(\varphi)=T(\varphi_{\rm o})$, and that $R\psi=R\psi_{\rm e}$. The right side is a smooth even function of $u$, so by (F4) there is a unique smooth even solution $\psi_{\rm e}$ for each $c$: the condition is always solvable;
- (iii) $V_{\varphi_{\rm o}}$ is constant, since $V_\varphi=V_{\varphi_{\rm o}}$ when $\varphi_{\rm e}$ is constant.

Together with 3.5, all claims of R3 are proved. $\square$

---

## R4. Polynomial rigidity: $\varphi$ odd, finite expansion, $V_\varphi$ constant $\Rightarrow\varphi\in H_1$

**Verdict: [proved].** No extra hypothesis.

Polarize: $B(Y,Z)(u)=\int_{C_u}\partial_uY\,\partial_uZ\,ds-\frac1{2\pi}\int_{C_u}\partial_uY\,ds\int_{C_u}\partial_uZ\,ds$, so $V_\varphi=B(\varphi,\varphi)$. For
$Y\in H_k$ let $\Phi_Y\in\mathcal H_k$ be its homogeneous harmonic extension.

**4.1.** For $v\in C_u$: $\nabla\Phi_Y(v)=kY(v)v+\nabla_SY(v)$, so $\partial_uY(v)=\sum_iu_i\partial_i\Phi_Y(v)$. Since $\sum_iu_i\partial_i\Phi_Y\in\mathcal H_{k-1}$, (F4)
and Euler's identity give $\int_{C_u}\partial_uY\,ds=\lambda_{k-1}\langle\nabla\Phi_Y(u),u\rangle=k\lambda_{k-1}Y(u)$. (Checked numerically.)

**4.2 (polynomial structure).** For $Y\in H_k$ and $Z\in H_{k'}$, $B(Y,Z)$ is the restriction to $S^2$ of some $p\in\mathcal P_{k+k'}$. Indeed, let
$q_{ij}=\partial_i\Phi_Y\,\partial_j\Phi_Z\in\mathcal P_{k+k'-2}$ with Fischer decomposition $q_{ij}=\sum_l|x|^{2l}q_{ij,l}$. Define
$\tilde q_{ij}=\sum_l\lambda_{k+k'-2-2l}|x|^{2l}q_{ij,l}$; by (F4), $\int_{C_u}q_{ij}\,ds=\tilde q_{ij}(u)$ on $S^2$. Then
$$p(u)=\sum_{ij}u_iu_j\tilde q_{ij}(u)-\tfrac{kk'\lambda_{k-1}\lambda_{k'-1}}{2\pi}\Phi_Y(u)\Phi_Z(u),\qquad p|_{\mathcal N}=\Big(\lambda_{k+k'-2}\,kk'-\tfrac{kk'\lambda_{k-1}\lambda_{k'-1}}{2\pi}\Big)\Phi_Y\Phi_Z\Big|_{\mathcal N}.$$
The restriction to $\mathcal N$ uses $|x|^2=0$ on $\mathcal N$ and the polynomial Euler identity $\sum u_i\partial_i\Phi=k\Phi$. Hence
$B(Y,Z)\in\bigoplus_{j\le k+k'}H_j$. Therefore, if $\varphi=\sum_{k\le L}\varphi_k$ with $\varphi_L\ne0$, then $V_\varphi\in\bigoplus_{j\le2L}H_j$ and
$\pi_{2L}V_\varphi=\pi_{2L}B(\varphi_L,\varphi_L)$. Also $V_\varphi$ is even, since $C_{-u}=C_u$.

**4.3 (top-degree identification).** With $k=k'=L$ and $\Phi=\Phi_{\varphi_L}$, 4.2 gives $B(\varphi_L,\varphi_L)=p|_{S^2}$ with $p\in\mathcal P_{2L}$
and $p|_{\mathcal N}=L^2\big(\lambda_{2L-2}-\lambda_{L-1}^2/2\pi\big)\Phi^2|_{\mathcal N}$. By (F8), $\pi_{2L}$ of the restriction of an element of $\mathcal P_{2L}$
is determined by its values on $\mathcal N$. Comparing $p$ with a multiple of $\Phi^2\in\mathcal P_{2L}$, and using $\lambda_n=2\pi P_n(0)$,
$$\boxed{\ \pi_{2L}V_\varphi=\kappa_L\,\pi_{2L}(\varphi_L^2),\qquad \kappa_L=2\pi L^2\big(P_{2L-2}(0)-P_{L-1}(0)^2\big).\ }$$
Consistency check: by Clebsch–Gordan, $H_{2L}$ occurs once in $\mathrm{Sym}^2H_L$, so any equivariant quadratic map $H_L\to H_{2L}$ is a multiple of
$Y\mapsto\pi_{2L}(Y^2)$. Evaluating on $\Phi=(x_1+ix_2)^L$ gives $B(\Phi,\Phi)=\kappa_L(u_1+iu_2)^{2L}$ directly, the same constant. Numerically,
`check_R4_topdegree.py` finds agreement to about $10^{-13}$ relative for $L=2,3,4,5,7$ and for $\varphi=Y_5+Y_3+Y_1$. It also confirms that there are no components of degree above $2L$
and no odd-degree components.

**4.4 ($\pi_{2L}(Y^2)\ne0$ for $0\ne Y\in H_L$).** By (F8), $\pi_{2L}(Y^2)=0$ iff $q\mid\Phi_Y^2$, iff $q\mid\Phi_Y$ (as $q$ is prime). That forces
$\Phi_Y=0$, since $\mathcal H_L\cap q\mathcal P_{L-2}=0$.

**4.5 ($\kappa_L>0$ for odd $L\ge3$).** Write $L=2a+1$ with $a\ge1$. Then $P_{4a}(0)=\binom{4a}{2a}16^{-a}$ and $P_{2a}(0)^2=\binom{2a}{a}^216^{-a}$. By
Vandermonde, $\binom{4a}{2a}=\sum_{k=0}^{2a}\binom{2a}k^2>\binom{2a}a^2$. Examples: $\kappa_3=\frac{9\pi}4$, $\kappa_5=\frac{425\pi}{64}$; and $\kappa_1=0$, consistent with
3.5.

**4.6 (conclusion).** Let $\varphi$ be odd with top degree $L$. If $L\ge3$, then $\pi_{2L}V_\varphi=\kappa_L\pi_{2L}(\varphi_L^2)\ne0$ with $2L\ge6$, so
$V_\varphi$ is not constant. Hence $V_\varphi$ constant forces $L\le1$, and oddness gives $\varphi\in H_1$. $\square$

---

## R5. Finite-dimensional local theorem

**Verdict: [proved].** No extra hypothesis; $\varepsilon_L$ is not explicit.

Let $E_L=\bigoplus_{k\le L}H_k$ and $E_L'=\bigoplus_{2\le k\le L}H_k$. On the finite-dimensional space $E_L$ all norms are equivalent, so
$\Vert\cdot\Vert_{C^3}\le C_L\Vert\cdot\Vert_{L^2}$.

Suppose the claim fails for some $L$. Then there are non-ball convex bodies $K_n$ with $h_{K_n}=1+f_n$, $f_n\in E_L$, $\Vert f_n\Vert_{L^2}\to0$, and
$M_{K_n},P_{K_n}$ constant.

*Normalization.* Write $f_n=a_n+\langle z_n,\cdot\rangle+f_n'$ with $f_n'\in E_L'$; then $|a_n|,|z_n|,\Vert f'_n\Vert\le C\Vert f_n\Vert\to0$. The body
$K_n^\sharp=(1+a_n)^{-1}(K_n-z_n)$ has $h=1+\tilde f_n$ with $\tilde f_n=f_n'/(1+a_n)\in E_L'$. It is still a non-ball with $M,P$ constant ($M$ and $P$ scale by
$(1+a_n)^{-2}$ and are translation invariant). Hence $\tilde f_n\ne0$. Set $\delta_n=\Vert\tilde f_n\Vert_{L^2}\to0$ and $g_n=\tilde f_n/\delta_n$. By compactness of the unit
sphere of $E_L'$, a subsequence has $g_n\to g\in E_L'$ in $C^3$, with $\Vert g\Vert_{L^2}=1$.

*Even part.* By 3.2, constancy of $P$ means $R\tilde f_n+\frac12Q(\tilde f_n)$ is constant, where $Q(f)=\int_{C_u}(f^2-(\partial_\tau f)^2)ds$ and
$\Vert Q(f)\Vert_\infty\le2\pi\Vert f\Vert_{C^1}^2$. Since $R\tilde f_n=R(\tilde f_n)_{\rm e}\perp H_0$, we get $\Vert R(\tilde f_n)_{\rm e}\Vert_{L^2}\le\frac12\Vert Q(\tilde f_n)\Vert_{L^2}\le C_L\delta_n^2$. On even elements of
$E_L'$, $R$ is diagonal with eigenvalues $2\pi P_k(0)\ne0$ for even $k\in[2,L]$. So $\Vert(\tilde f_n)_{\rm e}\Vert\le C_L'\delta_n^2$, hence $(g_n)_{\rm e}\to0$, and $g$ is
odd.

*Defect.* Since $\Vert\tilde f_n\Vert_{C^2}\le C_L\delta_n\to0$, Proposition 3.4 applies. $P-M$ is constant, and $V_{\tilde f_n}=\delta_n^2V_{g_n}$, so
$\operatorname{osc}V_{g_n}\le C\delta_n\to0$. As $|V_a-V_b|\le C\Vert a-b\Vert_{C^1}(\Vert a\Vert_{C^1}+\Vert b\Vert_{C^1})$, $V_{g_n}\to V_g$ uniformly, so $V_g$ is constant.
Now $g$ is odd with finite expansion, so R4 gives $g\in H_1$. But $g\in E_L'\perp H_1$ and $\Vert g\Vert=1$, a contradiction. $\square$

---

## R6. Families

**Verdict: [proved]**, with the normalization made explicit.

*Normalization.* Let $a(\varepsilon)=\frac1{4\pi}\int_{S^2}h_{K_\varepsilon}>0$ (half the mean width) and $z(\varepsilon)=\frac3{4\pi}\int_{S^2}h_{K_\varepsilon}(v)v\,dv$ (Steiner point).
Set $K_\varepsilon^\sharp=a^{-1}(K_\varepsilon-z)$, so that $h_{K^\sharp_\varepsilon}=1+\tilde f_\varepsilon$ with $\tilde f_\varepsilon\perp H_0\oplus H_1$. This family is smooth (resp. real-analytic) into $C^3$ whenever
$\varepsilon\mapsto h_{K_\varepsilon}$ is, and $\tilde f_0=0$. Let $\varphi_j=\frac1{j!}\partial^j_\varepsilon\tilde f_\varepsilon|_0\in C^3(S^2)$, all orthogonal to $H_0\oplus H_1$. Assume some $\varphi_j\ne0$, let $N$
be minimal, and assume $\varphi_N$ is a spherical polynomial. By Taylor's theorem in the Banach space $C^3$,
$\Vert\tilde f_\varepsilon-\varepsilon^N\varphi_N\Vert_{C^3}\le C|\varepsilon|^{N+1}$.

1. By 3.2, $P_{K^\sharp_\varepsilon}=\pi+\varepsilon^NR\varphi_N+O(\varepsilon^{N+1})$ is constant, so $R\varphi_N$ is constant. As $R\varphi_N\perp H_0$, $R\varphi_N=0$, and
Funk (F4) gives $(\varphi_N)_{\rm e}=0$.
2. $P-M$ is constant, and Proposition 3.4 gives $\tfrac12V_{\tilde f_\varepsilon}=\text{const}+O(\varepsilon^{3N})$. Since
$V_{\tilde f_\varepsilon}=\varepsilon^{2N}V_{\varphi_N}+O(\varepsilon^{2N+1})$ and $3N\ge2N+1$, $V_{\varphi_N}$ is constant.
3. R4 gives $\varphi_N\in H_1$, so $\varphi_N=0$, a contradiction. Hence all Taylor coefficients vanish: the normalized family is flat at $0$.

*Real-analytic case.* Suppose $\varepsilon\mapsto h_{K_\varepsilon}\in C^3(S^2)$ is real-analytic on an interval $I\ni0$ and satisfies the hypotheses. Then $\tilde f$ is real-analytic and flat at $0$,
so $\tilde f\equiv0$ on $I$: the set where all derivatives vanish is open and closed in $I$. Hence $K_\varepsilon=z(\varepsilon)+a(\varepsilon)B$ for all $\varepsilon\in I$. $\square$

*Remark on the normalization.* The proof needs the leading coefficient to be orthogonal to $H_1$ and to have no constant part. With a centroid normalization instead of the
Steiner point, the first-order linearizations agree, so the leading coefficient is still orthogonal to $H_1$. With a dilation normalization other than mean width, "flat" must be read
modulo constants (dilations).

---

## Numerical checks (`code_blind_A/`; evidence only, not used in the proofs)

| script | what it checks | result |
|---|---|---|
| `check_R3_defect.py` | $P_K-M_K-\frac12V_f$ for $h=1+\varepsilon p$, with $p$ an $H_1{+}H_2{+}H_3$ mixture, a non-polynomial smooth function, and an odd cubic. 5 directions, $\varepsilon=0.04\ldots0.0025$; section support functions by convex duality, areas spectrally. | $\max_u\lvert D\rvert/\varepsilon^3$ is $14.5, 13.4, 12.9, 12.6, 12.5$ (mixture) and $\approx1.0$ (smooth), i.e. bounded and convergent. For the odd cubic $D=O(\varepsilon^4)$. The maximizer satisfies $t^*\approx m_u$. |
| `check_R4_topdegree.py` | $\pi_{2L}V_Y=\kappa_L\pi_{2L}(Y^2)$; the mean formula 4.1; no components of degree $>2L$ or of odd degree; $V\equiv0$ on $H_1$ | all discrepancies $\le1.1\cdot10^{-11}$ against scales $10^1$–$10^2$ for $L=1,\dots,5,7$. Exact values $\kappa_L/(2\pi L^2)=0,\frac18,\frac{17}{128},\frac{131}{1024},\dots$ for $L=1,3,5,7,\dots$ |
| `check_R2_groups.py` | mixed finite subgroups of $O(3)$ without reflections and without $-I$ | only $(C_{4m},C_{2m})$, i.e. $S_{4m}$ (all $H$ of order $\le60$). $S_{2n}$ contains $-I$ iff $n$ is odd. |

## Points an auditor may want to re-check
- R1, Step 3 uses the *same* level $t(u)$ for the opposite faces $F(K,\pm v)$; that is where (W) is used. Step 4 uses that faces of a ball are points. $d\ge3$ enters only through Lemma L.
- R3: the localization $|t^*|<5\varepsilon$ is needed because the expansion of Lemma 3.3 is only valid for $|t|\le c_0$, with error $(|t|+\varepsilon)^3$. The crude bound covers $|t|\ge c_0$.
- R4: the degree bound and the top coefficient both come from the polynomial structure 4.2 and the null-cone criterion (F8). No representation theory is needed, although Clebsch–Gordan gives the same constant.
- R5 and R6 use Proposition 3.4 with a remainder constant that is *independent* of $f$; this is essential for dividing by $\delta_n^2$, respectively $\varepsilon^{2N}$.
