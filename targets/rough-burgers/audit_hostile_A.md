STATUS: COMPLETE (2026-12-07, started 14:15 UTC, finished 14:45 UTC). Sections A–K final. Code: `code_auditA/` (4 scripts, 20 KB).

# Hostile audit A (with literature check) — target rough-burgers (P046-Q3, problem N170)

## Verdicts in brief (details in §§A–K)
| Item of `constructor_A.md` | Verdict |
|---|---|
| §1 conventions, facts (S1)–(S5) | correct; fix F-1 (one-line justification) |
| Lemma 2.1 | VALID |
| Theorem 1 (a)–(d) | VALID |
| Theorem 1 (e) | VALID WITH FIXES (F-2) |
| Remark 2.2, Remark 3.2 | correct (heuristic / commentary); wording fixes C-2, C-3 |
| Lemma 3.1 | VALID |
| Theorem 2 | VALID (cosmetic addition C-1) |
| Lemma 4.1 | VALID |
| Proposition 3 | VALID |
| Novelty claims (§0, §9) | must be corrected (L-1): $V$ and $\frac12V^2+\tilde HV=\frac12$ are known formally in flame-front theory |

No fatal error. **Overall: the negative answer to Question Q of `NOTE.md` is VALID** (it rests on Theorem 1(a),(d), Lemma 3.1 and
Theorem 2, none of which needs F-1 or F-2). Literature: **partly known** — the profile, the identity and the Möbius subfamily appear
formally in the Michelson–Sivashinsky flame literature (Thual–Frisch–Hénon 1985; Joulin–Denet 2008), and the conformal map is
classical (Ma–Minda 1992; Rønning 1993). The non-uniqueness theorem, the rigorous distributional treatment, and the inner-function
classification with the rigidity of bounded solutions appear new as far as we can tell (§J).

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

## E. Lemma 3.1 — VALID

- Integration by parts on $\mathbb T\times[\varepsilon,\infty)$. This is legitimate: by (S3), $u$ is a smooth solution on $\mathbb T\times[\varepsilon,T_1]$ in the sense of
  companion Def. 2.4 ($\partial_x^mu,\partial_x^m\partial_tu$ continuous), and $\varphi=0$ for $t\ge T_1$. Signs recomputed:
  $\int_\varepsilon\!\int u_t\varphi=-\int u(\varepsilon)\varphi(\varepsilon)-\int_\varepsilon\!\int u\varphi_t$, $\int uu_x\varphi=-\int\frac12u^2\varphi_x$, $\int(\Lambda u)\varphi=\int u\Lambda\varphi$ (Parseval). The displayed
  identity follows. Correct.
- Limit $\varepsilon\to0$. $u(\varepsilon)\to u_0$ in $L^1$ (by (S1), $S(\cdot)u_0\in C([0,\infty);L^1)$), and $\varphi(\varepsilon)\to\varphi(0)$ uniformly. The strip $[0,\varepsilon]$
  contributes at most $C_\varphi\varepsilon(\|u_0\|_1+\|u_0\|_2^2)$, by (S5) with $q=1$ and by (S2). Dominated convergence handles $(\varepsilon,T_1)$, and $u\in L^2_{loc}$ by (S2).
  Correct.
- Continuity. At $t_0>0$: uniform continuity on $\mathbb T\times[t_0/2,2t_0]$ (S3). At $0$: $\|f\|_r\le\|f\|_1^\gamma\|f\|_{r'}^{1-\gamma}$ with (S5). Correct. (For $u_0\in L^2$ the
  hypothesis "$u_0\in L^p$ for some $p\in(1,\infty)$" is automatic; harmless.)
- Supplement ($1<p<2$; used only in §6, outside my scope, but checked). $\|S(t)u_0\|_2^2\le\|S(t)u_0\|_\infty^{2-p}\|S(t)u_0\|_p^p\le Ct^{-(2-p)/p}$ is
  integrable since $p>1$. It uses KNS (96) through (S4) for mean-zero data and the Galilean formula (companion Prop. 4.2(e)) otherwise. Correct.
- Robustness (not needed). The lemma can also be obtained by passing to the limit in (D) for the smooth approximants $U_{\psi_N}$
  ($\psi_N$ Fejér means of $u_0$). We have $U_{\psi_N}\to S(\cdot)u_0$ in $C([0,T];L^1)$ (S1). For $u_0\in L^q$ with $q>2$ the approximants are bounded in
  $L^q$ uniformly in $t$ (S5), so $U_{\psi_N}^2\to u^2$ in $L^1_{loc}$.

## F. Theorem 2 — VALID (cosmetic addition C-1)

(a) Gluing, recomputed.
- On $[0,t_0]$: Fubini, $\int_0^{t_0}\varphi_t\,dt=\varphi(t_0)-\varphi(0)$, and Theorem 1(d) applied to $\varphi(\cdot,t)$ for each $t$.
- On $[t_0,\infty)$: $\tilde\varphi(x,s)=\varphi(x,s+t_0)$ is smooth up to $s=0$ (because $t_0>0$ is interior) and compactly supported, so Lemma 3.1 applies
  to $S(\cdot)V$, and the substitution $t=s+t_0$ gives $\int_{t_0}^\infty\!\int(\dots)=-\int V\varphi(t_0)$.
- The two terms $\pm\int V\varphi(t_0)$ cancel, which yields (D) with datum $V$. Also $u^{t_0}\in L^2_{loc}$.

Correct. Continuity into $L^p$, $p<\infty$: $u^{t_0}$ is constant on $[0,t_0]$ and equals $S(\cdot-t_0)V$ on $[t_0,\infty)$, which is continuous by Lemma 3.1 since
$V\in\bigcap_qL^q$, with matching value $V$ at $t_0$. Continuity into $H^s$, $0<s<\frac12$: $V\in H^s$ by Theorem 1(b). Companion Theorem A ("for every real
$u_0\in H^r$, $0<r<\frac12$, $S(\cdot)u_0\in C([0,\infty);H^r)$"; abstract and Theorem 7.2 of `paper/burgers-continuity/main.tex`) has a hypothesis that $V$
meets, since $V$ is real. Correct.

(b) Distinctness. For $t\in(t_0,t_1]$, $u^{t_1}(t)=V\notin L^\infty$, while $u^{t_0}(t)=S(t-t_0)V$. The crux of the whole counterexample is that
**$S(\tau)V$ is bounded for every $\tau>0$**. It holds for three independent reasons:
1. (S3): $S(\tau)V\in H^1(\mathbb T)\subset C(\mathbb T)$ (companion Prop. 4.2(f)).
2. KNS Theorem 5.3, (96): $\tau^{1/p}\|u(\tau)\|_\infty\le C(\|u_0\|_p)$ for $0<\tau\le1$, applied to the KNS solution $-S(\tau)V$ of (79) with datum $-V$ (S4). For
   $\tau>1$ use the $L^\infty$ contraction for smooth solutions, restarting at $\tau=1$.
3. The Oleinik bound alone (my own check; it uses neither KNS Theorem 3.1 nor (S3)). Companion Lemma 4.4(ii) gives, for every $u_0\in L^1(\mathbb T)$
   and $\tau>0$, $u(x+h)-u(x)\le h/\tau$ for a.e. $x$ and every $h>0$, where $u=S(\tau)u_0$. Moreover $S(\tau)$ preserves the mean $m$ (smooth
   solutions do, and $L^1$-limits inherit it). Then $g(x)=u(x)-x/\tau$ is a.e. non-increasing, so $u$ has a version with $u(y)-u(x)\le(y-x)/\tau$ for
   all $x<y$. Averaging this over $y\in[x_0-1,x_0]$ and over $y\in[x_0,x_0+1]$ gives $|u(x_0)-m|\le\frac1{2\tau}$. Hence
   $$\|S(\tau)u_0-m\|_\infty\le\frac1{2\tau}\quad(u_0\in L^1(\mathbb T)),\qquad\text{in particular}\quad \|S(\tau)V\|_\infty\le\frac1{2\tau}.$$

So $u^{t_0}(t)\ne u^{t_1}(t)$ in $L^p$ on the stated interval. Correct.

(c) Identification and KNS's notion of weak solution.
- $S(\cdot)V=-(\text{KNS solution of (79) with datum }-V)$ by (S4), since $V$ is odd and hence of mean zero. Uniqueness in $\mathcal S$ is K3.
- For $-u^{t_0}$ in KNS's sense:
  - $C_w([0,T],L^2)$ holds (even $C([0,T],L^2)$), and so does $L^2(L^2)$.
  - $du/dt\in L^1(H^{-1})$: on $(t_0,T]$, $\|(\frac12u^2)_x\|_{H^{-1}}\le C\|u\|_4^2\le C\|V\|_4^2$ by (S5) with $q=4$, and $\|\Lambda u\|_{H^{-1}}\le C\|u\|_2$.
  - The identity for a.e. $t$ follows by testing the space-time identity with $\varphi(x)\psi(t)$.
- One step is left implicit. The $H^{-1}$-valued map $u^{t_0}$ must be absolutely continuous across $t_0$, i.e. $du/dt$ has no Dirac mass at $t_0$. This
  follows from $u^{t_0}\in C([0,T];L^2)\subset C([0,T];H^{-1})$ and $u(t)-u(s)=\int_s^tu'$ for $t_0<s<t$, letting $s\downarrow t_0$. **C-1 (cosmetic):** add this
  sentence.

Hostile attempts that failed:
- Could $V$ itself be the KNS solution? No: $S(\tau)V$ is bounded.
- Is $V$ an admissible KNS datum? Yes: it has mean zero and lies in every $L^p$, $p<\infty$.
- Does (D) really encode the datum? Yes. In addition, both solutions attain $V$ in $C([0,T];L^p)$.
- Does $u^{t_0}$ lie in $L^2(\mathbb T\times(0,T))$ (needed for $\mathcal W_p$, $p<2$)? Yes.
- Sign of $\tilde H$: if it were opposite, $-V$ would play the role of $V$ and the argument would be unchanged. The sign is right anyway (D(c),
  check 2).

Numerical illustration (mine; `code_auditA/evolve_check.py`, pseudo-spectral, $8192$ points, $2/3$ dealiasing, exact integrating factor for
$\Lambda$, RK4). Smooth truncations $V_K$ of the sine series of $V$ evolve under (B). The results are independent of $K$ to 3–4 digits, consistent
with convergence to $S(t)V$, and obey $\max|u|\le\frac1{2t}$ and $t\max u_x\le1$ uniformly in $K$:

| $K$ ($\max\lvert V_K\rvert$) | $t$ | $\max\lvert u(t)\rvert$ | $\frac1{2t}$ | $t\max u_x$ | $\lVert u(t)-V_K\rVert_2$ | $\lVert u(t)\rVert_2$ |
|---|---|---|---|---|---|---|
| 256 (4.59) | 0.02 / 0.1 / 0.5 / 1 | 1.329 / 0.569 / 0.042 / 0.0018 | 25 / 5 / 1 / 0.5 | 0.675 / 0.502 / 0.124 / 0.011 | 0.552 / 0.790 / 0.972 / 0.987 | 0.700 / 0.373 / 0.030 / 0.0013 |
| 2700 (5.77) | 0.02 / 0.1 / 0.5 / 1 | 1.331 / 0.569 / 0.042 / 0.0018 | 25 / 5 / 1 / 0.5 | 0.679 / 0.502 / 0.124 / 0.011 | 0.569 / 0.802 / 0.982 / 0.998 | 0.701 / 0.374 / 0.030 / 0.0013 |

The KNS solution decays, while $V$ is stationary with $\|V\|_2=1$ exactly: by Proposition 3(ii), $\frac12\int V^2=C=\frac12$, and $\|V_K\|_2=0.998$ for $K=2700$.

## G. Remarks 2.2 and 3.2 — correct; wording fixes C-2, C-3

**Remark 2.2.**
- I verified $H(\mathrm{sgn}\,x\log|x|)=\frac1\pi\log^2|x|+c$ with $F(z)=(\log z-\frac{i\pi}2)^2$, which is holomorphic in the upper half-plane. Its boundary
  values are $\mathrm{Re}=\log^2|x|-\frac{\pi^2}4$ and $\mathrm{Im}=-\pi\,\mathrm{sgn}(x)\log|x|$, and $\mathrm{Re}\,F=-H(\mathrm{Im}\,F)+$const.
- $\frac12u^2+Hu$ is constant for $u=A\,\mathrm{sgn}\,x\log\frac1{|x|}$ iff $A\in\{0,\frac2\pi\}$, matching $V(x)=\frac2\pi\mathrm{sgn}(x)\log\frac1{|x|}+O(1)$ near $0$.
- $\Lambda(J1_{x>0})=\frac J\pi\,\mathrm{p.v.}\frac1x$.

The remark is heuristic and is labelled as such. Fine.

**Remark 3.2.**
- (i) Correct for $u^\infty$, which is singular at all times. The family $\{u^{t_0}:0<t_0<T\}$ is excluded by $u\in L^\infty_{loc}((0,T];L^\infty)$, as stated, but
  not by "boundedness for some $t>0$". **C-2:** say "$u^\infty$ is excluded by …; the whole family by $u\in L^\infty_{loc}((0,T];L^\infty)$".
  Also $S(\cdot)V\in\mathcal E$: $\int_\varepsilon^T\|\Lambda^{1/2}u\|_2^2\le\frac12\|u(\varepsilon)\|_2^2\le\frac12\|V\|_2^2$ by the energy identity for smooth solutions, then let $\varepsilon\to0$.
  And $u^{t_0}\notin L^2(0,T;H^{1/2})$ because $V\notin H^{1/2}$. Correct.
- (ii) $V\notin$ BMO: $V$ is odd, so $V_{(-r,r)}=0$ and the mean oscillation is $\frac1{2r}\int_{-r}^r|V|\sim\frac2\pi\log\frac1r$. Correct.
  The last sentence compares with K2, whose data class is $H^s$, $s>\frac12$. $V$ is not in that class, so Theorem 2 says nothing about dropping
  K2's condition for such data. What Theorem 2 does show: for a datum in $\bigcap_{s<1/2}H^s$, uniqueness fails in
  $C([0,T];L^2)\cap L^\infty([0,T];H^\delta)$ for every $\delta<\frac12$. Indeed both $u^{t_0}$ and $S(\cdot)V$ lie there (Theorem 1(b), companion Theorem A),
  while $u^{t_0}\notin L^{3/(2\delta)}H^\delta$ for $\delta\ge\frac12$. So K2's threshold $\delta>\frac12$ cannot be lowered once data below $H^{1/2}$ are allowed.
  **C-3:** rephrase the sentence accordingly.
- (iii) Galilean boost: $w=u(x-ct,t)+c$ gives $w_t+ww_x+\Lambda w=u_t-cu_x+(u+c)u_x+\Lambda u=0$. $V(nx)$ is stationary because $\tilde H$ commutes
  with $x\mapsto nx$. Correct.
- (iv) Correct.

## H. Lemma 4.1 and Proposition 3 — VALID

**Lemma 4.1.**
- $L=2\,\mathrm{artanh}$ maps $D$ onto the strip $\{|\mathrm{Im}\,\zeta|<\frac\pi2\}$ and is odd, so $\psi$ is well defined.
- Injectivity recomputed.
- The identity $X'-Y'^2/\pi^2+\pi^2/4=(1-4\tau^2/\pi^2)(\sigma^2+\pi^2/4)$ recomputed, hence $\psi(D)=P$. The affine map $P\to\Omega$ recomputed.
- Boundary: bijection from Lemma 2.1(b) and the strict monotonicity of $V$; $|q|\to\infty$ at $z=1$ via the real part of $\mathrm{artanh}$; a continuous
  bijection from a compact space to a Hausdorff space is a homeomorphism.

Correct. It is the classical Ma–Minda/Rønning map (§J), as the constructor says.

**Proposition 3.**
- (i)⇔(ii): (F1)–(F2); a distribution on $\mathbb T$ with zero derivative is constant; $C=\frac12\int u^2$; $u\in L^4$. Correct.
- (ii)⇒(iii):
  - The negative coefficients of $G^*$ vanish: $\widehat{-\tilde Hu}(k)=i\,\mathrm{sgn}(k)\hat u(k)=-i\hat u(k)$ for $k<0$, which cancels $i\hat u(k)$.
  - $G^*\in\partial\Omega$ a.e.
  - Jensen's inequality for the Poisson kernel gives $G(D)\subset\overline\Omega$. By the open mapping theorem $G(D)\subset\Omega$, since $\Omega$ is convex and
    open, so $\mathrm{int}\,\overline\Omega=\Omega$.
  - Fatou's theorem and the continuity of $q^{-1}$ on $\overline\Omega\cup\{\infty\}$ give $|I^*|=1$ a.e.

  Correct.
- (iii)⇒(ii):
  - (1) Level sets of $I^*$ are null: $\log|I^*-e^{i\alpha}|\in L^1$ for the nonzero $H^\infty$ function $I-e^{i\alpha}$.
  - (2) Littlewood subordination plus invariance of $H^2$ under disc automorphisms.
  - (3) Continuity of $q$ on $\overline D\setminus\{1\}$, so any approach of $I(z)$ to $I^*(x)$ suffices; nontangential approach is not needed.
  - (4) $A=-\tilde HB+\hat A(0)$ recomputed from the reality of $A$ and $B$; $C=\mathrm{Re}\,q(I(0))-\frac12$.

  Correct.
- Bounded ⇒ constant: harmonic measure with $h=P[1_J]$. The endpoints of $J$ and the point $1$ are taken on null sets by (1), and bounded
  harmonic functions are Poisson integrals of their boundary values. Correct.

Cross-check. The Möbius members $I(z)=\frac{z-a}{1-az}$ agree to $10^{-24}$ with Joulin–Denet's family (35) for $a=\frac{1-A}{1+A}$
(`code_auditA/jd_family.py`, $A=0.3,0.7,0.95$). Their constants $\mathrm{Re}\,q(-a)-\frac12=0.17516\ldots,0.37180\ldots,0.47956\ldots$ equal Joulin–Denet's flame
speed (40), $2N\nu(1-N\nu)=\frac12\langle\phi_x^2\rangle$, under the same parametrization.

## I. Duty 2 — does Theorem 2 answer the question?

1. **As fixed in `NOTE.md`.** Question Q asks whether $S(t)u_0$ is the only element of $\mathcal W_p(T)$ with datum $u_0$, for every $u_0\in L^p$; the
   residual of the openness block P046-Q3 asks for "unconditional uniqueness among distributional solutions in $C([0,T];L^p)$ at $\lambda=1$".
   Theorem 2 answers both negatively, for every $p\in(1,\infty)$ and every $T>0$, with one datum $V$ that works simultaneously for all $p<\infty$. It
   also gives a counterexample for KNS's own notion of weak solution (TeX l. 214–229), in $C([0,T];L^2)\cap C([0,T];H^s)$ for every $s<\frac12$.
2. **As posed by KNS.**
   - KNS's wording: "These solutions become smooth immediately for $t>0$ … The uniqueness for such solutions is not known" (l. 305–310), and
     "the uniqueness of the solution from Theorem 5.3" (Remark 2, l. 2065–2069).
   - Literal reading: uniqueness among solutions with the properties of Theorem 5.3 (smooth for $t>0$, $L^p$-continuous at $0$). Under this reading
     the answer is **positive** and already settled by K3 (companion Remark 4.3; Kato inequality and $L^1$-contraction; known in substance).
     Theorem 2 does not contradict it, since $u^{t_0}$ is not smooth on $(0,t_0]$.
   - Reading as "uniqueness of weak solutions with $L^p$ data": this is KNS's own weak notion, and the setting of their Gronwall remark. Under this
     reading Theorem 2 gives a **negative** answer.
   - So, together with K3: there is uniqueness among solutions that are smooth on compact subsets of $\mathbb T\times(0,T]$, and non-uniqueness
     among distributional or KNS-weak solutions in $C([0,T];L^p)$. Between the two, uniqueness among distributional solutions that are merely
     *bounded* for $t>0$ (Q-b) is not settled by either. Theorem 2 settles negatively exactly the residual that `NOTE.md` and the openness block
     record.
3. **Sharpness.** The counterexample lies outside $\mathcal W^b_p$ (it is unbounded on $(0,t_0]$), outside $\mathcal E$ ($V\notin H^{1/2}$), outside $\mathcal W^\infty$, and outside K2's
   class $L^{3/(2\delta)}H^\delta$ for $\delta\ge\frac12$. It lies inside $C([0,T];L^2)\cap L^\infty H^\delta$ for every $\delta<\frac12$.
4. **What remains open** (untouched by Theorem 2):
   - Q-b: uniqueness in $\mathcal W^b_p$ (distributional, $C([0,T];L^p)$, bounded for $t>0$).
   - Q-E: uniqueness in the energy class.
   - Q-∞: uniqueness among bounded distributional solutions of large oscillation (the constructor's Lemma M; outside my scope).
   - Non-uniqueness in $\mathcal W_p$ for *nice* data ($L^\infty$, $H^{1/2}$, smooth). Theorem 2 produces it only for $V$ and its images under the
     inner-function family, Galilean boosts and dilations, all of which are unbounded. Whether a bounded or smooth datum admits a second $\mathcal W_p$
     solution (one that becomes unbounded at positive times) is open, as is whether the set of such data is large (e.g. dense) in $L^p$.
   - Uniqueness for rough data in K2's class $C([0,T];L^2)\cap L^{3/(2\delta)}H^\delta$, $\delta\in(\frac12,1]$ (not addressed).

## J. Literature (Duty 3)

### J.1 Search log
**OpenAlex citing-works scans.** Titles and abstracts were filtered by keywords and every hit was read by title/abstract.
- Works citing KNS (W2963887237): 197 works.
  - Filter "uniq|stationary|steady|singular solution|weak solution|rough|L^p|entropy|Oleinik|non-uniq": 73 hits, all listed and read.
  - Narrower filter: 27 hits.
  - Relevant works found:
    - Alibaud–Andreianov 2010 ($\lambda<1$).
    - Alibaud–Imbert–Karch, SIAM J. Math. Anal. 42 (2010): self-similar profiles for $\alpha\le1$, bounded.
    - "Long-time behavior of scalar conservation laws with critical dissipation", Ann. IHP C (2022): self-similar asymptotics for shock-like data, bounded.
    - arXiv:2107.11761 (Xu–Zhang–Li): uniqueness of forced steady states on $\mathbb R$ with finite $H^{\alpha/2}$ energy. Consistent, because $V\notin H^{1/2}$.
    - Dong–Du–Li, IUMJ 58 (2009); Miao–Wu, JDE 247 (2009); Iwabuchi, Ann. IHP C (2015): well-posedness in critical spaces. $V$ is in none of them.
    - Burczak–Granero-Belinchón, Nonlinearity 2016: smooth solutions only.
  - None contains an unbounded stationary solution of (B), or non-uniqueness at $\lambda=1$.
- Works citing Alibaud–Andreianov (W2018865378): 45 works, all titles read. They concern entropy, kinetic and renormalized theories, bounded
  travelling waves, and nonlocal porous-medium equations. Nothing at $\lambda=1$.
- Works citing Thual–Frisch–Hénon 1985 (W4240572325): 167 works; the keyword filter gave 42 hits, all combustion or physics (pole solutions,
  Vaynblat–Matalon stability 2000, forced flames, Hele-Shaw flames). There is no rigorous treatment of the singular inviscid profile, and no link to
  fractal Burgers.
- Works citing Joulin–Denet 2008 (W1993755896): 9 works, all combustion.

**arXiv API.** 12 queries (number of results in parentheses):
- all:"critical Burgers" AND all:uniqueness (1, irrelevant);
- all:"fractal Burgers" AND all:stationary (0);
- all:"fractional Burgers" AND all:"non-uniqueness" (0);
- all:"fractal Burgers" AND all:"weak solutions" (3: 2107.11761, 0907.3695, 1106.3601);
- all:"dissipative Burgers" AND all:"Hilbert transform" AND all:stationary (0);
- all:"Michelson-Sivashinsky" AND all:inviscid (0);
- all:"Sivashinsky" AND all:"pole decomposition" AND all:steady (5: 0806.4338 Joulin–Denet, 1410.6037, 0910.2011, 1204.6565, 1109.2714);
- all:"critical dissipation" AND all:Burgers AND all:singular (0);
- all:"half-Laplacian" AND all:Burgers AND all:"weak solution" (0);
- abs:Kiselev AND abs:Nazarov AND abs:Shterenberg (4, including 2001.03842 on a modified Michelson–Sivashinsky equation: regularity only);
- all:"Burgers-Hilbert" AND all:explicit (2, shock formation);
- all:"nonlinear Riemann-Hilbert" AND all:parabola (0).

**Web (Scholar-like) searches.**
1. "critical fractional Burgers … non-uniqueness … unbounded stationary solution": KNS, Dong–Du–Li, AA, 2107.11761, Alibaud–Imbert–Karch.
2. "Burgers Hilbert transform stationary solution log cot / logarithmic singularity …": the Burgers–Hilbert literature. Bressan–Nguyen
   (weak solutions); Bressan–Zhang (piecewise continuous solutions, whose Hilbert transform has a log singularity); Krupa–Vasseur
   (uniqueness); a shock-formation paper, arXiv:2006.05568. None concerns stationary solutions of (B).
3. "parabolic region conformal map $1+\frac2{\pi^2}(\log\frac{1+\sqrt z}{1-\sqrt z})^2$ …": Ma–Minda, Ann. Polon. Math. 57 (1992) 165–175, Example 1, with
   exactly $q(z)=1+\frac8{\pi^2}\sum_n\frac1n\big(\sum_{k<n}\frac1{2k+1}\big)z^n$ mapping $D$ onto $\{v^2<2u-1\}$ (citing Kober's dictionary of conformal
   representations); Rønning, Proc. AMS 118 (1993) 189–196; survey arXiv:1106.4377.
4. "non-uniqueness critical dissipative Burgers $L^p$ data 2024–2026": nothing new (AA, Miao–Wu, a 2025 Colloq. Math. paper on $\alpha<1$).
5. "KNS rough initial data uniqueness open problem … solved": nothing resolving it.
6. "Michelson–Sivashinsky inviscid limit … logarithmic singularity closed form …": Joulin–Denet 2008; Joulin–Denet, Phys. Rev. E 89 (2014) 063001
   (forced flames); Vaynblat–Matalon; TFH.

**Earlier in the audit.** TFH 1985 (HAL scan; formulas read from rendered pages), McConnaughey–Ludford–Sivashinsky 1983 (abstract), Sivashinsky,
Ann. Rev. Fluid Mech. 15 (1983), Joulin–Denet 2012, and the full texts of Alibaud–Andreianov, Iwabuchi and Miao–Wu.

**Requested authors.** All their works citing KNS are inside the 197-work scan. In addition I made targeted reads:
- Miao–Wu (full text): uniqueness only in $\tilde L^\infty_T\dot B^{1/p}_{p,1}\cap L^1_T\dot B^{1+1/p}_{p,1}$.
- Chan–Czubak, arXiv:0810.3055 (full text grepped): existence of weak solutions smooth for $t>0$ for $L^2$ data; no uniqueness theorem.
- Dong–Du–Li: abstract only; well-posedness in $H^{1/2}$; no arXiv version found.
- Kiselev's survey, MMNP 5 (2010): unique global solution for $H^{1/2}$ data.
- Alibaud–Andreianov (full text): their Definition 2.4 requires $u\in L^\infty$. So the sentence in their introduction ("generalized to the critical case
  $\lambda=1$ … for a large class of initial data") concerns bounded weak solutions. It is not contradicted by Theorem 2, and it is not proved by
  KNS, Chan–Czubak or Miao–Wu (the latter two checked; Dong–Du–Li from the abstract). This answers the "Literature point" of `NOTE.md` §7 as far
  as these sources go.

Burgers–Hilbert ($u_t+uu_x=Hu$, an order-0 operator) and Benjamin–Ono (an order-2 operator) have different stationary structures. I found nothing
transferable.

### J.2 Findings
The stationary equation of (B), $(\frac12u^2)_x+\Lambda u=0$, becomes the steady inviscid Michelson–Sivashinsky (MS) equation for the flame slope
after $u\mapsto-u$ (MS at $\nu=0$, i.e. $\varphi_t+\frac12\varphi_x^2=I(\varphi)$ with $I=\Lambda$; it is anti-dissipative as an evolution). With $x_{\rm MS}=2\pi x$:
- **Thual, Frisch, Hénon**, J. Physique 46 (1985) 1485–1494, eq. (4.22). The pole density is $\frac1{\pi^2\nu}\ln\coth\frac{|y|}4$ (an exact solution of their
  singular integral equation for the monocoalesced front of maximal amplitude), and the slope is
  $u(x)=-\frac1{\pi^2}\int_{\mathbb R}\cot\frac{x-iy}2\ln\coth\frac{|y|}4\,dy$. I proved this integral is exactly $-\frac2\pi\log\cot\frac x4=-V(\frac x{2\pi})$, using
  $\int_0^\infty\ln\coth\frac y4\,e^{-ny}dy=\frac{2O_n}n$, and checked it to 18 digits (`code_auditA/tfh_compare.py`). TFH give no closed form. Their stated
  asymptotic constant $\frac1{2\pi}$ in (4.23) is a slip for $\frac2\pi$.
- **Joulin, Denet**, Phys. Rev. E 78 (2008) 016315, arXiv:0806.4338.
  - §IV, after eq. (35): "the TFH solution, eq. (32), has $\pi\phi_x=-2\,\mathrm{sign}(x)\log|\cot x/4|$". This is **the closed form of $-V$**.
  - §V: a formal principal-value verification that these slopes satisfy the steady inviscid equation "for $x\neq0$ at least", with flame speed
    $\frac12\langle\phi_x^2\rangle=2N\nu(1-N\nu)$ (eq. (40)), which equals $\frac12$ for the TFH solution. This is exactly $\frac12V^2+\tilde HV=\frac12$.
  - Their one-parameter continuum (35) is exactly the Möbius subfamily of Proposition 3 (§H). §VII adds two-parameter "bicoalesced" profiles; I
    did not check whether they are degree-2 Blaschke members.
  - In §VIII they note that the complex velocity is "sectionally analytic" and that the problem is invariant under conformal changes of
    variables (the tanh composition law).
- **McConnaughey, Ludford, Sivashinsky**, Combust. Sci. Technol. 33 (1983) 113–121 (abstract only): steady inviscid fronts "whose slope has a
  logarithmic singularity at each wrinkle".

None of these works gives:
- the dissipative critical Burgers interpretation;
- a weak or distributional formulation;
- a rigorous proof;
- the parabola formulation as such, or the inner-function classification and rigidity;
- any statement about the Cauchy problem or non-uniqueness.

### J.3 Conclusion: partly known
- (a) Stationary solution $V$ and other unbounded stationary solutions: **known formally** in flame-front theory (TFH 1985 as an integral;
  Joulin–Denet 2008 in closed form, with a formal check of the equation and the Möbius family). They are **not found** in the PDE literature on
  fractal Burgers, nor anywhere rigorously, nor as distributional or weak solutions.
- (b) Non-uniqueness at $\lambda=1$: **not found anywhere**. Theorem 2 is new as far as we can tell.
- (c) $\frac12u^2+\tilde Hu=C$ and the parabola map: **partly known**. The map $q$ is classical (Ma–Minda 1992; Rønning 1993); its use for this equation
  and the inner-function classification with bounded rigidity were not found. Joulin–Denet's conformal-invariance remark and Möbius family
  anticipate only the Möbius part.

**Fix L-1 (novelty statements).** In `constructor_A.md` §0 (Theorem 1 tag) and §9, and in the `NOTE.md` ledger for C1/C3, replace "new as far as we can
tell: the stationary solution $V$ and the parabola reformulation" by the following:

> $-V(x/2\pi)$ and the identity are known at a formal level as the steady inviscid Michelson–Sivashinsky flame slope (Thual–Frisch–Hénon, J.
> Physique 46 (1985) 1485, eq. (4.22); closed form and formal check for $x\ne0$ in Joulin–Denet, Phys. Rev. E 78 (2008) 016315, §§IV–V, whose eq. (35)
> is the Möbius subfamily of Proposition 3); the map $q$ is due to Ma–Minda (1992) and Rønning (1993). New as far as we can tell: the rigorous
> proof, the interpretation as a stationary distributional (and KNS-weak) solution of the critical dissipative Burgers equation, Theorem 2, and
> the inner-function classification with the rigidity of bounded solutions.

## K. Fixes and overall verdict

Fixes (all minor and fully specified; none is used by the proof of Theorem 2):
- **F-1** (§1, (S1)). Justify "constants are fixed points": a constant $c\in H^1$ is a smooth solution, so $U_c=c$ by the uniqueness in companion Lemma
  4.1, and $S(t)c=U_c(t)$ by Prop. 4.2(a).
- **F-2** (Theorem 1(e)). Replace "which every entropy solution of (B) satisfies" by "which $S(t)u_0$ satisfies for every $u_0\in L^1$ (companion Lemma
  4.4(ii)), and which entropy solutions satisfy for $\lambda<1$ (Alibaud–Andreianov, Prop. 3.1)".
- **C-1** (Theorem 2(c)). Add: "$u^{t_0}\in C([0,T];L^2)$, so $du/dt$ has no singular part at $t_0$."
- **C-2** (Remark 3.2(i)). "$u^\infty$ is excluded by boundedness at some $t>0$; the whole family by $u\in L^\infty_{loc}((0,T];L^\infty)$."
- **C-3** (Remark 3.2(ii)). Replace the last sentence by the $\delta<\frac12$ statement of §G.
- **L-1** (§0, §9, `NOTE.md`). Correct the novelty statements as in §J.3.

**Verdicts:**
- Lemma 2.1: VALID.
- Theorem 1: (a)–(d) VALID; (e) VALID WITH FIXES (F-2).
- Lemma 3.1: VALID.
- Theorem 2: VALID (C-1 cosmetic).
- Lemma 4.1: VALID.
- Proposition 3: VALID.
- `constructor_A.md` §§1–4 as a whole: VALID WITH FIXES (F-1, F-2, C-1–C-3, L-1).

**Overall verdict on the negative answer to Q: VALID.** No fatal error was found. The crux, that $S(t)V$ is bounded for $t>0$ while $V$ is not, holds
for three independent reasons, including the Oleinik bound $\|S(t)V\|_\infty\le\frac1{2t}$. Uniqueness among distributional solutions that are
bounded for $t>0$ (Q-b), in the energy class (Q-E), and among bounded solutions of large oscillation (Q-∞) remains open (§I.4). Uniqueness
among solutions that are smooth for $t>0$ is already known (K3).
