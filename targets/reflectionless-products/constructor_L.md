# Constructor L (twelfth pass) — reflectionless-products (N060): (LG)/(DG) for the discrete equilibria

Curated by Paata Ivanisvili

Twelfth pass, 2026-12-11. Version 4 (07:47 UTC). Everything here is UNAUDITED (single pass). Tags: **[proved]**,
**[proved, using X]**, **[numerical]**, **[failed]**. Constants are not chased.

Target (from K): (LG$_\kappa$)/(DG$_\kappa$) for the discrete equilibria, uniformly; core case one atom.

## 0. Summary

Notation: weights $c_r>0$; equilibrium = $k$-reflectionless 1-periodic discrete configuration (Lemma 1.1); for weights in
$m\mathbb Z_{\ge1}$, $\sum c=1$, $1/m\in\mathbb Z$: "unit" = weight $m$, "atom" = weight $\ge2m$. $\kappa_\beta:=(1-\beta)^{1/\beta}\in(0,e^{-1})$.

**Main result. (DG$_\kappa$) holds with $\kappa=2\kappa_\beta^2$ for every equilibrium, with arbitrary weights (L.10′) [proved].**
For weights in $m\mathbb Z_{\ge1}$, more precisely (L.10):
* unit–unit gaps are $\ge m$;
* atom–unit gaps are $\ge\kappa_\beta W$;
* atom–atom gaps are $\ge2\kappa_\beta^2\max(W,W')$.

In particular K's (LG$_\kappa$) holds with $\kappa=2\kappa_\beta^2$ (and $\frac43\kappa_\beta$ for atom–unit gaps), and so does the target
(DG$_\kappa$) for the discretizations of every admissible reference measure. Only verified results of the paper are used,
plus the lemmas below; K.7 and Theorem discreteunique are not used.
**Consequence (L.11) [proved, using K.4–K.6 (single-pass, under audit)]:** for every $\nu_\star$ with (★) and
$(\nu_\star)_{\rm na}\ne0$, the measure of Theorem ND satisfies PLG$(2M_\star/\kappa_\beta^2)$, hence (H1), and
$\nu(A'')=(\nu_\star)_{\rm na}([0,1))>0$. **So (NS) is false**, conditionally only on K.4–K.6.

The chain:
* **L.1 [proved] Comparison principle** (the field is cooperative), with corollaries:
  (a) pinned barriers; (b) existence and uniqueness up to translation of the equilibrium for every weight vector, from
  verified results only; (c) reflection; (d) merging a block moves the others by less than its span and strictly
  increases the two gaps next to it.
* **L.2 [proved]** $\Phi_1(t+\kappa W)\ge\frac1W\int_t^{t+W}\Phi_1$ for $0<W\le1$, $0\le t\le1-W$, $0<\kappa\le\kappa_\beta$.
* **L.3 [proved] Merging lemma.** If $p\ge2$ consecutive particles of equal weight have internal gaps $\ge\ell$ and the gap
  after them $\ge\ell$, then after merging them into one atom its gap after is $\ge\kappa_\beta p\ell$ (same on the left).
* **L.4 [proved] Single atom (the core case of the brief):** both atom gaps $\ge\kappa_\beta W$, uniformly.
* **L.H [proved] Monotone harmonic measure (HM).** For the weighted Laplacian on $n$ points of the circle with
  conductances $c_\sigma c_\tau\psi(q_\sigma-q_\tau)$, $\psi=-\Phi_1'$, consider the harmonic function of two adjacent points
  $r,r+1$ (equal to $0$ at $r$ and $1$ at $r+1$). It is strictly decreasing along the long arc from $r+1$ to $r$, for
  arbitrary positions and weights. Key input: $\psi$ is strictly log-convex.
* **L.9 [proved] (Stretch).** Merging two neighbours (any weights, $n\ge3$) never decreases a gap between two consecutive
  particles outside the pair (the two gaps next to the pair increase by L.1d). Proof: along the constrained merging
  path, the velocity field is the harmonic function of L.H.
* **L.10 [proved]** from L.9 (unit gaps never shrink when merging from equal spacing) + L.3; **L.10′** by density.
* **[numerical]** All numerics agree, e.g. the min unit–unit gap is $\ge1.0004m$ in 93 configurations, and (HM) holds in
  5000 random configurations of moderate range; in extreme ranges all 12 apparent double-precision violations rechecked
  with 60 digits are negative.
* **What remains:** audit of this file and of K.4–K.6 (the only single-pass inputs of L.11). No missing lemma for the
  target as posed.

## 1. Notation and cited results

$0<\beta<1$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$. $\Phi_1$ is the 1-periodic kernel of Lemma periodic: odd, 1-periodic,
$\Phi_1=0$ on $\mathbb Z$, real-analytic on $\mathbb R\setminus\mathbb Z$, $\Phi_1'=-\psi<0$ there, $\Phi_1>0$ on $(0,\frac12)$, $\Phi_1<0$ on
$(\frac12,1)$, locally integrable, and for $z\in(0,1)$
$$\psi(z)=\psi_L(z)+\psi_R(z),\qquad \psi_L(z)=\beta\sum_{n\ge0}(z+n)^{-1-\beta},\qquad \psi_R(z)=\psi_L(1-z);$$
$\psi$ is extended evenly and 1-periodically ($\psi(1-z)=\psi(z)$). $\psi_L$ is decreasing and $\psi_R$ increasing on $(0,1)$.
$\mathcal V$: the periodic potential of Lemma potential.

Configurations: $\Omega_n=\{q\in\mathbb R^n:q_0<\dots<q_{n-1}<q_0+1\}$, $\bar\Omega_n$ its closure; indices mod $n$ with
$q_{r+n}=q_r+1$, $c_{r+n}=c_r$. Field $E_q(x)=\sum_{\sigma=0}^{n-1}c_\sigma\Phi_1(x-q_\sigma)$ (coincident particles counted with their
weights). Gaps $\gamma_r=q_{r+1}-q_r$. **Equilibrium:** $q\in\Omega_n$ with $E_q(q_r)=0$ for all $r$. Ratio of gap $r$:
$\gamma_r/\hat\mu_r$, $\hat\mu_r=(c_r+c_{r+1})/(2\sum_sc_s)$; (DG$_\kappa$): all ratios $\ge\kappa$. Weights in $m\mathbb Z$: $c_r=k_rm$,
$k_r\in\mathbb Z_{\ge1}$, $\sum c_r=1$ (so $1/m\in\mathbb Z$; there need not be a particle of weight $m$). $\kappa_\beta=(1-\beta)^{1/\beta}$;
$\log(1-\beta)<-\beta$ gives $\kappa_\beta<e^{-1}$, so $2\kappa_\beta^2<\frac43\kappa_\beta<\frac12$.

| result | content used | status |
|---|---|---|
| Lemma periodic (i)–(iv) | properties of $\Phi_1$ above | verified |
| Corollary periodic | $\nu_q=\sum_rc_r\sum_j\delta_{q_r+j}$ is $k$-reflectionless iff $E_q(q_0)=\dots=E_q(q_{n-1})$ | verified |
| Lemma potential | $\mathcal V$ continuous, even, 1-periodic, $C^1$ off $\mathbb Z$ with $\mathcal V'=-\Phi_1$; $\mathcal V-f(\lvert\cdot\rvert)$ is $C^1$ on $(-1,1)$, $f(s)=-s^{1-\beta}/(1-\beta)$; $\mathcal V$ strictly convex on $[0,1]$ | verified |
| Lemma rearr, Prop minrefl, Lemma nomerge (and its proof) | minimizers of $\mathcal I$ over $\mathcal T$ exist, push $\nu_\star$ to a $k$-reflectionless measure, never merge two atoms | verified |
| Theorem ND | for $\nu_\star$ with (★), $(\nu_\star)_{\rm na}\ne0$: $\nu(A'')=(\nu_\star)_{\rm na}([0,1))$ | verified |
| K.4, K.5, K.5′, K.6 | discretization; (DG$_\kappa$) for all $\nu_n$ $\Rightarrow$ PLG, (H1), $\nu(A'')>0$ | single-pass (K), under audit; used only in L.11 |
| K.7 | min ratio $\ge\min\{1/(1+m),\lambda_*\}$ | single-pass; used only in the superseded L.4′, L.5; L.10(i) is stronger |
| Theorem discreteunique, Lemma unique | uniqueness | single-pass; **not used** (L.1b) |

**Lemma 1.1 [proved].** (a) For $q\in\Omega_n$, $\nu_q$ is $k$-reflectionless iff $q$ is an equilibrium. (b) For every
$n\ge1$ and $c\in(0,\infty)^n$ there is an equilibrium $q\in\Omega_n$ (particles in the given cyclic order).

*Proof.* (a) By Corollary periodic ($P=1$), iff $E_q(q_r)=e$ for all $r$. Then $e\sum_rc_r=\sum_{r,\sigma}c_rc_\sigma\Phi_1(q_r-q_\sigma)=0$,
the double sum being antisymmetric ($\Phi_1$ odd); so $e=0$. (b) Let $\nu_\star=\sum_{r<n}c_r\sum_j\delta_{r/n+j}$. By Lemma rearr
there is a minimizer $T\in\mathcal T$; $T_\#\nu_\star$ is $k$-reflectionless (Prop minrefl). If two of the points $T(r/n+j)$
coincided, at $y$ say, $\nu_\star|_{T^{-1}(\{y\})}$ would contain two point masses, contradicting Lemma nomerge. As $T$ is
nondecreasing with $T(x+1)=T(x)+1$, $q_r:=T(r/n)$ satisfies $q_0\le\dots\le q_{n-1}\le q_0+1$, strictly by distinctness. So
$q\in\Omega_n$, $T_\#\nu_\star=\nu_q$, and (a) applies. $\square$

## 2. The comparison principle (L.1) [proved]

**Lemma L.1.** Let $n\ge2$, $c\in(0,\infty)^n$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$, both extended as above, and
$D_\sigma=\rho_\sigma-q_\sigma$ ($n$-periodic). Let $s$ be a maximum point of $D$ such that $\rho_s$ is simple
($\rho_{s-1}<\rho_s<\rho_{s+1}$). Then $E_\rho(\rho_s)\le E_q(q_s)$, with equality only if $D$ is constant. At a minimum point
$s$ of $D$ with $\rho_s$ simple, $E_\rho(\rho_s)\ge E_q(q_s)$, with equality only if $D$ is constant.

*Proof.* By periodicity and $\Phi_1(0)=0$, $E_\rho(\rho_s)=\sum_{\sigma=s+1}^{s+n-1}c_\sigma\Phi_1(\rho_s-\rho_\sigma)$, and likewise for $q$. For
$s<\sigma<s+n$: $\rho_s<\rho_{s+1}\le\rho_\sigma\le\rho_{s+n-1}=\rho_{s-1}+1<\rho_s+1$, and $q_s<q_\sigma<q_s+1$. So $u_\sigma=\rho_s-\rho_\sigma$ and
$v_\sigma=q_s-q_\sigma$ lie in $(-1,0)$, and $u_\sigma-v_\sigma=D_s-D_\sigma\ge0$. $\Phi_1$ is strictly decreasing on $(-1,0)$, so
$\Phi_1(u_\sigma)\le\Phi_1(v_\sigma)$, strictly if $D_\sigma<D_s$. Multiply by $c_\sigma>0$ and sum. The minimum case is the same with
the inequalities reversed. $\square$

**Corollary L.1a (pinned barriers).** Let $q$ be an equilibrium for $c$ ($n\ge2$), $s$ an index, and $\rho\in\Omega_n$ with
$\rho_s=q_s$. If $E_\rho(\rho_r)\ge0$ for all $r\not\equiv s$, then $\rho\le q$ (so $q_{s+1}-q_s\ge\rho_{s+1}-\rho_s$). If
$E_\rho(\rho_r)\le0$ for all $r\not\equiv s$, then $\rho\ge q$.

*Proof.* Let $D=\rho-q$, $D_s=0$. If $\max D>0$, it is attained at some $r\not\equiv s$, and $D$ is not constant. By L.1,
$E_\rho(\rho_r)<E_q(q_r)=0$, a contradiction. The second statement is symmetric. $\square$

**Corollary L.1b (uniqueness) [proved].** Two equilibria $q,q'\in\Omega_n$ for the same $c$ differ by a constant. Hence (with
Lemma 1.1) for every $c$ the $k$-reflectionless configurations $\nu_q$, $q\in\Omega_n$, form exactly one translation orbit.

*Proof.* At a maximum point $s$ of $D=q'-q$ (all particles of $q'$ are simple), L.1 gives $0=E_{q'}(q'_s)\le E_q(q_s)=0$, so
equality holds and $D$ is constant. $\square$

**Corollary L.1c (reflection) [proved].** If $q$ is an equilibrium for $c$, then $q'_r=-q_{-r}$ is an equilibrium for
$c'_r=c_{-r}$, and $\gamma'_r=\gamma_{-r-1}$. *Proof.* $q'_{r+1}-q'_r=\gamma_{-r-1}>0$, $q'_{r+n}=q'_r+1$, and
$E_{q'}(q'_r)=\sum_\sigma c_{-\sigma}\Phi_1(q_{-\sigma}-q_{-r})=-E_q(q_{-r})=0$. $\square$

**Corollary L.1d (merge stability) [proved].** Let $q^{**}$ be an equilibrium for $c^{**}$ ($n$ particles), let
$B=\{b,\dots,b+p-1\}$, $2\le p<n$, be consecutive, $y_i=q^{**}_{b+i-1}$, $\Gamma=y_p-y_1$. Let $c^*$ be $c^{**}$ with $B$ replaced by
one particle $a$ of weight $\sum_Bc^{**}$, and $q^*$ its equilibrium, translated so that $q^*_a=y_p$. Identify the particles
outside $B$ ("external") in $q^{**}$ and $q^*$. Then $0<q^*_\sigma-q^{**}_\sigma<\Gamma$ for every external $\sigma$. In particular
$q^*_{a+1}-q^*_a>q^{**}_{b+p}-y_p$ and $q^*_a-q^*_{a-1}>y_1-q^{**}_{b-1}$ (the two gaps next to the block increase).

*Proof.* Let $\rho\in\bar\Omega_n$ (weights $c^{**}$): $\rho_\sigma=q^*_\sigma$ for external $\sigma$, $\rho_i=y_p$ for $i\in B$. Then $E_\rho=E_{q^*}$,
so $E_\rho(\rho_\sigma)=0$ at external $\sigma$, and external particles are simple in $\rho$. $D=\rho-q^{**}$ takes the values
$D_{b+i-1}=y_p-y_i$ on $B$, strictly decreasing from $\Gamma$ to $0$, so $D$ is not constant. If $\max D$ were attained at an
external $\sigma$, L.1 would give $0=E_\rho(\rho_\sigma)<E_{q^{**}}(q^{**}_\sigma)=0$. So external values of $D$ are $<\max_BD=\Gamma$, and
likewise $>\min_BD=0$. Then $q^*_{a+1}-y_p=q^{**}_{b+p}-y_p+D_{b+p}$ and $y_p-q^*_{a-1}=y_1-q^{**}_{b-1}+(\Gamma-D_{b-1})$. $\square$

## 3. A one-sided Riemann inequality (L.2) [proved]

**Lemma L.2.** Let $0<W\le1$, $0\le t\le1-W$ and $0<\kappa\le\kappa_\beta$. Then $\displaystyle\Phi_1(t+\kappa W)\ge\frac1W\int_t^{t+W}\Phi_1(z)\,dz$.

*Proof.* Let $g=\kappa W<W/2$ and $F(v)=\Phi_1(t+v)$, $0<v<W$, so $F'(v)=-\psi(t+v)$. By Fubini (nonnegative integrands; the
integrals converge since $u\psi(u)=O(u^{-\beta})$ at $0$ and $(1-z)\psi(z)=O((1-z)^{-\beta})$ at $1$),
$$WF(g)-\int_0^WF=\int_0^g(F(g)-F(v))dv+\int_g^W(F(g)-F(v))dv=\int_0^Ww(u)\psi(t+u)\,du,\qquad w(u)=\begin{cases}-u,&0<u<g,\\W-u,&g<u<W.\end{cases}$$
*$\psi_R$ part.* $\psi_R(t+u)$ is nondecreasing in $u$, $w\le0$ on $(0,g)$ and $w\ge0$ on $(g,W)$, so
$\int_0^Ww\,\psi_R(t+\cdot)\ge\psi_R(t+g)\int_0^Ww=\psi_R(t+g)\frac{(W-g)^2-g^2}2\ge0$.
*$\psi_L$ part.* $\psi_L(t+u)=\beta\sum_{n\ge0}(a_n+u)^{-1-\beta}$, $a_n=t+n\ge0$; the positive and negative parts of $w$ can be summed
termwise (monotone convergence, both finite), so it suffices that $I(a)=\int_0^Ww(u)(a+u)^{-1-\beta}du\ge0$ for $a\ge0$. For $a=0$:
$$I(0)=-\int_0^gu^{-\beta}du+\int_g^W(W-u)u^{-1-\beta}du=\frac{W(g^{-\beta}-W^{-\beta})}\beta-\frac{W^{1-\beta}}{1-\beta}=W^{1-\beta}\Bigl[\frac{\kappa^{-\beta}-1}\beta-\frac1{1-\beta}\Bigr]\ge0,$$
as $\kappa^{-\beta}\ge(1-\beta)^{-1}$. For $a>0$: $(a+u)^{-1-\beta}=u^{-1-\beta}h(u)$ with $h(u)=(u/(a+u))^{1+\beta}$ increasing; $w(u)u^{-1-\beta}$
is $\le0$ on $(0,g)$ and $\ge0$ on $(g,W)$, so $I(a)\ge h(g)I(0)\ge0$. $\square$

(The bracket vanishes at $\kappa=\kappa_\beta$; the inequality is sharp as $W\to0$, $t=0$.)

## 4. The merging lemma (L.3) [proved]

**Lemma L.3.** Let $q^{**}\in\Omega_n$ be an equilibrium for $c^{**}$, and $B=\{b,\dots,b+p-1\}$, $2\le p<n$, consecutive particles
of equal weight $m>0$ at $y_i=q^{**}_{b+i-1}$. Let $\ell>0$ with $y_{i+1}-y_i\ge\ell$ ($1\le i<p$). Let $c^*$ be $c^{**}$ with $B$
replaced by one atom $a$ of weight $W=pm$, and $q^*$ an equilibrium for $c^*$.
(i) If $q^{**}_{b+p}-y_p\ge\ell$, then $q^*_{a+1}-q^*_a\ge\kappa_\beta p\ell$.
(ii) If $y_1-q^{**}_{b-1}\ge\ell$, then $q^*_a-q^*_{a-1}\ge\kappa_\beta p\ell$.

*Proof.* (i) Write $x_\sigma=q^{**}_\sigma$ for the external indices $\sigma\in\{b+p,\dots,b+n-1\}$. Note
$p\ell\le(y_p-y_1)+(x_{b+p}-y_p)\le x_{b+n-1}-y_1<1$.
*Barrier.* $\rho$ (weights $c^*$): the atom at $\zeta=y_p+\ell-\kappa_\beta p\ell$, the external particles at $x_\sigma$. Then
$x_{b+p}-\zeta\ge\kappa_\beta p\ell>0$ and $\zeta-x_{b-1}>(y_p-y_1)+\ell-\kappa_\beta p\ell\ge p\ell(1-\kappa_\beta)>0$, so $\rho\in\Omega_{n-p+1}$.
*Fields.* For external $\sigma$, since $E_{q^{**}}(x_\sigma)=0$,
$$E_\rho(x_\sigma)=W\Phi_1(x_\sigma-\zeta)+E_{q^{**}}(x_\sigma)-m\sum_{i=1}^p\Phi_1(x_\sigma-y_i)=W\Phi_1(x-\zeta)-m\sum_{i=1}^p\Phi_1(x-y_i),$$
where $x\equiv x_\sigma$ is taken in $[x_{b+p},x_{b+n-1}]\subset(y_p,y_1+1)$ (so $x-\zeta\in(0,1)$). Put $z_i=x-y_{p+1-i}$,
$u=z_1=x-y_p\ge\ell$. Then $z_{i+1}-z_i\ge\ell$, so $u+(i-1)\ell\le z_i\le z_p=x-y_1<1$, and $\Phi_1$ being decreasing on $(0,1)$,
$$\sum_i\Phi_1(z_i)\le\sum_{i=1}^p\Phi_1(u+(i-1)\ell)\le\frac1\ell\int_{u-\ell}^{u+(p-1)\ell}\Phi_1=p\cdot\frac1{p\ell}\int_t^{t+p\ell}\Phi_1,\qquad t=u-\ell\ge0,$$
each value at a right endpoint being at most the mean over the cell of length $\ell$ to its left, all cells in $[0,1)$. As
$t+p\ell=u+(p-1)\ell<1$, L.2 (with $W\to p\ell$, $\kappa=\kappa_\beta$) gives $\sum_i\Phi_1(z_i)\le p\Phi_1(t+\kappa_\beta p\ell)=p\Phi_1(x-\zeta)$,
since $x-\zeta=u-\ell+\kappa_\beta p\ell$. Hence $E_\rho(x_\sigma)\ge W\Phi_1(x-\zeta)-pm\Phi_1(x-\zeta)=0$.
*Comparison.* Translate $q^*$ so that $q^*_a=\zeta$. By L.1a (pinned at $a$; $n-p+1\ge2$), $\rho\le q^*$, so
$q^*_{a+1}-q^*_a\ge x_{b+p}-\zeta\ge\kappa_\beta p\ell$.
(ii) Apply (i) to the reflected configurations (L.1c): reflection maps $q^{**}$ to an equilibrium for the reversed weights,
$B$ to a block with the same internal gaps, the gap before $B$ to the gap after it, and $q^*$ to an equilibrium for the
reflected merged weights. $\square$

*Remarks.* (1) Only the equilibrium equations of $q^{**}$ at the external particles are used. (2) By L.1d the atom gaps
also exceed the outer gaps of the block; so under (i) the gap after the atom is $\ge\max(1,\kappa_\beta p)\ell$.

## 5. One atom (L.4) [proved]

**Theorem L.4.** Let $p\ge2$, $K\ge1$, $m=1/(p+K)$, and $c$ = one atom of weight $W=pm$ and $K$ units. Every equilibrium has
both atom gaps $\ge\kappa_\beta W$; their ratios are $\ge2\kappa_\beta p/(p+1)\ge\frac43\kappa_\beta$. Uniform in $K$ and $p$.

*Proof.* Let $N=p+K$ and $U_r=r/N$ with all weights $m$. $U$ is an equilibrium: $E_U(r/N)=m\sum_{l=1}^{N-1}\Phi_1(l/N)=0$, because
$\Phi_1((N-l)/N)=-\Phi_1(l/N)$ (odd, periodic) and $\Phi_1(\frac12)=0$. All gaps are $m$. Apply L.3 (i) and (ii) with $\ell=m$ to a
block of $p$ consecutive particles ($2\le p<N$); the merged weights are $c$ (up to rotation). Ratio:
$\kappa_\beta pm/\frac{(p+1)m}2=\frac{2p}{p+1}\kappa_\beta$. $\square$

*Superseded partial results (kept for the record).* **L.4′ [proved, using K.7]:** single-atom configurations satisfy
(DG$_{4\kappa_\beta/3}$) (K.7 with $\lambda_*\ge\frac43\kappa_\beta$). **L.5 [proved, using K.7]:** with at most $k$ atoms all ratios are
$\ge\kappa_\beta^k$ (induction: split one atom, L.3 with $\ell=\Lambda_{k-1}m$, then K.7). Both are superseded by L.10, which uses
neither K.7 nor induction on the number of atoms.

## 6. Monotone harmonic measure (L.H) [proved]

For $n\ge3$, $q\in\Omega_n$, $c\in(0,\infty)^n$ and an index $r$, let $\eta=\eta^{(q,c,r)}$ be the function on $\mathbb Z/n\mathbb Z$ with
$\eta_r=0$, $\eta_{r+1}=1$ and
$$\sum_{\tau\ne\sigma}c_\tau\psi(q_\sigma-q_\tau)(\eta_\sigma-\eta_\tau)=0\qquad(\sigma\notin\{r,r+1\}).\tag{6.1}$$
It exists, is unique and depends continuously on $(q,c)$: (6.1) reads $L_{\rm ext}\eta_{\rm ext}=b$, where $L_{\rm ext}$ is the
restriction to $\{\sigma\notin\{r,r+1\}\}$ of the Laplacian $L$ with off-diagonal entries $-c_\sigma c_\tau\psi(q_\sigma-q_\tau)<0$ (multiply
(6.1) by $c_\sigma$); $x^{\mathsf T}L_{\rm ext}x=\frac12\sum_{\sigma,\tau}c_\sigma c_\tau\psi(q_\sigma-q_\tau)(x_\sigma-x_\tau)^2>0$ for $x\ne0$ (extended by $0$ at
$r,r+1$). By (6.1), $\eta_\sigma$ is an average of the other values with positive weights.

**Lemma L.H1 (log-convexity) [proved].** $\psi$ is strictly log-convex on $(0,1)$. Hence for $0<\delta<1$,
$R_\delta(u)=\psi(u)/\psi(u+\delta)$ is strictly decreasing on $(0,1-\delta)$.

*Proof.* $\psi=\sum_jf_j$ on $(0,1)$ with $f_j(z)=\beta(z+j)^{-1-\beta}$ and $\beta(j+1-z)^{-1-\beta}$, $j\ge0$. For $f=\beta(z+j)^{-1-\beta}$:
$ff''-f'^2=(1+\beta)f^2/(z+j)^2>0$; likewise for the other family. The series of $f_j,f_j',f_j''$ converge locally uniformly on
$(0,1)$, and by Cauchy–Schwarz $(\sum f_j')^2\le(\sum f_j)(\sum f_j'^2/f_j)<(\sum f_j)(\sum f_j'')$. So $(\log\psi)''>0$, and
$\frac d{du}\log R_\delta(u)=(\log\psi)'(u)-(\log\psi)'(u+\delta)<0$. $\square$

**Lemma L.H2 (two rows) [proved].** Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\mathbb R^M$ with
$\sum_\tau a_\tau h_\tau=\sum_\tau a_\tau\rho_\tau h_\tau=0$. If for some $\tau_0\in\{0,\dots,M\}$, $h_\tau\ge0$ for $\tau\le\tau_0$ and $h_\tau\le0$ for
$\tau>\tau_0$, then $h=0$.

*Proof.* Take $\theta\in[\rho_{\tau_0+1},\rho_{\tau_0}]$ ($\theta=\rho_1$ if $\tau_0=0$, $\theta=\rho_M$ if $\tau_0=M$). Then
$\sum_\tau a_\tau(\rho_\tau-\theta)h_\tau=0$ and every term is $\ge0$, so every term vanishes. As $\rho_\tau=\theta$ for at most one $\tau^*$,
$h$ vanishes off $\tau^*$, and then $a_{\tau^*}h_{\tau^*}=0$. $\square$

**Theorem L.H (HM) [proved].** For all $n\ge3$, $q\in\Omega_n$, $c\in(0,\infty)^n$ and $r$:
$1=\eta_{r+1}>\eta_{r+2}>\dots>\eta_{r+n-1}>\eta_{r+n}=0$.

*Proof.* Fix $n,r$. $\mathcal C=\Omega_n\times(0,\infty)^n$ is convex, hence connected. Let $G\subset\mathcal C$ be the set where the strict
chain holds; it is open, $\eta$ being continuous.
*$G\ne\emptyset$.* Fix $q\in\Omega_n$, $c_r=c_{r+1}=1$, $c_\sigma=\varepsilon$ otherwise. As $\varepsilon\to0$ the system (6.1) tends to a
diagonal one, and $\eta_\sigma\to\eta^0_\sigma=\psi(q_\sigma-q_{r+1})/(\psi(q_\sigma-q_r)+\psi(q_\sigma-q_{r+1}))=(1+1/R_g(u_\sigma))^{-1}$, with
$g=q_{r+1}-q_r$ and $u_\sigma\in(0,1-g)$ the lift of $q_\sigma-q_{r+1}$, increasing in $\sigma=r+2,\dots,r+n-1$. By L.H1, $\eta^0$ is strictly
decreasing there, with values in $(0,1)$; so the chain is strict for small $\varepsilon$.
*$G$ is closed in $\mathcal C$.* Let $(q,c)\in\mathcal C$ be a limit of points of $G$; then $\eta$ is nonincreasing along
$r+1,\dots,r+n$. Suppose $\eta_\sigma=\eta_{\sigma+1}$ for some $\sigma\in\{r+1,\dots,r+n-1\}$.
If $\sigma=r+1$: $\eta_{r+2}=1$, but $\eta_{r+2}$ is an average with positive weights of values $\le1$, one of which is $\eta_r=0$.
If $\sigma=r+n-1$: symmetric.
Otherwise $i=\sigma$ and $i+1$ both lie in $\{r+2,\dots,r+n-1\}$. Let $v=\eta_i=\eta_{i+1}$, list $\tau=i+2,i+3,\dots,i+n-1$ (all
indices but $i,i+1$, in cyclic order), and put $h_\tau=c_\tau(v-\eta_\tau)$. By monotonicity, $h_\tau\ge0$ for $\tau$ from $i+2$ up to
$r+n$ ($\equiv r$) and $h_\tau\le0$ from $r+n+1$ ($\equiv r+1$) up to $i+n-1$ ($\equiv i-1$). In (6.1) at $i$ and at $i+1$ the mutual term
vanishes, so $\sum_\tau\psi(q_i-q_\tau)h_\tau=\sum_\tau\psi(q_{i+1}-q_\tau)h_\tau=0$. Let $y_\tau$ be the lift of $q_\tau$ to $(q_{i+1},q_i+1)$,
increasing along the list, $\delta=q_{i+1}-q_i$, $u_\tau=y_\tau-q_{i+1}\in(0,1-\delta)$; then $\psi(q_{i+1}-q_\tau)=\psi(u_\tau)$ and
$\psi(q_i-q_\tau)=\psi(u_\tau+\delta)$. L.H2 with $a_\tau=\psi(u_\tau+\delta)$, $\rho_\tau=R_\delta(u_\tau)$ (strictly decreasing by L.H1) gives
$h=0$: $\eta\equiv v$ off $\{i,i+1\}$, including $\eta_r=0$ and $\eta_{r+1}=1$, a contradiction.
So $G$ is open, closed and nonempty: $G=\mathcal C$. $\square$

## 7. Merging never shrinks the other gaps (L.9) [proved]

**Theorem L.9.** Let $q^{**}$ be an equilibrium for $c$ ($n\ge3$), $r$ an index, and $q^*$ the equilibrium of the weights
with $r,r+1$ replaced by one particle of weight $c_r+c_{r+1}$. Then every gap between two consecutive particles
$\sigma,\sigma+1\notin\{r,r+1\}$ is at least as large in $q^*$ as in $q^{**}$. Consequently, merging any block of consecutive particles
(one neighbour at a time) does not decrease any gap between two consecutive particles outside the block.

*Proof.* Let $E_n(q)=\frac12\sum_{\sigma,\tau}c_\sigma c_\tau\mathcal V(q_\sigma-q_\tau)$ on $\bar\Omega_n$. For $\sigma>\tau$ in $\{0,\dots,n-1\}$,
$q_\sigma-q_\tau\in[0,1]$, where $\mathcal V$ is strictly convex (Lemma potential); so $E_n$ is convex, and strictly convex on every
segment along which some $q_\sigma-q_\tau$ varies. On $\Omega_n$, $\partial E_n/\partial q_\sigma=-c_\sigma E_q(q_\sigma)$ ($\mathcal V$ even, $\mathcal V'=-\Phi_1$). Relabel
cyclically so that $r=0$. For $0\le t<1$ let $A_t=\{q\in\bar\Omega_n:q_r=0,\ q_{r+1}=t\}=\{0=q_0,\ q_1=t\le q_2\le\dots\le q_{n-1}\le1\}$
(compact, convex).
(a) $E_n$ has a unique minimizer $q(t)$ on $A_t$: existence by continuity and compactness; two distinct points of $A_t$
differ in some $q_\sigma-q_r$.
(b) For $0<t<1$, $q(t)\in\Omega_n$. Otherwise take a maximal block of $\ge2$ points coinciding mod 1; it does not contain both
$r$ and $r+1$. If it contains $r+1$ (then as its first point), move its last point right by $\delta$; otherwise move its first
point left by $\delta$ (if it contains $r$, $r$ is its last point). The moved point is not $r,r+1$, so the new configuration is
in $A_t$. Its pairs with the rest of the block change the energy by $w(\mathcal V(\delta)-\mathcal V(0))=-w\delta^{1-\beta}/(1-\beta)+O(\delta)$,
$w>0$ ($\mathcal V-f(|\cdot|)$ is $C^1$ on $(-1,1)$), and the other pairs by $O(\delta)$ ($\mathcal V$ is $C^1$ off $\mathbb Z$) — as in the proof of
Lemma nomerge. For small $\delta$ the energy decreases: a contradiction.
(c) For $0<t<1$: $q\in A_t$ equals $q(t)$ iff $q\in\Omega_n$ and $E_q(q_\sigma)=0$ for all $\sigma\notin\{r,r+1\}$ ($E_n$ is convex and $C^1$
on the relatively open convex set $A_t\cap\Omega_n$, whose directions are the $e_\sigma$, $\sigma\notin\{r,r+1\}$; use (a), (b)). In
particular $q(\gamma^{**})=q^{**}$ (translated so that $q^{**}_r=0$), $\gamma^{**}=q^{**}_{r+1}-q^{**}_r$.
(d) For $q\in A_0$ let $\hat q$ be $q$ with $r,r+1$ identified (weight $c_r+c_{r+1}$); then $E_n(q)=E^*(\hat q)$, the energy for
the merged weights. As in (b), (c), the minimizer of $E^*$ under $\hat q_a=0$ lies in $\Omega_{n-1}$ and has $E_{\hat q}(\hat q_\sigma)=0$
for $\sigma\ne a$, hence also at $a$ ($\sum_\sigma c_\sigma E_{\hat q}(\hat q_\sigma)=0$): it is $q^*$ (L.1b). So $q(0)=q^*$ (translated).
(e) $t\mapsto q(t)$ is continuous on $[0,\gamma^{**}]$: if $t_k\to t$, every limit point $\bar q$ of $q(t_k)$ lies in $A_t$; for
$q'\in A_t$, the points $q'_k\in A_{t_k}$ obtained by applying to all coordinates the increasing piecewise linear map of $[0,1]$
fixing $0,1$ and sending $t$ to $t_k$ (for $t=0$: $q'_{r+1}:=t_k$ and $x\mapsto t_k+(1-t_k)x$ on the coordinates of the other
particles) converge to $q'$; so $E_n(\bar q)\le E_n(q')$, and $\bar q=q(t)$ by (a).
(f) For $0<t<1$, $q(t)$ is $C^\infty$ in $t$ and $\eta=\frac{d}{dt}q(t)$ is the function of §6 at $(q(t),c,r)$: the map
$G(x,s)=(E_q(q_\sigma))_{\sigma\notin\{r,r+1\}}$, $q=(x;\,q_r=0,\,q_{r+1}=s)$, is real-analytic near $(q(t),t)$ by (b), with
$\partial_xG=-\operatorname{diag}(c_\sigma)^{-1}L_{\rm ext}$ invertible; the implicit-function branch lies in $\Omega_n$, so it is
$q(s)$ by (c). Differentiating $G(q(s),s)=0$ gives (6.1) for $\eta$, with $\eta_r=0$, $\eta_{r+1}=1$.
(g) By L.H, for consecutive $\sigma,\sigma+1\in\{r+2,\dots,r+n-1\}$, $\frac d{dt}(q_{\sigma+1}(t)-q_\sigma(t))=\eta_{\sigma+1}-\eta_\sigma<0$ on
$(0,\gamma^{**}]$, so the gap at $t$ is $\ge$ the gap at $\gamma^{**}$; let $t\to0$ by (e). For a block, merge its particles one at a
time; the gaps outside the block are outside the merged pair at every step (with fewer than 3 particles there is
nothing to prove). $\square$

## 8. The gap theorem (L.10) [proved] and the consequence for (NS) (L.11)

**Theorem L.10.** Let $N\ge2$ be an integer, $m=1/N$, $c\in(m\mathbb Z_{\ge1})^n$ with $\sum c=1$, $n\ge2$, and $q$ its equilibrium.
(i) Every gap between two consecutive units is $\ge m$.
(ii) Every gap between an atom of weight $W$ and a neighbouring unit is $\ge\kappa_\beta W$.
(iii) Every gap between neighbouring atoms of weights $W,W'$ is
$\ge\kappa_\beta\max\{W\min(1,\kappa_\beta W'/m),\,W'\min(1,\kappa_\beta W/m)\}\ge2\kappa_\beta^2\max(W,W')$.
Hence all ratios are $\ge2\kappa_\beta^2$; unit–unit ratios are $\ge1$, atom–unit ratios $\ge2\kappa_\beta p/(p+1)\ge\frac43\kappa_\beta$ ($W=pm$).

*Proof.* (i) Let the atoms of $c$ be $1,\dots,A$ and $c^{(k)}$ = $c$ with atoms $k+1,\dots,A$ split in place into units. $c^{(0)}$
consists of $N$ units; its equilibrium is $U_r=r/N$ (proof of L.4, and L.1b), all gaps $m$. $c^{(k+1)}$ arises from $c^{(k)}$ by
merging a block of consecutive particles. Two units consecutive in $c$ are consecutive in every $c^{(k)}$ and lie outside
every merged block, so by L.9 their gap never decreases along $c^{(0)},\dots,c^{(A)}=c$.
(ii) Let atom $j$ ($W=pm$) be followed by a unit $u$. Split $j$ into $p$ units: $c'\in(m\mathbb Z_{\ge1})^{n+p-1}$, the block followed by
$u$, $p<n+p-1$. By (i) for $c'$, the internal gaps of the block and its gap to $u$ are $\ge m$. L.3(i) with $\ell=m$: the gap
from $j$ to $u$ is $\ge\kappa_\beta pm$. A unit before $j$: L.3(ii).
(iii) Let atom $j'$ ($W'=p'm$) follow atom $j$ ($W$). Split $j'$ into units ($c''$). In its equilibrium the internal gaps of
the block are $\ge m$ by (i), and the gap from $j$ to the first unit of the block is $\ge\kappa_\beta W$ by (ii) for $c''$. L.3(ii)
with $\ell=\min(m,\kappa_\beta W)$ gives the gap $j\to j'$ $\ge\kappa_\beta p'\min(m,\kappa_\beta W)=\kappa_\beta W'\min(1,\kappa_\beta W/m)$. Splitting $j$
instead and using L.3(i) gives $\kappa_\beta W\min(1,\kappa_\beta W'/m)$. As $W,W'\ge2m$ and $\kappa_\beta<\frac12$, $\min(1,\kappa_\beta W/m)\ge2\kappa_\beta$.
Ratios: unit–unit $\ge1$; atom–unit $\ge\kappa_\beta W\cdot\frac2{W+m}$; atom–atom $\ge2\kappa_\beta^2\max(W,W')\frac2{W+W'}\ge2\kappa_\beta^2$; and
$2\kappa_\beta^2<\frac43\kappa_\beta<1$. $\square$

**Corollary L.10′ [proved] ((DG) for all weights).** For every $n\ge1$ and $c\in(0,\infty)^n$, the equilibrium satisfies
$q_{r+1}-q_r\ge\kappa_\beta^2(c_r+c_{r+1})/\sum_sc_s$ for all $r$, i.e. (DG$_{2\kappa_\beta^2}$). By Lemma 1.1, this covers every
$k$-reflectionless 1-periodic discrete measure with finitely many atoms per period.

*Proof.* $n=1$: the gap is $1$, ratio $1$. $n\ge2$: normalize $\sum c=1$ and take positive rational $c^k\to c$ with $\sum c^k=1$ and
common denominators $N_k\ge n\ge2$; L.10 applies to $c^k$. Normalize $q^k_0=0$. The gaps of $q^k$ are
$\ge\kappa_\beta^2(c^k_r+c^k_{r+1})\ge\delta>0$ for large $k$, so a subsequence converges to some $\bar q\in\Omega_n$ with gaps $\ge\delta$, and
$E_{\bar q}(\bar q_r)=\lim E_{q^k}(q^k_r)=0$ ($\Phi_1$ is continuous off $\mathbb Z$). By L.1b, $\bar q$ is the equilibrium of $c$; its
ratios are limits of ratios $\ge2\kappa_\beta^2$. $\square$

**Corollary L.11 [proved, using K.4–K.6 (single-pass, under audit)]. (NS) is false.** Let $\nu_\star$ be 1-periodic, locally
finite, with (★) and $\mu=(\nu_\star)_{\rm na}\ne0$, $M_\star=\nu_\star([0,1))$, discretized as in K.6. Each $\nu_n$ is a
$k$-reflectionless periodic discrete configuration (proof of K.6), so it satisfies (DG$_{2\kappa_\beta^2}$) by L.10′. By K.6, the
measure $\nu=T_\#\nu_\star$ of Theorem ND (for the limit minimizer $T$) satisfies PLG$(2M_\star/\kappa_\beta^2)$, hence (H1) (K.4), is
$k$-reflectionless, has $\nu(A'')=\mu([0,1))>0$ (Theorem ND), and $\nu_{\rm na}\le(2M_\star/\kappa_\beta^2)m_1$. Example (K.8):
$\nu_\star=m_1+\sum_{j\ge1}2^{-j}\sum_{i\in\mathbb Z}\delta_{r_j+i}$, $(r_j)$ an enumeration of $\mathbb Q\cap[0,1)$: $M_\star=2$, PLG$(4/\kappa_\beta^2)$,
$\nu(A'')=1$ per period, $\nu_{\rm na}$ has density $\le4/\kappa_\beta^2$, and $S$ is nowhere dense (K.8) with
$|S\cap[0,1)|\ge\nu_{\rm na}([0,1))\kappa_\beta^2/4\ge\kappa_\beta^2/4$ (K.4; $A''\subset\bar A\setminus A$ carries no atoms). $\square$

*Remarks.* (1) For K.8's discretizations L.10 applies directly (after normalization all weights are multiples of
$m=2^{-n}/M_n$, $1/m=2^{n+1}-1$), so (LG$_{2\kappa_\beta^2}$) of K.8 holds and Theorem K.8 applies with $\kappa'=2\kappa_\beta^2$; the density
step L.10′ is only needed for general $\nu_\star$. (2) L.10(i) strengthens K.7: medium ratios are $\ge1$, not only
$\ge\min\{1/(1+m),\lambda_*\}$. (3) [open, not attempted] The continuum shadow of L.10(ii), a linear gap law $g_a\ge\kappa_\beta w_a$ for
both gaps of every atom of the measure of Theorem ND, plausibly follows from L.10′ and K.5 by a limit argument like K.5′.

## 9. Routes tried and abandoned [failed]

* **Symmetric-class comparison** (compare with configurations symmetric about the atom): the maximum of $D$ in L.1 can
  sit in the half where the comparison has the wrong sign.
* **Merging all atoms at once** with one barrier: pinning conflict between an atom's own field (needs the atom left of its
  neutral point) and the external fields (need it right of the points from L.2); only one particle can be pinned.
* **K.7 with deficits:** K.7's slack is $O(m)$, while moving the medium beyond a nearby small atom by $O(m)$ changes the
  compression at a medium pair by $O(m^{1-\beta})$.
* **Splitting barrier for the medium bound:** needs (LG) at the other atoms, which by L.3 needs the medium bound —
  circular (gives only L.5's geometric loss). Replaced by L.9, which controls the medium globally along merges.
* **Stochastic monotonicity / coupling for (HM):** the jump law from a point near $r+1$ charges the neighbourhood of $r$
  through the short gap, so the chain is not monotone in the arc order; replaced by the sign-change argument of L.H.

## 10. Numerics [numerical] (evidence only; `code_L/`, reusing `code_J/qmin.py`, damped Newton on the convex energy)

* `check_L2.py` → `check_L2.txt`: relative margin of L.2 positive on grids of $(t,W)$ for
  $\beta\in\{0.1,0.3,0.5,0.7,0.9,0.97\}$, tending to 0 only as $W\to0$ at $t=0$ (the sharp case).
* Single atom (same file), true gap/$W$ vs $\kappa_\beta$: $\beta=0.3$: $0.741$ ($p=2$), $0.461$ ($p=100$) vs $0.305$; $\beta=0.5$:
  $0.734$, $0.431$ vs $0.25$; $\beta=0.9$: $0.719$, $0.366$ vs $0.077$.
* `stretch_test.py` → `stretch_test.txt` (36 random configurations: $1/m=N\in\{60,120,200,300\}$, 2–10 atoms at random
  positions, adjacent atoms possible, $\beta\in\{0.3,0.5,0.9\}$): merging never decreased an external gap (smallest change
  $+6.7\cdot10^{-7}m$); min medium ratio $1.0004$–$1.039$; residuals $\le2.2\cdot10^{-11}$.
* `med_adversarial.py` → `med_adversarial.txt` (57 runs: $[p,1,1]^k$, $p\le1000$, $k\le64$; $[p,1,1,1]^{32}$; $[P,1,1,2,1,1]^{16}$;
  40 random dyadic atoms up to $4096m$): min unit–unit gap $1.015m$ to $12.25m$ (stretched near heavy atoms); min atom
  gap$/(\kappa_\beta W)$ $1.51$–$9.5$; external gap changes under merging all $\ge0$.
* `adjacent_atoms.py` → `adjacent_atoms.txt` (30 runs: adjacent atoms, e.g. $[1000,2]^{20}$, $[1000,1000,1]^{16}$, 40 adjacent
  dyadic atoms without units, and 60 arbitrary real weights $e^{\pm6}$; $\beta\in\{0.3,0.5,0.9\}$): $\min_r\gamma_r/(\kappa_\beta^2(c_r+c_{r+1}))$
  is $\ge4.97$, $6.96$, $64.4$ respectively (L.10′ predicts $\ge1$), i.e. all ratios are $\ge0.77$; atom–atom gaps are
  $\ge2.5\cdot2\kappa_\beta^2\max(W,W')$.
* `hm_test.py`, `hm_check2.py`–`hm_check4.py` → `hm_*.txt`: (HM) for arbitrary configurations. 3000 random ($n<60$, weights
  $e^{\pm6}$): max increase $+1.3\cdot10^{-11}$, the worst case being $-8\cdot10^{-26}$ with 50 digits; 2000 clustered (widths
  $\ge10^{-2}$, $n<120$): max $+7.5\cdot10^{-11}$, none above $10^{-8}$. Extreme ranges (weights $e^{\pm12}$, cluster widths down to
  $10^{-4}$): double precision is unreliable (apparent violations up to $+0.28$ at $n=173$, not rechecked); for $n\le60$, 18 of
  4000 cases show apparent violations, and all 12 rechecked with 60 digits are negative. Equilibria: strictly monotone.
* `logconvex_check.txt`: second differences of $\log\psi$ on a grid of $(0,1)$ positive for $\beta\in\{0.02,0.3,0.5,0.9,0.98\}$ (L.H1).

## 11. What remains

* **Audit** of L.H (the clopen argument and L.H1–L.H2), L.9 (the constrained path, steps (b), (e), (f)), L.3 and
  L.10. These are the new load-bearing steps.
* **Audit of K.4–K.6** (single-pass), the only unverified inputs of L.11. Within this file, (DG$_{2\kappa_\beta^2}$) itself
  (L.10′) rests only on verified results of the paper.
* Optional: the continuum gap law (Remark 3 in §8); better constants (not pursued, by the owner directive).
