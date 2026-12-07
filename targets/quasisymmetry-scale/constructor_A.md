STATUS: v2 final for this round (2026-12-07 23:40 UTC). Complete: Theorem A (YES to question (b), every $c<j_{0,1}$) with full proof; Proposition B, Corollary B', Lemma 6.1; numerics; claim ledger. Not yet audited or blindly reconstructed. Open: question (a) for $c\ge j_{0,1}$ (missing lemma: §6).

# Constructor A — N083 (P034-Q3): the $1/\log\lambda$ asymmetry at wavelength scale

Mechanism A: a **holomorphic transmutation formula** that turns a complex polynomial into a spherical harmonic of degree $n$,
whose kernel is a polynomial in the integration variable. The error term can therefore be computed along any path, and paths can
be chosen to avoid the region where the Nazarov–Polterovich–Sodin (NPS) $\exp\exp$ function is huge. This bypasses the
"Bessel modes differ by $O(1)$" difficulty (NOTE F1–F2). Notation and known results: `NOTE.md`.

## 0. Results
- **Theorem A** [proved below, audit pending]. Let $0<c<j_{0,1}=2.4048\ldots$ (first zero of $J_0$). There is $n_0(c)$ such that for every
  $n\ge n_0(c)$ there is a real spherical harmonic $u_n\in\mathcal H_n$ with $u_n(\mathbf n)=0$ ($\mathbf n$ the north pole) and
  $$\frac{\mathrm{Area}(\{u_n>0\}\cap B(\mathbf n,c/n))}{\mathrm{Area}(B(\mathbf n,c/n))}\le\frac{17}{\log n}\le\frac{35}{\log\lambda_n}.$$
  The constant 17 does not depend on $c$. Since $(c/n)\sqrt{\lambda_n}\to c$, **the answer to question (b) is YES**, at every radius
  $c\lambda^{-1/2}(1+o(1))$ with $c<j_{0,1}$ (and, by the same proof, at every radius $r\le c/n$).
- **Proposition B** [proved, elementary + Cheng's comparison theorem]. If $0\not\equiv f\in\mathcal H_n$ then $f$ is not $\le0$ on any closed cap
  of radius $>\vartheta_{n,1}$, where $\vartheta_{n,1}\le j_{0,1}\lambda_n^{-1/2}$ is the first zero of $P_n(\cos\vartheta)$. Hence a "one thin vein" sign
  pattern is impossible at radii $>2\vartheta_{n,1}+\frac w2$ (vein width $w$), and the zonal background used in Theorem A is limited to
  $c<j_{0,1}$.
- **Lemma 6.1** [proved]: beyond $j_{0,1}\lambda^{-1/2}$ the requirement "centred at a zero" costs only a factor 2 in the radius and 4
  in $C$.
- **Open (question (a))**: radii $c\lambda^{-1/2}$ with $c\ge j_{0,1}$, and $r_i\sqrt{\lambda_i}\to\infty$. Smallest missing lemma: (L$_K$) and the
  more concrete sub-lemma V of §6 (which would reach every $c<\pi$).

## 1. Coordinates and conventions
$\mathbb S^2\subset\mathbb R^3$, $\mathbf n=(0,0,1)$, stereographic coordinate from the south pole $z=(x_1+ix_2)/(1+x_3)\in\mathbb C$. If
$\vartheta$ is the polar angle (= geodesic distance to $\mathbf n$) and $\varphi$ the longitude, then $z=\tan(\vartheta/2)e^{i\varphi}$,
$$\cos\vartheta=\frac{1-|z|^2}{1+|z|^2},\qquad \sin^2\frac\vartheta2=\frac{|z|^2}{1+|z|^2},\qquad g=\frac{4|dz|^2}{(1+|z|^2)^2},\qquad dA=\frac{4\,dx\,dy}{(1+|z|^2)^2},$$
and $\Delta_{\mathbb S^2}=\frac14(1+|z|^2)^2(\partial_x^2+\partial_y^2)$. The closed geodesic disc $B(\mathbf n,r)$ ($0<r<\pi$) is $\{|z|\le\tan(r/2)\}$.
$\lambda_n=n(n+1)$, $\mathcal H_n$ = real spherical harmonics of degree $n$, $P_n$ = Legendre polynomial,
$F_{n,j}(x)={}_2F_1(-n,n+1;1+j;x)$ (a polynomial of degree $n$ in $x$). $J_\nu$, $I_0$ = Bessel functions.

## 2. The transmutation operator $T_n$ (claim C1)
**Definition 2.0.** For a complex polynomial $p(t)=\sum_{j=0}^mp_jt^j$ with $p_0\in\mathbb R$ put
$$T_n[p](z)=p_0\,P_n(\cos\vartheta)+2\,\mathrm{Re}\sum_{j=1}^mp_j\,z^j\,F_{n,j}\Big(\frac{|z|^2}{1+|z|^2}\Big),\qquad z\in\mathbb C .$$
$T_n$ is $\mathbb R$-linear and $T_n[p](0)=p_0$.

**Lemma 2.1** [proved; classical]. If $\deg p\le n$, then $T_n[p]$ extends to a real spherical harmonic of degree $n$.

*Proof.* DLMF 14.3.1 with $\mu=-j$ gives, for $x=\cos\vartheta\in(-1,1)$, $P_n^{-j}(x)=\big(\frac{1-x}{1+x}\big)^{j/2}{}_2F_1(n+1,-n;1+j;\frac{1-x}2)/j!$.
Here $(\frac{1-x}{1+x})^{1/2}=\tan\frac\vartheta2=|z|$ and $\frac{1-x}2=\sin^2\frac\vartheta2$, so $z^jF_{n,j}(\sin^2\frac\vartheta2)=j!\,P_n^{-j}(\cos\vartheta)e^{ij\varphi}$.
For integers $0\le j\le n$, $P_n^{-j}=(-1)^j\frac{(n-j)!}{(n+j)!}P_n^{j}$ (DLMF 14.9.3), and $P_n^j(\cos\vartheta)\cos j\varphi$,
$P_n^j(\cos\vartheta)\sin j\varphi$, $P_n(\cos\vartheta)$ are restrictions of real homogeneous harmonic polynomials of degree $n$ in $\mathbb R^3$.
Hence each term of $T_n[p]$, $\mathrm{Re}(p_jz^jF_{n,j})=j!\,P_n^{-j}(\cos\vartheta)\,\mathrm{Re}(p_je^{ij\varphi})$, lies in $\mathcal H_n$. $\square$
[numerical confirmation: `code_A/check_transmutation.py`, checks (1)–(2), agreement to 12 digits and residual of the eigen-equation $\le10^{-13}$.]

**Lemma 2.2 (integral form)** [proved]. Fix $z\in\mathbb C$ and put
$$R_z(t)=P_n\Big(\frac{1-|z|^2+2t\bar z}{1+|z|^2}\Big)\qquad(t\in\mathbb C),$$
a polynomial in $t$. Then $R_z(z)=1$, $R_z(0)=P_n(\cos\vartheta)$, and for every complex polynomial $p$ with $p(0)\in\mathbb R$ (any
degree) and every piecewise $C^1$ path $\gamma$ from $0$ to $z$,
$$T_n[p](z)=2\,\mathrm{Re}\,p(z)-p(0)P_n(\cos\vartheta)-2\,\mathrm{Re}\int_\gamma R_z'(t)\,p(t)\,dt. \tag{2.1}$$

*Proof.* $R_z(z)=P_n(1)=1$ and $R_z(0)=P_n(\frac{1-|z|^2}{1+|z|^2})=P_n(\cos\vartheta)$. The integrand is a polynomial in $t$, so the integral
does not depend on $\gamma$; take $\gamma=[0,z]$. Both sides are $\mathbb R$-linear in $p$ (over real constants and complex $p_j$), so
it suffices to take $p\equiv1$ and $p=at^j$ ($a\in\mathbb C$, $j\ge1$).
$p\equiv1$: the right side is $2-P_n(\cos\vartheta)-2(R_z(z)-R_z(0))=P_n(\cos\vartheta)=T_n[1](z)$.
$p=at^j$: integrating by parts, $\int_0^zR_z'(t)at^j\,dt=az^jR_z(z)-a\int_0^zR_z(t)jt^{j-1}dt$, so the right side of (2.1) equals
$2\,\mathrm{Re}(a\,I_j)$ with $I_j=\int_0^zR_z(t)\,jt^{j-1}dt$. Substitute $t=(1-s)z$, $s\in[0,1]$: then $t\bar z=(1-s)|z|^2$ and
$\frac{1-|z|^2+2(1-s)|z|^2}{1+|z|^2}=1-2sx$ with $x=\frac{|z|^2}{1+|z|^2}$, so
$I_j=z^j\,j\int_0^1(1-s)^{j-1}P_n(1-2sx)\,ds$. Using $P_n(1-2y)={}_2F_1(-n,n+1;1;y)=\sum_{k=0}^n\frac{(-n)_k(n+1)_k}{(k!)^2}y^k$ and
$j\int_0^1(1-s)^{j-1}s^kds=jB(k+1,j)=\frac{k!\,j!}{(k+j)!}=\frac{k!}{(j+1)_k}$, we get
$j\int_0^1(1-s)^{j-1}P_n(1-2sx)ds=\sum_k\frac{(-n)_k(n+1)_k}{k!\,(j+1)_k}x^k=F_{n,j}(x)$ (finite sums). So $I_j=z^jF_{n,j}(x)$ and
the right side is $2\,\mathrm{Re}(az^jF_{n,j}(x))=T_n[at^j](z)$. $\square$
[numerical confirmation: check (3), straight and deformed paths agree with Definition 2.0 to 15 digits.]

*Remark.* $R_z(t)$ is the complexified zonal harmonic $P_n(\cos d)$, i.e. the Riemann function of the complexified equation
$\partial_z\partial_w u+\lambda_n(1+zw)^{-2}u=0$; (2.1) is Vekua's representation. We do not need this interpretation: Lemma 2.2 is
proved directly.

**Lemma 2.3 (kernel bound)** [proved]. For $w\in\mathbb C$, $|P_n'(1-w)|\le\frac{\lambda_n}2I_0\big(2\sqrt{\lambda_n|w|/2}\big)$. Consequently,
if $|z|\le\varepsilon$ and $|t|\le|z|$, then $|R_z'(t)|\le\lambda_n\,\varepsilon\,I_0\big(2\sqrt{2\lambda_n}\,\varepsilon\big)$.

*Proof.* From $P_n(x)={}_2F_1(-n,n+1;1;\frac{1-x}2)$, $P_n^{(m)}(1)=\frac{(n+m)!}{2^m\,m!\,(n-m)!}$ ($0\le m\le n$), and
$\frac{(n+m)!}{(n-m)!}=\prod_{i=1}^m(n+i)(n+1-i)=\prod_{i=1}^m(\lambda_n-i(i-1))\le\lambda_n^m$. Hence
$|P_n'(1-w)|\le\sum_{k\ge0}P_n^{(k+1)}(1)\frac{|w|^k}{k!}\le\sum_{k\ge0}\frac{(\lambda_n/2)^{k+1}|w|^k}{(k+1)!\,k!}\le\frac{\lambda_n}2\sum_k\frac{X^k}{(k!)^2}=\frac{\lambda_n}2I_0(2\sqrt X)$,
$X=\lambda_n|w|/2$. Next, $R_z'(t)=\frac{2\bar z}{1+|z|^2}P_n'(1-w)$ with $w=\frac{2\bar z(z-t)}{1+|z|^2}$, $|w|\le2|z|(|z|+|t|)\le4\varepsilon^2$, so
$X\le2\lambda_n\varepsilon^2$ and $|R_z'(t)|\le2\varepsilon\cdot\frac{\lambda_n}2I_0(2\sqrt{2\lambda_n}\varepsilon)$. $\square$
[numerical check (4): ratio of the two sides $\le0.987$ on 300 random samples.]

## 3. The NPS entire function, normalized
$\Pi_+=\{w:\mathrm{Re}\,w\ge0,\ |\mathrm{Im}\,w|\le\pi/2\}$.

**Lemma 3.1** (NPS §6.1, (6.2)–(6.3)) [proved in NPS; proof recalled]. There are an entire function $E$ and a constant $c_4\ge1$ such
that $|E(w)|\le c_4$ for $w\notin\Pi_+$ and $|E(w)-\exp(e^w)|\le c_4$ for $w\in\Pi_+$.

*Proof (NPS).* Let $\Pi'=\{x>0,|y|<\frac23\pi\}$, $\Pi''=\{x>-1,|y|<\frac43\pi\}$ ($w=x+iy$) and $\chi\in C^\infty$, $0\le\chi\le1$, $\chi=1$ on
$\overline{\Pi'}$, $\chi=0$ off $\Pi''$, $|\bar\partial\chi|\le C$. Put $g=e^{e^w}\bar\partial\chi$, supported in $\Pi''\setminus\Pi'$; there
$|e^{e^w}|=\exp(e^x\cos y)$ is $\le e$ when $x\le0$ and $\le\exp(-e^x/2)$ when $x>0$ (then $|y|\ge\frac23\pi$). So $g\in L^1\cap L^\infty$ and
its Cauchy transform $v(w)=\frac1\pi\iint\frac{g(\zeta)}{w-\zeta}dA(\zeta)$ is bounded: $|v|\le\frac1\pi(2\pi\|g\|_\infty+\|g\|_1)$, and
$\bar\partial v=g$. $E=\chi e^{e^w}-v$ is entire. If $w\in\Pi''\setminus\Pi_+$ then either $x<0$ (so $\exp(e^x\cos y)<e$) or
$|y|\in(\frac\pi2,\frac43\pi)$ (so $\cos y<0$); hence $|E|\le e+\|v\|_\infty$ off $\Pi_+$ (also where $\chi=0$). On $\Pi_+\subset\overline{\Pi'}$,
$|E-e^{e^w}|=|v|$. Take $c_4=e+\|v\|_\infty$. $\square$

**Definition.** For $R\ge1$ put $F_R(\zeta)=1+e^{-e^R}\big(E(\zeta+R)-E(R)\big)$, entire, $F_R(0)=1$, and $\kappa_R=2c_4e^{-e^R}$.

**Lemma 3.2** [proved]. For every $\zeta\in\mathbb C$:
(i) if $\zeta+R\notin\Pi_+$ (in particular if $|\mathrm{Im}\zeta|>\pi/2$ or $\mathrm{Re}\zeta<-R$) then $|F_R(\zeta)|\le\kappa_R$;
(ii) if $\zeta+R\in\Pi_+$ then $|F_R(\zeta)|\le\kappa_R+\exp\big(e^R(e^{\mathrm{Re}\zeta}\cos\mathrm{Im}\zeta-1)\big)$.

*Proof.* $F_R(\zeta)=e^{-e^R}E(\zeta+R)+e^{-e^R}(e^{e^R}-E(R))$ and $R\in\Pi_+$, so the second term is $\le c_4e^{-e^R}$. In case (i)
$|E(\zeta+R)|\le c_4$; in case (ii) $|E(\zeta+R)|\le|\exp(e^{\zeta+R})|+c_4=\exp(e^Re^{\mathrm{Re}\zeta}\cos\mathrm{Im}\zeta)+c_4$. $\square$

**Lemma 3.3 (Taylor coefficients)** [proved]. Write $F_R(\zeta)=\sum_{j\ge0}\phi_j\zeta^j$. There is $j_0=j_0(R)$ such that
$|\phi_j|\le(2/\log j)^j$ for all $j\ge j_0$.

*Proof.* For $|w-R|\le r$, $|E(w)|\le\exp(e^{R+r})+c_4$ (Lemma 3.1, as $e^{\mathrm{Re}w}\cos\mathrm{Im}w\le e^{R+r}$), and $|E(R)|\le e^{e^R}+c_4$.
So $\max_{|\zeta|=r}|F_R-1|\le2\exp(e^{R+r})+2c_4$ and by Cauchy $|\phi_j|\le(2\exp(e^{R+r})+2c_4)r^{-j}$, $j\ge1$. Take
$r_j=\log j-\log\log j-R$; for $j$ large, $\log\log j+R\le\frac13\log j$, so $r_j\ge\frac23\log j$, $e^{R+r_j}=j/\log j$, and
$2c_4\le e^{j/\log j}$. Then $|\phi_j|\le3e^{j/\log j}\big(\frac{3}{2\log j}\big)^j=\big(3^{1/j}e^{1/\log j}\cdot\frac32\cdot\frac1{\log j}\big)^j\le(2/\log j)^j$
as soon as also $3^{1/j}e^{1/\log j}\le\frac43$. $\square$

## 4. Proof of Theorem A (claim C2)
**Parameters.** Fix $c\in(0,j_{0,1})$. Put $\mu=J_0(c)>0$ ($J_0$ decreases on $[0,j_{0,1}]$, so $J_0\ge\mu$ on $[0,c]$), $A=I_0(2c)$,
$a=\log(16/\mu)$. Choose $R\ge1$ (depending on $c$ only) with
- (R1) $\kappa_R\le\mu/16$;
- (R2) $ae^{-R}\le1$ and $\frac12a^2e^{-R}\le\log2$;
- (R3) $\frac{c^2A}2\big((1+\pi)\kappa_R+5e^{-R/2}+e^{-e^R/2}\big)\le\mu/8$.

Let $\varepsilon_n=\tan\frac{c}{2n}$, so $B:=B(\mathbf n,c/n)=\{|z|\le\varepsilon_n\}$, and $\rho=\rho_n=\frac18\log n$. Let $n_0(c)$ be such that for
$n\ge n_0$: (N1) $n\ge j_0(R)$ and $\rho\ge1$; (N2) $\varepsilon_n\le0.1$, $\lambda_n\varepsilon_n^2\le c^2/2$, $2\sqrt{2\lambda_n}\varepsilon_n\le2c$;
(N3) $P_n(\cos\vartheta)\ge\mu/2$ for $0\le\vartheta\le c/n$ (possible by Mehler–Heine: $P_n(\cos(x/n))\to J_0(x)$ uniformly on $[0,c]$);
(N4) $\tau_n:=4^{-n}$ satisfies $2\tau_n\le\mu/16$ and $c^2A(1+\pi)\tau_n\le\mu/16$. All are finitely many conditions on $n$.

**Construction.** $f(t)=\frac12\big(F_R(\rho t/\varepsilon_n)-1\big)=\sum_{j\ge1}\frac{\phi_j}2(\rho/\varepsilon_n)^jt^j$ (entire, $f(0)=0$);
$f_n=\sum_{j=1}^n\frac{\phi_j}2(\rho/\varepsilon_n)^jt^j$; $u_n=T_n[f_n]$. By Lemma 2.1, $u_n\in\mathcal H_n$, and $u_n(\mathbf n)=f_n(0)=0$.

**Step 0 (tail).** For $|t|\le\varepsilon_n$ and $n\ge n_0$: $|f(t)-f_n(t)|\le\frac12\sum_{j>n}|\phi_j|\rho^j\le\frac12\sum_{j>n}\big(\frac{2\rho}{\log j}\big)^j\le\frac12\sum_{j>n}4^{-j}\le\tau_n$,
since $\frac{2\rho}{\log j}=\frac{\log n}{4\log j}\le\frac14$ for $j>n$ (Lemma 3.3, $j>n\ge j_0$).

**Step 1 (master formula).** Put $h_n=f_n+\frac12$ (so $h_n(0)=\frac12$). By linearity $T_n[h_n]=u_n+\frac12P_n(\cos\vartheta)$, and by (2.1)
applied to $h_n$, for every path $\gamma$ from $0$ to $z$:
$$u_n(z)=2\,\mathrm{Re}\,h_n(z)-P_n(\cos\vartheta)-2\,\mathrm{Re}\int_\gamma R_z'(t)h_n(t)\,dt,\qquad |2h_n(t)-F_R(\rho t/\varepsilon_n)|\le2\tau_n\ (|t|\le\varepsilon_n). \tag{4.1}$$
So, up to the path integral, $u_n$ is "the NPS function $\mathrm{Re}F_R$ minus the zonal ground state $P_n(\cos\vartheta)$".

**Step 2 (the exceptional half-strip).** Let $H=\{\zeta:|\mathrm{Im}\zeta|\le\pi/2,\ \mathrm{Re}\zeta\ge-ae^{-R}\}$. Fix $z\in B$, put
$\zeta_1=\rho z/\varepsilon_n\in\overline{B(0,\rho)}$ and assume $\zeta_1\notin H$. We show $u_n(z)<0$.

*(2a) Endpoint.* If $\zeta_1+R\notin\Pi_+$, $|F_R(\zeta_1)|\le\kappa_R$ (Lemma 3.2(i)). Otherwise $|\mathrm{Im}\zeta_1|\le\pi/2$ and
$-R\le\mathrm{Re}\zeta_1<-ae^{-R}$, so $e^{\mathrm{Re}\zeta_1}\cos\mathrm{Im}\zeta_1\le e^{-ae^{-R}}\le1-ae^{-R}+\frac12a^2e^{-2R}$ and, by Lemma 3.2(ii) and (R2),
$|F_R(\zeta_1)|\le\kappa_R+e^{-a+a^2e^{-R}/2}\le\kappa_R+2e^{-a}=\kappa_R+\mu/8$. In both cases, by (R1),
$2\,\mathrm{Re}\,h_n(z)\le|F_R(\zeta_1)|+2\tau_n\le\frac{3\mu}{16}+2\tau_n$.

*(2b) Path.* If $\mathrm{Re}\zeta_1\le0$ let $\Gamma=[0,\zeta_1]$. If $\mathrm{Re}\zeta_1>0$ then $|\mathrm{Im}\zeta_1|>\pi/2$ (as $\zeta_1\notin H$); with
$\sigma=\mathrm{sign}\,\mathrm{Im}\zeta_1$ let $\Gamma=[0,i\sigma\frac\pi2]\cup[i\sigma\frac\pi2,\zeta_1]$. Let $\gamma=(\varepsilon_n/\rho)\Gamma$, a path from $0$ to $z$.
(P1) Every point of $\Gamma$ has modulus $\le|\zeta_1|$ (trivial on $[0,\zeta_1]$; on the two segments, by convexity, $\le\max(\frac\pi2,|\zeta_1|)=|\zeta_1|$ as
$|\zeta_1|\ge|\mathrm{Im}\zeta_1|>\frac\pi2$). Hence $|t|\le|z|\le\varepsilon_n$ on $\gamma$.
(P2) $\mathrm{length}(\Gamma)\le\pi+\rho$.
(P3) $\int_\Gamma|F_R(\zeta)|\,|d\zeta|\le\kappa_R(\pi+\rho)+5e^{-R/2}+\rho e^{-e^R/2}$.
Proof of (P3): by Lemma 3.2, $|F_R|\le\kappa_R+b$ with $b(\zeta)=\mathbf 1[\zeta+R\in\Pi_+]\exp(e^R(e^{\mathrm{Re}\zeta}\cos\mathrm{Im}\zeta-1))$, so it suffices
to bound $\int_\Gamma b$.
Case $\mathrm{Re}\zeta_1\le0$: write $\zeta=se^{i\psi}$, $0\le s\le|\zeta_1|$, $\cos\psi\le0$. Where $b\ne0$ we have $|\mathrm{Im}\zeta|\le\pi/2$ and $\mathrm{Re}\zeta\le0$,
so $e^{\mathrm{Re}\zeta}\cos\mathrm{Im}\zeta\le\min(e^{-s|\cos\psi|},\cos(s\sin\psi))$. If $|\sin\psi|\ge2^{-1/2}$, use $1-\cos y\ge4y^2/\pi^2$ ($|y|\le\pi/2$):
$b\le\exp(-2e^Rs^2/\pi^2)$, whose integral over $s\ge0$ is $\frac12\pi^{3/2}2^{-1/2}e^{-R/2}<1.97e^{-R/2}$. If $|\cos\psi|\ge2^{-1/2}$, use
$1-e^{-x}\ge\min(x/2,1/2)$: $b\le\exp(-e^Rs/(2\sqrt2))+\exp(-e^R/2)$, with integral over $[0,\rho]$ at most $2\sqrt2e^{-R}+\rho e^{-e^R/2}$. Total
$\le5e^{-R/2}+\rho e^{-e^R/2}$.
Case $\mathrm{Re}\zeta_1>0$: on $[0,i\sigma\frac\pi2]$, $b=\exp(e^R(\cos y-1))\le\exp(-4e^Ry^2/\pi^2)$, integral $\le\frac14\pi^{3/2}e^{-R/2}<1.4e^{-R/2}$;
on $[i\sigma\frac\pi2,\zeta_1]$, $|\mathrm{Im}\zeta|>\pi/2$ except at the initial point, so $b=0$ a.e.

*(2c) Path integral.* By (P1) and Lemma 2.3 with (N2), $|R_z'(t)|\le\lambda_n\varepsilon_nA$ on $\gamma$; $|h_n(t)|\le\frac12|F_R(\rho t/\varepsilon_n)|+\tau_n$
(4.1); $|dt|=(\varepsilon_n/\rho)|d\zeta|$. With (P2), (P3), (N2), $\rho\ge1$, (R3), (N4):
$$\Big|2\int_\gamma R_z'h_n\,dt\Big|\le\frac{2\lambda_n\varepsilon_n^2A}{\rho}\int_\Gamma\Big(\frac{|F_R|}2+\tau_n\Big)|d\zeta|
\le\frac{c^2A}2\Big[\kappa_R\big(1+\tfrac\pi\rho\big)+\tfrac{5e^{-R/2}}\rho+e^{-e^R/2}+2\tau_n\big(1+\tfrac\pi\rho\big)\Big]\le\frac\mu8+\frac\mu{16}.$$

*(2d) Sign.* $\vartheta=2\arctan|z|\le c/n$, so $P_n(\cos\vartheta)\ge\mu/2$ by (N3). From (4.1), (2a), (2c), (N4):
$u_n(z)\le\frac{3\mu}{16}+2\tau_n-\frac\mu2+\frac{3\mu}{16}\le-\frac{\mu}{16}<0$.

**Step 3 (area).** By Step 2, $\{u_n>0\}\cap B\subset(\varepsilon_n/\rho)\,(H\cap\overline{B(0,\rho)})$, and $H\cap\overline{B(0,\rho)}\subset[-ae^{-R},\rho]\times[-\frac\pi2,\frac\pi2]$ has
Euclidean area $\le\pi(\rho+1)$ by (R2). Since $4(1+\varepsilon_n^2)^{-2}\le\frac{dA}{dx\,dy}\le4$ on $B$,
$$\frac{\mathrm{Area}(\{u_n>0\}\cap B)}{\mathrm{Area}(B)}\le\frac{4(\varepsilon_n/\rho)^2\pi(\rho+1)}{4(1+\varepsilon_n^2)^{-2}\pi\varepsilon_n^2}=(1+\varepsilon_n^2)^2\frac{\rho+1}{\rho^2}\le1.03\cdot\frac2\rho=\frac{16.5}{\log n}.$$
Finally $\log\lambda_n\le2\log n+1/n$, so $17/\log n\le35/\log\lambda_n$ once $\log n\ge17/n$ (true for $n\ge9$, and automatic here since
$\rho\ge1$ forces $n\ge e^8$). This proves Theorem A. $\blacksquare$

**Remarks.** (1) *Where the $O(1)$ Bessel distortion went.* In (4.1) the constant mode of the NPS function becomes the zonal
harmonic $-P_n(\cos\vartheta)\approx-J_0(n\vartheta)$; this is the only $O(1)$ distortion, and it is harmless while $n\vartheta<j_{0,1}$. All
other distortions are integrals of $F_R$ along a path that avoids the half-strip, where $|F_R|$ is exponentially small except
within $O(e^{-R/2})$ of the centre. (2) *Smaller radii.* Replacing $c/n$ by any $r\in(0,c/n]$ (and $\varepsilon_n$ by $\tan(r/2)$) the same
proof works with the same $R$ and $n_0(c)$, since $\mu$ only increases and $A$, $\lambda_n\varepsilon^2$ only decrease. So for $n\ge n_0(c)$
the ratio bound $17/\log n$ holds simultaneously for all radii $r\le c/n$ (with $u_n$ depending on $r$). (3) *Doubling.* Consistently
with NPS Thm 3.2 (NOTE K4), $\log\max_B|u_n|\approx e^{R+\rho}$ while $|u_n|\le1+o(1)$ near $\mathbf n$ off the strip, so the
doubling exponent of $u_n$ on $B$ is of order $e^{R}n^{1/8}$, far below the Donnelly–Fefferman ceiling $\approx n$.
(4) *These are NPS's own examples.* The mode-$j$ harmonic $e_j=L_n^{(j)}(\sqrt{1-r^2})(x_1+ix_2)^j$ of NPS Lemma 6.1 and
$z^jF_{n,j}$ are both regular solutions with angular dependence $e^{ij\varphi}$, hence proportional; comparing leading terms at
$\mathbf n$ ($x_1+ix_2=2z(1+|z|^2)^{-1}$) gives $e_j=2^jA_j\,z^jF_{n,j}$ with $A_j=L_n^{(j)}(1)$. Therefore $u_n$ equals, up to the
positive factor $e^{-e^R}$ and the choice of constants ($\rho\leftrightarrow r_N$, $2\varepsilon_n\leftrightarrow\delta_N$), the harmonic
$\mathrm{Re}f_N$ of NPS §6.2 with transplantation parameter $\delta_N\approx c/N$ instead of $\delta_N<\kappa_N/M_N\approx e^{-N^{c'}}$.
**The new content is the estimate, not the example:** the termwise error bound of NPS (NOTE F1) loses a factor
$\sum_j|\alpha_j|\approx e^{N^{c'}}$ that is not really there, because the error is an integral of the NPS function along a path
that can be moved off the region where it is large (Lemma 2.2 + Step 2).

## 5. Obstruction to sign-definite backgrounds (claim C3)
**Proposition B** [proved]. Let $f\in\mathcal H_n$, $f\not\equiv0$, and let $\vartheta_{n,1}\in(0,\pi)$ be the first zero of $\vartheta\mapsto P_n(\cos\vartheta)$.
(i) If $f<0$ on a closed cap $B(x,r)$, $0<r<\pi$, then $\lambda_1^{\rm Dir}(B(x,r))>\lambda_n$.
(ii) $f$ is not $\le0$ on any closed cap of radius $r>\vartheta_{n,1}$. (iii) $\vartheta_{n,1}\le j_{0,1}\lambda_n^{-1/2}$.

*Proof.* (i) Let $\psi>0$ be the first Dirichlet eigenfunction of the open cap $B^\circ$, $\Delta\psi=-\Lambda\psi$; $\psi\in C^\infty$ up to the
smooth boundary, $\psi=0$ and $\partial_\nu\psi<0$ on $\partial B$ (Hopf). By Green's second identity,
$(\Lambda-\lambda_n)\int_Bf\psi\,dA=\int_B(\psi\Delta f-f\Delta\psi)\,dA=\oint_{\partial B}(\psi\partial_\nu f-f\partial_\nu\psi)\,ds=-\oint_{\partial B}f\,\partial_\nu\psi\,ds<0$,
and $\int_Bf\psi\,dA<0$; hence $\Lambda>\lambda_n$.
(ii) Suppose $f\le0$ on $B(x,r)$, $r>\vartheta_{n,1}$. On the open cap $\Delta f=-\lambda_nf\ge0$, so $f$ is subharmonic there; an interior zero
would be an interior maximum, forcing $f\equiv0$ on the open cap (strong maximum principle) and then on $\mathbb S^2$ (unique
continuation). So $f<0$ on the open cap, hence on the closed cap $B(x,r')$ for any $r'\in(\vartheta_{n,1},r)$, and (i) gives
$\lambda_1(B(x,r'))>\lambda_n$. But $P_n(\cos\vartheta)$ is a positive Dirichlet eigenfunction of $B(\mathbf n,\vartheta_{n,1})$, so it is the ground state and
$\lambda_1(B(\cdot,\vartheta_{n,1}))=\lambda_n$; by strict domain monotonicity $\lambda_1(B(x,r'))<\lambda_n$. Contradiction.
(iii) Cheng's comparison theorem (S.-Y. Cheng, Math. Z. 143 (1975)): on a surface with $\mathrm{Ric}\ge0$, $\lambda_1^{\rm Dir}$ of a geodesic disc
of radius $r$ is $\le j_{0,1}^2/r^2$. With $r=\vartheta_{n,1}$: $\lambda_n\le j_{0,1}^2/\vartheta_{n,1}^2$. $\square$

**Corollary B'** [proved]. Let $f\in\mathcal H_n$, $D=B(x,r)$, $\ell$ a geodesic diameter of $D$, $S=\{y:\mathrm{dist}(y,\ell)<w/2\}$, and suppose
$\{f>0\}\cap D\subset S$. If $\frac12(r-\frac w2)>\vartheta_{n,1}$, then $f\equiv0$. *Proof.* Let $y_0$ lie on the geodesic through $x$
perpendicular to $\ell$ at distance $d=\frac12(r+\frac w2)$ from $x$, and $s=\frac12(r-\frac w2)$. For $y\in B(y_0,s)$: $\mathrm{dist}(x,y)\le d+s=r$, and
$\mathrm{dist}(y,\ell)\ge\mathrm{dist}(y_0,\ell)-s=d-s=\frac w2$ (the distance from $y_0$ to the great circle containing $\ell$ is $d$). So
$B(y_0,s)\subset D\setminus S$, where $f\le0$; apply Proposition B(ii). $\square$

So a "one thin vein" sign pattern (positivity inside a strip of width $w\ll r$ around a diameter) is impossible at radii
$r>2\vartheta_{n,1}+\frac w2$, in particular at $r\ge(2j_{0,1}+\delta)\lambda_n^{-1/2}$ for thin veins; and the zonal background
$-P_n(\cos\vartheta)$ of Theorem A is negative exactly on the open cap $B(\mathbf n,\vartheta_{n,1})$ (with $n\vartheta_{n,1}\to j_{0,1}$ by Mehler–Heine),
which is why Theorem A stops at $c<j_{0,1}$; numerically this threshold is sharp for the construction (§7).

## 6. Question (a) beyond $j_{0,1}\lambda^{-1/2}$: what is missing
**Status.** Admissible (with an absolute $C$): every radius $r\le c\lambda_n^{-1/2}(1+o(1))$, $c<j_{0,1}$ (Theorem A and Remark 2).
Open: $c\ge j_{0,1}$ for fixed $c$ (with $C=C(c)$), and $r_i\sqrt{\lambda_i}\to\infty$.

**Lemma 6.1 (the centre condition is free beyond the wavelength)** [proved]. Let $f\in\mathcal H_n$, $f\not\equiv0$, $s>\vartheta_{n,1}$
(e.g. $s\ge j_{0,1}/n$, by Proposition B(iii)), and $\mathrm{ratio}(f,B(x,2s))\le\delta<\frac14$. Then there is $y\in B(x,s)$ with $f(y)=0$ and
$\mathrm{ratio}(f,B(y,s))\le4\delta$. *Proof.* $\mathrm{Area}\,B(r)=4\pi\sin^2\frac r2$, so $\mathrm{Area}\,B(x,2s)/\mathrm{Area}\,B(\cdot,s)=4\cos^2\frac s2\le4$. If $f>0$ on
$B(x,s)$ the ratio on $B(x,2s)$ would be $\ge\frac1{4}$; $f\le0$ on $B(x,s)$ is excluded by Proposition B(ii). So $f$ changes sign on the
connected set $B(x,s)$ and vanishes at some $y$ there; $B(y,s)\subset B(x,2s)$ gives
$\mathrm{Area}(\{f>0\}\cap B(y,s))\le\delta\,\mathrm{Area}\,B(x,2s)\le4\delta\,\mathrm{Area}\,B(y,s)$. $\square$

So for radii $\ge j_{0,1}\lambda^{-1/2}$, question (a) is equivalent, up to a factor 2 in the radius and 4 in $C$, to the
**uncentred** question: find $f\in\mathcal H_n$ whose positive set has area fraction $\le C/\log\lambda$ in some disc of the given radius.

**Smallest missing lemma (L$_K$).** Fix $K>j_{0,1}$. *There are $C(K)<\infty$ and, for infinitely many $n$, $f_n\in\mathcal H_n$ with
$\mathrm{ratio}(f_n,B(\mathbf n,K/n))\le C(K)/\log n$.* By Lemma 6.1, (L$_{2K}$) gives the centred statement at radius $K/n$ with
constant $4C(2K)$; and (L$_K$) with $C$ independent of $K$ would allow $r_i\sqrt{\lambda_i}\to\infty$. Constraints any proof must meet:
(i) by Proposition B(ii), $\{f_n>0\}$ meets every cap of radius $>\vartheta_{n,1}$ in $B(\mathbf n,K/n)$, so it is a net of thin veins of mesh
$\le2j_{0,1}/n$ and total area fraction $O(1/\log n)$, with $\gtrsim K^2$ meshes; (ii) a "smooth background $+$ thin NPS veins"
ansatz fails: if $n^{-1}$-rescaled, normalized $f_n$ converge locally uniformly off the veins to a function $b$ that extends to a
solution of $\Delta b+b=0$ on $B(0,K)$, then $b\le0$ off a null set, hence everywhere, and the Euclidean version of Proposition B
forces $K\le j_{0,1}$ (or $b\equiv0$) [proved, for that ansatz]. Theorem A is exactly this ansatz with $b=-J_0(|y|)$. So for
$K>j_{0,1}$ the limit off the veins must be **non-smooth across the veins** (kinks or jumps), i.e. the veins must carry part of the
background.

**Candidate route (sub-lemma V, open).** On the slit disc $\Omega_K=\{|t|<\tan\frac K{2n}\}\setminus[0,\tan\frac K{2n})$ the integral formula
(2.1), with paths inside $\Omega_K$ (simply connected, so the path does not matter), defines $T_n[\sigma]$ for every bounded holomorphic
$\sigma$ on $\Omega_K$; it solves the eigen-equation on $\Omega_K$ and may jump across the slit (Vekua). The Dirichlet ground state of the
slit disc has $\lambda_1=(\pi n/K)^2(1+o(1))$, so a negative such function $T_n[\sigma]$ (generated by $\sigma\approx c\sqrt t$, the
$J_{1/2}$-mode) is available for $K<\pi$. **Sub-lemma V:** *given such $\sigma$ (rescaled to $\zeta=\rho t/\varepsilon$), find entire $\Phi$ with
$|\Phi-\sigma|\le\kappa$ on $\{|\zeta|\le\rho\}\setminus H'$ for a half-strip $H'$ of width $O(1)$ around the slit, Taylor coefficients
$|\Phi_j|\le(C/\log j)^j$, and the path bounds of Step 2.* Then $u=T_n[\text{Taylor}_n\Phi]$ would be $\approx T_n[\sigma]<0$ off $H'$ (paths
going around the inner end of the vein), giving (L$_K$), and even the centred statement, for $K<\pi$ (note $\pi>j_{0,1}$); with $m$ veins (a star),
for $K<j_{m/2,1}$. Evidence that V is within reach: the $\bar\partial$-gluing of Lemma 3.1 applied to $\chi\,\mathrm{erf}(-ie^{w/2})+(1-\chi)s(w)$, where
$s$ is bounded holomorphic on $\mathbb C\setminus\Pi_+$ and tends to $+1$ above and $-1$ below the strip, gives (sketch, unchecked) an entire
function that is $\pm1+o(1)$ above/below the far part of $\Pi_+$ and of size $\exp(e^{\mathrm{Re}\,w})$ inside; the error is $O(1/|w|)$ there,
not $O(\kappa)$ uniformly, and a $\sqrt\zeta$-type $\sigma$ near the inner end of the vein is not yet handled.

**Evidence and heuristics** [heuristic, not proved].
- *For larger fixed $K$:* by Proposition B the off-vein limit must be negative on cells with $\lambda_1\ge\lambda_n$. Off $m$ rays from
  the centre the cells are sectors of angle $2\pi/m$, with $\lambda_1=(j_{m/2,1}\,n/K)^2(1+o(1))$; so an $m$-ray star of veins is not
  excluded as long as $K<j_{m/2,1}\approx m/2+1.86(m/2)^{1/3}$. Each vein costs area fraction $\approx1/\rho$, so a star would give ratio
  $\approx C\,K/\log\lambda$: fine for every fixed $K$ (with $C(K)\propto K$), useless for $K_i\to\infty$. The sector ground states have
  kinks along the rays; by constraint (ii) this is unavoidable, and it is what sub-lemma V would supply.
- *For $K_i\to\infty$:* the NPS lower-bound mechanism (good discs of radius $\rho_0\lambda^{-1/2}$ centred on the nodal line, NPS §5)
  gives no $K$-dependence, and large doubling in all wavelength cells is possible (for $\mathrm{Re}(x_1+ix_2)^n$ the doubling exponent in
  cells at distance $K/n$ from $\mathbf n$ is $\approx n/K$). So no obstruction to "one short NPS cell per wavelength cell" is visible; but
  superposing rotated copies of Theorem A fails (NOTE F5), and a multi-centre analogue of the transmutation formula is lacking.
- *Conjecture (weak form)* [open]: for every fixed $K$, $r=K\lambda^{-1/2}$ is admissible with $C=C(K)$. *Question (strong form)*
  [open]: can $C$ be chosen independent of $K$ (which would allow $r_i\sqrt{\lambda_i}\to\infty$)?

## 7. Numerics [numerical; evidence only]
`code_A/check_transmutation.py` (40 digits): Lemma 2.1 (agreement with Ferrers functions to 12 digits; eigen-equation residual
$\le10^{-13}$), Lemma 2.2 (straight and deformed paths agree with Definition 2.0 to 15 digits, $n=6,15,40$), Lemma 2.3 (ratio of
the two sides $\le0.987$ on 300 random complex samples).

`code_A/demo_sign_pattern.py` (70 digits; output in `code_A/demo_output.txt`): the actual spherical harmonic
$u=\mathrm{Re}\sum_{j\le N}\phi_j\zeta^jF_{n,j}$ computed from Definition 2.0 (not from the integral formula), with the surrogate
$F(\zeta)=\exp(e^R(e^\zeta-1))$ (identical structure to $F_R$ on $|\zeta|\le\rho<3\pi/2$), $R=1.5$, $\rho=2.5$, $n=480$, $N=470$ (Taylor tail
$<10^{-8}$), $\max_{|\zeta|\le\rho}|F|=5.8\cdot10^{21}$ (so $\ge21$ digits cancel), polar grid $24\times240$ on $B(\mathbf n,c/n)$:

| $c$ | $J_0(c)$ | $\max u$ outside $H$ | area fraction $\{u>0\}$ | area fraction $H$ |
|---|---|---|---|---|
| 0.5 | +0.938 | −0.887 | 0.126 | 0.479 |
| 1.0 | +0.765 | −0.756 | 0.126 | 0.479 |
| 1.5 | +0.512 | −0.493 | 0.127 | 0.479 |
| 2.0 | +0.224 | −0.196 | 0.130 | 0.479 |
| 2.3 | +0.056 | −0.024 | 0.132 | 0.479 |
| 2.7 | −0.142 | +0.176 | 0.272 | 0.479 |
| 3.2 | −0.320 | +0.350 | 0.460 | 0.479 |

Reading: off the half-strip, $u\approx-P_n(\cos\vartheta)+O(e^{-a})$, exactly as in (4.1); the sign pattern of the NPS function survives at
radius $c/n$ for $c<j_{0,1}$ despite $10^{21}$-fold cancellations, and breaks at $c>j_{0,1}$ (positive annulus), matching §5. With
$\rho$ fixed the ratio is not small (here $\approx0.13$); the $1/\log n$ decay needs $\rho\asymp\log n$ and the full NPS function $E$, which is
beyond direct computation (it would need $N\approx e^{\rho}$ digits of cancellation).

## 8. Claim ledger (constructor A)
| id | claim | tag |
|---|---|---|
| C1 | Lemmas 2.1–2.3 (transmutation identity, kernel bound) | [proved] (§2; classical inputs DLMF 14.3.1, 14.9.3) + [numerical] check |
| C2 | Theorem A: ratio $\le17/\log n$ on $B(\mathbf n,c/n)$ for every $c<j_{0,1}$, $n\ge n_0(c)$; answer YES to (b) | [proved] (§3–4), audit pending |
| C2' | Same for all radii $r\le c/n$ simultaneously (Remark 2) | [proved] (same proof) |
| C2'' | $u_n$ coincides with NPS's own example transplanted at $\delta\approx c/n$ (Remark 4) | [proved] |
| C3 | Proposition B, Corollary B' | [proved] (Green + Hopf + Cheng) |
| C3' | Lemma 6.1 (centring is free for radii $\ge j_{0,1}/n$, up to factors 2 and 4) | [proved] |
| C3'' | Constraint (ii) of §6: smooth off-vein limits force $K\le j_{0,1}$ | [proved] for that ansatz |
| C4 | (L$_K$) for $K>j_{0,1}$; sub-lemma V (would give every $K<\pi$, and $K<j_{m/2,1}$ with $m$ veins); weak/strong conjectures of §6 | [open] (heuristics and an unchecked sketch only) |
| N1 | Numerical sign pattern, $n=480$, $c\in[0.5,3.2]$ | [numerical] |
