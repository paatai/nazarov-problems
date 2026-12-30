Curated by Paata Ivanisvili

# Paper audit 1 of `paper/two-weight-general-kernels` (N017), version 0.91

**Verdict: ACCEPT WITH FIXES.** I derived every step again and found all theorems, lemmas and propositions right as printed. Four minor changes are necessary: one false inequality (a constant in (1.6)), two missing credits, one contradiction between the abstract and Section 1.8.
Text read: package integration/n017v2, main.tex md5 3cba0d8b09abbad214d9b5705bc10694 (1196 lines, 27 pages). Started Wed Dec 30 01:48:11 AM PST 2026, finished Wed Dec 30 02:27:26 AM PST 2026. Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of the second auditor was not opened.

## 1. Table of statements

Every step was derived again by hand (Section 3). VALID means: right as printed, with the printed dependence of the constants.

| Statement | Result |
|---|---|
| Theorem 1.1 (one-tailed A₂ constants and tests on polynomials) | VALID |
| Theorem 1.2 (a), (b), (c) (characterizations for p = 2) | VALID |
| Theorem 1.3 (i), (ii), (iii) (local tests and A_p) | VALID |
| Theorem 1.4 (degenerate kernels) | VALID |
| Theorem 1.5 (matrix measures) | VALID |
| (1.6), first inequality | FALSE as printed, VALID WITH FIX (factor ½, Change 1) |
| Lemmas 2.1, 2.2, 2.3 | VALID |
| Lemmas 3.1, 3.2, 3.3 (common point masses) | VALID |
| Lemmas 4.1 – 4.6 | VALID |
| Lemmas 5.1 – 5.4, Remark 5.5, Lemma 5.6 | VALID |
| Lemmas 6.1, 6.2, Propositions 6.3, 6.4 | VALID |
| Section 7 (end of the proof of Theorems 1.1, 1.5) | VALID |
| Propositions 8.1, 8.2, Lemmas 8.3, 8.4, Proposition 8.5 | VALID |
| Lemmas 9.1 – 9.3, Proposition 9.4, Lemmas 9.5, 9.6 | VALID |
| Section 10 (examples for Theorems 1.3(ii), 1.4) | VALID |

Issues: fatal 0, major 0, minor 4 (Changes 1 – 4), cosmetic 3 (O4, O5, O6).

## 2. Necessary changes (numbered: old text, new text)

All four are minor; no theorem, lemma or proof is affected. Every old text occurs exactly once in main.tex. The new version was compiled on a copy: 27 pages, no error, no overfull or underfull box, no undefined reference, abstract 1545 characters.

**Change 1 (minor, false inequality with a wrong constant). Section 1.2, (1.6), line 95; Section 8, line 815.** In 𝔗 the suprema over (a,b) of the two tests are taken separately; in 𝓑₀ the supremum is taken of the sum. So 𝔗 ≤ 2𝓑₀ is clear, but the printed 𝔗 ≤ 𝓑₀ is false.
*Example* (n = m = 1; for n ≥ 2 put it on a coordinate axis). First copy: w has N ≥ 100 atoms of mass 1/N next to 0, σ = ½δ₋₁₀ + ¼δ₁ + ½δ₁₀, k(x,y) = ε(x) for y = ±10 and −ε(x) for y = 1, where ε = ±1 alternates along the N atoms. Second copy: x and y exchanged, dilated by 100, far away. Between the copies k = 0; outside these finitely many pairs k is continued smoothly with compact support in {x ≠ y}, so k ∈ 𝒦(C₀) for some C₀.
(i) For a = 2, b = 100 the atom at 1 is cut off and T(1_Q) = ε on the atoms of w, Q = [−10,10]; the quotient is (1/(5/4))^{1/2} = (4/5)^{1/2}. The second copy gives the same for the dual test with a = 200, b = 10⁴. So 𝔗 ≥ 2(4/5)^{1/2} > 1.788.
(ii) Let (a,b) be given. On the first copy the first test is ≤ (4/5)^{1/2}, and 0 if a ≥ 11. If a < 11, the second copy is not cut off from below, the atom at distance 100 counts fully as soon as one of the far atoms counts, and the dual test there is ≤ 2^{−1/2} (one far atom alone). The other two tests are ≤ (12/N)^{1/2}, because ε alternates. A cube that meets both copies gives at most the larger of the two quotients. So 𝓑₀ ≤ (4/5)^{1/2} + 2^{−1/2} < 1.602.
`n017_AUDIT_paper_kernels_1_code/check_constant_1_6.py` (all intervals, grid of (a,b)) gives 𝔗 ≥ 1.788854, 𝓑₀ = 1.601534.
(1.6) is used in lines 815, 875 and 930, always up to constants; only line 815 repeats it.

Old (line 95):
```latex
\fT\le\cB_0\le\cB_d\le(1+\sqrt m)\,\fN .
```
New:
```latex
\tfrac12\fT\le\cB_0\le\cB_d\le(1+\sqrt m)\,\fN .
```
Old (line 815):
```latex
The upper bounds $\fT\le\cB_n\le(1+\sqrt m)\fN$ are contained in \eqref{eq:trivial}.
```
New:
```latex
The upper bounds $\frac12\fT\le\cB_n\le(1+\sqrt m)\fN$ are contained in \eqref{eq:trivial}.
```

**Change 2 (minor, credit). Section 1.7, line 179, and Section 1.8, line 188.** Tests on polynomials with the norm of p1_Q on the right are older than [LSVW]. Rahm, Sawyer and Wick propose them in [RSW, Section 4] ("the T1 testing conditions must be strengthened to testing polynomials times indicators"), and [RSW, Conjecture 16] says for n = 1: these tests, an A₂ condition and a "k-energy condition" imply the boundedness. The paper cites [RSW] only for the wavelets, and Section 1.8 credits the observation "one has to test on polynomials" to [LSVW].

(2a) Old (line 179):
```latex
Its consequences for kernels other than the Riesz transforms are not stated there. On the line,
```
New:
```latex
Its consequences for kernels other than the Riesz transforms are not stated there. Tests on polynomials, with the norm of $p\one_Q$ on the right-hand side, were proposed earlier by Rahm, Sawyer and Wick, who conjectured for $n=1$ that such tests, with the output restricted to $Q$, together with an $A_2$ condition and an energy condition of higher order imply the boundedness \cite[Conjecture~16]{RSW}. On the line,
```
(2b) Old (line 188):
```latex
This has two consequences, which were observed in \cite{LSVW}: the tails
```
New:
```latex
This has two consequences, which were observed in \cite{LSVW}, the second one already in \cite[Section~4]{RSW}: the tails
```

**Change 3 (minor, credit). Section 1.7, line 179.** The list of known T1 theorems for doubling measures omits [S19, Theorem 6]: smooth kernels, T bounded on the unweighted L², two doubling measures one of which is an A_∞ weight, one-tailed A₂ conditions and tests on indicators of cubes. [S19] is cited only for the passage from polynomials to indicators. (Theorem 1.2(c) is not contained in it.)

Old:
```latex
The passage from polynomials to indicators for doubling measures is due to Sawyer \cite{S19}.
```
New:
```latex
The passage from polynomials to indicators for doubling measures is due to Sawyer \cite{S19}, who also gives a $T1$ theorem for smooth kernels and two doubling measures one of which is an $A_\infty$ weight \cite[Theorem~6]{S19}.
```

**Change 4 (minor, contradiction inside the paper). Abstract, line 55.** The abstract says that the proof is independent of the proof in [LSVW]. Section 1.8 says that the coefficients a_{P,Q}, the rearrangement of the sum over the large cubes and two observations are taken from [LSVW]. The second statement is the right one.

Old:
```latex
Our proof is independent of theirs.
```
New:
```latex
Our proof takes some ideas from theirs, but the main part is different.
```


## 3. Section by section: derivations

**Section 2.** Lemma 2.1: (a) for x, y in different children S₁, S₂ of S, w(S₁)σ(S₂) ≤ C𝒜²ℓ(S)^{2n}; Σ_j 2^{jn}2^{−2jn} < ∞; (b) (w×σ)(diagonal) = Σσ({t})w({t}): correct. Lemma 2.2: correct. Lemma 2.3: the three cases cover all pairs x ≠ y, also x = z or y = z; u_iV_i ≤ C𝒜² (the part Q∖B_{i−1} is disjoint from B_{i−2}); Muckenhoupt's argument with u(z) = σ({z}) and V_{−∞} = lim V_i: correct.
**Section 3.** (3.1) by monotone convergence, constant 1. Lemma 3.1: (a) K²(ℓ_tℓ_{t'})^{2n} ≤ |t−t'|^{4n}; (b) L or L' works (repair of the hostile audit), checked with ½ℓ(K₀(L')) = L'/4; (c) greedy division into two parts with sums ≥ X/3; (d): correct. Lemma 3.2: ratio 1/16, |y−t| ≥ ½|s−t|, C₂ = 4ⁿ, Σ2^{−N_t} ≤ 2, final constant 4: correct. (3.5)–(3.7): correct. Lemma 3.3: the number of S ∈ 𝒲(y) is bounded because they are disjoint, have side ≥ c(n)ρ(y) and meet B(y,½ρ(y)); correct, also for y = t.
**Section 4.** Lemma 4.1, (4.2), Lemma 4.2(a) (at most one singleton splits off; 2·2^{ni} descendants), (b), (c) also for μ = w: correct. (4.5): correct, also for i = 1, 2, where the spacing of the hyperplanes is larger than L/8. Lemma 4.3 and (4.7): R/ℓ(P) = U2^{−γm−(1−γ)}, (n+1)(1−γ)−nγ = n+½, the powers of 2^κ have the exponent (n−β)/2 < 0, so C does not depend on κ: correct. Lemma 4.4(b): only pure derivatives are used; exponents 1/(2(n+1)²) and n+½: correct. Lemma 4.5: χ₀ = 1 on I^w × E for μ = σ; (4.11) for μ = w: correct. Lemma 4.6: ℓ(C) ≤ R/(16√n), |z−c_C| ≤ 2^{−(i−i₀)}R/32: correct.
**Section 5.** (5.1)–(5.7), Lemma 5.1 (q_P cancels because Σ_CZ(C) ≥ 4^{−n}q_PV(P)), Lemma 5.2, Lemma 5.3 (𝓛_P ≤ m̂_P for B = ½), Lemma 5.4 with (5.11) and the passage τ → 0 on ran μ̂(P), Remark 5.5, Lemma 5.6 (Σ_C m̂_C ≤ 4μ̂(P)+2^{1−ni}m̂_P ≤ 6m̂_P; 1+√i+(i−1) terms): every step derived again, correct.
**Section 6.** (6.1), Lemma 6.1 (Lemma 4.2(c) for S gives the factor C𝖠²; 2^{−(2n+1)m}), Lemma 6.2 (i₀ does not depend on I, the functions θ are defined on disjoint sets I^ν; (i₀+1)² ≤ C(κ+m)²), Proposition 6.3 (Step 1: g_P = g_Q−Σδ_S, (5.9) with B = C𝖡²; Step 2: (6.2) for a subcube S and φ = 1_{S^μ}p_c with the global m̂_P, as in the definition (5.6) of J_P with its last term), Proposition 6.4 (first sum: Σ b_{P,Q}(f_P−f_{P̂}) = Σ a_{P,Q}f_P; second sum: E_q ⊂ (G_*)^μ also for μ = w; (n+1)(1−γ) ≥ 1): correct.
**Section 7.** (7.1), (I) (near and far pairs, 2^{−(n+1)q}2^{nq}), (II), (III), the choice of κ and the absorption with N < ∞: correct; no constant depends on L, M, b or sup|k|. Theorem 1.1: the components of k_{a,b} are in 𝒦(C); tests on complex polynomials follow from real ones with the same constant, because the components are real: correct.
**Section 8.** Proposition 8.1 (Λ, Λ′, Steps 1–3), Proposition 8.2 (far part by Lemma 2.3 at the three points of Z; near part: |x−y| ≤ (9/2)λ ≤ s(x)/20, F₁, F₂, F₃; overlap 3·9 = 27), Lemma 8.3(a)–(d), Lemma 8.4, Proposition 8.5, proof of Theorem 1.2(a)–(c): correct, except the constant in "𝔗 ≤ 𝓑_n" (Change 1).
**Section 9.** (9.1), half-open cubes, Lemma 9.1 (Step 1: weak limits, 0 ≤ 1_{R_j}ν−ν_j ≤ 1_{∂R_j}ν; Step 2: rational cubes with the same faces in ∂𝕌; Step 3: convolution equation in log t; Step 4: h ∈ (v^*,1+v_*), (9.8), ρ_I−ρ_∅ = h(h#I−2Σv_i), the case v_i = 1), Lemma 9.2, Lemma 9.3 (Cases 1, 2; (p′−1)(p−1) = 1), Proposition 9.4, Lemma 9.5 (u_i for θ_i = 0, ±1; E supported in h/2 ≤ |y|_∞ ≤ h+ℓ/2 ⊂ Q_M; every x ∈ X_θ∩X lies in all R_l), end of (i) (last index j = i_{q+1}−1 by (9.11)), Lemma 9.6, (iii): correct.
**Section 10.** (ii): |k| ≤ 2^s2^{−j} on B_j′×B_j, |x−y| ≥ 2^{max(i,j)+1} for i ≠ j, Schur, first supremum ≥ (2t_j)^{−s}: correct, also for n = 1. Theorem 1.4: derivatives ≤ C_iλ_j^{i−j}; ratio λ_j^{1/2}(α_jβ_j)^{1/2}; |I| ≤ C_d(λ_jρ)^{−1}|G| sup|p|; λ_j^{−2j−1}u_j² = 1: correct.

## 4. Quotations and credits

The arXiv versions of all cited papers were opened (24 files, the versions cited where a version is given), except [LSSUT] and [L], of which only the abstracts were read; for [Mu] and [NTV03] the paper gives no arXiv number, and they were not opened. The three verbatim quotations (NTV08, NRTV13, SSU21) are word by word right.

| Place in the paper | Source | Result |
|---|---|---|
| Theorem 1.1 is contained in [LSVW, Theorem 3.1]; more general form; consequences for other kernels not stated there | arXiv:2612.32079v1, p. 13 | right (real kernels, approximation by polynomials (3.1), near cubes; A₂ there is the one-tailed constant; other kernels are only mentioned as a question) |
| what is taken from [LSVW]: coefficients a_{P,Q}, rearrangement, stopping by comparison of σ(P) with a weighted sum, cancellation of degree n, affine functions on the line | Sections 1.4, 3, 4, 10 | right |
| [LSVW, Lemma 2.1], main result with arbitrary measures | p. 1, p. 8 | right |
| [LSSW2, Corollary 5.5] (n = 1, real kernels, one-tailed A₂ and local tests) | arXiv:2612.37913v1, p. 43 | right |
| [SSU, Theorem 5] (elliptic and gradient elliptic, T1 with A₂ conditions) | arXiv:1607.06071v3 | right |
| [LW] uniformly full dimension includes doubling | Proposition 1.8 there | right |
| [Hy, Lemma 2.1], [S26, Lemma 3], [LT, Theorem 5.1], [LSU, Lemma 2.19], [SW, Theorem 2(1)], [SW2, Lemma 37], [ALS, Theorem 4], [SSU14, Remark 1], [SSU16, Section 4] | opened | right |
| [ALS, Section 5]: T1 conjecture for doubling measures and Stein elliptic kernels | p. 25 there | right |
| [AST23] announced, [AST24] weakened | arXiv:2111.06277 v4 and v5 | right (v5: weak type (2,2) implies strong type under one test) |
| [S19]: passage from polynomials to indicators | arXiv:1907.10734 | right, but incomplete: Theorem 6 there is a T1 theorem for doubling measures of which one is an A_∞ weight (Change 3). No conflict with "we do not know" for n ≥ 2: Theorem 3 there normalizes with σ(Q)^{1/2}, not with ‖p1_Q‖ |
| [RSW] | arXiv:1808.01223 | the wavelets are credited; **not mentioned:** Conjecture 16 there (n = 1: a k-energy condition, A₂ and tests on polynomials with the same normalization ‖p1_Q‖ imply boundedness). For α = 0, k ≥ 2 and one-tailed A₂ conditions it follows from Theorem 1.1 without the energy condition: the tests there are taken over Q only, but for n = 1 the part of T(p1_Q) outside Q is ≤ C𝒜‖p1_Q‖ by Lemma 2.3 at the end points of Q (Change 2) |
| [CT] device in Lemma 5.2 | arXiv:1508.01716, proof of the main lemma (cofactor formula) | right |
| [CLZ], [AST25], [AST26], [BCTW], [LSSUT], [L] | abstracts | right |
| [QL], [MC] (companions) | package, repository | the statements quoted are there |
| [Mu], [NTV03] | not opened | standard |

## 5. Comparison with the sheet N017

problem.tex, md5 18ff45911f2e1bf6a15a03184fa73f1b, 391 lines, read completely.

| Sheet | Paper | Result |
|---|---|---|
| Theorem 1 (H), (a), (b), (c) | Theorems 1.1, 1.2 | same hypotheses and constants |
| Theorem 2(i) | Proposition 8.1; second claim also Theorem 1.3(i), n = 1 | agree; the sheet says itself that the constant of the second claim is not explicit in the paper |
| Theorem 2(ii) | Proposition 8.2 | agree |
| Theorem 2(iii) | Theorem 1.3(ii), p = 2, s = n | special case, with another example on the sheet (checked) |
| Theorem 2(iv) | Theorem 1.4 | agree |
| Theorem 3 | Theorem 1.3 | agree |
| remark on matrix measures | Theorem 1.5 | agree |
| Theorem 4 | not in this paper (`two-weight-quadratic-tests-line`) | – |

The sheet defines 𝓑_d with two separate suprema over (a,b), the paper with the supremum of the sum. The two constants differ by a factor of at most 2, and all theorems hold for both. For the definition of the sheet 𝔗 ≤ 𝓑₀ is right, so Change 1 concerns only the paper.
*Verbatim statement:* both quotations, with footnote 1, agree word by word with arXiv:math/0702758 and arXiv:1202.2406. *Status text* ("drafts, paper audit pending") is right until the merger. *Suggestion for the integrator (not necessary):* add the two credits of Changes 2 and 3 to the sheet.
STATUS.md of the paper (md5 ace9d657c44af47997e40b36f279e260, state of 01:49 AM PT) and AUDIT.md of the target agree with each other about the blind reconstruction.

## 6. Formal points

- Author line, `pdfauthor` and the acknowledgments sentence are as prescribed. No company or product name elsewhere, no e-mail address.
- Own build: 27 pages, no error, no overfull or underfull box; 139 labels, none doubled, no undefined reference. The text of the committed main.pdf is identical with the text of my build. Five hyperref warnings come from the heading of Section 7.1 (see O5).
- 30 references, all cited, none missing. All 19 printed DOIs were compared with the Crossref data (title, journal, volume, year, pages): right. [SW25] has a DOI that is not printed (see O6).
- Abstract 1509 characters.
- Programs of this audit (evidence only), folder `n017_AUDIT_paper_kernels_1_code/`: `check_constant_1_6.py` (Change 1); `check_section5.py` (n = 1, random measures with very uneven masses, depth ≤ 8: the best constant in Lemma 5.1 is ≤ 1 and in (5.11) ≤ 1, up to rounding, in Lemma 5.3 ≤ 1.38, in Lemma 5.4 ≤ 1.31, no growth with the depth); `check_line.py` (n = 1, hill climbing for four kernels, common point masses, up to 32 points: 𝔑/(𝒜+𝔗) ≤ 0.58, no growth with the number of points). No sign against the paper.

## 7. Optional improvements

All six, together with Changes 1–4, were compiled on a copy: 27 pages, no warning of any kind.

**O1. Section 1.1, line 66:** the general T1 conjecture is stated in [LSU, Conjecture 1.17], with the Beurling transform among the main examples; [LSU] is already in the bibliography. It shows the reader what Theorem 1.2 contributes.

Old:
```latex
call it the ``original (still open) question about two weight estimates for the singular integral operators''. In this paper
```
New:
```latex
call it the ``original (still open) question about two weight estimates for the singular integral operators''. Lacey, Sawyer and Uriarte-Tuero conjectured in \cite[Conjecture~1.17]{LSU} that for all standard singular integral operators and all $1<p<\infty$ the boundedness is equivalent to an $A_p$ condition together with the two tests on indicators of cubes; for $p\ne2$ this is false \cite{AST25}, and for one Riesz transform the $A_2$ condition is not necessary \cite[Remark~1]{SSU14}. In this paper
```

**O2. Section 2, line 255:** readers will ask about sharp truncations. A short remark at the end of Section 2 is enough; no number of the paper changes.

Old:
```latex
The argument in (2) is Muckenhoupt's proof of Hardy's inequality with two measures \cite{Mu}.
```
New:
```latex
The argument in (2) is Muckenhoupt's proof of Hardy's inequality with two measures \cite{Mu}.

\begin{remark}\label{rem:sharp}
Theorem~\ref{thm:char} holds for sharp truncations as well. Let $\fN^\sharp,\fT^\sharp,\cB_d^\sharp$ be defined as $\fN,\fT,\cB_d$, but with the kernels $\one_{\{a<|x-y|<b\}}k$. Since $\chi(t)=\int_1^2\one_{\{t>s\}}\chi'(s)\,ds$, the operators $T_{a,b}$ are averages of operators with sharp truncations; so $\fT\le\fT^\sharp$ and $\cB_d\le2\cB_d^\sharp$. The difference of the two kernels is at most $C_0|x-y|^{-n}$ on $\{a<|x-y|<2a\}\cup\{\frac b2<|x-y|<b\}$ and vanishes elsewhere; so $\fN^\sharp\le\fN+C\cA$ by Lemma~\ref{lem:onescale}. In all cases of Theorem~\ref{thm:char} its proof bounds $\cA$ by the right-hand side.
\end{remark}
```

**O3. Section 1.7, line 181:** the three sources prove different things; [AST23, Lemma 10] (arXiv version 4), which the sheet cites, is missing.

Old:
```latex
see also \cite[Lemma~37]{SW2} and \cite[Theorem~4]{ALS} for global tests and doubling measures.
```
New:
```latex
for doubling measures see also \cite[Lemma~37]{SW2} (global tests), \cite[Lemma~10]{AST23} (norm inequality) and \cite[Theorem~4]{ALS} (global tests on Haar functions, gradient elliptic kernels).
```

**O4. Section 4.2, line 411:** continuous functions that vanish outside K₀ need not be dense if μ(∂K₀) > 0. The argument itself is right.

Old:
```latex
for a continuous $f$ compare with the function that is $f(c_P)$ on $P^\mu$ and $f(t)$ on $\{t\}$; and these $f$ are dense.
```
New:
```latex
for a continuous $f$ with compact support in $\{\dist(x,K_0)<\frac L8\}$ compare with the function that is $f(c_P)$ on $P^\mu$ and $f(t)$ on $\{t\}$; every $f$ that vanishes outside $K_0$ is a limit of such functions.
```

**O5. Section 7.1, line 780:** removes the five hyperref warnings (PDF bookmark).

Old:
```latex
\subsection{Proof of \eqref{eq:goal}}
```
New:
```latex
\subsection{Proof of \texorpdfstring{\eqref{eq:goal}}{(4.1)}}
```

**O6. References, [SW25], line 1193:** missing DOI (checked with Crossref).

Old:
```latex
J. Geom. Anal. \textbf{35} (2025), 44; arXiv:2211.01920
```
New:
```latex
J. Geom. Anal. \textbf{35} (2025), 44, \doi{10.1007/s12220-024-01858-5}; arXiv:2211.01920
```
