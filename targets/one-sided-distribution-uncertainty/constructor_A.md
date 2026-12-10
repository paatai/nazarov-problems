# Constructor A — one-sided uncertainty for decay in distribution (N130; P004-Q6 / P005-Q6)

Author: Curated by Paata Ivanisvili.

Status: first pass, written incrementally. Every [proved] below means a complete proof is written here and self-checked; nothing
has been audited or blind-reconstructed. Notation follows `NOTE.md` §2:
- $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$ and $\mathbb R_-=(-\infty,0)$.
- $\alpha(a)=\int_a^\infty((f\chi_{\mathbb R_-})^*)^2$ and $\beta(b)=\int_b^\infty((\hat f\chi_{\mathbb R_-})^*)^2$.
- $b_2(p)=\frac{2\pi}{p^{1/p}p'^{1/p'}}\sin\frac\pi{p'}$ (Morgan's one-sided constant), with $p'=p/(p-1)$.

## 0. Summary

1. **Reductions** (§1, [proved]).
   - (a) needs $C>2\pi$ and (b) needs $K(p)\ge b_2(p)$.
   - If $f$ or $\hat f$ vanishes on a left half-line, then (a) holds for every $C>0$ (log-integral).
   - A one-sided $H^2$ function can have distribution majorant $e^{-\psi}$ on $\mathbb R_-$ iff $\int^\infty\psi/t^2<\infty$.
   - There is no single-scale inequality.
2. **Theorem M** (§2, [proved]): sharp one-sided Morgan with one condition in distribution. Let $p\in(1,\infty)$.
   - Hypothesis on $f$: $|f(x)|\le Ce^{-B|x|^p}$ for $x<0$, or merely $\int_{-\infty}^{-r}|f|\le Ce^{-Br^p}$.
   - Hypothesis on $\hat f$: $|\{\xi<0:|\hat f(\xi)|>Ce^{-B't^{p'}}\}|\le t$ for $t\ge t_0$.
   - Conclusion: if $B^{1/p}B'^{1/p'}>b_2(p)$ then $f\equiv0$. The constant is that of Morgan's pointwise theorem and cannot be
     lowered.
   - The same holds with the roles of $f$ and $\hat f$ exchanged.
   - Corollaries: the order-level version ($\frac1p+\frac1q<1$), and the doubly distributional problem when the exceptional sets
     on one side are localized, i.e. contained in $[-Kt,0]$ ($K(p)\le Kb_2(p)$) or in $[-Kt^\gamma,0]$ (order level).
   - The proof replaces Phragmén–Lindelöf by the Jensen inequality in a half-disc, pulled back to the sector of opening
     $\pi/p'$, and a rearrangement (layer-cake) bound on the distribution side. In that sector the distributional and pointwise
     hypotheses enter with the same leading coefficient $\log U$.
   - p = 2, Hardy form: $|f(x)|\le Ce^{-\pi Ax^2}$ on $\mathbb R_-$ and $|\hat f|$ in distribution like $e^{-\pi A't^2}$ on
     $\mathbb R_-$, with $AA'>1$, force $f\equiv0$; the Gaussian shows $AA'=1$ is sharp.
3. **Single-scale quantitative (AB−)** (§3, [proved]). Nazarov's §2.5 construction is redone for distributional data, with
   explicit errors. We show exactly why it does not close: the modulation $\lambda$ needed to make the periodized spectral set
   sparse is governed by the *position* of the far part of the spectral exceptional set. Distributional data do not control
   this position.
4. **Missing lemma** (§4, [open]). Everything reduces to localizing the exceptional sets on one side.
   - (LOC): for at least one of $f,\hat f$, the sets $\{|f|>\Phi(t)\}\cap\mathbb R_-$ lie within $Kt$ of **finitely many fixed
     centers**.
   - (LOC) implies (b) with $K(p)=K\,b_2(p)$, and (c) (Proposition 4.1, [proved]).
   - A weaker decomposition form (LOC′) implies (b) with $K^2b_2(p)$ (Proposition 4.2, [proved]).
   - A Gaussian-atom count supports (LOC) with $K=1$ near the threshold, hence the sharp $K(2)=\pi$ [heuristic].
   - The tempting modulation-free variant of the (AB−) construction (separated shifts) is **impossible** by Ingham's
     inequality [failed, obstruction proved].

## 1. Reductions, trivial cases, lower bounds

**Lemma R (rearrangement / layer cake).** Let $-\infty<c<d\le\infty$ and let $w:(c,d)\to[0,\infty)$ be non-increasing and
$h:(c,d)\to[0,\infty]$ measurable. Let $\psi:[0,\infty)\to[0,\infty)$ be non-decreasing with
$|\{x\in(c,d):h(x)<\psi(s)\}|\le s$ for every $s>0$. Then
$$\int_c^dw(x)h(x)\,dx\ \ge\ \int_c^dw(x)\,\psi(x-c)\,dx .$$

*Proof.* By the layer-cake formula $\int wh=\int_0^\infty\bigl(\int_{\{h>y\}}w\bigr)dy$.
- Fix $y\ge0$ and put $s(y):=\sup\{s\ge0:\psi(s)\le y\}\in[0,\infty]$, with $\sup\emptyset:=0$. For every $s>s(y)$ we have
  $\psi(s)>y$, hence $\{h\le y\}\subset\{h<\psi(s)\}$ has measure $\le s$. Therefore $|\{h\le y\}|\le s(y)$.
- Since $w$ is non-increasing, among measurable $A\subset(c,d)$ with $|(c,d)\setminus A|\le s(y)$ the integral $\int_Aw$ is
  smallest for $A=(c+s(y),d)$. So $\int_{\{h>y\}}w\ge\int_c^dw(x)\mathbf 1[x-c>s(y)]dx$.
- By Tonelli, $\int wh\ge\int_c^dw(x)\,|\{y\ge0:s(y)<x-c\}|\,dx$.
- If $y<\psi(r')$ for some $r'<r$, then $\psi(s)\le y$ forces $s<r'$, so $s(y)\le r'<r$. Hence
  $|\{y\ge0:s(y)<r\}|\ge\psi(r-)$.
- $\psi(r-)=\psi(r)$ off a countable set. $\square$

**Proposition 1.1 (lower bounds for the constants).**
(i) If (a) holds with a constant $C$, then $C>2\pi$.
(ii) If (b) holds with a constant $K(p)$, then $K(p)\ge b_2(p)$. More precisely, for every $B,B'>0$ with
$B^{1/p}B'^{1/p'}<b_2(p)$ there is $f\not\equiv0$ satisfying the hypotheses of (b) pointwise.
(iii) (a) with $C$ implies (b) with $K(p)=C/2$, and (b) implies (c).

*Proof.*
- (i) Take $f(x)=e^{-\pi x^2}=\hat f(x)$. For $0<y<1$, $\{x<0:|f(x)|>y\}=(-r,0)$ with $e^{-\pi r^2}=y$. So
  $(f\chi_{\mathbb R_-})^*(t)=e^{-\pi t^2}$, and likewise for $\hat f$. Then
  $\alpha(a)=\beta(a)=\int_a^\infty e^{-2\pi t^2}dt\le e^{-2\pi a^2}/(4\pi a)$. With $a=b\to\infty$ and $C\le2\pi$,
  $e^{Cab}(\alpha+\beta)\le e^{(C-2\pi)a^2}/(2\pi a)\to0$ although $f\ne0$.
- (ii) Pointwise decay $|f(x)|\le Ce^{-B|x|^p}$ ($x<0$) gives $\{x<0:|f(x)|>Ce^{-Bt^p}\}\subset(-t,0)$. So $Ce^{-Bt^p}$
  majorizes $|f|$ in distribution on $\mathbb R_-$, and the same holds for $\hat f$.
  - Morgan's theorem (B) is sharp. For every pair with $B^{1/p}B'^{1/p'}<b_2(p)$ there is $f\in S$, $f\not\equiv0$, with
    $f=O(e^{-B|x|^p})$ and $\hat f=O(e^{-B'|x|^{p'}})$ as $x\to-\infty$. References: Morgan 1934; P005 §2.3, statement "Constants
    $b_1(p)$ and $b_2(p)$ are the best possible" (line 2158) and the construction $F(z)=P(z)P(-\alpha^{1/q}z)$ (lines
    2296–2331).
  - The construction gives $|F(x)|\le\exp\{-\beta\cos(\frac\pi q-\frac\pi2)x^q+o(x^q)\}$ with exactly critical ratio of
    decay to growth, so every strictly subcritical pair is realized.
  - For $p\in(1,2)$ use the symmetry $f\mapsto\overline{\hat f}$ and $b_2(p)=b_2(p')$.
  - For $p=2$ the Gaussian $e^{-\pi x^2}$ realizes $B=B'=\pi=b_2(2)$ itself.
- (iii) Let $\int_a^\infty\Phi^2\le C_1e^{-2Ba^p}$ and $\int_b^\infty\Psi^2\le C_1e^{-2B'b^{p'}}$.
  - Put $b=(Ba^p/B')^{1/p'}$. Then $B'b^{p'}=Ba^p$ and $ab=(B/B')^{1/p'}a^{p}$.
  - If $B^{1/p}B'^{1/p'}>C/2$ then $Cab=C(B/B')^{1/p'}a^p<2Ba^p$, so $e^{Cab}(\alpha+\beta)\to0$ and (a) gives $f\equiv0$.
  - (b) implies (c): if $\frac1p+\frac1q<1$ then $q>p'$, so $e^{-\varepsilon t^q}\le C_{B'}e^{-B't^{p'}}$ for every $B'$. $\square$

**Proposition 1.2 (trivial case T1).** Suppose $f\not\equiv0$ and either $f=0$ a.e. on some $(-\infty,-R)$ or $\hat f=0$ a.e. on
some $(-\infty,-R)$. Then $\liminf_{a,b\to\infty}e^{Cab}(\alpha(a)+\beta(b))>0$ for **every** $C>0$. Hence (a), (b) and (c)
hold trivially for such $f$.

*Proof.* First the case $f=0$ on $(-\infty,-R)$.
- $g(x):=f(x-R)$ vanishes on $\mathbb R_-$, so $\hat g(\xi)=e^{-2\pi iR\xi}\hat f(\xi)$ is the boundary function of
  $\int_0^\infty g(x)e^{-2\pi ix\zeta}dx\in H^2(\mathbb C_-)$, $\mathbb C_-=\{\operatorname{Im}\zeta<0\}$.
- A nonzero $H^2$ function of a half-plane has $\int_{\mathbb R}|\log|\hat g||\frac{d\xi}{1+\xi^2}<\infty$ (e.g. Garnett,
  *Bounded Analytic Functions*, Ch. II, Cor. 4.8 transferred to the half-plane; Koosis, *The Logarithmic Integral I*, Ch. III).
  Since $|\hat g|=|\hat f|$, we get $\int\log^-|\hat f|\,\frac{d\xi}{1+\xi^2}<\infty$.
- Let $\Psi=(\hat f\chi_{\mathbb R_-})^*$ and $b\ge1$. Then $\beta(b)\ge\int_b^{2b}\Psi^2\ge b\,\Psi(2b)^2$.
- The set $S_b=\{\xi<0:|\hat f(\xi)|>\Psi(2b)\}$ has measure $\le2b$. On $\mathbb R_-\setminus S_b$ we have
  $|\hat f|\le(\beta(b)/b)^{1/2}$.
- $1/(1+\xi^2)$ decreases in $|\xi|$, so $\int_{\mathbb R_-\setminus S_b}\frac{d\xi}{1+\xi^2}\ge\int_{2b}^\infty\frac{d\xi}{1+\xi^2}=\arctan\frac1{2b}\ge\frac{\pi}{8b}$,
  using concavity, $\arctan u\ge\frac\pi4u$ on $[0,1]$.
- Hence, when $\beta(b)<1$: $\int\log^-|\hat f|\frac{d\xi}{1+\xi^2}\ge\frac12\log\frac b{\beta(b)}\cdot\frac\pi{8b}\ge\frac{\pi}{16b}\log\frac1{\beta(b)}$.
- If $e^{Ca_kb_k}(\alpha(a_k)+\beta(b_k))\to0$ with $a_k,b_k\to\infty$, then $\log(1/\beta(b_k))\ge Ca_kb_k$ for large $k$. The
  left side is then $\ge\pi Ca_k/16\to\infty$, a contradiction.

If $\hat f=0$ on $(-\infty,-R)$:
- $h=e^{2\pi iRx}f$ has $\hat h=0$ on $\mathbb R_-$, so $h$ is the boundary function of an $H^2(\mathbb C_+)$ function and
  $|h|=|f|$.
- The same computation with $\alpha$, $(f\chi_{\mathbb R_-})^*$ and $a_k$ gives $\int\log^-|f|\frac{dx}{1+x^2}\ge\pi Cb_k/16\to\infty$. $\square$

**Proposition 1.3 (what $H^2$ allows on $\mathbb R_-$).** Let $\psi:[0,\infty)\to[0,\infty)$ be non-decreasing.
(i) If $f\in L^2(\mathbb R)$, $f\not\equiv0$, $f=0$ on $\mathbb R_-$, and $e^{-\psi}$ majorizes $|\hat f|$ in distribution on
$\mathbb R_-$, then $\int_0^\infty\psi(t)\frac{dt}{1+t^2}<\infty$.
(ii) Conversely, if $\int_0^\infty\psi(t)\frac{dt}{1+t^2}<\infty$, there is $f\in L^2(\mathbb R)$, $f\not\equiv0$, $f=0$ on
$\mathbb R_-$, with $|\hat f(\xi)|\le e^{-\psi(|\xi|)}$ for all $\xi<0$.
In particular $e^{-Bt}$ is impossible: under the support condition, $|\hat f|$ on $\mathbb R_-$ decays in distribution at most
subexponentially.

*Proof.*
- (i) Put $h(\xi):=\log^-|\hat f(-\xi)|$ for $\xi>0$. For $s$ with $\psi(s)>0$:
  $h(\xi)<\psi(s)\iff|\hat f(-\xi)|>e^{-\psi(s)}$, so $|\{h<\psi(s)\}|\le s$. (If $\psi(s)=0$ the set is empty.)
- Lemma R with $w=1/(1+\xi^2)$ on $(0,\infty)$ gives $\int_0^\infty\psi(t)\frac{dt}{1+t^2}\le\int\log^-|\hat f|\frac{d\xi}{1+\xi^2}<\infty$
  (Proposition 1.2).
- (ii) Let $W(\xi)=\psi(|\xi|)\mathbf 1_{\xi<0}+\log(1+\xi^2)$. Then $\int W\frac{d\xi}{1+\xi^2}<\infty$.
- Let $G$ be the outer function in $\mathbb C_-$ with $|G|=e^{-W}$ on $\mathbb R$. Since $|G|\le(1+\xi^2)^{-1}\in L^2$,
  $G\in H^2(\mathbb C_-)$.
- By Paley–Wiener, $G=\hat f$ for some $f\in L^2(\mathbb R_+)$, $f\ne0$, and $|\hat f(\xi)|\le e^{-\psi(|\xi|)}$ for $\xi<0$. $\square$

**Proposition 1.4 (no single-scale inequality; angle zero).**
(i) For every $a\ge\frac14$ and $\eta\in(0,1)$ there is $f$ with $\beta\equiv0$, $\int_{\mathbb R_-}|f|^2\ge\frac14$ and
$\alpha(a)\le\eta^2$.
(ii) There are $f_N$ with $f_N=0$ on $\mathbb R_-$, $\|f_N\|=1$ and $\int_{\mathbb R_-}|\hat f_N|^2\to0$.

*Proof.*
- (i) Let $f$ be the outer function in $\mathbb C_+$ with $|f|=1$ on $(-\frac14,\frac14)$ and $|f(x)|=\eta/(1+|x|)$ elsewhere.
  Then $\hat f=0$ on $\mathbb R_-$, so $\beta\equiv0$. Taking $E=(-\frac14,0)$ gives $\alpha(a)\le\alpha(\frac14)\le\eta^2$.
- (ii) Let $f_N=e^{2\pi iNx}g$ with $g\in L^2(\mathbb R_+)$ fixed, $\|g\|=1$. Then
  $\int_{\mathbb R_-}|\hat f_N|^2=\int_{-\infty}^{-N}|\hat g|^2\to0$. $\square$

So any theorem must concern one $f$ across scales, and by Proposition 1.2 its exceptional sets must reach $-\infty$ on **both**
sides. This is the open core.

## 2. Theorem M: sharp one-sided Morgan theorem with one condition in distribution

Throughout this section: $p\in(1,\infty)$, $q:=p'=\frac p{p-1}\in(1,\infty)$, $\gamma:=\pi/q\in(0,\pi)$, and
$$c_p(B):=(p-1)\Bigl(\frac{2\pi}p\Bigr)^{q}B^{-1/(p-1)},\qquad\text{so that}\qquad
\sup_{s>0}(2\pi\eta s-Bs^p)=c_p(B)\,\eta^{q}\quad(\eta>0).$$
The identity holds because the maximum is at $s_*=(2\pi\eta/(Bp))^{1/(p-1)}$, with value
$2\pi\eta s_*(1-\frac1p)=(p-1)(2\pi\eta/p)^{q}B^{-1/(p-1)}$.

**Theorem 2.1 (Theorem M).** Let $f\in L^2(\mathbb R)$ and $B,B'>0$. Assume:

**(H1)** (position-type decay of $f$ on $\mathbb R_-$) for every $\delta>0$ there is $C_\delta<\infty$ with
$\int_{-\infty}^0|f(x)|e^{2\pi\eta|x|}dx\le C_\delta\,e^{(c_p(B)+\delta)\eta^q}$ for all $\eta>0$;

**(H2)** (decay of $\hat f$ in distribution on $\mathbb R_-$) there are $C_0>0$ and $t_0>0$ with
$|\{\xi<0:\ |\hat f(\xi)|>C_0e^{-B't^q}\}|\le t$ for all $t\ge t_0$.

If $B^{1/p}B'^{1/q}>b_2(p)$, then $f=0$ a.e. The constant $b_2(p)$ cannot be replaced by any smaller number
(Proposition 1.1(ii)).

**Lemma 2.2.** (H1) holds in each of the following cases:
(i) $|f(x)|\le Ce^{-B|x|^p}$ for a.e. $x<0$;
(ii) $T(r):=\int_{-\infty}^{-r}|f|\le Ce^{-Br^p}$ for all $r\ge0$.

*Proof.* Let $\delta'\in(0,1)$. Since $2\pi\eta s-Bs^p=[2\pi\eta s-(1-\delta')Bs^p]-\delta'Bs^p\le c_p((1-\delta')B)\eta^q-\delta'Bs^p$
and $c_p((1-\delta')B)=(1-\delta')^{-1/(p-1)}c_p(B)$,
$$\int_0^\infty e^{2\pi\eta s-Bs^p}ds\le e^{(1-\delta')^{-1/(p-1)}c_p(B)\eta^q}\int_0^\infty e^{-\delta'Bs^p}ds .$$
Case (i) follows by choosing $\delta'$ small. For (ii), Tonelli gives
$\int_{-\infty}^0|f|e^{2\pi\eta|x|}=T(0)+\int_0^\infty2\pi\eta\,e^{2\pi\eta r}T(r)\,dr\le C+2\pi\eta C\int_0^\infty e^{2\pi\eta r-Br^p}dr$.
The factor $\eta$ is absorbed into $e^{\delta\eta^q/2}$. $\square$

**Lemma 2.3 (the constant).** $(c_p(B)\sin^q\gamma)^{1/q}=b_2(p)\,B^{-1/p}$. Hence
$B'>c_p(B)\sin^q\gamma\iff B^{1/p}B'^{1/q}>b_2(p)$.

*Proof.* $c_p(B)^{1/q}=(p-1)^{1/q}\frac{2\pi}pB^{-1/((p-1)q)}$ and $(p-1)q=p$. Moreover
$\frac{(p-1)^{1/q}}p=\frac{(p-1)^{1/q}}{p^{1/p}p^{1/q}}=\frac1{p^{1/p}(p/(p-1))^{1/q}}=\frac1{p^{1/p}q^{1/q}}$, and
$\sin\gamma=\sin\frac\pi{p'}$. $\square$

**The half-disc kernel.** For $U>1$ let $D_U^+=\{|w|<U,\ \operatorname{Im}w>0\}$. The harmonic measure of $D_U^+$ at $w_0=i$ has
density
$$k_U(u)=\frac{(U^2-1)(U^2-u^2)}{\pi(1+u^2)(U^4+u^2)}=\frac1\pi\Bigl[\frac1{1+u^2}-\frac{U^2}{U^4+u^2}\Bigr]\quad(-U<u<U),$$
$$a_U(\tau)=\frac{Y_U\sin\tau}{\pi(\cos^2\tau+Y_U^2)}\quad(w=Ue^{i\tau},\ 0<\tau<\pi),\qquad Y_U=\tfrac12(U-U^{-1}).$$
- Derivation: $w\mapsto-\frac12(w/U+U/w)$ maps $D_U^+$ conformally onto the upper half-plane. It sends $i$ to $iY_U$, the arc to
  $[-1,1]$ ($s=-\cos\tau$), and $(0,U)$, $(-U,0)$ to $(-\infty,-1]$, $[1,\infty)$. Pull back the half-plane Poisson kernel
  $\frac{Y_U}{\pi(s^2+Y_U^2)}$.
- The formulas are checked numerically in `code_A/check_halfdisc_kernel.py`: total mass 1 and reproduction of five harmonic
  functions, to 15 digits, for $U=2,7.5$.
- Bounds:
  - $0\le k_U(u)\le\frac1{\pi(1+u^2)}$, because $(U^2-1)(U^2-u^2)=U^4-U^2u^2-U^2+u^2\le U^4+u^2$;
  - $k_U(u)\ge\frac1\pi\bigl(\frac1{1+u^2}-\frac1{U^2}\bigr)$;
  - $a_U(\tau)\le\frac{\sin\tau}{\pi Y_U}=\frac{2U\sin\tau}{\pi(U^2-1)}\le\frac{8\sin\tau}{3\pi U}$ for $U\ge2$.

*Proof of Theorem 2.1.* Assume $f\not\equiv0$. By Lemma 2.3 and strictness, fix $\delta>0$ with
$(c_p(B)+\delta)\sin^q\gamma<B'$, and write $c:=c_p(B)$.

**Step 1 (analytic extension).** For $\zeta=\xi+i\eta$, $\eta>0$, put $G(\zeta)=\int_{\mathbb R}\overline{f(x)}e^{2\pi ix\zeta}dx$
and $G=G_-+G_+$, the integrals over $\mathbb R_-$ and $\mathbb R_+$. Since $|e^{2\pi ix\zeta}|=e^{-2\pi x\eta}$:
- $|G_-(\zeta)|\le\int_{-\infty}^0|f|e^{2\pi\eta|x|}\le C_\delta e^{(c+\delta)\eta^q}$ by (H1);
- $|G_+(\zeta)|\le\|f\|_2(4\pi\eta)^{-1/2}$ by Cauchy–Schwarz.

Both integrals converge locally uniformly in $\mathbb C_+$, so $G$ is analytic there, and
$$|G(\xi+i\eta)|\le C_\delta e^{(c+\delta)\eta^q}+\|f\|_2(4\pi\eta)^{-1/2}\qquad(\xi\in\mathbb R,\ \eta>0).\tag{2.1}$$
Boundary values:
- $\sup_\xi|G_-(\xi+i\eta)-G_-(\xi)|\le\int_{-\infty}^0|f|(e^{2\pi\eta|x|}-1)\to0$ as $\eta\downarrow0$, by dominated convergence
  with dominant $|f|e^{2\pi|x|}\in L^1(\mathbb R_-)$, i.e. (H1) at $\eta=1$.
- By Plancherel, $\|G_+(\cdot+i\eta)-G_+(\cdot)\|_{L^2(\mathbb R)}=\|f(e^{-2\pi\eta x}-1)\chi_{x>0}\|_2\to0$.
- Since $G_-(\cdot)+G_+(\cdot)=\overline{\hat f}$, $G(\cdot+i\eta)\to\overline{\hat f}$ in $L^2_{loc}$. Fix $\eta_j\downarrow0$ with
  $G(\xi+i\eta_j)\to\overline{\hat f(\xi)}$ for a.e. $\xi$.
- Since $f\not\equiv0$, $\hat f\not\equiv0$ and therefore $G\not\equiv0$.

**Step 2 (normalization by dilation).** For $\lambda>0$, $f_\lambda(x):=f(\lambda x)$ satisfies the hypotheses with:
- (H1) with $B_\lambda=\lambda^pB$, because $c_p(\lambda^pB)=\lambda^{-q}c_p(B)$ and
  $\int_{-\infty}^0|f(\lambda x)|e^{2\pi\eta|x|}dx=\lambda^{-1}\int_{-\infty}^0|f(y)|e^{2\pi(\eta/\lambda)|y|}dy$;
- (H2) with $B'_\lambda=\lambda^{-q}B'$, $C_0/\lambda$ and $\lambda t_0$, because $\hat f_\lambda(\xi)=\lambda^{-1}\hat f(\xi/\lambda)$.

Moreover:
- $B_\lambda^{1/p}B_\lambda'^{1/q}=B^{1/p}B'^{1/q}$, and the condition $(c+\delta)\sin^q\gamma<B'$ is scale invariant ($\delta$ scales
  with $c$);
- $G_\lambda(\zeta)=\lambda^{-1}G(\zeta/\lambda)$.

Let $z_*:=e^{i(\pi-\gamma/2)}$. The zeros of $G\not\equiv0$ are isolated, so $G(z_*/\lambda)\ne0$ for some $\lambda$. Replacing
$f$ by $f_\lambda$, we may assume $G(z_*)\neq0$.

**Step 3 (the sector).** Let $S=\{re^{i\theta}:r>0,\ \pi-\gamma<\theta<\pi\}\subset\mathbb C_+$, the sector of opening $\gamma$
adjacent to $\mathbb R_-$. The map $\Lambda(z)=(e^{-i(\pi-\gamma)}z)^q$ is a conformal bijection of $S$ onto
$\mathbb H=\{\operatorname{Im}w>0\}$, with inverse $Z(w)=e^{i(\pi-\gamma)}w^{1/q}$ (principal power on $\overline{\mathbb H}$).
- $Z(i)=e^{i(\pi-\gamma)}e^{i\pi/(2q)}=z_*$.
- For $u>0$: $Z(u)=u^{1/q}e^{i(\pi-\gamma)}$ and $\operatorname{Im}Z(u)=u^{1/q}\sin\gamma$.
- For $u<0$: $Z(u)=e^{i(\pi-\gamma)}|u|^{1/q}e^{i\pi/q}=-|u|^{1/q}$.
- On the arc: $Z(Ue^{i\tau})=U^{1/q}e^{i(\pi-\gamma+\tau/q)}$ with imaginary part $U^{1/q}\sin\frac{\pi-\tau}q$.

For $\varepsilon\in(0,1]$ put $G_\varepsilon(z)=G(z+i\varepsilon)$, analytic on $\{\operatorname{Im}z>-\varepsilon\}\supset\overline S$.
Then $H_\varepsilon=G_\varepsilon\circ Z$ is continuous on $\overline{\mathbb H}$ and analytic in $\mathbb H$. Since
$\log|H_\varepsilon|$ is subharmonic in $D_U^+$ and upper semicontinuous and bounded above on its closure,
$$\log|H_\varepsilon(i)|\le\int_{-U}^U\log|H_\varepsilon(u)|\,k_U(u)\,du+\int_0^\pi\log|H_\varepsilon(Ue^{i\tau})|\,a_U(\tau)\,d\tau.\tag{J}$$
(Apply the Poisson representation to $\max(\log|H_\varepsilon|,-M)$ and let $M\to\infty$ by monotone convergence.) Writing
$\log=\log^+-\log^-$ and dropping the non-positive terms $-\int_0^U\log^-|H_\varepsilon|k_U$ and $-\int\log^-|H_\varepsilon|a_U$:
$$\int_{-U}^0\log^-|H_\varepsilon|k_U\le-\log|H_\varepsilon(i)|+\underbrace{\int_0^U\log^+|H_\varepsilon|k_U}_{\text{ray}}
+\underbrace{\int_0^\pi\log^+|H_\varepsilon|a_U}_{\text{arc}}+\underbrace{\int_{-U}^0\log^+|H_\varepsilon|k_U}_{\text{neg.\ axis, }+}.\tag{2.2}$$
All constants $A_i$ below depend on $f,p,B,\delta$ but **not** on $U\ge2$ or $\varepsilon\in(0,1]$. We use
$\log^+(X+Y)\le\log2+\log^+X+\log^+Y$ and $\log^+x\le x^2$.

**Step 4a (ray, growth side).** For $u\ge0$ put $y_u=\operatorname{Im}(Z(u)+i\varepsilon)=u^{1/q}\sin\gamma+\varepsilon$. By (2.1),
$$\log^+|H_\varepsilon(u)|\le A+(c+\delta)y_u^q+\tfrac12\log^+(1/y_u).$$
- If $u\ge1$: $y_u\ge\sin\gamma$. By the mean value theorem ($\varepsilon\le1$, $x=u^{1/q}\sin\gamma\le u^{1/q}$),
  $y_u^q\le u\sin^q\gamma+q(u^{1/q}+1)^{q-1}\le u\sin^q\gamma+q2^{q-1}u^{1-1/q}$.
- If $0<u<1$: $y_u\le2$ and $y_u\ge u^{1/q}\sin\gamma$, so $\log^+|H_\varepsilon(u)|\le A'+\frac1{2q}\log\frac1u$.

With $k_U\le\frac1{\pi(1+u^2)}$, $\int_1^U\frac{u\,du}{1+u^2}\le\log U$ and $\int_1^\infty\frac{u^{1-1/q}}{1+u^2}du<\infty$:
$$\text{ray}\le\frac{(c+\delta)\sin^q\gamma}{\pi}\log U+A_1 .$$

**Step 4b (arc).** Here $\operatorname{Im}(Z(Ue^{i\tau})+i\varepsilon)\in[U^{1/q}\sin\frac{\pi-\tau}q,\ U^{1/q}+1]$, and
$\sin\frac{\pi-\tau}q\ge\frac{\pi-\tau}\pi\sin\gamma$ (concavity of $\sin$ on $[0,\gamma]$). Hence
$$\log^+|H_\varepsilon|\le A''+(c+\delta)(U^{1/q}+1)^q+\tfrac12\log\tfrac\pi{\pi-\tau}\le A''+(c+\delta)2^qU+\tfrac12\log\tfrac\pi{\pi-\tau}.$$
Using $a_U\le\frac{8\sin\tau}{3\pi U}$ and $\int_0^\pi\sin\tau\log\frac\pi{\pi-\tau}d\tau\le\pi\int_0^1\log\frac1s\,ds=\pi$, we get
$\text{arc}\le\frac8{3\pi U}\bigl(2A''+2^{q+1}(c+\delta)U+\frac\pi2\bigr)\le A_2$.

**Step 4c (negative axis, $\log^+$).** For $u<0$, $H_\varepsilon(u)=G_-(-|u|^{1/q}+i\varepsilon)+G_+(-|u|^{1/q}+i\varepsilon)$ and
$|G_-|\le C_\delta e^{c+\delta}=:A_4$. So $\log^+|H_\varepsilon|\le A_5+|G_+(-|u|^{1/q}+i\varepsilon)|^2$. Substituting
$u=-r^q$ and using $\frac{r^{q-1}}{1+r^{2q}}\le1$:
$$\int_{-U}^0\log^+|H_\varepsilon|k_U\le A_5+\frac q\pi\int_0^\infty|G_+(-r+i\varepsilon)|^2\frac{r^{q-1}dr}{1+r^{2q}}\le A_5+\frac q\pi\|f\|_2^2=:A_3,$$
since $\|G_+(\cdot+i\varepsilon)\|_{L^2}=\|fe^{-2\pi\varepsilon x}\chi_{x>0}\|_2\le\|f\|_2$.

**Step 5 (limit $\varepsilon\to0$).** Take $\varepsilon=\eta_j$.
- $H_{\eta_j}(i)=G(z_*+i\eta_j)\to G(z_*)\ne0$.
- For a.e. $u<0$, $H_{\eta_j}(u)\to\overline{\hat f(-|u|^{1/q})}$, because $u\mapsto-|u|^{1/q}$ is a $C^1$-diffeomorphism of
  $\mathbb R_-$ and preserves null sets.
- $\log^-:[0,\infty)\to[0,\infty]$ is continuous, so Fatou's lemma applied to the left side of (2.2) gives, for every $U\ge2$,
$$\int_{-U}^0\log^-\bigl|\hat f(-|u|^{1/q})\bigr|\,k_U(u)\,du\le A_6+\frac{(c+\delta)\sin^q\gamma}\pi\log U,\qquad A_6:=-\log|G(z_*)|+A_1+A_2+A_3.\tag{2.3}$$

**Step 6 (lower bound from (H2) via Lemma R).** Substitute $u=-r^q$ and put $R:=U^{1/q}$ and $h(r):=\log^-|\hat f(-r)|$. Using
$k_U(r^q)\,qr^{q-1}\ge m_R(r):=\frac q\pi\max\bigl\{0,\ r^{q-1}\bigl(\frac1{1+r^{2q}}-\frac1{R^{2q}}\bigr)\bigr\}$, the left side of
(2.3) is $\ge\int_1^Rh\,m_R$.
- $m_R$ is non-increasing on $[1,R]$. Indeed $\frac d{dr}\frac{r^{q-1}}{1+r^{2q}}=\frac{r^{q-2}[(q-1)-(q+1)r^{2q}]}{(1+r^{2q})^2}<0$
  for $r\ge1$; $-r^{q-1}R^{-2q}$ is decreasing; and $\max\{0,\cdot\}$ preserves monotonicity.
- Put $\psi_0(s)=\max\{0,B's^q-\log C_0\}$ for $s\ge t_0$ and $\psi_0(s)=0$ for $s<t_0$; it is non-decreasing.
- If $\psi_0(s)>0$, then $h(r)<\psi_0(s)\iff|\hat f(-r)|>C_0e^{-B's^q}$, because $C_0e^{-B's^q}<1$ and $h=\log^-|\hat f|$. So
  $|\{r\in(1,R):h(r)<\psi_0(s)\}|\le s$ by (H2). If $\psi_0(s)=0$ the set is empty.
- Lemma R on $(1,R)$ gives $\int_1^Rh\,m_R\ge\int_1^Rm_R(r)\psi_0(r-1)dr\ge B'\int_{1+t_0}^Rm_R(r)(r-1)^qdr-\log^+C_0\int_1^\infty m_R$.

The two integrals:
- $\int_1^\infty m_R\le\frac q\pi\int_1^\infty r^{-q-1}dr=\frac1\pi$.
- With $r_2:=\max(2,1+t_0)$, and since $\max\{0,x\}\ge x$ and $(r-1)^q\le r^q$:
$$\int_{1+t_0}^Rm_R(r)(r-1)^qdr\ge\frac q\pi\Bigl[\int_{r_2}^R\frac{r^{q-1}(r-1)^q}{1+r^{2q}}dr-\int_0^R\frac{r^{2q-1}}{R^{2q}}dr\Bigr].$$
- For $r\ge2$, Bernoulli's inequality gives $\frac{r^{q-1}(r-1)^q}{1+r^{2q}}=\frac1r(1-\frac1r)^q\frac{r^{2q}}{1+r^{2q}}\ge\frac1r\bigl(1-\frac qr-r^{-2q}\bigr)$.
  So the first integral is $\ge\log R-\log r_2-\frac q2-1$; the second equals $\frac1{2q}$.

Since $q\log R=\log U$, the left side of (2.3) is $\ge\frac{B'}\pi\log U-A_7$.

**Step 7 (conclusion).** $\frac{B'}\pi\log U-A_7\le A_6+\frac{(c+\delta)\sin^q\gamma}\pi\log U$ for all $U\ge2$, with
$(c+\delta)\sin^q\gamma<B'$. Letting $U\to\infty$ gives a contradiction. Hence $f\equiv0$. $\blacksquare$

**Corollary 2.4 (roles exchanged).** Let $|f|$ have distribution majorant $C_0e^{-Bt^p}$ on $\mathbb R_-$ (for $t\ge t_0$), and
let $\hat f$ satisfy (H1) with exponent $p'$ and constant $B'$. For example, $|\hat f(\xi)|\le Ce^{-B'|\xi|^{p'}}$ for a.e.
$\xi<0$, or $\int_{-\infty}^{-r}|\hat f|\le Ce^{-B'r^{p'}}$. If $B^{1/p}B'^{1/p'}>b_2(p)$, then $f\equiv0$.

*Proof.* $g:=\overline{\hat f}$ satisfies $|g|=|\hat f|$ and $\hat g=\bar f$ a.e. Apply Theorem 2.1 to $g$ with $p'$ in place of
$p$; use $b_2(p')=b_2(p)$. $\square$

**Corollary 2.5 (order level).** Suppose one side has position-type decay of order $p$: pointwise $O(e^{-\varepsilon|x|^p})$ on
$\mathbb R_-$, or the $L^1$-tail form. Suppose the other side decays in distribution on $\mathbb R_-$ like
$O(e^{-\varepsilon t^{q}})$, with $\frac1p+\frac1q<1$. Then $f\equiv0$.

*Proof.* $q>p'$, so $e^{-\varepsilon t^q}\le C_{B'}e^{-B't^{p'}}$ for every $B'$. Take $B'$ with
$\varepsilon^{1/p}B'^{1/p'}>b_2(p)$ and apply Theorem 2.1 or Corollary 2.4. $\square$

**Corollary 2.6 (doubly distributional, localized on one side).** Let $\Phi(t)=C_0e^{-Bt^p}$ majorize $|f|$ in distribution on
$\mathbb R_-$ with **$K$-localized exceptional sets**: $\{x<0:|f(x)|>\Phi(t)\}\subset[-Kt,0]$ a.e., for $t\ge t_0$, with $K\ge1$.
Let $\Psi(t)=C_0e^{-B't^{p'}}$ majorize $|\hat f|$ in distribution on $\mathbb R_-$. If $B^{1/p}B'^{1/p'}>K\,b_2(p)$, then
$f\equiv0$. The same holds with the roles of $f$ and $\hat f$ exchanged. With polynomial localization
$\{x<0:|f|>\Phi(t)\}\subset[-Kt^\gamma,0]$ ($1\le\gamma<p$) and $\Psi=O(e^{-\varepsilon t^q})$, $f\equiv0$ as soon as
$\frac\gamma p+\frac1q<1$.

*Proof.* For a.e. $x<-Kt_0$ and all rational $t\in[t_0,|x|/K)$, $|f(x)|\le\Phi(t)$. By continuity of $\Phi$,
$|f(x)|\le\Phi(|x|/K)=C_0e^{-(BK^{-p})|x|^p}$. The piece on $[-Kt_0,0]$ contributes at most
$e^{2\pi\eta Kt_0}(Kt_0)^{1/2}\|f\|_2\le C'_\delta e^{\delta\eta^q}$ to (H1), since $q>1$. So (H1) holds with $BK^{-p}$ (Lemma 2.2),
and Theorem 2.1 applies when $(BK^{-p})^{1/p}B'^{1/p'}>b_2(p)$. For polynomial localization one gets pointwise decay of order
$p/\gamma>1$; apply Corollary 2.5. $\square$

**Remark 2.7 (Hardy form; the Gaussian is exactly critical).**
- For $p=2$: $b_2(2)=\pi$. With $B=\pi A$ and $B'=\pi A'$, Theorem M reads: $|f(x)|\le Ce^{-\pi Ax^2}$ for $x<0$ and
  $|\{\xi<0:|\hat f(\xi)|>Ce^{-\pi A't^2}\}|\le t$ ($t\ge t_0$) with $AA'>1$ imply $f\equiv0$. The pair $f=e^{-\pi Ax^2}$,
  $A'=1/A$ shows that $AA'=1$ is not enough.
- In the proof, for $f=e^{-\pi x^2}$ (so $c=\pi=B'$, $\gamma=\pi/2$) one has $Z(w)^2=-w$ and $H(w)=e^{\pi w}$. Then
  $\log|H|=\pi\operatorname{Re}w$ is harmonic and (J) is an identity:
  - the ray contributes $+\log U$;
  - the negative axis contributes $-\log U$;
  - the arc contributes $\int2\cos\tau\sin\tau=0$ in the limit.
- So both logarithmic coefficients in Step 7 are attained by the extremal function: the argument loses nothing.

**Remark 2.8 (why the sector).** Running the same argument in the half-plane (Carleman's formula in $\mathbb C_+$, with no power
map) gives only $B^{1/p}B'^{1/p'}>\frac{2\pi}p[(p-1)(p'^2-1)J_{p'}]^{1/p'}$, where $J_s=\int_0^\pi\sin^{s+1}\theta\,d\theta$; this is
$2\pi$ for $p=2$.
- In the sector of opening $\pi/p'$ the harmonic-measure weight on both boundary rays is $\asymp r^{-p'-1}dr$. Hence:
  - the distributional decay $e^{-B'r^{p'}}$ contributes $\frac{B'}\pi\log U$, even after the worst rearrangement (which only
    shifts $r$ by $1$, Lemma R);
  - the growth on the other ray contributes $\frac{c\sin^{p'}\gamma}\pi\log U$;
  - the arc contributes $O(1)$.
- This replaces Phragmén–Lindelöf, which needs pointwise boundary bounds, with no loss in the constant.

**Remark 2.9 (relation to known results).**
- Morgan (1934), Bonami–Demange and Demange 2009 (Thm 1.6.5) assume pointwise or $S'$-weighted conditions on **both** sides.
  These are not rearrangement invariant: $|\hat f|$ may not be $\gtrsim1$ on a set of measure $1$ placed arbitrarily far out.
- In Theorem M the $\hat f$-condition is rearrangement invariant on $\mathbb R_-$, and the $f$-condition can be an $L^1$-tail
  bound.
- I found no statement of this kind in the sources of `NOTE.md` §3. Novelty must be checked by the literature role; Carleman /
  Nevanlinna formulas in angles are classical (e.g. Levin, *Distribution of Zeros of Entire Functions*, Ch. V; Goldberg–Ostrovskii,
  Ch. I).

## 3. The doubly distributional case: a single-scale quantitative (AB−) and where it stops

Notation as in `NOTE.md` §2, with $\|f\|_2=1$. For measurable $E,\Sigma\subset\mathbb R_-$ put
$\alpha_E:=\int_{\mathbb R_-\setminus E}|f|^2$ and $\beta_\Sigma:=\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2$; so
$\alpha(a)=\inf_{|E|\le a}\alpha_E$ and $\beta(b)=\inf_{|\Sigma|\le b}\beta_\Sigma$.

**Proposition 3.1 (single-scale quantitative form of the (AB−) construction)** [proved]. Data and parameters:
- $L>0$ and $\lambda\ge0$; $I=(-L,0)$ and $f_\lambda(x)=e^{2\pi i\lambda x}f(x)$.
- $\Sigma':=(\Sigma\cap(-\infty,-\lambda))+\lambda\subset\mathbb R_-$.
- $\sigma:=L\,\bigl|\bigl(\Sigma'+\tfrac1L\mathbb Z\bigr)\cap(0,\tfrac1L)\bigr|$, the covered fraction of the $\frac1L$-periodization of
  $\Sigma'$. Then $\sigma\le L|\Sigma'|=L|\Sigma\cap(-\infty,-\lambda)|$. Assume $\sigma<1$ and put $\kappa:=\frac\sigma{1-\sigma}$.
- $E_L:=E\cap(-\infty,-L)$ and $e:=I\cap\bigcup_{k\ge1}(E_L+kL)$, so that $|e|\le|E_L|$.

Then for every $\rho\in(0,1)$ and $\eta>0$ there is $\Phi\in H^2(\mathbb C_+)$ (i.e. $\hat\Phi$ supported in $[0,\infty)$) with
$$\|\Phi\|_{H^2}\le\rho^{-\kappa},\qquad
\|\Phi-f_\lambda\|_{L^2(I\setminus e)}\le(1+\eta)\rho+\rho^{-\kappa}\bigl(\alpha_E^{1/2}+\beta_\Sigma^{1/2}\bigr).$$
Moreover $\Phi=(q\hat f_\lambda\chi_{[0,\infty)})^\vee$ with $q(\xi)=\sum_{k=0}^nq_ke^{-2\pi ikL\xi}$, $q_0=1$, $|q|\le\rho^{-\kappa}$.

*Proof.* Let $\Sigma'_1:=\Sigma'+\frac1L\mathbb Z$ and $T:=\{t\in\mathbb R/\mathbb Z:\ t/L\in\Sigma'_1\}$, a set of measure $\sigma$. Let $Q$ be the
outer function in the unit disc with $|Q(e^{2\pi it})|=\rho$ on $T$ and $\rho^{-\kappa}$ off $T$. Then:
- $\log|Q(0)|=\sigma\log\rho-(1-\sigma)\kappa\log\rho=0$, so after a unimodular normalization $Q(0)=1$;
- $\sup_{\mathbb D}|Q|\le\rho^{-\kappa}$, by the maximum principle for the Poisson integral of $\log|Q|$.

Let $Q_n$ be the Fejér means of $Q$. They satisfy:
- $|Q_n|\le\rho^{-\kappa}$, since the Fejér kernel is positive with mass $1$;
- $Q_n(0)=1$, since the zeroth coefficient is unchanged;
- $Q_n\to Q$ a.e. on $\partial\mathbb D$ (Fejér's theorem at Lebesgue points of the bounded boundary function).

Put $q(\xi):=\overline{Q_n(e^{2\pi iL\xi})}=\sum_{k=0}^nq_ke^{-2\pi ikL\xi}$, so $q_0=1$ and $|q|\le\rho^{-\kappa}$. Then
$(q\hat g)^\vee(x)=\sum_kq_kg(x-kL)$ for every $g\in L^2$.

*Spectral side.*
- On $\Sigma'$ we have $|Q(e^{2\pi iL\xi})|=\rho$. Dominated convergence (dominant $\rho^{-2\kappa}|\hat f_\lambda|^2$) gives
  $\int_{\Sigma'}|q\hat f_\lambda|^2\to\rho^2\int_{\Sigma'}|\hat f_\lambda|^2\le\rho^2$. Fix $n$ with
  $\|q\hat f_\lambda\chi_{\Sigma'}\|_2\le(1+\eta)\rho$.
- Since $\hat f_\lambda(\xi)=\hat f(\xi-\lambda)$ and $\xi\in\mathbb R_-\setminus\Sigma'\iff\xi-\lambda\in(-\infty,-\lambda)\setminus\Sigma$,
  $$\|q\hat f_\lambda\chi_{\mathbb R_-\setminus\Sigma'}\|_2\le\rho^{-\kappa}\Bigl(\int_{(-\infty,-\lambda)\setminus\Sigma}|\hat f|^2\Bigr)^{1/2}\le\rho^{-\kappa}\beta_\Sigma^{1/2}.$$
- Hence $\|\Phi-(q\hat f_\lambda)^\vee\|_2=\|q\hat f_\lambda\chi_{\mathbb R_-}\|_2\le(1+\eta)\rho+\rho^{-\kappa}\beta_\Sigma^{1/2}$, and
  $\|\Phi\|_2\le\|q\|_\infty\|f\|_2\le\rho^{-\kappa}$.

*Time side.* For $x\in I$ and $k\ge1$, $x-kL\in(-(k+1)L,-kL)\subset(-\infty,-L)$. Write
$f_\lambda\chi_{(-\infty,-L)}=g_1+h$ with $g_1=f_\lambda\chi_{E_L}$ and $h=f_\lambda\chi_{(-\infty,-L)\setminus E}$. For
$x\in I\setminus e$ and $k\ge1$, $g_1(x-kL)=0$. Since $h=0$ on $I$,
$$(q\hat f_\lambda)^\vee(x)-f_\lambda(x)=\sum_{k\ge1}q_kh(x-kL)=(q\hat h)^\vee(x)\qquad(x\in I\setminus e).$$
So $\|(q\hat f_\lambda)^\vee-f_\lambda\|_{L^2(I\setminus e)}\le\rho^{-\kappa}\|h\|_2\le\rho^{-\kappa}\alpha_E^{1/2}$.

Finally $|e|\le\sum_{k\ge1}|E_L\cap(-(k+1)L,-kL)|=|E_L|$. $\square$

**Remark 3.2 (recovering (AB−)).** If $\alpha_E=\beta_\Sigma=0$, i.e. exact supports of finite measure, then by dilation and
modulation we can reach $L=1$, $|E_L|\le\frac\delta2|E\cap I|$ and $\sigma\le\frac17$, so $\kappa\le\frac16$. Proposition 3.1 then gives
exactly the hypotheses of Lemma 2.6 of P005 (errors $O(\rho)$, norms $O(\rho^{-1/6})$), and Nazarov's proof concludes. The
**same** $(L,\lambda,e)$ works for every $\rho$; this is what makes the limit $\rho\to0$ possible.

**Why Proposition 3.1 does not close the doubly distributional case.** In the distributional setting the sets $E=E_a$ and
$\Sigma=\Sigma_b$ must grow along the scales $(a_k,b_k)\to\infty$, so $(L,\lambda,e)$ must change with $k$. Three things go wrong.

(O1) **The modulation is not controlled by the data** [proved, Example 3.3]. A useful choice needs $\kappa$ bounded
($\sigma$ bounded away from $1$) while $\beta_\Sigma\to0$.
- $L|\Sigma_b\cap(-\infty,-\lambda)|$ small is sufficient for this.
- Example 3.3 shows that, in general, $\lambda$ must also pass the far components of $\Sigma_b$.
- The quantities $a,b,\alpha(a),\beta(b)$ do not bound the position of those components.

(O2) **The modulation enters exponentially** [heuristic]. The approximant approximates $e^{2\pi i\lambda x}f$, not $f$.
- Approximants at two scales can be compared only after multiplying by $e^{2\pi i(\lambda_k-\lambda_{k'})z}$, which is
  bounded in $\mathbb C_+$ only when $\lambda_k\ge\lambda_{k'}$.
- Interior (two-constants) information about $f$ itself carries the factor $e^{2\pi\lambda\operatorname{Im}z}$.
- A comparison of scales therefore needs smallness of order $e^{-c\lambda(b)L}$. In the hybrid (D3), with
  $|\operatorname{supp}_-f|<\infty$ and spectrum small in distribution, this means $\beta(b)\le e^{-K\lambda(b)L}$, which is not
  implied by $\beta(b)\le e^{-Cab}$.

(O3) **No lower bound for the approximant at a fixed scale** [proved, Proposition 1.4 / T2].
- The far part $E_L$ of the time exceptional set can carry most of the mass of $f$ on $\mathbb R_-$, and it reaches $I$ only
  through the small set $e$.
- An $H^2$ function can be $O(\varepsilon)$ on most of $I$ and $\asymp1$ on a set of measure $a$, with norm $O(1)$.
- So a single scale yields no contradiction. A multi-scale argument needs the windows $I_k$, the bad sets $e_k$ and the
  modulations $\lambda_k$ to be consistent across $k$. In (AB−) all three are fixed once and for all.

**Example 3.3 (unbounded modulation with uniform distributional data)** [proved]. Let $\gamma(x)=e^{-\pi x^2}$ (so
$\hat\gamma=\gamma$), $0<\delta\le\frac12$, $X\ge X_0(\delta)$, and
$$f_X(x)=\gamma(x)\bigl(1+\delta e^{-2\pi iXx}\bigr),\qquad\hat f_X(\xi)=\gamma(\xi)+\delta\gamma(\xi+X).$$
- **Time side, uniform in $X$.** $|f_X|\le(1+\delta)\gamma$ pointwise. So $(f_X\chi_{\mathbb R_-})^*(t)\le\frac32e^{-\pi t^2}$
  and $\alpha_{f_X}(a)\le\frac94\int_a^\infty e^{-2\pi t^2}dt$.
- **Frequency side, uniform in $X$.** For $0<s<1$,
  $$|\{\xi<0:|\hat f_X|>s\}|\le|\{\xi<0:\gamma>s/2\}|+|\{\delta\gamma(\cdot+X)>s/2\}|\le3\sqrt{\log(2/s)/\pi}.$$
  So $\Psi(t)=2e^{-\pi t^2/9}$ is a distribution majorant of $\hat f_X$ on $\mathbb R_-$, for all $X$.
- **The modulation is forced to be large.** Let $r_\delta>0$ with $\gamma(r_\delta)=\frac34$ and $J:=(-X-r_\delta,-X+r_\delta)$.
  For $X\ge X_0(\delta)$ and $\xi\in J$ we have $\gamma(\xi)\le\delta/4$, hence $|\hat f_X(\xi)|\ge\frac\delta2$. So every
  $\Sigma\subset\mathbb R_-$ satisfies $|J\setminus\Sigma|\le4\beta_\Sigma/\delta^2$.
  - Suppose $\lambda\le X-r_\delta$ and $L\ge1/(2r_\delta)$. Then $J+\lambda\subset\mathbb R_-$ contains a full period of length
    $\frac1L$, covered by $\Sigma'$ up to measure $4\beta_\Sigma/\delta^2$.
  - Hence $1-\sigma\le4L\beta_\Sigma/\delta^2$, i.e. $\kappa\ge\frac{\delta^2}{4L\beta_\Sigma}-1$.
  - The errors in Proposition 3.1 require $\beta_\Sigma\to0$, and then the norm bound $\rho^{-\kappa}$ explodes. Useful
    parameters therefore require $\lambda>X-r_\delta$.

Thus $\lambda$ cannot be bounded in terms of $(a,b,\alpha(a),\beta(b))$, even with pointwise control on the time side. This
$f_X$ is of course covered by Theorem M with the roles exchanged (Corollary 2.4), since its time side is pointwise
Gaussian. The doubly scattered version adds far time bumps $c_j\gamma(x+Y_j)$. Every Gaussian bump eventually costs its full
width at deep levels, so Gaussian-type majorants allow only **finitely many** far bumps (Remark 4.4), at free positions
$X_j,Y_j$.
- For one fixed $f$ of this kind the far ends of $\Sigma_b$ stay bounded, and so do the modulations $\lambda_k$.
- So (O1) obstructs **uniform** quantitative estimates. For a single $f$, unbounded $\lambda_k$ means infinitely many
  escaping far components, which is exactly the failure of (LOC) in §4.

## 4. Reductions of the open core to a localization lemma

**Definition.** Let $\Phi$ be decreasing. The exceptional sets of $(f,\Phi)$ on $\mathbb R_-$ are **$K$-localized around
finitely many centers** if there are $y_1,\dots,y_N\le0$ and $t_0$ such that for all $t\ge t_0$
$$\{x<0:\ |f(x)|>\Phi(t)\}\subset\bigcup_{i=1}^N[y_i-Kt,\ y_i+Kt]\quad\text{up to a null set.}$$
$N$ and the centers may depend on $f$. For $N=1$, $y_1=0$ this is the $K$-localization of Corollary 2.6. The same definition
applies to $(\hat f,\Psi)$.

**Proposition 4.1 (finitely many centers suffice)** [proved]. Let $\Phi(t)=C_0e^{-Bt^p}$ and $\Psi(t)=C_0e^{-B't^{p'}}$
majorize $|f|$, resp. $|\hat f|$, in distribution on $\mathbb R_-$. Assume the exceptional sets of $(f,\Phi)$ are $K$-localized
around finitely many centers. If $B^{1/p}B'^{1/p'}>K\,b_2(p)$, then $f\equiv0$. The same holds with the roles of $f$ and $\hat f$
exchanged.

*Proof.* Let $Y=\max_i|y_i|$ and take a.e. $x<-Y-Kt_0$, so $d:=|x|-Y\le\operatorname{dist}(x,\{y_i\})$.
- For every rational $t\in[t_0,d/K)$, $x$ lies outside the union, so $|f(x)|\le\Phi(t)$. Letting $t\uparrow d/K$ gives
  $|f(x)|\le C_0e^{-BK^{-p}(|x|-Y)^p}$.
- By convexity, $|x|^p\le\theta^{1-p}(|x|-Y)^p+(1-\theta)^{1-p}Y^p$ for $\theta\in(0,1)$. Hence
  $(|x|-Y)^p\ge\theta^{p-1}|x|^p-C_\theta Y^p$, and we get pointwise decay with constant $\theta^{p-1}BK^{-p}$ on
  $(-\infty,-Y-Kt_0)$.
- The bounded piece $[-Y-Kt_0,0]$ contributes at most $e^{2\pi\eta(Y+Kt_0)}(Y+Kt_0)^{1/2}\|f\|_2\le C_\delta e^{\delta\eta^q}$ to (H1).

Lemma 2.2(i) and continuity of $c_p$ in $B$ then give (H1) with $BK^{-p}$. Theorem 2.1 applies, since
$(BK^{-p})^{1/p}B'^{1/p'}=B^{1/p}B'^{1/p'}/K$. $\square$

**(LOC) Localization lemma (missing)** [open]. *For $p\in(1,\infty)$ there is $K=K(p)$ such that: if $|f|$ and $|\hat f|$
have distribution majorants $C_0e^{-Bt^p}$, resp. $C_0e^{-B't^{p'}}$, on $\mathbb R_-$, then for at least one of $f,\hat f$ the
exceptional sets are $K$-localized around finitely many centers.*

By Proposition 4.1, **(LOC) implies (b) with $K(p)=K\,b_2(p)$**, and hence (c) [proved implication].

Remarks:
- Only "at least one side" is asked. Example 3.3 has a far frequency bump and a localized time side; the doubly scattered
  version has bumps on both sides, but only finitely many.
- If (b) is true, (LOC) holds vacuously above the threshold. (LOC) is meant as a **structural** statement for all
  $B,B'>0$, with $N$ allowed to depend on $f$; Remark 4.4 gives the heuristic count $N\lesssim\pi/\sqrt{BB'}$.

**(LOC′) Decomposition form (weaker, still missing)** [open]. *There is $K=K(p)$ such that: under the hypotheses of (LOC),
$f\chi_{\mathbb R_-}=f_1+f_2$ with*
- *(i) $f_1$ satisfying (H1) with constant $BK^{-p}$;*
- *(ii) $\hat f-\hat f_2$ having distribution majorant $C_1e^{-B'K^{-p'}t^{p'}}$ on $\mathbb R_-$.*

(LOC) implies (LOC′): take $f_2=0$ and use the proof of Proposition 4.1.

**Proposition 4.2.** (LOC′) implies (b) with $K(p)=K^2b_2(p)$ [proved].

*Proof.* Let $\tilde f:=f-f_2\in L^2$. On $\mathbb R_-$, $\tilde f=f_1$, which satisfies (H1) with $BK^{-p}$. Moreover
$\hat{\tilde f}=\hat f-\hat f_2$ satisfies (H2) with $B'K^{-p'}$. Since
$(BK^{-p})^{1/p}(B'K^{-p'})^{1/p'}=B^{1/p}B'^{1/p'}/K^2>b_2(p)$, Theorem 2.1 gives $\tilde f\equiv0$. Then:
- $f=f_2$ is supported in $\overline{\mathbb R_-}$, so $\hat f$ is the boundary value of an $H^2(\mathbb C_+)$ function and
  $\int|\log|\hat f||\frac{d\xi}{1+\xi^2}<\infty$ unless $\hat f\equiv0$.
- But $\hat f=\hat{\tilde f}+\hat f_2=\hat f_2$ has distribution majorant $C_1e^{-B'K^{-p'}t^{p'}}$ on $\mathbb R_-$, with $p'>1$.
  By the rearrangement argument of Proposition 1.3 (necessity), $\int_{\mathbb R_-}\log^-|\hat f|\frac{d\xi}{1+\xi^2}=\infty$.
- Hence $f\equiv0$. $\square$

**Remark 4.3 (failed route: removing the modulation with separated shifts)** [failed; obstruction proved].
- Obstruction (O1) would disappear with a multiplier $q=1+\sum_jc_je^{-2\pi is_j\xi}$ ($s_1\ge L$, $s_{j+1}-s_j\ge L$) such that
  $|q|\le\rho$ on $\Sigma$ itself and $\|q\|_\infty\le e^{O(Lb)}\rho^{-\kappa}$. The time side would survive, because the windows
  $I-s_j$ are disjoint and so $|I\cap\bigcup_j(E_L+s_j)|\le|E_L|$.
- **Such $q$ do not exist** once $\Sigma$ contains an interval $J$ with $L|J|>1$. The frequencies $\{0\}\cup\{s_j\}$ are
  $L$-separated, so Ingham's inequality (Ingham, Math. Z. 41 (1936); gaps $\ge L$, interval length $>1/L$) gives
  $\int_J|q|^2\ge c(L|J|)\,(1+\sum|c_j|^2)\ge c(L|J|)>0$, uniformly in the frequencies. This is incompatible with $|q|\le\rho$
  on $J$ for small $\rho$.
- Allowing gaps $g<L$ makes the windows $I-s_j$ overlap up to $\lceil L/g\rceil$ times, so $|e|\le\lceil L/g\rceil|E_L|$. Ingham
  forces $g\lesssim1/b$ for intervals of length $b$, which gives $|e|\lesssim Lb\,|E_L|$. This is $\ll L$ only if
  $|E_L|\ll1/b$.
- So the separated-shift route also requires localization: the far part of the time exceptional set must be a fraction
  $\ll1/(ab)$ of it. This is a quantitative form of hypothesis b) in the proof of (AB−).
- Jessen's theorem ($M(\log|q|)\ge\log|q_0|=0$ for such one-sided almost-periodic polynomials) gives no obstruction for sets of
  finite measure. The obstruction is local (Ingham), not global.

**Remark 4.4 (evidence for (LOC): an atom count)** [heuristic, $p=2$]. Test (LOC) on finite sums of Gaussian atoms
$c\,e^{2\pi iXx}e^{-\pi(x-y)^2/w^2}$ with incoherent phases. A one-sided majorant $e^{-Bt^2}$ is a level-by-level budget of
measure: at level $s$ the exceptional set may have measure $\sqrt{\log(1/s)/B}$.
- Costs per atom at deep levels:
  - an atom centered at $y=0$ costs one-sided width $w\sqrt{\log(1/s)/\pi}$;
  - an atom centered at $y\ll0$ costs the two-sided width $2w\sqrt{\log(1/s)/\pi}$;
  - in frequency the costs are the same with $w\leftrightarrow1/w$ and $y\leftrightarrow-X$;
  - modulating a far time atom to $X\gg0$ only postpones its frequency spill onto $\mathbb R_-$ to deeper levels; it does not
    reduce it.
- Time widths of separated atoms add.
- Consequences of the count:
  - a configuration with at least one far atom (in time or in frequency) needs $\sqrt{BB'}\le\pi/2$;
  - $N$ far time atoms need $\sqrt{BB'}\le\pi/(2N)$;
  - only the centered Gaussian reaches $\sqrt{BB'}=\pi=b_2(2)$.
- This suggests (LOC) with $K=1$ and $N=1$ in the window $\pi/2<\sqrt{BB'}$, and hence the **sharp** answer $K(2)=b_2(2)$ in
  (b).
- The heuristic ignores cancellations between atoms. Controlling those (an almost-orthogonality / large-sieve estimate for
  one-sided concentration) is exactly what a proof of (LOC) must supply.

**Other failed or forbidden routes, with reasons** (detailed in `NOTE.md` §5):
- the convolution / product trick (F2);
- Beurling–Malliavin multipliers (F6);
- random periodization of $f\chi_E$ (F5);
- lattice periodization without modulation when $Lb\gg1$: the periodized density tends to 1;
- separated shifts (Remark 4.3, Ingham);
- discrete DFT models: $\mathbb Z_N$ analogues of one-sided concentration have nontrivial solutions as soon as $|E|+|\Sigma|\ge1$,
  so they carry no information about the continuous problem.

## 5. Numerics (evidence only)

Scripts are in `code_A/`. Both run in a few seconds and write no data files.

- `check_halfdisc_kernel.py` [numerical]: the half-disc densities $k_U,a_U$ of §2 have mass 1 and reproduce
  $1,\ \operatorname{Re}w^3,\ \operatorname{Im}w^2,\ \log|w+2i|,\ \operatorname{Re}\frac1{w+3i}$ at $w=i$, to about $10^{-15}$, for
  $U=2,7.5$.
- `check_theorem_M_constants.py` [numerical]:
  1. **Lemma 2.3.** The identity $(c_p(B)\sin^q\gamma)^{1/q}=b_2(p)B^{-1/p}$ and $\sup_s(2\pi s-Bs^p)=c_p(B)$ hold to
     $2\cdot10^{-12}$ for $p\in\{1.1,1.5,2,3,7\}$ and $B\in\{0.3,1,4\}$. Also $b_2(2)=\pi$ and $b_2(3)=b_2(3/2)$.
  2. **Step 6.** For $q\in\{1.2,2,3.5\}$ and $U\in\{10^2,10^4,10^8\}$:
     - $k_U(r^q)qr^{q-1}\ge m_R$ on a grid, and $m_R$ is non-increasing;
     - the integral $\int_{1+t_0}^Rm_R(r)(r-1)^qdr$ exceeds the proved lower bound and grows like $\frac q\pi\log R$. For example
       $q=2$, $U=10^8$: $4.73$ against the bound $3.99$ and $\frac q\pi\log R=5.86$.
  3. **Remark 2.7.** $\pi\int_0^Uu\,k_U(u)du-(\log U-\frac12)=7.5\cdot10^{-3},\ 7.5\cdot10^{-7},\ 7.7\cdot10^{-13}$ for
     $U=10,10^3,10^6$. So for the Gaussian ($c=\pi$, $\gamma=\frac\pi2$) the ray term has coefficient exactly
     $\frac{c\sin^2\gamma}\pi=1$ in front of $\log U$, matching the negative-axis coefficient $\frac{B'}\pi=1$, as required by
     exact criticality.
  4. **Lemma R.** On 200 random instances (decreasing weight against the increasing rearrangement) the inequality holds, with
     minimal slack $25.5>0$.
  5. **Example 3.3.** $|\{\xi<0:|\hat f_X|>s\}|\le0.98\cdot3\sqrt{\log(2/s)/\pi}$ for $X\in\{5,50,300\}$ and
     $s\in\{0.9,\dots,10^{-10}\}$, uniformly in $X$.

No numerics were run on discrete (DFT) models: they are degenerate (§4, last item).

## 6. Claims ledger (constructor A)

Tags: [proved] means a complete proof is written here and self-checked, **not** audited.

| # | Claim | Tag | Where |
|---|---|---|---|
| 1 | Admissible $C$ in (a) is $>2\pi$; $K(p)\ge b_2(p)$ in (b) | [proved] | Prop. 1.1 |
| 2 | (T1): if $f$ or $\hat f$ vanishes on a left half-line, (a) holds for every $C>0$ | [proved] | Prop. 1.2 |
| 3 | One-sided $H^2$: distribution majorant $e^{-\psi}$ on $\mathbb R_-$ possible iff $\int^\infty\psi/t^2<\infty$ ($\psi$ increasing) | [proved] | Prop. 1.3 |
| 4 | (T2): no single-scale inequality; angle zero | [proved] | Prop. 1.4 |
| 5 | **Theorem M**: (H1) ($L^1$-tail or pointwise $e^{-B\lvert x\rvert^p}$ on $\mathbb R_-$) + (H2) ($\hat f$ in distribution like $e^{-B't^{p'}}$ on $\mathbb R_-$) + $B^{1/p}B'^{1/p'}>b_2(p)$ $\Rightarrow f\equiv0$, all $p\in(1,\infty)$; sharp | [proved] | Thm 2.1, Lemmas 2.2–2.3 |
| 6 | Roles exchanged (Cor. 2.4); order level (Cor. 2.5); $K$-localized and polynomially localized D (Cor. 2.6); Hardy form $AA'>1$ (Rem. 2.7) | [proved] | §2 |
| 7 | The sector argument loses nothing: for the Gaussian, (J) is an identity | [proved] | Rem. 2.7 |
| 8 | Half-disc kernel and constants | [numerical] | §5 |
| 9 | Single-scale quantitative (AB−): $H^2$ approximant with $\|\Phi\|\le\rho^{-\kappa}$ and error $(1+\eta)\rho+\rho^{-\kappa}(\alpha_E^{1/2}+\beta_\Sigma^{1/2})$ on $I\setminus e$ | [proved] | Prop. 3.1 |
| 10 | The modulation $\lambda$ in Prop. 3.1 is not bounded by $(a,b,\alpha(a),\beta(b))$ | [proved] | Ex. 3.3, (O1)–(O3) |
| 11 | Finitely-many-centers localization on one side $\Rightarrow$ (b) with $K(p)=K\,b_2(p)$ | [proved] | Prop. 4.1 |
| 12 | (LOC′) (decomposition) $\Rightarrow$ (b) with $K(p)=K^2b_2(p)$ | [proved] | Prop. 4.2 |
| 13 | Modulation-free (AB−) via $L$-separated shifts is impossible when $L\lvert J\rvert>1$ for an interval $J\subset\Sigma$ | [failed] (obstruction proved via Ingham) | Rem. 4.3 |
| 14 | Atom count: far atoms need $\sqrt{BB'}\le\pi/2$; suggests (LOC) with $K=1$, i.e. sharp $K(2)=\pi$ | [heuristic] | Rem. 4.4 |
| 15 | (LOC), (LOC′) | **[open]** | §4 |
| 16 | (a), (b), (c) in the doubly distributional unlocalized case | **[open]** | — |

Literature to check (for the literature role):
- whether Theorem M (one side in distribution) is in the post-Morgan literature: Bonami–Demange–Jaming, Demange, Hedenmalm
  and co-authors on one-sided Hardy/Morgan, and Nazarov's later surveys;
- whether a "finite-center localization" statement exists in the time-frequency concentration literature (Landau–Pollak;
  Slepian; prolate-type counts for half-lines).
