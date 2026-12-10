# Blind reconstruction C — busemann-petty-5-8 (N112), third pass, level 1

Curated by Paata Ivanisvili.

- **Date:** 2026-12-10.
- **Level:** 1 (statements only, `blind_statements_C.md`, R1–R5).
- **Read:** `targets/ROLES.md`; `blind_statements_C.md`; `NOTE.md`; `AUDIT.md` up to and including "Coordinator's correction to the
  second-pass verdict" (lines 1–107; the "Third pass" section and the "Launched (2026-12-10 …)" section were not read); a keyword
  search of `constructor_A.md`, `constructor_B.md` (no material on sign changes or crossings found there); the paper
  `paper/busemann-petty-5/main.tex` (Paper 95 version 2): §1, §2 (faces), §3 (notation, Lemma `lem:section`, Lemma `lem:even`,
  Theorems B and C), §5 (higher dimensions). Published facts used are stated with their hypotheses where they are used.
- **Not read:** `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/`, the "Third pass" and "Launched (2026-12-10 …)"
  sections of `AUDIT.md`. Everything below was reconstructed from the statements only.
- **No git writes.** Files written: this report and `code_blind_C/`.

(Report under construction; sections are added as they are completed.)

## 0. Conventions

$u(\theta)=(\cos\theta,\sin\theta)$; $a^\perp=(-a_2,a_1)$ (rotation by $+\pi/2$), so $\langle a^\perp,b\rangle=\det(a,b)$ and
$u(\delta)^\perp=u(\delta+\pi/2)$. For a function $f$ on an interval $I$, $S^-_I(f)$ is as in the statement. Two elementary facts are
used throughout:

- **(E1)** $S^-_I(f)\ge p$ iff there are $x_0<x_1<\dots<x_p$ in $I$ with $f(x_i)\ne0$ alternating in sign; $S^-_{\rm cyc}(f)\ge 2p$ iff there
  are $\theta_1<\dots<\theta_{2p}<\theta_1+2\pi$ with $f(u(\theta_i))\neq0$ alternating in sign. (Keep one sample from each maximal block of
  equal signs. A cyclic sequence of signs has an even number of cyclic changes.) In particular $S^-$ depends only on ${\rm sgn}\,f$, is
  unchanged under $f\mapsto -f$, and is unchanged under composition with a monotone (increasing or decreasing) bijection of intervals.
- **(E2)** Inserting a sample point never decreases the number of (cyclic) sign changes of a finite sample: a zero changes nothing;
  between two equal signs the count changes by $0$ or $+2$; between two different signs the new sign agrees with exactly one of them.

Facts on convex bodies (all elementary; proofs included where used): for a convex body $L\subset\mathbb R^2$ with $0\in{\rm int}\,L$,
$h_L\ge r>0$ if $rB^2\subset L$; $\rho_L(v)=\max\{\lambda\ge0:\lambda v\in L\}$ and $\lambda v\in L$ for $0\le\lambda\le\rho_L(v)$; faces
$F(L,u)=\{x\in L:\langle x,u\rangle=h_L(u)\}\neq\emptyset$; $h_{{\rm conv}(M\cup N)}=\max(h_M,h_N)$ (a linear functional has the same
maximum on a set and on its convex hull). Polarity: $M^\circ=\{y:\langle x,y\rangle\le1\ \forall x\in M\}$ is a convex body with
$0\in{\rm int}\,M^\circ$ (it lies in $r^{-1}B$ if $rB\subset M$ and contains $R_0^{-1}B$ if $M\subset R_0B$), $M^{\circ\circ}=M$ (bipolar
theorem, i.e. separation of a point from a closed convex set containing $0$; Schneider, *Convex Bodies*, 2nd ed., §1.6),
$\rho_{M^\circ}=1/h_M$ on $S^1$ (since $\lambda u\in M^\circ\iff\lambda h_M(u)\le1$), and, applying this to $M^\circ$ and using
$M^{\circ\circ}=M$, $h_{M^\circ}=1/\rho_M$.

## 1. R1 (crossing lemma) — PROVED, no extra hypothesis

**Lemma 1.1 (monotonicity of normals).** Let $L\subset\mathbb R^2$ be a convex body with $0\in{\rm int}\,L$, let
$\theta_1<\theta_2<\dots<\theta_p<\theta_1+2\pi$ ($p\ge2$) and $x_i\in F(L,u(\theta_i))$. Then $x_i\ne0$, there are unique
$\phi_i\in(\theta_i-\frac\pi2,\theta_i+\frac\pi2)$ with $x_i=|x_i|u(\phi_i)$, and
$$\phi_1\le\phi_2\le\dots\le\phi_p\le\phi_1+2\pi .$$

*Proof.* $\langle x_i,u(\theta_i)\rangle=h_L(u(\theta_i))>0$, so $x_i\neq0$ and the angle between $x_i$ and $u(\theta_i)$ is $<\pi/2$; this
gives $\phi_i$.

*Claim.* Let $x\in F(L,u(\theta))$, $y\in F(L,u(\theta'))$, $x=|x|u(\phi)$, $y=|y|u(\phi')$ with $|\phi-\theta|<\frac\pi2$,
$|\phi'-\theta'|<\frac\pi2$ and $0<\phi'-\phi<\pi$. Then $\theta\le\theta'$.

Suppose $\theta'<\theta$. Then $0<\theta-\theta'<(\phi+\frac\pi2)-(\phi'-\frac\pi2)<\pi$. Since $u(\phi)\ne u(\phi')$, $d:=y-x\ne0$; write
$d=|d|u(\delta)$ and $f(\alpha)=\langle d,u(\alpha)\rangle=|d|\cos(\alpha-\delta)$. As $x$ maximizes $\langle\cdot,u(\theta)\rangle$ on $L\ni y$,
$f(\theta)\le0$; as $y$ maximizes $\langle\cdot,u(\theta')\rangle$ on $L\ni x$, $f(\theta')\ge0$. Choose the lift of $\delta$ with
$\theta'-\delta\in[-\frac\pi2,\frac\pi2]$; then $\theta-\delta\in(-\frac\pi2,\frac{3\pi}2)$, and $\cos(\theta-\delta)\le0$ forces
$\theta-\delta\in[\frac\pi2,\frac{3\pi}2)$. Hence $\alpha_0:=\delta+\frac\pi2\in[\theta',\theta]\subset(\phi'-\frac\pi2,\phi+\frac\pi2)\subset
(\phi-\frac\pi2,\phi+\frac\pi2)$, so $\langle x,u(\alpha_0)\rangle=|x|\cos(\phi-\alpha_0)>0$. But $u(\alpha_0)=u(\delta)^\perp$ and
$$\langle u(\alpha_0),-x\rangle=\det(u(\delta),-x)=|d|^{-1}\det(y-x,-x)=|d|^{-1}\det(x,y)=|d|^{-1}|x||y|\sin(\phi'-\phi)>0,$$
a contradiction. This proves the claim.

If $\phi_{i+1}<\phi_i$ for some $i<p$, then $\phi_i<\theta_i+\frac\pi2<\theta_{i+1}+\frac\pi2<\phi_{i+1}+\pi$, so $0<\phi_i-\phi_{i+1}<\pi$, and the
claim with $(x,\theta,\phi)=(x_{i+1},\theta_{i+1},\phi_{i+1})$, $(y,\theta',\phi')=(x_i,\theta_i,\phi_i)$ gives $\theta_{i+1}\le\theta_i$,
which is false. If $\phi_p>\phi_1+2\pi$, then $\phi_p<\theta_p+\frac\pi2<\theta_1+2\pi+\frac\pi2<\phi_1+2\pi+\pi$, and the claim with
$(x,\theta,\phi)=(x_1,\theta_1+2\pi,\phi_1+2\pi)$, $(y,\theta',\phi')=(x_p,\theta_p,\phi_p)$ gives $\theta_1+2\pi\le\theta_p$, which is false. $\square$

**Lemma 1.2.** Let $M,N\subset\mathbb R^2$ be convex bodies with $0\in{\rm int}\,M\cap{\rm int}\,N$. Then
$S^-_{\rm cyc}(h_M-h_N)\le S^-_{\rm cyc}(\rho_M-\rho_N)$.

*Proof.* Let $L={\rm conv}(M\cup N)$, so $h_L=\max(h_M,h_N)$ and $0\in{\rm int}\,L$. Suppose $S^-_{\rm cyc}(h_M-h_N)\ge2p\ge2$; by (E1) there are
$\theta_1<\dots<\theta_{2p}<\theta_1+2\pi$ with $\epsilon_i:={\rm sgn}(h_M-h_N)(u(\theta_i))\in\{\pm1\}$ alternating. If $\epsilon_i=1$, pick
$x_i\in F(M,u(\theta_i))$: then $\langle x_i,u(\theta_i)\rangle=h_M=h_L$ at $u(\theta_i)$, so $x_i\in F(L,u(\theta_i))$, and
$\langle x_i,u(\theta_i)\rangle>h_N(u(\theta_i))$, so $x_i\notin N$. If $\epsilon_i=-1$, pick $x_i\in F(N,u(\theta_i))\subset F(L,u(\theta_i))$, and
$x_i\notin M$. With $v_i=x_i/|x_i|$: if $x_i\in M\setminus N$, then $\rho_M(v_i)\ge|x_i|>\rho_N(v_i)$ (if $\rho_N(v_i)\ge|x_i|$ then
$x_i=|x_i|v_i\in N$); symmetrically if $x_i\in N\setminus M$. So ${\rm sgn}(\rho_M-\rho_N)(v_i)=\epsilon_i$. By Lemma 1.1,
$v_i=u(\phi_i)$ with $\phi_1\le\dots\le\phi_{2p}\le\phi_1+2\pi$. Consecutive entries, and the pair $(\phi_{2p},\phi_1+2\pi)$, carry
different signs, hence are different directions, so all inequalities are strict: $2p$ cyclically ordered directions with alternating
signs of $\rho_M-\rho_N$. By (E1), $S^-_{\rm cyc}(\rho_M-\rho_N)\ge2p$. $\square$

**Theorem R1.** $S^-_{\rm cyc}(h_M-h_N)=S^-_{\rm cyc}(\rho_M-\rho_N)\in\{0,2,4,\dots\}\cup\{\infty\}$.

*Proof.* Evenness is (E1). "$\le$" is Lemma 1.2. For "$\ge$" apply Lemma 1.2 to $M^\circ,N^\circ$ (convex bodies with $0$ in their interiors).
Pointwise ${\rm sgn}(h_{M^\circ}-h_{N^\circ})={\rm sgn}(1/\rho_M-1/\rho_N)=-{\rm sgn}(\rho_M-\rho_N)$ and
${\rm sgn}(\rho_{M^\circ}-\rho_{N^\circ})=-{\rm sgn}(h_M-h_N)$, so by (E1)
$S^-_{\rm cyc}(\rho_M-\rho_N)=S^-_{\rm cyc}(h_{M^\circ}-h_{N^\circ})\le S^-_{\rm cyc}(\rho_{M^\circ}-\rho_{N^\circ})=S^-_{\rm cyc}(h_M-h_N)$. The
argument is valid for infinite values (every finite lower bound transfers). $\square$

*Remarks.* No smoothness, strict convexity, symmetry or general position is needed: zeros of either difference (common support lines,
common boundary points, coinciding arcs or edges, tangencies) are discarded by the definition and never enter the proof, which only
uses points where the differences are nonzero. The only geometric input is Lemma 1.1 for the single body ${\rm conv}(M\cup N)$; the
bound $|\phi_i-\theta_i|<\pi/2$, which needs $0\in{\rm int}\,L$, is what makes the lifts comparable.

## 2. R2 (quadrant version) — PROVED, no extra hypothesis

**Lemma 2.1.** Let $f$ be continuous on $S^1$ and invariant under the reflections in both coordinate axes, i.e.
$f(u(\theta))=f(u(\pi-\theta))=f(u(-\theta))$, and let $Q=\{u(\theta):0<\theta<\frac\pi2\}$. Then $S^-_{\rm cyc}(f)=4\,S^-_Q(f)$ in $[0,\infty]$.

*Proof.* Write $f(\theta)$ for $f(u(\theta))$; then also $f(\pi+\theta)=f(2\pi-\theta)=f(\theta)$.
(i) $S^-_{[0,\pi/2]}(f)=S^-_{(0,\pi/2)}(f)$: an endpoint sample with $f\ne0$ can be moved inside, keeping its sign, by continuity; an endpoint
sample with $f=0$ is discarded anyway.
(ii) $S^-_{\rm cyc}\ge4S^-_{[0,\pi/2]}$: if $0\le x_0<\dots<x_m\le\frac\pi2$ carry alternating signs $\epsilon_0,\dots,\epsilon_m$, the cyclically
ordered samples $x_0..x_m$, $\pi-x_m..\pi-x_0$, $\pi+x_0..\pi+x_m$, $2\pi-x_m..2\pi-x_0$ (points that coincide at the axes carry equal values
and are merged) carry the signs $\epsilon_0..\epsilon_m,\epsilon_m..\epsilon_0,\epsilon_0..\epsilon_m,\epsilon_m..\epsilon_0$, with $4m$ cyclic changes and none at
the four junctions.
(iii) $S^-_{\rm cyc}\le4S^-_{[0,\pi/2]}$: given a finite sample $T$, enlarge it (E2) to $T'=G\cdot T\cup\{0,\frac\pi2,\pi,\frac{3\pi}2\}$,
$G$ the group generated by the two reflections. On each closed quarter the zero-free sign sequence of $T'$ is $s_1,\dots,s_r$ or its
reversal (the samples of $T'\cap[0,\frac\pi2]$ reflected), and consecutive quarters are glued in reversed order, so the last nonzero sign
before an axis equals the first nonzero sign after it (they are mirror images, or the same axis sample). The cyclic count of $T'$ is
$4\times$(changes of $s_1..s_r$) $\le4S^-_{[0,\pi/2]}(f)$. $\square$

**Theorem R2.** If $M$ is a planar convex body symmetric in both coordinate axes with $0\in{\rm int}\,M$, then
$S^-_Q(h_M-1)=S^-_Q(\rho_M-1)$ for each open quadrant $Q$.

*Proof.* $h_M-1$ and $\rho_M-1$ are continuous and invariant under both reflections (orthogonal maps preserving $M$). By R1 with $N=B^2$
($h_N=\rho_N\equiv1$) and Lemma 2.1, $4S^-_Q(h_M-1)=S^-_{\rm cyc}(h_M-1)=S^-_{\rm cyc}(\rho_M-1)=4S^-_Q(\rho_M-1)$. The four open quadrants are
mapped onto each other by the reflections, which preserve both functions. $\square$

## 3. R3 (main theorem, even $n$, $R=Z=1$) — PROVED, no extra hypothesis, no smoothness

### 3.1 Setting and the facts used
$n=2k+2$, $k\ge1$. $K\subset\mathbb R^n$ is an origin-symmetric convex body of revolution about the $x_n$-axis (invariant under all orthogonal
maps fixing $e_n$, as in Paper 95 §2), $M=K\cap{\rm span}(e_1,e_n)$ with coordinates $(x,y)$, and $\rho,h,g,H,R,Z$ as in Paper 95 §3:
$\rho(\psi)=\rho_K(e_1\sin\psi+e_n\cos\psi)$, $h(\alpha)=h_K(e_1\sin\alpha+e_n\cos\alpha)$, $g(z)=\rho(\arccos z)^{n-1}$, $H(s)=h(\arcsin s)$,
$R=\rho(\pi/2)$, $Z=\rho(0)$. Put $N_n=\int_0^1(1-x^2)^{k-1}dx=\frac{(2k-2)!!}{(2k-1)!!}$.

- **(F1)** $\rho_K=\rho_M$ and $h_K=h_M$ on the plane ${\rm span}(e_1,e_n)$. The first is the definition of a section. For the second, $M$ is the
  orthogonal projection $PK$: if $x=(x',x_n)\in K$, the points $(\pm|x'|e_1,x_n)$ lie in $K$ (orthogonal maps fixing $e_n$), and $Px=(x_1,x_n)$
  is a convex combination of them because $|x_1|\le|x'|$; so $PK\subset M\subset PK$ and $h_K(\theta)=h_{PK}(\theta)=h_M(\theta)$ for $\theta$ in the plane.
- **(F2)** $R=h(\pi/2)$ and $Z=h(0)$: if $(x,y)\in M$ then $(-x,y)\in M$, so $(0,y)\in M$; the maximum of $y$ on $M$ is attained on the
  $y$-axis. Likewise for $x$.
- **(F3)** (Paper 95, Lemma `lem:section`, re-derived and checked numerically in §6.3(a).) For $\theta=e_1\sin\alpha+e_n\cos\alpha$, $s=\sin\alpha\in[0,1]$:
  $A_K(\theta)=c_n\int_0^1g(sx)(1-x^2)^{k-1}dx$, $c_n=2|S^{n-3}|/(n-1)$. [Polar coordinates in $\theta^\perp$:
  $A_K(\theta)=\frac1{n-1}\int_{S^{n-1}\cap\theta^\perp}\rho_K^{n-1}$; parametrize $S^{n-1}\cap\theta^\perp$ by $w\cos t+\eta\sin t$,
  $w=e_1\cos\alpha-e_n\sin\alpha$, $\eta\in S^{n-3}\subset{\rm span}(e_2,..,e_{n-1})$, $t\in[0,\pi]$, $d\sigma=\sin^{n-3}t\,dt\,d\eta$; the
  $e_n$-coordinate is $-s\cos t$, and $\rho_K(\xi)^{n-1}=g(|\langle\xi,e_n\rangle|)$ by (F1) and the symmetries; substitute $x=\cos t$.]
- **(F4)** $g$ and $H$ are continuous and positive on $[0,1]$; $g(0)=R^{n-1}$, $g(1)=Z^{n-1}$, $H(0)=Z$, $H(1)=R$ (by (F2)).
- **(F5)** Every $\theta\in S^{n-1}$ is mapped by an orthogonal map fixing $e_n$ to some $e_1\sin\alpha+e_n\cos\alpha$, $\alpha\in[0,\pi]$, and the
  reflection $x_n\mapsto-x_n$ (the composition of $-{\rm id}$ with $-{\rm id}_{\mathbb R^{n-1}}\oplus1$) preserves $K$. So (BP5) implies
  $H(s)\,\mathcal A_n[g](s)=C$ on $[0,1]$, and $h\equiv1$ on $[0,\pi/2]$ implies $h_K\equiv1$, i.e. $K=B^n$.

### 3.2 The even-dimensional form of (BP5) with $R=Z=1$
At $s=0$, (F3)–(F4) give $C=H(0)\,c_nN_n\,g(0)=c_nN_nZR^{n-1}=\kappa_{n-1}ZR^{n-1}$ ($c_nN_n=\kappa_{n-1}={\rm vol}_{n-1}(B^{n-1})$, since
$|S^{n-2}|=2|S^{n-3}|\int_0^1(1-x^2)^{k-1}dx$). With $R=Z=1$, $C=c_nN_n$, and for $s\in(0,1]$ the equation reads
$\int_0^1g(sx)(1-x^2)^{k-1}dx=N_n/H(s)$. Subtracting the same identity for the ball and multiplying by $s^{2k-1}$ ($z=sx$):
$$\int_0^s\phi(z)\,(s^2-z^2)^{k-1}\,dz=N_n\,s^{2k-1}\,\eta(s)\quad(0\le s\le1),\qquad \phi:=g-1,\quad \eta:=\frac1H-1. \tag{3.1}$$
Put $t=s^2$, $y=z^2$, $\psi(y):=\phi(\sqrt y)/(2\sqrt y)$ ($y\in(0,1]$; continuous, $|\psi(y)|\le\|\phi\|_\infty/(2\sqrt y)$, so $\psi\in L^1(0,1)$).
Then (3.1) becomes
$$\Phi(t):=N_n\,t^{k-\frac12}\,\eta(\sqrt t)=\int_0^t\psi(y)(t-y)^{k-1}dy=(k-1)!\,(J^k\psi)(t),\qquad (Jf)(t)=\int_0^tf, \tag{3.2}$$
by Cauchy's formula for repeated integration (induction and Fubini, legitimate as $\psi\in L^1$). Moreover
$$\Phi(1)=N_n\,\eta(1)=N_n\Big(\frac1R-1\Big)=0. \tag{3.3}$$
Equivalently, differentiating (this is Lemma `lem:even`: with $\frac{d}{dt}=\frac1{2s}\frac d{ds}$, $D_k=2s\frac{d^k}{dt^k}$): $\Phi\in C^{k-1}[0,1]
\cap C^k(0,1]$, $\Phi^{(j)}(0)=0$ for $j<k$, and $\Phi^{(k)}=(k-1)!\,\psi$ on $(0,1]$, i.e. $(k-1)!\,\phi(s)=N_n D_k[s^{2k-1}\eta(s)]$ on $(0,1]$,
which is $(k-1)!\,g=C'D_k[s^{2k-1}/H]$ minus the same identity for the ball. The proof below only uses the integrated form (3.2) and (3.3), so no
regularity of $H$ is needed. (3.3) is the only place where $R=1$ enters besides the value of $C$; it is the source of the gain of one sign change.

### 3.3 Rolle's theorem in integrated form
**Lemma 3.1.** Let $f:(0,1)\to\mathbb R$ be Lebesgue integrable (defined at every point) and $F(t)=\int_0^tf$. Then
$S^-_{(0,1)}(f)\ge S^-_{(0,1)}(F)$. If moreover $F(1):=\int_0^1f=0$ and $F\not\equiv0$ on $(0,1)$, then $S^-_{(0,1)}(f)\ge S^-_{(0,1)}(F)+1$
(with $\infty+1=\infty$).

*Proof.* If $\int_a^bf>0$ then $f(y)>0$ for some $y\in(a,b)$ (otherwise $f\le0$ on $(a,b)$ and the integral is $\le0$); likewise for $<0$. Let
$0<t_1<\dots<t_p<1$ with $F(t_i)\ne0$ alternating in sign, and $t_0=0$. The increments $F(t_i)-F(t_{i-1})=\int_{t_{i-1}}^{t_i}f$, $i=1..p$, have the
sign of $F(t_i)$ ($F(t_0)=0$, and for $i\ge2$, $F(t_{i-1})$ has the opposite sign), so they alternate, and $f$ takes $p$ alternating signs at
points $y_i\in(t_{i-1},t_i)$: $S^-(f)\ge p-1$. If $F(1)=0$, the further increment $F(1)-F(t_p)=-F(t_p)$ continues the alternation and gives
$y_{p+1}\in(t_p,1)$: $S^-(f)\ge p$. Take $p=S^-(F)+1$ if $S^-(F)<\infty$ (possible by (E1); $p\ge1$ needs $F\not\equiv0$), or $p$ arbitrary if
$S^-(F)=\infty$. $\square$

### 3.4 Proof of R3
Let $F_0=\psi$ and $F_j=JF_{j-1}$ ($j=1..k$): $F_j$ is continuous on $[0,1]$ for $j\ge1$, and $F_k=\Phi/(k-1)!$ by (3.2). Suppose $\eta\not\equiv0$
on $(0,1)$. By (3.3), $F_k(1)=0$ and $F_k\not\equiv0$, so Lemma 3.1 (second part, $f=F_{k-1}$) and then (first part, $f=F_{j-1}$, $j<k$) give
$$S^-_{(0,1)}(\psi)\ \ge\ S^-_{(0,1)}(F_{k-1})\ \ge\ S^-_{(0,1)}(F_k)+1 \qquad(\text{for }k=1\text{ the two sides coincide with }\psi,F_1).$$
Signs: ${\rm sgn}\,\psi(y)={\rm sgn}\,\phi(\sqrt y)={\rm sgn}(\rho(\arccos\sqrt y)-1)$ (as $x\mapsto x^{n-1}$ is increasing), and
${\rm sgn}\,F_k(t)={\rm sgn}\,\eta(\sqrt t)=-{\rm sgn}(h(\arcsin\sqrt t)-1)$. The maps $y\mapsto\arccos\sqrt y$ and $t\mapsto\arcsin\sqrt t$ are monotone
bijections $(0,1)\to(0,\frac\pi2)$, and $\psi\mapsto u=(\sin\psi,\cos\psi)$ parametrizes the open first quadrant $Q$ of the $(x,y)$-plane, on
which $\rho(\psi)=\rho_M(u)$, $h(\alpha)=h_M(u)$ by (F1). By (E1),
$$S^-_Q(\rho_M-1)\ \ge\ S^-_Q(h_M-1)+1\qquad\text{whenever }K\neq B^n. \tag{3.4}$$
$M$ is a planar convex body symmetric in both axes with $0$ in its interior, so R2 gives $S^-_Q(h_M-1)=S^-_Q(\rho_M-1)$. If this number is
finite, (3.4) is impossible; hence $\eta\equiv0$, $H\equiv1$ on $[0,1]$ by continuity, and $K=B^n$ by (F5). $\square$

**What the proof gives (dichotomy).** For every (BP5) body of revolution in $\mathbb R^{2k+2}$ with $R=Z=1$: either $K=B^n$, or
$S^-_Q(\rho-1)=S^-_Q(h-1)=\infty$. Only R2 and the elementary facts (F1)–(F5) are used; no smoothness, no strict convexity, no endpoint
regularity, no moment identity. The inequality (3.4) alone (without R2) is sharp for the linear chain: in §6.3(c) the gap
$S^-(\phi)-S^-(\eta)=1$ occurs for every $k\le6$.

**Remark (where evenness of $n$ enters).** For even $n$ the kernel $(t-y)^{k-1}$ in (3.2) makes $\Phi$ a $k$-fold iterated integral, and
Lemma 3.1 is applied $k$ times. For odd $n$ the same substitution gives a Riemann–Liouville integral of half-integer order $\frac{n-2}2$, and
the proof does not apply as it stands. R3 is claimed and proved for even $n$ only.

## 4. R4 (consequences) — PROVED, no extra hypothesis beyond the stated ones

**Lemma 4.1 (normalization).** Let $T={\rm diag}(R^{-1},\dots,R^{-1},Z^{-1})$. If $K$ is an origin-symmetric convex body of revolution satisfying
(BP5) with constant $C$, then $K'=TK$ is one with $R'=Z'=1$, satisfying (BP5) with constant $C|\det T|=C/(R^{n-1}Z)$.

*Proof.* $T$ commutes with the orthogonal maps fixing $e_n$, so $K'$ is a body of revolution. For $S\in GL(n)$ and $\theta\in S^{n-1}$:
$h_{SK}(\theta)=h_K(S^t\theta)$ and ${\rm vol}_{n-1}(SK\cap\theta^\perp)=|\det S|\,|S^t\theta|^{-1}{\rm vol}_{n-1}(K\cap v^\perp)$ with
$v=S^t\theta/|S^t\theta|$ [$SK\cap\theta^\perp=S(K\cap v^\perp)$, and $S$ maps $v^\perp$ onto $\theta^\perp$ with $(n-1)$-dimensional Jacobian
$|\det S|\,|S^{-t}v|=|\det S|/|S^t\theta|$, computed from the volume of a thin slab]. Hence
$h_{SK}(\theta)A_{SK}(\theta)=|S^t\theta|h_K(v)\cdot|\det S||S^t\theta|^{-1}A_K(v)=|\det S|\,C$. Finally $h_{K'}(e_1)=h_K(e_1/R)=1$,
$h_{K'}(e_n)=1$, and $R'=h_{K'}(e_1)$, $Z'=h_{K'}(e_n)$ by (F2). $\square$

In the meridian plane $T$ acts as $T_2={\rm diag}(R^{-1},Z^{-1})$. Write $e(\psi)=(\sin\psi,\cos\psi)$ (the direction at angle $\psi$ from the
axis), $\hat\rho,\hat h$ for the functions $\rho,h$ of $K'$, and $T_2e(\psi)=\lambda(\psi)\,e(\tau(\psi))$ with
$\lambda(\psi)=(\sin^2\psi/R^2+\cos^2\psi/Z^2)^{1/2}>0$, $\tau(\psi)={\rm atan2}(\sin\psi/R,\cos\psi/Z)$. Then $\tau$ is a real-analytic increasing
diffeomorphism of $\mathbb R$ ($\tau'=(RZ\lambda^2)^{-1}>0$) with $\tau(0)=0$, $\tau(\frac\pi2)=\frac\pi2$. By (F1) and homogeneity,
$h_{M'}(w)=h_M(T_2w)$ and $\rho_{M'}(T_2v)=\rho_M(v)$, so
$$\hat h(\beta)=\lambda(\beta)\,h(\tau(\beta)),\qquad \hat\rho(\tau(\psi))=\lambda(\psi)\,\rho(\psi).$$
For $E=E_{R,Z}$, whose image is $B^n$, the same identities give $\lambda(\beta)h_E(\tau(\beta))=1$ and $\lambda(\psi)\rho_E(\psi)=1$.

**R4(a).** If $S^-_Q(\rho-\rho_E)<\infty$, then $K=E_{R,Z}$.
*Proof.* $\hat\rho(\tau(\psi))-1=\lambda(\psi)\big(\rho(\psi)-\rho_E(\psi)\big)$ with $\lambda>0$ and $\tau$ an increasing bijection of $(0,\frac\pi2)$, so
$S^-_Q(\hat\rho-1)=S^-_Q(\rho-\rho_E)<\infty$ by (E1). By Lemma 4.1 and R3, $K'=B^n$, so $K=T^{-1}B^n=E_{R,Z}$. $\square$
Likewise $\hat h(\beta)-1=\lambda(\beta)\big(h-h_E\big)(\tau(\beta))$, so $S^-_Q(\hat h-1)=S^-_Q(h-h_E)$, and by R2 for $M'$ the hypothesis is
equivalent to $S^-_Q(h-h_E)<\infty$.

**R4(b).** If $h$ (or $\rho$) is real-analytic on $[0,\pi/2]$, i.e. the restriction of a real-analytic function on an open interval
$V\supset[0,\pi/2]$, then $K=E_{R,Z}$.
*Proof.* $\hat h=\lambda\cdot(h\circ\tau)$ and $\hat\rho=(\lambda\rho)\circ\tau^{-1}$ are real-analytic on an open interval containing $[0,\frac\pi2]$
($\tau,\tau^{-1},\lambda$ are analytic and $\tau([0,\frac\pi2])=[0,\frac\pi2]$). If $\hat h-1$ (resp. $\hat\rho-1$) vanishes identically,
$K'=B^n$. Otherwise it has finitely many zeros in the compact interval $[0,\frac\pi2]$ (identity theorem on a connected open interval), hence
finitely many sign changes on $Q$ ($m$ sign changes give $m$ zeros in disjoint intervals, by the intermediate value theorem). By R2 (for
$\hat h$) and R3, $K'=B^n$ and $K=E_{R,Z}$. $\square$

*Remarks.* (1) Analyticity is needed at the endpoints $0,\frac\pi2$ (where it is a condition on the one-sided germ; any analytic extension
works, not necessarily the even one). If $h$ is only analytic on the open interval $(0,\frac\pi2)$, sign changes can accumulate only at the
endpoints, and the conclusion would follow from the endpoint part of R5, which is not reconstructed here (see §5). (2) For $n=4$ this
recovers Theorem C(d) of Paper 95 by a different route; for even $n\ge6$ it removes the $k-1$ moment conditions of Paper 95 Theorem E(c) in
the analytic case. Consistency with Theorem E(b) (the $k-1$ free formal parameters): the jet argument is formal and local, while R3 uses
the global count, so there is no contradiction; a formal solution with non-elliptic free data cannot be the germ of an analytic solution.
