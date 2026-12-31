Curated by Paata Ivanisvili

# STATUS — paper/abn-constant

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"On the exponent in the Amrein–Berthier–Nazarov uncertainty inequality". Version 2.0, 29 December 2026, 18:10 PT. Problem N131 (with consequences for N130 and N134).

| | |
|---|---|
| Pages | 11 (audited draft of version 2.0: 10; version 1.2: 7), 20 references |
| `main.tex` | md5 `89cb92fde92bc0015e0a8219b048e3dd` (before the note of 31 December 2026: `453f3aafe3f16265f66a8b1a10b63707`; audited draft: `7e66beeb0cea82d342af5e05151f3e7d`) |
| `main.pdf` | md5 `8652d6641e0217201ae61ccbbe555f1f` (before: `ce7951be2b8087d52992f628f564e698`; changes with every build) |
| Audit 1 of version 2.0 | `AUDIT_paper_1_v2.md`, md5 `ead1b802d1e5fc1b08a5dbd3d77a33af`: ACCEPT WITH FIXES (0 fatal, 0 major, 1 minor, 4 cosmetic); programs in `code_audit1_v2/` |
| Audit 2 of version 2.0 | `AUDIT_paper_2_v2.md`, md5 `98a3555f30f1de80634f7026d70fe193`: ACCEPT WITH FIXES (0 fatal, 0 major, 2 minor, 3 cosmetic); program in `code_audit2_v2/` |
| Changes | `REVISIONS.md`, sections "Version 2.0" and "Version 2.0, final"; `code_audit1_v2/merged_fixes.diff` |

Version 2.0 adds Section 6, "Two general sets: the exponent is at most 8 log 2", and some sentences in the abstract, the introduction and Section 5. The audits of version 2.0 concern these parts; Sections 1 to 5 passed two paper audits before (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`).
In the reports the program folders are called `sidon_code_audit1/` and `sidon_code_audit2/`.

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory: no errors, no warnings, no undefined references, no overfull or underfull boxes.

**31 December 2026, 08:07 PT: note on a later result.** Section 5 said that we do not know whether the conjecture (exponent π + δ for every δ > 0) holds when both sets are unions of two intervals. It does: it holds if one of the sets is a union of at most two intervals and the other one is an arbitrary set of finite measure (`paper/abn-exponent-two-intervals`, Theorem 1.1, computer-assisted in part; sheet N131). One sentence and one reference added. No theorem, no proof and no number changed, and the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, last section. Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

## Fixes of the two paper audits

| Item | Place | What was done |
|---|---|---|
| Audit 2 no. 1 (minor, credit) | introduction, last paragraph; text after Theorem 6.1 | Theorem 1 of Dobrowolski and Smyth is quoted; it is already sufficient for Theorem 6.3 (the merger opened the source: arXiv:1606.04376) |
| Audit 1 no. 1 = audit 2 no. 2 (minor) | Remark 6.4(b); new Proposition 6.6 at the end of Section 6 | "A ≥ 24" is deleted; "with the values of A that we can prove this does not improve 8 log 2"; A = 9 log 2 is proved. Both auditors have complete proofs; the text follows the shorter one of audit 2, checked by auditor 1 during the merge |
| Audit 1 no. 2 = audit 2 no. 3 (cosmetic) | Remark 6.4(a) | "the first inequality of (6.1)"; text of audit 2 |
| Audit 1 no. 3 (cosmetic) | before Corollary 6.5 | "improves the exponents", with a clause on A_δ |
| Audit 1 no. 4 (cosmetic) | after Theorem 6.3 | for small δ the bound is better than Nazarov's only for large \|E\|\|Σ\| |
| Audit 2 no. 4 (cosmetic) | proof of Corollary 6.5(a) | existence of a set of measure exactly a |
| Audit 2 no. 5 (cosmetic) | proof of Theorem 6.3, step (iii) | N_v < ∞ for almost every v |
| Audit 1 no. 5 (cosmetic) | sheet N131 | "if f ≠ 0" |

Not applied: the additional sentence in audit 1 no. 2 (a lower bound 4 log(1+√2) for the exponent of the method; optional, only one reader).
No number of a theorem, lemma or equation changed; Proposition 6.6 is new and stands at the end of Section 6. Merged by paper auditor 1; every changed place was read again in the compiled PDF.

## Record of the draft of version 2.0 (15:42 PT, 29 December 2026)

**Sources** (folder `targets/sidon-spectra-uniform/`): `constructor_A.md`, Part B (md5 e1336b58edd164d869075b03a0eebc67); `audit_hostile_A.md`, Section 2, VALID, fixes F8 and F9 (md5 aca7446817cdd8bf77cf53fc860e2c26); `blind_reconstruction_A.md`, Sections 10 and 11, PROVED (md5 85ef825c4a021e74dbc8d68dc0d53193). The proof of Theorem 6.3 is that of the blind reconstruction (explicit constants, all steps written out); Remark 6.4 follows the hostile audit.

**Opened by the writer for this version:** Akhtari–Vaaler (arXiv:1810.12413, Theorem 1.1, Corollary 1.1, proof); Nazarov 1993 (English text of the author: Theorems 1.4, 2.2, Corollary 2.3, the definition before it, the remark on w); Nazarov 2000 (author's text of 1995, complete); bibliographic data of Dobrowolski–Smyth and Nazarov 2000 from zbMATH.

---

Record of the earlier versions:

## Version 1.2 (20:49 PT, 22 December 2026): the case of two distant intervals; the paper stays FINAL

The paper says that the conjecture is not known when both sets are unions of two intervals. A parenthesis now says that for a given loss δ in the exponent the bound holds if one of the sets is a union of two intervals whose distance is large compared with their lengths (sheet N131).
No theorem, proof or number of a statement changed. The author line is unchanged. The version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.2".
Acknowledgments: standard acknowledgment sentence.
7 pages. `main.tex` md5 `56f6967314415e0801a51b4b38c6c185`, `main.pdf` md5 `82d4e2368dc09b1df7b0a095be823ac5`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here.
The version before: `main.tex` md5 `3d1a3ef06ba27a691d44846d00846462`, `main.pdf` md5 `a7640c79e4fcde6bf1a4dfe2744b6364`; its record follows.

## Version 1.1 (01:02 PT, 22 December 2026): acknowledgment and version line only; the paper stays FINAL

Only the acknowledgment and the version line changed.
No theorem, proof, number or other sentence changed. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
7 pages. `main.tex` md5 `3d1a3ef06ba27a691d44846d00846462`, `main.pdf` md5 `a7640c79e4fcde6bf1a4dfe2744b6364`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `8775ce47e49496845bc0db8e849fbe0b`, `main.pdf` md5 `42ebdd6b6d1e27dc4a1c535f780242c6`; its record follows. The paper stays FINAL.

# Status — paper/abn-constant

- Results: AB3′ (sharp exponent π when one set is an interval; verified) and the credited remark AB1 (π/2 conjecture fails for intervals;
  essentially Reznikov 2010) — targets/abn-constant/AUDIT.md.
- Paper: main.tex / main.pdf (7 pp.), "On the exponent in the Amrein–Berthier–Nazarov uncertainty inequality", author line "Curated by Paata Ivanisvili".
- Paper audit 1: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:27 PT).
- Paper audit 2: PASS WITH MINOR REVISIONS → after revisions **PASS** (2026-12-06 03:30 PT).
- Revisions: REVISIONS.md (incl. one cosmetic abstract edit after both PASS verdicts).
- Status: **FINAL** (passed two independent paper audits).
