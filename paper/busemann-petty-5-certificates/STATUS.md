Curated by Paata Ivanisvili

# STATUS: paper/busemann-petty-5-certificates

Status: draft, waiting for the checks (draft 1, before the paper audits)

- Title: *The fifth Busemann–Petty problem in dimensions five to twelve*. Problem N112. 12 pages, 18 references. Version of 22 December 2026, 16:02 PT.
- Target: `targets/busemann-petty-5-linear/`, parts A2 (n = 6), A3 (n = 5, 7, 8), A4 (n = 9, 10, 11) and A5 (n = 12).
- **State of the problem with this paper:** the answer is yes for 5 ≤ n ≤ 12 and for all n ≥ n₀ (n₀ is not computed; paper `busemann-petty-high-dimensions`). Open: n = 3, n = 4 and 13 ≤ n < n₀.
- Compilation: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. No git command that writes was run.

| File | md5 |
|---|---|
| `main.tex` | 7a879324af5a36b1ac83247a089d0d07 |
| `main.pdf` | 9117cf14883ef8ad9da8c6d52e2cfc40 (changes with every build) |
| source `constructor_A2.md` | audited ee9d4c6e8a2413e950cd8a688840c312; with errata 1d45eb4e1aa551db9445ea9df0eb0f07 |
| source `constructor_A3.md` | 24c481799e82734fc66de18c7af5d82f |
| source `constructor_A4.md` | 131109257012d2b8af9584d3fd33230b |
| source `constructor_A5.md` | 8c44184913a7e5593639cd4a8cc2593b |
| `audit_hostile_A2.md`, `audit_hostile_A3.md` | 5a6a1658a3f0772726dc05f301ce2311, a4fb65a52a0c2c0e771282902f5c2174 |
| `audit_hostile_A4.md`, `audit_hostile_A5.md` (both final, 15:52 PT) | 66d83187e191dc4f0531a7ea819d7ce3, 6af37b1d5dfadc55f8246204c2d536ee |
| `blind_reconstruction_A2.md` (version of 15:25 PT) | 34da8e50412c5142f87518fd1d132159 |
| `code/verify.cpp` | 97c951ca0a56e0fa3bea2d24f29199b0 |
| `code/cover.py` | c52d54bb3dbf867202a8cd801993ef09 |
| `code/second_verify.py` | 2e2dcf1d20ae63a69d165c437e9d4577 |
| `code/second_cover.py` | d0a8cf6fd7a38bd3d633a9e21c9045b7 |
| `code/search.py` | 04881f135bd5a8a94591293278a3eef3 |
| `code/README.txt` | 2cbf440edb4e8daf5d30f07e3c158c28 |
| `code/certs_nN.txt`, N = 5, 6 | 3f18fb04f415495b63560bf715fd2ac5, 7a37746da1afc94260c4b0a2417413fc |
| `code/certs_nN.txt`, N = 7, 8 | d1f0f35e754067a34098eb956e3a01a5, 838b73b118aad952441340deb7618c83 |
| `code/certs_nN.txt`, N = 9, 10 | 36926e2576c95f3f43c77f86450ac2a5, dbd90475fce1e8f2315a0efad1ad9768 |
| `code/certs_nN.txt`, N = 11, 12 | 96e038e9b50420ef75dff25573b00f42, 0a5eea65fff48f763726d399cffc3e79 |

## State of the checks

| n | hostile audit | blind reconstruction |
|---|---|---|
| 6 | VALID (A2), with own verifier and own covering | VALID, level 2, with own certificates (287 boxes) and own programs |
| 5, 7, 8 | VALID (A3), with own verifier and own covering | **running** |
| 9, 10, 11 | VALID (A4), with own verifier and own covering | **running** |
| 12 | VALID (A5), with the same own programs | **running** |

All hostile audits are final. The paper must not be called finished before the blind reconstructions for n ≠ 6 have a verdict.

## If a check is not complete in time: how to shorten the list of dimensions

`python3 /tmp/coord/drafts_N112_certs/set_range.py paper/busemann-petty-5-certificates OUT 11` makes the version for 5 ≤ n ≤ 11 in the new folder OUT; with 8 instead of 11 the one for 5 ≤ n ≤ 8 (any upper end from 6 to 11 is possible). The paper folder is only read. The program changes the three macros at the beginning of `main.tex`, the title, the rows of Tables 1 and 2, the first sentences on large n in Remark 5.4 and `code/README.txt`, removes the files for the larger n, and compiles. It works also after corrections of the text; if it does not find one of these places, it stops and names it. Tested on this version for 6, 8, 10 and 11: no warnings. By hand: this file.

## Statements and sources

| paper | source | checks |
|---|---|---|
| Theorem 1 | Theorem 1 of A2, Theorem 1′ of A3, Theorem 1″ of A4, Theorem 1‴ of A5 | see above |
| Lemma 2.1, Lemmas 2.2 and 2.3 | A2, Sections 1 and 2 | audit VALID; proved in the blind report (Section 2) |
| Lemma 3.1 | A2, (3.1)–(3.3); A3, (2) | audit VALID; (2.5) of the blind report |
| Lemma 3.2 | A2, proof of Proposition 2; here with a proof by averaging over rotations instead of a reference to distributions | audit VALID; new wording of the proof |
| Proposition 3.3(a) | A2, Proposition 2 | audit VALID; blind VALID (level 1) |
| Proposition 3.3(b) | A3, Lemma 1 | audit VALID; blind of A3 running |
| Lemma 3.5 | A2, Lemma 4.1 | audit VALID; (3.1) of the blind report |
| Propositions 4.1 and 4.2 | A3, Propositions 2 and 3 | audit VALID; blind of A3 running |
| **Proposition 4.3** | **by the writer** | see "Points with fewer than two checks", 1 |
| Propositions 5.1 and 5.2 | A2, Section 7; A3, Section 4; A4, Sections 1 and 2; A5 | two pairs of programs, for every n |
| Section 5.2, end points for the high degrees | A4, Section 1 (b) | audit of A4: VALID for every n ≥ 3 |
| Remark 5.4, sentences on n = 4 and on n ≥ 13 | A3, Section 5, item 3; A4, Section 3.1 | numerical evidence of the constructor only, labelled so |

Not used: the remark with a proof in A4, Section 3.4 (a bound for log c). It is not needed for anything in the paper.

## One type of certificate for all dimensions

The paper uses only the certificates of A3. This covers n = 6 as follows.
- The 122 certificates of A2 with c₁ > 1 are certificates of A3 without terms ζ_j. They were only written in the format of A3 (the number −Z became Z).
- The two certificates of A2 near the ball (T¹ = 0, another condition (P′)) are replaced by two **new** certificates of the type of A3, for the same c₂ = 1.008 and slightly larger intervals [r, R]. They were found with `search3.py` of A3 (15:17 PT).
- The new list for n = 6 was verified with both verifiers and both covering programs: 124 of 124, everything covered.

## Points with fewer than two checks. The paper audits should look at them first.

1. **Proposition 4.3** (certificates near the ball exist for every n ≥ 3) and the sentences on the local theorem after it; in the same way the short argument in Remark 5.3 (every certificate near the ball contains a term with m_j = 1). The audit of A3 checked the infinitesimal version (its Section 5, item 1); the choice of the numbers is from there. The complete proof is by the writer. Test of the writer: with the explicit choice all conditions hold for n = 3, 4, 5, 6, 9, 20 (floating point). It is not used in the proof of Theorem 1.
2. **The two new certificates for n = 6** (see above): verified by both programs, run by the writer.
3. The description of the programs in Sections 5.2–5.6, and the fact that both pairs of programs do what is described there.

## Corrections of the audits that are included

- A2, fix 1 (the plane): the wrong remark is not in the paper. Fix 2: `cover.py` rounds the upper end of the range of v upwards. Fix 3: no reference to working files. Fix 4: "computer-assisted" stands in the abstract and directly after Theorem 1.
- A3, fix 1: the sentence "this works for every n ≥ 3" is replaced by Proposition 4.3. Fixes 2 and 3 as for A2.
- A4, fix 1, and A5: "computer-assisted" stands also in the heading of Theorem 1. A4, fix 2: as for A2.

## Programs

- `verify.cpp` is `code_A4/verify4.cpp` (for all n), `cover.py` is `code_A2/check_cover.py` (with the fix), `search.py` is `code_A4/search4.py`. Only comments and file names were changed.
- `second_verify.py` consists of the programs of the audits: `code_audit_A3/verify_certs3.py`, the functions of `code_audit_A2/verify_certs.py` that it uses, and the two changes of `code_audit_A4/verify_certs4.py` (more candidates for θ, θ′; for odd n the test of the high degrees by concavity). `second_cover.py` is `code_audit_A2/verify_cover.py` with the additional bound of `code_audit_A4/verify_cover4.py`. For n = 9, …, 12 the outputs of both agree with the outputs in `code_audit_A4` and `code_audit_A5`, line by line, with the numbers of boxes and the bounds. The changes were necessary: the program of the audit of A3 has no suitable candidate for θ, θ′ for n = 10, and the covering program of the audit of A2 leaves one box for n = 11.
- All programs were run by the writer for 5 ≤ n ≤ 12, 15:36–16:01 PT. The outputs `cover_nN.txt` are identical with those of the target for all n ≠ 6, and `verify_nN.txt` for n ≥ 9. For n = 5, 7, 8 the same certificates are accepted as in A3, with other numbers of boxes, because `verify4.cpp` has one more choice of θ, θ′. For n = 6 the list is new, see above.
- Third test (floating point, own code of the writer, from the formulas as printed in the paper, not in the folder): for all 1211 sets of multipliers the matrices in (S) are positive definite for l ≤ 1200 and Ψ < 0 at 4000 random points (ρ, h, c) with many values of (y, z, s).

## What a referee should check first

1. Proposition 4.1: that EΨ ≥ 0 uses the isotropic position (degree 2) and the normalization (degree 0), and the direction of all inequalities in (4.2).
2. Condition (P′) and the proof of Proposition 4.2.
3. Lemma 2.2, in particular the monotonicity, and its use for whole cells in Section 5.4.
4. (E2): Descartes' rule and the sign of C₁.
5. Section 5.2: the replacement of ν_l and ν_l² by intervals for l > L, and the two end points for 1/λ_l.
6. Proposition 4.3.

## Literature

Taken from the companion papers `busemann-petty-8` and `busemann-petty-high-dimensions` (both final, bibliographic data checked there) and from the sheet N112. No new search for this draft; the searches of the constructor and of the audits (22 December 2026) found no other result for all bodies in a fixed dimension.

## Sentences elsewhere that have to be changed when the result is recorded

They still say that Problem 5 is open for 3 ≤ n < n₀: `paper/busemann-petty-high-dimensions/main.tex` (lines 46 and 148), `paper/busemann-petty-8/main.tex` (line 153), `paper/busemann-petty-revolution/main.tex` (line 124), `paper/busemann-petty-5/main.tex` (lines 1350 and 1352). On the sheet N112 the two macros with the lists of dimensions have to be changed; it now has only n = 6. The present paper cites the sheet N113 for Problem 8 in dimensions 5 and 6; when the paper `busemann-petty-8-dimensions-five-six` is final, it can be cited instead.
