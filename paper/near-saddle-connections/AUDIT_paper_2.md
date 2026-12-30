Curated by Paata Ivanisvili

# Paper audit 2: `paper/near-saddle-connections` (N066)

Start: Wednesday 30 December 2026, 2:25 AM PT. End: Wednesday 30 December 2026, 2:40 AM PT.

## 0. Verdict

**ACCEPT WITH FIXES.** `main.tex` md5 1ef49c631d3f972132b8c2e7b417586b.

- Mathematics: I derived every proof again. All theorems, propositions, lemmas and the corollary are VALID as printed, with the printed constants. No fatal and no major issue.
- Necessary changes: 7 replacements for 6 issues, 2 minor (a credit; the word "precision" is not defined) and 4 cosmetic. No statement and no number changes.
- Sheet N066: two sentences about the paper should be corrected (Section 9). The other sentences agree with the paper.

## 1. Object

Branch `cursor/nazarov-48h-hunt-3ca5`, commit df0d7c180. `main.tex` md5 1ef49c631d3f972132b8c2e7b417586b (609 lines, version 1.0), `main.pdf` md5 656d09e343246f5e3abcaa9fbb18bf2b (14 pages, 7 references). The report of the first auditor was not opened.

## 2. Table of statements

| Statement | Proof | Verdict |
|---|---|---|
| Theorem 1.2 (many neighbours force thin saddles) | Section 3 | VALID |
| Proposition 1.3 (reduction to one estimate); "cannot hold with γ > 1" | Section 3 | VALID |
| Theorem 1.6 (price (Ce^{−2T})^m) | Sections 4–6 | VALID; R depends on D, K only |
| Theorem 1.7 (N_z^{D,K}) | Section 8 | VALID |
| Theorem 1.8 (no regularity) | Section 8 | VALID |
| Corollary 1.9 | Section 8 | VALID; the word "precision" in the sentence after it needs a definition (change 2) |
| Section 1.4 (what is missing) | from Proposition 1.3, Theorem 1.8 | VALID |
| Lemma 2.1, Lemma 2.2, Lemma 2.3, Proposition 2.4 | Section 2 | VALID |
| Lemma 4.2, Lemma 4.3 | Section 4 | VALID |
| Lemma 5.1, Lemma 5.3 | Section 5 | VALID |
| Lemma 5.2 | Section 5 | VALID; one reason is missing (change 5) |
| Lemma 6.1, bound (6.2) | Section 6 | VALID |
| Remark 6.2 | none | second sentence not proved (change 4) |
| Proposition 7.1, Proposition 7.2, Lemma 7.3 | Section 7 | VALID |

## 3. Proofs, section by section (own derivations)

### 3.1 Sections 1–4

| Place | What I derived | Result |
|---|---|---|
| (1.4), (1.5), (2.1), (2.2) | X = ζ − conj(F'/F) = −conj(G/F); Jacobian of G; det DX = −J/\|F\|², trace 2 | correct |
| (2.3) | F(ζ+x) = ϑ f_a(x) exp(xζ̄+½\|ζ\|²); coefficients of 1, x, x² | correct |
| Lemma 2.1 | {T > t} → B(e)∖{e} is a bijection with Jacobian e^{2t} | correct |
| Lemma 2.2 | Γ^{−1} ≥ 2/3, det Γ ≥ 2^{−m(n+1)}, ratio 3 per coordinate | correct |
| Lemma 2.3 | \|g_a(0)\|² ≤ (e/π)∫_{D(a,1)}; Lipschitz constant, variance ½, partial sums | correct |
| Proposition 2.4 | compared with [AT], proof of Theorem 3.1: Steps 2, 3 do not use (K2); β_1, β_2 as there; exponent 5+ln 2−(A+7) | correct |
| Theorem 1.2 | all four events, 12/35 < e^{−1}; −0.25+0.045+0.0625 < −⅛; positions with R' = R,…,8R; t ≥ r_0²/(32M) = (N/Y)^{2/3}/(51200 C_1) | correct |
| Proposition 1.3 | different b_k give different s_k; exponents | correct |
| Section 4.1, Lemma 4.2 | uniform nondegeneracy, limits of arcs | correct |
| Lemma 4.3 | area of the flow box ≥ c\|I'\|, J_y admissible | correct |

### 3.2 Sections 5 and 6 (Theorem 1.6)

| Place | What I derived | Result |
|---|---|---|
| Lemma 5.1 | g = iτ̄, at an inner saddle iω̄ with Im = 1/√2; Lavrentiev; Taylor polynomials of F_0Ψ | correct |
| Section 5.2 | sections, q_i(F), a(F), z(F); 𝓑_ρ(F) ends with σ_F | correct |
| Lemma 5.2 | limits at regular points, at q_k, at q_0; at inner saddles the arc lies in the sector x ≥ −C\|ζ\|², y ≤ C\|ζ\|², so τ = ατ_−+β'τ_+ with α+β' ≥ 1 | correct |
| Lemma 5.3, (i), (ii) | ω̇ = 2ω+Im(XQ_θ); \|X\| = O(e^{λt}), λ > 2; ω(0) ≥ (v/8)·length; sign for t ≥ 0 | correct |
| Lemma 5.3, (iii) | strip 𝒬, X_{F'} points into 𝒬_l also at corners (90° and 270°), last point of β' in the closure of 𝒬_l | correct |
| Lemma 5.3, conclusion | v < 2η/c_1; ρ, c_1, c_2 do not depend on η | correct |
| Section 6.1, Lemma 6.1 | closedness by Lemma 4.2; compactness; p = q_k(F) | correct |
| Section 6.2 | (e_j)_{w_l}, κ, covariance ½𝓜 and ½𝓜^{−1}, density π^{−m/2}(det 𝓜)^{1/2}; \|t'−t\|_∞ ≤ max(2η/c_1, ½\|t'−t\|_∞) | correct; R depends on D, K only |

### 3.3 Sections 7 and 8

| Place | What I derived | Result |
|---|---|---|
| Proposition 7.1 | (7.1) with ζ̄ξ_1 absorbed; (M/K)⁴ and M⁴K^{−3}; net CK²; CK^{−4/5}; case (a) with t ≥ ½M\|A\|^{1/2}; c_D = 2/(5q²) | correct |
| Lemma 7.3 | \|F−P\| ≤ 2M(2/r)^{d+1}, \|F'−P'\| ≤ M(d+2)(2/r)^{d+1}, sum ≤ M(d+6)(2/r)^{d+1}; \|α\|+\|β\| ≤ 20M; degree ±1; theorem of Khavinson and Neumann with max degree d ≥ 2 | correct |
| Proposition 7.2 | order r, B, n_*; 5d_j−5 < n_j; CM_j²κ_j; B² ≥ 16bL_r²; (2/r)^{1/20} ≤ e^{−3b}; Hölder with b = βq² | correct |
| Theorem 1.7 | 3N/(4N_1) regular cells, (CN⁴)^m(Ce^{−2T})^m, mT ≥ cN^{7/5} | correct |
| Theorem 1.8 | number of pairs (V, W') ≤ e^{C_2N}; events (1), (2); more than ϱN regular cells; order of the constants | correct |
| Corollary 1.9 | Theorems 1.2 and 1.8 with A+1, the same T | correct |

## 4. References and credits

| Quotation | Opened? | Result |
|---|---|---|
| [NSV07] Theorems 1.2, 1.4, 4.3, Lemmas 2.6, 3.1, 4.1, 4.2, 7.2, Question 12.4, definition of neighbours, Section 8 (length, time, area) | yes, arXiv v3 | all statements, numbers and hypotheses agree with (N1)–(N4), (2.4), (E1), (E2) and Section 1.5 |
| [GB] Theorem 2.4, Lemma 2.5, Theorem 3.1, Proposition 4.1, Lemma 7.3 | yes (text and compiled PDF) | agree |
| [GB], credit in Section 1.5 | yes | **incomplete**: [GB, Lemma 3.4] is a proof, not a remark, and it already contains the device of Lemma 5.1 (Mergelyan's theorem on the arc, antiderivative, Taylor polynomials of fQ) |
| [AT] Theorem 2, (2.4), Theorem 3.1 with Steps 2, 3; [BT] | yes | agree |
| [KN06, Theorem 1] | yes, arXiv text | agrees: coprime polynomials, n = max of the degrees > 1, at most 5n−5 solutions |
| [BLM13, Theorem 5.6], [Rud87, Theorem 20.5] | no, from memory | the standard statements; hypotheses satisfied (variance ½ gives e^{−t²/L²}; arc) |
| "We found nothing of this kind", "no other results on the tails of N_z" | two web searches, 30 December 2026 | nothing found that contradicts it; nearest results: optional item 5 |

## 5. Numbers and code

All constants recomputed by hand. `code/variation_check.py` (evidence only; the paper does not mention it) was run again: 26 cases, largest relative errors 3.3e-07 and 6.5e-07, the stored output is reproduced. It confirms the signs in steps (i), (ii) of Lemma 5.3.

## 6. Language and form

First page, `pdfauthor` and the acknowledgments sentence are correct. No e-mail address, no other names of companies or products. No "??"; own build without warnings and overfull boxes, 14 pages. All 7 references are cited; every number quoted in STATUS.md agrees with the compiled numbers. No misspelled or doubled words found.

## 7. Necessary changes

Each old text occurs exactly once. All were tried together in a private copy: no warnings, no overfull boxes, 14 pages as before.

**1 (minor, credit). Section 1.5, line 155.** [GB, Lemma 3.4] is a proof, not a remark, and it already has the device of Lemma 5.1: approximation by a polynomial on the arc (Walsh, Mergelyan), an antiderivative Q, Taylor polynomials of fQ.
Old:
```latex
The proof of the latter in \cite{GB} contains the first variation of the separation of two separatrices along a connection (a Melnikov integral), and the remark that it does not vanish for a suitable polynomial perturbation.
```
New:
```latex
The proof of the latter in \cite{GB} contains the first variation of the separation of two separatrices along a connection (a Melnikov integral, \cite[Lemma~3.3]{GB}), and the construction of a polynomial perturbation for which it does not vanish \cite[Lemma~3.4]{GB}. The construction in Lemma~\ref{l:phi}, by polynomial approximation on the curve, is taken from there; new are the same sign along the whole curve, also at saddles in its interior, and the comparison lemma (Lemma~\ref{l:comp}).
```

**2 (minor). Definition of "precision", after Definition 1.4, line 102.** The word is used in the abstract and in Sections 1.2, 1.3 and 1.6, but it is not defined. After Corollary 1.9 "two near-connections of precision exp(−cN^{2/3})" is claimed for an arbitrary admissible arc; the paper proves the closeness only for the arc of Lemma 4.3 in a regular cell. It is true in general, in a weighted sense, with a proof of two lines: the points upstream of I have T(Φ^{−t}(x)) = T(x)+t ≥ T, and Lemma 2.1 bounds their area. (I also checked the area identity numerically: 0.00442314 against 0.00442313.)
Old:
```latex
(If there is no admissible arc, then $(s,e)$ is $D$-short.)
\end{definition}
```
New:
```latex
(If there is no admissible arc, then $(s,e)$ is $D$-short.)
\end{definition}

If $(s,e)$ is $T$-thin, then the near-connections have the \emph{precision} $e^{-2T}$ in the following sense. For every admissible arc $J$ and $I$ as in the definition, the points of $B(e)$ from which the flow reaches $I$ have travel times of at least $T$. They fill the area $\int_I\int_0^\infty\abs{\nabla U}\,e^{-2t}\,dt\,\abs{dz}=\frac12\int_I\abs{\nabla U}\,\abs{dz}$. Hence $\int_I\abs{\nabla U}\,\abs{dz}\le2\pi e^{-2T}$.
```

**2, second place. Section 1.2, line 84.** The word is used before the definition.
Old:
```latex
the exceptional probability is $C_0\exp(-N^{7/5})$ and the precision is $e^{-2T}=\exp(-2c_0N^{2/5})$.
```
New:
```latex
the exceptional probability is $C_0\exp(-N^{7/5})$, and $e^{-2T}=\exp(-2c_0N^{2/5})$.
```

**3 (cosmetic). Section 1.3, line 129.** The values of f are correlated at every distance; at distances of order √T independence holds only approximately.
Old:
```latex
This is essential: events of precision $e^{-2T}$ are independent only at distances of order $\sqrt T$.
```
New:
```latex
This is essential: in general, events of precision $e^{-2T}$ are almost independent only at distances of order $\sqrt T$.
```

**4 (cosmetic). Remark 6.2, line 473.** A bounded density gives an upper bound only, and the density is not discussed in the paper. That the order is right would need a lower bound.
Old:
```latex
For $m=1$ and fixed $D,K$ the order $e^{-2T}$ is natural: the distance between a separatrix and a near-connection is a random variable with a bounded density.
```
New:
```latex
For $m=1$ and fixed $D,K$ we expect that the order $e^{-2T}$ cannot be improved, because the distance between a separatrix and a near-connection should have a density that is positive near $0$. We do not prove this.
```

**5 (cosmetic). Proof of Lemma 5.2, line 364.** The reason why ζ_n lies on σ_{F_n} is not given for ζ_n on β_n.
Old:
```latex
Let $\zeta=q_k$. Then for large $n$ the points $\zeta_n$ lie on $\sigma_{F_n}$, and $\tau$ is the tangent of $\gamma_0$ at its end point $q_k$.
```
New:
```latex
Let $\zeta=q_k$. If $\zeta_n\in\beta_n$, then $U_{F_n}(\zeta_n)-U_{F_n}(q_k(F_n))\to0$; so the part of $\beta_n$ after $\zeta_n$ stays close to $q_k$ and lies on $\sigma_{F_n}$. Hence for large $n$ all points $\zeta_n$ lie on $\sigma_{F_n}$, and $\tau$ is the tangent of $\gamma_0$ at its end point $q_k$.
```

**6 (cosmetic). Abstract, line 49.** Theorem 1.2 has the constant C_0.
Old:
```latex
Outside an event of probability $e^{-N^{7/5}}$, at least
```
New:
```latex
Outside an event of probability at most $Ce^{-N^{7/5}}$, at least
```

## 8. Optional improvements

1. *Lemma 4.3, shorter.* With the inequality of change 2 the flow box is not needed: |X| ≥ c on J_y gives |I'| ≤ Ce^{−2T} at once (the inequality holds for every arc I' in J_y ∩ B(e)), without t_1 and without the condition that the box stays in D(s,1).
2. *First page:* a version line such as `\date{Version 1.0, 30 December 2026}`, as in other papers of the project.
3. *References:* the versions of [GB], [BT] and [AT], because numbers of theorems are quoted.
4. *Section 1.3, after change 3:* why it is essential. With R of order √T only about N/T of N cells could be used, and the exponent mT would only be of order N.
5. *Section 1.5:* L. Gass, M. Stecconi, "The number of critical points of a Gaussian field: finiteness of moments", arXiv:2305.17586, is the nearest known result to Proposition 7.2 that I found. Their Theorem 1.1 does not apply directly to all moments of G = f'−z̄f, since ∂²G/∂z̄² = 0 makes the jets degenerate.
6. *Definition 1.4:* if both separatrices of s end at e, say that the condition is meant for both choices of δ. (No proof is affected.)

## 9. Sheet N066

Compared with the paper: summary (line 39), "Partial answer" and "Open" (lines 86–95), the whole subsection "What a basin with N neighbours forces" (lines 155–192), records and references (lines 201, 206). The definitions, (U), (V), Theorems A, B, C, the consequence, the two estimates for cells, the outlines of the proofs and "What is still open" agree with Theorem 1.2, Proposition 2.4, Theorems 1.6, 1.7, 1.8, Corollary 1.9, Propositions 7.1, 7.2 and Section 1.4. The question is quoted as in the source.

**S1 (minor), line 190, "Credit".** For a general perturbation the variation can vanish (for example φ = F). Old:
```latex
The first variation of the distance of two separatrices (a Melnikov integral), and the fact that it does not vanish along an exact connection, are in \texttt{paper/gef-basins}.
```
New:
```latex
The first variation of the distance of two separatrices (a Melnikov integral), and a polynomial perturbation for which it does not vanish along an exact connection, are in \texttt{paper/gef-basins}; the polynomial $\phi$ above is found in the same way.
```

**S2 (minor), line 39, summary.** Line 188 names two open parts, long near-connections and cells of low regularity; the summary names only the first. Old:
```latex
One estimate, for near-connections of arbitrary length, is missing for the order $e^{-cN^{7/5}}$.
```
New:
```latex
One estimate, for all thin saddles (also with long near-connections, and in cells of low regularity), is missing for the order $e^{-cN^{7/5}}$.
```

**S3 (after the merge), lines 192 and 206.** "The paper is a draft; its two paper audits are pending." and "version~1.0, 14~pp.; draft, paper audits pending" have to be replaced by the final state.
