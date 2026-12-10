# Constructor E (fifth pass) — chemotaxis-bound (N178), the exact non-radial exponent

Status: version 2 (2026-12-10, one 75-minute pass; every cited statement re-checked against its source). Unaudited. Owner directive respected: constants are not optimized;
explicit numbers are given only where they make a step checkable.

Notation as in `NOTE.md` §2 and `constructor_D.md`: $r_1=2^{-1/2}$; $X$ solves $dX=\nabla H(X)dt+\sqrt2\,dB$; $p_t(x,y)$ is its
transition density; $\|P_t\|_{1\to\infty}=\operatorname{ess\,sup}_{x,y}p_t(x,y)$; $N(\gamma,T)=\sup_{t\ge T}\|P_t\|_{1\to\infty}=\|P_T\|_{1\to\infty}$.
$R=|X|$, $b(r)=H'(r)+1/r$ its drift, $m(r)=re^{H(r)}$, $q_t$ the transition density of $R$ w.r.t. $m(r)dr$,
$D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$ (so $\mathbb P_{r_0}(R_t\in dr)=D_t(r_0,r)\,r\,dr$), $\tau_a$ the hitting time of $a$ by $R$,
$a_1=r_1+\gamma^{-1/2}$,
$$A_t=\int_0^tR_u^{-2}du,\qquad M_t=\sup_{u\le t}R_u,\qquad \vartheta(\alpha)=\sum_{l\in\mathbb Z}e^{-l^2\alpha}\le1+\sqrt{\pi/\alpha}\ \ (\vartheta(0)=\infty),$$
$K_\gamma=\max\{640\pi,66.9+60.9\gamma^{1/4}\}$, $\kappa_\gamma=K_\gamma/2\pi$, and $\mathsf A(\gamma)\le C_A\gamma^{1/2}$ the density bound of (C4.5)
below ($C_A=7.76$ with the value $\varepsilon(\gamma)\le51.4$ checked by one audit only; $C_A=60$ with the third-pass blind value $\varepsilon(\gamma)\le570$,
see hostile D §5 and blind D §7.3; only "some absolute $C_A$" is used).

## 0. Summary

**Main result.**
- **Theorem E.** There is an absolute constant $C$ such that for all $\gamma\ge100$ and $t\ge2$:
  $$\|P_t\|_{1\to\infty}\le C\,\gamma^{1/2}\log\gamma .$$
  **[proved]** (§3–§5; uses only results verified in passes 1–4, listed in §1, plus Lemmas E2–E4 proved here). One admissible
  value is $C=4.3\cdot10^3$ (§5 remark; not optimized).
- **Corollary E1 (the exponent).** With the first pass's Theorem A1 at $T=2$: for $\gamma\ge4\cdot10^8$,
  $1.2\cdot10^{-4}\gamma^{1/2}\le N(\gamma,2)\le C\gamma^{1/2}\log\gamma$. Hence $\lim_{\gamma\to\infty}\log N(\gamma,2)/\log\gamma$ **exists and equals
  $\frac12$**: the non-radial exponent is $\beta_2=\frac12$ (previously $\frac12\le\beta_2\le\frac34$). The upper bound has the form of
  constructor A's Conjecture D ($\gamma^{1/2}\log\gamma$); whether the factor $\log\gamma$ is needed is open. **[proved]**
  In terms of the paper's Problem prob:exponent: its first question ($N(\gamma,2)=\gamma^{1/2+o(1)}$?) is answered **yes**; of its second
  question (order $\gamma^{1/2}\log\gamma$?) the upper half is proved; its third question ($\sup_{t\ge1}\|P_t\|_{1\to\infty}\le C\gamma^{3/4}$?) is not addressed.

**New ingredients.**
- **Lemma E2 (upcrossing).** For $\gamma>8$, $c\ge1$, $0<r\le c$, $V>0$: $\mathbb P_r(\tau_{2c}<V)\le\varepsilon(\gamma,V)$, an explicit function with
  $\varepsilon(\gamma,V)\le C(1+V)\gamma^2e^{-3\gamma/32}$. **[proved]** (Dambis–Dubins–Schwarz + A's drawup Lemma 4.)
- **Lemma E3 (radial kernel next to a level).** If $\rho<a$, $H(\rho)-H(a)\le\frac12$ and $\rho\ge a/2.3$, then
  $D_v(a,\rho)\le2.954\,(8/a^2+4/(a\sqrt v))$ for all $v>0$, uniformly in $\gamma$. **[proved]** (from C's Theorem 4.1 and Corollary 4.2.)
- **Lemma E4 (= the correct replacement of (M2D)).** The integrated **angular-weighted** kernel from a circle: for $h\ge0$ supported in a
  shell $S_a$ just inside the circle $\{|z|=a\}$, $\alpha>0$ and $0<V\le2$ (absolute $C$; explicit form (3.2)),
  $$\int_0^V\mathbb E_a\big[\vartheta(\alpha+A_v)\,h(R_v)\big]dv\le C\Big(1+\log^+\frac{V}{\alpha}+\vartheta(\alpha)\,\varepsilon(\gamma,V)\Big)\int h(\rho)\,\rho\,d\rho .$$
  In planar terms: the kernel from the circle integrated against a wrapped-normal angular density of variance $2\alpha$ (rather than
  the supremum over the circle, as in (M2D)) has a time integral of order $\log(1/\alpha)$; the diagonal singularity that made
  (M2D) false is removed by $\alpha>0$. **[proved]**
- **Two-clock decomposition (Proposition E5).** At the hitting time $\tau_a$ of the circle, the angular clock is
  $A_t=A_{\tau_a}+(A_t-A_{\tau_a})$. If $\tau_a\ge\frac12$, the first part is $\ge1/(8|x|^2)$ unless the path first rises above $2|x|$
  (probability $\le\varepsilon(\gamma,\frac12)$, Lemma E2); if $\tau_a<\frac12$, a fixed-time split after the hit suffices. The second part is
  $\ge(t-\tau_a)/b^2$ unless the path makes an exponentially unlikely excursion to $b$ (Lemma E2 again). Combined with the density bound
  $O(\gamma^{1/2})$ of $\tau_a$ on $[\frac12,\infty)$ (C's Lemma 4.5) this gives $O(\gamma^{1/2}\log\gamma)$ for starts with $2a\le|x|<2\sqrt{2\gamma}$,
  which include the starts $|x|\asymp\gamma^{1/2}$ where Theorem D2 lost the factor $\gamma^{1/4}$. **[proved]**

**Consequences and remarks.**
- **Q2(b)** [conditional on the paper's Remark rem:route, granted from start time 2 as in hostile D's fix F6]: in the delay term
  $t_{13}=\frac1c\log(Q_1/Z^\sigma)$, $Q_1=C\gamma^2\|\rho_0\|_1^2e^{-H(0)}$ (constructor D §5), the factor $\gamma^2$ (the square of the $L^\infty$
  constant) is replaced by $(C\gamma^{1/2}\log\gamma)^2$, so the coefficient of $\log\gamma$ in $t_{13}$ drops from $3/(2c)$ (Theorem D2) to $1/c$,
  with an extra $\frac2c\log\log\gamma$. By Theorem A1 the route cannot go below $\frac1c\log\gamma-O(1)$, so on this route the coefficient is
  **exactly $1/c$**. The route still cannot remove $\log\gamma$; Q2(b) stays open.
- [numerical, evidence only] exact angular-mode sums (blind D's solver, imported unchanged) give $\max_x\sup_yp_2(x,y)/\gamma^{1/2}=0.057,\ 0.054,\ 0.052$
  for $\gamma=100,400,1600$: flat in this range, consistent with Theorem E and far below its constant. A $\gamma=6400$ run was
  under-resolved in time and is discarded **[failed]** (§7).
- **[failed/not attempted]** $N(\gamma,1)$ and times $T\in(1,2)$; a lower bound with the factor $\log\gamma$ (§6).

## 1. Cited results (exact statements; all verified in passes 1–4)

- **(L2.1)** [D Lemma 2.1; hostile D VALID, blind D R1 for $t>0$] For $x\ne0$, $t>0$, $0\le s\le t$ and Borel $f\ge0$:
  $\mathbb E_xf(X_t)\le\frac1{2\pi}\mathbb E_{|x|}[\vartheta(A_s)F(R_t)]$, $F(r):=\int_0^{2\pi}f(re^{i\theta})d\theta$. Under $\mathbb P_x$ the pair
  $(R,A)$ has the law it has under $\mathbb P_{|x|}$ for the radial diffusion $dR=b(R)dt+\sqrt2d\beta$ (paper lem:rep(f)).
- **(D1a)** [proof of D's Theorem D1, first inequality; verified] For $r>0$, $0<s<t$ and Borel $h\ge0$ on $(0,\infty)$:
  $\mathbb E_r[\vartheta(A_t)h(R_t)]\le\mathbb E_r\big[\vartheta(A_s)\int h(\rho)D_{t-s}(R_s,\rho)\rho\,d\rho\big]$ ($\vartheta(A_t)\le\vartheta(A_s)$ and the Markov property of
  $R$ at $s$).
- **(L3.1)** [D Lemma 3.1 and the last step of Theorem D1; verified, all $\gamma>0$] $\mathbb E_r[M_s^2]\le(\sqrt{8s}+\sqrt{r^2+12s})^2\le(r+6.3\sqrt s)^2$
  and $\mathbb E_r[\vartheta(A_s)]\le1+\sqrt\pi\,\mathbb E_r[A_s^{-1/2}]\le12.2+1.78\,r/\sqrt s$.
- **(D1′)** [D Corollary D1′ with fix F2; verified] $\gamma\ge100$, $t\ge2$, $x\ne0$: $p_t(x,y)\le\kappa_\gamma(12.2+1.78|x|/\sqrt{t-1})$ for a.e. $y$.
- **(P4.3)** [D Proposition 4.3 with fix F3; verified] $\gamma\ge100$, $t\ge2$, $|x|\ge2(\gamma t)^{1/2}$: $p_t(x,y)\le18.3\kappa_\gamma+700+680\gamma^{1/4}$ for a.e. $y$.
  (Blind D's Step 4–6 gives the same order for $|x|>4\gamma^{1/2}$ at $t=2$ by a different argument.)
- **(PC)** [A Proposition C with D's fix F3; verified] $p_t(x,y)\le320$ for $|y|\le r_1/2$, $t>\frac18$, every $x$, a.e. $y$ (apply Proposition C,
  stated for $0\le\rho_0\in L^1$ and $t\ge\frac18$, to $\rho_0=$ law of $X_\varepsilon$, $\varepsilon\in(0,t-\frac18)$).
- **(C5.1)** [C Theorem 5.1; verified] $\gamma\ge100$, $t\ge1$: $D_t(r_0,r)\le K_\gamma$ for all $r_0,r>0$.
- **(C4.1)** [C Theorem 4.1; verified] all $\gamma,x,u>0$: $D_u(x,x)\le8/x^2+4/(x\sqrt u)$.
- **(C4.2)** [C Corollary 4.2; verified] $0<y\le z$, $v>0$: $D_v(z,y)=e^{H(y)}q_v(z,y)\le(e^{H(y)-H(z)}D_v(z,z)D_v(y,y))^{1/2}$.
- **(Cδ)** [C Theorem 5.1, case (δ): Lemmas 4.3, 4.4, 4.5; verified] $\gamma\ge100$, $t\ge1$, $r\ge a_1$, $r_0>r$:
  $D_t(r_0,r)\le8/r^2+(4/r)(\sqrt2+2\sqrt{\mathsf A(\gamma)})$.
- **(C4.5)** [C Lemma 4.5; verified up to the value of $C_A$] $\gamma\ge100$, $a\ge a_1$, $r_0>a$: the law of $\tau_a$ under $\mathbb P_{r_0}$, restricted to
  $[\frac12,\infty)$, has a density $\le\mathsf A(\gamma)\le C_A\gamma^{1/2}$.
- **(FP)** [paper eq:firstpassage; verified, used by C and blind D] $0<a<r_0$, $t>0$: $D_t(r_0,y)=\mathbb E_{r_0}[D_{t-\tau_a}(a,y);\tau_a<t]$ for a.e. $y\in(0,a)$.
- **(Sym)** [paper (D1), eq:inward] $q_t$ is symmetric, so $D_t(r_0,r)=e^{H(r)-H(r_0)}D_t(r,r_0)$; in particular $D_t(r_0,r)\le D_t(r,r_0)$ for $r_0\le r$.
- **(H)** $H$ is nonincreasing; $H(0)-H(a_1)\le\frac12$ [C, proof of Thm 5.1]; $|H'|\le\gamma/4$ on $[r_1,\infty)$; $2rH'(r)=-\gamma/2$ for $r\ge1$, so
  $H(r)-H(r/2)=-\frac\gamma4\log2$ for $r\ge2$.
- **(A-L4)** [A Lemma 4; verified first pass] For $V_s=\sqrt2W_s-\beta s$ ($W$ a standard BM) and $\beta,h,u,m>0$:
  $\mathbb P(\sup_{0\le s_1\le s_2\le u}(V_{s_2}-V_{s_1})\ge h)\le\frac{\beta m}{e^{\beta h}-1}+\mathbb P(\sup_{s\le u}(-V_s)\ge m)$, and the last probability is
  $\le e^{-(m-\beta u)^2/(4u)}$ for $m\ge\beta u$.
- **(A1)** [A Theorem A1 at $T=2$; verified, with hostile D's fix F1] $N(\gamma,2)\ge1.2\cdot10^{-4}\gamma^{1/2}$ for $\gamma\ge4\cdot10^8$.
- Standard: strong Markov property of the one-dimensional diffusion $R$ (pathwise unique strong solution, no explosion, no hitting of 0);
  Dambis–Dubins–Schwarz [Revuz–Yor V.1.7].

## 2. Reduction to a one-dimensional problem with two clocks

**Step 0 (time 2).** As in the paper (proof of thm:L, Step 0) and blind D §4.1: if $\mathbb P_z(X_2\in E)\le M|E|$ for every $z\ne0$ and
Borel $E$, then $\|P_t\|_{1\to\infty}\le M$ for all $t\ge2$ (Markov property at $t-2$; $X_{t-2}\ne0$ a.s. for $t>2$; duality, D's fix F2).

**Step 1 (angular domination at the final time).** By (L2.1) with $s=t=2$, for $x\ne0$ and Borel $E$,
$$\mathbb P_x(X_2\in E)\le\frac1{2\pi}\mathbb E_{r_0}\big[\vartheta(A_2)\,g_E(R_2)\big],\qquad r_0:=|x|,\quad g_E(\rho):=\int_0^{2\pi}\mathbf 1_E(\rho e^{i\theta})d\theta,\tag{2.1}$$
and $\int g_E(\rho)\rho\,d\rho=|E|$. Hence it suffices to find $\widetilde M$ with
$$\mathbb E_{r_0}\big[\vartheta(A_2)h(R_2)\big]\le\widetilde M\int h(\rho)\rho\,d\rho\qquad\text{for Borel }h\ge0\text{ supported in the relevant set of radii;}\tag{2.2}$$
then $\mathbb P_x(X_2\in E)\le(\widetilde M/2\pi)|E|$ for $E$ inside the corresponding annular region.
(Remark: (2.1) is sharp — by the mode expansion of the skew product, $\sup_\theta p_t(x,\rho e^{i\theta})$ is exactly the density of
$\frac1{2\pi}\mathbb E[\vartheta(A_t);R_t\in d\rho]$ w.r.t. $\rho\,d\rho$, attained at $\theta=\arg x$; blind D §1.3 and §6. Not used.)

**Step 2 (the two clocks).** For $0<a<r_0$, $h$ supported in $(0,a)$, $\{h(R_2)\ne0\}\subset\{\tau_a<2\}$. Since $A_{\tau_a+v}=A_{\tau_a}+A_v\circ\theta_{\tau_a}$,
the strong Markov property of $R$ at $\tau_a$ gives, for every event $\Omega'\in\mathcal F_{\tau_a}$,
$$\mathbb E_{r_0}\big[\vartheta(A_2)h(R_2);\Omega'\cap\{\tau_a<2\}\big]=\mathbb E_{r_0}\big[\Phi_h(2-\tau_a,A_{\tau_a});\Omega'\cap\{\tau_a<2\}\big],\qquad
\Phi_h(v,\alpha):=\mathbb E_a\big[\vartheta(\alpha+A_v)h(R_v)\big].\tag{2.3}$$
$\Phi_h$ is jointly Borel and nonincreasing in $\alpha$ ($\vartheta$ decreases). The point of (2.3), compared with Theorem D1: the angular
weight is evaluated at the final time, and the decomposition at $\tau_a$ keeps **both** the angular spread accumulated before the hit
($\alpha=A_{\tau_a}$) and the spread accumulated after it ($A_v$).

## 3. Three lemmas

**Shells.** Let $\gamma\ge100$, $\mathcal L:=\{a_1\}\cup(\mathbb Q\cap(a_1,\infty))$, $S_{a_1}:=[r_1/2,a_1)$ and $S_a:=[\max(a_1,a-2/\gamma),a)$ for
$a\in\mathcal L\setminus\{a_1\}$.
(S1) $\bigcup_{a\in\mathcal L}S_a\supset[r_1/2,\infty)$ (every $\rho\ge a_1$ has a rational $a\in(\rho,\rho+2/\gamma)$).
(S2) For $a\in\mathcal L$ and $\rho\in S_a$: $H(\rho)-H(a)\le\frac12$ and $a/2.3\le\rho<a$.
*Proof of (S2).* For $a=a_1$: $H(\rho)-H(a_1)\le H(0)-H(a_1)\le\frac12$ by (H), and $a_1/\rho\le a_1/(r_1/2)=2+2\sqrt2\gamma^{-1/2}\le2.283$. For
$a>a_1$: $[\rho,a]\subset[r_1,\infty)$ and $|H'|\le\gamma/4$ there, so $H(\rho)-H(a)\le\frac\gamma4(a-\rho)\le\frac12$; and $a/\rho\le1+2/(\gamma a_1)\le1.03$. ∎

**Lemma E2 (upcrossing).** Let $\gamma>8$, $\beta_0:=\gamma/2-4$, $c\ge1$, $0<r\le c$, $V>0$. Then
$$\mathbb P_r(\tau_{2c}<V)\le\varepsilon(\gamma,V):=\frac{\beta_0^2V/16+\beta_0^{3/2}(3V)^{1/2}/8}{e^{3\beta_0/16}-1}+e^{-3\beta_0/16}.$$
For $\gamma\ge100$ and $V\le2$: $\varepsilon(\gamma,V)\le C\gamma^2e^{-3\gamma/32}$.

*Proof.* Paths from $r\le c$ pass $c$ before $2c$; by the strong Markov property at $\tau_c$,
$\mathbb P_r(\tau_{2c}<V)\le\mathbb P_c(\tau_{2c}<V)$, so let $r=c$. Write $\tau':=\tau_{2c}$, $Z=R^2$; by lem:rep(f),
$dZ=(4+2RH'(R))du+dN$ with $N=2\sqrt2\int R\,d\beta$, $d\langle N\rangle=8Z\,du$. On $\{\tau'<V\}$ let $\sigma:=\max\{u\le\tau':R_u=c\}$. On
$[\sigma,\tau']$ we have $c\le R\le2c$, so $R\ge1$, $2RH'(R)=-\gamma/2$ by (H), and $d\langle N\rangle\le32c^2du$. Hence
$$3c^2=Z_{\tau'}-Z_\sigma=-\beta_0(\tau'-\sigma)+N_{\tau'}-N_\sigma,\qquad \langle N\rangle_{\tau'}-\langle N\rangle_\sigma\le32c^2(\tau'-\sigma).$$
By Dambis–Dubins–Schwarz, $N=W(\langle N\rangle)$ for a standard BM $W$ (on an extension). Put $\lambda:=\beta_0/(32c^2)$, $Y(s):=W(s)-\lambda s$,
$S_1:=\langle N\rangle_\sigma\le S_2:=\langle N\rangle_{\tau'}$. Then $Y(S_2)-Y(S_1)\ge3c^2+\beta_0(\tau'-\sigma)-\lambda(S_2-S_1)\ge3c^2$, and
$S_2\le8(2c)^2\tau'<u:=32c^2V$ (as $R\le2c$ on $[0,\tau']$). So $\{\tau'<V\}$ is contained in the event that $Y$ has a drawup $\ge3c^2$ on
$[0,u]$, i.e. that $V_s:=\sqrt2Y(s)=\sqrt2W(s)-\beta s$, $\beta:=\sqrt2\lambda$, has a drawup $\ge h:=3\sqrt2c^2$ on $[0,u]$. Apply (A-L4) with
$m:=\beta u+2\sqrt{uL}$, $L:=3\beta_0/16$: here $\beta h=6\lambda c^2=3\beta_0/16$ and
$\beta m=2\lambda^2u+2\sqrt2\lambda\sqrt{uL}=\frac{\beta_0}{16c^2}(\beta_0V+8c\sqrt{VL})\le\frac{\beta_0}{16}(\beta_0V+8\sqrt{VL})$ (as $c\ge1$), which equals
the numerator of $\varepsilon$; the second term of (A-L4) is $\le e^{-L}$. The asymptotic form: $\beta_0\in[\gamma/2.2,\gamma/2]$ for $\gamma\ge100$. ∎

**Lemma E3 (radial kernel next to the level).** For $a\in\mathcal L$, $\rho\in S_a$ and every $v>0$ (all $\gamma\ge100$):
$$D_v(a,\rho)\le e^{1/4}\cdot2.3\,\Big(\frac8{a^2}+\frac4{a\sqrt v}\Big)\le2.954\Big(\frac8{a^2}+\frac4{a\sqrt v}\Big).$$
*Proof.* (C4.2) with $z=a$, $y=\rho\le a$, then (C4.1) at $a$ and at $\rho$, and (S2):
$D_v(a,\rho)\le e^{1/4}\big((\frac8{a^2}+\frac4{a\sqrt v})(\frac8{\rho^2}+\frac4{\rho\sqrt v})\big)^{1/2}$, and
$\frac8{\rho^2}+\frac4{\rho\sqrt v}\le2.3^2(\frac8{a^2}+\frac4{a\sqrt v})$ because $\rho\ge a/2.3$. ∎

**Lemma E4 (integrated angular-weighted kernel from the circle).** Let $\gamma\ge100$, $a\in\mathcal L$, $b:=2\max\{a,1\}$, $h\ge0$ Borel supported in
$S_a$, $\alpha>0$, $V>0$, and $\Phi_h$ as in (2.3). Then for all $v>0$
$$\Phi_h(v,\alpha)\le\int h(\rho)\Big[\big(1+\sqrt\pi(\alpha+v/b^2)^{-1/2}\big)D_v(a,\rho)+\vartheta(\alpha)\,g_\rho(v)\Big]\rho\,d\rho,\qquad g_\rho(v):=\mathbb E_a\big[D_{v-\tau_b}(b,\rho);\tau_b<v\big],\tag{3.1}$$
and
$$\int_0^V\Phi_h(v,\alpha)\,dv\le2.954\Big[J(V)+\sqrt\pi\Big(\frac{16b\sqrt V}{a^2}+\frac{8b}a\operatorname{arcsinh}\sqrt{\frac V{b^2\alpha}}\Big)+\vartheta(\alpha)\,\varepsilon(\gamma,V)\,J(V)\Big]\int h(\rho)\rho\,d\rho,\tag{3.2}$$
with $J(V):=8V/a^2+8\sqrt V/a$.

*Proof.* Split $\Phi_h(v,\alpha)$ on $\{\tau_b\ge v\}$ and $\{\tau_b<v\}$ (process started at $a<b$).
On $\{\tau_b\ge v\}$, $R_u\le b$ for $u\le v$, so $A_v\ge v/b^2$ and $\vartheta(\alpha+A_v)\le\vartheta(\alpha+v/b^2)\le1+\sqrt\pi(\alpha+v/b^2)^{-1/2}$; and
$\mathbb E_a[h(R_v)]=\int hD_v(a,\cdot)\rho\,d\rho$. On $\{\tau_b<v\}$, $\vartheta(\alpha+A_v)\le\vartheta(\alpha)$, and by the strong Markov property at
$\tau_b$, $\mathbb E_a[h(R_v);\tau_b<v]=\mathbb E_a[\int h(\rho)D_{v-\tau_b}(b,\rho)\rho\,d\rho;\tau_b<v]$. Tonelli gives (3.1).
Integrate (3.1) over $v\in(0,V]$. First part: by Lemma E3,
$\int_0^V(1+\sqrt\pi(\alpha+v/b^2)^{-1/2})D_v(a,\rho)dv\le2.954\int_0^V(1+\sqrt\pi(\alpha+v/b^2)^{-1/2})(\frac8{a^2}+\frac4{a\sqrt v})dv$, and
$\int_0^V(\alpha+v/b^2)^{-1/2}dv\le2b\sqrt V$, $\int_0^V(\alpha+v/b^2)^{-1/2}v^{-1/2}dv=b\int_0^V(b^2\alpha+v)^{-1/2}v^{-1/2}dv=2b\operatorname{arcsinh}\sqrt{V/(b^2\alpha)}$
(substitute $v=b^2\alpha\sinh^2\theta$). Second part: by Tonelli and the strong Markov property,
$\int_0^Vg_\rho(v)dv=\mathbb E_a[\int_{\tau_b}^VD_{v-\tau_b}(b,\rho)dv;\tau_b<V]\le\mathbb P_a(\tau_b<V)\int_0^VD_w(b,\rho)dw$. By (FP) at level $a$ from $b>a$,
for a.e. $\rho\in(0,a)$ and all $w$, $D_w(b,\rho)=\mathbb E_b[D_{w-\tau_a}(a,\rho);\tau_a<w]$, so $\int_0^VD_w(b,\rho)dw\le\int_0^VD_u(a,\rho)du\le2.954J(V)$ (Lemma E3).
Finally $\mathbb P_a(\tau_b<V)\le\varepsilon(\gamma,V)$ by Lemma E2 with $c=\max\{a,1\}\ge1$, $r=a\le c$. ∎

*Why (3.2) is the right replacement of (M2D).* $2\pi\Phi_h(v,\alpha)/\int h\rho\,d\rho$ is the planar density at radius $\rho$ produced by the
initial law "radius $a$, angle wrapped-normal with variance $2\alpha$" (mode expansion). (M2D) took instead the supremum over the
starting point on the circle ($\alpha=0$), whose time integral diverges on the diagonal (hostile D §6.3). With $\alpha>0$ the bound (3.2)
is $O(1+\log(1/\alpha))$ and **does not contradict** the on-diagonal lower bound $p_v(y,y)\ge0.008/v$ ($v\le2\gamma^{-2}$, hostile D §6.3),
because it keeps the angular distribution of the hitting point, as hostile D §6.3 requires of a correct reformulation: the angular density is at most
$\vartheta(\alpha)/2\pi\lesssim\alpha^{-1/2}$, so the small times $v\lesssim\alpha$ contribute $\alpha^{-1/2}\int_0^{b^2\alpha}v^{-1/2}dv/a=O(1)$, and the
logarithm comes from $b^2\alpha\le v\le V$, where both the angular and the radial spreading act (each $\asymp v^{-1/2}$).

## 4. The main case

**Proposition E5.** Let $\gamma\ge100$, $a\in\mathcal L$, $b=2\max\{a,1\}$, and $x$ with $r_0:=|x|\in[2a,2\sqrt{2\gamma})$. Then for every Borel
$E\subset\{y:|y|\in S_a\}$,
$$\mathbb P_x(X_2\in E)\le M_a|E|,\qquad M_a\le C\big(\gamma^{1/2}\log\gamma+\gamma^{1/4}a\big),$$
with an absolute constant $C$.

*Proof.* By §2 it suffices to prove (2.2) for $h\ge0$ supported in $S_a\subset(0,a)$. Put $\tau:=\tau_a$ (note $r_0>a\ge a_1$, and $r_0\ge2a_1>1$),
$G:=\{M_{1/2}\le2r_0\}\in\mathcal F_{1/2}$ and $\alpha_0:=1/(8r_0^2)$. The events $\Omega_1:=G^c$, $\Omega_2:=G\cap\{\frac12\le\tau<2\}$, $\Omega_3:=\{\tau<\frac12\}$ cover
$\{\tau<2\}\supset\{h(R_2)\ne0\}$.

*(i) $\Omega_1$: an exponentially rare event, handled at the fixed time $\frac12$.* By (D1a) with $s=\frac12$, $t=2$, restricted to $G^c\in\mathcal F_{1/2}$
(the Markov property at $\frac12$ applies on $\mathcal F_{1/2}$-events), and (C5.1) at time $\frac32$:
$\mathbb E_{r_0}[\vartheta(A_2)h(R_2);G^c]\le K_\gamma\,\mathbb E_{r_0}[\vartheta(A_{1/2});G^c]\int h\rho\,d\rho$. By Cauchy–Schwarz,
$\vartheta^2\le2+2\pi/\alpha$, $A_{1/2}\ge\frac12M_{1/2}^{-2}$ and (L3.1): $\mathbb E[\vartheta(A_{1/2})^2]\le2+4\pi(r_0+4.46)^2$, so
$\mathbb E[\vartheta(A_{1/2});G^c]\le(17.3+3.55r_0)\,\mathbb P_{r_0}(G^c)^{1/2}$. Since $G^c\subset\{\tau_{2r_0}<\frac12\}$ and $r_0\ge1$, Lemma E2 gives
$\mathbb P(G^c)\le\varepsilon(\gamma,\frac12)$. Contribution: $K_\gamma(17.3+10.1\gamma^{1/2})\varepsilon(\gamma,\frac12)^{1/2}\le C\gamma^{7/4}e^{-3\gamma/64}\le C'$.

*(ii) $\Omega_3$: the hit happens early; a fixed-time split after the hit.* $\Omega_3\in\mathcal F_\tau$, so by (2.3) and monotonicity in $\alpha$,
$\mathbb E[\vartheta(A_2)h(R_2);\Omega_3]\le\sup_{v\in(3/2,2]}\Phi_h(v,0)$. For $v\in(\frac32,2]$, (D1a) from $a$ with $s=v-1\in(\frac12,1]$, (C5.1) at time
$1$, and (L3.1): $\Phi_h(v,0)=\mathbb E_a[\vartheta(A_v)h(R_v)]\le K_\gamma(12.2+1.78a/\sqrt{v-1})\int h\rho\,d\rho\le K_\gamma(12.2+2.52a)\int h\rho\,d\rho$.

*(iii) $\Omega_2$: the main term.* $\Omega_2\in\mathcal F_\tau$ ($G\cap\{\tau\ge\frac12\}\in\mathcal F_\tau$ because $G\in\mathcal F_{1/2}$). On $\Omega_2$,
$A_\tau\ge A_{1/2}\ge\frac12M_{1/2}^{-2}\ge\alpha_0$. By (2.3) and monotonicity,
$\mathbb E[\vartheta(A_2)h(R_2);\Omega_2]\le\mathbb E[\Phi_h(2-\tau,\alpha_0);\frac12\le\tau<2]\le\mathsf A(\gamma)\int_0^{3/2}\Phi_h(v,\alpha_0)\,dv$, by (C4.5)
(density of $\tau$ on $[\frac12,2)$ at most $\mathsf A(\gamma)$; $a\ge a_1$, $r_0>a$). Apply (3.2) with $V=\frac32$, $\alpha=\alpha_0$:
- $J(\frac32)\le12/r_1^2+4\sqrt6/r_1\le37.9$ (as $a\ge r_1$); $b/a^2\le4$ and $b/a\le2\sqrt2$ (if $a<1$: $b=2$, $a\ge r_1$; if $a\ge1$: $b=2a$);
- $V/(b^2\alpha_0)=12r_0^2/b^2<24\gamma$ (as $r_0^2<8\gamma$, $b\ge2$), and $\operatorname{arcsinh}z\le\log(3z)$ for $z\ge1$, so
  $\frac{8b}a\operatorname{arcsinh}\sqrt{V/(b^2\alpha_0)}\le11.4\log(216\gamma)$;
- $\vartheta(\alpha_0)\le1+\sqrt{8\pi}\,r_0\le1+14.2\gamma^{1/2}$.

Hence $\int_0^{3/2}\Phi_h(v,\alpha_0)dv\le2.954\big[37.9+\sqrt\pi(78.4+11.4\log(216\gamma))+37.9(1+14.2\gamma^{1/2})\varepsilon(\gamma,\tfrac32)\big]\int h\rho\,d\rho$,
and $\gamma^{1/2}\varepsilon(\gamma,\frac32)\le C\gamma^{5/2}e^{-3\gamma/32}\le C'$. So the $\Omega_2$ contribution is $\le\mathsf A(\gamma)(C_1+C_2\log\gamma)\le C\gamma^{1/2}\log\gamma$.

Summing (i)–(iii): (2.2) holds with $\widetilde M\le C(\gamma^{1/2}\log\gamma+K_\gamma a+1)$, and $K_\gamma\le636\gamma^{1/4}$. ∎

**Where the logarithm comes from, and where D2 lost $\gamma^{1/4}$.** In (iii) the integrand is
$\mathsf A(\gamma)\times(\alpha_0+v/b^2)^{-1/2}\times a^{-1}v^{-1/2}$: arrival density $\gamma^{1/2}$, angular concentration after the hit, radial
spreading after the hit. Its integral is $\gamma^{1/2}\log(r_0^2/b^2)\lesssim\gamma^{1/2}\log\gamma$. This is constructor A's heuristic (§8.1 of
`constructor_A.md`) made rigorous, with the arrival window replaced by the density bound of $\tau_a$ and the Neumann kernel replaced by the
on-diagonal resistance bound (C4.1). Theorem D1 instead multiplied $\sup\vartheta\asymp\gamma^{1/2}$ (angular concentration at a fixed time,
before arrival) by $\sup D\asymp\gamma^{1/4}$ (the radial burst), losing the correlation between the two.

## 5. Proof of Theorem E

By Step 0 it suffices to show $\mathbb P_x(X_2\in E)\le M|E|$ for every $x\ne0$, Borel $E$, with $M=C\gamma^{1/2}\log\gamma$. Fix $x$, $r_0=|x|$.
Split $E$ into Borel pieces according to the cases below (and, in cases (c)–(d), according to a disjointification $\{S'_a\}_{a\in\mathcal L}$ of the
countable cover (S1), $S'_a\subset S_a$); since each bound is of the form $M_{\rm piece}|E_{\rm piece}|$, they add up.

(a) **Far starts** $r_0\ge2\sqrt{2\gamma}=2(\gamma\cdot2)^{1/2}$: (P4.3) gives $p_2(x,\cdot)\le18.3\kappa_\gamma+700+680\gamma^{1/4}=O(\gamma^{1/4})$ a.e.

From now on $r_0<2\sqrt{2\gamma}$.

(b) **Targets in the plateau core** $|y|\le r_1/2$: (PC) gives $\le320$.

(c) **Large targets** $|y|=r\ge\gamma^{1/4}$ ($\ge\sqrt{10}$). By (D1a)/(L2.1) with $s=1$, $t=2$ (the first inequality of D1):
$p_2(x,y)\le\frac1{2\pi}\mathbb E_{r_0}[\vartheta(A_1)]\sup_{\rho>0}D_1(\rho,r)$ for a.e. such $y$. Now $\mathbb E\vartheta(A_1)\le12.2+1.78r_0\le12.2+5.04\gamma^{1/2}$ (L3.1),
and for $r\ge\sqrt{10}$:
- $\rho>r$: (Cδ) gives $D_1(\rho,r)\le8/r^2+(4/r)(\sqrt2+2\sqrt{\mathsf A})$; $\rho=r$: (C4.1) gives $\le8/r^2+4/r$;
- $r/2\le\rho<r$: (Sym) and (Cδ) with target $\rho\ge r/2>a_1$: $D_1(\rho,r)\le D_1(r,\rho)\le32/r^2+(8/r)(\sqrt2+2\sqrt{\mathsf A})$;
- $\rho<r/2$: (Sym), (H) ($r/2\ge1$, $H(\rho)\ge H(r/2)$) and (C5.1): $D_1(\rho,r)=e^{H(r)-H(\rho)}D_1(r,\rho)\le2^{-\gamma/4}K_\gamma$.

With $r\ge\gamma^{1/4}$ and $\mathsf A\le C_A\gamma^{1/2}$: $\sup_\rho D_1(\rho,r)\le3.2+3.6+16\sqrt{C_A}+2^{-\gamma/4}K_\gamma=O(1)$, so $p_2(x,y)=O(\gamma^{1/2})$.

(d) **Targets** $r_1/2<|y|<\gamma^{1/4}$, piece $|y|\in S'_a$ ($a\in\mathcal L$; then $a<\gamma^{1/4}+2/\gamma$):
- if $r_0<2a$: (D1′) gives $p_2(x,\cdot)\le\kappa_\gamma(12.2+1.78r_0)\le\kappa_\gamma(12.3+3.56\gamma^{1/4})=O(\gamma^{1/2})$ (this includes all targets with
  $|y|>r_0$);
- if $r_0\ge2a$: Proposition E5 gives $M_a\le C(\gamma^{1/2}\log\gamma+\gamma^{1/4}a)=O(\gamma^{1/2}\log\gamma)$.

All bounds are $\le C\gamma^{1/2}\log\gamma$ for $\gamma\ge100$ ($\log\gamma\ge4.6$). $x=0$ is a null set (Step 0 needs only $z\ne0$). ∎

*Remark (one explicit constant; not optimized, owner directive).* Collecting the displayed numbers (with $\frac1{2\pi}$ from (2.1)),
$C=4.3\cdot10^3$ works for all $\gamma\ge100$ with $C_A=60$, and $C=776$ with $C_A=7.76$; the worst case is $\gamma=100$, and the asymptotic
constant is about $570$ (resp. $74$). The arithmetic, including the exponentially small terms (term (i) is $\le3.5\cdot10^4$ and the excursion
part of (iii) $\le275$ for all $\gamma\ge100$), is in `code_E/constants_E.py` (output `code_E/constants_E_out.txt`; each ratio is evaluated on
$\gamma\in[10^2,10^{12}]$ and is nonincreasing beyond, every term being a power of $\gamma$ at most $\gamma^{1/2}$ times a function nonincreasing in $\gamma$, divided by $\gamma^{1/2}\log\gamma$).
The true value is far smaller (§7: about $0.05\gamma^{1/2}$ at $\gamma\le1600$).

*Proof of Corollary E1.* Theorem E at $t=2$ and (A1). Then $\frac12\log\gamma+\log(1.2\cdot10^{-4})\le\log N(\gamma,2)\le\frac12\log\gamma+\log\log\gamma+\log C$. ∎

*Data class.* As in Theorem D2: $\|P_t\rho_0\|_\infty\le\|P_t\|_{1\to\infty}\|\rho_0\|_1$ for every $\rho_0\in L^1$, signed or not.

## 6. What is not proved; the next missing lemmas

1. **Is the factor $\log\gamma$ needed?** Theorem A1 gives $c\gamma^{1/2}$, Theorem E gives $C\gamma^{1/2}\log\gamma$. The target of this pass
   ($\gamma^{1/2}(\log\gamma)^C$) is reached with $C=1$; what remains is the matching lower bound. *Smallest missing statement* (not attempted):

   **Lemma L (missing).** For $\gamma$ large there are $x$ ($|x|\asymp\gamma^{1/2}$), $y$ ($|y|\approx r_1$) with $p_2(x,y)\ge c\,\gamma^{1/2}\log\gamma$.

   Ingredients it would need, read off from the proof of Proposition E5 (where the logarithm is $\int_{b^2\alpha}^{V}dv/v$):
   (L-a) a lower bound $\gtrsim\gamma^{1/2}$ for the density of $\tau_1$ on a window of length $\asymp\gamma^{-1/2}$ (the arrival law is
   $N(T,8T^2/\gamma)$ to leading order, A's Lemma 2b); (L-b) concentration of the pre-arrival clock, $A_{\tau_1}\le C\gamma^{-1}\log\gamma$ with
   probability $\ge\frac12$ (deterministically $A_{\tau_1}\approx\frac2\gamma\log|x|^2$); (L-c) lower bounds $D_v(1,\rho)\gtrsim v^{-1/2}$ and
   $\mathbb E_1[e^{-l^2A_v}\,|\,R_v\approx\rho]\gtrsim e^{-Cl^2v}$ for $\rho$ at the rim and $\gamma^{-1}\log\gamma\lesssim v\lesssim\gamma^{-1/2}$ (after
   $O(\gamma^{-1}\log\gamma)$ the particle sits in the plateau next to the rim, A's Lemma 5, where the kernel is close to a reflected planar
   heat kernel). Then $\int\gamma^{1/2}v^{-1}dv$ over that range is $\asymp\gamma^{1/2}\log(\gamma^{1/2}/\log\gamma)$.
   *Evidence for:* this is constructor A's boundary-source model (§8.1 of `constructor_A.md`), whose point peaks at $T=1$ grow like
   $0.088,0.102,0.120,0.140\times\gamma^{1/2}$ for $\gamma=10^3,\dots,10^6$ and match $\gamma^{1/2}(\log\frac{\sigma}{r_1^2V}+1.64)/44.5$ within 3%
   (A §8.2; the first hostile audit notes that numerics alone cannot separate this from $\gamma^{0.57}$).
   *Evidence against / caution:* at $t=2$ and $\gamma\le1600$ our values (§7) do not grow (0.057, 0.054, 0.052), whereas A's model (with $T=2$, $|x|^2\approx\gamma$) predicts
   roughly $+27\%$ for $\max\sup_yp_2/\gamma^{1/2}$ between $\gamma=100$ and $1600$; the runs are coarse (grid in $|x|$, $dt=10^{-3}$), so this
   is weak evidence. Unlike (M2D), Lemma L is not contradicted by any known bound: it is consistent with Theorem E and with $p_v(y,y)\gtrsim1/v$.
2. **$N(\gamma,1)$ and $T\in(1,2)$.** Theorem E uses (C5.1) at times $\ge1$ in (i), (ii) and in (c), and (P4.3) needs $t\ge2$. For Theorem thm:L
   the paper's Remark rem:Ltimes passes to $T\in(1,2]$; here the transfer is not immediate: at time $T<2$ the hits with $\tau_a\in[T-1,\frac12)$
   are covered neither by the density bound (C4.5) (only on $[\frac12,\infty)$) nor by the fixed-time split of (ii) (which needs $T-\tau_a-1$
   bounded below). Probably $C(T)\gamma^{1/2}\log\gamma$ holds for every $T>1$, but this is **not checked — not claimed**. For $t\ge1$ the
   obstruction is the radial bound at times $<1$ (as for D2′).
3. **Constants.** Not pursued (owner directive). The numerics suggest the true constant at $t=2$ is about $0.05\gamma^{1/2}$.

## 7. Numerics (evidence only)

`code_E/run_peaks.py` imports blind D's solver `code_blind_D/radial_modes.py` (exact angular-mode sum of the skew product: exponentially
fitted finite volumes, backward Euler $dt=10^{-3}$, modes until relative size $10^{-7}$) and evaluates $\sup_yp_2(x,y)$ for starts near the
maximizer $|x|\approx0.95\gamma^{1/2}$. One thread; each run under 10 minutes.

| $\gamma$ | $\max_{|x|}\sup_yp_2$ | $/\gamma^{1/2}$ | $/(\gamma^{1/2}\log\gamma)$ | maximizing $|x|$ (grid) | source |
|---|---|---|---|---|---|
| 100 | 0.573 | 0.057 | 0.0124 | 8.5 | blind D |
| 400 | 1.079 | 0.054 | 0.0090 | 19 | blind D |
| 1600 | 2.084 | 0.052 | 0.0071 | 38 | `code_E/out_peaks_1600.txt` |

Precision: coarse grids in $|x|$ and $t$ (the arrival window, of width $\approx\sqrt{8T^2/\gamma}\approx0.13$ at $\gamma=1600$, $T\approx1.8$,
is resolved by about 130 time steps, but backward Euler adds numerical diffusion of order $b^2dt$ where the drift $b\approx-\gamma/(4r)$ is
large); these numbers are estimates of the supremum at $t=2$ only, on a grid of starts. They are consistent with $\gamma^{1/2}$ times a
slowly varying factor and far below the proved bound. They do not decide whether the factor $\log\gamma$ is present (§6.1).

**[failed] $\gamma=6400$** (`code_E/out_peaks_6400.txt`, starts $|x|\in\{70,73,76,79\}$): the computed maxima ($0.20$ at $r\approx7.8$, down to
$0.04$) sit far outside the rim, although the deterministic arrival time at $r=1$ from $|x|=70$ is $(70^2-1)/(\gamma/2-4)\approx1.53<2$. The time
step $dt=10^{-3}$ is too coarse for the drift $\approx-1600/r$ (the implicit Euler step of $\dot r=-k/r$ has no solution once $r^2<4k\,dt=6.4$),
so the mass is not transported correctly; a finer step would exceed the 10-minute budget. The run is discarded.

## 8. Novelty

The skew product and its Feynman–Kac form are standard (hostile D §8). New here, as far as we can tell: the **two-clock decomposition**
(2.3) at the hitting time of a circle chosen within $H$-distance $\frac12$ of the target, which (a) keeps the angular clock at the final time
instead of a fixed intermediate time (Theorem D1), (b) uses the pre-hit clock only as a regularizer $\alpha\gtrsim|x|^{-2}$, and (c) bounds the
post-hit radial kernel by the one-ball on-diagonal bound (C4.1) through Lemma E3 — the step where choosing the level next to the
target is essential (for a level at bounded $H$-distance the Cauchy–Schwarz factor $e^{(H(\rho)-H(a))/2}$ would be $e^{c\gamma}$). The resulting
bound $\gamma^{1/2}\log\gamma$ for all data and the identification $\beta_2=\frac12$ are new for this problem as far as we can tell (the current
paper draft, Corollary cor:M, and pass 4 place the exponent in $[\frac12,\frac34]$; none of the 17 works citing KNRY checked in hostile D §8
addresses the $L^1\to L^\infty$ constant). A literature re-check of the citing works is advisable before publication.
The paper's discussion after Problem prob:exponent anticipates the mechanism ("the angle keeps spreading after the arrival at the rim")
and suggests that a two-dimensional analogue of Theorem thm:F seems to be needed. The proof above shows it is not: in the skew product
the near-diagonal problem splits into the one-dimensional resistance bound (C4.1) for the radius and the angular clock for the angle,
and the pre-arrival angular spread $\alpha\ge1/(8|x|^2)$ removes the two-dimensional diagonal singularity at the cost of one logarithm.

## 9. Ledger

| # | Claim | Status |
|---|---|---|
| E0 | Reduction (2.1)–(2.3): angular weight at the final time, two clocks at $\tau_a$ | [proved] §2 (from verified L2.1, strong Markov) |
| E-S | shells $S_a$: cover $[r_1/2,\infty)$; $H(\rho)-H(a)\le\frac12$, $\rho\ge a/2.3$ | [proved] §3 |
| E2 | upcrossing $\mathbb P_r(\tau_{2c}<V)\le\varepsilon(\gamma,V)\le C\gamma^2e^{-3\gamma/32}$, $c\ge1$ | [proved] §3 (DDS + A's Lemma 4) |
| E3 | $D_v(a,\rho)\le2.954(8/a^2+4/(a\sqrt v))$ for $\rho\in S_a$, all $v>0$, all $\gamma\ge100$ | [proved] §3 (C4.1, C4.2) |
| E4 | integrated angular-weighted kernel from the circle: $O(1+\log^+(V/\alpha)+\vartheta(\alpha)\varepsilon)$ — the correct form of (M2D) | [proved] §3 |
| E5 | main case $2a\le|x|<2\sqrt{2\gamma}$: $M_a\le C(\gamma^{1/2}\log\gamma+\gamma^{1/4}a)$ | [proved] §4 |
| **E** | **$\gamma\ge100$, $t\ge2$: $\|P_t\|_{1\to\infty}\le C\gamma^{1/2}\log\gamma$** | **[proved]** §5 |
| **E1** | **$\beta_2=\lim\log N(\gamma,2)/\log\gamma=\frac12$** (with A1) | **[proved]** §5 |
| E-Q2b | delay: coefficient of $\log\gamma$ on the route of Remark 6.3 is exactly $1/c$ (up to $\log\log\gamma$) | [conditional on rem:route, start time 2] §0 |
| E-const | explicit $C=4.3\cdot10^3$ ($C_A=60$) in Theorem E | [arithmetic, `code_E/constants_E.py`] §5 remark |
| E-num | $\max\sup p_2/\gamma^{1/2}=0.057,0.054,0.052$ ($\gamma=100,400,1600$) | [numerical] §7 |
| E-num′ | $\gamma=6400$ run | [failed] under-resolved in time, discarded (§7) |
| E-log | lower bound $\gtrsim\gamma^{1/2}\log\gamma$ (Lemma L) | open; ingredients (L-a)–(L-c) and evidence in §6.1 |
| E-T | $T\in(1,2)$, $N(\gamma,1)$ | not claimed (§6.2) |
