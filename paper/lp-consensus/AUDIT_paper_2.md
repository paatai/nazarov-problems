# Audit of `paper/lp-consensus/main.tex` (Paper Auditor #2)

**Paper:** "Consensus times of asynchronous ℓ^p-energy minimization are not monotone in p" (main.tex / main.pdf, 14 pp.)

## VERDICT: PASS WITH MINOR REVISIONS

All theorems and proofs are correct. I recomputed every constant, and none of the issues below affects any theorem. Theorems A and B answer Amir–Nazarov–Peres Question 6.1 in the negative, exactly as the question is posed.

### Required changes

1. **Line 329 (proof of Thm A(ii)), numerical slip.** The text says "\(2^{-\sqrt n/2}(\ln(16n)+1.001)\) … is smaller than \(1.857\cdot10^{-4}\) at \(n=1000\)". This is false: the value is \(1.85748\cdot10^{-4}\), which is larger than \(1.857\cdot10^{-4}\). Replace \(1.857\) by \(1.858\) (or \(1.86\)). The conclusion \(\E\tau_2(\epsilon)\le1.0002N\) is unaffected.
2. **Line 506 (Section 5, Broom), inaccurate claim about simulations.** The sentence "For \(p=2\), every run (up to \(n=10^6\)) had \(\tau_2(\frac14)\le T_1\) and hub values at most \(0.233\)" fails at small \(n\) in independent simulations.
   - At \(n=250\), the hub exceeds 0.233 in about 1% of runs: 1.11% of 20 000 runs (maximum 0.279) in one simulator, and 0.92% of 4000 runs (maximum 0.256) in the plain per-vertex reference. In 0.15% of runs, \(\tau_2>T_1\).
   - With the 400 runs of Table 1, at least one such run occurs with probability about 98% (97–99% depending on which exceedance rate is used).
   - At \(n=10^3\), about 0.1% of runs exceed 0.233 (maximum 0.2514 in 9600 runs; maximum 0.2346 in 2400 reference runs).
   - At \(n=4000\), no run exceeded 0.233 (maximum 0.2305 in 4000 runs).

   Restrict the range of the claim (for example, "for \(4000\le n\le10^6\)"), or report the observed maxima and exceedance frequencies for each \(n\).
3. **Lines 73 and 84, ambiguous "Question 6.1".** The paper's own open questions in Section 6 are auto-numbered Question 6.1–6.4. So "(called \(n\) in Question 6.1)" and "Theorem A answers Question 6.1 in the negative" can be read as pointing to the paper's own Question 6.1 ("other fixed triples"), which Theorem A does not answer. GPZ's Question 6.1 is also mentioned (line 137). Write "Question 6.1 of [1]" at these two places, or rename the paper's own questions (for example, "Problem 6.1–6.4").
4. **Line 516 (Table 1, row \(n=4000\)), please re-check.** The paper reports \(\E\tau_3(\frac14)/N=315\pm24\) and ratio 41.8. Two independent simulators of mine give \(240.4\pm10.5\) (800 runs) and \(235.7\pm10.4\) (800 runs). Including a further 200-run batch (\(245.5\pm21.5\)), about \(239\pm7\) and ratio about 32.5. That is a gap of about \(3\sigma\). Every other entry reproduces within about \(2\sigma\). Re-run this row; if 315 is confirmed, no change is needed. The quoted exponent \(n^{0.69}\) could then shift slightly: my data give about \(0.66\) over \(250\le n\le16000\). This affects evidence only; no proof uses it.

### Optional suggestions
- **Line 282 (Lemma 3.7):** require \(1\le k_1\le k_2\). With \(k_1=0\), the last term of \(\Pi\) divides by \((1-q^{k_1})^2=0\). The proof only uses \(k_1=\lceil\alpha N\rceil\ge1\).
- **Line 356 (Section 4.1):** "original" is defined only for \(t\ge s_1\), but \(K(t)\) and \(K_1(t)\) refer to time \(t-1\), and \(t=s_1\) is used. Say explicitly that \(K(s_1)=n\) and \(K_1(s_1)=k'\).
- **Line 452 (Prop 4.8, Step 4):** "\(s_1\le0.1N\le T\)" uses \(T\ge\lfloor0.1N\rfloor\). This holds because \(n>K_3^*\) gives \(T\ge6N\); say so.
- **Line 127 (Section 1.3):** "the first centre value is \(m_p(1/n)\)" holds on the event \(A\) (centre chosen before leaf 1). Add that qualifier.
- **Line 504 (Section 5, Star):**
  - Give standard errors for the versions (i)/(ii) values, since the section says all ± values are standard errors.
  - Explain why the fits use \((\frac14,1+3\ln n)\) and \((\frac1{4\sqrt n},3)\) rather than the theorem's parameters.
  - "(with the hub started at 0)" is the default for \(g_0\); consider rephrasing.
- **Line 186 (Remark 2.4):** the continuous-time statement is in ANP Section 1.4 ("Background and history"); "[1, Section 1]" is correct but imprecise.
- **Line 573 (bibliography, GPZ):** the title used is the arXiv listing title (still current for v2). The v2 PDF itself is titled "Sharp polynomial convergence rates for ℓ^p-relaxation on graphs with boundary". Consider noting this.
- **Harmless looseness:**
  - Line 316: "\(-5.01\)" could be "\(-5.002\)".
  - Line 457: \(\Prob(\cJ^c)\le\Prob(J\ge32)\) could use 33.

---

## 1. Correctness (line by line, constants recomputed at 50-digit precision with mpmath)

### Preliminaries
- **Lemma 2.1:** parts (a)–(g) are correct. I also checked formulas (e) and (f) numerically for several \((m,p)\) and \((c,r,A,p)\).
- **Lemma 2.2:** correct; parts (a)–(c) follow from Lemma 2.1(a),(d),(b) as stated.
- **Lemma 2.3 (coupon-collector lower tail):**
  - \(\E[X(X-1)]=s(s-1)(1-\tfrac2N)^j\le s(s-1)q^{2j}\), so \(\operatorname{Var}X\le\E X\), and Chebyshev gives the bound. Correct.
  - Exact inclusion–exclusion for \(N\in\{5,10,30\}\) and many \((s,j)\) gives a maximum of 0.342 for the ratio of the probability to the bound.
- **Remark 2.4:** the Wald argument is correct, and the ANP statement \(\E\tau^{\rm cont}=\E\tau/n\) is confirmed.

### Star (Theorem A)
- **Lemma 3.1 and Prop 3.2:** correct. They use \(\ln(1/q)\ge1/N\) and \(t_0\le N\ln B+1\); the tail sum is at most \(N\).
- **Lemma 3.3:** correct.
  - \(\Prob(A)=\frac12\) and \(\Prob(K\ge j)=2^{-j}\) follow from fair coin flips restricted to steps choosing \(o\) or \(\ell\).
  - The induction \(c_j\le\bar c_j=1-(1-v_1)^j\) is correct.
- **Prop 3.4:** correct.
  - At \(\sigma_\ell\) all values lie in \([0,\bar c_K]\subseteq[0,K/n]\).
  - \(\Prob(K>\epsilon n)\le2^{-\epsilon n}\), \(\E\sigma_\ell=N\), and the energy is monotone.
- **Lemmas 3.5–3.7:** correct.
  - The frozen groups \(H\) and \(Z\) are correctly identified.
  - The identities \(\frac1a+\frac1b=\frac1m\), \(q^{-j}\le e^{j/n}\), and the geometric-sum step leading to \(n\ln m-ne^{1/n}\ge n\ln m-n-2\) all hold.
  - Independence of \(A\in\cF_{\sigma_o}\) from \((w_j)\) is used correctly.
  - The Chebyshev bounds for \(Y_{k_1}\) and \(Y_{k_2}\) are correct, as is the identity \(n-h=\E Y_{k_1}+\frac{n-1}2(1-q^{k_1})\).
  - Exact checks of Lemma 3.6, comparing \(\E\min(R_H,R_Z)\) with the bound for \((n,a)=\)(30,10), (60,20), (100,50), (100,10), (200,60), (300,150): 78.5 ≥ 24.9, 195.0 ≥ 93.4, 384.9 ≥ 219.9, 285.2 ≥ 117.7, 869.2 ≥ 545.5, 1474.8 ≥ 993.2.
- **Prop 3.8, recomputed constants:**

| claim | recomputed |
|---|---|
| \(0.8(\alpha+1)\le0.9786\) | 0.978515 |
| \(0.9786+20\cdot5^{1/1000}+80\le102\) | 101.0108 |
| \(0.6-102/999\ge0.4978\) | 0.497898 |
| \(\ln20+1\le3.9958\) | 3.995732 |
| \(\ln5+2\le4\) | 3.6094 |
| \(0.2489\cdot3.9958\le0.99456\) | 0.994555 |
| \(0.2489\cdot5.01\le1.247\) | 1.246989 |
| \(F(1000)>31\) | 32.067 |
| \(F'(1000)>0\) | 0.183 |

  - The explicit bound divided by \(0.1N\ln n\) is 1.047 at \(n=1000\) and increases with \(n\).
  - The liminf of \(\frac12\) is justified by letting \(\alpha\downarrow0\) and \(\beta\uparrow\infty\).
- **Proof of Theorem A:**
  - Version (i): \(\ln1000/\ln3=6.288>1\); \(e^{1/c}\le3\) gives \(v_1>\frac14\); \(2^{-250}(\ln64+1+\tfrac1{1001})=2.85\cdot10^{-75}\le10^{-70}\). Correct.
  - Version (ii): \(1+\sqrt{n-1}<2\sqrt n\). Correct. The bound at \(n=1000\) is \(1.85748\cdot10^{-4}\), not below \(1.857\cdot10^{-4}\) (required change 1). The log-derivative is negative for all \(n\ge1000\) (checked).
  - Ratio: \(0.1/1.0002=0.09998\ge0.0999\). Correct.
  - Asymptotic bounds \((\frac12-o(1))\ln n\) and \(O(\ln n)\): correct.
- **Remark 3.9:** correct; \(\min(\sigma_o,\sigma_\ell)\) is geometric with mean \(N/2\).

### Broom (Theorem B)
- **Lemma 4.1:**
  - (a) is correct: degree-1 vertices copy, degree-2 vertices average, and \(\deg o=n+1\).
  - (b) is correct by induction with \(M_t=\max_{s\le t}f_s(o)\).
- **Lemma 4.2:**
  - (a) is correct. Bristles chosen before \(s_1\) hold 0. A copy last chosen at \(r\in(s_1,t]\) holds \(y_i\) for some \(i\) at most the number of hub updates in \([s_1,t)\).
  - (b) and (c) are correct; exchangeability gives (c).
- **Lemma 4.3:** correct. It applies hypergeometric Hoeffding to the marked and the unmarked elements, then sums the geometric series over \(K\ge K^*\).
- **Lemma 4.4:** correct.
  - \(G_K\) is geometric with \(\Prob(G_K\ge j)=(K+1)^{-j}\) and \(\E e^{G_K/2}=K/(K+1-\sqrt e)\).
  - \(1/(2-\sqrt e)=2.846742<2.8468\).
  - \(g(2)=0.7841917<0.7842\), and \(g\) is decreasing (checked at \(g(3),g(4),g(10),g(100)\)).
  - The harmonic-sum bound holds.
  - The exact product for \(K^*=15540\) is 1328.3, far below the stated bound of 33 155.
- **Lemma 4.5:**
  - The energy drop per update is \((\mathsf Lf)(v)^2/d_v\), which gives \(g^\top\mathcal N^2g\ge\lambda_1g^\top\mathcal Ng\).
  - \(\sum d_vf^2=\frac1{4|E|}\sum d_ud_v(f(u)-f(v))^2\le|E|D\cal E\), so \(\lambda_1\ge1/(|E|D)\).
  - \(\osc^2\le D\cal E\) and \(\cal E\le|E|\).
  - Summing as in Prop 3.2 with \(N/\lambda_1\) in place of \(N\) gives the stated bound. For \(\Br_n\), \(D=L+1\) and \(|E|=n+L\). Correct.
- **Lemma 4.6:**
  - The dominating process \(h\) with the hub held at 1 is correct.
  - Duality gives \(\E h_t=(\E Q)^th_0\), the absorption probability of the lazy walk.
  - The jump chain's distance from \(z_L\) is \(|S_k|\), and absorption needs \(\max|S_k|\ge L\).
  - The reflection principle gives \(\Prob(\max_{k\le M}|S_k|\ge L)\le4\Prob(S_M\ge L)\), and Hoeffding's Theorem 2 with range 2 gives \(e^{-L^2/(2M)}\). Correct.
- **Prop 4.7 (\(\tau_2\) upper bound):** correct.
  - The averaging bound on \(y_j\), the two kinds of update (\(K\ge K_2^*\) on \(\cR^+\), and \(K<K_2^*\) with at most \(j_2-1\) such updates on \(\mathcal E_2\)), the induction to \(\le B\), and the bound \(\osc(f_{T_1})\le B\) all check.
  - \(\mathcal E_2\in\cF_{T_1}\), \(\E T_1\le N+N(\ln n+1)\), and the strong Markov step at \(T_1\) with \(C_{\rm cr}\) are correct.
- **Prop 4.8 (\(\tau_3\) lower bound):** correct.
  - Step 1: \(0.85\cdot0.22=0.187\); \(q^{\lfloor0.1N\rfloor}\le e^{-0.1+1/N}\); Chebyshev gives \(40/k\).
  - Step 2 (lock): \(a=0.2933512\), and \(\phi(a)=\gamma_3((1-a)^2+a^2)=0.0117081\) (exact identity checked). The bound is \(-\frac12K_3^*\gamma_3+\frac14=-155.15\); the exact value \(-K_3^*\phi(a)+a^2=-181.86\) is even more negative.
  - Step 3: \(M_3(0^{K+1},A^{n-K})\), with factors \(\beta\) and \(\beta_0\). Correct.
  - Step 4: the count of updates and \(\ln(1+x)\le x\). Correct.
  - Step 5: Lemma 4.6 with \(m=2T/N\), then Markov's inequality. Correct.
  - Union bound: suffix bound \(0.00498810<0.004989\); race bound \(0.00373113<0.003732\); the five events give \(P_3\). Correct.
- **Lemma 4.9 (monotone majorants), each piece re-derived:**
  - \(\bar B\) is decreasing (log-derivative \(\le0.541/n-1/(n+1)\)), and \(\bar B(n_0)=0.24098149\).
  - (C2b) chain: \(0.0008\sqrt{n_0}-4\ln n_0=62.35\); \((1+n_0^{-1/2})^{0.97}=1.0000048\); \(1/(1-e^{-0.0008})=1250.50\le0.01n_0^{0.485}=1386.75\); \(\ln16+1+\ldots=3.7726\le3.78\); \(1.5\ln n_0+3.78=40.40\le1.66\ln n_0=40.52\); final value \(5.40\cdot10^{-20}\le10^{-19}\).
  - (C3a): \(0.26019331\), margin \(1.93\cdot10^{-4}\).
  - \(\bar P_3(n_0)=0.07634158\), margin \(4.16\cdot10^{-5}\). Every piece of \(\bar P_3\) is increasing.
  - The paper's stated margins (\(1.9\cdot10^{-4}\) and \(4\cdot10^{-5}\)) match.
  - Independent check of the exact quantities, with all ceilings and floors, at about 7000 values of \(n\): \(n_0,\dots,n_0+1999\), 2000 random points in \([n_0,n_0+10^7]\), and 3000 log-uniform points up to \(4\cdot10^{16}\). Results: \(\max B=0.2409800\), \(\max\) (C2b) LHS\(/N=4.2\cdot10^{-20}\), \(\min\) (C3a) LHS \(=0.2601933\), \(\min P_3=0.0763416\).
- **Proof of Theorem B:** correct. \(0.05\cdot0.0763=0.003815\), and the ratio at \(n_0\) is \(27.72>27\).
- **Remark 4.11:** correct.
  - Test function: \(\mathcal E=L\). The denominator is at least \(2\sum_{i<L}i^2\) using \(L^2\le2(n+L)\), and \(2\sum_{i<L}i^2\ge L^3/2\) holds exactly for \(L\ge6\) (checked for \(L=1,\dots,9\)).
  - \(\lambda\le2/n\), the 4/3 argument, and \(\frac{\ln2}3(N/\lambda-1)\) all check.
  - The affine rescaling to Gan's \([-1,1]\) setting is correct.
- **Remark 1.3 (reverse comparison):** correct. \(\beta_{p_2}<\beta_{p_1}\) for \(p_1<3<p_2\) or \(p_1<p_2<3\), and the converse of ANP Theorem 1.2 holds for every update sequence.

No gaps were found in any proof. Simulations are used nowhere in the proofs.

## 2. Does the paper answer Question 6.1 as posed?
- **Verbatim check against the ANP source** (arXiv:2508.19411, which has only v1; local TeX `data/src/P142/main.tex`, line 2637):
  - The quotation is identical to the source except for fixing the source typo "\(f_0\)and" to "\(f_0\) and".
  - "Question 6.1" is the first numbered environment of Section 6 (it shares the theorem counter, numbered within sections).
  - The Section 6 sentence quoted on line 62 is verbatim (source line 2635).
  - "Theorem 1.2" is the correct number, since Fact 1.1 precedes it. Its statement (\(C_pn^{\beta_p}\log\frac n\epsilon\) for \(\epsilon\in(0,\frac12]\), and the converse \(\tau_p(\frac12)\ge\tilde c_pN^{\beta_p}\)) is reported accurately.
- **Logic:** the question asks for one absolute \(C\) that works for all \(n\), \(G\), \(f_0\), \(\epsilon\), and \(p_1<p_2\).
  - Theorem A gives counterexamples with ratio at least \(0.0999\ln n\to\infty\), using \([0,1]\)-valued profiles as in ANP and \(p_1<p_2\).
  - Theorem B shows that the comparison fails even with \((p_1,p_2,\epsilon)=(2,3,\frac14)\) fixed.
  - The paper's reading of the question (line 69), a separate comparison for each profile with the same \(f_0\) and \(\epsilon\) on both sides, is correct.
  - The answer is a negative answer to the question exactly as posed.
- **Prior answers:** an arXiv and web search found no earlier answer. Gan (2026) states explicitly that his Corollary 4.6 does not address the same-profile comparison.

## 3. Citations
- **[1] ANP:** title, authors, and arXiv number are correct, and only v1 exists. Theorem 1.2, Section 6, and Question 6.1 are correctly located.
- **[4] Gan:** arXiv:2609.03856v1 (2026-09-03) exists, single author C. Gan, title exact.
  - \(\mathsf T_p(G,\epsilon)=\sup_{f_0\in[-1,1]^V}\E\tau_p\) matches.
  - The statement of Corollary 4.6 (\(2\le p<\infty\), \(0<\epsilon\le\frac12\), factor \(C_p\log(en/\epsilon)\)) is exact.
  - The Section 9 quotation is verbatim.
- **[5] GPZ:** arXiv:2512.05424, v1 2025-12-05 and v2 2026-11-03. The listing title matches the bibliography entry (see the optional suggestion about the v2 PDF title).
  - The Section 6 sentence is verbatim; their [3] is ANP.
  - Their Question 6.1 is a worst-profile comparison, with \(T_p(G,B,\epsilon)=\sup_{f_0}\E\tau_p\), exactly as the paper describes.
- **[3] EPP:** Random Structures Algorithms 65(4) (2024), 857–895, confirmed via Crossref (doi:10.1002/rsa.21248).
- **[2] DeGroot:** J. Amer. Statist. Assoc. 69(345) (1974), 118–121, confirmed via Crossref.
- **[6] Hoeffding:** J. Amer. Statist. Assoc. 58(301) (1963), 13–30, confirmed via Crossref. The theorem numbers are used correctly: Theorem 1 for the \([0,1]\) case, Theorem 2 for \([a_i,b_i]\), and Theorem 4 for sampling without replacement.

## 4. Clarity and completeness
The paper is concise, self-contained, and complete. Every lemma used is proved, and the numerical conditions are verified by explicit monotone majorants rather than by grids. The only real ambiguity is the "Question 6.1" labelling (required change 3). Smaller points are listed under optional suggestions.

## 5. Writing rules
- The only author is Paata Ivanisvili: `\author` on line 38 and `pdfauthor`, confirmed by `pdfinfo`.
- Searching the TeX and the PDF text for company and product names (Grok, Cursor, OpenAI, Google, xAI, Anthropic, GPT, Microsoft, Wolfram, …) finds only the acknowledgment line (line 545): "This work was done with Grok Bot and Cursor agents."
- There are no other affiliations, e-mails, or thanks.

## 6. Compilation
- `cp -r` of the paper directory to `/tmp/audit2/compile/`, then `latexmk -pdf`: exit 0, 14 pages.
- The log has no warnings, no undefined references or citations, and no overfull or underfull boxes.
- The `pdftotext` output of the fresh build is identical to that of the shipped `main.pdf`, so the shipped PDF is current.
- Figure 1 and Table 1 render correctly.

## 7. Independent simulations (evidence only)
I used three independent implementations:
- **REF:** a slow per-vertex simulator with `scipy` `brentq` \(p\)-means.
- **IDSIM:** a numba simulator that stores value classes and replays segments exactly.
- **PLAIN:** a numba simulator with plain per-vertex arrays and full \(p\)-means over all neighbours.

They agree within about 1–2σ in every overlapping case. For example, on a star with \(n=20\), \(p=3\), \(\epsilon=0.1\): REF \(49.35\pm0.29\) and IDSIM \(49.09\pm0.07\). On a broom with \(n=30\), \(p=3\): PLAIN 263.5, IDSIM 264.5, REF 259.6.

**Star, setting of Theorem A:**

| n (runs) | \(\E\tau_2(\frac14)/N\) | (i) \(\E\tau_{p_2}/(N\ln n)\), \(c=1/\ln3\) | (ii) \(\E\tau_3/(N\ln n)\) | paper (i), (ii) |
|---|---|---|---|---|
| \(10^3\) (20 000) | 0.998 ± 0.007 | 0.585 ± 0.004 | 0.633 ± 0.004 | 0.588, 0.634 |
| \(10^4\) (4000) | 1.002 ± 0.016 | 0.569 ± 0.008 | 0.618 ± 0.009 | 0.567, 0.601 |
| \(10^5\) (400) | 0.999 ± 0.047 | 0.536 ± 0.026 | 0.561 ± 0.028 | 0.554, 0.585 |

- The observed ratios are 4.0–6.4, far above the proven \(0.0999\ln n\) (0.69–1.15), and consistent with \((\frac12+o(1))\ln n\).
- The fitted formulas are roughly reproduced:
  - At \(n=10^3\): ratio \(4.06\pm0.04\) against the fit's 4.11, and \(4.99\pm0.05\) against 4.83.
  - At \(n=10^4\): \(5.15\pm0.11\) against 5.26, and \(5.88\pm0.13\) against 6.03.

**Broom, setting of Theorem B (\(k=\lceil0.22n\rceil\), \(L=\lceil\sqrt n\rceil\)):**

| n | \(\E\tau_2/N\) (mine) | paper | \(\E\tau_3/N\) (mine) | paper |
|---|---|---|---|---|
| 250 | 4.62 ± 0.01 (16k runs); REF 4.60 ± 0.02 | 4.69 ± 0.07 | 25.8 ± 0.4; PLAIN 26.0 ± 0.4 | 27.1 ± 1.3 |
| 1000 | 5.98 ± 0.015 (8k); REF 6.01 ± 0.03 | 5.96 ± 0.07 | 75.2 ± 2.0; PLAIN 75.3 ± 2.0 | 78.9 ± 4.5 |
| 4000 | 7.36 ± 0.02 (4k) | 7.54 ± 0.10 | 240 ± 10.5; PLAIN 236 ± 10.4 | **315 ± 24** |
| 16000 | 8.75 ± 0.09 (200) | 8.56 ± 0.14 | 754 ± 101 (120) | 876 ± 152 |

- Every \(p=3\) run in the event \(\cA\) had \(\tau_3>T\) and \(f_T(z_L)=0\), at \(n=10^3\), 4000, and 16 000, as the paper states.
- The bound \(\E\tau_2\le N(\ln n+3)\) already holds in simulation at these \(n\).
- With the hub started at 0.22, \(\E\tau_3/N\) is 49.7, 175 and 628 at \(n=250\), \(10^3\) and 4000, a log-log slope of about 0.92 (paper: \(n^{0.93}\)). Fast runs become rare.
- The hub exceedances above 0.233 at small \(n\) are described in required change 2.

Scripts and outputs are in `/tmp/audit2/`: `constants.py`, `exact_checks.py`, `sim.py`, `sim_plain.py`, `refsim.py`, `run_*.py`, `*_out*.txt`.

---

# Re-review of revised version

**What I read:**
- the revised `main.tex` (57 161 bytes) and `main.pdf` (14 pp.);
- `REVISIONS.md`;
- the new `sim/` directory: `broom_sim.c`, `analyze.py`, `jobs.txt` and `summary.json`.

I compared `main.tex` with the version I audited (git object `73663aa`) using read-only `git diff`. The diff has 15 hunks. I did not read `/workspace/targets/` or `AUDIT_paper_1.md`.

## FINAL VERDICT: PASS

- All four of my required changes are made correctly.
- Every entry of the new Table 1 agrees with my independent simulations within 1.3σ, including a new check of the last row (\(n=64000\)).
- Apart from the two corrected decimals, no theorem, proof or constant changed, and no new error was introduced.
- The paper compiles cleanly.
- The remaining points (a–d below) are optional. They concern the wording and precision of the simulation summary in Section 5, which no proof uses.

## My four required changes

| # | Required change | Revised text | Status |
|---|---|---|---|
| 1 | Line 329: \(1.857\cdot10^{-4}\) was false | "…is smaller than \(1.858\cdot10^{-4}\) at \(n=1000\)". The true value is \(1.857478\cdot10^{-4}\). | Done, correct |
| 2 | Line 506: "every run had \(\tau_2\le T_1\) and hub values at most 0.233" | "hub values above 0.233 occurred in 1.1% of the runs at \(n=250\) and 0.1% at \(n=1000\) (maximum 0.292), never for \(4000\le n\le10^6\); \(\tau_2(\frac14)>T_1\) occurred only in 0.15% of the runs at \(n=250\)" | Done, and matches my data (below) |
| 3 | Lines 73 and 84: ambiguous "Question 6.1" | Both now read "Question 6.1 of [1]", and line 137 reads "Question 6.1 of [5]". The remaining mentions are "[1, Question 6.1]" (line 135) and "[5, Question 6.1]" (line 536); the paper's own questions are cited only by `\ref`. | Done; no bare "Question 6.1" remains |
| 4 | Table 1, row \(n=4000\) (315 ± 24) | Every row was re-run, with 40 000, 20 000, 40 000, 4000 and 400 runs and documented seeds. Row \(n=4000\) is now \(248.4\pm1.5\) with ratio \(33.73\pm0.21\). The power law \(n^{0.69}\) was replaced by local exponents. | Done, and agrees with mine (below) |

**Change 2: the author's figures and mine.** Hub values are for \(p=2\), with the maximum taken over \([0,\tau_2]\).

| n | author: hub > 0.233 (max); \(\tau_2>T_1\) | mine: hub > 0.233 (max); \(\tau_2>T_1\) |
|---|---|---|
| 250 | 423/40 000 = 1.06% (0.2923); 58 (0.145%) | 1.11% of 20 000 (0.279), 1.16% of 16 000, REF 0.92% of 4000; 30/20 000 = 0.15% |
| 1000 | 19/20 000 = 0.095% (0.2442); 0 | 29/20 000 = 0.145% (0.2501); earlier 0.13% of 9600 and REF 0.08% of 2400; pooled about 0.14% (0.12% including the author's runs). \(\tau_2>T_1\) in **1** of 20 000 (see b) |
| 4000 | 0/40 000 (0.2328); 0 | 0/12 000 (0.2305); 0 |
| 16 000 and 64 000 | 0 (0.2236 and 0.2202); 0 | 0 (0.2205 in 200 runs and 0.2199 in 400 runs); 0 |

The quantified sentence is accurate. The figures 1.1%, 0.1%, 0.292 and 0.15% are correct roundings of `sim/summary.json`.

**Change 4: the new Table 1 against my simulations.** Run counts are in parentheses. My \(\tau_3\) values pool two or three independent simulators (IDSIM, PLAIN and the new batches) where available.

| n | \(\E\tau_2/N\): paper / mine | \(\E\tau_3/N\): paper / mine | z for \(\tau_3\) | ratio: paper / mine | median \(\tau_3/N\): paper / mine |
|---|---|---|---|---|---|
| 250 | 4.621 ± 0.008 / 4.612 ± 0.011 (20 000) | 26.34 ± 0.13 / 26.28 ± 0.26 (10 000) | +0.2 | 5.70 ± 0.03 / 5.70 ± 0.06 | 11.8 / 11.8 and 11.4 |
| 1000 | 5.984 ± 0.009 / 5.975 ± 0.009 (20 000) | 75.8 ± 0.6 / 75.2 ± 1.4 (4000) | +0.4 | 12.67 ± 0.10 / 12.59 ± 0.23 | 19.3 / 19.3 and 20.9 |
| 4000 | 7.364 ± 0.006 / 7.370 ± 0.012 (12 000) | 248.4 ± 1.5 / 239.4 ± 7.0 (1800) | +1.3 | 33.73 ± 0.21 / 32.5 ± 1.0 | 43.4 / 42.4 and 42.8 |
| 16 000 | 8.73 ± 0.02 / 8.75 ± 0.09 (200) | 864 ± 18 / 884 ± 50 (520) | −0.4 | 99.0 ± 2.0 / 101 ± 6 | 101 / 128 |
| 64 000 | 10.08 ± 0.06 / 10.05 ± 0.06 (400) | 3270 ± 200 / 3500 ± 285 (240, new) | −0.7 | 325 ± 20 / 349 ± 28 | 481 / 720 |

- All \(\tau_2\) entries agree within 0.7σ, and all \(\tau_3\) entries within 1.3σ.
- **The author's explanation of the old row is consistent with my data.** The old row came from one unlucky batch of 200 runs of a bimodal, heavy-tailed quantity. The old code gives \(252.4\pm7.3\) on fresh seeds, and my \(239.4\pm7.0\) is 1.3σ from both that value and \(248.4\pm1.5\).
- **The fraction of slow runs (\(\tau_3>4\,\E\tau_2\)) matches.** It is 0.532 for both of us at \(n=16000\), and 0.563 (author) against 0.579 (mine) at \(n=64000\).
- **Event \(\mathcal A\).** In my new runs, all 39 runs in \(\cA\) at \(n=16000\) and all 29 at \(n=64000\) had \(\tau_3>T\) and \(f_T(z_L)=0\), as the paper states.
- **Derived statements in Section 5 recomputed from the table.**
  - The local ratio exponents \(\log_4\) of consecutive ratios are 0.576, 0.706, 0.777 and \(0.857\pm0.047\). This matches "increases from 0.58 to 0.86 ± 0.05".
  - All of these exceed \(\frac12\), which is consistent with the remark after Theorem B.
  - With the hub started at 0.22, the author gets 50.5, 173.6 and 646.7 at \(n\le4000\), and I get \(49.7\pm1.3\), \(175.1\pm4.6\) and \(627.9\pm24.8\). The weighted slope is 0.923, so "\(n^{0.92}\)" is correct as a fit; see (c).

## Other changes: no new errors
- **Line 473 (C2a):** \(\bar B(n_0)=0.24098149\ldots\) is correct; I computed \(0.2409814907\).
- **Line 316:** "provided that" in place of "if and only if" is correct, since only this direction is used.
- **Line 282:** "\(1\le k_1\le k_2\)" is correct; the proof uses \(k_1=\lceil\alpha N\rceil\ge1\).
- **Line 356:** "\(K(s_1)=n\) and \(K_1(s_1)=k'\)" is correct. It agrees with Lemma 4.2(a) and with \(y_1\) being computed from \(k'\) ones and \(n-k'+1\) zeros.
- **Line 452:** "(as \(T\ge6N\) for \(n>K_3^*\))" is correct. With \(K_3^*=15540\), \(\sqrt n>124.6\), so \(T=\lfloor0.05N\sqrt n\rfloor\ge\lfloor6.23N\rfloor\ge6N\ge0.1N\).
- **Line 127:** "if the centre is chosen before that leaf, its first value is \(m_p(1/n)\)" is correct; this is \(v_1\) on \(A\).
- **Line 186:** "[1, Section 1.4]" is correct ("Background and history").
- **Lines 45, 120, 135, 137:** wording only, and correct.
- **Removed claims:** the exponents \(2/(p_2-1)\) in Section 5 and the parenthetical "(simulations suggest …)" in Question 6.1. These are removals only, and the remaining sentences are correct and grammatical.
- **Table 1:** every entry is a correct rounding of `sim/summary.json`. Ratios use unrounded means. The paired standard error \(\operatorname{sd}(\tau_3-r\tau_2)/(\sqrt R\,\overline{\tau_2})\) is the standard delta-method error.
- **Bibliography:** only "preprint," was dropped; the entries are otherwise unchanged and still correct.

## Compilation and writing rules
- **Build:** `cp -r` to `/tmp/audit2/compile2/`, then `latexmk -pdf`.
  - The build exits with code 0 after three pdflatex passes and gives 14 pages.
  - There are no warnings, no undefined references or citations, and no overfull or underfull boxes.
  - All 22 fonts are embedded.
  - The `pdftotext` output of the fresh build is identical to that of the shipped `main.pdf`.
  - The seven-column Table 1 fits the text width, at the top of page 14.
- **Writing rules:**
  - The only author is Paata Ivanisvili (`\author`, and `pdfauthor` as reported by `pdfinfo`).
  - The only company names are in the acknowledgment line "This work was done with Grok Bot and Cursor agents." (line 545).

## Optional suggestions (none affects correctness)
- **(a) Line 506, placement of "(maximum 0.292)".** It follows "0.1% at \(n=1000\)", so it reads as the maximum at \(n=1000\). It is in fact the maximum at \(n=250\); the author's maximum at \(n=1000\) is 0.244. Suggested wording: "(maximum 0.292, at \(n=250\))".
- **(b) Line 506, "\(\tau_2(\frac14)>T_1\) occurred only … at \(n=250\)".** This is accurate for the author's runs (0 of 20 000 at \(n=1000\)), but the event is possible at \(n=1000\).
  - One of my 20 000 runs (seed 31007294) had a hub maximum of 0.2500588. At \(T_1=8102\) a bristle still held that value, so \(\operatorname{osc}(f_{T_1})>\frac14\) and \(\tau_2=12177>T_1\).
  - I confirmed this with an exact per-vertex replay of the same vertex sequence.
  - The combined rate is about 1 in 40 000, so the author's 0 of 20 000 is expected.
  - Suggested wording: "…at \(n=250\), and in none of the 20 000 runs at \(n=1000\)".
- **(c) "grows like \(n^{0.92}\)" (hub started at 0.22).** By `sim/summary.json`, a single power law has \(\chi^2=40\) on 3 degrees of freedom, and the local exponents rise: 0.89, 0.95, 0.96, \(0.99\pm0.04\). This is the same situation that led the author to drop \(n^{0.69}\) for the ratio. For consistency, state the local exponents. They also support the heuristic of Question 6.2 more directly, since it predicts exponent 1.
- **(d) The new median column.** For \(n\ge16000\) the median lies between the two modes, so it is very imprecise.
  - In my 400 runs at \(n=16000\), the 45%, 50% and 55% quantiles are 18, 128 and 347.
  - Bootstrapping my samples at the author's run counts gives 68% intervals of about 97–170 at \(n=16000\) (4000 runs) and 540–1300 at \(n=64000\) (400 runs). The 95% interval at \(n=64000\) is 354–1493.
  - So the paper's 101 and 481 are consistent with my data, but each is uncertain by up to a factor of about 2.
  - The medians are used only to show bimodality, and they do show it. Consider saying in the caption that they are imprecise, or adding the fraction of slow runs, which is stable and shows the bimodality directly: 0.44, 0.49, 0.52, 0.53 and 0.56 in `summary.json`.

The optional items from my first report that were not adopted (standard errors for the star values, the reason for the fit parameters, the v2 title of [5], and the harmless looseness) can stay as they are.

The re-review scripts and outputs are in `/tmp/audit2/`: `rereview_sims.py`, `rereview_sims2.py`, `replay_check.py`, `rereview_out.txt`, `rereview_out2.txt`, and `rr_n16000_p3.npy` and `rr_n64000_p3.npy`.
