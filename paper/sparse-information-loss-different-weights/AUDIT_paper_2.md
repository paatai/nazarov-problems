Curated by Paata Ivanisvili

**VERDICT: ACCEPT WITH FIXES.** No fatal issue, no major issue; 2 minor, 5 cosmetic. All theorems are true as printed. The upper bound in Theorem 3 (Claim 7) is VALID.
File read: `main.tex`, version 0.4, md5 c14e48111f676bf84d4f62ddff938e4b (37 pages). Started Tue Dec 29 2026, 10:07 PM PT; finished 10:45 PM PT.

# Paper audit 2: "Multilinear sparse operators and multilinear Riesz transforms with different weights" (N028)

**Reader.** I voted on the status of N028 (member B of the panel) before; I have taken no part in the proofs. I did not open `n028_dw_AUDIT_paper_1.md`. I read all of `main.tex` line by line and derived every step again; in the PDF I checked the numbering, the references and the layout of all pages. Claim 7 was derived with the paper's text at hand, so this is a second line-by-line check, not a blind reconstruction.

## 1. All statements

| Statement | Result |
|---|---|
| Theorem 1 (a), (b) (Prop. 3.1), (c) (Prop. 4.1), (d) (Lemma 2.4) | VALID |
| Theorem 2 (a) (Prop. 5.2), (b) (Prop. 5.4), (c) (Sections 7.1, 7.2) | VALID |
| Theorem 3, both inequalities, each with one logarithm | VALID |
| Corollary 4, also for 1 < Λ < 2; the table after it | VALID |
| Lemma 2.1 (random signs) | VALID |
| Lemma 2.2 (stopping cubes) | VALID WITH FIX (issue 1, one word in the definition of 𝓕) |
| Lemmas 2.3, 2.4, 2.5, 2.6; (2.9), (2.10) | VALID |
| Prop. 3.1, Lemmas 3.2, 3.3, 3.4, 3.5; (3.5)–(3.12); Section 3.8; Remark 3.6 | VALID |
| Prop. 4.1 | VALID |
| Lemma 5.1, Prop. 5.2, Remark 5.3 | VALID |
| Prop. 5.4 | VALID |
| Lemma 6.1 (logarithmic inequality (6.2)), Lemma 6.2 | VALID |
| Lemma 6.3 ((E_1), (E_2) for m = 2) | VALID WITH FIX (issue 2, one sentence is missing in (E3)) |
| (C1), (C2), (C3), Appendix A, the three programs | VALID |
| Lemma 6.4 (field on balanced intervals), Lemma 6.5, (6.13), (6.14) | VALID |
| Remark 6.6 | VALID (agrees with Corollary 2 of [LL]) |
| Prop. 7.1 | VALID |
| Statements in Section 8 | VALID (items 1, 2, 4 recomputed) |

## 2. Theorem 3, upper bound: what I checked with special care

1. *Lemma 6.4, the point of the proof.* c_6 = c_1(m+1)^{−(m+1)/2}κ_1^m does not depend on the length h = ϑℓ of the short interval: in (E1) the factors h·h^{−(m+1)}·h^m cancel. The error in (6.2) is πh for an interval of length h, so (6.11) is scale invariant, and c_7 = c_6e^{−π−2} does not depend on ϑ either. C_8 in (6.10) does not depend on ϑ. So ϑ can be chosen after c_7 and C_8. The order (c_6, c_7, C_8), ϑ, μ(ϑ), Γ, (κ_0, θ_*, η_0) has no circle. Step 3 (both cases for v_0) and Step 5 (cancellation on the R_j, exponent −1/2+(m−1)/(2m) = −1/(2m)) are correct.
2. *Exponent 1+p_min.* It comes from Σt_l^{1/p_l}λ_R ≤ CBa ≤ CBN (Hölder with p_1,…,p_M), so e = m+p_l−1 if I^c = {l}, p_l > 2. For m = 2 and |I| = 2 the case (γ) cannot occur, because it needs two indices in I^c.
3. *Exponent 3+2/p_i.* For one spread function: intervals that are unbalanced on ch(R) ∪ {E_R} give a second spread function; intervals of the first kind give CN; for those of the second kind i sees all l ≠ i, and Lemma 6.4 gives (3.4) for k = i, because 𝒯_i^k(f_l) is one function for all R and the H_R are disjoint. Then e = 1+2(m−β_i).
4. *Both ranges of p_min and the end.* 3+2/p_i ≥ ψ_2 and 2+h_*(p_min) ≥ ψ_2; the levels 2^ν > CN contribute at most CB², the others CB(B+N^{1+1/ψ_2}); so one logarithm is enough in both inequalities.
5. *Consistency.* For p_1 = p_2 = 2p the exponent of Theorem 3 must not be smaller than the exponent for one weight in [LL]. This is so for all p > 1 (test on a grid).

## 3. Issues

**1 (minor).** *Lemma 2.2, p. 7, line 311.* As printed, 𝓕 only has to *contain* certain cubes. Then 𝓕 = 𝓢 is allowed, and (ii), (iii) are false for it (g = 1, σ with almost all its mass near one point, 𝓢 a chain of N cubes around this point). The proof uses the smallest such set. Replace
```latex
Let $\cF\subset\cS$ contain the maximal cubes of $\cS$ and, with every $F\in\cF$, the maximal cubes
```
by
```latex
Let $\cF\subset\cS$ be the smallest set that contains the maximal cubes of $\cS$ and, with every $F\in\cF$, the maximal cubes
```

**2 (minor).** *Proof of Lemma 6.3, (E3), p. 28, line 1226, last sentence.* 𝒯_1^2 and 𝒯_1^3 are adjoint operators. Their principal value is taken in the variable y_3, that is, over a²+d² > ε². The proof of Lemma 6.2 gives the limit for the truncation a²+b² > ε². It is not said that the two limits agree. They do. Replace the last sentence ("So $V(\cdot,t)$ is given by a smooth truncation … Lemma~\ref{l:EM}.") by
```latex
So $V(\cdot,t)$ is given by a smooth truncation of the kernel of $\cT$. The operators $\cT_1^2$, $\cT_1^3$ are defined by duality, and the principal value in $\Lambda^{12}$, $\Lambda^{13}$ is taken over $\{(y_3-y_1)^2+(y_3-y_2)^2>\eps^2\}=\{a^2+d^2>\eps^2\}$, while for fixed $x=y_1$ we truncate at $a^2+b^2>\eps^2$. Both sets are invariant under $(a,b)\mapsto(-a,-b)$, and the kernels are odd and homogeneous of degree $-2$. So the difference of the two truncated kernels is $\eps^{-2}k(a/\eps,b/\eps)$ with a bounded odd function $k$ of compact support. Applied to $\nu(y_2)\nu(y_3)$ it is bounded and tends to $0$ almost everywhere. So both truncations give the same operator, and (E3) follows as in the proof of Lemma~\ref{l:EM}.
```

**3 (cosmetic).** *End of Section 1.3, p. 3, line 203.* The value 1/(mp) is not attained. Replace `tends to $\frac1{mp}$, its largest value.` by
```latex
tends to $\frac1{mp}$, the supremum of its values.
```

**4 (cosmetic).** *Beginning of Section 6, p. 24, line 1050.* The case (β) is in Section 5.3. Replace `In Section~\ref{ss:upall} the exponent` by
```latex
In Section~\ref{ss:typall} the exponent
```

**5 (cosmetic).** *Lemma 6.4, Step 4, p. 29, line 1275.* The ε of Step 5 depends on ϑ and μ(ϑ); this should be visible. Replace `by Step 5 their measure is at most` by
```latex
by Step 5 with $\eps=\min\bigl(c_7/(8\sum_k|\gamma_k|),\,\mu\vartheta/(4m)\bigr)$ their measure is at most
```

**6 (cosmetic).** *Section 6.4, (c), line 1339.* The letters κ_0, θ_* have two meanings: the numbers of Lemma 6.4 and the numbers that define "balanced" and "first kind". Replace `so small that the lemma can be used.` by
```latex
so small that the lemma can be used; that is, $\kappa_0$, $\theta_*+\kappa_0$ and $\eta$ do not exceed the numbers called $\kappa_0$, $\theta_*$ and $\eta_0$ in Lemma~\ref{l:field}.
```

**7 (cosmetic; no change of the text).** *Section 1.4, line 214.* "for one weight it is computed in [MSR, Section 1.4]" is right for the final version of [MSR] in the repository (md5 a7fe03fe42e3dea4f53a186463b12eaf). The older draft that still lies in `integration/n028/paper/sparse-information-loss-multilinear` (md5 55b6d389a9a1c0b09b2bf111725dbe59) does not contain this computation. Do not copy the draft over the final version when the folders are merged.

## 4. The sheet N028 (`integration/n028/problems/N028-…/problem.tex`, md5 486f25c29db936432cde68585a00e935)

Theorem `t:diff` (a)–(d), the table and the example on the first page agree with the paper (exponents, ranges of p_min, attained or not). Three points:
- **S1 (update).** The sheet has weaker logarithms than the paper; what it says is true. Line 381: `\bigl(\log(e+N_1(\vec w))\bigr)^2` → `\log(e+N_1(\vec w))`. Line 399: `$C(\log(e+[\vec w]))^m$` → `$C\log(e+[\vec w])$`, and the half sentence "it shows that in (a) and in the upper bounds of (b) and (d) the first power of the logarithm is enough" → `its idea gives the first power of the logarithm in all upper bounds; the proofs are in the paper`.
- **S2 (update).** Line 57: `The upper bound for $m=2$, $n=1$ has one check so far.` → `The upper bound for $m=2$, $n=1$ was checked line by line by two readers; its blind reconstruction is not finished.` (The state of `n028_B_blind_reconstruction.md` that I saw is its working note of 10:25 PM PT.)
- **S3 (cosmetic).** ψ_2 in Theorem `t:diff`(d) is the number ψ of the paper; the paper's ψ_2 is the number ψ in (c). Use the letters of the paper.

## 5. Optional improvements

1. Section 1.6: add "Theorem 1(d) is Lemma 2.4, and Corollary 4 is proved in Section 7.3."
2. After (6.13): "(The case (γ) needs two indices in $I^c$; so it does not occur here.)"
3. Lemma 6.2: C_* = √π for every m, the same value as in Lemma 6.3.
4. After Corollary 4, for n = 1, m = 2, p_1 = p_2 = 2p < 4: the exponent is 1/(5p−2) for p ≤ 3/2 and 1/min(2p+p', 3p+1) for p ≥ 3/2. Compared with [LL], different weights lose more than one weight exactly for 3/2 < p < (1+√5)/2.
5. Equation numbers that are never referred to: (1.1), (1.2), (1.5), (2.2), (5.4), (6.2), (6.4), (6.7). The macro `\Z` is not used.

## 6. Tests

- **The paper's programs** ran again with the printed results: (C1), (C3) output identical with the log; (C2) 736 076 accepted rectangles, no failure; tail program passes. I compared the programs with Appendix A line by line (derivatives of F_j, directed rounding, tails n > 180 and n > 240). The table in the program is identical with Table 1 in the TeX file.
- **Own programs, written from Section 6.2 only.** b_n from a contour integral of G on a²+b² = 1: same digits; (C3): maximum 0.478125 for 26 ≤ n ≤ 60; (C1): D_n ≥ 0 on a fine grid, n ≤ 30; (C2): minimum 0.025409 at q = 0, y = 0.420; on |y| = 6/5: |√Π| ≥ 0.2515, |Π| ≤ 7.4, |Σ| ≤ 3.293, |Θ| ≤ 3.46.
- **Inequality (6.2) from end to end.** i = 1, m = 2 (Lemma 6.3): 𝒯ν from the potential and directly from the kernel agree (relative difference ≤ 4e−7); left side minus right side ≥ 0.75 in 30 random cases with 12 shifts v_0 each. i = M, m = 2,…,5 (Lemma 6.2): ≥ 0.25 in 300 random cases with 9 shifts each. (A first run gave a negative number; the cause was a grid point exactly on a logarithmic singularity. With a correct quadrature it disappears.)

## 7. Sources

*Opened and compared:* Lerner–Nazarov (Definition 2.1, Section 3, Lemma 6.6, Theorems 13.2 and 17.1; the quotation from Section 14, p. 42, is verbatim); Li–Moen–Sun (Theorems 1.4, 3.2, the example for m = 2); Kakaroumpas–Nieraeth (Theorem 6.13, Example 6.19; there the kernel has Σ|x−y_j| in the denominator, the argument is the same); Cao (Theorem 1.4, Section 5); Nieraeth (Theorem A); Lerner (Section 3); Conde-Alonso–Rey; Li–Sun; Damián–Hormozi–Li; Zorin-Kranich; Lacey–Sawyer–Uriarte-Tuero (Section 10); Reguera–Scurry; [MSR] (final version), [LL], [ML, Theorem 1]. The statements are quoted correctly.
*Not opened:* Lerner–Ombrosi–Pérez–Torres–Trujillo-González, Meskhi, both papers of Grafakos and Torres, Damián–Lerner–Pérez, Burkholder, Stein–Weiss, and the companion papers [SIL], [OW].
*Bibliography:* compared with Crossref, correct (Lerner–Nazarov and Zorin-Kranich: request refused, not compared).

## 8. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is as required; no other names of companies or products, no e-mail address (paper and `code/`); no undefined reference, no missing or unused bibliography item; no line leaves the text block. I could not compile the TeX file here.

## 9. What was recomputed in the other sections (short)

- *Section 2:* (2.1)–(2.6); Lemma 2.1: signs, absolute convergence, Hölder with 1/p_i+1/p_k ≤ 1; Lemma 2.5: number of pairs (k+4 sizes, t+C large ones), every pair is counted once; Lemma 2.6: C_1/(4C_1+1)+1/4 < 1/2.
- *Section 3 with the new text of 3.8:* the union over the levels is i-spread with constant B, 𝒰' is k-spread with B²; hidden cubes B^{1/2}, unbalanced cubes B^{1/2+1/m}, visible cubes 2(m−β_i) ≥ m. Lemma 3.5: order of the parameters, both distances, also for n = 1.
- *Section 4:* (4.1)–(4.3), the characteristic in all cases, terms A, B1, B2, B3.
- *Sections 5.1–5.3 (new text):* the cases (α), (β), (γ) are exhaustive; in the induction the index i keeps the constant 1, and the factor B does not grow; C_3 does not depend on the step.
- *Section 5.4:* (5.5)–(5.13), terms (a)–(f), Schur's test, the martingale, the characteristic for cubes that meet a peak and for all others.
- *Section 7:* 7.1: for P < 2 only the estimate of 𝓜 changes. Prop. 7.1: (7.1)–(7.4), all terms, both halves of the core; exponents in (c): 2^{−l/(2P)}, in (d): J^{1−P/2}.
