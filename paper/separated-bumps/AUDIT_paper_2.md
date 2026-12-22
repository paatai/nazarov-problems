Curated by Paata Ivanisvili

# Paper audit 2: `paper/separated-bumps`, draft 2 ("The separated bump theorem: a short proof and extensions")

Audited file: `main.tex`, md5 `5aabd6bdb5c04a1f14b0740294e820e6`, 15 pages. FIRST VERSION. Started 22 December 2026, 03:38 PT. `AUDIT_paper_1.md` was not opened. Disclosure: I am reader B of Pavlov's preprint for this project (`catalog/recheck/deep_check_N020_N021_B.md`).

## 1. Verdict (first version)

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1 (credit), MINOR: list below, still open.

- **All proofs are complete and correct**, including the parts that only one person had read: the normalization at the end of Section 5, Section 7.1 for $0<\sigma\le1$, and Section 7.3. No statement has to be changed.
- **MAJOR (credit), Section 7.3.** The weights of the counterexample are, up to rounding, the published example of Sawano, Sugano and Tanaka (J. Math. Anal. Appl. 449 (2017), 456–463; the same proof in H. Tanaka, RIMS Kôkyûroku 2041 (2017), 134–143, Proposition 2.4): Cantor sets with constant branching for which $|Q|^{\gamma/n}\langle w\rangle_Q$ is constant on the retained cubes. The paper names only He ("weights of the same kind"). He himself credits this construction to them.
- Pavlov, Zhou and Cen: the attributions of theorems and of the entropy idea are right. One addition for Pavlov is needed: the verification of (A)–(C) for Orlicz bumps (Section 4.1) is his Lemma 2.2, and the counting argument of Lemma 3.3 is the one in his (13) and (24).
- House style: author line, pdfauthor, disclosure sentence (exactly once), no other names, no e-mail address: in order. The file compiles without warnings; md5 of the PDF text layer agrees.

The final version will contain the table of all statements, the list of citations, the numerical test of Section 7.3, the search for earlier work, and `code_audit2/fixes.diff`.
