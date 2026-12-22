# Revisions — paper/rademacher-exponent

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH FIXES)

Every required fix of both audits is applied; no optional suggestion that changes content was taken. Page count unchanged (16 pp.).

| Fix | Location | Change |
|---|---|---|
| Audit 1 S1 | Abstract | Added: "Thus the optimal power κ* in this inequality satisfies 2 ≤ κ* ≤ 4; its exact value remains open." |
| Audit 1 S1 | §1.2, end of the paragraph after Corollary 1.2 | Added: "The exact value of κ* remains open; see Section 8." |
| Audit 1 P1 = Audit 2 S1 | §1.3, last sentence | Now: "Since Theorem 1.3 is sharp up to the constant, the bad subspace for the threshold ½μ(E) cannot in general be taken smaller, and within this scheme a further improvement has to come from a larger gain per step or a cheaper step; this is discussed in Section 7." |
| Audit 2 M1 | §1.5 "The bounds 2 ≤ κ* ≤ 6" (also used in Remark 7.6(iii)) | f_N = Σ_{\|n\|≤N} a_n φ_{2n} = Σ ξ_{2n} a_n e(2nθ), with the note "(in [NNS] the sign at the frequency 2n is written ξ_n)"; X_N is the event ξ_{2n} = 1 for all \|n\| ≤ N. μ(E_N), ‖f_N‖ and the ratio are unchanged ((ξ_{2n}) has the law of (ξ_n)). |
| Audit 2 C1 | §1.5 "Tools" | "bounds of this kind for real subspaces appear, for example, in [TV, Lemma 2.2] (the distance from a random sign vector to a fixed subspace, proved there with Talagrand's convex-distance inequality; see [Ta]) and in [RV, Corollary 3.1], where they are deduced from the Hanson–Wright inequality." (no priority claim; no "projection lemma") |
| Audit 2 C1 | Remark 3.6 | "For real subspaces, concentration of the norm of such projections around √d (equivalently, of the distance to the orthogonal complement) is proved in [TV, Lemma 2.2], by means of Talagrand's convex-distance inequality (see [Ta]), and in [RV, Corollary 3.1], ..." |
| Audit 2 P1 | After the proof of Lemma 7.3 | "need not be preserved by the step, so the lemma cannot be iterated as it stands." |
| Audit 1 (STATUS) | `STATUS.md` | The claim "the abstract says this" is now true; md5 values and the audit record updated. |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 c574e09b60128e598950c026fe1cf650; `main.pdf` md5 79d41c836bcb14544c94456786dc4ac1.

## Version 2, revision 1 (2026-12-09, after the version-2 paper audits; both PASS WITH FIXES)

Audits, read in full: `AUDIT_paper_1_v2.md` (md5 dd7f6d9b…; one required fix; optional (a)–(f)) and `AUDIT_paper_2_v2.md`
(md5 089ee010…; required R1, R2; optional O1–O5). Both audit version 2: `main.tex` md5 2fa9321438611ef2c8d406a0de8077cb, `main.pdf`
md5 8262ebf09d4d20726eaa3783f892bed7.

- **Required fixes.** All are applied. Audit 1's fix and R2 concern the same sentence, so they are merged into one sentence (item 1).
- **Optional suggestions.** Every one is a correction or a clarification, and all are adopted. Where the two audits propose different
  texts for the same place, the merge is stated in the item.
- **Unchanged.** No theorem statement, proof, constant or numbering changes. Page count unchanged (25 pp.).
- **Line numbers.** "Old" refers to version 2, "new" to this revision. The new first line (item 3) shifts every later line by one.
  Audit 1 cites l. 459, l. 794 and l. 1077 for its suggestions (b), (e) and (f); in version 2 these passages are at l. 458, l. 795 and
  l. 1076.

### Required fixes

1. **Audit 1, required fix 1, merged with audit 2, R2.** §10, the paragraph after Problem 10.1, third sentence (p. 24).
   l. 1089 → l. 1090.
   - Old: `A power below $3$ requires steps with a larger relative gain.`
   - New: `Within spreading schemes of the kind used in this paper, a power below $3$ would require steps with a larger relative gain.`
   - The two proposed texts are:
     - audit 1: `Within the spreading schemes of this paper, a power below $3$ would require steps with a larger relative gain.`
     - audit 2: `Within schemes of the kind used in this paper, a power below $3$ requires steps with a larger relative gain.`
   - The merged sentence takes "spreading schemes" and the conditional "would require" from audit 1, and "of the kind used in this
     paper" from audit 2. This matches "the schemes above" and "In such a scheme" in the next two sentences.
2. **Audit 2, R1 (contains audit 1, optional (c)).** Remark 8.2(a), last sentence (p. 18). l. 832 → l. 833.
   - Old: `So the last term cannot be omitted when $N\ge2$.`
   - New: `For every $N\ge2$, the set $E=\Omega\times J_0$ with $\gamma=\beta=1$ and $0\le s\le\frac1N$ also gives equality: all terms on the right vanish except the last one, and $\Delta_s(E)=s=\frac{sN}\beta\mu(E)$. So the last term cannot be omitted when $N\ge2$.`
   - This is audit 2's exact text. Audit 1 (c) proposes the same example in a shorter sentence
     (`For every $N\ge2$, the set $E=\Omega\times J_0$ with $\gamma=\beta=1$ also gives equality.`). Its content is contained in the
     new text, so it is not added separately.
   - Check by hand:
     - for γ = 1, J₀ is the only white interval, so W₁ = E, and μ(W₁∖E) = μ(E ∩ B₁) = 0 (with β = 1 the third term is the same);
     - μ(E) = 1/N, so the last term is sN·μ(E) = s;
     - (J₀ + s)∖J₀ = [1/N, 1/N + s), with no wrap-around because s + 1/N ≤ 2/N ≤ 1, so Δ_s(E) = s.
   - Check by code: a new check in `code/check_v2.py` (`check_remark82_single`) uses exact interval arithmetic.
     - It covers every 2 ≤ N ≤ 200, odd and even, with 13 shifts s ∈ [0, 1/N] per N, including 0, 1/N and non-grid rationals.
     - It computes the white and black intervals from the densities and tests that the first three terms vanish and that
       Δ_s(E) = s = (sN/β)μ(E).
     - Result: 2587 cases, 0 failures.
     - Controls run in /tmp: the interval routines agree with a cell model on 3000 random cases. With E = Ω × [0, 2/N) the same test
       flags all 114 cases, because there the last term is 2s while Δ_s(E) = s.

### Optional suggestions adopted

3. **Audit 2, O1.** Preamble. New l. 1, before `\documentclass{amsart}`, which moves from l. 1 to l. 2.
   - Old: (no line)
   - New: `\pdfsuppressptexinfo=-1`
   - Effect: the PDF Info dictionary no longer contains the `PTEX.Fullbanner` entry (the version string of the TeX engine). Title,
     Author ("Curated by Paata Ivanisvili"), the empty Creator and Producer, and the absence of a metadata stream are unchanged.
4. **Audit 2, O3.** §1.4 (p. 4). l. 164 → l. 165.
   - Old: `Heuristic~\ref{heur:cantor} explains why a spreading step at a single scale`
   - New: `Heuristic~\ref{heur:cantor} suggests that a spreading step at a single scale`
5. **Audit 1, (a), first place.** §1.4 (p. 4). l. 164 → l. 165.
   - Old: `they are hard for the method, not extremal for the inequality with $b=0$.`
   - New: `they are hard for the method, but with $b=0$ they cannot give a power larger than $2$.`
6. **Audit 2, O4.** §1.5, "Tools" (p. 4). l. 169 → l. 170.
   - Old: `The first new ingredient is a lower-tail estimate for quadratic forms in Rademacher variables (Lemma~\ref{lem:lowertail}), which we derive`
   - New: `The first new ingredient, the dimension bound (Theorem~\ref{thm:dim}), rests on a lower-tail estimate for quadratic forms in Rademacher variables (Lemma~\ref{lem:lowertail}), which we derive`
7. **Audit 1, (b).** §4, the paragraph after Lemma 4.6 (p. 10). l. 458 → l. 459.
   - Old: `and bound $\mu(W_\gamma\setminus E)$ from below by \cite[Lemma~C.2]{NNS};`
   - New: `and, in the first of their two cases, bound $\mu(W_\gamma\setminus E)$ from below by \cite[Lemma~C.2]{NNS};`
   - Checked against the proof of the spreading lemma in `data/src/P090/appendices_inp_file_v1_3.tex`:
     - in the first case (M₁τ ≤ 1, γ = Δ/8, M ∈ [M₁, 2M₁]) NNS use Lemma C.2;
     - in the second case (M = 1/τ, γ = Δ/2) they prove μ(W ∩ E^c) ≥ Δ/2 directly.
8. **Audit 1, (e).** §7, the paragraph after Heuristic 7.7 (p. 17). l. 795 → l. 796.
   - Old: `much shorter than`
   - New: `for small $\mu(E)$ much shorter than`
   - Context: `$M\tau\le16n^5\tau$, much shorter than $n\tau/\Delta=2n^2\tau/\mu(E)$`. The old string occurs once in `main.tex`.
9. **Audit 2, O2, merged with audit 1, (d).** Remark 8.2(b) (p. 18). l. 834 → l. 835.
   - Old: `In the proof of Lemma~\ref{lem:spreading} it forces $\gamma\le\frac\Delta8$ and $M\ge\frac{8n}\Delta$`
   - New: `In the proof of Lemma~\ref{lem:spreading} it forces $\gamma$ and $\frac nM$ to be at most of order $\Delta$ (\cite{NNS} take $\gamma=\frac\Delta8$ and $M\ge\frac{8n}\Delta$)`
   - This is audit 2's exact text. Audit 1 proposes `it leads \cite{NNS} to take $\gamma=\frac\Delta8$ and $M\ge\frac{8n}\Delta$`, and
     the parenthesis of O2 says the same.
   - Both texts agree with the source, where in the first case γ = Δ/8 and M ∈ [8n/Δ, 16n/Δ]. Together with item 7, §4 now says that
     Lemma C.2 is used only in that case.
10. **Audit 1, (a), second place.** Remark 8.9, first sentence (p. 22). l. 1013 → l. 1014.
    - Old: `but for $b=0$ they are not extremal for the inequality when`
    - New: `but for $b=0$ they satisfy the inequality with the power $2$ when`
11. **Audit 1, (f).** Remark 9.3(c) (p. 24). l. 1076 → l. 1077.
    - Old: `are dense in the measure algebra of $Q$, and $E\mapsto\int_E|f-b|^2\,d\mu$ is absolutely continuous`
    - New: `are dense in the measure algebra of $Q$, the sections of $\bigcup_i\Omega_i\times I_i$ are finite unions of closed arcs of length at least $\min_i m(I_i)$, and $E\mapsto\int_E|f-b|^2\,d\mu$ is absolutely continuous`
    - The audit's clause is used verbatim. It is inserted as the middle item of the existing sentence "Indeed, …", not as a separate
      sentence.
12. **Audit 1, (a), third place.** §10, the paragraph after Problem 10.1, last sentence (p. 24). l. 1089 → l. 1090.
    - Old: `not extremal for the inequality (Remark~\ref{rem:atom}).`
    - New: `satisfy the inequality with the power $2$ (Remark~\ref{rem:atom}).`
    - The new string also occurs, unchanged, at the end of the paragraph after Heuristic 7.7 (l. 796). Audit 1 (a) takes that wording
      as its model.
13. **Audit 2, O5.** `STATUS.md`, "Version 2: reproducibility".
    - The test of Lemma 8.1 in `code/check_v2.py` is now described exactly: sections are unions of cells of ℤ/512, shifts are
      multiples of 1/512, and N divides 512.
    - The new check of item 2 is listed there.

### Optional suggestions not adopted
None. Audit 1 (c) and (d) are not applied in their own wording, because audit 2's texts for the same places (R1 and O2) contain them
(items 2 and 9).

### Code and build
- **Code.**
  - `code/check_v2.py` has one new check (item 2): 25 checks, ALL PASS, about 5 s single-threaded at nice 10. Its output
    `code/check_v2.txt` differs from the version-2 output only by the new line.
  - `code/check_constants.py` was rerun; its output is byte-identical to `code/check_constants.txt` (30 checks, ALL PASS).
- **Build.** Four pdflatex passes in a fresh directory (nice 10, timeout 600), all with exit code 0.
  - The final log has no warnings, no undefined references or citations, and no over- or underfull boxes.
  - The PDF text contains no "??". All new sentences appear in it.
- **PDF.** 25 pp., letter size. pdfinfo shows:
  - the Title unchanged and the Author "Curated by Paata Ivanisvili";
  - Creator and Producer empty;
  - no metadata stream and no PTEX entries.
- **Name scan.** A case-insensitive scan of `main.tex` and of the PDF text finds only the acknowledgment line. There is no e-mail address.
- **md5.**
  - `main.tex` c2fb6b8d4793636ee68cb312408c185e
  - `main.pdf` a88c8d663f00a04fd5f0dcfdc85d7c0d
  - `code/check_v2.py` 63e4a77d5fe4141b8e1cff67e19a8ef9
  - `code/check_v2.txt` edb75a4f0b490d3ab1cf643141b21028

## Version 3, revision 1 (2026-12-08 20:40 PT, coordinator)
Applied with the auditors' exact texts (old → new in `AUDIT_paper_1_v3.md` / `AUDIT_paper_2_v3.md`):
- R1 (both audits; §11, paragraph after Problem 11.7): auditor 2's replacement text — a single-scale step fills the holes of at most one level and gains about ηx; for η of order 1/n, below the range of Heuristic heur:cantor, a gain (c log n/n)x would need about log n levels.
- R2 (both audits; abstract): "on which, heuristically, the spreading scheme is slow".
- Optional (auditor 1): d = d_{Ω₁} pointer in the statement of the product-set theorem; "heuristically" in the matching sentence of the introduction; "reduces to Remark rem:atom up to the constant factor"; "where A ≥ 2 is the constant of Theorem thm:turanL2"; the roadmap sentence for Section sec:open.
No other change. Clean build, 33 pp.

## Version 4.1 (23:12 PT, 21 December 2026): the exponent 2 is attained

Reason: it has been proved that the inequality holds with $\exp(C\log^2\frac2{\mu(E)})$ for all measurable $E$ and all random constants $b$ with $\|b\|_\infty<\frac1{20}\|f\|$; so $\kappa^*=2$ (sheet N080; `targets/rademacher-exponent-2/AUDIT.md`). Only sentences on what is open and on the limits of the method are changed. Places of `main.tex` that differ from version 4:

1. Abstract.
   - Old: "... $2\le\kappa^*\le3$; whether the power $3$ itself is admissible, and the exact value of $\kappa^*$, remain open."
   - New: "... $2\le\kappa^*\le3$. (It has been proved since that the power $2$ is admissible for all sets, so $\kappa^*=2$; see the note in Section~\ref{sec:open}.)"
   - Old: "so a counterexample to the power $\kappa>2$ needs a spectral spread"; "We discuss what a power below $3$ would require and what a counterexample to the power $2$ would look like."
   - New: "so a counterexample to a power $\kappa>2$ would need a spectral spread"; "We discuss what a power below $3$ would require within the scheme of this paper, and what a counterexample to the power $2$ would have to look like; by the later result there is none."
2. After Corollary 1.2.
   - Old: "the exact value of $\kappa^*$ remains open (Section~\ref{sec:open})."
   - New: "the exact value of $\kappa^*$ was open when this paper was written, and it is $2$ (see the note in Section~\ref{sec:open})."
3. After Corollary 1.5.
   - Old: "whether $(\mathrm{DI}_3)$ itself holds remains open (Problem~\ref{prob:three})."
   - New: "whether $(\mathrm{DI}_3)$ itself holds was open when this paper was written (Problem~\ref{prob:three}). It has been proved since that even $(\mathrm{DI}_2)$ holds; see the note in Section~\ref{sec:open}."
4. End of the overview in Section 1: new sentence "By the later proof of $(\mathrm{DI}_2)$, Problem~\ref{prob:DL} has a positive answer, there is no counterexample of the kind described here, and the limits suggested by the two heuristics are limits of the scheme of this paper only (see the note in Section~\ref{sec:open})."
5. Section 7.
   - Old: "What would be needed for a better exponent is a $\tau$"; "Thus a gain proportional to $\mu(E)$ in every step cannot be obtained from the quantity $\Delta$ alone."; "there it suggests that steps at a single scale cannot give an exponent below $3$."; "Both remain open."
   - New: "What would be needed for a better exponent in this scheme is a $\tau$"; "Thus a gain proportional to $\mu(E)$ in every step of this scheme cannot be obtained from the quantity $\Delta$ alone."; "there it suggests that the steps of that scheme at a single scale cannot give an exponent below $3$."; "Both were open when this paper was written and have been answered since, in the affirmative (see the note in Section~\ref{sec:open})." After the second and the third sentence a remark in parentheses says how the later proof avoids the obstruction: a few points of each progression may lie outside the set.
6. Section 8.
   - Old: "neither is known." (Remark 8.7); "steps at a single scale with a cost of at least $e^{cn}$ per step cannot give a power below $3$" (Heuristic 8.8).
   - New: "neither was known when this paper was written (see the note in Section~\ref{sec:open})."; "steps of this kind at a single scale with a cost of at least $e^{cn}$ per step cannot give a power below $3$", and at the end of the heuristic "(The later proof of the power~$2$ has such steps; see the note in Section~\ref{sec:open}.)"
7. Section 9, remark on the dependence on $\ell$: added at the end "(Both are true by the later result \cite{N080}.)"
8. Section 11.
   - After Theorem 11.13 (label thm:varying): added "(If $s\ge c\log\frac2\nu$, then a bound of this form, with another constant in the exponent, holds with random constants by the later result \cite{N080}; for smaller $s$ the question is open.)"
   - Sets with long arcs: "is open only for sets $G$ without long arcs" became "was left open only for sets $G$ without long arcs (it has been answered since, see the note in Section~\ref{sec:open})".
   - After Problem 11.18: "The bilinear form \eqref{eq:worst} is open already for ..., and for nowhere dense $G$ even the power-$2$ form is open." became "When this paper was written, the bilinear form \eqref{eq:worst} was open already for ..., and for nowhere dense $G$ even the power-$2$ form was open. (The power-$2$ form has been proved since, see the note in Section~\ref{sec:open}.)"
   - After Proposition 11.20 (label prop:noproduct): "are natural test cases for Problems~\ref{prob:twisted} and~\ref{prob:DLprime}" became "were natural test cases for Problems~\ref{prob:twisted} and~\ref{prob:DLprime} (both have been answered since, see the note in Section~\ref{sec:open})".
9. Section 12.
   - Old: "needs windows of length at least"; "which is where a counterexample would have to live."
   - New: "would need windows of length at least"; "(By the later result there is no counterexample; see the note in Section~\ref{sec:open}.)"
10. Section 13: new note of two paragraphs at the beginning (the statement above; Problems 13.1, 13.2, 13.4, 7.4 and 13.8 are answered, and the power-2 form of Problem 11.18; still open: Problem 13.9 and the bilinear bound).
11. Section 13, after Problem 13.8.
   - Old: "and we expect its loss to be necessary for general functions in the class $\Exp$; so a solution would probably have to use the structure of Rademacher Fourier series, as the proof of Theorem~\ref{thm:product} does."
   - New: "and we expected its loss to be necessary for general functions in the class $\Exp$, so that a solution would have to use the structure of Rademacher Fourier series, as the proof of Theorem~\ref{thm:product} does; this expectation was wrong (see the note at the beginning of this section)."
12. Bibliography: new entry [N080].
13. Acknowledgments: the sentence prescribed for new versions (`targets/ROLES.md`, lines 7–9) replaces the earlier one.

No theorem, proof or number changed.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no overfull boxes, no undefined references; the one underfull line in the bibliography is that of version 4. 48 pages, metadata unchanged.
md5: `main.tex` f0961995e78a35b92d36b70a62dbb3d4, `main.pdf` 29ef5a16ddaa0b3a640b2e3647864aeb.
