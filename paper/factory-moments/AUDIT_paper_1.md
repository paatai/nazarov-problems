# Paper audit 1: factory-moments (problem N186)

Paper: `paper/factory-moments/main.tex` / `main.pdf`, *Finite moments of the number of tosses in Bernoulli
factories: the Besov condition is sufficient but not necessary*, 18 pp.; md5 main.tex
`d7664c69673134439cd2e4ec64d5e8df`, main.pdf `486e39e7a9869f47c0602cbccaa877f8` (both checked at the
start of the audit; they match `STATUS.md`).

Auditor: paper auditor 1. Independent of the second paper audit (not read). Scratch: `code_audit1/`.

Status: IN PROGRESS (saved incrementally).

## 7. Compilation, PDF and metadata (task item 7)

- `main.tex` copied to `/tmp/audit1_fm/`, compiled with pdflatex (pdfTeX 3.141592653-2.6-1.40.25, TeX Live
  2023/Debian), four passes. Every pass exits 0. The final `main.log` (436 lines) contains no `Warning`, no
  `Overfull`/`Underfull` box, no undefined reference or citation; the only match of the string "warning" is
  the package banner `infwarerr ... Providing info/warning/error messages`. No hyperref duplicate-anchor
  warning (`hypertexnames=false` works as intended).
- Plain recompilation gives a different md5 only because of the dates. With
  `SOURCE_DATE_EPOCH=1796751352` (= 2026-12-08 17:35:52 UTC, the shipped `CreationDate`) and
  `FORCE_SOURCE_DATE=1`, the recompiled PDF has the same size (480932 bytes) and is byte-identical to the
  shipped `main.pdf` except for the 56 bytes of the two `/ID` strings in the trailer (pdfTeX derives `/ID`
  from the output path). After blanking `/ID` in both files they are identical. `pdftotext` of both is
  identical. So `main.pdf` is the compilation of this `main.tex`, and its md5 `486e39e7…` is the one in
  `STATUS.md`.
- `pdfinfo`: Title = the paper title; Author = `Curated by Paata Ivanisvili`; Creator and Producer empty;
  18 pages; letter paper.

## Verdict

(pending)
