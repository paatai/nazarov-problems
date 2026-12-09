# Constructor B (second pass) — W001-Q6 (N234): progression of large clusters

Author: Curated by Paata Ivanisvili.

Version 2 (2026-12-09; v1 saved early in the session, v2 = full proofs + numerics). Target: the "simplest open configuration" of the paper `paper/turan-small-sets/main.tex`
(§`sec:open`, §`sec:gap`, l. 926–940): a progression of large clusters
$$P(t)=\sum_{j=0}^{m-1}e^{ijDt}h_j(t),\qquad h_j\in\mathcal E_s\ \text{with frequencies in }[0,\kappa s],\qquad s\asymp m\asymp\sqrt n,$$
with $s\gg\log(1/x)$ and $s/x\ll D\ll e^{Cs}$, $x=|E|$. Notation as in the paper: $\mathcal E_n$, $n=n(P)$ active frequencies, spread
$\Lambda(P)$, $I=[0,1]$, Lemma NT (Turán–Nazarov, constant $A_N$), Theorem A, Lemma W, Lemma PP (Parseval over a period).

## 0. Summary (v2)

**Main result [proved here, unaudited].** The paper's open instance is settled: Problem Q holds for progressions of large clusters
$P=\sum_{j<m}e^{ijDt}h_j$, $h_j\in\mathcal E_s$ with frequencies in $[0,\kappa s]$, $s\asymp m\asymp\sqrt n$, **for every $D>0$** (so in
particular in the whole window $s/x\ll D\ll e^{Cs}$), with $B(x)=O(x^{1/3})$ and $\epsilon_n=O(\sqrt n)$. More generally it holds for dense
progressions of clusters with any cluster size $s=o(n)$ (Corollary Q-prog, §5), and for groups (of size $\le s=o(n)$ and width $\le w$) at
arbitrary positions with inter-group gaps $\ge\gamma\ge C(s+w+1)$ and spread $\Lambda(P)\le\kappa''(n-1)\gamma$ (Theorem G, §6).

**Idea.** The missing step is *not* the global inequality (eq:missing). In the regime $s=o(n)$ a loss $e^{O(s)}$ is affordable, and the
proof of Theorem D can be restructured so that Lemma PP is used on **one** good period only, with the error controlled **locally** by
$\|h'\|\le K\|h\|$, $K=D/(8\pi)$. That this local bound fails on at most $O(s+\Lambda)$ periods, with a constant independent of the number
$m$ of clusters, is a new **vector Lemma W** (Theorem VW, §4), proved by a random Gaussian combination $f_u=\sum_j\bar u_jh_j$ of the
components (Lemma G), Jensen's formula and a Harnack estimate.

> **Theorem P (§5).** Let $P=\sum_{j<m}e^{ijDt}h_j$, $h_j\in\mathcal E_s$ with frequencies in $[0,\Lambda]$, $n=n(P)\ge2$,
> $m-1\le\kappa'(n-1)$, $|E|\le x$. If $D\ge D_1:=128\pi C_V(s+\Lambda+1)$ ($C_V$ absolute), then
> $$\sup_I|P|\le\sqrt8\,m\,(2A_N)^{s-1}\,e^{7.2\,u_1(n-1)}\sup_{I\setminus E}|P|,\qquad u_1=\max\{\sqrt{8x},((16\pi\kappa'+\tfrac18)x)^{1/3}\}\le\tfrac12 .$$
> If $D<D_1$, then $\Lambda(P)\le(m-1)D_1+\Lambda$ and Theorem A applies; for dense clusters ($n\ge c_d\,ms$, $\Lambda=\kappa s$) its rate is $O(x^{1/3})$.

| id | statement | tag |
|---|---|---|
| G | Lemma G (Gaussian comparison) | [proved] + [numerical] |
| VW | vector Lemma W: #periods of length $T=\theta/K$ containing a point with $\|h'\|>K\|h\|$ is $\le C_V(s+\Lambda+1)/\theta$, independent of $m$ | [proved] + [numerical] |
| P | Theorem P | [proved] |
| Q-prog | Problem Q on dense progressions of clusters with $s=o(n)$, all $D$; the open instance $s\asymp m\asymp\sqrt n$ | [proved] |
| G-thm | Theorem G: groups at arbitrary positions (covers the paper's "arbitrary positions with comparable gaps" instance) | [proved] |
| open | what remains: frequency sets with no admissible scale separation (§7) | [conjecture] |

## 1. Why the paper's route needed uniformity in $s$, and why we do not
In the proof of Theorem D one sums Lemma PP over all good periods and compares with $H=\int_I\|h\|^2$; the error
$2T\int\|h'\|\|h\|\le 2TM_0C_2H$ uses the *global* Markov constant $M_0=e^{O(s)}$ (relative to $\sup_I|h_j|$, not to $|h_j(t)|$), and the
good mass must be a fixed fraction of $H$, which (in the paper's words) would follow only if $C_2|I\setminus G|\le\frac12$. Both are
uniformity-in-$s$ requirements.

New structure: (1) *weak concentration* from NT for the largest cluster only: the set where $|h_{j^*}|\ge(2A_N)^{-(s-1)}\max_j\sup_I|h_j|$
has measure $\ge\frac12$; so the good periods carry $\int_G\|h\|^2\ge\frac14(2A_N)^{-2(s-1)}M_*^2$ as soon as the bad periods have total
measure $\le\frac14$ (loss $e^{O(s)}=e^{o(n)}$, no smallness of $x$ needed); (2) pick **one** good period $W$ carrying its share of this mass;
(3) on $W$ use Lemma PP with the **local** bound $\|h'\|\le K\|h\|$ ($K=1/(4T)$), so that $\int_W|P|^2\ge\frac12\int_W\|h\|^2$; (4) Theorem A on $W$.
The only new input is that periods failing (3) are few: **vector Lemma W**.

**The paper's reduction, quoted exactly** (main.tex, "The missing ingredients", l. 935–940): "For a progression of clusters, the proof of
Theorem D reduces Problem Q to the slow vector $h=(h_j)_j$: by Lemma PP and Proposition E, it would suffice to know that
$$\int_{I\setminus G}\|h\|^2\le\frac12\int_I\|h\|^2\qquad\text{(eq:missing)}$$
for the union $G$ of the good periods, together with error terms in Lemma PP that are small compared with $\int_I\|h\|^2$, with constants
independent of the cluster size $s$." The paper adds that (eq:missing) cannot hold uniformly in $s$ in this global form ($h_0\approx t^{s-1}$),
and that "the missing statement is an $L^2$ concentration inequality for the slow vector in which the errors are measured relative to the
local mass of $h$ near a maximum point, uniformly in $s$". For clusters at arbitrary positions it asks for "a complete Turán lemma, with loss
$e^{o(k)}$, for $k$-term sums with $\gamma$-separated frequencies on windows of length $\asymp1/\gamma$".

What we do instead: we give up uniformity in $s$ in the *concentration* step (we pay $(2A_N)^{s-1}=e^{O(s)}$, which is $e^{o(n)}$ when
$s=o(n)$) and we make the *Lemma PP error* local and uniform: it is controlled on every period except $O(s+\Lambda)$ of them, with an
absolute constant independent of $m$ and of $D$ (Theorem VW below). Neither (eq:missing) nor a complete Turán lemma with loss $e^{o(k)}$ is
needed in the regime $s=o(n)$. (For $s\asymp n$, i.e. a bounded number of clusters, Theorem C of the paper applies.)

## 2. Tools from the paper (used as black boxes; all VERIFIED there)
- **NT** (Lemma NT): $p\in\mathcal E_n$, $F\subset J$ measurable: $\sup_J|p|\le(A_N|J|/|F|)^{n-1}\sup_F|p|$, $A_N$ absolute.
- **Theorem A** (C1): $P\in\mathcal E_n$, $n\ge2$, $|E|\le x$, $u=\max\{\sqrt x,(\Lambda(P)x/(n-1))^{1/3}\}\le\frac12$:
  $\sup_I|P|\le e^{7.2u(n-1)}\sup_{I\setminus E}|P|$. By rescaling, on an interval $J$: replace $x$ by $|E\cap J|/|J|$ and $\Lambda(P)$ by $\Lambda(P)|J|$.
- **Lemma F** (factorization): $p\in\mathcal E_{n'}$ with smallest frequency $0$ and spread $\Lambda'$, integer $m_F\ge n'-1$, $W>0$:
  $p(z)=Ce^{\beta z}Q(z)R(z)$, $Q$ a polynomial of degree $N\le m_F+\Lambda'W/\pi$ with all zeros in $\{|\mathrm{Re}\,z|\le W\}$, $R$ zero-free
  there, and (ii) $\Sigma_W\le m_F/W^2+2\Lambda'/(\pi W)$, (iii) $|R'/R(z)|\le|z|\Sigma_W/(1-W'/W)$ for $|\mathrm{Re}\,z|\le W'<W$,
  (iv) $|\mathrm{Re}\,\beta|\le(\pi(m_F+N)\Sigma_W)^{1/2}$, (v) $|\mathrm{Im}\,\beta|\le\Lambda'+\pi(2m_F+N)/(2\eta)+\eta\Sigma_W/(2(1-\eta/W))$, $0<\eta<W$.
- **Corollary K**: with $W=1$, centre $a\in I$, $p(a+z)=Ce^{\beta z}Q(z)R(z)$, $\deg Q\le m_F+\Lambda'/\pi$, and $|(e^{\beta z}R)'/(e^{\beta z}R)|\le
  13.6m_F+3.81\Lambda'$ for real $|z|\le\frac12$.
- **Lemma W**: $Q$ a polynomial of degree $N\ge1$, $K>0$: $\{x\in\mathbb R:|Q'(x)|\ge K|Q(x)|\}$ is a union of at most $N$ compact intervals
  of total length $\le C_WN/K$, $C_W=2\pi(1+C_H)$ absolute.
- **Lemma PP**: $T=2\pi/D$, $W=[a,a+T]$, $P=\sum_je^{ijDt}h_j$: $\big|\int_W|P|^2-\int_W\|h\|^2\big|\le2T\int_W\|h'\|\|h\|$.
- **Lemma onecluster (first part, from NT only)**: $h\in\mathcal E_s$: $\sup_I|h|^2\le C_2\int_I|h|^2$, $C_2=2(2A_N)^{2(s-1)}$.

## 3. Lemma G (Gaussian comparison) [proved]
Let $u=(u_j)_{j<m}$ be i.i.d. standard complex Gaussians ($\mathbb E|u_j|^2=1$). For $a,b\in\mathbb C^m$ put $X=\sum_ja_j\bar u_j$, $Y=\sum_jb_j\bar u_j$.

**Lemma G.** If $\|b\|\ge K\|a\|$ with $K>0$, then $\mathbb P\big(|Y|\ge\tfrac{K}{10}|X|\big)\ge0.98$.

*Proof.* If $a=0$ then $X=0$ and the event is sure. Let $A^2=\mathbb E|X|^2=\|a\|^2$, $B^2=\mathbb E|Y|^2=\|b\|^2\ge K^2A^2$. $(X,Y)$ is a
circularly symmetric complex Gaussian vector, so $Y=\alpha X+V$ with $\alpha\in\mathbb C$ and $V\sim\mathcal{CN}(0,\sigma^2)$ independent of $X$,
$\sigma^2=B^2-|\alpha|^2A^2$. Put $c_0=K/10$.
*Case $\sigma^2\ge B^2/2$.* Given $X$, $V$ has density $\le1/(\pi\sigma^2)$, so $\mathbb P(|\alpha X+V|<c_0|X|\mid X)\le c_0^2|X|^2/\sigma^2\le
K^2|X|^2/(50B^2)\le|X|^2/(50A^2)$; taking expectations, the failure probability is $\le1/50$.
*Case $|\alpha|^2A^2>B^2/2$.* Then $|\alpha|>K/\sqrt2$. Given $V=v$, failure means $|X-\xi|<c|X|$ with $\xi=-v/\alpha$, $c=c_0/|\alpha|<\sqrt2/10$.
Such $X$ lie in the disc of radius $r=c|\xi|/(1-c)$ around $\xi$, on which $|X|\ge|\xi|-r=|\xi|(1-2c)/(1-c)$. The density of $X$ is
$(\pi A^2)^{-1}e^{-|X|^2/A^2}$, so with $t=|\xi|/A$ the conditional failure probability is at most
$\frac{c^2t^2}{(1-c)^2}e^{-\frac{(1-2c)^2}{(1-c)^2}t^2}\le\frac{c^2}{e(1-2c)^2}<0.0144$.
In both cases the failure probability is $\le0.02$. $\square$
(Numerical check: `code_B/lemma_g_mc.py`, §8.)

## 4. Theorem VW (vector Lemma W)
**Setting.** $h=(h_0,\dots,h_{m-1})\not\equiv0$, $h_j\in\mathcal E_s$ with all frequencies in $[0,\Lambda]$ (no other relation between the
frequency sets $\Lambda_j$ of the $h_j$; $m$ arbitrary). For $K>0$ put $T=\theta/K$ with $0<\theta\le\frac14$, and periods
$W_i=[iT,(i+1)T]$, $0\le i<\lfloor1/T\rfloor$. Call $W_i$ **irregular** if $\|h'(\tau)\|>K\|h(\tau)\|$ for some $\tau\in W_i$.

**Theorem VW.** The number of irregular periods is at most $C_V(s+\Lambda+1)/\theta$, $C_V$ absolute (independent of $m$, $K$, $\theta$).

Reduction to scalar sums: for $u$ as in §3 let $f_u=\sum_j\bar u_jh_j$, an entire function, $f_u\not\equiv0$ a.s. For $K'>0$ let
$Z(f_u,K')=\{x\in I:|f_u'(x)|\ge K'|f_u(x)|\}$ (it contains the real zeros of $f_u$ in $I$). If $W_i$ is irregular with witness $\tau$,
Lemma G with $a=h(\tau)$, $b=h'(\tau)$ gives $\mathbb P_u(\tau\in Z(f_u,K/10))\ge0.98$. Summing over irregular periods:
$$\#\{\text{irregular }W_i\}\le\frac1{0.98}\,\mathbb E_u\,\#\{i:W_i\cap Z(f_u,K/10)\ne\emptyset\}.\tag{4.1}$$
Counting fact: a compact interval of length $\ell$ meets at most $\ell/T+2$ periods.

### 4a. Common frequency set [proved]
Assume $\bigcup_j\Lambda_j$ has at most $s$ elements (e.g. $P$ has the product structure $\{jD+\lambda_k\}$). Then each $f_u\in\mathcal E_s$
with frequencies in $[0,\Lambda]$. Fix $u$ with $f_u\not\equiv0$, let $\lambda'$ be its smallest frequency and apply Corollary K to
$e^{-i\lambda't}f_u$ at $a=\frac12$ with $m_F=s-1$: on $I$, $f_u'/f_u=i\lambda'+(\text{a function bounded by }13.6(s-1)+3.81\Lambda)+Q'/Q$, where
$Q$ (shifted) has degree $\le N:=s-1+\Lambda/\pi$. Put $K_0=13.6(s-1)+4.81\Lambda$. If $K/10\ge2K_0$, then
$Z(f_u,K/10)\subset\{|Q'|\ge\frac K{20}|Q|\}$, which by Lemma W is at most $N$ intervals of total length $\le20C_WN/K=20C_W\theta^{-1}NT$.
So the count in (4.1) is $\le(20C_W/\theta+2)N$ for every $u$, and
$$\#\{\text{irregular}\}\le\frac{20C_W/\theta+2}{0.98}\Big(s-1+\frac\Lambda\pi\Big)\qquad(K\ge20K_0).$$
If $K<20K_0$ there are at most $1/T=K/\theta<20K_0/\theta$ periods in all. This proves Theorem VW in case 4a, with no Jensen/Harnack step.

### 4b. Arbitrary frequency sets [proved]
Now $f_u$ may have up to $ms$ frequencies, so Corollary K is not available for $f_u$; we use it only for the $h_j$, through a growth
bound, and replace it for $f_u$ by Jensen's formula and a Harnack estimate, *in expectation over $u$*.

**Step 1 (growth of one cluster).** For $f\in\mathcal E_s$ with frequencies in $[0,\Lambda]$:
$\sup_{|z-\frac12|\le6}|f(z)|\le e^{\gamma_1}\sup_I|f|$, $\gamma_1=39.7(s-1)+73.4\Lambda$.
*Proof.* Let $\lambda'$ be the smallest frequency, $p=e^{-i\lambda't}f$ (spread $\Lambda'\le\Lambda$); $|e^{i\lambda'z}|\le e^{6\Lambda}$ for $|\mathrm{Im}\,z|\le6$.
Apply Lemma F to $p(\frac12+\cdot)$ with $m_F=s-1=:a$, $W=12$, $\eta=1$, and write $b=\Lambda$: $N\le a+3.8197b$, $\Sigma_{12}\le0.006945a+0.05306b$,
$|\mathrm{Re}\,\beta|\le(\pi(2a+3.82b)\cdot0.05306(a+b))^{1/2}\le0.798(a+b)$, $|\mathrm{Im}\,\beta|\le b+\frac\pi2(3a+3.82b)+\frac6{11}\Sigma_{12}\le4.717a+7.029b$.
Let $x_0\in[-\frac12,\frac12]$ maximize $|Q|$ there. For $|\zeta|\le6$: $|e^{\beta(\zeta-x_0)}|\le e^{6.5|\beta|}$; Bernstein–Walsh for $[-\frac12,\frac12]$
gives $|Q(\zeta)|\le(12+\sqrt{145})^N|Q(x_0)|\le25^N|Q(x_0)|$; on the segment $[x_0,\zeta]$ we have $|\mathrm{Re}|\le6=W/2$, so by (iii)
$|R'/R|\le12\Sigma_{12}$ there and $|R(\zeta)/R(x_0)|\le e^{78\Sigma_{12}}$. Hence $|f(\frac12+\zeta)|\le e^{6b+6.5|\beta|+N\log25+78\Sigma_{12}}|p(\frac12+x_0)|$, and
$6b+6.5(5.515a+7.827b)+3.219(a+3.8197b)+78(0.006945a+0.05306b)\le39.7a+73.4b$. $\square$

**Step 2 (growth of the slow vector, independent of $m$).** Let $c\in I$ with $\|h(c)\|=M_h:=\sup_I\|h\|>0$. For $|z-\frac12|\le6$, by Step 1 and
Lemma onecluster, $\|h(z)\|^2\le e^{2\gamma_1}\sum_j\sup_I|h_j|^2\le e^{2\gamma_1}C_2\sum_j\int_I|h_j|^2\le e^{2\gamma_1}C_2M_h^2$. So
$$\sup_{|z-\frac12|\le6}\|h(z)\|\le e^{\Gamma}M_h,\qquad\Gamma:=\gamma_1+(s-1)\log(2A_N)+\tfrac12\log2 .$$
(The $\ell^2$ sum is what removes $m$: $\sum_j\sup|h_j|^2\le C_2\int\|h\|^2$.)

**Step 3 (Gaussian moments).** $f_u(z)\sim\mathcal{CN}(0,\|h(z)\|^2)$, so $\mathbb E|f_u(z)|=\frac{\sqrt\pi}2\|h(z)\|$ and $\mathbb E\log|f_u(c)|=\log M_h-\frac{\gamma_E}2$
($\gamma_E$ Euler's constant). By subharmonicity, $\sup_{|w-c|\le R}|f_u(w)|\le\frac1\pi\int_{|w-c|<R+1}|f_u|\,dA$, so for $R\le4$ (then
$B(c,R+1)\subset B(\frac12,6)$) $\mathbb E\sup_{\bar B(c,R)}|f_u|\le\frac{\sqrt\pi}2(R+1)^2e^\Gamma M_h$ and, by concavity of $\log$,
$\mathbb E\log\sup_{\bar B(c,R)}|f_u|\le\log(\frac{\sqrt\pi}2(R+1)^2)+\Gamma+\log M_h$.

**Step 4 (zeros near $I$).** Let $N_u$ be the number of zeros of $f_u$ in $\bar B(c,2)$ ($\supset I$). Jensen's formula on $|z-c|=4$ gives
$N_u\log2\le\log\sup_{\bar B(c,4)}|f_u|-\log|f_u(c)|$, so
$$\mathbb EN_u\le\frac{\log(25\sqrt\pi/2)+\Gamma+\gamma_E/2}{\log2}\le1.443\,\Gamma+4.89 .$$

**Step 5 (Harnack).** Fix $u$ with $f_u(c)\ne0$. Choose $R_0\in[\frac74,2]$ with no zero on $|z-c|=R_0$ and
$\sum_{|a_k-c|\le2}\log^+\frac1{|R_0-|a_k-c||}\le3.1N_u$ (the average of the left side over $R_0\in[\frac74,2]$ is at most
$4N_u\int_{-1/8}^{1/8}\log\frac1{|y|}\,dy=(1+\log8)N_u\le3.08N_u$, by rearrangement).
Let $Q_u=\prod_{|a_k-c|<R_0}(z-a_k)$ (degree $\le N_u$) and $G_u=f_u/Q_u$, zero-free on $\bar B(c,R_0)$; $v=\log|G_u|$ is harmonic there. On
$|z-c|=R_0$, $v\le\log\sup_{\bar B(c,2)}|f_u|+3.1N_u$, hence $\sup_{B(c,R_0)}v\le$ the same; and $v(c)\ge\log|f_u(c)|-N_u\log2$. The
Harnack gradient bound for the positive harmonic function $\sup v-v$ on $B(c,R_0)$ gives, for $|z-c|\le1$,
$|\nabla v(z)|\le\frac{2R_0}{(R_0-1)^2}(\sup v-v(c))\le6.23(\sup v-v(c))$. Since $|G_u'/G_u|=|\nabla v|$ and $I\subset\bar B(c,1)$:
$$K_0(u):=\sup_I|G_u'/G_u|\le6.23\Big[\log\sup_{\bar B(c,2)}|f_u|-\log|f_u(c)|+3.8N_u\Big],\qquad\mathbb EK_0(u)\le6.23\big[\log(9\sqrt\pi/2)+\Gamma+\tfrac{\gamma_E}2+3.8\,\mathbb EN_u\big]\le41\,\Gamma+132 .$$

**Step 6 (counting).** On $I$, $f_u'/f_u=G_u'/G_u+Q_u'/Q_u$ and the zeros of $f_u$ in $I$ are zeros of $Q_u$. Let $K'=K/10$. If $K_0(u)\le K'/2$,
then $Z(f_u,K')\subset\{|Q_u'|\ge\frac{K'}2|Q_u|\}$, at most $N_u$ intervals of total length $\le2C_WN_u/K'$ (Lemma W; empty if $Q_u\equiv1$), which
meet at most $(20C_W/\theta+2)N_u$ periods. If $K_0(u)>K/20$ we use the trivial count $1/T=K/\theta$, and $\mathbb P(K_0(u)>K/20)\le20\,\mathbb EK_0/K$.
(To avoid measurability questions about the $u$-dependent choice of $R_0$, replace $K_0(u)$ here by the measurable majorant
$\Phi(u)=6.23[\log\sup_{\bar B(c,2)}|f_u|-\log|f_u(c)|+3.8N_u]$ from Step 5; all bounds are unchanged.)
With (4.1):
$$\#\{\text{irregular}\}\le\frac1{0.98}\Big[\big(\tfrac{20C_W}\theta+2\big)(1.443\Gamma+4.89)+\tfrac{20}\theta(41\Gamma+132)\Big].$$
Since $\Gamma=O(s+\Lambda+1)$ with absolute constants, Theorem VW follows. $\square$
For $\theta=\frac14$, $C_W\approx14.75$ (Davis' constant), $A_N=316$: $\Gamma\le46.2(s-1)+73.4\Lambda+0.35$ and the bound is at most
$5.1\cdot10^3\,\Gamma+1.7\cdot10^4$. The constants are poor but absolute; numerically (§8) the true counts are far smaller.

*Remark (polynomial slow vectors; the measure form).* If the $h_j$ are polynomials of degree $\le s-1$ (the limit $\Lambda\to0$, which
contains the paper's example $h_0\approx t^{s-1}$), VW is elementary: $q=\|h'\|^2-K^2\|h\|^2$ is a real polynomial of degree $\le2(s-1)$ on
$\mathbb R$, so $\{\psi>K\}$ has at most $s$ components, and by Lemma G and Fubini
$|\{\psi>K\}|\le\frac1{0.98}\mathbb E_u|\{|f_u'|\ge\frac K{10}|f_u|\}|\le\frac{10C_W(s-1)}{0.98K}$ (Lemma W for the polynomial $f_u$); hence at most
$10C_W(s-1)/(0.98\,\theta')+2s$ periods of length $T$ are irregular ($\theta'=KT$). For general exponential sums the same Fubini argument with Steps 1–6
gives the measure form $|\{t\in I:\|h'\|>K\|h\|\}|\le C(s+\Lambda+1)/K$; the period-count form is what Theorem P needs.

*Remark (why randomization).* For a single scalar sum ($m=1$) Theorem VW is Corollary K + Lemma W. For $m>1$ the zeros of $\|h\|$ need
not exist (the components rarely vanish together), but near-common zeros make $\|h\|$ small and $\|h'\|/\|h\|$ large; a random combination
$f_u$ turns each such near-common zero into a genuine zero nearby with probability bounded below (Lemma G), while Jensen's formula bounds
the expected number of zeros of $f_u$ by $\log$ of the growth of $\|h\|$, which is $O(s+\Lambda)$ by Step 2, independently of $m$.

## 5. Theorem P (progression of clusters) [proved, given §2–§4]
**Setting.** $P(t)=\sum_{j=0}^{m-1}e^{ijDt}h_j(t)$, $D>0$, $h_j\in\mathcal E_s$ with frequencies in $[0,\Lambda]$, $n=n(P)\ge2$,
$m-1\le\kappa'(n-1)$; $E\subset I$ measurable, $|E|\le x$. Let $D_1:=128\pi C_V(s+\Lambda+1)$ ($C_V$ from Theorem VW with $\theta=\frac14$).

**Theorem P.** (a) If $D\ge D_1$ and $u_1:=\max\{\sqrt{8x},((16\pi\kappa'+\frac18)x)^{1/3}\}\le\frac12$, then
$$\sup_I|P|\le\sqrt8\,m\,(2A_N)^{s-1}e^{7.2u_1(n-1)}\sup_{I\setminus E}|P| .$$
(b) If $D<D_1$, then $\Lambda(P)\le(m-1)D_1+\Lambda$, and Theorem A gives $\sup_I|P|\le e^{7.2u_2(n-1)}\sup_{I\setminus E}|P|$ with
$u_2=\max\{\sqrt x,(((m-1)D_1+\Lambda)x/(n-1))^{1/3}\}$, if $u_2\le\frac12$.

*Proof of (a).* $T=2\pi/D\le\frac1{64}$, $K=\frac1{4T}$ (so $\theta=\frac14$), periods $W_i=[iT,(i+1)T]$, $0\le i<\lfloor1/T\rfloor$. The bands
$[jD,jD+\Lambda]$ are disjoint since $D>\Lambda$.
1. *$E$-bad periods*, $|E\cap W_i|>8xT$: fewer than $1/(8T)$ of them, total measure $<\frac18$.
2. *Irregular periods* (some $\tau\in W_i$ with $\|h'(\tau)\|>K\|h(\tau)\|$): by Theorem VW at most $4C_V(s+\Lambda+1)$, total measure
   $\le4C_V(s+\Lambda+1)\cdot2\pi/D\le\frac1{16}$.
3. End piece $[\lfloor1/T\rfloor T,1]$: measure $<T\le\frac1{16}$. So the union $G$ of the good (not $E$-bad, regular) periods has $|I\setminus G|<\frac14$.
4. Let $M_*=\max_j\sup_I|h_j|=\sup_I|h_{j^*}|$ and $\lambda=(2A_N)^{-(s-1)}$. The set $F=\{t\in I:|h_{j^*}(t)|<\lambda M_*\}$ has $|F|\le\frac12$
   (if $s\ge2$ and $|F|>\frac12$, NT on $F$ gives $M_*\le(A_N/|F|)^{s-1}\lambda M_*<M_*$; if $s=1$, $F=\emptyset$). Hence
   $\int_G\|h\|^2\ge\int_{G\setminus F}|h_{j^*}|^2\ge\frac14\lambda^2M_*^2$.
5. $G$ is a union of at most $1/T$ good periods, so some good period $W$ has $\int_W\|h\|^2\ge\frac T4\lambda^2M_*^2$.
6. $W$ is regular: $\|h'\|\le\frac1{4T}\|h\|$ on $W$. Lemma PP: $\int_W|P|^2\ge(1-2T\cdot\frac1{4T})\int_W\|h\|^2=\frac12\int_W\|h\|^2\ge\frac T8\lambda^2M_*^2$,
   so $\sup_W|P|\ge\lambda M_*/\sqrt8$.
7. Theorem A on $W$ (rescaled to $[0,1]$): relative measure of $E\cap W$ is $\le8x$, rescaled spread $\Lambda(P)T\le2\pi(m-1)+2\pi\Lambda/D\le
   2\pi\kappa'(n-1)+\frac1{64}$, so $u_W\le u_1$ and $\sup_W|P|\le e^{7.2u_1(n-1)}\sup_{W\setminus E}|P|$.
8. $\sup_I|P|\le\sum_j\sup_I|h_j|\le mM_*\le\sqrt8\,m\lambda^{-1}\sup_W|P|$. Combine 6–8. $\square$

No Nikolskii constant $C_2$, no Markov constant $M_0$, no lower bound $D\ge e^{O(s)}$ and no upper bound on $s$ in terms of $x$ enter:
the only price is the factor $m(2A_N)^{s-1}$ from step 4 and 8, which is $e^{o(n)}$ when $s=o(n)$.

**Corollary Q-prog (Problem Q for dense progressions of clusters).** Fix $\kappa>0$, $c_d\in(0,1]$ and a nondecreasing $\varphi$ with
$\varphi(n)=o(n)$. Let $\mathcal K$ be the class of pairs $(P,E)$, $P$ as above with some $m,s,D$, $\Lambda=\kappa s$, $n\ge c_d\,ms$
(dense clusters) and $s\le\varphi(n)$. Then for $(P,E)\in\mathcal K$ and $|E|\le x\le x_0(\kappa,c_d)$:
$$\sup_I|P|\le e^{B(x)n+\epsilon_n}\sup_{I\setminus E}|P|,\quad B(x)=7.2\max\{\sqrt{8x},(K_1x)^{1/3}\},\quad\epsilon_n=\log(\sqrt8\,n/c_d)+\varphi(n)\log(2A_N),$$
$K_1=256\pi C_V(2+\kappa)/c_d$. For $x>x_0$ use NT. *Proof.* $m\le n/c_d$ gives $m-1\le(n-1)/c_d$ ($\kappa'=1/c_d$); in case (b),
$(m-1)D_1+\Lambda\le128\pi C_V(2+\kappa)ms\le K_1(n-1)$. Both cases give rate $\le B(x)$. $\square$

**The open instance of the paper.** $s\asymp m\asymp\sqrt n$, $\Lambda=\kappa s$: with $c_1\sqrt n\le s,m\le c_2\sqrt n$ we have
$n\ge ms/c_2^2$ and $s\le c_2\sqrt n$, so Corollary Q-prog applies with $c_d=c_2^{-2}$, $\varphi(n)=c_2\sqrt n$: Problem Q holds for this
configuration **for every $D>0$**, with $B(x)=O(x^{1/3})$ and $\epsilon_n=O(\sqrt n)$. In particular the window $s/x\ll D\ll e^{Cs}$ of
§`sec:open` is covered (case (a) for $D\ge D_1\asymp s$, case (b) below; the two overlap since $D_1\lesssim s/x$).
Note: no condition $s\gg\log(1/x)$ or $s\ll\log(1/x)$ is needed, and nothing depends on the clusters being polynomial-like in case (a).

## 6. Theorem G (groups at arbitrary positions) [proved, given §2–§4]
**Setting.** $P=\sum_{g=1}^ke^{i\omega_gt}h_g(t)$, $h_g\not\equiv0$ in $\mathcal E_s$ with frequencies in $[0,w]$, $\omega_{g+1}-\omega_g\ge\gamma$
(the groups are arbitrary: any internal structure, not necessarily polynomial-like), $n=n(P)\ge2$, $\Lambda(P)\le\kappa''(n-1)\gamma$.

**Theorem G.** If $\gamma\ge\gamma_1:=3840\pi C_V(s+w+1)$ and $u_3:=\max\{\sqrt{8x},(120\pi\kappa''x)^{1/3}\}\le\frac12$, then
$$\sup_I|P|\le2.6\,n\,(2A_N)^{s-1}e^{7.2u_3(n-1)}\sup_{I\setminus E}|P| .$$
*Proof.* Windows of length $T=15\pi/\gamma\le\frac1{16}$, $K=\frac1{16T}$ ($\theta=\frac1{16}$). By Theorem VW (with $\Lambda=w$) at most
$16C_V(s+w+1)$ windows are irregular, total measure $\le\frac1{16}$; $E$-bad windows ($|E\cap W|>8xT$) have measure $<\frac18$; with the end
piece, $|I\setminus G|<\frac14$. Steps 4–5 of Theorem P give a good window $W=[a,a+T]$ with $\int_W\|h\|^2\ge\frac T4\lambda^2M_*^2$.
*Local Montgomery–Vaughan on $W$* (vector form of the paper's proof of Proposition P10): write $P=F+\Delta$ on $W$, $F=\sum_gh_g(a)e^{i\omega_gt}$,
$\delta=h-h(a)$, $\beta=\sup_W\|h'\|$; then $\|\delta(t)\|\le(t-a)\beta$, $\|\delta'\|\le\beta$, and exactly as in the paper (Lemma hilbert (b),(c),
$3\pi/\gamma=T/5$): $\int_W|F|^2\ge0.8T\|h(a)\|^2$, $\int_W|\Delta|^2\le\frac8{15}T^3\beta^2$. On a regular window, Gronwall for $\|h\|^2$ gives
$e^{-K|t-t'|}\le\|h(t)\|/\|h(t')\|\le e^{K|t-t'|}$, so $\beta\le Ke^{1/16}\|h(a)\|\le0.0666\|h(a)\|/T$ and
$\|P\|_{L^2(W)}\ge(\sqrt{0.8}-\sqrt{8/15}\cdot0.0666)\sqrt T\|h(a)\|\ge0.845\sqrt T\|h(a)\|$, while $\int_W\|h\|^2\le e^{1/8}T\|h(a)\|^2$. Hence
$\int_W|P|^2\ge0.63\int_W\|h\|^2$ and $\sup_W|P|\ge0.39\lambda M_*$. Theorem A on $W$: rescaled spread $\Lambda(P)T\le15\pi\kappa''(n-1)$, relative
exceptional measure $\le8x$. Finally $\gamma>w$ makes the bands disjoint, so $k\le n$ and $\sup_I|P|\le kM_*\le nM_*$. $\square$

**Corollary G.** Problem Q holds on every class of pairs $(P,E)$ such that $P$ splits as above with $s\le\varphi(n)=o(n)$, $\Lambda(P)\le\kappa''(n-1)\gamma$
and either $\gamma\ge\gamma_1$ or $\Lambda(P)\le K_2(n-1)$ (Theorem A), with $B(x)=O(x^{1/3})$, $\epsilon_n=O(\varphi(n)+\log n)$. This covers:
(i) the paper's "same configuration with the cluster centres at arbitrary positions with comparable gaps" (large clusters, $\omega_k-\omega_1\le\kappa'(k-1)\gamma$,
dense when $\gamma<\gamma_1$); (ii) hierarchical configurations whose top-level gaps are $\gamma\ge C(s+w+1)$ with $\Lambda(P)\le\kappa''n\gamma$
(groups of unboundedly many small clusters, of size $s=o(n)$); (iii) Proposition P10 and Theorem D of the paper are the case $s\le s_0$
(for fixed $s_0$ they already covered all $D$); Theorems P and G remove the restrictions $s+\Lambda_0\lesssim\log(1/x)$ and $D\ge e^{O(s)}$, i.e.
the dependence on the cluster size enters only through the factor $(2A_N)^{s-1}$ and the threshold $D_1\asymp s+\Lambda$.

## 7. What remains open (precise)
After Theorems P and G, a family of counterexamples to Problem Q must, in addition to (1)–(4) of §`sec:gap`, satisfy: **for no threshold
$\gamma$ with $\Lambda(P_\nu)\le\kappa''(n_\nu-1)\gamma$ do the frequencies split, across gaps $\ge\gamma$, into groups of size $o(n_\nu)$ and width
$\le\gamma/C-s$.** (A bounded number of groups across gaps much larger than $n$ plus the spreads is excluded by Lemma RF, item (2) of
§`sec:gap`; the dense case $\Lambda(P_\nu)\lesssim n_\nu$ by Theorem A.) Examples that are not covered: frequency sets with smoothly varying
gaps and no scale separation, e.g. $\{j(j+1)/2:j<n\}$ (gaps $1,2,\dots,n-1$: any admissible threshold is $\gamma\gtrsim n$, and the frequencies
with $j\lesssim\gamma$ form one group of size $\asymp n$ and width $\gg\gamma$), Cantor-type sets $\{\sum_{i<L}\epsilon_i3^i\}$ (at every level
$\Lambda(P)\gg n\gamma$ or the groups are too wide), and progressions of *sparse* clusters with $\Lambda\gg s$ and $\Lambda<D<C_*\Lambda$ (then
$\Lambda(P)\asymp m\Lambda\gg n$, so Theorem A fails, and $D$ is below the threshold $D_1\asymp s+\Lambda$ of Theorem P; numerically
(N2, `exp_lattice`) the irregular count really is $\asymp\Lambda$, so a constant factor $D\ge C\Lambda$ is needed by this method).
The missing lemma for these is a Turán lemma on windows of length $\asymp1/\gamma$ for sums whose slow parts are *not* slow on that scale;
Theorem VW shows that the slow-vector inequality is not the obstruction.

## 8. Numerics (`code_B/`; all runs at `nice -n 10`, at most 2 processes, `timeout 600`) [numerical]
**N1. Lemma G** (`lemma_g_mc.py`, $2\cdot10^6$ samples per point, grid over $B=\|b\|/K\|a\|\in[1,3]$ and the correlation
$\rho=|\langle b,a\rangle|^2/\|a\|^2\|b\|^2\in[0,1]$): largest empirical failure probability $0.0099$ at $B=1$, $\rho=0$ (exact value
$0.01/1.01$), against the proved bound $0.02$.

**N2. Theorem VW, typical and structured slow vectors** (`vw_count.py`; outputs `vw_poly.txt`, `vw_exp.txt`, `vw_lat.txt`; grid $T/64$;
max over 3 seeds; $m\in\{1,4,16,64,256\}$, $K\in\{100,400\}$, i.e. $400$ or $1600$ periods):
| model | result |
|---|---|
| polynomials with $s-1$ near-common real zeros (`poly_near`), $s=4,8,16$ | count $\approx7.4$–$7.9\,(s+1)$ (about 8–9 periods per near-common zero), **flat in $m$** from 1 to 256 |
| polynomials with independent zeros (`poly_indep`) | count $=7(s+1)$ for $m=1$, decreasing to $0$ as $m$ grows |
| random exponential sums, independent or common frequency sets, $\Lambda\in\{s,5s\}$ | count $\le5$, mostly $0$ |
| $h_j=e^{ib_jt}(e^{i\Lambda t}-1-\delta\epsilon_j)$ (`exp_lattice`, near-common zeros on $2\pi\mathbb Z/\Lambda$), $\Lambda=20,60,200$ | count $\approx1.4(s+\Lambda+1)$, flat in $m$ and in $K$ |
The last row shows that the term $\Lambda$ in Theorem VW is needed (linear growth in $\Lambda$).

**N3. Theorem VW against an optimizer** (`vw_adversarial.py`, output `vw_adv.txt`): hill-climbing over complex roots and scales of
polynomial slow vectors ($K=100$, 400 periods, 3 restarts × 3000 steps) maximizing the number of irregular periods. Best counts:
$s=2$: 9, 9, 9; $s=3$: 19, 19, 19; $s=5$: 43, 41, 34 for $m=1,3,10$. So at most about $11(s-1)$, and **no growth with $m$**; the number of
components of $\{\psi>K\}$ at the optimum is $\le s$, as predicted.

**N4. Mechanism of Theorem P on near-extremal progressions** (`theorem_p_check.py`, outputs `thp_44.txt`, `thp_66.txt`, `thp_88.txt`).
Progressions of $m$ clusters of multiplicity $s$ (closure basis $T_k(2t-1)e^{ijDt}$, i.e. polynomial-like clusters in the limit $\Lambda\to0$),
$x=0.05$; worst-case search by the alternation of `code_A/search.py` (E = top-$x$ superlevel set, SOCP for the coefficients). For the
extremal $P$ found and for random coefficients we computed the irregular periods ($K=D/8\pi$) and the local Parseval ratios
$r_W=\int_W|P|^2/\int_W\|h\|^2$. (The SOCP coefficients can be inaccurate when the problem is ill conditioned; every ratio reported is the exact
ratio of the returned $P$, hence a lower bound for the worst ratio, see N5.)
| $m=s$ | $n$ | $D$ | $s/x$ | worst $R$ found | $T_{n-1}(\frac{1+x}{1-x})$ | irregular / periods (extremal $P$) | $r_W$ on regular periods |
|---|---|---|---|---|---|---|---|
| 4 | 16 | 20 | 80 | 52.3 | 460 | 3/3 | – |
| 4 | 16 | 80 | 80 | 3.09 | 460 | 12/12 | – |
| 4 | 16 | 320 | 80 | 2.42 | 460 | 24/50 | [0.978, 1.023] |
| 4 | 16 | 1280 | 80 | 2.63 | 460 | 23/203 | [0.978, 1.006] |
| 6 | 36 | 30 | 120 | $1.77\cdot10^4$ | $4.1\cdot10^6$ | 4/4 | – |
| 6 | 36 | 120 | 120 | 5.77 | $4.1\cdot10^6$ | 19/19 | – |
| 6 | 36 | 480 | 120 | 7.23 | $4.1\cdot10^6$ | 38/76 | [0.986, 1.013] |
| 8 | 64 | 40 | 160 | 41.9 | $1.4\cdot10^{12}$ | 6/6 | – |
| 8 | 64 | 160 | 160 | 30.7 | $1.4\cdot10^{12}$ | 25/25 | – |
| 8 | 64 | 640 | 160 | 18.3 | $1.4\cdot10^{12}$ | 32/101 | [0.978, 1.022] |
Readings: (1) on every regular period $r_W\in[0.95,1.05]$ (extremal and random $P$), well inside the interval $[\frac12,\frac32]$ given by
Lemma PP and regularity; (2) the extremal slow vectors have about $8$–$9$ irregular periods per near-common zero, as in N2/N3, so the
irregular *measure* becomes small once $D\gg s$, as in Theorem P; (3) in the window $D\ge s/x$ the worst ratios found are tiny
($\log R/(n-1)\approx0.05$–$0.065$) compared with the polynomial value $T_{n-1}$; (4) these sizes ($n\le64$) say nothing about $n\to\infty$ by
themselves; the proof is what covers the limit. Additional rows: $m=s=6$, $D=1920$: $R=6.01$, irregular 25/305 (0.7% of the
$\|h\|^2$ mass), $r_W\in[0.970,1.019]$ on regular periods.

**N5. High-precision re-evaluation** (`verify_ratio.py`, outputs `ver_*.txt`): for the coefficient vectors returned by the solver, $|P|$ was
re-evaluated with 40-digit arithmetic (mpmath) on a grid 4 times finer, with $E$ = top-$x$ superlevel set on that grid. Results:
$m=s=4$, $D=320$: $2.4247\to2.4126$; $m=s=6$, $D=480$: $7.2254\to7.0623$; $m=s=6$, $D=30$ (solver flagged "inaccurate", $\max|c|=2.4\cdot10^4$):
$1.7719\cdot10^4\to1.5342\cdot10^4$. So the reported ratios are reliable to within the grid effect (at most 13%), and remain valid lower
bounds for the worst ratio.

**N6. Expected zeros of the random combination (Step 4), exact formula** (`zeros_expect.py`, output `zeros_expect.txt`). For a Gaussian
analytic function with covariance $\|h(z)\|^2$, $\mathbb EN_u(B(c,r))=\frac1{4\pi}\oint_{|z-c|=r}\partial_n\log\|h\|^2\,ds$ (Edelman–Kostlan + Green),
evaluated at $c=\frac12$, $r=2$ (8192 nodes, max over 3 draws). For random, common-frequency and near-common-zero slow vectors with
$(s,\Lambda)\in\{(1,10),(1,40),(4,4),(4,20),(8,8),(8,40)\}$ and $m=1,\dots,256$: $\mathbb EN_u\approx0.25$–$0.61\,(s+\Lambda)$, **flat in $m$**.
Notably for $s=1$ (each $h_j$ a single exponential, $f_u$ an $m$-term sum, which for worst-case coefficients can have $\approx m$ zeros there) the
expectation saturates at $\approx0.6\Lambda$ ($\Lambda=40$: 9.1, 22.6, 24.7, 25.0 for $m=4,16,64,256$). This is the mechanism of Step 4:
the expected number of zeros is governed by $\log$ of the growth of $\|h\|$, i.e. by $s+\Lambda$, not by the number $ms$ of frequencies of $f_u$.

## 8a. Openness re-check (2026-12-09)
Web searches for work after 2026-12-06 (Turán lemma with exceptional sets of small measure, $B(|E|)\to0$, Nazarov's "variant of Turán's
lemma", Remez inequalities for exponential sums, complete Turán lemma on an interval) found nothing new; the most recent related item is a
modular proof of the measurable Turán–Nazarov inequality (arXiv 2606.24823, June–August 2026), which keeps the factor $(C/|E|)^{n-1}$ and
does not address Problem Q. Local status files (`PROGRESS.md`, `STATE.md`) list Q6/N234 as open (partial results, paper final). Status:
**Problem Q (W001-Q6) remains open in general**; the configurations of §5–§6 are settled here, subject to audit.

## 8b. Guide for auditors (where the new mathematics is)
1. Lemma G (§3): elementary; numerically confirmed (N1).
2. Theorem VW (§4): (4.1) is the only use of randomness; Steps 1–2 (growth, $m$-independence via the $\ell^2$ sum and Lemma onecluster),
   Step 4 (Jensen), Step 5 (Harnack: $|\nabla U|\le\frac{2R}{R^2-r^2}U$ for positive harmonic $U$ on $B(0,R)$, plus Harnack's inequality), Step 6
   (Lemma W for $Q_u$, Markov for the bad event). The constants are not optimized.
3. Theorem P (§5), steps 4–6: the only change from the paper's proof of Theorem D is to use NT for the largest cluster (loss $(2A_N)^{s-1}$),
   select one good period by pigeonhole, and use Lemma PP with the pointwise bound $\|h'\|\le K\|h\|$ on that period.
4. Theorem G (§6): the vector form of the paper's local Montgomery–Vaughan computation (proof of Proposition P10) with $\beta=\sup_W\|h'\|$.

## 9. Claims ledger (v2)
| id | statement | tag |
|---|---|---|
| G | Lemma G (Gaussian comparison, probability $\ge0.98$) | [proved] |
| VW-a | Theorem VW, common frequency set (Cor. K + Lemma W + Lemma G) | [proved] |
| VW-b | Theorem VW, arbitrary frequency sets (growth via Lemma F, Jensen, Harnack, Lemma W, Lemma G) | [proved] |
| P | Theorem P (a) $D\ge D_1\asymp s+\Lambda$, (b) $D<D_1$ via Theorem A | [proved] |
| Q-prog | Problem Q for dense progressions of clusters with $s=o(n)$, all $D$; in particular $s\asymp m\asymp\sqrt n$ | [proved] |
| G-thm | Theorem G and Corollary G (groups at arbitrary positions, $\gamma\ge C(s+w+1)$, $s=o(n)$) | [proved] |
| poly-VW | elementary VW for polynomial slow vectors; measure form of VW (§4 remark) | [proved] |
| N1–N6 | Lemma G Monte Carlo; VW counts flat in $m$ (random, structured, adversarial); linear growth in $\Lambda$ (lattice); local Parseval on regular periods of near-extremal progressions; 40-digit re-evaluation; exact expected zero counts of $f_u$ flat in $m$ | [numerical] |
| open | §7 description of what remains (quadratic frequencies, Cantor-type sets, sparse clusters with $\Lambda<D<C\Lambda$) | [conjecture] |
| fail-1 | the paper's global inequality (eq:missing) uniformly in $s$ | not attempted: false as stated (paper's own example); bypassed |
All [proved] items are by this constructor only and **unaudited**. The proofs use only results of the final paper (NT, Theorem A, Lemma F,
Corollary K, Lemma W, Lemma PP, Lemma hilbert, Lemma onecluster) plus standard facts (Jensen's formula, Harnack, Bernstein–Walsh,
complex Gaussians).

Progress log: v1 (summary, statements, ledger) saved first; v2 adds full proofs of Lemma G, Theorem VW (both cases), Theorem P,
Corollary Q-prog, Theorem G, the numerics N1–N5 and the openness re-check.
