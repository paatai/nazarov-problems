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

## 3. Why "only if" should fail: sup and sum do not commute

(U$_\alpha$) asks for $\sup_p\sum_nn^{\alpha-1}T_n(p)<\infty$ ($T_n=h_n-g_n$), while Theorem A's hypothesis is essentially
$\sum_nn^{\alpha-1}\sup_pT_n(p)<\infty$; indeed Proposition A0 gives $\sum_mm^{\alpha-1}\sup_p\P_p(N>m)<\infty$ under (B$_\alpha$).
A function whose irregularities at different scales sit at *different, well-separated places* lets each $p$ see only $O(1)$ scales.
The danger is that a sharp feature of width $w$ forces large tails at all $p$ within distance $\gg w$ (a polynomial of degree
$n\ll w^{-2}$ cannot resolve it), and consistency forces these tails to persist over many degrees. Lemma B1 shows that the damage
can be confined: at distance $\delta$ from a bump of width $w$ and height $\varepsilon w^{2\alpha}$ the moment contribution is
$O(\varepsilon\min\{1,(w/\delta)^\alpha\})$.

## 4. Theorem B: (U$_\alpha$) does not imply (B$_\alpha$)

**Parameters** (depending only on $\alpha$, a chosen integer $q\ge1$ with $\beta:=q+1>2\alpha$, and a bump profile $\psi$).
$L:=\beta$; $\theta:=\theta_0(\beta)$, $\gamma:=\gamma_\beta=(2^{\beta/2}-1)/2$, $\varphi_n:=\varphi^{(\beta)}_n$ [BF, Lemma 6.1];
$\psi\in C^\infty(\mathbb R)$, $\operatorname{supp}\psi\subset(-1,1)$, $0\le\psi\le1$, $\psi(0)=1$;
$$c_*:=\frac{\gamma}{L(\theta+1)2^{2\beta}(C_1+C_{\beta+1})},\quad K_\psi:=3^L\max\Bigl\{1,\frac{\|\psi^{(\beta)}\|_\infty}{\beta!}\Bigr\},\quad
C'_B:=\Lambda_q(3/2)^L[1+2^{L-1}(1+C_L)],\quad D:=\frac{2^{\beta+1}C'_BK_\psi}{\gamma},$$
$$c_0:=\max\Bigl\{\frac L2,\ \frac{L}{4(1-2^{-\alpha/2})},\ \frac1{c_*}\Bigr\},\qquad A:=2\bigl(3^L\Lambda_q+D(\theta+1)\bigr),$$
$n_0$ := least power of two $\ge\max\{2,q,2q-2\}$, $\mathcal L:=\{n_02^\ell:\ell\ge0\}$, $\mathcal K(u):=(1+u^2)^{-L/2}$ (even, decreasing in
$|u|$, $0<\mathcal K\le1$, $|(\log\mathcal K)'|\le L/2$). Note $c_*\le1$ and $Lc_*\le1$.

**Lemma B1 (one bump)** [proved]. Let $0<w\le1/16$, $\xi\in[1/4,3/4]$, $0<\varepsilon\le1$, $a:=\varepsilon w^{2\alpha}$, $b(y):=a\psi((y-\xi)/w)$.
Let $N_b:=\min\{n\in\mathcal L:n\ge(c_*w)^{-2}\}$, $\rho_n:=(N_b/2n)^{\alpha/2}$, $W(y):=aw^{-\beta}(1+|y-\xi|/w)^{-L}$, and for $n\in\mathcal L$:
- *unresolved* ($n<N_b$): $\Phi_n(y):=Aa\rho_n\mathcal K((y-\xi)\sqrt n/c_0)$, $G_n:=-B_n\Phi_n$, $H_n:=B_n\Phi_n$;
- *resolved* ($n\ge N_b$): $G_n:=\mathrm{QI}_nb-D\,B_n[W\varphi_n]$, $H_n:=\mathrm{QI}_nb+D\,B_n[W\varphi_n]$.

Then for all $n\in\mathcal L$ and $p\in[0,1]$, with $\tau_n:=H_n-G_n$ and $\delta:=|p-\xi|$:
- (S1) $G_n\le b\le H_n$ on $[0,1]$;
- (S2) $G_n\preceq_{2n}G_{2n}$ and $H_{2n}\preceq_{2n}H_n$;
- (S3) $\tau_n\in\mathcal B^+_n$, and every degree-$n$ Bernstein coefficient of $G_n,H_n$ has modulus $\le K_4\varepsilon w^\alpha$, $K_4:=Ac_*^{-\alpha}$;
- (S4) $\tau_n(p)\le K_2a\rho_n\mathcal K(\delta\sqrt n/c_0)$ if $n<N_b$, and $\tau_n(p)\le K_3a(\Delta_n(p)/w)^\beta(1+\delta/w)^{-L}$ if $n\ge N_b$,
  where $K_2:=5A$, $K_3:=2^{\beta+1}D(\theta+1)(1+C_{2\beta}^{1/2})$;
- (S5) $\sum_{n\in\mathcal L}n^\alpha\tau_n(p)\le K_5\,\varepsilon\min\{1,(w/\delta)^\alpha\}$, where
  $K_5:=\frac{K_3c_*^{\beta-2\alpha}}{1-2^{\alpha-\beta/2}}+\frac{2K_2c_0^\alpha c_*^{-\alpha}}{1-2^{-\alpha/2}}$.

*Proof.* Throughout, if $N_b>n_0$ then $N_b/2\in\mathcal L$ and, by minimality, $N_b/2<(c_*w)^{-2}$; for $n\ge N_b$,
$\Delta_n\le n^{-1/2}\le c_*w\le w$ ([BF, Lemma 2.2(a)]). $W$ is log-Lipschitz with constant $L/w$:
$W(y)\ge W(x)e^{-L|y-x|/w}$; $\Phi_n$ is log-Lipschitz with constant $L\sqrt n/(2c_0)$.

*Step 1 (local error, $\Delta:=\Delta_n(x)\le w$).* There is $P_x\in\Pi_q$ with $P_x(x)=b(x)$ and
$$|b(y)-P_x(y)|\le K_\psi W(x)\Delta^\beta(1+|y-x|/\Delta)^L\qquad(y\in[0,1]).\tag{4.1}$$
If $|x-\xi|\le2w$, let $P_x$ be the Taylor polynomial of degree $q$ of $b$ at $x$: $|b(y)-P_x(y)|\le\frac{\|\psi^{(\beta)}\|}{\beta!}aw^{-\beta}|y-x|^\beta$,
and $W(x)\ge3^{-L}aw^{-\beta}$, $|y-x|^\beta\le\Delta^\beta(1+|y-x|/\Delta)^\beta$. If $|x-\xi|>2w$, let $P_x=0$; then $b(x)=0$, and $b(y)\ne0$
forces $|y-\xi|<w$, hence $|y-x|\ge|x-\xi|/2$; also $1+|x-\xi|/w\le\frac32|x-\xi|/w$, so (with $L=\beta$)
$K_\psi W(x)\Delta^\beta(1+|y-x|/\Delta)^\beta\ge3^\beta aw^{-\beta}(\tfrac{2w}{3|x-\xi|})^{\beta}\Delta^\beta(\tfrac{|x-\xi|}{2\Delta})^\beta=a\ge|b(y)|$.

*Step 2 (barrier with margin, $\Delta_n\le c_*w$).* (a) For $x=k/2n$, $J\sim H_{2n,n}(k,\cdot)$, $T=J/n-x$:
$\mathbf E[(W\varphi_n)(J/n)]\ge(1+\gamma/2)W(x)\varphi_{2n}(x)$. (b) For $K\sim\mathrm{Bin}(n,p)$:
$B_n[W\varphi_n](p)\ge\frac342^{-\beta/2}W(p)\Delta_n(p)^\beta$.
For (a): $\mathbf E[(W\varphi_n)(J/n)]\ge W(x)\{\mathbf E\varphi_n(J/n)-\frac Lw\mathbf E[\varphi_n(J/n)|T|]\}$ by $e^{-t}\ge1-t$. The first term is
$\ge(1+\gamma)\varphi_{2n}(x)$ [BF, Lemma 6.1]. By $\varphi_n\le(\theta+1)\Delta_n^\beta$, [BF, Lemma 2.2(b)] and convexity,
$\varphi_n(J/n)\le(\theta+1)2^{\beta-1}(\Delta_n(x)^\beta+|T|^\beta)$, so [BF, Lemma 2.3] gives
$\frac Lw\mathbf E[\varphi_n(J/n)|T|]\le\frac Lw(\theta+1)2^{\beta-1}(C_1+C_{\beta+1})\Delta_n(x)^{\beta+1}\le\gamma2^{-\beta-1}\Delta_n(x)^\beta\le\frac\gamma2\Delta_{2n}(x)^\beta\le\frac\gamma2\varphi_{2n}(x)$,
using $\Delta_n(x)\le c_*w$ and $\Delta_n\le2\Delta_{2n}$. For (b): $\beta\ge2$, Jensen and $\mathbf E[\frac Kn(1-\frac Kn)]=p(1-p)(1-\frac1n)$ give
$\mathbf E\varphi_n(K/n)\ge\theta n^{-\beta}+(\frac{p(1-p)}{2n})^{\beta/2}\ge2^{-\beta/2}\Delta_n(p)^\beta$ ($n\ge2$, $\theta\ge1$); the error term is
$\le\gamma2^{-\beta-1}\Delta_n(p)^\beta$ as in (a) (binomial moments), and $\gamma2^{-\beta-1}=(2^{\beta/2}-1)2^{-\beta-2}\le\frac142^{-\beta/2}$.

*Step 3 (resolved regime: (S1), (S2) for $n\ge N_b$).* As in (B′) of Proposition A0 with $M=L$ and $R=b-P_x$ ($x=k/2n$, scale
$\Delta_n(x)$), (4.1) gives $|d_{2n,k}|\le C'_BK_\psi W(x)\Delta_n(x)^\beta$, where $d_{2n,k}:=c^{(2n)}_k(\mathrm{QI}_{2n}b-\mathrm{QI}_nb)$. By
[BF, Lemma 2.1], $c^{(2n)}_k(G_{2n}-G_n)=d_{2n,k}+D\{\mathbf E[(W\varphi_n)(J/n)]-W(x)\varphi_{2n}(x)\}$, and Step 2(a) with
$\varphi_{2n}\ge\Delta_{2n}^\beta\ge2^{-\beta}\Delta_n^\beta$ bounds the brace below by $\frac\gamma22^{-\beta}W(x)\Delta_n(x)^\beta$; by the choice of $D$
this is $\ge|d_{2n,k}|/D$. The same for $H_n-H_{2n}$ (with $-d_{2n,k}$). Sandwich: as in (A′) (now $R(p)=0$ because $P_p(p)=b(p)$),
$|\mathrm{QI}_nb(p)-b(p)|\le C'_BK_\psi W(p)\Delta_n(p)^\beta$, and by Step 2(b),
$D\,B_n[W\varphi_n](p)\ge\frac34 2^{-\beta/2}D\,W(p)\Delta_n(p)^\beta=\frac{3\cdot2^{\beta/2}}{2\gamma}C'_BK_\psi W(p)\Delta_n(p)^\beta\ge C'_BK_\psi W(p)\Delta_n(p)^\beta$.

*Step 4 (unresolved regime).* By log-Lipschitz continuity and $\mathbf E|T|,\mathbf E|K/n-p|\le1/(2\sqrt n)$ ((Δ)(iii)):
$$\mathbf E\,\Phi_n(J/n)\ge(1-\tfrac L{4c_0})\Phi_n(x),\qquad B_n\Phi_n(p)\ge(1-\tfrac L{4c_0})\Phi_n(p),\qquad 1-\tfrac L{4c_0}\ge\max\{\tfrac12,2^{-\alpha/2}\}.\tag{4.2}$$
(S2) for $n,2n<N_b$: $\mathcal K$ decreasing gives $\Phi_{2n}\le2^{-\alpha/2}\Phi_n$ pointwise, so
$c^{(2n)}_k(H_n-H_{2n})=\mathbf E\Phi_n(J/n)-\Phi_{2n}(x)\ge(2^{-\alpha/2}-2^{-\alpha/2})\Phi_n(x)=0$; the same number is $c^{(2n)}_k(G_{2n}-G_n)$.
(S1): $G_n\le0\le b$. If $|p-\xi|<w$: $\rho_n\ge1$ (as $n\le N_b/2$) and $|p-\xi|\sqrt n/c_0\le w\sqrt{N_b/2}/c_0<1/(c_*c_0)\le1$, so
$H_n(p)\ge\frac12Aa\,\mathcal K(1)=\frac12Aa2^{-L/2}\ge a\ge b(p)$; if $|p-\xi|\ge w$, $b(p)=0\le H_n(p)$.

*Step 5 (transition $n=N_b/2$, $2n=N_b$; only if $N_b>n_0$).* Let $x=k/N_b$. Nodes of $\lambda_{N_b,k}$ lie within $c_*w/2$ of $x$, so
$|\lambda_{N_b,k}(b)|\le\Lambda_qa\mathbf 1\{|x-\xi|<2w\}\le3^L\Lambda_qa(1+|x-\xi|/w)^{-L}$; and
$DW(x)\varphi_{N_b}(x)\le D(\theta+1)aw^{-\beta}(c_*w)^\beta(1+|x-\xi|/w)^{-L}\le D(\theta+1)a(1+|x-\xi|/w)^{-L}$. Hence
$|c^{(N_b)}_k(G_{N_b})|,|c^{(N_b)}_k(H_{N_b})|\le\frac A2a(1+|x-\xi|/w)^{-L}$. On the other side, by (4.2), $\rho_{N_b/2}=1$ and
$\sqrt{N_b/2}/c_0<1/(c_*c_0w)\le1/w$:
$c^{(N_b)}_k(H_{N_b/2})=\mathbf E\Phi_{N_b/2}(J/n)\ge\frac12Aa(1+(x-\xi)^2\tfrac{N_b}{2c_0^2})^{-L/2}\ge\frac A2a(1+|x-\xi|/w)^{-L}$.
So $c^{(N_b)}_k(H_{N_b/2}-H_{N_b})\ge0$ and $c^{(N_b)}_k(G_{N_b}-G_{N_b/2})=c^{(N_b)}_k(G_{N_b})+\mathbf E\Phi_{N_b/2}(J/n)\ge0$.

*Step 6 ((S3), (S4)).* $\tau_n=2B_n\Phi_n$ or $2DB_n[W\varphi_n]$, both in $\mathcal B^+_n$. Coefficients: unresolved, $|\cdot|\le Aa\rho_n\le
Aa\rho_{n_0}\le Aa(c_*w)^{-\alpha}=K_4\varepsilon w^\alpha$ (using $N_b/2<(c_*w)^{-2}$, $n_0\ge1$); resolved,
$|\cdot|\le\Lambda_qa+D(\theta+1)a\le Aa\le K_4\varepsilon w^\alpha$. Tails, unresolved: $\Phi_n(K/n)\le\Phi_n(p)e^{\frac{L}{2c_0\sqrt n}|K-np|}$ and Hoeffding
with $t=L/(2c_0\sqrt n)$, $nt^2/8\le1/8$: $\tau_n(p)\le2\cdot2e^{1/8}Aa\rho_n\mathcal K(\delta\sqrt n/c_0)\le K_2a\rho_n\mathcal K(\cdot)$. Resolved:
$\tau_n(p)\le2D(\theta+1)W(p)2^{\beta-1}\mathbf E[e^{L|V|/w}(\Delta^\beta+|V|^\beta)]$, $V=K/n-p$, $\Delta=\Delta_n(p)$; Cauchy–Schwarz, Hoeffding with
$t=2L/(wn)$, $nt^2/8=L^2/(2w^2n)\le(Lc_*)^2/2\le\frac12$, and Minkowski with [BF, Lemma 2.3] give
$\le2D(\theta+1)2^{\beta-1}(2e^{1/2})^{1/2}(1+C_{2\beta}^{1/2})W(p)\Delta^\beta\le K_3a(\Delta/w)^\beta(1+\delta/w)^{-L}$.

*Step 7 ((S5)).* Resolved part: $\Delta_n(p)\le n^{-1/2}$, $\alpha-\beta/2<0$, $N_b^{\alpha-\beta/2}\le(c_*w)^{\beta-2\alpha}$:
$\sum_{n\ge N_b}n^\alpha\tau_n(p)\le\frac{K_3aw^{-\beta}N_b^{\alpha-\beta/2}}{1-2^{\alpha-\beta/2}}(1+\delta/w)^{-L}\le\frac{K_3c_*^{\beta-2\alpha}}{1-2^{\alpha-\beta/2}}\varepsilon(1+\delta/w)^{-L}$,
and $(1+\delta/w)^{-L}\le\min\{1,(w/\delta)^\alpha\}$. Unresolved part (present only if $N_b>n_0$): $n^\alpha\rho_n=(N_b/2)^{\alpha/2}n^{\alpha/2}$ and
$\mathcal K(\delta\sqrt n/c_0)\le\min\{1,(\nu/n)^{L/2}\}$ with $\nu:=c_0^2/\delta^2$. Splitting $n\le\nu$ / $n>\nu$ (geometric sums over $n\in\mathcal L$,
$n\le N_b/2$, ratios $2^{\alpha/2}$ and $2^{(\alpha-L)/2}\le2^{-\alpha/2}$):
$\sum_{n<N_b}n^{\alpha/2}\min\{1,(\nu/n)^{L/2}\}\le\frac{2\min\{\nu,N_b/2\}^{\alpha/2}}{1-2^{-\alpha/2}}$. With $N_b/2<(c_*w)^{-2}$:
$K_2a(N_b/2)^{\alpha/2}\min\{\nu,N_b/2\}^{\alpha/2}\le K_2\varepsilon c_*^{-\alpha}w^{\alpha}\min\{c_0/\delta,1/(c_*w)\}^\alpha\le K_2\varepsilon c_0^\alpha c_*^{-\alpha}\min\{1,(w/\delta)^\alpha\}$
(as $c_0c_*\ge1$). ∎

**The function.** Fix an even integer $r>2\alpha$ and $j_0\ge10$ with $2^{j_0/2}>14(1+r/2)$. For $j\ge j_0$ let $w_j=2^{-j}$,
$\xi_j=\frac12+\frac142^{-j/2}$, $a_j=\varepsilon w_j^{2\alpha}$, $b_j(y)=a_j\psi((y-\xi_j)/w_j)$, and
$$f:=\tfrac12+\sum_{j\ge j_0}b_j .$$
*Separation:* for $j<j'$, $\xi_j-\xi_{j'}\ge\xi_j-\xi_{j+1}=\frac{1-2^{-1/2}}42^{-j/2}>\frac1{14}2^{-j/2}$. Hence the supports
$(\xi_j-w_j,\xi_j+w_j)$ are disjoint ($2^{-j/2}/14>2\cdot2^{-j}$ for $j\ge10$), the series converges uniformly, $f$ is continuous,
$C^\infty$ off $\{1/2\}$, and $\frac12\le f\le\frac12+\varepsilon$.

**Theorem B** [proved]. Let $\alpha>0$ and $f$ as above.
- (a) If $\varepsilon\le\varepsilon_0:=(1-2^{-\alpha})/(4K_4)$, then $f$ has a factory (HNP model) with
  $\sup_p\mathbf E_pN^\alpha\le n_0^\alpha+c'_\alpha+(2^\alpha-1)K_5\varepsilon\bigl(1+\frac{64^\alpha}{1-2^{-\alpha/2}}\bigr)<\infty$.
- (b) For every $\varepsilon>0$ there are $0<c\le C$ with $ck^{-2\alpha}\le E_k(f)\le Ck^{-2\alpha}$ for all $k\ge1$. Hence
  $\sum_kk^{2\alpha-1}E_k(f)=\infty$: (B$_\alpha$) fails, and the "only if" half of the suggested conjecture is false for every $\alpha>0$.

*Proof of (a).* Apply Lemma B1 to each $b_j$ ($w_j\le2^{-10}$, $\xi_j\in[\frac12,\frac58]$; the constants and $\mathcal L$ do not depend on
$j$), obtaining $G^{(j)}_n,H^{(j)}_n,\tau^{(j)}_n$. For $n\in\mathcal L$ put $g_n:=\frac12+\sum_jG^{(j)}_n$, $h_n:=\frac12+\sum_jH^{(j)}_n$. By (S3)
the coefficient series converge absolutely, $\sum_jK_4\varepsilon w_j^\alpha\le K_4\varepsilon/(1-2^{-\alpha})\le\frac14$, so $g_n,h_n\in\Pi_n$ have all
coefficients in $[\frac14,\frac34]$ and $c^{(n)}_k(h_n-g_n)=\sum_jc^{(n)}_k(\tau^{(j)}_n)\ge0$. Summing (S1) and, coefficientwise, (S2) gives
$g_n\le f\le h_n$, $g_n\preceq_{2n}g_{2n}$, $h_{2n}\preceq_{2n}h_n$. By (S5),
$\sum_{n\in\mathcal L}n^\alpha(h_n-g_n)(p)\le K_5\varepsilon\sum_j\min\{1,(w_j/|p-\xi_j|)^\alpha\}$. Call $j$ *close* if $|p-\xi_j|<2^{-j/2}/64$. Two
close indices $j<j'$ would give $\xi_j-\xi_{j'}<2^{-j/2}/32$, contradicting separation; so at most one $j$ is close, and for the others
$(w_j/|p-\xi_j|)^\alpha\le64^\alpha2^{-j\alpha/2}$. Hence the sum is $\le K_5\varepsilon(1+64^\alpha/(1-2^{-\alpha/2}))$ for every $p$; in particular
$h_n-g_n\to0$. Now (F) and (0.1) give the factory and the bound. ∎

*Proof of (b).* Upper bound: Jackson's theorem ($E_k(g)\le\mathrm{J}_sk^{-s}\|g^{(s)}\|$ for $g\in C^s[0,1]$, $k\ge s$; DeVore–Lorentz Ch. 7)
with an integer $s>2\alpha$, and $E_k(b_j)\le\|b_j\|=a_j$, give for $k\ge s$
$E_k(f)\le\sum_j\min\{\varepsilon w_j^{2\alpha},\mathrm J_s\|\psi^{(s)}\|\varepsilon k^{-s}w_j^{2\alpha-s}\}\le\varepsilon k^{-2\alpha}\bigl(\frac1{1-4^{-\alpha}}+\frac{\mathrm J_s\|\psi^{(s)}\|}{1-2^{2\alpha-s}}\bigr)$
(split at $w_j\le1/k$; subadditivity of $E_k$ over a norm-convergent series), and $E_k(f)\le\|f-\frac12\|\le\varepsilon\le\varepsilon s^{2\alpha}k^{-2\alpha}$
for $k<s$. So $E_k(f)\le C_U\varepsilon k^{-2\alpha}$ for all $k\ge1$, with $C_U$ independent of $\varepsilon$.
Lower bound (Stechkin type). Let $\Delta^r_hF(t)=\sum_{i=0}^r(-1)^{r-i}\binom riF(t+ih)$, $t_j:=\xi_j-\frac r2w_j$. The stencil
$\{\xi_j+(i-\frac r2)w_j\}$ lies in $[\frac14,\frac34]$, meets $\operatorname{supp}b_j$ only at $\xi_j$ ($\operatorname{supp}\psi\subset(-1,1)$), and misses
$\operatorname{supp}b_{j'}$ for $j'\ne j$, because $|\xi_j-\xi_{j'}|>\frac1{14}2^{-\min(j,j')/2}>(\frac r2+1)2^{-\min(j,j')}\ge\frac r2w_j+w_{j'}$ (choice of
$j_0$). Hence $|\Delta^r_{w_j}f(t_j)|=\binom r{r/2}a_j$. Let $P_i$ be best approximations of degree $2^i$, $Q_i=P_i-P_{i-1}$; $P_0^{(r)}=0$ and
$\|Q_i\|\le2E_{2^{i-1}}\le2C_U\varepsilon4^{-(i-1)\alpha}$. On $[\frac14,\frac34]$, $\varphi\ge\sqrt3/4$, so Lemma 0.1 gives
$\|P_m^{(r)}\|_{[1/4,3/4]}\le\sum_{i=1}^mC_r(4\cdot2^i/\sqrt3)^r2C_U\varepsilon4^{-(i-1)\alpha}\le C_6\varepsilon2^{m(r-2\alpha)}$,
$C_6:=2C_rC_U(4/\sqrt3)^r4^\alpha/(1-2^{-(r-2\alpha)})$. Since $|\Delta^r_hP(t)|\le h^r\|P^{(r)}\|_{[t,t+rh]}$ and $|\Delta^r_h(f-P)|\le2^r\|f-P\|$,
for $m=j-\sigma\ge0$:
$$\tbinom r{r/2}\varepsilon2^{-2\alpha j}\le2^rE_{2^m}(f)+C_6\varepsilon2^{-jr}2^{m(r-2\alpha)}=2^rE_{2^m}(f)+C_6\varepsilon2^{-2\alpha j}2^{-\sigma(r-2\alpha)}.$$
Fix $\sigma$ (independent of $\varepsilon$) with $C_62^{-\sigma(r-2\alpha)}\le\frac12\binom r{r/2}$. Then $E_{2^m}(f)\ge c_7\varepsilon4^{-m\alpha}$ for all
$m\ge m_0:=\max\{j_0,\sigma\}-\sigma$, $c_7:=2^{-r-1}\binom r{r/2}4^{-\alpha\sigma}$. Monotonicity of $E_k$ gives $E_k(f)\ge c_7\varepsilon4^{-\alpha}k^{-2\alpha}$ for
$k\ge2^{m_0}$, and $E_k(f)\ge E_{2^{m_0}}(f)>0$ for smaller $k$. ∎

**Remarks on Theorem B.**
1. In DT terms, $f$ lies in the Zygmund-type class $\omega^r_\varphi(f,t)=O(t^{2\alpha})$ but not in $B^{2\alpha}_{\infty,1}(\varphi)$. By Markov's
   inequality any factory for any $f\in$(U$_\alpha$) has $\sup_p\P_p(N>n)=O(n^{-\alpha})$, so Taylor's Theorem 1.1 already forces
   $E_k=O(k^{-2\alpha})$; Theorem B shows that nothing beyond this "weak-type" information on $(E_k)$ is necessary.
2. The obstruction is spatial: Proposition A0 shows that (B$_\alpha$) gives $\sum_mm^{\alpha-1}\sup_p\P_p(N>m)<\infty$. Whether conversely
   $\sum_mm^{\alpha-1}\sup_p\P_p(N>m)<\infty$ for some factory implies (B$_\alpha$) (a summable form of Taylor's Proposition 4.3) is **[open]**;
   if true, Theorem B says exactly that $\sup_p$ and $\sum_n$ cannot be interchanged in (U$_\alpha$).
3. The decreasing heights $\rho_n$ in the unresolved regime are forced: averaging a profile at its maximum strictly lowers it, so a
   barrier of constant height cannot be consistent (cf. [BF, Remark 7.4] for the analogous phenomenon in consecutive degrees).

## 5. Proposition C: for $0<\alpha<1$, (U$_\alpha$) is not determined by $(E_k(f))_k$

**Proposition C** [proved; uses HNP Result 11 = Lorentz 1963, Theorem 3]. Let $0<\alpha<1$, $0<c<2^{2\alpha-1}$ and
$f_0(x):=\frac12+c|x-\frac12|^{2\alpha}$ (values in $[\frac12,1)$).
- (a) $E_k(f_0)\asymp k^{-2\alpha}$ ($k\ge1$).
- (b) If a factory for $f_0$ satisfies $\P_p(N>n)\le Mn^{-\alpha}$ for all $n\ge1$, $p\in[0,1]$, then $\P_{1/2}(N>2^J)\ge c_8\,2^{-J\alpha}$ for all
  $J\ge0$, with $c_8=c_8(\alpha,c,M)>0$; hence $\mathbf E_{1/2}N^\alpha=\infty$.
- (c) $f_0\notin$(U$_\alpha$).

*Proof.* (c) follows from (b): $\sup_p\mathbf E_pN^\alpha\le M$ implies $\P_p(N>n)\le Mn^{-\alpha}$ (Markov).
(a) Upper bound: Jackson's theorem for $g=|x-\frac12|^{2\alpha}$, which is $2\alpha$-Hölder if $2\alpha\le1$ and has a $(2\alpha-1)$-Hölder
derivative if $1<2\alpha<2$ (DeVore–Lorentz Ch. 7). Lower bound: the Stechkin argument of Theorem B(b) with $r=2>2\alpha$, the single
point $\frac12$ and steps $h=2^{-j}$, $j\ge2$: $f_0(\frac12+h)+f_0(\frac12-h)-2f_0(\frac12)=2ch^{2\alpha}$.
(b) Let $g_n,h_n$ be the polynomials of [BF, Prop. 2.4(a)] for this factory: (i), (iii), (iv) hold and $T_n:=h_n-g_n=\P_\cdot(N>n)$.
For $i\ge0$ put $P_i:=h_{2^i}-h_{2^{i+1}}$. By (iv), $P_i\in\mathcal B^+_{2^{i+1}}$; by (iii), $0\le P_i\le h_{2^i}-f_0\le T_{2^i}\le M2^{-i\alpha}$.
Apply Result 11 with $r=2$, degree $m=2^{i+1}$ and $\Omega(h)=M2^{-i\alpha}(1+h)$ (increasing, positive, $\Omega(2h)\le2\Omega(h)$):
$|P_i''|\le K_2(2)\Delta_m^{-2}\cdot2M2^{-i\alpha}$; on $[\frac14,\frac34]$, $\Delta_m^{-2}\le\frac{16}3m$, so
$\sup_{[1/4,3/4]}|P_i''|\le\frac{64}3K_2(2)M2^{i(1-\alpha)}$. Since $h_1\in\Pi_1$ and $h_{2^J}=h_1-\sum_{i<J}P_i$, and $1-\alpha>0$,
$$\sup_{[1/4,3/4]}|h_{2^J}''|\le K_9\,2^{J(1-\alpha)},\qquad K_9:=\frac{64K_2(2)M}{3(2^{1-\alpha}-1)}.$$
Let $n=2^J$, $\eta:=\min\{\frac14,(c/K_9)^{1/(2-2\alpha)}\}$, $s:=\eta n^{-1/2}$, $e:=h_n-f_0\ge0$. With
$\delta^2_sF:=F(\frac12+s)+F(\frac12-s)-2F(\frac12)$:
$2e(\frac12)=e(\frac12+s)+e(\frac12-s)-\delta^2_sh_n+\delta^2_sf_0\ge0-s^2K_9n^{1-\alpha}+2cs^{2\alpha}=(2c\eta^{2\alpha}-K_9\eta^2)n^{-\alpha}\ge c\eta^{2\alpha}n^{-\alpha}.$
(The point is the sign pattern of $\delta^2_s$: its off-centre coefficients are $+1$, so $e\ge0$ can be dropped there.) Hence
$T_n(\frac12)\ge e(\frac12)\ge c_8n^{-\alpha}$, $c_8:=\frac c2\eta^{2\alpha}$. Since $T_m$ is nonincreasing in $m$,
$\mathbf E_{1/2}N^\alpha\ge\sum_{J\ge1}((2^J)^\alpha-(2^{J-1})^\alpha)T_{2^J}(\frac12)\ge\sum_J(1-2^{-\alpha})c_8=\infty$. ∎

**Corollary C1** [proved]. Let $0<\alpha<1$. There are continuous $f_1\in$(U$_\alpha$) and $f_0\notin$(U$_\alpha$), $[0,1]\to(0,1)$, with
$E_k(f_0)\le E_k(f_1)$ for every $k\ge0$, and $E_k(f_0)\asymp E_k(f_1)\asymp k^{-2\alpha}$. Hence (U$_\alpha$) is not characterized by any
condition "$(E_k(f))_k\in\mathcal S$" with $\mathcal S$ closed under termwise decrease (e.g. any Besov/Lorentz-type sequence condition), nor by any
$\asymp$-invariant condition.
*Proof.* $f_1$ := Theorem B with $\varepsilon=\varepsilon_0$: $E_k(f_1)\ge c_1k^{-2\alpha}$ ($k\ge1$), $E_0(f_1)=\frac12\varepsilon_02^{-2\alpha j_0}$. Proposition C
holds for every $c\in(0,2^{2\alpha-1})$, and $E_k(f_0)=c\,E_k(|x-\frac12|^{2\alpha})\le cC_0k^{-2\alpha}$, $E_0(f_0)=c2^{-2\alpha-1}$. Take
$c\le\min\{c_1/C_0,\ \varepsilon_02^{2\alpha(1-j_0)}\}$. ∎

**Remarks.** 1. For $\alpha\ge1$ the argument breaks: $\sum_i2^{i(1-\alpha)}$ no longer grows, and higher differences $\delta^r_s$
($r\ge4$) have off-centre coefficients of both signs, so $e\ge0$ cannot be discarded. Whether $|x-\frac12|^{2\alpha}$
($2\alpha\notin2\mathbb N$) fails (U$_\alpha$) for $\alpha\ge1$ is **[open]** (NOTE FM6). Localizing a Bernstein-positive polynomial at scale
$K\Delta_n$ costs a Gaussian factor $e^{-cK^2}$; making that $\le n^{-\alpha}$ needs $K\asymp\sqrt{\log n}$, which loses $e^{C\sqrt{\log n}}$ and
destroys the borderline divergence $\sum_J1$. **[failed]** as a route.
2. Proposition C shows more than (c): for $f_0$, the uniform tail rate $n^{-\alpha}$ is achievable (Taylor's Theorem 1.1, or Theorem A's
Remark 1 in HNP's model), but every factory achieving it has an infinite $\alpha$-moment at the cusp.
3. Whether $f_0\in$(P$_\alpha$) (finite moments at every $p$, non-uniformly) is **[open]**: the proof uses the *global* hypothesis of
Result 11.

## 6. The pointwise version (P$_\alpha$)

- [proved] (B$_\alpha$) ⇒ (U$_\alpha$) ⇒ (P$_\alpha$) (Theorem A); Theorem B's $f$ is in (P$_\alpha$) with $E_k\asymp k^{-2\alpha}$.
- [proved, by citation] Endpoint gain: HNP Theorem 8 ($\beta\notin\mathbb N$) and [BF, Theorem 1.1] ($\beta\in\mathbb N$, $C^{\beta*}$) give one factory with
  $\P_p(N>n)\le C\Delta_n(p)^\beta$ for all $p$. Since $\Delta_n(0)=\Delta_n(1)=1/n$ and $\Delta_n(p)\le n^{-1/2}$, this gives
  $\mathbf E_pN^\alpha<\infty$ at $p\in\{0,1\}$ when $\beta>\alpha$, and at every $p$ (uniformly) when $\beta>2\alpha$. So uniform and endpoint
  requirements differ by a factor $2$ in smoothness.
- [open] No pointwise necessary condition beyond continuity is established. Pointwise data at one $p$ control only
  $|\delta^2_sf(p)|\le C(s/\Delta_n(p))^2+2T_n(p)$ (coefficients in $[0,1]$ give $|h_n''|\lesssim\Delta_n^{-2}$), which is too weak to force divergence.

## 7. Conjecture D and the smallest missing lemmas

**Pointwise local numbers.** $e_n(f;p):=\min_{P\in\Pi_q}\sup_y|f(y)-P(y)|(1+|y-p|/\Delta_n(p))^{-M}$, so that $\varepsilon_n(f)=\sup_pe_n(f;p)$.
For $q+1>2\alpha$ and $M\ge q+1$ consider the *sup-outside* (uniformly local, Triebel–Lizorkin-type) condition
$$\text{(L}_\alpha)\qquad\sup_{p\in[0,1]}\ \sum_{\ell\ge0}2^{\ell\alpha}e_{2^\ell}(f;p)<\infty .$$
- [proved] (B$_\alpha$) ⇒ (L$_\alpha$) (Lemma A1 and the summation in Theorem A, since $e_n\le\varepsilon_n$).
- [proved] Theorem B's $f$ satisfies (L$_\alpha$) ($M=L=\beta$). $e_n$ is subadditive. For one bump, with $\delta=|p-\xi|$: if $\Delta_n(p)\le w$, (4.1)
  gives $e_n(b;p)\le K_\psi a(\Delta_n(p)/w)^\beta(1+\delta/w)^{-\beta}$; if $\Delta_n(p)>w$, $P=0$ gives $e_n(b;p)\le a\min\{1,(2\Delta_n(p)/\delta)^M\}$
  when $\delta\ge2w$, and $\le a$ always. With $\Delta_{2^\ell}\le2^{-\ell/2}$ and $\beta,M>2\alpha$:
  $\sum_\ell2^{\ell\alpha}e_{2^\ell}(b;p)\le C\varepsilon(\min\{1,(w/\delta)^{2\alpha}\}+(1+\delta/w)^{-\beta})$. The separation argument of Theorem B(a) sums this
  over $j$.
- [proved] $f_0=\frac12+c|x-\frac12|^{2\alpha}$ ($2\alpha\notin2\mathbb N$, any $\alpha>0$) fails (L$_\alpha$): restricting to $|y-\frac12|\le\Delta_n(\frac12)$ and
  rescaling, $e_n(f_0;\frac12)\ge2^{-M}c\,\kappa\,\Delta_n(\frac12)^{2\alpha}$ with $\kappa:=E_q(|t|^{2\alpha};[-1,1])>0$, so each dyadic $n$ contributes $\gtrsim1$.

**Conjecture D** [conjectural]. For every $\alpha>0$: (U$_\alpha$) ⟺ (L$_\alpha$). It is consistent with Theorems A and B and with
Proposition C. For $\alpha\ge1$ it predicts FM6.

*Caution (where our method is lossy).* At distance $\delta\gg w$ from one bump, Lemma B1 pays $\varepsilon(w/\delta)^\alpha$, while (L$_\alpha$) charges
only $\varepsilon(w/\delta)^{2\alpha}$. The loss comes from the height decay $\rho_n=(N_b/2n)^{\alpha/2}$ needed for consistency. A decay
$(N_b/2n)^\kappa$ with small $\kappa$ needs wider kernels ($c_0\gtrsim1/\kappa$) and pays $\varepsilon\,c_0^{2\alpha}(w/\delta)^{2\alpha}(\delta/w)^{2\kappa}$.
Flat-topped profiles of width $R/\sqrt n$ lose only $\approx e^{-cR^2}$ of their peak under one averaging step [heuristic, not checked].
This suggests that the loss can be reduced to a power of $\log\log(1/w)$, but no more. So for bump configurations with
$\sum_j(w_j/\delta_j)^{2\alpha}<\infty=\sum_j(w_j/\delta_j)^{2\alpha-}$, Conjecture D is untested; a log-type correction to (L$_\alpha$) is possible.

**Smallest missing lemmas.**
- (D1, sufficiency: localized consistent barrier.) Let $u_n\ge0$ ($n\in\mathcal L$) satisfy $u_n(y)\le u_n(x)(1+|y-x|/\Delta_n(x))^M$.
  Construct $\Phi_n\ge u_n$ with $\sum_jH_{2n,n}(k,j)\Phi_n(j/n)-\Phi_{2n}(k/2n)\ge u_n(k/2n)$ and
  $\sup_p\sum_nn^\alpha B_n\Phi_n(p)\le C\sup_p\sum_nn^\alpha u_n(p)$. With $u_n:=C\,e_n(f;\cdot)$ (log-Lipschitz at scale $\Delta_n$ up to
  a factor $(1+|y-x|/\Delta_n(x))^{2M}$, by (Δ)(ii)), the proof of Proposition A0 with $c_n$ replaced by $B_n\Phi_n$ gives (L$_\alpha$) ⇒ (U$_\alpha$).
  (A0's estimates (A′), (B′) are pointwise in $x$.) The naive choice $\Phi_n=\sum_{m\ge n}u_m$ fails: one averaging step at scale $\Delta_n$ flattens
  peaks of width $\Delta_m\ll\Delta_n$. Lemma B1 is (D1) for one bump, with the lossy cost above.
- (D2, necessity: localized inverse inequality.) For a consistent sandwich with $\sup_p\sum_nn^{\alpha-1}T_n(p)<\infty$ (so also
  $T_n\le Mn^{-\alpha}$ uniformly), bound $e_n(f;p)$ by a rapidly decaying average of $T_m$, $m\ge n$, over a $\Delta_n(p)$-neighbourhood of
  $p$, without $e^{C\sqrt{\log n}}$ losses. Proposition C is the second-order case at a cusp with $\alpha<1$.

## 8. Numerics [numerical] (`code_A/check_B1.py`, output `code_A/check_B1_out.txt`)

Exact hypergeometric laws $H_{2n,n}(k,\cdot)$ (log-gamma), $n\in\{4,16,64,256,1024\}$, all $k$, centres $\xi\in\{0.5,0.3,0.05\}$.
- (U) Unresolved consistency $\mathbf E\mathcal K((J/n-\xi)\sqrt n/c_0)\ge2^{-\alpha/2}\mathcal K((x-\xi)\sqrt{2n}/c_0)$ with
  $c_0=\max\{L/2,L/(4(1-2^{-\alpha/2}))\}$: minimal relative margin $0.079,0.145,0.231,0.363,0.608$ for $\alpha=0.25,0.5,0.9,1.5,3$.
  It already holds for $c_0\approx1.17,0.75,0.47,0.47,0.32$, so the proven choice is conservative by a factor of about 5.
- (R) Step 2(a) "barrier with margin" ($\beta=2,3,4$; $\theta=\theta_0(\beta)$ of [BF, Lemma 6.1] and also $\theta=1$, outside that lemma's
  hypothesis): holds whenever $n^{-1/2}\le c\,w$ with $c=4,4,2$ (for $\theta_0$) and $c=1$ (for $\theta=1$). So the bump may be as narrow as a
  fraction of the Bernstein scale, versus the tiny proven $c_*$.
No end-to-end simulation of the full sandwich was run; the proof does not rely on numerics.

## 9. Claims ledger (constructor A)

| id | claim | tag | where |
|---|---|---|---|
| A0 | Constant-barrier sandwich: $\sum_\ell2^{\ell\alpha}\varepsilon_{2^\ell}<\infty$ ⇒ factory with explicit uniform tail and $\sup_p\mathbf E_pN^\alpha<\infty$ | [proved] | §2 |
| A1 | $\varepsilon^{(q,2q+2)}_n\le E_{2^J}+2C''\sum_{i\le J}E_{2^{i-1}}(2^i/\sqrt n)^{q+1}$ | [proved] | §2 |
| 0.1 | Weighted Bernstein $\lvert Q^{(s)}\rvert\le C'_s\|Q\|\Delta_{d^2}^{-s}$ | [proved] | §0 |
| A | (B$_\alpha$) ⇒ (U$_\alpha$) (HNP model); power tails $E_k=O(k^{-2s})$ ⇒ $\sup_p\P_p(N>m)=O(m^{-s})$ with fair tosses counted | [proved] | §2 |
| B1 | One-bump localized sandwich, per-bump moment $\le K_5\varepsilon\min\{1,(w/\delta)^\alpha\}$ | [proved] | §4 |
| B | $\exists f\in$(U$_\alpha$) with $E_k(f)\asymp k^{-2\alpha}$; "only if" of (S$_\alpha$) false, all $\alpha>0$ | [proved] | §4 |
| C | $0<\alpha<1$: cusp $f_0$ has $E_k\asymp k^{-2\alpha}$; any factory with uniform tail $O(n^{-\alpha})$ has $\mathbf E_{1/2}N^\alpha=\infty$; $f_0\notin$(U$_\alpha$) | [proved] (uses HNP Result 11) | §5 |
| C1 | (U$_\alpha$) not determined by $(E_k)$ under monotone or $\asymp$-invariant rules ($0<\alpha<1$) | [proved] | §5 |
| C′ | Same as C for $\alpha\ge1$, $2\alpha\notin2\mathbb N$ | [open] | §5 Rem. 1 |
| C″ | $\sqrt{\log n}$-localization route to C′ | [failed] | §5 Rem. 1 |
| P | Endpoint vs interior smoothness for (P$_\alpha$) ($\beta>\alpha$ vs $\beta>2\alpha$ for Hölder classes) | [proved, by citation] | §6 |
| L | (B$_\alpha$) ⇒ (L$_\alpha$); Theorem B's $f$ ∈ (L$_\alpha$); cusp ∉ (L$_\alpha$) | [proved] | §7 |
| D | (U$_\alpha$) ⟺ (L$_\alpha$) | [conjectural] | §7 |
| D1, D2 | Localized barrier (sufficiency); localized inverse inequality (necessity) | [missing lemmas] | §7 |
| S | Summable Taylor necessity: $\sum m^{\alpha-1}\sup_p\P_p(N>m)<\infty$ ⇒ (B$_\alpha$) | [open] | §4 Rem. 2 |
| N | Barrier inequalities with practical constants | [numerical] | §8 |
