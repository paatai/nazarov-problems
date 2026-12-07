STATUS: IN PROGRESS (started 2026-12-07 14:15 UTC). Done so far: §1 cited facts, Lemma 2.1, Theorem 1, numerics, main
literature finding (§L below, preliminary). Pending: Lemma 3.1/Theorem 2 write-up, §4, interpretation, rest of literature, verdicts.

## L (preliminary, saved early). Literature: the profile V and the parabola identity are PARTLY KNOWN (flame-front theory)
The stationary equation of (B), $(\frac12u^2)_x+\Lambda u=0$, coincides after $u\mapsto-u$ with the steady inviscid Michelson–Sivashinsky (MS)
equation for the flame slope ($u_t+uu_x=\Lambda u$ at $\nu=0$, anti-dissipative). In that literature:
- Thual, Frisch, Hénon, J. Physique 46 (1985) 1485–1494, eqs. (4.9), (4.22): for small $\nu$ the steady periodic MS slope is approximated by
  $u(x)=-\frac1{\pi^2}\int_{\mathbb R}\cot\frac{x-iy}2\ln\coth\frac{|y|}4\,dy$ (pole density $\frac1{\pi^2\nu}\ln\coth\frac{|y|}4$). I checked (`code_auditA/tfh_compare.py`,
  and analytically: $\int_0^\infty\ln\coth\frac y4\,e^{-ny}dy=\frac{2O_n}n$) that this integral equals $-\frac2\pi\log\cot\frac x4=-V(\frac x{2\pi})$ exactly. TFH give
  no closed form, and their asymptotic constant (4.23) "$\frac1{2\pi}$" is a slip (correct: $\frac2\pi$).
- Joulin, Denet, Phys. Rev. E 78 (2008) 016315, arXiv:0806.4338, §IV eq. (35) and the sentence after it: "the TFH solution, eq. (32), has
  $\pi\phi_x=-2\,\mathrm{sign}(x)\log|\cot x/4|$" — **the closed form of $-V$** (2π-periodic). §V argues (formally, with principal values)
  that these continuum slopes satisfy the steady inviscid Sivashinsky equation for $x\ne0$, with flame speed $V=2N\nu(1-N\nu)=\frac12$ at
  $2N\nu=1$, i.e. exactly $\frac12V^2+\tilde HV=\frac12$. Their one-parameter family (35) is exactly the Möbius family $\mathrm{Im}\,q(I^*)$,
  $I(z)=\frac{z-a}{1-az}$, $a=\frac{1-A}{1+A}$, of Proposition 3, with the same constant (checked to $10^{-24}$, `code_auditA/jd_family.py`).
- McConnaughey, Ludford, Sivashinsky, Combust. Sci. Technol. 33 (1983) 113–121 (abstract): the long-period steady inviscid
  equation "represent[s] a wrinkled flame front whose slope has a logarithmic singularity at each wrinkle"; Sivashinsky, Ann. Rev.
  Fluid Mech. 15 (1983) 179, §3.2, reports this.
Not found there: the dissipative critical Burgers equation, the weak/distributional formulation, any rigorous proof, and any
non-uniqueness statement for a Cauchy problem.

# Hostile audit A (with literature check) — target rough-burgers (P046-Q3, problem N170)

Auditor: hostile auditor A. Scope: `constructor_A.md` §§1–4 (conventions, facts (S1)–(S5), Lemma 2.1, Theorem 1, Remark 2.2,
Lemma 3.1, Theorem 2, Remark 3.2, Lemma 4.1, Proposition 3). Version audited: `constructor_A.md` as present in the working tree on
2026-12-07 (49103 bytes). Sources checked: KNS TeX `data/src/P046/main.tex` (l. 113–124, 175–250, 305–310, 1771–2069), companion
paper `paper/burgers-continuity/main.tex` (whole file). I did not read other audit files of this target (independence).

## A. Conventions (§1 of constructor_A.md)

- Equations. KNS (bur1) = (79) (TeX l. 117–118, 1784–1786): $u_t=uu_x-(-\Delta)^{1/2}u$. (B): $u_t+uu_x+\Lambda u=0$. $u$ solves (79) iff
  $-u$ solves (B): $(-u)_t+(-u)(-u)_x+\Lambda(-u)=-(u_t-uu_x+\Lambda u)$. Correct.
- $\tilde H$: symbol $-i\,\mathrm{sgn}\,k$. Checked: $\tilde H\cos2\pi kx=\sin2\pi kx$, $\tilde H\sin2\pi kx=-\cos2\pi kx$; kernel
  $\mathrm{p.v.}\int_0^1f(y)\cot\pi(x-y)\,dy$ (the period-1 rescaling of $\frac1{2\pi}\mathrm{p.v.}\int f(x-t)\cot\frac t2\,dt$); numerically
  confirmed (check 1 below). $\Lambda=\partial_x\tilde H=\tilde H\partial_x$: symbol $2\pi ik\cdot(-i\,\mathrm{sgn}\,k)=2\pi|k|$. Correct.
- (F1) $\int(\tilde Hf)g=-\int f\tilde Hg$: both sides $=\sum_k(-i\,\mathrm{sgn}\,k)\hat f(k)\hat g(-k)$ (Parseval $\int fg=\sum\hat f(k)\hat g(-k)$, valid for
  all $f,g\in L^2$). Correct. (F2) correct.
- Definition D: derived from (B) by multiplying with $\varphi$ and integrating by parts; signs checked:
  $\iint(u_t+(\tfrac12u^2)_x+\Lambda u)\varphi=-\iint u\varphi_t-\int u_0\varphi(0)-\iint\tfrac12u^2\varphi_x+\iint u\Lambda\varphi$. Correct. It is the
  standard weak formulation (it is Alibaud–Andreianov's Definition of weak solution with $L^\infty$ replaced by $L^2_{loc}$, which is the
  minimal integrability for $u^2$).
- KNS weak solution (TeX l. 214–229): $u\in L^2([0,T],L^2)\cap C_w([0,T],L^2)$, $du/dt\in L^1([0,T],H^{-1})$,
  $(u,\varphi)_t=-\frac12(u^2,\varphi_x)-(u,(-\Delta)^\alpha\varphi)$ a.e. $t$, $(u,\varphi)(0)=(u_0,\varphi)$, for every smooth periodic $\varphi(x)$. Quoted
  correctly by the constructor. Sign: $(uu_x,\varphi)=-\frac12(u^2,\varphi_x)$, consistent with (79). KNS's circle length is immaterial
  (scaling $u(x,t)\mapsto u(Px,Pt)$; $V(x/P)$ is the stationary solution on $\mathbb R/P\mathbb Z$). KNS's mean-zero convention: $\hat V(0)=0$. OK.

## B. Facts (S1)–(S5) cited from the companion paper — are they there, do they apply?

Numbering checked in the TeX (shared counter per section): Lemma 2.2 = `lem:kernel`, 2.6 = `lem:smooth`, 3.2 = `lem:L1`,
3.5 = `lem:oleinik`, 4.1 = `lem:limit`, Prop. 4.2 = `prop:S`, Remark 4.3 = `rem:uniqueness`, Lemma 4.4 = `lem:rough`, Theorem A /
Theorem 7.2 = `thm:main`.

- (S1) Both inequalities are Prop. 4.2(a) verbatim. "Constants are fixed points" is **not stated** in the companion paper, but follows
  in one line: a constant $c$ lies in $H^1$, is a smooth solution, so $U_c=c$ by the uniqueness part of Lemma 4.1, and $S(t)c=U_c(t)$ by
  Prop. 4.2(a). (Minor citation fix F-1.) $S(\cdot)u_0\in C([0,\infty);L^1)$ is Prop. 4.2(a). OK.
- (S2) = Prop. 4.2(c) verbatim. OK.
- (S3) $S(t)u_0\in H^1$ for $t>0$ is Prop. 4.2(f) (hypothesis $u_0\in L^p$, $1<p<\infty$: satisfied by $V$). Classical smoothness on
  $\mathbb T\times[t_1,t_2]$, $0<t_1$: this is exactly the reasoning of Remark 4.3 ("$S(\cdot)u_0$ is a smooth solution on every compact
  subinterval of $(0,\infty)$ by (a), (b), (f) and Lemma 2.6"): $\psi=S(\varepsilon)u_0\in H^1$, $S(\varepsilon+\tau)u_0=U_\psi(\tau)$, smooth for $\tau>0$.
  "Smooth solution" (Def. 2.4) includes continuity of all $\partial_x^m u,\partial_x^m\partial_tu$ — enough for the integrations by parts of Lemma 3.1. OK.
- (S4) = Prop. 4.2(d) (for mean-zero data, every KNS-constructed solution of (79) with datum $u_0$ equals $-S(t)(-u_0)$). The consequence
  $S(t)u_0\to u_0$ in $L^p$ follows by applying KNS (95) to the datum $-u_0$. It is also derivable without KNS: $S(t)u_0\to u_0$ in $L^1$
  (S1) and $\|S(t)u_0\|_p\le\|u_0\|_p$ (S5) give weak $L^p$ convergence with $\limsup\|S(t)u_0\|_p\le\|u_0\|_p$, hence strong convergence
  (uniform convexity). OK.
- (S5) Not in the companion paper; the constructor proves it. Proof checked: for $\psi$ a Fejér mean (trigonometric polynomial) $U_\psi$ is
  smooth on $[\varepsilon,t]$ and $U_\psi(\varepsilon)\to\psi$ in $H^1\subset C$; KNS Lemma 5.1 (or directly companion Lemma 2.3 with the non-decreasing
  $\varphi(s)=|s|^{q-2}s$, which gives $\frac d{dt}\int|w|^q=-q\int\varphi(w)\Lambda w\le0$ since $\int|w|^qw_x=0$) on $[\varepsilon,t]$, then $\varepsilon\to0$;
  Fejér means are $L^q$-contractions and converge in $L^1$; a.e. subsequence and Fatou. $q=1$: (S1) with $v_0=0$ ($S(t)0=0$). Correct.

Verdict on §1: correct, with the one-line justification F-1 to be added.

## C. Lemma 2.1 — VALID

(a) Cauchy product: coefficient of $w^{2n}$ is $\sum_{m=0}^{n-1}\frac1{(2m+1)(2n-2m-1)}=\frac1{2n}\sum_m(\frac1{2m+1}+\frac1{2n-2m-1})=\frac{O_n}n$. Correct. The
series in $z$ is branch-free. $O_n\le1+\frac12\log(2n)$ (indeed $O_n=\frac12\log n+\log2+\frac\gamma2+o(1)$), so $\sum(O_n/n)^2<\infty$: $q\in H^2$.

(b) Branch issues — checked carefully. $w\mapsto\frac{1+w}{1-w}$ maps $\overline D\setminus\{1\}$ onto $\{\mathrm{Re}\,\zeta\ge0\}$ (with $-1\mapsto0$), so
$\overline D\setminus\{\pm1\}$ into $\{\mathrm{Re}\,\zeta\ge0\}\setminus\{0\}$, which avoids the cut $(-\infty,0]$ of $\mathrm{Log}$: $g$ continuous. $g$ even because
$\mathrm{Log}(1/\zeta)=-\mathrm{Log}\,\zeta$ for $|\arg\zeta|\le\frac\pi2$. Hence $g(\sqrt z)$ is independent of the root and continuous on $\overline D\setminus\{1\}$
(at $z=0$: $g(w)\to g(0)=0$). For $\theta=\pi x\in(0,\pi)$: $\frac{1+e^{i\theta}}{1-e^{i\theta}}=\frac{2\cos(\theta/2)}{-2i\sin(\theta/2)}=i\cot\frac\theta2$, $\cot\frac\theta2>0$, so
$\mathrm{Log}=\ell+\frac{i\pi}2$, $\mathrm{artanh}=\frac\ell2+\frac{i\pi}4$, square $=\frac{\ell^2}4-\frac{\pi^2}{16}+\frac{i\pi\ell}4$, and
$q=1+\frac8{\pi^2}(\cdot)=\frac12+\frac{2\ell^2}{\pi^2}+\frac{2i\ell}\pi=\frac12+\frac12V^2+iV$. Recomputed independently: correct.

(c) $L^2$ convergence of $q(re^{2\pi ix})$ to $q^*$, an a.e.-convergent sequence $r_j\to1$, and continuity of $q$ on $\overline D\setminus\{1\}$ give
$q^*=q(e^{2\pi i\cdot})$ a.e. Correct.

## D. Theorem 1 — (a)–(d) VALID; (e) VALID WITH FIX F-2

(a) $V(1-x)=\frac2\pi\log\tan\frac{\pi x}2=-V(x)$; bounds $0\le V\le\frac2\pi\log\frac2{\pi x}$ and $V\ge\frac2\pi\log\frac{\cos(\pi/4)}{\pi x/2}$ on $(0,\frac12]$ correct
($\tan y\ge y$, $\sin y\le y$, $\cos$ decreasing). Hence $e^{cV}\asymp x^{-2c/\pi}$ at $0$: integrable iff $c<\frac\pi2$. Correct.

(b) $V=\mathrm{Im}\,q^*=\frac8{\pi^2}\sum\frac{O_n}n\sin2\pi nx$; $\|V\|_{H^s}^2\asymp\sum n^{2s-2}\log^2n<\infty$ iff $s<\frac12$. Correct.

(c) $\tilde HV=-\frac8{\pi^2}\sum\frac{O_n}n\cos2\pi nx=1-\mathrm{Re}\,q^*$ (as $L^2$ functions), $\mathrm{Re}\,q^*=\frac12+\frac12V^2$ a.e. (Lemma 2.1(c)), so
$\frac12V^2+\tilde HV=\frac12$ a.e. **The sign is right**: with $\tilde H\sin=-\cos$ one gets $+\tilde HV$; numerically $\frac12V^2-\tilde HV$ is far from constant
(check 2 below). (If the sign were the other one, $-V$ would be the (B)-solution; the non-uniqueness would survive, but the
non-entropy discussion would change. It is not the other one.)

(d) $\frac12V^2=\frac12-\tilde HV\in L^2$ (so $V\in L^4$ follows from (c) as well as from (a)); $\int\frac12V^2\varphi_x=-\int(\tilde HV)\varphi_x
=\int V\tilde H\varphi_x=\int V\Lambda\varphi$ by $\int\varphi_x=0$, (F1) with $f=V$, $g=\varphi_x$ (both $L^2$), (F2). Fubini in $t$ gives (D) with
$u\equiv V$, $u_0=V$ (the $\varphi_t$ term integrates to $-\int V\varphi(0)$ since $\varphi$ has compact support in $[0,\infty)$). For (79) and
$U=-V$: $-\frac12U^2\varphi_x-U\Lambda\varphi=-(\frac12V^2\varphi_x-V\Lambda\varphi)$. KNS's conditions for $U$ constant in time: $U\in L^2(L^2)\cap C_w(L^2)$,
$dU/dt=0\in L^1(H^{-1})$, identity $0=-\frac12(U^2,\varphi_x)-(U,\Lambda\varphi)$ for every smooth $\varphi$, initial condition trivial. Correct.

(e) The violation of $V(x+h)-V(x)\le h/t$ is trivial and correct. Fix F-2: the clause "which every entropy solution of (B)
satisfies" is not established in the text for $\lambda=1$ on $\mathbb T$ (Alibaud–Andreianov Prop. 3.1 is for $\lambda<1$ on $\mathbb R$; the companion
Lemma 4.4(ii) is for $S(t)u_0$). Replace by "which $S(t)u_0$ satisfies for every $u_0\in L^1$ (companion Lemma 4.4(ii)), and which entropy
solutions satisfy for $\lambda<1$ (Alibaud–Andreianov, Prop. 3.1)". Note also that $V$ violates the bound for every $t$ because
$V(h/2)-V(-h/2)=2V(h/2)\to\infty$; no rate is involved. Cosmetic.

### Numerical evidence (mine; `code_auditA/check_identity.py`, mpmath 30 digits; output in the script run, reproduced here)
Independent of the constructor's scripts: physical-space principal-value quadrature, no use of the claimed Fourier series of $V$.
1. Kernel convention: $\mathrm{p.v.}\int_0^1\cos(2\pi y)\cot\pi(x-y)\,dy=\sin2\pi x$ to 20 digits at $x=0.1,0.37$.
2. $\frac12V^2+\tilde HV=0.5$ (all 22 printed digits) at $x=10^{-3},10^{-2},0.1,0.3,0.5,0.77,0.999$, whereas $\frac12V^2-\tilde HV$ takes the values
   $16.39,\,6.49,\,0.876,\,-0.316,\,-0.5,\,-0.116,\,16.39$ at the same points.
3. Weak form with the non-trigonometric test functions $\varphi=e^{\cos2\pi(x-a)}$, $a=0.13,0.4,0.71$ ($\Lambda\varphi$ from the exact Bessel
   series): $\int\frac12V^2\varphi'-\int V\Lambda\varphi=-3.9\cdot10^{-31},\,0,\,0$ (the two integrals are $3.123\ldots$, $0.966\ldots$, $-2.238\ldots$).
