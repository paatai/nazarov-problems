# Constructor B (second pass) — boundary-doubling-lipschitz (P132-Q1 / N099), 2026-12-08

Target: Problem 2 (`prob:ML1`, conical almost monotonicity) of `paper/boundary-doubling-cones/main.tex` (§9), following the route of
paper audit 1 (`AUDIT_paper_1.md`, fix R3 and suggestion O2). Tags: **[proved]** (complete proof written here; audit pending),
**[sketch]**, **[conjecture]**, **[numerical]** (evidence only), **[failed]**, **[open]**. References to the paper are by its labels:
Lemma 2.1 = `lem:cont`, 2.2 = `lem:local`, 2.3 = `lem:shift`, 2.4 = `lem:subh`, 2.5 = `lem:cones`, 2.6 = `lem:compact`,
Prop. 3.1 = `prop:vertex`, Lemma 4.1 = `lem:star`, Lemma 4.2 = `lem:KN`, Prop. 4.3 = `prop:onescale`, Cor. 4.5 = `cor:iter`,
Lemma 4.6 = `lem:flat`, Cor. 4.7 = `cor:dini`, Theorem A (paper) = cones Dini-flat off the spine, Theorem 6.3 = `thm:poly`.

## 0. Results

- **Theorem F (ML1 = Problem 2, positive answer)** [proved]. If $T=\{y_d>g(y')\}$ with $g$ positively homogeneous and $L$-Lipschitz
  (any orthonormal frame), $\Theta$ is a map of $\R^d$ with $\Theta(0)=0$ and $\Lip(\Theta-\mathrm{id})\le\beta\le\beta_0(L):=\frac1{68(1+L^2)}$,
  $D\cap B(0,17\rho)=\Theta(T)\cap B(0,17\rho)$, and $u$ is as in Problem 2, then
  $$N_u(0,\rho)\le\kappa\Big(\tfrac{4C\beta}{1+C\beta}\Big)N_u(0,2\rho)\le\big(1+34(1+L^2)\beta\big)N_u(0,2\rho),\qquad C\le2.1(1+L^2).$$
  The constants depend only on $L$: not on $d$, and no compactness of $\mathcal T$ is needed. For $L=0$ this is Prop. 4.3 with $34$ in place of $32$.
- **Theorem F′ (Euler-defect form)** [proved; the mechanism is known in substance (LMNN Lemma 4; Zhu–Zhuge Prop. 3.1, Lemma 3.4), see §8].
  The only property of $\Theta(T)$ used: in a frame where $D\cap B(0,17\rho)$ is the epigraph of a Lipschitz $F$ with $F(0)=0$, the one-sided
  Euler defect $E_F:=F-w'\cdot\nabla F$ satisfies $\eta:=\rho^{-1}\operatorname{ess\,sup}_{|w'|<4\rho}E_F<1$. Then $N_u(0,\rho)\le\kappa(\eta)N_u(0,2\rho)$,
  with $\kappa(\eta)\le1+3.99\eta$ for $\eta\le4/33$. The Lipschitz constant of $F$ is arbitrary.
- **Who is right about star-shapedness** (§1): paper audit 1 is right. Constructor A's heuristic (§7 of `constructor_A.md`) is [failed].
  It concerns star-shapedness about the vertex. Star-shapedness about a point $a\rho e_d$ survives, because the loss and the gain are
  both proportional to $|\nu_d|$: $|Y\cdot\nu|/|\nu_d|=|E_F(Y')|\le C\beta|Y'|$, while $|(Y-a\rho e_d)\cdot\nu-Y\cdot\nu|/|\nu_d|=a\rho$.
- **Pointwise consequences** [proved] (§5):
  - Cor. F.1 (the iteration asked for in Problem 2): a Dini sequence of conical approximations gives $\sup_{r\le\rho_0}N_h(p,r)<\infty$, with factor
    $\exp(49(1+L^2)\int\beta\,dt/t)$. The cones $T_j$ may vary with $j$.
  - Cor. F.2: a Dini one-sided Euler defect at $p$ suffices, with factor $\exp(12\int\varepsilon\,dt/t)$. This hypothesis is strictly weaker and scale-local.
  - Example F.3, twisting cones: $F=r\psi(\theta-\vartheta(r))$ with any Lipschitz $\psi$ and $\int_0\sup_{r<s}r|\vartheta'(r)|\,ds/s<\infty$. The twist may converge at a
    non-Dini rate. The log-spiral (constant rate, Problem 3) is the excluded borderline.
- **Uniform consequence: Theorem G (stratified uniformly Dini-conical domains)** [proved] (§6), with a compactness Lemma K that is uniform over
  $L$-Lipschitz epigraphs [proved]. Examples:
  - G.1 [proved]: the paper's Theorem A (Theorem E of `NOTE.md`).
  - G.2 [proved]: twisting cones with Dini twist rate.
  - G.3 [proved, modulo Hoffman's bound]: $g+\phi$ with $g$ piecewise linear homogeneous over a fan and $\phi\in C^{1,\rm Dini}$, i.e. curved perturbations of polyhedral
    cones, any $d$ and $L$.
  - G.4 [proved]: cones in $\R^3$ over curvilinear polygons with $C^{1,\rm Dini}$ sides (non-flat lateral strata).
  - G.5 [sketch]: $C^{1,\rm Dini}$-diffeomorphic images of these cones.

  None of G.2–G.4 is covered by Theorems C/E of `NOTE.md` (= Theorem 6.3/Theorem A of the paper), by Cai–Zhuge, or by quasiconvexity.
  The single-stratum case $m=0$ is Dini-quasiconvexity, known in substance.
- **Novelty** (§8): F′ and the case $m=0$ of G are known in substance. F (the answer to Problem 2), F.2, and G with $m\ge1$ are new as far as we can tell (modest).
- **Open** (§7): general Lipschitz or $C^1$ domains in $d\ge3$ (Problem 1); Problem 3 = ML2 (log-spirals; only polynomial growth for small one-sided twist
  is proved); Problem 4 (quantitative).

## 1. Which is right: constructor A's "first-order destruction" or the audit's star-shapedness?

Notation: $E_F(w'):=F(w')-w'\cdot\nabla F(w')$ (defined a.e. for Lipschitz $F$). For $F$ differentiable at $Y'$, $Y=(Y',F(Y'))$, outward
unit normal $\nu=(\nabla F,-1)/\sqrt{1+|\nabla F|^2}$ of $\{y_d>F\}$, and $x_1=(0,c)$:
$$\sqrt{1+|\nabla F|^2}\,(Y-x_1)\cdot\nu=Y'\cdot\nabla F-F+c=c-E_F(Y'),\qquad \sqrt{1+|\nabla F|^2}\;Y\cdot\nu=-E_F(Y'),\qquad|\nu_d|=\tfrac1{\sqrt{1+|\nabla F|^2}}.$$
So $(Y-x_1)\cdot\nu=|\nu_d|\,(c-E_F(Y'))$: the gain from moving the centre to $ce_d$ is $c|\nu_d|$, and the loss is $Y\cdot\nu=-|\nu_d|E_F(Y')$.
**Both carry the same factor $|\nu_d|$**, so steep parts ($\nu_d$ small) are harmless. For an exact cone, $E_g=0$ a.e. (Euler), so $T$ is
star-shaped about every $ce_d$, $c>0$ (audit R3). For $\Theta(T)$, Lemma B.2 below gives $|E_F(Y')|\le C\beta|Y'|$. Hence
$(Y-x_1)\cdot\nu\ge|\nu_d|(c-C\beta|Y'|)>0$ on the whole region $|Y'|<c/(C\beta)$. This holds including at the vertex, where the loss tends to $0$.
The proof of Prop. 4.3 needs star-shapedness only on $B(x_1,\sigma)$ with $\sigma<4\rho$, so $c=a\rho$ with $a\approx4C\beta$ suffices. The
paper also uses star-shapedness of $U_n$ about $(0,8\rho)$ on $B(0,16\rho)$, only to know $U_n$ is connected; that holds as soon as
$16C\beta<8$, and §3 avoids it altogether.

Constructor A's sentence "the radial field is tangent to $\partial T$, so star-shapedness is destroyed at first order" is true for
star-shapedness **about the vertex** ($Y\cdot\nu=0$ is marginal). It is irrelevant for the centre $a\rho e_d$, which is what LMNN, the paper
and Prop. 4.3 use. The "perturbative spectral version" asked for there is not needed. **[failed]** (the heuristic).
The audit's claim is right; below we prove it with explicit constants (the audit's $C_L=2\sqrt{1+L^2}(4L+6)$ is replaced by
$C\le2.1(1+L^2)$ under $\beta\sqrt{1+L^2}\le1/64$).

## 2. Graph lemmas

**Lemma B.1 (graph representation)** [proved]. Let $T=\{y_d>g(y')\}$, $g:\R^{d-1}\to\R$ positively homogeneous of degree one and
$L$-Lipschitz; let $\Theta=\mathrm{id}+\phi$ with $\phi(0)=0$, $\Lip\phi\le\beta$, and put $\beta_1:=\beta\sqrt{1+L^2}<1$, $\Lambda:=(L+\beta_1)/(1-\beta_1)$.
Assume $\beta(1+\Lambda)<1$. Then $\Theta$ is a bi-Lipschitz homeomorphism of $\R^d$ and $\Theta(T)=\{Y_d>F(Y')\}$, where $F=B\circ A^{-1}$,
$A(y')=y'+a(y')$, $B(y')=g(y')+b(y')$, $(a,b):=\phi\circ G$, $G(y'):=(y',g(y'))$. Moreover $F(0)=0$, $\Lip F\le\Lambda$, $A$ is a bi-Lipschitz
homeomorphism of $\R^{d-1}$ with $|A(y')|\ge(1-\beta_1)|y'|$, and $\Theta(\partial T)=\partial\Theta(T)=\operatorname{graph}F$.

*Proof.* $|\Theta x-\Theta y|\ge(1-\beta)|x-y|$, so $\Theta$ is injective. It is onto: $\Theta x=z$ iff $x=z-\phi(x)$, a contraction. The inverse is
$(1-\beta)^{-1}$-Lipschitz, so $\Theta$ is a homeomorphism. $\Lip G\le\sqrt{1+L^2}$, so $\Lip(a,b)\le\beta_1$, $(a,b)(0)=0$. By the same
contraction argument $A$ is a bijection of $\R^{d-1}$ with $|A(y')-A(z')|\ge(1-\beta_1)|y'-z'|$. $\Lip B\le L+\beta_1$ gives $\Lip F\le\Lambda$;
$A(0)=B(0)=0$ gives $F(0)=0$. Since $\Theta$ is a homeomorphism, $\partial\Theta(T)=\Theta(\partial T)=\Theta(G(\R^{d-1}))=\{(A(y'),B(y'))\}=\operatorname{graph}F$.
$\R^d\setminus\operatorname{graph}F=E^+\sqcup E^-$ (strict epigraph and hypograph, both open and connected). $\Theta(T)$ and $\Theta(\R^d\setminus\overline T)$ are connected
($T$ and $\{y_d<g\}$ are), disjoint from $\operatorname{graph}F$, and together with $\operatorname{graph}F$ they cover $\R^d$. Each lies in $E^+$ or in $E^-$, and they cannot lie in
the same one (the other would be empty), so $\Theta(T)\in\{E^+,E^-\}$. Finally $e_d\in T$, $|\Theta(e_d)-e_d|\le\beta$, so
$\Theta(e_d)_d\ge1-\beta>\Lambda\beta\ge F(\Theta(e_d)')$, i.e. $\Theta(e_d)\in E^+$. Hence $\Theta(T)=E^+$. ∎

**Lemma B.2 (Euler defect of a perturbed cone)** [proved]. In the setting of Lemma B.1, for a.e. $Y'\in\R^{d-1}$, with $y'=A^{-1}(Y')$,
$$E_F(Y')=(-\nabla F(Y'),1)\cdot\big[\phi(G(y'))-D(\phi\circ G)(y')\,y'\big],\qquad |E_F(Y')|\le C\beta|Y'|,\quad C=C(L,\beta_1):=\frac{2\sqrt{1+L^2}\sqrt{1+\Lambda^2}}{1-\beta_1}.$$
If $\beta_1\le1/64$, then $\sqrt{1+\Lambda^2}\le\frac{65}{63}\sqrt{1+L^2}$ and $C\le\frac{8320}{3969}(1+L^2)<2.1(1+L^2)$.

*Proof.* *Full-measure set.* By Rademacher, $g,a,b$ are differentiable off a null set $N_1\subset\R^{d-1}$. $A$ is Lipschitz, so $N_2:=A(N_1)$ is null.
$A^{-1}$ and $F$ are differentiable off null sets $N_3,N_4$. Fix $Y'\notin N_2\cup N_3\cup N_4$; then $y'=A^{-1}(Y')\notin N_1$.
*Chain rule.* $A\circ A^{-1}=\mathrm{id}$, with $A^{-1}$ differentiable at $Y'$ and $A$ differentiable at $y'$, gives $M\,D(A^{-1})(Y')=I$ for $M:=DA(y')=I+Da(y')$.
$\|Da(y')\|\le\beta_1<1$, so $M$ is invertible, $\|M^{-1}\|\le(1-\beta_1)^{-1}$, and $D(A^{-1})(Y')=M^{-1}$. $F=B\circ A^{-1}$ with $A^{-1}$ differentiable at $Y'$
and $B$ differentiable at $y'$: $\nabla F(Y')=M^{-\mathsf T}\nabla B(y')$.
*Euler.* $g(sy')=sg(y')$ for $s>0$; differentiating at $s=1$ (legitimate since $g$ is differentiable at $y'$) gives $y'\cdot\nabla g(y')=g(y')$, i.e.
$G(y')=DG(y')y'$.
*Identity.* $Y:=(Y',F(Y'))=\Theta(G(y'))=DG(y')y'+\phi(G(y'))$. Put $w:=\phi(G(y'))-D(\phi\circ G)(y')y'$ (the derivative exists since $a,b$ are
differentiable at $y'$). Then $Y=D(\Theta\circ G)(y')\,y'+w$. The vector $D(\Theta\circ G)(y')y'=(My',\nabla B(y')\cdot y')$ is orthogonal to
$n:=(-\nabla F(Y'),1)$, because $\nabla F(Y')\cdot My'=\nabla B(y')\cdot M^{-1}My'$. Hence $E_F(Y')=F(Y')-Y'\cdot\nabla F(Y')=n\cdot Y=n\cdot w$.
*Bound.* $|\phi(G(y'))|\le\beta|G(y')|\le\beta_1|y'|$ and $\|D(\phi\circ G)(y')\|\le\beta_1$ (as $\phi\circ G$ is $\beta_1$-Lipschitz), so $|w|\le2\beta_1|y'|$.
Also $|n|\le\sqrt{1+\Lambda^2}$ and $|y'|\le|Y'|/(1-\beta_1)$. So $|E_F(Y')|\le2\beta_1\sqrt{1+\Lambda^2}|Y'|/(1-\beta_1)=C\beta|Y'|$.
*Constant.* For $\beta_1\le1/64$: $\Lambda\le\frac{64L+1}{63}$ and $63^2(1+\Lambda^2)\le3970+128L+4096L^2\le65^2(1+L^2)$, since $129L^2-128L+255>0$.
So $C\le2\cdot\frac{65}{63}\cdot\frac{64}{63}(1+L^2)$. ∎

*Remarks.* (i) The bound is linear in $\beta$ with no loss at the vertex ($|Y'|\to0$). (ii) For linear $\phi$, $w=0$ and $E_F\equiv0$: linear
images of cones are cones. (iii) [numerical] `code_B/euler_defect_check.py` (output `euler_defect_check_output.txt`) checks the identity
to $3\cdot10^{-8}$. Over three cones in $\R^3$ (one of them with $L=1$ and $L=3$) and three perturbations, $\sup|E_F|/(\beta|Y'|)$ is at most $1.07$ for $L=1$ and $5.6$ for $L=3$.
The proved $C$ is $4.0$ and $20.3$; the $(1+L^2)$ growth appears to be the true order.

**Lemma B.3 (linearity; additive perturbations)** [proved]. $E_{F_1+F_2}=E_{F_1}+E_{F_2}$ a.e., and $E_\ell=0$ a.e. for $\ell$ positively homogeneous of degree one and Lipschitz.
If $r$ is Lipschitz on $B^{d-1}(0,s)$ with $r(0)=0$ and $\lambda_r(s):=\Lip(r|_{B^{d-1}(0,s)})$, then $|E_r(w')|\le2\lambda_r(s)|w'|$ for a.e. $|w'|<s$. Hence, if $F=\ell+r$ on
$B^{d-1}(0,s)$, then $\operatorname{ess\,sup}_{|w'|<s}|E_F(w')|\le2\lambda_r(s)s$. If $F$ is $\tau$-Lipschitz with $F(0)=0$, then $|E_F(w')|\le2\tau|w'|$.
*Proof.* Linearity is clear; $E_\ell=0$ is Euler's identity at points of differentiability. $|r(w')|\le\lambda_r(s)|w'|$ and $|\nabla r(w')|\le\lambda_r(s)$. ∎

## 3. Theorem F′: almost monotonicity from a one-sided Euler defect

*Cited results (hypotheses as used).*
[KN] = LMNN Lemma 3 = paper Lemma 4.2 (checked in `data/src/P132/DnodalArxiv.tex`). Let $\Omega$ be a domain and $B_1$ a ball centred on $\partial\Omega$ with
$\partial\Omega\cap B_1$ $C^3$ smooth. Let $x\in\Omega$ be such that $\Omega\cap B(x,R)$ is star-shaped with respect to $x$, and $B(x,R)\subset B_1$. Let $h\in C(\overline\Omega)$ be a nonzero
harmonic function in $\Omega$ with $h=0$ on $\partial\Omega\cap B_1$. Then $\log\frac{H_h(x,r_2)}{H_h(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_h(x,r_3)}{H_h(x,r_2)}$ for $0<r_1<r_2<r_3<R$.
[GT, Theorem 2.14 and §2.8]: in a bounded domain whose boundary points are all regular, the Dirichlet problem is solvable for continuous data. A
point with an exterior ball is regular. Paper Lemma 2.1: $0<H_v(y,r)<\infty$ and $N_v$ is continuous, for $v\in C(\overline D)$ harmonic and $\not\equiv0$ in a domain $D$.

**Theorem F′** [proved; the mechanism is known in substance, see §8: LMNN Lemma 4, Zhu–Zhuge Prop. 3.1 and (3.6), Felli–Ferrero (7)].
Let $D\subset\R^d$ be a domain, $u\in C(\overline D)$ harmonic in $D$, $u\not\equiv0$, $\rho>0$. Suppose that, in some orthonormal coordinates, $0\in\partial D$,
(i) $D\cap B(0,17\rho)=\{y\in B(0,17\rho):y_d>F(y')\}$ with $F:B^{d-1}(0,17\rho)\to\R$ Lipschitz and $F(0)=0$, and (ii) $u=0$ on $\partial D\cap B(0,17\rho)$.
For $0<s\le17\rho$ let $\mathcal E_F(s):=\operatorname{ess\,sup}_{|w'|<s}E_F(w')$. ($\mathcal E_F(s)\ge0$, because $|E_F(w')|\le2\Lip(F)|w'|$.)
If $a\in(0,1)$ and $\mathcal E_F(s)<a\rho$ for some $s>(4-a)\rho$, then
$$N_u(0,\rho)\le\kappa(a)\,N_u(0,2\rho),\qquad\kappa(a):=\log\tfrac{2+a}{1-a}\Big/\log\tfrac{4-a}{2+a}.$$
Consequently: (a) if $\eta:=\mathcal E_F(4\rho)/\rho<1$, then $N_u(0,\rho)\le\kappa(\eta)N_u(0,2\rho)$. (b) If $E_F(w')\le\theta|w'|$ for a.e. $|w'|<4\rho$ with $0\le\theta<1/3$, then
$N_u(0,\rho)\le\kappa\big(\frac{4\theta}{1+\theta}\big)N_u(0,2\rho)$. (c) $\kappa(a)\le1+3.99a$ on $[0,4/33]$. Hence the bound in (a) is $\le(1+3.99\eta)N_u(0,2\rho)$ if $\eta\le4/33$, and the
bound in (b) is $\le(1+15.96\theta)N_u(0,2\rho)$ if $\theta\le1/32$.

*Proof.* This is the proof of Prop. 4.3 with Lemma 4.1 replaced by Lemma B.4 below; every step is re-checked. Write $\Lambda:=\Lip F$, $x_1:=a\rho e_d$,
$\delta_*:=a\rho-\mathcal E_F(s)>0$, and fix $\sigma$ with $(4-a)\rho<\sigma<\min\{s,4\rho\}$. All $H_u,N_u$ are computed in $D$.

*Step 1 (smoothing).* Let $\phi_\varepsilon$ be a standard mollifier on $\R^{d-1}$ (smooth, $\ge0$, supported in $B^{d-1}(0,\varepsilon)$, integral $1$). Let $\varepsilon_n\downarrow0$ with
$\varepsilon_n<\min\{\rho,\ s-\sigma\}$, and put $F_n:=F*\phi_{\varepsilon_n}+\Lambda\varepsilon_n$ on $B^{d-1}(0,17\rho-\varepsilon_n)\supset\overline{B^{d-1}(0,16\rho)}$. Then $F_n$ is $C^\infty$ and $\Lambda$-Lipschitz, $F\le F_n\le F+2\Lambda\varepsilon_n$,
and $\nabla F_n=(\nabla F)*\phi_{\varepsilon_n}$ (the distributional gradient of a Lipschitz function is its a.e. gradient). Hence, for $|w'|<17\rho-\varepsilon_n$,
$$E_{F_n}(w')=\!\int\!\phi_{\varepsilon_n}(z')E_F(w'-z')\,dz'-\!\int\!\phi_{\varepsilon_n}(z')\,z'\cdot\nabla F(w'-z')\,dz'+\Lambda\varepsilon_n\le\operatorname*{ess\,sup}_{B^{d-1}(w',\varepsilon_n)}E_F+2\Lambda\varepsilon_n .$$
In particular $E_{F_n}(w')\le\mathcal E_F(s)+2\Lambda\varepsilon_n<a\rho$ for $|w'|<\sigma$ once $2\Lambda\varepsilon_n<\delta_*$, which we assume from now on.
Let $U_n:=\{y\in B(0,16\rho):y_d>F_n(y')\}$ and $\Gamma_n:=\{y\in B(0,16\rho):y_d=F_n(y')\}=\partial U_n\cap B(0,16\rho)$. Since $F_n\ge F$, $U_n\subset D\cap B(0,16\rho)$.

*Step 2 (star-shapedness; Lemma B.4).* For $C^1$ $G$ on $B^{d-1}(0,\sigma)$ and $c>0$ with $E_G(w')<c$ for all $|w'|<\sigma$, the set $\{y\in B(ce_d,\sigma):y_d>G(y')\}$
is star-shaped with respect to $ce_d$, and $ce_d$ lies in it. *Proof:* $G(0)=E_G(0)<c$. Let $y$ be in the set, so $|y'|\le|y-ce_d|<\sigma$, and $t\in(0,1]$.
$\chi(t):=(G(ty')-c)/t$ is $C^1$ with $\chi'(t)=t^{-2}(c-E_G(ty'))>0$. So $\chi(t)\le\chi(1)=G(y')-c<y_d-c$, i.e. $G(ty')<c+t(y_d-c)$: the point $ce_d+t(y-ce_d)$ lies above the graph.
It lies in $B(ce_d,\sigma)$ by convexity. ∎ Apply it with $G=F_n$, $c=a\rho$. Since $B(x_1,\sigma)\subset B(0,16\rho)$, we get
$U_n\cap B(x_1,\sigma)=\{y\in B(x_1,\sigma):y_d>F_n(y')\}$, star-shaped with respect to $x_1\in U_n$.

*Step 3 (the component).* Let $U_n^*$ be the component of $U_n$ containing $x_1$. $U_n\cap B(x_1,\sigma)$ is connected (star-shaped), so it is contained in $U_n^*$, and
(1) $U_n^*\cap B(x_1,r)=U_n\cap B(x_1,r)$ for $r\le\sigma$. Also $\partial U_n^*\subset\partial U_n$: a point of $\partial U_n^*$ lying in $U_n$ would lie in a component meeting $U_n^*$, i.e. in $U_n^*$.
For $z\in\Gamma_n$ and small $\delta>0$, the cylinder $V:=\{|y'-z'|<\delta,\ |y_d-z_d|<2(\Lambda+1)\delta\}$ lies in $B(0,16\rho)$, and $V\cap\{y_d>F_n\}$ is connected. Indeed each
vertical fibre $\{F_n(y')<y_d<z_d+2(\Lambda+1)\delta\}$ is a nonempty interval, since $|F_n(y')-z_d|\le\Lambda\delta$, and all fibres meet the connected slab just below the top face. If
$z\in\partial U_n^*$, this connected set meets $U_n^*$, hence lies in it. So (2) near every $z\in\partial U_n^*\cap B(0,16\rho)$, $U_n^*$ coincides with $\{y_d>F_n\}$, and $\partial U_n^*$ is the $C^\infty$ graph of $F_n$ there.
(The paper instead uses star-shapedness of $U_n$ about $(0,8\rho)$; that would need $\mathcal E_F(16\rho)<8\rho$, which Step 3 avoids.)

*Step 4 (approximating solutions).* For $y\in\Gamma_n$, $\hat y:=(y',F(y'))$ satisfies $|y-\hat y|\le2\Lambda\varepsilon_n$. For large $n$, $|\hat y|<33\rho/2$, so $\hat y\in\partial D\cap B(0,17\rho)$ (by (i), $\partial D\cap B(0,17\rho)$
is the graph of $F$ there) and $u(\hat y)=0$. As $y\in\overline{U_n}\subset\overline D$ and $u$ is uniformly continuous on the compact set $\overline D\cap\overline{B(0,33\rho/2)}$, $\delta_n:=\sup_{\Gamma_n}|u|\to0$.
$U_n^*$ is bounded, and every $z\in\partial U_n^*$ has an exterior ball. If $|z|=16\rho$, take $B(z+\varepsilon z/|z|,\varepsilon)$. If $|z|<16\rho$, then $z\in\Gamma_n$ and a small ball below the $C^2$ graph
touching it at $z$ works, because $\overline{U_n^*}\subset\{y_d\ge F_n(y')\}$. So the Dirichlet problem in $U_n^*$ is solvable for continuous data [GT]. Let $u_n\in C(\overline{U_n^*})$ be harmonic in $U_n^*$
with $u_n=\operatorname{sgn}(u)(|u|-\delta_n)_+$ on $\partial U_n^*$ (continuous data, since $\partial U_n^*\subset\overline D$). On $\partial U_n^*\cap B(0,16\rho)\subset\Gamma_n$, $|u|\le\delta_n$, so $u_n=0$.
By the maximum principle, $|u-u_n|\le\delta_n$ and $|u_n|\le M_0:=\max_{\overline D\cap\overline{B(0,17\rho)}}|u|$ on $\overline{U_n^*}$. Put $\tilde H_n(r):=\int_{B(x_1,r)\cap U_n^*}u_n^2$. For $r<\sigma$, by (1),
$B(x_1,r)\subset B(0,16\rho)$ and $D\cap B(0,16\rho)=\{y_d>F\}\cap B(0,16\rho)$, we get
$$|\tilde H_n(r)-H_u(x_1,r)|\le2M_0\delta_n|B(0,r)|+M_0^2\,|\{y:|y'|<16\rho,\ F(y')<y_d\le F_n(y')\}|\le2M_0\delta_n|B(0,r)|+2\Lambda\varepsilon_nM_0^2|B^{d-1}(0,16\rho)|\to0 .$$

*Step 5 (application of [KN]).* Let $z_n:=(0,F_n(0))\in\Gamma_n$. The vertical segment from $z_n$ to $x_1$ lies in $U_n\cap B(x_1,\sigma)$ except for $z_n$, so $z_n\in\partial U_n^*$.
$|z_n|\le2\Lambda\varepsilon_n$, so for large $n$, $B_1:=B(z_n,8\rho)\subset B(0,16\rho)$; by (2), $\partial U_n^*\cap B_1$ is $C^\infty$. Also $|x_1-z_n|+\sigma<a\rho+2\Lambda\varepsilon_n+4\rho<8\rho$, so
$B(x_1,\sigma)\subset B_1$. By (1) and Step 2, $U_n^*\cap B(x_1,\sigma)$ is star-shaped with respect to $x_1$. Moreover $u_n\in C(\overline{U_n^*})$ is harmonic, vanishes on $\partial U_n^*\cap B_1$, and is
$\not\equiv0$ for large $n$, because $\tilde H_n(r_1)\to H_u(x_1,r_1)>0$ ($x_1\in D$; Lemma 2.1). [KN] with $R=\sigma$ and $r_1=(1-a)\rho<r_2=(2+a)\rho<r_3=(4-a)\rho<\sigma$
(using $a<1$) gives $\log\frac{\tilde H_n(r_2)}{\tilde H_n(r_1)}\le\kappa(a)\log\frac{\tilde H_n(r_3)}{\tilde H_n(r_2)}$.

*Step 6 (limit; back to the centre $0$).* As $n\to\infty$, $\tilde H_n(r_i)\to H_u(x_1,r_i)>0$, so $\log\frac{H_u(x_1,r_2)}{H_u(x_1,r_1)}\le\kappa(a)\log\frac{H_u(x_1,r_3)}{H_u(x_1,r_2)}$. Since $|x_1|=a\rho$,
$B(x_1,r_1)\subset B(0,\rho)$, $B(0,2\rho)\subset B(x_1,r_2)$ and $B(x_1,r_3)\subset B(0,4\rho)$. Hence the left side is $\ge N_u(0,\rho)$, and the logarithm on the right is $\le\log\frac{H_u(0,4\rho)}{H_u(0,2\rho)}=N_u(0,2\rho)$. ∎

*Consequences.* (a) For $a\in(\eta,1)$ take $s=4\rho>(4-a)\rho$; then let $a\downarrow\eta$ ($\kappa$ is continuous on $[0,1)$, $\kappa(0)=1$).
(b) If $a\in(\frac{4\theta}{1+\theta},1)$, then $a>\theta(4-a)$. Pick $s\in((4-a)\rho,\min\{4\rho,a\rho/\theta\})$ (or $s=4\rho$ if $\theta=0$); then $\mathcal E_F(s)\le\theta s<a\rho$. Let $a\downarrow\frac{4\theta}{1+\theta}<1$.
(c) This is the computation in the proof of Prop. 4.3: for $0\le a\le4/33$, $\log\frac{2+a}{1-a}\le\log2+\frac{95}{58}a$ and $\log\frac{4-a}{2+a}\ge\log2-\frac{97}{128}a\ge0.6012$, so
$\kappa(a)-1\le(\frac{95}{58}+\frac{97}{128})a/0.6012<3.99a$. This was re-verified in `code_audit1`, Part A, and in `code_B/kappa_check.py`; numerically $\sup(\kappa(a)-1)/a\approx3.80$ on $(0,4/33]$. In (b), $\frac{4\theta}{1+\theta}\le4/33$ iff $\theta\le1/32$, and $3.99\cdot4\theta=15.96\theta$. ∎

*What was re-checked against Prop. 4.3.* (1) Smoothing: unchanged. The Lipschitz constant $\Lambda$ of $F$ is arbitrary; it enters only through $O(\Lambda\varepsilon_n)\to0$. (2) The
star-shapedness lemma: Lemma 4.1 (small slope) is replaced by Lemma B.4 (small one-sided Euler defect). It is needed only on $B(x_1,\sigma)$, $\sigma<4\rho$; global connectedness of $U_n$ is
replaced by passing to the component $U_n^*$. (3) Boundary behaviour of $u$: only $u=0$ on the graph of $F$ in $B(0,17\rho)$ and uniform continuity are used. (4) [KN] is applied about the
interior centre $x_1\in D$, with $B(x_1,\sigma)\subset B_1$ and $C^\infty$ boundary in $B_1$. (5) The passage from $x_1$ back to $0$ uses only the three ball inclusions, which do not involve
the domain. No step uses small slope, convexity, or a flat boundary.

## 4. Theorem F (ML1)

**Theorem F (conical almost monotonicity = Problem 2)** [proved]. Let $L>0$, $T=Q\{y_d>g(y')\}$ with $Q$ orthogonal and $g:\R^{d-1}\to\R$ positively
homogeneous of degree one and $L$-Lipschitz. Let $\Theta:\R^d\to\R^d$ with $\Theta(0)=0$ and $\Lip(\Theta-\mathrm{id})\le\beta\le\beta_0(L):=\frac1{68(1+L^2)}$. ($\Theta$ is then automatically a
bi-Lipschitz homeomorphism.) Let $\rho>0$ and let $D$ be a domain with $D\cap B(0,17\rho)=\Theta(T)\cap B(0,17\rho)$. Let $u\in C(\overline D)$ be harmonic in $D$, $u\not\equiv0$, with $u=0$ on
$\partial D\cap B(0,17\rho)$. Then, with $C=C(L,\beta\sqrt{1+L^2})\le\frac{8320}{3969}(1+L^2)$ from Lemma B.2,
$$N_u(0,\rho)\le\kappa\Big(\frac{4C\beta}{1+C\beta}\Big)N_u(0,2\rho)\le\big(1+c_F(1+L^2)\beta\big)N_u(0,2\rho),\qquad c_F:=15.96\cdot\tfrac{8320}{3969}<33.46 .$$
So Problem 2 has a positive answer with $C=34(1+L^2)$ and $\beta_0=1/(68(1+L^2))$. These depend only on an upper bound $L$ for the Lipschitz constants of the cones in
$\mathcal T$: not on $d$, on $\rho$, or on compactness of $\mathcal T$.

*Proof.* Replacing $(\Theta,D,u)$ by $(Q^{-1}\Theta Q,\,Q^{-1}D,\,u\circ Q)$ preserves all hypotheses: $\Lip(Q^{-1}\Theta Q-\mathrm{id})=\Lip(\Theta-\mathrm{id})$, and doubling indices are
rotation invariant. So we may assume $Q=I$. Put $\beta_1:=\beta\sqrt{1+L^2}\le\frac1{68\sqrt{1+L^2}}<\frac1{64}$; then $\Lambda\le\frac{64L+1}{63}$ and
$\beta(1+\Lambda)\le\frac{64(1+L)}{63\cdot68(1+L^2)}\le\frac{64\sqrt2}{63\cdot68}<1$. By Lemma B.1, $\Theta(T)=\{Y_d>F(Y')\}$ with $F$ $\Lambda$-Lipschitz and $F(0)=0$, so hypothesis (i) of
Theorem F′ holds with $F|_{B^{d-1}(0,17\rho)}$; (ii) is assumed. By Lemma B.2, $E_F(w')\le|E_F(w')|\le C\beta|w'|$ a.e., with $\theta:=C\beta\le\frac{8320}{3969\cdot68}<\frac1{32}$.
Theorem F′(b),(c) gives the claim, with $15.96\,C\beta\le c_F(1+L^2)\beta$. ∎

*Remarks.* (1) For $\beta=0$ this gives $N_u(0,\rho)\le N_u(0,2\rho)$, consistent with Prop. 3.1. For $T$ a half-space ($L=0$) it gives $1+33.46\beta$, versus $1+31.92\tau$ in Prop. 4.3.
(2) $\Theta$ need only be given near the ball: if $\Theta=\mathrm{id}+\phi$ is defined on $B(0,18\rho)$ with $\phi(0)=0$, $\Lip\phi\le\beta\le1/18$, and $D\cap B(0,17\rho)=\Theta(T\cap B(0,18\rho))\cap B(0,17\rho)$,
then Kirszbraun's theorem extends $\phi$ to $\R^d$ with the same constant. The extension $\tilde\Theta$ satisfies $\tilde\Theta(T)\cap B(0,17\rho)=D\cap B(0,17\rho)$, because $\tilde\Theta^{-1}(B(0,17\rho))\subset B(0,\frac{17\rho}{1-\beta})\subset B(0,18\rho)$.
(3) Theorem F is also the case $\theta=C\beta$ of Theorem F′(b); the only cone-specific input is Lemma B.2.

## 5. Consequences at one boundary point

*Definitions.* Let $\Omega$ be a domain, $p\in\partial\Omega$, $t>0$, $L\ge0$.
$\beta^L_\Omega(p,t)$ is the infimum of $\beta\ge0$ for which there are an $L$-Lipschitz graph cone $T=Q\{y_d>g(y')\}$ (as in Theorem F) and $\Theta$ with
$\Theta(0)=p$, $\Lip(\Theta-\mathrm{id})\le\beta$, and $\Omega\cap B(p,17t)=\Theta(T)\cap B(p,17t)$ ($\inf\varnothing=\infty$).
$\varepsilon_\Omega(p,t)$ is the infimum of $t^{-1}\operatorname{ess\,sup}_{|w'|<4t}E_F(w')$ over all orthonormal frames centred at $p$ in which
$\Omega\cap B(p,17t)=\{y\in B(p,17t):y_d>F(y')\}$ with $F$ Lipschitz on $B^{d-1}(0,17t)$ and $F(0)=0$.
Both are monotone in $t$: a representation at scale $t$ restricts to every $t'<t$. So $\beta^L_\Omega(p,\cdot)$ and $t\mapsto t\,\varepsilon_\Omega(p,t)$ are nondecreasing.
By Lemmas B.1–B.2 (in the frame of Lemma B.1, $F(0)=0$ and $E_F\le C\beta|w'|$): (4) $\varepsilon_\Omega(p,t)\le4C\beta^L_\Omega(p,t)\le8.4(1+L^2)\beta^L_\Omega(p,t)$ if $\beta^L_\Omega(p,t)<\beta_0(L)$.

**Corollary F.1 (Dini conical approximation)** [proved]. Let $h\in C(\overline\Omega)$ be harmonic, $h\not\equiv0$, $p\in\partial\Omega$, $\rho_0>0$, $h=0$ on
$\partial\Omega\cap B(p,17\rho_0)$, and $\beta(t):=\beta^L_\Omega(p,t)<\beta_0(L)$ for $t\le\rho_0$. If $0<r\le\rho_0$ and $2^kr\in(\rho_0/2,\rho_0]$, $k\ge0$, then
$$N_h(p,r)\le\exp\Big(49(1+L^2)\int_r^{\rho_0}\beta(t)\frac{dt}t\Big)N_h(p,2^kr).$$
Hence $\int_0^{\rho_0}\beta(t)\,dt/t<\infty$ implies $\sup_{0<r\le\rho_0}N_h(p,r)<\infty$. In particular (the iteration asked for in Problem 2): if
$\Omega\cap B(p,17\cdot2^{-j})=\Theta_j(T_j)\cap B(p,17\cdot2^{-j})$ for $j\ge j_*$, with $\Theta_j(0)=p$, $T_j$ $L$-Lipschitz graph cones (which may vary with $j$),
$\sum_j\beta_j<\infty$ for $\beta_j:=\Lip(\Theta_j-\mathrm{id})$, and $h=0$ on $\partial\Omega\cap B(p,17\cdot2^{-j_*})$, then $N_h(p,\cdot)$ is bounded on $(0,2^{-j_*}]$.

*Proof.* For $j<k$ and any $\beta'\in(\beta(2^jr),\beta_0]$, Theorem F (translated to $p$; $h=0$ on $\partial\Omega\cap B(p,17\cdot2^jr)$ since $2^jr\le\rho_0$) gives
$N_h(p,2^jr)\le(1+c_F(1+L^2)\beta')N_h(p,2^{j+1}r)$; let $\beta'\downarrow\beta(2^jr)$. Chaining the $k$ inequalities, whose factors are positive, gives
$N_h(p,r)\le\exp(c_F(1+L^2)\sum_{j<k}\beta(2^jr))N_h(p,2^kr)$. Since $\beta$ is nondecreasing, $\beta(2^jr)\log2\le\int_{2^jr}^{2^{j+1}r}\beta\,dt/t$, and
$c_F/\log2<33.46/0.6931<48.3$. The last claim follows from $\sup_{[\rho_0/2,\rho_0]}N_h(p,\cdot)<\infty$ (Lemma 2.1). In the dyadic version, Theorem F applies at
every $\rho\le2^{-j}$ with $(\Theta_j,T_j)$. For $j\ge j_0\ge j_*$ with $\sup_{i\ge j_0}\beta_i<\beta_0$ and $r\in(2^{-j-1},2^{-j}]$, apply it at $r,2r,\dots$ with the
maps $\Theta_j,\Theta_{j-1},\dots,\Theta_{j_0}$. This gives $N_h(p,r)\le\exp(c_F(1+L^2)\sum_{i\ge j_0}\beta_i)\max_{[2^{-j_0},2^{1-j_0}]}N_h(p,\cdot)$. ∎

**Corollary F.2 (Dini one-sided Euler defect)** [proved]. Under the same hypotheses on $h$, suppose $\varepsilon(t):=\varepsilon_\Omega(p,t)\le4/33$ for $t\le\rho_0$. Then, with $k$ as above,
$$N_h(p,r)\le\exp\Big(12\int_r^{\rho_0}\varepsilon(t)\frac{dt}t\Big)N_h(p,2^kr).$$
In particular this holds if, in one fixed frame centred at $p$ with $\Omega\cap B(p,17\rho_0)$ the epigraph of $F$, $F(0)=0$, the nondecreasing function
$e_F(s):=\operatorname{ess\,sup}_{|w'|<s}E_F(w')^+/|w'|$ satisfies $e_F(4\rho_0)\le1/32$. In that case $N_h(p,r)\le\exp(23.1\int_r^{\rho_0}e_F(4t)\,dt/t)N_h(p,2^kr)$, so
$\int_0e_F(s)\,ds/s<\infty$ implies that $N_h(p,\cdot)$ is bounded near $0$.

*Proof.* Theorem F′(a),(c), applied in near-optimal frames, gives $N_h(p,t)\le\kappa(\eta)N_h(p,2t)$ for every $\eta\in(\varepsilon(t),1)$ realized by a frame. As $\eta\downarrow\varepsilon(t)$
this gives $N_h(p,t)\le\kappa(\varepsilon(t))N_h(p,2t)\le(1+3.99\varepsilon(t))N_h(p,2t)$. Since $t\varepsilon(t)$ is nondecreasing, $\varepsilon(2^jr)\le2\varepsilon(t)$ for $t\in[2^jr,2^{j+1}r]$,
so $\varepsilon(2^jr)\le\frac2{\log2}\int_{2^jr}^{2^{j+1}r}\varepsilon\,dt/t$, and $3.99\cdot2/\log2<11.6$. For the fixed-frame version use Theorem F′(b),(c) with $\theta=e_F(4t)$:
the factor is $1+15.96\,e_F(4t)$. Since $e_F$ is nondecreasing, the sum is bounded by $\frac{15.96}{\log2}\int e_F(4t)\,dt/t$, and $15.96/\log2<23.1$. ∎

By (4), Cor. F.2 implies Cor. F.1 with a worse constant. Cor. F.2 is strictly more general, because $\varepsilon$ is scale-local while $\beta$ is not; see Example F.3.

**Example F.3 (twisting cones, $d=3$)** [proved]. Let $\psi:\R/2\pi\Z\to\R$ be Lipschitz, $\vartheta\in C^1((0,R))$ with $M_1:=\sup r|\vartheta'(r)|<\infty$, and
$F(y')=r\,\psi(\theta-\vartheta(r))$ for $y'=r(\cos\theta,\sin\theta)$, $F(0)=0$. Then $F$ is Lipschitz: it is continuous and its gradient, $\partial_rF=\psi-r\vartheta'\psi'$ and
$r^{-1}\partial_\theta F=\psi'$, is bounded off $0$. Moreover
$$E_F(y')=F-r\partial_rF=r^2\vartheta'(r)\,\psi'(\theta-\vartheta(r))\quad\text{a.e.}$$
(numerically confirmed in `code_B/euler_defect_check_output.txt`, Part 2). Let $\Omega\cap B(0,R)=\{y_3>F(y')\}\cap B(0,R)$ and $\mu(s):=\sup_{0<r<s}r|\vartheta'(r)|$. In the
standard frame, $e_F(s)\le\|\psi'\|_\infty\mu(s)$. By Cor. F.2, **if $\int_0\mu(s)\,ds/s<\infty$, then $N_h(0,\cdot)$ is bounded near $0$** for every $h$ as above.
This Dini condition implies finite total twist, $\int_0|\vartheta'(r)|\,dr\le\int_0\mu(s)\,ds/s$ (because $r|\vartheta'(r)|\le\mu(r)$), and is equivalent to it when $r|\vartheta'(r)|$ is nondecreasing. Then
$\vartheta(0+)$ exists and the tangent cone is $\{y_3>r\psi(\theta-\vartheta(0+))\}$. The rate at which $\Omega$ approaches its tangent cone,
$|\vartheta(r)-\vartheta(0+)|\le\int_0^r\mu(s)\,ds/s$, need not be Dini. For example, $\vartheta(r)=1/\log(1/r)$ gives $r\vartheta'(r)=\log^{-2}(1/r)$, which is Dini,
while $|\vartheta(r)-\vartheta(0+)|=1/\log(1/r)$ is not. The log-spiral $\vartheta=c\log(1/r)$, $c\ne0$, has $\mu\equiv|c|$ and is excluded. This is the paper's Prop. D setting,
where boundedness at the vertex is the open part.

**Remark F.4 (why $\beta$ is not scale-local)** [sketch]. If $\Omega\cap B(0,17t)=\Theta(T)\cap B(0,17t)$ with $\Theta(0)=0$, then $|\Theta(y)-y|\le\beta|y|$ for all $y$. In
Example F.3 with $\psi$ not invariant under small rotations, the boundary near radius $r\le17t$ is close to $R_{\vartheta(r)}\partial T_0$. Matching it forces
$\beta\gtrsim\operatorname{osc}_{(0,17t)}\vartheta$, the twist accumulated *below* the scale $t$. Then $\int_0\beta^L_\Omega(0,t)\,dt/t<\infty$ requires about
$\int_0\mu(s)\log(1/s)\,ds/s<\infty$, strictly more than Cor. F.2 needs. So the iteration of ML1 in the form posed (Cor. F.1) misses part of Example F.3; the Euler-defect
form (Cor. F.2) does not. The lower bound $\beta\gtrsim\operatorname{osc}\vartheta$ is only sketched (it needs a quantitative non-symmetry of $\psi$), and it is not used.

## 6. Uniform consequence: stratified Dini-conical domains

### 6.1 Compactness over all Lipschitz epigraphs

**Lemma K** [proved; soft, $\Psi$ not explicit]. Let $L>0$, $I:=\lceil\log_2(10L+46)\rceil$, $K:=2^I$, $A\ge0$, $c\in(0,8]$. There is $\Psi=\Psi_{d,L}(A,c)<\infty$ with the following
property. Let $D$ be open, $\lambda>0$ and $z\in\partial D$, and suppose that in some orthonormal frame centred at $z$,
$D\cap B(z,K\lambda)=\{y\in B(z,K\lambda):y_d>f(y')\}$ with $f$ $L$-Lipschitz and $f(0)=0$. Let $v\in C(\overline D\cap B(z,K\lambda))$ be harmonic in $D\cap B(z,K\lambda)$, with $v=0$
on $\partial D\cap B(z,K\lambda)$, $H_v(z,\lambda)>0$ and $N_v(z,2^i\lambda)\le A$ for $0\le i\le I-2$. Then for all $q\in\overline D\cap\overline{B(z,4\lambda)}$ and $r\in[c\lambda,8\lambda]$:
$H_v(q,r)>0$ and $N_v(q,r)\le\Psi$. (All quantities are computed in $D\cap B(z,K\lambda)$; the balls involved lie in $B(z,20\lambda)$.)

*Proof.* By scaling and translation, $z=0$, $\lambda=1$. Put $K_1:=5L+11$ and $\rho_1:=2^{I-1}-2\ge5L+21\ge\max\{K_1,21\}$.
(a) *Bound.* $H_v(0,2^{I-1})\le e^{(I-1)A}H_v(0,1)$, using $B(0,2^{i+1})\subset B(0,K)$ for $i\le I-2$. For $|y|<\rho_1$, $B(y,2)\subset B(0,2^{I-1})$, and Lemma 2.4 with $U=B(0,K)$
gives $\sup_{B(y,1)\cap D}v^2\le H_v(0,2^{I-1})/|B(0,1)|$. After normalizing $H_v(0,1)=1$: $|v|\le c_A:=(e^{(I-1)A}/|B(0,1)|)^{1/2}$ on $D\cap B(0,\rho_1)$.
(b) *Connectivity.* Let $U_0:=\{y:|y'|<5,\ 5L+5<y_d<5L+6\}$. It is convex, contained in $B(0,K_1)$, and contained in $D$, because $f(y')\le5L<y_d$ there. If $y\in D$ and $|y|<5$, the
vertical segment from $y$ to $y+(5L+5.5-y_d)e_d\in U_0$ lies in $D$ (an epigraph) and in $B(0,K_1)$. So $D\cap B(0,5)\subset W$, the component of $D\cap B(0,\rho_1)$ containing $U_0$.
If $q\in\overline D\cap\overline{B(0,4)}$ and $0<s<1$, then $q+se_d\in D\cap B(0,5)\subset W$. Since $v\not\equiv0$ on $D\cap B(0,1)\subset W$, unique continuation in the domain $W$ gives
$H_v(q,r)\ge\int_{B(q,r)\cap W}v^2>0$.
(c) *Contradiction.* Suppose $(D_n,f_n,v_n,q_n,r_n)$ satisfy the hypotheses and $N_{v_n}(q_n,r_n)\to\infty$, normalized so that $H_{v_n}(0,1)=1$. Pass to subsequences.
By Arzelà–Ascoli, $f_n\to f_\infty$ uniformly on $\overline{B^{d-1}(0,\rho_1)}$, with $f_\infty$ $L$-Lipschitz and $f_\infty(0)=0$. Also $q_n\to q$ and $r_n\to r\in[c,8]$, and
$q\in\{y_d\ge f_\infty(y')\}\cap\overline{B(0,4)}=\overline{D_\infty}\cap\overline{B(0,4)}$, where $D_\infty:=\{y\in B(0,\rho_1):y_d>f_\infty(y')\}$. Every compact subset of $D_\infty$ lies in $D_n\cap B(0,\rho_1)$
for large $n$, at a positive distance from its boundary. By (a) and interior estimates, $v_n\to v_\infty$ locally uniformly in $D_\infty$, with $v_\infty$ harmonic and $|v_\infty|\le c_A$.
Moreover $\mathbf 1_{D_n}v_n^2\to\mathbf 1_{D_\infty}v_\infty^2$ a.e. in $B(0,\rho_1)$: on $D_\infty$ by local uniform convergence, on $\{y_d<f_\infty\}$ because these points eventually leave $D_n$,
and the graph of $f_\infty$ is null. With $|B(q_n,\sigma r_n)\triangle B(q,\sigma r)|\to0$ and $B(q,2r)\subset B(0,20)$, dominated convergence gives $H_{v_\infty}(0,1)=1$ and
$H_{v_n}(q_n,\sigma r_n)\to H_{v_\infty}(q,\sigma r)$ for $\sigma\in\{1,2\}$. Part (b) applies verbatim to $D_\infty$ and $v_\infty$, using only harmonicity and $H_{v_\infty}(0,1)>0$, so
$H_{v_\infty}(q,r)>0$. Hence $N_{v_n}(q_n,r_n)\to N_{v_\infty}(q,r)<\infty$, a contradiction. ∎

(Compared with Lemma 2.6, which fixes the domain $T$, Lemma K is uniform over the whole class of $L$-Lipschitz epigraphs. It needs no hypothesis on the
connectedness of $D\cap B$, by step (b).)

### 6.2 Theorem G

**Setting (G).** (H) holds with $x=0$, in graph coordinates: $\Omega\cap B(0,R)=\{y\in B(0,R):y_d>f(y')\}$, $f$ $L$-Lipschitz on $B^{d-1}(0,R)$, $f(0)=0$. Let
$\rho_*:=R/(2\sqrt{1+L^2})$ and $G:=\{(y',f(y')):|y'|\le\rho_*\}\subset\partial\Omega\cap\overline{B(0,R/2)}$. A *stratification* is a finite list of compact sets
$\Sigma_0:=G$ and $\Sigma_1,\dots,\Sigma_m\subset\partial\Omega\cap\overline{B(0,R/2)}$, with $\Sigma_{m+1}:=\varnothing$. In the examples the list is decreasing, but the proof does not use this.
For $q\in\Sigma_j\setminus\Sigma_{j+1}$ let $s(q):=\min\{\dist(q,\Sigma_{j+1}),R\}$ ($=R$ if $j=m$).

**(DC) uniformly Dini-conical.** There are $c_1\in(0,1/34]$ and a nondecreasing $\bar\varepsilon:(0,c_1]\to[0,4/33]$ with $I_\varepsilon:=\int_0^{c_1}\bar\varepsilon(u)\,du/u<\infty$ such that
$$\varepsilon_\Omega(q,t)\le\bar\varepsilon\big(t/s(q)\big)\qquad\text{for all }0\le j\le m,\ q\in\Sigma_j\setminus\Sigma_{j+1},\ 0<t\le c_1s(q).$$
In words: at every point of every stratum, $\Omega$ is a Dini perturbation, in the one-sided Euler-defect sense of §3, of a domain that is star-shaped about points
above $q$. This holds at scales below a fixed fraction of the distance to the next deeper stratum, with a Dini rate relative to that distance.

**Theorem G** [proved]. Under (G) and (DC), $\sup\{N_h(x_0,r):x_0\in G,\ 0<r<R/16\}<\infty$. Consequently, under (H), $S(h)<\infty$ provided the
following holds for every $p\in\partial\Omega\cap\overline{B(x,R/4)}$: there are $R_p\in(0,3R/4]$ and a stratification satisfying (DC) for the setting (G) at $p$, i.e. in the frame of (H)
translated to $p$, with $R_p$ in place of $R$.

*Proof.* Constants: $I,K$ from Lemma K; $\Psi_j:=\Psi_{d,L}(M_{j+1},2c_1)$; $\Lambda_\varepsilon:=e^{3.99I_\varepsilon/\log2}$. We prove by downward induction on $j=m+1,m,\dots,0$:
$(Q_j)$ there are $r_j>0$ and $M_j<\infty$ with $N_h(x,r)\le M_j$ for all $x\in\Sigma_j$, $0<r\le r_j$. Start: $r_{m+1}:=R/16$, $M_{m+1}:=0$ ($\Sigma_{m+1}=\varnothing$).
Step $j+1\to j$. Put $r_j:=r_{j+1}/2$ and $\sigma_j:=16r_{j+1}/K$ ($\le R/K$). Let $x_0\in\Sigma_j$ and $0<r\le r_j$.
*Case 0:* $x_0\in\Sigma_{j+1}$. Then $N_h(x_0,r)\le M_{j+1}$.
*Iteration at $x_0$.* If $x_0\in\Sigma_j\setminus\Sigma_{j+1}$ and $0<r\le\tau\le c_1s(x_0)$, let $2^kr\in(\tau/2,\tau]$. For $i<k$, $t=2^ir$ satisfies $t\le c_1s(x_0)$, so
$\varepsilon_\Omega(x_0,t)\le\bar\varepsilon(t/s(x_0))\le4/33$, and $h=0$ on $\partial\Omega\cap B(x_0,17t)$ ($|x_0|\le R/2$, $17t\le R/2$). As in Cor. F.2, but using the monotone majorant
$\bar\varepsilon(\cdot/s(x_0))$, we get $\sum_{i<k}\bar\varepsilon(2^ir/s(x_0))\le\frac1{\log2}\int_0^{c_1}\bar\varepsilon\,du/u$, and so (5) $N_h(x_0,r)\le\Lambda_\varepsilon N_h(x_0,2^kr)$.
*Case 1:* $x_0\in\Sigma_j\setminus\Sigma_{j+1}$ and $s(x_0)\ge\sigma_j$. If $r\le c_1\sigma_j$, apply (5) with $\tau=c_1\sigma_j$, using $\bar\varepsilon(t/s(x_0))\le\bar\varepsilon(t/\sigma_j)$. This gives
$N_h(x_0,r)\le\Lambda_\varepsilon A_j$, where $A_j:=\max\{N_h(x,t):x\in\Sigma_j,\ c_1\sigma_j/2\le t\le r_j\}<\infty$ (Lemma 2.1; $\Sigma_j$ is compact). If $c_1\sigma_j<r\le r_j$, then $N_h(x_0,r)\le A_j$.
*Case 2:* $x_0\in\Sigma_j\setminus\Sigma_{j+1}$ and $s:=s(x_0)<\sigma_j$. Then $j<m$, and $s=\dist(x_0,\Sigma_{j+1})$ is attained at some $q_1\in\Sigma_{j+1}$. Let $\lambda:=s/4$. Lemma K
applies at $z=q_1$, in the frame of (H) translated to $q_1$:
- the ball is admissible: $K\lambda<K\sigma_j/4=4r_{j+1}\le R/4$, so $B(q_1,K\lambda)\subset B$, and $\Omega\cap B(q_1,K\lambda)$ is the epigraph of $f(q_1'+\cdot)-f(q_1')$;
- $h$ vanishes on $\partial\Omega$ there, and $H_h(q_1,\lambda)>0$;
- $N_h(q_1,2^i\lambda)\le M_{j+1}$ for $i\le I-2$, since $2^{I-2}\lambda=Ks/16<r_{j+1}$.

Since $|x_0-q_1|=4\lambda$, it gives $N_h(x_0,t)\le\Psi_j$ for $t\in[2c_1\lambda,8\lambda]=[c_1s/2,2s]$.
(i) If $r\le c_1s$: apply (5) with $\tau=c_1s$. Then $2^kr\in(c_1s/2,c_1s]$, so $N_h(x_0,r)\le\Lambda_\varepsilon\Psi_j$. (ii) If $c_1s<r\le2s$: $N_h(x_0,r)\le\Psi_j$.
(iii) If $2s<r\le r_j$: by Lemma 2.3 with $|x_0-q_1|=s\le r/2$, $N_h(x_0,r)\le N_h(q_1,r/2)+N_h(q_1,r)+N_h(q_1,2r)\le3M_{j+1}$, because $2r\le r_{j+1}$.
So $(Q_j)$ holds with $M_j:=\max\{M_{j+1},\Lambda_\varepsilon A_j,\Lambda_\varepsilon\Psi_j,3M_{j+1}\}$. Finally, $(Q_0)$ covers $G$ for $r\le r_0$, and Lemma 2.1 covers $r_0<r<R/16$.
For the last claim: $B(p,R_p)\subset B$, so the frame of (H) translated to $p$ represents $\Omega\cap B(p,R_p)$ as an epigraph, and $h=0$ on $\partial\Omega\cap B(p,R_p)$. The
first part, applied at $p$, bounds $N_h$ for $r<R_p/16$ on $G_p$. That set contains $\partial\Omega\cap B(p,\delta_p)$ with $\delta_p:=R_p/(2\sqrt{1+L^2})$, since boundary points there are graph points with
$|y'-p'|<\delta_p$. Lemma 2.2 concludes. ∎

*Remarks.* (1) $\varepsilon_\Omega(q,t)$ allows any frame and any Lipschitz constant in Theorem F′. Theorem G uses the single frame of (H) only through Lemma K and
the definition of $G$. (2) All bounds are qualitative, through $\Psi$ and the $A_j$ (as in the paper). (3) If $\bar\varepsilon\le4/33$ fails, shrink $c_1$: a nondecreasing Dini function
tends to $0$ at $0$.

### 6.3 Examples [all proved unless marked]

For $q\in G$ with $|q'|\le\rho_*$ write $F_q(w'):=f(q'+w')-f(q')$. This is the graph function in the frame of (H) translated to $q$; it is defined for $|w'|<R/2$, and
$\varepsilon_\Omega(q,t)\le t^{-1}\operatorname{ess\,sup}_{|w'|<4t}E_{F_q}$ for $17t\le R/2$. Two elementary facts:
(E1) if $f\in C^1(B^{d-1}(q',4t))$ with $|\nabla f(y')-\nabla f(z')|\le\omega(|y'-z'|)$ there, then
$|E_{F_q}(w')|=|\int_0^1w'\cdot(\nabla f(q'+\tau w')-\nabla f(q'+w'))\,d\tau|\le|w'|\,\omega(|w'|)$, so $\varepsilon_\Omega(q,t)\le4\omega(4t)$;
(E2) if $F_q=\ell+r_q$ on $B^{d-1}(0,4t)$ with $\ell$ positively homogeneous and Lipschitz, and $r_q(0)=0$, $\Lip(r_q|_{B(0,4t)})\le\lambda$, then $\varepsilon_\Omega(q,t)\le8\lambda$ (Lemma B.3).
For nearest points: if $\Sigma_{j+1}=\{(y',f(y')):|y'|\le\rho_*,\ y'\in P\}$ with $P$ a finite union of closed convex cones, then the nearest point $p'\in P$ to $q'$ has $|p'|\le|q'|$.
So $(p',f(p'))\in\Sigma_{j+1}$, and (6) $s(q)\le\sqrt{1+L^2}\dist(q',P)$.
*From $G$ to $S(h)$* [proved; routine]. The verifications below are written at the base point $0$ with radius $R$. Each example has the same structure at every
$p\in\partial\Omega\cap\overline{B(0,R/4)}$, with a radius $R_p\le3R/4$ small enough that the local picture at $p$ is of the same kind with $p$ as base point:
- G.1: spine points: $T-p=T$, take $R_p=3R/4$; other points: $m=0$, take $R_p=c\,\dist(p,V_T)$.
- G.2: $p\ne0$: $m=0$, $R_p=c|p|$.
- G.3: $p'\in\operatorname{relint}\sigma$: the local fan $\{\overline{\R_+(\tau-p')}:\tau\ni p'\}$, which coincides with $\{\tau-p'\}$ on $B^{d-1}(0,c_{\mathcal F}\dist(p',L_\sigma))$. There are finitely many such
  local fans, one per $\sigma$, so Hoffman constants are uniform; $R_p=c\,\dist(p',L_\sigma)$. If $p'$ lies in the minimal cone (the lineality space $V$), then
  $g(p'+\cdot)-g(p')=g$, so the structure at $p$ is the one at $0$.
- G.4: edge points: $m=1$, the stratum being the lift of the line $\R p'$, $R_p=c|p|$; face points: $m=0$.

The same estimates then give (DC) at $p$, and the second part of Theorem G gives $S(h)<\infty$.

**G.1 (the paper's Theorem A).** $\Omega\cap B=T\cap B$, with $T$ a Lipschitz graph cone Dini-flat off its spine $V_T$ (constants $c_1^T,\bar\omega$). Strata:
$\Sigma_1:=V_T\cap\overline{B(0,R/2)}$, $m=1$. At $q\in\Sigma_1$, $T-q=T$, so $F_q=g$ is homogeneous and $\varepsilon_\Omega(q,t)=0$ for $17t\le R/2$; here $s(q)=R$.
At $q\in G\setminus V_T$, the projection of $q$ onto $V_T$ has norm $\le|q|\le R/2$, so it lies in $\Sigma_1$, and $s(q)=\min\{\dist(q,V_T),R\}$. For $t\le c_1^T\dist(q,V_T)$ and $17t\le R/2$,
$\partial\Omega\cap B(q,17t)=\partial T\cap B(q,17t)\in Lip(\tau)$ for every $\tau>\tau_T(q,t)$, in a frame centred at $q$. By Lemma B.3, $|E_F|\le2\tau|w'|$, so
$\varepsilon_\Omega(q,t)\le8\tau_T(q,t)\le8\bar\omega(t/\dist(q,V_T))$. Thus (DC) holds with $\bar\varepsilon=8\bar\omega$, after shrinking $c_1$ so that $c_1\le\min\{c_1^T,1/34\}$ and $8\bar\omega\le4/33$
on $(0,c_1]$. So Theorem G contains Theorem A (`NOTE.md` calls it Theorem E). The compactness step at the spine, Prop. `prop:unit`, is replaced by Lemma K.

**G.2 (twisting cones, $d=3$).** $f=F$ from Example F.3, with $\psi\in C^2(\R/2\pi\Z)$, $\vartheta\in C^2((0,R))$, $\sup r|\vartheta'|<\infty$, $\sup r^2|\vartheta''|<\infty$, and
$\int_0\mu(s)\,ds/s<\infty$. Strata: $\Sigma_1=\{0\}$. Vertex: $\varepsilon_\Omega(0,t)\le4\|\psi'\|_\infty\mu(4t)$. Off the vertex: $F_{rr}=-2\vartheta'\psi'-r\vartheta''\psi'+r\vartheta'^2\psi''$,
$F_{r\theta}=\psi'-r\vartheta'\psi''$ and $F_{\theta\theta}=r\psi''$. Hence $|\nabla^2F(y')|\le C_2/|y'|$, and $\nabla F$ has modulus $\omega(\delta)\le2C_2\delta/|q'|$ on $B^{d-1}(q',|q'|/2)$.
By (E1), $\varepsilon_\Omega(q,t)\le32C_2t/|q'|\le32C_2\sqrt{1+L^2}\,t/s(q)$ for $t\le|q'|/8$, using $|q|\le\sqrt{1+L^2}|q'|$. So (DC) holds with
$\bar\varepsilon(u)=\max\{4\|\psi'\|_\infty\mu(4Ru),\,32C_2\sqrt{1+L^2}u\}$ and $c_1\le1/(8\sqrt{1+L^2})$, shrunk as needed. **$S(h)<\infty$ for twisting cones with Dini twist
rate**, including twists for which $\Omega$ converges to its tangent cone at a non-Dini rate (Example F.3).

**G.3 (Dini perturbations of polyhedral cones, any $d$, any $L$)** [proved, modulo Hoffman's error bound]. $f=g+\phi$, where:
- $g$ is continuous, positively homogeneous, and linear on each cone of a finite complete polyhedral fan $\mathcal F$ in $\R^{d-1}$;
- $\phi\in C^1(B^{d-1}(0,R))$, $\phi(0)=0$, and $\nabla\phi$ has a Dini modulus $\omega$.

Strata: $\Sigma_j:=\{(y',f(y')):|y'|\le\rho_*,\ y'\in P_j\}$ with $P_j:=\bigcup\{\sigma\in\mathcal F:\dim\sigma\le d-1-j\}$. *Fan lemma:* there is $c_{\mathcal F}>0$ such that, if
$q'\in\operatorname{relint}\sigma$ and $\tau\in\mathcal F$ with $q'\notin\tau$, then $\dist(q',\tau)\ge c_{\mathcal F}\dist(q',L_\sigma)$, where $L_\sigma:=\bigcup\{\rho\in\mathcal F:\dim\rho<\dim\sigma\}$. Indeed $\tau\cap\sigma$ is a
proper face of $\sigma$, so $\tau\cap\sigma\subset L_\sigma$. By Hoffman's bound for two polyhedral cones, $\dist(x,\tau\cap\sigma)\le C_{\tau\sigma}(\dist(x,\tau)+\dist(x,\sigma))$; take $x=q'$.
Let $q\in\Sigma_j\setminus\Sigma_{j+1}$, so $q'\in\operatorname{relint}\sigma$ with $\dim\sigma=d-1-j$ and $L_\sigma=P_{j+1}$. If $4t\le c_{\mathcal F}\dist(q',P_{j+1})$, then $B^{d-1}(q',4t)$ meets only cones
$\tau\ni q'$. On such $\tau$, $g(q'+w')-g(q')=\ell_\tau(w')$ is linear, so $E_{g(q'+\cdot)-g(q')}=0$ a.e. on $B^{d-1}(0,4t)$. By (E1) for $\phi$, $\varepsilon_\Omega(q,t)\le4\omega(4t)\le4\omega(4Rt/s(q))$.
By (6), the condition $t\le c_1s(q)$ with $c_1\le c_{\mathcal F}/(4\sqrt{1+L^2})$ suffices. So $S(h)<\infty$. With $\phi=0$ this is the conical case of Theorem 6.3 (in substance CZ).
With $\phi\ne0$, the faces and the edges are curved in $\R^d$, and the domain is neither polyhedral nor a cone. For nonconvex $g$ it is not quasiconvex either.

**G.4 (cones over curvilinear polygons, $d=3$).** $\Omega\cap B=T\cap B$, $T=\{y_3>r\psi(\theta)\}$, where $\psi$ is continuous and $2\pi$-periodic, with corners $\theta_1<\dots<\theta_k$. On each closed arc
$[\theta_i,\theta_{i+1}]$, $\psi\in C^1$ with $\psi'$ having a Dini modulus $\omega_0$. Strata: $\Sigma_2=\{0\}$; $\Sigma_1$ = the graph over the corner rays, within $|y'|\le\rho_*$, together with $0$.
On each closed sector, $\nabla g$ is $0$-homogeneous, so on $\{|y'|\ge\rho/2\}$ it has modulus $\omega_\rho(\delta):=C_\psi\delta/\rho+\omega_0(C\delta/\rho)$.
- *Edge points*, $q'$ on the ray $\theta_i$ with $|q'|=\rho$: for $4t\le c_\Delta\rho$, where $c_\Delta:=\frac12\sin\min\{\pi/2,\min_i(\theta_{i+1}-\theta_i)\}$, $B^{d-1}(q',4t)$ meets only the two
  adjacent sectors, separated by the line $\R q'$. Let $\ell(w'):=\nabla g_\pm(q')\cdot w'$ on the two sides. It is continuous, because $\nabla g_\pm(q')\cdot q'/|q'|=\psi(\theta_i)$, and it is
  positively homogeneous. $r_q:=F_q-\ell$ has $r_q(0)=0$ and $|\nabla r_q|\le\omega_\rho(4t)$ a.e. on $B(0,4t)$, so (E2) gives $\varepsilon_\Omega(q,t)\le8\omega_\rho(4t)$.
  Here $\rho\ge s(q)/\sqrt{1+L^2}$, since $s(q)=|q|$.
- *Face points*: $q'$ in an open sector, $4t\le\frac12\dist(q',\text{corner rays})$. By (E1) and (6), $\varepsilon_\Omega(q,t)\le4\omega_\rho(4t)$ with $\rho\ge s(q)/\sqrt{1+L^2}$.
- *Vertex*: $\varepsilon=0$.

So (DC) holds with $\bar\varepsilon(u)=8[4C_\psi\sqrt{1+L^2}u+\omega_0(4C\sqrt{1+L^2}u)]$, and $S(h)<\infty$. These cones have non-flat lateral strata, the edges, at which the paper's
Theorem A does not apply; they are not polyhedral, so Theorem 6.3/CZ does not apply either; and they are not quasiconvex at reentrant edges.

**G.5 ($C^{1,\rm Dini}$ images of such cones)** [sketch]. Let $\Omega\cap B=\Phi(T)\cap B$ with $\Phi$ a $C^{1,\rm Dini}$ diffeomorphism, $\Phi(0)=0$, $D\Phi(0)=I$, and $T$ as in G.3 or G.4 with
$\phi=0$. At $q=\Phi(\tilde q)$ with $\tilde q\in\partial T$ on a stratum, write $\Omega\cap B(q,17t)=\Theta(A\,W_{\tilde q})\cap B(q,17t)$. Here $W_{\tilde q}$ is the tangent cone of $T$ at $\tilde q$,
$A=D\Phi(\tilde q)$, and $\Theta(w)=\Phi(\tilde q+A^{-1}w)$. Then $\Lip(\Theta-\mathrm{id})\lesssim\omega(Ct)$ at scales below $c\,\dist(\tilde q,\text{deeper strata})$, and (4) gives (DC).
Not written in full: checking that $AW_{\tilde q}$ is a graph cone with uniform constant, and the bookkeeping between strata of $T$ and of $\Omega$.

**What Theorem G adds beyond Theorems C and E of `NOTE.md` (= Theorem 6.3 and Theorem A of the paper).** Those theorems need either flat pieces
(finitely many hyperplanes) or exact cones whose lateral boundary is Dini-flat off the spine. Theorem G allows:
(a) **non-flat lateral strata**: edges of curvilinear-polygon cones (G.4), and curved edges and faces of perturbed polyhedral cones (G.3);
(b) **non-conical vertices**: twisting cones (G.2), which are not cones at any scale and need not converge to their tangent cone at a Dini rate;
(c) **perturbations** of all of these by $C^{1,\rm Dini}$ functions (G.3) and, in sketch, diffeomorphisms (G.5).
The case $m=0$ (a single stratum) is the uniformly Dini one-sided Euler-defect condition. It contains convex domains ($E_F\le0$ for convex $F$, since the tangent plane at $w'$
lies below $F$ at $0$), $C^{1,\rm Dini}$ domains (E1), their sums, and Dini-quasiconvex domains in the sense of Zhu–Zhuge. By the identity of §1, their (3.16),
$(x_0-q)\cdot n\ge-|x_0-q|\,\omega(|x_0-q|)$, gives $E_{F_q}(w')\le(1+L^2)|w'|\omega(\sqrt{1+L^2}|w'|)$ a.e. **This case is known in substance** (Zhu–Zhuge, Remark 3.6, stated there
without proof).

## 7. What remains open

1. **Problem 1 (general Lipschitz, $C^1$, or small $L$, $d\ge3$)** [open; untouched]. Theorem F′ loses a factor $1+O(\eta(\rho))$ per scale. So a defect $\eta(2^{-j})$ that is not
   summable gives only growth bounds, exactly as Cor. 4.8 does for flatness. A $C^1$ boundary has two-sided defect $|E_{F_q}(w')|\le|w'|\omega(|w'|)$ (E1) with $\omega$ not Dini in
   general, and both signs occur. One-sidedness helps only for convex-like configurations, which is Zhu–Zhuge's mechanism. A general Lipschitz boundary
   can have a large one-sided defect at every point and every scale, for instance reentrant oscillations at all scales, and then no stratification satisfies (DC).
   Nothing here addresses such points.
2. **Problem 3 = ML2 (self-similar vertices, e.g. log-spirals)** [open]. For $\vartheta=c\log(1/r)$, $E_F/r=-c\,\psi'(\theta-\vartheta)$ has constant size, so Cor. F.2 does not apply.
   *Partial* [proved]: if $\theta_c:=\operatorname{ess\,sup}(-c\,\psi')^+\le1/32$, Theorem F′(b) gives $N_h(0,\rho)\le(1+15.96\theta_c)N_h(0,2\rho)$ at every small scale, hence the polynomial
   growth $N_h(0,r)\le A(\rho_0/r)^{\log_2(1+15.96\theta_c)}$, with $A:=\max_{[\rho_0/2,\rho_0]}N_h(0,\cdot)$. Any Lipschitz constant is allowed; only the one-sided twist must be small.
   *Conjecture* [conjecture]: Problem 3 has a positive answer. Possible route: in log-polar coordinates rotating with the spiral, $\Omega$
   becomes a fixed half-cylinder and the equation becomes translation invariant, with a first-order mixed term. The question is then whether solutions admit
   expansions in exponential solutions (Agmon–Nirenberg type), i.e. whether superexponential decay is excluded for this non-self-adjoint pencil. Not attempted.
3. **Problem 4 (quantitative)** [open]. Theorem G is qualitative: Lemma K is proved by contradiction, and $A_j$ uses continuity.
4. **The ML1 iteration with fixed cones is weaker than Cor. F.2** (Remark F.4, [sketch]). Bi-Lipschitz conjugacy to exact cones is not the natural scale-local quantity;
   the one-sided Euler defect is.
5. **G.5 and non-homogeneous polyhedral complexes** (several vertices joined by edges with curved faces) [sketch]: they need the bookkeeping of strata under
   $C^{1,\rm Dini}$ maps, not written.

## 8. Literature and openness re-check (searches of 2026-12-08; not exhaustive)

Sources checked: arXiv abstracts or full texts of Zhu–Zhuge (arXiv:2303.02046, now Adv. Math. 2026), Cai–Zhuge (arXiv:2403.00279), Felli–Ferrero (arXiv:1107.4518),
Kriventsov–Li (arXiv:2307.10517), arXiv:2305.00612 (asymptotics without monotonicity formulas); LMNN Lemmas 3–4 (`data/src/P132`); the paper's bibliography.
Web searches covered: conical almost monotonicity, perturbed cones, boundary doubling index at cone vertices, and works citing Cai–Zhuge (2025–2026). Nothing found
states Problem 2 or answers it.
- **Theorem F′: KNOWN in substance.** By the identity of §1, its hypothesis is the a.e. star-shapedness condition $(Y-x_1)\cdot\nu\ge0$ about $x_1=a\rho e_d$. Zhu–Zhuge
  Prop. 3.1 and (3.6) prove frequency monotonicity and the three-ball inequality for Lipschitz domains under exactly this condition (with $A=I$). Combined with the
  three-ball inclusions this is LMNN Lemma 4 and Zhu–Zhuge Lemma 3.4. The Euler-defect quantity itself is Felli–Ferrero's (7), $|\varphi-\nabla\varphi\cdot x'|\le C_0|x'|^{1+\delta}$.
- **Theorem F (answer to Problem 2), with constants depending only on $L$: NEW AS FAR AS WE CAN TELL.** The new input is Lemma B.2: bi-Lipschitz
  perturbations of Lipschitz graph cones have one-sided Euler defect $O((1+L^2)\beta)|w'|$ *uniformly up to the vertex*. The result is modest. It is a
  short combination of Euler's identity and the KN/LMNN scheme, as paper audit 1 (R3) predicted.
- **Cor. F.2 at a single point.** It contains vertex boundedness for Felli–Ferrero's class ($C^{1,\delta}$ perturbations of $C^1$ cones, with $C^2$ off the vertex), since their
  (7) gives a two-sided power-rate defect. Felli–Ferrero get much more there: the limit of the frequency and the asymptotics. Cor. F.2 allows Lipschitz cones,
  one-sided defects, Dini rates and no smoothness. **NEW AS FAR AS WE CAN TELL in this generality; modest.** Kriventsov–Li Thm 1.3 (the limit of the doubling
  index exists at conical points, possibly $+\infty$) does not give boundedness.
- **Theorem G, case $m=0$: KNOWN in substance** (Dini-quasiconvex domains; Zhu–Zhuge Remark 3.6). **Case $m\ge1$ with Examples G.2–G.4: NEW AS FAR AS WE CAN TELL.**
  Cai–Zhuge treat polytopes and remark that their approach may extend to piecewise smooth/convex domains without pursuing it. G.3 and G.4 are instances of that
  remark for (perturbed) conical configurations; G.2 (twisting cones) is of a different kind.
- **Lemma K**: a routine variant of Lemma 2.6 and of standard compactness arguments; no novelty claimed.

## 9. Claims ledger

| ID | Claim | Tag | Where |
|---|---|---|---|
| B0 | Constructor A's "first-order destruction of star-shapedness" heuristic is irrelevant for the centre $a\rho e_d$ (the audit is right) | [failed] (heuristic) | §1 |
| B1 | Lemma B.1: $\Theta(T)$ is an epigraph of a $\Lambda$-Lipschitz $F$, $F(0)=0$, $\Theta$ a bi-Lipschitz homeomorphism | [proved] | §2 |
| B2 | Lemma B.2: $\lvert E_F(w')\rvert\le C\beta\lvert w'\rvert$ a.e., $C\le\frac{8320}{3969}(1+L^2)$ for $\beta\sqrt{1+L^2}\le1/64$ | [proved] | §2 |
| B2n | Numerical check of B2 (ratios $\le1.07$ for $L=1$, $\le5.62$ for $L=3$, below the proved $C$); twisting-cone formula | [numerical] | `code_B/` |
| B3 | Lemma B.3: linearity of $E$; $\lvert E_r\rvert\le2\lambda_r\lvert w'\rvert$ | [proved] | §2 |
| B4 | Lemma B.4: $E_G<c$ on $B(0,\sigma)$ ⇒ $\{y_d>G\}\cap B(ce_d,\sigma)$ star-shaped about $ce_d$ | [proved] | §3 |
| F′ | Theorem F′: $\mathcal E_F(s)<a\rho$, $s>(4-a)\rho$ ⇒ $N_u(0,\rho)\le\kappa(a)N_u(0,2\rho)$; versions (a)–(c) | [proved]; known in substance | §3 |
| F | Theorem F (Problem 2): $\beta\le\frac1{68(1+L^2)}$ ⇒ $N_u(0,\rho)\le(1+34(1+L^2)\beta)N_u(0,2\rho)$, any $d$, no compactness of $\mathcal T$ | [proved] | §4 |
| F.1 | Dini sequence of conical approximations ⇒ $N_h(p,\cdot)$ bounded; factor $\exp(49(1+L^2)\int\beta\,dt/t)$ | [proved] | §5 |
| F.2 | Dini one-sided Euler defect ⇒ $N_h(p,\cdot)$ bounded; factor $\exp(12\int\varepsilon\,dt/t)$ or $\exp(23.1\int e_F(4t)\,dt/t)$ | [proved] | §5 |
| F.3 | Twisting cones with $\int_0\sup_{r<s}r\lvert\vartheta'\rvert\,ds/s<\infty$: vertex doubling bounded | [proved] | §5 |
| F.4 | $\beta^L_\Omega(0,t)\gtrsim\operatorname{osc}_{(0,17t)}\vartheta$, so F.1 needs $\int\mu\log(1/s)\,ds/s<\infty$ | [sketch] | §5 |
| K | Lemma K: compactness uniform over $L$-Lipschitz epigraphs, $K=2^{\lceil\log_2(10L+46)\rceil}$ | [proved] | §6.1 |
| G | Theorem G: (G)+(DC) ⇒ bounded $N_h$ on $G$; local (DC) everywhere ⇒ $S(h)<\infty$ | [proved] | §6.2 |
| G.1 | Theorem G contains the paper's Theorem A | [proved] | §6.3 |
| G.2 | $S(h)<\infty$ for twisting cones with Dini twist rate ($\psi\in C^2$, $r^2\vartheta''$ bounded) | [proved] | §6.3 |
| G.3 | $S(h)<\infty$ for $f=g+\phi$, $g$ PL homogeneous over a fan, $\phi\in C^{1,\rm Dini}$, any $d$, $L$ | [proved, modulo Hoffman's bound (classical)] | §6.3 |
| G.4 | $S(h)<\infty$ for cones over curvilinear polygons with $C^{1,\rm Dini}$ sides, $d=3$ | [proved] | §6.3 |
| G.5 | $C^{1,\rm Dini}$-diffeomorphic images of G.3/G.4 cones | [sketch] | §6.3 |
| G0 | Case $m=0$ of G (uniform Dini one-sided defect) contains Dini-quasiconvex domains | [proved]; known in substance | §6.3 |
| O1 | Problem 1 ($d\ge3$ general Lipschitz / $C^1$) | [open] | §7 |
| O2 | Log-spiral vertex: polynomial growth for small one-sided twist | [proved] | §7 |
| O3 | Problem 3 (ML2) positive | [conjecture] | §7 |
| O4 | Problem 4 (quantitative) | [open] | §7 |
| L | Novelty: F′ and G ($m=0$) known in substance; F, F.2, G ($m\ge1$, G.2–G.4) new as far as we can tell (modest) | literature check, not exhaustive | §8 |
