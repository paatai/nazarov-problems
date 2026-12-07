# Hostile audit (with literature-novelty duty) — dirichlet-convex (N137 / P006-Q3)

Curated by Paata Ivanisvili. Hostile auditor's report, 2026-12-07. Audited version: `constructor_A.md` "Version 2 (2026-12-07; adds §6A,
Theorem G, and the numerics at an irrational orientation and for circular segments)"; ledger `NOTE.md` (D1–D9). Source text: archived draft of
[NP] (`kkr.tex`, kept in /tmp only). Scratch code and outputs: `code_audit/` (all files < 1 MB). No git write command was run.

## 0. Summary

| item | verdict | one-line reason |
|---|---|---|
| Theorem B (§3: Lemmas S, U, B0, B3; parts (i)–(iii)) | **VALID** | every step re-derived; cited theorems used within their hypotheses; limit order $\lambda\to\infty$, then $\eta\to0$, $N_0\to\infty$, $\varepsilon\to0$ is correct |
| Corollary C (§4) | **VALID** | all inequalities re-derived, all constants recomputed to 10 digits; numerics agree |
| "The answer to (P) is NO" | **ESTABLISHED** (under the reading (P) of `NOTE.md`, which is faithful) | Corollary C + Theorem B(iii): $\lim_\lambda L_\lambda/\widetilde L_\lambda\ge0.0864\log\frac a{2b}\to\infty$ along fixed axis-parallel centred ellipses |
| Proposition D (§5) | **VALID** | constants $3.5744$, $1.5141$, $0.5946$, $27.51<28$ recomputed; dispersion argument correct |
| Theorem E (§6) | **VALID** (uses the classical two-term asymptotics (F4)) | kernel normalisation, ray argument, Hessian argument and constant $2\rho_{\max}/\pi$ checked |
| Theorem G (§6A) | **VALID** (uses (F4) locally) | Lemmas G1–G4, U′ and the order $\varepsilon\to N_0\to\delta'\to(\eta,\delta)$ checked |
| Remark F (§7) | **VALID** | one-line Fubini identity; elementary |
| Theorem A (§2, conditional) | **VALID WITH FIXES** (as a conditional derivation) | correctly derived from the polygon-lebesgue results it names; fix A1 below (one more dependency must be listed) |

**Fatal errors: none found.** **Required fixes** (no change to any statement or proof):
- **A1 (Theorem A tag).** Step 2 uses "the formula in the proof of Theorem 1′ (polygon file §9.2)" ($\|f_{p/q}\|_1\le(1+\sum_{K_q}|w_k|)\Lambda_N$), which is
  not among the listed dependencies "Lemmas 1, 2′, 7′, 10 (with fix F1) and Prop. 12(a)". Add "the displayed bound in the proof of Theorem 1′
  (hostile-VALID in `targets/polygon-lebesgue/AUDIT.md`)" to the conditional tag in §0 and §2.
- **L1 (literature; affects the ledger and any write-up).** (a) Theorem B(ii) with $a=b$ proves that $\lim_{N\to\infty}N^{-1/2}L_N$ exists for the
  circular partial sums of double Fourier series. This is the case $m=2$, $\alpha=0$ of the question posed by Babenko (preprint 1971, English
  translation 2018) and Shapiro (1975), which Liflyand called "the main open problem in this subject" (2006 survey) and "yet remains unsolved"
  (2018). The file must cite these sources and say this explicitly (§6.1 below). (b) The order of the upper bound in Corollary C is known
  (Podkorytov 1977; Yudin–Yudin 1977, Cor. 2; restated as Corollary 2 in Liflyand–Podkorytov–Skopina 2026), and so is $\widetilde L_\lambda\asymp(\lambda b)^{1/2}$
  (LPS 2026, Prop. 1). Only the lower bound of Corollary C (necessity of the factor $\log\frac ab$) is new, and LPS 2026 state it as open. `NOTE.md` §3 should record
  all this.

**Optional remarks** (no change needed): O1–O7 in §7.

**Interpretation.** (P) (absolute constants, $\lambda_0(W)$ allowed to depend on $W$) is the faithful reading of [NP]. In the source, the two-sided
comparison with $W$-dependent constants for polygons was already listed as known (item 1, $c(W)\log^2\lambda\le L_\lambda\le C(W)\log^2\lambda$, together with
$\widetilde L_\lambda\sim c(W)\log^2\lambda$). So the new content of "In particular we obtain … with some absolute constants $c$ and $C$" is the absoluteness, and
"whether the same is true for … (convex, say) domains" asks about absolute constants. Each ellipse $E_{a,b}$ is a fixed, smooth, centrally symmetric
convex body containing $0$; increasingly eccentric ellipses are a legitimate negative answer. Alternative readings and what the results give
under them: §4.

**Novelty** (details and the list of searches in §6):
- Theorem B(ii), the existence of $\lim\lambda^{-1/2}L_\lambda$ with an explicit random-phase constant: NEW AS FAR AS WE CAN TELL. For the disc it settles
  a question that had been open since 1971 (case $m=2$, $\alpha=0$).
- Corollary C: the upper-bound order is KNOWN; the lower bound and the resulting unboundedness of $L/\widetilde L$ are NEW AS FAR AS WE CAN TELL. They
  answer, for a fixed ratio of the axes and $\lambda\to\infty$, the necessity question raised in LPS 2026.
- The negative answer to [NP]'s question: NEW AS FAR AS WE CAN TELL.
- Proposition D (orientation dependence, $(a/b)^{1/4}$): NEW AS FAR AS WE CAN TELL.
- Theorems E and G (sharp constants $1$ and $1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$): PARTLY KNOWN. The $W$-dependent orders are classical; the constants
  are new as far as we can tell.
- Remark F: elementary, likely folklore.
- Theorem A: PARTLY KNOWN. [NP] asserted absolute constants for polygons with an outlined proof; the explicit constants are new.

## 1. Theorem B (centred ellipses) — line-by-line

### 1.1 Lemma S (smoothing)
- (a) $g=\chi_{\lambda W}*\varphi_\varepsilon\in C_c^\infty$, so Poisson summation (F1) applies with absolute convergence on both sides.
  $\widehat g(\eta)=\widehat{\chi_{\lambda W}}(\eta)\widehat\varphi(\varepsilon\eta)$, and $\widehat{\chi_{\lambda W}}(\eta)=\int_{\lambda W}e(-x\cdot\eta)dx=\widetilde{\mathcal D}_\lambda(-\eta)$. Then
  $\sum_kg(k)e(k\cdot\xi)=\sum_n\widehat g(n-\xi)=\sum_n\widetilde{\mathcal D}_\lambda(\xi-n)\widehat\varphi(\varepsilon(n-\xi))$; substituting $n\to-n$ and using that $\widehat\varphi$ is even gives (a). OK.
- (b) Parseval on $Q$ (orthonormal $e(k\cdot\xi)$): $\|\mathcal D_\lambda-P_\lambda\|_2^2=\sum_k|\chi_{\lambda W}(k)-g(k)|^2$. We have $0\le g\le1$, and $g(k)=\chi_{\lambda W}(k)$ whenever
  $\operatorname{dist}(k,\partial\lambda W)\ge\varepsilon$, since $\operatorname{supp}\varphi_\varepsilon\subset\overline{B(0,\varepsilon)}$ and the open ball $B(k,\varepsilon)$ lies on one side of the boundary (the boundary is null). OK.
- Count of points near an arc. With $|F'|\le1$ we get $|n-f(m)|\le|n-f(x_0)|+|x_0-m|<2\varepsilon$, plus at most two end integers. For $\varepsilon\le\frac18$, at
  most one admissible $n$ per $m$; even two would be harmless.
- Erdős–Turán (F6), as in Kuipers–Niederreiter Ch. 2, Thm 2.5, is applied to the two intervals $[0,2\varepsilon)$, $(1-2\varepsilon,1)$. The constants
  $6/(H+1)$ and $4/\pi$ match the cited form, and $\frac1h-\frac1{H+1}\le\frac1h$ is harmless.
- Van der Corput (F5), as in Titchmarsh Thm 5.9, needs $f$ real and $C^2$ with $f''$ of constant sign, $\lambda_2\le|f''|\le h\lambda_2$, and $b\ge a+1$.
  Here $\ell f(x)=\ell\lambda F(x/\lambda)$ gives $\ell f''=\ell F''(x/\lambda)/\lambda$. Since $F''$ is continuous with $|F''|\in[\kappa_-,2^{3/2}\kappa_+]$, its sign is constant on each
  arc, so $r=\ell\kappa_-/\lambda$ and $\kappa=2^{3/2}\kappa_+/\kappa_-$. The interval length is $\le\lambda\operatorname{diam}W$, so the bound is
  $C(\kappa\lambda\,(\ell/\lambda)^{1/2}+(\lambda/\ell)^{1/2})\le C_W\lambda^{1/2}(\ell^{1/2}+\ell^{-1/2})$. OK.
- Summing $\frac1\ell(\cdot)$ over $\ell\le H$ gives $C_W\lambda^{1/2}H^{1/2}$ (the $\ell^{-1/2}$ part gives $O(\lambda^{1/2})$), and $H=\lceil\lambda^{1/3}\rceil$ gives
  $N_\varepsilon(\lambda)\le C_W(\varepsilon\lambda+\lambda^{2/3})$. For the disc this is just $4\pi\varepsilon\lambda+O(\lambda^{2/3})$ (circle problem). OK.
- Facts on $\widehat\varphi$ (real, even, $|\widehat\varphi|\le1$, $\widehat\varphi(\eta)\ge1-C_\varphi|\eta|^2$): standard. OK.

### 1.2 Lemma U (non-stationary phase; equidistribution)
- (a) $Z_t\downarrow Z_0$, which is null by hypothesis, so $\int_{Z_t}|f|<\delta$ for small $t$ (absolute continuity). $V=\{|\nabla\Phi|>t/2\}$ is open and
  contains $K\setminus Z_t$, and $C_c^\infty(V)$ is dense in $L^1(V)$. With $X=g\nabla\Phi/(2\pi i|\nabla\Phi|^2)\in C^1_c$ (needs $\Phi\in C^2$) we have
  $X\cdot\nabla e(\lambda\Phi)=\lambda g\,e(\lambda\Phi)$, so one integration by parts gives $O(\lambda^{-1})$. The comparison
  $|\int_Kfe(\lambda\Phi)-\int g\,e(\lambda\Phi)|\le\int_{Z_t}|f|+\|f\mathbb 1_{K\setminus Z_t}-g\|_1$ is correct. OK.
- (b) Fejér means in $N$ variables form a positive approximate identity. Since $F$ is uniformly continuous on the compact set $K\times\mathbb T^N$,
  $F_R\to F$ uniformly, including in the parameter $\xi$. $F_R$ contains only frequencies $c\in\mathcal C$, and its $c=0$ coefficient equals $\widehat F(\xi,0)$. Each $c\ne0$
  term tends to $0$ by (a) with $f=\widehat F(\cdot,c)\in C(K)$. OK.

### 1.3 Lemma B0
$\widetilde{\mathcal D}_\lambda(\xi)=\lambda^2\widehat{\chi_E}(-\lambda\xi)$. (F3) follows from $\widehat{\chi_B}(\eta)=J_1(2\pi|\eta|)/|\eta|$ and $E=M^{-1/2}B$:
$\widehat{\chi_E}(\eta)=|\det M^{-1/2}|\,\widehat{\chi_B}(M^{-1/2}\eta)$ and $|M^{-1/2}\eta|=h_E(\eta)$. With $z=2\pi\lambda h$:
$\frac{\lambda|E|}{\pi h}\sqrt{\frac2{\pi z}}=\lambda^{1/2}\frac{|E|}{\pi^2}h^{-3/2}=\lambda^{1/2}A$. The remainder is $\frac{\lambda|E|}{\pi h}\sqrt{\frac2{\pi z}}\frac{C_J}z=O(|E|\lambda^{-1/2}h^{-5/2})$, and the global bound
$\min(\lambda^2|E|,C_1|E|\lambda^{1/2}h^{-3/2})$ comes from $|J_1(z)|\le\min(z/2,C_Jz^{-1/2})$. All OK.

### 1.4 Lemma B3 (non-degeneracy)
$h$ is the square root of a positive definite form, so it is real-analytic on $\mathbb R^2\setminus0$. $\Omega$ (the plane minus finitely many points) is
connected. (F7) applied to $|\nabla\Phi_c|^2$ shows that $\Phi_c$ is constant on $\Omega$. Near $-n_0$ the other terms are analytic, so $h$ would be $C^1$ at
$0$, which is false: $t\mapsto|t|h(\eta)$. This also covers $c_0=0$, where no singular point lies in $Q$: the contradiction is obtained at a point
$-n_0\notin Q$ after analytic continuation. That is exactly why the lemma is stated on $\Omega$, not on $Q$. OK.

### 1.5 Theorem B
- **(i)** On $Q_\eta$ and for $\lambda\ge1/\eta$, B0 gives $\lambda^{-1/2}|\widetilde{\mathcal D}_\lambda|=A|\cos(2\pi\lambda h-\frac{3\pi}4)|+O_\eta(\lambda^{-1})$ uniformly. Lemma U(b) applies with $N=1$:
  $\nabla h(\xi)\cdot\xi=h(\xi)>0$, so every multiple $ch$, $c\ne0$, has no critical point. $\int_0^1|\cos(2\pi\theta-\frac{3\pi}4)|d\theta=\frac2\pi$. Small set:
  $\int_{h<\eta}h^{-3/2}=\frac1{ab}\int_{|\zeta|<\eta}|\zeta|^{-3/2}=\frac{4\pi\eta^{1/2}}{ab}$, so its contribution is $O(\eta^{1/2})$ uniformly in $\lambda$. OK.
- **(ii)** Checked in this order.
  - Truncation: $|\xi+n|\ge|n|/2$ for $\xi\in Q$ and $n\ne0$, and $h\ge b|\cdot|$. $\tau(N_0)$ is finite and tends to $0$ for fixed $\varepsilon$ (Schwartz decay of
    $\widehat\varphi$); the bound holds on all of $Q$.
  - Expansion: on $Q_\eta$, $h(\xi+n)\ge\eta$ for every $n$ ($n\ne0$ gives $h\ge b/2>\eta$), so B0 applies to all $|n|\le N_0$ once $\lambda\ge1/\eta$. The remainders add up to
    $O_{\varepsilon,\eta}(\lambda^{-1})$ after normalisation.
  - Equidistribution: $F$ is continuous on $Q_\eta\times\mathbb T^S$. The phases $h(\cdot+n)$ are analytic on a neighbourhood of $Q_\eta$ that avoids every
    $-n$ ($0\notin Q_\eta$, and $-n\notin Q$ for $n\ne0$). B3 covers every $c\in\mathbb Z^S\setminus0$, in particular every $c\in\mathcal C\setminus0$. By shift invariance
    $\widehat F(\xi,0)=\mathbb E|\sum\cdots\cos2\pi\theta_n|$.
  - Combination: by $||\mathcal D|-|P||\le|\mathcal D-P|$ and Lemma S(b), $\lambda^{-1/2}\|\mathcal D_\lambda-P_\lambda\|_1\le(C_E\varepsilon+C_E\lambda^{-1/3})^{1/2}$.
  - On $Q\setminus Q_\eta$: $|P_\lambda|\le|\widetilde{\mathcal D}_\lambda(\xi)|+\sum_{n\ne0}|\cdots|\le C_1|E|\lambda^{1/2}h^{-3/2}+C_{E,\varepsilon}\lambda^{1/2}$. OK.
  - Model limits:
    - $N_0$-tail: $(\frac12\sum_{|n|>N_0}A(\xi+n)^2)^{1/2}\to0$ uniformly on $Q$.
    - $\eta$-part: $\int_{Q\setminus Q_\eta}(A+C_E)\to0$.
    - $\varepsilon\to0$: dominated convergence with dominator $(\frac12\sum_nA^2)^{1/2}\le A(\xi)+C_E$, integrable because $A\sim|\xi|^{-3/2}$ in two dimensions.
  - Order of choices: given $\delta$, choose $\varepsilon$ (Lemma S error and $|I(\varepsilon)-\Lambda|$), then $N_0$ (both tails, which depend on $\varepsilon$), then $\eta$, then
    $\lambda\ge\lambda_1(\varepsilon,N_0,\eta)$. No uniformity is used beyond what is proved. OK.
- **(iii)** Conditional Jensen gives $\Lambda\ge\widetilde\Lambda$. Strictness: $\sum_{n\ne0}A(\xi+n)=\infty$ (terms $\asymp|n|^{-3/2}$ on $\mathbb Z^2$), so $P(Y>t)>0$ for all $t$
  (independence plus $P(\text{rest}\ge0)\ge\frac12$ by symmetry). Then $\mathbb E|c+Y|\ge\mathbb E\max(|c|,|Y|)>|c|$. Moments:
  $\mathbb EX^4=\frac34(\sum a^2)^2-\frac38\sum a^4\le3\sigma^4$ with $\sigma^2=\frac12\sum a^2$ (recomputed: $\mathbb E\cos^4=\frac38$). Hölder gives
  $\mathbb E|X|\ge\sigma/\sqrt3$, hence $\frac{\mathcal S}{\sqrt6}\le\Lambda\le\frac{\mathcal S}{\sqrt2}$. Passage to infinite sums via $L^2(d\theta)$ convergence and Fatou. OK.

Hostile attempts that failed:
1. Lattice points exactly on $\partial(\lambda E)$: absorbed in Lemma S(b), since only the count near the boundary matters.
2. A boundary convention that gives points on $|k|=N$ weight $\frac12$ or $0$ (as in Babenko's and Liflyand's definitions): it changes the kernel by a sum
   over $|k|=N$, whose $L^1$ norm is at most its $L^2$ norm, $r_2(N^2)^{1/2}=N^{o(1)}$. Invisible after division by $N^{1/2}$.
3. Non-uniformity of Lemma U(b) in the parameters: it is used only for fixed $(\varepsilon,N_0,\eta)$.
4. A trigonometric-polynomial approximation of $F$ that introduces frequencies outside $\mathcal C$: Fejér means do not do that.
5. Whether "for $\xi\notin\mathbb Z^2$ the series converges in $L^2(d\theta)$" is enough to define $\Lambda$: yes, since $\mathbb E|X|$ is continuous in $L^2$.

## 2. Corollary C — re-derivation and constants

- Elementary lemma ($f\ge0$ even, non-increasing on $[0,\infty)$): $\int f-f(0)\le\sum_jf(y_0+j)\le\int f+f(0)$. Standard. For $f(y)=(\alpha^2+b^2y^2)^{-3/2}$:
  $\int f=\frac2{b\alpha^2}$, $f(0)=\alpha^{-3}$. OK.
- $\widetilde\Lambda=\frac2\pi\int_QA=\frac2{\pi^2}\int_{R_{a,b}}|\zeta|^{-3/2}d\zeta$ (substitution $\zeta=(a\xi_1,b\xi_2)$, $d\xi=d\zeta/(ab)$). Upper bound:
  $\int_{\mathbb R}(\zeta_1^2+\zeta_2^2)^{-3/4}d\zeta_1=B(\frac12,\frac14)|\zeta_2|^{-1/2}$ and $\int_{-b/2}^{b/2}|\zeta_2|^{-1/2}=2\sqrt{2b}$. Lower bound: the disc of radius $b/2$,
  $2\sqrt2\pi\sqrt b$. OK.
- Lower bound for $\mathcal S$: keep only the column $n=(0,j)$, with $\alpha=a|\xi_1|\ge b$, so that $\frac2{b\alpha^2}-\frac1{\alpha^3}\ge\frac1{b\alpha^2}$. This gives
  $\sum A^2\ge\frac b{\pi^2\xi_1^2}$ and $\mathcal S\ge\frac{2\sqrt b}\pi\log\frac a{2b}$ for $a\ge2b$. OK. (The grid check shows that the worst value of
  $\alpha^2\sum_jf$ is $1.98$, so this step is loose by a factor $\approx\sqrt2$; not an error.)
- Upper bound for $\mathcal S$:
  - $n_1\ne0$: $\alpha\ge a|n_1|/2$, and $\frac8{a^3|n_1|^3}\le\frac8{ba^2n_1^2}$ because $b\le a|n_1|$. Total $\frac{a^2b^2}{\pi^2}\frac{32\zeta(2)}{ba^2}=\frac{16b}3$.
  - $n_1=0$, $j\ne0$: $|\xi_2+j|\ge|j|/2$ gives $\sum_{j\ne0}\le16\zeta(3)b^{-3}$, i.e. $\le\frac{16\zeta(3)}{\pi^2}\frac{a^2}b=1.9487\frac{a^2}b$. Alternatively, by the lemma and
    $a|\xi_1|\ge b$, $\le\frac{3b}{\pi^2\xi_1^2}$.
  - Integration, using $\sqrt{x+y}\le\sqrt x+\sqrt y$: $\sqrt{16/3}=2.3094$; $2\sqrt{1.9487}\cdot\min(1,\frac{2b}a)\le2.7919$; $\frac{2\sqrt3}\pi\log^+\frac a{2b}=1.1027\log^+$.
  - Final: $\frac\pi{2\sqrt2}+\frac{5.1013}{\sqrt2\cdot1.80063}+\frac{1.10266}{\sqrt2\cdot1.80063}\log^+=1.11072+2.00328+0.43301\log^+\le3.12+0.434\log^+$. OK.
- All constants recomputed with 30-digit arithmetic (`code_audit/constants.py`, output `constants_out.txt`):

  | constant | value |
  |---|---|
  | $B(\frac12,\frac14)$ | $5.244115109$ |
  | $\frac2{\pi^2}2\sqrt2B$ | $3.005712654$ |
  | $\frac{4\sqrt2}\pi$ | $1.800632632$ |
  | $\frac2{\pi\sqrt6}$ | $0.2598989337$ |
  | ratio | $0.0864683\ge0.0864$ |
  | $\frac{16\zeta(3)}{\pi^2}$ | $1.948701$ |
  | $\frac{32\zeta(2)}{\pi^2}$ | $\frac{16}3$ |
  | $\sqrt{16/3}$ | $2.309401$ |
  | $2\sqrt{16\zeta(3)/\pi^2}$ | $2.791918$ |
  | $\frac{2\sqrt3}\pi$ | $1.102658$ |
  | sum | $3.114004\le3.12$ |
  | log coefficient | $0.4330127\le0.434$ |

  Brute-force checks of the intermediate inequalities ($b=1$; $a\in\{1,2,4,16,64,1000\}$, 300 random $\xi\in Q$ each, column sums with $4\cdot10^5$ terms):
  U1 worst $0.245\le1$, U2a $0.437\le1$, U2b $0.666\le1$, lower bound worst $1.979\ge1$. All correct.
- Consequence for (P+): $a/b>2e^{C/0.0864}$ gives $\lim L/\widetilde L>C$, hence $L_\lambda>C\widetilde L_\lambda$ for all $\lambda\ge\lambda_0(E)$. OK.

## 3. Numerics (evidence only; independent code)

`code_audit/direct.py` sums each column of lattice points exactly as a one-dimensional Dirichlet kernel, uses an FFT in the other variable, and
takes a midpoint Riemann sum with oversampling 8 (validated against brute force in `brute_check.py`, agreement $10^{-4}$; oversampling 4 vs 8: $\le0.05\%$).
$\widetilde L$ comes from a radial one-dimensional formula, with Gauss–Legendre quadrature between consecutive zeros of $J_1(2\pi r)$. This quadrature agrees to
$10^{-14}$ with an independent evaluation (`recompute_lt.py`). Axis-parallel centred ellipses with exact aspect ratio, $b=1$, $\lambda=Y+0.37$.
- Correction to our own code: an earlier version of the $\widetilde L$ quadrature used fixed half-unit panels, which straddle the kinks of $|J_1|$. It was
  $0.05$–$0.11\%$ too high. The values below are the corrected ones (`direct_lt_fixed.txt`); the stored $L$ values were unaffected.

| $a/b$ | $L/\widetilde L$ at $\lambda=25.37,\,50.37,\,100.37,\,200.37$ | $L/\sqrt\lambda$ at $\lambda=100.37,\,200.37$ | model $\widetilde\Lambda$, $\Lambda$, $\Lambda/\widetilde\Lambda$ (ours) | constructor's model |
|---|---|---|---|---|
| 1 | 1.0993, 1.0945, 1.0914, 1.0897 | 2.0153, 2.0308 | 1.9049, 2.0705, 1.0869 | 1.9049, 2.0735, 1.0885 |
| 4 | 1.1586, 1.1538, 1.1521, 1.1500 | 2.7374, 2.7519 | 2.4343, 2.7922, 1.1470 | 2.4343, 2.7959, 1.1485 |
| 16 | 1.3046, 1.2992, 1.2957, 1.2936 | 3.4478, 3.4642 | 2.7192, 3.5038, 1.2885 | 2.7192, 3.5068, 1.2896 |
| 64 | 1.4947, 1.4867, 1.4817, 1.4782 | 4.1549, 4.1702 | 2.8624, 4.2083, 1.4702 | 2.8624, 4.2125, 1.4717 |

**Our model method** (`model.py`), independent of the constructor's characteristic-function code:
- We compute $\Lambda-\widetilde\Lambda=\int_Qg$, where $g=\mathbb E_Y\psi(|Y|)$ integrates the $n=0$ phase exactly:
  $\psi(y)=\frac2\pi[y\arcsin m-a_0(1-\sqrt{1-m^2})]$, $m=\min(1,y/a_0)$.
- In $Y$, the 32 largest amplitudes are sampled by Monte Carlo ($M=8000$ samples, fresh at every node) and the rest is replaced by a Gaussian.
- The $\xi$-integral uses Gauss–Legendre quadrature on geometric panels; 6 and 8 nodes per panel agree to $4\cdot10^{-4}$ relative (`model_n6.txt`,
  `model_n8.txt`).

**Disc at larger $\lambda$** (`direct_disc.txt`; $\widetilde L$ corrected in `direct_lt_fixed.txt`). At $\lambda=400.37,\ 800.37,\ 1600.37$:
$L/\sqrt\lambda=2.0414,\ 2.0513,\ 2.0566$, $\ \widetilde L/\sqrt\lambda=1.8757,\ 1.8843,\ 1.8903$, $\ L/\widetilde L=1.0883,\ 1.0887,\ 1.0880$.
- $\widetilde L$ converges cleanly to the formula value: $(1.9049-\widetilde L/\sqrt\lambda)\sqrt\lambda=0.584,\ 0.583,\ 0.584$.
- $(2.0705-L/\sqrt\lambda)\sqrt\lambda=0.553,\ 0.562,\ 0.582,\ 0.543,\ 0.556$ for $\lambda=100.37,\ldots,1600.37$. This is flat, consistent with our $\Lambda(\text{disc})=2.0705$.
  With the constructor's $2.0735$ the same products are $0.583,\ 0.604,\ 0.642,\ 0.628,\ 0.676$, drifting upward.
- So the large-$\lambda$ data mildly favour $2.0705$ over $2.0735$. The ratio $L/\widetilde L$ does not discriminate: $L$ and $\widetilde L$ converge at similar
  relative rates, and both values predict a ratio near $1.088$ at these $\lambda$.
- The difference ($0.15\%$) is within the constructor's stated accuracy of $0.5\%$; immaterial (remark O7).

**Large eccentricity** (`direct_big.txt`), $\lambda=100.37$:
- $a/b=256$: $L/\sqrt\lambda=4.8601$, $\widetilde L/\sqrt\lambda=2.8757$, ratio $1.6900$.
- $a/b=1024$: $5.5651$, $2.9115$, ratio $1.9114$.
- Increments of $L/\sqrt\lambda$ per factor 4 in $a/b$: $0.722,0.710,0.707,0.705,0.705$, i.e. slope $0.5086$ per unit of $\log(a/b)$. This matches the constructor's
  heuristic $\frac{2\sqrt2}{\pi^{3/2}}=0.5079$ (Remark after Corollary C).
- $\widetilde L/\sqrt\lambda$ saturates near $3.006\sqrt b$, so $L/\widetilde L$ grows like $0.169\log\frac ab$, as Corollary C predicts (proved bounds: slope between $0.0864$ and $0.434$).

**Irrational orientation** (`rot_direct.py`, `rot_model.py`; outputs `rot_direct_out.txt`, `rot_model_out.txt`). Centred ellipse with semi-axes $aY$ along
$(\cos\varphi,\sin\varphi)$ and $Y$ along the orthogonal direction, $\varphi=0.618$, $a\in\{4,16\}$. Neither axis is a lattice direction.
- Checks of our direct code: brute force on a small rotated ellipse agrees to $5\cdot10^{-5}$ for both $L$ and $\widetilde L$; at $\varphi=0$ it reproduces `direct.py`.
- Direct $L$ agrees with the constructor's `code_A/rot_centred.txt` to $0.02$–$0.05\%$ at $Y=30,60,120$, and $\widetilde L$ agrees to $10^{-5}$.
- At $Y=240$: $L/\sqrt Y=2.8833$ ($a=4$) and $4.1070$ ($a=16$). Two-point extrapolations in $Y^{-1/2}$ give $2.921$–$2.924$ and $4.145$–$4.152$.
  The same extrapolation of $\widetilde L/\sqrt Y$ gives $2.5074$ and $2.9078$.
- Our model code (uniform $160^2$ and $320^2$ grids, written independently of the constructor's) gives $\widetilde\Lambda=2.5074,\ 2.9076$ and $\Lambda=2.9195,\ 4.1416$.
  The constructor's values (`code_A/limit_rot_out.txt`) are $2.5074,\ 2.9076$ and $2.9199,\ 4.1421$.
- At $\varphi=0$ the same model code gives $\Lambda=2.7923$ ($a=4$) and $3.5034$ ($a=16$), agreeing with `model.py` ($2.7922$, $3.5038$).
- So Theorem B's limit formula is confirmed numerically at an orientation where the reciprocal lattice is not aligned with the ellipse.

## 4. Interpretation of (P)

Source ([NP] draft, last paragraph of §6, lines 1555–1567): "In particular we obtain that for large $\lambda\ge\lambda_0(W)$ $c\iint|\widetilde{\mathcal D}_\lambda|\le\iint|\mathcal D_\lambda|\le
C\iint|\widetilde{\mathcal D}_\lambda|$ with some absolute constants $c$ and $C$. An interesting unsolved problem is whether the same is true for arbitrary
not very bad (convex, say) domains $W$, not only for polygons."

- Why "absolute" is the operative word. The introduction of the same draft (lines 444–460) lists as already known:
  - item 1): $c(W)\log^2\lambda\le L_\lambda\le C(W)\log^2\lambda$ for every polygon;
  - item 2): $\iint|\widetilde{\mathcal D}_\lambda|\sim c(W)\log^2\lambda$.

  So the two-sided comparison with $W$-dependent constants was trivial for polygons before [NP]. "In particular" refers to the absoluteness delivered
  by their Proposition 2, and "the same" can only mean absolute $c,C$ (with $\lambda_0(W)$ depending on $W$). `NOTE.md`'s (P) is faithful.
- Do eccentric ellipses legitimately answer? Yes. (P) quantifies over all convex $W\ni0$ with constants independent of $W$. Each $E_{a,b}$ is a fixed
  convex body (smooth, positively curved, symmetric, $0$ in the interior), and for each one the limit ratio exists and exceeds $0.0864\log\frac a{2b}$.
  - "Not very bad" refers to the regularity of an individual domain. Ellipses are about as good as convex domains get, and the source names convexity as
    its example.
  - Polygons do have absolute constants, including arbitrarily eccentric polygons, and this is consistent. An eccentric polygon that approximates $E_{a,b}$
    behaves like the ellipse up to some $\lambda$ and reaches its $\log^2\lambda$ regime only for $\lambda\ge\lambda_0(W)$; that is why $\lambda_0$ depends on $W$.
- The answer NO is not a triviality hidden in the regime. LPS 2026 observe that $\widetilde L$ stays bounded when only the long axis grows while
  $L\to\infty$, so $L/\widetilde L$ is unbounded over all diagonal dilations. That regime has $\lambda b$ fixed, i.e. $W$ not fixed, and does not answer (P).
  Corollary C works at fixed $W$ with $\lambda\to\infty$.
- Alternative readings and what the results say:
  1. **$W$-dependent constants** ($c(W)\widetilde L\le L\le C(W)\widetilde L$ for $\lambda\ge\lambda_0(W)$). The answer is not NO. It is YES for:
     - ellipses (Theorem B: the limit ratio exists in $(1,\infty)$);
     - $C^\infty$ positively curved domains (Theorem E; the orders were classical);
     - class $\mathcal K$: lower bound by Theorem G; upper bound from Yudin's $L_{\lambda W}\le C_W\lambda^{1/2}$ for convex $W$ together with G(a). This is not stated in the
       file (O6).
     - polygons ([NP] items 1–2).

     It is open for general convex $W$ (e.g. Podkorytov's domains, where both quantities may lie anywhere between $\log^2\lambda$ and $\lambda^{1/2}$).
  2. **Constants depending only on a quantitative "badness" parameter.**
     - Curvature pinching: Theorem E gives $c=1-o(1)$ and $C=1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$.
     - Eccentricity: within centred ellipses, Proposition D(a) bounds the ratio by $1.12+0.60\sqrt{a/b}$ uniformly in the orientation. Corollary C shows that some
       dependence is unavoidable, and Proposition D(b) shows that the growth in $a/b$ depends on the arithmetic of the orientation.
     - Under this reading the answer is YES for those classes.
  3. **Only the lower inequality** (P−). Not refuted: proved for $\mathcal K$, $C^\infty$ curved domains, ellipses, conditionally for polygons, and on average
     over translates for every $W$; open in general. The constructor states this correctly.
  4. **Integer $\lambda$, or a closed/open/half-weight boundary convention.** No effect; every statement holds for real $\lambda\to\infty$.

## 5. Other items

### 5.1 Proposition D — VALID
- $\widetilde\Lambda$ bounds.
  - The smallest singular value of $T$ is $b$, so $|T^{-1}\zeta|_\infty\le|T^{-1}\zeta|\le|\zeta|/b$ and $T(Q)\supset\{|\zeta|\le b/2\}$, giving $\widetilde\Lambda\ge1.8006\sqrt b$.
  - $|\xi\cdot v|\le|v|_1/2\le2^{-1/2}$, so $T(Q)\subset\{|\zeta_2|\le b/\sqrt2\}$ and $\widetilde\Lambda\le\frac2{\pi^2}\,4(b/\sqrt2)^{1/2}B(\frac12,\frac14)=3.574414874\sqrt b$.
- (a) Cauchy–Schwarz over translates of $Q$ (they tile; $|Q|=1$) gives $\int_Q(\sum_{n\ne0}A^2)^{1/2}\le(\int_{\mathbb R^2\setminus Q}A^2)^{1/2}$.
  - $\mathbb R^2\setminus Q\subset\{|\eta|>\frac12\}\subset\{|\eta\cdot u|\ge\frac1{2\sqrt2}\}\cup\{|\eta\cdot v|\ge\frac1{2\sqrt2}\}$.
  - $\int_{|y_1|\ge c}\int(a^2y_1^2+b^2y_2^2)^{-3/2}=\frac4{ba^2c}$, so $\int h^{-3}\le8\sqrt2(\frac1{ba^2}+\frac1{ab^2})\le\frac{16\sqrt2}{ab^2}$.
  - Hence $\int A^2\le\frac{16\sqrt2a}{\pi^2}$, $\sqrt{16\sqrt2/\pi^2}=1.514145526$, and the ratio is $\le1.1107+0.5946\sqrt{a/b}$. OK.
- (b) Convergents of $\beta$.
  - $|i\gamma_k|<1/q_{k+1}$, and $\{ip_k/q_k\}_{i\le q_k}$ is the full set of residues, so the points are within $\frac1{2q_k}+\frac1{q_{k+1}}\le\frac3{2q_k}$ of every point of the circle.
  - $\gamma/q_k\le\|q_k\beta\|<1/q_{k+1}$ gives $q_k>\gamma q_{k+1}>\gamma J$.
  - The line $t\sigma v$ meets $x_1=j$ at height $j\beta$. For $t\in[R,2R]$ there are at least $\lfloor R|v_1|\rfloor-1\ge R|v_1|/2$ values of $j$ (valid for $R|v_1|\ge4$). Matching the
    $x_1$-coordinate shifts the heights by the constant $\{\xi_1\}\beta$, which does not affect density; losing one end value of $j$ is harmless.
  - $h(\zeta)\le aC_v/R+b(2R+C_v/R)\le(2C_v+2)\sqrt{ab}$ for $R=(a/b)^{1/2}\ge1$, and $A(\zeta)\ge(ab)^{1/4}/(\pi(2C_v+2)^{3/2})$.
  - $3.575\sqrt6\pi=27.506<28$. OK.

### 5.2 Theorem E — VALID (with the classical (F4))
- Kernel. (F4) with $-\lambda\xi=r\omega$ gives $c_\pm$ as stated. For the disc the bracket is $2\cos(2\pi r-\frac{3\pi}4)$, matching (F2)/(F3); for the ellipse, $\rho=a^2b^2h^{-3}$
  reproduces B0. $|M|$ depends on $\theta_1+\theta_2$ only, and $\nabla w\cdot\xi=w>0$.
- (a) Subharmonicity gives $\int_0^1|c_+e(\theta)+c_-|\ge\max(|c_+|,|c_-|)$, and $\int_{|\xi|\le1/2}|\xi|^{-3/2}=2\sqrt2\pi$ gives $(2\rho_{\min})^{1/2}$. OK.
- (b) Pairing with the truncated sign $\sigma$.
  - $|z|^2/\max(|z|,d)\ge|z|-d$, and $z\mapsto\bar z/\max(|z|,\delta)$ is $\frac2\delta$-Lipschitz.
  - Cross terms $n\ne0$: the frequencies are $(k_1,k_2,1,0)$ and $(k_1,k_2,0,-1)$, and $\widehat F(\cdot,0)=0$.
  - Ray argument: on the ray $\xi=r\omega$ the vector $k_1x(\omega)-k_2x(-\omega)$ is constant, while $r\mapsto x(\pm\omega_{r\omega+n})$ is injective. So there is at most one critical point per
    ray, and the closed critical set is null in polar coordinates.
  - The order of choices $\varepsilon\to N_0\to(\eta,\delta)$ is correct. OK.
- (c) Diagonal and off-diagonal terms.
  - For $n\ne m$, $D^2\Psi$ is a signed sum of two rank-one matrices with directions $\perp(\xi+n)$ and $\perp(\xi+m)$, non-singular off the line through $-n,-m$
    whatever the signs. Critical points there are isolated (countably many), hence null.
  - For $n=m$ the phases are $0$ and $\pm w(\xi+n)$.
  - $\sum_{n\ne0}\int_Q(|c_+|^2+|c_-|^2)(\xi+n)\le\int_{|\zeta|\ge1/2}\frac{2\rho_{\max}}{4\pi^2|\zeta|^3}=\frac{2\rho_{\max}}\pi$ (recomputed). The ratio is then
    $1+(2\rho_{\max}/\pi)^{1/2}/(2\rho_{\min})^{1/2}$. OK.

### 5.3 Theorem G — VALID (with (F4) locally)
- G1: Brunn concavity gives $f(a)\ge\frac12f(t)$ on the end intervals. The second mean value theorem applies because $f'$ is monotone. Total
  $2+\frac1{2\pi}+\frac1{2\pi^2}=2.210\le3$. OK.
- G2: the cap geometry bound; on the turning part each segment occurs at most once. $\int_{S^1}J_S\le C(1+\log^+\ell_ST)^2$. OK.
- G3: for $S$-middle points, $\operatorname{conv}(\lambda S\cup\{0\})\subset\lambda W$ shows that the ball sees a half-plane, so $b_k$ depends on $k\cdot n_S$ only.
  - Rational segments give one progression, $O(\log\lambda)$ in $L^1$.
  - Irrational segments: Weyl equidistribution, uniform in the shift, gives $2\sqrt2\varepsilon|I|+o(\lambda)$.
  - Arcs use the local count of Lemma S(b).
  - Result: $(C_W\varepsilon\lambda+o(\lambda))^{1/2}$. OK.
- G4: partition of unity; non-degenerate stationary points on arc windows; elsewhere $|\tau\cdot\omega|\ge c(W,\delta')$, including at corners and on segments.
  Error $O(r^{-2})$ after division by $r$. OK.
- U′ and the proof of G: the outside-$K$ bound uses (G2.ii)–(G2.iii) with $|S^1\setminus\Omega_{\delta'}|\le4\#\Theta\delta'$. The tail uses (G2.iv) on dyadic shells. Bad cross terms
  use (G2.v), with the factor $N_0^{5/2}\delta'$. The ray argument is restricted to arc directions, where $c_\pm\ne0$. The order $\varepsilon\to N_0\to\delta'\to(\eta,\delta)$ is
  consistent. OK.

### 5.4 Remark F — VALID
$\int_{[0,1)^2}e(\tau\cdot\xi)\mathcal D^{(\tau)}(\xi)\,d\tau=\sum_k\int\chi_{\lambda W}(k+\tau)e((k+\tau)\cdot\xi)d\tau=\widetilde{\mathcal D}_\lambda(\xi)$, then Fubini. Elementary. It is of the same kind
as the classical averaging identities in lattice-point discrepancy theory; we did not find it stated for Lebesgue constants.

### 5.5 Theorem A — VALID WITH FIXES (conditional derivation)
- Step 1: $\sum_{K_q}|w_k|\le\frac1\pi(1+\log\frac q2)+0.182=\frac1\pi\log q+0.2794$. Monotonicity of $\frac1{\sin\pi x}-\frac1{\pi x}$ on $(0,\frac12]$ and the value $1-\frac2\pi$ were
  checked. OK.
- Step 2 uses the bound $\|f_{p/q}\|_1\le(1+\sum|w_k|)\Lambda_N$ from the proof of polygon Theorem 1′ (hostile-VALID), plus Lemma 2′ with $q_n\le B<q_{n+1}$.
  Result: $\frac4{\pi^3}\log^2\lambda+O_W(\log\lambda)$. OK, but **fix A1**: list this dependency.
- Step 3: Lemma 10 (with F1). Step 4: Bohr means and subharmonicity give $\mathcal M_\alpha\ge\frac4\pi$; Lemma 7′ then gives $\widetilde L\ge(1-o(1))\frac{2d}{\pi^3}\log^2\lambda$.
- $s_{\rm irr}\le s\le2d$ gives $5$; no parallel sides gives $3$. Step 5: Prop. 12(a). Optimality for rational slopes. All consistent with the cited
  statements. The derivation needs real $\lambda$ (fix F1 of the polygon audit), which the tag already records.

## 6. Literature and novelty

### 6.1 The central finding: Theorem B answers, for the disc, the Babenko–Shapiro question
- **K. I. Babenko**, *On the mean convergence of multiple Fourier series and the asymptotics of the Dirichlet kernel of spherical means*, Preprint no. 52
  (1971), Inst. Prikl. Mat. AN SSSR. English translation by E. Liflyand: Eurasian Math. J. 9:4 (2018), doi 10.32523/2077-9879-2018-9-4-22-60 (article
  "On the mean convergence…", EMJ vol. 9 no. 4).
  - In the proof of his Theorem 3.1 he uses, for a normalised and smoothed kernel, the almost-periodic representation
    $\Psi(x)=\sum_{|n+x|\le M}(1-\psi(|n+x|/M))\cos(2\pi N|n+x|-\omega_m)|n+x|^{-(m+1)/2-\alpha}+O(N^{-1})$. This is the analogue of the constructor's $P_\lambda$, but he
    uses it only for lower bounds on sets of positive measure.
  - His §2, Remark 2, about $\Lambda_\infty(N,\alpha)=\int|D^\alpha_N|$: "It could be tempting to find an asymptotics of $\Lambda_\infty(N,\alpha)$, but this question seems
    to be extremely difficult."
- **H. S. Shapiro**, *Lebesgue constants for spherical partial sums*, J. Approx. Theory 13 (1975) 40–44, doi 10.1016/0021-9045(75)90012-x. Proves
  $O(N^{(m-1)/2})$; cited by Liflyand as a second source of the question.
- **E. Liflyand**, *Lebesgue constants of multiple Fourier series*, Online J. Anal. Combin. 1 (2006), doi 10.61091/ojac-105.
  - §0.6: "The main open problem is the asymptotic behavior of the Lebesgue constants of the Bochner–Riesz means of order below critical … the case of
    spherical partial sums is included as well."
  - After Theorem 2.2: "The problem of the asymptotic behavior of $\|L^{R_\alpha}_N\|$, that is, the existence of the limit of $\|L^{R_\alpha}_N\|N^{\alpha-(n-1)/2}$ as
    $N\to\infty$ (see [Ba2, Sh]), is still open and may be considered, in a sense, as the main open problem in this subject."
- **E. Liflyand**, *Babenko's work on spherical Lebesgue constants*, Eurasian Math. J. 9:4 (2018) 79–81, doi 10.32523/2077-9879-2018-9-4-79-81: "the main
  open problem posed in this work (see also [8]) yet remains unsolved … Prove or disprove that there is an asymptotics in (3.1), or, in other words,
  whether there is or not the limit as $N\to\infty$ of $\Lambda(N,\alpha)/N^{\frac{m-1}2-\alpha}$".

Theorem B(ii) with $a=b$ (unit disc, $|E|=\pi$, $A(\eta)=\pi^{-1}|\eta|^{-3/2}$) states exactly that
$\lim_{\lambda\to\infty}\lambda^{-1/2}\int_Q|\sum_{|k|\le\lambda}e(k\cdot\xi)|d\xi$ exists and equals
$\Lambda(B)=\int_Q\mathbb E|\sum_n\pi^{-1}|\xi+n|^{-3/2}\cos2\pi\theta_n|\,d\xi\approx2.07$ (our model $2.0705$, the constructor's $2.0735$). Normalisations agree:
$(2\pi)^{-2}\int_{\mathbb T^2}|\sum e^{ik\cdot x}|dx=\int_Q|\sum e(k\cdot\xi)|$. The boundary convention is irrelevant (§1.5, attempt 2). So the case $m=2$, $\alpha=0$ of the Babenko–Shapiro
question is answered affirmatively, with an explicit formula for the limit.

The missing ingredient in Babenko's approach is the joint equidistribution, in measure in $x$, of the phases $N|n+x|$, which the constructor obtains from the
real-analyticity argument (Lemma B3) and Fejér means (Lemma U). Because of the importance of this consequence, we re-checked §1.5 a second time with
the disc in mind; no gap.

Likely extension (not checked, not claimed): the same argument seems to apply to spheres in $\mathbb R^m$ ($m\ge3$), where the lattice-point count near the
sphere is $O(\varepsilon\lambda^{m-1})+o(\lambda^{m-1})$ and B3 holds verbatim, and plausibly to Bochner–Riesz means of order $0<\alpha<\frac{m-1}2$. The constructor should not claim
this without a proof.

Searches for a solution after 2018, all negative:
- OpenAlex works citing the Babenko translation (W2909604255; 6 works) and Liflyand 2018 (W2911072867; 2): none on the asymptotics.
- OpenAlex works citing Liflyand 2006 (W2184247572; 45 works): none claims the limit. Hyperbolic Lebesgue constants
  (Israel J. Math. 2026), Pitt's inequalities (JFAA 2026), Matrix summation (J. Math. Sci. 2026), simplex/rhombus asymptotics (2020–21), $L^p$ growth for
  polyhedra (TAMS 2009) are all order results or polyhedral asymptotics.
- OpenAlex works citing Ganzburg–Liflyand 2019, *The Lebesgue constants of Fourier partial sums* (8): same.
- OpenAlex title search "lebesgue constants spherical" (2 hits: Shapiro 1975; Liflyand 2018).
- arXiv API full-text-field searches: "Lebesgue constants" with spherical / ellipse / elliptic / Babenko / Bochner-Riesz / anisotropic / asymptotics.
  Only Kolomoitsev–Lomako 2009.07114 and Kolomoitsev–Liflyand 2004.12236 (polyhedral) are relevant, and neither is about curved domains.
- Web searches (English and Russian, "асимптотика констант Лебега сферических частичных сумм … предел"). A question-and-answer-site thread on the $L^1$ norm
  of the circular Dirichlet kernel cites only order results.
- The full outputs of the OpenAlex and arXiv queries are in `code_audit/lit_searches.txt`.

### 6.2 Per-item novelty
| item | status | evidence |
|---|---|---|
| Thm B(i): $\lambda^{-1/2}\widetilde L_\lambda\to\frac2\pi\int_QA$ | elementary; essentially KNOWN in order (LPS 2026 Prop. 1: $\widetilde L\asymp\sqrt{R_1}$ for diagonal dilations; Liflyand 2006 Thm 1.1 proof) | the exact constant is a routine one-phase equidistribution; not found stated, not important |
| Thm B(ii) (limit exists, random-phase formula), any centred ellipse | **NEW AS FAR AS WE CAN TELL**; for $a=b$ it answers the 1971 question (§6.1) | §6.1 searches |
| Thm B(iii) bounds $\mathcal S/\sqrt6\le\Lambda\le\mathcal S/\sqrt2$ | new as stated (routine moment bounds) | — |
| Cor. C upper bound $\lim L/\widetilde L\lesssim1+\log\frac ab$ | **KNOWN in order**: Podkorytov, Vestnik LGU 1977 no. 7, 79–84 (2D); Yudin–Yudin, Mat. Zametki 22 (1977) 381–394, Cor. 2; restated as Corollary 2 ($L_B\le C\sqrt{R_1}(1+\ln\frac{R_2}{R_1})$) in Liflyand–Podkorytov–Skopina, *Matrix summation of Fourier series*, J. Math. Sci. (open access, 22 Oct 2026), doi 10.1007/s10958-026-08673-z; with LPS Prop. 1 this gives the ratio bound for all large $\lambda$ | explicit constants $3.12$, $0.434$ new but routine |
| Cor. C lower bound $\lim L/\widetilde L\ge0.0864\log\frac a{2b}$ | **NEW AS FAR AS WE CAN TELL** | LPS 2026, end of §2: "the logarithmic factor in the latter may be necessary … a sharp lower estimate is open even for the case where B is the unit ball, and as $\mathcal R$, we consider the family of diagonal matrices". Cor. C settles necessity for a fixed ratio $R_2/R_1$ with $R_1\to\infty$ (not the fully uniform two-parameter statement) |
| Negative answer to [NP]'s question | **NEW AS FAR AS WE CAN TELL** | [NP] has no OpenAlex record; the 9 zbMATH citing documents (list in the polygon-lebesgue hostile audit §4) concern polyhedra, $L^p$ growth or lattice discrepancy; no comparison theorem for convex $W$ found |
| Prop. D (orientation dependence, $(a/b)^{1/4}$ for badly approximable orientation; $\le1.12+0.60\sqrt{a/b}$ uniformly) | **NEW AS FAR AS WE CAN TELL** | no work found on dependence of elliptic Lebesgue constants on the orientation relative to $\mathbb Z^2$ (searches above plus "Lebesgue constants elliptic partial sums eccentricity orientation") |
| Thm E (lower constant $1$, upper $1+(\rho_{\max}/(\pi\rho_{\min}))^{1/2}$) | **PARTLY KNOWN**: $L\asymp_W\lambda^{1/2}$ is classical (upper: Yudin, Mat. Zametki 17 (1975); lower from one curved boundary point: Liflyand–Ramm–Zaslavsky, *Estimates from below for Lebesgue constants*, JFAA 2 (1996) 287–301, quoted as Theorem 3.2 of Liflyand–Podkorytov, *Hyperbolic Lebesgue constants*, Israel J. Math. 2026; Il'in 1968 for the sphere), and $\widetilde L\asymp_W\lambda^{1/2}$ is classical | sharp comparison constants not found |
| Thm G ((P−) with $c=1-o(1)$ on class $\mathcal K$) | **NEW AS FAR AS WE CAN TELL** (orders classical) | — |
| Remark F | elementary, likely folklore | not found stated for Lebesgue constants |
| Thm A | **PARTLY KNOWN**: [NP] §6 asserts absolute constants for polygons (Prop. 2 in outline); explicit $5$ and $3$ new | — |
| (F4), Lemma G1 | KNOWN (Hlawka 1950, Herz 1962, Stein 1993; Podkorytov; Brandolini–Colzani–Travaglini), correctly attributed | — |

Not consulted directly (no open copy found; their content is known through the surveys above): Il'in–Alimov 1971, Alimov–Il'in–Nikishin (Russian
Math. Surveys 1976–77), Babenko 1978 (Dokl.), Kuznetsova (Zbl 0920.42003), Trigub–Belinsky (2004) and Iosevich–Liflyand (2014) books. Liflyand's 2018
preface, written after both books, still lists the limit question as unsolved.

## 7. Required fixes and optional remarks

**Required** (documentation only; no mathematical change):
- **A1** (Theorem A): add the bound from the proof of polygon Theorem 1′ to the conditional tag (§0 table and §2 heading).
- **L1** (literature):
  - In §0/§3 of `constructor_A.md` and in `NOTE.md` §3/§6, cite Babenko (1971/2018), Shapiro (1975) and Liflyand (2006, 2018). State that Theorem B(ii) with
    $a=b$ answers the case $m=2$, $\alpha=0$ of their question on the existence of $\lim N^{-(m-1)/2}\Lambda(N,0)$.
  - Cite Podkorytov 1977, Yudin–Yudin 1977 and LPS 2026 (Cor. 2, Prop. 1) for the order of the upper bound in Corollary C and for $\widetilde L\asymp(\lambda b)^{1/2}$, and LPS 2026's
    open question for the lower bound.

**Optional:**
- O1. Lemma S(b): say explicitly that $F''$ has constant sign on each of the four arcs (needed for Titchmarsh 5.9).
- O2. Theorem B(ii): write $\lambda\ge\lambda_1(\varepsilon,N_0,\eta)$ explicitly in the final choice.
- O3. Lemma B3: add one sentence for $c_0=0$ (the singular points then lie outside $Q$; the argument still works on $\Omega$).
- O4. Corollary C: the lower bound for $\sum_j$ can be improved by a factor $\approx2$, giving $0.12\log\frac a{2b}$; not needed.
- O5. The heuristic slope $\frac{2\sqrt2}{\pi^{3/2}}=0.508$ is confirmed by our direct data up to $a/b=1024$ (slope $0.5086$).
- O6. Theorem G: the $W$-dependent upper bound $L_\lambda\le C_W\widetilde L_\lambda$ on $\mathcal K$ follows from Yudin's $L_{\lambda W}\le C_W\lambda^{1/2}$ (convex $W$) plus G(a); worth
  one sentence, since it settles the $W$-dependent reading on $\mathcal K$.
- O7. Numerics: the constructor's axis-parallel model values of $\Lambda$ are $0.1$–$0.15\%$ higher than ours. Our two independent model codes agree with each
  other to $0.03\%$, and the constructor's rotated-ellipse values agree with ours to $0.015\%$. For the disc, the large-$\lambda$ direct data mildly favour our
  $2.0705$ over their $2.0735$ (§3). All within their stated $0.5\%$; immaterial.

## 8. What is established

- **Theorem B (unconditional).** For every centred ellipse $E$, $\lim\lambda^{-1/2}\widetilde L_\lambda=\widetilde\Lambda$ and $\lim\lambda^{-1/2}L_\lambda=\Lambda$ (random-phase formula) exist,
  $\Lambda>\widetilde\Lambda$, and $\mathcal S/\sqrt6\le\Lambda\le\mathcal S/\sqrt2$. In particular the limit exists for circular partial sums.
- **Corollary C (unconditional).** For axis-parallel ellipses, $\max\{1,0.0864\log\frac a{2b}\}\le\lim L_\lambda/\widetilde L_\lambda\le3.12+0.434\log^+\frac a{2b}$.
- **The answer to (P), read with absolute constants as in the source, is NO.** (P+) fails; (P−) is not refuted.
- **Proposition D, Theorem E, Theorem G, Remark F:** as stated. E and G use the classical stationary-phase asymptotics (F4), in global and local form.
- **Theorem A:** as stated, conditional on the named polygon-lebesgue results plus the Theorem 1′ bound (fix A1), with real $\lambda$ (F1).
- **Open:** (P−) for general convex $W$ (as the constructor says).
