# Blind reconstruction C2 — target `energy-chain` (level 1)

- **Role:** blind reconstructor, **level 1**. Phase 1 used only: the hypotheses H, the two verified black boxes (C2) and (C4b),
  the assumed existence/uniqueness theorem, and the bare statements of the six claims (no lemma statements, no proofs).
- **Phase 1 inputs read:** `targets/ROLES.md`, block W001-Q7 of `catalog/papers/W001.md`, the task statement. Until Phase 1 was
  saved, no other file of `targets/energy-chain/` and nothing in `paper/energy-chain/` was opened.
- **Scratch numerics** (evidence only, never used in a proof), in `/tmp/ec_blind2/` outside the repository:
  - the (C4d) identity on a truncated chain matched to finite-difference accuracy (error about $4\cdot10^{-6}$);
  - both (C5) inequalities held on about $3.5\cdot10^4$ crossing events of strongly forced truncated chains, with worst ratio to
    the bound 5.7 for (a) and 12 for (b);
  - the key pointwise inequality of (C4c) was $\le0$ on $2\cdot10^5$ random admissible pairs $(\sigma,w)$;
  - the two (C6) configurations showed the predicted sign change.

---

## Phase 1 — independent reconstruction

### 0. Conventions and preliminaries

**Notation.** $\mathbb N=\{0,1,2,\dots\}$. $u_{-1}:=\sqrt f$, so the $j=0$ equation reads $u_0'=u_{-1}^2-u_0u_1$ like the others.
"AC" means absolutely continuous on every compact subinterval of $[0,\infty)$. All $u_j\ge0$.

**Solution class.** $\mathcal S$ denotes the solutions of H that are bounded on compact time intervals
($\sup_{j\ge0,\,0\le t\le T}u_j(t)<\infty$ for every $T$). This is the class of the assumed existence/uniqueness theorem, and the
black box (C2) is applied only to members of $\mathcal S$. "Bounded solution" in (C4c), (C4d) is read as "bounded on $[0,\infty)$",
but every argument below uses boundedness only on each compact $[0,T]$. Lemma 0 (§0.6) shows that for data and forcing in $[0,1]$
every solution of H lies in $\mathcal S$, so "the solution" is unambiguous.

**0.1 Common null set.** For a solution $u$ and $j\ge0$ let $N_j(u)$ be the null set of times where $u_j$ is not differentiable or
the $j$-th equation fails. For the countably many solutions occurring in an argument, the union $N$ of all these sets is null, and
at every $t\notin N$ all equations hold simultaneously. All pointwise relations between derivatives below are asserted for
$t\notin N$.

**0.2 Standard calculus facts.**
(a) AC functions on $[a,b]$ are bounded; sums and products of AC functions are AC, $(gh)'=g'h+gh'$ a.e., and
$g(b)-g(a)=\int_a^bg'$.
(b) A continuous function that is AC on $[a,c]$ and on $[c,b]$ is AC on $[a,b]$.
(c) If $g$ is AC and $\alpha>0$, then $\tau\mapsto g(\tau/\alpha)$ is AC with derivative $\alpha^{-1}g'(\tau/\alpha)$ for a.e. $\tau$
(the set $\{\tau:\tau/\alpha\in Z\}=\alpha Z$ is null when $Z$ is).
(d) If $g$ is AC and $g'\le h$ a.e. on $[a,b]$ with $h\in L^1$, then $g(b)-g(a)\le\int_a^bh$ (similarly with $\ge$).
(e) If $g$ is AC and $g'=R$ a.e. with $R$ continuous, then $g(t)=g(0)+\int_0^tR$ shows $g\in C^1$ with $g'=R$ everywhere
(one-sided at $0$).

**0.3 Derivative bound.** At $t\notin N$, $u_j'(t)$ is a difference of two nonnegative numbers, so
$|u_j'(t)|\le\max\{u_{j-1}(t)^2,\,u_j(t)u_{j+1}(t)\}$. Hence if $u_i\le M$ on $[0,T]$ for all $i$ and $0\le f\le F$, then
$|u_j'|\le\max(M^2,F)$ a.e. on $[0,T]$, for every $j$.

**0.4 Termwise differentiation lemma.** Let $g_j$ ($j\ge0$) be AC on $[0,T]$ and $\rho_j\ge0$ with $\sum_j\rho_j|g_j(0)|<\infty$ and
$\sum_j\rho_j\int_0^T|g_j'|<\infty$. Then $G:=\sum_j\rho_jg_j$ converges absolutely on $[0,T]$, $\sum_j\rho_j|g_j'(r)|<\infty$ for
a.e. $r$, $H:=\sum_j\rho_jg_j'\in L^1(0,T)$, and $G(t)-G(s)=\int_s^tH$ for $0\le s\le t\le T$. So $G$ is AC with $G'=H$ a.e., and if
$H\le0$ a.e. then $G$ is non-increasing on $[0,T]$.

*Proof.* $|g_j(t)|\le|g_j(0)|+\int_0^T|g_j'|$ gives absolute convergence of $G$. By Tonelli,
$\int_0^T\sum_j\rho_j|g_j'|=\sum_j\rho_j\int_0^T|g_j'|<\infty$, so $\sum_j\rho_j|g_j'|$ is finite a.e. and integrable. The partial sums
of $H$ are dominated by this function, so dominated convergence gives
$\int_s^tH=\sum_j\rho_j\int_s^tg_j'=\sum_j\rho_j(g_j(t)-g_j(s))=G(t)-G(s)$. $\square$

**0.5 Last crossing times.** Let $g$ be continuous on $[0,s]$ with $g(0)<a<g(s)$. Then $s_a:=\max\{r\in[0,s]:g(r)=a\}$ exists,
$0<s_a<s$, $g(s_a)=a$, and $g>a$ on $(s_a,s]$.

*Proof.* $L:=\{r\in[0,s]:g(r)=a\}$ is closed (continuity of $g$) and nonempty (intermediate value theorem), so $s_a=\max L$ exists,
and $s_a\notin\{0,s\}$. If $g(r)\le a$ for some $r\in(s_a,s]$, then $r\ne s$ and $g(r)\ne a$ (maximality), so $g(r)<a<g(s)$ and the
intermediate value theorem gives a point of $L$ in $(r,s)$, contradicting maximality. $\square$

**0.6 Lemma 0 (data and forcing in $[0,1]$: every solution of H is in $\mathcal S$).** Let $0\le f\le1$, data in $[0,1]$, and let
$u$ be any solution of H. Then $u_n(t)\le\sqrt{n+1}\,(1+t)$ for all $n\ge0$, $t\ge0$, and $u$ coincides with the solution
$v\in\mathcal S$ that has the same data and forcing.

*Proof.* (i) $u_0'=f-u_0u_1\le1$ a.e., so $u_0(t)\le1+t$ by 0.2(d). $E_n:=\sum_{j=0}^nu_j^2$ is AC, and a.e.
$$\tfrac12E_n'=\sum_{j=0}^nu_ju_j'=fu_0+\sum_{j=1}^nu_{j-1}^2u_j-\sum_{j=0}^nu_j^2u_{j+1}=fu_0-u_n^2u_{n+1}\le u_0\le1+t,$$
because the two sums telescope. Hence $u_n(t)^2\le E_n(t)\le(n+1)+2t+t^2\le(n+1)(1+t)^2$.

(ii) Fix $T$. Let $M\ge1$ bound $v$ on $[0,T]$ and put $a_j:=\sqrt{j+1}\,(1+T)+M$ (nondecreasing in $j$, $\ge1$). With $w:=u-v$ and
$\sigma:=(u+v)/2$ we have $|w_j|\le a_j$ and $0\le\sigma_j\le a_j$ on $[0,T]$, and by 0.3
$|u_j'|,|v_j'|\le\max(1,a_{j-1}^2,a_ja_{j+1})\le a_{j+1}^2$ (with $a_{-1}:=1$; the entry $1$ covers $u_{-1}^2=f\le1$), so
$|w_j'|\le2a_{j+1}^2$ a.e. Apply 0.4 to $g_j=w_j^2$, $\rho_j=2^{-j}$
($g_j(0)=0$ and $\sum_j2^{-j}\cdot4Ta_ja_{j+1}^2<\infty$): $F:=\sum_j2^{-j}w_j^2$ is AC with $F'=2\sum_j2^{-j}w_jw_j'$ a.e. By (E) of
§0.7 with $\rho_j=2^{-j}$, for which $2\rho_{j+1}-\rho_j=0$ (all series converge absolutely, their terms being at most
$2^{-j}a_{j+1}^3$), $F'=-2\sum_j2^{-j}\sigma_{j+1}w_j^2\le0$ a.e. Since $F(0)=0\le F$, $F\equiv0$ on $[0,T]$, i.e. $u=v$ on $[0,T]$.
$T$ is arbitrary. $\square$

*Remark.* Step (ii) is the computation behind (C4b), redone because $u$ is not known a priori to be bounded. (C4b) itself is not
used anywhere in this file.

**0.7 Difference identities.** Let $u,v$ be solutions with the same forcing, $w:=u-v$, $\sigma:=(u+v)/2\ge0$, $w_{-1}:=0$. For
$t\notin N$ and all $j\ge0$:
$$\text{(D)}\qquad w_j'=2\sigma_{j-1}w_{j-1}-\sigma_{j+1}w_j-\sigma_jw_{j+1}.$$
Indeed, $u_{j-1}^2-v_{j-1}^2=(u_{j-1}+v_{j-1})w_{j-1}=2\sigma_{j-1}w_{j-1}$ for $j\ge1$, the forcing cancels for $j=0$, and
$u_ju_{j+1}-v_jv_{j+1}=\tfrac12\big[(u_j-v_j)(u_{j+1}+v_{j+1})+(u_j+v_j)(u_{j+1}-v_{j+1})\big]=\sigma_{j+1}w_j+\sigma_jw_{j+1}$
(expand both products: the mixed terms cancel).

(E) Let $\rho_j\ge0$ and suppose that, at a given $t\notin N$, the series $\sum_j\rho_{j+1}\sigma_j|w_jw_{j+1}|$,
$\sum_j\rho_j\sigma_j|w_jw_{j+1}|$ and $\sum_j\rho_j\sigma_{j+1}w_j^2$ converge. Then
$$\sum_{j\ge0}\rho_jw_jw_j'=\sum_{j\ge0}(2\rho_{j+1}-\rho_j)\,\sigma_jw_jw_{j+1}-\sum_{j\ge0}\rho_j\sigma_{j+1}w_j^2 .$$
*Proof.* Multiply (D) by $\rho_jw_j$, split into three absolutely convergent series and shift the index in the first one:
$\sum_{j\ge1}2\rho_j\sigma_{j-1}w_{j-1}w_j=\sum_{j\ge0}2\rho_{j+1}\sigma_jw_jw_{j+1}$ (its $j=0$ term vanishes since $w_{-1}=0$).
$\square$

---

### 1. (C2′) Localized form — **[proved]** (uses black box (C2))

**Claim.** Let $p\ge1$, $Q\ge1$, $T>0$, data in $[0,1]$, $0\le f\le1$, and $u_{p-1}(s)\le Q$ for $s\in[0,T]$. Then
$u_{p+k}(t)\le Q(1+1.2\sqrt{k+5})$ for $0\le t\le T$ and $k\ge0$.

**Proof.** By Lemma 0, $u\in\mathcal S$; let $M_T:=\sup_{j\ge0,\,t\le T}u_j(t)<\infty$.

*Rescaled sub-chain.* For $k\ge-1$ and $\tau\in[0,QT]$ put $w_k(\tau):=Q^{-1}u_{p+k}(\tau/Q)$. Then $0\le w_{-1}\le1$ on $[0,QT]$ by
hypothesis, $g:=w_{-1}^2$ is continuous with values in $[0,1]$, and $w_k(0)=u_{p+k}(0)/Q\in[0,1/Q]\subset[0,1]$. For $k\ge0$, $w_k$
is AC on $[0,QT]$ and, for a.e. $\tau$ (those with $\tau/Q\notin N$; 0.2(c)),
$$w_k'(\tau)=Q^{-2}u_{p+k}'(\tau/Q)=Q^{-2}\big[u_{p+k-1}^2-u_{p+k}u_{p+k+1}\big](\tau/Q)=w_{k-1}(\tau)^2-w_k(\tau)w_{k+1}(\tau).$$
Here $p+k\ge1$, so this is the $j\ge1$ equation, in which $u_{p+k-1}$ is a genuine component of the chain ($p-1\ge0$). Thus
$(w_k)_{k\ge0}$ solves the chain on $[0,QT]$ with forcing $g$ (and $w_{-1}=\sqrt g$).

*Extension to $[0,\infty)$.* Let $z\in\mathcal S$ be the global solution with data $w(QT)$ (nonnegative, bounded by $M_T/Q$) and
forcing $0$. Set $\tilde w_k:=w_k$ on $[0,QT]$, $\tilde w_k(\tau):=z_k(\tau-QT)$ for $\tau>QT$, and $\tilde g:=g$ on $[0,QT]$,
$\tilde g:=0$ on $(QT,\infty)$. Then $\tilde g$ is measurable with values in $[0,1]$; each $\tilde w_k$ is continuous (both pieces
equal $w_k(QT)$ at $QT$), AC on $[0,QT]$ and on every $[QT,QT+L]$, hence AC by 0.2(b); the chain equations with forcing $\tilde g$
hold a.e.; and $\tilde w\ge0$ is bounded on compact intervals. So $\tilde w\in\mathcal S$ is the solution with data in $[0,1]$ and
forcing with values in $[0,1]$.

*Black box.* By (C2), $\tilde w_k(\tau)\le1+1.2\sqrt{k+5}$ for all $\tau\ge0$, $k\ge0$. For $t\in[0,T]$ we have $Qt\in[0,QT]$, so
$u_{p+k}(t)=Qw_k(Qt)=Q\tilde w_k(Qt)\le Q(1+1.2\sqrt{k+5})$. $\square$

**Consequence** ($k\in\mathbb N$). If $u_j(t)>1+1.2\sqrt{k+5}$, then $j\ge k+1$ and $\max_{s\le t}u_i(s)>1$ for every
$i\in\{j-k-1,\dots,j-1\}$.

*Proof.* By (C2), $1+1.2\sqrt{j+5}\ge u_j(t)>1+1.2\sqrt{k+5}$, so $j>k$, i.e. $j\ge k+1$. Also $t>0$, because $u_j(0)\le1$. Let
$j-k-1\le i\le j-1$ (so $i\ge0$) and suppose $\max_{[0,t]}u_i\le1$ (the maximum exists by continuity). (C2′) with $p:=i+1\ge1$,
$Q:=1$, $T:=t$ and $k':=j-i-1\in\{0,\dots,k\}$ gives $u_j(t)=u_{p+k'}(t)\le1+1.2\sqrt{k'+5}\le1+1.2\sqrt{k+5}$, a contradiction.
$\square$

*Remark.* For non-integer $k$ the first assertion must read $j>k$ (for example $k=\tfrac12$, $j=1$ is not excluded by (C2) alone);
the claim is understood with $k\in\mathbb N$.

---

### 2. (C4c) Conditional unweighted contraction — **[proved]** (no black box)

**Claim.** Let $u,v$ be bounded nonnegative solutions with the same forcing $f$ (bounded, measurable, $\ge0$),
$u(0)-v(0)\in\ell^2$, $\sigma:=(u+v)/2$, and suppose that at all times $\sigma_1\ge\sigma_0/2$ and
$\sigma_{k+1}\ge(\sigma_k+\sigma_{k-1})/2$ for every $k\ge1$. Then $t\mapsto\|u(t)-v(t)\|_{\ell^2}$ is non-increasing.

**Proof.** Let $w:=u-v$. Fix $T>0$ and $M$ with $u_j,v_j\le M$ on $[0,T]$ for all $j$. Then $|w_j|\le M$ and, by 0.3,
$|w_j'|\le L:=2\max(M^2,\|f\|_\infty)$ a.e. on $[0,T]$.

*Step 1 (geometric weights).* Fix $\lambda\in[\tfrac12,1)$ and let $F_\lambda(t):=\sum_j\lambda^jw_j(t)^2$. Lemma 0.4 applies to
$g_j=w_j^2$, $\rho_j=\lambda^j$ (because $\sum_j\lambda^jM^2<\infty$ and $\sum_j\lambda^j\,2MLT<\infty$): $F_\lambda$ is AC on
$[0,T]$ and $F_\lambda'=2\sum_j\lambda^jw_jw_j'$ a.e. At $t\notin N$, (E) with $\rho_j=\lambda^j$ (all terms are $O(\lambda^j)$, so
the series converge absolutely) gives
$$\tfrac12F_\lambda'=(2\lambda-1)\sum_j\lambda^j\sigma_jw_jw_{j+1}-\sum_j\lambda^j\sigma_{j+1}w_j^2 .$$
Since $(2\lambda-1)\lambda^j\sigma_j\ge0$ and $w_jw_{j+1}\le\tfrac12(w_j^2+w_{j+1}^2)$,
$$(2\lambda-1)\sum_j\lambda^j\sigma_jw_jw_{j+1}\le\sum_{j\ge0}\lambda^jw_j^2\,\frac{(2\lambda-1)\sigma_j}{2}
+\sum_{j\ge1}\lambda^jw_j^2\,\frac{(2\lambda-1)\sigma_{j-1}}{2\lambda}$$
(in the second sum the index was shifted, using $\lambda^{j-1}=\lambda^j/\lambda$). Hence
$$\tfrac12F_\lambda'\le\sum_{j\ge0}\lambda^jw_j^2\,\beta_j,\qquad
\beta_0=\frac{2\lambda-1}{2}\sigma_0-\sigma_1,\qquad
\beta_j=\frac{2\lambda-1}{2}\sigma_j+\Big(1-\frac1{2\lambda}\Big)\sigma_{j-1}-\sigma_{j+1}\quad(j\ge1).$$
For $\lambda\in[\tfrac12,1)$ we have $0\le\frac{2\lambda-1}{2}\le\frac12$ and $0\le1-\frac1{2\lambda}\le\frac12$. With $\sigma\ge0$ and
the hypothesis, $\beta_0\le\frac12\sigma_0-\sigma_1\le0$ and $\beta_j\le\frac12(\sigma_j+\sigma_{j-1})-\sigma_{j+1}\le0$ for $j\ge1$.
So $F_\lambda'\le0$ a.e. on $[0,T]$, and $F_\lambda$ is non-increasing on $[0,T]$ by 0.4; as $T$ is arbitrary, on $[0,\infty)$.

*Step 2 ($\lambda\uparrow1$).* For $0\le s\le t$: $F_\lambda(t)\le F_\lambda(s)\le\|w(s)\|_{\ell^2}^2$ (as $\lambda^j\le1$). By
monotone convergence for series of nonnegative terms, $F_\lambda(t)\uparrow\|w(t)\|_{\ell^2}^2\in[0,\infty]$ as $\lambda\uparrow1$.
Hence $\|w(t)\|^2\le\|w(s)\|^2$; with $s=0$, $\|w(t)\|\le\|w(0)\|<\infty$ for all $t$. $\square$

*Remarks.* (i) The hypothesis on $\sigma$ is used only for a.e. $t$. (ii) For $\lambda=\tfrac12$ one gets $\beta_j=-\sigma_{j+1}$ with
no hypothesis, which is the (C4b) identity; (C4b) is not used. (iii) Working directly with unweighted partial sums
$\tfrac12\sum_{j\le n}w_j^2$ produces the boundary term $-\sigma_nw_nw_{n+1}$; after the same Cauchy–Schwarz step it leaves
$\tfrac12\sigma_nw_{n+1}^2$, whose time integral tends to $0$ only if $\int\|w\|^2dt<\infty$ is known a priori. The weights
$\lambda^j$, $\lambda\uparrow1$, avoid this circularity.

---

### 3. (C4d) Derivative energy for constant forcing — **[proved]** (no black box)

**Claim.** For $f\equiv c^2$ and a bounded nonnegative solution $u$:
$\frac{d}{dt}\sum_k2^{-k}(u_k')^2=-2\sum_k2^{-k}u_{k+1}(u_k')^2\le0$; hence $|u_k'(t)|\le2^{(k+1)/2}\sup_j|u_j'(0)|$.

**Proof.** *Regularity.* Put $R_j:=u_{j-1}^2-u_ju_{j+1}$ ($R_0=c^2-u_0u_1$), a continuous function. By 0.2(e),
$u_j\in C^1([0,\infty))$ with $u_j'=R_j$ everywhere. Then each $R_j$ is $C^1$ (a polynomial in $C^1$ functions) and, with
$R_{-1}:=0$ (because $(c^2)'=0$),
$$z_k:=u_k'=R_k,\qquad z_k'=2u_{k-1}z_{k-1}-u_{k+1}z_k-u_kz_{k+1}\quad(k\ge0),\ \text{everywhere}.$$
*Bounds.* Fix $T$ and $M\ge c$ bounding $u$ on $[0,T]$. By 0.3, $|z_k|\le M^2$, and then $|z_k'|\le2M\cdot M^2+M^2\cdot M+M\cdot M^2
=4M^3$ on $[0,T]$.

*Termwise differentiation.* $Z:=\sum_k2^{-k}z_k^2$ converges uniformly on $[0,T]$ (terms $\le2^{-k}M^4$), and the series of
derivatives $\sum_k2^{-k}\,2z_kz_k'$ converges uniformly (terms $\le2^{-k}\,8M^5$). By the classical theorem on termwise
differentiation, $Z\in C^1([0,T])$ and $Z'=2\sum_k2^{-k}z_kz_k'$.

*Identity.* At each $t$ the three series $\sum_k2^{-k}z_k\cdot2u_{k-1}z_{k-1}$, $\sum_k2^{-k}u_{k+1}z_k^2$ and
$\sum_k2^{-k}u_kz_kz_{k+1}$ converge absolutely. Shifting the index in the first gives $\sum_{k\ge0}2^{-k}u_kz_kz_{k+1}$, which
cancels the third. Hence $\sum_k2^{-k}z_kz_k'=-\sum_k2^{-k}u_{k+1}z_k^2$ and
$$Z'(t)=-2\sum_k2^{-k}u_{k+1}(t)\,u_k'(t)^2\le0\qquad\text{for every }t\ge0 .$$
(This is (E) with $w\to z$, $\sigma\to u$, $\rho_j=2^{-j}$: $z$ solves the linearization of (D) along $u$.)

*Bound.* $S:=\sup_j|u_j'(0)|\le M^2<\infty$. For all $k$ and $t$:
$2^{-k}u_k'(t)^2\le Z(t)\le Z(0)\le S^2\sum_j2^{-j}=2S^2$, i.e. $|u_k'(t)|\le2^{(k+1)/2}S$. $\square$

*Remark.* The monotonicity (not the identity) also follows from (C4b) applied to $u$ and the time shift $u(\cdot+h)$ (same constant
forcing), dividing by $h^2$ and letting $h\to0$. Not needed.

---

### 4. (C5) Dam regress — **[proved]** (both parts; the records part even with $U^2/8$)

**(a) Claim.** Data in $[0,1]$, $m\ge0$, $V>2$, $W>0$. If $u_m(s)\ge V$ and $u_{m-1}(r)\le W$ for all $r\in[0,s]$, then
$\max_{r\le s}\max\{u_{m+1}(r),u_{m+2}(r)\}\ge B:=V^3/(16W^2)$.

*Proof.* $u_m(0)\le1<V/2<V\le u_m(s)$, so 0.5 (with $a=V/2$) gives $s_1\in(0,s)$ with $u_m(s_1)=V/2$ and $u_m>V/2$ on $(s_1,s]$.
Put $\tau:=s-s_1>0$ and $I:=\int_{s_1}^su_{m+1}\ge0$.

Step 1. For a.e. $r\in[s_1,s]$: $u_m'=u_{m-1}^2-u_mu_{m+1}\le W^2-\frac V2u_{m+1}$, using $0\le u_{m-1}\le W$, $u_m\ge V/2$ and
$u_{m+1}\ge0$ (for $m=0$: $u_{-1}^2=f\le W^2$). By 0.2(d), $\frac V2\le u_m(s)-u_m(s_1)\le W^2\tau-\frac V2I$. Hence
$$I\le\frac{2W^2}{V}\tau-1,\qquad\text{and, since }I\ge0,\qquad\tau\ge\frac{V}{2W^2}.$$
Step 2. Suppose $\max_{[0,s]}u_{m+2}<B$ (the maximum exists by continuity). For a.e. $r\in[s_1,s]$,
$u_{m+1}'=u_m^2-u_{m+1}u_{m+2}\ge\frac{V^2}{4}-Bu_{m+1}$. Integrating, and using Step 1 and $B\cdot\frac{2W^2}{V}=\frac{V^2}{8}$:
$$u_{m+1}(s)\ge u_{m+1}(s_1)+\frac{V^2}{4}\tau-BI\ge\frac{V^2}{4}\tau-\frac{V^2}{8}\tau+B=\frac{V^2}{8}\tau+B\ge\frac{V^3}{16W^2}+B=2B.$$
So either $\max_{[0,s]}u_{m+2}\ge B$ or $u_{m+1}(s)\ge2B$; in both cases the claim holds. $\square$
(Only the equations at sites $m$ and $m+1$, nonnegativity, and $u_m(0)\le1$ are used.)

**(b) Claim (records).** If $U:=u_m(s)>2$ and $u_j(r)\le U$ for all $j\ge0$ and $r\in[0,s]$, and $s_0$ is the last time before
$s$ with $u_m(s_0)=U/2$, then $(s-s_0)^{-1}\int_{s_0}^su_{m-1}(r)^2\,dr\ge U^2/16$.

*Proof.* $u_m(0)\le1<U/2<U=u_m(s)$, so by 0.5 $s_0=\max\{r\le s:u_m(r)=U/2\}$ exists, $0<s_0<s$, and $u_m\ge U/2$ on $[s_0,s]$.
Put $\tau:=s-s_0$, $I:=\int_{s_0}^su_{m+1}$, $J:=\int_{s_0}^su_{m-1}^2$.

Step 1. $u_m'\le u_{m-1}^2-\frac U2u_{m+1}$ a.e. on $[s_0,s]$, so $\frac U2=u_m(s)-u_m(s_0)\le J-\frac U2I$.

Step 2. $u_{m+1}'=u_m^2-u_{m+1}u_{m+2}\ge\frac{U^2}{4}-Uu_{m+1}$ a.e. on $[s_0,s]$ (as $u_m\ge U/2$ and $0\le u_{m+2}\le U$). Since
$u_{m+1}(s)\le U$ and $u_{m+1}(s_0)\ge0$: $U\ge u_{m+1}(s)-u_{m+1}(s_0)\ge\frac{U^2}{4}\tau-UI$, so $I\ge\frac U4\tau-1$.

Combining, $J\ge\frac U2+\frac U2I\ge\frac U2+\frac U2\big(\frac U4\tau-1\big)=\frac{U^2}{8}\tau$. Hence
$J/\tau\ge U^2/8\ge U^2/16$. $\square$

*Remark.* For $m=0$ ($u_{-1}^2=f\le1$) part (b) forces $U\le2\sqrt2$: a record value $U>2$ at site $0$ cannot exceed $2\sqrt2$.

---

### 5. (C6) No orthant comparison principle — **[proved]** (the claim is true)

*Reduction.* Let $s_j:=+1$ if $\varphi_j$ is strictly increasing and $s_j:=-1$ if it is strictly decreasing, and
$\delta_j:=\varepsilon_js_j$. For $a,b\ge0$, strict monotonicity gives $\operatorname{sgn}(\varphi_j(a)-\varphi_j(b))
=s_j\operatorname{sgn}(a-b)$, so $\varepsilon_j(\varphi_j(a)-\varphi_j(b))\ge0\iff\delta_j(a-b)\ge0$. The order is therefore the
orthant order "$\delta_j(u_j-\tilde u_j)\ge0$ for all $j$", and it suffices, for each $\delta\in\{\pm1\}^{\mathbb N}$, to exhibit
ordered data in $[0,1]^{\mathbb N}$ whose solutions are unordered at some $t>0$. Take $f\equiv0$: the solutions exist, are unique by
Lemma 0, and are $C^1$ by 0.2(e).

*Case A: $\delta_1=\delta_0=:\delta$.* Data: $u_0(0)=\tilde u_0(0)=1$; $(u_1(0),\tilde u_1(0))=(1,0)$ if $\delta=1$ and $(0,1)$ if
$\delta=-1$ (so $u_1(0)-\tilde u_1(0)=\delta$); all other components $0$. At $t=0$ the order holds: $\delta_0\cdot0=0$,
$\delta_1\cdot\delta=1$, $\delta_j\cdot0=0$ for $j\ge2$. The function $h:=\delta_0(u_0-\tilde u_0)$ is $C^1$ with $h(0)=0$ and
$h'(0)=-\delta\,[u_0(0)u_1(0)-\tilde u_0(0)\tilde u_1(0)]=-\delta^2=-1$. Hence $h(t)<0$ for $t\in(0,\varepsilon)$ for some
$\varepsilon>0$: the order fails at site $0$.

*Case B: $\delta_1=-\delta_0$.* Data: $(u_0(0),\tilde u_0(0))=(1,0)$ if $\delta_0=1$ and $(0,1)$ if $\delta_0=-1$ (so
$u_0(0)^2-\tilde u_0(0)^2=\delta_0$); all other components $0$. The order holds at $t=0$ ($\delta_0\cdot\delta_0=1$, zeros elsewhere).
For $h:=\delta_1(u_1-\tilde u_1)$: $h(0)=0$ and
$h'(0)=\delta_1\big[u_0(0)^2-\tilde u_0(0)^2-u_1(0)u_2(0)+\tilde u_1(0)\tilde u_2(0)\big]=\delta_1\delta_0=-1$, so the order fails at
site $1$ for all small $t>0$. $\square$

*Remarks.* (i) Any common forcing works (for example $f\equiv1$): $f$ cancels from $(u_0-\tilde u_0)'$, and $u_0-\tilde u_0$,
$u_1-\tilde u_1$ are $C^1$ by 0.2(e) because their a.e. derivatives are continuous. (ii) Mechanism (Kamke–Müller condition): the
equation of site $j+1$ has $\partial_{u_j}=2u_j>0$, which requires $\delta_j\delta_{j+1}=+1$, while the equation of site $j$ has
$\partial_{u_{j+1}}=-u_j<0$, which requires $\delta_j\delta_{j+1}=-1$; the two are incompatible wherever $u_j>0$.

---

### 6. (ML-T) Local $L^2$-in-time bound implies $L^\infty$ bound — **[proved]** (no black box)

**Claim.** If $C\ge0$ and $\sup_{j\ge0,\,s\ge0}\int_s^{s+1}u_j(r)^2\,dr\le C$, then $u_j(t)\le K:=\max(2,C+\sqrt C)$ for all
$j\ge0$, $t\ge0$.

*Proof.* First, $1+C\le K$ and $1+\sqrt C\le K$: if $C\ge1$ then $\sqrt C\ge1$, so $C+\sqrt C\ge\max(1+C,1+\sqrt C)$; if $C<1$,
both are $<2$. For $0\le a\le b$ and $j\ge0$, since $u_ju_{j+1}\ge0$, 0.2(d) gives $u_j(b)\le u_j(a)+\int_a^bu_{j-1}^2$, where
$\int_a^bu_{-1}^2=\int_a^bf\le b-a$.

If $t<1$: $u_j(t)\le u_j(0)+\int_0^1u_{j-1}^2\le1+C$ for $j\ge1$ (hypothesis for the index $j-1$ and $s=0$), and
$u_0(t)\le1+t<2$.

If $t\ge1$: $u_j^2$ is continuous on $[t-1,t]$, so some $s_*\in[t-1,t]$ has
$u_j(s_*)^2=\min_{[t-1,t]}u_j^2\le\int_{t-1}^tu_j^2\le C$. Then $u_j(t)\le\sqrt C+\int_{t-1}^tu_{j-1}^2$, which is $\le\sqrt C+C$
for $j\ge1$ and $\le\sqrt C+1$ for $j=0$.

In all cases $u_j(t)\le K$. $\square$ (Valid for every solution of H; no boundedness is assumed.)

---

### 7. Phase 1 summary

| Claim | Phase 1 tag | Black boxes / assumed facts used |
|---|---|---|
| (C2′) and its consequence | [proved] | (C2); existence in $\mathcal S$; Lemma 0 |
| (C4c) | [proved] | none |
| (C4d) | [proved] | none |
| (C5) (a) and (b) | [proved] ((b) holds with $U^2/8$) | none |
| (C6) | [proved] (the claim is true) | existence; Lemma 0 (uniqueness) |
| (ML-T) | [proved] | none |

(C4b) was not used anywhere.

*End of Phase 1. This text was completed and saved before any other file of `targets/energy-chain/` was opened.*

---

## Phase 2 — comparison with `constructor_C.md`

Read only after Phase 1 was saved: `constructor_C.md`, mainly §3 Corollary C2′, §5 (a)–(d), §6, §7 C6 and §10 ML-T. The preamble
(solution convention) and the proof of C1 in §2 (termwise differentiation, which §5 relies on) were read for context.

**Statements.** Five of the six statements in `constructor_C.md` agree with the ones I reconstructed. The exception is (C6): the
constructor assumes each $\varphi_j$ strictly monotone **and $C^1$**, while the claim I reconstructed has no regularity assumption.
My proof covers the more general statement.

### (C2′) — constructor §3, Corollary C2′
- Same mechanism as mine: the sub-chain from site $p$ is forced by $u_{p-1}^2$, the rescaling is $v_i(\tau)=Q^{-1}u_{p+i}(\tau/Q)$,
  then C2(c) is applied. For the consequence the constructor uses the same anchors: $p\in[j-k,j]$, i.e. the quiet sites
  $i=p-1\in[j-k-1,j-1]$. Its remark "the boundary $p=0$ is always quiet" is (C2) itself, which is my argument for $j\ge k+1$.
- **Gap (minor, one sentence).** The rescaled forcing $v_{-1}^2$ lies in $[0,1]$ only for $\tau\le QT$, but C2(c) is a statement
  about forcing with values in $[0,1]$ on all of $[0,\infty)$. The words "so (c) applies" skip this. Fix: set the forcing to $0$
  after $QT$ and continue the solution from $v(QT)$; the concatenation is AC and stays in the bounded class (my §1).
  Alternatively, note that the proof of C2(d) is a differential inequality that holds on any finite interval on which
  $f\in[0,1]$.
- Trivial points the text leaves unstated: the a.e. chain rule for the rescaling; $t>0$ in the consequence; $k\in\mathbb N$
  (for non-integer $k$ only $j>k$ follows).
- **Verdict: VALID.**

### (C4c) — constructor §5(c), based on §5(a)
- I re-derived identity §5(a). It is my (E) with $\rho=\chi$, since $2\chi_{k+1}-\chi_k=\chi_k(2\theta_k-1)$. I checked the
  symmetrization step (the two unsymmetrized forms differ by $\sum_k\chi_k(e_k^2e_{k+1}-e_{k+1}e_k^2)=0$). The termwise
  differentiation, taken from the proof of C1 (bounded solutions, summable weights), is adequate.
- The route differs from mine but is equivalent. The constructor uses flat-then-halving weights $\chi^{(K)}$ with $K\to\infty$; I
  use geometric weights $\lambda^j$ with $\lambda\uparrow1$. Both avoid the circular boundary term of unweighted partial sums.
- **Step to write out.** With $\chi^{(K)}$, the Cauchy–Schwarz bound at $k=K-1$ leaves $+\frac12\sigma_{K-1}e_K^2$. This term is not
  part of the "halving tail" that the text mentions. It is absorbed by the $k=K$ term $-\sigma_{K+1}e_K^2$ (the cross term vanishes
  there because $\theta_K=\frac12$), since $\sigma_{K+1}\ge\frac12(\sigma_K+\sigma_{K-1})\ge\frac12\sigma_{K-1}$. With this,
  $\frac{d}{dt}W_{\chi^{(K)}}\le0$, then $\sum_{k\le K}e_k(t)^2\le W_{\chi^{(K)}}(t)\le W_{\chi^{(K)}}(s)\le\|e(s)\|^2$, and $K\to\infty$
  finishes. Starting at an arbitrary $s$, not only at $0$, gives monotonicity rather than just $\|e(t)\|\le\|e(0)\|$.
- **Verdict: VALID.**

### (C4d) — constructor §5(d)
- In one line the constructor offers two routes: (i) C4(b) applied to $v=u(\cdot+h)$ with $h\to0$; (ii) direct differentiation,
  which is my route.
- Omitted but routine (written out in my §3):
  - **Regularity.** For constant forcing every $u_k$ is $C^1$ and $u_k'=R_k$ is $C^1$ (bootstrap via 0.2(e)), so
    $\frac{d}{dt}(u_k')^2$ exists everywhere.
  - **Termwise differentiation** of $\sum2^{-k}(u_k')^2$: the derivative series converges uniformly because $|u_k'|\le M^2$ and
    $|u_k''|\le4M^3$.
  - **The final bound** $2^{-k}(u_k')^2\le Z(0)\le2\sup_j|u_j'(0)|^2$.
  - **Route (i)** directly gives only monotonicity. To get the identity from it, integrate C4(b) over $[t_1,t_2]$, divide by
    $h^2$ and use dominated convergence.
- **Verdict: VALID.**

### (C5) — constructor §6
- **Part (a).** Steps 1–4 coincide with my Steps 1–2; the constructor's $X$, $Y$ are the maxima of $u_{m+1}$, $u_{m+2}$ on
  $[s_0,s]$. I re-derived each inequality:
  - Step 2: $\int u_{m+1}\le\frac{2W^2\tau}{V}-1<\frac{2W^2\tau}{V}$.
  - Step 3: $X\ge u_{m+1}(s)-u_{m+1}(s_0)\ge\frac{V^2\tau}{4}-Y\int u_{m+1}$.
  - Step 4: if $Y<V^3/(16W^2)$, then $X>\frac{V^2\tau}{8}\ge V^3/(16W^2)$.

  The text asserts, without proof, that the last crossing exists and that $u_m\ge V/2$ on $[s_0,s]$; my 0.5 supplies this. Optional
  sharpening: keeping the "$-1$" of Step 2 gives the dichotomy $\max_{[0,s]}u_{m+2}\ge B$ or $u_{m+1}(s)\ge2B$.
- **Records.** I checked the constructor's computation: $U+2A\tau\ge\frac{U^2\tau}{4}$ and $\tau\ge\frac{U}{2A}$, hence
  $4A\ge U^2/4$. It is correct. Keeping the $-1$ (my §4(b)) gives $A\ge U^2/8$, i.e. RMS input $\ge U/(2\sqrt2)$ instead of $U/4$;
  this is an optional improvement. My Phase 1 remark that site $0$ cannot hold a record above $2\sqrt2$ is weaker than the
  constructor's C2(a) ($u_0\le3/\sqrt2$), so it adds nothing.
- **Verdict: VALID.**

### (C6) — constructor §7
- The constructor's argument is Kamke–Müller necessity applied to the negative 2-cycle $\partial u_{j+1}'/\partial u_j=2u_j>0$,
  $\partial u_j'/\partial u_{j+1}=-u_j<0$. It is correct in substance and is the infinitesimal form of my explicit two-case
  construction.
- Issues, none fatal:
  1. The hypothesis $\varphi_j\in C^1$ is superfluous. The order depends only on the direction of monotonicity of each
     $\varphi_j$, so it reduces to a sign orthant (my §5). Also, the Jacobian $\partial w_i'/\partial w_j$ implicit in the
     text requires $\varphi_j'\ne0$, which strict monotonicity plus $C^1$ does not guarantee (e.g. $(x-\frac12)^3$). The reduction
     avoids derivatives of $\varphi_j$ entirely.
  2. The text does not exhibit the required data in $[0,1]^{\mathbb N}$ or a forcing, and does not spell out the
     infinite-dimensional "first derivative at $0^+$" step. My §5 gives explicit data for each sign pattern $(\delta_0,\delta_1)$,
     with $f\equiv0$ or any common forcing; differences of solutions are $C^1$ by 0.2(e).
  3. Notation: $w_j'$ denotes the coordinate of the second point, which clashes with the derivative notation used everywhere
     else.
- **Verdict: VALID.** The claim is true. For the general statement (no $C^1$), use the reduction and the explicit data of my §5.

### (ML-T) — constructor §10
- Same proof as mine: pick $s\in[t-1,t]$ with $u_j(s)\le\sqrt C$, integrate $u_j'\le u_{j-1}^2$ (the input is $f\le1$ at
  $j=0$), and start from $u_j(0)\le1$ when $t<1$. Trivial checks left unwritten: min $\le$ average on $[t-1,t]$ (by continuity), and
  $1+C,\ 1+\sqrt C\le\max(2,C+\sqrt C)$.
- **Verdict: VALID.**

### Additional remarks
- **Solution class.** The constructor works with "the unique global bounded nonnegative" solutions (A0). My Lemma 0 (§0.6) shows
  that for data and forcing in $[0,1]$ every solution of H (absolutely continuous, nonnegative, with no a priori bound) is
  automatically in that class: first $u_n(t)\le\sqrt{n+1}\,(1+t)$, then the $2^{-j}$-weighted difference identity. The constructor
  does not need this, but it removes any ambiguity about which solution the claims refer to.
- (C4b) is not needed for (C4c) or (C4d).

### Verdicts (level 1)

| Claim | Phase 1 | Verdict | Fix needed |
|---|---|---|---|
| (C2′) and its consequence | [proved] | **VALID** | One sentence: extend the rescaled forcing beyond $\tau=QT$ (e.g. by $0$) before invoking C2(c); $k\in\mathbb N$ |
| (C4c) | [proved] | **VALID** | Write out the $k=K$ boundary term (absorbed since $\sigma_{K+1}\ge\frac12\sigma_{K-1}$), then $K\to\infty$, restarting at $s$ |
| (C4d) | [proved] | **VALID** | State the $C^1$ regularity of $u_k'$ for constant forcing and justify termwise differentiation |
| (C5) (a) and records | [proved] | **VALID** | None needed (last-crossing existence is routine); optional sharpening to $U^2/8$ |
| (C6) | [proved] | **VALID** | Drop $C^1$ by reducing to sign orthants, and give explicit data in $[0,1]^{\mathbb N}$ (my §5) |
| (ML-T) | [proved] | **VALID** | None |
