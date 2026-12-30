Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-scheme

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)** (version 1, final, 29 December 2026, 22:04 PT).

| | |
|---|---|
| Title | Reflectionless measures and the David–Semmes problem in all dimensions (draft: "… David–Semmes theorem …") |
| Version | 1, final; 11 pages (draft: 11), 18 references (draft: 17) |
| `main.tex` | md5 193efd048e95ab6dcb1426d00c5c78b6 (audited draft: 5ccfaf8744e4fdb460d28be019e99a95) |
| `main.pdf` | md5 e730e2367f88f357adae0c21bb605d90 (audited draft: a231f20afbaff2b1e2d500bbcbdeec95) |
| Audit 1 | `AUDIT_paper_1.md`, md5 8e9d0d81b031cfba63c8ca40a63fb3a5: 0 fatal, 0 major, 6 minor, 1 cosmetic, 3 optional; programs in `code_audit1/` |
| Audit 2 | `AUDIT_paper_2.md`, md5 3ce003e68e335f74b5482bd55dec473d: 0 fatal, 0 major, 7 minor, 5 cosmetic, 3 optional |
| Problem | N051, Theorem S of the sheet; the label of the sheet stays "partial" (panel, 3 to 0) |
| Changes | `REVISIONS.md` (every changed place); `CHANGES_merge.md` (every issue, and the texts for the sheet) |

Merged by paper auditor 1. No statement, constant or number of a theorem, lemma, equation or section changed; the heading of Theorem 1 has one more reference. Every changed place was read again in the compiled PDF. All checks were made by automated readers, not by human referees.

## Decisions of the merger

- **Dependence of θ and M on the constants (Section 6.5).** The reports propose different repairs. Taken: the text of report 2, which cites Theorem 7.3 of the preprint UR26 for the form with controlled constants. Auditor 2 has read that theorem. The merger has not, because the server refused the download. The two checkers of N046 (`catalog/recheck/deep_check_N046_A.md`, `_B.md`) read it, too, and found it and Appendix A correct, but their notes do not mention the constants. Not taken: the new Remark 6.3 of report 1 (derivation from the qualitative theorem by a gluing argument). Its proof is written out in report 1, Section 3, but report 2 has only a sketch of it, and nobody except its author has checked it. It is available if a reader wants to avoid the citation of UR26.
- **Tolsa 2015 (Section 1.5).** Report 1 called the reference to Sections 3 and 4 correct. That was wrong. The merger compared the source again: report 2 is right, the plan is that of Section 4 (weak constant density condition), and the theorem on uniform measures uses Reifenberg flatness. The text of report 2 was taken.
- **One consequence of these fixes.** The sentence "The proof does not use the proofs in …" was adapted (Section 1.5), because Farag is now among the earlier proofs and UR26 is now quoted for the criterion.
- **Published version of Jaye–Nazarov 2019** (report 1, optional 1). The merger read the place after Question 1.2 in the open copy of the published version (par.nsf.gov, 10084558). There is no sentence that weaker statements would suffice. Nothing has to be quoted.

## What is new, and what is not

- Theorem 1 (bounded Riesz transform implies uniform rectifiability, all 1 ≤ n < d) is **known**: Mattila–Melnikov–Verdera (n = 1, d = 2), Farag (n = 1, all d), Nazarov–Tolsa–Volberg (n = d-1), the preprint UR26 (2 ≤ n ≤ d-2). The paper says so in the abstract, in the heading of the theorem and in Sections 1.1 and 1.5.
- The scheme for all n under the assumption that the classification holds is due to Jaye and Nazarov (2019, Proposition 3.1 and Section 7). The plan of the proof is that of Tolsa (2015, Section 4), who made the corresponding step for uniform measures.
- (F2) is a special case of Theorem 3 of `paper/flat-reflectionless-measures`. (F1) is a known argument.
- New as far as we know: (F1) and (F2) can take the place of the classification in the scheme of Jaye and Nazarov, for all 1 ≤ n < d.
- Not proved: the classification of the regular reflectionless measures for 2 ≤ n ≤ d-2. It stays open.

## Sources that were not opened

The book of David and Semmes (1993; its Theorem 2.4 is quoted in Section 6.5) and Vihtilä 1996: neither auditor could open them, and the integrator did not have the book. Mattila 1995, Theorem 6.9: quoted from memory. UR26: opened by auditor 2 (Sections 1, 2, 7, Appendix A; of Proposition 6.3 and Theorem 6.4 only the statements), not by auditor 1.

## Older records (draft, 29 December 2026, 21:27 PT)

| file | md5 | used for |
|---|---|---|
| `targets/reflectionless-scheme-all-dimensions/constructor_S.md` | f23f0d05ebdc4a7b3d80de88c52813cd | statement, Lemma 3.2 (the smallest space that carries a bad measure), Lemma 5.1, comparison with the literature |
| `n051_blind_reconstruction.md` | 682536f205a6eeec10d98f43e69e6aa5 | Lemmas 2.1, 2.2, 3.1, 4.1, the counting in Section 6 |
| `n051_audit_hostile.md` | 193c367abc4239986f88ce26ba517569 | corrections S1 to S4, Remark 6.3, credits |
| `paper/flat-reflectionless-measures/main.tex` | 78e1248686ea3304008118bb7c45750e | Theorem 3 is quoted; nothing else |

The compactness part follows the constructor, the counting follows the blind reader. New in the paper: the induction in Corollary 5.2 runs over the radii 2^(-i-1)s; the dyadic cells are those of Käenmäki, Rajala and Suomala; that a measure of the class on an n-plane is flat is read off from Theorem 3. The seven points that the draft listed for the auditors were checked in both reports.
