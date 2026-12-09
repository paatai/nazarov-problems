# Blind reconstruction B — chemotaxis-bound (N178), claims R1–R3

Role: blind reconstructor B (second pass), from `blind_statements_B.md`. Date 2026-12-09.

## Verdict summary

**Level reached: 3** (R1, R2 and R3 all reconstructed with my own proofs). I found no claim to be false.

| claim | status | what is proved here |
|---|---|---|
| R1 (Theorem K) | **[proved]** | $e^{H(0)}q_u(x,x)\le\max\{8x^{-2},\,4x^{-2}+4x^{-1}u^{-1/2}\}\le 8x^{-2}+4x^{-1}u^{-1/2}$ for all $\gamma>0$, $0<x\le r_1$, $u>0$ |
| R2 (Theorem P) | **[proved]** | $\sup_{\lvert x\rvert\le r_1}P_t\rho_0\le\max\{320,\,5.1+7.0\gamma^{1/4}\}\le 320+34\gamma^{1/4}$; hitting-time bound $\le 5.2\gamma^{1/4}\le 25\gamma^{1/4}$; unconditional form $\max\{320,\,5.1+2.52\gamma^{1/2}\}\le 320+2.6\gamma^{1/2}$ |
| R3 (Corollary LB) | **[proved]**, stronger | already for $\gamma\ge10^8$ (not only $\ge 4\cdot10^{20}$), $1\le T\le10^{-4}\gamma^{1/2}$: $\sup_{\lvert x\rvert<r_1}P_T\rho_0\ge 4.9\cdot10^{-3}\gamma^{1/4}T^{-1/2}$ ($\ge 2\cdot10^{-3}\gamma^{1/4}T^{-1/2}$) |

The proofs use, from the paper, only: the model and the formulas for $H$, Lemma `rep` (a)–(f), Lemma `arrival`,
Lemma `capture`(b), Proposition C and the proof of Theorem A, Step 1. I re-checked the proofs of all of these that I use
(Section 7). Literature used: Sturm–Liouville theory and Dirichlet forms of one-dimensional diffusions, the Gamma law of the
hitting time of $0$ for a squared Bessel process of negative dimension (Göing-Jaeschke–Yor), and Girsanov's theorem.

**Reading log.** Read: `targets/ROLES.md`, `blind_statements_B.md`, the whole of `paper/chemotaxis-bound/main.tex`, and
`NOTE.md` (the file was opened in one read; its §§4–7 contain only statements and ledger lines, no proofs; the ledger line
names the rim kernel bound as the missing lemma, which is also Problem `prob:kernel` of the paper). Not read: `constructor_A.md`,
`constructor_B.md`, `code_A/`, `code_B/`, any audit file, the earlier `blind_reconstruction.md`, the paper's `code/`,
`REVISIONS.md`, `STATUS.md`, and the git history. Hence no comparison with the constructor's written proof was possible; the
verdicts below are on the claims.

---

## 0. Conventions and normalisations

* $r_1=2^{-1/2}$, $h(r):=H(0)-H(r)\ge0$. From (4.11): $h=0$ on $[0,r_1]$;
  $h(r)=\frac\gamma4\big(r^2-\frac12-\log(\sqrt2\,r)\big)$ on $[r_1,1]$; $h(r)=h(1)+\frac\gamma4\log r$ on $[1,\infty)$,
  $h(1)=\frac\gamma8(1-\log2)=0.03843\,\gamma$.
* $w(r):=re^{H(r)}$, $m(dr):=w(r)\,dr$ (the paper's symmetrising measure), scale $s(r):=\int_{r_1}^r dv/w(v)$.
  The radial process of Lemma `rep`(f), $dR=b(R)\,dt+\sqrt2\,d\beta$, $b=H'+1/r=(\log w)'$, has generator
  $$Lf=f''+bf'=\frac1w\,(wf')'=\frac{d}{dm}\frac{d}{ds}f ,$$
  with **no factor $\tfrac12$**: $m$ is exactly the measure of Problem `prob:kernel`. Dirichlet form
  $\mathcal E(f,f)=\int|f'|^2w\,dr=\int(df/ds)^2ds$.
* $s(0+)=-\infty$ (as $s'=e^{-H(0)}/r$ near $0$) and $s(\infty)=+\infty$ (as $s'=r^{\gamma/4-1}$ for $r\ge1$); $R$ never hits $0$
  (Lemma `rep`(f)) and does not explode ($R=|X|$, $X$ has a bounded drift).
* $q_u(x,y)$ is the transition density of $R$ with respect to $m$: $P_x(R_u\in dy)=q_u(x,y)\,m(dy)$. We use the
  *minimal version* of (F2) below; any continuous version satisfies the same pointwise bounds (a continuous function that is
  $\le$ a continuous function a.e. is $\le$ it everywhere), and any version satisfying Chapman–Kolmogorov has the same diagonal.
* $\kappa:=\gamma(1+r_1)/2=0.85355\,\gamma$. Elementary facts about $h$, used repeatedly:
  * **(H1)** on $[r_1,1]$: $h'(v)=\gamma\frac{(v-r_1)(v+r_1)}{2v}\ge\kappa(v-r_1)$, since $\frac{v+r_1}{2v}\ge\frac{1+r_1}2$ for
    $v\le1$. Hence $h(y)-h(r)\ge\frac\kappa2\big((y-r_1)^2-(r-r_1)^2\big)$ for $r_1\le r\le y\le1$, and $h(y)\ge\frac\kappa2(y-r_1)^2$.
  * **(H2)** $h(z)\le\frac\gamma2(z-r_1)^2$ for all $z\ge r_1$. On $[r_1,1]$ because $\frac{v+r_1}{2v}\le1$; for $z>1$,
    $\frac\gamma2[(z-r_1)^2-(1-r_1)^2]=\frac\gamma2(z-1)(z+1-2r_1)\ge\frac\gamma4(z-1)\ge\frac\gamma4\log z$ (as
    $z+1-2r_1\ge 2-\sqrt2>\frac12$) and $h(1)=0.0384\gamma\le\frac\gamma2(1-r_1)^2=0.0429\gamma$.
  * **(H3)** for $z\ge1$: $ze^{-h(z)}=e^{-h(1)}z^{1-\gamma/4}$.
  * Dawson's function $F(x)=e^{-x^2}\int_0^xe^{t^2}dt$ satisfies $F(x)\le\min\{x,1/x\}$ ($x>0$). (For $x\le1$ trivially; for
    $x\ge1$, $G(x):=\int_0^xe^{t^2}dt-e^{x^2}/x$ has $G'=e^{x^2}(x^{-2}-1)\le0$ and $G(1)=1.4627-e<0$.) By (H1), for
    $r_1\le y\le1$, $Y:=y-r_1$:
    $$\int_{r_1}^ye^{h(r)-h(y)}dr\le\int_0^Ye^{-\frac\kappa2(Y^2-u^2)}du=\frac{F(Y\sqrt{\kappa/2})}{\sqrt{\kappa/2}}\le\min\Big\{Y,\frac{2}{\kappa Y}\Big\}.\tag{0.1}$$

**Normalisation lemma N (radial data).** Let $\rho_0$ be a radial probability density and $\nu(dr')=2\pi r'\rho_0(r')dr'$ the law
of $|X_0|$. Then for a.e. $x$
$$P_t\rho_0(x)=\frac{e^{H(|x|)}}{2\pi}\int q_t(r',|x|)\,\nu(dr')=e^{H(|x|)}\int_0^\infty q_t(r',|x|)\rho_0(r')\,r'dr' ,$$
which is the paper's formula. Likewise, if $X_0$ is uniform on the circle $\{|y|=r\}$, the law of $X_t$ has density
$\frac{e^{H(|x|)}}{2\pi}q_t(r,|x|)$. *Proof.* The law of $X_t$ is rotation invariant (Lemma `rep`(e)), so its density can be
taken radial; for a radial set $A=\{|x|\in A'\}$, polar coordinates give
$\int_A\frac{e^{H(|x|)}}{2\pi}\int q_t(r',|x|)\nu(dr')dx=\int\nu(dr')\int_{A'}q_t(r',r)\,re^{H(r)}dr=P(R_t\in A')$. $\square$

So, for $|x|\le r_1$, the supremum of $P_t\rho_0(x)$ over radial probability densities is
$\frac1{2\pi}\sup_{r'}e^{H(0)}q_t(r',|x|)$. **The factor $1/(2\pi)$ is kept throughout; the constants of R2 are consistent with it**
(without it the first-passage term would be $\approx 32+212\gamma^{1/4}$ instead of $\approx5+34\gamma^{1/4}$).

**Standard facts (F).**
* **(F1)** (regular Sturm–Liouville problem; Coddington–Levinson, *Theory of ODE*, Ch. 7–8; Itô–McKean, *Diffusion processes and
  their sample paths*, §4.11; P. Mandl, *Analytical treatment of one-dimensional Markov processes*, 1968.) For $0<a<N<\infty$,
  $R$ killed on leaving $(a,N)$ has the transition density (w.r.t. $m$)
  $q^{(a,N)}_t(x,y)=\sum_ne^{-\lambda_nt}\phi_n(x)\phi_n(y)$, where $0<\lambda_1<\lambda_2<\dots$, $\lambda_n\asymp n^2$,
  $(\phi_n)$ is an orthonormal basis of $L^2((a,N),m)$ of solutions of $-(w\phi')'=\lambda w\phi$, $\phi(a)=\phi(N)=0$, with
  $\sup_n\|\phi_n\|_\infty<\infty$ and $\|\phi_n'\|_\infty\le C\sqrt{\lambda_n}$ (here $w\in C^1$, $w'=wb$). For $t>0$ the series
  and its $x$-derivatives (first, and second via the equation) converge uniformly on $[a,N]^2$.
* **(F2)** $q^{(a,N)}$ increases with $(a,N)$ (killing later), and since the exit time of $(a,N)$ tends to $\infty$ a.s. as
  $a\downarrow0,N\uparrow\infty$, $q_t(x,y):=\lim q^{(a,N)}_t(x,y)$ is a transition density of $R$ w.r.t. $m$, symmetric, with
  Chapman–Kolmogorov, and by monotone convergence $q_t(x,x)=\lim q^{(a,N)}_t(x,x)=\int q_{t/2}(x,y)^2m(dy)$.

---

## 1. Lemma 1 (on-diagonal bound from the resistance inequality) — [proved]

**Lemma 1.** Let $x>0$, $\rho>0$ and let $B\subset[\beta_1,\beta_2]\subset(0,\infty)$ be Borel with $m(B)>0$ and
$|s(y)-s(x)|\le\rho$ for all $y\in B$. Then for every $u>0$
$$q_u(x,x)\le\max\Big\{\frac2{m(B)},\ \frac{4\rho}{u}\Big\}.$$

*Proof.* Fix $a<\min\{\beta_1,x\}$ and $N>\max\{\beta_2,x\}$, and put $\varphi(t):=q^{(a,N)}_t(x,x)=\sum_ne^{-\lambda_nt}\phi_n(x)^2$.
By (F1), $\varphi\in C^\infty(0,\infty)$, $\varphi>0$ ($\phi_1$ does not vanish inside), $\varphi'(t)=-\sum\lambda_ne^{-\lambda_nt}\phi_n(x)^2<0$.
Let $g:=q^{(a,N)}_{t/2}(x,\cdot)=\sum e^{-\lambda_nt/2}\phi_n(x)\phi_n$. Then $g\in C^1[a,N]$, $g(a)=g(N)=0$, $g(x)=\varphi(t/2)$, and
(termwise, justified by (F1), using $\int\phi_n'\phi_k'w=\lambda_n\delta_{nk}$)
$$\mathcal E(g,g)=\int_a^N|g'|^2w\,dr=\sum_n\lambda_ne^{-\lambda_nt}\phi_n(x)^2=-\varphi'(t).$$
*Resistance inequality:* for $y\in[a,N]$, by Cauchy–Schwarz,
$|g(x)-g(y)|=\big|\int_y^xg'w^{1/2}w^{-1/2}\big|\le\mathcal E(g,g)^{1/2}|s(x)-s(y)|^{1/2}$. Hence for $y\in B$,
$g(x)\le g(y)+\sqrt{-\rho\varphi'(t)}$. Averaging over $B$ w.r.t. $m$ and using
$\int_Bg\,dm\le\int_{(a,N)}q^{(a,N)}_{t/2}(x,y)m(dy)\le1$, together with $\varphi(t)\le\varphi(t/2)=g(x)$:
$$\varphi(t)\le\frac1{m(B)}+\sqrt{-\rho\,\varphi'(t)}\qquad(t>0).\tag{1.1}$$
Let $t_*>0$ with $\varphi(t_*)>2/m(B)$. As $\varphi$ is decreasing, $\varphi(t)>2/m(B)$ on $(0,t_*]$, so (1.1) gives
$\sqrt{-\rho\varphi'}\ge\varphi-1/m(B)>\varphi/2$, i.e. $(1/\varphi)'=-\varphi'/\varphi^2>1/(4\rho)$ there. Integrating over
$[\varepsilon,t_*]$: $1/\varphi(t_*)\ge(t_*-\varepsilon)/(4\rho)$; let $\varepsilon\to0$. Thus
$q^{(a,N)}_t(x,x)\le\max\{2/m(B),4\rho/t\}$ for all $t>0$, uniformly in $a,N$, and (F2) gives the claim. $\square$

(The task statement quotes the variant $q_{2t}(x,x)\le\max\{4/m(B),2\rho/t\}$; Lemma 1 is slightly stronger.)

## 2. R1 (Theorem K; Problem `prob:kernel`) — [proved]

**Theorem K.** For every $\gamma>0$, $0<x\le r_1$, $u>0$:
$e^{H(0)}q_u(x,x)\le\max\{8x^{-2},\,4x^{-2}+4x^{-1}u^{-1/2}\}\le8x^{-2}+4x^{-1}u^{-1/2}$. In particular
$e^{H(0)}q_u(r_1,r_1)\le16+4\sqrt2\,u^{-1/2}\le16(1+u^{-1/2})$, which solves Problem `prob:kernel` with $C=16$.

*Proof.* Let $\lambda>0$ and $B_\lambda:=(xe^{-\lambda},x]\subset(0,r_1]$. On $(0,r_1]$, $w(v)=ve^{H(0)}$, so for $y\in B_\lambda$
$|s(x)-s(y)|=e^{-H(0)}\log(x/y)<\lambda e^{-H(0)}=:\rho$, and $m(B_\lambda)=e^{H(0)}\int_{xe^{-\lambda}}^xv\,dv=e^{H(0)}\frac{x^2}2(1-e^{-2\lambda})$.
Lemma 1 gives
$$e^{H(0)}q_u(x,x)\le\max\Big\{\frac{4}{x^2(1-e^{-2\lambda})},\ \frac{4\lambda}u\Big\}.$$
If $u\ge x^2/4$, take $\lambda=\frac12$: the maximum is $\le\max\{4/((1-e^{-1})x^2),\,2/u\}\le\max\{6.33x^{-2},8x^{-2}\}=8x^{-2}$.
If $u<x^2/4$, take $\lambda=\sqrt u/x<\frac12$ and use $1-e^{-z}\ge z/(1+z)$:
$\frac4{x^2(1-e^{-2\lambda})}\le\frac{2(1+2\lambda)}{\lambda x^2}=\frac2{x\sqrt u}+\frac4{x^2}$ and $\frac{4\lambda}u=\frac4{x\sqrt u}$, so the maximum is
$\le4x^{-2}+4x^{-1}u^{-1/2}$. $\square$

*Why it is $\gamma$-uniform.* Only the part of the scale ball inside the plateau is used; there $s$ and $m$ do not depend on
$\gamma$ except through the common factor $e^{\mp H(0)}$, which cancels in $e^{H(0)}q$. The thin annulus where $m$ fails to be
doubling (Remark after Problem `prob:kernel`) never enters.

*Numerical evidence* (`code_blind_B/check_R1.py`, output `check_R1.out`): for $\gamma\in\{1,10,10^2,\dots,10^5\}$,
$x\in\{0.02,0.1,0.3,0.5,0.65,r_1\}$, $u\in[10^{-4},10^2]$, the ratio of the computed $e^{H(0)}q_u(x,x)$ to the R1 bound is at most
$0.239$; at the rim the maximum is attained at equilibrium ($e^{H(0)}q_\infty=e^{H(0)}/m(0,\infty)\to4$, bound $\to16$).

---

## 3. Lemmas for R2

Throughout, $\tau:=\inf\{t\ge0:R_t\le r_1\}$ (hitting time of the rim) and $\tau_1:=\inf\{t:R_t\le1\}$.

### Lemma 2 (crude hitting density, $\gamma$-uniform up to the factor $\gamma$) — [proved]

Let $\gamma\ge100$ and $D:=d_*\gamma$, $d_*:=\sup_{\theta\in[0.55,0.62]}\psi(\theta)$,
$\psi(\theta):=\dfrac{e^{\theta/2+\theta/100-1/2}}{\sqrt{2\pi}\,\theta\sqrt{1-\theta}}$; numerically $d_*=\psi(0.62)=0.8686\le0.869$.
Then for every $z>r_1$ and every Borel $A\subset[0.55/\gamma,\infty)$: $\;P_z(\tau\in A)\le D|A|$.

*Proof. Step 1 (times $\le0.62/\gamma$; Girsanov).* Fix $z>r_1$, $d:=z-r_1$, $u_0:=0.62/\gamma<1/\gamma$. Let
$\bar b(r):=b(\max\{r,r_1\})$ (bounded, Lipschitz); the solution $\bar R$ of $d\bar R=\bar b(\bar R)dt+\sqrt2d\beta$, $\bar R_0=z$,
coincides with $R$ up to $\tau$, and $\tau$ is the same path functional for both. Let $Q$ be the law of $\omega=z+\sqrt2W$ on
$C[0,u_0]$. Girsanov (Novikov holds, $\bar b$ bounded): $dP/dQ|_{\mathcal F_{u_0}}=\Lambda_{u_0}$,
$\Lambda_t=\exp\big(\int_0^t\frac{\bar b}2(\omega)d\omega-\int_0^t\frac{\bar b^2}4(\omega)dv\big)$, and for Borel $A\subset(0,u_0]$,
by optional stopping, $P_z(\tau\in A)=E_Q[\Lambda_\tau;\tau\in A]$. On $[0,\tau]$ the path stays in $[r_1,\infty)$ where
$\bar b=b=(\log w)'$; $\log w$ is $C^1$ with Lipschitz derivative, so Itô's formula (with $d\langle\omega\rangle=2dv$, $b'$ defined a.e.)
gives $\int_0^\tau b\,d\omega=\log\frac{w(r_1)}{w(z)}-\int_0^\tau b'(\omega_v)dv$ and
$$\Lambda_\tau=\Big(\frac{w(r_1)}{w(z)}\Big)^{1/2}\exp\Big(-\int_0^\tau V(\omega_v)dv\Big),\qquad V:=\tfrac12b'+\tfrac14b^2 .$$
On $(r_1,1)$, $b=\frac1r-\frac{\gamma r}2+\frac{\gamma r_1^2}{2r}$, $b'=-\frac1{r^2}-\frac\gamma2-\frac{\gamma r_1^2}{2r^2}\ge-2-\gamma$; on
$(1,\infty)$, $b'=(\frac\gamma4-1)r^{-2}\ge0$. Hence $V\ge-(1+\frac\gamma2)$ a.e. on $(r_1,\infty)$. Also
$(w(r_1)/w(z))^{1/2}=(r_1/z)^{1/2}e^{h(z)/2}\le e^{\gamma d^2/4}$ by (H2). Under $Q$, $\tau$ has density
$g(u)=d(4\pi u^3)^{-1/2}e^{-d^2/(4u)}$. So $P_z(\tau\in A)\le\int_Ae^{(1+\gamma/2)u}e^{\gamma d^2/4}g(u)\,du$, and for $u<1/\gamma$,
using $\frac{\gamma d^2}4-\frac{d^2}{4u}=-\frac{d^2(1-\gamma u)}{4u}$ and $\sup_dd\,e^{-cd^2}=(2c)^{-1/2}e^{-1/2}$,
$$e^{(1+\gamma/2)u}e^{\gamma d^2/4}g(u)\le\frac{e^{(1+\gamma/2)u-1/2}}{\sqrt{2\pi}\,u\sqrt{1-\gamma u}}=\gamma\,\frac{e^{\theta/2+\theta/\gamma-1/2}}{\sqrt{2\pi}\theta\sqrt{1-\theta}}\Big|_{\theta=\gamma u}\le\gamma\,\psi(\gamma u).$$
Hence $P_{z'}(\tau\in A')\le D|A'|$ for **all** $z'>r_1$ and Borel $A'\subset[0.55/\gamma,0.62/\gamma]$.

*Step 2 (later times; Markov property).* With $c_k:=0.07k/\gamma$, the windows $W_k:=[0.55/\gamma+c_k,0.62/\gamma+c_k)$, $k\ge0$,
partition $[0.55/\gamma,\infty)$. For Borel $A\subset W_k$, the simple Markov property at $c_k$ gives
$P_z(\tau\in A)=E_z\big[\mathbf 1_{\tau>c_k}P_{R_{c_k}}(\tau\in A-c_k)\big]\le D|A|$, as $A-c_k\subset[0.55/\gamma,0.62/\gamma)$. Sum over $k$. $\square$

(Numerically, $\sup_{z}\sup_{s\ge0.55/\gamma}$ of the hitting density is $0.65\gamma$ for $\gamma=100$ and $0.70\gamma$ for
$\gamma=1000$; `check_K.out`.)

### Lemma 3 (mean time from the annulus to the rim) — [proved]

For $\gamma\ge100$ and $r_1<x\le1$: $E_x\tau\le e_1(\gamma)$, where, with $X_\gamma:=(1-r_1)\sqrt{\kappa/2}=0.19134\sqrt\gamma\ (\ge1.91)$,
$$e_1(\gamma):=\frac{2\sqrt2}{\kappa}\Big(\frac12+\log X_\gamma\Big)+\frac{2\sqrt2}{(1-r_1)\kappa(\gamma/4-2)}
=\frac{3.3137}{\gamma}\Big(\frac12+\log X_\gamma\Big)+\frac{11.314}{\gamma(\gamma/4-2)} .$$
In particular $P_x(\tau>c)\le e_1(\gamma)/c$; $e_1$ is decreasing on $[100,\infty)$ and $e_1(100)=0.0430$.

*Proof.* Let $u(x):=\int_{r_1}^\infty(s(x\wedge y)-s(r_1))\,m(dy)$, finite as $m((1,\infty))<\infty$ for $\gamma>8$. Then
$u'=s'(x)\,m((x,\infty))>0$, $u\in C^2$ (as $s'=1/w\in C^1$), $u(r_1)=0$, and $u''=s''m((x,\infty))-s'w=-bu'-1$, i.e. $Lu=-1$.
Itô's formula up to $t\wedge\tau\wedge S_N$ ($S_N$ the exit time above $N$) and $u\ge0$ give $E_x[t\wedge\tau\wedge S_N]\le u(x)$;
monotone convergence gives $E_x\tau\le u(x)\le u(1)$. With $\sigma(y):=e^{H(0)}(s(y)-s(r_1))=\int_{r_1}^ye^{h(v)}v^{-1}dv$,
$$u(1)=\int_{r_1}^1\sigma(y)\,ye^{-h(y)}dy+\sigma(1)\int_1^\infty ye^{-h(y)}dy .$$
By (0.1), $v\ge r_1$ and $y\le1$: $\sigma(y)ye^{-h(y)}\le\sqrt2\int_{r_1}^ye^{h(v)-h(y)}dv\le\sqrt2F(Y\sqrt{\kappa/2})/\sqrt{\kappa/2}$;
integrating in $Y\in[0,1-r_1]$ and substituting $x=Y\sqrt{\kappa/2}$, the first term is
$\le\frac{2\sqrt2}\kappa\int_0^{X_\gamma}F\le\frac{2\sqrt2}\kappa(\frac12+\log X_\gamma)$. For the second, $\sigma(1)\le\sqrt2e^{h(1)}F(X_\gamma)/\sqrt{\kappa/2}\le\frac{2\sqrt2e^{h(1)}}{(1-r_1)\kappa}$
and $\int_1^\infty ye^{-h}=e^{-h(1)}/(\gamma/4-2)$ by (H3). Finally $(1-r_1)(1+r_1)=\frac12$ gives the numerical form. $\square$

(Quadrature of $u(1)$: $0.0208$ at $\gamma=100$, $3.1\cdot10^{-3}$ at $10^3$; the bound exceeds it by a factor between $2.1$
($\gamma=10^2$) and $3.6$ ($\gamma=10^6$); `constants.out`.)

### Lemma 4 (squared Bessel process of negative dimension) — [proved; (a) is in the literature]

Let $\gamma>32$, $\delta:=2-\gamma/4<0$, $a:=\gamma/8=1-\delta/2>4$. Let $Y$ solve $dY=\delta\,dt+2\sqrt{|Y|}\,dW$, $Y_0=y>0$
(pathwise unique, Yamada–Watanabe), and $T_c:=\inf\{t:Y_t=c\}$.

(a) $T_0<\infty$ a.s. and $T_0\overset{d}=y/(2G_a)$, $G_a\sim\mathrm{Gamma}(a,1)$ (Göing-Jaeschke–Yor 2003; Revuz–Yor Ch. XI).
Its density satisfies $f_y(s)\le\sqrt{a/(2\pi)}/s$ for all $s,y>0$.

(b) For $y>\frac12$: $T_{1/2}\overset d=\tau_1$ under $P_{r_0}$, $r_0=\sqrt{2y}$; and $T_0=T_{1/2}+T'$ with $T'$ independent of
$T_{1/2}$ and $T'\overset d=1/(4G_a)$.

(c) For $a_0,\varepsilon>0$ and an interval $J=[j_1,j_2]$ with $p_J:=P(T'\in J)>0$:
$P(T_{1/2}\in(a_0,a_0+\varepsilon))\le\sqrt{a/(2\pi)}\,(\varepsilon+|J|)/(a_0p_J)$. For
$J:=[\frac1{4(a+2\sqrt a)},\frac1{4(a-2\sqrt a)}]$: $p_J\ge\frac34$ and $|J|=\frac1{\sqrt a\,(a-4)}$.

*Proof.* (a) Self-contained check of the cited law: for $\lambda>0$, $\phi_\lambda(y):=y^{a/2}K_a(\sqrt{2\lambda y})$ solves
$2y\phi''+\delta\phi'=\lambda\phi$ (it is $y^{-\nu/2}K_\nu(\sqrt{2\lambda y})$, $\nu=\delta/2-1=-a$, $K_{-a}=K_a$), is positive,
decreasing and bounded, with $\phi_\lambda(0+)=\Gamma(a)2^{a-1}(2\lambda)^{-a/2}$. So $e^{-\lambda t}\phi_\lambda(Y_t)$ is a bounded local
martingale on $[0,T_0]$; $T_0<\infty$ a.s. because $E[t\wedge T_0\wedge S_N]\le y/|\delta|$ (optional stopping in
$Y=y+\delta t+\text{mart.}$, $Y\ge0$). Hence $E e^{-\lambda T_0}=\phi_\lambda(y)/\phi_\lambda(0+)$. By DLMF 10.32.10,
$E e^{-\lambda y/(2G_a)}=\Gamma(a)^{-1}\int_0^\infty g^{a-1}e^{-g-\lambda y/(2g)}dg=\frac2{\Gamma(a)}(\frac{\lambda y}2)^{a/2}K_a(\sqrt{2\lambda y})$, the
same function. Density: with $z=y/(2s)$, $f_y(s)=\frac{z^ae^{-z}}{s\,\Gamma(a)}\le\frac{a^ae^{-a}}{s\,\Gamma(a)}\le\frac1s\sqrt{\frac a{2\pi}}$ by
$\Gamma(a)\ge\sqrt{2\pi}a^{a-1/2}e^{-a}$ (positive Binet remainder).
(b) By Lemma `rep`(f), $d(R^2/2)=(2-\gamma/4)dt+2\sqrt{R^2/2}\,d\beta$ while $R\ge1$, and $\sqrt{\cdot}$ is Lipschitz on $[\frac12,\infty)$,
so $R^2/2$ and $Y$ agree in law up to $T_{1/2}$. The decomposition is the strong Markov property of $Y$ at $T_{1/2}$.
(c) $\{T_{1/2}\in(a_0,a_0+\varepsilon)\}\cap\{T'\in J\}\subset\{T_0\in(a_0+j_1,a_0+\varepsilon+j_2)\}$; use independence and (a).
Chebyshev ($\operatorname{Var}G_a=a$) gives $P(|G_a-a|\le2\sqrt a)\ge\frac34$, on which $T'\in J$; and
$|J|=\frac14\cdot\frac{4\sqrt a}{a^2-4a}$. $\square$

### Lemma 5 (the hitting-time bound used in R2) — [proved]

Let $\gamma\ge100$, $t\ge1$, $r_0>r_1$ and $K(t,r_0):=E_{r_0}[(t-\tau)^{-1/2};\tau<t]$. With $D=0.869\gamma$ (Lemma 2),
$p:=2e_1(\gamma)\le0.086$ (Lemma 3), $\bar B:=\frac43\sqrt{\gamma/\pi}$, $|J|=1/(\sqrt a(a-4))$, $a=\gamma/8$:
$$K(t,r_0)\le K_{\rm out}:=2\sqrt{\bar B}+2\sqrt{D(p+\bar B|J|)}\quad(r_0>1),\qquad K(t,r_0)\le K_{\rm in}:=\sqrt2(1+p)+2\sqrt{pD}\quad(r_1<r_0\le1).$$
Consequently $K(t,r_0)\le5.2\,\gamma^{1/4}$ $(\le25\gamma^{1/4})$ for all $\gamma\ge100$, $t\ge1$, $r_0>r_1$. Without Lemma 4,
$K(t,r_0)\le2\sqrt D\le1.865\sqrt\gamma$.

*Proof.* Layer cake: $K=\int_0^\infty\pi(\lambda^{-2})\,d\lambda$, $\pi(\varepsilon):=P_{r_0}(t-\varepsilon<\tau<t)$. Always $\pi\le1$, and by
Lemma 2 $\pi(\varepsilon)\le D\varepsilon$ whenever $t-\varepsilon\ge0.55/\gamma$, in particular for $\varepsilon\le\frac12$.
*Unconditional:* $K\le\int_0^{\sqrt D}d\lambda+\int_{\sqrt D}^\infty D\lambda^{-2}d\lambda=2\sqrt D$ (for $\lambda\ge\sqrt D$, $\varepsilon\le1/D\le\frac12$).
*$r_1<r_0\le1$:* $E[(t-\tau)^{-1/2};\tau\le t/2]\le\sqrt2$; and $P_{r_0}(\tau>t/2)\le2e_1/t\le p$ (Lemma 3), so
$E[(t-\tau)^{-1/2};t/2<\tau<t]\le\int_0^\infty\min\{p,\ D\lambda^{-2}\mathbf 1_{\lambda\ge\sqrt2}+\infty\mathbf 1_{\lambda<\sqrt2}\}d\lambda\le\sqrt2p+2\sqrt{pD}$.
*$r_0>1$:* $\tau=\tau_1+\tau'$ where $\tau'$ (the time from $\tau_1$ to $\tau$) is independent of $\tau_1$ with law $P_1(\tau\in\cdot)$
(strong Markov at $\tau_1$, $R_{\tau_1}=1$). For $\varepsilon\le t/4$,
$\pi(\varepsilon)\le P(\tau'>t/2)+\sup_{0\le b\le t/2}P(\tau_1\in(t-\varepsilon-b,t-b))$. The first term is $\le p$. In the second,
$a_0:=t-\varepsilon-b\ge t/4$, and Lemma 4(b),(c) gives
$\le\sqrt{a/2\pi}\,(\varepsilon+|J|)\frac{4}{t}\cdot\frac43\le\bar B(\varepsilon+|J|)$, since $\sqrt{a/2\pi}=\sqrt{\gamma/(16\pi)}$. So for
$\lambda\ge2$ (i.e. $\varepsilon\le\frac14\le\frac t4$): $\pi\le\min\{D\lambda^{-2},\ p+\bar B|J|+\bar B\lambda^{-2}\}$. For $2\le\lambda_0\le\lambda_1$,
$$K\le\lambda_0+\frac{\bar B}{\lambda_0}+(p+\bar B|J|)\lambda_1+\frac D{\lambda_1};$$
take $\lambda_0=\sqrt{\bar B}$ ($\ge2.7$) and $\lambda_1=\sqrt{D/(p+\bar B|J|)}$ ($\ge\lambda_0$ as $D\ge\bar B(p+\bar B|J|)$). This is $K_{\rm out}$.

*Numbers.* $2\sqrt{\bar B}=2(4/3)^{1/2}\pi^{-1/4}\gamma^{1/4}=1.7346\gamma^{1/4}$. Since $1-r_1^2=\frac12$,
$\bar B|J|=\frac{64\sqrt2}{3\sqrt\pi}\cdot\frac1{\gamma-32}=\frac{17.02}{\gamma-32}$, so $D\bar B|J|=\frac{14.79\gamma}{\gamma-32}\le21.75$;
and $Dp=1.738\gamma e_1\le5.759(\frac12+\log X_\gamma)+0.855$ with $\log X_\gamma=\frac12\log\gamma-1.6537$. Hence
$D(p+\bar B|J|)\le15.96+2.880\log\gamma$ and $K_{\rm out}\le1.735\gamma^{1/4}+2(15.96+2.88\log\gamma)^{1/2}$; the last term divided
by $\gamma^{1/4}$ is decreasing on $[100,\infty)$ (its square is $4(15.96+2.88\log\gamma)\gamma^{-1/2}$, whose log-derivative is
$\frac{2.88}{15.96+2.88\log\gamma}-\frac12<0$) and equals $3.42$ at $\gamma=100$. So $K_{\rm out}\le5.16\gamma^{1/4}$; and
$K_{\rm in}\le K_{\rm out}$ termwise, as $\sqrt2(1+p)\le1.54\le2\sqrt{\bar B}$ and $pD\le D(p+\bar B|J|)$. Exact evaluation (`constants.out`):
$\max\{K_{\rm out},K_{\rm in}\}/\gamma^{1/4}=5.15,\,3.63,\,2.46,\,1.89,\,1.75$ at $\gamma=10^2,10^3,10^5,10^8,10^{12}$. $\square$

(Numerically the true $\sup_{r_0}K(1,r_0)$ is $0.625\gamma^{1/4}$ at $\gamma=100$ and $0.610\gamma^{1/4}$ at $\gamma=1000$;
`check_K.out`.)

## 4. R2 (Theorem P, the plateau bound) — [proved]

**Theorem P.** Let $\gamma\ge100$, $t\ge1$ and $\rho_0$ a radial probability density on $\mathbb R^2$. Then
$$\operatorname*{ess\,sup}_{|x|\le r_1}P_t\rho_0(x)\le\max\Big\{320,\ \frac{32+6\sqrt2\,\bar K}{2\pi}\Big\},\qquad \bar K:=\sup_{r_0>r_1}K(t,r_0),$$
hence $\le\max\{320,5.1+7.0\gamma^{1/4}\}\le320+34\gamma^{1/4}$, and unconditionally (Lemma 5 without Lemma 4)
$\le\max\{320,5.1+2.52\gamma^{1/2}\}\le320+2.6\gamma^{1/2}$.

*Proof.* (a) $|x|\le r_1/2$: Proposition C with $\delta=r_1/2$ (valid as $t\ge1\ge\delta^2=\frac18$) gives $P_t\rho_0(x)\le40\delta^{-2}=320$.

(b) $|x|=r\in[r_1/2,r_1]$. By Lemma N, $P_t\rho_0(x)=\int\nu(dr')\,Q(r')$ with $Q(r'):=\frac{e^{H(0)}}{2\pi}q_t(r',r)$; it suffices to
bound $Q$ pointwise.

* (b1) $r'\le r_1/2$. By symmetry and Lemma N, $Q(r')=\frac{e^{H(r')}}{2\pi}q_t(r,r')$ is the density at $|x'|=r'$ of $X_t$ started
  uniformly on $\{|y|=r\}$; this law equals that of $X_{t-\varepsilon}$ started from the $L^1$ density of $X_\varepsilon$ (Girsanov, Lemma
  `rep`(b)), so Proposition C ($\delta=r_1/2$, $t-\varepsilon\ge\frac18$) gives $Q(r')\le320$. (This gives the bound for a.e. $r'$,
  which suffices because $\nu$ is absolutely continuous. By lower semicontinuity of the minimal kernel, see (b3), it holds for
  every $r'$.)
* (b2) $r_1/2<r'\le r_1$. Chapman–Kolmogorov and Cauchy–Schwarz give $q_t(r',r)\le(q_t(r',r')q_t(r,r))^{1/2}$, and R1 at points
  $y\ge r_1/2$ gives $e^{H(0)}q_t(y,y)\le8\cdot8+4\cdot2\sqrt2\,t^{-1/2}\le75.4$. So $Q(r')\le75.4/(2\pi)\le12.0$.
* (b3) $r'>r_1$. A path from $r'$ ending in $(0,r_1)$ hits $r_1$ before, and $P(\tau=t)=0$; the strong Markov property at $\tau$
  ($R_\tau=r_1$) gives $q_t(r',y)=E_{r'}[q_{t-\tau}(r_1,y);\tau<t]$ for a.e. $y<r_1$. For $v>0$ and $y\in[r_1/2,r_1]$, by
  Cauchy–Schwarz and R1 at $r_1$ and at $y$, with $\alpha=v^{-1/2}$,
  $$e^{H(0)}q_v(r_1,y)\le\big((16+4\sqrt2\alpha)(64+8\sqrt2\alpha)\big)^{1/2}\le32+6\sqrt2\,\alpha ,$$
  because $(32+6\sqrt2\alpha)^2=1024+384\sqrt2\alpha+72\alpha^2\ge1024+384\sqrt2\alpha+64\alpha^2$. Hence $Q\le(32+6\sqrt2K(t,r'))/(2\pi)$ for
  a.e. $y$, and for every $y\in[r_1/2,r_1]$ because the minimal kernel is lower semicontinuous (increasing limit of continuous
  functions), so an a.e. upper bound holds everywhere.

Thus $P_t\rho_0(x)\le\max\{320,12.0,(32+6\sqrt2\bar K)/(2\pi)\}$. Lemma 5: $\bar K\le5.16\gamma^{1/4}$ gives
$(32+43.8\gamma^{1/4})/(2\pi)\le5.1+7.0\gamma^{1/4}$; $\bar K\le25\gamma^{1/4}$ gives $5.1+33.8\gamma^{1/4}$; $\bar K\le1.865\gamma^{1/2}$ gives
$5.1+2.52\gamma^{1/2}$. $\square$

*Remarks.* (i) R1 alone cannot control $x\to0$ (its bound blows up like $x^{-2}$); the constant $320=40/(r_1/2)^2$ comes from
Proposition C, as in the claimed form. (ii) The bound is far from sharp: numerically
$\sup_{t\in[1,2.2]}\sup_{r_0}P_t\rho_0$ at the rim cell (see §6) is $0.451$ ($\gamma=100$, the equilibrium value) and $0.599$ ($\gamma=1000$),
`check_K.out`; the paper's Table `tab:peaks` reports ring-data peaks of $(0.080$–$0.105)\gamma^{1/4}$ for
$\gamma=10^3,\dots,10^6$.

## 5. R3 (Corollary LB, the lower bound inside the plateau) — [proved, in a stronger form]

The paper's Theorem A(ii) bounds the *global* supremum; its proof captures the mass in
$\{r_1-7\sqrt w<|x|<r_1+\sqrt w\}$, which straddles the rim, and the paper states that it does not prove a lower bound for the
supremum over $|x|<r_1$. The new ingredient is a bound for the mass that sits *outside* the rim shortly after the
particle reaches it, which comes from R1.

### Lemma 6 (outer mass after reaching the rim) — [proved]

Let $\gamma>8$, $M_{\rm out}:=\int_{r_1}^\infty ye^{-h(y)}dy$, $\sigma(y):=e^{H(0)}(s(y)-s(r_1))=\int_{r_1}^ye^{h(v)}v^{-1}dv$,
$S_{\rm out}:=\int_{r_1}^\infty\sigma(y)^{1/2}ye^{-h(y)}dy$ and $k(v):=16+4\sqrt2\,v^{-1/2}$. Then for all $v>0$
$$P_{r_1}(R_v\ge r_1)\le\Psi(v):=k(v)\,M_{\rm out}+\big(k(v)/v\big)^{1/2}S_{\rm out},$$
and $\Psi$ is decreasing. Moreover, with $\kappa$, $X_\gamma$ as in Lemma 3 and $I_F:=\int_0^\infty e^{-x^2/2}F(x)^{1/2}dx$,
$$M_{\rm out}\le\sqrt{\frac\pi{2\kappa}}+\frac{e^{-h(1)}}{\gamma/4-2},\qquad
S_{\rm out}\le2^{1/4}\Big(\frac2\kappa\Big)^{3/4}I_F+\Big(\frac{2\sqrt2}{(1-r_1)\kappa}\Big)^{1/2}\frac{e^{-h(1)/2}}{\gamma/4-2}+\frac{2e^{-h(1)/2}}{\sqrt\gamma\,(\gamma/8-2)}$$
(the last two terms for $\gamma>16$), and $I_F\le\int_0^1x^{1/2}dx+\int_1^\infty e^{-x^2/2}dx\le1.065$ by $F\le\min\{x,1/x\}$
(quadrature: $I_F=0.74066$).

*Proof.* Work first with $R$ killed outside $(a,N)\ni r_1$ (F1), $\varphi(t):=q^{(a,N)}_t(r_1,r_1)=\sum e^{-\lambda_nt}\phi_n(r_1)^2$
and $g:=q^{(a,N)}_v(r_1,\cdot)$. As in Lemma 1, $g(r_1)=\varphi(v)$ and
$\mathcal E(g,g)=\sum\lambda_ne^{-2\lambda_nv}\phi_n(r_1)^2\le\sum\frac{e^{-\lambda_nv}-e^{-2\lambda_nv}}v\phi_n(r_1)^2\le\frac{\varphi(v)}v$,
using $z\le e^z-1$ with $z=\lambda_nv$. The resistance inequality on $[r_1,y]$ gives $g(y)\le\varphi(v)+(s(y)-s(r_1))^{1/2}(\varphi(v)/v)^{1/2}$
for $y\in[r_1,N)$. By (F2) and R1, $\varphi(v)\le q_v(r_1,r_1)\le e^{-H(0)}k(v)$. Integrating against $m(dy)=e^{H(0)}ye^{-h(y)}dy$
over $[r_1,N)$:
$$P_{r_1}\big(R_v\in[r_1,N),\,v<\zeta_{(a,N)}\big)\le k(v)M_{\rm out}+(k(v)/v)^{1/2}S_{\rm out},$$
the factors $e^{\pm H(0)}$ cancelling. As $a\downarrow0$, $N\uparrow\infty$ the exit time $\zeta_{(a,N)}\to\infty$ a.s., and monotone
convergence gives the claim. $\Psi$ is decreasing because $k(v)$ and $k(v)/v$ are.
*$M_{\rm out}$:* on $[r_1,1]$, $ye^{-h(y)}\le e^{-\kappa(y-r_1)^2/2}$ by (H1), which integrates to at most $\sqrt{\pi/(2\kappa)}$; the
part over $[1,\infty)$ is (H3).
*$S_{\rm out}$ on $[r_1,1]$:* $\sigma(y)\le\sqrt2\int_{r_1}^ye^{h}$, so by (0.1) $\sigma(y)e^{-h(y)}\le\sqrt2F(X)/\sqrt{\kappa/2}$ with
$X=(y-r_1)\sqrt{\kappa/2}$, and $ye^{-h(y)/2}\le e^{-X^2/2}$ by (H1). Hence
$\sigma^{1/2}ye^{-h}=(\sigma e^{-h})^{1/2}ye^{-h/2}\le2^{1/4}(\kappa/2)^{-1/4}F(X)^{1/2}e^{-X^2/2}$, and $dy=(\kappa/2)^{-1/2}dX$.
*On $[1,\infty)$:* $\sigma(1)e^{-h(1)}\le\sqrt2F(X_\gamma)/\sqrt{\kappa/2}\le2\sqrt2/((1-r_1)\kappa)$ as in Lemma 3, and
$\sigma(y)-\sigma(1)=e^{h(1)}\int_1^yv^{\gamma/4-1}dv\le\frac4\gamma e^{h(1)}y^{\gamma/4}$. So
$\sigma(y)^{1/2}\le\sigma(1)^{1/2}+\frac2{\sqrt\gamma}e^{h(1)/2}y^{\gamma/8}$; multiply by $ye^{-h(y)}=e^{-h(1)}y^{1-\gamma/4}$ and integrate
($\int_1^\infty y^{1-\gamma/4}=\frac1{\gamma/4-2}$, $\int_1^\infty y^{1-\gamma/8}=\frac1{\gamma/8-2}$). $\square$

(Numerical check, `check_R3.out`: at $v=0.6\gamma^{-1/2}$ the computed $P_{r_1}(R_v\ge r_1)$ is $0.0998$, $0.0303$, $0.00928$
against $\Psi=1.411$, $0.369$, $0.107$ for $\gamma=10^4,10^6,10^8$, using the analytic bounds for $M_{\rm out}$ and $S_{\rm out}$, with
$I_F=0.7407$. The true value scales like $\gamma^{-1/4}$, as $\Psi$ does.)

### Theorem LB — [proved]

**Theorem LB.** Let $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$ and $R_0:=\big(1+(\frac\gamma2-4)(T-6T\gamma^{-1/2})\big)^{1/2}$ (as in
Theorem A). There is $\delta>0$ such that every probability density $\rho_0$ vanishing outside $\{x:||x|-R_0|<\delta\}$ (for
instance the normalised indicator of that annulus, which is radial, bounded and compactly supported) satisfies
$$\sup_{|x|<r_1}P_T\rho_0(x)\ge4.9\cdot10^{-3}\,\gamma^{1/4}T^{-1/2}.$$
In particular R3 holds as stated ($\gamma\ge4\cdot10^{20}$, constant $2\cdot10^{-3}$).

*Proof.* Put $w:=12T\gamma^{-1/2}\le1.2\cdot10^{-3}$, $\rho_-:=7\sqrt w\le0.2426$, $m:=T-w/2$, and
$A:=\{x:r_1-\rho_-<|x|<r_1\}\subset B_{r_1}$ (open).

*Step 1 (arrival).* For $|y|=R_0$ and $\tau_1$ the hitting time of the unit circle, Theorem A, Step 1 (Lemma `arrival` and
Chebyshev; re-checked in §7) gives $P(G)\ge1-0.34723=0.65277$ for $G:=\{|\tau_1-m|\le0.4w\}$, and on $G$,
$T-\tau_1\in[0.1w,0.9w]$.

*Step 2 (from the unit circle into $A$).* Let $|z|=1$ and $s\in[0.1w,0.9w]$; $R=|X^z|$ is the radial diffusion from $1$, and
$X^z_s\in A\iff R_s\in(r_1-\rho_-,r_1)$. By Lemma `capture`(b) (whose hypotheses hold with the paper's choice of
$\rho_+$, $\mu$, by (N1)–(N2)), $P(\min_{[0,s]}R\le r_1-\rho_-)\le2e^{-49w/(16s)}\le2e^{-49/14.4}\le0.066563$. By the
strong Markov property at $\tau$ ($R_\tau=r_1$), Lemma 3 and Lemma 6,
$$P_1(R_s\ge r_1)\le P_1(\tau>s/2)+E_1\big[\Psi(s-\tau);\tau\le s/2\big]\le\frac{2e_1(\gamma)}s+\Psi(s/2)\le\varepsilon_{\rm out}:=\frac{e_1(\gamma)}{0.05w}+\Psi(0.05w).$$

*Step 3 ($\varepsilon_{\rm out}\le0.1142$).* $\varepsilon_{\rm out}$ is decreasing in $T$, because $w$ increases with $T$ and $e_1/v$, $\Psi(v)$
decrease in $v$. At $T=1$, $v=0.05w=0.6\gamma^{-1/2}$, and each term of $\varepsilon_{\rm out}$ (with the bounds of Lemmas 3 and 6
inserted) is a decreasing function of $\gamma\ge10^8$:
* $e_1/v=\frac{\gamma^{1/2}}{0.6}e_1(\gamma)$, where $\gamma^{-1/2}(\frac12+\log X_\gamma)$ decreases once $\frac12+\log X_\gamma>1$;
* $k(v)M_{\rm out}$ is a sum of products of $16$ or $7.30\gamma^{1/4}$ with $1.357\gamma^{-1/2}$ or $e^{-0.0384\gamma}/(\gamma/4-2)$;
* $(k(v)/v)^{1/2}S_{\rm out}=\big((16\gamma^{1/2}+7.30\gamma^{3/4})/0.6\big)^{1/2}S_{\rm out}$, where $S_{\rm out}\le c\,\gamma^{-3/4}+(\text{terms}\le e^{-0.019\gamma})$.

At $(\gamma,T)=(10^8,1)$:
* $e_1=2.6697\cdot10^{-7}$, so $e_1/v=4.450\cdot10^{-3}$;
* $k(v)=746.3$ and $M_{\rm out}\le1.3566\cdot10^{-4}$, so $k(v)M_{\rm out}\le0.10124$;
* $(k(v)/v)^{1/2}=3526.8$ and $S_{\rm out}\le1.6681\cdot10^{-6}\cdot\frac{1.065}{0.74066}$, so $(k(v)/v)^{1/2}S_{\rm out}\le0.00846$.

Hence $\varepsilon_{\rm out}\le0.1142$ (with the quadrature value of $I_F$: $0.1116$; `constants.out`).

*Step 4 (strong Markov at $\tau_1$).* For every $|y|=R_0$,
$P(X^y_T\in A)\ge E[\mathbf 1_G\,P(X^z_s\in A)|_{z=X_{\tau_1},\,s=T-\tau_1}]\ge0.65277\,(1-0.066563-0.1142)\ge0.5347$.

*Step 5 (areas and conclusion).* By Lemma `rep`(d) ($A$ open) there is $\delta>0$ with $P(X^y_T\in A)>0.5346$ for
$|y-y_0|<\delta$, $y_0=(R_0,0)$, and by Lemma `rep`(e) for all $||y|-R_0|<\delta$. Also
$|A|=\pi\rho_-(2r_1-\rho_-)\le\sqrt2\pi\cdot7\sqrt{12}\,T^{1/2}\gamma^{-1/4}\le107.74\,T^{1/2}\gamma^{-1/4}$. Lemma `rep`(c) gives
$$\sup_{B_{r_1}}P_T\rho_0\ge\frac1{|A|}\int_AP_T\rho_0\,dx\ge\frac{0.5346}{107.74}\,\gamma^{1/4}T^{-1/2}\ge4.96\cdot10^{-3}\,\gamma^{1/4}T^{-1/2}.$$
($P_T\rho_0$ is smooth in $B_{r_1}$ by the proof of Proposition C, so $\sup$ and $\operatorname{ess\,sup}$ agree there.) $\square$

**Exact order.** For $\gamma\ge10^8$ and radial data, Theorems P and LB give
$$4.9\cdot10^{-3}\gamma^{1/4}\le\sup_{\rho_0\ \rm radial}\ \sup_{t\ge1}\ \sup_{|x|<r_1}P_t\rho_0(x)\le\max\{320,\,5.1+7.0\gamma^{1/4}\}\le7.1\gamma^{1/4},$$
the lower bound at $t=T=1$. So the plateau supremum has exact order $\gamma^{1/4}$, which is the second assertion of R3. It
also settles, for radial data, the question the paper leaves open after Proposition C: the supremum over $t\ge1$ and
$|x|<r_1$ *is* unbounded in $\gamma$.

## 6. Numerical evidence (scratch code in `code_blind_B/`; evidence only)

Method: a reversible finite-volume chain for $R$ on a nonuniform grid, with conductances $1/\int dr/w$ and masses $\int w$
over the cells, computed in logarithms. It is fine in the plateau, at the rim (cells $\ll\gamma^{-1/2}$) and in the annulus,
and its cell size is capped by a Péclet condition outside. Kernels come from the eigendecomposition of $M^{-1/2}AM^{-1/2}$, and
hitting and transport problems are solved with implicit Euler steps (sparse LU). Every run used at most 2 cores at `nice 10`.

| quantity | computed | proved bound | claimed |
|---|---|---|---|
| $\max e^{H(0)}q_u(x,x)/(\text{R1 bound})$, $\gamma\le10^5$ | $0.239$ | $1$ | $1$ |
| hitting density of the rim on $[0.55/\gamma,\infty)$, $\gamma=10^2$ / $10^3$ | $0.650\gamma$ / $0.695\gamma$ | $0.869\gamma$ | — |
| $\sup_{r_0}K(1,r_0)/\gamma^{1/4}$, $\gamma=10^2$ / $10^3$ | $0.625$ / $0.610$ | $5.15$ / $3.63$ | $25$ |
| $\sup_{t\in[1,2.2],r_0}P_t\rho_0$ at the rim cell, $\gamma=10^2$ / $10^3$ | $0.451$ / $0.599$ | $320$ | $320+34\gamma^{1/4}$ |
| same at $r=r_1-0.01$, $\gamma=10^3$ | $0.596$ | $320$ | — |
| $P_{r_1}(R_v\ge r_1)$, $v=0.6\gamma^{-1/2}$, $\gamma=10^4/10^6/10^8$ | $0.0998/0.0303/0.00928$ | $\Psi$: $1.41/0.369/0.107$ | — |

The rim cell is the cell whose centre is nearest to $r_1$ (within $10^{-3}$); $P_t\rho_0$ is continuous, so this is a proxy
for the supremum over the open disk. At $\gamma=100$ the supremum is the equilibrium value $1/(2\pi\,e^{-H(0)}m(0,\infty))=0.4513$,
so there is no burst yet, which is consistent with item (d) of the paper's numerics. The paper's tables (solvers I/II) give
ring peaks $0.105\gamma^{1/4}$ to $0.080\gamma^{1/4}$ for $\gamma=10^3$ to $10^6$, with the open-disk supremum within $0.1\%$ of the
global peak. All of this is consistent with exact order $\gamma^{1/4}$ and shows that the constants of R1–R3 are far from
sharp; none of the claims is close to failing numerically.

## 7. Inputs from the paper, re-checked

* **Lemma `rep`.** (a), (b), (c), (e) are standard. For (a), $\nabla H$ is bounded and Lipschitz: $H'$ is continuous at
  $r_1$ and at $1$, and $H''$ is bounded. For (d), I re-checked the Gronwall/Fatou argument. For (f), Itô's formula gives
  $b=H'+1/r$, and $b$ is continuous at $r_1$ (value $\sqrt2$) and at $1$ (value $1-\gamma/4$).
* **Lemma `arrival`.** I re-derived $E\tau_1=(s_0-1)/\nu$ and $\operatorname{Var}\tau_1\le4(s_0^2-1)/(\nu^2(\nu-4))$ from
  $dZ=-\nu dt+d\mathcal M$ and $d(Z^2)=(16-\gamma)Zdt+2Zd\mathcal M$, with $S_N$ and $n$ localisation.
* **Theorem A, Step 1.** The factor $(1+(\nu T)^{-1})^2/(1-16/\gamma)\le1+2\cdot10^{-7}$ gives $\operatorname{Var}\tau_1\le8.000002T^2/\gamma$.
  Then $(0.4w)^2=23.04T^2/\gamma$ and $8.000002/23.04=0.347222<0.34723$. On $G$, $T-\tau_1\in[T-m-0.4w,T-m+0.4w]=[0.1w,0.9w]$.
  The angular part (P2) is not needed for radial data.
* **Lemma `capture`(b).** On an excursion from $r_1$ down to $r_1-\rho_-$ the drift $b=1/r$ is positive, so the oscillation of
  $\sqrt2\beta$ must exceed $\rho_-$. Lemma `BM`(b), proved by reflection, gives $2e^{-\rho_-^2/(16s)}$.
* **Proposition C.** I re-checked the Duhamel/cut-off proof. The bounds $|\nabla\psi|\le4.2/\delta$, $|\Delta\psi|\le26/\delta^2$,
  $\sup_uG=(\pi e|z|^2)^{-1}$ and $\sup_u|\nabla G|=8/(\pi e^2|z|^3)$ give
  $\frac1{2\pi}+\frac{537.6}{\pi e^2}+\frac{104}{\pi e}=35.50\le40$.
* **The radial formula** before Problem `prob:kernel` agrees with Lemma N, factor $1/(2\pi)$ included.

## 8. Final verdicts

| claim | label | remark |
|---|---|---|
| R1 | **[proved]** | Lemma 1 + Theorem K; slightly stronger: $\max\{8x^{-2},4x^{-2}+4x^{-1}u^{-1/2}\}$ |
| R2 | **[proved]** | Theorem P: $\max\{320,5.1+7.0\gamma^{1/4}\}$; the hitting-time bound with $5.2\gamma^{1/4}$ (claimed $25\gamma^{1/4}$); the unconditional form $320+2.6\gamma^{1/2}$ |
| R3 | **[proved]** | Theorem LB: for $\gamma\ge10^8$ (claimed $4\cdot10^{20}$), with constant $4.9\cdot10^{-3}$ (claimed $2\cdot10^{-3}$); exact order $\gamma^{1/4}$ |

**Level reached: 3.** No claim is believed false.

Points worth noting:
1. **Normalisation.** The claimed constants of R2 are exactly $32/(2\pi)=5.1$ and $6\sqrt2\cdot25/(2\pi)=33.8\le34$. They
   therefore encode the factor $1/(2\pi)$ of Lemma N, which matches the paper's radial formula, together with the claimed
   hitting-time bound $25\gamma^{1/4}$. Without that factor, the same route would give $32+212\gamma^{1/4}$.
2. **Where 320 comes from.** It is $40/(r_1/2)^2$ from Proposition C. R1 alone cannot control $x\to0$.
3. **R3's threshold is not needed.** The hypothesis $\gamma\ge4\cdot10^{20}$ is far stronger than necessary. The only
   $\gamma$-dependent loss in my proof is the outer mass $\varepsilon_{\rm out}$, which is about $\gamma^{-1/4}$ and is already
   $\le0.115$ at $\gamma=10^8$.
4. **Nothing is sharp.** Relative to the numerics, the bounds in R1, Lemma 2 and Lemma 5 are off by factors of about 4,
   1.3 and 6–8 respectively.
5. **Independence.** The proofs were reconstructed without access to the constructors' write-ups, so I cannot say whether
   they follow the same route. R1 follows the route suggested in the task statement (resistance inequality plus an
   on-diagonal ODE argument).
