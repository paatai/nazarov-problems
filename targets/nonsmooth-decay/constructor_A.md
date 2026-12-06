# Constructor A — nonsmooth-decay (P134-Q1, Lipschitz version)

Mechanism A: **clock + dyadic forcing shells + Kirszbraun–Valentine.** Written incrementally; tags [proved], [conditional on X],
[numerical], [failed]. "Proved" below means: complete proof written here. Audited by `audit_hostile.md` (hostile audit, no fatal
error) and `blind_reconstruction.md` (blind check of Theorems 1–3, Prop. 5, Lemma 5.2, Cor. 6); the audit's fixes F1–F6 are applied.
Verification status: NOTE.md §7.

## 0. Summary of results

Equation (1.1) $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ on a real separable Hilbert space $\mathbb H$, $A$ bounded self-adjoint, weak
$L^2_{loc}$ solutions as in NZ. Hypothesis (H$_\gamma$): $\mathcal G(0)=0$, $\|\mathcal G(u)-\mathcal G(v)\|\le\gamma\|u-v\|$.

- **Theorem 1** [proved, §2]. $A=\mathrm{diag}(2^{-n})_{n\ge0}$ on $\ell^2$ (positive, compact, injective, not boundedly invertible).
  For all $\gamma,\varepsilon>0$ there are $\mathcal G$ with (H$_\gamma$) and an explicit solution $x$ with
  $\|x(t)\|\le\varepsilon e^{-t}$ $(t\ge0)$, $x\in C^\infty([0,1)\cup(1,\infty))$, $(Ax)'=-x+\mathcal G(x)$ at every $t\ge0$, and
  $\|x(1\pm h)-x(1)\|\ge c\,h\sqrt{\lfloor\log_2(1/h)\rfloor}$ $(0<h\le\frac12)$, $\|x'(t)\|\to\infty$ as $t\to1$.
  So $x$ is **not differentiable at $t=1$, not Lipschitz on any neighbourhood of $1$, not $C^1$**, although $x'\in L^p_{loc}$ for
  every $p<\infty$ (consistent with NZ's $H^1_{loc}$ theorem). The linear prototype of the mechanism is PZ1, Example 4.7 (§2.2).
- **Theorem 2** [proved, §3]. The same holds for every bounded self-adjoint $A$ with non-closed range and
  $\sigma(A)\cap(0,\infty)\ne\emptyset$ (e.g. every injective, not boundedly invertible $A$ with some positive spectrum, including the
  indefinite kinetic multiplier $\xi_1/(1+|\xi|^2)^{1/2}$).
- **Theorem 3** [proved, §4]. Dense version: for $A=\mathrm{diag}(2^{-n})$ a solution that is non-differentiable at every point of a
  dense subset of $(1,2)$, hence Lipschitz (and $C^1$) on no subinterval of $(1,2)$; it is differentiable a.e. (as every $H^1_{loc}$ curve).
  By Baire, its non-Lipschitz set is a dense $G_\delta$ in $(1,2)$, hence residual and uncountable (Remark 4.1 [proved]; argument of
  the blind reconstruction, D1).
- **Proposition 5** [proved, §5]. Closed range, $\mathrm{Lip}(\mathcal G)<1$ $\Rightarrow$ every bounded weak solution is (a.e. equal
  to) a Lipschitz function on $(0,\infty)$; boundedly invertible $\Rightarrow C^{1,1}$. **Lemma 5.2** [proved]: $A\le0$ $\Rightarrow$ the
  only bounded solution is $0$. **Examples 5.1** [proved]: not $C^2$ with $A=I$ (embeddable into any $A$); not $C^1$ when $\ker A\neq0$.
  **Corollary 6** (characterisation) [proved]: for $\sigma(A)\cap(0,\infty)\neq\emptyset$, "all bounded solutions locally Lipschitz,
  for some/all small $\gamma$" $\iff$ $\mathrm{Ran}\,A$ closed; for injective $A$, "all $C^1$" $\iff$ $A$ boundedly invertible.
- **Theorem 7** [proved modulo BCP, the vector-valued Calderón–Zygmund theorem of Benedek–Calderón–Panzone, §6]. For each
  $p\in(2,\infty)$ there is $\gamma_p>0$, independent of $A$, such that under (H$_\gamma$), $\gamma\le\gamma_p$, every bounded weak
  solution has $x'\in L^p((\delta,\infty);\mathbb H)$ for all $\delta>0$ (so $x\in C^{0,1-1/p}_{loc}$); $\gamma_p\gtrsim1/p$. The
  input Lemma 6.1 (uniform $L^p$ bound for $(i\omega A+I)^{-1}$) is known (PZ1 §4; Pogan–Zumbrun arXiv:1701.04443; Zumbrun
  arXiv:1612.06489; NZ §5).
- **Theorem 9** [proved, §8]. For $A=\mathrm{diag}(2^{-n})$ and each $\gamma\in(0,1]$: a bounded decaying solution with
  $\|x'(t)\|\ge c|t-1|^{-\beta}$, $\beta\ge c_*\gamma^2$, $c_*=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$; so $x'\notin L^p_{loc}$ for
  $p\ge1/(c_*\gamma^2)$.
  **Corollary 10** [proved modulo BCP]: the optimal threshold satisfies $c/p\le\gamma_p^{\rm opt}\le\min\{1,(c_*p)^{-1/2}\}\le
  c_*^{-1/2}p^{-1/2}$ for all $p>2$ (so $C=c_*^{-1/2}\approx388$).
- Remark 8 [proved; $C^{1,1}$ part sketched, §7]: the spiral of `paper/backward-uniqueness` (Theorem `thm:main`) is $C^{1,1}$ but
  not $C^2$.
- §9: $C^1$ nonlinearities and open problems. Lemma 9.1 [proved] shows the forcing of Theorem 1 is $o(1)$-Lipschitz along the
  trajectory near the singular point; Lemma 9.2 [proved; argument of `audit_hostile.md` §3.9] shows the data form a $C^1$ Whitney
  jet. With the $C^1$ Whitney extension theorem of Johanis–Zajíček (J. Funct. Anal. 289 (2025), no. 9, 111061, Thm 34) this gives
  **Theorem 1 with $\mathcal G\in C^1$, $\sup\|D\mathcal G\|\le\gamma$** (Corollary 9.3) [audit claim, under independent blind check].

**Scope** (hostile audit, §1). These results answer the Lipschitz reformulation of P134-Q1 fixed in NOTE.md §2. They do not answer
NZ l. 1782 literally, which asks for "$L^\infty$ decaying solutions of (1.1) that are not small in $H^1$": NZ's equation carries
hypothesis (1.2), under which NZ Theorem 1.3 makes every bounded solution $C^\infty$; Theorem 1's solution lies in $H^1((0,\infty))$
with norm $O(\varepsilon)$; and in the Lipschitz class "small" has no meaning, since (H$_\gamma$) is invariant under $x\mapsto\lambda x$,
$\mathcal G\mapsto\lambda\mathcal G(\cdot/\lambda)$. The literal question is out of scope ((O4) in §9). What the results show is that NZ's
regularity mechanism needs smoothness of $\mathcal G$: Lipschitz is not enough (and, by Corollary 9.3, if confirmed, neither is $C^1$).

## 1. Conventions and the reduction lemma

$\mathbb H$ is real (complex spaces: use $\mathrm{Re}\langle\cdot,\cdot\rangle$). For a curve $x$ with $Ax\in C^1$ put $g:=(Ax)'+x$.

**Theorem KV (Kirszbraun–Valentine).** If $S\subseteq\mathbb H$ is nonempty and $f:S\to\mathbb H$ satisfies
$\|f(u)-f(v)\|\le\Lambda\|u-v\|$ on $S$, then $f$ has an extension $F:\mathbb H\to\mathbb H$ with the same constant. (Kirszbraun 1934,
Valentine, Amer. J. Math. 67 (1945); see Benyamini–Lindenstrauss, Vol. 1, Ch. 1.) No regularity of $S$ is needed.

**Lemma R (reduction, decaying version)** [proved]. Let $A$ be bounded, $x\in C([0,\infty);\mathbb H)$ with $Ax\in C^1([0,\infty);\mathbb H)$,
$g:=(Ax)'+x$, and suppose $x(t)\to0$, $g(t)\to0$ as $t\to\infty$ and, for some $\Lambda\ge0$,
$$\|g(s)-g(t)\|\le\Lambda\|x(s)-x(t)\|\qquad(s,t\ge0).\tag{1.1}$$
Then there is $\mathcal G:\mathbb H\to\mathbb H$ with $\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\Lambda$, $\mathcal G(x(t))=g(t)$ for all $t\ge0$;
hence $(Ax)'(t)=-x(t)+\mathcal G(x(t))$ for every $t\ge0$, and $x$ (and $0$) are weak $L^2_{loc}$ solutions of (1.1) on $(0,\infty)$.

*Proof.* Letting $t\to\infty$ in (1.1) gives $\|g(s)\|\le\Lambda\|x(s)\|$ for all $s$. Let $S:=x([0,\infty))\cup\{0\}$ and define
$f(x(t)):=g(t)$, $f(0):=0$. This is well defined: if $x(s)=x(t)$ then $g(s)=g(t)$ by (1.1), and if $x(s)=0$ then $g(s)=0$. By (1.1)
and the bound just proved, $f$ is $\Lambda$-Lipschitz on $S$. Let $\mathcal G$ be the extension given by Theorem KV. Then
$(Ax)'=g-x=\mathcal G(x)-x$ at every $t$. Since $x$ is continuous, $x\in L^2_{loc}$; since $Ax\in C^1$, its distributional derivative on
$(0,\infty)$ is the classical one (integrate by parts against test functions), so $Ax\in H^1_{loc}$ and the equation holds in
$L^2_{loc}$. The zero function is a solution because $\mathcal G(0)=0$. $\square$

(Conversely, (1.1) is necessary for $x$ to be a solution for some $\Lambda$-Lipschitz $\mathcal G$; this is the characterisation of
`paper/backward-uniqueness`, Lemma `lem:reduction` (§2 there), stated for curves vanishing after a finite time. Labels like
`lem:reduction` refer to `paper/backward-uniqueness/main.tex`.)

**Lemma S (termwise differentiation)** [proved]. Let $(u_n)$ be orthonormal, $f_n\in C^1(I)$ on an interval $I$, with
$\sum_n\sup_I|f_n|^2<\infty$ and $\sum_n\sup_I|f_n'|^2<\infty$. Then $F:=\sum_nf_nu_n\in C^1(I;\mathbb H)$ and $F'=\sum_nf_n'u_n$.

*Proof.* The partial sums $F_N$ and $F_N'$ converge uniformly on $I$, because
$\sup_t\|\sum_{n>N}f_n(t)u_n\|^2\le\sum_{n>N}\sup|f_n|^2\to0$, and likewise for $f_n'$. So the limits $F$ and $T:=\sum f_n'u_n$ are
continuous, and $F(t)-F(s)=\lim_N\int_s^tF_N'=\int_s^tT$ (uniform convergence of the integrands). Hence $F'=T$. $\square$

## 2. Theorem 1: a non-Lipschitz bounded decaying solution for $A=\mathrm{diag}(2^{-n})$

### 2.1 The profile
Fix $\psi\in C^\infty(\mathbb R)$ with $\psi\ge0$, $\mathrm{supp}\,\psi\subseteq[0,1]$, $\psi\not\equiv0$ (e.g. $\psi(v)=e^{-1/(v(1-v))}$ on
$(0,1)$). Put
$$M_0:=\max\psi>0,\qquad m_1:=\max|\psi'|>0,\qquad J:=\int_0^1e^v\psi(v)\,dv>0,\qquad Z(\tau):=\int_{-\infty}^{\tau}e^{v-\tau}\psi(v)\,dv .$$

**Lemma 2.1** [proved]. (a) $M_0\le m_1/2$. (b) $Z\in C^\infty(\mathbb R)$, $Z=0$ on $(-\infty,0]$, $Z'+Z=\psi$, $0\le Z\le M_0$,
$|Z'|\le M_0$. (c) $Z(\tau)=Je^{-\tau}$ and $Z'(\tau)=-Je^{-\tau}$ for $\tau\ge1$.

*Proof.* (a) If $\psi(v_*)=M_0$ then $M_0=\psi(v_*)-\psi(0)\le m_1v_*$ and $M_0=\psi(v_*)-\psi(1)\le m_1(1-v_*)$, so $M_0\le m_1/2$.
(b) $Z(\tau)=e^{-\tau}\int_{-\infty}^\tau e^v\psi(v)\,dv$ is a product of $C^\infty$ functions, vanishes for $\tau\le0$, and
$Z'=-Z+\psi$. Also $0\le Z(\tau)\le M_0\int_{-\infty}^\tau e^{v-\tau}dv=M_0$; as $Z'=\psi-Z$ with $\psi,Z\in[0,M_0]$, $|Z'|\le M_0$.
(c) For $\tau\ge1$, $\int_{-\infty}^\tau e^v\psi=J$. $\square$

### 2.2 The operator, the curve, and the forcing
$\mathbb H=\ell^2(\{0,1,2,\dots\})$ (real), orthonormal basis $(e_n)_{n\ge0}$, $Ae_n:=\alpha_ne_n$ with $\alpha_n:=2^{-n}$. $A$ is
bounded, self-adjoint, positive ($\langle Au,u\rangle>0$ for $u\neq0$), injective, compact, and not boundedly invertible.

Given $\gamma>0$, $\varepsilon>0$, put
$$\gamma_0:=\min\{\gamma,1\},\qquad a:=\varepsilon/2,\qquad \Lambda:=\frac{\gamma_0\,a}{e\,m_1},\qquad \tau_n(t):=2^n(t-1)+2\quad(n\ge1),$$
and for $t\ge0$
$$x(t):=a e^{-t}e_0+\Lambda\sum_{n\ge1}\alpha_n Z(\tau_n(t))\,e_n,\qquad g(t):=\Lambda\sum_{n\ge1}\alpha_n\psi(\tau_n(t))\,e_n .\tag{2.1}$$

Interpretation: mode $0$ is a free "clock" ($a e^{-t}$ solves $\alpha_0y'+y=0$). Mode $n\ge1$ is forced by a bump of height
$\Lambda\alpha_nM_0$ during the *shell* $I_n:=(1-2\alpha_n,\,1-\alpha_n)$ (where $\tau_n\in(0,1)$), and responds through
$\alpha_n\zeta_n'+\zeta_n=g_n$. The shells $I_1=(0,\frac12)$, $I_2=(\frac12,\frac34)$, … are pairwise disjoint and accumulate at $t=1$.
After its shell, mode $n$ decays freely with rate $2^n$, and all the shells end at the *same* relative position: at $t=1$ every mode
$n$ has velocity $\Lambda Z'(2)=-\Lambda Je^{-2}$. Since $\sum_ne_n\notin\ell^2$, $x$ cannot be differentiable at $1$. This is the
unboundedness on $L^\infty$ of the multiplier $(i\omega A+I)^{-1}$ noted in NZ §5, made autonomous by the clock: the clock makes
$t\mapsto x(t)$ bi-Lipschitz on compact time intervals, so every forcing that is Lipschitz *in time* satisfies (1.1).
The linear prototype of the shell mechanism is PZ1 (Pogan–Zumbrun, *Stable manifolds for a class of singular evolution equations
and exponential decay of kinetic shocks*, Kinet. Relat. Models 12 (2019) 1–36, arXiv:1607.03028), Example 4.7: there, with $\Gamma=\mathrm{diag}(-e^{-n})$ on $\ell^2$, a
bounded forcing produces responses of size $\ge\sqrt m\,(e^{-1}-e^{-e})$ for every $m$. Theorem 1 applies the same multiplier to $g'$
instead of $g$.

### 2.3 Statement

**Theorem 1** [proved]. With the above notation:
1. $x\in C([0,\infty);\mathbb H)$, $Ax\in C^1([0,\infty);\mathbb H)$ and $(Ax)'+x=g$ on $[0,\infty)$; $g=0$ on $[1,\infty)$.
2. $\|g(s)-g(t)\|\le\gamma_0\|x(s)-x(t)\|$ for all $s,t\ge0$. Hence (Lemma R) there is $\mathcal G$ with $\mathcal G(0)=0$,
   $\mathrm{Lip}(\mathcal G)\le\gamma_0\le\gamma$, and $(Ax)'(t)=-x(t)+\mathcal G(x(t))$ for every $t\ge0$; $x$ is a weak $L^2_{loc}$ solution.
3. $\|x(t)\|\le\varepsilon e^{-t}$ for all $t\ge0$; in particular $\sup_t\|x(t)\|\le\varepsilon$ and $x$ decays exponentially.
4. $x\in C^\infty([0,1);\mathbb H)\cap C^\infty((1,\infty);\mathbb H)$.
5. For $0<h\le\frac12$, with $c:=(1-e^{-1})e^{-2}\Lambda J>0$:
   $$\|x(1-h)-x(1)\|\ge c\,h\sqrt{\lfloor\log_2(1/h)\rfloor}\qquad\text{and}\qquad\|x(1+h)-x(1)\|\ge c\,h\sqrt{\lfloor\log_2(1/h)\rfloor}.$$
   Consequently $x$ is not differentiable at $t=1$ (not even one-sidedly), is not Lipschitz on any neighbourhood of $1$, and
   $x\notin C^1((0,\infty);\mathbb H)$.
6. $\|x'(t)\|^2\ge\Lambda^2J^2e^{-6}\bigl(\log_2\frac1{|t-1|}-1\bigr)$ for $0<|t-1|\le\frac12$, so $\|x'(t)\|\to\infty$ as $t\to1$; and
   $\|x'(t)\|^2\le C\bigl(1+\log_2^+\frac1{|t-1|}\bigr)$ for $t\neq1$, so $x'\in L^p_{loc}([0,\infty);\mathbb H)$ for every $p<\infty$.

### 2.4 Proof

*Step 1 (supports).* $\psi(\tau_n(t))\neq0$ only if $\tau_n(t)\in(0,1)$, i.e. $t\in I_n=(1-2\alpha_n,1-\alpha_n)$. For $m>n\ge1$,
$1-2\alpha_m\ge1-\alpha_n$, so the $I_n$ are pairwise disjoint subsets of $(0,1)$; at each $t$ at most one summand of $g(t)$ is nonzero.
Moreover $Z(\tau_n(t))=0$ for $t\le1-2\alpha_n$ (as $\tau_n(t)\le0$), and $\tau_n(t)\ge1$ for $t\ge1-\alpha_n$.

*Step 2 (item 1).* The coefficients of $x$ are $f_0(t)=ae^{-t}$ and $f_n(t)=\Lambda\alpha_nZ(\tau_n(t))$, with
$\sup|f_n|\le\Lambda\alpha_nM_0$, so $\sum_n\sup|f_n|^2<\infty$ and $x$ is the uniform limit of continuous partial sums, hence continuous.
(Lemma S does not apply to $x$ itself: $f_n'=\Lambda Z'(\tau_n)$ is not uniformly square-summable — this is the whole point.)
For $Ax=ae^{-t}e_0+\Lambda\sum_n\alpha_n^2Z(\tau_n(t))e_n$ the coefficient derivatives are
$\frac{d}{dt}\bigl[\Lambda\alpha_n^2Z(\tau_n(t))\bigr]=\Lambda\alpha_nZ'(\tau_n(t))$ (as $\tau_n'=1/\alpha_n$), bounded by $\Lambda\alpha_nM_0$,
which is square-summable. Lemma S gives $Ax\in C^1([0,\infty);\mathbb H)$ and
$$(Ax)'(t)=-ae^{-t}e_0+\Lambda\sum_{n\ge1}\alpha_nZ'(\tau_n(t))e_n ,$$
so, by $Z'+Z=\psi$, $(Ax)'+x=\Lambda\sum_n\alpha_n\psi(\tau_n(t))e_n=g(t)$. By Step 1, $g(t)=0$ for $t\ge1$ (indeed for $t\notin\bigcup_nI_n$).

*Step 3 (time-Lipschitz bound for $g$).* Let $0\le s<t<1$. Only the finitely many $n$ with $1-2\alpha_n<t$ contribute to $g$ on
$[s,t]$, so $g$ is $C^\infty$ on $[s,t]$ with $g'(r)=\Lambda\sum_n\psi'(\tau_n(r))e_n$, which has at most one nonzero term (Step 1;
$\psi'$ vanishes outside $(0,1)$ as well). Thus $\|g'(r)\|\le\Lambda m_1$ and $\|g(t)-g(s)\|\le\Lambda m_1(t-s)$. For $t\in I_n$,
$\|g(t)\|\le\Lambda\alpha_nM_0$, so $g(t)\to0=g(1)$ as $t\uparrow1$, and the bound extends to $0\le s<t\le1$ by continuity. Since $g=0$
on $[1,\infty)$: for all $0\le s<t$, with $\tilde s:=\min\{s,1\}$, $\tilde t:=\min\{t,1\}$,
$$\|g(s)-g(t)\|=\|g(\tilde s)-g(\tilde t)\|\le\Lambda m_1(\tilde t-\tilde s).\tag{2.2}$$

*Step 4 (item 2: the chord condition).* Let $0\le s<t$. Since the $e_0$-coordinate of $x$ is $ae^{-r}$,
$\|x(s)-x(t)\|\ge a(e^{-s}-e^{-t})$. Also $e^{-s}-e^{-t}\ge e^{-\tilde s}-e^{-\tilde t}=\int_{\tilde s}^{\tilde t}e^{-r}dr\ge e^{-1}(\tilde t-\tilde s)$
(if $t\le1$ the first inequality is an equality; if $s<1<t$ then $e^{-\tilde t}=e^{-1}>e^{-t}$; if $s\ge1$ both sides of (2.2) vanish).
With (2.2):
$$\|g(s)-g(t)\|\le\Lambda m_1e\,(e^{-s}-e^{-t})\le\frac{e\Lambda m_1}{a}\|x(s)-x(t)\|=\gamma_0\|x(s)-x(t)\| .$$
By item 3 below, $x(t)\to0$; and $g(t)=0$ for $t\ge1$. Lemma R applies with $\Lambda$ replaced by $\gamma_0$.

*Step 5 (item 3).* For all $t$: $\|x(t)-ae^{-t}e_0\|\le\Lambda M_0(\sum_{n\ge1}4^{-n})^{1/2}=\Lambda M_0/\sqrt3$, and
$\Lambda M_0\le\gamma_0aM_0/(em_1)\le a/(2e)$ by Lemma 2.1(a). For $t\le1$: $\|x(t)\|\le ae^{-t}+\frac{a}{2e\sqrt3}\le ae^{-t}(1+\frac1{2\sqrt3})$
(as $e^{-1}\le e^{-t}$). For $t\ge1$: $\tau_n(t)\ge2$, so by Lemma 2.1(c) $Z(\tau_n(t))=Je^{-2}e^{-2^n(t-1)}$ and
$$\|x(t)-ae^{-t}e_0\|^2=\Lambda^2J^2e^{-4}\sum_{n\ge1}4^{-n}e^{-2^{n+1}(t-1)}\le\tfrac13\Lambda^2J^2e^{-4}e^{-4(t-1)} ,$$
so $\|x(t)-ae^{-t}e_0\|\le\frac{\Lambda J}{\sqrt3}e^{-2t}\le\frac{\Lambda eM_0}{\sqrt3}e^{-t}\le\frac{a}{2\sqrt3}e^{-t}$ (using $J\le(e-1)M_0\le eM_0$).
In both cases $\|x(t)\|\le(1+\frac1{2\sqrt3})ae^{-t}<2ae^{-t}=\varepsilon e^{-t}$.

*Step 6 (item 4).* On $[0,1-\delta]$ ($0<\delta<1$) only the finitely many $n$ with $2\alpha_n>\delta$ have $Z(\tau_n(\cdot))\not\equiv0$
(Step 1), so $x$ is a finite sum of $C^\infty$ functions there. On $[1+\delta,\infty)$,
$x(t)=ae^{-t}e_0+\Lambda Je^{-2}\sum_n\alpha_ne^{-(t-1)/\alpha_n}e_n$; the $k$-th derivative of the $n$-th coefficient is bounded on
$[1+\delta,\infty)$ by $\Lambda Je^{-2}\alpha_n^{1-k}e^{-\delta/\alpha_n}$, and $\sum_n\alpha_n^{2-2k}e^{-2\delta/\alpha_n}<\infty$ for every $k$;
iterating Lemma S gives $x\in C^\infty$ there.

*Step 7 (item 5).* Write $\zeta_n(t):=\langle x(t),e_n\rangle$. For $n\ge1$ and $t\ge1-\alpha_n$ we have $\tau_n(t)\ge1$, so
$\zeta_n(t)=\Lambda\alpha_nJe^{-\tau_n(t)}=\Lambda\alpha_nJe^{-2}e^{(1-t)/\alpha_n}$. Let $0<h\le\frac12$ and $1\le n\le N(h):=\lfloor\log_2(1/h)\rfloor$,
so that $h\le\alpha_n$ and both $1\pm h\ge1-\alpha_n$. Then
$$\zeta_n(1-h)-\zeta_n(1)=\Lambda\alpha_nJe^{-2}\bigl(e^{h/\alpha_n}-1\bigr)\ge\Lambda Je^{-2}h,\qquad
\zeta_n(1)-\zeta_n(1+h)=\Lambda\alpha_nJe^{-2}\bigl(1-e^{-h/\alpha_n}\bigr)\ge(1-e^{-1})\Lambda Je^{-2}h,$$
using $e^u-1\ge u$ and $(1-e^{-u})/u\ge1-e^{-1}$ for $0<u\le1$ (concavity of $1-e^{-u}$). By Bessel's inequality,
$\|x(1\pm h)-x(1)\|^2\ge\sum_{n=1}^{N(h)}|\zeta_n(1\pm h)-\zeta_n(1)|^2\ge N(h)\,c^2h^2$, which is item 5 (note $N(h)\ge1$).
If $x$ were differentiable at $1$ (even one-sidedly), $\|x(1\pm h)-x(1)\|/h$ would stay bounded as $h\downarrow0$, but it is
$\ge c\sqrt{N(h)}\to\infty$. The same bound shows that $x$ is not Lipschitz on any neighbourhood of $1$; and $x\notin C^1$ on $(0,\infty)$.

*Step 8 (item 6).* Let $0<|t-1|\le\frac12$. By item 4, $x'(t)$ exists and its $e_n$-coefficient is $\Lambda Z'(\tau_n(t))$ (Lemma S on a
neighbourhood of $t$; for $t<1$ the sum is finite, for $t>1$ use Step 6). For $n\ge1$ with $\alpha_n>|t-1|$: if $t>1$ then
$\tau_n(t)\in[2,3]$; if $t<1$ then $\tau_n(t)\in(1,2]$; in both cases $|Z'(\tau_n(t))|=Je^{-\tau_n(t)}\ge Je^{-3}$. There are at least
$\log_2(1/|t-1|)-1$ such $n$, which gives the lower bound. Upper bound: $\|x'(t)\|^2\le2a^2+2\Lambda^2\sum_nZ'(\tau_n(t))^2$; the terms
with $\tau_n\le0$ vanish, at most one has $\tau_n\in(0,1)$ (bounded by $M_0^2$), and those with $\tau_n\ge1$ equal $J^2e^{-2\tau_n}$. For
$t<1$ there are at most $\log_2\frac1{1-t}$ of the latter, each $\le J^2e^{-2}$; for $t>1$ their sum is
$\le J^2e^{-4}\bigl(\log_2\frac1{t-1}+1+\sum_{m\ge0}e^{-2^{m+1}}\bigr)$. Hence $\|x'(t)\|^2\le C(1+\log_2^+\frac1{|t-1|})$, and
$\int_{|t-1|<1/2}\log^{p/2}\frac1{|t-1|}\,dt<\infty$. $\square$

**Remarks 2.2.** (i) $\mathcal G$ can be made bounded: compose with the metric projection onto the ball of radius $\sup\|x\|$
(1-Lipschitz, fixes the trajectory), as in `paper/backward-uniqueness`, Remark `rem:variants`(e). (ii) By NZ Thm 1.3, $\mathcal G$
cannot satisfy NZ (1.2); by NZ Remark 1.4 (stated there without proof) it cannot be $C^2$ with bounded derivatives. A $C^1$ map with
small derivative works for this trajectory by Corollary 9.3 (Lemmas 9.1, 9.2 and the Johanis–Zajíček extension theorem) [audit
claim, under independent blind check]. (iii) The example is consistent with NZ steps 1–2 ($H^1_{loc}$, exponential
decay, under (H$_{1/4}$)): here even $x'\in L^p_{loc}$ for all $p<\infty$. (iv) Singular time: $x(\cdot+s)$ ($0<s<1$) is a solution for the
same $\mathcal G$ with singular time $1-s$; for a singular time $t_0>1$ replace $1$ by $t_0$ in $\tau_n$ and $\Lambda$ by
$\gamma_0ae^{-t_0}/m_1$ (the clock speed on $[0,t_0]$ is $\ge ae^{-t_0}$); the proof is the same (only the constants in item 3 change).
(v) Numerics [numerical] (`code_A/check_shells.py`, output `code_A/check_shells_output.txt`, 40 modes): equation residual
$\sim10^{-8}$; max chord ratio over 23000 sampled pairs $0.24985\le\gamma_0=0.25$ (near-equality expected: the bound $e\Lambda m_1/a$ is
attained asymptotically); shell part of $\|x(1-h)-x(1)\|/h$ grows like $\approx1.0\cdot10^{-3}\sqrt{\log_2(1/h)}$ for
$h=2^{-1},\dots,2^{-35}$, above the proved constant $c\approx5.9\cdot10^{-4}$ (for $\gamma_0=\frac14$, $a=\frac12$, $\psi=e^{-1/(v(1-v))}$).

## 3. Theorem 2: every operator with non-closed range and some positive spectrum

**Theorem 2** [proved]. Let $A$ be a bounded self-adjoint operator on a real separable Hilbert space $\mathbb H$ such that
$\mathrm{Ran}\,A$ is not closed and $\sigma(A)\cap(0,\infty)\neq\emptyset$. Let $\gamma,\varepsilon>0$. Then there are $t_0>0$, a map
$\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}(\mathcal G)\le\gamma$, and $x\in C([0,\infty);\mathbb H)$ with
$Ax\in C^1([0,\infty);\mathbb H)$, $(Ax)'(t)=-x(t)+\mathcal G(x(t))$ for every $t\ge0$, $\sup_t\|x(t)\|\le\varepsilon$,
$\|x(t)\|\le Ce^{-ct}$ for some $C,c>0$, $x\in C^\infty([0,t_0)\cup(t_0,\infty))$, and
$$\|x(t_0\pm h)-x(t_0)\|\ge c_1h\sqrt{K(h)}\quad(0<h\le h_0),\qquad K(h)\to\infty\ (h\downarrow0),$$
for some $c_1,h_0>0$ and a nonincreasing integer function $K$. In particular $x$ is not differentiable at $t_0$, not Lipschitz near
$t_0$, and not $C^1$.

This covers every injective, not boundedly invertible $A$ with $\sigma(A)\cap(0,\infty)\ne\emptyset$ (for self-adjoint $A$, closed range
and injectivity force $\mathrm{Ran}\,A=(\ker A)^\perp=\mathbb H$, hence bounded invertibility), in particular the indefinite kinetic
multiplier $\nu(\xi)=\xi_1/(1+|\xi|^2)^{1/2}$ on $L^2(\mathbb R^3,m(\xi)d\xi)$ (injective, not boundedly invertible, positive somewhere;
see `paper/backward-uniqueness`, Example `ex:kinetic`), and non-injective $A$ whose range is not closed.

*Proof.* We use the spectral theorem (valid in real Hilbert spaces): $A=\int\alpha\,dE(\alpha)$, $\mu_u(B):=\langle E(B)u,u\rangle$, and for
bounded Borel $f:\mathbb R\to\mathbb R$, $f(A)=\int f\,dE$, $\|f(A)u\|^2=\int|f|^2d\mu_u$; $\lambda\in\sigma(A)$ iff
$E((\lambda-\delta,\lambda+\delta))\ne0$ for all $\delta>0$.

*Step 0 (where the spectrum accumulates).* If $(-\delta,\delta)\cap\sigma(A)\subseteq\{0\}$ for some $\delta>0$, then for
$u\perp\ker A=\mathrm{Ran}\,E(\{0\})$, $\|Au\|^2=\int_{|\alpha|\ge\delta}\alpha^2d\mu_u\ge\delta^2\|u\|^2$, so $A$ is bounded below on
$(\ker A)^\perp$ and $\mathrm{Ran}\,A=A((\ker A)^\perp)$ is closed. Hence $0$ is an accumulation point of $\sigma(A)\setminus\{0\}$, and
(P) $0$ is an accumulation point of $\sigma(A)\cap(0,\infty)$, or (N) of $\sigma(A)\cap(-\infty,0)$.

*Step 1 (spectral pieces).* Case (P): choose $\lambda_0>\lambda_1>\dots$ in $\sigma(A)\cap(0,\infty)$ with $\lambda_{k+1}\le\lambda_k/4$, and
put $b_k:=\frac43\lambda_k$, $J_k:=[\frac{b_k}2,b_k]=[\frac23\lambda_k,\frac43\lambda_k]$ $(k\ge0)$. Case (N) but not (P): choose
$\lambda_0\in\sigma(A)\cap(0,\infty)$, $J_0:=[\frac23\lambda_0,\frac43\lambda_0]$, and $\lambda_1,\lambda_2,\dots$ in $\sigma(A)\cap(-\infty,0)$ with
$|\lambda_{k+1}|\le|\lambda_k|/4$, $b_k:=\frac43|\lambda_k|$, $J_k:=[-b_k,-\frac{b_k}2]$ $(k\ge1)$. In both cases $\lambda_k$ is interior to $J_k$,
so $E(J_k)\ne0$; the $J_k$ are pairwise disjoint ($b_{k+1}\le\frac13|\lambda_k|<\frac{b_k}2$), and $b_{k+1}\le b_k/4$. Put
$c_0:=\min J_0>0$, $d_0:=\max J_0$. Choose unit vectors $u_k\in\mathrm{Ran}\,E(J_k)$; they are orthonormal, and $\mu_k:=\mu_{u_k}$ is a
probability measure on $J_k$. The subspaces $\mathbb H_k:=\mathrm{Ran}\,E(J_k)$ are mutually orthogonal and invariant under every $f(A)$.

*Step 2 (scaled profiles).* For $\rho\in[1,2]$ let $Z_\rho(\tau):=\int_{-\infty}^\tau\rho e^{-\rho(\tau-v)}\psi(v)\,dv$ ($Z_1=Z$ of §2). As in
Lemma 2.1: $Z_\rho\in C^\infty$, $Z_\rho=0$ on $(-\infty,0]$, $0\le Z_\rho\le M_0$, $Z_\rho'=\rho(\psi-Z_\rho)$, so $|Z_\rho'|\le2M_0$; every
derivative $Z_\rho^{(m)}=\rho(\psi^{(m-1)}-Z_\rho^{(m-1)})$ is bounded uniformly in $\rho\in[1,2]$; and $Z_\rho(\tau)=J_\rho e^{-\rho\tau}$ for
$\tau\ge1$, where $J_\rho:=\rho\int_0^1e^{\rho v}\psi(v)dv\le2e^2M_0$. Moreover
$$\rho J_\rho e^{-2\rho}=\rho^2\int_0^1e^{-\rho(2-v)}\psi(v)\,dv\ \ge\ q_*:=e^{-4}\int_0^1\psi>0\qquad(1\le\rho\le2).\tag{3.1}$$

*Step 3 (case (P): the curve).* Let $t_0:=2b_1$ and, for $k\ge1$, $s_k:=t_0-2b_k\ge0$ and $g_k(t):=\Lambda b_k\psi((t-s_k)/b_k)$, a
scalar bump supported in $[t_0-2b_k,t_0-b_k]$; these supports have disjoint interiors and accumulate at $t_0$ from the left
($t_0-b_k\le t_0-2b_{k+1}$). For $\alpha\in J_k$ write $\rho=\rho_k(\alpha):=b_k/\alpha\in[1,2]$ and
$$F_k(t,\alpha):=\Lambda b_kZ_{\rho}\bigl((t-s_k)/b_k\bigr).$$
Then $\alpha\partial_tF_k+F_k=\Lambda(\alpha Z_\rho'+b_kZ_\rho)=\Lambda b_k(Z_\rho'/\rho+Z_\rho)=g_k(t)$; $|F_k|\le\Lambda b_kM_0$;
$|\partial_t^mF_k|\le C_m\Lambda b_k^{1-m}$ uniformly in $\alpha\in J_k$; $F_k=0$ for $t\le s_k$. Put
$$y(t):=a\,\bigl(e^{-t/\alpha}\bigr)(A)\,u_0,\qquad z_k(t):=F_k(t,A)u_k:=\bigl(\alpha\mapsto F_k(t,\alpha)\mathbf 1_{J_k}(\alpha)\bigr)(A)\,u_k,\qquad
x:=y+\sum_{k\ge1}z_k,\qquad g(t):=\sum_{k\ge1}g_k(t)u_k .$$
By dominated convergence in $L^2(\mu_k)$ (the $t$-derivatives of $F_k(\cdot,\alpha)$ are bounded and continuous uniformly in
$\alpha\in J_k$), $z_k\in C^\infty([0,\infty);\mathbb H_k)$ with $z_k^{(m)}(t)=(\partial_t^mF_k)(t,A)u_k$, and $Az_k'+z_k=g_k(t)u_k$; likewise
$y\in C^\infty$ with $Ay'+y=0$ (on $J_0$, $\alpha\ge c_0>0$). Since $\sum_kb_k^2<\infty$, Lemma S (with orthogonal summands
$F_k\in C^1(I;\mathbb H_k)$, same proof) gives $x\in C$, $Ax\in C^1$ (the derivative of $Az_k$ is $Az_k'$, of norm $\le2\Lambda M_0b_k$) and
$(Ax)'+x=g$ on $[0,\infty)$.

*Step 4 (chord condition).* As in §2, $\|g'(t)\|\le\Lambda m_1$ off the endpoints of the supports, at most one $g_k$ is nonzero at a
time, $\|g(t)\|\le\Lambda b_kM_0\to0$ as $t\uparrow t_0$, and $g=0$ on $[t_0,\infty)$; so (2.2) holds with $1$ replaced by $t_0$. By
orthogonality $\|x(s)-x(t)\|\ge\|y(s)-y(t)\|$, and for $s<t$, with $\tilde s=\min\{s,t_0\}$, $\tilde t=\min\{t,t_0\}$,
$$\|y(s)-y(t)\|^2=a^2\!\int_{J_0}\!\bigl(e^{-s/\alpha}-e^{-t/\alpha}\bigr)^2d\mu_0\ge a^2\min_{\alpha\in J_0}\bigl(e^{-\tilde s/\alpha}-e^{-\tilde t/\alpha}\bigr)^2
\ge\Bigl(\frac{a}{d_0}e^{-t_0/c_0}(\tilde t-\tilde s)\Bigr)^2 ,$$
using $e^{-\tilde s/\alpha}-e^{-\tilde t/\alpha}\ge(\tilde t-\tilde s)\alpha^{-1}e^{-\tilde t/\alpha}$. Hence $\|g(s)-g(t)\|\le\Lambda m_1(\tilde t-\tilde s)\le
\gamma_0\|x(s)-x(t)\|$ if
$$\Lambda:=\gamma_0\,\frac{a\,e^{-t_0/c_0}}{m_1d_0},\qquad\gamma_0:=\min\{\gamma,1\},\qquad a:=\varepsilon/2 .$$

*Step 5 (size and decay).* $\sum_{k\ge1}b_k^2\le b_1^2\sum_j16^{-j}<(2b_1)^2=t_0^2$, so $\|x(t)-y(t)\|\le\Lambda M_0t_0\le
\frac a2\cdot\frac{t_0}{d_0}e^{-t_0/c_0}\le\frac a2\cdot\frac{t_0}{c_0}e^{-t_0/c_0}\le\frac{a}{2e}$ (Lemma 2.1(a), $\gamma_0\le1$). With
$\|y(t)\|\le ae^{-t/d_0}$ this gives $\sup\|x\|\le a(1+\frac1{2e})<\varepsilon$. For $t\ge t_0$: $(t-s_k)/b_k=2+(t-t_0)/b_k\ge1$, so
$F_k(t,\alpha)=\Lambda b_kJ_\rho e^{-2\rho}e^{-(t-t_0)/\alpha}$ (note $\rho/b_k=1/\alpha$), whence
$\|z_k(t)\|\le\Lambda b_k\cdot2e^2M_0\,e^{-(t-t_0)/b_k}$ and $\|x(t)-y(t)\|\le C\Lambda e^{-(t-t_0)/b_1}$. Thus $\|x(t)\|\le Ce^{-ct}$
with $c=\min\{1/d_0,1/b_1\}$, $x(t)\to0$, $g(t)\to0$, and Lemma R gives $\mathcal G$ with $\mathrm{Lip}(\mathcal G)\le\gamma_0\le\gamma$.

*Step 6 (smoothness off $t_0$).* On $[0,t_0-\delta]$ only the finitely many $z_k$ with $2b_k>\delta$ are not identically zero, so $x$ is
$C^\infty$ there. On $[t_0+\delta,\infty)$, $\|z_k^{(m)}(t)\|\le\Lambda b_k\,2e^2M_0\,(2/b_k)^me^{-\delta/b_k}$ (as $\alpha\in[\frac{b_k}2,b_k]$),
which is square-summable in $k$ for every $m$; iterate Lemma S.

*Step 7 (lower bound).* Let $0<h\le b_k/2$ (so $h\le\alpha$ for $\alpha\in J_k$, and $t_0-h\ge t_0-b_k$). By the formula of Step 5, valid
for $t\ge t_0-b_k$, and (3.1),
$$F_k(t_0-h,\alpha)-F_k(t_0,\alpha)=\Lambda b_kJ_\rho e^{-2\rho}\bigl(e^{h/\alpha}-1\bigr)\ge\Lambda\rho J_\rho e^{-2\rho}h\ge\Lambda q_*h,\qquad
F_k(t_0,\alpha)-F_k(t_0+h,\alpha)\ge(1-e^{-1})\Lambda q_*h .$$
Integrating against $\mu_k$ and summing over orthogonal pieces: $\|x(t_0\pm h)-x(t_0)\|^2\ge K(h)(1-e^{-1})^2\Lambda^2q_*^2h^2$ with
$K(h):=\#\{k\ge1:\ b_k\ge2h\}\to\infty$. This proves the theorem in case (P), with $c_1=(1-e^{-1})\Lambda q_*$, $h_0=b_1/2$.

*Step 8 (case (N): time-reversed shells).* Let $t_0:=1$, $s_k:=t_0+b_k$, $g_k(t):=\Lambda b_k\psi((t_0+2b_k-t)/b_k)$ (supported in
$[t_0+b_k,t_0+2b_k]$), and for $\alpha\in J_k\subseteq[-b_k,-\frac{b_k}2]$ let $F_k(t,\alpha):=\int_t^\infty|\alpha|^{-1}e^{-(r-t)/|\alpha|}g_k(r)\,dr$, the
bounded solution of $\alpha\partial_tF+F=g_k$ (indeed $\partial_tF=(F-g_k)/|\alpha|$, i.e. $\alpha\partial_tF=g_k-F$). With
$F^{(P)}_k(t,\beta)$ the function of Step 3 for the positive number $\beta=|\alpha|$ (and the same $b_k$, $t_0$), the substitution
$r\mapsto2t_0-r$ gives $F_k(t,\alpha)=F_k^{(P)}(2t_0-t,|\alpha|)$. So all bounds of Steps 3–7 hold after the reflection
$t\mapsto2t_0-t$: the lower bounds at $t_0$ are symmetric in $\pm h$, $g$ is $\Lambda m_1$-Lipschitz in time and vanishes outside
$[t_0,T_*]$ with $T_*:=t_0+2b_1$, and $z_k=0$ on $[T_*,\infty)$. In Step 4 use $\tilde s=\min\{s,T_*\}$, $\tilde t=\min\{t,T_*\}$ and
$\Lambda:=\gamma_0ae^{-T_*/c_0}/(m_1d_0)$; in Step 5, $x=y$ on $[T_*,\infty)$, so $\|x(t)\|\le ae^{-t/d_0}$ there, and
$\|x-y\|\le\Lambda M_0\cdot2b_1\le\frac a{2e}$ as before (since $2b_1/d_0\cdot e^{-T_*/c_0}\le\frac{T_*}{c_0}e^{-T_*/c_0}\le e^{-1}$). Smoothness off
$t_0$ follows as in Step 6 with the roles of past and future exchanged. $\square$

**Remark 3.1.** In case (P) the curve is $C^\infty$ on $[0,t_0)$ and vanishes nowhere; the nonlinearity acts only during the shells
and is identically $0$ along the trajectory for $t\ge t_0$, where $x$ is a free solution $e^{-(t-t_0)A^{-1}}x(t_0)$ restricted to
$\bigoplus_k\mathbb H_k$. Thus the singularity at $t_0$ is *created* by the nonlinearity in finite time from smooth data, and then
persists in the free evolution only at the instant $t_0$ (for $t>t_0$ the free flow smooths it out instantly, as NZ's theorem predicts
for $\mathcal G=0$).

## 4. Theorem 3: non-differentiable on a dense set

**Theorem 3** [proved]. Let $A=\mathrm{diag}(2^{-n})_{n\ge0}$ on $\ell^2$, $\gamma,\varepsilon>0$, and let $(\tau_j)_{j\ge1}$ be an
enumeration of a countable dense subset of $(1,2)$. There are $\mathcal G$ with $\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\gamma$, and a
solution $x\in C([0,\infty);\ell^2)$, $Ax\in C^1$, $(Ax)'=-x+\mathcal G(x)$ everywhere, $\|x(t)\|\le\varepsilon e^{-t}$, such that $x$ is
not differentiable at any $\tau_j$. Hence $x$ is Lipschitz on no open subinterval of $(1,2)$ (in particular $C^1$ on none), whereas
$x\in H^1_{loc}$ is differentiable almost everywhere.

*Proof.* Partition $\{1,2,\dots\}$ into the infinite sets $N_j:=\{2^{j-1}(2m-1):m\ge1\}$, $j\ge1$. For $n\in N_j$ put
$\tau_n(t):=2^n(t-\tau_j)+2$ and $\Lambda_j:=\Lambda2^{-j}$, with $\Lambda:=\gamma_0ae^{-2}/m_1$, $\gamma_0=\min\{\gamma,1\}$, $a=\varepsilon/2$, and
$$x(t):=ae^{-t}e_0+\sum_{j\ge1}\Lambda_j\sum_{n\in N_j}\alpha_nZ(\tau_n(t))e_n,\qquad g(t):=\sum_{j\ge1}\Lambda_j\sum_{n\in N_j}\alpha_n\psi(\tau_n(t))e_n=:\sum_jg_j(t).$$
Every mode $n\ge1$ lies in exactly one $N_j$. Exactly as in Theorem 1 (Steps 1–2; all coefficient bounds are $\le\Lambda\alpha_nM_0$),
$x$ is continuous, $Ax\in C^1$, $(Ax)'+x=g$. For each $j$ the shells $(\tau_j-2\alpha_n,\tau_j-\alpha_n)$, $n\in N_j$, are pairwise disjoint
and contained in $(\tau_j-1,\tau_j)\subseteq(0,2)$, so by Step 3 of Theorem 1, $g_j$ is $\Lambda_jm_1$-Lipschitz on $[0,\infty)$ and vanishes
on $[\tau_j,\infty)$. The $g_j$ take values in the mutually orthogonal subspaces $\overline{\mathrm{span}}\{e_n:n\in N_j\}$, hence
$\|g(s)-g(t)\|^2=\sum_j\|g_j(s)-g_j(t)\|^2\le\sum_j\Lambda_j^2m_1^2|s-t|^2$, i.e. $g$ is $\Lambda m_1/\sqrt3$-Lipschitz, and $g=0$ on
$[2,\infty)$. As in Step 4 of Theorem 1 (with $1$ replaced by $2$),
$\|g(s)-g(t)\|\le\Lambda m_1e^2a^{-1}3^{-1/2}\|x(s)-x(t)\|=(\gamma_0/\sqrt3)\|x(s)-x(t)\|\le\gamma_0\|x(s)-x(t)\|$.
Size and decay: $\|x(t)-ae^{-t}e_0\|\le\Lambda M_0/\sqrt3\le\frac{a}{2e^2\sqrt3}$ for all $t$, and for $t\ge2$ every $\tau_n(t)\ge2$, so the
estimate of Step 5 of Theorem 1 applies termwise; this gives $\|x(t)\|\le\varepsilon e^{-t}$ (for $t\le2$ use $e^{-2}\le e^{-t}$). Lemma R
gives $\mathcal G$. Finally fix $j$ and $0<h\le\frac12$; projecting onto $\overline{\mathrm{span}}\{e_n:n\in N_j\}$ and using Step 7 of
Theorem 1 for the modes $n\in N_j$ with $2^{-n}\ge h$,
$$\|x(\tau_j\pm h)-x(\tau_j)\|^2\ge\#\{n\in N_j:2^{-n}\ge h\}\,(1-e^{-1})^2e^{-4}\Lambda_j^2J^2h^2 ,$$
and $\#\{n\in N_j:2^{-n}\ge h\}\to\infty$ as $h\downarrow0$. So the difference quotients of $x$ at $\tau_j$ are unbounded: $x$ is not
differentiable at $\tau_j$ and not Lipschitz on any interval containing $\tau_j$. As $\{\tau_j\}$ is dense in $(1,2)$, $x$ is Lipschitz on
no open subinterval of $(1,2)$. $\square$

**Remark 4.1 (the singular set is a dense $G_\delta$)** [proved; Baire argument of `blind_reconstruction.md`, D1]. For continuous $x$,
$$\mathcal L_\infty:=\Bigl\{t:\limsup_{h\to0}\frac{\|x(t+h)-x(t)\|}{|h|}=\infty\Bigr\}=\bigcap_{M\ge1}U_M,\qquad U_M:=\bigcup_{0<|h|<1/M}\{t:\|x(t+h)-x(t)\|>M|h|\},$$
and each $U_M$ is open. For the $x$ of Theorem 3 every $U_M$ contains the dense set $\{\tau_j\}$, so $U_M\cap(1,2)$ is open and dense,
and by Baire $\mathcal L_\infty\cap(1,2)$ is a dense $G_\delta$: residual, hence uncountable. $x$ is differentiable at no point of
$\mathcal L_\infty$, and $\mathcal L_\infty$ is Lebesgue-null because $x\in H^1_{loc}$ (Theorem 3). This settles (O3) of §9 as originally
stated.

(Non-differentiability on a set of positive measure is impossible: by NZ steps 1–2, under (H$_{1/4}$) every bounded solution is in
$H^1_{loc}$, hence absolutely continuous with $x(t)-x(s)=\int_s^tx'$ (Bochner), hence differentiable a.e. by the Lebesgue
differentiation theorem for Bochner integrals.)

## 5. Closed range: Lipschitz regularity; the characterisation

**Proposition 5** [proved]. Let $A$ be bounded self-adjoint with closed range, $\mathcal G(0)=0$, $\gamma:=\mathrm{Lip}(\mathcal G)<1$, and
let $x\in L^\infty((0,\infty);\mathbb H)$ be a weak $L^2_{loc}$ solution. Then $x$ coincides a.e. with a function $\tilde x$ that is
Lipschitz on $(0,\infty)$, with $\|\tilde x(t)-\tilde x(s)\|\le L\|x\|_{L^\infty}|t-s|$ for a constant $L=L(A,\gamma)$. If $A$ is boundedly
invertible, $\tilde x\in C^1((0,\infty);\mathbb H)$ and $\tilde x'$ is Lipschitz.

*Proof.* (The decomposition is that of `paper/backward-uniqueness`, Prop. `prop:closed`.) Let $K:=\ker A$, $R:=K^\perp=\mathrm{Ran}\,A$ (closed),
$\Pi_K,\Pi_R$ the orthogonal projections, and $A_R:=A|_R:R\to R$, a bounded bijection with bounded inverse. Write $u:=\Pi_Rx$,
$v:=\Pi_Kx$. As $Ax=A_Ru$ takes values in $R$, $u=A_R^{-1}Ax\in H^1_{loc}((0,\infty);R)$, $(Ax)'=A_Ru'$, and $\Pi_K(Ax)'=0$. Applying
$\Pi_K$ to the equation: $v=\Pi_K\mathcal G(u+v)$ a.e. For $u\in R$ the map $v\mapsto\Pi_K\mathcal G(u+v)$ is a $\gamma$-contraction of $K$;
its fixed point $\phi(u)$ satisfies $\|\phi(u)-\phi(u')\|\le\frac{\gamma}{1-\gamma}\|u-u'\|$ and $\phi(0)=0$. So $v=\phi(u)$ a.e., and
applying $\Pi_R$: $u'=\Phi(u):=A_R^{-1}\bigl(-u+\Pi_R\mathcal G(u+\phi(u))\bigr)$ a.e., where $\Phi$ is Lipschitz, $\Phi(0)=0$. Let $\tilde u$
be the absolutely continuous representative of $u$; then $\tilde u(t)-\tilde u(s)=\int_s^t\Phi(\tilde u)$ with continuous integrand, so
$\tilde u\in C^1$, $\tilde u'=\Phi(\tilde u)$. As $\|\tilde u(t)\|\le\|x\|_{L^\infty}$ for all $t$ (true a.e., and $\tilde u$ is continuous),
$\|\tilde u'\|\le\mathrm{Lip}(\Phi)\|x\|_{L^\infty}$. Put $\tilde x:=\tilde u+\phi(\tilde u)$; it is Lipschitz with
$L=\mathrm{Lip}(\Phi)(1+\frac{\gamma}{1-\gamma})$ and equals $x$ a.e. If $A$ is boundedly invertible, $K=0$, $\tilde x=\tilde u\in C^1$ and
$\tilde x'=\Phi(\tilde x)$ is Lipschitz in $t$. $\square$

**Examples 5.1** [proved]. Let $\lambda>0$ and $\mathcal G_3(u):=\lambda(-u_2,u_1,|u_1|)$ on $\mathbb R^3$; $\mathcal G_3(0)=0$ and
$\|\mathcal G_3(u)-\mathcal G_3(w)\|^2\le\lambda^2[(u_2-w_2)^2+2(u_1-w_1)^2]\le2\lambda^2\|u-w\|^2$.
(a) *Not $C^2$, $A=I$.* $x=(e^{-t}\cos\lambda t,\ e^{-t}\sin\lambda t,\ \lambda e^{-t}\int_0^t|\cos\lambda r|dr)$ solves $x'=-x+\mathcal G_3(x)$; it is
bounded, decays, is $C^{1,1}$, but $x_3''=-x_3'+\lambda(e^{-t}|\cos\lambda t|)'$ jumps by $2\lambda^2e^{-t_k}$ at $t_k=(k+\frac12)\pi/\lambda$, so
$x\notin C^2$. Embedding: on $\mathbb R^3\oplus\ell^2$ with $A=I\oplus\mathrm{diag}(2^{-n})$ (injective, not boundedly invertible) and
$\mathcal G(u\oplus w):=\mathcal G_3(u)\oplus0$, the curve $x\oplus0$ is a solution. So "not $C^\infty$" (S1) is trivial in every setting.
(b) *Not $C^1$, $\ker A\ne0$.* With $A=\mathrm{diag}(1,1,0)$ the third equation is $0=-x_3+\lambda|x_1|$, so
$x=(e^{-t}\cos\lambda t,e^{-t}\sin\lambda t,\lambda e^{-t}|\cos\lambda t|)$: Lipschitz (as Prop. 5 predicts), not differentiable at the $t_k$.
These are the only easy cases: by Prop. 5, (S3) needs non-closed range, and (S2) for injective $A$ needs $A$ not boundedly invertible.

**Corollary 6 (characterisation)** [proved, from Prop. 5 and Theorem 2]. Let $A$ be bounded self-adjoint with
$\sigma(A)\cap(0,\infty)\ne\emptyset$. The following are equivalent: (i) $\mathrm{Ran}\,A$ is closed; (ii) for every $\mathcal G$ with
$\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)<1$, every bounded weak solution is a.e. equal to a Lipschitz function on $(0,\infty)$;
(iii) for some $\gamma>0$ and every $\mathcal G$ with (H$_\gamma$), every bounded weak solution is a.e. equal to a function that is
Lipschitz near each point of $(0,\infty)$. If moreover $A$ is injective: $A$ is boundedly invertible iff for some (equivalently all)
$\gamma\in(0,1)$ every bounded weak solution for every $\mathcal G$ with (H$_\gamma$) is a.e. equal to a $C^1$ function.
If $\sigma(A)\subseteq(-\infty,0]$, the only bounded weak solution is $x=0$ (Lemma 5.2), so all regularity statements hold trivially.

*Proof.* (i)⇒(ii): Prop. 5. (ii)⇒(iii): trivial. (iii)⇒(i): if the range is not closed, Theorem 2 with $\gamma$ gives a bounded
solution that is not Lipschitz near $t_0$; it is continuous, and any function equal to it a.e. and Lipschitz near $t_0$ would coincide
with it near $t_0$ (two continuous functions equal a.e. are equal). For injective $A$: bounded invertibility gives $C^{1,1}$ by Prop. 5;
otherwise the range is not closed and Theorem 2 gives a solution that is not differentiable at $t_0$. $\square$

**Lemma 5.2** [proved]. If $A\le0$, $\mathcal G(0)=0$ and $\gamma:=\mathrm{Lip}(\mathcal G)<1$, every weak $L^2_{loc}$ solution
$x\in L^\infty((0,\infty);\mathbb H)$ vanishes a.e.

*Proof.* If $A=0$, then $x=\mathcal G(x)$ a.e., and $0$ is the only fixed point of the contraction $\mathcal G$. Otherwise put $B:=-A\ge0$
and $\varphi:=\langle Bx,x\rangle=-\langle Ax,x\rangle\ge0$. By NZ, Lemma 2.3 (used in the same way in `paper/backward-uniqueness`,
proof of Prop. `prop:neg`), $\varphi$ has an absolutely continuous representative with
$\varphi'=-2\langle(Ax)',x\rangle=2\|x\|^2-2\langle\mathcal G(x),x\rangle\ge2(1-\gamma)\|x\|^2\ge\frac{2(1-\gamma)}{\|B\|}\varphi$ a.e. Hence
$\varphi(t)\ge\varphi(s)e^{2(1-\gamma)(t-s)/\|B\|}$ for $t\ge s$; as $\varphi\le\|B\|\,\|x\|_{L^\infty}^2$ is bounded, $\varphi\equiv0$, so $\varphi'=0$
and $\|x\|^2\le\varphi'/(2(1-\gamma))=0$ a.e. $\square$

## 6. Positive side: $W^{1,p}_{loc}$ regularity for small Lipschitz constant

**Theorem 7** [proved modulo BCP, the vector-valued Calderón–Zygmund theorem quoted in the proof of Lemma 6.1]. For every $p\in(2,\infty)$ there is
$\gamma_p\in(0,\frac14]$, depending only on $p$, with the following property. Let $A$ be any bounded self-adjoint operator on $\mathbb H$,
$\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\gamma_p$, and let $x\in L^\infty((0,\infty);\mathbb H)$ be a weak $L^2_{loc}$ solution. Then
$x'\in L^p((\delta,\infty);\mathbb H)$ for every $\delta>0$; in particular $x\in C^{0,1-1/p}([\delta,\infty);\mathbb H)$. One can take
$\gamma_p=\min\{\frac14,\frac1{2C_p}\}$ with $C_p\ge1$ the constant of Lemma 6.1. (For $p\le2$ this holds with $\gamma=\frac14$ by NZ step 2.)

Combined with Theorem 1 (where $\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$ is unbounded but in every $L^p_{loc}$): for small Lipschitz constant
the solutions are "almost Lipschitz" in the $L^p$ scale, and Lipschitz regularity (S3) fails exactly at the endpoint $p=\infty$.

**Lemma 6.1** (uniform $L^p$ bound for the resolvent multiplier) [known]. For $1<p<\infty$ there is $C_p$
depending only on $p$ such that for every bounded self-adjoint $A$ the operator $T_A:=\mathcal F^{-1}(i\omega A+I)^{-1}\mathcal F$, which
satisfies $\|T_Au\|_{L^2(\mathbb R;\mathbb H)}\le\|u\|_{L^2}$, obeys $\|T_Au\|_{L^p(\mathbb R;\mathbb H)}\le C_p\|u\|_{L^p}$ for
$u\in L^2\cap L^p(\mathbb R;\mathbb H)$.

This is known: PZ1 §4; Pogan–Zumbrun, arXiv:1701.04443 (l. 490 of the source: $L^p$ boundedness for $1<p<\infty$ and failure at
$p=1,\infty$); Zumbrun, arXiv:1612.06489, Lemma `l:linbd`; NZ §5 (TeX l. 1776–1780). The uniformity in $A$ is immediate from the Mikhlin
bounds $\|m(\omega)\|\le1$ and $\|\omega m'(\omega)\|\le\frac12$, which hold for every self-adjoint $A$. We include a self-contained
proof modulo BCP for completeness.

*Proof.* (We complexify $\mathbb H$ for the Fourier transform; $T_A$ maps real functions to real functions since
$\overline{m(\omega)}=m(-\omega)$.) $L^2$: $\|(i\omega A+I)u\|^2=\|u\|^2+\omega^2\|Au\|^2$, and $i\omega A+I$ is normal, so
$\|m(\omega)\|\le1$ for $m(\omega):=(i\omega A+I)^{-1}$; use Plancherel. Kernel: let $\Pi_0:=E(\{0\})$. Then $m(\omega)\Pi_0=\Pi_0$, so
$T_A\Pi_0=\Pi_0$, bounded on every $L^p$ with norm $1$. On $\mathrm{Ran}(I-\Pi_0)$, $T_A$ is convolution with
$$K(t):=k_\cdot(t)(A)(I-\Pi_0),\qquad k_\alpha(t):=|\alpha|^{-1}e^{-t/\alpha}\mathbf 1_{\{t/\alpha>0\}}\quad(\alpha\ne0),$$
because $\widehat{k_\alpha}(\omega)=\int k_\alpha(t)e^{-i\omega t}dt=(1+i\omega\alpha)^{-1}$ for both signs of $\alpha$; for $u\in L^2(\mathbb R;\mathbb H)$
with compact support, $T_Au(t)=\int K(t-s)u(s)\,ds$ for $t\notin\mathrm{supp}\,u$ (check on $u=\varphi(t)e$ by the spectral theorem,
then extend by linearity and density; $K$ is norm-continuous on $\mathbb R\setminus\{0\}$). Size: $\|K(t)\|\le\sup_{\beta>0}\beta^{-1}e^{-|t|/\beta}=(e|t|)^{-1}$.
Hörmander condition: if $|t|>2|s|$, then $t-s$ and $t$ have the same sign and $|r|\ge|t|/2$ between them, so for $\alpha$ of that
sign $|k_\alpha(t-s)-k_\alpha(t)|\le|s|\,|\alpha|^{-2}e^{-|t|/(2|\alpha|)}\le16e^{-2}|s|t^{-2}$, and $k_\alpha(t-s)=k_\alpha(t)=0$ for the other
sign. Hence $\|K(t-s)-K(t)\|\le16e^{-2}|s|t^{-2}$ and
$$\int_{|t|>2|s|}\|K(t-s)-K(t)\|\,dt\le16e^{-2}\qquad(s\in\mathbb R),$$
uniformly in $A$. The same holds for the adjoint kernel $K(-t)^*=K(-t)$ of $T_A^*$ (multiplier $m(\omega)^*=m(-\omega)$). By the
vector-valued Calderón–Zygmund theorem of Benedek–Calderón–Panzone [A. Benedek, A. P. Calderón, R. Panzone, *Convolution operators on
Banach space valued functions*, Proc. Nat. Acad. Sci. U.S.A. 48 (1962) 356–365; see also J. L. Rubio de Francia, F. J. Ruiz,
J. L. Torrea, *Calderón–Zygmund theory for operator-valued kernels*, Adv. Math. 62 (1986) 7–48, and L. Grafakos, *Classical Fourier
Analysis*, 3rd ed., §5.6] — an operator bounded on $L^2(\mathbb R;\mathbb H)$ whose kernel satisfies the Hörmander condition is
bounded on $L^p$, $1<p\le2$, with norm $\le C(p)(\|T\|_{2\to2}+B)$, $B$ the Hörmander constant — $T_A$ and $T_A^*$ are bounded on $L^p$
for $1<p\le2$ with constants depending only on $p$; duality gives $2\le p<\infty$. (Alternatively: Weis' operator-valued Mikhlin
theorem [L. Weis, Math. Ann. 319 (2001) 735–758, Thm. 3.4], where in Hilbert space $R$-boundedness reduces to uniform boundedness, and
$\|m(\omega)\|\le1$, $\|\omega m'(\omega)\|=\|i\omega A(i\omega A+I)^{-2}\|\le\frac12$.) $\square$

*Proof of Theorem 7.* Let $\gamma:=\mathrm{Lip}(\mathcal G)\le\gamma_p\le\frac14$. By NZ steps 1–2 (which use only $\mathrm{Lip}(\mathcal G)\le\frac14$,
$\mathcal G(0)=0$, see §N0 of NOTE.md), $x\in H^1_{loc}((0,\infty);\mathbb H)$ and $x'\in L^2((\delta/2,\infty);\mathbb H)$; we use the continuous
representative of $x$.

*Step 1 (the differentiated equation).* $\mathcal G\circ x$ is absolutely continuous on compact subintervals with
$\|\mathcal G(x(t))-\mathcal G(x(s))\|\le\gamma\int_s^t\|x'\|$; since $\mathbb H$ has the Radon–Nikodým property, $w:=(\mathcal G\circ x)'$ exists a.e.,
$w\in L^2_{loc}$, $\|w\|\le\gamma\|x'\|$ a.e., and $\mathcal G\circ x\in H^1_{loc}$. Hence $(Ax)'=-x+\mathcal G(x)\in H^1_{loc}$, and since
$(Ax)'=Ax'$, $y:=x'$ satisfies $Ay\in H^1_{loc}$ and
$$(Ay)'=-y+w,\qquad\|w\|\le\gamma\|y\|\quad\text{a.e.}$$

*Step 2 (cut-off).* Let $\chi\in C^\infty(\mathbb R)$, $0\le\chi\le1$, $\chi=0$ on $(-\infty,\delta/2]$, $\chi=1$ on $[\delta,\infty)$. Put $v:=\chi y$
(extended by $0$ to $\mathbb R$). Then $v\in L^2(\mathbb R;\mathbb H)$, $Av\in H^1(\mathbb R;\mathbb H)$ and
$$(Av)'+v=\chi w+f,\qquad f:=\chi'Ay=\chi'\bigl(-x+\mathcal G(x)\bigr)\in L^2\cap L^\infty(\mathbb R;\mathbb H).$$
Define $M(t)u:=\langle u,v(t)\rangle\,\chi(t)w(t)/\|v(t)\|^2$ if $v(t)\ne0$ and $M(t):=0$ otherwise. Then $M(t)v(t)=\chi(t)w(t)$ a.e. (if
$v(t)=0$ then $\chi w(t)=0$), $\|M(t)\|\le\gamma$, $t\mapsto M(t)u$ is measurable, and $(\mathcal Mu)(t):=M(t)u(t)$ has norm $\le\gamma$ on
every $L^q(\mathbb R;\mathbb H)$.

*Step 3 (fixed point).* Taking Fourier transforms, $(i\omega A+I)\hat v=\widehat{\mathcal Mv+f}$, i.e. $v=T_A(\mathcal Mv+f)$. On
$X:=L^2\cap L^p(\mathbb R;\mathbb H)$ with norm $\max\{\|\cdot\|_2,\|\cdot\|_p\}$, the affine map $\Phi(u):=T_A(\mathcal Mu+f)$ is well defined
($f\in X$) and Lipschitz with constant $\le\gamma\max\{1,C_p\}\le\frac12$; let $\tilde v\in X$ be its fixed point. On $L^2$, $\Phi$ is a
$\gamma$-contraction, and both $v$ and $\tilde v$ are fixed points in $L^2$; so $v=\tilde v\in L^p$. As $v=x'$ on $(\delta,\infty)$, the
theorem follows; the Hölder bound is $\|x(t)-x(s)\|\le\|x'\|_{L^p}|t-s|^{1-1/p}$. $\square$

**Remarks 6.2.** (i) The dependence $\gamma_p\sim1/p$ ($C_p\sim p$ as $p\to\infty$) is what the method gives; whether a *fixed* small $\gamma$
gives $x'\in L^p_{loc}$ for *all* $p<\infty$ is answered negatively by Theorem 9 (§8); see Corollary 10. (ii) The same proof with $\mathcal G\in C^1$,
$\sup\|D\mathcal G\|\le\gamma_p$ gives nothing more: $M(t)$ is then $D\mathcal G(x(t))$, still only bounded, and the obstruction (the
multiplier is unbounded on $L^\infty$, NZ §5) is the same. Under NZ's hypothesis (1.2) one can differentiate again, which is how NZ
obtain $C^\infty$.

## 7. The backward-uniqueness spirals are $C^{1,1}$ but not $C^2$

**Remark 8** [proved; the $C^{1,1}$ part is a sketch]. The finite-extinction solution of `paper/backward-uniqueness`, Theorem `thm:main`, is a
bounded decaying solution (it vanishes for $t\ge t'$), is $C^1$ (loc. cit., lemma `lem:regularity`(b)), and is of class (S1) only: it is
$C^{1,1}$ but not $C^2$. Notation of loc. cit.: $x(t)=\varepsilon e^{-\Theta}E(\Theta)$, $\Theta=\Theta(t)$, $\Theta'(t)=1/\langle AE,E\rangle$,
$E=\cos\phi\,e_n+\sin\phi\,e_{n+1}$ on $J_n=[nL,(n+1)L]$, $\dot E=\eta E_n^\perp$, $\eta=k\sin(\pi\ell/L)$, $\langle AE,E\rangle=q^na(\ell)$,
$\frac{d}{d\Theta}\langle AE,E\rangle=q^na'=-2kq^n\sigma\eta$, and
$x'=\varepsilon e^{-\Theta}(\dot E-E)/\langle AE,E\rangle$. On each $J_n$ everything is $C^\infty$ in $\Theta$, and at a node $\Theta_n=(n+1)L$ both
$\dot E$ and $\frac{d}{d\Theta}\langle AE,E\rangle$ vanish from both sides, while $\ddot E=\eta'E_n^\perp-\eta^2E$ has one-sided values
$$\ddot E(\Theta_n^-)=\eta'(L)E_n^\perp(L)=\bigl(-\tfrac{k\pi}L\bigr)(-e_n)=\tfrac{k\pi}Le_n,\qquad \ddot E(\Theta_n^+)=\eta'(0)E_{n+1}^\perp(0)=\tfrac{k\pi}Le_{n+2}.$$
Hence the one-sided derivatives of $x'$ at $t_n=\tau(\Theta_n)$ exist and differ by
$$\Theta'(t_n)\,\frac{\varepsilon e^{-\Theta_n}}{q^{n+1}}\bigl(\ddot E(\Theta_n^+)-\ddot E(\Theta_n^-)\bigr)=\frac{\varepsilon e^{-(n+1)L}}{q^{2(n+1)}}\cdot\frac{k\pi}L\,(e_{n+2}-e_n)\ne0 ,$$
so $x\notin C^2$ near any $t_n$ (and the $t_n$ accumulate at $t'$). On the pieces, $\|x''\|\le C\varepsilon e^{-nL}q^{-3n}$ with
$e^{-L}q^{-3}<1$ ($L=\pi^2/(4k)$, $q=1-k$, $k\le\frac18$), so $x'$ is Lipschitz on $[0,t')$, tends to $0$ at $t'$, and $x\in C^{1,1}([0,\infty))$.
The transport-type solutions of loc. cit., Theorem `thm:further`, are $C^1$ as well. So the earlier project constructions do not answer
P134-Q1 in the sense (S2)–(S4); Theorems 1–3 above do.

## 8. Theorem 9: power-law blow-up of $x'$; the threshold $\gamma_p$ must tend to $0$

**Theorem 9** [proved]. Let $A=\mathrm{diag}(2^{-n})_{n\ge0}$, $\gamma\in(0,1]$, $\varepsilon>0$. There are $\beta=\beta(\gamma)\ge c_*\gamma^2$ ($c_*>0$
absolute once the profile $\psi$ is fixed; $c_*\approx6.6\cdot10^{-6}$ for the bump profile), $\mathcal G$ with (H$_\gamma$), and a solution
$x$ (continuous, $Ax\in C^1$, equation at every $t$, $\|x(t)\|\le\varepsilon e^{-t}$,
$C^\infty$ off $t=1$) with
$$\|x'(t)\|\ge c\,|t-1|^{-\beta}\quad(0<|t-1|\le\tfrac12),\qquad \|x(1\pm h)-x(1)\|\ge c\,h^{1-\beta}\quad(0<h\le\tfrac12).$$
Hence $x'\notin L^p(1-\delta,1+\delta)$ for $p\ge1/\beta$, and $x\notin C^{0,\theta}$ near $1$ for $\theta>1-\beta$.

**Corollary 10** [proved modulo BCP; from Theorems 7 and 9]. Let $\gamma_p^{\rm opt}$ be the supremum of the $\gamma$ such that, for
every bounded self-adjoint $A$ and every $\mathcal G$ with (H$_\gamma$), every bounded weak solution has $x'\in L^p_{loc}((0,\infty))$.
Then for all $p>2$
$$\frac{c}{p}\le\gamma_p^{\rm opt}\le\min\{1,(c_*p)^{-1/2}\}\le\frac{c_*^{-1/2}}{\sqrt p},\qquad c_*^{-1/2}\approx388 .$$
(Lower bound: Theorem 7 with $C_p\lesssim p$, the standard growth of Calderón–Zygmund constants. Upper bound: $\gamma_p^{\rm opt}\le1$
because for $A=0$ and $\mathcal G=\mathrm{Id}$ ($\mathrm{Lip}\,\mathcal G=1$) every bounded measurable $x$ is a weak solution ($0=-x+x$),
e.g. $x=v\mathbf 1_{(0,1)}$ with $v\ne0$, whose distributional derivative is not in $L^p_{loc}$ (`paper/backward-uniqueness`, Remark
`rem:one`); and if $(c_*p)^{-1/2}<1$, then for every $\gamma\in((c_*p)^{-1/2},1]$ Theorem 9 gives a solution with $x'\notin L^p_{loc}$,
since $p\ge1/(c_*\gamma^2)$, so $\gamma_p^{\rm opt}\le(c_*p)^{-1/2}$.)

*Proof of Theorem 9.* Same curve as Theorem 1 with geometrically growing amplitudes. Let $\gamma_0=\gamma$, $a=\varepsilon/2$,
$$C_*:=2^{11/4}e^2\,m_1/J,\qquad \kappa:=\min\Bigl\{2^{1/4},\ \bigl(1-\gamma_0^2/C_*^2\bigr)^{-1/2}\Bigr\}>1,\qquad \Lambda:=\frac{\gamma_0a}{2^{11/4}e\,m_1},\qquad \Lambda_n:=\Lambda\kappa^n,$$
so that $\sqrt{1-\kappa^{-2}}\le\gamma_0/C_*$, and put $\beta:=\log_2\kappa$. Since $-\log(1-u)\ge u$ and $\gamma_0\le1$,
$\beta=\min\{\frac14,-\frac12\log_2(1-\gamma_0^2/C_*^2)\}\ge\min\{\frac14,\gamma_0^2/(2C_*^2\ln2)\}\ge c_*\gamma_0^2$ with
$c_*:=\min\{\frac14,(2C_*^2\ln2)^{-1}\}=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$ (for the bump profile, $C_*=2^{11/4}e^2m_1/J=329.55$;
so for $\gamma\le1$ the admissible amplification is $\kappa-1\le4.61\cdot10^{-6}$). Put
$$x(t):=ae^{-t}e_0+\sum_{n\ge1}\Lambda_n\alpha_nZ(\tau_n(t))e_n,\qquad g(t):=\sum_{n\ge1}\Lambda_n\alpha_n\psi(\tau_n(t))e_n,\qquad \tau_n(t)=2^n(t-1)+2 .$$
Since $\kappa^2\le\sqrt2<4$, $\sum_n\Lambda_n^2\alpha_n^2<\infty$, so Steps 1, 2, 5, 6 of Theorem 1 go through verbatim (coefficient bounds
$\Lambda_n\alpha_nM_0$ for $x$, and $\Lambda_n\alpha_nM_0$ for the derivatives of the coefficients of $Ax$; for $t\ge1+\delta$ the derivatives of
order $m$ of the coefficients are $\le\Lambda_n2^{n(m-1)}Je^{-2-2^n\delta}$, square-summable). In particular $(Ax)'+x=g$, $g=0$ on $[1,\infty)$,
and $\|x(t)-ae^{-t}e_0\|\le\Lambda M_0(\sum_n(\sqrt2/4)^n)^{1/2}\le\Lambda M_0\le\frac{a}{2^{15/4}e}$ for all $t$, with the $e^{-2t}$ bound of
Step 5 for $t\ge1$; so $\|x(t)\|\le\varepsilon e^{-t}$. It remains to prove the chord condition $\|g(s)-g(t)\|\le\gamma_0\|x(s)-x(t)\|$ and the
lower bounds.

*Reduction to $s<t\le1$.* Let $s<t$; if $s\ge1$, then $g(s)=g(t)=0$ and there is nothing to prove. Otherwise put $\tilde t:=\min\{t,1\}$ and
$\tilde\rho:=1-s>0$; then $g(t)=g(\tilde t)$. Write $\zeta_m(r):=\Lambda_m\alpha_mZ(\tau_m(r))$. For $m$ with $\alpha_m\ge4\tilde\rho$ and
$r\ge s\ge1-\alpha_m/4$ we have $\tau_m(r)\ge\frac74\ge1$, so $\zeta_m(r)=\Lambda_m\alpha_mJe^{-\tau_m(r)}$ is decreasing on $[s,\infty)$ with
$|\zeta_m'(r)|=\Lambda_mJe^{-\tau_m(r)}\ge\Lambda_mJe^{-2}$ for $r\in[s,1]$ (there $\tau_m(r)\le2$). Hence
$|\zeta_m(s)-\zeta_m(t)|\ge|\zeta_m(s)-\zeta_m(\tilde t)|\ge\Lambda_mJe^{-2}(\tilde t-s)$, and with the clock,
$$\|x(s)-x(t)\|\ge(\tilde t-s)\max\Bigl\{ae^{-1},\ Je^{-2}\Bigl(\sum_{m=1}^{M}\Lambda_m^2\Bigr)^{1/2}\Bigr\},\qquad M:=\lfloor\tilde N\rfloor-2,\quad \tilde N:=\log_2(1/\tilde\rho),\tag{8.1}$$
(the sum is empty if $M\le0$), because $\alpha_m\ge4\tilde\rho\iff m\le\tilde N-2$.

*Upper bound for $g$.* We claim
$$\|g(s)-g(\tilde t)\|\le2m_1\Lambda\kappa^{\tilde N+2}(\tilde t-s).\tag{8.2}$$
The shells $I_n=(1-2\alpha_n,1-\alpha_n)$ tile $(0,1)$ up to their endpoints, where $g=0$; on $I_n$, $\|g'\|\le\Lambda_nm_1$ and
$\|g\|\le\Lambda_n\alpha_n\min\{M_0,\ m_1\,2^n\mathrm{dist}(\cdot,\partial I_n)\}$ (as $\psi(\tau)\le m_1\min\{\tau,1-\tau\}$). If $s\in I_n$ then
$\tilde\rho=1-s<2\alpha_n$, so $n<\tilde N+1$. (a) If $s,\tilde t\in\bar I_n$: $\|g(s)-g(\tilde t)\|\le\Lambda_nm_1(\tilde t-s)\le m_1\Lambda\kappa^{\tilde N+1}(\tilde t-s)$.
(b) Otherwise $\|g(s)-g(\tilde t)\|\le\|g(s)\|+\|g(\tilde t)\|$. If $s\in I_n$, then $\mathrm{dist}(s,\partial I_n)\le\tilde t-s$, so
$\|g(s)\|\le\Lambda_nm_1(\tilde t-s)\le m_1\Lambda\kappa^{\tilde N+1}(\tilde t-s)$. If $\tilde t\in I_{n'}$ with $n'\le\tilde N+2$, likewise
$\|g(\tilde t)\|\le m_1\Lambda\kappa^{\tilde N+2}(\tilde t-s)$. If $\tilde t\in I_{n'}$ with $n'>\tilde N+2$, then $1-\tilde t<2\alpha_{n'}<\tilde\rho/2$, so
$\tilde t-s>\tilde\rho/2$, and since $(\kappa/2)^n$ decreases, $\|g(\tilde t)\|\le\Lambda M_0(\kappa/2)^{n'}\le\Lambda M_0(\kappa/2)^{\tilde N+2}=\Lambda M_0\kappa^{\tilde N+2}\tilde\rho/4
\le m_1\Lambda\kappa^{\tilde N+2}(\tilde t-s)$. Adding up gives (8.2).

*Chord condition.* If $\kappa^{2M}\ge2$ (so $M\ge1$): $\sum_{m=1}^M\kappa^{2m}=\kappa^{2M}\frac{1-\kappa^{-2M}}{1-\kappa^{-2}}\ge\frac{\kappa^{2M}}{2(1-\kappa^{-2})}$,
and $\tilde N+2-M<5$, so by (8.1), (8.2),
$$\frac{\|g(s)-g(t)\|}{\|x(s)-x(t)\|}\le\frac{2m_1\Lambda\kappa^{\tilde N+2}}{Je^{-2}\Lambda\kappa^M}\sqrt{2(1-\kappa^{-2})}\le2\sqrt2e^2\kappa^5\frac{m_1}J\sqrt{1-\kappa^{-2}}\le C_*\sqrt{1-\kappa^{-2}}\le\gamma_0 .$$
If $\kappa^{2M}<2$ or $M\le0$: $\kappa^{\tilde N+2}<\kappa^5\max\{1,\kappa^M\}<2^{5/4}\sqrt2$, so by (8.1) (clock part) and (8.2) the ratio is
$\le2^{11/4}e\,m_1\Lambda/a=\gamma_0$. This proves the chord condition for all $s,t\ge0$; Lemma R gives $\mathcal G$.

*Lower bounds.* For $0<h=|t-1|\le\frac12$ and every $m\ge1$ with $\alpha_m\ge h$ (there are $\lfloor\log_2(1/h)\rfloor\ge1$ of them),
$\tau_m(t)\in[1,3]$ and $|\zeta_m'(t)|=\Lambda_mJe^{-\tau_m(t)}\ge\Lambda_mJe^{-3}$ (one-sided derivatives at the shell endpoints), so
$\|x'(t)\|^2\ge\Lambda^2J^2e^{-6}\kappa^{2\lfloor\log_2(1/h)\rfloor}\ge\Lambda^2J^2e^{-6}\kappa^{-2}h^{-2\beta}$. Similarly, Step 7 of Theorem 1 (with
$\Lambda_m$ in place of $\Lambda$) gives $\|x(1\pm h)-x(1)\|^2\ge(1-e^{-1})^2e^{-4}J^2h^2\Lambda^2\kappa^{2\lfloor\log_2(1/h)\rfloor}\ge c^2h^{2-2\beta}$, with
$c:=e^{-3}J\Lambda\kappa^{-1}\le(1-e^{-1})e^{-2}J\Lambda\kappa^{-1}$ serving for both bounds. $\square$

**Remark 9.1.** The construction exploits that the chord condition is relative: near $t=1$ the earlier shells make $x$ move at speed
$\asymp(\sum_{m\le n}\Lambda_m^2)^{1/2}$, which permits a forcing of size $\asymp\gamma\times$ that speed in the next shell. Each shell
amplifies the speed by the factor $\sqrt{1+O(\gamma^2)}$, hence the exponent $\beta\asymp\gamma^2$ (with our constants
$c_*=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$, $C_*=329.55$ for the bump profile, so for $\gamma\le1$ the amplification is
$\kappa-1\le4.61\cdot10^{-6}$ and $\beta$ is tiny). Whether $\beta$ can be taken $\asymp\gamma$, which would make Corollary 10 sharp, is open.

**Numerics 9.2** [numerical] (`code_A/check_power.py`, output `code_A/check_power_output.txt`; shell part only, $\Lambda_n=\kappa^n$,
50 modes, 30000 random pairs down to $|t-1|\approx2^{-38}$). For $\kappa=1.02,1.05,1.1,1.19$ the maximal chord ratio
$\|g(s)-g(t)\|/\|x(s)-x(t)\|$ stabilises with depth at $10.0,\ 12.8,\ 16.4,\ 20.6$, below the proved bounds
$2\sqrt2e^2\kappa^5(m_1/J)\sqrt{1-\kappa^{-2}}=30.1,\ 53.9,\ 93.0,\ 179.2$; and $\|x'(1-h)\|\,h^{\log_2\kappa}$ is nearly constant for
$h=2^{-4},\dots,2^{-36}$ (e.g. $0.0052$–$0.0054$ for $\kappa=1.19$).

## 9. $C^1$ nonlinearities and open problems

**(O1) $C^1$ nonlinearities.** Theorems 1–3 and 9 use a merely Lipschitz $\mathcal G$ (Kirszbraun). NZ, Remark 1.4, asserts without
proof that $\mathcal G\in C^r$ (with NZ's other hypotheses) gives $C^{r-1}_{loc}$ solutions; if so, our examples cannot have
$\mathcal G\in C^2$, and $\mathcal G\in C^1$ with $\sup\|D\mathcal G\|$ small is the borderline. For Theorem 1 the $C^1$ case is reached
as follows (Lemmas 9.1, 9.2 and Corollary 9.3).

*Lemma 9.1* [proved]. In Theorem 1, if $s\ne t$ and $\rho:=\max\{|s-1|,|t-1|\}\le\frac1{16}$, then
$$\|g(s)-g(t)\|\le\frac{m_1e^2}{J\sqrt{\log_2(1/\rho)-3}}\;\|x(s)-x(t)\|.$$
*Proof.* This is the case $\kappa=1$ of (8.1) together with $\|g(s)-g(\tilde t)\|\le\Lambda m_1(\tilde t-s)$ from (2.2): with
$\tilde\rho=1-s\le\rho$ (for $s<1$; if $s\ge1$ the left side is $0$), $\|x(s)-x(t)\|\ge\Lambda Je^{-2}(\tilde t-s)\sqrt{\lfloor\log_2(1/\tilde\rho)\rfloor-2}$,
and $\lfloor\log_2(1/\tilde\rho)\rfloor-2\ge\log_2(1/\rho)-3\ge1$. $\square$

So along the trajectory, $\mathcal G$ is $o(1)$-Lipschitz near the singular point $x(1)$. Let $S:=x([0,\infty))\cup\{0\}$,
$f(x(t)):=g(t)$, $f(0):=0$, and $D(x(t)):=\|x'(t)\|^{-2}\,g'(t)\otimes x'(t)$ (the rank-one map
$u\mapsto\langle u,x'(t)\rangle g'(t)/\|x'(t)\|^2$) for $t<1$, $D:=0$ on $x([1,\infty))\cup\{0\}$. Then $D(x(t))x'(t)=g'(t)$ for $t<1$.

*Lemma 9.2 (Whitney jet)* [proved; the argument of `audit_hostile.md` §3.9]. $D$ is continuous on $S$, and
$R(p,q):=\|f(p)-f(q)-D(q)(p-q)\|=o(\|p-q\|)$ uniformly on $S$. Since $D$ is continuous, this is equivalent to condition (W) of
Johanis–Zajíček: $D(z)$ is a strict derivative of $f$ relative to $S$ at every $z\in S$. Moreover $\mathrm{Lip}(f)\le\gamma_0$ (Theorem 1)
and $\sup\|D\|\le\Lambda m_1e/a=\gamma_0$.

*Proof.* The map $t\mapsto x(t)$ is a homeomorphism of $[0,\infty]$ onto the compact set $S$ (it is continuous, $x(t)\to0$, and it is
injective because the clock coordinate $ae^{-t}$ is strictly decreasing and positive). Hence continuity in $t$ is continuity on $S$, and
$\|p-q\|\to0$ forces $|s-t|\to0$ uniformly, in the topology of $[0,\infty]$.
- *Continuity of $D$.* On $x([0,1))$, $D$ is continuous because $x,g\in C^1$ there and $\|x'\|\ge a/e$. At $x(1)$,
  $\|D(x(t))\|\le\Lambda m_1/\|x'(t)\|\to0$ as $t\uparrow1$ by Theorem 1(6), and $D=0$ for $t\ge1$.
- *Near $x(1)$* ($s,t\in[1-\rho,1+\rho]$). By Lemma 9.1, $\|f(p)-f(q)\|\le\frac{m_1e^2}{J}(\log_2(1/\rho)-3)^{-1/2}\|p-q\|$, and
  $\|D(q)\|\le\sup_{|t-1|\le\rho}\|D(x(t))\|=o(1)$ as $\rho\to0$. Lemma 9.1 covers $s<1<t$: for $t>1$ every free mode's difference is
  monotone in $t$, so the lower bound with $\tilde t=\min(t,1)$ holds.
- *For $s,t\ge1+\rho/2$, or near $0$.* $f=0$ and $D=0$, so $R=0$.
- *For $s,t\le1-\rho/2$.* $x$ and $g$ are $C^1$ with uniformly continuous derivatives on this compact interval, and $\|D\|\le\gamma_0$.
  Taylor expansion gives $g(s)-g(t)=g'(t)(s-t)+o(|s-t|)$ and $D(x(t))(x(s)-x(t))=g'(t)(s-t)+o(|s-t|)$, since $D(x(t))x'(t)=g'(t)$.
  So $R=o(|s-t|)=o(\|p-q\|)$, by the clock bound $|s-t|\le e\|p-q\|/a$.
- *Combining.* Given $\epsilon>0$, fix $\rho$ for the case near $x(1)$. Pairs with $\|p-q\|$ small enough have $|s-t|<\rho/2$, so they
  fall into one of the three cases. $\square$

**The $C^1$ extension theorem** (cited, not re-proved here; replaces the former "Missing Lemma M"). Johanis–Zajíček, *On $C^1$
Whitney extension theorem in Banach spaces*, J. Funct. Anal. 289 (2025), no. 9, 111061, arXiv:2403.14317, Theorem 34: let $X$ be a
normed space and $Y$ a Banach space such that the pair $(X,Y)$ has properties (LE) and (LA1), both with the same constant $C\ge1$; let
$\Omega\subseteq X$ be open and connected and $A\subseteq\Omega$ relatively closed; if $f:A\to Y$ is $L$-Lipschitz and satisfies (W) with
$G$, $\sup_A\|G\|\le L$, then $f$ extends to a $16C^3L$-Lipschitz map $F\in C^1(\Omega;Y)$ with $DF=G$ on $A$. Here (LE) asks that every
$L$-Lipschitz map from a subset extends with constant $CL$, and (LA1) asks for uniform approximation of Lipschitz maps on balls by $C^1$
maps with constant $CL$. For $X=Y=\mathbb H\cong\ell^2$, (LE) holds with $C=1$ (Kirszbraun–Valentine) and (LA1) holds (loc. cit.,
Examples 20(b) and 41(f)), so $C=C(\ell^2)$ is absolute (`audit_hostile.md` §3.10). History (ibid.): the vector-valued statement goes
back to Jiménez-Sevilla–Sánchez-González, Math. Ann. 355 (2013) 1201–1219, arXiv:1112.5888, whose proof Johanis–Zajíček found flawed
(a corrected key lemma is arXiv:2407.21036); Theorem 34 of Johanis–Zajíček is the cleanest citation.

**Corollary 9.3 ($C^1$ version of Theorem 1)** [audit claim (`audit_hostile.md` §3.10), under independent blind check; not tagged
proved here]. For every $\gamma,\varepsilon>0$, let $x$ be the curve of Theorem 1 with $\gamma_0=\min\{1,\gamma/(16C^3)\}$, and let
$\mathcal G:=F$ be the extension of $(f,D)$ given by the theorem above with $\Omega=\mathbb H$, $A=S$, $L=\gamma_0$ (condition (W) by
Lemma 9.2). Then $\mathcal G\in C^1(\mathbb H;\mathbb H)$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$; $x$ solves
$(Ax)'=-x+\mathcal G(x)$ at every $t$, $\|x(t)\|\le\varepsilon e^{-t}$, and $x$ is not Lipschitz near $t=1$.

Consequences and refined questions (from `audit_hostile.md` §3.10). If Corollary 9.3 is confirmed and NZ Remark 1.4 is correct
($\mathcal G\in C^2$ gives $C^1$ solutions), the regularity threshold lies between $C^1$ and $C^2$. *(O1′)* Is there a non-Lipschitz
example with $\mathcal G\in C^{1,\alpha}$? The jet of Theorem 1 has only a logarithmic modulus along $S$
($\|D(x(t))\|\asymp(\log1/|t-1|)^{-1/2}$ while $\|x(t)-x(1)\|\asymp|t-1|\sqrt{\log}$), so this construction cannot give $C^{1,\alpha}$.
*(O1″)* Theorems 2 and 3 need analogues of Lemma 9.1 (plausible, since in both the speed blows up while $\|g'\|$ stays bounded, but
unchecked). For Theorem 9 the analogue of Lemma 9.1 fails, since there the forcing is of size $\asymp\gamma\times$speed.

**(O2) Exponent gap.** $c/p\le\gamma_p^{\rm opt}\le C/\sqrt p$ with $C=c_*^{-1/2}\approx388$ (Corollary 10). Is the amplification exponent $\beta\asymp\gamma^2$ of Theorem 9
optimal, or can a construction reach $\beta\asymp\gamma$ (matching Theorem 7), or can the rank-one structure of $M(t)$ in the proof of
Theorem 7 be exploited to improve $C_p$-type bounds to $\gamma_p\gtrsim p^{-1/2}$?

**(O3) Size of the singular set — settled.** By the Baire argument of the blind reconstruction (D1), the non-Lipschitz set of
Theorem 3 is a dense $G_\delta$ in $(1,2)$, hence residual and uncountable, and it is null because $x\in H^1_{loc}$ (Remark 4.1).
Differentiability a.e. is forced. A genuinely open refinement: can the singular set be prescribed exactly, e.g. a given closed null
set, or a set of positive Hausdorff dimension?

**(O4)** NZ's literal question for their specific smooth bilinear nonlinearity (the $L^\infty$-control question of NZ §5) is not addressed:
our nonlinearities are constructed, Lipschitz, and unrelated to the collision operator.
