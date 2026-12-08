# Blind reconstruction T4 — level 1 — N089 = P067-Q14 (nodal components of spherical harmonics)

**Role:** blind reconstructor, **level 1** (only the hypotheses and the claim H were used; sources read: `NOTE.md` §§0–3,
`data/pdf/P067.txt`, the arXiv source of Eremenko–Jakobson–Nadirashvili math/0611627 (kept in /tmp), and classical facts on
associated Legendre functions which are re-proved below). No other file of the target folder was opened.

**Claim H.** $c_N:=\limsup_{n\to\infty}n^{-2}\max_{g\in\mathcal H_n}N(g)>\tfrac14$.

**Status of this file:** complete. **Verdict: VALID (level 1)**, $c_N\ge\frac14+0.0010820\ldots$ (certified $\ge0.2510807$); see §11.

---

## 0. Plan / construction found (summary)

Degree $n=4sk$ with $s$ odd (final choice $s=7$, so $n\in28\mathbb N$), $m=n/2=2sk$. With
$\hat P_j(\theta):=P_n^j(\cos\theta)/\max_{[0,\pi]}|P_n^j(\cos\cdot)|$ and $\hat Y^j:=\hat P_j(\theta)\cos(j\varphi)$:
$$ g\;=\;\hat Y^m\;-\;\delta\,\hat Y^n\;+\;\varepsilon\,\hat Y^k ,\qquad \delta\asymp 1/n,\qquad \varepsilon=\tfrac12\,\delta\,\sin^n\theta_B ,$$
where $\theta_B=\pi/6+\eta$ ($\eta>0$ small, fixed).

* **Band** $\theta\in[\theta_B,\pi-\theta_B]$: the grid of $\hat Y^m$ (parallels = zeros of $P_n^m$, $2m$ half-meridians); the
  sectoral term $-\delta\hat Y^n\propto -\sin^n\theta\cos(n\varphi)$ equals $+\delta\sin^n\theta>0$ at every crossing
  (EJN mechanism), and $\varepsilon\hat Y^k$ is too small there to compete. Every negative cell gives a component:
  $\approx n^2/4$.
* **Polar caps** $\theta\in[\theta_a,\theta_b]$ with $\arcsin\frac1{4s}<\theta_a<\theta_b<\theta_*$: here $\hat Y^m$ is
  exponentially small (decay rate $\Phi$ below), smaller than $\varepsilon\approx 2^{-n}$, so the grid of $\varepsilon\hat Y^k$
  dominates; its crossings are resolved by $\hat Y^m-\delta\hat Y^n$, which has a **constant negative sign** at all crossings
  of $\hat Y^k$ because $m/k=2s$ with $s$ odd: $\cos(m\varphi)=-1$, $\cos(n\varphi)=+1$ on $\{\cos k\varphi=0\}$.
  Every positive cell of $\hat Y^k$ in the caps gives an extra component.
* Rate function: $\Phi(\theta)=\int_\theta^{\pi/6}\sqrt{\tfrac1{4\sin^2t}-1}\,dt$; $\theta_*$ solves $\Phi(\theta_*)=\log 2$:
  $\theta_*=0.0970632\ldots$ rad $=5.5613^\circ$.
* Gain: $\dfrac1{2\pi s}\displaystyle\int_{\arcsin(1/4s)}^{\theta_*}\sqrt{1-\frac{1}{16s^2\sin^2t}}\,dt$, maximal over odd
  $s$ at $s=7$: $c_0=0.0010820\ldots$

All analytic input is elementary ODE comparison (Riccati comparison in the forbidden zone, a modified Prüfer transformation
and the monotone energy $Qu^2+u'^2$ in the oscillatory zone); no turning-point (Airy) asymptotics are needed.

---

## 1. Notation and elementary facts

$n\ge2$, $\nu:=n+\tfrac12$. For $0\le j\le n$ let $P_n^j(x):=(1-x^2)^{j/2}P_n^{(j)}(x)$ (no Condon–Shortley sign), $P_n$ the
Legendre polynomial. $P_n^j(\cos\theta)\cos(j\varphi)\in\mathcal H_n$ (classical). $P_n^n(x)=(2n-1)!!\,(1-x^2)^{n/2}$.

**F1 (zeros).** $P_n^{(j)}$ has exactly $n-j$ zeros in $(-1,1)$, all simple, and $P_n^{(j)}(1)>0$. (Rolle applied $j$ times
to the $n$ simple zeros of $P_n$; degree count; positive leading coefficient and no zero in $[1,\infty)$.)
Parity: $P_n^{j}(-x)=(-1)^{n-j}P_n^j(x)$.

For $1\le j\le n$ put, on $(0,\pi)$,
$$u_j(\theta):=\sqrt{\sin\theta}\,P_n^j(\cos\theta),\qquad Q_j(\theta):=\nu^2-\frac{j^2-\frac14}{\sin^2\theta},\qquad
\mu_j:=\frac{\sqrt{j^2-\frac14}}{\nu}\in(0,1),\qquad \theta^t_j:=\arcsin\mu_j\in(0,\tfrac\pi2).$$

**F2 (normal form).** $u_j''+Q_ju_j=0$ on $(0,\pi)$. (For $y''+py'+qy=0$ the substitution $y=u\,e^{-\frac12\int p}$ gives
$u''+(q-\frac{p^2}4-\frac{p'}2)u=0$; with $p=\cot\theta$, $q=n(n+1)-j^2/\sin^2\theta$ one gets
$q-\frac{\cot^2\theta}{4}+\frac1{2\sin^2\theta}=n(n+1)+\frac14-\frac{j^2-1/4}{\sin^2\theta}=Q_j$.)
$Q_j$ is symmetric about $\pi/2$, $Q_j'=2(j^2-\frac14)\cos\theta/\sin^3\theta>0$ on $(0,\pi/2)$, $Q_j<0$ on $(0,\theta^t_j)$,
$Q_j>0$ on $(\theta^t_j,\pi-\theta^t_j)$, $Q_j(\pi/2)=\nu^2-j^2+\frac14\in[1,\nu^2]$. Parity: $u_j(\pi-\theta)=(-1)^{n-j}u_j(\theta)$.
Near $0$: $u_j=\sin^{j+1/2}\theta\,P_n^{(j)}(\cos\theta)$, so $u_j>0$ near $0$ and
$u_j'/u_j=(j+\tfrac12)\cot\theta+O(\theta)$.

Normalisations: $M_j:=\max_{[0,\pi]}|P_n^j(\cos\theta)|$, $\hat P_j(\theta):=P_n^j(\cos\theta)/M_j$,
$\hat Y^j(\theta,\varphi):=\hat P_j(\theta)\cos(j\varphi)$. Note $\hat P_n(\theta)=\sin^n\theta$ exactly.

In the forbidden zone put $s_j(\theta):=\sqrt{-Q_j(\theta)}=\nu\sqrt{\mu_j^2/\sin^2\theta-1}$ $(0<\theta\le\theta^t_j)$, strictly
decreasing, and for $0<\mu\le\frac12$, $0<\theta\le\arcsin\mu$:
$$\Phi_\mu(\theta):=\int_\theta^{\arcsin\mu}\sqrt{\frac{\mu^2}{\sin^2t}-1}\,dt,\qquad \Phi:=\Phi_{1/2},\qquad
\int_\theta^{\theta^t_j}s_j=\nu\,\Phi_{\mu_j}(\theta).$$
$\Phi:(0,\pi/6]\to[0,\infty)$ is a continuous strictly decreasing bijection (integrand positive, $\sim 1/(2t)$ at $0$).

## 2. ODE lemmas (all elementary, proved here)

Fix $1\le j\le n$ and write $u=u_j$, $Q=Q_j$, $s=s_j$, $\theta_t=\theta^t_j$.

**Lemma 1 (forbidden zone: positivity and Riccati decay).** $u>0$ and $u'/u> s$ on $(0,\theta_t)$. Consequently $u$ has no
zero in $(0,\theta_t]\cup[\pi-\theta_t,\pi)$, $P_n^j(\cos\theta)>0$ on $(0,\theta_t]$, and for $0<\theta\le\theta_t$
$$0<\hat P_j(\theta)\le\sqrt{\frac{\sin\theta_t}{\sin\theta}}\;\exp\Big(-\nu\,\Phi_{\mu_j}(\theta)\Big).$$

*Proof.* Where $u>0$, $w:=u'/u$ satisfies $w'=-Q-w^2=s^2-w^2$. By F2, $w-s\ge\big((j+\frac12)\cos\theta-\sqrt{j^2-\frac14}\big)/\sin\theta
+O(\theta)\to+\infty$ as $\theta\downarrow0$. Let $\theta_0:=\sup\{\theta\le\theta_t:\ u>0,\ w>s\text{ on }(0,\theta)\}>0$ and
suppose $\theta_0<\theta_t$. On $(0,\theta_0)$, $w>s>0$, so $u$ increases and $u(\theta_0)>0$; by maximality $w(\theta_0)=s(\theta_0)$,
hence $(w-s)'(\theta_0)\le0$. But $(w-s)'(\theta_0)=s^2-w^2-s'=-s'(\theta_0)>0$. Contradiction; so $\theta_0=\theta_t$.
Integrating $w\ge s$: $u(\theta)\le u(\theta_t)\exp(-\int_\theta^{\theta_t}s)$. Finally $u(\theta_t)=\sqrt{\sin\theta_t}\,P_n^j(\cos\theta_t)
\le\sqrt{\sin\theta_t}\,M_j$ and $\hat P_j(\theta)=u(\theta)/(\sqrt{\sin\theta}M_j)$. The statement near $\pi$ follows by parity. $\square$

**Lemma 2 (energy, amplitude, normalisation).** Let $F:=Qu^2+u'^2$ and, on $(\theta_t,\pi-\theta_t)$, $R:=\sqrt{u^2+u'^2/Q}$.
 (a) $F'=Q'u^2\ge0$ on $(0,\pi/2]$; $(R^2)'=-Q'u'^2/Q^2\le0$ on $(\theta_t,\pi/2]$; $R(\pi-\theta)=R(\theta)$. Hence
     $R(\theta)\ge R(\pi/2)$ on $(\theta_t,\pi-\theta_t)$.
 (b) $\max_{(0,\pi)}|u|\le\frac\pi2\sqrt{F(\pi/2)}=\frac\pi2\sqrt{Q(\pi/2)}\,R(\pi/2)\le\frac\pi2\,\nu\,R(\pi/2)$.
 (c) $M_j\le \max_{[\theta_t,\pi-\theta_t]}|u|\,/\sqrt{\sin\theta_t}\le \frac\pi2\,\nu\,R(\pi/2)/\sqrt{\sin\theta_t}$.

*Proof.* (a) Direct differentiation using $u''=-Qu$; symmetry from F2. (b) On $(0,\theta_t]$: $u>0$ (Lemma 1), $u''=-Qu\ge0$, so
$u'$ is nondecreasing, $u$ increasing, $u(0+)=0$, hence $u\le u(\theta_t)\le\theta_t u'(\theta_t)=\theta_t\sqrt{F(\theta_t)}\le
\theta_t\sqrt{F(\pi/2)}$. On $[\theta_t,\pi/2]$: $Q\ge0$ so $|u'|\le\sqrt F\le\sqrt{F(\pi/2)}$ and
$|u(\theta)|\le u(\theta_t)+(\theta-\theta_t)\sqrt{F(\pi/2)}\le\frac\pi2\sqrt{F(\pi/2)}$. Parity gives $[\pi/2,\pi)$; and
$F(\pi/2)=Q(\pi/2)R(\pi/2)^2$, $Q(\pi/2)\le\nu^2$. (c) Let $\sin^2\theta_P=j^2/(n(n+1))$; then $\theta_P>\theta_t$ because
$j^2/(\nu^2-\frac14)>(j^2-\frac14)/\nu^2$. $P(\theta):=P_n^j(\cos\theta)$ satisfies $(\sin\theta\,P')'=\sin\theta\,(j^2/\sin^2\theta-n(n+1))P$,
$P>0$ near $0$ and $\sin\theta P'\to0$ at $0$; so on $(0,\theta_P]$, $\sin\theta P'$ increases while $P>0$, whence $P'>0$, $P$
increasing and $\max_{[0,\theta_P]}|P|=P(\theta_P)$. On $[\theta_P,\pi-\theta_P]$, $|P|=|u|/\sqrt{\sin\theta}\le
\max_{[\theta_t,\pi-\theta_t]}|u|/\sqrt{\sin\theta_t}$. Parity covers $[\pi-\theta_P,\pi]$. Then use (b). $\square$

**Lemma 3 (modified Prüfer transformation).** On any interval $I\subset(\theta_t,\pi-\theta_t)$ there is a continuous $\psi$ with
$u=R\sin\psi$, $u'=R\sqrt Q\cos\psi$ ($R>0$ never vanishes since $u,u'$ have no common zero) and
$$\psi'=\sqrt Q+\frac{Q'}{4Q}\sin2\psi .$$
If $\sqrt Q>|Q'|/(4Q)$ on $I$, then $\psi$ is strictly increasing on $I$, the zeros of $u$ in $I$ are exactly the points where
$\psi\in\pi\mathbb Z$ (consecutive zeros $\leftrightarrow$ consecutive multiples of $\pi$), $\operatorname{sign}u=\operatorname{sign}\sin\psi$, and
$\psi(\beta)-\psi(\alpha)\ge\int_\alpha^\beta\big(\sqrt Q-|Q'|/(4Q)\big)$ for $\alpha<\beta$ in $I$.
Moreover, for $\theta\in(\theta_t,\pi-\theta_t)$:
$$|\hat P_j(\theta)|\ \ge\ \frac{A_j}{\nu}\,|\sin\psi(\theta)|,\qquad A_j:=\frac2\pi\sqrt{\sin\theta_t}=\frac2\pi\sqrt{\mu_j}. \tag{2.1}$$

*Proof.* $\psi=\arg(u'/\sqrt Q+iu)$; differentiating $\tan\psi=\sqrt Q\,u/u'$ and using $u''=-Qu$ gives
$\psi'=\sqrt Q+\frac{Q'}{2\sqrt Q}\frac{uu'}{u'^2+Qu^2}=\sqrt Q+\frac{Q'}{4Q}\sin2\psi$. The monotonicity statements are then
immediate. For (2.1): $|P_n^j(\cos\theta)|=|u|/\sqrt{\sin\theta}\ge|u|=R(\theta)|\sin\psi|\ge R(\pi/2)|\sin\psi|$ by Lemma 2(a),
and divide by Lemma 2(c). $\square$

**Lemma 4 (Sturm bound).** If $Q\le q^2$ on an interval $J$ ($q>0$), consecutive zeros of $u$ in $J$ are at distance $\ge\pi/q$,
so $u$ has at most $1+|J|q/\pi$ zeros in $J$. (Sturm comparison with $\sin(q(\theta-\alpha))$.) $\square$

**Lemma 5 (rate comparison).** For $0<\mu<\frac12$ and $0<\theta\le\arcsin\mu$,
$$\Phi_\mu(\theta)\ \ge\ \Phi(\theta)-\sqrt{1-4\mu^2}\,\Big[\frac{\pi/6-\arcsin\mu}{2\mu}+\frac12\log\frac{\tan(\pi/12)}{\tan(\theta/2)}\Big].$$
*Proof.* With $a=\frac1{4\sin^2t}-1$, $b=\frac{1/4-\mu^2}{\sin^2t}$ one has $\frac{\mu^2}{\sin^2t}-1=a-b\ge0$ on $[\theta,\arcsin\mu]$ and
$\sqrt{a-b}\ge\sqrt a-\sqrt b$. Integrate; use $\sqrt a\le\sqrt{1-4\mu^2}/(2\mu)$ on $[\arcsin\mu,\pi/6]$ and
$\int_\theta^{\pi/6}dt/\sin t=\log(\tan\frac\pi{12}/\tan\frac\theta2)$. $\square$

For $j=m=n/2$: $1-4\mu_m^2=(n+\frac54)/\nu^2\le 2/n$, $\tfrac12-\mu_m\le(1-4\mu_m^2)/2\le1/n$, and
$\frac\pi6-\theta^t_m\le\frac2{\sqrt3}(\tfrac12-\mu_m)\le\frac{1.16}{n}$. Hence, for fixed $\theta\in(0,\pi/6)$,
$$\nu\,\Phi_{\mu_m}(\theta)\ \ge\ \nu\,\Phi(\theta)-\nu E_n(\theta),\qquad E_n(\theta):=\sqrt{2/n}\,\Big[\frac{\pi}{3}+\tfrac12\log\frac{\tan(\pi/12)}{\tan(\theta/2)}\Big]=O(n^{-1/2}), \tag{2.2}$$
using $\frac{\pi/6-\arcsin\mu_m}{2\mu_m}\le\frac{\pi/6}{2\cdot(1/4)}=\frac\pi3$ (valid since $\mu_m\ge\frac14$ for $n\ge2$).

## 3. Counting lemma and octagon loops

**Lemma 6 (counting).** Let $g:\mathbb S^2\to\mathbb R$ be continuous and $D_1,\dots,D_N\subset\mathbb S^2$ closed Jordan disks
with pairwise disjoint interiors. Suppose that for each $i$, $g$ has a constant sign $\sigma_i\in\{\pm1\}$ on $\partial D_i$
(in particular $g\ne0$ there) and $\sigma_ig(x_i)<0$ for some $x_i\in D_i$. Then $Z(g)$ has at least $N$ connected components.

*Proof.* $g$ changes sign on the connected set $D_i$, so $Z(g)\cap D_i\neq\emptyset$; as $Z(g)\cap\partial D_i=\emptyset$, a component $K$
of $Z(g)$ meeting $\mathrm{int}D_i$ is a connected subset of $(\mathrm{int}D_i)\sqcup(\mathbb S^2\setminus D_i)$ meeting the first
set, hence $K\subset\mathrm{int}D_i$. Disjoint interiors give distinct components. $\square$

(No non-degeneracy of $g$ is needed; $N(g)$ counts components of $Z(g)$ whatever its singularities.)

**Octagons.** Let $\Psi:I\to J$ be an increasing diffeomorphism ($I\subset(0,\pi)$ a closed $\theta$-interval) and use coordinates
$(\psi,\varphi)\in J\times\mathbb R/2\pi\mathbb Z$, $\psi=\Psi(\theta)$, on the zone $\{\theta\in I\}$. Let $p\ge2$ be an integer,
$\varphi_l:=(\frac\pi2+\pi l)/p$ ($l\in\mathbb Z/2p$), the zeros of $\cos(p\varphi)$, and $0<b\le\frac{\pi}{8p}$. For a *cell*
$C=[i\pi,(i+1)\pi]\times[\varphi_l,\varphi_{l+1}]$ with $[i\pi-\frac\pi4,(i+1)\pi+\frac\pi4]\subset J$ define the octagon $O(C)$ with
consecutive vertices
$$(i\pi-\tfrac\pi4,\varphi_l+b),\ (i\pi-\tfrac\pi4,\varphi_{l+1}-b),\ (i\pi+\tfrac\pi4,\varphi_{l+1}+b),\ ((i+1)\pi-\tfrac\pi4,\varphi_{l+1}+b),$$
$$((i+1)\pi+\tfrac\pi4,\varphi_{l+1}-b),\ ((i+1)\pi+\tfrac\pi4,\varphi_l+b),\ ((i+1)\pi-\tfrac\pi4,\varphi_l-b),\ (i\pi+\tfrac\pi4,\varphi_l-b).$$
It is the rectangle $[i\pi-\frac\pi4,(i+1)\pi+\frac\pi4]\times[\varphi_l-b,\varphi_{l+1}+b]$ with its four corners cut off by the four
*diagonal edges*, each of which passes through a corner of $C$, e.g. $t\mapsto(i\pi+t\frac\pi4,\ \varphi_{l+1}+tb)$, $t\in[-1,1]$;
the other four edges are the *straight edges*. Write $\mathrm{sgn}(C):=\mathrm{sign}\big(\sin\psi\cos p\varphi\big)$ on $\mathrm{int}\,C$
($=(-1)^{i+l+1}$). Elementary facts (with $f(\psi,\varphi):=\sin\psi\cos p\varphi$):

 (O1) $O(C)$ is a convex octagon (needs $2b<\pi/p$), so its image on $\mathbb S^2$ is a Jordan curve bounding a closed disk $D(C)$
      (the image of the convex region; the $\varphi$-width is $<2\pi$).
 (O2) On the straight edges: $|\sin\psi|\ge\sin\frac\pi4$, $|\cos p\varphi|\ge\sin(pb)$, and $\mathrm{sign}f=-\mathrm{sgn}(C)$
      (they lie in the four edge-neighbours of $C$).
 (O3) On a diagonal edge, $f=\pm\sin(t\frac\pi4)\sin(ptb)$ up to a fixed sign: $f$ vanishes only at the corner ($t=0$) and has the
      sign $-\mathrm{sgn}(C)$ elsewhere on the edge. (E.g. at the corner $(i\pi,\varphi_{l+1})$:
      $\sin(i\pi+t\frac\pi4)\cos(p\varphi_{l+1}+ptb)=-(-1)^i\sin(p\varphi_{l+1})\sin(t\frac\pi4)\sin(ptb)$, and
      $\sin(t\frac\pi4)\sin(ptb)>0$ for $0<|t|\le1$ because $|ptb|\le\frac\pi8$.)
 (O4) The centre $(i\pi+\frac\pi2,\frac{\varphi_l+\varphi_{l+1}}2)\in C$ has $|f|=1$, $\mathrm{sign}f=\mathrm{sgn}(C)$.
 (O5) If $C\ne C'$ have the same sign, $\mathrm{int}D(C)\cap\mathrm{int}D(C')=\emptyset$: if the row indices differ by $\ge2$ the
      $\psi$-ranges are disjoint; if the column indices differ by $\ge2$ (cyclically) the $\varphi$-ranges are disjoint ($2b<\pi/p$);
      otherwise $C,C'$ are diagonal neighbours, the two enclosing rectangles meet only in the box
      $[i\pi-\frac\pi4,i\pi+\frac\pi4]\times[\varphi_{l+1}-b,\varphi_{l+1}+b]$ around the common corner, and **both** octagons contain the
      same diagonal edge through that corner, which cuts the box into two triangles, one in each octagon.
 (O6) All of $O(C)$ (and $D(C)$) lies in $\{\psi\in[i\pi-\frac\pi4,(i+1)\pi+\frac\pi4]\}$, and the diagonal edges lie in
      $\{|\varphi-\varphi_{l}|\le b\}\cup\{|\varphi-\varphi_{l+1}|\le b\}$.

## 4. The construction

Fix an **odd** integer $s\ge3$ and parameters
$$\eta\in(0,\tfrac\pi3),\qquad \theta_B:=\tfrac\pi6+\eta,\qquad \arcsin\tfrac1{4s}<\theta_a<\theta_b<\theta_*(\eta),$$
where $\theta_*(\eta)\in(0,\pi/6)$ is defined by $\Phi(\theta_*(\eta))=\log\frac1{\sin\theta_B}$ (well defined since
$0<\log\frac1{\sin\theta_B}<\log2$; we need $\theta_*(\eta)>\arcsin\frac1{4s}$, true for $s=7$, see §8).
Let $n=4sk$ ($k\ge1$), $m:=n/2=2sk$ (even), $\kappa:=\frac1{4s}$, and
$$\delta:=\frac{c_\delta}{\nu},\quad c_\delta:=\frac{A_m}{4}\sin\tfrac\pi4\sin\tfrac\pi8,\qquad
\varepsilon:=\frac\delta2\,\sin^n\theta_B,\qquad
\boxed{\,g:=\hat Y^m-\delta\,\hat Y^n+\varepsilon\,\hat Y^k\,}\in\mathcal H_n .$$
Key trigonometric identities (all from $m=2sk$, $n=2m$, $s$ odd):
 * at the zeros $\varphi_l=(\frac\pi2+\pi l)/m$ of $\cos m\varphi$: $\cos(n\varphi_l)=\cos(\pi+2\pi l)=-1$;
 * at the zeros $\varphi^B_l=(\frac\pi2+\pi l)/k$ of $\cos k\varphi$: $m\varphi^B_l=s\pi+2s\pi l$, so $\cos(m\varphi^B_l)=(-1)^s=-1$,
   $\sin(m\varphi^B_l)=0$, and $n\varphi^B_l\in2\pi\mathbb Z$, so $\cos(n\varphi^B_l)=1$.
Parities ($n$, $m$ even): $\hat P_m(\pi-\theta)=\hat P_m(\theta)$, $\hat P_n(\pi-\theta)=\hat P_n(\theta)$,
$\hat P_k(\pi-\theta)=(-1)^k\hat P_k(\theta)$.

Size conditions used below (verified for all large $n$ in §7):
 * **(V1)** $\sqrt{Q_m}>|Q_m'|/(4Q_m)$ on $I_B:=[\theta_B,\pi-\theta_B]$;
 * **(V4)** $\sqrt{Q_k}>|Q_k'|/(4Q_k)$ on $I_a:=[\theta_a,\theta_b]$ (note $\sin\theta_a>\kappa>\mu_k$, so $I_a\subset(\theta^t_k,\pi/2)$);
 * **(V5)** $\theta_b<\theta^t_m$;
 * **(V6)** $\hat P_m(\theta)+\delta\sin^n\theta<\varepsilon A_k\tau_s/\nu$ for all $\theta\in I_a$, where
   $\tau_s:=\sin\frac\pi4\,\sin\frac{\pi}{16s}$.

## 5. Band components ($\approx n^2/4$)

Assume (V1). By Lemma 3, $\psi_m$ is an increasing diffeomorphism of $I_B$ onto its image; use the octagons of §3 with
$\Psi=\psi_m$, $p=m$, $b=\frac\pi{8m}$. By Lemma 3, on $I_B\times\mathbb S^1$:
$\operatorname{sign}\hat Y^m=\operatorname{sign}f$ and $|\hat Y^m|\ge\frac{A_m}\nu|f|$, $f=\sin\psi_m\cos m\varphi$. Always $|\hat Y^n|\le1$,
$|\hat Y^k|\le1$.

**Claim 5.1.** For every cell $C$ with $\operatorname{sgn}(C)=-1$ whose octagon lies in $\psi_m(I_B)$: $g>0$ on $O(C)$ and $g<0$ at the
centre of $C$.

*Proof.* Straight edges (O2): $\hat Y^m\ge\frac{A_m}\nu\sin\frac\pi4\sin\frac\pi8=4\delta$, while $|\delta\hat Y^n+\varepsilon\hat Y^k|\le\delta+\varepsilon<2\delta$.
Diagonal edges: $\hat Y^m\ge0$ (O3); by (O6) $|\varphi-\varphi_l|\le b$ for the crossing longitude $\varphi_l$ of that edge, so
$\cos n\varphi=\cos(n\varphi_l+2m(\varphi-\varphi_l))=-\cos(2m(\varphi-\varphi_l))\le-\cos\frac\pi4$, hence
$-\delta\hat Y^n=-\delta\sin^n\theta\cos n\varphi\ge\delta\sin^n\theta_B/\sqrt2$ (as $\sin\theta\ge\sin\theta_B$ on $I_B$), and
$|\varepsilon\hat Y^k|\le\varepsilon=\frac12\delta\sin^n\theta_B$; so $g\ge(\frac1{\sqrt2}-\frac12)\delta\sin^n\theta_B>0$.
Centre (O4): $\hat Y^m\le-A_m/\nu<-4\delta$, so $g<-4\delta+2\delta<0$. $\square$

**Count.** By F1 and Lemma 1 (with parity), $u_m$ has exactly $n-m$ zeros, all in $(\theta^t_m,\pi-\theta^t_m)$. Let $Z_e$ be the
number of zeros in $(\theta^t_m,\theta_B)$ (by parity the same number lies in $(\pi-\theta_B,\pi-\theta^t_m)$). By Lemma 4 with
$q^2=Q_m(\theta_B)\ge Q_m$ on $(\theta^t_m,\theta_B)$:
$$Z_e\le1+\frac{(\theta_B-\theta^t_m)\sqrt{Q_m(\theta_B)}}{\pi}. \tag{5.1}$$
At least $n-m-2Z_e$ zeros lie in $I_B$, at consecutive values $J_0\pi<\dots<J_1\pi$ of $\psi_m$; every row $i$ with
$J_0+1\le i\le J_1-2$ has $[i\pi-\frac\pi4,(i+1)\pi+\frac\pi4]\subset\psi_m(I_B)$. Each row contains $2m$ cells of alternating sign,
$m$ of them negative. With Lemma 6 and (O5):
$$\#\{\text{band disks}\}\ \ge\ m\,(n-m-2Z_e-3). \tag{5.2}$$

## 6. Cap components (the gain)

Assume (V4), (V5), (V6). On $I_a$ use $\Psi=\psi_k$ (increasing by Lemma 3), $p=k$, $b'=\frac{\pi}{8m}$ ($\le\frac\pi{8k}$),
so $kb'=\frac{\pi}{16s}$. Again $\operatorname{sign}\hat Y^k=\operatorname{sign}(\sin\psi_k\cos k\varphi)$ and
$|\hat Y^k|\ge\frac{A_k}\nu|\sin\psi_k\cos k\varphi|$ (Lemma 3). Put $G:=\hat Y^m-\delta\hat Y^n$, so $g=\varepsilon\hat Y^k+G$.

**Claim 6.1 (resolution sign in the cap).** On every diagonal edge of every cap octagon, $G<0$.
*Proof.* There $|\varphi-\varphi^B_l|\le b'$ for a zero $\varphi^B_l$ of $\cos k\varphi$. By §4,
$\cos m\varphi=-\cos(m(\varphi-\varphi^B_l))\le-\cos\frac\pi8$ and $\cos n\varphi=\cos(n(\varphi-\varphi^B_l))\ge\cos\frac\pi4$.
By (V5) and Lemma 1, $\hat P_m(\theta)>0$ on $I_a$. Hence $G=\hat P_m\cos m\varphi-\delta\sin^n\theta\cos n\varphi<0$.
(Here $s$ odd is used; no lower bound on $\hat P_m$ is needed.) $\square$

**Claim 6.2.** For every cell $C$ (w.r.t. $\psi_k$, $p=k$) with $\operatorname{sgn}(C)=+1$ whose octagon lies in $\psi_k(I_a)$: $g<0$ on $O(C)$,
$g>0$ at the centre.
*Proof.* Diagonal edges: $\varepsilon\hat Y^k\le0$ (O3) and $G<0$ (Claim 6.1). Straight edges (O2):
$\varepsilon\hat Y^k\le-\varepsilon\frac{A_k}\nu\sin\frac\pi4\sin(kb')=-\varepsilon A_k\tau_s/\nu$ and
$|G|\le\hat P_m(\theta)+\delta\sin^n\theta<\varepsilon A_k\tau_s/\nu$ by (V6). Centre (O4): $\varepsilon\hat Y^k\ge\varepsilon A_k/\nu>|G|$. $\square$

**South cap.** Let $\rho(\theta,\varphi)=(\pi-\theta,\varphi)$. Then $G\circ\rho=G$ and $\hat Y^k\circ\rho=(-1)^k\hat Y^k$; in the
coordinates $(\psi_k(\pi-\theta),\varphi)$ on $\rho(I_a)$ every step above is unchanged (only absolute values of $\hat P_k$, the sign
rule $\operatorname{sign}\hat Y^k=\pm\operatorname{sign}(\sin\psi_k\cos k\varphi)$ with a fixed global sign, and the $\rho$-invariant
function $G$ enter). So each row of the south cap also contributes $k$ disks (its cells on which $\hat Y^k>0$).

**Count.** The rows $i$ with $[i\pi-\frac\pi4,(i+1)\pi+\frac\pi4]\subset\psi_k(I_a)$ are the integers in
$[\frac{\psi_k(\theta_a)}\pi+\frac14,\frac{\psi_k(\theta_b)}\pi-\frac54]$, at least $\Psi_k/\pi-3$ of them, where by Lemma 3 and
$Q_k'>0$ on $I_a$:
$$\Psi_k:=\psi_k(\theta_b)-\psi_k(\theta_a)\ \ge\ \int_{\theta_a}^{\theta_b}\sqrt{Q_k}\;-\;\frac14\log\frac{Q_k(\theta_b)}{Q_k(\theta_a)} .$$
Each row has $2k$ cells, $k$ positive; two caps:
$$\#\{\text{cap disks}\}\ \ge\ 2k\,(\Psi_k/\pi-3). \tag{6.1}$$
Band disks lie in $\{\theta\in I_B\}$, cap disks in $\{\theta\in I_a\cup(\pi-I_a)\}$, and $\theta_b<\pi/6<\theta_B$; within each family
interiors are disjoint by (O5). Lemma 6 gives
$$N(g)\ \ge\ m(n-m-2Z_e-3)+2k(\Psi_k/\pi-3). \tag{6.2}$$

## 7. The size conditions hold for all large $n$

Put $\gamma=\gamma(\eta):=\sqrt{1-\frac1{4\sin^2\theta_B}}>0$ and $\gamma_a:=\sqrt{1-\kappa^2/\sin^2\theta_a}>0$. Note $\mu_m<\frac12$,
$\mu_k<k/\nu<\kappa$, $\mu_m\ge\frac14$, $\mu_k\ge\frac{\sqrt3}{2}\cdot\frac{1}{5s}$ for $n\ge2$; hence $A_m\ge\frac1\pi$,
$A_k\ge\frac2\pi(\frac{\sqrt3}{10s})^{1/2}$ and $c_\delta\ge\frac{1}{4\pi}\sin\frac\pi4\sin\frac\pi8$: all bounded below independently of $n$.

* (V1): on $I_B$, $Q_m\ge Q_m(\theta_B)=\nu^2(1-\mu_m^2/\sin^2\theta_B)\ge\nu^2\gamma^2$ and
  $|Q_m'|\le2\nu^2\mu_m^2/\sin^3\theta_B\le4\nu^2$, so $|Q_m'|/(4Q_m)\le\gamma^{-2}<\nu\gamma\le\sqrt{Q_m}$ once $\nu>\gamma^{-3}$.
* (V4): on $I_a$, $Q_k\ge\nu^2\gamma_a^2$, $|Q_k'|\le2\nu^2\kappa^2/\sin^3\theta_a$; holds once $\nu\gamma_a^3>\kappa^2/(2\sin^3\theta_a)$.
* (V5): $\theta^t_m\ge\frac\pi6-\frac{1.16}n>\theta_b$ once $n>1.16/(\frac\pi6-\theta_b)$.
* (V6): the right side equals $\varepsilon A_k\tau_s/\nu=c_\delta A_k\tau_s\sin^n\theta_B/(2\nu^2)$. It suffices that each term on the
  left is $<c_\delta A_k\tau_s\sin^n\theta_B/(4\nu^2)$.
  - $\delta\sin^n\theta\le\frac{c_\delta}\nu\sin^n\theta_b$ on $I_a$: suffices $(\sin\theta_b/\sin\theta_B)^n<A_k\tau_s/(4\nu)$ — true for
    large $n$ (geometric decay against $1/\nu$).
  - By Lemma 1, monotonicity of $\Phi_\mu$ and (2.2), for $\theta\in I_a$:
    $\hat P_m(\theta)\le(2\sin\theta_a)^{-1/2}\exp(-\nu\Phi_{\mu_m}(\theta_b))\le(2\sin\theta_a)^{-1/2}\exp\big(-\nu(\Phi(\theta_b)-E_n(\theta_b))\big)$.
    Let $\Delta:=\Phi(\theta_b)-\log\frac1{\sin\theta_B}>0$ (because $\theta_b<\theta_*(\eta)$ and $\Phi$ is strictly decreasing).
    Since $\nu\ge n$, once $E_n(\theta_b)<\Delta$ it suffices that
    $$n\,\big(\Delta-E_n(\theta_b)\big)\ >\ \log\frac{4\nu^2}{c_\delta A_k\tau_s\sqrt{2\sin\theta_a}} ,$$
    whose left side grows linearly and right side logarithmically. $\square$

So there is an explicit $n_0=n_0(s,\eta,\theta_a,\theta_b)$ with (V1),(V4),(V5),(V6) for all $n\ge n_0$, $n\in4s\mathbb N$.

## 8. Counting, the limit, and the constant

From (5.1): $\theta_B-\theta^t_m\le\eta+\frac{1.16}n$ and $Q_m(\theta_B)=\nu^2\big(\gamma^2+\frac{1/4-\mu_m^2}{\sin^2\theta_B}\big)\le\nu^2(\gamma^2+\frac2n)$, so
$$m(2Z_e+3)\le\tfrac52n+\frac{n\nu}{\pi}\Big(\eta+\frac{1.16}{n}\Big)\sqrt{\gamma^2+\tfrac2n}.$$
In (6.2), $\sqrt{Q_k(t)}=\nu\sqrt{1-\mu_k^2/\sin^2t}\ge\nu\sqrt{1-\kappa^2/\sin^2t}$, $Q_k(\theta_b)/Q_k(\theta_a)\le\gamma_a^{-2}$ and
$2k\nu=n(n+\frac12)/(2s)\ge n^2/(2s)$. With $I_\kappa(\alpha,\beta):=\int_\alpha^\beta\sqrt{1-\kappa^2/\sin^2t}\,dt$ and $m(n-m)=n^2/4$:
$$\boxed{N(g)\ \ge\ \frac{n^2}4+\frac{n^2}{2\pi s}I_\kappa(\theta_a,\theta_b)-\frac{n^2}{\pi}\Big(1+\frac1{2n}\Big)\Big(\eta+\frac{1.16}n\Big)\sqrt{\gamma^2+\tfrac2n}
-\tfrac52n-\frac{k}{\pi}\log\frac1{\gamma_a}-6k\qquad(n\ge n_0,\ n\in4s\mathbb N).} \tag{8.1}$$
Hence $\liminf_{n\in4s\mathbb N}n^{-2}\max_{\mathcal H_n}N\ \ge\ \frac14+\frac{1}{2\pi s}I_\kappa(\theta_a,\theta_b)-\frac{\eta\,\gamma(\eta)}{\pi}$
for every admissible $(\eta,\theta_a,\theta_b)$. Letting $\theta_a\downarrow\arcsin\kappa$, $\theta_b\uparrow\theta_*(\eta)$ and then
$\eta\downarrow0$ ($\theta_*(\eta)\to\theta_*:=\Phi^{-1}(\log2)$ by continuity, $\gamma(\eta)\to0$):

**Theorem.** For every odd $s\ge3$ with $\arcsin\frac1{4s}<\theta_*$,
$$c_N\ \ge\ \frac14+c_0(s),\qquad c_0(s):=\frac1{2\pi s}\int_{\arcsin(1/4s)}^{\theta_*}\sqrt{1-\frac{1}{16s^2\sin^2t}}\;dt ,\qquad
\Phi(\theta_*)=\log2 .$$
Numerically (adaptive quadrature, `code_blind_T4_L1/constants.py`): $\theta_*=0.0970632485\ldots$ ($5.5613^\circ$),
$c_0(3)=0.000257$, $c_0(5)=0.001008$, $\mathbf{c_0(7)=0.0010820723}$, $c_0(9)=0.001015$, $c_0(11)=0.000926$. So
$$c_N\ \ge\ 0.2510820\ldots\qquad(\text{construction with } s=7,\ n\in28\mathbb N,\ k=n/28,\ m=n/2).$$
A concrete instance: $s=7$, $\eta=10^{-3}$, $\theta_a=\arcsin\frac1{28}+0.002$, $\theta_b=\theta_*(\eta)-0.001$ gives
$c(\text{params})=0.0010396$, and a scan of the explicit sufficient conditions (V1),(V4),(V5),(V6) and of the right side of (8.1)
shows $N(g)\ge(\frac14+0.001)\,n^2$ already for $n\approx7\cdot10^4$ (first passing point of a coarse scan: $n=70028$).

**Certified value of the constant** (`code_blind_T4_L1/constants_rig.py`, 40-digit arithmetic, $2\cdot10^4$-point one-sided
Riemann sums; the integrand of $\Phi$ is decreasing on $(0,\pi/6]$, so right-endpoint sums are lower bounds, left-endpoint sums
upper bounds; the integrand of $I_\kappa$ is increasing on $[\arcsin\kappa,\pi/2]$, so left-endpoint sums are lower bounds):
$\Phi(0.0970)\ge0.6934134>\log2=0.6931472$ and $\Phi(0.0972)\le0.6925094<\log2$, so $0.0970<\theta_*<0.0972$.
Since $\theta_*(\eta)$ increases with $\eta$, $\theta_b=0.0970$ is admissible for every $\eta>0$; and
$I_{1/28}(\arcsin\frac1{28},0.0970)\ge0.04753180$. Letting $\theta_a\downarrow\arcsin\frac1{28}$, $\eta\downarrow0$ in §8:
$$c_N\ \ge\ \tfrac14+\frac{0.04753180}{14\pi}\ \ge\ \tfrac14+0.0010807\ =\ 0.2510807\qquad(\text{rigorous}).$$

## 9. Numerical evidence (not used in the proof)

(a) *The two analytic bounds that carry the argument* (`check_lemmas.py`, floating point, $n=280,1120$, $j=m,k$): the Lemma 1
cap bound holds with slack $\ge0.39$ in $\log$; the amplitude bound (2.1) holds at every local maximum of $|\hat P_j|$ in the
oscillatory zone with ratio $|\hat P_j|/(A_j/\nu)\ge240$ (so (2.1) is lossy by a factor $\asymp\nu$, which is harmless: all
thresholds are $\propto1/\nu$ and only $\log\nu$ enters (V6)).

(b) *Octagon criterion evaluated with the actual function values* (`certify.py`: exact zeros of $P_n^m$, $P_n^k$ by bisection on a
log-scaled recurrence validated against a library implementation to $5\cdot10^{-14}$; same $\delta$, $\varepsilon=\frac12\delta\sin^n\theta_{\rm top}$ with
$\theta_{\rm top}$ the top quarter-point of the first certified band row; row-wise sufficient conditions as in Claims 5.1/6.2;
floating point, **not** a proof). $N_{\rm cert}$ = (band rows)$\cdot m$ + (cap rows per cap)$\cdot2k$; EJN count $m(m+1)$:

| $n$ | $k$ | band rows | cap rows per cap | $N_{\rm cert}$ | $N_{\rm cert}-m(m+1)$ | $(N_{\rm cert}-n^2/4)/n^2$ |
|---|---|---|---|---|---|---|
| 280 | 10 | 137 | 3 | 19 240 | −500 | −0.00459 |
| 560 | 20 | 277 | 7 | 77 840 | −840 | −0.00179 |
| 1120 | 40 | 557 | 16 | 313 200 | −960 | −0.00032 |
| 2240 | 80 | 1117 | 34 | 1 256 480 | +960 | +0.00042 |
| 4480 | 160 | 2237 | 68 | 5 032 640 | +12 800 | +0.00075 |

At $n=4480$ the caps contribute $2k\cdot68/n^2=0.001084\,n^2$ (prediction from §8: $\nu I_\kappa(\arcsin\kappa,\theta_*)/\pi=67.8$ rows
per cap, $c_0(7)=0.001082$). The band loses about $4m=2n$ components against EJN's $m(m+1)$ (edge rows near the turning
points are not counted), so the improvement over EJN becomes visible only for $n\gtrsim2000$; trading band rows for cap rows
(the "skip" parameter in the script, i.e. $\eta>0$) is never profitable, consistent with $\eta\downarrow0$ in the theorem.

## 10. Self-audit

1. **Analytic input.** Only F1 (Rolle), F2 (Liouville normal form), Riccati comparison (Lemma 1), the monotone energy
   $Qu^2+u'^2$ and amplitude $R$ (Lemma 2), the modified Prüfer equation (Lemma 3), Sturm comparison (Lemma 4) and an
   elementary integral inequality (Lemma 5). No turning-point (Airy) or uniform Legendre asymptotics are used: the band is kept at
   distance $\eta$ from the turning point $\theta^t_m\approx\pi/6$, where Prüfer monotonicity holds with margin (V1); the zeros
   between $\theta^t_m$ and $\theta_B$ are bounded by Sturm, costing $O(\eta\gamma(\eta))n^2\to0$.
2. **Normalisation constants.** The lower bound (2.1) needs $R$ nonincreasing towards the equator and
   $M_j\le\frac\pi2\nu R(\pi/2)/\sqrt{\sin\theta_t}$; the supremum of $|P_n^j|$ over the forbidden zone and slightly beyond is controlled
   by the monotonicity of $P_n^j(\cos\theta)$ on $(0,\theta_P]$ (Lemma 2(c)). Re-derived twice.
3. **Why $s$ odd.** At the crossings of $\hat Y^k$ one has $\cos m\varphi=(-1)^s$ and $\cos n\varphi=+1$; for $s$ odd both terms of
   $G=\hat Y^m-\delta\hat Y^n$ are $\le0$ there, so $G<0$ needs only $\hat P_m>0$ on the cap (Lemma 1 + (V5)), not a lower bound on
   the exponentially small $\hat P_m$. For $s$ even the two terms compete and this argument fails.
4. **Why the cap stops at $\theta_*$.** The band resolver $-\delta\hat Y^n$ is only $\asymp\nu^{-1}\sin^n\theta_B\approx\nu^{-1}2^{-n}$ at the band
   edge, so $\varepsilon$ must be of that size (Claim 5.1 needs $\varepsilon<\delta\sin^n\theta_B/\sqrt2$), and the cap grid of $\varepsilon\hat Y^k$
   survives only where $\hat P_m\lesssim2^{-n}$, i.e. $\Phi(\theta)>\log2$ (Lemma 1). The lower limit $\arcsin\frac1{4s}$ is the turning
   point of $P_n^k$. Both limits are intrinsic to this construction; $c_0(7)$ is not claimed to be optimal for $c_N$.
5. **Band resolution with the $\varepsilon$-term present.** Diagonal edges: $\varepsilon=\frac12\delta\sin^n\theta_B<\delta\sin^n\theta_B/\sqrt2$;
   straight edges: $\delta+\varepsilon<2\delta\le\frac12|\hat Y^m|$. Checked.
6. **Disjointness / topology.** Band disks lie in $\{\theta\in I_B\}$, cap disks in $\{\theta\in I_a\cup(\pi-I_a)\}$, disjoint zones since
   $\theta_b<\pi/6<\theta_B$; same-sign octagons within a family have disjoint interiors by (O5) (the shared diagonal edge for
   diagonal neighbours). Lemma 6 needs no non-degeneracy of $g$.
7. **South cap.** $G\circ\rho=G$ ($n,m$ even) and $\hat Y^k\circ\rho=(-1)^k\hat Y^k$; only a global sign of the cap grid changes.
8. **Subsequence.** Only $n\in28\mathbb N$ is used; enough since $c_N$ is a $\limsup$.
9. **Points most worth an independent check:** (O5) for diagonal neighbours; Lemma 2(c); the constant in (2.2) (uses $\mu_m\ge\frac14$);
   the bookkeeping in (8.1) (all losses are $O(n)$ or $O(\eta\gamma(\eta)n^2)$).
10. **Comparison with the allowed sources.** The constant agrees to the displayed digits with the value $0.251082$ mentioned in
    `NOTE.md` §3 (there labelled conditional). The argument above uses no unproved input.

## 11. Verdict

**VALID (level 1).** Claim H holds:
$$c_N\ \ge\ \tfrac14+c_0(7),\qquad c_0(7)=\frac1{14\pi}\int_{\arcsin(1/28)}^{\theta_*}\sqrt{1-\frac{1}{784\sin^2t}}\,dt=0.0010820723\ldots,\qquad\Phi(\theta_*)=\log2,$$
with the certified lower bound $c_N\ge0.2510807$. Construction: $n\in28\mathbb N$,
$g=\hat Y^{n/2}-\delta\hat Y^{n}+\varepsilon\hat Y^{n/28}$ with $\delta=c_\delta/\nu$, $\varepsilon=\frac12\delta\sin^n(\frac\pi6+\eta)$, $\eta\downarrow0$.
Explicit finite-$n$ form: (8.1); e.g. $N(g)\ge(\frac14+0.001)n^2$ for $n\in28\mathbb N$ from $n\approx7\cdot10^4$ on (floating-point scan of
the closed-form conditions). Complete proofs: §§1–8; no step is left open.

