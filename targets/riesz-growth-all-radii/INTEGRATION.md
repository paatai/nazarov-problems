Curated by Paata Ivanisvili

# Integration of N055, version 2.0: texts for the common files

Nothing below has been entered by the integrator. HH:MM stands for the time of the entry. Base of the sheet: branch `cursor/nazarov-48h-hunt-3ca5`, md5 e8b5b77718bcaff5212c9637889c5af9 (version 1), with the four changes for Theorem V of N052 (version 2 of its sheet). State of the checks: hostile audit VALID and blind reconstruction PROVED for every case; two paper audits.

## (a) `problems.yaml`, entry N055

The complete new fields are in `N055_fields.yaml` of the package (made by a program from the present entry; the older results in `our_status` stay).

- `literature_status`: unchanged (STILL OPEN). `status_refs`, `papers`, `target`, `keywords`: unchanged. `progress: partial`, `result: partial`: unchanged, because s = 3, the non-integer s ∈ (4,d−3) for d ≥ 12 and the integers s ∈ (5,d−3) for d ≥ 20 are open.
- `our_status`: new first sentences, new part "More precisely …" with all exponents, new sentences on the proof, new list "Open".
- `short_title`:

```yaml
  short_title: 'Nonzero reflectionless measures for the s-Riesz transform: mass at least R^(s/2+ε) in B(0,R) for all large R for every s in (1,d−1), integer or not, if d ≤ 11 and s ≠ 3, and for s ≤ 4, s ≠ 3, in every dimension (exponent 4/3 for s = 3); for a sequence of radii for every s > 1; and a power lower bound for every s > 1'
```

## (b) One line for `catalog/openness/B_riesz.md`, block P104-Q3, after the line of version 1 (30 December 2026)

```
- 2026-12-30, HH:MM PT: status unchanged (STILL OPEN). **Positive answer for every \(s\in(1,d-1)\) with \(s\ne3\) and \(s\le4\), or \(s\ge d-3\), or \(d\le11\), and for all integers \(s\ne3\) in this range with \(s=5\) or \(d\le19\), for all large \(R\), by this project** (hostile audit VALID and blind reconstruction PROVED for every case; two paper audits; `targets/riesz-growth-all-radii/AUDIT.md`; sheet N055). For the non-integer \(s>3\) in this range: \(R^{-g}\mu(B(0,R))\to\infty\) for every \(g<\frac{2s-1}3\); for the integers \(s\ge5\) in this range: for every \(g<\frac{2(s-1)}3\); for \(s=2,4\): with \(g=\frac s2+\varepsilon(d)\), not explicit; for \(s=3\) only with \(g=\frac43\). Open: \(s=3\), \(d\ge5\); non-integer \(s\in(4,d-3)\), \(d\ge12\); integers \(s\in(5,d-3)\), \(d\ge20\); the strong form \(\varepsilon=\frac s2\).
```

## (c) `catalog/recheck/LOG.md`

```
- 2026-12-30, HH:MM PT: **N055: the answer to Question 10.4 of Jaye and Nazarov is yes for every s ∈ (1, d − 1), s ≠ 3, with s ≤ 4, or s ≥ d − 3, or d ≤ 11, and for all integers s ≠ 3 in this range with s = 5 or d ≤ 19 (stays partial).** No label and no count changed.
  *N055* (commit …): growth of nonzero reflectionless measures at all large radii with an exponent above s/2. Hostile audit VALID and blind reconstruction PROVED for every case; two paper audits; the integrator derived every step again. Target folder `targets/riesz-growth-all-radii`: new texts R, R2, H2, R3 and G2 with their checks; paper `reflectionless-growth-all-radii` version 2.0 (38 pages, final, two paper audits), one proof for all these orders.
  *Files changed:* `problems.yaml` (N055), `catalog/openness/B_riesz.md` (P104-Q3), sheet N055, `PROGRESS.md`, `STATE.md`, dated notes in the companion papers of part (f).
```

## (d) `PROGRESS.md`

```
- 2026-12-30 HH:MM PT — **N055 (stays partial): the question on growth for all large radii is answered for all orders except 3 in dimensions up to 11, and for many orders in higher dimensions.** Let μ ≠ 0 be a measure in ℝ^d with μ(B(x, r)) ≤ Λr^s that is reflectionless for the s-Riesz transform, 1 < s < d − 1. Jaye and Nazarov asked whether μ(B(0, R)) ≥ R^(s/2 + ε) for all large R. The answer is yes for every s ∈ (1, d − 1), s ≠ 3, with s ≤ 4, or s ≥ d − 3, or d ≤ 11, and for all integers s ≠ 3 in this range with s = 5 or d ≤ 19. The proof: at a radius with small mass the inner part of μ lies near a linear subspace of dimension ⌈s⌉, and on this subspace a Liouville theorem applies. For s = 3 the exponent is 4/3 (needed: more than 3/2). Open: s = 3; non-integer s ∈ (4, d − 3) for d ≥ 12; integers s ∈ (5, d − 3) for d ≥ 20; the strong form R^s. Hostile audit VALID and blind reconstruction PROVED for every case; two paper audits. `targets/riesz-growth-all-radii/AUDIT.md`. Paper `reflectionless-growth-all-radii`, version 2.0 (38 pages), final (two paper audits). The counts do not change.
```

## (e) `STATE.md`

One line in the paragraph on the present run: "`targets/riesz-growth-all-radii` (N055), version 2.0: Question 10.4 of Jaye and Nazarov is answered (yes, all large R) for every s ∈ (1, d − 1), s ≠ 3, with s ≤ 4, or s ≥ d − 3, or d ≤ 11, and for all integers s ≠ 3 in this range with s = 5 or d ≤ 19; open: s = 3 (exponent 4/3 so far), non-integer s ∈ (4, d − 3) for d ≥ 12, integers s ∈ (5, d − 3) for d ≥ 20 (texts for these orders are being checked, see `targets/riesz-growth-integers/FINAL_all_s.md` in the shared folder), and ε = s/2."

## (f) Dated notes for final companion papers (no theorem changes)

These notes replace the notes of version 1, which have not been entered so far (checked on the branch, 30 December 2026). If a second paper for the remaining orders follows soon, it is enough to enter the notes once, with the final statement.

1. **`paper/reflectionless-cubic-identity`** (final, main.tex md5 30c2b95655c408fa0efd00ea05384e45). Tested in a private copy: 25 pages, no warnings.

After
```latex
for all integers $s\in[2,d-2]$, and with $\eps=\frac s2$ for all $s\in[\frac43+\eta_d,d-1)$.
```
add
```latex
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every $s\in(1,d-1)$, $s\ne3$, with $s\le4$, or $s\ge d-3$, or $d\le11$, and for all integers $s\ne3$ in this range with $s=5$ or $d\le19$; see \cite{AR}.)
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
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every $s\in(1,d-1)$, $s\ne3$, with $s\le4$, or $s\ge d-3$, or $d\le11$, and for all integers $s\ne3$ in this range with $s=5$ or $d\le19$; see \cite{AR}.)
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
(\emph{Note added on 30 December 2026.} The answer is yes, with some $\eps>0$, for every $s\in(1,d-1)$, $s\ne3$, with $s\le4$, or $s\ge d-3$, or $d\le11$, and for all integers $s\ne3$ in this range with $s=5$ or $d\le19$; see \cite{AR}.)
```
and before `\bibitem{Tol25}`
```latex
\bibitem{AR}
Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026.
```

4. **`paper/reflectionless-growth-small-order`** (final, main.tex md5 b70fa3347d46207be5a1b5e95bbe88c1). Tested in a private copy: 14 pages, no warnings.

After
```latex
For $s=3$, $d\ge5$, the same question is open for $\frac32+\eps$.
```
add
```latex
(\emph{Note added on 30 December 2026.} For $s=2$ the answer is yes, with some $\eps=\eps(d)>0$. For $s=3$ we have $\lim_{R\to\infty}R^{-4/3}\mu(B(0,R))=\infty$; see \cite{AR}.)
```
and before `\bibitem{Tol17}`
```latex
\bibitem{AR}
Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026.
```

## (g) Files of the package

- `problems/N055-growth-at-infinity-of-nonzero-reflectionless-mea/problem.tex`, `problem.pdf` (15 pages)
- `paper/reflectionless-growth-all-radii/`: `main.tex`, `main.pdf` (38 pages), `STATUS.md`, `REVISIONS.md`, `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `code_audit1/`, `code_audit2/`; they replace version 1
- `targets/riesz-growth-all-radii/`: six constructor texts with dated notes, six hostile audits, six blind reconstructions, the statement files for the blind readers, programs, `AUDIT.md`, `INTEGRATION.md`; all files of version 1 are contained
- `N055_fields.yaml`

## (h) What could not be done

- The text H3 (non-integer s > 4 under (C), and a theorem on planes) has passed its hostile audit and both paper audits, but its blind reconstruction is not finished. So it is not contained in this package. It will be part of a second paper.
- One misprint in version 1 of the paper (published): the elementary inequality for shells is (2.6) in the companion paper, not (2.7). It is corrected in version 2.
