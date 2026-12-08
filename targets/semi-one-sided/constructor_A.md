STATUS (2026-12-08 05:58 UTC): constructor A, pass 1, complete.
- Written: §§0–8 (setup, lower bounds, Theorems A–D, Corollary D.2, the missing lemma (L\*), the $1/n!$ warning, failed routes,
  numerics as evidence only).
- Checked: §§1–6 self-checked once; nothing has been independently audited.
- Ledger: `NOTE.md` §6.

# Constructor A — semi-one-sided uniqueness without the logarithm (P005-Q5, N134)

Author: Curated by Paata Ivanisvili.

Conventions as in `NOTE.md` §2: $\hat f(\xi)=\int f(x)e^{-2\pi i\xi x}dx$, $\mathbb T=\mathbb R/\mathbb Z$ with normalized Lebesgue
measure $m$ (also written $|\cdot|$), $z=e^{2\pi it}$, $H^2=H^2(\mathbb D)$, $G(h)=\exp\int_{\mathbb T}\log|h|\,dm$,
$\theta=z\frac{d}{dz}$ (so $\theta z^k=kz^k$), $h_r(z)=h(rz)$. Tags: [proved] = full proof written here (not yet audited);
[proved-sketch] = argument complete in outline, bookkeeping not fully checked; [conditional on X]; [numerical]; [failed]; [open].
Nothing here is "proved" in the protocol sense until audited and blind-reconstructed.

## 0. Summary of this pass

| # | Statement | Tag |
|---|---|---|
| 2.1 | Gaussian: any admissible constant in Q5 must be $>\pi$ | [proved] |
| 2.3 | Lemma 2.5 of the source is sharp for $n=1$: the factor $1+\log\frac1G$ cannot be replaced by a constant | [proved] |
| 3.1 | **Theorem A** (near case): if $\liminf_{a,\Lambda\to\infty}e^{Ca\Lambda}\bigl(\Phi_a^2+\int_{-\infty}^{-\Lambda}|\hat f|^2\bigr)=0$ with $C>48\log2$, then $f\equiv0$. In particular Q5 holds (log-free) when $\lvert\hat f\rvert$ has a decreasing majorant on $\mathbb R_-$ | [proved] |
| 4.2 | **Theorem B**: the logarithm is charged only to the part of $\Sigma$ beyond the near window; log-free if that part has measure $O(b/\log ab)$; recovers Theorem 2.4 with $64+\varepsilon$ | [proved] |
| 5.1 | **Lemma C** (new, one-shot Euler operator): an $H^2$ function small on half the circle, with $d$ head terms at distance $\ge\eta N$ below the target position $N$, has target coefficient $\le7\rho^{1/4}(32/\eta)^d$ — no logarithm | [proved] |
| 5.3 | **Theorem C**: Q5-type uniqueness, log-free, when the far part of $\Sigma$ lies in one $\eta$-scale $[-T,-\eta T]$ | [proved] |
| 6.1 | **Theorem D**: far part in $q$ occupied $\eta$-adic scales: loss $(Cq/\eta)^{Cab}$; gives $e^{Cab\log\log ab}$ when $\Sigma\subset[-b(ab)^K,0)$ | [proved] (bookkeeping self-checked once) |
| 6.1′ | **Corollary D.2**: log-free when the far part of $\Sigma$ meets at most $q_0$ $\eta$-adic scales (any structure inside each scale); $C>64\kappa\log2+784\log(19600q_0^2/\eta)$ | [proved] |
| 6.2 | Missing lemma (L\*) ($C^n$ instead of $n^n$ in Lemma 2.5, smallness form) ⇒ Q5 | [proved] (reduction); (L\*) itself [open] |
| 6.2′ | Lemma 2.5 with an extra $1/n!$ is false in general (flat polynomial); restricted to $\log\frac1G\ge An$ it would imply Q5 | [proved] (both); the restricted form [open] |
| 8 | Exact extremal constant of the head problem: no violation of (L\*_A) found ($n\le9$; dense, lacunary, one-scale heads; arcs, porous and random multi-scale $F$); the example of Proposition 2.3 is asymptotically extremal for $n=1$ | [numerical] |

## 1. Common set-up

Throughout $f\in L^2(\mathbb R)$, $\|f\|_2=1$, $a>0$, $E\subset\mathbb R$ with $|E|\le a$, $f_E=f\chi_E$, and
$\delta_E=\int_{\mathbb R\setminus E}|f|^2=\|f-f_E\|_2^2$. Since $\hat f_E=\hat f-\widehat{(f-f_E)}$ and $|x+y|^2\le2|x|^2+2|y|^2$,
for every measurable $S\subset\mathbb R$
$$\textstyle\int_S|\hat f_E|^2\le2\int_S|\hat f|^2+2\delta_E. \tag{1.0}$$

**Lemma 1.1 (random periodization; Nazarov's construction, constants rechecked) [proved].** Let $\varepsilon=1/(4a)$, $v$
uniform on $[1,2]$, $\omega=\varepsilon v$, and $g(t)=\omega^{-1/2}\sum_{k\in\mathbb Z}f_E((t+k)/\omega)$ on $\mathbb T$. Then
(a) $\hat g(m)=\omega^{1/2}\hat f_E(m\omega)$, $m\in\mathbb Z$;
(b) $|\{t\in\mathbb T: g(t)\ne0\}|\le\omega a\le\frac12$ for every $v$;
(c) $\mathbb E\|g\|_{L^2(\mathbb T)}^2\le 2+\frac38<2.4$;
(d) for measurable $S\subset\mathbb R$: $\mathbb E\sum_{m\ne0,\ m\omega\in S}|\hat g(m)|^2\le2\int_S|\hat f_E|^2$;
(e) $\mathbb E\,\#\{m\ne0:\ m\omega\in S\}\le|S|/\varepsilon=4a|S|$.

*Proof.* $f_E\in L^1$ ($\|f_E\|_1\le\sqrt a$), so the series converges in $L^1(\mathbb T)$ and unfolding gives
$\hat g(m)=\omega^{-1/2}\int_{\mathbb R}f_E(s/\omega)e^{-2\pi ims}ds=\omega^{1/2}\hat f_E(m\omega)$: (a). $\{g\ne0\}$ is contained in
the image of $\omega E$ in $\mathbb T$, of measure $\le\omega|E|\le2\varepsilon a=\frac12$: (b).
*Weight bound.* For $x>0$ with $x,x/2\notin\mathbb Z$: $\sum_{x/2<m<x}\frac1m\le1$ and $x\sum_{x/2<m<x}\frac1{m^2}\le2$
($m$ integer). Indeed let $m_0<\dots<M$ be these integers; $M<x<2m_0$, so $M\le2m_0-1$. If $m_0=1$ the only term is $m=1$ and
$x<2$. If $m_0\ge2$: $\sum1/m\le\frac1{m_0}+\log\frac{2m_0-1}{m_0}\le\frac12+\log\frac32<1$ (the middle expression decreases in
$m_0$); and with $\frac1{m^2}<\frac1{m-1/2}-\frac1{m+1/2}$, $x\sum\frac1{m^2}\le\frac x{m_0-1/2}-\frac x{x+1/2}$, increasing in $x$,
so $\le\frac{4m_0}{2m_0-1}-\frac{4m_0}{4m_0+1}=\frac{8m_0(m_0+1)}{8m_0^2-2m_0-1}\le2$ for $m_0\ge2$.
Now for $m\ge1$ substitute $\xi=m\varepsilon v$ ($dv=d\xi/(m\varepsilon)$, $\omega=\xi/m$):
$\mathbb E\,\omega|\hat f_E(m\omega)|^2\chi_S(m\omega)=\int_{m\varepsilon}^{2m\varepsilon}\frac{\xi}{m^2\varepsilon}|\hat f_E(\xi)|^2\chi_S(\xi)d\xi$;
summing over $m$, the weight at $\xi>0$ is $x\sum_{x/2\le m\le x}m^{-2}$ with $x=\xi/\varepsilon$, which is $\le2$ for a.e. $\xi$.
Negative $m$ are symmetric. This gives (d), and (c) after adding the $m=0$ term
$\mathbb E\,\omega|\hat f_E(0)|^2=\frac32\varepsilon|\hat f_E(0)|^2\le\frac32\varepsilon a=\frac38$ (and $\|\hat f_E\|_2\le1$). Similarly
$\sum_{m\ge1}\mathbb P(m\omega\in S)=\int_{S\cap(0,\infty)}\sum_{x/2\le m\le x}\frac1{m\varepsilon}d\xi\le|S\cap(0,\infty)|/\varepsilon$: (e). ∎

**Lemma 1.2 (geometric means from smallness on a large set) [proved].** Let $h$ be measurable on $\mathbb T$, $\int|h|^2\le1$,
$F\subset\mathbb T$, $|F|=\nu\ge\frac12$, $\int_F|h|^2\le\rho^2\le1$. Then $G(h)\le\sqrt2\,\rho^{1/2}$, and for $0<\beta\le\rho$,
$\exp\int\log\max(|h|,\beta)\le\sqrt3\,\rho^{1/2}$.

*Proof.* Jensen on $F$ and on $F^c$: $\int\log|h|^2\le\nu\log\frac{\rho^2}\nu+(1-\nu)\log\frac1{1-\nu}\le\nu\log\rho^2+\log2\le
\log\rho+\log2$. With $\beta$: $\max(|h|^2,\beta^2)\le|h|^2+\rho^2$, so $\int\log\max(|h|,\beta)^2\le\nu\log\frac{\rho^2(1+\nu)}\nu
+(1-\nu)\log\frac{2-\nu}{1-\nu}=\nu\log\rho^2+\nu\log(1+\frac1\nu)+(1-\nu)\log(1+\frac1{1-\nu})\le\log\rho+\log3$, the last step by
concavity of $\log$ (weights $\nu,1-\nu$: $\le\log(\nu+1+1-\nu+1)$). ∎

**Lemma 1.3 (Poisson bound at radius 1/2; "dense case") [proved].** (i) If $\phi_1\in L^1(\mathbb T)$ is real and $|w|\le\frac12$,
then $P[\phi_1](w)\le\frac83\int\phi_1^++\frac13\int\phi_1$. (ii) If $h\in H^2$, $\|h\|_2\le1$, then for all $L\ge0$
$$|\hat h(L)|\le2^L\max_{|z|=1/2}|h(z)|\le2^L e^{4/(3e)}G(h)^{1/3},\qquad e^{4/(3e)}<1.634 .$$
*Proof.* (i) The Poisson kernel at $|w|\le\frac12$ lies in $[\frac13,3]$, so $P[\phi_1](w)\le3\int\phi_1^+-\frac13\int\phi_1^-$ and
$\int\phi_1^-=\int\phi_1^+-\int\phi_1$. (ii) $\log|h|\le P[\log|h|]$ in $\mathbb D$ (inner–outer factorization), and
$\int\log^+|h|\le\int|h|^2/(2e)\le1/(2e)$ because $\log x\le x^2/(2e)$; then (i) and Cauchy's estimate on $|z|=\frac12$. ∎

**Lemma 1.4 (pointwise bounds ⇒ uniqueness) [proved].** Let $a_k,b_k\to\infty$, $E_k$ with $|E_k|\le a_k$ and $\delta_{E_k}\to0$.
Suppose that for every fixed $\lambda\in\mathbb R$ and all large $k$,
$|\hat f_{E_k}(\lambda)|\le A\sqrt{a_k}\exp\bigl((c+o(1))a_kb_k+c'a_k|\lambda|\bigr)\delta_k^{\vartheta}$ with $\delta_k\ge\delta_{E_k}$
and $e^{Ca_kb_k}\delta_k\to0$, where $C\vartheta>c$. Then $f\equiv0$.
*Proof.* The bound is $A\exp(\frac12\log a_k+(c-C\vartheta+o(1))a_kb_k+c'a_k|\lambda|)(e^{Ca_kb_k}\delta_k)^\vartheta\to0$ since
$b_k\to\infty$. So $\hat f_{E_k}\to0$ pointwise, while $\hat f_{E_k}\to\hat f$ in $L^2$; hence $\hat f=0$ a.e. ∎

Modulation. For $\lambda\in\mathbb R$ put $f^{(\lambda)}(x)=f(x)e^{-2\pi i\lambda x}$; then $\widehat{f^{(\lambda)}}(\xi)=\hat f(\xi+\lambda)$,
$(f^{(\lambda)})_E{}^{\wedge}(0)=\hat f_E(\lambda)$, $\delta_E$ is unchanged, and the "large" set $\Sigma\subset\mathbb R_-$ becomes
$\Sigma^{(\lambda)}=(\Sigma-\lambda)\cup[-\lambda,0)$ for $\lambda>0$ and $\Sigma^{(\lambda)}=(\Sigma+|\lambda|)\cap\mathbb R_-$ for $\lambda<0$
(same smallness integral). So it suffices to bound $|\hat f_E(0)|$ and to track how the geometry of $\Sigma$ changes.

## 2. Lower bounds and sharpness checks

**Proposition 2.1 (Gaussian threshold) [proved].** If Q5 holds with constant $C$, then $C>\pi$. More precisely, for
$f(x)=e^{-\pi x^2}$ one has $\liminf_{a,b\to\infty}e^{\pi ab}(\alpha_f(a)+\beta_f(b))=0$.
*Proof.* $|\{|f|>y\}|=2\sqrt{\log(1/y)/\pi}$, so $f^*(t)=e^{-\pi t^2/4}$ and $\alpha_f(a)=\int_a^\infty e^{-\pi t^2/2}dt\le
\frac{e^{-\pi a^2/2}}{\pi a}$. On $\mathbb R_-$, $\hat f=e^{-\pi\xi^2}$ has rearrangement $e^{-\pi t^2}$, so
$\beta_f(b)=\int_b^\infty e^{-2\pi t^2}dt\le\frac{e^{-2\pi b^2}}{4\pi b}$. With $a=2b$: $e^{\pi ab}(\alpha_f+\beta_f)\le
\frac1{2\pi b}+\frac1{4\pi b}\to0$. ∎
Remarks. Dilations $e^{-\pi x^2/s^2}$ and modulations give the same threshold ($ab$ is dilation invariant). The two-sided analogue
(Corollary 2.3 of the source) has Gaussian threshold $\pi/2$ (both rearrangements $e^{-\pi t^2/4}$, $a=b$). For Gaussian
majorant classes $\alpha\lesssim e^{-2Aa^2}$, $\beta\lesssim e^{-2Bb^2}$, Q5 with constant $C$ gives uniqueness for
$AB>C^2/4$ (take $a/b=\sqrt{B/A}$), and the Gaussian has $AB=\pi^2/4$.

**Proposition 2.2 (no uniform inequality) [proved].** For fixed $a,b$ there is no $K<\infty$ with
$\|f\|^2\le K(\alpha_f(a)+\beta_f(b))$ for all $f$: see `NOTE.md` §2 Remark (i) (outer $f\in H^2(\mathbb C_+)$ with modulus
$1$ on $[-a/2,a/2]$ and $\eta/(1+x^2)$ elsewhere; $\beta_f=0$, $\alpha_f(a)\le\eta^2\pi$, $\|f\|^2\ge a$).

**Proposition 2.3 (Lemma 2.5 is sharp for $n=1$) [proved].** For every $G\in(0,1)$ there is $h\in H^2$ with $\|h\|_2=1$,
$G(h)=h(0)=G$ and $|\hat h(1)|=\frac4\pi G(\log\frac1G+K)\ge\frac4\pi G\log\frac1G$, where $K\in(0,\frac12\log2)$. Hence in Lemma
2.5 for $n=1$ ($|c_1|\le e(1+\log\frac1G)G$) the factor $1+\log\frac1G$ cannot be replaced by an absolute constant; the ratio of
the example to the bound tends to $4/(\pi e)\approx0.47$ as $G\to0$. Replacing $h(z)$ by $h(z^m)$ gives the same with an
arbitrary gap $m$.
*Proof.* Let $A=\{e^{2\pi it}:|t|<\frac14\}$ (half circle), $L>0$, $K=\frac12\log(2-e^{-2L})$, and $h$ outer with $|h|=e^{-L}$ on
$A$ and $e^K$ on $\mathbb T\setminus A$. Then $\|h\|^2=\frac12(e^{-2L}+e^{2K})=1$, $h(0)=G(h)=e^{(K-L)/2}=:G$, and
$h'(0)=2h(0)\int\bar\zeta\log|h|\,dm=2G\bigl(-\frac L\pi-\frac K\pi\bigr)$ since $\int_A\bar\zeta\,dm=\frac1\pi=-\int_{A^c}\bar\zeta\,dm$.
As $L=2\log\frac1G+K$, $|h'(0)|=\frac4\pi G(\log\frac1G+K)$. $L\mapsto G$ is a bijection onto $(0,1)$. ∎
Consequence for strategy. A proof that applies $n$ times a one-coefficient step of the form "$G(\text{new})\le C\,G(\text{old})$"
is impossible; this is why Lemma 2.5 loses $(\log\frac1G)^n$, i.e. $n^n$ after optimizing the Hölder exponent. Note that the
example does **not** contradict a bound $|c_1|\le C G^{\vartheta}$ with $\vartheta<1$; the open question is the growth in $n$
(`NOTE.md` F3, F7). In the smallness form ($\int_A|h|^2=\rho^2=\frac12e^{-2L}$) the example has
$|\hat h(1)|\asymp\rho^{1/2}\log\frac1\rho$, so the exponent $\frac12$ cannot be kept but any $\vartheta<\frac12$ can.

## 3. Theorem A: the near case is log-free

Let $\tau(\Lambda):=\int_{-\infty}^{-\Lambda}|\hat f|^2$.

**Proposition 3.0 [proved].** Let $\|f\|=1$, $|E|\le a$, $\Lambda\ge0$, $\delta:=\delta_E+\tau(\Lambda)\le\frac12$. Then
$$|\hat f_E(0)|\le 12\sqrt a\;2^{4a\Lambda}\,\delta^{1/12}.$$
*Proof.* Periodize as in Lemma 1.1 and let $L=\lfloor4a\Lambda\rfloor$. If $m\le-L-1$ then $|m|\omega\ge|m|/(4a)>\Lambda$, so
$m\omega\in S:=(-\infty,-\Lambda)$; by Lemma 1.1(d) and (1.0), $\mathbb E\sum_{m<-L}|\hat g(m)|^2\le2\int_S|\hat f_E|^2\le4\delta$.
By Markov and Lemma 1.1(c), with probability $\ge\frac12$ both $\|g\|^2\le9.6$ and $\sum_{m<-L}|\hat g(m)|^2\le16\delta$; fix such
$v$. Put $p=\sum_{m\ge-L}\hat g(m)e^{2\pi imt}$ and $h=z^Lp/\sqrt{9.6}\in H^2$. Then $\|h\|\le1$, $\hat h(L)=\hat g(0)/\sqrt{9.6}$,
and on $F=\{g=0\}$ ($|F|\ge\frac12$) we have $p=-\sum_{m<-L}\hat g(m)e^{2\pi imt}$, so $\int_F|h|^2\le\rho^2:=16\delta/9.6\le1$.
Lemma 1.2: $G(h)\le\sqrt2\rho^{1/2}$. Lemma 1.3(ii): $|\hat h(L)|\le2^L\cdot1.634\cdot(\sqrt2\rho^{1/2})^{1/3}$. Finally
$|\hat f_E(0)|=\omega^{-1/2}|\hat g(0)|\le2\sqrt a\sqrt{9.6}\,|\hat h(L)|\le2\sqrt a\cdot3.10\cdot1.634\cdot2^{1/6}(5/3)^{1/12}\,
2^L\delta^{1/12}\le12\sqrt a\,2^{4a\Lambda}\delta^{1/12}$. ∎

**Theorem A [proved].** Let $\Phi$ majorize $|f|$ in distribution on $\mathbb R$. If
$\liminf_{a,\Lambda\to+\infty}e^{Ca\Lambda}\bigl(\Phi_a^2+\int_{-\infty}^{-\Lambda}|\hat f|^2\bigr)=0$ for some $C>48\log2\ (\approx33.3)$,
then $f\equiv0$.
*Proof.* Normalize $\|f\|=1$ (if $f\ne0$). Take $a_k,\Lambda_k\to\infty$ along which the expression tends to $0$, and $E_k$ with
$|E_k|\le a_k$, $\delta_{E_k}\le\Phi_{a_k}^2$ (`NOTE.md` §2). For fixed $\lambda>0$ apply Proposition 3.0 to $f^{(\lambda)}$ with
$\Lambda_k+\lambda$ (its tail $\int_{-\infty}^{-\Lambda_k-\lambda}|\hat f(\xi+\lambda)|^2d\xi=\tau(\Lambda_k)$); for $\lambda<0$ use
$\Lambda_k$ (tail $\tau(\Lambda_k+|\lambda|)\le\tau(\Lambda_k)$). This gives
$|\hat f_{E_k}(\lambda)|\le12\sqrt{a_k}\,2^{4a_k(\Lambda_k+|\lambda|)}\delta_k^{1/12}$, $\delta_k=\Phi_{a_k}^2+\tau(\Lambda_k)$.
Lemma 1.4 with $b_k=\Lambda_k$, $c=4\log2$, $\vartheta=\frac1{12}$ applies since $C/12>4\log2$. ∎

**Corollary A.1 (pointwise monotone majorant of $\hat f$ on $\mathbb R_-$) [proved].** If $\Phi$ majorizes $|f|$ in distribution
on $\mathbb R$ and $\Psi$ is decreasing with $|\hat f(\xi)|\le\Psi(|\xi|)$ for a.e. $\xi<0$, then
$\liminf_{a,b\to\infty}e^{Cab}(\Phi_a^2+\Psi_b^2)=0$ with $C>48\log2$ implies $f\equiv0$. (Such $\Psi$ majorizes $|\hat f|$ in
distribution on $\mathbb R_-$, so this is a sub-case of Theorem 2.4's hypotheses, in which the logarithm is removed.)
*Proof.* $\tau(b)=\int_{-\infty}^{-b}|\hat f|^2\le\int_b^\infty\Psi^2=\Psi_b^2$. ∎

**Corollary A.2 [proved].** More generally, if $\tau(\kappa b)\le K\,\beta_f(b)$ for all large $b$ (the large values of $\hat f$ on
$\mathbb R_-$ stay within distance $\kappa b$ of the origin, up to the $L^2$ error), then Q5 holds for $f$ with every
$C>48\kappa\log2$.

Remarks. (1) Optimizing the free parameters (the measure $1-\vartheta_0$ of $F$ via $\varepsilon=\vartheta_0/(2a)$, and the radius
$r$ in Lemma 1.3) gives the condition $C>4\log(1/r)(1+r)/(\vartheta_0(1-\vartheta_0)(1-r))$, whose infimum is $32$
($\vartheta_0=\frac12$, $r\to1$); the gap to the Gaussian threshold $\pi$ is a factor $\approx10$ (this remark is a
computation only, [proved-sketch]). (2) Nothing about the structure of $E$ is used; only $|F|\ge\frac12$.

## 4. Theorem B: the logarithm is paid only for the far part of $\Sigma$

**Lemma 4.0 (Nazarov's step; source lines 2412–2504) [proved there; rechecked].** Let $h\in H^2$, $\|h\|_2\le1$, $G(h)\le G\le1$,
$N\ge1$, $r^2=\frac{N-1}{N+1}$ and $\Phi_rh:=(1-r^2)(h')_r$. Then (i) $\|\Phi_rh\|_2\le\|h\|_2$; (ii) the coefficient of
$z^{k-1}$ in $\Phi_rh$ is $\mu_k\hat h(k)$, $\mu_k=k(1-r^2)r^{k-1}$, and $\mu_N\ge2/e$; (iii)
$G(\Phi_rh)\le G':=\min\{1,2(1+\log\frac1G)G\}$.
*Proof (check).* (i) $\Phi_rh(z)=\int_{\mathbb T}\frac{(1-r^2)\zeta}{(\zeta-rz)^2}h(\zeta)dm(\zeta)$ and the modulus of the kernel is
the Poisson kernel at $rz$. Also $\int\frac{(1-r^2)\zeta}{(\zeta-rz)^2}\bar\zeta^{\,j}dm=0$ for $j\ge0$ (expand
$(1-r^2)\sum_k(k+1)(rz)^k\zeta^{-k-1}$), so $\Phi_r\psi=2\Phi_r[\mathrm{Re}\,\psi]$ (kernel applied to $\mathrm{Re}\,\psi$) and
$\|\Phi_r\psi\|_1\le2\|\mathrm{Re}\,\psi\|_1$ for analytic $\psi$. (ii) With $t=\frac2{N+1}\in(0,1]$:
$\log\mu_N=\log(1-\frac t2)+(\frac1t-1)\log(1-t)=-1+\sum_{j\ge2}t^j\bigl(\frac1{j(j+1)}-\frac1{j2^j}\bigr)\ge-1$ (the $j=1$
coefficient vanishes, the others are $\ge0$ as $2^j\ge j+1$; $N=1$ gives $\mu_1=1$). (iii) Choose $\beta\in[0,1]$ with
$\int\log\max(|h|,\beta)=\log G$, $\phi_1=\log\max(|h|,\beta)$ on $\mathbb T$, $\phi$ its Herglotz extension ($\mathrm{Im}\,\phi(0)=0$),
$u=he^{-\phi}$, $\|u\|_\infty\le1$. Then $\Phi_rh=(\Phi_ru+(\Phi_r\phi)u_r)e^{\phi_r}$, $G(e^{\phi_r})=e^{\phi_1(0)}=G$, and
$G(\Phi_ru+(\Phi_r\phi)u_r)\le1+2\|\phi_1\|_1\le1+2(\log\frac1G+\frac1e)<2(1+\log\frac1G)$, using
$\int\phi_1^+=\int\log^+|h|\le\frac1{2e}$. Also $G(\Phi_rh)\le\|\Phi_rh\|_2\le1$. ∎

**Lemma 4.1 (block form of Lemma 2.5) [proved].** Let $h\in H^2$, $\|h\|_2\le1$, $G(h)\le G\le1$, and
$h=\sum_{j=1}^sa_jz^{k_j}+z^KB$ with $0\le k_1<\dots<k_s<K$, $B\in H^2$. Then for every $L\ge0$
$$|\hat B(L)|\le\bigl(\tfrac e2\bigr)^s\,2^L\,e^{4/(3e)}\Bigl(2^s\bigl(1+\log\tfrac1G\bigr)^sG\Bigr)^{1/3}.$$
*Proof.* Induction on $s$. $s=0$: $B=z^{-K}h\in H^2$, $\|B\|\le1$, $G(B)=G(h)$; Lemma 1.3(ii) applied to $B$. Step: divide by
$z^{k_1}$ (norm, $G$ and the structure are unchanged; rename $k_j-k_1\to k_j$, $K-k_1\to K$), so $k_1=0$; apply Lemma 4.0 with
$N=K+L$, the current position of the target. $g=\Phi_rh$ has $\|g\|\le1$, $G(g)\le G'$, and $g=\sum_{j\ge2}\mu_{k_j}a_jz^{k_j-1}+z^{K-1}B_1$ with
$\hat B_1(l)=\mu_{K+l}\hat B(l)$; the constant term $a_1$ is killed. By induction,
$\mu_{K+L}|\hat B(L)|=|\hat B_1(L)|\le(\frac e2)^{s-1}2^Le^{4/(3e)}(2^{s-1}(1+\log\frac1{G'})^{s-1}G')^{1/3}$, and
$G\le G'\le2(1+\log\frac1G)G$ gives $1+\log\frac1{G'}\le1+\log\frac1G$. Divide by $\mu_{K+L}\ge\frac2e$. ∎
(The point compared with Lemma 2.5: the block $z^KB$ costs only $2^L$, however long it is and however far it sits above the head.)

**Proposition 4.2 [proved].** Let $\|f\|=1$, $|E|\le a$, $\Lambda\ge0$, $\Sigma_{\rm far}\subset(-\infty,-\Lambda)$ measurable,
$\delta:=\delta_E+\int_{(-\infty,-\Lambda)\setminus\Sigma_{\rm far}}|\hat f|^2\le\frac1{20}$. Then
$$|\hat f_E(0)|\le12\sqrt a\,2^{4a\Lambda}\,\delta^{1/12}\Bigl[\tfrac e2\bigl(2+\tfrac12\log\tfrac1\delta\bigr)^{1/3}\Bigr]^{16a|\Sigma_{\rm far}|}.$$
*Proof.* Periodize, $L=\lfloor4a\Lambda\rfloor$, $M_{\rm far}=\{m\le-L-1:\ m\omega\in\Sigma_{\rm far}\}$,
$M_{\rm sm}=\{m\le-L-1\}\setminus M_{\rm far}$; for $m\in M_{\rm sm}$, $m\omega\in S:=(-\infty,-\Lambda)\setminus\Sigma_{\rm far}$.
By Lemma 1.1(c),(d),(e) and (1.0) each of the events $\|g\|^2\le9.6$, $\sum_{M_{\rm sm}}|\hat g(m)|^2\le16\delta$,
$s:=\#M_{\rm far}\le16a|\Sigma_{\rm far}|$ fails with probability $\le\frac14$; fix $v$ for which all hold. Let
$p=\sum_{m\ge-L}\hat g(m)e_m+\sum_{m\in M_{\rm far}}\hat g(m)e_m$, $D=\max(\{L\}\cup\{|m|:m\in M_{\rm far}\})$,
$h=z^Dp/\sqrt{9.6}$. Then $\|h\|\le1$, $\int_F|h|^2\le\rho^2=\frac53\delta$, $G(h)\le G_\delta:=\sqrt2(\frac53)^{1/4}\delta^{1/4}
<1.62\,\delta^{1/4}\le1$, and $h=\sum_{m\in M_{\rm far}}\frac{\hat g(m)}{\sqrt{9.6}}z^{D+m}+z^{D-L}B$ with head positions
$D+m\le D-L-1$ and $\hat B(L)=\hat g(0)/\sqrt{9.6}$. Lemma 4.1 with $s$ head terms, $\log\frac1{G_\delta}\le\frac14\log\frac1\delta$,
and $|\hat f_E(0)|\le2\sqrt a\sqrt{9.6}|\hat B(L)|$ give the claim (numerical factor $2\cdot3.10\cdot1.634\cdot1.62^{1/3}<12$). ∎

**Theorem B [proved].** Let $\Phi$ majorize $|f|$ in distribution on $\mathbb R$. Suppose there are $a_k,b_k\to\infty$,
$\Sigma_k\subset\mathbb R_-$ with $|\Sigma_k|\le b_k$, and $\Lambda_k\in[0,\kappa b_k]$ with
$|\Sigma_k\cap(-\infty,-\Lambda_k)|\le\eta\,b_k/\log(a_kb_k)$, such that
$e^{Ca_kb_k}\bigl(\Phi_{a_k}^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\bigr)\to0$ with $C>48\kappa\log2+64\eta$. Then $f\equiv0$.
*Proof.* $\delta_k\le\Phi_{a_k}^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2$; replace $\delta_k$ by
$\delta_k'=\delta_k+e^{-2Ca_kb_k}$ (the hypotheses are monotone in $\delta$), so $\log\frac1{\delta_k'}\le2Ca_kb_k$. Then the
exponent in Proposition 4.2 is at most $4\kappa\log2\,ab+16\eta\frac{ab}{\log ab}\bigl(\log\frac e2+\frac13\log(2+Cab)\bigr)
=(4\kappa\log2+\frac{16}3\eta+o(1))ab$. Modulation by $\lambda$ (§1) enlarges the near window to $\Lambda+|\lambda|$ and does not
increase $|\Sigma_{\rm far}|$. Lemma 1.4 with $\vartheta=\frac1{12}$. ∎

**Corollary B.1 (Theorem 2.4 with $64+\varepsilon$) [proved].** Taking $\Lambda=0$, $\Sigma_{\rm far}=\Sigma$: if
$\liminf e^{Cab\log ab}(\Phi_a^2+\Psi_b^2)=0$ with $C>64$, then $f\equiv0$. (Loss $(\frac{16}3+o(1))ab\log ab$ against gain
$\frac C{12}ab\log ab$.) This only re-derives the source's theorem with explicit, slightly better constants; the source claims
$1+\varepsilon$ without proof.

## 5. Lemma C: one far scale is log-free (new mechanism)

Idea. Lemma 2.5 removes head terms one at a time and pays $1+\log\frac1G$ each time (Proposition 2.3 shows this is forced for a
one-term step in $G$-form). Here a whole group of $d$ head terms is removed **at once** by the Euler-operator polynomial
$p(\theta)=\prod_j(\theta-k_j)$, which kills $z^{k_j}$ exactly and multiplies $z^N$ by $p(N)$. The conjugated operator
$e^{-\phi}p(\theta)e^{\phi}$ is controlled in $L^1$ after a dilation $r$ with $N(1-r)\asymp d$, and the only large factor,
$\prod_j(k_j+O(\lambda+d)N/d)$, is compensated by $p(N)=\prod_j(N-k_j)$ when all $k_j\le(1-\eta)N$.

**Lemma 5.1 [proved].** Let $h\in H^2$, $\|h\|_2\le1$, $F\subset\mathbb T$ with $|F|\ge\frac12$, $\int_F|h|^2\le\rho^2\le1$,
$\lambda:=\log\frac1\rho$, $0<\eta\le1$, $d\ge1$, and
$$h=\sum_{j=1}^da_jz^{k_j}+z^{N-L}B,\qquad 0\le k_1<\dots<k_d\le(1-\eta)N,\quad k_d<N-L,\ L\ge0,\ B\in H^2 .$$
Then, with $A_d(\lambda):=\bigl(e(5.74+4\lambda/d)/\eta\bigr)^d$:
(i) if $L=0$: $|\hat B(0)|\le2\sqrt3\,\rho^{1/2}A_d(\lambda)\le7\rho^{1/4}(32/\eta)^d$;
(ii) in general: $|\hat B(L)|\le11.8\cdot2^L\rho^{1/6}A_d(\lambda)\le23.6\cdot2^L\rho^{1/12}(96/\eta)^d$.

*Proof.* **Step 1 (factorization).** $\beta:=\rho$, $\phi_1:=\log\max(|h|,\beta)$ on $\mathbb T$, $\phi$ the Herglotz extension,
$u:=he^{-\phi}\in H^\infty$, $\|u\|_\infty\le1$. By Lemma 1.2, $G(e^\phi)=e^{\phi_1(0)}\le\sqrt3\rho^{1/2}$. Pointwise
$|\phi_1|\le\log^+|h|+\lambda$, and $\int(\log^+|h|)^k\le\sup_{x\ge1}\frac{(\log x)^k}{x^2}=(\frac k{2e})^k$, so
$$\|\phi_1\|_{L^k}\le\lambda+\gamma k,\qquad\gamma=\tfrac1{2e},\qquad k\ge1. \tag{5.1}$$
**Step 2 (derivative bounds after dilation).** For $0<r<1$, $j\ge1$, $1\le q\le\infty$:
$$\|(\theta^ju)_r\|_\infty\le j!(1-r)^{-j},\qquad\|(\theta^j\phi)_r\|_{L^q}\le(j-1)!\,2^j(1-r)^{-j}\|\phi_1\|_{L^q}. \tag{5.2}$$
For $|z|=1$, $w(t)=u(rze^t)$ is analytic and bounded by $1$ for $\mathrm{Re}\,t<\log\frac1r$ and $(\theta^ju)(rz)=w^{(j)}(0)$;
Cauchy on $|t|<\log\frac1r$ and $\log\frac1r\ge1-r$ give the first bound. For the second, $(\theta\phi)(\varrho z)=
\int\frac{2\varrho z\zeta}{(\zeta-\varrho z)^2}\phi_1(\zeta)dm(\zeta)$ is a convolution with a kernel of $L^1$-norm
$\int\frac{2\varrho}{|1-\varrho z|^2}dm=\frac{2\varrho}{1-\varrho^2}$, so $\|(\theta\phi)_\varrho\|_q\le\frac{2\varrho}{1-\varrho^2}\|\phi_1\|_q$.
Write $(\theta^j\phi)(rz)=\frac{(j-1)!}{2\pi i}\oint_{|t|=R}\frac{(\theta\phi)(rze^t)}{t^j}dt$ with $R=\frac12\log\frac1r$, use
Minkowski's inequality and rotation invariance ($|rze^t|\le r^{1/2}$), and $\frac{2r^{1/2}}{1-r}\le\frac2{1-r}$,
$R^{-(j-1)}\le2^{j-1}(1-r)^{-(j-1)}$.
**Step 3 (conjugated operator).** $\theta$ is a derivation, so $e^{-\phi}\theta^i(e^\phi u)=\sum_{l=0}^i\binom il
Y_l(\theta\phi,\dots,\theta^l\phi)\,\theta^{i-l}u$ with $Y_l$ the complete Bell polynomial,
$Y_l(x_1,\dots,x_l)=\sum_\pi\prod_{B\in\pi}x_{|B|}$ (sum over set partitions of $\{1,\dots,l\}$). For a partition with $k$ blocks,
Hölder with $k$ factors in $L^k$, (5.2) and (5.1) give $\|\prod_B(\theta^{|B|}\phi)_r\|_1\le2^l(1-r)^{-l}\prod_B(|B|-1)!\,
(\lambda+\gamma k)^k$; $\sum_{|\pi|=k}\prod_B(|B|-1)!=c(l,k)$ (unsigned Stirling numbers of the first kind) and
$\sum_kc(l,k)x^k=x(x+1)\cdots(x+l-1)$, so
$$\|(Y_l)_r\|_1\le\Bigl(\frac{2(\lambda+(\gamma+1)l)}{1-r}\Bigr)^l .$$
Put $X:=2(\lambda+(\gamma+1)d)$. For $i\le d$ (so $X\ge2i$):
$\|[e^{-\phi}\theta^i(e^\phi u)]_r\|_1\le(1-r)^{-i}\sum_{l\le i}\frac{i!}{l!}X^l\le(1-r)^{-i}X^i\sum_{m\ge0}(i/X)^m\le
2\bigl(\frac X{1-r}\bigr)^i$. Expanding $p(x)=\prod_j(x-k_j)=\sum_i(-1)^{d-i}e_{d-i}(k)x^i$ (elementary symmetric functions
$e_m(k)\ge0$),
$$\|\Psi\|_{L^1(\mathbb T)}\le2\prod_{j=1}^d\Bigl(k_j+\frac X{1-r}\Bigr),\qquad\Psi:=[e^{-\phi}p(\theta)(e^\phi u)]_r . \tag{5.3}$$
**Step 4 (the target).** $p(\theta)h=\sum_{k\ge N-L}p(k)\hat h(k)z^k$ (the head is killed), so
$V:=z^{-(N-L)}(p(\theta)h)_r$ is analytic on a neighbourhood of $\bar{\mathbb D}$ with $\hat V(L)=r^Np(N)\hat B(L)$, and
$V=e^{\phi_r}\tilde\Psi$ with $\tilde\Psi=z^{-(N-L)}\Psi$ analytic and $|\tilde\Psi|=|\Psi|$ on $\mathbb T$.
(i) $L=0$: $|r^Np(N)\hat B(0)|=|V(0)|\le G(V)=G(e^{\phi_r})G(\tilde\Psi)\le G(e^\phi)\|\Psi\|_1$.
(ii) For $|z|=\frac12$: $|e^{\phi(rz)}|\le e^{4/(3e)}G(e^\phi)^{1/3}$ (Lemma 1.3(i) with $\int\phi_1^+\le\frac1{2e}$) and
$|\tilde\Psi(z)|\le3\|\Psi\|_1$ (Poisson bound for $H^1$); Cauchy gives $|\hat V(L)|\le2^L\cdot3e^{4/(3e)}G(e^\phi)^{1/3}\|\Psi\|_1$.
**Step 5 (choice of $r$).** $N\ge d$ (the $k_j$ are distinct integers in $[0,N)$). Take $1-r=\frac d{2N}\le\frac12$, so
$r^{-N}\le e^{d}$ ($-\log(1-x)\le2x$ for $x\le\frac12$). Since $p(N)=\prod(N-k_j)\ge\prod\eta N$ and $k_j\le N$:
$$\frac{\|\Psi\|_1}{r^N|p(N)|}\le2e^d\prod_j\frac{k_j+2XN/d}{\eta N}\le2\Bigl(\frac{e(1+2X/d)}\eta\Bigr)^d=2A_d(\lambda),$$
as $1+2X/d=1+4\lambda/d+4(1+\frac1{2e})\le5.74+4\lambda/d$. With $G(e^\phi)\le\sqrt3\rho^{1/2}$ this gives the first bounds in (i)
and (ii) ($6\cdot1.634\cdot3^{1/6}<11.8$). **Absorbing $\lambda$:** $(5.74+4\lambda/d)^d\le2^d(5.74^d+(4\lambda/d)^d)$ and
$(4\lambda/d)^d\le(\frac4{e\vartheta})^d\rho^{-\vartheta}$ (maximize $d\log\frac{4\lambda}d-\vartheta\lambda$ over $\lambda$). Since
$5.74<\frac{16}e<\frac{48}e$ and $\rho\le1$, $(5.74+4\lambda/d)^d\le2\,(\frac{8}{e\vartheta})^d\rho^{-\vartheta}$; so
$A_d(\lambda)\le2(\frac8{\vartheta\eta})^d\rho^{-\vartheta}$. Take $\vartheta=\frac14$ in (i) ($2\sqrt3\cdot2<7$) and
$\vartheta=\frac1{12}$ in (ii) ($11.8\cdot2=23.6$). ∎

Remarks. (1) There is no $\log\frac1\rho$ per head term: the dilation cost $e^{d}$, the operator cost $\prod(k_j+O(\lambda+d)N/d)$
and the gain $\prod(N-k_j)$ balance because all head terms are at distance $\ge\eta N$ from the target. The term $4\lambda/d$ is
harmless: it is absorbed once, at the price $\rho^{-\vartheta}$, for the whole group. (2) The lemma needs nothing about $F$
beyond $|F|\ge\frac12$, and the head positions are otherwise arbitrary (any gaps, any clustering inside $[0,(1-\eta)N]$).
(3) Single-scale heads are exactly where Lemma 2.5's proof loses most: it would pay $(1+\log\frac1G)^d$ for them.

**Proposition 5.2 [proved].** Let $\|f\|=1$, $|E|\le a$, $\Lambda\ge0$, $0<\eta\le1$, $T>0$,
$\Sigma_{\rm far}\subset[-T,-\eta T]\cap(-\infty,-\Lambda)$, $\delta:=\delta_E+\int_{(-\infty,-\Lambda)\setminus\Sigma_{\rm far}}|\hat f|^2
\le\frac12$. Then
$$|\hat f_E(0)|\le150\sqrt a\;2^{4a\Lambda}\Bigl(\frac{96}\eta\Bigr)^{16a|\Sigma_{\rm far}|}\delta^{1/24}.$$
*Proof.* As in Proposition 4.2 (same three events, same $h=z^Dp/\sqrt{9.6}$, $\rho^2=\frac53\delta$). If $M_{\rm far}=\emptyset$
for the chosen $v$, then every $m<-L$ lies in $M_{\rm sm}$ and the proof of Proposition 3.0 (Lemma 1.3(ii) for $h=z^Lp/\sqrt{9.6}$)
gives $12\sqrt a\,2^{4a\Lambda}\delta^{1/12}$, which is smaller than the claimed bound. Otherwise $D=\max_{M_{\rm far}}|m|$; every $m\in M_{\rm far}$ has $|m|\omega\in[\eta T,T]$, hence
$|m|\ge\eta T/\omega\ge\eta D$, i.e. the head positions $k=D+m=D-|m|$ satisfy $k\le(1-\eta)D$; the target position is $N=D$ and
the block $z^{D-L}B$ starts above the head ($|m|>L$). Lemma 5.1(ii) with $d=s\le16a|\Sigma_{\rm far}|$ and
$|\hat f_E(0)|\le2\sqrt a\sqrt{9.6}|\hat B(L)|$ ($2\cdot3.099\cdot23.6\cdot(5/3)^{1/24}<150$). ∎

**Theorem C [proved].** Let $\Phi$ majorize $|f|$ in distribution on $\mathbb R$ and $0<\eta\le1$, $\kappa\ge0$. Suppose there are
$a_k,b_k\to\infty$, $\Sigma_k\subset\mathbb R_-$ with $|\Sigma_k|\le b_k$, $\Lambda_k\in[0,\kappa b_k]$ and $T_k>0$ with
$\Sigma_k\cap(-\infty,-\Lambda_k)\subset[-T_k,-\eta T_k]$, such that
$e^{Ca_kb_k}\bigl(\Phi_{a_k}^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\bigr)\to0$ with $C>96\kappa\log2+384\log\frac{192}\eta$.
Then $f\equiv0$.
*Proof.* Modulation by $\lambda>0$: $\Sigma^{(\lambda)}=(\Sigma-\lambda)\cup[-\lambda,0)$, near window $\Lambda+\lambda$, far part
$\Sigma_{\rm far}-\lambda\subset[-T',-\eta T']$ with $T'=T+\lambda$. By $\lambda<0$: take the near window
$\Lambda'=\Lambda+2|\lambda|/\eta$; a far point of $(\Sigma+|\lambda|)\cap(-\infty,-\Lambda')$ is $x+|\lambda|$ with
$x\in[-T,-\eta T]$; if $\eta T<2|\lambda|$ then $x+|\lambda|>-\Lambda'$, impossible, so $\eta T\ge2|\lambda|$ and
$x+|\lambda|\in[-T,-\frac\eta2T]$. In both cases the smallness integral does not increase and $|\Sigma_{\rm far}|\le b$. Proposition
5.2 with $\eta/2$ gives $|\hat f_{E_k}(\lambda)|\le150\sqrt{a_k}\,2^{4a_k(\kappa b_k+(1+2/\eta)|\lambda|)}(192/\eta)^{16a_kb_k}
\delta_k^{1/24}$; Lemma 1.4 with $\vartheta=\frac1{24}$. ∎

So the logarithm is not needed when the large part of $\hat f$ on $\mathbb R_-$ lives in a window $[-\kappa b,0)$ plus one
$\eta$-scale $[-T,-\eta T]$ at arbitrary distance $T$; e.g. when $\Sigma_k\cap(-\infty,-\kappa b_k)$ lies in a single dyadic interval.

## 6. Several scales; what is missing

### 6.1 Stage lemma and iteration

**Lemma 6.1 (stage lemma) [proved].** Let $\phi$ be the Herglotz extension of a real $\phi_1$ with
$\|\phi_1\|_{L^k}\le\lambda+\gamma k$ for all $k\ge1$ ($\lambda\ge0$, $\gamma>0$), $u\in H^\infty$, $\|u\|_\infty\le1$, $h=e^\phi u$.
Suppose $h=\sum_{j=1}^da_jz^{k_j}+z^KR$ with $0\le k_1<\dots<k_d\le(1-\eta)N$, $k_d<K\le N$, $R$ analytic in $\mathbb D$; $N$ is
the position of the target. Let $p=\prod_j(x-k_j)$, $1-r=\frac d{2N}$, $\mathfrak m=r^Np(N)$ and
$V:=\mathfrak m^{-1}z^{-K}(p(\theta)h)_r$. Then $V$ is analytic near $\bar{\mathbb D}$, $\hat V(N-K)=\hat h(N)$, and
$V=e^{\phi_r}\tilde\Psi$ with $\|\tilde\Psi\|_{L^1(\mathbb T)}\le R_d:=2\bigl(e(1+4\lambda/d+4(\gamma+1))/\eta\bigr)^d$. Moreover
$V=e^{\phi'}u'$, $\|u'\|_\infty\le1$, $\phi'=\phi_r+\mathcal H[\log^+|\tilde\Psi|]$ ($\mathcal H$ = Herglotz extension), and
$$\|\phi_1'\|_{L^k}\le\lambda+\log(1+R_d)+(\gamma+1)k,\quad\int\phi_1'\le\int\phi_1+\log(1+R_d),\quad
\int(\phi_1')^+\le\int\phi_1^++\log(1+R_d).$$
*Proof.* Steps 2–5 of Lemma 5.1 use (5.1) only through $\|\phi_1\|_k\le\lambda+\gamma k$; with general $\gamma$ they give
$\|\tilde\Psi\|_1=\|\Psi\|_1/\mathfrak m\le R_d$ (now $X=2(\lambda+(\gamma+1)d)$). $u':=\tilde\Psi/O$ with $O$ outer,
$|O|=\max(|\tilde\Psi|,1)$. The function $x\mapsto(\log(e^k+x))^k$ is concave on $[0,\infty)$ (its second derivative has the sign
of $k-1-\log(e^k+x)<0$), so Jensen gives $\|\log^+|\tilde\Psi|\|_k\le\log(e^k+\|\tilde\Psi\|_1)\le k+\log(1+R_d)$. The boundary
values of $\phi_r$ are $P_r*\phi_1$, which does not increase $L^k$ norms, keeps the mean, and satisfies
$(P_r*\phi_1)^+\le P_r*\phi_1^+$. ∎

**Proposition 6.2 (iteration over $q$ scales) [proved; bookkeeping self-checked once, 05:50].** Let $h\in H^2$, $\|h\|\le1$, $|F|\ge\frac12$,
$\int_F|h|^2\le\rho^2\le1$, and $h=\sum_{i=1}^q\sum_{j\in J_i}a_jz^{k_j}+z^{N-L}B$, where the groups $J_1,\dots,J_q$ (sizes
$d_i\ge1$, $\sum d_i=n$) occupy successive position ranges from below, all below $N-L$, and each group lies in one $\eta$-scale
with respect to the target: $N-k_j\ge\eta D_i$ for $j\in J_i$, $D_i:=N-\min_{J_i}k_j$. Then
$$|\hat B(L)|\le2\cdot2^L\rho^{1/8}\Bigl(\frac{4900\,q^2}\eta\Bigr)^{3.05\,n}.$$
*Proof.* Stage 1 data from Step 1 of Lemma 5.1: $\lambda_1=\log\frac1\rho$, $\gamma_1=\frac1{2e}$, $\int\phi_1^+\le\frac1{2e}$,
$e^{\int\phi_1}\le\sqrt3\rho^{1/2}$. At stage $i$ divide by $z^{\min_{J_i}k_j}$ (exact: all lower coefficients vanish), so the
target sits at $D_i$ and $J_i$ satisfies the hypothesis of Lemma 6.1 with $N=D_i$; $p_i(\theta)$ and the dilation act diagonally
on monomials, so the later groups and the block keep their relative order. Lemma 6.1 gives $R_i\le2(e(2+4i+4\lambda_i/d_i)/\eta)^{d_i}$
(as $\gamma_i=\frac1{2e}+i-1$), $\lambda_{i+1}=\lambda_i+\log(1+R_i)$, $\gamma_{i+1}=\gamma_i+1$, the target coefficient unchanged.
After stage $q$ the function is the (normalized, multiplied) block, with target coefficient $\hat B(L)$ at position $L$, and
Lemma 1.3(i) gives $|\hat B(L)|\le2^Le^{4/(3e)}(\sqrt3\rho^{1/2})^{1/3}\prod_i(1+R_i)^3$. Using $\log(1+y)\le\vartheta y+\log\frac1\vartheta$
($0<\vartheta\le1$) with $\vartheta_i=\frac1{100q}$: $\log(1+R_i)\le c_i+\vartheta_i\lambda_i$, $c_i=\log3+d_i\log\frac{e(2+4i)}{\eta\vartheta_i}$.
Hence $\lambda_i\le e^{1/100}(\lambda_1+S)$, $S=\sum c_i\le n\log(1800e\,q^2/\eta)$, and
$3\sum\log(1+R_i)\le3S+\frac3{100}e^{1/100}(\lambda_1+S)\le3.05S+0.031\lambda_1$. Since $\frac16-0.031>\frac18$ and
$1.634\cdot3^{1/6}<2$, the claim follows ($1800e<4900$). ∎

**Theorem D [proved; bookkeeping self-checked once].** Let $\|f\|=1$, $|E|\le a$, $\Lambda>0$, $0<\eta<1$,
$\Sigma_{\rm far}\subset(-\infty,-\Lambda)$, $\delta=\delta_E+\int_{(-\infty,-\Lambda)\setminus\Sigma_{\rm far}}|\hat f|^2\le\frac12$, and let
$q=q_\eta(\Sigma_{\rm far})$ be the number of $i\ge1$ with $|\Sigma_{\rm far}\cap[-\eta^{-i}\Lambda,-\eta^{1-i}\Lambda)|>0$. Then
$$|\hat f_E(0)|\le13\sqrt a\;2^{4a\Lambda}\Bigl(\frac{4900\,q^2}\eta\Bigr)^{49\,a|\Sigma_{\rm far}|}\delta^{1/16}.$$
*Proof.* As in Proposition 4.2 (three good events). A far lattice point $m$ has $|m|\omega\in\Sigma_{\rm far}$; group the points by the
interval $[\eta^{1-i}\Lambda,\eta^{-i}\Lambda)$ containing $|m|\omega$; within a group the distances $|m|$ to the target differ by a
factor $<1/\eta$, so $N-k_j=|m|\ge\eta D_i$; at most $q$ groups are non-empty (a.s.); $n=s\le16a|\Sigma_{\rm far}|$. Proposition 6.2
and $|\hat f_E(0)|\le2\sqrt{9.6a}\,|\hat B(L)|$, $\rho=((5/3)\delta)^{1/2}$ ($2\cdot3.1\cdot2\cdot(5/3)^{1/16}<13$; $3.05\cdot16<49$). ∎

**Corollary D.1 (log log) [proved; self-checked once].** Suppose $a_k,b_k\to\infty$, $\Sigma_k\subset[-b_k(a_kb_k)^K,0)$, $|\Sigma_k|\le b_k$
($K$ fixed), and $e^{\omega_k}\bigl(\Phi_{a_k}^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\bigr)\to0$ with
$\omega_k=C_0a_kb_k\log\log(a_kb_k)$, $C_0>1600$. Then $f\equiv0$. (Take $\Lambda=b$, $\eta=\frac12$: $q\le K\log_2(ab)+2$, the
loss is $\exp((97.6+o(1))ab\log\log ab)$ against the gain $\omega/16$; shifts as in Theorem B: a modulation by fixed $\lambda$ adds
at most $|\lambda|$ to $|\Sigma_{\rm far}|$ and to the window, an extra loss $O(a|\lambda|\log\log ab)=o(ab\log\log ab)$; the proof of
Lemma 1.4 applies verbatim with $e^{Ca_kb_k}$ replaced by $e^{\omega_k}$.) This is Q5′ with
$\omega=O(ab\log\log ab)$ for the class where the large part of $\hat f$ on $\mathbb R_-$ stays polynomially close to the origin.

**Corollary D.2 (boundedly many scales: log-free) [proved].** Let $\Phi$ majorize $|f|$ in distribution on $\mathbb R$, $0<\eta<1$,
$\kappa\ge1$, $q_0\in\mathbb N$. Suppose:
- $a_k,b_k\to\infty$, $\Sigma_k\subset\mathbb R_-$ with $|\Sigma_k|\le b_k$, and $\Lambda_k\in[b_k,\kappa b_k]$;
- $\Sigma_k\cap(-\infty,-\Lambda_k)$ has positive measure in at most $q_0$ of the intervals $[-\eta^{-i}\Lambda_k,-\eta^{1-i}\Lambda_k)$,
  $i\ge1$;
- $e^{Ca_kb_k}\bigl(\Phi_{a_k}^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2\bigr)\to0$ with $C>64\kappa\log2+784\log(19600\,q_0^2/\eta)$.

Then $f\equiv0$.

*Proof.* Fix $\lambda$ and let $k$ be large, so that $(1-\eta)\Lambda_k>|\lambda|$ and $\Lambda_k(1-\eta)\ge\eta|\lambda|$.
- *$\lambda>0$.* Take the window $\Lambda'=\Lambda+\lambda$. A far point $y=x-\lambda$ with $|x|\in[\eta^{1-i}\Lambda,\eta^{-i}\Lambda)$ has
  $|y|<\eta^{-i}\Lambda'$, and $|y|\ge\eta^{1-i}\Lambda+\lambda\ge\eta^{2-i}\Lambda'$. So $|y|$ lies in scale $i$ or $i-1$ for $\Lambda'$.
- *$\lambda<0$.* Keep the window $\Lambda$. The far points are $y=x+|\lambda|$ with $x$ far and $|y|\ge\Lambda$, and
  $|y|>\eta^{1-i}\Lambda-|\lambda|\ge\eta^{2-i}\Lambda$ (for $i=1$, $|y|\ge\Lambda$ directly). So again $|y|$ lies in scale $i$ or $i-1$.

In both cases $q\le2q_0$, the far measure is $\le b_k+|\lambda|$, the window is $\le\kappa b_k+|\lambda|$, and the smallness integral
does not increase (§1). Theorem D gives
$|\hat f_{E_k}(\lambda)|\le13\sqrt{a_k}\,2^{4a_k(\kappa b_k+|\lambda|)}(19600q_0^2/\eta)^{49a_k(b_k+|\lambda|)}\delta_k^{1/16}$.
Conclude with Lemma 1.4: $c=4\kappa\log2+49\log(19600q_0^2/\eta)$, exponent $\frac1{16}$. ∎

This contains Theorem C up to constants: an interval $[-T,-\eta T]$ meets at most two grid scales, so $q_0=2$. Each scale may hold any number of lattice
points, with any internal structure; the logarithm can only come from the number of occupied scales.

Where the iteration loses (and why it does not give Q5). (a) *Entropy/absorption:* every stage contains the factor
$(1+\lambda_i/d_i)^{d_i}$, absorbed at the price $\rho^{-\vartheta_i}$ with $\sum\vartheta_i$ bounded, which costs
$\sum d_i\log\frac1{\vartheta_i}$, at least $n\cdot H(w)$ with $H(w)=\sum\frac{d_i}n\log\frac n{d_i}$ (scale entropy). (b) *Growth of
$\gamma$:* after each stage only an $L^1$ bound is available, so $\|\log^+|\tilde\Psi|\|_k$ grows by $k$ and the base grows like
$i$; the order of stages is forced (farthest first: a group can be removed by Lemma 6.1 only if it sits at distance
$\asymp D_i$ from the target and nothing lies below it). Both losses are $O(n\log q)$, and $q$ can be $\asymp n$.
For $d_i=1$ the stage lemma is Nazarov's step and the product $\prod_i(1+\lambda_i)$ is exactly Lemma 2.5.

### 6.2 The missing lemma

Let $\mathcal S_n$ be the set of $h\in H^2$ with $\|h\|_2\le1$ having at most $n$ non-zero Taylor coefficients below a position $N$
(the *target*); write $c_N(h)=\hat h(N)$.

**(L\*)** There are absolute $C,\vartheta>0$: for $h\in\mathcal S_n$, $F\subset\mathbb T$, $|F|\ge\frac12$, $\int_F|h|^2\le\rho^2$:
$|c_N(h)|\le C^n\rho^\vartheta$.

**(L\*_A)** There are $A<\infty$, $\epsilon>0$: if in addition $\rho\le e^{-An}$, then $|c_N(h)|\le e^{-\epsilon n}$.

**Proposition 6.3 [proved].** (a) (L\*) ⇒ (L\*_A) with $A=2\log C/\vartheta$, $\epsilon=\log C$ (if $C>1$); (L\*_A) ⇒ (L\*) with
$C=e^{2\epsilon}$, $\vartheta=\epsilon/A$. (b) For any $A$, (L\*) holds automatically when $\log\frac1\rho\le An$ (with
$C=e^{\vartheta A}$), and by Lemma 2.5 it holds when $\log\frac1\rho\ge8n\log(4en)$ (with $C=e$, $\vartheta=\frac18$); so (L\*) is a
statement about the critical window $An\le\log\frac1\rho\le8n\log(4en)$, i.e. smallness $e^{-\Theta(n)}$ up to $n^{-O(n)}$.
(c) (L\*) with constants $C,\vartheta$ implies Q5 with every constant $>32\log C/\vartheta$; hence (L\*_A) implies Q5 with every
constant $>64A$.
*Proof.* (b) $|c_N|\le\|h\|\le1\le e^{\vartheta An}\rho^\vartheta$ if $\rho\ge e^{-An}$. If $c_N\ne0$ it is the $n'$-th non-zero
coefficient with $n'\le n$, and the final remark of Lemma 2.5 (source lines 2528–2545) gives $|c_N|\le(4en)^ne\rho^{1/4}\le
e\rho^{1/8}$ when $\rho^{1/8}\le(4en)^{-n}$. (a) If $\rho\le e^{-An}$, (L\*) gives $|c_N|\le e^{(\log C-\vartheta A)n}=e^{-n\log C}$.
Conversely, given (L\*_A) and $\lambda=\log\frac1\rho$: if $\lambda\le An$, $|c_N|\le1\le e^{\epsilon n}\rho^{\epsilon/A}$; if
$\lambda>An$, apply (L\*_A) with $n'=\lfloor\lambda/A\rfloor\ge n$ ($\mathcal S_n\subset\mathcal S_{n'}$, $\rho\le e^{-An'}$):
$|c_N|\le e^{-\epsilon n'}\le e^\epsilon\rho^{\epsilon/A}$. In both cases $|c_N|\le e^{2\epsilon n}\rho^{\epsilon/A}$.
(c) Periodize with $\Lambda=0$ (no near window, Lemma 1.1, two good events plus $s\le16ab$): $h=z^Dp/\sqrt{9.6}$ has the head
$\{D+m:\ m\in M_{\rm far}\}$, $n=s\le16ab$, target $\hat g(0)/\sqrt{9.6}$ at $N=D$, and $\rho^2=\frac53\delta$; so
$|\hat f_E(0)|\le2\sqrt{9.6a}\,C^{16ab}((5/3)\delta)^{\vartheta/2}$. Modulation by $\lambda$ replaces $b$ by $b+|\lambda|$ (§1).
Lemma 1.4 with $c=16\log C$ and exponent $\vartheta/2$. ∎

Evidence for (L\*). [proved] in these cases:
- fixed $n$ (Lemma 2.5);
- dense heads, i.e. head inside $[N-n,N)$ (Lemma 1.3: $C=4$, $\vartheta=\frac16$);
- heads in one $\eta$-scale, i.e. inside $[0,(1-\eta)N]$ (Lemma 5.1(i): $C=224/\eta$, $\vartheta=\frac14$);
- heads in $q$ scales, with $C=2(4900q^2/\eta)^{3.05}$, $\vartheta=\frac18$ (Proposition 6.2), so log-free for bounded $q$. [heuristic, not a proof] In the limit where the scales are
infinitely separated the head terms act like independent unimodular variables, and iterating Jensen's inequality over the scales
loses nothing; this is the reason to expect (L\*). [numerical] §8: the exact extremal constant was computed for $n\le9$ on arcs,
porous and random multi-scale sets $F$, and no violation of (L\*_A) with $A=4$ was found. For lacunary heads the cost per head term
decreases with $n$. Against: nothing found; Proposition 2.3 shows only that the exponent $\vartheta$ must be $<\frac12$ already for
$n=1$.

**The decisive test case (lacunary head near the target) [open].** $h=\sum_{j=1}^na_jz^{N-2^j}+z^NH$, $N\ge2^{n+1}$. Equivalently,
$W=\bar z^{\,N}h=\sum_ja_j\bar z^{2^j}+H$ on $\mathbb T$: a lacunary anti-analytic polynomial plus an $H^2$ function, small on $F$;
is $|\hat W(0)|\le C^n\rho^\vartheta$? Here every scale contains one point, $q=n$, and Proposition 6.2 gives $(Cn)^{Cn}$, no better
than Lemma 2.5. A single operator $p(\theta)$ for the whole head fails badly: the target multiplier is
$r^Np(N)=r^N\prod_j2^j=r^N2^{n(n+1)/2}$ while (5.3) is at least $\prod_jk_j\ge(N/2)^n\ge2^{n^2}$, a loss
$\ge2^{n(n-1)/2}$ [proved: this is the computation; it shows the method fails, not that (L\*) fails].

**A sharper form in the language of Lemma 2.5, and a warning.** The tempting strengthening of Lemma 2.5 by a factor $1/n!$,
"$|c_n|\le C^n(1+\log\frac1G)^nG/n!$", is **false** [proved].
- *Counterexample.* $h=N^{-1/2}\sum_{k<N}z^k$ has $\|h\|_2=1$ and $G(h)=N^{-1/2}$, because $G(1-z^N)=G(1-z)=1$. Its $(N-1)$-st
  non-zero coefficient equals $G$, while $(1+\frac12\log N)^{N-1}/(N-1)!\to0$.
- *Where it sits.* The example lies far outside the critical window of Proposition 6.3(b): $\log\frac1G=\frac12\log N\ll N$.

The window-restricted form is not refuted by this example:

**(L\*\*_{G,A})** If $\|h\|_2\le1$, $G(h)\le G$, $\log\frac1G\ge An$, and $c$ is the $n$-th non-zero coefficient, then
$|c|\le C^n(1+\log\frac1G)^nG/n!$.

- *Implication [proved].* For $\lambda=\log\frac1G=\mu n$ with $\mu\ge A\ge1$,
  $(1+\lambda)^nG/n!\le(e(1+\lambda)/n)^ne^{-\lambda}\le e^{n(2+\log\mu-\mu)}$. So (L\*\*_{G,A}) with $A$ large in terms of $C$
  gives $|c|\le e^{-\epsilon n}$ for $\log\frac1G\ge An$. With $G\le\sqrt2\rho^{1/2}$ (Lemma 1.2) this is (L\*_{2A+1}), hence Q5
  (Proposition 6.3).
- *Status:* [open].
- *Numerical evidence [numerical].* In smallness form, the statement reads $K_P(\rho;F)\le C^n\rho^{1/2}(1+\log\frac1\rho)^n/n!$.
  Over all §8 outputs, $\max\log\bigl(K\,n!/(\rho^{1/2}(1+\log\frac1\rho)^n)\bigr)=-0.22$, attained by the dense head with $n=1$,
  $A=8$, on the half circle. So $C=1$ suffices on the tested range.

**Smallest missing lemma (precise).**
- *The lemma.* (L\*_A), equivalently (L\*), for heads spread over $\asymp n$ distance scales: if $h\in\mathcal S_n$, $|F|\ge\frac12$
  and $\int_F|h|^2\le e^{-2An}$, then $|c_N(h)|\le e^{-\epsilon n}$. By Proposition 6.3(c) this gives Q5 with any constant
  $>64A$.
- *Where the difficulty lies.* By Theorem D and Corollary D.2, everything is log-free when the head occupies boundedly many scales,
  with any structure inside each scale [proved]. So the obstruction is exactly the number of occupied scales.
- *First open instance.* The lacunary head $N-2^j$ above, with one term per scale.
- *Possible extension [heuristic, not a proof].* A proof of the lacunary case that stays stable when each scale holds many terms,
  combined with Lemma 5.1 inside each scale, would be expected to give the general case. I have not proved such a combination: in
  Lemma 6.1 each stage re-pays the entropy/absorption cost and $\gamma$ grows.
- *A stronger target.* (L\*\*_{G,A}) above, which is Lemma 2.5 with $1/n!$ in the critical window.

## 7. Routes that failed (with the reason)

- **[failed] One-shot operator for multi-scale heads** (§6.2, lacunary computation).
- **[failed] Subtract-and-Jensen.** Remove the head term $a_1z^{k_1}$ by estimating $|a_1|$ first (Jensen) and subtracting: the
  smallness on $F$ degrades from $\rho$ to $\rho^{1/2}$-type at each step, so after $n$ steps the exponent is $2^{-n}$.
- **[failed] $G$-form iteration with a better one-step constant.** Impossible by Proposition 2.3 ($n=1$ is sharp).
- **[failed] Smoothing the truncation $\log\max(|h|,\beta)$.** The jumps of size $\lambda=\log\frac1\rho$ at the boundary of the
  smallness set produce $|\theta\phi_r|\sim\lambda/(1-r)$ on a set of measure $\sim(1-r)\cdot\#\{\text{components of }F\text{ at scale }1-r\}$;
  for porous $F$ this is of order $\lambda/(1-r)$ in every $L^k$. Partial observation [heuristic]: if $F$ is an arc (i.e. $E$ an
  interval) one can use the majorant $\exp(-\lambda\psi)$ with $\psi$ a trigonometric polynomial of degree 2 positive on $F$ and
  $\le0$ off $F$ (e.g. $\psi=\frac14\cos2\pi s\,(1+\cos2\pi s)$ for $F=\{|s|<\frac14\}$), after discarding the Chebyshev set
  $\{|h|>e^{-\lambda/2}\}\cap F$ of measure $\le e^{-\lambda}$; the smooth part then costs $(1+C\lambda d/N)^d$ per stage instead of
  $(1+\lambda/d)^d$, which is harmless for scales at distance $N\gg\lambda d$ but not for distances $\lesssim\lambda d$, and in the
  application $\lambda\asymp ab$, so the bad range $[ab,(ab)^2]$ still contains $\asymp\log(ab)$ scales. Not pursued further.
- **[failed] Pointwise one-sided theory** (Phragmén–Lindelöf, Morgan B): distribution majorants give no analytic continuation.
- **[failed] Uniform inequality** (Proposition 2.2).

## 8. Numerics for the head problem (evidence only)

Everything in this section is [numerical]. Nothing in §§1–7 uses it. Code: `code_A/extremal_head.py` (half circle),
`code_A/extremal_general.py` (unions of arcs), `code_A/adversarial_F.py` (search over $F$); single-threaded, mpmath with 80–300
digits; outputs `code_A/out_*.txt`.

**Quantity.** For a finite head pattern $P\subset\{1,2,\dots\}$ (depths below the target), $F\subset\mathbb T$ with $|F|=\frac12$
and $0<\rho<1$, let
$$K_P(\rho;F)=\sup\Bigl\{|\hat W(0)|:\ W\in L^2(\mathbb T),\ \|W\|_2\le1,\ \textstyle\int_F|W|^2\le\rho^2,\
\operatorname{spec}W\subset(-P)\cup[0,\infty)\Bigr\}.$$
With $W=\bar z^Nh$ this is $\sup|c_N(h)|$ over the $h$ whose head occupies the positions $N-m$, $m\in P$. So (L\*) asserts
$K_P(\rho;F)\le C^{|P|}\rho^\vartheta$ uniformly in $P$ and $F$, and (L\*_A) asserts $-\frac1n\log K_P(e^{-An};F)\ge\epsilon$ for
$|P|=n$. Without a head the extremal function is outer with two values, and $K_\emptyset=(2\rho)^{1/2}(1-\rho^2)^{1/4}$. So
$-\frac1n\log K_P(e^{-An};F)\approx\frac A2$ means that the head costs nothing, and $\frac A2-(-\frac1n\log K)$ is the cost per head
term. This cost includes the baseline $\frac{\log2}{2n}$ of $K_\emptyset$.

**Exact reduction.** For $t\ge0$ let $O_t$ be outer with $|O_t|^2=1+t\mathbf 1_F$, with Taylor coefficients $c_k$.
- *Duality.* For every $t$, $K_P^2\le(1+t\rho^2)/I(t)$, where
  $I(t)=\min\{\int(1+t\mathbf 1_F)|W|^2:\ \hat W(0)=1,\ \operatorname{spec}W\subset(-P)\cup[0,\infty)\}$. By the two-constraint
  S-lemma, the minimum over $t$ equals $K_P^2$.
- *Gram form.* Write $O_tW=\sum_{m\in P}w_m\bar z^mO_t+Y$ with $Y\in H^2$ and $\hat Y(0)=c_0$, and let $Y$ cancel all positive
  frequencies. Then $I(t)=1/(\Gamma^{-1})_{00}$, where $\Gamma$ is the Gram matrix of the vectors $u_d=(c_d,c_{d-1},\dots,c_0)$
  (frequencies $0,-1,\dots,-d$), $d\in\{0\}\cup P$, i.e. $\Gamma_{dd'}=\sum_{s=0}^{\min(d,d')}c_{d-s}\overline{c_{d'-s}}$. This is a
  finite computation; nothing is truncated.
- *Computing $c_k$.* For a finite union of arcs, the Herglotz coefficients of $\mathbf 1_F$ are explicit, and
  $kO_k=\sum_{j\le k}jL_jO_{k-j}$ with $L=\frac12\log(1+t)\,\mathcal H[\mathbf 1_F]$. For the half circle,
  $O_t=(1+t)^{1/4}\exp(\beta\arctan z)$ with $\beta=\log(1+t)/\pi$.
- *Minimizing over $t$.* The minimum is taken on a grid followed by golden-section search. Every $t$ gives an upper bound for $K$,
  so the reported values of $-\frac1n\log K$ are lower bounds up to rounding.

Checks:
- $P=\emptyset$ reproduces $K_\emptyset$ to 8 digits.
- The general-$F$ code reproduces the half-circle code to 4 digits.
- For $P=\{1\}$ and the half circle, $K_{\{1\}}(\rho)/(\rho^{1/2}\log\frac1\rho)=0.9100,\ 0.9025,\ 0.9008,\ 0.9004,\ 0.9003$ at
  $\log\frac1\rho=5,10,20,40,80$. The limit is $2\sqrt2/\pi=0.9003$, which is exactly the constant of the example in Proposition 2.3
  in smallness form. So that example is asymptotically extremal, and the logarithm for $n=1$ is real.

**Head patterns.**
- *dense*, $P=\{1,\dots,n\}$: one scale at the target; (L\*) is proved here with $C=4$, $\vartheta=\frac16$ (Lemma 1.3).
- *lacunary*, $P=\{2,4,\dots,2^n\}$: the decisive case of §6.2.
- *one-scale*, $P=\{2^{n+1}-n+1,\dots,2^{n+1}\}$: proved by Lemma 5.1.

**Sets $F$.**
- (a) The half circle.
- (b) $F_7=\{\prod_{j\le7}\operatorname{sgn}\cos2\pi2^js>0\}$ (255 arcs).
- (c) The half of a fine grid on which $\sum_{j\le J}\cos2\pi2^js$ is smallest, or largest; $J=7,9$ (48–200 arcs).
- (d) For each $P$ and $A$, 24 sets: the half circle, and the half of a grid ($16\max P$ cells) on which
  $\sum_{m\in P}\cos(2\pi ms+\varphi_m)$ is smallest, for $\varphi=0$ and 22 random phase vectors.

For (d) I also tried the greedy update: replace $F$ by the half of the grid on which the current extremal $|W^*|^2$ is smallest. To
first order this cannot decrease $K$. It left every tested set unchanged, so each of them is a local maximum of $K$ under exchanges
of cells. The reason is visible in the formula $|W^*|^2=|X|^2/(1+t\mathbf 1_F)$, where $X$ is a polynomial in $\bar z$: $W^*$ is
about $\rho|X|$ on $F$.

**Results.** The tables give $-\frac1n\log K_P(e^{-An};F)$. Larger values are better, and $\frac A2$ means no cost.

| half circle, $A=8$ | $n=1$ | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| dense | 2.022 | 1.757 | 1.656 | 1.602 | 1.567 |
| lacunary | 2.676 | 2.511 | 2.727 | 2.898 | 3.026 |
| one-scale | 3.423 | 3.840 | 3.927 | 3.950 | 3.961 |

At $A=2$ and $A=4$ the order is the same: dense < lacunary < one-scale. The dense values decrease in $n$ (at $A=4$, from 0.701 to
0.288), and the lacunary values increase after $n=3$ (at $A=4$, from 1.095 to 1.340). See `out_halfcircle.txt`.

| worst over the 24 sets of (d) | $n=2$ | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| dense, $A=4$ | 0.538 | 0.454 | 0.402 | 0.366 | 0.339 | 0.318 |
| dense, $A=8$ | 1.850 | 1.757 | 1.698 | 1.656 | 1.626 | 1.602 |
| lacunary, $A=4$ | 0.806 | 0.794 | 0.955 | 1.004 | 1.122 | 1.254 |
| lacunary, $A=8$ | 2.261 | 2.195 | 2.475 | 2.588 | 2.699 | 2.849 |

For dense heads the worst set is always the half circle. For lacunary heads the worst set is one of the random level sets, and the
half circle is better. For (b), $K\le e^{0.03n}K_\emptyset$ for $n\le7$, $A\in\{2,4,8\}$ and both patterns. The reason is that
$\mathbf 1_{F_7}$ has no Fourier mass below frequency 2 and very little at low frequencies, so $O_t$ is almost constant to high
order. For (c) with $J=9$ and the lower level set, the lacunary values at $A=8$ are $3.11, 2.78, 2.85, 2.84, 2.90, 2.93, 2.97, 3.03,
3.11$ for $n=1,\dots,9$ (`out_sumcos_low9.txt`).

**Reading.**
1. In every computed case, $-\frac1n\log K\ge0.28$ at $A=4$ and $\ge1.56$ at $A=8$. So no computed case violates (L\*_A) with
   $A=4$.
2. The worst cases found are dense heads on the half circle, which is exactly where (L\*) is proved. Their cost per term grows
   slowly: at $A=8$ it is 1.98 at $n=1$ and 2.43 at $n=9$. Lemma 1.3 bounds it by about $3.36$ for large $n$ ($\frac A2-\frac A6+\log2$).
3. For lacunary heads, the worst value over the tested sets *increases* with $n$, i.e. the cost per head term goes down. At $A=8$ it
   falls from 1.74 at $n=2$ to 1.15 at $n=7$. This matches the heuristic of §6.2 that separated scales act independently.
   It shows nothing like the per-term growth of order $\log n$ that a counterexample to (L\*) would need.
4. Limits of this evidence:
   - $n\le9$ (depth $\le512$), and $n\log n$ cannot be separated from $Cn$ with moderate $C$ on this range by the numbers alone.
   - $F$ ranges over a structured and random family with a local-optimality check, not over all sets of measure $\frac12$.
   - Only $\rho=e^{-An}$ with $A\in\{2,4,8\}$ was tested.

   This is evidence for (L\*_A), not a proof.
5. The numerics point to the case the proofs do not cover: porous multi-scale $F$ combined with heads at intermediate distances.
   An arc $F$ is not adversarial for lacunary heads, which agrees with the smooth-majorant heuristic of §7.
