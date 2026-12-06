# Constructor B — energy-chain (W001-Q7), round 2: attack on ML1

Read: `ROLES.md`, `NOTE.md`, `killer.md`, `constructor_A.md` (cross-talk round). Code: `code_B/`. Every claim is tagged.
**[proved]** means "full proof written here, awaiting audit". Notation as in A: $u_{-1}:=\sqrt f$, $\|v\|=\sup_j|v_j|$,
$\Pi_k=u_k^2u_{k+1}$, $\mathcal S(t)=\sup_{0\le i\le j}S_{i,j}(t)$ with $S_{i,j}=\sum_{k=i}^j(u_k^2-1)$, $M(t)=\sup_ju_j(t)$.

## 0. Summary

| # | Claim | Tag |
|---|-------|-----|
| B1 | $\sqrt{1+\mathcal S(t)}\le\sqrt{1+\mathcal S(0)}+t$. For data in $[0,1]$: $M(t)\le 1+t$ (improves A's $6.62(1+t)$ and $1/(1-t)$) | [proved] §2 |
| B2 | **Mass-corrected excess** $\Psi=\sup_{i\le j}\big[\sum_{k=i}^j u_k(u_k-1)-\tfrac12u_{j+1}\big]$ has production $D^+\Psi\le c_*=1.121871\ldots$ (analytic bound $\le1.12275$), uniformly in the solution and in $f$. Hence $\Psi(t)\le\Psi(0)+c_*t$ and, for data in $[0,1]$, $M(t)\le\frac34+\sqrt{\frac9{16}+c_*t}$ and $\mathcal S(t)\le2c_*t+M(t)$ | [proved] §3 |
| B3 | Corollaries: $M(t)\le\min\{1+t,\frac34+\sqrt{\frac9{16}+c_*t}\}$; data in $[0,R_0]$: $M(t)\le R_0(\frac34+\sqrt{\frac9{16}+c_*R_0t})$; plateaus above $1+\delta$ have length $\le(c_*t+M/2)/\delta$ | [proved] §3.6 |
| B4 | Height-function form: $Q_j=S_{0,j}-2\int_0^tfu_0$ is nonincreasing in $t$, $\partial_tQ_j=-2(1+\Delta Q_j)\sqrt{1+\Delta Q_{j+1}}$, a **non-monotone** scheme for $Q_t+2(1+Q_x)^{3/2}=0$; ML1 = bounded upward increments of $Q$ | [proved] identities §4 |
| N1 | The production identity of B2 holds (error $2\cdot10^{-14}$). For this $\Psi$, $\sup D\Psi$ at maximal windows is in $[1.0526,\,1.1219]$ | [numerical] §7 |
| N2 | $\sup_t\Psi\le0.6156$ over all $2^{14}$ binary data ($f\in\{0,1\}$), killer's record data and random data | [numerical] §7 |
| N3 | Level-1 front ($f\equiv1$, zero data): windowed excess is periodic in $t$ (period $1/2$) with amplitude $0.2371$, slope range $[-1.81,1.58]$, drift $\approx0$ | [numerical] §7 |
| H1 | Rigidity: local end-corrections can make the production $\le0$ only if they cancel N3's oscillation exactly along the front orbit. So pointwise-in-time arguments are capped (by §3.7, at $M=O(\sqrt t)$) | [conditional on an exactly periodic front] §5 |
| F | Pure excess + end corrections; mass alone; scale/interpolation families; smooth windows; comparison | [failed] §6 |
| ML | Smallest missing lemma **ML-Ψ**: $\sup_t\Psi(t)\le K_\Psi$. It gives $C=\frac34+\sqrt{\frac9{16}+K_\Psi}$ ($\approx1.84$ with $K_\Psi\approx0.62$) and implies ML1 | §8 |

**Bottom line.** No uniform bound. New: (i) the elementary bound $M\le1+t$; (ii) a window functional with **bounded production**,
giving a sublinear bound $M(t)=O(\sqrt t)$ and $\mathcal S(t)=O(t)$ (the ledger had $O(t)$ and $O(t^4)$). The remaining gap is one
time-averaged statement: $\Psi$ stays bounded (ML-Ψ), or the weaker ML1. Pointwise production bounds cannot close it (H1).

## 1. Setting and identities [proved]
Use A's Theorem 1 (global solution, $u_j\ge0$, $\|u(t)\|\le\Lambda(t)$). Fix $T$ and $R\ge\max(1,\sup_{t\le T}\|u(t)\|)$. Then
$|u_k'|\le2R^2$, so every $u_k$ is $2R^2$-Lipschitz on $[0,T]$, uniformly in $k$. For $0\le i\le j$, a.e. $t$:
$$\tfrac{d}{dt}\textstyle\sum_{k=i}^ju_k^2=2u_{i-1}^2u_i-2u_j^2u_{j+1},\tag{1.1}$$
$$\tfrac{d}{dt}\textstyle\sum_{k=i}^ju_k=u_{i-1}^2+\tfrac12u_i^2-\tfrac12u_j^2-u_ju_{j+1}+\tfrac12\sum_{k=i}^{j-1}(u_k-u_{k+1})^2.\tag{1.2}$$
(1.1) sums A's (1.1). (1.2): $\sum_{k=i}^ju_k'=u_{i-1}^2+\sum_{k=i}^{j-1}(u_k^2-u_ku_{k+1})-u_ju_{j+1}$ and
$u_k^2-u_ku_{k+1}=\frac12(u_k-u_{k+1})^2+\frac12u_k^2-\frac12u_{k+1}^2$. Remark (elementary): if $\frac{d}{dt}\sum g(u_k)$ telescopes exactly
for all states, then $2ag''(b)=ag''(a)+g'(a)$ for all $a,b$, so $g=\alpha u^2+$const. Only $u^2$ telescopes exactly. $u$ telescopes up to a
nonnegative dissipation, which enters (1.2) with the *wrong* sign.

**Lemma D (Dini).** Let $g:[0,T]\to\mathbb R$ satisfy (a) $g(t_2)\le g(t_1)+C_1(t_2-t_1)$ for $t_1<t_2$, and (b) $D^+g(t):=\limsup_{h\downarrow0}\frac{g(t+h)-g(t)}h\le c$ for all $t<T$. Then $g(t)\le g(0)+ct$ on $[0,T]$.
*Proof.* Let $c'>c$ and $\tau=\sup\{s:\ g(r)\le g(0)+c'r\ \forall r\le s\}$. If $\tau>0$ take $r_n\uparrow\tau$ in the set. By (a), $g(\tau)\le g(r_n)+C_1(\tau-r_n)\to$
at most $g(0)+c'\tau$. If $\tau<T$, (b) gives $g(\tau+h)\le g(\tau)+c'h$ for small $h>0$, which contradicts the choice of $\tau$. So $\tau=T$. Let $c'\downarrow c$. $\square$

## 2. Theorem B1 [proved]
**Theorem B1.** If $\mathcal S(0)<\infty$ then $\sqrt{1+\mathcal S(t)}\le\sqrt{1+\mathcal S(0)}+t$. For data in $[0,1]$: $\mathcal S(0)\le0$ and $M(t)\le1+t$.

*Proof.* By (1.1) and $\Pi_j\ge0$: $\frac{d}{dt}S_{i,j}\le2u_{i-1}^2u_i\le2R^3$. So $S_{i,j}(t)\le S_{i,j}(0)+2R^3t$, so $\mathcal S$ is finite and satisfies (a). Also $\mathcal S\ge u_0^2-1\ge-1$.
Fix $t<T$, $h\in(0,T-t)$, $\eta=h^2$, and pick $(i,j)$ with $S_{i,j}(t+h)>\mathcal S(t+h)-\eta$. If $i\ge1$, then
$u_{i-1}(t+h)^2-1=S_{i-1,j}-S_{i,j}<\eta$. If $i=0$, then $u_{-1}^2=f\le1$. Always $u_i(t+h)^2\le1+\mathcal S(t+h)$. By the Lipschitz bound, for $s\in[t,t+h]$:
$\frac{d}{ds}S_{i,j}\le2(\sqrt{1+\eta}+2R^2h)^2(\sqrt{1+\mathcal S(t+h)}+2R^2h)$. Hence
$\mathcal S(t+h)-\mathcal S(t)<S_{i,j}(t+h)+\eta-S_{i,j}(t)\le h\,[2\sqrt{1+\mathcal S(t+h)}+O(h)]+h^2$. Property (a) gives $\limsup_{h\downarrow0}\mathcal S(t+h)\le\mathcal S(t)$, so $D^+\mathcal S\le2\sqrt{1+\mathcal S}$.
For $\epsilon>0$ let $g_\epsilon=\sqrt{\epsilon+1+\mathcal S}$. It satisfies (a). Also $g_\epsilon(t+h)-g_\epsilon(t)\le\max(0,\mathcal S(t+h)-\mathcal S(t))/(2g_\epsilon(t))$, so $D^+g_\epsilon\le1$.
Lemma D gives $g_\epsilon(t)\le g_\epsilon(0)+t$. Let $\epsilon\to0$. Finally $u_k^2-1\le\mathcal S$. $\square$

*Sharpness for this functional [proved].* At $u=(1,\ldots,1,m,0,0,\ldots)$ ($u_i=m>1$, $f=1$) the window $\{i\}$ is maximal and $\frac{d}{dt}S_{i,i}=2m=2\sqrt{1+\mathcal S}$.
The other maximal windows $[k,i]$ have rate $2$.
So pure-excess arguments with a pointwise rate cannot beat linear growth.

## 3. Theorem B2: bounded production for the mass-corrected excess [proved]
Let $\phi(p)=p^2-p$, $\Psi_{i,j}=\sum_{k=i}^j\phi(u_k)-\frac12u_{j+1}$, $\Psi=\sup_{0\le i\le j}\Psi_{i,j}$. Data in $[0,1]$ give $\Psi(0)\le0$.

**3.1 Theorem B2.** Let $c_*:=1+C_R$ with $C_R:=\max_{0\le z\le1}\big[\tfrac z4\big(1+\sqrt{3+2z-4z^2}\big)-z^2\big]=0.121871\ldots$ (at $z=0.3406$). For any
measurable $f\in[0,1]$ and bounded nonnegative data with $\Psi(0)<\infty$: $\Psi(t)\le\Psi(0)+c_*t$ for all $t\ge0$. Consequently, for data in $[0,1]$,
$$M(t)\le\tfrac34+\sqrt{\tfrac9{16}+c_*t},\qquad \mathcal S(t)\le2c_*t+M(t).$$
Simple analytic bound: $w(z):=\frac12(1+\sqrt{3+2z-4z^2})\le\frac12(1+\frac{\sqrt{13}}2)=1.40139$, so $C_R\le\max_z(\frac{1.40139}2z-z^2)=0.12275$.

**3.2 Lemma (production identity).** For $0\le i\le j$, a.e. $t$, with $x=u_{i-1}$ ($x^2=f(t)$ if $i=0$), $A=u_i$, $B=u_j$, $z=u_{j+1}$, $w=u_{j+2}$:
$$\tfrac{d}{dt}\Psi_{i,j}=L+R-\tfrac12\textstyle\sum_{k=i}^{j-1}(u_k-u_{k+1})^2,\qquad L=x^2(2A-1)-\tfrac12A^2,\quad R=z\big(B-2B^2+\tfrac12w\big).$$
*Proof.* Subtract (1.2) from (1.1) and add $-\frac12u_{j+1}'=-\frac12(B^2-zw)$. The $\pm\frac12B^2$ terms cancel. (For $j=i$, $B=A$ and the sum is empty.) $\square$

**3.3 Lemma (approximate maximality).** Suppose $\|u\|\le R$, $\eta\ge0$ and $\Psi_{i,j}\ge\Psi-\eta$ at some time. Then:
(i) if $i\ge1$: $\phi(x)\le\eta$, so $x\le1+\eta$;
(ii) $2z^2-z\le1+2\eta$ (so $z\le1+\eta$) and $2w^2-2w\le1+2\eta+z-2z^2$;
(iii) if $j>i$: $z\le2B^2-B+2\eta$.
*Proof.* (i) compare with $\Psi_{i-1,j}$. (iii) compare with $\Psi_{i,j-1}$: $\phi(B)-\frac z2\ge-\frac B2-\eta$.
(ii) Let $p_m=u_{j+m}$, $P_m=\sum_{k=1}^m\phi(p_k)$. Comparing with $\Psi_{i,j+m}$ gives $p_{m+1}\ge Q_m:=z+2P_m-2\eta$ for all $m\ge1$. If $Q_m\ge\frac12$, then
$\phi(p_{m+1})\ge\phi(Q_m)$, so $Q_{m+1}=Q_m+2\phi(p_{m+1})\ge2Q_m^2-Q_m$. If $Q_m>1$ for some $m$, then $Q_{m+1}-1\ge(2Q_m+1)(Q_m-1)\ge3(Q_m-1)$, so $p_{m+1}\ge Q_m\to\infty$,
which contradicts $\|u\|\le R$. Hence $Q_1=2z^2-z-2\eta\le1$ and $Q_2=z+2\phi(z)+2\phi(w)-2\eta\le1$. $\square$

**3.4 Lemma (end bounds).** On the set (i)–(iii) with $\eta=0$ (with $x^2=f\le1$ if $i=0$), all variables $\ge0$:
- $L\le1$. If $A\ge\frac12$, $L\le2A-1-\frac12A^2=1-\frac12(A-2)^2$. If $A<\frac12$, $L\le0$.
- If $j>i$: $R\le C_R$. Indeed $z\ge0$ and $B-2B^2\le-z$ give $R\le-z^2+\frac12zw$, and (ii) gives $w\le w(z)$.
- If $j=i$: $L+R\le1$. Bound $\frac12w\le0.7007$ and $z\le1$. For $A\ge0.893$, $A-2A^2+0.7007\le0$, so $L+R\le L\le1$. For
  $\frac12\le A<0.893$, $L+R\le3A-0.2993-2.5A^2\le0.61$. For $A<\frac12$, $L+R\le A-2.5A^2+0.7007\le0.81$.

So the production at an exactly maximal window is $\le c_*$, since the dissipation is $\le0$.

**3.5 Proof of B2.** $\Psi(0)<\infty$ and, by 3.2, $\frac{d}{dt}\Psi_{i,j}\le C_1(R)$ (a polynomial in $R$, uniform in $i,j$). So $\Psi$ is finite on $[0,T]$ and satisfies (a) of Lemma D.
Also $\Psi\ge\Psi_{0,0}\ge-\frac14-\frac R2$. Fix $t<T$ and $h\in(0,T-t)$; let $\eta=h^2$ and pick $(i,j)$ with $\Psi_{i,j}(t+h)>\Psi(t+h)-\eta$.
Lemma 3.3 holds at time $t+h$. For $s\in[t,t+h]$ the five end values move by $\le2R^2h$, except $x=\sqrt{f(s)}$ when $i=0$, which is only used through $f\le1$.
So they lie in the $2R^2h$-neighbourhood of the $\eta$-relaxed constraint set inside $[0,R]^5$. $L+R$ is continuous and the sets are compact and decrease to the
exact set as $h\to0$. So $L(s)+R(s)\le c_*+o(1)$ uniformly in the window, and
$\Psi(t+h)-\Psi(t)<\Psi_{i,j}(t+h)+\eta-\Psi_{i,j}(t)\le h(c_*+o(1))+h^2$. Thus $D^+\Psi\le c_*$. Lemma D gives $\Psi(t)\le\Psi(0)+c_*t$; $T$ is arbitrary.
Bound on $M$: $\Psi\ge\sup_k[\phi(u_k)-\frac12u_{k+1}]\ge\phi(M)-\frac M2$ when $M\ge\frac12$, so $M^2-\frac32M\le c_*t$.
Bound on $\mathcal S$: $u^2-1\le2\phi(u)$ because $(u-1)^2\ge0$. So $S_{i,j}\le2\Psi_{i,j}+u_{j+1}\le2\Psi+M$. $\square$
Only qualitative boundedness ($R<\infty$) enters. The constant $c_*$ does not depend on $R$, $T$ or $f$.

**3.6 Corollaries [proved].** (a) $M(t)\le\min\{1+t,\frac34+\sqrt{\frac9{16}+c_*t}\}$. The second bound is better for $t>1.0834$; at $t=5,10,100$ it gives $3.23,4.18,11.37$.
(b) Data in $[0,R_0]$, $R_0\ge1$: apply B2 to $v(s)=u(s/R_0)/R_0$ (A's Cor. 1.1): $M(t)\le R_0(\frac34+\sqrt{\frac9{16}+c_*R_0t})$.
(c) If $u_k(t)\ge1+\delta$ for $i\le k\le j$, then $(j-i+1)\delta(1+\delta)\le\Psi_{i,j}+\frac12u_{j+1}\le c_*t+\frac12M(t)$. High plateaus grow at most linearly in length.

**3.7 Remarks.** [numerical] The constant is nearly sharp for this $\Psi$. A targeted search finds maximal windows with production $1.0526$
($x\approx1$, $A\approx1.93$, $B\approx0.74$, $z\approx0.35$, $w\approx1.36$; `e4`). [proved, elementary] Rescalings $\Psi^{(c)}$ (density $u(u-c)$) have
production $\le c_*c^3$ for $c\ge1$ (by scaling) and $\Psi^{(c)}\ge M^2-\frac32cM$. So $c=1$ is optimal ($c<1$ allows $\Psi^{(c)}(0)=\infty$). Densities
$u^2-\lambda u-(1-\lambda)$, $\lambda\in(0,1)$, have left production up to $\frac2\lambda-\lambda>1$ (attained at $x=1$, $A=2/\lambda$, $z=0$) and the same quadratic
lower bound, so they give the same $\sqrt t$ rate. [heuristic] Window functionals are built from the only telescoping densities
$u,u^2$, so they are at most quadratic in $M$. Then any pointwise bound $D^+F\le c$ gives at best $M=O(\sqrt t)$. Doing better needs cancellation over time.

## 4. Height-function form of ML1 [proved identities]
Let $Q_j(t)=S_{0,j}(t)-2\int_0^tfu_0\,ds$. By (1.1), $\partial_tQ_j=-2u_j^2u_{j+1}\le0$ (each $Q_j$ is nonincreasing), and $Q_j-Q_{j-1}=u_j^2-1$ for $j\ge1$.
With $p_j=Q_j-Q_{j-1}$: $\partial_tQ_j=-G(p_j,p_{j+1})$, $G(a,b)=2(1+a)\sqrt{1+b}$. This is consistent with $Q_t+H(Q_x)=0$, $H(p)=2(1+p)^{3/2}$, $H'>0$.
A monotone (upwind) scheme needs $\partial_bG\le0$, but $\partial_bG=(1+a)/\sqrt{1+b}>0$. The scheme is non-monotone, and there is no discrete maximum principle for $p$
(this is the overshoot). For $i\ge1$, $S_{i,j}=Q_j-Q_{i-1}$. So ML1 says: the nonincreasing heights $Q$ have uniformly bounded upward increments in $j$.
Equivalently, in flux form, $2\int_0^t(\Pi_{i-1}-\Pi_j)\,ds\le K-S_{i,j}(0)$.

## 5. Rigidity: why local corrections cannot finish [conditional on an exactly periodic level-1 front; heuristic]
N3: behind the level-1 front ($f\equiv1$, zero data) the chain relaxes to $1$ (relaxed excess $\sim10^{-7}$). The front is time-periodic (period $1/2$, shift one site).
$X(t)=\max_jS_{20,j}(t)$ oscillates in $[0.8217,1.0558]$ with slope in $[-1.81,1.58]$ and no drift.
Consider $\mathcal F=\sup_{i\le j}[a(u_{i-1},u_i)+S_{i,j}+b(u_j,u_{j+1})]$ with continuous $a,b$. Add, far behind the front inside the 1-region, a reservoir of excess $E$.
A window from the 1-region left of the reservoir to the front changes only through its end fluxes (1.1). So for a long time (until the reservoir's
disturbances, speed $\le3$, reach the front) $\mathcal F(t)=E+X_b(t)$, where $X_b$ is $X$ corrected by $b$ along the front orbit. Taking $E$ so that $\mathcal F$ touches $K$
at a minimum of $X_b$ shows: $\{\mathcal F\le K\}$ can be invariant for all $K$ in an interval only if $X_b$ is constant. That is, $b$ must be an exact corrector along the orbit.
The same argument applies to $\Psi$. Conclusion: the production can be made $\le0$ only by exact correctors. Generic LP/SOS searches over end-corrections
can lower $c_*$ but not reach $\le 0$, so they cannot remove the $\sqrt t$ (not run, for this reason). ML1 needs an argument averaged over time along fronts.

## 6. Failed routes [failed]
- Pure excess with bounded end-corrections: the production $2\sqrt{1+\mathcal S}$ is attained (§2), and a bounded correction cannot absorb a term growing like $u_i$.
- Mass alone: dissipation enters (1.2) with sign $+$, so mass windows are produced, not dissipated. The combination energy $-$ mass is what gives $-\frac12$·dissipation.
- Scale-$c$ and interpolated densities (§3.7): no gain over $c=\lambda=1$.
- Smooth (weighted) windows: the weight gradient multiplies the cubic flux. This is A's Riccati route, linear growth only.
- Comparison / traveling-front supersolutions: the system is not cooperative (A §2.1), so supersolutions do not propagate.
- Finite-horizon return (A's ML2): false (A). Global suprema over long chains never "return", so any induction must be localized.

## 7. Numerics [numerical] (`code_B/`, RK4, $dt\le0.005$, closure $u_N:=u_{N-1}$, $N$ large enough that nothing reaches the end)
- E1 `e1_tw_osc.py` ($N=260$, $T=70$, $dt=0.002$): on $t\in[40,70]$, $\mathcal S\in[1.0271,1.3036]$ (window length 2–3), left rate $2u_{i-1}^2u_i\in[1.585,2.701]$,
  right rate $\in[0.398,3.837]$. $X(t)$: amplitude $0.23711$, linear-fit slope $-1.0\cdot10^{-4}$, $\dot X\in[-1.811,1.584]$.
- E2 `e2_psi_check.py`: identity 3.2 vs finite differences $1.9\cdot10^{-8}$, vs the split $L+R-\frac12D$ $2.5\cdot10^{-14}$. $4\cdot10^5$ random states: max production
  at the maximal window $0.9940$ (hill-climbed $0.9984$). Along trajectories: front $\max\Psi=0.5001$; record data $0.6145$ ($\max u=1.4461$); random Bernoulli
  data $\le0.2043$. Observed production $\le0.6132$.
- E3/E4 `e3_psi_adversarial.py`, `e4_extremal.py`: long-window searches give $0.9996$ (left end only) and **$1.0526$** with the right-end mechanism. No violation of $c_*=1.121871$.
- E5 `e5_psi_search.py` (all $2^{14}$ binary data, $T=30$): $f=1$: $\max\Psi=0.6156$ (pattern `10100000000001`, $t=5.2$), $\max\mathcal S=1.4842$, $\max u=1.4428$.
  $f=0$: $\max\Psi=0.4484$ (all ones), $\max\mathcal S=1.2119$. Record data: $0.6145$. 200 random $[0,1]$ data: $\le0.5001$.
- E6 `e6_constants.py`: $C_R=0.121871$ ($z=0.3406$, $w=1.3968$, $B=0.7325$); single-site maximum exactly $1$ (at $A=2$, $z=0$); crossover with B1 at $t=1.0834$.

## 8. Smallest missing lemma
**ML-Ψ.** There is an absolute $K_\Psi$ with $\Psi(t)\le K_\Psi$ for all $t$, all $f\in[0,1]$ and all data in $[0,1]$.
- [proved] ML-Ψ $\Rightarrow$ $\sup_{j,t}u_j\le\frac34+\sqrt{\frac9{16}+K_\Psi}$ (§3.5), and ML-Ψ $\Rightarrow$ ML1 with $K=2K_\Psi+C$. ML1 alone also suffices (A).
- [numerical] $K_\Psi\approx0.616$ (E5), giving $C\approx1.84$.
- What B2 already gives: the production is pointwise $\le c_*$. The extremal configurations are transient. For example, at the left extremum $x=1$, $A=2$,
  maximality forces $u_{i-2}\le1$, so $x'\le1-2=-1$. What is missing is exactly a **time-averaged** bound on the production at the moving maximal window
  ($\int_{t_1}^{t_2}$ production $\le K_\Psi$). §5 shows it cannot come from pointwise inequalities with local corrections. A's ML2 shows it must be localized.
  Intermediate target: $\Psi(t)=o(t)$, which would give $M=o(\sqrt t)$.

## 9. Code (`code_B/`)
`coreB.py` (RK4, Kadane excess with window, window rates), `e1_tw_osc.py` (+`e1_X.npy`), `e2_psi_check.py` (identity, random and trajectory checks of B2),
`e3_psi_adversarial.py`, `e4_extremal.py` (+`e4_best_state.npy`), `e5_psi_search.py` (exhaustive $\sup_t\Psi$), `e6_constants.py`.

## 10. Ledger entries proposed for NOTE
- B-T1 [proved, awaiting audit]: $\sqrt{1+\mathcal S(t)}\le\sqrt{1+\mathcal S(0)}+t$; $\sup_ju_j(t)\le1+t$ for data in $[0,1]$.
- B-T2 [proved, awaiting audit]: $\Psi=\sup_{i\le j}[\sum_{k=i}^ju_k(u_k-1)-\frac12u_{j+1}]$ has $D^+\Psi\le c_*=1.121871$; $\sup_ju_j(t)\le\frac34+\sqrt{\frac9{16}+c_*t}$,
  $\mathcal S(t)\le2c_*t+O(\sqrt t)$.
- B-N [numerical]: $\sup_t\Psi\approx0.616$; $\sup$ production in $[1.0526,1.1219]$; level-1 front excess oscillation $0.237$, zero drift.
- B-H [conditional/heuristic]: local end-corrections cannot give production $\le0$ (rigidity along the front). Missing lemma ML-Ψ (time-averaged), giving $C\approx1.84$.
