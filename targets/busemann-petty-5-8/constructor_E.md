# Constructor E (fifth pass): bodies of revolution in $\mathbb R^4$ without smoothness

Curated by Paata Ivanisvili

STATUS (2026-12-10 15:06 UTC; version 2, final for this pass: proofs, numerics, ledger; nothing here is audited). Tags: [proved] (proof written
here), [conditional on X], [numerical] (evidence only), [failed]. Problem N112 itself (general bodies, odd $n$) remains OPEN.

Read: `targets/ROLES.md`, `NOTE.md`, `AUDIT.md`, `constructor_B.md`, `constructor_C.md`, `constructor_D.md`,
`blind_reconstruction_D.md`, `audit_hostile_D.md`, `paper/busemann-petty-5/main.tex` (read only).

## 0. Summary

1. **Theorem E2 (the two ends, $n=4$, no regularity hypothesis)** [proved] (§4). Let $K\subset\mathbb R^4$ be an
   origin-symmetric convex body of revolution solving (BP5), normalized by $R=Z=1$. Then $h\equiv1$ on $[0,\varepsilon]$ and
   on $[\frac\pi2-\varepsilon,\frac\pi2]$ for some $\varepsilon>0$. No accumulation hypothesis and no regularity beyond what
   the equation gives ($h\in C^1(0,\pi)$) are used. The loop of R6$^+$ (blind D) closes with the factor
   $\tau(\varepsilon)=\varepsilon+\ell_e(\varepsilon+\delta_e(\varepsilon))\to0$ in place of $\varepsilon^2$. Here $\ell_e(r)$ is the Lipschitz
   constant of $\rho$ on $[\frac\pi2-r,\frac\pi2+r]$, and $\delta_e(\varepsilon)=\sup_{|\gamma-\pi/2|\le\varepsilon}|h'|/h\to0$. The fact $\ell_e(r)\to0$ is not a regularity assumption: it holds
   because the meridian has a unique normal at the equatorial point (the equator is not a ridge, paper Lemma `lem:R4`,
   verified), and for a convex curve a unique normal at a point makes the local Lipschitz constant of $\rho$ there tend to
   $0$ (Lemmas G1, G2). So the $C^{1,1}$ hypothesis of R6$^+$ is not needed.
2. **Theorem E1 (interior, $n=4$, only $h\in C^1$)** [proved] (§5). With $R=Z=1$, the sign changes of $h-1$ do not
   accumulate at any point of $(0,\frac\pi2)$. This is the one-sided version of R6 sketched in blind D, written out in
   full. Accumulation at $a$ from the right transfers to accumulation at $b=\frac\pi2-a$ from the left. It also forces
   the normal cone of $M$ at the tangency point $e(a)$ not to extend to the right of $a$, and likewise at $e(b)$ not to
   the left. Convexity (upper semicontinuity and monotonicity of normals) then makes the one-sided local Lipschitz
   constants of $\rho$ tend to $0$. The Gronwall loop of R6 closes on the windows $[a,a+x]$ and $[b-x,b]$.
3. **Theorem E3 (main)** [proved, given E1, E2 and the verified inputs (V1)–(V6) of §1] (§6). *Every origin-symmetric
   convex body of revolution in $\mathbb R^4$ solving (BP5) is an ellipsoid. No smoothness is assumed.* With Theorem D4
   (verified), (BP5) is settled for bodies of revolution in every even dimension $n\ge4$. Corollaries: Lemma F and
   Lemma N$_4$ of the paper hold. Theorem C(c),(d),(e), Theorem G(b) for $n=4$ and Theorem H(b) are subsumed.
4. **Lemmas G1, G2** [proved; classical convex analysis, written out] (§2). (G1) $|\rho'(\psi\pm)|\le\rho(\psi)
   \max_{\beta\in B(\psi)}|\tan(\beta-\psi)|$, where $B(\psi)$ is the set of normal angles at the boundary point in direction
   $\psi$. (G2) Where the normal is unique, or one-sidedly extremal, the normals at nearby boundary points converge to it,
   two-sidedly or one-sidedly.
5. **Answer to the target's question "what the end argument really needs"** (§7). At the ends one needs a vanishing
   factor in one of the two Legendre steps, not a power of $\varepsilon$. In the interior one needs smallness of the local
   Lipschitz constant of $\rho$ only on the side from which the crossings accumulate. Both are automatic. $C^{1,1}$
   regularity of $\rho$ at the ends was not derived from the equation, and it is not needed. A posteriori it holds, since
   the body is an ellipsoid.
6. **Numerics** [numerical] (§8). These check the geometric ingredients (Lemma G1, the local Lemma L, and the decay of
   $\ell_e$ for meridians that are $C^1$ but not $C^{1,1}$ at the equator). They are evidence only.
7. **Not done**: odd $n$, and bodies that are not of revolution [not attempted; the problem stays open].

Nothing above is audited. Under `targets/ROLES.md`, Theorem E3 needs a hostile audit and a blind reconstruction before it
counts as proved.

## 1. Setting, notation, verified inputs

$K\subset\mathbb R^4$ is an origin-symmetric convex body of revolution about $e_4$ solving (BP5). Its meridian
$M=K\cap\operatorname{span}(e_1,e_4)$ is a planar convex body, symmetric in both coordinate axes, with $0\in\operatorname{int}M$.
Coordinates are $(x,y)$ along $(e_1,e_4)$. On directions of the meridian plane, $h_K=h_M$ and $\rho_K=\rho_M$ (C §0).
Put
$$e(\gamma)=(\sin\gamma,\cos\gamma),\qquad e'(\gamma)=(\cos\gamma,-\sin\gamma),\qquad h(\gamma)=h_M(e(\gamma)),\qquad \rho(\gamma)=\rho_M(e(\gamma))\qquad(\gamma\in\mathbb R),$$
so angles are measured from the axis. $h$ and $\rho$ are even, $2\pi$-periodic, and symmetric about $\frac\pi2$:
$h(\pi-\gamma)=h(\gamma)$, $\rho(\pi-\gamma)=\rho(\gamma)$. After the normalization (V1), $R=Z=1$. By the two
symmetries, the face $F(M,e_1)$ is symmetric under $y\mapsto-y$, so it contains $(1,0)$; likewise $(0,1)\in F(M,e_4)$. Let
$$\chi=h-1,\qquad \varphi=\rho-1,\qquad \chi(0)=\chi(\tfrac\pi2)=\varphi(0)=\varphi(\tfrac\pi2)=0,$$
$h_{\min}=\min h>0$, $h_{\max}=\max h$, $\rho_{\max}=\max\rho\ge1$, and let $\Lambda$ be a Lipschitz constant of $\rho$ on
$\mathbb R$ ($\Lambda=R_0^2/r_0$ if $r_0B^2\subset M\subset R_0B^2$; paper Lemma `lem:sameangle`, last sentence). Further,
$$H(s)=h(\arcsin s),\qquad \eta(s)=\frac1{H(s)}-1,\qquad g(z)=\rho(\arccos z)^3,\qquad f=g-1\in C[0,1].$$
The reflection identity is $g(\sin\gamma')=\rho(\frac\pi2-\gamma')^3$ for $0\le\gamma'\le\frac\pi2$. Hence
$$|f(\sin\gamma')|=|\rho(\tfrac\pi2-\gamma')^3-1|\le3\rho_{\max}^2\,|\varphi(\tfrac\pi2-\gamma')|.\tag{1.1}$$
For $\psi\in\mathbb R$ let $q(\psi)=\rho(\psi)e(\psi)\in\partial M$, and let
$$B(\psi)=\{\beta\in(\psi-\tfrac\pi2,\psi+\tfrac\pi2):\ e(\beta)\text{ is an outer normal of }M\text{ at }q(\psi)\}.$$
Every unit outer normal $v$ at $q(\psi)$ has $\langle v,q(\psi)\rangle=h_M(v)>0$, so it is $e(\beta)$ for exactly one
$\beta\in B(\psi)$. $B(\psi)$ is a nonempty compact interval (the normal cone is a closed convex cone $\ne\mathbb R^2$).
Sign changes $S^-_I$ and "accumulate" (two-sided or one-sided) are as in C §1 / paper §6.1, (S1)–(S4). $\Sigma\subset[0,\frac\pi2]$
is the set of accumulation points of the sign changes of $h-1$ on $(0,\frac\pi2)$.

**Verified inputs** (each verified by a hostile audit and a blind reconstruction, see `AUDIT.md`):
- **(V1)** $GL(n)$-normalization: $T=\operatorname{diag}(R^{-1},R^{-1},R^{-1},Z^{-1})$ maps $K$ to a (BP5) body of revolution
  with $R=Z=1$, and $K=E_{R,Z}$ iff $TK=B^4$ (B Remark 3.5; paper proof of `cor:crossE`).
- **(V2)** The $\mathbb R^4$ equation (paper Lemma `lem:R4`, first pass; it is B Prop. 1.2 with $k=1$, second pass). After
  normalization, (BP5) is $H(s)G(s)=s$ with $G(s)=\int_0^sg$, that is,
  $$s\,\eta(s)=\int_0^sf(z)\,dz\qquad(0\le s\le1).\tag{E}$$
  Moreover $H\in C^1(0,1]$, with a one-sided derivative at $s=1$, so $\eta\in C^1(0,1]$ and
  $$\eta(s)+s\,\eta'(s)=f(s)\qquad(0<s\le1).\tag{E$'$}$$
  Also $h\in C^1(0,\pi)$ and $h'(\frac\pi2)=0$; $\eta(1)=0$ (that is, $H(1)=R=1$); and **the equator is not a ridge**:
  $B(\frac\pi2)=\{\frac\pi2\}$, i.e. $e_1$ is the only outer normal of $M$ at $(1,0)$.
  (Proof in `lem:R4`: a ridge gives $H(s)=s$ near $s=1$, so $G\equiv$ const there and $g=G'=0$, impossible.)
- **(V3)** Monotonicity of normals (paper Lemma `lem:normals`, the displayed claim in its proof; blind C Lemma 1.1, (BC) of
  blind D). In the present convention ($e(\gamma)=u(\frac\pi2-\gamma)$ reverses the orientation of both normal and polar
  angles), it reads:
  **(Mon)** *If $\psi_0<\psi_1<\psi_0+\pi$, $\beta_0\in B(\psi_0)$ and $\beta_1\in B(\psi_1)$, then $\beta_0\le\beta_1$.*
  Translation: put $\theta_i=\frac\pi2-\beta_i$ and $\phi_i=\frac\pi2-\psi_i$. Then $q(\psi_i)\in F(M,u(\theta_i))$, $q(\psi_i)$
  has polar angle $\phi_i$ in the $u$-convention, $|\phi_i-\theta_i|<\frac\pi2$, and $0<\phi_0-\phi_1<\pi$. The claim of
  `lem:normals`, with $x=q(\psi_1)$ and $y=q(\psi_0)$, gives $\theta_1\le\theta_0$, i.e. $\beta_0\le\beta_1$.
- **(V4)** If $h$ is differentiable at $\gamma$, then $F(M,e(\gamma))=\{x_\gamma\}$ with $x_\gamma=h(\gamma)e(\gamma)+h'(\gamma)e'(\gamma)$.
  Its polar angle is $\sigma(\gamma)=\gamma+\arctan(h'(\gamma)/h(\gamma))$, and $|x_\gamma|=(h^2+h'^2)^{1/2}(\gamma)$ (paper proof of
  `lem:sameangle`, via Schneider, *Convex Bodies*, 2nd ed., Thm 1.7.2; blind D (Diff)). Thus $\gamma\in B(\sigma(\gamma))$.
- **(V5)** Same-arc crossing lemma (constructor D Lemma D1 = blind D R1 = paper `lem:samearc`, fourth pass). For every open
  interval $U$: $S^-_U(\rho-1)\ge S^-_U(h-1)-2$ and $S^-_U(h-1)\ge S^-_U(\rho-1)-2$. In particular, accumulation of the sign
  changes at a point, from one side or from both sides, holds for $h-1$ iff it holds for $\rho-1$.
- **(V6)** Theorem C1 (paper `thm:crossings`, third pass), case $k=1$. If $S^-_{(0,\pi/2)}(h-1)<\infty$, then $K=B^4$.

## 2. Three geometric lemmas (planar convex bodies)

In this section $M\subset\mathbb R^2$ is any convex body with $0\in\operatorname{int}M$, and the notation $h,\rho,q,B,x_\gamma,\sigma$
is as in §1.

**Lemma L (same-angle comparison).** [proved; blind D Lemma L, paper `lem:sameangle` (one pass); proof repeated] Let $h$
be differentiable at $\gamma$, and let $\Lambda_\gamma$ be a Lipschitz constant of $\rho$ on the closed interval between
$\gamma$ and $\sigma(\gamma)$. Then
$$0\le h(\gamma)-\rho(\gamma)\le\Lambda_\gamma\,|\sigma(\gamma)-\gamma|\le\Lambda_\gamma\,\frac{|h'(\gamma)|}{h(\gamma)} .$$
*Proof.* $\rho(\gamma)e(\gamma)\in M$ gives $\rho(\gamma)=\langle\rho(\gamma)e(\gamma),e(\gamma)\rangle\le h(\gamma)$. By (V4),
$x_\gamma=|x_\gamma|e(\sigma(\gamma))\in\partial M$, so $\rho(\sigma(\gamma))=|x_\gamma|\ge\langle x_\gamma,e(\gamma)\rangle=h(\gamma)$. Hence
$h(\gamma)-\rho(\gamma)\le\rho(\sigma(\gamma))-\rho(\gamma)\le\Lambda_\gamma|\sigma(\gamma)-\gamma|$, and $|\arctan v|\le|v|$. ∎

**Lemma G1 (one-sided derivatives of $\rho$).** [proved] (a) For every $\psi$, $\rho$ has one-sided derivatives
$$\rho'(\psi+)=-\rho(\psi)\max_{\beta\in B(\psi)}\tan(\beta-\psi),\qquad\rho'(\psi-)=-\rho(\psi)\min_{\beta\in B(\psi)}\tan(\beta-\psi),$$
so $|\rho'(\psi\pm)|\le\rho(\psi)\max_{\beta\in B(\psi)}|\tan(\beta-\psi)|$.
(b) For every open interval $I$, $\rho$ is Lipschitz on $\bar I$ with constant
$\sup_{\psi\in I}\rho(\psi)\max_{\beta\in B(\psi)}|\tan(\beta-\psi)|$.

*Proof.* (a) Let $\|x\|=\inf\{\lambda>0:x\in\lambda M\}$ be the gauge of $M$, so $\|e(\psi)\|=1/\rho(\psi)$. It equals
$h_{M^\circ}(x)$: by the bipolar theorem $M=M^{\circ\circ}$, so $x\in\lambda M$ iff $\langle x,y\rangle\le\lambda$ for all
$y\in M^\circ$. By Schneider Thm 1.7.2, the directional derivative is
$h_{M^\circ}'(x;v)=\max_{y\in F(M^\circ,x)}\langle y,v\rangle$, where $F(M^\circ,x)=\{y\in M^\circ:\langle y,x\rangle=h_{M^\circ}(x)\}$.
For $x=e(\psi)$, the condition $\langle y,e(\psi)\rangle=1/\rho(\psi)$ means $\langle y,q(\psi)\rangle=1$. Elements $y\in M^\circ$ with
$\langle y,q(\psi)\rangle=1$ are exactly the vectors $y=v/h_M(v)$ with $v$ a unit outer normal at $q(\psi)$. Indeed, such a $y$
satisfies $\langle y,z\rangle\le1=\langle y,q\rangle$ for $z\in M$, so $y/|y|$ is a normal at $q$ and $h_M(y)=1$. The converse is
immediate. With $v=e(\beta)$, $\beta\in B(\psi)$: $h_M(e(\beta))=\langle q(\psi),e(\beta)\rangle=\rho(\psi)\cos(\beta-\psi)$ and
$\langle e(\beta),e'(\psi)\rangle=\sin(\beta-\psi)$. Hence
$$h_{M^\circ}'(e(\psi);e'(\psi))=\max_{\beta\in B(\psi)}\frac{\tan(\beta-\psi)}{\rho(\psi)} .$$
The gauge is Lipschitz with constant $1/r_0$, and $|e(\psi+t)-e(\psi)-te'(\psi)|\le t^2/2$. So
$\|e(\psi+t)\|-\|e(\psi)+te'(\psi)\|=O(t^2)$, and the right derivative of $1/\rho$ at $\psi$ is the displayed maximum. The left
derivative is $-h_{M^\circ}'(e(\psi);-e'(\psi))$, the minimum. Since $1/\rho>0$ is continuous, $\rho'(\psi\pm)=-\rho(\psi)^2(1/\rho)'(\psi\pm)$.
(b) $\rho$ is Lipschitz on $\mathbb R$, hence absolutely continuous, and at almost every $\psi\in I$ its derivative exists
and equals $\rho'(\psi+)$. Integrate. ∎

*Check.* For the vertical line $x=1$ (normal angle $\frac\pi2$), $\rho(\psi)=1/\sin\psi$ and the formula gives
$\rho'=-\rho\tan(\frac\pi2-\psi)=-\cos\psi/\sin^2\psi$, which is correct.

**Lemma G2 (normals near a boundary point).** [proved] Let $\psi_0\in\mathbb R$.
(a) If $B(\psi_0)=\{\beta_0\}$, then $\beta^{(2)}(r):=\sup\{|\beta-\beta_0|:\ |\psi-\psi_0|\le r,\ \beta\in B(\psi)\}\to0$ as $r\downarrow0$.
(b) If $\max B(\psi_0)=\beta_0$, then $\beta^{(+)}(r):=\sup\{|\beta-\beta_0|:\ \psi_0<\psi\le\psi_0+r,\ \beta\in B(\psi)\}\to0$ as
$r\downarrow0$. If $\min B(\psi_0)=\beta_0$, the same holds for $\beta^{(-)}(r)$, defined with $\psi_0-r\le\psi<\psi_0$.

*Proof.* *Closedness.* Let $\psi_j\to\psi_0$, $\beta_j\in B(\psi_j)$, $\beta_j\to\beta^*$. For $z\in M$,
$\langle z-q(\psi_j),e(\beta_j)\rangle\le0$, and $q(\psi_j)\to q(\psi_0)$ since $\rho$ is continuous. So $e(\beta^*)$ is an
outer normal at $q(\psi_0)$. Moreover $|\beta^*-\psi_0|\le\frac\pi2$ and
$\rho(\psi_0)\cos(\beta^*-\psi_0)=\langle q(\psi_0),e(\beta^*)\rangle=h_M(e(\beta^*))>0$, so $\beta^*\in B(\psi_0)$.
(a) If not, there are $\psi_j\to\psi_0$ and $\beta_j\in B(\psi_j)$ with $|\beta_j-\beta_0|\ge c>0$. The $\beta_j$ are bounded
($|\beta_j-\psi_j|<\frac\pi2$), so a subsequence converges to some $\beta^*$ with $|\beta^*-\beta_0|\ge c$. By closedness
$\beta^*\in B(\psi_0)=\{\beta_0\}$, a contradiction.
(b) Let $\psi_0<\psi\le\psi_0+r$, $r<\pi$, and $\beta\in B(\psi)$. By (Mon), with $\psi_0<\psi<\psi_0+\pi$ and
$\beta_0\in B(\psi_0)$, we get $\beta\ge\beta_0$. If $\beta^{(+)}(r)\not\to0$, there are $\psi_j\downarrow\psi_0$ and $\beta_j\in B(\psi_j)$
with $\beta_j-\beta_0\ge c>0$, and a subsequence converges to $\beta^*\ge\beta_0+c$. By closedness $\beta^*\in B(\psi_0)$, which
contradicts $\max B(\psi_0)=\beta_0$. The second statement is symmetric (use (Mon) with the roles of the two points
exchanged). ∎

**Consequence (local Lipschitz constants).** By G1(b) and $|\beta-\psi|\le|\beta-\beta_0|+|\beta_0-\psi_0|+|\psi_0-\psi|$:
- in case (a) with $\beta_0=\psi_0$: $\operatorname{Lip}(\rho|_{[\psi_0-r,\psi_0+r]})\le\rho_{\max}\tan(\beta^{(2)}(r)+r)\to0$;
- in case (b) with $\beta_0=\psi_0$: $\operatorname{Lip}(\rho|_{[\psi_0,\psi_0+r]})\le\rho_{\max}\tan(\beta^{(+)}(r)+r)\to0$, and
  correspondingly on $[\psi_0-r,\psi_0]$.

(Whenever the argument of $\tan$ is $<\frac\pi2$; G1(b) is applied on the open interval, and the bound passes to the closed
one by continuity.) In words: at a boundary point where the radius is normal, the local Lipschitz constant of $\rho$ tends
to $0$ on every side to which the normal cone does not extend. No curvature bound and no $C^2$ are involved. This is the
classical upper semicontinuity of subdifferentials (normal cones), combined with their monotonicity in the plane.

## 3. The equation for $n=4$: three estimates

From now on $K$, $M$ are as in §1 with $R=Z=1$. The constants $C_1,C_2,C_3,\dots$ depend only on $\rho_{\max}$, $h_{\min}$,
$h_{\max}$, $\Lambda$ and, in Lemma 3.3, on $\sin(c-x_0)$; they never depend on the window variables $x,y,\gamma,\varepsilon$.
Since $1/h(\gamma)=1+\eta(\sin\gamma)$ for $0\le\gamma\le\frac\pi2$,
$$\chi(\gamma)=-h(\gamma)\,\eta(\sin\gamma),\qquad \chi'(\gamma)=-h(\gamma)^2\cos\gamma\ \eta'(\sin\gamma)\qquad(0<\gamma<\tfrac\pi2).\tag{3.1}$$

**Lemma 3.1 (equatorial normal $\leftarrow$ polar directions).** [proved] For $0<y\le\frac\pi4$, with
$m(y)=\sup_{0\le\psi\le y}|\varphi(\psi)|$,
$$|\chi(\tfrac\pi2-y)|\le C_1\,y^2\,m(y),\qquad|\chi'(\tfrac\pi2-y)|\le C_1\,y\,m(y).$$
*Proof.* Let $s=\cos y=\sin(\frac\pi2-y)\in[\frac1{\sqrt2},1)$. By (E) and $\eta(1)=0$, $s\eta(s)=-\int_s^1f(z)dz$. For $z\in[s,1]$,
$z=\sin\gamma'$ with $\gamma'\in[\frac\pi2-y,\frac\pi2]$, so $\frac\pi2-\gamma'\in[0,y]$ and $|f(z)|\le3\rho_{\max}^2m(y)$ by (1.1). As
$1-s\le y^2/2$: $|\eta(s)|\le\frac{3}{\sqrt2}\rho_{\max}^2y^2m(y)$. By (E$'$), $|\eta'(s)|\le\sqrt2(|f(s)|+|\eta(s)|)\le C\,m(y)$
(using $y\le1$). Now (3.1) gives $|\chi(\frac\pi2-y)|\le h_{\max}|\eta(s)|$ and $|\chi'(\frac\pi2-y)|=h^2\sin y\,|\eta'(s)|\le h_{\max}^2\,y\,C\,m(y)$. ∎

**Lemma 3.2 (polar normal $\leftarrow$ equatorial directions).** [proved] For $0<\gamma\le\frac\pi4$, with
$\mu(\gamma)=\sup_{\frac\pi2-\gamma\le\psi\le\frac\pi2}|\varphi(\psi)|$ (the quantity $q(\gamma)$ of paper Lemma `lem:polar`),
$$|\chi(\gamma)|\le C_2\,\mu(\gamma),\qquad|\chi'(\gamma)|\le C_2\,\mu(\gamma)/\gamma .$$
*Proof.* Let $s=\sin\gamma$. For $z\in[0,s]$, $z=\sin\gamma'$ with $\gamma'\in[0,\gamma]$, so $\frac\pi2-\gamma'\in[\frac\pi2-\gamma,\frac\pi2]$ and
$|f(z)|\le3\rho_{\max}^2\mu(\gamma)$. By (E), $|\eta(s)|\le3\rho_{\max}^2\mu(\gamma)$. By (E$'$), $|\eta'(s)|\le(|f(s)|+|\eta(s)|)/s\le6\rho_{\max}^2\mu(\gamma)/s$,
and $s\ge2\gamma/\pi$. Conclude with (3.1). ∎

**Lemma 3.3 (causal form at a tangency point).** [proved] Let $c\in(0,\frac\pi2)$ with $h(c)=1$, put $c'=\frac\pi2-c$, let
$\epsilon\in\{+1,-1\}$, and fix $x_0>0$ with $[c-x_0,c+x_0]\subset(0,\frac\pi2)$. For $0\le y\le x_0$,
$$|\chi(c+\epsilon y)|\le C_3\int_0^y|\varphi(c'-\epsilon y')|\,dy',\qquad|\chi'(c+\epsilon y)|\le C_3\big(|\varphi(c'-\epsilon y)|+|\chi(c+\epsilon y)|\big).$$
*Proof.* $\eta(\sin c)=1/h(c)-1=0$, so by (E) $s\eta(s)=\int_{\sin c}^sf(z)dz$ for $s=\sin(c+\epsilon y)$. Substitute
$z=\sin(c+\epsilon y')$, $y'\in[0,y]$ (monotone, as $[c-x_0,c+x_0]\subset(0,\frac\pi2)$), so $|dz|\le dy'$. By the reflection
identity, $f(\sin(c+\epsilon y'))=\rho(c'-\epsilon y')^3-1$, so by (1.1)
$|s\eta(s)|\le3\rho_{\max}^2\int_0^y|\varphi(c'-\epsilon y')|dy'$, with $s\ge s_0:=\sin(c-x_0)>0$. By (3.1), $|\chi|\le h_{\max}|\eta|$.
By (E$'$), $|\eta'(s)|\le(|f(s)|+|\eta(s)|)/s_0$ with $|f(s)|\le3\rho_{\max}^2|\varphi(c'-\epsilon y)|$ and $|\eta(s)|=|\chi(c+\epsilon y)|/h(c+\epsilon y)$.
By (3.1), $|\chi'|\le h_{\max}^2|\eta'|$. ∎

The windows are matched exactly: normals $c+\epsilon[0,y]$ are controlled by directions $c'-\epsilon[0,y]$ (causality of (E)
based at $\sin c$), and Lemma L compares $h$ and $\rho$ at the same angle.

## 4. Theorem E2: the two ends

**Theorem E2.** [proved] Let $K\subset\mathbb R^4$ be an origin-symmetric convex body of revolution solving (BP5),
normalized by $R=Z=1$. Then there is $\varepsilon>0$ such that $h\equiv1$ on $[0,\varepsilon]$ and on $[\frac\pi2-\varepsilon,\frac\pi2]$.
In addition, $\rho\equiv1$ on $[0,\varepsilon]$ and on $[\frac\pi2-\varepsilon,\frac\pi2]$.

*Proof.* **Step 0 (the only smallness used).** By (V2), $B(\frac\pi2)=\{\frac\pi2\}$. By Lemma G2(a) and its consequence
(with $\psi_0=\beta_0=\frac\pi2$),
$$\ell_e(r):=\operatorname{Lip}\big(\rho|_{[\frac\pi2-r,\frac\pi2+r]}\big)\longrightarrow0\qquad(r\downarrow0).$$
Since $h\in C^1(0,\pi)$ and $h'(\frac\pi2)=0$, also $\delta_e(y):=\sup\{|h'(\gamma)|/h(\gamma):|\gamma-\frac\pi2|\le y\}\to0$. Put
$$\tau(y):=y+\ell_e\big(y+\delta_e(y)\big)\qquad(0<y\le\tfrac\pi4).$$
$\tau$ is nondecreasing ($\ell_e$ and $\delta_e$ are nondecreasing), and $\tau(y)\to0$ as $y\downarrow0$.

**Step 1.** Lemma 3.1: $|\chi(\frac\pi2-y)|\le C_1y^2m(y)$ and $|\chi'(\frac\pi2-y)|\le C_1y\,m(y)$ for $0<y\le\frac\pi4$.

**Step 2 (equatorial direction $\leftarrow$ equatorial normal).** Let $0<y\le\frac\pi4$ and $\gamma=\frac\pi2-y$. Then $h$ is
differentiable at $\gamma$, and $|\sigma(\gamma)-\gamma|\le|h'(\gamma)|/h(\gamma)\le\delta_e(y)$. So the interval between $\gamma$ and
$\sigma(\gamma)$ lies in $[\frac\pi2-y-\delta_e(y),\frac\pi2+\delta_e(y)]$, where $\ell_e(y+\delta_e(y))$ is a Lipschitz constant of $\rho$.
Lemma L and Step 1 give
$$|\varphi(\tfrac\pi2-y)|\le|\chi(\tfrac\pi2-y)|+\frac{\ell_e(y+\delta_e(y))}{h_{\min}}|\chi'(\tfrac\pi2-y)|\le C_1'\,y\,m(y)\,\tau(y),
\qquad C_1'=C_1\max(1,h_{\min}^{-1}).$$

**Step 3 (polar normal $\leftarrow$ equatorial direction).** For $0<\gamma\le\frac\pi4$: since $\varphi(\frac\pi2)=0$ and by Step 2
with $y\le\gamma$ (monotonicity of $m$ and $\tau$), $\mu(\gamma)\le C_1'\gamma\,m(\gamma)\tau(\gamma)$. Lemma 3.2 gives
$$|\chi(\gamma)|\le C_2C_1'\,\gamma\,m(\gamma)\tau(\gamma),\qquad|\chi'(\gamma)|\le C_2C_1'\,m(\gamma)\tau(\gamma).$$

**Step 4 (polar direction $\leftarrow$ polar normal).** For $0<\gamma\le\frac\pi4$, $h$ is differentiable at $\gamma$, and Lemma L
with the global constant $\Lambda$ gives
$$|\varphi(\gamma)|\le|\chi(\gamma)|+\frac{\Lambda}{h_{\min}}|\chi'(\gamma)|\le C_*\,m(\gamma)\,\tau(\gamma),\qquad C_*=C_2C_1'(1+\Lambda/h_{\min}).$$

**Conclusion.** Let $0<\varepsilon\le\frac\pi4$. As $\varphi(0)=0$, Step 4 gives $m(\varepsilon)\le C_*\tau(\varepsilon)m(\varepsilon)$. Choose $\varepsilon$
with $C_*\tau(\varepsilon)\le\frac12$; since $m(\varepsilon)\le\rho_{\max}<\infty$, $m(\varepsilon)=0$. Then $\mu(\gamma)=0$ for $\gamma\le\varepsilon$ (Step 3),
so $\chi=0$ on $(0,\varepsilon]$ by Lemma 3.2 and $\varphi=0$ on $[\frac\pi2-\varepsilon,\frac\pi2]$. Lemma 3.1 gives $\chi=0$ on
$[\frac\pi2-\varepsilon,\frac\pi2)$, and $m(\varepsilon)=0$ is $\varphi=0$ on $[0,\varepsilon]$. Finally, $\chi(0)=\chi(\frac\pi2)=0$. ∎

*Remarks on E2.*
1. **Comparison with the earlier end arguments.** Steps 1–4 are steps (i)–(iv) of paper Theorem `thm:ends` ($n\ge6$),
   which are blind D's R4, with $k=1$. That proof uses the global constant $\Lambda$ in both Legendre steps and gains
   $\varepsilon^{2k-2}$, which is $1$ for $k=1$. This is why $n=4$ was left open there. Blind D's R6$^+$ assumed
   $\rho\in C^{1,1}$ near both ends, to get $\Lambda_\gamma\le C\gamma$ in both Legendre steps and the gain $\varepsilon^2$. A gain
   is needed in only one of the two Legendre steps, and a vanishing factor suffices instead of a power. At the equator
   this factor is $\ell_e$, which tends to $0$ by the non-ridge property (V2), and that property is proved from the equation.
2. **The pole would also do.** The pole is not a corner either: $B(0)=\{0\}$. If $B(0)\supset[-\alpha_0,\alpha_0]$ with
   $\alpha_0>0$, then $h(\alpha)=\cos\alpha$ for $|\alpha|\le\alpha_0$. So $\eta(s)=(1-s^2)^{-1/2}-1$ for $s\le\sin\alpha_0$, and (E)
   gives $f=(s\eta)'=(1-s^2)^{-3/2}-1$, i.e. $\rho(\psi)=1/\sin\psi$ for $\psi\in[\frac\pi2-\alpha_0,\frac\pi2]$. Then $\partial M$
   contains the segment $\{1\}\times[-\tan\alpha_0,\tan\alpha_0]$ (with the symmetry), so $h$ is not differentiable at
   $\frac\pi2$, contradicting (V2). [proved] Hence Step 4 could use the local constant at the pole instead. Neither
   alternative needs $C^{1,1}$.
3. **No accumulation hypothesis.** E2 holds for every solution. This is the non-formal counterpart of Theorem C(c)
   (infinite contact under $C^\infty$) and of the $k=1$ case of B Theorem 3.2 (formal jets). For $n\ge6$, paper Theorem
   `thm:ends` assumes $h(\frac\pi2-\beta)-1=O(\beta^{2k})$, i.e. that the derivatives of $\eta(\sqrt t)$ of orders $1,\dots,k-1$
   vanish at $t=1$, and that hypothesis comes from accumulation. For $k=1$ the condition is empty: Lemma 3.1 uses only
   $\eta(1)=0$, i.e. $R=1$.
4. **Consistency.** E2 agrees with Theorem C(a) for $R=Z=1$, which needs no hypothesis:
   $h(\frac\pi2-\beta)=h_K(e_1\cos\beta+e_4\sin\beta)=\cos\beta+\frac12\beta^2+o(\beta^2)=1+o(\beta^2)$. It also agrees with
   Theorem C(b) when C(b)'s hypothesis (twice differentiable at the equator) holds: $h(\alpha)=1+o(\alpha^2)$.

## 5. Theorem E1: no interior accumulation (only $h\in C^1$)

**Theorem E1.** [proved] Let $K$ be as in §4 ($n=4$, $R=Z=1$) and $a\in(0,\frac\pi2)$. Then the sign changes of $h-1$ do
not accumulate at $a$, neither from the right (that would mean $S^-_{(a,a+r)}(h-1)=\infty$ for every $r>0$) nor from the
left. Hence $\Sigma\cap(0,\frac\pi2)=\emptyset$.

*Proof.* Put $b=\frac\pi2-a$, $t_a=\sin^2a$, $t_b=\sin^2b$, and $\Phi(t)=\sqrt t\,\eta(\sqrt t)$ for $0<t\le1$. By (E),
$\Phi(t)=\int_0^{\sqrt t}f(z)\,dz$, so $\Phi\in C^1(0,1]$ with $\Phi'(t)=f(\sqrt t)/(2\sqrt t)$. Moreover $\Phi(t)$ has the sign of
$-\chi(\arcsin\sqrt t)$, $\Phi'(t)$ has the sign of $\varphi(\arccos\sqrt t)$, and $t\mapsto\arcsin\sqrt t$, $t\mapsto\arccos\sqrt t$ are
increasing, resp. decreasing, homeomorphisms of $(0,1)$ onto $(0,\frac\pi2)$.

**Step 1 (one-sided transfer).** *If the sign changes of $h-1$ accumulate at $a$ from the right (left), then they
accumulate at $b$ from the left (right).* This is the one-sided form of paper Proposition `prop:accum`(b) with $k=1$,
where $\Phi$ is the function of (`eq:Phik`) up to the constant factor. Suppose they accumulate from the right. Then by
(S3), applied to the increasing bijection $t\mapsto\arcsin\sqrt t$ of $(t_a,\sin^2(a+r))$ onto $(a,a+r)$, the sign changes
of $\Phi$ accumulate at $t_a$ from the right. Let $w_0<\dots<w_m$ in $(t_a,t_a+r')$ carry alternating nonzero values of $\Phi$. By
the mean value theorem there are $\xi_i\in(w_{i-1},w_i)$ with $\Phi'(\xi_i)=(\Phi(w_i)-\Phi(w_{i-1}))/(w_i-w_{i-1})$, which has the
sign of $\Phi(w_i)$. So $\Phi'$ has at least $m-1$ sign changes in $(t_a,t_a+r')$, and its sign changes accumulate at $t_a$
from the right. By (S3), applied to the decreasing bijection $t\mapsto\arccos\sqrt t$ of $(t_a,t_a+r')$ onto
$(\arccos\sqrt{t_a+r'},b)$, the sign changes of $\varphi$ accumulate at $\arccos\sqrt{t_a}=\frac\pi2-a=b$ from the left. By (V5)
on $U=(b-r,b)$ (the lemma states the one-sided equivalence explicitly), so do those of $h-1$. The other case is the
same with left and right exchanged.

By Step 1, accumulation at $a$ from the left gives accumulation at $b$ from the right. It therefore suffices to show that
**accumulation from the right is impossible at every $a\in(0,\frac\pi2)$**; the left case at $a$ is the right case at $b$.
So assume the sign changes of $h-1$ accumulate at $a$ from the right. By Step 1 they accumulate at $b$ from the left.

**Step 2 (tangency).** Between two alternating witnesses $\chi$ has a zero, so the zeros of $\chi$ accumulate at $a$ from
the right and at $b$ from the left. By continuity $\chi(a)=\chi(b)=0$. By Rolle's theorem the zeros of $\chi'$ accumulate
at the same points, and since $\chi\in C^1(0,\frac\pi2]$, $\chi'(a)=\chi'(b)=0$. By (V4): $x_a=e(a)$, $x_b=e(b)$, $\sigma(a)=a$,
$\sigma(b)=b$, $a\in B(a)$, $b\in B(b)$.

**Step 3 (no corner on the accumulating side).** $\max B(a)=a$ and $\min B(b)=b$. Indeed, if $a_2:=\max B(a)>a$, then for
$\gamma\in(a,a_2]$ the point $e(a)$ is a support point with outer normal $e(\gamma)$. So $h(\gamma)=\langle e(a),e(\gamma)\rangle=\cos(\gamma-a)<1$,
$\chi<0$ on $(a,a_2]$, and $S^-_{(a,a_2)}(h-1)=0$, which contradicts accumulation from the right. Symmetrically, $\min B(b)<b$
would give $\chi<0$ on $[\min B(b),b)$, contradicting accumulation at $b$ from the left.

**Step 4 (one-sided smallness).** By Step 3, Lemma G2(b) and its consequence (with $\psi_0=\beta_0=a$, resp. $=b$),
$$\ell(r):=\max\Big(\operatorname{Lip}\big(\rho|_{[a,a+r]}\big),\ \operatorname{Lip}\big(\rho|_{[b-r,b]}\big)\Big)\longrightarrow0\qquad(r\downarrow0).$$
Also $\delta(x):=\sup\{|h'(\gamma)|/h(\gamma):\gamma\in[a,a+x]\cup[b-x,b]\}\to0$ as $x\downarrow0$ ($h\in C^1$, $h'(a)=h'(b)=0$).

**Step 5 (Lemma L on the one-sided windows).** Fix $x_0>0$ with $[a-x_0,a+x_0]\cup[b-x_0,b+x_0]\subset(0,\frac\pi2)$ and
$x_0+\delta(x_0)<\frac\pi2$. Let $0<x\le x_0$.
- *Window at $a$.* Let $\gamma\in(a,a+x]$. Then $\sigma(\gamma)\ge a$. Otherwise $a-\frac\pi2<\gamma-\frac\pi2<\sigma(\gamma)<a$, and (Mon)
  with $\psi_0=\sigma(\gamma)<\psi_1=a<\psi_0+\pi$, $\beta_0=\gamma\in B(\sigma(\gamma))$ (V4) and $\beta_1=a\in B(a)$ gives $\gamma\le a$,
  which is false. Also $\sigma(\gamma)\le\gamma+\delta(x)\le a+x+\delta(x)$. So the interval between $\gamma$ and $\sigma(\gamma)$ lies in
  $[a,a+x+\delta(x)]$; this also holds for $\gamma=a$, where $\sigma(a)=a$. Lemma L gives
  $$|\varphi(\gamma)-\chi(\gamma)|\le\frac{\ell(x+\delta(x))}{h_{\min}}\,|\chi'(\gamma)|\qquad(a\le\gamma\le a+x).$$
- *Window at $b$.* Let $\gamma\in[b-x,b)$. Then $\sigma(\gamma)\le b$. Otherwise $b<\sigma(\gamma)<\gamma+\frac\pi2<b+\pi$, and (Mon) with
  $\psi_0=b$, $\psi_1=\sigma(\gamma)$, $\beta_0=b$, $\beta_1=\gamma$ gives $b\le\gamma$, which is false. Also $\sigma(\gamma)\ge b-x-\delta(x)$. So the
  interval lies in $[b-x-\delta(x),b]$, and the same inequality holds for $b-x\le\gamma\le b$.

**Step 6 (the loop).** For $0\le y\le x$ put $u_1(y)=\chi(a+y)$, $u_2(y)=\chi(b-y)$, $v_1(y)=\varphi(a+y)$, $v_2(y)=\varphi(b-y)$.
Lemma 3.3 with $c=a$, $\epsilon=+1$ ($c'=b$), and with $c=b$, $\epsilon=-1$ ($c'=a$), gives
$$|u_1(y)|\le C_3\int_0^y|v_2|,\quad|\chi'(a+y)|\le C_3(|v_2(y)|+|u_1(y)|),\qquad |u_2(y)|\le C_3\int_0^y|v_1|,\quad|\chi'(b-y)|\le C_3(|v_1(y)|+|u_2(y)|).$$
Step 5 gives $|v_1-u_1|\le\ell_x|\chi'(a+y)|/h_{\min}$ and $|v_2-u_2|\le\ell_x|\chi'(b-y)|/h_{\min}$, with $\ell_x=\ell(x+\delta(x))$. Choose
$x\in(0,x_0]$ so small that $C_3\ell_x/h_{\min}\le\frac14$ (Step 4). Then on $[0,x]$:
$|v_1|\le|u_1|+\frac14(|v_2|+|u_1|)$ and $|v_2|\le|u_2|+\frac14(|v_1|+|u_2|)$. Adding,
$\frac34(|v_1|+|v_2|)\le\frac54(|u_1|+|u_2|)$. The function $W=|u_1|+|u_2|$ is continuous on $[0,x]$, and
$$W(y)\le C_3\int_0^y(|v_1|+|v_2|)\le\tfrac53C_3\int_0^yW .$$
By induction $W(y)\le\|W\|_\infty(\frac53C_3y)^j/j!$ for all $j$, so $W\equiv0$ (Gronwall). Hence $h\equiv1$ on $[a,a+x]$,
contradicting the accumulation at $a$ from the right. ∎

*Remarks on E1.*
1. If the sign changes accumulate at $a$ (two-sidedly in the sense of (S4)), they accumulate from at least one side,
   because $S^-_{(a-r,a+r)}\le S^-_{(a-r,a)}+S^-_{(a,a+r)}+2$. So E1 gives $\Sigma\cap(0,\frac\pi2)=\emptyset$.
2. The case $a=b=\frac\pi4$ is included. Then the windows are $[\frac\pi4,\frac\pi4+x]$ and $[\frac\pi4-x,\frac\pi4]$, and Step 3
   gives $B(\frac\pi4)=\{\frac\pi4\}$.
3. **What replaces $C^2$.** R6 used $h\in C^2$ only to make the local Lipschitz constant of $\rho$ near $a$ and $b$ tend to
   $0$ (blind D, remarks on R6). Here this smallness comes from convexity (Lemma G2) on the side of accumulation. The only
   input from the equation is $h\in C^1$, which (V2) provides. A corner of $\partial M$ at $e(a)$ on the non-accumulating
   side is allowed and harmless: the loop never looks at that side, because (E) is causal from $\sin a$ and $\sin b$, and
   because of the location of $\sigma(\gamma)$ (Step 5).
4. This is the "one-sided version" sketched in blind D (remarks on R6, three bullets): the normal-cone observation is
   theirs. Steps 4–5 (why the one-sided Lipschitz constant tends to $0$, and why the comparison arc stays on the correct
   side) and the complete loop are written out here.

## 6. Theorem E3: (BP5) bodies of revolution in $\mathbb R^4$ are ellipsoids

**Theorem E3.** [proved, given E1, E2 and (V1)–(V6)] Let $K\subset\mathbb R^4$ be an origin-symmetric convex body of
revolution satisfying (BP5), with $R=h_K(e_1)$, $Z=h_K(e_4)$. Then $K=E_{R,Z}$. No smoothness is assumed.

*Proof.* By (V1) we may assume $R=Z=1$; we must show $K=B^4$. By Theorem E2, $h-1\equiv0$ on $(0,\varepsilon)$ and on
$(\frac\pi2-\varepsilon,\frac\pi2)$, so $0\notin\Sigma$ and $\frac\pi2\notin\Sigma$. By Theorem E1, $\Sigma\cap(0,\frac\pi2)=\emptyset$. So $\Sigma=\emptyset$,
and by (S4), $S^-_{(0,\pi/2)}(h-1)<\infty$. By (V6), $K=B^4$. ∎

**Corollary E4.** [proved, given E3 and Theorem D4 (verified)] In every even dimension $n\ge4$, every origin-symmetric
convex body of revolution satisfying (BP5) is an ellipsoid.

**Corollary E5.** [proved, given E3] In $\mathbb R^4$: Lemma F of the paper (and of `NOTE.md`) holds, and so does Lemma N$_4$.
Theorem C(c) holds in the stronger form $K=E_{R,Z}$, and Theorem C(d),(e), Theorem G(b) ($n=4$), Theorem H(b) and
Proposition `prop:n4` are special cases.

What E3 uses: (V1) normalization; (V2) the equation (E), $H\in C^1(0,1]$ and the non-ridge property (paper `lem:R4`, B
Prop. 1.2); (V3) monotonicity of normals; (V4) support points of a differentiable support function; (V5) the same-arc
crossing lemma (only in E1, Step 1); (V6) Theorem C1 with the sign-change facts (S1)–(S4); and Lemma L and Lemmas G1, G2,
3.1–3.3 with proofs here. Lemma L has been checked by one pass only (blind D); its proof is two lines (§2). No constant is
computed: in every absorption only the existence of a constant independent of the window matters.

## 7. Remarks: what the regularity hypotheses of the fourth pass were really used for

- **Interior (R6, paper `prop:n4`(a)).** $h\in C^2$ near $a$ and $\frac\pi2-a$ entered only through
  $\ell(x)=\sup|\rho'|\to0$ near $a$ and $b$. What is needed is the one-sided statement of E1, Step 4. That statement
  follows from: (i) the radius is normal at the tangency point ($h(a)=1$, $h'(a)=0$); (ii) the normal cone there does not
  extend to the side of accumulation (otherwise $h<1$ on that side); (iii) upper semicontinuity and monotonicity of normals.
- **Ends (R6$^+$, paper `prop:n4`(b)).** $\rho\in C^{1,1}$ near $0$ and $\frac\pi2$ entered only through $\Lambda_\gamma\le C\gamma$ in
  the two Legendre steps of the loop. The loop closes as soon as $\tau(\varepsilon)\to0$, a product of the vanishing factor
  from one Legendre step and the bounded factor from the other. One vanishing factor is supplied by the non-ridge property
  at the equator, and another, which is not needed, by the non-corner property at the pole (Remark 2 after E2).
- **Smallest missing lemma.** For the target ($n=4$ without smoothness) there is none left, if E1 and E2 survive the
  audit. The open parts of N112 are unchanged: odd $n\ge3$ (even for bodies of revolution, where the half-order Abel step
  is nonlocal; C §5, D §6) and bodies that are not of revolution.

**Points for the auditors** (where an error would most likely hide):
1. (Mon) in the present convention (V3): orientation of normal and polar angles under $e(\gamma)=u(\frac\pi2-\gamma)$; its
   uses in Lemma G2(b) and in E1, Step 5 ($\sigma(\gamma)\ge a$ on $(a,a+x]$, $\sigma(\gamma)\le b$ on $[b-x,b)$).
2. Lemma G1(a): the formula for one-sided derivatives of $\rho$ through the face $F(M^\circ,e(\psi))$ and Schneider Thm 1.7.2.
3. Lemma G2: closedness of the graph of the normal cone map, including that limits of normal angles stay in $B(\psi_0)$.
4. E2, Step 2: the comparison arc of Lemma L at $\frac\pi2-y$ lies within $y+\delta_e(y)$ of $\frac\pi2$, so its Lipschitz constant
   is at most $\ell_e(y+\delta_e(y))$.
5. E2: the constants $C_1,C_2,C_*$ do not depend on $\varepsilon$, and $\tau$ is nondecreasing with $\tau\to0$; the absorption is on
   one fixed window with $m(\varepsilon)<\infty$, so it is not circular.
6. E1, Step 1: the one-sided transfer (MVT inside $(t_a,t_a+r')$; $\arccos\sqrt t$ is decreasing), and (V5) on a one-sided
   interval.
7. E1, Step 3: a nondegenerate normal cone at $e(a)$ extending to the right forces $h<1$ just to the right of $a$.
8. E3: Theorem C1 for $k=1$, and the covering argument (S4).

## 8. Numerics [numerical; evidence only]

`code_E/check_E.py` (one thread, about 1.3 s); its output is in `code_E/check_E.txt`. The test bodies are explicit
convex bodies, not (BP5) solutions: no solution other than the ellipsoids is known, and E3 says there are none.
- **A. Lemma G1 on 200 random convex polygons.** At interior points of edges, $\rho'$ by central differences against
  $-\rho\tan(\beta-\psi)$: maximal relative error $2.2\cdot10^{-9}$. At 1188 vertices, one-sided difference quotients against
  the two one-sided formulas of G1(a): maximal relative error $1.2\cdot10^{-6}$ (step $10^{-6}$).
- **B. Decay of $\ell_e(r)$** for $|x|^p+|y|^p\le1$, $r=10^{-1},\dots,10^{-5}$:
  - $p=1$ (corner at $(1,0)$, the ridge case excluded by (V2)): $\ell_e\equiv1$, so it does not tend to $0$;
  - $p=1.2$, $1.5$, $1.8$ ($C^1$ but not $C^{1,1}$ at $(1,0)$, so the hypothesis of R6$^+$ fails): $\ell_e\to0$, with log-slopes
    $0.20$, $0.49$, $0.74\approx p-1$;
  - $p=3$: slope $1.00$; $p=2$: $\ell_e=0$.
- **C. Local Lemma L** at $\gamma=\frac\pi2-y$, $y\in[10^{-5},0.5]$, for $p\in\{1.2,1.5,1.8,2.5,4\}$: no violation of
  $0\le h-\rho\le\operatorname{Lip}(\rho|_{\rm arc})|\sigma-\gamma|\le\ell_e(y+\delta_e(y))|h'|/h$. The largest value of
  $(h-\rho)/(\ell_e(y+\delta_e(y))|h'|/h)$ is $0.84$.
- **D. One-sided corner** at $e(a)$ (the unit disc cut by the chord with normal angle $a_1<a$, so $B(a)=[a_1,a]$):
  $\rho'(a+)=0$ and $\rho'(a-)=0.202710=\tan(a-a_1)$, as G1 predicts. The Lipschitz constant on $[a,a+r]$ is $0$ and on
  $[a-r,a]$ it is $0.203$ for all $r$. Also $h-1=0$ on the circle side and $h-1=\cos(\gamma-a)-1<0$ on $[a_1,a]$, the mechanism of
  E1, Step 3.

## 9. Novelty

- **Theorem E3** ($n=4$, no smoothness) and **Corollary E4** (all even $n\ge4$): NEW AS FAR AS WE CAN TELL. The paper
  (§`sec:open`, Theorem H(b) and Lemma N$_4$) and `NOTE.md` list $n=4$ without smoothness as open. The literature searches
  recorded in the earlier hostile audits (works citing ANRY21, arXiv) found only local results, near ellipsoids. No new
  literature search was done in this pass.
- **Lemmas G1, G2** are classical convex analysis: Schneider Thm 1.7.2, closedness of the graph of the normal cone map,
  and monotonicity of normals in the plane. What is new is their use: they show that the smallness the Gronwall loops
  need is automatic.
- **Theorem E1** completes the one-sided sketch of blind D (remarks on R6), whose idea is to look only at the
  accumulating side. **Theorem E2** is blind D's loop R6$^+$ with its $C^{1,1}$ hypothesis removed. The observation that one
  vanishing factor suffices, and that the non-ridge property of `lem:R4` provides it, is new here.

## 10. Ledger

| Item | Statement | Status | Depends on |
|---|---|---|---|
| Lemma L | $0\le h-\rho\le\Lambda_\gamma\lvert\sigma-\gamma\rvert\le\Lambda_\gamma\lvert h'\rvert/h$ | [proved] (one pass before: blind D) | (V4) |
| G1 | one-sided derivatives of $\rho$ through the normals; local Lipschitz bound | [proved] | Schneider Thm 1.7.2, bipolar theorem |
| G2 | normals near a point with a unique, resp. extremal, normal | [proved] | (V3) |
| 3.1–3.3 | estimates from (E) at the equator, at the pole, at a tangency point | [proved] | (V2) |
| E2 | $h\equiv1$ near $0$ and $\frac\pi2$ ($n=4$, no hypothesis) | [proved] | (V2), L, G1, G2(a), 3.1, 3.2 |
| Remark 2 after E2 | the pole is not a corner | [proved] | (V2) |
| E1 | no interior accumulation ($n=4$, only $h\in C^1$) | [proved] | (V2)–(V5), (S1), (S3), L, G1, G2(b), 3.3 |
| E3 | every (BP5) body of revolution in $\mathbb R^4$ is $E_{R,Z}$ | [proved, given E1, E2, (V1)–(V6)] | E1, E2, (V1), (V6), (S4) |
| E4 | the same for all even $n\ge4$ | [proved, given E3 and D4] | E3, D4 (= paper Thm H(a), verified) |
| E5 | Lemma F, Lemma N$_4$ hold; C(c)–(e), G(b) ($n=4$), H(b), `prop:n4` are special cases | [proved, given E3] | E3 |
| $C^{1,1}$ of $\rho$ at the ends | derived directly from (E)? | not proved; not needed (true a posteriori, by E3) | — |
| Numerics A–D | G1, decay of $\ell_e$, local Lemma L, one-sided corner | [numerical] | `code_E/check_E.py` |
| odd $n$, bodies not of revolution | — | not attempted; N112 stays open | — |

Every item is unaudited. Missing lemma: none for the target, if E1 and E2 survive audit. The places where an error would
most likely hide are listed at the end of §7.
