# Blind reconstruction: energy chain, claims A0, B1, B2 (level 1)

Role: blind reconstructor. Level 1: only the hypotheses and the claimed conclusions were given. Problem statement: W001-Q7
(catalog/papers/W001.md). **Phase 1 (sections 0 to 5) was written before any file in `targets/energy-chain/` was opened.**
Scratch numerics (evidence only) were run in /tmp, outside the repository.

**Phase 1 outcome.** A0 and B1 were reconstructed with the constants as claimed. B2 was reconstructed with a better constant:
$\sup_j u_j(t)\le \tfrac34+\sqrt{\tfrac9{16}+c\,t}$ for every $c>c_0:=1.0918$, so the claimed value $1.122$ follows.

## 0. Setting and solution concept

System: $u_0'=f(t)-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), with $f:[0,\infty)\to[0,1]$ measurable and $0\le u_j(0)\le1$.
Write $\|v\|=\sup_j|v_j|$, and use the convention $u_{-1}^2:=f$ (a virtual site with value $\sqrt f\in[0,1]$).

*Solution on $[0,T)$*: each $u_j$ is absolutely continuous, the equations hold a.e. (so $u_j\in C^1$ for $j\ge1$, because
their right-hand sides are continuous), and $u$ is **locally bounded**: $\sup_{j,\ t\le T'}|u_j(t)|<\infty$ for every $T'<T$.
"Unique in $\ell^\infty$" in A0 is understood in this class.

## 1. Claim A0: local theory and positivity

**1.1 Local existence.** Suppose $\|u(t_0)\|\le R_0$. Put $R=R_0+1$ and $\tau=1/(8R^2)$. Let $X$ be the Banach space of
sequences $(v_j)$ with $v_j\in C[t_0,t_0+\tau]$ and $\sup_{j,t}|v_j(t)|<\infty$, with the sup norm. This is
$\ell^\infty(\mathbb N;C)$; it avoids Bochner integration in the non-separable space $\ell^\infty$. Define
$\Phi(v)_j(t)=u_j(t_0)+\int_{t_0}^tF_j(s,v(s))\,ds$, where $F_0=f-v_0v_1$ and $F_j=v_{j-1}^2-v_jv_{j+1}$. On the ball
$\|v\|_X\le R$ we have $|F_j|\le 1+2R^2\le3R^2$, so $\Phi$ maps the ball into itself ($R_0+3R^2\tau\le R$). Also
$|F_j(s,v)-F_j(s,w)|\le 4R\|v-w\|$, so $\Phi$ has Lipschitz constant $4R\tau\le\frac12$. Hence $\Phi$ has a unique fixed
point in the ball, which is a solution. The existence time depends only on $R_0$.

**1.2 Uniqueness among locally bounded solutions.** Let $u,v$ be two solutions with the same data, both bounded by $R$ on
$[0,T']$, and let $w=u-v$ and $m(t)=\sup_{s\le t}\|w(s)\|$. Then $|w_j(t)|\le\int_0^t|F_j(u)-F_j(v)|\le 4R\,t\,m(t)$ for every
$j$, so $m(t)\le 4Rt\,m(t)$, and $m=0$ on $[0,1/(8R)]$. Iterating covers $[0,T']$.

**1.3 Positivity.** For every $j\ge0$, $\big(u_je^{\int_0^tu_{j+1}}\big)'=u_{j-1}^2e^{\int_0^tu_{j+1}}\ge0$ a.e. (for $j=0$ the
factor is $f$). This needs no sign information on $u_{j+1}$. Hence $u_j(t)\ge u_j(0)e^{-\int_0^tu_{j+1}}\ge0$.

**1.4 Continuation.** Concatenating 1.1 and 1.2 gives a maximal locally bounded solution on $[0,T_{\max})$. If
$T_{\max}<\infty$, then $\|u(t)\|$ is unbounded near $T_{\max}$, because otherwise 1.1, started at $T_{\max}-\tau(R_0)/2$,
extends the solution. So an a priori bound $\|u(t)\|\le C(t)$ on $[0,T_{\max})$ gives $T_{\max}=\infty$. Section 3 supplies
$C(t)=1+t$, which completes **A0**; there is no circularity, because section 3 works on $[0,T_{\max})$. On $[0,T']$ with
$\|u\|\le R$, every $u_k$ is Lipschitz with the same constant $K=1+2R^2$.

## 2. Window calculus and a bootstrap lemma

A window is $W=[i,j]$ with $0\le i\le j$. For $u\ge0$:

* (flux) $\frac{d}{dt}\sum_{k=i}^ju_k^2=2u_{i-1}^2u_i-2u_j^2u_{j+1}$, by telescoping $2u_k u_k'=2u_{k-1}^2u_k-2u_k^2u_{k+1}$;
* (mass) $\frac{d}{dt}\sum_{k=i}^ju_k=u_{i-1}^2-u_ju_{j+1}+\frac12\sum_{k=i}^{j-1}(u_k-u_{k+1})^2+\frac12(u_i^2-u_j^2)$,
  using $\sum_{k=i}^{j-1}(u_k^2-u_ku_{k+1})=\frac12\sum(u_k-u_{k+1})^2+\frac12(u_i^2-u_j^2)$.

**Bootstrap lemma.** Let $\{G_W\}$ be window functionals, each a polynomial in finitely many $u_k$ with $k\in W$. Let
$A\in C^1[0,\infty)$. Windows come in finitely many *types* $\tau$: whether $i=0$, and the length, capped at a fixed $N_0$.
For each type, $z_W(t)$ denotes the values of $u$ on a fixed finite pattern of sites around the two ends of $W$. Assume:

1. $G_W(0)\le A(0)$ for all $W$;
2. a.e. $G_W'(t)\le\Gamma_\tau(z_W(t))$, with $\Gamma_\tau$ continuous (any dependence on $f$ is removed by taking the sup over
   $f\in[0,1]$);
3. for each type there are finitely many continuous $h_{\tau,\ell}(z,t)$ of three kinds:
   (a) $G_{W'}-G_W$ for a window $W'$ obtained from $W$ by a type-dependent local change of its ends;
   (b) $G_{W'}-A(t)$ for a local window $W'$;
   (c) $A(t)-G_W$.
   The static inequality must hold:
   $\sup\{\Gamma_\tau(z):h_{\tau,\ell}(z,t)\le0\ \forall\ell\}<A'(t)$ for all $t$, with $\sup\emptyset=-\infty$.

Then $G_W(t)\le A(t)$ for all $W$ and all $t\in[0,T_{\max})$.

*Proof.* Fix $T'<T_{\max}$, $R=\sup_{[0,T']}\|u\|$, the Lipschitz constant $K$, and
$C_1=\max_\tau\max_{[0,R]^m}\Gamma_\tau^+$. **Step 1 (compactness).** There are $\delta,\mu>0$ such that for all $\tau$,
$t\le T'$ and $z\in[0,R]^m$: if $h_{\tau,\ell}(z,t)\le\delta$ for all $\ell$, then $\Gamma_\tau(z)\le A'(t)-\mu$. Otherwise,
take $(z_n,t_n)$ with $h\le1/n$ and $\Gamma_\tau(z_n)>A'(t_n)-1/n$; a limit point violates the static inequality.
**Step 2.** Let $T^*=\sup\{s\le T':G_W\le A\text{ on }[0,s]\ \forall W\}$; by continuity this also holds at $s=T^*$. Suppose
$T^*<T'$. Set $\eta=\delta/2$ and choose $h'>0$ such that $(C_1+\max|A'|)h'<\eta$, and such that moving every coordinate by at
most $Kh'$ and the time by at most $h'$ changes each $h_{\tau,\ell}$ by at most $\delta/2$ (uniform continuity). Take any
$W$ and $t\in[T^*,T^*+h']$.
(a) If $G_W(T^*)<A(T^*)-\eta$, then $G_W(t)\le G_W(T^*)+C_1h'<A(t)$.
(b) Otherwise $W$ is $\eta$-maximal at $T^*$. Then each constraint is at most $\eta$ at $T^*$: kind (a) because
$G_{W'}\le A\le G_W+\eta$, kind (b) trivially, kind (c) by assumption. So each constraint is at most $\delta$ on
$[T^*,T^*+h']$, hence $G_W'\le A'-\mu$ a.e. there, and $G_W(t)\le A(t)$.
So all $G_W\le A$ on $[0,T^*+h']$, which contradicts the definition of $T^*$. $\square$

## 3. Claim B1: $\sup_ju_j(t)\le1+t$

Take $G_{i,j}=\sum_{k=i}^ju_k^2-(j-i)$, that is, every site except one is charged 1. **Invariant:**
$\sum_{k=i}^ju_k(t)^2\le(1+t)^2+(j-i)$ for all $i\le j$.

* Initial data: $G_{i,j}(0)\le(j-i+1)-(j-i)=1$.
* Growth: by the flux identity and $u\ge0$, $G'\le\Gamma:=2a^2b$, where $a^2=u_{i-1}^2$ (or $f\le1$ if $i=0$) and $b=u_i$.
* Constraints: $G_{i-1,j}-G_{i,j}=a^2-1\le0$ (kind (a); for $i=0$ use $f\le1$), and $G_{i,i}-A=b^2-A\le0$ (kind (b)).
* Static inequality with $A_\varepsilon=(1+\varepsilon)^2(1+t)^2$: the constraints give
  $\Gamma\le2\sqrt{A_\varepsilon}<2(1+\varepsilon)\sqrt{A_\varepsilon}=A_\varepsilon'$, and $G(0)\le1\le A_\varepsilon(0)$.

The lemma gives $G_{i,j}\le A_\varepsilon$ for every $\varepsilon>0$. Taking $i=j$ gives $u_j(t)\le1+t$ on $[0,T_{\max})$, so
$T_{\max}=\infty$ by 1.4. This completes A0 and B1.

The charge is chosen to make the static inequality work. A maximal window cannot be extended to the left, so its left
neighbour has $u_{i-1}^2\le1$. The inflow is then at most $2u_i\le2\sqrt A$, which is exactly what $(\sqrt A)'=1$ allows.
The pointwise maximum principle fails here because $\partial F_j/\partial u_{j+1}=-u_j\le0$, so the system is not
cooperative.

## 4. Claim B2: $\sup_ju_j(t)\le\frac34+\sqrt{\frac9{16}+c\,t}$

Let $\psi(u)=u^2-u$ and $\varphi(u)=u^2-\frac32u$, and take
$$G_{i,j}=\sum_{k=i}^j\psi(u_k)-\tfrac12u_j,\qquad A(t)=c\,t .$$
For a single-site window $G_{j,j}=\varphi(u_j)$, so $G\le ct$ gives $u_j\le\frac34+\sqrt{\frac9{16}+ct}$. This is exactly the
form of B2, which forces the linear charge $\lambda=1$ per site and the extra end term $\gamma=\frac12$ within this family.

**4.1 Initial data.** $\psi\le0$ on $[0,1]$ and $-\frac12u_j\le0$, so $G(0)\le0=A(0)$.

**4.2 Derivative.** Use the notation $a=u_{i-1}$ (with $a^2=f$ if $i=0$), $b=u_i$, $p_2=u_{j-2}$, $p=u_{j-1}$, $q=u_j$,
$r=u_{j+1}$, $x=u_{j+2}$. For $i<j$, the flux identity, minus the mass identity, minus $\frac12u_j'$ gives
$$G'=\underbrace{2a^2b-a^2-\tfrac12b^2}_{L}+\underbrace{\tfrac12q^2-qr(2q-\tfrac32)-\tfrac12p^2}_{R}
\underbrace{-\tfrac12\textstyle\sum_{k=i}^{j-1}(u_k-u_{k+1})^2}_{I\le0}.$$
For $i=j$, $G'=(2q-\frac32)(a^2-qr)$. Both formulas were checked symbolically (sympy, window lengths 1, 2, 3, 5).

**4.3 Local constraints for a maximal window.** Each line is "neighbouring window minus $W$", which must be $\le0$.

| name | neighbouring window | condition | consequence |
|---|---|---|---|
| E1L ($i\ge1$) | $[i-1,j]$ | $\psi(a)\le0$ | $a\in[0,1]$ (for $i=0$: $f\le1$) |
| E1R | $[i,j+1]$ | $\varphi(r)+\frac q2\le0$ | $q\le\frac98$, $r\le\frac32$, $r\ge\frac q3$ (roots have product $\frac q2$, larger root $\le\frac32$) |
| E2R | $[i,j+2]$ | $\psi(r)+\varphi(x)+\frac q2\le0$ | $\psi(r)\le\frac9{16}$, so $r\le\rho_0:=\frac{2+\sqrt{13}}4<1.4014$ |
| S1L ($i<j$) | $[i+1,j]$ | $\psi(b)\ge0$ | $b=0$ or $b\ge1$ |
| S1R ($i<j$) | $[i,j-1]$ | $\varphi(q)+\frac p2\ge0$ | $p\ge P_0(q):=3q-2q^2$ |
| S2R ($i\le j-2$) | $[i,j-2]$ | $\varphi(q)+\psi(p)+\frac{p_2}2\ge0$ | $p_2\ge P_0+2p-2p^2$ |
| level | $W$ itself | $G_W\ge A(t)\ge0$ | used only for length 1 |

**4.4 Static bounds** (the sup of the growth bound $\Gamma$ over configurations satisfying the constraints). Below,
$\mathcal A(q)=q(\frac32-2q)$, which increases on $[0,\frac38]$ to its maximum $\frac9{32}$;
$\mathcal B(q)=P_0(P_0-q)=2q^2(3-2q)(1-q)$, which increases on $[0,0.578]$ because $\mathcal B'=2q(6-15q+8q^2)$; and
$\mathcal C(q)=2[P_0(1-P_0)]^2$, which is unimodal in $q$ because $P_0$ increases on $[0,\frac34]$.

* **(a) Left end.** $L=a^2(2b-1)-\frac12b^2$ with $a^2\in[0,1]$. If $b\ge\frac12$, then $L\le 1-\frac12(b-2)^2\le1$; if
  $b<\frac12$, then $L\le0$. So $L\le1$, with equality at $a=1$, $b=2$. No interior term is used.
* **(b) Length 1.** The level condition gives $\varphi(q)\ge0$, so $q=0$ or $q\ge\frac32$. E1R gives $q\le\frac98$. Hence
  $q=0$ and $\Gamma=-\frac32a^2\le0$.
* **(c) Length 2** (here $p=b$). $G'=a^2(2p-1)+pq-\frac32p^2+qr(\frac32-2q)$. By S1L, $p=0$ or $p\ge1$.
  * If $p\ge1$, the first three terms are at most $\frac{(2+q)^2}6-1$. If $p=0$, they equal $-a^2\le0$.
  * For $q\ge\frac34$ the $r$-term is $\le0$, so $\Gamma\le\frac{241}{384}<0.628$.
  * For $q<\frac34$, $\Gamma\le\frac{25}{96}+\rho_0\frac9{32}<0.655$.
* **(d) Length $\ge3$.** Here $j-2\ge i$, so $I\le-\frac12(p_2-p)^2-\frac12(p-q)^2$ and $G'\le L+\hat R$, where
  $\hat R=pq-p^2-\frac12(p_2-p)^2+qr(\frac32-2q)$. If $j-2=i$, then $p_2=b$, but $L$ uses no interior term, so nothing is
  counted twice. **Claim: $\hat R\le0.0918$.** The proof splits by the value of $q$.
  * **(d1) $q\ge\frac34$.** The $r$-term is $\le0$.
    * If $q\le1$, then $P_0=q(3-2q)\ge q$, so $p(q-p)\le0$.
    * If $1<q\le\frac98$, then $P_0\ge q/2$ gives $pq-p^2\le P_0(q-P_0)=2q^2(3-2q)(q-1)$, and $r\ge q/3$ makes the
      $r$-term at most $-\frac{q^2}3(2q-\frac32)$. The sum is at most $-q^2\,[4q^2-\frac{28}3q+\frac{11}2]<0$, because the
      discriminant $\frac{784}9-88$ is negative.
    * So $\hat R\le0$.
  * **(d2) $\frac3{10}\le q<\frac34$.** Using S1R only, $\hat R\le\rho_0\mathcal A(q)-\mathcal B(q)$.
    * On $[0.3,0.4]$ this is at most $\rho_0\frac9{32}-\mathcal B(0.3)=0.39414-0.3024=0.09174$.
    * On $[0.4,0.75]$, $\mathcal B\ge\min(\mathcal B(0.4),\mathcal B(0.75))=0.421875>\rho_0\frac9{32}$, so $\hat R<0$.
  * **(d3) $0\le q\le\frac3{10}$** (uses S2R). Let $\theta=2P_0(1-P_0)\in[0,\frac12]$ and $g(p)=P_0+p-2p^2$, so S2R reads
    $p_2-p\ge g(p)$.
    * Since $-\frac12D^2\le-\theta D+\frac12\theta^2$ for every $D$, and $\theta\ge0$, we get for $p\ge P_0$:
      $pq-p^2-\frac12(p_2-p)^2\le Q(p):=-(1-2\theta)p^2+(q-\theta)p-\theta P_0+\frac12\theta^2$.
    * On $(0,0.3]$ we have $q\le\theta$, because $\theta/q=2(3-2q)(1-q)(1-2q)$ decreases to $1.344$ at $q=0.3$. So $Q$ is
      non-increasing on $p\ge0$, and $Q(p)\le Q(P_0)=qP_0-P_0^2-\frac12\theta^2=-\mathcal B-\mathcal C$.
    * Hence $\hat R\le\rho_0\mathcal A-\mathcal B-\mathcal C$. Partition $[0,0.3]$ at
      $0,.02,.04,.06,.08,.1,.125,.15,.2,.25,.3$ and bound each piece by
      $\rho_0\mathcal A(q_2)-\mathcal B(q_1)-\min(\mathcal C(q_1),\mathcal C(q_2))$. The ten values are 0.0409, 0.0711,
      0.0858, 0.0899, 0.0871, 0.0873, 0.0753, 0.0889, 0.0741, 0.0627 (computed with mpmath at 30 digits).
  * So $\hat R\le0.0918$.
* **(e) Windows with $i=0$.** Only $a^2=f\in[0,1]$ enters, and (a)–(d) used only $a^2\le1$.

So the static sup is at most $c_0:=1+0.0918=1.0918$ for length $\ge3$, at most $0.66$ for length 2, and $\le0$ for length 1.

**4.5 Conclusion.** For every $c>c_0$, the lemma with $A=ct$ gives $G_{i,j}(t)\le ct$. Letting $c\downarrow c_0$ and taking
$i=j$ gives $\varphi(u_j(t))\le c_0t$, that is,
$$\sup_ju_j(t)\le\tfrac34+\sqrt{\tfrac9{16}+1.0918\,t},$$
which implies B2 with $1.122$.

**Numerical remarks** (evidence only, not used in the proof):
* Multi-start optimisation of the static problem for long windows gave these sups of $\hat R$:
  * with only S1R and E1R: 0.158;
  * adding E2R: 0.141, which gives $c\approx1.141>1.122$, so S2R or an equivalent is needed to reach $1.122$ here;
  * with constraints up to S2R and E2R: 0.0544;
  * with S1R–S3R and E1R–E3R: 0.0116.
* Since $L=1$ is attained, this functional cannot give $c<1$.
* Chain simulations used $N=300$, a ghost site $u_{N+1}=u_N$, $t\le40$, and 20 combinations of data and forcing. The maximum
  of $u$ was $1.4007$ (with $f\equiv1$ and $u(0)=0$), and both window invariants held on the time grid.

## 5. Phase 1 summary

| claim | reconstructed? | constant |
|---|---|---|
| A0 | yes: Picard in $\ell^\infty(\mathbb N;C)$, Gronwall, integrating factor, continuation plus B1 | — |
| B1 | yes: window invariant $\sum_i^ju_k^2\le(1+t)^2+(j-i)$ | $1+t$, as claimed |
| B2 | yes: window invariant $\sum_i^j(u_k^2-u_k)-\frac12u_j\le c_0t$ | $c_0=1.0918<1.122$ |

Hypotheses used:
* $f\le1$ bounds the source inflow;
* $f\ge0$ and $u_j(0)\ge0$ give positivity;
* $u_j(0)\le1$ gives the initial window bounds;
* measurability of $f$ is used only in the integral equation.

## 6. Phase 2: comparison with `constructor_A.md` (A0) and `constructor_B.md` (B1, B2)

These two files were opened only after sections 0–5 had been written. The verdicts below are at level 1. ROLES.md asks for
them to be appended to `AUDIT.md`; this task allowed writing only this file, so the coordinator should copy them over.

**A0: constructor A, Theorem 1, Steps 1–5. Verdict: VALID.**
* Step 1 is Picard iteration on $C([0,\tau];\ell^\infty)$ with $\tau=1/(9R)$, $|F_j|\le9R^2$, contraction constant $8/9$,
  and restarting. All bounds were re-checked. It matches my 1.1: in both, componentwise integrals with Lipschitz constants
  uniform in $j$ give norm continuity.
* One wording point. The uniqueness step says "Gronwall with the same Lipschitz constant". It should use the bound of the
  larger of the two solutions, or note that any solution is norm-continuous and so lies in the ball on a short interval.
  This does not affect the argument.
* Step 2 (positivity) is the same as my 1.3.
* Steps 3–5 give the a priori bound by a different route from mine.
  * The weighted-energy identity (1.2) was re-derived.
  * $E_j'\le2\sqrt Y+2\kappa\sqrt YE_j$ uses $\Pi\ge0$ and $fu_0\le\sqrt Y$.
  * The Riccati comparison with $z'=1+\kappa z^2$ is correct. The strict gap $z_0>\sqrt{Y(0)}$ is preserved uniformly in
    $j$, because $e^{2\kappa\int z}\ge1$ multiplies a negative quantity.
  * $T_z\to\infty$ as $\kappa\to0$, so $T^*=\infty$.
  * The constant $3(1+t)\tan(1.14506)=6.6156(1+t)$ was re-checked.
* My a priori bound is the $1+t$ of B1 instead; either suffices for A0.

**B1: constructor B, Theorem B1. Verdict: VALID.**
* B's $1+\mathcal S$, with $\mathcal S=\sup\sum_i^j(u_k^2-1)$, equals my $\sup_W[\sum_i^ju_k^2-(j-i)]$. So the invariant
  $\sqrt{1+\mathcal S}\le1+t$ is the same as mine.
* B's bootstrap uses the Dini derivative with Lemma D instead of my $T^*$ argument. I checked:
  * Lemma D: the $\tau$-sup argument, and that (a) gives upper semicontinuity from the right;
  * the choice of a near-maximal window at $t+h$ with $\eta=h^2$, and the Lipschitz transfer back to $[t,t+h]$;
  * the step with $g_\varepsilon=\sqrt{\varepsilon+1+\mathcal S}$.
* Agreement with my section 3 is complete.

**B2: constructor B, Theorem B2. Verdict: VALID, with $c_*=1.1218706\le1.122$.**
* **Functional.** B uses $\Psi_{i,j}=\sum_i^j\psi(u_k)-\frac12u_{j+1}$, which corrects at the first site outside the window.
  I used $\sum_i^j\psi(u_k)-\frac12u_j$, which corrects at the last site inside. Both lead to $M^2-\frac32M\le ct$.
* **3.2 (production identity).** Re-derived, and checked symbolically for window lengths 1, 2 and 4. $L$ is the same as
  mine. B's $R=z(B-2B^2+\frac w2)$ has the $\pm\frac12B^2$ terms cancelling, so no interior terms are needed. This is simpler
  than my right-end analysis.
* **3.3 (approximate maximality).**
  * (i) and (iii) come from comparing with one neighbouring window.
  * (ii) compares with all windows $[i,j+m]$. The recursion $Q_{m+1}\ge2Q_m^2-Q_m$ shows that $Q_m>1$ would make $Q_m$ grow
    geometrically, which contradicts $\|u\|\le R$. So $Q_1,Q_2\le1$. Checked.
* **3.4 (end bounds).**
  * $L\le1$.
  * $R\le-z^2+\frac12zw(z)$, whose maximum is $C_R=0.1218706108$ at $z=0.3406032$ (my 30-digit computation).
  * Single-site windows: the pieces are $0.6007$ and $0.8007$, and otherwise $L\le1$. Checked.
* **3.5.** The compactness and relaxation step is the same as Step 1 of my lemma, and Lemma D applies. The bounds on $M$ and
  $\mathcal S$ follow.
* **Comparison.** My independent reconstruction proves the same statement with a different end correction and a better
  constant, $1.0918$. The two are consistent. Both have left-end bound exactly 1, attained at $x=1$, $A=2$, so neither
  functional can give $c<1$.

| claim | written proof | verdict (level 1) | remarks |
|---|---|---|---|
| A0 | constructor_A §1 | **VALID** | one wording fix in the uniqueness step; my reconstruction agrees |
| B1 | constructor_B §2 | **VALID** | same invariant as mine |
| B2 | constructor_B §3 | **VALID** | $c_*=1.12187\le1.122$ re-verified; my reconstruction gives $1.0918$ by a different end correction |
