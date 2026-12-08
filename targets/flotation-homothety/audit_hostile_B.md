# Hostile audit B (second pass) — flotation-homothety (N123): constructor B's answer to Problem `prob:local`

Auditor role: hostile referee (`targets/ROLES.md`). Date: 2026-12-08. No git write command was run. Files written: this file and
`code_hostile_B/` (small scripts, outputs `*.txt`). All computations at `nice -n 10`, at most 2 cores.

## 0. Version audited

- `targets/flotation-homothety/constructor_B.md`, commit `9e47c29f` ("… constructor B (Problem local answered positively; audit
  pending)"), md5 `607831ba831a06ef4fd184e898af675e` — verified at the start of the audit (`md5sum` matches; `git log` shows
  `9e47c29f` as the last commit touching the file).
- Reference: `paper/flotation-homothety/main.tex` (607 lines; Problem `prob:local` at line 541, Lemma `lem:FFpsi` at line 385,
  Remark `rem:multipliers` at line 506, Corollary `cor:compact` at line 115, Proposition `prop:limit` at line 206,
  Theorem `thm:main` at line 95), and the quoted [ANRSY, Thm 1.1] (paper lines 70–71; NOTE §1; local journal text `data/pdf/P144.txt`).

## 1. Summary of verdicts

| Result | Verdict |
|---|---|
| §2 facts (P0)–(P10) taken from the paper and [ANRSY] | VALID (quoted correctly, hypotheses met where used; (P6) is used correctly at positive λ) |
| Lemma B0 (segment stays in the class) | VALID |
| Lemma B1 (multipliers: form, lower bounds 16/π² and √3/2 − 1/3, first variations) | VALID |
| Lemma B2 (chord endpoints along h_s = 1 + sf; regularity, formulas, Table 1) | VALID |
| Lemma B3 (exact factorisation Φ_λ − Φ_0 = λ²𝓔_λ; C² bounds along segments uniform in λ; 𝓔_0 = Ψ_2) | VALID |
| Lemma B4 (identity, sign condition, L¹ bound) | VALID |
| Lemma B5 (normalisation; C_M not explicit) | VALID (C_M is a genuine constant depending only on M; one cosmetic "<" → "≤") |
| Lemma B6 (interpolation) | VALID |
| Steps A–C, **Theorem B(a)** (\|f̂_k\| ≤ 1415.2‖f‖²_{C³}; Γ_0 = 2·10⁻⁶) | **VALID** |
| **Theorem B(b)** (positive answer to Problem `prob:local`, m = 9) | **VALID WITH FIXES** (F1: the stated ε = 1/25 does not match the stated range D ∈ (12/25, ½); either is fine once made consistent) |
| (C1) | VALID WITH FIXES (F1 again: as written it uses B(b) for D ∈ (23/50, 12/25], outside B(b)'s stated range) |
| (C2) | VALID |
| Wording in §2/§12 ("Theorem `thm:main` is not used") | minor fix F2 ((C1) uses it through Corollary `cor:compact`) |

**Overall: VALID WITH FIXES.** No gap was found in the mathematics. The fixes are arithmetic or wording and are fully specified in §7.
**Novelty:** Theorem B(b) (the positive answer to Problem `prob:local` with m = 9), Theorem B(a), (C1) and (C2) are **NEW AS FAR AS WE CAN TELL**
(§6). The ingredients B1, B5 and B6 are elementary or standard.

## 2. §2 of the constructor file: facts used from the paper (checked against `main.tex`)

- **(P0)** Paper l. 63: "Since affine bijections $A$ preserve ratios of areas, $(AK)^D=A(K^D)$." Correct.
- **(P1)** Proposition `prop:reform` (l. 185–198): for $\lambda\in(0,1]$, $\Phi_\lambda=\frac12\int_0^{h}\ell(\cdot,\lambda v)\,dv$ and
  $\Phi_0=\frac12h\ell(\cdot,0)=h\rho(\cdot+\frac\pi2)$; for $D\in(0,\frac12)$, $\lambda>0$: $K^D=\lambda K$ iff $\lambda<1$ and
  $\Phi_\lambda\equiv\frac{(1/2-D)|K|}{2\lambda}$. Quoted exactly.
- **(P2)** Proposition `prop:limit`(b) (l. 210–213): $\frac{r^2}{\pi R^2}\lambda\le\frac12-D$ when $rB\subset K\subset RB$. Correct.
- **(P3)** Fact (S3) (l. 263). Correct. The added remark (π-periodic ⇒ origin-symmetric, via $h_{-L}(\theta)=h_L(\theta+\pi)$) is correct.
- **(P4)** Class $\mathcal K$ and (K1)–(K3) (l. 266–284): $\psi=\phi^{-1}(\cdot+\frac\pi2)$ with $\phi$ an increasing $C^1$ diffeomorphism,
  so $\psi$ is $C^1$ and increasing with $\psi'=1/\phi'(\psi)>0$, and $\psi(\theta+\pi)=\psi(\theta)+\pi$. Correct.
- **(P5)** Lemma `lem:chord` (l. 288–303). The statements are in the lemma. The "unique root, derivative $-\mathsf r(\beta)\sin(\beta-\theta)$" and the bound
  $\min h\le|u|+(\max h)\sin(\beta_+-\theta)$ are in its proof. The proof's last sentence reads
  $r\le h(\beta_+)=\langle p_+,e(\beta_+)\rangle=u\cos(\beta_+-\theta)+b\sin(\beta_+-\theta)\le|u|+R\sin(\beta_+-\theta)$, "since $b\le|p_+|\le R$",
  with $r,R$ the bounds of the class. The two steps use only $r\le\min h$ and $|p_+|\le\max h$, so $r=\min h$, $R=\max h$ is allowed, and that is
  what is quoted. Correct.
- **(P6)** Lemma `lem:FFpsi` (l. 385 ff.): for every $K\in\mathcal K(r,R,\mathsf r_-,\mathsf r_+)$, $F=\Phi_0(K)$ satisfies $F\circ\psi\le F$.
  *Does it apply at positive λ as used?* Yes. The lemma is a statement about the single body $K$ and the functional $\Phi_0$; λ does not appear
  in it. It is applied in B4(b) to the solution body itself, which lies in $\mathcal K(\frac9{10},\frac{11}{10},\frac9{10},\frac{11}{10})$ by B0. It is
  then combined with the *exact* identity $\Phi_0(K)=c-\lambda^2\mathcal E_\lambda(K)$, valid at every θ (B3(a) and (P1)). So
  $c-\lambda^2\mathcal E\circ\psi\le c-\lambda^2\mathcal E$ at every θ, and dividing by $\lambda^2>0$ gives $\mathcal G\ge0$. This is the
  same use as in Step 4 of the paper's proof of Theorem `thm:main` (l. 467 ff.), but without an error term. The ψ of the lemma is the
  normal angle at $y(\theta)$, which equals $\beta_+(\theta,0)=\psi_{h_1}$ by (P5); the two coincide.
- **(P7)** Lemma `lem:psi2` (l. 309–313). Correct.
- **(P8)** Corollary `cor:compact` (l. 115–117). Correct (the constant is called $M$ in the paper and $M'$ in (C1)).
- **(P9)** Paragraph after Problem `prob:local` (l. 545). The constructor's formulation (hypothesis $\eta\le\frac r2$; conclusion with
  $C(m,r,R)$) is a faithful extraction. The eigenvalue claim needs $\|h_K-h_E\|<\frac r2$, which is assumed. Correct.
- **(P10)** [ANRSY, Thm 1.1] (paper l. 70–71). I checked it against the local journal text `data/pdf/P144.txt` (p. 94, lines 74–76):
  "For every compact interval I ⊂ (0, ½), there exists γ > 0 such that if K^D = λK for some D ∈ I and λ > 0, K ⊂ R² is
  origin-symmetric, and (1 − γ)B ⊂ K ⊂ (1 + γ)B, then K is an ellipse." Quoted exactly.
- "Nothing else from the paper is used. In particular, Theorem `thm:main` is not used." True for Theorem B. Not literally true for (C1),
  which uses (P8) = Corollary `cor:compact`, and that corollary is proved from Theorem `thm:main` (l. 491–493). See fix F2.

## 3. Line-by-line check of Lemmas B0–B6

**Conventions (§3).** (3.1) holds: for π-periodic $g$, $\hat g_k=\frac1\pi\int_0^\pi g e^{-ik\theta}$ for even $k$, so
$|\hat g_k|\le\frac1\pi\|g\|_{L^1(0,\pi)}\le\|g\|$. $\widehat{Tg}_k=i^k\hat g_k$. The disc data are correct: $\beta_+=\theta+\arccos u$ solves
$\cos(\beta-\theta)=u$ in $(\theta,\theta+\pi)$. The bounds $|\mathsf r_f^{(j)}|\le a_{j+2}$ follow from $\sup|f^{(j)}+f^{(j+2)}|\le\sup|f^{(j)}|+\sup|f^{(j+2)}|$.

**B0. VALID.** $|s|\,\|f\|_{C^4}\le\frac54\cdot\frac1{10}=\frac18$ on $I=(-\frac14,\frac54)$. All listed bounds follow. $|s\mathsf r_f''|\le a_4$ uses $f\in C^4$.

**B1. VALID.**
- (a) For even $k$: $\sin(k(\frac\pi2-\beta))=-(-1)^{k/2}\sin k\beta$, which gives the form and $m_{\pm2}=0$. The relation
  $m_k=\frac{\cos\beta}{\sin\beta}\mu_k(\frac\pi2-\beta)$ with [ANRSY]'s $\mu_k$ (Remark `rem:multipliers`) was checked symbolically and
  numerically (error $5\cdot10^{-14}$, `code_hostile_B/multipliers_hostile.txt`).
- (b) Every step was re-derived:
  - $\sin\beta\ge\frac3\pi\beta$ on $[0,\frac\pi6]$ (the chord of a concave function).
  - $m_k=\frac{\beta}{\sin\beta}[\mathrm{sinc}\,2\beta-\mathrm{sinc}\,k\beta]$.
  - $(\sin x-x\cos x)'=x\sin x$.
  - $g(x)=\int_0^1\sigma^2\mathrm{sinc}(x\sigma)\,d\sigma$ is non-increasing on $(0,\pi]$, with $g(\pi)=\pi^{-3}\int_0^\pi t\sin t\,dt=\pi^{-2}$.
  - Integrating gives $\mathrm{sinc}\,2\beta-\mathrm{sinc}\,k\beta\ge\frac{(k^2-4)\beta^2}{2\pi^2}\ge\frac{16}{\pi^2}\lambda^2$.
  - The case $k\beta>\pi$ gives $m_k>\frac{\sqrt3}2-\frac13=0.53269\ge2.1\lambda^2\ge\frac{16}{\pi^2}\lambda^2$.

  The $k\equiv0$ bound is equally elementary. Independent scan: 11998 values of λ in $[10^{-3},\frac12]$ with all even $k\le20000$ in double
  precision, plus mpmath for $\lambda\in[10^{-8},10^{-3}]$, $k\le202$. Results: $\min m_k/(16\lambda^2/\pi^2)=1.8316$ (at $k=14$, $\lambda=\frac12$),
  the small-λ limit $\pi^2/3$, and $\min m_k/c_0=1.2193$ (at $k=8$, $\lambda=\frac12$). These match the constructor's 1.83 and 1.22.
  (Double precision loses $m_k\sim\lambda^2$ to cancellation below $\lambda\approx10^{-3}$, so that range needs mpmath.)
- (c) Re-derived:
  - $\partial_s\ell|_{s=0}=[f(\theta+\arccos u)+f(\theta+\pi-\arccos u)]/\sqrt{1-u^2}$, from $\partial_sb=f(\beta)/S$.
  - The substitution $a=\arccos(\lambda v)$ gives $-\sin(k\arccos\lambda)/(k\lambda)$ for even $k$ (mpmath quadrature error $7\cdot10^{-17}$).
  - $\partial_s\Phi_0(h_s)|_0=f+Tf$.
  - $L_\lambda$ is convolution with a finite measure plus a multiple of the identity, so it acts by multipliers on $C(\mathbb T)$.

**B2. VALID.**
- (a) $G=h_s(\beta)\cos(\beta-\theta)-h_s'(\beta)\sin(\beta-\theta)-u$ is $C^3$ because $h_s'\in C^3$, and $\partial_\beta G=-\mathsf r_s\sin(\beta-\theta)$.
  IFT plus uniqueness from (P5) on the open set $U$ gives $\beta_+\in C^3(U)$, and hence $b\in C^3$, $P\in C^2$ and $\Xi\in C^2$.
- (b) $S\ge(\frac9{10}-\frac{11}{50})/\frac{11}{10}=\frac{34}{55}>\frac35$, and $\frac9{11}$ at $u=0$.
- (c) Every partial derivative of $G$ was recomputed. The once- and twice-differentiated implicit equations are correct, including
  $G_{ss}=0$. So are $\partial_sb=f(\beta)/S$ (the $C^2/S$ terms combine) and $\partial_s^2b=-\omega^2/(PS^3)$ (using $\partial_sS=C\partial_s\beta$).
- (d) Every product-rule expansion was recomputed: $P_s$, $P_{ss}$ (three terms), $S_s$, $S_{ss}$, $Q_s$, $Q_{ss}$ (four terms with
  coefficients 1, 6, 6, 3), $\partial_s\Xi=Q_s/Q^2$, $\partial_s^2\Xi=Q_{ss}/Q^2-2Q_s^2/Q^3$, $b-PS$ at $s=1$, $Q_\theta$, $P_\theta$ and
  $S_\theta=C(\partial_\theta\beta-1)$. Each bound uses only $a_0\le\dots\le a_4\le\kappa$, $S\ge\sigma_0$ and $P\in[\rho_-,\rho_+]$.
  $a_4$ enters only through $|s\mathsf r_f''|\le\kappa$, so the bounds are quadratic in $a_3$. All Table 1 constants were recomputed exactly in
  rationals (`code_hostile_B/constants_hostile.txt`) and agree; e.g. $c_2=95000/6561$, $c_7=658700/6561$, $c_9=573437500/1594323$.

**B3. VALID.**
- (a) Taylor with integral remainder for the even $C^2$ function $\ell(\theta,\cdot)$ on $|u|\le0.22<\frac78$. The substitution $w=\lambda\sigma$
  and Fubini give exactly $\lambda^2\mathcal E_\lambda$. π-periodicity and the limit $\mathcal E_0=\frac{H^3}{12}\Lambda(\theta,0)=\Psi_2$ (by (P7)) are correct.
- (b) $g(\sigma,s)=(H(s)-\sigma)^2\Lambda(\theta,\lambda\sigma;s)$ is $C^2$ on the fixed open rectangle $\{|\lambda\sigma|<\frac78\}\times I$, which
  contains every $[0,H(s)]\times\{s\}$. So Leibniz's rule with the moving endpoint applies twice, and both boundary terms vanish.
  The formula and $c_E=\frac14[4\rho_+\Xi_0+4\rho_+^2\Xi_1+\frac23\rho_+^3\Xi_2]=4043.53$ are correct.
  **Uniformity in λ:** the integrand is evaluated only at $|u|=\lambda\sigma\le\lambda_0\rho_+=u_0$, where B2(d) holds with
  λ-free constants. Hence $|\partial_s^2\mathcal E_\lambda|\le c_Ea_3^2$ for all $\lambda\in(0,\frac15]$. This is the heart of the method, and it is right.
- (c), (d), (e): recomputed; $c_{E'}=82.8999$, $c_\Phi=11249/1215=9.2584$, $c_{\psi0}=\frac{110}{81}$, $c_{\psi1}=\frac{220}{81}$. The bound
  $\psi'=b/(PS)\ge\rho_-/\rho_+$ uses $b(\theta,0)=\rho(\theta+\frac\pi2)\ge\min h$, which holds because $(\min h)B\subset K$.

**B4. VALID.**
- (a) Change of variables for the increasing $C^1$ bijection ψ with $\psi(\pi)=\psi(0)+\pi$, and $\int_0^\pi(1-\psi')=0$.
- (b) See (P6) above.
- (c) The exact quantitative form is
  $$|\hat{\mathcal G}_k|\le\tfrac1\pi\|\mathcal G\|_{L^1(0,\pi)}\le\tfrac1\pi\cdot\tfrac{11}9\int_0^\pi\mathcal G\psi'
  =\tfrac{11}{9\pi}\int_0^\pi(\mathcal E-\mathcal E(\theta_0))(1-\psi')\le\tfrac{11}{9\pi}\cdot\tfrac\pi2\|\mathcal E'\|\cdot\pi\|1-\psi'\|\le\tfrac{C_G}\pi a_2a_3 .$$
  - The first inequality is (3.1) and does not use the sign.
  - The sign is used exactly once, in $\|\mathcal G\|_{L^1}=\int_0^\pi\mathcal G$, which is then compared with $\int\mathcal G\psi'$ through $\psi'\ge\frac9{11}$.
  - $\operatorname{osc}\mathcal E\le\frac\pi2\|\mathcal E'\|$ holds because a maximum point and a suitable π-translate of a minimum point lie within $\frac\pi2$.

  So "a nonnegative function with quadratically small integral has quadratically small Fourier coefficients" is used exactly in the form
  $|\hat{\mathcal G}_k|\le\frac1\pi\int_0^\pi\mathcal G$ for $\mathcal G\ge0$. That form is correct. $C_G=\frac{11\pi^2}{18}c_{E'}c_{\psi1}=1358.04$.

**B5. VALID.**
- Step 1: $h_{TL}(\theta)=|Te(\theta)|h_L(\vartheta_T(\theta))$ for symmetric positive definite $T$.
- Step 2: the eigen-decomposition of $S_z$ is correct, and so is $|e^{S_z}e|^2=\cosh2\nu+\sinh2\nu\cos(2\theta-2\omega)$.
  - The substitution gives $\Gamma_0=\gamma_2(\nu)e^{-2i\omega}$.
  - $\gamma_2(\nu)\ge\frac{\sinh2\nu}{4e^\nu}$: here $\frac1{2\pi}\int_0^{2\pi}\cos^2=\frac12$, together with $g_\nu+\sqrt A\le2e^\nu$.
  - On $|z|=\rho=3\|f_1\|\le0.18$: $\rho e^\rho/3<\rho/(2e^\rho)$ iff $e^{2\rho}<1.5$, and $e^{0.36}=1.433$.
  - The homotopy and degree argument (winding number −1 of $z\mapsto\bar z$, against 0 for a map extending to the disc without zeros) is correct.
  - $\hat h_{-2}=\overline{\hat h_2}$ for real $h$.
- Step 3 is correct.
- Step 4: the maps $(S,\theta)\mapsto|e^Se(\theta)|$ and $\vartheta_{e^S}(\theta)-\theta$ are real-analytic on a neighbourhood of the compact set
  $\{\|S\|\le0.18\}\times\mathbb T$ (with $\langle e^Se,e\rangle>0$, the angle is an analytic branch of arg). So $C'_M$ exists. Faà di Bruno gives
  $C''_M$ in terms of $\|\vartheta'\|_{C^{M-1}}$, and Leibniz gives $2^M$. Then $t^{-1}\ge e^{-0.18}\cdot0.94=0.7852>0.78$ and $|t-1|\le1.29C'''_M\eta$.
- **$C_M$ is a genuine constant depending only on $M$:** the compact set, the two analytic maps and the combinatorial coefficients are
  fixed once $M$ is.
- **The equation is preserved:** $L'=te^SAK$ with $te^SA\in GL(2)$, so $(L')^D=\lambda L'$ with the *same* $D$ and λ by (P0).
- **$C^9$ smallness is preserved up to $C_9$:** this is the conclusion $\|f\|_{C^M}\le C_M\eta$.
- Cosmetic: if $f_1=0$, then $S=0$ and "$\|S\|_{op}<3\eta$" should read "$\le$". It is not used.

**B6. VALID.**
- $|\hat f_k|\le\min\{a,\Gamma|k|^{-M}\}$.
- Absolute convergence holds for $M\ge5$.
- $\|f\|_{C^3}\le4\sum_k|k|^3|\hat f_k|=8\sum_{n\ge1}n^3|\hat f_n|$, using $|k|\ge4$ on the support and reality.
- $(K(K+1)/2)^2\le N^4$ for $K=\lfloor N\rfloor$, $N\ge1$, and the integral comparison for the tail; constant $8(2+\frac1{M-4})=17.6$ for $M=9$.
- The remark "closes iff $M>8$" is correct: one needs $2(1-\frac4M)>1$.

## 4. Theorem B and the corollaries

**Step A ($k\equiv0$ mod 4). VALID.** Taylor on $[0,1]$ for the $C^2$ function $s\mapsto\Phi_\lambda(h_s)(\theta)$ gives
$\|N_\lambda\|\le\frac{c_\Phi}2a_1^2$. The constant $\Phi_\lambda(h_0)$ and the constant $c$ have no $k$-th coefficient for $k\ne0$. Then
$|\hat f_k|\le\|N_\lambda\|/m_k\le\frac{c_\Phi}{2c_0}a_1^2$, with $C_A=8.690$. The same step would give only $O(a_1^2/\lambda^2)$ on $k\equiv2$,
which is why Step B is needed.

**Step B ($k\equiv2$ mod 4, $|k|\ge6$). VALID.** The decomposition is an exact identity,
$\mathcal G=(T\mathcal E-\mathcal E)+(\mathcal E\circ\psi-\mathcal E\circ\psi_0)$. Three facts enter:
- Differentiating the identity of B3(a) at $s=0$ gives $\partial_s\mathcal E_\lambda(h_s)|_0=\lambda^{-2}(L_\lambda f-f-Tf)$, with multiplier
  $\lambda^{-2}(m_k-1-i^k)$.
- For $k\equiv2$, $(i^k-1)(m_k-1-i^k)=(-2)(m_k)=-2m_k$, so the sign bookkeeping asked about in §12 is right. For $k\equiv0$, the factor
  $i^k-1=0$ removes the large multiplier $\lambda^{-2}(m_k-2)$.
- All functions involved are π-periodic, so (3.1) applies.

This gives
$$\frac{2m_k}{\lambda^2}|\hat f_k|\le\frac1\pi\|\mathcal G\|_{L^1(0,\pi)}+\|\mathcal E'\|\,\|\psi-\psi_0\|+2\|N^{\mathcal E}\|\le\Big(\frac{C_G}\pi+c_{E'}c_{\psi0}+c_E\Big)a_3^2=C_Ba_3^2,$$
with $C_B=4588.389$, $\frac{\pi^2}{32}C_B=1415.1745$ and $C_*=\max\{C_A,1415.17\}=1415.17\le1416$. Every constant is λ-free, because:
- B2(d) is λ-free;
- $c_\Phi$ uses only $\lambda\le\lambda_0$;
- $m_k/\lambda^2\ge16/\pi^2$ holds for all $\lambda\le\frac12$.

The exactness of the bookkeeping was confirmed numerically (T5 in `test_body_hostile.txt`). For $k\equiv2$, $\hat{\mathcal G}_k+\frac{2m_k}{\lambda^2}\hat f_k+2\widehat{N^{\mathcal E}}_k-\widehat{(\mathcal E\circ\psi-T\mathcal E)}_k$
vanishes to $10^{-18}$ for λ = 0.2 and 0.02; for $k\equiv0$, $\widehat{(T\mathcal E-\mathcal E)}_k=0$ to $10^{-18}$.

*Why this is not "too good to be true" (hostile consistency check).* The naive worry is a reduced equation $m_k\varepsilon+q\varepsilon^3=0$ on
the near-kernel modes $k\equiv2$. That equation would have branches of amplitude $\varepsilon\sim\lambda$, which would contradict
Theorem B(a) for small λ. Products of two $k\equiv2$ modes land in $k\equiv0$, so the first possible term is cubic. It does not occur:
- Near the disc, the bodies with $\Phi_0\equiv$ const (Radon bodies) form an infinite-dimensional manifold tangent to the $k\equiv2$ modes.
- So $\Phi_0$ contributes nothing to the reduced equation on that manifold.
- Every remaining term carries the factor $\lambda^2$ of $\Phi_\lambda-\Phi_0=\lambda^2\mathcal E_\lambda$.
- After division by $\lambda^2$ the reduced equation reads $\frac{m_k}{\lambda^2}\varepsilon_k+O(\varepsilon^2)=0$, uniformly in λ.

This heuristic (not a proof) agrees with Theorem B(a). The sign argument of B4 is a rigorous substitute for the reduction: it never uses
the Radon manifold.

**Step C and Theorem B(a). VALID.** By π-periodicity and the normalisation, $\hat f_k=0$ for $|k|<4$. Lemma B6 with $M=9$ gives
$a\le C_*(17.6)^2a^{10/9}\Gamma^{8/9}$, so $a>0$ would force
$1\le309.76\cdot C_*\cdot a^{1/9}\Gamma^{8/9}\le309.76\cdot1415.1745\cdot2\cdot10^{-6}=0.87673<1$, using $a\le\|f\|\le\Gamma$.
The critical value is $1/(17.6^2C_*)=2.2812\cdot10^{-6}>\Gamma_0$. All hypotheses of the lemmas are met: (SA) holds since
$\|f\|_{C^4}\le\Gamma_0\le\frac1{10}$, and $\lambda\le\frac15$ is assumed. **The three requested constants recompute:** $1416\ge C_*=1415.1745$,
$\Gamma_0=2\cdot10^{-6}<2.2812\cdot10^{-6}$, and $16/\pi^2=1.62114$.

**Theorem B(b). VALID WITH FIX F1.**
- $L=AK$ is origin-symmetric with $L^D=\lambda L$.
- B5 with $M=9$ applies, since $\eta<\gamma\le0.06$. It gives $K'=te^SAK$ with $(K')^D=\lambda K'$ and $\|f\|_{C^9}\le C_9\eta<C_9\gamma\le\Gamma_0$.
- Since $\|f\|\le\frac1{10}$, $\frac9{10}B\subset K'\subset\frac{11}{10}B$, and (P2) gives $\lambda\le\pi\frac{121}{81}(\frac12-D)$.
- Theorem B(a) then gives $K'=B$, so $K$ is an ellipse.

*The relation between λ and D (the arithmetic slip).* The proof writes
$\lambda\le\frac{\pi(11/10)^2}{(9/10)^2}(\frac12-D)<\frac{121\pi}{81\cdot25}<0.188<\frac15$. This is the bound for $\frac12-D<\frac1{25}$, i.e.
$D>\frac{23}{50}=0.46$. The theorem, however, is stated for $D\in(\frac{12}{25},\frac12)$, and $\frac12-\frac{12}{25}=\frac1{50}$, not $\frac1{25}$.
For the stated range the true bound is $\lambda<\frac{121\pi}{4050}=0.0939$. So:
- the proof as written is *correct* for the stated range (it uses a weaker upper bound);
- it in fact proves the theorem for $D\in(\frac{23}{50},\frac12)$, since $\frac{121\pi}{2025}=0.18772<\frac15$;
- but §0's claim "ε = 1/25" does not match the stated range $(\frac{12}{25},\frac12)$, which corresponds to ε = 1/50.

Either value answers Problem `prob:local` positively; see F1 for the two ways to make the text consistent. (Since $\|f\|_{C^9}\le\Gamma_0$, one may take
$r,R=1\mp\Gamma_0$ instead of $\frac9{10},\frac{11}{10}$. Then any $\frac12-D\le0.0636$ (about $\frac1{5\pi}$) would do; this is not needed.)

**(C1). VALID WITH FIX F1.**
- (P8) gives an ellipse $E$ centred at the origin. Writing $E=TB$ with $T$ symmetric positive definite is as in the paper (l. 545).
- (P9) needs $\eta<\frac r2$, which is imposed.
- As written, $\varepsilon:=\min\{\varepsilon_1,\frac1{25}\}$ admits $D\in(\frac{23}{50},\frac{12}{25}]$, where Theorem B(b) *as stated* does not
  apply. With F1 (either variant) the proof is complete.
- The class-dependent ε and the order of quantifiers (α, r, R, M′ first, then η, then ε) are correct.

**(C2). VALID.**
- $I=[\min\{D_0,\frac{12}{25}\},\frac{12}{25}]$ is a compact subinterval of $(0,\frac12)$; it may degenerate to the single point $\{\frac{12}{25}\}$,
  in which case only B(b) is used.
- $\|h_{K'}-1\|\le\|h_{K'}-1\|_{C^9}<\gamma_I$ gives $(1-\gamma_I)B\subset K'\subset(1+\gamma_I)B$ (support-function bounds for convex bodies).
- (P10) applies to the convex, origin-symmetric $K'$ with $D\in I$. The case split agrees with B(b)'s stated range.
- (C2) is consistent with F1 in either variant: if 12/25 is replaced by 23/50 in B(b), replace it in $I$ too.

**Scope statements (§0 "Not claimed", §12). Accurate.**
- $m<9$, in particular $m=2$, is not claimed.
- Non-smooth Radon limits are not addressed.
- Question (Q) for a single D remains open.
- "Problem `prob:local` does not follow from the method of [ANRSY]" remains true: the method here is different.
- The remark that Remark `rem:defect` would give $0\le\mathcal G\le C_{\rm def}\lambda^2(\mathcal E')^2$ is correct ($F-F\circ\psi=\lambda^2\mathcal G$,
  $(F')^2=\lambda^4(\mathcal E')^2$), and it is not used.
- One inaccuracy: §12 says "Corollary `cor:isolation` and Theorem 1.1 are not needed", and §2 says "Theorem `thm:main` is not used". (C1) needs
  Corollary `cor:compact`, whose proof uses Theorem `thm:main` (= the paper's Theorem 1.1). See F2.

**Consistency with the known counterexamples.** The bodies of [ANRSY, Thm 1.2] and the companion continuum have $l$-fold symmetry
with $l=4k+1$ odd, so they are not origin-symmetric. Their $D$ accumulate at $\frac12$, which Theorem B does not contradict. For even
$k\ne\pm2$, Lemma B1 gives $m_k>0$ for all $\lambda\in(0,\frac12]$, so the symmetric linearisation has no bifurcation points there. This matches
[ANRSY, p. 103]: "We cannot make μ_l(α) = 0 with even l > 2 for any α ∈ (0, π/2), but we have our chance with odd l = 4k + 1 ≥ 5"
(local text `data/pdf/P144.txt`, line 622).

## 5. Numerics

**Rerun of `code_B/`** (`nice -n 10`, one core; outputs written to `/tmp/rerun_*.txt`, total time under 3 s):
`constants.py`, `check_linear.py`, `check_identity.py`, `check_derivs.py` and `check_remainders.py` all reproduce their committed `.txt`
outputs **byte for byte** (`cmp`). The rerun created a git-ignored `code_B/__pycache__/`; I removed it, so `code_B/` is unchanged.

**Independent checks (`code_hostile_B/`, written from scratch; `nb.py` is not imported).**
- `constants_hostile.py` → `constants_hostile.txt`: every constant of §§5–10 and the ledger in exact rational arithmetic where
  possible. Everything agrees with `constants.txt` (§4 above). The λ–D arithmetic of F1 is also there.
- `multipliers_hostile.py` → `multipliers_hostile.txt`: the B1(b) scan described in §3 (11998 λ values, $k\le20000$, plus mpmath),
  the identity with [ANRSY]'s $\mu_k$, $m_{\pm2}=0$, and the B1(c) integral formula.
- `hb.py` + `test_body_hostile.py` → `test_body_hostile.txt`, on random smooth π-periodic perturbations of the disc (trigonometric
  polynomials). Chord endpoints come from bracketed Newton–bisection on the support-function equation, and cap areas from Green's
  formula $A=\frac12[R(\beta_+)-R(\beta_-)]+\frac12\det(x(\beta_+),x(\beta_-))$, with $R(\beta)=\int_0^\beta\mathsf rh$. This is a different
  route from the constructor's quadrature of $\ell$ in `nb.py`.
  - **T1:** $\mathcal E_\lambda$ from the definition (64-point Gauss–Legendre) agrees with $(\Phi_\lambda^{\rm cap}-\Phi_0)/\lambda^2$, where
    $\Phi_\lambda^{\rm cap}=(\frac{|K|}2-A(\theta,\lambda h))/(2\lambda)$ is computed from cap areas. The error is $10^{-13}$ at λ = 0.2 and
    $10^{-9}$ at λ = 0.01, which is the cancellation error $\sim10^{-16}/\lambda^3$.
  - **T2:** $\|\mathcal E_\lambda-\Psi_2\|=2.57\cdot10^{-4},\,2.57\cdot10^{-6},\,2.57\cdot10^{-8}$ for λ = 0.1, 0.01, 0.001, i.e. $O(\lambda^2)$.
  - **T3 (Lemma `lem:FFpsi`):** $\min(F-F\circ\psi)\ge3\cdot10^{-16}$ on 12 random bodies with $\|f\|_{C^2}$ up to 0.6 and $\min\mathsf r$ down to 0.44.
  - **T4 (B3 bounds at $\|f\|_{C^4}=\frac1{10}$, λ ∈ {0.2, 0.05, 0.01, 0.003}):** each ratio of the actual quantity to the claimed bound is
    at most 1, and $\min\psi'/\frac9{11}=1.22$, which must be at least 1. Ratios: 0.71 ($\psi-\psi_0$), 0.35 ($1-\psi'$), ≤ 0.099 ($N_\Phi$),
    ≤ $6.7\cdot10^{-7}$ ($N^{\mathcal E}$), ≤ $1.9\cdot10^{-3}$ ($\mathcal E'$). The raw ratio $\|N^{\mathcal E}\|/a_3^2\le1.36\cdot10^{-3}$ does not grow
    as λ ↓ 0.003, which confirms uniformity in λ. The constants are valid but very pessimistic: the true $C_*$ is probably smaller by
    several orders of magnitude.
  - **T5:** the Step B identity holds to $10^{-18}$, against a linear term of size $10^{-5}$. $(T\mathcal E-\mathcal E)\hat{}_k=0$ for $k\equiv0$,
    and the two sides of B4(a) agree to 7 digits.
- `normalise_hostile.py` → `normalise_hostile.txt` (Lemma B5, empirical). For random trigonometric $f_1$ (modes ≤ 10), I solved for
  the traceless $S_z$ that kills $\hat h_{\pm2}$ of $e^{S_z}L$, then put $t=1/\hat h_0$.
  - At $\|f_1\|_{\sup}=0.06$ (the largest allowed; 8 convex samples): $\|S\|=|z|\le0.054$, i.e. at most 0.30 of the radius
    $3\|f_1\|=0.18$ used in the degree argument. $1/t\in[0.966,1.007]$, well above 0.78. $\hat f_0$ and $\hat f_{\pm2}$ vanish to $10^{-16}$.
    $\|f\|_{C^4}/\|f_1\|_{C^4}\le1.19$.
  - At $\|f_1\|_{C^9}=0.06$ (16 samples; band-limited spectral derivatives): $\|f\|_{C^9}/\|f_1\|_{C^9}\le1.01$.

  So in practice $C_9\approx1$ and $\gamma\approx\Gamma_0$. This is evidence only; the proof's $C_9$ is not explicit, and it need not be.

## 6. Novelty

**Verdicts.**
- **Theorem B(b)** (the positive answer to Problem `prob:local` with m = 9, i.e. uniform local rigidity in $C^9$ for all $D$ near ½):
  **NEW AS FAR AS WE CAN TELL.** [ANRSY, Thm 1.1] needs compact $D$-intervals, and its proof degenerates because its multiplier $\mu_k$
  is of order $\lambda^3$. The paper (Problem `prob:local`, l. 541–547) records the question as open, and no later work was found.
- **Theorem B(a)** (the quantitative inequality $|\hat f_k|\le1416\|f\|_{C^3}^2$ for normalised symmetric solutions, uniform in λ ≤ 1/5):
  **NEW AS FAR AS WE CAN TELL.**
- **(C1)** **NEW AS FAR AS WE CAN TELL.** It is uniform over the class $\mathcal C(\alpha,r,R,M')$. For a *single* body, "$K^{D_n}=\lambda_nK$ along
  $D_n\to\frac12$ ⇒ ellipse" is already the paper's Corollary `cor:single` (under $C^2$ only). The new content is the uniform threshold ε for
  the whole class and every single $D>\frac12-\varepsilon$.
- **(C2)** **NEW AS FAR AS WE CAN TELL.** It combines B(b) with [ANRSY, Thm 1.1] to cover every $D\in[D_0,\frac12)$ with one $C^9$
  neighbourhood; [ANRSY] covers only compact intervals.
- **Ingredients.**
  - B1 is [ANRSY]'s multiplier $\mu_k$ rescaled by $\cos\beta/\sin\beta$ (known in substance: [ANRSY, pp. 101, 103]; Remark `rem:multipliers`).
    The explicit lower bounds $16/\pi^2$ and $\frac{\sqrt3}2-\frac13$ are elementary.
  - B3(a) is Taylor's formula with integral remainder. Its λ → 0 limit is the paper's Lemma `lem:expansion`.
  - B4(b) is the paper's Lemma `lem:FFpsi` applied exactly.
  - B5 (affine normalisation by degree theory) and B6 (Fourier interpolation) are standard.
  - The combination — divide by λ² first, use the exact sign condition to make $\|\mathcal G\|_{L^1}$ quadratic, then interpolate — was not
    found in the literature.

**Searches done (2026-12-08; downloads kept in `/tmp`, none in the repository).** "Alfonseca et al. 2026" is [ANRSY] itself
(Rev. Un. Mat. Argentina 69 (2026)), so "works citing it" is one search.
1. *Works citing [ANRSY]* (OpenAlex, work W4406357177): 4 items.
   - Zawalski, arXiv 2507.11850, on flotation and Radon-type conditions; already cited in the paper and read by the first-pass audits.
   - Rodriguez Marcondes–Stancu, Concordia Spectrum repository 2026, "On certain infinitesimal homothetic conditions in affine
     geometry". Its abstract and the web snippet say "the conjecture remains open for centrally-symmetric convex bodies".
   - Ayala-Figueroa, Guerrero-Zarazua, Jerónimo-Castro, Jimenez-Lopez, "The triangular width of convex bodies in the plane", Eur. J. Math. 2026,
     doi 10.1007/s40879-026-00923-3. Unrelated by title; no abstract is available from the registry.
   - Fish–Ryabogin–Sun–Yaskin, arXiv 2610.10229, on determination by section functions; already cited in the paper and read by the
     first-pass audits.
2. *Second generation* (OpenAlex):
   - Works citing Zawalski 2507.11850: 4 (two papers on illumination bodies, a Scottish Book survey, Rodriguez Marcondes–Stancu). None is relevant.
   - Works citing FRSY: 0. Works citing Rodriguez Marcondes–Stancu: 0.
3. *OpenAlex keyword searches.* "homothety conjecture" (2024 onward): 12 hits. They include a 2026 thesis on the body of buoyancy and
   papers on illumination and fractal-type bodies; none is on the symmetric case near $D=\frac12$. "convex bodies of flotation": 5 hits, all
   already known.
4. *arXiv API.*
   - all:"homothety conjecture": 3 hits (2610.10229, 2507.11850, 0911.0642).
   - all:flotation: 55 hits. The only relevant ones are 2610.10229 and 2507.11850; 2605.09776, "Flotation rigidity for convex polytopes",
     is a different notion.
   - all:"floating body" AND homothetic: 1 hit.
   - abs:"Radon curve" AND abs:floating: 0 hits.
   - all:"floating bodies": 103 hits. I read the abstracts of the newest (2611.18381, 2611.16052, 2611.11309, 2610.26108, 2608.10994,
     2611.24618); none is relevant.
   - abs:"polar intersection body": 1 hit (2312.10574, on centroid-body operators in higher dimensions; not this question).
   - Newest items by au:Ryabogin (15), au:Yaskin, au:Stancu and au:Zawalski (since 2025-06): none on the homothety conjecture near $D=\frac12$.
5. *Web search* (five queries, including "homothety conjecture convex bodies of flotation symmetric uniform D near 1/2", "Alfonseca
   Nazarov Ryabogin Stancu Yaskin homothety conjecture 2026" and "symmetric convex body homothetic to its floating body density near one
   half Radon curve"). They found:
   - the journal and preprint versions of [ANRSY];
   - talk announcements (a 2025 congress session and a 2026-06-04 university seminar), whose abstracts describe the [ANRSY] results only;
   - FRSY and the Rodriguez Marcondes–Stancu manuscript.

   Nothing claims uniformity as $D\to\frac12$.

**Residual risk.** The survey by Alfonseca, Ryabogin, Stancu and Yaskin, "On flotation, stability and related questions: a survey"
(Bolyai Society Mathematical Studies 32, book dated 09/2026; cited elsewhere as submitted in 2024), is not on arXiv and its text was not
accessible. It is a survey, submitted before [ANRSY]'s journal version appeared. The 2026 manuscript of one of its authors
(Rodriguez Marcondes–Stancu) still calls the symmetric conjecture open and mentions no uniform result near $D=\frac12$. So the survey is
very unlikely to contain Theorem B, but this was not checked against its text.

## 7. Required fixes (all minor and fully specified; line numbers refer to `constructor_B.md` at md5 `607831ba…`)

**F1 (λ–D arithmetic; Theorem B(b), (C1), §0, ledger).** $\frac12-\frac{12}{25}=\frac1{50}$, so the stated range $D\in(\frac{12}{25},\frac12)$
gives ε = 1/50, not the ε = 1/25 claimed on line 16 and in ledger row 15 (line 637). (C1) (line 528) uses ε = 1/25 against the range
(12/25, ½). Choose one of the two variants.
- **F1(b), recommended:** it matches the proof as written and the claimed ε = 1/25.
  - Line 23 (Theorem B(b)) and line 514 (its proof): replace $\frac{12}{25}$ by $\frac{23}{50}$.
  - Line 521 is then correct verbatim: $\frac12-D<\frac1{25}$ gives $\lambda<\frac{121\pi}{2025}=0.1877<\frac15$.
  - Line 536 (C2): $I:=[\min\{D_0,\frac{23}{50}\},\frac{23}{50}]$. Line 538: "If $D>\frac{23}{50}$".
  - Lines 16, 528 and 637 stay unchanged.
- **F1(a):** keep 12/25.
  - Line 16 and line 637: "ε = 1/50".
  - Line 521: "$<\frac{121\pi}{81\cdot50}<0.094<\frac15$". The old chain is true but loose, so this edit is cosmetic.
  - Line 528: $\varepsilon:=\min\{\varepsilon_1,\frac1{50}\}$. This edit is necessary.
  - (C2) stays unchanged.

Under either variant every statement and proof is then correct. In the current text, Theorem B(b) and (C2) are correct as stated;
only the claim "ε = 1/25" (§0, ledger) and the ε of (C1)'s proof are inconsistent with B(b)'s stated range.

**F2 (wording; line 130 and line 586).** "In particular, Theorem `thm:main` is not used" (line 130) and "Corollary `cor:isolation` and
Theorem 1.1 are not needed" (line 586) should say: "*Theorem B* does not use Theorem `thm:main`. (C1) uses it through
Corollary `cor:compact` = (P8)." The logic is unaffected.

**F3 (cosmetic; line 409, Lemma B5).** "$\|S\|_{op}<3\eta$" should read "$\|S\|_{op}\le3\|f_1\|\le3\eta$". When $f_1=0$, $S=0$; for
$f_1\ne0$ the strict inequality $\|S\|<3\|f_1\|$ comes from the degree argument on the circle of radius $3\|f_1\|$. It is not used.

**F4 (cosmetic; ledger row 10, line 632).** "$\le1358\,a_2a_3$" should read "$\le1359\,a_2a_3$", since $C_G=1358.038$. The proof (line 383)
writes $C_G\approx1358$ and uses $C_G$ itself, so nothing downstream changes.

**Optional.**
- §3 (line 144) writes $a_j:=\|f\|_{C^j}$ without naming the norm. The proof needs the paper's sum norm
  $\|f\|_{C^m}=\sum_{j\le m}\|f^{(j)}\|$ (`main.tex` l. 93) in three places: B2(d) step 1 ($|\omega|\le|f(\beta)|+|f'(\beta)|\le a_1$),
  "$|\mathsf r_f^{(j)}|\le a_{j+2}$" (line 149), and B6. With the max norm, $|\omega|\le\sqrt2a_1$ and several constants would change.
  Add one sentence recalling the convention. (I checked: under the paper's convention every step is correct.)
- In B5 Step 4, it would help to name the compact set on which the analytic maps are bounded, $\{\|S\|\le0.18\}\times\mathbb T$ (it is named
  on line 440), and to state that $\langle e^Se,e\rangle\ge e^{-0.18}>0$ makes the angle map analytic.

## 8. Overall verdict and recommendation

**Overall verdict: VALID WITH FIXES (F1–F4, all minor and fully specified above).**
- Constructor B's answer to Problem `prob:local` is positive with m = 9 and an absolute γ. It is correct.
- The proof is complete and uses only (P0)–(P7) from the paper, (P8)–(P9) for (C1), and (P10) = [ANRSY, Thm 1.1] for (C2).
- The decisive points survive hostile checking:
  1. The exact factorisation $\Phi_\lambda-\Phi_0=\lambda^2\mathcal E_\lambda$ comes with $C^2$ bounds that are genuinely uniform in λ.
  2. Lemma `lem:FFpsi` is applied to the solution body itself; the identity $\Phi_0=c-\lambda^2\mathcal E_\lambda$ is exact, so the sign
     $\mathcal G\ge0$ holds with no error term.
  3. The identity $\int\mathcal G\psi'=\int(\mathcal E-\mathcal E(\theta_0))(1-\psi')$ makes $\|\mathcal G\|_{L^1}$ quadratic.
  4. On $k\equiv2$ mod 4 the linear term $-\frac{2m_k}{\lambda^2}\hat f_k$ has $m_k/\lambda^2\ge16/\pi^2$.
  5. On $k\equiv0$ mod 4, $m_k\ge\frac{\sqrt3}2-\frac13$.
  6. The normalisation kills $|k|\le2$.
  7. $C^9$ interpolation closes because $9>8$.
- All three requested constants recompute: $C_*=1415.17\le1416$, $\Gamma_0=2\cdot10^{-6}<2.28\cdot10^{-6}$ and $16/\pi^2$.
- The λ–D relation is handled correctly in the proof, but the advertised ε is inconsistent with the stated range (F1).

**Novelty:** Theorem B(a), Theorem B(b), (C1) and (C2) are NEW AS FAR AS WE CAN TELL. The only unread source is the 2026 flotation survey
(§6).

**Recommendation.**
1. Apply F1 (variant (b) recommended) and F2–F4.
2. Run the blind reconstruction required by `targets/ROLES.md`. The reconstructor should be told only the statement of Theorem B(a)
   and (if allowed by the level) the hint "divide by λ² before linearising; use Lemma `lem:FFpsi` as an exact sign condition".
3. Then update the paper or NOTE: Problem `prob:local` is answered for m = 9. The cases m < 9 (in particular m = 2) and question (Q) for a
   single D remain open.
4. Optionally, a later pass could lower m. The proof needs $M>8$ only because $C^3$ is interpolated between $\ell^\infty$ and $C^M$ (B6).
   A bound for $|\hat f_k|$ in terms of $\|f\|_{C^2}\|f\|_{C^3}$, or a weighted $\ell^2$ version, would lower it. The constants are very
   pessimistic (T4: the true quadratic remainder is about $10^{-3}$ of the bound).
