# Level-2 statements for the blind reconstruction of Theorem 4 (N089)

Extracted by the coordinator (2026-12-08) from `constructor_A.md` §5 and `constructor_A_lemmaT.md` §1, §6: definitions and STATEMENTS ONLY, no proofs.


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

### 5.2 One-dimensional lemmas — [proved]

For $p=p_n^\mu$ let $u=\sqrt{\sin\theta}\,p$; then $u''+Q u=0$ with $Q(\theta)=Q_{n,\mu}(\theta)=(n+\frac12)^2-\frac{\mu^2-1/4}{\sin^2\theta}$.
$Q$ is increasing on $(0,\pi/2]$ and vanishes at $\theta_c$, $\sin\theta_c=\alpha_{n,\mu}$.

**Lemma A (forbidden zone).** (i) On $(0,\theta_c]$: $u>0$, $u'>0$, and $w:=u'/u>\sqrt{-Q}$. Hence
$u(\theta_a)\le u(\theta_b)\exp(-\int_{\theta_a}^{\theta_b}\sqrt{-Q})$ for $0<\theta_a<\theta_b\le\theta_c$.
(ii) If $\mu=m=n/2$, $n\ge4$: $w\le\sqrt{-Q}+1/\sin\theta$ on $(0,0.1]$, hence $|p'|\le\frac{n+4}{2\sin\theta}\,p$ there.
(iii) If $\mu=m=n/2$: for $0<\theta\le\theta_c$,
$p_n^m(\theta)\le\sqrt{\tfrac{2n+1}{4\sin\theta}}\;e^{\,0.55+\frac{1}{2n}\log\frac{1}{\theta}+Cn^{-1/2}}\;e^{-nS(\theta)}$ ($C$ absolute).

**Lemma P (oscillatory zone).** Let $F:=u^2+u'^2/Q$ on $(\theta_c,\pi/2]$.
(i) (Sonin–Pólya) $F'=-u'^2Q'/Q^2\le0$, so $F(\theta)\ge F(\pi/2)$; and if $\mu\le n/2$, $n\ge4$, then $F(\pi/2)\ge1/\pi$.
(ii) (Prüfer) On an interval $J=[a,b]\subset(\theta_c,\pi/2]$ with $\kappa_J:=\sup_J|Q'|/(4Q^{3/2})<1$ write
$u=F^{1/2}\sin\psi$, $u'=F^{1/2}Q^{1/2}\cos\psi$; then $\psi'=Q^{1/2}+\frac{Q'}{4Q}\sin2\psi\ge(1-\kappa_J)Q^{1/2}$. Consequently
(a) $\big|\#\{\text{zeros of }u\text{ in }J\}-\frac1\pi\int_J\sqrt Q\big|\le1+\frac1{4\pi}\log\frac{Q(b)}{Q(a)}$;
(b) $|u'|=F^{1/2}Q^{1/2}$ at zeros of $u$; (c) $|u(\theta)|\ge\frac2\pi F^{1/2}\min\{\frac\pi2,(1-\kappa_J)\min_J\!\sqrt Q\cdot d(\theta)\}$,
$d(\theta)$ = distance from $\theta$ to the zeros of $u$ and to $\partial J$.
(iii) (first zero) Let $\theta_1$ be the first zero of $u$ in $(\theta_c,\pi/2]$. Then $\theta_1-\theta_c\ge\frac{\pi}{2\sqrt{Q(\theta_1)}}$,
$\kappa_{[\theta_1,\pi/2]}\le\frac1{2\pi}$, and, for $\mu=n/2$ and $n\ge n_0$, $Q(\theta_1)\ge n^{4/3}$.

**Lemma D.** Let $B=\{|z|<r\}\subset\mathbb R^2$, $F\in C^3(\bar B)$, $P\in C^2(\bar B)$ with $F(0)=0$, $\nabla F(0)=0$,
$D^2F(0)=\sigma\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\sigma>0$, and on $B$: $\|D^3F\|\le M$, $|\nabla P|\le\gamma$, $\|D^2P\|\le\rho$,
$|P(0)|=\pi_0>0$. Assume
$$Mr\le\sigma/20,\qquad\rho\le\sigma/20,\qquad\gamma\le\sigma r/20,\qquad 8\gamma^2/\sigma\le\pi_0\le\sigma r^2/20 .$$
Let $G=F+P$, $s=\mathrm{sign}\,P(0)$. Then: (a) $G$ has exactly one critical point $z_*$ in $B$; it is a nondegenerate saddle,
$|z_*|\le2\gamma/\sigma$, and $\mathrm{sign}\,G(z_*)=s$. (b) $Z(G)\cap\partial B$ consists of 4 transversal points, one within
angle $0.13$ of each half-axis. (c) $Z(G)\cap\bar B$ is the union of two disjoint arcs joining these points, paired so that
the two sectors where $sF>0$ lie in one component of $\{sG>0\}\cap\bar B$ ("the $s$-faces merge").

## From `constructor_A_lemmaT.md` §1 (setting and recalled statements) and §2 (statements of the one-dimensional tools)

## 1. Setting, recalled results, and the statement of Lemma T

**Construction** (`constructor_A.md` §5.1, unchanged). $n\in28\mathbb N$, $m=n/2$, $m'=n/28$, $\mu'=1/28$ (so $k=7$,
$m=14m'$, and $m$ is even). Ferrers functions $p_n^\mu(\theta)$ are normalised by $\int_0^\pi p^2\sin\theta\,d\theta=1$ and
$p>0$ near $\theta=0$.
$$Y=p_n^m(\theta)\cos m\varphi,\quad E=-\sin^n\theta\cos n\varphi,\quad h=p_n^{m'}(\theta)\cos m'\varphi,\quad
g=Y+\varepsilon E+t\,h,\quad \varepsilon=n^{-6},\ t=2^{-n}n^{-10}.$$
$P_{\rm band}:=\varepsilon E+th$, $P_{\rm cap}:=Y+\varepsilon E$, $\omega:=\sqrt{n+\frac12}$.
For $p=p_n^\mu$: $u=\sqrt{\sin\theta}\,p$ satisfies $u''+Qu=0$ with $Q=Q_{n,\mu}=(n+\frac12)^2-(\mu^2-\frac14)/\sin^2\theta$,
$\sin\theta_c=\sqrt{\mu^2-1/4}/(n+\frac12)$, and $F:=u^2+u'^2/Q$ on $\{Q>0\}$.

**Cap constants.** $S(\theta)=\int_\theta^{\pi/6}\sigma(u)\,du$ with $\sigma(u)=\sqrt{1/(4\sin^2u)-1}$. $\theta_1$ is defined
by $S(\theta_1)=\log2$, and $\sigma_1:=\sigma(\theta_1)=|S'(\theta_1)|$. Numerically $\theta_1=0.0970632485$ and
$\sigma_1=5.061539$; $\arcsin\frac1{28}=0.03572188$.

**Recalled from `constructor_A.md` (frozen; cited by label, proofs there).**
- (S1) At every band crossing $p=(\tau_i,\varphi_j)$, where $\tau_1<\dots<\tau_m$ are the zeros of $p_n^m$ in $(0,\pi)$
  (written $\theta_i^Y$ in `constructor_A.md`) and $\varphi_j=\frac{(2j+1)\pi}{2m}$:
  $E(p)=\sin^n\tau_i\ge2^{-n}/4$ and $P_{\rm band}(p)\in[\frac78,\frac98]\,\varepsilon E(p)$. In particular
  $P_{\rm band}(p)>0$ and $t\sqrt{n+1}\le\varepsilon E(p)/8$.
- (S2) At every cap crossing $q=(\vartheta,\varphi'_j)$, $\varphi'_j=\frac{(2j+1)\pi}{2m'}$, with $\vartheta$ in the
  forbidden zone of $Y$: $\cos m\varphi'_j=-1$, $\sin m\varphi'_j=0$, $\cos n\varphi'_j=1$, $\sin n\varphi'_j=0$. Hence
  $P_{\rm cap}(q)=-(p_n^m(\vartheta)+\varepsilon\sin^n\vartheta)<0$. The same holds in the southern cap.
- Lemma A(i): on $(0,\theta_c]$, $u>0$, $u'>0$, and $u(\theta_a)\le u(\theta_b)\exp(-\int_{\theta_a}^{\theta_b}\sqrt{-Q})$.
  Lemma A(ii): for $\mu=m=n/2$, $n\ge4$, $|p'|\le\frac{n+4}{2\sin\theta}\,p$ on $(0,0.1]$.
- Lemma P(i): $F$ is nonincreasing on $(\theta_c,\pi/2]$ and $F(\pi/2)\ge1/\pi$ if $\mu\le n/2$, $n\ge4$.
  Lemma P(ii)(a)–(c), the Prüfer consequences, on an interval $J\subset(\theta_c,\pi/2]$ with
  $\kappa_J=\sup_J|Q'|/(4Q^{3/2})<1$.
  Lemma P(iii), first part: if $\tau_1$ is the first zero of $u$ in $(\theta_c,\pi/2]$, then
  $\tau_1-\theta_c\ge\frac\pi{2\sqrt{Q(\tau_1)}}$, $Q(\tau_1)^{3/2}\ge\frac\pi2Q'(\tau_1)$, and
  $\kappa_{[\tau_1,\pi/2]}\le\frac1{2\pi}$.
- *Notation.* Band zeros are $\tau_i$; the letter $\theta_1$ is reserved for the cap constant $0.0970\ldots$ defined above.
- Lemma D (statement in `constructor_A.md` §5.3). Hypotheses (D1) $Mr\le\sigma/20$, (D2) $\rho\le\sigma/20$,
  (D3) $\gamma\le\sigma r/20$, (D4)–(D5) $8\gamma^2/\sigma\le\pi_0\le\sigma r^2/20$, for $G=F+P$ on $B=\{|z|<r\}$ with
  $D^2F(0)=\sigma\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, $\|D^3F\|\le M$, $|\nabla P|\le\gamma$,
  $\|D^2P\|\le\rho$, $|P(0)|=\pi_0$. Conclusions:
  (a) a unique critical point, which is a saddle whose value has the sign $s$ of $P(0)$;
  (b) $Z(G)\cap\partial B$ consists of 4 transversal points, one within angle $0.13$ of each half-axis;
  (c) $Z(G)\cap\bar B$ is two disjoint arcs, and the two sectors where $sF>0$ lie in one component of $\{sG>0\}\cap\bar B$.
- $\sin^n\theta\le2^{-n}e^{-nS(\theta)}$ on $(0,\pi/6]$ (§5.4 there). The function
  $\log\frac1{\sin\theta}-S(\theta)$ has derivative $(\sqrt{1-4\sin^2\theta}-2\cos\theta)/(2\sin\theta)<0$ and value
  $\log2$ at $\pi/6$.

**Lemma B (Bernstein in coordinates)** [proved]. Let $f\in\mathcal H_n$ and $a,b\ge0$. Then
$|\partial_\theta^a\partial_\varphi^bf(\theta,\varphi)|\le n^{a+b}\|f\|_\infty$ for $\theta\in(0,\pi)$, $\varphi\in\mathbb R$.
For $0\le\mu\le n$, $p_n^\mu$ is a trigonometric polynomial of degree $\le n$ in $\theta$, and
$|(p_n^\mu)^{(a)}(\theta)|\le n^a\omega$ for all $\theta\in\mathbb R$, where $\omega=\sqrt{n+\frac12}$. Consequently
$\|Y\|_\infty,\|h\|_\infty\le\omega$ and $\|E\|_\infty=1$.

**Lemma A$^*$ (explicit forbidden-zone decay)** [proved]. Let $\mu=m=n/2$, $n\ge2$, and $0<\theta\le\theta_c$. Then
$$p_n^m(\theta)\le\sqrt{\frac{2n+1}{4\sin\theta}}\;e^{\Delta_n(\theta)}\,e^{-nS(\theta)},\qquad
\Delta_n(\theta)=\Big(1+\frac1{4n}\Big)\log\sqrt3+\frac1{2n}\,\mathrm{arccosh}\frac{\cot\theta}{\sqrt3}
+\frac{n\sqrt{4n+5}}{2\sqrt3\,\sqrt{n^2-1}\,(2n-1)} .$$
Put $\Delta_n:=\Delta_n(\arcsin\mu')$. Then $\Delta_n(\theta)\le\Delta_n$ for $\theta\in[\arcsin\mu',\theta_c]$.
$\Delta_n$ is decreasing in $n$ ($n\ge4$; each of the three terms is), and $\Delta_{1008}=0.56027$,
$\Delta_{2268}=0.5562$, $\Delta_{6188}=0.5533$. This makes the unspecified constant in Lemma A(iii) of
`constructor_A.md` explicit.

**Lemma A$''$** [proved]. For $\mu=m=n/2$, $n\ge4$, and $\theta\in(0,0.1]$:
$|p''(\theta)|\le\frac{(n+2)^2}{4\sin^2\theta}\,p(\theta)$.

**Lemma P$_h$ (cap: slope and amplitude of $p_h=p_n^{m'}$)** [proved]. Let $n\ge4$, $0<\eta<\theta_1-\arcsin\mu'$,
$J_h=[\arcsin\mu'+\eta/2,\pi/2]$, and $q(\theta)=1-\mu'^2/\sin^2\theta$ (increasing). Then:
1. $J_h\subset(\theta_c(m'),\pi/2]$, $Q_{n,m'}\ge n^2q(\theta)$ on $J_h$, $\kappa_{J_h}\le\kappa_h=\frac{14}{nq_2^{3/2}}$, and
   $F\ge\frac1\pi$ on $J_h$.
2. $|p_h'(\vartheta)|\ge\beta'_*=\pi^{-1/2}nq^{1/2}$ at every zero $\vartheta\in I_n$.
3. If $\kappa_h<1$, $\vartheta_i<\vartheta_{i+1}$ are consecutive zeros in $I_n$, $0<r\le\min\{\eta,\frac\pi{4(n+1)}\}$, and
   $\theta\in[\vartheta_i+\frac r2,\vartheta_{i+1}-\frac r2]$, then $|p_h(\theta)|\ge\pi^{-3/2}(1-\kappa_h)nq_2^{1/2}\,r$.
   With $r=r_c$, this is $\beta_2^c$.

### Statement of Lemma T

Throughout, a *chart at* $c=(\vartheta,\varphi_*)$ with *ratio* $\lambda$ means
$z^c=(\theta-\vartheta,\ s_c(\varphi-\varphi_*)/\lambda)$ with a sign $s_c\in\{\pm1\}$, and $B_c=\{|z^c|<r\}$; the ball does
not depend on $s_c$. The ball radii $r_p$, $r_q$ of `constructor_A.md` §5.4 are called $r_b$ (band) and $r_c$ (caps)
here. In chart units the same number $r$ is the Lemma D radius, and $r/2$ is the tube half-width.

**Lemma T (a) — band** [proved, §3–§4]. Let $n\in28\mathbb N$, $n\ge1008$. Let $\tau_1<\dots<\tau_m$ be the zeros of
$p_n^m$ in $(0,\pi)$ and $\varphi_j=\frac{(2j+1)\pi}{2m}$ ($j\in\mathbb Z/2m$). Put
$$\beta_*=\pi^{-1/2}\big(\tfrac\pi2(n^2-1)\big)^{1/3},\qquad r_b=\frac{\beta_*}{40\sqrt2\,n^2\omega},\qquad
\beta_2=\frac{1-\frac1{2\pi}}{\pi}\,\beta_*r_b,\qquad \pi_1=\varepsilon+t\,\omega .$$
Numerically, at $n=1008$: $\beta_*=65.93$, $r_b=3.612\cdot10^{-8}$, $\beta_2=6.374\cdot10^{-7}$; asymptotically
$r_b\simeq0.01159\,n^{-11/6}$. The data are as follows.
- Balls $B_{ij}=\{(\theta-\tau_i)^2+\frac14(\varphi-\varphi_j)^2<r_b^2\}$ (chart ratio $\lambda=2$).
- Parallel tubes $T^\parallel_{ij}=\{|\theta-\tau_i|\le\frac{r_b}2,\ r_b\le\varphi-\varphi_j\le\frac\pi m-r_b\}$.
- Meridian tubes $T^\perp_{ij}=\{\frac{r_b}2\le\theta-\tau_i\le\tau_{i+1}-\tau_i-\frac{r_b}2,\ |\varphi-\varphi_j|\le r_b\}$
  ($1\le i\le m-1$).
- Cells $R_{ij}=[\tau_i,\tau_{i+1}]\times[\varphi_j,\varphi_{j+1}]$ ($1\le i\le m-1$).

Then the following hold.
1. *Lower bounds.* On $T^\parallel_{ij}$: $|\partial_\theta Y|\ge\frac{\beta_*nr_b}{2\pi}$ ($\partial_\theta$ is the unit
   normal derivative). On $T^\perp_{ij}$: $\frac{|\partial_\varphi Y|}{\sin\theta}\ge|\partial_\varphi Y|\ge\frac{m\beta_2}2$.
   On $R_{ij}\setminus(\bigcup T\cup\bigcup B)$: $|Y|\ge\frac{\beta_2nr_b}\pi$. On the long sides of the tubes:
   $|Y|\ge0.495\,\beta_*r_b\cdot\frac{nr_b}\pi$ (parallel) and $|Y|\ge\frac{\beta_2nr_b}\pi$ (meridian).
   Perturbation: $|P_{\rm band}|\le\pi_1$ and $|\partial_\theta P_{\rm band}|,|\partial_\varphi P_{\rm band}|\le n\pi_1$ on
   $\mathbb S^2$, so $\|P_{\rm band}\|_{C^1}\le(n+1)\pi_1\le2n^{-5}$.
2. *Tube arcs.* $Z(g)\cap T^\parallel_{ij}$ is a graph $\theta=\tau_i+f(\varphi)$, $f\in C^1$, $|f|<\frac{r_b}2$,
   $|f'|<\frac12$. $Z(g)\cap T^\perp_{ij}$ is a graph $\varphi=\varphi_j+f(\theta)$, $|f|<r_b$, $|f'|<2$. Moreover
   $Z(g)\cap R_{ij}\subset\bigcup T\cup\bigcup B$.
3. *Crossings.* At every $p_{ij}=(\tau_i,\varphi_j)$, Lemma D holds in the chart with ratio 2 and $r=r_b$, with
   $P_{\rm band}(p_{ij})>0$; so the positive faces of $Y$ merge.
4. *Matching.* Each tube arc meets $\partial B$ of each of its two end balls exactly once, at the point given by
   Lemma D(b) on the half-axis of that edge.
5. *Components.* For every face $R_{ij}$ with $Y<0$ in its interior, the curve $\Gamma_R$ of §3 (4 tube arcs and 4 corner
   arcs) is a Jordan curve and a connected component of $Z(g)$. Distinct faces give disjoint components. There are $m(m-1)$
   such faces.

**Lemma T (b) — caps** [proved, §3, §5]. Fix $\eta\in(0,\theta_1-\arcsin\mu')$ and put
$$\theta_a=\arcsin\mu'+\eta,\quad I_n=[\theta_a,\theta_1-n^{-1/2}],\quad q=1-\frac{\mu'^2}{\sin^2\theta_a},\quad
q_2=1-\frac{\mu'^2}{\sin^2(\arcsin\mu'+\eta/2)},$$
$$\beta'_*=\pi^{-1/2}nq^{1/2},\quad r_c=\frac{\beta'_*}{40\sqrt2\,n^2\omega},\quad \kappa_h=\frac{14}{nq_2^{3/2}},\quad
\beta_2^c=\pi^{-3/2}(1-\kappa_h)\,nq_2^{1/2}\,r_c,$$
$$\pi_1^c=(1+\varepsilon)\sqrt{\tfrac{2n+1}{4\mu'}}\;e^{\Delta_n}\,2^{-n}e^{-\sigma_1(\sqrt n-nr_c)},\qquad
\pi_\theta^c=\frac{n+5}{2\mu'}\pi_1^c,\qquad\pi_\varphi^c=n\pi_1^c,$$
with $\Delta_n$ from Lemma A$^*$ (§2). Let $\vartheta_1<\dots<\vartheta_{\rho_n}$ be the zeros of $p_n^{m'}$ in $I_n$ and
$\varphi'_j=\frac{(2j+1)\pi}{2m'}$ ($j\in\mathbb Z/2m'$). The data are as follows.
- Balls $B'_{ij}=\{(\theta-\vartheta_i)^2+(\varphi-\varphi'_j)^2/784<r_c^2\}$ (chart ratio $\lambda=28$).
- Tubes $T'^\parallel_{ij}=\{|\theta-\vartheta_i|\le\frac{r_c}2,\ 14r_c\le\varphi-\varphi'_j\le\frac\pi{m'}-14r_c\}$ and
  $T'^\perp_{ij}=\{\frac{r_c}2\le\theta-\vartheta_i\le\vartheta_{i+1}-\vartheta_i-\frac{r_c}2,\ |\varphi-\varphi'_j|\le14r_c\}$.
- Cells $R'_{ij}=[\vartheta_i,\vartheta_{i+1}]\times[\varphi'_j,\varphi'_{j+1}]$ ($1\le i\le\rho_n-1$).

There is $N_0(\eta)<\infty$ such that, for all $n\in28\mathbb N$ with $n\ge N_0(\eta)$, items 1–5 of part (a) hold with
the following substitutions:
- $(Y,P_{\rm band},r_b,\beta_*,\beta_2,\pi_1,n\pi_1,n\pi_1)$ becomes
  $(th,P_{\rm cap},r_c,\beta'_*,\beta_2^c,\pi_1^c,\pi_\theta^c,\pi_\varphi^c)$, and the lower bounds are multiplied by $t$.
  So on $T'^\parallel$, $|\partial_\theta(th)|\ge\frac{t\beta'_*nr_c}{2\pi}$; on $T'^\perp$,
  $|\partial_\varphi(th)|\ge\frac{tm'\beta_2^c}2$; off the tubes and balls, $|th|\ge\frac{t\beta_2^cnr_c}\pi$.
- In item 2 the graphs satisfy $|f|<\frac{r_c}2$, $|f'|<\frac1{28}$ on $T'^\parallel$, and $|f|<14r_c$, $|f'|<28$ on
  $T'^\perp$. In chart units the slope is $<1$ in both cases.
- The perturbation bounds hold on $\Omega_c=[\theta_a-r_c,\ \theta_1-n^{-1/2}+r_c]\times\mathbb S^1$.
- $P_{\rm cap}<0$ at every crossing, so the negative cells of $h$ merge, and every cell $R'_{ij}$ with $h>0$ in its
  interior yields a component $\Gamma_R$: $m'(\rho_n-1)$ components per cap.

The same holds in the southern cap (image under $\theta\mapsto\pi-\theta$). One can take
$N_0(0.01)=N_0(0.005)=1008$ (no smaller $n$ was tried), $N_0(0.002)=2268$, and $N_0(0.001)=6188$. In each case the binding
condition is $\kappa_h\le\frac12$.

**Count** [proved, §6]. $N(g)\ge m(m-1)+2m'(\rho_n-1)^+$, with
$\rho_n\ge\frac n\pi\big(I(\eta)-n^{-1/2}\big)-1-\frac1{4\pi}\log\frac{(1+1/n)^2}q$ and
$I(\eta)=\int_{\theta_a}^{\theta_1}\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta$.

**Proposition C (count)** [proved]. Let $\eta\in(0,\theta_1-\arcsin\mu')$ and $n\in28\mathbb N$ with
$n\ge\max(1008,N_0(\eta))$. Then
$$N(g)\ \ge\ m(m-1)+2m'(\rho_n-1)^+,\qquad
\rho_n\ \ge\ \frac n\pi\big(I(\eta)-n^{-1/2}\big)-1-\frac1{4\pi}\log\frac{(1+1/n)^2}q ,$$
where $I(\eta)=\int_{\theta_a}^{\theta_1}\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta$. Consequently
$$N(g)\ \ge\ n^2\Big(\frac14+\frac{I(\eta)}{14\pi}\Big)-\frac{n^{3/2}}{14\pi}-n\Big(\frac9{14}+\frac1{56\pi}\log\frac{(1+1/n)^2}q\Big).$$

**Theorem 4 (no longer conditional)** [proved]. Let $c_0(\mu):=\frac{2\mu}\pi\int_{\arcsin\mu}^{\theta_1}\sqrt{1-\mu^2/\sin^2\theta}\,d\theta$. Then
$$c_N\ \ge\ \frac14+c_0(\tfrac1{28})=0.2510821\ldots$$
