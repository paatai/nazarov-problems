STATUS (2026-12-08 09:55 UTC): constructor B, pass 1, DONE. All proofs self-checked once; weight inequalities checked
numerically (`code_B/check_weights.py`, all pass); claims appended to the NOTE §6 ledger as rows 20–31. Main result: (L\*) for
every head (lacunary included) when F contains an arc of length 1/2 or a comb (Theorem 1), hence log-free Q5 for interval
concentration sets (Theorem 2). Open: F without long arcs and not thick at any scale. Nothing here has been audited.

# Constructor B — the missing lemma (L\*) for semi-one-sided uniqueness (P005-Q5, N134)

Author: Curated by Paata Ivanisvili.

Conventions as in `NOTE.md` §2 and `constructor_A.md`: $\mathbb T=\mathbb R/\mathbb Z$ with normalized Lebesgue measure $m$
(also $|\cdot|$), $z=e^{2\pi is}$, $H^2=H^2(\mathbb D)$, $\theta=z\frac d{dz}$, $\hat h(k)$ the Taylor coefficients,
$P[\cdot]$ the Poisson integral, $\mathcal H[\psi](z)=\hat\psi(0)+2\sum_{k\ge1}\hat\psi(k)z^k$ the Herglotz transform
($\operatorname{Re}\mathcal H[\psi]=P[\psi]$). Tags as in `ROLES.md`: [proved] = complete proof written here (self-checked
once, not audited); [conditional on X]; [numerical]; [failed]; [open]. Sketches and heuristics are tagged [open] and say so.

**(L\*)** (NOTE §2 (iii), with the audit's fix $n\ge1$). For $n\ge1$: if $h\in H^2$, $\|h\|_2\le1$,
$h=\sum_{j=1}^na_jz^{k_j}+z^NB$ ($0\le k_1<\dots<k_n<N$, $B\in H^2$), $F\subset\mathbb T$, $|F|\ge\frac12$,
$\int_F|h|^2\,dm\le\rho^2\le1$, then $|B(0)|\le C^n\rho^\vartheta$ with absolute $C,\vartheta$.
Write $m_j:=N-k_j\ge1$ (the *distances* of the head terms from the target) and $\lambda:=\log\frac1\rho$.

## 0. Summary

| # | Statement | Tag |
|---|---|---|
| 2.1 | Stage operator with a weight holomorphic across $\mathbb T$: killing $d$ coefficients with roots in $[0,K]$ at radius $1-s$ costs $1.47(K+\frac d{\kappa s})^d\exp(1.07\kappa s\sup_{\overline{\mathbb D}}\lvert\Phi'\rvert)$ in $H^2$ | [proved] |
| 3.1 | **Smooth-weight criterion.** If $h=e^{\Phi}u$ with $\Phi$ entire, then $\lvert B(0)\rvert\le r_0^{-T_0}e^{\sup_{\lvert z\rvert\le r_0}\operatorname{Re}\Phi}\,100^n\exp\big(0.27\sup_{\bar{\mathbb D}}\lvert\Phi'\rvert\sum_{m_j>T_0}\frac1{m_j}\big)\lVert u\rVert_2$, for every head and all $r_0\in(0,1)$, $T_0\ge0$ | [proved] |
| 4.1 | **Theorem 1.** (L\*) holds, for **every** head (lacunary or not, any $n\ge1$, any positions), whenever $F$ contains (up to a null set) a comb $A_{M,\alpha}=\{\cos2\pi(Ms-\alpha)>0\}$, $M\ge1$ (for $M=1$: any arc of length $\frac12$): $\lvert B(0)\rvert\le\sqrt2\,(51200)^n\rho^{1/32}$, constants independent of $M$ | [proved] |
| 4.3 | Arcs of any length $\ell$: if $F$ contains an arc of length $\ell\in(0,1]$, then $\lvert B(0)\rvert\le\sqrt2\,(100\cdot8^{m^2})^n\rho^{1/(8m)}$, $m=\lceil6/\ell^2\rceil$ | [proved] |
| 5.1 | **Theorem 2** (Q5 for interval-type concentration sets, log-free): if $\liminf_{a,b\to\infty}e^{Cab}(\alpha^{(q)}_f(a)+\beta_f(b))=0$, where $\alpha^{(q)}_f(a)$ is $\alpha_f(a)$ with $E$ restricted to unions of at most $q$ intervals, then $f\equiv0$, for every $C>1.12\cdot10^4$ when $q=1$ and every $C>7.4\cdot10^6q^6$ in general. Uses only Theorem 1 / Corollary 4.3 and the proof of constructor A's Proposition 6.3(c) (audited) | [proved] |
| 5.2 | Corollary: Q5 holds, log-free, when $\lvert f\rvert$ has a pointwise majorant decreasing in $\lvert x-x_0\rvert$ (the mirror image of constructor A's Corollary A.1, which puts the majorant on $\hat f$) | [proved] |
| 5.3 | The case $q=1$ of Theorem 2 should also follow from Paley–Wiener plus a Remez-type inequality for entire functions (sketch; it does not extend to $q\ge2$ widely spaced intervals) | [open] (sketch) |
| 6.1 | The method of §§2–3 (any weight continuous up to $\mathbb T$) gives **nothing** when $\mathbb T\setminus F$ is dense (e.g. $F$ nowhere dense) | [proved] |
| 6.2 | The head geometry is not the obstruction: lacunary heads reach $C^n$ whenever $F$ contains an arc or a comb. Open case: head in unboundedly many scales **and** $F$ not thick by arcs at any single scale (e.g. nowhere dense). The method needs $F$ thick by arcs at one scale; the discontinuous weight needs $\ell^1$ control of the oscillation of $F$ over the head scales, while only $\ell^2$ is available | Theorem 1: [proved]; the remaining case: [open]; the obstruction analysis: [open] (heuristic) |
| 6.3 | Uniformly thick $F$ (one scale $1/M$, every $1/M$-arc contains an $F$-arc of length $c/M$) | [open] (sketch: Selberg minorants, needs one unchecked estimate) |
| 6.4 | Dual sufficient condition for (L\*): a $\psi\in H^2$ with $\psi(0)=1$, $\hat\psi(m_j)=0$, $\lVert\psi\rVert_2\le C^n\rho^{\vartheta-1}$, $\lVert\psi\rVert_{L^2(\mathbb T\setminus F)}\le C^n\rho^\vartheta$ | [proved] |
| 7 | Routes tried for $F$ without arcs (spectral avoidance, subtracting extremal functions, Turán at radius $r$, square-function control of the rough weight) | [failed] |

## 1. The idea

Constructor A's stage lemma (Lemma 6.1) and the blind reconstruction's Lemma M kill the head scale by scale with Euler
operators $\prod(\theta-k_j)$, conjugated by an outer factor $e^\phi$ that carries the smallness of $h$ on $F$. The outer
factor is built from $\log|h|$ or from $-\lambda\mathbf 1_F$; it jumps by $\lambda$ across $\partial F$, so $|\phi'(z)|\approx
\lambda/(1-|z|)$, and **each stage costs a factor $\asymp\lambda$** (absorbed at an entropy price $\log n$ per scale). This is the
whole logarithm.

If $F$ contains an arc, the outer factor can be replaced by an **entire** weight, e.g. $e^{\Phi}$ with
$\Phi(z)=-\frac\mu8(1+z)^2$: on $\mathbb T$, $\operatorname{Re}\Phi=-\frac\mu4\cos2\pi s\,(1+\cos2\pi s)$, which is $\ge0$ off the
half circle $\{\cos2\pi s>0\}$ and $\ge-\frac\mu2$ on it. Then $u=e^{-\Phi}h$ is still bounded in $H^2$ (with $\mu=2\lambda$),
while $|\Phi'|\le\mu/2$ **uniformly on the closed disc**. In a stage at target distance $D$ the conjugation only sees the
variation of $\Phi$ over a hyperbolic disc of Euclidean radius $\asymp d/D$, i.e. $\exp(O(\lambda d/D))$, and summing over all
far head terms gives $\exp(O(\lambda\sum_{m_j>T_0}1/m_j))\le\exp(O(\lambda/K))$ once only terms at distance $>T_0=Kn$ are treated
by stages. The near terms (distance $\le Kn$) are removed in one stroke by Cauchy's estimate on $|z|=\frac12$, where
$\operatorname{Re}\Phi\le-\mu/32$, at cost $2^{Kn}$. Replacing $z$ by $z^M$ gives the same for $M$-periodic combs, with
constants independent of $M$. The head geometry plays no role.

## 2. The stage operator with an entire weight

**Lemma 2.1 [proved].** Let $\Phi$ be holomorphic on a neighbourhood of $\overline{\mathbb D}$ with
$\sup_{\overline{\mathbb D}}|\Phi'|\le\Lambda_1$. Let $P(x)=\prod_{j=1}^d(x-k_j)$ with real $0\le k_j\le K$, let $0<s\le\frac12$,
$r=1-s$, $0<\kappa\le\frac14$. For $v\in H^2$ put
$$(Tv)(z):=e^{-\Phi(rz)}\big[P(\theta)(e^{\Phi}v)\big](rz).$$
Then $Tv$ is holomorphic on a neighbourhood of $\overline{\mathbb D}$ and
$$\|Tv\|_{L^2(\mathbb T)}\le1.47\,\Big(K+\frac d{\kappa s}\Big)^d e^{1.07\kappa s\Lambda_1}\,\|v\|_2 .$$

*Proof.* (This is Lemma E of `blind_reconstruction.md` with the variation of $\Phi$ bounded through $\sup|\Phi'|$ instead of
through $\sup|\operatorname{Re}\Phi|$.) $[P(\theta)(e^\Phi v)](w)$ is holomorphic for $|w|<1$, so $Tv$ is holomorphic for
$|z|<1/r$. Fix $\zeta\in\mathbb T$, $z_0=r\zeta$, $t_0=\log z_0$ (any branch; $\operatorname{Re}t_0=\log r\le-s$), and let
$W(t)=e^{\Phi(e^t)}v(e^t)$, holomorphic on $\{\operatorname{Re}t<0\}$. Under $z=e^t$, $\theta=\frac d{dt}$, so
$[P(\theta)(e^\Phi v)](z_0)=P(\frac d{dt})W(t_0)$. Put $\delta=\kappa s\le\frac18$. The closed disc $|t-t_0|\le\delta$ lies in
$\operatorname{Re}t\le-s+\kappa s<0$. Cauchy's estimate gives $|W^{(i)}(t_0)|\le i!\,\delta^{-i}\max_{|t-t_0|=\delta}|W|$. Write
$P(x)=\sum_{i=0}^dp_ix^i$; then $|p_i|=e_{d-i}(k_1,\dots,k_d)\le\binom di K^{d-i}$, and $i!\le d^i$, so
$$\Big|P\big(\tfrac d{dt}\big)W(t_0)\Big|\le\sum_{i=0}^d\binom diK^{d-i}\Big(\frac d\delta\Big)^i\max_{|t-t_0|=\delta}|W|
=\Big(K+\frac d\delta\Big)^d\max_{|t-t_0|=\delta}|W| .$$
For $|t-t_0|=\delta$ let $\xi=e^t$. Then $|\xi-z_0|=|z_0|\,|e^{t-t_0}-1|\le e^\delta-1\le1.07\delta$ (as $\delta\le\frac18$), and both
$z_0,\xi$ lie in the disc $\{|w|\le re^{\delta}\}\subset\mathbb D$ (since $\log r+\delta\le-s+\kappa s<0$), which is convex; hence
$|\Phi(\xi)-\Phi(z_0)|\le\Lambda_1|\xi-z_0|\le1.07\delta\Lambda_1$ and
$$|e^{-\Phi(z_0)}W(t)|=|e^{\Phi(\xi)-\Phi(z_0)}|\,|v(\xi)|\le e^{1.07\delta\Lambda_1}|v(\xi)| .$$
Next, $|v(\xi)|^2\le U(\xi)$, $U:=P[|v|^2]$ (subharmonicity of $|v|^2$ for $v\in H^2$). The pseudo-hyperbolic distance
$\tau=|\xi-z_0|/|1-\bar z_0\xi|$ satisfies, since $|1-\bar z_0\xi|\ge(1-|z_0|^2)-|z_0||\xi-z_0|\ge s-1.07\kappa s$,
$\tau\le\frac{1.07\kappa}{1-1.07\kappa}\le0.366$ for $\kappa\le\frac14$; Harnack's inequality for the positive harmonic $U$ gives
$U(\xi)\le\frac{1+\tau}{1-\tau}U(z_0)\le2.16\,U(z_0)$. Altogether
$$|Tv(\zeta)|^2\le2.16\Big(K+\frac d{\kappa s}\Big)^{2d}e^{2.14\kappa s\Lambda_1}\,U(r\zeta),$$
and $\int_{\mathbb T}U(r\zeta)\,dm(\zeta)=\|v\|_2^2$. Take square roots ($\sqrt{2.16}<1.47$). $\square$

## 3. Iteration over the far head and one Cauchy step for the near head

**Proposition 3.1 (smooth-weight criterion) [proved].** Let $n\ge1$, $h=\sum_{j=1}^na_jz^{k_j}+z^NB\in H^2$ as in (L\*), with
distances $m_j=N-k_j$. Suppose $h=e^{\Phi}u$ where $\Phi$ is holomorphic on a neighbourhood of $\overline{\mathbb D}$ and
$u\in H^2$. Let $\Lambda_1\ge\sup_{\overline{\mathbb D}}|\Phi'|$, $0<r_0<1$ and $T_0\ge0$. Then
$$|B(0)|\le r_0^{-T_0}\exp\Big(\sup_{|z|\le r_0}\operatorname{Re}\Phi(z)\Big)\;100^{\,n_{\rm far}}\;
\exp\Big(0.27\,\Lambda_1\sum_{j:\,m_j>T_0}\frac1{m_j}\Big)\;\|u\|_2 ,$$
where $n_{\rm far}=\#\{j:m_j>T_0\}$. Nothing is assumed about the positions $k_j$ or about any set $F$. (The same bound
holds for $n=0$, by the Cauchy step below applied to $w=z^{-N}h$, $t=0$.)

*Proof.* Call head terms with $m_j>T_0$ *far* and the others *near*.

*Grouping.* Order the far terms by decreasing distance and group them greedily: group 1 consists of the far terms with
$m_j\in(D_1/2,D_1]$, $D_1$ the largest far distance; group 2 of the remaining far terms with $m_j\in(D_2/2,D_2]$, $D_2$ the
largest remaining far distance; and so on, giving groups $g_1,\dots,g_S$ ($S\le n_{\rm far}$) of sizes $d_i\ge1$. Since
every $j\in g_i$ has $m_j>D_i/2$ and $1/m_j\ge1/D_i$,
$$\frac{d_i}{D_i}\le\sum_{j\in g_i}\frac1{m_j}. \tag{3.1}$$

*Stages.* Let $J_1=\{1,\dots,n\}$ and $J_{i+1}=J_i\setminus g_i$. Since $e^\Phi$ has no zeros, $u$ vanishes at $0$ to at
least the order $k_1$. Put $w_1=z^{-k_1}h$, $v_1=z^{-k_1}u$, $\Phi_1=\Phi$, $\mathfrak M_0=1$. For $i\le S+1$ we show by
induction the invariant

(I$_i$) $w_i=e^{\Phi_i}v_i$ with $\Phi_i(z)=\Phi(R_iz)$ for some $R_i\in(0,1]$ (so $\sup_{\overline{\mathbb D}}|\Phi_i'|\le\Lambda_1$),
$v_i\in H^2$; with $D_i:=\max_{j\in J_i}m_j$ ($D_i:=0$ if $J_i=\emptyset$), $\hat w_i(p)=0$ for $p<D_i$ unless $p=D_i-m_j$ for
some $j\in J_i$, and $\hat w_i(D_i)=\mathfrak M_{i-1}B(0)$.

(I$_1$) holds with $R_1=1$, $\|v_1\|_2=\|u\|_2$. For $i\le S$, the farthest term of $J_i$ is far (far distances exceed near
ones), so $D_i$ is the $D_i$ of the grouping and $g_i$ consists of the far $j\in J_i$ with $m_j>D_i/2$, at positions
$D_i-m_j\in[0,D_i/2)$. Let $P_i(x)=\prod_{j\in g_i}(x-(D_i-m_j))$, $s_i=\min(\frac12,d_i/D_i)$, $r_i=1-s_i$. The function
$[P_i(\theta)w_i](r_iz)$ has coefficients $P_i(p)r_i^p\hat w_i(p)$: the positions of $g_i$ are killed, and the target is
multiplied by
$$\mathfrak m_i:=P_i(D_i)r_i^{D_i}=\prod_{j\in g_i}m_j\cdot r_i^{D_i}\ge\Big(\frac{D_i}2\Big)^{d_i}4^{-s_iD_i}\ge\Big(\frac{D_i}8\Big)^{d_i},$$
using $1-s\ge4^{-s}$ on $[0,\frac12]$ and $s_iD_i\le d_i$. Let $M_i:=D_i-D_{i+1}$ with $D_{i+1}=\max_{j\in J_{i+1}}m_j$ (or $0$).
Below position $M_i$ the only possibly non-zero coefficients of $w_i$ are at positions of $g_i$, which are killed; so
$$w_{i+1}:=z^{-M_i}[P_i(\theta)w_i](r_iz),\qquad\Phi_{i+1}(z):=\Phi_i(r_iz),\qquad v_{i+1}:=z^{-M_i}T_iv_i ,$$
where $T_i$ is the operator of Lemma 2.1 for $(\Phi_i,P_i,s_i,\kappa=\frac14)$, are well defined: indeed
$[P_i(\theta)w_i](r_iz)=e^{\Phi_{i+1}(z)}(T_iv_i)(z)$, and as $e^{\Phi_{i+1}}$ has no zeros, $T_iv_i$ (holomorphic near
$\overline{\mathbb D}$) vanishes to order $M_i$, so $v_{i+1}\in H^2$ and $\|v_{i+1}\|_2=\|T_iv_i\|_2$. The coefficient of $w_{i+1}$
at $p<D_{i+1}$ is that of $[P_i(\theta)w_i](r_i\cdot)$ at $p+M_i<D_i$, which vanishes unless $p+M_i=D_i-m_j$ with
$j\in J_i\setminus g_i=J_{i+1}$, i.e. $p=D_{i+1}-m_j$; and $\hat w_{i+1}(D_{i+1})=\mathfrak m_i\mathfrak M_{i-1}B(0)=:\mathfrak M_iB(0)$.
So (I$_{i+1}$) holds with $R_{i+1}=R_ir_i$. Lemma 2.1, with
$d_i\le\lceil D_i/2\rceil\le D_i$ (the roots are distinct integers in $[0,D_i/2)$), hence $d_i/s_i=\max(2d_i,D_i)\le2D_i$ and
$K_i+4d_i/s_i\le\frac{D_i}2+8D_i$, gives
$$\frac{\|v_{i+1}\|_2}{\mathfrak m_i}\le1.47\Big(\frac{8.5D_i}{D_i/8}\Big)^{d_i}e^{0.2675\,s_i\Lambda_1}\|v_i\|_2
\le100^{d_i}\exp\Big(0.27\Lambda_1\sum_{j\in g_i}\frac1{m_j}\Big)\|v_i\|_2 ,$$
by (3.1) ($1.47\cdot68<100$, $1.47\le1.47^{d_i}$).

*Cauchy step.* After stage $S$ (or at once if $S=0$), $w:=w_{S+1}=e^{\Phi(R z)}v_{S+1}$ with $R\le1$, its target sits at the
position $t=\max\{m_j:\ m_j\le T_0\}\le T_0$ ($t=0$ if there is no near term), and $\hat w(t)=\mathfrak M_SB(0)$. For
$0<r_0<1$, $\hat w(t)r_0^t=\int_{\mathbb T}w(r_0\zeta)\bar\zeta^{\,t}dm(\zeta)$, so
$$r_0^t|\hat w(t)|\le\sup_{|z|=r_0}|e^{\Phi(Rz)}|\int|v_{S+1}(r_0\zeta)|\,dm\le\exp\Big(\sup_{|z|\le r_0}\operatorname{Re}\Phi\Big)\|v_{S+1}\|_2 .$$
Multiply the stage bounds ($\sum_id_i=n_{\rm far}$) and use $r_0^{-t}\le r_0^{-T_0}$. $\square$

*Remark 3.2.* For a weight built from $\mathbf 1_F$ with $F$ arbitrary (constructor A's $\phi$, the blind's $\varphi$) one has
only $|\Phi'(z)|\lesssim\lambda/(1-|z|)$; the stage at distance $D$ is evaluated at $1-|z|\asymp d/D$, the factor
$\exp(0.27\cdot\text{variation})$ becomes $e^{c\kappa\lambda}$ per stage, and Proposition 3.1 degenerates into Lemma M
(entropy loss). The point of Proposition 3.1 is that $\sup_{\overline{\mathbb D}}|\Phi'|$ is paid only in proportion to
$\sum 1/m_j$ over the far terms.

## 4. Theorem 1: (L\*) for every head when F contains an arc or a comb

For $M\in\mathbb N$, $\alpha\in\mathbb R$ let $A_{M,\alpha}:=\{e^{2\pi is}:\ \cos2\pi(Ms-\alpha)>0\}$: $M$ arcs of length
$\frac1{2M}$, equally spaced, $|A_{M,\alpha}|=\frac12$. For $M=1$ this is an arbitrary open arc of length $\frac12$.

**Theorem 1 [proved].** Let $n\ge1$, $h=\sum_{j=1}^na_jz^{k_j}+z^NB\in H^2$, $\|h\|_2\le1$, $0\le k_1<\dots<k_n<N$, and let
$F\subset\mathbb T$ be measurable with $|A_{M,\alpha}\setminus F|=0$ for some $M\ge1$, $\alpha\in\mathbb R$. If
$\int_F|h|^2dm\le\rho^2\le1$, then
$$|B(0)|\le\sqrt2\,(51200)^n\rho^{1/32}.$$
In particular (L\*) holds for such $F$, for **all** head patterns, with $C=\sqrt2\cdot51200<7.25\cdot10^4$ and
$\vartheta=\frac1{32}$, independently of $M$.

*Proof.* If $\rho=1$ the claim is trivial ($|B(0)|\le\|h\|\le1$), and $\rho=0$ follows from the case $\rho'>0$ by letting
$\rho'\to0$; let $0<\rho<1$, $\lambda=\log\frac1\rho$, $\mu=2\lambda$, and
$$\Phi(z):=-\frac\mu8\big(1+e^{-2\pi i\alpha}z^M\big)^2 .$$
*Boundary values.* For $z=e^{2\pi is}$ put $w=e^{-2\pi i\alpha}z^M=e^{i\phi}$, $\phi=2\pi(Ms-\alpha)$. Then
$\operatorname{Re}(1+w)^2=1+2\cos\phi+\cos2\phi=2\cos\phi\,(1+\cos\phi)$, so
$\operatorname{Re}\Phi=-\frac\mu4\cos\phi(1+\cos\phi)$: on $A_{M,\alpha}$ ($\cos\phi>0$) $\operatorname{Re}\Phi\ge-\frac\mu2$, and
off $A_{M,\alpha}$ ($\cos\phi\le0$) $\operatorname{Re}\Phi\ge0$.
*The function $u$.* $u:=e^{-\Phi}h\in H^2$ ($e^{-\Phi}$ is bounded on $\overline{\mathbb D}$) and $|u|^2=e^{-2\operatorname{Re}\Phi}|h|^2$
on $\mathbb T$. Hence, as $A_{M,\alpha}\subset F$ up to a null set,
$$\|u\|_2^2\le e^{\mu}\int_{A_{M,\alpha}}|h|^2+\int_{\mathbb T\setminus A_{M,\alpha}}|h|^2\le\rho^{-2}\rho^2+1=2 .$$
*Derivative.* $\Phi'(z)=-\frac\mu4(1+e^{-2\pi i\alpha}z^M)\,e^{-2\pi i\alpha}Mz^{M-1}$, so $\Lambda_1:=\frac{\mu M}2=\lambda M$
bounds $|\Phi'|$ on $\overline{\mathbb D}$.
*Negativity near the centre.* Let $r_0=2^{-1/M}$. For $|z|\le r_0$, $|w|\le\frac12$. The harmonic function
$\operatorname{Re}(1+w)^2$ attains its minimum over $|w|\le\frac12$ on $|w|=\frac12$, where it equals
$1+c+\frac14(2c^2-1)$ ($c=\cos\arg w$), minimal at $c=-1$ with value $\frac14$. So $\operatorname{Re}\Phi\le-\frac\mu{32}=-\frac\lambda{16}$
on $|z|\le r_0$.
*Conclusion.* Proposition 3.1 with $T_0=9Mn$: $r_0^{-T_0}=2^{9n}$, $\sum_{m_j>T_0}\frac1{m_j}<\frac n{9Mn}=\frac1{9M}$, so
$$|B(0)|\le2^{9n}e^{-\lambda/16}\,100^n\,e^{0.27\lambda M/(9M)}\sqrt2=\sqrt2\,(51200)^n\rho^{\frac1{16}-0.03}\le\sqrt2\,(51200)^n\rho^{1/32}.\ \square$$

*Remark 4.2.* (a) The head is arbitrary: dense, one-scale, lacunary ($m_j=2^j$), or any mixture. In particular, **for the
lacunary head $N-2^j$ the growth $C^n$ is achieved whenever $F$ contains an arc of length $\frac12$ or a comb**; constructor A's
numerical observation that arcs are benign for lacunary heads (§8 there) is explained. (b) The roles: far terms (distance $>9Mn$)
are killed by stages, each costing $\le100$ and together $e^{0.03\lambda}$; near terms (distance $\le9Mn$) cost $2^{9n}$ in the
Cauchy step on $|z|=2^{-1/M}$, where the weight gains $\rho^{1/16}$. (c) The exponent $\frac1{32}$ and the base are not
optimized (Cauchy on $|w|=\beta$ instead of $\frac12$ trades a smaller base for a larger exponent, up to $\vartheta\to\frac14$).

**Corollary 4.3 (arcs of any length) [proved].** If $F$ contains an arc $I$ of length $\ell\in(0,1]$ and the other hypotheses
of Theorem 1 hold, then with $m=\lceil6/\ell^2\rceil$
$$|B(0)|\le\sqrt2\,\big(100\cdot8^{m^2}\big)^n\rho^{1/(8m)} .$$
*Proof.* Rotate so that $I\supset\{|s|<\ell/2\}$ (replace $h(z)$ by $h(e^{2\pi i\beta}z)$: head structure, norms and $|B(0)|$ are
unchanged). Let $F_m(s)=\frac1m\big(\frac{\sin\pi ms}{\sin\pi s}\big)^2=\sum_{|k|<m}(1-\frac{|k|}m)e^{2\pi iks}\ge0$ (Fejér kernel),
$\gamma:=\sin^2(\pi\ell/2)\ge\ell^2$ (as $\sin\frac{\pi x}2\ge x$ on $[0,1]$), and
$\psi:=\frac1{2m}\big(F_m-\frac1{m\gamma}\big)$. For $\frac\ell2\le|s|\le\frac12$, $F_m(s)\le\frac1{m\sin^2\pi s}\le\frac1{m\gamma}$, so
$\psi\le0$ off $I$; everywhere $\psi\le F_m(0)/(2m)=\frac12$. $\Psi:=\mathcal H[\psi]=\frac1{2m}(1-\frac1{m\gamma})+\frac1m\sum_{k=1}^{m-1}(1-\frac km)z^k$
is a polynomial with $|\Psi'|\le\frac1m\sum_{k<m}k(1-\frac km)=\frac{m^2-1}{6m}\le\frac m6$ on $\overline{\mathbb D}$. For $|z|\le\frac12$,
$P_z\ge\frac13$, so $\operatorname{Re}\Psi(z)=P[\psi](z)\ge\frac1{2m}(\frac13-\frac1{m\gamma})\ge\frac1{12m}$, because $m\gamma\ge6$.
Put $\Phi=-\mu\Psi$, $\mu=2\lambda$. As in Theorem 1, $\|e^{-\Phi}h\|_2^2\le e^{2\lambda}\int_I|h|^2+\int_{\mathbb T\setminus I}|h|^2\le2$,
$\Lambda_1=\frac{\lambda m}3$, $\sup_{|z|\le1/2}\operatorname{Re}\Phi\le-\frac\lambda{6m}$. Proposition 3.1 with $r_0=\frac12$, $T_0=3m^2n$:
$|B(0)|\le2^{3m^2n}e^{-\lambda/(6m)}100^ne^{0.27\cdot\frac{\lambda m}3\cdot\frac1{3m^2}}\sqrt2$, and
$\frac1{6m}-\frac{0.03}m\ge\frac1{8m}$. $\square$

*Remark 4.4 (the tail is the whole difficulty) [proved, using Nazarov's Turán lemma].* Nazarov's Turán lemma (F. Nazarov,
Algebra i Analiz 5 (1993), no. 4): there is an absolute $A$ such that for every exponential sum $p(t)=\sum_{k=0}^nc_ke^{i\mu_kt}$
($c_k\in\mathbb C$, $\mu_k\in\mathbb R$), every interval $I$ and every measurable $E\subset I$ with $|E|>0$,
$\sup_I|p|\le(A|I|/|E|)^n\sup_E|p|$. If $B$ is constant, (L\*) holds for **every** $F$ with $|F|\ge\frac12$, with $\vartheta=1$:
by Chebyshev, $F'=\{\zeta\in F:|h(\zeta)|^2\le2\rho^2/|F|\}$ has $|F'|\ge\frac14$, and the lemma for the sum $h(e^{2\pi it})$ of
at most $n+1$ exponentials on $I=[0,1)$ gives $|B(0)|\le\sup_{\mathbb T}|h|\le(4A)^n\sup_{F'}|h|\le2(4A)^n\rho$. The same holds with
$(4A)^{n+d}$ if $B$ is a polynomial of degree $d$. So (L\*) is a Turán lemma with an arbitrary $H^2$ tail; Theorem 1 proves it
for arcs and combs. With a general tail, $\vartheta=\frac12$ already fails for $n=1$ (constructor A, Proposition 2.3).

## 5. Consequences for Q5

For $q\in\mathbb N$, $a>0$ let
$$\alpha^{(q)}_f(a):=\inf\Big\{\int_{\mathbb R\setminus E}|f|^2:\ E\subset\mathbb R\text{ a union of at most }q\text{ intervals},\ |E|\le a\Big\}
\ \ \ge\alpha_f(a).$$

**Theorem 2 [proved].** Let $f\in L^2(\mathbb R)$, $q\ge1$, and suppose there are $a_k,b_k\to\infty$ with
$e^{Ca_kb_k}\big(\alpha^{(q)}_f(a_k)+\beta_f(b_k)\big)\to0$, where
$$C>1024\log51200\approx1.11\cdot10^4\ \ (q=1),\qquad C>6144\,q^2\log\big(100\cdot8^{576q^4}\big)\ \ (\text{any }q;\ \text{this is}<7.4\cdot10^6q^6).$$
Then $f\equiv0$.

*Proof.* This is the proof of constructor A's Proposition 6.3(c) (audited: `audit_hostile.md`, `blind_reconstruction.md`) with
(L\*) replaced by Theorem 1, resp. Corollary 4.3; I only check that the set $F$ to which (L\*) is applied there is of the required
kind. Normalize $\|f\|=1$. Choose $E_k$, unions of at most $q$ intervals with $|E_k|\le a_k$ and
$\delta_{E_k}\le\alpha_f^{(q)}(a_k)+e^{-2Ca_kb_k}$, and $\Sigma_k\subset\mathbb R_-$ with $|\Sigma_k|\le b_k$ and
$\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2=\beta_f(b_k)$; put $\delta_k=\delta_{E_k}+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2$, so
$e^{Ca_kb_k}\delta_k\to0$. Fix $\lambda\in\mathbb R$ and pass to $f^{(\lambda)}$ (constructor A, §1): $E_k$ is unchanged
($|f^{(\lambda)}|=|f|$), $\Sigma_k$ becomes a set of measure $\le b_k+|\lambda|$ with the same smallness integral, and
$(f^{(\lambda)})_{E_k}{}^{\wedge}(0)=\hat f_{E_k}(\lambda)$. So let $E$ (at most $q$ intervals, $|E|\le a$), $\Sigma\subset\mathbb R_-$
($|\Sigma|\le b$) and $\delta=\delta_E+\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2\le\frac35$ be given. Periodize $f_E$ (Lemma 1.1 of
constructor A). With $M_{\rm far}=\{m\le-1:m\omega\in\Sigma\}$, $s=\#M_{\rm far}$, Lemma 1.1(c),(d),(e), (1.0) and Markov give a
$v\in[1,2]$ with $\|g\|^2\le9.6$, $\sum_{m\le-1,\,m\notin M_{\rm far}}|\hat g(m)|^2\le16\delta$ and $s\le16ab$ (each fails with
probability $\le\frac14$). Put $p=\sum_{m\ge0}\hat g(m)z^m+\sum_{m\in M_{\rm far}}\hat g(m)z^m$, $D=\max(0,-\min M_{\rm far})$ and
$h=z^Dp/\sqrt{9.6}$: then $h\in H^2$, $\|h\|_2\le1$, $h$ has at most $s$ non-zero coefficients below the target position $D$, and
$\hat h(D)=\hat g(0)/\sqrt{9.6}$. On $F:=\{g=0\}$, $p=-\sum_{m\le-1,\,m\notin M_{\rm far}}\hat g(m)z^m$, so
$\int_F|h|^2\le\rho^2:=\frac53\delta\le1$. By Lemma 1.1(b), $\{g\ne0\}$ is contained in the image $\pi(\omega E)$ of $\omega E$ in
$\mathbb T$, a union of at most $q$ arcs of total length $\le\omega a\le\frac12$. Hence $F\supset\mathbb T\setminus\pi(\omega E)$, a union of
at most $q$ arcs of total length $\ge\frac12$; one of them has length $\ge\frac1{2q}$, and for $q=1$ it is a single arc of length
$\ge\frac12$, which contains some $A_{1,\alpha}$. Theorem 1 ($q=1$), resp. Corollary 4.3 with $\ell=\frac1{2q}$, $m=24q^2$ (both
valid also for $s=0$, Proposition 3.1), give $|\hat h(D)|\le\sqrt2\,C_0^{\,s}\rho^{\vartheta}$ with $(C_0,\vartheta)=(51200,\frac1{32})$,
resp. $(100\cdot8^{576q^4},\frac1{192q^2})$. As $\omega\ge\frac1{4a}$,
$$|\hat f_E(0)|=\omega^{-1/2}|\hat g(0)|\le2\sqrt a\sqrt{9.6}\,|\hat h(D)|\le2\sqrt{19.2\,a}\;C_0^{16ab}\big(\tfrac53\delta\big)^{\vartheta/2}.$$
Back in the sequence: $|\hat f_{E_k}(\lambda)|\le2\sqrt{19.2a_k}\exp\big(16\log C_0\,(a_kb_k+a_k|\lambda|)\big)(\frac53\delta_k)^{\vartheta/2}$
for all large $k$. Constructor A's Lemma 1.4 with $c=c'=16\log C_0$ and exponent $\vartheta/2$ applies when
$C\vartheta/2>16\log C_0$, i.e. $C>32\log C_0/\vartheta$, which is the stated condition. $\square$

**Corollary 5.2 [proved].** If $|f(x)|\le\Phi(|x-x_0|)$ a.e. for some $x_0$ and some non-increasing $\Phi\ge0$ on $[0,\infty)$, and
$\liminf_{a,b\to\infty}e^{Cab}\big(2\int_{a/2}^\infty\Phi^2+\beta_f(b)\big)=0$ with $C>1.12\cdot10^4$, then $f\equiv0$. (Take
$E=[x_0-\frac a2,x_0+\frac a2]$; $2\int_{a/2}^\infty\Phi^2=\Phi_a^2$ in the notation of `NOTE.md` §2 for the rearranged majorant.)
This is the mirror image of constructor A's Corollary A.1 (decreasing majorant of $|\hat f|$ on $\mathbb R_-$): Q5 is now log-free
when **either** side has a monotone majorant, i.e. when either $E$ or $\Sigma$ can be taken to be an interval.

**Remark 5.3 (novelty; classical alternative for $q=1$) [open] (sketch).** For $q=1$, $\hat f_E$ is entire of exponential type
$\pi a$ (Paley–Wiener), is $L^2$-small on $S=J\setminus\Sigma$ for $J=[-Kb,|\lambda|]$, and $|S|\ge(K-1)b$. A Remez-type inequality
for entire functions (Kovrijkine's lemma), with a dichotomy on $\sup_J|\hat f_E|$, should give
$|\hat f_E(\lambda)|\le e^{O(ab)}\delta^{c}$ and hence Theorem 2 for $q=1$ with some absolute constant. I have not written this
out. For $q\ge2$ widely separated intervals the type of $\hat f_E$ is $\pi\operatorname{diam}E$, not $\pi|E|$, and this route does not
apply directly. Theorem 1 itself (a Turán lemma with an $H^2$ tail on an arc, Remark 4.4) needs a literature check; I know no
reference for it.

## 6. What remains: the obstruction, precisely

**Proposition 6.1 (limits of the method) [proved].** Let $F\subset\mathbb T$ be such that the interior of $E=\mathbb T\setminus F$ is
dense (e.g. $F$ closed and nowhere dense). Fix $n,N$, the head positions and $\rho$, and let $\Phi$ be continuous on
$\overline{\mathbb D}$ and holomorphic in $\mathbb D$, the same for all admissible $h$. Then
$\sup_h e^{\sup_{|z|\le r_0}\operatorname{Re}\Phi}\|e^{-\Phi}h\|_2\ge1$ for every $r_0$, the supremum over all $h$ admissible in (L\*).
So for such $F$ the bound of Proposition 3.1 is never better than the trivial bound $|B(0)|\le1$.

*Proof.* Let $K=\sup_h\|e^{-\Phi}h\|_2$ (if $K=\infty$ there is nothing to prove). For an arc $J\subset\operatorname{int}E$ and
$\eta\in(0,1)$ let $B$ be outer with $|B|=(1-\eta)|J|^{-1/2}$ on $J$ and $|B|=\eta'$ off $J$, with $\eta'\le\rho$ so small that
$\|B\|_2\le1$. Then $h=z^NB$ is admissible (all $a_j=0$, $\int_F|h|^2\le\eta'^2\le\rho^2$), and
$K^2\ge(1-\eta)^2|J|^{-1}\int_Je^{-2\operatorname{Re}\Phi}$. Shrinking $J$ to a point and letting $\eta\to0$:
$\operatorname{Re}\Phi\ge-\log K$ on $\operatorname{int}E$, hence on $\mathbb T$ by density and continuity, hence on $\overline{\mathbb D}$ by
the minimum principle. So $e^{\sup_{|z|\le r_0}\operatorname{Re}\Phi}\ge K^{-1}$, and the supremum over $h$ of the product is
$\ge K^{-1}K=1$. $\square$

Thus, for $F$ without interior, any weight that works must be discontinuous at $\partial F$. That is the rough outer weight
$\phi=-\lambda(P[\mathbf 1_F]+i\widetilde{P[\mathbf 1_F]})$ of constructor A and of the blind reconstruction, and with it Lemma 2.1
holds with $e^{1.07\kappa s\Lambda_1}$ replaced pointwise by $\exp(\operatorname{osc}\phi)$ over the Cauchy circle.

**6.2 The open case [open], and the obstruction for the method (heuristic).** Proposition 3.1 uses the weight in three ways:
(i) $\|e^{-\Phi}h\|_2\le C^n$ for all admissible $h$, which forces $\operatorname{Re}\Phi\ge-O(n)$ on $\operatorname{int}(\mathbb T\setminus F)$
(proof of Proposition 6.1), while $\operatorname{Re}\Phi$ may be $\approx-\lambda$ on $F$; (ii) the Cauchy step needs
$\operatorname{Re}\Phi\le-\vartheta\lambda$ on a whole circle $|z|=1-\sigma$ with $T_0\sigma=O(n)$; (iii) the far stages need
$\Lambda_1\sum_{m_j>T_0}1/m_j\le\vartheta\lambda/2$, so $\operatorname{Re}\Phi$ moves from $\approx-\lambda$ to $\ge-O(n)$ only over
distances $\gtrsim\lambda/\Lambda_1$. By (i)–(iii), $F$ must contain arcs whose harmonic measure seen from every point of
$|z|=1-\sigma$ is $\gtrsim\vartheta$: **$F$ must be thick, by arcs, at one scale $\sigma$**. Combs and arcs are (Theorem 1); uniformly
thick sets should be (6.3). The head never enters except through $\sum_{m_j>T_0}1/m_j\le n/T_0$, which is why lacunary heads cost
nothing extra.

The alternative is the discontinuous outer weight $-\lambda(P[\mathbf 1_F]+i\,\widetilde{P[\mathbf 1_F]})$ of constructor A and the blind
reconstruction. It satisfies (i) and (ii) for every $F$ with $|F|\ge\frac12$, but in (iii) a stage at depth $s$ near $\zeta$ costs
$\exp(c\lambda\beta_F(\zeta,s))$, where $\beta_F(\zeta,s)\in[0,1]$ is the oscillation of $P[\mathbf 1_F]$ over the hyperbolic disc at
$(1-s)\zeta$. A lacunary head has one stage per dyadic depth $s_j\asymp2^{-j}$, so this route needs
$\sum_j\beta_F(\zeta,2^{-j})=O(1)$ where $h$ carries its mass (**$\ell^1$ over the head scales**). The Littlewood–Paley identity
$\int_{\mathbb D}|\nabla P[\mathbf 1_F]|^2(1-|z|)\,dA\lesssim\|\mathbf 1_F\|_2^2$ gives only $\int_{\mathbb T}\sum_j\beta_F(\zeta,2^{-j})^2dm\lesssim1$
(**$\ell^2$**), and Cauchy–Schwarz then costs $e^{c\lambda\sqrt n}$, worse than $n^n$ in the critical window $\lambda\asymp n$. Even
one endpoint of an arc of $F$ gives $\beta_F(\zeta,s)\asymp1$ for all $s\ge\operatorname{dist}(\zeta,\partial F)$, so the discontinuous
weight loses at every scale near $\partial F$ even when $F$ is an arc; Theorem 1 avoids this by not using $P[\mathbf 1_F]$ at all.
Constructor A's entropy argument (Proposition 6.2) pays $\log n$ per scale instead.

*The remaining gap* is (L\*) for heads spread over unboundedly many scales **and** sets $F$ that are not thick by arcs at any single
scale and whose arcs (if any) are arbitrarily short: nowhere dense sets of measure $\frac12$, multi-scale porous or random
multi-scale sets, fine level sets of lacunary sums. (Corollary 4.3 handles every $F$ containing an arc of length $\ell_0$, but with
constants depending on $\ell_0$.) In Q5 terms: $\Sigma$ spread over many scales **and** a concentration set $E$ of $f$ that is not a
bounded number of intervals. For such $F$, weights continuous up to $\mathbb T$ give nothing (Proposition 6.1), and the discontinuous
weight pays $\asymp\lambda$ at every scale where $F$ oscillates.
Evidence: constructor A's exact computations (§8 there, $n\le9$) on exactly these sets show no violation of (L\*_A), and the cost
per head term decreases with $n$ for lacunary heads [numerical]. I found no counterexample, and no mechanism for one: a
counterexample would need $F$ to oscillate at $\asymp n$ head scales simultaneously, and the extremal $h$ found numerically do not
show the $\lambda$-per-scale loss.

**6.3 Uniformly thick sets [open] (detailed sketch, constants not tracked).** Let $0<c\le1$ and suppose $\mathbb T$ is partitioned
into $M\ge4$ arcs $Q_1,\dots,Q_M$ of length $\frac1M$ and each $Q_i$ contains an arc $I_i\subset F$ of length $\frac cM$, centred
at $s_i$. (Combs are the case $c=\frac12$ with equally spaced $s_i$; for $M<4$ Corollary 4.3 applies directly.) Take the Fejér kernel $F_m$ of Corollary 4.3 with $m=KM/c^2$,
$K$ a large absolute constant, and
$$\psi:=\frac1{N_0}\Big(\sum_{i=1}^MF_m(\cdot-s_i)-\kappa_0\Big),\qquad\kappa_0:=\frac{C_1M^2}{c^2m}=\frac{C_1M}K,\qquad N_0:=2\big(m+\kappa_0\big).$$
Three elementary estimates, using $|s_i-s_{i'}|\ge\max(\frac cM,\frac{|i-i'|-1}M)$ (cyclically) and $\sin\pi x\ge2x$ on $[0,\frac12]$:
(E1) off $\bigcup I_i$, $\sum_iF_m(s-s_i)\le\sum_i\frac1{4m|s-s_i|^2}\le\kappa_0$, so $\psi\le0$ off $F$; and $\psi\le\frac12$ everywhere.
(E2) Each $F_m(\cdot-s_i)$ has mass $\ge\frac12$ within $\frac1M$ of $s_i$ (as $\int_{|s|>\delta}F_m\le\frac1{2m\delta}$), and for
$1-|z|\ge\frac2M$ the Poisson kernel varies by a factor $\le(1+2\pi)^2$ over $Q_i\cup\{|s-s_i|\le\frac1M\}$; hence
$P[\sum_iF_m(\cdot-s_i)](z)\ge\frac M2(1+2\pi)^{-2}$ and $P[\psi](z)\ge c_5:=c^2/(16K(1+2\pi)^2)$ on $|z|\le1-\frac2M$, once
$K\ge4C_1(1+2\pi)^2$. (E3) On $\mathbb T$, $|\mathcal H[\psi]'|\le\frac1{2\pi}(|\psi'|+|\widetilde{\psi'}|)$, and the closed forms
$\widetilde{F_m}(s)=\cot\pi s-\frac{\sin2\pi ms}{2m\sin^2\pi s}$, $F_m(s)=\frac{\sin^2\pi ms}{m\sin^2\pi s}$ give
$|F_m'|,|\widetilde{F_m}'|\lesssim\min(m^2,s^{-2})$; at most one $s_i$ lies within $\frac1m$ of any point, so
$\sup_{\overline{\mathbb D}}|\mathcal H[\psi]'|\lesssim(m^2+M^2/c^2)/N_0\lesssim m$. Then $\Phi=-2\lambda\mathcal H[\psi]$ satisfies
$\|e^{-\Phi}h\|_2^2\le2$, $\Lambda_1\lesssim\lambda m$ and $\sup_{|z|\le1-2/M}\operatorname{Re}\Phi\le-2c_5\lambda$, and Proposition 3.1
with $r_0=1-\frac2M$, $T_0\asymp mn/c_5$ gives $|B(0)|\le\sqrt2\,C(c)^n\rho^{c_5}$ with $\log C(c)\lesssim K^2/c^4$. What remains to
make this [proved] is to track $C_1$ and the implied constants in (E1)–(E3). This covers every $F$ that is thick by arcs at one scale,
but not the multi-scale sets of 6.2.

**6.4 Dual sufficient condition [proved].** Let $W=\bar z^{\,N}h$ on $\mathbb T$, so $W=\sum_ja_j\bar z^{\,m_j}+B$ and $|W|=|h|$. For
$\psi\in H^2$ with $\psi(0)=1$ and $\hat\psi(m_j)=0$ for all $j$: $\int_{\mathbb T}W\psi\,dm=\sum_ja_j\hat\psi(m_j)+(B\psi)(0)=B(0)$.
Hence $|B(0)|\le\rho\|\psi\|_{L^2(F)}+\|\psi\|_{L^2(\mathbb T\setminus F)}$, and (L\*) follows (with $2C^n$) if for all $F$, $\rho$ and
distance sets there is such a $\psi$ with $\|\psi\|_2\le C^n\rho^{\vartheta-1}$ and $\|\psi\|_{L^2(\mathbb T\setminus F)}\le C^n\rho^\vartheta$.
(The converse should follow from Lagrange duality for the two quadratic constraints; not checked [open].) Note that $\psi$ depends
only on $F$, $\rho$ and $\{m_j\}$, not on $h$; this is the extremal problem behind constructor A's Gram-matrix computations.

## 7. Routes tried for sets without arcs [failed]

- *Spectral avoidance.* For lacunary distances $m_j=2^j$, no $m_j$ lies in $3\mathbb Z$, so $\psi(z)=g(z^3)$ satisfies the dual
  constraints for free. Then $\|\psi\|_{L^2(\mathbb T\setminus F)}^2\le\int_{\mathbb T\setminus G}|g|^2$ whenever $F\supset T_3^{-1}(G)$
  ($T_3z=z^3$), and an outer $g$ gives $|B(0)|\le2\rho^{|G|}$, with **no dependence on $n$** [proved]. But a general $F$ (an arc, for
  instance) contains no set $T_3^{-1}(G)$ with $|G|>0$, since $T_3$ maps every arc of length $\ge\frac13$ onto $\mathbb T$ [failed for
  general $F$]. The same holds with $3$ replaced by any $q$ with $q\nmid m_j$ for all $j$.
- *Riesz-product and iterated dual corrections* (start from the two-constants extremal $\psi_0$ and correct $\hat\psi(m_j)$ one at a
  time): the correction coefficients grow exponentially with the number of corrections already made, because each correction
  re-creates the earlier coefficients at size $\asymp\lambda$ [failed].
- *Subtracting $h(0)\Omega$* (the extremal outer function) to remove the dominant part before the next stage: this destroys the
  sparse-head structure of the remainder [failed].
- *Turán at radius $r$* (Remark 4.4 applied to $h(rz)$, the tail being small at radius $r$): this controls only terms at distance
  $\gg1/(1-r)$; iterating over the scales loses a constant in the exponent per scale [failed].
- *Square-function control of the rough weight* (6.2): best possible cost $e^{c\lambda\sqrt n}$ [failed].

## 8. Claims (for the NOTE §6 ledger)

1. Lemma 2.1 (stage operator with a weight holomorphic across $\mathbb T$) [proved].
2. Proposition 3.1 (smooth-weight criterion, every head) [proved].
3. Theorem 1: (L\*) for every head whenever $F$ contains an arc of length $\frac12$ or a comb $A_{M,\alpha}$:
   $|B(0)|\le\sqrt2\cdot51200^n\rho^{1/32}$, uniformly in $M$ [proved]. In particular the lacunary head $N-2^j$ achieves $C^n$ for such
   $F$ [proved].
4. Corollary 4.3: arcs of length $\ell$: $|B(0)|\le\sqrt2(100\cdot8^{m^2})^n\rho^{1/(8m)}$, $m=\lceil6/\ell^2\rceil$ [proved].
5. Remark 4.4: for constant (or polynomial) tail $B$, (L\*) holds for every $F$ with $\vartheta=1$ (Nazarov's Turán lemma) [proved].
6. Theorem 2: Q5 log-free when $\alpha_f$ is replaced by $\alpha^{(q)}_f$ (concentration sets = unions of $\le q$ intervals), constant
   $>1.12\cdot10^4$ for $q=1$ and $>7.4\cdot10^6q^6$ in general; Corollary 5.2 (radially decreasing majorant of $|f|$) [proved].
7. Proposition 6.1: weights continuous up to $\mathbb T$ give nothing when $\operatorname{int}(\mathbb T\setminus F)$ is dense [proved].
8. Dual sufficient condition 6.4 [proved]; spectral avoidance gives $2\rho^{|G|}$ when $F\supset T_q^{-1}(G)$, $q\nmid m_j$ [proved].
9. (L\*) for multi-scale heads and $F$ oscillating at many head scales (the remaining case) [open]; uniformly thick $F$ [open] (sketch).

