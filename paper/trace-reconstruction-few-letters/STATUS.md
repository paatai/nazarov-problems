Curated by Paata Ivanisvili

# STATUS — paper/trace-reconstruction-few-letters

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Notes of 29 December 2026, 20:26 PT: a better upper bound for T(n); the paper stays FINAL.** Two dated notes: after (1.1), that the upper bound C_q(log n)³ for log T(n) can be replaced by C(log n)^2.55, and in Section 1.3, after Corollary 4, that the range of the least number k of letters is therefore known for every fixed A > 2.55. Both refer to `paper/trace-reconstruction-upper-bound`, Theorems 1.1 and 1.2 (final, passed two independent paper audits; problem N203, `targets/trace-reconstruction-window-2/AUDIT.md`: hostile audit and blind reconstruction passed). New reference [UB]. The theorems of this paper are lower bounds and are not affected. The new sentences were not read by the paper auditors. Exact text: `REVISIONS.md`.
`main.tex` md5 `d7a36ba8f5f6e6e5f1b0af57f0323071`, `main.pdf` md5 `bb0a61a741ef4bc7c13a544b9365a8a9`, 12 pages, 16 references. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `a0c7b90d86521fa138715213c29a9a99`, `main.pdf` md5 `fcc062eb950576df65bf8206298a25ed`.

- **Title:** *Lower bounds for trace reconstruction from few letters of each trace*. **Pages:** 12, 16 references (15 before the notes). **Final version:** 22 December 2026, 10:41 PT.
- **Problem:** N203 (Nazarov–Peres 2017, Section 1), partial result for a restricted class of estimators. Target: `targets/trace-reconstruction-order` (part 1). **Nothing new is claimed on T(n) for unrestricted estimators**; the abstract and Sections 1.1 and 1.6 say so. The status of N203 does not change.
- **Paper audits** (independent of each other; both read draft 1, `main.tex` md5 c94e8f798d99ddfd4b4ed0922a51b010):
  - `AUDIT_paper_1.md` d7386ffdd82c4e4bb8c062129a49e1c4: ACCEPT WITH FIXES, 0 fatal, 1 major (credit: three earlier papers with the same method), 4 minor.
  - `AUDIT_paper_2.md` 0ea003c2779c08fd87c2d5da37962152: ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor.
- **Applied fixes:** all 10. Complete list with the exact texts: `REVISIONS.md`.

| File | md5 |
|---|---|
| `main.tex` | d7a36ba8f5f6e6e5f1b0af57f0323071 (before the notes of 29 December 2026: a0c7b90d86521fa138715213c29a9a99) |
| `main.pdf` | bb0a61a741ef4bc7c13a544b9365a8a9 (changes with every build) |
| `REVISIONS.md` | 01934746a2d78ddf5f3b2fb4a83a3fb6 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. The paper relies on no computation, so there is no `code/`; the programs of the audits are in `code_audit1/` and `code_audit2/` (evidence only).

## Statements and how they were checked

"Record" = hostile audit and blind reconstruction of the target (`AUDIT.md` there). Both paper auditors derived every proof of the paper line by line and found all of them complete and correct.

| Item | Checked by |
|---|---|
| Theorem 1 (a), (b) | record; both paper audits |
| Theorem 1 (c) | record for functions of k letters; the step to sums, (4.3): both paper audits |
| Corollary 2 | immediate from Theorem 1; both paper audits |
| Corollaries 3, 4 | record; both paper audits |
| Remark 5 and Section 6 (lengths of the traces, adaptive reading) | the statement comes from `audit_hostile_A.md`, Section 8, with another proof; the proof here: both paper audits |
| Remark 6 (every γ < 1/6; explicit words with the signs of Thue and Morse) | both paper audits; the first part for (a) also in the blind reconstruction |
| Proposition 3.1 and Lemma 3.2 (new proof by induction on the scales) | both paper audits; the record has another proof of the combinatorial part |
| Lemmas 2.1–2.3, Section 3.2 | the method: record; the proofs here: both paper audits |
| Section 1.4, the power three in (1.1) | two readings of the cited manuscript (`catalog/recheck/deep_check_N203_B.md`, `deep_check_N203_C.md`); both paper audits |

## Deviations from the audits

1. Findings on the same passage are combined: 1.m2 with 2.2, 1.m4 with 2.5. In 2.5 the order of words is changed ("There the additional factor has the form").
2. The optional sentence of audit 1 (a talk of Chase on two letters) is not in the paper.
3. The optional addition in `AUDIT_paper_2.md`, Section 5 (`code_audit2/optional_three_letters.diff`), is not in the paper: by one step of the induction of Burudgunte, Valiant and Wang, products of at most three letters separate any two words with the accuracy exp(−C_q n^(10/33)), so three letters permit a larger tolerance than single letters. It has one check only and rests on an unrefereed preprint.

The merged text was read once from the beginning to the end.

## The main deviation of the paper from the reports of the target

The reports expand a product of k letters in signs along the tree of the nested words. The paper uses an induction on the scales (Lemma 3.2). The words, the parameters and the analytic part are the same. Section 6 treats the length of the trace as one more place that is fixed at n.

## Sources

`targets/trace-reconstruction-order/`: `constructor_A.md` 4d1b4adbbb63642483e922508ac4d21c, `audit_hostile_A.md` d9692674ffaea604c34e50146bf9dd10, `blind_reconstruction_A.md` 30d61a3fe4f9a826634d36d81de1e17e, `AUDIT.md` ac2668577d6ad3cb6fffcae0b554b067 (with the paragraph on the paper).

Literature opened by the writer, by the auditors or at the merge: Nazarov–Peres, De–O'Donnell–Servedio, Chen–De–Lee–Servedio (both versions), Cheng et al., Burudgunte–Valiant–Wang (arXiv v1), Holenstein et al. (authors' version), Grigorescu–Sudan–Zhu (arXiv v2), Dudík–Schulman (a text version of the article), and the three manuscripts of September and October 2026. Of the two papers of Chase only the statements of the bounds were compared (n^(3/2)/(log n)^7 in the arXiv version of the first one; exp(Õ(n^(1/5))) in the arXiv abstract of the text on the upper bound). Not opened: Borwein–Erdélyi–Kós, quoted for a well-known statement. Bibliographic data: Crossref, DataCite and arXiv.

## Not in the paper

Part 2 of the target (two models of the construction behind the lower bound for T(n)), Proposition 3 of part 1, and the remark on small retention probability (target `trace-reconstruction-worst-case`). They are on the sheet or in the records.

## What stays open

The order of log T(n); the right tolerance for fixed k ≥ 2; the least number of letters for which an accuracy exp(−(log n)^A) is possible.
