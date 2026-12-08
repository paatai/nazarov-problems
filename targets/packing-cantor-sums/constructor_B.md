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
