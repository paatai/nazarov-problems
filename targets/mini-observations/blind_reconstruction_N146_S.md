# Blind reconstruction — N146, "Theorem S" (statements S1, S2)

**Role:** blind reconstructor. **Level: 1** (only the hypotheses and the claimed conclusions were given; no lemma statements).

**Blindness record.** Read: `targets/ROLES.md`; `paper/mini-observations/main.tex` (intro + section "Sublevel sets of
logarithmic potentials" only); the arXiv source of Borichev–Nazarov–Sodin (math/0301217, downloaded to a private
directory under `/tmp`, Sections 2–3 and 6.2). **Not read:** `constructor_B_N146.md`, `blind_reconstruction_N146.md`, any
`audit_hostile_N146*.md`, `code_B_N146/`, `code_blind_N146/`, `code_hostile_N146*/`, and also (to be safe) `AUDIT.md`,
`NOTE.md`, `audit_hostile.md`, `blind_reconstruction.md`. Consequently the "compare with the written proof" step of the
protocol is **not** done here; it is left to the coordinator.

## Verdicts (summary)

| statement | verdict | constants |
|---|---|---|
| S1 (lower bound) | **VALID** — complete independent proof in Part B | $\kappa=\dfrac{(1-c)\,e^{-(1-c)/2}\,\tau_0^{2(1-c)}}{32e(3-2c)}$, $\tau_0=\min\{\tfrac{(1-c)\delta_0}{8},\tfrac12\}$, $s_0=e^{-L_0}$ with $L_0=\tfrac2c\big[(1+2c)\log\tfrac{2(1+2c)}{c\tau_0}+\log\tfrac3{1-c}\big]$ |
| S2 (sharpness) | **VALID** — explicit family in Part A | $C(c,\delta)=16e^{6c}(\delta+4)^{2(1-c)}$; family $u_m=g_{\Omega_m}(\cdot,\infty)-m\,g_{\Omega_m}(\cdot,0)$, $\Omega_m=\widehat{\mathbb C}\setminus[m^2,1]$, $0<m\le\frac12$ |

Together: for fixed $c\in(0,1)$, $\delta>0$ and $|E|=s\to0$, the minimal $|F|$ is $\asymp_{c,\delta}\ s^c(\log\frac1s)^{-2(1-c)}$.
(For the family of Part A the ratio $|F|/(s^cL^{-2(1-c)})$ even converges, to $(4e^{-2}\delta^2)^{1-c}$; see A.5.)

## Setting and notation

$U^\mu(z)=\int\log|z-\zeta|\,d\mu(\zeta)$; $u=U^\mu+C$ with $\mu\ge0$ compactly supported, $\mu(\mathbb C)\le1$, $C\in\mathbb R$, and
$u\le0$ on $[0,1]$ ("admissible"). For $\delta>0$: $E=\{x\in[0,1]:u(x)\le-\delta\}$, $F=\{x\in[0,1]:u(x)\le-c\delta\}$,
$s=|E|$, $L=\log(1/s)$. $\Omega:=\widehat{\mathbb C}\setminus[0,1]$ and $g(z)=g_\Omega(z,\infty)$ (so $g(z)=\log|z|+\log4+o(1)$
at $\infty$, $g=0$ on $[0,1]$). $D(y,r)$ is the closed disc, $\log^+t=\max(\log t,0)$.

---

## Part A — S2 (sharpness): an explicit family

### A.1 Construction
Fix $m\in(0,\tfrac12]$ and put
$$\varepsilon=m^2,\qquad K=[\varepsilon,1],\qquad \Omega_m=\widehat{\mathbb C}\setminus K,\qquad R=\frac{1+m}{1-m},\qquad T=\frac{1+\varepsilon}{1-\varepsilon}.$$
Note $m=\frac{R-1}{R+1}$, $R-1=\frac{2m}{1-m}$, $R^2-1=\frac{4m}{(1-m)^2}$, $m(R^2-1)=(R-1)^2$, and $R+R^{-1}=2T$.
The affine map $\tau(z)=\frac{2z-1-\varepsilon}{1-\varepsilon}$ sends $K$ onto $[-1,1]$ and $0\mapsto-T$; the Joukowski map
$J(w)=\frac12(w+w^{-1})$ maps $\{|w|>1\}\cup\{\infty\}$ conformally onto $\widehat{\mathbb C}\setminus[-1,1]$, with
$J(-R)=-T$. Let $W=J^{-1}\circ\tau:\Omega_m\to\{|w|>1\}\cup\{\infty\}$ (conformal, $W(\infty)=\infty$, $W(0)=-R$). Since the Green
function of $\{|w|>1\}$ is $\log|w|$ (pole $\infty$) and $\log\big|\frac{1-\bar w_0w}{w-w_0}\big|$ (pole $w_0$), conformal invariance gives
$$g_{\Omega_m}(z,\infty)=\log|W(z)|,\qquad g_{\Omega_m}(z,0)=\log\Big|\frac{1+RW(z)}{W(z)+R}\Big| .$$
Define
$$u_m:=g_{\Omega_m}(\cdot,\infty)-m\,g_{\Omega_m}(\cdot,0)\ \text{ on }\Omega_m\setminus\{0\},\qquad u_m:=0\ \text{on }K,\qquad u_m(0):=-\infty .$$
In the $w$-plane, $u_m=U\circ W$ with $U(w)=\log|w|+m\log|w+R|-m\log|1+Rw|$ $(|w|\ge1)$. Since $|e^{i\theta}+R|=|1+Re^{i\theta}|$,
$U=0$ on $|w|=1$, consistent with $u_m=0$ on $K$; $u_m$ is continuous on $\mathbb C\setminus\{0\}$ (every point of $K$ is regular).

### A.2 Admissibility
*Radial derivative on the circle.* For $w=re^{i\theta}$ at $r=1$:
$\partial_rU=1+m\,\mathrm{Re}\frac{e^{i\theta}}{e^{i\theta}+R}-m\,\mathrm{Re}\frac{Re^{i\theta}}{1+Re^{i\theta}}=1-\frac{m(R^2-1)}{|1+Re^{i\theta}|^2}.$
As $|1+Re^{i\theta}|^2\ge(R-1)^2$ with equality iff $\theta=\pi$, and $m(R^2-1)/(R-1)^2=1$, we get $\partial_rU(e^{i\theta})>0$ for
$\theta\ne\pi$ and $=0$ at $\theta=\pi$ (i.e. at $w=-1$, the image of the left endpoint $x=\varepsilon$).

*Subharmonicity.* (i) On $\Omega_m\setminus\{0\}$, $u_m$ is harmonic. (ii) Near $0$, $-m\,g_{\Omega_m}(z,0)=m\log|z|+$harmonic, so $u_m$
is subharmonic there. (iii) Let $x^*\in(\varepsilon,1]$. Its preimages on the circle are $e^{\pm i\theta^*}$ with $\theta^*\ne\pi$; $U$ is
smooth near them, $U=0$ on the circle and $\partial_rU>0$ near $e^{\pm i\theta^*}$, so $U>0$ on $\{1<|w|<1+\eta\}$ near these points.
Hence $u_m>0$ on a punctured neighbourhood of $x^*$ minus $K$, $u_m=0$ on $K$, and the sub-mean-value inequality
$u_m(x^*)=0\le$ (circle averages) holds trivially. (iv) The single point $x=\varepsilon$ is removable: $u_m$ is subharmonic on
a punctured neighbourhood and bounded above there (continuous), so it extends subharmonically, with value
$\limsup=u_m(\varepsilon)=0$ (removable singularity theorem for subharmonic functions bounded above near a polar set, e.g.
Ransford, *Potential theory in the complex plane*, Thm 3.6.1). So $u_m$ is subharmonic on $\mathbb C$.

*Representation.* Let $\mu=\frac1{2\pi}\Delta u_m\ge0$ (Riesz measure). It is supported in $K\cup\{0\}\subset[0,1]$, hence finite.
$h=u_m-U^\mu$ is harmonic on $\mathbb C$ (Weyl), and since $u_m(z)=\log|z|+O(1)$ at $\infty$ (because $g_{\Omega_m}(z,0)\to g_{\Omega_m}(\infty,0)<\infty$),
$h(z)=(1-\mu(\mathbb C))\log|z|+O(1)$. A harmonic function on $\mathbb C$ that is $O(\log|z|)$ is constant (it is $\mathrm{Re}\,f$ with
$f$ entire of sublinear growth by Borel–Carathéodory). Hence $\mu(\mathbb C)=1$ and $u_m=U^\mu+C_m$. So $u_m$ is admissible
($\mu$ is a probability measure on $[0,1]$; explicitly $\mu=m\delta_0+\nu$, $\nu$ on $K$, but this is not needed).

### A.3 Shape of $u_m$ on $[0,1]$
$u_m=0$ on $K=[m^2,1]$. For $x\in(0,\varepsilon)$: $\tau(x)\in(-T,-1)$, $W(x)=-\rho$ with $\rho\in(1,R)$, and
$$x=\tfrac{1-\varepsilon}{4}\Big(R+\tfrac1R-\rho-\tfrac1\rho\Big)=\frac{1-\varepsilon}{4}\,\frac{(R-\rho)(R\rho-1)}{R\rho},\qquad
u_m(x)=\varphi(\rho):=\log\rho+m\log(R-\rho)-m\log(R\rho-1).$$
Then $\varphi(1)=0$ and, using $m(R^2-1)=(R-1)^2$,
$$\varphi'(\rho)=\frac1\rho-\frac{m(R^2-1)}{(R-\rho)(R\rho-1)}=-\frac{R(\rho-1)^2}{\rho(R-\rho)(R\rho-1)}<0\quad(1<\rho<R).$$
Since $x\mapsto\rho$ is a decreasing bijection $(0,\varepsilon)\to(1,R)$, $u_m$ is continuous and strictly increasing on $(0,\varepsilon]$,
from $-\infty$ to $0$. Hence $u_m\le0$ on $[0,1]$, and for every $t>0$, $\{x\in[0,1]:u_m(x)\le-t\}=[0,x_t]$ with $u_m(x_t)=-t$,
$x_t\in(0,\varepsilon)$.

### A.4 Two-sided bounds for $x_t$
Eliminating $R-\rho$ via the formula for $x$:
$$u_m(x)=m\log x+\Theta(\rho),\qquad \Theta(\rho)=(1+m)\log\rho-2m\log(R\rho-1)+m\log\frac{4R}{1-m^2}.$$
For $\rho\in[1,R]$: $0\le\log\rho\le\log R$ and $\log(R-1)\le\log(R\rho-1)\le\log(R^2-1)$. Using
$\log\frac{4R}{1-m^2}=\log4-2\log(1-m)$ one gets
$$\frac{\Theta_-}{m}:=\frac{\min\Theta}{m}\ \ge\ 2\log\tfrac1m-\log4+2\log(1-m),\qquad
\frac{\Theta_+}{m}:=\frac{\max\Theta}{m}\ \le\ 2\log\tfrac1m+\frac{(1+m)\log R}{m}\ \le\ 2\log\tfrac1m+6$$
(the last step: $\log R\le\frac{2m}{1-m}$ and $m\le\frac12$). From $m\log x_t=-t-\Theta(\rho_t)$:
$$e^{-(t+\Theta_+)/m}\ \le\ x_t\ \le\ e^{-(t+\Theta_-)/m}.$$

### A.5 Conclusion of S2
With $|E|=x_\delta$, $|F|=x_{c\delta}$:
$$\frac{|F|}{|E|^c}\le e^{(c\Theta_+-\Theta_-)/m}=e^{-(1-c)\Theta_-/m}\,e^{c(\Theta_+-\Theta_-)/m}
\le\Big(\tfrac{4m^2}{(1-m)^2}\Big)^{1-c}\Big(\tfrac{4e^6}{(1-m)^2}\Big)^{c}\le 16\,e^{6c}\,m^{2(1-c)} .$$
Also $L=\log\frac1{|E|}\le\frac{\delta+\Theta_+}{m}\le\frac\delta m+2\log\frac1m+6$, so $mL\le\delta+\frac2e+3<\delta+4$, i.e.
$m<(\delta+4)/L$. Therefore, for every $m\in(0,\frac12]$,
$$|F|\ \le\ 16\,e^{6c}(\delta+4)^{2(1-c)}\ |E|^c\Big(\log\frac1{|E|}\Big)^{-2(1-c)},\qquad 0<|E|\le\frac{4m^2}{(1-m)^2}e^{-\delta/m}\le16m^2e^{-\delta/m}\xrightarrow[m\to0]{}0 .$$
This proves S2 for every $c\in(0,1)$ and every $\delta>0$. **[proved]** (Since $x_\delta$ depends continuously on $m$ and
$x_\delta\to0$ as $m\to0$, every value $|E|\in(0,x_\delta(\frac12)]$ is attained by the family.)

*Asymptotics (for the record).* $\Theta(\rho)\to\Theta(R)$ as $x\to0$ and $x_0:=e^{-\Theta(R)/m}=\frac{4m^2}{(1-m)^2}R^{-(1+m)/m}\sim4e^{-2}m^2$;
$u_m(x)=m\log(x/x_0)+O(x/m)$ for $x\ll m^2$, and $L=\delta/m+2\log(1/m)+O(1)$, whence for fixed $c,\delta$:
$|F|\,/\,\big(|E|^cL^{-2(1-c)}\big)\to(4e^{-2}\delta^2)^{1-c}$ as $m\to0$ (checked numerically in Part C).

*Mechanism.* $u_m$ vanishes on $[m^2,1]$; the atom $m\delta_0$ is balanced by removing $m\times$(harmonic measure of $\Omega_m$ at $0$)
from the equilibrium measure of $K$; positivity of the remaining measure forces $m\le\sqrt\varepsilon$ (endpoint density of the
equilibrium measure $\sim x^{-1/2}$), and $m=\sqrt\varepsilon$ is exactly the case where $u_m\le0$ also on $(0,\varepsilon)$. The local scale is
$\varepsilon=m^2$ instead of $m$ (Theorem thm:bns), which turns the loss $(\log)^{-(1-c)}$ of Corollary cor:log into $(\log)^{-2(1-c)}$.

---

## Part B — S1 (lower bound): independent proof

**Idea.** Fix a scale $D\asymp(\delta/L)^2$. Split $\log|y-\zeta|=\log\max(D,|y-\zeta|)-\log^+\frac{D}{|y-\zeta|}$, i.e. $u=a-N$ on $\mathbb R$,
where $a(y)$ is the mean of $u$ over the circle $|z-y|=D$ and $N$ is the potential of $\mu$ with the *nonnegative, truncated*
kernel $\log^+(D/|\cdot|)$. The function $a$ is $\frac1D$-Lipschitz and, by Bernstein–Walsh, $a\le2\sqrt D$ on $[0,1]$
(this is the only place where $u\le0$ enters, and $\sqrt D$ is where the endpoint scale $m^2$ comes from). For $N$ an
"ideal" bound holds at scale $D$ (Lemma 4, proved with a Cartan-type estimate); a dyadic stopping time sums the local
bounds. The error $2\sqrt D$ in $a$ shifts the exponent from $c$ to $b=c+4\sqrt D/\delta$, which costs only
$(s/D)^{b-c}\ge e^{-4\sqrt D L/\delta}=O(1)$ when $\sqrt D\lesssim\delta/L$. This gives $|F|\gtrsim D^{1-c}s^c\asymp s^c(\delta/L)^{2(1-c)}$.

### B.1 Lemma 1 (global upper bound)
*If $u$ is admissible then $u\le g$ on $\mathbb C$, and $g(z)\le 2\sqrt{\operatorname{dist}(z,[0,1])}$.*

*Proof.* $v=u-\mu(\mathbb C)g$ is subharmonic on $\Omega\setminus\{\infty\}$ and $v(z)\to C-\mu(\mathbb C)\log4$ at $\infty$, so it extends
subharmonically to $\Omega$ (isolated singularity, bounded above). For $x\in[0,1]$, $\limsup_{z\to x}v(z)\le\limsup_{z\to x}u(z)\le u(x)\le0$
($u$ u.s.c., $g\to0$ at the regular boundary). By the maximum principle on the domain $\Omega\subset\widehat{\mathbb C}$, $v\le0$, so
$u\le\mu(\mathbb C)g\le g$ on $\Omega$; on $[0,1]$, $u\le0=g$. For the second claim map $t=2z-1$: $g(z)=g_{[-1,1]}(t)$,
whose level sets are the ellipses $|t-1|+|t+1|=2\cosh\xi$, $g=\xi$. If $p\in[-1,1]$ is nearest to $t$ and $d=|t-p|$, then
$|t-1|+|t+1|\le|p-1|+|p+1|+2d=2+2d$, so $g\le\operatorname{arccosh}(1+d)\le\sqrt{2d}$ (as $\cosh\sqrt{2d}\ge1+d$). With
$d=2\operatorname{dist}(z,[0,1])$ this is $g(z)\le2\sqrt{\operatorname{dist}(z,[0,1])}$. $\square$

### B.2 Lemma 2 (splitting at scale $D$)
For $D>0$ and $y\in\mathbb R$ put
$$a(y)=C+\int\log\max(D,|y-\zeta|)\,d\mu(\zeta)=\frac1{2\pi}\int_0^{2\pi}u(y+De^{i\theta})\,d\theta,\qquad N(y)=\int\log^+\frac{D}{|y-\zeta|}\,d\mu(\zeta)\in[0,\infty].$$
*Then $u(y)=a(y)-N(y)$; $|a(y)-a(y')|\le|y-y'|/D$; and $a(y)\le2\sqrt D$ for $y\in[0,1]$.*

*Proof.* $\log r=\log\max(D,r)-\log^+(D/r)$ pointwise; the circle mean of $\log|z-\zeta|$ over $|z-y|=D$ is
$\log\max(D,|y-\zeta|)$ (Fubini is fine: the integrand is bounded above). $r\mapsto\log\max(D,r)$ is $\frac1D$-Lipschitz and
$\mu(\mathbb C)\le1$. Finally $a(y)\le\max_{|z-y|=D}u\le\max_{|z-y|=D}g\le2\sqrt D$ by Lemma 1, because every point of that
circle is within distance $D$ of $y\in[0,1]$. $\square$

### B.3 Lemma 3 (Cartan-type estimate on the line)
*Let $\nu\ge0$ be a finite measure on $\mathbb C$ with compact support and mass $M>0$, and $H>0$. Then
$|\{y\in\mathbb R:\ U^\nu(y)<M\log(H/e)\}|\le4H$.*

*Proof.* Let $X=\{y\in\mathbb R:\exists t>0,\ \nu(D(y,t))>Mt/H\}$. Since $\nu(D(y,t))\le(\pi_*\nu)([y-t,y+t])$ ($\pi=\mathrm{Re}$), every
$y\in X$ lies in an open interval $I$ with $\pi_*\nu(I)>\frac{M}{2H}|I|$; by the rising-sun/1-D covering lemma
(the uncentred maximal function of a finite measure on $\mathbb R$ has weak-(1,1) constant $2$) $|X|\le2M/(M/2H)=4H$.
If $y\notin X$, then $n(t):=\nu(D(y,t))\le\min(M,Mt/H)$; with $T\ge H$ larger than $\max_{\zeta\in\operatorname{supp}\nu}|y-\zeta|$,
$$U^\nu(y)=M\log T-\int_0^T\frac{n(t)}t\,dt\ \ge\ M\log T-\int_0^H\frac MH\,dt-\int_H^T\frac Mt\,dt=M\log\frac He .$$
So $\{U^\nu<M\log(H/e)\}\subset X$. $\square$

### B.4 Lemma 4 (core lemma: ideal bound for the truncated potential)
*Let $\nu\ge0$ be a Borel measure on $\mathbb C$ with $\nu(\mathbb C)\le1$, $D>0$, $N(y)=\int\log^+\frac D{|y-\zeta|}d\nu(\zeta)$.
Let $b\in(0,1)$, $K_3\ge\frac1{2(1-b)}$, $K_4=K_3+2$, $\kappa_3=(8eK_4)^{-1}$. Let $J\subset\mathbb R$ be a compact interval of
length $\ell$, $A\subset J$ measurable with $\sigma=|A|>0$, $\Delta\in\mathbb R$, and $N\ge\Delta$ on $A$. If $K_4\ell\le D$ and
$\ell\le\kappa_3D^{1-b}\sigma^b$, then there is $y\in A$ with*
$$N(y')\ \ge\ b\Delta-e\ell/D\qquad\text{for all real }y'\text{ with }|y'-y|\le\ell/2 .$$

*Proof.* Put $h=\ell/2$ and $\tilde N(y)=\int\log^+\frac{D}{|y-\zeta|+h}\,d\nu(\zeta)$. If $|y'-y|\le h$ then $|y'-\zeta|\le|y-\zeta|+h$, so
$N(y')\ge\tilde N(y)$; it suffices to find $y\in A$ with $\tilde N(y)\ge b\Delta-2eh/D$. This is trivial if $\Delta\le0$. Let $\Delta>0$ and
assume, for contradiction, $\tilde N(y)<b\Delta-2eh/D$ for all $y\in A$.

Let $R_0=K_3\ell$, $\nu_1=\nu|_{\{\operatorname{dist}(\zeta,J)<R_0\}}$, $\nu_2=\nu-\nu_1$, $M_1=\nu_1(\mathbb C)$, and split $N=N_1+N_2$,
$\tilde N=\tilde N_1+\tilde N_2$ accordingly. Fix $y\in J$.

(i) *Far part.* For $\nu_2$-a.e. $\zeta$, $r=|y-\zeta|\ge R_0$. With $\rho=r/D$, $\eta=h/D\le\frac1{2K_4}\le\frac15$, we claim
$\log^+\frac1{\rho+\eta}\ge b\log^+\frac1\rho-e\eta$. If $\rho\ge1$ the right side is negative. If $\rho<1\le\rho+\eta$: the left side is $0$
and the right side is $\le b(\frac1\rho-1)-e\eta\le\eta(\frac b\rho-e)<0$ since $\rho\ge1-\eta>\frac be$. If $\rho+\eta<1$: the left side is
$\ge\log\frac1\rho-\frac\eta\rho$, and $(1-b)\log\frac1\rho\ge\frac\eta\rho-e\eta$ holds trivially if $\rho\ge\frac1e$, and if $\rho<\frac1e$ because then
$(1-b)\log\frac1\rho>1-b\ge\frac1{2K_3}\ge\frac{h}{R_0}\ge\frac\eta\rho$. Integrating ($\nu_2(\mathbb C)\le1$): $\tilde N_2(y)\ge bN_2(y)-eh/D$.

(ii) *Near part.* For $\nu_1$-a.e. $\zeta$: $|y-\zeta|<\ell+R_0$, hence $|y-\zeta|+h<K_4\ell\le D$. So $\tilde N_1(y)\ge M_1\log\frac D{K_4\ell}\ge0$ and
$N_1(y)=M_1\log D-U^{\nu_1}(y)$.

(iii) For $y\in A$: $M_1\log\frac D{K_4\ell}+bN_2(y)-\frac{eh}D\le\tilde N(y)<b\Delta-\frac{2eh}D$, and $N_1(y)+N_2(y)=N(y)\ge\Delta$, so
$bN_1(y)>M_1\log\frac{D}{K_4\ell}+\frac{eh}D>M_1\log\frac D{K_4\ell}$. In particular $M_1>0$, and
$$U^{\nu_1}(y)<M_1\Big[\log D-\tfrac1b\log\tfrac D{K_4\ell}\Big]=M_1\log\frac He,\qquad H:=eD\Big(\frac{K_4\ell}{D}\Big)^{1/b}\qquad(y\in A).$$

(iv) By Lemma 3, $\sigma=|A|\le4H$. But $\frac{K_4\ell}D\le K_4\kappa_3(\sigma/D)^b=(8e)^{-1}(\sigma/D)^b$, so
$4H\le4eD(8e)^{-1/b}\sigma/D\le\sigma/2$, a contradiction. $\square$

### B.5 Proof of S1
Let $c\in(0,1)$, $\delta_0>0$, $\tau_0=\min\{(1-c)\delta_0/8,\ 1/2\}$,
$$L_0=\frac2c\Big[(1+2c)\log\frac{2(1+2c)}{c\,\tau_0}+\log\frac3{1-c}\Big],\qquad s_0=e^{-L_0}.$$
Let $u$ be admissible, $\delta\ge\delta_0$, $0<s=|E|\le s_0$, $L=\log\frac1s\ge L_0$. Choose
$$\sqrt D=\min\Big\{\frac{(1-c)\delta}{8L},\frac12\Big\},\quad b=c+\frac{4\sqrt D}{\delta},\quad K_3=\frac1{1-c},\quad K_4=\frac{3-2c}{1-c},\quad
\kappa_3=\frac{1-c}{8e(3-2c)},\quad \theta=\min\Big\{\frac{2\sqrt D}{1+e},\frac1{K_4}\Big\}.$$
Then $D\le\frac14$, $\sqrt D\ge\tau_0/L$, $b-c\le\frac{1-c}{2L}\le\frac{1-c}2$ (so $c<b\le\frac{1+c}2$ and $K_3\ge\frac1{2(1-b)}$), and
$(b-c)L\le\frac{1-c}2$.

*Two consequences of $L\ge L_0$.* (F1) $s\le D$; (F2) $\theta(D/s)^c\ge1$. Indeed $\theta\ge\frac{(1-c)\tau_0}{3L}$ and $D/s\ge\tau_0^2e^L/L^2$,
so (F2) follows from $cL\ge(1+2c)\log L+\log\frac{3}{(1-c)\tau_0^{1+2c}}$, which follows from $L\ge L_0$ via
$\log L\le\frac{L}{t}+\log t-1$ with $t=\frac{2(1+2c)}{c}$. (F1) $\Leftarrow$ $L-2\log L\ge2\log\frac1{\tau_0}$ $\Leftarrow$ $L\ge4\log\frac1{\tau_0}+4\log4-4$, which is
implied by $L\ge L_0$ (note $L_0\ge6\log\frac6{\tau_0}$).

*Stopping time.* Call a closed dyadic interval $J\subset[0,1]$ *qualifying* if $|J|\le\theta D$ and $|J|\le\kappa_3D^{1-b}|E\cap J|^b$.
Let $\mathcal J$ be the family of maximal qualifying intervals.

1. *$\mathcal J$ covers a.e. point of $E$, with disjoint interiors.* For a.e. $x\in E$ (density point, not dyadic), the dyadic
 $J_k(x)\ni x$ of length $2^{-k}$ satisfy $|E\cap J_k|\ge\frac12|J_k|$ and $|J_k|^{1-b}\le\kappa_32^{-b}D^{1-b}$, $|J_k|\le\theta D$ for large $k$,
 hence qualify; the largest qualifying $J_k(x)$ is maximal. Distinct maximal dyadic intervals have disjoint interiors. So
 $\sum_{J\in\mathcal J}|E\cap J|=s$.
2. *Size.* For $J\in\mathcal J$: $|J|\ge\frac{\kappa_3}2D^{1-b}|E\cap J|^b$. Indeed $J\ne[0,1]$ and its dyadic parent $J^*$ does not qualify: either
 $|J^*|>\theta D$, and then $|J|>\frac{\theta D}2\ge\frac D2(s/D)^c\ge\frac D2(s/D)^b\ge\frac12D^{1-b}|E\cap J|^b$ by (F2), (F1), $b\ge c$; or
 $|J^*|>\kappa_3D^{1-b}|E\cap J^*|^b\ge\kappa_3D^{1-b}|E\cap J|^b$.
3. *Each $J\in\mathcal J$ is half filled by $F$.* Let $\ell=|J|$, $A=E\cap J$, $\sigma=|A|>0$, $a,N$ as in Lemma 2, $a_J=\min_Ja$.
 For $y\in A$, $N(y)=a(y)-u(y)\ge a_J+\delta=:\Delta_J$. Lemma 4 applies with $\nu=\mu$ ($K_4\ell\le K_4\theta D\le D$,
 $\ell\le\kappa_3D^{1-b}\sigma^b$) and gives $y_J\in A$ with $N(y')\ge b\Delta_J-e\ell/D$ for $|y'-y_J|\le\ell/2$. For such $y'\in J$,
 using $a(y')\le a_J+\ell/D$, $(1-b)a_J\le2\sqrt D$ (Lemma 2) and $(1+e)\ell/D\le(1+e)\theta\le2\sqrt D$:
 $$u(y')=a(y')-N(y')\le(1-b)a_J-b\delta+(1+e)\tfrac\ell D\le2\sqrt D-c\delta-4\sqrt D+2\sqrt D=-c\delta .$$
 So $F\supset J\cap[y_J-\frac\ell2,y_J+\frac\ell2]$, a set of length $\ge\ell/2$.
4. *Summation.* By 1–3 and the subadditivity of $t\mapsto t^b$,
 $$|F|\ge\tfrac12\sum_{\mathcal J}|J|\ge\tfrac{\kappa_3}4D^{1-b}\sum_{\mathcal J}|E\cap J|^b\ge\tfrac{\kappa_3}4D^{1-b}s^b
 =\tfrac{\kappa_3}4D^{1-c}s^c\,(s/D)^{b-c}\ge\tfrac{\kappa_3}{4}e^{-(1-c)/2}D^{1-c}s^c,$$
 because $0\le\log(D/s)\le L$ (by (F1) and $D\le1$) and $(b-c)L\le\frac{1-c}2$. Finally $D^{1-c}\ge(\tau_0/L)^{2(1-c)}$.

Hence, for all admissible $u$, all $\delta\ge\delta_0$ and all $0<|E|\le s_0$,
$$|F|\ \ge\ \kappa\,|E|^c\Big(\log\frac1{|E|}\Big)^{-2(1-c)},\qquad \kappa=\kappa(c,\delta_0)=\frac{(1-c)\,e^{-(1-c)/2}\,\tau_0^{2(1-c)}}{32\,e\,(3-2c)} .$$
**[proved]** $\blacksquare$

### B.6 Remarks on the proof
* Hypotheses used: $\mu\ge0$ (Lemma 3, Lemma 4), $\mu(\mathbb C)\le1$ (Lemma 1, the Lipschitz bound, $\nu_2(\mathbb C)\le1$ in Lemma 4),
 compact support (Lemma 1 at $\infty$, Lemma 3), $u\le0$ on $[0,1]$ (only in Lemma 1). No reduction to measures on $[0,1]$
 (balayage) is needed; $\mu$ may live anywhere in $\mathbb C$.
* The proof gives, for every admissible $D\in(0,\frac14]$ with $4\sqrt D\le\frac{1-c}2\delta$ (and $s$ small in terms of $D$),
 $|F|\ge\frac{\kappa_3}4D^{1-b}s^b$ with $b=c+4\sqrt D/\delta$; optimising $D$ gives the $(\delta/L)^2$ scale.
* Dependence on $\delta_0$: $\kappa\asymp_c\delta_0^{2(1-c)}$ as $\delta_0\to0$. This order is sharp: the family of Part A has
 $|F|/(|E|^cL^{-2(1-c)})\to(4e^{-2}\delta^2)^{1-c}$, which tends to $0$ like $\delta^{2(1-c)}$. In particular no bound uniform in
 $\delta\to0$ is possible, which explains the hypothesis $\delta\ge\delta_0$.
* For $\delta\gtrsim L$ the cap $\sqrt D=\frac12$ is active and the proof gives the stronger $|F|\ge\kappa' s^c$; this is
 consistent with Proposition prop:sym and Theorem thm:bns ($m$ is then not small).
* Possible weak points checked: the case split in Lemma 4(i) at the truncation radius $\rho\approx1$ (absorbed by the additive
 error $e\eta$, which costs $eh/D\ll\sqrt D$); the case $\Delta_J\le0$ (Lemma 4 is then trivial and step 3 still gives $u\le-c\delta$
 because $(1-b)a_J\le0$); points with $u=-\infty$ (allowed, $N=\infty$ there); maximal dyadic intervals at the top level
 (excluded since $\theta D<1$).

---

## Part C — numerical sanity checks **[numerical]** (evidence only)
Code: `code_blind_N146_S/` (`check_S2.py`, `check_S1_lemmas.py`, `check_paper_family.py`, outputs `*.out`), mpmath at 40
digits (adaptive extra digits where $R-\rho\approx x/m$ cancels), run with `nice -n 10`, one core.

1. *Family of Part A is a genuine potential.* For $m=0.5,0.2,0.05$ the closed form of A.3 agrees with direct quadrature of
 $m\log|x|+U^\nu(x)+C_m$, $\nu=\frac1\pi\big(1-\frac{m(R^2-1)}{1+2R\cos\theta+R^2}\big)d\theta$ on $K$ (i.e. $\omega_K-m\cdot$harmonic measure at $0$),
 $C_m=-\log\frac{1-\varepsilon}4-m\log R$, to $\le1.1\cdot10^{-34}$ at 7 points in $(0,\varepsilon)\cup K$; $\nu(K)=1-m$; $\min$ density $=0$
 (attained at the left endpoint, up to $10^{-40}$ rounding); $u_m<0$ and strictly increasing on a 400-point grid of $(0,\varepsilon)$.
2. *Sharp asymptotics.* $|F|/(|E|^cL^{-2(1-c)})$ for $m=0.5,\dots,1.6\cdot10^{-4}$ ($L$ up to $3\cdot10^4$), $c\in\{0.3,0.5,0.8\}$,
 $\delta\in\{0.1,1,5\}$: always $\le C(c,\delta)$ (by a factor $\ge10^2$), and converging to $(4e^{-2}\delta^2)^{1-c}$, e.g.
 $c=0.5,\delta=1$: $0.7379$ at $m=1.6\cdot10^{-4}$ vs. limit $0.7358$; $c=0.3,\delta=5$: $6.199$ vs. $6.194$.
3. *Contrast with Theorem thm:bns.* For $u_m=m\log|z|+(1-m)\log|z-2|+H(m)-\log2$ the same normalised ratio grows like
 $L^{1-c}$ (ratio$/L^{1-c}\to1.43$ for $c=0.5$, $\to2.49$ for $c=0.3$), i.e. that family loses only $(\log)^{-(1-c)}$, as in
 Corollary cor:log; the family of Part A is better by exactly $L^{-(1-c)}$, matching S1.
4. *Lemmas 1–2.* $\max g/(2\sqrt{\operatorname{dist}})=0.99999857$ over $4\cdot10^5$ random points (the bound is sharp at
 $z=-d$ and $z=1+d$); for 300 random admissible discrete potentials and $D\in[10^{-6},\frac14]$: $u=a-N$ to machine precision,
 $\max a/(2\sqrt D)=0.29\le1$, Lipschitz quotient $\le0.86\le1$.

The constants $\kappa,s_0$ of S1 are far from optimal (e.g. $c=\frac12$, $\delta_0=1$: $\kappa\approx1.4\cdot10^{-4}$, $L_0\approx46$,
$s_0\approx10^{-20}$; $c=0.3$: $\kappa\approx7.8\cdot10^{-5}$, $s_0\approx3\cdot10^{-27}$), so random
tests of S1 itself are uninformative and were not run; the numerics above only confirm S2, the sharpness of the order, and
the two elementary lemmas.

## Part D — status and comparison

* **S1: VALID** (level 1, independent reconstruction; complete proof in Part B, every step elementary or a cited standard fact:
 Bernstein–Walsh/maximum principle, Joukowski level ellipses, the 1-D rising-sun covering lemma, Lebesgue density).
* **S2: VALID** (explicit family, Part A; admissibility proved directly via the $w$-plane, the removable-singularity theorem
 and Liouville; numerically confirmed).
* **Exact order:** for fixed $c\in(0,1)$, $\delta>0$: $\min|F|\asymp_{c,\delta}|E|^c(\log\frac1{|E|})^{-2(1-c)}$ as $|E|\to0$; moreover the
 constant in S1 must degenerate like $\delta_0^{2(1-c)}$ as $\delta_0\to0$, and the proof's $\kappa$ has exactly this order.
* **Comparison with the written proof:** not performed, because the blindness rules of this task forbid reading
 `constructor_B_N146.md`. The coordinator should check whether the written proof (a) uses the same splitting
 $u=a-N$ at scale $D\asymp(\delta/L)^2$ or a different mechanism, and (b) whether its constants are compatible with the
 necessary order $\kappa\lesssim\delta_0^{2(1-c)}$ and with the limit $(4e^{-2}\delta^2)^{1-c}$ of the family $u_m$ of Part A.
