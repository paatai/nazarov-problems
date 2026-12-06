# Constructor A — beckner-cube (P117-Q1)

Statement attacked: Q1-cube and Q1-2pt of `NOTE.md` §2, for **all** p ∈ (1,2).
Mechanism: a Barthe–Maurey-type stochastic argument applied *directly to M* (not to the dual Bellman function U), with the
process $(x+B_t,\ \sqrt{(y+\beta B_t)^2+t})$; the hypotheses reduce to the Gaussian matrix condition, $M_y\le0$, and convexity of
$\tau\mapsto M(x,\sqrt\tau)$, which for $M_p$ is a Turán inequality for Hermite functions.

## 0. Results (tags)
- **Theorem 1** [proved, audit pending]. For every $p\in(1,2)$ the Ivanisvili–Volberg function $M_p$ satisfies the cube two-point
  inequality (P117 (8)) for all $N\ge1$, $x\pm a\ge0$, $y,b\in\mathbb R^N$. Consequently, for all $n\ge1$ and all
  $f:\{-1,1\}^n\to[0,\infty)$,
  $$\mathbb E\,M_p(f,|\nabla f|)\le(\mathbb Ef)^p .$$
  This answers P117-Q1 affirmatively in the strong reading fixed in NOTE.md (same function as in Gauss space).
- **Lemma 2** (stochastic two-point lemma) [proved, audit pending]. If $M$ is continuous on $[0,\infty)^2$, $C^2$ on $(0,\infty)^2$,
  of polynomial growth, and on $(0,\infty)^2$: (i) $A:=\begin{pmatrix}M_{xx}+M_y/y&M_{xy}\\M_{xy}&M_{yy}\end{pmatrix}\le0$, (ii) $M_y\le0$,
  and (iii) $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$ for every $x\ge0$, then $M$ satisfies (8) (all $N$).
- **Lemma 3** (Hermite facts on $(R_k,\infty)$: zero ordering, two Turán inequalities) [proved; uses only the integral
  representation $H_\nu(x)=\mathbb E\,\mathrm{Re}(x+iY)^\nu$, $x>0$].
- **Corollary 4** [proved]. For $p\in(1,2]$ and $f:\{-1,1\}^n\to(0,\infty)$:
  $\mathbb Ef^p-(\mathbb Ef)^p\le\mathbb E\,f^p\big(1-F_k(|\nabla f|/f)\big)\le\frac{p(p-1)}2\,\mathbb E f^{p-2}|\nabla f|^2$.
- **Proposition 5** (why P117 §4 got stuck) [proved]. The exact dual of $M_p$ is $U_k(P,s)=-c_k s^{k+1}H_{k+1}(P/s)$. For
  $p\in(1,3/2)$ it violates the martingale main inequality (P117 (11)) at every point of the open cone $\{P>R_ks\}$ for all small
  steps: $2U_k(P,s)-\sum_\pm U_k(P\pm a,\sqrt{s^2+a^2})=\frac{a^4}6\partial_P^4U_k(P,s)+O(a^6)$ with $\partial_P^4U_k<0$. So the P117
  duality route (Thm 2.3) cannot produce $M_p$ for $p<3/2$, although (8) holds. For $p\in[3/2,2)$ that route also works
  (Remark 5.3, sketch).
- **Remark 6** [numerical + Taylor sketch]. For $p\in(2,9/4)$ hypothesis (iii) fails and the cube analogue of the
  Ivanisvili–Volberg inequality is *false* already for $n=1$, so the transfer from Gauss space to the cube is not automatic.
- Numerics (evidence only, §8): (8) scanned for p ∈ {1.1,…,1.75}; random functions on $\{-1,1\}^n$, $n\le4$; symbolic check of
  the Itô drift.

## 1. Setting and notation
Cube: $\{-1,1\}^n$, $\mathbb E$ uniform average, $\partial_jf(x)=\frac{f(x)-f(S_jx)}2$, $|\nabla f|^2=\sum_j(\partial_jf)^2$.
Two-point inequality (P117 (8)) for $M:[0,\infty)\times[0,\infty)\to\mathbb R$ (domain $J=[0,\infty)$):
$$2M(x,\|y\|)\ \ge\ M\big(x+a,\sqrt{a^2+\|y+b\|^2}\big)+M\big(x-a,\sqrt{a^2+\|y-b\|^2}\big),\qquad x\pm a\ge0,\ y,b\in\mathbb R^N.\tag{8}$$
P117 Theorem 1.4 (proof recalled in §5): if $M$ satisfies (8) for all $N$ on $J$, then $\mathbb E M(f,|\nabla f|)\le M(\mathbb Ef,0)$
for every $n$ and every $f:\{-1,1\}^n\to J$.

## 2. Lemma 2 (stochastic two-point lemma) and proof

**Lemma 2.** Let $M\in C([0,\infty)^2)\cap C^2((0,\infty)^2)$ with $|M(x,y)|\le C_0(1+x^m+y^m)$ for some $C_0,m>0$. Assume
(i) $A(x,y)\le0$ (negative semidefinite) for all $(x,y)\in(0,\infty)^2$, where $A=\begin{pmatrix}M_{xx}+M_y/y&M_{xy}\\M_{xy}&M_{yy}\end{pmatrix}$;
(ii) $M_y\le0$ on $(0,\infty)^2$;
(iii) for every $x\ge0$ the function $\tau\mapsto M(x,\sqrt\tau)$ is convex on $[0,\infty)$.
Then (8) holds with $N=1$: for all $x,a\in\mathbb R$ with $x\ge|a|$, all $y\ge0$ and $b\in\mathbb R$,
$$2M(x,y)\ge M\big(x+a,\sqrt{a^2+(y+b)^2}\big)+M\big(x-a,\sqrt{a^2+(y-b)^2}\big).\tag{2.1}$$
Moreover $M(x,\cdot)$ is nonincreasing on $[0,\infty)$, and (8) holds for every $N\ge1$.

*Proof.* **Reductions.** Both sides of (2.1) are continuous in $(x,a,y,b)$ on $\{x\ge|a|,\ y\ge0\}$ (continuity of $M$). Hence it
suffices to prove (2.1) for $a\ne0$ and $y>0$. Swapping $(a,b)\to(-a,-b)$ exchanges the two terms on the right, so we may assume
$a>0$; then $x-a\ge0$. Put $\beta:=b/a$.

**The process.** Let $(B_t)_{t\ge0}$ be a standard Brownian motion, $\tau:=\inf\{t:|B_t|=a\}$, and for $0<\varepsilon<a$,
$\tau_\varepsilon:=\inf\{t:|B_t|=a-\varepsilon\}$. Set
$$X_t=x+B_t,\qquad u_t=y+\beta B_t,\qquad Y_t=\sqrt{u_t^2+t},\qquad G_t=M(X_t,Y_t).$$
$Y_t>0$ for all $t\ge0$ ($Y_0=y>0$, and $Y_t\ge\sqrt t$). For $t\le\tau_\varepsilon$, $X_t\in[x-a+\varepsilon,x+a-\varepsilon]\subset(0,\infty)$.
For $n\in\mathbb N$ let $\sigma_n:=\inf\{t:Y_t\le1/n\}\wedge n$ and $\rho:=\tau_\varepsilon\wedge\sigma_n$. On $[0,\rho]$ the pair
$(X_t,Y_t)$ stays in the compact set $K=[x-a+\varepsilon,x+a-\varepsilon]\times[1/n,\sqrt{(y+|\beta|a)^2+n}]\subset(0,\infty)^2$, on which
$M$ is $C^2$ with bounded derivatives, and $(u,t)\mapsto\sqrt{u^2+t}$ is smooth near the path (it is smooth off $\{u=t=0\}$).

**Itô.** $dX=dB$, $du=\beta\,dB$, and with $f(u,t)=\sqrt{u^2+t}$ ($f_u=u/f$, $f_t=1/(2f)$, $f_{uu}=t/f^3$):
$dY=\frac{\beta u}{Y}dB+\big(\frac1{2Y}+\frac{\beta^2t}{2Y^3}\big)dt$, $d\langle X\rangle=dt$, $d\langle X,Y\rangle=\frac{\beta u}Ydt$,
$d\langle Y\rangle=\frac{\beta^2u^2}{Y^2}dt$. Itô's formula for $G=M(X,Y)$ on $[0,\rho]$ gives
$G_{t\wedge\rho}=G_0+\int_0^{t\wedge\rho}\big(M_x+M_y\tfrac{\beta u_s}{Y_s}\big)dB_s+\int_0^{t\wedge\rho}D_s\,ds$ with
$$D=\tfrac12M_{xx}+M_{xy}\tfrac{\beta u}{Y}+\tfrac12M_{yy}\tfrac{\beta^2u^2}{Y^2}+M_y\Big(\tfrac1{2Y}+\tfrac{\beta^2t}{2Y^3}\Big)
=\tfrac12\big\langle A(X,Y)\xi,\xi\big\rangle+\frac{\beta^2t}{2Y^3}M_y(X,Y),\qquad \xi=\Big(1,\frac{\beta u}{Y}\Big).$$
(The identity was also checked symbolically: `code_A/ito_drift_check.py`.) By (i) and (ii), $D_s\le0$ for all $s<\rho$. The
$dB$-integrand is bounded on $K$, so the stochastic integral stopped at $\rho\le n$ is a true martingale with mean $0$. Hence
$\mathbb E\,G_\rho\le G_0=M(x,y)$.

**Removing the localisation.** For a.e. path, $\inf_{[0,T]}Y>0$ for every $T$ (continuous positive function), so $\sigma_n\to\infty$
and $\rho\to\tau_\varepsilon$ a.s. as $n\to\infty$ ($\tau_\varepsilon<\infty$ a.s.). For $t\le\tau$, $X_t\in[x-a,x+a]$ and
$Y_t\le\sqrt{(y+|\beta|a)^2+\tau}$, so $\sup_{t\le\tau}|G_t|\le C(1+\tau^{m/2})$, which is integrable ($\tau$ has exponential
moments). Dominated convergence gives $\mathbb E G_{\tau_\varepsilon}\le M(x,y)$; letting $\varepsilon\downarrow0$ ($\tau_\varepsilon\uparrow\tau$,
continuity of $M$ and of paths, same domination) gives
$$\mathbb E\,G_\tau\le M(x,y).\tag{2.2}$$

**Exit distribution and Jensen.** $B_\tau\in\{a,-a\}$, $u_\tau=y\pm b$, $Y_\tau=\sqrt{(y\pm b)^2+\tau}$ on $\{B_\tau=\pm a\}$. The
reflection $B\mapsto-B$ preserves the law of $B$ and maps $(\tau,B_\tau)$ to $(\tau,-B_\tau)$; hence for bounded measurable $g$,
$\mathbb E[g(\tau)\mathbf 1_{B_\tau=a}]=\mathbb E[g(\tau)\mathbf 1_{B_\tau=-a}]=\frac12\mathbb Eg(\tau)$, i.e. $\tau$ is independent of
$\mathrm{sign}(B_\tau)$, which is a fair sign. Also $\mathbb E\tau=a^2$ (Wald: $B_t^2-t$ is a martingale; optional stopping at
$\tau\wedge T$ and monotone/dominated convergence). Let $\phi_\pm(\tau'):=M\big(x\pm a,\sqrt{(y\pm b)^2+\tau'}\big)$, $\tau'\ge0$. By
(iii) (applied at the point $x\pm a\ge0$ and translated by $(y\pm b)^2\ge0$), $\phi_\pm$ is convex on $[0,\infty)$. Therefore, by
(2.2), independence, and Jensen's inequality,
$$M(x,y)\ge\mathbb EG_\tau=\tfrac12\mathbb E\phi_+(\tau)+\tfrac12\mathbb E\phi_-(\tau)\ge\tfrac12\phi_+(a^2)+\tfrac12\phi_-(a^2),$$
which is (2.1).

**Monotonicity and general $N$.** By (ii), $M(x,\cdot)$ is nonincreasing on $(0,\infty)$ for $x>0$, hence on $[0,\infty)$ by
continuity, and for $x=0$ by continuity in $x$. Given $y,b\in\mathbb R^N$, put $y'=\frac{\|y+b\|+\|y-b\|}2\ge\|y\|$ and
$b'=\frac{\|y+b\|-\|y-b\|}2$, so $y'\pm b'=\|y\pm b\|$. Applying (2.1) at $(x,y',a,b')$ and then monotonicity:
$\frac12\sum_\pm M(x\pm a,\sqrt{a^2+\|y\pm b\|^2})\le M(x,y')\le M(x,\|y\|)$ (this is P120, Corollary 2.4). $\square$

*Remarks on Lemma 2.* (a) Hypothesis (i) is exactly the infinitesimal form of (8) (P120 §3.2, display with TeX label
`matrica`; [6], display `matrica`), which is the condition proved in Gauss space; (ii) and (iii) are the extra conditions. The
Barthe–Maurey lemma (P120 appendix "Heat inequality", TeX label `barko`) is the case $b=0$ of the same argument applied to a
function of $(p,q)$; the new point is the term $\beta B_t$ inside $Y_t$, which realises the shift $b$ and whose Itô correction
$\frac{\beta^2t}{2Y^3}M_y$ has the right sign because $M_y\le0$. With $b=0$ only, one would get (8) for $b=0$, which is not
enough for tensorization. (b) Any interval $J$ instead of $[0,\infty)$ works verbatim (with $x\pm a\in J$).
(c) The general-$N$ step is P120 Corollary `selfimpr`; there it is stated for the dual-defined $M$, but its proof uses only
(8) for $N=1$ and monotonicity in $y$.
