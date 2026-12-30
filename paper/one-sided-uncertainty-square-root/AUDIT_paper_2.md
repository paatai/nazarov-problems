Curated by Paata Ivanisvili

**VERDICT: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1 (one sentence), cosmetic 3. All theorems, lemmas and constants are correct as printed.
File read: `paper/one-sided-uncertainty-square-root/main.tex`, version 0.9, md5 e551d4ba2022dc0fb9f46b33a9dea891 (commit 69e1e028d, 13 pages). Started Wed Dec 30 2026, 1:14 AM PT; finished 1:26 AM PT.

# Paper audit 2: "A one-sided uncertainty principle for decay in distribution, II: induction over corners" (N130)

I have taken no part in N130. I did not open `n130_AUDIT_paper_sqrt_1.md`. I read every line of `main.tex` and derived every step and every constant again; in the PDF I checked numbering, references, the figure and the layout.

## 1. Statements

| Statement | Result |
|---|---|
| Theorem 1.1 (uniqueness), C_* = 3c^{−1/2} | VALID |
| Theorem 1.2 (log²M), c = 1/(32C_1²) | VALID |
| Corollary 1.3 (a); (b), the border case (one reader before) | VALID; VALID |
| Theorem 1.4 (clean corners), for all A_0, B_0 ≥ 0, and its "Consequently" | VALID |
| Theorem 1.5 (removal with √(ab); one reader before) | VALID |
| Lemmas 2.1, 2.2, 2.3, Theorem 2.4, (S1), (S2) | VALID |
| Proposition 3.1 (new combination: duality, φ, vertical line) | VALID |
| Proposition 3.2; Lemma 3.3 (one reader before) | VALID; VALID |
| Lemma 4.1, Proposition 4.2 (A), (B), (C), Lemma 4.3 | VALID |
| Proposition 5.1 | VALID |
| Remarks 6.1–6.4, statements of Section 1.3 | VALID |

## 2. The points of STATUS.md

1. *Theorem 1.5, Lemma 3.3.* With V = e^{2πisx}u ∈ H², |e^{−2πisz}| ≤ e^{2πs·6a} in the half-strip; harmonic measure 1/2 − 1/(6π) = 0.4469 > 7/16; 12·17π = 640.9 ≤ 641; 7/16 − 641/3200 = 0.2372 ≥ 0.23. The first norm at (T, 0) follows from the second norm at (T, S), because P_{>S}f has no frequencies below S and is small on (−∞, T) outside of E, and T is good for E.
2. *Proposition 3.1.* ∫A_LφO_Lv_L = 0 for A_L, φO_Lv_L ∈ H²; |φO_L| ≤ ε on e_L ∪ ℝ₊; the exponents 1 − 3γ − 1/31 ≥ 0.847 > 0.84, 0.84·31/32 = 0.8137, 0.81 − 1/2 > 1/4. The point 0 does no harm in Lemma 2.3: the contour stays at the height η > 0, and k(·+iη) → k boundedly on ℝ₋.
3. *Proposition 4.2 (A).* (4.2) uses only (T′, S) and (T, S′), since ‖P_{<S′}(f 1_{<T′})‖ ≤ ‖P_{<S}(f 1_{<T′})‖; T′ = −∞ or S′ = −∞ is allowed.
4. *Induction.* The δ of the corner (T_i, S_j) is at most δ_{k−1}; M_k ≥ 32^{−k}M − 2 log(3C_3); C_1 is chosen after C_3. No circle.
5. *Lemma 4.3.* A point is good if and only if φ(x) = min over (−∞, x]. Infinitely many pieces and A_0 = 0 are covered; n ≤ 1 + 2a/a_*.
6. *Proposition 5.1.* m_k → e^{−2π} pointwise and |m_k| ≤ 1; θ_k log|S_k| → 0 and θ_kN_k → ∞.
7. *Corollary 1.3 (b), Remark 6.3.* √(ab) = s(B^{1/p}B′^{1/q})^{−1/2}; the wave packet loses at most 2e^{−π}.

## 3. Necessary changes (old text, new text)

**1 (minor).** *After Proposition 3.1, line 325.* False as printed: E must be sparse at 0, and this is a condition on the pieces near 0.
Old: `There is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.`
New: `Apart from the sparseness of $E$ at $0$, there is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.`

**2 (cosmetic).** *Section 1.3, line 148.* The word "admissible" is not defined in this paper.
Old: `Every admissible $C$ in (Q1) is at least $4\pi^2$ \cite{SOU}.`
New: `Every constant $C$ as in (Q1) is at least $4\pi^2$ \cite[Corollary~4(iv)]{SOU}.`

**3 (cosmetic).** *Proof of Lemma 4.3, dense step, line 521.* Two reasons are missing.
Old: `Then $T_{i-1}>-\infty$, and there are no good points in $(T_{i-1},T_{i-1}+s)$ for some $s>0$.`
New: `Then $T_{i-1}>-\infty$, because there are good points arbitrarily far on the left and $|E\cap(-\infty,x)|\to0$ for $x\to-\infty$. Since $|E\cap(T_{i-1},x)|\le a_*$ for $x$ close to $T_{i-1}$, there are no good points in $(T_{i-1},T_{i-1}+s)$ for some $s>0$.`

**4 (cosmetic).** *Proof of Theorem 1.4, line 535.* Proposition 4.2 needs δ ≤ 1.
Old: `because both earlier corners have the index sum $k-1$.`
New: `because both earlier corners have the index sum $k-1$; and $\delta_{k-1}<1$ if $M_{k-1}\ge3200\,ab$.`

## 4. Sheet N130 (md5 0b2122b46265879addb1157c7a86fb6b)

Theorem B, Theorem C and Corollary D agree with Theorems 1.2 and 1.1, Theorem 1.4 and Corollary 1.3 (a): same hypotheses, same ranges (17a, 17b, M ≥ exp(C_1(1+√(ab)))), same conclusions. The status line, the example and the list of open questions agree with Section 1.3. The remark "even with every constant C_* > 0" is correct. Two additions are possible after the paper audits:
- after "Theorem~R is not contained in Theorem~C, because there the frequencies are cut at $0$.": `It holds, however, with $\sqrt{ab}$ in place of $ab$ \textup{(}Theorem~1.5 of the second paper\textup{)}.`
- in Corollary D the border case (Corollary 1.3 (b) of the paper).

## 5. Optional improvements

1. After "(b) is the border case $\frac1p+\frac1q=1$" (line 107): `Both of these cases are now contained in (a).`
2. After Theorem 1.2: Theorem 1.1 of the first paper now holds with every positive constant in place of its C_*, because √(ab)/(ab) → 0 (this is on the sheet, not in the paper).
3. The macro `\cH` is not used.

## 6. Own tests

- *Lemma 4.3:* the construction was run on 4000 random sets of unit cells, where all good points can be found exactly. n ≤ 1+2a/a_* always; the largest value of (n−1)a_*/a was 1.47.
- *Step 4 of Proposition 3.1:* the sum of 1/k over τ/2 ≤ k ≤ τ has the maximum 3/2, at τ = 2.
- *Lemmas 3.3 and 4.1 (a):* Fourier transforms on a long period, random functions and sets, 300 attempts (sets that are not sparse at 0 were skipped); the right side was always larger than the left one, by a factor of at least 5.

## 7. Sources

*Opened:* Treil–Wick, arXiv:1208.3410, (1.1): ‖g‖ ≤ Cδ^{−2} log(1/δ) for δ ≤ 1/2, as quoted; the first paper [OSU] (Theorems 1.1, 1.2, 1.4, Corollary 1.3, Propositions 3.1, 4.1, Sections 3 and 4, Remark 7.2), [SOU], [SHARP], [OSM]: quoted correctly. Remark 6.2 follows from [SOU, Corollary 4(iv)]: a constant C < 4π² that is not admissible gives the lower limit 2/C.
*Not opened:* Nazarov 1993 (the archived file cannot be reached from this machine; the quotation agrees with the sheet and with [OSU]), Demange, Bonami–Demange, Morgan, Carleson, Rosenblum, Tolokonnikov, Trent, the history of the corona problem. Volume, issue and pages agree with Crossref where it has an entry (not found there: Bonami–Demange, the history of the corona problem as a chapter, and the number 119 for Demange).

## 8. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is as required; no other names of companies or products, no e-mail address; no undefined reference, every bibliography item is cited; no line leaves the text block. I could not compile the TeX file here.
