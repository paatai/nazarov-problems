# Constructor A — factory-moments (P047-Q2 / N186): factories with a finite α-th moment

Author: Curated by Paata Ivanisvili. First pass, 2026-12-08. Tags as in `targets/ROLES.md`: **[proved]** = complete proof written
here (pending hostile audit); **[conditional on X]**; **[numerical]** = evidence only; **[failed]**; **[open]**.

**Summary.** Fix $\alpha>0$. (U$_\alpha$) = "some factory has $\sup_p\mathbf E_pN^\alpha<\infty$", (B$_\alpha$) = "$\sum_kk^{2\alpha-1}E_k(f)<\infty$"
(NOTE §2). Everything is in HNP's model (each round = one $p$-toss + one fair toss).
- **Theorem A** [proved]: (B$_\alpha$) ⇒ (U$_\alpha$), with an explicit uniform tail bound (§2).
- **Theorem B** [proved]: for every $\alpha>0$ there is $f$ with (U$_\alpha$) and $E_k(f)\asymp k^{-2\alpha}$; so (B$_\alpha$) fails and
  **the "only if" half of the suggested conjecture is false** (§4).
- **Proposition C** [proved], $0<\alpha<1$: for $f_0=\frac12+c|x-\frac12|^{2\alpha}$ every factory with $\sup_p\P_p(N>n)=O(n^{-\alpha})$ has
  $\mathbf E_{1/2}N^\alpha=\infty$; so $f_0\notin$(U$_\alpha$) although $E_k(f_0)\asymp k^{-2\alpha}$. With Theorem B: (U$_\alpha$) is not a
  function of $(E_k(f))_k$ under any monotone or $\asymp$-invariant rule (§5).
- Conjecture D and the smallest missing lemmas (§7); numerics (§8); ledger (§9).

## 0. Conventions and the reused toolbox

$\Pi_d$: real polynomials of degree $\le d$; $p_{n,k}(x)=\binom nkx^k(1-x)^{n-k}$; $c^{(n)}_k(P)$: degree-$n$ Bernstein coefficients;
$\mathcal B^+_n=\{P\in\Pi_n:c^{(n)}_k(P)\ge0\ \forall k\}$; $P\preceq_nQ$ iff $Q-P\in\mathcal B^+_n$; $B_nF=\sum_kF(k/n)p_{n,k}$;
$\|\cdot\|$ = sup norm on $[0,1]$; $\varphi(x)=\sqrt{x(1-x)}$; $\Delta_n(x)=\max\{\varphi(x)/\sqrt n,1/n\}$; $E_k(f)=\inf_{P\in\Pi_k}\|f-P\|$.
$\mathbf E_pN^\alpha=\sum_{n\ge0}((n+1)^\alpha-n^\alpha)\P_p(N>n)$ (because $N^\alpha=\sum_{n<N}((n+1)^\alpha-n^\alpha)$), and
$\alpha\min(1,2^{\alpha-1})n^{\alpha-1}\le(n+1)^\alpha-n^\alpha\le\alpha\max(1,2^{\alpha-1})n^{\alpha-1}$ for $n\ge1$.

[BF] = the project paper `paper/bernoulli-factory/main.tex`, *New coins from old at integer smoothness: a conjecture of Holtz,
Nazarov and Peres*, Curated by Paata Ivanisvili (audited, FINAL). Used verbatim:
- [BF, Lemma 2.1] (elevation): for $P\in\Pi_m$, $m\le n$: $c^{(n)}_k(P)=\sum_jH_{n,m}(k,j)c^{(m)}_j(P)$, $H_{n,m}(k,\cdot)$ the
  hypergeometric law (mean $j/m=k/n$); $\mathcal B^+_m\subset\mathcal B^+_n$; $P\preceq_nQ\Rightarrow P\le Q$.
- [BF, Lemma 2.2]: (a) $1/n\le\Delta_n\le n^{-1/2}$; (b) $\Delta_n(y)\le\Delta_n(x)+|y-x|$, via
  $\Delta_n(y)^2\le\Delta_n(x)^2+|y-x|\Delta_n(x)$; (c) $\Delta_n\le\Delta_m\le2\Delta_n$ for $m\le n\le2m$.
- [BF, Lemma 2.3] (moments): for $s\ge1$ there is $C_s\ge1$ with $\sum_k|k/n-x|^sp_{n,k}(x)\le C_s\Delta_n(x)^s$ and, for $x=k/n$,
  $\sum_jH_{n,m}(k,j)|j/m-x|^s\le C_s\Delta_m(x)^s$ ($m\le n$).
- [BF, Prop. 2.4] = HNP Result 3 in the fair-coin form (ii′), both directions, any $S\subset[0,1]$.
- [BF, Def. 5.1, Lemma 5.2] (local quasi-interpolant of order $q\ge1$): for $n\ge\max\{q,2q-2\}$ linear functionals
  $\lambda_{n,k}(g)=\sum_{i=0}^qw_{k,i}g(z_{k,i})$ with (R) $\lambda_{n,k}(P)=c^{(n)}_k(P)$ for $P\in\Pi_q$; (Loc) $z_{k,i}\in[0,1]$,
  $|z_{k,i}-k/n|\le\Delta_n(k/n)/2$; ($\Lambda$) $\sum_i|w_{k,i}|\le\Lambda_q$ ($\Lambda_q\ge1$ explicit). Write $\mathrm{QI}_ng:=\sum_k\lambda_{n,k}(g)p_{n,k}$.
- [BF, Lemma 6.1] (HNP barrier, any exponent $\beta>0$): with $\varphi^{(\beta)}_n(x):=\theta n^{-\beta}+(x(1-x)/n)^{\beta/2}$,
  $\theta\ge\theta_0(\beta)\ (\ge1)$, $\gamma_\beta:=(2^{\beta/2}-1)/2$: for all $m\ge1$, $0\le k\le2m$,
  $\sum_jH_{2m,m}(k,j)\varphi^{(\beta)}_m(j/m)\ge(1+\gamma_\beta)\varphi^{(\beta)}_{2m}(k/2m)$; and $\Delta_n^\beta\le\varphi^{(\beta)}_n\le(\theta+1)\Delta_n^\beta$.
- [BF, Lemma 7.2] (filling) and [BF, Lemma 7.3] (rounding). The proof of Lemma 7.2 uses only properties (a)–(c) of [BF, Prop. 7.1],
  so it gives verbatim:

**(F) Fill-and-round.** Let $n_0\ge1$, $\mathcal L=\{n_02^\ell\}$, $f:[0,1]\to(0,1)$, and for $n\in\mathcal L$ let $g_n,h_n\in\Pi_n$ satisfy
$0\le c^{(n)}_k(g_n)\le c^{(n)}_k(h_n)\le1$, $g_n\preceq_{2n}g_{2n}$, $h_{2n}\preceq_{2n}h_n$, $g_n\le f\le h_n$, and $h_n-g_n\to0$ pointwise
along $\mathcal L$. Then there is a factory for $f$ with $\P_p(N>m)\le1$ for $m<n_0$ and $\P_p(N>m)\le(h_{m'}-g_{m'})(p)+2^{1-m}$ for
$m\ge n_0$, $m'=\max\{n\in\mathcal L:n\le m\}$. Consequently
$$\mathbf E_pN^\alpha\le n_0^\alpha+c'_\alpha+(2^\alpha-1)\sum_{n\in\mathcal L}n^\alpha(h_n-g_n)(p),\qquad c'_\alpha:=\sum_{m\ge1}((m+1)^\alpha-m^\alpha)2^{1-m},\tag{0.1}$$
using $\sum_{m=n}^{2n-1}((m+1)^\alpha-m^\alpha)=(2^\alpha-1)n^\alpha$. [proved: [BF, Lemmas 7.2, 7.3, Prop. 2.4(b)]]

Two elementary facts used repeatedly:

**(Δ) ratio bounds.** (i) $\Delta_n(u)\le\sqrt{m/n}\,\Delta_m(u)$ for $m\le n$ (both entries of the max scale correctly).
(ii) $\Delta_n(x)/\Delta_n(u)\le2(1+|u-x|/\Delta_n(x))$ (HNP Lemma 12). *Proof of (ii):* with $D=\Delta_n(x)$, $d=\Delta_n(u)$, $t=|u-x|$,
[BF, Lemma 2.2(b)] gives $D^2\le d^2+td$. If $d\ge D/2$ the ratio is $\le2$; otherwise $td\ge\frac34D^2$, so $D/d\le\frac43t/D$. ∎
(iii) If $J/m$ has law $H_{2m,m}(k,\cdot)$, $x=k/2m$, then $T:=J/m-x$ has $\mathbf ET=0$, $\mathbf ET^2=x(1-x)/(2m-1)$, so
$\mathbf E|T|\le1/(2\sqrt m)$; if $K\sim\mathrm{Bin}(n,p)$ then $\mathbf E|K/n-p|\le1/(2\sqrt n)$; and (Hoeffding)
$\mathbf Ee^{t|K-np|}\le2e^{nt^2/8}$.

**Lemma 0.1 (weighted Bernstein inequality)** [proved]. For $s\ge1$ there are $C_s$ (with $C_1=1$, $C_{s+1}=\sqrt8(8/3)^{s/2}C_s$) such that
for $d\ge1$, $Q\in\Pi_d$, $u\in(0,1)$: $|Q^{(s)}(u)|\le C_s(d/\varphi(u))^s\|Q\|$. Consequently, with $C'_s:=\max\{C_s,2^s\}$,
$$|Q^{(s)}(u)|\le C'_s\,\|Q\|\,\Delta_{d^2}(u)^{-s}\qquad(u\in[0,1]).\tag{0.2}$$
*Proof.* Bernstein's inequality on an interval $[a,b]$ (rescaled from $[-1,1]$, [DeVore–Lorentz, Ch. 4]): $|P'(x)|\le d\|P\|_{[a,b]}/\sqrt{(x-a)(b-x)}$
for $P\in\Pi_d$. On $[0,1]$ this is the case $s=1$. Induction: let $u\le\frac12$ (else use $Q(1-\cdot)$), $I=[u/2,1-u/2]$. On $I$,
$\varphi\ge\varphi(u/2)$ and $\varphi(u/2)^2\ge\frac38u\ge\frac38\varphi(u)^2$, so by induction $\|Q^{(s)}\|_I\le C_s(8/3)^{s/2}(d/\varphi(u))^s\|Q\|$.
Bernstein on $I$ applied to $Q^{(s)}\in\Pi_d$ at $u$: $(u-u/2)(1-u/2-u)\ge u/8\ge\varphi(u)^2/8$, so
$|Q^{(s+1)}(u)|\le\sqrt8\,d\,\varphi(u)^{-1}\|Q^{(s)}\|_I$. This is the induction step. For (0.2): if $\varphi(u)/d\ge1/d^2$ then
$\Delta_{d^2}(u)=\varphi(u)/d$ and the first bound applies; otherwise $\Delta_{d^2}(u)=d^{-2}$ and Markov's inequality on $[0,1]$
($\|P'\|\le2d^2\|P\|$, iterated) gives $|Q^{(s)}(u)|\le(2d^2)^s\|Q\|=2^s\Delta_{d^2}(u)^{-s}\|Q\|$. ∎

## 1. Reformulation (both versions)

By [BF, Prop. 2.4] and (F): (U$_\alpha$) holds iff there are $g_n,h_n$ with (i), (iii), (iv) (no lattice condition) and
$\sup_p\sum_nn^{\alpha-1}(h_n-g_n)(p)<\infty$; (P$_\alpha$) iff the same with "$<\infty$ for each $p$". (Rounding adds $2^{1-n}$; the
necessity direction is [BF, Prop. 2.4(a)].) [proved]

## 2. Theorem A: the Besov condition suffices (uniformly)

**Local approximation numbers.** For $q\ge1$, $M\ge1$, a bounded $f$ and $n\ge1$ put
$$\varepsilon_n(f)=\varepsilon^{(q,M)}_n(f):=\sup_{x\in[0,1]}\ \min_{P\in\Pi_q}\ \sup_{y\in[0,1]}\ |f(y)-P(y)|\Bigl(1+\frac{|y-x|}{\Delta_n(x)}\Bigr)^{-M}.$$
(The min exists: the inner sup is a norm-like convex coercive function of $P$ on the finite-dimensional $\Pi_q$.) Clearly
$\varepsilon_n(f)\le\|f\|$; the weight makes $\varepsilon_n$ *sup-inside*: it measures the worst local error at scale $\Delta_n(x)$.

**Proposition A0** [proved]. Let $\alpha>0$, $q\ge1$, $M\ge1$, $f:[0,1]\to(0,1)$ continuous with $\sum_{\ell\ge0}2^{\ell\alpha}\varepsilon_{2^\ell}(f)<\infty$.
Put $C_B:=\Lambda_q(3/2)^M[1+2^{M-1}(1+C_M)]$. Then there are a power of two $n_1$ (depending on $f$) and a factory for $f$ with
$$\P_p(N>m)\le2C_B\sum_{\ell:\,2^\ell>m/2}\varepsilon_{2^\ell}(f)+2^{1-m}\quad(m\ge n_1),\qquad
\sup_p\mathbf E_pN^\alpha\le n_1^\alpha+c'_\alpha+\frac{2^{\alpha+1}C_B}{1-2^{-\alpha}}\sum_{\ell}2^{\ell\alpha}\varepsilon_{2^\ell}(f).$$

*Proof.* Let $\mathcal L=\{n_12^\ell\}$ with $n_1$ a power of two, $n_1\ge\max\{2,q,2q-2\}$, to be enlarged once below. For $n\in\mathcal L$ let
$f_n:=\mathrm{QI}_nf$, $\varepsilon_n:=\varepsilon_n(f)$, $c_n:=C_B\sum_{m\in\mathcal L,m\ge n}\varepsilon_m$, $g_n:=f_n-c_n$, $h_n:=f_n+c_n$.

*(A′) $|f_n-f|\le C_B\varepsilon_n$.* Fix $p$, let $\Delta=\Delta_n(p)$ and $P$ a minimizer for $x=p$; $R:=f-P$ satisfies
$|R(y)|\le\varepsilon_n(1+|y-p|/\Delta)^M$. By (R), $\mathrm{QI}_nP=P$, so $f_n(p)-f(p)=\sum_kp_{n,k}(p)\lambda_{n,k}(R)-R(p)$. With
$u_k=|k/n-p|/\Delta$, (Loc) and [BF, Lemma 2.2(b)] give for every node $z$ of $\lambda_{n,k}$: $|z-p|\le|k/n-p|+\frac12(\Delta+|k/n-p|)$, i.e.
$1+|z-p|/\Delta\le\frac32(1+u_k)$. By ($\Lambda$), $|\lambda_{n,k}(R)|\le\Lambda_q\varepsilon_n(3/2)^M(1+u_k)^M\le\Lambda_q\varepsilon_n(3/2)^M2^{M-1}(1+u_k^M)$,
and [BF, Lemma 2.3] gives $|f_n(p)-f(p)|\le\varepsilon_n[\Lambda_q(3/2)^M2^{M-1}(1+C_M)+1]\le C_B\varepsilon_n$ (as $\Lambda_q(3/2)^M\ge1$).

*(B′) The coefficients $d_{2n,k}:=c^{(2n)}_k(f_{2n}-f_n)=\lambda_{2n,k}(f)-\sum_jH_{2n,n}(k,j)\lambda_{n,j}(f)$ satisfy $|d_{2n,k}|\le C_B\varepsilon_n$.*
Fix $k$, $x=k/2n$, $\Delta=\Delta_n(x)$, $P$ a minimizer for this $x$ (at scale $\Delta_n(x)$), $R=f-P$. By (R) in degrees $2n$, $n$ and
[BF, Lemma 2.1], the contribution of $P$ cancels, so $d_{2n,k}=\lambda_{2n,k}(R)-\mathbf E\lambda_{n,J}(R)$, $J\sim H_{2n,n}(k,\cdot)$. Nodes of
$\lambda_{2n,k}$ are within $\Delta_{2n}(x)/2\le\Delta/2$ of $x$: $|\lambda_{2n,k}(R)|\le\Lambda_q(3/2)^M\varepsilon_n$. Nodes of $\lambda_{n,J}$ satisfy
$1+|z-x|/\Delta\le\frac32(1+|J/n-x|/\Delta)$ as in (A′); by [BF, Lemma 2.3] (hypergeometric form),
$\mathbf E|\lambda_{n,J}(R)|\le\Lambda_q(3/2)^M2^{M-1}(1+C_M)\varepsilon_n$. Add.

*Sandwich and consistency.* $c_n\ge C_B\varepsilon_n\ge|f_n-f|$ gives $g_n\le f\le h_n$. A constant $c$ has all Bernstein coefficients $c$ in every
degree, so $c^{(2n)}_k(g_{2n}-g_n)=d_{2n,k}+c_n-c_{2n}=d_{2n,k}+C_B\varepsilon_n\ge0$ and $c^{(2n)}_k(h_n-h_{2n})=-d_{2n,k}+C_B\varepsilon_n\ge0$.

*Coefficient range.* Let $\delta_f=\min_x\min\{f(x),1-f(x)\}>0$. By (R) for constants and ($\Lambda$),
$|\lambda_{n,k}(f)-f(k/n)|\le\Lambda_q\,\omega(f,\tfrac12n^{-1/2})$; and $c_n\to0$. Enlarge $n_1$ so that
$\Lambda_q\omega(f,\frac12n_1^{-1/2})+c_{n_1}\le\delta_f/2$; then all coefficients of $g_n,h_n$ ($n\in\mathcal L$) lie in $[\delta_f/2,1-\delta_f/2]$,
and $c^{(n)}_k(h_n-g_n)=2c_n\ge0$.

*Conclusion.* $h_n-g_n=2c_n\to0$. Apply (F): for $m\ge n_1$, $m'\in\mathcal L$, $m'>m/2$, so $\P_p(N>m)\le2c_{m'}+2^{1-m}$ gives the
tail bound. In (0.1), $\sum_{n\in\mathcal L}n^\alpha2c_n=2C_B\sum_{m\in\mathcal L}\varepsilon_m\sum_{n\in\mathcal L,n\le m}n^\alpha\le\frac{2C_B}{1-2^{-\alpha}}\sum_mm^\alpha\varepsilon_m$,
and $2^\alpha-1\le2^\alpha$. ∎

**Lemma A1 (local numbers from best approximation)** [proved]. Let $q\ge1$, $M=2q+2$, $C'':=2^{q+1}C'_{q+1}/(q+1)!$ ($C'_{q+1}$ from (0.2)). For
$n\ge1$ and $J:=\lfloor\log_2\sqrt n\rfloor$:
$$\varepsilon^{(q,2q+2)}_n(f)\le E_{2^J}(f)+2C''\sum_{i=1}^JE_{2^{i-1}}(f)\Bigl(\frac{2^i}{\sqrt n}\Bigr)^{q+1}.$$
*Proof.* Let $P_i\in\Pi_{2^i}$ be best approximations, $Q_0=P_0$, $Q_i=P_i-P_{i-1}$, so $\|Q_i\|\le2E_{2^{i-1}}$ ($i\ge1$). Fix $x$,
$\Delta=\Delta_n(x)$, and take $P:=T^q_xP_J$ (Taylor polynomial of degree $q$ at $x$). Since $\deg Q_0\le1\le q$, $T^q_xQ_0=Q_0$, and
$$|f(y)-P(y)|\le E_{2^J}+\sum_{i=1}^J|Q_i(y)-T^q_xQ_i(y)|\le E_{2^J}+\sum_{i=1}^J\frac{|y-x|^{q+1}}{(q+1)!}\max_{u\in[x,y]}|Q_i^{(q+1)}(u)|.$$
By (0.2) with $d=2^i$: $|Q_i^{(q+1)}(u)|\le C'_{q+1}\|Q_i\|\Delta_{4^i}(u)^{-q-1}$. Since $4^i\le4^J\le n$, (Δ)(i) gives
$\Delta_{4^i}(u)\ge(\sqrt n/2^i)\Delta_n(u)$, and (Δ)(ii) gives $\Delta_n(u)\ge\Delta/(2(1+|y-x|/\Delta))$ for $u\in[x,y]$. Hence the $i$-th term is at
most $C''\|Q_i\|(2^i/\sqrt n)^{q+1}(|y-x|/\Delta)^{q+1}(1+|y-x|/\Delta)^{q+1}\le2C''E_{2^{i-1}}(2^i/\sqrt n)^{q+1}(1+|y-x|/\Delta)^{2q+2}$. ∎

**Theorem A** [proved]. Let $\alpha>0$ and $f:[0,1]\to(0,1)$ continuous with $\sum_{k\ge1}k^{2\alpha-1}E_k(f)<\infty$ (B$_\alpha$). Fix $q\ge1$
with $q+1>2\alpha$. Then $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$, and
$\sup_p\P_p(N>m)\le2C_B\sum_{2^\ell>m/2}\varepsilon^{(q,2q+2)}_{2^\ell}(f)+2^{1-m}$ for $m\ge n_1(f)$.

*Proof.* By Proposition A0 with $M=2q+2$ it suffices that $\sum_\ell2^{\ell\alpha}\varepsilon_{2^\ell}<\infty$. With Lemma A1 and $n=2^\ell$,
$J=\lfloor\ell/2\rfloor$: $\sum_\ell2^{\ell\alpha}E_{2^{\lfloor\ell/2\rfloor}}=(1+2^\alpha)\sum_J4^{J\alpha}E_{2^J}$, and, since $\alpha-\frac{q+1}2<0$,
$$\sum_\ell2^{\ell\alpha}\sum_{i=1}^{\lfloor\ell/2\rfloor}E_{2^{i-1}}2^{i(q+1)}2^{-\ell(q+1)/2}=\sum_{i\ge1}E_{2^{i-1}}2^{i(q+1)}\sum_{\ell\ge2i}2^{\ell(\alpha-\frac{q+1}2)}
=\frac{4^\alpha}{1-2^{\alpha-\frac{q+1}2}}\sum_{i\ge0}4^{i\alpha}E_{2^i}.$$
So $\sum_\ell2^{\ell\alpha}\varepsilon_{2^\ell}\le C_3\sum_{i\ge0}4^{i\alpha}E_{2^i}$, $C_3:=1+2^\alpha+2C''4^\alpha/(1-2^{\alpha-(q+1)/2})$. Finally
$4^{i\alpha}E_{2^i}\le c_\alpha^{-1}\sum_{2^{i-1}<k\le2^i}k^{2\alpha-1}E_k$ for $i\ge1$ ($E_k$ nonincreasing), so the right side is finite. ∎

**Remarks on Theorem A.**
1. [proved] *Power tails in HNP's model.* If $E_k(f)=O(k^{-2s})$, $s>0$, take $q+1>2s$; Lemma A1 gives $\varepsilon_n=O(n^{-s})$, and
   Proposition A0 gives $\sup_p\P_p(N>m)=O(m^{-s})$ with fair tosses counted. This re-proves, for one coin and in HNP's counting, the
   sufficiency half of Taylor's Theorem 1.1 (arXiv:2610.38964), by a Nacu–Peres sandwich instead of an oblivious mixture.
2. *Novelty.* In Taylor's convention (fair coins free) the implication (B$_\alpha$) ⇒ (U$_\alpha$) also follows from his Prop. 3.3
   mechanism with summable budgets; so Theorem A is a modest strengthening (HNP's model, explicit tail). The DT form of (B$_\alpha$)
   allows endpoint behaviour such as $x^{s}$ near $0$ (DT smoothness, not classical); HNP Theorem 8 only gives $C^\beta$, $\beta>2\alpha$.
3. *Pointwise.* Theorem A gives (P$_\alpha$) under (B$_\alpha$) as well; nothing sharper is claimed for (P$_\alpha$) (§6).
4. *Why a constant barrier suffices here and nowhere else.* The barrier $c_n$ is the same at every $p$, so the moment is controlled
   by $\sum_nn^{\alpha}\sup_x(\text{local error})$: "sup inside". Theorem B shows that the true class is larger.
