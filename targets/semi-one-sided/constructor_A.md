STATUS (2026-12-08 05:40 UTC): constructor A, pass 1 in progress. §§0–3 written (setup, lower bounds, Theorem A). §§4–7 next.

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
| 5.1 | **Lemma C** (new, one-shot Euler operator): an $H^2$ function small on half the circle, with $d$ head terms at distance $\ge\eta N$ below the target position $N$, has target coefficient $\le C\rho^{1/4}(33/\eta)^d$ — no logarithm | [proved] |
| 5.3 | **Theorem C**: Q5-type uniqueness, log-free, when the far part of $\Sigma$ lies in one $\eta$-scale $[-T,-\eta T]$ | [proved] |
| 6.1 | **Theorem D**: far part in $q$ occupied $\eta$-adic scales: loss $(Cq/\eta)^{Cab}$; gives $e^{Cab\log\log ab}$ when $\Sigma\subset[-(ab)^K,0)$ | [proved-sketch] |
| 6.2 | Missing lemma (L\*) ($C^n$ instead of $n^n$ in Lemma 2.5, smallness form) ⇒ Q5 | [proved] (reduction); (L\*) itself [open] |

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
($\vartheta_0=\frac12$, $r\to1$); the gap to the Gaussian threshold $\pi$ is a factor $\approx10$. (2) Nothing about the
structure of $E$ is used; only $|F|\ge\frac12$.
