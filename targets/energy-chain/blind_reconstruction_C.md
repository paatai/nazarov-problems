# Blind reconstruction C — forced dyadic chain (W001-Q7), level 1

- Role: blind reconstructor C. **Level 1**: I had only the original hypotheses and the claimed conclusions (C2), (C3), (C4).
- Read before Phase 1 was written: `targets/ROLES.md` and the block W001-Q7 of `catalog/papers/W001.md`. I opened no file in
  `targets/energy-chain/` before this Phase 1 text was complete.
- Phase 1 outcome (before any comparison):
  - (C2) **[proved]**, in fact with the sharper bound $u_k\le 2^{-1/2}+\sqrt{(e/2)(k+5/3)}$ for $k\ge1$.
  - (C3) **[proved]**, with exactly the rate $e^{-ct}$. The pointwise corollary needs a margin, $j\le(1-\delta)ct/\ln2$.
  - (C4) **[proved]**, for any common forcing $f$, constant or not.

## 0. Setting and a priori growth

**Hypotheses (H).**
- $f:[0,\infty)\to[0,1]$ is measurable.
- Each $u_j:[0,\infty)\to[0,\infty)$ ($j\ge0$) is absolutely continuous, with $0\le u_j(0)\le1$.
- Almost everywhere, $u_0'=f-u_0u_1$ and $u_j'=u_{j-1}^2-u_ju_{j+1}$ for $j\ge1$.
- Global existence and positivity are assumed, as allowed. **No bound uniform in $j$ is assumed**; Lemma 0 supplies the growth
  control that is needed.

Convention: put $u_{-1}^2:=f$. Then $u_j'=u_{j-1}^2-u_ju_{j+1}$ for all $j\ge0$.

**Lemma 0 [proved].** For every $\theta\in(0,1)$ and every $t\ge0$,
$$\sum_{j\ge0}\theta^ju_j(t)^2\le\frac1{1-\theta}+2t+t^2 .$$
In particular $u_0(t)\le1+t$, and $u_j(t)^2\le e\,(j+1+2t+t^2)$ for $j\ge1$.

*Proof.* Let $F_N=\sum_{j=0}^N\theta^ju_j^2$ (a finite sum). Almost everywhere,
$$F_N'=2fu_0-2(1-\theta)\sum_{i=0}^{N-1}\theta^iu_i^2u_{i+1}-2\theta^Nu_N^2u_{N+1}\le2fu_0\le2u_0 ,$$
because all $u_i\ge0$. Since $u_0'\le f\le1$, we have $u_0\le1+t$. Hence $F_N(t)\le F_N(0)+2t+t^2\le\frac1{1-\theta}+2t+t^2$,
uniformly in $N$; let $N\to\infty$. For $j\ge1$ take $\theta=j/(j+1)$, so that $\theta^{-j}=(1+1/j)^j<e$. $\square$

**Consequence (used throughout).** On $[0,T]$:
- $u_j\le C_T\sqrt{j+1}$ and $|u_j'|\le u_{j-1}^2+u_ju_{j+1}\le C_T'(j+1)$.
- Hence, for any weights $\theta^j$ with $\theta<1$ (including $2^{-j}$), every series below converges absolutely and uniformly on $[0,T]$.
  Its terms are polynomials of degree at most 3 in the $u$'s, or such polynomials times $u'$.
- Reindexing is therefore free, and $t\mapsto\sum\theta^j\varphi(u_j(t))$ ($\varphi$ a polynomial) is absolutely continuous, with
  derivative $\sum\theta^j\varphi'(u_j)u_j'$ a.e. To see this, integrate the finite sums and pass to the limit by dominated
  convergence.

## 1. Master identity for boundary-anchored weighted energies

Fix an anchor $a\ge0$ and $\theta\in(0,1)$. Put $p_j=u_j-a$ and $G=G_{\theta,a}=\frac12\sum_{j\ge0}\theta^jp_j^2$. Expanding
$u_{j-1}^2-u_ju_{j+1}=(a+p_{j-1})^2-(a+p_j)(a+p_{j+1})$ gives
$$p_j'=2ap_{j-1}+p_{j-1}^2-ap_j-ap_{j+1}-p_jp_{j+1}\ (j\ge1),\qquad p_0'=(f-a^2)-ap_0-ap_1-p_0p_1 .$$
Multiply by $\theta^jp_j$, sum, and shift the index in the terms containing $p_{j-1}$. This gives

$$\textbf{(M)}\qquad G'=p_0(f-a^2)+a\sum_{i\ge0}\theta^i\big[(2\theta-1)p_ip_{i+1}-p_i^2\big]-(1-\theta)\sum_{i\ge0}\theta^ip_i^2p_{i+1}.$$

**Positivity step.** Since $u_{i+1}\ge0$, we have $-p_{i+1}=a-u_{i+1}\le a$. So the cubic sum is at most $a(1-\theta)\sum\theta^ip_i^2$,
and

$$\textbf{(M$'$)}\qquad G'\le p_0(f-a^2)-a\,q_\theta(p),\qquad q_\theta(p):=\sum_{i\ge0}\theta^i\big[\theta p_i^2-(2\theta-1)p_ip_{i+1}\big].$$

**(Q) Quadratic-form identity.** If $\sum\theta^jp_j^2<\infty$, then
$$q_\theta(p)=\tfrac12p_0^2+\tfrac{1-\theta}2\sum_{j\ge1}\theta^{j-1}p_j^2+\big(\theta-\tfrac12\big)\sum_{i\ge0}\theta^i(p_{i+1}-p_i)^2 .$$
*Proof:* compare coefficients on the two sides:
- $p_0^2$: $\theta$ on both sides;
- $p_j^2$ ($j\ge1$): $\theta^{j+1}=\theta^{j-1}\big[\frac{1-\theta}2+(\theta-\frac12)(1+\theta)\big]$;
- $p_ip_{i+1}$: $-(2\theta-1)\theta^i$ on both sides.

## 2. Claim (C4) — contraction in $\ell^2(2^{-j})$ [proved]

Let $u,v$ be two solutions under (H) with the **same** forcing $f$. Put $w=u-v$ and $s=u+v\ge0$. Using
$u_ju_{j+1}-v_jv_{j+1}=\frac12s_{j+1}w_j+\frac12s_jw_{j+1}$:
$$w_j'=s_{j-1}w_{j-1}-\tfrac12s_{j+1}w_j-\tfrac12s_jw_{j+1}\ (j\ge1),\qquad w_0'=-\tfrac12s_1w_0-\tfrac12s_0w_1 .$$
The forcing cancels at $j=0$. For $D=\sum_j2^{-j}w_j^2$, after reindexing, the mixed terms carry the coefficient
$2\cdot2^{-(i+1)}-2^{-i}=0$, which leaves
$$D'=-\sum_{i\ge0}2^{-i}\,(u_{i+1}+v_{i+1})\,(u_i-v_i)^2\ \le 0 .$$
So $D$ is non-increasing. This proves (C4), and more generally for any common measurable forcing.

A by-product: nonnegative solutions are unique, because $D(0)=0$ forces $D\equiv0$.

## 3. Claim (C3) — constant forcing $f\equiv c^2$, $0<c\le1$ [proved]

**(a) Decay at rate $e^{-ct}$.** The constant $v\equiv c$ is a solution. Section 2 with this $v$ gives, for
$E(t)=\sum_k2^{-k}(u_k(t)-c)^2$,
$$E'=-\sum_{i\ge0}2^{-i}(u_{i+1}+c)(u_i-c)^2\le-cE ,\qquad\text{so}\qquad E(t)\le e^{-ct}E(0).$$
This is exactly the claimed inequality. Equivalently, it is (M) with $\theta=\frac12$, $a=c$, $f=c^2$.

**(b) Pointwise corollary.** Since $E(0)\le2\max(c,1-c)^2\le2$,
$$|u_j(t)-c|\le\sqrt2\,\max(c,1-c)\,\exp\!\big(-\tfrac12(ct-j\ln2)\big).$$
- For each fixed $j$, $u_j(t)\to c$ at rate at least $c/2$.
- Uniformly over $j\le(1-\delta)ct/\ln2$, the error is at most $\sqrt2e^{-\delta ct/2}$.
- Precision note: at $j\approx ct/\ln2$ the bound is only $O(1)$. "Exponentially fast at sites $j<ct/\ln2$" is correct only with
  such a margin.

**(c) $\ell^2$ data give bounded solutions.** Take $\theta\in[\frac12,1)$, $a=c$, $f=c^2$; the boundary term in (M$'$) vanishes.
By (Q), and because $\frac12\ge\frac{1-\theta}{2\theta}$ and $\theta-\frac12\ge0$,
$$G_\theta'\le-c\,q_\theta(p)\le-\tfrac{c(1-\theta)}{2\theta}\sum_{j\ge0}\theta^jp_j^2=-\tfrac{c(1-\theta)}{\theta}G_\theta\le0 .$$
Hence $\sum\theta^j(u_j(t)-c)^2\le\sum\theta^j(u_j(0)-c)^2\le\|u(0)-c\|_{\ell^2}^2$. Letting $\theta\uparrow1$ (monotone
convergence) gives $\|u(t)-c\|_{\ell^2}\le\|u(0)-c\|_{\ell^2}$ for all $t$. Therefore
$\sup_{j,t}u_j(t)\le c+\|u(0)-c\|_{\ell^2}$.

The case $\theta=\frac12$ recovers (a), and $\theta=\frac12$ gives the best rate in this family.

## 4. Claim (C2) — $u_k(t)\le1+1.2\sqrt{k+5}$ for every forcing $0\le f\le1$ [proved]

Fix $a\in(0,1]$ and $\theta\in(\frac12,1)$. Combine (M$'$) and (Q), and use
$\sum_{j\ge1}\theta^{j-1}p_j^2=\theta^{-1}(2G-p_0^2)$. Dropping the gradient term, which is $\le0$, gives
$$G'\le\Big[p_0(f-a^2)-\tfrac{a(2\theta-1)}{2\theta}p_0^2\Big]-\lambda G,\qquad\lambda=\tfrac{a(1-\theta)}{\theta}.$$

**Boundary term.** For $f\in[0,1]$ and $p_0=u_0-a\ge-a$, the bracket is at most
$$B(a,\theta)=\max\Big\{\tfrac{(1-a^2)^2\theta}{2a(2\theta-1)},\ \tfrac{a^3}{2\theta}\Big\}.$$
Write $c_\theta=\frac{a(2\theta-1)}{2\theta}$.
- *Case $f\ge a^2$.* The vertex $p_0=(f-a^2)/(2c_\theta)\ge0$ is admissible, and the value $(f-a^2)^2/(4c_\theta)$ is largest at $f=1$.
- *Case $f<a^2$.* Put $d=a^2-f$ and $y=-p_0\le a$. Then $\sup_{y\le a}(yd-c_\theta y^2)$ is increasing in $d$. At $d=a^2$ the vertex
  $a\theta/(2\theta-1)$ exceeds $a$, so the supremum there is $a^3-c_\theta a^2=a^3/(2\theta)$.

**Uniform-in-time bound.** We now have $G'\le B-\lambda G$ a.e., so $(e^{\lambda t}(G-B/\lambda))'\le0$ and
$G(t)\le\max\{G(0),B/\lambda\}$ for all $t\ge0$. Here:
- $G(0)\le\frac{\max(a,1-a)^2}{2(1-\theta)}$, since $u_j(0)\in[0,1]$;
- $B/\lambda=\max\big\{\frac{(1-a^2)^2\theta^2}{2a^2(2\theta-1)(1-\theta)},\frac{a^2}{2(1-\theta)}\big\}$.

Since $\theta^k(u_k-a)^2\le2G$, for all $t\ge0$, $k\ge0$, $a\in(0,1]$ and $\theta\in(\frac12,1)$:
$$(u_k(t)-a)^2\le\frac{\theta^{-k}}{1-\theta}\max\Big\{\max(a,1-a)^2,\ \frac{(1-a^2)^2\theta^2}{a^2(2\theta-1)}\Big\}.$$

**Choice $a=2^{-1/2}$.** Then $\max(a,1-a)^2=\frac{(1-a^2)^2}{a^2}=\frac12$. Since $\theta^2\ge2\theta-1$, this gives
$$(u_k(t)-2^{-1/2})^2\le\Phi_k(\theta):=\frac{\theta^{2-k}}{2(1-\theta)(2\theta-1)}\qquad(\text{all }t\ge0,\ k\ge0,\ \theta\in(\tfrac12,1)).$$
- $k=0$, $\theta=\frac23$: $\Phi_0=2$, so $u_0\le2^{-1/2}+\sqrt2<2.122<1+1.2\sqrt5$.
- $k\ge1$, $\theta=\frac{k+1}{k+2}$ (write $n=k+2\ge3$). Using $(n/(n-1))^{n-1}<e$,
  $$\Phi_k=\Big(\tfrac n{n-1}\Big)^{n-4}\frac{n^2}{2(n-2)}<\frac{e\,(n-1)^3}{2n(n-2)}\le\frac e2\Big(n-\frac13\Big)=\frac e2\Big(k+\frac53\Big).$$
  The middle inequality holds because $\frac{(n-1)^3}{n(n-2)}=n-1+\frac{n-1}{n(n-2)}$ and
  $\frac{n-1}{n(n-2)}\le\frac23\iff(2n-1)(n-3)\ge0$.

Hence, for every forcing and all $t\ge0$,
$$u_k(t)\le2^{-1/2}+\sqrt{\tfrac e2\,(k+\tfrac53)}\le1+1.2\sqrt{k+5}\qquad(k\ge1),$$
because $e/2<1.44$, $5/3<5$ and $2^{-1/2}<1$. This proves (C2).
- The consequence "bound 100 at every $k\le6800$" holds: $1+1.2\sqrt{k+5}\le100$ exactly for $k\le6801$.
- The sharper bound gives $u_k\le100$ for every $k\le7252$.
- The method's asymptotic constant is $\sqrt{e/2}\approx1.166$.

## 5. Limits of the method (the open question is untouched)

- The weighted energy controls only $\theta^k(u_k-a)^2$. A bound uniform in $k$ would need $\theta\to1$. But then the boundary
  injection, of order $B/\lambda\sim1/(1-\theta)$, and the initial weighted energy $\sim1/(1-\theta)$ both blow up.
  So these functionals give $\sqrt k$ growth and nothing better. Nazarov's question, a $k$-independent bound such as 100, is **not**
  settled by (C2).
- For $f\equiv c^2$, (C3)(c) gives a $k$-independent bound only for $\ell^2$ perturbations of the equilibrium. General data in
  $[0,1]^{\mathbb N}$ are not covered.

## 6. Sanity checks (evidence only, not proof)

Scratch scripts were run in `/tmp` and are not saved in the repository, since this task allows writing only this file.
- Symbolic (sympy) check on truncations $j\le6$, with the exact site-$N$ remainder:
  - (M) holds with remainder $-\theta^Np_N(u_Nu_{N+1}-a^2)$;
  - (Q) holds;
  - the two-solution identity of Section 2 holds with remainder $-2^{-N}w_N(u_Nu_{N+1}-v_Nv_{N+1})$;
  - the $\theta=\frac12$ identity of Section 3(a) holds.
  - All remainders tend to $0$ by Lemma 0.
- Brute-force maximisation over $(f,p_0)$ agrees with $B(a,\theta)$ (400 random pairs $(a,\theta)$, relative excess $\le2\times10^{-16}$).
- Constant check: $2^{-1/2}+\sqrt{\min_\theta\Phi_k(\theta)}\le1+1.2\sqrt{k+5}$ for all $k\le2000$ and for 400 values up to $10^7$,
  and $\Phi_k\big(\frac{k+1}{k+2}\big)<\frac e2(k+\frac53)$ for all $k$ tested.
- Simulation: 500 sites with an outflow closure, RK45 with rtol $10^{-9}$.
  - Scenarios: $f\equiv1$ with $u(0)\equiv0$ or $\equiv1$; random bang-bang $f$; periodic bang-bang $f$.
  - Observed $\sup u\approx1.4007$, consistent with the catalogue's numerics.
  - $u_k-$bound$_k\le-0.99$ throughout.
  - $G_{\theta,2^{-1/2}}(t)\le\max\{G(0),B/\lambda\}$ throughout, for $\theta\in\{0.6,0.9,0.99\}$.
  - $e^{ct}E(t)$ was non-increasing for $c\in\{0.3,1\}$, and $D$ was non-increasing under a common time-dependent forcing.
