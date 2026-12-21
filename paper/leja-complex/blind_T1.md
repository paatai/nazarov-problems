# Blind reconstruction T1 (paper `leja-complex`, problem N162)

Curated by Paata Ivanisvili.

Role: blind reconstructor, level 1 (statements only). Brief: `paper/leja-complex/blind_T1_statements.md`.

## Log
- 2026-12-21 00:19 PT — started. Read the brief, `targets/ROLES.md`, and `main.tex` (revision 2): §§1–2 (definitions,
  (eq:tauleja), $I_\tau$, Lemmas 2.2–2.3), §7 (Definition 7.1, Propositions 7.2–7.4), §8 (Lemma 8.1 through Remark 8.9),
  §10 (Problem 10.1), and the N162 problem sheet. Did NOT open `AUDIT_paper_*.md`, `code_audit*/`, `REVISIONS.md`,
  `targets/leja-complex/`, and also not `STATUS.md` or `code/` (not on the allowed list).
- 2026-12-21 00:32 PT — file created with the proof plan.
- 2026-12-21 00:47 PT — full proof of T1, T2 and the scope analysis T3 written (sections 0–4). Numerics running.
- 2026-12-21 00:50 PT — numerics finished; summary (section 5) and verdicts (section 6) added. Corrected the T3 text:
  Problem 10.1 as written in revision 2 already lets $A,C$ depend on $\tau$ and $K$, so T2 is about its $K$-uniform variant.
- 2026-12-21 00:51 PT — final pass over the whole file (constants in Lemma C, numerics wording). Final version.

## Numbering check (revision 2)
Section 7 = separated complex Key Lemma, Section 8 = failure in the plane, Section 10 = open problems. Hence:
Definition 7.1 = `def:ckl`; Proposition 7.2 = `prop:ckl-P`; Lemma 8.1 = `lem:binary`; Lemma 8.2 = `lem:block`;
Lemma 8.4 = `lem:stack`; Corollary 8.6 = `cor:binstack`; Theorem 8.7 = `thm:fail`; Remark 8.9 = `rem:fail-scope`;
Problem 10.1 = `prob:ckl`. Lemmas 2.2 and 2.3 are the two reductions (`lem:R1`: $|L_{k,n}(x)|\le I_\tau(x_k,\dots,x_{n-1},x)$;
`lem:R2`: all nodes are $\Delta_\delta$-separated, $\Delta_\delta=\tau\delta e^{-nG(\delta)}$).

---------------------------------------------------------------------------------------------------------------------

## 0. Summary

* **T1: VALID.** Complete proof below with the explicit choice
  $$\vartheta=\min\Bigl\{3^{-4L^2N},\ \frac{1-\tau/T}{12LN}\Bigr\},\qquad \varepsilon_m=\vartheta^{\,L-2+m}\ (2\le m\le L),\qquad \eta=3^{1-L}\vartheta^{2L},$$
  where $T=T_{L,N}=\prod_{j=1}^{L-2}(1-3^{-jN})$. The threshold $T$ is exactly what the proof gives, and it is sharp for
  this family of sets: for every admissible choice of $\eta<\varepsilon_L<\dots<\varepsilon_2$ and every $\tau\ge T$
  the sequence of (b) is not $\tau$-Leja in $K$ (for $L\ge3$ it fails at the first point $a_2v_0$ of the innermost outer
  block; for $L=2$ and $\tau=1$ it fails at the point $0$).
* **T2: VALID** (from T1 and the lower bound $I_1(Y_{L,3}(V_{2^p}))\ge(2/3)^{L-1}2^{pL}$ of Corollary 8.6, which I
  re-proved by a slightly different route, §3.1). It concerns the $K$-uniform variant of Problem 10.1, as the claim says;
  Problem 10.1 as written in revision 2 lets $A,C$ depend on $\tau$ and $K$.
* **T3:** T1/T2 bear on none of the three items. In particular they do **not** contradict the inequality that the
  proof of Proposition 7.2 actually needs (with $D=\operatorname{diam}K$ and $\Delta=\tau\delta e^{-nG(\delta)}$): in the
  T1 examples the outer points $a_mv_t$ sit at distance $r_m\varepsilon_m$ from the tail points $r_mv_t$, so
  $\Delta_\delta\le\varepsilon_L$ for every $\delta$, and one checks $I_\tau(y)\le\tau^{-1}\operatorname{diam}(K)/\Delta_\delta$
  for all $\delta>0$ (§4). What T2 refutes is the $K$-uniform formulation of Problem 10.1, in which $(D,\Delta)$ is any
  scale pair of the tail $y$ alone.

---------------------------------------------------------------------------------------------------------------------

## 1. Conventions and two facts about the bit-reversal points

$N=2^p$ with $p\ge1$, $L\ge2$, $r_m=3^{m-L}$ ($1\le m\le L$), $T=\prod_{j=1}^{L-2}(1-3^{-jN})$ ($T=1$ if $L=2$),
$0<\tau<T$. For $k=\sum_l\epsilon_l2^l$ let $\theta_k=\sum_l\epsilon_l2^{-l-1}$, $v_k=e^{2\pi i\theta_k}$,
$\omega_k(z)=\prod_{j<k}(z-v_j)$, $\sigma_1(k)=\sum_l\epsilon_l$.

**(B1)** For $h\ge0$, $k\mapsto2^h\theta_k$ reverses the lowest $h$ binary digits, so it is a bijection of
$\{0,\dots,2^h-1\}$; hence $v_0,\dots,v_{2^h-1}$ are the $2^h$-th roots of unity, each once. In particular, for $t<N$
we have $v_t^N=1$, and for every $c\in\mathbb C$
$$\prod_{t<N}(z-cv_t)=z^N-c^N .\tag{1.1}$$
**(B2)** For $0\le r<2^h$: $\theta_{2^h+r}=\theta_r+2^{-h-1}$, i.e. $v_{2^h+r}=\zeta_hv_r$ with $\zeta_h=e^{i\pi/2^h}$.

**Lemma 1 (Lemma 8.1; Chkifa).** $|\omega_u(w)|\le2^{\sigma_1(u)}$ for $|w|\le1$, and $|\omega_u(v_u)|=2^{\sigma_1(u)}$.

*Proof.* Induction on $u$; $u=0$ is trivial. Write $u=2^h+r$, $0\le r<2^h$, so $\sigma_1(u)=1+\sigma_1(r)$. By (B1), (B2),
$\omega_u(w)=(w^{2^h}-1)\prod_{t<r}(w-\zeta_hv_t)=(w^{2^h}-1)\,\zeta_h^r\,\omega_r(w/\zeta_h)$. For $|w|\le1$ the first
factor is at most $2$ and the last at most $2^{\sigma_1(r)}$. At $w=v_u=\zeta_hv_r$: $v_r^{2^h}=1$ (as $2^h\theta_r\in\mathbb Z$),
so $w^{2^h}=\zeta_h^{2^h}=-1$, and $|\omega_r(v_r)|=2^{\sigma_1(r)}$. $\square$

**Lemma 2 (partial blocks).** For $c>0$ and $0\le u<N$ let $G_{c,u}(z)=\prod_{t<u}(z-cv_t)=c^u\omega_u(z/c)$. Then
$$|G_{c,u}(z)|\le2^{\sigma_1(u)}\max(c,|z|)^u\quad(z\in\mathbb C),\qquad |G_{c,u}(cv_u)|=2^{\sigma_1(u)}c^u .$$

*Proof.* For $|z|\le c$ and at $z=cv_u$ this is Lemma 1. The function $w\mapsto w^{-u}\omega_u(w)=\prod_{t<u}(1-v_t/w)$ is
holomorphic on $\{|w|>1\}\cup\{\infty\}$ and continuous up to $|w|=1$, where it is bounded by $2^{\sigma_1(u)}$ (Lemma 1);
by the maximum principle $|\omega_u(w)|\le2^{\sigma_1(u)}|w|^u$ for $|w|\ge1$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 2. Claim T1

### 2.1 Parameters (explicit)
Put
$$\sigma=1-\frac\tau T\in(0,1),\qquad \vartheta=\min\Bigl\{3^{-4L^2N},\frac{\sigma}{12LN}\Bigr\},\qquad
\varepsilon_m=\vartheta^{L-2+m}\ (2\le m\le L),\qquad \eta=r_1\vartheta^{2L},\qquad h=\frac\eta{r_1}=\vartheta^{2L},$$
and $a_m=r_m(1+\varepsilon_m)$. Since $0<\vartheta<1$ and $r_1<1$:
$0<\eta<\vartheta^{2L}<\varepsilon_L<\varepsilon_{L-1}<\dots<\varepsilon_2<1$, as required. Facts used below:

* **(N1)** $N\vartheta\le N3^{-16N}\le10^{-14}$. Hence for $x\in\{\vartheta,h,\varepsilon_m\}$: $(1+x)^N\le e^{Nx}\le1+2Nx\le1.0001$.
  Also $e^y\le1+2y$ for $0\le y\le1$.
* **(N2)** $1/\tau=1/(T(1-\sigma))\ge1/(1-\sigma)\ge1+\sigma$, and $\sigma\ge12LN\vartheta$.
* **(R) Radii.** Call $r_1$ the radius of level 1 and $r_m,a_m$ the radii of level $m\ge2$. If $c<c'$ are radii of
  different levels $j<j'$, then $c\le r_j(1+\varepsilon_2)$ and $c'\ge r_{j'}\ge3r_j$, so
  $(c/c')^{N}\le((1+\varepsilon_2)/3)^2\le0.12$, $(c/c')^{N/2}\le(1+\varepsilon_2)/3\le0.34$, and
  $$|c^N-c'^N|\ge\tfrac78\max(c,c')^N .\tag{2.1}$$

### 2.2 Part (a)
Write $D_0=\bar B(0,\eta)$ (level 0), $D_{1,t}=\bar B(r_1v_t,\eta)$ (level 1),
$B_{m,t}=\bar B\bigl(r_m(1+\tfrac{\varepsilon_m}2)v_t,\tfrac{r_m\varepsilon_m}2\bigr)$ (level $m\ge2$); $B_{m,t}$ is the disc with
diameter $[r_mv_t,a_mv_t]$, and $B_{m,t}\subset\{r_m\le|z|\le a_m\}$.
* Different levels are disjoint: $D_0\subset\{|z|\le\eta\}$, $D_{1,t}\subset\{r_1-\eta\le|z|\le r_1+\eta\}$, and
  $\eta<r_1-\eta$, $r_1+\eta<3r_1=r_2$, $a_m=r_m(1+\varepsilon_m)<3r_m=r_{m+1}$.
* Same level: the centres of $B_{m,t}$, $B_{m,t'}$ ($t\ne t'$) are at distance
  $\ge r_m\cdot2\sin(\pi/N)\ge4r_m/N>r_m\varepsilon_m$ = sum of the radii (we used $\sin x\ge2x/\pi$ on $[0,\pi/2]$ and
  $\varepsilon_m<4/N$); similarly $|r_1v_t-r_1v_{t'}|\ge4r_1/N>2\eta$.

So $K$ is the disjoint union of $LN+1$ closed discs of positive radius. *Regular:* $\Omega=\overline{\mathbb C}\setminus K$
is connected and every component of $\partial\Omega$ is one of the boundary circles, a non-degenerate continuum; by
Ransford, *Potential theory in the complex plane*, Thm 4.2.2, every point of $\partial\Omega$ is regular, so $g_K$ is
continuous. *Uniformly perfect:* let $\rho_{\min}$ be the smallest radius and $\gamma=\rho_{\min}/\operatorname{diam}K$.
For $x\in K$ in the disc $D$ of radius $\rho_D\ge\rho_{\min}$, $\zeta\mapsto|\zeta-x|$ maps the connected set $D$ onto
an interval containing $[0,\rho_D]$. If $r\le\rho_{\min}$ take $|\zeta-x|=r$; if $\rho_{\min}<r<\operatorname{diam}K$ take
$|\zeta-x|=\rho_{\min}\in[\gamma r,r]$. $\square$

### 2.3 Geometry of the discs
**Lemma 3.** Let $z\in K$.
1. If $z\in B_{j,t}$ ($j\ge2$): $z=v_t\zeta$, $\zeta=\rho e^{i\varphi}$ with $r_j\le\rho\le a_j$, $|\varphi|\le\varepsilon_j$,
   $|\zeta-a_j|\le a_j-r_j$, $|\zeta-r_j|\le a_j-r_j$, and $z^N=\zeta^N$.
2. If $z\in D_{1,t}$: $z=v_t\zeta$, $\zeta=\rho e^{i\varphi}$ with $r_1(1-h)\le\rho\le r_1(1+h)$, $|\varphi|\le2h$,
   $|\zeta-r_1|\le\eta$, $z^N=\zeta^N$.
3. If $z\in D_0$: $|z|\le\eta$. Always $|z|\le a_L\le1.0001$.

*Proof.* $z^N=\zeta^N$ because $v_t^N=1$. For (1): $\zeta$ lies in the disc with diameter $[r_j,a_j]$, centre
$c=r_j(1+\varepsilon_j/2)$, radius $\rho_0=r_j\varepsilon_j/2$; so $\rho\in[c-\rho_0,c+\rho_0]=[r_j,a_j]$,
$\sin|\varphi|\le\rho_0/c\le\varepsilon_j/2$, and $|\varphi|\le\frac\pi2\cdot\frac{\varepsilon_j}2<\varepsilon_j$ ($\arcsin y\le\pi y/2$ on $[0,1]$);
the distance from $\zeta$ to an endpoint of a diameter is at most the diameter $a_j-r_j$. (2) is the same with
$\sin|\varphi|\le h$. $\square$

**Lemma 4 (one factor).** Let $C>0$.
* (a) In the situation of Lemma 3(1) or 3(2): $|z^N-C|\le|\rho^N-C|+N|\varphi|\sqrt{C\rho^N}$.
* (b) If moreover $\rho^N\le C$ and $N|\varphi|\le1$, then $|z^N-C|\le C$.
* (c) For every $z\in\mathbb C$: $|z^N-C|\le|z|^N+C\le2\max(|z|^N,C)$.
* (d) $z\in B_{j,t}$: $|z^N-a_j^N|\le N\varepsilon_jr_ja_j^{N-1}\le N\varepsilon_ja_j^N$ and
  $|z^N-r_j^N|\le N\varepsilon_jr_ja_j^{N-1}\le1.0001N\varepsilon_jr_j^N$; $z\in D_{1,t}$: $|z^N-r_1^N|\le N\eta(r_1+\eta)^{N-1}\le1.0001Nhr_1^N$.
* (e) $a_j^N-r_j^N\ge N\varepsilon_jr_j^N$ and $a_j^N-r_j^N\le N\varepsilon_ja_j^N$.

*Proof.* (a) $|z^N-C|^2=|\rho^Ne^{iN\varphi}-C|^2=(\rho^N-C)^2+2C\rho^N(1-\cos N\varphi)\le(\rho^N-C)^2+C\rho^N(N\varphi)^2$, and
$\sqrt{A^2+B^2}\le|A|+|B|$. (b) $|z^N-C|^2=C^2-\rho^N(2C\cos N\varphi-\rho^N)\le C^2$ since $\cos N\varphi\ge\cos1>\frac12$.
(d), (e): $\zeta^N-b^N=(\zeta-b)\sum_{i<N}\zeta^ib^{N-1-i}$ with $|\zeta|,b\le a_j$ (resp. $\le r_1+\eta$), Lemma 3 and (N1);
$a^N-r^N=(a-r)\sum_ia^{N-1-i}r^i\in[N(a-r)r^{N-1},N(a-r)a^{N-1}]$. $\square$

### 2.4 The polynomials
Let $x_0,\dots,x_{n-1}$, $n=(2L-1)N$, be the sequence of (b), and $P_k(z)=\prod_{j<k}(z-x_j)$. Its points are distinct
and lie in $K$ ($a_mv_t$ and $r_mv_t$ are the endpoints of the diameter of $B_{m,t}$; $0$ and $r_1v_t$ are the centres of
$D_0$ and $D_{1,t}$). By (1.1):
* **(I)** $k=(L-m)N+u$, $2\le m\le L$, $0\le u<N$, $k\ge1$: $x_k=a_mv_u$ and
  $P_k(z)=\prod_{m'=m+1}^{L}(z^N-a_{m'}^N)\cdot G_{a_m,u}(z)$.
* **(II)** $k=k_0:=(L-1)N$: $x_k=0$ and $P_k(z)=Q(z):=\prod_{m=2}^{L}(z^N-a_m^N)$.
* **(III)** $k=k_0+1+(s-1)N+u$, $1\le s\le L$, $0\le u<N$, $(s,u)\ne(L,N-1)$: $x_k=r_sv_u$ and
  $P_k(z)=z\,Q(z)\prod_{i=1}^{s-1}(z^N-r_i^N)\cdot G_{r_s,u}(z)$.

If $x_k=cv_u$ then $x_k^N=c^N$, so every full-block factor at $x_k$ is the real number $c^N-C$, and
$|G_{c,u}(x_k)|=2^{\sigma_1(u)}c^u$ (Lemma 2). We prove
$$|P_k(z)|\le\tau^{-1}|P_k(x_k)|\qquad(1\le k\le n-1,\ z\in K),\tag{$\star$}$$
which is (eq:tauleja). The *level* of $z\in K$ is $0$, $1$ or $j$ according as $z\in D_0$, $D_{1,t}$ or $B_{j,t}$.
All ratios below are $|f(z)|/|f(x_k)|$ for the individual factors $f$ of $P_k$.

### 2.5 Stage (I): the outer blocks
*$m=L$* ($1\le k\le N-1$): $P_k=G_{a_L,u}$ and $|z|\le a_L$ on $K$, so $|P_k(z)|\le2^{\sigma_1(u)}a_L^u=|P_k(x_k)|$.

Let $2\le m\le L-1$, $C_{m'}=a_{m'}^N$ for $m<m'\le L$.

**(I.1) $z$ of level $<m$ (including $D_0$).** $|z|<a_m$, so the $G$-ratio is $\le1$. If $z\in D_0$:
$|z^N-C_{m'}|\le C_{m'}+\eta^N\le C_{m'}(1+h^N)$. If $z$ has level $1\le j\le m-1$: $\rho\le\max(r_1(1+h),a_j)<a_{m'}$
and $N|\varphi|\le\max(2Nh,N\varepsilon_j)\le1$, so $|z^N-C_{m'}|\le C_{m'}$ by Lemma 4(b). At $x_k$ the factor is
$C_{m'}-a_m^N$. Hence
$$\frac{|P_k(z)|}{|P_k(x_k)|}\le\prod_{m'=m+1}^{L}\frac{1+h^N}{1-(a_m/a_{m'})^N}.\tag{2.2}$$
Now $(a_m/a_{m'})^N\le3^{-dN}(1+\varepsilon_m)^N\le3^{-dN}(1+2N\varepsilon_2)$ with $d=m'-m\in[1,L-2]$, and since
$3^{-dN}/(1-3^{-dN})\le\frac18$,
$$1-(a_m/a_{m'})^N\ge(1-3^{-dN})\Bigl(1-\frac{2N\varepsilon_2}8\Bigr).$$
As $0<1-3^{-dN}<1$ and $L-m\le L-2$: $\prod_{m'}(1-(a_m/a_{m'})^N)\ge T(1-N\varepsilon_2/4)^{L}\ge T(1-LN\vartheta/4)$.
Also $\prod(1+h^N)\le e^{Lh^N}\le1+2L\vartheta$. So $\tau\cdot(2.2)\le(1-\sigma)(1+2L\vartheta)/(1-LN\vartheta/4)\le1$,
because $(1-\sigma)(1+2L\vartheta)\le1+2L\vartheta-\sigma\le1-LN\vartheta/4$ by $\sigma\ge12LN\vartheta$.
**This is the only place where $T$ enters.**

**(I.2) $z\in B_{m,t}$.** $|z|\le a_m$, so the $G$-ratio is $\le1$. By Lemma 4(a),(e) ($\rho\in[r_m,a_m]$, $|\varphi|\le\varepsilon_m$):
$|z^N-C_{m'}|\le(C_{m'}-a_m^N)+(a_m^N-r_m^N)+N\varepsilon_m\sqrt{C_{m'}a_m^N}$, with $a_m^N-r_m^N\le N\varepsilon_ma_m^N\le0.12N\varepsilon_mC_{m'}$,
$\sqrt{C_{m'}a_m^N}\le0.34C_{m'}$ and $C_{m'}-a_m^N\ge\frac78C_{m'}$ (by (R)). Each ratio is $\le1+\frac87(0.12+0.34)N\varepsilon_m\le1+0.53N\varepsilon_m$;
the product is $\le e^{0.53LN\vartheta}\le1+1.06LN\vartheta\le1+\sigma\le1/\tau$.

**(I.3) $z\in B_{j,t}$, $j>m$.** Put $\Theta=\max(1,|z|/a_m)\le a_L/a_2\le3^{L-1}$. Factor $m'=j$: $|z^N-a_j^N|\le N\varepsilon_ja_j^N$
(Lemma 4(d)) against $a_j^N-a_m^N\ge\frac78a_j^N$: ratio $\le\frac87N\varepsilon_j$. Other factors: by Lemma 4(c) and (2.1),
ratio $\le\frac{2\max(|z|,a_{m'})^N}{\frac78a_{m'}^N}\le\frac{16}7\Theta^N$. $G$: ratio $\le\Theta^{u}\le\Theta^N$ (Lemma 2). Total:
$\le\frac87N\vartheta\,(16/7)^L3^{(L-1)LN}\le3^{L^2N}\vartheta\le3^{-3L^2N}<1$.

### 2.6 Stage (II): the point $0$
$|P_k(0)|=\prod_ma_m^N$. **(II.1)** $z\in D_0$: $|Q(z)|\le\prod(a_m^N+\eta^N)$, ratio $\le(1+h^N)^L\le1+2L\vartheta\le1/\tau$.
**(II.2)** $z\in D_{1,t}$: $\rho<a_m$ and $N|\varphi|\le2Nh\le1$, so every factor is $\le a_m^N$ (Lemma 4(b)): ratio $\le1$.
**(II.3)** $z\in B_{j,t}$: factor $m=j$ gives $\le N\varepsilon_j$, every other factor $\le2(a_L/a_2)^N\le2\cdot3^{(L-1)N}$; total
$\le N\vartheta\,2^L3^{L(L-1)N}<1$.

### 2.7 Stage (III): the tail $0,r_1v_0,\dots$
**(III.1) $s=1$, $z\in D_{1,t}$** (Lemma 3(2)). Factor $z$: $\rho/r_1\le1+h$. Factors $C=a_m^N$ ($m\ge2$, so $r_1^N\le C/9$):
by Lemma 4(a), $|z^N-C|\le(C-r_1^N)+r_1^N(1-(1-h)^N)+2Nh\sqrt{C}\,r_1^{N/2}(1+h)^{N/2}\le(C-r_1^N)+Nhr_1^N+\frac23(1.0001)NhC$,
and $C-r_1^N\ge\frac89C$; ratio $\le1+\frac98(\frac19+0.667)Nh\le1+0.89Nh$. $G$: ratio $\le(1+h)^u\le(1+h)^N$.
Total $\le\exp((N+1)h+0.89LNh)\le e^{2LNh}\le1+4LN\vartheta\le1/\tau$.

**(III.2) $s\ge2$, $z\in B_{s,t}$** (Lemma 3(1), $\rho\in[r_s,a_s]$, $|\varphi|\le\varepsilon_s$).
* factor $z$: $\le a_s/r_s=1+\varepsilon_s$;
* factor $m=s$: $|z^N-a_s^N|\le N\varepsilon_sr_sa_s^{N-1}$ against $a_s^N-r_s^N\ge N\varepsilon_sr_s^N$: ratio $\le(1+\varepsilon_s)^{N-1}$;
* $m>s$, $C=a_m^N$: $|z^N-C|\le(C-r_s^N)+N\varepsilon_s\sqrt{Ca_s^N}$, $C-r_s^N\ge\frac89C$, $\sqrt{Ca_s^N}\le0.34C$: ratio $\le1+0.39N\varepsilon_s$;
* $m<s$, $C=a_m^N\le0.12r_s^N$ (and likewise $i<s$, $C=r_i^N$): $\rho^N\ge C$, so
  $|z^N-C|\le(r_s^N-C)+(a_s^N-r_s^N)+N\varepsilon_s\sqrt{Ca_s^N}$ with $a_s^N-r_s^N\le1.0001N\varepsilon_sr_s^N$,
  $\sqrt{Ca_s^N}\le0.35r_s^N$, $r_s^N-C\ge\frac78r_s^N$: ratio $\le1+\frac87(1.0001+0.35)N\varepsilon_s\le1+1.56N\varepsilon_s$;
* $G$: ratio $\le(1+\varepsilon_s)^u\le(1+\varepsilon_s)^N$.

There are $L-2$ factors $m\ne s$ and $s-1\le L-1$ factors $i<s$. Total
$\le(1+\varepsilon_s)^{2N}(1+1.56N\varepsilon_s)^{2L-3}\le e^{4.2LN\varepsilon_s}\le1+8.4LN\vartheta\le1/\tau$.

**(III.3) $z$ of level $j\ne s$.**

**Lemma C.** In stage (III), for $z$ of level $j\ne s$: $|P_k(z)|\le3^{2L^2N}\cdot2.7N\vartheta\cdot|P_k(x_k)|<|P_k(x_k)|$.

*Proof.* Classify the factors $f$ of $P_k$ (namely $z$, $z^N-a_m^N$ for $2\le m\le L$, $z^N-r_i^N$ for $i<s$, and $G=G_{r_s,u}$):
* $Z$ ("small at $z$"): the factor $z$ if $j=0$; $z^N-r_1^N$ if $j=1<s$; $z^N-a_j^N$ if $j\ge2$, and also $z^N-r_j^N$ if $2\le j<s$;
* $X$ ("small at $x_k$"): $z^N-a_s^N$ if $s\ge2$;
* the rest. ($Z\cap X=\varnothing$ since $j\ne s$.)

Let $\Theta=\max(1,|z|/r_s)\le a_L/r_1=3^{L-1}(1+\varepsilon_L)$. Ratios:
* rest, full block of radius $c$ ($c=a_m$, $m\notin\{j,s\}$, or $c=r_i$, $i<s$, $i\ne j$): $c$ and $r_s$ have different levels,
  so by (2.1) and Lemma 4(c) the ratio is $\le\frac{2\max(|z|,c)^N}{\frac78\max(r_s,c)^N}\le\frac{16}7\Theta^N$;
  the factor $z$ (if $j\ne0$): $\le\Theta$; $G$: $\le\Theta^u\le\Theta^{N-1}$ (Lemma 2);
* $X$: $\frac{|z|^N+a_s^N}{a_s^N-r_s^N}\le\frac{2(1+\varepsilon_s)^N\Theta^Nr_s^N}{N\varepsilon_sr_s^N}\le\frac{2.0002\,\Theta^N}{N\varepsilon_s}$;
* $Z$: factor $z$: $|z|/r_s\le h$; $z^N-r_1^N$: $\le\frac{1.0001Nhr_1^N}{\frac78r_s^N}\le1.15Nh$;
  $z^N-a_j^N$: $\le\frac{N\varepsilon_ja_j^N}{\frac78a_j^N}\le1.15N\varepsilon_j$; $z^N-r_j^N$: $\le\frac{1.0001N\varepsilon_jr_j^N}{\frac78r_s^N}\le1.15N\varepsilon_j$.

There are at most $(L-1)+(s-1)\le2L-2$ full blocks in the rest (each block factor, and $X$, contributes at most
$\Theta^N$; the factor $z$ at most $\Theta$; $G$ at most $\Theta^{N-1}$), so the $\Theta$-part is at most
$(16/7)^{2L-2}\Theta^{(2L-2)N+1+(N-1)+N}=(16/7)^{2L-2}\Theta^{2LN}\le3^{2L-2}e^{2LN\varepsilon_L}3^{2LN(L-1)}\le3^{2L^2N}$.
The remaining factor $\Sigma$ (the $Z$-ratios, times $2.0002/(N\varepsilon_s)$ if $s\ge2$) is, with $\varepsilon_m=\vartheta^{L-2+m}$,
$h=\vartheta^{2L}$ and $N\ge2$:
* $s=1$: $j=0$: $h\le\vartheta$; $j\ge2$: $1.15N\varepsilon_j\le1.15N\vartheta$;
* $s\ge2$, $j=0$: $h\cdot2.0002/(N\varepsilon_s)\le1.0001\vartheta^{L+2-s}\le\vartheta$;
* $s\ge2$, $j=1$: $1.15Nh\cdot2.0002/(N\varepsilon_s)\le2.31\vartheta^{L+2-s}\le2.31\vartheta$;
* $2\le j<s$: $(1.15N\varepsilon_j)^2\cdot2.0002/(N\varepsilon_s)\le2.65N\vartheta^{L-2+2j-s}\le2.65N\vartheta^2$ (as $L-2+2j-s\ge L+2-s\ge2$);
* $j>s\ge2$: $1.15N\varepsilon_j\cdot2.0002/(N\varepsilon_s)\le2.31\vartheta^{j-s}\le2.31\vartheta$.

So $\Sigma\le2.7N\vartheta$ and the ratio is $\le3^{2L^2N}\cdot2.7N\vartheta\le2.7N\,3^{-2L^2N}<1$. $\square$

The point of the exponents $L-2+m$: the lower-level comparison needs $\varepsilon_j^2\ll\varepsilon_s$ ($j<s$; a used lower disc
carries two nodes, the current disc one), the upper-level comparison needs $\varepsilon_j\ll\varepsilon_s$ ($j>s$), and the
first-stage comparisons need all $\varepsilon_j$ small; $\mu_m=L-2+m$ is increasing with $\mu_L<2\mu_2$.

Stages (I)–(III) and the cases inside them cover all $k\in[1,n-1]$ and all $z\in K$, so ($\star$) holds and **(b) is proved.**

### 2.8 Part (c)
$x_k$ for $k=(L-1)N$ is $0$; $x_{k+1},\dots,x_{n-1}$ are $r_1v_0,\dots,r_Lv_{N-2}$; $x=r_Lv_{N-1}=v_{N-1}\in B_{L,N-1}$ (an
endpoint of its diameter) and $x\notin\{x_k,\dots,x_{n-1}\}$. With $w=V_N=(0,v_0,\dots,v_{N-1})$, $w_t=v_{t-1}$, the stack
$Y_{L,3}(V_N)$ has $y_0=0$, $y_{(k'-1)N+t}=r_{k'}v_{t-1}$, which is exactly $(x_k,\dots,x_{n-1},x)$. Also $k=(L-1)N\le n-2$.

### 2.9 The threshold is sharp for these sets
Let $L\ge3$, let $0<\eta<\varepsilon_L<\dots<\varepsilon_2$ be arbitrary, and take $k=(L-2)N$, $x_k=a_2v_0$,
$P_k=\prod_{m'=3}^{L}(z^N-a_{m'}^N)$, and $z^*=\eta e^{i\pi/N}\in D_0$ ($z^{*N}=-\eta^N$). Then
$$\frac{|P_k(x_k)|}{\max_K|P_k|}\le\prod_{m'=3}^L\frac{a_{m'}^N-a_2^N}{a_{m'}^N+\eta^N}<\prod_{m'=3}^L\Bigl(1-\bigl(\tfrac{a_2}{a_{m'}}\bigr)^N\Bigr)<\prod_{m'=3}^L(1-3^{-(m'-2)N})=T,$$
because $a_2/a_{m'}=3^{2-m'}(1+\varepsilon_2)/(1+\varepsilon_{m'})>3^{2-m'}$. So (b) fails for every $\tau\ge T$. For $L=2$ and
$\tau=1$, at $k=N$ ($x_k=0$): $|Q(0)|=a_2^N<a_2^N+\eta^N=|Q(z^*)|$. Hence the threshold $T$ in T1 is exactly the
threshold of the construction; my proof gives this threshold and no other.

---------------------------------------------------------------------------------------------------------------------

## 3. Claim T2

### 3.1 The lower bound $I_1(Y_{L,3}(V_N))\ge(2/3)^{L-1}2^{pL}$ (independent check of Corollary 8.6)
**Lemma 5.** For $q\ge1$ and every switching sequence $\mathbf n$ of $V_q=(0,v_0,\dots,v_{q-1})$: $R_{\mathbf n}(V_q)\ge2^{\sigma_1(q-1)}$.

*Proof.* The denominator is $1$. With $a_l=n_l-1$ ($0\le a_1<\dots<a_m=q-1$): the block $0\le j<n_1$ (reference
$v_{a_1}$) contributes $|v_{a_1}|\prod_{i<a_1}|v_{a_1}-v_i|=|\omega_{a_1}(v_{a_1})|=2^{\sigma_1(a_1)}$; the block
$n_l\le j<n_{l+1}$ ($l\ge1$, reference $v_{a_{l+1}}$, $y_j=v_{j-1}$, $a_l\le j-1<a_{l+1}$) contributes
$|\omega_{a_{l+1}}(v_{a_{l+1}})|/|\omega_{a_l}(v_{a_{l+1}})|\ge2^{\sigma_1(a_{l+1})-\sigma_1(a_l)}$ (Lemma 1). Telescope. $\square$

**Lemma 6.** $\sigma_1(M-1)\ge\sigma_1(M)-1$ for $M\ge1$; hence $\sigma_1(M)\ge p-(N-1-M)$ for $0\le M\le N-1$.
(*Proof:* if $M$ ends in $10^a$ in binary, $M-1$ ends in $01^a$.)

**Lemma 7.** $Y=Y_{L,3}(V_N)$ satisfies $I_\tau(Y)\ge I_1(Y)\ge(2/3)^{L-1}2^{pL}$ for $\tau\in(0,1]$, and
$(D,\Delta)=(1,3^{1-L}2^{-p})$ satisfies the hypotheses of Definition 7.1 for $Y$ (with $D/\Delta=2^p3^{L-1}$).

*Proof.* $I_\tau=\min_{\mathbf n}\tau^{-m(\mathbf n)}R_{\mathbf n}\ge\min_{\mathbf n}R_{\mathbf n}=I_1$. Fix $\mathbf n$; pairing numerator
$j$ with denominator $j+1$, $R_{\mathbf n}(Y)=\prod_{j=0}^{q-1}\xi_j$, $\xi_j=|X_j-y_j|/|y_{j+1}|$ ($y_0=0$). Then:
$\xi_0=|X_0|/r_1\ge1$; for $j=kN$ ($1\le k\le L-1$): $|X_j|\ge r_{k+1}$, $|y_j|=r_k$, so $\xi_j\ge1-\frac13=\frac23$; for
$j\in J_k=\{(k-1)N+1,\dots,kN-1\}$, $\xi_j=|v_{s'}-v_{t'}|$ if the reference point $X_j$ lies in block $k$ ("internal"), and
$\xi_j\ge(3r_k-r_k)/r_k=2$ otherwise ("external"). If block $k$ contains no switching point, all $N-1$ indices of $J_k$
are external and $\prod_{J_k}\xi_j\ge2^{N-1}\ge2^p$. Otherwise let $\nu_1<\dots<\nu_h$ be its switching points,
$\nu'_i=\nu_i-(k-1)N$, $M=\nu'_h-1$. The indices $(k-1)N+t$ with $1\le t\le M$ are internal and their product equals
$R_{\mathbf n'}(V_{M+1})$ for the switching sequence $\mathbf n'=(0,\nu'_1,\dots,\nu'_h)$ of $V_{M+1}=(0,v_0,\dots,v_M)$
(the factor of $t=0$ there is $|v_{\nu'_1-1}|=1$); the other $N-1-M$ are external. By Lemmas 5 and 6,
$\prod_{J_k}\xi_j\ge2^{\sigma_1(M)}2^{N-1-M}\ge2^p$. Multiplying: $R_{\mathbf n}(Y)\ge(2/3)^{L-1}2^{pL}$.
Scale pair: $|y_i-y_0|=r_k\le1$; two points of block $k$ are $\ge r_1\cdot2\sin(\pi/N)\ge4r_1/N$ apart; points of blocks
$k<k'$ are $\ge r_{k'}-r_k\ge2r_1$ apart; $|y_i-y_0|\ge r_1$. All are $\ge3^{1-L}2^{-p}=\Delta\le1=D$. $\square$

(This is the content of Lemma 8.4(b) and Corollary 8.6; I re-derived it, using Lemma 6 in place of the paper's
truncation inequality (8.2). The paper's proof is also correct as far as I checked it.)

### 3.2 Proof of T2
Let $\tau\in(0,1)$, $A\ge0$, $C>0$. Take $L=\lfloor A\rfloor+2$ (so $L\ge2$, $L-A>1$) and $p\ge1$ so large that
(i) $1/(3^N-1)<1-\tau$ and (ii) $(2/3)^{L-1}2^{p(L-A)}>C\,3^{A(L-1)}$. By (i),
$T_{L,N}\ge1-\sum_{j\ge1}3^{-jN}=1-1/(3^N-1)>\tau$, so T1 applies: $K$ is regular, $x_0,\dots,x_{n-1}$ is $\tau$-Leja in $K$,
$k=(L-1)N\le n-2$, $x=r_Lv_{N-1}\in K\setminus\{x_k,\dots,x_{n-1}\}$, and $y=Y_{L,3}(V_N)$. With $(D,\Delta)=(1,3^{1-L}2^{-p})$
(Lemma 7), $I_\tau(y)\ge(2/3)^{L-1}2^{pL}>C(2^p3^{L-1})^A=C(D/\Delta)^A$ by (ii). Since $A,C$ were arbitrary, no constants
$A_\tau,C_\tau$ independent of $K$ can work in Problem 10.1: **the $K$-uniform variant of Problem 10.1 has a negative answer
for every $\tau\in(0,1)$.** $\square$ (Problem 10.1 as written in revision 2 allows $A,C$ to depend on $\tau$ and $K$; see §4.)

---------------------------------------------------------------------------------------------------------------------

## 4. Claim T3 (scope)

**Question 1.1 (polynomial growth of Lebesgue constants): no bearing.**
1. T1/T2 give *lower* bounds for $I_\tau(y)$, which is only an *upper* bound for $|L_{k,n}(x)|$ (Lemma 2.2); no lower
   bound for $\Lambda_n$ follows.
2. Problem 10.1 quantifies over all scale pairs of the tail $y$ alone, whereas the proof of Proposition 7.2 only needs
   the scale pair $(\operatorname{diam}K,\Delta_\delta)$, $\Delta_\delta=\tau\delta e^{-nG(\delta)}$, and Lemma 2.3 gives
   $\Delta_\delta\le\min_{i<j}|x_i-x_j|$ over **all** nodes. In T1 both $a_Lv_0=x_0$ and $r_Lv_0$ are nodes, so
   $\Delta_\delta\le a_L-r_L=\varepsilon_L$ for every $\delta>0$, i.e.
   $\operatorname{diam}(K)e^{nG(\delta)}/(\tau\delta)\ge2/\varepsilon_L\ge2\cdot3^{8L^2N(L-1)}$ (here $\operatorname{diam}K\ge2a_L$).
   On the other hand, with the switching sequence $(0,q)$,
   $I_\tau(y)\le\tau^{-1}R_{(0,q)}(Y)=\tau^{-1}2^p\prod_{i<L}(1-r_i^N)\,3^{NL(L-1)/2}\le\tau^{-1}2^p3^{NL(L-1)/2}$.
   Hence, for every $\delta>0$,
   $$I_\tau(y)\le\tau^{-1}\,\frac{\operatorname{diam}(K)}{\Delta_\delta}\qquad\text{(T1 examples, my parameters)}:$$
   the T1/T2 examples satisfy the inequality used in Proposition 7.2 with $C=1/\tau$, $A=1$. So they do not refute
   the route "Lemma 2.2 + Lemma 2.3 + a $K$-uniform Key Lemma"; they only show that Problem 10.1, as formulated with
   the scale pair of $y$ alone, is too strong. (I checked this for my parameter choice only; whether every admissible
   choice of $\eta,\varepsilon_m$ has the same property I did not decide, and T3 does not need it.)
3. The second part of Question 1.1 concerns a fixed $K$ and $n\to\infty$; T1 produces one finite sequence per set,
   and the sets change with $(L,N,\tau)$.

**The $\tau=1$ case of Problem 10.1: no bearing.** T1 needs $\tau<T_{L,N}\le1$, and by §2.9 the sequence of (b) is not
$1$-Leja for any admissible parameters. Constants in Problem 10.1 may depend on $\tau$, so failure for every $\tau<1$
says nothing about $\tau=1$ (1-Leja sequences form a smaller class). The case $\tau=1$ stays open as far as T1/T2 go.

**Problem 10.1 with constants depending on $\tau$ and $K$: no bearing.** This is Problem 10.1 exactly as written in
revision 2 ("$A,C$, depending only on $\tau$ and $K$"); T2 answers only the stronger $K$-uniform variant. Each set of
T1 is built for one $(L,N,\tau)$ and carries one configuration; a $K$-dependent constant absorbs it. A negative answer
in that version would need, in one fixed $K$, configurations with $I_\tau(y)/(D/\Delta)^A$ unbounded; T1 gives none.

(Also: T1 does not bear on Problem 10.4, the disc; the sets of T1 are not $\overline{\mathbb D}$, consistent with
Remark 8.9(1).)

---------------------------------------------------------------------------------------------------------------------

## 5. Numerics (evidence only)

Code: `code_blind_T1/check_T1.py` (mpmath; one core, `nice -n 10`). For given $(N,L,\tau)$ it builds $K$ and the
sequence of (b) with the parameters of §2.1 (or with $\vartheta$ overridden), and for every $k$ computes
$\rho_k=|P_k(x_k)|/\max_K|P_k|$. By the maximum principle the maximum over each disc is attained on its boundary circle;
it samples 128 angles per circle, refines the three best discs by golden section and Newton's method on the argument,
and includes $x_k$ itself as a candidate. Working precision: $-\log_{10}\eta+60$ digits. Outputs:
`results_proof_params.txt` (parameters of §2.1) and `results_other_params.txt` ($\vartheta$ overridden).

**Parameters of §2.1** — cases $(N,L,\tau)$: $(2,2,0.9)$, $(2,2,0.999)$, $(2,3,0.8)$, $(2,3,0.888)$, $(2,4,0.87)$,
$(4,2,0.99)$, $(4,3,0.98)$, $(4,3,0.987)$, $(8,2,0.999)$, $(4,4,0.987)$, $(8,3,0.9998)$. In every case
$\min_k\rho_k\ge\tau$. For $L=2$, $\min_k\rho_k=1$ to working precision. For $L\ge3$ the minimum is at $k=(L-2)N$
($x_k=a_2v_0$), the maximum of $|P_k|$ is attained on $D_0$, $\rho_k$ agrees with
$\prod_{m'}(a_{m'}^N-a_2^N)/(a_{m'}^N+\eta^N)$ to working precision (difference $\le2\cdot10^{-268}$), and lies just below $T$:

| $(N,L)$ | $T_{L,N}$ | $\min_k\rho_k$ | $T-\min_k\rho_k$ |
|---|---|---|---|
| (2,3) | 0.888888888888889 | 0.888888888888889 | $1.9\cdot10^{-104}$ |
| (2,4) | 0.877914951989026 | 0.877914951989026 | $1.2\cdot10^{-245}$ |
| (4,3) | 0.987654320987654 | 0.987654320987654 | $3.8\cdot10^{-208}$ |
| (4,4) | 0.987503786873802 | 0.987503786873802 | $1.3\cdot10^{-490}$ |
| (8,3) | 0.999847584209724 | 0.999847584209724 | $7.1\cdot10^{-416}$ |

At $x_k=a_mv_0$ with $3\le m\le L-1$ the script gives $\rho_k=\prod_{d=1}^{L-m}(1-3^{-dN})$ to the printed digits
(e.g. $8/9$ for $N=2$, $L=4$, $m=3$), which is $>T$. The minima reported for each tail level, for the point $0$ and for
the outermost block satisfy $1-\rho\le1.1\cdot10^{-61}$, as the case analysis predicts (ratios $1+O(LN\vartheta)$ there).

**$\vartheta$ overridden (much larger $\varepsilon_m$; outside the proof).** With $\vartheta=10^{-2}$ or $10^{-1}$ the sequence
is not $\tau$-Leja: $\min_k\rho_k=5.0\cdot10^{-4}$ ($N=4,L=3,\vartheta=10^{-2}$), $5.0\cdot10^{-5}$ ($N=4,L=3,\vartheta=10^{-1}$),
$2.0\cdot10^{-3}$ ($N=2,L=4$), $1.9\cdot10^{-9}$ ($N=8,L=3$), always at a tail point $r_sv_u$ with the maximum on a disc
$B_{j,t}$ of a higher level $j>s$. This is the mechanism of Lemma C: the small factor $a_s^N-r_s^N\approx N\varepsilon_sr_s^N$
at $x_k$ must beat a growth factor that is exponential in $N$, so $\varepsilon_j/\varepsilon_s$ ($j>s$) must be small compared
with its reciprocal; a strong hierarchy of the $\varepsilon_m$ is needed and is not an artefact of the proof (the size
$3^{-4L^2N}$ is far from necessary, though: $\vartheta=10^{-3}$ already passes the tail for $N=2$, $L=3$).
Sharpness: $N=2,L=3,\tau=0.8889>T=8/9$, $\vartheta=10^{-3}$ fails exactly at $k=2$ ($x_k=a_2v_0$, maximum on $D_0$,
$\rho_2=0.888888888667<\tau$; all other $\rho_k\approx1$). With $N=4,L=3,\tau=0.9877>T$, $\vartheta=10^{-3}$:
$\rho_4=0.98765432094<\tau$ (the threshold failure), and $\vartheta=10^{-3}$ is also too large for the tail there.
In the runs with the parameters of §2.1, $\min_k\rho_k<T$ as well, so (b) fails there for $\tau\ge T$, as §2.9 says.

---------------------------------------------------------------------------------------------------------------------

## 6. Verdicts

* **T1: VALID.** Proof: §§1–2, with $\vartheta=\min\{3^{-4L^2N},(1-\tau/T)/(12LN)\}$, $\varepsilon_m=\vartheta^{L-2+m}$,
  $\eta=3^{1-L}\vartheta^{2L}$. The threshold $\prod_{j=1}^{L-2}(1-3^{-jN})$ is exactly what my proof gives; it enters only
  through the comparison of $x_k=a_mv_0$ ($m\le L-1$) with points of $D_0$ (case I.1), and it is sharp for this family
  of sets (§2.9). Revision 2 of the paper contains no proof of T1 to compare with (the files that may contain one are
  outside my allowed reading).
* **T2: VALID.** Proof: §3, from T1 and Corollary 8.6 (re-proved in §3.1). It is a negative answer to the $K$-uniform
  variant of Problem 10.1 for every $\tau\in(0,1)$.
* **T3:** T1/T2 do not bear on Question 1.1 (neither the $K$-uniform bound nor polynomial growth on uniformly
  perfect sets), on the $\tau=1$ case of Problem 10.1, or on Problem 10.1 with constants depending on $\tau$ and $K$
  (which is Problem 10.1 as written in revision 2). In the examples of T1 the inequality used by Proposition 7.2,
  with $D=\operatorname{diam}K$ and $\Delta=\Delta_\delta$, holds with $C=1/\tau$, $A=1$ (§4).

**Weakest point of my proof.** Lemma C (stage III, a test point on a disc of another level). It is the only place
where the hierarchy $\varepsilon_m=\vartheta^{L-2+m}$ is used ($\varepsilon_j^2\ll\varepsilon_s$ for $j<s$, $\varepsilon_j\ll\varepsilon_s$
for $j>s$), it has the most cases, and its constants were checked by hand. The margins are huge (the ratio is at most
$2.7N\,3^{-2L^2N}$), and the numerics confirm it for $N\le8$, $L\le4$ and show that it fails when the $\varepsilon_m$ are
not separated enough. The exact threshold step (I.1) is short but has no slack beyond $\sigma\ge12LN\vartheta$.
