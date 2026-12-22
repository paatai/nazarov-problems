Curated by Paata Ivanisvili

# STATUS — paper/mps-inequality

**Status: version 4, draft 1, before the paper audits** (22 December 2026, 05:22 PT).

- Title: "On a question of Nazarov about the McGehee–Pigno–Smith inequality at the critical length". 25 pages. Problem N138, which stays partial.
- Version 3 (`main.tex` md5 2295cd4fda7e8f4e21ef5a9d6232027d) had passed both paper audits. Its record and the records of versions 1 and 2 are in `STATUS_v1_to_v3.md` (the old `STATUS.md`, unchanged).
- Version 4 corrects the passages that became outdated by the new results on N138. These results are in the second paper, `paper/mps-critical-length` (quoted as [Iv2]); the reasons for a second paper are given in its `STATUS.md`.
- **No theorem, proof, table or constant is changed**, and the numbering is the same (compared label by label), except that Section 1.7 and Question 9.6 are gone.

| File | md5 |
|---|---|
| `main.tex` (995 lines) | 35b80a6d127817e308b3d769ad4b47c8 |
| `main.pdf` (25 pages) | 77a13120bbb9e699bf87d82f7db3b9f2 |
| `v3_to_v4.diff` (`patch -p1`, version 3 → version 4) | aaeba31ec1cee49f529493321742be2c |

Compilation as for version 3: no warnings, no undefined references, no overfull or underfull boxes.

## Changes

| Version 3, line | Change | Basis |
|---|---|---|
| 45 (abstract) | "remains open" only for general frequencies and coefficients; a sentence on the second paper; the abstract is shorter (same claims, fewer remarks on method and numerics) | [Iv2], Theorems 1.5, 1.7 |
| 68 (introduction) | "In general the question … is open"; two sentences on the second paper | the same |
| 92 (known results) | the exponent 15/2 can be replaced by 3 | [Iv2], Corollary 1.2 |
| 192 (after Theorem 1.2) | the order of L_N(1) is log N | [Iv2], Theorem 1.7 |
| 209–214 (Section 1.7, "Verification") | deleted; the current rules for papers do not allow it | — |
| 616, 787 (Remarks 6.10, 7.7) | reworded without reference to Section 1.7; mathematical content unchanged; reference to the shorter proof of Theorem D | [Iv2], Section 6 |
| 851, 919 (numerics) | "compatible both with C(1) > 0 and with C(1) = 0" replaced: configurations with almost constant argument cannot give C(1) = 0 | [Iv2], Theorem 1.7 |
| 933 (after Question 9.1) | a case in which the constant does not depend on the number of runs | [Iv2], Corollary 1.6 (a) |
| 939 (after Question 9.2) | positive for coefficients in a half-plane; open for general coefficients, also for shifts alternating between 0 and ½ | [Iv2], Theorem 1.7, Section 9 |
| 959 (after Question 9.4) | what is now covered in (a) and (b), and what remains | [Iv2], Theorem 1.5 |
| 967–971 (Question 9.6) | question removed; both parts are answered | [Iv2], Theorem 1.7 |
| 974 | acknowledgment in the form now required | — |
| bibliography | [Iv2] added | — |

## Points for the paper audits

Only the changed lines need a check (`v3_to_v4.diff`, 143 lines): do they claim no more than [Iv2] proves? In particular the discussion after Question 9.4: in (a), after the removal of boundedly many long runs the remaining runs in that coset are separated by elements of the other coset, so Theorem 1.5 of [Iv2] applies.
