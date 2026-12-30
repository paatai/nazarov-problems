Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (three cosmetic fixes; no fatal, no major, no minor issue). Paper auditor 2 of `paper/one-sided-uncertainty-distribution/main.tex` (N130), version 0.9, 12 pages, md5 cf5b91ef9244fdb29a5f2a1a73fc8198. Finished: 29 December 2026, 23:55 PT.

The proofs are complete, except for the corona theorem for sequences, which is quoted correctly. Every proof was derived again line by line, in two passes.

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| (2.1), (2.2) | VALID | conjugation maps the unit ball of H²(ℂ₊) onto that of P₋L²; (1/π)∫t^{-1/2}(1+t²)^{-1}dt = 1/√2 |
| Lemma 2.1 | VALID | ω^{-ω}(1−ω)^{-(1−ω)} ≤ 2; ω=1 separately |
| Lemma 2.2 | VALID | ω_{iy}(E) ≤ 1/32 by parts; 15/32 > 7/16; Hölder with 16/7 and 16/9 |
| Lemma 2.3 | VALID | orientation and sign; left sides along r_j; T→∞, then η→0 |
| Theorem 2.4 (quoted) | VALID (see Section 3) | bilinear pairing through a real orthonormal basis; δ^{-2}log(1/δ) ≤ Cδ^{-3} for δ ≤ ½ |
| Proposition 3.1 | VALID | scaling: the product of the measures of E and Σ and "sparse at 0" are invariant; σ/(1−σ) ≤ 1/31; u−A_L = r_L−(T_Lu_0−u_0) off e_L because only the term k=0 sees E there; Σ1/k over τ/2 ≤ k ≤ τ is ≤ 3/2; 3γ+1/31 ≤ 0.153; exponent (7/16)0.847−(9/16)0.153 = 0.2845 |
| Proposition 4.1 | VALID | ½−1/(2π) > 1/3; the modulus of v̂(ξ) is B times that of W(ξ−iη); 7/48−4π/200 = 0.0830 > 1/14 |
| (5.1), choice of the x_i, (5.2) | VALID | good ⇔ φ is minimal on (−∞,x]; step 0 is always small; two consecutive steps use more than c₅/b of E; infinitely many pieces of E do no harm |
| (5.3), Theorem 1.4 | VALID | 200b·16a = 3200ab; M_i ≥ 14^{-i}M−2log C₃; one choice of C₁ for all conditions |
| (6.1) | VALID | f* ≤ Φ; the infimum is attained |
| Theorem 1.2 | VALID | c absolute; only M(f) depends on f; the negation gives a sequence M_k→∞, so "for all M ≥ M(f)" is right; 4x ≥ 1+x for x = a_kb_k ≥ 1; a_k, b_k ≤ log M_k covers bounded a_k or b_k; η_k→0, η_kX_k→0 |
| Theorem 1.1, Corollary 1.3 | VALID | cC_* = 5 against (1+a)(1+b) ≤ 4ab; ϑ < 1 |
| Remarks 5.1, 7.1, 7.2 | VALID | in 7.2: 0.99 ≤ e^{-M'}+0.2 |
| Remarks 3.2, 7.3, 7.4, open questions | VALID | comments, correct as stated; a loss CM_i^{1/2} per step would give the power 1/2; (Q1) ⇒ (Q2) ⇒ (Q3) checked; see Issue 3 |

No hypothesis on E or Σ except the measure is used (Borel representatives suffice). All constants in Theorems 1.1, 1.2, 1.4 are absolute.

## 2. Issues

No fatal, no major and no minor issue. Three cosmetic ones. Line numbers are those of main.tex; each old text occurs exactly once.

**Issue 1 (cosmetic), Section 1.3, line 125.** (1.2) gives 66A(M)B(M) ≥ 2M + 2log‖f‖ − log 260. So the claim needs f ≠ 0 and large M, as in Theorem 1.2.

Old:
```latex
For two-sided conditions \eqref{eq:two} gives $A(M)B(M)\ge cM$ for the corresponding quantities.
```
New:
```latex
For two-sided conditions and $f\ne0$, \eqref{eq:two} gives $A(M)B(M)\ge cM$ for the corresponding quantities and all large $M$.
```

**Issue 2 (cosmetic), Section 1.4, line 138.** The final size is e^{−M'} with M' = M exp(−C₁(1+ab)). The exponent depends on ab, so "a fixed power" is not right for the point −X.

Old:
```latex
``tiny'' means at most a fixed power of $e^{-M}$.
```
New:
```latex
``tiny'' means at most $e^{-\eta M}$, where $\eta>0$ depends only on $ab$.
```

**Issue 3 (cosmetic), Section 7, "Open questions", line 567.** ρ maps [1,∞) into [1,∞), but c log M < 1 for small M.

Old:
```latex
Theorem~\ref{t:Q} answers this for $\rho(M)=c\log M$.
```
New:
```latex
Theorem~\ref{t:Q} answers this for $\rho(M)=\max(1,c\log M)$.
```

### Optional improvements

1. Line 235: write "absolute constant $C_0\ge1$". Step 6 of Proposition 3.1 uses C₄ = 8C₀ ≥ 1 (ε ≤ C₄ε^{0.847}). This is automatic (F constant of norm 1, δ = ½), but the reader has to find it.
2. Line 70: "do not apply directly" in place of "do not apply".
3. Line 133: `\cite[Section~2.3]{N93}, \cite[Theorem~1.6.5]{Dem}, \cite[Theorem~7.2]{BD}.` in place of `\cite[Section~2.3]{N93}, \cite{Dem,BD}.`
4. Line 580: after "arXiv:2310.20188" add `(there with the title \emph{Spectral clumping for functions decreasing rapidly on a half-line})`.
5. Line 579: `\textbf{21} (2025), no.~1, 84--130;` (the pages are missing).
6. Line 242: for the history one can add R. G. Douglas, S. G. Krantz, E. T. Sawyer, S. Treil and B. D. Wick, "A history of the corona problem", same volume as [TW], 1–29; its Theorem 5 names Rosenblum and Tolokonnikov (bound Cδ^{-4}) and Uchiyama (Cδ^{-2}log(1/δ), unpublished).

## 3. Quoted results, credits, literature

| source | used for | result |
|---|---|---|
| [N93], author's English file, opened | quotation in Section 1.1; Corollary 2.3 (1/130, e^{−66ab}); Theorem 2.4 (e^{97ab log ab}); Section 2.3 (one-sided Morgan theorem, best constant); Section 2.5 (one-sided theorem, one lattice, q₀ = 1) | all correct, quotation verbatim |
| [N92, p. 121], original NOT opened | "could not obtain a good analogue" | agrees with the text recorded on the sheet |
| [TW, (1.1)], arXiv source opened | corona theorem for sequences | correct: bilinear equation, 0 < δ ≤ ½, Cδ^{-2}log(1/δ); so Theorem 2.4 follows with δ^{-3} |
| [Tre], abstract and introduction opened, proof not read | explicit constants | correct; infinitely many functions included |
| [Ros], [Tol], Uchiyama, NOT opened | credit | agrees with the history article named above and with two papers of Trent |
| [KNS, Section 1.1], opened | "only the theorem on sets of finite measure" | correct |
| [Mal], abstract and introduction opened, and the author's page | decay of f alone on a half-line; "to appear" | correct |
| [Dem, Theorem 1.6.5], [BD, Theorem 7.2], opened | one-sided Morgan theorem, best constant sin(π/p), credited there to Nazarov | correct, the same constant as in [N93, Section 2.3] |
| [SHARP, Theorem C], [SOU], [OSM], companions, opened | e^{Cab}; 4π²; one condition pointwise or on a tail | correct |
| [Car], [AB], [Ben], [HJ], [Mor], NOT opened | general references | only the bibliographic data were compared (Crossref; not for [HJ]) |

Two web searches (29 December 2026) for a quantitative theorem with both conditions on half-lines found only Nazarov's theorem on sets of finite measure. This is no proof of novelty. The abstract and the introduction claim nothing that is not proved; Section 1.3 says clearly that the rates of Morgan's theorem are not reached.

## 4. The six points of STATUS.md

1. Theorem 2.4: quoted correctly. The pairing is bilinear; a real orthonormal basis of L²([1,2]) turns the statement into the one for sequences.
2. Proposition 3.1, Steps 3 to 5: correct. The good L depend on z, and only the integral (3.4) is used. The boundary values of F and J are identified through almost every pair (x,L).
3. Lemmas 2.2 and 2.3: correct. "Sparse at 0" is used for all s > 0, also in the boundary term at infinity.
4. Section 5: correct for sets E with infinitely many pieces. No first or last piece is used; the maximum of Y_i exists because the set of the good points is closed.
5. Section 6: correct. Only a_k, b_k ≥ 1 and a_k, b_k ≤ log M_k are used, so a bounded a_k or b_k needs no separate case. The change to a general f costs the factor ½ in c.
6. Remark 7.2 and Section 1.3: correct up to Issue 1.

Numerical test (it proves nothing, it only looks for errors): 4000 random sets E for (5.1), the dense step and (5.2), no violation, largest value of (N−1)/(2ab/c₅) equal to 0.965; 300 random sets for the first line of Step 4 of Proposition 3.1, largest ratio 0.668, as expected (generic value 1/1.5).

## 5. The sheet N130 (problem.tex, md5 897a5f1aec6d38ec01bc03bc3a169449)

Theorems U and R, Corollary V, the comparison and the questions (a) to (c) agree with the paper. "Replace log M by M^{1−δ} for every δ > 0" is enough for (c): correct. No mathematical change is necessary. Only when both paper audits are merged, line 156:

Old:
```latex
(\texttt{paper/one-sided-uncertainty-distribution/main.pdf}; draft, paper audit pending).\\
```
New:
```latex
(\texttt{paper/one-sided-uncertainty-distribution/main.pdf}, 12~pp.; paper final, passed two independent paper audits).\\
```

## 6. Formal points

- Three runs of pdflatex: 12 pages, no errors, no undefined references, no overfull boxes. The text of the new PDF is identical to that of main.pdf.
- First page and PDF data: "Curated by Paata Ivanisvili". The acknowledgments sentence is exact and occurs once.
- No other product or company names, no e-mail addresses. 18 references, all cited.
- Issues 1 to 3 and the optional items 1 to 5 were inserted in a private copy: 12 pages, no errors, no overfull boxes. Item 6 was not compiled.
- The report of the other auditor was not opened. Nothing in the repository was changed.
