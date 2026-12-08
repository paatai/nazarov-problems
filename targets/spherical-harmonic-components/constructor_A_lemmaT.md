# Constructor A — Lemma T in full (N089 = P067-Q14)

Curated by Paata Ivanisvili. Role: constructor A, follow-up to `constructor_A.md` (frozen version, commit 7d33e95, not
edited). Tags as in `targets/ROLES.md`: **[proved]** = complete proof written here (or at the cited place),
**[conditional on X]**, **[numerical]** = numerical evidence only, **[failed]**.

**Outcome.** Lemma T (part (a), band; part (b), caps) is proved below with every constant explicit. Hence Theorem 4 of
`constructor_A.md` §5 holds unconditionally [proved, §6]:
$$c_N\ \ge\ \frac14+c_0(\tfrac1{28}),\qquad c_0(\tfrac1{28})=\frac1{14\pi}\int_{\arcsin(1/28)}^{\theta_1}\sqrt{1-\frac{1}{784\sin^2\theta}}\;d\theta=0.0010821\ldots,$$
so $c_N\ge0.2510821$ (the digits are a quadrature of an explicit integral, error $<10^{-9}$, `code_A/lemmaT_constants.txt`).
No step of the outline in `constructor_A.md` §5.4 failed. What changed relative to the outline is listed in §8. In short:
- Bernstein's inequality along coordinate circles (constant 1) replaces the Kellogg citation.
- Lemma D is applied in the anisotropic chart $z=(\theta-\vartheta,\pm\frac{\nu}{n}(\varphi-\varphi_j))$ and its hypotheses
  are re-verified there with explicit numbers. This supersedes the verification sketched in §5.4, which used orthonormal
  coordinates and unspecified constants.
- The forbidden-zone bound gets an explicit constant $\Delta_n$ (Lemma A$^*$), and the first-zero bound an explicit
  threshold $n\ge41$ (Lemma P$^*$).
- The true size of the cap perturbation is $\|P_{\rm cap}\|_{C^1}\le Cn^{3/2}(\sin\theta)^{-3/2}e^{-nS(\theta)}$, not
  $Cn\,e^{-nS(\theta)}$ as the outline said. This is harmless.

| # | Statement | Tag | Where |
|---|---|---|---|
| B | Bernstein in coordinates: $\lvert\partial_\theta^a\partial_\varphi^bf\rvert\le n^{a+b}\lVert f\rVert_\infty$, $\lvert(p_n^\mu)^{(a)}\rvert\le n^a\sqrt{n+\frac12}$ | [proved] | §2 |
| A$^*$ | explicit forbidden-zone decay of $p_n^{n/2}$, constant $\Delta_n$ ($\Delta_{1008}=0.5603$) | [proved] | §2 |
| A$''$ | $\lvert p''\rvert\le\frac{(n+2)^2}{4\sin^2\theta}p$ for $p=p_n^{n/2}$ on $(0,0.1]$ | [proved] | §2 |
| P$^*$ | first zero of $p_n^{n/2}$ below $\pi/4$ for $n\ge41$; slope $\ge\beta_*$ at all zeros; Prüfer on $[\tau_1,\pi-\tau_1]$ | [proved] | §2 |
| P$_h$ | slope and amplitude of $p_n^{n/28}$ on the cap interval | [proved] | §2 |
| T0 | abstract tube lemma (tube arcs, cores, matching with Lemma D(b), components) | [proved] | §3 |
| T(a) | band: $m(m-1)$ components, all $n\in28\mathbb N$, $n\ge1008$ | [proved] | §4 |
| T(b) | caps: $m'(\rho_n-1)$ components per cap, $n\ge N_0(\eta)$ | [proved] | §5 |
| Thm 4 | $c_N\ge\frac14+c_0(\frac1{28})$ | [proved] | §6 |
| Num | constants evaluated; 1D inequalities checked against actual Ferrers functions | [numerical] | §7 |

---------------------------------------------------------------------------------------------------------------------------

## 1. Setting, recalled results, and the statement of Lemma T

**Construction** (`constructor_A.md` §5.1, unchanged). $n\in28\mathbb N$, $m=n/2$, $m'=n/28$, $\mu'=1/28$ (so $k=7$,
$m=14m'$, and $m$ is even). Ferrers functions $p_n^\mu(\theta)$ are normalised by $\int_0^\pi p^2\sin\theta\,d\theta=1$ and
$p>0$ near $\theta=0$.
$$Y=p_n^m(\theta)\cos m\varphi,\quad E=-\sin^n\theta\cos n\varphi,\quad h=p_n^{m'}(\theta)\cos m'\varphi,\quad
g=Y+\varepsilon E+t\,h,\quad \varepsilon=n^{-6},\ t=2^{-n}n^{-10}.$$
$P_{\rm band}:=\varepsilon E+th$, $P_{\rm cap}:=Y+\varepsilon E$, $\omega:=\sqrt{n+\frac12}$.
For $p=p_n^\mu$: $u=\sqrt{\sin\theta}\,p$ satisfies $u''+Qu=0$ with $Q=Q_{n,\mu}=(n+\frac12)^2-(\mu^2-\frac14)/\sin^2\theta$,
$\sin\theta_c=\sqrt{\mu^2-1/4}/(n+\frac12)$, and $F:=u^2+u'^2/Q$ on $\{Q>0\}$.

**Cap constants.** $S(\theta)=\int_\theta^{\pi/6}\sigma(u)\,du$ with $\sigma(u)=\sqrt{1/(4\sin^2u)-1}$. $\theta_1$ is defined
by $S(\theta_1)=\log2$, and $\sigma_1:=\sigma(\theta_1)=|S'(\theta_1)|$. Numerically $\theta_1=0.0970632485$ and
$\sigma_1=5.061539$; $\arcsin\frac1{28}=0.03572188$.

**Recalled from `constructor_A.md` (frozen; cited by label, proofs there).**
- (S1) At every band crossing $p=(\tau_i,\varphi_j)$, where $\tau_1<\dots<\tau_m$ are the zeros of $p_n^m$ in $(0,\pi)$
  (written $\theta_i^Y$ in `constructor_A.md`) and $\varphi_j=\frac{(2j+1)\pi}{2m}$:
  $E(p)=\sin^n\tau_i\ge2^{-n}/4$ and $P_{\rm band}(p)\in[\frac78,\frac98]\,\varepsilon E(p)$. In particular
  $P_{\rm band}(p)>0$ and $t\sqrt{n+1}\le\varepsilon E(p)/8$.
- (S2) At every cap crossing $q=(\vartheta,\varphi'_j)$, $\varphi'_j=\frac{(2j+1)\pi}{2m'}$, with $\vartheta$ in the
  forbidden zone of $Y$: $\cos m\varphi'_j=-1$, $\sin m\varphi'_j=0$, $\cos n\varphi'_j=1$, $\sin n\varphi'_j=0$. Hence
  $P_{\rm cap}(q)=-(p_n^m(\vartheta)+\varepsilon\sin^n\vartheta)<0$. The same holds in the southern cap.
- Lemma A(i): on $(0,\theta_c]$, $u>0$, $u'>0$, and $u(\theta_a)\le u(\theta_b)\exp(-\int_{\theta_a}^{\theta_b}\sqrt{-Q})$.
  Lemma A(ii): for $\mu=m=n/2$, $n\ge4$, $|p'|\le\frac{n+4}{2\sin\theta}\,p$ on $(0,0.1]$.
- Lemma P(i): $F$ is nonincreasing on $(\theta_c,\pi/2]$ and $F(\pi/2)\ge1/\pi$ if $\mu\le n/2$, $n\ge4$.
  Lemma P(ii)(a)–(c), the Prüfer consequences, on an interval $J\subset(\theta_c,\pi/2]$ with
  $\kappa_J=\sup_J|Q'|/(4Q^{3/2})<1$.
  Lemma P(iii), first part: if $\tau_1$ is the first zero of $u$ in $(\theta_c,\pi/2]$, then
  $\tau_1-\theta_c\ge\frac\pi{2\sqrt{Q(\tau_1)}}$, $Q(\tau_1)^{3/2}\ge\frac\pi2Q'(\tau_1)$, and
  $\kappa_{[\tau_1,\pi/2]}\le\frac1{2\pi}$.
- *Notation.* Band zeros are $\tau_i$; the letter $\theta_1$ is reserved for the cap constant $0.0970\ldots$ defined above.
- Lemma D (statement in `constructor_A.md` §5.3). Hypotheses (D1) $Mr\le\sigma/20$, (D2) $\rho\le\sigma/20$,
  (D3) $\gamma\le\sigma r/20$, (D4)–(D5) $8\gamma^2/\sigma\le\pi_0\le\sigma r^2/20$, for $G=F+P$ on $B=\{|z|<r\}$ with
  $D^2F(0)=\sigma\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, $\|D^3F\|\le M$, $|\nabla P|\le\gamma$,
  $\|D^2P\|\le\rho$, $|P(0)|=\pi_0$. Conclusions:
  (a) a unique critical point, which is a saddle whose value has the sign $s$ of $P(0)$;
  (b) $Z(G)\cap\partial B$ consists of 4 transversal points, one within angle $0.13$ of each half-axis;
  (c) $Z(G)\cap\bar B$ is two disjoint arcs, and the two sectors where $sF>0$ lie in one component of $\{sG>0\}\cap\bar B$.
- $\sin^n\theta\le2^{-n}e^{-nS(\theta)}$ on $(0,\pi/6]$ (§5.4 there). The function
  $\log\frac1{\sin\theta}-S(\theta)$ has derivative $(\sqrt{1-4\sin^2\theta}-2\cos\theta)/(2\sin\theta)<0$ and value
  $\log2$ at $\pi/6$.

### Statement of Lemma T

Throughout, a *chart at* $c=(\vartheta,\varphi_*)$ with *ratio* $\lambda$ means
$z^c=(\theta-\vartheta,\ s_c(\varphi-\varphi_*)/\lambda)$ with a sign $s_c\in\{\pm1\}$, and $B_c=\{|z^c|<r\}$; the ball does
not depend on $s_c$. The ball radii $r_p$, $r_q$ of `constructor_A.md` §5.4 are called $r_b$ (band) and $r_c$ (caps)
here. In chart units the same number $r$ is the Lemma D radius, and $r/2$ is the tube half-width.

**Lemma T (a) — band** [proved, §3–§4]. Let $n\in28\mathbb N$, $n\ge1008$. Let $\tau_1<\dots<\tau_m$ be the zeros of
$p_n^m$ in $(0,\pi)$ and $\varphi_j=\frac{(2j+1)\pi}{2m}$ ($j\in\mathbb Z/2m$). Put
$$\beta_*=\pi^{-1/2}\big(\tfrac\pi2(n^2-1)\big)^{1/3},\qquad r_b=\frac{\beta_*}{40\sqrt2\,n^2\omega},\qquad
\beta_2=\frac{1-\frac1{2\pi}}{\pi}\,\beta_*r_b,\qquad \pi_1=\varepsilon+t\,\omega .$$
Numerically, at $n=1008$: $\beta_*=65.93$, $r_b=3.612\cdot10^{-8}$, $\beta_2=6.374\cdot10^{-7}$; asymptotically
$r_b\simeq0.01159\,n^{-11/6}$. The data are as follows.
- Balls $B_{ij}=\{(\theta-\tau_i)^2+\frac14(\varphi-\varphi_j)^2<r_b^2\}$ (chart ratio $\lambda=2$).
- Parallel tubes $T^\parallel_{ij}=\{|\theta-\tau_i|\le\frac{r_b}2,\ r_b\le\varphi-\varphi_j\le\frac\pi m-r_b\}$.
- Meridian tubes $T^\perp_{ij}=\{\frac{r_b}2\le\theta-\tau_i\le\tau_{i+1}-\tau_i-\frac{r_b}2,\ |\varphi-\varphi_j|\le r_b\}$
  ($1\le i\le m-1$).
- Cells $R_{ij}=[\tau_i,\tau_{i+1}]\times[\varphi_j,\varphi_{j+1}]$ ($1\le i\le m-1$).

Then the following hold.
1. *Lower bounds.* On $T^\parallel_{ij}$: $|\partial_\theta Y|\ge\frac{\beta_*nr_b}{2\pi}$ ($\partial_\theta$ is the unit
   normal derivative). On $T^\perp_{ij}$: $\frac{|\partial_\varphi Y|}{\sin\theta}\ge|\partial_\varphi Y|\ge\frac{m\beta_2}2$.
   On $R_{ij}\setminus(\bigcup T\cup\bigcup B)$: $|Y|\ge\frac{\beta_2nr_b}\pi$. On the long sides of the tubes:
   $|Y|\ge0.495\,\beta_*r_b\cdot\frac{nr_b}\pi$ (parallel) and $|Y|\ge\frac{\beta_2nr_b}\pi$ (meridian).
   Perturbation: $|P_{\rm band}|\le\pi_1$ and $|\partial_\theta P_{\rm band}|,|\partial_\varphi P_{\rm band}|\le n\pi_1$ on
   $\mathbb S^2$, so $\|P_{\rm band}\|_{C^1}\le(n+1)\pi_1\le2n^{-5}$.
2. *Tube arcs.* $Z(g)\cap T^\parallel_{ij}$ is a graph $\theta=\tau_i+f(\varphi)$, $f\in C^1$, $|f|<\frac{r_b}2$,
   $|f'|<\frac12$. $Z(g)\cap T^\perp_{ij}$ is a graph $\varphi=\varphi_j+f(\theta)$, $|f|<r_b$, $|f'|<2$. Moreover
   $Z(g)\cap R_{ij}\subset\bigcup T\cup\bigcup B$.
3. *Crossings.* At every $p_{ij}=(\tau_i,\varphi_j)$, Lemma D holds in the chart with ratio 2 and $r=r_b$, with
   $P_{\rm band}(p_{ij})>0$; so the positive faces of $Y$ merge.
4. *Matching.* Each tube arc meets $\partial B$ of each of its two end balls exactly once, at the point given by
   Lemma D(b) on the half-axis of that edge.
5. *Components.* For every face $R_{ij}$ with $Y<0$ in its interior, the curve $\Gamma_R$ of §3 (4 tube arcs and 4 corner
   arcs) is a Jordan curve and a connected component of $Z(g)$. Distinct faces give disjoint components. There are $m(m-1)$
   such faces.

**Lemma T (b) — caps** [proved, §3, §5]. Fix $\eta\in(0,\theta_1-\arcsin\mu')$ and put
$$\theta_a=\arcsin\mu'+\eta,\quad I_n=[\theta_a,\theta_1-n^{-1/2}],\quad q=1-\frac{\mu'^2}{\sin^2\theta_a},\quad
q_2=1-\frac{\mu'^2}{\sin^2(\arcsin\mu'+\eta/2)},$$
$$\beta'_*=\pi^{-1/2}nq^{1/2},\quad r_c=\frac{\beta'_*}{40\sqrt2\,n^2\omega},\quad \kappa_h=\frac{14}{nq_2^{3/2}},\quad
\beta_2^c=\pi^{-3/2}(1-\kappa_h)\,nq_2^{1/2}\,r_c,$$
$$\pi_1^c=(1+\varepsilon)\sqrt{\tfrac{2n+1}{4\mu'}}\;e^{\Delta_n}\,2^{-n}e^{-\sigma_1(\sqrt n-nr_c)},\qquad
\pi_\theta^c=\frac{n+5}{2\mu'}\pi_1^c,\qquad\pi_\varphi^c=n\pi_1^c,$$
with $\Delta_n$ from Lemma A$^*$ (§2). Let $\vartheta_1<\dots<\vartheta_{\rho_n}$ be the zeros of $p_n^{m'}$ in $I_n$ and
$\varphi'_j=\frac{(2j+1)\pi}{2m'}$ ($j\in\mathbb Z/2m'$). The data are as follows.
- Balls $B'_{ij}=\{(\theta-\vartheta_i)^2+(\varphi-\varphi'_j)^2/784<r_c^2\}$ (chart ratio $\lambda=28$).
- Tubes $T'^\parallel_{ij}=\{|\theta-\vartheta_i|\le\frac{r_c}2,\ 14r_c\le\varphi-\varphi'_j\le\frac\pi{m'}-14r_c\}$ and
  $T'^\perp_{ij}=\{\frac{r_c}2\le\theta-\vartheta_i\le\vartheta_{i+1}-\vartheta_i-\frac{r_c}2,\ |\varphi-\varphi'_j|\le14r_c\}$.
- Cells $R'_{ij}=[\vartheta_i,\vartheta_{i+1}]\times[\varphi'_j,\varphi'_{j+1}]$ ($1\le i\le\rho_n-1$).

There is $N_0(\eta)<\infty$ such that, for all $n\in28\mathbb N$ with $n\ge N_0(\eta)$, items 1–5 of part (a) hold with
the following substitutions:
- $(Y,P_{\rm band},r_b,\beta_*,\beta_2,\pi_1,n\pi_1,n\pi_1)$ becomes
  $(th,P_{\rm cap},r_c,\beta'_*,\beta_2^c,\pi_1^c,\pi_\theta^c,\pi_\varphi^c)$, and the lower bounds are multiplied by $t$.
  So on $T'^\parallel$, $|\partial_\theta(th)|\ge\frac{t\beta'_*nr_c}{2\pi}$; on $T'^\perp$,
  $|\partial_\varphi(th)|\ge\frac{tm'\beta_2^c}2$; off the tubes and balls, $|th|\ge\frac{t\beta_2^cnr_c}\pi$.
- In item 2 the graphs satisfy $|f|<\frac{r_c}2$, $|f'|<\frac1{28}$ on $T'^\parallel$, and $|f|<14r_c$, $|f'|<28$ on
  $T'^\perp$. In chart units the slope is $<1$ in both cases.
- The perturbation bounds hold on $\Omega_c=[\theta_a-r_c,\ \theta_1-n^{-1/2}+r_c]\times\mathbb S^1$.
- $P_{\rm cap}<0$ at every crossing, so the negative cells of $h$ merge, and every cell $R'_{ij}$ with $h>0$ in its
  interior yields a component $\Gamma_R$: $m'(\rho_n-1)$ components per cap.

The same holds in the southern cap (image under $\theta\mapsto\pi-\theta$). One can take
$N_0(0.01)=N_0(0.005)=1008$ (no smaller $n$ was tried), $N_0(0.002)=2268$, and $N_0(0.001)=6188$. In each case the binding
condition is $\kappa_h\le\frac12$.

**Count** [proved, §6]. $N(g)\ge m(m-1)+2m'(\rho_n-1)^+$, with
$\rho_n\ge\frac n\pi\big(I(\eta)-n^{-1/2}\big)-1-\frac1{4\pi}\log\frac{(1+1/n)^2}q$ and
$I(\eta)=\int_{\theta_a}^{\theta_1}\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta$.

---------------------------------------------------------------------------------------------------------------------------

## 2. One-dimensional tools with explicit constants

**Lemma B (Bernstein in coordinates)** [proved]. Let $f\in\mathcal H_n$ and $a,b\ge0$. Then
$|\partial_\theta^a\partial_\varphi^bf(\theta,\varphi)|\le n^{a+b}\|f\|_\infty$ for $\theta\in(0,\pi)$, $\varphi\in\mathbb R$.
For $0\le\mu\le n$, $p_n^\mu$ is a trigonometric polynomial of degree $\le n$ in $\theta$, and
$|(p_n^\mu)^{(a)}(\theta)|\le n^a\omega$ for all $\theta\in\mathbb R$, where $\omega=\sqrt{n+\frac12}$. Consequently
$\|Y\|_\infty,\|h\|_\infty\le\omega$ and $\|E\|_\infty=1$.

*Proof.* Bernstein's inequality: a real trigonometric polynomial $T$ of degree $\le n$ satisfies $\|T'\|_\infty\le n\|T\|_\infty$.
(1) For fixed $\theta$, $\varphi\mapsto f(\theta,\varphi)$ is the restriction of a polynomial of degree $\le n$ in $(x,y,z)$
to the circle $(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, hence a trigonometric polynomial of degree $\le n$
in $\varphi$ with sup $\le\|f\|_\infty$. Moreover $\partial_\varphi=x\partial_y-y\partial_x$ commutes with $\Delta$ and
preserves degree, so $\partial_\varphi^bf\in\mathcal H_n$ and $\|\partial_\varphi^bf\|_\infty\le n^b\|f\|_\infty$.
(2) For fixed $\varphi$, $\theta\mapsto(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, $\theta\in\mathbb R$,
parametrises a great circle. So $\theta\mapsto\partial_\varphi^bf$ along it is a trigonometric polynomial of degree $\le n$
that agrees with $\partial_\varphi^bf(\theta,\varphi)$ for $\theta\in(0,\pi)$; Bernstein in $\theta$ gives the first claim.
(3) $p_n^\mu(\theta)=c\,\sin^\mu\theta\,P_n^{(\mu)}(\cos\theta)$, where $P_n^{(\mu)}$ is the $\mu$-th derivative of the
Legendre polynomial (degree $n-\mu$). This is a trigonometric polynomial of degree $\le n$. Its values on $\mathbb R$ are $\pm$
its values on $[0,\pi]$ (it is $2\pi$-periodic and $p(-\theta)=(-1)^\mu p(\theta)$). By the addition theorem
$|p_n^\mu|\le\sqrt{(2n+1)/2}=\omega$ on $[0,\pi]$ (`constructor_A.md` §5.1); Bernstein gives the derivative bound. $\square$

**Fact Z (zero spacing)** [proved]. For every $\mu$, consecutive zeros of $p_n^\mu$ in $(0,\pi)$ are at distance
$\ge\pi/(n+\frac12)$. *Proof.* $Q\le(n+\frac12)^2$. If $u(\vartheta)=0$, Sturm comparison with
$v=\sin((n+\frac12)(\theta-\vartheta))$ shows that $v$ vanishes in $(\vartheta,\vartheta']$ when $\vartheta'$ is the next zero of $u$. $\square$

**Lemma A$^*$ (explicit forbidden-zone decay)** [proved]. Let $\mu=m=n/2$, $n\ge2$, and $0<\theta\le\theta_c$. Then
$$p_n^m(\theta)\le\sqrt{\frac{2n+1}{4\sin\theta}}\;e^{\Delta_n(\theta)}\,e^{-nS(\theta)},\qquad
\Delta_n(\theta)=\Big(1+\frac1{4n}\Big)\log\sqrt3+\frac1{2n}\,\mathrm{arccosh}\frac{\cot\theta}{\sqrt3}
+\frac{n\sqrt{4n+5}}{2\sqrt3\,\sqrt{n^2-1}\,(2n-1)} .$$
Put $\Delta_n:=\Delta_n(\arcsin\mu')$. Then $\Delta_n(\theta)\le\Delta_n$ for $\theta\in[\arcsin\mu',\theta_c]$.
$\Delta_n$ is decreasing in $n$ ($n\ge4$; each of the three terms is), and $\Delta_{1008}=0.56027$,
$\Delta_{2268}=0.5562$, $\Delta_{6188}=0.5533$. This makes the unspecified constant in Lemma A(iii) of
`constructor_A.md` explicit.

*Proof.* Let $s=\sqrt{-Q}$ on $(0,\theta_c]$. By Lemma A(i), $u(\theta)\le u(\theta_c)\exp(-\int_\theta^{\theta_c}s)$, and
$u(\theta_c)=\sqrt{\sin\theta_c}\,p(\theta_c)\le\sqrt{1/2}\,\omega=\sqrt{(2n+1)/4}$ (Lemma B; $\sin\theta_c<\frac12$). Since
$p=u/\sqrt{\sin\theta}$, it remains to show that $\int_\theta^{\theta_c}s\ge nS(\theta)-\Delta_n(\theta)$.
- *Step 1.* $n^2\sigma^2-s^2=\frac{n^2}{4\sin^2t}-n^2-\frac{n^2/4-1/4}{\sin^2t}+(n+\frac12)^2=\frac1{4\sin^2t}+n+\frac14$,
  so $0\le n\sigma-s\le\frac{1/(4\sin^2t)+n+1/4}{n\sigma}$ on $(0,\theta_c]$ (where $\sigma>0$).
- *Step 2.* Two exact integrals:
  - $\int_0^{\pi/6}\frac{dt}{\sigma}=\int_0^{\pi/6}\frac{2\sin t\,dt}{\sqrt{4\cos^2t-3}}=\big[\mathrm{arccosh}\frac{2x}{\sqrt3}\big]_{\sqrt3/2}^1=\log\sqrt3$
    (substitute $x=\cos t$);
  - $\int_\theta^{\pi/6}\frac{dt}{4\sin^2t\,\sigma}=\int_\theta^{\pi/6}\frac{dt}{2\sin t\sqrt{1-4\sin^2t}}=\int_{\sqrt3}^{\cot\theta}\frac{du}{2\sqrt{u^2-3}}=\frac12\mathrm{arccosh}\frac{\cot\theta}{\sqrt3}$
    (substitute $u=\cot t$, so $1-4\sin^2t=\frac{u^2-3}{1+u^2}$ and $dt=-\frac{du}{1+u^2}$).

  Since the integrand of Step 1 is positive on $(0,\pi/6)$, extending the range from $[\theta,\theta_c]$ to
  $[\theta,\pi/6]$ only increases the bound. Hence
  $\int_\theta^{\theta_c}(n\sigma-s)\le(1+\frac1{4n})\log\sqrt3+\frac1{2n}\mathrm{arccosh}\frac{\cot\theta}{\sqrt3}$.
- *Step 3.* $n\int_\theta^{\theta_c}\sigma=nS(\theta)-n\int_{\theta_c}^{\pi/6}\sigma$, and since $\sigma$ is decreasing,
  $n\int_{\theta_c}^{\pi/6}\sigma\le n(\frac\pi6-\theta_c)\sigma(\theta_c)$. Here:
  - $\sigma(\theta_c)^2=\frac{(2n+1)^2}{4(n^2-1)}-1=\frac{4n+5}{4(n^2-1)}$;
  - $\frac\pi6-\theta_c\le\frac2{\sqrt3}(\frac12-\sin\theta_c)$ (mean value theorem for $\arcsin$ on $[\sin\theta_c,\frac12]$);
  - $\frac12-\sin\theta_c=\frac{n+5/4}{(2n+1)(n+\frac12+\sqrt{n^2-1})}\le\frac1{2(2n-1)}$. This follows from
    $\sqrt{n^2-1}\ge n-\frac1n$, since $2(2n-1)(n+\frac54)=4n^2+3n-\frac52\le4n^2+3n-\frac32-\frac1n\le(2n+1)(2n+\frac12-\frac1n)$.

  So $n\int_{\theta_c}^{\pi/6}\sigma\le\frac{n\sqrt{4n+5}}{2\sqrt3\sqrt{n^2-1}(2n-1)}$.

Combining Steps 1–3 with $s=n\sigma-(n\sigma-s)$ gives the claim. Finally, $\cot$ is decreasing, which gives
$\Delta_n(\theta)\le\Delta_n$. $\square$

**Lemma A$''$** [proved]. For $\mu=m=n/2$, $n\ge4$, and $\theta\in(0,0.1]$:
$|p''(\theta)|\le\frac{(n+2)^2}{4\sin^2\theta}\,p(\theta)$.
*Proof.* The Ferrers equation reads $p''=-\cot\theta\,p'+(\frac{m^2}{\sin^2\theta}-n(n+1))p$. On $(0,0.1]$ we have
$m^2/\sin^2\theta\ge25n^2>n(n+1)$, $p>0$ (Lemma A(i)), and $|p'|\le\frac{n+4}{2\sin\theta}p$ (Lemma A(ii)). So
$|p''|\le\big(\frac{n+4}2+\frac{n^2}4\big)\frac p{\sin^2\theta}\le\frac{(n+2)^2}{4\sin^2\theta}p$, because
$n^2+2n+8\le(n+2)^2$ for $n\ge2$. $\square$

**Lemma P$^*$ (band: explicit first zero and Prüfer on the symmetric interval)** [proved]. Let $\mu=m=n/2$, $n$ even,
$n\ge41$. Let $\tau_1<\dots<\tau_m$ be the zeros of $p=p_n^m$ in $(0,\pi)$ and $J=[\tau_1,\pi-\tau_1]$.
1. $\tau_1<\pi/4$ and $Q(\tau_1)^{3/2}\ge\frac\pi2(n^2-1)$.
2. $\tau_m=\pi-\tau_1$, $\kappa_J\le\frac1{2\pi}$, and $F\ge F(\frac\pi2)\ge\frac1\pi$ on $J$.
3. $|p'(\tau_i)|\ge\beta_*=\pi^{-1/2}(\frac\pi2(n^2-1))^{1/3}$ for every $i$.
4. If $\theta\in[\tau_i+\frac r2,\tau_{i+1}-\frac r2]$ with $1\le i\le m-1$ and $0<r\le\frac\pi{4(n+1)}$, then
   $|p(\theta)|\ge\pi^{-3/2}(1-\frac1{2\pi})(\frac\pi2(n^2-1))^{1/3}\,r$. With $r=r_b$, this is $\beta_2$.

*Proof.*
1. Let $\alpha=\arcsin0.6$ ($>\theta_c$, as $\sin\theta_c<\frac12$). On $[\alpha,\pi/4]$, $Q\ge K:=Q(\alpha)=(n+\frac12)^2-\frac{n^2-1}{1.44}$.
   For $n=41$, $\sqrt K\,(\frac\pi4-\alpha)=23.571\times0.14190=3.345>\pi$, and $K$ increases with $n$
   ($\frac{dK}{dn}=2n+1-\frac{2n}{1.44}>0$). So $\alpha+\pi/\sqrt K<\pi/4$.

   Suppose $u$ had no zero in $(\alpha,\alpha+\pi/\sqrt K)$; say $u>0$ there. Let $v=\sin(\sqrt K(\theta-\alpha))$ and
   $W=u'v-uv'$. Then $W'=(K-Q)uv<0$ on the open interval, while $W(\alpha)=-\sqrt Ku(\alpha)\le0$ and
   $W(\alpha+\pi/\sqrt K)=\sqrt Ku(\alpha+\pi/\sqrt K)\ge0$: a contradiction. Since $u$ has no zero in $(0,\theta_c]$
   (Lemma A(i)), $\tau_1<\pi/4$.

   $Q'=2(\mu^2-\frac14)\cos\theta/\sin^3\theta$ is decreasing on $(0,\pi/2)$, with $Q'(\pi/4)=n^2-1$. By Lemma P(iii),
   first part, $Q(\tau_1)^{3/2}\ge\frac\pi2Q'(\tau_1)\ge\frac\pi2(n^2-1)$.
2. $n-m=m$ is even, so $p(\pi-\theta)=p(\theta)$, and $u$, $Q$, $F$ are symmetric about $\pi/2$. The zeros in $(0,\pi)$ are
   $\tau_1,\dots,\tau_m$, with no zero in $(0,\theta_c]\cup[\pi-\theta_c,\pi)$, so $\tau_m=\pi-\tau_1$.

   By symmetry $\kappa_J=\kappa_{[\tau_1,\pi/2]}\le\frac1{2\pi}$ (Lemma P(iii)). $F'=-u'^2Q'/Q^2$ is $\le0$ on
   $[\tau_1,\frac\pi2]$ and $\ge0$ on $[\frac\pi2,\pi-\tau_1]$, so $\min_JF=F(\frac\pi2)\ge\frac1\pi$ (Lemma P(i)).
   Since $Q\ge Q(\tau_1)>0$ on $J$, the modified Prüfer substitution and the proofs of Lemma P(ii)(b), (c) apply verbatim
   on $J$.
3. By Lemma P(ii)(b) on $J$: $|p'(\tau_i)|=|u'(\tau_i)|/\sqrt{\sin\tau_i}\ge|u'(\tau_i)|=F^{1/2}Q^{1/2}\ge\pi^{-1/2}Q(\tau_1)^{1/2}\ge\beta_*$.
4. By Lemma P(ii)(c) on $J$, with $d(\theta)\ge r/2$ ($\partial J$ consists of zeros):
   $|p|\ge|u|\ge\frac2\pi\pi^{-1/2}\min\{\frac\pi2,(1-\frac1{2\pi})Q(\tau_1)^{1/2}\frac r2\}$. The minimum is the second
   entry, because $Q^{1/2}\le n+\frac12$ and $r\le\frac\pi{4(n+1)}$. $\square$

**Lemma P$_h$ (cap: slope and amplitude of $p_h=p_n^{m'}$)** [proved]. Let $n\ge4$, $0<\eta<\theta_1-\arcsin\mu'$,
$J_h=[\arcsin\mu'+\eta/2,\pi/2]$, and $q(\theta)=1-\mu'^2/\sin^2\theta$ (increasing). Then:
1. $J_h\subset(\theta_c(m'),\pi/2]$, $Q_{n,m'}\ge n^2q(\theta)$ on $J_h$, $\kappa_{J_h}\le\kappa_h=\frac{14}{nq_2^{3/2}}$, and
   $F\ge\frac1\pi$ on $J_h$.
2. $|p_h'(\vartheta)|\ge\beta'_*=\pi^{-1/2}nq^{1/2}$ at every zero $\vartheta\in I_n$.
3. If $\kappa_h<1$, $\vartheta_i<\vartheta_{i+1}$ are consecutive zeros in $I_n$, $0<r\le\min\{\eta,\frac\pi{4(n+1)}\}$, and
   $\theta\in[\vartheta_i+\frac r2,\vartheta_{i+1}-\frac r2]$, then $|p_h(\theta)|\ge\pi^{-3/2}(1-\kappa_h)nq_2^{1/2}\,r$.
   With $r=r_c$, this is $\beta_2^c$.

*Proof.*
1. $\sin\theta_c(m')=\sqrt{m'^2-1/4}/(n+\frac12)<\mu'$. Next, $Q=(n+\frac12)^2-(m'^2-\frac14)/\sin^2\theta\ge n^2-n^2\mu'^2/\sin^2\theta$.
   On $J_h$, $\sin\theta\ge\mu'$ and $q\ge q_2$, so
   $|Q'|/(4Q^{3/2})\le\frac{2n^2\mu'^2/\sin^3\theta}{4n^3q_2^{3/2}}\le\frac{1/\mu'}{2nq_2^{3/2}}=\kappa_h$.
   Finally, $F\ge F(\pi/2)\ge1/\pi$ by Lemma P(i) ($m'\le n/2$).
2. Lemma P(ii)(b): $|p_h'(\vartheta)|\ge|u'(\vartheta)|=F^{1/2}Q(\vartheta)^{1/2}\ge\pi^{-1/2}nq(\vartheta)^{1/2}\ge\pi^{-1/2}nq^{1/2}$,
   since $\vartheta\ge\theta_a$.
3. Lemma P(ii)(c) on $J_h$. Here $d(\theta)\ge r/2$, because the distance to $\partial J_h$ is $\ge\eta/2\ge r/2$, and
   $\min_{J_h}\sqrt Q\ge nq_2^{1/2}$. $\square$

---------------------------------------------------------------------------------------------------------------------------

## 3. Lemma T0: the abstract tube lemma

**Data.**
- $n\ge4$, $A>0$, and $\nu\in\mathbb N$ with $\lambda:=n/\nu\in\mathbb N$.
- A trigonometric polynomial $a(\theta)$ of degree $\le n$ with $\sup_{\mathbb R}|a|\le\omega$.
- Consecutive simple zeros $\vartheta_1<\dots<\vartheta_K$ of $a$ in $(0,\pi)$, $K\ge2$, with no other zero of $a$ in
  $[\vartheta_1,\vartheta_K]$, and $\vartheta_{i+1}-\vartheta_i\ge\pi/(n+\frac12)$.
- $\varphi_j=\frac{(2j+1)\pi}{2\nu}$ ($j\in\mathbb Z/2\nu$), $F:=A\,a(\theta)\cos\nu\varphi$, $G:=F+P$ with $P$
  real-analytic on $\Omega:=[\vartheta_1-r,\vartheta_K+r]\times\mathbb S^1$.
- Crossings $c_{ij}=(\vartheta_i,\varphi_j)$; cells $R_{ij}=[\vartheta_i,\vartheta_{i+1}]\times[\varphi_j,\varphi_{j+1}]$
  ($1\le i<K$); edges $\{\vartheta_i\}\times[\varphi_j,\varphi_{j+1}]$ (parallel) and
  $[\vartheta_i,\vartheta_{i+1}]\times\{\varphi_j\}$ (meridian).
- Positive numbers $r,\beta,\beta_2,\pi_1,\pi_\theta,\pi_\varphi$, and a sign $s\in\{\pm1\}$.
- Balls $B_{ij}=\{(\theta-\vartheta_i)^2+(\varphi-\varphi_j)^2/\lambda^2<r^2\}$ (the chart at $c_{ij}$ with ratio $\lambda$).
- Tubes $T^\parallel_{ij}=\{|\theta-\vartheta_i|\le\frac r2,\ \frac{\lambda r}2\le\varphi-\varphi_j\le\frac\pi\nu-\frac{\lambda r}2\}$ and
  $T^\perp_{ij}=\{\frac r2\le\theta-\vartheta_i\le\vartheta_{i+1}-\vartheta_i-\frac r2,\ |\varphi-\varphi_j|\le\frac{\lambda r}2\}$.

In the chart at $c=c_{ij}$, $F=A\,a(\vartheta_i+z_1)\cos(\nu\varphi_j+s_c\nu\lambda z_2)$. Hence
$\partial_{z_1}^2F(0)=\partial_{z_2}^2F(0)=0$ and $\partial_{z_1}\partial_{z_2}F(0)=-s_cAn\,a'(\vartheta_i)\sin\nu\varphi_j$.
We choose $s_c$ so that this equals $\sigma_c:=An|a'(\vartheta_i)|>0$. Third derivatives:
$|\partial_{z_1}^{k}\partial_{z_2}^{l}F|=A\,n^l|a^{(k)}|\,|\mathrm{trig}|\le An^{k+l}\omega$ (Lemma B), so
$\|D^3F\|\le2\sqrt2\,An^3\omega=:M_A$. (A trilinear form whose 8 entries are bounded by $K$ has norm
$\le K\|u\|_1\|v\|_1\|w\|_1\le2\sqrt2K$ on unit vectors.)

**Hypotheses.**
- (T0.1) *Crossings.* For all $i,j$: $\mathrm{sign}\,P(c_{ij})=s$, and (D1)–(D5) of Lemma D hold for $(F,P)$ in the chart
  at $c_{ij}$ with radius $r$.
- (T0.2) *Scales.* $r\le\frac\pi{4(n+1)}$; $|a'(\vartheta_i)|\ge\beta$ for all $i$; $40\sqrt2\,n^2\omega\,r\le\beta$.
- (T0.3) *Amplitude.* $|a|\ge\beta_2$ on $[\vartheta_i+\frac r2,\vartheta_{i+1}-\frac r2]$, $1\le i<K$.
- (T0.4) *Perturbation.* On $\Omega$: $|P|\le\pi_1$, $|\partial_\theta P|\le\pi_\theta$, $|\partial_\varphi P|\le\pi_\varphi$.
- (T0.5) *Domination.*
  (P1) $2\pi_\theta\le\frac{A\beta nr}{2\pi}$; (P2) $\pi_1<0.495\,A\beta r\cdot\frac{nr}\pi$;
  (P3) $4\pi\big(\frac{\pi\pi_1}r+\lambda\pi_\varphi\big)<A\beta nr$;
  (M1) $2\pi_\varphi\le\frac{A\nu\beta_2}2$; (M2) $\pi_1<\frac{A\beta_2nr}\pi$;
  (M3) $4\big(\frac{n\omega\pi_1}{\beta_2}+\pi_\theta\big)<nA\beta_2$.

**Lemma T0** [proved]. Under (T0.1)–(T0.5):
1. *Lower bounds.*
   - (L1) On $T^\parallel_{ij}$: $|\partial_\theta F|\ge\frac{A\beta nr}{2\pi}$, and on its long sides
     $|F|\ge0.495A\beta r\frac{nr}\pi$.
   - (L2) On $T^\perp_{ij}$: $\frac{|\partial_\varphi F|}{\sin\theta}\ge|\partial_\varphi F|\ge\frac{A\nu\beta_2}2$, and on its
     long sides $|F|\ge\frac{A\beta_2nr}\pi$.
   - (L3) On $R_{ij}\setminus(\bigcup T\cup\bigcup B)$: $|F|\ge\frac{A\beta_2nr}\pi$.
2. *Tube arcs.* $Z(G)\cap T^\parallel_{ij}=\{\theta=\vartheta_i+f(\varphi)\}$ with $f\in C^1$, $|f|<\frac r2$,
   $|f'|<\frac1\lambda$. $Z(G)\cap T^\perp_{ij}=\{\varphi=\varphi_j+f(\theta)\}$ with $|f|<\frac{\lambda r}2$, $|f'|<\lambda$.
   Also $Z(G)\cap R_{ij}\subset\bigcup T\cup\bigcup B$.
3. *Matching.* Each tube arc meets the boundary of each of its two end balls exactly once, at the point of Lemma D(b) near
   the half-axis of its edge. Its part outside the two open end balls is one compact arc $\sigma_e\subset\mathrm{int}\,T_e$.
4. *Components.* Let $R$ be a cell with $sF<0$ in its interior. For each corner $c$ of $R$, let $A_c$ be the arc of
   Lemma D(c) in $\bar B_c$ that joins the two Lemma D(b) points on the edges of $R$ (it exists, see the proof). Then
   $\Gamma_R:=\bigcup_{e\subset\partial R}\sigma_e\cup\bigcup_cA_c$ is a Jordan curve and a connected component of $Z(G)$,
   and $\Gamma_R\cap\Gamma_{R'}=\emptyset$ for $R\neq R'$.

*Proof.*

*Step 0 (elementary facts).*
- (e1) For $\varphi\in[\varphi_j,\varphi_{j+1}]$:
  $|\cos\nu\varphi|=|\sin\nu(\varphi-\varphi_j)|\ge\frac2\pi\nu\min(\varphi-\varphi_j,\varphi_{j+1}-\varphi)$. So
  $|\cos\nu\varphi|\ge\frac{nr}\pi$ on the $\varphi$-range of $T^\parallel_{ij}$, since $\nu\lambda r/2=nr/2$. Likewise
  $|\cos\nu\varphi|=\sin\frac{nr}2\ge\frac{nr}\pi$ at $\varphi=\varphi_j\pm\frac{\lambda r}2$.
- (e2) For $|\varphi-\varphi_j|\le\frac{\lambda r}2$: $|\sin\nu\varphi|=\cos\nu(\varphi-\varphi_j)\ge\cos\frac{nr}2\ge\frac12$,
  as $\frac{nr}2\le\frac\pi8$ by (T0.2).
- (e3) By Lemma B, $|a''|\le n^2\omega$. Hence for $|\theta-\vartheta_i|\le\frac r2$:
  $|a'(\theta)|\ge|a'(\vartheta_i)|-\frac{n^2\omega r}2\ge(1-\frac1{80\sqrt2})|a'(\vartheta_i)|\ge\frac\beta2$, using (T0.2).
  So $a$ is strictly monotone on $[\vartheta_i-\frac r2,\vartheta_i+\frac r2]$, and
  $|a(\vartheta_i\pm\frac r2)|\ge|a'(\vartheta_i)|\frac r2-\frac{n^2\omega r^2}8\ge(1-\frac1{160\sqrt2})|a'(\vartheta_i)|\frac r2\ge0.495\,\beta r$,
  with opposite signs at the two ends.
- (e4) Neighbouring crossings are at chart distance $\ge\min\{\frac\pi{n+1/2},\frac\pi n\}>4r$. So the balls are pairwise
  disjoint. The zero set of $F$ in $B_c$ consists of the two axes, so the four sectors of $B_c$ are quadrants on which
  the sign of $F$ alternates.

*Step 1 (parallel tubes, (L1)).* Fix $\varphi$ in the $\varphi$-range of $T^\parallel_{ij}$ and consider the normal
segment $|\theta-\vartheta_i|\le\frac r2$.
- By (e1) and (e3), $|\partial_\theta F|=A|a'(\theta)||\cos\nu\varphi|\ge\frac{A\beta nr}{2\pi}$, which is (L1).
- By (P1), $|\partial_\theta P|\le\pi_\theta\le\frac{A\beta nr}{4\pi}$, so $|\partial_\theta G|\ge\frac{A\beta nr}{4\pi}>0$.
- At the two ends, $|F|\ge0.495A\beta r\frac{nr}\pi>\pi_1\ge|P|$ (P2), with opposite signs.

So $G$ has exactly one zero on the segment, $\theta=\vartheta_i+f(\varphi)$ with $|f|<\frac r2$. By the implicit function
theorem $f\in C^1$ and $f'=-\partial_\varphi G/\partial_\theta G$. On the graph, $|F|=|P|\le\pi_1$, so
$A|a(\theta)|\le\pi_1/|\cos\nu\varphi|\le\frac{\pi\pi_1}{nr}$. Hence
$|\partial_\varphi G|\le A\nu|a(\theta)|+\pi_\varphi\le\frac{\pi\pi_1}{\lambda r}+\pi_\varphi$, and the chart slope is
$$\Big|\frac{dz_1}{dz_2}\Big|=\lambda|f'|\le\frac{4\pi(\pi\pi_1/r+\lambda\pi_\varphi)}{A\beta nr}<1\qquad\text{(P3)}.$$

*Step 2 (meridian tubes, (L2)).* Fix $\theta\in[\vartheta_i+\frac r2,\vartheta_{i+1}-\frac r2]$ and consider the segment
$|\varphi-\varphi_j|\le\frac{\lambda r}2$.
- By (T0.3) and (e2), $|\partial_\varphi F|=A\nu|a(\theta)||\sin\nu\varphi|\ge\frac{A\nu\beta_2}2$, which is (L2) (and
  $\sin\theta\le1$).
- By (M1), $|\partial_\varphi P|\le\pi_\varphi\le\frac{A\nu\beta_2}4$.
- At the ends, $|F|=A|a(\theta)|\sin\frac{nr}2\ge\frac{A\beta_2nr}\pi>\pi_1$ (M2), with opposite signs, since
  $\cos(\nu\varphi_j\pm x)=\mp\sin(\nu\varphi_j)\sin x$.

So there is exactly one zero, $\varphi=\varphi_j+f(\theta)$, with $|f|<\frac{\lambda r}2$ and $f\in C^1$. On the graph,
$|\cos\nu\varphi|\le\pi_1/(A\beta_2)$, so $|\partial_\theta G|\le A|a'||\cos\nu\varphi|+\pi_\theta\le\frac{n\omega\pi_1}{\beta_2}+\pi_\theta$
(Lemma B), while $\lambda|\partial_\varphi G|\ge\lambda\frac{A\nu\beta_2}4=\frac{nA\beta_2}4$. Hence
$$\Big|\frac{dz_2}{dz_1}\Big|=\frac{|f'|}\lambda\le\frac{4(n\omega\pi_1/\beta_2+\pi_\theta)}{nA\beta_2}<1\qquad\text{(M3)}.$$

*Step 3 (cores, (L3)).* Let $x=(\theta,\varphi)\in R_{ij}$, $d_\theta=\min(\theta-\vartheta_i,\vartheta_{i+1}-\theta)$, and
$d_\varphi=\min(\varphi-\varphi_j,\varphi_{j+1}-\varphi)/\lambda$.
- If $d_\theta\ge\frac r2$ and $d_\varphi\ge\frac r2$: by (T0.3) and (e1), $|F(x)|\ge A\beta_2\frac{nr}\pi>\pi_1\ge|P(x)|$
  (M2), so $G(x)\ne0$.
- If $d_\theta<\frac r2\le d_\varphi$, then $x$ lies in a parallel tube; if $d_\varphi<\frac r2\le d_\theta$, in a
  meridian tube.
- If both are $<\frac r2$, then $x$ is within chart distance $r/\sqrt2$ of a corner, so it lies in a ball.

*Step 4 (matching).* Take $T^\parallel_{ij}$, with end crossings $c=c_{ij}$ and $c^+=c_{i,j+1}$, and the chart at $c$ with
$s_c=+1$ (the ball does not depend on $s_c$). By Step 1, the arc is $\{(\tilde f(z_2),z_2):\frac r2\le z_2\le\frac\pi n-\frac r2\}$
with $|\tilde f|<\frac r2$ and $|\tilde f'|<1$. Then
$\frac d{dz_2}(\tilde f^2+z_2^2)=2(z_2+\tilde f\tilde f')>2(z_2-\frac r2)\ge0$ and
$\frac d{dz_2}\big(\tilde f^2+(\frac\pi n-z_2)^2\big)<0$. The arc starts inside $B_c$ ($|z|^2<\frac{r^2}2$ at
$z_2=\frac r2$), is outside both balls at $z_2=\frac\pi{2n}\ge2r$, and ends inside $B_{c^+}$. So:
- the arc meets $\partial B_c$ exactly once, at a point $x_c$ with $|z(x_c)|=r$ and $|z_1(x_c)|<\frac r2$, i.e. at angle
  $<\pi/6$ from the half-axis $\{z_1=0,z_2>0\}$ of this edge;
- likewise it meets $\partial B_{c^+}$ exactly once, at a point $x_{c^+}$;
- $\sigma_e:=\mathrm{arc}\setminus(B_c\cup B_{c^+})$ is a single compact arc from $x_c$ to $x_{c^+}$, contained in
  $\mathrm{int}\,T^\parallel_{ij}$ (on it, $|\tilde f|<\frac r2$ and $\frac r2<z_2<\frac\pi n-\frac r2$).

Since $x_c\in Z(G)\cap\partial B_c$, it is one of the four points of Lemma D(b). These lie within $0.13$ of the four
half-axes, and $\frac\pi6+0.13<\frac\pi2$, so $x_c$ is the Lemma D(b) point on the half-axis of this edge. Meridian tubes
are identical, with $z_1\in[\frac r2,\ell-\frac r2]$ and $\ell=\vartheta_{i+1}-\vartheta_i>4r$ (e4).

*Step 5 (components).* Let $c$ be a corner of $R$; by (e4), $R$ occupies a $(-s)$-quadrant of $B_c$. By Lemma D(b), (c),
$Z(G)\cap\bar B_c$ is the union of two disjoint arcs. They meet $\partial B_c$ only at their endpoints, which are the four
points $x_1,\dots,x_4$ of Lemma D(b), in cyclic order near the half-axes at angles $0,\frac\pi2,\pi,\frac{3\pi}2$. Two
disjoint arcs in a disc pair four boundary points without crossing, so the pairing is $\{x_1x_2,x_3x_4\}$ or
$\{x_2x_3,x_4x_1\}$; the arc joining two consecutive points cuts off the quadrant between them.

Suppose an arc $\alpha$ cut off an $s$-quadrant. That quadrant contains one of the boundary points $\pm y$,
$y=r(1,s)/\sqrt2$, strictly inside the boundary arc between the endpoints of $\alpha$. By the Jordan curve theorem,
$\bar B_c\setminus\alpha$ has two components, which separate $y$ from $-y$. But the proof of Lemma D(c) shows that the
diagonal $\Lambda=\{\xi(1,s)/\sqrt2:|\xi|\le r\}$ lies in $\{sG>0\}$, so $\Lambda$ joins $y$ to $-y$ without meeting
$Z(G)\supset\alpha$, a contradiction. Hence both arcs cut off the $(-s)$-quadrants. The arc $A_c$ joins the Lemma D(b)
points $x_{c,e},x_{c,e'}$ on the two edges $e,e'$ of $R$ at $c$; call the other arc $A'_c$.

*$\Gamma_R$ is a Jordan curve.* $\Gamma_R$ consists of 8 arcs ($\sigma_e$ joins $x_{c,e}$ to $x_{c',e}$; $A_c$ joins
$x_{c,e}$ to $x_{c,e'}$), glued cyclically at the 8 points $x_{c,e}$. Apart from the gluing points, the arcs are pairwise
disjoint, because:
- $\sigma_e\subset\mathrm{int}\,T_e\setminus\bigcup B$;
- $A_c\subset\bar B_c$ meets $\partial B_c$ only at its endpoints, and the balls are disjoint;
- tubes of different edges meet only inside balls. Two perpendicular edges at $c$ have
  $T^\parallel\cap T^\perp\subset\{|z_1|=|z_2|=\frac r2\}\subset B_c$; opposite edges at $c$ have disjoint tubes; edges
  with no common corner are separated by $\ge\frac\pi{n+1/2}-r$ in $\theta$ or by $\ge\frac\pi\nu-\lambda r$ in $\varphi$.

*$\Gamma_R$ is open in $Z(G)$.* Let $x\in\Gamma_R$.
- If $x\in\sigma_e\setminus\partial B$: $V=\mathrm{int}\,T_e\setminus\bigcup\bar B$ is an open neighbourhood of $x$, and by
  item 2, $Z(G)\cap V\subset\sigma_e$.
- If $x\in A_c\cap B_c$: $V=B_c\setminus A'_c$ is open ($A'_c$ is compact and disjoint from $A_c$), and
  $Z(G)\cap V=A_c\cap B_c$.
- If $x=x_{c,e}$: choose an open disc $V\ni x$ inside $\mathrm{int}\,T_e$, disjoint from $A'_c$ and from the other balls.
  Then $Z(G)\cap V$ is contained in the tube arc. Its points outside $B_c$ lie in $\sigma_e$, and its points in $\bar B_c$
  lie in $(A_c\cup A'_c)\setminus A'_c=A_c$.

$\Gamma_R$ is compact, hence closed. So $\Gamma_R$ is a connected, open and closed subset of $Z(G)$: a connected component.

*Distinct cells.* Each edge separates a cell with $F>0$ from one with $F<0$, so distinct $(-s)$-cells $R\ne R'$ share no
edge. For an edge $e$ of $R$, the point of the tube arc at the middle of $e$ (chart coordinate $\frac\pi{2n}$, resp.
$\frac\ell2$, along $e$) lies in $\sigma_e\subset\Gamma_R$. It belongs to no other $\sigma_{e'}$ and to no ball, hence not
to $\Gamma_{R'}$. Distinct components are disjoint. $\square$

**Remark (what is used where).** (L1)–(L3) and the slope bounds use only Lemma B, (T0.2), (T0.3) and calculus. The ball
analysis is entirely Lemma D. The topology uses only items 2–3 and Lemma D(c). Nothing global about $Z(G)$ is needed:
each $\Gamma_R$ is certified as a component by data in a neighbourhood of $\bar R$.

---------------------------------------------------------------------------------------------------------------------------

## 4. Part (a): the band

**Data for Lemma T0.** $A=1$, $a=p_n^m$, $\nu=m$, $\lambda=2$, $\vartheta_i=\tau_i$ ($K=m$), $\beta=\beta_*$,
$\beta_2=\frac{1-1/(2\pi)}\pi\beta_*r_b$, $r=r_b$, $\pi_1=\varepsilon+t\omega$, $\pi_\theta=\pi_\varphi=n\pi_1$, $s=+1$,
$\Omega=[\tau_1-r_b,\tau_m+r_b]\times\mathbb S^1$. The standing assumptions are $n\in28\mathbb N$ and $n\ge1008$.

**Structural data** [proved]:
- $a$ is a trigonometric polynomial with $\sup|a|\le\omega$ (Lemma B).
- Its zeros $\tau_i$ are simple, with $|p'(\tau_i)|\ge\beta_*>0$ (Lemma P$^*$.3).
- Consecutive zeros are $\ge\pi/(n+\frac12)$ apart (Fact Z).
- $\sin\tau_i\ge\sin\tau_1>\frac{\sqrt{n^2-1}}{2n+1}\ge\frac12(1-\frac1n)\ge0.4995$ (from (S1), since $\tau_i\in[\tau_1,\pi-\tau_1]$).

**(T0.2)–(T0.4)** [proved].
- (T0.2): $r_b\le\frac\pi{4(n+1)}$ (ratio $4.6\cdot10^{-5}$ at $n=1008$; see the table); $|p'(\tau_i)|\ge\beta_*$
  (Lemma P$^*$.3, as $n\ge41$); $40\sqrt2n^2\omega r_b=\beta_*$ (definition).
- (T0.3): Lemma P$^*$.4 with $r=r_b$.
- (T0.4): $P_{\rm band}\in\mathcal H_n$ with $\|P_{\rm band}\|_\infty\le\varepsilon\|E\|_\infty+t\|h\|_\infty\le\pi_1$, so by
  Lemma B, $|\partial_\theta P_{\rm band}|,|\partial_\varphi P_{\rm band}|\le n\pi_1$ everywhere. *This is the explicit form
  of $\|P_{\rm band}\|_{C^1}\le Cn^{-5}$: $\|P_{\rm band}\|_{C^1}\le(n+1)(n^{-6}+2^{-n}n^{-10}\omega)\le2n^{-5}$.*

**(T0.1): Lemma D at the band crossings** [proved]. Chart at $p=(\tau_i,\varphi_j)$ with ratio 2:
$z=(\theta-\tau_i,\pm(\varphi-\varphi_j)/2)$, $r=r_b$. Then $\sigma=n|p'(\tau_i)|\ge n\beta_*$ and
$M=2\sqrt2n^3\omega$ (§3, with $A=1$). On $B_p$ we have $|\theta-\tau_i|<r_b$, $|\varphi-\varphi_j|<2r_b$, and
$\sin\theta\ge0.4995-r_b>0.49$, so $|\cot\theta|\le\cot(\arcsin0.49-r_b)$.
- (D1) $Mr_b=n\beta_*/20\le\sigma/20$, with equality when $|p'(\tau_i)|=\beta_*$; this is how $r_b$ was chosen.
- (D2) The chart Hessian of $P=P_{\rm band}$ has entries $|\partial_\theta^2P|\le n^2\pi_1$,
  $|\partial_\theta\partial_{z_2}P|=2|\partial_\theta\partial_\varphi P|\le2n^2\pi_1$, and
  $|\partial_{z_2}^2P|=4|\partial_\varphi^2P|\le4n^2\pi_1$ (Lemma B). Its Frobenius norm is $\le5n^2\pi_1$, so
  $\rho\le8n^2\pi_1$, and (D2) follows from $160\,n\pi_1\le\beta_*$.
- (D3) Let $V_b:=\exp(nr_b\cot(\arcsin0.49-r_b))$, which bounds $\sin^n\theta/\sin^n\tau_i$ on $B_p$. Then:
  - $|\partial_\theta E|\le n\sin^{n-1}\theta\le\frac{n}{0.49}V_bE(p)$;
  - $|\partial_{z_2}E|=2n\sin^n\theta|\sin n\varphi|\le2nV_bE(p)\cdot n|\varphi-\varphi_j|\le4n^2r_bV_bE(p)$, because
    $\sin n\varphi_j=0$;
  - $|\nabla_z(th)|\le t(|\partial_\theta h|+2|\partial_\varphi h|)\le3tn\omega\le12n^{-4}\omega\cdot\varepsilon nE(p)$, using
    $E(p)\ge2^{-n}/4$ from (S1).

  So $\gamma\le\varepsilon nE(p)\,g_b$ with $g_b:=V_b(\frac1{0.49}+4nr_b)+12n^{-4}\omega$. Since $E(p)\le1$ and
  $\sigma\ge n\beta_*$, (D3) follows from $20\,\varepsilon g_b\le\beta_*r_b$.
- (D4) $\pi_0=P_{\rm band}(p)\le\frac98\varepsilon E(p)\le\frac98\varepsilon$; it suffices that
  $22.5\,\varepsilon\le n\beta_*r_b^2$.
- (D5) $\pi_0\ge\frac78\varepsilon E(p)$ and $8\gamma^2/\sigma\le8\varepsilon^2n^2E(p)^2g_b^2/(n\beta_*)$; it suffices
  that $64\,\varepsilon ng_b^2\le7\beta_*$.
- Sign: $P_{\rm band}(p)>0$ at every band crossing (S1), so $s=+1$ and the positive faces of $Y$ merge.

**(T0.5): the domination conditions**, specialised ($A=1$, $\nu=m$, $\lambda=2$, $\pi_\theta=\pi_\varphi=n\pi_1$) [proved]:
- (P1) $4\pi\pi_1\le\beta_*r_b$;
- (P2) $\pi_1<0.495\,\beta_*r_b\cdot nr_b/\pi$;
- (P3) $4\pi(\pi\pi_1/r_b+2n\pi_1)<\beta_*nr_b$;
- (M1) $8\pi_1\le\beta_2$;
- (M2) $\pi_1<\beta_2nr_b/\pi$;
- (M3) $4(\omega\pi_1/\beta_2+\pi_1)<\beta_2$.

**The four lower bounds, explicitly** (Lemma T0.1 with these data) [proved]. At $n=1008$:
- on parallel tubes, $|\partial_\theta Y|\ge\frac{\beta_*nr_b}{2\pi}=3.82\cdot10^{-4}$;
- on meridian tubes, $|\partial_\varphi Y|/\sin\theta\ge\frac{m\beta_2}2=1.61\cdot10^{-4}$;
- off tubes and balls, $|Y|\ge\frac{\beta_2nr_b}\pi=7.39\cdot10^{-12}$;
- on the long sides of parallel tubes, $|Y|\ge0.495\beta_*r_b\frac{nr_b}\pi=1.37\cdot10^{-11}$.

These are to be compared with $\pi_1=9.53\cdot10^{-19}$ and $n\pi_1=9.6\cdot10^{-16}$. In general (L1) $\asymp n^{-1/6}$,
(L2) $\asymp n^{-1/6}$, (L3) $\asymp n^{-2}$, against $\|P_{\rm band}\|_{C^1}\le2n^{-5}$.

**Verification of all inequalities for every $n\ge1008$** [proved; numbers from evaluating the closed forms in
`code_A/lemmaT_constants.py`]. Write $\beta_*=c_\beta n^{2/3}(1-n^{-2})^{1/3}$ with $c_\beta=\pi^{-1/2}(\pi/2)^{1/3}=0.6558$,
$\omega=n^{1/2}(1+\frac1{2n})^{1/2}$, and $n^6\pi_1=1+2^{-n}n^{-4}\omega$. Each condition, written as
$\text{LHS}/\text{RHS}\le1$, equals $C\,n^{-a}\Phi_1(n)\Phi_2(n)$. Here $\Phi_1$ is a product of non-increasing factors
($(1-n^{-2})^{-e}$, $(1+\frac1{2n})^{e}$, $(1+\frac1n)$, $n^6\pi_1$, $V_b$, $g_b$, with $e>0$), and $\Phi_2$ collects
the factors $(1-n^{-2})^{e}$ and $(1+\frac1{2n})^{-e}$, which lie in $[0.999,1]$ for $n\ge1008$. Hence each ratio at
$n\ge1008$ is at most $1.001\times$ its value at $n=1008$.

| condition | ratio at $n=1008$ | at $2016$ | at $10080$ | decay exponent $a$ |
|---|---|---|---|---|
| (D2) | $2.3\cdot10^{-15}$ | $4.6\cdot10^{-17}$ | $5.0\cdot10^{-21}$ | $17/3$ |
| (D3) | $1.6\cdot10^{-11}$ | $5.7\cdot10^{-13}$ | $2.4\cdot10^{-16}$ | $29/6$ |
| (D4) | $2.5\cdot10^{-7}$ | $1.5\cdot10^{-8}$ | $2.5\cdot10^{-11}$ | $4$ |
| (D5) | $5.6\cdot10^{-16}$ | $1.1\cdot10^{-17}$ | $1.2\cdot10^{-21}$ | $17/3$ |
| (S1) window $32\omega n^{-4}$ | $9.8\cdot10^{-10}$ | $8.7\cdot10^{-11}$ | $3.1\cdot10^{-13}$ | $7/2$ |
| (P1) | $5.0\cdot10^{-12}$ | $1.8\cdot10^{-13}$ | $7.4\cdot10^{-17}$ | $29/6$ |
| (P2) | $7.0\cdot10^{-8}$ | $4.4\cdot10^{-9}$ | $7.0\cdot10^{-12}$ | $4$ |
| (P3) | $4.3\cdot10^{-7}$ | $2.7\cdot10^{-8}$ | $4.3\cdot10^{-11}$ | $4$ |
| (M1) | $1.2\cdot10^{-11}$ | $4.2\cdot10^{-13}$ | $1.8\cdot10^{-16}$ | $29/6$ |
| (M2) | $1.3\cdot10^{-7}$ | $8.1\cdot10^{-9}$ | $1.3\cdot10^{-11}$ | $4$ |
| (M3) | $3.0\cdot10^{-4}$ | $3.3\cdot10^{-5}$ | $2.0\cdot10^{-7}$ | $19/6$ |
| (H0) $r_b/\frac\pi{4(n+1)}$ | $4.6\cdot10^{-5}$ | $2.6\cdot10^{-5}$ | $6.8\cdot10^{-6}$ | $5/6$ |

The exponents can be read off from $\beta_*\asymp n^{2/3}$, $r_b\asymp n^{-11/6}$, $\beta_2\asymp n^{-7/6}$, and
$\pi_1\asymp n^{-6}$. The ratios at $n=1008\cdot2^k$, $k\le6$, decrease as predicted (last line of
`lemmaT_constants.txt`). (D1) and the identity $40\sqrt2n^2\omega r_b=\beta_*$ hold by definition.

**Conclusion of part (a)** [proved]. All hypotheses of Lemma T0 hold for $n\in28\mathbb N$, $n\ge1008$. Lemma T0 then gives
items 1–5 of Lemma T(a); the slopes in $\varphi$-units are $<1/\lambda=\frac12$ and $<\lambda=2$. The faces $R_{ij}$
($1\le i\le m-1$) with $Y<0$ in their interior are those with $sF<0$, $s=+1$. In each row, $p$ has a constant sign and
$\cos m\varphi$ alternates over the $2m$ intervals, so there are exactly $m$ such faces per row, $m(m-1)$ in all. $\square$

---------------------------------------------------------------------------------------------------------------------------

## 5. Part (b): the caps

Fix $\eta\in(0,\theta_1-\arcsin\mu')$. Recall $\theta_a=\arcsin\mu'+\eta$, $I_n=[\theta_a,\theta_1-n^{-1/2}]$, and
$\Omega_c=[\theta_a-r_c,\theta_{\rm top}]\times\mathbb S^1$ with $\theta_{\rm top}=\theta_1-n^{-1/2}+r_c$. Standing
conditions, all monotone in $n$ (§5.4):
- (C0) $r_c\le\eta/2$;
- (C1) $\kappa_h\le\frac12$;
- (C2) $\theta_a<\theta_1-n^{-1/2}$, i.e. $I_n\ne\emptyset$.

Then $\Omega_c$ has $\theta\in[\arcsin\mu'+\frac\eta2,\theta_{\rm top}]$, $\theta_{\rm top}<\theta_1<0.1<\theta_c(m)$, and
$\sin\theta\ge\mu'$ there.

**Data for Lemma T0.**
- $A=t$, $a=p_h=p_n^{m'}$, $\nu=m'$, $\lambda=28$.
- $\vartheta_1<\dots<\vartheta_{\rho_n}$ are the zeros of $p_h$ in $I_n$ (if $\rho_n\le1$ there is nothing to prove).
- $\beta=\beta'_*$, $\beta_2=\beta_2^c$, $r=r_c$, $\pi_1=\pi_1^c$, $\pi_\theta=\pi_\theta^c$, $\pi_\varphi=\pi_\varphi^c$.
- $s=-1$, $\Omega=\Omega_c$.

**Structural data** [proved]. $p_h$ is a trigonometric polynomial with $\sup|p_h|\le\omega$ (Lemma B). The $\vartheta_i$
are consecutive zeros of $p_h$, they are simple ($|p_h'(\vartheta_i)|\ge\beta'_*$, Lemma P$_h$.2), and they are
$\ge\pi/(n+\frac12)$ apart (Fact Z).

### 5.1 The cap perturbation, explicitly [proved]

Let $(\theta,\varphi)\in\Omega_c$ and $X:=2^{-n}e^{-\sigma_1(\sqrt n-nr_c)}$.
1. $S$ is convex ($S''=-\sigma'>0$), with $S(\theta_1)=\log2$ and $S'(\theta_1)=-\sigma_1$. So
   $S(\theta)\ge\log2+\sigma_1(\theta_1-\theta)\ge\log2+\sigma_1(n^{-1/2}-r_c)$, i.e. $e^{-nS(\theta)}\le X$.
2. Lemma A$^*$ (valid since $\arcsin\mu'\le\theta\le\theta_c$) gives
   $|Y|\le p_n^m(\theta)\le\sqrt{\frac{2n+1}{4\sin\theta}}e^{\Delta_n}e^{-nS(\theta)}\le\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}X$.
3. $|\varepsilon E|\le\varepsilon\sin^n\theta\le\varepsilon2^{-n}e^{-nS(\theta)}$, which is $\le\varepsilon X$.

   Hence $|P_{\rm cap}|\le\pi_1^c=(1+\varepsilon)\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}X$.
4. Lemma A(ii) on $(0,0.1]$ and $|\partial_\theta\sin^n\theta|\le\frac n{\sin\theta}\sin^n\theta$ give
   $|\partial_\theta P_{\rm cap}|\le\frac{n+4}{2\mu'}\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}X+\frac n{\mu'}\varepsilon X\le\frac{n+5}{2\mu'}\pi_1^c=\pi_\theta^c$.
   The last step uses $(n+5)\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}\ge2n$.
5. $|\partial_\varphi P_{\rm cap}|\le mp_n^m+\varepsilon n\sin^n\theta\le n\pi_1^c=\pi_\varphi^c$.

*This is the explicit form of the outline's "$\|P_{\rm cap}\|_{C^1}\le Cn\,e^{-nS(\theta)}$".* Pointwise,
$|P_{\rm cap}|+|\nabla P_{\rm cap}|\le(1+\varepsilon)\big(1+n+\frac{n+5}{2\sin\theta}\big)\sqrt{\frac{2n+1}{4\sin\theta}}\,e^{\Delta_n}e^{-nS(\theta)}$,
so the correct power is $n^{3/2}(\sin\theta)^{-3/2}$, not $n$. On $\Omega_c$:
$\|P_{\rm cap}\|_{C^1}\le\big(1+n+14(n+5)\big)\pi_1^c\le57\,n^{3/2}e^{\Delta_n}2^{-n}e^{-\sigma_1(\sqrt n-nr_c)}$ for $n\ge1008$,
using $(15n+71)(1+\varepsilon)\sqrt{14n+7}\le56.5\,n^{3/2}$.
The extra $\sqrt n$ is irrelevant against $e^{-\sigma_1\sqrt n}$.

### 5.2 Lemma D at the cap crossings (T0.1) [proved]

Chart at $q=(\vartheta_i,\varphi'_j)$, $\vartheta_i\in I_n$, with ratio 28: $z=(\theta-\vartheta_i,\pm(\varphi-\varphi'_j)/28)$,
$r=r_c$. Then $F=th$, $\sigma=tn|p_h'(\vartheta_i)|\ge tn\beta'_*=:\sigma'_*$ (Lemma P$_h$.2), and $M=2\sqrt2tn^3\omega$.
On $B'_q$ we have $|\theta-\vartheta_i|<r_c$, $|\varphi-\varphi'_j|<28r_c$, and $\sin\theta\ge s_c:=\sin(\theta_a-r_c)\ge\mu'$.
Let $\pi_0=|P_{\rm cap}(q)|=p_n^m(\vartheta_i)+\varepsilon\sin^n\vartheta_i$ (by (S2)).
- *Variation.* By Lemma A(ii), $|\log p_n^m(\theta)-\log p_n^m(\vartheta_i)|\le\frac{r_c(n+4)}{2s_c}$; and
  $|\log\sin^n\theta-\log\sin^n\vartheta_i|\le\frac{nr_c}{s_c}$. So $p_n^m(\theta)+\varepsilon\sin^n\theta\le V_c\pi_0$ on
  $B'_q$, with $V_c:=e^{r_c(n+4)/s_c}$.
- (D1) $Mr_c=tn\beta'_*/20=\sigma'_*/20\le\sigma/20$.
- (D3) $|\partial_{z_1}P_{\rm cap}|\le\frac{n+4}{2s_c}p_n^m+\frac n{s_c}\varepsilon\sin^n\theta\le\frac n{s_c}V_c\pi_0$.
  For the other component, $\partial_\varphi Y=-mp_n^m\sin m\varphi$ and $\partial_\varphi E=n\sin^n\theta\sin n\varphi$,
  where $\sin m\varphi'_j=\sin n\varphi'_j=0$; so $|\sin m\varphi|\le28mr_c$ and $|\sin n\varphi|\le28nr_c$. Hence
  $|\partial_{z_2}P_{\rm cap}|=28|\partial_\varphi P_{\rm cap}|\le784n^2r_cV_c\pi_0$. Altogether $\gamma\le G_1\pi_0$
  with $G_1:=V_c(\frac n{s_c}+784n^2r_c)$, and (D3) follows from $G_1\pi_1^c\le\sigma'_*r_c/20$ (since
  $\pi_0\le\pi_1^c$).
- (D2) Using Lemma A$''$, Lemma A(ii), $|\partial_\theta^2\sin^n\theta|\le\frac{n^2}{\sin^2\theta}\sin^n\theta$ and
  $|\partial_\theta\partial_\varphi E|\le\frac{n^2}{\sin\theta}\sin^n\theta$ (and $n^2\le(n+2)^2$,
  $\frac{m(n+4)}2\le(n+2)^2$), the chart Hessian of $P_{\rm cap}$ has entries
  - $|\partial_{z_1}^2P|\le\frac{(n+2)^2}{s_c^2}V_c\pi_0$;
  - $|\partial_{z_1}\partial_{z_2}P|\le28\big(\frac{m(n+4)}{2s_c}p+\frac{n^2}{s_c}\varepsilon\sin^n\big)\le\frac{28(n+2)^2}{s_c}V_c\pi_0$;
  - $|\partial_{z_2}^2P|\le784(m^2p+n^2\varepsilon\sin^n)\le784n^2V_c\pi_0$.

  As $1/s_c\le28$, each entry is $\le784(n+2)^2V_c\pi_0$. The operator norm of a symmetric $2\times2$ matrix is at most
  its maximal absolute row sum, so $\rho\le1568(n+2)^2V_c\pi_0$, and (D2) follows from
  $1568(n+2)^2V_c\pi_1^c\le\sigma'_*/20$.
- (D4) $\pi_0\le\pi_1^c\le\sigma'_*r_c^2/20$.
- (D5) $8\gamma^2/\sigma\le8G_1^2\pi_0^2/\sigma'_*\le\pi_0$, which follows from $8G_1^2\pi_1^c\le\sigma'_*$.
- Sign: $P_{\rm cap}(q)<0$ at every crossing in both caps (S2), so $s=-1$ and the negative cells of $h$ merge.

### 5.3 (T0.2)–(T0.5) [proved]

- (T0.2): $r_c\le\frac\pi{4(n+1)}$ (H0c); $|p_h'(\vartheta_i)|\ge\beta'_*$ (Lemma P$_h$.2); $40\sqrt2n^2\omega r_c=\beta'_*$
  (definition).
- (T0.3): Lemma P$_h$.3 with $r=r_c\le\eta$ (C0) and $1-\kappa_h\ge\frac12$ (C1).
- (T0.4): §5.1.
- (T0.5) ($A=t$, $\nu=m'$, $\lambda=28$):
  - (P1c) $2\pi_\theta^c\le\frac{t\beta'_*nr_c}{2\pi}$;
  - (P2c) $\pi_1^c<0.495\,t\beta'_*r_c\frac{nr_c}\pi$;
  - (P3c) $4\pi(\frac{\pi\pi_1^c}{r_c}+28\pi_\varphi^c)<t\beta'_*nr_c$;
  - (M1c) $2\pi_\varphi^c\le\frac{tm'\beta_2^c}2$;
  - (M2c) $\pi_1^c<\frac{t\beta_2^cnr_c}\pi$;
  - (M3c) $4(\frac{n\omega\pi_1^c}{\beta_2^c}+\pi_\theta^c)<nt\beta_2^c$.

**The four lower bounds for $h$, explicitly** (Lemma T0.1 with $A=t$) [proved]:
- on $T'^\parallel$, $|\partial_\theta(th)|\ge\frac{t\beta'_*nr_c}{2\pi}$;
- on $T'^\perp$, $\frac{|\partial_\varphi(th)|}{\sin\theta}\ge|\partial_\varphi(th)|\ge\frac{tm'\beta_2^c}2$;
- off tubes and balls, $|th|\ge\frac{t\beta_2^cnr_c}\pi$;
- on the long sides of $T'^\parallel$, $|th|\ge0.495\,t\beta'_*r_c\frac{nr_c}\pi$.

Relative to $t$ these are $\asymp_\eta n^{1/2}$, $n^{1/2}$, $n^{-1}$ and $n^{-1}$, respectively. The perturbation sizes
relative to $t$ are $\pi_1^c/t\asymp n^{10.5}e^{-\sigma_1\sqrt n}$ and $\pi_\theta^c/t,\pi_\varphi^c/t\asymp n^{11.5}e^{-\sigma_1\sqrt n}$.

### 5.4 Monotonicity in $n$ and the threshold $N_0(\eta)$ [proved; numbers from closed forms]

Every quantity $\pi^c_\bullet$ carries the factor $2^{-n}$, and so do $t$ and $\sigma'_*$; it cancels in every ratio.
Write each condition as $\text{LHS}/\text{RHS}\le1$. Up to a constant depending on $\eta$, each ratio equals
$n^{a}e^{-\sigma_1\sqrt n}\,\Phi_1(n)\Phi_2(n)$, where:
- $\Phi_1$ is a product of factors non-increasing in $n$: $e^{\Delta_n}$, $e^{\sigma_1nr_c}$, $V_c$,
  $V_c(\frac1{s_c}+784nr_c)$, $(1-\kappa_h)^{-1}$, $(1+\frac cn)^e$ with $c,e>0$, and $1+\varepsilon$;
- $\Phi_2\in[0.999,1]$ (factors $(1+\frac1{2n})^{-e}$);
- $a\le12$. The exponents are 10.5 (D2c, D5c), 11 (D3c, P1c, M1c), 11.5 (D4c, P2c, P3c, M2c) and 12 (M3c). They follow
  from $\pi_1^c/2^{-n}\asymp n^{1/2}e^{-\sigma_1\sqrt n}$, $t/2^{-n}=n^{-10}$, $\beta'_*\asymp n$, $r_c\asymp n^{-3/2}$,
  $\beta_2^c\asymp n^{-1/2}$, and $G_1\asymp n$.

Since $\frac d{dn}\log(n^{12}e^{-\sigma_1\sqrt n})=\frac{12}n-\frac{\sigma_1}{2\sqrt n}<0$ for $n>(24/\sigma_1)^2=22.5$,
every cap ratio at $n\ge N$ is at most $1.001\times$ its value at $N$, for any $N\ge1008$. The conditions (C0), (C1),
(C2) and (H0c) are monotone in $n$, because $r_c$ and $\kappa_h$ decrease and $\theta_1-n^{-1/2}$ increases. Finally, for
fixed $\eta$ every ratio tends to $0$, so $N_0(\eta)<\infty$ exists for every $\eta\in(0,\theta_1-\arcsin\mu')$.

Values ($N_0$ = first $n\in28\mathbb N$, $n\ge1008$, at which all of (C0)–(C2), (D1)–(D5)c, (P1)–(M3)c and (H0c) hold;
`code_A/lemmaT_constants.txt`):

| $\eta$ | $c_0(\frac1{28},\eta)=\frac{I(\eta)}{14\pi}$ | $q$ | $q_2$ | $N_0(\eta)$ | $\kappa_h/\frac12$ at $N_0$ | largest of (D2c)–(D5c), (P1c)–(M3c) at $N_0$ | $r_c$ at $N_0$ |
|---|---|---|---|---|---|---|---|
| 0.01 | 0.0009807 | 0.3894 | 0.2304 | 1008 | 0.251 | $2.1\cdot10^{-26}$ (M3c) | $1.94\cdot10^{-7}$ |
| 0.005 | 0.0010443 | 0.2304 | 0.1265 | 1008 | 0.618 | $1.0\cdot10^{-25}$ (M3c) | $1.50\cdot10^{-7}$ |
| 0.002 | 0.0010722 | 0.1032 | 0.0537 | 2268 | 0.992 | $2.2\cdot10^{-55}$ (M3c) | $2.97\cdot10^{-8}$ |
| 0.001 | 0.0010785 | 0.0537 | 0.0274 | 6188 | 0.997 | $8.3\cdot10^{-118}$ (M3c) | $4.75\cdot10^{-9}$ |

For $\eta\in\{0.01,0.005\}$ the value $1008$ is just the smallest $n$ tried. At $N_0$ the remaining ratios are
$\le2.5\cdot10^{-4}$ (H0c) and $\le6\cdot10^{-5}$ (C0); the identity $40\sqrt2n^2\omega r_c=\beta'_*$ holds by
definition. In all four cases the only condition not satisfied by a huge margin is $\kappa_h\le\frac12$. This condition is
a convenience: any $\kappa_h<1$ makes $\beta_2^c>0$, and the domination conditions have margins below $10^{-25}$, so it can
be relaxed at no cost. Also $\theta_{\rm top}<\theta_1<0.1$ for every $n$ (as $r_c<n^{-1/2}$), and (C2) holds at $N_0$
(ratio $\theta_a/(\theta_1-n^{-1/2})\le0.85$).

### 5.5 The southern cap [proved]

Let $\iota(\theta,\varphi)=(\pi-\theta,\varphi)$. Then $Y\circ\iota=Y$ ($n-m$ even), $E\circ\iota=E$, and
$h\circ\iota=(-1)^{n-m'}h$. So $g\circ\iota=Y+\varepsilon E+t\,(\pm h)$. Apply §5.1–§5.4 to $g\circ\iota$ with $a=\pm p_h$:
Lemma B and Lemma P$_h$ hold for $-p_h$ verbatim, and (S2) gives $P_{\rm cap}<0$ at the crossings, so again $s=-1$. Every
cell of $\pm h$ on which $\pm h>0$ yields a component of $Z(g\circ\iota)=\iota(Z(g))$. There are $m'$ such cells per row.

**Conclusion of part (b)** [proved]. For $n\in28\mathbb N$, $n\ge N_0(\eta)$, all hypotheses of Lemma T0 hold in both caps.
So items 1–5 of Lemma T(b) hold, and each cap carries $m'(\rho_n-1)$ components $\Gamma_R$, contained in
$\{\theta<0.1\}$, respectively $\{\theta>\pi-0.1\}$. $\square$

---------------------------------------------------------------------------------------------------------------------------

## 6. The count, and Theorem 4 without conditions

**Proposition C (count)** [proved]. Let $\eta\in(0,\theta_1-\arcsin\mu')$ and $n\in28\mathbb N$ with
$n\ge\max(1008,N_0(\eta))$. Then
$$N(g)\ \ge\ m(m-1)+2m'(\rho_n-1)^+,\qquad
\rho_n\ \ge\ \frac n\pi\big(I(\eta)-n^{-1/2}\big)-1-\frac1{4\pi}\log\frac{(1+1/n)^2}q ,$$
where $I(\eta)=\int_{\theta_a}^{\theta_1}\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta$. Consequently
$$N(g)\ \ge\ n^2\Big(\frac14+\frac{I(\eta)}{14\pi}\Big)-\frac{n^{3/2}}{14\pi}-n\Big(\frac9{14}+\frac1{56\pi}\log\frac{(1+1/n)^2}q\Big).$$

*Proof.*
1. *Certified curves.* By Lemma T(a), the $m(m-1)$ curves $\Gamma_R$ of the band are pairwise disjoint connected
   components of $Z(g)$. Each lies in $\bar R$ union its tubes and balls, hence in
   $\{\tau_1-r_b\le\theta\le\pi-\tau_1+r_b\}\subset\{0.52<\theta<\pi-0.52\}$ (as $\sin\tau_1\ge0.4995$). By
   Lemma T(b), each cap carries $m'(\rho_n-1)^+$ pairwise disjoint components, in $\{\theta<0.1\}$, respectively
   $\{\theta>\pi-0.1\}$. The three $\theta$-ranges are disjoint, so all these components are distinct and $N(g)$ is at
   least their number.
2. *Rows in the cap.* $I_n\subset J_h$ and $\kappa_{I_n}\le\kappa_h\le\frac12<1$ (Lemma P$_h$.1). So Lemma P(ii)(a)
   applies on $I_n=[a,b]$: $\rho_n\ge\frac1\pi\int_{I_n}\sqrt Q-1-\frac1{4\pi}\log\frac{Q(b)}{Q(a)}$. By Lemma P$_h$.1,
   $\sqrt Q\ge n\sqrt{q(\theta)}$, and $\sqrt q\le1$ on $[\theta_1-n^{-1/2},\theta_1]$, so
   $\int_{I_n}\sqrt Q\ge n(I(\eta)-n^{-1/2})$. Also $\frac{Q(b)}{Q(a)}\le\frac{(n+1/2)^2}{n^2q}\le\frac{(1+1/n)^2}q$.
3. *Arithmetic.* $m(m-1)=\frac{n^2}4-\frac n2$ and $2m'=\frac n{14}$. Since $(\rho_n-1)^+\ge\rho_n-1$, item 2 gives
   $\frac n{14}(\rho_n-1)\ge\frac{n^2I(\eta)}{14\pi}-\frac{n^{3/2}}{14\pi}-\frac n7-\frac{n}{56\pi}\log\frac{(1+1/n)^2}q$.
   Adding, and using $\frac n2+\frac n7=\frac{9n}{14}$, gives the bound. $\square$

**Theorem 4 (no longer conditional)** [proved]. Let $c_0(\mu):=\frac{2\mu}\pi\int_{\arcsin\mu}^{\theta_1}\sqrt{1-\mu^2/\sin^2\theta}\,d\theta$. Then
$$c_N\ \ge\ \frac14+c_0(\tfrac1{28})=0.2510821\ldots$$

*Proof.* Fix $\eta$. Proposition C and $\max_{\mathcal H_n}N\ge N(g)$ give
$c_N\ge\liminf_{n\in28\mathbb N}n^{-2}N(g)\ge\frac14+\frac{I(\eta)}{14\pi}$. As $\eta\downarrow0$,
$I(\eta)\uparrow I(0)$ (monotone convergence), and $\frac{I(0)}{14\pi}=\frac{2\mu'}\pi I(0)=c_0(\mu')$ with $\mu'=\frac1{28}$.
$\square$

The value $c_0(\frac1{28})=0.0010821$ is a quadrature of an explicit integral, with error $<10^{-9}$ [numerical evaluation].
`constructor_A.md` §5 states Theorem 4 for every odd $k\ge3$, $\mu'=\frac1{4k}$. The proof above is written for $k=7$ only:
the constants $1/(2\mu')=14$ and $784=(1/\mu')^2$ appear in §5, and $N_0$ was computed for $k=7$. For other odd $k$ the
same proof goes through with $28$ replaced by $4k$; the cap conditions then need re-evaluation of their constants
[not done here, as it was not requested].

**Explicit finite-$n$ instances** [proved; arithmetic of closed forms in `code_A/lemmaT_constants.txt`].
- With $\eta=0.002$ and $n=2268=N_0(0.002)$: $m=1134$, $m'=81$, and $\rho_n\ge17.70$, so $\rho_n\ge18$. Hence
  $N(g)\ge1134\cdot1133+162\cdot17=1{,}287{,}576=0.25031\,n^2$.
- With $\eta=0.005$ and $n=2016$: $N(g)\ge0.25021\,n^2$ (the script rounds $\rho_n$ down).

The first instance exceeds $m(m+1)=1{,}287{,}090$. That is the EJN count, and also the maximum over the neighbourhood $U$ of
$Y_{2m,m}$ in Theorem 3 of `constructor_A.md`. There is no contradiction: $U$ depends on $n$ and does not contain $g$,
because in the caps $th$ dominates $Y$, which is exactly what the construction exploits.

---------------------------------------------------------------------------------------------------------------------------

## 7. Numerics [numerical unless stated]

Scripts (2 cores at most, `nice -n 10`, each run under 5 minutes):
- `code_A/lemmaT_constants.py` produces `lemmaT_constants.txt`. It evaluates every constant of §4–§5 and every ratio
  LHS/RHS, finds $N_0(\eta)$, checks monotonicity at $n=1008\cdot2^k$ ($k\le6$), and evaluates the count of
  Proposition C. This is evaluation of the closed forms used in the proofs, so its numbers carry the tag of the statement
  they feed. Quantities containing $2^{-n}$ are handled in logarithmic form.
- `code_A/lemmaT_checks.py` produces `lemmaT_checks.txt`. This is independent evidence. It compares the 1D inequalities
  with the actual $L^2$-normalised Ferrers functions, computed by the three-term recursion in $l$ with log-scale
  renormalisation, and their derivatives, computed by the differentiated recursion.

**Checks against the actual Ferrers functions** (`lemmaT_checks.txt`; $\eta=0.005$ for (f)):

| check | $n=1008$ | $n=2016$ | proved bound |
|---|---|---|---|
| zeros of $p_n^m$ in $(\theta_c,\pi/2]$ | 252 ($=m/2$) | 504 ($=m/2$) | — |
| first zero $\tau_1$ | 0.5388 | 0.5332 | $<\pi/4$ (P$^*$.1) |
| $\min_i\lvert p'(\tau_i)\rvert$ | 537.6 | 965.3 | $\ge\beta_*=65.9$, $104.7$ (P$^*$.3) |
| $F(\pi/2)$, $\mu=m$ / $\mu=m'$ | 0.7350 / 0.6370 | 0.7350 / 0.6370 | $\ge1/\pi=0.3183$ (P(i)) |
| $\min\lvert p\rvert$ on meridian-tube ranges | $9.71\cdot10^{-6}$ | $4.89\cdot10^{-6}$ | $\ge\beta_2=6.37\cdot10^{-7}$, $2.84\cdot10^{-7}$ (P$^*$.4) |
| $\max_\theta[\log p_n^m-\log(\text{A}^*\text{ bound})]$ on $[\arcsin\mu',\theta_1]$ | $-5.13$ | $-5.48$ | $\le0$ (A$^*$) |
| $\max\lvert p'/p\rvert\big/\frac{n+4}{2\sin\theta}$ on $[\arcsin\mu',0.1]$ | 0.9935 | 0.9955 | $\le1$ (A(ii)) |
| zeros of $p_h$ in $I_n$ | 6 | 16 | $\rho_n\ge4$, $\ge15$ (Prop. C) |
| $\min\lvert p_h'\rvert$ at zeros in $I_n$ | 2869 | 5555 | $\ge\beta'_*=273.0$, $545.9$ (P$_h$.2) |

All proved bounds hold, with slack factors between $1.005$ (Lemma A(ii), which is nearly sharp) and $\sim10$ (slopes and
amplitudes). Lemma A$^*$ is off by a factor $e^{5}$, mostly from the crude bound $u(\theta_c)\le\sqrt{(2n+1)/4}$.

**Constants** (`lemmaT_constants.txt`):
- $\theta_1=0.0970632485$, $\sin\theta_1=0.0969109104$, $\sigma_1=5.061539$, $c_0(\frac1{28})=0.0010821$.
- Lemma P$^*$.1 (Sturm on $[\arcsin0.6,\pi/4]$): $\sqrt K(\frac\pi4-\arcsin0.6)=3.3446$ at $n=41$ (it is $3.2662$ at
  $n=40$, so the threshold could be lowered).
- Band ratios: the table of §4.
- Cap ratios and $N_0(\eta)$: the table of §5.4.
- Count lower bounds $N(g)/n^2$ from Proposition C (the script rounds $\rho_n$ down to an integer):

| $\eta$ | $n=N_0$ | $2N_0$ | $10N_0$ | $\frac14+c_0(\frac1{28},\eta)$ |
|---|---|---|---|---|
| 0.01 | 0.249575 | 0.250142 | 0.250687 | 0.250981 |
| 0.005 | 0.249646 | 0.250213 | 0.250751 | 0.251044 |
| 0.002 | 0.250283 | 0.250583 | 0.250891 | 0.251072 |
| 0.001 | 0.250681 | 0.250820 | 0.250975 | 0.251079 |

The $O(n^{3/2})$ loss from the conservative cap edge $\theta_1-n^{-1/2}$ dominates at moderate $n$. Each column converges
to $\frac14+c_0(\frac1{28},\eta)$, and the limit as $\eta\to0$ is $0.2510821$.

---------------------------------------------------------------------------------------------------------------------------

## 8. What changed relative to the outline (`constructor_A.md` §5.4), and notes for the audit

**No step failed; no repair was needed.** The constant is unchanged: $c_0=c_0(\frac1{28})=0.0010821$, and
$c_N\ge0.2510821$. The differences from the outline are the following.
1. *Derivative bounds.* "Bernstein–Kellogg" ($\|D^jf\|\le C_jn^j\|f\|$, unspecified $C_j$) is replaced by Lemma B,
   Bernstein along coordinate circles with constant 1. This gives $|\partial_\theta^a\partial_\varphi^bf|\le n^{a+b}\|f\|_\infty$
   and $|(p_n^\mu)^{(a)}|\le n^a\sqrt{n+\frac12}$.
2. *Charts.* §5.4 used orthonormal coordinates at each crossing, "error from the metric absorbed into $M$", with
   unspecified $c$, $c_\eta$. Here every crossing uses the chart $z=(\theta-\vartheta,\pm(\varphi-\varphi_j)/\lambda)$,
   $\lambda=n/\nu$. In it the Hessian is exactly $\sigma\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ with
   $\sigma=An|a'(\vartheta)|$, the third derivatives are bounded by $2\sqrt2An^3\omega$ with no metric terms, and
   neighbouring crossings are at chart distance $\approx\pi/n$ in both directions. Lemma D is chart-free and is
   re-verified in this chart with explicit numbers (§4, §5.2). This supersedes the verification in §5.4 (whose
   conclusions are unchanged: positive faces merge in the band, negative cells of $h$ merge in the caps).
3. *Tube widths and ball radii.* As outlined: $r_b=\beta_*/(40\sqrt2n^2\omega)\simeq0.01159\,n^{-11/6}$ and
   $r_c=\beta'_*/(40\sqrt2n^2\omega)\simeq0.0100\,q^{1/2}n^{-3/2}$. The tube half-widths are $r/2$ in chart units, i.e.
   $|\theta-\vartheta|\le r/2$ and $|\varphi-\varphi_j|\le\lambda r/2$. The same radius serves as the Lemma D radius and
   as the tube scale.
4. *Size of $P_{\rm cap}$.* The outline's "$\|P_{\rm cap}\|_{C^1}\le Cn\,e^{-nS(\theta)}$" is replaced by the proved
   $|P_{\rm cap}|+|\nabla P_{\rm cap}|\le(1+\varepsilon)(1+n+\frac{n+5}{2\sin\theta})\sqrt{\frac{2n+1}{4\sin\theta}}e^{\Delta_n}e^{-nS(\theta)}$
   (§5.1). This is a power $n^{3/2}$ rather than $n$; it is harmless against $e^{-\sigma_1\sqrt n}$.
5. *Explicit 1D constants.*
   - Lemma A(iii)'s unspecified $C$ becomes $\Delta_n$ (Lemma A$^*$).
   - Lemma P(iii)'s unspecified $n_0$ becomes $41$ (Lemma P$^*$.1).
   - New: Lemma A$''$ (second derivative in the forbidden zone), Lemma P$^*$.2–4 (Prüfer on the symmetric interval
     $[\tau_1,\pi-\tau_1]$, needed for the southern half of the band), Lemma P$_h$ (cap amplitudes, with the explicit
     $\kappa_h=14/(nq_2^{3/2})$), and Fact Z.
6. *Component argument.* The outline's "and $Z(g)$ has no other points near it; so it is a component" is replaced by the
   clopen argument of Lemma T0.4. The pairing at each corner is derived from the diagonal $\Lambda\subset\{sG>0\}$ in the
   proof of Lemma D(c) and a Jordan-curve separation.
7. *The off-tube bound (L3) is not needed for the count.* The clopen argument uses only the tubes and balls of each cell.
   (L3) is proved anyway, as requested; it shows $Z(g)\cap R\subset$ tubes $\cup$ balls.
8. *Thresholds.* Part (a) holds for all $n\in28\mathbb N$ with $n\ge1008$. Part (b) holds for $n\ge N_0(\eta)$ with
   $N_0=1008,1008,2268,6188$ for $\eta=0.01,0.005,0.002,0.001$; the binding condition is $\kappa_h\le\frac12$.

**Points the auditor may want to check first.**
- (i) The pairing argument in Step 5 of §3 relies on the diagonal estimate $sG>0$ on $\Lambda$ from the proof of Lemma D(c)
  in the frozen file, not just on its statement.
- (ii) The monotonicity-in-$n$ statements (§4 end, §5.4) are proved by inspecting the closed forms factor by factor; the
  factors are listed there.
- (iii) $|\partial_\theta P_{\rm cap}|$ uses Lemma A(ii), which is nearly sharp (ratio $0.9955$ at $n=2016$ in §7), so its
  frozen proof matters.
- (iv) The band crossings use $E(p)\ge2^{-n}/4$ and $t\omega\le\varepsilon E(p)/8$ from (S1) of the frozen file.
- (v) The Lemma D constants $1568=2\cdot28^2$ and $784=28^2$ in §5.2 come from the chart ratio $\lambda=28$ and
  $1/s_c\le28$.
