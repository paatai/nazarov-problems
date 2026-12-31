Curated by Paata Ivanisvili

# STATUS: paper/cauchy-isolated-atoms

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Point masses in Nazarov's question on vanishing Cauchy transforms: isolated atoms". Version 1.0, 31 December 2026, 00:07 PT. Problem N054, Theorem 4 of the sheet. Target `targets/cauchy-transform-zero-12`. Third paper after "Complex measures with vanishing Cauchy transform and planar flat surfaces" (`paper/cauchy-planar-flat-surfaces`, cited as [I]) and "Embeddings of planar flat surfaces, and when the surface determines the measure" (`paper/planar-flat-surface-embeddings`, cited as [II]).

| | |
|---|---|
| Pages | 35, 23 references, two figures, `amsart` |
| `main.tex` | md5 `646859778d6ca4c80c189ba2692c913c` (version 0.9: `54105e503672922cfa33724787060087`) |
| `main.pdf` | md5 `ac0a53d9f740a1d7da7c45609f772bb2` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `9ff08f1f892479a980b0853c3ca97e50`; fatal 0, major 0, minor 12, cosmetic 3 (programs and their output: `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `f65ade476d43fa9e98522ac42bb552ac`; fatal 0, major 0, minor 6, cosmetic 5 |
| `LATE_REMARKS_A.md` | md5 `4ba9396a70fe9f65e393c59cc163d706`; remarks of constructor A during the audits: sources of Theorem 1.1 and Proposition 10.3, reading of the introduction and of Section 11 |
| Sources | `constructor_A_ends.md`, `constructor_A_ends2.md` (letter A), `constructor_B_ends.md`, `constructor_B_components.md` (letter B) in the target folder; their hostile audits and independent reconstructions: `AUDIT.md` there |

Both auditors derived all proofs again. They found no fatal and no major point. 56 replacements; no number of a theorem, lemma, remark, equation or section has changed (all 147 labels compared); two references are new ([dP], [SS]). The merger is auditor 1. Exact texts of all changes, and what was decided where the two reports differ: `REVISIONS.md`.

## Results
1. Theorem 1.1: the second coefficients at one isolated end fill a closed disc; centre and radius come from two linear problems on the double cover.
2. Theorem 1.2: one isolated atom, nu(C) not 0: there is a balanced embedding if and only if |p+p'| <= p-p'.
3. Theorem 1.3: compactness; all ends can be balanced if and only if all finite sets of ends can (also infinitely many isolated ends; the end at infinity need not be isolated).
4. Theorem 1.4: almost everywhere open surfaces: if and only if the finite systems (G_N) of polynomial inequalities with the equations of balance are solvable for all N.
5. Theorem 1.5: all connected surfaces: countably many approximate tests. 6. Theorem 1.6: the condition is a Borel condition in the space of surfaces.
7. Theorem 1.7: positive measures (folded combs). 8. Theorem 1.8: no criterion by linear functionals for three atoms; no finite part of the systems is enough, already for one atom.
9. Theorem 11.1, Proposition 11.5: several components (almost everywhere open, at most one component with infinitely many ends; the finite systems for components with a connected open part).

**Not claimed:** atoms that are limits of other charges (except one end that is sent to infinity); a bound for N; a Borel condition on the measure itself; components with infinitely many ends each, and the criterion on all components together (Theorem 4(g) of the sheet, proofs in `constructor_B_components.md`); the finite systems of Proposition 11.5 for components whose open part is not connected; the range of c_0c_1/kappa for two atoms with nu(C) = 0 (numerical remark only).

**Not new:** for plane domains of finite connectivity Theorem 1.1 is the "Verschiebungssatz" of Groetzsch (1931), with another proof by Goluzin (1937); Proposition 10.3 is due to Goluzin (1937, 1943); the inequalities (G_N) go back to Grunsky (1939) and Bergman and Schiffer (1951), and the idea of the sufficiency proof in Section 7.4 is that of Bergman and Schiffer. The paper says so in Sections 1.8, 1.9, 10.3 and Remark 7.6.

## New proofs in the paper (they differ from the project texts)
- Section 4.2: every point of the disc is attained: the strip argument (Lemmas 4.3, 4.4), and a Lipschitz map in Proposition 4.6.
- Section 7: one proof of the criterion for all almost everywhere open surfaces, connected open part or not, by the identity Gamma(x,y)(f(x)-f(y))^2 = -f'(x)f'(y). Lemma 7.1 was tested in exact arithmetic (`code/check_generating.py`).
- Section 8.3: the pole of the normalized embedding is at x_0; the constant in (D4) comes from the area theorem.
- Section 9.1: what replaces (P) for the double of a comb: the index is the signed crossing number, for every embedding.
- Lemma 10.1: F = h F_0 with a rational function h. Proposition 11.5: free discs with (6.2) and Runge's theorem.

Each of these proofs was derived by both auditors. The introduction and Section 11 had no second reader before the audits; now they have three (both auditors and constructor A).

## The fixes ("P1.8": audit 1, issue 8; "P2.3": audit 2, issue 3; "L.A1": remark A1 of constructor A; numbers of the changes as in `REVISIONS.md`)
| Issue | Kind | Change | Place in version 1.0 |
|---|---|---|---|
| P1.1; P2.11; L.B1, B2, B9 | minor | 4, 5, 6 | abstract: connected surfaces, compact supports, "in general"; credit |
| P1.2; L.B8, B7 | minor | 7, 8 | Section 1.1: the question quoted literally; measures without atoms in [MPV] |
| L.A1, A2, A3, A4, A5, A7, A8; P1.11; P2.5 | minor (credit) | 11, 22, 25, 45, 46, 54, 55 | Sections 1.2, 1.8, 1.9, 10.3, bibliography: Groetzsch, Goluzin, de Possel |
| P1.12; L.A6 | minor (credit) | 24, 36 | Section 1.8, Remark 7.6: Grunsky, Bergman and Schiffer |
| P1.3; P2.6; L.B3 | cosmetic | 15, 16 | Section 1.4 |
| P1.4; L.B5 | minor | 19 | Section 1.6: components with a connected open part |
| P1.5; L.B10 | minor | 20, 21 | Section 1.7 |
| P1.6; L.B4 | minor | 17, 18 | Theorem 1.8: which end is where; the choice Y = {x_0} in (b) |
| L.B6 | minor (wrong reason) | 23 | Section 1.8: why the disc is filled on open surfaces |
| P2.10 | cosmetic | 13 | Section 1.3 |
| P2.8 | minor | 26 | (F3): the map has to be a function on X |
| P2.7; P1.7 | cosmetic, minor | 27, 28 | (F4), (F8) |
| P2.1 | minor | 30 | end of Section 3.1: images of sets are sets up to null sets (used in Lemmas 4.3, 4.4) |
| P1.8 | minor | 37, 39 | Section 8.3: the number of the sides of a random polygon |
| P1.9; P2.4 | minor | 38 | Section 8.3: the constants C_j in (D1) |
| P2.3 | minor | 40, 41, 42 | proof of Lemma 9.1: (S3) for psi, delta in (S2), the backward end |
| P1.10; P2.9 | minor | 43 | Section 9.1: where (P) was used, and what [I], [II] use |
| P2.2 | cosmetic | 44 | Lemma 10.1: d >= 1 |
| L.C0 to C4; P1.13 | minor, cosmetic | 48 to 51, 53 | Section 11: a sum of solutions; the components; d = 0; the bound for g_A |
| P1.14, P1.15 | cosmetic | 1, 2, 3, 31 | preamble (links to equations with own tags), Section 4.2 |
| P2, optional 1 to 5; P1, optional 1, 3 to 6, 8 | optional | 9, 10, 12, 14, 29, 32 to 36, 47, 52, 56 | Figure 1 (slits computed), Sections 1.2, 1.3, 3.1, 4.2, Remark 4.7, Lemmas 6.2, 7.1, Section 10.3, after Theorem 11.1 |

**Not applied, all optional:** numbers for the numerical remark in Section 4.4 (P1, optional 2); another title (P1, optional 10). Reasons: `REVISIONS.md`.

## Sources
Read in the original: [JN, Section 1.2], [MPV, Section 1], [AH], [BeS, Section 9] (auditor 1); Goluzin 1937, Section 9 and summary (auditor 2) and Sections 7 to 9 (constructor A). [I], [II], [Co] and the sheet N054: all quoted numbers and statements were compared by both auditors. *Not seen in the original:* Groetzsch 1931 and 1932, de Possel 1931 (reviews JFM 57.0402.01, 58.0365.01, 57.0400.04), Grunsky 1939 (review JFM 65.0339.04), Burbea 1985 (review Zbl 0596.30029), [Go2] (its inequality is quoted in [AH, (1.3)] and agrees with (10.4)), [FS], [Sh], [Ne], [ON], [SS] and the books. The bibliographic data were compared with Crossref or zbMATH.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull boxes.

## Older record (version 0.9, shortened)
Complete draft of 30 December 2026, 21:49 PT, 34 pages, written by constructor A from the four project texts; made from 20 parts by a build script (the parts are not needed any more). Constructor B read Sections 2 to 10 before the audits and found no error.
