# Constructor A — Theorem B1: backward uniqueness fails for Lipschitz $\mathcal G$ with arbitrarily small Lipschitz constant

First-pass independent attack (Constructor A). Sources used: `NOTE.md` (§§1–6) and the TeX source `data/src/P134/main.tex`
(equation (1.1) = `maineq`, lines 432–434; hypotheses (1.2) = `gprop`, lines 436–440; definition of weak $L^2_{loc}$ solution,
lines 442–444; Remark `gammarmk`, lines 466–477; Theorem 1.1 = `mainthm`, lines 481–493; the question, lines 1785–1796).
Sanity-check code (evidence only, never used as proof): `scratch_A/sym_check.py`, `scratch_A/node_check.py`, `scratch_A/num_check.py`,
`scratch_A/num_check2.py`.

Tags: **[proved]** = complete written proof below (not yet audited); **[numerical]** = evidence only; **[heuristic]**;
**[open]**; **[literature]** = classical theorem quoted with its exact hypotheses.

---

## 0. Summary

* **B1 [proved].** For every $\gamma>0$, $\varepsilon>0$ the counterexample exists, with $\mathrm{Lip}(\mathcal G)\le \tfrac38\min\{\gamma,1\}$,
  $A$ positive, compact, injective, $\|A\|=1$, and a solution that is $C^1$ and satisfies (1.1) at **every** $t\ge 0$.
* **Construction in two lines.** $H=\ell^2$, $A=\mathrm{diag}(q^n)$ with $q=1-k$, $k=\gamma_0/8$. In the log-radius parameter
  $\Theta=\log(\varepsilon/\|x\|)$, the unit vector $x/\|x\|$ turns from $e_n$ to $e_{n+1}$ while $\Theta$ runs through $[nL,(n+1)L]$, $L=\pi^2/(4k)$,
  with angle profile $\phi(\ell)=\frac\pi4(1-\cos\frac{\pi\ell}{L})$. Time runs at the "natural" rate $dt=\langle A\hat x,\hat x\rangle\,d\Theta$,
  so epoch $n$ lasts $q^nL(1-k/2)$ and the solution reaches $0$ at $t'=\frac{L(1-k/2)}{k}<\infty$.
* **Why the global Lipschitz bound is easy.** Put $g=\frac{d}{dt}(Ax)+x$. Along the whole curve $\|dg\|\le 3k\,\bigl|d\|x\|\bigr|$
  (a derivative bound measured against the *radial* speed), and $\|x(s)-x(t)\|\ge \bigl|\|x(s)\|-\|x(t)\|\bigr|$ (radial monotonicity,
  a strong form of chord–arc). Together these give $\|g(s)-g(t)\|\le 3k\|x(s)-x(t)\|$ for **all** pairs at once: same epoch,
  different epochs, and pairs with $t\ge t'$. Kirszbraun–Valentine then extends $x(t)\mapsto g(t)$ to $\mathcal G:H\to H$.
* **Smoothness (part (iv), B2/B3).** The only hypothesis of Theorem 1.1 that is violated is smoothness of $\mathcal G$.
  - Prop N [proved]: for the B1 data, **no** extension is Fréchet differentiable at $0$.
  - Prop V [proved]: with epoch-dependent ratios $k_n=3/(n+N_0)$ the obstruction at $0$ disappears. There is an extension
    with $\mathrm{Lip}\le\gamma$ that is strictly differentiable at $0$ with $D\mathcal F(0)=0$ and modulus $\beta(r)\le 17(\log\frac{\varepsilon}{r})^{-1/2}$.
  - Prop H [proved; scope = this family of spirals]: every spiral of this type forces the modulus of differentiability at $0$ to
    satisfy $\int_0\beta(r)^2\,dr/r=\infty$. Hence no $C^{1,\alpha}$, no $(\log)^{-p}$ modulus with $p>\frac12$, and no bounded $D^2\mathcal G$.
    So this mechanism can never satisfy the hypotheses of Theorem 1.1, which is consistent with P134-Q2 (smooth $\mathcal G$) remaining open.
  - Global $C^1$: **[open]**, isolated as Missing Lemma C1 (§5.5).

---

## 1. Statement

**Theorem B1 [proved].** Let $\gamma>0$, $\varepsilon>0$, and $\gamma_0:=\min\{\gamma,1\}$. Then there exist
1. the real separable Hilbert space $H=\ell^2(\mathbb N_0)$;
2. a bounded, self-adjoint, positive, compact, injective operator $A$ with $\|A\|=1$, which is not boundedly invertible;
3. a map $\mathcal G:H\to H$ with $\mathcal G(0)=0$ and $\|\mathcal G(u)-\mathcal G(v)\|\le\frac38\gamma_0\|u-v\|$ for all $u,v\in H$;
4. a time $t'=\frac{16\pi^2}{\gamma_0^2}\bigl(1-\frac{\gamma_0}{16}\bigr)$, and a function $x\in C^1([0,\infty);H)$ with $Ax\in C^1([0,\infty);H)$ and
$$\tfrac{d}{dt}(Ax)(t)=-x(t)+\mathcal G(x(t))\qquad\text{for every }t\ge0,$$
such that $\|x(0)\|=\varepsilon$, $t\mapsto\|x(t)\|$ is strictly decreasing on $[0,t']$, $x(t)\neq0$ for $0\le t<t'$, and $x(t)=0$ for $t\ge t'$.

In particular $x_1:=x$ and $x_2:\equiv0$ are weak $L^2_{loc}$ solutions of (1.1) on $(0,\infty)$ in the sense of the source
(lines 442–444) with $\sup_t\|x_i(t)\|\le\varepsilon$. They coincide on $[t',\infty)$ and differ at every $t\in(0,t')$, so backward uniqueness fails.

*Remarks.* (a) For $\gamma\le\frac23$ we get $\mathrm{Lip}(\mathcal G)\le\frac14$, the constant of (1.2). (b) For a complex Hilbert space take complex
$\ell^2$, the same diagonal $A$ and the same (real) curve, and apply Theorem KV to the underlying real Hilbert space (inner product
$\mathrm{Re}\langle\cdot,\cdot\rangle$, same norm). (c) For $c>0$, $x_c(t):=x(t/c)$ solves $\frac d{dt}(cA\,x_c)=-x_c+\mathcal G(x_c)$, with
extinction time $ct'$.

---

## 2. Tools

### 2.1 Kirszbraun–Valentine theorem [literature]

**Theorem KV.** Let $H_1,H_2$ be real Hilbert spaces of arbitrary dimension, $S\subseteq H_1$ an arbitrary nonempty subset, and
$f:S\to H_2$ with $\|f(u)-f(v)\|\le\Lambda\|u-v\|$ for all $u,v\in S$. Then there is $F:H_1\to H_2$ with $F|_S=f$ and
$\|F(u)-F(v)\|\le\Lambda\|u-v\|$ for all $u,v\in H_1$ (same constant $\Lambda$).

References: M. D. Kirszbraun, *Über die zusammenziehende und Lipschitzsche Transformationen*, Fund. Math. 22 (1934) 77–108
(the case $H_1=H_2=\mathbb R^n$); F. A. Valentine, *A Lipschitz condition preserving extension for a vector function*, Amer. J. Math.
67 (1945) 83–93 (general Hilbert spaces); see also Y. Benyamini, J. Lindenstrauss, *Geometric Nonlinear Functional Analysis*, Vol. 1,
AMS Colloq. Publ. 48 (2000), Ch. 1. No closedness, convexity, separability or measurability of $S$ is required. The **equality** of the
constants is essential here.

### 2.2 Reduction lemma (NOTE §3 made precise)

**Lemma R [proved].** Let $H$ be a real separable Hilbert space, $A\in\mathcal L(H)$, $t'>0$, and let $x:[0,\infty)\to H$ be continuous with
$x(t)=0$ for $t\ge t'$ and $Ax\in C^1([0,\infty);H)$. Put $g:=\frac{d}{dt}(Ax)+x$ (a continuous function). Suppose that for some $\Lambda\ge0$
$$\|g(s)-g(t)\|\le\Lambda\|x(s)-x(t)\|\qquad\text{for all }s,t\in[0,\infty).\tag{R}$$
Then there is $\mathcal G:H\to H$ with $\mathrm{Lip}(\mathcal G)\le\Lambda$, $\mathcal G(0)=0$ and $\mathcal G(x(t))=g(t)$ for all $t\ge0$. Consequently
$\frac d{dt}(Ax)=-x+\mathcal G(x)$ holds at every $t\ge0$, and $x$ and $x_2\equiv0$ are weak $L^2_{loc}$ solutions on $(0,\infty)$.

*Proof.* Let $S:=x([0,\infty))$. If $x(s)=x(t)$, then (R) gives $g(s)=g(t)$, so $\mathcal G_0(x(t)):=g(t)$ is a well-defined map on $S$, and
by (R) it is $\Lambda$-Lipschitz. For $t>t'$ we have $Ax\equiv0$ near $t$, so $g(t)=0$, and by continuity $g(t')=0$. Hence $0=x(t')\in S$ and
$\mathcal G_0(0)=0$. Theorem KV gives $\mathcal G$. Then $\frac d{dt}(Ax)(t)=g(t)-x(t)=\mathcal G(x(t))-x(t)$ for every $t$.
Regularity: $x$ is continuous, hence strongly measurable and locally bounded, so $x\in L^2_{loc}((0,\infty);H)$. Also
$Ax\in C^1([0,\infty);H)$. For $\varphi\in C_c^\infty(0,\infty)$, the product rule and the fundamental theorem of calculus for
continuous $H$-valued functions give $\int\varphi'Ax=-\int\varphi\frac{d}{dt}(Ax)$. So $Ax\in H^1_{loc}$, its weak derivative is the
continuous classical derivative, and (1.1) holds pointwise, hence in $L^2_{loc}$. $x_2\equiv0$ is a solution because $\mathcal G(0)=0$. $\square$

### 2.3 Calculus facts used (standard, for Banach-space-valued functions)

(F1) If $f:[a,b]\to X$ is continuous and $C^1$ on each interval of a finite partition $a=c_0<\dots<c_m=b$ (one-sided derivatives at
the $c_i$), then $f(b)-f(a)=\sum_i\int_{c_{i-1}}^{c_i}\dot f$, hence $\|f(b)-f(a)\|\le\int_a^b\|\dot f\|$.
(F2) Mean value inequality: if $f\in C^1([a,b);X)$ and $\|\dot f\|\le M$ on $[a,b)$, then $\|f(s)-f(r)\|\le M|s-r|$ for $r,s\in[a,b)$.
(F3) If $f$ is continuous on $[a,b]$, $C^1$ on $[a,c]$ and on $[c,b]$, and the one-sided derivatives at $c$ agree, then $f\in C^1([a,b];X)$.
(All three follow from the scalar case by applying functionals and using Hahn–Banach.)

---

## 3. Construction

### 3.1 Parameters (all explicit)

$$\gamma_0:=\min\{\gamma,1\},\quad k:=\frac{\gamma_0}{8}\in(0,\tfrac18],\quad q:=1-k\in[\tfrac78,1),\quad L:=\frac{\pi^2}{4k}=\frac{2\pi^2}{\gamma_0},\quad
T:=L\Bigl(1-\frac k2\Bigr),\quad t':=\frac Tk .$$
So $t'=\frac{\pi^2(1-k/2)}{4k^2}=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$. For example $t'=15\pi^2\approx148$ for $\gamma_0=1$.

$H:=\ell^2(\mathbb N_0)$ (real) with standard basis $(e_n)_{n\ge0}$, and $Ae_n:=q^ne_n$, i.e. $(Az)_n=q^nz_n$.
Then $A$ is bounded, self-adjoint, $\|A\|=1$, positive ($\langle Az,z\rangle=\sum q^nz_n^2>0$ for $z\ne0$), injective,
and compact (diagonal with entries $\to0$). It is not boundedly invertible, because $\|Ae_n\|=q^n\to0$ with $\|e_n\|=1$.

### 3.2 The planar profile and Lemma P

For $\ell\in[0,L]$ let
$$\phi(\ell):=\frac\pi4\Bigl(1-\cos\frac{\pi\ell}{L}\Bigr),\qquad \eta:=\frac{d\phi}{d\ell}=\frac{\pi^2}{4L}\sin\frac{\pi\ell}L,\qquad
\sigma:=\sin\phi\cos\phi,\qquad a:=1-k\sin^2\phi=\cos^2\phi+q\sin^2\phi .$$
Facts [proved, elementary]: $\phi\in C^\infty[0,L]$, $\phi(0)=0$, $\phi(L)=\frac\pi2$, $0\le\phi\le\frac\pi2$. Also $0\le\eta\le\frac{\pi^2}{4L}=k$,
$\eta(0)=\eta(L)=0$, and $\bigl|\frac{d\eta}{d\ell}\bigr|\le\frac{\pi^3}{4L^2}=\frac{4k^2}{\pi}$. Further $0\le\sigma\le\frac12$,
$\frac{d\sigma}{d\ell}=\eta\cos2\phi$, $\frac{da}{d\ell}=-2k\sigma\eta$, and $\frac78\le q\le a\le1$. Finally $\phi(L/2)=\frac\pi4$ and $\eta(L/2)=k$,
with the symmetry $\phi(L-\ell)=\frac\pi2-\phi(\ell)$.

Define $P=(P_1,P_2):[0,L]\to\mathbb R^2$ by
$$P_1:=-\frac{\sin\phi\,(k\sigma+\eta)}{a},\qquad P_2:=\frac{\cos\phi\,(k\sigma+q\eta)}{a}.\tag{3.1}$$

**Lemma P [proved].** For all $\ell\in[0,L]$:
* (P1) $P(0)=P(L)=0$.
* (P2) $\|P(\ell)\|\le\frac{k\sigma+\eta}{a}\le\frac{3k}{2(1-k)}\le\frac{12}{7}k$.
* (P3) $\bigl\|\frac{dP}{d\ell}(\ell)\bigr\|\le\frac{680\sqrt2}{147}k^2\le0.818\,k$.
* (P4) $\bigl\|P(\ell)-\frac{dP}{d\ell}(\ell)\bigr\|\le3k$.
* (P5) $\|P(L/2)\|\ge\frac k2$.

*Proof.*
* (P1): at $\ell=0$, $\phi=\sigma=\eta=0$; at $\ell=L$, $\phi=\frac\pi2$ and $\sigma=\eta=0$. In both cases (3.1) vanishes.
* (P2): since $\sigma,\eta\ge0$ and $0<q\le1$, we have $0\le k\sigma+q\eta\le k\sigma+\eta$. Hence
  $\|P\|^2=a^{-2}\bigl[\sin^2\phi(k\sigma+\eta)^2+\cos^2\phi(k\sigma+q\eta)^2\bigr]\le a^{-2}(k\sigma+\eta)^2$. Then use $k\sigma+\eta\le\frac k2+k$ and $a\ge1-k\ge\frac78$.
* (P3): write $P_i=F_i/a$ with $F_1=-\sin\phi(k\sigma+\eta)$ and $F_2=\cos\phi(k\sigma+q\eta)$. Differentiating:
$$\tfrac{dF_1}{d\ell}=-\eta\cos\phi(k\sigma+\eta)-\sin\phi\bigl(k\eta\cos2\phi+\tfrac{d\eta}{d\ell}\bigr),\qquad
\tfrac{dF_2}{d\ell}=-\eta\sin\phi(k\sigma+q\eta)+\cos\phi\bigl(k\eta\cos2\phi+q\tfrac{d\eta}{d\ell}\bigr).$$
  Hence $|F_i|\le\frac{3k}2$, $\bigl|\frac{dF_i}{d\ell}\bigr|\le k\cdot\frac{3k}2+k\cdot k+\frac{4k^2}\pi\le k^2\bigl(\frac32+1+\frac43\bigr)=\frac{23}6k^2$
  (using $\frac4\pi<\frac43$), and $\bigl|\frac{da}{d\ell}\bigr|=2k\sigma\eta\le k^2$. So
$$\Bigl|\frac{dP_i}{d\ell}\Bigr|\le\frac{|dF_i/d\ell|}{a}+\frac{|F_i|\,|da/d\ell|}{a^2}\le\frac87\cdot\frac{23}6k^2+\frac{64}{49}\cdot\frac{3k}2\cdot k^2
\le\Bigl(\frac{92}{21}+\frac{12}{49}\Bigr)k^2=\frac{680}{147}k^2 ,$$
  where $k\le\frac18$ was used in the last term. Then $\|dP/d\ell\|\le\sqrt2\max_i|dP_i/d\ell|$, and $\frac{680\sqrt2}{147}k^2\le\frac{680\sqrt2}{1176}k<0.818k$.
* (P4): by (P2) and (P3), $(\frac{12}7+0.818)k<2.54k\le3k$.
* (P5): at $\ell=L/2$, $\phi=\frac\pi4$, $\sigma=\frac12$, $\eta=k$, so $\|P\|^2=\frac1{2a^2}\bigl[(\frac k2+k)^2+(\frac k2+qk)^2\bigr]\ge(\frac k2)^2$. $\square$

*(The formulas for $dF_i/d\ell$, and hence for $dP/d\ell$, were double-checked symbolically in `scratch_A/sym_check.py`. Numerically,
$\sup\|P-dP/d\ell\|\approx1.59k$ for $k=\frac18$ and $\to1.5k$ as $k\to0$ [numerical].)*

**Interpretation [proved, from (3.1)].** With $E=(\cos\phi,\sin\phi)$, $E^\perp=(-\sin\phi,\cos\phi)$ and $b=1-k\cos^2\phi$, we have
$P=-\frac{k\sigma\eta}{a}E+\frac{k\sigma+b\eta}{a}E^\perp$. The radial part is of second order. The tangential part is the push needed
against the natural drift toward the slower mode ($k\sigma/a$), plus the push producing the rotation ($b\eta/a$).

### 3.3 The curve in the log-radius parameter $\Theta$

Epochs: $J_n:=[nL,(n+1)L]$, $n\ge0$. For $\Theta\in J_n$ put $\ell:=\Theta-nL\in[0,L]$ and
$$E(\Theta):=\cos\phi(\ell)\,e_n+\sin\phi(\ell)\,e_{n+1},\qquad E^\perp(\Theta):=-\sin\phi(\ell)\,e_n+\cos\phi(\ell)\,e_{n+1},$$
$$\Gamma(\Theta):=P_1(\ell)\,e_n+P_2(\ell)\,e_{n+1},\qquad y(\Theta):=\varepsilon e^{-\Theta}E(\Theta),\qquad G(\Theta):=\varepsilon e^{-\Theta}\Gamma(\Theta).$$
At a node $\Theta=(n+1)L$ both formulas (from $J_n$ with $\ell=L$, and from $J_{n+1}$ with $\ell=0$) give $E=e_{n+1}$ and $\Gamma=0$ (by (P1)).
So $E,\Gamma,y,G$ are well defined on $[0,\infty)$.

**Lemma E [proved].** $E\in C^1([0,\infty);H)$, $\|E\|=1$, $\dot E(\Theta)=\eta(\ell)E^\perp(\Theta)$ (a dot means $d/d\Theta$), so $\langle E,\dot E\rangle=0$ and
$\|\dot E\|=\eta\le k$. Moreover $\dot E=0$ at the nodes, and $E$ is $C^\infty$ on each $J_n$. Also $\Gamma$ is continuous on $[0,\infty)$ and $C^\infty$
on each $J_n$ (one-sided derivatives at the ends), with $\|\Gamma\|\le\frac{12}7k$ and $\|\Gamma-\dot\Gamma\|\le3k$ on each $J_n$.

*Proof.* On $J_n$, $E$ and $\Gamma$ are combinations of two fixed vectors with $C^\infty$ coefficients (the denominators satisfy $a\ge\frac78$).
At the node $(n+1)L$ the left derivative of $E$ is $\eta(L)E^\perp=0$ and the right derivative is $\eta(0)E^\perp=0$. Apply (F3) at each node.
The bounds on $\Gamma$ are Lemma P transported by the isometry $\mathbb R^2\ni(u,v)\mapsto ue_n+ve_{n+1}$. $\square$

**Lemma I (key identity) [proved].** For every $\Theta\ge0$, with $\Theta\in J_n$ and $\ell=\Theta-nL$,
$$\langle AE,E\rangle=q^n\,a(\phi(\ell))\in[q^{n+1},q^n],\qquad
\Gamma=E-\frac{A(E-\dot E)}{\langle AE,E\rangle}\quad(\text{all evaluated at }\Theta).\tag{3.2}$$

*Proof.* $AE=q^n(\cos\phi\,e_n+q\sin\phi\,e_{n+1})$, $A\dot E=q^n\eta(-\sin\phi\,e_n+q\cos\phi\,e_{n+1})$, and $\langle AE,E\rangle=q^n(\cos^2\phi+q\sin^2\phi)=q^na$.
The $e_n$-coefficient of the right side of (3.2) is
$\cos\phi-\frac{\cos\phi+\eta\sin\phi}{a}=\frac{(a-1)\cos\phi-\eta\sin\phi}a=\frac{-k\sin^2\phi\cos\phi-\eta\sin\phi}a=P_1$.
The $e_{n+1}$-coefficient is
$\sin\phi-\frac{q\sin\phi-q\eta\cos\phi}a=\frac{(a-q)\sin\phi+q\eta\cos\phi}a=\frac{k\cos^2\phi\sin\phi+q\eta\cos\phi}a=P_2$,
using $a-q=k\cos^2\phi$. All other coefficients vanish. At nodes both sides are $0$. $\square$
(Also checked symbolically in `sym_check.py`.)

### 3.4 Time change and the solution

Let $\tau(\Theta):=\int_0^\Theta\langle AE(\vartheta),E(\vartheta)\rangle\,d\vartheta$.

**Lemma T [proved].** $\tau\in C^1([0,\infty))$ with $\dot\tau=\langle AE,E\rangle\in[q^{n+1},q^n]$ on $J_n$. It is strictly increasing,
$\tau(nL)=T\frac{1-q^n}{k}$, and $\tau(\Theta)\uparrow t'=T/k$ as $\Theta\to\infty$. Hence $\tau:[0,\infty)\to[0,t')$ is a bijection whose inverse
$\Theta(\cdot):[0,t')\to[0,\infty)$ is $C^1$, with $\frac{d\Theta}{dt}=1/\langle AE,E\rangle|_{\Theta(t)}$ and $\Theta(t)\to\infty$ as $t\uparrow t'$.

*Proof.* The integrand is continuous by Lemma E and has the stated bounds by (3.2). For the epoch length,
$\int_{J_n}\langle AE,E\rangle=q^n\int_0^La(\phi(\ell))d\ell=q^n\bigl(L-k\int_0^L\sin^2\phi\bigr)$. The substitution $\ell\mapsto L-\ell$ and
$\phi(L-\ell)=\frac\pi2-\phi(\ell)$ give $\int_0^L\sin^2\phi=\int_0^L\cos^2\phi=\frac L2$. So each epoch lasts $q^nT$; sum the geometric series.
The inverse function theorem in one variable gives the rest. $\square$

**Definition of $x$.** $x(t):=y(\Theta(t))=\varepsilon e^{-\Theta(t)}E(\Theta(t))$ for $0\le t<t'$, and $x(t):=0$ for $t\ge t'$.
Epoch $n$ is the time interval $[\tau(nL),\tau((n+1)L)]$, of length $q^nT$.

---

## 4. Verification

### 4.1 Part (i): regularity, the identity $g=G\circ\Theta$, injectivity, extinction

**Lemma 4.1 [proved].**
* (a) $x\in C^1([0,t');H)$ and $\frac{dx}{dt}=\dfrac{\varepsilon e^{-\Theta}(\dot E-E)}{\langle AE,E\rangle}\Big|_{\Theta=\Theta(t)}$.
* (b) $Ax\in C^1([0,t');H)$ and $g(t):=\frac d{dt}(Ax)(t)+x(t)=G(\Theta(t))$ for $0\le t<t'$.
* (c) $\|x(t)\|=\varepsilon e^{-\Theta(t)}$ for $t<t'$. This is strictly decreasing and positive on $[0,t')$ and tends to $0$ as $t\uparrow t'$.
  Hence $x$ is continuous on $[0,\infty)$, $\sup_t\|x(t)\|=\|x(0)\|=\varepsilon$, $x(t)\ne0$ for $t<t'$, and $x|_{[0,t']}$ is injective.
* (d) $\|g(t)\|\le\frac{12}7k\|x(t)\|$ for $t<t'$, so $g(t)\to0$ as $t\uparrow t'$.
* (e) Setting $g:=0$ on $[t',\infty)$, we have $Ax\in C^1([0,\infty);H)$ with $\frac d{dt}(Ax)=g-x$ on $[0,\infty)$, and $g$ is continuous on $[0,\infty)$.
* (f) (Not needed for B1.) $x\in C^1([0,\infty);H)$ with $\frac{dx}{dt}(t)\to0$ as $t\uparrow t'$.

*Proof.*
* (a) Chain rule ($y\in C^1$ by Lemma E, $\Theta(\cdot)\in C^1$ by Lemma T), with $\dot y=\varepsilon e^{-\Theta}(\dot E-E)$.
* (b) $A$ is bounded linear, so $\frac d{dt}(Ax)=A\frac{dx}{dt}$. Then
  $g=\varepsilon e^{-\Theta}\bigl[E+\frac{A(\dot E-E)}{\langle AE,E\rangle}\bigr]=\varepsilon e^{-\Theta}\Gamma=G$ by (3.2).
* (c) $\|E\|=1$. Lemma T gives the strict monotonicity and the limit; continuity at $t'$ follows since $x(t')=0$.
* (d) $\|g\|=\varepsilon e^{-\Theta}\|\Gamma\|\le\frac{12}7k\|x\|$ by Lemma E.
* (e) On $[0,t')$ this is (b). On $(t',\infty)$, $Ax\equiv0$. At $t'$: for $t<s<t'$, by (F2),
  $\|Ax(s)-Ax(t)\|\le(s-t)\sup_{[t,t')}\|\frac d{dt}(Ax)\|\le(s-t)(1+\frac{12}7k)\varepsilon e^{-\Theta(t)}$.
  Letting $s\uparrow t'$ (where $Ax(s)\to0=Ax(t')$) gives $\|Ax(t')-Ax(t)\|/(t'-t)\le(1+\frac{12}7k)\varepsilon e^{-\Theta(t)}\to0$.
  So the left derivative at $t'$ is $0$, which equals the right derivative, and $\frac d{dt}(Ax)=g-x\to0$ is continuous at $t'$.
* (f) If $\Theta(t)\in J_n$, then $\|\frac{dx}{dt}\|=\frac{\varepsilon e^{-\Theta}\sqrt{1+\eta^2}}{\langle AE,E\rangle}\le\frac{\varepsilon\sqrt{1+k^2}}q\bigl(\frac{e^{-L}}q\bigr)^n$.
  This tends to $0$ because $e^{-L}\le e^{-2\pi^2}<\frac78\le q$. Then argue as in (e). $\square$

### 4.2 Part (ii): the GLOBAL Lipschitz estimate

**Proposition L [proved].** For all $s,t\in[0,\infty)$: $\ \|g(s)-g(t)\|\le3k\,\|x(s)-x(t)\|=\frac38\gamma_0\|x(s)-x(t)\|$.

*Proof.*
**Step 1 (derivative bound against the radial speed).** For $0\le\Theta_1\le\Theta_2<\infty$,
$$\|G(\Theta_2)-G(\Theta_1)\|\le3k\,\varepsilon\,(e^{-\Theta_1}-e^{-\Theta_2}).\tag{4.1}$$
Indeed, $G$ is continuous and is $C^1$ on each of the finitely many intervals $[\Theta_1,\Theta_2]\cap J_n$, with
$\dot G=\varepsilon e^{-\Theta}(\dot\Gamma-\Gamma)$. So $\|\dot G(\Theta)\|\le3k\varepsilon e^{-\Theta}=3k\bigl|\frac{d}{d\Theta}\|y(\Theta)\|\bigr|$ by Lemma E (that is, (P4)).
Apply (F1).

**Step 2 (radial monotonicity, a chord–arc inequality).** For $\Theta_1\le\Theta_2$,
$$\|y(\Theta_1)-y(\Theta_2)\|\ge\|y(\Theta_1)\|-\|y(\Theta_2)\|=\varepsilon(e^{-\Theta_1}-e^{-\Theta_2}).\tag{4.2}$$

**Step 3 (all pairs).** Take $s<t$ (the case $s=t$ is trivial).
* *Case A1: $s<t<t'$ in the same epoch.* Put $\Theta_1=\Theta(s)\le\Theta_2=\Theta(t)$. By Lemma 4.1(b), (4.1) and (4.2),
  $\|g(t)-g(s)\|=\|G(\Theta_2)-G(\Theta_1)\|\le3k\varepsilon(e^{-\Theta_1}-e^{-\Theta_2})\le3k\|x(s)-x(t)\|$.
* *Case A2: $s<t<t'$ in different epochs.* The argument of A1 applies verbatim. Step 1 crosses the finitely many nodes in between,
  where $\Gamma$ (hence $G$) is continuous (and equals $0$).
* *Case B: $s<t'\le t$.* Then $x(t)=0$ and $g(t)=0$. Let $\Theta_2\to\infty$ in (4.1). Since $\|G(\Theta_2)\|\le\frac{12}7k\varepsilon e^{-\Theta_2}\to0$,
  we get $\|g(s)\|\le3k\varepsilon e^{-\Theta(s)}=3k\|x(s)-x(t)\|$. (Directly from (P2) one even has $\|g(s)\|\le\frac{12}7k\|x(s)\|$.)
* *Case C: $t'\le s<t$.* Both sides are $0$. $\square$

*Remarks.* (1) Relation to the requested "derivative bound + chord–arc". Along the curve $\bigl\|\frac{dx}{dt}\bigr\|=\sqrt{1+\eta^2}\,\bigl|\frac d{dt}\|x\|\bigr|$.
So the usual chord–arc estimate holds with constant $\sqrt{1+k^2}$:
$\mathrm{length}(x|_{[s,t]})\le\sqrt{1+k^2}(\|x(s)\|-\|x(t)\|)\le\sqrt{1+k^2}\|x(s)-x(t)\|$ for all $s<t$, across epochs and up to $t'$.
Combined with the derivative bound $\|\frac{dg}{dt}\|\le3k\|\frac{dx}{dt}\|$, this gives $\|g(s)-g(t)\|\le3k\sqrt{1+k^2}\|x(s)-x(t)\|$.
The proof above avoids the factor $\sqrt{1+k^2}$ by measuring $\|dg\|$ against $|d\|x\||$ directly.
(2) The time scale shrinks like $q^n$ near $t'$, but $\frac d{dt}=\frac1{\langle AE,E\rangle}\frac d{d\Theta}$ acts identically on $g$ and $x$. All ratios
are scale-invariant, which is why one constant serves all epochs.
(3) Energy identity check (NOTE §4): $\langle g,x\rangle=\varepsilon^2e^{-2\Theta}\langle\Gamma,E\rangle=-\varepsilon^2e^{-2\Theta}\frac{k\sigma\eta}a$. A direct
differentiation of $\langle Ax,x\rangle=\varepsilon^2e^{-2\Theta}q^na$ confirms $\frac d{dt}\langle Ax,x\rangle=-2\|x\|^2+2\langle g,x\rangle$.

### 4.3 Part (iii): Kirszbraun extension and the proof of Theorem B1

*Proof of Theorem B1.* §3.1 gives $H$ and $A$ with the stated properties. Lemma 4.1(c),(e) shows that $x$ is continuous, vanishes on $[t',\infty)$,
and that $Ax\in C^1([0,\infty);H)$. Proposition L is hypothesis (R) of Lemma R with $\Lambda=3k=\frac38\gamma_0$. Lemma R, which rests on
Theorem KV applied to $S=x([0,\infty))=\{y(\Theta):\Theta\ge0\}\cup\{0\}$, gives $\mathcal G$ with $\mathrm{Lip}(\mathcal G)\le\frac38\gamma_0\le\gamma$,
$\mathcal G(0)=0$ and $\frac d{dt}(Ax)=-x+\mathcal G(x)$ at every $t\ge0$. The remaining properties are Lemma 4.1(c),(f) and Lemma T. $\square$

**Mechanism in one sentence [heuristic explanation].** The free flow $A\dot x=-x$ damps mode $e_n$ at rate $1/\alpha_n$. A force of relative size
$O(k)$ suffices to turn the solution slowly (over $\sim1/k$ $e$-foldings of decay) from each mode into the next, faster one. Mode $n$ is then
occupied for a time $\sim\alpha_nL$, and since $\sum\alpha_nL<\infty$ the solution is extinguished in finite time.

---

## 5. Part (iv): hypotheses of the main theorem, and smoothness of $\mathcal G$ (B2, B3)

### 5.1 Checklist against Theorem 1.1 (lines 436–440, 466–477, 481–493) [proved]

| Hypothesis of Theorem 1.1 | Our example |
|---|---|
| $\mathbb H$ separable Hilbert space | ✓ ($\ell^2$) |
| $A$ constant, bounded, self-adjoint | ✓; moreover positive, compact, injective, $\|A\|=1$, not boundedly invertible (the "case of interest", lines 446–448) |
| $\mathcal G(0)=0$ | ✓ |
| $\sup\|D_x\mathcal G\|\le\frac14$ (or $\le\gamma<1$, Remark 1.3) | ✓ in Lipschitz form: $\mathrm{Lip}(\mathcal G)\le\frac38\gamma_0$ (where $D\mathcal G$ exists, $\|D\mathcal G\|\le\mathrm{Lip}$). For $\gamma\le\frac23$ this is $\le\frac14$ |
| $\mathcal G\in C^\infty$ with $\sup\|D^k\mathcal G\|<\infty$ for all $k$ | **✗, the only violated hypothesis.** By Prop N, no admissible $\mathcal G$ is even Fréchet differentiable at $0$ |
| $x$ weak $L^2_{loc}$, $x\in L^\infty$ (small) | ✓ (even $x,Ax\in C^1$) |

Conclusions of Theorem 1.1. Exponential decay holds trivially ($x=0$ after $t'$). $C^\infty$-smoothness fails, consistently, since $\mathcal G\notin C^\infty$.
Our $x$ is $C^1$ but not $C^2$ [proved, routine]. At a junction ($\Theta=(n+1)L$, where $\dot E=0$ and $\frac{d}{d\Theta}\langle AE,E\rangle=2\langle AE,\dot E\rangle=0$)
one has $\frac{d^2x}{dt^2}=\varepsilon e^{-\Theta}q^{-2(n+1)}(\ddot E+E)$ from each side, and $\ddot E=\frac{d\eta}{d\ell}E^\perp$ there.
So the one-sided limits of $\frac{d^2x}{dt^2}$ differ by $\varepsilon e^{-\Theta}q^{-2(n+1)}\frac{\pi^3}{4L^2}(e_{n+2}-e_n)\neq0$.
The part of the source's argument that only uses $\|\Delta_\tau\mathcal G(x)\|\le\frac14\|\Delta_\tau x\|$ (steps 1–2, lines 663–753: $x\in H^1(t,\infty)$
and exponential decay) is consistent with our $x$. So is forward uniqueness (lines 1790–1794): $x$ and $0$ differ at $t=0$ and coincide from $t'$ on.
Finite dimensions are impossible (an injective $A$ is invertible, so (1.1) is a Lipschitz ODE). Our $x$ indeed visits every $e_n$.

**What is and is not claimed.** We do **not** claim that every counterexample must be non-smooth; that is P134-Q2, which remains open.
We prove (Props N, H) that the smoothness required by Theorem 1.1 fails for our construction and for the whole family of spirals of this type.

### 5.2 Prop N: the B1 data admit no extension differentiable at $0$

**Proposition N [proved].** Let $x,g$ be as in Theorem B1. No map $\mathcal F:H\to H$ with $\mathcal F(x(t))=g(t)$ for all $t\in[0,t')$ is Fréchet
differentiable at $0$. In particular, every continuous $\mathcal F$ for which $x$ is a weak solution (then $\mathcal F(x(t))=g(t)$ a.e., hence
everywhere on $[0,t')$ by continuity of both sides) is not differentiable at $0$.

*Proof.* Suppose $\mathcal F(z)=\mathcal F(0)+Mz+o(\|z\|)$ with $M\in\mathcal L(H)$. Continuity at $0$, together with $x(t)\to0$ and $g(t)\to0$,
gives $\mathcal F(0)=0$.
At the nodes $z_n:=y(nL)=\varepsilon e^{-nL}e_n$ we have $\mathcal F(z_n)=G(nL)=0$. Hence $\|Me_n\|=\|\mathcal F(z_n)-Mz_n\|/\|z_n\|\to0$.
At the midpoints $w_n:=y((n+\frac12)L)=\varepsilon e^{-(n+\frac12)L}\frac{e_n+e_{n+1}}{\sqrt2}$ we have $\mathcal F(w_n)=\|w_n\|\Gamma((n+\frac12)L)$
with $\|\Gamma((n+\frac12)L)\|=\|P(L/2)\|\ge\frac k2$ by (P5). Also $\|Mw_n\|/\|w_n\|\le\|Me_n\|+\|Me_{n+1}\|\to0$. Thus
$\|\mathcal F(w_n)-Mw_n\|/\|w_n\|\ge\frac k2-o(1)$, contradicting $o(\|z\|)$. $\square$

*Also [proved, routine]:* with the cosine profile, no extension is $C^1$ near the nodes either. At the node $\Theta=(n+1)L$ we have $\Gamma=0$, so
$\dot G=\varepsilon e^{-\Theta}\dot\Gamma$. From the formulas for $dP_i/d\ell$, the left derivative is $\dot G=-\frac1q\frac{d\eta}{d\ell}(L)\,\varepsilon e^{-\Theta}e_{n}=\frac{\pi^3}{4qL^2}\varepsilon e^{-\Theta}e_n$
and the right derivative is $\dot G=q\frac{d\eta}{d\ell}(0)\,\varepsilon e^{-\Theta}e_{n+2}=\frac{q\pi^3}{4L^2}\varepsilon e^{-\Theta}e_{n+2}$, which differ.
If $\mathcal F$ were $C^1$ near $y((n+1)L)$, then $\Theta\mapsto\mathcal F(y(\Theta))=G(\Theta)$ would have the continuous derivative $D\mathcal F(y)\dot y$.
This defect is removable: use a profile all of whose derivatives vanish at the ends (§5.5).

### 5.3 Prop V: variable ratios remove the obstruction at the origin

**Proposition V [proved].** Let $0<\gamma\le1$ and $\varepsilon>0$. Put $N_0:=\lceil72/\gamma\rceil$, $k_n:=\frac3{n+N_0}$ (so $k_n\le\frac\gamma{24}\le\frac1{24}$),
$q_n:=1-k_n$, $\alpha_0:=1$, $\alpha_{n+1}:=q_n\alpha_n$, $L_n:=\frac{\pi^2}{4k_n}$, $\phi_n(\ell):=\frac\pi4(1-\cos\frac{\pi\ell}{L_n})$,
$\Theta_n:=\sum_{j<n}L_j$, $J_n:=[\Theta_n,\Theta_{n+1}]$, $A:=\mathrm{diag}(\alpha_n)$. Define $E,\Gamma,y,G,\tau,x$ as in §3, with $(k,q,L,\phi,q^n)$
replaced on $J_n$ by $(k_n,q_n,L_n,\phi_n,\alpha_n)$ and $\ell:=\Theta-\Theta_n$. Then:
* (i) $t':=\lim_{\Theta\to\infty}\tau(\Theta)\le\frac{\pi^2N_0^3}{12}\sum_{n\ge0}(n+N_0)^{-2}<\infty$, and $A$ is positive, compact, injective and not boundedly invertible.
* (ii) There is $\mathcal F:H\to H$ with $\mathcal F(0)=0$, $\mathrm{Lip}(\mathcal F)\le\frac78\gamma$, and $\mathrm{Lip}(\mathcal F|_{\bar B(0,r_N)})\le21k_{N-1}\to0$
  for $N\ge1$, where $r_N:=\varepsilon e^{-\Theta_N}$. So $\mathcal F$ is strictly Fréchet differentiable at $0$ with $D\mathcal F(0)=0$, and moreover
  $\|\mathcal F(z)\|\le17\bigl(\log\frac\varepsilon{\|z\|}\bigr)^{-1/2}\|z\|$ for $0<\|z\|\le r_1$.
* (iii) $x$ (extended by $0$ after $t'$) is continuous on $[0,\infty)$ and $C^1$ on $[0,t')$, with $Ax\in C^1([0,\infty);H)$ and
  $\frac d{dt}(Ax)=-x+\mathcal F(x)$ at every $t\ge0$. Also $\|x(0)\|=\varepsilon$, $\|x(t)\|$ is strictly decreasing on $[0,t']$, $x(t)\ne0$ for $t<t'$,
  and $x=0$ on $[t',\infty)$. So $x$ and $0$ violate backward uniqueness for $\mathcal F$.

*Proof.*
**(1) Per-epoch facts.** On $J_n$, $A$ restricted to $\mathrm{span}(e_n,e_{n+1})$ is $\alpha_n\mathrm{diag}(1,q_n)$. The proof of (3.2) goes through
verbatim, the factor $\alpha_n$ cancelling, with $\Gamma$ given on $J_n$ by (3.1) for $k=k_n$. Lemma P applies on $J_n$ with $k=k_n\le\frac18$ and $L=L_n$:
$\|\Gamma\|\le\frac{12}7k_n$, $\|\Gamma-\dot\Gamma\|\le3k_n$, and $\Gamma=0$ at the nodes. Lemma E holds verbatim.

**(2) Time.** $\int_{J_n}\langle AE,E\rangle=\alpha_nL_n(1-\frac{k_n}2)\le\alpha_nL_n$. Since $1-u\le e^{-u}$ and $\sum_{j<n}\frac1{j+N_0}\ge\log\frac{n+N_0}{N_0}$,
we get $\alpha_n\le(\frac{N_0}{n+N_0})^3$. With $L_n=\frac{\pi^2(n+N_0)}{12}$ this gives (i). In particular $\alpha_n\to0$.

**(3) Solution.** Lemma 4.1(a)–(e) hold verbatim: they used only Lemma E, (3.2), $\|\Gamma\|\le C$, $\|y(\Theta)\|=\varepsilon e^{-\Theta}$ and $\tau(\Theta)\uparrow t'<\infty$.

**(4) Lipschitz bounds on tails of the curve.** Let $S:=\{y(\Theta):\Theta\ge0\}\cup\{0\}$, $\mathcal G_0(y(\Theta)):=G(\Theta)$, $\mathcal G_0(0):=0$,
and $S_N:=\{y(\Theta):\Theta\ge\Theta_N\}\cup\{0\}=S\cap\bar B(0,r_N)$ (because $\|y(\Theta)\|=\varepsilon e^{-\Theta}$ is decreasing). Exactly as in Prop L
(using $\sup_{n\ge N}3k_n=3k_N$), $\mathcal G_0|_{S_N}$ is $3k_N$-Lipschitz. Let $F_N$ be a Theorem KV extension of $\mathcal G_0|_{S_N}$ with
$\mathrm{Lip}(F_N)\le3k_N$. Since $F_N(0)=0$, we have $\|F_N(z)\|\le3k_N\|z\|$.

**(5) Gluing.** Note $r_{N+1}/r_N=e^{-L_N}\le\frac12$. Define $\lambda_N(s):=\frac{r_N-s}{r_N-r_{N+1}}$ and
$$\mathcal F(z):=\begin{cases}F_0(z),&\|z\|\ge r_1,\\ (1-\lambda_N(\|z\|))F_{N-1}(z)+\lambda_N(\|z\|)F_N(z),& r_{N+1}\le\|z\|\le r_N,\ N\ge1,\\ 0,&z=0.\end{cases}$$
On common spheres the definitions agree: at $\|z\|=r_N$ both give $F_{N-1}$. The sets in the cover are closed and locally finite in $H\setminus\{0\}$,
so $\mathcal F$ is continuous there. It is continuous at $0$ because $\|\mathcal F(z)\|\le3k_{N-1}\|z\|$ on the $N$-th annulus.
$\mathcal F$ extends $\mathcal G_0$: on $S$ with $\|z\|\ge r_1$, $F_0=\mathcal G_0$; on $S\cap\{r_{N+1}\le\|z\|\le r_N\}\subseteq S_N\subseteq S_{N-1}$, both
$F_{N-1}$ and $F_N$ equal $\mathcal G_0$.
On the $N$-th annulus write $\mathcal F=F_{N-1}+\lambda_ND_N$ with $D_N:=F_N-F_{N-1}$. Then $\mathrm{Lip}(D_N)\le6k_{N-1}$, $\|D_N(z)\|\le6k_{N-1}r_N$, $|\lambda_N|\le1$, and
$\mathrm{Lip}(\lambda_N\circ\|\cdot\|)\le\frac1{r_N-r_{N+1}}\le\frac2{r_N}$. So for $z,w$ in the annulus
$\|\mathcal F(z)-\mathcal F(w)\|\le(3+6+12)k_{N-1}\|z-w\|=21k_{N-1}\|z-w\|$. On $\{\|z\|\ge r_1\}$ the constant is $3k_0$.

**Lemma S (segment lemma) [proved].** Suppose $\mathcal F$ is continuous on $H$ and $\Lambda$-Lipschitz on each set of the cover above (closed annuli,
outer region, $\{0\}$). Then it is $\Lambda$-Lipschitz on $H$, and on every ball $\bar B(0,r_N)$ it is Lipschitz with the largest constant of the annuli it meets.

*Proof.* Let $z\ne w$ with $0\notin[z,w]$. The function $f(\theta)=\|(1-\theta)z+\theta w\|$ is convex, continuous and $\ge\min f>0$, so $[0,1]$ splits into two
intervals of monotonicity of $f$. On each of them the preimages of the finitely many annuli met are consecutive closed intervals. This gives a partition
$0=\theta_0<\dots<\theta_m=1$ such that each piece lies in one set of the cover. Summing,
$\|\mathcal F(w)-\mathcal F(z)\|\le\Lambda\sum(\theta_i-\theta_{i-1})\|w-z\|$. If $0\in[z,w]$, apply the previous case on $[z,u]$ with $u\to0$ along the
segment and use continuity at $0$, getting $\|\mathcal F(z)-\mathcal F(0)\|\le\Lambda\|z\|$; similarly for $w$. Then add, since $\|z\|+\|w\|=\|z-w\|$.
Balls are convex, so the same argument applies inside $\bar B(0,r_N)$. $\square$

Hence $\mathrm{Lip}(\mathcal F)\le21k_0\le\frac{21}{24}\gamma=\frac78\gamma$, and $\mathrm{Lip}(\mathcal F|_{\bar B(0,r_N)})\le21k_{N-1}$.

**(6) Modulus.** For $r_{N+1}<\|z\|\le r_N$ ($N\ge1$) we have $\|\mathcal F(z)\|\le3k_{N-1}\|z\|=\frac{9}{N-1+N_0}\|z\|\le\frac{18}{N+N_0}\|z\|$ (as $N_0\ge2$).
Also $\log\frac\varepsilon{\|z\|}<\Theta_{N+1}=\frac{\pi^2}{12}\sum_{j\le N}(j+N_0)\le\frac{\pi^2}{12}(N+N_0)^2$. So
$\|\mathcal F(z)\|\le\frac{18\pi}{\sqrt{12}}(\log\frac\varepsilon{\|z\|})^{-1/2}\|z\|\le17(\log\frac\varepsilon{\|z\|})^{-1/2}\|z\|$.

(iii) now follows as in §4.3. $\square$

*(Numerical check of the constants in `num_check2.py`: $t'\approx4.07\times10^3$ for $\gamma=1$; $\sup\|\Gamma-\dot\Gamma\|\approx1.5k_n$;
$k_{N-1}\sqrt{\Theta_N}\to3\pi/\sqrt{24}\approx1.92$ [numerical].)*

### 5.4 Prop H: what breaks, i.e. no Dini-type differentiability for this whole family

**Definition (spirals of type $\mathcal C$).** Data: $\varepsilon>0$, $\alpha_0>0$, $k_n\in(0,1)$, $L_n>0$ with $\sum_nL_n=\infty$, and nondecreasing
$\phi_n\in C^1[0,L_n]$ with $\phi_n(0)=0$, $\phi_n(L_n)=\frac\pi2$, $\frac{d\phi_n}{d\ell}(0)=\frac{d\phi_n}{d\ell}(L_n)=0$. Set $\alpha_{n+1}:=(1-k_n)\alpha_n$,
$A:=\mathrm{diag}(\alpha_n)$, $\Theta_n:=\sum_{j<n}L_j$, $E$ and $y=\varepsilon e^{-\Theta}E$ as in §3.3 (with $\phi_n$ on $J_n=[\Theta_n,\Theta_{n+1}]$),
$\tau(\Theta):=\int_0^\Theta\langle AE,E\rangle$, $t':=\tau(\infty)\in(0,\infty]$, and $x:=y\circ\tau^{-1}$ on $[0,t')$.
B1 is the case $k_n\equiv\gamma_0/8$, $L_n\equiv L$; Prop V is the case $k_n=\frac3{n+N_0}$.

**Proposition H [proved; scope: type $\mathcal C$ only].** Let $x$ be a spiral of type $\mathcal C$ with $t'<\infty$. Let $\mathcal F:H\to H$ be continuous and
Fréchet differentiable at $0$, and suppose $\frac d{dt}(Ax)=-x+\mathcal F(x)$ a.e. on $(0,t')$. Put $M:=D\mathcal F(0)$ and
$\beta(r):=\sup_{0<\|z\|\le r}\|\mathcal F(z)-Mz\|/\|z\|$. Then $\mathcal F(0)=0$ and
$$\int_0^\delta\beta(r)^2\,\frac{dr}r=\infty\qquad\text{for every }\delta>0.$$
Consequently:
* (a) there is no bound $\|\mathcal F(z)-Mz\|\le C\|z\|(\log\frac1{\|z\|})^{-p}$ near $0$ with $p>\frac12$;
* (b) $\mathcal F$ is not $C^{1,\alpha}$ near $0$ for any $\alpha>0$;
* (c) $\mathcal F$ is not $C^2$ with bounded $D^2\mathcal F$ near $0$.

In particular, no spiral of type $\mathcal C$ with finite extinction time $t'$ solves (1.1) for any $\mathcal G$ satisfying the hypotheses of
Theorem 1.1. By Prop V, the exponent $\frac12$ in (a) is sharp within type $\mathcal C$.

*Proof.*
**Step 0.** As in Lemma E, $E\in C^1$, so $x\in C^1([0,t');H)$ and the weak derivative of $Ax$ is $A\frac{dx}{dt}$. Both sides of
$\mathcal F(x)=\frac d{dt}(Ax)+x$ are continuous on $[0,t')$, so equality holds everywhere there. The proof of (3.2) uses only the planar structure.
Hence $\mathcal F(y(\Theta))=\varepsilon e^{-\Theta}\Gamma(\Theta)$, with $\Gamma$ given on $J_n$ by (3.1) for $(k_n,q_n=1-k_n,\phi_n)$. At the nodes
$\Gamma=0$, so $\mathcal F(r_ne_n)=0$ with $r_n:=\varepsilon e^{-\Theta_n}\to0$, and continuity gives $\mathcal F(0)=0$. Note that $\beta$ is
nondecreasing and $\beta(r)\to0$ as $r\to0$.

**Step 1 (lower bounds).** On $J_n$, $\sigma,\eta\ge0$, so (as in (P2)) $\|\Gamma\|\ge k_n\sigma/a\ge k_n\sigma$ and $\|\Gamma\|\ge q_n\eta/a\ge q_n\eta$.

**Step 2 (upper bound from differentiability).** $\|Me_n\|=\|\mathcal F(r_ne_n)-Mr_ne_n\|/r_n\le\beta(r_n)$, and likewise $\|Me_{n+1}\|\le\beta(r_{n+1})\le\beta(r_n)$.
For $\Theta\in J_n$ we have $\|y\|\le r_n$, so
$\|\Gamma\|=\frac{\|\mathcal F(y)\|}{\|y\|}\le\|ME\|+\beta(r_n)\le\|Me_n\|+\|Me_{n+1}\|+\beta(r_n)\le3\beta(r_n)$.

**Step 3.** At the point of $J_n$ where $\phi_n=\frac\pi4$, Steps 1–2 give $k_n\le6\beta(r_n)$; in particular $\beta(r_n)>0$. Also
$\eta\le3\beta(r_n)/q_n$ on $J_n$, and $\frac\pi2=\int_0^{L_n}\eta$, so $L_n\ge\frac{\pi q_n}{6\beta(r_n)}$. Choose $n_*$ with $\beta(r_n)\le\frac1{12}$ for
$n\ge n_*$. Then for $n\ge n_*$: $k_n\le\frac12$, $q_n\ge\frac12$, and $L_n\ge\frac{\pi}{12\beta(r_n)}\ge\pi$.

**Step 4 ($\sum k_n=\infty$).** On $J_n$, $\langle AE,E\rangle\ge\alpha_nq_n=\alpha_{n+1}$, so $t'\ge\sum_n\alpha_{n+1}L_n\ge\pi\sum_{n\ge n_*}\alpha_{n+1}$.
Hence $\alpha_n\to0$. If $\sum k_n<\infty$, then $\log(1-u)\ge-2u$ on $[0,\frac12]$ would give
$\alpha_n\ge\alpha_{n_*}\exp(-2\sum_{j\ge n_*}k_j)>0$, a contradiction. Thus $\sum_n b_n=\infty$, where $b_n:=\beta(r_n)\ge k_n/6$ is nonincreasing.

**Step 5 (the integral).** $\int_{r_{n+1}}^{r_n}\beta^2\frac{dr}r\ge b_{n+1}^2\log\frac{r_n}{r_{n+1}}=b_{n+1}^2L_n\ge\frac\pi{12}\frac{b_{n+1}^2}{b_n}$ for $n\ge n_*$.
Let $D:=\{n\ge n_*:b_{n+1}<b_n/2\}$ with elements $n_1<n_2<\dots$. Then $b_{n_{i+1}}\le b_{n_i+1}<b_{n_i}/2$, so $\sum_{n\in D}b_n\le2b_{n_1}<\infty$.
Hence $\sum_{n\ge n_*,\,n\notin D}b_n=\infty$, and for those $n$, $b_{n+1}^2/b_n\ge b_n/4$. So $\int_0^{r_{n_*}}\beta^2\frac{dr}r=\infty$.

**Consequences.** (a): $\int_0^\delta(\log\frac1r)^{-2p}\frac{dr}r<\infty$ for $p>\frac12$ and $\delta<1$. (b): $\|D\mathcal F(z)-M\|\le C\|z\|^\alpha$ implies,
by the mean value inequality on $[0,z]$, $\beta(r)\le Cr^\alpha$. (c): Taylor's formula gives $\beta(r)\le\frac12\sup\|D^2\mathcal F\|\,r$. $\square$

*Scope.* Prop H concerns only spirals of type $\mathcal C$: consecutive coordinate planes of a diagonal $A$, monotone angles flat at the
junctions, and natural radial decay $d\Theta/dt=1/\langle AE,E\rangle$. A smooth counterexample (if any) would need a genuinely different geometry.
**[heuristic]** Prop H suggests trying to *prove* backward uniqueness under a Dini-type condition on the modulus of $D\mathcal G$ at the
merging point. This was not attempted.

### 5.5 Can $\mathcal G$ be made $C^1$? (B3) — status and the missing lemma

* At the origin: B1's data cannot be (Prop N); the Prop V data can (strictly differentiable at $0$, $D\mathcal F(0)=0$) [proved].
* At the junctions: replace $\phi_n$ by $\phi_n(\ell)=\phi^\sharp(\ell/L_n)$, with $\phi^\sharp\in C^\infty[0,1]$ nondecreasing,
  $\phi^\sharp(0)=0$, $\phi^\sharp(1)=\frac\pi2$, and all derivatives vanishing at $0$ and $1$. Then $\dot\Gamma=0$ at the nodes from both sides
  (from the formula for $dP/d\ell$, since $\eta=\frac{d\eta}{d\ell}=0$ and $\sigma=0$ there). So $\Theta\mapsto G(\Theta)$ is $C^1$ (indeed $C^\infty$)
  on $[0,\infty)$ [proved, routine]. Lemma P must be redone with constants depending on $\phi^\sharp$; its structure
  $\|\Gamma\|\lesssim k+\omega$, $\|\dot\Gamma\|\lesssim k\omega+\omega^2+\omega_2$ is unchanged [not written out].
* Beyond $C^{1}$: impossible for type $\mathcal C$ in the sense of Prop H (no $C^{1,\alpha}$, no Dini modulus, no bounded $D^2$) [proved].
* **Missing Lemma C1 [open].** For the variable-ratio spiral with a flat smooth profile $\phi^\sharp$ (and $k_n$ small enough), the data
  $\mathcal G_0:S\to H$ admit an extension $\mathcal F\in C^1(H;H)$ with $\mathcal F(0)=0$ and $\sup_{z\in H}\|D\mathcal F(z)\|\le\gamma$.

  Evidence for: the necessary compatibility conditions hold. $G$ is $C^1$ in the curve parameter, the data are Lipschitz with small constant,
  their local Lipschitz constant tends to $0$ at the accumulation point $0$, and $D\mathcal F(0)=0$ is consistent with Prop V. There is room to
  lose a universal multiplicative constant in the Lipschitz bound, since $k_0$ can be taken as small as desired.

  Difficulty: Theorem KV gives no smoothness. No Lipschitz extension can be positively 1-homogeneous near the node directions [proved, routine].
  Such an extension would satisfy $\mathcal F(E(\Theta))=\Gamma(\Theta)$ on the unit sphere. At $\Theta=\Theta_n+\ell$ we have $\|\Gamma\|\ge q\eta(\ell)$,
  $\|E-e_n\|\le\phi(\ell)$ and $\mathcal F(e_n)=0$, so its Lipschitz constant would be at least $q\eta(\ell)/\phi(\ell)\ge q/\ell\to\infty$ whenever $\eta$
  is nondecreasing near $\ell=0$ (since then $\phi(\ell)\le\ell\eta(\ell)$; for the cosine profile $\|\Gamma\|\sim\sqrt{\text{angle}}$).
  So any extension must genuinely use the radial direction. A proof would presumably combine an explicit $C^1$ extension on a scale-invariant tubular
  neighbourhood of $S\setminus\{0\}$ with a smooth Lipschitz approximation theorem on separable Hilbert space (fine approximation with Lipschitz
  control, cf. the Hájek–Johanis monograph *Smooth Analysis in Banach Spaces*, 2014, Ch. 7 **[literature pointer, exact statement NOT checked]**).
  Even a positive answer would not touch P134-Q2, by Prop H.

### 5.6 Short answers to B2 and B3

* **B2 [proved].** The example satisfies every hypothesis of Theorem 1.1 except smoothness of $\mathcal G$: $C^\infty$ with bounded derivatives fails.
  Both its data and every spiral of type $\mathcal C$ are incompatible with that hypothesis (Props N, H). Whether *every* counterexample must be
  non-smooth is P134-Q2 **[open]**.
* **B3.** $C^{1,\alpha}$ (and any Dini modulus, and bounded $D^2$) is impossible within type $\mathcal C$ **[proved]**. Differentiability at $0$, even strict
  and with modulus $(\log\frac1r)^{-1/2}$ (sharp within type $\mathcal C$), is achievable **[proved]**. Full $C^1$ is **[open]** (Missing Lemma C1).

---

## 6. Claim ledger (Constructor A)

| ID | Claim | Tag | Proof |
|---|---|---|---|
| B1 | Theorem B1 (explicit counterexample, $\mathrm{Lip}\le\frac38\min\{\gamma,1\}$, $t'=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$) | [proved] | §§3–4 |
| KV | Kirszbraun–Valentine theorem (arbitrary $S$, same constant) | [literature] | §2.1 |
| R | Reduction lemma (well-definedness follows from (R); no injectivity needed) | [proved] | §2.2 |
| P | Profile bounds (P1)–(P5) | [proved]; formulas also symbolically checked | §3.2 |
| I | Key identity (3.2) | [proved]; symbolically checked | §3.3 |
| T | Time change, finite extinction time | [proved] | §3.4 |
| 4.1 | Regularity: $x,Ax\in C^1([0,\infty);H)$, equation at every $t$, injectivity, extinction | [proved] | §4.1 |
| L | Global Lipschitz bound for all pairs (same epoch, different epochs, involving $t\ge t'$) | [proved] | §4.2 |
| N | B1 data: no extension differentiable at $0$; not $C^1$ at the nodes (cosine profile) | [proved] | §5.2 |
| V | Variable ratios: extension with $\mathrm{Lip}\le\frac78\gamma$, strictly differentiable at $0$, modulus $\le17(\log\frac\varepsilon r)^{-1/2}$ | [proved] | §5.3 |
| S | Segment lemma (local Lipschitz on an annular cover implies global) | [proved] | §5.3 |
| H | Type $\mathcal C$ forces $\int_0\beta^2dr/r=\infty$; no $C^{1,\alpha}$ and no bounded $D^2$ | [proved, scope type $\mathcal C$] | §5.4 |
| C1 | $C^1$ extension with $\sup\|D\mathcal F\|\le\gamma$ | [open] | §5.5 |
| Q2 | Backward uniqueness for $C^\infty$ $\mathcal G$ with bounded derivatives | [open], not addressed beyond H | — |
| num | True Lipschitz ratio $\approx0.19\gamma_0$ (bound $0.375\gamma_0$); $g=\frac{d}{dt}(Ax)+x$ confirmed by finite differences | [numerical] | §7 |

## 7. Numerical sanity checks (evidence only)

* `scratch_A/sym_check.py` (sympy): verifies (3.2), $\langle AE,E\rangle=q^na$, $g=\varepsilon e^{-\Theta}\Gamma$ via the chain rule, the formula
  for $dP/d\ell$ used in (P3), $P=0$ at the nodes, and the polar form of $P$. All differences simplify to $0$.
  `scratch_A/node_check.py` confirms the one-sided values $\frac{dP}{d\ell}(L)=(\frac{\pi^3}{4qL^2},0)$ and $\frac{dP}{d\ell}(0)=(0,\frac{q\pi^3}{4L^2})$ used in §5.2.
* `scratch_A/num_check.py`:
  - $\sup_\ell\|P-dP/d\ell\|/\gamma_0=0.199,\,0.191,\,0.189,\,0.188,\,0.1875$ for $\gamma_0=1,0.5,0.25,0.1,0.01$, against the written bound $0.375$.
  - A finite-difference check of $g=\frac d{dt}(Ax)+x$ in real time has relative error $\le1.2\times10^{-8}$.
  - Random and structured pairs on the actual curve (truncated to 8 coordinates, up to 6.5 epochs) give $\max\|g(s)-g(t)\|/\|x(s)-x(t)\|$ of
    $0.197\gamma_0$ (same epoch), $0.194\gamma_0$ (adjacent epochs), $0.194\gamma_0$ (far epochs) and $0.194\gamma_0$ (pairs with $0$), for $\gamma_0=1$.
    Similar values hold for $\gamma_0=0.5,0.25$.
* `scratch_A/num_check2.py`:
  - Lemma P constants for $L=\pi^2/(4k)$: $\sup\|P\|\approx1.55k$ (bound $1.714k$), $\sup\|dP/d\ell\|\approx0.23k$ (bound $0.818k$),
    $\sup\|P-dP/d\ell\|\approx1.59k$ (bound $3k$), and $\|P(L/2)\|\approx1.53k$ (lower bound $0.5k$).
  - Prop V: $t'$ partial sums converge ($\approx4.07\times10^3$ for $\gamma=1$), $\alpha_n(n+N_0)^3/N_0^3\le1$, $\sup\|\Gamma-\dot\Gamma\|/k_n\approx1.5$,
    and $k_{N-1}\sqrt{\Theta_N}\to1.92$.
