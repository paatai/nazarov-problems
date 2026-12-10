# Constructor B (second pass) — N082: a lower bound for the local scale factor λ_δ, and a negative answer to Problem prob:lip

Task (`targets/THIRD_PASS_CANDIDATES.md`, B1). In the setting of subsection subsec:firstproof of
`paper/bilipschitz-factorization/main.tex` (cited below as [P]), prove
$\lambda_\delta=\delta^{-1}\max_{|z-z^*|\le\delta}|h_\delta(z)-h_\delta(z^*)|\ge c_0>0$ uniformly in $N\ge2$, $\gamma$ and small
$\delta$; by Remark rem:missing of [P] this answers Problem prob:lip of [P] negatively.

## Summary of results

Tags: **[proved]** = complete proof in this file (unaudited), using only the cited facts of §0, which are stated there with their
hypotheses (the lemmas of [P] among them were audited, `AUDIT.md`); **[numerical]** = evidence only, never proof. No claim below is
[conditional] or [failed].

- **Theorem 1 (lower bound for λ_δ)** **[proved]**. Let $\lambda\in\mathbb R\setminus\{0\}$, let $\varphi$ be *any* positive
  solution of $\Delta\varphi+\lambda\varphi=0$ in $\mathbb D$ with $0<\inf\varphi\le\sup\varphi<\infty$ (for instance the solution
  of NPS Lemma 3.3), let $z^*\in\mathbb D$ and $s>0$ with $D(z^*,s)\subset\mathbb D$. There are $\delta_0>0$ and $c_0>0$, given by
  explicit formulas (4.1)–(4.3) in terms of $\lambda$, $k_\varphi=\sup_{\mathbb D}|m|$, $s$ and $G=\max_{\overline{D(z^*,s/2)}}|\nabla\varphi|/\varphi$,
  such that for **every** $N\ge1$, every $\alpha\in\mathbb R$ (equivalently every $\gamma$) and every $0<\delta<\delta_0$, the NPS map
  $h_\delta$ of $F_\delta=\operatorname{Re}\sum_{j=1}^N\frac{e^{i\alpha}}j\delta^{-j}\mathcal E_j$ satisfies $\lambda_\delta\ge c_0$.
  The hypothesis $|Dh_\delta|\le L$ of Remark rem:missing is **not needed**, $\delta_0$ does not depend on $N$ or $\gamma$, and
  $\varphi(z^*)\ne1$ is not needed.
- **Theorem 2 (the one-sided bound fails for the NPS map)** **[proved; uses the audited lemmas holo, distortion, blowup and
  Theorem C of [P] and the standard facts of §0]**.
  In the setting of Theorem 1 with $\varphi(z^*)\ne1$: for every $L<\infty$ there are $N$, $\alpha$ and $\delta_i\to0$ such that
  $|Dh_{\delta_i}|\le L$ a.e. on $D(z^*,s)$ **fails**. This is Remark rem:missing of [P], written out in full; non-degeneracy of
  the renormalized blow-ups is obtained from Hurwitz's theorem instead of a normal-family theorem.
- **Corollary 3 (Problem prob:lip)** **[proved; uses the same cited lemmas and NPS Lemma 3.3]**. The answer to Problem prob:lip of [P] is **negative**: for every
  $0<|\lambda|<\varepsilon_0$, with $q\equiv\lambda$ and $\varphi$ the solution of NPS Lemma 3.3,
  $\sup_F\|Dh_F\|_{L^\infty(\frac12\mathbb D)}=\infty$, the supremum over solutions $F$ with $F/\varphi$ non-constant.
  So the NPS construction does not give the one-sided bound (Lip) of [P], which would have sufficed to remove the double
  logarithm. (Lip) itself, (BL) and (C¹) remain open: they allow other $\varphi$, other amplitudes, and (Lip) allows any
  $\varphi\in[c_*,C_*]$.
- **Lemma M (radial modulus estimate)** **[proved]**, Lemma C (the Beltrami coefficient near $z^*$, uniformly in $N$)
  **[proved]**, Proposition P (Dini comparison with the model map of Proposition E(a)) **[proved]**.
- **Evidence** **[numerical]**, §6. The Lemma C ratio is $\le0.7$ for all $N\le1000$. For the blow-up coefficient, an FFT computation
  of the scale-invariant analogue of $\lambda_\delta$ is flat in the scale and in $N\le128$, while $|\partial_z\Phi(1)|$ moves like
  $N^{-b}$. A pole-phase contrast, whose large-scale model is not bi-Lipschitz, drifts at exactly the predicted rate.

**Mechanism.** At distances $C_1\delta\le|z-z^*|\le r_1$ the derivative $u_z$ equals a constant times $(z-z^*)^{N-1}(1+\eta)$, where
$|\eta|\le a(\delta/r+r)$ with $a$ independent of $N$. The reason is that the coefficients $p_j=e^{i\alpha}/j$ make the lower-order
terms a geometric series in $\delta/(z-z^*)$. Compose $h_\delta$ with the inverse of the exact model
$h_0(z)=(z-z^*)\bigl(1+b\,(\overline{z-z^*}/(z-z^*))^N\bigr)^{1/N}$ of Proposition E(a), $b=m(z^*)e^{-2i\alpha}$. The map
$\tilde h=h_\delta\circ h_0^{-1}$ then has Beltrami coefficient $\le\epsilon(|w|)$ with $\int\epsilon(t)\,dt/t\le\frac12$ over the
good range of scales (a Dini sum over dyadic scales). Lemma M, a length–area argument along radial segments with error term
$\int(K_{\tilde h}-1)\,dt/t$, converts this into "the scale factor at scale $\delta$ is at least a fixed fraction of the scale factor at
scale $r_1$". The latter is $\ge16^{-K}r_1^{K-1}$ by Mori's theorem. The inner structure of $F_\delta$ at scale $\delta$ (the ring with a
gap) is never used. This is why the bound is uniform in $N$, while the pointwise derivatives of the blow-ups at $0$ and $1$ differ by
factors $\approx N^{\pm c\beta}$ (Theorem C of [P]).

## 0. Setting, notation and cited facts

**Setting (S).** $\lambda\in\mathbb R\setminus\{0\}$; $\varphi>0$ solves $\Delta\varphi+\lambda\varphi=0$ in $\mathbb D$, with
$0<\inf_{\mathbb D}\varphi\le\sup_{\mathbb D}\varphi<\infty$; $m=\frac{1-\varphi^2}{1+\varphi^2}$, $k_\varphi=\sup_{\mathbb D}|m|<1$,
$K=\frac{1+k_\varphi}{1-k_\varphi}$; $z^*\in\mathbb D$, $s>0$, $D(z^*,s)\subset\mathbb D$ (so $s\le1$), $s_0:=s/2$;
$\beta:=|m(z^*)|\le k_\varphi$. For $N\ge1$, $\alpha\in\mathbb R$, $0<\delta\le1$:
$$p_j=\frac{e^{i\alpha}}{j},\qquad F_\delta=\operatorname{Re}\sum_{j=1}^Np_j\,\delta^{-j}\mathcal E_j,\qquad
\mathcal E_j(z)=\zeta^jE_j(|\zeta|^2),\quad \zeta:=z-z^*,$$
with $E_j$ as in [P, (eq:helmholtz)]. This is $F_\delta$ of [P, Lemma blowup] for $P(\zeta)=e^{i\alpha}\sum_{j=1}^N\zeta^j/j$, the
polynomial of subsec:firstproof. There $\alpha$ is tied to $\gamma$ by $\operatorname{sgn}(m(z^*))e^{-2i\alpha}=e^{i\gamma}$, so
uniformity in $\alpha$ is uniformity in $\gamma$. Further $u_\delta=F_\delta/\varphi$, $\mu_{F_\delta}=m\,\overline{\partial_zu_\delta}/\partial_zu_\delta$, and
$h_\delta$ is the NPS map of $F_\delta$ [P, Definition def:nps]: the $K$-qc homeomorphism of $\mathbb D$ onto $\mathbb D$ with
$h_\delta(0)=0$ and $\mu_{h_\delta}=\mu_{F_\delta}$ a.e. It is unique up to a rotation, which changes neither $\lambda_\delta$ nor
$|Dh_\delta|$. We put
$$b:=m(z^*)\,e^{-2i\alpha}\quad(|b|=\beta),\qquad \Lambda:=\tfrac{|\lambda|}4e^{|\lambda|/4},\qquad
G:=\max_{\overline{D(z^*,s_0)}}\frac{|\nabla\varphi|}{\varphi}<\infty .$$
$G$ is finite because $\varphi$ is smooth and positive on the compact set $\overline{D(z^*,s_0)}\subset\mathbb D$.

Notation: $\mu_f=f_{\bar z}/f_z$, $|Df|=|f_z|+|f_{\bar z}|$, $J_f=|f_z|^2-|f_{\bar z}|^2$,
$K_f=\frac{1+|\mu_f|}{1-|\mu_f|}$ (pointwise dilatation), $A(w_0;r_1,r_2)=\{r_1<|w-w_0|<r_2\}$, $L_b=\frac{1+|b|}{1-|b|}$.

**Cited facts.**
- (S1)–(S6) of [P, §2.1], the lemmas distortion, holomorphic dependence (holo) and blow-up of [P], Theorem C of [P]
  ($B_D\nu_N(1)=1-H_N$ for every disc $D\supset Z(G_N)\cup\{1\}$), and Proposition E(a) of [P]. These were audited, with fixes,
  in `AUDIT.md`.
- (Q1) Quasiconformal maps [Ahlfors, *Lectures on qc mappings*, Ch. II; Lehto–Virtanen (LV), Ch. III–IV]. A qc homeomorphism $f$
  of a domain is ACL and differentiable a.e., $J_f>0$ a.e., $|f_{\bar z}|\le k|f_z|$ a.e. with $k<1$, and for every Borel
  $g\ge0$ and measurable $E$, $\iint_Eg(f(z))J_f(z)\,dA(z)=\iint_{f(E)}g\,dA$ (from (S6) for indicator functions, then by
  monotone approximation). Compositions of qc maps are qc. If $\psi$ is conformal and injective on a domain, then $f\circ\psi$ is
  qc, hence ACL in the coordinates of the domain of $\psi$.
- (Q2) Composition of Beltrami coefficients. If $g=f\circ h$ with $f,h$ qc, then a.e.
  $\mu_f\circ h=\frac{\mu_g-\mu_h}{1-\overline{\mu_h}\mu_g}\cdot\frac{h_z}{\overline{h_z}}$, hence
  $|\mu_f\circ h|=\bigl|\frac{\mu_g-\mu_h}{1-\overline{\mu_h}\mu_g}\bigr|\le\frac{|\mu_g|+|\mu_h|}{1+|\mu_g||\mu_h|}$
  [Ahlfors, Ch. I.C]. (Derivation: the chain rule gives $\mu_g=\frac{\mu_h+X}{1+\overline{\mu_h}X}$ with
  $X=(\mu_f\circ h)\,\overline{h_z}/h_z$; solve for $X$. A.e. in $w$ and a.e. in $z$ agree because qc maps preserve null sets.)
- (Q3) Mori [P, (S6)]: a $K$-qc homeomorphism $h$ of $\mathbb D$ onto $\mathbb D$ with $h(0)=0$ satisfies
  $|h(z_1)-h(z_2)|\ge16^{-K}|z_1-z_2|^K$ for $z_1,z_2\in\mathbb D$.
- (Q4) Hurwitz: a locally uniform limit of injective holomorphic functions on a domain is injective or constant. Arzelà–Ascoli.
  A continuous $W^{1,1}_{\rm loc}$ function with $|Df|\le L$ a.e. on a convex open set is $L$-Lipschitz there.

## 1. Lemma M: a radial modulus estimate

**Lemma M** [proved]. Let $0<\rho_1<\rho_2$, and let $f$ be a qc homeomorphism of a domain $\Omega\supset\overline{D(0,\rho_2)}$ onto
a domain. Let $\kappa:(\rho_1,\rho_2)\to[1,\infty)$ be measurable with $K_f(w)\le\kappa(|w|)$ for a.e. $w\in A(0;\rho_1,\rho_2)$, and put
$$d_1:=\max_{|w|\le\rho_1}|f(w)-f(0)|,\qquad d_2:=\min_{|w|=\rho_2}|f(w)-f(0)| .$$
Then
$$\log\frac{d_2}{d_1}\ \le\ \int_{\rho_1}^{\rho_2}\kappa(t)\,\frac{dt}t . \tag{1.1}$$

*Proof.* If $d_2\le d_1$ there is nothing to prove, since the right side is $\ge\log(\rho_2/\rho_1)>0$. Let $d_2>d_1$ and
$I:=\int_{\rho_1}^{\rho_2}\kappa\,dt/t$; we may assume $I<\infty$. Put $w_0=f(0)$, $A'=A(w_0;d_1,d_2)$ and
$\rho(w')=|w'-w_0|^{-1}\mathbf 1_{A'}(w')$.

*(i) Rays.* $\exp$ is conformal and injective on each strip $S_y=\{x+iy':\ |y'-y|<\pi\}$, and $f$ is qc on a neighbourhood of
$\overline{A(0;\rho_1,\rho_2)}$. By (Q1), $f\circ\exp$ is ACL on $\{\log\rho_1-\epsilon<x<\log\rho_2+\epsilon\}\cap S_y$. Hence for a.e.
$\theta$ the curve $\sigma_\theta(t)=f(te^{i\theta})$, $t\in[\rho_1,\rho_2]$, is absolutely continuous. By (Q1) and Fubini in polar
coordinates, for a.e. $\theta$ and a.e. $t$: $f$ is differentiable at $te^{i\theta}$, $K_f(te^{i\theta})\le\kappa(t)$, and
$$|\sigma_\theta'(t)|=|e^{i\theta}f_z+e^{-i\theta}f_{\bar z}|\le|f_z|+|f_{\bar z}|,\qquad(|f_z|+|f_{\bar z}|)^2=K_f\,J_f .$$
(If $J_f=0$ at such a point then $f_z=f_{\bar z}=0$, because $|f_{\bar z}|\le k|f_z|$, and both sides vanish.)

*(ii) Each ray image crosses $A'$.* Fix such a $\theta$ and let $\phi(t)=|\sigma_\theta(t)-w_0|$, which is absolutely continuous with
$|\phi'|\le|\sigma_\theta'|$. We have $\phi(\rho_1)\le d_1$, since $\rho_1e^{i\theta}\in\overline{D(0,\rho_1)}$, and $\phi(\rho_2)\ge d_2$. Let
$t_0=\max\{t\le\rho_2:\phi(t)\le d_1\}$ and $t_1=\min\{t\ge t_0:\phi(t)\ge d_2\}$. On $(t_0,t_1)$, $d_1<\phi<d_2$, so
$$\log\frac{d_2}{d_1}=\int_{t_0}^{t_1}\frac{\phi'(t)}{\phi(t)}\,dt\le\int_{\rho_1}^{\rho_2}\rho(\sigma_\theta(t))\,|\sigma_\theta'(t)|\,dt
\le\int_{\rho_1}^{\rho_2}\rho(f(te^{i\theta}))\sqrt{K_fJ_f}\,(te^{i\theta})\,dt .$$

*(iii) Cauchy–Schwarz.* Write the integrand as $\bigl(\rho(f)\sqrt{J_f\,t}\bigr)\cdot\bigl(\sqrt{K_f/t}\bigr)$:
$$\Bigl(\log\frac{d_2}{d_1}\Bigr)^2\le\int_{\rho_1}^{\rho_2}\rho(f(te^{i\theta}))^2J_f(te^{i\theta})\,t\,dt\cdot\int_{\rho_1}^{\rho_2}\kappa(t)\frac{dt}t .$$
Integrating over $\theta\in[0,2\pi)$ and using (Q1) with $g=\rho^2$:
$$\frac{2\pi}{I}\Bigl(\log\frac{d_2}{d_1}\Bigr)^2\le\iint_{A(0;\rho_1,\rho_2)}\rho(f)^2J_f\,dA=\iint_{f(A(0;\rho_1,\rho_2))}\rho^2\,dA
\le\iint_{A'}\frac{dA(w')}{|w'-w_0|^2}=2\pi\log\frac{d_2}{d_1}.$$
Dividing by $2\pi\log(d_2/d_1)>0$ gives (1.1). $\square$

*Remarks.* (a) For $\kappa\equiv K$, (1.1) is the familiar distortion $d_1\ge d_2(\rho_1/\rho_2)^K$. With
$\kappa(t)=1+4\epsilon(t)$ it loses only $e^{-4\int\epsilon\,dt/t}$. This first-order (Dini) loss is what replaces the factor
$1+O(|\mu|^2)$ per scale discussed in NOTE §5: here the coefficient itself is small after composition with the model, so a
first-order loss is affordable. (b) Only the *upper* bound on the modulus of the image ring is used, which is why radial
curves suffice.

## 2. Lemma C: the Beltrami coefficient near $z^*$, uniformly in $N$

Constants (all independent of $N$, $\alpha$, $\delta$):
$$a:=4+24G,\qquad A:=G+4a,\qquad C_1:=\max\Bigl\{4a,\ \frac{4A}{1-k_\varphi^2}\Bigr\},\qquad
r_1:=\min\Bigl\{s_0,\ \frac1{1+3\Lambda},\ \frac1{4a},\ \frac{1-k_\varphi^2}{4A}\Bigr\}. \tag{2.1}$$

**Lemma C** [proved]. Let $N\ge1$, $\alpha\in\mathbb R$, $\delta>0$, and let $z$ satisfy $C_1\delta\le r:=|z-z^*|\le r_1$. Then
$\partial_zu_\delta(z)\ne0$ and, with $\zeta=z-z^*$,
$$\Bigl|\mu_{F_\delta}(z)-b\Bigl(\frac{\bar\zeta}{\zeta}\Bigr)^{N-1}\Bigr|\le A\Bigl(\frac\delta r+r\Bigr)\le\frac{1-k_\varphi^2}2 . \tag{2.2}$$
In particular $u_\delta$ is not constant whenever $C_1\delta<r_1$, so $h_\delta$ is defined.

*Proof.* On the range of $r$: $x:=r/\delta\ge C_1\ge16$; $r\le r_1\le s_0\le\frac12$, so $t=r^2\le1$; $3\Lambda r\le\frac{3\Lambda}{1+3\Lambda}<1$, hence
$3\Lambda r^2\le r$ and $\Lambda r^2\le1$; and $a(\frac\delta r+r)\le a(\frac1{4a}+\frac1{4a})=\frac12$. By [P, Lemma helmholtz] with $T=t=r^2\le1$,
$|E_j(r^2)-1|\le\Lambda r^2$ and $|E_j'(r^2)|\le\Lambda$ for every $j\ge0$. (Directly: $\frac{j!}{k!(j+k)!}\le\frac1{k!}$, so
$|E_j(t)-1|\le\sum_{k\ge1}\frac{(|\lambda|t/4)^k}{k!}\le\frac{|\lambda|t}4e^{|\lambda|t/4}$ and $|E_j'(t)|\le\frac{|\lambda|}4\sum_{k\ge1}\frac{(|\lambda|t/4)^{k-1}}{(k-1)!}=\frac{|\lambda|}4e^{|\lambda|t/4}$.)
The $E_j$ are real ($\lambda$ is real).

*Step 1 (the derivative of $F_\delta$).* $\partial_z\mathcal E_j=j\zeta^{j-1}E_j+\zeta^j\bar\zeta E_j'$ and
$\partial_z\overline{\mathcal E_j}=\bar\zeta^{j+1}E_j'$, all evaluated at $|\zeta|^2$. Since $F_\delta=\frac12\sum_j\delta^{-j}(p_j\mathcal E_j+\bar p_j\overline{\mathcal E_j})$
and $j\,p_j=e^{i\alpha}$ for every $j$,
$$2\partial_zF_\delta=\sum_{j=1}^N\delta^{-j}\bigl[p_j(j\zeta^{j-1}E_j+\zeta^j\bar\zeta E_j')+\bar p_j\bar\zeta^{j+1}E_j'\bigr]
=e^{i\alpha}\delta^{-N}\zeta^{N-1}(1+\mathcal R),$$
$$\mathcal R=(E_N-1)+\frac{|\zeta|^2E_N'}N+e^{-2i\alpha}\frac{\bar\zeta^{N+1}E_N'}{N\zeta^{N-1}}
+\sum_{j=1}^{N-1}\Bigl(\frac\delta\zeta\Bigr)^{N-j}\Bigl[E_j+\frac{|\zeta|^2E_j'}j+e^{-2i\alpha}\frac{\bar\zeta^{j+1}E_j'}{j\,\zeta^{j-1}}\Bigr].$$
(Divide the $j$-th term by $e^{i\alpha}\delta^{-N}\zeta^{N-1}$ and use $p_j/e^{i\alpha}=1/j$, $\bar p_j/e^{i\alpha}=e^{-2i\alpha}/j$.) Hence
$$|\mathcal R|\le3\Lambda r^2+(1+3\Lambda r^2)\sum_{k=1}^{N-1}\Bigl(\frac\delta r\Bigr)^k\le r+2\cdot\frac{2\delta}r\le4\Bigl(\frac\delta r+r\Bigr)\le\frac12,$$
using $\sum_{k\ge1}y^k\le2y$ for $0\le y\le\frac12$. **No constant depends on $N$**: the $j$-th lower-order term is
$(\delta/\zeta)^{N-j}$ times $1+O(\Lambda r^2)$, because $j|p_j|=N|p_N|$.

*Step 2 ($F_\delta$ itself).* $|F_\delta|\le\sum_{j=1}^N\frac1j\delta^{-j}r^j(1+\Lambda r^2)\le2\sum_{j=1}^N\frac{x^j}j$. Since $\frac1{N-k}\le\frac{k+1}N$ for
$0\le k\le N-1$ (equivalent to $k(k+1)\le kN$),
$$\sum_{j=1}^N\frac{x^j}j=\sum_{k=0}^{N-1}\frac{x^{N-k}}{N-k}\le\frac{x^N}N\sum_{k\ge0}(k+1)x^{-k}=\frac{x^N}{N(1-1/x)^2}\le\frac{4x^N}N .$$
So $|F_\delta|\le8x^N/N$. By Step 1, $|\partial_zF_\delta|\ge\frac12\delta^{-N}r^{N-1}\cdot\frac12=\frac{x^N}{4r}$. Hence $|F_\delta|/|\partial_zF_\delta|\le32r/N$.

*Step 3 ($u_\delta=F_\delta/\varphi$).* $\partial_zu_\delta=\frac{\partial_zF_\delta}\varphi(1-\mathcal S)$ with
$\mathcal S=\frac{F_\delta\,\partial_z\varphi}{\varphi\,\partial_zF_\delta}$. Since $|\partial_z\varphi|=\frac12|\nabla\varphi|$,
$|\mathcal S|\le\frac{32r}N\cdot\frac G2\le16Gr$. Thus
$$\partial_zu_\delta=\frac{e^{i\alpha}\delta^{-N}\zeta^{N-1}}{2\varphi}\,(1+\eta),\qquad 1+\eta=(1+\mathcal R)(1-\mathcal S),$$
$$|\eta|\le|\mathcal R|+|\mathcal S|(1+|\mathcal R|)\le4\Bigl(\frac\delta r+r\Bigr)+24Gr\le a\Bigl(\frac\delta r+r\Bigr)\le\frac12 .$$
In particular $\partial_zu_\delta(z)\ne0$.

*Step 4 (the phase).* $\frac{\overline{\partial_zu_\delta}}{\partial_zu_\delta}=e^{-2i\alpha}\bigl(\frac{\bar\zeta}\zeta\bigr)^{N-1}\frac{1+\bar\eta}{1+\eta}$, and
$\bigl|\frac{1+\bar\eta}{1+\eta}-1\bigr|=\frac{2|\operatorname{Im}\eta|}{|1+\eta|}\le\frac{2|\eta|}{1-|\eta|}\le4|\eta|$.

*Step 5.* $m$ is real, so $\mu_{F_\delta}(z)-b(\bar\zeta/\zeta)^{N-1}=e^{-2i\alpha}(\bar\zeta/\zeta)^{N-1}\bigl[m(z)\frac{1+\bar\eta}{1+\eta}-m(z^*)\bigr]$. From
$\nabla m=-\frac{4\varphi}{(1+\varphi^2)^2}\nabla\varphi$ and $4\varphi^2\le(1+\varphi^2)^2$ we get $|\nabla m|\le|\nabla\varphi|/\varphi\le G$ on the convex
disc $D(z^*,s_0)$, so $|m(z)-m(z^*)|\le Gr$. With $|m|\le1$:
$$\Bigl|\mu_{F_\delta}(z)-b\Bigl(\frac{\bar\zeta}\zeta\Bigr)^{N-1}\Bigr|\le Gr+4a\Bigl(\frac\delta r+r\Bigr)\le A\Bigl(\frac\delta r+r\Bigr).$$
Finally $A(\frac\delta r+r)\le A(\frac1{C_1}+r_1)\le A\cdot\frac{2(1-k_\varphi^2)}{4A}=\frac{1-k_\varphi^2}2$. $\square$

## 3. Proposition P: comparison with the model map

**Model map** [cited: [P, Proposition E(a)] and its proof]. For $n\ge1$ and $|b|<1$, $h^{(n,b)}(\zeta)=\zeta(1+b(\bar\zeta/\zeta)^n)^{1/n}$
is a homeomorphism of $\mathbb C$, smooth off $0$, with $\mu=b(\bar\zeta/\zeta)^{n-1}$, and $|h^{(n,b)}(\zeta)|=|\zeta||1+b(\bar\zeta/\zeta)^n|^{1/n}$.
(Directly, with the principal branch of the root: $H:=(h^{(n,b)})^n=\zeta^n+b\bar\zeta^n$ has $\mu_H=b(\bar\zeta/\zeta)^{n-1}$, and off $0$ the map
$h^{(n,b)}$ is a local holomorphic branch of $H^{1/n}$, so it has the same coefficient. It is positively homogeneous,
$h^{(n,b)}(t\omega)=t\,h^{(n,b)}(\omega)$ for $t>0$, $|\omega|=1$, and $\theta\mapsto\arg h^{(n,b)}(e^{i\theta})=\theta+\frac1n\operatorname{Arg}(1+q)$,
$q=be^{-2in\theta}$, has derivative $2\operatorname{Re}\frac1{1+q}-1>0$ because $|q|<1$, with total increase $2\pi$. So it maps the unit
circle injectively onto a star-shaped Jordan curve and $\mathbb C$ homeomorphically onto $\mathbb C$. As a homeomorphism that is smooth off
one point with $|\mu|=|b|$, it is $L_b$-qc.) So
$$(1-|b|)|\zeta|\le|h^{(n,b)}(\zeta)|\le(1+|b|)|\zeta| . \tag{3.1}$$

**Proposition P** [proved]. Let $h$ be a $K$-qc homeomorphism of $\mathbb D$ onto $\mathbb D$ with $h(0)=0$ and $\|\mu_h\|_\infty\le k<1$.
Let $z^*\in\mathbb D$, $n\ge1$, $|b|\le k$, and let $\delta,r_1>0$, $C\ge1$, $A'\ge0$ satisfy
$\overline{D(z^*,r_1)}\subset\mathbb D$, $(1+|b|)C\delta<(1-|b|)r_1$ and $\frac{A'}{1-k|b|}(C^{-1}+r_1)\le\frac12$. Suppose that
$$\Bigl|\mu_h(z)-b\Bigl(\frac{\overline{z-z^*}}{z-z^*}\Bigr)^{n-1}\Bigr|\le A'\Bigl(\frac\delta{|z-z^*|}+|z-z^*|\Bigr)\quad\text{for a.e. }z\text{ with }C\delta\le|z-z^*|\le r_1 . \tag{3.2}$$
Then, with $K'=K\,L_b$,
$$\frac1\delta\max_{|z-z^*|\le\delta}|h(z)-h(z^*)|\ \ge\ e^{-2}\,16^{-K}\Bigl(\frac{1-|b|}{1+|b|}\Bigr)^{K}r_1^{K-1}\Bigl(\frac{1-|b|}{(1+|b|)C}\Bigr)^{K'-1}. \tag{3.3}$$

*Proof.* Let $h_0(z)=h^{(n,b)}(z-z^*)$, a homeomorphism of $\mathbb C$ with $h_0(z^*)=0$. By (3.1),
$h_0(\mathbb C\setminus D(z^*,\rho))\subset\{|w|\ge(1-|b|)\rho\}$, so $h_0(D(z^*,\rho))\supset D(0,(1-|b|)\rho)$. Let $\tilde h:=h\circ h_0^{-1}$ on
$h_0(\mathbb D)$, a qc homeomorphism onto $\mathbb D$ with $\tilde h(0)=h(z^*)$. Define
$$\rho_1:=(1-|b|)\delta,\qquad t_a:=(1+|b|)C\delta,\qquad \rho_2:=(1-|b|)r_1,$$
so $\rho_1<t_a<\rho_2$ and $\overline{D(0,\rho_2)}\subset h_0(\mathbb D)$; the last because $h_0^{-1}(\overline{D(0,\rho_2)})\subset\overline{D(z^*,r_1)}\subset\mathbb D$
by (3.1).

*Dilatation of $\tilde h$.* By (Q2), a.e. on $h_0(\mathbb D)$,
$|\mu_{\tilde h}(h_0(z))|=\bigl|\frac{\mu_h(z)-\mu_{h_0}(z)}{1-\overline{\mu_{h_0}(z)}\mu_h(z)}\bigr|$. Two bounds follow.
- Everywhere: $|\mu_{\tilde h}|\le\frac{k+|b|}{1+k|b|}$, i.e. $K_{\tilde h}\le\frac{(1+k)(1+|b|)}{(1-k)(1-|b|)}=K'$.
- If $t_a\le|w|\le\rho_2$: $z=h_0^{-1}(w)$ has $r=|z-z^*|\in[\frac{|w|}{1+|b|},\frac{|w|}{1-|b|}]\subset[C\delta,r_1]$ by (3.1). By (3.2),
  $|\mu_{\tilde h}(w)|\le\epsilon(|w|)$ with
  $$\epsilon(t):=\frac{A'}{1-k|b|}\Bigl(\frac{(1+|b|)\delta}t+\frac t{1-|b|}\Bigr)\le\frac{A'}{1-k|b|}\Bigl(\frac1C+r_1\Bigr)\le\frac12 .$$
  Hence $K_{\tilde h}(w)\le\frac{1+\epsilon}{1-\epsilon}\le1+4\epsilon(|w|)$.

*Lemma M* with $f=\tilde h$, $\kappa=K'$ on $(\rho_1,t_a)$ and $\kappa=1+4\epsilon$ on $[t_a,\rho_2)$. Since
$$\int_{t_a}^{\rho_2}\epsilon(t)\frac{dt}t\le\frac{A'}{1-k|b|}\Bigl(\frac{(1+|b|)\delta}{t_a}+\frac{\rho_2}{1-|b|}\Bigr)=\frac{A'}{1-k|b|}\Bigl(\frac1C+r_1\Bigr)\le\frac12,$$
it gives
$$\log\frac{d_2}{d_1}\le K'\log\frac{t_a}{\rho_1}+\log\frac{\rho_2}{t_a}+2=\log\frac{\rho_2}{\rho_1}+(K'-1)\log\frac{t_a}{\rho_1}+2,$$
i.e. $\frac{d_1}{\rho_1}\ge e^{-2}\bigl(\frac{\rho_1}{t_a}\bigr)^{K'-1}\frac{d_2}{\rho_2}$, where $d_1=\max_{|w|\le\rho_1}|\tilde h(w)-\tilde h(0)|$ and
$d_2=\min_{|w|=\rho_2}|\tilde h(w)-\tilde h(0)|$.

*Top scale (Mori).* If $|w|=\rho_2$ then $z=h_0^{-1}(w)\in\mathbb D$ has $|z-z^*|\ge\rho_2/(1+|b|)$ by (3.1), so by (Q3)
$|\tilde h(w)-\tilde h(0)|=|h(z)-h(z^*)|\ge16^{-K}(\rho_2/(1+|b|))^K$. Hence $\frac{d_2}{\rho_2}\ge16^{-K}(1+|b|)^{-K}\rho_2^{K-1}$.

*Bottom scale.* If $|w|\le\rho_1$ then $|h_0^{-1}(w)-z^*|\le\rho_1/(1-|b|)=\delta$ by (3.1), so
$d_1\le\max_{|z-z^*|\le\delta}|h(z)-h(z^*)|$. Combining,
$$\frac1\delta\max_{|z-z^*|\le\delta}|h(z)-h(z^*)|\ge(1-|b|)\frac{d_1}{\rho_1}\ge(1-|b|)\,e^{-2}\Bigl(\frac{1-|b|}{(1+|b|)C}\Bigr)^{K'-1}16^{-K}(1+|b|)^{-K}\bigl((1-|b|)r_1\bigr)^{K-1},$$
which is (3.3). $\square$

## 4. Theorem 1 and its proof

**Theorem 1** [proved]. Assume (S), and let $a,A,C_1,r_1$ be as in (2.1). Put
$$\delta_0:=\frac{(1-k_\varphi)\,r_1}{(1+k_\varphi)\,C_1}, \tag{4.1}$$
$$c_0:=e^{-2}\,16^{-K}\Bigl(\frac{1-k_\varphi}{1+k_\varphi}\Bigr)^{K}r_1^{K-1}\Bigl(\frac{1-k_\varphi}{(1+k_\varphi)C_1}\Bigr)^{K^2-1},\qquad K=\frac{1+k_\varphi}{1-k_\varphi}. \tag{4.2}$$
Then for every $N\ge1$, every $\alpha\in\mathbb R$ and every $0<\delta<\delta_0$, the function $F_\delta/\varphi$ is non-constant and the NPS
map $h_\delta$ of $F_\delta$ satisfies
$$\lambda_\delta=\frac1\delta\max_{|z-z^*|\le\delta}|h_\delta(z)-h_\delta(z^*)|\ \ge\ c_0 . \tag{4.3}$$
$c_0$ and $\delta_0$ depend only on $\lambda$ (through $\Lambda$), $k_\varphi$, $s$ and $G$. They do not depend on $N$, $\alpha$ (or $\gamma$),
$\delta$, or on any Lipschitz bound for $h_\delta$.

*Proof.* Apply Proposition P to $h=h_\delta$, with $k=k_\varphi$, $n=N$, $b=m(z^*)e^{-2i\alpha}$ (so $|b|=\beta\le k_\varphi$), $C=C_1$,
$A'=A$ and $r_1$ from (2.1). We check the hypotheses.
- $h_\delta$ is a $K$-qc self-map of $\mathbb D$ fixing $0$, with $\|\mu_{h_\delta}\|_\infty\le k_\varphi$.
- $\overline{D(z^*,r_1)}\subset\overline{D(z^*,s/2)}\subset\mathbb D$.
- $(1+\beta)C_1\delta<(1+k_\varphi)C_1\delta_0=(1-k_\varphi)r_1\le(1-\beta)r_1$.
- $\frac{A}{1-k_\varphi\beta}(C_1^{-1}+r_1)\le\frac{A}{1-k_\varphi^2}\cdot\frac{2(1-k_\varphi^2)}{4A}=\frac12$.
- (3.2) holds by Lemma C, since $\mu_{h_\delta}=\mu_{F_\delta}$ a.e.

The right side of (3.3) is nonincreasing in $|b|\in[0,k_\varphi]$, because each factor is. So it is $\ge c_0$, using $K'=KL_\beta\le K^2$
and $\frac{1-k_\varphi}{(1+k_\varphi)C_1}<1$. Non-constancy of $F_\delta/\varphi$ is part of Lemma C. $\square$

*Remarks.* (a) The constants are crude, for instance $K^2$ in place of $KL_\beta$; only their independence of $N$, $\gamma$ and $\delta$
matters. (b) For the NPS solution with $q\equiv\lambda$, $|\lambda|\le\varepsilon_0$: $k_\varphi=O(|\lambda|)$, $G=O(|\lambda|)$
[constructor A, Lemma 1.1(c)], $\Lambda=O(|\lambda|)$. Then $a=4+O(|\lambda|)$, $A=16+O(|\lambda|)$, $C_1=64+O(|\lambda|)$,
$r_1=\min(s/2,\frac1{64})+O(|\lambda|)$, $K=1+O(|\lambda|)$, and $c_0\to e^{-2}/16\approx0.0085$ as $\lambda\to0$ (the exponents
$K-1$ and $K^2-1$ tend to $0$). (c) The proof never looks
at $|z-z^*|<C_1\delta$, where the ring with a gap lives; only the qc bound $K'$ is used there, over the fixed ratio of scales
$t_a/\rho_1=(1+\beta)C_1/(1-\beta)$.

## 5. Theorem 2: the deduction of Remark rem:missing, written out

**Theorem 2** [proved; uses the cited lemmas of [P], §0]. Assume (S) with $\varphi(z^*)\ne1$, so $\beta\in(0,1)$, and let $L<\infty$. There
are $N\ge2$, $\alpha\in\mathbb R$ and $\delta_i\to0$ such that for each $i$, $|Dh_{\delta_i}|\le L$ a.e. on $D(z^*,s)$ fails.
Quantitatively, any $N$ with
$$H_N-1>\frac2\beta\max\{M_1,1\},\qquad M_1:=\log\frac L{c_0(1+\beta)}+C_{K_\beta}+\log\bigl(\kappa e^{5\kappa}(4+2C(\beta,4))\bigr) \tag{5.1}$$
works. Here $K_\beta=\frac{1+\beta}{1-\beta}$, $C_{K_\beta}$ is the constant of [P, Lemma distortion], $\kappa=1+C_{K_\beta}/4$, and
$C(\beta,4)$ is the constant of [P, (S3)] (with $|\Phi^\mu(z)-z|\le C(\beta,4)$ when $\|\mu\|_\infty\le\beta$ and $\mu=0$ off $D(0,4)$).
$M_1$ does not depend on $N$ or $\alpha$.

*Proof.* Fix $N$ with (5.1). For $|b|<1$ let $\Phi_b$ be the principal solution of $\partial_{\bar z}\Phi=b\,\nu_N\mathbf 1_{D(0,4)}\partial_z\Phi$
[P, (S1)], where $\nu_N=\overline{G_N}/G_N$. By [P, Lemma holo(c)], applied with $\nu=\nu_N\mathbf 1_{D(0,4)}$, which is real-analytic in
$D(1,\sin(\pi/N))$, the function $b\mapsto\partial_z\Phi_b(1)$ is holomorphic and zero-free in $|b|<1$, equals $1$ at $b=0$, and has
derivative $B_{D(0,4)}\nu_N(1)=1-H_N$ at $b=0$ [P, Theorem C]. Let $f_1(b)=\log\partial_z\Phi_b(1)$ with $f_1(0)=0$; then
$f_1'(0)=1-H_N$.

Suppose, for contradiction, that for every $\alpha$ there is $\delta_\alpha>0$ with $|Dh_\delta|\le L$ a.e. on $D(z^*,s)$ for all
$0<\delta<\delta_\alpha$. Fix $\gamma\in\mathbb R$, put $b=\beta e^{i\gamma}$, and choose $\alpha$ with $m(z^*)e^{-2i\alpha}=b$ (possible
since $m(z^*)=\pm\beta$). Take $\delta_i\to0$ with $\delta_i<\min(\delta_\alpha,\delta_0,s/8)$.

*(a) Renormalized blow-ups.* $\tilde H_i(\zeta):=(\lambda_{\delta_i}\delta_i)^{-1}\bigl(h_{\delta_i}(z^*+\delta_i\zeta)-h_{\delta_i}(z^*)\bigr)$, $\zeta\in D(0,s/\delta_i)$.
Each $\tilde H_i$ is a qc homeomorphism onto a domain, with $\tilde H_i(0)=0$, $\max_{|\zeta|\le1}|\tilde H_i(\zeta)|=1$ (definition of
$\lambda_\delta$), and $\mu_{\tilde H_i}(\zeta)=\mu_{F_{\delta_i}}(z^*+\delta_i\zeta)$ a.e., with $|\mu_{\tilde H_i}|\le k_\varphi$. By (Q4), $h_{\delta_i}$ is
$L$-Lipschitz on the convex set $D(z^*,s)$, so $\tilde H_i$ is $L/\lambda_{\delta_i}$-Lipschitz, hence $L/c_0$-Lipschitz by
**Theorem 1**. By Arzelà–Ascoli and a diagonal argument, a subsequence (not relabelled) converges locally uniformly on $\mathbb C$
to an $L/c_0$-Lipschitz map $\tilde H$ with $\tilde H(0)=0$ and $\max_{|\zeta|\le1}|\tilde H(\zeta)|=1$.

*(b) Limit coefficient.* By [P, Lemma blowup(a)], for every $\zeta\notin Z(G_N)$,
$\mu_{F_{\delta_i}}(z^*+\delta_i\zeta)\to m(z^*)\overline{P'(\zeta)}/P'(\zeta)=m(z^*)e^{-2i\alpha}\nu_N(\zeta)=b\nu_N(\zeta)$. So
$\mu_{\tilde H_i}\mathbf 1_{D(0,4)}\to b\nu_N\mathbf 1_{D(0,4)}$ a.e.

*(c) Structure of the limit (Hurwitz).* Let $\Phi^{(i)}$ be the principal solution for $\mu_{\tilde H_i}\mathbf 1_{D(0,4)}$. By (S2),
$g_i:=\tilde H_i\circ(\Phi^{(i)})^{-1}$ is holomorphic and injective on $\Phi^{(i)}(D(0,4))$. By (S4), $\Phi^{(i)}\to\Phi_b$ and
$(\Phi^{(i)})^{-1}\to\Phi_b^{-1}$ locally uniformly. Let $Q$ be a compact subset of $\Omega_b:=\Phi_b(D(0,4))$. Then $\Phi_b^{-1}(Q)\subset\overline{D(0,4-2\epsilon)}$
for some $\epsilon>0$, and for large $i$, $(\Phi^{(i)})^{-1}(Q)\subset\overline{D(0,4-\epsilon)}$, so $Q\subset\Phi^{(i)}(D(0,4))$. On $Q$,
$$|g_i-\tilde H\circ\Phi_b^{-1}|\le\tfrac L{c_0}\,|(\Phi^{(i)})^{-1}-\Phi_b^{-1}|+\sup_{\overline{D(0,4)}}|\tilde H_i-\tilde H|\to0 .$$
So $g_i\to g:=\tilde H\circ\Phi_b^{-1}$ locally uniformly on $\Omega_b$, and $g$ is holomorphic. By Hurwitz (Q4), $g$ is injective or
constant. It is not constant, since $\tilde H=g\circ\Phi_b$ on $D(0,4)$ and $\tilde H$ is not constant on $\overline{\mathbb D}$. Hence
$g$ is conformal on $\Omega_b$ and $\tilde H=g\circ\Phi_b$ on $D(0,4)$.

*(d) Lower bound for $|g'(\Phi_b(0))|$.* Let $w_0=\Phi_b(0)$, $d(w)=\operatorname{dist}(w,\partial\Omega_b)$, $d_0=d(w_0)$. Since $\Phi_b$ is a
homeomorphism of $\mathbb C$, $\Phi_b(4)\in\partial\Omega_b$, and by (S3), $d_0\le|\Phi_b(4)-\Phi_b(0)|\le4+2C(\beta,4)$. Pick $|\zeta_1|\le1$
with $|\tilde H(\zeta_1)|=1$ and put $w_1=\Phi_b(\zeta_1)$. As in the proof of [P, Lemma distortion], (S5) for the $K_\beta$-qc map
$\Phi_b|_{D(0,4)}$ gives $k_{\Omega_b}(w_0,w_1)\le c(K_\beta)\max\{\kappa_0,\kappa_0^{1/K_\beta}\}=C_{K_\beta}/4<\kappa$, where
$\kappa_0=\log\frac43\ge k_{D(0,4)}(0,\zeta_1)$. Take a rectifiable curve $\Gamma\subset\Omega_b$ from $w_0$ to $w_1$ with
$\int_\Gamma|dw|/d(w)\le\kappa$. Along $\Gamma$:
- $d$ is $1$-Lipschitz, so $|\log d(w)-\log d(w_0)|\le\kappa$ and $d\le e^\kappa d_0$;
- $|g''/g'|\le4/d$ (Bieberbach, as in [P, Lemma distortion]), so $|g'(w)|\le e^{4\kappa}|g'(w_0)|$;
- the Euclidean length is $\le\max_\Gamma d\cdot\kappa\le\kappa e^\kappa d_0$.

Hence $1=|g(w_1)-g(w_0)|\le e^{4\kappa}|g'(w_0)|\,\kappa e^{\kappa}d_0$, i.e.
$$|g'(\Phi_b(0))|\ge\bigl(\kappa e^{5\kappa}(4+2C(\beta,4))\bigr)^{-1}.$$

*(e) Upper bound for $\log|\partial_z\Phi_b(1)|$.* By [P, Lemma distortion] (with $H=\Phi_b|_{D(0,4)}$, $K_\beta$-qc onto the bounded
domain $\Omega_b$), $|g'(\Phi_b(1))|\ge e^{-C_{K_\beta}}|g'(\Phi_b(0))|$. By [P, Lemma holo(b)], $\Phi_b$ is $C^\infty$ near $1$ with
$\partial_z\Phi_b\ne0$, and $\partial_{\bar z}\Phi_b(1)=b\nu_N(1)\partial_z\Phi_b(1)$ (the equation holds a.e. and both sides are continuous),
with $|b\nu_N(1)|=\beta$. So $\tilde H=g\circ\Phi_b$ is differentiable at $1$ with $|D\tilde H(1)|=(1+\beta)|g'(\Phi_b(1))||\partial_z\Phi_b(1)|$.
This is $\le L/c_0$, because $\tilde H$ is $L/c_0$-Lipschitz. Therefore
$$\operatorname{Re}f_1(\beta e^{i\gamma})=\log|\partial_z\Phi_{\beta e^{i\gamma}}(1)|\le M_1 .$$

*(f) Contradiction.* $\gamma$ was arbitrary, so $\operatorname{Re}f_1\le M_1':=\max\{M_1,1\}$ on $|b|=\beta$, hence on $|b|\le\beta$
(maximum principle for the harmonic function $\operatorname{Re}f_1$). For $M>M_1'$, $\omega(t)=f_1(\beta t)/(2M-f_1(\beta t))$ maps $\mathbb D$
into $\mathbb D$ (as $|f|<|2M-f|\iff\operatorname{Re}f<M$), with $\omega(0)=0$. Schwarz's lemma gives $|\omega'(0)|=\beta|f_1'(0)|/(2M)\le1$; letting
$M\downarrow M_1'$, $H_N-1=|f_1'(0)|\le2M_1'/\beta$, which contradicts (5.1). $\square$

**Corollary 3 (Problem prob:lip)** [proved; uses the cited lemmas of [P], §0, and NPS Lemma 3.3]. Let $\varepsilon_1>0$ and $L<\infty$. Take $q\equiv\lambda$ with
$0<|\lambda|\le\varepsilon_1$, $|\lambda|<\varepsilon_0$, and let $\varphi$ be the solution of NPS Lemma 3.3. Then $1-c_1|\lambda|\le\varphi\le1$, so (S)
holds. $\varphi\not\equiv1$ on $D(0,\frac14)$, since otherwise $\lambda\varphi=-\Delta\varphi=0$ there, so pick $z^*\in D(0,\frac14)$ with
$\varphi(z^*)\ne1$ and $s=\frac14$, so that $D(z^*,s)\subset\frac12\mathbb D$. Theorem 2 gives a solution $F=F_{\delta_i}$ with $F/\varphi$
non-constant such that $|Dh_F|\le L$ a.e. on $\frac12\mathbb D$ fails. So no $\varepsilon_1,L$ as in Problem prob:lip exist: **the answer
is negative**. $\square$

*Scope.* Corollary 3 is about the NPS map $h_F$, normalized as a self-map of $\mathbb D$ fixing $0$. For NPS-type maps $A\circ h_F$ a
one-sided bound can be forced by shrinking $A$, so this normalization is essential. Corollary 3 does not decide (Lip) of [P],
which allows any $\varphi$ with values in $[c_*,C_*]$ and any $K_0$-qc $h$, nor (BL) or (C¹). By Remark rem:single of [P], replacing
$\varphi$ by $\varphi/\varphi(z^*)$ removes the obstruction at $z^*$. The size of the counterexample is $N\approx(L/c_0)^{2/\beta}e^{O(1/\beta)}$;
the scale $\delta$ comes from compactness and is not effective.

## 6. Numerical evidence [numerical]

Everything here is evidence only; nothing above depends on it. Code and outputs are in `code_B/`. The runs used 2 threads at
`nice -n 10` with per-run timeouts, and the outputs are text files of a few kB.

**(N1) Lemma C: uniformity in $N$.** Script `check_lemmaC.py`, output `out_check_lemmaC.txt`. Setting: $z^*=0.3+0.1i$, $s=\frac12$, and
$\varphi=J_0(\sqrt\lambda|z|)$ for $\lambda=0.5$ and $\lambda=3$, or $\varphi=I_0(\sqrt{-\lambda}|z|)/I_0(\sqrt{-\lambda})$ for $\lambda=-0.5$. These are
positive solutions with $\sup\varphi=1$. The parameters are $N\in\{1,2,3,5,10,30,100,300,1000\}$, $\delta\in\{10^{-2},10^{-3},10^{-6}\}$, three
random $\alpha$, and 4000 random points with $\log r$ uniform on $[\log2\delta,\log\frac14]$. At these points
$Q=|\mu_{F_\delta}-b(\bar\zeta/\zeta)^{N-1}|/(\delta/r+r)$ is computed from the exact series of $E_j,E_j'$, with every term divided by
$\delta^{-N}r^{N-1}$ (so there is no overflow). The closed formula of Lemma C, Step 1, agrees with central differences of $F_\delta$ to a
relative error $\le2\cdot10^{-9}$ for $N\le8$.

| $\lambda$ | proved $A$ (2.1) | $\max Q$ over $2\delta\le r\le\frac14$, all $N\le1000$, all $\delta$, all $\alpha$ | spread over $N\ge2$ |
|---|---|---|---|
| $0.5$ | 30.0 | 0.111 | 0.095–0.111 |
| $-0.5$ | 29.5 | 0.243 | 0.208–0.243 |
| $3$ | 110.2 | 0.698 | 0.598–0.698 |

There is no growth in $N$ from $1$ to $1000$. $Q$ stays bounded even on $2\delta\le r\le\frac14$, a much wider range than the proved
range $C_1\delta\le r\le r_1$, and the constants of (2.1) are pessimistic by a factor of $120$–$270$.

**(N2) The scale factor versus the pointwise derivative, for the blow-up coefficient.** Scripts `fft_scale.py`, `run_fft_scan.sh`
and `run_fft_ext.sh`, output `out_fft_scale.txt`. The solver is a periodic spectral (FFT) Beltrami solver adapted from
`code_hostile/fft_beltrami.py`, extended to return the map itself:
- $\sigma=\mu(1+S\sigma)$ by Neumann iteration, to a residual $<10^{-11}$;
- $\Phi=z+\overline{\sigma}_{\rm mean}\,\bar z+\mathcal C_{\rm per}\sigma$, with $\widehat{\mathcal C_{\rm per}\sigma}=2\hat\sigma/(i\xi)$;
- box $[-2R,2R)^2$ with mesh $h=\frac1{64}$, or $h=\frac1{256}$ in the rows marked $*$;
- $\mu=b\,\nu\,\chi_R$, where $\chi_R=1$ on $D(0,R)$ and decreases smoothly to $0$ at $1.25R$.

After the rescaling $z\mapsto z/R$, $\Lambda(R):=\max_{|z|\le1}|\Phi(z)-\Phi(0)|$ is the analogue of $\lambda_\delta$ with $\delta=1/R$: the
inner scale is $1$, the outer scale is $R$, and the map is conformal outside. The proved mechanism predicts that $\Lambda(R)$ is bounded
above and below uniformly in $R$ and $N$, while $|\Phi_z(1)|$ drifts in $N$ (Theorem C of [P]: $\partial_b\log\partial_z\Phi_b(1)|_{b=0}=1-H_N$).

*Blow-up coefficient* $\nu=\nu_N=\overline{G_N}/G_N$:

| $b$ | $N$ | $\Lambda(2)$ | $\Lambda(4)$ | $\Lambda(8)$ | $\Lambda(16)$ | $\Lambda(32)$ | $\lvert\Phi_z(1)\rvert$ |
|---|---|---|---|---|---|---|---|
| $0.3$ | 4 | 1.3591 | 1.3593 | 1.3594 | 1.3594 | | 0.744 |
| $0.3$ | 16 | 1.4444 | 1.4446 | 1.4447 | 1.4447 | 1.4447 | 0.508 |
| $0.3$ | 32 | 1.4428 | 1.4431 | 1.4431 | 1.4431 | | 0.417 |
| $0.3$ | 32* | 1.4550 | 1.4553 | | | | 0.416 |
| $0.3$ | 64* | 1.4562 | 1.4565 | | | | 0.337 |
| $0.3$ | 128* | 1.4580 | 1.4583 | | | | 0.270 |
| $-0.6$ | 4 | 1.5280 | 1.5279 | 1.5279 | 1.5279 | | 2.237 |
| $-0.6$ | 16 | 1.5342 | 1.5340 | 1.5340 | 1.5340 | 1.5340 | 4.977 |
| $-0.6$ | 32 | 1.5376 | 1.5374 | 1.5374 | 1.5374 | | 7.482 |
| $-0.6$ | 32* | 1.5471 | 1.5469 | | | | 7.489 |
| $-0.6$ | 64* | 1.5445 | 1.5443 | | | | 11.30 |
| $-0.6$ | 128* | 1.5435 | 1.5434 | | | | 17.33 |

*Contrast: the pole phase* $\nu=(z-1)/(\bar z-1)$. At large $|z|$ it is also within $O(1/|z|)$ of a model, $z/\bar z$. But that model is
the radial stretch $\zeta|\zeta|^\alpha$ with $\alpha=2b/(1-b)$, the degenerate case $n=0$ of Proposition E(a), and it is not
bi-Lipschitz. The prediction is $\Lambda(2R)/\Lambda(R)\to2^{-\alpha}$.

| $b$ | $\Lambda(2)$ | $\Lambda(4)$ | $\Lambda(8)$ | $\Lambda(16)$ | $\Lambda(32)$ | observed ratios | $2^{-\alpha}$ |
|---|---|---|---|---|---|---|---|
| $0.3$ | 1.2133 | 0.7301 | 0.4042 | 0.2226 | 0.1228 | 0.60, 0.55, 0.55, 0.55 | 0.552 |
| $-0.3$ | 1.6144 | 2.1694 | 2.9566 | 4.0546 | | 1.34, 1.36, 1.37 | 1.377 |

*Model coefficient* $\nu=(\bar z/z)^{N-1}$ (sanity check of the solver). For $N=4$, $b=0.3$, $R=8$ the computed
$\max_{|z|\le\rho}|\Phi(z)-\Phi(0)|/\rho$ is $1.0677$–$1.0680$ for $\frac14\le\rho\le8$, against the exact model value
$\max|h^{(N,b)}|/\rho=(1+|b|)^{1/N}=1.0678$. For $N=16$, $b=-0.6$ it is $1.0277$–$1.0295$ for $1\le\rho\le8$, against $1.0298$. At
$\rho=\frac14$ the $2N$-fold angular oscillation is under-resolved and the value is $1.041$.

*Findings.*
- For the blow-up coefficient, $\Lambda(R)$ changes by at most $3\cdot10^{-4}$ for $2\le R\le32$. It lies in $[1.35,1.55]$ for all
  $4\le N\le128$ and $b\in\{0.3,-0.6\}$. Over the same range, $|\Phi_z(1)|$ changes by a factor of $2.8$ ($b=0.3$) and $7.7$ ($b=-0.6$),
  close to $N^{-b}$: the fitted exponents over $4\le N\le128$ are $-0.29$ and $+0.59$. For $b=0.3$, $N=64$ the first-order prediction
  $e^{b(1-H_N)}=0.325$ is close to the computed $0.337$. So the pointwise derivative degenerates while the scale factor does not, as
  Theorem 1 and its proof predict.
- The pole phase has the same $O(1/|z|)$ error at large scales, and its scale factor drifts at exactly the rate of its model. The
  numerics therefore do detect a drift of the scale factor across scales when there is one. What the proof needs is a bi-Lipschitz
  model at the intermediate scales, here $h^{(N,b)}$.
- Checks. Replacing the box half-width $2R$ by $3R$ changes $\Lambda$ and $|\Phi_z(1)|$ by a relative $<10^{-4}$ ($N=32$, $R=4$). The mesh
  $h=\frac1{64}\to\frac1{128}\to\frac1{256}$ changes $\Lambda$ by $<1\%$ (the maximum over the grid points of $\overline{\mathbb D}$
  converges from below) and $|\Phi_z(1)|$ by $<0.6\%$. The scale invariance makes the periodization error the same for every $R$, so it
  cannot create or hide a drift in $R$. Also $|\overline\sigma_{\rm mean}|\le1.3\cdot10^{-2}$. The grid minimum of
  $|\Phi_z|^2-|\sigma|^2$ is positive in every run; it is small only near the discontinuities of $\nu$ (the zeros of $G_N$, the point
  $z=1$ in the pole case, and $z=0$ for the model).

## 7. Claims ledger

| # | Claim | Tag | Where |
|---|---|---|---|
| B1 | Lemma M (radial modulus estimate, error $\int(\kappa-1)dt/t$) | [proved] | §1 |
| B2 | Lemma C: $\lvert\mu_{F_\delta}-b(\bar\zeta/\zeta)^{N-1}\rvert\le A(\delta/r+r)$ on $C_1\delta\le r\le r_1$, constants independent of $N,\alpha,\delta$ | [proved] | §2 |
| B3 | Proposition P (Dini comparison with the Proposition E(a) model ⇒ lower bound for the scale factor) | [proved] | §3 |
| B4 | Theorem 1: $\lambda_\delta\ge c_0$ for all $N\ge1$, all $\gamma$, all $\delta<\delta_0$; no Lipschitz hypothesis; any $\varphi$ bounded above and below | [proved] | §4 |
| B5 | Theorem 2: for every $L$ the bound $\lvert Dh_\delta\rvert\le L$ on $D(z^*,s)$ fails for some $N,\gamma$ and $\delta_i\to0$ | [proved; uses the audited [P] Lemmas holo, distortion, blowup, Theorem C and (S1)–(S5)] | §5 |
| B6 | Corollary 3: Problem prob:lip has a negative answer | [proved, same] | §5 |
| B7 | (N1) the Lemma C ratio is $\le0.7$ for $N\le1000$, $\delta\ge10^{-6}$ (proved bound $A=30$–$110$), with no growth in $N$ | [numerical] | §6 |
| B8 | (N2) the scale-invariant analogue $\Lambda(R)$ of $\lambda_{1/R}$ for the blow-up coefficient is flat in $R\le32$ and lies in $[1.35,1.55]$ for $N\le128$, while $\lvert\Phi_z(1)\rvert\approx N^{-b}$; the pole-phase contrast drifts at the predicted rate $2^{-\alpha}$ per doubling of $R$ | [numerical] | §6 |

## 8. What is not done / points for the auditor

- Nothing in the chain is conditional on an unproved lemma. The points most worth checking are:
  - the measure-theoretic steps of Lemma M (ACL along rays via $f\circ\exp$, Fubini, change of variables);
  - the uniformity in $N$ in Lemma C, Step 1 (the identity $j|p_j|=1$ and the geometric series) and Step 2 (the bound
    $\sum_{j\le N}x^j/j\le4x^N/N$);
  - in Theorem 2, the use of [P, Lemma holo(b),(c)] at the point $1$ and of Hurwitz in place of a normal-family theorem.
- Open: (Lip), (BL), (C¹) of [P]. The present result only removes the NPS map as a candidate for (Lip).
