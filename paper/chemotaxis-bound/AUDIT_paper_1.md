# AUDIT_paper_1 — `paper/chemotaxis-bound/main.tex` (Paper Auditor #1)

Paper: *On γ-uniform L^∞ bounds for a Fokker–Planck flow arising in chemotaxis-enhanced reactions* (13 pp.).
Sources used: KNRY TeX (`data/src/P126/main.tex`) and the arXiv v1 PDF (2004.06441v1, 52 pp., for page numbers); `targets/chemotaxis-bound/` (`constructor_A.md` with post-audit fixes, `audit_hostile.md`, `blind_reconstruction.md`, `AUDIT.md`, `NOTE.md`, `code_A/`).
Not read: `AUDIT_paper_2.md`. No git write commands were run. Scratch work lives only in `/tmp` (`/tmp/paper_audit1`, `/tmp/audit1_checks`, `/tmp/audit1_ring`, `/tmp/audit1_solverI`).

## VERDICT: PASS WITH MINOR REVISIONS

Every theorem, lemma, corollary, proposition and remark is correct as stated. I re-derived every proof line by line and recomputed every constant in 40-digit arithmetic. All the fixes the project's auditors required are in place. The KNRY quotations match the source word for word, apart from punctuation at the end of three displayed formulas. The references are correct, the numerics are labelled as evidence, the writing rules are met, and the paper compiles cleanly. The revisions below are all expository or about the numerics; none affects a proof.

**Required minor revisions**

1. **Table 2 caption and item (f) (l. 543, 550, 563).** The quantity computed is not \(\sup_{t\ge T/2}\). The plateau script stops at \(t=T+10s_T\). For \((10^5,1)\) at \(\delta=0.3\) the printed 0.6145 (ratio 0.417) is the supremum over \([T/2,T+10s_T]\). Re-running the same solver over longer windows gives:
   - over \([T/2,T+30s_T]\): 0.6294;
   - over \([T/2,T+100s_T]\): 0.6295 (ratio 0.427), which is the γ = 10⁵ equilibrium value.

   A supremum over all \(t\ge T/2\) can never be below the equilibrium value, because \(\rho\to e^H/\|e^H\|_1\). Either state the window in the caption, or re-run and change the entry to 0.6295 (0.427). In (f), replace "stays at the equilibrium level, 0.614–0.630, as Proposition C predicts" with "does not exceed the equilibrium level … consistent with Proposition C". Proposition C gives the γ-free bound \(40\delta^{-2}\approx444\), not the equilibrium level. The other entries do not change.
2. **Item (d) (l. 561).** The paper says "In all runs … at a time \(t\approx T+(0.25\text{–}1)s_T\)". This fails for ring data at γ = 10³: both solvers put the peak at \(t=1.1456\) (solver II) and \(t=1.1459\) (solver I), i.e. \(T+1.6\,s_T\). Amend to "(0.25–1.6)\(s_T\)", or exclude that run, where the burst is weak (0.589 against equilibrium 0.570).
3. **"A heuristic model reproduces the numbers in Table 1" (l. 570) overstates.** I evaluated the model's two integrals at finite γ.
   - Point data: the model maximum exceeds the computed peaks by 11–13% at every γ in Table 1 (computed/model = 0.898, 0.890, 0.887, 0.887, 0.890, 0.894, 0.899 for γ = 10³…10⁶).
   - Ring data: the model value \(c_{\mathrm{rad}}\gamma^{1/4}\) is below the computed peaks by factors 1.36, 1.15, 1.08, 1.04 (γ = 10³, …, 10⁶).

   Say instead that the model captures the trends, with these numbers. Under Conjecture 9.1, add that its sharp constants come from the model only. The ratio of point peak to \(\gamma^{1/2}\log\gamma/(16\pi^{3/2})\) falls from 1.13 (10³) to 0.905 (10⁶) and is still decreasing. Item (b)'s ring statement, decreasing towards 0.0771, is fine.
4. **Introduction (l. 193):** "Section 8 gives numerical evidence that the true orders are \(\gamma^{1/2}\log\gamma\) and \(\gamma^{1/4}\)". Item (c) itself says the numerics cannot separate \(\gamma^{1/2}\log\gamma\) from \(\gamma^{0.57}\). Use the abstract's correct wording: \(\gamma^{1/4}\) (radial), and \(\gamma^{1/2}\) up to a slowly varying factor, conjecturally \(\log\gamma\) (general).
5. **l. 585:** "Theorem A gives the lower bounds up to constants and, for general data, the factor \(\log\gamma\)" reads as if Theorem A produced the logarithm. Change to "… up to constants and, for general data, up to the factor \(\log\gamma\)".
6. **Abstract (l. 44):** "For radial data we also prove the lower bound \(\tau_C\gtrsim L^2/\gamma\)" omits the hypothesis of Theorem D(i). Add e.g. "when \(\epsilon M_0L^2\le e^{\gamma/8}\)". This suffices, since \(4\pi(\omega+4)\gamma\ge20\pi>1\). Without it, Theorem D(ii) gives only \(L^2/\Lambda\).
7. **"Verbatim" (l. 59) and punctuation.** Three displayed formulas change the source punctuation:
   - (4.11), l. 88: the first and third cases end in "." in KNRY and in "," in the paper. The first-case period is a typo in KNRY.
   - (5.1), l. 94: "," in KNRY becomes ".".
   - (5.2), l. 100: the final "." becomes ",".

   Either restore the source punctuation (with [sic] if desired) or write "verbatim up to punctuation at the end of displayed formulas".
8. **l. 600:** "numerically … the quantity \(I_1\) itself is not bounded by a γ-free multiple" claims unboundedness from a finite range. Write "appears not to be bounded"; compare the correctly qualified "in the tested range" in Remark 5.2.

**Optional (editorial)**

- (o1) Theorem A(ii), l. 169: "in particular every radial one" → "in particular every radial one with this support".
- (o2) Proposition C is proved with 35.6; stating 36 instead of 40 would be sharper. 40 is correct.
- (o3) Table 1's ring (II) entries 0.5893 and 0.8843 are not recorded in any project log; `audit_hostile.md` has 0.58900 and 0.8842/0.8844. I reproduced both with the auditor's solver: 0.58930 (default grid) or 0.58936 (far-field width \(\gamma^{-1/2}\)), and 0.88428. Recording their provenance in `code_A` would help.
- (o4) Item (e): "consistent with \(\log(\gamma T^2)\)" is acceptable. For the record:
  - observed ratios are 1.267 and 1.583, against 1.241 and 1.482 for \(\log(\gamma T^2)\);
  - the finite-γ model gives \(0.135, 0.163, 0.191\), against the computed \(0.120, 0.152, 0.190\).

---

## 1. Mathematics, line by line

Each item below was re-derived by hand. The numerical constants were also recomputed with mpmath (`/tmp/audit1_checks/check_constants.py`, 40 digits); every check passes.

### 1.1 Setting, potential, drift (§1.2, §2.1)
- \(H'\) formula (eq:Hprime) follows from (4.11). \(|\nabla H|\le\gamma/4\), with the maximum at r = 1. \(|H''|\le\gamma\) and \(|H'|/r\le\gamma/4\), so \(\nabla H\) is Lipschitz with constant γ. \(\Delta H=-\gamma\) on the annulus and 0 elsewhere. \(2rH'=-\gamma/2\) for r ≥ 1. All correct.
- (eq:b2): \(\frac{r^2-r_1^2}{2r}=(r-r_1)(\frac12+\frac{r_1}{2r})\ge(r-r_1)\frac{1+r_1}{2}\) for r ≤ 1, and \(1/r\le\sqrt2\). Correct.
- Footnote on KNRY p. 6 (\(H\approx-(\gamma\pi/2)\log|x|\)): the paper is right that the far field is \(-(\gamma/4)\log|x|\). This follows from \(\|g\|_1=\pi\theta/2\) and (4.2). The KNRY introduction is off by a factor of 2π.
- At equilibrium, \(e^H/\|e^H\|_1\le 2/\pi\). Correct.

### 1.2 Lemma 2.1 (representation) and Lemma 2.2 (Brownian bounds)
- (a)–(f) are correct.
  - (a): the drift is bounded and Lipschitz.
  - (b): FPK uniqueness [BKRS].
  - (c): \(\|P_t\rho_0\|_\infty\ge\mu_t(D)/|D|\).
  - (d): lower semicontinuity via Feller continuity and Fatou.
  - (e): \(\nabla H\) is radial.
  - (f): Itô in polar coordinates gives \(dR=b(R)dt+\sqrt2d\beta\) and \(d\Theta=\sqrt2R^{-1}d\beta'\). Non-hitting of 0 holds because \(b=1/r\) near 0, which is 2-dimensional Bessel behaviour.
- Lemma 2.2 is correct. (a) is the Gaussian tail. (b): the increment supremum is at most \(2\sup|\beta|\), and Lévy plus reflection give \(2e^{-x^2/(8s)}\). (c): for drift −μ and variance 2 the supremum is exponential with rate \(2\mu/2=\mu\).

### 1.3 Lemma 3.1 (arrival)
- For R ≥ 1, \(Z=R^2\) has drift \(2Rb+2=-(\gamma/2-4)=-\nu\). Hence \(\E\tau_1=(s_0-1)/\nu\). The variance bound \(4(s_0^2-1)/(\nu^2(\nu-4))\) uses \(\gamma-16=2(\nu-4)\), and \(\E(\Delta\Theta)^2=(4/\gamma)\log s_0\). \(|X|^2/2\) is BESQ of dimension \(2-\gamma/4\). All correct.

### 1.4 Lemma 4.1 (capture)
- \((1+r_1)/4=0.426777>0.4267\). In (a), \(0.4267\cdot0.29=0.1237<1/8\), and cases (i)–(iii) cover the event. (b) and (c) are correct; (c) is Chebyshev on the angular martingale with \(R>r_1-\rho_-\).

### 1.5 Theorem A (γ ≥ 10⁸, 1 ≤ T ≤ 10⁻⁴γ^{1/2})

Notation: \(w=12T\gamma^{-1/2}\), \(\rho_+=a=\sqrt w\), \(\rho_-=\alpha=7\sqrt w\), and the arrival window is \(\tau_1\in[T-0.9w,T-0.1w]\) around \(\E\tau_1=T-6T\gamma^{-1/2}\).

| Quantity | Paper | Recomputed |
|---|---|---|
| \(w_{\max}\), \(\sqrt{w_{\max}}\) | ≤1.2e-3, ≤0.034642 | 1.2e-3, 0.0346410 |
| \(\rho_-\) max; \(r_1-\rho_-\) min; \(a+\alpha\) max | ≤0.2426; ≥0.4646; ≤0.278 | 0.242487; 0.464620; 0.277128 |
| \(\gamma\sqrt w\) min; μ min | ≥3.46e6; ≥1.47e6 | 3.464102e6; 1.478131e6 (0.4267→0.4266 needs \(\gamma\sqrt w\ge1.42\)e4) |
| \(0.6/0.4266\); \(\gamma w^{3/2}\) min | ≤1.41; ≥4150 | 1.40647; 4156.92 |
| \(0.2133\gamma w\) min; \(1/(16\cdot0.9w)\) | ≥2.5e4; ≥57 | 25596; 57.870 |
| Step 1 variance factor; P1 | ≤8.000002; <0.34723 | 8.0000016; 0.3472223 |
| P2 \(=\log(\gamma/2)/(3\gamma^{1/2})\) | <5.91e-4 | 5.90918e-4 (decreasing in T ≥ 1 and in γ) |
| Step 2: \(2e^{-49/14.4}\); \(1.8/(49\cdot0.4646^2)\); total | 0.066563; 0.170186; ≤0.23675 | 0.0665614; 0.1701837; 0.236749 |
| Step 3: \(0.6521\cdot0.76325\); \((1-0.34723)(1-0.06657)\) | ≥0.4977; ≥0.6093 | 0.497715; 0.609315 |
| Step 4: \(64\sqrt2\cdot12\); \(8\sqrt2\pi\sqrt{12}\) | ≤1086.2; ≤123.13 | 1086.116; 123.1248 |
| Step 5: \(0.4970/1086.2\); \(0.6086/123.13\) | ≥4.5e-4; ≥4.9e-3 | **4.5756e-4; 4.9427e-3** |

- \(|\mathcal D|=(a+\alpha)\cdot8\sqrt w(\sqrt2-6\sqrt w)\le64\sqrt2\,w\) and \(|\mathcal D_{\rm rad}|=8\pi\sqrt w(\sqrt2-6\sqrt w)\). Both are correct.
- The δ-step (lower semicontinuity on the open interior of \(\mathcal D\); rotation invariance for the annulus) is correct. Part (ii) holds for any density in the annulus, radial or not.
- Every bound is monotone in (γ, T), so the worst case is γ = 10⁸ at an endpoint of the T range, and the stated constants hold on the whole range.
- **Lower bounds \(\gtrsim\gamma^{1/2}/T\) and \(\gamma^{1/4}T^{-1/2}\): VERIFIED**, at exactly time T. These are the blind reconstruction's constants. They improve on `constructor_A.md`, which has 2.4e-4 and 4.4e-3 at a time slightly after T.
- "Mass captured within \(7(12T)^{1/2}\gamma^{-1/4}\) inside and \((12T)^{1/2}\gamma^{-1/4}\) outside the rim" (l. 203) matches \(\rho_\mp\).

### 1.6 Corollary B
- (a) thresholds: \(1/(4.5\cdot10^{-4})^2=4.93827\cdot10^6\le4.94\cdot10^6\) and \(1/(4.9\cdot10^{-3})^4=1.73467\cdot10^9\le1.74\cdot10^9\). Correct.
- (b) **corrected hypothesis.** The post-audit fix of Cor A3 reads "\(t_0\ge1\) or \(\gamma>(K/2.4\cdot10^{-4})^2\)". The paper's "\(t_0\ge1\) or \(\gamma>(K/4.5\cdot10^{-4})^2\)" is the exact analog for its constant 4.5e-4, and it is weaker than the 2.4e-4 version, which implies it.
  - Proof: if \(t_0\ge1\), apply (a) at \(t=t_0\), provided \(t_0\le10^{-4}\gamma^{1/2}\). Otherwise apply (a) at t = 1 ≥ t₀, which gives \(K\ge4.5\cdot10^{-4}\gamma^{1/2}\), contradicting the hypothesis.
  - The radial analog with \((K/4.9\cdot10^{-3})^4\) and \((4.9\cdot10^{-3}/K)^2\) is correct.
  - The remark that the alternative hypothesis cannot be dropped is correct: \(t_0=\gamma^{-1}\) with \(K=C\gamma\) is admissible by (eq:CL).
  - **VERIFIED.**

### 1.7 Remarks 5.1 and 5.2
- 5.1: \((R_0-\frac12)^2\ge0.4\gamma T\); the minimum of \((R_0-\frac12)^2/(\gamma T)\) over the range is 0.4996. Also \(\|\rho_0\|_\infty\ge1/(\pi\delta^2)\ge4/\pi\), and \(Z^\sigma\le\sigma\|\rho_0\|_1^2\) since H(0) > 0. Correct.
- 5.2: \(I_1\le\frac\pi2K_*^2\|f_0e^H\|_1^2e^{-H(0)}\), since \(|B_{r_1}|=\pi/2\) and both functions lie in \([0,K_*\|\rho_0\|_1e^{-H(0)}]\). Then \(t_{13}'=c^{-1}\log(\pi K_*^2/(2\sigma))\), and \(\log(\pi(4.5\cdot10^{-4})^2/2)=-14.961\ge-15\). Correct.

### 1.8 Proposition C (fixed depth δ, constant 40δ⁻²)
- The cutoff exists: the piecewise quadratic on [0.505, 0.985] has \(|q'|_{\max}=4.1667\le4.2\) and \(|q''|=17.36\le17.5\), and mollification at scale 0.005 keeps \(p=1\) on [0, 1/2] and \(p=0\) on [0.99, ∞). This gives \(|\Delta\psi|\le25.9\delta^{-2}\).
- Kernel bounds: \(\sup_tG=1/(\pi e|z|^2)\) and \(\sup_t|\nabla G|=8/(\pi e^2|z|^3)\). The total \(\frac1{2\pi}+\frac{537.6}{\pi e^2}+\frac{104}{\pi e}=35.4966\le35.6\le40\).
- The statement is at fixed depth δ (\(|x|\le r_1-\delta\), \(t\ge\delta^2\)). This is exactly the post-audit fix F2, and the text (l. 203) explicitly avoids claiming a γ-free bound on the open disk. **VERIFIED.**

### 1.9 §7: radial lower bound on τ_C (the project's "Q1"): Theorem D, Corollary E, Remark 7.2
- (S1)–(S4) are supported by KNRY §3: Theorem 3.3 with \(L^1\cap H^m\), m > 1; (3.5); construction by contraction, hence uniqueness and radiality.
- Lemma 7.1, checked step by step:
  - Drift: \(x\cdot\nabla\Phi=-\frac\chi{2\pi}\int_{B_{|x|}}\rho_2\ge-\gamma\omega/2\).
  - Lyapunov inequality: \(-\lambda\kappa+4\lambda^2|x|^2-4\lambda+\lambda\gamma\omega\le4\lambda(\lambda|x|^2-\Lambda)\).
  - Tail estimate for |x| > L: \(4\Lambda^2L^{-2}e^{-\Lambda}\).
  - On \(B_2\times[0,t_\Lambda]\): \(\lambda(4+\kappa t_\Lambda)\le\Lambda/8\), using L ≥ 8.
  - \(\Lambda^2/(4\kappa)\le\Lambda/16\), and \(\frac1{16}\cdot\frac4{3e}=0.031\le1\).
  - Consumed mass \(\le2\epsilon\theta M_0te^{-\Lambda/8}\), using \(\rho_2\le\theta\mathbf 1_{B_2}\).
  - The cutoff limit \(n\to\infty\) is justified by (S3) and dominated convergence.
- Theorem D(i) (Λ = γ) and (ii) (\(e^{\Lambda/8}\ge\max\{1,\epsilon M_0L^2\}\), \(4\pi(\omega\gamma+4\Lambda)\ge16\pi\)) are correct. The strict inequality and the continuity of the consumed mass give \(\tau_C>t_\Lambda\).
- Corollary E: \(\omega\le1.04^2=1.0816\), and \(16\cdot5.0816=81.306<82\). The condition \(20\pi\le4\pi(\omega+4)\) holds since ω ≥ 1. The upper bound follows from (1.7) and \(\log\gamma\le L^2/\gamma\).
  - In the example, \(\chi\gamma/\epsilon=\gamma^2\ge1\), \(M_0\epsilon/\gamma=B\), \(M_0/\theta=B\gamma\), and (1.5) holds. The regime is nonempty for large γ.
  - **\(L^2/(82\gamma)<\tau_C\le2C_1L^2/\gamma\): VERIFIED.** This is the blind reconstruction's version; it replaces the constructor's \(L^2/(100\gamma)\) version.
- The \(L^2/(1024\log(\epsilon M_0L^2))\) consequence is correct (16·8·8, ω ≤ 4).
- Remark 7.2 (non-radial) is correct: \(x\cdot\nabla\Phi\ge-2R_\eta^2\gamma\) in both cases, using \(\int_{B_R}|x-y|^{-1}dy\le2\pi R\), and with ω → 4R_η² this gives \(\tau_C>L^2/(64(R_\eta^2+1)\gamma)\) under \(\epsilon M_0L^2<16\pi(R_\eta^2+1)\gamma e^{\gamma/8}\).

### 1.10 §9 (heuristics, conjecture, problems)
- Ring model: the maximum is exactly \(\max F/(2^{5/4}\pi^{3/2})\,\gamma^{1/4}T^{-1/2}\) for every γ, with \(\max F=1.021137\) at τ = 0.765 and \(c_{\mathrm{rad}}=0.077103\).
- Point model: I derived the asymptotic \(\gamma^{1/2}T^{-1}\log(\gamma T^2)/(16\pi^{3/2})\) myself; \(1/(16\pi^{3/2})=0.011224\).
- The finite-γ comparison is in revision 3.
- The normalization in Problem 9.2, \(P_t\rho_0(r)=e^{H(r)}\int q_t(r',r)\rho_0(r')r'dr'\), is correct.
- For \(\widetilde H=\gamma(-\Delta)^{-1}\chi_{B_1}\), \(\max e^{\widetilde H}/\|e^{\widetilde H}\|_1=(1+o(1))\gamma/(4\pi)\). Correct.
- Conjecture 9.1 and Problems 9.2–9.4 are labelled as open.

## 2. Setting and quotations (matched to the TeX source and the v1 PDF)

The following are word for word, with correct page, equation and theorem numbers for v1:
- the τ_C sentence (p. 5);
- Theorem 1.1 with (1.6) and (1.7) (p. 5);
- the notation sentence (p. 5);
- the "We believe…" paragraph (p. 5);
- Theorem 3.1 with (3.2) (p. 11);
- Theorem 6.2 with (6.15) (p. 31);
- (6.8) (p. 30);
- **Remark 6.3 (pp. 32–33; it spans the page break in v1);**
- the p. 6 non-radial quotation.

(4.11) (p. 16), (5.1) (p. 17) and (5.2) (p. 18) match up to punctuation; see revision 7.

The paraphrases are also accurate: (1.4), (1.5), the η assumptions, the kernel of \((-\Delta)^{-1}\), (4.10) with Proposition 4.3, (5.3), (5.4), (5.8) (\(r_1=1/\sqrt2\)), (6.14), (6.8)–(6.9) (= \(Z_1,Z_2\)), the step \(t_{13}\), Theorem 3.3 (p. 12), (3.5), (4.2), [CL, Theorem 5] (as cited by KNRY), and the description of KNRY §7 (Cor. 7.2).

Question (Q) is exactly Remark 6.3's displayed claim, using \(fe^H=\rho\) and \(\|f_0e^H\|_1=\|\rho_0\|_1\), on the class of Theorems 3.1 and 6.2. Theorem A's data, bounded with compact support, satisfy \(f_0\in L^\infty\cap L^2(e^H)\).

## 3. References

All eight are correct and all are cited:
- **BKRS:** AMS Surveys 207, 2015.
- **CL:** Duke 81 (1995) 135–157; matches KNRY's bibliography.
- **GJY:** Bernoulli 9 (2003) 313–349.
- **KNRY:** JEMS 25 (2023), no. 7, 2641–2696; confirmed by zbMATH data in `data/`.
- **KR1:** CPDE 37 (2012) 298–318; matches KNRY's bibliography.
- **KR2:** J. Math. Phys. 53 (2012) 115609; matches KNRY's bibliography.
- **Mo:** CPAM 17 (1964) 101–134; matches KNRY's commented-out entry.
- **RY:** 3rd ed., Grundlehren 293, 1999. The publisher is omitted, which is consistent with the no-company rule.

## 4. Numerics: labelling and reproducibility

- **Labelling.** §8 opens with "evidence only; no proof uses them" and says the numerics cannot reach γ ≥ 10⁸. The abstract says "indicate". Remark 5.2 and l. 203 are qualified. The only overstatements are revisions 3, 4 and 8.
- **Derived numbers recomputed:**
  - ring/γ^{1/4}: 0.1048, 0.0884, 0.0829, 0.0802.
  - point/γ^{1/2}: 0.0876, 0.0941, 0.1022, 0.1105, 0.1202, 0.1296, 0.1403.
  - Local exponents: 0.1763, 0.2218, 0.2358; point exponent 0.5683.
  - (e): 0.1202, 0.1524, 0.1903.
  - (g): 0.0015, 0.0037, 0.0059, 0.0074 and 0.012, 0.0195, 0.0243.
  - Table 2 ratios.
  - Solver agreement within 0.1%: the largest difference is 0.072%.
- **Independent re-runs** (copies of the project's solvers, run in `/tmp`):
  - Equilibrium values: 0.56968, 0.59692, 0.61451, 0.62953, 0.63437, and 0.53459 at γ = 400.
  - Ring (I): 0.58923 and 0.88421. Ring (II): 0.58930/0.58936 and 0.88428.
  - Point (I): 2.77031 and 10.22541.
  - γ = 400 ring peak: 0.53471.
  - Table 2 global value 0.8844 at the coarser time step: 0.88444.
  - All of these match Table 1, Table 2 and item (d)'s γ = 400 claim. The exceptions are revisions 1 and 2.

## 5. Writing rules
- The author is "Paata Ivanisvili" only, in both the TeX and the PDF metadata. pdfcreator and pdfproducer are empty; the shipped PDF also shows empty Creator and Producer.
- I searched the TeX and the PDF text, case-insensitively, for company and tool names (an AI assistant, an AI assistant, an AI lab, an unrefereed 2026 preprint, an AI lab, a web search engine, an AI tool, GPT, an AI tool, an industrial research lab, Springer, Elsevier, Wiley, Python, MATLAB, a public code repository, …).
- The only hit is the final acknowledgment line, exactly "This work was done with Grok Bot and Cursor agents." (l. 612).
- "American Mathematical Society" appears as the publisher in BKRS. It is a learned society, not a company, so this is acceptable.

## 6. Compilation
- I ran `cp -r paper/chemotaxis-bound /tmp/paper_audit1` and then `latexmk -pdf -interaction=nonstopmode main.tex`.
- Result: exit 0, 13 pages, letter size. The log has no warnings, errors, overfull or underfull boxes, or undefined or multiply defined references.
- The text extracted from the rebuilt PDF is identical to the shipped `main.pdf`, and the two files are the same size (506173 bytes).
