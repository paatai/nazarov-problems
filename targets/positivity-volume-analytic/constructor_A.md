Curated by Paata Ivanisvili

# N084(b): how small can the positivity set of an eigenfunction be in dimension $n\ge3$? The sharp bound $(\log\lambda)^{1-n}$ for real-analytic metrics

- **Problem.** N084 (catalog P034-Q4; Nazarov–Polterovich–Sodin [NPS], §7.4), part (b). By-products: self-contained proofs for N084(a) and N227.
- **Times (PT, Monday 21 December 2026).** Target fixed 14:49; first complete version 14:55; last revision: see the last line.
- **STATUS: PROVED for real-analytic metrics (constructor's proof, not yet audited). The case of merely smooth metrics stays open.**

**What exactly is proved.** Let $n\ge3$ and let $(M^n,g)$ be a compact connected real-analytic Riemannian manifold without boundary.

*Theorem 1.* There is $a=a(M,g)>0$ such that for every $\lambda\ge3$, every real eigenfunction $\Delta_gf+\lambda f=0$, $f\not\equiv0$, and every metric ball $D$ of radius less than the
injectivity radius with $\{f>0\}\cap\frac12D\ne\varnothing$,
$$\frac{\operatorname{Vol}(\{f>0\}\cap D)}{\operatorname{Vol}(D)}\ \ge\ \frac a{(\log\lambda)^{n-1}} .$$
*Theorem 4.* The order is optimal for this class of manifolds: on the round $\mathbb S^n$ there are eigenfunctions $f_i$, $\lambda_i\to\infty$, and balls $D_i$ centred at zeros of $f_i$ with ratio $\le C_n(\log\lambda_i)^{1-n}$.

The best bound recorded on the sheet for part (b) was $\lambda^{-(n-1)/2}$ (Mangoubi, smooth metrics). The method also gives (Theorems 2, 3) the bound $c_n(\log(3+\beta))^{1-n}$ for harmonic functions with
doubling exponent $\beta$ (part (a)), and for N227: $m_N\asymp(\log N)^{-2}$.

**Relation to the unrefereed claim on the sheets.** For harmonic functions in $\mathbb R^n$ the bound and its sharpness are claimed in Z. Wang's preprint arXiv:2609.11444 [W]. That preprint states: "No result for general
variable-coefficient equations is asserted here". So Theorem 1 and the statement about $\mathbb S^n$ in Theorem 4 are not covered by it. Theorems 2 and 3 are not new if [W] is right; they are proved here in full, along the same scheme, so they do not depend on [W] being correct.
The scheme (frequency layers, a compactness lemma for logarithmic derivatives, the small-cube idea of Donnelly–Fefferman) is the same as in [W]; see §9 for credit.

**Not claimed.** Nothing for smooth non-analytic metrics; no explicit constants; $n=2$ is not treated (it is N081).

---

## 1. Claim ledger

| id | claim | tag |
|---|---|---|
| L1 | almost monotone frequency for metrics close to the Euclidean one | [proved] §3 |
| L2–L4 | one-variable lemmas: factorization, slope, pointwise doubling | [proved] §4 |
| L5 | pointwise doubling at scale $A/K$ in $\mathbb R^n$ off a small set | [proved] §5 |
| P6 | regular growth $\Rightarrow$ positive proportion of positivity | [proved] §5 |
| T0 | local theorem for harmonic functions of a real-analytic metric close to the Euclidean one | [proved] §6 |
| T1 | **eigenfunctions on real-analytic manifolds, $n\ge3$** | [proved] §7, using the doubling estimate of Donnelly–Fefferman |
| T2, T3 | harmonic functions; harmonic polynomials with $P(0)>0$ (N227), including the exact order | [proved] §6, §8; claimed before in [W] (T2 and its sharpness) |
| T4 | sharpness, in $\mathbb R^n$ and on $\mathbb S^n$ | [proved] §8; the $\mathbb R^n$ part also in [W] |

---

## 2. Setting

$n\ge3$. $B(x,r)$: Euclidean balls in $\mathbb R^n$; $B_{\mathbb C}(x,r)=\{z\in\mathbb C^n:|z-x|<r\}$; $|\cdot|$ Lebesgue measure; $C,c>0$ depend only on $n$ unless said otherwise and may change.
For an interval $I\subset\mathbb R$: $\Omega_c(I)=\{z\in\mathbb C:\operatorname{dist}(z,I)<c\}$. $\operatorname{avg}$ denotes mean values.

**Class $\mathcal G(\varepsilon)$.** Real-analytic metrics $h=(h_{ij})$ on $B(0,8)$ such that (g1) the $h_{ij}$ extend holomorphically to $B_{\mathbb C}(0,8)$ with $|h_{ij}-\delta_{ij}|\le\varepsilon$; (g2) $\sum_jh_{ij}(x)x_j=x_i$ (the coordinates are geodesic normal
coordinates at $0$). Then $h_{ij}(0)=\delta_{ij}$, $|\nabla h_{ij}|\le C\varepsilon$ on $B(0,7)$, and $|x|$ is the $h$-distance to $0$. We fix a small $\varepsilon_0=\varepsilon_0(n)$. "Harmonic" means $\Delta_hw=0$, $w$ real.

**Standard facts** for $h\in\mathcal G(\varepsilon_0)$ and $w$ harmonic in $B(x,r)\subset B(0,6)$, with constants depending only on $n$:
- **(E1)** $\sup_{B(x,r/2)}w^2\le Cr^{-n}\int_{B(x,r)}w^2$; if $w\ge0$ in $B(x,r)$ then $\sup_{B(x,r/2)}w\le C_H\inf_{B(x,r/2)}w$ ([GT, Theorems 8.17, 8.20]; for $w\ge0$ apply it to $w+\eta$, $\eta\downarrow0$).
- **(E2)** $|\nabla w(x)|\le\frac Cr\sup_{B(x,r)}|w|$; hence, if $w$ has no zero in $B(x,r)$, $|\nabla w(x)|\le\frac{C_H}r|w(x)|$ ([GT, Theorem 6.2] and (E1)).
- **(E3)** $w$ extends holomorphically to $B_{\mathbb C}(x,c_2r)$ with $|w|\le C_2\sup_{B(x,r)}|w|$ there, $0<c_2<\frac12$. (Quantitative analyticity of solutions of elliptic equations with analytic coefficients, classical: Morrey–Nirenberg [MN]; used in the same way by Donnelly and Fefferman [DF]. Because uniform constants are essential here, a proof is given in Appendix A.) The extensions from different real centres agree on overlaps: the intersection of two such complex balls is convex and invariant under conjugation, so it contains
  real points if it is not empty.

These facts are invariant under $w(x)\mapsto w(x_0+\delta y)$, $0<\delta\le1$.

**Growth functions.** For $w$ harmonic in $B(0,6)$, $w(0)=0$, $w\not\equiv0$: $M(r)=\max_{|x|\le r}|w|$. In polar coordinates $x=r\theta$, by (g2), $h=dr^2+r^2b(r,\theta)$ with metrics $b(r,\cdot)$ on $\mathbb S^{n-1}$ close to the round one, $|r\partial_rb|\le C\varepsilon_0r\,b$. Let $\sqrt b\,d\theta$ be the volume of
$b$, $H(r)=\int_{\mathbb S^{n-1}}w^2(r\theta)\sqrt b\,d\theta$, $\mathcal D(r)=\int_{\mathbb S^{n-1}}w\,rw_r\sqrt b\,d\theta$, and $\mathcal N(r)=\mathcal D(r)/H(r)$ (frequency), $0<r\le4$.

---

## 3. Almost monotone frequency

**Lemma 1.** There is $C_0=C_0(n)$ such that $\beta(r):=e^{C_0\varepsilon_0r}\mathcal N(r)$ is nondecreasing on $(0,4]$, $\beta\ge1$, and $\bigl|\,r(\tfrac12\log H)'(r)-\mathcal N(r)\bigr|\le C\varepsilon_0r$.

*Proof.* Let $t=\log r$, $\varepsilon=\varepsilon(t)=C\varepsilon_0e^t$; $O(\varepsilon)$ is a quantity bounded by $\varepsilon(t)$, with $C=C(n)$ large. The equation reads $w_{tt}+(n-2+\partial_t\log\sqrt b)w_t+\Delta_bw=0$. Put $\mathcal P=\int w_t^2\sqrt b\,d\theta$, $\mathcal R=\int|\nabla_bw|_b^2\sqrt b\,d\theta$. First,
$H_t=2\mathcal D+O(\varepsilon)H$. By the equation and integration by parts on the sphere, $\mathcal D_t=\mathcal P+\int w\,(w_{tt}+w_t\partial_t\log\sqrt b)\sqrt b=\mathcal P-(n-2)\mathcal D+\mathcal R$. So $\mathcal E:=e^{(n-2)t}\mathcal D$ satisfies $\mathcal E_t=e^{(n-2)t}(\mathcal P+\mathcal R)\ge0$; as $\mathcal E\to0$ for $t\to-\infty$ and $w$ is not
constant, $\mathcal E>0$. Next, $-\mathcal R_t=2\int w_t\Delta_bw\sqrt b+O(\varepsilon)\mathcal R$, so
$$(\mathcal P-\mathcal R)_t=2\int w_t(w_{tt}+\Delta_bw)\sqrt b+O(\varepsilon)(\mathcal P+\mathcal R)=-2(n-2)\mathcal P+O(\varepsilon)(\mathcal P+\mathcal R),$$
$$\bigl(e^{(n-2)t}(\mathcal P-\mathcal R)\bigr)_t=e^{(n-2)t}\bigl(-(n-2)+O(\varepsilon)\bigr)(\mathcal P+\mathcal R)=-(n-2)\mathcal E_t+O(\varepsilon)\mathcal E_t.$$
Since $w,w_t,\nabla_bw=O(e^t)$ as $t\to-\infty$ and $\varepsilon(t)$ is increasing, integration gives $\mathcal P-\mathcal R=-(n-2)\mathcal D+O(\varepsilon)\mathcal D$. Hence $\mathcal D_t=\mathcal P+\mathcal R-(n-2)\mathcal D=2\mathcal P+O(\varepsilon)\mathcal D$, and
$(\log\mathcal N)_t=\frac{2\mathcal P}{\mathcal D}-\frac{2\mathcal D}H+O(\varepsilon)\ge-C\varepsilon_0e^t$, because $\mathcal D^2\le\mathcal PH$. This is the monotonicity of $\beta$. If $w=p_k+O(|x|^{k+1})$ with a homogeneous polynomial $p_k\not\equiv0$ of degree $k\ge1$ (analyticity, $w(0)=0$), then $\mathcal N(r)\to k$ as $r\to0$; so $\beta\ge1$. The last claim is the formula for
$H_t$. $\square$

**Consequences.** (3.1) $H(\varrho)\le CH(r)$ for $\varrho\le r\le4$. (3.2) $H(r)\le CM(r)^2$, and $M(r)^2\le C(r'-r)^{-n}H(r')$ for $\frac12\le r<r'\le4$ (by (E1) in $B(x,r'-r)$, $|x|=r$, and (3.1)). (3.3) $\mathcal N(2)\le C\bigl(1+\log\frac{M(4)}{M(1)}\bigr)$: indeed $\frac12\log\frac{H(3)}{H(2)}\ge c\,\mathcal N(2)-C$ by
Lemma 1, $H(3)\le CM(4)^2$ and $H(2)\ge cM(1)^2$.

---

## 4. Three lemmas in one complex variable

**Lemma 2 (factorization).** (i) If $F$ is holomorphic in $|z|<R$, $|F|\le e^{K'}$ and $|F(0)|\ge1$, then $\int_{-R/2}^{R/2}\bigl|\log|F(t)|\bigr|dt\le CK'R$ with an absolute $C$.
(ii) Let $I$ be a compact interval, $0<c<\frac12$, $K'\ge1$, $F$ holomorphic in $\Omega_c(I)$, $|F|\le e^{K'}$, $\sup_I|F|\ge e^{-K'}$. Let $\zeta_1,\dots,\zeta_m$ be the zeros in $\Omega_{c/2}(I)$ (with multiplicity). Then, with $C=C(c,|I|)$: $m\le CK'$, $F=e^{\mathsf H}\prod(z-\zeta_i)$ in $\Omega_{c/2}(I)$ with
$|\operatorname{Re}\mathsf H|+|\mathsf H'|\le CK'$ on $\Omega_{c/4}(I)$, and $\int_I|\log|F||\le CK'$.

*Proof.* (i) Let $R=1$. By Jensen's formula the number $m$ of zeros $\zeta_i$ in $|z|<\frac34$ satisfies $m\log\frac43\le K'$. Divide $F$ by the Blaschke factors $b_i(z)=\frac{z-\zeta_i}{1-\bar\zeta_iz}$: the quotient $F_1$ satisfies $|F_1|\le e^{K'}$, $|F_1(0)|\ge1$ and has no zeros in $|z|<\frac34$. So $K'-\log|F_1|\ge0$ is harmonic there and
$\le K'$ at $0$; by Harnack it is $\le5K'$ on $|z|\le\frac12$. Hence $|\log|F_1||\le5K'$ on $[-\frac12,\frac12]$, and $\int_{-1/2}^{1/2}|\log|b_i||\le C$.
(ii) Let $t_1\in I$ be a maximum point of $|F|$ on $I$. Map the convex domain $\Omega_c(I)$ conformally to the disc with $t_1\mapsto0$; the images of $\overline{\Omega_{3c/4}(I)}$ stay in a fixed compact subset of the disc (compactness in $t_1$), so Jensen gives $m\le CK'$. On $\partial\Omega_{3c/4}(I)$ the polynomial $P=\prod(z-\zeta_i)$ is
$\ge(c/4)^m$ in modulus, so $|F/P|\le e^{CK'}$ in $\Omega_{3c/4}(I)$, and $|(F/P)(t_1)|\ge e^{-K'}(|I|+2)^{-m}\ge e^{-CK'}$. $F/P$ has no zeros in $\Omega_{c/2}(I)$; apply Harnack and the gradient estimate to $CK'-\log|F/P|\ge0$. The last claim follows from $\int_I|\log|t-\zeta||dt\le C$ for $\zeta\in\Omega_{c/2}(I)$. $\square$

*Reflection.* If moreover $F$ is real on $I$, its zeros are symmetric with respect to $\mathbb R$. Put $\zeta^*=\zeta$ if $\operatorname{Im}\zeta\ge0$ and $\zeta^*=\bar\zeta$ otherwise. For real $t$: $|t-\zeta|=|t-\zeta^*|$ and $\operatorname{Re}\frac1{t-\zeta}=\operatorname{Re}\frac1{t-\zeta^*}$. For $\operatorname{Im}z<0$:
$\operatorname{Im}\frac1{z-\zeta^*}=\frac{\operatorname{Im}\zeta^*-\operatorname{Im}z}{|z-\zeta^*|^2}>0$.

**Lemma 3 (slope).** Let $0<c<\frac12$, $0<\rho_1\le\frac14$. There are $c_*,\kappa\in(0,1)$, depending only on $c,\rho_1$, such that: if $K\ge1$, $F$ is holomorphic in $\Omega_c([-\frac32,\frac32])$ and real on the real axis, $|F|\le e^{12K}$, $\operatorname{avg}_{[-\rho_1,\rho_1]}\log|F|\ge-\frac K{40}$ and $|F|\le e^{-K/8}$ on $[-1,-\frac12]$, then
$$\bigl|\{t\in[-1,1]:\ |F'(t)|\ge c_*K|F(t)|\}\bigr|\ \ge\ \kappa .$$

*Proof.* Suppose not. Then there are $K_k\ge1$ and $F_k$ as above with $|\{t\in[-1,1]:|F_k'|\ge\frac1kK_k|F_k|\}|<\frac1k$. Apply Lemma 2(ii) with $I=[-\frac32,\frac32]$, $K'=12K_k$: zeros $\zeta_i$, and $\mathsf H_k$. Let $\mu_k=\frac1{K_k}\sum\delta_{\zeta_i^*}$, a positive measure of mass $\le C$ on the compact set
$Q=\overline{\Omega_{c/2}(I)}\cap\{\operatorname{Im}\ge0\}$. Passing to a subsequence, $\mu_k\rightharpoonup\mu$ weakly, and $\frac1{K_k}\mathsf H_k\to\mathsf H$ up to imaginary constants, with derivatives, locally uniformly in $\Omega_{c/4}(I)$. For $z\in\Omega^-:=\Omega_{c/4}(I)\cap\{\operatorname{Im}z<0\}$ put
$$S_k(z)=\int\frac{d\mu_k(\zeta)}{z-\zeta}+\frac{\mathsf H_k'(z)}{K_k}\ \longrightarrow\ S(z)=\int\frac{d\mu(\zeta)}{z-\zeta}+\mathsf H'(z)$$
locally uniformly. With $C$ a bound for $|\mathsf H_k'|/K_k$ we have $\operatorname{Im}S_k\ge-C$. $S_k$ is meromorphic near $[-1,1]$, and for real $t$ which are not zeros of $F_k$, $\operatorname{Re}S_k(t)=\frac{F_k'(t)}{K_kF_k(t)}$. Let $T_k=-1/(S_k+i(C+1))$. Then $|T_k|\le1$, $\operatorname{Im}T_k>0$, $T_k$ is continuous up to $[-1,1]$ (it vanishes at
real poles of $S_k$), and there $|\operatorname{Re}T_k|=\frac{|\operatorname{Re}S_k|}{|S_k+i(C+1)|^2}\le\min(1,|\operatorname{Re}S_k|)$. So $\int_{-1}^1|\operatorname{Re}T_k|\le\frac3k\to0$.

*The limit is imaginary on $(-1,1)$.* Let $R^-=(-1,1)\times(-\frac c8,0)$. The bounded harmonic function $\operatorname{Re}T_k$ is the harmonic-measure integral of its boundary values $b_k$ on $\partial R^-$, $|b_k|\le1$. Along a subsequence $b_k\rightharpoonup b$ weak-$*$ in $L^\infty$, and $b=0$ on the upper side. Harmonic measure of $R^-$ has an integrable density, so
$\operatorname{Re}T=\int b\,d\omega_z$ for $T:=\lim T_k=-1/(S+i(C+1))$. Hence $\operatorname{Re}T$ extends continuously by $0$ to $(-1,1)$, and by Schwarz reflection $T$ extends holomorphically across $(-1,1)$, $T=i\alpha$ there, with $\alpha\ge0$ real-analytic; $T\ne0$ in $R^-$. If $\alpha(t_0)=0$, the order of the zero of $T$ at $t_0$ is even (as $\alpha\ge0$), so
$|T(t_0-i\epsilon)|\le C'\epsilon^2$ and $|S(t_0-i\epsilon)|\ge c'\epsilon^{-2}-C$ for small $\epsilon$; but $|S(t_0-i\epsilon)|\le\mu(Q)/\epsilon+C$, a contradiction. So $\alpha>0$ on $(-1,1)$, $S=-\frac1T-i(C+1)$ is holomorphic across $(-1,1)$, and $\operatorname{Re}S=0$ on $(-1,1)$.

*Contradiction.* Let $v(z)=\int\log|z-\zeta|d\mu(\zeta)+\operatorname{Re}\mathsf H(z)$. In $\Omega^-$ it is harmonic with $\partial_xv=\operatorname{Re}S$, $\partial_yv=-\operatorname{Im}S$. So $v$ extends continuously from below to $(-1,1)$ with zero tangential derivative: $v(t-i0)=c_0$, a constant. For $\operatorname{Im}\zeta\ge0$, $|t-i\epsilon-\zeta|$ decreases to $|t-\zeta|$ as $\epsilon\downarrow0$, so by monotone
convergence $v(t)=v(t-i0)=c_0$ for every $t\in(-1,1)$. On the other hand $v_k:=\frac1{K_k}\log|F_k|=\int\log|t-\zeta|d\mu_k+\frac1{K_k}\operatorname{Re}\mathsf H_k$ on $[-1,1]$, and for each interval $J\subset[-1,1]$, $\int_Jv_k\to\int_Jv$, because $\zeta\mapsto\int_J\log|t-\zeta|dt$ is continuous. So the averages of $v_k$ over $[-\rho_1,\rho_1]$ and over
$[-1,-\frac12]$ have the same limit $c_0$; but the first are $\ge-\frac1{40}$ and the second $\le-\frac18$. $\square$

**Lemma 4 (pointwise doubling on a line).** Let $0<c<\frac12$, $A\ge1$, $L\ge1$, $\epsilon_3>0$. There are $N_0,K_0$ depending only on these numbers such that: if $K\ge K_0$, $F$ is holomorphic in $\Omega_c([-\frac12,\frac12])$ and real on the real axis, $|F|\le e^{LK}$, $\sup_{[-1/2,1/2]}|F|\ge e^{-LK}$, then for all $t\in[-\frac14,\frac14]$ outside a set of measure $\le\epsilon_3$,
$$\sup_{|z-t|\le A/K}|F(z)|\le e^{N_0}|F(t)| .$$

*Proof.* We take $K_0\ge\frac{8A}c$. Let $\varrho=A/K\le\frac c8$, and $\zeta_i$ ($i\le m\le CLK$), $\mathsf H$ as in Lemma 2(ii). Let $|z-t|\le\varrho$. Then $\log\bigl|\frac{F(z)}{F(t)}\bigr|=\sum_i\log\bigl|\frac{z-\zeta_i}{t-\zeta_i}\bigr|+\operatorname{Re}(\mathsf H(z)-\mathsf H(t))$, and the last term is $\le CLA$. *Near zeros*, $|t-\zeta_i|<2\varrho$, contribute at most
$Z_1(t)=\sum_{|t-\operatorname{Re}\zeta_i|<2\varrho}\log\frac{3\varrho}{|t-\operatorname{Re}\zeta_i|}$. *Far zeros*: with $\xi=\frac{z-t}{t-\zeta_i}$, $|\xi|\le\frac12$, $\log|1+\xi|\le\operatorname{Re}\xi+|\xi|^2$. So they contribute at most $\varrho\,\bigl|\sum_{\rm far}\frac1{t-\zeta_i}\bigr|+Z_2(t)$, $Z_2(t)=\sum_i\frac{\varrho^2}{\max(|t-\zeta_i|,2\varrho)^2}$. By symmetry
the sum over far zeros is real and equals $\sum_{\rm far}\operatorname{Re}\frac1{t-\zeta_i^*}$. Let $S_0(z)=\sum_i\frac1{z-\zeta_i^*}$ and compare with $S_0(t-2i\varrho)$: for far zeros $\bigl|\frac1{t-\zeta^*}-\frac1{t-2i\varrho-\zeta^*}\bigr|\le\frac{2\varrho}{|t-\zeta^*|^2}$, as $|t-2i\varrho-\zeta^*|\ge|t-\zeta^*|$; for near zeros $|t-2i\varrho-\zeta^*|\ge2\varrho$. So
$$\log\Bigl|\frac{F(z)}{F(t)}\Bigr|\le CLA+Z_1(t)+3Z_2(t)+Z_3(t)+\varrho\,|S_0(t-2i\varrho)|,\qquad Z_3(t)=\#\{i:|t-\operatorname{Re}\zeta_i|<2\varrho\}.$$
Here $\int_{\mathbb R}(Z_1+Z_2+Z_3)dt\le Cm\varrho\le CLA$. If $m\ge1$, $S_0$ maps the lower half-plane to the upper half-plane, so with $\arg S_0^{1/2}\in(0,\frac\pi2)$ the function $U=\operatorname{Re}(e^{-i\pi/4}S_0^{1/2})\ge|S_0|^{1/2}/\sqrt2$ is positive and harmonic in the lower half-plane. Comparing with its Poisson integral over the line $\operatorname{Im}z=-2\varrho$,
$c\int_{-1/4}^{1/4}U(t-2i\varrho)dt\le U(-i)\le|S_0(-i)|^{1/2}\le m^{1/2}$. So $\int_{-1/4}^{1/4}(\varrho|S_0(t-2i\varrho)|)^{1/2}dt\le C(\varrho m)^{1/2}\le C(LA)^{1/2}$. Chebyshev's inequality finishes the proof. $\square$

---

## 5. Regular growth forces a positive proportion of positivity

**Setting (R).** $h\in\mathcal G(\varepsilon_0)$, $w\not\equiv0$ harmonic in $B(0,6)$; $1\le s\le2$, $0<\delta\le\frac1{10}$, $0<\theta_1\le\frac1{100}$, $K\ge1$, and
$$M(s+\tau\delta)\le e^{(3\tau+4\theta_1)K}M(s),\qquad M(s-\tau\delta)\le e^{(-\frac\tau3+2\theta_1)K}M(s)\qquad(0\le\tau\le4),\tag{5.1}$$
where $s+4\delta\le\frac52$. Let $|x_0|=s$, $|w(x_0)|=M(s)$ (maximum principle; $M(s)>0$ by analyticity), $e=x_0/|x_0|$ and $\tilde w(y)=w(x_0+\delta y)/M(s)$, $|y|<4$. So $|\tilde w(0)|=1$, and $\tilde w$ is harmonic for the metric $h(x_0+\delta y)$, for which (E1)–(E3) hold.

**(5.2)** $|\tilde w(y)|\le e^{(3|y|+4\theta_1)K}$, since $|x_0+\delta y|\le s+\delta|y|$. **(5.3)** If $y=te+y'$, $y'\perp e$, $-1\le t\le-\frac12$, $|y'|\le\frac14$, then $|x_0+\delta y|\le s+\delta t+\frac{\delta^2|y'|^2}{2(s+\delta t)}\le s-0.49\,\delta$, so $|\tilde w(y)|\le e^{(-0.163+2\theta_1)K}\le e^{-K/8}$.
**(5.4)** By (E3) with balls of radius $1$, $\tilde w$ extends to a holomorphic $W$ on $\{z\in\mathbb C^n:\operatorname{dist}(z,B(0,2.9))<c_2\}$, $|W|\le C_2e^{(11.7+4\theta_1)K}\le e^{12K}$ if $K\ge K_0$.

**Lemma 5 (doubling at scale $A_1/K$).** For $A_1\ge1$, $\epsilon_5>0$ there are $N_1,K_0$ depending only on $n,A_1,\epsilon_5$ such that in the setting (R) with $K\ge K_0$: for all $x\in B(0,\frac32)$ outside a set of measure $\le\epsilon_5$, $\ \sup_{B(x,A_1/K)}|\tilde w|\le e^{N_1}|\tilde w(x)|$.

*Proof.* (a) For $\theta\in\mathbb S^{n-1}$ apply Lemma 2(ii) to $F_\theta(z)=W(z\theta)$, $I=[-\frac52,\frac52]$, $K'=12K$ ($|F_\theta(0)|=1$), and integrate in polar coordinates: $\int_{B(0,5/2)}|\log|\tilde w||\,dy\le CK$.
(b) Let $A=16nA_1$. Cover $B(0,\frac32)$ by $C_n$ balls $B(q,\frac14)$, $|q|\le\frac32$. Fix $q$ and $\theta$. For $y'\perp\theta$, $|y'|\le\frac14$, let $F(z)=W(q+y'+z\theta)$, $z\in\Omega_{c_2}([-\frac12,\frac12])$ (real points have norm $\le\frac94$). By (a) and Chebyshev, for all $y'$ outside a set of measure $\le\epsilon_2$ we have $\int_{-1/2}^{1/2}|\log|F||\le\frac C{\epsilon_2}K$, hence
$\sup_{[-1/2,1/2]}|F|\ge e^{-LK}$ with $L=\max(12,C/\epsilon_2)$, and Lemma 4 applies. So the set of $x\in B(q,\frac14)$ (written $x=q+y'+t\theta$) for which $\sup_{|z|\le A/K}|W(x+z\theta)|\le e^{N_0}|\tilde w(x)|$ fails has measure $\le\frac{\epsilon_2}2+C\epsilon_3$.
(c) By Fubini in $(x,\theta)$, for all $x\in B(q,\frac14)$ outside a set of measure $\le\epsilon_2+2C\epsilon_3$ that inequality holds for a set $\Theta_x$ of directions of normalized measure $\ge\frac12$.
(d) For such $x$ write $W(x+z\theta)=\sum_jz^jP_j(\theta)$, $P_j$ homogeneous polynomials of degree $j$ (Taylor expansion; $A/K<c_2$). By Cauchy, $|P_j(\theta)|\le(K/A)^je^{N_0}|\tilde w(x)|$ for $\theta\in\Theta_x$. The set $\{\tau\theta:0<\tau\le1,\theta\in\Theta_x\}$ fills at least half of $B(0,1)$, so by the Remez inequality of Brudnyi–Ganzburg
($\sup_V|P|\le(4n|V|/|E|)^{\deg P}\sup_E|P|$ for $E\subset V$, $V$ convex), $\sup_{B(0,1)}|P_j|\le(8nK/A)^je^{N_0}|\tilde w(x)|$. For $|y|\le\frac A{16nK}=\frac{A_1}K$ this gives $|\tilde w(x+y)|\le\sum_j2^{-j}e^{N_0}|\tilde w(x)|=2e^{N_0}|\tilde w(x)|$. Choose $\epsilon_2,\epsilon_3$ small depending on $\epsilon_5,n$. $\square$

**Proposition 6.** There are $\theta_1,c_5>0$ and $K_0$ depending only on $n$ such that in the setting (R) with this $\theta_1$ and $K\ge K_0$: $\ |\{w>0\}\cap B(x_0,2\delta)|\ge c_5\delta^n$.

*Proof.* *Step 1 (constants and good lines).* Let $0<\rho\le1$, $\rho_1=\frac{c_2\rho}4$. By (E3) in $B(0,\rho)$ and (5.2), $|W|\le e^{K_1}$ on $B_{\mathbb C}(0,c_2\rho)$, $K_1=\log C_2+(3\rho+4\theta_1)K$. Lemma 2(i) for $z\mapsto W(z\theta)$, $R=c_2\rho$, and polar coordinates give $\int_{B(0,c_2\rho/2)}|\log|\tilde w||\le CK_1\rho^n$. The cylinder
$\{te+y':|t|\le\rho_1,|y'|\le\rho_1\}$ lies in this ball, so the mean of $|\log|\tilde w||$ over it is $\le C_6K_1$, $C_6=C_6(n)$. Hence the set $Y$ of $y'\perp e$, $|y'|\le\rho_1$, with $\operatorname{avg}_{|t|\le\rho_1}|\log|\tilde w(te+y')||\le2C_6K_1$ has at least half of the measure of the $(n-1)$-ball. Fix $\rho$ and $\theta_1\le\frac1{100}$ with
$2C_6(3\rho+4\theta_1)\le\frac1{80}$, and let $K_0\ge160C_6\log C_2$; then $2C_6K_1\le\frac K{40}$.

*Step 2 (large slope).* For $y'\in Y$ the function $F(z)=W(ze+y')$ satisfies the hypotheses of Lemma 3 with $c=c_2$, by (5.3), (5.4) and Step 1. So the set $X_1=\{x=te+y':y'\in Y,|t|\le1,|\partial_e\tilde w(x)|\ge c_*K|\tilde w(x)|\}$ has measure $\ge\kappa_3:=\frac\kappa2|B^{n-1}(\rho_1)|$, and $X_1\subset B(0,1.1)$. Here $c_*,\kappa_3$ depend only on $n$.

*Step 3 (good points).* Let $A_1=2C_H/c_*$, $r_1=A_1/K$. Apply Lemma 5 with $4A_1$ in place of $A_1$ and $\epsilon_5=\frac{\kappa_3}2$. Then $X_2=\{x\in X_1:\tilde w(x)\ne0,\ \sup_{B(x,4r_1)}|\tilde w|\le e^{N_1}|\tilde w(x)|\}$ has measure $\ge\frac{\kappa_3}2$. Let $x\in X_2$. If $\tilde w$ had no zero in $B(x,r_1)$, (E2) would give
$|\nabla\tilde w(x)|\le\frac{C_H}{r_1}|\tilde w(x)|=\frac{c_*}2K|\tilde w(x)|$, contradicting $x\in X_1$. So $\tilde w(z)=0$ for some $z\in B(x,r_1)$. Let $m^+=\max_{\overline{B(x,2r_1)}}\tilde w\ge0$. Harnack for $m^+-\tilde w\ge0$ gives $m^+-\tilde w(x)\le C_H(m^+-\tilde w(z))=C_Hm^+$, so $|\tilde w(x)|\le C_Hm^+$; in particular $m^+>0$. Let
$\tilde w(x^+)=m^+$, $|x^+-x|\le2r_1$. On $B(x^+,\frac{r_1}2)$, by (E2), $|\nabla\tilde w|\le\frac C{r_1}\sup_{B(x,4r_1)}|\tilde w|\le\frac C{r_1}e^{N_1}C_Hm^+$. So $\tilde w>0$ on a ball $B(x^+,c_7r_1)\subset B(x,3r_1)$, $c_7=c_7(n)$.

*Step 4 (covering).* By Vitali's lemma there are disjoint balls $B(x_i,3r_1)$, $x_i\in X_2$, with $\sum|B(x_i,3r_1)|\ge5^{-n}|X_2|$. Each contains a set of measure $\ge(c_7/3)^n|B(x_i,3r_1)|$ where $\tilde w>0$. They lie in $B(0,1.1+3r_1)\subset B(0,2)$ for $K\ge K_0$. Rescale. $\square$

---

## 6. The local theorem

**Theorem 0.** There are $\varepsilon_0,c_0>0$ depending only on $n\ge3$ such that for $h\in\mathcal G(\varepsilon_0)$ and every real $w\not\equiv0$ with $\Delta_hw=0$ in $B(0,6)$, $w(0)=0$: $\quad|\{w>0\}\cap B(0,2)|\ \ge\ c_0\bigl(\log(3+\mathcal N(2))\bigr)^{1-n}.$

*Proof.* For $j\ge0$ let $J_j=\{r\in[1,2):2^j\le\beta(r)<2^{j+1}\}$. By Lemma 1 these are disjoint intervals covering $[1,2)$; let $\delta_j$ be their lengths, $\sum_j\delta_j=1$. Only $j\le\log_2(C(1+\mathcal N(2)))$ occur.

*Growth in a layer.* Let $\delta_j>0$, $\delta=\frac{\delta_j}{10}$, $s$ the midpoint of $J_j$, $K=2^j\delta$, and $\theta_1$ as in Proposition 6. On $J_j$, by Lemma 1 and for $\varepsilon_0$ small, $\frac132^j\le(\frac12\log H)'\le3\cdot2^j$. For $0\le\tau\le4$, (3.2) with $r=s+\tau\delta$, $r'=r+\theta_1\delta$ and $H(s)\le CM(s)^2$ give
$$\log M(s+\tau\delta)\le\tfrac12\log H(s+(\tau+\theta_1)\delta)+\tfrac n2\log\tfrac1{\theta_1\delta}+C\le\log M(s)+3K(\tau+\theta_1)+\tfrac n2\log\tfrac1{\theta_1\delta}+C,$$
and in the same way $\log M(s-\tau\delta)\le\log M(s)-\frac K3(\tau-\theta_1)+\frac n2\log\frac1{\theta_1\delta}+C$ if $\tau\ge\theta_1$ (for $\tau<\theta_1$ use $M(s-\tau\delta)\le M(s)$). So (5.1) and $K\ge K_0$ hold as soon as $K\ge C_4(1+\log\frac1\delta)$ with a suitable $C_4=C_4(n)$. Call such $j$ *good*. For good $j$, Proposition 6 gives
$|\{w>0\}\cap\{|x|\in J_j\}|\ge c\,\delta_j^n$, because $B(x_0,2\delta)\subset\{s-2\delta<|x|<s+2\delta\}$.

*Bad layers are short.* If $j$ is not good, $2^j\delta_j<10C_4(1+\log\frac{10}{\delta_j})$, hence $\delta_j\le C_5(j+2)2^{-j}$, $C_5=C_5(n)$. Fix $j_0=j_0(n)$ with $\sum_{j\ge j_0}C_5(j+2)2^{-j}\le\frac14$.

*Case A: $\sum_{j<j_0}\delta_j\ge\frac14$.* Then $\mathcal N\le\beta<2^{j_0}$ on $(0,1.24]$, so $H(1.24)\le C H(0.55)$ and, by (3.2), $M(1.2)\le CM(0.55)$. Let $m^+=\max_{|x|\le1.1}w\ge w(0)=0$. Harnack for $m^+-w\ge0$ in $B(0,1.1)$ (value $m^+$ at $0$) gives $-w\le Cm^+$ on $B(0,0.55)$, so $M(0.55)\le Cm^+$ and $m^+>0$. If $w(x^+)=m^+$, $|x^+|\le1.1$, then
$|\nabla w|\le CM(1.2)\le Cm^+$ on $B(x^+,0.05)$, so $w>0$ on a ball about $x^+$ of radius $c(n)$.

*Case B: otherwise.* Then $\sum_{j\ge j_0}\delta_j\ge\frac34$, and the good $j\ge j_0$ satisfy $\sum\delta_j\ge\frac12$. Their number is at most $\nu=C\log(3+\mathcal N(2))$. The layers are disjoint, so by Hölder $|\{w>0\}\cap B(0,2)|\ge c\sum_{\rm good}\delta_j^n\ge c\,2^{-n}\nu^{1-n}$. $\square$

**Theorem 2 (harmonic functions, N084(a)).** Let $u\not\equiv0$ be harmonic in the unit ball $\mathbb B\subset\mathbb R^n$, $n\ge3$, continuous on $\overline{\mathbb B}$, $u(0)=0$, $\beta=\log(\max_{\mathbb B}|u|/\max_{\frac12\mathbb B}|u|)$. Then $\operatorname{Vol}(\{u>0\}\cap\frac12\mathbb B)\ge c_n(\log(3+\beta))^{1-n}$.

*Proof.* Apply Theorem 0 with $h=(\delta_{ij})$ to $w(x)=u(\frac2{15}x)$. For the Euclidean metric $\mathcal N$ is nondecreasing, so $\mathcal N_w(2)=\mathcal N_u(\frac4{15})\le\mathcal N_u(0.6)\le C\log\frac{H_u(0.9)}{H_u(0.6)}\le C(1+\beta)$ by (3.2) (rescaled). $\square$

**Theorem 3 (N227, lower bound).** Let $P$ be a harmonic polynomial of degree $N\ge2$ in $\mathbb R^n$, $n\ge3$, $P(0)>0$. Then $|\{x\in\mathbb B:P(x)>0\}|\ge c_n(\log N)^{1-n}$.

(For $N=1$ the set contains a half ball.)

*Proof.* If $P>0$ on $B(0,\frac12)$ this is clear. Otherwise $P(p)=0$ for some $|p|<\frac12$. On lines through $p$ Chebyshev's inequality gives $\max_{B(p,1/2)}|P|\le T_N(2)\max_{B(p,1/4)}|P|\le(2+\sqrt3)^N\max_{B(p,1/4)}|P|$. Apply Theorem 2 to $y\mapsto P(p+\frac y2)$ ($P\not\equiv0$). $\square$

---

## 7. Proof of Theorem 1

$B_g(p,r)$: metric balls; $\lambda\ge3$; constants with index $g$ depend only on $(M,g)$.

**(D) Doubling** (Donnelly–Fefferman [DF]; quoted in [NPS, (1.6)] for every dimension and every ball): $\max_{B_g(p,2r)}|f|\le e^{a_g\sqrt\lambda}\max_{B_g(p,r)}|f|$.

**Step 1 (reduction to $\mathcal G(\varepsilon_0)$).** *There is $\eta_0=\eta_0(M,g)\in(0,1)$ such that for $p\in M$ and $0<r\le\eta_0\lambda^{-1/2}$ there are an $h\in\mathcal G(\varepsilon_0)$ on $B(0,8)$, a real-analytic diffeomorphism $\Psi$ of $B(0,8)$ onto a neighbourhood of $p$, $\Psi(0)=p$, and a function $\frac12\le\varphi\le2$, such that $w=(f\circ\Psi)/\varphi$ satisfies $\Delta_hw=0$ in $B(0,8)$, and*
$$B_g(p,\tfrac{\varrho r}2)\subset\Psi(B(0,\varrho))\subset B_g(p,\tfrac{3\varrho r}2)\quad(0<\varrho\le8),\qquad\tfrac12r^ndx\le\Psi^*dV_g\le2r^ndx.$$
*Proof.* Let $g^{(p)}_{ij}$ be the components of $g$ in $g$-normal coordinates at $p$. By compactness and analyticity they are holomorphic in $B_{\mathbb C}(0,R_g)$ with $|g^{(p)}_{ij}(z)-\delta_{ij}|\le C_g|z|^2$, uniformly in $p$. Let $g_r(y)=g^{(p)}(ry)$ and $F(y)=f(\exp_p(ry))$, so $\Delta_{g_r}F+r^2\lambda F=0$. Let $\Lambda=40/c_2'$, where $c_2'=c_2'(n)$ is the constant of (E3)
for the operators $\Delta_{g_r}+r^2\lambda$ (Appendix A). For $\eta_0$ small, $g_r$ is holomorphic and within $C_g\Lambda^2\eta_0^2$ of $\delta_{ij}$ on $B_{\mathbb C}(0,2\Lambda)$, and $r^2\lambda\le\eta_0^2$. Let $\varphi_1$ solve $\Delta_{g_r}\varphi_1+r^2\lambda\varphi_1=0$ in $B(0,\Lambda)$, $\varphi_1=1$ on the boundary. (It exists and is unique because $\Lambda^2r^2\lambda\le\Lambda^2\eta_0^2$ is small.) With $m=\max|\varphi_1-1|$ we have $|\Delta_{g_r}(\varphi_1-1)|\le\eta_0^2(1+m)$, so comparison with a multiple of $\Lambda^2-|y|^2$ gives
$m\le C\Lambda^2\eta_0^2(1+m)$, hence $|\varphi_1-1|\le2C\Lambda^2\eta_0^2$. By (E3) $\varphi_1$ is holomorphic and bounded by $C$ on $B_{\mathbb C}(0,40)$. Let $z=x+iy$, $|z|<10$, $x,y$ real, $y\ne0$; the function $\zeta\mapsto\varphi_1(x+\zeta y/|y|)-1$ is holomorphic and bounded by $C$ in $|\zeta|<20$ and at most $C\Lambda^2\eta_0^2$ on the real diameter, so by the two-constants theorem it is as small as we like at
$\zeta=i|y|$, $|y|<10$, uniformly, if $\eta_0$ is small. So $\varphi_1-1$ is small on $B_{\mathbb C}(0,10)$. Let $\hat g=\varphi_1^{4/(n-2)}g_r$. For
$\hat g=\psi^2g_r$ one has $\Delta_{\hat g}v=\psi^{-n}\operatorname{div}_{g_r}(\psi^{n-2}\nabla_{g_r}v)$; here $\psi^{n-2}=\varphi_1^2$, and
$$\operatorname{div}_{g_r}\bigl(\varphi_1^2\nabla(F/\varphi_1)\bigr)=\varphi_1\Delta_{g_r}F-F\Delta_{g_r}\varphi_1=0.$$
So $F/\varphi_1$ is $\hat g$-harmonic. $\hat g$ is holomorphic and close to $\delta_{ij}$ on $B_{\mathbb C}(0,10)$; hence its exponential map at $0$ (composed with the scalar linear isometry $(\mathbb R^n,\delta)\to(\mathbb R^n,\hat g(0))$) is a holomorphic map $\Phi$ on $B_{\mathbb C}(0,8)$, $C^1$-close to the identity, by analytic dependence of solutions of the geodesic equation. Put
$h=\Phi^*\hat g$, $\Psi(x)=\exp_p(r\Phi(x))$, $\varphi=\varphi_1\circ\Phi$. (g2) is Gauss' lemma. $\square$

**Step 2 (balls centred at zeros).** *There is $a_1=a_1(M,g)>0$ such that for $\lambda\ge3$, $f(p)=0$ and $0<r'\le\eta_0\lambda^{-1/2}$: $\operatorname{Vol}(\{f>0\}\cap B_g(p,r'))\ge a_1(\log\lambda)^{1-n}r'^n$.*
Take $r=\frac{r'}3$ in Step 1. $w(0)=0$, $w\not\equiv0$ (analyticity), and by (3.3) and (D), $\mathcal N_w(2)\le C\bigl(1+\log\frac{M_w(4)}{M_w(1)}\bigr)\le C\Bigl(2+\log\frac{\max_{B_g(p,6r)}|f|}{\max_{B_g(p,r/2)}|f|}\Bigr)\le C_g\sqrt\lambda$ (four doublings). Theorem 0 gives $|\{w>0\}\cap B(0,2)|\ge c_g(\log\lambda)^{1-n}$, and
$\Psi(B(0,2))\subset B_g(p,3r)=B_g(p,r')$.

**Step 3 (all balls).** *(F3)* $c_gr^n\le\operatorname{Vol}B_g(p,r)\le C_gr^n$ for $0<r\le\operatorname{diam}M$. *(F4)* There are $C_7,\lambda_1$ depending on $g$ such that for $\lambda\ge\lambda_1$ every ball $B_g(y,C_7\lambda^{-1/2})$ contains a zero of $f$. (If $f>0$ on $B_g(y,\tau)$, then for Lipschitz $\eta$ supported in a smaller concentric ball, writing $\eta=f\omega$,
$\int|\nabla\eta|^2=\int f^2|\nabla\omega|^2+\lambda\int\eta^2\ge\lambda\int\eta^2$; with $\eta=(\tau'-d(y,\cdot))_+$, $\tau'\uparrow\tau$, this gives $\lambda\le C_g\tau^{-2}$.)

Let $D=B_g(x,R)$, $R<\operatorname{inj}(M)$, $f(y)>0$, $y\in\frac12D$; $\Lambda_1=\max(4C_7,\operatorname{inj}(M)\lambda_1^{1/2})$.
*Case I: $R\le\Lambda_1\lambda^{-1/2}$.* If $f>0$ on $B_g(y,\frac R4)\subset D$ the ratio is $\ge c_g$. Otherwise $f$ has a zero $p\in B_g(y,\frac R4)$ (connected), $B_g(p,\frac R4)\subset D$, and Step 2 with $r'=\min(\frac R4,\eta_0\lambda^{-1/2})\ge c_gR$ gives the claim.
*Case II: $R>\Lambda_1\lambda^{-1/2}$.* Then $\lambda>\lambda_1$, and $\sigma_1:=C_7\lambda^{-1/2}<\frac R4$. Let $\{y_i\}_{i\le k}\subset B_g(x,\frac R2)$ be maximal with pairwise distances $\ge4\sigma_1$; then $k\,C_g(4\sigma_1)^n\ge c_g(\frac R2)^n$. Take zeros $p_i\in B_g(y_i,\sigma_1)$. The balls $B_g(p_i,\sigma_1)$ are disjoint and lie in $D$. Step 2 with
$r'=\min(\sigma_1,\eta_0\lambda^{-1/2})\ge c_g\sigma_1$ in each of them gives $\operatorname{Vol}(\{f>0\}\cap D)\ge k\,a_1(\log\lambda)^{1-n}r'^n\ge a(\log\lambda)^{1-n}\operatorname{Vol}(D)$. $\square$

---

## 8. Sharpness (Theorem 4 and the upper bound in N227)

**The function.** Let $E$ be the entire function of [NPS, §6.1, (6.3)–(6.4)]: $|E|\le c_4$ off $\Pi_+=\{\operatorname{Re}z\ge0,|\operatorname{Im}z|\le\frac\pi2\}$ and $|E-e^{e^z}|\le c_4$ on $\Pi_+$. Write $x=(x_1,x')\in\mathbb R\times\mathbb R^{n-1}$, $\sigma$ = normalized measure on $\mathbb S^{n-2}\subset\mathbb R^{n-1}$, and
$$U(x)=\int_{\mathbb S^{n-2}}\operatorname{Re}E(x_1+i\langle\omega,x'\rangle)\,d\sigma(\omega).$$
Each $x\mapsto E(\langle(1,i\omega),x\rangle)$ is harmonic, as $(1,i\omega)\cdot(1,i\omega)=0$. So $U$ is harmonic in $\mathbb R^n$, $U(x_1,0)=\operatorname{Re}E(x_1)$.

**Claim.** $|U(x)|\le C_n(1+|x|)^n$ if $|x'|\ge2$. *Proof.* Let $\varrho=|x'|\ge2$. For $x_1<0$, $|U|\le c_4$. Let $x_1\ge0$. The projection of $\sigma$ to a line has density $c_n(1-\tau^2)^{(n-4)/2}$ on $[-1,1]$; with $z=x_1+i\varrho\tau$,
$$U(x)=\operatorname{Re}\frac{c_n}{i\varrho}\int_{x_1-i\varrho}^{x_1+i\varrho}E(z)\,G(z)\,dz,\qquad G(z)=\Bigl(1+\frac{(z-x_1)^2}{\varrho^2}\Bigr)^{\frac{n-4}2}=\Bigl(\frac{(z-x_1-i\varrho)(z-x_1+i\varrho)}{\varrho^2}\Bigr)^{\frac{n-4}2}.$$
$G$ is holomorphic in $\operatorname{Re}z<x_1$, with integrable singularities at $x_1\pm i\varrho$. Replace the segment by the other three sides of the rectangle with vertices $x_1\pm i\varrho$, $-1\pm i\varrho$. There $|E|\le c_4$, because $|\operatorname{Im}z|=\varrho>\frac\pi2$ or $\operatorname{Re}z=-1$. On the horizontal sides, at distance $v\in[0,x_1+1]$ from the corner,
$|G|=\bigl(v\sqrt{v^2+4\varrho^2}/\varrho^2\bigr)^{(n-4)/2}$, which is $\le(\frac\varrho{2v})^{1/2}$ for $n=3$ and $\le(1+v)^{n-4}$ for $n\ge4$; so $\frac1\varrho\int|G|dv\le(1+x_1)^{1/2}$, resp. $\le(2+x_1)^{n-3}$. On the vertical side both factors have modulus between $x_1+1$ and $x_1+1+2\varrho$, so $\frac1\varrho\int|G|\le2\varrho$ for $n=3$ and $\le2(x_1+3)^{n-4}$ for $n\ge4$. $\square$

**Polynomials.** Let $V(x)=U(x+Re_1)-U(Re_1)$. $V(0)=0$, and for $|x|\le R$, $|x'|\ge2$, $R\ge R_0(n)$: $V(x)\le C_n(1+2R)^n-e^{e^R}+c_4\le-1$. Let $V=\sum_{j\ge1}V_j$ be the expansion in homogeneous harmonic polynomials and $Q_N=\sum_{j\le N}V_j$. For $|x|\le R$, $|V_j(x)|\le C_n(1+j)^{n-2}e^{-2j}\max_{|x|=e^2R}|V|\le C_n(1+j)^{n-2}e^{-2j}\cdot4e^{e^{9R}}$ (for
$R\ge R_0$; $1+e^2<9$). With $R=\frac1{10}\log N$, $e^{9R}=N^{9/10}$, so $|V-Q_N|\le\frac12$ on $|x|\le R$ for $N\ge N_0(n)$. Hence $Q_N\le-\frac12$ for $|x|\le R$, $|x'|\ge2$, $Q_N(0)=0$. Put $P_N^0(y)=Q_N(Ry)$. Then
$$\{y\in\mathbb B:P^0_N(y)>-\tfrac12\}\subset\{|y'|<\tfrac2R\},\qquad|\{|y'|<\tfrac2R\}\cap\mathbb B|\le C_n(\log N)^{1-n}.\tag{8.1}$$
*N227.* $P_N=P_N^0+\frac14$ plus a small multiple of a homogeneous harmonic polynomial of degree $N$ has degree exactly $N$, $P_N(0)>0$ and $|\{P_N>0\}\cap\mathbb B|\le C_n(\log N)^{1-n}$. With Theorem 3: $m_N\asymp(\log N)^{-2}$ in $\mathbb R^3$. The functions $P_N^0$ show that Theorem 2 is sharp ($\beta\le C_nN$ for polynomials of degree $\le N$).

**Theorem 4 (spheres).** If $q$ is a homogeneous harmonic polynomial of degree $j\le N$ on $\mathbb R^n$, then $(\cos\vartheta,\sin\vartheta\,\omega)\mapsto\mathsf C^{(\nu_j)}_{N-j}(\cos\vartheta)\,q(\sin\vartheta\,\omega)$, $\nu_j=j+\frac{n-1}2$, is a spherical harmonic of degree $N$ on $\mathbb S^n$ (Gegenbauer polynomials; $\mathsf C^{(\nu)}_k(1)>0$). Let
$P^0_N=\sum_{j=1}^Nq_j$ and
$$f_\delta(\cos\vartheta,\sin\vartheta\,\omega)=\sum_{j=1}^N\delta^{-j}\,\frac{\mathsf C^{(\nu_j)}_{N-j}(\cos\vartheta)}{\mathsf C^{(\nu_j)}_{N-j}(1)}\,q_j(\sin\vartheta\,\omega).$$
In the chart $y=\sin\vartheta\,\omega=\delta x$, $f_\delta=\sum_jq_j(x)\,\mathsf C^{(\nu_j)}_{N-j}(\sqrt{1-\delta^2|x|^2})/\mathsf C^{(\nu_j)}_{N-j}(1)\to P^0_N(x)$ uniformly on $|x|\le1$ as $\delta\to0$ ($N$ fixed). So for small $\delta=\delta(N)$, by (8.1), $\{f_\delta>0\}\cap\{|y|<\delta\}\subset\{|y'|<2\delta/R\}$. The chart is nearly isometric for small $\delta$. Hence $f_\delta$ is a nonzero
eigenfunction with $\lambda=N(N+n-1)$, vanishing at the pole, whose positivity set has relative volume $\le C_n(\log N)^{1-n}\le C_n'(\log\lambda)^{1-n}$ in the ball $D$ of radius $\arcsin\delta$ about the pole. $\square$ (This is the transplantation of [NPS, §6.2]. The $f_\delta$ change sign at the pole, so $\{f_\delta>0\}$ meets $\frac12D$.)

---

## 9. Bearing on the sheets, literature, credit

**Bearing.** N084(b) asks for the optimal bound on *smooth* closed manifolds. Here the lower bound $a(M,g)(\log\lambda)^{1-n}$ is proved for every closed real-analytic manifold, and it is optimal as a bound for this whole class: it is attained on the round spheres, on balls whose radius tends to $0$ very fast and is not controlled. We do not claim that it is attained on each manifold or at the wavelength scale. *Still open:* smooth metrics.
There the holomorphic extension is missing; it is used in Lemma 5, in Proposition 6 (Steps 1 and 2) and in §7, Step 1. N084(a) and N227 are proved here in full, along the scheme of [W]; if [W] is right they are not new.

**Read.** [NPS] (full text). [W], arXiv:2609.11444v2: the introduction (with its outline of proofs) and the beginning of §2 before writing; Proposition 6.6 and Remark 6.7 afterwards, for comparison. [NS04] (full text). The sheets N084, N227, N081, N083.

**Searched (21 December 2026).** arXiv API: "positivity set" with eigenfunctions (1, unrelated), volume–positivity–eigenfunctions–real analytic (3, unrelated), asymmetry with eigenfunctions and higher dimensions (0), "doubling index" with eigenfunctions and volume (1: Logunov), sign with eigenfunctions and real-analytic (2, unrelated), harmonic polynomial with positive, volume, degree (0), eigenfunctions with real-analytic, nodal, volume (4, none on positivity sets), "doubling index" with "variable coefficients" (0); the 63 arXiv records under the author name of [W] (all titles and abstracts scanned by keyword: besides [W], one of
December 2026 on critical sets of harmonic functions; none on eigenfunctions or variable coefficients); OpenAlex: works citing [NPS] (52, titles, earlier today), works citing [W] (0).

**Verdicts.** Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 4 on $\mathbb S^n$: NEW AS FAR AS WE CAN TELL, but an immediate transplantation of the Euclidean example. Theorem 2, Theorem 3 and the sharpness in $\mathbb R^n$: claimed or implied by [W] (unrefereed); a self-contained proof along the same scheme here.

**Credit.** Question and planar theory: [NPS]; also the division by a positive solution of the same equation, which gives $\operatorname{div}(\varphi^2\nabla u)=0$ ([NPS, Lemmas 3.3, 3.4]). Reading this as harmonicity for the conformal metric $\varphi^{4/(n-2)}g$ is standard for $n\ge3$. Small-cube estimate and doubling for eigenfunctions: Donnelly–Fefferman [DF]. Frequency: Almgren, Garofalo–Lin. Stable growth and the ball construction in frequency layers: Logunov–Priya–Sartori [LPS] (as credited in [W]). For harmonic functions the combination "frequency layers + compactness lemma with reflected zeros + small cubes", and the example by spherical averaging and contour deformation (his Proposition 6.6; the construction in §8 is the same), are in [W], and the priority is Wang's. We knew the outline of [W] when this was written; all
proofs here are written out in full and do not quote it. New here: carrying out all steps for harmonic functions of a real-analytic metric close to the Euclidean one with constants depending only on $n$, the combination with the reduction above, and the resulting theorem for eigenfunctions on manifolds.

## 10. Steps an auditor should attack hardest

1. Appendix A (uniform holomorphic extension) and its use in §7, Step 1, for $\Delta_{g_r}+r^2\lambda$.
2. Lemma 3: weak-$*$ limit of the boundary values, exclusion of zeros of $\alpha$, and $v(t)=v(t-i0)$.
3. Lemma 5: Fubini over directions and the Remez step; the order in which $\epsilon_2,\epsilon_3,A,L,N_0,K_0$ are chosen.
4. Lemma 1: the identity for $\mathcal P-\mathcal R$ with a varying metric $b$.
5. Theorem 0: growth (5.1) from the frequency, and "bad layers are short".
6. The claim for $U$ when $n=3$ (singular weight).

The weakest step, in the sense of having the most moving parts, is Lemma 5 together with Lemma 4 (pointwise doubling in all directions at once). The only deep quoted input is the doubling estimate (D).

## 11. Other targets considered

- N227, N084(a): only as by-products (unrefereed claim on the sheet).
- N082: a bi-Lipschitz amplitude must be found for all solutions at once; no complete route seen.
- N093: a full answer is in reach only for degenerate additive fields $f(x)+g(y)$ (barriers from extremes); too special.
- N091: without control of percolation at level $0$, only pigeonhole statements over scales.
- N174: an earlier target exists (`targets/conditional-gauge-proof/`).

## 12. Proposed sheet text (N084, section "Our progress")

```latex
claimed, audit pending --- part (b) for real-analytic metrics; self-contained proof of part (a).

\begin{quote}
\emph{Theorem.} Let $n\ge3$ and let $(M^n,g)$ be a closed connected real-analytic Riemannian manifold. There is $a=a(M,g)>0$ such that for every
$\lambda\ge3$, every real $f_\lambda\not\equiv0$ with $\Delta_gf_\lambda+\lambda f_\lambda=0$ and every metric ball $D$ of radius less than the
injectivity radius with $\{f_\lambda>0\}\cap\frac12D\ne\varnothing$,
\[
\operatorname{Vol}(\{f_\lambda>0\}\cap D)\ \ge\ a\,(\log\lambda)^{1-n}\operatorname{Vol}(D).
\]
The order is optimal for this class of manifolds: on the round sphere $\mathbb S^n$ there are eigenfunctions and (very small) balls centred at
their zeros for which the ratio is at most $C_n(\log\lambda)^{1-n}$, $\lambda\to\infty$.

\emph{Proof in brief.} At the wavelength scale divide $f_\lambda$ by a positive solution $\varphi$ of the same equation. For $n\ge3$ the quotient
is harmonic for the metric $\varphi^{4/(n-2)}g$, which is real-analytic and, after rescaling, close to the Euclidean one. For such harmonic
functions the frequency is almost monotone. So a ball of radius one splits into at most $C\log(3+N)$ spherical layers of widths $\delta_j$ on
which the frequency changes at most by a factor two; $N\le C\sqrt\lambda$ by Donnelly--Fefferman \cite{DF88}. In a layer the function grows
regularly near a maximum point. Holomorphic extension and a compactness argument for $\log|F|$ on lines show that at a positive proportion of
points the logarithmic derivative is comparable to the frequency and the local doubling is bounded. By Harnack's inequality there is a zero
near each such point, and a fixed proportion of a small ball around it is positive. So the positivity set has volume at least $c\delta_j^n$ in
the layer, and $\sum\delta_j\ge c$ gives $(\log N)^{1-n}$. The examples are those of \cite[\S6]{NPS}, averaged over rotations and transplanted to
the sphere.

\emph{Credit.} For harmonic functions in $\mathbb R^n$ this scheme and the examples are in Wang's preprint \cite{Wang}, which makes no claim for
variable coefficients; the proof here is self-contained and also covers part (a) and problem N227, where the order $(\log N)^{-2}$ is exact.

\noindent\emph{Still open:} smooth metrics that are not real-analytic (the best bound we know is $\lambda^{-(n-1)/2}$ \cite{Man08}).
\end{quote}

% new bibliography entry
\bibitem{DF88} H.~Donnelly, C.~Fefferman, \emph{Nodal sets of eigenfunctions on Riemannian manifolds}, Invent.\ Math.\ \textbf{93} (1988),
161--183.
```

---

## Appendix A. Proof of (E3)

**Lemma A.** For $C_a\ge1$ there are $\varepsilon_1,\Lambda_0$ depending only on $n,C_a$ such that: let $\mathcal L=\sum a_{ij}\partial_{ij}+\sum b_i\partial_i+c$ in $B(0,1)$ with smooth real coefficients, $|a_{ij}-\delta_{ij}|\le\varepsilon$, $|D^\gamma a_{ij}|\le\varepsilon C_a^{|\gamma|}|\gamma|!$ for $\gamma\ne0$, and
$|D^\gamma b_i|,|D^\gamma c|\le\varepsilon C_a^{|\gamma|}|\gamma|!$ for all $\gamma$, where $\varepsilon\le\varepsilon_1$. If $\mathcal Lu=0$ and $|u|\le1$ in $B(0,1)$, then $|D^\alpha u(x)|\le|\alpha|!\,\Lambda_0^{|\alpha|}(1-|x|)^{-|\alpha|}$ for all $\alpha$ and $x\in B(0,1)$.

*Proof.* Replacing $u$ by $u(\varrho\,\cdot)$, $\varrho<1$ (the hypotheses persist), and letting $\varrho\to1$ at the end, we may assume $u\in C^\infty(\overline{B(0,1)})$. Let $N_k=\max_{|\alpha|=k}\sup_{B(0,1)}(1-|x|)^k|D^\alpha u(x)|<\infty$; $N_0\le1$. We use the interior estimate
$$|\nabla v(x)|\le C_G\Bigl(\frac1s\sup_{B(x,s)}|v|+s\sup_{B(x,s)}|F|\Bigr)\quad\text{if }\sum a_{ij}\partial_{ij}v=F\text{ in }B(x,s)\subset B(0,1),\qquad C_G=C_G(n)\tag{A.1}$$
($W^{2,p}$ estimate, $p>n$, and Sobolev embedding: [GT, Theorem 9.11]; we require $\varepsilon_1\le\frac1{4nC_a}$, so the $a_{ij}$ are uniformly elliptic with $|\nabla a_{ij}|\le1$). Let $|\alpha|=k\ge0$, $v=D^\alpha u$. By Leibniz' rule $\sum a_{ij}\partial_{ij}v=F$ with
$$F=-\sum_{0\ne\gamma\le\alpha}\binom\alpha\gamma\sum_{i,j}D^\gamma a_{ij}\,D^{\alpha-\gamma}\partial_{ij}u-\sum_{\gamma\le\alpha}\binom\alpha\gamma\Bigl(\sum_iD^\gamma b_i\,D^{\alpha-\gamma}\partial_iu+D^\gamma c\,D^{\alpha-\gamma}u\Bigr).$$
Let $x\in B(0,1)$, $d=1-|x|$, $s=\frac d{k+2}$. For $y\in B(x,s)$, $1-|y|\ge d(1-\frac1{k+2})$, so derivatives of order $i\le k+2$ of $u$ at $y$ are at most $4N_id^{-i}$. Since $\sum_{|\gamma|=j}\binom\alpha\gamma=\binom kj$ and $\binom kjj!=\frac{k!}{(k-j)!}$, (A.1) multiplied by $d^{k+1}$ (and $d\le1$) gives
$$N_{k+1}\le4C_G(k+2)N_k+\frac{4n^2C_G\varepsilon}{k+2}\Bigl[\sum_{j=1}^k\tfrac{k!}{(k-j)!}C_a^jN_{k-j+2}+\sum_{j=0}^k\tfrac{k!}{(k-j)!}C_a^j\bigl(N_{k-j+1}+N_{k-j}\bigr)\Bigr].$$
The terms with $N_{k+1}$ ($j=1$ in the first sum, $j=0$ in the second) have total coefficient $\le4n^2C_G\varepsilon(C_a+1)\le\frac12$ if $\varepsilon\le\varepsilon_1$; absorb them. Suppose $N_i\le i!\Lambda_0^i$ for $i\le k$, with $\Lambda_0\ge2C_a$. Then
$\frac1{k+2}\sum_{j\ge2}\frac{k!}{(k-j)!}C_a^j(k-j+2)!\Lambda_0^{k-j+2}\le(k+1)!\sum_{j\ge2}C_a^j\Lambda_0^{k-j+2}\le2C_a^2(k+1)!\Lambda_0^k$, because $(k-j+2)(k-j+1)\le(k+2)(k+1)$; the sums over $j\ge1$ with $N_{k-j+1}$ and over $j\ge0$ with $N_{k-j}$ are in the same way at most $2C_ak!\Lambda_0^k$ and $2k!\Lambda_0^k$. Hence
$$N_{k+1}\le(k+1)!\,\Lambda_0^k\bigl[16C_G+8n^2C_G\varepsilon(2C_a^2+2C_a+2)\bigr]\le(k+1)!\,\Lambda_0^{k+1}$$
if $\Lambda_0$ is at least the bracket. The claim follows by induction. $\square$

**(E3).** In Lemma A, $\sum_\alpha\frac{|D^\alpha u(0)|}{\alpha!}|z^\alpha|\le\sum_k\bigl(\Lambda_0\sum_i|z_i|\bigr)^k\le2$ for $|z|\le c_2:=\frac1{2\sqrt n\Lambda_0}$. So the Taylor series of $u$ at $0$ defines a holomorphic function on $B_{\mathbb C}(0,c_2)$, bounded by $2$, and it equals $u$ on real points ($u$ is real-analytic in $B(0,1)$ by Lemma A). Apply this to $y\mapsto w(x+ry)$, $B(x,r)\subset B(0,6)$:
$\Delta_h=\sum h^{ij}\partial_{ij}+\sum_j\tilde b^j\partial_j$, $\tilde b^j=(\det h)^{-1/2}\sum_i\partial_i((\det h)^{1/2}h^{ij})$, where $h^{ij}-\delta_{ij}$ and $\tilde b^j$ are holomorphic and $O(\varepsilon_0)$ on $B_{\mathbb C}(0,\frac{15}2)$; points of $B(x,r)$ have distance $\ge\frac32$ from its boundary, so Cauchy's estimates give the hypotheses of Lemma A
after scaling ($r\le6$) with $C_a=C(n)$ and $\varepsilon=C(n)\varepsilon_0$. For $\Delta_{g_r}+r^2\lambda$ on $B(0,\Lambda)$ scale by $\Lambda$: the coefficients are holomorphic on $B_{\mathbb C}(0,2)$ after scaling, and the potential is $\Lambda^2r^2\lambda\le\Lambda^2\eta_0^2$, small. The constant $c_2'$ depends only on $n$, so there is no circularity in the choice of
$\Lambda=40/c_2'$ and then $\eta_0$. $\square$

## 13. References

- [NPS] F. Nazarov, L. Polterovich, M. Sodin, Amer. J. Math. 127 (2005), 879–910; arXiv:math/0402412v2.
- [NS04] F. Nazarov, M. Sodin, Mat. Fiz. Anal. Geom. 11 (2004), 492–506; arXiv:math/0410341.
- [W] Z. Wang, *Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions*, arXiv:2609.11444v2 (2026), unrefereed.
- [LPS] A. Logunov, L. Priya, A. Sartori, *Almost sharp lower bound for the nodal volume of harmonic functions*, Comm. Pure Appl. Math. (2024); arXiv:2303.07165.
- [DF] H. Donnelly, C. Fefferman, Invent. Math. 93 (1988), 161–183.
- [GT] D. Gilbarg, N. S. Trudinger, *Elliptic partial differential equations of second order*, 2nd ed., Springer (theorem numbers from memory).
- [MN] C. B. Morrey, L. Nirenberg, *On the analyticity of the solutions of linear elliptic systems of partial differential equations*, Comm. Pure Appl. Math. 10 (1957), no. 2, 271–290, DOI 10.1002/cpa.3160100204.
- Yu. A. Brudnyi, M. I. Ganzburg, *On an extremal problem for polynomials in $n$ variables*, Math. USSR Izv. 7 (1973), no. 2, 345–356, DOI 10.1070/IM1973v007n02ABEH001941.
- N. Garofalo, F.-H. Lin, *Unique continuation for elliptic operators: a geometric-variational approach*, Comm. Pure Appl. Math. 40 (1987), 347–366, DOI 10.1002/cpa.3160400305.
- D. Mangoubi, *Local asymmetry and the inner radius of nodal domains*, Comm. Partial Differential Equations 33 (2008), 1611–1621, DOI 10.1080/03605300802038577.

Last revision: 15:09 PT, 21 December 2026 (after two internal read-throughs by fresh readers, §§2–5 with Appendix A and §§6–8, which found no error in the mathematics; their fixes are included).
