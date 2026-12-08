# Blind reconstruction (level 1) — target semi-one-sided (P005-Q5, problem N134)

Author: Curated by Paata Ivanisvili.

STATUS (2026-12-08 06:55 UTC): COMPLETE, level 1 (statements only). Verdicts: P1 VALID, P2 VALID, P3 VALID, P4 VALID,
P5 VALID — all reconstructed independently, with constants at least as good as stated (P2: $C>32$; P3, P4: $C>16$; P5:
$C_Q>8\log\max(C,1)/\vartheta$). New ingredient needing audit: Lemma M (§0.3 T5). Sources read: `ROLES.md`,
`blind_statements.md`, `NOTE.md` §§1–5, Nazarov's 1992 draft `paper.tex` (Ch. 2: Lemma 2.1, Proposition 2.2, Theorem 2.2,
Lemma 2.5 with its proof, corollary and final remark, proof of Theorem 2.4). NOT read: `constructor_A.md`, `code_A/`, NOTE §6,
any audit file. Hence no line-by-line comparison with the constructor's proofs is made here (forbidden); the verdicts concern
the claims P1–P5 exactly as stated in `blind_statements.md`.

## Verdict table

| Claim | Verdict | Key idea of the independent proof |
|---|---|---|
| P1 (Gaussian threshold $C>\pi$) | **VALID** | $f=e^{-\pi x^2}$: $f^*(t)=e^{-\pi t^2/4}$, so $\alpha_f(a)\le e^{-\pi a^2/2}/(\pi a)$, $\beta_f(b)\le e^{-2\pi b^2}/(4\pi b)$; on the ray $a=2b$ both are $e^{-\pi ab}\cdot O(1/b)$. |
| P2 (log-free, actual tail $\tau$) | **VALID** | $\Sigma=[-\Lambda,0)$ makes the periodized "head" a *full block* of $M\le 4a\Lambda$ positions directly below the target; Lemma A (Cauchy on $\lvert z\rvert=r$ + harmonic-measure/Jensen bound) costs only $r^{-M}$, no $n^n$. Threshold $16\log\frac1r\cdot\frac{1+r}{1-r}$: equals $48\log2$ at $r=\frac12$, tends to $32$ as $r\to1$ (and $16$ with $v$ restricted near $2$, Remark 2.3). |
| P3 (Thm 2.4 with $64+\varepsilon$) | **VALID** | Nazarov's proof, but Lemma 2.5 used in its $G$-form with $G(h)\le\sqrt2\rho^{\mu(F)}$ (not its corollary $(4en)^n\sqrt G$): threshold $2n/(ab\,\mu(F))$, i.e. $48$ with Nazarov's events ($n\le12ab$), every $C>16$ with the sharp Markov event $n\le4(1+\eta')ab$. |
| P4 (polynomially close spectra, $\log\log$) | **VALID** | New multi-scale lemma (Lemma M, §0.3 (T5)): kill the head scale by scale with Euler operators $\prod(\theta-k_j)$, carrying one outer factor $e^{\varphi}$ along; scale $i$ costs $(C/\kappa_i)^{d_i}e^{1.6\kappa_i\log(1/\rho)}$; with $\sum\kappa_i\asymp\vartheta$ the total loss is $(CS/\vartheta)^n\rho^{-\vartheta}$, $S\le1+\log_2N$ = number of dyadic scales. Here $N\le8(ab)^{K+1}$, so $S=O(\log ab)$ and the loss is $e^{n\log\log(ab)(1+o(1))}$; every $C_0>16$ works. |
| P5 ((L\*) ⇒ Q5) | **VALID** | Same periodization with (L\*) in place of Lemma 2.5: $\lvert\hat f_E(0)\rvert\le A\sqrt a\,C^{n}\delta^{\vartheta/2}$, $n\le4(1+\eta')ab$; Q5 holds with every constant $>8\log\max(C,1)/\vartheta$. (With P1 this also forces $C\ge e^{\pi\vartheta/8}$ in (L\*).) |

All five claims: independent reconstruction succeeded. The constants obtained here are **better** than the stated ones for
P2–P5 (the stated constants follow a fortiori, since the hypotheses are monotone in $C$). These sharper constants are
[proved] in this file but have **not** been audited.

---

## 0. Conventions and common tools

$\mu$ = normalized Lebesgue measure on $\mathbb T$ (identified with $[0,1)$ via $t\mapsto e^{2\pi it}$); $\lvert\cdot\rvert$ =
Lebesgue measure on $\mathbb R$. For $h\in H^2(\mathbb D)$: $c_k(h)$ its Taylor coefficients, $\|h\|_2^2=\sum\lvert c_k\rvert^2$,
$G(h)=\exp\int_{\mathbb T}\log\lvert h\rvert\,d\mu$. $P_z(\zeta)=\frac{1-\lvert z\rvert^2}{\lvert\zeta-z\rvert^2}$;
$\omega_F(z)=\int_FP_z\,d\mu$; $\theta=z\frac{d}{dz}$ (so $\theta z^k=kz^k$). "Head" = the Taylor positions below the target
position $N$ that may carry nonzero coefficients.

### 0.1 From distribution hypotheses to sets (rearrangements)

**(R1)** If a decreasing $\Phi:(0,\infty)\to[0,\infty]$ majorizes $\lvert f\rvert$ in distribution on $\mathbb R$, then
$f^*\le\Phi$ on $(0,\infty)$; hence $\alpha_f(a)=\int_a^\infty (f^*)^2\le\Phi_a^2$.
*Proof.* Let $d(y)=\lvert\{\lvert f\rvert>y\}\rvert$, $f^*(t)=\inf\{y:d(y)\le t\}$. Fix $t$ with $\Phi(t)<\infty$ and
$y>\Phi(t)$. Since $\Phi$ decreases, $\{s>0:\Phi(s)>y\}\subset(0,t)$, so $d(y)\le\lvert\{\Phi>y\}\rvert\le t$ and
$f^*(t)\le y$. Let $y\downarrow\Phi(t)$. $\square$

**(R2)** For $a>0$ there is $E\subset\mathbb R$, $\lvert E\rvert\le a$, with $\int_{\mathbb R\setminus E}\lvert f\rvert^2=\int_a^\infty(f^*)^2$.
*Proof.* Let $y_0=f^*(a)$. If $y_0=0$, take $E=\{\lvert f\rvert>0\}$ ($\lvert E\rvert=d(0)\le a$ by right-continuity of
$d$). If $y_0>0$: $d(y_0)\le a$ (right-continuity) and $\lvert\{\lvert f\rvert\ge y_0\}\rvert=\lim_{y\uparrow y_0}d(y)\ge a$
(finite, as $f\in L^2$); choose $\{\lvert f\rvert>y_0\}\subset E\subset\{\lvert f\rvert\ge y_0\}$ with $\lvert E\rvert=a$.
Then $\lvert f\rvert\chi_{\mathbb R\setminus E}$ and $f^*\chi_{(a,\infty)}$ are equimeasurable. $\square$
The same argument applied to $\lvert\hat f\rvert\chi_{\mathbb R_-}$ gives $\Sigma\subset\mathbb R_-$, $\lvert\Sigma\rvert\le b$,
with $\int_{\mathbb R_-\setminus\Sigma}\lvert\hat f\rvert^2=\beta_f(b)$ (the minimum in the definition of $\beta_f$ is attained).

**(R3)** If $\Psi$ majorizes $\lvert\hat f\rvert$ in distribution on $\mathbb R_-$ then $\beta_f(b)\le\Psi_b^2$ (by (R1) for
$\lvert\hat f\rvert\chi_{\mathbb R_-}$). If $\lvert\hat f(\xi)\rvert\le\Psi(\lvert\xi\rvert)$ for a.e. $\xi<0$ then
$\tau(b)=\int_{-\infty}^{-b}\lvert\hat f\rvert^2\le\int_b^\infty\Psi^2=\Psi_b^2$ (monotonicity of $\Psi$ is not even used).

So in every claim the data reduce to: sets $E$ ($\lvert E\rvert\le a$) and $\Sigma\subset\mathbb R_-$, and the single number
$$\delta:=\|f-f_E\|_2^2+\int_{\mathbb R_-\setminus\Sigma}\lvert\hat f\rvert^2 ,\qquad f_E:=f\chi_E,$$
with $\Sigma=[-\Lambda,0)$ in P2, $\Sigma$ arbitrary of measure $\le b$ in P3/P5, $\Sigma\subset[-b(ab)^K,0)$ in P4.

### 0.2 Random periodization (Nazarov §2.1, Lemma 2.1 and Proposition 2.2)

Normalize $\|f\|_2=1$. Let $\lvert E\rvert\le a$, $\varepsilon=\frac1{4a}$, $v$ uniform on $(1,2)$,
$g(t)=(\varepsilon v)^{-1/2}\sum_{k\in\mathbb Z}f_E\big(\frac{k+t}{\varepsilon v}\big)$ (1-periodic, in $L^1(0,1)$).
- (P0) $\hat g_m=(\varepsilon v)^{1/2}\hat f_E(m\varepsilon v)$ (substitution $s=k+t$).
- (PA) $\mu\{g\ne0\}\le\lvert\varepsilon vE\rvert\le\frac v4<\frac12$; so $F:=\{g=0\}$ has $\mu(F)\ge1-\frac v4>\frac12$.
- (PB) $\mathbb E\sum_m\lvert\hat g_m\rvert^2\le2\varepsilon\lvert\hat f_E(0)\rvert^2+2\|f_E\|^2\le2\varepsilon a+2=\frac52$
  (using $\lvert\hat f_E(0)\rvert^2\le\lvert E\rvert\|f_E\|^2$). Hence a.s. $\sum\lvert\hat g_m\rvert^2<\infty$, and then
  $g\in L^2(0,1)$ with $\|g\|_2^2=\sum\lvert\hat g_m\rvert^2$ (an $L^1$ function is determined by its Fourier coefficients);
  only such $v$ are used below.
- (PC) For $\Sigma\subset\mathbb R_-$ and $\mathfrak M_1:=\{m<0:m\varepsilon v\in\Sigma\}$: $\mathbb E\,\#\mathfrak M_1\le\lvert\Sigma\rvert/\varepsilon=4a\lvert\Sigma\rvert$.
- (PD) For measurable $S\subset\mathbb R_-$: $\mathbb E\sum_{m<0,\ m\varepsilon v\in S}\lvert\hat g_m\rvert^2\le2\int_S\lvert\hat f_E\rvert^2$.

(PC), (PD) are the one-sided forms of Prop. 2.2 (C), (D); they follow from the one-sided lattice averaging inequality
$\int_1^2\sum_{k<0}\varphi(k\varepsilon v)\,dv\le\frac1\varepsilon\int_{-\infty}^0\varphi$, proved in Lemma 2.1 (the sum
$\sum_{t/(2\varepsilon)<k<t/\varepsilon}\frac1k\le1$), together with $\varepsilon v\le2\varepsilon$.

Since $\int_{\mathbb R_-\setminus\Sigma}\lvert\hat f_E\rvert^2\le\big(\|\hat f\chi_{\mathbb R_-\setminus\Sigma}\|+\|\hat f-\hat f_E\|\big)^2\le2\delta$,
(PD) with $S=\mathbb R_-\setminus\Sigma$ gives $\mathbb E X_2\le4\delta$ for $X_2:=\sum_{m<0,\ m\varepsilon v\notin\Sigma}\lvert\hat g_m\rvert^2$.

**Lemma R (reduction to an $H^2$ coefficient problem).** Let $\eta'>0$, $K_1=5(1+\eta')/\eta'$, $K_2=16(1+\eta')/\eta'$.
There is $v\in(1,2)$ such that simultaneously: $\|g\|_2^2\le K_1$; $X_2\le K_2\delta$; $\#\mathfrak M_1\le4(1+\eta')a\lvert\Sigma\rvert$.
For such $v$ put $D=\max\{\lvert m\rvert:m\in\mathfrak M_1\}$ ($D=0$ if $\mathfrak M_1=\emptyset$),
$p=\sum_{m\in\mathfrak M_1\cup\mathbb Z_{\ge0}}\hat g_me^{2\pi imt}$ and $h(e^{2\pi it})=e^{2\pi iDt}p(t)$. Then $h\in H^2$,
$$\|h\|_2^2\le K_1,\qquad \int_F\lvert h\rvert^2d\mu\le K_2\delta,\qquad \mu(F)\ge\tfrac12,\qquad c_D(h)=(\varepsilon v)^{1/2}\hat f_E(0),$$
and $c_k(h)=0$ for $k<D$ unless $k=D+m$, $m\in\mathfrak M_1$ (at most $\#\mathfrak M_1$ head positions, all in $[0,D)$).
*Proof.* Markov: $\mathbb P(\#\mathfrak M_1>4(1+\eta')a\lvert\Sigma\rvert)\le\frac1{1+\eta'}$ (if $\lvert\Sigma\rvert=0$ then
$\#\mathfrak M_1=0$ a.s.), $\mathbb P(\|g\|^2>K_1)\le\frac5{2K_1}=\frac{\eta'}{2(1+\eta')}$,
$\mathbb P(X_2>K_2\delta)\le\frac4{K_2}=\frac{\eta'}{4(1+\eta')}$ (if $\delta=0$, $X_2=0$ a.s.); the sum is $<1$.
$\hat h_k=\hat g_{k-D}$ for $k-D\in\mathfrak M_1\cup\mathbb Z_{\ge0}$, else $0$; as $\min\mathfrak M_1=-D$, $h\in H^2$.
$\|h\|=\|p\|\le\|g\|$; on $F$, $g=0$, so $\int_F\lvert h\rvert^2=\int_F\lvert g-p\rvert^2\le\|g-p\|^2=X_2$. $\square$

(Nazarov's own events are $\#\mathfrak M_1\le12ab$, i.e. $\eta'=2$, with $\|g\|\le3$ and $X_2\le12\delta$; any $\eta'>0$ works,
only the prefactors $K_1,K_2$ change, and they never enter an exponent.)

**Shifts.** For $\eta\in\mathbb R$ apply everything to $f^{\langle\eta\rangle}(x)=f(x)e^{-2\pi i\eta x}$: $\lvert f^{\langle\eta\rangle}\rvert=\lvert f\rvert$
(same $E$, same $\|f-f_E\|$), $\widehat{f^{\langle\eta\rangle}}(\xi)=\hat f(\xi+\eta)$, and
$\widehat{(f^{\langle\eta\rangle})_E}(0)=\hat f_E(\eta)$. With $\Sigma^{\langle\eta\rangle}:=\big((\Sigma-\eta)\cup[-\eta^+,0)\big)\cap\mathbb R_-$ one
has $\lvert\Sigma^{\langle\eta\rangle}\rvert\le\lvert\Sigma\rvert+\eta^+$ and
$\int_{\mathbb R_-\setminus\Sigma^{\langle\eta\rangle}}\lvert\hat f(\xi+\eta)\rvert^2d\xi\le\int_{\mathbb R_-\setminus\Sigma}\lvert\hat f\rvert^2$.
If $\Sigma\subset[-T,0)$ then $\Sigma^{\langle\eta\rangle}\subset[-T-\eta^+,0)$; for $\Sigma=[-\Lambda,0)$ one may take
$\Sigma^{\langle\eta\rangle}=[-\Lambda-\eta^+,0)$. So the target $\hat f_E(\eta)$ costs only $b\to b+\eta^+$ (or
$\Lambda\to\Lambda+\eta^+$, $T\to T+\eta^+$) with the **same** $\delta$.

**Lemma U (conclusion).** If $\|f-f_{E_k}\|\to0$ and $\hat f_{E_k}(\eta)\to0$ for every fixed $\eta$, then $f=0$.
*Proof.* $\hat f_{E_k}\to\hat f$ in $L^2$, a subsequence converges a.e., so $\hat f=0$ a.e. $\square$

### 0.3 $H^2$ estimates used (stated exactly)

Throughout: $h\in H^2$, $\|h\|_2\le1$, $F\subset\mathbb T$, $\mu(F)\ge\nu>0$, $\int_F\lvert h\rvert^2d\mu\le\rho^2$, $0<\rho<1$,
$\lambda:=\log\frac1\rho$.

**(T1) Jensen bound.** $G(h)\le\sqrt2\,\rho^{\mu(F)}\le\sqrt2\,\rho^{\nu}$. In particular, if $c_k(h)=0$ for all $k<N$
(empty head) then $\lvert c_N(h)\rvert=\lvert(z^{-N}h)(0)\rvert\le G(h)\le\sqrt2\rho^\nu$.
*Proof.* With $\nu_0=\mu(F)$, Jensen for $\log$ on $F$ and on $\mathbb T\setminus F$:
$\log G(h)\le\frac{\nu_0}2\log\frac{\rho^2}{\nu_0}+\frac{1-\nu_0}2\log\frac1{1-\nu_0}=\nu_0\log\rho+\frac12H(\nu_0)\le\nu_0\log\rho+\frac12\log2$. $\square$
(Nazarov's final remark after Lemma 2.5 has $e^{1/2}\nu^{-\nu/2}\rho^\nu$; same exponent.)

**(T2) Lemma A (dense head; Cauchy + two constants).** For $0<r<1$, $\lvert z\rvert=r$:
$$\lvert h(z)\rvert\le\Big(\frac{2(1+r)}{1-r}\Big)^{1/2}\rho^{\nu\frac{1-r}{1+r}},\qquad\text{hence}\qquad
\lvert c_M(h)\rvert\le r^{-M}\Big(\frac{2(1+r)}{1-r}\Big)^{1/2}\rho^{\nu\frac{1-r}{1+r}}\quad(M\ge0),$$
**with no assumption at all on the coefficients below $M$.**
*Proof.* $\log\lvert h(z)\rvert\le\int P_z\log\lvert h\rvert\,d\mu$ ($h$ in the Nevanlinna class). Put $w=\omega_F(z)$,
$P_{\max}=\frac{1+r}{1-r}$, $P_{\min}=\frac{1-r}{1+r}$. Jensen with the probability measures $P_z\,d\mu/w$ on $F$ and
$P_z\,d\mu/(1-w)$ on $\mathbb T\setminus F$, and $\int_FP_z\lvert h\rvert^2\le P_{\max}\rho^2$, $\int P_z\lvert h\rvert^2\le P_{\max}$:
$\log\lvert h(z)\rvert\le\frac w2\log\frac{P_{\max}\rho^2}{w}+\frac{1-w}2\log\frac{P_{\max}}{1-w}=\frac12\log P_{\max}+w\log\rho+\frac12H(w)$.
Use $H(w)\le\log2$, $w\ge\nu P_{\min}$, $\log\rho<0$. Then Cauchy: $\lvert c_M\rvert\le r^{-M}\max_{\lvert z\rvert=r}\lvert h\rvert$. $\square$

**(T3) Nazarov's Lemma 2.5 (cited, exact).** *If $f(z)=c_0z^{m_0}+c_1z^{m_1}+\dots+c_nz^{m_n}+\dots\in H^2(\mathbb D)$,
$0\le m_0<m_1<\dots$, $\|f\|_{H^2}\le1$ and $G(f)\le G\le1$, then $\lvert c_n\rvert\le e^n(1+\log\frac1G)^nG$.*
Use: the list $m_0<m_1<\dots$ need only contain the support of $f$ (zero $c_j$ allowed; the proof — base case
$\lvert f(0)\rvert\le G(f)$ after dividing by $z^{m_0}$, induction with $\Phi_rf=(1-r^2)f'(r\,\cdot)$, which kills position $0$
and multiplies position $m$ by $m(1-r^2)r^{m-1}\ge\frac2e$ for $r^2=\frac{m-1}{m+1}$ — never divides by a $c_j$), and the bound
increases with $n$, so it bounds the coefficient with list index $\le n$. **This is where Nazarov's logarithm enters:** each
induction step multiplies the current $G$ by $2(1+\log\frac1G)$, i.e. one factor $\log\frac1G\asymp\log\frac1\delta$ per head
position, independently of where the head positions are. (Its corollary $\lvert c_n\rvert\le(4en)^n\sqrt G$ additionally
halves the Hölder exponent.)

**(T4) Lemma E (one Euler kill conjugated by an outer factor).** Let $\Phi$ be holomorphic in $\mathbb D$ with
$\sup_{\mathbb D}\lvert\operatorname{Re}\Phi-c\rvert\le\lambda/2$ for a real constant $c$. Let $P(x)=\prod_{j=1}^d(x-k_j)$ with
real $0\le k_j\le K$, let $0<s\le\frac12$, $r=1-s$, $0<\kappa\le\frac14$. For $v\in H^2$ put
$(Tv)(z):=e^{-\Phi(rz)}\,\big(P(\theta)(e^{\Phi}v)\big)(rz)$. Then
$$\|Tv\|_{L^2(\mathbb T)}\le\sqrt{1.8}\,\Big(K+\frac d{\kappa s}\Big)^d e^{1.6\kappa\lambda}\,\|v\|_{H^2}.$$
*Proof.* (i) Herglotz: $(\Phi-c)'(w)=\int\frac{2\zeta}{(\zeta-w)^2}\operatorname{Re}(\Phi-c)(\zeta)\,d\mu$, so
$\lvert\Phi'(w)\rvert\le\lambda/(1-\lvert w\rvert^2)\le\lambda/(1-\lvert w\rvert)$.
(ii) Fix $\zeta\in\mathbb T$, $z_0=r\zeta$, $t_0=\log z_0$, $W(t)=e^{\Phi(e^t)}v(e^t)$; then $\theta$ becomes $d/dt$, and for
$\delta'=\kappa s\le\frac18$ Cauchy's formula on $\lvert t-t_0\rvert=\delta'$ gives
$\lvert P(\tfrac d{dt})W(t_0)\rvert\le\sum_i\lvert p_i\rvert\,i!\,\delta'^{-i}\max_{\lvert t-t_0\rvert=\delta'}\lvert W\rvert$, where
$P=\sum_ip_ix^i$, $\lvert p_i\rvert=e_{d-i}(k_1,\dots,k_d)\le\binom di K^{d-i}$ and $i!\le d^i$; so the sum is $\le(K+d/\delta')^d$.
(iii) For $\lvert t-t_0\rvert=\delta'$, $\xi=e^t$: $\lvert\xi-z_0\rvert\le r(e^{\delta'}-1)\le1.14\kappa s$, hence every point of
the segment $[z_0,\xi]$ has modulus $\le1-s+1.14\kappa s\le1-0.715s$. By (i),
$\lvert\Phi(\xi)-\Phi(z_0)\rvert\le1.14\kappa s\cdot\lambda/(0.715s)\le1.6\kappa\lambda$, so
$\lvert e^{-\Phi(z_0)}W(t)\rvert\le e^{1.6\kappa\lambda}\lvert v(\xi)\rvert$.
(iv) $\lvert v(\xi)\rvert^2\le P[\lvert v\rvert^2](\xi)$, and Harnack in $\mathbb D$ with
$\big\lvert\frac{\xi-z_0}{1-\bar z_0\xi}\big\rvert\le\frac{1.14\kappa s}{1-\lvert z_0\rvert}=1.14\kappa\le0.285$ gives
$P[\lvert v\rvert^2](\xi)\le\frac{1.285}{0.715}P[\lvert v\rvert^2](z_0)\le1.8\,P[\lvert v\rvert^2](r\zeta)$.
(v) So $\lvert Tv(\zeta)\rvert^2\le1.8(K+\frac d{\kappa s})^{2d}e^{3.2\kappa\lambda}P[\lvert v\rvert^2](r\zeta)$; integrate in $\zeta$
and use $\int P[\lvert v\rvert^2](r\zeta)\,d\mu(\zeta)=\|v\|_2^2$. $\square$

The point of Lemma E: conjugation by the outer factor costs only $e^{1.6\kappa\lambda}$ — a loss $\rho^{-1.6\kappa}$ in the
**exponent**, not a multiplicative $\lambda$ — because only *differences* $\Phi(\xi)-\Phi(z_0)$ at hyperbolic distance
$O(\kappa)$ appear; the price is the Cauchy factor $\kappa^{-d}$.

**(T5) Lemma M (multi-scale Euler kill) — new.** Let $h,F,\nu,\rho,\lambda$ be as above and suppose $c_k(h)=0$ for every
$k<N$ except $k\in\{k_1<\dots<k_n\}\subset[0,N)$. Let $\eta,\sigma\in(0,1)$, $\vartheta\in(0,0.4]$. Then
$$\lvert c_N(h)\rvert\le\sqrt2\,\Big(\frac{44\,S}{\eta\vartheta}\Big)^n\rho^{(1-\sigma)(\nu-\rho^{2\sigma})-\vartheta},
\qquad S\le\min\Big\{n,\ 1+\frac{\log N}{\log(1/\eta)}\Big\}$$
($S$ = number of stages below = number of $\eta$-adic scales of the head relative to the target).

*Proof.* Step 0. If $n=0$ use (T1). Let $n\ge1$; replacing $h$ by $z^{-k_1}h$ (no change of $\|h\|$, of $\lvert h\rvert$ on
$\mathbb T$, of the head structure) we may assume $k_1=0$.

Step 1 (one outer factor for all stages). $F_1:=\{\zeta\in F:\lvert h(\zeta)\rvert\le\rho^{1-\sigma}\}$; Chebyshev gives
$\mu(F\setminus F_1)\le\rho^{2\sigma}$. Let $q=-(1-\sigma)\lambda\chi_{F_1}$, $\varphi$ holomorphic with $\operatorname{Re}\varphi=P[q]$,
$\operatorname{Im}\varphi(0)=0$. Then $\lvert e^{\varphi}\rvert=e^q$ a.e. on $\mathbb T$, $\operatorname{Re}\varphi\in[-(1-\sigma)\lambda,0]$,
$e^{\operatorname{Re}\varphi(0)}=\rho^{(1-\sigma)\mu(F_1)}$. Put $u=e^{-\varphi}h\in H^2$ ($e^{-\varphi}\in H^\infty$): $\lvert u\rvert\le1$
on $F_1$, $\lvert u\rvert=\lvert h\rvert$ off $F_1$, so $\|u\|_2^2\le2$; $u$ vanishes at $0$ to the same order as $h$.

Step 2 (stages). Set $w_1=h$, $v_1=u$, $\Phi_1=\varphi$, $N_1=N$, $H_1=\{k_j\}$ (the current head; $\min(H_1\cup\{N_1\})=0$).
Given $w_i=e^{\Phi_i}v_i$ with head $H_i\ne\emptyset$, $\min H_i=0$, target $N_i$: let $D_i=H_i\cap[0,(1-\eta)N_i]$ ($\ni0$),
$d_i=\#D_i\ge1$, $P_i(x)=\prod_{k\in D_i}(x-k)$, $s_i=\min(\frac12,d_i/N_i)$, $r_i=1-s_i$, $\kappa_i\in(0,\frac14]$. The
function $[P_i(\theta)w_i](r_i\,\cdot)$ has coefficients $P_i(k)r_i^kc_k(w_i)$: the positions of $D_i$ are killed, the target
is multiplied by $P_i(N_i)r_i^{N_i}\ge(\eta N_i)^{d_i}r_i^{N_i}$. Let $M_i=\min\big((H_i\setminus D_i)\cup\{N_i\}\big)>(1-\eta)N_i$ and
$$w_{i+1}:=z^{-M_i}[P_i(\theta)w_i](r_i\,\cdot),\quad N_{i+1}=N_i-M_i<\eta N_i,\quad H_{i+1}=(H_i\setminus D_i)-M_i .$$
Moreover $[P_i(\theta)w_i](r_iz)=e^{\Phi_{i+1}(z)}(T_iv_i)(z)$ with $\Phi_{i+1}(z):=\Phi_i(r_iz)$ and $T_i$ the operator of
Lemma E for $\Phi=\Phi_i$, $P=P_i$, $s=s_i$, $\kappa=\kappa_i$. As $e^{\Phi_{i+1}}$ has no zeros, $T_iv_i$ vanishes to order $M_i$;
$v_{i+1}:=z^{-M_i}T_iv_i\in H^2$, $\|v_{i+1}\|_2=\|T_iv_i\|_{L^2(\mathbb T)}$, and $w_{i+1}=e^{\Phi_{i+1}}v_{i+1}$. Stop at the first
$S$ with $H_{S+1}=\emptyset$; then $M_S=N_S$ and the target sits at position $0$ of $w_{S+1}$. Each stage removes $d_i\ge1$
head positions, so $S\le n$, $\sum_id_i=n$; and $1\le N_S<\eta^{S-1}N$ gives $S<1+\log N/\log(1/\eta)$.

Step 3 (estimates). $\operatorname{Re}\Phi_i(z)=P[q](r_1\cdots r_{i-1}z)\in[-(1-\sigma)\lambda,0]$, so Lemma E applies with
$c=-(1-\sigma)\lambda/2$, $K=(1-\eta)N_i\le N_i$. Since $d_i\le(1-\eta)N_i+1\le2N_i$, $d_i/s_i=\max(N_i,2d_i)\le4N_i$, so
$K+d_i/(\kappa_is_i)\le5N_i/\kappa_i$; and $r_i^{N_i}\ge4^{-s_iN_i}\ge4^{-d_i}$ (as $1-s\ge4^{-s}$ on $[0,\frac12]$). Hence
$$\frac{\|v_{i+1}\|}{P_i(N_i)r_i^{N_i}}\le\sqrt{1.8}\Big(\frac{20}{\eta\kappa_i}\Big)^{d_i}e^{1.6\kappa_i\lambda}\,\|v_i\| .$$
Finally $c_0(w_{S+1})=\prod_i[P_i(N_i)r_i^{N_i}]\,c_N(h)$ and, by Jensen and multiplicativity of $G$,
$\lvert w_{S+1}(0)\rvert\le G(e^{\Phi_{S+1}})G(v_{S+1})\le e^{\operatorname{Re}\varphi(0)}\|v_{S+1}\|_2$ ($\operatorname{Re}\Phi_{S+1}$ is harmonic
on a neighbourhood of $\overline{\mathbb D}$ with mean $\operatorname{Re}\varphi(0)$). So
$\lvert c_N(h)\rvert\le\rho^{(1-\sigma)\mu(F_1)}\sqrt2\prod_i\sqrt{1.8}(20/(\eta\kappa_i))^{d_i}e^{1.6\kappa_i\lambda}$.

Step 4 (parameters). $\kappa_i:=\vartheta d_i/(1.6n)\le\frac14$. Then $\sum_i1.6\kappa_i\lambda=\vartheta\lambda$,
$\prod_i(20/(\eta\kappa_i))^{d_i}=(32/(\eta\vartheta))^n\exp\big(\sum_id_i\log\frac n{d_i}\big)\le(32S/(\eta\vartheta))^n$ (entropy
$\le\log S$), and $\sqrt{1.8}\le1.35\le1.35^{d_i}$. With $\mu(F_1)\ge\nu-\rho^{2\sigma}$ this is the claim ($32\cdot1.35<44$). $\square$

*Remarks.* (a) With $S\le n$, Lemma M reproduces a Nazarov-type loss $e^{n\log n+O(n)}$ but with Hölder exponent close to
$\nu$. (b) The loss is $e^{n\log S+O(n)}$: **the logarithm is the scale count $S$**, not the head size. A head with one
position per dyadic scale ($N-k_j=2^j$, NOTE F5) has $S=n$; a head inside a polynomial window $[0,N)$, $N\le n^{O(1)}$, has
$S=O(\log n)$. (c) (L\*) would mean that $S$ can be replaced by an absolute constant.

---

## 1. P1 (Gaussian threshold) — VALID

**Claim.** If Q5 holds with constant $C$ then $C>\pi$; for $f=e^{-\pi x^2}$, $\liminf e^{\pi ab}(\alpha_f(a)+\beta_f(b))=0$.

*Proof.* $\hat f=f$. For $0<y<1$, $\lvert\{\lvert f\rvert>y\}\rvert=2\sqrt{\log(1/y)/\pi}$, so $f^*(t)=e^{-\pi t^2/4}$ and
$\alpha_f(a)=\int_a^\infty e^{-\pi t^2/2}dt\le\frac{e^{-\pi a^2/2}}{\pi a}$ (Mills: $\int_x^\infty e^{-cs^2}ds\le\frac{e^{-cx^2}}{2cx}$).
Taking $\Sigma=[-b,0)$: $\beta_f(b)\le\int_b^\infty e^{-2\pi\xi^2}d\xi\le\frac{e^{-2\pi b^2}}{4\pi b}$. On the ray $a=2b$:
$\frac{\pi a^2}2=2\pi b^2=\pi ab$, hence
$$e^{\pi ab}\big(\alpha_f(a)+\beta_f(b)\big)\le\frac1{2\pi b}+\frac1{4\pi b}=\frac3{4\pi b}\xrightarrow[b\to\infty]{}0 .$$
So for every $C\le\pi$ the hypothesis of Q5 holds for $f\ne0$; Q5 fails with such $C$. Hence any admissible $C$ is $>\pi$. $\square$

*Remarks.* (i) The Gaussian sits exactly at $\pi$: since $\min(\frac{\pi a^2}2,2\pi b^2)\le\pi ab$ and Mills' lower bound
$\int_x^\infty e^{-cs^2}\ge\frac{x}{2cx^2+1}e^{-cx^2}$, $\alpha_f(a)+\beta_f(b)\ge e^{-\pi ab}/\mathrm{poly}(a,b)$, so
$e^{Cab}(\alpha_f+\beta_f)\to\infty$ for $C>\pi$. Rescaled Gaussians $e^{-\pi Ax^2}$ give the same threshold ($a=2b/A$).
(ii) Here $\tau(b)=\beta_f(b)$ and $\Phi=f^*$, so the same example shows that the constants in P2 (both forms) must also be
$>\pi$. (iii) Combined with P5 (§5): if (L\*) holds with $(C,\vartheta)$ then $8\log\max(C,1)/\vartheta\ge\pi$, i.e.
$C\ge e^{\pi\vartheta/8}$.

Numerical check (`code_blind/check_gaussian.py`, exact `erfc`): $b\cdot e^{\pi ab}(\alpha_f+\beta_f)$ on $a=2b$ is
$0.2231,\,0.2342,\,0.2376,\,0.2384,\,0.2387,\,0.2387$ for $b=1,2,4,8,16,32$, converging to $\frac3{4\pi}=0.23873$ (§7).

---

## 2. P2 (log-free theorem with the actual tail $\tau$) — VALID

**Theorem 2.1.** Let $f\in L^2(\mathbb R)$ and let $\Phi$ majorize $\lvert f\rvert$ in distribution on $\mathbb R$. If
$a_k,\Lambda_k\to\infty$ and $e^{Ca_k\Lambda_k}\big(\Phi_{a_k}^2+\tau(\Lambda_k)\big)\to0$ for some $C>32$, then $f\equiv0$. In
particular this holds for every $C>48\log2\ (\approx33.27)$, which is the claim.

*Proof.* Suppose $f\ne0$; normalize $\|f\|=1$ (replace $f,\Phi$ by $f/\|f\|,\Phi/\|f\|$; the hypothesis is invariant). Put
$c(r):=16\log\frac1r\cdot\frac{1+r}{1-r}$; $c(\frac12)=48\log2$ and $c(r)=32+\frac{8}{3}(1-r)^2+O((1-r)^3)\to32$ as $r\to1$; fix $r$
with $c(r)<C$. Fix $\eta\in\mathbb R$. Let $E_k$ be given by (R2), so $\lvert E_k\rvert\le a_k$ and
$\|f-f_{E_k}\|^2=\alpha_f(a_k)\le\Phi_{a_k}^2$ by (R1). Apply §0.2 to $f^{\langle\eta\rangle}$ with
$\Sigma=[-\Lambda_k-\eta^+,0)$ (Shifts): the relevant error is $\le\delta_k:=\Phi_{a_k}^2+\tau(\Lambda_k)$. By (PB), (PD) and
Markov, some $v\in(1,2)$ gives $\|g\|^2\le\frac{15}2$ and $X_2\le12\delta_k$ (each fails with probability $\le\frac13$).
Here $\mathfrak M_1=\{-1,\dots,-M\}$ with $M=\lfloor(\Lambda_k+\eta^+)/(\varepsilon v)\rfloor\le4a_k(\Lambda_k+\eta^+)$, so in Lemma R
$D=M$, **the head is the full block $\{0,\dots,M-1\}$**, and $c_M(h)=(\varepsilon v)^{1/2}\hat f_{E_k}(\eta)$ with
$\varepsilon v\ge\frac1{4a_k}$. Apply Lemma A (T2) to $h/\sqrt{15/2}$ with $\rho^2=1.6\,\delta_k$, $\nu=\frac12$:
$$\lvert\hat f_{E_k}(\eta)\rvert\le\sqrt{30a_k}\Big(\frac{2(1+r)}{1-r}\Big)^{1/2}r^{-4a_k(\Lambda_k+\eta^+)}(1.6\,\delta_k)^{\frac{1-r}{4(1+r)}} .$$
For large $k$, $\delta_k\le e^{-Ca_k\Lambda_k}$, hence
$\log\lvert\hat f_{E_k}(\eta)\rvert\le O(\log a_k)-\frac{1-r}{4(1+r)}a_k\Lambda_k\big[C-c(r)(1+\eta^+/\Lambda_k)\big]\to-\infty$
($a_k\Lambda_k\to\infty$, $\log a_k=o(a_k\Lambda_k)$). Since also $\|f-f_{E_k}\|^2\le\delta_k\to0$, Lemma U gives $f=0$. $\square$

**Corollary 2.2 (pointwise monotone majorants on $\mathbb R_-$).** If $\lvert\hat f(\xi)\rvert\le\Psi(\lvert\xi\rvert)$ for a.e.
$\xi<0$ and $\liminf_{a,b\to\infty}e^{Cab}(\Phi_a^2+\Psi_b^2)=0$ with $C>32$ (in particular $C>48\log2$), then $f\equiv0$.
*Proof.* $\tau(b)\le\Psi_b^2$ (R3); apply Theorem 2.1 with $\Lambda_k=b_k$. $\square$
So Q5 holds (with any constant $>32$) for the subclass in which the Fourier smallness on $\mathbb R_-$ is given by a pointwise
monotone majorant; the Gaussian shows that this constant must exceed $\pi$.

**Remark 2.3 (constant 16).** Restrict $v$ to $(2-\eta'',2)$: this event has probability $\eta''$, while
$\mathbb P(\|g\|^2>10/\eta'')\le\frac{\eta''}4$ and $\mathbb P(X_2>16\delta/\eta'')\le\frac{\eta''}4$, so all three hold for some $v$.
Then $M\le4a(\Lambda+\eta^+)/(2-\eta'')$ and still $\mu(F)\ge1-\frac v4>\frac12$; the threshold becomes $c(r)/(2-\eta'')$, so every
$C>16$ suffices. (Within this method — fraction $u=\varepsilon v\lvert E\rvert$ of the circle where $g\ne0$, head length
$a\Lambda/u$, exponent $\frac12(1-u)$ — the threshold is $4/(u(1-u))\ge16$.)

**Why there is no logarithm.** $\Sigma=[-\Lambda,0)$ forces the lattice points $m\varepsilon v\in\Sigma$ to be exactly
$m=-1,\dots,-M$: the head is a block *adjacent* to the target, of length $M=O(a\Lambda)$. Lemma A kills an arbitrary block at
cost $r^{-M}=e^{O(a\Lambda)}$, no count of head points and no factor $\log\frac1\rho$ per point. (For a general $\Sigma$ the
head may sit at distance $D\gg ab$ below the target, and $r^{-D}$ is useless.)

---

## 3. P3 (Theorem 2.4 with $64+\varepsilon$) — VALID

**Theorem 3.1.** If $a_k,b_k\to\infty$ and $e^{Ca_kb_k\log(a_kb_k)}\big(\alpha_f(a_k)+\beta_f(b_k)\big)\to0$ with $C>16$, then
$f\equiv0$. In particular this holds for every $C>64$ (the claim), and for Nazarov's $97$.

*Proof.* Normalize $\|f\|=1$; fix $\eta\in\mathbb R$ and $\eta'>0$ with $16(1+\eta')<C$. Take $E_k$ and $\Sigma_k\subset\mathbb R_-$
from (R2) ($\lvert E_k\rvert\le a_k$, $\lvert\Sigma_k\rvert\le b_k$, errors $\alpha_f(a_k)$, $\beta_f(b_k)$),
$\delta_k:=\alpha_f(a_k)+\beta_f(b_k)$. Apply Lemma R to $f^{\langle\eta\rangle}$, $\Sigma_k^{\langle\eta\rangle}$ (Shifts):
$h_1:=h/\sqrt{K_1}$ has $\|h_1\|\le1$, $\int_F\lvert h_1\rvert^2\le\rho_k^2:=K_2\delta_k/K_1$, $\mu(F)\ge\frac12$, at most
$n_k\le4(1+\eta')a_k(b_k+\eta^+)$ head positions below $D$, and $c_D(h_1)=(\varepsilon v/K_1)^{1/2}\hat f_{E_k}(\eta)$. By (T1),
$G(h_1)\le\sqrt2\rho_k^{1/2}=:G_k\le1$ (large $k$). Apply (T3) with the list "head positions, then $D,D+1,\dots$": the target
has list index $\#\mathfrak M_1\le n_k$ (and the bound of (T3) increases with the index), so $\lvert c_D(h_1)\rvert\le e^{n_k}(1+L_k)^{n_k}e^{-L_k}$, $L_k:=\log\frac1{G_k}=\frac14\log\frac1{\delta_k}+O(1)$.
For large $k$, $L_k\ge L_k^0:=\frac C4a_kb_k\log(a_kb_k)-O(1)\ge n_k-1$, and $x\mapsto n\log(1+x)-x$ decreases on $[n-1,\infty)$, so
$$\log\lvert c_D(h_1)\rvert\le n_k+n_k\log(1+L_k^0)-L_k^0\le a_kb_k\log(a_kb_k)\Big[4(1+\eta')(1+o(1))-\frac C4\Big]\to-\infty ,$$
using $n_k\le4(1+\eta')a_kb_k(1+\eta^+/b_k)$ and $\log(1+L_k^0)=\log(a_kb_k)+O(\log\log(a_kb_k))$. Then
$\lvert\hat f_{E_k}(\eta)\rvert\le(4a_kK_1)^{1/2}\lvert c_D(h_1)\rvert\to0$; Lemma U. $\square$

**Bookkeeping of the constant.** The loss is $e^{n\log(ab)(1+o(1))}$ and the gain is $\delta^{\theta_\delta}$, where
$\theta_\delta$ is the exponent of $\delta$ in the final bound; so the threshold is $(n/ab)/\theta_\delta$. With
$\mu(F)\ge\frac12$:

| Turán estimate used | head count event | threshold for $C$ |
|---|---|---|
| Lemma 2.5 corollary $(4en)^n\sqrt G$, $G\le e\rho^{1/2}$ (Nazarov's text) | $n\le12ab$ | $96$ (Nazarov states $97$) |
| same | $n\le4(1+\eta')ab$ | $32(1+\eta')$ |
| Lemma 2.5 in $G$-form, $G\le\sqrt2\rho^{1/2}$ | $n\le12ab$ | $48$ |
| same | $n\le4(1+\eta')ab$ | $16(1+\eta')$ |
| Lemma M with $S\le n$ (exponent $\to\frac12$) | $n\le4(1+\eta')ab$ | $16(1+\eta')$ |

So the claimed $64+\varepsilon$ is valid with room to spare. (Nazarov's remark that $97$ can be replaced by $1+\varepsilon$ is
**not** reconstructed here; it is not among the claims.)

**Where the logarithm enters.** For an arbitrary $\Sigma$ of measure $b$ the lattice points $m\varepsilon v\in\Sigma$ can be
spread over $[-D,0)$ with $D$ unbounded, e.g. one per dyadic scale; the head then occupies $S\asymp n\asymp ab$ scales, and
every available estimate — Lemma 2.5 (one factor $\log\frac1G\asymp ab\log(ab)$ per head point) or Lemma M (factor $S\asymp ab$
per head point) — loses $e^{n\log(ab)}$. Nothing in the hypothesis of P3 controls the geometry of $\Sigma$, so the proof
keeps the $\log(ab)$ in the exponent.

---

## 4. P4 (polynomially close spectra: $\log\log$) — VALID

**Theorem 4.1.** Let $K\ge0$ be fixed, $a_k,b_k\to\infty$, $\Sigma_k\subset[-b_k(a_kb_k)^K,0)$ measurable, $\lvert\Sigma_k\rvert\le b_k$,
$\delta_k:=\alpha_f(a_k)+\int_{\mathbb R_-\setminus\Sigma_k}\lvert\hat f\rvert^2$, and
$\exp\big(C_0a_kb_k\log\log(a_kb_k)\big)\delta_k\to0$ with $C_0>16$. Then $f\equiv0$. In particular for $C_0>1600$ (the claim).

*Proof.* Normalize $\|f\|=1$; fix $\eta\in\mathbb R$ and $\eta'>0$, $\sigma\in(0,1)$, $\vartheta\in(0,0.4]$ with
$C_0>8(1+\eta')/\theta_\infty$, $\theta_\infty:=\frac{1-\sigma}2-\vartheta$ (possible as $C_0>16$). Take $E_k$ from (R2). The shifted
set $\Sigma_k^{\langle\eta\rangle}\subset[-T_k,0)$, $T_k:=b_k(a_kb_k)^K+\eta^+$, has measure $\le b_k+\eta^+$. Lemma R gives $h$,
$h_1=h/\sqrt{K_1}$, $\rho_k^2=K_2\delta_k/K_1$, $\mu(F)\ge\frac12$, $n_k\le4(1+\eta')a_k(b_k+\eta^+)$ head positions, and the target
position $N:=D=\max\{\lvert m\rvert:m\varepsilon v\in\Sigma_k^{\langle\eta\rangle}\}\le T_k/(\varepsilon v)\le4a_kT_k\le8(a_kb_k)^{K+1}$
(large $k$). Lemma M with $\eta=\frac12$ (scale ratio; not the shift) and $\nu=\frac12$:
$$\lvert c_D(h_1)\rvert\le\sqrt2\Big(\frac{88S_k}{\vartheta}\Big)^{n_k}\rho_k^{\theta_k},\qquad S_k\le1+\log_2N\le4+(K+1)\log_2(a_kb_k),
\qquad\theta_k=(1-\sigma)(\tfrac12-\rho_k^{2\sigma})-\vartheta\to\theta_\infty .$$
Now $n_k\log(88S_k/\vartheta)\le4(1+\eta')a_kb_k(1+o(1))\big[\log\log(a_kb_k)+O_{K,\vartheta}(1)\big]$, and for large $k$
$\frac{\theta_k}2\log\frac1{\rho_k^2}\ge\frac{\theta_k}2\big(C_0a_kb_k\log\log(a_kb_k)-O(1)\big)$. Hence
$$\log\lvert c_D(h_1)\rvert\le a_kb_k\log\log(a_kb_k)\Big[4(1+\eta')-\frac{\theta_kC_0}2+o(1)\Big]\to-\infty ,$$
so $\lvert\hat f_{E_k}(\eta)\rvert\le(4a_kK_1)^{1/2}\lvert c_D(h_1)\rvert\to0$ ($\log a_k=o(a_kb_k\log\log(a_kb_k))$), and
$\|f-f_{E_k}\|^2\le\delta_k\to0$; Lemma U. $\square$

**Remark 4.2 (general window).** The same proof shows: if $\Sigma_k\subset[-T_k,0)$ with $T_k\ge b_k$, $\lvert\Sigma_k\rvert\le b_k$ and
$\exp\big(C_0a_kb_k\log\log(a_kT_k)\big)\delta_k\to0$ with $C_0>16$, then $f\equiv0$ (the scale count is
$S\le1+\log_2(4aT)$). $T=\mathrm{poly}(ab)$ is P4; $T=\exp((\log ab)^A)$ costs a factor $A$ inside $\log\log$ only through
$\log S\approx A\log\log(ab)$, i.e. threshold $16A$ for the hypothesis $e^{C_0ab\log\log(ab)}\delta\to0$; arbitrary $T$ gives
back only $S\le n$ (P3).

**Why the logarithm is (almost) avoided.** The head has $n\asymp ab$ points, but they lie in the window $[0,N)$ with
$N\le8(ab)^{K+1}$, hence in only $S=O(\log ab)$ dyadic scales relative to the target. Lemma M pays $(C/\kappa_i)^{d_i}$ per
scale plus $e^{1.6\kappa_i\lambda}$; spreading $\sum\kappa_i\asymp\vartheta$ over the scales costs $(CS/\vartheta)^n=e^{n\log\log(ab)+O(n)}$.
Lemma 2.5 alone would still pay $\log\frac1\rho\asymp ab\log\log(ab)$ per point, i.e. $e^{n\log(ab)}$, and gives nothing here.

---

## 5. P5 ((L\*) ⇒ Q5) — VALID

**Theorem 5.1.** Assume (L\*) with constants $(C,\vartheta)$: for every $n,N$, every $h\in H^2$ with $\|h\|_2\le1$ and at most
$n$ nonzero Taylor coefficients below $N$, and every $F\subset\mathbb T$ with $\mu(F)\ge\frac12$ and $\int_F\lvert h\rvert^2\le\rho^2$:
$\lvert c_N(h)\rvert\le C^n\rho^\vartheta$. Then Q5 holds with every constant $C_Q>8\log\max(C,1)/\vartheta$.

*Proof.* Enlarging $C$ weakens (L\*), so assume $C\ge1$. Let $a_k,b_k\to\infty$ with
$e^{C_Qa_kb_k}\delta_k\to0$, $\delta_k:=\alpha_f(a_k)+\beta_f(b_k)$; normalize $\|f\|=1$; fix $\eta\in\mathbb R$ and $\eta'>0$ with
$8(1+\eta')\log C/\vartheta<C_Q$. Exactly as in §3, Lemma R (applied to $f^{\langle\eta\rangle}$, $\Sigma_k^{\langle\eta\rangle}$) gives
$h_1=h/\sqrt{K_1}$ with $\|h_1\|\le1$, at most $n_k\le4(1+\eta')a_k(b_k+\eta^+)$ nonzero coefficients below $N:=D$, $\mu(F)\ge\frac12$,
$\int_F\lvert h_1\rvert^2\le\rho_k^2:=K_2\delta_k/K_1$ and $c_D(h_1)=(\varepsilon v/K_1)^{1/2}\hat f_{E_k}(\eta)$. By (L\*),
$\lvert c_D(h_1)\rvert\le C^{n_k}\rho_k^\vartheta$, so
$$\log\lvert\hat f_{E_k}(\eta)\rvert\le O(\log a_k)+4(1+\eta')a_k(b_k+\eta^+)\log C-\tfrac\vartheta2C_Qa_kb_k+O(1)\to-\infty .$$
Lemma U gives $f=0$. $\square$

*Remarks.* (i) The reduction needs (L\*) only in the form produced by Lemma R (smallness in $L^2(F)$, $\mu(F)\ge\frac12$, at most
$n\le4(1+\eta')ab$ head positions anywhere below the target); the $G$-form (L\*$_G$) also suffices, via (T1)
($G(h_1)\le\sqrt2\rho_k^{1/2}$), with threshold $16(1+\eta')\log C/\vartheta$. (ii) With P1: (L\*) can hold only if
$8\log\max(C,1)/\vartheta\ge\pi$. (iii) Necessarily $\vartheta\le\frac12$ in (L\*) ($n=0$, $h$ outer with $\lvert h\rvert=\rho$ on
an arc $F$ of measure $\frac12$ and $\lvert h\rvert=1$ elsewhere has $\|h\|\le1$, $\int_F\lvert h\rvert^2\le\rho^2$ and
$\lvert h(0)\rvert=G(h)=\rho^{1/2}$).
(iv) In Lemma-M language, (L\*) says that the factor $S^n$ (scale count) can be replaced by $C^n$ uniformly in the head
geometry; P2 (adjacent block, Lemma A) and P4 ($S=O(\log ab)$) are the two cases settled here.

---

## 6. Summary: where the logarithm enters, and why each hypothesis avoids it

After periodization (Lemma R) every claim is a bound for the target coefficient $c_D(h)$ of an $h\in H^2$, $\|h\|\le1$, small
($\le\rho$ in $L^2$) on a set of measure $\ge\frac12$, with a head of $n\le4(1+\eta')ab$ positions in $[0,D)$, $\rho^2\asymp\delta$.

| Situation | head geometry | estimate | loss | final exponent |
|---|---|---|---|---|
| P2: $\Sigma=[-\Lambda,0)$ | full block $[0,M)$, $M\le4a\Lambda$, adjacent to target | Lemma A | $r^{-M}=e^{O(a\Lambda)}$ | $a\Lambda$: log-free, $C>32$ ($>16$) |
| P4: $\Sigma\subset[-b(ab)^K,0)$ | $n$ points in $[0,8(ab)^{K+1})$: $S=O(\log ab)$ scales | Lemma M | $(CS/\vartheta)^n$ | $ab\log\log(ab)$, $C_0>16$ |
| P3: $\Sigma$ arbitrary | $n$ points anywhere, $S\le n$ scales | Lemma 2.5 ($G$-form) or Lemma M | $(C\log\frac1\rho)^n$ or $(Cn)^n$ | $ab\log(ab)$, $C>16$ |
| P5: (L\*) | arbitrary | (L\*) | $C^n$ | $ab$: Q5 |

The passage from distribution hypotheses to sets uses only (R1)–(R3); the random periodization is used only through (PA)–(PD)
and Markov's inequality (Lemma R); the only place where the geometry of $\Sigma$ matters is the position set
$\{D+m:m\in\mathfrak M_1\}$ of the head, and the logarithm is exactly the cost of a head spread over many scales.

---

## 7. Numerics (evidence only; `code_blind/`, single-threaded, total < 40 kB)

- `check_gaussian.py` → `out_gaussian.txt`: P1 as quoted in §1; also, for $C=1.05\pi$, $\min_ae^{Cab}(\alpha_f+\beta_f)$ grows
  ($0.39,\ 8.8,\ 1.6\cdot10^7$ for $b=2,4,8$), consistent with Remark 1(i).
- `extremal_head.py` → `out_extremal.txt`: exact maximum of $\lvert c_N(h)\rvert$ over $h\in\operatorname{span}\{z^k:k\in\text{head}\cup[N,N+160]\}$
  with $\|h\|\le1$, $\int_F\lvert h\rvert^2\le\rho^2$ (two-constraint Hermitian problem; dual value by the S-procedure and a
  certified feasible point, with relative difference $\le3\cdot10^{-4}$ in all 48 cases), for dense blocks (P2 geometry), dyadic heads $N-k_j=2^j$
  (one point per scale), single-scale heads ($k_j\le N/2$) and random sparse heads, $F$ = an arc or 8 arcs of total measure
  $\frac12$, $\rho\in\{10^{-3},10^{-6}\}$. In every case the value is below the Lemma A, Lemma 2.5+(T1) and Lemma M bounds.
  Qualitatively (arc, $\rho=10^{-6}$): single-scale heads do not raise the extremal value above the empty-head level
  ($1.25\cdot10^{-3}\approx\rho^{1/2}$), dyadic heads raise it to $1.8\cdot10^{-2}$, dense blocks $[0,16)$ to $0.65$ — in line with
  "the loss is governed by how many scales near the target the head occupies". The truncation makes these lower bounds for
  the $H^2$ suprema; they test the inequalities, not their sharpness.
- `check_lemmaE.py` → `out_lemmaE.txt`: direct computation of $\|Tv\|/\|v\|$ in Lemma E for $\Phi$ = Herglotz transform of a
  step function with values $\pm\lambda/2$, $\lambda\in\{2,10,40\}$, $d\le5$, $K\le80$, $s\in\{0.05,0.2\}$, random $v$ and
  $v=e^{-\Phi}\cdot$polynomial: the ratio to the Lemma E bound (optimized over $\kappa$) is at most $2.6\cdot10^{-2}$.

---

## 8. Notes for the coordinator / auditors

1. **Verdicts.** P1–P5 VALID (level 1 reconstruction succeeded for all five). No step is missing. The proofs above are
   self-contained except for Nazarov's Lemma 2.1 (lattice averaging) and Lemma 2.5, whose proofs I re-checked in the draft
   (lines 1703–1757 and 2399–2511).
2. **Constants.** The reconstruction proves stronger constants than stated: P2 every $C>32$ (Lemma A with $r\to1$; $48\log2$ is
   exactly $r=\frac12$), and every $C>16$ with $v$ restricted near $2$; P3 every $C>16$ (Lemma 2.5 in $G$-form + sharp Markov
   event); P4 every $C_0>16$; P5 every Q5-constant $>8\log\max(C,1)/\vartheta$. If the ledger records $48\log2$, $64$, $1600$,
   these are correct but not optimal for the method. The improvement of Nazarov's written constant $97$ to $16+\varepsilon$
   (P3) and the $\log\log$ theorem with $C_0>16$ (P4) should get a novelty check (Nazarov states without proof that $97$ can be
   replaced by $1+\varepsilon$).
3. **New lemma.** Lemma M (§0.3, T5) — a Turán-type estimate for $H^2$ functions with a sparse head,
   $\lvert c_N\rvert\le\sqrt2(44S/(\eta\vartheta))^n\rho^{(1-\sigma)(\nu-\rho^{2\sigma})-\vartheta}$ with $S$ the number of
   $\eta$-adic scales — is the engine of P4 and quantifies NOTE §4 C2/C3: the logarithm in Theorem 2.4 is $\log S$ per head
   point. It needs a hostile audit (key points: Lemma E's Harnack/Cauchy constants; the single outer factor $e^{\varphi}$ carried
   through all stages, so that the Hölder exponent is lost only once, additively, $\sum\kappa_i\asymp\vartheta$; the bookkeeping
   $\sum d_i=n$, $N_{i+1}<\eta N_i$).
4. **Consistency checks.** P1 forces every threshold in P2–P5 to exceed $\pi$; P1 + P5 force $C\ge e^{\pi\vartheta/8}$ in (L\*);
   the $n=0$ case forces $\vartheta\le\frac12$ in (L\*). None of the proved thresholds ($16,32$) is below $\pi$.
