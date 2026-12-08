# Paper audit 1 — paper/reflectionless-growth

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 6e4c3e22eac31e30c8460d3b9045794f, `main.pdf` md5 864eec0e054cf1ddd17f3717bf3d01a9
(13 pp., revision 0). Scratch: `code_audit1/`.

Status: IN PROGRESS (saved incrementally).

## Verdict
(pending)

## Required fixes
(pending; candidates so far, to be finalized)
- §1.5, "A nice measure has infinite energy unless it is zero" is false as written (missing "reflectionless").
- Proof of Corollary D(ii): "D(p,t) < D_j" fails when µ(B̄(p,b_j)) = 0; should be "≤".
- Remark 8.2(a): "1/2 < s/2" fails for s = 1, which §8 allows (standing hypothesis 1 ≤ s < d).

## Item (8): compilation and md5 — PASS
- Copied `main.tex` alone to `/tmp/audit1_build`, four pdflatex passes: exit 0, no LaTeX/package warnings, no undefined
  references, no over/underfull boxes (the only "warning" match in the log is the package name `infwarerr`). 13 pages.
- Plain rebuild: md5 differs from the committed PDF, but the byte-level comparison shows that the only differing bytes are
  `/CreationDate`, `/ModDate` and the derived `/ID` (same length, 421351 bytes).
- Rebuild with `SOURCE_DATE_EPOCH=1796738136` (= 2026-12-08 13:55:36 UTC, the committed CreationDate) and
  `FORCE_SOURCE_DATE=1`: md5 **864eec0e054cf1ddd17f3717bf3d01a9**, identical to `main.pdf` and to STATUS.md.
- PDF metadata: Title = paper title; Author = "Curated by Paata Ivanisvili"; Creator and Producer empty; no XMP stream.

## Item (7): author line and acknowledgment — PASS
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`; no affiliation,
  address or e-mail.
- The acknowledgment (unnumbered subsection before the bibliography) is exactly the sentence required by the task, and a
  search of `main.tex` and of the PDF text for company, product and lab names finds no other occurrence.

## Item (4): definitions versus [JN2] (source TeX `data/src/P104/main.tex`) — PASS
- Λ-nice: JN2 l. 236 ("µ(B(x,r)) ≤ Λr^s for every ball"), §2.1 "General notation", p. 5. Matches §1.2.
- Diffuse: JN2 l. 297, |x−y|^{1−s} ∈ L¹_loc(µ×µ). Matches.
- Pairing and H_{f,φ}: JN2 l. 298–301. Matches exactly.
- Restricted growth at infinity: JN2 l. 303 with α = 1 for K(x) = x|x|^{−s−1}. Matches.
- Extended pairing (1.1): JN2 l. 303–304 with φ = 1, ψ ∈ Lip_0 equal to 1 on a neighbourhood of supp f. Matches.
- Reflectionless: JN2 l. 307–308 (§2.3, statement on p. 8), no L²(µ)-boundedness. Matches; "No L²(µ)-boundedness is
  assumed" is correct.
- Page numbers: printed page = PDF page in arXiv v1 (checked on pp. 2, 5, 7, 8, 25, 27, 28); §2.1 on p. 5, §2.3 on
  pp. 7–8. Correct.
- The ψ-independence argument in §1.2 is correct (both halves of K H_{f,χ} are bounded on compact supports, swap gives
  ∫R(fµ)χ dµ); the absolute convergence of the last integral in (1.1) for a general admissible ψ follows from the second
  paragraph of the proof of Lemma 3.1 (it only uses dist(x, supp f) ≥ η₁ off the neighbourhood), as the paper says.
