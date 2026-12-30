Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 3 (texts 1a–3), cosmetic 4 (texts 4–7). Audited: `main.tex` of paper/centres-two-distances, version 0.1, commit 9614eba4a, md5 ff4240fe5f7b2bd0ad9c0fcb5cd930c2 (839 lines, 16 pages). Started 30 December 2026, 4:54 AM PST; finished 5:06 AM PST.

# Paper audit 1: centres-two-distances (N121)

## 1. Summary

- Theorems 1 to 4, all lemmas and both remarks are correct as printed. I derived every step again. No proof has to be changed.
- The first points of the task: **Lemma 3.2** and **Proposition 5.1** (new proofs of the integrator) are correct and complete. **β_d < d/(d+1)** is correct, with the case of equality. The quotations of the companion paper [High] agree with its version 0.1 (md5 ca0748e5…).
- What depends on other texts: Theorem 1 on [High, Theorems 4 and 5] (its paper audit is running); Theorem 3(c) for d = 4 on Δ_3 = ½c_3, which is proved only in the target of the sheet N121, with a rigorous computation. The second dependence is not mentioned in the paper (texts 2a–2c).
- I did not open the report of the second auditor.

## 2. Table of statements (every step derived again from the printed text)

| Statement | Verdict | What was checked |
|---|---|---|
| (1.1), (2.1)–(2.4) | VALID | both derivatives; h of the two convex hulls; s = m∫h x dσ; derivative of H_α |
| Lemma 2.1 | VALID | Φ″+Φ = −ω_m, Φ/ψ first up, then down; ϑ ≤ α+π/2 is used for Φ ≥ 0 beyond π/2; atoms at the ends harmless |
| Lemma 2.2 | VALID | (a) 2π/(3√3), J(5) = 1.2683, first crossing (0.87 > 0); (b) m = 7: 1.7363 > √3 = 1.7320 |
| Lemma 2.3 | VALID | identity F = ∫_0^α cos dμ + μ([α,ᾱ]) |
| Proposition 2.4 | VALID | Step 1 (Minkowski mean), Step 2 (½(1−τ)+τ ≤ 1), Step 3 (M_κ, law of (\|x′\|, x_v)), Step 4 (signs), Step 5 (2q_d/d) |
| Lemma 2.5 | VALID | both means; the three cases of parity; n ≤ d if n ≡ d mod 2 |
| Lemmas 2.6, 2.7 | VALID | 1/4 against 5/16; coupling; 4 sin(π/8) tan(π/8) = 0.63404; tan²(π/6) |
| Lemma 2.8 | VALID | all numbers again: d = 8: 0.5746 < 0.8904; 9: 0.4477 < 0.5047; 10: 0.5105 < 0.5240; 12: 0.4730 < 0.5149; second inequality 0.3265 < 0.3416 |
| Theorem 1 | VALID, given [High, Theorems 4, 5] | end of the proof, 0 < r ≤ E_+ − E |
| Lemma 3.1, (3.1) | VALID | degree 1, nearest-point map, area formula |
| **Lemma 3.2 (new proof)** | VALID | double counting over u, m(u) ≤ 1/γ_d, Q_u and centroids, uniformity for \|⟨u,n⟩\| ≥ η, rest σ(\|⟨u,n⟩\| < η) → 0; dim L < d−1 is allowed |
| Theorem 2: **upper bound d/(d+1)** | VALID | div_T(½(1−\|x\|²)x) = (d+1)u − 1 + ⟨x,ν⟩²; minimum over ς; case of equality: \|x−b\| constant, K a ball of radius 1/(d+1) |
| Theorem 2: lower bound, attained | VALID | orders ε^n against ε^{n−1}; J > 0; compactness |
| **Proposition 5.1 (new proof)** | VALID | Step 1 (largest eigenvalue ≤ ε), (5.5), three cases of (5.6), (i)–(iii), all terms O(d^{−1/2}) |
| Theorem 3 | VALID | (a) Θ(δ) ≥ 4, equality only for δ = 2; (b) trace 1, eigenvalues ≤ δ/d; (c) Lemma 3.2 with Δ_{d−1} |
| Theorem 4 | VALID | (6.2) with both divergence identities; (6.3), I_t ≥ C_2 a_t; graph near p, factor (d−1)/4; (c) by density of n with one support point |
| Remark at the end of Section 6 | VALID | derivative of 𝒥 for normal velocity −f, mean curvature d−1 |

## 3. Quotations and credits

| Quotation | Compared with | Result |
|---|---|---|
| [High] = paper/centres-higher-dimensions (version 0.1, md5 ca0748e5…): Theorem 4; Theorem 5(a) (sharpness, 𝓔_{m−1} ≤ 𝓔_m); Theorem 5(b) (3 ≤ d ≤ 7, strict); proof of Lemma 8.1; Table 2; Theorem 6; conjecture for d ≥ 8; estimate W/(2π) | text of the commit | numbers and contents correct. To be compared once more when that paper is final |
| [Five] = paper/centres-of-convex-bodies (final): (1.2) (definition of c_d, values, c_d = 1−(1+o(1))/d), Theorem 2 (strict for d ≥ 3), Theorem 4(a)–(c), Section 10 (c_{d−1} ≤ β_d ≤ 1−1/(2d)), Table 1 | text of the commit | correct |
| [Plane] = paper/centres-planar-table (final): Theorem 1, β_2 = 0.38900467…, β_2′ = ½β_2, catenaries | text of the commit | correct |
| numbers of Sections 1, 2, 4 and Remark 4.1 | own program, 30 digits | all correct: 𝓔_7 = 1.41100, 𝓔_8 = 1.44480, 𝓔_9 = 1.47422; 𝓔_7′ = 0.77702, 𝓔_8′ = 0.79365, 𝓔_9′ = 0.80757; 𝓔_7(π/4) = 1.41075, 𝓔_9(π/4) = 1.47300; wedges 0.52573, 0.64215, 0.71570, 0.76517 |
| bibliography | Crossref, arXiv | the six DOIs, arXiv:2611.11635 and arXiv:2305.15646 belong to the works named; pages and volumes correct. [Egg], [CFG]: not opened |

Not opened: the texts of [CFG], [DK], [Dut], [Egg], [MRTY], [Sch], [Sco], [Ste]; they are used for well-known facts or as background.

## 4. Attacks by program (evidence only)

- The programs of the paper, `code/numbers.py` and `code/wedge.py`, were run again: the same output, ALL TRUE.
- Lemma 2.5: 2,400 random configurations and regular simplices, d = 2,…,7: there is always one set I with both bounds; largest quotient 1.000000 (regular simplex).
- Formula (3.2) (b as a weighted mean of centroids of projections), d = 3, 60 random polytopes, also flat ones: relative error at most 3·10^−4 (Monte Carlo over u). Lemma 3.1 with three points and affine weights c_j: the mean of div_T Y was always positive.
- (5.6) without the error terms (h = 0, a_* = 0): the smallest value of the left side minus the right side is 0 (at t = κ^{−1/2}).
- Section 7.1: the values "best value found" were computed again with an own program for the class of bodies in the text (ψ an even polynomial of degree 6): 0.52746, 0.64306, 0.71627, 0.76554 for d = 3, 4, 5, 6. Agreement.
- Proposition 2.4, inequality (2.9): tested for the convex hull of −e (or 0) and a cap in the slab |x_v| ≤ W/2, d = 8, 9, 12, W = 0.02 to 0.6, by quadrature: always true. For small W the two sides are close (d = 8, W = 0.02: 0.41301 and 0.41338).

Programs: folder `n121_AUDIT_paper_td_1_code/`.

## 5. Corrections (old and new text; every old text occurs exactly once; a copy with all changes compiles: 16 pages, no warning)

**1a (minor). Abstract, line 46.** Theorem 4 describes only the part of the extremal bodies below the level of b; "describe the bodies" promises more. Old:
```latex
The constant $\beta_d$ is attained, and we describe the bodies for which this happens.
```
New:
```latex
The constant $\beta_d$ is attained, and we describe the part of the extremal bodies that lies below the level of $b$.
```

**1b (minor). Section 1.3, before Theorem 4, line 123.** The same. Old:
```latex
The last theorem describes the bodies for which $\beta_d$ is attained.
```
New:
```latex
The last theorem describes the bodies for which $\beta_d$ is attained, seen from the side opposite to $b$.
```

**2a (minor). Section 1.3, after (1.4), line 97.** Theorem 3(c) for d = 4 depends on Δ_3 = ½c_3. This is proved only on the sheet [N121], and with a rigorous computation. The reader must be told so. Old:
```latex
for $n=2$ Eggleston \cite{Egg} and for $n=3$ \cite{N121} proved $\Delta_n=\frac12c_n$, and
```
New:
```latex
$\Delta_2=\frac12c_2$ is a theorem of Eggleston \cite{Egg}, $\Delta_3=\frac12c_3$ is proved in \cite{N121} with the help of a rigorous computation, and
```

**2b (minor). Section 5.3, line 712.** The same. Old:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$.
```
New:
```latex
By \eqref{e:halfc} $\beta_d'>\frac12c_{d-1}$, and $\Delta_{d-1}=\frac12c_{d-1}$ by \cite{Egg} for $d=3$ and by \cite{N121} for $d=4$.
```

**2c (minor). References, [N121], line 820.** The entry in [Five] names the folder with the proof; the same is needed here. Old:
```latex
problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```
New:
```latex
problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026. The proof of $\Delta_3=\frac12c_3$ is in the folder \texttt{targets/centroid-circumcentre-diameter} of the collection.
```

**3 (minor). Section 7.1, line 773.** The table "best value found" cannot be reproduced: no program is named, and the folder `code/` has none. A short program of this audit, `best_class.py`, gives the four values (0.52746, 0.64306, 0.71627, 0.76554). Add it to `code/` and to the README; name there also `hull3.py` and `hull4.py` of `targets/centres-boundary-circumcentre/code/` for the experiments with several hundred points. Old:
```latex
The maxima over $\alpha$ and $\psi$ are approximately as follows.
```
New:
```latex
The maxima over $\alpha$ and $\psi$ are approximately as follows (program \texttt{code/best\_class.py}; floating-point arithmetic, $\psi$ an even polynomial of degree $6$).
```

**4 (cosmetic). Remark after the proof of Theorem 1, line 446.** It is true for the part that is proved here. The numbers for 3 ≤ d ≤ 7 are in [High]. Moreover `numbers.py` has the name of a module of the standard library of Python: a program in the same folder that imports `fractions` or `numpy` runs this file instead (this happened in the audit). Rename the file. Old:
```latex
The proof needs no computer; the explicit numbers in Lemmas \ref{l:loc} and~\ref{l:num} are elementary. They are checked again in ball arithmetic by the program \texttt{code/numbers.py}.
```
New:
```latex
The proof for $d\ge8$ needs no computer; the explicit numbers in Lemmas \ref{l:loc} and~\ref{l:num} are elementary. They are checked again in ball arithmetic by the program \texttt{code/section2\_numbers.py}.
```

**5 (cosmetic). Remark 6.1, line 763.** The support of f contains no point of P_0, so the points of U that are in P_0 need one more word. Old:
```latex
The derivative of $\mathcal J$ is $-\int_Uf\,\bigl[(d-1)(x_v-\beta)+x_v\bigr]\dd S$, and it is not positive.
```
New:
```latex
The derivative of $\mathcal J$ is $-\int_Uf\,\bigl[(d-1)(x_v-\beta)+x_v\bigr]\dd S$, and it is not positive. This gives the inequality on $U\setminus P_0$, and by continuity on $U$.
```

**6 (cosmetic). Table in Section 7.1, line 780.** 0.834 and 0.858 are 5/6 and 6/7 rounded up. Old:
```latex
upper bound $\frac d{d+1}$&$0.750$
```
New:
```latex
upper bound $\frac d{d+1}$ (rounded up)&$0.750$
```

**7 (cosmetic). Title page, line 40.** The final version needs a fixed date (\today changes with every build). Old:
```latex
\date{Draft, version 0.1, \today}
```
New:
```latex
\date{Version 1.0, 30 December 2026}
```

## 6. Sheet N121 (problem.tex, md5 876d9674c3224e04ef84f6526117ff5b)

Compared: the theorems on s, i (b), (c) and on b, o (a)–(d), the rows of Table 2 for these pairs, the outlines of the proofs, "How it was checked", "What remains open". Everything agrees with the paper and is correct; for the diameter the sheet has the bound (1/√2)(d/(d+1))^{3/2}, which follows from Jung's theorem and Theorem 2. No necessary change. After both audits: line 212 ("P4 and P5 are drafts whose paper audits are not finished"), the end of the paragraph on Theorem [b, o] in "How it was checked" ("These variants have to be checked in the paper audit"), and line 534 ("draft, paper audit pending").

## 7. Optional improvements

1. Section 1.2: say that 𝓔_7, 𝓔_8, 𝓔_9 are the constants for d = 8, 9, 10.
2. Section 1.3, after Theorem 3: with Theorem 2 the bound of Jung gives β_d′ < (1/√2)(d/(d+1))^{3/2} for every d ≥ 3 (as on the sheet).
3. Quotations of [High]: compare the numbers of the theorems once more when its audits are merged.

## 8. Formal points

First page and pdfauthor correct, creator and producer empty; the sentence in the acknowledgments is there, and such names occur nowhere else; no e-mail address; no undefined reference, no overfull box.
