# Constructor A — N089 (P067-Q14): nodal components of spherical harmonics

Target (NOTE.md §2): $c_N=\limsup_n n^{-2}\max_{g\in\mathcal H_n}N(g)$, $N$ = number of components of $Z(g)$. Known
$c_N\in[\tfrac14,0.6917-\delta]$. Mechanism assigned to A: lower-bound side via perturbative constructions around separable
harmonics, plus a sharp count inside the natural perturbative family.

Summary of results (tags as in ROLES.md):
- **Prop. 1 [proved]** $\max_{\mathcal H_n}N=\max\{D(g)-1:\ g\in\mathcal H_n\text{ nonsingular}\}$, and $N$ is lower
  semicontinuous on $\mathcal H_n\setminus\{0\}$.
- **Prop. 2 [proved]** (resolution count) If $g$ is nonsingular and close to a singular $Y$ whose nodal set is a graph,
  $D(g)=c(M_+)+1+\mathrm{cyc}(M_+)$, where $M_+$ is the "merge graph" of the positive faces of $Y$.
- **Thm 3 [proved]** (EJN is exactly optimal near separable harmonics) For $1\le m\le n$ there is a neighbourhood $U$ of
  $Y_{n,m}=P_n^m(\cos\theta)\cos m\varphi$ in $\mathcal H_n$ such that $N(g)\le m(n-m+1)$ for all $g\in U$. Hence
  $\max_{g\ \text{near a separable harmonic}}N(g)\le\lfloor (n+1)^2/4\rfloor$, with equality for even $n$ (EJN).
- **Thm 4 [conditional on Lemma T (2D tube bookkeeping, §5.4, written in outline only)]** Two-scale construction:
  $c_N\ge\tfrac14+c_0$, $c_0=c_0(1/28)=0.001082\ldots$ (along $n\equiv0\pmod{28}$). Proved in full: the 1D lemmas
  (Lemma A: forbidden-zone decay with explicit constant; Lemma P: Prüfer/Sonin–Pólya amplitude and zero count), Lemma D
  (resolution of a nondegenerate crossing, explicit constants), the sign bookkeeping, and the count.
- Numerics [numerical]: counter validated on EJN for $n=4,6$; grid counting fails for $n\ge8$ because EJN harmonics are
  nearly singular (§6). Theorem 4's gain is invisible below $n\approx10^3$.

---------------------------------------------------------------------------------------------------------------------------

## 1. Preliminaries

Notation. $(\theta,\varphi)$ spherical coordinates, $\theta\in[0,\pi]$ colatitude. $p_{n}^{m}(\theta):=P_n^m(\cos\theta)$
(Ferrers function; any fixed normalisation), $Y_{n,m}:=p_n^m(\theta)\cos m\varphi\in\mathcal H_n$.
$\lambda_n=n(n+1)$. For $g\in\mathcal H_n$: $Z(g)$, $N(g)$, $D(g)$ as in NOTE.md.

**Fact 1.1 (sign change).** Every zero of $g\in\mathcal H_n\setminus\{0\}$ is a sign change: no neighbourhood $V$ of a zero
$p$ has $g\ge0$ on $V$. *Proof.* If $g\ge0$ on a connected neighbourhood $V$ of $p$, then $\Delta g=-\lambda_ng\le0$ on $V$,
so $g$ is superharmonic and attains its minimum $0$ at the interior point $p$; by the strong minimum principle $g\equiv0$ on $V$,
hence on $\mathbb S^2$ (analyticity). $\square$

**Fact 1.2 (small nodal domains do not exist).** Let $r_n$ be the geodesic radius of the spherical cap $B$ with
$\lambda_1^{D}(B)=\lambda_n$. Every nodal domain $\Omega$ of $g\in\mathcal H_n$ satisfies $\lambda_1^D(\Omega)=\lambda_n$,
so by domain monotonicity $\Omega$ is not contained in any cap of radius $<r_n$. *Proof.* $g|_\Omega\in H^1_0(\Omega)$ is a
positive Dirichlet eigenfunction with eigenvalue $\lambda_n$, hence the first one. Monotonicity: $\Omega\subset B'$ implies
$\lambda_1(\Omega)\ge\lambda_1(B')>\lambda_1(B)=\lambda_n$ if $B'$ is a cap of radius $<r_n$. $\square$

**Fact 1.3 (domains versus components).** For $g\in\mathcal H_n\setminus\{0\}$, $D(g)=1+b_1(Z(g))$ (Alexander duality,
$\tilde H_0(\mathbb S^2\setminus Z)\cong\check H^1(Z)$; $Z$ is a finite graph since $g$ is real-analytic). Each component
of $Z$ is a connected graph all of whose vertices have even degree $\ge 4$ (a zero of order $k$ of $g$ is a vertex of degree
$2k$, by the local form $r^k\cos(k\phi+c)+O(r^{k+1})$), hence has $b_1\ge1$, with $b_1=1$ iff it is a smooth Jordan curve
along which $\nabla g\ne0$. So $D\ge N+1$, with equality iff $g$ is nonsingular. $\square$

## 2. Proposition 1 (lower semicontinuity; maximisers can be taken nonsingular) — [proved]

**Proposition 1.** For $g\in\mathcal H_n\setminus\{0\}$ there is $\eta>0$ with $N(g')\ge N(g)$ whenever
$\|g'-g\|_\infty<\eta$. Consequently $\max_{\mathcal H_n}N=\max\{D(g)-1: g\ \text{nonsingular}\}$.

*Proof.* Let $C_1,\dots,C_N$ be the components of $Z(g)$; put $d=\min_{i\ne j}\mathrm{dist}(C_i,C_j)>0$ and
$U_i=\{x:\mathrm{dist}(x,C_i)<d/3\}$ (disjoint, connected open sets). Let $\delta_0=\min\{|g(x)|:x\notin\cup_iU_i\}>0$.
By Fact 1.1, $g$ takes both signs in each $U_i$: pick $x_i^\pm\in U_i$ with $\pm g(x_i^\pm)>0$, and let
$\eta=\min(\delta_0,\min_i|g(x_i^\pm)|)$. If $\|g'-g\|_\infty<\eta$ then $Z(g')\subset\cup U_i$, and $g'(x_i^+)>0>g'(x_i^-)$;
a path in $U_i$ from $x_i^+$ to $x_i^-$ meets $Z(g')$, so $Z(g')\cap U_i\neq\emptyset$. Every component of $Z(g')$ is
connected, hence lies in a single $U_i$; so $Z(g')$ has at least one component in each of the $N$ sets $U_i$:
$N(g')\ge N$. Nonsingular harmonics are dense in $\mathcal H_n$ (generic, e.g. EJN [12] / Uhlenbeck), so a maximiser of $N$
can be perturbed to a nonsingular $g'$ with $N(g')\ge N(g)$, and for nonsingular $g'$, $N=D-1$ (Fact 1.3). $\square$

## 3. Proposition 2 (counting resolutions) — [proved]

**Setting.** Let $Y\in\mathcal H_n$ be singular, with $Z(Y)$ a finite embedded graph $\Gamma$ whose vertices are the singular
zeros; each vertex $v$ has even degree $2k_v\ge4$; the faces (nodal domains of $Y$) are topological discs and carry signs
$\pm$ alternating across edges ("checkerboard"). Let $F_\pm$ = set of positive/negative faces, $f_\pm=|F_\pm|$.

**Local picture for $g$ near $Y$ (Lemma 3.1).** There are $\rho>0$ and a neighbourhood $U$ of $Y$ in $\mathcal H_n$ such that
for every nonsingular $g\in U$:
(i) $Z(g)\subset\{\mathrm{dist}(\cdot,\Gamma)<\rho\}$;
(ii) for each edge $e$, $Z(g)\cap T_e$ is a single arc, a normal graph over the part $e'$ of $e$ outside the balls
$B(v,\rho)$, where $T_e$ is the $\rho$-tube around $e'$;
(iii) for each vertex $v$, $Z(g)\cap\bar B(v,\rho)$ consists of $k_v$ disjoint arcs joining the $2k_v$ points of
$Z(g)\cap\partial B(v,\rho)$ (one near each edge-end) in a non-crossing perfect matching, and no closed curves.
*Proof.* (i): $|Y|\ge\delta>0$ off the $\rho$-neighbourhood; take $\|g-Y\|_\infty<\delta$. (ii): $\nabla Y\ne0$ on the compact
set $\bigcup_ee'$; implicit function theorem, uniformly for $g$ $C^1$-close (all norms on $\mathcal H_n$ are equivalent).
(iii): for $g$ $C^1$-close, $Z(g)$ meets $\partial B(v,\rho)$ transversally in exactly $2k_v$ points (true for $Y$ if $\rho$ is
small). For nonsingular $g$, $Z(g)\cap\bar B(v,\rho)$ is a compact 1-manifold with these $2k_v$ boundary points; a closed
component would bound a disc inside $B(v,\rho)$ containing a nodal domain, impossible by Fact 1.2 if $\rho<r_n$. Disjoint arcs
in a disc pair the boundary points by a non-crossing matching. $\square$

Thus $g$ determines a **resolution**: at each vertex $v$ the matching splits $B(v,\rho)$ into $k_v+1$ regions, each containing
the ends of faces of one sign; faces of the same sign lying in one region are *merged at $v$*. Represent each merged block of
$j$ positive face-ends at $v$ by a path of $j-1$ edges; let $M_+$ be the multigraph on $F_+$ formed by all these edges (over all
vertices); similarly $M_-$ on $F_-$. At a 4-valent vertex (crossing) exactly one of the two diagonal pairs is merged.

**Proposition 2.** For nonsingular $g\in U$: $D_+(g)=c(M_+)$, $D_-(g)=1+\mathrm{cyc}(M_+)$, hence
$$D(g)=1+f_++\sum_{K}\big(|E_K|-2|V_K|+2\big),$$
the sum over the connected components $K$ of $M_+$ (isolated vertices included; they contribute $0$). Here
$\mathrm{cyc}=|E|-|V|+c$ is the cycle rank. Symmetrically with $+\leftrightarrow-$.

*Proof.* By Lemma 3.1, $\{g\ge0\}$ is the union of the closed positive faces shrunk by $O(\rho)$, joined by the regions near
vertices that contain merged positive ends; by the nerve lemma (pieces and their intersections are discs or arcs) it is
homotopy equivalent to $M_+$ (a block of $j$ ends joined through a disc region is a star, homotopic to the path we chose). So
$D_+=c(M_+)$ and $b_1(\{g\ge0\})=\mathrm{cyc}(M_+)$. Alexander duality for the compact set $\{g\ge0\}$:
$D_-=\#\pi_0(\{g<0\})=1+b_1(\{g\ge0\})$. Then $D=c+1+|E|-|V|+c=1+f_++(|E|-2f_++2c)$, and
$|E|-2f_++2c=\sum_K(|E_K|-2|V_K|+2)$. $\square$

## 4. Theorem 3: EJN is exactly optimal near separable harmonics — [proved]

**Theorem 3.** Let $1\le m\le n$, $Y=Y_{n,m}$. There is a neighbourhood $U$ of $Y$ in $\mathcal H_n$ such that
$N(g)\le m(n-m+1)$ for every $g\in U$. In particular every $g$ in a small neighbourhood of any separable harmonic
(any $m$, any rotation) has $N(g)\le\max_m m(n-m+1)=\lfloor(n+1)^2/4\rfloor$; for $n=2m$ this equals EJN's count $m(m+1)$,
so their construction is optimal in this family. (For $m=0$, $Z(Y_{n,0})$ is $n$ disjoint circles and $N=n$ nearby.)

*Proof.* Structure of $Z(Y)$: $p_n^m$ has exactly $R:=n-m$ simple zeros $0<\theta_1<\dots<\theta_R<\pi$ (classical), and
$\cos m\varphi$ has $2m$ simple zeros. $Z(Y)$ = $R$ parallels and $2m$ half-meridians; vertices: $2mR$ crossings (degree 4)
and the two poles (degree $2m$). Crossings are nondegenerate: at $(\theta_i,\varphi_j)$ the Hessian in the orthonormal frame
$(\partial_\theta,\sin^{-1}\theta\,\partial_\varphi)$ is $\begin{pmatrix}0&a\\a&0\end{pmatrix}$ with
$a=\mp m\,p_n^{m\prime}(\theta_i)/\sin\theta_i\ne0$ (the diagonal terms and the Christoffel corrections vanish because
$p_n^m(\theta_i)=\cos m\varphi_j=0$). Faces: rows $0,\dots,R$ (row 0, row $R$ = polar sectors) times $2m$ columns; signs
alternate along rows and columns, so $f_+=f_-=m(R+1)$. Faces are discs.

Take $U$ from Lemma 3.1 and first let $g\in U$ be nonsingular. In $M_+$: a non-polar positive face shares crossings with
exactly 4 positive faces (its diagonal neighbours in rows $i\pm1$), a polar positive face with 2 (in row 1, resp. $R-1$); two
positive faces of the same row share no crossing. Pole merges give, inside each component, a forest on the polar faces of that
component (one path per block). Let $K$ be a component of $M_+$, $t_0,t_R$ its numbers of faces in rows $0$, $R$, and
$i_{\min}\le i_{\max}$ its extreme rows. Degrees in $K$: $\le4$ for non-polar faces; $\le2+(\text{pole-forest degree})$ for polar
faces; faces in a non-polar extreme row have $K$-degree $\le2$ (no $K$-neighbours beyond that row). The pole forest at the north
pole has $\le t_0-1$ edges inside $K$ if $t_0\ge1$. Summing degrees:
- if $i_{\min}=i_{\max}$ and the row is non-polar: $K$ is a single face, $|E_K|=0=2|V_K|-2$;
- if $i_{\min}=i_{\max}=0$ (and $R\ge1$): $|E_K|\le t_0-1\le2|V_K|-2$; same for row $R$; if $R=0$ ($m=n$, all faces are lunes
  touching both poles) then $|E_K|\le2(t_0-1)\le 2|V_K|-2$;
- otherwise each of the two extreme rows contributes a deficit: a non-polar extreme row with $t\ge1$ faces gives
  $\sum\deg\le 4t-2t$, a polar extreme row gives $\sum\deg\le2t_0+2(t_0-1)=4t_0-2$; in all cases
  $\sum_{v\in K}\deg_K v\le4|V_K|-4$, i.e. $|E_K|\le2|V_K|-2$.
So every term of Proposition 2 is $\le0$ and $D(g)\le1+f_+=1+m(n-m+1)$; as $g$ is nonsingular, $N(g)=D(g)-1\le m(n-m+1)$.
If $g\in U$ is singular, Proposition 1 gives nonsingular $g'\in U$ arbitrarily close with $N(g')\ge N(g)$ (shrink $U$ to an open
set and use density of nonsingular harmonics), so the bound holds on all of $U$. Finally
$\max_{0\le m\le n}m(n-m+1)=\lfloor(n+1)^2/4\rfloor$ (at $m=\lfloor(n+1)/2\rfloor$), and for $n=2m$ EJN [2, Thm 2.1 case
iii)] give $m(m+1)=\lfloor(n+1)^2/4\rfloor$ ovals. $\square$

**Remarks.** (a) Equality $D=1+f_+$ forces every $K$ to satisfy $|E_K|=2|V_K|-2$; $M_+=\emptyset$ (all crossings and both poles
merge the negative faces) achieves it, which requires a perturbation of one sign at all $2mR$ crossings: available for $n=2m$
($\propto\sin^n\theta\cos n\varphi$), not for odd $n$ with $m=(n+1)/2$, which is why EJN lose $O(n)$ for odd $n$.
(b) The same computation shows: for *any* singular $Y$ whose faces all have at most 4 crossing corners (pole-type vertices
allowed), small perturbations give $N\le\min(f_+,f_-)$. To beat $f/2$ one needs faces of one colour with $\ge5$ corners (then
$|E_K|>2|V_K|-2$ is possible). Heuristic remark, not a claim: a kagome-type nodal graph (hexagons and triangles, 4-valent)
would allow $D\approx\frac23 f$; the 3-wave family $\sum a_i\cos(k_i\cdot x)$ cannot realise it at level $0$ (all three saddle
families at level $0$ forces $a=0$), and we know no harmonic realising it.
(c) Hence $c_N>\tfrac14$ cannot come from small perturbations of separable singular harmonics (Thm 3); it needs either
unbalanced nodal graphs or non-perturbative constructions. §5 gives a non-perturbative (two-scale) one.

## 5. Theorem 4: a two-scale construction beating 1/4 — [conditional on Lemma T]

**Idea.** EJN's harmonic $Y_{2m,m}+\varepsilon E$ has its ovals in the band $|\cos\theta|<\frac{\sqrt3}2$; in the polar caps
$Y_{2m,m}$ is exponentially small ($\approx e^{-nS(\theta)}$) and the caps carry only $O(n)$ ovals. A third harmonic
$t\,Y_{n,m'}$ with $m'\ll m$ and $t\approx2^{-n}$ is still too small to disturb the band (there EJN's resolving term $\varepsilon E$
is $\ge\varepsilon2^{-n}/4$ at every crossing), but dominates $Y_{2m,m}$ in the caps $\{S(\theta)>\log2\}$, where it draws its
own grid; that grid is resolved by $Y_{2m,m}$ itself, which has one sign at all crossings of $Y_{n,m'}$ when $m/m'$ is even.

**Constants.** $S(\theta):=\int_\theta^{\pi/6}\sqrt{\tfrac1{4\sin^2u}-1}\,du$ on $(0,\pi/6]$; $\theta_1\in(0,\pi/6)$ is defined by
$S(\theta_1)=\log2$; numerically $\theta_1=0.097063$ (`code_A/cap_constants.py`). For $0<\mu<\sin\theta_1$,
$$c_0(\mu):=\frac{2\mu}{\pi}\int_{\arcsin\mu}^{\theta_1}\sqrt{1-\frac{\mu^2}{\sin^2\theta}}\,d\theta .$$
Values [numerical evaluation of explicit integrals, quadrature error $<10^{-9}$]: $c_0(1/12)=0.000257$, $c_0(1/20)=0.001008$,
$c_0(1/24)=0.001079$, $c_0(1/28)=0.001082$, $c_0(1/36)=0.001015$; $\sup_\mu c_0(\mu)=0.001086$ at $\mu=0.0382$.

**Theorem 4.** Let $k\ge3$ be **odd**, $\mu'=1/(4k)$. Then $c_N\ge\frac14+c_0(\mu')$. With $k=7$:
$$c_N\ \ge\ \tfrac14+0.001082 .$$
More precisely, for $n\equiv0\pmod{4k}$ large there is $g\in\mathcal H_n$ with
$N(g)\ge \frac{n^2}{4}+c_0(\mu')n^2-o(n^2)$.
Status: [conditional on Lemma T] (§5.4). All other steps below are written in full.

### 5.1 Construction and signs

$n\in4k\mathbb N$, $m=n/2$, $m'=n/(4k)=m/(2k)$ (so $m$ is even). Ferrers functions are normalised by
$\int_0^\pi p(\theta)^2\sin\theta\,d\theta=1$ and $p>0$ near $\theta=0$. Put
$$Y=p_n^m(\theta)\cos m\varphi,\quad E=-\sin^n\theta\cos n\varphi=-\mathrm{Re}(x+iy)^n,\quad h=p_n^{m'}(\theta)\cos m'\varphi,\quad
g=Y+\varepsilon E+t\,h,$$
with $\varepsilon=n^{-6}$, $t=2^{-n}n^{-10}$ (generous, not optimised). Sup bounds: $|p_n^\mu|\le\sqrt{(2n+1)/2}$
(addition theorem), so $\|Y\|_\infty,\|h\|_\infty\le\sqrt{n+1}$, $\|E\|_\infty=1$; for $f\in\mathcal H_n$,
$\|\nabla f\|_\infty\le n\|f\|_\infty$ and $\|D^jf\|_\infty\le C_jn^j\|f\|_\infty$ (Kellogg's inequality for homogeneous
polynomials applied to the harmonic extension and its derivatives).

(S1) *Band crossings.* $p_n^m$ has $R=m$ zeros $\theta_1^Y<\dots<\theta_m^Y$, all with $Q_{n,m}>0$ (see 5.2), i.e.
$\sin\theta_i^Y>\alpha_{n,m}:=\sqrt{m^2-\frac14}/(n+\frac12)=\frac{\sqrt{n^2-1}}{2n+1}\ge\frac12(1-\frac1n)$. At a crossing
$p=(\theta_i^Y,\varphi_j)$, $\varphi_j=\frac{(2j+1)\pi}{2m}$: $\cos n\varphi_j=\cos((2j+1)\pi)=-1$, so
$E(p)=\sin^n\theta_i^Y\ge2^{-n}(1-\frac1n)^n\ge2^{-n}/4$ ($n\ge2$), and $\partial_\varphi E(p)=0$. Also
$|t\,h(p)|\le t\sqrt{n+1}\le\varepsilon E(p)/8$. So $P_{\rm band}:=\varepsilon E+th$ has $P_{\rm band}(p)\in[\frac78\varepsilon E(p),\frac98\varepsilon E(p)]$.

(S2) *Cap crossings.* At a crossing $q=(\theta_i',\varphi'_j)$ of $h$, $\varphi_j'=\frac{(2j+1)\pi}{2m'}$, with
$\theta'_i<\theta_c(m)$ (forbidden zone of $Y$, where $p_n^m>0$): $\cos m\varphi'_j=\cos(k(2j+1)\pi)=(-1)^k=-1$ ($k$ odd),
$\sin m\varphi_j'=0$, $\cos n\varphi'_j=1$. Hence $Y(q)=-p_n^m(\theta_i')<0$, $E(q)=-\sin^n\theta'_i<0$: the perturbation
$P_{\rm cap}:=Y+\varepsilon E$ is **negative at every cap crossing**, with $|P_{\rm cap}(q)|=p_n^m(\theta'_i)+\varepsilon\sin^n\theta_i'$.
By the symmetry $p_n^\mu(\pi-\theta)=(-1)^{n-\mu}p_n^\mu(\theta)$ and $m$ even, the same holds in the southern cap.

### 5.2 One-dimensional lemmas — [proved]

For $p=p_n^\mu$ let $u=\sqrt{\sin\theta}\,p$; then $u''+Q u=0$ with $Q(\theta)=Q_{n,\mu}(\theta)=(n+\frac12)^2-\frac{\mu^2-1/4}{\sin^2\theta}$.
$Q$ is increasing on $(0,\pi/2]$ and vanishes at $\theta_c$, $\sin\theta_c=\alpha_{n,\mu}$.

**Lemma A (forbidden zone).** (i) On $(0,\theta_c]$: $u>0$, $u'>0$, and $w:=u'/u>\sqrt{-Q}$. Hence
$u(\theta_a)\le u(\theta_b)\exp(-\int_{\theta_a}^{\theta_b}\sqrt{-Q})$ for $0<\theta_a<\theta_b\le\theta_c$.
(ii) If $\mu=m=n/2$, $n\ge4$: $w\le\sqrt{-Q}+1/\sin\theta$ on $(0,0.1]$, hence $|p'|\le\frac{n+4}{2\sin\theta}\,p$ there.
(iii) If $\mu=m=n/2$: for $0<\theta\le\theta_c$,
$p_n^m(\theta)\le\sqrt{\tfrac{2n+1}{4\sin\theta}}\;e^{\,0.55+\frac{1}{2n}\log\frac{1}{\theta}+Cn^{-1/2}}\;e^{-nS(\theta)}$ ($C$ absolute).

*Proof.* (i) Frobenius at $\theta=0$: $u=c\,\theta^{\mu+1/2}(1+O(\theta^2))$, $c>0$, so $w=(\mu+\frac12)/\theta+O(\theta)$. While $u>0$
on $(0,\theta_c)$, $u''=-Qu>0$, so $u'$ increases from positive values: $u,u'>0$. With $s=\sqrt{-Q}$ (decreasing),
$w'=s^2-w^2$ and $v:=w-s$ satisfies $v'=-v(w+s)+|s'|$. Near $0$, $\theta v\to\mu+\frac12-\sqrt{\mu^2-\frac14}>0$. At a first zero
$\theta_*$ of $v$ we would need $v'(\theta_*)\le0$, but $v'(\theta_*)=|s'(\theta_*)|>0$. So $v>0$; integrate $w>s$.
(ii) $v'=-v^2-2sv+|s'|\le-2sv+|s'|$. Let $V=1/\sin\theta$. With $A=\mu^2-\frac14$, $B=(n+\frac12)^2$, $|s'|=A\cos\theta/(s\sin^3\theta)$,
the inequality $V'>-2sV+|s'|$ is equivalent to $A(2-\cos\theta)/\sin\theta-2B\sin\theta>s\cos\theta$; as $s\le\sqrt A/\sin\theta$ it
suffices that $A(2-\cos\theta)-2B\sin^2\theta>\sqrt A$, true for $\theta\le0.1$, $n\ge4$ since
$A\ge\frac{n^2-1}4$, $2B\sin^2\theta\le0.02(n+\frac12)^2$, $\sqrt A\le n/2$. Near $0$, $\theta v\to(\mu+\frac12)(1-\sqrt{1-x})<1$ with
$x=(\mu+\frac12)^{-1}$, so $v<V$; by comparison $v<V$ on $(0,0.1]$. Then $p'/p=w-\frac12\cot\theta\in(s-\frac{\cot\theta}2,\,s+\frac1{\sin\theta})$
and $s\le\frac{n}{2\sin\theta}$.
(iii) By (i), $u(\theta)\le u(\theta_c)\exp(-\int_\theta^{\theta_c}s)$, and $u(\theta_c)\le\sqrt{(2n+1)/2}\,\sqrt{\sin\theta_c}\le\sqrt{(2n+1)/4}$.
Write $\sigma(t)=\sqrt{1/(4\sin^2t)-1}$. Then $n^2\sigma^2-s^2=\frac1{4\sin^2t}+n+\frac14$, so
$n\sigma-s\le\frac{1/(4\sin^2t)+n+1/4}{n\sigma}$, and
$\int_0^{\pi/6}\frac{dt}{\sigma(t)}=\log\sqrt3\,(=0.5493)$ (substitute $x=\cos t$); $\int_\theta^{\pi/6}\frac{dt}{4n\sin^2t\,\sigma}=\frac1n\int_\theta^{\pi/6}\frac{dt}{2\sin t\sqrt{1-4\sin^2t}}\le\frac1{2n}\log\frac1\theta+\frac Cn$;
$n\int_{\theta_c}^{\pi/6}\sigma\le n(\frac\pi6-\theta_c)\sigma(\theta_c)=O(n^{-1/2})$ since $\frac\pi6-\theta_c=O(1/n)$, $\sigma(\theta_c)=O(n^{-1/2})$. Hence
$\int_\theta^{\theta_c}s\ge nS(\theta)-0.5493(1+\frac1{4n})-\frac1{2n}\log\frac1\theta-Cn^{-1/2}$. $\square$

**Lemma P (oscillatory zone).** Let $F:=u^2+u'^2/Q$ on $(\theta_c,\pi/2]$.
(i) (Sonin–Pólya) $F'=-u'^2Q'/Q^2\le0$, so $F(\theta)\ge F(\pi/2)$; and if $\mu\le n/2$, $n\ge4$, then $F(\pi/2)\ge1/\pi$.
(ii) (Prüfer) On an interval $J=[a,b]\subset(\theta_c,\pi/2]$ with $\kappa_J:=\sup_J|Q'|/(4Q^{3/2})<1$ write
$u=F^{1/2}\sin\psi$, $u'=F^{1/2}Q^{1/2}\cos\psi$; then $\psi'=Q^{1/2}+\frac{Q'}{4Q}\sin2\psi\ge(1-\kappa_J)Q^{1/2}$. Consequently
(a) $\big|\#\{\text{zeros of }u\text{ in }J\}-\frac1\pi\int_J\sqrt Q\big|\le1+\frac1{4\pi}\log\frac{Q(b)}{Q(a)}$;
(b) $|u'|=F^{1/2}Q^{1/2}$ at zeros of $u$; (c) $|u(\theta)|\ge\frac2\pi F^{1/2}\min\{\frac\pi2,(1-\kappa_J)\min_J\!\sqrt Q\cdot d(\theta)\}$,
$d(\theta)$ = distance from $\theta$ to the zeros of $u$ and to $\partial J$.
(iii) (first zero) Let $\theta_1$ be the first zero of $u$ in $(\theta_c,\pi/2]$. Then $\theta_1-\theta_c\ge\frac{\pi}{2\sqrt{Q(\theta_1)}}$,
$\kappa_{[\theta_1,\pi/2]}\le\frac1{2\pi}$, and, for $\mu=n/2$ and $n\ge n_0$, $Q(\theta_1)\ge n^{4/3}$.

*Proof.* (i) Direct differentiation using $u''=-Qu$. Equatorial values (classical, DLMF 14.5.1–14.5.2): for $n+\mu$ even,
$p'(\frac\pi2)=0$ and $p(\frac\pi2)^2=\frac{2n+1}2\,w_{n-\mu}w_{n+\mu}$ with $w_{2a}=\binom{2a}a4^{-a}\ge(\pi(a+\frac12))^{-1/2}$, giving
$F(\frac\pi2)\ge\frac{2n+1}{\pi\sqrt{(n+1)^2-\mu^2}}\ge\frac1\pi$; for $n+\mu$ odd, $p(\frac\pi2)=0$ and the same Wallis bounds give
$p'(\frac\pi2)^2\ge\frac{2n+1}\pi\sqrt{n^2-\mu^2}$, so $F(\frac\pi2)\ge\frac{(2n+1)\sqrt{n^2-\mu^2}}{\pi(n+1)^2}\ge\frac{\sqrt3}{2\pi}\cdot\frac{(2n+1)n}{(n+1)^2}\ge0.39$ for $n\ge4$, $\mu\le n/2$.
(ii) Standard computation of the modified Prüfer equation; (a): zeros of $u$ are the points where $\psi\in\pi\mathbb Z$, crossed
increasingly; $|\psi(b)-\psi(a)-\int_J\sqrt Q|\le\int_J\frac{|Q'|}{4Q}$. (c): $|\sin x|\ge\frac2\pi\mathrm{dist}(x,\pi\mathbb Z)$ and
$\psi'\ge(1-\kappa_J)\min_J\sqrt Q$. (iii) Sturm: with $K=Q(\theta_1)$ and $v=\cos(\sqrt K(\theta-\theta_c))$, the Wronskian
$W=u'v-uv'$ has $W'=(K-Q)uv\ge0$ while $u,v>0$, $W(\theta_c)=u'(\theta_c)>0$, but $W(\theta_1)=u'(\theta_1)v(\theta_1)\le0$ if
$\theta_1<\theta_c+\frac\pi{2\sqrt K}$. Since $Q'$ is decreasing on $(0,\pi/2)$, $Q(\theta_1)\ge Q'(\theta_1)(\theta_1-\theta_c)\ge Q'(\theta_1)\frac\pi{2\sqrt{Q(\theta_1)}}$, i.e.
$\frac{Q'(\theta_1)}{4Q(\theta_1)^{3/2}}\le\frac1{2\pi}$; and $|Q'|/Q^{3/2}$ is decreasing on $[\theta_1,\pi/2]$. For $\mu=n/2$, $\theta_1<\pi/4$ for
$n\ge n_0$ (by (ii)(a) on $[\theta_c+n^{-1/2},\pi/4]$ there are $\gtrsim n$ zeros), so $Q'(\theta_1)\ge Q'(\pi/4)=n^2-1$ and
$Q(\theta_1)^{3/2}\ge\frac\pi2(n^2-1)$. $\square$

### 5.3 Lemma D: resolving a nondegenerate crossing — [proved]

**Lemma D.** Let $B=\{|z|<r\}\subset\mathbb R^2$, $F\in C^3(\bar B)$, $P\in C^2(\bar B)$ with $F(0)=0$, $\nabla F(0)=0$,
$D^2F(0)=\sigma\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\sigma>0$, and on $B$: $\|D^3F\|\le M$, $|\nabla P|\le\gamma$, $\|D^2P\|\le\rho$,
$|P(0)|=\pi_0>0$. Assume
$$Mr\le\sigma/20,\qquad\rho\le\sigma/20,\qquad\gamma\le\sigma r/20,\qquad 8\gamma^2/\sigma\le\pi_0\le\sigma r^2/20 .$$
Let $G=F+P$, $s=\mathrm{sign}\,P(0)$. Then: (a) $G$ has exactly one critical point $z_*$ in $B$; it is a nondegenerate saddle,
$|z_*|\le2\gamma/\sigma$, and $\mathrm{sign}\,G(z_*)=s$. (b) $Z(G)\cap\partial B$ consists of 4 transversal points, one within
angle $0.13$ of each half-axis. (c) $Z(G)\cap\bar B$ is the union of two disjoint arcs joining these points, paired so that
the two sectors where $sF>0$ lie in one component of $\{sG>0\}\cap\bar B$ ("the $s$-faces merge").

*Proof.* (a) $D\nabla G(z)=A+\mathcal E(z)$, $A=D^2F(0)$, $\|\mathcal E\|\le M|z|+\rho\le\sigma/10$. As $\|A^{-1}\|=1/\sigma$,
$z\mapsto z-A^{-1}\nabla G(z)$ is a $\frac1{10}$-contraction mapping $\bar B(0,2\gamma/\sigma)$ into itself
($|A^{-1}\nabla G(0)|\le\gamma/\sigma$), so there is a critical point $z_*$ with $|z_*|\le2\gamma/\sigma\le r/10$; it is unique in $B$
because $A^{-1}(\nabla G(z)-\nabla G(z'))=(z-z')+\int A^{-1}\mathcal E\,(z-z')\neq0$ for $z\ne z'$. $D^2G(z_*)$ has eigenvalues within
$\sigma/10$ of $\pm\sigma$: a nondegenerate saddle. $|G(z_*)-P(0)|\le\sup_{[0,z_*]}|\nabla G|\cdot|z_*|\le(\gamma+1.1\sigma\cdot\frac{2\gamma}\sigma)\frac{2\gamma}\sigma\le6.4\frac{\gamma^2}\sigma<\pi_0$.
(b) On $\partial B$, $z=r(\cos\phi,\sin\phi)$: $F=\frac{\sigma r^2}2\sin2\phi+O(Mr^3/6)$ and $|P|\le\pi_0+\gamma r\le\frac{\sigma r^2}{10}$, so
$|G-\frac{\sigma r^2}{2}\sin2\phi|<\frac{\sigma r^2}8$: $G$ has the sign of $\sin2\phi$ where $|\sin2\phi|\ge\frac14$. On the four arcs
$|\sin2\phi|<\frac14$ (half-width $<0.13$), $|\partial_\phi G|\ge\sigma r^2(0.96-\frac1{20}-\frac1{40})>0$: one transversal zero each.
(c) $0$ is a regular value of $G$ on $\bar B$ (the only critical value is $G(z_*)\neq0$) and $Z(G)\pitchfork\partial B$, so
$Z(G)\cap\bar B$ is a compact 1-manifold with 4 boundary points. A closed component would bound a disc in $B$ on which $G$ has
an interior extremum, i.e. a critical point that is not a saddle: impossible. So it is two disjoint arcs. On the diagonal
$\Lambda=\{\tau(1,s)/\sqrt2:|\tau|\le r\}$: $sF\ge\frac{\sigma\tau^2}2-\frac{M|\tau|^3}6\ge0.49\sigma\tau^2$ and $sP\ge\pi_0-\gamma|\tau|$, so
$sG\ge\pi_0-\frac{\gamma^2}{1.96\sigma}>0$. $\Lambda$ joins the two $s$-sectors inside $\{sG>0\}$, which fixes the pairing. $\square$

### 5.4 Assembly

**Band crossings** ($F=Y$, $P=P_{\rm band}$, orthonormal coordinates at $p$, error from the metric absorbed into $M$).
$\sigma_p=m|p_n^{m\prime}(\theta_i^Y)|/\sin\theta_i^Y\ge\frac n2\pi^{-1/2}Q(\theta_i^Y)^{1/2}\ge0.28\,n^{5/3}$ (Lemma P(i),(ii)(b),(iii);
$Q(\theta_i^Y)\ge Q(\theta_1^Y)$). $M\le C_3n^{3}\sqrt{n+1}$. Take $r_p=\sigma_p/(20M)\ge c\,n^{-11/6}$. On $B(p,r_p)$:
$|\nabla E|\le 2n\sin^{n-1}\theta(\cos\theta+|\sin n\varphi|)\le5nE(p)$ (as $nr_p\to0$), so $\gamma\le5n\varepsilon E(p)+tn\sqrt{n+1}\le6n\varepsilon E(p)$;
$\rho\le C n^2(\varepsilon+t\sqrt n)\le Cn^{-4}$; $\pi_0\in[\frac78,\frac98]\varepsilon E(p)$. Check: $\rho\le\sigma_p/20$ ✓;
$\gamma\le6n^{-5}\le\sigma_pr_p/20$ ($\gtrsim n^{-1/6}$) ✓; $\pi_0\le2n^{-6}\le\sigma_pr_p^2/20$ ($\gtrsim n^{-2}$) ✓;
$8\gamma^2/\sigma_p\le1030\,n^{1/3}\varepsilon^2E(p)^2\le\frac78\varepsilon E(p)$ ✓. So by Lemma D the **positive** faces of $Y$ merge at every band crossing.

**Cap crossings** ($F=th$, $P=P_{\rm cap}$). Fix $\eta>0$ and let $I_n=[\arcsin\mu'+\eta,\ \theta_1-n^{-1/2}]$. On $I_n$,
$Q_{n,m'}\ge n^2(1-\mu'^2/\sin^2\theta)\ge c_\eta n^2$, so $\kappa_{I_n}=O_\eta(1/n)$ and, at a zero $\theta'_i\in I_n$,
$\sigma_q=t\,m'|p_n^{m'\prime}(\theta'_i)|/\sin\theta'_i\ge c_\eta t n^2$; $M\le C_3tn^{3}\sqrt{n+1}$; take $r_q=c\,n^{-3/2}$ with $c=c(\eta)$
small so that $Mr_q\le\sigma_q/20$. By Lemma A(ii) and $|\partial_\theta\sin^n\theta|\le\frac n{\sin\theta}\sin^n\theta$, on $B(q,r_q)$ the
functions $p_n^m$ and $\sin^n$ vary by a factor $\le e^{O(n^{-1/2})}$, and $\gamma\le\frac{2n}{\sin\theta_i'}\pi_0$,
$\rho\le C_\eta n^2\pi_0$, where $\pi_0=|P_{\rm cap}(q)|=p_n^m(\theta_i')+\varepsilon\sin^n\theta_i'$. All four conditions of Lemma D
then reduce to $\pi_0\le c'_\eta\,t\,n^{-1}$. Now $\sin^n\theta\le2^{-n}e^{-nS(\theta)}$ on $(0,\pi/6]$ (the function
$\log\frac1{\sin\theta}-S(\theta)$ is decreasing, with value $\log2$ at $\pi/6$) and, by Lemma A(iii) and $S'\le-4$ near $\theta_1$,
$p_n^m(\theta)\le Cn^{1/2}e^{-nS(\theta)}\le Cn^{1/2}2^{-n}e^{-4\sqrt n}\le c'_\eta tn^{-1}$ on $I_n$ for $n\ge n_0(\eta)$. So by Lemma D the
**negative** cells of $h$ merge at every crossing of $h$ in $I_n\times\mathbb S^1$ (both caps).

**Lemma T (tubes) — [conditional; outline].** *Statement.* (a) Let $\mathcal F_{\rm band}$ be the union of the closed faces of $Y$ in rows
$1,\dots,m-1$ (between $\theta^Y_1$ and $\theta^Y_m$). Outside $\bigcup_pB(p,r_p)$, in a neighbourhood of $\mathcal F_{\rm band}$, $Z(g)$
consists of one arc in a tube of width $w=c\,n^{-11/6}$ around each edge of $Z(Y)$, and is empty off the tubes. (b) The same for
$h$ on the cells of $h$ with both parallels in $I_n$, with $r_q$ and $w=c_\eta n^{-3/2}$. *Outline of proof.* On a tube around a
parallel edge, $|\partial_\theta Y|=|p'||\cos m\varphi|$ with $|p'|\ge\frac12|p'(\theta_i)|\ge cn^{2/3}$ (Lemma P(ii)(b) and
$|p''|\le Cn^{2.5}$) and $|\cos m\varphi|\ge\frac2\pi m\cdot\mathrm{dist}(\varphi,\{\varphi_j\})\ge c\,n\,r_p$ outside the balls, so
$|\partial_\nu Y|\ge cn^{-1/6}$; on a tube around a meridian edge, $|\partial_\varphi Y|/\sin\theta\ge m|p(\theta)|$ with
$|p|\ge cn^{2/3}r_p$ by Lemma P(ii)(c); off the tubes $|Y|\ge c\,n^{-2}$ by Lemma P(ii)(c) for $p$ and the same bound for $\cos m\varphi$.
Since $\|P_{\rm band}\|_{C^1}\le Cn^{-5}$, the implicit-function/monotonicity argument along normal segments gives (a); (b) is
identical with $th$ dominating $P_{\rm cap}$, $\|P_{\rm cap}\|_{C^1}\le Cn\,e^{-nS(\theta)}\ll t\,n^{-C}$ on the $I_n$ cells. The ball
boundaries meet the tubes compatibly by Lemma D(b). What is not written: the explicit constants in these four lower bounds
and the matching of tube ends with $\partial B(p,r_p)$; nothing beyond Lemma P, Bernstein–Kellogg and calculus is needed.

**Count.** Given Lemma T, the boundary of each negative face of $Y$ in rows $1..m-1$ yields a closed $C^1$ curve in $Z(g)$
(4 edge arcs + 4 corner arcs; at each corner the positive faces merge), and $Z(g)$ has no other points near it; so it is a
component of $Z(g)$. There are $m(m-1)$ of them. In each cap, every positive cell of $h$ with both parallels in $I_n$ yields a
component in the same way: $m'$ per row, $\rho_n-1$ rows, where by Lemma P(ii)(a) and $\sqrt{Q_{n,m'}}\ge n\sqrt{1-\mu'^2/\sin^2\theta}$,
$$\rho_n=\#\{\text{zeros of }p_n^{m'}\text{ in }I_n\}\ \ge\ \frac n\pi\int_{\arcsin\mu'+\eta}^{\theta_1}\sqrt{1-\frac{\mu'^2}{\sin^2\theta}}\,d\theta-O_\eta(\sqrt n).$$
These curves are pairwise disjoint (band faces lie in $\sin\theta\ge\frac12(1-\frac1n)$, cap cells in $\theta<\theta_1<0.1$). Hence
$N(g)\ge m(m-1)+2m'(\rho_n-1)\ge\frac{n^2}4+n^2\frac{2\mu'}\pi\int_{\arcsin\mu'+\eta}^{\theta_1}\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta-O_\eta(n^{3/2})$.
Let $n\to\infty$ along $4k\mathbb N$, then $\eta\to0$: $c_N\ge\frac14+c_0(\mu')$. $\square$ (conditional on Lemma T)

**Remarks.** (1) The poles stay singular zeros of $g$ (order $m'$); this is harmless since only certified ovals are counted.
(2) Sacrificing EJN's near-caustic rows to enlarge the cap does not pay: with resolver size $s_*^n$ instead of $2^{-n}$, the
net gain is maximal at $s_*=\frac12$ [numerical evaluation of the explicit trade-off]. (3) The cap occupies a fraction $1-\cos\theta_1=0.0047$ of the
sphere; $c_0$ is about $72\%$ of the maximal local density $\frac{k_\theta k_\varphi}{2\pi^2}\le\frac{n^2}{4\pi^2}$ per unit area there.
(4) Iterating (a third, smaller cap inside the forbidden zone of $h$, $\sin\theta<\mu'$) adds a further, much smaller term; not pursued.

## 6. Numerics — [numerical]

`code_A/sh.py`: grid evaluation of $g\in\mathcal H_n$ (normalised Legendre recursion), sign-component labelling with periodic
seam and pole identification, and a consistency check ($D=E+1$ where $E$ = number of adjacent $(+,-)$ pairs, i.e. the
adjacency graph is a tree, which holds iff no component of $Z(g)$ is a singular graph or merges two cycles; two resolutions must agree).
`code_A/validate_ejn.py`: EJN harmonic for even $n$. Output: $n=4$: $N=6=m(m+1)$ ✓; $n=6$: $N=12$ ✓; $n=8,\dots,16$: rejected (the
two resolutions disagree). Cause: EJN's resolving term at near-caustic crossings is $\approx\varepsilon2^{-n}$, so the resolved
gaps are $10^{-4}$–$10^{-5}$ of the grid spacing. Consequence: grid counting cannot certify anything here, and Theorem 4's
gain ($\approx0.0011n^2$ minus $O(n)$ losses) needs $n\gtrsim10^3$ to dominate. `code_A/cap_constants.py`: constants of §5.

`code_A/check_thm4.py` (k = 7, $\eta=0.002$) checks the 1D ingredients of Theorem 4 at finite $n$: $\log_{10}p_n^m$ in the cap
(recursion in $l$ with log-scale renormalisation) against $\log_{10}t$, and the number of rows of $h$ (sign changes of
$p_n^{m'}$ on a grid of $4\cdot10^5$ points):

| $n$ | $\log_{10}p_n^m(\theta_1)$ | $\log_{10}t$ | rows in $I_n$ (LG prediction) | rows up to the edge $p_n^m=t/n$ (LG) | formula count$/n^2$ (proof edge / empirical edge) |
|---|---|---|---|---|---|
| 2016 | −607.0 | −639.9 | 17 (17.3) | 26 (25.6), edge 0.0892 | 0.25032 / 0.25064 |
| 8064 | −2427.6 | −2466.6 | 95 (94.7) | 115 (115.4), edge 0.0947 | 0.25077 / 0.25095 |

The row counts agree with Lemma P(ii)(a), and the cap edge tends to $\theta_1=0.0971$. The limit of the formula count is
$\frac14+c_0(\frac1{28})=0.251082$. This does not certify the nodal count of any specific $g$; it only checks that the
quantities fed into the count behave as the proof says.

## 7. Smallest missing pieces and status

1. **Lemma T in full** (only remaining gap for Theorem 4): explicit constants in the tube lower bounds and the tube/ball matching.
   Routine but long; suitable for the auditor to check line by line.
2. The gain $c_0\approx1.08\times10^{-3}$ is tiny; the upper bound $0.6917-\delta$ is untouched. Any substantial improvement of the
   lower bound needs nodal graphs with faces of $\ge5$ corners of one colour (Thm 3 and Remark 4(b)); we know no harmonic with such
   a nodal graph on a positive proportion of the sphere.
3. Upper bound for components: Thm 3's mechanism (each component $K$ of the merge graph has $|E_K|\le2|V_K|-2$) is local to
   separable $Y$; no global analogue is known. Euler-characteristic arguments give only $D=2+\mathrm{cyc}_++\mathrm{cyc}_-$ type identities.
