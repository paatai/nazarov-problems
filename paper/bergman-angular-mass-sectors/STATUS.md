Curated by Paata Ivanisvili

# STATUS — paper/bergman-angular-mass-sectors

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

Tuesday 22 December 2026, 00:48 PT.

- Title: "The Marshall–Smith inequality for Bergman functions without univalence". 8 pages, `amsart`.
- Target: `targets/bergman-angular-mass-2` (problem N062, recorded as solved on 22 December 2026; `AUDIT.md` there).
- Results: Theorem 1 (every ε ∈ (0,π), every holomorphic f with f(0) = 0), Theorem 2 (weights and powers, sharp condition p(2−2ε/π) < 2+β; failure already for univalent f), Corollary 3 (the arguments of an extremal dilatation not of the form k|φ|/φ are dense; conjecture of Ortel and Smith). All three passed the hostile audit A and the blind reconstruction A.

| File | md5 |
|---|---|
| `main.tex` | 6847dfda9eefc9e56fadb17aa3338c85 |
| `main.pdf` (8 pages) | 604ace1445c0a9ca22d16995487f1317 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Paper audits
Both audits read draft 1 (`main.tex` c1936a1077a01b877520b88c93a67100). No statement and no proof was changed by the fixes.

| Report | md5 | Verdict |
|---|---|---|
| `AUDIT_paper_1.md` | 0a72d74956767a5325ff9c025841c9c7 | ACCEPT WITH FIXES (fatal 0, major 0, minor 2: m1, m2) |
| `AUDIT_paper_2.md` | ff48aa8dcfe8d276ac429132b212fa53 | ACCEPT WITH FIXES (fatal 0, major 0, minor 8: 1–8) |

**Applied: m1, m2 and 1–8.** Abstract (Hamilton's theorem; class of functions in the weighted inequality); definition of f^κ on the closed disc; Huang's theorem in full; Section 1.3 (the two cases that were known without univalence, and the sentence on novelty); f ≢ 0 in Section 1.4; explicit constants for wide sectors in Section 1.5; who proved which half of Theorem B; credit for the distinction of the two cases in Section 6; four new references.

Points where the text differs from an audit:
1. m1 and fix 3 concern the same sentence. The text of m1 is used, because it contains fix 3 and is more general (all p ≥ 1, β > −1; checked in the paper of 2004, Observación 3.2).
2. Pages of the paper in Contemp. Math. 404: 175–185 (publisher's data; the last page of the paper has the number 185), not 175–186 as in `fixes.diff` of audit 1 and in the paper of 2007.
3. Fix 1 (Krushkal: dilatations of constant modulus) was checked in the source: Reich's survey, Section 2.1, footnote 6. Theorem 1.2 there is the distinction of the two cases (fix 7). Theorem 5 of the paper of 2007 was read in the journal version.

The seven corrections of the hostile audit of the target are contained in the text (credit for part (b), known univalent cases, questions of 2004 and 2009, Krushkal's reference, the bar in k f̄/|f|, notation; Theorem 2(a) is stated for f ∈ A^p_β).

## Optional statements of the two audits (not in the paper)

| Statement | Text | Checks |
|---|---|---|
| Corollary 3, stronger: the essential range of κ contains the circle {\|w\| = ‖κ‖_∞} (on the sheet N062) | `code_audit2/optional_1_essential_range.diff` | two independent proofs (`audit_hostile_A.md`, Section 5; audit 2); both paper auditors recommend it |
| The half-plane inequality of Remark 4.1 holds if and only if (1.2) does | `code_audit2/optional_3_halfplane.diff`, `code_audit1/optional_a.diff` | two independent proofs |
| Theorem 2(a) for functions of infinite norm | `code_audit1/optional_a.diff` | two proofs with the same idea (audit 1; erratum E4 in `constructor_A.md`) |
| Best constant in Theorem 1: δ(ε) ≤ 24ε² for ε ≤ 1/8 | `code_audit2/optional_2_small_sectors.diff` | proof of audit 2, checked line by line for this merge; the order ε² also in `code_audit1/optional_b.diff` |
| Best constant in Theorem 1: at least cε^37, 0 < ε ≤ 1, c > 0 absolute (second proof of Theorem 1) | `code_audit1/optional_b.diff` | proof of audit 1, checked line by line for this merge, no error found; a further independent check is advisable |

## Sources
`constructor_A.md` 98323cd9d5dea122d06702be29531e0d; `constructor_A2.md` 881eda470691f54600fbd6818f74dd96; `audit_hostile_A.md` 77f2232136709439400aa71765d3bb84; `blind_reconstruction_A.md` 435de9d77d2e1f5eb9f029ea15719d59.

## Deviations from the two verified proofs (all checked by both paper auditors)
1. **Section 3 (mass near the circle).** The structure is that of the blind reconstruction (local inequality for functions that nearly omit the sector, then an average over all points and scales). The average is done in the half-plane with the affine maps w ↦ x+yw, where it is an exact change of variables (Lemma 3.1). It replaces Lemmas 1 and 2 of the blind reconstruction and the count of bad boxes in the constructor's report.
2. **Lemma 2.2** compares means over a circle |z| = r with |G(0)|, not integrals over an annulus. The proof (normal families) is the same.
3. **Lemma 2.1** is proved with the Schwarz formula and Minkowski's inequality (the independent proof given in audit A), for all q at once, instead of Kolmogorov's inequality or subordination.
4. **Section 5** is the constructor's proof of part (b), in polar coordinates at the point 1/r.
5. **Section 6, Case 1** uses Fatou's lemma as in the blind reconstruction.
6. **Remark 4.1** (inequality in a half-plane; the function −(1−iw)^{−α} for q > 2+β) is not in the reports of the target.

## Literature not opened
The papers of Krushkal (1969), Reich–Strebel (1974) and Huang (1993), and the paper in Contemp. Math. 404; they are cited after Marshall–Smith, Reich's survey, Huang (1994) and Castillo–Ramos Fernández (2007). Hamilton's Theorem 1 was read by audit 2.
