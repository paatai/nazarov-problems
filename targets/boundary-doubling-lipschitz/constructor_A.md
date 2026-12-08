# Constructor A — boundary-doubling-lipschitz (P132-Q1 / N099), first pass, 2026-12-08

Mechanism: exact symmetry/structure. (i) $d=2$: conformal map + Schwarz reflection + Koebe distortion + quasisymmetry.
(ii) any $d$: separation of variables at the vertex of an exact cone. (iii) any $d$: exact local conical structure at every boundary point
(polyhedral boundaries), compactness at unit scale, induction on the dimension of the spine. (iv) any $d$: LMNN's Lemma 4 at a single scale with an
explicit constant, iterated with summable errors, and combined with (iii) at conical points with Dini-flat sides. Notation and the statement (Q$_L$) as in
NOTE.md §2: $H_h(x,r)=\int_{B(x,r)\cap\Omega}h^2$, $N_h(x,r)=\log\frac{H_h(x,2r)}{H_h(x,r)}$, $S(h)=\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ 0<r<R/16\}$.

## 0. Results (tags)
- **Theorem A** [proved, audit pending]. $d=2$, (H$_L$) with any $L<\infty$: $S(h)<\infty$. (§2)
- **Theorem B** [proved, audit pending]. Any $d\ge2$; $T=\{t\omega:t>0,\omega\in\Sigma\}$, $\Sigma\subset S^{d-1}$ open with $\lambda_1(\Sigma)>0$; $h\in C(\overline T\cap B(0,R))$
  harmonic in $T\cap B(0,R)$, $h=0$ on $\partial T\cap B(0,R)$, $h\not\equiv0$: $t\mapsto\log H_h(0,e^t)$ is convex on $(-\infty,\log R)$, hence $r\mapsto N_h(0,r)$
  is nondecreasing on $(0,R/2)$. (§3)
- **Theorem C** [proved, audit pending]. Any $d\ge2$, (H$_L$) with any $L<\infty$, and $\partial\Omega\cap B$ contained in finitely many affine hyperplanes
  (polyhedral Lipschitz graph): $S(h)<\infty$. (§4)
- **Theorem D** [proved, audit pending]. Any $d$: LMNN Lemma 4 at a single scale with explicit constant,
  $N_h(p,\rho)\le(1+84\tau)N_h(p,2\rho)$ when $\partial\Omega\cap B(p,17\rho)\in Lip(\tau)$, $\tau<1/64$; hence
  $N_h(p,r)\le e^{122\int_r^{\rho_0}\tau(p,t)dt/t}N_h(p,2^kr)$, so uniformly Dini-flat boundaries have $S(h)<\infty$, with explicit growth bounds for $C^1$ moduli. (§5)
- **Theorem E** [proved, audit pending]. Any $d$, any $L$: if $\Omega\cap B$ is a Lipschitz graph cone whose lateral boundary is Dini-flat at scales
  comparable to the distance to the spine, then $S(h)<\infty$. Examples (via the sketched standard Lemma G): circular cones and their complements,
  any aperture. For log-spiral cones in $d=3$, $S(h)<\infty$ iff $N_h(0,\cdot)$ is bounded at the vertex (Proposition E.2, modulo Lemma G). (§6)
- Not obtained: (Q$_L$) for general Lipschitz, or even $C^1$, boundaries in $d\ge3$; no counterexample. The smallest missing lemma
  (ML1: conical almost-monotonicity with an error linear in the deviation from a cone), ML2 (self-similar vertices) and heuristics are in §7
  [open]/[heuristic].

## 1. Preliminaries (all $d\ge2$)
Throughout, (H$_L$) holds; after an isometry $x=0$ and $\Omega\cap B=\{y\in B:\ y_d>f(y')\}$, $f:B^{d-1}(0,R)\to\R$ $L$-Lipschitz, $f(0)=0$.
Then $\partial\Omega\cap B=\{(y',f(y'))\}\cap B$ (because $\Omega\cap B=V\cap B$ with $V$ the open epigraph, and $\partial\Omega\cap B=\partial(\Omega\cap B)\cap B$).

**Lemma 1.1** [proved]. Let $K\subset\overline\Omega$ be compact and $0<a\le b$. Then $(x_0,r)\mapsto N_h(x_0,r)$ is finite and continuous on $K\times[a,b]$,
hence bounded there.
*Proof.* $h$ is bounded on the compact set $\overline\Omega\cap\{z:\operatorname{dist}(z,K)\le2b\}$, say by $A$. For $(x_0,r),(x_0',r')\in K\times[a,2b]$,
$|H_h(x_0,r)-H_h(x_0',r')|\le A^2|B(x_0,r)\triangle B(x_0',r')|\to0$ as $(x_0',r')\to(x_0,r)$. $H_h(x_0,r)>0$: $B(x_0,r)\cap\Omega$ is a nonempty
open subset of the connected $\Omega$ ($x_0\in\overline\Omega$), and a harmonic $h\not\equiv0$ cannot vanish on a nonempty open subset. So
$N_h=\log H_h(\cdot,2\cdot)-\log H_h(\cdot,\cdot)$ is continuous on the compact $K\times[a,b]$. ∎

**Lemma 1.2 (localization)** [proved]. Suppose every $p\in K_0:=\partial\Omega\cap\overline B(0,R/4)$ has $\delta_p>0$, $r_p>0$ with
$\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap B(p,\delta_p),\ 0<r<r_p\}<\infty$. Then $S(h)<\infty$.
*Proof.* $K_0$ is compact (closed and bounded) and contains $\partial\Omega\cap\frac14B$. Cover it by $B(p_i,\delta_{p_i})$, $i\le n$; let
$r_*=\min(\min_ir_{p_i},R/16)$. For $r<r_*$ use the local bounds; for $r\in[r_*,R/16]$ use Lemma 1.1 with $K=K_0$, $[a,b]=[r_*,R/16]$. ∎

**Lemma 1.3 (change of centre)** [proved]. For any $x_1,x_2\in\overline\Omega$ with $|x_1-x_2|\le s$ and $r\ge2s$,
$N_h(x_1,r)\le N_h(x_2,r/2)+N_h(x_2,r)+N_h(x_2,2r)$.
*Proof.* $B(x_1,2r)\subset B(x_2,2r+s)\subset B(x_2,4r)$ and $B(x_1,r)\supset B(x_2,r-s)\supset B(x_2,r/2)$; so
$N_h(x_1,r)\le\log\frac{H_h(x_2,4r)}{H_h(x_2,r/2)}$, a telescoping sum of the three doubling indices. ∎

**Fact 1.4 (subharmonicity; LMNN eq. (2))** [cited, elementary]. If $h\in C(\overline\Omega)$ is harmonic in $\Omega$ and $h=0$ on $\partial\Omega\cap B'$ ($B'$ a ball),
then $v=h^2$ on $\Omega\cap B'$, $v=0$ on $B'\setminus\Omega$, is continuous and subharmonic in $B'$; hence $h(y)^2\le|B(y,\rho)|^{-1}\int_{B(y,\rho)\cap\Omega}h^2$ whenever
$B(y,\rho)\subset B'$, $y\in\Omega$. (At points of $B'\setminus\Omega$, $v=0$ is $\le$ every mean of $v\ge0$; inside $\Omega$, $h^2$ is subharmonic.)

**Fact 1.5 (interior monotonicity; LMNN eq. (4))** [cited]. If $u$ is harmonic in an open set $U\supset B(w,2\rho_0)$ and $u\not\equiv0$ near $w$, then
$N_u(w,\rho)\le N_u(w,\rho_0)$ for $0<\rho\le\rho_0$, where $N_u(w,\rho)=\log(\int_{B(w,2\rho)}u^2/\int_{B(w,\rho)}u^2)$. (Spherical-harmonic expansion: this is
Theorem B with $\Sigma=S^{d-1}$, all $\alpha_k\ge0$; the proof in §3 applies verbatim, with no boundary.)

## 2. Theorem A: $d=2$, any Lipschitz constant

**Theorem A.** Let $d=2$ and (H$_L$) hold with some $L\in(0,\infty)$. Then $S(h)<\infty$.

Cited facts (plane):
- [Koebe] For $\varphi:\mathbb D\to\C$ univalent and $w\in\mathbb D$: $\frac14(1-|w|^2)|\varphi'(w)|\le\operatorname{dist}(\varphi(w),\partial\varphi(\mathbb D))\le(1-|w|^2)|\varphi'(w)|$
  (Pommerenke, *Boundary Behaviour of Conformal Maps*, 1992, Cor. 1.4); distortion theorem: for $F$ univalent in $\mathbb D$,
  $|F'(0)|\frac{1-|\xi|}{(1+|\xi|)^3}\le|F'(\xi)|\le|F'(0)|\frac{1+|\xi|}{(1-|\xi|)^3}$ (ibid., Thm 1.3).
- [Carathéodory] A conformal map of $\mathbb D$ onto a Jordan domain extends to a homeomorphism of the closures (ibid., Thm 2.6).
- [Ahlfors] If $G$ is bounded by a quasicircle (image of a circle under a quasiconformal self-map of the plane), a conformal map
  $\varphi:\mathbb D\to G$ extends to a quasiconformal homeomorphism $\hat\varphi$ of $\hat\C$ (ibid., Ch. 5; Ahlfors 1963). We may assume $\hat\varphi(\infty)=\infty$
  (post-compose with a quasiconformal self-map of $\hat\C$ equal to the identity near $\overline G$ and moving $\hat\varphi(\infty)$ to $\infty$), so $\hat\varphi:\C\to\C$.
- [QS] A quasiconformal homeomorphism $F:\C\to\C$ is $\eta$-quasisymmetric for some increasing homeomorphism $\eta:[0,\infty)\to[0,\infty)$:
  $|F(a)-F(b)|\le\eta\big(\tfrac{|a-b|}{|a-c|}\big)|F(a)-F(c)|$ for all $a,b,c$ with $a\ne c$ (Gehring, Väisälä; see Heinonen, *Lectures on Analysis on
  Metric Spaces*, 2001, Ch. 11). Necessarily $\eta(1)\ge1$ (swap $b,c$).
- [Reflection] If $u$ is harmonic in $\mathbb D$, continuous on $\mathbb D\cup I$ with $I\subset\partial\mathbb D$ an open arc, and $u=0$ on $I$, then $\tilde u(z):=-u(1/\bar z)$ for
  $|z|>1$ extends $u$ to a harmonic function on $U:=\mathbb D\cup I\cup\{z:1<|z|<2,\ z/|z|\in I\}$ (conjugate by a Möbius map sending $\partial\mathbb D$ to $\R$ and
  use the reflection principle for harmonic functions across a line).

*Proof.* By Lemma 1.2 it suffices to fix $p=(t_p,f(t_p))\in K_0$ and produce $\delta_p,r_p$. Note $|t_p|\le|p|\le R/4$.

**Step 1 (a quasidisk $G$).** Let $a:=R/(8(2+L))$, let $\tilde f:\R\to\R$ be an $L$-Lipschitz extension of $f|_{[t_p-a,t_p+a]}$, $\Phi(t,s):=(t,\tilde f(t)+s)$,
$Q:=(t_p-a,t_p+a)\times(0,a)$ and $G:=\Phi(Q)$.
(i) $G\subset\Omega\cap B(p,R/8)$: for $(t,y)\in G$, $|(t,y)-p|\le|t-t_p|+|f(t)-f(t_p)|+(y-f(t))<(2+L)a=R/8$, so $(t,y)\in B$, and $y>f(t)$.
(ii) $\Gamma:=\{(t,f(t)):|t-t_p|<a\}$ is an open arc of the Jordan curve $\partial G$ and $\Gamma\subset\partial\Omega\cap B$, so $h=0$ on $\Gamma$.
(iii) Put $\delta_p:=a/4$, $r^{(1)}_p:=a/(8(1+L))$. If $x_0\in\partial\Omega\cap B(p,\delta_p)$ and $0<r<r^{(1)}_p$, then $x_0=(t_0,f(t_0))$ with $|t_0-t_p|<a/4$, and
$B(x_0,2r)\cap\Omega=B(x_0,2r)\cap G$. Indeed $B(x_0,2r)\subset B$; if $z=(t,y)\in B(x_0,2r)\cap\Omega$ then $y>f(t)$, $|t-t_p|<a/4+2r<a/2$ and
$y-f(t)\le|y-f(t_0)|+L|t-t_0|<2(1+L)r<a/4$, so $z\in G$; and $G\subset\Omega$. Hence $N_h(x_0,r)$ may be computed in $G$. Let $\Gamma':=\{(t,f(t)):|t-t_p|\le a/4\}$ (compact, $\subset\Gamma$).
(iv) $\partial G$ is a quasicircle: $\Phi$ is a bilipschitz homeomorphism of $\R^2$ ($|\Phi(z)-\Phi(z')|\le(1+L)|z-z'|$, $\Phi^{-1}(t,y)=(t,y-\tilde f(t))$ likewise), the
rectangle $Q$ is the image of a disc under a bilipschitz self-map of $\R^2$, and bilipschitz maps of $\R^2$ are quasiconformal.

**Step 2 (conformal map, reflection, uniform interior doubling).** Let $\varphi:\mathbb D\to G$ be conformal; by [Carathéodory] and [Ahlfors] it extends to a
quasiconformal homeomorphism $\hat\varphi$ of $\C$; $\psi:=\hat\varphi^{-1}$ is quasiconformal, hence $\eta$-quasisymmetric by [QS]. $I:=\psi(\Gamma)$ is an open arc of $\partial\mathbb D$
and $I':=\psi(\Gamma')\subset I$ is a compact subarc. $u:=h\circ\varphi\in C(\overline{\mathbb D})$ is harmonic in $\mathbb D$ (composition with a conformal map) and $u=0$ on $I$.
Let $\tilde u$ be its reflection, harmonic on the connected open set $U\supset I$ ([Reflection]); $\tilde u\not\equiv0$ since $h\not\equiv0$ on $G$. Choose $s_0\in(0,1/8]$ with
$\operatorname{dist}(I',\C\setminus U)>8s_0$ and put $W:=\{w:\operatorname{dist}(w,I')\le2s_0\}$ (compact; $B(w,6s_0)\subset U$ for $w\in W$). By Lemma 1.1 applied to $\tilde u$ on $U$
(the same proof), $N^*:=\max_{w\in W}N_{\tilde u}(w,3s_0)<\infty$, and by Fact 1.5, $N_{\tilde u}(w,\rho)\le N^*$ for all $w\in W$, $0<\rho\le3s_0$.

**Step 3 (geometry at one scale).** Constants: $c_0:=\frac1{4\sqrt{1+L^2}}$, $K_1:=\eta(4)\,\eta(1/(4c_0))\ (\ge1)$, $\kappa:=c_0/12$, $m:=\lceil\log_2(3K_1/\kappa)\rceil$.
Choose $r^{(2)}_p>0$ such that $|z-z'|\le2r^{(2)}_p$, $z,z'\in\overline G$ imply $|\psi(z)-\psi(z')|\le s_0/K_1$ (uniform continuity on the compact $\overline G$), and let
$r_p:=\min(r^{(1)}_p,r^{(2)}_p)$. Fix $x_0=(t_0,f(t_0))\in\partial\Omega\cap B(p,\delta_p)$ (so $x_0\in\Gamma'$) and $0<r<r_p$. Put
$y:=(t_0,f(t_0)+r/2)$, $\zeta_0:=\psi(x_0)\in I'$, $w:=\psi(y)\in\mathbb D$, $\rho:=1-|w|$, $\rho_2:=\max\{|\psi(z)-\zeta_0|:z\in\overline G\cap\overline B(x_0,2r)\}$.
(a) $\operatorname{dist}(y,\partial G)\ge2c_0r$ and $B(y,2c_0r)\subset B(x_0,r)\cap G$. For the graph of $\tilde f$: if $|t-t_0|=\sigma$ then the vertical gap is
$\ge r/2-L\sigma$, and $\min_{\sigma\ge0}(\sigma^2+(r/2-L\sigma)_+^2)=\frac{(r/2)^2}{1+L^2}$, so the distance is $\ge\frac{r}{2\sqrt{1+L^2}}=2c_0r$; the top side of $G$ is at vertical gap
$\ge a-r/2\ge a/2$, hence at distance $\ge\frac{a}{2\sqrt{1+L^2}}\ge2c_0r$; the vertical sides are at distance $\ge3a/4$. Also $|y-x_0|=r/2$ and $2c_0r\le r/2$.
(b) $\rho\le|w-\zeta_0|\le\rho_2\le K_1\rho$. The first two inequalities: $\zeta_0\in\partial\mathbb D$ and $y\in\overline B(x_0,2r)$. For the third, [QS] for $\psi$ with the triple
$(x_0,z,y)$, $|z-x_0|\le2r$, gives $|\psi(z)-\zeta_0|\le\eta(4)|w-\zeta_0|$; and with $\zeta_1\in\partial\mathbb D$, $|w-\zeta_1|=\rho$, $z_1:=\hat\varphi(\zeta_1)\in\partial G$, the triple $(y,x_0,z_1)$
gives $|w-\zeta_0|\le\eta\big(\tfrac{|y-x_0|}{|y-z_1|}\big)|w-\zeta_1|\le\eta(1/(4c_0))\rho$, because $|y-z_1|\ge2c_0r$ by (a).
(c) By [Koebe] at $w$ and (a) ($2c_0r\le\operatorname{dist}(y,\partial G)\le r/2$): $\frac{c_0r}{\rho}\le|\varphi'(w)|\le\frac{2r}{\rho}$. Applying the distortion theorem to
$F(\xi)=\varphi(w+\rho\xi)$: for $|z-w|\le\rho/2$, $\frac4{27}|\varphi'(w)|\le|\varphi'(z)|\le12|\varphi'(w)|$.
(d) $D_w:=B(w,\kappa\rho)$ satisfies $\varphi(D_w)\subset B(y,2c_0r)\subset B(x_0,r)\cap G$ (since $|\varphi(z)-y|\le12|\varphi'(w)|\kappa\rho\le24\kappa r=2c_0r$), and
$|\varphi'|\ge\frac{4c_0}{27}\frac r\rho$ on $D_w$.
(e) $\rho_2\le s_0/K_1\le s_0$ by the choice of $r^{(2)}_p$; hence $w\in W$ ($|w-\zeta_0|\le\rho_2$), $B(\zeta_0,2\rho_2)\subset U$, and, since $2^{m-1}<3K_1/\kappa\le2^m$ and
$\rho\le\rho_2$: $2^{m-1}\kappa\rho<3K_1\rho\le3K_1\rho_2\le3s_0$, $3\rho_2\le3K_1\rho\le2^m\kappa\rho$, and $2^m\kappa\rho<6K_1\rho\le6s_0$ (so $B(w,2^m\kappa\rho)\subset U$).

**Step 4 (the estimate).** Lower bound, by (d) and the change of variables $z=\varphi(\xi)$ (Jacobian $|\varphi'|^2$):
$H_h(x_0,r)\ge\int_{\varphi(D_w)}h^2=\int_{D_w}u^2|\varphi'|^2\ge\big(\tfrac{4c_0}{27}\big)^2\tfrac{r^2}{\rho^2}\int_{D_w}u^2$.
Upper bound, by Step 1(iii), $\psi(B(x_0,2r)\cap G)\subset\overline B(\zeta_0,\rho_2)$, Fact 1.4 for $\tilde u^2$ on $B(\zeta_0,2\rho_2)\subset U$, $B(\zeta_0,2\rho_2)\subset B(w,3\rho_2)\subset B(w,2^m\kappa\rho)$, and
Step 2 (all radii $2^j\kappa\rho$, $j<m$, are $\le3s_0$ by (e)):
$H_h(x_0,2r)\le4\pi r^2\sup_{\overline B(\zeta_0,\rho_2)}\tilde u^2\le\frac{4r^2}{\rho_2^2}\int_{B(\zeta_0,2\rho_2)}\tilde u^2\le\frac{4r^2}{\rho_2^2}\int_{B(w,2^m\kappa\rho)}\tilde u^2
\le\frac{4r^2}{\rho_2^2}e^{mN^*}\int_{D_w}u^2.$
Dividing and using $\rho\le\rho_2$: $N_h(x_0,r)\le mN^*+\log\big(4(27/(4c_0))^2\big)$. This holds for all $x_0\in\partial\Omega\cap B(p,\delta_p)$, $0<r<r_p$; Lemma 1.2 ends the proof. ∎

*Remarks.* (1) $m$ and the additive constant depend only on $L$ and $\eta$; only $N^*$ depends on $h$. A quantitative form (Q-quant) would need $N^*$ bounded by the doubling of $h$ at the top
scale; not attempted [open]. (2) The proof uses about $\partial\Omega\cap B$ only: a quasicircle $\partial G\supset\Gamma$ with $G\subset\Omega$, $B(x_0,2r)\cap\Omega=B(x_0,2r)\cap G$, and interior
corkscrew points $y$ with $\operatorname{dist}(y,\partial G)\ge c\,r$, $|y-x_0|\le r/2$. These hold for local chord-arc boundaries too [not written in detail].

## 3. Theorem B: monotonicity at the vertex of an exact cone (any $d$)

Setting. $\Sigma\subset S^{d-1}$ open, nonempty, with $\lambda_1(\Sigma):=\inf\{\int_\Sigma|\nabla_Sv|^2/\int_\Sigma v^2: v\in H^1_0(\Sigma)\setminus\{0\}\}>0$ (true if $S^{d-1}\setminus\Sigma$ has nonempty
interior, e.g. for every Lipschitz graph cone, whose complement contains $\{y_d<-L|y'|\}$). $T:=\{t\omega:t>0,\omega\in\Sigma\}$, $0<R\le\infty$.
$(\varphi_k)_{k\ge1}$: an $L^2(\Sigma)$-orthonormal basis of real Dirichlet eigenfunctions, $\varphi_k\in H^1_0(\Sigma)$, $\int\nabla_S\varphi_k\cdot\nabla_Sv=\lambda_k\int\varphi_kv$ for all
$v\in H^1_0(\Sigma)$, $0<\lambda_1\le\lambda_2\le\dots\to\infty$ (exists: $H^1_0(\Sigma)\hookrightarrow L^2(\Sigma)$ is compact by Rellich on the compact manifold $S^{d-1}$).
$\alpha_k:=-\frac{d-2}2+\sqrt{\frac{(d-2)^2}4+\lambda_k}>0$.

**Theorem B.** Let $h\in C(\overline T\cap B(0,R))$ be harmonic in $T\cap B(0,R)$, $h=0$ on $\partial T\cap B(0,R)$, $h\not\equiv0$. Then there are $c_k\in\R$ with
(i) $a_k(\rho):=\int_\Sigma h(\rho\omega)\varphi_k(\omega)\,d\sigma(\omega)=c_k\rho^{\alpha_k}$ for $0<\rho<R$;
(ii) $H(r):=H_h(0,r)=\sum_kc_k^2\frac{r^{2\alpha_k+d}}{2\alpha_k+d}\in(0,\infty)$ for $0<r<R$;
(iii) $t\mapsto\log H(e^t)$ is convex on $(-\infty,\log R)$; hence $r\mapsto N_h(0,r)$ is nondecreasing on $(0,R/2)$, and $N_h(0,r)\to(2\alpha_{k_0}+d)\log2$ as $r\to0$,
$k_0:=\min\{k:c_k\ne0\}$.

*Proof.* **Step 1 (finite energy up to $\partial T$).** Fix $0<R'<R''<R$ and $\eta\in C^\infty_c(B(0,R''))$, $0\le\eta\le1$, $\eta=1$ on $B(0,R')$. For $\varepsilon>0$,
$F_\varepsilon:=\{z\in\overline T\cap\overline B(0,R''):|h(z)|\ge\varepsilon\}$ is compact and disjoint from $\partial T$, so $F_\varepsilon\subset T$. $w:=(h-\varepsilon)_+$ is locally Lipschitz in $T$ and
$\eta^2w$ is Lipschitz with compact support in $T$ (inside $F_\varepsilon$). As $\Delta h=0$ in $T$ and $\nabla w=\nabla h\,1_{\{h>\varepsilon\}}$ a.e.,
$0=\int\nabla h\cdot\nabla(\eta^2w)=\int\eta^2|\nabla w|^2+2\int\eta w\nabla w\cdot\nabla\eta$, so $\int\eta^2|\nabla w|^2\le4\int w^2|\nabla\eta|^2\le4\|\nabla\eta\|_\infty^2\int_{T\cap B(0,R'')}h^2<\infty$
($h$ is bounded on the compact $\overline T\cap\overline B(0,R'')$). Letting $\varepsilon\downarrow0$ (monotone convergence), and doing the same for $-h$: $\int_{T\cap B(0,R')\cap\{h\ne0\}}|\nabla h|^2<\infty$.
On a component of $T$ where $h\not\equiv0$, $\{h=0\}$ is null (real analyticity); on a component where $h\equiv0$, $\nabla h=0$. So $\nabla h\in L^2(T\cap B(0,R'))$.
Moreover $h^\varepsilon:=\operatorname{sgn}(h)(|h|-\varepsilon)_+$ satisfies $|h^\varepsilon-h|\le\varepsilon$, $\nabla h^\varepsilon=\nabla h\,1_{\{|h|>\varepsilon\}}\to\nabla h$ a.e. with domination, so $h^\varepsilon\to h$ in
$W^{1,2}(T\cap B(0,R'))$, and $\operatorname{supp}h^\varepsilon\cap\overline B(0,R')\subset F_\varepsilon$.

**Step 2 (slices are in $H^1_0(\Sigma)$).** Write $x=\rho\omega$, $h_\rho:=h(\rho\,\cdot)|_\Sigma$; $|\nabla h|^2=(\partial_\rho h)^2+\rho^{-2}|\nabla_Sh_\rho|^2$. For $\delta\in(0,R')$, by Fubini,
$\int_\delta^{R'}\|h^\varepsilon_\rho-h_\rho\|^2_{H^1(\Sigma)}d\rho\le\max(1,R'^2)\delta^{1-d}\|h^\varepsilon-h\|^2_{W^{1,2}(T\cap B(0,R'))}\to0$, so along a sequence $\varepsilon_j\downarrow0$, $h^{\varepsilon_j}_\rho\to h_\rho$ in
$H^1(\Sigma)$ for a.e. $\rho\in(\delta,R')$. Each $h^\varepsilon_\rho$ is Lipschitz with compact support in $\Sigma$ ($\subset\{\omega:\rho\omega\in F_\varepsilon\}$; $h$ is smooth near $F_\varepsilon$), hence in the
closed subspace $H^1_0(\Sigma)$. Letting $\delta=1/n\to0$: $h_\rho\in H^1_0(\Sigma)$ for a.e. $\rho\in(0,R')$.

**Step 3 (Euler equation for $a_k$).** $a_k$ is continuous on $(0,R)$ and $|a_k(\rho)|\le\sigma(\Sigma)^{1/2}\sup_{T\cap B(0,R')}|h|$ for $\rho<R'$ (bounded as $\rho\downarrow0$; $h$ is
continuous at $0\in\partial T$). Let $\psi\in C^\infty_c((0,R'))$, $\Psi(\rho\omega):=\psi(\rho)\varphi_k(\omega)$. With $\varphi_{k,j}\in C^\infty_c(\Sigma)\to\varphi_k$ in $H^1(\Sigma)$, $\Psi_j:=\psi(\rho)\varphi_{k,j}(\omega)\in
C^\infty_c(T\cap B(0,R'))$, $\Psi_j\to\Psi$ in $W^{1,2}$ and $\int\nabla h\cdot\nabla\Psi_j=-\int\Psi_j\Delta h=0$; by Step 1, $\int\nabla h\cdot\nabla\Psi=0$. In polar coordinates, using Step 2 and
the eigen-equation with $v=h_\rho$ (a.e. $\rho$):
$0=\int_0^{R'}\big[\psi'(\rho)b_k(\rho)+\lambda_k\rho^{-2}\psi(\rho)a_k(\rho)\big]\rho^{d-1}d\rho$, $\ b_k(\rho):=\int_\Sigma\partial_\rho h(\rho\omega)\varphi_k(\omega)d\sigma\in L^1_{loc}((0,R'))$.
Also $a_k'=b_k$ in $\mathcal D'((0,R'))$ (Fubini and integration by parts along each ray, on which $h$ is smooth). Hence $(\rho^{d-1}a_k')'=\lambda_k\rho^{d-3}a_k$ in
$\mathcal D'((0,R'))$; the right side is continuous, so $\rho^{d-1}a_k'$ is $C^1$, $a_k\in C^2$ solves $a_k''+\frac{d-1}\rho a_k'-\frac{\lambda_k}{\rho^2}a_k=0$, and
$a_k=c_k\rho^{\alpha_k}+c_k'\rho^{\alpha_k^-}$ with $\alpha_k^-=-\frac{d-2}2-\sqrt{\frac{(d-2)^2}4+\lambda_k}<0$ (distinct roots, $\lambda_k>0$). Boundedness at $0$ forces $c_k'=0$; $R'$ is arbitrary: (i).

**Step 4 ((ii), (iii)).** $h_\rho\in C(\overline\Sigma)\subset L^2(\Sigma)$, so by Parseval $\int_\Sigma h_\rho^2=\sum_kc_k^2\rho^{2\alpha_k}$, and by Tonelli $H(r)=\int_0^r\rho^{d-1}\int_\Sigma h_\rho^2\,d\sigma\,d\rho
=\sum_kc_k^2\frac{r^{2\alpha_k+d}}{2\alpha_k+d}$; finite ($h$ bounded on $\overline T\cap\overline B(0,r)$) and positive (if all $c_k=0$ then $h\equiv0$). With $b_k:=\frac{c_k^2}{2\alpha_k+d}\ge0$,
$\beta_k:=2\alpha_k+d$, Hölder's inequality for sums gives $\sum_kb_ke^{\beta_k(\theta t_1+(1-\theta)t_2)}\le(\sum_kb_ke^{\beta_kt_1})^\theta(\sum_kb_ke^{\beta_kt_2})^{1-\theta}$: $F(t):=\log H(e^t)$ is convex.
For convex $F$ and $c>0$, $t\mapsto F(t+c)-F(t)$ is nondecreasing; with $c=\log2$ this is $N_h(0,e^t)$. Finally $H(r)=r^{\beta_{k_0}}(A+o(1))$, $A>0$, by dominated
convergence of the tail $\sum_{\beta_k>\beta_{k_0}}b_kr^{\beta_k-\beta_{k_0}}$. ∎

**Corollary B.1** [proved]. If moreover $T+v=T$ for all $v$ in a linear subspace $S$, then each $v\in S$ is a vertex of $T$ ($v+t(y-v)=ty+(1-t)v\in T$ for
$y\in T$, $t>0$), and Theorem B applied to $h(v+\cdot)$ on $T\cap B(0,R-|v|)$ gives: $r\mapsto N_h(v,r)$ is nondecreasing on $(0,(R-|v|)/2)$.

*Remarks.* (1) Theorem B alone does not bound $S(h)$ for a cone: at lateral points $p\ne0$ the cone is not conical about $p$ in general, and the
problem at $p$ is a general $(d$-dimensional) Lipschitz problem. This is why Theorem C requires exact conicity at every boundary point.
(2) Cross-check [sketch]: for Lipschitz graph cones, (iii) also follows from the Kukavica–Nyström inequality LMNN (6) (which says exactly that
$t\mapsto\log H_h(x_1,e^t)$ is convex when $\Omega\cap B(x_1,R)$ is star-shaped w.r.t. $x_1\in\Omega$): $T$ is star-shaped w.r.t. $x_1=\epsilon e_d$, mollification $g*\phi_\delta$ keeps
$(y-\epsilon e_d)\cdot(\nabla g_\delta,-1)=y'\cdot\nabla g_\delta-g_\delta+\epsilon\ge\epsilon-L\delta>0$ (Euler's identity for $g$), then let $\epsilon\to0$.

## 4. Theorem C: polyhedral Lipschitz graph boundaries (any $d$, any $L$)

**Definitions.** A *Lipschitz graph cone* (constant $L$) is, after a rotation, $T=\{y:y_d>g(y')\}$ with $g:\R^{d-1}\to\R$ $L$-Lipschitz and positively
1-homogeneous. Then: $T$ is a cone with vertex $0$; $T$ is connected (homeomorphic to a half-space via $(y',y_d)\mapsto(y',y_d-g(y'))$), hence so are
$\Sigma_T:=T\cap S^{d-1}$ (image of $T$ under $y\mapsto y/|y|$) and $T\cap B(0,\rho)=(0,\rho)\Sigma_T$; $\lambda_1(\Sigma_T)>0$. Its *spine* $S(T):=\{v:T+v=T\}$ is a linear subspace
($T+v=T\Rightarrow T+tv=t(T+v)=T$ for $t>0$, and $T-v=T$), $S(T)\ne\R^d$, and each $v\in S(T)$ is a vertex of $T$. $T$ is *polyhedral* if $\partial T\subset\bigcup\mathcal A$ for
a finite set $\mathcal A$ of linear hyperplanes.

**Lemma C.1 (local conicity)** [proved]. Let $g:\R^{d-1}\to\R$ be $L$-Lipschitz, $V=\{y_d>g(y')\}$, $z\in\partial V$, $\rho>0$, and $\partial V\cap B(z,\rho)\subset P_1\cup\dots\cup P_m$,
affine hyperplanes with $z\in P_i$. Put $\rho':=\rho/(1+L)$. There is an $L$-Lipschitz positively 1-homogeneous $g_z$ with $g(z'+\xi)=z_d+g_z(\xi)$ for $|\xi|<\rho'$;
hence $V\cap B(z,\rho')=(z+T_z)\cap B(z,\rho')$ with the Lipschitz graph cone $T_z:=\{y_d>g_z(y')\}$, and $\partial T_z\subset\bigcup_i(P_i-z)$ (linear hyperplanes).
*Proof.* Let $G(\xi):=g(z'+\xi)-z_d$ and $X(\xi):=(z'+\xi,g(z'+\xi))$; for $|\xi|<\rho'$, $|X(\xi)-z|\le(1+L)|\xi|<\rho$, so $X(\xi)\in\partial V\cap B(z,\rho)\subset\bigcup P_i$. Write
$P_i-z=\{n_i\cdot y=0\}$. If $n_{i,d}\ne0$: $X(\xi)\in P_i\iff G(\xi)=\ell_i(\xi):=-n_i'\cdot\xi/n_{i,d}$ (linear); if $n_{i,d}=0$: $X(\xi)\in P_i\iff n_i'\cdot\xi=0$. Let $Z'\subset\R^{d-1}$ be the
union of the hyperplanes $\{n_i'\cdot\xi=0\}$ ($n_{i,d}=0$) and $\{\ell_i=\ell_j\}$ ($\ell_i\ne\ell_j$) — closed, empty interior. On a component $C$ of $\R^{d-1}\setminus Z'$ (an open convex
cone), for $\xi\in C\cap B'(0,\rho')$, $G(\xi)$ is one of the pairwise distinct numbers $\ell_i(\xi)$; the sets $\{G=\ell_i\}\cap C\cap B'(0,\rho')$ are relatively closed, disjoint,
finitely many, and cover the connected set $C\cap B'(0,\rho')$, so $G=\ell_C$ (one linear function) there. Hence $G(t\xi)=tG(\xi)$ for $t\in(0,1]$ on $B'(0,\rho')\setminus Z'$, and by
continuity on $B'(0,\rho')$. Set $g_z(\xi):=G(s\xi)/s$ for any $s>0$ with $s|\xi|<\rho'$ (independent of $s$): 1-homogeneous, $L$-Lipschitz, $=G$ on $B'(0,\rho')$. For $y\in B(z,\rho')$,
$|y'-z'|<\rho'$ and $y\in V\iff y_d-z_d>g_z(y'-z')$. Points $(\xi,g_z(\xi))$, $|\xi|<\rho'$, are $X(\xi)-z\in\bigcup(P_i-z)$, and by homogeneity so is all of $\partial T_z$. ∎

**Lemma C.2 (the spine grows)** [proved]. Let $T$ be a polyhedral Lipschitz graph cone with hyperplanes $\mathcal A$, $z\in\partial T\setminus S(T)$,
$\rho:=\min\{1,\operatorname{dist}(z,\bigcup\{H\in\mathcal A:z\notin H\})\}$, $\rho_z:=\rho/(1+L)$. Then $T\cap B(z,\rho_z)=(z+T_z)\cap B(z,\rho_z)$, $T_z$ is a polyhedral Lipschitz graph cone
(hyperplanes $\{H\in\mathcal A:z\in H\}$), and $S(T_z)\supseteq S(T)+\R z$; in particular $\dim S(T_z)\ge\dim S(T)+1$.
*Proof.* Hyperplanes not containing $z$ miss $B(z,\rho)$, so Lemma C.1 applies ($H-z=H$ for linear $H\ni z$). By conicity at $z$: for $y\in\R^d$ and small $t>0$,
$z+ty\in T\iff y\in T_z$. For $\lambda\in\R$ and small $t$, $z+t(y+\lambda z)=(1+t\lambda)\big(z+\tfrac t{1+t\lambda}y\big)$ and $T$ is dilation invariant, so $y+\lambda z\in T_z\iff y\in T_z$. For
$v\in S(T)$, $z+t(y+v)=(z+ty)+tv$, so $y+v\in T_z\iff y\in T_z$. As $z\notin S(T)$, $S(T)+\R z\supsetneq S(T)$. ∎

**Cited [BH] (boundary Hölder decay).** There are $\beta\in(0,1]$, $C_1\ge1$ depending only on $d,L$ such that: if $V=\{y_d>g(y')\}$, $g$ $L$-Lipschitz, $z\in\partial V$,
$s>0$, $u\in C(\overline V\cap B(z,2s))$ harmonic in $V\cap B(z,2s)$, $u=0$ on $\partial V\cap B(z,2s)$, then $|u(y)|\le C_1(|y-z|/s)^\beta\sup_{V\cap B(z,2s)}|u|$ for $y\in V\cap B(z,s)$.
(Classical: compare $|u|$ with $\sup|u|$ times the harmonic measure of $\partial B(z,2s)$ in $B(z,2s)$ minus the closed exterior cone $z+\{y_d\le-L|y'|\}$, which is $\le\theta(d,L)<1$ on
$B(z,s)$ by scaling and the strong maximum principle; iterate. See Jerison–Kenig, Adv. Math. 46 (1982), Lemma 4.1, for NTA domains.)

**Lemma C.3 (compactness at unit scale)** [proved]. Let $T$ be a Lipschitz graph cone, $M\ge0$, $a\in(0,2]$. Let $\mathcal H_T(M)$ be the set of $h\in C(\overline T\cap B(0,8))$
harmonic in $T\cap B(0,8)$, $h=0$ on $\partial T\cap B(0,8)$, $h\not\equiv0$, with $N_h(0,t)\le M$ for all $t\in(0,3]$. Then
$\Psi_T(M,a):=\sup\{N_h(p,\rho):h\in\mathcal H_T(M),\ p\in\partial T\cap\overline B(0,1),\ a\le\rho\le2\}<\infty$.
*Proof.* If not, take $h_n\in\mathcal H_T(M)$, $p_n$, $\rho_n$ with $N_{h_n}(p_n,\rho_n)\to\infty$; normalize $H_{h_n}(0,6)=1$ ($N$ is scale invariant in $h$).
(1) By Fact 1.4 with radius $1/2$: $|h_n|\le A:=(2^d/|B(0,1)|)^{1/2}$ on $T\cap B(0,5.5)$.
(2) $H_{h_n}(0,3/4)=e^{-N_{h_n}(0,3/4)-N_{h_n}(0,3/2)-N_{h_n}(0,3)}\ge e^{-3M}$.
(3) Equicontinuity on $K:=\overline T\cap\overline B(0,5)$. For $y\in T\cap B(0,5)$ let $\delta(y)=\operatorname{dist}(y,\partial T)$. If $\delta(y)<1/16$, take $z\in\partial T$, $|y-z|=\delta(y)$ ($|z|<5.07$,
$B(z,1/4)\subset B(0,5.5)$); [BH] with $s=1/8$ gives $\sup_{B(y,\delta(y)/2)}|h_n|\le C_1(12\delta(y))^\beta A$, and the interior gradient estimate $|\nabla h_n(y)|\le\frac{2d}{\delta(y)}\sup_{B(y,\delta(y)/2)}|h_n|$
gives $|\nabla h_n(y)|\le C_2\delta(y)^{\beta-1}$; if $\delta(y)\ge1/16$, $|\nabla h_n(y)|\le C_2$. For $y_1,y_2\in T\cap B(0,5)$, $\epsilon:=|y_1-y_2|$: if $\delta(y_1)>2\epsilon$, the segment $[y_1,y_2]$ lies in
$T\cap B(0,5)$ at distance $\ge\delta(y_1)/2>\epsilon$ from $\partial T$, so $|h_n(y_1)-h_n(y_2)|\le C_2\max(\epsilon,\epsilon^\beta)\le10C_2\epsilon^\beta$; otherwise $\delta(y_1),\delta(y_2)\le2\epsilon$ (after
swapping), and $|h_n(y_i)|\le C_3\epsilon^\beta$ by [BH] (or by $|h_n|\le A\le A(32\epsilon)^\beta$ if $2\epsilon\ge1/16$). So $(h_n)$ is uniformly bounded and equi-Hölder on $K$ ($h_n=0$ on $\partial T\cap K$).
(4) By Arzelà–Ascoli a subsequence converges uniformly on $K$ to $h_\infty\in C(K)$, harmonic in $T\cap B(0,5)$, $h_\infty=0$ on $\partial T\cap K$, and $H_{h_\infty}(0,3/4)\ge e^{-3M}>0$ by (2).
Since $T\cap B(0,5)$ is connected, $h_\infty$ vanishes on no nonempty open subset of it.
(5) Passing to a further subsequence, $p_n\to p_\infty\in\partial T\cap\overline B(0,1)$, $\rho_n\to\rho_\infty\in[a,2]$. For $j=1,2$, $B(p_n,j\rho_n)\subset B(0,5)$ and
$|H_{h_n}(p_n,j\rho_n)-H_{h_\infty}(p_\infty,j\rho_\infty)|\le A^2|B(p_n,j\rho_n)\triangle B(p_\infty,j\rho_\infty)|+\int_{T\cap B(0,5)}|h_n^2-h_\infty^2|\to0$, and $H_{h_\infty}(p_\infty,\rho_\infty)>0$ by (4).
So $N_{h_n}(p_n,\rho_n)\to N_{h_\infty}(p_\infty,\rho_\infty)<\infty$, a contradiction. ∎

**Proposition C.4** [proved]. For every polyhedral Lipschitz graph cone $T$ and $M\ge0$ there is $\Phi_T(M)<\infty$ such that: if $h\in C(\overline T\cap B(0,32))$ is
harmonic in $T\cap B(0,32)$, $h=0$ on $\partial T\cap B(0,32)$, $h\not\equiv0$ and $N_h(0,8)\le M$, then $N_h(q,r)\le\Phi_T(M)$ for all $q\in\partial T\cap\overline B(0,1)$, $0<r\le1/4$.
*Proof.* Induction on $k:=d-\dim S(T)\in\{1,\dots,d\}$; assume the claim for all polyhedral Lipschitz graph cones with smaller $k$.
*Preliminary bounds.* Theorem B ($R=32$): $N_h(0,t)\le N_h(0,8)\le M$ for $t\le8$. For $v\in S(T)\cap\overline B(0,1)$, Corollary B.1 ($R-|v|\ge31$) and $B(v,8)\subset B(0,12)$,
$B(v,4)\supset B(0,3)$ give, for $t\le4$: $N_h(v,t)\le N_h(v,4)\le\log\frac{H_h(0,12)}{H_h(0,3)}=N_h(0,3)+N_h(0,6)\le2M$. $\quad(*)$
*Case A:* $q\in S(T)$: $N_h(q,r)\le2M$ by $(*)$. If $k=1$, $T$ is $S(T)$-invariant with $S(T)$ a hyperplane, so $T$ is a half-space ($T\ne\R^d\setminus S(T)$ because $\R^d\setminus T$ has
interior) and $\partial T=S(T)$: only Case A occurs. This is the base case.
*Case B:* $q\notin S(T)$ ($k\ge2$). Let $v$ be the orthogonal projection of $q$ on $S(T)$, $s:=|q-v|\in(0,1]$, $|v|\le1$.
(B1) $2s\le r\le1/4$: Lemma 1.3 ($x_2=v$) and $(*)$ give $N_h(q,r)\le6M$.
(B2) $r<2s$. $\Lambda:=\partial T\cap S(T)^\perp\cap S^{d-1}$ is compact and disjoint from $S(T)$. For $z\in\Lambda$ let $\rho_z\le1$, $T_z$ be as in Lemma C.2; fix (depending on $T$ only) a
finite cover $\Lambda\subset\bigcup_{j\le J}B(z_j,\rho_{z_j}/64)$ and $\rho_*:=\min_j\rho_{z_j}/1024$. Then $\hat q:=(q-v)/s\in\Lambda$ ($T$ is invariant under translation by $v$ and under dilations);
pick $j$ with $|\hat q-z_j|<\rho_{z_j}/64$. The function $h_{v,s}(y):=h(v+sy)$ is defined on $T\cap B(0,31)$ and $N_{h_{v,s}}(y,t)=N_h(v+sy,st)$; by $(*)$, $N_{h_{v,s}}(0,t)\le2M$ for $t\le3$,
so $h_{v,s}|_{T\cap B(0,8)}\in\mathcal H_T(2M)$.
(B2a) $s\rho_{z_j}/128\le r<2s$: $N_h(q,r)=N_{h_{v,s}}(\hat q,r/s)\le\Psi_T(2M,\rho_*)$ (Lemma C.3: $|\hat q|=1$, $r/s\in[\rho_*,2]$).
(B2b) $r<s\rho_{z_j}/128$: let $\lambda:=s\rho_{z_j}/32$, $p_j:=v+sz_j$. By translation and dilation invariance, $T\cap B(p_j,32\lambda)=(p_j+T_{z_j})\cap B(p_j,32\lambda)$, and
$B(p_j,32\lambda)\subset B(0,3)$. So $g(y):=h(p_j+\lambda y)$ on $T_{z_j}\cap B(0,32)$ satisfies the hypotheses of the claim for $T_{z_j}$, with
$N_g(0,8)=N_h(p_j,8\lambda)=N_{h_{v,s}}(z_j,\rho_{z_j}/4)\le\Psi_T(2M,\rho_*)$ (Lemma C.3, $\rho_{z_j}/4\in[\rho_*,1/4]$). Also $y_q:=(q-p_j)/\lambda\in\partial T_{z_j}$, $|y_q|=s|\hat q-z_j|/\lambda<1/2$,
and $r/\lambda<1/4$. By Lemma C.2 and the induction hypothesis, $N_h(q,r)=N_g(y_q,r/\lambda)\le\Phi_{T_{z_j}}(\Psi_T(2M,\rho_*))$.
Hence $\Phi_T(M):=\max\{6M,\ \Psi_T(2M,\rho_*),\ \max_{j\le J}\Phi_{T_{z_j}}(\Psi_T(2M,\rho_*))\}$ works. ∎

**Theorem C.** Let (H$_L$) hold (any $d\ge2$, any $L<\infty$) and suppose $\partial\Omega\cap B\subset P_1\cup\dots\cup P_m$ for some affine hyperplanes $P_i$. Then $S(h)<\infty$.
*Proof.* Fix $p\in K_0=\partial\Omega\cap\overline B(0,R/4)$ and $\rho:=\min\{R/2,\operatorname{dist}(p,\bigcup\{P_i:p\notin P_i\})\}>0$; then $\partial\Omega\cap B(p,\rho)\subset\bigcup\{P_i:p\in P_i\}$.
Let $g$ be an $L$-Lipschitz extension of $f$ to $\R^{d-1}$ (McShane) and $V=\{y_d>g(y')\}$; $V\cap B=\Omega\cap B$, so $\partial V\cap B(p,\rho)=\partial\Omega\cap B(p,\rho)$. Lemma C.1:
$\Omega\cap B(p,\rho')=(p+T_p)\cap B(p,\rho')$, $\rho'=\rho/(1+L)$, $T_p$ a polyhedral $L$-Lipschitz graph cone. With $\lambda:=\rho'/32$, $g_p(y):=h(p+\lambda y)$ on $T_p\cap B(0,32)$
satisfies the hypotheses of Proposition C.4 with $M_p:=N_h(p,\rho'/4)<\infty$. Hence $N_h(x_0,r)\le\Phi_{T_p}(M_p)$ for $x_0\in\partial\Omega\cap\overline B(p,\lambda)$, $r\le\lambda/4$.
Lemma 1.2 ($\delta_p=\lambda$, $r_p=\lambda/4$) gives $S(h)<\infty$. ∎

*Remarks.* (1) $\Phi_T$ is not explicit (compactness); (Q-quant) with constants depending only on $(d,L,m)$ is not claimed. (2) The proof uses only:
every cone in the class is a Lipschitz graph cone, exactly conical near each boundary point, with tangent cones in the class and a strictly larger
spine (Lemma C.2). Any such class works; cones over curved spherical domains are not such a class (no exact conicity at lateral points); they
are handled in §6 by the perturbative step of §5. (3) Novelty: for $d\ge3$, non-convex polyhedral domains with large
Lipschitz constant, we found no statement in the sources at hand; literature check needed.

## 5. Theorem D: LMNN Lemma 4 at one scale, with an explicit constant (any $d$)

For a domain $D$, $p\in\partial D$, $\rho>0$ let $\tau_D(p,\rho):=\inf\{\tau\in(0,1):\partial D\cap B(p,17\rho)\in Lip(\tau)\}$ ($\inf\varnothing:=1$), with $Lip(\tau)$ as in NOTE (Lip)
for the ball $B(p,17\rho)$. Restricting $f$ and the ball shows that $\tau_D(p,\cdot)$ is nondecreasing.

**Lemma D.1** [proved, audit pending; LMNN's proof of Lemma 4 with the constant tracked]. Let $D$ be a domain, $u\in C(\overline D)$ harmonic in $D$, $u\not\equiv0$,
$p\in\partial D$, $\rho>0$, $u=0$ on $\partial D\cap B(p,17\rho)$, and $\tau_D(p,\rho)<1/64$. Then $N_u(p,\rho)\le\big(1+84\,\tau_D(p,\rho)\big)\,N_u(p,2\rho)$.

*Cited [KN]* (LMNN Lemma 2, TeX l. 237–243; Kukavica–Nyström, Proc. AMS 126 (1998)). Let $D'$ be a domain, $B_1$ a ball centred on $\partial D'$ with $\partial D'\cap B_1$ of
class $C^3$, $u'\in C(\overline{D'})$ harmonic in $D'$, $u'\not\equiv0$, $u'=0$ on $\partial D'\cap B_1$, and $x\in D'$ with $B(x,R_1)\subset B_1$ and $D'\cap B(x,R_1)$ star-shaped
with respect to $x$. Then $\log\frac{H_{u'}(x,r_2)}{H_{u'}(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_{u'}(x,r_3)}{H_{u'}(x,r_2)}$ for $0<r_1<r_2<r_3<R_1$.

*Proof of D.1.* Fix $\tau\in(\tau_D(p,\rho),1/64]$ with $\partial D\cap B(p,17\rho)\in Lip(\tau)$; coordinates with $p=0$ and $D\cap B(0,17\rho)=\{y\in B(0,17\rho):y_d>f(y')\}$, $f(0)=0$,
$\mathrm{Lip}f\le\tau$. Put $u_*:=16\tau\le1/4$ and $\kappa:=\log\frac{2+u_*}{1-u_*}\big/\log\frac{4-u_*}{2+u_*}$.
(i) *Star-shapedness.* Let $\varrho>0$, $g$ be $\tau$-Lipschitz on $B^{d-1}(0,\varrho)$, $E:=\{y\in B(0,\varrho):y_d>g(y')\}$, $x_1=(a',g(a')+\gamma)$ with $\gamma\ge16\tau\rho$ and
$B(x_1,8\rho)\subset B(0,\varrho)$. Then $E\cap B(x_1,8\rho)$ is star-shaped w.r.t. $x_1$. Indeed, for $y\in E\cap B(x_1,8\rho)$, $z_t:=x_1+t(y-x_1)\in B(x_1,8\rho)$, and
$k(t):=g(a'+t(y'-a'))-(1-t)g(a')-tg(y')$ vanishes at $t=0,1$ and is $2\tau|y'-a'|$-Lipschitz, so $k(t)\le2\tau|y'-a'|(1-t)$ and
$(z_t)_d-g(z_t')=(1-t)\gamma+t(y_d-g(y'))-k(t)\ge(1-t)(\gamma-2\tau|y'-a'|)+t(y_d-g(y'))>0$ on $[0,1]$, because $|y'-a'|\le|y-x_1|<8\rho$.
(ii) *Three radii.* If $D',B_1,u'$ are as in [KN], $x_0'\in D'$, $x_1:=x_0'+u_*\rho e_d\in D'$, $B(x_1,8\rho)\subset B_1$ and $D'\cap B(x_1,8\rho)$ is star-shaped w.r.t. $x_1$, then
[KN] with $R_1=8\rho$, $r_1=(1-u_*)\rho<r_2=(2+u_*)\rho<r_3=(4-u_*)\rho<8\rho$, and $B(x_1,r_1)\subset B(x_0',\rho)$, $B(x_0',2\rho)\subset B(x_1,r_2)$, $B(x_1,r_3)\subset B(x_0',4\rho)$, give
$N_{u'}(x_0',\rho)\le\log\frac{H_{u'}(x_1,r_2)}{H_{u'}(x_1,r_1)}\le\kappa\log\frac{H_{u'}(x_1,r_3)}{H_{u'}(x_1,r_2)}\le\kappa N_{u'}(x_0',2\rho)$.
(iii) *Approximation* (LMNN, TeX l. 270–292, with $R=17\rho$). For $\varepsilon\in(0,\rho/8)$ let $x_0':=\varepsilon e_d\in D$. Let $f_n:=f*\varphi_{17\rho/n}+17\tau\rho/n$ on $B^{d-1}(0,(1-\frac1n)17\rho)$
($C^\infty$, $\mathrm{Lip}f_n\le\tau$, $f<f_n<f+34\tau\rho/n$), $D_n:=\{y\in B(0,(1-\frac1n)17\rho):y_d>f_n(y')\}\subset D$, $\Gamma_n$ its graph part, and $u_n$ the harmonic function in $D_n$
with LMNN's truncated boundary values. As shown there: $u_n\in C(\overline{D_n})$, $u_n=0$ on $\Gamma_n$, $|u-u_n|\le\delta_n\to0$ in $D_n$, and $N_{u_n}(x_0',t)\to N_u(x_0',t)$ for
$t=\rho,2\rho$. ($D_n$ is connected: by the computation in (i), it is star-shaped w.r.t. $(0,\frac12(1-\frac1n)17\rho)$.) For large $n$, (ii) applies with $D'=D_n$, $u'=u_n$,
$B_1=B(z_n,16\rho)$, $z_n:=(0,f_n(0))\in\Gamma_n$: $B_1\subset B(0,(1-\frac1n)17\rho)$, so $\partial D_n\cap B_1=\Gamma_n\cap B_1$ is $C^3$; $B(x_1,8\rho)\subset B(0,8\rho+\varepsilon+u_*\rho)\subset B_1$;
and $\gamma=\varepsilon+u_*\rho-f_n(0)\ge u_*\rho$ as soon as $34\tau\rho/n\le\varepsilon$, so (i) with $g=f_n$ gives the star-shapedness. Hence $N_{u_n}(x_0',\rho)\le\kappa N_{u_n}(x_0',2\rho)$; let
$n\to\infty$, then $\varepsilon\to0$ (Lemma 1.1).
(iv) *The constant.* For $u_*\le1/4$: $\log\frac{2+u_*}{1-u_*}=\log2+\log(1+\frac{u_*}2)-\log(1-u_*)\le\log2+\frac{u_*}2+\frac{u_*}{1-u_*}\le\log2+\frac{11}6u_*$, and
$\log\frac{4-u_*}{2+u_*}=\log2+\log(1-\frac{u_*}4)-\log(1+\frac{u_*}2)\ge\log2-\frac{16}{15}\cdot\frac{u_*}4-\frac{u_*}2=\log2-\frac{23}{30}u_*\ge\frac12$. So $\kappa-1\le2(\frac{11}6+\frac{23}{30})u_*=5.2\,u_*=83.2\,\tau$.
(Numerically $\max_{0<\tau\le1/64}(\kappa-1)/\tau\approx73.7$ [numerical].) Let $\tau\downarrow\tau_D(p,\rho)$. ∎

**Corollary D.2 (iteration)** [proved, audit pending]. Let $D,u,p$ be as in D.1, with $u=0$ on $\partial D\cap B(p,17\rho_0)$ and $\tau_D(p,\rho_0)<1/64$. For $0<r\le\rho_0/2$ let $k\ge1$ with
$2^kr\in(\rho_0/2,\rho_0]$. Then
$$N_u(p,r)\le\exp\Big(84\sum_{j=0}^{k-1}\tau_D(p,2^jr)\Big)N_u(p,2^kr)\le\exp\Big(122\int_r^{\rho_0}\tau_D(p,t)\,\frac{dt}t\Big)N_u(p,2^kr).$$
*Proof.* Lemma D.1 at $\rho=2^jr\le\rho_0/2$ ($\tau_D(p,2^jr)\le\tau_D(p,\rho_0)$), $1+x\le e^x$, and $\tau_D(p,2^jr)\log2\le\int_{2^jr}^{2^{j+1}r}\tau_D(p,t)\frac{dt}t$; $84/\log2<122$. ∎

**Corollary D.3 (uniformly Dini-flat boundaries)** [proved, audit pending]. Assume (H$_L$), $\rho_0\in(0,R/100]$, and $\bar\tau:(0,\rho_0]\to[0,1/64)$ with $\tau_\Omega(x_0,t)\le\bar\tau(t)$ for
all $x_0\in\partial\Omega\cap\frac14B$, $t\le\rho_0$, and $I:=\int_0^{\rho_0}\bar\tau(t)dt/t<\infty$. Then $S(h)\le e^{122I}A$, $A:=\sup\{N_h(x_0,t):x_0\in K_0,\ \rho_0/2\le t\le R/16\}<\infty$.
*Proof.* $B(x_0,17\rho_0)\subset B$, so $h=0$ on $\partial\Omega\cap B(x_0,17\rho_0)$. For $r\le\rho_0/2$ use D.2 ($2^kr\in(\rho_0/2,\rho_0]$); for $r>\rho_0/2$ use the definition of $A$ (finite by Lemma 1.1). ∎

**Corollary D.4 (moduli of continuity)** [proved, audit pending]. Same hypotheses without $I<\infty$: $N_h(x_0,r)\le A\exp\big(122\int_r^{\rho_0}\bar\tau(t)\,dt/t\big)$ for
$x_0\in\partial\Omega\cap\frac14B$, $0<r\le\rho_0/2$. Hence: $\bar\tau\equiv\tau_0$ gives $A(\rho_0/r)^{122\tau_0}$ (LMNN's $r^{-a}$, with $a=122\tau_0$ explicit);
$\bar\tau(t)=c/\log(e\rho_0/t)$ gives $A\,(\log(e\rho_0/r))^{122c}$; $\bar\tau(t)=c(\log(e\rho_0/t))^{-\gamma}$, $0<\gamma<1$, gives $A\exp\big(\frac{122c}{1-\gamma}(\log(e\rho_0/r))^{1-\gamma}\big)$.
(The qualitative $r^{-o(1)}$ for $C^1$ boundaries already follows from LMNN Lemma 4 applied at small scales; D.4 gives the explicit dependence on the modulus.)

**Lemma G (flatness from a modulus of continuity)** [sketch, standard]. If $\partial\Omega\cap B$ is the graph of $f\in C^1$, $|\nabla f|\le L$, $|\nabla f(y')-\nabla f(z')|\le\omega(|y'-z'|)$ with
$\omega$ nondecreasing, $\omega(0+)=0$, then there are $C=C(d,L)$ and $t_1=t_1(d,L,R,\omega)>0$ with $\tau_\Omega(x_0,t)\le C\omega(Ct)$ for $x_0\in\partial\Omega\cap\frac14B$, $t\le t_1$.
(Rotate so that the normal at $x_0$ is $e_d$; the quantitative implicit function theorem writes $\partial\Omega\cap B(x_0,17t)$ as a graph over the tangent plane with gradient
$\le C\omega(Ct)$ once $C\omega(Ct)\le1/C$.) With D.3: uniformly $C^{1,\rm Dini}$ graphs have $S(h)<\infty$ (the boundedness in LMNN's remark (Q), via Kukavica–Nyström),
here with the explicit factor $e^{122I}$; with D.4: explicit subpolynomial bounds for $C^1$ graphs.

## 6. Theorem E: conical points with Dini-flat lateral boundary (any $d$, any $L$)

**Definition (DF).** A Lipschitz graph cone $T$ is *Dini-flat off its spine* if there are $c_1\in(0,1/32]$ and a nondecreasing $\bar\omega:(0,c_1]\to[0,1/64)$ with
$I_T:=\int_0^{c_1}\bar\omega(u)\,du/u<\infty$ such that $\tau_T(p,\rho)\le\bar\omega(\rho/\operatorname{dist}(p,S(T)))$ for all $p\in\partial T\setminus S(T)$ and $0<\rho\le c_1\operatorname{dist}(p,S(T))$.
As $T$ is invariant under dilations and under translations by $S(T)$, and these preserve $Lip(\tau)$, $\tau_T(v+\lambda p,\lambda\rho)=\tau_T(p,\rho)$; so (DF) need only be
checked at $p\in\Lambda=\partial T\cap S(T)^\perp\cap S^{d-1}$. Examples [sketch: Lemma G and compactness of $\Lambda$]: $T=\{y_d>|y'|\psi(y'/|y'|)\}$ with $\psi\in C^{1,\rm Dini}(S^{d-2})$
(points of $\Lambda$ have $|p'|\ge(1+L^2)^{-1/2}$, and $\partial T$ is a $C^{1,\rm Dini}$ graph over $\{|y'-p'|<|p'|/2\}$); e.g. every circular cone $\{y_d>a|y'|\}$, $a\in\R$
(for $a<0$, the complement of a convex cone, with Lipschitz constant $|a|$); and products $T_0\times\R^m$ of such cones (same graph function, same $\tau$).

**Proposition E.1** [proved, audit pending]. Let $T$ be Dini-flat off its spine and $M\ge0$. If $h\in C(\overline T\cap B(0,32))$ is harmonic in $T\cap B(0,32)$, $h=0$ on
$\partial T\cap B(0,32)$, $h\not\equiv0$ and $N_h(0,8)\le M$, then $N_h(q,r)\le\Phi_T(M):=\max\{6M,\ e^{122I_T}\Psi_T(2M,c_1/4)\}$ for all $q\in\partial T\cap\overline B(0,1)$, $0<r\le1/4$.
*Proof.* $(*)$, Case A and (B1) are as in Proposition C.4 (they use only Theorem B, Corollary B.1 and Lemma 1.3, valid for every Lipschitz graph cone); no induction
is needed. In Case B let $v,s,\hat q,h_{v,s}$ be as there, so $h_{v,s}|_{T\cap B(0,8)}\in\mathcal H_T(2M)$ and $s=\operatorname{dist}(q,S(T))$.
(B2a) $c_1s/4\le r<2s$: $N_h(q,r)=N_{h_{v,s}}(\hat q,r/s)\le\Psi_T(2M,c_1/4)$ (Lemma C.3).
(B2b) $r<c_1s/4$: put $\rho_0:=c_1s/2$ and $D:=T\cap B(0,31)$ (a domain, $h\in C(\overline D)$). Since $B(q,17\rho_0)\subset B(0,2)$, for $\rho\le\rho_0$ we have
$D\cap B(q,17\rho)=T\cap B(q,17\rho)$, $\tau_D(q,\rho)=\tau_T(q,\rho)\le\bar\omega(\rho/s)\le\bar\omega(c_1/2)<1/64$, $h=0$ on $\partial D\cap B(q,17\rho_0)$, and doubling indices w.r.t. $D$ and $T$
agree. Corollary D.2 gives, with $2^kr\in(c_1s/4,c_1s/2]$,
$N_h(q,r)\le\exp\big(122\int_0^{\rho_0}\bar\omega(t/s)\,dt/t\big)N_h(q,2^kr)\le e^{122I_T}\Psi_T(2M,c_1/4)$ by (B2a). ∎

**Theorem E** [proved, audit pending]. Let (H$_L$) hold (any $d\ge2$, any $L$) with $\Omega\cap B=T\cap B$ for a Lipschitz graph cone $T$ with vertex $x=0$ that is
Dini-flat off its spine. Then $S(h)<\infty$.
*Proof.* Fix $p\in K_0$. (i) $p\in S(T)$: with $\lambda:=R/64$, $T-p=T$ and $B(p,32\lambda)\subset B$, so $g(y):=h(p+\lambda y)$ satisfies the hypotheses of Proposition E.1 with
$M_p:=N_h(p,R/8)$; hence $N_h(x_0,r)\le\Phi_T(M_p)$ for $x_0\in\partial\Omega\cap\overline B(p,\lambda)$, $r\le\lambda/4$.
(ii) $p\notin S(T)$: $s_p:=\operatorname{dist}(p,S(T))\in(0,R/4]$. For $x_0\in\partial\Omega\cap B(p,s_p/2)$, $\sigma:=\operatorname{dist}(x_0,S(T))\ge s_p/2$; put $\rho_0:=c_1s_p/4\le c_1\sigma/2$.
For $\rho\le\rho_0$: $B(x_0,17\rho)\subset B(0,\frac R4+\frac R8+\frac{17R}{512})\subset B$, hence $\tau_\Omega(x_0,\rho)=\tau_T(x_0,\rho)\le\bar\omega(\rho/\sigma)\le\bar\omega(2\rho/s_p)$ and $h=0$ on
$\partial\Omega\cap B(x_0,17\rho_0)$. Corollary D.2: for $r\le\rho_0/2$, $N_h(x_0,r)\le\exp\big(122\int_0^{\rho_0}\bar\omega(2t/s_p)\frac{dt}t\big)N_h(x_0,2^kr)\le e^{122I_T}A_p$, where
$A_p:=\sup\{N_h(y,t):y\in\partial\Omega\cap\overline B(0,3R/8),\ \rho_0/2\le t\le\rho_0\}<\infty$ (Lemma 1.1).
Lemma 1.2 with $\delta_p:=\min(\lambda,s_p/2)$, $r_p:=\min(\lambda/4,\rho_0/2)$ gives $S(h)<\infty$. ∎

**Proposition E.2 (log-spiral cones reduce to the vertex)** [proved, audit pending, modulo Lemma G]. Let $d=3$, $\psi\in C^2(\R/2\pi\Z)$, $\beta\in\R$,
$g(y'):=|y'|\psi(\theta-\beta\log|y'|)$ ($y'=|y'|e^{i\theta}$), $T:=\{y_3>g(y')\}$, and let (H$_L$) hold with $\Omega\cap B=T\cap B$. Then $S(h)<\infty$ iff $\limsup_{r\to0}N_h(0,r)<\infty$.
*Proof.* "Only if": $0\in\partial\Omega\cap\frac14B$. "If": $T$ is invariant under the similarities $\Lambda_s(y):=s\,R_{\beta\log s}\,y$, $s>0$, where $R_\alpha$ is the rotation by $\alpha$
about the $y_3$-axis (check: $|(\Lambda_sy)'|=s|y'|$, angle $\theta+\beta\log s$). $g$ is Lipschitz and $C^2$ off $0$. $T\cap B(0,5)$ is connected: join $y$ to $\Lambda_{s_0}y$ along $s\mapsto\Lambda_sy$, then go
vertically up by $c'$, then horizontally to $(0,c'+s_0y_3)$, then vertically, with $s_0$ small and $c'\in(5(L+1)s_0,4)$. By $\Lambda_s$-invariance, compactness of $\partial T\cap S^2$
and Lemma G, $\tau_T(p,\rho)\le C\rho/|p|$ for $p\in\partial T\setminus\{0\}$, $\rho\le c_1|p|$: (DF) with respect to the vertex. Now repeat Proposition E.1 and Theorem E with
$S(T)$ replaced by $\{0\}$, $(*)$ replaced by the hypothesis $\sup_{0<t\le R/8}N_h(0,t)<\infty$ (finite by assumption and Lemma 1.1), (B1) via Lemma 1.3 with $x_2=0$,
and $h_{v,s}$ replaced by $h\circ\Lambda_s$ with $\hat q:=\Lambda_s^{-1}q$, $s=|q|$; $N_{h\circ\Lambda_s}(y,t)=N_h(\Lambda_sy,st)$. The proof of Lemma C.3 uses only Fact 1.4, [BH] for
Lipschitz graphs and the connectedness of $T\cap B(0,5)$, so it applies to this $T$. ∎
So for log-spiral cones (which are not cones, not $C^1$ at $0$, not convex in general, and have no point of star-shapedness at all scales when $L$ is
large) the question is exactly the behaviour of $N_h(0,\cdot)$ at the vertex: see §7.

## 7. The remaining gap; constraints on counterexamples; heuristics

Not proved here: (Q$_L$) for general Lipschitz graphs in $d\ge3$, and also the weaker (Q$_{C^1}$) and (Q$_\tau$). §§2–6 control $N_h(x_0,\cdot)$ only through
(a) exact structure (conformal invariance for $d=2$, dilation invariance at cone vertices, spiral similarity in E.2), or (b) flatness errors that are summable
over dyadic scales (D.2). A general Lipschitz point can see different, non-convergent cone-like shapes at infinitely many scales, with errors that are not summable.

**(ML1) Conical almost-monotonicity** [open; the smallest missing lemma]. Let $\mathcal T$ be a compact family of Lipschitz graph cones (locally uniform
convergence of the graphs). There are $\beta_0,C>0$ such that: if $x_0\in\partial\Omega$, $T\in\mathcal T$, $\Theta$ is bi-Lipschitz with $\Theta(0)=x_0$, $\mathrm{Lip}(\Theta-\mathrm{id})\le\beta\le\beta_0$,
$\Omega\cap B(x_0,17\rho)=\Theta(T)\cap B(x_0,17\rho)$ and $h$ is as in (H$_L$) there, then $N_h(x_0,\rho)\le(1+C\beta)N_h(x_0,2\rho)$.
- For $T$ a half-space, ML1 is Lemma D.1 up to constants: if $\mathrm{Lip}(\Theta-\mathrm{id})\le\beta<1$, then $\Theta$ is onto, and $\Theta(\{y_d>0\})$ is the epigraph of a
  $\beta/(1-\beta)$-Lipschitz function. For $\beta=0$ (translates of $T$) it is Theorem B.
- Consequences if true [heuristic, not checked]: by the iteration of D.2, $N_h(x_0,\cdot)$ stays bounded at any point where $\Omega\cap B(x_0,17\cdot2^{-j})$ is a
  $\beta_j$-perturbation of some $T_j\in\mathcal T$ with $\sum_j\beta_j<\infty$. Note that the hypothesis constrains all scales below $17\cdot2^{-j}$ at once; e.g.
  for a cone twisting at rate $\epsilon(t)$ in $\log t$, $\beta_j\approx\int_0^{2^{-j}}\epsilon(t)dt/t$. Combined with the compactness step of Propositions C.4/E.1 at
  intermediate scales, this would extend Theorems C and E to perturbed polyhedral domains and to cones with non-flat lateral strata.
- Why it is not routine [heuristic]: Rellich/Kukavica–Nyström need $\Omega\cap B(x_1,\cdot)$ star-shaped about some $x_1=x_0+O(\beta\rho)$. For $T$ not a half-space
  the radial field is tangent to $\partial T$, so star-shapedness is destroyed at first order by the perturbation $\Theta$. Theorem B is spectral, not Rellich-type, and
  a perturbative spectral version is what is missing.

**(ML2) Self-similar vertices** [open]. For $T$ invariant under a one-parameter group of similarities (the log-spiral cones of E.2) or under one similarity of
ratio $\ne1$ (log-periodic cones): $\limsup_{r\to0}N_h(0,r)<\infty$ for every admissible $h$. By E.2, for log-spiral cones ML2 is equivalent to (Q$_L$) for these domains.

**Evidence and heuristics.**
1. [proved, elementary] Bounded doubling forces finite vanishing order: if $N_h(x_0,t)\le S$ for $t\le r_0/2$, then $H_h(x_0,2^{-k}r_0)\ge e^{-kS}H_h(x_0,r_0)$. Hence a
   Lipschitz domain with a Dirichlet-harmonic $h\not\equiv0$ whose $H_h(x_0,r)$ decays faster than every power of $r$ at some $x_0\in\partial\Omega$ is a counterexample to (Q$_L$).
2. [heuristic] For log-spiral cones, put $t=\log|y|$ and rotate the frame by $R_{-\beta t}$. The problem becomes the $t$-translation-invariant Dirichlet problem for
   $(\partial_t-\beta J)^2v+(\partial_t-\beta J)v+\Delta_{S^2}v=0$ on $\R\times\tilde\Sigma$ ($\tilde\Sigma\subset S^2$ fixed, $J=\partial_\varphi$ skew-symmetric on $H^1_0(\tilde\Sigma)$), with the
   non-self-adjoint pencil $(\mu-\beta J)^2+(\mu-\beta J)+\Delta_{S^2}$. An asymptotic expansion of Kondrat'ev type (Trudy Moskov. Mat. Obshch. 16 (1967)) would give
   $h\approx\mathrm{Re}\,r^{\mu_0}(\log r)^q\Phi$ near $0$, and hence bounded $N_h(0,\cdot)$, unless $h$ decays faster than every power. So a self-similar counterexample should
   be essentially a failure of strong unique continuation at the vertex. Whether the expansion theorem applies to this pencil has not been checked.
   [computation, formal; assumes enough regularity to differentiate under the integral] Why monotonicity is not automatic there. Write $v=e^{-t/2}u$,
   $W:=\partial_t-\beta J$, $B:=-\Delta_{S^2}+\frac14$ (Dirichlet on $\tilde\Sigma$). Then $W^2u=Bu$ and $H_h(0,e^t)=\int_{-\infty}^te^{2s}F(s)\,ds$ with $F:=\|u\|^2_{L^2(\tilde\Sigma)}$. One has
   $F'=2\langle u,Wu\rangle$ and $F''=2\|Wu\|^2+2\langle Bu,u\rangle$. The energy $E:=\frac12\|Wu\|^2+\beta\langle Wu,Ju\rangle-\frac12\langle Bu,u\rangle$ is constant in $t$, and $E=0$ when
   $u\to0$ at $t=-\infty$. Hence $FF''-F'^2=4(\|u\|^2\|Wu\|^2-\langle u,Wu\rangle^2)+4\beta\|u\|^2\langle Wu,Ju\rangle$. For $\beta=0$ this gives the log-convexity of $F$, hence that
   of $H_h(0,e^t)$ (Theorem B). For $\beta\ne0$ the gyroscopic term $4\beta\|u\|^2\langle Wu,Ju\rangle$ has no sign, and log-convexity no longer follows.
3. [heuristic] Slowly twisting $C^1$ cones (NOTE §4 item 6): if the cross-section changes slowly in $\log r$, the modes decouple to leading order and $N_h(0,r)$ tracks
   $(2\alpha_{k_0}(\log r)+d)\log2$ for the lowest mode present, which stays bounded. Pumping the frequency at a point needs non-adiabatic mode mixing at
   infinitely many scales.
4. Constraints on a counterexample (from §§2–6 and the literature in NOTE §3) [proved modulo the cited results]: $d\ge3$; $\Omega$ not convex; at the bad points
   $\partial\Omega$ is not uniformly Dini-flat (D.3); it is not exactly conical, not polyhedral (C), and not conical with Dini-flat sides (E); and if it is spirally
   self-similar at a bad point, $N_h$ must be unbounded at that vertex itself (E.2).
5. Main remaining gap: a mechanism that controls $N_h(x_0,\cdot)$ across infinitely many scales at which $\partial\Omega$ is neither Dini-flat nor self-similar about
   $x_0$. ML1 is the smallest such statement found. For large $L$, $d\ge3$, and unstructured domains we have nothing, not even polynomial growth (NOTE §4 item 5).

## 8. Claims ledger
| # | Claim | Tag | Where |
|---|---|---|---|
| 1.1–1.3 | continuity, localization, change of centre | [proved] | §1 |
| A | $d=2$, any $L$: $S(h)<\infty$ | [proved, audit pending] | §2 |
| B | exact cones over open $\Sigma$, $\lambda_1(\Sigma)>0$: $\log H_h(0,e^t)$ convex, $N_h(0,\cdot)$ nondecreasing | [proved, audit pending] | §3 |
| C | polyhedral Lipschitz graphs, any $d$, $L$: $S(h)<\infty$ | [proved, audit pending] | §4 |
| D.1 | $N_h(p,\rho)\le(1+84\tau_\Omega(p,\rho))N_h(p,2\rho)$ if $\tau_\Omega(p,\rho)<1/64$ | [proved, audit pending] (uses the cited [KN] and LMNN's approximation) | §5 |
| D.2–D.4 | dyadic iteration; uniformly Dini-flat $\Rightarrow S(h)\le e^{122I}A$; explicit bounds from a modulus | [proved, audit pending] | §5 |
| G | flatness from a $C^1$ modulus | [sketch, standard] | §5 |
| E.1, E | cones Dini-flat off the spine (any $d$, $L$): $S(h)<\infty$ | [proved, audit pending] | §6 |
| E-ex | $\psi\in C^{1,\rm Dini}(S^{d-2})$ cones, circular cones and complements, products | [sketch] (via G) | §6 |
| E.2 | log-spiral cones: $S(h)<\infty\iff\limsup_{r\to0}N_h(0,r)<\infty$ | [proved, audit pending, modulo G] | §6 |
| ML1 | conical almost-monotonicity | [open] | §7 |
| ML2 | bounded vertex doubling for self-similar cones | [open] | §7 |
| H1–H2 | Kondrat'ev-type expansion for spiral cones; adiabatic twisting | [heuristic] | §7 |
| H3 | spiral vertices: $FF''-F'^2=4(\ldots)\ge0$ part $+\,4\beta\|u\|^2\langle Wu,Ju\rangle$ (gyroscopic defect); log-convexity route fails for $\beta\ne0$ | [computation, formal]; route [failed] | §7 |
| Q | (Q$_L$), (Q$_{C^1}$), (Q$_\tau$) for general domains, $d\ge3$ | [open] | — |
| CE | counterexample | [open]; none found | — |
