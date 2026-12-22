Curated by Paata Ivanisvili

# STATUS — paper/averaged-wave-operators

**Status: draft 1, before the paper audits** (22 December 2026, 08:30 PT).

- Title: "A criterion for Kapustin's conjecture on averaged wave operators". 27 pages (26 and four references), `amsart`.
- Target: `targets/averaged-wave-operators-2` (problem N013, second pass; Nazarov–Volberg 2002, Section 7, item 1).
- The paper answers both questions of Section 1.5 of `paper/almost-intertwiners-singular`. The dated note for that paper is prepared below and has not been applied.

| File | md5 |
|---|---|
| `main.tex` (1238 lines) | 589bbee4e3a89502b32f40df75ed4efd |
| `main.pdf` (27 pages) | 5dbe84bd9579d6674dbffc16da07d441 |

Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, warnings, undefined references, overfull or underfull boxes. Auxiliary files removed.

## Statements and what covers them

H = hostile audit (`audit_hostile_A.md`, `audit_hostile_A_v2.md`); B = blind reconstruction (`blind_reconstruction_A.md`, `_C`, `_D`, `_E`). All verdicts are VALID.

| Paper | Content | H | B |
|---|---|---|---|
| Theorem 1 | criterion: the conjecture holds on L²(μ) iff μ(B(x,2r))/μ(B(x,r)) → 1 in measure; rank ≤ 3 is enough; every rank r ≥ 3 | yes | **only with rank ≤ 5 in place of 3** |
| Corollary 2 | pairs of unitary operators | yes | **only with rank ≤ 5** |
| Corollary 3 | examples of both kinds | yes | yes |
| Theorem 4 | past → I, future → 0, one singular measure, every r ≥ 3 | yes | yes |
| Theorem 5 | necessary condition for two different limits | yes | yes |
| Theorem 6 | Cantor measures, 0 < λ ≤ 1/3 (λ = 1/3 is the classical one) | yes | yes |
| Theorem 7 | X = m(U) + Σ b_j(U)α_j(V) | yes | yes |
| Corollary 8 | bounded symbols | yes | yes |
| Theorem A (Bessonov), short proof | known; own proofs in H and in B | yes | yes |

**Marked: covered by one check only.** The number three in Theorem 1(b), the last sentence of Theorem 1 and the number three in Corollary 2 (Sections 5–8 of the paper). Statements for a blind reconstruction: `blind_statements_A_v2.md`, hints `blind_hints_A3.md`. If this check should fail, "3" becomes "5" and the proof of `constructor_A.md`, Sections 5 and 6, or of B, Sections 2 and 3, takes the place of Sections 5–8.

**Remarks that no third person has read.** Remark 9.1 (convergence almost everywhere only for discrete measures) and Remark 16.1 (the necessary condition is not sufficient) are observations of the hostile auditor; I derived them again. The last sentence of Section 3 (uniform convergence) is also his. All three have complete proofs.

## Sources

| File in `targets/averaged-wave-operators-2` | md5 |
|---|---|
| `constructor_A_v2.md` (Theorems 1 and 4, Corollaries 2 and 3) | 6923084c56540f50c7b9ebb6c7a4045c |
| `supplement_C.md` (Theorem 5, Theorem 6 for λ < 1/3) | 0441c7c6ac48d8b44fe140616ff4dd23 |
| `supplement_D.md` (Theorem 7, Corollary 8, Theorem A) | f12e81962403884347aa277c76257f33 |
| `supplement_E.md` (Theorem 6 for λ = 1/3) | 1841d9b0cd685dd1c0104cc0d241f9fb |
| `audit_hostile_A.md` | 19737a73cfd153a6e7fa30d1bbf11dd1 |
| `audit_hostile_A_v2.md` | d18a0fdbce1d5799f0cd85444684c833 |
| `blind_reconstruction_A.md` | 7270e9d7d49c5eeed02723602b159b15 |
| `blind_reconstruction_C.md` | 15e83d8daefd876f477b8fe5b09f4f32 |
| `blind_reconstruction_D.md` | 33a97d65384c640e321f50a5371eafbe |
| `blind_reconstruction_E.md` | 32bff5228f4ee609db4855b5247e2614 |

## Corrections from the checks that are included

- F1 (orientation of the example with the Riesz projection): Section 1.3. F2 (renewal theorem for functions on the line): Section 14.2.
- R1 (the dual measure may have atoms; reading of the integrand on the diagonal): Section 5. R2 (two meanings of B_J): Section 7.1. R3 (credit to Kapustin 2012 and 2013 for functions of the perturbation V): Section 1.5. R4: not relevant here. R5: the remark on small scales now refers to Theorem 5.
- Supplement C, cosmetic point: example after Lemma 15.1.
- Supplement D, credits: Kapustin 2013, Cima–Ross–Wogen 2008, Sarason 2007 (Section 1.4); Bessonov–Kapustin 2015 for one term in Corollary 8. Wording: "in every counterexample at least one of the functions is unbounded".
- Supplement E: Theorem 5 is not sufficient (Remark 16.1).

## Deviations from the reports

1. **Theorem 4: the proof is that of B (Sections 5 and 6 there), rewritten; not that of `constructor_A_v2.md`.** It is half as long, has one kind of generation instead of two, and one fixed point argument instead of two. Changes against B: (i) another example for one generation, t = (−12, −3, 4, 6), a = (6, 7, 0, 0), g_i = 1/t_i, h = (86, 15, 22, 40), found from the relation Σ1/t_i = 0; the surjectivity of the derivative is proved by hand (determinant −2310), while B refers to exact computer arithmetic; (ii) the first scale is κ instead of 1/100, because the error in (6.3) of B is O(D_v²) and has to be O(δ) also in the first generation (harmless slip in B); (iii) the locality estimate has no exceptional short words. The hostile audit checked the constructor's proof line by line; that proof stays valid as a second one.
2. Theorem 7: the formula α_j = ½·conj(Φ*Va_j) of B is used; it agrees with the one of the supplement, since A_j = ½Va_j. The proof is shorter.
3. Corollary 8 and Theorem A: the proofs by transposition of H and B replace the estimate of kernels in the supplement. Corollary 8 no longer uses Bessonov's theorem or the singularity of μ.
4. Corollary 3(i): singularity by Kakutani's theorem.
5. Lemma 2.3 and Section 2.2 collect the arguments with transposed operators that were repeated in the reports.
6. In Section 8.1 of `constructor_A_v2.md` the definition of γ_m is missing (γ_m = κ_m^{1/2} for odd m, κ_{m−1}^{1/2} for even m). It is no longer needed in the paper.

## What a referee should check first

1. Lemma 5.3(c), the exact formula without cancellation, and the bracket after (5.5).
2. Lemma 6.1, the three cases; Lemma 7.1, Case II, and the order of the constants η, δ; K; K₁, b, ε; ε₂, c₁, C₃; ε₁; L₁.
3. Section 8.3: conditions (1)–(4) in the given order.
4. Lemma 10.1 (all by hand), Lemma 11.1(c), Proposition 13.1 (locality), and (14.2) for ν = 2, where the exact cancellation (13.3) is used. **This text has not been read by anybody but the writer.**
5. Section 16.2, Step 2: the count of the exceptional pairs of cells.
6. Section 17.3, formulas (17.3) and (17.4), and Section 17.5.

## Computations (evidence only; the paper does not rely on them)

`targets/averaged-wave-operators-2/code_A/`: `check_one_generation.py` (new: Lemma 10.1 exactly, and the construction of Sections 11–14 on trees with up to 256 points: rank three, bounded norms, mean of the averages −0.262, −0.252, −0.247 for κ = 0.0025, 0.001, 0.0003, predicted limit −0.240), `check_dual.py`, `check_structure.py`. Programs of the checks: `code_audit_A/`, `code_blind_A/`, `code_blind_CD/`.

## Bibliography

23 entries, all cited. Compared with Crossref: all except Feller and Stein (the server refused these two queries). New after the checks: Cima–Ross–Wogen, Sarason, Kapustin 2013.

- *Opened by the writer:* Bessonov (arXiv), Bessonov–Kapustin (arXiv), Kapustin 2010 (pp. 48–51 of the Russian original: Conjecture 1.2, p. 50), Kapustin 2012 (Theorem 4.3 and its proof), Kapustin 2013 (Russian original: Sections 1–4, Theorem 3.1, Corollary 4.2), Cima–Ross–Wogen (Theorem 1.18), Sarason (Section 12).
- *Quoted from our older paper, where both audits checked them:* the quotation from Nazarov–Volberg (authors' preprint; the text is identical), Kapustin 2005, 2010 (Theorems 6.1, 7.1), 2015 (Theorem 1.1).
- *Not opened:* Clark, Donoghue, Feller, Hytönen, Kakutani, Lacey, Lacey–Sawyer–Shen–Uriarte-Tuero, Mattila, Poltoratski–Sarason, Stein, Wiener, Bickel–Culiuc–Treil–Wick (abstract only).

## Dated note for `paper/almost-intertwiners-singular` (version 1.2; to be applied only after the record)

Checked against `main.tex`, md5 90cbd684dc886f59e63b7ebce33bf509: every old text occurs exactly once; with the changes the paper compiles without warnings, still 16 pages. Three later references are renumbered.

1. Old: `\date{Version 1.1, 22 December 2026}`
   New: `\date{Version 1.2, 22 December 2026}` (adapt the day)
2. Section 1.5. Old: `We do not know the answers to the following questions.`
   New: `The following questions were open when this paper was written. Both have been answered since (see the note added in version~1.2 below).`
3. Section 1.5, end. Old: `A criterion by testing conditions on the spectral measures is still missing for $r\ge2$.` followed by an empty line and `\subsection{Notation}`
   New: the same with the following paragraph in between:

```latex
\emph{Note added in version~1.2 (December 2026).} Both questions above are answered in \cite{AWO}. The answer to the first question is negative. Let $U$ be the multiplication by the independent variable on $L^2(\mu)$, and let $B(x,r)$ be the open arc of length $2r$ with the centre $x$. The Ces\`aro means of \eqref{eq:seq} with $U_1=U_2=U$ tend to zero for all bounded operators $X$ with $\rank(XU-UX)\le3$ if and only if $\mu(B(x,2r))/\mu(B(x,r))$ tends to $1$ in $\mu$-measure as $r\to0$, and then they tend to zero for all bounded operators $X$. There are singular measures without atoms that satisfy this condition. If a singular measure $\mu$ without atoms does not satisfy it, then for every $r\ge3$ there is a counterexample $X$ on $L^2(\mu)$ with $\rank(XU-UX)=r$. The answer to the second question is affirmative. There is a singular measure $\mu$ without atoms such that for every $r\ge3$ there is an operator $X$ on $L^2(\mu)$ with $\rank(XU-UX)=r$ for which the averages of $U^nXU^{-n}$ converge to $I$ and the averages of $U^{-n}XU^n$ converge to $0$. Not every measure for which the conjecture fails has this property; for example, the classical Cantor measure does not have it.
```

4. Bibliography. Old: `\bibitem{N013}`
   New: `\bibitem{AWO}` with the entry `Curated by Paata Ivanisvili, \emph{A criterion for Kapustin's conjecture on averaged wave operators}, December 2026, unrefereed preprint.`, an empty line, and `\bibitem{N013}`.

Also outdated there: `STATUS.md` ("The two questions listed in Section 1.5 are still open"). After the note is applied, "version~1.1" in entry [19] of the new paper becomes "version~1.2".

## Open points

- A blind check of Theorem 1 with rank three (see above).
- Testing conditions for the existence of X with a commutator of rank r ≥ 2. The status "partial" of N013 does not change.
- For which measures two different limits are possible, for example for the Cantor measures with 1/3 < λ < 1/2.
