# Constructor B — packing-cantor-sums (P058-Q4), missing-lemma attack

Mechanism: scale-averaged (energy) form of the problem, turned into Birkhoff sums of one fixed function along the rotation
orbit; then Diophantine (badly approximable) control of those sums. Notation and Lemmas 4.1, 6.1, 6.2 are those of
`constructor_A.md` (read on purpose: this is a missing-lemma attack). Tags as in `targets/ROLES.md`.

## 0. Summary (status at end of file, §7)

- **§2 Theorem B1 [proved].** For every pair $(a,b)$ with $s<1$ and every $\lambda>0$, the $\delta$-truncated $s$-energy of
  $\nu^\lambda=\mu_a*(\mu_b\circ S_\lambda^{-1})$ is bounded by $O(\log 1/\delta)$ plus a **Birkhoff sum, along the rotation
  orbit $x_0+j\alpha$ ($x_0=\log\lambda/\ell_b$), of one fixed lower semicontinuous function $\phi\in L^1(\mathbb T)$** with an
  exact formula for $\int\phi$. So ML-E (hence ML, hence $P^s>0$) holds as soon as
  $\liminf_N\frac1N\sum_{j<N}\phi(x_0+j\alpha)<\infty$.
- **Corollary B1' [proved].** For every $a,b$ with $s<1$ and irrational $\theta$, and for Lebesgue-a.e. $\lambda$, the
  logarithmic energy bound ML-E holds for $\nu^\lambda$ with a constant independent of $\lambda$ in compact sets (Birkhoff's
  theorem). This re-proves, in a sharper "energy" form, the Peres–Simon–Solomyak a.e.-$\lambda$ statement for this family.
- **§3 Proposition B2 [proved].** $\phi$ is, up to constants, the Riesz $s$-potential of the **direction measure** $\kappa$:
  the law of $\frac1{\ell_b}\log\frac{x-x'}{y'-y}$ (mod 1) for independent points $(x,y)$, $(x',y')$ of the two off-diagonal
  first-level pieces of $C_a\times C_b$. $\phi=+\infty$ on a dense subset of $\operatorname{supp}\kappa$ (all exact
  corner coincidences), so $\phi$ is not Riemann integrable and unique ergodicity alone cannot reach $x_0=0$.
- **§4 Theorem B3 [proved].** If $\alpha=\ell_a/\ell_b$ is badly approximable, the coarse-scale part of the Birkhoff sum is
  $O(N)$ **uniformly in the starting point**: all spike contributions at relative depth $\le\log_{1/a}N$ are controlled.
  Hence (Proposition B4) for badly approximable $\alpha$: **ML-E $\iff$ LL**, where LL is the statement that the
  fine-scale potentials of $\kappa$ at the first $N$ orbit points (scales $<1/N$) sum to $O(N)$ along a subsequence. These
  are exactly the near-coincidences whose relative precision is better than $1/N$ ("long-lived relations").
- **§5 [proved] + [conditional on Baker–Wüstholz].** The two-term (main corner) part of LL holds for every badly
  approximable $\alpha$ (liminf) and, for algebraic data, with an effective lifetime bound $O(\log j)$. The general LL is
  reduced to a weighted closest-approach sum over "heavy points" of $\kappa$ (sparse signed-digit relations).
- **Not proved:** positivity for any explicit pair, or for a Diophantine class. Main gap: LL (multi-term relations).

---

## 1. Setting and notation (from `constructor_A.md`)

$0<a,b<\tfrac12$, $d_a=\log2/\ell_a$, $d_b=\log2/\ell_b$, $\ell_a=\log(1/a)$, $\ell_b=\log(1/b)$, $s=d_a+d_b<1$,
$\alpha:=\ell_a/\ell_b=1/\theta$. $A=(1-a)\sum_j\varepsilon_ja^j$, $B=(1-b)\sum_k\varepsilon'_kb^k$ with i.i.d. digits
$P(\varepsilon=\pm1)=\tfrac14$, $P(\varepsilon=0)=\tfrac12$; $C_{\nu^\lambda}(r)=P(|A+\lambda B|\le r)$ (A, (1.1)).
$E_\lambda(r)=r^{-s}C_{\nu^\lambda}(r)$, $E=E_1$. $A_1,B_1$ are independent copies of $A,B$;
$$\tilde X=(1-a)+aA_1\in[1-2a,1],\quad \tilde Y=(1-b)-bB_1\in[1-2b,1],\quad D_\mu:=\tilde X-\mu\tilde Y,$$
$\Gamma(\mu,\rho)=P(|D_\mu|\le\rho)$, $g(\mu,\rho)=\rho^{-s}\Gamma(\mu,\rho)$, $\lambda_{jk}=b^k/a^j=e^{\ell_b(j\alpha-k)}$.

**Lemma 1.1 (A's Lemma 6.1, for general $\lambda$) [proved].** For $\lambda>0$ and $r\in(0,\tfrac12]$,
$$E_\lambda(r)=R_\lambda(r)+\frac{\lambda^{-d_b}}8\sum_{j\ge0:\,a^j\ge2r}\ \sum_{k\ge0}(\lambda\lambda_{jk})^{d_b}\,
g(\lambda\lambda_{jk},r/a^j),\qquad 0\le R_\lambda(r)\le\lambda^{-d_b}C_R,\quad C_R=\tfrac{2}{(1-2a)(1-2b)}+\tfrac{3}{1-2b}.$$

*Proof.* As in A's Lemma 6.1, with $B$ replaced by $\lambda B$. On $\{J=j,K=k,\varepsilon_J=-\varepsilon'_K\}$ (probability
$2^{-j-k-3}$ for the two sign choices together) one has $|A+\lambda B|=a^j|\tilde X-\lambda\lambda_{jk}\tilde Y|$ with
$(A_1,B_1)$ independent of the event; and $2^{-j-k}a^{-js}=\lambda_{jk}^{d_b}=\lambda^{-d_b}(\lambda\lambda_{jk})^{d_b}$.
Same signs: $|A+\lambda B|\ge(1-2a)a^J+\lambda(1-2b)b^K$, so by (F2) of A this part is at most
$\tfrac12(r/(1-2a))^{d_a}(r/(\lambda(1-2b)))^{d_b}\le\lambda^{-d_b}r^s/(2(1-2a)(1-2b))$ ((F2) holds for all $t>0$).
Opposite signs with $a^j<2r$: then $|\lambda B|<3r$, giving at most
$\tfrac12(2r)^{d_a}(3r/(\lambda(1-2b)))^{d_b}\le3\lambda^{-d_b}r^s/(1-2b)$. ∎

## 2. Energy identity and reduction to Birkhoff sums

**Definitions.** For $\mu>0$ and $\epsilon\ge0$ put
$$\Phi(\mu):=\mathbb E\,|D_\mu|^{-s}\in(0,\infty],\qquad \Phi_\epsilon(\mu):=\mathbb E\max(|D_\mu|,\epsilon)^{-s}.$$
$\Phi(\mu)$ is the mutual $s$-energy of the projections $\Pi_\mu$ of the two off-diagonal first-level pieces of $E$ (A §6.1).
Let $F(y):=e^{d_b\ell_by}\Phi(e^{\ell_by})$ ($y\in\mathbb R$) and define the 1-periodic function
$$\phi(x):=\sum_{m\in\mathbb Z}F(x+m)\in(0,\infty],\qquad\text{and likewise }\phi_\epsilon\text{ from }\Phi_\epsilon .$$

**Lemma 2.1 [proved].** (a) $\int_0^{1/2}g(\mu,\rho)\frac{d\rho}\rho\le\frac1s\Phi(\mu)$ and
$\int_\epsilon^{1/2}g(\mu,\rho)\frac{d\rho}\rho\le\frac1s\Phi_\epsilon(\mu)$.
(b) $\Phi$, $F$, $\phi$ are lower semicontinuous; $\Phi_\epsilon,\phi_\epsilon$ are continuous for $\epsilon>0$.
(c) Exact mean:
$$\int_0^1\phi(x)\,dx=\frac{c_s}{\ell_b}\,\mathbb E[\tilde X^{-d_a}]\,\mathbb E[\tilde Y^{-d_b}]\le
\frac{c_s}{\ell_b(1-2a)^{d_a}(1-2b)^{d_b}},\qquad c_s:=B(d_b,1-s)+B(d_a,1-s),$$
with $B(\cdot,\cdot)$ the Beta function. In particular $\phi\in L^1(\mathbb T)$ and $\phi<\infty$ a.e.

*Proof.* (a) Tonelli: $\int_\epsilon^{1/2}\rho^{-s-1}\mathbf 1\{|D|\le\rho\}d\rho\le\int_{\max(|D|,\epsilon)}^\infty
\rho^{-s-1}d\rho=\frac1s\max(|D|,\epsilon)^{-s}$; take expectations ($\epsilon=0$ gives the first claim).
(b) $\mu\mapsto|D_\mu|^{-s}$ is lower semicontinuous and $\ge0$, so Fatou gives lsc of $\Phi$; a sum of nonnegative lsc
functions is lsc. For $\epsilon>0$ the integrand $\max(|D_\mu|,\epsilon)^{-s}$ is bounded by $\epsilon^{-s}$ and continuous in
$\mu$, so $\Phi_\epsilon$ is continuous (dominated convergence); the series for $\phi_\epsilon$ converges locally uniformly by
the tail bounds in the proof of Proposition 3.1 below.
(c) $\int_0^1\phi=\int_{\mathbb R}F=\frac1{\ell_b}\int_0^\infty\mu^{d_b-1}\Phi(\mu)d\mu=\frac1{\ell_b}\mathbb E\int_0^\infty
\mu^{d_b-1}|\tilde X-\mu\tilde Y|^{-s}d\mu$ (Tonelli). For fixed $(\tilde X,\tilde Y)$ substitute $\mu=u\tilde X/\tilde Y$:
the inner integral is $\tilde X^{d_b-s}\tilde Y^{-d_b}\int_0^\infty u^{d_b-1}|1-u|^{-s}du=\tilde X^{-d_a}\tilde Y^{-d_b}c_s$.
Indeed $\int_0^1u^{d_b-1}(1-u)^{-s}du=B(d_b,1-s)$, and $u=1/v$ turns $\int_1^\infty u^{d_b-1}(u-1)^{-s}du$ into
$\int_0^1v^{d_a-1}(1-v)^{-s}dv=B(d_a,1-s)$ (using $s-d_b=d_a$); both are finite since $d_a,d_b>0$ and $s<1$. Finally
$\tilde X,\tilde Y$ are independent with $\tilde X\ge1-2a$, $\tilde Y\ge1-2b$. ∎

**Theorem B1 (energy–Birkhoff inequality) [proved].** Let $0<a,b<\frac12$, $s<1$, $\lambda>0$, $x_0:=\log\lambda/\ell_b$.
For every $N\ge0$,
$$\int_{a^N/2}^{1/2}E_\lambda(t)\frac{dt}t\ \le\ \lambda^{-d_b}\Big(C_R\log\frac{2}{a^N}\ +\ \frac1{8s}\sum_{j=0}^{N}
\phi(x_0+j\alpha)\Big),$$
and the same holds with $\phi$ replaced by $\phi_{\epsilon}$ in every term $j$ for which $\epsilon\le a^{N-j}/2$.
Consequently:
(i) if $\liminf_{N\to\infty}\frac1N\sum_{j<N}\phi(x_0+j\alpha)=:M<\infty$, then
$\liminf_{t\to0}E_\lambda(t)\le\lambda^{-d_b}\big(C_R+\frac{M}{8s\ell_a}\big)<\infty$, and $P^s(C_a+\lambda C_b)>0$;
(ii) in particular ($\lambda=1$, $x_0=0$): **if $\liminf_N\frac1N\sum_{j<N}\phi(j\alpha)<\infty$ then
$P^s(C_a+C_b)>0$.**

*Proof.* Integrate Lemma 1.1 against $dt/t$ over $[a^N/2,\frac12]$. The $R_\lambda$ part gives at most
$\lambda^{-d_b}C_R\log(2/a^N)\cdot$(length in $\log t$ of the interval, which is $\log(1/a^N)\le\log(2/a^N)$). The $(j,k)$ term
is present only for $a^j\ge2t\ge a^N$, i.e. $j\le N$, and contributes
$\frac{\lambda^{-d_b}}8(\lambda\lambda_{jk})^{d_b}\int_{a^N/2}^{\min(1/2,a^j/2)}g(\lambda\lambda_{jk},t/a^j)\frac{dt}t$.
With $\rho=t/a^j$ the integral is $\le\int_{a^{N-j}/2}^{1/2}g(\lambda\lambda_{jk},\rho)\frac{d\rho}\rho\le\frac1s
\Phi_{a^{N-j}/2}(\lambda\lambda_{jk})\le\frac1s\Phi(\lambda\lambda_{jk})$ by Lemma 2.1(a). Since
$\log(\lambda\lambda_{jk})=\ell_b(x_0+j\alpha-k)$, we get $\sum_{k\ge0}(\lambda\lambda_{jk})^{d_b}\Phi(\lambda\lambda_{jk})
=\sum_{k\ge0}F(x_0+j\alpha-k)\le\phi(x_0+j\alpha)$. This proves the inequality.
(i) Take $N$ in a sequence with $\sum_{j\le N}\phi(x_0+j\alpha)\le(M+o(1))N$. Then
$\int_{a^N/2}^{1/2}E_\lambda\frac{dt}t\le\lambda^{-d_b}(C_R+\frac{M+o(1)}{8s\ell_a})\log\frac{2}{a^N}$. If we had
$E_\lambda(t)\ge M'>\lambda^{-d_b}(C_R+\frac{M}{8s\ell_a})$ for all $t<t_0$, the left side would be
$\ge M'\log\frac{2t_0}{a^N}$, a contradiction for large $N$ in the sequence. Hence there are $t_i\downarrow0$ with
$\sup_it_i^{-s}C_{\nu^\lambda}(t_i)<\infty$, and A's Lemma 4.1(a) gives $P^s(\operatorname{supp}\nu^\lambda)>0$, where
$\operatorname{supp}\nu^\lambda=C_a+\lambda C_b$. ∎

**Remark 2.2 (exactness).** The only losses are $R_\lambda\le\lambda^{-d_b}C_R$ and the truncation in Lemma 2.1(a).
Conversely, by Lemma 1.1, $\int_{a^N/2}^{1/2}E\frac{dt}t\ge\frac18\sum_{j\le N}\sum_k\lambda_{jk}^{d_b}\int_{a^{N-j}/2}^{1/2}
g(\lambda_{jk},\rho)\frac{d\rho}\rho$ (restrict to $t\le a^j/2$). So ML-E for $\nu$ is **equivalent** to
$\sum_{j\le N}\sum_k\lambda_{jk}^{d_b}\int_{a^{N-j}/2}^{1/2}g(\lambda_{jk},\rho)\frac{d\rho}{\rho}=O(N)$: a Birkhoff sum
of the truncated functions, with truncation level depending on $N-j$. Theorem B1(ii) asks for the untruncated version.

**Corollary B1' (a.e. $\lambda$, energy form) [proved].** Let $s<1$ and $\theta\notin\mathbb Q$. For Lebesgue-a.e.
$\lambda>0$,
$$\limsup_{\delta\to0}\frac{I^{(\delta)}_s(\nu^\lambda)}{\log(1/\delta)}\le s\,\lambda^{-d_b}\Big(C_R+\frac{1}{8s\ell_a}
\int_0^1\phi\Big)\Big(1+o(1)\Big)\quad\text{(the }o(1)\text{ is as }\delta\to0\text{)},$$
so $\nu^\lambda$ satisfies ML-E with an explicit constant, uniform for $\lambda$ in compact subsets of $(0,\infty)$, and
$P^s(C_a+\lambda C_b)>0$. For rational $\theta$ the same holds for a.e. $\lambda$ with $\int\phi$ replaced by an a.e.
finite periodic average.

*Proof.* $x\mapsto x+\alpha$ is ergodic on $\mathbb T$ for irrational $\alpha$ and $\phi\in L^1$ (Lemma 2.1(c)); by
Birkhoff's ergodic theorem $\frac1N\sum_{j<N}\phi(x_0+j\alpha)\to\int\phi$ for a.e. $x_0$. Plug into Theorem B1 with all $N$
(not only a subsequence): $\int_{a^N/2}^{1/2}E_\lambda\frac{dt}t\le\lambda^{-d_b}(C_R+\frac{\int\phi+o(1)}{8s\ell_a})
\log\frac2{a^N}$. For $a^{N+1}/2\le\delta\le a^N/2$, $I^{(\delta)}_s(\nu^\lambda)=s\int_\delta^\infty E_\lambda\frac{dt}{t}
\le s\int_{a^{N+1}/2}^{1/2}E_\lambda\frac{dt}t+s\int_{1/2}^\infty t^{-s-1}dt$ (layer cake, A §6.4; $C_\nu\le1$), and
$\log(2/a^{N+1})/\log(1/\delta)\to1$. For rational $\alpha=p/q$ the orbit is periodic and
$\frac1N\sum_{j<N}\phi(x_0+j\alpha)\to\frac1q\sum_{i<q}\phi(x_0+i/q)$, finite for a.e. $x_0$ since $\phi\in L^1$. ∎

*Comment.* Corollary B1' is the PSS a.e.-$\lambda$ theorem for this family (NOTE 3.4) in a sharper form (logarithmic energy,
explicit constant), obtained from the ergodic theorem instead of Fubini over $\lambda$. It shows that the fixed-pair problem
is exactly the question whether **$x_0=0$ is a Birkhoff-regular point (in the weak liminf sense) for the fixed function
$\phi$**. The set of regular $x_0$ has full measure and is invariant under $x_0\mapsto x_0\pm\alpha$ (where $\phi$ is finite),
which is NOTE F3 in dynamical language.

## 3. Structure of $\phi$: the direction measure

Let $W:=\tilde X/\tilde Y\in[1-2a,\frac1{1-2b}]$ and $\Omega:=\frac1{\ell_b}\log W$; let $\kappa$ be the law of $\Omega$ mod 1
on $\mathbb T=\mathbb R/\mathbb Z$, and $\|\cdot\|$ the distance to the nearest integer. Geometrically, if $p=(x,y)$ is a
$\eta$-random point of $[\text{right}_a]\times[\text{left}_b]$ and $p'=(x',y')$ an independent one of
$[\text{left}_a]\times[\text{right}_b]$, then $W=(x-x')/(y'-y)$, and $\Pi_\mu p=\Pi_\mu p'$ iff $W=\mu$. So $\kappa$ is the
distribution of the **directions** between the two off-diagonal pieces of $E$, in logarithmic coordinates mod $\ell_b$.
For $\epsilon\ge0$ write $U^\epsilon_s\kappa(x):=\int\max(\|x-y\|,\epsilon)^{-s}d\kappa(y)$ and $U_s=U_s^0$.

**Proposition 3.1 ($\phi\asymp$ Riesz potential of $\kappa$) [proved].** For all $x\in\mathbb R$, $\epsilon\ge0$:
$$c_1\,U^\epsilon_s\kappa(x)\ \le\ \phi_\epsilon(x)\ \le\ C_1\,U^\epsilon_s\kappa(x)+C_2,$$
with $c_1=(1-2a)^{d_b}b^{d_b/2}\max(1,\ell_bb^{-1/2})^{-s}$, $C_1=(1-2b)^{-d_b}b^{-d_b/2}\big((1-2a)(1-b)\big)^{-s}$,
$C_2=(1-2b)^{-d_b}\big((1-2a)(1-\sqrt b)\big)^{-s}\big(\frac{2^{-1/(2\alpha)}}{1-2^{-1/\alpha}}+\sqrt2\big)$.

*Proof.* Fix a realisation, $w=W$, $\omega=\Omega\in\mathbb R$; for $m\in\mathbb Z$ put $z_m=x+m-\omega$. Then
$e^{\ell_b(x+m)}=we^{\ell_bz_m}$ and $D_{e^{\ell_b(x+m)}}=\tilde X(1-e^{\ell_bz_m})$, so the $m$-th term of $\phi_\epsilon$
(before expectation) is $T_m:=w^{d_b}e^{d_b\ell_bz_m}\max(\tilde X|1-e^{\ell_bz_m}|,\epsilon)^{-s}$. Elementary bounds:
(i) $|z|\le\frac12$: $(1-b)|z|\le|1-e^{\ell_bz}|\le\ell_bb^{-1/2}|z|$ (for $z\ge0$ use $e^u-1\ge u$ and $\ell_b\ge1-b$; for
$z\le0$, $1-e^{\ell_bz}$ is concave, so it dominates its chord $2(1-\sqrt b)|z|\ge(1-b)|z|$ on $[-\frac12,0]$; the upper bound
is the mean value theorem); (ii) $z\ge\frac12$: $e^{\ell_bz}-1\ge(1-\sqrt b)e^{\ell_bz}$; (iii) $z\le-\frac12$:
$1-e^{\ell_bz}\ge1-\sqrt b$. Let $m_0$ satisfy $|z_{m_0}|=\|x-\omega\|$. Using $\tilde X\in[1-2a,1]$,
$w\in[1-2a,(1-2b)^{-1}]$, and $\max(cu,\epsilon)\ge\min(c,1)\max(u,\epsilon)$, $\max(cu,\epsilon)\le\max(c,1)\max(u,\epsilon)$:
$T_{m_0}\le C_1\max(\|x-\omega\|,\epsilon)^{-s}$ and $T_{m_0}\ge c_1\max(\|x-\omega\|,\epsilon)^{-s}$. The $m$ with
$z_m\ge\frac12$ are $z^++i$, $z^+\in[\frac12,\frac32)$, $i\ge0$, and by (ii)
$T_m\le w^{d_b}((1-2a)(1-\sqrt b))^{-s}e^{-d_a\ell_bz_m}$, with $e^{-d_a\ell_b}=2^{-1/\alpha}$; the $m$ with $z_m\le-\frac12$
give, by (iii), $T_m\le w^{d_b}((1-2a)(1-\sqrt b))^{-s}e^{d_b\ell_bz_m}$, with $e^{-d_b\ell_b}=\frac12$. Summing the two
geometric series gives the constant $C_2$. Take expectations. ∎

These tail bounds also give the local uniform convergence used in Lemma 2.1(b).

**Proposition 3.2 (heavy points) [proved].** (a) For every pair of finite signed-digit sums
$u=(1-a)\sum_{i<n}\epsilon_ia^i$, $v=(1-b)\sum_{i<m}\epsilon'_ib^i$ ($\epsilon_i,\epsilon'_i\in\{-1,0,1\}$), let
$\omega_{u,v}=\frac1{\ell_b}\log\frac{(1-a)+au}{(1-b)-bv}$. Then $\kappa(B(\omega_{u,v},r))\ge c_{u,v}r^s$ for
$0<r\le r_{u,v}$, with $c_{u,v},r_{u,v}>0$. Hence $U_s\kappa(\omega_{u,v})=\phi(\omega_{u,v})=+\infty$.
(b) The points $\omega_{u,v}$ are dense in $\operatorname{supp}\kappa$. So $\phi$ is lower semicontinuous, integrable, and
$+\infty$ on a dense subset of $\operatorname{supp}\kappa$; in particular $\phi$ is unbounded and not Riemann integrable.
(c) Main corner ($u=v=0$, $\omega_*=\frac1{\ell_b}\log\frac{1-a}{1-b}$): with $\rho_1:=\min(\frac12,\frac4{\ell_b})$, for
$\|x-\omega_*\|<\rho_1/2$,
$$\phi(x)\ \ge\ c_1\,\frac s4\Big(\frac{\ell_b}8\Big)^s\log\frac{\rho_1}{2\|x-\omega_*\|}.$$
(d) $\operatorname{supp}\kappa$ has upper box dimension $\le\frac{\log3}{\log2}s$. So for $s<\log2/\log3\approx0.631$ it is
a closed, nowhere dense, Lebesgue-null set, and $\phi$ is real-analytic off it.

*Proof.* (a) With probability $p_u=\prod_{i<n}P(\varepsilon=\epsilon_i)>0$ the first $n$ digits of $A_1$ are
$\epsilon_0,\dots,\epsilon_{n-1}$, and then $A_1=u+a^nA'$ with $A'\sim A$ independent; similarly $B_1=v+b^mB'$ with
probability $p_v$. On $\{|A'|\le t,|B'|\le t\}$ ($t\le\frac12$), $|\log W-\log w_{u,v}|\le C_{u,v}t$ because $\log$ is
Lipschitz on $[1-2a,1]$ and $[1-2b,1]$. As in A's Lemma 6.2(b), $P(|A'|\le t)\ge\frac12t^{d_a}$ and $P(|B'|\le t)\ge\frac12
t^{d_b}$; so $\kappa(B(\omega_{u,v},r))\ge\frac14p_up_v(\ell_br/C_{u,v})^s$ for $r\le C_{u,v}/(2\ell_b)$. Then
$U_s\kappa(\omega_{u,v})=s\int_0^\infty\rho^{-s-1}\kappa(B(\omega_{u,v},\rho))d\rho=\infty$, and Proposition 3.1 gives
$\phi=\infty$ there.
(b) The finite sums are dense in the supports of the laws of $A_1$, $B_1$, and $(A_1,B_1)\mapsto\Omega$ is continuous.
(c) For $u=v=0$: $\log W-\log\frac{1-a}{1-b}=\log(1+\frac a{1-a}A_1)-\log(1-\frac b{1-b}B_1)$, and $|\log(1+z)|\le2|z|$ for
$|z|\le\frac12$; so $|A_1|,|B_1|\le t\le\frac12$ implies $|\log W-\log\lambda_*|\le4t$, whence
$\kappa(B(\omega_*,r))\ge\frac14(\ell_br/4)^s$ for $r\le\frac2{\ell_b}$. If $\delta:=\|x-\omega_*\|\le r_*$ then
$B(x,\rho)\supseteq B(\omega_*,\rho/2)$ for $\rho\ge2\delta$, and
$U_s\kappa(x)\ge s\int_{2\delta}^{1/2}\rho^{-s-1}\frac14(\ell_b\rho/8)^sd\rho=\frac s4(\frac{\ell_b}8)^s\log\frac1{4\delta}$
(we used $\rho/2\le\frac14\le\frac2{\ell_b}$ when $\ell_b\le8$; for $\ell_b>8$ restrict to $\rho\le\frac4{\ell_b}$, which is
why $r_*\le\frac1{2\ell_b}$, at the cost of replacing $\frac12$ by $\frac4{\ell_b}$ in the upper limit, harmless for the
stated bound when $\delta\le r_*$). Then use Proposition 3.1.
(d) $\Omega=G(A_1,B_1)$ with $G$ Lipschitz on $[-1,1]^2$; the support of the law of $A_1$ is the attractor of the three maps
$t\mapsto at+(1-a)e$, $e\in\{-1,0,1\}$, of upper box dimension $\le\log3/\ell_a$; similarly for $B_1$; products and Lipschitz
images do not increase upper box dimension beyond the sum. Off $\operatorname{supp}\kappa$, $|D_\mu|$ is bounded below
uniformly in the digits and $\Phi$ is a uniformly convergent average of real-analytic functions of $\mu$. ∎

**Consequence for the strategy.** Unique ergodicity gives convergence of Birkhoff averages at every point only for Riemann
integrable functions. Here $\phi$ is $+\infty$ exactly at (at least) the log-images of all exact corner coincidences, a dense
subset of $\operatorname{supp}\kappa$; and the orbit of $0$ is algebraically related to these points (an orbit point
$j\alpha$ is close to $\omega_{u,v}$ iff there is a *sparse* signed-digit near-relation
$(1-a)a^j(1+\ldots)\approx(1-b)b^k(1+\ldots)$ in the original problem). This is the precise sense in which the fixed-pair
problem is "arithmetic".

## 4. Badly approximable $\alpha$: the coarse scales are free

Let $c_\alpha:=\inf_{q\ge1}q\|q\alpha\|$. $\alpha$ is badly approximable iff $c_\alpha>0$.

**Lemma 4.1 (separation) [proved].** If $c_\alpha>0$, $N\ge2$, $x_0\in\mathbb R$, then the points $x_0+j\alpha$,
$0\le j<N$, are pairwise at circle distance $>c_\alpha/N$, and for every $y\in\mathbb T$, $\epsilon\ge0$:
$$\sum_{j<N}\max(\|x_0+j\alpha-y\|,\epsilon)^{-s}\ \le\ \max(\delta_N(y),\epsilon)^{-s}+\frac{(2/c_\alpha)^s}{1-s}\,N,\qquad
\delta_N(y):=\min_{j<N}\|x_0+j\alpha-y\|.$$

*Proof.* For $0\le j<j'<N$: $\|(j'-j)\alpha\|\ge c_\alpha/(j'-j)>c_\alpha/N$. Order the distances
$\delta_1\le\dots\le\delta_N$ of the points to $y$. The $i$ closest points lie on an arc of length $2\delta_i$ and are pairwise
$>c_\alpha/N$ apart, so $2\delta_i\ge(i-1)c_\alpha/N$. Hence
$\sum_{i\ge2}\max(\delta_i,\epsilon)^{-s}\le(2N/c_\alpha)^s\sum_{l=1}^{N-1}l^{-s}\le(2N/c_\alpha)^sN^{1-s}/(1-s)$. ∎

**Theorem B3 (coarse scales, uniformly in the starting point) [proved].** If $c_\alpha>0$, then for all $x_0$, $N\ge2$ and
$\epsilon\ge1/N$:
$$\sum_{j<N}\phi_\epsilon(x_0+j\alpha)\ \le\ C_3N,\qquad C_3:=C_1\Big(1+\frac{(2/c_\alpha)^s}{1-s}\Big)+C_2 .$$

*Proof.* Proposition 3.1, Tonelli and Lemma 4.1 with $y=\Omega$:
$\sum_{j<N}\phi_\epsilon(x_0+j\alpha)\le C_1\mathbb E[\epsilon^{-s}+\frac{(2/c_\alpha)^s}{1-s}N]+C_2N$, and $\epsilon^{-s}\le N^s\le N$. ∎

In words: for badly approximable $\alpha$, every corner spike contributes only through its part at relative depth
$\rho=t/a^j<1/N$; everything coarser is controlled by $\int\phi$-type bounds **at every starting point**, including $x_0=0$.

**Proposition B4 (badly approximable: ML-E $\iff$ LL) [proved].** Define the long-lived part
$$\mathcal L(N):=\sum_{j=0}^{N}\sum_{k\ge0}\lambda_{jk}^{d_b}\int_{a^{N-j}/2}^{1/N}g(\lambda_{jk},\rho)\frac{d\rho}\rho
\qquad(\textstyle\int_u^v:=0\text{ if }u\ge v).$$
If $c_\alpha>0$ then for $N\ge2$
$$\tfrac18\mathcal L(N)\ \le\ \int_{a^N/2}^{1/2}E(t)\frac{dt}t\ \le\ C_R\log\frac2{a^N}+\frac{C_3(N+1)}{8s}+\tfrac18\mathcal L(N).$$
So ML-E $\iff$ $\mathcal L(N)=O(N)$, and **LL: $\liminf_N\mathcal L(N)/N<\infty$ implies ML, hence $P^s(C_a+C_b)>0$.**

*Proof.* Upper bound: as in Theorem B1, split each $\int_{a^{N-j}/2}^{1/2}g\frac{d\rho}\rho$ at $\rho=1/N$. The part over
$[\max(a^{N-j}/2,1/N),\frac12]$ is $\le\frac1s\Phi_{1/N}(\lambda_{jk})$ by Lemma 2.1(a); summing over $k$ and $j\le N$ and
applying Theorem B3 to the $N+1$ points $j\alpha$, $j\le N$, with $\epsilon=1/N\ge1/(N+1)$, gives $\le C_3(N+1)/s$. Lower
bound: Remark 2.2 and $\int_{a^{N-j}/2}^{1/2}\ge\int_{a^{N-j}/2}^{1/N}$. ∎

**Lemma 4.2 (closest-approach form of LL) [proved].** Let $\kappa_0:=\frac{1}{(1-2a)(1-b)}$ and assume $c_\alpha>0$,
$N\ge4\kappa_0$. Then
$$\mathcal L(N)\ \le\ \frac{C_1}{s}\,\mathbb E\Big[\delta_{N+1}(\Omega)^{-s}\,\mathbf 1\{\delta_{N+1}(\Omega)<\kappa_0/N\}\Big]
+\frac{C_1}{s}\cdot\frac{4\kappa_0}{c_\alpha}\Big(\frac{2(N+1)}{c_\alpha}\Big)^s,$$
with $\delta_{N+1}(\omega)=\min_{0\le j\le N}\|j\alpha-\omega\|$. Hence LL follows from
$$\textbf{(LL*)}\qquad\liminf_{N\to\infty}\frac1N\int_{\{\delta_N<\kappa_0/N\}}\delta_N(\omega)^{-s}\,d\kappa(\omega)<\infty .$$

*Proof.* $\int_{u}^{1/N}\rho^{-s-1}\mathbf 1\{|D|\le\rho\}d\rho\le\frac1s|D|^{-s}\mathbf 1\{|D|<1/N\}$. In the notation of
the proof of Proposition 3.1, $|D_{e^{\ell_b(x+m)}}|<1/N$ forces $|z_m|<\kappa_0/N\le\frac14$ (see the last sentence), so
for each $j$ at most one $k$ contributes, its weight is $\lambda_{jk}^{d_b}|D|^{-s}\le C_1\|j\alpha-\Omega\|^{-s}$, and
$\|j\alpha-\Omega\|<\kappa_0/N$. By Lemma 4.1 (with $N+1$ points), the closest such $j$ contributes at most
$C_1\delta_{N+1}(\Omega)^{-s}$; every other one is at distance $\ge c_\alpha/(2(N+1))$ from $\Omega$ and there are at most
$2\kappa_0(N+1)/(Nc_\alpha)\le4\kappa_0/c_\alpha$ of them. Take expectations. (For the bound $|z|<\kappa_0/N$: if
$|z|\ge\frac12$ then $|D|\ge(1-2a)(1-\sqrt b)\ge\frac{1}{2\kappa_0}>1/N$; if $|z|\le\frac12$ then $|D|\ge|z|/\kappa_0$.) ∎

**Reading of LL\*.** It concerns only the fixed measure $\kappa$ and the orbit: the $\kappa$-mass in the disjoint
$\kappa_0/N$-neighbourhoods of the first $N$ orbit points, weighted by $\delta^{-s}$, must be $O(N)$ along a subsequence.
If $\kappa$ had a bounded density the left side would be $O(N^s)$; if $\kappa$ had dimension $\gamma>s$ at every orbit point,
uniformly at scales $<1/N$, it would be $O(N^{1+s-\gamma})$. The only way LL\* can fail is through orbit points that are very
close to points where $\kappa$ has local dimension $s$: a single orbit point at distance $\delta$ from a heavy point
$\omega_{u,v}$ of weight $c_{u,v}$ contributes $\asymp c_{u,v}\log^+\frac{1}{N\delta}$.
