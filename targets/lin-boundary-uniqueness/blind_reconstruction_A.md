# Blind reconstruction A — N100, claims S1–S4 (boundary uniqueness in Lipschitz domains)

Curated by Paata Ivanisvili. Written 2026-12-20 (Pacific time).

**Mode.** Blind reconstruction, **level 1** (hypotheses and conclusions of S1–S4 only). Written without opening
`constructor_A.md`, any audit file or any other file in `targets/lin-boundary-uniqueness/`, and without opening
`targets/FOURTH_PASS_CANDIDATES.md`. Sources used: `targets/ROLES.md`, the N100 sheet
(`problems/N100-boundary-uniqueness-conjecture-lin-for-harmonic/problem.tex`), the source of X. Tolsa, arXiv:2004.10721
(the version prepared for Comm. Pure Appl. Math.; Theorem 1.1, Appendix A and Theorem A.1 were read directly),
J. Zhu–J. Zhuge, arXiv:2303.02046 (Definition 1.1 and Appendix A.1 read directly), and the abstract of Y. Cai,
arXiv:2405.05044. Since the task forbids opening the constructor's file, I did not compare with the written proof;
the verdicts below rest on the independent reconstruction only.

## Verdicts

| Claim | Verdict |
|---|---|
| S1 (positive measure of $E\setminus K_{\tau_0}$ forces $h\equiv0$) | **VALID** |
| S2 (uniform one-sided normal condition on $A$ gives $\sigma(A\cap K_\tau)=0$ for all $\tau>0$) | **VALID** |
| S3 (a) $C^1$ off a closed null set; (b) Zhu–Zhuge quasiconvex; (c) graphs of $\psi_1-\psi_2+\chi$; (d) finite max/min of $C^1$ | **VALID in all four cases** |
| S4 (flat piece of $\partial\Omega\cap U$ meeting $E$ in positive measure, without Tolsa) | **VALID** |

No counterexample and no false step was found. Summary of the reconstruction:

- **S1** (Section 3). Tolsa's Theorem 1.1 assumes $u$ harmonic in a Lipschitz domain and **continuous on its closure**.
  It is applied to the bounded cylinder $\Omega'=\Omega\cap Z$ around a suitable $\tau_0$-flat point. Lemma 1.2 shows
  that such cylinders are Lipschitz domains for every Lipschitz constant, and Lemma 2.1 shows that $h$ is continuous
  on $\overline{\Omega'}$ under the reading (H0) of "$h=0$ on $U$". The gradient hypothesis becomes Tolsa's
  "$\partial_\nu u=0$" through his Theorem A.1 and Lemma 1.4. The weaker reading (H0′) (non-tangential limit $0$ a.e.
  on $U$) implies (H0) for bounded $h$ (Lemma 2.2). That step uses classical theorems of Dahlberg and Hunt–Wheeden,
  not Tolsa's.
- **S2** (Section 4). By Fubini, Lebesgue density and differentiability at the base point, $\nabla\varphi$ is
  essentially continuous at a.e. point of $A$ (Proposition 4.1). A rotation lemma (Lemma 1.3) turns essential
  continuity of $\nabla\varphi$ at a point into $\tau$-flatness for every $\tau>0$.
- **S3** (Section 5). In each case $\sigma(U\cap K_\tau)=0$ for every $\tau>0$, hence
  $\sigma(E\setminus K_{\tau_0})=\sigma(E)>0$, and S1 applies. Case (b) goes through S2 with $A=\partial\Omega$ and
  $\eta=\omega$, the Zhu–Zhuge modulus. Cases (a), (c) and (d) are proved directly with Lemma 1.3.
- **S4** (Section 6). Odd reflection across the flat piece, real-analyticity of $\partial_dV$ on the flat piece, the
  measure-zero property of zero sets of nonzero real-analytic functions, and a second reflection of the even
  harmonic function $\partial_dV$. Tolsa's theorem is not used.

**Points for the auditor** (none of them is a gap in my view):
1. The reading of "$h=0$ on $U$". The proofs use (H0), continuous vanishing, which is the hypothesis in Lin,
   Adolfsson–Escauriaza–Kenig and Tolsa. Lemma 2.2 derives (H0) from the weaker (H0′) for bounded $h$, using the
   classical Fatou/representation theorem for bounded harmonic functions on bounded Lipschitz domains and Dahlberg's
   theorem. I stated these with their hypotheses but did not re-verify theorem numbers in the original papers.
2. Tolsa's Theorem 1.1 assumes $\Omega$ Lipschitz and $u\in C(\overline\Omega)$. Lemmas 1.2 and 2.1 take care of both.
   Nothing about $\tau_0$ is used beyond the validity of Tolsa's theorem: the localization uses cylinders, not balls,
   so it needs no smallness of the slope.
3. In S2 the uniformity of $\eta$ over $A$ is used essentially: the bound $\beta(s)$ in (4.3) must not depend on the
   auxiliary point $w\in A$. The exceptional null sets of $y$, which depend on $w$, are handled by Fubini after
   replacing $\eta$ by its nondecreasing majorant $\eta^*$, which makes the bad set Borel.
4. S3(b) reads Zhu–Zhuge's Definition 1.1 as saying that the rotated frame at $x_0$, in which
   $\phi(x')\ge-|x'|\omega(|x'|)$, is a Lipschitz chart ($\Omega$ above the graph near $x_0$). That is how the
   definition is phrased ("the local graph of $\partial\Omega$, $x_d=\phi(x')$").

**Literature** (what I came across; this is not a novelty search):
- S3(b) is already a published theorem. Y. Cai, *Unique continuation at the boundary for divergence form elliptic
  equations on quasiconvex domains*, J. Math. Phys. (2025), arXiv:2405.05044, abstract: "As a consequence, we prove
  Lin's conjecture in quasiconvex domains." I read only the abstract and did not check Cai's exact hypotheses on $u$.
- S1 is a localized form of Tolsa's Theorem 1.1, which is already local ($B\cap\partial\Omega$ a graph of small
  slope). Tolsa [Tol, §1] records the $C^1$ corollary, i.e. the $C^1$ case of S3(a). Convex domains:
  Adolfsson–Escauriaza–Kenig (1995).
- Zhu–Zhuge [ZZ, Appendix A.1] construct a quasiconvex Lipschitz curve that is nowhere convex and nowhere $C^1$. So
  S2 and S3(b) reach beyond convex and $C^1$ boundaries.
- I did not come across S2, S3(c) (including exteriors of convex bodies), S3(d) or S4 stated in the literature.

---

## 0. Setting, readings of the hypotheses, notation

$d\ge2$; $x=(x',x_d)\in\mathbb R^{d-1}\times\mathbb R$; $B(x,r)\subset\mathbb R^d$ and $B'(x',r)\subset\mathbb R^{d-1}$
are open balls; $|\cdot|$ also denotes Lebesgue measure in $\mathbb R^{d-1}$.

**Lipschitz domains, charts.** A Lipschitz domain is a connected open $\Omega\subsetneq\mathbb R^d$ such that every
$Q\in\partial\Omega$ has a *chart*: an orthonormal frame, an open set $C\ni Q$ and a Lipschitz
$\varphi:\mathbb R^{d-1}\to\mathbb R$ with $\Omega\cap C=\{y_d>\varphi(y')\}\cap C$ (coordinates in that frame).
Boundedness is not assumed and the Lipschitz constant is arbitrary. We use repeatedly the identity
$$\partial(G\cap C)\cap C=\partial G\cap C\qquad(G,\ C\ \text{open}),\tag{0.1}$$
which gives $\partial\Omega\cap C=\{y_d=\varphi(y')\}\cap C$. A graph contains no two points on one vertical line.

**Surface measure, normal.** $\sigma=\mathcal H^{d-1}\lfloor\partial\Omega$. In a chart, $\sigma\lfloor(\partial\Omega\cap C)$
is the image of $\sqrt{1+|\nabla\varphi|^2}\,dy'$ under $y'\mapsto(y',\varphi(y'))$ (area formula). So $\sigma$-null
sets, $\sigma$-a.e. statements and density points on $\partial\Omega\cap C$ correspond to the same notions for the
projected sets in $\mathbb R^{d-1}$. If $\varphi$ is differentiable at $y'$, then $\partial\Omega$ has a tangent plane at
$y=(y',\varphi(y'))$ and the outer unit normal is
$$\nu(y)=\frac{(\nabla\varphi(y'),-1)}{\sqrt{1+|\nabla\varphi(y')|^2}};$$
this does not depend on the chart (it is the unit normal to the tangent plane pointing out of $\Omega$).

**Approach regions.** For $q\in\partial\Omega$ and $\alpha>0$:
$\Gamma_\alpha(q)=\{x\in\Omega:\ |x-q|<(1+\alpha)\operatorname{dist}(x,\partial\Omega)\}$.

**Readings of the hypotheses on $h$.**
- **(H0)** $\lim_{\Omega\ni x\to q}h(x)=0$ for every $q\in U$, i.e. $h$ extends continuously by $0$ to $\Omega\cup U$.
  (This is the hypothesis of Lin, Adolfsson–Escauriaza–Kenig and Tolsa: $u\in C(\overline\Omega)$, $u=0$ on $\Sigma$.)
- **(H0′)** For $\sigma$-a.e. $q\in U$, $h(x)\to0$ as $x\to q$ in $\Gamma_\alpha(q)$, for one fixed $\alpha>0$.
- **(G)** For every $q\in E$ there is $\alpha=\alpha(q)>0$ with $\nabla h(x)\to0$ as $x\to q$ in $\Gamma_\alpha(q)$.
  This is the weakest reading of "the non-tangential limit of $\nabla h$ vanishes on $E$".

(H0) implies (H0′) trivially. Lemma 2.2 shows that (H0′) implies (H0) for bounded $h$. All proofs below assume
(H0) and (G); boundedness of $h$ is used only in Lemma 2.2.

**$E$ may be taken Borel.** For fixed $\alpha$ let $E_\alpha$ be the set of $q\in U$ at which $\nabla h\to0$ in
$\Gamma_\alpha(q)$. Then
$E_\alpha=U\cap\bigcap_k\bigcup_m\{q\in\partial\Omega:\ \sup\{|\nabla h(x)|:x\in\Gamma_\alpha(q),|x-q|<1/m\}\le1/k\}$.
The supremum is a lower semicontinuous function of $q$, because for fixed $x$ the condition
"$x\in\Gamma_\alpha(q)$, $|x-q|<1/m$" is open in $q$. Hence $E_\alpha$ is Borel. Since
$\Gamma_\alpha\subset\Gamma_\beta$ for $\alpha<\beta$, $E_\alpha$ decreases in $\alpha$, and
$E^\sharp:=\bigcup_{\alpha\in\mathbb Q_{>0}}E_\alpha\supset E$ is Borel and satisfies (G). Replacing $E$ by $E^\sharp$
only weakens the measure hypotheses, so from now on $E$ is Borel.

**Flatness.** $\tau$-flat and $K_\tau$ are as in the statement. If $Q$ is $\tau$-flat with frame, $F$ and $r$, then every
$Q_1\in\partial\Omega\cap B(Q,r)$ is $\tau$-flat: keep the rotation, move the origin to $Q_1$, and use
$F_1(y')=F(y'+Q_1')-F(Q_1')$ and the radius $r-|Q_1-Q|$. So the $\tau$-flat points form a relatively open subset of
$\partial\Omega$ and $K_\tau$ is relatively closed, in particular Borel. If $\tau\le\tau'$, then $\tau$-flat implies
$\tau'$-flat.

---

## 1. Geometric lemmas

**Lemma 1.1 (cone criterion).** Let $D\subset\mathbb R^d$ be open, $p\in\partial D$, $e\in S^{d-1}$, $\lambda>0$, $r>0$,
and $\Gamma=\{\xi+se:\ \xi\perp e,\ s\ge\lambda|\xi|\}$. Assume
$$x\in D\cap B(p,r),\ v\in\Gamma,\ x+v\in B(p,r)\ \Longrightarrow\ x+v\in D.\tag{1.1}$$
Then there are $\rho>0$ and $g:e^\perp\to\mathbb R$ with $g(0)=0$ and $\operatorname{Lip}g\le\lambda$ such that
$D\cap B(p,\rho)=\{p+\xi+te:\ t>g(\xi)\}\cap B(p,\rho)$.

*Proof.* Take $p=0$, $b=r/2$, $a=\min(r/2,\,b/(4\lambda))$, $W=\{\xi+te:|\xi|<a,|t|<b\}\subset B(0,r)$.
(i) If $x=\xi+te\in B(0,r)$ and $-t\ge\lambda|\xi|$, then $x\notin D$; otherwise (1.1) with $v=-x\in\Gamma$ would give
$0\in D$, impossible since $D$ is open and $0\in\partial D$.
(ii) If $|\xi|<a$ and $\lambda|\xi|<t<b$, then $\xi+te\in D$. Indeed, choose $x_0=\xi_0+t_0e\in D$ with
$|x_0|<\varepsilon$, where $\varepsilon$ is so small that $t-\lambda|\xi|>(1+\lambda)\varepsilon$; then
$t-t_0\ge\lambda|\xi-\xi_0|$, i.e. $v=\xi+te-x_0\in\Gamma$, and (1.1) applies.
(iii) For $|\xi|<a$ put $I_\xi=\{t\in(-b,b):\xi+te\in D\}$ and $g(\xi)=\inf I_\xi$. By (i) and (ii),
$-\lambda|\xi|\le g(\xi)\le\lambda|\xi|$, so $g(0)=0$ and $|g|\le b/4$. $I_\xi$ is open, and by (1.1) with
$v=(t'-t)e$ it is upward closed in $(-b,b)$; hence $I_\xi=(g(\xi),b)$.
(iv) Let $|\xi_1|,|\xi_2|<a$ and $t\in I_{\xi_1}$ with $t<g(\xi_1)+b/4$. Put $t'=t+\lambda|\xi_2-\xi_1|<b/2+2\lambda a\le b$.
Since $v=\xi_2-\xi_1+\lambda|\xi_2-\xi_1|e\in\Gamma$, (1.1) gives $t'\in I_{\xi_2}$. Letting $t\downarrow g(\xi_1)$ gives
$g(\xi_2)\le g(\xi_1)+\lambda|\xi_2-\xi_1|$. By symmetry $\operatorname{Lip}g\le\lambda$ on $\{|\xi|<a\}$; extend $g$ to
$e^\perp$ by McShane's formula with the same constant.
(v) With $\rho=a$ we have $B(0,\rho)\subset W$ and, by (iii), $D\cap W=\{\xi+te\in W:t>g(\xi)\}$. $\square$

**Lemma 1.2 (Lipschitz cylinders).** Let $F:\mathbb R^{d-1}\to\mathbb R$ be Lipschitz, $L=\operatorname{Lip}F$, $F(0)=0$,
$\rho>0$, $M>L$. Then $D=\{(y',y_d):|y'|<\rho,\ F(y')<y_d<M\rho\}$ is a bounded Lipschitz domain.

*Proof.* $D$ is open and bounded ($|F|\le L\rho<M\rho$ on $\overline{B'(0,\rho)}$). It is connected, because
$(y',y_d)\mapsto(y',(y_d-F(y'))/(M\rho-F(y')))$ is a homeomorphism onto $B'(0,\rho)\times(0,1)$. Write
$D=D_1\cap D_2\cap D_3$ with $D_1=\{|y'|<\rho\}$, $D_2=\{y_d>F(y')\}$, $D_3=\{y_d<M\rho\}$. The three constraints
admit the following cones of directions:
- $D_2$: if $x\in D_2$ and $v_d\ge L|v'|$, then $x+v\in D_2$, since $x_d+v_d>F(x')+L|v'|\ge F(x'+v')$.
- $D_3$: if $x\in D_3$ and $v_d\le0$, then $x+v\in D_3$.
- $D_1$, near $p$ with $|p'|=\rho$, $\omega:=p'/\rho$: let $\kappa>0$ and $0<r<\rho\kappa/2$. If
  $x\in D_1\cap B(p,r)$, $x+v\in B(p,r)$, $v\ne0$ and $\omega\cdot v'\le-\kappa|v|$, then $|v|<2r$ and
  $|x'+v'|^2=|x'|^2+2(x'-p')\cdot v'+2p'\cdot v'+|v'|^2\le|x'|^2+(2r-2\rho\kappa+2r)|v|<|x'|^2<\rho^2$.

Let $p\in\partial D$. Then $|p'|\le\rho$ and $F(p')\le p_d\le M\rho$, with at least one equality, and
$p_d=F(p')$, $p_d=M\rho$ exclude each other. Let $J=\{i:p\notin D_i\}$, the active constraints; for $i\notin J$ pick
$r_i$ with $B(p,r_i)\subset D_i$. Choose $e$ and then $\lambda$ large:
$J=\{2\}$: $e=e_d$, $\lambda=L+1$ (then $\Gamma\subset\{v_d\ge L|v'|\}$). $J=\{3\}$: $e=-e_d$, $\lambda=1$. $J=\{1\}$:
$e=(-\omega,0)$, $\lambda=1$ (then $-\omega\cdot v'=v\cdot e\ge|v|/\sqrt2$ on $\Gamma$). $J=\{1,2\}$:
$e=(-s\omega,1)/\sqrt{1+s^2}$ with $0<s<1/(L+1)$; here $e_d-L|e'|>0$ and $-\omega\cdot e'>0$, so every unit vector close
enough to $e$ satisfies $v_d\ge L|v'|$ and $-\omega\cdot v'\ge\kappa$ for some $\kappa>0$, and for $\lambda$ large
every $v\in\Gamma\setminus\{0\}$ has $v/|v|$ that close to $e$. $J=\{1,3\}$: $e=(-\omega,-1)/\sqrt2$, in the same way.
In each case (1.1) holds for $r<\min(\min_{i\notin J}r_i,\rho\kappa/2)$, and Lemma 1.1 gives a chart at $p$. $\square$

**Lemma 1.3 (essential continuity of the gradient implies flatness).** Let $\Omega$ be open, $Q\in\partial\Omega$, and
suppose that in an orthonormal frame centred at $Q$ we have $\Omega\cap C=\{y_d>\varphi(y')\}\cap C$, where $C\ni0$ is
open, $\varphi:\mathbb R^{d-1}\to\mathbb R$ is Lipschitz and $\varphi(0)=0$. If $p\in\mathbb R^{d-1}$, $\rho>0$ and
$\delta\in(0,1/2]$ satisfy $|\nabla\varphi-p|\le\delta$ a.e. on $B'(0,\rho)$, then $Q$ is $2\delta$-flat.
Consequently, if $\operatorname{ess\,sup}_{B'(0,s)}|\nabla\varphi-p|\to0$ as $s\to0$ for some $p$, then $Q\notin K_\tau$
for every $\tau>0$.

*Proof.* Put $\psi(y')=\varphi(y')-p\cdot y'$. Then $|\nabla\psi|\le\delta$ a.e. on the convex set $B'(0,\rho)$, so
$\psi$ is $\delta$-Lipschitz there (mollify, use the bound on convex subsets, pass to the limit), and
$|\psi(y')|\le\delta|y'|$. Let $N=(-p,1)/\sqrt{1+|p|^2}$, $P=N^\perp$, $J:\mathbb R^{d-1}\to P$, $J(v')=(v',p\cdot v')$
(linear, bijective, $|Jv'|\ge|v'|$), and $m=e_d-(e_d\cdot N)N\in P$, $|m|\le1$. The graph point
$X(y')=(y',\varphi(y'))=J(y')+\psi(y')e_d$ has $N$-coordinate $X(y')\cdot N=\psi(y')/\sqrt{1+|p|^2}$ and $P$-component
$\Phi(y')=J(y')+\psi(y')m$. Hence $|\Phi(y')-\Phi(z')|\ge(1-\delta)|y'-z'|$.

Fix $\rho_1=\rho/2$. If $\xi\in P$ and $|\xi|<(1-\delta)\rho_1$, then $T(y')=J^{-1}(\xi-\psi(y')m)$ is a
$\delta$-contraction of $\overline{B'(0,\rho_1)}$ into itself, and its fixed point $a'$ satisfies $\Phi(a')=\xi$ and
$|a'|\le|\xi|/(1-\delta)<\rho_1$. On $P_1=\{\xi\in P:|\xi|<(1-\delta)\rho_1\}$ define
$G(\xi)=\psi(\Phi^{-1}\xi)/\sqrt{1+|p|^2}$. Then $G(0)=0$ and
$|G(\xi_1)-G(\xi_2)|\le\delta|\Phi^{-1}\xi_1-\Phi^{-1}\xi_2|\le\frac{\delta}{1-\delta}|\xi_1-\xi_2|\le2\delta|\xi_1-\xi_2|$.
Extend $G$ to $P$ with the same constant.

Choose $r_1<(1-\delta)\rho_1$ with $B(0,r_1)\subset C$. Let $x\in B(0,r_1)$, let $\xi$ be its projection to $P$
($|\xi|<r_1$), $a'=\Phi^{-1}(\xi)$ and $g=X(a')$. Then $g\cdot N=G(\xi)$ and $x=g+(x\cdot N-G(\xi))N$. Put
$f(\lambda)=(g+\lambda N)_d-\varphi((g+\lambda N)')$ for $\lambda$ between $0$ and $x\cdot N-G(\xi)$. The projections
$(g+\lambda N)'$ lie on the segment $[a',x']\subset B'(0,\rho_1)$, so
$f(\lambda)-f(\mu)=(\lambda-\mu)\sqrt{1+|p|^2}-[\psi(a'+\lambda N')-\psi(a'+\mu N')]$, where the bracket is at most
$\delta|\lambda-\mu|$ in absolute value, and $f(0)=0$. So $f$ is strictly increasing and $x_d-\varphi(x')$ has the
sign of $x\cdot N-G(\xi)$. Since $B(0,r_1)\subset C$, $x\in\Omega$ iff $x\cdot N>G(\xi)$. In the frame centred at $Q$
with vertical axis $N$ and horizontal axes an orthonormal basis of $P$ this reads
$\Omega\cap B(Q,r_1)=\{\tilde y_d>G(\tilde y')\}\cap B(Q,r_1)$ with $G(0)=0$ and $\operatorname{Lip}G\le2\delta$. $\square$

(A chart that is not centred at $Q$ is reduced to this form by translating the origin to $Q$, which changes neither
Lipschitz constants nor gradients.)

**Lemma 1.4 (Tolsa's cones lie in approach regions).** Let $q\in\partial\Omega$ be a point where $\nu(q)$ exists, and let
$X_a^+(q)=\{x:(q-x)\cdot\nu(q)>a|x-q|\}$ for $a\in(0,1)$ (Tolsa's inner cone). If $\alpha>0$ and
$a\in(1/(1+\alpha),1)$, there is $\varepsilon>0$ with $X_a^+(q)\cap B(q,\varepsilon)\subset\Gamma_\alpha(q)$.

*Proof.* Fix $\kappa>0$ with $(a-2\kappa)(1+\alpha)>1$. By differentiability there is $\varepsilon_\kappa>0$ with
$|(b-q)\cdot\nu|\le\kappa|b-q|$ for all $b\in\partial\Omega\cap B(q,\varepsilon_\kappa)$. Let $\varepsilon=\varepsilon_\kappa/2$
and $x\in X_a^+(q)\cap B(q,\varepsilon)$. A nearest point $b\in\partial\Omega$ to $x$ has $|b-x|\le|x-q|$, so
$|b-q|<\varepsilon_\kappa$, and $|x-b|\ge|(x-q)\cdot\nu+(q-b)\cdot\nu|\ge(a-2\kappa)|x-q|$. Hence
$|x-q|<(1+\alpha)\operatorname{dist}(x,\partial\Omega)$. The convex set $X_a^+(q)\cap B(q,\varepsilon)$ does not meet
$\partial\Omega$ (because $\kappa<a$), so it lies in $\Omega$ or in $\mathbb R^d\setminus\overline\Omega$. It contains
$q-t\nu$ for small $t>0$, which lies in $\Omega$: in a chart with $P_0=\nabla\varphi(q')$,
$(q-t\nu)_d-\varphi((q-t\nu)')=t\sqrt{1+|P_0|^2}+o(t)>0$. $\square$

**Lemma 1.5 (flat pieces).** Let $\Omega$ be a Lipschitz domain, $H$ a hyperplane, $Q\in\partial\Omega$ and $\varepsilon>0$
with $H\cap B(Q,\varepsilon)\subset\partial\Omega$. Then for some $r\in(0,\varepsilon]$, $\partial\Omega\cap B(Q,r)=H\cap B(Q,r)$
and $\Omega\cap B(Q,r)$ is one of the two open half-balls of $B(Q,r)\setminus H$. In particular $Q$ is $\tau$-flat for
every $\tau>0$.

*Proof.* Take a chart $(C,\varphi)$ at $Q$ and shrink $\varepsilon$ so that $B(Q,\varepsilon)\subset C$. The disc
$D_1=H\cap B(Q,\varepsilon)$ lies in the graph of $\varphi$, so the vertical projection $\pi$ is continuous and injective
on $D_1$. By invariance of domain, $\pi(D_1)$ is an open set containing $Q'$. Take $r\le\varepsilon$ with
$B'(Q',r)\subset\pi(D_1)$. A point $(y',\varphi(y'))\in\partial\Omega\cap B(Q,r)$ has $y'\in\pi(D_1)$, so it is the
point of $D_1$ above $y'$. Hence $\partial\Omega\cap B(Q,r)=H\cap B(Q,r)$. Each half-ball is convex and misses
$\partial\Omega$, so it lies in $\Omega$ or in $\mathbb R^d\setminus\overline\Omega$. At least one lies in $\Omega$ because
$Q\in\partial\Omega$ and $\Omega\cap H\cap B(Q,r)=\emptyset$. The points $Q-te_d$ (chart frame, $t>0$ small) lie off $H$
(otherwise $H\cap B(Q,r)\subset\partial\Omega$ would contain a vertical segment, which a graph cannot), and they lie in
$C$ below the graph, so not in $\Omega$. Hence exactly one half-ball is
$\Omega\cap B(Q,r)$, and in the frame centred at $Q$ whose vertical axis is the normal of $H$ pointing into it, $F\equiv0$. $\square$

---

## 2. Tolsa's theorems; localization; upgrading (H0′) to (H0)

**Theorem T** ([Tol, Theorem 1.1], hypotheses verbatim). *Let $\Omega\subset\mathbb R^n$ be a Lipschitz domain, let $B$ be
a ball centered in $\partial\Omega$, and suppose that $\Sigma=B\cap\partial\Omega$ is a Lipschitz graph with slope at most
$\tau_0$, where $\tau_0$ is some positive small enough constant depending only on $n$. Let $u$ be a function harmonic in
$\Omega$ and continuous in $\overline\Omega$. Suppose that $u$ vanishes in $\Sigma$ and the normal derivative
$\partial_\nu u$ vanishes in a subset of $\Sigma$ with positive surface measure. Then $u\equiv0$ in $\overline\Omega$.*
(Tolsa works with $\Omega\cap B$ above $\Sigma$.)

**Theorem T-A** ([Tol, Theorem A.1]). *Let $\Omega$ be a Lipschitz domain, $B$ an open ball centered in $\partial\Omega$,
$\Sigma=B\cap\partial\Omega$ a Lipschitz graph, and $u$ harmonic in $\Omega$, continuous in $\overline\Omega$, vanishing
in $\Sigma$. Then for any $a\in(0,1)$, $(\nabla u)_{+,a}$ exists $\sigma$-a.e. on $\Sigma$, belongs to
$L^2_{loc}(\sigma\lfloor\Sigma)$ and equals $(\partial_\nu u)\,\nu$.* Here $(\nabla u)_{+,a}(x)$ is the limit of $\nabla u(y)$
as $y\to x$ in $X_a^+(x)$. This is the sense in which "$\partial_\nu u$ vanishes" is meant in Theorem T. The limits
for different $a$ agree where they exist, since the cones are nested.

**Lemma 2.1 (localization).** Let $Q\in U$ be $\tau$-flat for some $\tau>0$: in a frame centred at $Q$,
$\Omega\cap B(Q,r)=\{y_d>F(y')\}\cap B(Q,r)$, $F(0)=0$, $\operatorname{Lip}F\le\tau$. Put $M=\tau+1$ and, for $\rho>0$,
$Z_\rho=\{|y'|<\rho,\ |y_d|<M\rho\}$ and $\Omega_\rho=\Omega\cap Z_\rho$. For all sufficiently small $\rho>0$:
1. $\overline{Z_\rho}\subset B(Q,r)$ and $\Omega_\rho=\{|y'|<\rho,\ F(y')<y_d<M\rho\}$ is a bounded Lipschitz domain;
2. $\Omega_\rho\cap B(Q,\rho)=\Omega\cap B(Q,\rho)$ and
   $\partial\Omega_\rho\cap B(Q,\rho)=\partial\Omega\cap B(Q,\rho)=\{y_d=F(y')\}\cap B(Q,\rho)$;
3. $\overline{\Omega_\rho}\cap\partial\Omega=\{(y',F(y')):|y'|\le\rho\}\subset U$ and $\overline{\Omega_\rho}\setminus\partial\Omega\subset\Omega$;
4. under (H0), $u:=h$ on $\Omega_\rho$, $u:=0$ on $\overline{\Omega_\rho}\cap\partial\Omega$, is harmonic in $\Omega_\rho$ and
   continuous on $\overline{\Omega_\rho}$.

*Proof.* (1) The inclusion holds if $\rho\sqrt{1+M^2}<r$. Then $\Omega\cap Z_\rho=\{y\in Z_\rho:y_d>F(y')\}$, and
$F\ge-\tau\rho>-M\rho$ on $B'(0,\rho)$ removes the lower constraint; Lemma 1.2 applies since $\operatorname{Lip}F<M$.
(2) $B(Q,\rho)\subset Z_\rho$; use (0.1). (3) $\overline{\Omega_\rho}=\{|y'|\le\rho,\ F(y')\le y_d\le M\rho\}$. Its points
with $y_d>F(y')$ lie in $B(Q,r)\cap\{y_d>F\}\subset\Omega$. The closed bottom lies on the graph inside $B(Q,r)$, hence in
$\partial\Omega\cap B(Q,2\rho\sqrt{1+\tau^2})$, which is contained in $U$ for small $\rho$ because $U$ is relatively open and $Q\in U$. (4) $h$ is continuous at points of
$\overline{\Omega_\rho}\cap\Omega$. At a point $q$ of the closed bottom, $u(x)=h(x)\to0$ as $\Omega_\rho\ni x\to q$ by
(H0), and $u=0$ on the bottom itself. $\square$

**Lemma 2.2 ((H0′) implies (H0) for bounded $h$).** Let $h$ be bounded and harmonic in the Lipschitz domain $\Omega$
and assume (H0′). Then (H0) holds.

*Proof.* Fix $q\in U$ and a chart centred at $q$: $\Omega\cap B(q,r)=\{y_d>\varphi(y')\}\cap B(q,r)$, $\varphi(0)=0$,
$L=\operatorname{Lip}\varphi$. With $M=L+1$ and $\rho$ small as in Lemma 2.1(1),(3) ($\tau$ replaced by $L$),
$D=\{|y'|<\rho,\ \varphi(y')<y_d<M\rho\}$ is a bounded Lipschitz domain, $D\supset\Omega\cap B(q,\rho)$, and
$\partial D=S\cup T$ with $S=\{(y',\varphi(y')):|y'|<\rho\}\subset U$ and $T$ compact, $q\notin T$. Near each point of $S$,
$D$ and $\Omega$ coincide, so the approach regions of $D$ and $\Omega$ coincide near that point. Classical facts for the
bounded Lipschitz domain $D$, with $\omega^x$ its harmonic measure:
- (i) [Da77] $\omega^x$ and $\sigma\lfloor\partial D$ are mutually absolutely continuous;
- (ii) [HW68] (see also [HW70]) a bounded harmonic $v$ in $D$ has, at $\omega^x$-a.e. $Q\in\partial D$, a non-tangential
  limit $v^*(Q)$ in every approach region of $D$, and $v(x)=\int_{\partial D}v^*\,d\omega^x$; an equivalent route is
  Dahlberg's uniqueness theorem for the $L^2$ Dirichlet problem [Da79];
- (iii) every boundary point of $D$ is regular for the Dirichlet problem, by the exterior cone condition.

Apply (ii) to $v=h|_D$. By (H0′), (i) and uniqueness of limits, $v^*=0$ $\omega^x$-a.e. on $S$, so
$|h(x)|\le\|h\|_\infty\,\omega^x(T)$. Take $g\in C(\partial D)$ with $0\le g\le1$, $g=1$ on $T$, $g(q)=0$. Then
$\omega^x(T)\le H_g(x)\to g(q)=0$ as $x\to q$ by (iii). $\square$

---

## 3. Proof of S1

Assume (H0), (G), $E$ Borel and $\sigma(E\setminus K_{\tau_0})>0$.

*Choice of the point.* $V:=U\setminus K_{\tau_0}$ is relatively open in $\partial\Omega$ and contains $E\setminus K_{\tau_0}$.
For each $Q\in V$ fix a $\tau_0$-flat frame and a radius $\rho_Q$ as in Lemma 2.1 (with $\tau=\tau_0$). By Lindelöf,
countably many balls $B(Q,\rho_Q)$ cover $V$, so $\sigma(E\cap B(Q,\rho_Q))>0$ for some $Q\in V$. Fix it, and write
$\rho=\rho_Q$, $\Omega'=\Omega_\rho$, $B=B(Q,\rho)$, $\Sigma=B\cap\partial\Omega'$.

*Hypotheses of Theorem T.* $\Omega'$ is a Lipschitz domain and $B$ is a ball centred at $Q\in\partial\Omega'$. By Lemma 2.1(2),
$\Sigma=\{y_d=F(y')\}\cap B$ is a Lipschitz graph with slope $\le\tau_0$, with $\Omega'\cap B$ above it. By Lemma 2.1(4),
$u$ is harmonic in $\Omega'$, continuous in $\overline{\Omega'}$ and $0$ on $\Sigma$.

*Normal derivative.* $E_1:=E\cap\Sigma$ has $\sigma(E_1)>0$. Take $a_k\uparrow1$. By Theorem T-A applied to
$(\Omega',B,\Sigma,u)$, there is a $\sigma$-null $N_1\subset\Sigma$ off which $\nu$ exists and, for every $k$,
$(\nabla u)_{+,a_k}$ exists and equals $(\partial_\nu u)\nu$. Let $q\in E_1\setminus N_1$ and $\alpha=\alpha(q)$ from (G);
choose $k$ with $a_k>1/(1+\alpha)$. Near $q$ the domains $\Omega'$ and $\Omega$ coincide, as do their boundaries, so
distances to the boundary agree and Lemma 1.4 gives $X^+_{a_k}(q)\cap B(q,\varepsilon)\subset\Gamma_\alpha(q)$ for some
$\varepsilon>0$. Hence $(\nabla u)_{+,a_k}(q)=\lim_{\Gamma_\alpha(q)\ni x\to q}\nabla h(x)=0$, so $\partial_\nu u(q)=0$.
Thus $\partial_\nu u$ vanishes on $E_1\setminus N_1$, a subset of $\Sigma$ of positive surface measure.

*Conclusion.* Theorem T gives $u\equiv0$, i.e. $h=0$ on the nonempty open set $\Omega'\subset\Omega$. Since $\Omega$ is
connected and $h$ is real-analytic, $h\equiv0$. $\square$

(Under (H0′) instead of (H0), first apply Lemma 2.2. Boundedness of $h$ is needed only for that step.)

---

## 4. Proof of S2

**Proposition 4.1.** Let $\Omega$ be open and, in an orthonormal frame, $\Omega\cap C=\{y_d>\varphi(y')\}\cap C$ with
$C=B'(0,R)\times(-R_1,R_1)$, $\varphi$ Lipschitz with constant $L$, $\sup_{B'(0,R)}|\varphi|<R_1$, and $\Lambda=\sqrt{1+L^2}$.
Let $A'\subset B'(0,R)$ be Borel, $r_1>0$, and $\eta^*:(0,\infty)\to[0,\infty]$ nondecreasing with $\eta^*(t)\to0$ as
$t\to0$. Assume that for every $w'\in A'$ and a.e. $y'\in B'(0,R)\cap B'(w',r_1)$ at which $\varphi$ is differentiable,
$$(y'-w')\cdot\nabla\varphi(y')-\varphi(y')+\varphi(w')\ \ge\ -\Lambda^2|y'-w'|\,\eta^*(\Lambda|y'-w'|).\tag{4.1}$$
Then at every $z'\in A'$ that is a Lebesgue density point of $A'$ and a differentiability point of $\varphi$,
$\operatorname{ess\,sup}_{B'(z',s)}|\nabla\varphi-\nabla\varphi(z')|\to0$ as $s\to0$.

*Proof.* Let $D_\varphi$ be the Borel set of differentiability points, on which $\nabla\varphi$ is Borel (standard). Let
$\mathcal G$ be the set of $(w',y')\in A'\times D_\varphi$ with $|y'-w'|<r_1$ at which (4.1) fails. $\mathcal G$ is Borel
($\eta^*$ is monotone). Each section $\{y':(w',y')\in\mathcal G\}$, $w'\in A'$, is null, so by Tonelli $\mathcal G$ is null
in $\mathbb R^{2(d-1)}$. Hence there is a null set $\mathcal N\supset B'(0,R)\setminus D_\varphi$ such that for
$y'\notin\mathcal N$ the set $\mathcal G^{y'}=\{w'\in A':(w',y')\in\mathcal G\}$ is null.

Fix $z'$ as in the statement, $p=\nabla\varphi(z')$, $\mathcal R(x')=\varphi(x')-\varphi(z')-p\cdot(x'-z')$ and
$\varpi(t)=\sup\{|\mathcal R(x')|/|x'-z'|:0<|x'-z'|\le t\}$ ($\varpi$ is nondecreasing and tends to $0$). Fix
$\theta\in(0,1)$. For a unit vector $e$, a point $y'$ and $s>0$ let
$S(y',e,s)=\{w':s\le|w'-y'|\le2s,\ |\tfrac{w'-y'}{|w'-y'|}-e|\le\theta\}$; then $|S|=c(d,\theta)s^{d-1}$ with
$c(d,\theta)>0$, and $S\subset B'(z',3s)$ if $|y'-z'|<s$. Since $z'$ is a density point of $A'$, there is
$s_0=s_0(\theta,z')$ such that for $s<s_0$: $B'(z',3s)\subset B'(0,R)$, $2s<r_1$ and
$|B'(z',3s)\setminus A'|<c(d,\theta)s^{d-1}$.

Let $s<s_0$ and $y'\in B'(z',s)\setminus\mathcal N$ with $v:=\nabla\varphi(y')-p\neq0$; put $e=v/|v|$. Then
$|S(y',e,s)\cap A'|>0$ while $\mathcal G^{y'}$ is null, so there is $w'\in S(y',e,s)\cap A'$ for which (4.1) holds.
Insert $\varphi(y')-\varphi(w')=p\cdot(y'-w')+\mathcal R(y')-\mathcal R(w')$ and use $|y'-w'|\le2s$:
$$(y'-w')\cdot v\ \ge\ -s\varpi(s)-3s\varpi(3s)-\Lambda^2|y'-w'|\,\eta^*(2\Lambda s).\tag{4.2}$$
Divide by $|y'-w'|\in[s,2s]$ and put $u=(w'-y')/|w'-y'|$:
$$u\cdot v\ \le\ 4\varpi(3s)+\Lambda^2\eta^*(2\Lambda s)=:\beta(s).\tag{4.3}$$
Since $|u-e|\le\theta$ and $|v|\le2L$, we get $|v|=e\cdot v\le\beta(s)+2L\theta$. Hence
$\operatorname{ess\,sup}_{B'(z',s)}|\nabla\varphi-p|\le\beta(s)+2L\theta$ for $s<s_0(\theta,z')$. Let $s\to0$, then
$\theta\to0$. $\square$

**Proof of S2.** Cover $\partial\Omega$ by countably many charts of the form in Proposition 4.1 (Lindelöf); the claim is
local, so fix one chart. Let $A'=\{y'\in B'(0,R):(y',\varphi(y'))\in A\}$, which is Borel. Define
$\eta^*(t)=\sup\{\eta(t'):0<t'\le t\}$ for $t<r_0$ and $\eta^*(t)=+\infty$ for $t\ge r_0$; $\eta^*$ is nondecreasing and
tends to $0$ at $0$ because $\eta$ does. Let $w=(w',\varphi(w'))\in A$, $y=(y',\varphi(y'))$, $y'\in B'(0,R)\cap B'(w',r_0/\Lambda)$,
with $\varphi$ differentiable at $y'$. Then $y\in\partial\Omega\cap B(w,r_0)$ because $|y-w|\le\Lambda|y'-w'|$. Multiplying the
hypothesis $(y-w)\cdot\nu(y)\ge-|y-w|\eta(|y-w|)$ by $\sqrt{1+|\nabla\varphi(y')|^2}\le\Lambda$ gives
$$(y'-w')\cdot\nabla\varphi(y')-\varphi(y')+\varphi(w')\ge-\Lambda|y-w|\eta(|y-w|)\ge-\Lambda^2|y'-w'|\eta^*(\Lambda|y'-w'|),$$
for $\sigma$-a.e., i.e. a.e. $y'$. So (4.1) holds with $r_1=r_0/\Lambda$. By Lebesgue's density theorem and Rademacher's
theorem, a.e. $z'\in A'$ satisfies the assumptions of Proposition 4.1, so $\nabla\varphi$ is essentially continuous at
$z'$. Lemma 1.3, applied after moving the origin to $z=(z',\varphi(z'))$, gives $z\notin K_\tau$ for every $\tau>0$.
Thus $\sigma(A\cap K_\tau\cap C)=0$, and summing over the charts, $\sigma(A\cap K_\tau)=0$ for every $\tau>0$. $\square$

*Remarks.* (1) The hypothesis at the density point $z$ itself is never used; only the hypothesis at nearby points
$w\in A$ and the density of $A$ at $z$ are. (2) "$\sigma$-null" cannot be improved to "empty": the vertex of a convex cone
satisfies the hypothesis with $\eta=0$ and is not $\tau$-flat for small $\tau$. (3) The condition is one-sided. It fails at
every point within a distance $\delta_0>0$ of a concave (re-entrant) edge, where $\delta_0$ depends only on $\eta$ and the
opening angle; convex edges are allowed. This matches the mechanism of (4.3).

---

## 5. Proof of S3

**Reduction.** In each case we show $\sigma(U\cap K_\tau)=0$ for every $\tau>0$ (in case (b) even
$\sigma(K_\tau)=0$). Then $\sigma(E\cap K_{\tau_0})=0$, so $\sigma(E\setminus K_{\tau_0})=\sigma(E)>0$ and S1 gives
$h\equiv0$. "Near $U$, $\partial\Omega$ is the graph of $\varphi$" is read as: every $Q\in U$ has a chart, in some frame,
whose function is of the stated form on a convex neighbourhood $V'$ of $Q'$. Restricting to a ball compactly inside
$V'$ and extending by McShane makes it globally Lipschitz. By Lindelöf, countably many such charts cover $U$. In (c) and
(d) the orientation is immaterial, since $-(\psi_1-\psi_2+\chi)=\psi_2-\psi_1-\chi$ and $-\max f_i=\min(-f_i)$.

**(a)** Call $Q$ a $C^1$ point if it has a chart whose function $F$ is $C^1$ near $Q'$; the hypothesis says that every
point of $U\setminus Z$ is a $C^1$ point. At such $Q$, $\nabla F$ is continuous at $Q'$, so Lemma 1.3 gives $Q\notin K_\tau$ for all $\tau$. Hence $U\cap K_\tau\subset Z$ and $\sigma(U\cap K_\tau)\le\sigma(Z)=0$.
Relative closedness of $Z$ is not needed.
*Polyhedral domains.* Suppose $\partial\Omega=P_1\cup\dots\cup P_m$ with compact $(d-1)$-dimensional convex polytopes $P_i$.
Let $Z$ be the union of their relative boundaries: a finite union of $(d-2)$-dimensional polytopes, closed and
$\sigma$-null. A point $Q\in\partial\Omega\setminus Z$ lies in the relative interior of some $P_i$, so
$H_i\cap B(Q,\varepsilon)\subset P_i\subset\partial\Omega$ for small $\varepsilon$, and Lemma 1.5 makes $Q$ flat, hence a
$C^1$ point.

**(b)** Zhu–Zhuge [ZZ, §1]: $\Omega$ is Lipschitz with uniform $r_0,L$, i.e. for each $x_0\in\partial\Omega$, after a rigid
motion, $B_{r_0}(x_0)\cap\Omega=B_{r_0}(x_0)\cap\{x_d>\phi(x')\}$ with $\operatorname{Lip}\phi\le L$. Definition 1.1 adds a
continuous nondecreasing $\omega$ with $\omega(0+)=0$ such that, for each $x_0$, the rigid motion ($x_0\mapsto0$) can be
chosen with $\phi(0)=0$ and $\phi(x')\ge-|x'|\omega(|x'|)$ for $|x'|<r_0$.

*Claim: the hypothesis of S2 holds with $A=\partial\Omega$ and $\eta=\omega|_{(0,r_0)}$.* Let $y\in\partial\Omega$ be a point
where $\nu(y)$ exists, and work in the frame of Definition 1.1 at $y$ (so $y=0$), with graph function $\phi_y$.
- First, $\phi_y$ is differentiable at $0$. The tangent plane $T$ at $y$ is not vertical in this frame: if $T=\{x\cdot m=0\}$
  with $m\perp e_d$, then the graph points $(tm',\phi_y(tm'))$ would be at distance $t$ from $T$, not $o(t)$. Being a
  non-vertical plane, $T=\{x_d=P_0\cdot x'\}$ and $|\phi_y(x')-P_0\cdot x'|=o(|x'|)$.
- Next, $P_0=0$: from $P_0\cdot x'+o(|x'|)\ge-|x'|\omega(|x'|)$, take $x'=-tP_0$. So $T=\{x_d=0\}$ and $\nu(y)=-e_d$,
  because $\Omega$ lies above the graph.
- Finally, for $z\in\partial\Omega\cap B(y,r_0)$ we have $z=(z',\phi_y(z'))$ with $|z'|\le|z|<r_0$. Since $t\mapsto t\omega(t)$ is
  nondecreasing, $(y-z)\cdot\nu(y)=z_d=\phi_y(z')\ge-|z'|\omega(|z'|)\ge-|y-z|\,\omega(|y-z|)$.

So for every $z\in\partial\Omega$ and every $y\in\partial\Omega\cap B(z,r_0)$ at which $\nu$ exists (that is, $\sigma$-a.e.
$y$), the inequality of S2 holds. S2 gives $\sigma(K_\tau)=0$ for all $\tau>0$.

**(c)** $\varphi=\psi_1-\psi_2+\chi$ on a convex open $V'$, with $\psi_i$ convex and $\chi\in C^1(V')$; $\varphi$ is locally
Lipschitz.

*Lemma 5.1.* Let $\psi$ be convex on $V'$ and differentiable at $z'$ with gradient $p$, and let
$\varpi(t)=\sup_{0<|k|\le t}|\psi(z'+k)-\psi(z')-p\cdot k|/|k|$. If $B'(z',2s)\subset V'$, $|y'-z'|=s$ and
$q\in\partial\psi(y')$, then $|q-p|\le3\varpi(2s)$.

*Proof.* For $s=0$, $q=p$. For $s>0$ and a unit vector $e$: $s\,q\cdot e\le\psi(y'+se)-\psi(y')=s\,p\cdot e+\mathcal R(y'+se)-\mathcal R(y')$,
where $|\mathcal R(y'+se)|\le2s\varpi(2s)$ and $|\mathcal R(y')|\le s\varpi(s)$. Take $e=(q-p)/|q-p|$. $\square$

At a.e. $z'\in V'$ both $\psi_i$ are differentiable (Rademacher). At a.e. $y'$ near $z'$, $\nabla\psi_i(y')\in\partial\psi_i(y')$,
so for a.e. $y'\in B'(z',s)$
$$|\nabla\varphi(y')-\nabla\varphi(z')|\le3\varpi_1(2s)+3\varpi_2(2s)+\sup_{B'(z',s)}|\nabla\chi-\nabla\chi(z')|\to0.$$
Lemma 1.3 gives $(z',\varphi(z'))\notin K_\tau$ for all $\tau$. So $\sigma(U\cap K_\tau)=0$.
*Exteriors of convex bodies.* If $K$ is a convex body and $\Omega=\mathbb R^d\setminus K$ (connected for $d\ge2$), then near
$p\in\partial K$, in a frame whose $e_d$ points out of $K$, $K=\{y_d\le g(y')\}$ with $g$ concave. So $\Omega$ lies above the
graph of $-\psi_2$ with $\psi_2=-g$ convex, which is case (c) with $\psi_1=\chi=0$.

**(d)** $\varphi=\max(f_1,\dots,f_m)$ with $f_i\in C^1(V')$ (the min case is the same, using $f_i\ge\varphi$). Let
$I(x')=\{i:f_i(x')=\varphi(x')\}$. The set
$\mathcal Z=\bigcup_{i<j}\{f_i=f_j,\ \nabla f_i\neq\nabla f_j\}$ is null: each piece is locally a $C^1$ hypersurface by the
implicit function theorem. Let $z'\notin\mathcal Z$. All $\nabla f_i(z')$, $i\in I(z')$, are equal; call the common value $p$.
By continuity $I(y')\subset I(z')$ for $y'$ near $z'$. If $\varphi$ is differentiable at $y'$ and $i\in I(y')$, then
$\varphi-f_i\ge0$ attains its minimum at $y'$, so $\nabla\varphi(y')=\nabla f_i(y')$. Hence for a.e. $y'\in B'(z',s)$,
$|\nabla\varphi(y')-p|\le\max_{i\in I(z')}\sup_{B'(z',s)}|\nabla f_i-\nabla f_i(z')|\to0$. Lemma 1.3 gives
$(z',\varphi(z'))\notin K_\tau$ for all $\tau$, so $\sigma(U\cap K_\tau)=0$.

This proves S3 in all four cases. $\square$

---

## 6. Proof of S4 (without Tolsa's theorem)

Let $F=H\cap W\subset\partial\Omega\cap U$, with $H$ a hyperplane and $W$ open, and $\sigma(E\cap F)>0$. Assume (H0) and (G).

*Step 1 (localization).* For $Q\in F$ choose $\varepsilon$ with $B(Q,\varepsilon)\subset W$. Lemma 1.5 gives $r_Q$ with
$\partial\Omega\cap B(Q,r_Q)=H\cap B(Q,r_Q)\subset F\subset U$, and with $\Omega\cap B(Q,r_Q)$ a half-ball. By Lindelöf
choose $Q$ with $\sigma(E\cap B(Q,r_Q))>0$. Coordinates: $Q=0$, $H=\{x_d=0\}$, $B=B(0,r)$, $r=r_Q$,
$\Omega\cap B=B^+=B\cap\{x_d>0\}$.

*Step 2 (odd reflection).* By (H0), $h\in C(B^+\cup(B\cap H))$ and $h=0$ on $B\cap H$. By the Schwarz reflection principle
[ABR, Ch. 4], $V(x',x_d)=h(x',x_d)$ ($x_d>0$), $V=0$ ($x_d=0$), $V(x',x_d)=-h(x',-x_d)$ ($x_d<0$) is harmonic in $B$, hence
real-analytic.

*Step 3.* For $q\in E\cap B\cap H$, the points $q+te_d$ ($t>0$ small) satisfy $\operatorname{dist}(q+te_d,\partial\Omega)=t$,
so they lie in every $\Gamma_\alpha(q)$. By (G), $\nabla V(q)=\lim_{t\downarrow0}\nabla h(q+te_d)=0$. So the real-analytic
function $w(x')=\partial_dV(x',0)$ on the disc $B'(0,r)$ vanishes on a set of positive $(d-1)$-dimensional measure.

*Step 4.* The zero set of a real-analytic function on a connected open subset of $\mathbb R^{d-1}$ that is not identically
zero has measure zero [Mit]; for $d=2$ this is the identity theorem, because a set of positive length has an accumulation
point. Hence $\partial_dV(\cdot,0)\equiv0$ on $B'(0,r)$.

*Step 5 (second reflection).* $g:=\partial_dV$ is harmonic in $B$, even in $x_d$ (because $V$ is odd), and $g=0$ on
$B\cap H$. The Schwarz reflection principle applied to $g|_{B^+}$ gives a harmonic $g_{\rm odd}$ on $B$ with
$g_{\rm odd}=g$ on $B^+$. By unique continuation $g_{\rm odd}=g$ on $B$. For $x_d<0$ this gives
$g(x',x_d)=-g(x',-x_d)=-g(x',x_d)$, so $g=0$ on $B^-$, and hence $g\equiv0$ on $B$. Then
$V(x',x_d)=V(x',0)=0$ on $B$ (vertical segments stay in $B$). So $h=0$ on $\Omega\cap B$, and $h\equiv0$ on the connected
set $\Omega$. $\square$

*Use for polyhedral domains.* If $\Omega$ is polyhedral and $\sigma(E)>0$, then, with $Z$ as in §5(a),
$\sigma(E\setminus Z)>0$. Write $U=\partial\Omega\cap O$ with $O$ open. Since $E\setminus Z\subset\bigcup_i\operatorname{relint}P_i$,
some relatively open face piece $F=(\operatorname{relint}P_i\setminus Z)\cap O\subset\partial\Omega\cap U$ has
$\sigma(E\cap F)>0$, and S4 applies. (Under (H0′), Lemma 2.2 first gives (H0); Lemma 2.2 does not use Tolsa's theorem either.)

---

## References

- [Tol] X. Tolsa, *Unique continuation at the boundary for harmonic functions in $C^1$ domains and Lipschitz domains with
  small constant*, Comm. Pure Appl. Math. 76 (2023); arXiv:2004.10721 (Theorem 1.1; Appendix A, Theorem A.1).
- [ZZ] J. Zhu, J. Zhuge, *Nodal sets of Dirichlet eigenfunctions in quasiconvex Lipschitz domains*, Adv. Math. (2026);
  arXiv:2303.02046 (definition of Lipschitz domain and Definition 1.1 in §1; Appendix A.1).
- [Cai] Y. Cai, *Unique continuation at the boundary for divergence form elliptic equations on quasiconvex domains*,
  J. Math. Phys. (2025), DOI 10.1063/5.0227056; arXiv:2405.05044.
- [AEK] V. Adolfsson, L. Escauriaza, C. Kenig, *Convex domains and unique continuation at the boundary*, Rev. Mat.
  Iberoam. 11 (1995), 513–525.
- [Da77] B. E. J. Dahlberg, *Estimates of harmonic measure*, Arch. Rational Mech. Anal. 65 (1977), 275–288.
- [Da79] B. E. J. Dahlberg, *On the Poisson integral for Lipschitz and $C^1$-domains*, Studia Math. 66 (1979), 13–24.
- [HW68] R. A. Hunt, R. L. Wheeden, *On the boundary values of harmonic functions*, Trans. Amer. Math. Soc. 132 (1968),
  307–322.
- [HW70] R. A. Hunt, R. L. Wheeden, *Positive harmonic functions on Lipschitz domains*, Trans. Amer. Math. Soc. 147 (1970),
  507–527.
- [ABR] S. Axler, P. Bourdon, W. Ramey, *Harmonic Function Theory*, 2nd ed., Graduate Texts in Math. 137, 2001
  (Schwarz reflection principle, Ch. 4).
- [Mit] B. S. Mityagin, *The zero set of a real analytic function*, Math. Notes 107 (2020), 529–530; arXiv:1512.07276.
