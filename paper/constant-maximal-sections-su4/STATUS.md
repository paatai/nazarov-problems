Curated by Paata Ivanisvili

# STATUS: `paper/constant-maximal-sections-su4`

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

- **Title:** Convex bodies with SU(4)-symmetry, constant maximal sections and constant projections. **Version:** 1.0, 30 December 2026, 10:42 PT. **Pages:** 10, 18 references, `amsart`.
- **Problem:** N110 (Bonnesen's question). **The question stays open**; the abstract and Sections 1.1 and 7 say so.
- **Target:** `targets/constant-maximal-sections-2/`, texts A13 (Corollary 50), A16 (Theorem 58, Corollary 62) and the blind reconstruction of A16.
- `main.tex` md5 `511b2956dcceb3010dbd98220903bf4b`, `main.pdf` md5 `edf43ed13660d178d632673746507b90` (changes with every build). Four runs of pdflatex: no errors, no undefined references, no overfull boxes.
- `code/check_identities.py` md5 `7a954dec73993685652d1cf4eab2a998`, output `code/check_identities.txt`: exact checks of the formulas; evidence only. No proof in this paper uses a computer. (Two quoted results, for SO(3) in [Sym] and for F₄ in [N110], are computer-assisted.)
- **Audits:** `AUDIT_paper_1.md` (md5 `84dfe60ae6d321b2386fe81975828737`), `AUDIT_paper_2.md` (md5 `67e2a2d3c019a8c12fc1578bb5373371`), programs in `code_audit1/`, `code_audit2/`. Both: no error in a statement or a proof.

## Fixes (exact texts in `REVISIONS.md`)

| report, number | place |
|---|---|
| audit 2, 1 | abstract |
| audit 2, 2 | Section 1.1, last paragraph |
| audit 2, 3 | Section 1.2, before Corollary 1.4 |
| audit 2, 4 | Section 1.2, polar actions; references (new entry [Ber01]) |
| audit 2, 5 | Section 7 (2) |
| audit 2, 6 | Section 7 (3) |
| audit 1, C1 | Section 6, "Dimensions" |
| audit 1, C2 | references, entry [N110] |
| audit 1, C3 | code/check_identities.py |
| audit 1, O2 (threshold also in audit 2) | Section 7 (1) |
| audit 2, optional a (checked again by the merger) | Section 3.1, last paragraph |

*Not applied:* optional item O1 of audit 1 (a sentence on the update of Gardner's book). The new reference to [Sym, Section 1.3] in Section 7 (3) leads the reader to the same sentence. Item 7 of audit 2 and O3 of audit 1 concern the sheet N110.

## Statements

| Paper | Source | Comment |
|---|---|---|
| Theorem 1.1 | A16, Theorem 58 | stronger form of the blind reconstruction: P_K constant on S(E), M_K constant only on the symmetric directions (tr u³ = 0) |
| Corollary 1.2 | A16, Theorem 58 | |
| Theorem 1.3 | A13, Corollary 50 with A16, Corollary 62 | same content; the list of the open cases is written out |
| Corollary 1.4 | A16, Corollary 62 | 3 ≤ d ≤ 8; follows already from [Sym] |

## What was read by whom

The proof of Theorem 1.1 is that of the blind reconstruction (`blind_reconstruction_A16.md`). Four parts were new in the paper and had been read by the integrator only: the concavity of g by hand (Lemma 3.3, Proposition 3.4), its mean value J = 64/63 − 26√2/105 (Lemma 3.9), the form of Lemma 4.1, and the classification in Section 6. Both paper audits derived all four again. Both also checked the additional argument for the local form in Section 7 (2). It rests on Sections 3 to 5 of A16, which have the hostile audit of A16: audit 1 did not derive them again, and audit 2 did not verify the two polynomial inequalities again.

*Quoted, not proved here:* [Sym] = `paper/constant-maximal-sections-symmetry` (final), Theorems 1.1, 1.2, Corollary 1.3; [N110] = `constructor_A9.md`, Theorem 39, for Sp(3) and F₄ (audited twice; computer-assisted for F₄).
*Not opened by either auditor:* [Bon26], [Bou68], [Gar06], [HC57], [Hel78], [NRZ14], [Sch14], and the texts of [CDKW14], [IZ80], [KZ23], [MZB17]. The number of [Gar06, Theorem 3.3.6] (new in this version) is confirmed by the publisher's abstract of Chapter 3. The multiplicities in [Hel78, Table VI] were compared with published tables (arXiv:1405.0598, cond-mat/0205288, arXiv:2311.02731).

## Earlier version

Draft 1, 30 December 2026, 10:02 PT, `main.tex` md5 `47dbb2680d9e5c6b8767df95b68f2486`.
