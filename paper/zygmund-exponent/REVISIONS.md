Curated by Paata Ivanisvili

# Revisions — paper/zygmund-exponent

## Revision 1

Revision 1 answers the two paper audits of the version with `main.tex` md5 b7e697bcd409929077dddd796171a0be and `main.pdf` md5
72d04bd96a03673a2e813dc94bc64e89 (17 pp.):

- `AUDIT_paper_1.md` (audit 1): PASS WITH FIXES; required items M1, M2, S1–S4, C1, P1.
- `AUDIT_paper_2.md` (audit 2): PASS WITH FIXES; required items M1, M2, S1–S3, P1–P3.

Every required item of both audits is applied, with the auditors' replacement texts. Where both audits address the same passage, the two
texts are merged so that the result contains the content of both; the row says how. Each change replaces text inside one source line, so
the line numbers below are valid for both versions of `main.tex` (780 lines). Item ids such as "1-M1" mean audit 1, item M1; "1-§8.2" is
item 2 of §8 of audit 1 and "2-§2.4" is item 4 of §2 of audit 2 (the optional lists).

Revised version: `main.tex` md5 60eaa1b059091b4321d0d8a51df759d4, `main.pdf` md5 a8f26972a21a278c1b62cb75ee8d7938, 18 pp.

### Required fixes

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | M1 | Remark 4.6, last sentence (l. 441) | Merged with 2-M2. The supremum "grows with exponent at most 1 (Corollary 4.5), and with exponent exactly 1 if moreover N(μ) ≥ 8/(9π²e⁴μ²) for small μ (Proposition 6.2: the set S_p in the proof of Proposition 6.2(ii) lies in [0, 2p²) with 2p² ≤ 8/(9π²e⁴μ²) < μ⁻²)". New last sentence: "Some lower bound on N(μ) is needed: if N(μ) is bounded, then Λ has boundedly many elements, and Theorem 1.4 of [Na1] gives log C(E,Λ) = O(log 1/μ)." The two-part form and the threshold are those of 2-M2; the parenthesis and the last sentence are those of 1-M1. The threshold of 2-M2 is smaller than the μ⁻² of 1-M1, and the parenthesis of 1-M1 shows that it suffices. |
| 1 | M2 | Proposition 6.5: statement, last sentence (l. 644); proof, last sentence (l. 648) | Statement, merged with 2-M1: "The bound for dim V holds for every Λ ⊃ S_p + N, N ∈ ℤ, and so does the eigenvalue count if moreover Λ ∈ 𝒵_R for some R, that is, R(Λ) < ∞ (for such Λ the operator T_J − μI is Hilbert–Schmidt, as in the proof of Lemma 2.1, so the spectrum of T_J in [0, μ/4] consists of eigenvalues of finite multiplicity); for instance for Λ_∞ and arcs of length 1/(12πep_l)." Proof, added after "use the subspace e_NW ⊂ L²_Λ.": "If moreover R(Λ) < ∞, then T_J − μI is a Hilbert–Schmidt operator (proof of Lemma 2.1), so the spectrum of T_J in [0, μ) consists of eigenvalues of finite multiplicity, and the min–max principle applies there." |
| 1 | S1 | Abstract (l. 46) | Merged with 2-S1: "for a family of periodic multi-scale ("Swiss cheese") sets with at most n = [8R/μ(E)] levels of holes of relative size at most 1/(n+1) (under mild divisibility and size conditions), uniformly in the ratio of consecutive scales; for holes of relative size exactly 1/(n+1) the one-step bound gives nothing uniform for these sets." The parenthesis is from 2-S1, the rest from 1-S1. |
| 1 | S2 | §8, "Summary of the scope" (l. 732) | Merged with 2-S3: "and for the periodic Swiss-cheese sets of Corollary 5.9, with at most n levels of holes of relative size at most 1/(n+1) and the side conditions 4 ∣ ρQ, d₁ < μ/2, M ≥ 8 (uniformly in the ratio of scales);". The side conditions are added as the revision request asks. |
| 1 | S3 | Problem 8.5 (l. 729); Remark 7.2, last sentence (l. 695) | Problem 8.5, merged with 2-S3: "by Corollary 5.9 its sets E cannot be periodic Swiss-cheese sets satisfying the hypotheses of that corollary (at most n levels, holes of relative size at most 1/(n+1), 4 ∣ ρQ, d₁ < μ/2, M ≥ 8)." Remark 7.2, with the wording of 2-§2.4: "Corollary 5.9 verifies the bound C(E,Λ) ≤ e^{w_{A′}(μ)}, which (ML1) gives through Proposition 7.1(a), on the periodic Swiss-cheese sets of that corollary (at most n levels, holes of relative size at most 1/(n+1), 4 ∣ ρQ, d₁ < μ/2, M ≥ 8)." |
| 1 | S4 | §1.2, item (4) (l. 140) | The parenthesis ends "…, the scales decreasing by a factor Q, under the side conditions 4 ∣ ρQ, d₁ < μ/2 and M ≥ 8 of Theorem 5.8 and Corollary 5.9)". This text contains 2-S2. |
| 1 | C1 | Bibliography, [Ma] (l. 752) | "Cited as in [Be], whose abstract refers to a theorem of Mandelbrojt on p. 84 of this book." |
| 1 | P1 | §1.2, item (1) (l. 130) | "Let n ≥ 1 and 0 < τ ≤ 1." inserted after "(Theorem 3.1)."; "on a set G of measure γ > 0". This text contains 2-P1. |
| 2 | M1 | Proposition 6.5, statement, last sentence (l. 644) | Merged with 1-M2 (text in that row). The bound for dim V is stated for every Λ ⊃ S_p + N, the eigenvalue count for Λ ∈ 𝒵_R, with the parenthesis of 2-M1 (T_J − μI is Hilbert–Schmidt; the spectrum in [0, μ/4] consists of eigenvalues of finite multiplicity). The example Λ_∞ is kept. |
| 2 | M2 | Remark 4.6, last sentence (l. 441) | Merged with 1-M1 (text in that row): "grows with exponent at most 1 (Corollary 4.5), and with exponent exactly 1 if moreover N(μ) ≥ 8/(9π²e⁴μ²) for small μ (Proposition 6.2: …)". |
| 2 | S1 | Abstract (l. 46) | Merged with 1-S1 (text in that row); "(under mild divisibility and size conditions)" is from 2-S1. |
| 2 | S2 | §1.2, item (4) (l. 140) | Covered by 1-S4: "under the side conditions 4 ∣ ρQ, d₁ < μ/2 and M ≥ 8 of Theorem 5.8 and Corollary 5.9". |
| 2 | S3 | Problem 8.5 (l. 729); §8, "Summary of the scope" (l. 732) | Merged with 1-S3 and 1-S2 (texts in those rows): "its sets E cannot be periodic Swiss-cheese sets satisfying the hypotheses of that corollary (…)"; "with at most n levels of holes of relative size at most 1/(n+1) and the side conditions …". |
| 2 | P1 | §1.2, item (1) (l. 130) | Covered by 1-P1: "Let n ≥ 1 and 0 < τ ≤ 1." |
| 2 | P2 | §1.2, item (5) (l. 141) | "in particular D₁(m) ≥ exp(c₁/m) for 0 < m ≤ 1/(9πe²), with c₁ = 2/(3πe²)"; "On arcs of length μ = 1/(12πep)". |
| 2 | P3 | Remark 3.8(2) (l. 373) | Begins "(2) (Sketch, not used in this paper.) An alternative proof …". The last sentence is shortened as in 1-§8.6 (below). |

### Edits for consistency with the scope fixes

The audits list the abstract, §1.2(4), Remark 7.2, Problem 8.5 and the §8 summary. Two further sentences summarized the Swiss-cheese
result in the same way and were changed for the same reason.

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1, 2 | 1-S1–S4, 2-S1–S3 | §1.2, "Credits and novelty" (l. 145) | "… and for the Swiss-cheese sets of Corollary 5.9 are new" (was "for Swiss-cheese sets"). |
| 1, 2 | 1-S1–S4, 2-S1–S3 | §1.3, end (l. 152) | "… by a different argument, for the periodic Swiss-cheese sets of Corollary 5.9" (was "for periodic Swiss cheese"). |

### Optional items taken (no change of content)

| Audit | Item | Location | New text (brief) |
|---|---|---|---|
| 1 | §8.2 | Remark 4.6, first sentence (l. 441) | "the proof of Theorem 3.6 (§1.3), log C ≲ R²μ⁻² log(R/μ)" (was "Theorem 3.6, …"). |
| 1 | §8.3 | §1.3 (l. 148) | "(l. 4088–4095)" (was 4087–4095). |
| 1 | §8.4 | §1.1, quotation of Mandelbrojt's theorem (l. 107) | "[the source prints [0, ℕ] here]" after "for each N = 1, 2, …". |
| 1, 2 | 1-§8.5, 2-§2.1 | Remark 5.10(1) (l. 594) | "The proof uses only Q ≥ 36, which follows from ρQ ≥ 4 and ρ ≤ 1/9;" (text of 2-§2.1). |
| 1 | §8.6 | Remark 3.8(2), last sentence (l. 373) | "This route gives Theorem 3.1 with another absolute constant." |
| 1, 2 | 1-§8.8, 2-§2.2 | Corollary 4.7(ii) (l. 449) | "; and, by Corollary 4.3, E is not a union of at most exp(cμ^{1−β}) arcs" (text of 2-§2.2). |
| 2 | §2.4 | Remark 7.2, last sentence (l. 695) | Merged into 1-S3 (above). |
| 2 | §2.5 | Bibliography, [Ma] (l. 752) | Superseded by 1-C1 (above). |
| 2 | §2.6 | Bibliography, [Zy] (l. 776) | "(Zbl 0032.06301)" added; the identifier was checked on zbMATH. |
| 2 | §2.7 | Proposition 6.5, proof (l. 648) | Covered by the sentence of 1-M2 (the min–max principle below the essential spectrum). |

### Optional items not taken

- 1-§8.1 and 2-§2.3 (how Mandelbrojt's constant depends on R). Either change would alter content: weakening "exp(B(R)/μ)" in §1.2 and
  "≲ RK/μ", "≲ RN/μ" in Remarks 4.4 and 4.6, or adding the gluing argument that B depends on Λ only through R.
- 1-§8.7 (abstract: "up to logarithmic factors (depending on K only through log K)", and the same for N). It changes how the abstract
  states the results.
- 1-§8.9 (writing \cite[Theorem~3.6]{Na1} at the first use in each section). This is a presentation change spread over several sections and
  is not needed for correctness.

### Not changed

The title, the author line and the acknowledgment line are unchanged. No theorem, lemma or corollary statement changes except the
extension clause of Proposition 6.5; Corollary 4.7(ii) only changes its justification ("by Corollary 4.3" instead of "in particular"). No
proof changes except the added last sentence of the proof of Proposition 6.5. `code/` is unchanged (25 checks, all pass).

### Build

Three pdflatex passes in /tmp (the PDF was copied here). The log has no warnings, no undefined references and no overfull or underfull
boxes. There are no auxiliary files in this directory. The paper has 18 pp. (17 before); the bibliography now starts on p. 18. The PDF
Author is "Curated by Paata Ivanisvili"; Creator and Producer are empty.

## Version 1.1 (23:12 PT, 21 December 2026): the exponent for Rademacher Fourier series

Reason: the paper compares its problem with the inequality for Rademacher Fourier series and quotes the power 4 of the companion paper; the optimal power there is 2 (sheet N080). Places of `main.tex` that differ from version 1 (revision 1, the final text of 7 December 2026):

1. §1.4 (Related work), after "the companion paper \cite{Iv} lowers it to $4$ by a dimension bound for the exceptional subspace.": added "(Note added in version~1.1: in that setting the optimal power is $2$, and it is attained \cite{N080}; the proof uses this dimension bound.)"
2. Bibliography: new entry [N080].
3. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references. 18 pages, metadata unchanged.
md5: `main.tex` d7d25f36a3fd1330b5278c2a12a3efaf, `main.pdf` 51dde0ad4428ee41ed3d20b603d604c5.

## Version 1.2 (02:25 PT, 22 December 2026): a note on the power 2 without loss; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (papers that mention newly recorded results); sheet N133, item (a).

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.2, 22 December 2026}`
2. Section 1, paragraph on the bounds for the exponent, end.
   - Old: `So $\beta^*<2$ would improve the power $\frac12$ in Corollary~3.7 for the whole class.`
   - New: `So $\beta^*<2$ would improve the power $\frac12$ in Corollary~3.7 for the whole class. (Note added in version~1.2, December 2026: by \cite{N133} the loss $\eps$ in Theorem~3.6 can be removed. There is an absolute constant $C$ with $C(E,\Lambda)\le\exp\{C\,R(\Lambda)^2\mu(E)^{-2}\}$ for every measurable $E$ with $\mu(E)>0$; and in the result of \cite{Na2} just mentioned $\frac4p+\eps$ can be replaced by $\frac4p$. This does not change $\beta^*$.)`
3. Bibliography, new entry.
   - Old: `\bibitem[Na1]{Na1}`
   - New: `\bibitem[N133]{N133}
Curated by Paata Ivanisvili, \emph{Optimal exponent $\beta^*$ in the quantitative Zygmund theorem}, problem sheet N133 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[Na1]{Na1}`
4. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` e0d94e41971d0faac66c51183853795d, `main.pdf` 6fd658258cc5f90f216177452225e726. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (02:58 PT, 22 December 2026): credit to Kovrizhkin; the logarithm in Remark 4.6; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT; part (1); `targets/hadamard-log-power/second_check_proposition_B.md`, Section 6; sheet N133.

1. Version line on the first page.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 1.3, 22 December 2026}`
2. Section 1.1, dated note at the end of the paragraph on the bounds for the exponent.
   - Old: `(Note added in version~1.2, December 2026: by \cite{N133} the loss $\eps$ in Theorem~3.6 can be removed. There is an absolute constant $C$ with $C(E,\Lambda)\le\exp\{C\,R(\Lambda)^2\mu(E)^{-2}\}$ for every measurable $E$ with $\mu(E)>0$; and in the result of \cite{Na2} just mentioned $\frac4p+\eps$ can be replaced by $\frac4p$. This does not change $\beta^*$.)`
   - New: `(Note added in versions~1.2 and~1.3, December 2026: the loss $\eps$ in Theorem~3.6 can be removed. With a logarithm in its place the bound has been in print since 2003: Kovrizhkin \cite[Lemma~1]{Ko} states $C(E,\Lambda)\le(CR/\mu(E))^{(CR/\mu(E))^2}$, $R=R(\Lambda)$, with an absolute constant $C$, also for real frequencies. By \cite{N133} the logarithm is not needed: $C(E,\Lambda)\le\exp\{C\,R(\Lambda)^2\mu(E)^{-2}\}$ for every measurable $E$ with $\mu(E)>0$; and in the result of \cite{Na2} just mentioned $\frac4p+\eps$ can be replaced by $\frac4p$. This does not change $\beta^*$.)`
3. Section 1.4 (related work), new sentence before "In a different setting".
   - Old: `Sartori \cite{Sa} gives a proof of the former and uses it for toral eigenfunctions. In a different setting,`
   - New: `Sartori \cite{Sa} gives a proof of the former and uses it for toral eigenfunctions. Kovrizhkin \cite[Lemma~1]{Ko} has the exponent $2$ for all $\Lambda$ with $R(\Lambda)<\infty$, with a logarithm in place of the $\eps$ of \cite{Na1}. (Added in version~1.3; for the bounds without $\eps$ and without logarithm see the note in \S\ref{sec:problem}.) In a different setting,`
4. Remark 4.6, first sentence.
   - Old: `the proof of Theorem~3.6 (\S\ref{sec:budget}), $\log C\lesssim R^2\mu^{-2}\log\frac R\mu$; and`
   - New: `the proof of Theorem~3.6 (\S\ref{sec:budget}), $\log C\lesssim R^2\mu^{-2}\log\frac R\mu$ (by \cite{N133} the logarithm can be dropped); and`
5. Bibliography, new entry.
   - Old: `\bibitem[LW]{LW}`
   - New: `\bibitem[Ko]{Ko}
O.~Kovrizhkin, \emph{A version of the uncertainty principle for functions with lacunary Fourier transforms}, J. Math. Anal. Appl. \textbf{288} (2003), no.~2, 606--633, \href{https://doi.org/10.1016/j.jmaa.2003.09.015}{doi:10.1016/j.jmaa.2003.09.015}.

\bibitem[LW]{LW}`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 855fe81d41c544ecb06cd4b5c475337c, `main.pdf` 8a9c59416d234e2e530b0afeb05c4e3f. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.4 (04:36 PT, 22 December 2026): a note on Hadamard gaps; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026; `targets/hadamard-log-power/AUDIT.md`; `paper/rademacher-fourier-exponent-two`, version 2.0, Theorem 3.

1. Version line on the first page.
   - Old: `\date{Version 1.3, 22 December 2026}`
   - New: `\date{Version 1.4, 22 December 2026}`
2. Section 1.4, after the sentence on Sartori.
   - Old: `Sartori \cite{Sa} gives a proof of the former and uses it for toral eigenfunctions. Kovrizhkin`
   - New: `Sartori \cite{Sa} gives a proof of the former and uses it for toral eigenfunctions. (Note added in version~1.4, December 2026: for Hadamard gaps the power $10$ can be replaced by $2$, for every measurable $E$ and with a constant that depends only on the ratio of the gaps \cite[Theorem~3]{Iv2}; for the spectrum $\{2^k\}$ the power $2$ is optimal, even for arcs.) Kovrizhkin`
3. Remark 6.4, on Hadamard lacunary sequences.
   - Old: `and Nazarov \cite{Na2} proves $C(E,\Lambda)\le\exp\{B\log^{10}\frac2{\mu(E)}\}$ for all $E$. More generally,`
   - New: `and Nazarov \cite{Na2} proves $C(E,\Lambda)\le\exp\{B\log^{10}\frac2{\mu(E)}\}$ for all $E$ (now with the power $2$ in place of $10$, see the note in \S\ref{sec:related}). More generally,`
4. Bibliography, new entry. The labels of the other references do not change.
   - Old: `\bibitem[Ko]{Ko}`
   - New: `\bibitem[Iv2]{Iv2}
Curated by Paata Ivanisvili, \emph{The sharp exponent in the distributional inequality for Rademacher Fourier series and for series with Hadamard gaps}, preprint, 2026.

\bibitem[Ko]{Ko}`

No theorem, proof or number of a statement changed.

md5: `main.tex` b53171a0d4dba47f1c1f6ae4bc58dc6d, `main.pdf` 617c7f69448707bdc352191caf0e98e4. Build: as described in `STATUS.md`. No git command that writes was run.

## Dated notes (29 December 2026, 23:00 PT)

29 December 2026, 23:00 PT, version 1.5: dated notes: the exponent β* is 1 (paper `zygmund-exponent-one`); this answers the main question of the paper. No theorem and no proof changed. `main.tex` md5 2352b306c6b7fd70a5e0e5cced78d686.
