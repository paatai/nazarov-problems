# Constructor A — tails of $N_0$ (NSV Question 12.4)

Author role: constructor A (also note-writer). Status: write-up complete (2026-12-06); pending hostile audit and blind reconstruction.
Tags: [proved] = complete proof written here (pending hostile audit + blind reconstruction), [conditional on X],
[numerical] (evidence only), [failed], [heuristic].

## 0. Summary of results
Question (NSV, GAFA 2007, Q12.4): find the order of decay of $\mathbb P(N_0>N)$, where $N_0$ is the number of basins neighbouring the
basin of the origin for the gradient flow of $U=\log|f|-\frac12|z|^2$ (GEF $f$). Equivalently: the order of $\gamma(N)=-\log\mathbb P(N_0\ge N)$.
- **Theorem U** (Section 2) [proved, given NSV's long gradient curve theorem (NSV Thm 1.3)]. There are absolute constants $C,c>0$ with
  $\mathbb P(N_0\ge N)\le C\exp\big(-c\sqrt N(\log N)^{3/2}\big)$ for all $N\ge2$.
  Mechanism: the $N_0+1$ basins have area $\pi$ each and touch $B(a_0)$, so some basin near $0$ has diameter $\ge\frac12\sqrt N$.
- **Theorem L** (Sections 3–5) [proved; uses only [P]'s deterministic toolkit and the fact (F1) from [P]]. There is an absolute constant
  $C$ with $\mathbb P(N_0\ge N)\ge\exp\big(-\tfrac12N^2\log N-CN^2\big)$ for all $N\ge2$ ($C=4$ for $N\ge100$).
  Mechanism: a robust "flower" $f\approx\lambda z(z^N-2^{-N})$; for every perturbation of relative size $\varepsilon_N=2^{-N-1}/(100N)$ in
  $\sup_{|z|\le1}$, $N$ saddles join the central zero to the $N$ ring zeros (Proposition 3.7); cost = overcrowding of $N+1$ zeros.
- Hence $c\sqrt N(\log N)^{3/2}\le\gamma(N)\le\frac12N^2\log N+4N^2$. **The order of decay remains open** (Section 6). The leading
  term $\frac12N^2\log N$ is optimal among mechanisms keeping the relevant sinks in a bounded disc [conditional on Krishnapur's
  overcrowding theorem]. The smallest missing lemmas for improving the upper bound are a length version of NSV-LC and a saddle-overcrowding
  bound (Section 6, (M1)–(M2)).

## 1. Conventions
We use the definitions and the almost sure structure theory of `paper/gef-basins/main.tex` (cited as [P]):
$f$ is the GEF, $U=U_f=\log|f|-\frac12|z|^2$, $X=-\nabla U=z-\overline{f'/f}$, gradient curves are integral curves of $X$,
$B(a)$ is the basin of the zero $a$, $a_0$ is the sink of the basin containing $0$, $N(a)$ is the number of basins neighbouring
$B(a)$ ("two basins are neighbours if they have a common gradient curve on the boundary", NSV §12.3), $N_0=N(a_0)$.
$\mathcal P_0$ is the full-measure, translation- and phase-invariant set of [P, §6] (all zeros simple, critical points
nondegenerate and isolated, every gradient curve bounded, no saddle–saddle connection, every basin open, simply connected,
bounded by finitely many gradient curves, of area $\pi$, the basins disjoint and covering $\mathbb C$ up to a null set, $0$ in a basin).
$N_0$ is a random variable [P, Lemma 6.7 ("Nmeas")].

Facts from [P] used below (all for $f\in\mathcal P_0$):
- (F1) [P, Lemma "NS", eq. (6.1)] For every zero $a$:
  $N(a)=\#\{b\in\mathcal Z_f\setminus\{a\}:\ n(s,a)\,n(s,b)\ge1\text{ for some saddle }s\}$, where $n(s,a)\in\{0,1,2\}$ is the number of
  descending separatrices of $s$ that terminate at $a$. In particular: **if $s_1,\dots,s_N$ are saddles such that $s_k$ has one
  descending separatrix terminating at $a$ and the other at $b_k$, with $b_1,\dots,b_N$ distinct and different from $a$, then $N(a)\ge N$.**
- (F2) [P, Lemmas "flow", "sink", "zerodisk", "trap", "box"] deterministic tools, restated where used.
- (F3) [P, Lemma "support"] and translation covariance $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$, $U_{T_wf}=U_f(\cdot+w)$, $T_w$ preserves the law.

NSV results used (verified in `data/src/P037/intro_a.tex`):
- (NSV-LC) [NSV, Theorem "long gradient curve", label `th.longcurve`] There are absolute $C_0,c_0>0$ such that for $R\ge1$ the
  probability of the event that there exists a gradient curve joining $\partial Q(0,R)$ with $\partial Q(0,2R)$ is at most
  $C_0e^{-c_0R(\log R)^{3/2}}$; $Q(w,s)$ is the closed square of centre $w$ and side $2s$. (If the event is not measurable, read
  outer probability $\mathbb P^*$, as in [P, Prop. 4.1].) By translation invariance the same bound holds for $Q(w,R),Q(w,2R)$, any $w$.
- (NSV-P) [NSV, Theorem "partition"] almost surely all basins have area $\pi$ (included in $\mathcal P_0$).

## 2. Theorem U (upper bound) [proved, given NSV-LC]

**Lemma U1 (deterministic).** Let $f\in\mathcal P_0$ and $\rho>0$. Suppose every basin $B$ with $\overline B\cap\bar D(0,\rho)\ne\emptyset$
has $\operatorname{diam}B\le\rho$. Then $N_0\le4\rho^2-1$.

*Proof.* $0\in B(a_0)$ and $\overline{B(a_0)}\ni0$, so by hypothesis $\operatorname{diam}B(a_0)\le\rho$ and $\overline{B(a_0)}\subset\bar D(0,\rho)$.
If $B(b)$ is a neighbour of $B(a_0)$, they have a common gradient curve $\gamma\subset\partial B(a_0)\cap\partial B(b)$, so
$\overline{B(b)}$ meets $\overline{B(a_0)}\subset\bar D(0,\rho)$; by hypothesis $\operatorname{diam}B(b)\le\rho$, hence
$B(b)\subset\bar D(0,2\rho)$. The $N_0+1$ sets $B(a_0)$ and its neighbours are pairwise disjoint (distinct basins are disjoint),
each has area $\pi$, and all lie in $\bar D(0,2\rho)$. Hence $(N_0+1)\pi\le4\pi\rho^2$. $\square$

**Lemma U2 (probabilistic).** There are absolute $C_1,c_1>0$ such that for $\rho\ge256$
$$\mathbb P^*\big(\exists\text{ basin }B:\ \overline B\cap\bar D(0,\rho)\ne\emptyset,\ \operatorname{diam}B>\rho\big)\le C_1e^{-c_1\rho(\log\rho)^{3/2}}.$$

*Proof.* Work on $\mathcal P_0$ (its complement is null). Let $B=B(b)$ be such a basin and $d=\operatorname{diam}B$; $d<\infty$ since
basins are bounded. Choose $j\ge0$ with $2^j\rho<d\le2^{j+1}\rho$. Since $d\le2\sup_{z\in B}|z-b|$, there is $z\in B$ with
$|z-b|>2^{j-1}\rho$; $z\ne b$, and the gradient curve $\Gamma$ through $z$ terminates at $b$. Put $R_j=2^j\rho/16\ (\ge16)$.
Since $\overline B$ meets $\bar D(0,\rho)$ and has diameter $d$, $|b|\le\rho+2^{j+1}\rho\le2^{j+2}\rho=64R_j$. Choose
$w\in R_j\mathbb Z^2$ with $|b-w|_\infty\le R_j/2$; then $b$ is an interior point of $Q(w,R_j)$, and
$$|z-w|_\infty\ge\frac{|z-b|}{\sqrt2}-\frac{R_j}2>\Big(\frac{8}{\sqrt2}-\frac12\Big)R_j>2R_j ,$$
so $z\notin Q(w,2R_j)$. As $\Gamma$ passes through $z$ and converges to $b$, it enters the interior of $Q(w,R_j)$; hence an arc of
$\Gamma$ joins $\partial Q(w,2R_j)$ with $\partial Q(w,R_j)$. The point $w$ ranges over the grid points with $|w|_\infty\le64.5R_j$,
at most $129^2$ of them. By (NSV-LC) and translation invariance, the outer probability of the event is at most
$$\sum_{j\ge0}129^2C_0e^{-c_0R_j(\log R_j)^{3/2}}\le129^2C_0\sum_{j\ge0}e^{-c_02^jA},\qquad A=R_0(\log R_0)^{3/2},\ R_0=\rho/16,$$
using $R_j(\log R_j)^{3/2}\ge2^jR_0(\log R_0)^{3/2}$. For $\rho\ge256$ we have $R_0\ge16$, $A\ge16$, and
$\sum_je^{-c_02^jA}\le e^{-c_0A}\sum_{j\ge0}e^{-c_0jA}\le e^{-c_0A}/(1-e^{-16c_0})$; also $\log R_0=\log\rho-\log16\ge\frac12\log\rho$, so
$A\ge\frac{\rho}{16}(\tfrac12\log\rho)^{3/2}$. $\square$

**Theorem U.** For all $N\ge2$, $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$ with absolute $C,c>0$.

*Proof.* For $N\ge4\cdot256^2$ put $\rho=\sqrt N/2\ge256$. Then $N\ge4\rho^2>4\rho^2-1$, so by Lemma U1, on $\mathcal P_0$ the event
$\{N_0\ge N\}$ is contained in the event of Lemma U2. Hence $\mathbb P(N_0\ge N)\le C_1e^{-c_1(\sqrt N/2)(\log(\sqrt N/2))^{3/2}}$, and
$\log(\sqrt N/2)\ge\frac14\log N$ for $N\ge16$. For $2\le N<4\cdot256^2$ enlarge $C$. $\square$

*Remarks.* (i) No saddle counting is needed; the proof uses only that the $N_0$ neighbours are disjoint sets of area $\pi$
touching $B(a_0)$. The bound $\mathbb P(N_0\ge N)\le\mathbb P(\text{some basin near }0\text{ has diameter}\gtrsim\sqrt N)$ is the
best this argument can give: a basin of diameter $\rho$ and area $\pi$ can, as far as area alone is concerned, be within distance
$1$ of $\asymp\rho^2$ unit cells (a space-filling tentacle). (ii) The open-problem paragraph of [P, §10.3] proposed the same rate
via a (missing) large-deviation bound for saddle counts; Lemma U1 removes the need for it.

## 3. The robust flower: deterministic part of Theorem L [proved]

### 3.1 Target configuration and coordinates
Fix an integer $N\ge100$ and put
$$r=\tfrac12,\qquad c=1-r^2=\tfrac34,\qquad\omega=e^{2\pi i/N},\qquad g(z)=z\,(z^N-r^N),\qquad\varepsilon=\frac{r^{N+1}}{100N},$$
$$\mathcal F=\mathcal F_N=\Big\{f\text{ entire}:\ \sup_{|z|\le1}|f(z)-g(z)|\le\varepsilon\Big\}.$$
For $f\in\mathcal F$ write $h=f-g$. By Cauchy's estimate on $D(z,1-|z|)$, for $|z|\le0.51$: $|h(z)|\le\varepsilon$ and $|h'(z)|\le\varepsilon/0.49\le2.05\varepsilon$.
All sets used below lie in $\bar D(0,re^{1/N})\subset\bar D(0,0.51)$.

The zeros of $g$ are $0$ and $r\omega^k$ ($k=0,\dots,N-1$): an overcrowded "flower" with $N+1$ zeros in $\bar D(0,\frac12)$. The mechanism:
on each ray $\arg z=2\pi k/N$ through a ring zero, $U_g$ has a saddle at modulus $\approx r(c/N)^{1/N}$, between the centre and the ring
zero; it is a maximum of $U_g$ along the ray and a minimum across it, and its two descending separatrices run along the ray, one into the
central zero and one into the ring zero. We show that this survives every perturbation of size $\varepsilon$ in $\sup_{|z|\le1}$.

*Normalisation of the sector.* We work in the sector of the ring zero $r=r\omega^0$ and use the conformal coordinate
$$\phi(v)=re^{v/N},\qquad v=x+iy .$$
$\phi$ is a holomorphic covering $\mathbb C\to\mathbb C\setminus\{0\}$, injective on the strip $S=\{|y|<\pi\}$; $|\phi(v)|=re^{x/N}$,
$\arg\phi(v)=y/N$, $(\phi(v)/r)^N=e^v$, $\phi'=\phi/N$, and $\omega^k\phi(v)=\phi(v+2\pi ik)$. For entire $f$ and $v$ with $f(\phi(v))\ne0$ put
$$W_f(v)=N\,U_f(\phi(v)).$$
(With this normalisation the ring zero $r$ sits at $v=0$, the central zero at $x=-\infty$, and the saddle at $x\approx x_c:=\log(c/N)$, $y\approx0$;
the saddles lie *on* the rays of the ring zeros, between the ring zero and the centre. Separatrix tracing for perturbed flowers:
[numerical] `code_A/sim_flower.py`, §7.)

**Lemma 3.1 (coordinates).** Complex notation $\nabla W=W_x+iW_y$; $z=\phi(v)$.
(a) $\nabla W_f(v)=\overline{z f'(z)/f(z)}-|z|^2$.
(b) If $Z$ is a gradient curve of $U_f$ with values in $\phi(V)$, $V\subset S$ open, then $\frac{d}{dt}\phi^{-1}(Z)=-\frac{N}{|Z|^2}\nabla W_f(\phi^{-1}(Z))$
($\phi^{-1}$ the inverse of $\phi|_S$). Hence gradient curves of $U_f$ in $\phi(V)$ and integral curves of $-\nabla W_f$ in
$V\setminus\phi^{-1}(\mathcal Z_f)$ are the same oriented curves up to an increasing change of parameter; critical points correspond, with the same
Hessian signature, and separatrices correspond.
(c) $zg'(z)/g(z)=1-P(v)$ with $P(v)=\dfrac{Ne^v}{1-e^v}$. Hence
$\partial_xW_g=1-\operatorname{Re}P-r^2e^{2x/N}$, $\partial_yW_g=\operatorname{Im}P$, $\partial_{xx}W_g=-\operatorname{Re}P_2-\frac{2r^2}{N}e^{2x/N}$,
$\partial_{yy}W_g=\operatorname{Re}P_2$, where $P_2=\dfrac{Ne^v}{(1-e^v)^2}$; and
$\operatorname{Re}P=\dfrac{N(e^x\cos y-e^{2x})}{|1-e^v|^2}$, $\operatorname{Im}P=\dfrac{Ne^x\sin y}{|1-e^v|^2}$.
(d) Define (as a function of $z$, wherever $f(z)\ne0$) $E=\dfrac{zh'-h\cdot zg'/g}{f}=\dfrac{zh'-h(1-P)}{f}$. Then $zf'/f=1-P+E$, and where
$|h|<|g|$:
$$|E|\le\frac{|z||h'|+|h|(1+|P|)}{|g|-|h|}.$$
If $V\subset S$ is open and $|h|<|g|$ on $\phi(V)$, then on $V$: $W_f=W_g+\operatorname{Re}\Psi$ with $\Psi=N\log(1+h/g)\circ\phi$ holomorphic
(principal branch) and $\Psi'=E\circ\phi$. Writing $E$ also for $E\circ\phi$ and $E'=\frac{d}{dv}(E\circ\phi)$:
$\nabla W_f=\nabla W_g+\overline{E}$, $\partial_{xx}W_f=\partial_{xx}W_g+\operatorname{Re}E'$, $\partial_{yy}W_f=\partial_{yy}W_g-\operatorname{Re}E'$, and
$|E'(v)|\le\delta^{-1}\max_{|u-v|=\delta}|E(u)|$ if $\bar D(v,\delta)\subset V$.

*Proof.* (a) For real $u$, $\nabla u=2\partial_{\bar z}u$ and $\partial_{\bar v}(u\circ\phi)=\overline{\phi'}\,(\partial_{\bar z}u)\circ\phi$. So
$\nabla W_f=N\overline{\phi'}\,(\nabla U_f)\circ\phi=\bar z\,(\overline{f'/f}-z)$. (b) $\frac{d}{dt}\phi^{-1}(Z)=\frac{N}{Z}\dot Z=-\frac{N}{Z}\nabla U_f(Z)
=-\frac{N}{|Z|^2}\bar Z\nabla U_f(Z)$; use (a). At a critical point $\operatorname{Hess}(U_f\circ\phi)=D\phi^{T}(\operatorname{Hess}U_f)D\phi$ and $D\phi$ is a
nonzero multiple of a rotation. (c) $zg'/g=1+\frac{Nz^N}{z^N-r^N}=1+\frac{Ne^v}{e^v-1}$. Up to a constant,
$W_g=x+N\log|1-e^v|-\frac N2r^2e^{2x/N}$; the middle term is $\operatorname{Re}$ of $N\log(1-e^v)$, whose second derivative is $-P_2$, and
$\partial_{xx}\operatorname{Re}\Phi=\operatorname{Re}\Phi''=-\partial_{yy}\operatorname{Re}\Phi$ for holomorphic $\Phi$. (d)
$zf'/f-zg'/g=\frac{z(h'g-hg')}{gf}$. $W_f-W_g=N\log|f/g|\circ\phi$; $\frac{d}{dv}N\log(1+h/g)(\phi(v))=\frac{z(h/g)'}{1+h/g}=E$; $|f|\ge|g|-|h|$;
$\nabla\operatorname{Re}\Psi=\overline{\Psi'}$; Cauchy's estimate. $\square$

### 3.2 Regions
Let $x_c=\log(c/N)$ ($\le-4.89$ for $N\ge100$) and $p=Ne^x$.
- **Box** $Q=[x_c-1,x_c+1]\times[-\frac12,\frac12]$ and $Q'=[x_c-\frac54,x_c+\frac54]\times[-\frac34,\frac34]$, so $\bar D(v,\frac14)\subset Q'$ for
  $v\in Q$. On $Q$: $p\in[c/e,\,ce]\subset[0.2759,\,2.0388]$ and $e^x\le ce/N\le0.0204$.
- **Channel** $T=[x_c+1,-0.7]\times[-\frac12,\frac12]$, **disc** $D_a=\{|v|\le1\}$, **funnel** $K=T\cup D_a\subset S$. The right side of $T$
  lies in the open disc ($0.49+\frac14<1$), and $\partial K$ consists of the segment $L=\{x_c+1\}\times[-\frac12,\frac12]$ (the left side of $T$, which is
  also the right side of $Q$), the two segments $[x_c+1,-\frac{\sqrt3}2]\times\{\pm\frac12\}$, and the arc $\{e^{i\theta}:|\theta|\le\frac{5\pi}6\}$.
  So $\partial K$ is a Jordan curve made of segments and one circular arc.
- **Inner annulus** $A_0=\{\frac14\le|z|\le\rho_1\}$, $\rho_1=re^{(x_c-1)/N}$ $(<r)$, i.e. $A_0=\phi(\{-N\log2\le x\le x_c-1\})$;
  **central disc** $D_0=\bar D(0,\frac14)$.

### 3.3 Estimates
**Lemma 3.2.** Let $N\ge100$ and $f\in\mathcal F$. Then $|h|\le\varepsilon<|g|$ on $\phi(Q')\cup\phi(T)\cup\phi(\partial D_a)\cup A_0\cup\partial D_0$, and
(i) on $Q'$: $|E|\le0.053/N$; on $Q$: $|E'|\le0.212/N$;
(ii) on $T$: $|E|\le0.023$;
(iii) on $\partial D_a$: $|E|\le0.074$; moreover $\operatorname{Re}\beta(v)\ge0.415$ for $|v|\le1$, where $\beta(v)=\frac{v}{1-e^{-v}}$ and $-Pv=N\beta(v)$;
(iv) on $A_0$: $|P|\le0.2768$ and $|E|\le0.048/N$.

*Proof.* We use $|g(\phi(v))|=|z|\,r^N|e^v-1|$ and $|P|\le\frac{Ne^x}{1-e^x}$ for $x<0$; the bounds on $|E|$ follow from Lemma 3.1(d) and
$|h|\le\varepsilon$, $|z||h'|\le0.51\cdot2.05\varepsilon\le1.05\varepsilon$.
(i) On $Q'$, $e^x\le ce^{5/4}/N\le0.0262$, so $|P|\le2.62/0.973\le2.7$, $|e^v-1|\ge0.973$, and $|z|=re^{x/N}\ge re^{-(\log N+1.54)/N}\ge0.94r$.
Hence $|g|\ge0.91r^{N+1}$ and $|E|\le\frac{1.05\varepsilon+3.7\varepsilon}{0.90r^{N+1}}\le\frac{5.3\varepsilon}{r^{N+1}}=\frac{0.053}N$. As $Q'\subset S$,
Lemma 3.1(d) with $\delta=\frac14$ gives $|E'|\le0.212/N$ on $Q$.
(ii) On $T$, $e^x\le e^{-0.7}\le0.4966$, so $|e^v-1|\ge0.5034$ and $1+|P|\le1+0.99N$; $|z|\ge re^{(x_c+1)/N}\ge0.96r$. Hence $|g|\ge0.48r^{N+1}$ and
$|E|\le\frac{(2.05+0.99N)\varepsilon}{0.47r^{N+1}}\le\frac{2.15N\varepsilon}{r^{N+1}}\le0.022$.
(iii) For $|v|<2\pi$, $\beta(v)=1+\frac v2+\sum_{k\ge1}\frac{B_{2k}}{(2k)!}v^{2k}$ with $\frac{|B_{2k}|}{(2k)!}=\frac{2\zeta(2k)}{(2\pi)^{2k}}$. For $|v|\le1$,
$\sum_{k\ge2}\frac{2\zeta(2k)}{(2\pi)^{2k}}\le\frac{2\zeta(4)}{(2\pi)^4(1-(2\pi)^{-2})}\le0.00143$, so $\operatorname{Re}\beta\ge1-\frac12-\frac1{12}-0.00143\ge0.415$ and
$|\beta|\le1.585$. Since $P=\frac{N}{e^{-v}-1}=-\frac{N\beta(v)}v$: on $|v|=1$, $|P|\le1.585N$ and $|e^v-1|=\frac{|v|\,|e^v|}{|\beta(v)|}\ge\frac{e^{-1}}{1.585}\ge0.232$;
$|z|\ge re^{-1/N}\ge0.99r$. Hence $|g|\ge0.229r^{N+1}$ and $|E|\le\frac{(2.05+1.585N)\varepsilon}{0.219r^{N+1}}\le\frac{7.4N\varepsilon}{r^{N+1}}=0.074$.
(iv) On $A_0$, $x\le x_c-1$ gives $p\le c/e\le0.2760$, $e^x\le0.00276$, $|P|\le0.2760/0.99724\le0.2768$, $|e^v-1|\ge0.997$; and $|z|\ge\frac14=\frac r2$.
Hence $|g|\ge0.498r^{N+1}$ and $|E|\le\frac{(1.05+1.277)\varepsilon}{0.488r^{N+1}}\le\frac{4.8\varepsilon}{r^{N+1}}=\frac{0.048}N$.
On $\partial D_0$: $|g|=\frac14|z^N-r^N|\ge\frac14r^N(1-2^{-N})>\varepsilon$. $\square$

**Lemma 3.3 (sign conditions).** Let $N\ge100$ and $f\in\mathcal F$.
- (C) On $Q$: $\partial_{xx}W_f<0<\partial_{yy}W_f$; $\partial_xW_f>0$ on the closed left side, $\partial_xW_f<0$ on the closed right side,
  $\partial_yW_f>0$ on the closed top side, $\partial_yW_f<0$ on the closed bottom side.
- (D) On $T$: $\partial_xW_f<0$; $\partial_yW_f>0$ on the closed top side and $\partial_yW_f<0$ on the closed bottom side of $T$.
- (E) $f$ has exactly one zero $a$ in $\phi(D_a)$, it is simple and lies in $\phi(D_a^\circ)$; $U_f$ has no critical point in $\phi(D_a)$; and
  $\langle\nabla W_f(v),v\rangle>0$ for $|v|=1$.
- (A) $f\ne0$ on $A_0$ and $\langle\nabla U_f(z),z\rangle>0$ for $z\in A_0$.
- (B) $f$ has exactly one zero $o$ in $D_0$ (counted with multiplicity), none on $\partial D_0$, and $|f'(z)|>|z||f(z)|$ on $D_0$.

*Proof.* Put $\tau=\frac{e^x}{1-e^x}$ and $\tau_2=\frac{e^x(2+e^x)}{(1-e^x)^2}$. Then $|P-pe^{iy}|=p\,\big|\frac1{1-e^v}-1\big|\le p\tau$ and
$|P_2-pe^{iy}|=p\,\big|\frac{1-(1-e^v)^2}{(1-e^v)^2}\big|\le p\tau_2$. On $Q$: $\tau\le0.0209$, $\tau_2\le0.043$. We use Lemma 3.1(c,d) and Lemma 3.2.

(C) $\partial_{yy}W_f\ge\operatorname{Re}P_2-|E'|\ge p(\cos\frac12-\tau_2)-\frac{0.212}N\ge0.2759\cdot0.834-0.0022>0$, and
$\partial_{xx}W_f\le-\operatorname{Re}P_2+|E'|<0$. Left side ($p=c/e$): $\partial_xW_f\ge1-r^2e^{2x/N}-|P|-|E|\ge c-0.2768-0.0006>0$.
Right side ($p=ce$): $\operatorname{Re}P\ge p(\cos\frac12-\tau)\ge2.0387\cdot0.8566\ge1.746$, and $1-r^2e^{2x/N}\le c+\frac{2r^2|x|}N\le0.75+\frac{\log N}{2N}\le0.774$
(as $1-e^{-u}\le u$); so $\partial_xW_f\le0.774-1.746+0.0006<0$. Top side: $\partial_yW_f\ge\operatorname{Im}P-|E|\ge\frac{p\sin\frac12}{(1+e^x)^2}-0.0006
\ge\frac{0.2759\cdot0.4794}{1.0412}-0.0006>0.12$. Bottom side: $\operatorname{Im}P(\bar v)=-\operatorname{Im}P(v)$, so the same bound holds with the opposite sign.

(D) On $T$ write $t=e^x\in[ce/N,e^{-0.7}]$, so $t\le0.4966<a:=\cos\frac12=0.8775\ldots$ Then
$\operatorname{Re}P=\frac{Nt(\cos y-t)}{|1-e^v|^2}\ge\frac{Nt(a-t)}{(1+t)^2}=:N\psi(t)$. Since $\psi'(t)=\frac{a-(a+2)t}{(1+t)^3}$, $\psi$ increases then decreases,
so its minimum over the interval is at an endpoint: $N\psi(ce/N)\ge2.0387\cdot\frac{0.8775-0.0204}{1.0412}\ge1.678$, and
$N\psi(e^{-0.7})\ge N\frac{0.4965\cdot0.3810}{2.2400}\ge8.4$. Also $1-r^2e^{2x/N}\le0.774$ on $T$ (as $|x|\le|x_c+1|$). So
$\partial_xW_f\le0.774-1.678+0.023<0$. Top side: $\operatorname{Im}P\ge\frac{Nt\sin\frac12}{(1+t)^2}\ge\frac{ce\cdot0.4794}{1.0412}\ge0.938>|E|$, since
$t/(1+t)^2$ increases on $[0,1]$; bottom side by symmetry.

(E) On $\phi(\partial D_a)$: $|h|\le\varepsilon<|g|$. $\phi$ is injective near $D_a$, so $\phi(\partial D_a)$ is a Jordan curve bounding
$\phi(D_a^\circ)$, which contains exactly one zero of $g$, namely $r=\phi(0)$, simple. By Rouché, $f$ has exactly one zero $a$ in
$\phi(D_a^\circ)$ and none on $\phi(\partial D_a)$. On $\phi(D_a)$: $|g'(z)|=r^N|(N+1)e^v-1|\ge r^N(\frac{N+1}e-1)\ge0.36Nr^N$, so
$|f'|\ge0.36Nr^N-2.05\varepsilon\ge35r^N$; and $|z||f|\le0.51(|z|r^N|e^v-1|+\varepsilon)\le0.51(0.51\cdot1.72\,r^N+\varepsilon)\le0.46r^N$.
At a critical point $f'=\bar zf$, so $|f'|=|z||f|$; hence there is none, and $f'(a)\ne0$. For $|v|=1$, by Lemma 3.1(a,d),
$\nabla W_f=\overline{1-P+E}-|z|^2$, hence
$$\langle\nabla W_f(v),v\rangle=\operatorname{Re}\big((1-P+E)v\big)-|z|^2x=x(1-|z|^2)+N\operatorname{Re}\beta(v)+\operatorname{Re}(Ev)\ge-1+0.415N-0.074>0.$$
(A) On $A_0$, $|h|<|g|$, so $f\ne0$, and $\langle\nabla U_f(z),z\rangle=\operatorname{Re}(zf'/f)-|z|^2=\operatorname{Re}(1-P+E)-|z|^2\ge1-0.2768-0.0005-r^2>0.47$.
(B) On $\partial D_0$, $|h|\le\varepsilon<|g|$, and $g$ has exactly one zero in $D_0$ ($z=0$; the others have modulus $\frac12$). Rouché gives the
first claim. On $D_0$: $|g'|=|(N+1)z^N-r^N|\ge r^N(1-(N+1)2^{-N})$, so $|f'|\ge0.99r^N-2.05\varepsilon\ge0.98r^N$, while
$|z||f|\le\frac14\big(\frac14(4^{-N}+r^N)+\varepsilon\big)\le0.07r^N$. $\square$

### 3.4 Dynamics
**Lemma 3.4 (saddle box, general form).** Let $W$ be real and $C^2$ near $Q=[x_0,x_1]\times[y_0,y_1]$, with $W_{xx}<0<W_{yy}$ on $Q$,
$W_x>0$ on the closed left side, $W_x<0$ on the closed right side, $W_y>0$ on the closed top side and $W_y<0$ on the closed bottom side. Then
$W$ has exactly one critical point $s$ in $Q$; it is interior and a nondegenerate saddle. One descending separatrix of $s$ (integral curve of
$-\nabla W$ starting at $s$) leaves $Q$ through the open right side, the other through the open left side, and before leaving each stays in $Q$.

*Proof.* Verbatim the proof of [P, Lemma "saddle box"] (descending part), which uses only: $\det\operatorname{Hess}W\le W_{xx}W_{yy}<0$ (so critical
points in $Q$ are nondegenerate saddles of index $-1$); the side conditions (the linear homotopy from $\nabla W$ to $(\bar x-x,y-\bar y)$, with
$(\bar x,\bar y)$ the centre, has no zero on $\partial Q$, so the degree is $-1$ and the critical point is unique); $W_{yy}>0$ (so $W>W(s)$ on the
vertical segment through $s$ minus $s$, which the separatrices, along which $W<W(s)$, cannot cross; the eigenvector of the negative eigenvalue
has nonzero $x$-component); the gradient-flow analogue of [P, Lemma "flow"(b)] for $W$ (a forward orbit of $-\nabla W$ that stays in a
compact set where $W$ is $C^2$ accumulates only at critical points, because $W$ is strictly decreasing along nonconstant orbits); and that on
the closed top and bottom sides $-\nabla W$ points into $Q$. $\square$

**Lemma 3.5 (funnel).** Let $N\ge100$, $f\in\mathcal F$, and let $\gamma$ be a gradient curve of $U_f$ with $\gamma(t_0)\in\phi(K)$. Then $\gamma$
terminates at the zero $a$ of Lemma 3.3(E).

*Proof.* $\phi(K)\cap\mathcal Z_f=\{a\}$ (on $\phi(T)$, $|h|<|g|$) and $\phi(K)$ contains no critical point of $U_f$ ($\partial_xW_f<0$ on $T$ and
Lemma 3.3(E), with Lemma 3.1(b)). On the Jordan curve $\partial K$ the field $Y=-\nabla W_f$ is $C^1$ nearby and $\langle Y,\nu\rangle>0$ for every
inward normal $\nu$ of every piece containing the point: on $L$, $\nu=e_x$ and $-\partial_xW_f>0$ by (D) (note $L\subset T$); on the top segment,
$\nu=-e_y$ and $\partial_yW_f>0$ by (D); on the bottom segment symmetrically; on the arc, $\nu=-v$ and $\langle\nabla W_f(v),v\rangle>0$ by (E); at the
four corners both conditions hold because the closed pieces were used. By [P, Lemma "trap"], an integral curve of $Y$ in $K$ at some time
lies in $K^\circ$ at all later times of its existence. Let $t^*=\sup\{t\ge t_0:\gamma([t_0,t])\subset\phi(K)\}$. If $t^*<\tau_+$, then
$\gamma(t^*)\in\phi(K)\setminus\{a\}$ and, near $t^*$, $\gamma$ lies in $\phi(S)$; by Lemma 3.1(b), $\phi^{-1}\circ\gamma$ is a reparametrised integral
curve of $Y$, which lies in $K$ at time $t_0$, so $\gamma(t)\in\phi(K^\circ)$ for $t\in[t_0,t^*+\eta)$, contradicting the definition of $t^*$. So
$\gamma$ stays in $\phi(K)$. If $\liminf_{t\uparrow\tau_+}|\gamma(t)-a|>0$, then $\gamma$ stays in a compact subset of $\phi(K)\setminus\mathcal Z_f$ and by
[P, Lemma "flow"(b)] accumulates at critical points there, of which there are none. So the liminf is $0$, and $\gamma$ terminates at $a$ by
[P, Lemma "sink"] ($a$ is simple). $\square$

**Lemma 3.6 (centre).** Let $N\ge100$ and $f\in\mathcal F$. Then $D_0\subset B(o)$ and every gradient curve that meets $\bar D(0,\rho_1)$
terminates at $o$.

*Proof.* Lemma 3.3(B), and (A) at $|z|=\frac14$ (which lies in $A_0$), are the hypotheses of [P, Lemma "zero disk"] for $D_0$ with $z_0=0$; so
$o$ is simple, $D_0\subset B(o)$, and every gradient curve meeting $D_0$ terminates at $o$. Let $Z$ be a gradient curve with
$Z(t_0)\in A_0$. While $Z(t)\in A_0$, $\frac{d}{dt}|Z|^2=2\langle X(Z),Z\rangle=-2\langle\nabla U_f(Z),Z\rangle<0$ by (A). Hence $Z$ cannot leave
$\bar D(0,\rho_1)$ (at a first exit time it would be on $|z|=\rho_1$, in $A_0$, with $|Z|^2$ increasing). If it stayed in $A_0$ forever, then by
[P, Lemma "flow"(b)] it would accumulate at critical points in $A_0$, but $X\ne0$ on $A_0$ by (A). So $Z$ enters $D_0$, and terminates at $o$. $\square$

**Proposition 3.7 (robust flower).** Let $N\ge100$ and $f\in\mathcal F_N$. Then $f$ has exactly one zero $o$ in $D_0=\bar D(0,\frac14)$, and
$D_0\subset B(o)$. For each $k\in\{0,\dots,N-1\}$, $U_f$ has a nondegenerate saddle $s_k\in\omega^k\phi(Q)$ such that one descending separatrix
of $s_k$ terminates at $o$ and the other at the unique zero $a_k$ of $f$ in $\omega^k\phi(D_a)$. The zeros $o,a_0,\dots,a_{N-1}$ are distinct.
The same conclusions hold for $\lambda f$, $\lambda\in\mathbb C\setminus\{0\}$, with the same $o,s_k,a_k$.
Consequently, if $f\in\lambda\mathcal F_N$ for some $\lambda\neq0$ and $f\in\mathcal P_0$, then $a_0=o$ and $N_0\ge N$.

*Proof.* $k=0$: by Lemma 3.3(C) and Lemma 3.4 applied to $W_f$ on $Q$ (which is $C^2$ near $Q$, as $f\ne0$ on $\phi(Q')$), $W_f$ has a unique
critical point $s^\phi$ in $Q$, a nondegenerate saddle, with descending separatrices $\delta_R,\delta_L$ leaving $Q$ through the open right side,
resp. left side. By Lemma 3.1(b), $s_0=\phi(s^\phi)$ is a nondegenerate saddle of $U_f$ and $\phi\circ\delta_R$, $\phi\circ\delta_L$ are (reparametrised
initial arcs of) its two descending separatrices. At its exit time, $\phi\circ\delta_R$ is in $\phi(L)\subset\phi(K)$, so it terminates at $a_0:=a$
by Lemma 3.5. At its exit time, $\phi\circ\delta_L$ is on $\{|z|=\rho_1\}$, so it terminates at $o$ by Lemma 3.6.

General $k$: put $f_k(z)=\omega^{-k}f(\omega^kz)$. Since $g(\omega^kz)=\omega^kg(z)$, $f_k-g=\omega^{-k}(f-g)(\omega^k\,\cdot)$, so $f_k\in\mathcal F$. Also
$U_{f_k}(z)=U_f(\omega^kz)$, so the rotation $z\mapsto\omega^kz$ maps zeros, critical points, saddles and gradient curves of $U_{f_k}$ onto those of
$U_f$. Applying the case $k=0$ to $f_k$ gives $s_k$ and $a_k$; the central zero of $f_k$ in $D_0$ is mapped to the unique zero of $f$ in
$\omega^kD_0=D_0$, i.e. to $o$. Distinctness: $\omega^k\phi(D_a)\subset\{z\ne0:\ |\arg(\omega^{-k}z)|\le\frac1N\}$, and these closed sectors are
pairwise disjoint because $\frac{2\pi}N>\frac2N$; and $\phi(D_a)\subset\{|z|\ge re^{-1/N}\}$ is disjoint from $D_0$.

Scaling: $U_{\lambda f}=U_f+\log|\lambda|$, so $\lambda f$ has the same zeros, critical points, gradient curves and basins as $f$.

Consequence: let $f=\lambda\tilde f$ with $\tilde f\in\mathcal F_N$ and $f\in\mathcal P_0$. Since $0\in D_0\subset B(o)$, the basin containing $0$ is
$B(o)$, so $a_0=o$. The saddles $s_0,\dots,s_{N-1}$ satisfy the hypothesis of (F1) with $a=o$ and $b_k=a_k$, so $N_0=N(o)\ge N$. $\square$

*Remarks.* (i) Only descending separatrices are controlled; (F1) needs nothing else. In particular we do not need to know the shape of
$B(o)$ or of the petal basins $B(a_k)$.
(ii) The constants are not optimised; $N\ge100$ is used only to make the numerical margins in Lemmas 3.2–3.3 comfortable.
(iii) [numerical] `code_A/margins.py` (output `margins.txt`) evaluates the model quantities of Lemma 3.3 on fine grids for
$N\in\{100,150,300,1000,10^4\}$; all agree with the analytic bounds (e.g. for $N=100$: $\min_Q\partial_{yy}W_g=0.243$, right-side
$\max\partial_xW_g=-1.04$, $\min_{|v|=1}\langle\nabla W_g,v\rangle/N=0.574$).

## 4. Probability of the flower event [proved]

The GEF is $f(z)=\sum_{k\ge0}\xi_k z^k/\sqrt{k!}$ with $\xi_k$ i.i.d. standard complex Gaussians (density $\pi^{-1}e^{-|w|^2}$).

**Lemma 4.1.** For $N\ge100$ and $\lambda_N=((N+1)!)^{-1/2}$:
$$\mathbb P\big(f\in\lambda_N\mathcal F_N\big)\ \ge\ \exp\big(-\tfrac12N^2\log N-4N^2\big),\qquad
\lambda_N\mathcal F_N=\Big\{f:\ \sup_{|z|\le1}|f-\lambda_Ng|\le\lambda_N\varepsilon_N\Big\}.$$

*Proof.* Write $\lambda=\lambda_N$, $\varepsilon'=\lambda\varepsilon_N=\dfrac{2^{-(N+1)}}{100N\sqrt{(N+1)!}}$. In the basis $z^k/\sqrt{k!}$,
$\lambda g=\lambda z^{N+1}-\lambda r^Nz$ has coefficients $c_{N+1}=1$, $c_1=-r^N/\sqrt{(N+1)!}$, $c_k=0$ otherwise; all $|c_k|\le1$.
Let $K$ be the least integer $\ge N+1$ with $(K+1)!\ge16\pi/\varepsilon'^2$, and put $\delta_k=\min\big(1,\frac{\varepsilon'\sqrt{k!}}{2(K+1)}\big)$.
Consider the events $G_k=\{|\xi_k-c_k|\le\delta_k\}$ ($0\le k\le K$) and $G_\infty=\{\sum_{k>K}|\xi_k|/\sqrt{k!}\le\varepsilon'/2\}$. They are independent,
and on their intersection $\sup_{|z|\le1}|f-\lambda g|\le\sum_{k\le K}\frac{\delta_k}{\sqrt{k!}}+\frac{\varepsilon'}2\le\varepsilon'$.
- $\mathbb P(G_k)=\frac1\pi\int_{D(c_k,\delta_k)}e^{-|w|^2}dA(w)\ge\delta_k^2e^{-(|c_k|+\delta_k)^2}\ge\delta_k^2e^{-4}$.
- $\mathbb E|\xi|=\frac{\sqrt\pi}2$ and $\sum_{k>K}\frac1{\sqrt{k!}}\le\frac{1}{\sqrt{(K+1)!}}\sum_{j\ge0}(K+2)^{-j/2}\le\frac{2}{\sqrt{(K+1)!}}$, so by Markov's
  inequality $\mathbb P(G_\infty^c)\le\frac{2}{\varepsilon'}\cdot\frac{\sqrt\pi}2\cdot\frac{2}{\sqrt{(K+1)!}}\le\frac12$ by the choice of $K$.
- For $k\le K$ we have $k!\le K!<16\pi/\varepsilon'^2$ (by minimality of $K$ if $K>N+1$; trivially if $K=N+1$, since $16\pi/\varepsilon'^2>(N+1)!$), so
  $\frac{\varepsilon'\sqrt{k!}}{2(K+1)}<\frac{\sqrt{16\pi}}{2(K+1)}<1$, and $\log\frac1{\delta_k}=\Lambda-\frac12\log k!$ with $\Lambda=\log\frac{2(K+1)}{\varepsilon'}$.

Hence
$$-\log\mathbb P\big(f\in\lambda\mathcal F_N\big)\le\log2+4(K+1)+2(K+1)\Lambda-\sum_{k=0}^K\log k!. \tag{4.1}$$
Bounds for $N\ge100$:
- Let $\Delta=\log\frac{16\pi}{\varepsilon'^2}-\log(N+1)!=\log(16\pi)+2\log(100N)+2(N+1)\log2\le14.6+1.3863N+2\log N\le1.7N$. Since
  $\log(m+1)!\ge\log(N+1)!+(m-N)\log(N+2)$ for $m\ge N$, we get $K\le N+1+\frac{\Delta}{\log(N+2)}$, so $K+1\le N+2+\frac{1.7N}{\log N}\le1.4N$.
- Using $\log m!\le(m+\frac12)\log m-m+1$ and $(N+1)\log(N+1)\le(N+1)\log N+1+\frac1N$:
  $\Lambda=\log(2(K+1))+\log(100N)+(N+1)\log2+\frac12\log(N+1)!\le\frac12N\log N+(\log2-\frac12)N+3.5\log N+7.1\le\frac12N\log N+0.44N$.
- $2(K+1)\Lambda\le2\big(N+2+\frac{1.7N}{\log N}\big)\big(\frac12N\log N+0.44N\big)=N^2\log N+0.88N^2+1.7N^2+\frac{1.5N^2}{\log N}+2N\log N+1.76N
  \le N^2\log N+3.03N^2$.
- $K\ge N$ and $\log k!\ge k\log k-k$ give $\sum_{k=0}^K\log k!\ge\sum_{k=1}^Nk\log k-\frac{N(N+1)}2\ge\int_1^Nt\log t\,dt-\frac{N(N+1)}2\ge\frac12N^2\log N-0.76N^2$.
- $\log2+4(K+1)\le0.7+5.6N\le0.06N^2$.

Inserting into (4.1): $-\log\mathbb P\le\frac12N^2\log N+(3.03+0.76+0.06)N^2\le\frac12N^2\log N+4N^2$. $\square$

[numerical] `code_A/lemmaG_check.py` (output `lemmaG_check.txt`) evaluates the exact right side of (4.1) and the three intermediate
inequalities for $100\le N\le2000$ and $N\in\{5000,10^4,3\cdot10^4\}$: the excess over $\frac12N^2\log N$ is at most $1.90N^2$ (at $N=100$),
decreasing to $1.23N^2$ at $N=3\cdot10^4$.

*Remark (sharpness of the leading term for this event).* On $\lambda_N\mathcal F_N$, $f$ has $N+1$ zeros in $\bar D(0,0.51)$ (Lemma 3.3(B),(E) and
rotation). By Krishnapur's overcrowding theorem (J. Stat. Phys. 2006; fixed radius) the probability of $\ge N+1$ zeros in a fixed disc is
$\exp(-\frac12N^2\log N(1+o(1)))$. So Lemma 4.1 is sharp to leading order, and more generally [conditional on Krishnapur's theorem] *every*
mechanism that places the sink $a_0$ and the sinks of $N$ neighbours in a disc of bounded radius costs $\exp(-\frac12N^2\log N(1+o(1)))$:
improving the exponent $\frac12N^2\log N$ of Theorem L requires configurations in which the neighbouring basins have sinks spread over a
region of radius growing with $N$ (so, by the area argument, basins of diameter $\gg1$).

## 5. Theorem L [proved]

**Theorem L.** There is an absolute constant $C$ such that for all $N\ge2$
$$\mathbb P(N_0\ge N)\ \ge\ \exp\big(-\tfrac12N^2\log N-CN^2\big);\qquad\text{for }N\ge100\text{ one can take }C=4.$$

*Proof.* Let $N\ge100$. By Proposition 3.7 (applied to $f/\lambda_N\in\mathcal F_N$), on the event $\{f\in\lambda_N\mathcal F_N\}\cap\mathcal P_0$ we have $N_0\ge N$.
Since $\mathbb P(\mathcal P_0)=1$ and $\lambda_N\mathcal F_N$ is a closed (hence measurable) set of entire functions,
$\mathbb P(N_0\ge N)\ge\mathbb P(f\in\lambda_N\mathcal F_N)\ge\exp(-\frac12N^2\log N-4N^2)$ by Lemma 4.1. For $2\le N<100$,
$\mathbb P(N_0\ge N)\ge\mathbb P(N_0\ge100)>0$, and enlarging $C$ covers these finitely many $N$. $\square$

*Remarks.* (i) The event $\{N_0\ge N\}$ produced here has $N$ neighbours whose sinks are $\frac12\omega^k+O(\varepsilon\text{-perturbation})$; all
neighbouring basins are "petals" of a flower of radius $\approx\frac12$. The cost is entirely the overcrowding cost of $N+1$ zeros in a disc
of radius $\frac12$; the choice of $\varepsilon_N$ (polynomially small relative to $r^{N+1}$) only affects the $O(N^2)$ term.
(ii) The proof gives more: on the same event, $S(o)\ge N$ and $o$ is joined to $N$ distinct zeros by saddle connections through $N$ distinct
saddles, all within $\bar D(0,\frac12)$.
(iii) The radius $r=\frac12$ was fixed for convenience. [heuristic, not checked] Other fixed $r\in(0,1)$ should work with the same proof
and $r$-dependent margins; the leading term $\frac12N^2\log N$ would not change.

## 6. The remaining gap [open]

With $\gamma(N):=-\log\mathbb P(N_0\ge N)$, Theorems U and L give
$$c\sqrt N(\log N)^{3/2}\ \le\ \gamma(N)\ \le\ \tfrac12N^2\log N+4N^2\qquad(N\ge N_1).$$
The order of $\gamma(N)$ (NSV Question 12.4) remains open. What we can say about where the truth lies:

**(S1) [proved, Lemma U1]** On $\{N_0\ge N\}\cap\mathcal P_0$, for every $\rho<\frac12\sqrt{N+1}$ some basin meeting $\bar D(0,\rho)$ has diameter
$>\rho$. This holds even on the flower event: the $N$ petal basins have total area $N\pi$, so they are thin wedges reaching distance
$\gtrsim\sqrt N$. Large diameters are therefore *necessary* but, as the flower shows, they need not be the expensive part.

**(S2) [proved, from (F1)]** On $\{N_0\ge N\}\cap\mathcal P_0$ there are $N$ distinct saddles $s_1,\dots,s_N$ on $\partial B(a_0)$, each with a
descending separatrix that terminates at $a_0$; minus its starting point, that separatrix lies in $B(a_0)$. (A saddle has two descending
separatrices, so it serves at most one neighbour $b\ne a_0$.) If the $s_k$ have pairwise distances $\ge1$, the union of these $N$ arcs is a
connected subset of $\overline{B(a_0)}$ of length $\ge\frac12(N-1)$: the discs $D(s_k,\frac12)$ are disjoint and at most one contains $a_0$.

**(S3) [conditional on Krishnapur's overcrowding theorem]** Any mechanism that keeps $a_0$ and the sinks of $N$ neighbours in a disc of fixed
radius costs $\exp(-\frac12N^2\log N(1+o(1)))$ (Section 4, Remark). So the flower is optimal to leading order among "bounded" mechanisms.

**(S4) Dichotomy [heuristic].** By (S2), either many of the $N$ saddles crowd into a few unit discs, or $B(a_0)$, a set of area $\pi$, contains
a connected union of gradient curves of length $\gtrsim N$ ("thin tree"). Saddle crowding is a critical-point overcrowding event. We expect it
to cost about as much as zero overcrowding, $e^{-cm^2\log m}$ for $m$ saddles in a unit disc. A thin tree of length $L$ inside one basin
is an NSV-type event: NSV-LC charges for diameter only, while a "length" version would charge for $L$. If costs were additive over clusters
($m_j$ saddles in cluster $j$, $J$ clusters, $\sum m_j=N$: cost $\gtrsim\sum_jm_j^2+J\ge2N$ up to logs), this would give $\gamma(N)\gtrsim N$.

**Smallest missing lemmas (either would improve Theorem U):**
- (M1) *Saddle overcrowding*: $\mathbb P(U\text{ has}\ge m\text{ saddles in }D(w,1))\le e^{-cm^{\kappa}}$ with an explicit $\kappa>0$. Saddles are the zeros of
  the non-holomorphic field $f'-\bar zf$, so Krishnapur's method (which uses analyticity) does not apply directly.
- (M2) *Length version of NSV-LC*: $\mathbb P(B(a_0)\text{ contains }m\text{ points with pairwise distances}\ge1)\le e^{-cm^{\alpha}}$ for some $\alpha>\frac12$.
  [not checked] NSV's proof of Theorem 1.3 charges for unit squares that a long gradient curve crosses, so it may already give this with
  $\alpha=1$ (up to logarithms). This is the most promising next step.
  With (M1) and (M2), the dichotomy (S4) with a single threshold $m=N^{\theta}$ gives $\gamma(N)\gtrsim N^{\kappa\alpha/(\kappa+\alpha)}$, up to
  logarithms (for $\kappa=2$, $\alpha=1$: $N^{2/3}$). A multi-scale version would be needed to reach $N$.

**Possible cheaper constructions [heuristic].** Beating $\frac12N^2\log N$ requires neighbour sinks spread over a region of radius growing
with $N$ (S3). We tried two routes.
(a) NSV's long-basin construction (§9 of NSV: dominant monomial, zero-free annulus, radial tentacles). Its tentacles are stacked side by
side, and each is adjacent to about two others, because the annulus contains no zeros.
(b) A "comb": a thin valley of $B(a_0)$ running past a chain of $N$ zeros. Along a valley floor (a transverse minimum, $U_{nn}\ge0$),
$\Delta U=-2$ forces $U_{ss}\le-2$. So $|\nabla U|$ grows at rate $\ge2$ towards $a_0$, and $U$ drops by $\gtrsim\ell^2$ over a floor of length
$\ell$. The floor then runs through a deep "trench" where $|f|e^{-|z|^2/2}$ is tiny. Zeros adjacent to the trench capture nearby flow unless
other zeros crowd them. We could not decide whether this costs $e^{-O(N\,\mathrm{polylog}N)}$ or necessarily $e^{-cN^2}$.
**We do not have a conjecture we would bet on.** Both $\gamma(N)\asymp N^2\log N$ (flower optimal) and $\gamma(N)=N^{1+o(1)}$ (decorated long
basins) are consistent with everything proved here. The Monte Carlo values below weakly favour quadratic growth at small $N$.

## 7. Numerics [numerical; evidence only]
- `code_A/margins.py` → `margins.txt`: grid evaluation of the model ($h=0$) quantities of Lemma 3.3 for $N\in\{100,150,300,1000,10^4\}$.
  All signs and margins agree with the analytic bounds, which are slightly weaker.
- `code_A/lemmaG_check.py` → `lemmaG_check.txt`: exact evaluation of the bound (4.1). The excess over $\frac12N^2\log N$ is at most $1.90N^2$
  for $100\le N\le2000$ and $N\in\{5000,10^4,3\cdot10^4\}$, compared with $4N^2$ in Lemma 4.1.
- `code_A/sim_flower.py` → `sim_flower.txt`: for $f=g+h$ with a random polynomial $h$ (degree $N+30$, $\sum|h_k|=\text{scale}\cdot\varepsilon_N$),
  locate the $N$ saddles near $\omega^k\phi(x_c)$ by Newton's method and trace both descending separatrices. The integrator is adaptive
  RK45; the zeros of $f$ come from Newton's method started at the zeros of $g$; integration stops within $0.05r/N$ of a zero. A saddle counts
  as a success if it lies in $\omega^k\phi(Q)$ and its two separatrices end at the central zero and at the ring zero $k$. Results
  (`sim_flower.txt`):

  | $N$ | scale | successes |
  |---|---|---|
  | 30 | 1 | 30/30 |
  | 60 | 1 | 60/60 |
  | 100 | 1 | 100/100 |
  | 100 | 30 | 100/100 |
  | 100 | 300 | 100/100 |
  | 100 | 3000 | 100/100 |

  Scales above 1 lie outside Proposition 3.7. That random perturbations up to $3000\,\varepsilon_N$ (in $\sum|h_k|$) do not break the
  configuration shows that the analytic radius $\varepsilon_N$ is conservative. The cost of the event is insensitive to this anyway: changing
  $\varepsilon_N$ by a factor $N^{O(1)}$ changes only the $O(N^2)$ term. $N=30,60$ lie below the range $N\ge100$ of the proof.
- Monte Carlo from [P] (numerics section, paragraph "Tails"; not recomputed). At a typical zero, $\mathbb P(N=n)$ for $n=3,4,5,6$ is
  $0.491,\ 0.0959,\ 0.00296,\ 1.7(4)\cdot10^{-5}$, and $N\le6$ at all sampled zeros. This is also the law of $N_0$: all basins have area $\pi$,
  so the area bias in the Palm inversion formula is constant ([P], Palm proposition).
  The successive differences of $\log\mathbb P(N_0=n)$ are $-1.63,-3.48,-5.16$, with second differences $\approx-1.8,-1.7$, i.e.
  $\log\mathbb P(N_0=n)\approx-0.9n^2+O(n)$ for $3\le n\le6$. This range is far too short to separate $n^2$ from $n^2\log n$ or to exclude a
  late crossover, but it shows no sign of the $\sqrt n$-type decay that would make Theorem U sharp.
