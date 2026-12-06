# Blind reconstruction 2 — target `abn-constant` — level 1

**Role:** blind reconstructor. **Level:** 1 (only the original hypotheses and the claimed conclusion were given).

**Read before Phase 1 was written:** `targets/ROLES.md`; Nazarov's 1993 draft `data/pdf/arch_paper.tex`, Chapter 2
(§2.1 for notation, §2.2: definitions of $C$, $C'$, the angle formulas, Theorem 2.2 and the closing remark with the
conjectured exponent $\pi/2$); the arXiv text of Tikhonov–Yuditskii, arXiv:1809.09726 (only to quote their theorem exactly).
**No file in `targets/abn-constant/` was opened before Phase 1 below was complete.** Phase 2 (comparison) is appended at the end.

---

# PHASE 1 — independent reconstruction

## 0. Statement

Normalization (as in the draft): $\hat f(\lambda)=\int_{\mathbb R} f(x)e^{-2\pi i\lambda x}\,dx$, extended to $L^2$ by Plancherel;
$\|\hat f\|_2=\|f\|_2$ and $\hat{\hat f}(x)=f(-x)$. $|\cdot|$ is Lebesgue measure. $P_\Sigma$ denotes the Fourier multiplier
$\widehat{P_\Sigma f}=\mathbf 1_\Sigma\hat f$. For measurable $E,\Sigma\subset\mathbb R$:

* $C(E,\Sigma)\in[1,\infty]$ is the best constant in $\|f\|_2^2\le C\big(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2\big)$, $f\in L^2(\mathbb R)$;
* $C'(E,\Sigma)$ is the best constant in $\int_\Sigma|\hat f|^2\le C'\int_{\mathbb R\setminus\Sigma}|\hat f|^2$ for all $f\in L^2$ with $f=0$ a.e. off $E$.

Throughout, $x:=|E|\,|\Sigma|$.

**Claim (AB3′).** (i) If $|E|<\infty$ ($E$ arbitrary measurable) and $\Sigma$ is a bounded interval, then for every $\eta>0$ there is
$A_\eta$ with $C(E,\Sigma)\le A_\eta e^{(\pi+\eta)x}$. (ii) The same if $E$ is a bounded interval and $\Sigma$ is an arbitrary
measurable set of finite measure. (iii) The exponent $\pi$ is sharp: for intervals, $C(E,\Sigma)\ge c\,e^{\pi x}/x$.
(Since $C\le 1/(1-\sqrt x)$ for $x<1$ — from $\sup|\hat f|\le\sqrt{|E|}\,\|f\|_2$ for $f\in L^2(E)$, i.e. $\cos^2\alpha\le x$, and the
draft's $C=1/(1-\cos\alpha)$; cf. its remark after Theorem 2.2 — (iii) can only be meant for $x$ bounded below; I prove it
for $x\ge1$.) *[Erratum made at final proofreading, after Phase 2: this parenthetical first said $1/(1-x)$; no result depends on it.]*

**What is proved below** (all **[proved]**, modulo the cited theorems T1–T4 of §1, of which only T3 is deep):

* **Theorem A.** $|E|<\infty$, $\Sigma$ an interval of length $\sigma\in(0,\infty)$. Then
  $$C(E,\Sigma)\ \le\ 8+4e^{\pi}\,x\,e^{\pi x},\qquad\text{hence}\qquad C(E,\Sigma)\le A_\eta e^{(\pi+\eta)x},\quad A_\eta:=8+\frac{4e^{\pi-1}}{\eta}.$$
  Moreover $C'(E,\Sigma)\le C(E,\Sigma)-1$, so the same bounds hold for $C'$.
* **Theorem A′.** The same bounds hold if $E$ is an interval and $\Sigma$ is measurable with $|\Sigma|<\infty$.
* **Theorem B.** If $E,\Sigma$ are intervals and $x\ge1$, then
  $$C(E,\Sigma)\ \ge\ 1+\frac{e^{\pi x}}{356\sqrt x}\ \ge\ \frac{e^{\pi x}}{356\,x},\qquad C'(E,\Sigma)\ \ge\ \frac{e^{\pi x}}{356\sqrt x}-1 .$$
  In particular no bound $C\le A e^{(\pi-\eta)x}$ ($\eta>0$) holds even for intervals; this also refutes the exponent $\pi/2$
  conjectured at the end of §2.2 of the 1993 draft (see Remark 7.3).

Degenerate cases: if $|\Sigma|=0$ then $\int_{\mathbb R\setminus\Sigma}|\hat f|^2=\|f\|^2$ and $C\le1$; if $|E|=0$ similarly. They are excluded below.

## 1. Cited theorems (exact statements)

**T1 (Plancherel / inversion).** $f\mapsto\hat f$ is unitary on $L^2(\mathbb R)$ with $\hat{\hat f}=f(-\,\cdot)$. If
$\varphi\in L^2$ vanishes off a set $\Sigma$ with $|\Sigma|<\infty$, then $\varphi\in L^1$ and the inverse transform of
$\varphi$ has the continuous representative $x\mapsto\int_\Sigma\varphi(\lambda)e^{2\pi i\lambda x}\,d\lambda$.

**T2 (Paley–Wiener; Rudin, *Real and Complex Analysis*, 3rd ed., Thm. 19.3).** If $A,K>0$, $G$ is entire,
$|G(z)|\le Ke^{A|z|}$ for all $z\in\mathbb C$, and $G|_{\mathbb R}\in L^2(\mathbb R)$, then there is $\varphi\in L^2(-A,A)$ with
$G(z)=\int_{-A}^{A}\varphi(t)e^{itz}\,dt$ for all $z$.
*Form used:* if $G$ is entire of exponential type $\le A$ (i.e. for every $\varepsilon>0$, $|G(z)|\le K_\varepsilon e^{(A+\varepsilon)|z|}$)
and $G|_{\mathbb R}\in L^2$, then $\hat G=0$ a.e. outside $[-\frac A{2\pi},\frac A{2\pi}]$. (Substituting $t=2\pi\lambda$ gives
$G(x)=\int 2\pi\varphi(2\pi\lambda)e^{2\pi i\lambda x}d\lambda$, so $\hat G(\lambda)=2\pi\varphi(2\pi\lambda)$ by T1; apply with
$A+\varepsilon$ for every $\varepsilon>0$.)

**T3 (Tikhonov–Yuditskii, "Sharp Remez inequality", Constr. Approx. 52 (2020) 233–246; arXiv:1809.09726, Theorem 1.1).**
Let $n\in\mathbb N$ and $Q(t)=\sum_{|k|\le n}c_ke^{ikt}$, $c_k\in\mathbb C$. If
$\big|\{t\in[0,2\pi):|Q(t)|\le1\}\big|\ge2\pi-s$ for some $0<s<2\pi$, then
$$\max_{[0,2\pi)}|Q|\ \le\ \mathfrak T_{2n}\!\Big(\sec\frac s4\Big),$$
where $\mathfrak T_m$ is the Chebyshev polynomial, $\mathfrak T_m(y)=\cosh(m\,\mathrm{arccosh}\,y)$ for $y\ge1$.
(This is the trigonometric form of their Theorem 1.2: an algebraic polynomial $P_n$ of degree $n$ with $|P_n|\le1$ on a
measurable $E\subset\mathbb T$, $|E|\ge2\pi-s$, satisfies $\sup_{\mathbb T}|P_n|\le\mathfrak T_n(\sec\frac s4)$; apply it to
$e^{int}Q(t)$, degree $2n$.) Only this inequality is used; in fact only its scaling limit (Lemma 1), and only the exponent matters.

**T4 (uniqueness of Fourier coefficients).** A continuous $L$-periodic function whose Fourier coefficients
$c_m=\frac1L\int_0^LQ(x)e^{-2\pi imx/L}dx$ vanish for $|m|>n$ equals $\sum_{|m|\le n}c_me^{2\pi imx/L}$ everywhere (Fejér).

Elementary facts used: Chebyshev's inequality; $m\mapsto\mathfrak T_m(y)$ is nondecreasing for $y\ge1$;
$\mathrm{arccosh}(\sec\theta)=\log(\sec\theta+\tan\theta)=\theta+O(\theta^3)$ as $\theta\downarrow0$;
$\int_{\mathbb R}(\sin u/u)^4du=2\pi/3$; $|\sin w|\le e^{|\mathrm{Im}\,w|}$, $|\cos w|\le\cosh(\mathrm{Im}\,w)$.

## 2. Reductions

**R1 (invariances).** Each of the following maps is a bijection of $L^2$ that preserves the ratio
$\|f\|^2/(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2)$ when $(E,\Sigma)$ is transformed as indicated; hence $C$ is invariant.

* (a) translation $f\mapsto f(\cdot-p)$: $|\hat f|$ unchanged, $(E,\Sigma)\mapsto(E+p,\Sigma)$;
* (b) modulation $f\mapsto e^{2\pi ic\,\cdot}f$: $|f|$ unchanged, $\hat f\mapsto\hat f(\cdot-c)$, $(E,\Sigma)\mapsto(E,\Sigma+c)$;
* (c) dilation $f\mapsto f(a\,\cdot)$, $a>0$: all three quantities are multiplied by $a^{-1}$, $(E,\Sigma)\mapsto(a^{-1}E,a\Sigma)$;
* (d) Fourier symmetry: with $g=\hat f$, $\|g\|=\|f\|$, $\hat g=f(-\cdot)$, so $\int_{\mathbb R\setminus E}|f|^2=\int_{\mathbb R\setminus(-E)}|\hat g|^2$;
  hence **$C(E,\Sigma)=C(\Sigma,-E)$**, and $|-E|=|E|$.

**R2.** If $f=0$ off $E$, the defining inequality of $C$ reads $\|f\|^2\le C\int_{\mathbb R\setminus\Sigma}|\hat f|^2$, i.e.
$\int_\Sigma|\hat f|^2\le(C-1)\int_{\mathbb R\setminus\Sigma}|\hat f|^2$. Hence $C'\le C-1$.

## 3. Lemma 1 (sharp $L^\infty$ Remez inequality for entire functions of exponential type)

**Lemma 1.** Let $\tau>0$ and let $g$ be entire, of exponential type $\le\tau$, and bounded on $\mathbb R$. Let $F\subset\mathbb R$ be
measurable with $|F|\le s<\infty$ and $|g(x)|\le1$ for all $x\in\mathbb R\setminus F$. Then
$$\sup_{\mathbb R}|g|\ \le\ \cosh\frac{\tau s}{2}.$$
(Sharp: $g(z)=\cos(\tau\sqrt{z^2-s^2/4})$, $F=(-\frac s2,\frac s2)$, $g(0)=\cosh\frac{\tau s}2$.)

*Proof.* Let $M:=\sup_{\mathbb R}|g|<\infty$. If $s=0$, $|g|\le1$ a.e., hence everywhere by continuity. Let $s>0$; fix $x_0\in\mathbb R$, $\delta>0$.

*Step 1 (damping).* $S(z):=\frac{\sin\delta(z-x_0)}{\delta(z-x_0)}$ ($S(x_0)=1$) is entire with $|S(z)|\le 2e^{\delta|z-x_0|}$
(use $|\sin w/w|\le e^{|w|}$ for $|w|\ge1$ and $\le\sinh 1<2$ for $|w|\le1$) and, on $\mathbb R$,
$|S(x)|\le\min\{1,(\delta|x-x_0|)^{-1}\}$. Put $g_\delta:=gS^2$. Then $g_\delta$ is entire of exponential type $\le\tau+2\delta$,
$|g_\delta(x)|\le M\min\{1,(\delta|x-x_0|)^{-2}\}$ on $\mathbb R$ (so $g_\delta|_{\mathbb R}\in L^1\cap L^2\cap C$),
$|g_\delta|\le|g|\le1$ on $\mathbb R\setminus F$, and $g_\delta(x_0)=g(x_0)$. By T2, $\hat g_\delta=0$ a.e. outside $[-\Lambda,\Lambda]$,
$\Lambda:=\frac{\tau+2\delta}{2\pi}$; as $g_\delta\in L^1$, $\hat g_\delta$ is continuous, so $\hat g_\delta(\lambda)=0$ for every $|\lambda|>\Lambda$.

*Step 2 (periodization).* For $L>s$ let $Q(x):=\sum_{k\in\mathbb Z}g_\delta(x+kL)$. By the decay bound the series converges absolutely
and uniformly on compact sets, so $Q$ is continuous and $L$-periodic. By Fubini ($\sum_k\int_0^L|g_\delta(x+kL)|dx=\|g_\delta\|_1$),
its Fourier coefficients are $\frac1L\hat g_\delta(m/L)$, which vanish for $|m|>n:=\lfloor L\Lambda\rfloor$. By T4,
$q(t):=Q(\frac{Lt}{2\pi})$ is a trigonometric polynomial of degree $\le n$.

*Step 3 (window estimate).* Let $W:=[x_0-\frac L2,x_0+\frac L2)$. For $x\in W$ and $k\ne0$, $|x+kL-x_0|\ge|k|L-\frac L2\ge\frac{|k|L}2$, so
$$|Q(x)-g_\delta(x)|\le\sum_{k\ne0}\frac{M}{\delta^2(|k|L/2)^2}=\frac{4\pi^2}{3}\,\frac{M}{\delta^2L^2}=:\varepsilon_L .$$
Hence $|Q|\le1+\varepsilon_L$ on $W\setminus F$, and $|g(x_0)|=|g_\delta(x_0)|\le|Q(x_0)|+\varepsilon_L$.

*Step 4 (apply T3).* $x\mapsto t=2\pi x/L$ maps $W$ onto an interval $J$ of length $2\pi$, and
$\{t\in J:|q(t)|>1+\varepsilon_L\}\subset\frac{2\pi}L(W\cap F)$, of measure $\le s_L:=\frac{2\pi s}L\in(0,2\pi)$. By $2\pi$-periodicity
the same bound holds for $[0,2\pi)$ in place of $J$. T3 applied to $q/(1+\varepsilon_L)$ (degree $\le n$) gives
$$\max|Q|\le(1+\varepsilon_L)\,\mathfrak T_{2n}\big(\sec\tfrac{\pi s}{2L}\big)=(1+\varepsilon_L)\cosh\!\big(2n\,\mathrm{arccosh}\sec\theta_L\big),\qquad\theta_L:=\tfrac{\pi s}{2L}.$$

*Step 5 (limit).* $2n\le 2L\Lambda=\frac{L(\tau+2\delta)}\pi$ and $\mathrm{arccosh}\sec\theta_L=\theta_L(1+o(1))$, so
$2n\,\mathrm{arccosh}\sec\theta_L\le\frac{(\tau+2\delta)s}2(1+o(1))$ as $L\to\infty$. With $\varepsilon_L\to0$,
$|g(x_0)|\le\cosh\frac{(\tau+2\delta)s}2$. Let $\delta\downarrow0$; $x_0$ was arbitrary. $\square$

## 4. Lemma 2 ($L^2$ Remez inequality off a set of finite measure, frequency interval)

**Lemma 2.** Let $|E|<\infty$, let $\Sigma$ be an interval of length $\sigma\in(0,\infty)$, and let $h\in L^2(\mathbb R)$ with $\hat h=0$
a.e. off $\Sigma$. Then
$$\int_{\mathbb R}|h|^2\ \le\ \big(1+e^{\pi}\,\sigma|E|\,e^{\pi\sigma|E|}\big)\int_{\mathbb R\setminus E}|h|^2 .$$

*Proof.* Write $\Sigma=[c-\frac\sigma2,c+\frac\sigma2]$ (endpoints are irrelevant). By T1 take the continuous representative
$h(x)=\int_\Sigma\hat h(\lambda)e^{2\pi i\lambda x}d\lambda$. Let $g(z):=\int_{-\sigma/2}^{\sigma/2}\hat h(\lambda+c)e^{2\pi i\lambda z}d\lambda$.
Then $g$ is entire, $|g(z)|\le e^{\pi\sigma|\mathrm{Im}\,z|}\|\hat h\|_{L^1}\le\sqrt\sigma\|h\|_2e^{\pi\sigma|z|}$, so $g$ has exponential type
$\le\tau:=\pi\sigma$, is bounded on $\mathbb R$, and $|g(x)|=|e^{-2\pi icx}h(x)|=|h(x)|$ on $\mathbb R$.

Let $I:=\int_{\mathbb R\setminus E}|h|^2<\infty$. For $t>0$ let $G_t:=\{x\in\mathbb R\setminus E:|h(x)|>t\}$ (measurable); by Chebyshev,
$|G_t|\le I/t^2$. Lemma 1 applied to $g/t$ with exceptional set $F:=E\cup G_t$ ($|F|\le|E|+I/t^2$, and $|g/t|\le1$ on
$\mathbb R\setminus F$) gives
$$\sup_{\mathbb R}|h|\le t\cosh\Big(\frac{\pi\sigma}2\big(|E|+I/t^2\big)\Big).\tag{$*$}$$
If $I=0$, $(*)$ holds for every $t>0$, so $h\equiv0$ and there is nothing to prove. If $I>0$, take $t^2:=\sigma I$. Then
$$\int_E|h|^2\le|E|\sup_{\mathbb R}|h|^2\le|E|\,\sigma I\cosh^2\!\Big(\frac\pi2(\sigma|E|+1)\Big)\le I\,e^{\pi}\,\sigma|E|\,e^{\pi\sigma|E|},$$
using $\cosh^2u\le e^{2u}$. Add $I$. $\square$

## 5. Proof of Theorems A and A′

Let $f\in L^2$, $A:=\int_{\mathbb R\setminus E}|f|^2$, $B:=\int_{\mathbb R\setminus\Sigma}|\hat f|^2$, and $h:=P_\Sigma f$. Then $\hat h=0$ off
$\Sigma$ and, by Plancherel, $\|f-h\|_2^2=B$. With $K_1:=1+e^\pi xe^{\pi x}$, Lemma 2 gives
$$\|h\|_2\le\sqrt{K_1}\,\|\mathbf 1_{\mathbb R\setminus E}h\|_2\le\sqrt{K_1}\big(\|\mathbf 1_{\mathbb R\setminus E}f\|_2+\|h-f\|_2\big)\le\sqrt{K_1}(\sqrt A+\sqrt B),$$
so $\|f\|_2\le\|h\|_2+\|f-h\|_2\le(\sqrt{K_1}+1)(\sqrt A+\sqrt B)$ and
$$\|f\|_2^2\le(\sqrt{K_1}+1)^2(\sqrt A+\sqrt B)^2\le2(K_1+1)\cdot2(A+B)=\big(8+4e^\pi xe^{\pi x}\big)(A+B).$$
Thus $C(E,\Sigma)\le8+4e^\pi xe^{\pi x}$. Since $\sup_{x\ge0}xe^{-\eta x}=\frac1{e\eta}$, $xe^{\pi x}\le\frac1{e\eta}e^{(\pi+\eta)x}$, and
$8\le8e^{(\pi+\eta)x}$; so $C(E,\Sigma)\le(8+4e^{\pi-1}/\eta)e^{(\pi+\eta)x}$. With R2, $C'\le C-1$. This is Theorem A.

**Theorem A′.** If $E$ is an interval and $|\Sigma|<\infty$, then by R1(d) $C(E,\Sigma)=C(\Sigma,-E)$, and Theorem A applies to the pair
$(\Sigma,-E)$ (a set of finite measure, and an interval of length $|E|$), with the same product $|\Sigma|\,|-E|=x$. $\square$

## 6. Proof of Theorem B (sharpness)

By R1(a),(b) take $E=[-b,b]$, $b=|E|/2$, and $\Sigma=[-\frac\sigma2,\frac\sigma2]$; $x=2b\sigma\ge1$. Put
$\delta:=\frac1{2b}$, $\tau:=\pi\sigma$, $\tau':=\tau-2\delta$. Then $2\tau'b=\pi x-2\ge\pi-2>1$ (so $\tau'>0$). Define
$$\Phi(z):=\cos\big(\tau'\sqrt{z^2-b^2}\big):=\sum_{k\ge0}\frac{(-1)^k\tau'^{2k}(z^2-b^2)^k}{(2k)!},\qquad S(z):=\frac{\sin\delta z}{\delta z},\qquad h:=\Phi S^2 .$$

* $\Phi$ is entire; if $w^2=z^2-b^2$ then $\Phi(z)=\cos(\tau'w)$, so $|\Phi(z)|\le\cosh(\tau'\mathrm{Im}\,w)\le e^{\tau'|w|}\le e^{\tau'(|z|+b)}$:
  type $\le\tau'$. $S$ has type $\le\delta$. Hence $h$ is entire of type $\le\tau'+2\delta=\tau$.
* On $\mathbb R$: $\Phi(x)=\cos(\tau'\sqrt{x^2-b^2})\in[-1,1]$ for $|x|\ge b$, and $\Phi(x)=\cosh(\tau'\sqrt{b^2-x^2})\in[1,\cosh\tau'b]$ for
  $|x|<b$. So $|h|\le\cosh(\tau'b)S^2\in L^2(\mathbb R)$, and by T2 $\hat h=0$ a.e. off $[-\frac\tau{2\pi},\frac\tau{2\pi}]=\Sigma$.
* Therefore, testing the definition of $C$ with $f=h$ ($\int_{\mathbb R\setminus\Sigma}|\hat h|^2=0$):
  $C(E,\Sigma)\ge\|h\|^2/\int_{\mathbb R\setminus E}|h|^2=1+1/r$, where $r:=\int_{\mathbb R\setminus E}|h|^2\big/\int_E|h|^2$
  ($\int_{\mathbb R\setminus E}|h|^2>0$ because $h\not\equiv0$ is entire).
* Outside: $\int_{|x|>b}|h|^2\le\int_{\mathbb R}S^4=\frac1\delta\int_{\mathbb R}\big(\frac{\sin u}u\big)^4du=\frac{2\pi}{3\delta}=\frac{4\pi}3b$.
* Inside: for $|x|<b$, $\delta|x|<\frac12$, so $S(x)^4\ge(2\sin\frac12)^4>0.84$; and
  $\Phi(x)^2\ge\frac14e^{2\tau'\sqrt{b^2-x^2}}\ge\frac14e^{2\tau'b}e^{-2\tau'x^2/b}$ (as $\sqrt{1-u}\ge1-u$ on $[0,1]$). With
  $\rho:=\sqrt{b/(2\tau')}\le b$ (because $2\tau'b\ge1$):
  $$\int_E|h|^2\ge0.84\cdot\tfrac14\,e^{2\tau'b}\int_{-\rho}^{\rho}e^{-2\tau'x^2/b}dx\ge0.21\,e^{2\tau'b}\cdot2\rho e^{-1}=0.42\,e^{-3}\rho\,e^{\pi x}.$$
* Hence $r\le\frac{(4\pi/3)b}{0.42e^{-3}\rho e^{\pi x}}=\frac{4\pi e^3}{1.26}\sqrt{2\tau'b}\,e^{-\pi x}\le200.4\sqrt{\pi x}\,e^{-\pi x}\le356\sqrt x\,e^{-\pi x}$.

So $C(E,\Sigma)\ge1+\frac{e^{\pi x}}{356\sqrt x}\ge\frac{e^{\pi x}}{356x}$ for $x\ge1$. For $C'$: $f:=\mathbf 1_Eh$ vanishes off $E$, and since
$(I-P_\Sigma)h=0$, $\int_{\mathbb R\setminus\Sigma}|\hat f|^2=\|(I-P_\Sigma)(\mathbf 1_{\mathbb R\setminus E}h)\|^2\le r\|f\|^2$; thus
$\int_\Sigma|\hat f|^2\ge(1-r)\|f\|^2$ and $C'\ge\frac1r-1$. $\square$

## 7. Remarks

**7.1 Where the hypotheses enter.** The interval hypothesis on $\Sigma$ is used exactly once: it makes $P_\Sigma f$ (after a
modulation) an entire function of exponential type $\pi|\Sigma|$, bounded on $\mathbb R$, to which the Remez inequality applies
with an *arbitrary* exceptional set; that is why $E$ may be arbitrary. Theorem A′ is a pure Fourier-symmetry consequence. For
$E,\Sigma$ both arbitrary, $P_\Sigma f$ is not entire and this argument says nothing; that case is not addressed here.

**7.2 What is needed from T3.** Only the scaling limit (Lemma 1), and only its exponent: any bound
$\sup_{\mathbb R}|g|\le K_\epsilon e^{(1+\epsilon)\tau s/2}\sup_{\mathbb R\setminus F}|g|$ would give Theorem A (with a different
$A_\eta$). A Remez inequality with exponent $c\,\tau s$, $c>\frac12$, would only give $e^{2c\pi x}$. The $L^\infty\to L^2$ passage
(Lemma 2: put the level set $\{|h|>t\}$ into the exceptional set, Chebyshev, $t^2=\sigma I$) costs only the polynomial factor $x$.
So Theorem A in fact gives $C\le8+4e^\pi xe^{\pi x}$, while Theorem B gives $C\ge e^{\pi x}/(356\sqrt x)$ for intervals.

**7.3 Relation to the 1993 draft.** The remark after Theorem 2.2 of the draft conjectures
$C\le A_\delta e^{(\pi/2+\delta)\mu(E)\mu(\Sigma)}$, "sharp by $f=e^{-\pi x^2}$, $E=\Sigma=[-a,a]$". The Gaussian indeed only gives
exponent $\pi/2$; Theorem B (test function $\cos(\tau'\sqrt{z^2-b^2})\,S^2$) gives exponent $\pi$ for intervals, so the draft's
$\pi/2$ conjecture is false and $\pi$ is the right exponent. This agrees with the classical prolate-spheroidal asymptotics
$1-\lambda_0(c)\sim4\sqrt{\pi c}\,e^{-2c}$ (Slepian, Fuchs, Widom) with $c=\frac\pi2|E||\Sigma|$, which is **not** used in the proofs.

**7.4 Numerical sanity check [numerical — evidence only].** Scratch code (Nyström discretization of $\mathbf 1_EP_\Sigma\mathbf 1_E$ with
Gauss–Legendre nodes at 60-digit precision, and quadrature of the explicit test function; kept outside the repository):
for $E=[-\frac12,\frac12]$, $\Sigma=[-\frac x2,\frac x2]$, the true $C=1/(1-\sqrt{\lambda_0})$ is $8.70,\ 105.0,\ 1805,\ 3.49\cdot10^4,\ 1.48\cdot10^7$
at $x=1,2,3,4,6$ ($\log C/x=2.16,2.33,2.50,2.62,2.75$, increasing towards $\pi$), always between the bounds of Theorems B and A.
The test-function ratio $r$ is $0.444,\ 5.4\cdot10^{-2},\ 1.6\cdot10^{-4},\ 8.1\cdot10^{-10}$ at $x=1,2,4,8$, below
$356\sqrt xe^{-\pi x}$ ($15.4,\ 0.94,\ 2.5\cdot10^{-3},\ 1.2\cdot10^{-8}$). For $E$ a union of two intervals of length $\frac12$, the optimal
constant in Lemma 2 was $4.7$–$25$ for $x=2,3$, far below $1+e^\pi xe^{\pi x}$.

**7.5 Risk points for an auditor.** (a) T3 is the only deep input (refereed, Constr. Approx. 2020); it is used for arbitrary
measurable sets, exactly as stated there (hypothesis on the measure of the sublevel set). (b) Lemma 1's periodization: the
exceptional set on the circle is $\frac{2\pi}L(W\cap F)$, of measure $\le2\pi s/L$, and the tails are uniformly
$O(M/(\delta L)^2)$ on the window $W$ centred at $x_0$. (c) Lemma 2's exceptional set $E\cup G_t$ has measure $\le|E|+1/\sigma$,
which costs only the factor $e^{\pi}$.

---

# PHASE 2 — comparison with `constructor_A2.md` (read only after Phase 1 was complete)

**Version compared:** `constructor_A2.md` as present on 2026-12-06 (constructor A, round 2). Main object: its Theorem 3 (AB3′),
with Lemma 1 (Chebyshev facts), Lemma 2 / Corollary 2a (sharp Remez inequality for exponential type), facts (F1)–(F2), and
Steps 0–4 of §4. Its Theorem 4 (second proof via Nazarov's random periodization plus TY Theorem 1.2) was also checked. Its §8
(re-check of an earlier blind reconstruction), §9 (numerics) and §10 (novelty) are outside this verdict.

## P2.1 Correspondence of the two proofs

| step | `constructor_A2.md` | this file | agreement |
|---|---|---|---|
| deep input | TY Thm 1.1 (sublevel-set form, measurable sets) | same theorem, same form | identical statement (both checked against the arXiv text) |
| sharp $L^\infty$ Remez on $\mathbb R$ | Lemma 2: $f\in L^1$ on an interval of length $2a$, $\lvert\hat f\rvert\le1$ off $U$ $\Rightarrow\sup\lvert\hat f\rvert\le\cosh(\pi a\lvert U\rvert)$; Cor. 2a: $\cosh(\sigma\lvert U\rvert/2)$ | Lemma 1: $\cosh(\tau s/2)$ | same statement ($\sigma=2\pi a$); same proof skeleton: damping, periodization, T4, TY, limit. They damp with the Fejér kernel $\kappa_\varepsilon$ on the Fourier side and use the quantitative bound $\mathfrak T_k(\sec u)\le\cosh(ku\sec u)$; I damp with $\mathrm{sinc}^2$ on the entire function and use $\mathrm{arccosh}\sec\theta\sim\theta$ |
| $L^\infty\to L^2$ | Thm 3 Step 1: time set the interval; level set $\{\lvert\hat f\rvert^2>\lambda_*\}$ added to $\Sigma$, Chebyshev, $\int_\Sigma\le\lvert\Sigma\rvert\sup$ | Lemma 2: frequency set the interval; level set $\{\lvert h\rvert>t\}$ added to $E$, Chebyshev, $\int_E\le\lvert E\rvert\sup$ | Fourier-dual versions of the same argument |
| other case | $C'(E,\Sigma)=C'(\Sigma,-E)$ via $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ | $C(E,\Sigma)=C(\Sigma,-E)$ via $g=\hat f$ | equivalent |
| $C'\to C$ | $C\le1/(1-\gamma)=1+C'+\sqrt{C'(C'+1)}\le2C'+\frac32$ | direct triangle inequality: $C\le2(1+\sqrt{K_1})^2$ | both correct |
| constants | $C\le2e\pi Te^{\pi T}+\frac32$, $A_\eta=\frac{2\pi}\eta+\frac32$ | $C\le8+4e^\pi Te^{\pi T}$, $A_\eta=8+\frac{4e^{\pi-1}}\eta$ | theirs is better; both prove the claim |
| sharpness | imported AB1 (`constructor_A.md` Thm 7.1(d)): $C\ge e^{\pi T}/(5\pi T)$ for intervals, $T\ge4/\pi$ | Theorem B, self-contained: $C\ge1+e^{\pi T}/(356\sqrt T)$ for intervals, $T\ge1$ | consistent; my numerics ($C=105,\,3.49\cdot10^4,\,1.48\cdot10^7$ at $T=2,4,6$) exceed AB1's values ($17.1,\,4564,\,1.63\cdot10^6$) |

## P2.2 Line-by-line checks of `constructor_A2.md` (all confirmed)

* **Lemma 2, Steps 0–5.** Reduction to $I=[-a,a]$ and to "$\lvert F\rvert\le1$ at every point off $U$" (null set added to $U$) is correct.
  $\operatorname{supp}(f*\tau_\varepsilon)\subset[-a-\varepsilon,a+\varepsilon]$. The tail bound
  $\sum_{j\ne0}\lvert\Phi(\lambda+jP)\rvert\le4\lVert f\rVert_1/(3\varepsilon^2P^2)$ holds on $\lvert\lambda\rvert\le P/2$. The coefficients are
  $c_m=P^{-1}h(-m/P)$ (Fubini plus the pointwise inversion in (iv)), and they vanish for $\lvert m\rvert>N=\lfloor(a+\varepsilon)P\rfloor$.
  The exceptional arc measure is $\le s=2\pi\lvert U\rvert/P\in(0,2\pi)$. Also $2N\cdot\frac s4\le\pi(a+\varepsilon)\lvert U\rvert$ and
  $\mathfrak T_k(\sec u)\le\cosh(ku\sec u)$ (since $\mathrm{arccosh}\sec u=\int_0^u\sec\le u\sec u$). Finally take $P\to\infty$, then $\varepsilon\to0$.
* **Corollary 2a.** Paley–Wiener (Rudin 19.3) gives $F\kappa_\varepsilon=\hat h$ with $h$ supported in $[-a',a']$, and the equality case
  $\cos(\sigma\sqrt{z^2-r^2})$ is correct. This is exactly my Lemma 1.
* **Theorem 3, Step 1.** $\tau>0$ (a nonzero entire $\hat f$ cannot vanish on a set of infinite measure); $\lvert A\rvert\le\delta\lvert\Sigma\rvert$;
  $\lvert U\rvert\le(1+\delta)\lvert\Sigma\rvert$; $\pi a\lvert U\rvert\le\frac\pi2(1+\delta)T$; $\int_\Sigma\lvert\hat f\rvert^2\le\delta^{-1}\cosh^2(\frac\pi2(1+\delta)T)\,\tau$.
* **Step 2.** I verified $\gamma(E,\Sigma)=\gamma(\Sigma,-E)$ independently: conjugation by $\mathcal F$ maps $P_E$ to the Fourier multiplier
  $P_{\widehat{-E}}$ and $P_{\hat\Sigma}$ to multiplication by $\mathbf 1_\Sigma$, and $\lVert AB\rVert=\lVert BA\rVert$ for projections.
  Together with $C'=\gamma^2/(1-\gamma^2)$, this gives the symmetry of $C'$.
* **Step 3.** The in-file proof of $C\le1/(1-\gamma)$ is correct: $s\le\lVert x+y\rVert$, $\lvert\langle x,y\rangle\rvert\le\gamma s/2$, hence $s\le1+\gamma$
  and $D(f)=2-s$. So is $1/(1-\gamma)=(1+\gamma)(1+C')\le2C'+\frac32$. The choices $\delta=1/(\pi T)$ and $\delta=\eta/\pi$ give the stated constants.
* **Step 4 (sharpness).** It rests on the imported AB1, which I did not open (the task does not ask for it). It is **independently
  confirmed** by my Theorem B, which uses a different, explicit test function.
* **Theorem 4 (second proof).** Steps 1–8 are correct. Checked: $\hat g_m=\sqrt{\varepsilon v}\hat f(m\varepsilon v)$; the averaging constant
  $D_\delta=(1+\delta)(1+2\delta)/\delta$; $n\le T/a+1$; $\lvert\mathcal Z'\rvert\ge1-\beta$; TY Thm 1.2 with $s=2\pi\beta$; and
  $K/\varepsilon=\lvert E\rvert/(\delta a^2)$. **One harmless typo** in Step 0: to move the frequency $y$ to $0$ with $\Sigma\mapsto\Sigma-y$, the
  modulation must be $f(x)e^{-2\pi ixy}$, as in the draft, not $f(x)e^{2\pi ixy}$. It does not affect anything.

## P2.3 Issues found

* No gap in the proof of AB3′.
* Minor: the sign typo in Theorem 4, Step 0 (above).
* Dependence (shared by both proofs, stated correctly in both): the only external input is the published TY Theorem 1.1, used for
  arbitrary measurable sets, exactly as its hypothesis (1.1) allows.
* The sharpness half of `constructor_A2.md` is an import. It holds independently of that import, by Theorem B here.

## P2.4 Verdict

**VALID — level 1.** Working only from the original hypotheses, I independently reconstructed a complete proof of AB3′, both
cases, with explicit $A_\eta=8+4e^{\pi-1}/\eta$, plus a self-contained proof that $\pi$ is sharp. It agrees with
`constructor_A2.md` Theorem 3 in mechanism and conclusion: sharp exponential-type Remez inequality from TY by periodization,
Chebyshev level-set enlargement of the exceptional set, and Fourier symmetry for the second case. Its constants are consistent with
the constructor's (theirs are better). Both proofs are conditional only on Tikhonov–Yuditskii, Constr. Approx. 52 (2020),
Theorem 1.1. Both also show that the $\pi/2$ conjectured in the 1993 draft is false.
