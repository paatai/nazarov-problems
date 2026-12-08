STATUS: v2 (2026-12-08 11:35 UTC) — complete draft, not yet audited. (b$_c$) proved for every $c<j_{1,1}$ (one diameter, $C=8.1$) and for every $c>0$ ($k$ diameters, $C=8.1k(c)\asymp c$); ratio $\to0$ at radii $c_n/n$, $c_n\to\infty$ (not with fixed $C$); sharp star thresholds $j_{k,1}$ (Barta) and failure of fixed backgrounds; question (a) with fixed $C$ open. Certified numerics confirm thresholds $j_{1,1}$, $j_{2,1}$. Tags: [proved], [conditional on X], [numerical], [failed], [open], [heuristic].

# Constructor B — N083 (P034-Q3): the $1/\log\lambda$ asymmetry beyond $j_{0,1}$

Mechanism B: **kinked backgrounds.** In Theorem A (constructor A / paper) the background is the zonal harmonic $-P_n(\cos\vartheta)$, produced by
the constant mode of the NPS function; it is negative on $B(\mathbf n,c/n)$ only for $c<j_{0,1}$. Here the background is
$-|h|$, where $h$ is a *sectorial* harmonic ($h=\mathrm{Im}(\zeta^k)F_{n,k}$, nodal set = $k$ diameters). $|h|$ is not a spherical harmonic;
it is produced, off thin strips around the nodal diameters, by an entire **jump function** $S\approx\mathrm{sgn}(\mathrm{Im}\,\zeta)$
(an $\mathrm{erf}$ of a $\sinh$, glued by $\bar\partial$ as in NPS) inserted into the transplantation formula of constructor A. On each
sector the background is minus a Dirichlet-type ground state of the sector, so it stays negative up to $c<j_{k,1}$.
This is the "kink" demanded by constraint (ii) / NOTE (F7).

## 0. Results
Notation as in `NOTE.md` §2 and `constructor_A.md` §1–2; $j_{\nu,1}$ = first positive zero of $J_\nu$
($j_{0,1}=2.4048$, $j_{1,1}=3.8317$, $j_{2,1}=5.1356$, $j_{3,1}=6.3802$, $j_{4,1}=7.5883$).

- **Theorem B** [proved, §3]. Let $0<c<j_{1,1}$. There is $n_0(c)$ such that for every $n\ge n_0(c)$ and every $r\in(0,c/n]$ there is
  $u\in\mathcal H_n$, $u\not\equiv0$, $u(\mathbf n)=0$, with
  $$\mathrm{ratio}\big(u,B(\mathbf n,r)\big)\le\frac{4.04}{\log n}\le\frac{8.1}{\log\lambda_n}.$$
  The positive set lies in a strip of width $\asymp r/\log n$ around one diameter. So (b$_c$) holds for every $c<j_{1,1}$; this goes
  beyond $j_{0,1}$ (the limit of Theorem A) and up to $j_{1,1}$.
- **Theorem B$_k$** [proved, §4]. Let $k\ge1$ and $0<c<j_{k,1}$. For $n\ge n_0(k,c)$ and every $r\in(0,c/n]$ there is $u\in\mathcal H_n\setminus\{0\}$,
  $u(\mathbf n)=0$, with $\mathrm{ratio}(u,B(\mathbf n,r))\le 4.04\,k/\log n$ (positive set inside $k$ strips around $k$ equally spaced diameters).
- **Corollary C (every $c$)** [proved, §4]. For every $c>0$, (b$_c$) holds with $C=8.1\,k(c)$, $k(c)=\min\{k\ge1:j_{k,1}>c\}\le\max(1,\lceil c\rceil)$.
  So **question (b$_c$) is YES for every $c>0$**, with $C(c)=O(1+c)$.
- **Corollary D (radii beyond the wavelength)** [proved, §4]. There are $c_n\to\infty$ (non-explicit, slow) and $u_n\in\mathcal H_n\setminus\{0\}$ with
  $u_n(\mathbf n)=0$ and $\mathrm{ratio}(u_n,B(\mathbf n,c_n/n))\le4.04(c_n+1)/\log n\to0$. So the positive fraction can tend to $0$ on caps
  centred at zeros whose radius is $\gg\lambda^{-1/2}$; but this does not give the $C/\log\lambda$ bound with a fixed $C$ (question (a)).
- **Proposition E (sharp thresholds for star patterns; obstruction)** [proved, §5]. A Barta-type lemma: if $f\in\mathcal H_n\setminus\{0\}$ is
  $\le0$ on a connected open set $\Omega$ then $\lambda_1^{D}(\Omega)\ge\lambda_n$. Consequence: if the positive set of $f$ in $B(x,c/n)$ lies
  within (rescaled) distance $w$ of $m$ geodesic rays from $x$ whose largest angular gap is $\alpha\le\pi$, then
  $c\le j_{\pi/\alpha,1}(1-\frac{c^2}{6n^2})^{-1}+w/\sin\frac\alpha2$. For $k$ equally spaced diameters this is $c\le j_{k,1}+o(1)$: the
  thresholds of Theorem B$_k$ are sharp for their sign patterns, and a star of thin veins reaching radius $c/n$ needs $m\ge2\nu(c)$ rays,
  $j_{\nu(c),1}=c$.
- **Proposition F (fixed backgrounds fail)** [proved, §5]. Task suggestion (i) with an $n$-independent (rescaled) background $b$ cannot give
  ratio $\to0$ unless $b\le0$ a.e.; if $b$ also solves $\Delta b+b=0$ this forces $c\le j_{0,1}$ or $b\equiv0$. The kinked backgrounds
  above are the way out: they are $|$harmonic$|$, not harmonic.
- **Open** [§6]: question (a) with a fixed $C$ (is $c_n\to\infty$ possible with ratio $\le C/\log\lambda$?), and any lower bound growing with $K$
  at radius $K/n$. Heuristic: within transplanted-entire-function constructions the ratio is $\gtrsim c/\log n$; conjecture
  $\min\mathrm{ratio}\asymp\min(1,K/\log n)$ at radius $K/n$.
- Numerics [numerical, §7]: the sign pattern of Theorem B (one diameter) holds at $n=600$ for $c=3.0,3.5,3.75$ (certified signs) and fails
  for $c=4.0,4.3$ ($>j_{1,1}$), with the kinked background reproduced to $\le0.12$.

## 1. Tools (recalled or elementary)
Stereographic coordinate $z=(x_1+ix_2)/(1+x_3)=\tan\frac\vartheta2e^{i\varphi}$; $B(\mathbf n,r)=\{|z|\le\tan\frac r2\}$; area element $4(1+|z|^2)^{-2}dm$;
$\mathrm{Area}\,B(\mathbf n,r)=4\pi\varepsilon^2/(1+\varepsilon^2)$, $\varepsilon=\tan\frac r2$. $x:=|z|^2/(1+|z|^2)=\sin^2\frac\vartheta2$.
$F_{n,j}(\xi)={}_2F_1(-n,n+1;1+j;\xi)$, and for a complex polynomial $p$ with $p(0)\in\mathbb R$,
$T_n[p](z)=p(0)P_n(\cos\vartheta)+2\mathrm{Re}\sum_{j\ge1}p_jz^jF_{n,j}(x)$.

- (T1) [constructor A Lemma 2.1 / paper Lemma 3.2; VERIFIED] If $\deg p\le n$ then $T_n[p]\in\mathcal H_n$ and $T_n[p](\mathbf n)=p(0)$.
- (T2) [constructor A Lemma 2.2 / paper Lemma 3.3; VERIFIED] For every polynomial $p$ (any degree) with $p(0)\in\mathbb R$, every $z$ and every
  piecewise $C^1$ path $\gamma$ from $0$ to $z$: $T_n[p](z)=2\mathrm{Re}\,p(z)-p(0)P_n(\cos\vartheta)-2\mathrm{Re}\int_\gamma R_z'(t)p(t)\,dt$,
  $R_z(t)=P_n\big(\frac{1-|z|^2+2t\bar z}{1+|z|^2}\big)$.
- (T3) [paper Lemma 3.4; VERIFIED] $|R_z'(t)|\le\lambda_n|z|\,I_0\big(2\sqrt{\lambda_n|z|\,|t-z|}\big)$. In particular, if $|t|\le|z|\le\varepsilon$ and
  $2\lambda_n\varepsilon^2\le c^2$, then $|R_z'(t)|\le\lambda_n\varepsilon\,I_0(2c)$.

**Lemma 1.1 (Mehler–Heine for $F_{n,j}$)** [proved]. Fix $j\ge0$ and $c>0$, and put $\Lambda_j(y)=j!(2/y)^jJ_j(y)=\sum_{k\ge0}\frac{(-1)^kj!\,(y/2)^{2k}}{k!\,(j+k)!}$.
Then $F_{n,j}(\sin^2\frac y{2n})\to\Lambda_j(y)$ uniformly for $y\in[0,c]$. If $c<j_{j,1}$, then $\min_{[0,c]}\Lambda_j=\Lambda_j(c)>0$.

*Proof.* The $k$-th term of $F_{n,j}(\xi)$, $\xi=\sin^2\frac y{2n}$, is $a_k=\frac{(-n)_k(n+1)_k}{k!(1+j)_k}\xi^k$. Since
$|(-n)_k(n+1)_k|=\prod_{i<k}(\lambda_n-i(i+1))\le\lambda_n^k$ and $\lambda_n\xi\le n(n+1)\frac{y^2}{4n^2}\le\frac{c^2}2$, we have $|a_k|\le(c^2/2)^k/(k!)^2$,
a summable majorant independent of $n,y$. For fixed $k$, $(-n)_k(n+1)_k/n^{2k}\to(-1)^k$ and $(n\sin\frac y{2n})^{2k}\to(y/2)^{2k}$ uniformly on
$[0,c]$, so $a_k\to\frac{(-1)^k(y/2)^{2k}}{k!(1+j)_k}$ uniformly; with $(1+j)_k=(j+k)!/j!$ the limit series is $\Lambda_j$ (DLMF 10.2.2). Uniform
convergence of the sum follows from the uniform majorant. Finally $\frac{d}{dy}(y^{-j}J_j)=-y^{-j}J_{j+1}$ (DLMF 10.6.6) and $J_{j+1}>0$ on
$(0,j_{j+1,1})\supset(0,j_{j,1}]$, so $\Lambda_j$ decreases on $[0,j_{j,1}]$, from $\Lambda_j(0)=1$ to $0$. $\square$

**Lemma 1.2 (erf bounds)** [proved]. (i) If $\mathrm{Re}\,Z>0$ then $|\mathrm{erfc}\,Z|\le e^{-\mathrm{Re}(Z^2)}\min\{1,(\sqrt\pi\,\mathrm{Re}Z)^{-1}\}$.
(ii) For all $Z$, $|\mathrm{erf}\,Z|\le\frac2{\sqrt\pi}|Z|e^{|Z|^2}$. (iii) $\int_0^\infty u\,\mathrm{erfc}(u)\,du=\frac14$.

*Proof.* (i) By Cauchy's theorem (the integrand is entire and $|e^{-u^2}|\le e^{-T^2+|Z|^2}$ on the segment $[T,T+Z]$), $\mathrm{erfc}Z=\frac2{\sqrt\pi}\int_0^\infty e^{-(Z+t)^2}dt$,
and $|e^{-(Z+t)^2}|=e^{-\mathrm{Re}Z^2-2t\mathrm{Re}Z-t^2}$; bound $\int_0^\infty e^{-2t\mathrm{Re}Z-t^2}dt$ by $\frac1{2\mathrm{Re}Z}$ and by $\frac{\sqrt\pi}2$.
(ii) $\mathrm{erf}Z=\frac2{\sqrt\pi}\int_0^1Ze^{-s^2Z^2}ds$ and $|e^{-s^2Z^2}|\le e^{|Z|^2}$. (iii) Integrate by parts: $\int_0^\infty u\,\mathrm{erfc}u\,du=\frac1{\sqrt\pi}\int_0^\infty u^2e^{-u^2}du=\frac14$. $\square$

## 2. The jump function
Fix $A\ge1$. For $\zeta=x+iy\in\mathbb C$ put
$$Z(\zeta)=-2iA\sinh\frac\zeta2,\qquad s(\zeta)=\mathrm{erf}\,Z(\zeta)=-\frac{2iA}{\sqrt\pi}\int_0^\zeta e^{2A^2(\cosh\tau-1)}\cosh\frac\tau2\,d\tau .$$
Elementary identities: $\mathrm{Re}\,Z=2A\cosh\frac x2\sin\frac y2$, $\ \mathrm{Re}(Z^2)=2A^2(1-\cosh x\cos y)$ (expand $\sinh\frac\zeta2=\sinh\frac x2\cos\frac y2+i\cosh\frac x2\sin\frac y2$);
$s(\bar\zeta)=-\overline{s(\zeta)}$, $s(-\zeta)=-s(\zeta)$; $s(iy)=\mathrm{erf}(2A\sin\frac y2)$. So $|e^{-Z^2}|=e^{2A^2(\cosh x\cos y-1)}$ is huge where $\cosh x\cos y>1$
(inside the strip $|y|<\pi/2$, away from an X-shaped neighbourhood of $0$), and $s\approx\pm1$ where $\cos y\le0$ (Lemma 1.2(i)).
The strips $|y-2\pi m|<\pi/2$, $m\ne0$, where $s$ is also huge, are removed by NPS's $\bar\partial$-gluing:

Let $\chi\in C^\infty(\mathbb R)$ be even, $0\le\chi\le1$, $\chi=1$ on $[-\frac{2\pi}3,\frac{2\pi}3]$, $\chi=0$ off $(-\frac{4\pi}3,\frac{4\pi}3)$, $|\chi'|\le1$ (possible: the
transition has length $2\pi/3>2$). Put
$$g(w)=\tfrac i2\chi'(\mathrm{Im}\,w)\big(s(w)-\mathrm{sgn}\,\mathrm{Im}\,w\big),\qquad v(\zeta)=\frac1\pi\int_{\mathbb C}\frac{g(w)}{\zeta-w}\,dm(w),$$
$$S(\zeta)=\chi(\mathrm{Im}\,\zeta)\,s(\zeta)+\big(1-\chi(\mathrm{Im}\,\zeta)\big)\,\mathrm{sgn}(\mathrm{Im}\,\zeta)-v(\zeta).$$
($g$ is supported in $L=\{\frac{2\pi}3\le|\mathrm{Im}\,w|\le\frac{4\pi}3\}$, and $(1-\chi(\mathrm{Im}\zeta))\mathrm{sgn}(\mathrm{Im}\zeta)$ is smooth since $1-\chi=0$ near $\mathbb R$.)

**Lemma 2.1 (jump function)** [proved]. $S$ is entire, $S(\bar\zeta)=-\overline{S(\zeta)}$ (so $iS$ has real Taylor coefficients), and with
$$\eta_A:=\frac{2.2\,e^{-2A^2}+4.9\,e^{-3A^2}}{A},$$
- (S1) $|\zeta|\,|S(\zeta)-\mathrm{sgn}(\mathrm{Im}\,\zeta)|\le\eta_A$ whenever $|\mathrm{Im}\,\zeta|\ge\pi/2$;
- (S2) $|S(i\sigma y)-\sigma|\le\mathrm{erfc}(2Ay/\pi)+0.9\,e^{-3A^2}/A$ for $0\le y\le\pi/2$, $\sigma=\pm1$;
- (S3) $|S(\zeta)|\le5A\,e^{|\zeta|/2}\exp(4A^2e^{|\zeta|})$ for all $\zeta$;
- (S4) for $k\ge1$ let $S_k(\zeta)=(-1)^{k-1}\prod_{l=0}^{k-1}S(e^{-i\pi l/k}\zeta)=\sum_jS_{k,j}\zeta^j$. There is $j_1(k,A)$ with
  $|S_{k,j}|\le(27/(16\log j))^j$ for $j\ge j_1(k,A)$.

*Proof.* *Bounds for $g$.* On $L$ we have $\cos y\le-\frac12$ and $\sin\frac{|y|}2\ge\frac{\sqrt3}2$. For $w=x+iy\in L$, $y>0$: $\mathrm{Re}Z\ge\sqrt3A\cosh\frac x2>0$ and
$\mathrm{Re}Z^2\ge2A^2+A^2\cosh x$, so by Lemma 1.2(i) $|s(w)-1|\le e^{-2A^2-A^2\cosh x}/(\sqrt{3\pi}A)$; for $y<0$ the same holds for $|s(w)+1|$
by $s(\bar w)=-\overline{s(w)}$. Hence $|g(w)|\le\gamma(x):=\frac{e^{-2A^2-A^2\cosh x}}{2\sqrt{3\pi}A}$ on $L$. Using $\cosh x\ge1+\frac{x^2}2$, $|w|\le|x|+\frac{4\pi}3$ on $L$,
$\int e^{-A^2x^2/2}dx=\sqrt{2\pi}/A$, $\int|x|e^{-A^2x^2/2}dx=2/A^2$, $\max|x|e^{-A^2x^2/2}=1/(A\sqrt e)$, the width $\frac{4\pi}3$ of $L$ (two layers of width
$\frac{2\pi}3$) and $A\ge1$:
$\|g\|_\infty\le0.163\,e^{-3A^2}/A$, $\|g\|_1\le1.71\,e^{-3A^2}/A^2$, $\|wg\|_\infty\le0.79\,e^{-3A^2}/A$, $\|wg\|_1\le8.6\,e^{-3A^2}/A^2$.
(E.g. $\|g\|_1\le\frac{4\pi}3\int\gamma\le\frac{4\pi}3\cdot\frac{e^{-3A^2}\sqrt{2\pi}}{2\sqrt{3\pi}A^2}=1.710\frac{e^{-3A^2}}{A^2}$;
$\|wg\|_\infty\le\frac{e^{-3A^2}}{2\sqrt{3\pi}A}(\frac1{\sqrt e}+\frac{4\pi}3)=0.782\frac{e^{-3A^2}}A$;
$\|wg\|_1\le\frac{4\pi}3\cdot\frac{e^{-3A^2}}{2\sqrt{3\pi}A}(\frac2{A^2}+\frac{4\pi}3\frac{\sqrt{2\pi}}A)\le8.53\frac{e^{-3A^2}}{A^2}$.)

*Bounds for $v$.* Splitting $\{|w-\zeta|<1\}$ and its complement, $|v|\le2\|g\|_\infty+\|g\|_1/\pi\le0.88\,e^{-3A^2}/A$. Using $|\zeta|\le|\zeta-w|+|w|$,
$|\zeta v(\zeta)|\le\frac1\pi\|g\|_1+\frac1\pi\int\frac{|wg(w)|}{|\zeta-w|}dm\le\frac{\|g\|_1+\|wg\|_1}\pi+2\|wg\|_\infty\le4.9\,e^{-3A^2}/A$.

*Holomorphy.* $g\in L^1\cap L^\infty$, and $E(\zeta)=1/(\pi\zeta)$ is a fundamental solution of $\partial_{\bar\zeta}$, so $v=E*g$ is continuous and
$\partial_{\bar\zeta}v=g$ in $\mathcal D'(\mathbb C)$. The function $\chi s+(1-\chi)\mathrm{sgn}$ is smooth with $\partial_{\bar\zeta}$ equal to $\frac i2\chi'(\mathrm{Im}\zeta)(s-\mathrm{sgn})=g$
(on the support of $\chi'$, $\mathrm{sgn}\,\mathrm{Im}\zeta$ is locally constant; $s$ is entire). So $\partial_{\bar\zeta}S=0$ in $\mathcal D'$ and the continuous function
$S$ is entire (Weyl's lemma). This is the argument of NPS §6.1 (constructor A Lemma 3.1). *Symmetry:* $\chi$ even gives
$g(\bar w)=-\overline{g(w)}$, hence $v(\bar\zeta)=-\overline{v(\zeta)}$ (substitute $w\mapsto\bar w$) and $S(\bar\zeta)=-\overline{S(\zeta)}$; then $S_j\in i\mathbb R$.

(S1) Take $y=\mathrm{Im}\zeta\ge\pi/2$ (the case $y\le-\pi/2$ follows by symmetry). If $y\ge\frac{4\pi}3$, $S-1=-v$ and $|\zeta||S-1|\le4.9e^{-3A^2}/A$. If
$\frac\pi2\le y\le\frac{4\pi}3$: $S-1=\chi(s-1)-v$, and $\cos y\le0$, $\sin\frac y2\ge\sin\frac\pi4$ give $\mathrm{Re}Z^2\ge2A^2$, $\mathrm{Re}Z\ge\sqrt2A\cosh\frac x2$, so
$|s-1|\le e^{-2A^2}/(\sqrt{2\pi}A\cosh\frac x2)$; with $|\zeta|\le|x|+\frac{4\pi}3$ and $\frac{|x|}{\cosh(x/2)}\le2\max_u\frac u{\cosh u}=1.3255$:
$|\zeta||s-1|\le\frac{(1.3255+4.1888)e^{-2A^2}}{2.5066\,A}\le\frac{2.2e^{-2A^2}}A$. Add $|\zeta v|$.
(S2) For $0\le y\le\frac\pi2$, $\chi(y)=1$ and $S(iy)=\mathrm{erf}(2A\sin\frac y2)-v(iy)$; $1-\mathrm{erf}(2A\sin\frac y2)=\mathrm{erfc}(2A\sin\frac y2)\le\mathrm{erfc}(2Ay/\pi)$
since $\sin\frac y2\ge\frac y\pi$ on $[0,\pi]$. For $\sigma=-1$ use the symmetry.
(S3) $|S|\le|s|+1+\|v\|_\infty$, $|Z|\le2A|\sinh\frac\zeta2|\le2A\cosh\frac x2\le2Ae^{|\zeta|/2}$, and Lemma 1.2(ii): $|S|\le\frac{4A}{\sqrt\pi}e^{|\zeta|/2}e^{4A^2e^{|\zeta|}}+2\le5Ae^{|\zeta|/2}e^{4A^2e^{|\zeta|}}$.
(S4) By (S3), $|S_k|\le(5A)^ke^{kr/2}\exp(4kA^2e^r)$ on $|\zeta|=r$. Cauchy's inequality with $r_j=\log j-\log\log j-\log(4kA^2)$ (so $4kA^2e^{r_j}=j/\log j$)
gives $|S_{k,j}|\le(5A)^kj^{k/2}e^{j/\log j}r_j^{-j}$ once $r_j>0$. For $j\ge j_1(k,A)$ we have $r_j\ge\frac23\log j$ and $((5A)^kj^{k/2})^{1/j}e^{1/\log j}\le\frac98$, hence
$|S_{k,j}|\le(\frac98\cdot\frac3{2\log j})^j=(\frac{27}{16\log j})^j$. $\square$

## 3. One diameter: proof of Theorem B
**Parameters.** Fix $c\in(0,j_{1,1})$; $\mu:=\Lambda_1(c)=2J_1(c)/c>0$ (Lemma 1.1), $I:=I_0(2c)$. Choose $A=A(c)\ge1$ with
- (A1) $\big(2+(1+\frac\pi2)c^2I\big)\eta_A\le\pi\mu/8$;
- (A2) $c^2I\big(\frac{\pi^2}{16A^2}+\frac{\pi^2}8\cdot0.9\frac{e^{-3A^2}}A\big)\le\pi\mu/8$.

Let $\rho_n=\frac12\log n$, $\varepsilon_n=\tan\frac c{2n}$, $\tau_n=6.4\rho_n(27/32)^n$, and choose $n_0(c)$ such that every $n\ge n_0(c)$ satisfies:
(N1) $n\ge j_1(1,A)$ and $\log n\ge\pi$ (so $\rho_n\ge\frac\pi2>1$); (N2) $\varepsilon_n\le\frac1{10}$ and $2\lambda_n\varepsilon_n^2\le c^2$; (N3) $F_{n,1}(\sin^2\frac\vartheta2)\ge\mu/2$ for
$0\le\vartheta\le c/n$ (Lemma 1.1); (N4) $(2+(1+\pi)c^2I)\tau_n\le\pi\mu/16$. All hold for large $n$ ($\lambda_n\varepsilon_n^2\to c^2/4$).

**Construction.** Let $n\ge n_0(c)$, $0<r\le c/n$, $\varepsilon=\tan\frac r2\le\varepsilon_n$, $\rho=\rho_n$. Put
$$f(t)=i\zeta S(\zeta)\big|_{\zeta=\rho t/\varepsilon}=\sum_{j\ge1}iS_{j-1}(\rho/\varepsilon)^jt^j,\qquad f_n=\sum_{j=1}^n iS_{j-1}(\rho/\varepsilon)^jt^j,\qquad u=T_n[f_n].$$
$f_n$ has real coefficients, degree $\le n$ and $f_n(0)=0$; by (T1) $u\in\mathcal H_n$ and $u(\mathbf n)=0$. ($S_j=S_{1,j}$.)
*Tail.* For $|t|\le\varepsilon$: $|f(t)-f_n(t)|\le\sum_{j>n}|S_{j-1}|\rho^j=\rho\sum_{m\ge n}|S_m|\rho^m\le\rho\sum_{m\ge n}(\frac{27\rho}{16\log m})^m\le\rho\sum_{m\ge n}(\frac{27}{32})^m=\tau_n$,
by (S4) ($m\ge n\ge j_1$) and $\rho=\frac12\log n\le\frac12\log m$.

**Proposition 3.1.** Let $|z|\le\varepsilon$ with $|\mathrm{Im}(\rho z/\varepsilon)|\ge\pi/2$. Then $u(z)\le-3\pi\mu/16$.

*Proof.* Put $\zeta_1=\rho z/\varepsilon$ ($|\zeta_1|\le\rho$), $\sigma=\mathrm{sgn}\,\mathrm{Im}\zeta_1$, and $q(t)=i\sigma\rho t/\varepsilon$ (degree 1, $q(0)=0$).
*(a) Background.* $T_n[q](z)=2\mathrm{Re}\big(i\sigma\zeta_1F_{n,1}(x)\big)=-2|\mathrm{Im}\zeta_1|F_{n,1}(x)\le-\pi\mu/2$, by (N3), since $F_{n,1}(x)$ is real and
$\vartheta=2\arctan|z|\le r\le c/n$.
*(b) Identity.* $f_n-q$ is a polynomial vanishing at $0$, so by (T2), for every path $\gamma$ from $0$ to $z$,
$u(z)-T_n[q](z)=T_n[f_n-q](z)=2\mathrm{Re}(f_n-q)(z)-2\mathrm{Re}\int_\gamma R_z'(t)(f_n-q)(t)\,dt$.
*(c) Endpoint.* $|f(z)-q(z)|=|\zeta_1||S(\zeta_1)-\sigma|\le\eta_A$ by (S1). So $|2\mathrm{Re}(f_n-q)(z)|\le2\eta_A+2\tau_n$.
*(d) Path.* Let $\Gamma=[0,i\sigma\frac\pi2]\cup[i\sigma\frac\pi2,\zeta_1]$ and $\gamma=\frac\varepsilon\rho\Gamma$. Since $\frac\pi2\le|\mathrm{Im}\zeta_1|\le|\zeta_1|$ and discs are convex,
$\Gamma\subset\overline D(0,|\zeta_1|)$, so $|t|\le|z|\le\varepsilon$ on $\gamma$ and (T3) gives $|R_z'(t)|\le\lambda_n\varepsilon I$ (by (N2), $2\lambda_n\varepsilon^2\le c^2$). At
$t=\varepsilon\zeta/\rho$, $|f(t)-q(t)|=|\zeta||S(\zeta)-\sigma|$. On the first segment ($\zeta=i\sigma y$, $0\le y\le\frac\pi2$), by (S2) and Lemma 1.2(iii),
$\int|\zeta||S-\sigma|\,|d\zeta|\le\int_0^\infty y\,\mathrm{erfc}(\frac{2Ay}\pi)dy+\frac{\pi^2}8\cdot0.9\frac{e^{-3A^2}}A=\frac{\pi^2}{16A^2}+\frac{\pi^2}8\cdot0.9\frac{e^{-3A^2}}A$. On the second segment
$\mathrm{Im}\zeta$ moves monotonically from $\sigma\frac\pi2$ to $\mathrm{Im}\zeta_1$, so $|\mathrm{Im}\zeta|\ge\frac\pi2$ and $|\zeta||S-\sigma|\le\eta_A$ by (S1); its length is
$\le|\zeta_1|+\frac\pi2\le\rho+\frac\pi2$. The truncation adds at most $\tau_n\,\mathrm{length}(\Gamma)\le\tau_n(\rho+\pi)$. With $|dt|=\frac\varepsilon\rho|d\zeta|$ and $\rho>1$:
$$\Big|2\int_\gamma R_z'(f_n-q)\,dt\Big|\le\frac{2\lambda_n\varepsilon^2I}{\rho}\Big[\frac{\pi^2}{16A^2}+\frac{0.9\pi^2e^{-3A^2}}{8A}+(\rho+\tfrac\pi2)\eta_A+(\rho+\pi)\tau_n\Big]
\le c^2I\Big[\frac{\pi^2}{16A^2}+\frac{0.9\pi^2e^{-3A^2}}{8A}\Big]+(1+\tfrac\pi2)c^2I\eta_A+(1+\pi)c^2I\tau_n .$$
*(e) Sum.* By (a)–(d), (A1), (A2), (N4): $u(z)\le-\frac{\pi\mu}2+\big(2+(1+\frac\pi2)c^2I\big)\eta_A+c^2I[\dots]+\big(2+(1+\pi)c^2I\big)\tau_n\le-\frac{\pi\mu}2+\frac{\pi\mu}8+\frac{\pi\mu}8+\frac{\pi\mu}{16}=-\frac{3\pi\mu}{16}$. $\square$

**Proof of Theorem B.** $u\not\equiv0$: $z=i\varepsilon$ gives $\zeta_1=i\rho$ with $|\mathrm{Im}\zeta_1|=\rho\ge\frac\pi2$ by (N1), so $u(i\varepsilon)\le-3\pi\mu/16<0$. By Proposition 3.1, $\{u>0\}\cap B(\mathbf n,r)\subset\Sigma:=\{|z|\le\varepsilon,\ |\mathrm{Im}z|<\frac{\pi\varepsilon}{2\rho}\}$,
whose Euclidean area is $\le2\varepsilon\cdot\frac{\pi\varepsilon}\rho$. The area element is $\le4\,dm$ and $\mathrm{Area}B(\mathbf n,r)=\frac{4\pi\varepsilon^2}{1+\varepsilon^2}$, so
$$\mathrm{ratio}(u,B(\mathbf n,r))\le\frac{4\cdot2\pi\varepsilon^2/\rho}{4\pi\varepsilon^2/(1+\varepsilon^2)}=\frac{2(1+\varepsilon^2)}\rho=\frac{4(1+\varepsilon^2)}{\log n}\le\frac{4.04}{\log n}.$$
Finally $\log\lambda_n\le2\log n+\frac1n$, so $4.04\log\lambda_n\le8.08\log n+\frac{4.04}n\le8.1\log n$ for $n\ge n_0$. $\blacksquare$

**Remarks.** (1) *Where $c<j_{1,1}$ enters:* only in (N3) (and in $\mu>0$ for (A1)–(A2)). For $c>j_{1,1}$, $F_{n,1}(x)\to\Lambda_1(n\vartheta)<0$ on the annulus
$j_{1,1}<n\vartheta<\min(c,j_{1,2})$ ($j_{1,2}=7.0156$, second zero of $J_1$) and the background $-2|\mathrm{Im}\zeta|F_{n,1}$ is positive there off the strip; the proof of Proposition 3.1 (which never used the sign of
$F_{n,1}$ except in (a)) then shows $u>0$ on that part of the annulus for large $A$ and $n$, exactly as in the paper's Proposition 7.1 (a statement about this
construction only). Numerically the transition is at $j_{1,1}$ (§7). By Proposition E the threshold $j_{1,1}$ is sharp for every harmonic whose positive set lies in a thin strip around a diameter.
(2) *Shape.* Off the strip, $u\approx-2|\mathrm{Im}\zeta|F_{n,1}(x)$; in the wavelength variable $Y=|Y|e^{i\varphi}$ ($\vartheta\approx|Y|/n$, so $\zeta_1\approx\frac\rho cY$ when $r=c/n$) and after division by $2\rho/c$ this is
$\approx-|Y_2|\,\Lambda_1(|Y|)=-2|J_1(|Y|)\sin\varphi|$, i.e. minus the (reflected) Dirichlet ground state of the half-discs. It solves $\Delta b+b=0$ off the diameter and its
normal derivative jumps across it: the kink required by constraint (ii) (paper Prop. 7.2). Inside the strip $u$ is of size up to $\approx\exp(4A^2\sqrt n)$ [heuristic].
(3) *Constants.* As in paper Remark 5.1, $\rho=(1-\eta)\log n$ gives $\mathrm{ratio}\le(2+o(1))/((1-\eta)\log n)$. One $u$ serves all radii in $[r/K,r]$ with
$(4K+o(1))/\log n$ (same proof as paper Remark 5.2: the strip through the centre has area fraction $\le2(1+\varepsilon'^2)/\rho'$ in the smaller disc).
(4) *Comparison with Theorem A.* There the background comes from the constant term of the NPS function and the path integral is negligible; here the
background comes from the linear term $i\zeta$ multiplied by the jump function, and the path integral of $f-q$ is negligible because $S\approx\sigma$ along a path that
crosses the strip only on the short segment $[0,i\sigma\pi/2]$, where $S$ is controlled by (S2).

## 4. $k$ diameters: Theorem B$_k$, every $c$, growing radii
Fix $k\ge2$ ($k=1$ is §3). Lines $L_l=e^{i\pi l/k}\mathbb R$ ($0\le l<k$), strips $\Omega_l=\{|\mathrm{Im}(e^{-i\pi l/k}\zeta)|<\frac\pi2\}$, $O=\mathbb C\setminus\bigcup_l\Omega_l$.
Sectors $V_j=\{j\pi/k<\arg\zeta<(j+1)\pi/k\}$, $0\le j<2k$; $s_0=\frac{\pi/2}{\sin(\pi/(2k))}\in[k,\frac{\pi k}2]$; $P_j=s_0e^{i(j+\frac12)\pi/k}$.

**Lemma 4.1 (geometry)** [proved]. (i) $O=\bigcup_jT_j$, $T_j:=P_j+\overline V_j$. (ii) $P_j$ is the point of $T_j$ nearest to $0$. (iii) For $\zeta=re^{i\theta}\in T_j$:
$|\mathrm{Im}\,\zeta^k|\ge kr^{k-1}$, $\mathrm{sgn}\,\mathrm{Im}\,\zeta^k=(-1)^j=:\sigma_j$, and $r\ge s_0\ge1$.

*Proof.* (i) A point of $O$ lies on no $L_l$, so in some $V_j$. Since the lines are equally spaced, the angularly nearest lines to $\zeta\in V_j$ are the two
bounding lines of $V_j$, and $\mathrm{dist}(\zeta,L_l)=r|\sin(\theta-\pi l/k)|$ is increasing in the angular distance ($\le\pi/2$); so $\zeta\in V_j$ is in $O$ iff its
distance to both bounding lines is $\ge\pi/2$, i.e. iff $\zeta-P_j\in\overline V_j$ ($P_j$ is at distance $s_0\sin\frac\pi{2k}=\frac\pi2$ from both bounding lines).
(ii) For $w\in\overline V_j$, $\mathrm{Re}(e^{-i(j+\frac12)\pi/k}w)\ge|w|\cos\frac\pi{2k}\ge0$, so $|P_j+w|\ge s_0$. (iii) Let $\alpha\in(0,\frac\pi{2k}]$ be the angular distance
from $\theta$ to the nearer bounding line. Then $r\sin\alpha\ge\frac\pi2$, so $\alpha\ge\frac\pi{2r}$, and $|\sin k\theta|=\sin k\alpha\ge\frac2\pi k\alpha\ge\frac kr$. The sign:
$\sin k\theta=(-1)^j\sin(k\theta-j\pi)$ with $k\theta-j\pi\in(0,\pi)$. Finally $r\ge s_0$ by (ii), and $s_0\ge k$ as $\sin x\le x$. $\square$

**The function.** $S_k(\zeta)=(-1)^{k-1}\prod_{l=0}^{k-1}S(e^{-i\pi l/k}\zeta)$ (Lemma 2.1 (S4)). Using $S(\bar w)=-\overline{S(w)}$, $S$ odd, and
$e^{i\pi l/k}=-e^{-i\pi(k-l)/k}$, one checks $\prod_lS(e^{i\pi l/k}\zeta)=(-1)^{k-1}\prod_lS(e^{-i\pi l/k}\zeta)$, hence $S_k(\bar\zeta)=-\overline{S_k(\zeta)}$ and $iS_{k,j}\in\mathbb R$.
By the product identity $\prod_{l=0}^{k-1}\sin(\theta-\frac{\pi l}k)=(-1)^{k-1}2^{1-k}\sin k\theta$, the product of the signs $\mathrm{sgn}\,\mathrm{Im}(e^{-i\pi l/k}\zeta)$ times $(-1)^{k-1}$ is
$\mathrm{sgn}\,\mathrm{Im}\,\zeta^k$. On $O$ every factor obeys (S1) ($|\mathrm{Im}(e^{-i\pi l/k}\zeta)|=\mathrm{dist}(\zeta,L_l)\ge\frac\pi2$), so telescoping ($|\prod a_l-\prod b_l|\le k\delta(1+\delta)^{k-1}$
if $|b_l|=1$, $|a_l-b_l|\le\delta=\eta_A/r$, $r\ge1$) gives
$$|\zeta|^k\,|S_k(\zeta)-\sigma_j|\le k\,r^{k-1}\eta_A',\qquad \eta'_A:=\eta_A(1+\eta_A)^{k-1}\qquad(\zeta\in T_j). \tag{4.1}$$

**Parameters.** Fix $c\in(0,j_{k,1})$; $\mu_k:=\Lambda_k(c)=k!(2/c)^kJ_k(c)>0$ (Lemma 1.1), $I=I_0(2c)$. Choose $A\ge1$ with
(A1$_k$) $2(1+c^2I)\eta'_A\le\mu_k/4$. Put $M_k:=\max_{|\zeta|\le s_0}|S_k|\le(5A)^ke^{ks_0/2}\exp(4kA^2e^{s_0})$ (by (S3)), $\rho_n=\frac12\log n$,
$\tau_n=7\rho_n^k(0.85)^{n-k+1}$. Choose $n_0(k,c)$ such that for $n\ge n_0$: (N1$_k$) $\rho_n\ge s_0$, $n-k+1\ge j_1(k,A)$, $\log n\le1.0074\log(n-k+1)$;
(N2) as in §3; (N3$_k$) $F_{n,k}(\sin^2\frac\vartheta2)\ge\mu_k/2$ for $\vartheta\le c/n$; (N4$_k$) $(2+3c^2I)\tau_n\le k\mu_k/8$; (N5$_k$) $c^2I\,s_0^{k+1}(M_k+1)\le k\mu_k\rho_n/8$.

**Theorem B$_k$** [proved]. For $n\ge n_0(k,c)$, $0<r\le c/n$, $\varepsilon=\tan\frac r2$, let $f(t)=i\zeta^kS_k(\zeta)|_{\zeta=\rho_nt/\varepsilon}$, $f_n$ its Taylor polynomial of degree
$n$, $u=T_n[f_n]$. Then $u\in\mathcal H_n$, $u(\mathbf n)=0$, $u\not\equiv0$, $u\le-\frac k2\mu_k|\zeta_1|^{k-1}<0$ at every $z\in B(\mathbf n,r)$ with $\zeta_1=\rho_nz/\varepsilon\in O$, and
$\mathrm{ratio}(u,B(\mathbf n,r))\le\frac{2k(1+\varepsilon^2)}{\rho_n}\le\frac{4.04\,k}{\log n}\le\frac{8.1\,k}{\log\lambda_n}$.

*Proof.* $f_n$ has real coefficients, $f_n(0)=0$, degree $\le n$: (T1) gives $u\in\mathcal H_n$, $u(\mathbf n)=0$. *Tail:* for $|t|\le\varepsilon$,
$|f-f_n|\le\rho^k\sum_{m\ge n-k+1}|S_{k,m}|\rho^m\le\rho^k\sum_{m\ge n-k+1}(\frac{27\cdot1.0074}{32})^m\le\tau_n$ by (S4), (N1$_k$). Fix $z$ with $\zeta_1\in T_j$, $r_1:=|\zeta_1|\in[s_0,\rho]$,
and $q(t)=i\sigma_j\zeta^k$. *Background:* $T_n[q](z)=-2\sigma_j\mathrm{Im}(\zeta_1^k)F_{n,k}(x)=-2|\mathrm{Im}\zeta_1^k|F_{n,k}(x)\le-k\mu_kr_1^{k-1}$ (Lemma 4.1(iii), (N3$_k$)).
*Endpoint:* by (4.1), $|2\mathrm{Re}(f_n-q)(z)|\le2kr_1^{k-1}\eta'_A+2\tau_n$. *Path:* $\Gamma=[0,P_j]\cup[P_j,\zeta_1]\subset\overline D(0,r_1)$ (Lemma 4.1(ii), convexity), so
(T3) applies on $\gamma=\frac\varepsilon\rho\Gamma$ and $|2\int_\gamma R_z'(f_n-q)dt|\le\frac{c^2I}\rho\int_\Gamma|f_n-q|\,|d\zeta|$. On $[0,P_j]$: $|f-q|\le s_0^k(M_k+1)$, length $s_0$.
On $[P_j,\zeta_1]\subset T_j$: $|f-q|\le kr_1^{k-1}\eta'_A$ by (4.1), length $\le2r_1\le2\rho$. Truncation: $\tau_n\cdot\mathrm{length}(\Gamma)\le3\rho\tau_n$. Hence
$$u(z)\le-k\mu_kr_1^{k-1}+2(1+c^2I)kr_1^{k-1}\eta'_A+\frac{c^2I}{\rho}s_0^{k+1}(M_k+1)+(2+3c^2I)\tau_n\le-k\mu_kr_1^{k-1}\big(1-\tfrac14-\tfrac18-\tfrac18\big),$$
by (A1$_k$), (N5$_k$), (N4$_k$) and $r_1^{k-1}\ge1$. $u\not\equiv0$: $\zeta_1=\rho e^{i\pi/(2k)}\in T_0$ by (N1$_k$). *Area:* $\{u>0\}\cap B(\mathbf n,r)\subset\bigcup_l\frac\varepsilon\rho\Omega_l\cap\{|t|\le\varepsilon\}$,
Euclidean area $\le k\cdot2\varepsilon\cdot\frac{\pi\varepsilon}\rho$; as in §3, $\mathrm{ratio}\le\frac{2k(1+\varepsilon^2)}\rho$. $\blacksquare$

*Remarks.* (1) Off the strips $u\approx-2|\mathrm{Im}\zeta_1^k|F_{n,k}$; rescaled, $\propto-|J_k(|Y|)\sin k\varphi|$: minus the reflected Dirichlet ground state of the sectors of
opening $\pi/k$, whose radius-$c$ eigenvalue is $(j_{k,1}/c)^2$. This is why $j_{k,1}$ appears, and it is sharp (Corollary 5.4). (2) This realizes constructor A's
prediction (C4) "$c<j_{m/2,1}$ with $m$ veins" for $m=2k$ (veins = $2k$ rays), without sub-lemma V: the $\bar\partial$-glued $S$ and the product $S_k$ replace
slit-disc approximation. One diameter ($m=2$) already beats the single-slit value $\pi=j_{1/2,1}$. (3) As in §3 Remark (3), $\rho=(1-\eta)\log n$ gives
$\mathrm{ratio}\le(2k+o(1))/((1-\eta)\log n)$.

**Corollary C** [proved]. For every $c>0$ let $k(c)=\min\{k\ge1:j_{k,1}>c\}$. Since $j_{\nu,1}>\nu$ (Watson §15.3), $k(c)\le\max(1,\lceil c\rceil)$; since
$j_{k,1}=k+1.8557k^{1/3}+O(k^{-1/3})$, $k(c)=c-(1.856+o(1))c^{1/3}$. Theorem B ($k=1$) / B$_k$ give: for $n\ge n_0(k(c),c)$ and all $r\le c/n$ there is
$u\in\mathcal H_n\setminus\{0\}$, $u(\mathbf n)=0$, $\mathrm{ratio}(u,B(\mathbf n,r))\le8.1k(c)/\log\lambda_n$. In particular (b$_c$) holds for **every** $c>0$, and
question (b) is answered for every $K$ with $C=8.1\,k(K)$.

**Corollary D (radii $c_n/n$, $c_n\to\infty$)** [proved]. Let $N_k:=\max_{k'\le k}n_0(k',j_{k',1}-1)$ and, for $n\ge N_1$, $k_n:=\max\{k\le\max(1,\log\log n):N_k\le n\}$,
$c_n:=j_{k_n,1}-1$. Then $k_n\to\infty$, $c_n\to\infty$, $k_n\le c_n+1$, and Theorem B$_{k_n}$ gives $u_n\in\mathcal H_n\setminus\{0\}$ with $u_n(\mathbf n)=0$ and
$\mathrm{ratio}(u_n,B(\mathbf n,c_n/n))\le\frac{4.04k_n}{\log n}\le\frac{4.04(c_n+1)}{\log n}\le\frac{4.04\log\log n}{\log n}\to0$.
($n_0(k,c)$ is explicit in principle, (N5$_k$) forcing $\log n\gtrsim\exp(4kA^2e^{s_0})$, so $c_n$ grows like an iterated logarithm.)
This is not question (a) with a fixed $C$: $\mathrm{ratio}\cdot\log\lambda_n\le8.1k_n\to\infty$ in our bound.

## 5. Obstructions
**Lemma 5.1 (Barta-type)** [proved; classical]. Let $\Omega\subset\mathbb S^2$ be open and connected, $f\in\mathcal H_n\setminus\{0\}$, $f\le0$ on $\Omega$. Then $f<0$ on $\Omega$
and $\lambda_1^D(\Omega):=\inf\{\int|\nabla\phi|^2/\int\phi^2:\phi\in C_c^\infty(\Omega)\setminus0\}\ge\lambda_n$. No regularity of $\partial\Omega$ is needed.

*Proof.* $w=-f\ge0$ satisfies $\Delta w=-\lambda_nw\le0$; $w\not\equiv0$ on $\Omega$ (real analyticity), so $w>0$ on $\Omega$ by the strong minimum principle for
superharmonic functions. For $\phi\in C_c^\infty(\Omega)$ write $\phi=w\psi$, $\psi\in C_c^\infty(\Omega)$. Then
$\int|\nabla\phi|^2=\int w^2|\nabla\psi|^2+\int\nabla w\cdot\nabla(w\psi^2)=\int w^2|\nabla\psi|^2+\lambda_n\int\phi^2\ge\lambda_n\int\phi^2$. $\square$

**Lemma 5.2 (metric comparison)** [proved]. Let $U\subset D(0,c)\subset\mathbb R^2\cong T_x\mathbb S^2$ be open, $n>c/\pi$, $U_n=\exp_x(U/n)$. Then
$\lambda_1^D(U_n)\le n^2\lambda_1^{\rm flat}(U)\,(1-\frac{c^2}{6n^2})^{-2}$.

*Proof.* In geodesic polar coordinates $g=dr^2+a^2r^2d\varphi^2$, $a=\frac{\sin r}r\in[1-\frac{r^2}6,1]$. For $\phi\in C_c^\infty(U/n)$:
$|\nabla_g\phi|^2dA_g=(a\phi_r^2+\frac{\phi_\varphi^2}{ar^2})r\,dr\,d\varphi\le a^{-1}|\nabla_0\phi|^2dA_0$ and $\phi^2dA_g=a\phi^2dA_0$; so the Rayleigh quotients satisfy
$R_g\le R_0/a_{\min}^2$ with $a_{\min}\ge1-\frac{c^2}{6n^2}$, and $\lambda_1^{\rm flat}(U/n)=n^2\lambda_1^{\rm flat}(U)$. $\square$

**Proposition 5.3 (= Proposition E)** [proved]. Let $f\in\mathcal H_n\setminus\{0\}$, $x\in\mathbb S^2$, $n>c/\pi$. Let $R_1,\dots,R_m\subset\mathbb R^2$ be rays from $0$
whose largest consecutive angular gap is $\alpha\le\pi$, and $N_w$ the open $w$-neighbourhood of $\bigcup R_i$. If $\{f>0\}\cap B(x,c/n)\subset\exp_x(N_w/n)$, then
$$c\ \le\ \frac w{\sin(\alpha/2)}+\frac{j_{\pi/\alpha,1}}{1-c^2/(6n^2)} .$$

*Proof.* Let $W$ be the open sector of the largest gap, $Q=\frac w{\sin(\alpha/2)}e^{i\beta}$ ($\beta$ its bisector). $W$ is convex, so for $v\in W$ the distance to
$\bigcup R_i$ is the distance to $\partial W$, which is $\ge$ the distance to the two bounding lines; hence $Q+W\subset W\setminus\overline{N_w}$ (as in Lemma 4.1(i)).
If $c\le|Q|$ there is nothing to prove. Otherwise $G:=(Q+W)\cap D(0,c)$ is convex, hence connected, $f\le0$ on $\exp_x(G/n)$, and $G$ contains the circular sector of
radius $c-|Q|$, opening $\alpha$, vertex $Q$, whose first Dirichlet eigenvalue is $(j_{\pi/\alpha,1}/(c-|Q|))^2$. By domain monotonicity, Lemmas 5.2 and 5.1 and
$\lambda_n>n^2$: $n^2<\lambda_n\le\lambda_1^D(\exp_x(G/n))\le n^2\frac{j_{\pi/\alpha,1}^2}{(c-|Q|)^2}(1-\frac{c^2}{6n^2})^{-2}$. $\square$

**Corollary 5.4 (sharpness of $j_{k,1}$; star patterns)** [proved]. (i) If the positive set of $f$ in $B(x,c/n)$ lies within (rescaled) distance $w$ of $k$
equally spaced diameters, then $c\le\frac{w}{\sin(\pi/2k)}+j_{k,1}(1-\frac{c^2}{6n^2})^{-1}$. In Theorem B$_k$, $w=w_n\le\pi c/\rho_n\to0$ (the stereographic chart and $\exp_x$ differ by
a radial map with factor in $[2(1-\varepsilon^2/3),2]$, which preserves rays), so its threshold $c<j_{k,1}$ is optimal for its sign pattern. (ii) Thin veins along
$m$ rays from the centre ($w\to0$) can reach radius $c/n$ only if $j_{m/2,1}\ge c-o(1)$ ($\alpha\ge2\pi/m$, $\nu\mapsto j_{\nu,1}$ increasing): a star needs
$m\ge2\nu(c)$ rays, $j_{\nu(c),1}=c$, so the vein area fraction is $\approx\frac{2mw}{\pi c}\ge\frac{4\nu(c)w}{\pi c}\to\frac{4w}\pi$ ($\nu(c)\sim c$): for stars, ratio $\ll1/\log n$
needs rescaled vein width $w\ll1/\log n$.
(iii) (Proposition B, recalled) every disc in $\{f\le0\}$ has radius $<j_{0,1}/(n+\frac12)$: the positive set is $j_{0,1}\lambda^{-1/2}$-dense.

**Proposition 5.5 (= Proposition F; fixed backgrounds)** [proved]. Let $u_n\in\mathcal H_n$ and $U_n(Y)=u_n(\exp_x(Y/n))/m_n$ ($m_n>0$) converge in $L^1(D(0,c))$ to $b$.
(i) If $|\{b>0\}|>0$ then $\liminf\mathrm{ratio}(u_n,B(x,c/n))>0$. (ii) If moreover $b\in C^2(D(0,c))$ solves $\Delta b+b=0$ and $\mathrm{ratio}\to0$, then $b\le0$, and
$b\not\equiv0$ forces $c\le j_{0,1}$. So task route (i) with an $n$-independent background that is not sign-definite fails; a global smooth background cannot
pass $j_{0,1}$ (constraint (ii)): beyond $j_{0,1}$ either $b\equiv0$ in $L^1$ (mass concentrates on the veins) or $b$ is kinked (not $C^2$ across the veins), as in §§3–4.

*Proof.* (i) For $\delta>0$ with $|\{b>\delta\}|=:a>0$: $|\{U_n>0\}|\ge a-|\{|U_n-b|\ge\delta\}|\ge a-\|U_n-b\|_1/\delta\to a$; the area distortion of $\exp_x(\cdot/n)$ is $1+O(c^2/n^2)$.
(ii) $b\le0$ a.e. by (i), so everywhere by continuity; flat Lemma 5.1 (same proof) on $D(0,c)$ gives $1\le\lambda_1^{\rm flat}(D(0,c))=j_{0,1}^2/c^2$. $\square$

## 6. Open problems, heuristics, missing lemma
- **(O1) Question (a) with fixed $C$** [open]. Is $\mathrm{ratio}\le C/\log\lambda$ possible on $B(x_n,c_n/n)$ with $c_n\to\infty$? Our bound is $8.1k(c)\asymp c$.
  Mechanism needed: veins of rescaled width $O(1/\log n)$ forming a $j_{0,1}$-dense network (Corollary 5.4(iii)) on a disc of rescaled radius $c_n$. Kinked
  multi-cell backgrounds exist: $b=-|\sin Y_2|$ (strips of width $\pi$, $\lambda_1=1$) or $b=-|\sin\frac{Y_1}{\sqrt2}\sin\frac{Y_2}{\sqrt2}|$ (squares, $\lambda_1=1$), both $\le0$,
  solving $\Delta b+b=0$ in each cell. The issue is realizing them.
- **Why §§3–4 give $C\asymp c$** [heuristic]. In the transplantation scheme all features of $p$ live at $\zeta$-scale $O(1)$ while the cap has $\zeta$-radius
  $\rho\lesssim\log n$ (degree-$n$ truncation of a function of growth $\exp(4A^2e^{|\zeta|})$), so veins have rescaled width $\asymp c/\log n$. Rescaling $S(\zeta/w)$ does
  not help ($\rho\lesssim w\log n$). A Phragmén–Lindelöf/two-constants argument applied to $S^2-1$ (which is $\le-1$ on the core line, where $S\in i\mathbb R$, and small on
  the vein boundary) shows that a straight vein segment of width $w$ and length $\ell$ forces $\max|S|\ge\exp(c_\eta e^{\pi\ell/(2w)})$ at its ends; with truncation
  at degree $n$ this caps $\ell/w\lesssim\frac2\pi\log n$ per segment. Diameters are long segments, hence width $\gtrsim c/\log n$. A grid of short segments is not
  excluded by this argument; whether the growth compounds across junctions is unclear. The stripe pattern $\prod_mS(\zeta-imL)$ does cross correctly (all pinch
  points lie on the imaginary axis, so the path of §3 can cross every vein at its pinch), but the shifts cost a factor $e^{ML}$ in growth and again give width $\asymp c/\log n$.
- **Missing lemma (L$_{\rm grid}$)** [open]. An entire $\Phi$ with $|\Phi-\mathrm{sgn}\,h|$ small relative to the background (as in (4.1)) off a $w$-neighbourhood of the
  nodal set of a grid-type $h$ of mesh $L$ on $|\zeta|\le\rho$ ($\rho=\frac12\log n$), with $\log\max_{|\zeta|\le e\rho}|\Phi|=o(n)$, $w/L\le C_0/\log n$, $\rho/L\to\infty$, and crossing paths
  along which $\Phi$ stays bounded (the pinches of §3). With it, the proof of Theorem B$_k$ (background $T_n[-\mathrm{sgn}(h)\,q_h]$, $q_h$ an entire function whose
  transplant is $h$, e.g. an exponential for plane waves) would give question (a) with $C\asymp C_0$ at $c_n\asymp\rho/L\to\infty$.
- **(O2) Lower bound growing with $K$** [open]. No $K$-dependent lower bound at radius $K/n$ is proved; per-cell NPS bounds give
  $a/(\log\lambda\sqrt{\log\log\lambda})$ independently of $K$. The obstructions proved here (Corollary 5.4, Proposition 5.5) constrain the geometry of positive
  sets (star thresholds, density, no fixed backgrounds) but not the ratio of a general $f$.
- **Conjecture B.1** [open; weak heuristic evidence only]. The minimal ratio at radius $K/n$, $1\le K\le n$, is $\asymp\min(1,K/\log n)$. (Upper bound: Corollary C;
  consistent with fixed-scale quasisymmetry at $K\asymp n$. Evidence for the lower bound: only the vein heuristic above.)

## 7. Numerics [numerical; evidence only]
Code: `code_B/kinked_sign.py` (python-flint ball arithmetic, single-threaded). $u=T_n[p_N(\rho t/\varepsilon)]$ with $p=i\zeta s(\zeta)$ ($k=1$) or
$p=-i\zeta^2s(\zeta)s(-i\zeta)$ ($k=2$), $s=\mathrm{erf}(-2iA\sinh\frac\zeta2)$, $A=1.5$ (no $\bar\partial$-correction: on $|\zeta|\le\rho<\frac{3\pi}2$, $s$ has one strip per factor),
$N$ chosen with tail $\sum_{j>N}|p_j|\rho^j<10^{-15}$, $u$ evaluated on a $24\times192$ polar grid of $B(\mathbf n,c/n)$. "Off" = outside all strips $|\mathrm{Im}(e^{-i\pi l/k}\zeta)|<\frac\pi2$;
background $=-2|\mathrm{Im}\zeta^k|F_{n,k}(x)$. All printed signs certified (0 uncertified points). Raw output: `code_B/out_*.txt`.

| $k$ | $n$ | $\rho$ | $c$ | max $u$ off strips | max $\lvert u-\text{bg}\rvert$ off | frac$(u>0)$ |
|---|---|---|---|---|---|---|
| 1 | 600 | 3.0 | 2.0 / 3.0 / 3.5 / 3.75 | −1.90 / −0.79 / −0.31 / −0.10 | ≤ 0.11 | 0.19 |
| 1 | 600 | 3.0 | 4.0 / 4.3 | **+0.085 / +0.40** | ≤ 0.12 | 0.25 / 0.34 |
| 1 | 2000 | 3.8 | 3.0 / 3.6 / 3.8 | −0.79 / −0.22 / −0.068 | ≤ 0.08 | 0.17 |
| 1 | 2000 | 3.8 | 3.9 / 4.1 | **+0.003 / +0.26** | ≤ 0.09 | 0.18 / 0.29 |
| 2 | 600 | 3.0 | 4.0 / 4.5 / 5.0 | −3.08 / −1.59 / −0.47 | ≤ 0.18 | 0.35–0.37 |
| 2 | 600 | 3.0 | 5.4 / 5.8 | **+0.17 / +0.59** | ≤ 0.14 | 0.41 / 0.45 |

Reading: the sign mechanism of Theorems B/B$_2$ holds well beyond $j_{0,1}=2.405$ and fails just above $j_{1,1}=3.832$ resp. $j_{2,1}=5.136$, as predicted
(at $c=3.9$ the outer grid ring is at $n\vartheta\approx3.82$, so the $+0.003$ is within the background error). At accessible $n$, $\rho\le\frac12\log n$ is small, the
strips cover most of the cap (frac(strips) $=0.63,0.51,0.92$) and the positive fraction is not small; the $1/\log n$ decay is asymptotic only. A $\rho=4$, $n=1000$ trial
violated the truncation condition (tail $\approx10^{31}$) and was discarded — this is the reason for $\rho\le\frac12\log n$ in the proofs.

## 8. Claim ledger (constructor B)
| id | claim | tag | where |
|---|---|---|---|
| B1 | Jump function $S$ (entire, $\bar\partial$-glued $\mathrm{erf}(-2iA\sinh\frac\zeta2)$) with (S1)–(S4), explicit constants | [proved] | §2 |
| B2 | Theorem B: (b$_c$) for every $c<j_{1,1}$, $\mathrm{ratio}\le4.04/\log n\le8.1/\log\lambda_n$ at a zero, all $r\le c/n$; kinked background $-2\lvert J_1\sin\varphi\rvert$ | [proved] | §3 |
| B3 | Theorem B$_k$: every $c<j_{k,1}$ with $\mathrm{ratio}\le4.04k/\log n$; Corollary C: (b$_c$) for every $c>0$ with $C=8.1k(c)\le8.1\max(1,\lceil c\rceil)$ | [proved] | §4 |
| B4 | Corollary D: ratio $\to0$ (as $4.04\log\log n/\log n$) on caps of radius $c_n/n$, $c_n\to\infty$; not with fixed $C$ | [proved] | §4 |
| B5 | Barta-type Lemma 5.1, metric comparison 5.2, star obstruction 5.3 ($c\le w/\sin\frac\alpha2+j_{\pi/\alpha,1}(1-\frac{c^2}{6n^2})^{-1}$); sharpness of $j_{k,1}$ | [proved] | §5 |
| B6 | Fixed ($n$-independent, $L^1$-limit) backgrounds: not sign-definite ⇒ ratio $\not\to0$; smooth harmonic ⇒ $c\le j_{0,1}$ or $b\equiv0$ | [proved] | §5 |
| B7 | Question (a) with fixed $C$ for $c_n\to\infty$; lemma L$_{\rm grid}$; $K$-dependent lower bound; Conjecture B.1 | [open] | §6 |
| NB1 | Sign mechanism of B2/B3 ($k=1$: $n=600,2000$; $k=2$: $n=600$), certified signs; thresholds at $j_{1,1}$, $j_{2,1}$ | [numerical] | §7, `code_B/` |
