Curated by Paata Ivanisvili

# STATUS: paper/exponential-polynomial-zeros

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Revision 1, 11:18 PT, 30 December 2026.** The question of Section 4.1 (at most n−1 zeros in discs of radius εn, hypothesis (H) on the sheet N125) is answered: yes, by Theorem 4.1 of `paper/turan-canonical-mean`. Changed: one sentence in Section 1.3, Section 4.1, one reference. No theorem and no proof changed. The new sentences were not read by paper auditors; exact texts in `REVISIONS.md`. `main.tex` md5 c3a6fbd49d70c9e40eef78c567d8e6cc (before: c7e24ec8aa58e0ae1a980cebabc01f6c), `main.pdf` md5 1b58ba746d3045ec0ac3a3e59565b91f, 9 pages, 18 references.

- Title: *The number of zeros of an exponential polynomial in a disc*. Problem N125. 9 pages, 17 references. 22 December 2026, 06:49 PT.
- Main result: at most (n−1) + CΔr zeros in every disc of radius r (C = 3500), for all n and r; positive answer to Problem 1 of Nazarov (Zap. Nauchn. Sem. POMI 201 (1992), p. 120) for all n and l.
- Source target: `targets/exponential-sum-zeros-2/` (record: `AUDIT.md`; hostile audit VALID, blind reconstruction VALID). Companion paper: `paper/exp-sum-zeros` (final, version 1.4, 15 pages).
- Paper audits: `AUDIT_paper_1.md` bd9ee0f11a82645e0345cb3e299c4fd3 (0 fatal, 1 major, 12 minor), `AUDIT_paper_2.md` 6fda3da5a835d73f02793a8245e91be7 (0 fatal, 1 major, 8 minor). Both read draft 1 (`main.tex` cc387a94b7eb6a11a18986758c6b3dd8) completely; every proof was found complete and correct. The major point is the same in both: a false sentence in Section 1.3 on smaller radii. No theorem depends on it.
- Changes against draft 1: `REVISIONS.md` 3903a792ebb97733a45bf5e39df8f5ab (all points).
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. All pages of the merged PDF were read once completely; after that only the radius of the disc was added in Section 4.1, and the layout command on page 1 was removed. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` (418 lines) | c3a6fbd49d70c9e40eef78c567d8e6cc |
| `main.pdf` (9 pages) | 1b58ba746d3045ec0ac3a3e59565b91f (changes with every build) |

## Deviations from the audits

No point of the audits was left out.

1. Section 1.3: the example of audit 1 (sum over the roots of unity; both audits have it with a proof), for n ≥ 3 instead of n ≥ 2, because for n = 2 the radius is not smaller than π(n−1)/2; the comparison with π(n−1)/2 is added.
2. Section 4.1: ε ≤ 1/4 (audit 2) instead of ε ≤ 1/e (audit 1), because it is stronger. This example is only in audit 2. Its facts (a zero of order n−1 at 0, next zero n/2 + O(n^(1/3))) are Remark 6.4 of the companion paper, which passed two paper audits; the disc with the diameter [0, j] is one line. A direct proof is in `AUDIT_paper_2.md`, F1; numerical checks in `code_audit2/check_examples.txt`.
3. Section 1.4: audit 1 accepted the old quotation of Voorhoeve's result on small discs; the image of p. 28 of van der Poorten's survey has n ≥ 4 and R ≤ 1/(8Ω), so the text of audit 2 is used.
4. The sentence on London and Schwarz has other words than in audit 1; it was compared with their introduction.
5. Not in the audits: ℕ = {1, 2, …} after Problem 1 (blind reconstruction of the result).
6. `code_audit1/optional.diff` is not applied (optional, one check, not ordered).

## Statements that the two checks of the result do not cover

Both paper auditors checked them line by line; all are correct: Proposition 5(b); real frequencies; the lower bound (n−1) + Δr/π; C ≥ 1 and the failure of Problem 1 for δ > 1; Remark 4.1; the comparisons of constants in Section 1.4; the implication in Section 4.1.

## What the paper says about novelty and sources

- Known before, with credit in Section 1.4: (1+ε)(n−1) + C(ε)Δr and 3(n−1) + 4Δr (Tijdeman), 2(n−1) + 5Δr (Waldschmidt), 2(n−1) + (4/π)Δr (Voorhoeve, Corollary 3.1), 4(n−1) + 7Δr (Nazarov), (n−1) + (8/π)(√n+1)Δr and (n−1) + O(Δr) for frequencies on a curve of length O(Δ) (Khovanskii and Yakovenko), at most n−1 zeros in small discs (Hayman; Voorhoeve as reported by van der Poorten; the companion paper).
- New as far as we know: Theorem 1 and Corollaries 2–4.
- Pólya's theorem of 1920 was read in the original by auditor 1 (p. 287). Not seen: the thesis of Voorhoeve (Leiden 1977); the paper says so.
- Read while merging: Voorhoeve 1976 (pp. 277–278, 282–285), Khovanskii–Yakovenko 1996 (p. 108), van der Poorten 1977 (p. 28), Nazarov 1993 (Section 4.1), and, as text extracts, Tijdeman's review of 1986 and the introduction of London–Schwarz 1969.
