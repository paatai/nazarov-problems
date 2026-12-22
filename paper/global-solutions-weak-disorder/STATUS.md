Curated by Paata Ivanisvili

# STATUS — paper/global-solutions-weak-disorder

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

22 December 2026, 04:21 PT.

- Title: "One force, one solution in weak disorder: global solutions of the random Hamilton–Jacobi equation in dimensions three and higher". 19 pages, `amsart`, 33 references.
- Problem N214; target `targets/polymer-uniqueness-weak-disorder` (`AUDIT.md` md5 36208638fb03a060f14af54bb5b9e9ab, VERIFIED).

| File | md5 |
|---|---|
| `main.tex` (762 lines) | 9714c4d977077578af33a061bba5cea7 |
| `main.pdf` (19 pages) | e122065c3eb95b642cb0c1dcaef39c9d |
| `AUDIT_paper_1.md` (fatal 0, major 0, minor 8) | 04326720de5f9037caf1c7220f47fdb3 |
| `AUDIT_paper_2.md` (fatal 0, major 0, minor 10) | afd39d8e448c85f501bf62eb0f93abb6 |
| `code_audit1/fixes.diff` | a83285ff29648b803fda9ee81ea79bcc |
| `code_audit2/fixes.diff` | 1e8d42ce9ac8039f1d2d6653fac775f9 |

Both audits read draft 1 (`main.tex` 88484f9aa789c6062d1587f9d00fdb3f), derived every step again, and report that all proofs are complete and correct.

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Theorems and their checks

| Paper | Range | Checks |
|---|---|---|
| Theorem 1 (i)–(vii): existence, limits of the kernels, all solutions, uniqueness, attraction from the remote past, attraction as t → ∞ for power growth, one-sided polymers | φ ≥ 0, 0 ≤ β < β_c | target: hostile audit and blind reconstruction; both paper audits |
| Theorem 2: almost sure attraction as t → ∞ fails for some Ψ with ∇Ψ → 0 | φ ≥ 0, 0 < β < β_c | both paper audits (complete readings of Section 6). The target covered only the interior of the L² region |
| Theorem 3: (W1), (W2), (W3) | φ ≥ 0, 0 ≤ β < β_c | target: hostile audit and blind reconstruction; both paper audits |
| Remarks 7.1–7.3: φ of any sign and small β; ℤ^d; Poissonian forcing | see there | outlines in the paper; complete proofs with two checks in the target |

## Applied fixes

All 8 points of audit 1 and all 10 points of audit 2; texts in `REVISIONS.md`.

**Deviations from the audits (wording only).**
1. Audit 1, M1 and M2, and audit 2, issues 3 and 4, concern the same sentences: one combined wording each.
2. Audit 1, M3: one sentence added, "(The proofs below use only the first one, which is proved again in (3.1).)".
3. Audit 2, issue 8: "for all k ≥ 1" is said once for both conditions on a.
4. The optional sentence of audit 2 (failure of the factorization formula in L¹ with two infinite limits, between the L² threshold and β_c) is **not** in the paper: it belongs to N215 and would need its own proof here.

## Open points

- References that no auditor of the paper could open: Widder (quoted as in Lin–Zhang), Nelson (standard theorem), and the thesis of Navarro Lameda. The thesis was read in an earlier literature check (`catalog/recheck/sweep2_F.md`, with the numbers of its theorems); on 22 December the page was behind an access check. Kifer, Theorem 2.7: seen in the original by audit 1 and in `targets/global-solutions-she/audit_hostile_A.md`, F5.
- Open problems are listed in Section 1.6: forcing correlated in time, β = β_c, the optimal growth condition in (vi). The report `targets/factorization-coloured-noise` (N215) is not verified and is not mentioned in the paper.
