# Blind reconstruction B (second pass, **level 1**) — boundary-doubling-lipschitz (N099)

Date: 2026-12-08. Role: blind reconstructor (ROLES.md). Level: **1** (only the hypotheses and claimed conclusions of H1–H3 were given).

**Read:** `targets/ROLES.md`; the final paper `paper/boundary-doubling-cones/main.tex` (definitions, Lemmas 2.1–2.6, Prop. 3.2,
Lemma 4.1 (star-shapedness), Lemma 4.2 (Kukavica–Nyström), Prop. 4.3 and its proof, Cor. 4.4, Section 5, Section 6, Problem 2
including its closing remark); the first-pass files `constructor_A.md`, `audit_hostile.md` (grep only), `blind_reconstruction.md`
(only its §4.2, a written-out proof of the Kukavica–Nyström log-convexity).
**Not read:** `constructor_B.md`, `audit_hostile_B.md`, `code_B/`, `NOTE.md`, `AUDIT.md`, `paper/.../AUDIT_paper_1.md`.
Scratch code: `code_blind_B/` (`constants.py`, `euler_defect.py`, outputs `*_out.txt`). Numerics are evidence only; no proof uses them.

## 0. Verdicts (level 1)

| Statement | Verdict | Constants / scope |
|---|---|---|
| H1 (conical almost monotonicity, Problem 2) | **VALID** | $\beta_0(L)=\dfrac1{100\sqrt{1+L^2}}$, $C(L)=41\sqrt{1+L^2}$; independent of $d$ (and of $\rho$, $u$, $D$). |
| H2 (pointwise iteration) | **VALID** | $\sup_{r\le 2^{-j_0}}N_h(p,r)\le 2\,e^{C(L)\sum_{j\ge j_0}\beta_j}\,N_h(p,2^{1-j_0})$. |
| H3 (uniform version) | **VALID** for the classes stated in §4 | (a) domains that near every boundary point are $C^{1,\rm Dini}$-diffeomorphic images of polyhedral Lipschitz graph cones (contains $\{y_d>g+\psi\}$, $g$ piecewise linear homogeneous, $\psi\in C^{1,\rm Dini}$); (b) exact Lipschitz graph cones whose link is "curved polyhedral" off the spine (contains cones in $\mathbb R^3$ over curvilinear polygons with $C^{1,\rm Dini}$ sides); any $d\ge2$, any $L$. Bounds qualitative (compactness). |

Key idea for H1 (the route indicated at the end of Problem 2 of the paper, here written out with constants): if
$\mathrm{Lip}(\Theta-\mathrm{id})\le\beta$ and $\beta\sqrt{1+L^2}<1$, then $\Theta(T)=\{x_d>F(x')\}$ and the **Euler defect**
$F(x')-x'\cdot\nabla F(x')$ (which vanishes identically for a homogeneous $g$) is at most $c_*\beta|x|$ at a.e. graph point
$x=(x',F(x'))$, $c_*\le 2.051\sqrt{1+L^2}$. This makes $\Theta(T)\cap B(a\rho e_d,\sigma')$ star-shaped about $a\rho e_d$ with
$a=5c_*\beta$, and the Kukavica–Nyström convexity then gives $N_u(0,\rho)\le\kappa(a)N_u(0,2\rho)$ exactly as in Prop. 4.3.

---

## 1. Notation and the tools used (all from the paper or the published literature)

$H_u(y,r)=\int_{B(y,r)\cap D}u^2$, $N_u(y,r)=\log\frac{H_u(y,2r)}{H_u(y,r)}$ ("computed in $D$"); $y=(y',y_d)$; $e_d$ the last unit vector.
A *Lipschitz graph cone* is $T=\{y_d>g(y')\}$ in some orthonormal frame, $g$ Lipschitz and positively 1-homogeneous; $L=\mathrm{Lip}(g)$.
For a Lipschitz $F$ on $\mathbb R^{d-1}$, $\nabla F$ is the a.e. gradient (= distributional gradient), $\mathrm{epi}(F)=\{x_d>F(x')\}$.

Cited and used:
- **(P2.1)** paper Lemma 2.1: for a domain $D$ and $v\in C(\overline D)$ harmonic, $v\not\equiv0$: $0<H_v<\infty$, $N_v$ continuous. (Same proof for
  $v$ continuous on $\overline D\cap U$ when $D\cap U$ is connected and $v\not\equiv0$ there.)
- **(P2.2)** localization Lemma 2.2; **(P2.3)** change of centre: $|y_1-y_2|\le s$, $r\ge2s$ $\Rightarrow$ $N(y_1,r)\le N(y_2,r/2)+N(y_2,r)+N(y_2,2r)$;
  **(P2.4)** subharmonic extension; **(P2.5)** Lipschitz graph cones (connectedness of $T\cap B(0,\rho)$, spine $V_T$, $Z_T$);
  **(P2.6)** compactness in a fixed cone; **(P3.2)** monotonicity at the vertex of an exact cone; **Cor. 3.3** (spine points).
- **(KN)** paper Lemma 4.2 (= LMNN Lemma 3, proved by Kukavica–Nyström): $U$ a domain, $B_1$ a ball centred on $\partial U$ with
  $\partial U\cap B_1$ $C^3$; $x\in U$ with $U\cap B(x,\sigma)$ star-shaped w.r.t. $x$ and $B(x,\sigma)\subset B_1$; $v\in C(\overline U)$ nonzero,
  harmonic in $U$, $v=0$ on $\partial U\cap B_1$. Then for $0<r_1<r_2<r_3<\sigma$:
  $\log\frac{H_v(x,r_2)}{H_v(x,r_1)}\le\frac{\log(r_2/r_1)}{\log(r_3/r_2)}\log\frac{H_v(x,r_3)}{H_v(x,r_2)}$.
  (Its proof — Almgren frequency + Rellich identity, the boundary term $\int(x\cdot\nu)(\partial_\nu v)^2\ge0$ by star-shapedness — needs
  **no smallness of the Lipschitz constant**; the first-pass file `blind_reconstruction.md` §4.2 writes it out.)
- **(κ)** from the proof of Prop. 4.3: $\kappa(a)=\log\frac{2+a}{1-a}\big/\log\frac{4-a}{2+a}$ is increasing and $\kappa(a)-1<3.99a$ for
  $0\le a\le 4/33$. (Numerically $\max(\kappa(a)-1)/a=3.7955$ on $(0,4/33]$, `constants_out.txt`.)
- **(Kir)** Kirszbraun's theorem: a Lipschitz map from a subset of $\mathbb R^d$ to $\mathbb R^d$ extends to $\mathbb R^d$ with the same constant.
- **(GT)** Perron/Dirichlet problem on bounded domains with the exterior sphere condition (Gilbarg–Trudinger Thm 2.14 and (2.34)).
- **(ID)** Invariance of domain, used in the form: if $\Theta:B(0,r)\to\mathbb R^d$ is continuous on $\overline{B(0,r)}$ with
  $|\Theta(x)-\Theta(y)|\ge(1-\beta)|x-y|$ and $\Theta(0)=0$, then $\Theta(B(0,r))$ is open and contains $B(0,(1-\beta)r)$
  ($\partial\Theta(B(0,r))\subset\Theta(\partial B(0,r))$ misses the connected set $B(0,(1-\beta)r)\ni 0$).

---

## 2. H1 — conical almost monotonicity

### 2.1 The graph lemma and the Euler defect

**Lemma 1.** Let $g:\mathbb R^{d-1}\to\mathbb R$ be $L$-Lipschitz and positively 1-homogeneous, $T=\{y_d>g(y')\}$. Let
$\Theta=\mathrm{id}+\varphi:\mathbb R^d\to\mathbb R^d$ with $\varphi(0)=0$, $\mathrm{Lip}(\varphi)\le\beta$. Put $\gamma:=\beta\sqrt{1+L^2}$ and
$K:=(L+\gamma)/(1-\gamma)$, and assume $\gamma<1$ and $\beta(1+K)<1$. Then:
1. $\Theta$ is a bi-Lipschitz homeomorphism of $\mathbb R^d$, $|\Theta(x)|\ge(1-\beta)|x|$.
2. $\Theta(\partial T)$ is the graph of a $K$-Lipschitz $F:\mathbb R^{d-1}\to\mathbb R$ with $F(0)=0$.
3. $\Theta(T)=\mathrm{epi}(F)$.
4. (**Euler defect**) for a.e. $x'\in\mathbb R^{d-1}$, with $x=(x',F(x'))$:
$$|F(x')-x'\cdot\nabla F(x')|\le c_*\,\beta\,|x|,\qquad c_*=c_*(L,\beta):=\frac{2\sqrt{1+K^2}}{1-\beta}.$$

*Proof.* (1) $|\Theta(a)-\Theta(b)|\ge(1-\beta)|a-b|$; for $z\in\mathbb R^d$ the map $y\mapsto z-\varphi(y)$ is a $\beta$-contraction, so $\Theta$ is onto.

(2) $\partial T$ is parametrized by $y'\mapsto p(y'):=(y',g(y'))$, which is $\sqrt{1+L^2}$-Lipschitz. Put $(q(y'),e(y')):=\varphi(p(y'))$
($q\in\mathbb R^{d-1}$, $e\in\mathbb R$), $Q:=\mathrm{id}+q$, $G:=g+e$, so $\Theta(p(y'))=(Q(y'),G(y'))$. The map $(q,e)$ is $\gamma$-Lipschitz, so
$Q$ is a bi-Lipschitz homeomorphism of $\mathbb R^{d-1}$ ($\mathrm{Lip}(q)\le\gamma<1$; same contraction argument), $\mathrm{Lip}(Q^{-1})\le(1-\gamma)^{-1}$,
and $\mathrm{Lip}(G)\le L+\gamma$. Hence $\Theta(\partial T)=\{(x',F(x'))\}$ with $F:=G\circ Q^{-1}$, $\mathrm{Lip}(F)\le K$, and $F(0)=G(0)=0$
since $Q(0)=0$ ($\varphi(0)=0$, $g(0)=0$).

(3) $\mathbb R^d\setminus\partial T=T\sqcup T^-$, $T^-:=\{y_d<g(y')\}$, both nonempty, open, connected. $\Theta$ maps $\mathbb R^d\setminus\partial T$
homeomorphically onto $\mathbb R^d\setminus\mathrm{graph}F=E^+\sqcup E^-$ (open epigraph/subgraph, connected). A connected set lies in one of
$E^\pm$, and $\Theta(T)\cup\Theta(T^-)=E^+\cup E^-$, so $\{\Theta(T),\Theta(T^-)\}=\{E^+,E^-\}$. Now $-e_d\in T^-$ and
$\Theta(-e_d)_d\le-1+\beta<-K\beta\le F(\Theta(-e_d)')$ (as $|\Theta(-e_d)'|\le|\varphi(-e_d)|\le\beta$ and $\beta(1+K)<1$). So
$\Theta(T^-)=E^-$ and $\Theta(T)=E^+$.

(4) Let $N_1$ be the null set where one of $g,q,e$ is not differentiable, $N_F$ the null set where $F$ is not differentiable, and
$N:=N_1\cup Q^{-1}(N_F)\cup\{0\}$, null because $Q^{-1}$ is Lipschitz. Fix $y'\notin N$ and put $x':=Q(y')$, $p:=p(y')$, $x:=\Theta(p)=(x',F(x'))$.
Since $G=F\circ Q$, $F$ is differentiable at $x'$ and $Q$ at $y'$: $\nabla G(y')=DQ(y')^{\mathsf T}\nabla F(x')$. Since $\|DQ(y')-I\|\le\gamma<1$,
$DQ(y')$ is invertible with $\|DQ(y')^{-1}\|\le(1-\gamma)^{-1}$, and
$$x'\cdot\nabla F(x')=(DQ(y')^{-1}x')\cdot\nabla G(y').$$
*Values:* $(a',a_d):=\varphi(p)=(q(y'),e(y'))$, $|(a',a_d)|=|\varphi(p)-\varphi(0)|\le\beta|p|$.
*Radial derivatives:* by homogeneity $p(ty')=tp$ for $t>0$, so $t\mapsto\Theta(tp)=(Q(ty'),G(ty'))$; its derivative at $t=1$ exists and equals
$(DQ(y')y',\,y'\cdot\nabla G(y'))=p+(b',b_d)$, where $(b',b_d):=\frac d{dt}\varphi(tp)|_{t=1}$ exists and $|(b',b_d)|\le\beta|p|$ ($t\mapsto\varphi(tp)$ is
$\beta|p|$-Lipschitz). Thus $DQ(y')y'=y'+b'$ and, using Euler's identity $y'\cdot\nabla g(y')=g(y')$ (differentiate $g(ty')=tg(y')$ at $t=1$),
$y'\cdot\nabla G(y')=g(y')+b_d$.
Since $x'=y'+a'=DQ(y')y'-b'+a'$, we get $DQ(y')^{-1}x'=y'+DQ(y')^{-1}(a'-b')$, hence
$$F(x')-x'\cdot\nabla F(x')=G(y')-y'\cdot\nabla G(y')-DQ^{-1}(a'-b')\cdot\nabla G=a_d-b_d-DQ(y')^{-1}(a'-b')\cdot\nabla G(y').$$
As $\|DQ^{-1}\|\,|\nabla G|\le(L+\gamma)/(1-\gamma)=K$, Cauchy–Schwarz gives
$|F-x'\cdot\nabla F|\le(|a_d|+K|a'|)+(|b_d|+K|b'|)\le\sqrt{1+K^2}\,(|(a',a_d)|+|(b',b_d)|)\le2\sqrt{1+K^2}\,\beta|p|$, and $|x|\ge(1-\beta)|p|$ by (1).
The set of $x'$ covered is $Q(\mathbb R^{d-1}\setminus N)$, whose complement $Q(N)$ is null. ∎

*Numerical check (evidence):* `euler_defect.py` ($d=3$, random homogeneous $g$ with $L\in[0.3,17]$, random smooth $\varphi$ with
$\mathrm{Lip}\le\beta$): the identity $\nabla F=DQ^{-\mathsf T}\nabla G$ holds to $10^{-8}$, and $\max|F-x'\cdot\nabla F|/(\beta|x|)$ ranges from
$0.30$ to $6.8$, always below $c_*$ (which ranges from $2.1$ to $33$).

**Remark (sharpness of the order).** The defect can really be of order $L\beta|x|$: in $d=2$ with $g(y)=L|y|$ and a horizontal shift
$\varphi(x)=\beta\rho_0\sin(x_2/\rho_0)e_1$ the defect at $|x'|\approx\rho_0/L$ is $\approx\beta L\rho_0\approx\beta L|x|$. Hence a constant
growing linearly in $L$ is the natural output of this method. (Rotations and homogeneous maps $\Theta$ give zero defect.)

### 2.2 Star-shapedness from a small Euler defect

**Lemma 2.** Let $F:\mathbb R^{d-1}\to\mathbb R$ be $\Lambda$-Lipschitz with $F(0)=0$, and suppose $|F(x')-x'\cdot\nabla F(x')|\le c\,|(x',F(x'))|$ for a.e.
$x'$. Let $\phi_\epsilon$ be a standard mollifier on $\mathbb R^{d-1}$ (supported in $B^{d-1}(0,\epsilon)$) and $f_\epsilon:=F*\phi_\epsilon+\Lambda\epsilon$.
1. $f_\epsilon\in C^\infty$, $\mathrm{Lip}(f_\epsilon)\le\Lambda$, $F\le f_\epsilon\le F+2\Lambda\epsilon$, and for every $z'$
$$f_\epsilon(z')-z'\cdot\nabla f_\epsilon(z')\le c\big(|(z',f_\epsilon(z'))|+(1+3\Lambda)\epsilon\big)+2\Lambda\epsilon .$$
2. Let $b>0$, $x_1:=be_d$, $\sigma'>0$ with $c(\sigma'+b)<b$. Then for all $\epsilon<\epsilon_0(c,b,\sigma',\Lambda)$, $x_1\in\mathrm{epi}(f_\epsilon)$ and
$\mathrm{epi}(f_\epsilon)\cap B(x_1,\sigma')$ is star-shaped w.r.t. $x_1$; so is $\mathrm{epi}(F)\cap B(x_1,\sigma')$.

*Proof.* (1) The first three claims are standard ($|F*\phi_\epsilon-F|\le\Lambda\epsilon$). Since $\nabla(F*\phi_\epsilon)=(\nabla F)*\phi_\epsilon$,
$$f_\epsilon(z')-z'\cdot\nabla f_\epsilon(z')=\int\big[F(z'-w)-(z'-w)\cdot\nabla F(z'-w)\big]\phi_\epsilon(w)\,dw-\int w\cdot\nabla F(z'-w)\phi_\epsilon(w)\,dw+\Lambda\epsilon .$$
The first integral is at most $c\,\mathrm{ess\,sup}_{|w|<\epsilon}|(z'-w,F(z'-w))|\le c(|(z',f_\epsilon(z'))|+\epsilon+\Lambda\epsilon+2\Lambda\epsilon)$, the
second is at most $\Lambda\epsilon$ in absolute value.
(2) $f_\epsilon(0)\le2\Lambda\epsilon<b$ for small $\epsilon$. Let $y\in\mathrm{epi}(f_\epsilon)\cap B(x_1,\sigma')$ and $\phi(t):=b+t(y_d-b)-f_\epsilon(ty')$, the
height of the point $x_1+t(y-x_1)$ above the graph; $\phi(0)>0$, $\phi(1)>0$. If $y'=0$ the segment is vertical and lies above $f_\epsilon(0)$.
Otherwise suppose $\phi$ vanishes in $(0,1)$ and let $t_*$ be its largest zero there; then $\psi(t):=\phi(t)/t$ satisfies $\psi(t_*)=0<\psi$ on
$(t_*,1]$, so $\psi'(t_*)\ge0$. But $\psi'(t)=\big[f_\epsilon(ty')-ty'\cdot\nabla f_\epsilon(ty')-b\big]/t^2$, and $(t_*y',f_\epsilon(t_*y'))=x_1+t_*(y-x_1)$
lies in $B(x_1,\sigma')$, so by (1) $f_\epsilon-z'\cdot\nabla f_\epsilon\le c(\sigma'+b)+O(\epsilon)<b$ at $z'=t_*y'$: contradiction. Hence the closed segment
$[x_1,y]$ lies in $\mathrm{epi}(f_\epsilon)$, and in $B(x_1,\sigma')$ by convexity. For $F$: if $y\in\mathrm{epi}(F)\cap B(x_1,\sigma')$, then
$y\in\mathrm{epi}(f_\epsilon)$ for small $\epsilon$ and $[x_1,y]\subset\mathrm{epi}(f_\epsilon)\subset\mathrm{epi}(F)$. ∎

**Corollary 3 (connectedness).** Under Lemma 1 with $c_*\beta<1/4$: for every $r>0$, $\Theta(T)\cap B(0,r)$ is star-shaped w.r.t.
$(r/2)e_d$, hence connected. (Lemma 2 with $b=r/2$, $\sigma'=r+b$: $c_*\beta(r+2b)=2c_*\beta r<r/2$; intersect with the convex
$B(0,r)\ni(r/2)e_d$.)

### 2.3 The theorem

**Theorem H1.** Let $L\ge0$, $\beta_0(L):=\frac1{100\sqrt{1+L^2}}$, $C(L):=41\sqrt{1+L^2}$. Let $T$ be an $L$-Lipschitz graph cone (any frame),
$\Theta$ a homeomorphism of $\mathbb R^d$ with $\Theta(0)=0$ and $\mathrm{Lip}(\Theta-\mathrm{id})\le\beta\le\beta_0(L)$, $\rho>0$, $D$ a domain with
$D\cap B(0,17\rho)=\Theta(T)\cap B(0,17\rho)$, and $u\in C(\overline D)$ harmonic in $D$, $u\not\equiv0$, $u=0$ on $\partial D\cap B(0,17\rho)$. Then
$$N_u(0,\rho)\le\big(1+C(L)\beta\big)\,N_u(0,2\rho).$$
The constants do not depend on $d$. Only $D\cap B(0,5\rho)$ and $u$ there are used; see the local form H1-loc below.

*Proof.* *Reductions.* For a rotation $R$, $\mathrm{Lip}(R^{-1}\Theta R-\mathrm{id})=\mathrm{Lip}(\Theta-\mathrm{id})$ and doubling indices at $0$ are
rotation invariant; for $\lambda>0$, $\Theta_\lambda(x)=\Theta(\lambda x)/\lambda$ has the same Lipschitz defect, $T/\lambda=T$, and
$N_{u(\lambda\cdot)}(0,\rho/\lambda)=N_u(0,\rho)$. So assume the standard frame and $\rho=1$.

*Constants.* $\gamma=\beta\sqrt{1+L^2}\le1/100$, $K=(L+\gamma)/(1-\gamma)$. Since $1+K^2\le(1+L^2)(1+\gamma)/(1-\gamma)^2$ (use $2\gamma L\le\gamma(1+L^2)$)
and $\beta\le\gamma$: $c_*\le2\sqrt{1+L^2}\sqrt{1+\gamma}/(1-\gamma)^2\le2.0507\sqrt{1+L^2}$; also $K\le1.0254\sqrt{1+L^2}$, so $\beta(1+K)\le0.0203<1$.
Lemma 1 applies: $D\cap B(0,17)=\mathrm{epi}(F)\cap B(0,17)$, $F$ $K$-Lipschitz, $F(0)=0$, with the defect bound $c:=c_*\beta$.
If $\beta>0$ put $a:=5c_*\beta$; then $a\le10.254\gamma\le0.1026<4/33$. (If $\beta=0$, take any $a\in(0,4/33]$ and let $a\downarrow0$ at the end.)
Put $\sigma:=4$, $\sigma':=4+2a$, $x_1:=ae_d$. Then $c(\sigma'+a)=\frac a5(4+3a)<a$ because $a<1/3$.

*Smoothing.* Let $\epsilon_n\downarrow0$, $f_n:=f_{\epsilon_n}$ (Lemma 2 with $\Lambda=K$) and $U_n:=\mathrm{epi}(f_n)\cap B(x_1,\sigma')$. For $n\ge n_0$,
Lemma 2(2) (with $b=a$) shows that $U_n$ is star-shaped w.r.t. $x_1\in U_n$; in particular $U_n$ is a domain. Since $f_n\ge F$ and
$B(x_1,\sigma')\subset B(0,4+3a)\subset B(0,5)$, $U_n\subset D\cap B(0,5)$, and $\partial U_n\subset\{y_d\ge F(y')\}\cap B(0,5)\subset\overline D$
(points with $y_d=F(y')$ lie on $\partial D$).

*Approximation (as in the proof of Prop. 4.3).* Let $\delta_n:=\sup\{|u(y)|:y\in\mathrm{graph}(f_n)\cap\overline{B(x_1,\sigma')}\}$. For such $y$, the point
$\hat y=(y',F(y'))\in\partial D\cap B(0,5)$ has $u(\hat y)=0$ and $|y-\hat y|\le2K\epsilon_n$; by uniform continuity of $u$ on the compact set
$\overline D\cap\overline{B(0,5)}$, $\delta_n\to0$. $U_n$ satisfies the exterior sphere condition (below the smooth graph inside the ball; outside the
sphere $\partial B(x_1,\sigma')$, including the points where graph and sphere meet), so by (GT) there is $u_n\in C(\overline{U_n})$ harmonic in $U_n$
with $u_n=\mathrm{sgn}(u)(|u|-\delta_n)_+$ on $\partial U_n$; these data vanish on the graph part. By the maximum principle $|u-u_n|\le\delta_n$ and
$|u_n|\le M_0:=\max_{\overline D\cap\overline{B(0,5)}}|u|$ on $\overline{U_n}$. For $r\le\sigma$ and $B=B(x_1,r)\subset B(x_1,\sigma')$:
$$\Big|\int_{B\cap U_n}u_n^2-H_u(x_1,r)\Big|\le2M_0\delta_n|B|+M_0^2\,|\{y\in B:F(y')<y_d\le f_n(y')\}|\le2M_0\delta_n|B|+M_0^2\,2K\epsilon_n|B^{d-1}(0,r)|\to0.$$
$D$ is connected and $u\not\equiv0$, so (P2.1) $H_u(x_1,r)>0$ for $r>0$; in particular $u_n\not\equiv0$ for large $n$.

*Application of (KN).* Let $z_n:=(0,f_n(0))\in\partial U_n$ and $B_1:=B(z_n,\sigma'-(a-f_n(0)))$. Then $B_1\subset B(x_1,\sigma')$, so
$\partial U_n\cap B_1=\mathrm{graph}(f_n)\cap B_1$ is $C^\infty$; and $B(x_1,\sigma)\subset B_1$ because $\sigma+2(a-f_n(0))\le\sigma+2a=\sigma'$.
$U_n\cap B(x_1,\sigma)$ is star-shaped w.r.t. $x_1$, $u_n\in C(\overline{U_n})$ is harmonic, nonzero, and vanishes on $\partial U_n\cap B_1$. With
$r_1=1-a<r_2=2+a<r_3=4-a<\sigma=4$, (KN) gives the three-radii inequality for $u_n$; letting $n\to\infty$ (all three limits positive):
$$\log\frac{H_u(x_1,r_2)}{H_u(x_1,r_1)}\le\kappa(a)\log\frac{H_u(x_1,r_3)}{H_u(x_1,r_2)} .$$
Since $B(x_1,r_1)\subset B(0,1)$, $B(0,2)\subset B(x_1,r_2)$, $B(x_1,r_3)\subset B(0,4)$ ($|x_1|=a$), the left side is $\ge N_u(0,1)$ and the
right logarithm is $\le N_u(0,2)$. Hence $N_u(0,1)\le\kappa(a)N_u(0,2)$.

*Constant.* By (κ), $\kappa(a)\le1+3.99a=1+19.95c_*\beta\le1+40.92\sqrt{1+L^2}\,\beta\le1+C(L)\beta$. (For $\beta=0$: $N_u(0,1)\le\kappa(a)N_u(0,2)$
for all small $a>0$ and $\kappa(0+)=1$.) ∎

*Numerical check (evidence):* `constants_out.txt` — over $L\in[0,10^6]$ and $0<\beta\le\beta_0(L)$: $c_*/\sqrt{1+L^2}\le2.035$,
$a\le0.1018$, $(\kappa(a)-1)/(\beta\sqrt{1+L^2})\le37.61$, $\beta(1+K)\le0.0143$. `euler_defect_out.txt`: random segments from $x_1=ae_d$
to random points of $\mathrm{epi}(F)\cap B(x_1,\sigma')$ never left $\mathrm{epi}(F)$ (8 configurations, about 4200 segments, 79 points each).

**H1-loc (local form, used in §4).** Let $T$, $L$ be as above, $\rho>0$, $0\le\beta\le\beta_0(L)$, and $\Theta:B(0,18\rho)\to\mathbb R^d$ with
$\Theta(0)=0$ and $\mathrm{Lip}(\Theta-\mathrm{id})\le\beta$ on $B(0,18\rho)$. Let $E$ be open with
$E\cap B(0,17\rho)=\Theta(T\cap B(0,18\rho))\cap B(0,17\rho)$, and $u\in C(\overline E\cap B(0,17\rho))$ harmonic in $E\cap B(0,17\rho)$, $u=0$ on
$\partial E\cap B(0,17\rho)$, $u\not\equiv0$ on $E\cap B(0,17\rho)$. Then $N_u(0,\rho)\le(1+C(L)\beta)N_u(0,2\rho)$, computed in $E\cap B(0,17\rho)$.
*Proof.* By (Kir) extend $\Theta-\mathrm{id}$ from $B(0,18\rho)$ to $\mathbb R^d$ with constant $\le\beta$; the extension $\hat\Theta$ is a global
homeomorphism with $|\hat\Theta(x)|\ge(1-\beta)|x|$. Points of $T$ mapped by $\hat\Theta$ into $B(0,17\rho)$ lie in $B(0,17\rho/(1-\beta))\subset B(0,18\rho)$,
where $\hat\Theta=\Theta$; so $\hat\Theta(T)\cap B(0,17\rho)=E\cap B(0,17\rho)$. By Corollary 3 ($c_*\beta\le0.0206<1/4$) this set is connected, so
$H_u(y,r)>0$ for $y\in\overline E\cap B(0,17\rho)$, $B(y,r)\subset B(0,17\rho)$. The proof above uses only these facts and $E\cap B(0,5\rho)$. ∎

---

## 3. H2 — pointwise iteration

**Theorem H2.** Assume (H) and let $p\in\partial\Omega\cap B$ (open ball of (H); e.g. $p\in\partial\Omega\cap\frac14B$). Suppose that for every
$j\ge0$ there are an $L$-Lipschitz graph cone $T_j$ (frame may depend on $j$; $L$ fixed) and a homeomorphism $\Theta_j$ of $\mathbb R^d$ with
$\Theta_j(0)=0$, $\beta_j:=\mathrm{Lip}(\Theta_j-\mathrm{id})$, such that $(\Omega-p)\cap B(0,17\cdot2^{-j})=\Theta_j(T_j)\cap B(0,17\cdot2^{-j})$, and
$\sum_j\beta_j<\infty$. Then $\sup_{0<r\le r_0}N_h(p,r)<\infty$ for every $r_0>0$ (with $B(p,2r_0)$ arbitrary; $N_h$ computed in $\Omega$). More precisely,
if $j_0$ is such that $\beta_j\le\beta_0(L)$ and $B(p,17\cdot2^{-j})\subset B$ for all $j\ge j_0$, then
$$N_h(p,r)\le2\exp\Big(C(L)\sum_{j\ge j_0}\beta_j\Big)\,N_h(p,2^{1-j_0})\qquad(0<r\le2^{-j_0}).$$

*Proof.* $j_0$ exists because $\beta_j\to0$ and $p\in B$. For $j\ge j_0$ apply Theorem H1 to $D=\Omega-p$, $u=h(p+\cdot)$ (continuous on
$\overline D$, harmonic, $\not\equiv0$, vanishing on $\partial D\cap B(0,17\cdot2^{-j})\subset(\partial\Omega\cap B)-p$), $T=T_j$, $\Theta=\Theta_j$,
$\rho=2^{-j}$: $N_h(p,2^{-j})\le(1+C(L)\beta_j)N_h(p,2^{1-j})$. Iterating and using $1+x\le e^x$,
$N_h(p,2^{-j})\le e^{C(L)\sum_{i\ge j_0}\beta_i}N_h(p,2^{1-j_0})$ for all $j\ge j_0$. For $r\in(2^{-j-1},2^{-j}]$, $j\ge j_0$:
$H_h(p,2r)/H_h(p,r)\le H_h(p,2^{1-j})/H_h(p,2^{-j-1})$, i.e. $N_h(p,r)\le N_h(p,2^{-j-1})+N_h(p,2^{-j})$, which gives the displayed bound.
For $r\in[2^{-j_0},r_0]$ use continuity of $N_h(p,\cdot)$ (P2.1). ∎

*Remarks.* (i) The maps $\Theta_j$ at different scales are unrelated, and the cones $T_j$ may change with $j$ (e.g. rotate or twist slowly);
only $L$ must be uniform. (ii) Only dyadic radii are assumed; the factor 2 accounts for the other radii. (iii) Nothing is uniform in $p$:
$j_0$ and $N_h(p,2^{1-j_0})$ depend on $p$. This is the issue addressed in H3.

---

## 4. H3 — uniform versions

### 4.0 The direct uniform consequence, and why it does not cover edges

**Corollary H3-0.** Assume (H) with $x=0$; let $\rho_0\in(0,R/100]$, $L\ge0$, and $\bar\beta:(0,\rho_0]\to[0,\beta_0(L)]$ nondecreasing with
$\int_0^{\rho_0}\bar\beta(t)\,dt/t<\infty$. Suppose that for every $x_0\in\partial\Omega\cap\frac14B$ and $\rho\le\rho_0$ there are an $L$-Lipschitz graph
cone $T$ and a homeomorphism $\Theta$, $\Theta(0)=0$, $\mathrm{Lip}(\Theta-\mathrm{id})\le\bar\beta(\rho)$, with
$(\Omega-x_0)\cap B(0,17\rho)=\Theta(T)\cap B(0,17\rho)$. Then $S(h)\le2\exp\big(C(L)(\bar\beta(\rho_0)+\tfrac1{\log2}\int_0^{\rho_0}\bar\beta\,\tfrac{dt}t)\big)A$,
$A:=\sup\{N_h(y,t):y\in\partial\Omega\cap\overline{B(0,R/4)},\ \rho_0/2\le t\le R/16\}<\infty$.
*Proof.* Theorem H1 at the radii $2^{-i}\rho_0$, $i\ge0$, exactly as in H2 ($B(x_0,17\rho_0)\subset B$), and
$\sum_{i\ge0}\bar\beta(2^{-i}\rho_0)\le\bar\beta(\rho_0)+\frac1{\log 2}\int_0^{\rho_0}\bar\beta\,dt/t$ by monotonicity. ∎

**This hypothesis fails near lower-dimensional strata**, e.g. for a dihedral wedge $W=W_2\times\mathbb R^{d-2}$ of opening $\alpha\ne\pi$. Let
$x_0$ be a face point at distance $\delta$ from the edge and $\rho=\delta$, and suppose $(W-x_0)\cap B(0,17\rho)=\Theta(T)\cap B(0,17\rho)$ with
$\mathrm{Lip}(\Theta-\mathrm{id})\le\beta$ small. In $B(0,s\delta)$, where $s=s(\alpha)\in(0,1]$ is the distance from $x_0$ to the other face divided by
$\delta$, $W-x_0$ is a half-space $H$; so $T\cap B(0,s\delta/2)=\Theta^{-1}(H)\cap B(0,s\delta/2)$, and
$\Theta^{-1}(H)$ is, by Lemma 1 with $L=0$ in the frame of $H$, the epigraph of an $O(\beta)$-Lipschitz function. Since $T$ is a cone, $T$ itself is
the epigraph (in the frame of $H$) of an $O(\beta)$-Lipschitz homogeneous function, and by Lemma 1 again $\Theta(T)$ is the epigraph of an
$O(\beta)$-Lipschitz function. But $\partial W\cap B(x_0,17\rho)$ contains a $(d-1)$-disc of radius $\ge\rho$ of the other face, which makes the
angle $|\pi-\alpha|$ (or its supplement) with $\partial H$. Hence $\beta\ge c(\alpha)>0$ at all such pairs $(x_0,\rho=\mathrm{dist}(x_0,\text{edge}))$,
and no Dini $\bar\beta$ exists. So for curved polyhedra and cones over curvilinear polygons, the bounds must be propagated from the singular
strata by **change of centre** (scales $\ge4\,\mathrm{dist}$), **compactness** (scales in $[c\,\mathrm{dist},4\,\mathrm{dist}]$) and **induction on
the strata** (smaller scales), as in Sections 5–6 of the paper, with H1 replacing exact monotonicity at the strata. This is done below.

### 4.1 Admissible maps and perturbed cones

Fix $L\ge0$ and put
$$K:=128,\qquad\varepsilon_L:=\frac1{20\sqrt{1+L^2}},\qquad L_1:=\frac{20L+1}{19},\qquad\beta_1:=\beta_0(L_1),\qquad C_1:=C(L_1).$$
A *modulus* is a nondecreasing $\omega:[0,\infty)\to[0,\infty)$; it is *Dini* if $I_\omega:=\int_0^1\omega(t)\,dt/t<\infty$ (then $\omega(0+)=0$), and we put
$J_\omega:=\sum_{k\ge0}\omega(2^{-k})\le\omega(1)+I_\omega/\log2$.
$\mathcal A(\omega)$ denotes the set of $C^1$ maps $\Theta:B(0,K)\to\mathbb R^d$ with $\Theta(0)=0$, $\|D\Theta(x)-I\|\le\varepsilon_L$ and
$\|D\Theta(x)-D\Theta(y)\|\le\omega(|x-y|)$ for $x,y\in B(0,K)$. For an $L$-Lipschitz graph cone $T$ (frame fixed, taken standard) and
$\Theta\in\mathcal A(\omega)$ let
$$D_\Theta(T):=\Theta\big(T\cap B(0,K)\big)\cap B(0,K/2).$$
(Rotations $R$ act by $\Theta\mapsto R^{-1}\Theta R$, which preserves $\mathcal A(\omega)$; so the frame of $T$ may be taken standard.)

**Lemma 4.** Let $T$ be an $L$-Lipschitz graph cone, $\Theta\in\mathcal A(\omega)$, $D=D_\Theta(T)$, $\varepsilon=\varepsilon_L$.
1. $|\Theta(x)-\Theta(y)|\ge(1-\varepsilon)|x-y|$ on $B(0,K)$; $\Theta(B(0,r))$ is open and contains $B(0,(1-\varepsilon)r)$ for $r\le K$ (ID).
2. For $r\le K/2$: $D\cap B(0,r)=\hat\Theta(T)\cap B(0,r)$ for every (Kir)-extension $\hat\Theta$ of $\Theta$ with $\mathrm{Lip}(\hat\Theta-\mathrm{id})\le\varepsilon$;
   $\partial D\cap B(0,r)=\Theta(\partial T\cap B(0,K))\cap B(0,r)$; and $D\cap B(0,r)$ is star-shaped w.r.t. $(r/2)e_d$, hence connected.
3. (zoom) If $|y_0|+\lambda K\le K$, $0<\lambda\le1$, then $\Theta^{y_0,\lambda}(y):=[\Theta(y_0+\lambda y)-\Theta(y_0)]/\lambda$ belongs to $\mathcal A(\omega)$.
4. (rescaling) If moreover $y_0\in\partial T$, $B(\Theta(y_0),32\lambda)\subset B(0,K/2)$, and $T'$ is a Lipschitz graph cone with
   $T\cap B(y_0,64\lambda)=(y_0+T')\cap B(y_0,64\lambda)$, then $\frac1\lambda(D-\Theta(y_0))\cap B(0,32)=D_{\Theta^{y_0,\lambda}}(T')\cap B(0,32)$.

*Proof.* (1) $\mathrm{Lip}(\Theta-\mathrm{id})\le\varepsilon$ on the convex ball. (2) Preimages under $\hat\Theta$ of $B(0,r)$ lie in
$B(0,r/(1-\varepsilon))\subset B(0,K)$, where $\hat\Theta=\Theta$. Lemma 1 with $\beta=\varepsilon$: $\gamma=1/20$, $K_\varepsilon=(L+\frac1{20})/\frac{19}{20}=L_1$,
$\varepsilon(1+L_1)<1$ (numerically $\le0.0745$), so $\hat\Theta(T)=\mathrm{epi}(F)$ and $\partial D\cap B(0,r)=\mathrm{graph}(F)\cap B(0,r)$. Also
$c_*(L,\varepsilon)\varepsilon\le2\sqrt{1.05}/(0.95)^2\cdot\frac1{20}<0.114<\frac14$, so Corollary 3 applies. (3) $D\Theta^{y_0,\lambda}(y)=D\Theta(y_0+\lambda y)$ and
$\omega(\lambda t)\le\omega(t)$. (4) If $y\in T\cap B(0,K)$ and $\Theta(y)\in B(\Theta(y_0),32\lambda)$ then $|y-y_0|<32\lambda/(1-\varepsilon)<64\lambda$, so
$y\in y_0+(T'\cap B(0,64\lambda))$; hence $\frac1\lambda(D-\Theta(y_0))\cap B(0,32)=\Theta^{y_0,\lambda}(T'\cap B(0,64))\cap B(0,32)$, and by (1) for
$\Theta^{y_0,\lambda}$ this equals $\Theta^{y_0,\lambda}(T'\cap B(0,K))\cap B(0,32)$. ∎

**Lemma 5 (almost monotonicity at images of spine points).** Let $T$, $\Theta$, $D$ be as in Lemma 4, $v\in V_T$, $\rho>0$ with $|v|+36\rho<K$,
$B(\Theta(v),17\rho)\subset B(0,K/2)$ and $2\omega(36\rho)\le\beta_1$. Let $u$ be continuous on $\overline D\cap B(\Theta(v),17\rho)$, harmonic in
$D\cap B(\Theta(v),17\rho)$, zero on $\partial D\cap B(\Theta(v),17\rho)$, $u\not\equiv0$ there. Then
$$N_u(\Theta(v),\rho)\le\big(1+2C_1\,\omega(36\rho)\big)\,N_u(\Theta(v),2\rho).$$
*Proof.* Let $A:=D\Theta(v)$, $\|A-I\|\le\varepsilon_L$, $\|A^{-1}\|\le2$. By Lemma 1 applied to the linear map $A$ (same numbers as in Lemma 4(2)),
$AT=\mathrm{epi}(F_A)$ with $F_A$ $L_1$-Lipschitz, and $F_A$ is positively homogeneous because $AT$ is a cone: **$AT$ is an $L_1$-Lipschitz graph cone.**
Let $\Theta_v(x):=\Theta(v+x)-\Theta(v)$ on $B(-v,K)$ and $\tilde\Theta:=\Theta_v\circ A^{-1}$ on $A\,B(-v,K)\supset B(0,18\rho)$ (as
$|A^{-1}x|\le36\rho<K-|v|$). Then $D\tilde\Theta(x)-I=[D\Theta(v+A^{-1}x)-D\Theta(v)]A^{-1}$, so $\mathrm{Lip}(\tilde\Theta-\mathrm{id})\le2\omega(36\rho)$ on
$B(0,18\rho)$. Since $T-v=T$, $\Theta(T\cap B(0,K))-\Theta(v)=\Theta_v(T\cap B(-v,K))=\tilde\Theta(AT\cap A\,B(-v,K))$. $\tilde\Theta$ is injective on the
connected open set $A\,B(-v,K)$ and $\tilde\Theta(B(0,18\rho))\supset B(0,17\rho)$ by (ID); so
$(D-\Theta(v))\cap B(0,17\rho)=\tilde\Theta(AT\cap B(0,18\rho))\cap B(0,17\rho)$. Apply H1-loc with the cone $AT$ ($L_1$), $\beta=2\omega(36\rho)\le\beta_1$,
$E=D-\Theta(v)$, $u(\Theta(v)+\cdot)$. ∎

### 4.2 Compactness for families of perturbed cones

For an open $D$ with $0\in\overline D$ and $A\ge0$ let $\mathcal G_A(D)$ be the set of $g\in C(\overline D\cap B(0,32))$ harmonic in $D\cap B(0,32)$, zero on
$\partial D\cap B(0,32)$, with $H_g(0,1)>0$ and $N_g(0,s)\le A$ for $s\in\{1,2,4,8,16\}$ (computed in $D\cap B(0,32)$), as in the paper.

**Lemma 6.** Let $T$ be an $L$-Lipschitz graph cone, $\omega$ a modulus with $\omega(0+)=0$, $0<s_0\le4$. Then for every $A\ge0$
$$\Psi_{T,\omega,s_0}(A):=\sup\{N_g(z,r):\ \Theta\in\mathcal A(\omega),\ g\in\mathcal G_A(D_\Theta(T)),\ z\in\overline{D_\Theta(T)}\cap\overline{B(0,4)},\ s_0\le r\le4\}<\infty,$$
and $\Psi_{T,\omega,s_0}$ is nondecreasing in $A$.

*Proof.* Monotonicity in $A$ is clear. Suppose $\Theta_n,g_n,z_n,r_n$ are admissible with $N_{g_n}(z_n,r_n)\to\infty$; write $D_n:=D_{\Theta_n}(T)$,
normalize $H_{g_n}(0,1)=1$, so $H_{g_n}(0,32)\le e^{5A}$ and, by (P2.4) on the balls $B(y,8)$, $|g_n|\le c_A:=(e^{5A}/|B(0,8)|)^{1/2}$ on $D_n\cap B(0,24)$.
*Maps.* $D\Theta_n$ are bounded and equicontinuous on $B(0,K)$; by Arzelà–Ascoli and a diagonal argument a subsequence has $D\Theta_n\to M$
locally uniformly, and $\Theta_n(x)=\int_0^1D\Theta_n(tx)x\,dt\to\Theta_\infty(x)$ locally uniformly with $\Theta_\infty\in\mathcal A(\omega)$. Put
$D_\infty:=D_{\Theta_\infty}(T)$ and $\Xi_n:=\Theta_n^{-1}$, $\Xi_\infty:=\Theta_\infty^{-1}$ on $B(0,121)\subset\Theta_n(B(0,K))$. For $|x|\le60$,
$|\Xi_n(x)-\Xi_\infty(x)|\le(1-\varepsilon_L)^{-1}|\Theta_\infty(\Xi_n x)-\Theta_n(\Xi_n x)|\le2\sup_{B(0,64)}|\Theta_\infty-\Theta_n|\to0$. By Lemma 4(2),
$D_n\cap B(0,32)=\{x\in B(0,32):\Xi_n(x)\in T\}$ and $\overline{D_n}\cap B(0,32)=\{x\in B(0,32):\Xi_n(x)\in\overline T\}$, likewise for $D_\infty$. Hence:
(i) every compact $S\subset D_\infty\cap B(0,32)$ lies in $D_n$ for large $n$ ($\Xi_\infty(S)$ is a compact subset of the open set $T$);
(ii) $|(D_n\triangle D_\infty)\cap B(0,32)|\to0$ (pointwise convergence of $1_T\circ\Xi_n$ off the null set $\Theta_\infty(\partial T\cap B(0,K))$, a Lipschitz
image of a Lipschitz graph; dominated convergence);
(iii) if $z_n\in\overline{D_n}$, $z_n\to z$, $|z|\le4$, then $z\in\overline{D_\infty}$.
Moreover $D_\infty\cap B(0,24)$ is connected (Lemma 4(2)).
*Functions.* Every compact $S\subset D_\infty\cap B(0,24)$ has a compact neighbourhood $S'\subset D_\infty\cap B(0,24)$, contained in $D_n$ for large
$n$ by (i); interior gradient estimates for the harmonic $g_n$, $|g_n|\le c_A$, give equicontinuity on $S$. A diagonal subsequence converges
locally uniformly on $D_\infty\cap B(0,24)$ to a harmonic $g_\infty$, $|g_\infty|\le c_A$.
*Integrals.* Let $B_n=B(y_n,t_n)\to B=B(y,t)$ (balls inside $B(0,24)$). Given $\eta>0$ choose a compact $S\subset D_\infty\cap B(0,24)$ with
$|(D_\infty\cap B(0,24))\setminus S|<\eta$. For large $n$, $S\subset D_n$ and
$$\Big|\int_{B_n\cap D_n}g_n^2-\int_{B\cap D_\infty}g_\infty^2\Big|\le\int_S|g_n^2-g_\infty^2|+c_A^2|B_n\triangle B|+c_A^2\big(|(D_n\setminus D_\infty)\cap B(0,24)|+2\eta\big),$$
whose $\limsup$ is $\le2c_A^2\eta$. So $H_{g_n}(y_n,t_n)\to H_{g_\infty}(y,t)$; in particular $H_{g_\infty}(0,1)=1$, so $g_\infty\not\equiv0$ on the
connected set $D_\infty\cap B(0,24)$ and therefore on none of its nonempty open subsets.
*Conclusion.* Pass to $z_n\to z$, $r_n\to r\in[s_0,4]$; $z\in\overline{D_\infty}$ by (iii), so $B(z,r)\cap D_\infty\ne\varnothing$ and $H_{g_\infty}(z,r)>0$;
$B(z,2r)\subset B(0,12)$. Hence $N_{g_n}(z_n,r_n)\to N_{g_\infty}(z,r)<\infty$, a contradiction. ∎

### 4.3 Curved polyhedral cones: the unit-scale estimate

Polyhedral cones $(T,\mathcal A)$, $V_{\mathcal A}=\bigcap\mathcal A\subset V_T$, $Z_{\mathcal A}=\partial T\cap V_{\mathcal A}^\perp\cap S^{d-1}$, and the local cones
$(T_\xi,\mathcal A_\xi)$ with $T\cap B(\xi,\rho(\xi))=(\xi+T_\xi)\cap B(\xi,\rho(\xi))$, $|\mathcal A_\xi|<|\mathcal A|$, for $\xi\in\partial T\setminus V_{\mathcal A}$, are as in
Section 6 of the paper (Lemma 6.1 and the paragraph after it). From the proof of Lemma 6.1, $T_\xi$ is a Lipschitz graph cone **in the same frame
and with the same constant $L$** as $T$ ($\hat g(y')=g_0(\epsilon y')/\epsilon$ with $g_0=g(\xi'+\cdot)-\xi_d$).

**Proposition U.** Let $(T,\mathcal A)$ be a polyhedral cone with $T$ an $L$-Lipschitz graph cone, and $\omega$ a Dini modulus with
$\omega(1)\le\beta_1/2$. There is a nondecreasing $\Phi_T=\Phi_{T,\mathcal A,\omega}:[0,\infty)\to[0,\infty)$ such that for every $\Theta\in\mathcal A(\omega)$,
$D=D_\Theta(T)$, and every $h\in C(\overline D\cap B(0,1))$ harmonic in $D\cap B(0,1)$, $h\not\equiv0$, $h=0$ on $\partial D\cap B(0,1)$:
$$N_h(z,r)\le\Phi_T\big(N_h(0,1/32)\big)\qquad\text{for }z\in\partial D\cap B(0,2^{-12}),\ 0<r\le2^{-12},$$
all doubling indices computed in $D\cap B(0,1)$ (positive and finite since $D\cap B(0,1)$ is connected, Lemma 4(2)).

*Proof.* Strong induction on $|\mathcal A|$. Let $M:=N_h(0,1/32)$, $\varepsilon=\varepsilon_L$.

*Step 1 (images of spine points).* At $0=\Theta(0)$: Lemma 5 with $v=0$ and $\rho=2^{-5-i}$, $i\ge1$ ($17\rho<1$; $36\rho\le2^{1-i}\le1$, so
$2\omega(36\rho)\le\beta_1$) gives $N_h(0,2^{-5-k})\le\prod_{i=1}^k(1+2C_1\omega(2^{1-i}))M\le e^{2C_1J_\omega}M$ for $k\ge0$; for non-dyadic $t\le2^{-5}$,
$N_h(0,t)\le N_h(0,2^{-6-k})+N_h(0,2^{-5-k})$ ($t\in(2^{-6-k},2^{-5-k}]$), so $N_h(0,t)\le M_0:=2e^{2C_1J_\omega}M$.
Let $v\in V_{\mathcal A}$, $|v|\le2^{-8}$, $q:=\Theta(v)$; $|q|\le(1+\varepsilon)2^{-8}<2^{-7}$. By (P2.3) ($s=2^{-7}$, $r=2^{-6}$),
$N_h(q,2^{-6})\le N_h(0,2^{-7})+N_h(0,2^{-6})+N_h(0,2^{-5})\le3M_0$. Lemma 5 at $q$ with $\rho=2^{-6-i}$, $i\ge1$ ($B(q,17\rho)\subset B(0,18/128)$),
and the same non-dyadic argument give
$$N_h(\Theta(v),t)\le M_1:=12\,e^{4C_1J_\omega}M\qquad(v\in V_{\mathcal A},\ |v|\le2^{-8},\ 0<t\le2^{-6}).$$

*Step 2 (other points).* Let $z\in\partial D\cap B(0,2^{-12})$; by Lemma 4(2) $z=\Theta(\zeta)$, $\zeta\in\partial T$, $|\zeta|<2^{-11}$. If $\zeta\in V_{\mathcal A}$,
Step 1 gives $N_h(z,r)\le M_1$. Otherwise let $\zeta_0$ be the projection of $\zeta$ on $V_{\mathcal A}$, $\delta:=|\zeta-\zeta_0|\in(0,2^{-11})$,
$q_0:=\Theta(\zeta_0)$; then $|z-q_0|\le(1+\varepsilon)\delta$ and Step 1 applies at $q_0$.
(2a) $4\delta\le r\le2^{-12}$: (P2.3) with $s=(1+\varepsilon)\delta$ gives $N_h(z,r)\le3M_1$.
(2b) $r<4\delta$. Put $\Theta':=\Theta^{\zeta_0,\delta}\in\mathcal A(\omega)$ (Lemma 4(3); $|\zeta_0|+\delta K<K$). By Lemma 4(4) with $T'=T$ ($T-\zeta_0=T$),
$\frac1\delta(D-q_0)\cap B(0,32)=D_{\Theta'}(T)\cap B(0,32)$, and $B(q_0,32\delta)\subset B(0,1)$. So $\tilde h(y):=h(q_0+\delta y)$ is defined on
$\overline{D_{\Theta'}(T)}\cap B(0,32)$, and $N_{\tilde h}(0,t)=N_h(q_0,\delta t)\le M_1$ for $t\le16$: $\tilde h\in\mathcal G_{M_1}(D_{\Theta'}(T))$. Also
$N_h(z,r)=N_{\tilde h}(\hat z,r/\delta)$ with $\hat z:=\Theta'(\hat\zeta)$, $\hat\zeta:=(\zeta-\zeta_0)/\delta\in Z_{\mathcal A}$, $|\hat z|\le1+\varepsilon$.
Fix (depending on $T,\mathcal A$ only) a finite cover $Z_{\mathcal A}\subset\bigcup_{l\le m}B(\xi_l,2^{-20}\rho_l)$, $\xi_l\in Z_{\mathcal A}$,
$\rho_l:=\min\{1,\rho(\xi_l)\}$, and put $s_0:=2^{-19}\min_l\rho_l$, $\Psi:=\Psi_{T,\omega,s_0}$ (Lemma 6).
(2b-i) $s_0\le r/\delta<4$: $N_h(z,r)\le\Psi(M_1)$ by Lemma 6.
(2b-ii) $r/\delta<s_0$: pick $l$ with $|\hat\zeta-\xi_l|<2^{-20}\rho_l$, let $T_l:=T_{\xi_l}$, $\lambda:=\rho_l/K$, $\Theta'':=(\Theta')^{\xi_l,\lambda}\in\mathcal A(\omega)$. By
Lemma 4(4) (with $64\lambda<\rho_l$, $B(\Theta'(\xi_l),32\lambda)\subset B(0,2)$), $\frac1\lambda(D_{\Theta'}(T)-\Theta'(\xi_l))\cap B(0,32)=D_{\Theta''}(T_l)\cap B(0,32)$.
So $h_l(y):=\tilde h(\Theta'(\xi_l)+\lambda y)$ satisfies the hypotheses of the proposition for $(T_l,\mathcal A_{\xi_l})$ and $\Theta''$, with
$N_{h_l}(0,1/32)=N_{\tilde h}(\Theta'(\xi_l),\rho_l2^{-12})\le\Psi(M_1)$ (Lemma 6: $\rho_l2^{-12}\in[s_0,4]$). The point
$w:=(\hat z-\Theta'(\xi_l))/\lambda=\Theta''((\hat\zeta-\xi_l)/\lambda)\in\partial D_{\Theta''}(T_l)$ has $|w|\le(1+\varepsilon)2^{-13}<2^{-12}$, and
$r/(\delta\lambda)<s_0K/\rho_l\le2^{-12}$. By the induction hypothesis
$N_h(z,r)=N_{h_l}(w,r/(\delta\lambda))\le\Phi_{T_l}(\Psi(M_1))$ (all balls involved lie in $B(0,1)$ for $h_l$, in $B(0,32)$ for $\tilde h$, in $B(q_0,32\delta)$ for $h$).
Hence $\Phi_T(M):=\max\{3M_1,\Psi(M_1),\max_l\Phi_{T_l}(\Psi(M_1))\}$, $M_1=12e^{4C_1J_\omega}M$, works and is nondecreasing.
If $|\mathcal A|=1$, $\partial T\subset V_{\mathcal A}$ and only Step 1 occurs (base case). ∎

### 4.4 Theorem H3-a (curved polyhedral domains)

**Theorem H3-a.** Assume (H). Suppose every $p\in\partial\Omega\cap\overline{B(x,R/4)}$ has $r_p>0$ with $B(p,r_p)\subset B$, a polyhedral cone
$(T_p,\mathcal A_p)$ with $T_p$ a Lipschitz graph cone, and a $C^1$ diffeomorphism $\Phi_p$ of an open neighbourhood $U_p$ of $0$ onto an open set,
with $\Phi_p(0)=0$, $D\Phi_p(0)=I$ and $\|D\Phi_p(y)-D\Phi_p(y')\|\le\omega_p(|y-y'|)$ on $U_p$ for a Dini modulus $\omega_p$, such that
$$\Omega\cap B(p,r_p)=\big(p+\Phi_p(T_p\cap U_p)\big)\cap B(p,r_p).$$
Then $S(h)<\infty$. Any $d\ge2$ and any Lipschitz constants are allowed.

*Proof.* By (P2.2) it suffices to bound $N_h$ near each $p$. Translate $p$ to $0$ and rotate so that the frame of $T_p$ is standard; let $L_p$ be its
constant and $\varepsilon_{L_p},\beta_1=\beta_0(L_{p,1})$ as in §4.1. Choose $\lambda\in(0,r_p]$ with $B(0,K\lambda)\subset U_p$, $\omega_p(K\lambda)\le\varepsilon_{L_p}$ and
$\omega_p(\lambda)\le\beta_1/2$. Then $\Theta(y):=\Phi_p(\lambda y)/\lambda$ belongs to $\mathcal A(\omega)$ with the Dini modulus $\omega(t):=\omega_p(\lambda t)$,
$\omega(1)\le\beta_1/2$. Since $\Phi_p$ is injective on $U_p$ and $\Phi_p(B(0,K\lambda))\supset B(0,\lambda)$ (ID), $\Phi_p(T_p\cap U_p)\cap B(0,\lambda)=
\Phi_p(T_p\cap B(0,K\lambda))\cap B(0,\lambda)$; hence $\frac1\lambda(\Omega-p)\cap B(0,1)=D_\Theta(T_p)\cap B(0,1)$. The function $h(p+\lambda\cdot)$ satisfies the
hypotheses of Proposition U ($h=0$ on $\partial\Omega\cap B$; $h\not\equiv0$ on the open set $\Omega\cap B(p,\lambda)$ because $\Omega$ is connected). So
$N_h(x_0,r)\le\Phi_{T_p}(N_h(p,\lambda/32))$ for $x_0\in\partial\Omega\cap B(p,2^{-12}\lambda)$, $0<r\le2^{-12}\lambda$ (indices computed in $\Omega$ and in
$\Omega\cap B(p,\lambda)$ agree for these balls). Take $\delta_p=r_p':=2^{-12}\lambda$ in (P2.2). ∎

*Remark (the normalization $D\Phi_p(0)=I$ is no loss).* If $A:=D\Phi_p(0)\ne I$, write $\Phi_p=(\Phi_p\circ A^{-1})\circ A$. The cone $AT_p$ is polyhedral
(hyperplanes $A\mathcal A_p$), and it is a Lipschitz graph cone: it is the blow-up at $p$ of $\Omega$, and under (H)
$\frac1t(\Omega-p)\cap B(0,r)=\{y_d>f_t(y')\}\cap B(0,r)$ with $f_t=(f(p'+t\cdot)-f(p'))/t$ $L$-Lipschitz; a locally uniform subsequential limit $f_0$ of
$f_t$ satisfies $\{y_d>f_0\}=AT_p$ (both inclusions follow from openness of $AT_p$ and $\{y_d>f_0\}$, and $\mathrm{int}\,\overline{AT_p}=AT_p$),
so $AT_p$ is an $L$-Lipschitz graph cone in the frame of (H).

**Example E1 (curved perturbations of polyhedral cones).** Let $\Omega\cap B=\{y_d>g(y')+\psi(y')\}\cap B$, $B=B(0,R)$, where $g$ is continuous,
positively homogeneous and linear on each cone of a finite complete fan of $\mathbb R^{d-1}$ (so $g$ is Lipschitz and $\partial\{y_d>g\}$ lies in the finite
union of the hyperplanes $\{y_d=\ell_i(y')\}$, $\ell_i$ the linear pieces), and $\psi\in C^1(\mathbb R^{d-1})$, $\psi(0)=0$, with $\nabla\psi$ having a Dini modulus
$\omega_\psi$. Then $S(h)<\infty$ for every $h$ as in (H).
*Proof.* $T:=\{y_d>g(y')\}$ is a polyhedral Lipschitz graph cone and $\Phi(y):=(y',y_d+\psi(y'))$ is a $C^1$ diffeomorphism of $\mathbb R^d$ with
$\|D\Phi(y)-D\Phi(\tilde y)\|\le\omega_\psi(|y-\tilde y|)$ and $\Phi(T)=\{y_d>g+\psi\}$. Let $p=\Phi(q)\in\partial\Omega\cap\overline{B(0,R/4)}$, $q\in\partial T$.
By Lemma 6.1 of the paper (or trivially if $q\in V_{\mathcal A}$), $T\cap B(q,\varrho)=(q+T_q)\cap B(q,\varrho)$ for a polyhedral cone $T_q$ (same frame,
same constant), $\varrho>0$. With $\Phi_q(y):=\Phi(q+y)-\Phi(q)=(y',y_d+\psi(q'+y')-\psi(q'))$ and $A_q:=D\Phi_q(0)$ (a shear),
$\Omega\cap B(p,r_p)=(p+(\Phi_q\circ A_q^{-1})(A_qT_q))\cap B(p,r_p)$ for small $r_p$; $A_qT_q=\{y_d>g_q(y')+\nabla\psi(q')\cdot y'\}$ is a polyhedral
Lipschitz graph cone ($g_q$ the homogeneous function of $T_q$), and $\Phi_q\circ A_q^{-1}$ has derivative $I$ at $0$ and a Dini modulus
($\le\omega_\psi(C\,\cdot)$). Theorem H3-a applies. ∎

### 4.5 Theorem H3-b (exact cones with curved-polyhedral links; cones over curvilinear polygons)

**Theorem H3-b.** Let $T$ be a Lipschitz graph cone (constant $L$) such that every $\xi\in Z_T=\partial T\cap V_T^\perp\cap S^{d-1}$ has $r_\xi>0$, a
polyhedral cone $(P_\xi,\mathcal A_\xi)$ with $P_\xi$ a Lipschitz graph cone, and a $C^1$ diffeomorphism $\Phi_\xi$ of a neighbourhood $U_\xi$ of $0$,
$\Phi_\xi(0)=0$, $D\Phi_\xi(0)=I$, $D\Phi_\xi$ with a Dini modulus, such that $T\cap B(\xi,r_\xi)=(\xi+\Phi_\xi(P_\xi\cap U_\xi))\cap B(\xi,r_\xi)$. Let
$\Omega\cap B(0,R)=T\cap B(0,R)$ and $h$ as in (H). Then $S(h)<\infty$.

**Proposition U′.** Under the hypotheses on $T$, there is $\Phi_T:[0,\infty)\to[0,\infty)$ such that: if $h\in C(\overline T\cap B(0,32))$ is harmonic
in $T\cap B(0,32)$, $h\not\equiv0$, $h=0$ on $\partial T\cap B(0,32)$ and $N_h(0,8)\le M$, then $N_h(q,r)\le\Phi_T(M)$ for $q\in\partial T\cap\overline{B(0,1)}$,
$0<r\le1/4$ (indices in $T\cap B(0,32)$).
*Proof.* *Local data.* For $\xi\in Z_T$ rotate to the frame of $P_\xi$ (constant $L_\xi$) and choose $\lambda_\xi\in(0,r_\xi/2]$ as in the proof of Theorem
H3-a, so that $\Theta_\xi(y):=\Phi_\xi(\lambda_\xi y)/\lambda_\xi\in\mathcal A(\omega_\xi)$ (for $L_\xi$), $\omega_\xi(1)\le\beta_0(L_{\xi,1})/2$, and
$\frac1{\lambda_\xi}(T-\xi)\cap B(0,1)=D_{\Theta_\xi}(P_\xi)\cap B(0,1)$. Fix a finite cover $Z_T\subset\bigcup_{l\le m}B(\xi_l,2^{-13}\lambda_l)$, $\lambda_l:=\lambda_{\xi_l}$,
$\lambda_{\min}:=\min_l\lambda_l$, and let $\Psi_T:=\Psi_{T,\mathcal K}$ be the fixed-cone compactness function of the paper (Lemma 2.6) for
$\mathcal K:=4Z_T\times[2^{-10}\lambda_{\min},8]$ (admissible: $B(z,2r')\subset B(0,20)$, and $T\cap B(0,24)$ is connected).
*Cases.* As in the proof of the paper's Prop. 5.1: by Prop. 3.2/Cor. 3.3 and (P2.3), $N_h(v,t)\le3M$ for $v\in V_T\cap\overline{B(0,1)}$, $t\le4$;
this gives Case A ($q\in V_T$: bound $3M$) and (B1) ($q\notin V_T$, $r\ge2s$, where $v$ is the projection of $q$ on $V_T$ and $s=|q-v|\in(0,1]$: bound $9M$).
For $r<2s$ let $g(y):=h(v+\frac s4y)\in\mathcal G_{3M}(T)$ and $\zeta:=(q-v)/s\in Z_T$; pick $l$ with $|\zeta-\xi_l|<2^{-13}\lambda_l$.
(B2a′) $s2^{-12}\lambda_{\min}\le r<2s$: $N_h(q,r)=N_g(4\zeta,4r/s)\le\Psi_T(3M)$.
(B2b′) $r<s2^{-12}\lambda_{\min}$: by invariance of $T$ under translation by $v$ and dilation,
$T\cap B(v+s\xi_l,s\lambda_l)=v+s\xi_l+s\lambda_l\big(D_{\Theta_l}(P_l)\cap B(0,1)\big)$, and $B(v+s\xi_l,s\lambda_l)\subset B(0,3)$. So
$h_l(y):=h(v+s\xi_l+s\lambda_ly)$ satisfies the hypotheses of Proposition U for $(P_l,\mathcal A_l)$, $\Theta_l$, with
$N_{h_l}(0,1/32)=N_g(4\xi_l,\lambda_l/8)\le\Psi_T(3M)$. The point $w:=(\zeta-\xi_l)/\lambda_l\in\partial D_{\Theta_l}(P_l)$ has $|w|<2^{-13}$, and
$r/(s\lambda_l)<2^{-12}$. Hence $N_h(q,r)=N_{h_l}(w,r/(s\lambda_l))\le\Phi_{P_l}(\Psi_T(3M))$.
So $\Phi_T(M):=\max\{9M,\Psi_T(3M),\max_l\Phi_{P_l}(\Psi_T(3M))\}$. ∎

*Proof of Theorem H3-b.* (P2.2). For $p\in V_T\cap\overline{B(0,R/4)}$: as in part (i) of the paper's proof of Theorem A, $g(y)=h(p+\frac R{64}y)$ and
Proposition U′ give $N_h(x_0,r)\le\Phi_T(N_h(p,R/8))$ for $x_0\in\partial\Omega\cap\overline{B(p,R/64)}$, $r\le R/256$. For
$p\in\partial T\cap\overline{B(0,R/4)}\setminus V_T$: with $v,s,\zeta$ as above, $T\cap B(p,sr_\zeta)=(p+\tilde\Phi(P_\zeta\cap sU_\zeta))\cap B(p,sr_\zeta)$,
$\tilde\Phi(y)=s\Phi_\zeta(y/s)$; so the hypothesis of Theorem H3-a holds at $p$ and its proof gives the local bound. ∎

**Example E2 (cones in $\mathbb R^3$ over curvilinear polygons).** Let $\Sigma\subset S^2$ be a Jordan domain whose boundary consists of finitely many
closed $C^{1,\rm Dini}$ arcs $\gamma_1,\dots,\gamma_m$ (arc-length parametrizations with Dini-continuous derivative up to the endpoints), consecutive
arcs meeting at corners $c_i$ with interior angle $\alpha_i\in(0,2\pi)$, and suppose $T:=\{t\omega:t>0,\omega\in\Sigma\}$ is a Lipschitz graph cone (this is
what (H) at the vertex requires). If $\Omega\cap B(0,R)=T\cap B(0,R)$, then $S(h)<\infty$.
*Proof.* Verify the hypothesis of Theorem H3-b at $\xi\in Z_T$ (if $V_T=\{0\}$, $Z_T=\partial\Sigma$; if $V_T\ne\{0\}$ the same local analysis applies).
*Face points* ($\xi$ interior to some $\gamma_i$, or a corner with $\alpha_i=\pi$, where $\gamma_i\cup\gamma_{i+1}$ is a $C^{1,\rm Dini}$ arc): the map
$(t,\theta)\mapsto t\gamma(\theta)$ is a $C^{1,\rm Dini}$ immersion near $(1,\theta_0)$ (derivative $(\gamma,t\gamma')$, $\gamma\perp\gamma'$ unit), so $\partial T$ is near $\xi$ a
$C^{1,\rm Dini}$ graph $\{\eta_3=G(\eta_1,\eta_2)\}$ over its tangent plane (inverse function theorem; $D(F^{-1})=(DF\circ F^{-1})^{-1}$ keeps a Dini modulus),
and $\Phi_\xi(\eta)=(\eta_1,\eta_2,\eta_3+G(\eta_1,\eta_2))$ maps the tangent half-space $P_\xi$ onto $T-\xi$ locally, $D\Phi_\xi(0)=I$.
*Corners* with $\alpha_i\ne\pi$: let $F_1,F_2$ be $C^{1,\rm Dini}$ defining functions of the cone surfaces over $\gamma_i,\gamma_{i+1}$ near $\xi=c_i$ (graph
representations over their tangent planes). Both tangent planes contain the radial direction $c_i$ and are distinct, so $\nabla F_1(\xi),\nabla F_2(\xi),c_i$
form a basis and $\Psi(y):=(F_1(y),F_2(y),c_i\cdot(y-\xi))$ is a $C^{1,\rm Dini}$ diffeomorphism near $\xi$ with $C^{1,\rm Dini}$ inverse. It maps the two surfaces
into $\{\eta_1=0\}$ and $\{\eta_2=0\}$, so $\Psi(T)$ is near $0$ a quadrant or a three-quadrant region times $\mathbb R$ (the side being determined by
$\Sigma$). With $\Phi':=\Psi^{-1}(\cdot)-\xi$ and $A:=D\Phi'(0)$, $T\cap B(\xi,r)=(\xi+(\Phi'\circ A^{-1})(W))\cap B(\xi,r)$, where $W=A(\text{quadrant region})$ is the
tangent dihedral wedge of opening $\alpha_i$ — a polyhedral cone, and a Lipschitz graph cone because it is the blow-up of the Lipschitz graph
domain $T$ at $\xi$ (Remark after Theorem H3-a). Theorem H3-b applies. ∎

### 4.6 How uniformity in the point is obtained, and limits of the result

- **Spine/strata points.** At images $\Theta(v)$ of spine points, Lemma 5 (= H1 for the linear image $D\Theta(v)T$ of the cone, with defect
  $2\omega(36\rho)$) iterates with the summable product $e^{2C_1J_\omega}$, uniformly in $v$ and in $\Theta\in\mathcal A(\omega)$ (constants depend only on $L$).
- **Nearby points, large scales.** Change of centre (P2.3) from $\Theta(\zeta_0)$ to $z$ at scales $\ge4\,\mathrm{dist}$.
- **Transition scales.** After rescaling by $\delta=\mathrm{dist}(\zeta,V_{\mathcal A})$ about $\Theta(\zeta_0)$, the domains $D_{\Theta'}(T)$ range over the family
  $\{D_\Theta(T):\Theta\in\mathcal A(\omega)\}$, which is compact for the convergence (i)–(iii) of Lemma 6 (this replaces the paper's fixed-cone Lemma 2.6,
  which suffices only when the domain is an exact cone, as in Theorem H3-b).
- **Small scales.** A finite cover of the compact link $Z_{\mathcal A}$ and induction on $|\mathcal A|$; zooming (Lemma 4(3)) keeps the maps in $\mathcal A(\omega)$,
  so no constants deteriorate along the induction.
- **Localization.** (P2.2) over the compact set $\partial\Omega\cap\overline{B(x,R/4)}$.

*Not covered (and why).* (1) $C^{1,\rm Dini}$ images of cones over curvilinear polygons, or more generally a recursive class where the local
models of the local models are themselves curved: the same proof works with composite maps $\Theta'\circ(\xi_l+\Phi_l)$, whose derivative deviates from
$I$ by up to $\varepsilon+2\varepsilon_l$; one runs the induction with $\varepsilon$'s decreasing along the codimension of the spine and a stronger smallness
normalization of $\omega$. I have only checked this at the level of a sketch **[sketch, not claimed]**. (2) General Lipschitz domains, $C^1$ domains,
or domains whose local cones change at infinitely many scales without Dini control at every point: not touched; H2 gives only pointwise
statements. (3) All bounds in H3 are qualitative (compactness), depending on $h$ through doubling indices at scales comparable to $r_p$.
(4) Cones that are not Lipschitz graph cones (e.g. curvilinear polygons with cusps or with $T$ not a graph) are excluded by (H).

---

## 5. Comparison with the paper, scope, and claims ledger

**Relation to the paper's Problem 2.** The problem is posed for a *compact* family $\mathcal T$ of Lipschitz graph cones. H1 shows that
compactness is not needed: the constants depend only on an upper bound $L$ for the Lipschitz constants, and not on $d$, $\rho$, $u$ or $D$.
For $L=0$ (half-spaces) H1 gives $\beta_0=1/100$, $C=41$; the paper's Prop. 4.3 gives the factor $1+32\tau$ for flatness $\tau<1/64$ (a
different but comparable parameter: $\Theta(\text{half-space})$ has flatness $O(\beta)$). The route is the one indicated after Problem 2 (Euler defect
$\Rightarrow$ star-shapedness $\Rightarrow$ the proof of Prop. 4.3). The details supplied here are:
- the graph lemma with the explicit constant $K=(L+\gamma)/(1-\gamma)$;
- the exact identity for $F-x'\cdot\nabla F$ in terms of $\varphi(p)$ and the radial derivative of $\varphi$ (bound $c_*\beta|x|$, order sharp);
- the mollified defect inequality (Lemma 2), which replaces the a.e. statement by one that survives smoothing;
- the choice of centre $a=5c_*\beta$ and the bookkeeping of the KN radii;
- the local form H1-loc.

**Uniformity (H3).** The paper notes that uniformity in $p$ would still be needed. §4 supplies it for the classes (a) and (b), with
two new ingredients beyond Sections 5–6 of the paper:
- Lemma 5: H1 at images $\Theta(v)$ of spine points, with the linear part $D\Theta(v)$ absorbed into the cone, which stays a Lipschitz graph
  cone with constant $L_1=(20L+1)/19$.
- Lemma 6: compactness over the family of maps $\mathcal A(\omega)$ rather than for a fixed cone.

The edge example of §4.0 shows that the "direct" uniform hypothesis (Corollary H3-0) is too strong for curved polyhedra, so the
change-of-centre/compactness/induction scheme is necessary and not merely convenient.

**Claims ledger.**

| Claim | Status |
|---|---|
| Lemma 1 (graph lemma, Euler defect identity and bound), Remark (order sharp) | PROVED |
| Lemma 2, Corollary 3 (star-shapedness, connectedness) | PROVED |
| Theorem H1 with $\beta_0=1/(100\sqrt{1+L^2})$, $C=41\sqrt{1+L^2}$, $d$-independent; H1-loc | PROVED |
| Theorem H2 (with the explicit bound) | PROVED |
| Corollary H3-0; failure of its hypothesis near edges (§4.0) | PROVED (short argument) |
| Lemmas 4, 5, 6; Proposition U; Theorem H3-a; Example E1 | PROVED (qualitative bounds) |
| Proposition U′; Theorem H3-b; Example E2 | PROVED (qualitative bounds) |
| Recursive class ($C^{1,\rm Dini}$ images of E2-type cones, curved local models of local models) | SKETCH, not claimed |
| Constant checks ($\kappa(a)-1<3.99a$, $c_*\le2.051\sqrt{1+L^2}$, $\varepsilon_L$ conditions) | proved by hand; NUMERICS agree (`constants_out.txt`) |
| Euler-defect bound on random examples ($d=3$) | NUMERICS only (`euler_defect_out.txt`), consistent with Lemma 1 |

**Not addressed:** general Lipschitz or $C^1$ domains in $d\ge3$ (the open problem); quantitative bounds in H3 (Problem 4 of the paper);
self-similar (spiral) vertices (Problem 3 of the paper), where H1 does not apply because no dilation-invariant model cone exists.

Level: **1**. Time box respected (about 2.5 h).
