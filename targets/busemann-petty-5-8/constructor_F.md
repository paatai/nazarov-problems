# Constructor F: (BP5) for bodies of revolution in odd dimensions $n\ge5$ (sixth pass)

Curated by Paata Ivanisvili

Target N112 ((BP5), odd $n\ge5$): **not reached.** This file proves the first crossing-count lower bound in odd dimensions, gives
definite end signs, a parity rule and an end-accumulation dichotomy, and isolates the missing statement. It also shows, by explicit
examples, that pure sign counting (the mechanism of C1) cannot reach the target when $n=5$.

## 0. Summary

Throughout, $n=2k+3$ with $k\ge1$, $K$ is an origin-symmetric convex body of revolution about $e_n$ solving (BP5), normalized by
$R=Z=1$ (the reduction of C §0 / B Rem. 3.5 holds for every $n$), and
$$m(K):=S^-_Q(\rho-1)=S^-_Q(h-1)\in\{0,1,2,\dots\}\cup\{\infty\}$$
(C Lemma 1.2, which is planar and dimension-free; $Q$ is an open quadrant of the meridian plane).

| # | Statement | Tag |
|---|---|---|
| F1 | Endpoint-zero lemma: if $\nu\ge1$, $\phi\in L^1(0,1)$ has exactly one sign change and $(I^\nu\phi)(1)=0$, then $I^\nu\phi$ has one sign on $(0,1)$ | [proved] (elementary) |
| F2 | Odd $n\ge5$ (in fact every $n\ge4$): if $K\ne B^n$, then $m(K)\ge2$. Unnormalized: if $K\ne E_{R,Z}$, then $\rho_K-\rho_{E_{R,Z}}$ changes sign at least twice in each open quadrant | [proved] |
| F3 | Odd $n\ge5$, $r_e\ne1$, $\sigma=\mathrm{sign}(r_e-1)$: $h-1$ and $\rho-1$ have sign $\sigma$ near the equatorial normal/direction and sign $-\sigma$ near the polar normal/direction. Hence there is no accumulation at the ends, and if $m(K)<\infty$, then $m(K)$ is odd and $\ge3$ | [proved] |
| F4 | Every $n\ge4$: if the sign changes of $h-1$ accumulate at the polar normal, those of $\rho-1$ accumulate at the equatorial direction and those of $h-1$ at the equatorial normal | [proved] |
| F6 | Odd $n\ge5$: accumulation of sign changes at any of the four ends forces $r_e=1$ and accumulation at both equatorial ends | [proved] |
| F1′ | Endpoint variation diminishing of order $r$: if the kernel $(t-\tau)_+^{\nu-1}$ is $TP_r$ and $S^-(\phi)\le r-1$, $(I^\nu\phi)(1)=0$, then $S^-_{(0,1)}(I^\nu\phi)\le S^-(\phi)-1$ | [proved, given Karlin's VD theorem] |
| F5 | Odd $n=2k+3$: $m(K)\ge k+1=\frac{n-1}2$ unless $K=B^n$ | [conditional on the classical $TP_{k+1}$ property of $(t-\tau)_+^{k-1/2}$]; $=$F2 for $n=5$ |
| N1 | $n=5$: explicit $\phi$ (three bumps) with $S^-(\phi)=S^-_{(0,1)}(I^{3/2}\phi)=2$ and $I^{3/2}\phi(1)=0$, robust under smoothing | [numerical] (explicit, 50 digits) |
| N2 | $n=5$: 183 of 60000 random profiles with $S^-(\phi)=S^-(I^{3/2}\phi)=2$, $\Psi(1)=0$ also satisfy the interlacing imposed by $\rho\le h$ | [numerical] |
| N4 | $n=5$, linear-programming feasibility: $m=2$, and $m=3$ with the end signs of F3, are consistent with **every** sign-level constraint known (counts, $\Psi(1)=0$, end signs, interlacing, same-angle lemma D1) | [numerical] |
| N5 | $n=5$, exact sign anti-alignment (the sign structure of the linearization at the ball): $m=1$ infeasible (0/3000), $m=3$ and $m=5$ feasible | [numerical] |
| N3 | $(t-\tau)_+^{1/2}$ is $TP_2$ but not $TP_3$; $(t-\tau)_+^{3/2}$ is $TP_3$ but not $TP_4$; $(t-\tau)_+^{5/2}$ is $TP_4$ but not $TP_5$ | [numerical] (40-digit minors) |
| NL | For odd $n$, the inversion $\phi=c\,D^{k+1}I^{1/2}\Psi$ is nonlocal away from $t=0$, so the Taylor-gain loops of D2/E2 have no analogue | [proved] (remark) |
| OF | Exact one-sided form: $I^\nu\phi(t)=-W_K(t)\phi(1-t)-E(t)$ with $W_K>0$ explicit and $0\le E\le c_0t^{\nu-1/2}\Lambda|h'|/h^2$ | [proved] (identity + Lemma L) |
| O$_5$ | Missing lemma: for $n=5$, a (BP5) body with $R=Z=1$ and $m(K)<\infty$ is the ball | open |
| — | Lifting to $n\pm1$; a symmetric splitting $I^{1/2}\mathcal RI^{1/2}$; Funk∘Funk; a strong maximum principle for $\kappa_{n-1}(IK)^\circ$ | [failed] (§7) |

So, for odd $n\ge5$: a non-ellipsoidal solution crosses its comparison ellipsoid $E_{R,Z}$ at least twice per quadrant [proved], at
least three times (an odd number) when $r_e\ne Z^2/R$ and the count is finite [proved], and at least $\frac{n-1}2$ times
[conditional]. The target needs the missing lemma O$_5$, or its analogue O$_n$, plus non-accumulation (§6). By N1, N2, N4, N5, no
argument that uses only sign information can prove O$_5$, not even its linearized version at the ball. A proof must use magnitudes.

## 1. Setting and verified inputs

**Equation.** By Paper 95 Lemma 3.1 (NOTE §2), $A(s)=c_ns^{3-n}\int_0^sg(z)(s^2-z^2)^pdz$ with $p=\frac{n-4}2$,
$g(z)=\rho(\arccos z)^{n-1}$ and $s=\sin\alpha$. (BP5) for bodies of revolution reads $H(s)A(s)=C$, where $H(s)=h(\arcsin s)$. Letting
$s\to0$ and using $R=Z=1$ gives $C=c_n\beta_n$ with $\beta_n=\int_0^1(1-x^2)^pdx$. Subtracting the ball, with $f=g-1$ and $u=1/H$:
$$J(s):=\int_0^sf(z)(s^2-z^2)^pdz=\beta_ns^{n-3}\big(u(s)-1\big),\qquad 0<s\le1.\tag{1.1}$$
Put $t=s^2$, $\tau=z^2$, $\phi(\tau)=f(\sqrt\tau)/\sqrt\tau$ and $\nu=p+1=\frac{n-2}2=k+\frac12$. Then $J=\frac12\int_0^t(t-\tau)^{\nu-1}\phi(\tau)d\tau$, so
$$\Psi(t):=\frac{2\beta_n}{\Gamma(\nu)}\,t^{\nu-\frac12}\big(u(\sqrt t)-1\big)=(I^\nu\phi)(t):=\frac1{\Gamma(\nu)}\int_0^t(t-\tau)^{\nu-1}\phi(\tau)\,d\tau .\tag{1.2}$$
Facts used below:
- (i) $\phi$ is continuous on $(0,1]$ and $|\phi(\tau)|\le\|f\|_\infty\tau^{-1/2}$, so $\phi\in L^1(0,1)$. Also $f(0)=\rho(\pi/2)^{n-1}-1=R^{n-1}-1=0$, so $\sqrt\tau\,\phi(\tau)\to0$ as $\tau\to0$.
- (ii) $\Psi\in C[0,1]$, $\Psi(0)=0$, and $\Psi(1)=0$ because $u(1)=1/H(1)=1/R=1$.
- (iii) Sign dictionary (C Lemma 2.1(b), dimension-free): $\mathrm{sign}\,\Psi(t)=\mathrm{sign}\big(1-h(\arcsin\sqrt t)\big)$ and
$\mathrm{sign}\,\phi(\tau)=\mathrm{sign}\big(\rho(\arccos\sqrt\tau)-1\big)$. The same value $t=\tau$ corresponds to the reflected angles
$\alpha$ (normal) and $\psi=\frac\pi2-\alpha$ (direction). Since $t\mapsto\arcsin\sqrt t$ is increasing and $\tau\mapsto\arccos\sqrt\tau$ is
decreasing, (S3) gives $S^-_{(0,1)}(\Psi)=S^-_Q(h-1)$ and $S^-_{(0,1)}(\phi)=S^-_Q(\rho-1)$.
- (iv) **Crossing lemma** (C Lemma 1.2, verified, planar): $S^-_Q(h-1)=S^-_Q(\rho-1)$. Hence $S^-_{(0,1)}(\Psi)=S^-_{(0,1)}(\phi)=m(K)$.
- (v) **Equatorial normal** (B Prop. 2.1, verified, every $n\ge5$, no smoothness): $0<r_e<\infty$ and
$h(\frac\pi2-\beta)=\cos\beta+\frac{r_e}2\beta^2+o(\beta^2)$. Moreover $K$ is strictly convex and the equator is not a ridge.
- (vi) **Same-angle lemma** (D1 = paper `lem:samearc`, verified): for every open interval $U$ of angles,
$|S^-_U(h-1)-S^-_U(\rho-1)|\le2$ (with $\infty-2=\infty$). The same holds for one-sided accumulation. Also $\rho\le h$ at the same angle (D1 proof (i)).
- (vii) For $\nu\ge1$ the kernel $(t-\tau)_+^{\nu-1}$ is bounded on $[0,1]^2$, so $I^\nu\phi$ is defined for $\phi\in L^1$. For
$a,b>0$ and $\phi\in L^1$, $I^{a}I^{b}\phi=I^{a+b}\phi$ (Fubini and the Beta integral). Also $(I^{j}\chi)'=I^{j-1}\chi$ on $(0,1]$ for
integers $j\ge1$ and $\chi\in C(0,1]\cap L^1$ ($I^0=\mathrm{id}$).

## 2. The endpoint-zero lemma and two crossings

**Lemma F1 (endpoint-zero lemma).** Let $\nu\ge1$ and $\phi\in L^1(0,1)$. Suppose there is $\tau_1\in(0,1)$ with $\phi\ge0$ a.e. on
$(0,\tau_1)$ and $\phi\le0$ a.e. on $(\tau_1,1)$, and suppose $(I^\nu\phi)(1)=0$. Then $(I^\nu\phi)(t)\ge0$ for all $t\in(0,1)$. In
particular $S^-_{(0,1)}(I^\nu\phi)=0$.

*Proof.* Let $w(\tau)=(1-\tau)^{\nu-1}>0$ on $(0,1)$ and, for fixed $t\in(0,1)$,
$$r_t(\tau)=\Big(\frac{(t-\tau)_+}{1-\tau}\Big)^{\nu-1}\quad(\nu>1),\qquad r_t(\tau)=\mathbf 1_{\{\tau<t\}}\quad(\nu=1).$$
For $\tau<t$ we have $\frac{t-\tau}{1-\tau}=1-\frac{1-t}{1-\tau}$, which is positive and decreasing in $\tau$. For $\tau\ge t$, $r_t=0$.
So $r_t$ is nonincreasing on $(0,1)$. Since $\int_0^1w\phi=\Gamma(\nu)(I^\nu\phi)(1)=0$,
$$\Gamma(\nu)(I^\nu\phi)(t)=\int_0^1w(\tau)\phi(\tau)r_t(\tau)\,d\tau=\int_0^1w(\tau)\phi(\tau)\big[r_t(\tau)-r_t(\tau_1)\big]d\tau .$$
On $(0,\tau_1)$: $\phi\ge0$ and $r_t(\tau)-r_t(\tau_1)\ge0$. On $(\tau_1,1)$: $\phi\le0$ and $r_t(\tau)-r_t(\tau_1)\le0$. So the
integrand is $\ge0$ a.e. ∎

*Remarks.* (a) The proof is the $TP_2$ property of the two rows $\{t,1\}$ of the kernel $(t-\tau)_+^{\nu-1}$. It needs $\nu\ge1$. For
$n=3$ ($\nu=\frac12$) the ratio $r_t$ is increasing on $(0,t)$, and the lemma is false (paper `rem:oddcross`; the Abel kernel is not
$TP_2$). (b) Unlike paper `rem:oddcross`, the integer part is **not** split off: the full kernel of order $\nu=k+\frac12\ge\frac32$ is used
at once. This is what makes odd $n\ge5$ accessible.

**Theorem F2 (two crossings, odd $n\ge5$).** Let $n\ge4$ (the interesting new case is odd $n\ge5$), and let $K$ be a (BP5) body of
revolution with $R=Z=1$. If $K\ne B^n$, then $m(K)\ge2$. Equivalently, without normalization: if $K\ne E_{R,Z}$, then
$\rho_K-\rho_{E_{R,Z}}$ (equivalently $h_K-h_{E_{R,Z}}$) has at least two sign changes in every open quadrant $Q$.

*Proof.* By §1(iv), $m:=m(K)=S^-_{(0,1)}(\phi)=S^-_{(0,1)}(\Psi)$.
- $m=0$. Then $\phi$ has one sign on $(0,1)$. By (1.2) and §1(ii), $\int_0^1(1-\tau)^{\nu-1}\phi(\tau)d\tau=\Gamma(\nu)\Psi(1)=0$, so
$\phi=0$ a.e., hence everywhere on $(0,1]$ by continuity. Then $g\equiv1$, so $\rho\equiv1$ on $[0,\frac\pi2]$, and by symmetry $K=B^n$.
- $m=1$. Then $\phi$ or $-\phi$ satisfies the hypotheses of Lemma F1. (Choose $\tau_1$ between the two sign blocks: by (S1) there are
witnesses $x_0<x_1$ with opposite signs and no sign change in between, so one of $\{\phi>0\},\{\phi<0\}$ lies left of the other;
take $\tau_1=\sup\{\phi\ \text{has the first sign}\}$.) With $\nu=\frac{n-2}2\ge1$, Lemma F1 gives $S^-_{(0,1)}(\Psi)=0\ne1$,
contradicting §1(iv).

Hence $m\ge2$. For the unnormalized form, apply the normalized statement to $TK$, $T=\mathrm{diag}(R^{-1},\dots,R^{-1},Z^{-1})$,
exactly as in the proof of C Cor. 4.1. That proof is planar and uses only that $v\mapsto Tv/|Tv|$ is an increasing
homeomorphism of $Q$ and that $TK$ solves (BP5) with $TE_{R,Z}=B^n$ (GL(n)-invariance of (BP5)). ∎

For even $n$, F2 is superseded by C1 ($m=\infty$ unless $K$ is the ball). For odd $n$, previous passes gave no lower bound (C §5, D §6, paper `rem:oddcross`).

## 3. End signs, parity, and end accumulation (odd $n\ge5$)

**Proposition F3.** Let $n\ge5$ be odd, $R=Z=1$, $r_e\ne1$ ($r_e$ from B Prop. 2.1), and $\sigma=\mathrm{sign}(r_e-1)$. There is
$\delta>0$ such that:
- (a) $h-1$ has sign $\sigma$ on $(\frac\pi2-\delta,\frac\pi2)$, near the equatorial normal;
- (b) $\rho-1$ has sign $\sigma$ on $(\frac\pi2-\delta,\frac\pi2)$, near the equatorial direction;
- (c) $h-1$ has sign $-\sigma$ on $(0,\delta)$, near the polar normal;
- (d) $\rho-1$ has sign $-\sigma$ on $(0,\delta)$, near the polar direction.

Consequently the sign changes of $h-1$ and $\rho-1$ do not accumulate at $0$ or $\frac\pi2$. If $m(K)<\infty$, then $m(K)$ is odd, and by F2, $m(K)\ge3$.

*Proof.* (a), (b): the proof of C Prop. 4.4(a),(b) applies verbatim. It uses only B Prop. 2.1, which holds for every $n\ge5$, and
planar convexity:
- (a) $h-1=\frac{r_e-1}2\beta^2+o(\beta^2)$.
- (b) A corner at the equator would force $r_e=0$. So the support points $x(u)\to(1,0)$ as $u\to e_1$, by strict convexity. If
$\sigma=1$, then $|x(u)|\ge h(u)>1$, and these directions fill a punctured neighbourhood of the equatorial direction. If $\sigma=-1$,
use polarity.

(c) For small $s$, $J(s)=\int_0^sf(z)(s^2-z^2)^pdz$ involves $f$ only on $(0,s)$. Small $z$ corresponds to $\psi=\arccos z$ near
$\frac\pi2$, so by (b) $f=\rho^{n-1}-1$ has sign $\sigma$ there. By (1.1), $u-1$ has sign $\sigma$ for small $s$, i.e. $h-1=\frac1u-1$
has sign $-\sigma$ near $\alpha=0$. (This is the causal half of the equation; it is local for every $n$.)

(d) If $-\sigma=-1$: $\rho\le h<1$ on $(0,\delta)$ by §1(vi). If $-\sigma=+1$, so $h>1$ on $(0,\delta)$, argue as follows.
- The pole $P=(0,1)$ has the unique outer normal $e_n$. Otherwise, by the symmetry $x_1\mapsto-x_1$, the normal cone at $P$ contains
$e(\alpha)=(\sin\alpha,\cos\alpha)$ for all small $\alpha>0$. Then $h(\alpha)=\langle P,e(\alpha)\rangle=\cos\alpha<1$, a contradiction.
- $K$ is strictly convex (§1(v)), so the support point $x(\alpha)$ is unique and depends continuously on $\alpha$. Its direction angle
$\psi(\alpha)$ is nondecreasing (monotonicity of support points, C Lemma 1.1). Every limit of $x(\alpha)$ as $\alpha\to0^+$ lies in
$F(M,e_n)=\{P\}$, so $\psi(\alpha)\to0$.
- Moreover $\psi(\alpha)>0$ for $\alpha>0$: otherwise $x(\alpha)=P$ would have the normal $e(\alpha)\ne e_n$.
- By the intermediate value theorem, $\{\psi(\alpha):0<\alpha<\delta\}\supset(0,\psi(\delta))$. At such directions,
$\rho(\psi(\alpha))=|x(\alpha)|\ge\langle x(\alpha),e(\alpha)\rangle=h(\alpha)>1$.

Parity. By (b) and (d), and §1(iii), $\phi$ has sign $\sigma$ near $\tau=0$ and sign $-\sigma$ near $\tau=1$. So a finite
$S^-_{(0,1)}(\phi)$ is odd. ∎

**Proposition F4 (polar accumulation propagates).** Let $n\ge4$, $R=Z=1$. If the sign changes of $h-1$ accumulate at the polar normal
$\alpha=0$, then those of $\rho-1$ accumulate at the equatorial direction $\psi=\frac\pi2$, and those of $h-1$ at the equatorial normal
$\alpha=\frac\pi2$ (both from the left).

*Proof.* Write $\nu=j+\theta$ with $j=\lceil\nu\rceil-1\ge0$ and $\theta\in(0,1]$, and set $\chi=I^\theta\phi$, so $\Psi=I^j\chi$ (§1(vii)).
- By §1(i), $\chi$ is continuous on $(0,1]$, and $\chi(t)\to0$ as $t\to0$, because
$|\chi(t)|\le\sup_{(0,t)}|\sqrt\tau\phi|\cdot\Gamma(\theta)^{-1}\int_0^t(t-\tau)^{\theta-1}\tau^{-1/2}d\tau=\sup_{(0,t)}|\sqrt\tau\phi|\cdot\frac{\Gamma(1/2)}{\Gamma(\theta+1/2)}t^{\theta-1/2}$ and $\theta\ge\frac12$.
- Accumulation of sign changes of $\Psi$ at $0^+$ gives zeros $z_1>z_2>\dots\to0$ such that $\Psi\not\equiv0$ on each $(z_{i+1},z_i)$.
If $\Psi(w)>0$ (say) with $w\in(z_{i+1},z_i)$, the mean value theorem gives points of $(z_{i+1},w)$ and of $(w,z_i)$ where
$\Psi'=I^{j-1}\chi$ is positive and negative, respectively. So the sign changes of $I^{j-1}\chi$ also accumulate at $0^+$. Each
$I^{i}\chi$, $1\le i\le j$, is $C^1$ on $(0,1]$ and tends to $0$ at $0$, so after $j$ steps the sign changes of $\chi$ accumulate at $0^+$.
- If $\phi\ge0$ a.e. on some $(0,\varepsilon)$, then $\chi\ge0$ on $(0,\varepsilon)$, because $\chi(t)$ involves $\phi$ only on $(0,t)$.
The same holds for $\le0$. So $\phi$ takes both signs on every $(0,\varepsilon)$, and, being continuous on $(0,1]$, has infinitely
many sign changes there.
- By §1(iii), the sign changes of $\rho-1$ accumulate at $\psi=\frac\pi2^-$, and by D1 (§1(vi)) so do those of $h-1$ at $\alpha=\frac\pi2^-$. ∎

**Corollary F6 (end accumulation).** Let $n\ge5$ be odd, $R=Z=1$. If the sign changes of $\rho-1$ or of $h-1$ accumulate at $0$ or at
$\frac\pi2$, then $r_e=1$, and the sign changes of $\rho-1$ accumulate at $\frac\pi2$ and those of $h-1$ at $\frac\pi2$.

*Proof.* If $r_e\ne1$, F3 excludes accumulation at every end. So $r_e=1$. Accumulation of $\rho-1$ at the pole is equivalent to
accumulation of $h-1$ at the polar normal (D1 on $U=(0,\varepsilon)$), and F4 then gives accumulation at both equatorial ends.
Accumulation of $\rho-1$ at $\frac\pi2$ is equivalent to that of $h-1$ at $\frac\pi2$ (D1). ∎

## 4. Higher orders: endpoint variation diminishing (conditional for $n\ge7$)

**Cited theorem (Karlin's variation-diminishing theorem;** S. Karlin, *Total Positivity*, Vol. I, Stanford Univ. Press 1968, Ch. 5,
Thm. 3.1; the form used in C §5 and paper Lemma `lem:rolle`'s discussion)**.** Let $K(x,y)$ be $TP_r$ on $X\times Y$ ($X,Y\subset\mathbb R$),
$\mu$ a $\sigma$-finite measure on $Y$, $f$ bounded and measurable with $S^-(f)\le r-1$, and $\int|K(x,y)f(y)|d\mu(y)<\infty$ for all $x$.
Then $F(x)=\int K(x,y)f(y)d\mu(y)$ satisfies $S^-_X(F)\le S^-_Y(f)$.

**Hypothesis (TP$_r$; classical).** For non-integer $b>0$, the kernel $(x-y)_+^{b}$ is $TP_r$ on $\mathbb R^2$ for every $r\le b+2$.
I believe this is the classical order of total positivity of the truncated power: $x_+^b$ is a Pólya frequency function of order
$r$ iff $b\ge r-2$, and for integer $b\ge0$ of every order (Schoenberg's work on Pólya frequency functions; Karlin 1968). I did
not locate the exact statement within the time box and did not re-derive it, so everything that uses it is tagged conditional. For $r=2$ it is the
log-concavity of $x_+^b$, which is elementary. N3 (§5) checks it numerically for $b=\frac12,\frac32,\frac52,\frac72$. No smaller order
than the one claimed fails, and the next order fails, as predicted.

**Lemma F1′ (endpoint variation diminishing).** Let $\nu>1$ and suppose $(t-\tau)_+^{\nu-1}$ is $TP_r$ on $(0,2)^2$. Let
$\phi\in C(0,1]$ with $|\phi(\tau)|\le C\tau^{-1/2}$, $\phi\not\equiv0$, $m:=S^-_{(0,1)}(\phi)\le r-1$, and $(I^\nu\phi)(1)=0$. Then
$S^-_{(0,1)}(I^\nu\phi)\le m-1$.

*Proof.* Suppose instead that there are $0<t_1<\dots<t_{m+1}<1$ at which $\Psi=I^\nu\phi$ alternates strictly in sign.

*Step 1 (perturbation making $\Psi'(1)\neq0$).* Let $a(\tau)=\frac{(1-\tau)^{\nu-1}}{\Gamma(\nu)}$ and
$b(\tau)=\frac{(1-\tau)^{\nu-2}}{\Gamma(\nu-1)}$, so $\Psi(1)=\int a\phi$ and $\Psi'(1)=\int b\phi$. Here $(I^\nu\phi)'=I^{\nu-1}\phi$,
which is continuous at $t=1$ since $\phi$ is bounded near $1$.
- Choose two points $\tau^{(1)}\ne\tau^{(2)}$ in $(0,1)$ with $\phi(\tau^{(i)})\ne0$; they exist since $\phi$ is continuous and
$\not\equiv0$. Let $w_i$ be the indicator of a small interval $U_i\ni\tau^{(i)}$ on which $\phi\ne0$.
- For $\phi_\varepsilon=\phi\,(1+\varepsilon_1w_1+\varepsilon_2w_2)$ with $|\varepsilon_i|<\frac12$, the sign pattern of $\phi$ is
unchanged, so $S^-(\phi_\varepsilon)=m$. Also $\int a\phi_\varepsilon=\varepsilon_1\alpha_1+\varepsilon_2\alpha_2$ and
$\int b\phi_\varepsilon=\Psi'(1)+\varepsilon_1\beta_1+\varepsilon_2\beta_2$, with $\alpha_i=\int_{U_i}a\phi$ and $\beta_i=\int_{U_i}b\phi$.
- As $|U_i|\to0$, $\alpha_1\beta_2-\alpha_2\beta_1\sim|U_1||U_2|\phi(\tau^{(1)})\phi(\tau^{(2)})\,b(\tau^{(1)})b(\tau^{(2)})\,\frac{\tau^{(2)}-\tau^{(1)}}{\nu-1}\ne0$,
using $a/b=\frac{1-\tau}{\nu-1}$.
- So on the line $\ell=\{\int a\phi_\varepsilon=0\}$ the affine function $\varepsilon\mapsto\int b\phi_\varepsilon$ is nonconstant. Pick
$\varepsilon\in\ell$ arbitrarily small with $\int b\phi_\varepsilon\ne0$.
- Then $\Psi_\varepsilon=I^\nu\phi_\varepsilon$ has $\Psi_\varepsilon(1)=0$ and $\Psi_\varepsilon'(1)\ne0$. Since
$|\Psi_\varepsilon-\Psi|\le|\varepsilon|\,I^\nu|\phi|$, the strict alternation at $t_1,\dots,t_{m+1}$ survives for small $\varepsilon$.

*Step 2 (extension).* Let $\tilde\phi=\phi_\varepsilon$ on $(0,1]$ and $\tilde\phi=0$ on $(1,2)$, and $\tilde\Psi=I^\nu\tilde\phi$ on
$(0,2)$. Then $\tilde\Psi=\Psi_\varepsilon$ on $(0,1]$, and $\tilde\Psi$ is $C^1$ near $1$ with $\tilde\Psi(1)=0$ and
$\tilde\Psi'(1)\ne0$. So for small $\eta>0$, $\tilde\Psi(1-\eta)$ and $\tilde\Psi(1+\eta)$ are nonzero with opposite signs. The points
$t_1<\dots<t_{m+1}<1-\eta<1+\eta$ give $S^-_{(0,2)}(\tilde\Psi)\ge m+1$ (by (S2)).

*Step 3 (VD).* Apply Karlin's theorem on $(0,2)$ with $K(t,\tau)=(t-\tau)_+^{\nu-1}/\Gamma(\nu)$, $d\mu=\tau^{-1/2}d\tau$ and the bounded
function $f=\sqrt\tau\,\tilde\phi$. Here $S^-(f)=m\le r-1$, and absolute convergence holds since $K$ is bounded on $(0,2)^2$. This gives
$S^-_{(0,2)}(\tilde\Psi)\le m$, a contradiction. ∎

**Theorem F5 (conditional).** Let $n=2k+3$ and assume (TP$_{k+1}$) for $b=k-\frac12$. If $K$ is a (BP5) body of revolution with
$R=Z=1$ and $K\ne B^n$, then $m(K)\ge k+1=\frac{n-1}2$.

*Proof.* $\nu-1=k-\frac12$. If $1\le m\le k$, then $m\le r-1$ with $r=k+1$, and F1′ gives $S^-(\Psi)\le m-1$, contradicting §1(iv).
The case $m=0$ is excluded as in F2. ∎

For $n=5$ ($k=1$, $r=2$) this is F2 and is unconditional. For $n=7$ it gives $m\ge3$, for $n=9$ it gives $m\ge4$, and so on. Combined with F3, when
$r_e\ne1$ and $m<\infty$: $m$ is odd and $\ge\frac{n-1}2$.

## 5. Limits of the counting method [numerical]

These experiments test whether the sign information alone could prove O$_5$. They are evidence about a *method*, not about (BP5)
solutions: none of the profiles below is claimed to come from a convex body.

**N1 (explicit, robust).** $n=5$, $\nu=\frac32$. Let $\phi=c_j/w$ on $[\tau_j,\tau_j+w)$, $j=1,2,3$, with $w=10^{-2}$ and
$\tau=(0.02,0.48,0.50)$, $\phi=0$ elsewhere. Take $c=(0.2396784586,\,-1.715784181,\,1.413723895)$; $c_3$ is solved from $\Psi(1)=0$.
- Then $S^-(\phi)=2$, and $\Gamma(\frac52)\Psi$ takes values in $[-0.0734,\,0.2425]$, with exactly two sign changes on $(0,1)$, at
$t\approx0.49439$ and $0.51172$.
- With $w=10^{-3}$: sign changes at $0.48966$ and $0.50652$.
- Method: 50-digit evaluation of the closed form $\Gamma(\frac52)\Psi=\sum_jc_jw^{-1}\big[(t-\tau_j)_+^{3/2}-(t-\tau_j-w)_+^{3/2}\big]$
on a grid of $4\cdot10^4$ points, with bisection refinement (`code_F/robust_example.py`, `.txt`).
- The mechanism: $\Psi$ has the sign of $d_1/d_3-Q(t)$ with $Q=\frac{r_2-r_3}{r_1-r_2}$, $r_j=\big(\frac{(t-\tau_j)_+}{1-\tau_j}\big)^{1/2}$.
$Q$ is not monotone near $\tau_3$ (`code_F/q_monotone.txt`), which reflects the failure of $TP_3$ for $(t-\tau)_+^{1/2}$ (N3).
- An earlier point-mass example with near-cancelling coefficients ($\sim5\cdot10^4$) was not robust to rounding of the $\tau_j$
(`code_F/smoothed_example.txt` shows one sign change after rounding). It is superseded by N1.

So, for $n=5$, the conclusions available from "$S^-$ counts, $\Psi(1)=0$, and variation diminishing of the kernel" stop at $m\ge2$.

**N2 (with interlacing).** The relation $\rho\le h$ at equal angles gives the interlacing constraints, in the variables of §1(iii) with
$\tilde\phi(t)=\phi(1-t)$:
$$\{\tilde\phi>0\}\subset\{\Psi<0\},\qquad\{\Psi>0\}\subset\{\tilde\phi<0\}.$$
- Random 3-bump profiles with the sign pattern $(-,+,-)$, a wide first bump and zero gaps (`code_F/interlaced_search.py`, seed 7):
1468 of 60000 trials have $S^-(\phi)=S^-(\Psi)=2$, $\Psi(1)=0$. **183** of these also satisfy both inclusions on an 8000-point grid.
Example breakpoints and values are in `interlaced_search.txt`.
- All such examples have an even sign pattern. By F3 they are excluded when $r_e\ne1$, but not when $r_e=1$.
- Earlier searches with full-support profiles (no zero gaps; `sign_model_m2.py`) found 0 interlaced examples with $m=2$ (20000
trials, $\nu=\frac32$) and 0 with $m=1$ (5000 trials), consistent with F2.

**N2′ ($m=3$ with the end signs of F3, random search).** The random generator of `code_F/interlaced_m3.py` rarely produces
$S^-(\Psi)=3$ at all. The main run (seed 11) gave 0 of $2\times30000$ such profiles. A diagnostic run (`m3_diag.py`, `.txt`) gave 1
of 8000 profiles with $S^-(\Psi)=3$ and end signs, and 2 with $S^-(\Psi)=4$. Adding a fourth bump to N1 always gave
$S^-(\Psi)=2$ (5640 cases). This sampling is inconclusive, so it is replaced by the linear-programming test N4.

**N3 ($TP$ orders).** Normalized $r\times r$ minors of $(t-\tau)_+^b$, 40-digit arithmetic, 2000 random samples per $(b,r)$
(`code_F/tp_minors.py`, `.txt`):
- $b=\frac12$: $TP_2$ holds (min $\ge0$); $TP_3$ fails (min $-0.036$).
- $b=1$: only roundoff ($\sim-10^{-42}$).
- $b=\frac32$: $r\le3$ holds; $r=4$ fails ($-2.7\cdot10^{-5}$).
- $b=\frac52$: $r\le4$ holds; $r=5$ fails ($-2.7\cdot10^{-9}$).
- $b=\frac72$: $r\le5$ holds.

### 5.1 All sign-level constraints at once: a linear feasibility test (N4, N5)

The sign-level information known for (BP5) bodies of revolution is:
- the equal counts $S^-(\Psi)=S^-(\phi)=m$ (C Lemma 1.2);
- $\Psi(1)=0$, i.e. $R=1$, with $\Psi=I^{3/2}\phi$;
- the end signs of F3 when $r_e\ne1$;
- the interlacing from $\rho\le h$ (N2);
- the same-angle lemma D1, in the form $|S^-_U(\Psi)-S^-_U(\tilde\phi)|\le2$ for every interval $U$, where $\tilde\phi(t)=\phi(1-t)$
is $\rho-1$ at the angle of $h$ at $t$ (§1(iii)).

(Lemma L = paper `lem:sameangle` is a *magnitude* statement and is not included.)

Fix $m$, $s=\mathrm{sign}\,\phi(0^+)$, the breakpoints $a_1<\dots<a_m$ of $\phi$ and target sign changes $t_1<\dots<t_m$ of $\Psi$. Let
$\phi=s(-1)^jx_i$ on the cells of block $j$, with $x_i\ge1$ (strict signs; by homogeneity this is the same as $x_i>0$). Then every
constraint above is linear in $x$:
- $\Psi(1)=0$;
- $s(-1)^j\Psi\ge1$ on the $j$-th target block, outside $\eta$-neighbourhoods of the $t_j$ ($\eta=0.004$);
- $\Psi\le-1$ on $\{\tilde\phi>0\}$;
- a combinatorial check on $(a,t)$ for the second inclusion and for D1.

Setup and verification:
- `code_F/lp_feasibility.py` uses 120 cells, the closed form of $I^{3/2}$ of a step function, a 1500-point constraint grid, and the HiGHS LP solver.
- Every feasible solution is re-checked on a $2\cdot10^4$-point grid for: $S^-(\Psi)=m$, both inclusions, D1 with the *actual* sign
changes of $\Psi$, and $|\Psi(1)|\le5\cdot10^{-11}$ (margin scale $1$).

| test | random $(a,t)$ | screened out (D1 / inclusion) | LP infeasible | verified examples |
|---|---|---|---|---|
| $m=2$, $s=-1$ | 1000 | 0 / 633 | 214 | **76** |
| $m=3$, $s=+1$ (F3 end signs) | 6000 | 1191 / 3221 | 171 | **61** |
| $m=3$, $s=-1$ (F3 end signs) | 6000 | 1221 / 3136 | 233 | **7** |
| anti-aligned, $m=1$, $s=\pm1$ | 3000 | — | 3000 | 0 |
| anti-aligned, $m=3$, $s=+1$ / $s=-1$ | 1500 / 1500 | — | 1158 / 1170 | **167** / **1** |
| anti-aligned, $m=5$, $s=+1$ | 1500 | — | 825 | **88** |

"Anti-aligned" means $t_j=1-a_{m+1-j}$, i.e. $\mathrm{sign}\,\Psi(t)=-\mathrm{sign}\,\phi(1-t)$ off the $\eta$-neighbourhoods. This is the
sign structure of the linearization at the ball. For $K=B^n+\varepsilon$, $h=\rho+O(\varepsilon^2)$ at equal angles, so (1.2) linearizes to
$$I^\nu\phi(t)=-c_n\,t^{\nu-\frac12}(1-t)^{\frac12}\,\phi(1-t),\qquad c_n=\tfrac{2\beta_n}{(n-1)\Gamma(\nu)}>0 .$$
Outputs: `lp_feasibility.txt`, `lp_anti.txt`. Example ($m=3$, $s=+1$, all constraints): $a=(0.0603,0.5529,0.6815)$,
$\Psi$ changes sign near $t=(0.3043,0.7732,0.9101)$.

**Reading [numerical].** For $n=5$, the sign-level information excludes $m\in\{0,1\}$ (F2) and even $m$ when $r_e\ne1$ (F3). In
these tests it is consistent with $m=2$ (when $r_e=1$), $m=3$ and $m=5$; other values were not tested. Even exact sign anti-alignment, which holds for the linearized
problem, does not exclude $m=3,5$. The linearized normalized problem has only the trivial solution: this is the nondegeneracy behind
ANRY21 (B Rem. 3.6, multipliers $\lambda_{2m}$). That proof is spectral, i.e. it uses magnitudes. The tests are not proofs of
feasibility for actual convex bodies: none of these profiles is claimed to come from a (BP5) body or from a convex body.

## 6. Why the even-dimensional arguments do not transfer, and the missing lemma

**NL (nonlocality).** From (1.2), $I^{1/2}\Psi=I^{k+1}\phi$, so $\phi=D^{k+1}I^{1/2}\Psi$ on $(0,1]$. Fix $t_0\in(0,1]$ and
$0<\varepsilon<t_0$. Then
$$\phi(t)=D^{k+1}\Big[\tfrac1{\sqrt\pi}\int_{t_0-\varepsilon}^{t}\tfrac{\Psi(\tau)d\tau}{\sqrt{t-\tau}}\Big]+A_\varepsilon(t),\qquad
A_\varepsilon(t)=\tfrac{(-1)^{k+1}(2k+1)!!}{2^{k+1}\sqrt\pi}\int_0^{t_0-\varepsilon}\frac{\Psi(\tau)\,d\tau}{(t-\tau)^{k+3/2}} .$$
$A_\varepsilon$ is real-analytic on $(t_0-\varepsilon,1]$ and in general nonzero, even if $\Psi\equiv0$ near $t_0$. In even dimensions
$n=2k+2$ the inversion is $\phi=D^k\Psi$, which is local. Consequences:
- (a) The step "equatorial normal $\leftarrow$ polar direction" (behaviour of $\Psi$ near $t=1$, from $\phi$) and every interior step
depend on $\phi$ on all of $(0,t)$. Only the endpoint $t=0$ is local in both directions (used in F3(c), F4).
- (b) In C Prop. 4.5(b) / D2 / E2 the loop $a\mapsto\frac\pi2-a\mapsto a$ (contact order of $h-1$ at $a$ $\Rightarrow$ contact order of
$\rho-1$ at $\frac\pi2-a$ $\Rightarrow$ ...) uses locality of the first arrow. For odd $n$ the first arrow carries the term $A_\varepsilon$,
and no Taylor gain per reflection follows.
- (c) C1's mechanism (a Rolle chain gaining one sign change per integer step) has only $k$ integer steps for odd $n$. The half step is
not sign-regular in the needed order: $(t-\tau)_+^{k-1/2}$ is $TP_{k+1}$ but not $TP_{k+2}$. This is the classical claim of §4,
checked numerically for $k\le3$ in N3. By N1 the loss is real for $n=5$.

**Missing lemma O$_5$ (smallest statement that would finish the finite case for $n=5$).** *Let $K\subset\mathbb R^5$ be an
origin-symmetric convex body of revolution solving (BP5) with $R=Z=1$. If $\rho-1$ has finitely many sign changes on $(0,\frac\pi2)$,
then $K=B^5$.* By F2, F3 it suffices to exclude $m\in\{2,3,4,\dots\}$; if $r_e\ne1$, only odd $m\ge3$ remain.

*Consequences if true.*
- With GL(5)-invariance: every (BP5) body of revolution in $\mathbb R^5$ whose meridian crosses $E_{R,Z}$ finitely often is an
ellipsoid.
- In particular, every real-analytic one is: if the meridian is analytic, $\rho-\rho_{E_{R,Z}}$ is analytic on a neighbourhood
of $[0,\frac\pi2]$, so it has finitely many zeros or vanishes identically.
- The full target would further need non-accumulation (O$'_5$). By F6, accumulation at the ends forces $r_e=1$ and accumulation at
the equator. So O$'_5$ reduces to: no accumulation at interior points, and none at the equator when $r_e=1$.

*Evidence for O$_5$.*
- (1) ANRY21 (Adv. Math. 390 (2021)): ellipsoids are the only solutions near the ball, in all dimensions, including $n=5$.
- (2) The even-dimensional analogue is true (C1, verified).
- (3) The Radon sub-case holds for all $n\ge3$ (B T5.4 / paper `thm:radon`).
- (4) F2, F3, F5 give $m\ge2$, odd $m\ge3$ when $r_e\ne1$, and $m\ge\frac{n-1}2$ [cond.]. These are lower bounds of the same kind
that, in even dimensions, become the contradiction $S^-_{(0,1)}(\Psi)\ge m+1$ for every finite $m$ (C1).

*Evidence against (any proof by sign information).*
- N1, N2, N4: for $n=5$ there are profiles satisfying every known sign-level constraint, namely the counts, $\Psi(1)=0$, the end
signs of F3, the interlacing and D1. They exist with $m=2$, and with $m=3$ and the end signs required when $r_e\ne1$.
- N5: even exact sign anti-alignment allows $m=3,5$, although the linearized problem has only the trivial solution (B Rem. 3.6,
proved at the linear level).
- So O$_5$ cannot follow from sign information alone. A proof must use magnitudes, for instance the exact identity below, E's
Lemma L ($0\le h-\rho\le\Lambda|h'|/h$), or the specific weight $W_K$.
- I found no evidence that O$_5$ is *false*: no near-solution of (BP5) with finite $m\ge2$ was constructed. (None was attempted;
light-numerics budget.)

**Exact operator form (identity) [proved].** Let $q(r)=1+r+\dots+r^{n-2}$, $c_0=2\beta_n/\Gamma(\nu)$, and evaluate $h,\rho$ at the
common angle $\alpha=\arcsin\sqrt t$. By (1.2), §1(iii) and $e:=h-\rho$:
$$I^\nu\phi(t)=\Psi(t)=-W_K(t)\,\phi(1-t)-E(t),\qquad W_K(t)=\frac{c_0\,t^{\nu-\frac12}(1-t)^{\frac12}}{h(\alpha)\,q(\rho(\alpha))}>0,\qquad
E(t)=\frac{c_0\,t^{\nu-\frac12}\,e(\alpha)}{h(\alpha)} .$$
- Indeed $\Psi=-c_0t^{\nu-\frac12}\frac{h-1}h$, $h-1=(\rho-1)+e$ and $\phi(1-t)=\frac{(\rho-1)q(\rho)}{\sqrt{1-t}}$.
- By Lemma L (paper `lem:sameangle`; $h$ is $C^1$ since $K$ is strictly convex), $0\le E(t)\le c_0t^{\nu-\frac12}\Lambda\,|h'(\alpha)|/h(\alpha)^2$.
- At the ball, $W_K\to c_nt^{\nu-\frac12}(1-t)^{\frac12}$ and $E=O(\varepsilon^2)$: this is the linearized problem of §5.1.

So (BP5) for bodies of revolution is a *one-sided perturbation* of an anti-aligned half-order equation:
$\Psi+W_K\tilde\phi\le0$, with defect controlled by $|h'|$. The interlacing (N2) is its sign shadow.

**What is missing, in operator form.** For $n=5$ one needs a statement excluding $0<m<\infty$ for the system
$\Psi=I^{3/2}\phi$, $\Psi(1)=0$, $\Psi=-W_K\tilde\phi-E$ with the above $W_K$ and bound on $E$. It must use the specific weight $W_K$
(which depends on $h,\rho$, hence on $\phi,\Psi$) or the size of $E$. Results N4, N5 show that for an arbitrary positive weight with
$E=0$, the sign structure alone allows $m=3,5$. (Smooth exact versions with matched zeros were not constructed; the LP profiles match
signs only off $\eta$-neighbourhoods.) C1 does the analogous job for $I^k$ ($k$ integer) by counting alone. For $I^{3/2}$, counting alone fails.

## 7. Routes tried and failed

- **Lifting / slicing to $n\pm1$** [failed]. The exponent $n-1$ in $g=\rho^{n-1}$ and the kernel exponent $\frac{n-4}2$ are tied to the
same $n$. A section or projection of a (BP5) body of revolution is not a (BP5) body in $n\pm1$. Replacing $g$ by $\rho^{n-2}$ or
$\rho^{n}$ keeps $\mathrm{sign}\,\phi=\mathrm{sign}(\rho-1)$, but the equation (1.1) is lost.
- **Symmetric splitting** $I^{1/2}\mathcal RI^{1/2}$ with $\mathcal R$ the reflection $t\mapsto1-t$ [failed]. The resulting kernel
$\frac1\pi\log\big|\frac{\sqrt t+\sqrt\tau}{\sqrt t-\sqrt\tau}\big|$ is not $TP_2$.
- **Funk∘Funk on $S^2$** [failed]. The kernel is $1/|\sin\angle|$, not $TP_2$.
- **Strong maximum principle for $T=\kappa_{n-1}(IK)^\circ$** [failed]. $T^2$ is order preserving, and John volume $\le|B^n|\le$ Löwner
volume, but this only reproduces $m\ge1$.
- **Radon sub-case via the Mellin symbol** [not pursued]. $\chi(\lambda)=(n-1)\frac{B(\frac{\lambda+1}2,\frac{n-2}2)}{B(\frac12,\frac{n-2}2)}-1$ has
the root $\lambda=2$ (the ellipse). The analogue of B T5.4 without $\lim b$ would need the other roots; not attempted.

## 8. Novelty

- Previous passes and paper v5 (`rem:odd`, `rem:oddcross`) contain no crossing-count lower bound for odd $n$. Paper `rem:oddcross`
shows only that the integer/half splitting fails.
- F1, F2 avoid that splitting by using the $TP_2$ property of the full kernel of order $\nu\ge1$ together with the endpoint zero
$\Psi(1)=0$. As far as I know, F2 is new. It is elementary, and it is a modest result.
- F3(d), F4, F6 and the parity rule are new in this repository for odd $n$. F3(a)–(c) repeat C Prop. 4.4 with its proof, which is
dimension-free for $n\ge5$.
- F1′ is a standard-type endpoint refinement of Karlin's theorem. I did not find this exact form, but similar endpoint arguments are
classical in total positivity (sign changes counted with an endpoint zero), so I do not claim novelty for F1′.
- N1, N2, N4, N5 are new evidence: for $n=5$, every known sign-level constraint is consistent with $m=2,3,5$. They explain why
C §5 and D §6 failed, and they rule out a purely sign-based odd analogue of C1.
- The exact one-sided form $\Psi=-W_K\tilde\phi-E$, $E\ge0$ (§6) is a direct combination of (1.2) with Lemma L. It is recorded
because it states precisely what a magnitude-based proof has to exploit. I do not claim it as a result.

## 9. Ledger

| Item | Statement | Status | Depends on |
|---|---|---|---|
| F1 | endpoint-zero lemma, $\nu\ge1$ | [proved] | — |
| F2 | odd $n\ge5$ (all $n\ge4$): $K\ne E_{R,Z}$ ⟹ $\ge2$ crossings per quadrant | [proved] | F1, C L1.2, C Cor. 4.1 transfer, Paper 95 L3.1 |
| F3 | end signs when $r_e\ne1$; parity; $m\ge3$ odd if finite | [proved] | B P2.1, C P4.4(a)(b) proof, C L1.1, D1(i), F2 |
| F4 | polar-normal accumulation ⟹ equatorial accumulation, $n\ge4$ | [proved] | §1(vii), D1 |
| F6 | end accumulation ⟹ $r_e=1$ and equatorial accumulation | [proved] | F3, F4, D1 |
| F1′ | endpoint VD of order $r$ | [proved given Karlin VD (cited)] | Karlin 1968 Ch. 5 Thm 3.1 |
| F5 | odd $n$: $m\ge\frac{n-1}2$ | [conditional on TP$_{k+1}$ of $(t-\tau)_+^{k-1/2}$] | F1′; for $n=5$ = F2 |
| N1 | $n=5$: $S^-(\phi)=S^-(I^{3/2}\phi)=2$, $\Psi(1)=0$, explicit | [numerical] | `robust_example.*` |
| N2 | 183/60000 such profiles also interlaced | [numerical] | `interlaced_search.*` |
| N2′ | random $m=3$ search: inconclusive (rare) | [numerical] | `interlaced_m3.*`, `m3_diag.*` |
| N3 | TP orders of truncated powers | [numerical] | `tp_minors.*` |
| N4 | LP: $m=2$; $m=3$ with F3 end signs; all sign constraints incl. D1 | [numerical] | `lp_feasibility.*` |
| N5 | LP, exact sign anti-alignment: $m=1$ infeasible, $m=3,5$ feasible | [numerical] | `lp_anti.txt` |
| NL | nonlocality of the odd inversion | [proved] (remark) | (1.2) |
| OF | exact identity $\Psi=-W_K\tilde\phi-E$, $0\le E\le c_0t^{\nu-1/2}\Lambda|h'|/h^2$ | [proved] | (1.2), Lemma L (paper `lem:sameangle`) |
| O$_5$ | finite crossings ⟹ ball, $n=5$ | open (missing lemma) | — |
| O$'_5$ | no interior accumulation; none at the equator when $r_e=1$ | open | F6 reduces the ends |
| §7 | lifting; $I^{1/2}\mathcal RI^{1/2}$; Funk∘Funk; max. principle | [failed] | — |

### Files in `code_F/` (all $<1$ MB)

| File | Content |
|---|---|
| `sign_model.py` | 3-piece $\phi$, $\nu=\frac32$: 0 configurations with $S^-(\phi)=S^-(\Psi)=1$, $\Psi(1)=0$ (prints only) |
| `sign_model_m2.py` | random piecewise-constant search with interlacing; 0 hits for $m=1,2$ (full support) (prints only) |
| `tp_minors.py` → `.txt` | N3 |
| `q_monotone.py` → `.txt` | non-monotonicity of $Q$ for $b=\frac12$; monotone for $b=\frac32$ |
| `smoothed_example.py` → `.txt` | non-robust early example (superseded) |
| `robust_example.py` → `.txt` | N1 |
| `interlaced_search.py` → `.txt` | N2 |
| `interlaced_m3.py` → `.txt` | N2′ (random $m=3$ search) |
| `m3_diag.py` → `.txt` | N2′ diagnostic: histogram of $S^-(\Psi)$; N1 plus a fourth bump |
| `lp_feasibility.py` → `lp_feasibility.txt`, `lp_anti.txt` | N4, N5 (`python3 lp_feasibility.py m s ntrials seed [anti]`) |
