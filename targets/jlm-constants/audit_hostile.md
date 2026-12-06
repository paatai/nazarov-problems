# Hostile audit — target `jlm-constants`, constructor A (Theorem 1, Corollary 2)

**VERDICT: VALID WITH FIXES.**

- I found no fatal error.
- Theorem 1 is proved as written: (H) with $K=15$, the two one-sided limits, and the LDP with rate $z^2/(2c_1)$.
- Corollary 2, Proposition 3, Lemmas 4–6 and Proposition 7 are also proved as written.
- None of the fixes touches the logical chain. They are:
  - Fix 1: a false explanatory remark about the sign of the correlation of neighbouring arc increments (§8.1, §9).
  - Fix 2: inaccurate entries in a numerical table (§2 table, NOTE §3).
  - Fix 3: a cosmetic bound.
  - Fix 4: an optional remark on §8.2.
- Labels (F1)–(F7) in parentheses refer to A's elementary facts in A §1.1, not to these fixes.

Audited version: `constructor_A.md`, 444 lines, last modified 2026-12-06 08:09 UTC, together with `code_A/`.

Sources read:
- NSV, CMP 2008: `data/src/P042/JLM_15.tex`. I read the full statements and proofs of Lemmas 5, 8, 9, 10, 11 and 12, and the Appendix.
- Nazarov–Sodin, IMRN 2011: `data/src/P064/main.tex`, Theorem 1.1 and §2.1 (Lemmas 2.1–2.3).
- ICM survey: `data/src/P067/ICM2010-final.tex`, Theorem 1.1, (1.2) and §1.4.

To stay independent I did not read `blind_reconstruction.md`, `literature.md` or `AUDIT.md`. Scratch code was run in `/tmp` and nothing else was written to the repository. The formulas needed to reproduce the numerics are given below.

`ROLES.md` asks auditors to append to `AUDIT.md`. This task allowed writing only this file, so the coordinator should transcribe the verdict, the audited version and the fix list (§8) into `AUDIT.md`.

---------------------------------------------------------------------------------------------------------------------

## 0. Summary

| Item | Status | How checked |
|---|---|---|
| $c_1=\zeta(3/2)/(4\sqrt\pi)$ and the normalization $\mathbb E\lvert\zeta_k\rvert^2=1$, $\mathbb En(R)=R^2$ | correct | three exact evaluations of $\operatorname{Var}n(R)$ by different routes: (A) and (B) agree in all 8–9 printed digits, and (C) in all 6 printed decimals; Forrester–Honner; independent Monte Carlo (§1) |
| Prop. 3: $\operatorname{Var}n(R)=c_1R+O(1)$ | correct; in fact $O(R^{-1})$ | proof re-derived line by line; numerically $\operatorname{Var}n(R)-c_1R=\frac{3\zeta(5/2)}{64\sqrt\pi}R^{-1}+O(R^{-3})$ (§1.3) |
| Reduction of $n(R)$ to arcs | exact | argument principle (F4); what is decoupled is argument increments, not $\log\lvert f\rvert$ (§2) |
| Lemma 6 (decoupling) | correct | every step; hypotheses of NSV Lemmas 5, 8, 10, 11 checked against the TeX; Lemma 11 for non-tilings verified (§3) |
| Lemma 5, Lemma 4, Prop. 7 | correct | §4; Prop. 7 also confirmed by an exact kernel computation (§1.2) |
| Error probabilities at speed $a_R=t_R^2/R$ | each is $e^{-\omega(a_R)}$ under (H) | exponent table (§5) |
| Gärtner–Ellis and transfer to $n(R)$ | correct | scaling, existence and differentiability for all real $\lambda$, exponential equivalence (§6) |
| §8.1 / §9 remark "neighbouring increments are negatively correlated" | **false** (not used) | covariance kernel is positive (§1.2) → Fix 1 |
| §2 table, NOTE §3 numbers | **inaccurate** (not used) | exact values in §1.1 → Fix 2 |

---------------------------------------------------------------------------------------------------------------------

## 1. Variance constant and normalization (independent of A's code)

### 1.1 Three exact evaluations of $\operatorname{Var}n(R)$

**(A) Two-point function.** The zero process has intensity $1/\pi$. Its truncated pair correlation is
$$\kappa(s)=\pi^{-2}\big(G(s^2/2)-1\big),\qquad G(t)=\frac{(\sinh^2t+t^2)\cosh t-2t\sinh t}{\sinh^3t}\qquad(\text{Hannay's formula}).$$
- I re-derived it from NS Lemma 2.3 (P064, lines 550–560). The off-diagonal part of $\nu=\frac1{16\pi^2}\sum_\alpha\alpha^{-2}\Delta_1\Delta_2e^{-\alpha|x_1-x_2|^2}$ has density
$$\pi^{-2}\sum_{\alpha\ge1}(\alpha^2s^4-4\alpha s^2+2)e^{-\alpha s^2},$$
using $\Delta^2e^{-\alpha|x|^2}=16\alpha^2(u^2-4u+2)e^{-u}$ with $u=\alpha|x|^2$.
- Summing with $\sum e^{-\alpha s^2}=(e^{s^2}-1)^{-1}$ and its derivatives gives exactly $\pi^{-2}(G(s^2/2)-1)$. So Hannay's formula and the NS formula agree in closed form.
- Perfect screening, $\int\kappa=-1/\pi$, gives
$$\operatorname{Var}n(R)=2\pi\int_0^\infty(-\kappa(s))\,(\pi R^2-A_R(s))\,s\,ds,$$
where $A_R$ is the area of the lens $D_R\cap(D_R+s)$.
- Letting $R\to\infty$:
$$\frac{\operatorname{Var}n(R)}R\to4\pi\int_0^\infty s^2(-\kappa)\,ds=\frac4\pi\sum_\alpha\frac{\sqrt\pi}{16}\alpha^{-3/2}=\frac{\zeta(3/2)}{4\sqrt\pi},$$
because $\int_0^\infty s^2(\alpha^2s^4-4\alpha s^2+2)e^{-\alpha s^2}ds=\sqrt\pi\,\alpha^{-3/2}\big(\tfrac{15}{16}-\tfrac{12}8+\tfrac24\big)=-\tfrac{\sqrt\pi}{16}\alpha^{-3/2}$.

Numerically (mpmath, 30 digits): $4\pi\int s^2(-\kappa)=0.368468740011323=\zeta(3/2)/(4\sqrt\pi)$.

**(B) Boundary formula.**
- Cauchy–Riemann gives $\Delta_\gamma\arg f=\int_\gamma\partial_n\log|f|\,ds$.
- NS Lemma 2.2 (P064, line 509), with $\rho=e^{-|z-w|^2/2}$, gives $\operatorname{Cov}(\log|f^*(z)|,\log|f^*(w)|)=\frac14\mathrm{Li}_2(e^{-|z-w|^2})$.
- For a straight segment this gives
$$\operatorname{Var}\delta(f,[0,L])=\int_{-L}^{L}(L-|x|)K(x)\,dx,\qquad K(x)=-\tfrac12\log(1-e^{-x^2})>0,$$
with $\int_{\mathbb R}K=\frac{\sqrt\pi}2\zeta(\frac32)=2\pi c_1$ exactly and $2\int_0^\infty xK=\frac{\pi^2}{12}$.
- On the circle of radius $R$, with $t=2R^2(1-\cos\theta)$:
$$4\pi^2\operatorname{Var}n(R)=2\pi R^2\int_0^{2\pi}\Big[\frac{R^2(1-\cos\theta)^2}{e^t-1}-\tfrac12\cos\theta\log(1-e^{-t})\Big]d\theta.$$
- The double-integral representation is formal, because $\partial_n\log|f|\notin L^2$ pointwise and only the log singularity is integrable. Its agreement with (A) below corroborates it.

**(C) NS Fourier formula** (P064 Thm 1.1 = ICM Thm 1.1) with $h=\mathbf 1_{\mathbb D}$:
$$V(R)=\frac1{2\pi}\int_0^\infty uJ_1(u)^2q\Big(\frac u{2\pi R}\Big)du.$$
I evaluated it with my own composite Gauss–Legendre quadrature up to $u=24\pi R$, plus the asymptotic tail $\int_U^\infty J_1^2u^{-1}du=\frac12(J_0(U)^2+J_1(U)^2)$, using $q(\sigma)\approx(\pi\sigma^2)^{-1}$.

| $R$ | (A) $\operatorname{Var}-c_1R$ | (B) | (C) | A's table (§2) |
|---|---|---|---|---|
| 2 | 0.019891904 | 0.019891904 | 0.019892 | 0.0199 |
| 4 | 0.0090975341 | 0.0090975341 | 0.009098 | 0.0091 |
| 8 | 0.0044622627 | 0.0044622627 | 0.004462 | 0.0045 |
| 16 | 0.0022207624 | 0.0022207624 | 0.002221 | 0.0023 |
| 32 | 0.0011090981 | 0.0011090981 | 0.001109 | 0.0012 |
| 64 | 0.00055438909 | 0.00055438909 | 0.000554 | **0.0007** |

What this shows:
- The three routes agree.
- A's entries at $R=16,32,64$ are too large: by $26\%$ at $R=64$, $8\%$ at $R=32$ and $4\%$ at $R=16$.
- Cause (checked on a copy of A's code in `/tmp`): `var_n` linearly interpolates $m$ from a 4001-point grid (`np.interp`), giving $0.0022504,\ 0.0011689,\ 0.0006740$. The excess grows linearly in $R$.
- With $m$ evaluated at the quadrature nodes (`m_vals = m_func(rho)`), A's own quadrature gives $0.0022208,\ 0.0011091,\ 0.0005544$, matching (A)–(C).
- This is only numerical; it is Fix 2.
- The constant itself is confirmed.
- **Forrester–Honner:** ICM (1.2) gives $\frac{\zeta(3/2)}{8\pi^{3/2}}\cdot2\pi R=c_1R$, consistent.

### 1.2 Arc increments: exact values versus A's Monte Carlo

Exact $\operatorname{Var}\delta(f,I)/|I|$ from (B), for arcs on circles of radius $8,16,24$ and for a straight segment:

| $\lvert I\rvert$ | arcs $R=8,16,24$ | segment | A's MC ($R=8,16,24$) |
|---|---|---|---|
| 1 | 1.5400, 1.5402, 1.5403 | 1.5403 | 1.5439, 1.5418, 1.5393 |
| 2 | 1.9048, 1.9045, 1.9044 | 1.9044 | 1.9148, 1.9028, 1.9058 |
| 4 | 2.1115, 2.1100, 2.1098 | 2.1095 | 2.1198, 2.0920, 2.1077 |
| 8 | 2.2151, 2.2130, 2.2126 | 2.2123 | 2.2168, 2.1981, 2.2107 |
| 16 | 2.2669, 2.2645, 2.2641 | 2.2638 | 2.2445, 2.2442, 2.2537 |
| 32 | 2.2928, 2.2903, 2.2898 | 2.2895 | 2.3172, 2.2831, 2.2966 |

What this shows:
- A's Monte Carlo agrees with the exact values to within its sampling error. This also validates A's sampler.
- For segments, $\operatorname{Var}\delta(f,I)=2\pi c_1|I|-\frac{\pi^2}{12}+o(1)$, so $N\sigma_L^2=4\pi^2c_1R\big(1-\frac{\ell}{L+\ell}-\frac{\pi}{24c_1L}+o(L^{-1})\big)$ (curvature corrections are $O(L^2/R^2)$ relative).
- This confirms Proposition 7 independently, with a sharper error [numerical; not needed].

**Issue I1 (false remark, not used in any proof).** §8.1, 4th bullet (line 378), and §9 (line 426) attribute the deficit $\operatorname{Var}\delta(f,I)/|I|<2\pi c_1$ to "negatively correlated" neighbouring increments. This is wrong.
- The covariance density $K$ is strictly positive, so increments over disjoint segments are **positively** correlated.
- Example: $\operatorname{Cov}(\delta(f,[0,1]),\delta(f,[1,2]))=\frac12(3.8088-3.0806)=0.364>0$.
- A's own Monte Carlo implies the same: $2\cdot1.903-2\cdot1.542>0$.
- The deficit is the truncation loss $\pi^2/(12|I|)$ of a positive, integrable kernel. A's fitted "$0.75/|I|$" should be $0.822/|I|$.
- Fix 1.

### 1.3 Proposition 3: proof and the size of the error

I re-derived each step:
- (i) The mollification extension to $\mathbf 1_{\mathbb D}$: dominated by $n(2R)$, which has a finite second moment by Jensen's formula.
- (ii) The polar reduction to $\frac1{2\pi}\int uJ_1^2q$.
- (iii) (q1)–(q4). In (q4) the bound $y^3e^{-y}\le27e^{-3}<6$ is used. In (q3), $\sum_a2\max q_a=\frac{2\pi}e\zeta(2)$.
- (iv) $V_0\le\zeta(3)/(192R^2)$; $V_1=c_1R-\theta$ with $0\le\theta\le\zeta(3)/(24\pi R^2)$; $|V_2|\le\pi/(8e)$ (arithmetic checked); $V_3$ bounded by $\int_0^\infty q\sigma^{-1}<\infty$.

The claim $|\operatorname{Var}n(R)-c_1R|\le C$ holds.

The true error is $O(R^{-1})$: $\operatorname{Var}n(R)-c_1R=\frac{3\zeta(5/2)}{64\sqrt\pi}R^{-1}+c'R^{-3}+\dots$, with $\frac{3\zeta(5/2)}{64\sqrt\pi}=0.0354774908$.
- $R(\operatorname{Var}-c_1R)$ equals $0.03549114$, $0.03548090$, $0.03547834$, $0.03547770$ at $R=32,64,128,256$.
- $R^3$ times the remainder tends to $c'\approx0.0139680$, which matches $\frac{45\zeta(7/2)}{2048\sqrt\pi}$.
- The leading correction comes from the $\frac3{8u^2}$ term of the non-oscillating part of $J_1(u)^2$ together with $\int_0^\infty q\sigma^{-2}=\frac{\pi^{5/2}}2\zeta(\frac52)$ [numerical; heuristic derivation; not needed].

### 1.4 Independent Monte Carlo of $n(R)$ (own code)

Setup:
- Sample $\zeta_k=(N_1+iN_2)/\sqrt2$ and set $c_k=\zeta_kR^ke^{-R^2/2}/\sqrt{k!}$ for $k\le R^2+15R+60$.
- Compute $g(\theta)=\sum c_ke^{ik\theta}$ by FFT on $M\ge16k_{\max}$ points.
- Take $n(R)$ to be the winding number. Steps with $|\Delta\arg|>0.3$ are refined recursively by direct evaluation, and integrality is checked (worst $|{\rm wind}-{\rm int}|\le10^{-9}$).

Results (single-threaded, independent seeds, pooled):

| $R$ | samples (seeds) | $\operatorname{Var}n(R)/R$, Monte Carlo | exact (A) | deviation |
|---|---|---|---|---|
| 4 | 100 000 (2) | 0.3690 ± 0.0017 | 0.370743 | −1.1σ |
| 6 | 220 000 (5) | 0.3693 ± 0.0011 | 0.369465 | −0.1σ |
| 10 | 40 000 (2) | 0.3688 ± 0.0026 | 0.368825 | −0.0σ |

- The means of $n(R)-R^2$ are consistent with $0$ (pooled $-2.4\sigma$, $+0.4\sigma$, $-0.8\sigma$).
- The sample skewness is small but positive: $+0.036\pm0.008$, $+0.023\pm0.005$, $+0.016\pm0.012$. This fits $\approx0.06/\sqrt R$, i.e. a third cumulant of order $R$.
- At speed $a_R$ such a third cumulant contributes a relative correction $O(t_R/R)\to0$, consistent with Theorem 1 and with a change of regime at $\alpha=1$ [numerical; not needed].

---------------------------------------------------------------------------------------------------------------------

## 2. What is decoupled, and how $n(R)$ reduces to arcs

- By the argument principle, $2\pi(n(R)-R^2)=\Delta_{R\mathbb T}\arg f-2\pi R^2=\sum_I\delta(f,I)$ exactly (F4) for any tiling of $R\mathbb T$, a.s.
- $n(R)$ is therefore a functional of $f|_{R\mathbb T}$. Zeros inside the disk enter only through the boundary increment, and no interior information is needed.
- $\mathbb E\Delta_I\arg f=|I|R$ follows from rotation invariance, additivity, local boundedness (NSV Claim 10-4) and $\mathbb En(R)=R^2$ (NSV TeX lines 717–723).
- Re-centring (F5) is exact: $\arg T_wf(z)=\arg f(z+w)-\operatorname{Im}(z\bar w)+\text{const}$ (NSV §2.2(e)), and the deterministic part cancels after centring.
- Lemma 6 compares $T_{w_j}f$ with the independent GEF $f_j$ only on the disk $\{|z|\le r/2\}$, which contains $\tilde I_j$ by (F6).
- The error per arc is exactly $E_j=\Delta_{\tilde I_j}\arg(1+h_j/f_j)$, because the means of $\Delta\arg T_{w_j}f$ and $\Delta\arg f_j$ coincide (same law).
- No boundary integral of $\log|f|$ is used anywhere in the proof. It appears only in my check (B).

---------------------------------------------------------------------------------------------------------------------

## 3. Lemma 6 (decoupling), line by line

**Step 0: NSV Lemma 5** (TeX lines 738–755; proof in the Appendix, lines 2131–2242).
- Hypotheses:
  - The disks $D(w_j,\frac r2+A\rho)$ are pairwise disjoint, since $|w_j-w_k|>r+2A\rho$.
  - $r_j=r/2\ge1$, because $r\ge2$.
  - $\rho=\sqrt{40\log R}\ge\max(1,\sqrt{\log(r/2)})$, because $r\le(\log R)^4$.
- There is no restriction on the number of disks: the Appendix claims used (TeX lines 1968, 2015, 2068) are row-sum bounds.
- The coupling needs extra independent Gaussians for $k>R_i^2$ (line 2164). So $f$ and the $f_j$ live on an enlarged space. A notes this, and it is harmless.
- The coupling does not depend on $\Lambda$. So Lemma 6(b) holds simultaneously for all admissible $\Lambda$, which §7 needs: $\Lambda=2\pi\epsilon t_R$ with $\epsilon\downarrow0$.

**Step 1.** On $G_j\setminus\Omega_j$, $|h_j/f_j|<R^{-40}/R^{-20}$ on $\tilde I_j$, so $|E_j|\le2\arcsin R^{-20}$. Correct.

**Step 2: NSV Lemma 8** (lines 827–912).
- It applies to a curve of length $r\ge1$ with $\epsilon=R^{-20}\le\frac14$, giving $p<100rR^{-20}\sqrt{20\log R}\le R^{-19}$.
- The events $\Omega_j$ depend only on $f_j$, so they are independent. Correct.

**Step 3.** $\mathbb EE_j^4\le8(\mathbb E\delta(f,I_j)^4+\mathbb E\delta(f_j,\tilde I_j)^4)\le16K_0r^8$. Then Cauchy–Schwarz with $\mathbb P(F_j)\le2R^{-19}$ gives $\le R^{-9}$, using $r^4\le(\log R)^{16}$. Correct.

**Step 4.**
- *Range of $Q$.* $Q\ge2$ uses $\Lambda\ge3\sqrt R$ and $r^2\le(\log R)^8$. $Q\le n$ uses the extra hypothesis $\Lambda\le\frac{3n}b(r^2+\log R)$, which NSV's Lemma 12 omits and A correctly adds.
- *Reduction to the bad set.* $\Lambda\le|\sum E_j|\le\pi nR^{-20}+\Sigma_1+\Sigma_2$ forces $\max(\Sigma_1,\Sigma_2)>\Lambda/3$. Correct.
- *Case $|\mathcal B|\le Q$: NSV Lemma 11* (lines 1155–1477) with $(\Lambda/3,Q)$:
  - $R^{1/2}\le\Lambda/3\le R^2$;
  - $1<Q<\frac{b(\Lambda/3)}{r^2+\log R}$, since $\lceil x\rceil<2x$ for $x>1$;
  - $n\le2\pi R/r$ disjoint arcs of length $r$;
  - the curves $\tilde I_j$ are good by Lemma 4.

  $\Omega_1$ is an event about $f$ alone. $\Omega_2$ holds for any $N$ independent GEFs, in particular the coupled $f_j$. Correct.
- *Case $|\mathcal B|>Q$.* $\binom n{Q+1}p^{Q+1}\le(np)^{Q+1}\le R^{-18Q}$ and $18Q\ge\frac{3b\Lambda}{r^2+\log R}$. Correct.

**NSV Lemma 11 for non-tilings.** I re-read the whole proof.
- Geometry enters only at line 1390, $|w_j-w_k|=2R\sin\frac{|j-k|_*r}{2R}\ge\frac2\pi|j-k|_*r$.
- For any cyclically listed disjoint arcs of length $r$, the shorter arc between $w_j$ and $w_k$ has length in $[|j-k|_*r,\pi R]$, so "$=$" becomes "$\ge$". This is all the proof needs.
- NSV's own Lemma 12 (lines 1521–1636) applies Lemma 11 to separated, non-tiling collections, so this is the authors' reading too.
- "$R$ sufficiently big" is used only to make $\Lambda e^{-\Lambda^4}$ and $2\Lambda e^{-\Lambda^{C_1}/2}$ negligible against $e^{-r^2\Lambda}$ (via $r^2<b\Lambda$ and $\Lambda\ge R^{1/2}$), and in the data count $e^{C''L\log R}<e^{C''b\Lambda}$. Both thresholds are numerical. Correct.

**Inherited typos in NSV (harmless; nothing in A depends on them).**
- Line 873: "$3\epsilon-\epsilon=\epsilon$" should read $2\epsilon$, which is what the argument needs.
- Line 1346: the exponent sign in $\mathbb P(\Omega_j')$.
- Line 1390: it only gives $\ge$, so the closed disks $D(w_j,(A+1)\sqrt{m_j}r)$ may touch. Taking $Q=\frac\pi2(A+2)$ instead of $\frac\pi2(A+1)$ (line 1376) cures this.

---------------------------------------------------------------------------------------------------------------------

## 4. Lemmas 4 and 5, Proposition 7

- **Lemma 4.** The three cases (inside the segment $S$, outside $S$, on the open chord) are exhaustive and the bounds are right. $\tilde I\subset\{|z|<r/2\}\subset r\mathbb D$. Correct.
- **Lemma 5.**
  - NSV Lemma 10 (lines 997–1121): its proof (Claims 10-1 to 10-4) is correct, and the statement holds for every $m\ge25B$ uniformly in $r\ge1$.
  - $W=X/r^2$ has the uniform super-exponential tail $2e^{-t^2/(16B^2\log t)}$, so $\mathbb E[(1+|W|)^4e^{2|W|}]\le K_0'$.
  - (a) is immediate. (b) uses $|e^y-1-y|\le\frac{y^2}2e^{|y|}$ with $|s|\le1$. (c) uses $|v|\le\frac{K_0}6|s|^3$, $|u|\le\frac23K_0s^2\le\frac12$ for $|s|\le K_0^{-1}$ (because $K_0\ge\frac43$), $|\log(1+u)-u|\le u^2$, and the total $\frac{11}{18}K_0|s|^3$.
  - All correct.
- **Proposition 7.**
  - $\operatorname{Cov}(X_j,X_k)=\mathbb E[\tilde X_jE_k]+\mathbb E[E_j\tilde X_k]+\mathbb E[E_jE_k]$, because the $\tilde X_j$ are independent and centred.
  - $\operatorname{Var}S_Y\le K_0N\ell^4+1=O(R/\log R)$.
  - The $L^2$ triangle inequality with Prop. 3 then gives $\operatorname{Var}S_X=4\pi^2c_1R(1+O((\log R)^{-1/2}))$. Correct.
  - Cosmetic: $N^2L^2R^{-4.5}=O(R^{-2.5})$, since $NL\le2\pi R$. A's $O((\log R)^6R^{-2.5})$ is true but loose. This is Fix 3.
  - §1.2 confirms the conclusion independently.

---------------------------------------------------------------------------------------------------------------------

## 5. §7: every error term at the moderate-deviation speed $a_R=t_R^2/R$

Take $\Lambda=2\pi\epsilon t_R$. Admissibility holds eventually for each fixed $\epsilon$:
- $3\sqrt R\le\Lambda\le R$;
- $\Lambda\le\frac{3N}b(L^2+\log R)$, whose right side is $\gtrsim RL$;
- $\Lambda\le\frac{3N}b(\ell^2+\log R)$, whose right side is $\gtrsim R/(\log R)^2$.

| term | $-\log\mathbb P$ is at least | divided by $a_R$ | tends to $\infty$ because |
|---|---|---|---|
| $\mathcal G^c$ (both families) | $R^{40}/4$ | $R^{41}/t_R^2$ | always |
| NSV Lemma 11, long arcs | $\frac{b_1}3L^2\Lambda$ | $\asymp\epsilon L^2R/t_R$ | $t_R\le R$ |
| bad-arc count, long arcs | $\frac{3b\Lambda\log R}{L^2+\log R}$ | $\gtrsim\epsilon R/(t_R(\log R)^5)$ | (H): $t_R(\log R)^5/R\to0$ |
| NSV Lemma 11, gaps | $\frac{b_1}3\ell^2\Lambda$ | $\asymp\epsilon\ell^2R/t_R$ | $t_R\le R$ |
| bad-arc count, gaps | $\gtrsim\Lambda$ (since $\ell^2\lesssim\log R$) | $\gtrsim\epsilon R/t_R$ | $t_R=o(R)$ |
| $\tilde S_Y$ (Chernoff with Lemma 5(b); $\theta\ell^2\to0$ checked) | $\frac{s^2}{2NK_0\ell^4}$ | $\frac{\pi\epsilon^2(L+\ell)}{K_0\ell^4}\gtrsim\epsilon^2\log R$ | $L/\ell^4\gtrsim\log R$ |
| cumulant error in the log-mgf | — | $O(\lvert\lambda\rvert^3t_RL^5/R)$ | (H): $t_R(\log R)^{15}/R\to0$ |

So $\mathbb P\{|D|\ge6\pi\epsilon t_R\}=e^{-\omega(a_R)}$ for each fixed $\epsilon$. The sandwich in Step 5 is correct: on the event $|D|<6\pi\epsilon t_R$, $\{Z_R>x+3\epsilon\}\subset\{n-R^2>xt_R\}$, and $\{n-R^2\ge xt_R\}\subset\{Z_R\ge x-3\epsilon\}\cup\{|D|\ge6\pi\epsilon t_R\}$.

The (H) exponent 15 is where the binding constraint comes from: the crude third-cumulant bound $K_0|\theta|^3L^6$ of Lemma 5(c). §8.2's improvement to $10+5\eta$ is consistent. For $\eta\ge1$ it is implied by Theorem 1 itself.

---------------------------------------------------------------------------------------------------------------------

## 6. Gärtner–Ellis: scaling, existence and differentiability, transfer

- **Scaling.** $\lambda a_RZ_R=\lambda\frac{t_R}R\cdot\frac{\sum_j\tilde X_j}{2\pi}$. This is exactly the scaling posed in the audit request, $\theta\frac{t_R}R(n(R)-R^2)$, with $n(R)-R^2$ replaced by its decoupled version.
- **Existence.**
  - The $\tilde X_j$ are i.i.d. with the law of $X_1$: $\tilde I_j=\omega_j\tilde I_1$ and (F7) applies.
  - So $a_R^{-1}\log\mathbb Ee^{\lambda a_RZ_R}=\frac N{a_R}\log\mathbb Ee^{\theta X_1}$ with $\theta=\frac{\lambda t_R}{2\pi R}$.
  - For each fixed real $\lambda$, eventually $|\theta|\le(K_0L^2)^{-1}$, since $t_RL^2/R\to0$. Lemma 5(c) and Prop. 7 then give the limit $c_1\lambda^2/2$.
  - So $\Lambda$ is finite on all of $\mathbb R$ and differentiable. Exponential tightness and essential smoothness are automatic.
  - Dembo–Zeitouni Thm 2.3.6 then gives the LDP with good rate $z^2/(2c_1)$: the upper bound from parts (a)–(b), and the lower bound from part (c).
- **Transfer.** $(n(R)-R^2)/t_R-Z_R=D/(2\pi t_R)$ is exponentially negligible at speed $a_R$ by §5. Exponential equivalence (Dembo–Zeitouni Def. 4.2.10, Thm 4.2.13) is applied correctly.
- **Not claimed, not needed.** The log-mgf limit for $n(R)$ itself. It would follow from Varadhan's lemma given a moment bound such as $\limsup a_R^{-1}\log\mathbb Ee^{\gamma\lambda(t_R/R)(n-R^2)}<\infty$ for some $\gamma>1$. Theorem 1 does not use it.

---------------------------------------------------------------------------------------------------------------------

## 7. Attempts to break the result, and outcomes

1. **A different constant.** Three exact routes and Forrester–Honner agree on $c_1$, and both Monte Carlos agree within sampling error. *Survives.*
2. **Cheaper non-Gaussian mechanisms.** A few arcs with huge increments, or a local overcrowding near $R\mathbb T$, could in principle produce a deviation $xt_R$. Such configurations are exactly the bad-arc and NSV Lemma 11 events. Their cost $e^{-c\epsilon t_R\log R/L^2}$ or $e^{-cL^2\epsilon t_R}$ is $\gg$ the Gaussian cost $a_R$ whenever $t_R\ll R/\mathrm{polylog}$. On the good event, the sum is an exactly independent sum, handled by the mgf. *Survives.*
3. **Quantifiers.** The coupling is chosen before $\Lambda$ and $\epsilon$. Every "eventually" depends only on $(\epsilon,\lambda,t_R)$. The thresholds $R_0$ depend only on the numerical constants $A,B,b,b_1,K_0$. They are astronomically large, which is irrelevant for limits. *Survives.*
4. **Hidden $R$-dependence of laws.** $\sigma_L^2$ depends on curvature, but it is never computed directly: it is identified through the global variance (Prop. 7), and Lemma 5 is uniform in $(r,\gamma,g)$. *Survives.*
5. **Misuse of NSV Lemma 11.** Checked: tilings versus separated collections, thresholds, hypotheses on $(\Lambda,L)$, and the meaning of $\Omega_2$. *Survives.*
6. **Consistency with known results.**
   - It is consistent with NSV Theorem 1 on $(\frac12,1)$, with exponent $2\alpha-1$.
   - NSV's exponent $3\alpha-2$ on $(1,2)$ meets $2\alpha-1$ at $\alpha=1$, consistent with a change of regime there (A §8.3).
   - I did not check the literature cited in A §8.3–8.4. *No conflict.*
7. **Third cumulant.** A Gaussian rate needs $\kappa_3$-type corrections of relative size $t_R/R\to0$. That is exactly what the (H)-dependent error term in §6 quantifies, with polylog losses. *Survives.*
8. **Limit interchanges.**
   - Prop. 3(i): dominated convergence on the probability side (dominant $n(2R)^2$) and on the Fourier side (dominant $|\hat{\mathbf 1}_{\mathbb D}|^2\sup M$).
   - Step 5: $\epsilon\downarrow0$ is taken only after the $\limsup$/$\liminf$ in $R$.
   - Gärtner–Ellis: only the pointwise limit in $R$ for each fixed $\lambda$ is used; no uniformity in $\lambda$ is needed.
   
   *Survives.*

---------------------------------------------------------------------------------------------------------------------

## 8. Fixes (all minor, fully specified; none affects any proof)

- **Fix 1** (Issue I1).
  - In §8.1, 4th bullet (line 378), replace "because neighbouring increments are negatively correlated (§9)" with: "because the covariance density of $\delta$ along a line, $K(x)=-\frac12\log(1-e^{-x^2})$, is positive with $\int_{\mathbb R}K=2\pi c_1$. Hence $\operatorname{Var}\delta(f,I)=2\pi c_1|I|-\frac{\pi^2}{12}+o(1)$, and short arcs miss the positive correlation with their neighbours."
  - In §9 (line 426), replace "the negative short-range correlation of increments" with "the positive short-range correlation of increments", and replace "$2\pi c_1-0.75/|I|$" with "$2\pi c_1-0.822/|I|$ (exact coefficient $\pi^2/12$)".
- **Fix 2.**
  - In the §2 table (line 169), replace the row with $V(R)-c_1R=0.019892,\ 0.009098,\ 0.004462,\ 0.002221,\ 0.001109,\ 0.000554$ for $R=2,4,8,16,32,64$.
  - In NOTE §3 (line 45), replace "$+0.0199,+0.0045,+0.0012,+0.0007$ at $R=2,8,32,64$" with "$+0.019892,+0.004462,+0.001109,+0.000554$ at $R=2,8,32,64$".
  - At lines 171 and 421, replace "roughly $0.04/R$" / "of order $0.04/R$" with "$\frac{3\zeta(5/2)}{64\sqrt\pi}R^{-1}+O(R^{-3})=0.035477/R+O(R^{-3})$ [numerical]".
  - In `code_A/variance_formula.py`, `var_n`, replace the grid interpolation `m_vals = np.interp(rho, grid, mg)` with `m_vals = m_func(rho)`. This reproduces the corrected values.
- **Fix 3.** In Prop. 7 (line 295), replace $O((\log R)^6R^{-2.5})$ with $O(R^{-2.5})$.
- **Fix 4 (optional).**
  - In §8.2, note that the cases $\eta\ge1$ follow from Theorem 1 itself.
  - At $\eta=2$, $L\le(\log R)^4+1$ can exceed Lemma 6's hypothesis $r\le(\log R)^4$. Either restrict to $\eta\in(0,1]$, or state Lemma 6 for $2\le r\le2(\log R)^4$; its estimates hold verbatim ($p\le R^{-19}$, $\mathbb EE_j^2\le R^{-9}$, $Q\ge2$).

## 9. Residual risks / not covered

- Novelty is not checked here; that is the literature role's job.
- Dembo–Zeitouni numbering (2nd ed.) is cited from memory and consistent with my knowledge of the text.
- The NSV lemmas were verified by reading their proofs in the TeX. I found only the harmless typos listed in §3.
- A blind reconstruction is still required by the protocol and is not part of this audit.
