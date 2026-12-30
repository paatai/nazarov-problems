Curated by Paata Ivanisvili

**30 December 2026, 05:42 PT: later preprints.** Section "What remains open": dated note that Problem 5 (S. Shao, arXiv:2612.41854) is answered positively in every dimension n ≥ 3 by an unrefereed preprint (sheets N112, N113). One reference added; no theorem and no proof changed. `main.tex` md5 e0fbc098bf56cb3c112ea31d296627f4 (before: 0b794615e55d0edbb201aadca453751c), `main.pdf` 12 pages.

**29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public.** The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `0b794615e55d0edbb201aadca453751c`, `main.pdf` md5 `15ca76e589ed0b3e5a755c27126537a2`, 12 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `bfbeb94ab146b7a8e9baf81328be0963`, `main.pdf` md5 `4b27962c33fe590fc48a6ca0c5a7226a`. Other md5 sums in this file are older.

# STATUS: paper/busemann-petty-5-certificates

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *The fifth Busemann–Petty problem in dimensions five to twelve*. Problem N112. 12 pages, 22 references. Version of 22 December 2026, 17:16 PT. It differs from the final version of 16:44 PT only by the sentences on n = 13 in Section 1.5 and Remark 5.4 and by two lines of the preamble (REVISIONS.md, changes 29–32). No theorem, proof or number of a statement changed; these sentences were not read by the paper auditors.
- Target: `targets/busemann-petty-5-linear/`, parts A2 (n = 6), A3 (n = 5, 7, 8), A4 (n = 9, 10, 11) and A5 (n = 12).
- **State of the problem:** the answer is yes for 5 ≤ n ≤ 12 (this paper), for n = 13 (sheet N112; `targets/busemann-petty-5-linear/AUDIT.md`, part A6; not proved in this paper) and for all n ≥ n₀ (n₀ is not computed; paper `busemann-petty-high-dimensions`). Open: n = 3, n = 4 and 14 ≤ n < n₀.
- Changes against draft 1: `REVISIONS.md` (exact text). No theorem and no step of a proof was changed; the programs, the certificates and all outputs are those of draft 1.
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | bfbeb94ab146b7a8e9baf81328be0963 |
| `main.pdf` | 4b27962c33fe590fc48a6ca0c5a7226a (changes with every build) |
| final version of 16:44 PT, `main.tex` | 38bf75d91134b197d313f8eaf9c51071 |
| draft 1, `main.tex` (read by both auditors) | 7a879324af5a36b1ac83247a089d0d07 |
| `audit1.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 5 MINOR, 2 optional) | 219c53020e26d1337e196da9a5701189 |
| `audit2.md` (ACCEPT WITH FIXES; 0 FATAL, 0 MAJOR, 9 MINOR) | 3fa5809687e4db806922f90a8ec7a0ec |
| `REVISIONS.md` | 38b1501355e2a38f0c5667757605701a |
| `code/verify.cpp`, `code/cover.py` | 97c951ca0a56e0fa3bea2d24f29199b0, c52d54bb3dbf867202a8cd801993ef09 |
| `code/second_verify.py`, `code/second_cover.py` | 2e2dcf1d20ae63a69d165c437e9d4577, d0a8cf6fd7a38bd3d633a9e21c9045b7 |
| `code/search.py`, `code/README.txt` | 04881f135bd5a8a94591293278a3eef3, 2cbf440edb4e8daf5d30f07e3c158c28 |
| `code/certs_nN.txt`, N = 5, 6 | 3f18fb04f415495b63560bf715fd2ac5, 7a37746da1afc94260c4b0a2417413fc |
| `code/certs_nN.txt`, N = 7, 8 | d1f0f35e754067a34098eb956e3a01a5, 838b73b118aad952441340deb7618c83 |
| `code/certs_nN.txt`, N = 9, 10 | 36926e2576c95f3f43c77f86450ac2a5, dbd90475fce1e8f2315a0efad1ad9768 |
| `code/certs_nN.txt`, N = 11, 12 | 96e038e9b50420ef75dff25573b00f42, 0a5eea65fff48f763726d399cffc3e79 |
| source `constructor_A2.md` | audited ee9d4c6e8a2413e950cd8a688840c312; with errata 1d45eb4e1aa551db9445ea9df0eb0f07 |
| source `constructor_A3.md` | audited 24c481799e82734fc66de18c7af5d82f; with errata b9daa8087ce445219e63d587df4ca795 |
| source `constructor_A4.md` | audited 131109257012d2b8af9584d3fd33230b; with errata abfead45df903f5014fa30eb9448ded1 |
| source `constructor_A5.md` | audited 8c44184913a7e5593639cd4a8cc2593b; with errata 9d100fa1a571369ea4cf24e3a6cb7c13 |
| `audit_hostile_A2.md`, `audit_hostile_A3.md` | 5a6a1658a3f0772726dc05f301ce2311, a4fb65a52a0c2c0e771282902f5c2174 |
| `audit_hostile_A4.md`, `audit_hostile_A5.md` | 66d83187e191dc4f0531a7ea819d7ce3, 6af37b1d5dfadc55f8246204c2d536ee |
| `blind_reconstruction_A2.md` | 34da8e50412c5142f87518fd1d132159 |
| `blind_reconstruction_A3.md`, `blind_reconstruction_A4.md` | 7e2dfc8bd197c2a7c91f6eda5b13ba97, 77093bd516fad25b8523231fa35f72bd |

## State of the checks

| n | hostile audit of the target | blind reconstruction (own certificates, own programs) |
|---|---|---|
| 5 | VALID (A3) | VALID, level 2 (A3) |
| 6 | VALID (A2) | VALID, level 2 (A2) |
| 7, 8 | VALID (A3) | VALID, level 1 (A3) |
| 9, 10, 11 | VALID (A4) | VALID, level 2 (A4) |
| 12 | VALID (A5) | VALID, level 2 (A4, which also covers part A5) |

**The certificates of the paper** (1211 sets of multipliers in `code/`) and the covering were verified for every n with
1. `verify.cpp` and `cover.py`, 2. `second_verify.py` and `second_cover.py` (both pairs in `code/`; described in the paper),
3. own programs of paper audit 2, written from the text of the paper before the programs were opened: `code_audit2/own_S.py` (exact), `own_P.cpp`, `own_cover.cpp`, with outputs; 4. own programs of paper audit 1, also written from the printed text: `code_audit1/third_verify.py`, `third_cover.py`, with outputs. The result was the same each time: all 1211 sets verified, everything covered.

## Statements and sources

| paper | source | checks |
|---|---|---|
| Theorem 1 | Theorem 1 of A2, Theorem 1′ of A3, Theorem 1″ of A4, Theorem 1‴ of A5 | see above |
| Lemma 2.1, Lemmas 2.2 and 2.3 | A2, Sections 1 and 2 | audit VALID; proved in the blind report A2 (Section 2); both paper audits |
| Lemma 3.1 | A2, (3.1)–(3.3); A3, (2) | audit VALID; (2.5) of the blind report A2; both paper audits |
| Lemma 3.2 | A2, proof of Proposition 2; here with a proof by averaging over rotations instead of a reference to distributions | audit VALID; the new proof: both paper audits |
| Proposition 3.3(a) | A2, Proposition 2 | audit VALID; blind VALID (level 1) |
| Proposition 3.3(b) | A3, Lemma 1 | audit VALID; blind VALID (level 1) |
| Lemma 3.5 | A2, Lemma 4.1 | audit VALID; (3.1) of the blind report A2 |
| Proposition 4.1 | A3, Proposition 2 | audit VALID; blind VALID (level 1) |
| Proposition 4.2 | A3, Proposition 3 | audit VALID; both paper audits (not among the blind statements; the blind report A3 has an own criterion near the ball) |
| Proposition 4.3 and the sentences on the local theorem | by the writer | both paper audits: proof complete and correct |
| Propositions 5.1 and 5.2 | A2, Section 7; A3, Section 4; A4, Sections 1 and 2; A5 | programs, see above |
| Section 5.2, end points for the high degrees | A4, Section 1 (b) | audit of A4; both paper audits |
| Remark 5.3 | by the writer | both paper audits |
| Remark 5.4, sentences on n = 4 and on n ≥ 13 | A3, Section 5, item 3; A4, Section 3.1 | numerical evidence of the constructor only, labelled so |

The three points that had fewer than two checks in draft 1 (Proposition 4.3; the two new certificates for n = 6; the description of the programs) were checked by both paper audits. Result: correct, except for two sentences about the programs (REVISIONS.md, A1 1 and A1 2).

Not used: the remark with a proof in A4, Section 3.4 (a bound for log c). It is not needed for anything in the paper.

## One type of certificate for all dimensions

The paper uses only the certificates of A3. For n = 6 the 122 certificates of A2 with c₁ > 1 were written in the format of A3 (the number −Z became Z), and the two certificates of A2 near the ball were replaced by two new ones of the type of A3, for the same c₂ = 1.008 and slightly larger intervals [r, R].

## Deviations from the audits

- Optional change 6 of audit 1 (how θ, θ′ are chosen) is not applied; reason in `REVISIONS.md`. Optional change 7 is applied.
- Where both audits propose a text for the same point, one of the two is used (`REVISIONS.md`).

## Corrections of the audits of the target that are included

- A2, fix 1 (the plane): the wrong remark is not in the paper. Fix 2: `cover.py` rounds the upper end of the range of v upwards. Fix 3: no reference to working files. Fix 4: "computer-assisted" stands in the abstract and directly after Theorem 1.
- A3, fix 1: the sentence "this works for every n ≥ 3" is replaced by Proposition 4.3. Fixes 2 and 3 as for A2.
- A4, fix 1, and A5: "computer-assisted" stands also in the heading of Theorem 1. A4, fix 2: as for A2.

## Programs

- `verify.cpp` is `code_A4/verify4.cpp` (for all n), `cover.py` is `code_A2/check_cover.py` (with the fix), `search.py` is `code_A4/search4.py`. Only comments and file names were changed.
- `second_verify.py` consists of the programs of the audits: `code_audit_A3/verify_certs3.py`, the functions of `code_audit_A2/verify_certs.py` that it uses, and the two changes of `code_audit_A4/verify_certs4.py` (more candidates for θ, θ′; for odd n the test of the high degrees by concavity). `second_cover.py` is `code_audit_A2/verify_cover.py` with the additional bound of `code_audit_A4/verify_cover4.py`.
- All programs were run by the writer for 5 ≤ n ≤ 12, and again in both paper audits; the outputs agree with those in `code/`, up to running times.

## Literature

Taken from the companion papers `busemann-petty-8` and `busemann-petty-high-dimensions` (both final, bibliographic data checked there) and from the sheet N112; [ARSY25] was added after paper audit 2. During the merge the credit to A. Vázquez was added ([Vaz1]–[Vaz3], unrefereed public texts of 14 December 2026: Problem 5 for all n ≥ n₀ and for bodies invariant under products of groups O(d_i) with at most two d_i < 3; Problem 8 for all n ≥ n₀). Facts: `catalog/recheck/sweep5_C.md`. The writer of the merge compared titles, statements, dates and links with the texts at the named commits; the proofs were not checked. These texts say nothing on a fixed dimension, so Theorem 1 is not touched. The searches of the constructor, of the audits and of both paper audits (22 December 2026) found no other result for all bodies in a fixed dimension.

## Links to other texts

The theorem is on the sheet N112 (recorded 22 December 2026, 5 ≤ n ≤ 12; `targets/busemann-petty-5-linear/AUDIT.md`, Section 1). The sheet also has n = 13 (recorded 22 December 2026, 17:15 PT), with further inequalities; the paper refers to the sheet for it. Sentences in the companion papers `busemann-petty-high-dimensions`, `busemann-petty-8`, `busemann-petty-revolution` and `busemann-petty-5` that call Problem 5 open for 3 ≤ n < n₀ are corrected separately. The present paper cites the sheet N113 for Problem 8 in dimensions 5 and 6; when the paper `busemann-petty-8-dimensions-five-six` is final, it can be cited instead.
