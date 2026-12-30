Curated by Paata Ivanisvili

# Integration of N055, Theorem G: texts for the common files

Nothing below has been entered by the integrator. HH:MM stands for the time of the entry. Base of the sheet: branch `cursor/nazarov-48h-hunt-3ca5`, md5 5f16a7ecda35a34c018583b9bacaab1b (checked again at the end). Version 1 of the package.

## (a) `problems.yaml`, entry N055

The complete new fields are in `N055_fields.yaml` of the package (made by a program from the present entry; the older results in `our_status` are unchanged, word for word).

- `literature_status`: unchanged (STILL OPEN). `status_refs`: unchanged. `progress: partial`, `result: partial`: unchanged.
- `target`: `riesz-growth-all-radii` (before: `riesz-s2-sequence`).
- `papers`: `reflectionless-growth-all-radii` (new, first), then the four present ones.
- `keywords`: add `Liouville theorem`, `fractional Laplacian`, `all large radii`.
- `our_status`: new first sentence, a new part "More precisely, for 4/3 < s < 3 …" with one sentence on the proof, and a new list "Open".
- `short_title`:

```yaml
  short_title: 'Nonzero reflectionless measures for the s-Riesz transform: mass at least R^(s/2+ε) in B(0,R) for all large R if 1 < s < 3 is not an integer, for a sequence of radii for every s > 1, integer or not, and a power lower bound for every s > 1 (for s = 2 every exponent below 4/5)'
```

## (b) One line for `catalog/openness/B_riesz.md`, block P104-Q3, after the line "2026-12-30, 00:53 PT"

```
- 2026-12-30, HH:MM PT: status unchanged (STILL OPEN). **Positive answer for non-integer \(s\in(1,3)\), \(s<d-1\), in every dimension, for all large \(R\), by this project** (hostile audit VALID, blind reconstruction PROVED; `targets/riesz-growth-all-radii/AUDIT.md`; sheet N055): for \(\frac43<s<3\), \(s\ne2\), \(R^{-g}\mu(B(0,R))\to\infty\) for every \(g<g_1(s)\), \(g_1(s)=\frac{3s^2-4s+4}{6s-5}\) (\(s<2\)), \(\frac{s^2-2s+2}{2s-3}\) (\(s>2\)), and \(g_1(s)>\frac s2\). Open: integers \(s\ge2\), non-integer \(s>3\) in general, and the strong form \(\varepsilon=\frac s2\).
```

## (c) `catalog/recheck/LOG.md`

```
- 2026-12-30, HH:MM PT: **N055: the answer to Question 10.4 of Jaye and Nazarov is yes for every non-integer s ∈ (1,3), in every dimension (stays partial).** No label and no count changed.
  *N055* (commit …): growth of nonzero reflectionless measures at all large radii with an exponent above s/2. Hostile audit VALID, blind reconstruction PROVED; the integrator derived every step again. New target folder `targets/riesz-growth-all-radii`, new paper `reflectionless-growth-all-radii` (18 pages, draft).
  *Files changed:* `problems.yaml` (N055), `catalog/openness/B_riesz.md` (P104-Q3), sheet N055, `PROGRESS.md`, `STATE.md`, dated notes in the companion papers of part (f).
```

## (d) `PROGRESS.md`

```
- 2026-12-30 HH:MM PT — **N055 (stays partial): the question on growth for all large radii is answered for all non-integer orders between 1 and 3.** Let μ ≠ 0 be a measure in ℝ^d with μ(B(x, r)) ≤ Λr^s that is reflectionless for the s-Riesz transform, 1 < s < d − 1. Jaye and Nazarov asked whether μ(B(0, R)) ≥ R^(s/2 + ε) for all large R. The answer is yes for every non-integer s ∈ (1,3), in every dimension; before, it was known for 1 < s < 1.808 and 2 < s < 2.561. The proof: at a radius with small mass the inner part of μ lies near a linear subspace of dimension ⌈s⌉, and on this subspace a Liouville theorem applies. Open: integers s ≥ 2, non-integer s > 3 in general, and the strong form R^s. Hostile audit VALID, blind reconstruction PROVED. `targets/riesz-growth-all-radii/AUDIT.md`. New paper `reflectionless-growth-all-radii` (18 pages), draft. The counts do not change.
```

## (e) `STATE.md`

One line in the paragraph on the present run: "`targets/riesz-growth-all-radii` (N055): Question 10.4 of Jaye and Nazarov is answered (yes, all large R) for every non-integer s ∈ (1,3), s < d − 1; open: integers s ≥ 2, non-integer s > 3 in general (work on both in `targets/riesz-growth-integers/` of the shared folder), and ε = s/2."

## (f) Dated notes for final companion papers (no theorem changes)

If the case s = 2 is published soon after this version, enter the notes of version 2 of the package instead of these.

1. **`paper/reflectionless-cubic-identity`** (final, main.tex md5 30c2b95655c408fa0efd00ea05384e45). Tested in a private copy: 25 pages, no warnings.

After
```latex
for all integers $s\in[2,d-2]$, and with $\eps=\frac s2$ for all $s\in[\frac43+\eta_d,d-1)$.
```
add
```latex
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every non-integer $s\in(1,3)$ with $s<d-1$, in every dimension; see \cite{AR}.)
```
and before `\bibitem{PT15}`
```latex
\bibitem{AR}
Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026.
```

2. **`paper/reflectionless-growth`** (final, main.tex md5 3313a6ef65575a7e46b548dfbee67d2e). Tested in a private copy: 32 pages, no warnings.

After
```latex
Question~10.4 of \cite{JN2} remains open for the $s\in(1,d-1)$ that are not covered by the companion paper \cite{RM}, see \S\ref{subsec:scope}.
```
add
```latex
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every non-integer $s\in(1,3)$ with $s<d-1$, in every dimension; see \cite{AR}.)
```
and before `\bibitem[JN1]{JN1}`
```latex
\bibitem[Iva4]{AR}
Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026.
```

3. **`paper/reflectionless-all-dimensions`** (final, main.tex md5 2cda61ae5a592345b68024710a7d49ee). Tested in a private copy: 30 pages, no warnings.

After
```latex
We do not know the answer for the $s\in(1,d-1)$ that are not covered by \cite[Corollary~4(a)]{RM}, in particular for integers $s\ge2$.
```
add
```latex
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every non-integer $s\in(1,3)$ with $s<d-1$, in every dimension; see \cite{AR}.)
```
and before `\bibitem{Tol25}`
```latex
\bibitem{AR}
Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026.
```

## (g) Files of the package `EX/integration/n055G/`

| File | Goes to |
|---|---|
| `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex`, `problem.pdf` | the same path; replaces md5 5f16a7ecda35a34c018583b9bacaab1b |
| `paper/reflectionless-growth-all-radii/main.tex`, `main.pdf`, `STATUS.md` | the same path (new folder) |
| `targets/riesz-growth-all-radii/` | the same path (new folder) |
| `N055_fields.yaml` | texts for `problems.yaml`, not for the repository |
| `STARTED.txt`, `PROGRESS_integrator.md`, `sheet_edit.py`, `SHEET_READY.txt`, `DONE.txt` | not for the repository |

On the sheet the changes against the base are: the header (progress line); a new subsection in front of "Our progress" with the new theorem, main ideas and credit; a heading before the older results; one sentence after the first Theorem; the first item of "What remains open"; audit record and paper. All older results are unchanged.

## (h) Open points

- The new paper is a draft; two paper audits are needed. Points for the auditors: `STATUS.md` of the paper.
- Orders 3 < s < 11/3 and 4 < s < 13/3 (d ≤ 11): read by the hostile auditor and the integrator only; the sheet says so.
- Non-integer s > 3 in general and the integers s ≥ 3 are the subject of `targets/riesz-growth-integers/` in the shared folder. Nothing from there is used here.
