# Hostile audit 2 — schwartz-interpolation (N163 / P138-Q1): hard analysis (Lemma A, Lemma B, Lemma 5.1, Theorem 5.2)

Curated by Paata Ivanisvili

Hostile auditor 2, 2026-12-07. Version audited: `constructor_A.md` as of 2026-12-07 09:48
(first pass; §3 Lemma A with Lemma 3.1 and (P1)–(P6), §4 Lemma B, §5 Lemma 5.1 and Theorem 5.2; plus their interface with
§2 Definition of K-closedness, Proposition 2.5, Corollary 2.6 and §6). Source checked line by line: KNS = A. Kulikov, F. Nazarov,
M. Sodin, arXiv:2306.14013, `data/src/P138/main.tex`: Lemma 3.1 `wirt1` (lines 659–694), Lemma 3.3 `wirt2` (737–799), §4.1
(992–1128, where $\Phi_T$ and the bound (temp4) live), §6.1 (1519–1689), §6.2 Duffin–Schaeffer (1692–1758), §6.3 upper bound
(1763–1828), Theorem 2 (474–489), Definition 2 (283–303). I did not read `audit_hostile_1.md`. Scratch code: `code_audit2/`.

## 0. Verdict summary

| Item | Verdict | Statement is what the consumer needs? |
|---|---|---|
| Lemma A (§3), with Lemma 3.1 and (P1)–(P6) | **VALID** (only cosmetic remarks, §7) | Yes: used in Thm 5.2 with $\theta=\theta_1=qm$, $\Phi=\Phi_\tau$ |
| Lemma B (§4) | **VALID** (only cosmetic remarks, §7) | Yes: gives $K(\tau,u;H_{k_0},H_m)\le C N_\tau(u)$, the function-side half of Thm 5.2 |
| Lemma 5.1 (§5) | **VALID** | Yes: $\Phi_\tau\in\mathfrak C_{\theta_1}$ with $\tau$-free equivalence constants $1,\theta_1/\theta_0$ |
| Theorem 5.2 (§5) | **VALID** (only cosmetic remarks, §7) | Yes: exactly "$(k_0,m)$-K-closed" in the sense of the §2 Definition, for all $s_0\le k_0<m$, which is what Prop. 2.5 / Cor. 2.6 / §6 use (with $k_0=s_0$) |

No fatal gap found in the hard analysis. I tried to break each item at every inequality, quantifier and constant, and at the
places where a hidden dependence on the weight or a non-quantitative step could enter (§1–§5). I also ran special-case and
regime checks (§5) and numerics, which are evidence only (§6). Everything is consistent with the claims. Outside my scope, the
splitting theorem (Thm 2.4) and the rest of §2 are for auditor 1; I note in §8 the one point there that my items rely on.

## 1. Lemma A versus KNS §6.1: what changed and why it matters

KNS §6.1 proves the lower bound with added points for the truncated powers $\Phi_T$ ($\theta=qs$) and then lets $T\to\infty$. Their
constants are uniform in $T$, but only because $\Phi_T(1)=1$ for $T\ge1$ and their Claim 6.2 (`claim:auxPhi`, line 1609) carries an
**additive** constant $C_\delta|\eta|^{2\theta}$ that is not proportional to $\Phi$. For a general family of weights an additive
constant is fatal: the inequality must be homogeneous under $\Phi\mapsto c\Phi$ and stable under dilations $\Phi\mapsto\Phi(\beta\,\cdot)$.
The family $\Phi_\tau$ is exactly a dilation family, $\Phi_\tau(t)=t_*^{\theta_0}\psi(t/t_*)$ with $t_*\in(0,\infty)$.
The constructor replaces the additive constant by $D_\delta\Phi(1)$, via (P4): $\Phi(t)\le\Phi(1)\max(1,t^\theta)$, and then absorbs
it through (P2) and (K1): $D_\delta\Phi(1)\le\delta K^2\Phi(1)\le\delta\Phi(K^2)\le\delta\Phi(\langle\xi\rangle_K^2)$. This makes every
step homogeneous of degree one in $\Phi$, and dilation-safe, because (P1)–(P4) only use the two shape constraints that are
invariant under dilation and scaling: convexity with $\Phi(0)=0$, and a non-increasing ratio $\Phi(t)t^{-\theta}$. I checked that this
is the only place where KNS's argument depended on the normalization. The other places use only (P1)–(P3):

* KNS Claim 6.1 (`claim:aux`, line 1549). It uses $\Phi_T'(t)\le\theta\Phi_T(t)/t$, which is (P3). Note that KNS line 1569–1570 has
  a typo, "$\Phi_T(t)\le\Phi_T(t')+(t-t')\Phi_T(t)\le\Phi_T'(t')+\dots$". The constructor's (1a) states the correct inequality:
  $\Phi(t_1)-\Phi(t_2)\le\Phi'(t_1)(t_1-t_2)\le\theta\Phi(t_1)(1-t_2/t_1)$.
* The bound (temp4) (line 1053): $\Phi_T((\xi+\eta)^2)\le\Phi_T(\xi^2)(1+|\eta|/|\xi|)^{2\theta}$. This is (P1).
* The sample bound, KNS line 1595: $\Phi_T'(\sigma^2U^2)\le\theta\sigma^{2\theta-2}U^{2\theta-2}$. This uses the explicit power
  bound $\Phi_T(t)\le t^\theta$, which does **not** hold for a general $\Phi$. The constructor replaces it by (P3) and then (P1):
  $\sigma U\Phi'(\sigma^2U^2)\le\theta\Phi(\sigma^2U^2)/(\sigma U)\le\theta\sigma^{2\theta-1}\Phi(U^2)/U$. This is correct, and it gives
  the sample weight $\Phi(U(\lambda)^2)/U(\lambda)$, which is homogeneous in $\Phi$. For $\Phi=t^\theta$ it equals KNS's
  $U(\lambda)^{2\theta-1}=\max(K,|\lambda|)^{(2s-1)p+1}$, and I checked that $(2\theta-1)(p-1)=(2s-1)p+1$ for $\theta=qs$.

The constructor also dispenses with the limit $T\to\infty$ (dominated or monotone convergence) by assuming $A_\Phi,B_\Phi<\infty$.
Theorem 5.2 checks this assumption for $\Phi_\tau$. KNS instead bootstrap the finiteness (line 1667: the Fourier integral is finite
because $\Phi_T(t)=O(t)$ and $\hat f\in H^1$). Neither route hides a dependence on $\Phi$.

## 2. Lemma A: line-by-line

**Class and (P1)–(P6).** All six are correct. (P1) follows from the monotone ratio. (P2) follows from convexity and $\Phi(0)=0$:
$\Phi(t)\le\frac1c\Phi(ct)+(1-\frac1c)\Phi(0)$. (P3) is the sign of $(\Phi t^{-\theta})'$ for $C^1$ functions $\Phi$. (P4) is
monotonicity on $[0,1]$ plus (P1) with $c=t$ on $[1,\infty)$. (P5) is correct but never used substantively. (P6) holds because a
convex non-decreasing function of a convex function is convex, which needs $a\ge1$. That is the reason for the reduction
$p\ge2\ge q$. Also $\Psi'(t)=at^{a-1}\Phi'(t^a)$ is continuous at $0$, and $\Psi(t)t^{-a\theta}=\Phi(t^a)(t^a)^{-\theta}$. The membership
$\Phi_T\in\mathfrak C_\theta$ (lines 155–157) is correct: I recomputed $(\Phi_Tt^{-\theta})'=\theta(1-\theta)T^{\theta-1}(t-T)t^{-\theta-1}$.

**Lemma 3.1 (local Poincaré–Wirtinger).** Correct.
- (F3) is KNS `wirt1` verbatim, valid for $g\in H_1(\mathbb R)$. The function $g=fF_\upsilon$ lies in $\mathcal H$: it is in $H^1$, and
  $xg\in L^2$ because it has compact support.
- The gaps of $\Gamma$ that meet $(\upsilon-1,\upsilon+1)$ cover $\operatorname{supp}g$ up to a null set. On the other gaps $g=0$ a.e.:
  such a gap is an open interval disjoint from $(\upsilon-1,\upsilon+1)$.
- Each $\gamma$ is an endpoint of at most two gaps, which gives the factor $2\cdot\frac{1-\varepsilon}{2t}$.
- $(1+\varepsilon)(1-\varepsilon)^2\le1$, and $\int|g'|^2=4\pi^2\int\xi^2|\hat g|^2$ under the convention $\hat f=\int fe^{-2\pi ix\xi}$.
- The tangent-line inequality $\Phi(\xi^2)\ge\Phi(t^2)+\Phi'(t^2)(\xi^2-t^2)$ holds for **all** $\xi$, including $|\xi|<t$, for convex
  differentiable $\Phi$. This is the only use of convexity here. It is the same one-line rearrangement as KNS lines 776–794.
- Splitting $\int(\Phi(\xi^2)-\Phi(t^2))|\hat g|^2$ needs $\int\Phi(\xi^2)|\hat g|^2<\infty$; the opposite case is trivial, as the text says.
- The localization is legitimate. KNS apply their global Lemma 3.3(i) at line 1539, where the global density hypothesis with
  $t=\sigma U(\upsilon)$ fails far from $\upsilon$. The localized version, which is what they actually use, is the correct statement,
  and the constructor proves it.

**Step 0 (parameters).** The order of choices is $\varkappa\to\varkappa_1\to(\sigma,\varepsilon)\to\delta\to c\to D_\delta\to K\to(F_\Lambda,F_M)$.
Each choice depends only on $(\Lambda,M,p,\theta,F)$ and on earlier choices, never on $\Phi$.
- (K3): take a gap $(\lambda_j,\lambda_{j+1})$ that meets $[\upsilon-1,\upsilon+1]$ with $|\upsilon|\ge K$.
  - For $\upsilon<0$: $|\lambda_j|>|\upsilon|-1$, because $\lambda_j<\upsilon+1$.
  - For $\upsilon>0$: $\lambda_j>\upsilon-1-(\text{gap})\ge\upsilon-2$ once the gaps are $\le1$.
  - The supercriticality bound $|\lambda_j|^a(\lambda_{j+1}-\lambda_j)\le\varkappa_1$ holds for $|j|\ge j_0$, and $K$ large forces $|j|\ge j_0$.
  - Since $2\sigma\varkappa_1<1-\varepsilon$ strictly, $2\sigma\varkappa_1(1-2/K)^{-a}\le1-\varepsilon$ for large $K$.
  - The same argument works for $M$ with $b$; the gaps tend to $0$ because $b>0$.
  - The two remaining requirements ("gaps $\le1$" and "$|j|\ge j_0$") are implicit in the text. See cosmetic remark (c1).
- Added points: by (K3), the gaps of $\Lambda$ that meet $\{|x|\ge K-1\}$ have length $<1$. So finitely many points in
  $[-2K-1,2K+1]$ make every gap meeting $[-2K,2K]$ shorter than $(1-\varepsilon)/(2\sigma(2K)^a)$.
- Coverage of all $\upsilon$: the range $|\upsilon|\le2K-1$ uses the added points and $U(\upsilon)\le(2K)^a$; the range $|\upsilon|\ge K$
  uses (K3). The two ranges overlap because $K\le2K-1$. This is correct.

**Step 1.**
(1a) Write $r=\max(K,|\upsilon|)/\max(K,|x|)$. In the case $U(\upsilon)<U(x)$, necessarily $|x|>K$ and
$r\ge(|x|-1)/|x|\ge1-K^{-1}$. Then convexity at $t_1$ and (P3) give $\Phi(t_2)\ge(1-\theta(1-(1-K^{-1})^{2a}))\Phi(t_1)\ge(1-\epsilon_1)\Phi(t_1)$.
Integrating uses $\int F_\upsilon(x)^2d\upsilon=1$ and Tonelli (all terms are non-negative). The factor $\sigma^2$ comes from (P2) with $c=\sigma^2$.
Correct.

(1b) Correct, with $C_1=(1+K^{-1})^{2a\theta}(1-K^{-1})^{-a}$. I checked both sides of
$(1-K^{-1})\max(K,|\lambda|)\le\max(K,|\upsilon|)\le(1+K^{-1})\max(K,|\lambda|)$ for $|\upsilon-\lambda|<1$. The case $r<1$ uses monotonicity
and the case $r\ge1$ uses (P1).

(1c) Correct.
- $\widehat{fF_\upsilon}=\hat f*\hat F_\upsilon$ for $f\in L^2$, $F\in\mathcal S$.
- For **every** $\xi$, the function $\eta\mapsto\hat f(\xi-\eta)\hat F(\eta)$ is in $L^1\cap L^2$, by Cauchy–Schwarz and $\hat F\in L^\infty$.
  Plancherel in $\upsilon$ and Tonelli then give the identity (it is KNS (temp12)/(eq:integral)).
- The pointwise bound $\int|\hat F|^2\Phi((\xi+\eta)^2)d\eta\le(1+\delta)\Phi(\xi^2)+D_\delta\Phi(1)$ holds for all $\xi$, including
  $\xi=0$, where every $\eta\ne0$ falls in the case $|\eta|>c|\xi|$.
- $(1+c)^{2\theta}\le(1+c)^{2a\theta}\le1+\delta$.
- The integrand of $D_\delta$ at exponent $\theta$ is at most the one at exponent $a\theta$, because $\max(1,X^\theta)\le\max(1,X^{a\theta})$.
- The absorption $D_\delta\Phi(1)\le\delta\Phi(\langle\xi\rangle_K^2)$ is exactly where $\langle\xi\rangle_K=\max(K,|\xi|)$ is needed. It
  matches KNS's "$\le(1+2\delta)\Psi_T(V(\xi)^2)$ if $K$ is big enough" (line 1638), now uniformly in $\Phi$.

**Step 2.** Correct.
- $\Psi=\Phi(\cdot^a)\in\mathfrak C_{a\theta}$ by (P6).
- The Step-1 constants at exponent $a\theta$ and power $b$ are: $\epsilon_1'=a\theta(1-(1-K^{-1})^{2b})\le\epsilon_1$ (since $b\le a$),
  $C_1'=(1+K^{-1})^{2\theta}(1-K^{-1})^{-b}$ (the text's bound $4^{a\theta}2^b$ is a valid overestimate), and $(1+c)^{2a\theta}\le1+\delta$.
  The same $D_\delta$ and $K$ work.
- The Fourier term is now $\iint|f(-y)|^2|\hat F(\eta)|^2\Psi((y+\eta)^2)$, and $U$ is even, so the output weight is $\Psi(\max(K,|y|)^2)=\Phi(U(y)^2)$.
- On the left, $\Psi(V^2)=\Phi(\max(K,|\xi|)^{2ab})=\Phi(\langle\xi\rangle_K^2)$ since $ab=1$.

**Step 3.** We have $\kappa\le\sigma^{1/2}/(\sigma^{-1/2}\sigma^2)=\sigma^{-1}$, and adding (2) and (3) is legitimate because
$A_\Phi,B_\Phi<\infty$ by hypothesis. This yields $C_A=\sigma^{-3/2}\max(C_2,C_2')/(1-\sigma^{-1})$. Correct.

**Dependence table** (what each constant depends on):

| constant | depends on | depends on $\Phi$? |
|---|---|---|
| $\varkappa,\varkappa_1,\sigma,\varepsilon$ | $(\Lambda,M,p)$ | no |
| $\delta$, $c$, $D_\delta$ | $\sigma$; $a,\theta$; $F$ | no |
| $K$ | (K1)–(K3): $D_\delta,\delta,a,\theta,\sigma,\varepsilon,\Lambda,M$ | no |
| $F_\Lambda,F_M$ (and their cardinality) | $K,\sigma,\varepsilon,a,\Lambda,M$ | no |
| $C_\varepsilon,\epsilon_1,C_1,C_1',C_2,C_2',\kappa,C_A$ | the above | no |

No compactness, contradiction or Duffin–Schaeffer argument occurs inside Lemma A, and no limit is taken. **Lemma A: VALID.**

## 3. Lemma B: line-by-line (phase-space box cutoff)

**Regime $\tau\ge\tau_*$.** For $\tau\le1$, $\tilde W_\tau\ge\tau^2W_0$ and $\tilde V_\tau\ge\tau^2V_0$ (because $W_1\ge W_0$ and $V_1\ge V_0$).
For $\tau\ge1$, $N_\tau=\|\cdot\|_{(0)}$. Together with $K\le\|u\|_{(0)}$ this handles the regime. Correct.

**Crossovers.** For $\tau<\tau_*$, $R,R'\ge1$ are well defined, with $\langle R\rangle=\tau^{-1/(p(m-k_0))}$ and $\langle R'\rangle=\langle R\rangle^{p/q}$.
- $\tau^2W_1\le W_0\iff|x|\le R$.
- $\tau^2V_1\le V_0\iff\langle\xi\rangle^{2q(m-k_0)}\le\tau^{-2}=\langle R'\rangle^{2q(m-k_0)}\iff|\xi|\le R'$.
- The factors $4^{p(m-k_0)}$ and $4^{q(m-k_0)}$ on the doubled ranges follow from $\langle2r\rangle\le2\langle r\rangle$.
- **Box balance:** $W_0(R)=\langle R\rangle^{2pk_0}=\tau^{-2k_0/(m-k_0)}=\langle R'\rangle^{2qk_0}=V_0(R')$. This holds automatically for every $\tau$,
  because the two corner conditions ($x$-crossover and $\xi$-crossover) are compatible with $V_0(R')=W_0(R)$ for the scale
  $\langle x\rangle^{2ps},\langle\xi\rangle^{2qs}$ with a common $s$. This structural fact makes Lemma B work, and it is the "no boundary
  conditions" property that fails in the [CR] example.

**Moderate weights.**
- Peetre's inequality $\langle x\rangle^{2r}\le2^r\langle x-y\rangle^{2r}\langle y\rangle^{2r}$ gives
  $\omega(x)\le2^{r_1}\langle x-y\rangle^{2r_1}\omega(y)$ for $\omega=\min(\langle x\rangle^{2r_0},c\langle x\rangle^{2r_1})$, $0\le r_0\le r_1$, uniformly in $c>0$.
- Weighted Young/Cauchy–Schwarz then gives the convolution bound.
- For $R,R'\ge1$ the dilated kernels satisfy $\int|\kappa_{R'}|\langle z\rangle^{2r_1}\le\int|\check\chi|\langle w\rangle^{2r_1}$, and the same for $\rho_R$
  (note $\|\hat\chi\|_1=\|\check\chi\|_1$).
- The three uses are uniform in $\tau$: (a) and (d1) with $\tilde W_\tau$ ($r_1=pm$), and (b) with $V_1$ ($r_0=r_1=qm$). Correct.

**Decomposition.** $\hat v=\chi(\cdot/R')\hat u$ is supported in $|\xi|\le2R'$, $u_1=\chi(\cdot/R)v\in C_c^\infty\subset H_m$, and $u_0=u-u_1\in H_{k_0}$.
- (a) $u_1$ is supported in $|x|\le2R$, where $\tau^2W_1\le4^{p(m-k_0)}\tilde W_\tau$; then the moderate weight bound applies. Correct.
- (b) This is the step where the "$x$-cutoff spoils $\xi$-decay" issue appears. $\hat u_1=\rho_R*\hat v$ is **not** compactly supported.
  Its tails beyond $2R'$ are controlled in the **same** weight $V_1$ by the moderate weight convolution bound: $\rho_R$ has Schwartz
  tails at scale $1/R\le1$. Then $\tau^2\int_{|\xi|\le2R'}V_1|\hat u|^2\le4^{q(m-k_0)}\int\tilde V_\tau|\hat u|^2$. Correct.
- (c) The **space side** of $u_0$ uses the decomposition $u_0=(1-\chi(\cdot/R))u+\chi(\cdot/R)(u-v)$.
  - The first term lives on $|x|\ge R$, where $W_0=\tilde W_\tau$.
  - The second term uses only the $L^2$ norm of the high-frequency part $u-v$ ($|\xi|\ge R'$), together with the box balance:
    $\langle2R\rangle^{2pk_0}\|u-v\|_2^2\le4^{pk_0}W_0(R)\int_{|\xi|\ge R'}|\hat u|^2\le4^{pk_0}\int_{|\xi|\ge R'}V_0|\hat u|^2$.
  - Correct.
- (d) The **Fourier side** of $u_0$ uses a *different* decomposition, $u_0=(u-v)+g$ with $g=(1-\chi(\cdot/R))v$. This is the device
  that avoids the uncertainty problem, since each side of the norm gets the decomposition adapted to it. $\widehat{u-v}$ vanishes on
  $|\xi|<R'$.
  - (d1) Correct. On $|\xi|\le4R'$, $V_0\le16^{qk_0}V_0(R')=16^{qk_0}W_0(R)$ and $\|g\|_2\le\|v\|_{L^2(|x|\ge R)}$. Box balance again.
  - (d2) Correct. For $|\xi|>4R'$, $\hat g=-\rho_R*\hat v$ with $|\xi-\eta|\ge|\xi|/2$ and $\|\hat v\|_1\le(4R')^{1/2}\|u\|_2$. I recomputed
    $\int_{|\xi|>4R'}\langle\xi\rangle^{2qk_0}|\xi|^{-2N}\lesssim R'^{2qk_0+1-2N}$, which gives the stated $R^{2-2N}R'^{2qk_0+2-2N}$. Next,
    $\|u\|_2^2\le\tau^{-2}\int\tilde W_\tau|u|^2$ (since $\tilde W_\tau\ge\tau^2$ when $\tau<1$) and $\tau^{-2}\le(2R^2)^{p(m-k_0)}$. With
    $2N\ge2+2p(m-k_0)+2qk_0$, both exponents are $\le0$, and $R,R'\ge1$.
- Summing: the factor 2 from $|a+b|^2\le2|a|^2+2|b|^2$ is absorbed in $C$. Then $K\le\|u_0\|_{(0)}+\tau\|u_1\|_{(1)}\le\sqrt{2C}\,N_\tau(u)$.

**Exact form of the K-functional.** $K(\tau,a)=\inf(\|a_0\|_{A_0}+\tau\|a_1\|_{A_1})$ is the standard (non-quadratic) Peetre functional,
the same one used in §2. Replacing $\|\cdot\|_{H_{k_j}}$ by the equivalent $\|\cdot\|_{(j)}$ changes $K$ by a factor depending only on
$(p,q,k_0,m)$. The reverse inequality $N_\tau\le\sqrt2K$ is trivial; numerically the ratio stays $\le2$, as it must (§6, N1).
**Lemma B: VALID.**

## 4. Lemma 5.1 and Theorem 5.2

**Lemma 5.1.** $\psi\in C^1$ (value 1 and slope $\theta_1$ at $s=1$ from both sides). $\psi''\ge0$ on both pieces because
$\theta_0,\theta_1\ge1$, and with continuity of $\psi'$ this gives convexity. On $[1,\infty)$,
$s\psi'-\theta_1\psi=\theta_1(\frac{\theta_1}{\theta_0}-1)(1-s^{\theta_0})\le0$. The bounds $\phi\le\psi\le\frac{\theta_1}{\theta_0}\phi$ hold,
$\mathfrak C_{\theta_1}$ is invariant under $t\mapsto t/t_*$ and positive multiples, and $t_*^{\theta_0-\theta_1}=\tau^2$. The equivalence
constants $1$ and $\theta_1/\theta_0$ are independent of $\tau$. The hypothesis $\theta_0\ge1$ is needed for convexity and holds:
$\theta_0=qk_0\ge qs_0=1$. The boundary case $k_0=s_0$ gives $\theta_0=1$, where $\Phi_\tau$ is affine beyond $t_*$, which is still
convex. **VALID.**

**Theorem 5.2.**
- Exponent matching: $a\theta_j=(p-1)qk_j=pk_j$, so the $x$-weight of Lemma A is $\Phi_\tau(\max(K,|x|)^{2a})\asymp\min(\max(K,|x|)^{2pk_0},\tau^2\max(K,|x|)^{2pm})$.
  The $\xi$-weight is $\Phi_\tau(\max(K,|\xi|)^2)\asymp\min(\max(K,|\xi|)^{2qk_0},\tau^2\max(K,|\xi|)^{2qm})$. The crossovers $|x|\approx R$
  and $|\xi|\approx R'$ coincide with those of Lemma B and of the sequence weights $\min(w_{k_0},\tau^2w_m)$, because
  $w_m/w_{k_0}=(1+|\gamma|)^{2p(m-k_0)}$ on $\Lambda$ and $(1+|\gamma|)^{2q(m-k_0)}$ on $M$.
- Finiteness: holds because $\Phi_\tau(t)\le\frac{\theta_1}{\theta_0}t^{\theta_0}$ and $u\in H_{k_0}$.
- Left side: holds because $\max(K,|y|)^2\ge\frac12\langle y\rangle^2$ for $K\ge1$. Correct.
- Right side:
  - For $|\lambda|\ge K$, $U^{2\theta_j}/U=|\lambda|^{2pk_j-p+1}\le w_{k_j}(\lambda)$. The exponent is $\ge p-1>0$ because $pk_j\ge p/q=p-1$.
  - For $|\lambda|<K$, the bound is $K^{2pk_j-p+1}\le K^{2pm}w_{k_j}(\lambda)$.
  - On $M$ the exponent is $2qk_j-q+1\ge3-q>0$. Correct.
- Added points: their weight is $\le\frac{\theta_1}{\theta_0}(2K+1)^{2\max(p,q)m}\min(1,\tau^2)$, because $U,V\ge1$ there and
  $\min(U^{2\theta_0},\tau^2U^{2\theta_1})\le\min(1,\tau^2)U^{2\theta_1}$. Point evaluations satisfy $|u(\gamma)|^2\le2\pi\|u\|_{H_{k_0}}^2$
  with the corrected norm, since $qk_0,pk_0\ge1$. The number of added points is finite and fixed by $m$, which gives $C_4$.
- Sequence K-functional:
  - $\sum\min(w_{k_0},\tau^2w_m)|y|^2\le2K(\tau,y)^2$. Correct.
  - $\min(1,\tau)\|y\|_{\ell_{k_0}}\le K(\tau,y)$, because $w_{k_0}\le w_m$. Correct.
  - The single-level lower bound (F1) at $k_0$ needs a separated pair, which is assumed.
  - The added-point term has the correct size: $\min(1,\tau)\|u\|_{H_{k_0}}\le K(\tau,u;H_{k_0},H_m)$ as well, so nothing is lost.
  - This replaces KNS §6.2 legitimately. The non-quantitative Duffin–Schaeffer constant enters only through the fixed number
    $c_{k_0}$. I re-read §6.2: the Duffin–Schaeffer lemma is applied at a single fixed $s$, with completeness from Theorem 1-UP.
    No uniformity in $\tau$ is required from it.
- Symmetry R2: $f\mapsto\hat f$ is an isometry $\mathcal H_{s,p,q}\to\mathcal H_{s,q,p}$, $T'\hat f=JTf$ with $J$ an isometry of the
  $\ell_s$ scales, and $s_0$ is symmetric. So K-closedness transfers in both directions. Correct.
- Quantifiers: for all $s_0\le k_0<m$ there is $C=C(\Lambda,M,p,k_0,m)$ that works for all $u\in H_{k_0}$ and all $\tau>0$. This is
  exactly the §2 Definition.

**Theorem 5.2: VALID.**

## 5. Special cases, regimes, attempted breaks

1. **Near-critical, $p=q=2$, $\Lambda=M=\{\operatorname{sign}(j)\sqrt{a|j|}\}$, $a\uparrow1$** (Radchenko–Viazovska is $a=1$).
   - The gap constant $\varkappa=a/2$ forces $\sigma\downarrow1$. Then $1-\kappa\ge1-\sigma^{-1}\downarrow0$, $K\gtrsim\theta/(1-\sigma^{-1/2})\uparrow\infty$,
     the number of added points grows like $K^{1+a}$, and $c_{k_0}\downarrow0$ (non-quantitatively).
   - So the K-closedness constant degenerates as $a\to1$, as it must: at $a=1$ there is a nonzero odd Schwartz function vanishing on
     $\pm\sqrt n$ together with its Fourier transform (the Radchenko–Viazovska odd formula needs $f'(0),\hat f'(0)$). Even the
     single-level frame bound fails there.
   - The constructor's Remark 7.2 ("in the critical case $\sigma=1$ the argument breaks") is accurate. For each fixed $a<1$ all
     constants are finite. There is no contradiction, and N2 below confirms the degeneration numerically.
2. **Very dense pairs** ($\varkappa\to0$). One may keep $\sigma$ fixed, e.g. $\sigma=2$ (denser only shortens gaps), so the constants
   stay bounded; a larger $\sigma$ only inflates $\sigma^{2\theta-1}$. There is nothing to break.
3. **Sparsest admissible pairs.** Supercriticality requires both limsups to be $<\frac12$ (KNS Def. 2, which is what NOTE §2 uses). The
   dilation-invariant variant $a^{1/p}b^{1/q}<\frac12$ (KNS Remark after Thm 1) is not claimed and is not needed.
4. **Extreme $\tau$.**
   - $\tau\to0$: $t_*\to\infty$ and $\Phi_\tau=\tau^2t^{\theta_1}$ on $[0,t_*]$.
   - $\tau\to\infty$: $t_*\to0$ and $\Phi_\tau\to\frac{\theta_1}{\theta_0}t^{\theta_0}$.
   - In both limits the Lemma A constants are unchanged, Lemma 5.1's constants are unchanged, and Lemma B switches regimes at $\tau_*$
     with constant $\tau_*^{-1}$. Fine.
5. **Weights outside the class.** I tried high-pass weights such as $(t-t_0)_+$ (and smoothings). They are excluded from $\mathfrak C_\theta$
   by (P5) and the ratio condition, and a frame bound with such weights would in any case be irrelevant here. The non-convex
   K-weight $\min(t^{\theta_0},\tau^2t^{\theta_1})$ itself is not in the class, which is exactly why Lemma 5.1 is needed. The convex
   model costs only $\theta_1/\theta_0$.
6. **Could K-closedness fail at an intermediate $\tau$ through a phase-space "corner" function?** I checked the four
   inside/outside combinations of $(|x|\lessgtr R,\ |\xi|\lessgtr R')$:
   - inside/inside: level $m$ on both sides;
   - outside in $x$, inside in $\xi$, and the reverse: handled by the box balance in Lemma B and by the coupled inequalities (2)–(3)
     in Lemma A;
   - outside/outside: level $k_0$ on both sides.

   The box corner $(R,R')$ lies on the matching curve $|\xi|=|x|^{a}$ of the KNS argument, since $R'\approx R^{p/q}=R^a$. No
   mismatch of scales exists between the function side and the sequence side.
7. **The [CR] counterexample** ($\mathcal D[0,2\pi]$, Fourier coefficients). There the analogue of Lemma B fails, because the
   K-functional of $(H^{s_0}_0,H^m_0)$ exceeds the periodic min-weight functional owing to boundary conditions. The analogue of
   Lemma A is a trivial identity. So the framework does not "prove" the false statement there. Lemma B has no analogue of the
   boundary problem on $\mathbb R$: the cutoff is placed in the phase-space box, and both tails are estimated, as checked in §3.

## 6. Numerics (evidence only; code in `code_audit2/`, outputs `n1_out.txt`, `n1b_out.txt`, `n2_out.txt`–`n9_out.txt`)

Basis: Hermite functions $h_n$ with $\hat h_n=(-i)^nh_n$; quadrature on a fine grid (orthonormality error $10^{-13}$, Fourier relation
error $10^{-13}$). Gram matrices are exact up to quadrature. The parallel sum $G_0:\tau^2G_1$ gives the exact Hilbert-couple
$K_2^2=\inf\|u_0\|^2_{(0)}+\tau^2\|u_1\|^2_{(1)}$ for decompositions inside the chosen subspace, which is an upper bound for the true $K_2$.

**N1/N1b (Lemma B).** Quantity: $\sup_{u\in V_N}K_2(\tau,u)^2/N_\tau(u)^2$ over $\tau\in[10^{-7},3]$.
- $p=q=2$, $(k_0,m)=(\frac12,1)$: at most 1.00. With $(k_0,m)=(\frac12,2)$: at most 1.09, for $N=60,120,200$.
- $p=3,q=\frac32$, $(k_0,m)=(\frac23,2)$:
  - With decompositions restricted to $V_N$, the ratio grows (1.68, 2.00, 2.55 for $N=60,120,200$).
  - When $u_0,u_1$ may use $V_{N'}$ with $N'\ge2N$, the ratio is $\le1.03$ for all $\tau$ ($N=120$ with $N'=240,400$; $N=200$ with
    $N'=400$). The same holds with a dilated basis ($s=\frac12$). So the growth was a truncation artifact: the anisotropic box
    $R'\approx R^2$ does not fit in a Hermite disc.
- The reverse ratio $\sup N_\tau^2/K_2^2$ is always $\le1.95<2$, which is the code sanity check.

**N2/N3 (core of Theorem 5.2).** Quantity: $c(\tau)=\inf_{u\in V_N}\sum_\gamma\min(w_{k_0},\tau^2w_m)|(Tu)_\gamma|^2/N_\tau(u)^2$, separately on
even and odd $u$, for $p=q=2$, $\Lambda=M$ the KNS example with $a\in\{0.5,0.8,0.95,1\}$, $k_0=\frac12$, $m\in\{1,2\}$,
$N\in\{80,160,260\}$.

The single-level constants are $c_{k_0}$ (the $\tau\ge1$ limit) and $c_m$ (the $\tau\to0$ limit). They come out as follows:

| $a$ | $c_{k_0}$ even | $c_{k_0}$ odd | $c_m$ ($m=2$) even | $c_m$ ($m=2$) odd |
|---|---|---|---|---|
| 0.5 | 0.84 | 0.82 | 4.2 | 8.0 |
| 0.8 | 0.46 | 0.10 | 1.09 | 4.5 |
| 0.95 | 0.22 | $3.1\times10^{-3}$ | 0.90 | 0.60 |
| 1 (control), $N=80/160/260$ | 0.13 / 0.085 / 0.051 | $2\times10^{-8}$ / $4\times10^{-12}$ / $9\times10^{-16}$ | — | — |

- For $(k_0,m)=(\frac12,1),(\frac12,2)$ and every $a<1$, $\inf_\tau c(\tau)$ equals $\min(c_{k_0},c_m)$ up to 2% (ratio 0.982–1.000), at
  $N\in\{80,160,260,400\}$.
- For $(k_0,m)=(1,3)$, $a=0.8$ (N4/N5), the even part has a genuine **bounded dip** at intermediate $\tau$. The infimum is $0.669$
  against $\min(c_{k_0},c_m)=0.956$, a ratio of 0.70. It sits at $\tau\approx0.4$–$0.5$, where the crossover radius is $R\approx0.64$–$0.77$, below 1 and
  so near the origin of phase space. (The `R~` values printed in `n5_out.txt` used $\langle R\rangle$ in place of $\langle R\rangle^2$; a
  note in that file corrects them.)
  - The dip is stable in $N$: $0.6700,\ 0.6694,\ 0.6692$ for $N=200,320,480$.
  - So a lower frame bound for the min-weights is not simply the minimum of the two single-level bounds, as expected for
    interpolation of lower bounds. A constant-factor loss that does not grow with $N$ is exactly what Theorem 5.2 allows. A
    failure of uniformity would show as a dip deepening with $N$; none was seen.
  - The small-$\tau$ part of the same profile does move with $N$: at $\tau=10^{-2}$ it reads 2.28, 2.05, 1.92, 1.85 for
    $N=200,320,480,640$ (N8). N8 shows what this is:
    - the minimizer sits outside the box, with rms $|x|=$ rms $|\xi|\approx4$–$5$ against $R(\tau)=3$;
    - its level-$k_0$ frame ratio equals $c_N(\tau)$ to three digits;
    - so the drift is the single-level-$k_0$ ratio of far-out functions settling from above, and it is bounded below by $c_{k_0}\approx0.956$.

    The same holds at $\tau=10^{-3}$ (1.94 at $N=640$, minimizer at rms $|x|\approx6.8>R=5.5$). The dip minimizer at $\tau=0.4$ sits near
    the origin (rms $|x|=0.30$) and its value is unchanged at $N=640$ (0.6689). Neither feature points to non-uniformity.
- In the $a=1$ control, the odd part collapses (the Radchenko–Viazovska odd kernel), and the even part also decays slowly. This shows
  that the numerics can detect a failing frame bound.
- Full $\tau$-profiles (N3) are monotone between $c_m$ and $c_{k_0}$ for:
  - (i) $a=0.95$;
  - (ii) an adversarial pair that is dense (gap product 0.2) except in a window $|x|\in[3,5]$ with gap product 0.49, so that the
    crossover radius $R(\tau)$ sweeps the bad window: even 2.05 down to 0.70, odd 1.80 down to 0.41;
  - (iii) $p=3,q=\frac32$, $a=0.9$, $(k_0,m)=(\frac23,2)$, dilated basis: even 0.62 down to 0.45, odd 0.77 down to 0.047.
- N9 repeats (ii) on a fine $\tau$-grid, 19 values with $R(\tau)$ from 7.3 down to 1.55; N3 had only two radii inside the window.
  The profile is monotone, from $c_m$ to $c_{k_0}$ (even 2.05 to 0.695, odd 1.80 to 0.411 at $N=260$, and the same at $N=200$).
  The infimum over $\tau$ equals $c_{k_0}$, with no dip while $R(\tau)$ crosses $[3,5]$.

**N6 (Lemma 5.1).** I ran 2000 random $(\theta_0,\theta_1,\tau)$ with $\tau\in[10^{-8},10^3]$, in log variables. Results:
- $\min\Phi_\tau/\min(t^{\theta_0},\tau^2t^{\theta_1})=1.000000$ and $\max\Phi_\tau/(\frac{\theta_1}{\theta_0}\min(\dots))=1.000000$;
- $\Phi_\tau'$ is non-decreasing;
- $\log(\Phi_\tau t^{-\theta_1})$ is non-increasing up to $2\cdot10^{-12}$ (rounding);
- the derivative is continuous at $t_*$, with a jump of $10^{-6}$ that comes from the finite-difference step.

**N7 (Lemma 3.1, sharp test).** I minimized $\big[\int\Phi(\xi^2)|\hat g|^2+C_\varepsilon t\Phi'(t^2)\sum_\gamma|g(\gamma)|^2\big]/\big[\Phi(t^2)\int|g|^2\big]$
over a 70-dimensional space of $C^7$ functions supported in $[-1,1]$, as a generalized eigenproblem. The setup was:
- $\Gamma$ has gaps exactly $(1-\varepsilon)/(2t)$ (the worst admissible), $t\in[3,14]$;
- $\Phi$ is a power $t^\theta$ ($\theta\le4$), the KNS truncated power, or $\Phi_\tau$ with its crossover placed near $t^2$.

Results: the minimum is $\ge1.054$ in all 60 trials, and it tends to 1 as $\varepsilon\to0$ (1.054–1.083 at $\varepsilon=0.02$). So the
inequality holds and the test is nearly sharp. Note: a first version used a kinked sine basis. There $\int\xi^{2\theta}|\hat g|^2=\infty$
for $\theta\ge3/2$, the truncated quadrature produced a spurious negative "eigenvalue", and I discarded it (documented in the code header).

What the numerics do **not** show: they work on finite subspaces ($|x|,|\xi|\lesssim8$, about 4–5 powers of ten in $\tau$ where the
crossover is visible). They cannot prove uniformity as $N\to\infty$. They are consistent with Lemma B and Theorem 5.2, and they would
very likely have exposed a scale mismatch between the box and the sequence weights.

## 7. Cosmetic remarks (none affects validity; optional)

- (c1) Lemma A Step 0 (K3). Say explicitly that $K$ is taken so large that every gap meeting $\{|x|\ge K-1\}$ has index $|j|\ge j_0$,
  where $|\lambda_j|^a(\lambda_{j+1}-\lambda_j)\le\varkappa_1$, and has length $\le1$ (and likewise for $M$). This is what justifies
  "$|\lambda_j|\ge|\upsilon|-2$", including on the negative half-line, where $|\lambda_j|$ is the larger endpoint.
- (c2) Lemma A Step 2. The constant is $C_1'=(1+K^{-1})^{2\theta}(1-K^{-1})^{-b}$; the printed $4^{a\theta}2^b$ is a valid upper bound.
- (c3) Lemma A (1c). "For a.e. $\xi$" can be "for every $\xi$".
- (c4) Lemma B. The factors 2 from $|a+b|^2\le2|a|^2+2|b|^2$ in (c) and (d) are suppressed. The final constant is
  $C_B=\max(\tau_*^{-1},\sqrt{2C})$ times the norm-equivalence factor.
- (c5) Theorem 5.2. $C_4$ depends on $\#(F_\Lambda\cup F_M)$, which is finite and fixed by $m$; state it.
- (c6) Lemma 3.1 is labelled "KNS Lemma 3.3(i), localized". It is worth saying that KNS themselves use it in this localized form at
  line 1539, so the localization is not an extra assumption.
- (c7) Lemma A's statement could record that $\mathfrak C_{\theta}\subset\mathfrak C_{\theta'}$ for $\theta\le\theta'$. It is not
  needed, since Theorem 5.2 fixes $\theta=\theta_1$.

## 8. Interface with §2 and §6 (what my items must deliver)

- The §2 Definition is $K(\tau,u;H_{k_0},H_m)\le C\,K(\tau,Tu;\ell_{k_0},\ell_m)$ for $u\in H_{k_0}$, $\tau>0$, with Peetre's $K$ and
  the $H_s$ and $\ell_s$ norms. Theorem 5.2 delivers exactly this for every separated supercritical pair and every $s_0\le k_0<m$.
- Proposition 2.5 needs a fixed $k_0$ and every $m>k_0$ (it takes $m=2k-k_0$). Corollary 2.6 and §6 take $k_0=s_0$.
- I re-derived Proposition 2.5 as a consumer check:
  - The nearest points exist because $X_s$ is closed in the Hilbert space $\ell_s$.
  - $u=f_0-f_1\in H_{k_0}$.
  - The choice $\tau=\alpha/\beta$ gives $K(\tau,Tu)\le2\alpha$.
  - $h=f_0-g_0=f_1+g_1\in H_m$.
  - $w_k=\sqrt{w_{k_0}w_m}$, since the exponent $(2s-1)p+1$ is affine in $s$.
  - $Th\in X_m\subset X_k$.

  I agree with it. The (Ω)/(DN) splitting theorem (Thm 2.4) and Lemmas 2.1–2.3 are auditor 1's scope and are not certified here.
- One dependency to keep in view for the overall claim: Theorem 5.2 uses KNS Theorem 2, a published result, at the single level
  $k_0$ (lower bound, separated pairs) and, through Prop. 2.5, at levels $k_0$ and $m$ (upper bound). It uses the norm in the
  NOTE's typo-corrected form. I checked that KNS's §6.1 output (lines 1683–1686) and §6.3 (lines 1789–1818) produce exactly
  $\int|x|^{2ps}|f|^2+\int|\xi|^{2qs}|\hat f|^2$, consistent with the set definition "$f\in H_{qs},\hat f\in H_{ps}$" (line 412). So the
  typo correction is right and (F1) holds for the norm used.

## 9. Final verdict (hostile auditor 2)

Lemma A **VALID**; Lemma B **VALID**; Lemma 5.1 **VALID**; Theorem 5.2 **VALID**. Their statements are exactly what Proposition 2.5,
Corollary 2.6 and §6 consume. No fatal gap, and no fix that changes any statement or proof step; the remarks in §7 are cosmetic.
This certifies only the hard-analysis part (§3–§5 of `constructor_A.md`). The main theorem still depends on §2 (auditor 1) and on
a blind reconstruction.
