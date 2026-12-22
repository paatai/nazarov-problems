Curated by Paata Ivanisvili

# STATUS — paper/heat-smoothing-l4

Status: draft 1, before the paper audits (22 December 2026, 11:21 PT)

- Title: "Heat smoothing in Gauss space: a criterion in L^4 and a comparison with one variable". 12 pages, 14 references, `amsart`.
- Problem N213 (heat smoothing conjecture of Mendel and Naor, exponents p > 2), partial. Target: `targets/heat-smoothing-p4`.
- **The conjecture stays open for every p > 2, on the cube and in Gauss space.** The abstract and Sections 1.2 and 1.8 say so.
- `paper/heat-smoothing-real` (version 2.1, `main.tex` md5 5d251394f09f44ad75ebda222edcda44) was searched first: it contains none of these results. It has no windows of Hermite degrees, no criterion, no comparison of dimensions and no norming form; Gauss space occurs there only in citations. So this is a new paper; the older one is cited as [HSR] and needs no change.

| File | md5 |
|---|---|
| `main.tex` (570 lines) | 6d68758d66cf0132763553f5e3b4204c |
| `main.pdf` (12 pages) | 13ac46d7f6bd666c38e1f336b3faebe4 |
| `code/certificates.json` | aa219a51a697ea61d50eae75f6c71322 |
| `code/check.py` | eafd390aa3927c399c6ed374eebfe47f |
| `code/check.txt` (its output) | 9e9e7990ac3b2000d3d298909ba332ce |

Build: three runs of `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes.
**The proof of Theorem 2 relies on a computation** (all windows except (1,3)). To repeat it: `python3 code/check.py` (standard library, exact arithmetic, one second). It also checks the upper bounds of Theorem 2 and the two computations in the proof of Theorem 3(c).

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

The author of this draft wrote none of these files.

## Map: statements, sources, checks

"Both" = hostile audit and blind reconstruction.

| Paper | Source | Checked before |
|---|---|---|
| Theorem 1 (criterion, p = 4) | C2 Theorem 3; B2 Section 2; sheet (viii)(b) | both. **The form with the polynomials κ_j and the average over S_4, and the proof of positivity (Lemma 3.2), are new**; see the next section |
| Theorem 2 (eight windows, λ and r) | C2 Theorem 1, Proposition 2; sheet (viii)(c) | both. **The certificates in `code/` are new ones** in the coordinates of Theorem 1 |
| Theorem 3(a) (equivalence) | B Theorem 1′; H Section 3(a); sheet (viii)(a) | both; proof of Lemma 5.1 as in C, Step 1 |
| Theorem 3(b) (failure for every p > 2) | B Theorem 11 | proved in B, read line by line in H, Section 7. **This is the longest proof; written out completely here (Section 6)** |
| Theorem 3(c) (example, window (4,6)) | B Section 7.1; sheet (viii)(a) | both, exact. The identity (5.1) with 41/12 is that of H, Section 2, after the substitution 24·(coefficient of He_6) = c − a; it implies the bound 3.41 of the sheet |
| Theorem 4 (norming form on the cube) | C Theorem 2; sheet (vii)(e) | both, with these constants |
| Lemma 2.1 | B Lemma 6 | both (used without proof in C) |
| Lemma 3.1 (diagram formula) | standard; short proof by generating functions written for the paper | the statement: both |

Theorem 4 can be removed (with Sections 1.5 and 7 and one sentence of the abstract) if the paper should be about Gauss space only; nothing else depends on it.

## New in this paper, to be read first by the auditors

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
