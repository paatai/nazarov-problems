# Blind reconstruction (level 1): `nonsmooth-decay` (P134-Q1)

**Role.** Blind reconstructor, **level 1**: I was given only the setting and the claimed conclusions (N1)–(N3).
No lemma statements were given.

**Sources used in Phase 1.**
- Nazarov–Zumbrun, `data/src/P134/main.tex` (arXiv:2203.14862). I used the definition of a weak $L^2_{loc}$ solution, Lemma 2.3 (the energy identity $\frac{d}{dt}\langle Ax,x\rangle=2\langle (Ax)',x\rangle$), and Steps 1–2 of the proof of Theorem 1.3 (used only for context).
- The project paper `paper/backward-uniqueness/main.tex`. I used the Kirszbraun–Valentine reduction (its Theorem 2.1 and Lemma 2.2), and the closed-range decomposition idea of its Proposition 5.1.
- Standard spectral theory of bounded self-adjoint operators.

**Blindness.** Phase 1 below was written and saved before I opened any file in `targets/nonsmooth-decay/` other than this one.

**Scratch.** The numerical checks are in `/tmp/nsd_blind/check.py` and `/tmp/nsd_blind/check_n3.py`. They are not in the repository and are evidence only.

---

# PHASE 1 — independent reconstruction

## Phase 1 summary

| claim | precise version reconstructed (see the theorems below) | tag |
|---|---|---|
| (N1) | $A=\mathrm{diag}(2^{-n})$; for every $\gamma>0$ there are $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}\,\mathcal G\le\gamma$, and a continuous bounded solution with $\|x(t)\|\le Ce^{-t}$. At $t_0=2$ it satisfies $\|x(t_0\pm h)-x(t_0)\|\ge c\,h\sqrt{\log_2(1/h)}$, so it is not Lipschitz at $t_0$ and not differentiable there. | **[proved]** (Theorem 1) |
| (N2)(i) | Same conclusion for every bounded self-adjoint $A$ with non-closed range and $\sigma(A)\cap(0,\infty)\neq\emptyset$, for every $\gamma>0$. The decay rate is $e^{-\delta t}$ with $\delta>0$; we get $\delta\ge 1$, i.e. $\|x\|\le Ce^{-t}$ literally, whenever $\sigma(A)\cap(0,1)\ne\emptyset$. | **[proved]** (Theorem 2(i)); rate caveat in Remark 2.4 |
| (N2)(ii) | Closed range and $\mathrm{Lip}\,\mathcal G\le\gamma<1$: every weak solution agrees a.e. with a locally Lipschitz function on $[0,\infty)$, and with a globally Lipschitz one if it is bounded. "Lipschitz" cannot be upgraded to "differentiable" when $\ker A\ne0$. It fails for $\gamma=1$. | **[proved]** with the hypothesis $\gamma<1$ (Theorem 2(ii), Remark 2.5) |
| (N2)(iii) | $A\le0$, $\mathrm{Lip}\,\mathcal G\le\gamma<1$, $\mathcal G(0)=0$: every weak solution in $L^\infty(0,\infty)$ is $0$ a.e. No decay hypothesis is needed. It fails for $\gamma=1$. | **[proved]** (Theorem 2(iii)) |
| (N3) | $A=\mathrm{diag}(2^{-n})$ (and every $A$ as in (N2)(i)), every $\gamma>0$: there is a bounded, exponentially decaying solution that is not Lipschitz at every point of a dense subset of $[2,3]$. In fact the non-Lipschitz set is residual in $(2,3)$, and it is Lebesgue-null. | **[proved]** (Theorem 3) |

For $\gamma<1$ the three cases in (N2) exhaust all bounded self-adjoint $A$: either the range is closed, or $A\le0$, or the range is not closed and there is positive spectrum.

## 0. Setting and conventions

$\mathbb H$ is a real separable Hilbert space. $A$ is bounded and self-adjoint, with spectral measure $E(\cdot)$. A **weak $L^2_{loc}$ solution** of (1.1) $(Ax)'=-x+\mathcal G(x)$ is a function $x\in L^2_{loc}((0,\infty);\mathbb H)$ with $Ax\in H^1_{loc}((0,\infty);\mathbb H)$, such that (1.1) holds in $L^2_{loc}$ (NZ, §1).

All solutions constructed below are continuous on $[0,\infty)$. "Differentiable/Lipschitz at $t_0$" refers to this continuous representative, which is unique.

For $\ell>0$ and $t_0\ge 2\ell$ put
$$I(t_0,\ell):=[t_0-2\ell,\,t_0-\ell],\qquad I'(t_0,\ell):=[t_0+\ell,\,t_0+2\ell],\qquad \varphi_{t_0,\ell}:=\mathbf 1_{I(t_0,\ell)}-\mathbf 1_{I'(t_0,\ell)} .$$
Let $\rho(u):=e^{-u}-e^{-2u}$. This function is decreasing on $[\ln 2,\infty)$, with $\rho(8/9)=0.2421\ldots$, $\rho(1)=e^{-1}-e^{-2}=0.2325\ldots$ and $\rho(8/7)=0.2172\ldots$. Hence
$$\rho(u)\ \ge\ \tfrac15\quad\text{and}\quad e^{-8/7}\rho(u)\ \ge\ \tfrac1{16}\qquad(u\in[8/9,8/7]).\tag{0.1}$$

## 1. Tools

**Theorem KV (Kirszbraun–Valentine).** Let $S\subseteq\mathbb H$ be nonempty and let $f:S\to\mathbb H$ be $\Lambda$-Lipschitz. Then $f$ has a $\Lambda$-Lipschitz extension $F:\mathbb H\to\mathbb H$ (Kirszbraun 1934; Valentine 1945; Benyamini–Lindenstrauss, Ch. 1). This is used exactly as in the project paper.

**Lemma R (reduction; version for curves that do not reach $0$).** Let $x:[0,\infty)\to\mathbb H$ be continuous with $Ax\in C^1([0,\infty);\mathbb H)$, and put $g:=(Ax)'+x$. Suppose that for some $\Lambda\ge0$:

- (R1) $\|g(s)-g(t)\|\le\Lambda\|x(s)-x(t)\|$ for all $s,t\ge0$;
- (R2) $\|g(t)\|\le\Lambda\|x(t)\|$ for all $t\ge0$.

Then there is $\mathcal G:\mathbb H\to\mathbb H$ with $\mathcal G(0)=0$, $\mathrm{Lip}\,\mathcal G\le\Lambda$ and $\mathcal G(x(t))=g(t)$ for all $t\ge 0$. Consequently $(Ax)'(t)=-x(t)+\mathcal G(x(t))$ for every $t\ge0$, and $x$ is a weak $L^2_{loc}$ solution on $(0,\infty)$.

*Proof.* Let $S:=x([0,\infty))\cup\{0\}$. Set $\mathcal G_0(x(t)):=g(t)$ and $\mathcal G_0(0):=0$.

- $\mathcal G_0$ is well defined: if $x(s)=x(t)$ then $g(s)=g(t)$ by (R1), and if $x(t)=0$ then $g(t)=0$ by (R2).
- $\mathcal G_0$ is $\Lambda$-Lipschitz on $S$ by (R1) and (R2).
- Let $\mathcal G$ be the extension given by Theorem KV.
- $x$ is continuous, hence in $L^2_{loc}$. Since $Ax\in C^1$, $Ax\in H^1_{loc}$ and its weak derivative is the classical one.
- (1.1) holds pointwise, hence in $L^2_{loc}$. $\square$

**Lemma S (one spectral shell, driven by a small time-Lipschitz forcing).** Let $H'\subseteq\mathbb H$ be a closed $A$-invariant subspace, $\ell>0$ and $\varsigma\in\{+1,-1\}$. Suppose that $A':=A|_{H'}$ satisfies $\sigma(A')\subseteq\varsigma\,[\tfrac78\ell,\tfrac98\ell]$. Let $e\in H'$ be a unit vector, $t_0\ge2\ell$ and $a>0$. Put $\varphi:=\varphi_{t_0,\ell}$ and $h(t):=a\int_0^t\varphi$.

Then $h$ is $a$-Lipschitz, $0\le h\le a\ell$, and $h=0$ outside $(t_0-2\ell,t_0+2\ell)$ (because $\int\varphi=0$). Let $B:=|A'|^{-1}$. It is bounded and self-adjoint on $H'$, with $\sigma(B)\subseteq[\tfrac8{9\ell},\tfrac8{7\ell}]$. Define
$$y(t):=\int_0^t e^{-(t-r)B}Be\,h(r)\,dr\ \ (\varsigma=+1),\qquad y(t):=\int_t^\infty e^{-(r-t)B}Be\,h(r)\,dr\ \ (\varsigma=-1).$$
Then:

- **(S1)** $y\in C^1([0,\infty);H')$ and $Ay'(t)=-y(t)+h(t)e$ for every $t\ge0$.
- **(S2)** $\|y(t)\|\le3a\ell$ and $\|-y(t)+h(t)e\|\le4a\ell$ for all $t$.
- **(S3)** Support and decay.
  - If $\varsigma=+1$: $y=0$ on $[0,t_0-2\ell]$, and $\|y(t)\|\le3a\ell\,e^{-8(t-t_0-2\ell)/(9\ell)}$ for $t\ge t_0+2\ell$.
  - If $\varsigma=-1$: $y=0$ on $[t_0+2\ell,\infty)$.
- **(S4)** $\|y'(t_0)\|\ge a/5$, and $\|y(t_0\pm r)-y(t_0)\|\ge ar/16$ for $0<r\le\ell$.
- **(S5)** Scalar case $H'=\mathbb Re$, $Ae=\ell e$: for $t\in[t_0-\ell,t_0+\ell]$, $y'(t)=a\rho(1)e^{-(t-t_0)/\ell}e$. In particular $y'(t_0)=a(e^{-1}-e^{-2})e$, and $\langle y(t_0)-y(t_0-r),e\rangle\ge a(e^{-1}-e^{-2})r$ for $0<r\le\ell$.

*Proof.* $B$ is bounded, so $t\mapsto e^{\pm tB}$ is $C^\infty$ in operator norm, and $\|e^{-\tau B}\|\le e^{-8\tau/(9\ell)}\le1$ for $\tau\ge0$.

*(S1).* For $\varsigma=+1$, write $y(t)=e^{-tB}\int_0^te^{rB}Be\,h(r)\,dr$. This is $C^1$, with $y'=-By+Beh=B(he-y)$. Hence $Ay'=A'B(he-y)=he-y$, because $A'B=I_{H'}$ when $\varsigma=+1$.

For $\varsigma=-1$, write $y(t)=e^{tB}\int_t^{\infty}e^{-rB}Be\,h(r)\,dr$; the integrand vanishes for $r\ge t_0+2\ell$. Then $y'=By-Beh=B(y-he)$. Since $A'=-B^{-1}$, we get $Ay'=-(y-he)=he-y$.

*(S2).* $h$ is Lipschitz and $h(0)=0=h(\infty)$, so we can integrate by parts, using $\frac{d}{dr}e^{-(t-r)B}=Be^{-(t-r)B}$:
$$\varsigma=+1:\ y(t)=h(t)e-\int_0^te^{-(t-r)B}e\,h'(r)\,dr;\qquad \varsigma=-1:\ y(t)=h(t)e+\int_t^\infty e^{-(r-t)B}e\,h'(r)\,dr.\tag{1.1}$$
Hence $\|y(t)\|\le a\ell+\int|h'|=a\ell+2a\ell$, and $\|-y+he\|\le4a\ell$.

*(S3).* $h=0$ on $[0,t_0-2\ell]$ and on $[t_0+2\ell,\infty)$.
- For $\varsigma=+1$ and $t\ge t_1:=t_0+2\ell$: $y(t)=e^{-(t-t_1)B}y(t_1)$.
- For $\varsigma=-1$ and $t\ge t_1$: the integral runs over $r\ge t$, where $h=0$, so $y(t)=0$.

*(S4).* By (S1) and (1.1), $y'(t)=a\,\Phi_t(B)e$ for $\varsigma=+1$ and $y'(t)=-a\,\tilde\Phi_t(B)e$ for $\varsigma=-1$, where for $\beta\in\sigma(B)$
$$\Phi_t(\beta):=\beta\int_0^te^{-(t-r)\beta}\varphi(r)\,dr\ \ (\varsigma=+1),\qquad \tilde\Phi_t(\beta):=-\beta\int_t^\infty e^{-(r-t)\beta}\varphi(r)\,dr\ \ (\varsigma=-1).$$
This identity of the vector integral with the functional calculus comes from pairing with an arbitrary $w\in H'$, using $\langle e^{-\tau B}e,w\rangle=\int e^{-\tau\beta}\,d\mu_{e,w}(\beta)$ and Fubini (the integrand is bounded and the measure is finite).

For $t\in[t_0-\ell,t_0+\ell]$, only $I$ enters $\Phi_t$ and only $I'$ enters $\tilde\Phi_t$, since $I$ lies in the past and $I'$ in the future. A direct integration gives
$$\Phi_t(\beta)=e^{-(t-t_0)\beta}\rho(\ell\beta),\qquad \tilde\Phi_t(\beta)=e^{(t-t_0)\beta}\rho(\ell\beta)\qquad(|t-t_0|\le\ell).$$
Here $\ell\beta\in[8/9,8/7]$, so (0.1) gives:
- $\Phi_{t_0}(\beta)=\tilde\Phi_{t_0}(\beta)=\rho(\ell\beta)\ge\frac15$;
- both functions are $\ge e^{-8/7}\rho(\ell\beta)\ge\frac1{16}$ for $|t-t_0|\le\ell$.

Since $\|e\|=1$, the spectral measure $\mu_e$ is a probability measure on $\sigma(B)$, so $\|\Phi(B)e\|^2=\int|\Phi|^2d\mu_e\ge\inf_{\sigma(B)}|\Phi|^2$. This gives $\|y'(t_0)\|\ge a/5$.

For the increments, $y(t_0+r)-y(t_0)=a\,\Xi(B)e$ with $\Xi(\beta)=\int_{t_0}^{t_0+r}\Phi_s(\beta)\,ds\ge r/16$ (again by Fubini). The same holds for $y(t_0)-y(t_0-r)$ and for $\varsigma=-1$.

*(S5).* Here $\beta=1/\ell$, and the formula above becomes $\rho(1)e^{-(t-t_0)/\ell}$, which is $\ge\rho(1)$ for $t\le t_0$. $\square$

**Lemma P (assembly).** Let $H_0$ be a closed $A$-invariant subspace with $\sigma(A|_{H_0})\subseteq[\alpha,\beta]\subset(0,\infty)$. Let $v\in H_0$ be a unit vector, $B_0:=(A|_{H_0})^{-1}$, $w(t):=e^{-tB_0}v$ and $f(t):=\langle w(t),v\rangle$.

Let $(H_n)_{n\in\mathcal N}$, with $\mathcal N$ countable, be pairwise orthogonal closed $A$-invariant subspaces, orthogonal to $H_0$. Each $H_n$ satisfies the hypotheses of Lemma S with data $(\ell_n,\varsigma_n,e_n,t_n,a_n)$. Let $h_n,y_n$ be as in Lemma S. Fix $\gamma>0$ and $T>0$, and assume:

- (P1) $\sum_n a_n^2\ell_n^2<\infty$;
- (P2) $\sum_n\big(h_n(t)-h_n(s)\big)^2\le L^2(t-s)^2$ for all $s,t\ge0$;
- (P3) $2\ell_n\le t_n$ and $t_n+2\ell_n\le T$ for all $n$;
- (P4) $L\le\gamma\kappa$, where $\kappa:=\beta^{-1}e^{-T/\alpha}$.

Put $x(t):=w(t)+\sum_ny_n(t)$ and $g(t):=\sum_nh_n(t)e_n$. Then:

1. $x\in C([0,\infty);\mathbb H)\cap L^\infty$ and $Ax\in C^1$, with $(Ax)'=-x+g$.
2. There is $\mathcal G$ with $\mathcal G(0)=0$, $\mathrm{Lip}\,\mathcal G\le\gamma$ and $\mathcal G(x(t))=g(t)$. So $x$ is a weak $L^2_{loc}$ solution and (1.1) holds at every $t\ge0$.
3. $\|x(t)\|\le Ce^{-\delta t}$, where $\delta:=\min\{1/\beta,\ 8/(9\ell_{\max})\}$ and $\ell_{\max}:=\sup_n\ell_n\le T/2$.

*Proof.*

*Regularity.* The $y_n(t)$ are pairwise orthogonal, with $\|y_n(t)\|\le3a_n\ell_n$ and $\|-y_n+h_ne_n\|\le4a_n\ell_n$ by (S2). By (P1) the series $\sum y_n$, $\sum Ay_n$ and $\sum(-y_n+h_ne_n)$ converge uniformly in $t$. Therefore $x$ is continuous and bounded. Moreover $Ax=Aw+\sum Ay_n$ is $C^1$, with derivative $-w+\sum(-y_n+h_ne_n)=-x+g$: the termwise derivatives converge uniformly, and $(Aw)'=-AB_0w=-w$.

*Chord bounds.* Since $y_n\perp v$, we have $\|x(s)-x(t)\|\ge|f(s)-f(t)|$ and $\|x(t)\|\ge f(t)$.

$f(t)=\int e^{-tb}\,d\mu_v(b)$ with $\mathrm{supp}\,\mu_v\subseteq\sigma(B_0)\subseteq[1/\beta,1/\alpha]$. So $f>0$, and $-f'(r)\ge\beta^{-1}e^{-r/\alpha}\ge\kappa$ for $r\le T$.

By (P3), $h_n=0$ on $[T,\infty)$, so $g(t)=g(t\wedge T)$. Let $s<t$.
- If $s\ge T$, then $g(s)=g(t)=0$.
- Otherwise, by (P2) and (P4),
$$\|g(s)-g(t)\|=\|g(s)-g(t\wedge T)\|\le L(t\wedge T-s)\le\gamma\big(f(s)-f(t\wedge T)\big)\le\gamma\big(f(s)-f(t)\big)\le\gamma\|x(s)-x(t)\|.$$

Similarly $\|g(s)\|=\|g(s)-g(T)\|\le\gamma(f(s)-f(T))_+\le\gamma f(s)\le\gamma\|x(s)\|$. So (R1) and (R2) hold with $\Lambda=\gamma$, and Lemma R gives $\mathcal G$.

*Decay.* For $t\ge T$:
- $\|w(t)\|\le e^{-t/\beta}$;
- for the shells with $\varsigma_n=+1$, (S3) and $t_n+2\ell_n\le T$ give $\|y_n(t)\|\le3a_n\ell_ne^{-8(t-T)/(9\ell_{\max})}$;
- for the shells with $\varsigma_n=-1$, $y_n(t)=0$.

Summing the orthogonal pieces gives the bound. $\square$

## 2. Claim (N1)

**Theorem 1 [proved].** Let $\mathbb H=\ell^2(\mathbb N_0)$ and $Ae_n=2^{-n}e_n$. Let $\gamma>0$ and put $a:=\gamma e^{-3}$. There are $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}\,\mathcal G\le\gamma$, and a solution $x\in C([0,\infty);\ell^2)$ with $Ax\in C^1$ and $(Ax)'=-x+\mathcal G(x)$ at every $t\ge0$, such that:

1. $\|x(t)\|\le Ce^{-t}$ for all $t\ge0$;
2. for $0<h\le\frac12$, with $\rho(1)=e^{-1}-e^{-2}$:
$$\|x(2)-x(2-h)\|\ge a\rho(1)\,h\,\sqrt{\lfloor\log_2(1/h)\rfloor},\qquad \|x(2+h)-x(2)\|\ge e^{-1}a\rho(1)\,h\,\sqrt{\lfloor\log_2(1/h)\rfloor}.$$

In particular $x$ is not Lipschitz at $t_0=2$, even pointwise, and not differentiable there. Also $x\in H^1(0,\infty;\ell^2)$, consistent with NZ Steps 1–2 for Lipschitz $\mathcal G$ with $\gamma<1$.

*Construction.* Apply Lemma P with the following data:
- $H_0=\mathbb Re_0$, $v=e_0$, $\alpha=\beta=1$, so $w(t)=e^{-t}e_0$ and $f(t)=e^{-t}$;
- $H_n=\mathbb Re_n$ for $n\ge1$, with $\varsigma_n=+1$, $\ell_n=2^{-n}$ and spectrum $\{\ell_n\}\subset[\frac78\ell_n,\frac98\ell_n]$;
- $t_n=2$, $a_n=a$ and $T=3$.

Explicitly, $x(t)=e^{-t}e_0+\sum_{n\ge1}y_n(t)e_n$, where $y_n(t)=2^n\int_0^te^{-2^n(t-r)}h_n(r)\,dr$, $h_n=a\int_0^t\varphi_{2,2^{-n}}$ and $g=\sum_nh_ne_n$.

*Hypotheses of Lemma P.*
- (P1): $\sum a^2 4^{-n}<\infty$.
- (P3): $t_n-2\ell_n=2-2^{1-n}\ge1$ and $t_n+2\ell_n\le3$.
- (P2) with $L=a$: the intervals $I_n=[2-2^{1-n},2-2^{-n}]$ ($n\ge1$) tile $[1,2)$, and the $I'_n$ tile $(2,3]$. So the supports of the $\varphi_n$ are pairwise disjoint up to endpoints. For $s<t$, using $\sum b_n^2\le(\sum b_n)^2$ for $b_n\ge0$,
$$\textstyle\sum_n(h_n(t)-h_n(s))^2=a^2\sum_n\big(\int_s^t\varphi_n\big)^2\le a^2\big(\sum_n\int_s^t|\varphi_n|\big)^2\le a^2(t-s)^2 .$$
- (P4): $\kappa=e^{-3}$, so $L=a=\gamma\kappa$.

Lemma P gives $\mathcal G$, the regularity, and decay with $\delta=\min\{1,\ 8/(9\cdot\frac12)\}=1$.

*Non-Lipschitz at $t_0=2$.* By (S5), for every $n$ with $2^{-n}\ge h$ we have $|\langle x(2)-x(2-h),e_n\rangle|\ge a\rho(1)h$. On the right side, $y_n'(t)=a\rho(1)e^{-(t-2)/\ell_n}\ge a\rho(1)e^{-1}$ on $[2,2+\ell_n]$, so $\langle x(2+h)-x(2),e_n\rangle\ge e^{-1}a\rho(1)h$ for $h\le\ell_n$. There are $\lfloor\log_2(1/h)\rfloor$ such $n$, which proves item 2.

Non-differentiability also follows directly. If $x'(2)$ existed in $\ell^2$, then $\langle x'(2),e_n\rangle=y_n'(2)=a(e^{-1}-e^{-2})$ for every $n\ge1$, which is not square-summable.

*$H^1$.* $y_n'=a(K_n*\varphi_n)$ with $K_n(u)=2^ne^{-2^nu}\mathbf 1_{u>0}$ and $\|K_n\|_{L^1}=1$. By Young's inequality, $\|y_n'\|_{L^2}\le a\|\varphi_n\|_{L^2}=a(2\ell_n)^{1/2}$, and $\sum_n2a^2\ell_n<\infty$. $\square$

**Remark 1.1 (other indexing).** If $\ell^2$ is indexed from $n=1$, use $e_1$ (eigenvalue $\frac12$) as $H_0$ and $n\ge2$ for the shells, with $t_0=2$, $T=\frac52$ and $a=2\gamma e^{-5}$. The decay is then $e^{-2t}\le e^{-t}$.

**Remark 1.2 (mechanism).** The forcing $g$ is Lipschitz in time with a tiny constant. That is what the chord condition allows against the monotone "radial" coordinate $\langle x,e_0\rangle=e^{-t}$. The solution map $g\mapsto x$, $x'=(A\frac{d}{dt}+I)^{-1}g'$, is not bounded on $L^\infty$. The windows $I_n$ shrink dyadically towards $t_0$, and each mode responds on its own time scale $\ell_n$. So at $t_0$, every mode $n\ge1$ has velocity $a\rho(1)$, an $\ell^\infty$ vector that is not in $\ell^2$. The modulus at $t_0$ is exactly of order $h\sqrt{\log(1/h)}$.

## 3. Claim (N2)

**Theorem 2.** Let $A$ be bounded and self-adjoint.

- **(i) [proved].** Suppose $\mathrm{ran}\,A$ is not closed and $\sigma(A)\cap(0,\infty)\ne\emptyset$. Then for every $\gamma>0$ there are $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}\,\mathcal G\le\gamma$, a continuous bounded solution $x$ (with $Ax\in C^1$ and (1.1) holding everywhere), a time $t_0>0$, and constants $c_0,\delta>0$, such that:
  - $\|x(t)\|\le Ce^{-\delta t}$;
  - $\|x(t_0\pm r)-x(t_0)\|\ge c_0r\sqrt{\#\{n:\ell_n\ge r\}}$, where $\ell_n\downarrow0$ is the sequence chosen in the proof.

  Hence $x$ is not Lipschitz, and not differentiable, at $t_0$. One can take $\delta=8/(9\lambda_*)$ for any $\lambda_*\in\sigma(A)\cap(0,\infty)$. More precisely, $\delta=1/((1+\epsilon)\lambda_*)$ for any $\epsilon\in(0,\frac18]$, replacing $\frac78,\frac98$ by $1\mp\epsilon$ in $J_0$ below. In particular $\|x(t)\|\le Ce^{-t}$ if $\sigma(A)\cap(0,1)\neq\emptyset$.
- **(ii) [proved, needs $\gamma<1$].** Suppose $\mathrm{ran}\,A$ is closed and $\mathrm{Lip}\,\mathcal G\le\gamma<1$. Then every weak $L^2_{loc}$ solution coincides a.e. with a function $\tilde x$ that is locally Lipschitz on $[0,\infty)$. If $x\in L^\infty(0,\infty)$, then $\tilde x$ is globally Lipschitz on $[0,\infty)$. The $\mathrm{ran}\,A$-component of $\tilde x$ is $C^1$. If $A$ is boundedly invertible, $\tilde x\in C^1$.
- **(iii) [proved].** Suppose $A\le0$, $\mathrm{Lip}\,\mathcal G\le\gamma<1$ and $\mathcal G(0)=0$. Then every weak $L^2_{loc}$ solution $x\in L^\infty(0,\infty)$ satisfies $x=0$ a.e. on $(0,\infty)$. No decay assumption is needed.

*Proof of (i).*

*Spectral facts.* For self-adjoint $A$, $\mathrm{ran}\,A$ is closed iff there is $\eta>0$ with $\sigma(A)\cap(-\eta,\eta)\subseteq\{0\}$.
- ($\Leftarrow$) On $(\ker A)^\perp=\mathrm{ran}\,E(\sigma(A)\setminus\{0\})$ we have $\|Ax\|\ge\eta\|x\|$.
- ($\Rightarrow$) $A:(\ker A)^\perp\to\mathrm{ran}\,A=(\ker A)^\perp$ is a bounded bijection, so it is bounded below by the open mapping theorem.

So non-closed range means that $0$ is an accumulation point of $\sigma(A)\setminus\{0\}$.

*Choice of shells.* Fix $\lambda_*\in\sigma(A)\cap(0,\infty)$. Choose nonzero $\lambda_n\in\sigma(A)$ ($n\ge1$) with $|\lambda_1|<\lambda_*/4$ and $|\lambda_{n+1}|\le|\lambda_n|/4$. Set $\ell_n:=|\lambda_n|$, $\varsigma_n:=\mathrm{sgn}\,\lambda_n$, and
$$J_n:=(\lambda_n-\ell_n/8,\ \lambda_n+\ell_n/8),\qquad J_0:=(\tfrac78\lambda_*,\tfrac98\lambda_*).$$
- These open sets are pairwise disjoint. For $m>n$, $\frac98\ell_m\le\frac9{32}\ell_n<\frac78\ell_n$, and $\frac98\ell_1<\frac9{32}\lambda_*<\frac78\lambda_*$.
- $H_n:=\mathrm{ran}\,E(J_n)\ne\{0\}$, because an open neighbourhood of a spectral point has nonzero spectral projection.
- The $H_n$ are pairwise orthogonal and $A$-invariant, and $\sigma(A|_{H_n})\subseteq\overline{J_n}\subseteq\varsigma_n[\frac78\ell_n,\frac98\ell_n]$.

*Data for Lemma P.* Pick unit vectors $e_n\in H_n$ and $v\in H_0$. Take:
- $\alpha=\frac78\lambda_*$ and $\beta=\frac98\lambda_*$;
- $t_n:=t_0:=4\ell_1$, so all supports lie in $[2\ell_1,6\ell_1]$, and $T:=6\ell_1$;
- $a_n:=a:=\gamma\kappa$ with $\kappa=\beta^{-1}e^{-T/\alpha}$.

*Hypotheses.*
- (P1): $\sum_n\ell_n^2<\infty$.
- (P3): holds by the choice of $t_0$ and $T$.
- (P2) with $L=a$: for $m>n$, $2\ell_m\le\ell_n/2$. So $I(t_0,\ell_m)\subset(t_0-\ell_n,t_0)$ is disjoint from $I(t_0,\ell_n)$, and likewise for $I'$. Then the computation of Theorem 1 applies.

Lemma P gives $\mathcal G$, the regularity, and decay with $\delta=\min\{8/(9\lambda_*),8/(9\ell_1)\}=8/(9\lambda_*)$.

*Singularity at $t_0$.* Let $P_n:=E(J_n)$. Then $P_nx(t)=y_n(t)$. By (S4), $\|y_n'(t_0)\|\ge a/5$ for every $n$. So $x'(t_0)$ cannot exist: it would satisfy $\sum_n\|P_nx'(t_0)\|^2\le\|x'(t_0)\|^2$. Also by (S4), $\|x(t_0\pm r)-x(t_0)\|^2\ge\sum_{n:\ell_n\ge r}(ar/16)^2$, which gives the bound with $c_0=a/16$. $\square$

*Proof of (ii).* Let $\mathcal K:=\ker A$ and $\mathcal R:=\mathcal K^\perp=\mathrm{ran}\,A$ (closed), and let $A_{\mathcal R}:=A|_{\mathcal R}$. It is bounded and invertible, with bounded inverse.

1. Write $u:=P_{\mathcal R}x$ and $v:=P_{\mathcal K}x$. Since $Ax=A_{\mathcal R}u$, we have $u=A_{\mathcal R}^{-1}Ax\in H^1_{loc}((0,\infty);\mathcal R)$.
2. $P_{\mathcal K}A=0$, so $P_{\mathcal K}$ applied to (1.1) gives $v=P_{\mathcal K}\mathcal G(u+v)$ a.e.
3. For fixed $u$, the map $v\mapsto P_{\mathcal K}\mathcal G(u+v)$ is a $\gamma$-contraction of $\mathcal K$. Let $\psi(u)$ be its fixed point. Then $\mathrm{Lip}\,\psi\le\gamma/(1-\gamma)$, and $v=\psi(u)$ a.e.
4. $P_{\mathcal R}$ applied to (1.1) gives $u'=\Phi(u):=A_{\mathcal R}^{-1}\big(-u+P_{\mathcal R}\mathcal G(u+\psi(u))\big)$ a.e. Here $\Phi$ is globally Lipschitz, with $\mathrm{Lip}\,\Phi\le\|A_{\mathcal R}^{-1}\|/(1-\gamma)$.
5. The absolutely continuous representative of $u$ satisfies $u(t)-u(s)=\int_s^t\Phi(u)$. So it is $C^1$ on $(0,\infty)$, and it is the restriction of the global solution of the Lipschitz ODE. Hence it is $C^1$ on $[0,\infty)$, and locally Lipschitz there.
6. $\tilde x:=u+\psi(u)=x$ a.e., and $\|\tilde x(t)-\tilde x(s)\|\le(1-\gamma)^{-1}\|u(t)-u(s)\|$.
7. If $x\in L^\infty$, then $\|u\|\le\|x\|_\infty$ everywhere by continuity. So $\|u'\|\le\|\Phi(0)\|+\mathrm{Lip}\,\Phi\,\|x\|_\infty$, and $\tilde x$ is globally Lipschitz.
8. If $\mathcal K=0$, then $\tilde x=u\in C^1$. $\square$

*Proof of (iii).* By NZ Lemma 2.3, which uses only that $A$ is bounded self-adjoint, $x\in L^2_{loc}$ and $Ax\in H^1_{loc}$, the function $\mathcal E:=\langle Ax,x\rangle$ has an absolutely continuous representative. Since $\|\mathcal G(x)\|=\|\mathcal G(x)-\mathcal G(0)\|\le\gamma\|x\|$,
$$\mathcal E'=2\langle(Ax)',x\rangle=-2\|x\|^2+2\langle\mathcal G(x),x\rangle\le-2(1-\gamma)\|x\|^2\quad\text{a.e.}$$
- If $A=0$, then $x=\mathcal G(x)$ a.e., so $\|x\|\le\gamma\|x\|$ and $x=0$.
- Otherwise $A\le0$ gives $\mathcal E\le0$ and $\|x\|^2\ge|\mathcal E|/\|A\|=-\mathcal E/\|A\|$. Put $b:=2(1-\gamma)/\|A\|>0$. Then $\mathcal E'\le b\,\mathcal E$, so $(e^{-bt}\mathcal E)'\le0$ and $\mathcal E(t)\le e^{b(t-s)}\mathcal E(s)$ for $t\ge s$.
- If $\mathcal E(s)<0$ for some $s$, then $\mathcal E(t)\to-\infty$. This contradicts $|\mathcal E|\le\|A\|\,\|x\|_\infty^2$, which holds a.e. and hence everywhere by continuity.
- So $\mathcal E\equiv0$, hence $\mathcal E'=0$, and $0\le-2(1-\gamma)\|x\|^2$ a.e. gives $x=0$ a.e. $\square$

**Remark 2.4 (on "the same holds" in (N2)(i)).** The construction gives exponential decay with rate up to $1/\lambda$ for $\lambda$ in the positive spectrum. If one wants exactly $\|x(t)\|\le Ce^{-t}$ for every such $A$, the construction gives this only when $\sigma(A)\cap(0,1)\ne\emptyset$.

The radial coordinate could decay faster by using some forcing. Taking $g_r=(I-bA)w$ with $w=e^{-bt}v$ costs $\|I-bA\|_{H_0}\le\gamma'$, which allows rates up to $\approx(1+\gamma)/\lambda_*$. I did not try to obtain the rate $1$ for every $A$. For instance, for $A=\lambda_*\oplus(-\mathrm{diag}\,2^{-n})$ with $\lambda_*>1+\gamma$ this is unclear to me. It does not affect the qualitative claim.

**Remark 2.5 (sharpness of (ii) and (iii)).**
- (a) $\gamma<1$ is needed in both. Take $A=0$, which has closed range and is $\le0$, and $\mathcal G=\mathrm{Id}$, which has Lipschitz constant $1$. Then every $x\in L^2_{loc}$ is a weak solution. For instance $x(t)=e^{-t}v$ is bounded, decaying and nonzero, and arbitrary bounded measurable $x$ need not be Lipschitz.
- (b) In (ii), "Lipschitz" cannot be replaced by "differentiable" when $\ker A\neq0$. On $\mathbb R^2$, let $A=\mathrm{diag}(1,0)$, which has closed range, and $\mathcal G(u,v):=(0,\gamma(|u-a_0|-a_0))$ with $a_0>0$. This $\mathcal G$ has $\mathcal G(0)=0$ and $\mathrm{Lip}\le\gamma$. The bounded decaying solution $u=2a_0e^{-t}$, $v=\gamma(|u-a_0|-a_0)$ has a corner at $t=\ln2$. The same works in $\ell^2$ with $A=\mathrm{diag}(1,0,0,\dots)$.
- (c) For $\gamma<1$, (i)–(iii) cover every $A$. If the range is not closed and $A\not\le0$, then $\sigma(A)\cap(0,\infty)\neq\emptyset$.

## 4. Claim (N3)

**Theorem 3 [proved].** Let $A=\mathrm{diag}(2^{-n})_{n\ge0}$ on $\ell^2(\mathbb N_0)$ and $\gamma>0$. There are $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}\,\mathcal G\le\gamma$, and a continuous solution $x$ with $\|x(t)\|\le Ce^{-t}$ and $x\in H^1(0,\infty;\ell^2)$, such that for every $\tau$ in a countable dense subset $Q$ of $[2,3]$:
$$\limsup_{h\to0}\|x(\tau+h)-x(\tau)\|/|h|=\infty .$$
Consequently the set $\mathcal L_\infty$ of non-Lipschitz times is a dense $G_\delta$ in $(2,3)$: it is residual and uncountable. $x$ is not differentiable at any point of $\mathcal L_\infty$. Since $x\in H^1$, $\mathcal L_\infty$ is Lebesgue-null.

The same holds for every $A$ as in Theorem 2(i), by combining its shells with the partition below.

*Construction.*
- Let $(\tau_k)_{k\ge1}$ enumerate $Q:=\mathbb Q\cap[2,3]$.
- Partition $\{n\ge1\}=\bigsqcup_{k\ge1}N_k$ with $N_k:=\{n:\nu_2(n)=k-1\}$; each $N_k$ is infinite.
- For $n\in N_k$ use Lemma S in the scalar shell $\mathbb Re_n$ with $\ell_n=2^{-n}$, centre $t_n=\tau_k$ and amplitude $a_n=a2^{-k}$, where $a:=\gamma e^{-4}$.
- In Lemma P take $H_0=\mathbb Re_0$, $\alpha=\beta=1$ and $T=4$, so $\kappa=e^{-4}$.

*Hypotheses of Lemma P.*
- (P1): $\sum_na_n^2\ell_n^2\le a^2\sum4^{-n}<\infty$.
- (P3): $\tau_k-2\ell_n\ge1$ and $\tau_k+2\ell_n\le4$.
- (P2) with $L=a/\sqrt3\le\gamma\kappa$: for fixed $k$ the supports of $\varphi_n$, $n\in N_k$, are pairwise disjoint. They have the common centre $\tau_k$ and the scales $\ell_n$ are distinct powers of $2$. Hence
$$\textstyle\sum_n(h_n(t)-h_n(s))^2=\sum_k a^24^{-k}\sum_{n\in N_k}\big(\int_s^t\varphi_n\big)^2\le\sum_ka^24^{-k}(t-s)^2=\tfrac{a^2}3(t-s)^2.$$

Lemma P gives $\mathcal G$, the regularity, and the decay $e^{-t}$.

*Singular times.* Fix $k$. Each mode $n\in N_k$ is driven only by $\varphi_{\tau_k,\ell_n}$. So (S5) gives $|\langle x(\tau_k)-x(\tau_k-h),e_n\rangle|\ge a2^{-k}\rho(1)h$ whenever $2^{-n}\ge h$. The number of such $n\in N_k$ tends to $\infty$ as $h\to0$, which proves the $\limsup$ claim.

*$G_\delta$.* $\mathcal L_\infty=\bigcap_{M\ge1}U_M$, where $U_M:=\bigcup_{0<|h|<1/M}\{t:\|x(t+h)-x(t)\|>M|h|\}$ is open because $x$ is continuous. Each $U_M\supseteq Q$, so each $U_M\cap(2,3)$ is open and dense, and Baire applies.

*$H^1$.* As in Theorem 1, $\sum_n\|y_n'\|_{L^2}^2\le\sum_n2a_n^2\ell_n<\infty$. $\square$

## 5. Numerical sanity checks (evidence only, not proof)

These use 40-digit `mpmath` and the closed forms of $y_n$ (piecewise exponentials), with $\gamma=1$.

- **Theorem 1**, truncated to $40$ modes. Also the negative-shell variant $A=\mathrm{diag}(1,-2^{-n})$, which uses anti-causal $y_n$.
  - ODE residual $\le5\cdot10^{-27}$ (relative).
  - Chord ratio $\max\|g(s)-g(t)\|/\|x(s)-x(t)\|$ over about $45\,000$ pairs, including pairs clustered at $t_0$ down to scale $2^{-20}$: $0.830$ for the positive shells and $0.928$ for the negative shells, both $\le\gamma=1$.
  - $\max\|g\|/\|x\|\le0.30$.
  - $y_n'(t_0)/(c\rho(1))=\pm1.0$ for $n=1,5,10,20,30$.
  - The high-mode difference quotient at $t_0$ exceeds $a\rho(1)\sqrt{\lfloor\log_2(1/h)\rfloor}$ for $h=10^{-2},\dots,10^{-10}$, and grows like $\sqrt{\log}$.
- **Theorem 3**, 5 singular times and modes $n\le48$.
  - Chord ratio $0.203\le1$.
  - The high-mode quotient grows at the singular times with many active modes. With this truncation, the growth is not visible for the times with only 2–6 modes, which is expected.

## 6. Remarks

- Context: for $\mathrm{Lip}\,\mathcal G\le\gamma<1$ and $\mathcal G(0)=0$, NZ Steps 1–2 use only the Lipschitz bound. So every bounded weak solution lies in $H^1(t,\infty)$ for all $t>0$, and decays exponentially. Theorems 1 and 3 show that this $H^1_{loc}$ regularity cannot be improved to $W^{1,\infty}_{loc}$, nor to everywhere-differentiability. The singular set can be residual, but it is always null.
- The Kirszbraun extensions carry no smoothness. These constructions say nothing about $\mathcal G\in C^1$ with $\sup\|D\mathcal G\|<1$. For such $\mathcal G$, NZ's Remark 1.4 asserts only $H^1_{loc}/C^0$. Whether Lipschitz regularity of solutions holds there is not addressed here.
- No part of the argument needs $A$ injective, positive or compact. The lacunary ratio $2$ of $\mathrm{diag}(2^{-n})$ is exactly what makes the dyadic windows $I(t_0,2^{-n})$ disjoint. Any ratio $\le\frac14$, or $\le\frac12$ in the scalar case, works.

---

# PHASE 2 — comparison with `constructor_A.md`

(appended below after Phase 1 was saved)
