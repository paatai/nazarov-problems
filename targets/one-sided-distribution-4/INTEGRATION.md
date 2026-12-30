Curated by Paata Ivanisvili

# Integration of N130, Theorems U and R, Corollary V: texts for the common files

Nothing below has been entered by the integrator.

## (a) `problems.yaml`, entry N130

- `literature_status`: unchanged (STILL OPEN).
- With header P (recommended): `progress: partial`, `result: partial`. With header S: `progress: full`, `result: solved`.
- `target`: `one-sided-distribution-4`
- `papers`: `one-sided-uncertainty-distribution`, `one-sided-morgan-distribution`, `distributional-uncertainty-tail` (the field `paper` may stay or be set to the first one).
- `keywords`: add `corona theorem`, `Amrein–Berthier theorem`, `one-sided multipliers`.
- `short_title` (for both headers):

```yaml
  short_title: 'One-sided uncertainty in distribution: a uniqueness theorem with both conditions on a half-line only and no hypothesis on the exceptional sets, for doubly exponential decay; the rates of Morgan''s theorem stay open'
```

- `our_status`, header P. Put the following text in front of the present one, and replace its first words "verified (passed hostile audit and blind reconstruction) — partial. (1) The form" by "Earlier results: (1) The form"; delete its last sentence ("Open: questions (a)–(c) …"), because the new text contains it.

```yaml
'verified (passed hostile audit and blind reconstruction) — partial (strong partial result): there is a quantitative uniqueness theorem with both conditions in distribution and only on the negative half-line, without any other hypothesis. For f ∈ L²(ℝ), f ≢ 0, let A(M) be the smallest measure of a set outside of which f has L² norm at most e^{−M} on (−∞,0), and B(M) the same for f̂. Then (1+A(M))(1+B(M)) ≥ c log M for all large M, with an absolute constant c > 0. In particular there is an absolute C such that exp(exp(Cab))(∫_a^∞Φ² + ∫_b^∞Ψ²) does not have the lower limit 0 for a, b → ∞, if Φ and Ψ majorize |f| and |f̂| in distribution on (−∞,0); this is question (a) with one more exponential. For example, Φ = O(exp(−e^{εt^p})) and Ψ = O(exp(−e^{εt^q})) with 1/p+1/q < 1 force f ≡ 0. The source proves only that f and f̂ cannot both live on sets of finite measure there. New as far as we can tell. The proof uses combinations of translates of f for a continuum of periods, which are glued by the corona theorem for infinitely many functions. Open: questions (a), (b), (c) themselves, that is, the factor e^{Cab} (log M replaced by M), and the majorants e^{−Bx^p} of Morgan''s theorem, even in the weakest form 1/p+1/q < 1. '
```

- `our_status`, header S: the same text with "solved, in the sense of the printed question “What happens if the condition of fast distribution decrease is one-sided?”: there is a quantitative uniqueness theorem …" in place of "partial (strong partial result): there is …", and "The right rate is not settled: questions (a), (b), (c), which are ours, stay open, …" in place of "Open: questions (a), (b), (c) themselves, …".

- `status_refs`: keep. No new entry is needed.

## (b) One line for `catalog/openness/E1_uncertainty.md`, end of the block P004-Q6 / P005-Q6

```
- 2026-12-29 (23:29 PT): literature status unchanged (STILL OPEN; searches of the same day found no quantitative theorem for two half-lines). **Progress of this project** (hostile audit VALID, blind reconstruction PROVED at level 1; sheet N130, `targets/one-sided-distribution-4/AUDIT.md`): a uniqueness theorem with both conditions in distribution and only on ℝ_−, without a hypothesis on the exceptional sets: if f ≢ 0, then (1+A(M))(1+B(M)) ≥ c log M for large M, where A(M), B(M) are the smallest measures of sets in ℝ_− outside of which f, f̂ have L² norm at most e^{−M} there. So majorants exp(−e^{εt^p}), exp(−e^{εt^q}) with 1/p+1/q < 1 are impossible. Open: the forms (a) e^{Cab}, (b) Morgan's rates e^{−Bx^p}, (c) the weakest form with 1/p+1/q < 1.
```
With header S replace "Progress of this project" by "Answer of this project to the printed question".

## (c) Notes for other papers and sheets (dated notes only; no theorem changes)

1. **`paper/one-sided-morgan-distribution`** (final). After "Questions (a), (b), (c) remain open; we do not answer them." (Section 1.2) insert: "\emph{Note added on 30 December 2026.} A uniqueness theorem with both conditions in distribution, without localization, is proved in \cite{OSU} for majorants that decay doubly exponentially, with $\exp(\exp(Cab))$ in place of $e^{Cab}$. Questions (a), (b), (c) are still open." The same reference in Section "Open problems", item "The doubly distributional problem".
2. **`paper/distributional-uncertainty-tail`** (final). In the note of 29 December 2026 in Section 1.1 add: "For the first question a weaker form, with $\exp(\exp(Cab))$ in place of $e^{Cab}$, is proved in \cite{OSU}."
3. **`paper/semi-one-sided-sharp`** (final). In the open question on $\alpha_f^-(a)$ ("we know much less") add: "With $\exp(\exp(Cab))$ in place of $e^{Cab}$ the answer is yes \cite{OSU}."
4. New entry in these bibliographies: "\bibitem{OSU} Curated by Paata Ivanisvili, \emph{A one-sided uncertainty principle for decay in distribution}, companion paper, 2026."
5. **Sheet N134.** Optional sentence at the end of the remarks: "For conditions on two half-lines see Theorem U of N130." No change of the status.
6. **`targets/one-sided-distribution/NOTE.md`** ("obstruction report"): it stays correct for questions (a) to (c). Add at the top: "See also `targets/one-sided-distribution-4/AUDIT.md`: a uniqueness theorem with one more exponential."
7. **`targets/one-sided-distribution-3`** (exceptional sets with few scales or few pieces, original rates): hostile audit VALID, but the blind reconstruction proves only a weaker form so far (kappa < delta/2 in Theorem 2). It is not on the sheet. If it is completed, it belongs into the list "Known" of item (c) in the last part of Section 3. *(Note of 30 December 2026, 10:06 PT: its two reports and an `AUDIT.md` are now in that folder. Theorem 1 is used in the proof of Theorem I of the sheet, in the range in which its blind proof is complete. It is still not an item of the sheet.)*

## (d) Files in `EX/integration/n130/`

| File | Goes to |
|---|---|
| `problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`, `problem.pdf` (header P) | the same path; replaces the file with md5 9e70c1f070adc1bcc22782714f22313f |
| `alternative_header_S/problem.tex`, `problem.pdf` (header S) | use instead of the files above if the panel votes "solved" |
| `header_partial.tex`, `header_solved.tex`, `SHEET_READY.txt`, `PROGRESS_integrator.md`, `DONE.txt` | not for the repository |
| `paper/one-sided-uncertainty-distribution/main.tex`, `main.pdf`, `STATUS.md` | the same path |
| `targets/one-sided-distribution-4/AUDIT.md`, `INTEGRATION.md` | the same path |

For the target folder the coordinator adds `constructor_A.md`, `blind_statements_A.md`, `audit_hostile_U.md` (from `n130_U_audit_hostile.md`, with `n130_U_audit_code/`), and `blind_reconstruction_U.md` (from `n130_U_blind_reconstruction.md`).

On the sheet the only changes against the base are: the header; the sentence after the problem; the new part "Both conditions in distribution, and only on a half-line" (Theorems U and R, Corollary V, main ideas, credit); a heading for the older part; the new last part "What remains open", which replaces the paragraph "Still open"; audit record and paper; four references. Items (i) to (iv) are unchanged.

## (e) Open points

- The paper is final (30 December 2026, two paper audits: ACCEPT WITH FIXES, all fixes applied).
- The Russian sentences of 1992 were not compared with the scan by me.
- The sheet says "paper final, passed two independent paper audits" (30 December 2026).
