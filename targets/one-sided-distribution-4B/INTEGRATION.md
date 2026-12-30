Curated by Paata Ivanisvili

# Integration of N130, Theorems B and C, Corollary D: texts for the common files

Nothing below has been entered by the integrator. HH:MM stands for the time of the entry. Base of the sheet: branch `cursor/nazarov-48h-hunt-3ca5`, commit 288ab1c94, md5 38c683de06ec1954128837e74f161b39 (checked again at the end, see DONE.txt).

## (a) `problems.yaml`, entry N130

The complete new fields are in `N130_fields.yaml` of the package (made by a program from the present entry; the part "Earlier results: …" of `our_status` is unchanged, word for word).

- `literature_status`: unchanged (STILL OPEN). `status_refs`: unchanged.
- `progress: partial`, `result: partial`: unchanged.
- `target`: `one-sided-distribution-4B`
- `papers`: `one-sided-uncertainty-square-root` (new, first), then the three present ones.
- `keywords`: add `phase plane`, `induction over corners`.
- `short_title`:

```yaml
  short_title: 'One-sided uncertainty in distribution: with both conditions only on a half-line, the exceptional sets of f and f̂ for the level e^{−M} have measures A and B with (1+A)(1+B) ≥ c·log² M, so doubly exponential decay forces f = 0; the rates of Morgan''s theorem stay open'
```

- `our_status`: three changes against the present text: "log² M" in place of "log M" (with both dates); exp(exp(C√(ab))) and 1/p+1/q < 2 in the consequences; one sentence on the proof (induction over corners), and in the sentence "Open" the addition that no power of M is known as a lower bound.

## (b) One line for `catalog/openness/E1_uncertainty.md`, after the line "2026-12-29 (23:29 PT)" in the block P004-Q6 / P005-Q6

```
- 2026-12-30 (HH:MM PT): literature status unchanged (STILL OPEN; further searches on 30 December found no quantitative theorem for two half-lines). **Progress of this project** (hostile audit VALID, blind reconstruction PROVED at level 1; sheet N130, `targets/one-sided-distribution-4B/AUDIT.md`): the rate of the theorem of 29 December is better. If f ≢ 0, then (1+A(M))(1+B(M)) ≥ c log² M for large M (before: c log M). So the majorants exp(−e^{εt^p}), exp(−e^{εt^q}) are impossible for 1/p+1/q < 2 (before: < 1), and question (a) is true with exp(exp(C√(ab))) in place of e^{Cab}. Open: (a) with e^{Cab}; (b) Morgan's rates, for every p and every constant; (c) every pair with 1/p+1/q < 1. No lower bound by a power of M is known, and no example shows that log² M is sharp.
```

## (c) `catalog/recheck/LOG.md`

```
- 2026-12-30, HH:MM PT: **N130: a better rate in the one-sided uniqueness theorem (stays partial).** No label and no count changed.
  *N130* (commit …): (1+A(M))(1+B(M)) ≥ c log² M in place of c log M; doubly exponential majorants with 1/p+1/q < 2. Hostile audit VALID, blind reconstruction PROVED at level 1. The hostile auditor also made the integration, so there are two independent readers. Not recorded: Theorem 1.5 (removal of one exceptional set with √(ab)) and Corollary 1.3 (b) of the draft `one-sided-uncertainty-square-root`, which only the integrator has read.
  *Files changed:* `problems.yaml` (N130), `catalog/openness/E1_uncertainty.md` (P004-Q6 / P005-Q6), sheet N130, `PROGRESS.md`, `STATE.md`, one dated sentence in `paper/one-sided-uncertainty-distribution`.
```

## (d) `PROGRESS.md`

```
- 2026-12-30 HH:MM PT — **N130 (stays partial): a better rate for two one-sided conditions in distribution.** If the exceptional sets for f and f̂ on the negative half-line, for the level e^(−M), have measures A(M) and B(M), then (1 + A(M))(1 + B(M)) ≥ c·log² M for f ≠ 0 and large M (one day earlier: c·log M). So f = 0 if f and f̂ decay there in distribution like exp(−e^(εt^p)) and exp(−e^(εt^q)) with 1/p + 1/q < 2. The proof goes by induction over the corners of quadrants of the phase plane: about √(ab) steps in place of ab. Open: the rates of Morgan's theorem; no power of M is known. Hostile audit VALID, blind reconstruction PROVED. `targets/one-sided-distribution-4B/AUDIT.md`. New paper `one-sided-uncertainty-square-root` (13 pages), draft. The counts do not change.
```

## (e) `STATE.md`, paragraph "FOURTH RUN"

Old: "`targets/one-sided-distribution-4` (N130): a uniqueness theorem with both conditions in distribution and only on a half-line, for doubly exponential decay; the rates of Morgan's theorem are open."

New: "`targets/one-sided-distribution-4` and `targets/one-sided-distribution-4B` (N130): a uniqueness theorem with both conditions in distribution and only on a half-line, for doubly exponential decay; the measures of the two exceptional sets for the level e^(−M) satisfy (1+A)(1+B) ≥ c·log² M; the rates of Morgan's theorem are open."

## (f) Notes for other papers and sheets (dated notes only; no theorem changes)

1. **`paper/one-sided-uncertainty-distribution`** (final, main.tex md5 0b00d8ca85c58d2d621a73ab05340cc0): one dated sentence in Section 1.3. Tested in a private copy: 12 pages, no warnings.

Old:
```latex
We expect that $\log M$ in \eqref{eq:Q} can be replaced by $M$, but we cannot prove it.
```
New:
```latex
We expect that $\log M$ in \eqref{eq:Q} can be replaced by $M$, but we cannot prove it. (\emph{Note added on 30 December 2026.} With $\log^2M$ in place of $\log M$, and with $\sqrt{ab}$ in place of $ab$ in \eqref{eq:U}, the theorems are proved in \cite{OSU2}.)
```
New entry before `\bibitem{Ros}`:
```latex
\bibitem{OSU2} Curated by Paata Ivanisvili, \emph{A one-sided uncertainty principle for decay in distribution, II: induction over corners}, companion paper, 2026.
```

2. **Optional, the three papers with a note on exp(exp(Cab))** (`distributional-uncertainty-tail`, `one-sided-morgan-distribution`, `semi-one-sided-sharp`): their notes of 29 December 2026 stay correct. If they are touched anyway, replace `$\exp(\exp(Cab))$` by `$\exp(\exp(C\sqrt{ab}))$` and `\cite{OSU}` by `\cite{OSU,OSU2}`, with the entry above.

3. **Sheet N134**, last sentence of the remarks: "see Theorem~U of N130" → "see Theorem~B of N130".

4. **After the two paper audits of the new paper:** if Theorem 1.5 is confirmed, the sheet N130 can get the sentence "Theorem~R holds with $\sqrt{ab}$ in place of $ab$ (paper on Theorem~B, Theorem~1.5)", after the paragraph "Earlier form", in place of "Theorem~R is not contained in Theorem~C, because there the frequencies are cut at $0$."

## (g) Files of the package `EX/integration/n130B/`

| File | Goes to |
|---|---|
| `problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`, `problem.pdf` | the same path; replaces md5 38c683de06ec1954128837e74f161b39 |
| `paper/one-sided-uncertainty-square-root/main.tex`, `main.pdf`, `STATUS.md` | the same path (new folder) |
| `targets/one-sided-distribution-4B/` (`constructor_B.md` with five dated notes, `blind_statements_B.md`, `audit_hostile_B.md`, `n130_B_audit_code/` with `output.txt`, `blind_reconstruction_B.md`, `code_integration/`, `AUDIT.md`, `INTEGRATION.md`) | the same path (new folder) |
| `N130_fields.yaml` | texts for `problems.yaml`, not for the repository |
| `STARTED.txt`, `PROGRESS_integrator.md`, `DONE.txt` | not for the repository |

On the sheet the changes against the base are: the header (four places); the sentence after the problem; the new item (Theorem B, Corollary D, Theorem C, main ideas, short proofs, credit) before Theorem U; a heading "Earlier form" for Theorems U and R and Corollary V, whose text is unchanged; questions (a), (b), (c) with "Known" and "Still open"; audit record and paper. Items (i) to (iv) and the bibliography are unchanged.

## (h) Open points

- The new paper is a draft; the two paper audits are pending. The auditors should be new readers, because the hostile auditor and the integrator are the same reader. Points for them: `STATUS.md` of the paper.
- Theorem 1.5, Lemma 3.3, Corollary 1.3 (b) and Remark 6.3 of the paper have only one reader so far. They are not on the sheet.
- `log_B.md` and `REMARKS_ON_A.md` of the constructor stay in the shared folder; they are not part of the package.
