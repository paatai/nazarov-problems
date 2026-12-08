# Constructor B (second pass) — N078: huge deviations at polynomial scales ($t\gg r^3$)

Mechanisms. (Lower bound for the probability) the overcrowding event "one Taylor coefficient of the GEF recentred at a maximum
point of $\pm h$ dominates all others on two circles", plus Rouché's theorem; (upper bound for the probability) reduction to the
number of zeros in a disc, and a self-contained proof of the overcrowding upper bound (Jensen's formula, Poisson–Jensen, Parseval,
Cauchy estimates), uniform in the ratio $L=m/\rho^2\to\infty$. Notation follows `paper/gef-deviations/main.tex`.

Status: **complete** (2026-12-08). Tags in the claims ledger, §8. Here [proved] means that a complete proof is written in this file;
under ROLES.md it is not "verified" until a hostile audit and a blind reconstruction have been done.

**Results.** For real continuous compactly supported $h\not\equiv0$ (in particular real $h\in C^2_0$), with $M_+=\max h$, $M_-=\max(-h)$:
- Theorem B1: $\log\mathbb P\{\pm\bar n(r,h)>\lambda\}=-(1+o(1))(\lambda/M_\pm)^2\log(\sqrt\lambda/r)$ as $\lambda/r^2\to\infty$, uniformly in
  $r\ge1$, if $M_\pm>0$ (this is the optional uniform version). If $M_\pm=0$, the probability is $0$ once $\lambda\ge\frac{r^2}\pi\|h\|_1$.
  [proved]
- Corollary B2 (the target statement, $\lambda=\tau r^\beta$, $\beta>2$): exponent $-(\frac\beta2-1)(\tau/M_\pm)^2r^{2\beta}\log r\,(1+o(1))$. [proved]
- Corollary B3 ($t=cr^3$): $r^{-4}(-\log\mathbb P)$ has liminf and limsup $\sim\frac{c^2}{2M_\pm^2}\log c$ as $c\to\infty$. [proved]
- Theorem B4 ($h\in C^2_0$): relative error $O(\log\log(\lambda/r^2)/\log(\lambda/r^2))$. [proved]
- The upper bound for the probability does not use Krishnapur's Theorem 3, whose upper half is not proved in its arXiv text: Lemma U is a
  complete proof, with explicit constants. [proved]

## 0. Step 0: openness re-check (2026-12-08)

- arXiv API, sorted by submission date: `abs:"Gaussian entire function"` (newest item 2610.23697, 2026-10-16, v2 2026-11-01:
  higher-order sum rules for GEF zero correlations — unrelated); `abs:"smooth linear statistics"` (newest relevant item the same
  2610.23697; the others are Coulomb gases, Riesz gases, perturbed lattices); `abs:overcrowding AND abs:zeros` (newest relevant
  2209.05854, hyperbolic GAFs, 2022; 2303.14808, real stationary processes); `cat:math.PR AND abs:zeros AND abs:Gaussian AND
  abs:deviations` (nothing on GEF zeros after 2026-12-06); `abs:"huge deviations"` (nothing relevant).
- Two web searches (overcrowding / huge deviations of smooth linear statistics of GEF zeros, 2026): only the known sources
  (Krishnapur 2006, Tsirelson 2019, Ghosh–Nishry 2018/2019, Nazarov–Sodin 2010) and 2610.23697.
- **Verdict: still open; nothing newer than 2026-12-06 found.** Proceed.
- Krishnapur, J. Stat. Phys. 124 (2006), arXiv:math/0510588 (only version v1, 2005-10-27), downloaded to `/tmp` only. Theorem 3
  ("Fix $\alpha>2$. Then $\mathbb P[n(r)\ge r^2+\gamma r^\alpha]=e^{-(\frac\alpha2-1)\gamma^2r^{2\alpha}\log r(1+o(1))}$") is proved
  there only on one side: the **lower bound** for the probability is proved (coefficient-domination event + Rouché on one circle);
  for the **upper bound** the text says "We omit the proof of the upper bound, as it follows the same lines as that of Theorem 1 [the
  fixed-radius overcrowding theorem, whose constant depends on the radius] and we have already seen such arguments again in the proof of
  Theorem 2" (line 778 of the TeX source). The journal version was not accessible here [not verified]. Therefore §4 below proves the needed
  upper bound in full (Lemma U), so that nothing below depends on an omitted proof.
- Not re-attacked (as instructed): the paper's Problem "Small $\kappa$" is answered by Corollary `cor:kappa` of
  `paper/tsirelson-moderate/main.tex` (lines 135–143 statement, 649–675 proof): $c'_\pm(\kappa)\sim C'_\pm(\kappa)\sim
  \kappa^2/(2\sigma^2\|\Delta h\|_{L^2}^2)$ as $\kappa\to0$. Recorded in the ledger only.

## 1. Normalisation and statements

**Normalisation (checked in `paper/gef-deviations/main.tex`, lines 57, 75–77, 242 and 263).** $F(z)=\sum_{n\ge0}\zeta_nz^n/\sqrt{n!}$
with i.i.d. standard complex Gaussian $\zeta_n$ (density $\pi^{-1}e^{-|w|^2}$), zero set $\mathcal Z$ counted with multiplicity,
$$n(r,h)=\sum_{a\in\mathcal Z}h(a/r),\qquad \mathbb E\,n(r,h)=\frac{r^2}{\pi}\int_{\mathbb C}h\,dm,\qquad
\bar n(r,h)=n(r,h)-\frac{r^2}{\pi}\int_{\mathbb C}h\,dm .$$
The paper writes $P_\pm(r,\lambda)=\mathbb P\{\pm\bar n(r,h)>\lambda\}$ and $\mathbb P\{\pm r\,\bar n(r,h)>t\}=P_\pm(r,t/r)$.
The statement to attack, $\mathbb P\{\pm\bar n(r,h)>\tau r^\beta\}$, is $P_\pm(r,\tau r^\beta)$, i.e. $t=\tau r^{1+\beta}$; $\beta>2$
is exactly $t\gg r^3$ ($\lambda\gg r^2$), the regime of Remark `rem:krishnapur` (which uses $\lambda=r^\beta$) and of the second
half of Problem "Macroscopic and larger deviations". Write $n(\rho)=\#(\mathcal Z\cap D(0,\rho))$ (open disc, multiplicity).

**Standing assumptions.** $h:\mathbb C\to\mathbb R$ is continuous with compact support and $h\not\equiv0$ (every real
$h\in C^2_0(\mathbb C)$, $h\not\equiv0$, qualifies; no derivative of $h$ is used). $M_+=\max h\ge0$, $M_-=\max(-h)\ge0$,
$\max(M_+,M_-)=\|h\|_\infty>0$, $\|h\|_1=\int|h|\,dm$, and $R_0\ge1$ is fixed with $\operatorname{supp}h\subset D(0,R_0)$.

**Theorem B1 (huge deviations, uniform).** (a) If $M_+>0$, then
$$\log\mathbb P\{\bar n(r,h)>\lambda\}=-(1+o(1))\Bigl(\frac{\lambda}{M_+}\Bigr)^2\log\frac{\sqrt\lambda}{r}\qquad\text{as }\lambda/r^2\to\infty,\ \text{uniformly in }r\ge1:$$
for every $\eta\in(0,\frac13)$ there is $Q_0=Q_0(h,\eta)<\infty$ such that
$1-3\eta\le-\log\mathbb P\{\bar n(r,h)>\lambda\}\big/\bigl[(\lambda/M_+)^2\log(\sqrt\lambda/r)\bigr]\le1+3\eta$ for all $r\ge1$ and
$\lambda\ge Q_0r^2$. (This contains both $r\to\infty$ with $\lambda/r^2\to\infty$, and $r\ge1$ fixed with $\lambda\to\infty$.)
(b) If $M_+=0$, then $\mathbb P\{\bar n(r,h)>\lambda\}=0$ for all $r>0$ and $\lambda\ge\frac{r^2}\pi\|h\|_1$.
(c) The same holds for $-\bar n(r,h)$ with $M_-$ in place of $M_+$; and, uniformly in $r\ge1$ as $\lambda/r^2\to\infty$,
$\log\mathbb P\{|\bar n(r,h)|>\lambda\}=-(1+o(1))(\lambda/\|h\|_\infty)^2\log(\sqrt\lambda/r)$.

**Theorem B4 (rate of convergence for $h\in C^2_0$).** If $h\in C^2_0(\mathbb C)$ is real and $M_\pm>0$, there are $C_h,Q_h<\infty$ such that
for all $r\ge1$ and $\lambda\ge Q_hr^2$, with $Q=\lambda/r^2$,
$$\Bigl|\frac{-\log\mathbb P\{\pm\bar n(r,h)>\lambda\}}{(\lambda/M_\pm)^2\log(\sqrt\lambda/r)}-1\Bigr|\le C_h\,\frac{\log\log Q}{\log Q}.$$

**Corollary B2 (the statement of the task).** Fix $\beta>2$, $\tau>0$. If $M_\pm>0$, then as $r\to\infty$
$$\log\mathbb P\{\pm\bar n(r,h)>\tau r^\beta\}=-\Bigl(\frac\beta2-1\Bigr)\Bigl(\frac\tau{M_\pm}\Bigr)^2r^{2\beta}\log r\,(1+o(1));$$
if $M_\pm=0$, the probability vanishes as soon as $\tau r^{\beta-2}\ge\|h\|_1/\pi$. In $t$-units: $\log\mathbb P\{\pm r\,\bar n(r,h)>t\}=-(\frac\beta2-1)(\tau/M_\pm)^2r^{2\beta}\log r\,(1+o(1))$ for $t=\tau r^{1+\beta}$.

**Corollary B3 ($t=cr^3$ with large $c$).** Assume $M_\pm>0$ and put
$c^{(3)}_\pm(c)=\liminf_{r\to\infty}r^{-4}\bigl(-\log\mathbb P\{\pm\bar n(r,h)>cr^2\}\bigr)$, $C^{(3)}_\pm(c)=\limsup_{r\to\infty}(\cdots)$.
Then $0<c^{(3)}_\pm(c)\le C^{(3)}_\pm(c)<\infty$ for every $c>0$, and
$$c^{(3)}_\pm(c)\sim C^{(3)}_\pm(c)\sim\frac{c^2}{2M_\pm^2}\log c\qquad(c\to\infty).$$
(The positivity of $c^{(3)}_\pm$ for small $c$ uses the paper's Corollary `cor:sharp`, hence $h\in C^2_0$; everything else is proved
below, for continuous $h$.)

In $t$-units ($\lambda=t/r$, $\lambda/r^2=t/r^3$, $\log(\sqrt\lambda/r)=\frac12\log(t/r^3)$), Theorem B1 reads
$$\log\mathbb P\{\pm r\,\bar n(r,h)>t\}=-(1+o(1))\,\frac{t^2}{2M_\pm^2r^2}\,\log\frac t{r^3}\qquad(t/r^3\to\infty,\ \text{uniformly in }r\ge1).$$

## 2. Tools used (standard facts; exact hypotheses)

- (T1) Translation invariance — the paper's Lemma `lem:gef`(b) (proved there): for $z_0\in\mathbb C$, $F_{z_0}(z)=F(z+z_0)e^{-z\bar z_0-|z_0|^2/2}$
  has the same distribution as $F$ as a random entire function. Since $f\mapsto(f^{(n)}(0)/n!)_{n\ge0}$ is continuous for locally uniform
  convergence, the coefficients $\xi_n=\sqrt{n!}\,F_{z_0}^{(n)}(0)/n!$ are i.i.d. standard complex Gaussian and
  $F_{z_0}(z)=\sum_n\xi_nz^n/\sqrt{n!}$. The exponential factor never vanishes, so the zeros of $F_{z_0}$ are $\mathcal Z-z_0$ with the same
  multiplicities.
- (T2) Rouché: $f,g$ holomorphic on a neighbourhood of $\bar D(0,t)$ with $|f-g|<|g|$ on $|z|=t$ have the same number of zeros in $D(0,t)$,
  counted with multiplicity (e.g. Rudin, *Real and Complex Analysis*, Ch. 10).
- (T3) Jensen: $f$ holomorphic on a neighbourhood of $\bar D(0,s)$, $f(0)\ne0$, no zeros on $|z|=s$. Then
  $\frac1{2\pi}\int_0^{2\pi}\log|f(se^{i\theta})|\,d\theta=\log|f(0)|+\sum_{f(a)=0,\,|a|<s}\log\frac s{|a|}=\log|f(0)|+\int_0^s n_f(u)\frac{du}u$.
  (e.g. Rudin, *Real and Complex Analysis*, Ch. 15; the second form uses $\log\frac s{|a|}=\int_{|a|}^s\frac{du}u$.)
  Consequently, for $0<\rho<R$ with no zeros on either circle, $I(R)-I(\rho)=\int_\rho^Rn_f(u)\,du/u$.
- (T4) Poisson–Jensen inequality: $f$ holomorphic on a neighbourhood of $\bar D(0,\rho)$ with no zeros on $|z|=\rho$, and $|w|<\rho$. Then
  $\log|f(w)|\le\frac1{2\pi}\int_0^{2\pi}P_\rho(w,\theta)\log|f(\rho e^{i\theta})|\,d\theta$, with
  $P_\rho(w,\theta)=\frac{\rho^2-|w|^2}{|\rho e^{i\theta}-w|^2}$. This is the Poisson–Jensen formula (Hayman, *Meromorphic Functions*, Thm 1.1)
  with the Blaschke terms $\log\bigl|\rho(w-a)/(\rho^2-\bar aw)\bigr|\le0$ dropped; it is trivial if $f(w)=0$. For $|w|=\varepsilon\rho$:
  $B_\varepsilon:=\frac{1-\varepsilon}{1+\varepsilon}\le P_\rho(w,\theta)\le A_\varepsilon:=\frac{1+\varepsilon}{1-\varepsilon}$.
- (T5) Cauchy's estimate: $|f^{(n)}(0)|/n!\le s^{-n}\max_{|z|=s}|f(z)|$ for $f$ entire and $s>0$. (T6) Parseval:
  $\frac1{2\pi}\int_0^{2\pi}|f(se^{i\theta})|^2d\theta=\sum_n|c_n|^2s^{2n}$ for $f=\sum c_nz^n$ entire.
- (T7) For a standard complex Gaussian $\zeta$, $|\zeta|^2$ is exponential with mean $1$: $\mathbb P(|\zeta|\le y)=1-e^{-y^2}\le y^2$ for
  all $y\ge0$, $\ge y^2/2$ for $0\le y\le1$ (since $1-e^{-x}\ge x-x^2/2\ge x/2$ on $[0,1]$), and $\mathbb P(|\zeta|\ge a)=e^{-a^2}$.
- (T8) Almost surely $F\not\equiv0$ and $F(0)=\zeta_0\ne0$, and for a fixed circle $C$, $\mathbb P(\mathcal Z\cap C\ne\emptyset)=0$, because
  $\mathbb E\,\#(\mathcal Z\cap B)=m(B)/\pi$ for Borel $B$ (first intensity of the zeros; Hough–Krishnapur–Peres–Virág, *Zeros of Gaussian
  Analytic Functions and Determinantal Point Processes*, §2.4). So (T3), (T4) apply a.s. on any two fixed circles.
- (S) Elementary sums: since $x\log x$ is increasing on $[1,\infty)$, $k\log k\le\int_k^{k+1}x\log x\,dx$, hence
  $\sum_{k=1}^mk\log k\le\frac{(m+1)^2}2\log(m+1)-\frac{(m+1)^2}4+\frac14$; and $\log n!\le n\log n$ gives
  $\sum_{n=0}^{m-1}\log n!\le\int_1^mx\log x\,dx=\frac{m^2}2\log m-\frac{m^2}4+\frac14$. [proved; spot-checked for $m\le2\cdot10^4$ in
  `code_B/checks_out.txt`, item (1)]

## 3. The lower bound for the probability

Throughout this section $\Phi(z)=\sum_{n\ge0}\xi_nz^n/\sqrt{n!}$ with i.i.d. standard complex Gaussian $\xi_n$, and $e_n(z)=z^n/\sqrt{n!}$.

**Lemma R (two-circle domination).** Let $0<t_1\le t_2$ and let $m\ge\max(80,144t_2^2)$ be an integer. Let $E_m$ be the event
(i) $|\xi_m|\ge1$; (ii) $|\xi_n|\le y_n:=\frac1{3m}t_1^{m-n}\sqrt{n!/m!}$ for $0\le n<m$; (iii) $|\xi_{m+j}|\le j+1$ for all $j\ge1$. Then
(a) on $E_m$, $\Phi$ has exactly $m$ zeros in $D(0,t_1)$ (with multiplicity) and no zeros in $\{t_1\le|z|\le t_2\}$;
(b) $\mathbb P(E_m)\ge\exp\bigl(-m^2\log(\sqrt m/t_1)-m\log_+(1/t_1)\bigr)$. [proved]

*Proof.* (a) Fix $t\in[t_1,t_2]$ and $|z|=t$. By (ii) and $t_1^{m-n}\le t^{m-n}$,
$\sum_{n<m}|\xi_n||e_n(z)|\le\frac1{3m}\sum_{n<m}t_1^{m-n}t^n/\sqrt{m!}\le\frac13\,t^m/\sqrt{m!}$. By (iii) and $(m+j)!/m!\ge m^j$,
$\sum_{j\ge1}|\xi_{m+j}||e_{m+j}(z)|\le\frac{t^m}{\sqrt{m!}}\sum_{j\ge1}(j+1)q^j$ with $q=t/\sqrt m\le t_2/\sqrt m\le\frac1{12}$, and
$\sum_{j\ge1}(j+1)q^j=(1-q)^{-2}-1$ is increasing in $q$, equal to $\frac{23}{121}$ at $q=\frac1{12}$. Hence, by (i),
$$|\Phi(z)-\xi_me_m(z)|\le\Bigl(\frac13+\frac{23}{121}\Bigr)\frac{t^m}{\sqrt{m!}}<\frac{t^m}{\sqrt{m!}}\le|\xi_me_m(z)|\qquad(|z|=t).$$
So $|\Phi(z)|>0$ whenever $t_1\le|z|\le t_2$, and by (T2) on $|z|=t_1$, $\Phi$ has as many zeros in $D(0,t_1)$ as $\xi_mz^m/\sqrt{m!}$, i.e. $m$.

(b) First, $y_n\le\frac1{3m}<1$. Indeed $y_n^2=\frac1{9m^2}\prod_{k=n+1}^m\frac{T}{k}$ with $T=t_1^2$. If $T<1$ every factor is $<1$. If
$T\ge1$ and $n\ge2T$, every factor is $\le\frac12$. If $T\ge1$ and $n<2T$, the factors with $k<T$ have product
$\le\prod_{1\le k<T}\frac Tk\le e^T$, those with $T\le k<2T$ are $\le1$, and the at least $m-2T$ factors with $2T\le k\le m$ are $\le\frac12$.
So the product is $\le e^T2^{-(m-2T)}\le1$, because $m\ge144t_2^2\ge144T\ge(2+1/\log2)T$.

By independence, (T7) and $y_n\le1$: $\mathbb P(\text{i})=e^{-1}$;
$\mathbb P(\text{iii})=\prod_{j\ge1}(1-e^{-(j+1)^2})\ge1-\sum_{j\ge2}e^{-j^2}\ge0.98$ (numerically $0.98156$); and
$$\log\prod_{n<m}\mathbb P(|\xi_n|\le y_n)\ge\sum_{n<m}\log\frac{y_n^2}2=-m\log(18m^2)+2\log t_1\sum_{n<m}(m-n)-\sum_{n<m}\log\frac{m!}{n!}
=-m\log(18m^2)+m(m+1)\log t_1-\sum_{k=1}^mk\log k,$$
because $\log k$ occurs in $\log(m!/n!)$ exactly for the $k$ values $n=0,\dots,k-1$. With (S), $\log(m+1)-\log m\le\frac1m$ and
$\frac{(m+1)^2-1}4=\frac{m^2}4+\frac m2$:
$$\log\mathbb P(E_m)\ge-\frac{m^2}2\log m+m(m+1)\log t_1+g(m),\qquad g(m):=\frac{m^2}4-\Bigl(m+\frac12\Bigr)\log(m+1)-m\log(18m^2)-(1-\log0.98).$$
Since $-\frac{m^2}2\log m+m(m+1)\log t_1=-m^2\log(\sqrt m/t_1)+m\log t_1\ge-m^2\log(\sqrt m/t_1)-m\log_+(1/t_1)$, it remains to show
$g(m)\ge0$ for $m\ge80$. Using $(m+\frac12)\log(m+1)\le(m+\frac12)\log m+1.01$, $\log18\le2.891$ and $1-\log0.98\le1.021$:
$g(m)\ge\varphi(m):=\frac{m^2}4-(3m+\frac12)\log m-2.891m-2.031$. Here $\varphi''(m)=\frac12-\frac3m+\frac1{2m^2}>0$ for $m\ge6$, so $\varphi'$ is
increasing, and $\varphi'(80)=40-3\log80-3-\frac1{160}-2.891>20$; hence $\varphi$ is increasing on $[80,\infty)$ and
$\varphi(80)=1600-240.5\log80-231.28-2.031>312>0$. $\square$
(Numerically, $g(m)<0$ exactly for $m\le61$; $g(80)=312.87$: `code_B/checks_out.txt`, item (2) [numerical].)

**Proposition L (lower bound for the probability).** Assume $M_+>0$; fix $x_0$ with $h(x_0)=M_+$, put $K=2R_0$ (so
$\operatorname{supp}h\subset D(x_0,K)$, as $|x_0|<R_0$), and for $\delta\in(0,1]$ put $\omega(\delta)=M_+-\min_{\bar D(x_0,\delta)}h$ (so
$\omega(\delta)\downarrow0$ as $\delta\downarrow0$, by continuity). Let $\delta\in(0,1]$ with $\omega(\delta)<M_+$, $r>0$, $\lambda\ge0$, and
$$m:=\Bigl\lfloor\frac{\lambda+\frac{r^2}\pi\|h\|_1}{M_+-\omega(\delta)}\Bigr\rfloor+1 .$$
If $m\ge\max(80,576R_0^2r^2)$, then $\mathbb P\{\bar n(r,h)>\lambda\}\ge\exp\bigl(-m^2\log\frac{\sqrt m}{\delta r}-m\log_+\frac1{\delta r}\bigr)$. [proved]

*Proof.* Let $z_0=rx_0$ and $\Phi=F_{z_0}$, with coefficients $\xi_n$ as in (T1). Apply Lemma R with $t_1=\delta r\le t_2=Kr$; its hypothesis
is $m\ge\max(80,144K^2r^2)=\max(80,576R_0^2r^2)$. On $E_m$, by (T1), $F$ has exactly $m$ zeros $a$ with $|a-z_0|<\delta r$, and none with
$\delta r\le|a-z_0|\le Kr$. For the former, $a/r\in D(x_0,\delta)$, so $h(a/r)\ge M_+-\omega(\delta)$; for every other zero, $|a/r-x_0|>K$,
so $h(a/r)=0$. Hence, on $E_m$,
$$n(r,h)\ge m\,(M_+-\omega(\delta))>\lambda+\frac{r^2}\pi\|h\|_1\ge\lambda+\frac{r^2}\pi\int h\,dm,$$
that is, $\bar n(r,h)>\lambda$. Lemma R(b) gives the bound. $\square$

*The centring term.* It enters only through $m$: the event must make $n(r,h)$ exceed $\lambda+\frac{r^2}\pi\int h\,dm$, and
$\frac{r^2}\pi|\int h\,dm|\le\frac{r^2}\pi\|h\|_1=o(\lambda)$ when $\lambda/r^2\to\infty$. It is used with the crude bound
$\int h\le\|h\|_1$ on the lower-bound side and $\int h\ge-\|h\|_1$ on the upper-bound side (§4), which is harmless at this precision.

## 4. The upper bound for the probability

**Reduction to a disc count (one-sided, with $M_+$).** Every term of $n(r,h)=\sum_{a\in\mathcal Z}h(a/r)$ vanishes unless $|a|<R_0r$, and is
$\le M_+$. Hence $n(r,h)\le M_+\,n(R_0r)$, and since $\int h\,dm\ge-\|h\|_1$,
$$\{\bar n(r,h)>\lambda\}\subset\Bigl\{M_+\,n(R_0r)>\lambda-\frac{r^2}\pi\|h\|_1\Bigr\}. \tag{4.1}$$
If $M_+=0$, then $n(r,h)\le0$, so $\bar n(r,h)\le\frac{r^2}\pi\int(-h)\,dm=\frac{r^2}\pi\|h\|_1$, which is Theorem B1(b) [proved]. If $M_+>0$
and $\lambda>\frac{r^2}\pi\|h\|_1$, (4.1) gives $\mathbb P\{\bar n(r,h)>\lambda\}\le\mathbb P\{n(R_0r)\ge m\}$ with
$m=\lceil(\lambda-\frac{r^2}\pi\|h\|_1)/M_+\rceil$ (an integer exceeding $y$ is $\ge\lceil y\rceil$). [proved]

**What Krishnapur's statement gives, and why it is not used.** Krishnapur's Theorem 3 (verbatim: "Fix $\alpha>2$. Then
$\mathbb P[n(r)\ge r^2+\gamma r^\alpha]=e^{-(\frac\alpha2-1)\gamma^2r^{2\alpha}\log r(1+o(1))}$") with $\rho=R_0r$, $\alpha=\beta$ and any
$\gamma<\tau/(M_+R_0^\beta)$ gives, through (4.1) with $\lambda=\tau r^\beta$ (then $m\ge\rho^2+\gamma\rho^\beta$ for large $r$, because
$m\ge(\tau/M_+)r^\beta(1-o(1))$), the bound $-\log\mathbb P\{\bar n>\tau r^\beta\}\ge(\frac\beta2-1)\gamma^2R_0^{2\beta}r^{2\beta}\log r\,(1+o(1))$;
letting $\gamma\uparrow\tau/(M_+R_0^\beta)$ gives the upper half of Corollary B2. So his *statement* allows $\|h\|_\infty$ to be replaced by
$M_\pm$: the reduction (4.1) is one-sided and loses nothing. [proved, conditional on the upper half of his Theorem 3] But the upper half
of his Theorem 3 is not proved in the arXiv text (§0), so we prove it below: Lemma U is uniform in $L=m/\rho^2\to\infty$, and it also covers
$\lambda=cr^2$ and fixed $r$.

Notation for this section: $I(s)=\frac1{2\pi}\int_0^{2\pi}\log|F(se^{i\theta})|\,d\theta$,
$I_+(s)=\frac1{2\pi}\int_0^{2\pi}\log_+|F(se^{i\theta})|\,d\theta$, $M(s)=\max_{|z|=s}|F(z)|$.

**Lemma U (overcrowding, upper bound).** Let $\rho\ge1$, $\varepsilon\in(0,\frac12]$, and let $m\ge2$ be an integer with $L:=m/\rho^2\ge e$. Then
$$\mathbb P\{n(\rho)\ge m\}\le1.582\,e^{-4m^2\log L}+e^{\Psi},\qquad
\Psi:=-\Bigl(\frac12-2\varepsilon\Bigr)m^2\log L+m^2\Bigl(\frac34+\log\frac1\varepsilon+2\varepsilon\Bigr)+9.5\,m\log m+4.83\,m+\frac14 .$$
[proved]

*Proof.* Step 1 (good event). Let $\Lambda=4m^2\log L$ and $G=\{|\zeta_n|^2\le\Lambda+n\ \forall n\ge0\}$. By (T7),
$\mathbb P(G^c)\le\sum_{n\ge0}e^{-\Lambda-n}=e^{-\Lambda}/(1-e^{-1})\le1.582\,e^{-\Lambda}$. On $G$, for $s>0$,
$\sum_n|\zeta_n|^2s^{2n}/n!\le\sum_n(\Lambda+n)s^{2n}/n!=(\Lambda+s^2)e^{s^2}$. By (T6) and concavity of $\log$,
$I(s)=\frac12\cdot\frac1{2\pi}\int\log|F|^2\le\frac12\log\frac1{2\pi}\int|F|^2$, and since $\log_+x\le\frac12\log(1+x^2)$,
$I_+(s)\le\frac12\log\bigl(1+\frac1{2\pi}\int|F|^2\bigr)$. Hence, on $G$,
$$I(s)\le\frac{s^2}2+\frac12\log(\Lambda+s^2),\qquad I_+(s)\le\frac{s^2}2+\frac12\log(1+\Lambda+s^2). \tag{4.2}$$

Step 2 (Jensen). Put $R=\sqrt m$; then $R>\rho$ since $L>1$. By (T8), a.s. $F(0)\ne0$ and $F$ has no zeros on $|z|=\rho$ or $|z|=R$, so by
(T3), on $\{n(\rho)\ge m\}$ (where $n(u)\ge m$ for $u\ge\rho$), $I(R)-I(\rho)=\int_\rho^Rn(u)\,du/u\ge m\log\frac R\rho=\frac m2\log L$. With
(4.2) at $s=R$: on $G\cap\{n(\rho)\ge m\}$,
$$I(\rho)\le\frac m2+\frac12\log(\Lambda+m)-\frac m2\log L .$$

Step 3 (Poisson–Jensen at radius $\varepsilon\rho$). For $|w|=\varepsilon\rho$, (T4) and $B_\varepsilon\le P_\rho\le A_\varepsilon$ give
$\log|F(w)|\le A_\varepsilon I_+(\rho)-B_\varepsilon(I_+(\rho)-I(\rho))=B_\varepsilon I(\rho)+(A_\varepsilon-B_\varepsilon)I_+(\rho)$ (split
$\log=\log_+-\log_-$; $I_+-I=\frac1{2\pi}\int\log_-|F|\ge0$). As $B_\varepsilon>0$ and $A_\varepsilon-B_\varepsilon>0$, Step 2 and (4.2) at $s=\rho$
give, on $G\cap\{n(\rho)\ge m\}$, $\log M(\varepsilon\rho)\le-x$ with the deterministic number
$$x:=B_\varepsilon\Bigl[\frac m2\log L-\frac m2-\frac12\log(\Lambda+m)\Bigr]-(A_\varepsilon-B_\varepsilon)\Bigl[\frac{\rho^2}2+\frac12\log(1+\Lambda+\rho^2)\Bigr].$$

Step 4 (small ball). By (T5) at $s=\varepsilon\rho$, on $G\cap\{n(\rho)\ge m\}$ we have $|\zeta_n|^2\le c_n:=n!\,e^{-2x}(\varepsilon\rho)^{-2n}$ for
$0\le n<m$. By independence and (T7) ($\mathbb P(|\zeta|^2\le c)\le c$ for all $c\ge0$),
$\mathbb P(G\cap\{n(\rho)\ge m\})\le\prod_{n<m}c_n=e^{\Psi_0}$ with
$\Psi_0=-2mx+\sum_{n<m}\log n!-m(m-1)\log(\varepsilon\rho)$.

Step 5 (bookkeeping). Expand $-2mx$ and use (S), $\frac{m^2}2\log m=\frac{m^2}2\log L+m^2\log\rho$ and
$-m(m-1)\log(\varepsilon\rho)=m(m-1)\log\frac1\varepsilon-m^2\log\rho+m\log\rho$:
$$\Psi_0\le-\Bigl(B_\varepsilon-\frac12\Bigr)m^2\log L+\Bigl(B_\varepsilon-\frac14\Bigr)m^2+m(m-1)\log\frac1\varepsilon+m\log\rho+\frac14
+B_\varepsilon m\log(\Lambda+m)+(A_\varepsilon-B_\varepsilon)\bigl[m\rho^2+m\log(1+\Lambda+\rho^2)\bigr].$$
Now: $B_\varepsilon\ge1-2\varepsilon$ (as $1-\varepsilon\ge(1-2\varepsilon)(1+\varepsilon)$) and $\log L\ge1$, so the first term is
$\le-(\frac12-2\varepsilon)m^2\log L$; $B_\varepsilon-\frac14\le\frac34$; $m(m-1)\log\frac1\varepsilon\le m^2\log\frac1\varepsilon$;
$m\log\rho=\frac m2\log\frac mL\le\frac m2\log m$; $A_\varepsilon-B_\varepsilon=\frac{4\varepsilon}{1-\varepsilon^2}\le\frac{16\varepsilon}3$, so
$(A_\varepsilon-B_\varepsilon)m\rho^2=(A_\varepsilon-B_\varepsilon)m^2/L\le\frac{16}{3e}\varepsilon m^2\le2\varepsilon m^2$; and, since $\rho^2\le m$,
both logarithms are $\le\log(1+\Lambda+m)$, so the last two log-terms total at most $A_\varepsilon m\log(1+\Lambda+m)\le3m\log(5m^3)
\le9m\log m+4.83m$, where $1+\Lambda+m\le5m^3$ because $\Lambda=4m^2\log L\le4m^2\log m<4m^3$ ($L\le m$ as $\rho\ge1$) and
$1+m\le m^3$ ($m\ge2$), and $3\log5<4.83$. Adding up, $\Psi_0\le\Psi$. Finally
$\mathbb P\{n(\rho)\ge m\}\le\mathbb P(G^c)+\mathbb P(G\cap\{n(\rho)\ge m\})\le1.582e^{-\Lambda}+e^{\Psi}$. $\square$

Why the constant is sharp: the Jensen step (Step 2) puts a deficit $\frac m2\log L$ on $I(\rho)$; Poisson–Jensen moves it to radius
$\varepsilon\rho$ at a cost $O(\varepsilon)$; the small-ball step multiplies it by $2m$; and $\sum_{n<m}\log n!-m(m-1)\log\rho$ gives back
$\frac{m^2}2\log L+O(m^2)$. Net: $-m^2\log L+\frac{m^2}2\log L=-\frac{m^2}2\log L$, matching Lemma R
($m^2\log(\sqrt m/t_1)=\frac{m^2}2\log(m/t_1^2)$).

**Corollary U′.** For $\eta\in(0,\frac13)$ let $L_\eta\ge e$ be the least $L\ge e$ with
$$\frac{1+\log(8/\eta)}{\log L}+\frac{14.33}L+\frac{0.95}{L^2}\le\frac{3\eta}4$$
(the left side decreases in $L$). If $\rho\ge1$, $m\ge2$ is an integer and $L=m/\rho^2\ge L_\eta$, then
$\mathbb P\{n(\rho)\ge m\}\le\exp(-(\frac12-\eta)m^2\log L)$. [proved]

*Proof.* Take $\varepsilon=\eta/8$ in Lemma U. It suffices that each of the two terms is at most $\frac12e^{-(1/2-\eta)m^2\log L}$. For the
first: $\log(2\cdot1.582)<14\le(\frac72+\eta)m^2\log L$. For the second we need
$m^2(\frac34+\log\frac8\eta+\frac\eta4)+9.5m\log m+4.83m+\frac14+\log2\le\frac{3\eta}4m^2\log L$. Divide by $m^2\log L$; since $m=L\rho^2\ge L\ge e$
and $(\log x)/x$ decreases on $[e,\infty)$, $\frac{\log m}{m\log L}\le\frac1L$, $\frac1{m\log L}\le\frac1L$,
$\frac{1/4+\log2}{m^2\log L}\le\frac{0.95}{L^2}$; and $\frac34+\frac\eta4\le1$. So the defining inequality of $L_\eta$ suffices. $\square$

Values: $\log L_{0.3}\approx19.0$, $\log L_{0.1}\approx71.8$, $\log L_{0.01}\approx1025$ (`code_B/checks_out.txt`, item (6)) [numerical].
The thresholds are huge because the corrections are of relative size $\log(1/\eta)/\log L$: the convergence in Theorem B1 is logarithmic
in $\lambda/r^2$ (Theorem B4 quantifies it).

## 5. Proofs of the theorems

Throughout, $Q:=\lambda/r^2$ and $D:=(\lambda/M_+)^2\log(\sqrt\lambda/r)=\frac12(\lambda/M_+)^2\log Q$. Statements for $-\bar n$ follow by applying
those for $\bar n$ to $-h$ ($\bar n(r,-h)=-\bar n(r,h)$, $M_+(-h)=M_-(h)$, same $\|h\|_1$ and $R_0$).

**Proof of Theorem B1(a).** Fix $\eta\in(0,\frac13)$.

*Upper bound for the probability.* Let $r\ge1$ and $Q\ge Q_1:=\max(e,\,2\|h\|_1/\pi,\,2M_+R_0^2L_\eta)$. Then
$\frac{r^2}\pi\|h\|_1=\lambda\|h\|_1/(\pi Q)\le\lambda/2$, so (4.1) applies with $\rho=R_0r\ge1$ and
$m=\lceil(\lambda-\frac{r^2}\pi\|h\|_1)/M_+\rceil\ge\frac\lambda{M_+}(1-\frac{\|h\|_1}{\pi Q})\ge\frac\lambda{2M_+}$. Hence
$L=m/\rho^2\ge Q/(2M_+R_0^2)\ge L_\eta\ge e$ and $m\ge L\ge e$, so Corollary U′ gives
$-\log\mathbb P\{\bar n(r,h)>\lambda\}\ge(\frac12-\eta)m^2\log L$. Since $\log L\ge\log Q-\log_+(2M_+R_0^2)$ and $\log Q\ge1$,
$$-\log\mathbb P\{\bar n(r,h)>\lambda\}\ge(1-2\eta)\Bigl(1-\frac{\|h\|_1}{\pi Q}\Bigr)^2\Bigl(1-\frac{\log_+(2M_+R_0^2)}{\log Q}\Bigr)D .$$
Choose $Q_2\ge Q_1$ such that the product of the last two factors is $\ge1-\eta$ for $Q\ge Q_2$. Then $-\log\mathbb P\ge(1-2\eta)(1-\eta)D\ge(1-3\eta)D$.

*Lower bound for the probability.* By continuity of $h$ at $x_0$ choose $\delta\in(0,1]$ with $\omega(\delta)\le\eta M_+/4$. Then
$(M_+/(M_+-\omega(\delta)))^2\le(1-\eta/4)^{-2}\le1+\eta$, because $(1+\eta)(1-\frac\eta4)^2-1=\frac\eta2-\frac{7\eta^2}{16}+\frac{\eta^3}{16}>0$ for
$0<\eta<\frac87$. Let $r\ge1$ and $Q\ge Q_3:=\max(e,\,M_+(80+576R_0^2))$, and let $m$ be as in Proposition L. Then
$m>\lambda/(M_+-\omega(\delta))\ge\lambda/M_+=Qr^2/M_+\ge(80+576R_0^2)r^2\ge\max(80,576R_0^2r^2)$, so Proposition L applies. As $r\ge1$,
$\log_+\frac1{\delta r}\le\log\frac1\delta$ and $m\le m^2$, so
$$-\log\mathbb P\{\bar n(r,h)>\lambda\}\le m^2\Bigl[\frac12\log\frac m{r^2}+2\log\frac1\delta\Bigr].$$
The bracket is $\ge0$ ($m/r^2\ge576R_0^2\ge1$). Next, $m\le\frac{\lambda+(r^2/\pi)\|h\|_1}{M_+-\omega(\delta)}+1\le\frac{\lambda}{M_+-\omega(\delta)}(1+\theta_Q)$ with
$\theta_Q:=(\|h\|_1/\pi+M_+)/Q$, because $\frac{r^2}\pi\|h\|_1=\frac{\lambda\|h\|_1}{\pi Q}$ and $1\le\frac\lambda Q\le\frac{\lambda M_+}{(M_+-\omega(\delta))Q}$
(as $r\ge1$). Therefore $m/r^2\le Q(1+\theta_Q)/(M_+-\omega(\delta))$ and
$$-\log\mathbb P\{\bar n(r,h)>\lambda\}\le\Bigl(\frac{M_+}{M_+-\omega(\delta)}\Bigr)^2(1+\theta_Q)^2
\Bigl[1+\frac{\log_+\frac{1+\theta_Q}{M_+-\omega(\delta)}+4\log\frac1\delta}{\log Q}\Bigr]D .$$
With $\delta$ fixed, choose $Q_4\ge Q_3$ such that the product of the last two factors is $\le1+\eta$ for $Q\ge Q_4$. Then
$-\log\mathbb P\le(1+\eta)^2D\le(1+3\eta)D$. Take $Q_0=\max(Q_2,Q_4)$. $\square$ [proved]

**Proof of Theorem B1(b), (c).** (b) is in §4. (c) For $-\bar n$ apply (a), (b) to $-h$. For $\lambda\ge0$ the events $\{\bar n>\lambda\}$ and
$\{-\bar n>\lambda\}$ are disjoint, so $\max(P_+,P_-)\le\mathbb P\{|\bar n|>\lambda\}\le2\max(P_+,P_-)$. If $M_-=0$ (or $M_+=0$), then
$P_-=0$ ($P_+=0$) once $Q\ge\|h\|_1/\pi$, and the claim is (a) for the other sign, with $\|h\|_\infty=M_+$ ($M_-$). If $M_+\ge M_->0$, let
$D_\pm=(\lambda/M_\pm)^2\log(\sqrt\lambda/r)$, so $D_-\ge D_+$; by (a) for both signs, for $Q$ large,
$(1-3\eta)D_+\le\min(-\log P_+,-\log P_-)\le(1+3\eta)D_+$, and $\log2\le\eta D_+$. As $M_+=\|h\|_\infty$, this is the claim (and symmetrically
if $M_->M_+$). $\square$ [proved]

**Proof of Corollary B2.** With $\lambda=\tau r^\beta$: $Q=\tau r^{\beta-2}\to\infty$ as $r\to\infty$ (as $\beta>2$), and
$\log(\sqrt\lambda/r)=(\frac\beta2-1)\log r+\frac12\log\tau=(\frac\beta2-1)\log r\,(1+o(1))$. So Theorem B1(a), applied to $\pm h$, gives
$\log\mathbb P\{\pm\bar n>\tau r^\beta\}=-(1+o(1))(\tau/M_\pm)^2r^{2\beta}(\frac\beta2-1)\log r$. If $M_\pm=0$, Theorem B1(b) applies as soon as
$\tau r^\beta\ge\frac{r^2}\pi\|h\|_1$. $\square$ [proved]

**Proof of Corollary B3** (for $+$). (i) *Positivity.* By the paper's Corollary `cor:sharp` (for real $h\in C^2_0$, $h\not\equiv0$, with
$A_+=\max(-\Delta h)\in(0,\infty)$ by its Lemma `lem:Apos`): for each $\delta'>0$ there is $\lambda_1$ with
$-\log P_+(r,\lambda)\ge(\frac4{A_+}-\delta')r^2\lambda$ for $r\ge1$, $\lambda\ge\lambda_1$. With $\lambda=cr^2$ and $r\ge\max(1,\sqrt{\lambda_1/c})$ this gives
$c^{(3)}_+(c)\ge4c/A_+>0$ (letting $\delta'\downarrow0$). [proved, using the paper's Corollary `cor:sharp`]

(ii) *Upper asymptotics and finiteness.* Fix $\delta\in(0,1]$ with $\omega(\delta)<M_+$ and let $c\ge c_*:=M_+(80+576R_0^2)$, $\lambda=cr^2$,
$r\ge1/\delta$. As in the proof of Theorem B1(a), Proposition L applies, and $\log_+\frac1{\delta r}=0$:
$-\log\mathbb P\{\bar n>cr^2\}\le m^2\log\frac{\sqrt m}{\delta r}$, where $\nu r^2<m\le\nu r^2+1$ with $\nu:=\frac{c+\|h\|_1/\pi}{M_+-\omega(\delta)}$.
Dividing by $r^4$ and letting $r\to\infty$: $C^{(3)}_+(c)\le\nu^2(\frac12\log\nu+\log\frac1\delta)<\infty$. For $c<c_*$,
$C^{(3)}_+(c)\le C^{(3)}_+(c_*)<\infty$, since $\mathbb P\{\bar n>cr^2\}\ge\mathbb P\{\bar n>c_*r^2\}$. As $c\to\infty$ with $\delta$ fixed,
$\nu\sim c/(M_+-\omega(\delta))$, so $\nu^2(\frac12\log\nu+\log\frac1\delta)\sim\frac{c^2\log c}{2(M_+-\omega(\delta))^2}$; hence
$\limsup_{c\to\infty}C^{(3)}_+(c)\big/\bigl(\frac{c^2}{2M_+^2}\log c\bigr)\le(M_+/(M_+-\omega(\delta)))^2$, and $\delta\downarrow0$ gives $\le1$.
[proved]

(iii) *Lower asymptotics.* Let $\eta\in(0,\frac13)$, and let $c\ge2\|h\|_1/\pi$ with $L_c:=(c-\|h\|_1/\pi)/(M_+R_0^2)\ge L_\eta$. For $r\ge1$
and $\lambda=cr^2$, (4.1) gives $m=\lceil(c-\|h\|_1/\pi)r^2/M_+\rceil$ and $L=m/(R_0r)^2\ge L_c\ge L_\eta$, so by Corollary U′
$-\log\mathbb P\{\bar n>cr^2\}\ge(\frac12-\eta)m^2\log L\ge(\frac12-\eta)\bigl(\frac{c-\|h\|_1/\pi}{M_+}\bigr)^2r^4\log L_c$. Hence
$c^{(3)}_+(c)\ge(\frac12-\eta)(\frac{c-\|h\|_1/\pi}{M_+})^2\log L_c$, whose ratio to $\frac{c^2}{2M_+^2}\log c$ tends to $1-2\eta$ as $c\to\infty$.
Let $\eta\downarrow0$ and combine with (ii) and $c^{(3)}_+\le C^{(3)}_+$. $\square$ [proved]

**Proof of Theorem B4** (for $+$). $C_1,C_2,\dots$ depend only on $h$; $r\ge1$, and $Q\ge Q_h$, where $Q_h$ is enlarged finitely often.

*Upper bound for the probability.* As in the proof of B1(a), $\mathbb P\{\bar n>\lambda\}\le\mathbb P\{n(\rho)\ge m\}$ with
$m\ge\frac\lambda{M_+}(1-\frac{\|h\|_1}{\pi Q})$ and $L=m/\rho^2\ge L_Q:=Q/(2M_+R_0^2)$; take $Q_h$ so large that $L_Q\ge e^{e^2}$. Apply Lemma U with
$\varepsilon=1/\log L\le\frac12$: $2\varepsilon m^2\log L=2m^2$ and $\frac34+2\varepsilon\le2$, so
$\Psi\le-\frac12m^2\log L+m^2(\log\log L+4)+9.5m\log m+4.83m+\frac14$. As in Corollary U′,
$9.5m\log m+4.83m+\frac14+\log2\le m^2\log L\,(\frac{14.33}L+\frac{0.95}{L^2})\le m^2$ (as $L\ge e^{e^2}$). Also
$\log(2\cdot1.582)-4m^2\log L\le-\frac12m^2\log L$. Since $\mathbb P\{n(\rho)\ge m\}\le2\max(1.582e^{-4m^2\log L},e^\Psi)$,
$$-\log\mathbb P\{n(\rho)\ge m\}\ge\frac12m^2\log L\Bigl(1-\frac{2(\log\log L+5)}{\log L}\Bigr).$$
The function $u\mapsto(\log u+5)/u$ decreases for $u\ge1$, so with $u=\log L\ge\log L_Q$ the last factor is
$\ge1-2(\log\log L_Q+5)/\log L_Q\ge1-C_1\log\log Q/\log Q$. Finally
$m^2\log L\ge(\frac\lambda{M_+})^2(1-\frac{\|h\|_1}{\pi Q})^2(\log Q-\log_+(2M_+R_0^2))\ge2D(1-C_2/\log Q)$. Hence
$-\log\mathbb P\{\bar n>\lambda\}\ge D(1-C_3\log\log Q/\log Q)$.

*Lower bound for the probability.* Since $h\in C^2$ attains its maximum $M_+$ at $x_0$, $\nabla h(x_0)=0$, and Taylor's formula along segments
gives $h(y)\ge M_+-C_4|y-x_0|^2$ for all $y$, with $C_4=\frac12\sup\|D^2h\|$; so $\omega(\delta)\le C_4\delta^2$. Put $\delta=(\log Q)^{-1/2}$ and
take $\log Q_h\ge\max(1,2C_4/M_+)$, so that $\delta\le1$ and $\omega(\delta)\le C_4/\log Q\le M_+/2$; take also $Q_h\ge M_+(80+576R_0^2)$. As in the
proof of B1(a), Proposition L applies and
$-\log\mathbb P\{\bar n>\lambda\}\le m^2[\frac12\log\frac m{r^2}+2\log\frac1\delta]=m^2[\frac12\log\frac m{r^2}+\log\log Q]$, with
$m\le\frac\lambda{M_+-\omega(\delta)}(1+\theta_Q)$ and $m/r^2\le2Q(1+\theta_Q)/M_+$. By convexity, $(1-x)^{-2}\le1+6x$ for $0\le x\le\frac12$, so
$(M_+/(M_+-\omega(\delta)))^2\le1+6C_4/(M_+\log Q)$. Hence
$$-\log\mathbb P\{\bar n>\lambda\}\le D\Bigl(1+\frac{6C_4}{M_+\log Q}\Bigr)(1+\theta_Q)^2\Bigl(1+\frac{2\log\log Q+\log_+\frac{2(1+\theta_Q)}{M_+}}{\log Q}\Bigr)
\le D\Bigl(1+C_5\frac{\log\log Q}{\log Q}\Bigr).\qquad\square\ \text{[proved]}$$

Remark. In both halves the $\log\log Q$ term comes from the method: the upper bound for the probability pays $m^2\log\frac1\varepsilon$ for
moving the Jensen deficit to radius $\varepsilon\rho$, and the lower bound pays $m^2\log\frac1\delta$ for packing the $m$ zeros into a disc of
radius $\delta r$ on which $h\ge M_+-C_4\delta^2$. Whether the second-order term of $-\log\mathbb P$ is of exact order $D\log\log Q/\log Q$ is
open: the two bounds differ at that order.

## 6. Numerical evidence (no proof depends on it)

Scripts in `code_B/` (single thread, `nice -n 10`, 50-digit arithmetic where relevant); outputs `checks_out.txt`, `bounds_out.txt`.
- `checks.py` [numerical]: (1) the sums (S) for $m\le2\cdot10^4$; (2) $g(m)<0$ exactly for $m\le61$, $g(80)=312.87$, $g$ increasing on
  $[80,10^6]$; (3) $\sum_{j\ge1}(j+1)12^{-j}=23/121=0.190083$, $\frac13+\frac{23}{121}=0.523416$, $\prod_{j\ge1}(1-e^{-(j+1)^2})=0.981563$;
  (4) $y_n\le\frac1{3m}$ for several $t_1\ge1$ at $m=\lceil144t_1^2\rceil$; (5) $A_\varepsilon-B_\varepsilon\le\frac{16\varepsilon}3$,
  $B_\varepsilon-\frac12\ge\frac12-2\varepsilon$, $1+\Lambda+m\le0.353\cdot5m^3$, $3\log5=4.8283$, $\frac{16}{3e}=1.962$, $1/(1-e^{-1})=1.58198$,
  $\frac14+\log2=0.9431$; (6) $\log L_\eta$ for $\eta=0.3,0.2,0.1,0.05,0.01$: $19.0,\ 31.3,\ 71.8,\ 162.0,\ 1024.6$.
- `bounds_table.py` (A) [numerical]: the exact value of $\log\mathbb P(E_m)$ (a product of one-coordinate probabilities) versus the bound of
  Lemma R(b):

  | $m$ | $t_1$ | exact $\log\mathbb P(E_m)$ | bound | exact − bound |
  |---|---|---|---|---|
  | 80 | 0.5 | −17967.9 | −18514.1 | 546 |
  | 200 | 1.0 | −99056.7 | −105966.3 | 6910 |
  | 1000 | 2.0 | −2529506 | −2760730 | 231225 |
  | 3000 | 4.0 | −21364487 | −23552005 | 2187520 |

  (The gap is $O(m^2)$, as the proof predicts: it discards the $\frac{m^2}4$-type terms.)
- `bounds_table.py` (B) [numerical]: coefficients on the boundary of $E_m$ ($|\xi_n|=y_n$, $|\xi_m|=1$, $|\xi_{m+j}|=j+1$, random phases),
  $m\in\{100,400,900\}$: the largest sampled value of $|\Phi-\xi_me_m|/|\xi_me_m|$ on $|z|\in\{t_1,\frac{t_1+t_2}2,t_2\}$ is $0.1899$,
  below the proved $0.5234$ (it is essentially $\frac{23}{121}$, attained at $|z|=t_2=\sqrt m/12$).
- `bounds_table.py` (C) [numerical]: for $h(z)=(1-|z|^2)_+^3$ ($M_+=1$, $\|h\|_1=\pi/4$, $R_0=1.01$, $\omega(\delta)=1-(1-\delta^2)^3$), the
  limits as $r\to\infty$ at fixed $Q=\lambda/r^2$ of the explicit bounds on $-\log\mathbb P\{\bar n>\lambda\}/D$ (lower bound from Lemma U, best
  $\varepsilon$; upper bound from Proposition L, best $\delta$):

  | $Q$ | $10^6$ | $10^{10}$ | $10^{20}$ | $10^{50}$ | $10^{100}$ | $10^{300}$ | $10^{1000}$ | $10^{10000}$ |
  |---|---|---|---|---|---|---|---|---|
  | lower | 0.255 | 0.511 | 0.726 | 0.875 | 0.931 | 0.974 | 0.991 | 0.9989 |
  | upper | 1.418 | 1.268 | 1.147 | 1.066 | 1.036 | 1.014 | 1.005 | 1.0006 |

  Both tend to $1$, at the logarithmic rate of Theorem B4. (At $Q=10^4$ the lower bound is negative, i.e. empty.)

## 7. Remarks: what is new, what remains open

1. *The mechanism.* The optimal strategy for $\{\bar n(r,h)>\lambda\}$ with $\lambda\gg r^2$ is to put $m\approx\lambda/M_+$ zeros into a disc of
   radius $o(r)$ around $rx_0$, where $h(x_0)=\max h$, and no zeros elsewhere in the support. Its cost $\frac{m^2}2\log(m/r^2)(1+o(1))$ is the cost
   of overcrowding $m$ zeros into a disc of area $\asymp r^2$. The negative part of $h$, the Laplacian and the variance play no role, unlike for
   $t\lesssim r^3$, where the constant $4/A_\pm$ involves $\Delta h$.
2. *Comparison with the paper.* Remark `rem:krishnapur` gave only $-\log P_\pm(r,r^\beta)\ge\lambda^{2-o(1)}$, conditional on Krishnapur's
   theorem, and no lower bound for the probability ("We do not have matching lower bounds for the probabilities in this regime"). Corollary B2
   gives the exact first-order asymptotics, with $M_\pm$ (not $\|h\|_\infty$), unconditionally. Ghosh–Nishry's bound ([GN19] of the paper,
   arXiv:1609.00084, §8.5, stated without proof) $-\log\mathbb P\{|\bar n|\ge\lambda\}\ge C\lambda^2/\|\nabla h\|_2^2-O(r^2\log^2r)$ is consistent with Theorem B1, but
   misses the factor $\log(\lambda/r^2)$.
3. *Problem "Macroscopic and larger deviations" (paper lines 742–744).* For $t\gg r^3$: solved by Theorem B1 (order and constant, both
   signs, uniformly). For $t=cr^3$ with large $c$: Corollary B3 gives the order and the constant as $c\to\infty$,
   $-\log\mathbb P\{\pm r\bar n>cr^3\}=(\frac{c^2}{2M_\pm^2}\log c)(1+o_{c\to\infty}(1))\,r^4(1+o_{r\to\infty}(1))$, made precise by liminf/limsup. Together
   with the paper's small-$c$ result (Theorem `thm:huge`(b), verified in AUDIT.md: $(\frac4{A_\pm}-\delta)c\le c^{(3)}_\pm(c)\le
   C^{(3)}_\pm(c)\le(\frac4{A_\pm}+\delta)c$ for $c\le c_0(h,\delta)$), this describes the whole $t=cr^3$
   regime up to the existence and value of $\lim_{r\to\infty}r^{-4}\log\mathbb P\{\pm r\bar n>cr^3\}$ for fixed $c$, which remains **open**.
   *Consistency check with the disc count.* Ghosh–Nishry (arXiv:1609.00084v2, §4, theorem `thm:very_large_fluct` of the source) prove
   $\mathbb P\{n(r)=\lfloor pr^2\rfloor\}=\exp(-Z_pr^4+O(r^2\log^2r))$ for fixed $p\ne1$, with $Z_p=\frac{p^2}4(2\log p-1)$ for $p\ge e$. So
   $Z_p\sim\frac{p^2}2\log p$ as $p\to\infty$. This matches Corollary B3 for $h=\mathbf 1_{D(0,1)}$ ($M_+=1$, $c=p-1$), formally only: the
   indicator is not continuous, so B3 does not apply to it, but Lemma R (with $t_1=t_2=r$, $m=\lceil pr^2\rceil$, $p\ge144$) and Lemma U
   give the same leading term $\frac{p^2}2\log p$ for $-r^{-4}\log\mathbb P\{n(r)\ge pr^2\}$ as $p\to\infty$ [proved, as for B3]. For disc counts their theorem also gives the fixed-$p$ limit, at speed $r^4$. They do not prove a full large-deviation
   principle for the empirical measure of the zeros of the GEF (their LDP discussion concerns truncated polynomials), so no contraction
   argument for smooth $h$ is available from there; this is why the fixed-$c$ smooth case stays open. [read off the cited source; not re-proved]
4. *Not re-attacked.* Problem "Small $\kappa$": answered by `paper/tsirelson-moderate/main.tex`, Corollary `cor:kappa` (lines 649–675). Problem
   "The rate function at speed $r^2$" (fixed $\kappa$): still **open**; nothing here bears on it.
5. *Literature status of the ingredients.* Lemma R adapts Krishnapur's lower-bound event (one circle, disc counts) to two circles, which smooth
   statistics need. Lemma U is a Jensen / Poisson–Jensen / small-ball argument in the style of Sodin–Tsirelson and Krishnapur, carried out with
   explicit constants and uniformly in $L=m/\rho^2\to\infty$. As far as the openness re-check shows, the conclusions B1–B4 are not in the
   literature.

## 8. Claims ledger

| # | Claim | Tag |
|---|---|---|
| 0 | Step 0: no work newer than 2026-12-06 settles N078; still open | literature search (§0), not a mathematical claim |
| 1 | Normalisation: $\bar n(r,h)=\sum h(a/r)-\frac{r^2}\pi\int h$; the target event is $P_\pm(r,\tau r^\beta)$, $t=\tau r^{1+\beta}$ | [proved] (read off the paper) |
| 2 | Lemma R (two-circle domination): exactly $m$ zeros in $D(0,t_1)$, none in $t_1\le\lvert z\rvert\le t_2$; probability $\ge e^{-m^2\log(\sqrt m/t_1)-m\log_+(1/t_1)}$ for $m\ge\max(80,144t_2^2)$ | [proved] |
| 3 | Proposition L: lower bound for $\mathbb P\{\bar n>\lambda\}$ by recentring at a maximum point of $h$, centring term included | [proved] |
| 4 | Reduction (4.1): $n(r,h)\le M_+n(R_0r)$; Theorem B1(b) ($M_+=0$ gives probability $0$ for $\lambda\ge\frac{r^2}\pi\Vert h\Vert_1$) | [proved] |
| 5 | Krishnapur's Theorem 3, *as stated*, implies the upper half of B2 with $M_\pm$ | [conditional on the upper half of Krishnapur's Thm 3, whose proof is omitted in arXiv:math/0510588] — superseded by 6–7 |
| 6 | Lemma U: $\mathbb P\{n(\rho)\ge m\}\le1.582e^{-4m^2\log L}+e^\Psi$, explicit $\Psi$, for $\rho\ge1$, $\varepsilon\in(0,\frac12]$, $L=m/\rho^2\ge e$ | [proved] |
| 7 | Corollary U′: $\mathbb P\{n(\rho)\ge m\}\le e^{-(1/2-\eta)m^2\log L}$ for $L\ge L_\eta$ | [proved] |
| 8 | Theorem B1(a): $\log\mathbb P\{\bar n>\lambda\}=-(1+o(1))(\lambda/M_+)^2\log(\sqrt\lambda/r)$, uniformly in $r\ge1$ as $\lambda/r^2\to\infty$; $h$ continuous with compact support | [proved] |
| 9 | Theorem B1(c): lower tail with $M_-$; two-sided with $\Vert h\Vert_\infty$ | [proved] |
| 10 | Corollary B2 (the target statement): $\log\mathbb P\{\pm\bar n>\tau r^\beta\}=-(\frac\beta2-1)(\tau/M_\pm)^2r^{2\beta}\log r\,(1+o(1))$; probability $0$ for large $r$ if $M_\pm=0$ | [proved] |
| 11 | Corollary B3: at $t=cr^3$, $c^{(3)}_\pm(c)\sim C^{(3)}_\pm(c)\sim\frac{c^2}{2M_\pm^2}\log c$ as $c\to\infty$; $C^{(3)}_\pm<\infty$ for all $c$ | [proved] |
| 12 | Corollary B3: $c^{(3)}_\pm(c)\ge4c/A_\pm>0$ for all $c>0$ | [proved, using the paper's Corollary `cor:sharp` (verified in AUDIT.md)] |
| 13 | Theorem B4: relative error $O(\log\log Q/\log Q)$ for $h\in C^2_0$, uniformly in $r\ge1$ | [proved] |
| 14 | The second-order term is of exact order $D\log\log Q/\log Q$ | open (not claimed) |
| 15 | Existence and value of $\lim r^{-4}\log\mathbb P\{\pm r\bar n>cr^3\}$ for fixed $c$; the fixed-$\kappa$ rate function at speed $r^2$ | open (not attacked) |
| 16 | Problem "Small $\kappa$" | answered elsewhere (`paper/tsirelson-moderate`, Cor. `cor:kappa`); not re-attacked |
| 17 | Numerics of §6 (constants, exact $\log\mathbb P(E_m)$, Rouché ratios, example bound table) | [numerical] |
| 18 | §7.3: disc counts, $-r^{-4}\log\mathbb P\{n(r)\ge pr^2\}\sim\frac{p^2}2\log p$ as $p\to\infty$ via Lemmas R, U; agrees with Ghosh–Nishry's $Z_p$ | [proved] (our part); Ghosh–Nishry's formula read off the source, not re-proved |

