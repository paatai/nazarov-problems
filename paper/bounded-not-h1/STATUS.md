Curated by Paata Ivanisvili

# STATUS: paper/bounded-not-h1

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Final version of 21 December 2026, 23:41 PT.

- Title: "Bounded solutions of a degenerate evolution equation outside the H^1 stable manifold". 17 pages, `amsart`, 30 references.
- Target: `targets/bounded-not-h1` (problem N180; question of Nazarov and Zumbrun, Kinet. Relat. Models 15 (2022), Section 5). The target passed its hostile audit and its blind reconstruction (`AUDIT.md`, verdict of 21 December 2026, 21:16 PT).

| file | md5 |
|---|---|
| `main.tex` (812 lines) | fc4135f175760ace707a0926a8e8c778 |
| `main.pdf` (17 pages) | e6c84fcb0066b5f88b668f9563c7f3cf |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. The paper does not rely on any computation. No git write command was run.

## Paper audits

| file | verdict | md5 |
|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 13 minor: m1-m13) | 36506eaab5d9f7c3b018b0f7518b5ae8 |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 10 minor: M1-M10) | 19db1f076836993d81e4cb269cff4807 |
| `check_optional_kappa.md` | second check of Proposition 6.1 (m13), by the author of audit 2: VALID, corrections K1-K6 | ac246ab116990174a146389efd1471ee |

Both audits refer to draft 1 (`main.tex` f548eafaf37e4c92fe45e9a8d1295595). Both derived every statement and every proof of draft 1 again and found no error, also in the parts that had been checked only once before.

Applied: m1-m13, M1-M10 and K1-K6. No theorem and no proof of draft 1 was changed. In short:

- Credits: abstract kinetic equations (Beals; Greenberg, van der Mee, Protopopescu); the operator S and the parameter kappa(x) (Pogan-Zumbrun); trace spaces (Di Blasio, Theorem 30); critical spaces (Prüss, Simonett, Wilke); centre manifolds (Mielke 1988; Pogan-Zumbrun 2018); the dispute between Zumbrun and Liu-Yu; fractional regularity for the linearized Boltzmann equation (Chen, Chuang, Hsia, Su). Eight new references.
- Wording: the Boltzmann equation has the form (1.1) only after a reduction near an equilibrium with nonzero characteristic speeds; its Hilbert space is named; injectivity of A in Pogan-Zumbrun; null sets in Lemma 4.1; B = 0; graph norm.

**Statements that are new since draft 1**

- **Proposition 6.1** (s_0 = 1/2 is in general impossible, for every value of ‖DG(0)‖ in (0,1)). Found and proved in audit 1. Checks: audit 2 (VALID), and the writer, line by line and before reading the second check. Audit 2 had found the same statement independently, with a different proof (`code_audit2/addendum_s0.md`, Proposition B). Own numerical test of the writer (exact solutions of truncated systems, closed formulas for the H^s norm; m = 0.99, q = 200): for r = 0.9 exactly two singular values of kappa decay, by the factor 0.812-0.816 per place (predicted z_0/r = 0.813); for r = 0.5 none does.
- **Remark 8.3 (c)** (the obstruction of Theorem 4 (b) occurs already for linear equations with arbitrarily small ‖L‖). Found in audit 2 (M6). Checked by the writer, line by line: Steps 2 to 5 of Section 8.4 with E_0 replaced by 1. It is a remark; no theorem uses it.

**Where the text differs from the wording of the audits** (no difference in content)

- One text for both audits: m1/M9, m5/M10d, m7b/M4, m8/M7, m9/M3, m10b/M8.
- The sentences on ill-posed equations are now a paragraph of their own ("Ill-posed equations") in Section 1.6.
- M5b is shorter, and "The same reduction applies" became "The reduction to a parabolic equation also applies".
- The last sentence of M6 is more precise: "there are operators L with arbitrarily small norm such that ...".
- Proof of Proposition 6.1: one sentence on the new meaning of some letters and on the complexification, and the words "and they are simple".
- Section 8, first line: "unless stated otherwise". Order of three references.

**Not included:** Proposition A of `code_audit2/addendum_s0.md` (s_0 = 1/2 is allowed for every G if the negative spectrum of A does not accumulate at 0). It is a new result that the merge was not asked to add. The writer read its proof and found it correct. With it, the condition on s in Theorem 3 would divide the operators A in the same way as Theorem 4.

## Sources

| name below | file | md5 |
|---|---|---|
| C | `targets/bounded-not-h1/constructor_A.md` | 0701c17e42739d67c46c524f852d80b6 (audited version 21235cf4efe2132f431a23182a8852a2; since then only errata were added) |
| C2 | `targets/bounded-not-h1/constructor_A2.md` | c58908897e488317fefcdf3f217928ff (audited version 5effa470f14d8eee198656310fed2c15; since then only errata were added) |
| H | `targets/bounded-not-h1/audit_hostile_A.md` | b03cfb2384d4547793b1f9f6598c2a98 |
| B | `targets/bounded-not-h1/blind_reconstruction_A.md` | be1db32532848c2f501961faab00d14d |
| | `targets/bounded-not-h1/AUDIT.md` | bb0bf140df8018be51f154eb8e830b3c |

| paper | source |
|---|---|
| Theorem 1 | C 8, B 3; the rate c < (1-‖DG(0)‖)/‖A‖: B 9.1 |
| Theorem 2, Corollary 1.1 | C 6, B 4; without smallness: H 3.5 |
| Proposition 1.2, Remark 7.1 | H 3.1 |
| Theorem 3 | C 9, 10.1, 10.2, B 5, B 9 (items 3, 4) |
| (6.2) | C 10.3 |
| Proposition 6.1 | audit 1 of this paper, Section 6; second check in `check_optional_kappa.md` |
| Theorem 4 (a), uniqueness for a given trace | C2, Theorem A, Corollary, Lemma 1 |
| Theorem 4 (b) | C2, Theorem B; existence of such data for one operator also in B 6 (item 7) |
| Remark 8.2 | H 2.3, Observation T (i) |
| Remark 8.3 | (a) H 3.4; (b) C2 4.5 (b); (c) audit 2 of this paper, M6 |
| Corollary 1.3, Lemma 9.1 | C 11, B 6 (item 8); it rests on (H1)-(H5) of Pogan-Zumbrun, which their paper asserts for hard spheres |

## Proofs that are not in the reports of the target in this form

All of them were checked by both paper audits.

1. **Lemma 2.1** (fractional Hardy inequality with the constant (1-s)/(s-1/2)^2): dilation and Minkowski's inequality.
2. **Lemma 3.2 and Section 6.1:** the norm |f|_s is the Gagliardo seminorm of f - f(0), extended by 0. This replaces the interpolation argument of C.
3. **Theorem 1 is deduced from Theorem 3.** The open mapping argument of C and the weighted spaces of B are not needed.
4. **Section 8.3, second case:** contraction in L^2 for a truncated nonlinearity and a kernel estimate, instead of the weighted Hölder spaces of C2. Norm continuity at t = 0 is not claimed.

Left out: Theorem C of C2 (another function space; its parameter is not the trace), the change of variables of C (Theorem 3⁺), numerics.

## Fixes of the hostile audit of the target

F1, F2: Corollary 1.1 (b), Proposition 1.2. F3: text after Corollary 1.3. F4: Section 10. F5: Section 1.6. F6: done on the sheet and in `paper/nonsmooth-decay`, revision 2.3. F7: Section 1.7. F8: Theorem 2, Corollary 1.1, Remark 8.2. G1: Remark 8.3 (a). G2: Theorem 4 (b) and the end of Section 1.4.

## Bibliography

30 entries. The printed data of all entries except the companion preprint ([14], `paper/nonsmooth-decay` in this repository) were compared on 21 December 2026 with Crossref and the arXiv pages. Exceptions: Golse 2008 (HAL record), the last page of Nazarov-Zumbrun (page of the journal), the series volume of Greenberg-van der Mee-Protopopescu (reference list of another paper).

- Read at the place cited: Nazarov-Zumbrun; Pogan-Zumbrun 2018 (Section 1.3) and 2019 (both); Zumbrun 2017 and the reply of Liu and Yu (complete); Métivier-Zumbrun (Sections 3 and 4, for the space); Di Blasio (Theorem 30, scanned text); Prüss-Simonett-Wilke (Sections 2.1 and 2.3); Chen-Chuang-Hsia-Su (Theorem 1.8); Kawagoe (version 3, Theorem 1.1); Chen-Hsia-Kawagoe-Su (Lemma 1.10); H. Chen (Theorems 1 and 2); Bernhoff-Golse (Theorem 2.1); Frank-Seiringer (Theorem 1.1); Shatah-Zeng (introduction).
- Read in part during the literature search: Golse, Ukai-Yang-Yu (announcement with the same title), ElBialy, Cheng-de la Llave, Arendt-Duelli.
- Known only from an abstract, a review, a table of contents or other papers: Beals and Greenberg-van der Mee-Protopopescu (through Karabash, arXiv:0708.2510, and two dissertations of 1985 and 1986, which describe the extension space and the regularity condition); Mielke 1987 and 1988; Da Prato-Lunardi; Lunardi's book; Petzeltová-Staffans; Liu-Yu 2013.

## Possible follow-up outside this folder

The note in the last section of `paper/nonsmooth-decay/main.tex` says "The proof will be given elsewhere"; it could now cite this paper. *(Done on 22 December 2026, 19:35 PT: revision 2.4 of that paper.)*
