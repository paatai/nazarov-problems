# AUDIT_paper_2 — paper/dilation-lifting (independent paper auditor 2 of 2)

**Status: IN PROGRESS** (started 2026-12-07 19:40 UTC). Audited version: `main.tex` md5 726572534a34a98a71691c7f4a83aa7e,
`main.pdf` md5 44e8d4f36099df12fe7dd9bef982430d (21 pp.). `AUDIT_paper_1.md` was not read.

## Duty 1 — Statements and proofs (draft; line-by-line pass done for §§2–8 and Appendix A)
Checked line by line against `NOTE.md`, `AUDIT.md` (both coordinator conclusions), `constructor_A.md`, `constructor_B.md`,
`audit_hostile.md`, `audit_hostile_B.md`, `blind_reconstruction*.md`, and the companion paper [DT] (compiled in scratch:
Lemma 2.1 = lem:phi, 2.2 = lem:model, 2.4 = lem:restriction, 3.1–3.3, Prop. 4.4, Prop. 5.1, Thm 1.2, Prop. 8.1, Prop. 8.2 —
all numbers and contents as cited).

No mathematical error found so far. Notes in progress:
- Thm 7.6 (constructor B Thm 3.3) incl. attainment, Lemmas 2.5, 2.6, A.1, Remark 7.8(b), Remark 8.10 (Fatou), Lemma 8.8 and
  Cor. 8.9 (affine continuation) re-derived; correct.
- Cor. 7.7, last sentence ("the same holds" for n-dimensional pieces) reads as also claiming attainment for that class, which
  is not proved (Remark 7.8(c) defers to (b), where attainment is explicitly not claimed). Wording fix needed.
- §8.5, sentence after Conj. 8.11: "only analytic input on the gaps is (LC)" omits Lemma 3.4(b) (monotone bound), which
  Prop. 7.5(a) and the level-splitting certificates use.
- §8.5, "Certificates of other forms reach (BG) …; through Lemma 8.8, also for all right truncations" conflates certificates
  with the extension argument (hostile B F8 second half).

## Duty 6 — Build (done)
- Three pdflatex passes in a scratch copy (`/tmp/dl_audit2_build_x7`): exit 0; the third pass has no warning, no undefined
  reference or citation, no over- or underfull box (the only warning in pass 2 is "Label(s) may have changed", gone in pass 3).
- `pdftotext -layout` of the rebuilt PDF is identical to that of the committed PDF (binary differs only in dates/IDs). 21 pages.
- Metadata: Title correct, Author "Curated by Paata Ivanisvili", Creator and Producer empty. Author line
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- "This work was done with Grok Bot and Cursor agents." is the only text of the acknowledgment subsection, directly before
  `thebibliography`; no other company/lab/product/agent name in `main.tex`, `STATUS.md` or `code/`.

## Duty 5 — Numerics (in progress)
- `code/check_values.py` runs single-threaded in 0.27 s; output identical to `code/check_values_output.txt`.
- Label mismatch: the script prints "Remark 6.4(i)/(ii)" and a comment says "formula (6.3)"; in the compiled paper these are
  Remark 6.3 and formula (6.2).

## Duty 3 — Citations (in progress)
- BN quote (§1.2) matches `data/pdf/P051_bobkov.txt` ll. 24–40 verbatim; locators p. 57 (endpoint form, universal
  measurability), pp. 57–58 (δ ∈ {0,1}), Thm 1.1 (p. 55), Lemma 3.1 (p. 59), Lemma 3.3 (p. 61), Lemma 4.2 (p. 63),
  (4.6)–(4.7) (p. 64), §6 correct.
- NSV §1 Proposition, Remark after it (endpoint intervals), Claim (inclusion ⊂ proved), Remark at the end of §1
  (log-concave measures; limits of projections of volumes) correct.
- FG 2004: Crossref and the publisher page confirm title, DCG 31 (2004) no. 2, 327–335; abstract consistent. Theorem 2 as
  restated in Fradelizi 2009 (arXiv:0807.0080, §4 "Theorem [FG]") and as quoted verbatim by hostile auditor B: Φ is a
  convex usc function on **P(K), the set of all probabilities supported in K**. The paper's paraphrase (§7.2) says "Ψ a
  convex upper semicontinuous function on P_h"; P_h (log-concave measures with a constraint) is not convex, so this is
  a misstatement of the hypothesis (harmless for the application, Ψ = −∫f dρ is affine on all probabilities). → R.
- Fradelizi 2009: Theorem 1 is (K_κ) in dilation form; "Bobkov and Nazarov … simultaneously and independently" (p. 6)
  supports "independently"; equality example s-affine; "bounded support for s > 0" in the remarks after Theorem 1. Bib
  data (EJP 14 (2009) no. 71, 2068–2090) confirmed by Crossref.
- Borell 1975 / 1974: Fradelizi 2009 ("Theorem [Bor2]") and Bobkov–Melbourne v1 (Theorem 2.2 there, "[Bor1]") state
  Borell's description as in Lemma 2.2(a); BN Lemma 3.1 and pp. 59–60 as cited. Bib data confirmed (Crossref).
  Borell 1974 **Theorem 2.2** itself (cited only as "Compare" for Lemma A.1, which has a complete proof): not inspected by
  me — Project Euclid and Springer block automated access.
- Bobkov–Melbourne: arXiv has only v1, where the cylinder identity is Lemma 5.3 (enlargement form), as the paper says.
  The published numbering "Lemma A.3" could not be checked (Project Euclid blocks automated access). Bib data confirmed.
- Bobkov 2007: bib data confirmed (Crossref); Theorem 4.1 and the remark after it not re-read (blocked); hostile
  auditor B read them in full text.
- LS, Tsuji, Klartag: bib data confirmed (Crossref). NSV: published title and pages confirmed on Math-Net.Ru.
