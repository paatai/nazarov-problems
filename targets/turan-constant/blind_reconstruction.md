# Blind reconstruction (level 1) — `turan-constant` (P004-Q5)

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given).
Inputs used for Phase 1: `targets/ROLES.md`, `catalog/papers/P004.md` (block P004-Q5), the task statement (setting +
claims (A2), (TA)), and published literature (only to confirm the statement of Turán's lemma). No other file of
`targets/turan-constant/` was opened before Phase 1 was saved. Scratch code lived in `/tmp/tc_blind/` (not in the repository);
the outputs that matter are quoted below.

# PHASE 1 (written blind)

## 0. Setting and conventions

- $p(t)=\sum_{k=1}^n c_k e^{i\lambda_k t}$, $c_k\in\mathbb C$, $\lambda_k\in\mathbb R$, spread $\Lambda=\max\lambda_k-\min\lambda_k$;
  $J\subset I$ compact intervals, $r=|I|/|J|\ge 1$; write $L:=\Lambda|I|$.
- Scaling $t\mapsto |I|t$ reduces to $|I|=1$, $\Lambda=L$. Multiplying $p$ by $e^{i\mu t}$ ($\mu$ real) changes neither $|p|$ on
  $\mathbb R$, nor the zero set of the entire extension $p(z)$, nor $\Lambda$; so we may **centre** the frequencies in $[-L/2,L/2]$.
- $M_n^{=}(r;L)$ := sup of $\sup_I|p|/\sup_J|p|$ over $p\not\equiv0$ with $n$ terms, spread exactly $L/|I|$, and all positions of
  $J\subset I$ with $|I|=r|J|$; $M_n(r;L):=\sup_{L'\le L}M_n^{=}(r;L')$ (spread at most $L/|I|$). All upper bounds below hold for
  each individual $p$, hence for both.
- $s_r:=(\sqrt r+\sqrt{r-1})^2=2r-1+2\sqrt{r(r-1)}=e^{\operatorname{arccosh}(2r-1)}$. Facts: $T_N(2r-1)=\tfrac12(s_r^N+s_r^{-N})\le s_r^N$;
  $s_r<4r-2<4r$ (because $\sqrt{r(r-1)}<r-\tfrac12$); $s_r/r=(1+\sqrt{1-1/r})^2\uparrow 4$ as $r\to\infty$, never attained.

## 1. Black boxes (stated exactly)

- **(R) Chebyshev–Remez for intervals.** If $Q$ is a real polynomial of degree $\le N$ with $|Q|\le1$ on $[-1,1]$, then
  $|Q(x)|\le T_N(|x|)$ for $|x|\ge1$. *Consequence used:* for a complex polynomial $P$ of degree $\le N$ and compact intervals
  $J\subset I$, $|I|=r|J|$: $\sup_I|P|\le T_N(2r-1)\sup_J|P|$. (Map $J$ affinely onto $[-1,1]$; then $I\subset[-(2r-1),2r-1]$. For
  $x\in I$ let $\psi=\arg P(x)$ and $Q=\mathrm{Re}(e^{-i\psi}P)$: $|P(x)|=Q(x)\le T_N(2r-1)\sup_J|Q|\le T_N(2r-1)\sup_J|P|$, since $T_N$
  increases on $[1,\infty)$.) Sharp for $P=T_N$ transplanted to $J$, with $J$ at an end of $I$.
- **(T) Turán's lemma** (Turán; in this form, with constant $4e$, as recorded from Nazarov 1992, p. 117, in `catalog/papers/P004.md`;
  the same form is quoted e.g. in arXiv:2607.17505, eq. (1.3)): for $n$-term sums with real frequencies and compact intervals $J\subset I$,
  $\sup_I|p|\le (A_T|I|/|J|)^{n-1}\sup_J|p|$ with $A_T=4e$. **Used only as an a priori growth bound** (Sec. 3.3); Sec. 3.8 notes that any
  $A_T\le 50e$ would do.
- **(PJ) Poisson–Jensen** on $D=D(x_0,\rho)$: if $f$ is analytic near $\overline D$, has no zeros on $\partial D$, and $a_j$ are its
  zeros in $D$ (with multiplicity), then for $z\in D$
  $\log|f(z)|=\int_0^{2\pi}P_\rho(z,\varphi)\log|f(x_0+\rho e^{i\varphi})|\frac{d\varphi}{2\pi}-\sum_j\log\Big|\frac{\rho^2-\overline{(a_j-x_0)}(z-x_0)}{\rho(z-a_j)}\Big|$,
  $P_\rho(z,\varphi)=\frac{\rho^2-|z-x_0|^2}{|\rho e^{i\varphi}-(z-x_0)|^2}$; $z=x_0$ is Jensen's formula. Harnack: $\frac{\rho-s}{\rho+s}\le P_\rho\le\frac{\rho+s}{\rho-s}$ for $|z-x_0|=s<\rho$.
- **(SH) Majorization in a half-plane.** If $u$ is subharmonic in $\mathbb C_+$, bounded above, upper semicontinuous on the closed
  half-plane, with $\int u^+(t)\,dt/(1+t^2)<\infty$, then $u(z)\le\int_{\mathbb R}P_z(t)u(t)\,dt$, $P_{x+iy}(t)=\frac{y}{\pi((t-x)^2+y^2)}$
  (Phragmén–Lindelöf applied to $u-P[\max(u,-K)]$, then $K\to\infty$ by monotone convergence). Also $\int P_z(t)\log|t-w|\,dt=\log|z-w|$
  for $z\in\mathbb C_+$, $w\in\mathbb C_-$.
- **(D) Descartes' rule for real exponential sums.** $g(y)=\sum_{k=1}^m\beta_ke^{\mu_ky}$ with distinct real $\mu_k$ and real $\beta_k$ not all
  zero has at most $m-1$ real zeros counted with multiplicity (induction: multiply by $e^{-\mu_1y}$, differentiate, Rolle).

Langer's zero count is not on the allowed list, so it is proved below (Lemma L) from (D) and the argument principle.

## 2. Claim (A2), $n=2$ — **[proved]** (in the precise form below)

**Theorem A2.** Let $n=2$, $\Lambda>0$, $J\subset I$, $r=|I|/|J|>1$, and put $\omega:=\Lambda|J|/4=L/(4r)$. Then
$$M_2^{=}(r;L)=\begin{cases}\dfrac{\sin((2r-1)\omega)}{\sin\omega}, & (2r-1)\omega\le\pi/2,\\[1ex] \dfrac1{\sin\omega}, & \omega<\pi/2<(2r-1)\omega,\\[1ex] 1, & \omega\ge\pi/2.\end{cases}$$
It is nonincreasing in $L$, **strictly below $2r-1$ for every $L>0$**, and tends to $2r-1$ as $L\to0$. Hence
$\sup_{L>0}M_2^{=}(r;L)=M_2(r;L)=2r-1=T_1(2r-1)$ for every $L>0$: the supremum is **not attained** by any genuine two-term sum, and it is
approached exactly in the regime $\Lambda|I|\to0$ with $|c_1|=|c_2|$, $J$ at an end of $I$ and the real zero of $p$ at the centre of $J$
(limit object: the linear polynomial $t-\mathrm{centre}(J)$). For a fixed position of $J$ the supremum is $2D/|J|$, where $D$ is the larger
distance from the centre of $J$ to an endpoint of $I$ ($D\le(2r-1)|J|/2$, with equality iff $J$ sits at an end of $I$).

*Proof.* Normalize $J=[-1,1]$, so $|I|=2r$, $I\subset[-m,m]$ with $m=2r-1$, $\Lambda=L/(2r)$, $\omega=\Lambda/2$.

(a) *Reduction to $|c_1|=|c_2|$.* $|p(t)|^2=A+B\cos(\Lambda t+\phi)$ with $A=|c_1|^2+|c_2|^2\ge B=2|c_1||c_2|$, i.e.
$|p|^2=(A-B)+2B\cos^2\frac{\Lambda t+\phi}2$. With $X=\sup_I 2\cos^2(\cdot)\ge Y=\sup_J2\cos^2(\cdot)>0$:
$\sup_I|p|^2/\sup_J|p|^2=\frac{(A-B)+BX}{(A-B)+BY}\le X/Y$, with equality if $A=B$. So it suffices to bound
$R=\sup_I|\cos(\omega t+\psi)|/\sup_J|\cos(\omega t+\psi)|$, $\psi=\phi/2$.

(b) If $\omega J+\psi$ (length $2\omega$) meets $\pi\mathbb Z$ then $R=1$. Otherwise it lies in some $(k\pi,(k+1)\pi)$; with
$v=\omega t+\psi-(k+\frac12)\pi$, $|\cos(\omega t+\psi)|=|\sin v|$, $v(J)=[v_0-\omega,v_0+\omega]\subset(-\frac\pi2,\frac\pi2)$, so
$\sup_J=\sin x$ with $x:=|v_0|+\omega<\pi/2$, and $v(I)\subset[-y,y]$ with $y:=|v_0|+m\omega$, so $\sup_I\le\sin(\min(y,\pi/2))$.

(c) Tangent line of the concave $\sin$ at $x$: $\sin(\min(y,\pi/2))\le\sin x+(y-x)\cos x=\sin x+(m-1)\omega\cos x$. As $\omega\le x\le\tan x$,
$R\le1+(m-1)\omega\cot x\le 1+(m-1)\omega\cot\omega<m$ for $\omega>0$, $m>1$ (because $\omega\cot\omega<1$).

(d) *Exact value.* For fixed $\omega$ the bound of (b) decreases in $s=|v_0|$ (log-derivative $\cot(s+m\omega)-\cot(s+\omega)<0$, resp.
$1/\sin(s+\omega)$ decreasing) and is attained for $s=0$, $J$ at an end of $I$ (so $|t|$ reaches $m$ on $I$) and $A=B$. This gives the
formula (the two first branches agree at $(2r-1)\omega=\pi/2$). $\sin(m\omega)/\sin\omega$ decreases in $\omega$ (log-derivative
$(m\omega\cot m\omega-\omega\cot\omega)/\omega<0$ since $u\cot u$ decreases on $(0,\pi)$) and tends to $m$ as $\omega\to0$. $\square$

*Numerics (evidence).* `n2_check.py`: for $r\in\{1.5,2,4,10,50\}$, $L\in\{10^{-3},0.5,2,6,20,100\}$ the tuned extremal (zero at the centre
of $J$, $J$ at the left end, $2\cdot10^5$-point grid) reproduces the formula to 6 digits in all 30 cells, 1500 random
(position, $|c_2/c_1|$, phase) samples per cell at exact spread never exceed it (relative tolerance $10^{-4}$ for grid effects), and the
formula never exceeds $2r-1$ (e.g. $r=10$: 18.999999, 18.822, 16.275, 6.692, 2.086, 1.000). Side observation while testing: a search
that allows spread $<L$ exceeds $M_2^{=}(r;L)$, as it must by monotonicity — "sup $=2r-1$" needs either spread $\le L$ or sup over $L$.

## 3. Claim (TA) — **[proved]** (via a stronger Theorem B)

Strategy: Poisson–Jensen on a disc $D(x_0,\rho)$ around the maximum point $x_0\in I$. Zeros near $J$ go into a polynomial handled by the
sharp Remez bound (R). By the Langer count there are at most $n-1$ of them plus $O(\Lambda|J|)$ extra. Far zeros pay only
$\log(1+1/\mathrm{dist})$ each, and their density is at most $\Lambda/(2\pi)$ per unit length, so that cost is integrable and puts no
$\log r$ in front of $\Lambda|I|$. The boundary term is controlled by Turán (a priori growth on $\mathbb R$) and a half-plane majorization.

### 3.1 Lemma L (Langer-type zero count)
Let $p\not\equiv0$ have $n$ terms, distinct real frequencies $\lambda_1<\dots<\lambda_n$, all $c_k\ne0$, spread $\Lambda$. Every closed
vertical strip $S=\{a\le\mathrm{Re}\,z\le b\}$ contains at most $n-1+\Lambda(b-a)/(2\pi)$ zeros of $p$ (with multiplicity).

*Proof.* The zeros lie in a horizontal strip $|\mathrm{Im}\,z|\le H_0$ (for $\mathrm{Im}\,z\to+\infty$ the term $c_1e^{i\lambda_1z}$ dominates, for
$\mathrm{Im}\,z\to-\infty$ the term $c_ne^{i\lambda_nz}$). On a vertical line, $F_x(y)=p(x+iy)=\sum_kc_ke^{i\lambda_kx}e^{-\lambda_ky}$; one of
$\mathrm{Re}\,F_x,\mathrm{Im}\,F_x$ is a real exponential sum $\not\equiv0$, so by (D) each vertical line carries $\le n-1$ zeros. Hence it suffices
to treat $a<b$ whose boundary lines carry no zeros (then approximate a closed strip from outside; counts are integers).
Take $H>H_0$, $Q=[a,b]\times[-H,H]$, positively oriented; $2\pi N=\Delta_{\partial Q}\arg p$.
Bottom ($y=-H$, $x:a\to b$): $p=c_ne^{i\lambda_nx}e^{\lambda_nH}(1+\varepsilon_1)$, $\sup|\varepsilon_1|\to0$, so $\Delta=\lambda_n(b-a)+o(1)$.
Top ($y=H$, $x:b\to a$): $p=c_1e^{i\lambda_1x}e^{-\lambda_1H}(1+\varepsilon_2)$, so $\Delta=-\lambda_1(b-a)+o(1)$.
Right side ($x=b$, $y:-H\to H$): with $\psi=\arg(c_ne^{i\lambda_nb})$, $g(y)=\mathrm{Im}(e^{-i\psi}F_b(y))=\sum_{k<n}\mathrm{Im}(e^{-i\psi}c_ke^{i\lambda_kb})e^{-\lambda_ky}$
has $\le n-2$ real zeros unless $g\equiv0$ (D). If $g\equiv0$, $e^{-i\psi}F_b$ is real and zero-free, $\Delta=0$. Otherwise the curve
$e^{-i\psi}F_b$ meets $\mathbb R$ at most $n-2$ times; on each of the $\le n-1$ pieces it stays in a closed half-plane, so $|\Delta|\le(n-1)\pi$.
The left side is the same. Thus $2\pi N\le\Lambda(b-a)+2(n-1)\pi+o(1)$ as $H\to\infty$. $\square$

### 3.2 Lemma M (growth off the real axis)
If the frequencies are centred in $[-L/2,L/2]$, then for $z=x+iy$, $y\ne0$:
$\ \log|p(x+iy)|\le\int_{\mathbb R}P_{x+i|y|}(t)\log|p(t)|\,dt+\frac L2|y|.$

*Proof.* $q_+=e^{iLz/2}p$ has frequencies in $[0,L]$, so it is bounded on $\overline{\mathbb C_+}$ ($|e^{i\mu z}|=e^{-\mu\,\mathrm{Im}z}$). Likewise
$q_-=e^{-iLz/2}p$ has frequencies in $[-L,0]$ and is bounded on $\overline{\mathbb C_-}$ (use the analytic function $\overline{q_-(\bar z)}$ on
$\mathbb C_+$). $|q_\pm|=|p|$ on $\mathbb R$ and $p$ is bounded on $\mathbb R$, so (SH) gives $\log|q_\pm(z)|\le P[\log|p|](x+i|y|)$, and
$|p(z)|=|q_\pm(z)|e^{L|y|/2}$ for $\pm y>0$. $\square$ (Sharp: $p=2i\sin(Lt/2)$ gives equality at $z=iy$.)

### 3.3 Set-up and a priori bound on the circle
Normalize $|I|=1$, frequencies centred, $\Lambda=L$. We may assume $n\ge2$, distinct $\lambda_k$ and all $c_k\ne0$: dropping vanishing terms
lowers $n$ and $\Lambda$, and the final bound is nondecreasing in both. Let $M_I=\sup_I|p|=|p(x_0)|$, $x_0\in I$; $m_J=\sup_J|p|>0$. If
$x_0\in J$ the ratio is $1$; assume $r>1$. Fix $\rho>1$ such that $C_\rho=\partial D$, $D=D(x_0,\rho)$, carries no zeros. That excludes only
countably many $\rho$, and the final bound is continuous in $\rho$. Note $J\subset I\subset D$ ($|y-x_0|\le1<\rho$ for $y\in I$).

*A priori bound from (T).* For $t\in\mathbb R$ let $d(t)=\mathrm{dist}(t,I)$; (T) applied to $I\subset\mathrm{conv}(I\cup\{t\})$ gives
$\log|p(t)|\le\log M_I+(n-1)h(t)$ with $h(t)=\log(A_T(1+d(t)))$ off $I$ and $h=0$ on $I$. Since $d(t)\le|t-x_0|$ and $A_T\ge1$:
$h(t)\le\log A_T+\log(1+|t-x_0|)$ for all $t$. For $\kappa>0$ and real $u$, $1+|u|\le\sqrt{1+\kappa^{-2}}\,|u+i\kappa|$ (the maximum of
$(1+|u|)^2/(u^2+\kappa^2)$ is $(1+\kappa^2)/\kappa^2$, at $|u|=\kappa^2$). By (SH, second part), for $\mathrm{Im}\,\zeta\ge0$:
$P[h](\zeta)\le\log A_T+\frac12\log(1+\kappa^{-2})+\log|\zeta-x_0+i\kappa|$. On $C_\rho$, with $\kappa=\rho^{1/3}$ (the minimizer):
$$P[h]\le K_H(\rho):=\log A_T+\tfrac12\log(1+\rho^{-2/3})+\log(\rho+\rho^{1/3}).$$
With Lemma M (and directly at the two real points $x_0\pm\rho$, where $h\le\log A_T+\log(1+\rho)\le K_H$): for all $\zeta\in C_\rho$
$$U(\zeta):=\log|p(\zeta)|\le B(\zeta):=\log M_I+(n-1)K_H(\rho)+\tfrac L2|\mathrm{Im}\,\zeta|.\tag{3.1}$$

### 3.4 The identity
For $y\in J$ (chosen in 3.7) let $s=|y-x_0|\le1$. Subtracting (PJ) at $z=y$ from (PJ) at $z=x_0$:
$$\log M_I-\log|p(y)|=\underbrace{\int U(\varphi)\big(1-P_\rho(y,\varphi)\big)\tfrac{d\varphi}{2\pi}}_{F}+\underbrace{\sum_{a\in Z_D}\log\frac{|x_0-a|}{|y-a|}}_{S}+\underbrace{\sum_{a\in Z_D}\log|1-w_a|}_{T},\tag{3.2}$$
with $Z_D$ the zeros in $D$ (with multiplicity) and $w_a=\overline{(a-x_0)}(y-x_0)/\rho^2$, $|w_a|\le s/\rho<1$. (The chosen $y$ has $p(y)\ne0$.)

### 3.5 Term $F$
$\int(1-P_\rho(y,\cdot))=0$ and $B-U\ge0$ on $C_\rho$ by (3.1); Harnack gives $P_\rho-1\le 2s/(\rho-s)$. Hence
$F=\int B(1-P)+\int(B-U)(P-1)\le\int B(1-P)+\frac{2s}{\rho-s}\int(B-U)$. By Jensen $\int U=\log M_I+\sum\log\frac{\rho}{|a-x_0|}\ge\log M_I$, and
$\int B=\log M_I+(n-1)K_H+L\rho/\pi$ (mean of $\rho|\sin\varphi|$ is $2\rho/\pi$), so $\int(B-U)\le(n-1)K_H+L\rho/\pi$. Constants integrate to $0$
against $1-P$. From $|\sin\varphi|=\frac2\pi-\frac4\pi\sum_{k\ge1}\frac{\cos2k\varphi}{4k^2-1}$, the harmonic extension $h_1$ of $\rho|\sin\varphi|$ has
$h_1(x_0)-h_1(y)=\frac{4\rho}\pi\sum_k\frac{(s/\rho)^{2k}}{4k^2-1}\le\frac{4\rho(s/\rho)^2}{3\pi(1-(s/\rho)^2)}$. With $s\le1$:
$$F\le\frac{2}{\rho-1}\Big[(n-1)K_H(\rho)+\frac{L\rho}{\pi}\Big]+\frac{2L\rho}{3\pi(\rho^2-1)}.\tag{3.3}$$

### 3.6 Term $T$
$\log|1-w|\le-\mathrm{Re}\,w+\frac{|w|^2}{2(1-|w|)}$ for $|w|<1$. $\sum_a(-\mathrm{Re}\,w_a)=-\frac{y-x_0}{\rho^2}\sum_a\mathrm{Re}(a-x_0)$: only zeros on the side
of $x_0$ opposite to $y$ count positively. For those put $v_a=|\mathrm{Re}(a-x_0)|\in[0,\rho)$. The ones with $v_a\ge v$ lie in a vertical strip
of width $\rho-v$, so Lemma L gives at most $n-1+L(\rho-v)/(2\pi)$ of them, and $\sum v_a=\int_0^\rho\#\{v_a\ge v\}dv\le(n-1)\rho+L\rho^2/(4\pi)$.
Also $\#Z_D\le n-1+L\rho/\pi$ (strip of width $2\rho$). With $s\le1$:
$$T\le(n-1)\Big[\frac1\rho+\frac1{2\rho(\rho-1)}\Big]+L\Big[\frac1{4\pi}+\frac1{2\pi(\rho-1)}\Big].\tag{3.4}$$

### 3.7 Term $S$: near zeros by Remez, far zeros by Langer
Let $\lambda_r:=\log s_r$, $u_0:=1/(s_r-1)$ (so $\log(1+1/u_0)=\lambda_r$), $\delta(a):=\mathrm{dist}(\mathrm{Re}\,a,J)$. Call $a\in Z_D$ *near* if $\delta(a)\le u_0$
and *far* otherwise. Let $P_{\rm near}(z)=\prod_{\rm near}(z-a)$ (degree $N_{\rm near}$). **Choose $y\in J$ with $|P_{\rm near}(y)|=\sup_J|P_{\rm near}|>0$.**
Then $p(y)\ne0$: near zeros are not at $y$, far zeros are not in $J$, and zeros outside $D$ are not in $J\subset D$.

- Near part: $\sum_{\rm near}\log\frac{|x_0-a|}{|y-a|}=\log\frac{|P_{\rm near}(x_0)|}{\sup_J|P_{\rm near}|}\le\log T_{N_{\rm near}}(2r-1)\le N_{\rm near}\lambda_r$ by (R).
- Far part: for $a=\alpha+i\beta$ far, $|x_0-\alpha|\le\delta(a)+1$ and $\mathrm{dist}(a,J)^2=\delta(a)^2+\beta^2$, so
  $\frac{|x_0-a|}{|y-a|}\le\frac{|x_0-a|}{\mathrm{dist}(a,J)}\le1+\frac1{\delta(a)}$. So the far part is $\le\sum_{\rm far}g(\delta(a))$ with $g(u)=\log(1+1/u)$,
  and $\delta(a)\le X:=\rho+1$ on $D$.
- Counting: let $G(u)=\#\{\text{far }a:\delta(a)\le u\}$. All zeros with $\delta\le u$ lie in a vertical strip of width $|J|+2u$, so by Lemma L
  $N_{\rm near}+G(u)\le n-1+\ell(u)$, $\ell(u):=L(1/r+2u)/(2\pi)$, for $u\ge u_0$.
- Stieltjes integration by parts ($G=0$ on $[0,u_0]$, $g$ decreasing): $\sum_{\rm far}g=g(X)G(X)+\int_{u_0}^XG\,(-g')\le g(X)\mathcal B^+(X)+\int_{u_0}^X\mathcal B^+(-g')$,
  $\mathcal B(u):=n-1-N_{\rm near}+\ell(u)$. If $N_{\rm near}=n-1-f$ with $f\ge0$, then $\mathcal B^+=\mathcal B$ and the right side equals
  $f\,g(u_0)+\ell(u_0)g(u_0)+\frac L\pi\int_{u_0}^Xg$. If $N_{\rm near}=n-1+k$ with $k\ge1$ (then $k\le\ell(u_0)$), $\mathcal B^+\le\ell-k$ and the right side is
  $\le -k\,g(u_0)+\ell(u_0)g(u_0)+\frac L\pi\int_{u_0}^Xg$.
- In both cases, since $g(u_0)=\lambda_r$: $S\le(n-1)\lambda_r+\ell(u_0)\lambda_r+\frac L\pi\int_{u_0}^Xg$. Using $\int_0^{u_0}g=u_0\lambda_r+\log(1+u_0)$ and
  $\ell(u_0)\lambda_r=\frac{L}{2\pi}\frac{\lambda_r}r+\frac L\pi u_0\lambda_r$:
$$S\le(n-1)\log s_r+\frac{L}{2\pi}\frac{\lambda_r}{r}+\frac L\pi G_0(X)\le(n-1)\log s_r+L\Big[\frac{c_1}{2\pi}+\frac{G_0(\rho+1)}{\pi}\Big],\tag{3.5}$$
  with $G_0(X)=\int_0^X\log(1+1/u)du=X\log(1+1/X)+\log(1+X)$ and $c_1:=\sup_{r>1}\frac{\log s_r}{r}=0.8954864\ldots$ (at $r\approx1.7235$).
  If $u_0\ge X$, all zeros of $D$ are near, $N_{\rm near}\le n-1+\ell(X)$, and the same bound follows from $X\lambda_r\le X\log(1+1/X)\le G_0(X)$.

Only the $n-1$ "free" zeros pay $\log s_r$ each. The zeros forced by the spread (density $\le L/(2\pi)$ on each side) pay
$\log(1+1/\delta)$, which is integrable at $\delta=0$; that is why there is no $\log r$ in front of $L$.

### 3.8 Theorem B and the deduction of (TA)
**Theorem B [proved].** For all $n\ge1$, $r\ge1$, all $n$-term sums with real frequencies of spread $\Lambda$, all $J\subset I$ with $|I|=r|J|$,
and every $\rho>1$:
$$\sup_I|p|\le s_r^{\,n-1}\exp\{(n-1)\alpha(\rho)+\Lambda|I|\,\beta(\rho)\}\sup_J|p|,$$
$\alpha(\rho)=\frac{2K_H(\rho)}{\rho-1}+\frac1\rho+\frac1{2\rho(\rho-1)}$, $K_H(\rho)=\log(4e)+\frac12\log(1+\rho^{-2/3})+\log(\rho+\rho^{1/3})$,
$\beta(\rho)=\frac{c_1}{2\pi}+\frac{G_0(\rho+1)}\pi+\frac{2\rho}{\pi(\rho-1)}+\frac{2\rho}{3\pi(\rho^2-1)}+\frac1{4\pi}+\frac1{2\pi(\rho-1)}$.

*Proof.* By (3.2)–(3.5): $\log M_I-\log m_J\le\log M_I-\log|p(y)|\le(n-1)(\log s_r+\alpha(\rho))+L\beta(\rho)$. $\square$

Values (`constants.py`, 30-digit mpmath): $\alpha(3)=4.4904$, $\alpha(14)=0.88396$, $\alpha(100)=0.15267$; $\beta(3)=2.1326$, $\beta(14)=2.12586$, $\beta(100)=2.6578$.

**Corollary (TA) [proved].** For all $n,r$ and $\theta\in(0,1]$:
$\sup_I|p|\le(4r)^{n-1}\exp\{6.4\theta(n-1)+\Lambda|I|(2.3+\frac2\pi\log(1+\frac1{4\theta}))\}\sup_J|p|$.

*Proof.* As $s_r<4r$, it suffices to find, for each $\theta$, a direct argument or some $\rho>1$ with $\alpha(\rho)\le6.4\theta$ and
$\beta(\rho)\le R(\theta):=2.3+\frac2\pi\log(1+\frac1{4\theta})$ ($R$ is decreasing).
(i) $\theta\ge1/6.4=0.15625$: by (T) the ratio is $\le(4er)^{n-1}\le(4r)^{n-1}e^{6.4\theta(n-1)}\le$ RHS.
(ii) $\theta_{14}:=\alpha(14)/6.4=0.138119\ldots\le\theta<0.15625$: take $\rho=14$; $\beta(14)=2.12586<R(0.15625)=2.90830\le R(\theta)$.
(iii) $0<\theta<\theta_{14}$: $\alpha$ is continuous on $(1,\infty)$, $\alpha(14)>6.4\theta$ and $\alpha(\rho)\to0$, so $\alpha(\rho)=6.4\theta$ for some $\rho>14$.
For $\rho\ge14$: $K_H\le\log(4e)+\log\rho+\frac32\rho^{-2/3}\le\log\rho+2.6446$, and $\frac1\rho+\frac1{2\rho(\rho-1)}<\frac1{\rho-1}$, so
$\alpha(\rho)\le\frac{2\log\rho+6.33}{\rho-1}$. Also $X\log(1+1/X)\le1$ and every other term of $\beta$ decreases in $\rho$, so
$\beta(\rho)\le1.25348+\frac1\pi\log(\rho+2)$ (constants evaluated at $\rho=14$; exact sum $1.2534770$). Hence $R(\theta)-\beta(\rho)\ge\Phi(\rho)$, where
$\Phi(\rho):=2.3+\frac2\pi[\log1.6+\log(\rho-1)-\log(2\log\rho+6.33)]-1.25348-\frac1\pi\log(\rho+2)$. Then $\Phi(14)=0.5353>0$, and
$\Phi'>0$ on $[14,\infty)$ because $\frac{2/\pi}{\rho-1}-\frac{1/\pi}{\rho+2}>\frac{1/\pi}{\rho-1}>\frac{4/\pi}{\rho(2\log\rho+6.33)}$. $\square$

Remarks. (a) The claimed constants hold with room: on $(0,\theta_{14}]$ the margin $R(\theta)-\beta(\rho(\theta))$ is $\ge0.832$ (minimum at
$\theta_{14}$; scan over $\rho\in[14,10^{12}]$) and grows like $\frac1\pi\log\frac1\theta$. (b) Robustness: $\alpha$ sees the Turán constant only through
$\log A_T$; a grid check (`constants2.py`) shows the deduction of (TA) still works for any $A_T\le 50e$. (c) In the regime
$\Lambda|I|\le\kappa(n-1)$, Theorem B with $\rho\approx\frac{2\pi}\kappa\log\frac1\kappa$ gives
$M^{1/(n-1)}\le s_r\exp\{(\frac1\pi+o(1))\kappa\log\frac1\kappa\}$, against $(\frac2\pi+o(1))\kappa\log\frac1\kappa$ from (TA) with its best $\theta\approx\kappa/(3.2\pi)$.

### 3.9 Consequence: $\lim_{\kappa\to0}A_\infty(\kappa)=4$, and 4 is optimal — **[proved]**, with the quantifier made explicit
Definition used: $A_\infty(\kappa):=\limsup_{n\to\infty}\sup_{r\ge1}\sup\{M^{1/(n-1)}/r\}$, the inner sup over ratios $M=\sup_I|p|/\sup_J|p|$ with $n$ terms,
$|I|=r|J|$, $\Lambda|I|\le\kappa(n-1)$.
- *Upper bound:* by Theorem B, $A_\infty(\kappa)\le\sup_r\frac{s_r}r\cdot\inf_\rho e^{\alpha(\rho)+\kappa\beta(\rho)}=4\inf_\rho e^{\alpha(\rho)+\kappa\beta(\rho)}$. With $\rho=1/\kappa$
  ($\kappa<1/14$): $\alpha(1/\kappa)\le\kappa(2\log\frac1\kappa+6.33)/(1-\kappa)\to0$ and $\kappa\beta(1/\kappa)\le\kappa(1.254+\frac1\pi\log(2+\frac1\kappa))\to0$. Using (TA)
  instead (with $\theta=\kappa$) gives the same conclusion. So $\limsup_{\kappa\to0}A_\infty(\kappa)\le4$.
- *Lower bound (polynomial limit):* for $\varepsilon>0$, $p_\varepsilon(t)=\tilde T\big(\frac{e^{i\varepsilon t}-1}{i\varepsilon}\big)$, where $\tilde T$ is $T_{n-1}$ transplanted to $J$, is an
  $n$-term sum with frequencies $0,\varepsilon,\dots,(n-1)\varepsilon$, admissible for every $\kappa>0$ once $\varepsilon|I|\le\kappa$. Also $p_\varepsilon\to\tilde T$ uniformly on $I$,
  so with $J$ at an end of $I$ we get $M\ge T_{n-1}(2r-1)-o(1)$. Hence for every $\kappa>0$:
  $A_\infty(\kappa)\ge\sup_r\lim_nT_{n-1}(2r-1)^{1/(n-1)}/r=\sup_rs_r/r=4$.
- Therefore $A_\infty(\kappa)\ge4$ for all $\kappa>0$ and $\lim_{\kappa\to0}A_\infty(\kappa)=4$; no constant $<4$ can replace $4$.
- **Quantifier caveat.** $4=\sup_rs_r/r$ is approached only as $r\to\infty$. For fixed $r$ the correct statement is
  $\lim_{\kappa\to0}\limsup_n(\sup M)^{1/(n-1)}=s_r=(\sqrt r+\sqrt{r-1})^2<4r$: the upper bound comes from Theorem B (which has $s_r^{n-1}$, not
  $(4r)^{n-1}$), the lower bound from the polynomial limit. So if $A_\infty$ were defined with $r$ fixed, then
  $\lim_{\kappa\to0}A_\infty(\kappa)=(1+\sqrt{1-1/r})^2<4$ and the literal "$=4$" would be false. The claim is right with $\sup_{r\ge1}$ (or $r\to\infty$) inside.

## 4. Numerics (evidence only, not proof)
- $n=2$: see Sec. 2.
- $n=3,4$ (`mn_lp.py`): lower estimates of $M_n^{=}(r;L)$ with $I=[0,1]$, $J=[0,1/r]$ and the target point at $x=1$. For fixed frequencies,
  $\min\sup_J|p|$ subject to $p(x)=1$ is solved as an LP: a circumscribed 48-gon replaces $|z|\le\tau$, which overestimates the ratio by at most
  $1/\cos(\pi/48)=1.0021$, plus the effect of a 300-point grid on $J$. Interior frequencies come from random starts followed by Nelder–Mead.

| $n$ | $r$ | $L=0.5$ | $L=2$ | $L=6$ | $L=15$ | $T_{n-1}(2r-1)$ | $(4r)^{n-1}$ |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 16.976 | 16.290 | 11.153 | 3.538 | 17 | 64 |
| 3 | 4 | 96.796 | 91.205 | 52.886 | 13.918 | 97 | 256 |
| 4 | 2 | 98.974 | 96.589 | 77.762 | 24.052 | 99 | 512 |
| 4 | 4 | 1350.36 | 1302.27 | 959.06 | 310.70 | 1351 | 4096 |

  All values sit below $T_{n-1}(2r-1)$, hence far below Theorem B and (TA), which are consistent but very generous there. The numerics also
  *suggest* that for these small $n$ polynomials are extremal ($M_n^{=}(r;L)\le T_{n-1}(2r-1)$, decreasing in $L$, as proved for $n=2$). This is not claimed.
- Constants: `constants.py`, `constants2.py` (values quoted in Sec. 3.8).

## 5. Phase 1 verdicts (blind)
- **(A2) [proved]**: Theorem A2. The precise regime: sup $=2r-1$, not attained for $\Lambda>0$, approached only as $\Lambda|I|\to0$, with $J$ at an
  end of $I$; for spread exactly $L>0$ the exact value is the formula of Theorem A2.
- **(TA) [proved]** via Theorem B, which is stronger ($s_r^{n-1}$ in place of $(4r)^{n-1}$, smaller constants). It uses (T) with $4e$ only as an a priori
  growth bound and stays valid for any $A_T\le50e$.
- **Consequence [proved]**: $\lim_{\kappa\to0}A_\infty(\kappa)=4$, with $A_\infty(\kappa)\ge4$ for every $\kappa>0$, provided the sup over $r$ is inside the definition.
  For fixed $r$ the limit is $s_r/r<4$ (Sec. 3.9 caveat).

*Phase 1 saved before any other file of `targets/turan-constant/` was opened.*

# PHASE 2 — comparison with `constructor_A.md` (read only after Phase 1 was saved)

Constructor A's mechanism differs from mine:
- Constructor A: global Hadamard factorization $p=Ce^{\beta z}QR$ with a window $|\mathrm{Re}\,z|\le W=L/(2\theta)$; Langer count; $|\mathrm{Re}\,\beta|$
  from the vertical argument bound (L′); far zeros through $\sum|\mathrm{Re}\,z_j|^{-2}$. It uses **no Turán lemma**.
- My Phase 1: local Poisson–Jensen on $D(x_0,\rho)$, with Turán (4e) as the a priori bound and the half-plane majorization.
- Common to both: near-$J$ zeros via sharp Remez/Chebyshev, and zeros beyond the first $n-1$ charged $\log(1+c/\mathrm{dist})$ with Langer density, so no $\log r$ multiplies $\Lambda|I|$.

## Line-by-line check of constructor A

| Item | Check | Agreement with Phase 1 |
|---|---|---|
| §1 TC1, reduction $q=\mathrm{Re}(\xi p)$, $q=R\cos(\omega t/2-\phi)$ | correct ($\lvert q\rvert\le\lvert p\rvert$, $q(x_0)=\lvert p(x_0)\rvert$) | different reduction from mine (I reduce to $\lvert c_1\rvert=\lvert c_2\rvert$); same conclusion |
| Lemma 1.1 ($d$ 1-Lipschitz, $w\ge h/2$, $d\le sw$, concavity / Jordan) | every step verified | same bound $2r-1$ |
| TC1 lower bound $p_\varepsilon\to 2t/\ell-1$ | correct | same (polynomial limit, $J$ at an end) |
| TC1 content | sup $=2r-1$, $A_2=2$; it does **not** state strictness for $\Lambda>0$ or the exact value at fixed spread | my Theorem A2 adds both; their §4 "Checks $n=2$" formula $\sin(\omega x/2)/\sin(\omega/2)$ equals my $M_2^{=}$ ($J=[-1,1]$, $x=2r-1$) |
| §2.1 (H) Hadamard, genus $\le1$ | correct (order $\le1$, $\sum\lvert z_j\rvert^{-2}<\infty$; genus-0 case absorbed in $e^{\beta z}$) | not used by me |
| (L) Langer, (L′) vertical argument $\le\pi(n-1)$ | correct; (L′) is the side estimate inside my Lemma L proof (they make $q(s_1)=0$; I kill the top coefficient — equivalent) | agrees |
| (C) Chebyshev with $\lvert x-a\rvert\le L-\ell/2$ | correct | = my (R) |
| (2.1) $\sup_I/\sup_J\le\frac{\sup_I\lvert Q\rvert}{\sup_J\lvert Q\rvert}e^{\lvert\mathrm{Re}\beta\rvert L+\mathrm{osc}_I\log\lvert R\rvert}$ | correct ($R\ne0$ on $I$ since $W\ge L$) | — |
| Lemma 2.1 $\Sigma_W\le\frac{n-1}{W^2}+\frac{2\Lambda}{\pi W}$ | Stieltjes step re-derived; correct | same integration-by-parts device as my 3.7 |
| (2.2), (2.3) $\mathrm{osc}_I\log\lvert R\rvert\le\frac{\theta^2}{1-\theta}(n-1)+\frac{\theta}{1-\theta}\frac{\Lambda L}\pi$ | correct ($R'/R=\sum z/(z_j(z-z_j))$, $L^2/4=\theta^2W^2$) | — |
| (2.4) $\lvert\mathrm{Re}\beta\rvert L\le3\sqrt\pi\theta(n-1)+\frac{3}{2\sqrt\pi}\Lambda L$ | correct ($\Delta\arg e^{\beta z}=2\omega\mathrm{Re}\beta$; optimize $\omega$; AM–GM $\sqrt{(2u+v)(u+2v)}\le\frac32(u+v)$) | replaces my Turán + majorization step; nicer (self-contained) |
| §2.6 near zeros, ordering $d_{(i)}\ge\pi(i-n+1)/\Lambda$, charging, $\int_0^M\log(1+b/x)dx$ | all correct; $M/b=1/(4\theta)$ | same mechanism as my 3.7 (they use $\log(1+2L/d)$ and threshold $\ell$; I use $\log(1+1/\delta)$ and threshold $u_0$) |
| §2.7 arithmetic $3\sqrt\pi+1=6.3174<6.32$; $\frac{\log4+3}\pi+\frac3{2\sqrt\pi}=1.3962+0.8463=2.2425<2.25$ | recomputed; correct | consistent with the claimed 6.4, 2.3 |
| Remark (ii) numbers ($4e^{0.2467}=5.119$) | correct | — |
| Corollary A1 $A(\kappa)=4e^{\kappa(8.7+\frac2\pi\log(1+\frac1{4\kappa}))}$, $4\cdot2^{-1/(n-1)}\le A_n(\kappa)$ | correct (sup over $r$ inside) | = my 3.9 |
| §3 Theorem A′ (fixed $r$: limit $\rho(r)=s_r$) | sketch checked: $s=\max\{1,\frac12+\frac r{\rho(r)-1}\}$ makes each $N_2$ factor $\le\rho(r)$; rest as in §2 | = my 3.9 quantifier caveat (I get it from Theorem B's $s_r^{n-1}$) |
| §4 Theorem B (local exactness), §5 numerics, §6 gap | outside the claims audited here; not re-proved | their numerics (EC for $n\le6$, ratio decreasing in spread) agree with my $n=3,4$ LP table and with my exact $n=2$ monotonicity |

## Discrepancies found
1. **Range of $\theta$.** Constructor A proves Theorem A only for $\theta\in(0,\frac12]$, because (2.7) uses $\theta/(1-\theta)\le1$. The claim as given to me
   says $\theta\in(0,1]$. That range is still true: for $\theta\ge1/6.4$ it follows from Turán's lemma (my Sec. 3.8 (i)), and my Theorem B also covers all
   $\theta$. *Fix (minor, fully specified):* add "for $\theta\in(\frac12,1]$ the bound follows from Turán's lemma, since $e^{6.4\theta}\ge e^{3.2}>e$", or state the
   theorem for $\theta\le\frac12$ only. The asymptotic consequence uses only small $\theta$ and is unaffected.
2. **Turán constant cited.** Constructor A writes "Turán's $2e$" (§2.7 Remark (ii), §6.1 "$A_\infty\in[4,2e]$"). The record of Nazarov 1992 in
   `catalog/papers/P004.md` and arXiv:2607.17505 (1.3) give $4e$. No proof in constructor A uses this constant, so the claims are unaffected. But the
   stated open window $[4,2e]$ needs a primary source for $2e$; otherwise it should read $[4,4e]$.
3. **Constants.** Constructor A gets $6.32\,\theta$ and $2.25$ (inside the claimed $6.4$, $2.3$). My Theorem B gets $s_r^{n-1}$ in place of $(4r)^{n-1}$,
   with margin $\ge0.83$ in the $\Lambda|I|$-coefficient, and a leading regime exponent $(\frac1\pi+o(1))\kappa\log\frac1\kappa$ vs $(\frac2\pi+o(1))\kappa\log\frac1\kappa$.
   This is not a conflict: different trade-offs, and both imply (TA) on their ranges.
4. **(A2) precision.** Constructor A's TC1 gives the supremum. My Theorem A2 adds that it is strict for every $\Lambda>0$ ($r>1$) and gives the exact
   fixed-spread value. No conflict.
5. **Quantifier for "$\lim A_\infty=4$".** Both need $\sup_r$ inside $A_\infty$ (constructor A: "for all $n$ and all $r$"). For fixed $r$ both get $s_r=\rho(r)$
   (their Theorem A′, my Sec. 3.9). No conflict.
6. **Dependence on Turán's lemma.** My proof uses it as an a priori bound; constructor A's does not. So constructor A's route is the better one for
   the ledger, and mine is an independent confirmation that also covers $\theta\in(\frac12,1]$.

## Verdicts (level 1)
- **(A2): VALID.** The independent reconstruction (Theorem A2) succeeded and agrees with TC1; constructor A's proof was checked line by line.
- **(TA): VALID.** My independent proof (Theorem B) gives the inequality for all $\theta\in(0,1]$, using Turán's lemma ($4e$; any $A_T\le50e$ suffices) as a black box.
  Constructor A's self-contained proof was checked line by line and is correct for $\theta\in(0,\frac12]$; the range $(\frac12,1]$ needs the one-line Turán remark
  (discrepancy 1).
- **Consequence $\lim_{\kappa\to0}A_\infty(\kappa)=4$, with 4 optimal: VALID**, provided $\sup_{r\ge1}$ is inside $A_\infty$. For fixed $r$ the limit is $s_r/r=(1+\sqrt{1-1/r})^2<4$
  (agreeing with constructor A's Theorem A′).
