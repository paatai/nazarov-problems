Curated by Paata Ivanisvili

# STATUS — paper/heat-smoothing-l4

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**30 December 2026, 10:15 PT: the dated note is sharper now.** Section 1.8 gives the exact rate 2d/p in Gauss space (best possible constant for all d together) and names the paper `heat-smoothing-gauss-space`, Section 1, as the source, in place of the sheet. No theorem and no proof was changed; version number and status stay. `main.tex` md5 5d09d848c7ff756d1adf9cb2a83f9036.

**30 December 2026, 08:17 PT: dated note.** Sections 1.2 and 1.8 say now that the Gaussian form of the conjecture is proved for every p ≥ 2, with the rate d/(p − 1). Source: sheet N213, item (xii); `targets/heat-smoothing-7W/AUDIT.md`. No theorem and no proof was changed; version number and status stay. `main.tex` md5 then 3bb9168414a3247a4f15a3c23f22d68b (before: 76885ff435783afbba318a2ec54e7061), `main.pdf` 12 pages.

(Merged 22 December 2026, 12:22 PT; draft 1: 11:21 PT.)

- **Reference updated (18:27 PT, 22 December 2026), nothing else changed:** the bibliography entry [HI26] also names arXiv:2612.36345 (22 December 2026) of the same authors. `main.tex` md5 76885ff435783afbba318a2ec54e7061, `main.pdf` 12 pages, md5 e5b72dbe918a2a5423e2a2016e4cba2a (the table below lists the version before). `paper/heat-smoothing-real` got the same addition (`main.tex` md5 bb25d27a5017a1895a2a7536bc42a570).

- Title: "Heat smoothing in Gauss space: a criterion in L^4 and a comparison with one variable". 12 pages, 15 references, `amsart`.
- Problem N213 (heat smoothing conjecture of Mendel and Naor, exponents p > 2), partial. Target: `targets/heat-smoothing-p4`.
- **The conjecture stays open for every p > 2, on the cube and in Gauss space.** The abstract and Sections 1.2 and 1.8 say so. (30 December 2026: in Gauss space it is proved since, see the note above.)
- `paper/heat-smoothing-real` (version 2.1, `main.tex` md5 5d251394f09f44ad75ebda222edcda44) was searched first: it contains none of these results. It has no windows of Hermite degrees, no criterion, no comparison of dimensions and no norming form; Gauss space occurs there only in citations. So this is a new paper; the older one is cited as [HSR] and needs no change.

| File | md5 |
|---|---|
| `main.tex` (572 lines) | 5dd0bdcfaf07b26aa3c6ba8275395e68 |
| `main.pdf` (12 pages) | 74b76d3c0598172d6cc8a71346ff1021 |
| `code/certificates.json` | aa219a51a697ea61d50eae75f6c71322 |
| `code/check.py` | 22454317fcb481986919d287a12a4712 |
| `code/check.txt` (its output) | 9e9e7990ac3b2000d3d298909ba332ce |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes.
**The proof of Theorem 2 relies on a computation** (all windows except (1,3)). To repeat it: `python3 code/check.py` (standard library, exact arithmetic, one second). It also checks the upper bounds of Theorem 2 and the two computations in the proof of Theorem 3(c).

## Paper audits

Both audits read draft 1 (`main.tex` md5 6d68758d66cf0132763553f5e3b4204c), independently of each other. The merger is the author of audit 2; that report was closed before the report of audit 1 was opened.

| File | md5 | Result |
|---|---|---|
| `AUDIT_paper_1.md` | 93bba1e8a3368d1237dc170d29f9e824 | ACCEPT WITH FIXES; FATAL 0, MAJOR 0, MINOR 11 |
| `code_audit1/fixes.diff`, `code_audit1/check_py.diff` | 58e66a907f47e9f2ca09b9fb91ff1ac9, 4470501ea993e52b6e6577301d656bf5 | applied |
| `AUDIT_paper_2.md` | 6a50d15a6e84415691f40f9d505a87a9 | ACCEPT WITH FIXES; FATAL 0, MAJOR 1 (a missing credit), MINOR 10 |
| `code_audit2/fixes.diff` | 1f159e4fc9440b77b6e3330dc8e4e904 | applied |

- All changes: `REVISIONS.md`. No theorem, constant, certificate or number was changed.
- **Deviations from the audits:** none in content. Where both audits correct the same point, one wording was chosen; one sentence of credit stands in Section 1.7 (audit 1) and not in Section 1.6 (audit 2).
- Both auditors checked line by line the statements that had not been checked twice before (Theorem 1 with its new proof, the new certificates, Section 6, the remarks after Theorem 3), and verified all eight certificates with own programs in exact arithmetic for every graph.

## Sources

| Short name | File | md5 |
|---|---|---|
| C | `targets/heat-smoothing-p4/constructor_A.md` (with errata) | 7ca978debdcbc133721e9eb9e3753821 |
| C2 | `targets/heat-smoothing-p4/constructor_A2.md` (with errata) | 276fa5ce8c781ca8a6952c80cb90f8a2 |
| B | `targets/heat-smoothing-p4/blind_reconstruction_A.md` | cf27b5561eb3863bb4acfc0b52a76617 |
| B2 | `targets/heat-smoothing-p4/blind_reconstruction_A2.md` | 42fb607f864b8e5089131b0d6706c460 |
| H | `targets/heat-smoothing-p4/audit_hostile_A.md` | e78536d08d6b3042ee1536b89c74d663 |
| H2 | `targets/heat-smoothing-p4/audit_hostile_A2.md` | 290213ac54f1fd9993368f77d66373f3 |
|  | `targets/heat-smoothing-p4/AUDIT.md` | 9697cef9ffa3563d31df00debe9b4e3d |
| N213 | `problems/N213-…/problem.tex`, items (vii)(e) and (viii) | 5355937f3d9846a1d2cba503e12d5a40 |

The author of the draft wrote none of these files. The sheet N213 is listed in the version that the draft used; at the merge (12:22 PT) it got the link to this paper and one sentence of credit to Cortooms in item (vii)(e).

## Map: statements, sources, checks

"Both" = hostile audit and blind reconstruction of the target. In addition both paper audits confirm every line of this table.

| Paper | Source | Checked before |
|---|---|---|
| Theorem 1 (criterion, p = 4) | C2 Theorem 3; B2 Section 2; sheet (viii)(b) | both. **The form with the polynomials κ_j and the average over S_4, and the proof of positivity (Lemma 3.2), are new**; see the next section |
| Theorem 2 (eight windows, λ and r) | C2 Theorem 1, Proposition 2; sheet (viii)(c) | both. **The certificates in `code/` are new ones** in the coordinates of Theorem 1 |
| Theorem 3(a) (equivalence) | B Theorem 1′; H Section 3(a); sheet (viii)(a) | both; proof of Lemma 5.1 as in C, Step 1 |
| Theorem 3(b) (failure for every p > 2) | B Theorem 11 | proved in B, read line by line in H, Section 7. This is the longest proof; written out completely here (Section 6) |
| Theorem 3(c) (example, window (4,6)) | B Section 7.1; sheet (viii)(a) | both, exact. The identity (5.1) with 41/12 is that of H, Section 2, after the substitution 24·(coefficient of He_6) = c − a; it implies the bound 3.41 of the sheet |
| Theorem 4 (norming form on the cube) | C Theorem 2; sheet (vii)(e) | both, with these constants |
| Lemma 2.1 | B Lemma 6 | both (used without proof in C) |
| Lemma 3.1 (diagram formula) | standard; short proof by generating functions written for the paper | the statement: both |

## New in this paper (not in the target; checked in both paper audits)

1. **Lemma 3.2 and Section 3.3.** C2 uses projections on irreducible representations of S_ℓ (Schur's lemma), B2 uses sl_2. Here the squares are explicit: j pairs of free indices are antisymmetrized, and the sum over all choices of the pairs is counted directly. After division by w(Γ) the equations become (1.6), with small integer coefficients.
   Tests (evidence, not in the paper): all eight certificates of C2, rewritten in the new coordinates, satisfy (1.6) exactly; the kernels of B2 are equal to the new ones up to positive factors c_a·c_b in all 1219 cases with degrees at most 6; for random f on R^m, m ≤ 3, degrees 1 to 3, the moments, the sum over graphs and the explicit squares (3.2) agree; the largest λ of the semidefinite program is the same as in both reports for all eight windows.
2. **Section 4.2.** The matrices for the window (1,3) are printed, with all 18 equations. This part needs no computer. All printed numbers were compared with `certificates.json` by a program.
3. **Section 6, Step 5.** The bound for Laguerre polynomials on the interval of the zeros is proved by Cauchy's formula for the generating function; B cites two classical inequalities (DLMF 18.14.8, 18.14.9). The function g in (6.7) is explicit.
4. **One line after the proof of Theorem 3(c):** the projection of f to every line is 25He_4 − He_6.
5. **Two sentences after Theorem 3:** (1.7) with a factor (1+log_2 d)^(−2) follows from Cortooms' theorem; for 1 < p < 2 inequality (1.7) fails for every ε by Heilman–Ivanisvili.

## Corrections from the checks

- C errata E1, E2, E4 (the hypothesis (1D_p) is false; Theorem 1 of C replaced by the equivalence): Theorem 3.
- C errata E3 (nothing is concluded from numerical tests with wide windows): only the comparison for (2,10) and (3,11) is mentioned, as evidence, in Section 1.8. It was computed again for this draft (1.6125 against 1.6126; 2.3094 in both cases).
- C errata E7 and H, Section 5 (Janson, Larsson-Cohn): Section 1.6.
- C2 errata E2 (= F2): the best constants depend on the dimension; stated after Theorem 3. C2 errata E3 (= F3): nothing for tails, nothing for the cube; stated after Theorem 2. C2 errata E1 (= F1) concerns values that are not in the paper.
- H, Section 7 (last remark): without an upper bound for the degree the equality with one variable is open, not refuted; Section 1.8. For d = 1 it is true (H, Section 3(b)), so the paper says "d ≥ 2".

## Not in the paper (covered by one check only, or routine)

Theorem 2 of C with c = 3/4 or C = 17/c_0; B Propositions 8 and 9; B2 Section 5.1 (exact gaps for d = 3, 5, 6, 7, 8) and Proposition 5; the example for p = 6; the larger constants of B2; the case d = 1 by Borell's inequality; C Propositions 3 and 4 (only the identity E f³Lf = ¾E f²L(f²) is mentioned as an example); `ADDENDUM_A2.md`.

## Literature opened for this draft

Mendel–Naor (arXiv, Remark 5.5, page image), Heilman–Mossel–Oleszkiewicz (arXiv), Eskenazis–Ivanisvili (both papers, arXiv), Heilman–Ivanisvili (note of 18 November 2026), Cortooms (version 2; still the current version on 22 December 2026), Galatan (arXiv:2612.29892, 18 December 2026; **new credit**, it gives the exact places in Janson's book and in Larsson-Cohn's paper). Not opened: the books of Janson, Stein and Szegő; the full text of Larsson-Cohn (only excerpts), Nualart–Peccati and Schrijver (cited for standard facts that the proofs do not use). Bibliographic data: Crossref, 22 December 2026.
New credit compared with the sheet: Mendel and Naor mention that P. Cattiaux proved the case d = 1, p = 4 in Gauss space; quoted in Section 1.1.
Searches (22 December 2026): seven arXiv queries and two web searches; no earlier version of Theorems 1–4 found.
Opened in addition in audit 2: Barak et al. (arXiv:1205.4484, Lemma 5.1), the new reference [BBH12].
