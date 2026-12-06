# Blind reconstruction, level 1: target `mps-inequality` (P007-Q1), claims (P1), (P2), (P3)

Role: blind reconstructor, level 1. Date: 2026-12-06. No git write command was run. Scratch code lives in `/tmp/mps_blind/`
(not in the repository); at most 2 cores were used.

**What I opened during Phase 1.** `targets/ROLES.md`; Nazarov's draft `data/pdf/arch_smith.tex`; and, for formatting
conventions only, `targets/cww-constant/blind_reconstruction_2.md`. I opened **nothing** in `targets/mps-inequality/` except
this file (which did not exist before). The only information about the claims was the task statement. Literature used:
standard facts only (asymptotics of the Lebesgue constant, uniqueness of Fourier–Stieltjes coefficients, Riemann–Lebesgue,
Fejér density of trigonometric polynomials, Banach–Alaoglu); each is stated where it is used.

---------------------------------------------------------------------------------------------------------------------------

## PHASE 1 (independent proofs and computations)

### 1.0 Results

| claim | Phase-1 status | content of the reconstruction |
|---|---|---|
| P1 | **[proved]** | elementary; explicit bound $C_N(1)\ge 2/(\pi N H_N)$; monotonicity by inclusion; right-continuity by dilation |
| P2 | **[proved]** | explicit example: the arithmetic progression of step $d=2-2/\log N$ |
| P3 | **[proved]** in the precise form of Theorem 3 (§1.4.2) | an endpoint lemma (Lemma 4) plus weak-* compactness |

### 1.1 Notation and facts used

* $\hat f(\xi)=\int f(t)e^{-2\pi i\xi t}\,dt$. For a complex Borel measure $\mu$ on $I$: $\hat\mu(\xi)=\int_I e^{-2\pi i\xi t}\,d\mu(t)$,
  and $\|\mu\|$ denotes its total variation. $\mathbb T=\mathbb R/\mathbb Z$; $I$ is mapped onto $\mathbb T$ by the quotient map,
  which identifies the two endpoints $\pm\frac12$.
* $H_N=\sum_{j\le N}1/j=\log N+O(1)$. $D_N(s)=\sum_{k=0}^{N-1}e^{2\pi iks}$, $|D_N(s)|=|\sin\pi Ns/\sin\pi s|$.
  $\mathrm{Leb}_N:=\int_{-1/2}^{1/2}|D_N|=\frac4{\pi^2}\log N+O(1)$. Proof sketch: $\frac1{\sin x}-\frac1x$ is bounded on
  $(0,\frac\pi2]$, so $\mathrm{Leb}_N=\frac2\pi\int_0^{\pi N/2}\frac{|\sin v|}{v}dv+O(1)$, and
  $\int_{k\pi}^{(k+1)\pi}\frac{|\sin v|}{v}dv=\frac{2}{k\pi}+O(k^{-2})$. Numerically $\mathrm{Leb}_N-\frac4{\pi^2}\log N=0.98943$ at $N=10^6$.
* **Normalisation.** Nazarov works with 1-separated frequencies on $[-\Delta/2,\Delta/2]$. Since
  $\int_{-\Delta/2}^{\Delta/2}|\sum_j a_je_{\lambda_j}|=\Delta\int_I|\sum_j a_je_{\Delta\lambda_j}|$, and $\lambda\mapsto\Delta\lambda$ is an
  order-preserving bijection from 1-separated sets onto $\Delta$-separated sets, his constant $c(\Delta)$ and ours satisfy
  $C(\Delta)=c(\Delta)/\Delta$. At $\Delta=1$ the two set-ups coincide.
* **Fact W (cosine window).** Let $w(t)=\frac\pi2\cos(\pi t)\mathbf 1_I(t)$. Then
  $$\hat w(\xi)=\frac{\cos\pi\xi}{1-4\xi^2}\quad(\hat w(\pm\tfrac12)=\tfrac\pi4),\qquad \hat w(0)=1,\qquad \|w\|_\infty=\tfrac\pi2 .$$
  (Indeed $\int_{-1/2}^{1/2}\cos\pi t\cos2\pi\xi t\,dt=\frac1\pi\big(\frac{\cos\pi\xi}{1+2\xi}+\frac{\cos\pi\xi}{1-2\xi}\big)$.)
  For $|\xi|\ge1$ we have $|\hat w(\xi)|\le\frac1{4\xi^2-1}$, and the right-hand side decreases in $|\xi|>\frac12$. For $k\in\mathbb Z\setminus\{0\}$,
  $|\hat w(k)|=\frac1{4k^2-1}$, and $\sum_{k=1}^m\frac1{4k^2-1}=\frac m{2m+1}$ (telescoping). Hence $\sum_{k\ne0}|\hat w(k)|=1=\hat w(0)$.

### 1.2 Claim P1 — [proved]

**Proposition 1.**
(i) For every $N\ge1$: $C_N(1)\ge\dfrac{2}{\pi NH_N}>0$.
(ii) $\Delta\mapsto C_N(\Delta)$ and $\Delta\mapsto C(\Delta)$ are non-decreasing on $[1,\infty)$.
(iii) For every $\Delta_0\ge1$, $C(\Delta_0)=\lim_{\Delta\downarrow\Delta_0}C(\Delta)$. In particular $C(1)=\lim_{\Delta\downarrow1}C(\Delta)$.
(iv) (bonus) $C_{N+1}(\Delta)\le C_N(\Delta)$, hence $C(\Delta)=\lim_{N\to\infty}C_N(\Delta)$.

*Proof.* (i) Let $\Lambda$ be 1-separated, $p=\sum_ja_je_{\lambda_j}$, $a\ne0$. For each $k$,
$\int_Ip\,e_{-\lambda_k}w\,dt=\sum_ja_j\hat w(\lambda_k-\lambda_j)$, and the left side has modulus at most $\frac\pi2\|p\|_{L^1(I)}$.
Since $|\lambda_k-\lambda_j|\ge|k-j|\ge1$ for $j\ne k$, Fact W gives
$$\Big|\sum_ja_j\hat w(\lambda_k-\lambda_j)\Big|\ge|a_k|-\sum_{j\ne k}\frac{|a_j|}{4(j-k)^2-1}.$$
Choose $k$ with $|a_k|=\max_j|a_j|$. The right side is then at least
$|a_k|\big(1-\sum_{j\ne k,\,1\le j\le N}\frac1{4(j-k)^2-1}\big)=\frac{|a_k|}2\big(\frac1{2k-1}+\frac1{2N-2k+1}\big)\ge\frac{|a_k|}{N}$.
The last step uses $\frac1x+\frac1y\ge\frac4{x+y}$ with $x+y=2N$. Hence
$\|p\|_{L^1(I)}\ge\frac{2}{\pi N}\max_j|a_j|\ge\frac{2}{\pi NH_N}\sum_j\frac{|a_j|}j$.

(ii) A $\Delta'$-separated set is $\Delta$-separated when $\Delta\le\Delta'$, so the infimum defining $C(\Delta')$ (resp. $C_N(\Delta')$) is taken over
a subfamily of the one defining $C(\Delta)$ (resp. $C_N(\Delta)$).

(iii) By (ii) the limit exists and is $\ge C(\Delta_0)$. Conversely, fix $\varepsilon>0$ and a $\Delta_0$-separated pair $(\Lambda,a)$ with $N$
points and $\rho(\Lambda,a)<C(\Delta_0)+\varepsilon$. For $\Delta>\Delta_0$ put $\kappa=\Delta/\Delta_0$. Then $\kappa\Lambda$ is $\Delta$-separated, carries the
same ordering (hence the same weights $1/j$), and
$$\int_I\Big|\sum_ja_je_{\kappa\lambda_j}\Big|=\frac1\kappa\int_{-\kappa/2}^{\kappa/2}|p|\le\int_I|p|+(\kappa-1)\sum_j|a_j| .$$
Since $\sum_j|a_j|\le N\sum_j|a_j|/j$, we get $\rho(\kappa\Lambda,a)\le\rho(\Lambda,a)+(\kappa-1)N$. Letting $\Delta\downarrow\Delta_0$ gives $\lim C(\Delta)\le C(\Delta_0)+\varepsilon$.

(iv) Append $\lambda_{N+1}=\lambda_N+\Delta$ with coefficient $\varepsilon$ and let $\varepsilon\to0$. $\square$

*Remarks.* (iii) is right-continuity. Nothing is claimed or needed about left limits. Since Nazarov proved $C(\Delta)>0$ for $\Delta>1$,
(ii) and (iii) show that the open question "$C(1)>0$?" is equivalent to "$\inf_{\Delta>1}C(\Delta)>0$", i.e. to a version of
Nazarov's theorem that is uniform as $\Delta\downarrow1$. The bound (i) is of order $1/(N\log N)$ and says nothing about $C(1)$.

### 1.3 Claim P2 — [proved]

**Proposition 2.** Let $\Delta\in[1,2)$ and let $N$ satisfy $\log N\ge\max\{2,\,2/(2-\Delta)\}$. Put $d=2-2/\log N$, so that $\Delta\le d<2$, and
$\Lambda_d=\{0,d,2d,\dots,(N-1)d\}$, which is $\Delta$-separated. Then
$$\int_I\Big|\sum_{\lambda\in\Lambda_d}e_\lambda\Big|\le\frac{\mathrm{Leb}_N+\log\log N-\log 2}{2-2/\log N}=\frac2{\pi^2}\log N+O(\log\log N).$$
Hence $L_N(\Delta)\le\frac2{\pi^2}\log N+O(\log\log N)$, with an $O$-constant independent of $\Delta$ once $N\ge N_0(\Delta)$, and $C(\Delta)\le 2/\pi^2$.

*Proof.* $\int_I|\sum_{\lambda\in\Lambda_d}e_\lambda|=\int_I|D_N(dt)|\,dt=d^{-1}\int_{-d/2}^{d/2}|D_N(s)|\,ds$. Write $d=2-2r$ with $r=1/\log N\in(0,\frac12]$.
Since $|D_N|$ is even and 1-periodic, $|D_N(1-u)|=|D_N(u)|$, so
$$\int_{-d/2}^{d/2}|D_N|=\mathrm{Leb}_N+2\int_{1/2}^{1-r}|D_N|=\mathrm{Leb}_N+2\int_r^{1/2}|D_N(u)|\,du\le\mathrm{Leb}_N+\int_r^{1/2}\frac{du}{u}=\mathrm{Leb}_N+\log\frac1{2r}.$$
This uses $|D_N(u)|\le1/\sin\pi u\le1/(2u)$ on $(0,\frac12]$. Since $\frac1{2-2r}\le\frac{1+2r}2$ for $r\le\frac12$, the bound becomes
$\frac12(1+\frac2{\log N})(\frac4{\pi^2}\log N+O(1)+\log\log N)=\frac2{\pi^2}\log N+O(\log\log N)$.
Finally $\rho(\Lambda_d,(1,\dots,1))=\int_I|\sum e_\lambda|/H_N$ with $H_N=\log N+O(1)$, so $C(\Delta)\le\liminf_N\rho(\Lambda_d,\mathbf 1)=2/\pi^2$. $\square$

*Mechanism.* In the variable $t$, the kernel $D_N(dt)$ has its peaks at $t\in\mathbb Z/d$. For $d$ slightly below 2, the neighbouring
peaks $\pm1/d$ lie just outside $I$, at distance about $r/2$ from the endpoints. So $I$ contains one full peak, whose tail is
$|\sin\pi Ndt|/(\pi d|t|)\approx|\sin\pi Ndt|/(2\pi|t|)$ instead of $|\sin\pi Nt|/(\pi|t|)$. That is half the integer Lebesgue constant.
The choice $r\asymp1/\log N$ balances the loss factor $1/(1-r)$ against the tails $\asymp\log(1/r)$ of the two outside peaks. With the
sharper average $\frac2\pi|\sin|$ one gets $\frac2{\pi^2}(\log N+\log\log N)+O(1)$, so for this family the $\log\log N$ term is genuine.
The integer comparison ($d=1$) is $\mathrm{Leb}_N=\frac4{\pi^2}\log N+O(1)$, as stated in the claim.

*Numerics* [numerical] (`/tmp/mps_blind/p2_check.py`: Gauss–Legendre with 24 nodes between consecutive zeros, double
precision; checked against mpmath quadrature to $10^{-15}$ at $N=7,20$):

| $N$ | $\mathrm{Leb}_N$ | $\frac4{\pi^2}\log N$ | $I_N(d_N)$ | $\frac2{\pi^2}\log N$ | difference | $\rho=I_N/H_N$ |
|---|---|---|---|---|---|---|
| $10^2$ | 2.85584 | 1.86641 | 2.09084 | 0.93320 | 1.15763 | 0.40306 |
| $10^3$ | 3.78904 | 2.79961 | 2.56182 | 1.39980 | 1.16202 | 0.34224 |
| $10^4$ | 4.72224 | 3.73281 | 3.04854 | 1.86641 | 1.18213 | 0.31147 |
| $10^5$ | 5.65544 | 4.66601 | 3.53735 | 2.33301 | 1.20434 | 0.29258 |
| $10^6$ | 6.58865 | 5.59922 | 4.02540 | 2.79961 | 1.22580 | 0.27968 |

The difference grows like $\frac2{\pi^2}\log\log N+\mathrm{const}$. The ratio $\rho$ decreases slowly towards $2/\pi^2=0.20264$. At $N=10^6$, scanning
$r$ gives a minimum near $r\approx0.05$ ($I=4.0100$), consistent with $r\asymp1/\log N$. Only the limit statement $C(\Delta)\le2/\pi^2$ is claimed; the
finite-$N$ values of $\rho$ are larger.

### 1.4 Claim P3 — [proved] in the precise form of Theorem 3

#### 1.4.1 The diagonal-dominance step in the draft (lines 95–276)

Nazarov's normalisation: 1-separated $\lambda_j$, $I_\Delta=[-\Delta/2,\Delta/2]$, $\delta=\Delta-1>0$, indices shifted to $J_\delta+1,\dots,J_\delta+N$.

* **Window** (lines 100–107): $\varphi=\frac\pi2\,\eta*\psi$, where $\eta=\cos(\pi t)\mathbf 1_{(-1/2,1/2)}$, $\psi\in C^\infty$, $\operatorname{supp}\psi\subset(-\delta/2,\delta/2)$
  and $\int\psi=1$. Tacitly $\psi\ge0$, which is needed for $|\hat\psi|<1$ off $0$. Then $\operatorname{supp}\varphi\subset I_\Delta$,
  $\hat\varphi(\lambda)=\frac{\cos\pi\lambda}{1-4\lambda^2}\hat\psi(\lambda)$, $\hat\varphi(0)=1$, and $|\varphi|\le\pi/2$.
* **Diagonal-dominance lemma** (lines 109–152): there are $J_\delta$ and $\eta=\eta(\delta)>0$ such that for every 1-separated $\Lambda$, every $N$
  and every $j_0$,
  $$\sum_{j\ne j_0}\frac{|\hat\varphi(\lambda_j-\lambda_{j_0})|}{j}\le\frac{1-\eta}{j_0}.\tag{DD}$$
  Ingredients: (A) $|\hat\psi(\lambda)|\le1-3\eta$ for $|\lambda|\ge1$, hence $\sum_{j\ne j_0}|\hat\varphi(\lambda_j-\lambda_{j_0})|\le(1-3\eta)\sum_{k\ne0}\frac1{4k^2-1}=1-3\eta$.
  The draft writes "$=$" at line 122; it should be "$\le$". (B) Smoothness: $|\hat\varphi(\lambda)|\le|\lambda|^{-3}$ for $|\lambda|\ge A$. Line 124
  writes $\varphi$ for $\hat\varphi$. Together with the offset $J_\delta$, (B) kills the terms $j<(1-\eta)j_0$, whose weights $j_0/j$ are large.
* **Use** (lines 163–170): for unimodular $b_j$, $\int_I(\sum_mf_m)\varphi e_{\lambda_{j_0}}=b_{j_0}/j_0+R_{j_0}$, with
  $R_{j_0}=\sum_{j\ne j_0}b_j\hat\varphi(\lambda_j-\lambda_{j_0})/j$. Since $\sup_{|b_j|=1}|R_{j_0}|$ equals the left side of (DD),
  (DD) is *exactly* the statement "$|R_{j_0}|\le(1-\eta)/j_0$ for all unimodular $b$".
* **Perturbation** (lines 172–252): $F=\sum f_me^{-\varepsilon H_m}$. The corrections $\mathcal J_2''$ and $\mathcal J_2'$ are each bounded by $\frac{\eta}{3j_0}$, using
  $\|f_m\|_{L^2}\lesssim2^{-m/2}$, $\operatorname{Re}H_m\ge0$, the one-sided spectrum of the $\Delta$-periodic $H_m$, and again (B).
  There is a slip at line 233: in the convention $e^{2\pi i\lambda t}$ the argument should be $\lambda_j-\lambda_{j_0}-l/\Delta$, not
  $\lambda_j-\lambda_{j_0}-\frac{2\pi}\Delta l$. It is harmless, since only decay is used.
* **Conclusion** (lines 256–273): $\|\sum a_je_{\lambda_j}\|_{L^1(I_\Delta)}\ge\frac{2\varepsilon\eta}{3\pi}\sum_j\frac{|a_j|}{j+J_\delta}$. With $\hat\varphi(0)=1$, the constant is
  proportional to $\eta/(\|\varphi\|_\infty(J_\delta+1))$.

**Where $\Delta>1$ enters.** Only through the window. The room $\delta>0$ allows the convolution with $\psi$, which produces both the
margin (A) and the smoothness (B). Everything else works verbatim at $\Delta=1$: the Bessel/Salem bound for $\|f_m\|_{L^2}$, the
analytic $h_m$ with $\operatorname{Re}h_m=|f_m|$, and $\|F\|_\infty\le1/\varepsilon$. At $\delta=0$ the draft's window degenerates to $\frac\pi2\eta=w$, for which (A) becomes the
identity $\sum_{k\ne0}|\hat w(k)|=1=\hat w(0)$ of Fact W: margin exactly $0$.

So **"the diagonal-dominance step" is the lemma (DD)** of lines 109–152 (equivalently the bound on $R_{j_0}$ at line 170). Claim P3
asserts that (DD) has no analogue at $\Delta=1$.

#### 1.4.2 Precise statement

Take $\Delta=1$, $I=[-\frac12,\frac12]$, and 1-separated frequencies.

* A **window** is a complex Borel measure $\mu$ on $I$ with $\hat\mu(0)=1$. This includes $\mu=\varphi\,dt$ with $\varphi\in L^\infty(I)$. It is
  **bounded by $B$** if $\|\mu\|\le B$. For functions $\|\varphi\|_{L^1(I)}\le\|\varphi\|_\infty$, so $\|\varphi\|_\infty\le B$ implies $\|\mu\|\le B$. (By the conclusion of
  the proof, only windows with $\|\varphi\|_\infty/\hat\varphi(0)$ bounded give a uniform constant.)
* For $\Lambda=(\lambda_{J+1}<\dots<\lambda_{J+N})$ 1-separated, an index offset $J\in\mathbb Z_{\ge0}$ and $\eta\in(0,1]$, **DD$(\mu;\Lambda,J,\eta)$** means
  $$\text{for every }j_0\in\{J+1,\dots,J+N\}:\qquad\sum_{j\ne j_0}\frac{|\hat\mu(\lambda_j-\lambda_{j_0})|}{j}\le\frac{1-\eta}{j_0}.$$
* **Two shifted blocks.** For $\theta\in(0,1)$ and $M\ge2$, let
  $\Lambda_M^\theta=\{0,1,\dots,M-1\}\cup\{M+\theta,M+1+\theta,\dots,2M-1+\theta\}$. These are two integer blocks of length $M$ with
  relative shift $\theta$. The gap is $1+\theta$, so the set is 1-separated.

**Theorem 3.** Let $\theta\in(0,1)$.

**(a) Fixed windows.** For every window $\mu$ and every $\eta\in(0,1]$ there is $M_0(\mu,\eta,\theta)$ such that, for all $M\ge M_0$ and all $J\ge0$,
DD$(\mu;\Lambda_M^\theta,J,\eta)$ fails. The failure occurs at the middle row of the first block if $\sum_{k\ne0}|\hat\mu(k)|>1-\eta$, and
at the last row of the first block otherwise.

**(b) Bounded $\Lambda$-adapted windows.** For every $B<\infty$ and $\eta\in(0,1]$ there is $M_0(B,\eta,\theta)$ such that for all $M\ge M_0$, **no** window $\mu$
with $\|\mu\|\le B$ (in particular no $\varphi$ with $\|\varphi\|_\infty\le B$, $\hat\varphi(0)=1$) satisfies DD$(\mu;\Lambda_M^\theta,J,\eta)$ for any $J\ge0$. The window
may depend on $(\Lambda,J)$ arbitrarily.

**(c) Boundedness cannot be dropped.** For every finite 1-separated $\Lambda$ there is $\varphi_\Lambda\in L^\infty(I)$ with $\hat\varphi_\Lambda(0)=1$ and
$\hat\varphi_\Lambda(\lambda-\lambda')=0$ for all $\lambda\ne\lambda'$ in $\Lambda$. It satisfies DD$(\varphi_\Lambda;\Lambda,J,1)$ for every $J$. Consequently, by (b), any windows that
satisfy DD with a fixed $\eta>0$ on $\Lambda_M^\theta$ have $\|\varphi_M\|_\infty\to\infty$.

**(d) The obstruction is exactly critical.** The cosine window $w$ has $\sum_{k\ne0}|\hat w(k)|=\hat w(0)$, and $\hat w$ is absolutely summable along every
lattice $\mathbb Z+\theta$. For every finite 1-separated $\Lambda$ and every row, $\sum_{j\ne j_0}|\hat w(\lambda_j-\lambda_{j_0})|<1$. So at $\Delta=1$
margin $0$ is attainable (unweighted), while by Lemma 4 margin $>0$ is not.

**Lemma 4 (endpoint lemma).** Let $\mu$ be a complex Borel measure on $I$ and $\theta\in\mathbb R\setminus\mathbb Z$. Suppose
$\sum_{k\in\mathbb Z}|\hat\mu(k)|<\infty$ and $\sum_{n\ge1}|\hat\mu(n+\theta)|<\infty$. Then $\mu=g\,dt$ with $g\in C(\mathbb T)$ and $g(\frac12)=0$. Consequently
$|\hat\mu(0)|\le\sum_{k\ne0}|\hat\mu(k)|$.
Equivalently: if $\hat\mu(0)=1$ and $\sum_{k\ne0}|\hat\mu(k)|<1$, then $\sum_{n\ge1}|\hat\mu(n+\theta)|=+\infty$.

*Proof of Lemma 4.* Shifting $n$ changes nothing, so assume $\theta\in(0,1)$. Let $\nu$ be the push-forward of $\mu$ to $\mathbb T$. Then
$\hat\nu(k)=\hat\mu(k)$, because $e^{-2\pi ikt}$ is 1-periodic. Since $\sum|\hat\nu(k)|<\infty$, the function $g=\sum_k\hat\mu(k)e^{2\pi ikx}$ is continuous on $\mathbb T$, and by
uniqueness of Fourier–Stieltjes coefficients $\nu=g\,dx$. Hence $\mu|_{(-1/2,1/2)}=g\,dt$ and $\mu(\{\frac12\})+\mu(\{-\frac12\})=\nu(\{\tfrac12\})=0$. Put $s:=g(\frac12)=g(-\frac12)$.

Let $\tau$ be the push-forward of $e^{-2\pi i\theta t}\mu(dt)$. Then $\hat\tau(n)=\hat\mu(n+\theta)$, and
$\tau=e^{-2\pi i\theta t}g(t)\,dt+\alpha\,\delta_{1/2}$, where
$\alpha=e^{-\pi i\theta}\mu(\{\frac12\})+e^{\pi i\theta}\mu(\{-\frac12\})=-2i\sin(\pi\theta)\,\mu(\{\tfrac12\})$.
On $(-\frac12,\frac12)$ write $e^{-2\pi i\theta t}g(t)=v(t)+s\,e^{-2\pi i\theta t}$ with $v(t)=e^{-2\pi i\theta t}(g(t)-s)$. Since $g(t)\to s$ at both ends,
$v$ extends to a function in $C(\mathbb T)$ with $v(\frac12)=0$. Since $\int_{-1/2}^{1/2}e^{-2\pi i(n+\theta)t}dt=\frac{\sin\pi(n+\theta)}{\pi(n+\theta)}=(-1)^n\frac{\sin\pi\theta}{\pi(n+\theta)}$,
$$\hat\mu(n+\theta)=\hat\tau(n)=\hat v(n)+s\,(-1)^n\frac{\sin\pi\theta}{\pi(n+\theta)}+\alpha(-1)^n .$$
Now assume $\sum_{n\ge1}|\hat\tau(n)|<\infty$. Then $\hat\tau(n)\to0$. By Riemann–Lebesgue $\hat v(n)\to0$, so $\alpha=0$. Next consider
$T_N:=\sum_{n=1}^N(-1)^n\hat\tau(n)$. Then $|T_N|\le\sum_{n\ge1}|\hat\tau(n)|<\infty$, while
$$T_N=S_N^+v(\tfrac12)+s\,\frac{\sin\pi\theta}{\pi}\sum_{n=1}^N\frac1{n+\theta},\qquad S_N^+v(x):=\sum_{n=1}^N\hat v(n)e^{2\pi inx}=\int_{\mathbb T}v(y)D_N^+(x-y)\,dy,$$
where $D_N^+(z)=\sum_{n=1}^Ne^{2\pi inz}$ and $|D_N^+(z)|=|\sin\pi Nz/\sin\pi z|$. Splitting at $|z|=\frac1{2N}$ and using $|\sin\pi z|\ge2|z|$ gives
$\|D_N^+\|_{L^1(\mathbb T)}\le1+\log N$. For a trigonometric polynomial $P$, $S_N^+P(\frac12)$ is eventually constant. By Fejér density of
trigonometric polynomials in $C(\mathbb T)$, $|S_N^+v(\frac12)|\le C_P+\|v-P\|_\infty(1+\log N)$ for every $P$, so $S_N^+v(\frac12)=o(\log N)$. On the
other hand $\sum_{n=1}^N\frac1{n+\theta}\ge\log\frac{N+1}{2}$. Since $\sin\pi\theta\ne0$, boundedness of $T_N$ forces $s=0$.

So $\mu=g\,dt$ (the atoms vanish, because $\alpha=0$ and $\mu(\{\frac12\})+\mu(\{-\frac12\})=0$), and $0=g(\frac12)=\sum_k(-1)^k\hat\mu(k)$. Hence
$|\hat\mu(0)|=|\sum_{k\ne0}(-1)^k\hat\mu(k)|\le\sum_{k\ne0}|\hat\mu(k)|$. $\square$

*Proof of Theorem 3(a).* Let $S_0=\sum_{k\ne0}|\hat\mu(k)|\in[0,\infty]$.
*Case $S_0>1-\eta$.* Pick $K$ with $P_K:=\sum_{1\le|k|\le K}|\hat\mu(k)|>1-\eta$, and $M_0>2K+2$ with $(1-2K/M_0)P_K>1-\eta$. For $M\ge M_0$ let $i_0=\lceil M/2\rceil$
and $j_0=J+i_0$, the row of $\lambda=i_0-1$ in the first block. For $1\le k\le K$ the indices $j_0\pm k$ lie in the first block, with
$\lambda_{j_0\pm k}-\lambda_{j_0}=\pm k$ and $j_0/(j_0\pm k)\ge1-k/j_0\ge1-2K/M$. Hence $j_0\sum_{j\ne j_0}|\hat\mu(\lambda_j-\lambda_{j_0})|/j\ge(1-2K/M)P_K>1-\eta$.
*Case $S_0\le1-\eta$.* Then $S_0<1=\hat\mu(0)$, so Lemma 4 gives $\sum_{n\ge1}|\hat\mu(n+\theta)|=\infty$. Pick $M_0$ with $\sum_{n=1}^{M_0}|\hat\mu(n+\theta)|>2$. For $M\ge M_0$ take
$j_0=J+M$, so $\lambda_{j_0}=M-1$. For $1\le i\le M$ the index $j=J+M+i$ has $\lambda_j-\lambda_{j_0}=i+\theta$ and $j_0/j\ge\frac12$. Hence
$j_0\sum_{j\ne j_0}|\hat\mu(\lambda_j-\lambda_{j_0})|/j\ge\frac12\sum_{i=1}^M|\hat\mu(i+\theta)|>1\ge1-\eta$.
In both cases $M_0$ does not depend on $J$. $\square$

*Proof of Theorem 3(b).* Suppose not. Then there are $B$, $\eta$, $M_\ell\to\infty$, windows $\mu_\ell$ with $\|\mu_\ell\|\le B$, and offsets $J_\ell$ such that
DD$(\mu_\ell;\Lambda_{M_\ell}^\theta,J_\ell,\eta)$ holds. $C(I)$ is separable, so by Banach–Alaoglu a subsequence converges weak-* in $C(I)^*$ to a measure $\mu$.
Since $t\mapsto e^{-2\pi i\xi t}$ is in $C(I)$, $\hat\mu_\ell(\xi)\to\hat\mu(\xi)$ for every $\xi$, and in particular $\hat\mu(0)=1$.
At the middle row of the first block, for fixed $K$ and $M_\ell\ge2K+2$: $(1-2K/M_\ell)\sum_{1\le|k|\le K}|\hat\mu_\ell(k)|\le1-\eta$. Letting $\ell\to\infty$ and then
$K\to\infty$ gives $S_0(\mu)\le1-\eta<1$. At the last row of the first block the weights $j_0/j$ are $\ge1-K/M_\ell$ for $i\le K$, so
$(1-K/M_\ell)\sum_{i=1}^K|\hat\mu_\ell(i+\theta)|\le1-\eta$. In the limit, $\sum_{i\ge1}|\hat\mu(i+\theta)|\le1-\eta<\infty$. This contradicts Lemma 4. $\square$

*Proof of Theorem 3(c).* $E:=(\Lambda-\Lambda)$ is finite. The linear map $L^\infty(I)\to\mathbb C^E$, $\varphi\mapsto(\hat\varphi(\xi))_{\xi\in E}$, is onto. Otherwise some
$c\ne0$ would give $\int_I\varphi\sum_\xi c_\xi e^{-2\pi i\xi t}=0$ for all $\varphi$, so the exponential sum $\sum_\xi c_\xi e^{-2\pi i\xi t}$ would vanish on $I$, hence
identically, which is impossible for distinct frequencies. Take a preimage of $(\mathbf 1_{\xi=0})_{\xi\in E}$. $\square$

*Proof of Theorem 3(d).* This is Fact W together with $|\lambda_j-\lambda_{j_0}|\ge|j-j_0|$: the sum is $\le\sum_{j\ne j_0}\frac1{4(j-j_0)^2-1}<\sum_{k\ne0}\frac1{4k^2-1}=1$. $\square$

**Remarks.**
1. *The shift is essential.* The indicator window $\mathbf 1_I$ has $\hat\mu(k)=0$ for $k\ne0$, so DD holds with $\eta=1$ on every subset of $\mathbb Z$
   (that is the exact orthogonality behind the integer proof). For $\theta\in\mathbb Z$ there is no obstruction.
2. *Smooth windows fail already on one long integer block.* If $\sum|\hat\varphi(k)|<\infty$ and $\varphi(\pm\frac12)=0$ (e.g. $\varphi\in C^2_c((-\frac12,\frac12))$, the kind of
   window the decay estimates $\Sigma_1$, $\mathcal J_2'$ use), then $0=\varphi(\frac12)=\sum_k(-1)^k\hat\varphi(k)$ gives $\sum_{k\ne0}|\hat\varphi(k)|\ge\hat\varphi(0)$. So the interior rows of a
   long integer block violate DD for every $\eta>0$. The shifted block is needed only to rule out windows that do not vanish at the
   endpoints, and Lemma 4 shows those have divergent cross sums.
3. *Scope.* Theorem 3 concerns the linear lemma (DD), which is the bound on $R_{j_0}$ for all unimodular $b$. It does **not** show $C(1)=0$, and
   it does not exclude other proofs, for instance row-dependent windows (incompatible with the single test function $F\varphi$ of the
   final step) or a different decomposition. What it shows is that Nazarov's argument cannot be run at $\Delta=1$ with any window, fixed
   or bounded-adapted, and that the obstruction is already visible on two long shifted integer blocks.

#### 1.4.3 Numerical illustration [numerical]

These numbers do not enter the proofs. I computed the best DD margin $\eta^*(M)=\max\min_{j_0}\big(1-j_0\sum_{j\ne j_0}|\hat\varphi(\lambda_j-\lambda_{j_0})|/j\big)$ over windows
that are piecewise constant on $n$ uniform cells, with $|\varphi|\le B$ and $\hat\varphi(0)=1$, on $\Lambda_M^\theta$. Real windows: even ones are optimal among real
windows (replacing $\varphi$ by its even part replaces $\hat\varphi$ by $\operatorname{Re}\hat\varphi$), giving an LP (`p3_lp.py`, HiGHS). Complex windows: an SOCP (`p3_socp.py`,
Clarabel). Discretisation check at $M=16$, $B=2$ (even real): $n=64,128,256,512$ gives $0.32306, 0.32538, 0.32604, 0.32613$.

$\theta=\frac12$, $B=2$, $n=6M$:

| $M$ | even real, $J=0$ | even real, $J=4M$ | complex, $J=0$ |
|---|---|---|---|
| 8 | 0.4718 | 0.5547 | 0.5322 |
| 16 | 0.3229 | 0.4075 | 0.3993 |
| 32 | 0.2235 | 0.2975 | 0.2899 |
| 64 | 0.1577 | 0.2159 | 0.2071 |
| 128 | 0.1123 | 0.1571 | 0.1458 |
| 256 | (solver status $\ne0$) | 0.1152 | 0.1024 |

Dependence on $B$ (even real, $\theta=\frac12$, $J=0$, $n=8M$). The last column is a single integer block of length $2M$ (no shift):

| $M$ | $B=1$ (indicator only) | $B=1.5$ | $B=2$ | $B=4$ | $B=8$ | no shift, $B=1$ |
|---|---|---|---|---|---|---|
| 4 | −0.0585 | 0.6765 | 0.6819 | 0.6955 | 0.7182 | 1.0000 |
| 16 | −0.9102 | 0.3164 | 0.3254 | 0.3529 | 0.3973 | 1.0000 |
| 64 | −1.8056 | 0.1499 | 0.1589 | 0.1861 | 0.2020 | 1.0000 |
| 128 | −2.2521 | 0.1048 | 0.1128 | 0.1339 | 0.1381 | 1.0000 |

The $B=1$ column was checked independently: there the only admissible window is $\mathbf 1_I$, with $\hat\varphi=$ sinc. It decreases by about
$0.45\approx\frac{2\log2}{\pi}$ per doubling of $M$. This is the harmonic divergence of Lemma 4: with $J=0$, the first row of the second block sees
the first block through terms $\approx\frac1{\pi(M-j)}$ with weights $\frac{M+1}{j}$, which sum to $\approx\frac2\pi\log M$. Complex windows with $\theta=\frac14$, $B=2$, $J=0$ ($J=4M$):
$M=8$: 0.6230 (0.6503); 16: 0.5159 (0.5532); 32: 0.4293 (0.4678); 64: 0.3604 (0.3939); 128: 0.3052 (0.3319).

Reading: in every series the best margin decreases steadily with $M$, by a factor of about $0.71$–$0.73$ per doubling for $\theta=\frac12$ and about
$0.83$–$0.85$ for $\theta=\frac14$. This is consistent with Theorem 3(b) ($\eta^*\to0$). The **rate is not determined** by these data and nothing is
claimed about it. A heuristic test-function argument suggests $\eta^*\lesssim1/\log M$, while the fitted local slopes look like a small power of $M$.
Increasing $B$ from 2 to 8 changes little at these sizes. By Theorem 3(c), for fixed $M$ one has $\eta^*\to1$ as $B\to\infty$, but only for very large $B$.
Two solver failures (complex, $\theta=\frac12$: $M=128$ and $M=256$ with $J=4M$) are omitted.

### 1.5 Phase 1 verdict (written before reading any constructor file)

* **P1: [proved].** All three parts, with the explicit bound $C_N(1)\ge2/(\pi NH_N)$, right-continuity of $C$ at every $\Delta_0\ge1$, and $C=\lim_NC_N$.
* **P2: [proved].** $L_N(\Delta)\le\frac2{\pi^2}\log N+O(\log\log N)$ for every $\Delta\in[1,2)$ via $\Lambda_d$, $d=2-2/\log N$; hence $C(\Delta)\le2/\pi^2$.
* **P3: [proved]** in the precise form of Theorem 3. Nazarov's diagonal-dominance lemma (DD) fails at $\Delta=1$ for every fixed window and every
  window family bounded in $L^1$ (a fortiori in $L^\infty$), for every index offset $J$, on $\Lambda_M^\theta$ ($M$ large) for every $\theta\in(0,1)$. The bound cannot
  be dropped, and the obstruction is exactly critical (the cosine window gives margin $0$). The key new ingredient is the endpoint
  lemma (Lemma 4): summability along $\mathbb Z$ and along one half of $\mathbb Z+\theta$ forces the window to vanish at $\pm\frac12$, which forces
  $\sum_{k\ne0}|\hat\mu(k)|\ge\hat\mu(0)$.

*Phase 1 saved before any other file in `targets/mps-inequality/` was opened.*

---------------------------------------------------------------------------------------------------------------------------

## PHASE 2 (comparison with `constructor_A.md`, read only after Phase 1 was saved)

Opened in Phase 2: `targets/mps-inequality/constructor_A.md` (all of §0–§7), and, for a numerical cross-check only,
the `gaps` arrays of `code_A/littlewood_N{8,16,32}.json`. Phase 1 text was not changed after this point. The two edits made
just before Phase 2 (a garbled sentence in §1.4.1, an index rename in the proof of 3(b), the explanation of the $B=1$ column)
were made before `constructor_A.md` was opened.

### 2.1 Claim P1 (A: Theorem 1)

| item | constructor A | this reconstruction | comparison |
|---|---|---|---|
| (a) $C_N(1)>0$ | compactness: translate, extract limits of coefficients and gaps in $[1,\infty]$, split into runs with finite limiting gaps, test one run against $\overline{\operatorname{sgn}g_{c_0}}$, kill the other runs by Riemann–Lebesgue (steps 1–6) | explicit: cosine window and Fact W give $C_N(1)\ge2/(\pi NH_N)$ | different proofs, same statement. I checked A's steps 1–6; all valid (the test function is fixed, the runs separate, the limit run is a nonzero exponential sum). A's proof is not quantitative. |
| (b) monotone | inclusion | inclusion | identical |
| (c) $C(1)=\lim_{\Delta\downarrow1}C(\Delta)$ | fixed $(\Lambda,a)$; $\frac1\Delta\int_{-\Delta/2}^{\Delta/2}|f|\ge C(\Delta)W(a)\ge c_+W(a)$, then let $\Delta\downarrow1$ | the same dilation, written with an explicit modulus $(\kappa-1)N$ | equivalent |
| $C_N$ non-increasing in $N$ | append a frequency with coefficient 0 | append a frequency with coefficient $\varepsilon\to0$ | A's version is cleaner and correct ($a\ne0$ only overall) |

No discrepancy.

### 2.2 Claim P2 (A: Lemmas 2.1, 2.2, Theorem 2)

* **Same construction**: $\lambda_j=gj$, $g=2-2\varepsilon$, $\varepsilon=1/\log N$, all $a_j=1$.
* **Lemma 2.1** (exact identity $\int_I|\sum e_{gj}|=\frac1g[(2m-1)L_N+\int_{\varepsilon\le|s|\le1/2}|D_N|]$): checked by redoing the period bookkeeping. Correct.
* **Lemma 2.2** ($L_N\le\frac4{\pi^2}\log N+\kappa_0$ with $\kappa_0=3-\frac2\pi+\frac4{\pi^2}(1-\log2)=2.48774$): checked parts (i)–(iii) and the arithmetic. Correct.
* **Theorem 2(a),(c)**: A bounds the side-peak tails by $2\int_\varepsilon^{1/2}ds/\sin\pi s=\frac2\pi\log\cot\frac{\pi\varepsilon}2$. That gives the coefficient $\frac1\pi$ in front
  of $\log\log N$. I used $1/\sin\pi u\le1/(2u)$, which gives coefficient $\frac12$. Both are valid upper bounds and both give $O(\log\log N)$. Neither is claimed sharp. My
  Phase 1 remark that the true coefficient for this family is $\frac2{\pi^2}$ is heuristic only.
* **Theorem 2(b)**: $C(\Delta)\le2/\pi^2$ on $[1,2)$; identical conclusion. A's extension $C(\Delta)\le\frac4{\pi^2}(1-\frac1{2m})$ for $\Delta<2m$ is checked correct;
  it goes beyond the claim.
* **Numerical cross-check** (my code `/tmp/mps_blind/crosscheck_A.py`, independent quadrature). I reproduced A's §6.4 values: integer
  $\|D_{256}\|_1=3.23681$ (mine 3.236807); dilation $N=256$, $g=1.814$: 2.21151 (mine 2.211527, consistent with $g$ being rounded); $N=8$, $g=1.788$: 1.40175
  (mine 1.401749); A's Littlewood minimisers for $N=8,16,32$: 1.33354, 1.46491, 1.59929 (mine 1.333540, 1.464905, 1.599288). My values
  $I_N(d_N)-\frac2{\pi^2}\log N=1.158\ldots1.226$ ($N=10^2\ldots10^6$) are consistent with A's bound.

No discrepancy.

### 2.3 Claim P3 (A: §4, Lemma 4.1, Theorems 4–5, Remarks 4.2, 5.1–5.3)

* **Identification of the step.** A's condition $(N_\eta)$ is my DD, read off draft lines 100–170. A's list of steps that survive at $\Delta=1$ (MPS multiplier
  with periodic analytic $H_m$, Bessel bound, $\mathcal J_2''$) and the remark that $\mathcal J_2'$ also needs decay agree with my §1.4.1. A does not mention the draft
  typos at lines 122, 124 and 233; they are harmless.
* **Configuration.** A's two-block configuration $\lambda_{J+i}=i$, $\lambda_{J+M+i}=M+i+\theta$ is my $\Lambda_M^\theta$ translated by 1.
* **Key lemma.** A's Theorem 5(i) ("no $\varphi\in L^\infty$, $\operatorname{supp}\varphi\subset I$, $\hat\varphi(0)=1$, with $\sum_{k\ne0}|\hat\varphi(k)|<1$ and $\sum_{k\ge1}|\hat\varphi(k+\theta)|<\infty$") is
  my Lemma 4, with the same one-sided twisted sum. The proofs differ.
  * A: the twisted periodisation has a jump at $\frac12$. Subtracting the absolutely convergent analytic part leaves a bounded function with
    vanishing positive spectrum and a jump. Its conjugate is an $H^\infty$ boundary function with a jump, which is impossible: Möbius map to the
    half-plane, Poisson integral of the jump $\alpha'+(\beta'-\alpha')\arg w/\pi$, Vitali, homogeneity. This needs $\varphi\in L^\infty$.
  * Mine: one-sided partial sums at the jump point. They grow like $\frac{|s|\sin\pi\theta}{\pi}\log N$, against $o(\log N)$ for the continuous part. This works
    for complex measures.
  * I checked A's steps 1–5 line by line; all valid. ("$g_{1/2}$ is not a.e. continuous" in Theorem 4, Case B2 should read "is not a.e. equal to a
    continuous function"; wording only.)
* **Fixed windows.** A's Theorem 4(ii) shows that every $L^1$ window violates $(N_\eta)$ on *some* configuration chosen by cases: a long integer block (cases A,
  B1), or $\{0\}\cup\pm(\frac12+\mathbb Z_{\ge1})$, a single integer point between two half-integer blocks (case B2). I checked this; it is valid.
  * Coverage difference with the claim's wording: for a fixed window in $L^1\setminus L^\infty$, A does not exhibit failure on *two-block*
    configurations. Theorem 5(iii) needs $\|\varphi\|_\infty\le A$.
  * For bounded fixed windows, A's Theorem 5(iii) with $A=\|\varphi\|_\infty$ gives it. My Theorem 3(a) gives it for every window (any complex measure),
    every $\theta\in(0,1)$, all $M\ge M_0$, uniformly in $J$.
  * Since Nazarov's scheme only uses bounded windows ($|F\varphi|\le\|\varphi\|_\infty/\varepsilon$), this difference does not affect the claim as it matters for the proof.
* **Bounded adapted windows.** A's Theorem 5(iii) is my Theorem 3(b): the same weak-* compactness, and the same two rows (middle row and last row
  of the first block). Differences, neither of which is an error:
  * A fixes $J$ before $M_0$. A's proof in fact gives uniformity in $J$, as stated in mine.
  * A assumes $\|\varphi\|_\infty\le A$; I assume only total variation $\le B$.
* **Extras.**
  * A's Remark 4.2 is an independent route for the *unweighted, universal* version: the Schur test turns uniform DD into an Ingham lower bound at the
    critical length, which fails (A's (F4)). It is valid given (F4), a classical fact (Ingham 1936) that I did not re-derive here.
  * A's Theorem 5(ii) (infinite configuration $\mathbb Z_{\le0}\cup(\theta+\mathbb Z_{\ge1})$) is valid.
  * Mine: Theorem 3(c) (boundedness cannot be dropped: biorthogonal unbounded windows exist), 3(d) (the cosine window is exactly critical), and
    Remark 2 (smooth windows fail on one long block). These agree with A's Remark 5.2 ("in-block dominance … forces the window not to vanish at
    the endpoints").
  * My LP/SOCP margins (§1.4.3) are evidence that A does not have; they are consistent with Theorem 5(iii).
* **Novelty.** Lemma 4 is not new relative to constructor A (A's Theorem 5(i)). Its novelty relative to the literature was not checked by me. The phrase
  "key new ingredient" in my §1.5 should be read as "key ingredient".

### 2.4 Discrepancies (complete list; none affects validity)

1. P3, fixed windows: A's two-block failure statement is proved for bounded windows only. Unbounded $L^1$ windows are handled on other
   configurations (Theorem 4). My Theorem 3(a) closes this for all windows.
2. P3: A's $M_0$ in Theorem 5(iii) is stated for fixed $J$; it can be taken uniform in $J$ by A's own argument.
3. P3: wording in Theorem 4, Case B2 ("not a.e. continuous").
4. P2: different (both valid) constants in front of $\log\log N$ ($\frac1\pi$ in A, $\frac12$ here).
5. Not audited (outside P1–P3): A's (F3) quantitative bound $C(1+\delta)\gtrsim\delta^{15/2}$ (cited from a survey), Proposition 3, Lemma 6, §5, and the
   optimisation numerics of §6 beyond the values cross-checked above.

### 2.5 Verdicts (level 1)

* **P1: VALID.** Independent reconstruction succeeded (with an explicit bound for $C_N(1)$) and agrees with A's Theorem 1.
* **P2: VALID.** Same construction, independently re-derived and numerically confirmed. A's explicit constants were checked.
* **P3: VALID**, for the precise statement: at $\Delta=1$, Nazarov's diagonal-dominance lemma fails for every fixed window and for every
  family of windows with bounded sup-norm (here even bounded total variation), on the configurations $\Lambda_M^\theta$ (two integer blocks of
  length $M$, relative shift $\theta\notin\mathbb Z$) for all large $M$. The mechanism, an endpoint/jump lemma, was reconstructed independently by a different
  proof. The only caveat is discrepancy 1 (A's fixed-window statement on two blocks is for bounded windows), which my Theorem 3(a) removes.
