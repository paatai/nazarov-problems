Curated by Paata Ivanisvili

# N150: one construction for the two Beurling–Malliavin theorems (target `bm-common-approach`, constructor A)

Problem: N150 (P038-Q1), question of Mashreghi, Nazarov and Havin, *Beurling–Malliavin multiplier theorem: the seventh proof*, §3.3.
Times (PT): sketch 23:39 on 21 December 2026; this report: 22 December 2026 (see the end of the file).

**Status: PROVED.** For a locally finite multiset $\Lambda\subset\mathbb R$ and a Lipschitz $\Omega\ge0$ with finite logarithmic integral, one explicit formula gives, for every
$\sigma>D^*(\Lambda)$, a nonzero $f\in L^2$ with spectrum in $[0,\sigma]$ that vanishes on $\Lambda$ and satisfies $|f|\le e^{-\Omega}$. The case $\Lambda=\emptyset$ is
Theorem BM1, the case $\Omega=0$ is the hard half of Theorem BM2. Neither BM1 nor the multiplier theorem is used, and no function of small type ("multiplier") is
constructed on the way to BM2. The easy half of BM2 is proved in the same language, so both theorems are proved from scratch. Complements: the hard half of BM2 implies BM1 by Jensen's formula
(so the two theorems are equivalent by elementary arguments); up to an arbitrarily small increase of the spectrum, *every* admissible majorant is bounded below by a product of a majorant of the first class and one of
the second class; the common criterion for majorants on the lattice $\mathbb Z$ gets a direct proof; weights of finite energy and a criterion for arbitrary weights (statements S4(b) and S5 of a parallel target) are proved by the
same formula.
Not claimed: anything at the critical value $\sigma=D^*(\Lambda)$; novelty of the statements of BM1 and BM2.

**Independence.** The route (one scale for every zero, the scale function with quadratic tails, Theorems C and D) was fixed in `SKETCH.md` (23:39 PT) before anything in `targets/beurling-malliavin-common-method/` or
`targets/beurling-malliavin-real-variable/` was opened. After that exactly two files of the first folder were read: `MAIN_READY.txt` (23:39 PT; one line per claim) and `blind_statements_A.md` (23:41 PT; statements only).
Before the sketch, at about 22:45 PT, the older note `targets/bm-energy-real-variable/NOTE.md` (N151, 8–11 December) was read; it describes the method of the source and mentions a test in which $hu$ may jump by multiples of $\pi$ at real zeros, so the idea of Proposition 6.1 is not claimed as new here.
The test is written below in the form of statement S1 of that file (Proposition 6.1), and the statements S4(b), S5 (§12) are taken from it; all proofs are independent.

---

## 1. Notation and claims

$\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; the *spectrum* of $f\in L^2(\mathbb R)$ is the support of $\hat f$. If it is compact, $f$ is (a.e. equal to) the restriction of an entire function, and this representative is meant.
$dP(x)=\frac{dx}{\pi(1+x^2)}$, $L^1(P)=L^1(\mathbb R,dP)$, $P_y(s)=\frac{y}{\pi(s^2+y^2)}$ ($y>0$).
$$hf(x)=\frac1\pi\,\mathrm{p.v.}\!\int f(t)\Big(\frac1{x-t}+\frac t{1+t^2}\Big)dt\qquad(f\in L^1(P)).$$
$\Lambda$ is a locally finite multiset of reals, $\nu_\Lambda=\sum_{\lambda\in\Lambda}\delta_\lambda$ (with multiplicities), and "$f$ vanishes on $\Lambda$" means: to order at least the multiplicity.
For a bounded interval $I$, $|I|$ is its length and $c_I$ its centre. A countable family of bounded intervals (overlaps allowed) is **short** if
$\sum_I\frac{|I|^2}{1+\operatorname{dist}(0,I)^2}<\infty$; a family that is not short is **long**. For a positive Borel measure $m$, finite on bounded sets,
$$D^*(m)=\sup\{d\ge0:\ \text{there is a long family of pairwise disjoint bounded intervals with } m(I)\ge d|I|\text{ for all its members}\},\qquad D^*(\Lambda)=D^*(\nu_\Lambda).$$
This is the exterior Beurling–Malliavin density; $D^*(\mathbb Z)=1$.

> **Theorem A (both classes at once).** Let $\Lambda$ be a locally finite real multiset, $\Omega\ge0$ a Lipschitz function in $L^1(P)$, $D^*(\Lambda)<\sigma<\infty$, $M\ge1$. Then there is $f\in L^2(\mathbb R)$, $f\ne0$, with
> spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies $|f(x)|\le(1+|x|)^{-M}e^{-\Omega(x)}$ for all $x\in\mathbb R$.
>
> **Theorem A′ (the construction).** There are explicit $k\ge0$ on $\mathbb R$ (compactly supported, $k(s)\sim\log\frac1{|s|}$ at $0$; §2.2) and a function $L:\mathbb R\to[1,\infty)$ depending on $\Lambda,\Omega,\sigma$ (explicit, §3) such that
> $$u(x)=\int k\Big(\frac{x-t}{L(t)}\Big)\,(d\nu_\Lambda(t)+dt)$$
> (with $L$ replaced by a large constant for finitely many points of $\Lambda$) satisfies $u\in L^1(P)\cap L^2_{loc}$, $u\ge2\Omega-C$, and $hu(x)+\pi\sigma'x-\pi n_\Lambda(x)$ is a.e. equal to a nondecreasing function for some
> $\sigma'<\sigma$, where $n_\Lambda'=\nu_\Lambda$. If $\Omega=0$, the term $dt$ can be omitted.
>
> **Theorem B (the threshold is exact).** If $f\in L^2(\mathbb R)$, $f\neq0$, has spectrum in an interval of length $\sigma$ and vanishes on $\Lambda$, then $D^*(\Lambda)\le\sigma$.
>
> **Theorem H (multiplier theorem with prescribed zeros).** Let $F$ be an entire function of exponential type with $\int\log^+|F|\,dP<\infty$, $D^*(\Lambda)<\sigma<\infty$, $M\ge1$. There is $f\in L^2(\mathbb R)$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$ and satisfies
> $|f(x)|\max(1,|F(x)|)\le(1+|x|)^{-M}$ on $\mathbb R$. ($\Lambda=\emptyset$ is the multiplier theorem.)
>
> **Theorem C (BM2 implies BM1).** Suppose that for all $\Lambda$ and $\sigma>D^*(\Lambda)$ there is a nonzero $f\in L^2$ with spectrum in $[0,\sigma]$ and $f|_\Lambda=0$ (hard half of BM2). Then, by Jensen's formula and
> elementary covering arguments only: for every Lipschitz $\Omega\ge0$ in $L^1(P)$ and every $\sigma>0$ there is a nonzero $f\in L^2$ with spectrum in $[0,\sigma]$ and $|f|\le e^{-\Omega}$ (BM1).
>
> **Theorem D (structure of admissible majorants).** Let $\omega:\mathbb R\to[0,1]$ be any function and $\sigma\ge0$. Equivalent are:
> (i) for every $\sigma'>\sigma$ there is a nonzero $f\in L^2$ with spectrum in $[0,\sigma']$ and $|f|\le\omega$ on $\mathbb R$;
> (ii) for every $\sigma'>\sigma$ there are a locally finite real multiset $\Lambda$ with $D^*(\Lambda)\le\sigma'$, a Lipschitz function $\ell\ge1$ in $L^1(P)$ and $c>0$ with
> $$\omega(x)\ \ge\ c\,e^{-\ell(x)}\prod_{\lambda\in\Lambda,\ |x-\lambda|<\ell(x)}\frac{|x-\lambda|}{\ell(x)}\qquad\text{for all }x\in\mathbb R .$$
>
> **Theorem E (majorants on $\mathbb Z$).** Let $\omega:\mathbb Z\to[0,1]$, $0\le\sigma<1$. Equivalent are: (i) for every $\sigma'>\sigma$ there is a nonzero $f\in L^2(\mathbb R)$ with spectrum in $[0,\sigma']$ and $|f(n)|\le\omega(n)$ for all $n\in\mathbb Z$;
> (ii) for every $\sigma'>\sigma$ there is $Z\subset\mathbb Z$ with $D^*(Z)\le\sigma'$, $\omega>0$ on $\mathbb Z\setminus Z$ and $\sum_{n\in\mathbb Z\setminus Z}\frac{\log(1/\omega(n))}{1+n^2}<\infty$.
>
> **Theorems F, G (arbitrary weights; statements S4(b) and S5 of `beurling-malliavin-common-method/blind_statements_A.md`).** Finite energy with prescribed zeros, and the criterion by heavy cells: see §12.

### Claim ledger
| claim | status |
|---|---|
| Lemma 3.1 (scale function), Lemma 4.1 (rising sun), Theorem A′, Proposition 6.1 (test), Theorem A | [proved], self-contained except for textbook facts on $H^2$ and conjugate functions listed in §2 |
| Theorem B | [proved], Jensen's formula |
| Theorem H | [proved] from Lemma 8.2 and the proof of Theorem A |
| Theorem C | [proved], Jensen's formula |
| Theorem D | [proved] from Theorem A′, Proposition 6.1, Jensen's formula |
| Theorem E | [proved] from Theorems A, D |
| Theorems F, G | [proved]; statements taken from the parallel target |

---

## 2. Preliminaries

### 2.1 The operator $|D|$ and the function $hu$
For $\varphi\in C_c^\infty(\mathbb R)$ let $|D|\varphi(x)=\frac1\pi\int\frac{\varphi(x)-\varphi(t)}{(x-t)^2}dt$ (principal value) $=(H\varphi)'(x)$, $H\varphi(x)=\frac1\pi\mathrm{p.v.}\int\frac{\varphi(t)}{x-t}dt$. It is smooth and $O((1+x^2)^{-1})$.
For $u\in L^1(P)$ let $|D|u$ be the distribution $\langle|D|u,\varphi\rangle=\int u\,|D|\varphi\,dx$.

**(2.1)** *For $u\in L^1(P)\cap L^2_{loc}$: $(hu)'=|D|u$ in the sense of distributions.* Indeed, for $\varphi\in C^\infty_c$ we have $\int\varphi'=0$, hence by the antisymmetry of the kernel $\frac1{x-t}$ (Fubini after splitting $u$ into the part near
$\operatorname{supp}\varphi$, which is in $L^2$, and the rest) $\int hu\,\varphi'dx=-\int u\,H(\varphi')dt=-\int u\,|D|\varphi\,dt$.

Consequently, *for $\eta\ge0$: $hu(x)+\eta x-\pi n_\Lambda(x)$ is a.e. equal to a nondecreasing function if and only if $|D|u=\pi\mu-\eta\,dx$ with a positive measure $\mu\ge\nu_\Lambda$, finite on bounded sets.* We shall write this as $|D|u\ge\pi\nu_\Lambda-\eta$.
(A distribution whose derivative is a positive measure is a nondecreasing function.) Sign check: $u=\log\frac1{|x|}$ has $|D|u=\pi\delta_0$, and $hu$ jumps by $+\pi$ at $0$.

**(2.2) Vertical derivative.** *Let $u\in L^1(P)$ and $|D|u=\pi\mu-\eta\,dx$ with $\mu\ge0$, $\eta\ge0$. Then $P_y*\mu(x)<\infty$ and $\partial_y(P_y*u)(x)=\eta-\pi P_y*\mu(x)$ for all $x\in\mathbb R$, $y>0$; and for every $\varepsilon>0$ and a.e. $x$*
$$u(x)=P_\varepsilon*u(x)-\eta\varepsilon+\tfrac12\int\log\Big(1+\frac{\varepsilon^2}{(x-t)^2}\Big)d\mu(t). \tag{2.3}$$
*Proof.* Let $\varphi(t)=P_y(x-t)$. Then $H\varphi(t)=\frac1\pi\frac{t-x}{(t-x)^2+y^2}$, and $\partial_yP_y(x-t)=-\,(H\varphi)'(t)=-|D|\varphi(t)$ (Cauchy–Riemann equations for $\frac{i}{\pi(z-t)}$), so $\partial_y(P_y*u)(x)=-\int u|D|\varphi\,dt$.
Let $\chi\in C_c^\infty$, $0\le\chi\le1$, $\chi=1$ near $0$, $\chi$ even and nonincreasing in $|s|$, $\chi_R=\chi(\cdot/R)$. By definition $\int u|D|(\varphi\chi_R)=\pi\int\varphi\chi_Rd\mu-\eta\int\varphi\chi_R$. The function $\varphi(1-\chi_R)$ equals $R^{-2}\Psi_R(t/R)$, where
$\Psi_R(s)=O((1+s^2)^{-1})$ together with its first two derivatives, uniformly in $R\ge R_0(x,y)$; hence $|D|(\varphi(1-\chi_R))(t)=R^{-3}(|D|\Psi_R)(t/R)=O(R^{-3}(1+t^2/R^2)^{-1})=O(R^{-1}(1+t^2)^{-1})$, and $\int u|D|(\varphi(1-\chi_R))\to0$. By monotone convergence
$\int u|D|\varphi=\pi\int\varphi d\mu-\eta$; the left side is finite. Integrate over $y\in(y_0,\varepsilon)$ and let $y_0\to0$: $P_{y_0}*u(x)\to u(x)$ for a.e. $x$ (Fatou), and
$\pi\int_0^\varepsilon P_y(x-t)dy=\frac12\log(1+\varepsilon^2/(x-t)^2)$. $\square$

Two consequences: $P_y*u-\eta y$ is nonincreasing in $y$; and, since $\frac12\log(1+\varepsilon^2/d^2)\ge\log(\varepsilon/d)$ for $0<d<\varepsilon$,
$$u(x)\ \ge\ P_\varepsilon*u(x)-\eta\varepsilon+\int_0^\varepsilon\mu\big((x-\tau,x+\tau)\big)\frac{d\tau}\tau\qquad\text{for a.e. }x. \tag{2.4}$$

### 2.2 The kernel
For $M>0$ let $G_M(s)=\log\frac{M+\sqrt{M^2-s^2}}{|s|}$ for $0<|s|<M$, $G_M(s)=0$ for $|s|\ge M$, and $\beta_M(s)=\frac{M}{|s|\sqrt{s^2-M^2}}\mathbf 1_{|s|>M}$.

**(2.5)** *$|D|G_M=\pi\delta_0-\beta_M$, and $\int\beta_M=\pi$.*
*Proof.* In $\mathbb C_+$ put $\Phi(z)=\frac{M+\sqrt{M^2-z^2}}z$ with the branch that is positive on $(-M,M)$. With $z=M\sin w$, $|\operatorname{Re}w|<\frac\pi2$, $\operatorname{Im}w>0$, we get $\Phi=\cot\frac w2$, so $|\Phi|>1$ in $\mathbb C_+$, $|\Phi|=1$ on $|x|\ge M$, $|\Phi|\to1$ at infinity,
and $\log|\Phi|=G_M$ on $(-M,M)$; near $0$ the singularity is $\log\frac1{|z|}+O(1)$. Hence $\log|\Phi(x+iy)|=P_y*G_M(x)$. Moreover $(\log\Phi)'(z)=-\frac{1}{\sin w}\cdot\frac1{M\cos w}=-\frac{M}{z\sqrt{M^2-z^2}}$, so
$-\partial_y(P_y*G_M)(x)=\operatorname{Im}(\log\Phi)'(x+iy)=\operatorname{Im}\big[-\tfrac1z\big]+\operatorname{Im}\big[\tfrac1z-\tfrac{M}{z\sqrt{M^2-z^2}}\big]$, $z=x+iy$. As $y\to0$ the first term tends to $\pi\delta_0$, and the second one converges in $L^1_{loc}$ to its boundary values
(the singularities at $\pm M$ are of order $\frac12$, there is none at $0$), which are $0$ for $|x|<M$ and $-\beta_M(x)$ for $|x|>M$ (on $x>M$ the root has the boundary value $-i\sqrt{x^2-M^2}$, on $x<-M$ it is $+i\sqrt{x^2-M^2}$). Since $\int G_M|D|\varphi=\lim_{y\to0}\int(-\partial_yP_y*G_M)\varphi$, (2.5) follows.
The substitution $s=M/\cos\phi$ gives $\int\beta_M=2\int_0^{\pi/2}d\phi=\pi$. $\square$

($G_M$ is the Green function of $\mathbb C\setminus\{x\in\mathbb R:|x|\ge M\}$ with pole $0$, and $\beta_M/\pi$ is the harmonic measure of the two slits.)

Fix once and for all $w\in C_c^\infty((1,2))$, $w\ge0$, $\int w=1$, and put $k(s)=\int_1^2w(M)G_M(s)\,dM$, $b(s)=\int_1^2w(M)\beta_M(s)\,dM$.

**(2.6)** *$k$ is even, $\ge0$, vanishes for $|s|\ge2$, is continuous off $0$, and $k(s)\ge\log\frac1{|s|}$ for all $s\neq0$ (for $|s|\geq 1$ this is trivial), $k(s)\le\log\frac4{|s|}$ for $0<|s|<2$. In particular $k\in L^1\cap L^2$.*
**(2.7)** *$b\ge0$, $\int b=\pi$, $b\in C^\infty$, $b=0$ on $[-1,1]$, and $b(s)+|b'(s)|(1+|s|)\le C_0\min(1,s^{-2})$.*
**(2.8)** *For $L>0$, $t\in\mathbb R$: $|D|\big[k(\tfrac{\cdot-t}L)\big]=\pi\delta_t-\tfrac1Lb(\tfrac{\cdot-t}L)$.*
*Proof.* (2.6): $\log\frac M{|s|}\le G_M(s)\le\log\frac{2M}{|s|}$ for $|s|<M$. (2.8): scaling of (2.5). (2.7): with $M=|s|\sin\phi$ we get $b(s)=\int_0^{\pi/2}w(|s|\sin\phi)\sin\phi\,d\phi$, which is smooth and vanishes for $|s|\le1$; for $|s|\ge3$ the integrand lives on $\sin\phi<2/|s|$, i.e. on
$\phi<\pi/|s|$, so $b\le C|s|^{-2}$, and $|b'(s)|\le\int|w'(|s|\sin\phi)|\sin^2\phi\,d\phi\le C|s|^{-3}$. $\square$

### 2.3 Textbook facts that are used
(T1) *Conjugate functions.* If $g$ is measurable, $|g|\le1$ and $0<\kappa<\pi/2$, then $\int e^{\kappa|hg|}dP\le\frac2{\cos\kappa}$, and $h(hg)=-g+\int g\,dP$ a.e. (After the Cayley map $h$ is the conjugation operator of the circle, normalized to vanish at the centre; $\operatorname{Re}e^{\mp i\kappa(g+ihg)}=e^{\pm\kappa hg}\cos\kappa g$,
and the mean value of $e^{\mp i\kappa(g+ihg)}$ has modulus $1$.)
(T2) *Outer functions.* If $w_0\in L^1(P)$ is real, there is an outer function $O$ in $\mathbb C_+$ with boundary values $O=e^{-w_0-ihw_0}$ a.e.; the product of an outer function and a function of $H^\infty$ that belongs to $L^2(\mathbb R)$ on the boundary is in $H^2(\mathbb C_+)$, i.e. has spectrum in $[0,\infty)$ (Smirnov).
(T3) For $f\in L^2$, $f\ne0$, with compact spectrum, $\log|f|\in L^1(P)$.

---

## 3. The scale function

Write $\beta_0(s)=\min(1,s^{-2})$. "Short" may equivalently be tested with $\sum|I|^2/(1+|c_I|)^2$: if $|I|\le1+\operatorname{dist}(0,I)$, then $1+|c_I|$ and $1+\operatorname{dist}(0,I)$ are comparable; if $|I|>1+\operatorname{dist}(0,I)$, the
corresponding terms of both series are $\geq 4/9$, so both series diverge if there are infinitely many such $I$.

> **Lemma 3.1.** Let $\{I_j\}_{j\in\mathcal J}$ be a short family (overlaps allowed) and $0<\varepsilon\le\frac1{16}$. There are a finite set $\mathcal F\subset\mathcal J$ and a function $L:\mathbb R\to[\frac1\varepsilon,\infty)$ such that
> (a) $|L(x)-L(y)|\le\varepsilon|x-y|$ and $L(x)\le\frac1\varepsilon+\varepsilon|x|$;
> (b) $|I_j|\le\varepsilon L(x)$ for all $j\in\mathcal J\setminus\mathcal F$, $x\in I_j$;
> (c) $\int L\,dP<\infty$;
> (d) for every Borel function $\beta$ on $\mathbb R$ with $0\le\beta\le C_\beta\beta_0$ and every $x\in\mathbb R$: $\displaystyle\int\beta\Big(\frac{x-t}{L(t)}\Big)\frac{dt}{L(t)}\le\int\beta\,ds+\varepsilon C_\beta .$

*Proof.* Let $A=2/\varepsilon$, let $B\ge1$, $A'\ge\max(A,10)$ and $0<\vartheta\le\frac1{10}$ be parameters to be chosen in this order, depending on $\varepsilon$ only. Since the family is short, there is a finite $\mathcal F$ with
$\sum_{j\notin\mathcal F}|I_j|^2/(1+|c_{I_j}|)^2\le\vartheta^2/4$. Let $\mathcal K=\{j\notin\mathcal F:|I_j|>1\}$, and for $j\in\mathcal K$ write $l_j=|I_j|$, $c_j=c_{I_j}$. For $j\in\mathcal K$ we have $1<l_j\le\frac\vartheta2(1+|c_j|)$, so $|c_j|\ge1$, $1+|c_j|\le2|c_j|$ and
$$l_j\le\vartheta|c_j|,\qquad \sum_{j\in\mathcal K}(l_j/c_j)^2\le\vartheta^2. \tag{3.1}$$
Define
$$q_j(x)=Al_j\Big(1+\frac{|x-c_j|}{A'l_j}\Big)^{-2},\quad \theta_j(x)=\min\Big(1,\frac{|x|}{|c_j|}\Big)^2,\quad p_j=\theta_jq_j,\qquad L^\sharp=\sup_{j\in\mathcal K}p_j,\qquad \boxed{L=\tfrac1\varepsilon+L^\sharp}$$
($\sup\emptyset=0$).

*(i) Growth at infinity.* $p_j(x)\le Al_j\min(1,|x|/|c_j|)\le A\vartheta|x|$ by (3.1). So $L^\sharp(x)\le A\vartheta|x|$.

*(ii) Lipschitz constant.* $|q_j'|\le\frac{2A}{A'}$, $|\theta_j'|\le\frac2{|c_j|}$, $q_j\le Al_j$; so $p_j$, and hence $L^\sharp$ and $L$, are Lipschitz with constant $\delta:=\frac{2A}{A'}+2A\vartheta$.

*(iii) Property (b).* If $j\in\mathcal K$ and $x\in I_j$, then $|x-c_j|\le l_j/2$, $|x|\ge(1-\frac\vartheta2)|c_j|$, so $p_j(x)\ge Al_j(1+\frac1{2A'})^{-2}(1-\frac\vartheta2)^2\ge Al_j\big(\tfrac{20}{21}\cdot\tfrac{19}{20}\big)^2\ge\frac{A l_j}2=\frac{l_j}\varepsilon$.
If $j\notin\mathcal F$, $|I_j|\le1$, then $|I_j|\le\varepsilon\cdot\frac1\varepsilon\le\varepsilon L$.

*(iv) Property (c).* On $|x|\ge|c_j|/2$ we have $\frac{1}{\pi(1+x^2)}\le\frac4{\pi c_j^2}$ and $\int q_jdx=2AA'l_j^2$. On $|x|<|c_j|/2$ we have $|x-c_j|\ge|c_j|/2$, $q_j\le4AA'^2l_j^3/c_j^2$, and $\int_{|x|<|c_j|/2}\theta_jdP\le\frac1{\pi c_j^2}\int_{|x|<|c_j|/2}\frac{x^2}{1+x^2}dx\le\frac1{\pi|c_j|}$. Hence
$$\int L^\sharp dP\le\sum_{j\in\mathcal K}\int p_jdP\le\sum_{j\in\mathcal K}\Big(\frac{8AA'}\pi\frac{l_j^2}{c_j^2}+\frac{4AA'^2}\pi\frac{l_j^3}{|c_j|^3}\Big)\le4AA'^2\vartheta^2. \tag{3.2}$$

*(v) Slow growth.* **For $|s|\le|x|/2$:**
$$L(x+s)\le9L(x)+6\,(A/A')^{2/3}|s|^{2/3}L(x)^{1/3}. \tag{3.3}$$
It suffices to prove this for each $p_j$ in place of $L$ on the left and with $p_j(x)$ on the right ($\frac1\varepsilon\le L(x)$, and take the supremum). Since $|x+s|\le\frac32|x|$, $\theta_j(x+s)\le\frac94\theta_j(x)$. For $q_j$ (drop $j$): if $|s|\le|x-c|/2$, then $|x+s-c|\ge|x-c|/2$ and $q(x+s)\le4q(x)$.
If $|x-c|<2|s|\le A'l$, then $q(x+s)\le Al\le4q(x)$. If $|x-c|<2|s|$ and $2|s|>A'l$, then $1+\frac{|x-c|}{A'l}\le\frac{4|s|}{A'l}$, so $q(x)\ge\frac{AA'^2l^3}{16s^2}$, and
$q(x+s)\le Al\le A\big(\frac{16s^2q(x)}{AA'^2}\big)^{1/3}=\big(16\tfrac{A^2}{A'^2}\big)^{1/3}|s|^{2/3}q(x)^{1/3}$. Therefore
$p_j(x+s)\le\frac94\theta_j(x)\big[4q_j(x)+16^{1/3}(A/A')^{2/3}|s|^{2/3}q_j(x)^{1/3}\big]\le9p_j(x)+6(A/A')^{2/3}|s|^{2/3}p_j(x)^{1/3}$, because $\theta_j\le\theta_j^{1/3}$ and $\frac94\cdot16^{1/3}<6$.

*(vi) Property (d).* Fix $x$, let $\lambda=L(x)\ge\frac1\varepsilon\geq 16$ and assume $2B\delta\le\frac12$. Split the integral into three parts.

$N_1=\{|t-x|\le B\lambda\}$. Here $L(t)\ge(1-\delta B)\lambda\ge\lambda/2$, so $U(t)=\frac{x-t}{L(t)}$ is Lipschitz with $|U|\le2B$ and $U'=-\frac1{L}(1+UL')$ a.e., $|UL'|\le2B\delta\le\frac12$. Hence $U$ is strictly decreasing on $N_1$, $\frac1{L(t)}\le\frac{|U'(t)|}{1-2B\delta}$, and by the change of variables
$\int_{N_1}\beta(U)\frac{dt}L\le\frac1{1-2B\delta}\int\beta\le\int\beta+4B\delta\int\beta\le\int\beta+16B\delta C_\beta$.

$N_2=\{B\lambda<|t-x|\le|x|/2\}$. Here $\beta(U)\frac1L\le C_\beta\frac{L(t)}{(x-t)^2}$, and (3.3) gives
$\int_{N_2}\beta(U)\frac{dt}{L}\le C_\beta\int_{|s|>B\lambda}\Big(\frac{9\lambda}{s^2}+\frac{6(A/A')^{2/3}\lambda^{1/3}}{|s|^{4/3}}\Big)ds\le C_\beta\big(18B^{-1}+36B^{-1/3}\big)$.
(This is the point where the exponent $\frac23<1$ matters: for a function that is only Lipschitz the corresponding integral diverges logarithmically.)

$N_3=\{|t-x|>\max(B\lambda,|x|/2)\}$. Here $|t|\le3|t-x|$ and $|t-x|\ge1$, so $(x-t)^2\ge\frac12(1+\frac{t^2}9)\ge\frac{1+t^2}{18}$, and
$\int_{N_3}\beta(U)\frac{dt}L\le C_\beta\int_{N_3}\frac{\varepsilon^{-1}+L^\sharp(t)}{(x-t)^2}dt\le C_\beta\Big(\frac{2\varepsilon^{-1}}{B\lambda}+18\pi\int L^\sharp dP\Big)\le C_\beta\Big(\frac2B+18\pi\int L^\sharp dP\Big)$.

Altogether the integral in (d) is at most $\int\beta+C_\beta\big[16B\delta+20B^{-1}+36B^{-1/3}+18\pi\int L^\sharp dP\big]$. Choose $B$ so that $20B^{-1}+36B^{-1/3}\le\frac\varepsilon4$, then $A'$ so that $16B\cdot\frac{2A}{A'}\le\frac\varepsilon4$, then $\vartheta$ so that $16B\cdot2A\vartheta\le\frac\varepsilon4$ and
$18\pi\cdot4AA'^2\vartheta^2\le\frac\varepsilon4$. The bracket is then at most $\varepsilon$; moreover $2B\delta\leq\frac12$, $\delta\le\varepsilon$ and $A\vartheta\le\varepsilon$, which gives (a). $\square$

**Remark 3.2.** The function $L$ replaces the "regularized systems of cells" in the source. The exponent $2$ in $q_j$ can be any number $a>1$: $a>1$ makes $\int q_j\lesssim l_j^2$ (hence (c)), and $a<\infty$ gives the exponent $\frac a{a+1}<1$ in (3.3) (hence (d)). The factor $\theta_j$ is needed because $l_j/|c_j|\to0$
may be slow, and then $\sum_jq_j(0)=\infty$.

**Lemma 3.3 (comparison).** Let $L$ be as in Lemma 3.1 and $j\notin\mathcal F$. If $t'\in I_j$ and $t\in3\bar I_j$ (the concentric closed interval of length $3|I_j|$), then for all $x\in\mathbb R$
$$\frac1{L(t)}\beta_0\Big(\frac{x-t}{L(t)}\Big)\le\frac{10}{L(t')}\beta_0\Big(\frac{x-t'}{L(t')}\Big),\qquad \frac{L(t)}{1+t^2}\le10\,\frac{L(t')}{1+t'^2}.$$
*Proof.* $|t-t'|\le2|I_j|\le2\varepsilon L(t')$, hence $|L(t)-L(t')|\le2\varepsilon^2L(t')\le\frac{L(t')}{128}$. Since $\frac1{1+s^2}\le\beta_0(s)\le\frac2{1+s^2}$, the quotient of the two sides of the first inequality (without the factor $10$) is at most
$2\,\frac{L(t)}{L(t')}\cdot\frac{L(t')^2+(x-t')^2}{L(t)^2+(x-t)^2}$. Here $(x-t')^2\le2(x-t)^2+8\varepsilon^2L(t')^2$ and $(1+8\varepsilon^2)L(t')^2\le2L(t)^2$, so the last fraction is at most $2$, and the quotient is at most $5$.
For the second inequality: by (a), $|t-t'|\le2\varepsilon L(t')\le2+2\varepsilon^2|t'|\le2+\frac{|t'|}{128}$, so $|t'|\le\frac{128}{127}(|t|+2)$ and $1+t'^2\le1+2.04(t^2+4)\le9.2(1+t^2)$. $\square$

---

## 4. Where is $\Lambda$ too dense: the rising sun lemma

> **Lemma 4.1.** Let $m$ be a positive Borel measure on $\mathbb R$, finite on bounded sets, and $D^*(m)<\rho<\infty$. There is a short family of pairwise disjoint intervals $I_j=(a_j,b_j]$ such that $m(I_j)=\rho|I_j|$ for all $j$, and
> $m(E)\le\rho|E|$ for every Borel set $E\subset V:=\mathbb R\setminus\bigcup_jI_j$.

*Proof.* Let $H$ be the right-continuous function with $H(y)-H(x)=m((x,y])-\rho(y-x)$ for $x<y$, $H(0)=0$. It has left limits and $H(x-)\le H(x)$. Let $U=\{x:H(y)>H(x)\text{ for some }y>x\}$.

*$U$ is open.* Let $x\in U$, $y>x$, $H(y)>H(x)$. If $x'\downarrow x$ then $H(x')\to H(x)$; if $x'<x$ then $H(x')\le H(x)+\rho(x-x')$. In both cases $H(x')<H(y)$ and $x'<y$ when $|x'-x|$ is small.

*Claim 1. Let $x\in U$ and $s=\sup\{y\ge x:H(y)\ge H(x)\}$. If $s<\infty$, then $H(s)\ge H(x)$ and $s\notin U$.* There are $y_i\to s$, $y_i\le s$, with $H(y_i)\ge H(x)$, and $H(s)\ge H(s-)$; this gives $H(s)\ge H(x)$. If $s\in U$, there is $y>s$ with $H(y)>H(s)\ge H(x)$, contradicting the definition of $s$.

*Claim 2. Let $(a,b)$ be a component of $U$, $-\infty\le a<b<\infty$. Then $H(x)\le H(b)$ for $x\in(a,b)$, and if $a>-\infty$, then $m((a,b])=\rho(b-a)$.* Since $b\notin U$, $H(y)\le H(b)$ for $y>b$. Let $x\in(a,b)$ and suppose $H(x)>H(b)$. Then $H(y)<H(x)$ for all $y\ge b$, so $s<b$ in Claim 1
and $s\in[x,b)\subset U$, a contradiction. If $a>-\infty$, then $a\notin U$, so $H(b)\le H(a)$, and by right continuity $H(a)=\lim_{x\downarrow a}H(x)\le H(b)$.

*Claim 3. All components of $U$ are bounded.* If $(a,\infty)\subset U$, then for $x>a$ Claim 1 gives $s=\infty$ (because $s\in(a,\infty)$ would be in $U$). So we find $1<x_0<x_1<\dots$ in $(a,\infty)$ with $x_{i+1}\ge2x_i$, $H(x_{i+1})\ge H(x_i)$. The intervals $J_i=(x_i,x_{i+1}]$ satisfy $m(J_i)\ge\rho|J_i|$, $|J_i|\ge x_i$;
they form a long family, so $D^*(m)\ge\rho$, a contradiction. If $(-\infty,b)$ is a component with $b<\infty$, then $m((x,b])\ge\rho(b-x)$ for all $x<b$ by Claim 2. Let $D^*(m)<\rho'<\rho$, $\rho'>0$. Starting with $x_0=b$ choose $x_{i+1}<-2|x_i|-1$ so negative that
$m((x_{i+1},x_i])\ge\rho(b-x_{i+1})-m((x_i,b])\ge\rho'(x_i-x_{i+1})$. The family $(x_{i+1},x_i]$ is long, so $D^*(m)\ge\rho'$, a contradiction.

Let $(a_j,b_j)$ be the components of $U$ and $I_j=(a_j,b_j]$. Since $b_j\notin U$, the $I_j$ are pairwise disjoint, and $m(I_j)=\rho|I_j|$ by Claim 2. If the family were long, then $D^*(m)\ge\rho$. So it is short.

*The set $V$.* We have $V\subset\mathbb R\setminus U$. If $x\in V$, then $m(\{x\})=0$: otherwise $H(x-)<H(x)$, so a left neighbourhood of $x$ lies in $U$, in one component $(a_j,b_j)$, and as $x\notin U$, $x=b_j\in I_j$.
Let $\alpha<\beta$ be in $V$. An interval $I_j$ that meets $(\alpha,\beta]$ contains neither $\alpha$ nor $\beta$, hence is contained in $(\alpha,\beta]$. Therefore
$m(V\cap(\alpha,\beta])-\rho|V\cap(\alpha,\beta]|=H(\beta)-H(\alpha)-\sum_{I_j\subset(\alpha,\beta]}(m(I_j)-\rho|I_j|)=H(\beta)-H(\alpha)\le0$, because $\alpha\notin U$. For arbitrary $\alpha<\beta$ with $V\cap(\alpha,\beta]\ne\emptyset$ let $\alpha',\beta'$ be the infimum and the supremum of
$V\cap(\alpha,\beta]$. Then $\beta'\in V$ (if $\beta'\in I_j$, then points of $V$ cannot approach $\beta'$ from the left, and $\beta'$ is not attained), and, choosing $\alpha_i\in V\cap(\alpha,\beta]$, $\alpha_i\downarrow\alpha'$ (constant if the infimum is attained), $V\cap(\alpha,\beta]$ is the increasing union of
$V\cap(\alpha_i,\beta']$ up to at most one point of $V$, which has $m$-measure $0$. So $m(V\cap(\alpha,\beta])\le\rho|V\cap(\alpha,\beta]|$ for all half-open intervals, hence $m(E)\le\rho|E|$ for all Borel $E\subset V$. $\square$

---

## 5. The majorant for prescribed zeros

> **Proposition 5.1.** Let $\{I_j\}_{j\in\mathcal J}$ be a short family of **pairwise disjoint** intervals, contained in a possibly larger short family to which Lemma 3.1 is applied with $\varepsilon\le\frac1{16}$; let $\mathcal F$, $L$ be the objects of that lemma. Let $\rho\ge0$ and
> $m=\sum_{j\in\mathcal J\setminus\mathcal F}\mu_j+m_0$, where $\mu_j$ is a positive measure on $3\bar I_j$ with $\mu_j(\mathbb R)\le\rho|I_j|$ and $0\le m_0\le\rho\,dx$. Put
> $$u(x)=\int k\Big(\frac{x-t}{L(t)}\Big)dm(t).$$
> (A) $u\ge0$, $u\in L^1(P)\cap L^2_{loc}(\mathbb R)$, and $|D|u=\pi m-g\,dx$ with $g(x)=\int\frac1{L(t)}b\big(\frac{x-t}{L(t)}\big)dm(t)$, $0\le g\le C_1\rho$.
> (B) If, moreover, every $\mu_j$ is carried by $I_j$ and $m_0$ is carried by $V=\mathbb R\setminus\bigcup_{j\in\mathcal J}I_j$, then $g\le\rho(\pi+C_1\varepsilon)$.
> Here $C_1$ is an absolute constant.

*Proof.* *The bound for $g$ in (A).* By (2.7) and Lemma 3.3, for $j\notin\mathcal F$, $\int\frac1{L(t)}b\big(\frac{x-t}{L(t)}\big)d\mu_j(t)\le C_0\rho|I_j|\sup_{t\in3\bar I_j}\frac1{L(t)}\beta_0\big(\frac{x-t}{L(t)}\big)\le10C_0\rho\int_{I_j}\frac1{L(t')}\beta_0\big(\frac{x-t'}{L(t')}\big)dt'$. The $I_j$ are disjoint; summing and adding the part of $m_0$ we get
$g(x)\le11C_0\rho\int\frac1L\beta_0\big(\frac{x-t}{L(t)}\big)dt\le11C_0\rho\,(4+\varepsilon)$ by Lemma 3.1(d) ($\int\beta_0=4$).

*The bound for $g$ in (B).* Fix $x$ and let $Q(t)=\frac1{L(t)}b\big(\frac{x-t}{L(t)}\big)$, a locally Lipschitz function of $t$. With $U=\frac{x-t}{L(t)}$ we have $Q'=-\frac{L'}{L^2}b(U)-\frac1{L^2}b'(U)(1+UL')$, so $L|Q'|\le\frac1L\big[b(U)+|b'(U)|(1+|U|)\big]\le\frac{C_0}L\beta_0(U)$ (as $|L'|\le1$). Hence, for $j\notin\mathcal F$,
$$\int_{I_j}Q\,d\mu_j\le\rho|I_j|\sup_{I_j}Q\le\rho\int_{I_j}Q\,dt+\rho|I_j|\int_{I_j}|Q'|dt\le\rho\int_{I_j}Q\,dt+\rho\varepsilon\int_{I_j}L|Q'|dt .$$
Summing, and using $m_0\le\rho\mathbf 1_Vdx$: $g(x)\le\rho\int Q\,dt+\rho\varepsilon C_0\int\frac1L\beta_0(U)dt\le\rho(\pi+C_0\varepsilon)+\rho\varepsilon C_0(4+\varepsilon)$ by Lemma 3.1(d) for $\beta=b$ and $\beta=\beta_0$.

*Integrability.* If $|t|\ge8/\varepsilon$, then $2L(t)\le\frac2\varepsilon+2\varepsilon|t|\le\frac{|t|}2$, so $k(\frac{x-t}{L(t)})\ne0$ only for $|x|\ge\frac{|t|}2$, and $\int k(\frac{x-t}{L(t)})dP(x)\le\frac4{\pi t^2}L(t)\int k$. If $|t|<8/\varepsilon$, this integral is at most $\frac1\pi L(t)\int k$. So it is at most $C_\varepsilon\frac{L(t)}{1+t^2}$ for all $t$. By Lemma 3.3,
$\int\frac{L(t)}{1+t^2}dm(t)\le10\rho\sum_j\int_{I_j}\frac{L}{1+t^2}dt+\rho\int\frac L{1+t^2}dt\le11\pi\rho\int L\,dP<\infty$. By Fubini $\int u\,dP<\infty$.
If $|x|\le R$ and $k(\frac{x-t}{L(t)})\ne0$, then $|t|\le R':=\max(\frac8\varepsilon,2R)$ (for $|t|\ge8/\varepsilon$ we have $|x|\ge|t|/2$). $L$ is bounded on $[-R',R']$ and $m([-R',R'])<\infty$ (the last display), so by Minkowski's inequality
$\|u\|_{L^2(-R,R)}\le\int_{|t|\le R'}L(t)^{1/2}\|k\|_{L^2}dm(t)<\infty$.

*The formula.* For $\varphi\in C_c^\infty$, $|D|\varphi=O((1+x^2)^{-1})$, so Fubini's theorem and (2.8) give $\int u|D|\varphi\,dx=\int\big[\pi\varphi(t)-\int\tfrac1{L(t)}b(\tfrac{x-t}{L(t)})\varphi(x)dx\big]dm(t)=\pi\int\varphi\,dm-\int\varphi g\,dx$. $\square$

---

## 6. From the majorant to the function: the test with prescribed zeros

This is the real-variable test of the source (its Theorem 1), with integer jumps of $\frac1\pi hu$ prescribed at the points of $\Lambda$. It is also statement S1 of the parallel target.

> **Proposition 6.1.** Let $u\ge0$, $u\in L^1(P)\cap L^2_{loc}$, $\eta\ge0$, and $|D|u\ge\pi\nu_\Lambda-\eta$ (equivalently, $hu+\eta x-\pi n_\Lambda$ is a.e. equal to a nondecreasing function). Let $\sigma>\eta/\pi$ and $M\ge1$. There is $f\in L^2(\mathbb R)$ with $|f|>0$ a.e. and
> spectrum in $[0,\sigma]$ that vanishes on $\Lambda$ and satisfies
> (a) for every $\varepsilon>0$: $|f(x)|\le C_\varepsilon(1+|x|)^{-M}e^{-P_\varepsilon*u(x)}$ for a.e. $x$;
> (a′) for a.e. $x$: $\displaystyle|f(x)|\le C(1+|x|)^{-M}e^{-P_1*u(x)}\prod_{\lambda\in\Lambda,|x-\lambda|<1}|x-\lambda|$;
> (b) $\int|f|^pe^{p\theta u}(1+|x|)^Mdx<\infty$ whenever $p\ge1$, $0\le\theta\le1$, $p\theta<1$.

*Proof.* *Construction.* We may take $n_\Lambda$ integer valued. Let $\pi R$ be the nondecreasing right-continuous function that equals $hu+\eta x-\pi n_\Lambda$ a.e., and $\mu_0=dR\ge0$. By (2.1), $|D|u=\pi\mu-\eta$ with $\mu=\nu_\Lambda+\mu_0$. Let $\sigma_1=\frac12(\sigma+\frac\eta\pi)$, $a_1=\sigma_1-\frac\eta\pi>0$,
$$N(x)=R(x)+a_1x,\qquad s=N-[N]-\tfrac12\in[-\tfrac12,\tfrac12),\qquad W=\pi hs,\qquad w_0=u+W .$$
($[\cdot]$ is the integer part.) By (T1) $W\in L^p(P)$ for all $p<\infty$, so $w_0\in L^1(P)$. Again by (T1), $hW=-\pi s+c_1$ a.e., so a.e.
$$hw_0=\pi R-\eta x+\pi n_\Lambda-\pi N+\pi[N]+\tfrac\pi2+c_1=\pi(n_\Lambda+[N])-\pi\sigma_1x+c_2 .$$
Let $O$ be the outer function with $O=e^{-w_0-ihw_0}$ a.e. on $\mathbb R$ (T2). Since $n_\Lambda+[N]$ is integer valued,
$$O=e^{-ic_2}(-1)^{n_\Lambda+[N]}e^{i\pi\sigma_1x}e^{-w_0},\qquad\text{so}\qquad O=c\,e^{2\pi i\sigma_1x}\,\overline O\ \text{ a.e.},\quad|c|=1. \tag{6.1}$$
Let $K\in\mathbb N$, $a=(\sigma-\sigma_1)/K$, $E(x)=\Big(\frac{e^{2\pi iax}-1}{2\pi iax}\Big)^K$. Then $E\in H^\infty(\mathbb C_+)$, $|E(x)|\le C(1+|x|)^{-K}$, $E\ne0$ a.e., $E=e^{2\pi iKax}\overline E$. Put $f=O\,E$.

*Spectrum.* By (6.3) below $|O(x)|\le C(1+|x|)^{C_2}$ a.e. with some $C_2$, so $f\in L^2$ if $K>C_2+1$, and by (T2) the spectrum of $f$ is in $[0,\infty)$. By (6.1), $f=c\,e^{2\pi i\sigma x}\overline f$; the spectrum of $\overline f$ is in $(-\infty,0]$, so that of $f$ is in $(-\infty,\sigma]$. Clearly $|f|>0$ a.e.

*The pointwise bound.* For $x\in\mathbb R$, $\tau>0$ put $\mu_0(x,\tau)=\mu_0((x-\tau,x+\tau))$, $\nu_\Lambda(x,\tau)=\nu_\Lambda((x-\tau,x+\tau))$. *For a.e. $x$ and all $0<\varepsilon\le1$,*
$$-w_0(x)\ \le\ -P_\varepsilon*u(x)-\int_0^\varepsilon\nu_\Lambda(x,\tau)\frac{d\tau}\tau+\log\frac1\varepsilon+C\log(2+|x|)+C, \tag{6.2}$$
*where $C$ does not depend on $x$ and $\varepsilon$.* Indeed, for a.e. $x$,
$$W(x)=\mathrm{p.v.}\!\!\int s(t)\Big(\frac1{x-t}+\frac t{1+t^2}\Big)dt=\int_0^1\big(s(x-\tau)-s(x+\tau)\big)\frac{d\tau}\tau+O(\log(2+|x|)),$$
because $|s|\le\frac12$ and $\int_{|x-t|\ge1}\big|\frac1{x-t}+\frac t{1+t^2}\big|dt=\int_{|x-t|\ge1}\frac{|1+xt|}{|x-t|(1+t^2)}dt\le C\log(2+|x|)$. Now $s(x+\tau)-s(x-\tau)=\big(N(x+\tau)-N(x-\tau)\big)-\big([N(x+\tau)]-[N(x-\tau)]\big)$ is at most $N(x+\tau)-N(x-\tau)$, since $[N]$ is
nondecreasing, and it is less than $1$. For all but countably many $\tau$, $N(x+\tau)-N(x-\tau)=\mu_0(x,\tau)+2a_1\tau$. Therefore
$$W(x)\ge-\int_0^1\min\big(1,\mu_0(x,\tau)+2a_1\tau\big)\frac{d\tau}\tau-C\log(2+|x|)\ge-\int_0^\varepsilon\min(1,\mu_0(x,\tau))\frac{d\tau}\tau-2a_1-\log\frac1\varepsilon-C\log(2+|x|).$$
On the other hand, by (2.4), $u(x)\ge P_\varepsilon*u(x)-\eta+\int_0^\varepsilon\big(\nu_\Lambda(x,\tau)+\mu_0(x,\tau)\big)\frac{d\tau}\tau$, where the integral is finite for a.e. $x$ since $u(x)<\infty$. Adding the two inequalities, and using $\mu_0\geq\min(1,\mu_0)$, we get (6.2). With $\varepsilon=1$, since $P_1*u\ge0$,
$$-w_0(x)\le-P_1*u(x)-\sum_{|x-\lambda|<1}\log\frac1{|x-\lambda|}+C_2\log(2+|x|)+C\ \le\ C_2\log(2+|x|)+C . \tag{6.3}$$

*Proof of (a), (a′).* Take $K\ge C_2+M+2$. (6.2) and $|f|=e^{-w_0}|E|$ give (a) for $\varepsilon\le1$, and (6.3) gives (a′). For $\varepsilon>1$ use $P_\varepsilon*u\le P_1*u+\eta(\varepsilon-1)$ (the remark before (2.4)).

*Zeros.* $f$ is entire. Let $\lambda\in\Lambda$ have multiplicity $n$. By (a′), $|f(x)|\le C|x-\lambda|^n$ for a.e. $x$ near $\lambda$, hence for all of them by continuity. So $f$ vanishes at $\lambda$ to order at least $n$.

*Proof of (b).* $-pw_0+p\theta u=-p(1-\theta)w_0-p\theta W$. By (6.3), $e^{-p(1-\theta)w_0}\le C(2+|x|)^{pC_2}$. Since $|2s|\le1$ and $\frac{p\theta\pi}2<\frac\pi2$, (T1) gives $\int e^{-p\theta W}dP\le\int e^{\frac{p\theta\pi}2|h(2s)|}dP<\infty$. Hence
$\int|f|^pe^{p\theta u}(1+|x|)^Mdx\le C\int(1+|x|)^{-pK+pC_2+M+2}e^{-p\theta W}dP<\infty$, because $p(K-C_2)\ge M+2$. $\square$

**Remark 6.2 (the same in the language of entire functions).** $v(x+iy)=\eta|y|-P_{|y|}*u(x)$ is subharmonic in $\mathbb C$ with Riesz measure $\mu\ge\nu_\Lambda$ on $\mathbb R$. The step $s=N-[N]-\frac12$ replaces the extra measure $\mu_0+a_1dx$ by unit point masses, so $e^{-i\pi\sigma_1z}O(z)$ extends to an entire
function with real zeros: the points of $\Lambda$ and the jumps of $[N]$. This is the usual atomization.

---

## 7. Proof of Theorems A′ and A; BM1 and BM2

**Lemma 7.1.** *Let $\Omega\ge0$ be Lipschitz with constant $K_0\geq 1$ and in $L^1(P)$. For every $\delta>0$ there is a short family of pairwise disjoint dyadic intervals $J_i$ such that $\Omega\le\delta|J_i|$ on $J_i$ and $\Omega=0$ outside $\bigcup J_i$.*
*Proof.* We may assume $\delta\leq K_0$. Call a dyadic interval $J=[n2^i,(n+1)2^i)$, $n,i\in\mathbb Z$, marked if $\sup_J\Omega\ge\frac\delta2|J|$. In a marked $J$ there is $x$ with $\Omega(x)\ge\frac\delta4|J|$, and $\Omega\ge\frac\delta8|J|$ on an interval of length $\frac{\delta}{8K_0}|J|$ contained in $J$ (one of the two sides of $x$ in $J$ is longer than
$\frac{\delta}{8K_0}|J|$), so
$$\int_J\Omega\,dx\ge\gamma|J|^2,\qquad\gamma=\frac{\delta^2}{64K_0}. \tag{7.1}$$
If $\Omega(x)>0$, small dyadic intervals containing $x$ are marked. A point $x$ is contained in no arbitrarily long marked intervals: if $x\in J$ and $|J|\ge|x|$, then $J\subset[-2|J|,2|J|]$ and by (7.1) $\int_{\{|t|>T\}}\Omega\,dP\ge\frac{\gamma|J|^2-\int_{-T}^T\Omega}{\pi(1+4|J|^2)}$ for every $T$; letting $|J|\to\infty$ we would get
$\int_{\{|t|>T\}}\Omega\,dP\ge\frac\gamma{4\pi}$ for all $T$, which is false. So every marked interval is contained in a maximal one; let $J_i$ be the maximal ones. They are pairwise disjoint, $\Omega=0$ off their union, and since the dyadic parent of $J_i$ is not marked, $\Omega<\frac\delta2\cdot2|J_i|$ on $J_i$.
The family is short: for $|J_i|\le1+\operatorname{dist}(0,J_i)$, $1+t^2\le10(1+\operatorname{dist}(0,J_i)^2)$ on $J_i$, so by (7.1) the sum of $\frac{|J_i|^2}{1+\operatorname{dist}(0,J_i)^2}$ over these $i$ is at most $\frac{10\pi}\gamma\int\Omega\,dP$; and a dyadic interval with $|J|>1+\operatorname{dist}(0,J)$ is
$[0,2^i)$ or $[-2^i,0)$, so there are at most two such $J_i$. $\square$

*Proof of Theorem A′.* Let $D^*(\Lambda)<\rho<\sigma'<\sigma$. Let $\{I_j\}$ be the family of Lemma 4.1 for $m=\nu_\Lambda$, and $\{J_i\}$ the family of Lemma 7.1 for $\Omega$ and $\delta=1$. The union of the two families is short. Let $0<\varepsilon\le\frac1{16}$ be so small that
$C_1(\rho+1)\varepsilon\le\frac\pi2(\sigma'-\rho)$, and let $\mathcal F$, $L$ be given by Lemma 3.1 for the union. The set of points of $\Lambda$ in $\bigcup_{I_j\in\mathcal F}I_j$ is a finite multiset $\Lambda_0$. Put, with a constant $L_*\ge1$,
$$u(x)=\int k\Big(\frac{x-t}{L(t)}\Big)\big(d\nu_{\Lambda\setminus\Lambda_0}(t)+dt\big)+\sum_{\lambda\in\Lambda_0}k\Big(\frac{x-\lambda}{L_*}\Big). \tag{7.2}$$
*The measure.* $\nu_{\Lambda\setminus\Lambda_0}$ is $\sum_{I_j\notin\mathcal F}\nu_\Lambda|_{I_j}+\nu_\Lambda|_V$, with $\nu_\Lambda(I_j)=\rho|I_j|$ and $\nu_\Lambda|_V\le\rho\,dx$ (in fact $\nu_\Lambda|_V=0$). Proposition 5.1(B), applied to this measure with the constant $\rho$ and to $dt$ with the family $\emptyset$ and the constant $1$, and (2.8) give
$u\in L^1(P)\cap L^2_{loc}$ and
$$|D|u\ \ge\ \pi\nu_\Lambda+\pi-\rho(\pi+C_1\varepsilon)-(\pi+C_1\varepsilon)-\frac{C_0\#\Lambda_0}{L_*}\ \ge\ \pi\nu_\Lambda-\pi\sigma' \tag{7.3}$$
if $L_*$ is large. By (2.1), $hu+\pi\sigma'x-\pi n_\Lambda$ is a.e. nondecreasing.
*The lower bound.* If $|t-x|\le\frac14L(x)$, then $\frac34L(x)\le L(t)$, $\frac{|x-t|}{L(t)}\le\frac13$ and $k(\frac{x-t}{L(t)})\ge\log3>1$. Hence
$$u(x)\ge\tfrac12L(x)\qquad(x\in\mathbb R). \tag{7.4}$$
On $J_i\notin\mathcal F$ this gives $u\ge\frac{|J_i|}{2\varepsilon}\ge8\,\Omega$. On the finitely many remaining $J_i$ the function $\Omega$ is bounded, and elsewhere it is $0$. So $u\ge8\,\Omega-C$. If $\Omega=0$, the term $dt$ and the family $\{J_i\}$ can be omitted: then (7.3) holds without the terms $\pi$ and $-(\pi+C_1\varepsilon)$. $\square$

*Proof of Theorem A.* Take $u$ from Theorem A′ and apply Proposition 6.1 with $\eta=\pi\sigma'<\pi\sigma$. We get $f\ne0$ with spectrum in $[0,\sigma]$, vanishing on $\Lambda$, and $|f|\le C(1+|x|)^{-M}e^{-P_1*u}$ a.e., hence for all $x$ by continuity of both sides. $L$ is Lipschitz with constant $\le1$ and $P_1$ has mass $\frac12$ on $[-1,1]$, so by (7.4)
$P_1*u(x)\ge\frac12P_1*L(x)\ge\frac14(L(x)-1)$; and $L\ge\frac{|J_i|}\varepsilon\ge16\,\Omega$ on $J_i\notin\mathcal F$, so $L\ge16\,\Omega-C$ on $\mathbb R$. Therefore $|f(x)|\le C'(1+|x|)^{-M}e^{-\Omega(x)}$ for all $x$. Divide by $C'$. $\square$

**Corollary 7.2.** (BM1) $\Lambda=\emptyset$, $\sigma>0$ arbitrary. (Hard half of BM2) $\Omega=0$: for $\sigma>D^*(\Lambda)$ there is $f\neq0$, $|f(x)|\le(1+|x|)^{-M}$, spectrum in $[0,\sigma]$, $f|_\Lambda=0$.

**Remark 7.3 (less regularity).** Of $\Omega$ only the conclusion of Lemma 7.1 for one $\delta>0$ was used: $\Omega\le\delta|J_i|$ on the intervals of a short disjoint family, $\Omega=0$ (or $\Omega\leq C$) elsewhere. (Then take $\varepsilon\le\frac1{16\delta}$.) This holds, for instance, if $\Omega\in L^1(P)$ is one-sided Lipschitz, $\Omega(y)\ge\Omega(x)-K_0(y-x)$ for $y>x$ (upward jumps are
allowed): in the proof of Lemma 7.1 the interval on which $\Omega\ge\frac\delta8|J|$ is now $[x,x+\frac\delta{8K_0}|J|]\subset3J$, so $\int_{3J}\Omega\ge\gamma|J|^2$ for marked $J$, the maximal marked intervals exist as before, and they form a short family by Lemma 8.2 below. For $\Lambda=\emptyset$ much weaker conditions are known (Vasilyev), and §12 gives a criterion.

---

## 8. Short families from Poisson averages; the easy half of BM2

**Lemma 8.1 (selection).** *Let $\mathcal C$ be a finite family of pairwise disjoint bounded intervals $c$ with lengths $h_c$ and centres $x_c$. There is $\mathcal G\subset\mathcal C$ with $\sum_{\mathcal G}h_c^2\ge\frac12\sum_{\mathcal C}h_c^2$ and $\sum_{c\in\mathcal G}\frac{h_c^2}{(t-x_c)^2+h_c^2}\le40\pi$ for all $t\in\mathbb R$.*
*Proof.* Put $S(c)=\sum_{c'\in\mathcal C,\,h_{c'}\ge h_c}\frac{h_{c'}^2}{(x_c-x_{c'})^2+h_{c'}^2}$. If $h_c\le h_{c'}$ and $y\in c$, then $(y-x_{c'})^2+h_{c'}^2\le2[(x_c-x_{c'})^2+h_{c'}^2]$, so $\frac{h_c}{(x_c-x_{c'})^2+h_{c'}^2}\le2\int_c\frac{dy}{(y-x_{c'})^2+h_{c'}^2}$. Hence
$$\sum_ch_c^2S(c)\le\sum_{c'}h_{c'}^2\sum_{c:h_c\le h_{c'}}\frac{h_{c'}h_c}{(x_c-x_{c'})^2+h_{c'}^2}\le\sum_{c'}h_{c'}^2\cdot2h_{c'}\int_{\mathbb R}\frac{dy}{(y-x_{c'})^2+h_{c'}^2}=2\pi\sum_{c'}h_{c'}^2 .$$
So $\mathcal G=\{c:S(c)\le4\pi\}$ satisfies the first requirement. Let $t\in\mathbb R$ and let $c_0\in\mathcal G$ minimize $|t-x_c|+h_c$ over $\mathcal G$; write $h_0,x_0$ for its data. If $c\in\mathcal G$, $h_c\ge h_0$, then $|x_c-x_0|\le|x_c-t|+|t-x_0|\le2|x_c-t|+h_c$, so
$(x_c-x_0)^2+h_c^2\le8[(x_c-t)^2+h_c^2]$, and the sum over these $c$ is at most $8S(c_0)\le32\pi$. If $h_c<h_0$, then $|x_c-t|+h_c\ge h_0$, so $(x_c-t)^2+h_c^2\ge\frac12h_0^2$, hence $\ge\frac14[(x_c-t)^2+h_0^2]$, and $\frac{h_c^2}{(x_c-t)^2+h_c^2}\le\frac{4h_ch_0}{(x_c-t)^2+h_0^2}\le8h_0\int_c\frac{dy}{(y-t)^2+h_0^2}$;
the sum over these $c$ is at most $8\pi$. $\square$

> **Lemma 8.2.** Let $g\ge0$, $g\in L^1(P)$, $\delta'>0$, and let $\mathcal C$ be a countable family of pairwise disjoint bounded intervals with $P_{h_c}*g(x_c)\ge\delta'h_c$ for all $c\in\mathcal C$. Then $\mathcal C$ is short. In particular this holds if $\int_{3c}g\,dt\ge\delta''h_c^2$ for all $c$, with some $\delta''>0$.

*Proof.* The second statement follows from the first one, since $P_{h_c}(x_c-t)\ge\frac4{13\pi h_c}$ on $3c$. The hypothesis is $\int\frac{g(t)}{(t-x_c)^2+h_c^2}dt\ge\pi\delta'$.

*Large $c$.* If $h_c>\frac14|x_c|$, then $t^2+h_c^2\le33[(t-x_c)^2+h_c^2]$, so $\pi\delta'\le33\int\frac{g(t)}{t^2+h_c^2}dt$, which tends to $0$ as $h_c\to\infty$. So these $c$ have bounded lengths and lie in a bounded set; being disjoint, they satisfy $\sum h_c^2<\infty$. The same is true for all $c$ with $h_c\le\frac14|x_c|$, $|x_c|\le2^{j_0}$, for every fixed $j_0$.

*Others.* Let $j\ge0$ and let $\mathcal C_j$ be the set of $c$ with $2^j\le|x_c|<2^{j+1}$, $h_c\le\frac14|x_c|$. For $c\in\mathcal C_j$
$$\int_{|t|\ge2^{j+2}}\frac{g\,dt}{(t-x_c)^2+h_c^2}\le\int_{|t|\ge2^{j+2}}\frac{4g}{t^2}dt,\qquad\int_{|t|\le2^{j-1}}\frac{g\,dt}{(t-x_c)^2+h_c^2}\le4^{1-j}\int_{|t|\le2^{j-1}}g\,dt .$$
Both tend to $0$ as $j\to\infty$ by dominated convergence. So there is $j_0$ such that for $j\ge j_0$, $c\in\mathcal C_j$, the integral over $B_j=\{2^{j-1}<|t|<2^{j+2}\}$ is at least $\frac{\pi\delta'}2$. Multiply by $h_c^2$, take a finite subfamily $\mathcal C'\subset\mathcal C_j$ and the family $\mathcal G$ of Lemma 8.1 for it:
$$\sum_{\mathcal C'}h_c^2\le2\sum_{\mathcal G}h_c^2\le\frac4{\pi\delta'}\int_{B_j}g(t)\sum_{c\in\mathcal G}\frac{h_c^2}{(t-x_c)^2+h_c^2}dt\le\frac{160}{\delta'}\int_{B_j}g\,dt .$$
Since $\operatorname{dist}(0,c)\ge\frac12 2^j$ for $c\in\mathcal C_j$, we get $\sum_{\mathcal C_j}\frac{h_c^2}{1+\operatorname{dist}(0,c)^2}\le\frac C{\delta'}\int_{B_j}g\,dP$, and the sum over $j\ge j_0$ is finite because every $t$ is in at most three of the sets $B_j$. $\square$

**Jensen's formula.** Let $f\in L^2$, $f\ne0$, have spectrum in an interval of length $\sigma$. It is bounded; let $\sup_{\mathbb R}|f|=1$. Multiplying by a character we may assume that the spectrum is in $[-\frac\sigma2,\frac\sigma2]$; then $|f(x+iy)|\le e^{\pi\sigma|y|}$. Put $u=-\log|f|\ge0$ on $\mathbb R$; $u\in L^1(P)$ by (T3).
Let $n(x,r)$ be the number of zeros of $f$ in the disc $\{|z-x|<r\}$. Since $\frac1{2\pi}\int_0^{2\pi}\pi\sigma R|\sin\phi|d\phi=2\sigma R$, Jensen's formula gives
$$\int_0^Rn(x,r)\frac{dr}r\le2\sigma R+u(x)\qquad(x\in\mathbb R,\ R>0,\ f(x)\ne0). \tag{8.1}$$

*Proof of Theorem B.* Let $J$ be a bounded interval, $R>0$, $J^+=J+(-R,R)$. For $\lambda\in J$ we have $\int_{J^+}\int_0^R\mathbf 1_{|x-\lambda|<r}\frac{dr}rdx=\int_0^R2r\frac{dr}r=2R$. Integrating (8.1) over $x\in J^+$ we get
$$2R\,\nu_\Lambda(J)\le2\sigma R(|J|+2R)+\int_{J^+}u\,dx. \tag{8.2}$$
Suppose $\sigma<d<D^*(\Lambda)$, and let $\{J_i\}$ be a long family of disjoint intervals with $\nu_\Lambda(J_i)\ge d|J_i|$. With $R=\gamma|J_i|$, $\gamma=\min(1,\frac{d-\sigma}{4\sigma})$, (8.2) gives $\int_{3J_i}u\ge2\gamma|J_i|^2(d-\sigma-2\sigma\gamma)\ge\gamma(d-\sigma)|J_i|^2$. By Lemma 8.2 the family is short, a contradiction. $\square$

So for Lipschitz $\Omega\geq 0$ the majorant $e^{-\Omega}\mathbf 1_{\mathbb R\setminus\Lambda}$ is admissible for the spectral interval $[0,\sigma]$ if $\Omega\in L^1(P)$ and $\sigma>D^*(\Lambda)$, and it is not if $\Omega\notin L^1(P)$ (by (T3)) or $\sigma<D^*(\Lambda)$.

### 8.3 The multiplier theorem with prescribed zeros (Theorem H)
Let $\Omega=\log^+|F|$ on $\mathbb R$, a continuous function in $L^1(P)$. There is $A_0\geq 1$ with $\log^+|F(x+iy)|\le v(x+iy):=P_{|y|}*\Omega(x)+A_0|y|$ (textbook fact for functions of exponential type with finite logarithmic integral). With $v=\Omega$ on $\mathbb R$, the function $v$ is continuous in $\mathbb C$, harmonic off $\mathbb R$, and has the sub-mean value property at the points of
$\mathbb R$, because $\log^+|F|$ is subharmonic, $\le v$, and equal to $v$ on $\mathbb R$. So $v$ is subharmonic, i.e. $A_0\,dx-|D|\Omega\ge0$, and, as in (2.2), $\partial_y(P_y*\Omega)=-P_y*(|D|\Omega)\ge-A_0$. Hence
$$P_h*\Omega(x)\ge\Omega(x)-A_0h\qquad(x\in\mathbb R,\ h>0). \tag{8.3}$$
If $\Omega(x)>0$, let $J(x)\ni x$ be the dyadic interval with $\frac{\Omega(x)}{4A_0}<|J(x)|\le\frac{\Omega(x)}{2A_0}$, $h=|J(x)|$. By (8.3) $P_h*\Omega(x)\ge\frac12\Omega(x)\ge A_0h$, and at the centre $c$ of $J(x)$ we have $P_h*\Omega(c)\ge\frac12P_h*\Omega(x)\ge\frac{A_0}2h$. By the part "Large $c$" of the proof of Lemma 8.2 (which does not use disjointness for the bound of the lengths) no point
lies in arbitrarily long intervals of this kind; so each $J(x)$ is contained in a maximal one. The maximal ones $\{J_i\}$ are pairwise disjoint, and form a short family by Lemma 8.2. If $J(x)\subset J_i$, then $\Omega(x)<4A_0|J(x)|\le4A_0|J_i|$; so $\Omega\le4A_0|J_i|$ on $J_i$ and $\Omega=0$ off $\bigcup J_i$. By Remark 7.3 the proof of Theorem A works for this $\Omega$. $\square$

(For $\Lambda=\emptyset$ the argument contains a short proof of Koosis's theorem that $\log^+|F|$ has a Lipschitz majorant in $L^1(P)$. The only property of $\Omega$ that was used is $|D|\Omega\le A_0$, $\Omega\in L^1(P)$.)

---

## 9. The hard half of BM2 implies BM1 (Theorem C)

Let $\Omega\ge0$ be Lipschitz, $\Omega\in L^1(P)$, $\sigma>0$. Put $N=18$, $\sigma_1=\sigma/N$, $d=3\sigma_1$, $H_0=24/\sigma_1$. Let $\{J_n\}$ be the family of Lemma 7.1 with $\delta=\sigma_1/N$, and $\mathcal N=\{n:|J_n|\ge H_0\}$. Divide each $J_n$, $n\in\mathcal N$, into $N$ equal intervals $J_n^{(1)},\dots,J_n^{(N)}$ and put
$$\Lambda^i=d^{-1}\mathbb Z\cap\bigcup_{n\in\mathcal N}3J_n^{(i)}\qquad(i=1,\dots,N),$$
a set of simple points. The density $3\sigma_1$ of $\Lambda^i$ inside $3J_n^{(i)}$ is *larger* than the density $\sigma_1$ that the spectrum will allow; this is possible because the family is short.

*Claim: $D^*(\Lambda^i)<\sigma_1$.* Let $\{K_j\}$ be a long family of disjoint intervals with $\#(\Lambda^i\cap K_j)\ge d_0|K_j|$, $d_0>0$. Let $\mathcal N_j=\{n\in\mathcal N:3J_n^{(i)}\cap K_j\ne\emptyset\}$. Consider first those $j$ for which some $n=n(j)\in\mathcal N_j$ has $|J_n|>|K_j|/N$. For fixed $n$ the corresponding $K_j$ are disjoint, shorter than $N|J_n|$, and lie at distance
at most $(N+2)|J_n|$ from $c_{J_n}$; so $\sum_{j:n(j)=n}|K_j|^2\le2N(N+2)|J_n|^2$. If $|J_n|\le\frac{|c_{J_n}|}{2(N+2)}$, these $K_j$ have distance $\ge\frac12|c_{J_n}|$ from $0$. All but finitely many $n\in\mathcal N$ are of this kind, because $\{J_n\}$ is short and $|J_n|\ge H_0$. Summing over $n$ we see that these $K_j$ form a short family. So there is $j$ such that $|J_n|\le|K_j|/N$ for all
$n\in\mathcal N_j$. For this $j$, every $J_n$, $n\in\mathcal N_j$, lies in $K_j+[-\frac2N|K_j|,\frac2N|K_j|]$, so $\sum_{\mathcal N_j}|J_n|\le(1+\frac4N)|K_j|$ and
$$d_0|K_j|\le\sum_{n\in\mathcal N_j}\Big(\frac{3d}N|J_n|+1\Big)\le\Big(\frac{9\sigma_1}{18}+\frac1{H_0}\Big)\Big(1+\frac4N\Big)|K_j|\le\tfrac7{10}\sigma_1|K_j| .$$

By the hypothesis of Theorem C there are $f_i\in L^2$, $f_i\ne0$, with spectrum in $[0,\sigma_1]$ and $f_i|_{\Lambda^i}=0$; let $\sup|f_i|=1$. Let $n\in\mathcal N$, $x\in J_n^{(i)}$, $f_i(x)\neq0$, $R=|J_n|/N$. Then $(x-R,x+R)\subset3J_n^{(i)}$, so $f_i$ has at least $2dr-1$ zeros in $(x-r,x+r)$ for $r\le R$, and (8.1) gives
$$2dR-2-\log(dR)=\int_{1/d}^R\Big(2d-\frac1r\Big)dr\le2\sigma_1R-\log|f_i(x)| .$$
Here $dR\ge3\sigma_1H_0/18=4$, so the left side is at least $dR=3\sigma_1R$. Hence $\log|f_i(x)|\le-\sigma_1R=-\frac{\sigma_1}N|J_n|\le-\Omega(x)$. The product $f=f_1\cdots f_N$ is in $L^2$, is not $0$, has spectrum in $[0,N\sigma_1]=[0,\sigma]$, satisfies $|f|\le1$ everywhere and $|f|\le e^{-\Omega}$ on $\bigcup_{n\in\mathcal N}J_n$; off this set
$\Omega\le\frac{\sigma_1}NH_0$. So $e^{-\sigma_1H_0/N}|f|\le e^{-\Omega}$ on $\mathbb R$. $\square$

**Remark 9.1.** Theorem C shows in which sense a proof of BM2 can and cannot "avoid" BM1. The two statements are equivalent modulo Jensen's formula and coverings: BM1 $\Rightarrow$ BM2 is classical, BM2 $\Rightarrow$ BM1 is Theorem C. So no proof of the hard half of BM2 can be weaker than BM1 as a *statement*. What §7 does is to prove BM2 *directly*
(with $\Omega=0$ the term $dt$ in (7.2) is absent: every zero $\lambda$ is compensated by removing the mass $\frac1\pi\frac1{L(\lambda)}b(\frac{\cdot-\lambda}{L(\lambda)})dx$ around it, and there is no multiplier at all), and BM1 is then a corollary, by Theorem C or by the same formula. This reverses the classical order.

---

## 10. All admissible majorants are products of the two kinds (Theorem D)

*Proof of (ii)$\Rightarrow$(i).* Let $\sigma''>\sigma$, $\sigma<\sigma'<\sigma''$, and let $\Lambda,\ell,c$ be as in (ii) for $\sigma'$. Take $u$ from (7.2) for $\Lambda$ and $\Omega=\ell$, with spectral parameters $\sigma'<\rho<\sigma_1<\sigma''$ in place of $D^*(\Lambda)<\rho<\sigma'<\sigma$.
Since $\ell\ge1$, the intervals $J_i$ of Lemma 7.1 (with $\delta=1$) cover $\mathbb R$, $\ell\le|J_i|$ on $J_i$, and $|J_i|\leq \varepsilon L$ on $J_i\notin\mathcal F$; so $L\ge16\ell$ outside a bounded set. As $\{J_i\}$ is short, $\ell(x)=o(|x|)$. Let $X$ be a compact interval outside of which $L\ge16\ell$ and $|x-\lambda|\ge\ell(x)$ for all
$\lambda\in\Lambda_0$. Proposition 6.1 (a′) with $\eta=\pi\sigma_1$ gives $f\ne0$ with spectrum in $[0,\sigma'']$, $f|_\Lambda=0$ and
$$|f(x)|\le C(1+|x|)^{-M}e^{-P_1*u(x)}\prod_{|x-\lambda|<1}|x-\lambda|\quad\text{a.e.}$$
*Outside $X$.* By (2.6), $k(\frac{y-\lambda}{L(\lambda)})\ge\log\frac{L(\lambda)}{|y-\lambda|}$ for all $y\ne\lambda$, and $P_1*\log|\cdot-\lambda|(x)=\frac12\log(1+(x-\lambda)^2)$. So
$$P_1*\Big[k\Big(\frac{\cdot-\lambda}{L(\lambda)}\Big)\Big](x)\ge\log\frac{L(\lambda)}{\sqrt{1+(x-\lambda)^2}} .$$
If $|x-\lambda|<\ell(x)$, then $\lambda\notin\Lambda_0$ and $L(\lambda)\ge L(x)-\ell(x)\ge15\ell(x)$. Since $\sqrt{1+(x-\lambda)^2}\le\sqrt2\max(1,|x-\lambda|)$, we get, in both cases $|x-\lambda|<1$ and $|x-\lambda|\ge1$,
$$\log\frac{L(\lambda)}{\sqrt{1+(x-\lambda)^2}}+\mathbf 1_{|x-\lambda|<1}\log\frac1{|x-\lambda|}\ \ge\ \log\frac{\ell(x)}{|x-\lambda|} .$$
By (7.4) (applied to the term $dt$ of $u$) $P_1*u$ contains also the term $\ge\frac12P_1*L(x)\ge\frac14(L(x)-1)\ge4\ell(x)-1$. All other terms are $\ge0$. Therefore, for a.e. $x\notin X$,
$|f(x)|\le Ce^{-\ell(x)}\prod_{\lambda\in\Lambda}\min\big(1,\frac{|x-\lambda|}{\ell(x)}\big)$. The right side is continuous (a locally finite product of continuous factors), so this holds for all $x\notin X$, and there $|f|\le C'\omega$.
*On $X$.* Let $\ell_X=\max_X\ell$ and let $\Lambda_X$ be the finite multiset of the $\lambda\in\Lambda$ with $\operatorname{dist}(\lambda,X)\le\ell_X$. On $X$, $\omega(x)\ge ce^{-\ell_X}\prod_{\lambda\in\Lambda_X}\min(1,\frac{|x-\lambda|}{\ell_X})$, and $|f(x)|\le C\prod_{\lambda\in\Lambda_X}|x-\lambda|$ because $f$ is entire and vanishes on $\Lambda$.
Since $|x-\lambda|\le C_X\min(1,\frac{|x-\lambda|}{\ell_X})$ on $X$, $|f|\le C''\omega$ on $X$. Divide $f$ by a constant. $\square$

*Proof of (i)$\Rightarrow$(ii).* Let $\sigma'>\sigma$ and let $f$ be given by (i): $f\ne0$, spectrum in $[0,\sigma']$, $|f|\le\omega\le1$. Put $u=-\log|f|\ge0$ on $\mathbb R$, $F(z)=e^{-i\pi\sigma'z}f(z)$, so $|F(x+iy)|\le e^{\pi\sigma'|y|}$, and let $z_j=a_j+ib_j$ be the zeros of $f$. We have (8.1) with $\sigma'$.

*Step 1. If $x,x'\in\mathbb R$, $|x-x'|\le r$, then*
$$\log|f(x)|\ \ge\ -9\pi\sigma'r-3u(x')-\sum_{|z_j-x|<2r}\log\frac{2r}{|x-z_j|} . \tag{10.1}$$
Let $\Phi(z)=\pi\sigma'|\operatorname{Im}z|-\log|F(z)|\ge0$. Since $\log|F|$ is subharmonic, $\int_{B(x',3r)}\Phi\,dA\le9\pi r^2(3\pi\sigma'r+u(x'))$. As $\Phi\ge0$ and $B(x,2r)\subset B(x',3r)$, the same bound holds for the integral over $\{r<|z-x|<2r\}$, so for some $\varrho\in(r,2r)$ the mean value of $\Phi$ over the circle $|z-x|=\varrho$ is at most
$3(3\pi\sigma'r+u(x'))$ (divide by $2\pi\int_r^{2r}\varrho\,d\varrho=3\pi r^2$). Jensen's formula $\log|F(x)|=\frac1{2\pi}\int_0^{2\pi}\log|F(x+\varrho e^{i\phi})|d\phi-\sum_{|z_j-x|<\varrho}\log\frac\varrho{|x-z_j|}$ gives (10.1).

*Step 2. The scale.* Call a dyadic interval $J$ heavy if $\int_Ju\,dx\ge|J|^2$. As in the proof of Lemma 7.1 (with $\gamma=1$), every heavy interval is contained in a maximal one. Let $\{J_i\}$ be the maximal heavy intervals. They are pairwise disjoint, by Lemma 8.2 they form a short family, and $\int_{J_i}u<4|J_i|^2$ since the parent of $J_i$ is not heavy. Put
$$\ell_0(x)=1+\sup_i\big(2|J_i|-\tfrac14|x-c_{J_i}|\big)^+ .$$
$\ell_0$ is Lipschitz with constant $\frac14$, $\ell_0\ge1$, and $\ell_0\ge|J_i|$ on $J_i$. It is in $L^1(P)$: $\int(2h-\frac14|x-c|)^+dx=16h^2$, the support is $|x-c|\le8h$, so the $i$ with $|J_i|\le\frac1{16}|c_{J_i}|$ contribute at most $\frac{64}\pi\sum|J_i|^2/c_{J_i}^2<\infty$; there are finitely many other $i$ with $|J_i|\ge1$; and the remaining ones have
$|J_i|<1$, $|c_{J_i}|<16$, so $\sum16|J_i|^2<\infty$.
*For every $x$ there is $x'$ with $|x-x'|\le\ell_0(x)$ and $u(x')\le4\ell_0(x)$:* if $x\in J_i$, take $x'\in J_i$ with $u(x')\le\frac1{|J_i|}\int_{J_i}u<4|J_i|$; if $x\notin\bigcup J_i$, the dyadic interval of length $1$ containing $x$ is not heavy, and contains $x'$ with $u(x')<1$. So (10.1) with $r=\ell_0(x)$ gives, for all $x\in\mathbb R$,
$$\log|f(x)|\ge-(9\pi\sigma'+12)\ell_0(x)-\sum_{|z_j-x|<2\ell_0(x)}\log\frac{2\ell_0(x)}{|x-z_j|} . \tag{10.2}$$

*Step 3. The zeros.* Let $\Lambda$ be the multiset of the $a_j$ with $|b_j|\le4\ell_0(a_j)$; it is locally finite. If $|z_j-x|<2\ell_0(x)$, then $|a_j-x|<2\ell_0(x)$, $\ell_0(a_j)\ge\frac12\ell_0(x)$, $|b_j|<2\ell_0(x)\le4\ell_0(a_j)$; so $a_j\in\Lambda$, and $|x-z_j|\ge|x-a_j|$. With $\ell=(9\pi\sigma'+12)\ell_0\ge2\ell_0$ we obtain from (10.2)
$$\omega(x)\ge|f(x)|\ge e^{-\ell(x)}\prod_{\lambda\in\Lambda,|x-\lambda|<\ell(x)}\frac{|x-\lambda|}{\ell(x)}\qquad(x\in\mathbb R). \tag{10.3}$$

*Step 4. $D^*(\Lambda)\le\sigma'$.* Suppose $\sigma'<d<D^*(\Lambda)$ and let $\{K_i\}$ be a long family of disjoint intervals with $\nu_\Lambda(K_i)\ge d|K_i|$. Let $\beta,\gamma\in(0,\frac14)$ be such that $2\beta d+2\gamma\sigma'\le\frac{d-\sigma'}2$, and $\gamma_1=\frac{\beta^2\gamma}4$. Let $K$ be one of the $K_i$.
If $\ell_0(x_0)>\gamma_1|K|$ for some $x_0\in K$, then $\ell_0\ge\frac34\gamma_1|K|$ for $|x-x_0|\le\gamma_1|K|$, and $\int_{3K}\ell_0\ge\gamma_1^2|K|^2$.
Otherwise let $R=\gamma|K|$, $K^+=K+(-R,R)$. For $a_j\in\Lambda\cap K$ we have $|b_j|\le4\gamma_1|K|=\beta^2R$, and
$$\int_{K^+}\int_0^R\mathbf 1_{|x-z_j|<r}\frac{dr}rdx=\int_{|b_j|}^R2\sqrt{r^2-b_j^2}\,\frac{dr}r\ge2\int_{|b_j|}^R\Big(1-\frac{|b_j|}r\Big)dr\ge2R(1-2\beta),$$
because $1-\tau-\tau\log\frac1\tau\ge1-2\sqrt\tau$ for $0<\tau\le1$. Integrating (8.1) over $K^+$ we get $2R(1-2\beta)d|K|\le2\sigma'R(|K|+2R)+\int_{K^+}u$, so $\int_{3K}u\ge2\gamma|K|^2[(1-2\beta)d-\sigma'(1+2\gamma)]\ge\gamma(d-\sigma')|K|^2$.
In both cases $\int_{3K}(u+\ell_0)\ge\delta''|K|^2$ with $\delta''>0$ independent of $K$, and $u+\ell_0\in L^1(P)$. By Lemma 8.2 the family $\{K_i\}$ is short, a contradiction. $\square$

**Remark 10.1.** In (ii) the two factors are a majorant of the first class, $e^{-\ell}$ with $\ell$ Lipschitz in $L^1(P)$, and a majorant of the second class, softened at the scale $\ell$. So the two classes of the question are not two examples among many: with an arbitrarily small loss in the length of the spectrum, their products are cofinal among all admissible majorants, and the formula (7.2)
produces all of them.

---

## 11. Majorants on the lattice (Theorem E)

Two remarks on $D^*$. (R1) $D^*(m_1+m_2)\le D^*(m_1)+D^*(m_2)$: if $(m_1+m_2)(I)\ge d|I|$ on a long family and $d=d_1+d_2$, then $m_1(I)\ge d_1|I|$ or $m_2(I)\ge d_2|I|$ on a long subfamily. (R2) Finite sets do not change $D^*$ (only finitely many members of a disjoint family meet a finite set).
(R3) If $L\in L^1(P)$ is Lipschitz with constant $\le1$, $L\geq0$, and $0<\gamma\le1$, then the members $K$ of a disjoint family with $\sup_KL>\gamma|K|$ form a short family: $L\ge\frac{\gamma|K|}2$ on an interval of length $\frac{\gamma|K|}{2}$ contained in $3K$; use Lemma 8.2.

*Proof of (ii)$\Rightarrow$(i).* Let $\sigma<\sigma'<\sigma''$ and let $Z$ be as in (ii) for $\sigma'$. Let $g=\sum_{n\in\mathbb Z\setminus Z}\log\frac1{\omega(n)}\mathbf 1_{[n,n+1)}\in L^1(P)$ and $0<\kappa<1$. Call a dyadic interval $J$ with $|J|\ge1$ heavy if $\int_Jg\ge\kappa|J|^2$. As before every heavy interval is in a maximal one, and the maximal ones $\{J_i\}$ are
short by Lemma 8.2. Let $L,\mathcal F$ be given by Lemma 3.1 for $\{J_i\}$, $\varepsilon=\frac1{16}$, and
$$S=\{n\in\mathbb Z\setminus Z:\log\tfrac1{\omega(n)}>L(n)\}.$$
*Claim: $D^*(S)\le6\kappa$.* Let $S_0$ be the finite set $S\cap\bigcup_{J_i\in\mathcal F}J_i$. For $n\in S\setminus S_0$ let $Q_n\ni n$ be the dyadic interval with $\frac12L(n)<|Q_n|\le L(n)$ ($\geq 8$). It is not heavy: otherwise $Q_n\subset J_i$ with $J_i\notin\mathcal F$, and $|Q_n|\le|J_i|\le\frac1{16}L(n)$. Let $K$ be an interval with $\sup_KL\le\kappa|K|$. The maximal
intervals $Q$ among the $Q_n$, $n\in(S\setminus S_0)\cap K$, are disjoint, cover $(S\setminus S_0)\cap K$, and lie in $K+[-\kappa|K|,\kappa|K|]$; if $Q=Q_{n_0}$, then $L\ge\frac{15}{16}L(n_0)\ge\frac{15}{16}|Q|$ on $Q$, so
$\#(S\cap Q)\cdot\frac{15}{16}|Q|\le\sum_{n\in S\cap Q}\log\frac1{\omega(n)}\le\int_Qg<\kappa|Q|^2$. Hence $\#(S\cap K)\le\#(S_0\cap K)+2\kappa(1+2\kappa)|K|\le\#(S_0\cap K)+6\kappa|K|$. If $\#(S\cap K_i)\ge d|K_i|$ on a long family, then by (R3) and (R2) this can be used for infinitely many $K_i$ with $S_0\cap K_i=\emptyset$, so $d\le6\kappa$.

By (R1) $D^*(Z\cup S)\le\sigma'+6\kappa<\sigma''$ if $\kappa$ is small. Theorem A with $\Lambda=Z\cup S$ and $\Omega=L$ gives $f\ne0$ with spectrum in $[0,\sigma'']$, $f=0$ on $Z\cup S$, and $|f(n)|\le e^{-L(n)}\le\omega(n)$ for $n\in\mathbb Z\setminus(Z\cup S)$. $\square$

*Proof of (i)$\Rightarrow$(ii).* Let $\sigma'>\sigma$. If $\sigma'\ge1$ take $Z=\mathbb Z$. Let $\sigma'<1$, $\sigma<\sigma_1<\sigma'$, and let $f\ne0$ have spectrum in $[0,\sigma_1]$ and $|f(n)|\le\omega(n)$ on $\mathbb Z$; we may assume $|f|\le1$ on $\mathbb R$. The proof of (i)$\Rightarrow$(ii) in §10 (for the majorant $|f|$ itself) gives $\ell_0$, $\ell=(9\pi\sigma_1+12)\ell_0$ and
$\Lambda$ with $D^*(\Lambda)\le\sigma_1$ and (10.3) for $|f|$. Let $B\ge8$, $\varepsilon=\frac1{16(B+2)}$, and let $L$ be given by Lemma 3.1 for the family of Lemma 7.1 ($\Omega=\ell$, $\delta=1$). There is $T$ with $L\ge\ell$ for $|x|\ge T$, and since the right side of (10.3) decreases when $\ell(x)$ increases,
$$\log|f(x)|\ge-L(x)-\sum_{\lambda\in\Lambda,|x-\lambda|<L(x)}\log\frac{L(x)}{|x-\lambda|}\qquad(|x|\ge T). \tag{11.1}$$
*Counting.* For $|x|\ge T$, $r\ge L(x)$: $\nu_\Lambda([x-r,x+r])\le C_3r$, where $C_3$ depends only on $\sigma_1$. Indeed $r\ge\ell(x)\ge12\ell_0(x)$, so for $\lambda=a_j\in[x-r,x+r]$ we have $\ell_0(a_j)\le\frac r{12}+\frac r4=\frac r3$, $|b_j|\le\frac43r$, $|x-z_j|<3r$. With $x'$, $|x-x'|\le\ell_0(x)$, $u(x')\le4\ell_0(x)\le r$, (8.1) gives
$n(x',4r)\log2\le\int_{4r}^{8r}n(x',s)\frac{ds}s\le16\sigma_1r+r$.

Let $A_1$ be a large number that depends on $B$ and $\sigma_1$, and
$$Z=\{n\in\mathbb Z:|n|\ge T',\ |f(n)|<e^{-A_1L(n)}\}\cup\{n\in\mathbb Z:|n|<T'\},$$
where $T'$ is large. For $n\notin Z$, $\omega(n)\ge|f(n)|\ge e^{-A_1L(n)}>0$, and $\sum_{n\notin Z}\frac{\log(1/\omega(n))}{1+n^2}\le A_1\sum_n\frac{L(n)}{1+n^2}<\infty$. *Claim: $D^*(Z)\le\sigma_1+C_4/B$ with $C_4=C_4(\sigma_1)$.* For large $B$ this is $\le\sigma'$, and the proof is complete.

*Proof of the claim.* Let $\{K_i\}$ be a long disjoint family with $\#(Z\cap K_i)\ge d|K_i|$. By (R3) we may discard those with $\sup_KL>|K|/B^2$, and finitely many others, so that the remaining ones lie outside $[-2T',2T']$. Let $K$ be one of the remaining intervals. Cover $K$ by consecutive disjoint intervals $Q$, starting at the end of $K$ that is nearer to $0$ and moving away from $0$, with
$|Q|=BL_Q$, where $L_Q$ is the value of $L$ at the starting point of $Q$; only the last one may leave $K$, and $|Q|\le|K|/B$ for all $Q$. Let $Q^+$ be the interval of length $(B+4)L_Q$ concentric with $Q$; since $L(x)\le\frac1\varepsilon+\varepsilon|x|$, all $Q^+$ lie in $\{|x|\ge T'\}$ if $T'$ is large, and we take $T'\geq T$. Since $\varepsilon(B+2)\leq\frac1{16}$, $\frac{15}{16}L_Q\le L\le\frac{17}{16}L_Q$ on $Q^+$. Let $N_Q=\nu_\Lambda(Q^+)$; by the counting estimate $N_Q\le C_3|Q^+|$.

*We show $\#(Z\cap Q)\le N_Q$.* Let $P(z)=\prod_{\lambda\in\Lambda\cap Q^+}(z-\lambda)$, of degree $N_Q$. For $n\in Z\cap Q$, by (11.1), $A_1L(n)<-\log|f(n)|\le L(n)+\sum_{|n-\lambda|<L(n)}\log\frac{L(n)}{|n-\lambda|}\le L(n)+\sum_{\lambda\in\Lambda\cap Q^+}\log\frac{|Q^+|}{|n-\lambda|}$,
hence $|P(n)|\le|Q^+|^{N_Q}e^{-(A_1-1)L_Q/2}$. Suppose $Z\cap Q$ contained $n_0<\dots<n_{N_Q}$. Comparing leading coefficients in Lagrange's formula, $1=\sum_iP(n_i)\prod_{j\ne i}(n_i-n_j)^{-1}$, and $\prod_{j\ne i}|n_i-n_j|\ge i!\,(N_Q-i)!$, so
$\max_i|P(n_i)|\ge\frac{N_Q!}{2^{N_Q}}\ge\big(\frac{N_Q}{2e}\big)^{N_Q}$. Thus $\frac{A_1-1}2L_Q\le N_Q\log\frac{2e|Q^+|}{N_Q}\le C_5|Q^+|=C_5(B+4)L_Q$, where $C_5=\sup_{0<y\le C_3}y\log\frac{2e}y$ (for $N_Q=0$ the inequality $1=|P(n_0)|\leq e^{-(A_1-1)L_Q/2}$ is absurd as well). This is false if $A_1>1+2C_5(B+4)$.

*Summation.* $Q^+\setminus Q$ consists of two intervals of length $2L_Q$, so $\nu_\Lambda(Q^+\setminus Q)\le C L_Q=\frac CB|Q|$, and the part of the last $Q$ outside $K$ carries at most $C|K|/B$. Therefore $\#(Z\cap K)\le\sum_Q N_Q\le\nu_\Lambda(K)+\frac{C_4}B|K|$. So $\nu_\Lambda(K_i)\ge(d-\frac{C_4}B)|K_i|$ on a long family, and
$d\le\sigma_1+\frac{C_4}B$ because $D^*(\Lambda)\le\sigma_1$. $\square$

**Remark 11.1.** In terms of the number $D(\omega)$ of the sheet (the supremum of the interior densities $D_*(\Lambda')=1-D^*(\mathbb Z\setminus\Lambda')$ over $\Lambda'\subset\{\omega>0\}$ with $\sum_{\Lambda'}\frac{\log\omega(n)}{1+n^2}>-\infty$), Theorem E says: (i) $\Leftrightarrow D(\omega)\ge1-\sigma$. There this was derived from the solution of the type
problem, whose proof uses the Beurling–Malliavin theorems and the gap theorem. For positive $\omega$ with convergent logarithmic sum ($\sigma=0$) it is the discrete form of BM1, without any regularity of $\omega$: here the values that are too small for a Lipschitz majorant are simply replaced by zeros of $f$, i.e. *a problem of the first class is solved by means of the second
class*.

---

## 12. Arbitrary weights: finite energy with prescribed zeros, and the criterion by heavy cells (Theorems F, G)

The statements of this section are S4(b) and S5 of the parallel target; the proofs use only the formula of §5. For a bounded interval $I$ and a measurable $g:I\to[0,\infty)$ let
$$U_I^\mu(x)=\int_{\bar I}\log\frac{4|I|}{|x-t|}d\mu(t)\ (\ge\mu(\bar I)\log4\text{ on }I),\qquad m_I(g)=\inf\{\mu(\bar I):\ \mu\ge0\text{ on }\bar I,\ U^\mu_I\ge g\text{ a.e. on }I\}\in[0,\infty].$$
Clearly $m_I(ag)=a\,m_I(g)$ for $a>0$. *Blocks* are $[2^j,2^{j+1})$ and $[-2^{j+1},-2^j)$, $j\ge0$; *cells* are the intervals obtained from blocks by repeated halving (blocks included). The parent of a cell that is not a block is the cell of twice the length that contains it. $\Omega^\flat=\int_n^{n+1}\Omega$ on $[n,n+1)$.

> **Theorem F.** Let $D^*(\Lambda)<\sigma<\infty$, $M\ge1$, $1\le q<\infty$, $\Omega\ge0$, $\Omega\in L^1(P)$ and $E(\Omega/x)<\infty$, where $E(\kappa)=\iint_{\mathbb R^2}\big(\frac{\kappa(x)-\kappa(y)}{x-y}\big)^2dxdy$. There is $f\in L^2$, $f\ne0$, with spectrum in $[0,\sigma]$, that vanishes on $\Lambda$, and satisfies
> $\int|f|^pe^{p\Omega}dx<\infty$ for $1\le p\le q$ and $|f|\le C_\varepsilon e^{-P_\varepsilon*\Omega}$ a.e. for every $\varepsilon>0$.
>
> **Theorem G.** Let $\Omega\ge0$, $\Omega\in L^1(P)$. For $\delta>0$ let $\mathcal A_\delta$ be the family of the maximal cells among the cells $c$ with $|c|\ge1$, $m_c(\Omega^\flat)\ge\delta|c|$. Equivalent are: (1) $e^{-P_\varepsilon*\Omega}$ is fully admissible (admissible for the spectral interval $[0,\sigma]$ for every $\sigma>0$) for some $\varepsilon>0$; (2) the same for every
> $\varepsilon>0$; (3) $\mathcal A_\delta$ is short for every $\delta>0$. If there are $\alpha\ge1$, $b_0\ge0$, $l>0$ such that every $x$ lies in an interval $J_x$ of length $l$ with $\Omega(x)\le\alpha\Omega(y)+b_0$ for a.e. $y\in J_x$, then these are also equivalent to (4): $e^{-\Omega}$ is fully admissible.

### 12.1 From heavy cells to the majorant
> **Proposition 12.1.** Let $D^*(\Lambda)<\rho<\sigma'<\infty$. Let $G\ge0$ be measurable on $\mathbb R$, let $\mathcal A$ be a short family of pairwise disjoint cells, and suppose that $G\le1$ a.e. outside $(-1,1)\cup\bigcup\mathcal A$, that $m_{(-1,1)}(G)<\infty$, $m_c(G)<\infty$ for every $c\in\mathcal A$, and
> $$m_{\hat c}(G)<2\delta|c|\quad\text{for every }c\in\mathcal A\text{ that is not a block ($\hat c$ is the parent)}. \tag{12.1}$$
> If $\delta\le\delta_0(\sigma'-\rho)$, where $\delta_0>0$ is an absolute constant, then there is $u\ge0$ in $L^1(P)\cap L^2_{loc}$ with $u\ge G$ a.e. on $\mathbb R$ and $|D|u\ge\pi\nu_\Lambda-\pi\sigma'$.

*Proof.* Let $\{I_j\}$ be the family of Lemma 4.1 for $\nu_\Lambda$ and $\rho$. Apply Lemma 3.1 to $\{I_j\}\cup\mathcal A$ with $\varepsilon\le\frac1{16}$, $C_1(\rho+1)\varepsilon\le\frac\pi4(\sigma'-\rho)$. We add to the finite set $\mathcal F$ all blocks that belong to $\mathcal A$ (a short family contains finitely many blocks). For
$c\in\mathcal A\setminus\mathcal F$ there is, by (12.1), a positive measure $\mu_c$ on the closure of $\hat c$ with $\mu_c(\mathbb R)\le2\delta|c|$ and $\int\log\frac{8|c|}{|x-t|}d\mu_c(t)\ge G(x)$ for a.e. $x\in c$. Let $\mathcal A_0$ consist of $(-1,1)$ and of the finitely many $c\in\mathcal A\cap\mathcal F$; for $c\in\mathcal A_0$ let $\mu_c$ be a finite
measure on $\bar c$ with $U_c^{\mu_c}\ge G$ a.e. on $c$. With $\Lambda_0=\Lambda\cap\bigcup_{I_j\in\mathcal F}I_j$ and a large constant $L_*$ put
$$u=\int k\Big(\frac{\cdot-t}{L(t)}\Big)\Big(d\nu_{\Lambda\setminus\Lambda_0}(t)+\sum_{c\in\mathcal A\setminus\mathcal F}d\mu_c(t)+dt\Big)+\sum_{\lambda\in\Lambda_0}k\Big(\frac{\cdot-\lambda}{L_*}\Big)+\sum_{c\in\mathcal A_0}\int k\Big(\frac{\cdot-t}{L_*}\Big)d\mu_c(t).$$
*Lower bound.* Let $x\in c\in\mathcal A\setminus\mathcal F$ and $t$ in the closure of $\hat c$. Then $|x-t|\le2|c|$ and $L(t)\ge L(x)-2\varepsilon|c|\ge(\frac1\varepsilon-2\varepsilon)|c|\ge8|c|$, so by (2.6) $k(\frac{x-t}{L(t)})\ge\log\frac{8|c|}{|x-t|}\ge0$; hence $u\ge G$ a.e. on $c$. In the same way $u\ge G$ a.e. on
$c\in\mathcal A_0$ if $L_*\ge4|c|$. Elsewhere $G\le1$ a.e., and $u\ge\frac12L\ge8$ by the argument for (7.4).
*The measure.* Since $\hat c\subset3\bar c$, Proposition 5.1(A) applies to $\sum_{\mathcal A\setminus\mathcal F}\mu_c$ (family $\mathcal A$, constant $2\delta$), and Proposition 5.1(B) to $\nu_{\Lambda\setminus\Lambda_0}$ (constant $\rho$) and to $dt$ (constant $1$, empty family). Hence $u\in L^1(P)\cap L^2_{loc}$ and, dropping the positive measures $\pi\mu_c$,
$$|D|u\ge\pi\nu_\Lambda-\rho(\pi+C_1\varepsilon)+\pi-(\pi+C_1\varepsilon)-2C_1\delta-\frac{C_0}{L_*}\Big(\#\Lambda_0+\sum_{c\in\mathcal A_0}\mu_c(\mathbb R)\Big)\ge\pi\nu_\Lambda-\pi\sigma'$$
if $2C_1\delta\le\frac\pi4(\sigma'-\rho)$ and $L_*$ is large. $\square$

### 12.2 Finite energy: proof of Theorem F
For an interval $I$ let $E_I(g)=\iint_{I\times I}\big(\frac{g(x)-g(y)}{x-y}\big)^2dxdy$.

**Lemma 12.2.** *Let $I$ be a bounded interval, $g\ge0$ measurable on $I$, $E_I(g)<\infty$. Then $g\in L^2(I)$ and $m_I(g)\le C_6\big(\frac1{|I|}\int_Ig\,dx+E_I(g)^{1/2}\big)$ with an absolute constant $C_6\ge1$.*
*Proof.* All quantities are invariant under translations and dilations; let $I=[0,1]$, $g_I=\int_Ig$. For a.e. $y$, $\int_I(g(x)-g(y))^2dx\leq \int_I (\frac{g(x)-g(y)}{x-y})^2dx<\infty$, so $g\in L^2(I)$, and $\int_I(g-g_I)^2=\frac12\iint(g(x)-g(y))^2\le\frac12E_I(g)$.

*(1) Duality. If $\mathfrak m\ge0$ and $\int_Ig\nu\,dx\le\mathfrak m$ for all $\nu\in L^2(I)$ with $\nu\ge0$, $U^\nu_I\le1$ on $I$, then $m_I(g)\le\mathfrak m$.* The set $\mathcal U=\{U^\mu_I:\mu\ge0\text{ on }I,\mu(I)\le\mathfrak m\}$ is convex and weakly compact in $L^2(I)$, because $\int U^\mu_I\nu\,dx=\int U^\nu_Id\mu$ and $U_I^\nu\in C(I)$ for
$\nu\in L^2(I)$. So $\mathcal U-L^2_+(I)$ is convex and closed. If $g$ is not in this set, there is $\nu\in L^2(I)$ with $\int g\nu>\sup\{\int(U^\mu_I-\varphi)\nu:\mu(I)\le\mathfrak m,\varphi\in L^2_+\}$. Then $\nu\ge0$, $\nu\ne0$, and $\int g\nu>\mathfrak m\max_IU^\nu_I$; normalizing $\max_I U^\nu_I=1$ we get a contradiction. So $g\le U^\mu_I$ a.e. for some
$\mu$ with $\mu(I)\le\mathfrak m$.

*(2) The estimate.* Let $\nu\in L^2(I)$, $\nu\ge0$, $U^\nu_I\le1$ on $I$, $a=\int_I\nu$. Since $U_I^\nu\ge a\log4$, $a<1$. Let $\nu_0=\nu-a\mathbf 1_I$; $\int\nu_0=0$, so $\int_Ig\nu=ag_I+\int_I(g-g_I)\nu_0$. Let $G\in L^2(\mathbb R)$ be an extension of $g-g_I$ with compact support and $E_{\mathbb R}(G)\le CE_I(g)$ (see (3)). By Plancherel's theorem
$$\Big|\int G\nu_0\Big|^2\le\int|\xi||\hat G|^2d\xi\cdot\int\frac{|\hat\nu_0|^2}{|\xi|}d\xi=\frac{E_{\mathbb R}(G)}{4\pi^2}\cdot2\iint\log\frac1{|x-y|}\nu_0(x)\nu_0(y)dxdy .$$
(The first formula: $\int\frac{|e^{2\pi ih\xi}-1|^2}{h^2}dh=4\pi^2|\xi|$. The second one: integrate $\iint P_y(x-x')\nu_0\nu_0=\int e^{-2\pi y|\xi|}|\hat\nu_0|^2d\xi$ over $0<y<Y$, use $\int_0^YP_y(s)dy=\frac1{2\pi}\log(1+\frac{Y^2}{s^2})$ and $\int\nu_0=0$, and let $Y\to\infty$.) Since $\int\nu_0=0$, the last double integral equals
$\int U^\nu_I\nu-2a\int_IU^\nu_I+a^2\int_IU_I^{\mathbf 1_I}\le1+\log4+\frac32<4$. So $\int_Ig\nu\le g_I+CE_I(g)^{1/2}$, and (1) finishes the proof.

*(3) The extension.* Let $\phi:[-1,2]\to[0,1]$, $\phi(x)=|x|$ for $x\le1$, $\phi(x)=2-x$ for $x\ge1$, $\tilde g=(g-g_I)\circ\phi$, $\chi(x)=(1-2\operatorname{dist}(x,[0,1]))^+$, $G=\chi\tilde g$ on $[-1,2]$, $G=0$ elsewhere. As $|\phi(x)-\phi(y)|\le|x-y|$ and $|G(x)-G(y)|^2\le2|\tilde g(x)-\tilde g(y)|^2+8(x-y)^2\tilde g(y)^2$ on $[-1,2]^2$, the part of $E_{\mathbb R}(G)$ over $[-1,2]^2$ is at most
$18E_I(g)+72\int_I(g-g_I)^2$; the rest is at most $2\int G(x)^2\int_{|x-y|\ge1/2}\frac{dy}{(x-y)^2}dx\le24\int_I(g-g_I)^2$. $\square$

*Proof of Theorem F.* Let $D^*(\Lambda)<\rho<\sigma'<\sigma$, $\delta=\delta_0(\sigma'-\rho)$, $G=(q+1)\Omega$, $\kappa=G/x$; $E(\kappa)<\infty$. By the first lines of the proof of Lemma 12.2 $\kappa\in L^2_{loc}$, and since $G(x)-G(y)=x(\kappa(x)-\kappa(y))+(x-y)\kappa(y)$, for every bounded interval $I$
$$E_I(G)\le2\sup_Ix^2\,E_I(\kappa)+2|I|\int_I\kappa^2<\infty. \tag{12.2}$$
So $m_I(G)<\infty$ for all bounded $I$. Call a cell $c$ (of any size) heavy if $m_c(G)\ge\delta|c|$, and let $\mathcal A$ be the family of the maximal heavy cells. (12.1) holds since the parent of $c\in\mathcal A$ is not heavy.

*$G=0$ a.e. outside $(-1,1)\cup\bigcup\mathcal A$.* If a cell $c$ is not heavy, there is $\mu$ on $\bar c$ with $\mu(\bar c)<\delta|c|$, $U^\mu_c\ge G$ a.e. on $c$, so
$$\int_cG\le\int_cU_c^\mu dx\le\mu(\bar c)\,\sup_t\int_c\log\frac{4|c|}{|x-t|}dx\le4\delta|c|^2. \tag{12.3}$$
If all cells containing $x$ are not heavy, then the means of $G$ over these cells tend to $0$, and $G(x)=0$ if $x$ is a Lebesgue point.

*$\mathcal A$ is short.* Let $c\in\mathcal A$ be in a block with $2^j\le|x|\le2^{j+1}$; $|c|\le2^j$. Let $\theta=\frac1{8C_6}$, $\bar G=\frac1{|c|}\int_cG$. The $c\in\mathcal A$ with $\bar G\ge\theta\delta|c|$ form a short family by Lemma 8.2. Let $\bar G<\theta\delta|c|$. By Lemma 12.2 $\delta|c|\le C_6(\bar G+E_c(G)^{1/2})$, so $E_c(G)^{1/2}\ge\frac{\delta|c|}{2C_6}=4\theta\delta|c|$.
On the other hand $\int_c\kappa^2\le|c|(2^{-j}\bar G)^2+\frac{|c|}2E_c(\kappa)$, and (12.2) gives
$$16\theta^2\delta^2|c|^2\le E_c(G)\le8\cdot4^jE_c(\kappa)+2|c|^24^{-j}\bar G^2+|c|^2E_c(\kappa)\le9\cdot4^jE_c(\kappa)+2\theta^2\delta^2|c|^2 .$$
So $\frac{|c|^2}{4^j}\le C(\delta)E_c(\kappa)$, and $\sum_cE_c(\kappa)\le E(\kappa)<\infty$, because the squares $c\times c$ are disjoint.

Proposition 12.1 gives $u\ge(q+1)\Omega$ a.e. with $|D|u\ge\pi\nu_\Lambda-\pi\sigma'$, and Proposition 6.1 with $\eta=\pi\sigma'$ gives $f$ with spectrum in $[0,\sigma]$, $f|_\Lambda=0$, $|f|\le C_\varepsilon e^{-P_\varepsilon*u}\le C_\varepsilon e^{-P_\varepsilon*\Omega}$, and, by (b) with $\theta=\frac1{q+1}$, $\int|f|^pe^{p\Omega}\le\int|f|^pe^{p\theta u}(1+|x|)^M<\infty$ for
$1\le p\le q$, since $p\theta<1$. $\square$

### 12.3 The criterion: proof of Theorem G
*(3)$\Rightarrow$(2).* Let $\varepsilon_0,\sigma>0$. There is $A_1=A_1(\varepsilon_0)\ge1$ with $P_{\varepsilon_0}(x-t)\le A_1P_1(x-t')$ whenever $|t-t'|\le1$; so $P_{\varepsilon_0}*\Omega\le A_1P_1*\Omega^\flat$. Let $\Lambda=\emptyset$, $\rho=\frac\sigma4$, $\sigma'=\frac\sigma2$, $\delta=\min(\frac14,\frac{\delta_0\sigma}4)$, $G=A_1\Omega^\flat$. Since
$m_c(A_1\Omega^\flat)=A_1m_c(\Omega^\flat)$, $\mathcal A:=\mathcal A_{\delta/A_1}$ is the family of the maximal cells with $|c|\ge1$, $m_c(G)\ge\delta|c|$; it is short by (3). (12.1) holds, since the parents are cells of length $\ge1$ that are not heavy. $G$ is locally bounded, so $m_c(G)<\infty$. If $|x|\geq 1$ and $x\notin\bigcup\mathcal A$, the cell $[n,n+1)\ni x$ is not heavy and $G$ is constant on it, so
$G(x)\le4\delta\le1$ by (12.3). Propositions 12.1 and 6.1 give $f\ne0$ with spectrum in $[0,\sigma]$ and $|f|\le Ce^{-P_1*u}\le Ce^{-A_1P_1*\Omega^\flat}\le Ce^{-P_{\varepsilon_0}*\Omega}$.

*(2)$\Rightarrow$(1)* is trivial.

*(1)$\Rightarrow$(3).* Let $e^{-P_{\varepsilon_0}*\Omega}$ be fully admissible and $\delta>0$. There is $\gamma_0=\gamma_0(\varepsilon_0)\in(0,1]$ with $P_{\varepsilon_0}*\Omega\ge\gamma_0\Omega^\flat$. Let $0<\sigma<1$ (to be chosen), $f\ne0$ with spectrum in $[0,\sigma]$, $|f|\le e^{-P_{\varepsilon_0}*\Omega}$, and $u=-\log|f|\ge\gamma_0\Omega^\flat\ge0$. Then
$u\in L^1(P)\cap L^2_{loc}$. The function $v(x+iy)=\pi\sigma|y|-P_{|y|}*u(x)$, $v=-u$ on $\mathbb R$, is harmonic off $\mathbb R$, $v\ge\log|F|$ in $\mathbb C$ for $F=e^{-i\pi\sigma z}f$, with equality on $\mathbb R$. So $v$ has the sub-mean value property at the points of $\mathbb R$, and is subharmonic; hence $|D|u=\pi\mu-\pi\sigma$ with $\mu\ge0$.
Let $c$ be a cell, $h=|c|\ge1$, $\mathbf a=P_h*u(x_c)$, $x_c$ the centre. Let $x\in c$. Then $P_h*u(x)\le2\mathbf a$, and by (2.2), since $|\partial_yP_y|\le P_y/y$,
$$\pi P_h*\mu(x)=\pi\sigma-\partial_y(P_y*u)(x)\big|_{y=h}\le\pi\sigma+\frac{2\mathbf a}h .$$
By (2.3) with $\varepsilon=h$, for a.e. $x\in c$: $u(x)\le2\mathbf a+\frac12\int\log\big(1+\frac{h^2}{(x-t)^2}\big)d\mu(t)$. For $|t-x_c|>2h$ the integrand (with the factor $\frac12$) is at most $\frac{h^2}{2(x-t)^2}\le3hP_h(x-t)$. For $|t-x_c|\le2h$ it is at most $\log\frac{4h}{|x-t|}\le\log\frac{4h}{|x-t'|}$, where $t'$ is the point of $\bar c$ nearest to $t$; and
$\mu(\{|t-x_c|\le2h\})\le25hP_h*\mu(x)$. Therefore $u(x)\le C(\mathbf a+\sigma h)+U_c^{\mu'}(x)$ with a measure $\mu'$ on $\bar c$ of mass $\le C(\mathbf a+\sigma h)$; the constant is dominated by $U_c$ of a multiple of Lebesgue measure on $c$ with mass $\leq C(\mathbf a+\sigma h)$. Hence
$$\gamma_0\,m_c(\Omega^\flat)\le C_7\,(\mathbf a+\sigma|c|),\qquad\mathbf a=P_{|c|}*u(x_c). \tag{12.4}$$
Choose $\sigma=\min(\frac12,\frac{\gamma_0\delta}{2C_7})$. If $m_c(\Omega^\flat)\ge\delta|c|$, then $P_{|c|}*u(x_c)\ge\frac{\gamma_0\delta}{2C_7}|c|$. So the disjoint family $\mathcal A_\delta$ is short by Lemma 8.2.

*(4)$\Rightarrow$(1).* If $f\ne0$ has spectrum in $[0,\sigma]$ and $|f|\le e^{-\Omega}$, then $f(\cdot+i)\ne0$ is in $L^2$, has spectrum in $[0,\sigma]$, and $|f(x+i)|\le e^{P_1*\log|f|(x)}\le e^{-P_1*\Omega(x)}$.

*(3)$\Rightarrow$(4)* under the regularity condition. Averaging over $y\in J_x$, $\Omega(x)\le\frac\alpha l\int_{J_x}\Omega+b_0\le\alpha_1P_1*\Omega(x)+b_0$ with $\alpha_1=\alpha(l\inf_{|s|\le l}P_1(s))^{-1}$. (3) holds for $\alpha_1\Omega$, since $\mathcal A_\delta(\alpha_1\Omega)=\mathcal A_{\delta/\alpha_1}(\Omega)$. By (3)$\Rightarrow$(2) for
$\alpha_1\Omega$ the function $e^{-\alpha_1P_1*\Omega}\le e^{b_0}e^{-\Omega}$ is fully admissible. $\square$

---

## 13. Remarks: complex frequencies; what each term of the formula does

**Remark 13.1 (complex $\Lambda$).** Let $\Lambda\subset\mathbb C$ be a multiset with $\sum_\Lambda\frac{|\operatorname{Im}\lambda|}{1+|\lambda|^2}<\infty$ and finitely many points in every compact set, and let $m_\Lambda=\sum_{\lambda\in\mathbb R}\delta_\lambda+\sum_{\lambda\notin\mathbb R}P_{|\operatorname{Im}\lambda|}(\cdot-\operatorname{Re}\lambda)dx$ (the non-real points are swept to $\mathbb R$).
*If $\sigma>D^*(m_\Lambda)$, there is $f\ne0$ with spectrum in $[0,\sigma]$, $f=0$ on $\Lambda$, $|f|\le(1+|x|)^{-M}$ (and $|f|\le e^{-\Omega}$, as in Theorem A).* Lemma 4.1 and Proposition 5.1 hold for any measure, so (7.2) with $\nu_\Lambda$ replaced by $m_\Lambda$ (and the scale $L_*$ for the finite measure $m_\Lambda|_{\bigcup_{\mathcal F}I_j}$) gives $u$ with $|D|u\ge\pi m_\Lambda-\pi\sigma'$. Let $B_1,B_2$ be the Blaschke products with zeros
$\Lambda\cap\mathbb C_+$ and $\{\bar\lambda:\lambda\in\Lambda\cap\mathbb C_-\}$; then $\frac{d}{dx}\arg(B_1B_2)=2\pi m'$, $m'$ the density of the second sum. Take $\mu_0=\mu-m_\Lambda$ in the proof of Proposition 6.1. In place of (6.1) one gets $O=c\,e^{2\pi i\sigma_1x}\overline{B_1B_2}\,\overline O$, and $f=O\,B_1E$ satisfies
$c'e^{2\pi i\sigma x}\bar f=O\,B_2E\in H^2$. So $f$ has spectrum in $[0,\sigma]$ and vanishes on $\Lambda\cap\mathbb C_+$, and by symmetry on $\Lambda\cap\mathbb C_-$. The estimates are unchanged.

**Remark 13.2 (reading of (7.2)).** A zero at $t$ makes $|f|$ small near $t$, and has to be paid for by the spectrum. In (7.2) every zero $t$, prescribed or auxiliary, is compensated by removing the same amount of zeros in the annulus $|x-t|\asymp L(t)$ (the measure $\frac1{\pi L(t)}b(\frac{\cdot-t}{L(t)})dx$ of mass $1$); $k\ge0$ says that
the pair (zero, compensation) never increases $|f|$ on $\mathbb R$. The spectrum pays only for the density of the zeros at the scale $L(t)$. For $\Lambda$ this density is $\approx\rho$, for the auxiliary term $dt$ the balance is $0$ up to $O(\varepsilon)$, for the measures $\mu_c$ of §12 it is $O(\delta)$. So all obstacles, positive majorants and zeros, enter through one measure and one scale function.

---

## 14. Bearing on the question; what stays open

**The question.** The source asks for "an approach to the admissibility problem suitable for the two classes of majorants, either positive as in Theorem BM1, or vanishing on a discrete set as in Theorem BM2". The sheet makes this precise: a single method for both classes, in particular a proof of the hard half of BM2 that does not pass through BM1 or the multiplier theorem.
Theorem A with its proof (§§2–7) is such a method; I regard the question as answered in the affirmative.

**In which sense the multiplier theorem is or is not used.**
1. In the classical scheme one constructs a function $\kappa$ of Cartwright class that vanishes on $\Lambda$; $\log|\kappa|$ is large and positive near the intervals where $\Lambda$ is dense, and the multiplier theorem is needed to make $\kappa$ bounded. Here the positive part never appears: $u\ge0$ from the start, because each zero of $\Lambda$ is compensated at a distance $L(t)$ much larger than the
length of its interval $I_j$. For $\Omega=0$ no function of small type, no majorant of a positive function and no auxiliary zeros occur. So BM1 is not hidden in the proof as a lemma.
2. The same lemma (Lemma 3.1) does serve both theorems. It is a statement about short families of intervals only, with a proof of one page.
3. The hard half of BM2 implies BM1 by Jensen's formula (Theorem C). So "BM2 without BM1" cannot mean that BM2 is a weaker statement; it means a direct proof, as in §7.

**What is used:** the $L^2$ theory of conjugate functions, Zygmund's exponential estimate, outer functions and Smirnov's theorem, integrability of $\log|f|$, Jensen's formula (only for Theorems B, C, D, E).

**What stays open.** (1) The critical value $\sigma=D^*(\Lambda)$ (both answers are possible for the classical theorem; nothing is claimed). (2) Theorem D characterizes admissible majorants up to $\varepsilon$, but it contains an existence statement (of $\Lambda$ and $\ell$); a criterion directly in terms of an arbitrary $\omega$ that is not smoothed (cf. Theorem G for the smoothed ones) is not given.
(3) Analogues in model spaces $K_\Theta$ and in several variables were not considered.

---

## 15. Literature

*Searches were made after the proofs were written (00:05–00:10 PT, 22 December): eight web searches (second theorem without the multiplier theorem; BM2 implies BM1; new proofs 2025–2026; admissible majorants for Paley–Wiener spaces; logarithmic sums over the integers; obstacle problem and half-Laplacian; Kahane's exposition), and the literature notes of the sheet. No text of an older copy of this repository was opened.*

* **Source.** J. Mashreghi, F. Nazarov, V. Havin, St. Petersburg Math. J. 17 (2006), 699–744 (full text read again for §3.3): the hard half of BM2 is derived from a function of Cartwright class by the multiplier theorem; "Theorem BM1 interferes … only in an indirect way". Proposition 6.1 is their Theorem 1 with prescribed integer jumps of $\frac1\pi hu$; the use of a short family with cells of comparable
neighbours for $\Lambda=\emptyset$ is theirs. There $R(\Lambda)=\mathrm{BM}(\Lambda)$ refers to $L^2(-r,r)$ and $e^{2\pi i\lambda x}$, so $\mathrm{BM}(\Lambda)=\frac12D^*(\Lambda)$ in the normalization used here.
* **P. Koosis, *Construction of a certain superharmonic majorant*, Ann. Inst. Fourier 44 (1994), no. 3, 729–766, DOI 10.5802/aif.1416 (introduction and §§2–3 read).** The closest precedent for the case $\Lambda=\emptyset$. For a Lipschitz $F$ with small logarithmic integral he constructs, by iteration of a functional relation and with the Ahlfors–Carleman estimate, functions $H$ and $Y$ with
$\frac1\pi\int\frac{H(t)}{(x-t)^2+Y(x)^2}dt=\sigma$, $\frac{H}{4\sigma}\le Y\le H$, $Y\ge\frac{F}{16\sigma^2}$ ($\sigma$ a numerical constant), and uses the superharmonic function $\frac1\pi\int G_{\mathcal S}(z,t)dt$, $G_{\mathcal S}$ the Green function of the strip $|y|<Y(x)$. This is the idea of a variable scale and of the auxiliary zeros $dt$ in (7.2). New here: an explicit scale function with a one-page proof (Lemma 3.1), a compensation on the real line, and, mainly, the zeros of $\Lambda$
in the same formula. Zeros are not considered in that paper.
* **Proofs of BM2.** Beurling–Malliavin 1967, Koosis's books, Havin–Jöricke, Redheffer 1977 (the multiplier theorem is "indispensable for final determination of the completeness interval"), Krasichkov-Ternovskiĭ 1989, Khabibullin 1994 and 2024 (Izv. Math. 88, derivation of Theorem 4), Makarov–Poltoratski 2010 (BM1 "(so far) a necessary step"), Belov–Havin 2013 (survey),
Poltoratski 2026 (survey): according to the texts opened here (Makarov–Poltoratski, Belov–Havin, Redheffer, Khabibullin 2024) and to the notes of the sheet on the others, all of them pass through the multiplier theorem. No direct proof was found, except the parallel target of this project (`beurling-malliavin-common-method`), which claims one, found independently of this one.
One paper needs a separate remark: B. N. Khabibullin, G. R. Talipova, F. B. Khabibullin, St. Petersburg Math. J. 26 (2015), 319–340, DOI 10.1090/s1061-0022-2015-01340-x, Theorem 1, gives a dual criterion for the uniqueness sequences of the Bernstein spaces (a supremum over test functions; this is Idea 3 of `SKETCH.md` for $\Omega=0$), and says in one sentence of §6 that BM2 follows from it and that
"the new proof of it is neither shorter, nor simpler than an earlier proof presented in [28]" (= Khabibullin 1994, which ends with the multiplier theorem). No derivation is given there, so it cannot be decided from the paper whether it would avoid the multiplier theorem.
* **Rising sun.** The family $\{I_j\}$ of Lemma 4.1 is the family $BM(\gamma)$ of Makarov–Poltoratski and goes back to Kahane's exposition (1961/62) and to Beurling–Malliavin.
* **Theorem C.** That the two *versions of BM1* (Lipschitz weights; weights $|F|$ with $F$ of Cartwright class) are equivalent is due to Koosis. The implication BM2 $\Rightarrow$ BM1 was not found.
* **Theorem D.** Baranov–Havin, Funct. Anal. Appl. 40 (2006), 249–263, parametrize the admissible majorants of $K_\Theta$ by $\arg\Theta+2h\Omega=2h\log m+2\pi\kappa+\gamma$ with an arbitrary integer valued $\kappa$. A description by products of the two Beurling–Malliavin classes was not found.
* **Theorem E.** The criterion was derived on the sheet from A. Poltoratski, Ann. of Math. 178 (2013), 983–1016, Theorem 4. For positive $\omega$ with convergent sum it goes back to Koosis's work on logarithmic sums over the integers. The direct proof seems to be new.
* **Regularity of $\Omega$.** Theorem A needs only a Lipschitz majorant of $\Omega$ in $L^1(P)$; Vasilyev, Anal. PDE 17 (2024), 3355–3369, has weaker sufficient conditions for $\Lambda=\emptyset$. The condition in Theorem G(4) is that of Koosis, Ann. Sci. École Norm. Sup. (4) 16 (1983), 375–407.

Verdicts: Theorem A as a statement: KNOWN (follows from BM1 and BM2 by multiplying two functions); its proof, in particular the direct proof of the hard half of BM2: NEW AS FAR AS WE CAN TELL (jointly with the parallel target). Theorem B: KNOWN. Theorem C, Theorem D: NEW AS FAR AS WE CAN TELL. Theorem E: statement known, direct proof new as far as we can tell. Theorems F, G: see the parallel target;
F for $\Lambda=\emptyset$ is the energy theorem of Beurling and Malliavin.

---

## 16. Steps to attack hardest

1. **Lemma 3.1.** (3.3) for all three cases, with the factor $\theta_j$; the integral over $N_2$; integrability of the tails near $0$ (3.2); the order of the choices $B$, $A'$, $\vartheta$. This is where a short proof of BM1 could hide an error: the classical difficulty is the unboundedness of $\sum_j\frac{|I_j|^2}{(x-c_j)^2+|I_j|^2}$ for a short family.
2. **Sign and size of the bracket.** (2.5), (2.8), Proposition 5.1(B): the compensation has total mass exactly $\pi$ and the constant in front of $\rho$ is $\pi(1+O(\varepsilon))$, not $C$. Only this gives the sharp threshold $D^*(\Lambda)$.
3. **Lemma 4.1** with atoms: equality $m(I_j)=\rho|I_j|$ for half-open intervals and $m\le\rho\,dx$ off them; unbounded components.
4. **Proposition 6.1.** The estimate from below of $W=\pi hs$ when the measure $\mu_0$ has no bounded density: (6.2) uses that $u$ itself gains $\int_0^\varepsilon\mu_0(x,\tau)\frac{d\tau}\tau$ (2.4), which pays for $\int_0^\varepsilon\min(1,\mu_0(x,\tau))\frac{d\tau}\tau$. The identity (2.3) for measures $\mu$ that are only locally finite.
5. **Finite exceptional sets.** $\mathcal F$, $\Lambda_0$ and the constant $L_*$ in (7.2); in §12 also the exceptional cells.
6. **Lemma 8.1** (selection) and the passage from Poisson averages to shortness in Lemma 8.2.
7. **Theorem D, Step 4,** and the restriction to zeros with $|b_j|\le4\ell_0(a_j)$: without it the projections of the zeros to $\mathbb R$ can have a larger density.
8. **Lemma 12.2:** duality in $L^2(I)$, the pairing estimate, and the absorption argument for the largest cells in the proof of Theorem F.

---

## 17. Proposed sheet text (LaTeX)

```latex
\section{Our progress}
\textbf{A single construction for both classes.} Normalization: $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$; $D^*(\Lambda)$ is the exterior
Beurling--Malliavin density with $D^*(\Z)=1$ (so $\mathrm{BM}(\Lambda)=\frac12D^*(\Lambda)$ in \cite{MNH}); $dP=\frac{dx}{\pi(1+x^2)}$.

\begin{theorem*}
Let $\Lambda\subset\R$ be a locally finite multiset, $\Omega\ge0$ a Lipschitz function with $\int\Omega\,dP<\infty$, and $\sigma>D^*(\Lambda)$.
There is a nonzero $f\in L^2(\R)$ with spectrum in $[0,\sigma]$ that vanishes on $\Lambda$ (with multiplicities) and satisfies $|f|\le e^{-\Omega}$ on $\R$.
\end{theorem*}

For $\Lambda=\emptyset$ this is Theorem BM1, for $\Omega=0$ the hard half of Theorem BM2. As a statement it follows from the two theorems. The point is the
proof, which treats both obstacles by one formula and uses neither BM1 nor the multiplier theorem.

\emph{The construction.} Let $G_M(s)=\log\frac{M+\sqrt{M^2-s^2}}{|s|}$ for $|s|<M$, $G_M=0$ for $|s|\ge M$, and let $k$ be a smooth average of $G_M$ over
$1<M<2$. Then $k\ge0$ has compact support, $k(s)=\log\frac1{|s|}+O(1)$ at $0$, and
$(-\Delta)^{1/2}k(\tfrac{\cdot-t}L)=\pi\delta_t-\frac1Lb(\frac{\cdot-t}L)$ with $b\ge0$, $\int b=\pi$. For a positive function $L$ put
\[u(x)=\int k\Big(\frac{x-t}{L(t)}\Big)\Big(\sum_{\lambda\in\Lambda}\delta_\lambda+dt\Big),\qquad
(-\Delta)^{1/2}u\ \ge\ \pi\sum_{\lambda\in\Lambda}\delta_\lambda+\pi-\int\frac1{L(t)}b\Big(\frac{x-t}{L(t)}\Big)\Big(\sum_{\lambda\in\Lambda}\delta_\lambda+dt\Big).\]
Every zero $t$ gets its own scale $L(t)$. By the rising sun lemma $\Lambda$ has density at most $\rho\in(D^*(\Lambda),\sigma)$ outside a family of disjoint intervals $I_j$ with
$\#(\Lambda\cap I_j)=\rho|I_j|$ and $\sum|I_j|^2/(1+\operatorname{dist}(0,I_j)^2)<\infty$; $\Omega$ is dominated by a family of the same kind. The only lemma concerns such
short families: with $l_j=|I_j|$ and centres $c_j$, the function
\[L(x)=\tfrac1\varepsilon+\sup_j\,Al_j\Big(1+\frac{|x-c_j|}{A'l_j}\Big)^{-2}\min\Big(1,\frac{|x|}{|c_j|}\Big)^2\]
(finitely many $j$ omitted, $A=2/\varepsilon$, $A'=A'(\varepsilon)$) satisfies $\int L\,dP<\infty$, $|L'|\le\varepsilon$ and
$\int\frac1{L(t)}b(\frac{x-t}{L(t)})dt\le\pi+C\varepsilon$ for all $x$. This gives $u\ge2\Omega-C$, $u\in L^1(P)$ and
$(-\Delta)^{1/2}u\ge\pi\sum_\Lambda\delta_\lambda-\pi\sigma'$ with $\sigma'<\sigma$. The real-variable test of \cite{MNH}, with jumps of $\frac1\pi\widetilde u$ prescribed on
$\Lambda$, then produces $f$. If $\Omega=0$ the term $dt$ is not needed, and no function of small type occurs in the proof.

\emph{Complements.} (a) The hard half of BM2 implies BM1 by Jensen's formula: put on the intervals $J_n$ of a short family zeros of a density that is
three times larger than the type allows; a bounded function with these zeros is $\le e^{-c|J_n|}$ on $J_n$. So the two theorems are equivalent by elementary arguments.
(b) For an arbitrary $\omega:\R\to[0,1]$ the following are equivalent: $\omega$ is admissible for all spectral intervals of length $>\sigma$; for every $\sigma'>\sigma$
\[\omega(x)\ge c\,e^{-\ell(x)}\prod_{\lambda\in\Lambda,\,|x-\lambda|<\ell(x)}\frac{|x-\lambda|}{\ell(x)}\]
with a Lipschitz $\ell\ge1$, $\int\ell\,dP<\infty$, and $D^*(\Lambda)\le\sigma'$. So products of the two classes of the question are cofinal among all admissible majorants.
(c) The criterion on $\Z$ stated above has a direct proof by the same method.

\emph{Credits.} The test is Theorem~1 of \cite{MNH}. For $\Lambda=\emptyset$ a variable scale and the auxiliary zeros $dt$ are in Koosis \cite{Koo94b}, who used the Green
function of a strip of variable width. \emph{What remains:} nothing is claimed for $\sigma=D^*(\Lambda)$; (b) contains an existence statement.

% \bibitem{Koo94b} P.~Koosis, \emph{Construction of a certain superharmonic majorant}, Ann.\ Inst.\ Fourier (Grenoble) \textbf{44} (1994), no.~3, 729--766; DOI 10.5802/aif.1416.
% \bibitem{BH06} A.~D.~Baranov, V.~P.~Havin, \emph{Admissible majorants for model subspaces, and arguments of inner functions}, Funct.\ Anal.\ Appl.\ \textbf{40} (2006), no.~4, 249--263; DOI 10.1007/s10688-006-0042-z.
```

---

**Code** (`code_A/`, sanity checks only, no proof depends on them; run with one thread): `check_kernel.py` verifies (2.5) numerically; `check_scale_function.py` compares $\frac1\pi\int\frac{L(t)dt}{L(t)^2+(x-t)^2}$ for the function $L$ of Lemma 3.1 (at most $1+$ small, for every number of scales) and for a function that is only Lipschitz (grows linearly with the
number of scales). `check_bracket.py`
computes $g/\pi$ of Proposition 5.1(B) for a measure of density $1$ in which the mass of $20$ intervals of geometrically increasing length, accumulating at one point, is concentrated in single points (multiplicities up to $5\cdot10^5$): $g/\pi$ is between $0.87$ and $0.97$ at the tested points (the window of integration is truncated, which lowers it a little), so the bracket is positive for $\sigma'>1=D^*$.

**Times (PT, 22 December 2026).** Sections 1–12 written 23:52 (21 December) – 00:04 and re-read; literature searches 00:05–00:10; Sections 13–17 00:07–00:09; Remark 7.3 00:12; §8.3 00:13; `check_bracket.py` 00:14.

---

## Errata after the checks (22 December 2026, 03:35 PT)

The text above is unchanged (md5 d3bf150fa4f1064f016aeb75ddeba596). The hostile audit and the blind reconstruction found no error in a statement. The fixes F1–F7 of `audit_hostile_A.md` concern wording and credit; E8–E10 were noticed when the paper was written.

* **E1 (F1, "no multiplier").** In the status paragraph, in Remark 9.1, in §14 item 1 and in §17 the words "no function of small type", "no multiplier at all" and "no auxiliary zeros" (for Ω = 0) are too strong. Read: the multiplier *theorem* is not used; the only auxiliary function of small type is the elementary factor $\big(\frac{e^{2\pi iax}-1}{2\pi iax}\big)^K$ of Proposition 6.1, which gives polynomial decay; the auxiliary term $dt$ is absent; $f$ has further zeros at the jumps of $[N]$ (Remark 6.2).
* **E2 (F2, Theorem C).** The implication BM2 ⇒ BM1 is contained in a remark of B. N. Khabibullin, *Completeness of systems of exponentials and uniqueness sets* (Russian), 3rd ed., Ufa, 2011, pp. 40–41: the multiplier theorem "can itself be derived, with some abridgement, from the theorem on the radius of completeness". No proof is given there. Verdict: implication known, proof new as far as we can tell.
* **E3 (F3, the question of a direct proof is older).** R. M. Redheffer, Adv. Math. 24 (1977), 1–62, remark after Theorem 78, found it "doubtful that an elementary proof … will be found"; Khabibullin (loc. cit.) writes that no proof of the theorem on the radius of completeness without the multiplier theorem was known and that Redheffer had posed the problem of an elementary direct proof. Theorem A with Ω = 0 is such a proof for real Λ.
* **E4 (F4, the test).** Proposition 6.1 is a *one-sided form* of the test of [MNH, Theorem 1], which assumes $\|(h\Omega)'\|_\infty<\pi\sigma$. For Λ = ∅ the one-sided form is Theorem C of `targets/beurling-malliavin-real-variable` (N151).
* **E5 (F5, closest known steps).** The "little multiplier theorem" (P. Koosis, *The Logarithmic Integral II*, X.B.2; Makarov–Poltoratski, §4; A. Poltoratski, CBMS 121, p. 99) gives for σ > D*(Λ) a function of the Cartwright class that vanishes on Λ. Theorem A′ with Ω = 0 is a form of it with $u\ge0$. A dual criterion for a majorant and zeros together: B. N. Khabibullin, F. B. Khabibullin, Lobachevskii J. Math. 42 (2021), 800–810 (arXiv:2012.12660).
* **E6 (F6, Koosis 1994).** His function is a superharmonic majorant in ℂ, built from Green functions of a strip of variable width; the width is found by iteration, and the proof uses the estimate of Ahlfors and Carleman.
* **E7 (F7, Theorem F).** The pointwise bound holds with the factor $(1+|x|)^{-M}$; without it M is superfluous.
* **E8 (§10, Step 2 of (i)⇒(ii)).** The bound $\frac{64}\pi\sum|J_i|^2/c_{J_i}^2$ for the terms with $|J_i|\le\frac1{16}|c_{J_i}|$ can be infinite if there are infinitely many very short $J_i$ near 0. Use $1+x^2\ge\frac14(1+c_{J_i}^2)$ on the support instead; then the sum is $\le\frac{64}\pi\sum|J_i|^2/(1+c_{J_i}^2)<\infty$. Nothing else changes.
* **E9 (Theorem E).** The hypothesis σ < 1 can be dropped (for σ ≥ 1 both statements hold for every ω). The blind reconstruction has a much shorter proof of (i)⇒(ii): take for $Z$ the integers nearest to the points of Λ.
* **E10 (shorter proofs).** Shorter proofs of Theorem C, of Theorem D (ii)⇒(i) and of Theorem E are in `blind_reconstruction_A.md`, §§7–8; a shorter proof of (1)⇒(3) in Theorem G, with Jensen's formula, is in the paper `paper/bm-common-approach` (Section 10).
* **Status.** Theorems A–H: hostile audit and blind reconstruction, all VALID (F and G: blind reconstruction of the parallel target). The audit record is `AUDIT.md`. The proposed sheet text of §17 is superseded by the sheet `problems/N150-*/problem.tex`.
