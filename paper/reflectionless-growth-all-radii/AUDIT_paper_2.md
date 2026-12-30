Curated by Paata Ivanisvili

# Paper audit 2: growth of reflectionless measures at all large radii (N055, version 2)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 9 changes (7 minor, 2 cosmetic); they concern the surrounding text, not the theorems and estimates. All theorems, propositions, lemmas and corollaries are correct as printed. I read the paper from the last section to the first and derived every step; the two parts without a blind reconstruction (s = 2: Theorem 9.1 with Section 8; "no planes": Section 10) were read with special care and are correct.

Audited: `n055_paper_v2_audit_version/main.tex`, md5 53bb060f0770029f07cab1d441039993 (47 pages). Start: Wednesday 30 December 2026, 3:36 AM PT. End: Wednesday 30 December 2026, 4:05 AM PT. The report of the first auditor was not opened.

## 1. Object

`main.tex` 2225 lines, `main.pdf` md5 fbbbcd3b5c4f9cd77be5f8fc09ad380e. Own build (three runs): 47 pages, no warning, no overfull box, no undefined reference. Equation numbers below are those of this build.

## 2. All statements

| Statement | Result |
|---|---|
| Theorem 1.1, Table 1, (1.2) | VALID |
| Theorem 1.2 (Liouville theorem), k−1 < s ≤ k | VALID (Sections 7, 8) |
| Theorem 1.3 (no planes) | VALID (Section 10) |
| Lemma 2.1; (F1), (F2), (2.4) | VALID |
| Lemmas 3.1, 3.2 | VALID |
| Theorem 4.1 (a), (b), (c) | VALID |
| Propositions 4.2, 4.4, 4.8, 4.11; Lemmas 4.5, 4.7, 4.10, 4.12; Corollaries 4.3, 4.6, 4.9 | VALID |
| Lemmas 5.1, 5.2; Proposition 5.3 | VALID |
| Proposition 6.1, Corollary 6.2, Theorem 6.3 | VALID |
| Propositions 7.1, 7.3, 7.4; Lemmas 7.2, 7.5–7.9 | VALID |
| Lemmas 8.1–8.6 and the changes listed in Section 8.1 | VALID |
| Theorem 9.1; Lemmas 9.2, 9.3; Proposition 9.4 | VALID |
| Theorem 10.1, Lemmas 10.2, 10.3, 10.5, 10.7–10.12, 10.14, 10.15, Corollary 10.6, Theorem 10.13 | VALID |
| Remarks 6.4, 9.5, 11.1–11.3 | correct |

The seven points of attack in `STATUS.md`: 1. Section 3.3 below; 2. and 3. Section 3.9; 4. Section 3.8; 5. Section 3.7; 6. Section 3.4 (no circle: A_D is fixed by d, s before ε_*); 7. Sections 3.2, 3.3. No objection remains.

## 3. Proofs, section by section

### 3.1 Section 11 (Remarks)

Remark 11.1: own computation of max S_0: the intervals are (10.636, 11.364), (9.086, 13.914), (7.903, 18.097), (7.052, 24.948) for d = 20, 21, 24, 30, the maximum over l is at l = 0 in all of 1,440 pairs (5 ≤ d ≤ 40); for d = 19 the maximum is 0.958π. All numbers correct. Remark 11.2: g_1(4/3) = 4/3, limits 8/7 and 5/3 correct. Remark 11.3 correct.

### 3.2 Sections 10.1–10.5 (no planes; read with special care)

| Place | What I derived | Result |
|---|---|---|
| Lemma 10.2 | T → ∞ in Theorem 4.1(c); b ≥ 1+γ > 2γ; radii r ≥ 4R | correct (b ≥ b(d,s) checked in 3.9) |
| (10.2), Lemma 10.3 | T = 8n in Lemma 3.1; tails; bounds uniform in n and j ≥ j(n); Q = 0 by the cut-off f_R and radii with ν(B(0,2R)) ≤ 2^{s+1}ν(B(0,R)) | correct |
| (10.6)–(10.8) | direct | correct |
| Lemma 10.5 | field e·G_j ≥ E_0; radii ϱ_i; inner integral CM_i^{β'}, β' = (1−A)/(s−A); induction with Λ_2 = 1/β'+s | correct |
| Corollary 10.6 | contradiction argument, all three conditions | correct |
| Lemma 10.7 | all five steps: identity with p, p'; formula (10.11); 𝓔 ≤ C_Rω_n; Jensen for (10.12); equation for the limit, order 1+γ, polynomial of degree ≤ 1; Step 4 (split I_1+I_2, factor τ^{−1−γ}, C_ρ independent of τ); tilt of the plane, i > i_1 by α_1 < α_2 | correct |
| Lemma 10.8 | κ_e = −2γ−ε, range conditions of Proposition 7.1 | correct (Proposition 7.1: see Section 7) |
| Lemma 10.9 | entropy, Z(t) ≤ C_ε t^{−ε/4}, constant C in Cε log(1/t_0) independent of ε | correct |
| Lemma 10.10 | scaling of the Fisher integral, compactness | correct |
| Lemma 10.11 | (G1), (G2) by covering; (G3) by Lemma 10.10, overlap C(N_1); (N+1)η/4 ≤ ηN/2 | correct |
| Lemma 10.12 | order of the constants (Λ_0 depends only on m, γ); at most α_1N/64 bad scales, i ≥ N/2; condition (c) with I' = I_n+l−1; Ω_i ≤ ω_n | correct |
| Theorem 10.13, proof of Theorem 1.3 | iteration; hypotheses of Corollary 10.6 | correct |

### 3.3 Section 10.6 (Theorem 10.1), with Proposition 7.1 and Proposition 4.4

| Place | What I derived | Result |
|---|---|---|
| Beginning | (L1), (L3), (L2) with κ_- = −b from Lemma 10.3; scaling ν^ρ | correct |
| Lemma 10.14 | Corollary 10.6 with 2^{m+1}A_0; factor c^{−1}r^{1+γ} ≤ r^{1/2+γ} | correct |
| Lemma 10.15, Step 1 | compactness with [CI, Lemmas 6.1, 6.2], σ → m; c' between constants C(m,A_0) | correct |
| Steps 2, 3 | (n1)–(n3): exponents 10, 2s+κ, 2c_5; ν-bad pairs: χ(x)² = ψ_0^{12}, 0 < 2+κ+2c_5 < 4 | correct |
| Step 4 | transformation of ν^{x',r,c}, factor χ(x)/χ(x+rz); (ii) needs c_6/2+α_3/16 ≤ α_3/2; c ≥ c'r^{c_6/2+c_5} ≥ r^{1/2} | correct |
| Step 5 and the conclusion | order of the constants; Steps 1–3 of Proposition 7.1 with b_1 = b, −2γ is crossed; κ_2 > −2γ, κ_2 > 1−s | correct |
| Proposition 7.1 | hypotheses for all uses (n = k and n = m); (7.2) from (L3) for χ²X; V^χ difference; (7.3), b_1; absorption 12C_0/ϑ; induction | correct |
| Remark after it (hyperplanes) | (L1)–(L3) with A = λ = s−k+1 | correct |
| Proposition 4.4 | Step 1: the three terms of [CI, Lemma 4.1] for both signs of κ, kernel bound, Schur, Cauchy–Schwarz; Step 2: [CI, Proposition 6.3] uses only what is listed | correct |

Sections 10 and 11 are completely correct; Theorem 1.3 and Theorem 10.1 are VALID.

### 3.4 Section 9 (integer orders; the case s = 2 read with special care)

| Place | What I derived | Result |
|---|---|---|
| g_2, G_s | values for s = 2, 3, ≥ 4; g_2 > s/2 iff A < 2s/(s+4) | correct |
| First level | case t ≥ T^{5/6}: (5/6)(s−A_D) ≥ g_2(s,A_D) for A_D ≥ 2/5; (9.1)–(9.3); a_2 ≥ 0, α_1 ≥ −k a_2; norm of 𝐃 ≤ k a | correct |
| Lemma 9.2 | monotonicity, factor b², min(X+Y, CaR) ≤ X+min(Y, CaR) | correct |
| Regime (D) | t_3 ≤ T^{7/8} for s ≥ 2; S = t_3^{s+2}/t_2^{s+1}; (9.4), (9.5) with all exponents | correct |
| Lemma 9.3 | (a) at R = t_2 ≤ kT^{1−ε_*}; (b) exponent υ = ε_1/2, choice of r, (9.8) by interpolation of ar and Z, test field | correct |
| Proposition 9.4 | (9.9), (9.10), annulus, interaction with M ϱ_*^{−s}, far field; powers 2, 5, 7, 8, 9 of T^{ε_1} | correct |
| End of regime (F) | (D1)–(D4) with ε' = ε_1/2, ε_5 = 3ε_1; (9.11); two bounds for S; c_s = ½ (s = 2), 1 (s ≥ 3); 1+(s−A)/(2+A) ≤ s | correct |
| Choice of the parameters | A_D depends only on d, s and is fixed before ε_*; then g, λ, ε_4, ε_1 | correct, no circle |
| Remark 9.5 | 6/7 and ε_* > 1/6 | correct |

Theorem 9.1 follows from Theorems 4.1, 1.2 and Proposition 6.1 as claimed. VALID (given these).

### 3.5 Section 8 (Liouville theorem, s = k; used for s = 2: Theorem G2)

| Place | What I derived | Result |
|---|---|---|
| (8.1), changes (1)–(4) | principal values, factor κ/2, majorant with \|y\|^{−k}·min(1,\|y\|): l^{2−κ} and l^{−κ}(1+log l) | correct |
| Lemma 8.1 | kernel h (no even distribution δ-type of degree −k−1), three parts of the commutator | correct; [Cal] only quoted |
| Lemma 8.2 | f = −∫Δω_y dy; terms with 0, 1, 2 factors f; antisymmetry of 𝓡_j | correct |
| Lemma 8.3 | dyadic sum; powers of τ cancel, powers of 2: −½−κ/6 in i and in j | correct, uniform in κ |
| Lemma 8.4 | (8.2) from (L2) with κ_- = −6ζ; V' and V'', J_u(S); (8.4) ≤ Cσ^{−3ζ}; 3ζ < (1−κ_*)/2 | correct |
| Lemma 8.5 | absorption, γ_0 ≤ 1/6, order ζ after γ_0; Θ → 0 gives I ≤ C_{12}; (8.6) by scaling | correct |
| Lemma 8.6 | (8.7), div K = −\|·\|^{−k−1}; (8.8); γ_1 depends only on k, then κ_* | correct, no circle |
| End | (i) splitting with χ_{2ρ}; (ii) σ^{κ_*/3} and Θ_e(σ_j) → 0 | correct |

### 3.6 Section 7 (Liouville theorem, s < k)

| Place | What I derived | Result |
|---|---|---|
| Section 7.1 | see 3.3 | correct |
| Section 7.2 | α−κ_c = 2−α = 2β; max{1,κ_c} < κ_* < α; (7.6) | correct |
| Proposition 7.3 | Q_x = Q̃_x+q(x)I_x; factor κ'/2; I_x = cκ'(−Δ)^{κ'/2}q; e_κ ≥ cκ'²; kernel (7.10), majorant in three cases, degree −κ'; positivity from ℝ^{k+1} | correct |
| Lemma 7.5 | (g1), (g2), (7.13), (7.14), no atoms, linearization (degrees 0 and 1), local estimate v^{7/4} | correct |
| Proposition 7.4 | κ' ≥ ¼ by Jensen; κ' ≤ ¼ with \|l_i\| ≤ C_iκ'; I_κ ≤ C𝒲 | correct, c_7 uniform in κ |
| Lemma 7.6 | (7.16); m_1+m_2+m_3 = 1; weights | correct |
| Lemma 7.7 | (7.17) from 2s−2k+κ_- = −6ζ; (7.18); (7.19); C σ^{−2ζ} | correct |
| Lemma 7.8 | absorption and induction | correct |
| Lemma 7.9 | (7.23) for ν_σ; convexity; mean value inequality; V_σ = p_σ*V | correct |
| End | (7.25); exponent ½−2β+κ'_*/2 = (κ_*−1)/2 > 0 | correct |

Theorem 1.2 is VALID for k−1 < s ≤ k.

### 3.7 Section 6

| Place | What I derived | Result |
|---|---|---|
| Proposition 6.1 | choice of r_j, J_j^{s−λ} ≥ cT^{ε_4}; (6.3) at centres z on the support, \|z\| ≤ 2ϱr_j ≤ ½t_♯; mass near 0 (⅛𝔇_T(0,8r_j)); (6.4), (6.5); limit; (6.1) for the basic example | correct |
| Corollary 6.2, (6.6) | all cases (a), (b), (c); Theorem 10.1 only for s ∈ (4,d−3), d ≥ 12 | correct |
| Theorem 6.3 | g(s,A) decreasing, (6.8); choice of ε_0 before A in (ii); (D1)–(D4) with ε' = ε_1/2; exponent [s+A(s−1)]/(1+2A) | correct |

### 3.8 Section 5

| Place | What I derived | Result |
|---|---|---|
| Lemma 5.1 | (5.2) | correct |
| Lemma 5.2 | (i) 𝖲 = 0 a.e. on E; choice of r, (5.3), (5.4); all points used as centres have \|x'\| ≤ 2^{−13}T; first ε, then C_7 | correct |
| Section 5.3 | (5.6), α_i ≥ c_s a for i ≥ k_1+1; (5.7) | correct |
| Proposition 5.3 | annulus: 9/4 > 2; Ψ semiconvex; interaction, M T^{−s} ≤ at²/T; far field; order C_1, c_1, C_2 | correct |

### 3.9 Section 4 (density theorem; new form, no audited source)

| Place | What I derived | Result |
|---|---|---|
| Conditions (a) | s < 1+2k/3 for k = 2,…,6: s < 3, (3,11/3), (4,13/3) | correct |
| (F3), (F4) | compared with [CI, Lemmas 5.2, 7.1, Propositions 7.2, 7.3]: same formula, h(R) ≤ C m R^{−κ} | correct |
| Proposition 4.2 | (4.4) with Hardy (0 < 2−κ < 2); index j, (4.5)–(4.8); factor (4^κ/Γ)^j; absorption 2·4^L | correct |
| Corollary 4.3, case (a) | exponent −(s+4)+2+(s+1) = −1; A = (s−κ_-)/3 ∈ (0,1) | correct |
| Proposition 4.4 | see 3.3 | correct |
| Lemma 4.5 | (i) compact sets of pairs; (ii) a_l = (l−e)/2, M_1, M_2; bracket arctan(2η/e)−arctan(η/(1−e/2)); three regions; lower bounds | correct |
| (4.12), Corollary 4.6 | s−b/2 ∉ ℤ, s−b > 1; b ≥ b(d,s) used in Lemma 10.2 holds in both cases | correct |
| (4.13), (F5) | [SO, Theorem 1.3] opened | correct |
| Lemma 4.7 | (4.14)–(4.16) in both cases; c_0 = min{b,2−b}, 2 | correct |
| Proposition 4.8 | (4.17)–(4.19), far case, Q_{R_j}, absorption with Γ = 8^{2L+s+1} | correct |
| Corollary 4.9 | exponent −L+b+s+6; last term for R ≤ T^{1−ε}; h_{κ_-} in case (b) | correct |
| Lemma 4.10 | [PG, Lemmas 14.4, 14.12, (14.15)] opened; argument π/2−S_0(η); limit κ → s−1, the quotient tends to a positive number for \|ξ\| → ∞ (στ up to a factor for γ = 0); Young; general measures | correct |
| Proposition 4.11 | (4.21), (4.22); (4.23); Case 1: 2+2(s−2)+s+2−Λ_1 = 3s−Λ_1 ≤ 0; Case 2: εΛ_1/2 > s²+2sε | correct |
| Lemma 4.12 | bound for 𝒫_i, summation by parts, order N, γ | correct |
| Proof of Theorem 4.1 | (H1), (H2); three cases for s = 2, 3 with N ≥ 16 | correct |

### 3.10 Sections 3 and 2

(3.1)–(3.8), Lemmas 3.1, 3.2, (2.1), (2.4), Lemma 2.1 (with [PG, Lemmas 14.6, 14.7]): derived, correct.

## 4. Quoted results and credits

Opened: [CI], [PG], [SO], [AD] (project); [JN19], [JN18] (arXiv); [RUR] (web page of the DOI). Not opened: [Cal], [CC], [Eil], [Lan]; bibliographic data of [Cal], [CC], [Eil], [JN18], [JN19] agree with Crossref.

| Quotation | Result |
|---|---|
| [JN19, Question 10.4] | verbatim; Questions 1.2, Propositions 3.3 and 10.2: numbers and statements correct |
| [CI]: Theorem 1, Corollary 4, Theorem 7, (1.7), (1.8), (2.6), Lemmas 2.1, 3.1, 3.2, 4.1, 5.2, 6.1, 6.2, 7.1, Propositions 6.3, 7.2, 7.3, Sections 3.1, 3.3, 6.2, (3.5), (6.4) | all numbers and statements correct; hypotheses satisfied. In Proposition 4.4 the condition θ_ν ≤ 1 of [CI] is replaced by (4.10); it is used there only for absolute convergence |
| [PG]: (14.2), (14.15), Lemmas 14.4, 14.7, 14.12 | correct; see change 6 |
| [Eil], quoted after [PG, Section 14] | too strong for s near 5 and near d−3 (change 5) |
| [SO, Theorem 1.3] = (F5) | correct |
| [RUR, Sections 4–6] | correct: fractional energy, affine limit, tilted planes, for integers and Ahlfors–David regular measures |
| [Cal, Theorem 2] | only a pointer; the paper has its own proof |
| "exponents … larger than those that were known before for all large radii" | compared with [CI, Theorem 3(a)] (2k/(3s+3−2k)), [SO, Theorem 1.2] (2s/(s+3)), [PG, Theorem 1]: correct |
| "What stays open" | true, but incomplete: two companion papers prove that there is no nonzero measure for s slightly above many integers and slightly below d−1 (change 2) |

## 5. Numbers and own computations (evidence only; `n055_AUDIT_paper_v2_2_code/`)

- `phase.py`: the four intervals of Remark 11.1; for d = 19 the maximum of S_0 is 0.958π, so d ≤ 19 is confirmed independently of [PG, Lemma 14.7].
- `chk_theta.py`: Lemma 4.5(ii) for seven pairs (d,s): for e ≤ 0.05 Θ_l < π for l ≤ 7 and π−Θ_0 ≥ c·min(η,1) with c > 0; for d = 19, s = 10.5, e = 0.2 it fails, so the smallness of e_0 is needed.
- `chk_pos.py`: Proposition 7.3 for k = 2, seven pairs (s,κ), 84 test functions: 𝒯_κ(q)−e_κ𝓔(q) > 0 and e_κ/κ'² > 0 in all cases; the quotient in Lemma 4.10 is positive and tends to στ for γ = 0.
- `chk_142.py`: condition (14.2) of [PG] for κ close to s−1 (change 6).
- `chk_heat.py`: identity (8.7) for k = s = 2: both sides agree to 12 digits.
- By hand: g_1, g_2, G_s, c_s, all exponents in Table 1, (6.8), (9.5), (9.12).

## 6. Introduction, language, form

Abstract, Theorem 1.1, Table 1 and Section 1.4 say what is proved. First page and `pdfauthor` "Curated by Paata Ivanisvili"; the required sentence is there; no other names of companies or products, no e-mail address. No spelling mistake found. Three comment lines "% BLIND …" (143, 971, 1606) must be removed or changed when the reconstructions are finished.

## 7. Necessary changes (tested together: every old text occurs once; 47 pages, no warning)

Numbers 1–7 are minor, 8 and 9 cosmetic. They concern the surrounding text; no theorem and no estimate changes.

**1. Sections 1.2 and 1.5 (condition d ≥ 12 missing).** For d ≤ 11 the number b(d,s) is s−k+1, so (L2) is known with κ_- = −(s−k+1) also for non-integer s ∈ (4,d−3), and Section 10 is not needed. Table 1 and Section 6 have this right.

Old (line 142):

```latex
For non-integer $s$ between $4$ and $d-3$ we know (L2) only with exponents $\kappa_-$ close to $-2$, and we have to exclude planes of dimension $m=\lfloor s\rfloor$ in another way.
```

New:

```latex
For non-integer $s$ between $4$ and $d-3$, if $d\ge12$, we know (L2) only with exponents $\kappa_-$ close to $-2$, and we have to exclude planes of dimension $m=\lfloor s\rfloor$ in another way.
```

Old (line 167):

```latex
the Liouville theorem that is needed for non-integer $s\in(4,d-3)$. Theorem~\ref{t:main} follows
```

New:

```latex
the Liouville theorem that is needed for non-integer $s\in(4,d-3)$, $d\ge12$. Theorem~\ref{t:main} follows
```

**2. Section 1.3 (known results missing).** `reflectionless-below-codimension-one`, Theorem 1.1, and `reflectionless-near-integers`, Theorem 1.1 (both final) give more non-integer s without nonzero measures; for these s Theorem 1.1 is empty. The condition below is part of the one in the second paper (there also some pairs with min(n,d−n) = 4, 5).

Old (line 149):

```latex
For $1<s<\frac43+\eta_d$ with some $\eta_d>0$ there is no measure $\mu\ne0$ of this kind \cite[Theorem~1]{CI}. For most of the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}.
```

New:

```latex
For $1<s<\frac43+\eta_d$ with some $\eta_d>0$ there is no measure $\mu\ne0$ of this kind \cite[Theorem~1]{CI}. The same is true if $s<d-1$ is sufficiently close to $d-1$ \cite{BC}, and if $s$ is slightly larger than an integer $n$ with $2\le n\le d-2$ and with $n\le3$, or $n\ge d-3$, or $d\le11$ \cite{NI}. For most of the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}.
```

Old (line 2216):

```latex
\bibitem{AD} Curated by Paata Ivanisvili,
```

New:

```latex
\bibitem{NI} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of dimension slightly larger than an integer}, companion paper, 2026.
\bibitem{BC} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of codimension slightly larger than one}, companion paper, 2026.
\bibitem{AD} Curated by Paata Ivanisvili,
```

**3. Section 1.2, after Theorem 1.2 (precision).** For the Lebesgue measure the integral in (L3) does not converge absolutely.

Old (line 140):

```latex
For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), and the decay is necessary.
```

New:

```latex
For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), if the integral is read as the limit of the integrals over $\{|x-y|<R\}$ for $R\to\infty$; so the decay is necessary.
```

**4. Section 9.2 (precision).** The number A_D is used for the far fields of Lemma 9.2 and also for the basic example ("we use this for the basic example"). So C_𝔣 must be admissible for both.

Old (line 1622):

```latex
and for the constant $C_\ff=C_\ff(d,s)$ in Lemma~\ref{l:eff} below.
```

New:

```latex
and for the constant $C_\ff=C_\ff(d,s)$ in Lemma~\ref{l:eff} below, which we take so large that it is admissible also for the basic example.
```

**5. Section 4.5 (statement about [Eil] too strong).** For every d the form is still nonnegative for s slightly above 5; by [Eil], as quoted in [PG, Section 14], it fails for 5+ε < s < d−3−ε if d is large, for given ε > 0. This agrees with Remark 11.1.

Old (line 653):

```latex
and that this is false for $5<s<d-3$ if $d$ is large; see \cite[Section~14]{PG} for the translation.
```

New:

```latex
and that for every $\eps>0$ this is false for $5+\eps<s<d-3-\eps$ if $d$ is sufficiently large; see \cite[Section~14]{PG} for the translation.
```

**6. Section 4.5, proof of Lemma 4.10 (makes two sentences true).** Section 2.3 says that only the conclusion of Lemma 2.1 is used, "and not (2.3) itself", and Remark 11.1 says the same. But this proof uses (2.3) for [PG, (14.2)]. The conclusion of Lemma 2.1 is indeed enough for κ close to s−1, and only these κ are needed. Proof: Let x_0 = γ/2 and Θ = Θ(x_0+l/2; σ, τ−γ; η). Always Θ > 0. For l ≥ l_1 and for η ≥ η_1 we have Θ ≤ π/2, uniformly in small γ. For 1 ≤ l < l_1 and η ≤ η_0, Θ = O(η) ≤ π/2. For l = 0 and η ≤ η_0, Θ = arctan(η/x_0)+O(η) by Γ(z+1) = zΓ(z). For l < l_1 and η_0 ≤ η ≤ η_1, Θ → S_l(η) < π and arctan(η/x_0) → π/2 uniformly as γ → 0. So Θ < π/2+arctan(η/x_0) in all cases. (Numerically also for (d,s) = (20,9), (21,8), (24,7.5), (30,6.5), outside of (2.3): `chk_142.py`.)

Old (line 656):

```latex
By \cite[Lemma~14.4(a)--(c)]{PG} and \eqref{eq:C} the condition \cite[(14.2)]{PG} holds, and by \cite[(14.15)]{PG} and the remark after it
```

New:

```latex
For $\kappa$ close to $s-1$ the condition \cite[(14.2)]{PG} holds. Under \eqref{eq:C} this is \cite[Lemma~14.4(a)--(c)]{PG}. It also follows from Lemma~\ref{l:phase} alone, by continuity and compactness as in the proof of Lemma~\ref{l:mult}(ii); for $l=0$ and small $\eta$ the number $\Theta$ in \cite[(14.2)]{PG} is $\arctan\frac{2\eta}\gamma+O(\eta)$. So by \cite[(14.15)]{PG} and the remark after it
```

**7. Remark 11.3 (false for κ_- < 0).** For κ_- < 0, as in cases (b) and (c) of Theorem 4.1, (L2) admits a density that tends to infinity at small scales.

Old (line 2205):

```latex
It says that the density $r^{-s}\nu(B(x,r))$ is small at small scales, in the mean over $x$.
```

New:

```latex
It bounds the density $r^{-s}\nu(B(x,r))$ at small scales, in the mean over $x$; if $\kappa_->0$, it says that the density is small there.
```

**8. Section 9.1 (not exact).** In regime (D) the first thinness estimate (9.2) is used, in Lemma 9.2.

Old (line 1617):

```latex
In this case we do not use the geometry at all; we use only the density theorem at a suitable scale.
```

New:

```latex
In this case we do not need the thinness on a second level; we use only the density theorem at a suitable scale.
```

**9. Section 1.1.** (1+√17)/2 = 2.56155…

Old (line 92):

```latex
for $2<s<\frac{1+\sqrt{17}}2\approx2.561$
```

New:

```latex
for $2<s<\frac{1+\sqrt{17}}2\approx2.562$
```

## 8. Optional improvements

- **O1.** Lemma 4.5(ii): add "(numerically e_0 has to be small: for d = 19, s = 10.5 the value e = 0.2 is too large)".
- **O2.** Remark 11.1: add that for d = 19 the maximum is about 0.958π.
- **O3.** Lemma 10.2: say that |p| ≤ 2^{−13}T for large T, so that p is a centre.
- **O4.** Constants with the same name: C_7 in Lemma 5.2 and Lemma 10.7, C_8 in Proposition 5.3 and Lemma 7.6, C_1 in Theorem 1.2 and in Proposition 5.3, 𝖿 and 𝔣 in Section 6. Not wrong, but a list of notation would help the reader.
- **O5.** Section 8.5: say at the beginning that κ_* will be fixed after γ_1, and that γ_1 depends only on k.
- **O6.** Section 4.1: "the Liouville theorem in Section 7" → "the Liouville theorems (Theorems 1.2 and 10.1)".
- **O7.** Table 1: a note that the first row is empty for s < 4/3+η_d and for s slightly above 2 (change 2).

## 9. The sheet N055

The sheet (`problem.tex`, commit 50bea60e9) still describes version 1. When version 2 is final, these places have to be changed: line 39 (status text: "every non-integer s ∈ (1,3)", "for s = 2 with every b < 4/5, for s = 3 with every b < 1, and for s = 4 …", "Open: …"), the theorem added on 30 December 2026 (line 74 ff.), the list of open points (line 383: integers s ≥ 2 and non-integer s > 3; now open are only s = 3 and 5 < s < d−3, d ≥ 20), line 392 (audit records) and line 393 (18 pages, draft).
