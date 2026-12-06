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

---

## Re-review of the revision

- **Reviewer:** Paper Auditor #1, re-review, 2026-12-06.
- **Version reviewed:** `main.tex` md5 `cd217b8db8b79aa53f00f86ea55e2697` (644 lines, identical to HEAD) and `main.pdf` md5 `7505656d996292069a568f12efd28ece` (13 pp.). The audited version is md5 `745c492f21c73de21702bb0ce6d098b6`, commit `ef14cfe`.
- **Read:**
  - `REVISIONS.md`;
  - the whole revised `main.tex`, against a word-level diff with the audited version;
  - everything in `code/`: `README.txt`, every script and every output file;
  - `targets/chemotaxis-bound/AUDIT.md`;
  - the KNRY TeX source, for (5.4).
- **Not read:** `AUDIT_paper_2.md`.
- **Conduct.** No git write command was run. Scratch work lives only in `/tmp/rereview1`: a copy of `code/`, the sample drivers `slotA.py`, `slotB.py` and `rr_1e6_dt.py`, and a build directory. At most two compute processes ran at a time.

### VERDICT: PASS

- **Required revisions.** All eight are made correctly; the new text is quoted in R1 below.
- **New errors.** None, mathematical or factual. Every changed passage listed in `REVISIONS.md` was checked against the code and the outputs.
- **Re-runs.** A sample of the numerics behind the changed numbers was re-run (R3). Every re-run value matched the shipped output to all printed digits. The γ = 10⁶ mesh-study runs were checked against their output files only (note in R3).
- **Statements.** No theorem, lemma, proposition, corollary, remark or proof was changed. The changed passages only qualify claims, as the audits asked; nothing verified was weakened or strengthened.
- **Compilation.** A copy compiles cleanly.
- **Optional remarks.** Three remain (R6); none is required.

### R1. The eight required revisions

1. **Table 2 caption and item (f): done.**
   - New caption (l. 545): "Ring data, solver (II): \(\sup\{\rho(x,t):\ |x|<r_1-\delta,\ T/2\le t\le T+10s_T\}\), with its ratio to the global peak (the same supremum over all \(x\)) in brackets."
   - New item (f) (l. 565): "the supremum at depth \(\delta=0.3\) does not exceed the equilibrium level \(\max e^H/\|e^H\|_1\), which is 0.6145 for \(\gamma=10^4\) and 0.6295 for \(\gamma=10^5\); this is consistent with the \(\gamma\)-free bound of Proposition C. At \((\gamma,T)=(10^5,1)\) it is still below that level at the end of the window of Table 2: over \(T/2\le t\le T+30s_T\) and \(T/2\le t\le T+100s_T\) it is 0.6294 and 0.6295."
   - Check:
     - The stated window is the one `inside_rim.main` computes (mask \(t\ge T/2\), end \(T+10s_T\)). "Global" is the supremum over all cells in the same window.
     - The three δ = 0.3 entries (0.614408, 0.614378, 0.629520) lie below the exact equilibrium values 0.614507 and 0.629529.
     - At (10⁵, 1), the long-window values 0.629447 and 0.629530 agree with my audit-1 values 0.6294 and 0.6295.
     - "as Proposition C predicts" has been removed.
     - The paper does not claim "does not exceed" for the long windows. There, 0.629530 is the scheme's discrete equilibrium (0.6295303), which sits 1.2·10⁻⁶ above the exact value.
2. **Item (d): done.**
   - New text (l. 563): "In all runs with \(\gamma\ge10^3\) the peak is at the rim, at radius \(r\in[0.707,0.712]\), at a time \(t=T+\tau s_T\) with \(\tau\in[0.2,0.4]\) for point data and \(\tau\in[0.8,2]\) for ring data; the largest values, \(\tau\approx1.6\) and \(\tau\approx2.0\), occur for ring data at \(\gamma=10^3\) and at \((\gamma,T)=(10^5,16)\)."
   - Check: I went through every run with γ ≥ 10³ in `code/`. For solver (I) these are `out_table1_I`, `out_full_solver_I` and `out_refinement_I`; for solver (II), the ring, point, Table 2 and mesh-study outputs.
     - Ring τ ∈ [0.82, 1.97]: 1.61 at γ = 10³, 1.97 at (10⁵, 16).
     - Point τ ∈ [0.215, 0.36].
     - Ring radii lie in [0.70703, 0.7079] and point radii in [0.7072, 0.71116].
   - The run I flagged (ring, γ = 10³, \(T+1.6s_T\)) is now covered.
   - The restriction γ ≥ 10³ is needed and correct. At γ = 400 the ring peak is at r = 0.7059 and the point peak at r = 0.7135; the γ = 400 sentence that follows is unchanged.
3. **Heuristic model: done.**
   - l. 572 now reads "A heuristic model captures the trends in Table 1".
   - New, l. 577: "The model does not reproduce the values in Table 1: at \(T=1\) the computed ring peaks exceed \(c_\rad\gamma^{1/4}\) by the factors 1.36, 1.15, 1.07 and 1.04 for \(\gamma=10^3,10^4,10^5\) and \(10^6\), and the maximum of the second expression, evaluated at the values of \(\gamma\) in the table, exceeds the computed point peaks by 11–13%."
   - New, l. 587, after Conjecture 9.1: "The constants \(1/(16\pi^{3/2})\) and \(c_\rad\) in Conjecture 9.1 come from the model alone. The computed point peaks divided by \(\gamma^{1/2}\log\gamma/(16\pi^{3/2})\) decrease from 1.13 at \(\gamma=10^3\) to 0.905 at \(\gamma=10^6\) and are still decreasing, and the computed ring peaks divided by \(\gamma^{1/4}\) decrease towards \(c_\rad\) (item (b) of Section 8)."
   - Check, recomputed independently:
     - mpmath gives \(\max F=1.0211366\) at τ = 0.764951 and \(c_\rad=0.077103045\).
     - For the point model I used my audit-1 code, which integrates in u; the shipped code integrates in \(w=\sqrt u\).
     - Ring factors: 1.3589, 1.1468, 1.0748, 1.0403. With the (II) values: 1.3591, 1.1469, 1.0749, 1.0400.
     - Point model/computed: 1.1141, 1.1241, 1.1280, 1.1271, 1.1233, 1.1184, 1.1120.
     - Point/asymptotic: 1.1298, 1.0467, 0.9891, 0.9550, 0.9304, 0.9155, 0.9048, strictly decreasing.
   - **Correction to audit 1:** I wrote 1.08 for γ = 10⁵. The correct factor is 1.0748, so the paper's 1.07 is right.
   - The output of the shipped `model_check.py` is reproduced byte for byte.
4. **Introduction (l. 193): done.** New text: "Section 8 gives numerical evidence that the true orders are \(\gamma^{1/4}\) for radial data and \(\gamma^{1/2}\), up to a slowly varying factor (conjecturally \(\log\gamma\)), for general data (Conjecture 9.1)." This now agrees with the abstract and with item (c).
5. **l. 587: done.** New text: "Theorem A gives the lower bounds up to constants and, for general data, up to the factor \(\log\gamma\); (3) gives the upper bound \(C\gamma\) in both cases."
6. **Abstract (l. 43): done.**
   - New text: "For radial data we also prove the lower bound \(\tau_C\gtrsim L^2/\gamma\) for the chemotactic half-time when \(\epsilon M_0L^2<20\pi\gamma e^{\gamma/8}\) (in their notation), which matches their upper bound …".
   - Check: \(\omega=\|\eta\|_1/\pi\ge1\) gives \(20\pi\gamma\le4\pi(\omega+4)\gamma\), so the condition implies the hypothesis of Theorem D(i). That theorem then gives \(\tau_C>L^2/(16(\omega+4)\gamma)\ge L^2/(128\gamma)\), using ω ≤ 4.
   - The condition is the one in Corollary E, (eq:regime). It allows a wider range than my suggestion \(\epsilon M_0L^2\le e^{\gamma/8}\), since \(20\pi\gamma>1\), and that range is still covered by Theorem D(i).
7. **"Verbatim" (l. 59): done.** New text: "Quotations from [KNRY] below are verbatim from its arXiv version (arXiv:2004.06441v1), up to punctuation at the end of displayed formulas; …". The displays (4.11), (5.1) and (5.2) are unchanged, and the statement is now accurate.
8. **l. 602: done.**
   - New text: "the quantity \(I_1\) itself appears not to be bounded by a \(\gamma\)-free multiple of \(e^{-H(0)}\|f_0e^H\|_1^2\) (in the tested range its maximum grows at least like \(\gamma^{1/2}\))".
   - Check: for unit mass the ratio is \(e^{H(0)}\max_tI_1\) from item (g).
     - Ring: 0.047 → 7.36; divided by \(\gamma^{1/2}\), 0.0015 → 0.0074, increasing. The fitted exponent over 10³–10⁶ is 0.73.
     - Point: 0.379 → 7.67; divided by \(\gamma^{1/2}\), 0.012 → 0.024. The fitted exponent over 10³–10⁵ is 0.65.
   - So "at least like \(\gamma^{1/2}\)" is correct for the tested range, and the claim is now qualified.

### R2. The other changed passages

- **REVISIONS.md is complete.** The word diff has exactly 12 hunks: the abstract (l. 43), l. 59, l. 121, l. 193, l. 522–524, l. 545, l. 563, l. 565, l. 572, l. 577, l. 587 and l. 602. `REVISIONS.md` lists all of them, and there are no other changes.
- **l. 121 (citation moved).** Z(t) is defined in KNRY (5.4). That is the display `dzdt`, the fourth numbered equation of KNRY §5, after (5.1) `eq:fp_const`, (5.2) `eH` and (5.3) `eq:f`. \(\bar f\) is defined in the unnumbered display just before it. The citation is now correct.
- **l. 522, solver (I) notation.** "its hitting time of 0, started from \(\ell^2/2\), has the law of \(\ell^2/(4\Gamma)\)", with Γ ~ Gamma(γ/8).
  - This is correct. For |x| ≥ 1, \(Y=|X|^2/2\) is BESQ of dimension \(2-\gamma/4\), and for δ < 2 the hitting time of 0 from y is \(y/(2\Gamma_{1-\delta/2})\) [GJY].
  - The mean is \(2\ell^2/(\gamma-8)=T+2/(\gamma-8)\), consistent with \(\E\tau_1=T\).
  - The content is the same as before, with \(y_0=\ell^2/2\).
- **l. 522, solver (II) description.** Every statement matches `radial_fp.py` and the drivers:
  - Domain: \(R_{\max}=\ell+10+4\sqrt T\), with no flux at either end.
  - Mesh: `build_faces` (hmin \(0.05\gamma^{-1/2}\), ratio 1.03, caps 0.004 / 0.002 / 0.005 / \(h_{\rm far}\)).
  - Fluxes: `operator`, hybrid. Central where the left cell centre is above 1.5 and \(|\Delta\psi|\le1.8\), with \(\psi=\log r+H\); Scharfetter–Gummel elsewhere.
  - Time stepping: Alexander's 2-stage SDIRK, \(\gamma_s=1-1/\sqrt2\), stiffly accurate and L-stable.
  - Angular modes: `point_peak` uses \(K=\lceil K_{\rm fac}V^{-1/2}\rceil\). The recomputed K = 45, 71, 120 match the files, and \(\lceil6V^{-1/2}\rceil=168\) at 3·10⁴.
  - Per-run settings: as stated in `run_table1_ring_II`, `run_table1_point_II` and `run_table2_II`.
  - Windows: mask \(t\ge T/2\), with `t_end_sig` 30 for ring and 10 for point data.
  - Mass conservation: \(|{\rm mass}-1|\le6.7\cdot10^{-12}<10^{-11}\).
  - Accuracy figures, from `out_mesh_study_II` and `out_mesh_study_1e6_II`:
    - refinements at γ ≤ 10⁵ change values by at most 0.0136%; the largest changes are +0.011% and −0.014%, both at 10⁵;
    - \(h_{\rm far}=2\gamma^{-1/2}\) gives −0.147% (10⁴) and −0.210% (10⁵);
    - Scharfetter–Gummel fluxes everywhere give −0.353% and −1.342% against the converged 0.88425;
    - at 10⁶: +0.239% and −0.162%.
  - The numerical-diffusion explanation fits the mesh study: with Scharfetter–Gummel fluxes everywhere the values converge to the hybrid value as \(h_{\rm far}\to0\) (0.88343, 0.88404).
- **l. 524, Code paragraph, and `code/`.**
  - `README.txt` maps each number in Tables 1–2, items (a)–(g), §9.1 and §9.3 to an output file; I checked the map.
  - Provenance is confirmed by md5. Solver (I) is identical to `targets/chemotaxis-bound/code_A/`. Solver (II) is identical to the hostile auditor's originals in `/tmp/audit_chemo/`.
  - The folder is 156 KB with no file over 1 MB and no caches.
- **Writing rules.** I searched case-insensitively for company and product names in `main.tex`, the PDF text and `code/`. The only hits are the unchanged acknowledgment line and "Mathematical Surveys" (BKRS).
- **The §3 accuracy fixes of `REVISIONS.md`** (γ ≥ 10³, radius 0.712, 10⁻¹¹, ⌈·⌉ mode counts, peak windows) are all correct, as checked above.

### R3. Numerics re-run (sample, copies of `code/` in `/tmp/rereview1/code`)

All runs were single-process; the point-data workers ran in-process.

| Paper number (passage) | Shipped output | Re-run |
|---|---|---|
| Table 2 / item (f): δ = 0.3 suprema at (10⁴, 1) over \(T+10,30,100\,s_T\) | 0.614408, 0.614510, 0.614510 | identical |
| same at (10⁵, 1): 0.6145 (table), 0.6294, 0.6295 | 0.614378, 0.629447, 0.629530; global 1.474567 | identical |
| Ring (II), T = 1: 10³, 10⁴, 10⁵ | 0.58930 (τ 1.61, r 0.7079), 0.88428, 1.47378 | identical (τ = 1.612, r = 0.70790) |
| Mesh: 10⁴ with \(h_{\rm far}=2\gamma^{-1/2}\) (−0.15%) | 0.88298 | identical |
| Mesh: 10⁴ with SG fluxes, \(h_{\rm far}=\gamma^{-1/2}\) and \(2\gamma^{-1/2}\) (0.35%, 1.3%) | 0.88113, 0.87238 | identical |
| Mesh: 10⁵ with \(h_{\rm far}=2\gamma^{-1/2}\) (−0.21%) | 1.47068 | identical |
| Mesh: 10⁵, \(h_{\rm far}\) halved and step halved (≤ 0.02%) | 1.47394, 1.47358 | identical (+0.011%, −0.014%) |
| Mesh: 10³ and 10⁴ refinements (≤ 0.02%), and SG fluxes with \(h_{\rm far}=0.5,\,0.25\,\gamma^{-1/2}\) at 10⁴ | 0.58926, 0.58925, 0.58930; 0.88425, 0.88425, 0.88424; 0.88343, 0.88404 | identical |
| Mesh: 10⁶, \(h_{\rm far}\) halved and step halved (+0.24%, −0.16%) | 2.54175, 2.53157 against 2.53568 | **not re-run** (see note) |
| Item (d): point (II) at 10³ | 2.7678, τ 0.35, r 0.7112 | identical (τ 0.352, r 0.71116) |
| Item (d): solver (I) ring at 10³; 3·10³; (10⁵, 4); (10⁵, 16); (10⁶, 4); (10⁶, 16) | τ 1.61, 1.17, 1.01, 1.97, 0.87, 1.06 | identical (τ 1.615, 1.170, 1.005, 1.965, 0.870, 1.060; r ≥ 0.70703) |
| Item (d): solver (I) point at (10⁵, 16) | τ 0.22 | identical (τ 0.215, r 0.70719) |
| §9.1 / after Conjecture 9.1 | `out_model_check.txt` | identical, plus the independent recomputation in R1.3 |

**Note on γ = 10⁶.** Each of the three solver (II) ring runs at γ = 10⁶ (the Table 1 value 2.53568 and the two mesh-study runs) needs about an hour of CPU. The shared machine was at load 30–50 on 8 cores. My halved-step run was getting about a quarter of a core, so I stopped it after about 300 CPU-seconds. The γ = 10⁶ figures (+0.239% and −0.162%) were therefore checked only against `out_mesh_study_1e6_II.txt` and the γ = 10⁶ line of `out_table1_ring_II.txt`. They are consistent with the text and with the 0.03% agreement with solver (I) (2.5364 against 2.5357).

### R4. Verified statements

- **Unchanged statements.** The diff against `ef14cfe` changes no theorem, lemma, proposition, corollary, remark or proof, and it leaves l. 203 (the fixed-depth caveat) unchanged. The following therefore stand exactly as verified in `targets/chemotaxis-bound/AUDIT.md` and checked in §1 of this audit:
  - Theorem A: \(4.5\cdot10^{-4}\gamma^{1/2}/T\) and \(4.9\cdot10^{-3}\gamma^{1/4}T^{-1/2}\) at time T, for γ ≥ 10⁸ and \(1\le T\le10^{-4}\gamma^{1/2}\);
  - Corollary B(b), with the corrected alternative hypothesis;
  - Proposition C, at fixed depth with \(40\delta^{-2}\);
  - Theorem D and Corollary E, \(L^2/(82\gamma)\).
- **Changed passages.** These only qualify claims, as asked:
  - the abstract's τ_C claim now carries a hypothesis under which Theorem D(i) applies;
  - l. 193, l. 572, l. 577, l. 587 and l. 602 weaken numerical or heuristic claims;
  - item (f) replaces "as Proposition C predicts" by "consistent with".
- **Nothing strengthened.** No claim was strengthened. The optional (o1) and (o2) were declined so that the statements stay identical to the verified record, which is acceptable.

### R5. Compilation

- **Build.** I copied `main.tex` to `/tmp/rereview1/build` and ran `latexmk -pdf -interaction=nonstopmode main.tex`. Exit status 0; 13 pages, letter size.
- **Log.** No warnings, errors, overfull or underfull boxes, or undefined or multiply defined references. The only match for "warning" is the `infwarerr` package banner.
- **PDF metadata.** Author "Paata Ivanisvili"; Creator and Producer empty.
- **Comparison.** The `pdftotext` output is identical to the shipped `main.pdf`, and the files have the same size (524236 bytes). The binaries differ in only 64 bytes, all in the CreationDate, the ModDate and the document /ID.
- **Rendering.** Every changed passage renders correctly in the extracted text.

### R6. Optional remarks (not required)

- (r1) **l. 522, "the two errors nearly cancel".** At γ = 10⁶ the changes are +0.24% and −0.16%. Additive extrapolation leaves about −0.08% for the reported value, or about −0.10% if both errors are second order. "partly cancel (net about 0.1%)" would be more exact. The value stays within item (a)'s 0.1% of solver (I) either way.
- (r2) **Abstract.** The τ_C claim leaves implicit the other hypotheses of Theorem D: radial data, L ≥ 8, \(\rho_1(\cdot,0)=0\) on \(B_{L/2}\), \(\supp\eta\subset B_2\) and γ ≥ 1. This is acceptable in an abstract, since the theorem states them.
- (r3) **Solver (II) point values.** These are maxima over the ray θ = 0 with 0.3 ≤ r ≤ 1.2, as stated in `README.txt` and `run_table1_point_II.py`; solver (I) also uses θ = 0. The solver paragraph could say so. No number is affected.
