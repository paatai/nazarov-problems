# Blind reconstruction — `flotation-continuum`

- **Role:** blind reconstructor. **Level used: 1** (original hypotheses + claimed conclusion only).
- **Sources used in Phase 1:** `targets/ROLES.md`; the paper P144 (`data/pdf/P144.txt`, preprint text `data/pdf/P144_preprint.txt`):
  M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu, V. Yaskin, *Two results on the homothety conjecture for convex bodies of
  flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026) 93–108 (cited below as [P]).
- **Blindness:** no file of `targets/flotation-continuum/` was opened (or listed) before Phase 1 below was complete and written.
  Scratch numerics (sanity checks only, never used in a proof) were run outside the repository.

**Phase 1 outcome: the reconstruction worked.** The claimed theorem is proved below as Theorem C. The proof re-derives the
needed lemmas of [P] §2 and §4 from scratch. It adds three things [P] does not have:

1. joint continuity of the reduced solution and of the bifurcation function in $(s,\alpha)$, obtained from one contraction
   ball that works for every parameter value;
2. a planar connectedness lemma (Whyburn's separation lemma + Poincaré–Miranda);
3. an affine-invariance lemma for the ratio $r$.

The only external facts used are standard: Banach's fixed point theorem, Brouwer's fixed point theorem (through the
Poincaré–Miranda theorem, proved below from Brouwer), and the fact that components and quasi-components coincide in compact
Hausdorff spaces.

**Phase 2 verdict (this line was added only after Phase 1 was complete): `constructor_B.md` is VALID (level 1).** See
"Phase 2" at the end of the file.

---

## 0. Statement

**Fourier coefficients.** For $f\in L^1(\mathbb T)$, $\mathbb T=\mathbb R/2\pi\mathbb Z$, put
$a_0(f)=\frac1{2\pi}\int_0^{2\pi}f$, $a_k(f)=\frac1\pi\int_0^{2\pi}f\cos k\theta\,d\theta$,
$b_k(f)=\frac1\pi\int_0^{2\pi}f\sin k\theta\,d\theta$, and $|\hat f(k)|:=\sqrt{a_k(f)^2+b_k(f)^2}$ for $k\ge1$. This is the
sup norm of the $k$-th component $a_k\cos k\theta+b_k\sin k\theta$; any rotation-invariant norm on that component gives the
same argument.

**The invariant $r$.** For a planar convex body $K$ whose centroid is the origin, $\rho_K$ denotes its radial function and
$$r(K):=\frac{|\hat\rho_K(l)|}{a_0(\rho_K)} .$$

**Theorem C (claimed conclusion, level 1).** Let $l=4k+1\ge5$ and let $\alpha_l=\frac\pi2-\frac{\beta_l}{l}$, where $\beta_l$ is
the unique root in $(0,\frac\pi2)$ of $\cos\beta=\frac l2\sin\frac{2\beta}{l}$. For every $\eta>0$ small enough there are
$s_0>0$, a continuous map $\Phi:[0,s_0]\times[\alpha_l-\eta,\alpha_l+\eta]\to C_l'$ and a continuous function
$E:[0,s_0]\times[\alpha_l-\eta,\alpha_l+\eta]\to\mathbb R$ with the following properties.

1. $\|\Phi(s,\alpha)\|_C\le C_\Phi s^{3/2}$ and $\Phi(0,\alpha)=0$.
2. With $\rho_{s,\alpha}:=1+s\cos l\theta+\Phi(s,\alpha)$, we have
   $F_\alpha(\rho_{s,\alpha}):=\cos\alpha\,\rho_{s,\alpha}-(\rho_{s,\alpha})_{\delta(\alpha)}=E(s,\alpha)\cos l\theta$.
3. $E(s,\alpha_l-\eta)>0>E(s,\alpha_l+\eta)$ for $0<s\le s_0$.
4. *(Solutions.)* If $s>0$ and $E(s,\alpha)=0$, then $\rho_{s,\alpha}$ is the radial function of a convex body $K_{s,\alpha}$
   with $K_{s,\alpha}^{D}=\lambda K_{s,\alpha}$, where $D=\delta(\alpha)/\mathrm{vol}_2(K_{s,\alpha})\in(0,1)$,
   $\lambda=\cos\alpha\in(0,1)$ and $\delta(\alpha)=\alpha-\sin\alpha\cos\alpha$. The body $K_{s,\alpha}$ is not an ellipse
   (and not centrally symmetric).
5. *(Connected set.)* The zero set $\{E=0\}\cap([s_0/2,s_0]\times[\alpha_l-\eta,\alpha_l+\eta])$ contains a connected set
   $\Sigma$ whose projection to the $s$-axis is $[s_0/2,s_0]$. Hence
   $\tilde\Sigma=\{(s,\alpha,\Phi(s,\alpha)):(s,\alpha)\in\Sigma\}\subset\mathbb R\times\mathbb R\times C_l'$ is a connected set of
   solutions of $F_\alpha(1+s\cos l\theta+\varphi)=0$. It lies within distance $\max(s_0,\eta)$ of $(0,\alpha_l,0)$, and
   $\eta$ and $s_0$ can be taken as small as desired.
6. *(The invariant along $\Sigma$.)* On $\Sigma$, $r(K_{s,\alpha})=s/(1+a_0(\Phi(s,\alpha)))$ is continuous, and
   $r(\Sigma)\supset[\tfrac23 s_0,\tfrac45 s_0]$.
7. *(Affine non-equivalence.)* If two such bodies have different values of $r$, they are not affinely equivalent.

Consequently there is a continuum of pairwise affinely non-equivalent, non-elliptic, convex planar bodies $K$ with
$K^D=\lambda K$ for suitable $D\in(0,\frac12)$ and $\lambda\in(0,1)$. Each body has its own $\delta=\delta(\alpha)$. Replacing
$K$ by $tK$ with $t^2\delta(\alpha)=\delta(\alpha_l)$ (which does not change the affine class) makes $\delta$ the same for all of
them, because $(tK)_{t^2\delta}=t\,K_\delta$.

---

## 1. Notation

- $C=C(\mathbb T)$ carries the norm $\|f\|=\max|f|$. The space $C_l$ consists of the even, $\frac{2\pi}l$-periodic functions in
  $C$, and $C_l'=\{f\in C_l:a_l(f)=0\}$. The spaces $L^2_l$ and $(L^2_l)'$ are defined in the same way. Every element of
  $(L^2_l)'$ is $\sum_{k\in\Lambda_l}c_k\cos k\theta$, where $\Lambda_l=\{0\}\cup\{ml:m\ge2\}$.
- $Pf=f-a_l(f)\cos l\theta$. Since $|a_l(f)|\le\frac1\pi\|f\|\int_0^{2\pi}|\cos l\theta|=\frac4\pi\|f\|$, we have
  $\|P\|_{C\to C}\le1+\frac4\pi<3$. Moreover $P(C_l)=C_l'$.
- $e(\theta)=(\cos\theta,\sin\theta)$, $W^{\pm}(\theta,t)$ are the two half-planes cut off by the line
  $\langle x,e(\theta)\rangle=t$, and $B$ is the unit disk. For continuous $\rho>0$ on $\mathbb T$ put
  $K[\rho]=\{re(\theta):0\le r\le\rho(\theta)\}$. This is a star-shaped body with radial function $\rho$.
- $A_K(\theta,t)=\mathrm{vol}_2(K\cap W^+(\theta,t))$, and
  $\ell_K(\theta,u)=\mathcal H^1(K\cap\{\langle x,e(\theta)\rangle=u\})$. By Fubini, $A_K(\theta,t)=\int_t^\infty\ell_K(\theta,u)\,du$.
- $\sigma(u)=\arccos u-u\sqrt{1-u^2}$ for $u\in[-1,1]$ is the area of $B\cap W^+(\theta,u)$, so
  $\mathrm{vol}_2(RB\cap W^+(\theta,t))=R^2\sigma(t/R)$. Put $\delta(\alpha)=\sigma(\cos\alpha)=\alpha-\sin\alpha\cos\alpha$;
  then $\delta'(\alpha)=2\sin^2\alpha$.
- Suppose that for every $\theta$ the equation $A_K(\theta,t)=\delta$ has exactly one solution $t_K(\theta)$. Then
  $K_\delta:=\bigcap_\theta W^-(\theta,t_K(\theta))$, and $\rho_\delta=\rho_{K,\delta}$ denotes its radial function. With
  $D=\delta/\mathrm{vol}_2K$ this is exactly the body $K^D$ of [P].
- $T_\alpha f(\theta)=\frac1{2\sin\alpha}\int_{\theta-\alpha}^{\theta+\alpha}f$. Then
  $T_\alpha\cos k\theta=\frac{\sin k\alpha}{k\sin\alpha}\cos k\theta$ for $k\ge1$ and $T_\alpha1=\frac{\alpha}{\sin\alpha}$. Put
  $\mu_k(\alpha)=\cos\alpha-\frac{\sin k\alpha}{k\sin\alpha}$, $\mu_0(\alpha)=\cos\alpha-\frac\alpha{\sin\alpha}$,
  $F_\alpha(\rho)=\cos\alpha\,\rho-\rho_{\delta(\alpha)}$ and $dF_\alpha=\cos\alpha\,\mathrm{Id}-T_\alpha$.
- Bounds on $T_\alpha$: $\|T_\alpha\|_{C\to C}\le\alpha/\sin\alpha$. For $f\in L^2(\mathbb T)$, $T_\alpha f$ is continuous and
  $\|T_\alpha f\|_C\le\frac{\sqrt{2\alpha}}{2\sin\alpha}\|f\|_{L^2(\mathbb T)}$ (Cauchy–Schwarz on a window of length
  $2\alpha<2\pi$). $T_\alpha$ preserves evenness, $\frac{2\pi}l$-periodicity, and each frequency, because it is convolution with
  an even kernel.

---

## 2. Quasi-differentiability of $\rho\mapsto\rho_\delta$ (re-check of [P, Claim 2.1, Lemma 2.3])

**Proposition 2.1.** Let $J\subset(0,\frac\pi2)$ be compact. There are $\gamma\in(0,\frac14]$ and $L\ge1$, depending only on
$J$, with the following property. Take $\alpha\in J$, $\delta=\delta(\alpha)$, $0<\Gamma\le\gamma$, and continuous
$\rho_1,\rho_2$ with $\|\rho_j-1\|\le\Gamma$. Write $K_j=K[\rho_j]$ and $\Delta=\rho_1-\rho_2$. Then:

- **(a)** For each $\theta$, the equation $A_{K_j}(\theta,t)=\delta$ has exactly one solution $t_j(\theta)$, and
  $|t_j(\theta)-\cos\alpha|\le L\Gamma$.
- **(b)** $\|t_1-t_2-T_\alpha\Delta\|\le L\Gamma\|\Delta\|$.
- **(c)** $K_{j,\delta}$ is a convex body with $(\cos\alpha-L\Gamma)B\subset K_{j,\delta}\subset(\cos\alpha+L\Gamma)B$. Its radial
  function is continuous and equals $\rho_{j,\delta}(\theta)=\inf\{t_j(\theta')/\cos(\theta'-\theta):\cos(\theta'-\theta)>0\}$.
- **(d)** $\|\rho_{1,\delta}-\rho_{2,\delta}-T_\alpha\Delta\|\le L\sqrt\Gamma\,\|\Delta\|$.
- **(e)** For $\rho\equiv1$: $t\equiv\cos\alpha$ and $\rho_\delta\equiv\cos\alpha$.

*Proof.* Let $a_*=\min J$ and $a^*=\max J$. The constants $L_0,L_1,\dots$ depend only on $J$.

**Step 1 (comparison disks).** For $0\le\Gamma\le\frac14$ let
$t_\pm=t_\pm(\Gamma,\alpha)=(1\pm\Gamma)\,\sigma^{-1}\!\big(\delta(\alpha)/(1\pm\Gamma)^2\big)$. This is the level at which
$(1\pm\Gamma)B$ has a cap of area $\delta$. The function $\sigma:[-1,1]\to[0,\pi]$ is a smooth decreasing bijection with
$\sigma'(u)=-2\sqrt{1-u^2}$, so $\sigma^{-1}$ is smooth on $(0,\pi)$. The argument $\delta(\alpha)/(1\pm\Gamma)^2$ stays in
$[\frac{16}{25}\delta(a_*),\frac{16}{9}\delta(a^*)]\subset(0,\pi)$, because $\delta(a^*)<\frac\pi2$. So $t_\pm$ is smooth on
$[0,\frac14]\times J$ and equals $\cos\alpha$ at $\Gamma=0$. Hence $|t_\pm-\cos\alpha|\le L_0\Gamma$.

Put $I_\Gamma=[\cos\alpha-L_0\Gamma,\cos\alpha+L_0\Gamma]$. Choose $\gamma$ so small that $I_\Gamma\subset(0,1-\Gamma)$ for
$\Gamma\le\gamma$; this is possible since $0<\cos a^*\le\cos\alpha\le\cos a_*<1$.

**Step 2 (part (a)).** Let $K=K[\rho]$ with $\|\rho-1\|\le\Gamma$. Then $(1-\Gamma)B\subset K\subset(1+\Gamma)B$, so
$$2\sqrt{(1-\Gamma)^2-u^2}\le\ell_K(\theta,u)\le2\sqrt{(1+\Gamma)^2-u^2}\quad(|u|<1-\Gamma)$$
and $A_{(1-\Gamma)B}\le A_K\le A_{(1+\Gamma)B}$.

- $A_K(\theta,\cdot)$ is continuous and non-increasing, and strictly decreasing on $(-(1-\Gamma),1-\Gamma)$.
- $A_K(\theta,t_-)\ge\delta\ge A_K(\theta,t_+)$, so a solution exists.
- Every solution $t$ satisfies $t\ge t_-$. Otherwise $A_K(\theta,t)\ge A_{(1-\Gamma)B}(\theta,t)>\delta$, since
  $A_{(1-\Gamma)B}(\theta,\cdot)$ is strictly decreasing on $(-(1-\Gamma),1-\Gamma)\ni t_-$ and equals
  $\pi(1-\Gamma)^2>\delta$ to the left of it.
- Every solution satisfies $t\le t_+$. Otherwise $A_K(\theta,t)\le A_{(1+\Gamma)B}(\theta,t)<\delta$.
- So all solutions lie in $I_\Gamma$, where $A_K(\theta,\cdot)$ is strictly decreasing. Hence the solution is unique.

**Step 3 (rate in $t$).** The map $(\Gamma,u)\mapsto2\sqrt{(1\pm\Gamma)^2-u^2}$ is smooth near $\{0\}\times\{\cos\alpha\}$
($\alpha\in J$), with value $2\sin\alpha\ge2\sin a_*$ there. Hence $|\ell_K(\theta,u)-2\sin\alpha|\le L_1\Gamma$ for
$u\in I_\Gamma$. Therefore, for $t,t'\in I_\Gamma$,
$$A_K(\theta,t)-A_K(\theta,t')=(t'-t)\,\bar\ell,\qquad |\bar\ell-2\sin\alpha|\le L_1\Gamma .$$

**Step 4 (areas at a fixed level).** Let $C_\alpha(\theta)=\{x:\angle(x,e(\theta))\le\alpha\}$. For any $K$,
$$A_K(\theta,t)=\mathrm{vol}(K\cap C_\alpha)+\mathrm{vol}(K\cap(W^+\setminus C_\alpha))-\mathrm{vol}(K\cap(C_\alpha\setminus W^+)).$$
Subtracting this identity for $K_1$ and $K_2$ and using
$|\mathrm{vol}(K_1\cap X)-\mathrm{vol}(K_2\cap X)|\le\mathrm{vol}((K_1\triangle K_2)\cap X)$ gives
$$\big|A_{K_1}(\theta,t)-A_{K_2}(\theta,t)-[\mathrm{vol}(K_1\cap C_\alpha)-\mathrm{vol}(K_2\cap C_\alpha)]\big|
\le\mathrm{vol}\big((K_1\triangle K_2)\cap(W^+(\theta,t)\triangle C_\alpha(\theta))\big).$$

*First term.* $\mathrm{vol}(K_1\cap C_\alpha)-\mathrm{vol}(K_2\cap C_\alpha)=\frac12\int_{\theta-\alpha}^{\theta+\alpha}(\rho_1^2-\rho_2^2)
=\int_{\theta-\alpha}^{\theta+\alpha}\Delta+\frac12\int_{\theta-\alpha}^{\theta+\alpha}\Delta(\rho_1+\rho_2-2)$. The last term
is at most $2\alpha\Gamma\|\Delta\|$ in absolute value.

*Second term.* Up to a null set, $K_1\triangle K_2=\{re(\tau):\min\rho_j(\tau)<r\le\max\rho_j(\tau)\}$, so its points have
$1-\Gamma<r\le1+\Gamma$. Take $t\in I_\Gamma$ and a point $re(\tau)$ of $K_1\triangle K_2$, with $\tau-\theta$ taken in
$(-\pi,\pi]$.

- If the point lies in $W^+\setminus C_\alpha$, then $|\tau-\theta|>\alpha$ and
  $\cos(\tau-\theta)\ge t/r\ge(\cos\alpha-L_0\Gamma)/(1+\Gamma)=:\cos\alpha_+$.
- If it lies in $C_\alpha\setminus W^+$, then $|\tau-\theta|\le\alpha$ and
  $\cos(\tau-\theta)<t/r\le(\cos\alpha+L_0\Gamma)/(1-\Gamma)=:\cos\alpha_-$. This number is $<1$ by the choice of $\gamma$.

So only directions with $\alpha_-<|\tau-\theta|\le\alpha_+$ contribute. Since $\arccos$ is Lipschitz on compact subsets of
$(-1,1)$, $\alpha_+-\alpha_-\le L_2\Gamma$. Hence the second term is at most
$\int_{\alpha_-<|\tau-\theta|\le\alpha_+}\frac12|\rho_1^2-\rho_2^2|\le(1+\Gamma)\,2L_2\Gamma\,\|\Delta\|$.

Altogether, for $t\in I_\Gamma$:
$$\Big|A_{K_1}(\theta,t)-A_{K_2}(\theta,t)-\int_{\theta-\alpha}^{\theta+\alpha}\Delta\Big|\le L_3\Gamma\|\Delta\|. \tag{2.1}$$

**Step 5 (part (b)).** Let $t_j=t_j(\theta)\in I_\Gamma$ and $D(\theta)=\int_{\theta-\alpha}^{\theta+\alpha}\Delta$, so
$|D|\le2\alpha\|\Delta\|$. By Step 3 and (2.1),
$$(t_1-t_2)\bar\ell=A_{K_1}(\theta,t_2)-A_{K_1}(\theta,t_1)=A_{K_1}(\theta,t_2)-A_{K_2}(\theta,t_2)=D(\theta)+e_1,\qquad
|e_1|\le L_3\Gamma\|\Delta\|.$$
With $\bar\ell\ge\sin\alpha$ (small $\gamma$),
$$\Big|t_1-t_2-\frac{D}{2\sin\alpha}\Big|\le\frac{|e_1|}{\bar\ell}+|D|\,\Big|\frac1{\bar\ell}-\frac1{2\sin\alpha}\Big|
\le L_4\Gamma\|\Delta\| .$$

**Step 6 (parts (c), (d), (e)).** Put $t_\pm^*=\cos\alpha\pm L_0\Gamma$. By (a), $t_-^*\le t_j(\theta')\le t_+^*$ for every
$\theta'$.

- *(c)* $K_{j,\delta}$ is an intersection of closed half-planes, contains $t_-^*B$ and is contained in $t_+^*B$. It is
  therefore a convex body with $0$ in its interior, and its radial function is continuous. A point $re(\theta)$ lies in
  $W^-(\theta',t)$ iff $r\cos(\theta-\theta')\le t$, which gives the inf formula.
- *Localizing the inf.* If $0<\cos(\theta'-\theta)\le t_-^*/t_+^*$, then
  $t_j(\theta')/\cos(\theta'-\theta)\ge t_+^*\ge t_j(\theta)$. So the infimum can be taken over $|\theta'-\theta|\le\omega$,
  where $\cos\omega=t_-^*/t_+^*\ge1-L_5\Gamma$. Since $1-\cos\omega\ge2\omega^2/\pi^2$, this gives $\omega\le L_6\sqrt\Gamma$.
- *(d)* Given $\varepsilon>0$, pick $\theta'$ with $|\theta'-\theta|\le\omega$ and
  $t_2(\theta')/\cos(\theta'-\theta)\le\rho_{2,\delta}(\theta)+\varepsilon$. Then
  $\rho_{1,\delta}(\theta)-\rho_{2,\delta}(\theta)\le(t_1(\theta')-t_2(\theta'))/\cos(\theta'-\theta)+\varepsilon$. Three facts
  bound this:
  - $|T_\alpha\Delta(\theta')-T_\alpha\Delta(\theta)|\le\frac{|\theta'-\theta|}{\sin\alpha}\|\Delta\|$;
  - $1\le1/\cos(\theta'-\theta)\le t_+^*/t_-^*\le1+L_5'\Gamma$;
  - $|t_1-t_2|\le(\frac\alpha{\sin\alpha}+L_4\Gamma)\|\Delta\|$ by (b).

  Together with (b) they give
  $\rho_{1,\delta}(\theta)-\rho_{2,\delta}(\theta)\le T_\alpha\Delta(\theta)+L_7\sqrt\Gamma\|\Delta\|+\varepsilon$. Let
  $\varepsilon\to0$ and exchange the indices.
- *(e)* The cap $B\cap W^+(\theta,\cos\alpha)$ has area $\delta(\alpha)$. So $t\equiv\cos\alpha$, and the inf formula gives
  $\rho_\delta\equiv\cos\alpha$.

Take $L=\max(L_0,\dots,L_7)$. $\square$

**Comparison with [P].** [P, Lemma 2.3] proves a finer pointwise bound, with an $L^1$ term and the local term
$Q_{L\sqrt\Gamma}$. Since $Q_\sigma|f|\le4\sigma\|f\|$, it implies (d). This is the only form used in [P] §4. I checked
[P, Claim 2.1] (including the bound $|t_\pm-\cos\alpha|<\pi\Gamma(1+\Gamma)/(2\sin\alpha)$), the elementary inequality
"$ax-b|x|\le y+z\Rightarrow x\le\frac ya+\frac{2b}{a^2}|y|+\frac2az$" (which needs the trivial case $ax\le y$ treated
separately), and the localization $|\theta-\theta'|\le L\sqrt\Gamma$. All are correct. My Steps 1–6 are an independent
derivation of the sup-norm form.

---

## 3. The map $F_\alpha$ on $C_l$

**Lemma 3.1 (symmetry).** Suppose $U\in O(2)$, $UK=K$, and $t_K$ is uniquely defined. Then $UK_\delta=K_\delta$. Consequently,
if $\rho\in C_l$ and $\|\rho-1\|\le\gamma$, then $\rho_{\delta(\alpha)}\in C_l$.

*Proof.* $UW^\pm(\theta,t)=W^\pm(U\theta,t)$, where $U\theta$ is the angle of $Ue(\theta)$. Also
$A_K(U\theta,t)=A_{UK}(U\theta,t)=A_K(\theta,t)$, so $t_K(U\theta)=t_K(\theta)$. Hence
$UK_\delta=\bigcap_\theta W^-(U\theta,t_K(U\theta))=K_\delta$. For $\rho\in C_l$, the body $K[\rho]$ is invariant under the
rotation by $\frac{2\pi}l$ and under $\theta\mapsto-\theta$. So $\rho_\delta$ is $\frac{2\pi}l$-periodic and even, and it is
continuous by Prop. 2.1(c). $\square$

**Lemma 3.2.** Let $\gamma,L$ be the constants of Prop. 2.1 for a compact $J$, and let $\alpha,\alpha'\in J$. Define
$N_\alpha(\psi)=F_\alpha(1+\psi)-dF_\alpha\psi$ for $\psi\in C_l$ with $\|\psi\|\le\gamma$.

1. $F_\alpha(1)=0$, hence $N_\alpha(0)=0$.
2. If $\|\psi_j\|\le\Gamma\le\gamma$, then $\|N_\alpha(\psi_1)-N_\alpha(\psi_2)\|\le L\sqrt\Gamma\|\psi_1-\psi_2\|$. In particular
   $\|N_\alpha(\psi)\|\le L\|\psi\|^{3/2}$.
3. $\|F_\alpha(\rho)-F_\alpha(\rho')\|\le L_F\|\rho-\rho'\|$, with $L_F=1+\frac{\pi}{2\sin a_*}+L$.
4. $\|F_\alpha(\rho)-F_{\alpha'}(\rho)\|\le L_\alpha|\alpha-\alpha'|$ whenever $\|\rho-1\|\le\gamma/2$, with $L_\alpha$ depending
   only on $J$.

*Proof.*

1. This is Prop. 2.1(e).
2. $N_\alpha(\psi_1)-N_\alpha(\psi_2)=-[(1+\psi_1)_\delta-(1+\psi_2)_\delta-T_\alpha(\psi_1-\psi_2)]$; apply Prop. 2.1(d).
3. Follows from Prop. 2.1(d) and $\|T_\alpha\|_{C\to C}\le\alpha/\sin\alpha$.
4. *Scaling.* For $t>0$, $A_{t^{-1}K}(\theta,u)=t^{-2}A_K(\theta,tu)$. Hence $(t^{-1}K)_\delta=t^{-1}K_{t^2\delta}$, i.e.
   $\rho_{t^2\delta}=t\,(t^{-1}\rho)_\delta$. (This is [P]'s identity $\rho_{t^2\delta}=t(t^{-1}\rho)_\delta$.)

   *Choice of $t$.* Let $t=\sqrt{\delta(\alpha')/\delta(\alpha)}$. Since $\delta'\le2$ and $\delta\ge\delta(a_*)$ on $J$,
   $|t-1|\le|t^2-1|\le2|\alpha-\alpha'|/\delta(a_*)$. Assume $|\alpha-\alpha'|\le h_0$, where $h_0=h_0(J)$ is so small that
   $|t^{-1}-1|\le\gamma/4$. Then $\|t^{-1}\rho-1\|\le\frac\gamma4\cdot\frac54+\frac\gamma2<\gamma$.

   *Estimate.* By Prop. 2.1(c) (which gives $\|(\cdot)_\delta\|\le2$) and part 3,
   $$\|\rho_{\delta(\alpha')}-\rho_{\delta(\alpha)}\|\le|t-1|\,\|(t^{-1}\rho)_{\delta(\alpha)}\|+L_F\|t^{-1}\rho-\rho\|
   \le\mathrm{const}\cdot|\alpha-\alpha'| .$$
   Adding $|\cos\alpha-\cos\alpha'|\,\|\rho\|$ bounds $\|F_\alpha(\rho)-F_{\alpha'}(\rho)\|$. If $|\alpha-\alpha'|>h_0$, subdivide
   $[\alpha,\alpha']$ into steps of length at most $h_0$. $\square$

---

## 4. The linearization on $C_l'$ (re-check of [P, Claim 4.1] and of the continuity of $S$ in $\alpha$)

**Lemma 4.1.** Let $l=4k+1\ge5$ and $I_l=(\frac\pi2-\frac\pi{2l},\frac\pi2)$.

- **(a)** The equation $\cos\beta=\frac l2\sin\frac{2\beta}l$ has a unique root $\beta_l\in(0,\frac\pi2)$. With
  $\alpha_l=\frac\pi2-\frac{\beta_l}l$: for $\alpha\in I_l$, $\mu_l(\alpha)>0$ if $\alpha<\alpha_l$, $\mu_l(\alpha_l)=0$, and
  $\mu_l(\alpha)<0$ if $\alpha>\alpha_l$. Also $\mu_l'(\alpha_l)<0$.
- **(b)** $\mu_0<0$ on $(0,\frac\pi2)$, and $\mu_{ml}(\alpha_l)>0$ for every $m\ge2$.
- **(c)** There are $\eta_0>0$ and $c_l>0$ with $J_0:=[\alpha_l-\eta_0,\alpha_l+\eta_0]\subset I_l$ and $|\mu_k(\alpha)|\ge c_l$
  for all $k\in\Lambda_l$ and $\alpha\in J_0$.
- **(d)** $|\mu_k(\alpha)-\mu_k(\alpha')|\le8|\alpha-\alpha'|$ for all $k\in\Lambda_l$ and $\alpha,\alpha'\in J_0$.

*Proof.*

**(a)** Write $\alpha=\frac\pi2-\frac\beta l$ with $\beta\in(0,\frac\pi2)$; this is the same as $\alpha\in I_l$. Since
$l\equiv1\pmod 4$, $\sin l\alpha=\sin(\frac{l\pi}2-\beta)=\cos\beta$. Also $\cos\alpha=\sin\frac\beta l$ and
$\sin\alpha=\cos\frac\beta l$. Hence
$$l\cos\tfrac\beta l\cdot\mu_l(\alpha)=g(\beta):=\tfrac l2\sin\tfrac{2\beta}l-\cos\beta .$$
$g'(\beta)=\cos\frac{2\beta}l+\sin\beta>0$ (because $\frac{2\beta}l<\frac\pi5$), $g(0)=-1$ and
$g(\frac\pi2)=\frac l2\sin\frac\pi l>0$. So $g$ has a unique zero $\beta_l$, with $g<0$ before it and $g>0$ after it. The
substitution $\beta=l(\frac\pi2-\alpha)$ reverses orientation, which gives the signs. At $\alpha_l$,
$\mu_l'(\alpha_l)=-g'(\beta_l)/\cos(\beta_l/l)<0$.

**(b)** $\mu_0<0$ is equivalent to $\sin2\alpha<2\alpha$. For the other claim, first note that $|\sin mx|<m|\sin x|$ for
$m\ge2$ whenever $\sin x\neq0$. By induction, $|\sin(m+1)x|\le|\sin mx||\cos x|+|\sin x|\le m|\sin x||\cos x|+|\sin x|$, and the
last bound is $<(m+1)|\sin x|$ because $|\cos x|<1$. Now $\sin l\alpha_l=l\sin\alpha_l\cos\alpha_l>0$, so
$\frac{\sin ml\alpha_l}{ml\sin\alpha_l}<\frac{\sin l\alpha_l}{l\sin\alpha_l}=\cos\alpha_l$.

**(c)** Fix $\eta_1$ with $[\alpha_l\pm\eta_1]\subset I_l$. There $\sin\alpha>0.95$ and $\cos\alpha\ge c_*:=\cos(\alpha_l+\eta_1)>0$.

- If $ml\ge2.2/c_*$, then $\mu_{ml}\ge c_*-\frac1{0.95\,ml}\ge c_*/2$.
- The finitely many remaining $m\ge2$ have $\mu_{ml}(\alpha_l)>0$ by (b). By continuity there is $\eta_0\le\eta_1$ such that
  $\mu_{ml}\ge\mu_{ml}(\alpha_l)/2$ on $J_0$ for each of them.
- Finally, $\max_{J_0}\mu_0<0$.

**(d)** $\big|\frac d{d\alpha}\frac{\sin k\alpha}{k\sin\alpha}\big|\le\frac1{\sin\alpha}+\frac1{k\sin^2\alpha}<2.2$ on $J_0$ for
$k\ge1$. For $k=0$, $\big|\frac d{d\alpha}\frac{\alpha}{\sin\alpha}\big|\le\frac{1+\pi/2}{0.9}<3$. Adding
$|\frac d{d\alpha}\cos\alpha|\le1$ gives a constant below 8. $\square$

(Numerical sanity check, not used: for $l=5$, $\alpha_5\approx1.421666$, $\min_{m\ge2}\mu_{5m}(\alpha_5)\approx0.0478$ at
$m=2$, $\mu_0(\alpha_5)\approx-1.289$, and $\mu_5'(\alpha_5)\approx-1.653$.)

**Lemma 4.2.** For $\alpha\in J_0$, $dF_\alpha$ maps $C_l'$ into $C_l'$ and has a bounded two-sided inverse
$S_\alpha:C_l'\to C_l'$. Moreover $M_S:=\sup_{\alpha\in J_0}\|S_\alpha\|_{C_l'\to C_l'}<\infty$, and $\alpha\mapsto S_\alpha$ is
continuous in operator norm.

*Proof.*

*The $L^2$ inverse.* Let $R_\alpha$ be the multiplier $\sum_{k\in\Lambda_l}g_k\cos k\theta\mapsto\sum\mu_k(\alpha)^{-1}g_k\cos k\theta$
on $(L^2_l)'$. By Parseval, $\|R_\alpha\|\le c_l^{-1}$. $T_\alpha$ is bounded on $L^2$ and acts diagonally, so
$(\cos\alpha-T_\alpha)R_\alpha=R_\alpha(\cos\alpha-T_\alpha)=\mathrm{Id}$ on $(L^2_l)'$.

*Definition of $S_\alpha$ (resolvent identity, as in [P]).* Let $\iota:C_l'\hookrightarrow(L^2_l)'$ be the inclusion, so
$\|\iota\|\le\sqrt{2\pi}$, and set $S_\alpha=(\cos\alpha)^{-1}(\iota+T_\alpha R_\alpha\iota)$.

- $T_\alpha R_\alpha f$ is continuous, even, $\frac{2\pi}l$-periodic, and has no $l$-th frequency. So $S_\alpha f\in C_l'$.
- In $L^2$, $S_\alpha f=(\cos\alpha)^{-1}((\cos\alpha-T_\alpha)R_\alpha f+T_\alpha R_\alpha f)=R_\alpha f$. Hence $S_\alpha$ is a
  two-sided inverse of $dF_\alpha|_{C_l'}$.
- $\|S_\alpha\|\le(\cos\alpha)^{-1}\big(1+\frac{\sqrt{2\alpha}}{2\sin\alpha}c_l^{-1}\sqrt{2\pi}\big)$, which is bounded on $J_0$.

*Continuity in $\alpha$.* By Lemma 4.1(d),
$\|R_\alpha-R_{\alpha'}\|=\sup_{\Lambda_l}|\mu_k(\alpha)^{-1}-\mu_k(\alpha')^{-1}|\le8c_l^{-2}|\alpha-\alpha'|$. With
$\tilde T_\alpha f=\int_{\theta-\alpha}^{\theta+\alpha}f$, Cauchy–Schwarz gives
$\|\tilde T_\alpha-\tilde T_{\alpha'}\|_{L^2\to C}\le\sqrt{2|\alpha-\alpha'|}$, and $\|\tilde T_\alpha\|_{L^2\to C}\le\sqrt\pi$. So
$\alpha\mapsto T_\alpha=\tilde T_\alpha/(2\sin\alpha)$ is norm-continuous from $L^2$ to $C$. Then
$$\|T_\alpha R_\alpha-T_{\alpha'}R_{\alpha'}\|\le\|T_\alpha-T_{\alpha'}\|\,\|R_\alpha\|+\|T_{\alpha'}\|\,\|R_\alpha-R_{\alpha'}\|\to0 ,$$
and $1/\cos\alpha$ is continuous. $\square$

---

## 5. The reduced equation: a contraction on one ball for all parameters (re-check of [P, Claim 4.2], strengthened)

From now on $\gamma,L$ are the constants of Prop. 2.1 for $J=J_0$. Put $K_0:=3M_SL$, and fix $s_*\in(0,\gamma/4]$ with
$K_0\sqrt{2s_*}\le\frac12$. Let $\bar B=\{\varphi\in C_l':\|\varphi\|\le s_*\}$, a complete metric space. For
$(s,\alpha)\in[0,s_*]\times J_0$ and $\varphi\in\bar B$ define
$$H_{s,\alpha}(\varphi)=\varphi-S_\alpha PF_\alpha(1+s\cos l\theta+\varphi).$$
This is well defined: $\|s\cos l\theta+\varphi\|\le2s_*\le\gamma/2$, and $F_\alpha$ maps into $C_l$ by Lemma 3.1.

**Proposition 5.1.**

1. $H_{s,\alpha}(\bar B)\subset\bar B$, and $H_{s,\alpha}$ is $\frac12$-Lipschitz on $\bar B$.
2. The unique fixed point $\Phi(s,\alpha)\in\bar B$ satisfies $\|\Phi(s,\alpha)\|\le C_\Phi s^{3/2}$ with $C_\Phi=2^{3/2}K_0$, and
   $\Phi(0,\alpha)=0$.
3. For $\varphi\in\bar B$: $H_{s,\alpha}(\varphi)=\varphi$ iff $PF_\alpha(1+s\cos l\theta+\varphi)=0$.
4. $\Phi:[0,s_*]\times J_0\to C_l'$ is continuous.

*Proof.*

*Rewriting $H$.* Let $\psi=s\cos l\theta+\varphi$. By Lemma 3.2(1),
$F_\alpha(1+\psi)=dF_\alpha\psi+N_\alpha(\psi)=s\mu_l(\alpha)\cos l\theta+dF_\alpha\varphi+N_\alpha(\psi)$. Here $P$ kills
$\cos l\theta$, $dF_\alpha\varphi\in C_l'$, and $S_\alpha dF_\alpha\varphi=\varphi$. Hence
$$H_{s,\alpha}(\varphi)=-S_\alpha PN_\alpha(s\cos l\theta+\varphi).$$

1. By Lemma 3.2(2), $\|H(\varphi)\|\le3M_SL(s+\|\varphi\|)^{3/2}\le K_0\sqrt{2s_*}\,(2s_*)\le s_*$. Also
   $\|H(\varphi_1)-H(\varphi_2)\|\le K_0\sqrt{2s_*}\,\|\varphi_1-\varphi_2\|\le\frac12\|\varphi_1-\varphi_2\|$.
2. Let $x=\|\Phi\|$. Then $x\le K_0(s+x)^{3/2}\le K_0\sqrt{2s_*}\,(s+x)\le\frac12(s+x)$, so $x\le s$. Hence
   $x\le K_0(2s)^{3/2}$. For $s=0$, Lemma 3.2(1) gives $H_{0,\alpha}(0)=0$.
3. $S_\alpha$ is injective.
4. *Pointwise continuity of $H$ in the parameters.* Fix $\varphi\in\bar B$. Then $(s,\alpha)\mapsto H_{s,\alpha}(\varphi)$ is
   continuous. Indeed, $\|F_\alpha(\rho)-F_{\alpha'}(\rho')\|\le L_F\|\rho-\rho'\|+L_\alpha|\alpha-\alpha'|$ by Lemma 3.2(3),(4)
   (all $\rho$'s are within $\gamma/2$ of 1), and $\alpha\mapsto S_\alpha$ is norm-continuous and bounded by $M_S$.

   *Parametric contraction.* For parameters $p,p'$,
   $$\|\Phi(p)-\Phi(p')\|\le\|H_p(\Phi(p))-H_{p'}(\Phi(p))\|+\tfrac12\|\Phi(p)-\Phi(p')\| ,$$
   so $\|\Phi(p)-\Phi(p')\|\le2\|H_p(\Phi(p))-H_{p'}(\Phi(p))\|\to0$ as $p'\to p$. $\square$

*Remark.* [P] works on the ball of radius $2L(\alpha,l)s^{3/2}$, which depends on $s$. Using one ball $\bar B$ for every
parameter, with uniqueness in $\bar B$, is what turns [P]'s continuity in $\alpha$ for fixed $s$ into joint continuity in
$(s,\alpha)$. The fixed point is the same as [P]'s, since that smaller ball lies in $\bar B$. By (3), every solution
$(s,\alpha,\varphi)\in[0,s_*]\times J_0\times\bar B$ of $F_\alpha(1+s\cos l\theta+\varphi)=0$ has $\varphi=\Phi(s,\alpha)$.

---

## 6. The bifurcation function

**Lemma 6.1.** Let $E(s,\alpha):=a_l\big(F_\alpha(1+s\cos l\theta+\Phi(s,\alpha))\big)$. Then:

- $E$ is continuous on $[0,s_*]\times J_0$;
- $F_\alpha(1+s\cos l\theta+\Phi(s,\alpha))=E(s,\alpha)\cos l\theta$;
- $|E(s,\alpha)-\mu_l(\alpha)s|\le C_Es^{3/2}$, with $C_E=\frac4\pi2^{3/2}L$.

*Proof.* Continuity follows from Prop. 5.1(4) and the joint Lipschitz bound in Lemma 3.2(3),(4). The identity follows from
Prop. 5.1(3) and $C_l\ominus C_l'=\mathbb R\cos l\theta$. For the estimate, let $\psi=s\cos l\theta+\Phi$, so $\|\psi\|\le2s$.
Since $a_l(dF_\alpha\Phi)=0$,
$E=s\mu_l(\alpha)+a_l(N_\alpha(\psi))$, and $|a_l(N_\alpha(\psi))|\le\frac4\pi L(2s)^{3/2}$. $\square$

**Choice of $\eta$ and $s_0$.** Fix $\eta\in(0,\eta_0]$ and put $J=[\alpha_l-\eta,\alpha_l+\eta]$. By Lemma 4.1(a),
$m_\eta:=\min\{\mu_l(\alpha_l-\eta),-\mu_l(\alpha_l+\eta)\}>0$. Fix $s_0\in(0,s_*]$ with $C_E\sqrt{s_0}<m_\eta$ and
$C_\Phi s_0^{3/2}\le\frac14$. Then
$$E(s,\alpha_l-\eta)>0>E(s,\alpha_l+\eta)\qquad(0<s\le s_0). \tag{6.1}$$
Also, every zero of $E$ with $s>0$ satisfies $|\mu_l(\alpha)|\le C_E\sqrt s$. So zeros approach $\alpha=\alpha_l$ as $s\to0$
($\alpha_l$ is the only zero of $\mu_l$ in $J_0$).

[P] uses (6.1) for each fixed $s$ together with the intermediate value theorem in $\alpha$ alone. That gives some
$\alpha(s)$, with no control of how it depends on $s$. The next section replaces this step.

---

## 7. A planar connectedness lemma

**Lemma 7.1 (Poincaré–Miranda, $n=2$).** Let $g=(g_1,g_2):[a,b]\times[c,d]\to\mathbb R^2$ be continuous with
$g_1(a,y)\le0\le g_1(b,y)$ and $g_2(x,c)\le0\le g_2(x,d)$ for all $x,y$. Then $g$ has a zero.

*Proof.* Let $h(x,y)=(\mathrm{clamp}_{[a,b]}(x-g_1(x,y)),\ \mathrm{clamp}_{[c,d]}(y-g_2(x,y)))$. This continuous self-map of the
rectangle has a fixed point $(x,y)$ by Brouwer's theorem.

- If $x-g_1>b$, then $x=b$ and $g_1(b,y)<0$, which is impossible.
- If $x-g_1<a$, then $x=a$ and $g_1(a,y)>0$, which is impossible.
- So $x=x-g_1$, i.e. $g_1=0$. In the same way $g_2=0$. $\square$

**Lemma 7.2 (Whyburn / Kuratowski separation).** Let $X$ be compact Hausdorff and $A,B\subset X$ disjoint and closed, and
suppose no component of $X$ meets both. Then $X=X_A\sqcup X_B$ with $X_A\supset A$ and $X_B\supset B$ disjoint and closed.

*Proof.* In a compact Hausdorff space, the component of a point $a$ equals its quasi-component, the intersection of all clopen
sets containing $a$ (Engelking, *General Topology*, Thm 6.1.23).

- For $a\in A$, the clopen sets $U\ni a$ are closed under finite intersections, and the closed sets $U\cap B$ of the compact
  $B$ have empty intersection. So some clopen $U_a\ni a$ misses $B$.
- Finitely many $U_{a_i}$ cover $A$. Take $X_A=\bigcup U_{a_i}$, which is clopen and misses $B$, and $X_B=X\setminus X_A$.
  $\square$

**Lemma 7.3.** Let $f:R=[a,b]\times[c,d]\to\mathbb R$ be continuous with $f(x,c)>0>f(x,d)$ for all $x\in[a,b]$, and let
$Z=f^{-1}(0)$. Then some connected component $\Sigma$ of $Z$ meets both $\{a\}\times[c,d]$ and $\{b\}\times[c,d]$. Hence
$\mathrm{pr}_1(\Sigma)=[a,b]$.

*Proof.* $Z$ is compact, and $Z_a=Z\cap(\{a\}\times[c,d])$ and $Z_b=Z\cap(\{b\}\times[c,d])$ are nonempty (intermediate value
theorem), disjoint and closed. Suppose no component meets both.

- *Separation.* Lemma 7.2 gives $Z=Z_1\sqcup Z_2$, with $Z_1\supset Z_a$ and $Z_2\supset Z_b$ compact.
- *Disjoint closed sets.* $P':=Z_1\cup(\{a\}\times[c,d])$ and $Q':=Z_2\cup(\{b\}\times[c,d])$ are closed. They are disjoint:
  $Z_1\cap(\{b\}\times[c,d])\subset Z_1\cap Z_b\subset Z_1\cap Z_2=\varnothing$, and symmetrically.
- *Urysohn function.* $u=\mathrm{dist}(\cdot,P')/(\mathrm{dist}(\cdot,P')+\mathrm{dist}(\cdot,Q'))$ is continuous, with $u=0$ on
  $P'$ and $u=1$ on $Q'$.
- *Contradiction.* Apply Lemma 7.1 to $g=(u-\frac12,\,-f)$. It gives a point with $u=\frac12$ and $f=0$. But $f=0$ means the
  point lies in $Z_1\cup Z_2$, where $u\in\{0,1\}$.

So some component $\Sigma$ meets both sides. Its projection $\mathrm{pr}_1(\Sigma)$ is connected, so it is an interval; it
contains $a$ and $b$, so it equals $[a,b]$. $\square$

---

## 8. Geometry: convexity, non-ellipticity, and the affine invariant

**Lemma 8.1.** Let $0<s\le s_0$, $\alpha\in J$ and $E(s,\alpha)=0$. Put $\rho=\rho_{s,\alpha}=1+s\cos l\theta+\Phi(s,\alpha)$ and
$K=K[\rho]$. Then:

- $K$ is a star-shaped body with continuous radial function;
- $K_{\delta(\alpha)}=\cos\alpha\cdot K$, so $K$ is convex;
- $K^D=\lambda K$ with $D=\delta(\alpha)/\mathrm{vol}_2K\in(0,1)$ and $\lambda=\cos\alpha$;
- $K$ is invariant under the rotation $R_{2\pi/l}$ and the reflection $\theta\mapsto-\theta$, it is not centrally symmetric,
  and it is not an ellipse.

*Proof.*

- *Body and convexity.* $\|\rho-1\|\le2s\le\gamma/2$, so $\rho>0$. By Lemma 6.1, $F_\alpha(\rho)=0$, i.e.
  $\rho_{\delta(\alpha)}=\cos\alpha\,\rho$. By Prop. 2.1(c), $K_{\delta(\alpha)}=K[\rho_{\delta(\alpha)}]=\cos\alpha\,K$. An
  intersection of half-planes is convex, so $K=(\cos\alpha)^{-1}K_{\delta(\alpha)}$ is convex.
- *Density.* $\delta(\alpha)<\frac\pi2<\pi(1-\frac\gamma2)^2\le\mathrm{vol}_2K$, so $D<1$. In fact $D<\frac12$:
  - for $D>\frac12$ the two cut-off half-planes in directions $\theta$ and $\theta+\pi$ overlap in positive area, so
    $t(\theta)<-t(\theta+\pi)$ and $K^D=\varnothing$;
  - for $D=\frac12$, $t(\theta)=-t(\theta+\pi)$, so $K^{1/2}$ lies on a line;
  - but $K^D=\lambda K$ has interior.
- *Symmetries.* $\rho\in C_l$.
- *Not centrally symmetric.* $l$ is odd and $a_l(\rho)=s\neq0$, while a centrally symmetric $K$ (about its centroid, which is
  $0$; see Lemma 8.2) would have $\rho(\theta+\pi)=\rho(\theta)$ and hence no odd frequencies.
- *Not an ellipse.* The centre of an ellipse is its centroid, which is $0$. So $K=\{x:x^TQx\le1\}$, and invariance under
  $R=R_{2\pi/l}$ gives $QR=RQ$. A symmetric $2\times2$ matrix commuting with a rotation by an angle $\omega\notin\pi\mathbb Z$ is
  scalar: write $Q=\begin{psmallmatrix}p&q\\q&u\end{psmallmatrix}$; the $(1,1)$ entry of $QR=RQ$ gives $2q\sin\omega=0$, and the
  $(1,2)$ entry gives $p=u$. So $K$ would be a disk centred at $0$, contradicting $a_l(\rho)=s\neq0$. $\square$

**Lemma 8.2 (standard position and the invariant).** Let $l\ge3$, and let $K,K'$ be planar convex bodies invariant under the
rotation $R_{2\pi/l}$ about $0$.

- **(i)** The centroid of each is $0$, which lies in its interior.
- **(ii)** $M_K:=\int_Ky\,y^T\,dy=m_KI$ with $m_K>0$.
- **(iii)** If $K'=AK+b$ with $A\in GL_2(\mathbb R)$ and $b\in\mathbb R^2$, then $b=0$, $A=cU$ with $c>0$ and $U\in O(2)$, and
  $r(K')=r(K)$.

*Proof.*

- **(i)** The centroid is fixed by every symmetry of $K$, and the only fixed point of $R_{2\pi/l}$ is $0$. The centroid of a
  convex body is an interior point.
- **(ii)** $RM_KR^T=M_{RK}=M_K$, so the symmetric matrix $M_K$ commutes with $R$ and is scalar (as in the proof of Lemma 8.1).
  It is positive definite.
- **(iii)**
  - Centroids map to centroids under affine maps, so $b=0$.
  - $M_{AK}=|\det A|\,AM_KA^T$, so $|\det A|\,m_KAA^T=m_{K'}I$. Hence $AA^T=c^2I$, i.e. $A=cU$.
  - $\rho_{K'}(\theta)=c\,\rho_K(U^{-1}\theta)$. Here $U^{-1}\theta=\theta-\psi$ for a rotation by $\psi$, and $=2\psi-\theta$
    for the reflection in the line through $e(\psi)$.
  - For $g(\theta)=f(\theta-\psi)$ the complex coefficients become $\hat f_ke^{-ik\psi}$. For $g(\theta)=f(2\psi-\theta)$ with
    $f$ real they become $e^{-2ik\psi}\overline{\hat f_k}$. In both cases $|\hat g(k)|=|\hat f(k)|$ and $a_0(g)=a_0(f)$.
  - Dilation by $c$ multiplies both $|\hat\rho(l)|$ and $a_0(\rho)$ by $c$. Hence $r(K')=r(K)$. $\square$

[P] mentions only rotations and dilations. Reflections can also occur (for example, $K$ is symmetric under
$\theta\mapsto-\theta$), but they preserve $r$ too.

---

## 9. Proof of Theorem C

Take $\eta$, $s_0$, $\Phi$ and $E$ as in §§5–6, restricted to $[0,s_0]\times J$. Items 1–3 are Prop. 5.1(2) and (6.1), and item
4 is Lemma 8.1.

**Item 5.** Lemma 7.3 applies to $f=E$ on $[s_0/2,s_0]\times J$: $E$ is continuous by Lemma 6.1 and has the boundary signs
(6.1). It gives a connected $\Sigma\subset\{E=0\}$ with $\mathrm{pr}_1\Sigma=[s_0/2,s_0]$. The map
$(s,\alpha)\mapsto(s,\alpha,\Phi(s,\alpha))$ is continuous, so $\tilde\Sigma$ is connected, and by Lemma 6.1 it consists of
solutions. Also $\|\Phi\|\le C_\Phi s_0^{3/2}$, $|\alpha-\alpha_l|\le\eta$, and $\eta$ (then $s_0$) can be taken arbitrarily
small.

**Item 6.** Since $\Phi\in C_l'$ is even with $a_l(\Phi)=0$, the function $\rho_{s,\alpha}$ has $a_l=s$, $b_l=0$ and
$a_0=1+a_0(\Phi(s,\alpha))$, where $|a_0(\Phi)|\le\|\Phi\|\le C_\Phi s^{3/2}\le\frac14$. Hence
$r(K_{s,\alpha})=s/(1+a_0(\Phi(s,\alpha)))$, which is continuous on $\Sigma$ by Prop. 5.1(4). So $r(\Sigma)$ is an interval.

- At a point of $\Sigma$ with $s=s_0/2$: $r\le\frac{s_0/2}{3/4}=\frac23s_0$.
- At a point with $s=s_0$: $r\ge\frac{s_0}{5/4}=\frac45s_0$.

Therefore $r(\Sigma)\supset[\frac23s_0,\frac45s_0]$.

**Item 7.** All $K_{s,\alpha}$ are $R_{2\pi/l}$-invariant ($l\ge5$), so Lemma 8.2 applies.

**Conclusion.** For each $v\in[\frac23s_0,\frac45s_0]$ pick $(s_v,\alpha_v)\in\Sigma$ with $r=v$. The bodies $K_{s_v,\alpha_v}$
are convex, are not ellipses, satisfy $K^D=\lambda K$, and are pairwise affinely non-equivalent. There are continuum many of
them. $\blacksquare$

---

## 10. Remarks: scope, what is new, what is not claimed

1. **What is from [P] (re-checked) and what is added.**
   - *From [P], independently re-derived:* the sup-norm quasi-differential (§2), the multipliers and $S_\alpha$ (§4), the
     contraction (§5), the expansion $E=\mu_ls+O(s^{3/2})$, and the transversality at $\alpha_l$.
   - *Added:* joint continuity of $\Phi$ and $E$ (one contraction ball for all parameters plus pointwise continuity of
     $H_{s,\alpha}$ in $(s,\alpha)$); Lemma 7.3; continuity of $r$ along $\Sigma$; Lemma 8.2 including reflections.
   - [P]'s own argument (intermediate value theorem at each fixed $s$, plus "$r\in[s/2,2s]$") gives only countably many
     classes. Its final paragraph explicitly leaves the continuum open.
2. **A stronger form (optional, proved).** There is a compact connected $\Sigma_*\subset\{E=0\}\cap([0,s_0]\times J)$ with
   $\mathrm{pr}_1\Sigma_*=[0,s_0]$ and $\Sigma_*\cap\{s=0\}=\{(0,\alpha_l)\}$, i.e. a continuum of solutions bifurcating from
   the disk at $\alpha_l$.
   - Let $\Sigma_n$ be the component given by Lemma 7.3 on $[s_0/n,s_0]\times J$.
   - By Blaschke selection, a subsequence converges in the Hausdorff metric to a compact $\Sigma_*$. Hausdorff limits of
     continua are connected, and $\{E=0\}$ is closed.
   - $\Sigma_*$ meets $\{s=0\}$ and $\{s=s_0\}$.
   - Limit points with $s=0$ are limits of zeros with $s\to0^+$, hence satisfy $\mu_l(\alpha)=0$ by §6, i.e. $\alpha=\alpha_l$.

   This form is not needed for Theorem C.
3. **Not proved, and not needed.**
   - That $\Sigma$ is an arc or the graph of a continuous $s\mapsto\alpha(s)$, or that $\alpha(s)$ is unique. This would need
     a Lipschitz-in-$\alpha$ bound on the remainder $E-\mu_ls$ with constant $o(s)$, i.e. some differentiability of
     $\rho\mapsto\rho_\delta$ beyond quasi-differentiability.
   - That the density $D$ or the factor $\lambda$ can be kept fixed along the family.
4. **Hypotheses used.** $l=4k+1$ is used to place the root of $\mu_l$ in $I_l$, with a sign change. $l\ge3$ (here $l\ge5$) is
   used for the standard position (Lemma 8.2). $l$ odd gives non-central symmetry.

## Claim ledger (Phase 1)

| Claim | Status |
|---|---|
| Prop. 2.1 (sup-norm quasi-differentiability; [P, Lemma 2.3] re-checked) | [proved], §2 |
| Lemma 3.2(4) (Lipschitz dependence on $\alpha$ via scaling) | [proved], §3 |
| Lemmas 4.1–4.2 (multipliers, $S_\alpha$ bounded and norm-continuous; [P, Claim 4.1] re-checked) | [proved], §4 |
| Prop. 5.1 (one contraction ball for all parameters; joint continuity of $\Phi$) | [proved], §5 |
| Lemma 6.1 and (6.1) (continuity and sign of $E$) | [proved], §6 |
| Lemma 7.3 (connected zero set crossing the rectangle) | [proved], §7, from Brouwer and Engelking 6.1.23 |
| Lemmas 8.1–8.2 (convexity, non-ellipticity, affine invariance of $r$) | [proved], §8 |
| Theorem C | [proved], §9 (my reconstruction) |
| Remark 10.2 (continuum through $(0,\alpha_l)$) | [proved] (sketch-level; not needed) |
| Arc or graph structure; fixed $D$ or $\lambda$ | not claimed |
| Numerical values for $l=5$; finite-difference check of the first-order formula (error/$\varepsilon\approx2.1\,\varepsilon$) | [numerical], sanity only |

---
---

# Phase 2 — comparison with the constructor files, and verdict

Files read only after Phase 1 above was complete and saved: `NOTE.md`, `constructor_B.md`, `constructor_A.md`.

## Verdict on `constructor_B.md`: **VALID** (level used: 1)

My independent reconstruction (Theorem C) proves the claimed conclusion. It agrees with Constructor B's Theorem B in
architecture and in every load-bearing step:

1. one contraction ball for all parameters;
2. the parametric contraction principle, giving joint continuity in $(s,\alpha)$;
3. continuity and boundary signs of $E$;
4. a crossing lemma (Whyburn + Poincaré–Miranda);
5. the affine map is a similarity;
6. continuity of the invariant along the connected set.

I checked every step of B line by line and found no error. B's only analytic black box is the paper's Lemma 2.3 (B's "P-L").
B uses it only through its sup-norm consequence B3(a). My Prop. 2.1(d) proves exactly that consequence independently. So B's
qualifier "proved modulo P-L" can be dropped.

### Step-by-step correspondence

| Constructor B | This reconstruction | Result of the check |
|---|---|---|
| P-L, then B3(a) (sup norm) | Prop. 2.1, proved from scratch | Agrees. B's constant $L_1=L_0(2\pi+4L_0)$ follows from $Q_\sigma\lvert f\rvert\le4\sigma\lVert f\rVert$ and $\Gamma'\le\sqrt{\Gamma'}$. |
| B1 (sign of $\mu_l$, $\mu_l'(\alpha_l)<0$) | Lemma 4.1(a) | Identical ($h=-g$). Derivative formula checked; numerics agree ($-1.6526$ for $l=5$). |
| B2 (multiplier bound) | Lemma 4.1(b)(c) | Identical. The threshold $m_0$ and the bound $\frac34c^*$ were checked. |
| B3(b)–(e) | Prop. 2.1(c), Lemmas 3.1, 3.2 | Agree. The argument $t_K\ge t_->0$ in B3(d) and the uniqueness of $t_K$ for every body (§1.1, via connected interior) were checked. |
| B4 (Lipschitz in $\alpha$ via scaling) | Lemma 3.2(4) | Same route. Checked: $\lVert t^{-1}\rho-1\rVert<\gamma$, and $\lVert(t^{-1}\rho)_\delta-\rho_\delta\rVert\le3L_2'\lvert t-1\rvert$. |
| B5 ($S_\alpha$ via the resolvent identity) | Lemma 4.2 | Identical, including the formula for $\mu_k'$ (bounded uniformly in $k$). |
| §2.5 constants (K1)–(K3), B6 | Prop. 5.1(1)(2) | Arithmetic checked: $\kappa\sqrt{2\Gamma_0}\le\frac14$ and $\kappa s_0^{3/2}\le\Gamma_0/2$. Also $H(\varphi_1)-H(\varphi_2)=S_\alpha P\mathcal N_\alpha$. |
| B7–B9 (parametric contraction, joint continuity) | Prop. 5.1(4) | Identical. B also gives an explicit modulus and the Hausdorff bound $d_H\le\lVert\rho-\rho'\rVert$. |
| B10 ($E$ continuous; $E=\mu_ls+O(s^{3/2})$) | Lemma 6.1 | Same. B evaluates at $\theta=0$, which is legitimate since $F_\alpha(\rho_{s,\alpha})=E\cos l\theta$. |
| B11 (boundary signs; zeros near $\alpha_l$) | §6 (choice of $\eta,s_0$) | Same, with the explicit bound $m_\eta\ge\frac12\lvert\mu_l'(\alpha_l)\rvert\eta$ (mean value theorem on $J_0$). |
| B12–B15 (crossing lemma) | Lemmas 7.1–7.3 | Same proof. B proves B12 and quotes Poincaré–Miranda; I cite Engelking 6.1.23 and prove Poincaré–Miranda from Brouwer. Checked: $M_1\cap M_2=\varnothing$, the Poincaré–Miranda sign conventions with $f=-E$, and that the closure of the connected set stays in $Z$. |
| B16–B19 (convexity, symmetry, non-ellipticity, $r$) | Lemmas 8.1–8.2 | Same. B19(a) derives non-ellipticity from B17 (ellipse $\to$ disk via the similarity lemma), a valid alternative to my $QR=RQ$ argument. |
| B20 (Theorem B) | §9 | Same. B's restriction $s_2\ge10s_1$ is harmless; B itself notes that $s_2/s_1>25/23$ suffices. |
| B21–B22 (continuum emanating from the disk) | Remark 10.2 | B's version is sharper and correct (see check 3 below). |
| B23 (inside the family, affine equivalence is an exact dilation) | — | Extra; checked (see check 4 below). |

### Points checked with particular care

1. **Joint continuity.** This is where [P] is actually incomplete. B's ball $X$ of radius $\Gamma_0$, independent of $(s,\alpha)$,
   has contraction constant $\frac14$ for every parameter. The map $(s,\alpha)\mapsto H(s,\alpha,\varphi)$ is continuous (B8):
   $\alpha$ enters through B4 and the norm-continuity of $S_\alpha$, and $s$ through the Lipschitz bound B3(b). This is
   exactly what B7 needs.
2. **Crossing lemma.** B13 is applied to $A=Z\cap\{s=s_1\}$ and $B=Z\cap\{s=s_2\}$, which are nonempty by (6.1) and the
   intermediate value theorem. The Urysohn-type $g$ equals $\pm1$ on $M_{1,2}$. Poincaré–Miranda applied to $(g,f)$ gives a
   point of $Z$ with $g=0$, a contradiction.
3. **B21–B22.**
   - $V$ is open in $X$ because $V=W\cap O$ with $O\subset X'$.
   - $\tilde E=E/s$ (with $\tilde E(0,\cdot)=\mu_l$) is continuous at $s=0$ by B10(c).
   - $\tilde E^{-1}(0)\cap\{s=0\}=\{(0,\alpha_l)\}$, because $\alpha_l$ is the only zero of $\mu_l$ in $J_0$.
   - The closure statement follows because components are relatively closed.
4. **B23.** From $\hat\rho_q(l)=\lambda e^{-il\psi}\hat\rho_p(l)$ with $\hat\rho_p(l)=s/2>0$ and $\hat\rho_q(l)=s'/2>0$ we get
   $e^{-il\psi}=1$, so $\psi\in\frac{2\pi}l\mathbb Z$ and $\rho_q=\frac{s'}s\rho_p$. Evenness handles reflections.

### Minor remarks on B (none affects validity)

- (m1) "Modulo P-L" is discharged by Prop. 2.1 here. B3(a) is the only point where P-L enters.
- (m2) Poincaré–Miranda is quoted. It is standard; Lemma 7.1 here gives a short proof from Brouwer.
- (m3) The hypothesis $s_2\ge10s_1$ in Theorem B is unnecessary (B says so itself).
- (m4) B's list of gaps in [P] (G1–G7) matches mine:
  - no common contraction ball and no joint continuity in [P] (my §5 remark and §10.1);
  - reflections are omitted in [P]'s affine paragraph (my remark after Lemma 8.2);
  - the intermediate value step gives no continuous selection $\alpha(s)$ (my §6).

  None of these is an error in [P]'s stated results. They are the reason [P] leaves the continuum open.

## Comparison with `constructor_A.md` (no verdict requested; none given)

Constructor A follows route R1 and claims strictly more:

- a unique zero $\alpha(s)$ that depends Lipschitz-continuously on $s$;
- a Lipschitz family $s\mapsto K_s$;
- pairwise affine non-equivalence for **all** distinct $s$.

These rest on new ingredients that my level-1 reconstruction neither uses nor verifies: Lemma 3 (Lipschitz radial functions of
nearly round convex bodies), Lemma 4 ($\mathrm{Lip}(\rho_{s,\alpha})\le C\sqrt s$), Lemma 5 (the "mixed" estimate for the
$\alpha$-increment of $\rho\mapsto\rho_{[\alpha]}$), and Props. 6–7.

- If those are valid, they imply the level-1 claim. A's closing "robust weak form" remark in §8 coincides with my Theorem C.
- A's re-check of [P] (Lemma 2.3, Claims 4.1 and 4.2 correct; gaps G1 and G2) agrees with mine and with B's.
- I read A without auditing it and noticed no error, but I give it no rating. Its new lemmas need their own hostile audit and
  blind reconstruction (level 2, with the statements of Lemma 4, Lemma 5 and Prop. 7, as A suggests).
- B §8 isolates the missing statement for the stronger R1 conclusion as Lemma (M). A's Props. 6–7 are an attempt at exactly
  that statement.

## Summary for `AUDIT.md` (to be transferred by the coordinator; this task allowed writing only this file)

- **Audited claim:** level-1 statement of the task (continuum of pairwise affinely non-equivalent, non-elliptic convex planar
  bodies homothetic to their convex bodies of flotation, via a connected set of solutions on which $r$ fills an interval), as
  proved in `constructor_B.md` (Theorem B, Corollary B′).
- **Blind reconstruction:** succeeded at level 1 (Theorem C above). The paper's Lemma 2.3 was re-derived independently in the
  sup-norm form that is used.
- **Verdict on `constructor_B.md`:** **VALID**. No issues requiring fixes; minor remarks (m1)–(m4) above.
