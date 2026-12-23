Curated by Paata Ivanisvili

# Hostile audit B: measurable coefficients (E1) and the square of the logarithm (E2)

- **Audited.** E1: `blind_reconstruction_A.md` (md5 `3dbb643fd3e6e750758531bdc2885fc6`), §§0, 2 (Lemmas 2.1–2.5), 3 (Lemma 3.1), 4 (Lemma 4.1, Theorem 4.2 and
  the remark after it). E2: Remark R1 in `audit_hostile_A.md` (md5 `3f85bc500cd818ab96bc49780c158880`), §8, together with Steps 1–6 of §7 of `constructor_A.md`
  (md5 `9eef120d2e0b8f190ec599116855df35`), on which it rests.
- **Independence.** I had not seen this work before. I did not open `blind_statements_B.md` or `blind_reconstruction_B.md` and had no contact with the reconstructor.
- **Method.** Every line, constant, inclusion and quantifier was re-derived by hand. Algebraic identities were checked symbolically, constants and examples
  numerically (`code_audit_B/`; evidence only, never part of a proof). The proofs as written in §§2 and 4 were then read by two fresh readers (one for each
  section), who found no error; their corrections of wording are included.

## 1. Verdicts

| item | verdict |
|---|---|
| **E1**, quasiregular maps, every $K$ | **VALID WITH FIXES** (F1–F3: the places where $K\le2$ was used; all written out in §2) |
| **E1**, $\operatorname{div}(A\nabla u)=0$, $A$ measurable, not necessarily symmetric | **VALID WITH FIXES** (F4: the reduction and an explicit $K(\Lambda)$ were not written; done in §2.5) |
| **E1**, $\operatorname{div}(A\nabla F)+qF=0$, $A$ symmetric, $\lVert q\rVert_\infty\le\varepsilon(\Lambda)$ | **VALID WITH FIXES** (F5: the positive solution was only constructed for $\Delta+q$; done in §2.6; symmetry of $A$ is not needed, Remark 2.6) |
| **E2** | **VALID** (F6–F8 are clarifications) |

No gap and no error was found in either argument. §2 is a complete proof of E1 for all $K$ and can be cited as its source; §4 is a complete proof of E2 modulo the
verified Steps 1–4 of §7, the facts (F3), (F4) and Theorem 3 of `constructor_A.md`.

---

## 2. E1: statement and complete proof

### 2.0 Statements

$\mathbb D(a,r)=\{|z-a|<r\}$, $D_r=\mathbb D(0,r)$, $\mathbb D=D_1$; $|G|$ is Lebesgue measure.

**Theorem E1.** *For every $K\ge1$ there is $c(K)>0$ such that for every nonconstant $K$-quasiregular map $w=u+iv$ in $\mathbb D$ with $u(0)=0$*
$$|\{|z|<\tfrac14,\ u>0\}|\ \ge\ \frac{c(K)}{\log(3+\beta)},\qquad\beta=\log\frac{\sup_{|z|<3/4}|u|}{\sup_{|z|<1/8}|u|}.\tag{2.1}$$

**Corollary E1.1 (divergence form).** *Let $\Lambda\ge1$ and let $A:\mathbb D\to\mathbb R^{2\times2}$ be measurable, not necessarily symmetric, with
$\langle A(z)\xi,\xi\rangle\ge\Lambda^{-1}|\xi|^2$ and $|A(z)\xi|\le\Lambda|\xi|$ for a.e. $z$ and all $\xi\in\mathbb R^2$. Every real, continuous, nonconstant weak solution
$u\in W^{1,2}_{loc}(\mathbb D)$ of $\operatorname{div}(A\nabla u)=0$ with $u(0)=0$ satisfies (2.1) with $K=K(\Lambda)=\frac12(T+\sqrt{T^2-4})$, $T=\Lambda+\Lambda^3$.*

**Corollary E1.2 (zero order term).** *For every $\Lambda\ge1$ there are $\varepsilon(\Lambda),c(\Lambda)>0$ such that: let $A$ be as in Corollary E1.1 and symmetric, $q\in L^\infty(\mathbb D)$ real,
$\|q\|_\infty\le\varepsilon(\Lambda)$, and let $F\in W^{1,2}_{loc}(\mathbb D)$, $F\not\equiv0$, be a real continuous weak solution of $\operatorname{div}(A\nabla F)+qF=0$ with $F(0)=0$. Then
$|\{|z|<\frac14,F>0\}|\ge c(\Lambda)/\log(3+\beta_F)$, with $\beta_F$ defined as in (2.1) with $F$ in place of $u$.*

By the area distortion theorem of Astala and the harmonic case (NPS, Theorem 2.2) one gets only $c(K)(\log(3+\beta))^{-K}$; the point of E1 is that the exponent stays $1$. Here and below NPS is F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005), arXiv:math/0402412v2.

### 2.1 Conventions and facts

$K\ge1$ is fixed, $k=\frac{K-1}{K+1}$. A map $w\in C(\Omega)\cap W^{1,2}_{loc}(\Omega)$ is $K$-quasiregular if $|w_{\bar z}|\le k|w_z|$ a.e. (equivalently $|Dw|^2\le KJ_w$ a.e. for the operator norm), and
$K$-quasiconformal if it is also injective. $C,c>0$ depend only on $K$ (and on $\tau$ where shown) and may change from line to line; $C_3(K)$, $c_0(K)$, $c_1(K)$ are fixed.

- **(Q1)** (Stoilow factorization; Astala–Iwaniec–Martin, *Elliptic PDE and quasiconformal mappings in the plane*, §5.5.) If $w$ is $K$-quasiregular and nonconstant in $\mathbb D(a,R)$, then
  $w=W\circ h$ with a $K$-quasiconformal homeomorphism $h$ of $\mathbb D(a,R)$ onto $\mathbb D$, $h(a)=0$, and $W$ analytic and nonconstant in $\mathbb D$.
- **(Q2)** (Mori; Ahlfors, *Lectures on quasiconformal mappings*, Ch. III.C.) If $h:\mathbb D\to\mathbb D$ is $K$-quasiconformal, onto, $h(0)=0$, then $|h(z)-h(z')|\le16|z-z'|^{1/K}$, with the constant $16$ for every
  $K\ge1$; $h$ extends to a homeomorphism of the closed discs, and $h^{-1}$ has the same properties. Hence
$$|h(z)-h(z')|\ \ge\ \Bigl(\frac{|z-z'|}{16}\Bigr)^{K},\qquad 1-|h(z)|\ \ge\ \Bigl(\frac{1-|z|}{16}\Bigr)^{K}.\tag{2.2}$$
  (Second bound: let $\zeta\in\partial\mathbb D$ be nearest to $h(z)$ and $z'=h^{-1}(\zeta)\in\partial\mathbb D$; then $1-|h(z)|=|h(z)-h(z')|$ and $|z-z'|\ge1-|z|$.)
- **(Q3)** Let $\Sigma\subset\mathbb C$ be open and $\mathbf\Lambda:\Sigma\to\mathbf\Lambda(\Sigma)$ be $K$-quasiconformal. For almost every $t$ the map $\sigma\mapsto\mathbf\Lambda(\sigma+it)$ is absolutely continuous on every compact interval contained in
  $\{\sigma:\sigma+it\in\Sigma\}$ (apply the ACL property to the countably many closed rectangles in $\Sigma$ with rational corners); $|\partial_\sigma\mathbf\Lambda|^2\le KJ_{\mathbf\Lambda}$ a.e.; $\int_GJ_{\mathbf\Lambda}\le|\mathbf\Lambda(G)|$ for
  Borel $G\subset\Sigma$. Inverses of $K$-quasiconformal maps and compositions with conformal maps are $K$-quasiconformal.
- **(Q4)** Jensen's formula; Harnack's inequality; Borel–Carathéodory: $g$ analytic in $\mathbb D$, $g(0)=0$, $|\operatorname{Re}g|\le M$ imply $|g(\zeta)|\le\frac{2M|\zeta|}{1-|\zeta|}$; Chebyshev: a monic real polynomial of degree $l\ge1$
  has $\max_I|P|\ge2(d/4)^l$ on every interval $I$ of length $d$.

**Valence.** Let $w=u+iv$ be nonconstant and $K$-quasiregular in a disc $B$. For open $G\subset B$ and $c\in\mathbb R$ let $n(G,c)$ be the number of solutions $z\in G$ of $w(z)=ic$, counted with multiplicity (local degree of $w$ at $z$ =
order of the zero of $W-ic$ at $h(z)$; two factorizations differ by a conformal map, so the order does not depend on the factorization, nor on the disc in which one factorizes). Put $\mathcal N(G)=\sup_{c\in\mathbb R}n(G,c)\in\{0,1,\dots,\infty\}$. $\mathcal N$ is
monotone in $G$, invariant under similarities of the plane, and does not change when $w$ is replaced by $aw+ic$ ($a>0$, $c\in\mathbb R$). If $u(z)=0$ for some $z\in G$, then $\mathcal N(G)\ge1$ (take $c=v(z)$), and conversely.

### 2.2 Three lemmas

**Lemma 1 (averaged Jensen formula).** *Let $0<a<b<1$. There is $C(a,b)$ such that: if $W$ is analytic and nonconstant in $\mathbb D$ and takes every value $ic$, $c\in\mathbb R$, at most $p$ times in $\mathbb D$ (with multiplicity), $p\ge1$ an integer, then
$\max_{\bar D_b}|W-ic'|\le e^{C(a,b)p}\max_{\bar D_a}|W-ic'|$ for every $c'\in\mathbb R$.*

*Proof.* The hypothesis is invariant under $W\mapsto\kappa(W-ic')$, $\kappa>0$; so let $c'=0$ and $\max_{\bar D_a}|W|=1$. Let $b'=\frac{1+b}2$ and let $n(t,c)$ be the number of zeros of $W-ic$ in $D_t$ (with multiplicity). The difference of Jensen's formulas on the circles of radii $b'$ and $a$ (valid also if $W-ic$ vanishes at $0$ or on the circles) gives for every $c\in\mathbb R$
$$\frac1{2\pi}\int_0^{2\pi}\log|W(b'e^{i\theta})-ic|\,d\theta-\frac1{2\pi}\int_0^{2\pi}\log|W(ae^{i\theta})-ic|\,d\theta=\int_a^{b'}\frac{n(t,c)}t\,dt\le p\log\frac1a .$$
Let $L(\omega)=\frac12\int_{-1}^1\log|\omega-ic|\,dc$. If $|\omega|\le1$ then $L(\omega)\le\log2$. Always $L(\omega)\ge\log^+|\omega|-2$: for $|\omega|\ge2$ because $|\omega-ic|\ge\frac{|\omega|}2$; for $|\omega|<2$ because
$L(\omega)\ge\frac12\int_{-1}^1\log|\operatorname{Im}\omega-c|\,dc\ge\frac12\int_{-1}^1\log|c|\,dc=-1>\log2-2$. Average the displayed inequality over $c\in[-1,1]$ (Fubini: the negative part of $c\mapsto\log|\omega-ic|$ has integral at most $2$ over $[-1,1]$, and $W$ is bounded on the two circles):
$\frac1{2\pi}\int\log^+|W(b'e^{i\theta})|d\theta\le2+\log2+p\log\frac1a\le(3+\log\frac1a)p$. Since $\log^+|W|$ is subharmonic, $\log^+|W|\le\frac{b'+b}{b'-b}(3+\log\frac1a)p$ on $\bar D_b$. $\square$

**Lemma 2 (valence $\le$ growth).** *Let $0<\tau\le\frac14$ and let $w=u+iv$ be nonconstant and $K$-quasiregular in $\mathbb D(z_0,R)$. Then*
$$\mathcal N(\mathbb D(z_0,(1-\tau)R))\ \le\ C(K,\tau)\Bigl(1+\log\frac{\sup_{\mathbb D(z_0,R)}|u|}{\sup_{\mathbb D(z_0,\tau R)}|u|}\Bigr).$$

*Proof.* Let $z_0=0$, $R=1$, and let $M\ge m$ be the two suprema; if $M=\infty$ there is nothing to prove, so let $M<\infty$. Write $w=W\circ h$ as in (Q1), $h(0)=0$. Since $u=(\operatorname{Re}W)\circ h$ and $\operatorname{Re}W$ is harmonic and nonconstant, $u\not\equiv0$ on every open set; so $m>0$. By (2.2), $h(\bar D_{1-\tau})\subset\bar D_b$, $b=1-(\tau/16)^K$.
Let $c\in\mathbb R$ be such that $w=ic$ has a solution in $D_{1-\tau}$, and $W_c=W-ic$. So $W_c$ has a zero $\zeta_0\in\bar D_b$, and $|\operatorname{Re}W_c|\le M$ in $\mathbb D$. There is $\zeta_1\in h(D_\tau)\subset\bar D_b$ with $|W_c(\zeta_1)|\ge|\operatorname{Re}W(\zeta_1)|\ge\frac m2$.
Two points of $\bar D_b$ have pseudohyperbolic distance at most $b_1:=\frac{2b}{1+b^2}<1$. Let $b_2=\frac{1+b_1}2$ and $b'=\frac{b+b_2}{1+bb_2}<1$. Borel–Carathéodory for $W_c\circ T$, $T$ an automorphism of $\mathbb D$ with $T(0)=\zeta_0$, gives $|W_c|\le CM$ on $\bar D_{b'}$. Let $T_1$ be an automorphism of $\mathbb D$ with
$T_1(0)=\zeta_1$; then $T_1^{-1}(\bar D_b)\subset\bar D_{b_1}$ and $T_1(\bar D_{b_2})\subset\bar D_{b'}$. Jensen's formula for $W_c\circ T_1$ on the circle of radius $b_2$ gives
$$n(D_{1-\tau},c)\,\log\frac{b_2}{b_1}\ \le\ \log\frac{\max_{\bar D_{b'}}|W_c|}{|W_c(\zeta_1)|}\ \le\ \log\frac{2CM}m .\qquad\square$$

**Lemma 3 (minimum modulus on continua).** *There is $C_3(K)\ge1$ such that: if $w$ is nonconstant and $K$-quasiregular in $\mathbb D(z_0,R)$, $\mathcal N(\mathbb D(z_0,R))\le p$ with an integer $p\ge1$, $c\in\mathbb R$, and $Y\subset\bar{\mathbb D}(z_0,\frac R4)$ is compact and connected with
$\operatorname{diam}Y\ge\frac R8$, then $\max_Y|w-ic|\ge e^{-C_3(K)p}\max_{\bar{\mathbb D}(z_0,R/2)}|w-ic|$.*

*Proof.* Let $z_0=0$, $R=1$, $c=0$, $w=W\circ h$, $h(0)=0$. By (2.2), $h(\bar D_{1/2})\subset\bar D_b$ with $b=1-32^{-K}$, and $Y'=h(Y)\subset\bar D_b$ is compact and connected and contains two points at distance at least $d_0:=128^{-K}$. Choose $b'\in[\frac{1+b}2,\frac{3+b}4]$ such that $W\ne0$ on $|\zeta|=b'$. Let
$\zeta_1,\dots,\zeta_l$ be the zeros of $W$ in $D_{b'}$, counted with multiplicity; $l\le p$, since $0=i\cdot0$ (for $l=0$ the products below are empty and equal $1$). Put $M'=\max_{\bar D_{b'}}|W|$, $M_b=\max_{\bar D_b}|W|$. Lemma 1 with the radii $b<\frac{3+b}4$ gives $M'\le e^{Cp}M_b$. Let $\mathfrak B(\zeta)=\prod_j\frac{b'(\zeta-\zeta_j)}{b'^2-\bar\zeta_j\zeta}$ and $G=W/\mathfrak B$. Then $G$ has no zeros in $D_{b'}$ and
$|W|\le|G|\le M'$ there. So $\log(M'/|G|)$ is a nonnegative harmonic function in $D_{b'}$; at a point of $\bar D_b$ where $|W|=M_b$ it is at most $\log(M'/M_b)\le Cp$; by Harnack it is at most $C'p$ on $\bar D_b$. Hence $|G|\ge e^{-C'p}M'\ge e^{-C'p}M_b$ on $\bar D_b$. Each factor of $\mathfrak B$ has modulus at least
$\frac{|\zeta-\zeta_j|}{2b'}\ge\frac12|\zeta-\zeta_j|$. Let $\pi$ be the orthogonal projection onto the line through the two points of $Y'$ found above. $\pi(Y')$ contains an interval $I$ of length $d_0$, and $|\zeta-\zeta_j|\ge|\pi(\zeta)-\pi(\zeta_j)|$. By Chebyshev there is $\zeta\in Y'$ with $\prod_j|\zeta-\zeta_j|\ge(d_0/4)^l$.
So $|W(\zeta)|\ge(d_0/8)^le^{-C'p}M_b\ge e^{-C_3p}\max_{\bar D_{1/2}}|w|$. $\square$

### 2.3 The key lemma

**Lemma 4.** *Let $c_0(K)=\dfrac\pi{8KC_3(K)}\in(0,1)$. Let $w=u+iv$ be nonconstant and $K$-quasiregular in $\mathbb D(z_0,R_0)$, $0<\rho\le r$, $r+5\rho<R_0$, and $\nu:=\mathcal N(\mathbb D(z_0,r))\ge1$. If $\mathcal N(\mathbb D(z_0,r+5\rho))\le2\nu$, then*
$$|\{u>0\}\cap\mathcal A|\ \ge\ c_0(K)\,\rho^2,\qquad\mathcal A=\{r-\rho\le|z-z_0|\le r+\rho\}.$$

*Proof.* Let $w=W\circ h$, $h:\mathbb D(z_0,R_0)\to\mathbb D$, $\Omega=h(\mathbb D(z_0,r))$, $E=\{u>0\}$. *Finiteness:* choose $R$ with $r+5\rho<R<R_0$; $w$ is bounded on $\mathbb D(z_0,R)$ and nonconstant there, so Lemma 2 with a small $\tau$ gives $\mathcal N(\mathbb D(z_0,r+5\rho))<\infty$, and $\nu<\infty$.

*Step 1 (a generic level).* As $\nu$ is a finite supremum of integers, there is $c_*\in\mathbb R$ with $n(\mathbb D(z_0,r),c_*)=\nu$. By Rouché's theorem in small disjoint discs in $\Omega$ about the zeros of $W-ic_*$ in $\Omega$, for real $c$ near $c_*$ the function $W-ic$ has at least $\nu$, hence exactly $\nu$, zeros in $\Omega$.
$W$ is nonconstant, so it has at most countably many critical points in $\mathbb D$. Hence $c$ can be chosen so that $ic$ is not a critical value of $W$ (for critical points anywhere in $\mathbb D$). Replace $w$ by $w-ic$; $u$, $E$, $\mathcal N$ do not change. Now $W$ has exactly $\nu$ zeros $\zeta_1,\dots,\zeta_\nu$ in $\Omega$, they are
distinct, and $W'\ne0$ at every zero of $W$ in $\mathbb D$.

*Step 2 (stars).* For $1\le i\le\nu$, $|t|<\frac\pi2$ and $X>0$ there is at most one curve $\gamma:[0,X]\to\mathbb D$ with $\gamma(0)=\zeta_i$, $W(\gamma(x))=xe^{it}$ and $W'(\gamma(x))\ne0$ for $0\le x\le X$ (the set where two such curves agree is closed, and open because $W$ is locally injective at their points), and there is one for small $X$. Let
$X_i(t)\in(0,\infty]$ be the supremum of the admissible $X$, $\gamma_i^t:[0,X_i(t))\to\mathbb D$ the resulting curve, $S_i=\{xe^{it}:|t|<\frac\pi2,0<x<X_i(t)\}$ and $G_i(xe^{it})=\gamma_i^t(x)$. *$S_i$ is open, $G_i$ is analytic and injective, $W\circ G_i=\mathrm{id}$.* Let $x_1e^{it_1}\in S_i$. $W$ is injective on the compact arc
$\gamma_i^{t_1}([0,x_1])$, because its values $xe^{it_1}$ are distinct, and locally injective at its points; so it is injective on a neighbourhood $V$ of the arc. $(W|_V)^{-1}$ is analytic on the open set $W(V)$, which contains a convex neighbourhood $U$ of the segment $[0,x_1e^{it_1}]$. For $xe^{it}\in U$ the lift of $[0,xe^{it}]$ by $(W|_V)^{-1}$ starts at $\zeta_i$
and avoids critical points, so it is $\gamma_i^t|_{[0,x]}$. This gives the claim.

*Step 3 (disjointness).* If $G_i(\omega)=G_j(\omega')$, then $\omega=\omega'=xe^{it}$ by applying $W$, and $\gamma_i^t(x)=\gamma_j^t(x)$; by uniqueness of lifts, followed from $x$ back to $0$, $\zeta_i=\zeta_j$. So the open sets $G_i(S_i)$, $1\le i\le\nu$, are pairwise disjoint, and $\operatorname{Re}W>0$ on them; thus $h^{-1}(G_i(S_i))\subset E$.

*Step 4 (almost every ray leaves every compact set).* Let $\Theta$ be the set of $t\in(-\frac\pi2,\frac\pi2)$ such that $\{xe^{it}:x>0\}$ contains no critical value of $W$; the complement is countable. Let $t\in\Theta$. *Then $\gamma_i^t(x)$ leaves every compact subset of $\mathbb D$ as $x\uparrow X_i(t)$.* Otherwise $\gamma_i^t(x_k)\to\zeta_*\in\mathbb D$ for some
$x_k\uparrow X_i(t)$. Then $x_k=|W(\gamma_i^t(x_k))|\to|W(\zeta_*)|<\infty$, so $X_i(t)<\infty$ and $W(\zeta_*)=X_i(t)e^{it}$; since $t\in\Theta$, $W'(\zeta_*)\ne0$. So $W$ maps a neighbourhood $U_*$ of $\zeta_*$ homeomorphically onto a disc about $X_i(t)e^{it}$; for large $k$, $\gamma_i^t(x_k)\in U_*$, and the lift by $(W|_{U_*})^{-1}$ continues $\gamma_i^t$ beyond
$X_i(t)$ through points with $W'\ne0$: a contradiction. (Both cases $X_i(t)<\infty$ and $X_i(t)=\infty$ are covered; $W$ is finite everywhere, so a ray cannot end at an interior point for any other reason.)

*Step 5 (logarithmic coordinates).* $\Sigma_i=\{\sigma+it:|t|<\frac\pi2,\sigma<\log X_i(t)\}$ is open and $\mathbf\Lambda_i=h^{-1}\circ G_i\circ\exp:\Sigma_i\to E$ is injective and $K$-quasiconformal onto its image, with
$$w(\mathbf\Lambda_i(\sigma+it))=e^{\sigma+it},\qquad|w(\mathbf\Lambda_i(\sigma+it))|=e^\sigma .\tag{2.3}$$

*Step 6 (a short piece of each ray).* Let $t\in\Theta$ be such that $\Gamma(\sigma)=\mathbf\Lambda_i(\sigma+it)$ is absolutely continuous on compact subintervals of $(-\infty,\log X_i(t))$; by (Q3) almost every $t$ is of this kind. As $\sigma\to-\infty$, $\Gamma(\sigma)\to h^{-1}(\zeta_i)\in\mathbb D(z_0,r)$; as $\sigma\uparrow\log X_i(t)$, $\Gamma$ leaves
every compact subset of $\mathbb D(z_0,R_0)$. Let $\sigma_1$ be the first $\sigma$ with $|\Gamma(\sigma)-z_0|=r$ and $Q=\Gamma(\sigma_1)$. As $\bar{\mathbb D}(Q,\rho)\subset\mathbb D(z_0,R_0)$ is compact, there are a first $\sigma_3>\sigma_1$ with $|\Gamma(\sigma_3)-Q|=\rho$ and a first $\sigma_2\in(\sigma_1,\sigma_3)$ with $|\Gamma(\sigma_2)-Q|=\frac\rho2$. The set
$Y=\Gamma([\sigma_1,\sigma_2])\subset\bar{\mathbb D}(Q,\rho)$ is compact and connected with $\operatorname{diam}Y\ge\frac\rho2$. Lemma 3 applies in $\mathbb D(Q,4\rho)$ with $c=0$ and $p=2\nu$, because $\mathbb D(Q,4\rho)\subset\mathbb D(z_0,r+5\rho)$ and so $\mathcal N(\mathbb D(Q,4\rho))\le2\nu$. By (2.3), $|w|$ increases along $\Gamma$, so $\max_Y|w|=e^{\sigma_2}$, and
$$e^{\sigma_2}=\max_Y|w|\ \ge\ e^{-2C_3\nu}\max_{\bar{\mathbb D}(Q,2\rho)}|w|\ \ge\ e^{-2C_3\nu}|w(\Gamma(\sigma_3))|=e^{-2C_3\nu}e^{\sigma_3},\qquad\text{i.e.}\quad0<\sigma_3-\sigma_2\le2C_3\nu .$$
(Only the quotient of two values of $|w|$ in $\bar{\mathbb D}(Q,\rho)$ matters; the size of $|w|$ at $Q$ is irrelevant.) On $[\sigma_2,\sigma_3]$ the curve $\Gamma$ stays in $\bar{\mathbb D}(Q,\rho)\subset\mathcal A$ and its length is at least $\frac\rho2$. By Cauchy–Schwarz
$$\frac{\rho^2}4\ \le\ \Bigl(\int_{\sigma_2}^{\sigma_3}|\Gamma'|\,d\sigma\Bigr)^2\ \le\ 2C_3\nu\int_{\{\sigma:\,\mathbf\Lambda_i(\sigma+it)\in\mathcal A\}}|\partial_\sigma\mathbf\Lambda_i(\sigma+it)|^2\,d\sigma .$$

*Step 7 (area).* The last integral does not contain $\sigma_1,\sigma_2,\sigma_3$ and is measurable in $t$ (Tonelli). Integrate over $t\in(-\frac\pi2,\frac\pi2)$ and use (Q3):
$$\frac{\pi\rho^2}4\ \le\ 2C_3\nu\,K\iint_{\mathbf\Lambda_i^{-1}(\mathcal A)}J_{\mathbf\Lambda_i}\ \le\ 2KC_3\nu\,|\mathcal A\cap\mathbf\Lambda_i(\Sigma_i)| .$$
So $|\mathcal A\cap\mathbf\Lambda_i(\Sigma_i)|\ge\frac{\pi\rho^2}{8KC_3\nu}$ for $i=1,\dots,\nu$. These $\nu$ sets are disjoint subsets of $E\cap\mathcal A$, so $|E\cap\mathcal A|\ge\nu\cdot\frac{\pi\rho^2}{8KC_3\nu}=c_0(K)\rho^2$. $\square$

### 2.4 Iteration and proof of Theorem E1

**Lemma 5.** *Let $c_1(K)=c_0(K)/400$. Let $w$ be nonconstant and $K$-quasiregular in $\mathbb D(z_0,R_0)$, $0<l\le r$, $r+l<R_0$, $\mathcal N(\mathbb D(z_0,r))\ge1$, $\varepsilon=|\{u>0\}\cap\mathbb D(z_0,r+l)|$. Then $\varepsilon>0$ and $\mathcal N(\mathbb D(z_0,r+l))\ge2^{c_1l^2/\varepsilon-1}\,\mathcal N(\mathbb D(z_0,r))$.*

*Proof.* $u=(\operatorname{Re}W)\circ h$ has a zero in $\mathbb D(z_0,r)$, so by the maximum principle for the nonconstant harmonic function $\operatorname{Re}W$, $u>0$ somewhere there; so $\varepsilon>0$. Put $\rho=\frac{20\varepsilon}{c_0l}$. If $\rho>\frac l{20}$, then $c_1l^2/\varepsilon<1$ and the claim is the monotonicity of $\mathcal N$. Let $\rho\le\frac l{20}$,
$m=\lfloor\frac l{5\rho}\rfloor\ge4$ and $r_j=r+5j\rho$, $0\le j\le m$; then $r_m\le r+l<R_0$ and $\rho\le r_j$. The annuli $\mathcal A_j=\{r_j-\rho\le|z-z_0|\le r_j+\rho\}$, $0\le j\le m-1$, are disjoint and contained in $\mathbb D(z_0,r+l)$. By Lemma 4, $|\{u>0\}\cap\mathcal A_j|\ge c_0\rho^2$ whenever $\mathcal N(\mathbb D(z_0,r_{j+1}))\le2\mathcal N(\mathbb D(z_0,r_j))$. So this
happens for at most $\frac\varepsilon{c_0\rho^2}=\frac l{20\rho}$ indices. As $m\ge\frac l{5\rho}-1\ge\frac l{10\rho}$, for at least $\frac l{20\rho}$ indices $j\le m-1$ the (finite) valence more than doubles from $r_j$ to $r_{j+1}$. So $\mathcal N(\mathbb D(z_0,r+l))\ge2^{l/(20\rho)}\mathcal N(\mathbb D(z_0,r))$, and $\frac l{20\rho}=\frac{c_0l^2}{400\varepsilon}$. $\square$

**Proof of Theorem E1.** Let $\varepsilon$ be the area in (2.1). As $u(0)=0$, $\mathcal N(D_{1/8})\ge1$. Lemma 5 with $z_0=0$, $r=l=\frac18$, $R_0=1$ gives $\mathcal N(D_{1/4})\ge2^{c_1/(64\varepsilon)-1}$. Lemma 2 with $R=\frac34$, $\tau=\frac16$ ($(1-\tau)R=\frac58$, $\tau R=\frac18$) gives $\mathcal N(D_{1/4})\le\mathcal N(D_{5/8})\le C(1+\beta)$; here
$0\le\beta<\infty$, because $u$ is bounded on $D_{3/4}$ and not identically $0$ on $D_{1/8}$. So $\frac{c_1}{64\varepsilon}\le1+\log_2(C(1+\beta))\le C'\log(3+\beta)$. $\square$

### 2.5 Divergence form equations: proof of Corollary E1.1

Let $X=A\nabla u\in L^2_{loc}$. Since $\operatorname{div}X=0$ in $\mathcal D'(\mathbb D)$, the field $(-X_2,X_1)$ is curl free, so it is $\nabla v$ for some real $v\in W^{1,2}_{loc}(\mathbb D)$ (mollify, normalize the mean over $D_{1/2}$, use Poincaré's inequality). Let $w=u+iv$. Then a.e.
$$J_w=u_xv_y-u_yv_x=\langle A\nabla u,\nabla u\rangle\ge\Lambda^{-1}|\nabla u|^2,\qquad|\nabla u|^2+|\nabla v|^2=|\nabla u|^2+|A\nabla u|^2\le(1+\Lambda^2)|\nabla u|^2\le T\,J_w,\quad T=\Lambda+\Lambda^3 .$$
Where $\nabla u=0$ also $\nabla v=0$, so $Dw=0$. Elsewhere $Dw$ has singular values $s_1\ge s_2>0$, $J_w=s_1s_2$, $|\nabla u|^2+|\nabla v|^2=s_1^2+s_2^2$, so $\frac{s_1}{s_2}+\frac{s_2}{s_1}\le T$, i.e. $\frac{s_1}{s_2}\le K(\Lambda)=\frac12(T+\sqrt{T^2-4})$. As $J_w>0$, this is $|w_{\bar z}|\le k|w_z|$ with $k=\frac{K-1}{K+1}$. A
$W^{1,2}_{loc}$ solution of $w_{\bar z}=\mu w_z$, $|\mu|\le k$, has a continuous representative (it equals $W\circ h$ a.e. with $W$ analytic and $h$ quasiconformal, by the Stoilow factorization for $W^{1,2}_{loc}$ solutions). Its real part is $u$, since $u$ is continuous. So $w$ is $K(\Lambda)$-quasiregular, nonconstant, and $\operatorname{Re}w=u$. Apply Theorem E1. $\square$

*Other normalizations.* The proof only uses $|\xi|^2+|A\xi|^2\le T\langle A\xi,\xi\rangle$. If $A$ is symmetric with eigenvalues in $[\Lambda^{-1},\Lambda]$, then $T=\Lambda+\Lambda^{-1}$ and $K=\Lambda$. If $\langle A\xi,\xi\rangle\ge\Lambda^{-1}|\xi|^2$ and $\langle A^{-1}\xi,\xi\rangle\ge\Lambda^{-1}|\xi|^2$, then $T=2\Lambda$ and $K=\Lambda+\sqrt{\Lambda^2-1}$; this is
Alessandrini–Nesi (Ann. Acad. Sci. Fenn. Math. 34 (2009), arXiv:0707.0727), formulas (1.15)–(1.19) and Proposition 1.8, where the reduction for nonsymmetric $A$ is stated.

### 2.6 Zero order term: proof of Corollary E1.2

For $f\in L^\infty(\mathbb D)$ let $\mathcal Gf\in W^{1,2}_0(\mathbb D)$ be the solution of $-\operatorname{div}(A\nabla\mathcal Gf)=f$ (Lax–Milgram). By Gilbarg–Trudinger, *Elliptic partial differential equations of second order*, Theorem 8.16 (measurable coefficients, symmetry not assumed), $\|\mathcal Gf\|_\infty\le C_\Lambda\|f\|_\infty$; $\mathcal Gf$ is continuous in
$\mathbb D$ (De Giorgi–Nash). Let $\varepsilon(\Lambda)=\frac1{32C_\Lambda}$ and $\|q\|_\infty\le\varepsilon(\Lambda)$. The operator $f\mapsto\mathcal G(qf)$ has norm at most $\frac1{32}$ on $L^\infty$, so $\varphi=\sum_{i\ge0}(\mathcal Gq)^i1$ converges in $L^\infty$, $\varphi=1+\mathcal G(q\varphi)$, $|\varphi-1|\le\frac1{31}$, $\varphi\in W^{1,2}(\mathbb D)\cap C(\mathbb D)$,
$\operatorname{div}(A\nabla\varphi)+q\varphi=0$ weakly. Let $u=F/\varphi\in W^{1,2}_{loc}\cap C$. For $\eta\in C_c^\infty(\mathbb D)$ the functions $\varphi\eta$ and $F\eta$ are admissible test functions, $\varphi^2A\nabla u=\varphi A\nabla F-FA\nabla\varphi$, and
$$\int\langle\varphi^2A\nabla u,\nabla\eta\rangle=\int\langle A\nabla F,\nabla(\varphi\eta)\rangle-\int\langle A\nabla\varphi,\nabla(F\eta)\rangle+\int\eta\,\bigl(\langle A\nabla\varphi,\nabla F\rangle-\langle A\nabla F,\nabla\varphi\rangle\bigr)=\int qF\varphi\eta-\int q\varphi F\eta+0=0,$$
by the symmetry of $A$. So $\operatorname{div}(\varphi^2A\nabla u)=0$ with $\varphi^2A$ elliptic and bounded with the constant $(\frac{31}{30})^2\Lambda$. $u(0)=0$, $\{u>0\}=\{F>0\}$, and $u$ is not constant (else $u\equiv0$, $F\equiv0$). By Corollary E1.1, (2.1) holds for $u$, and $\beta_u\le\beta_F+\log\frac{32/31}{30/31}\le\beta_F+1$, $\log(4+\beta_F)\le2\log(3+\beta_F)$. So $c(\Lambda)=\frac12c(K)$ with $K=(\frac{31}{30})^2\Lambda$ works ($\varphi^2A$ is symmetric; see "Other normalizations"). $\square$

**Remark 2.6 (symmetry of $A$ is not needed; added in this audit).** Let $A$ be as in Corollary E1.1. The transposed matrix $A^T$ satisfies the same hypotheses with the same $\Lambda$. Let $\varphi$ be constructed as above for $A$ and $\psi$ in the same way for $A^T$: $\operatorname{div}(A^T\nabla\psi)+q\psi=0$, $|\psi-1|\le\frac1{31}$. Put $b=\psi A\nabla\varphi-\varphi A^T\nabla\psi$. The computation above shows $\operatorname{div}b=-q\varphi\psi+q\varphi\psi=0$, and, with $F=\varphi u$,
$0=\psi\,(\operatorname{div}(A\nabla F)+qF)=\operatorname{div}(\varphi\psi A\nabla u)+\langle b,\nabla u\rangle$ in the weak sense: testing the equation of $F$ with $\psi\eta$ and the equation of $\varphi$ with $u\psi\eta$, $\eta\in C_c^\infty(\mathbb D)$, one gets $\int\varphi\psi\langle A\nabla u,\nabla\eta\rangle=\int\eta\langle b,\nabla u\rangle$ (the equation of $\psi$ is used only for $\operatorname{div}b=0$). By Meyers' theorem (the global version in the disc, for $\varphi-1,\psi-1\in W^{1,2}_0(\mathbb D)$ and bounded right-hand sides; symmetry is not needed) $\|\nabla\varphi\|_p+\|\nabla\psi\|_p\le C'_\Lambda$ with some $p=p(\Lambda)>2$, so $b\in L^p(\mathbb D)$ and $b=(\theta_y,-\theta_x)$ with $\theta\in W^{1,p}(\mathbb D)$, $\theta(0)=0$, $\|\theta\|_\infty\le C'_\Lambda$ (another $C'_\Lambda$). As
$\langle b,\nabla u\rangle=\theta_yu_x-\theta_xu_y=\operatorname{div}(\theta J\nabla u)$, $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, we get $\operatorname{div}(B\nabla u)=0$ with $B=\varphi\psi A+\theta J$, $\langle B\xi,\xi\rangle=\varphi\psi\langle A\xi,\xi\rangle$, $|B\xi|\le C'_\Lambda|\xi|$, and Corollary E1.1 applies. So Corollary E1.2 holds without the symmetry of
$A$. (The two multipliers $\varphi,\psi$ are those of G. Alessandrini, *Strong unique continuation for general elliptic equations in 2D*, J. Math. Anal. Appl. 386 (2012), arXiv:1004.4527, Proposition 2.7, who treats all lower order terms; the step with $\theta$ is needed because his reduced equation still contains the drift $b$. The identities were checked symbolically, `code_audit_B/identities.py`. This remark goes beyond E1 as posed.)

### 2.7 Remarks on sharpness

1. *The order in $\beta$ is optimal for every $K$*: analytic functions are $K$-quasiregular, and for the harmonic polynomials $\operatorname{Re}P_N$ of NPS, Theorem 6.1, the area is at most $C/\log N$ while $\beta\le CN$.
2. *The best constant $c(K)$ in (2.1) tends to $0$ at least like $1/K$.* Let $M$ be the classical entire function, real on $\mathbb R$, with $M(s)=\exp(e^s)+O(1)$ in $\Pi=\{\operatorname{Re}s>0,|\operatorname{Im}s|<\pi\}$ and $|M|\le C_0$ outside $\Pi$ (the Cauchy integral of $\exp(e^s)$ over $\partial\Pi$); fix $x_0>0$ with $M(x_0)>C_0$ and put
   $u(x+iy)=\operatorname{Re}M(x_0+N(x+iKy))-M(x_0)$, the real part of a $K$-quasiregular map, $u(0)=0$. Then $\{u>0\}\subset\{|y|<\frac\pi{NK}\}$, so the area in (2.1) is at most $\frac\pi{NK}$, while $\log(3+\beta)\le CN$ for $N\ge N_0$, with $C$ and $N_0$ independent of $K$ (only $\operatorname{Re}s\le x_0+\frac{3N}4$ and the points $0<x<\frac18$ are used). Hence $c(K)\le C/K$, and this example also shows that the order in $\beta$ is optimal. The proof above gives a much smaller $c(K)$; the true dependence is not claimed.
3. *Problem N082 (does a bi-Lipschitz factorization exist?) is not touched:* no bi-Lipschitz or area-controlling factorization is used or obtained. Areas are never transported by $h$; only the inequality $(\text{length})^2\le K\cdot(\text{area})\cdot(\text{range of }\log|w|)$ is used in the original coordinates.

### 2.8 What changes with respect to `blind_reconstruction_A.md`

| place there | $K\le2$ | general $K$ |
|---|---|---|
| (0.1), (0.2) | $(\lvert z-z'\rvert/16)^2$, $((1-\lvert z\rvert)/16)^2$ | exponent $K$: (2.2) |
| (0.3) | $a=(\tau/32)^2$, $b$ from (0.2) | $a=(\tau/32)^K$, $b=1-(\frac{1-s}{16})^K$, $s=\frac{2(1-\tau)}{1+(1-\tau)^2}$. For E1 only $z_1=z_0$ is needed, and then $b=1-(\tau/16)^K$ |
| Lemma 2.1 | — | no change ($W$ is analytic) |
| Lemmas 2.2, 2.4 | constants $C_\tau$, $b=1-2^{-10}$ | $C(K,\tau)$, $b=1-32^{-K}$; not used for E1 |
| Lemma 2.3 | $C_\tau$ | $C(K,\tau)$ |
| Lemma 2.5 | $b=1-2^{-10}$, $d_0=2^{-14}$, $C_3$ absolute | $b=1-32^{-K}$, $d_0=2^{-7K}$, $C_3=C_3(K)$ |
| Lemma 3.1, Step 7 | factor $K\le2$, $c_0=\frac\pi{16C_3}$ | $c_0(K)=\frac\pi{8KC_3(K)}$ |
| Lemma 4.1 | $c_1=\frac{c_0}{400}$ | the same formula with $c_0(K)$ |
| Theorem 4.2 | $c$ absolute | $c(K)=c_1(K)/(64\,C'(K))$ |
| Lemma 1.1 | $\Delta+q$ | not used for Theorem E1; replaced by §2.6 for $\operatorname{div}(A\nabla\cdot)+q$ |

Steps 1–4 of Lemma 3.1 use only that $h$ is a homeomorphism and $W$ is analytic; Steps 5–7 depend on $K$ only through (Q3) and $C_3(K)$.

---

## 3. Line notes on E1 (the points named in the task)

The numbers 2.1–2.5, 3.1, 4.1, 4.2 are those of `blind_reconstruction_A.md`; Lemmas 2.1, 2.3, 2.5, 3.1, 4.1 and Theorem 4.2 there are Lemmas 1, 2, 3, 4, 5 and Theorem E1 in §2.

- **Averaged Jensen (2.1).** Correct. The only delicate points are the lower bound of $L$ for $|\omega|<2$ (minimum over $\operatorname{Im}\omega$ of $\int_{-1}^1\log|\operatorname{Im}\omega-c|dc$ is at $\operatorname{Im}\omega=0$, value $-2$) and Fubini; both are right. Numerical check: $\min(L-\log^+|\omega|+2)\approx1.00$.
- **Valence and growth (2.2, 2.3).** Correct. In 2.3 the point $\zeta_1$ is chosen by $|\operatorname{Re}W|\ge m/2$, which does not depend on $c$; this is why the bound is uniform in the level $c$. If $u$ is unbounded on the larger disc the statement is empty.
- **Minimum modulus (2.5).** Correct. $l\le p$ uses that the zeros of $W$ are solutions of $w=i\cdot0$, i.e. that the level is on the imaginary axis; it would fail for a level off the axis.
- **Generic level with exactly $\nu$ simple zeros.** Correct: a finite supremum of integers is attained; Rouché gives lower semicontinuity of $n(\cdot,c)$ in $c$; maximality gives equality; critical values are countable. That $W$ may have infinitely many other zeros outside $\Omega$ is harmless.
- **Stars, disjointness.** Correct. The lemma "locally injective + injective on a compact set $\Rightarrow$ injective near it" is used for a compact arc. The rays $|t|<\frac\pi2$ start at zeros of $W$, so the channels have $\operatorname{Re}W>0$, and channels of different zeros are disjoint as sets in $\mathbb D$.
- **Almost every ray leaves every compact set.** Correct; the exceptional $t$ are arguments of critical values, a countable set. This is only the elementary part of Gross' theorem. If $X_i(t)<\infty$ the ray ends at $\partial\mathbb D$ at a finite value of $|w|$; Step 6 does not use $X_i(t)=\infty$. A ray cannot end inside the annulus: an interior limit point is a regular point of $W$ for $t\in\Theta$, and
  $W$ has no poles. (For quasimeromorphic $w$ the statement would fail there.)
- **Absolute continuity on rays.** Correct with the exhaustion by rational rectangles; $\Sigma_i$ is open, not a rectangle, so this remark is needed.
- **$\sigma_3-\sigma_2\le2C_3\nu$ when $|w|$ is not small at the start.** Correct. Lemma 2.5 is homogeneous of degree one in $w$ and compares $\max_Y|w|$ with $\max_{\bar{\mathbb D}(Q,2\rho)}|w|$. In the written proof $\sigma_2$ is "a point of $[\sigma_1,\sigma_2']$"; since $|w|=e^\sigma$ increases along $\Gamma$, it is $\sigma_2'$ itself.
- **Length–area.** Correct; the dilatation enters once, in $|\partial_\sigma\mathbf\Lambda|^2\le KJ$.
- **Iteration (4.1).** Correct; $r_{j+1}\le r+l<R_0$ is what Lemma 3.1 needs, and "more than doubles" makes sense because valences on compactly contained discs are finite (Lemma 2.3).
- **Nonsymmetric $A$.** The remark after Theorem 4.2 is right but had no proof; see §2.5. Sanity check: $A=I+tJ$ gives $\operatorname{div}(A\nabla u)=\Delta u$, $w=u+i(\tilde u-tu)$ with $\tilde u$ the harmonic conjugate, $K+K^{-1}=2+t^2$; the identity in §2.5 gives the same (the general bound $K(\Lambda)$ is larger).
- **Positive solution.** For measurable symmetric $A$ it exists for small $q$ (§2.6). The symmetry of $A$ is used exactly once, for the cancellation $\langle A\nabla\varphi,\nabla F\rangle=\langle A\nabla F,\nabla\varphi\rangle$.

---

## 4. E2: statement and proof

**Theorem E2.** *Let $(S,g)$ be a compact connected surface without boundary with a $C^\infty$ metric. There are $\lambda_0\ge3$, $b>0$, depending only on $g$, such that for $\lambda\ge\lambda_0$, every real eigenfunction $f_\lambda\not\equiv0$ and every metric disc $D$ of radius $R\in[\lambda^{-1/2},\operatorname{inj}(S))$ with $\{f_\lambda>0\}\cap\frac12D\ne\varnothing$,*
$$\frac{\operatorname{Area}(\{f_\lambda>0\}\cap D)}{\operatorname{Area}(D)}\ \ge\ \frac b{\log\lambda}\Bigl(1+\log^2\min\bigl(R\sqrt\lambda,\log\lambda\bigr)\Bigr).$$

*Notation and input* (Steps 1–4 of §7 of `constructor_A.md`, re-derived, see §5; also (F3), (F4) and Theorem 3 there): $\sigma=\frac14\lambda^{-1/2}$; $S$ is partitioned into cells $Q$ of diameter at most $2\sigma$; for a cell containing a zero of $f=f_\lambda$, $\ell(Q)\in[0,H]$, $H=C_5(g)\log\lambda$, $p(Q)\in Q$ is a fixed zero of $f$ and $\mathsf a_Q\in(0,\frac\pi{16}]$ the rescaled positivity area near $p(Q)$. With absolute constants $c_0,\mathsf a_*$:
$$\mathsf a_Q\le\mathsf a_*\ \Longrightarrow\ \text{there is a cell }Q^+\text{ with }\ \ell(Q^+)\ge\ell(Q)+\frac{c_0}{4\mathsf a_Q},\quad d(p(Q),p(Q^+))\le\lambda^{-1/2};\tag{7.5}$$
$$\operatorname{Area}\Bigl(\{f>0\}\cap\bigcup_{Q\in\mathcal Q}B(p(Q),\sigma)\Bigr)\ \ge\ c(g)\,\sigma^2\sum_{Q\in\mathcal Q}\mathsf a_Q\quad\text{for every set }\mathcal Q\text{ of cells containing zeros of }f;\tag{7.6}$$
$c_gr^2\le\operatorname{Area}B(p,r)\le C_gr^2$ (left for $r\le\operatorname{diam}S$), and every disc $B(y,6\lambda^{-1/2})$ contains a zero of $f$ ($\lambda\ge\lambda_1(g)$).

**Proposition.** *Let $2^9\le K\le(\log\lambda)^{1/3}$, $\lambda\ge\lambda_0$, $R=K\lambda^{-1/2}$, $x\in S$. Then $\operatorname{Area}(\{f>0\}\cap B(x,R))\ge b_1(g)\dfrac{(\log K)^2}{\log\lambda}R^2$.*

*Proof.* **(i)** *Some zero $p\in B(x,\frac R2)$ has $\mathsf a_p>\mathsf a_*$.* Then the area is at least $\frac12\sigma^2\mathsf a_*=\frac{\mathsf a_*}{32K^2}R^2\ge\frac{\mathsf a_*}{32}(\log\lambda)^{-2/3}R^2$, and $(\log\lambda)^{-2/3}\ge\frac{(\log K)^2}{\log\lambda}$, because $(\log K)^2\le\frac19(\log\log\lambda)^2\le(\log\lambda)^{1/3}$ (the function $e^{y/3}-\frac{y^2}9$ is positive for $y\ge0$).

**(ii)** *$\mathsf a_p\le\mathsf a_*$ for all zeros $p\in B(x,\frac R2)$.* Let $\mathcal Q=\{Q:p(Q)\in B(x,\frac R2)\}$.

*Paths.* For $y\in B(x,\frac R4)$ let $Q_0(y)$ be the cell of a zero in $B(y,6\lambda^{-1/2})$ and $Q_{i+1}(y)=Q_i(y)^+$ as long as $p(Q_i(y))\in B(x,\frac R2)$. By (7.5) $d(p(Q_i(y)),y)\le(6.5+i)\lambda^{-1/2}$. Let $J$ be the largest integer with $2^{J+1}+7\le\frac K4$. For $i\le2^{J+1}$ this distance is less than $\frac R4$, so $Q_0(y),\dots,Q_{2^{J+1}}(y)$ are
defined and belong to $\mathcal Q$. By (7.5) $\ell$ increases strictly along the path, so these cells are distinct. Since $K\ge2^9$, $J\ge5$, and $2^{J+2}>\frac K4-7\ge\frac{121}{512}K$ gives $J-3>\log_2K-7.09\ge\frac15\log_2K$.

*Windows.* For $4\le j\le J$ let $\Delta_j(y)=\ell(Q_{2^{j+1}}(y))-\ell(Q_{2^j}(y))>0$. Then $\sum_{j=4}^J\Delta_j(y)\le H$, and by (7.5) $\sum_{2^j\le i<2^{j+1}}\frac{c_0}{4\mathsf a_{Q_i(y)}}\le\Delta_j(y)$. If at least $2^{j-1}$ of the $2^j$ terms had $\mathsf a_{Q_i}<\frac{c_02^j}{8\Delta_j(y)}$, the sum would exceed $2^{j-1}\cdot\frac{2\Delta_j(y)}{2^j}=\Delta_j(y)$.
So at least $2^{j-1}$ cells of the window have $\mathsf a_{Q_i}\ge\frac{c_02^j}{8\Delta_j(y)}$; their points $p(Q_i)$ lie in $B(y,3\cdot2^j\lambda^{-1/2})$, as $6.5+2^{j+1}\le3\cdot2^j$ for $j\ge3$.

*Averaging over starting points.* Let $Y$ be a maximal subset of $B(x,\frac R4)$ with mutual distances $\ge\lambda^{-1/2}$; $|Y|\ge\frac{c_g}{16C_g}K^2$. Let $\bar\Delta_j=|Y|^{-1}\sum_{y\in Y}\Delta_j(y)$. Then $\sum_{j=4}^J\bar\Delta_j\le H$. Fix $j$. By Markov's inequality at least half of the $y\in Y$ satisfy $\Delta_j(y)\le2\bar\Delta_j$. Let $Z_j$ be a maximal subset of these
$y$ with mutual distances $\ge6\cdot2^j\lambda^{-1/2}$. A disc of radius $6\cdot2^j\lambda^{-1/2}$ contains at most $C(g)4^j$ points of $Y$, so $|Z_j|\ge c(g)K^24^{-j}$. The discs $B(y,3\cdot2^j\lambda^{-1/2})$, $y\in Z_j$, are disjoint, and $p(Q)$ is a function of $Q$; so windows of different $y\in Z_j$ give different cells. Hence
$$\#\{Q\in\mathcal Q:\mathsf a_Q\ge\tau_j\}\ \ge\ |Z_j|\,2^{j-1}\ \ge\ n_j:=c_2(g)K^22^{-j},\qquad\tau_j:=\frac{c_02^j}{16\bar\Delta_j}\qquad(4\le j\le J).$$

*Rearrangement.* Let $a^*$ be the decreasing rearrangement of $(\mathsf a_Q)_{Q\in\mathcal Q}$, a step function on $(0,\infty)$. Then $a^*\ge\tau_j$ on $(0,n_j]$. The intervals $(n_{j+1},n_j]=(\frac12n_j,n_j]$ are disjoint, so by Cauchy–Schwarz, $(J-3)^2\le\sum_j\bar\Delta_j\sum_j\bar\Delta_j^{-1}$,
$$\sum_{Q\in\mathcal Q}\mathsf a_Q=\int_0^\infty a^*\ \ge\ \sum_{j=4}^J\frac{n_j}2\tau_j=\frac{c_0c_2}{32}K^2\sum_{j=4}^J\frac1{\bar\Delta_j}\ \ge\ \frac{c_0c_2}{32}K^2\frac{(J-3)^2}H\ \ge\ c(g)\frac{K^2(\log K)^2}{\log\lambda}.$$
The discs $B(p(Q),\sigma)$, $Q\in\mathcal Q$, lie in $B(x,R)$, and $\sigma^2K^2=\frac{R^2}{16}$; (7.6) finishes the proof. $\square$

*Proof of Theorem E2.* Let $\lambda_0$ be so large that, in addition to the conditions at the beginning of §7 of `constructor_A.md`, $(\log\lambda_0)^{1/3}\ge2^9$ and $(\log\lambda)^{1/3}\lambda^{-1/2}<\operatorname{inj}(S)$ for $\lambda\ge\lambda_0$. Let $K=R\sqrt\lambda\ge1$. If $K<2^9$, use Theorem 3 of `constructor_A.md` (ratio $\ge a/\log\lambda$) and $1+\log^2K<40$. If $K\ge2^9$, let $K_*=\min(K,(\log\lambda)^{1/3})\ge2^9$ and
$R_*=K_*\lambda^{-1/2}\le R$. If $R_*>\frac R2$, use the Proposition in $B(x,R_*)\subset D$; if $R_*\le\frac R2$, use it in the discs $B(x_i,R_*)$ for a maximal set of points $x_i\in B(x,\frac R2)$ with mutual distances $\ge2R_*$: they are disjoint, lie in $D$, and their number is at least $\frac{c_gR^2}{16C_gR_*^2}$. In both cases
$\operatorname{Area}(\{f>0\}\cap D)\ge b_2\frac{\log^2K_*}{\log\lambda}R^2$. Finally $\log K_*\ge\frac13\log\min(K,\log\lambda)$ and $\log K_*\ge1$, so $1+\log^2\min(K,\log\lambda)\le10\log^2K_*$. Divide by $\operatorname{Area}(D)\le C_gR^2$; $b=\min(\frac a{40},\frac{b_2}{10C_g})$ works. $\square$

**Remark 4.1.** $\lambda_0$ can be replaced by $3$ if $b$ is decreased: for $3\le\lambda<\lambda_0$ one has $1\le\min(R\sqrt\lambda,\log\lambda)\le\log\lambda_0$, so the factor $1+\log^2\min(\cdot)$ is at most $1+(\log\log\lambda_0)^2$ and Theorem 3 of `constructor_A.md` suffices.

---

## 5. Line notes on E2

- **Steps 1–4 of `constructor_A.md`, §7.** Re-derived, since E2 rests on (7.5) and (7.6). (7.1): $r_1-r_0>\frac3{32}$, $\sqrt2s_a=\frac1{32}\le\frac{r_0}2$, $\frac{3\sqrt2}5<1$. (7.2): $\frac34\cdot2^{11}=1536$; $D(x,8t)\subset\mathbb D$; $|\log|G'|-\log|G'(x)||\le\frac{\pi+1}3$ on $D(x,2t)$; three circles with $\alpha=\frac{\log(4/3)}{\log18}$;
  $26t=0.0127<\frac1{64}$; $\frac34+34t<1$. (7.4), (7.5): the loss of $1$ in $\ell(p(Q))\ge\ell(Q)-1$ is absorbed because $\frac{c_0}{4\mathsf a_Q}\ge2$. (7.6): overlap at most $25C_g/c_g$. All correct.
- **Windows.** The windows $[2^j,2^{j+1})$ are disjoint, so one path pays for all scales out of the same budget: $\sum_j\Delta_j(y)\le\ell(Q_{2^{J+1}})-\ell(Q_{16})\le H$. This is the whole gain over Step 5, where each scale $\rho$ was given the full budget $H$.
- **Averaging.** Needed because the good scales may depend on $y$. The average is over the fixed finite set $Y$; the subset with $\Delta_j(y)\le2\bar\Delta_j$ depends on $j$, which is allowed since the scales are combined only through the rearrangement.
- **Disjointness.** For fixed $j$, cells of different $y\in Z_j$ are different. Cells of different $j$ may coincide; the rearrangement does not need them to be different, because it uses only the counting function of the numbers $\mathsf a_Q$, $Q\in\mathcal Q$, each cell counted once.
- **Rearrangement.** $n_j$ need not be an integer; $a^*\ge\tau_j$ on $(0,N_j]$ with the integer $N_j=\#\{\mathsf a_Q\ge\tau_j\}\ge n_j$. No monotonicity of $\tau_j$ in $j$ is needed.
- **Ranges.** $K<2^9$: Theorem 3. $2^9\le K\le(\log\lambda)^{1/3}$: the Proposition. $K>(\log\lambda)^{1/3}$: packing by discs with $K_*=(\log\lambda)^{1/3}$. The restriction $K\le(\log\lambda)^{1/3}$ is used only in case (i).
- **Consistency with (D) and (D′) of the N083 sheet.** (D): ratio $\le8.1\,k(c)/\log\lambda_n$ on caps of radius $c/n$, $k(c)=\min\{k:j_{k,1}>c\}$; E2 gives $\ge b(1+(\log^+c)^2)/\log\lambda_n$ there. So (D) only forces $b\le\inf_c8.1\,k(c)/(1+(\log^+c)^2)\approx2.89$ (as $c\uparrow j_{1,1}$); for large $c$ there is no further restriction, since $k(c)/c\to1$. No conflict with a small constant $b$. (D′): $c_n\le C\log\log n$ and ratio $\le4.04\max(1,\log\log n)/\log n$, while E2 gives
  at most order $(\log\log\log n)^2/\log n$. No conflict. The recorded values for $n=2000$ (fraction $0.177$ for $k=1$, $c=3.6$ and $0.369$ for $k=2$, $c=5.05$; quoted from `audit_hostile_A.md`, §6) give $\text{ratio}\cdot\log\lambda_n/(1+\log^2c)=1.0$ and $1.5$. In (D) and (D′) the positivity set lies in $k$ thin strips of full length, for which $\mathsf a\asymp K/\log\lambda$ on $\asymp K$ cells per strip; this is far from the configuration that would make E2 sharp (a dyadic tree).

---

## 6. Fixes

- **F1** (`blind_reconstruction_A.md`, §0). Replace "Throughout $K\le2$" by a general $K$ and the exponent $2$ in (0.1), (0.2) and in $a=(\tau/32)^2$ by $K$.
- **F2** (Lemma 2.5, and 2.4). $b=1-32^{-K}$, $d_0=2^{-7K}$; $C_3$ depends on $K$.
- **F3** (Lemma 3.1, Step 7). Keep the factor $K$: $c_0(K)=\pi/(8KC_3(K))$. In Step 6 $\sigma_2=\sigma_2'$ (cosmetic).
- **F4** (remark after Theorem 4.2). Add the reduction for nonsymmetric $A$ with the formula for $K(\Lambda)$ and the continuity of $w$: §2.5.
- **F5** (zero order term). Lemma 1.1 covers only $\Delta+q$. For $\operatorname{div}(A\nabla\cdot)+q$ use §2.6; for nonsymmetric $A$ two multipliers are needed (Remark 2.6).
- **F6** (R1, "Step 6 is then unchanged"). In Step 6 replace $128$ by $2^9$; so $\lambda_0'$ must satisfy $(\log\lambda_0')^{1/3}\ge2^9$. For $K<2^9$ the constant is $b\le a/40$.
- **F7** (R1, case (i)). The extra condition $(\log\lambda)^{1/3}\ge(\log\log\lambda)^2$ can be dropped, since $\log K\le\frac13\log\log\lambda$.
- **F8** (optional). $\lambda_0=3$ is allowed after decreasing $b$ (Remark 4.1).

None of these changes an argument.

---

## 7. Attempts to break

1. **Area distortion.** Astala's theorem $|h(E)|\le C|E|^{1/K}$ is sharp for discs, $h(z)=z|z|^{1/K-1}$, $E=D_r$, and for Cantor type unions of small discs. Applied to $\{u>0\}=h^{-1}(\{\operatorname{Re}W>0\})$ it gives only $c(\log\beta)^{-K}$ (NPS, proof of Lemma 3.9). There is no contradiction with E1: the extremal sets are
   compressed as a whole and do not connect distant points, whereas each of the $\nu$ channels in Lemma 4 makes a step of length $\rho$ in the annulus. A channel is (up to a set of rays of measure zero) a family of curves of length $\ge\frac\rho2$ whose modulus is at least $c/\nu$; the modulus of a curve family changes under a $K$-quasiconformal map at most by the
   factor $K$, and $\text{area}\ge(\text{length})^2\cdot\text{modulus}$. So a thin strip of width $\delta$ and length $1$ can lose at most a factor $C(K)$ of its area, never a power of $\delta$. In the radial example the extremal distortion does occur, in the part of the strip within distance $\frac1N$ of the origin ($N^{-2}\to N^{-2K}$), but this part carries a negligible share of the area.
2. **Double exponentials composed with stretchings** (`examples_E1.py`). $w=M(x_0+N\psi(z))-M(x_0)$ with $M$ as in §2.7; area in $\{|z|<\frac14\}$ by Monte Carlo (relative error below $2\%$), $L=\log(3+\beta)$, $N=12,24,48,96$. Range of $\text{area}\cdot L$ over $N$ (for $\psi=\mathrm{id}$: 0.225–0.289), and, at the largest $N$, the order $L^{-K}$ that area distortion alone would allow:

| $\psi$ | $K=2$ | $K=4$ | $K=8$ | $K=16$ | $L^{-K}$ for $K=8$ |
|---|---|---|---|---|---|
| $x+iKy$ | 0.116–0.144 | 0.058–0.072 | 0.030–0.036 | 0.015–0.018 | $1\cdot10^{-15}$ |
| $Kx+iy$ | 0.50–0.58 | 1.06–1.17 | 2.2–2.3 | 4.4–4.7 | $2\cdot10^{-20}$ |
| $z\lvert z\rvert^{1/K-1}$ | 0.115–0.123 | 0.074–0.081 | 0.061–0.065 | 0.055–0.057 | $2\cdot10^{-16}$ |
| $z\lvert z\rvert^{K-1}$ | 0.44–1.15 | 0.48–2.6 | 0.31–1.04 | 0.34–0.35 | $6\cdot10^{-9}$ |
| radial stretchings $1/K$ in a chain of discs on the strip | 0.21–0.29 | 0.20–0.28 | 0.20–0.29 | 0.19–0.28 | $1\cdot10^{-15}$ |
| radial stretchings $K$ in the same discs | 0.25–0.29 | 0.28–0.30 | 0.30–0.32 | 0.32–0.34 | $1\cdot10^{-15}$ |

   For every $\psi$ the product stays bounded below as $N\to\infty$, as E1 claims; $K\cdot\text{area}\cdot L\ge0.22$ in all cases. For the affine map $\text{area}\cdot L\approx0.29/K$, which illustrates $c(K)\le C/K$ (§2.7).
3. **The crossing estimate for large $K$** (`rays_qr.py`). For polynomials composed with affine and radial stretchings, $K\le8$, also with half of the zeros crowded near a point of the circle $|z|=r$, the rays of Lemma 4 were followed numerically (about 2800 rays). The largest value of $(\sigma_3-\sigma_2)/\nu$ was $0.46$, with no growth in $K$.
4. **Rays that end early.** $W(\zeta)=\zeta$: all rays end on $\partial\mathbb D$ at the finite value $|w|=1$; Step 6 needs only that they leave $\bar{\mathbb D}(Q,\rho)$. In a disc the boundary can stop rays in a set of directions of positive measure; so Gross' star theorem in its usual form (continuation to $\infty$ for almost every direction) is false here, and it is not used.
   $W=\zeta^n$: the level $0$ is critical; after the shift of Step 1 the only critical value is $-ic$, whose argument $\pm\frac\pi2$ is outside $|t|<\frac\pi2$.
5. **Degenerate parameters.** $\nu=1$; $\rho=r$; $l=r$; zeros accumulating at $\partial\mathbb D$; $c$ with no solutions; $W$ with $l=0$ zeros in Lemma 3; $\beta=0$: all harmless. $u\ge0$ with $u(0)=0$ is excluded by the maximum principle for $\operatorname{Re}W$.
6. **Large antisymmetric part.** $A=I+tJ$: the solutions are harmonic, $K+K^{-1}=2+t^2$; E1 is true with a constant that is much too small, as expected.
7. **NPS (3.7)** states the lower Mori bound with the constant $\frac1{16}$; the correct constant is $16^{-K}$, as in (2.2). This does not matter there (bounded $K$) and is right in the audited file.
8. **E2, the counting step** (`windows_E2.py`). The chain windows – averaging – disjoint discs – rearrangement was executed literally on random arrow systems with random weights; every intermediate inequality held, and the resulting lower bound never exceeded $\sum\mathsf a_Q$. For hierarchical forests with branching ratios $2,\dots,64$ and optimal weights,
   $H\sum\mathsf a_Q/(N^2\log^2N)$ stays between $1.3$ and $10.2$ for $N\le3\cdot10^5$; for a fixed branching ratio it decreases slowly to a positive limit. So the abstract counting gives exactly the order $\log^2$, in agreement with `code_audit_A/cells_tree.py`.
9. **E2 against known upper bounds.** (D) and (D′) of the N083 sheet: §5. NPS Theorem 1.5 has radii far below $\lambda^{-1/2}$. No example with a ratio below $C(\log K)^2/\log\lambda$ on a disc of radius $K\lambda^{-1/2}$, $K$ large, is known.

## 8. Literature (21 December 2026)

**Verdicts.** *E1: not found in print; new as far as we can tell* (known for harmonic and analytic functions). *E2: not found in print; new as far as we can tell, with a warning about announced work.* The searches were made with the help of an assistant process; sources marked (*) were opened again by me for the statements used here.

*Closest to E1.*
- NPS, arXiv:math/0402412v2 (*): Theorem 2.2 is E1 for $K=1$ (up to the choice of discs); Theorem 3.2 and Lemma 3.9 treat $\operatorname{div}(\varphi^2\nabla u)=0$, $\varphi\approx1$, with the losses $(\log\log\beta^*)^{-1/2}$ and exponent $K$. The paper contains no statement or remark about general divergence form equations or measurable coefficients (§§1, 3, 7 read).
- Nazarov–Sodin, arXiv:math/0410341, Theorem 1.5: analytic functions and sectors only. Z. Wang, arXiv:2609.11444v2 (unrefereed) (*): harmonic functions, $n\ge3$; "No result for general variable-coefficient equations is asserted here." Mangoubi, arXiv:math/0703663: smooth coefficients, power bound. Nadirashvili, Ann. Inst. Fourier 41 (1991),
  Lemma 2: harmonic functions, compactness, no rate. Logunov–Malinnikova, arXiv:1908.01639, §3.7 (*): quotes NPS, no measurable coefficients.
- Planar equations with measurable coefficients: Alessandrini–Magnanini, SIAM J. Math. Anal. 25 (1994) (symmetric $A$, critical points, Stekloff functions); Alessandrini, Ann. Scuola Norm. Sup. Pisa 14 (1987); Alessandrini–Nesi, arXiv:0707.0727 (*); Alessandrini, arXiv:1004.4527 (*); Alessandrini–Escauriaza, arXiv:math/0606281 (three circles and doubling);
  Davey–Wang, arXiv:1709.09042; Zhu, arXiv:2304.09800; Iwaniec–Sbordone, Ann. Inst. H. Poincaré 18 (2001). None has a statement on the area of $\{u>0\}$. The book of Astala, Iwaniec and Martin was not available; its table of contents shows nothing on sign sets.
- $p$-valent functions and quasiregular value distribution: growth of $p$-valent functions (Hayman, *Multivalent functions*) and of mean $p$-valent quasiregular maps (Miniowitz, Israel J. Math. 38 (1981); J. London Math. Soc. 25 (1982)) is the classical relative of Lemmas 1–3. No result on the area of the preimage of a half-plane was found.
- One automatic search summary asserted the bound of E1 for measurable coefficients; the sources it named (NPS, the review, Wang) do not contain it.

*Closest to E2.*
- NPS, Theorem 1.4 (all scales, with $\sqrt{\log\log\lambda}$, no gain in $R$); Donnelly–Fefferman and Nadirashvili (fixed radius, analytic metrics); Muirhead–Wigman, arXiv:2604.22567v2 (*) (random spherical harmonics: sign-balanced for $R\sqrt\lambda\ge C\log\lambda$, not balanced at $R\sqrt\lambda\le c(\log\lambda)^{1/2}$; the factor in E2 saturates at $R\sqrt\lambda=\log\lambda$).
- **Announced work.** A. Logunov, *Sign of eigenfunctions*, talk abstracts (University of Chicago 2022; University of Zurich, 2 December 2022) (*): "Nazarov, Polterovich and Sodin suggested that quasi-symmetry of sign happens on small scales in the regime when the eigenvalue grows to infinity. We will talk about the distribution of sign based on a joint work in progress with Fedya Nazarov."
  Cited as "to appear" by Muirhead–Wigman. No text and no statement with explicit scales was found. Priority for E2 (and for item (F)) cannot be settled before this work is seen; the sheets should mention it.
- *Large radii.* E2 is weak when $R$ is not small. Two unrefereed 2026 preprints claim the sharp upper bound for nodal length on smooth surfaces, one of them in a local form. If it is correct, the mean doubling exponent of the wavelength discs in a disc of radius $R\le1$ is at most $C/R$, and N081 with Jensen's inequality ($1/\log(3+x)$ is convex) gives a ratio
  $\ge c/\log(3+\frac1R)$, better than E2 for $\log\frac1R\le\log\lambda/(\log\log\lambda)^2$ and worse for $R=\lambda^{-a}$, $0<a<\frac12$. This is a remark only; nothing here depends on it.

*Searches.* OpenAlex, works citing NPS: 52 records, all titles read; a second citation index: 62 records for NPS, 54 for Mangoubi (2008), 38 for Nadirashvili (1991), 34 for Alessandrini–Nesi, all titles read. arXiv: about 45 queries (quasiregular, measurable coefficients, positivity set, sign and area, local asymmetry, quasi-symmetry, doubling index, area distortion, $p$-valent; the authors named in the task).
zbMATH Open, Crossref, Zenodo and about 35 web searches. Not available: MathSciNet. This is a search of about half an hour; a longer one is advisable before a claim of priority.

## 9. Files

- `code_audit_B/examples_E1.py`, `rays_qr.py`, `identities.py`, `windows_E2.py` with outputs `out_*.txt` (one core, a few minutes in total).
- `code_audit_B/sheet_changes.tex`: the exact changes for the sheets N081 (E1 as a further result) and N083 ($\log^2$ in the summary line, in (F), (G), in the proof in brief and in "Still open"; an item on the announced work); the same as patches `sheet_changes_n081.diff`, `sheet_changes_n083.diff`. They were made from the current sheets (md5 in the
  file), applied to copies and compiled without errors, undefined references or overfull boxes. The new text says "verified"; apply it only after the blind reconstruction has succeeded too. The single logarithm also occurs in the entries for N081 and N083 in `README.md` and `problems.yaml`.
