Curated by Paata Ivanisvili

# STATUS — paper/bergman-angular-mass-sectors

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

## Version 1.3 (15:25 PT, 29 December 2026): dead links marked; the paper stays FINAL

The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The references to it now say so; commit and date are kept. Nothing else changed. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `c4f7efb161de9f3452ce6b7686f6c7b3`, `main.pdf` md5 `12938d92b1bb0c68a526f71712959650`, 10 pages (before: 9). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `a2c01203c7746c6d4a5d628254daf1bd`, `main.pdf` md5 `adc3799cb55f5da5ef9002668ea0fc10`; the md5 sums and page numbers further below belong to it or to older versions.

## Record of the text before

**Version 1.2**, Tuesday 22 December 2026, 17:03 PT (version 1.1: 02:04 PT; version 1: 00:48 PT). Changes: `REVISIONS.md`.

**Version 1.2 gives the credit for an earlier proof.** Theorem 1 (for integrable f), Theorem 2 and the conjecture of Ortel and Smith were first proved by A. Vázquez Velasco, in two public texts of 18 December 2026 (https://github.com/aadrianvv/kiwi-math-slopdrop, commits 28440f42b0 and c87e2f54e3; not refereed; read completely by two readers of this project: `catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`). Ours remain: the statement of Corollary 3 on the essential range, Remarks 4.1, 4.2 and 5.1, and the proof. Changed: abstract, Sections 1.1–1.3, two references. No statement, no proof and no number of a statement or formula changed. The new sentences were not read by the paper auditors.

- Title: "The Marshall–Smith inequality for Bergman functions without univalence". 9 pages, `amsart`.
- Target: `targets/bergman-angular-mass-2` (problem N062, recorded as solved on 22 December 2026, 00:19 PT; since 17:03 PT recorded as solved in the literature; `AUDIT.md` there).
- Results: Theorem 1 (every ε ∈ (0,π), every holomorphic f with f(0) = 0), Theorem 2 (weights and powers, sharp condition p(2−2ε/π) < 2+β; failure already for univalent f), Corollary 3 (the essential range of an extremal dilatation κ not of the form k|φ|/φ contains the circle {|w| = ‖κ‖_∞}; so the arguments of κ are dense, which is the conjecture of Ortel and Smith). Theorems 1 and 2 and Corollary 3 for the arguments passed the hostile audit A and the blind reconstruction A; for the stronger form and the other additions of version 1.1 see below.

| File | md5 |
|---|---|
| `main.tex` | a2c01203c7746c6d4a5d628254daf1bd |
| `main.pdf` (9 pages) | adc3799cb55f5da5ef9002668ea0fc10 |

Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, four runs in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.

## Paper audits
Both audits read draft 1 (`main.tex` c1936a1077a01b877520b88c93a67100). No statement and no proof was changed by the fixes (version 1).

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

## Additions in version 1.1: who proved and who checked them
The coordinator approved them on 22 December 2026. "Merge" means the reading at the merge of the two audits, by the same reader as the hostile audit of the target and the recording of N062. The assembled file was read once more from beginning to end in this role before it was installed.

| Addition | Place | Proved by | Checked by |
|---|---|---|---|
| The essential range of κ contains the circle {\|w\| = ‖κ‖_∞} (before: the arguments are dense) | abstract, Corollary 3, Proposition 6.1 | twice, independently: hostile audit of the target (`audit_hostile_A.md`, Section 5) and paper audit 2 (`code_audit2/optional_1_essential_range.diff`; this text is used) | paper audit 1 (the proof on the sheet N062; `AUDIT_paper_1.md`, Section 6); merge |
| The inequality in the half-plane holds if and only if (1.2) does (before: the case q = 2+β was left out) | Remark 4.1 | twice, independently: paper audit 2 (`code_audit2/optional_3_halfplane.diff`; this text is used) and paper audit 1 (`code_audit1/optional_a.diff`, A2) | merge, line by line; the formula for the masses also numerically for three triples (p, β, a) |
| Theorem 2(a) for functions of infinite norm | Section 1.2, Remark 4.2 | paper audit 1 (`code_audit1/optional_a.diff`, A1; this text is used); before that, with the same idea, in the hostile audit of the target (`audit_hostile_A.md`, fix 4; erratum E4 in `constructor_A.md`) | merge, line by line; the bound for the mean of the weights also numerically for β = −1/2 and −9/10 |
| δ(ε) ≤ 24ε² for ε ≤ 1/8, even for univalent functions | Section 1.5, Remark 5.1 | paper audit 2 (`code_audit2/optional_2_small_sectors.diff`); the order ε² independently in paper audit 1 (`code_audit1/optional_b.diff`, upper bound) | merge, line by line, twice; numerically the quotient is about 0.3ε² for ε = 1/8, 0.05, 0.02, 0.01 |

The numerical tests are evidence only; the paper does not use them.

**Unchecked and not in the paper:** the lower bound δ(ε) ≥ cε^37, 0 < ε ≤ 1 (`code_audit1/optional_b.diff`, paper audit 1; no independent check apart from one reading at the merge, none planned).

## Sources
`constructor_A.md` 98323cd9d5dea122d06702be29531e0d; `constructor_A2.md` 881eda470691f54600fbd6818f74dd96; `audit_hostile_A.md` 77f2232136709439400aa71765d3bb84; `blind_reconstruction_A.md` 435de9d77d2e1f5eb9f029ea15719d59.

## Deviations from the two verified proofs (all checked by both paper auditors; for the converse in Remark 4.1 see the table above)
1. **Section 3 (mass near the circle).** The structure is that of the blind reconstruction (local inequality for functions that nearly omit the sector, then an average over all points and scales). The average is done in the half-plane with the affine maps w ↦ x+yw, where it is an exact change of variables (Lemma 3.1). It replaces Lemmas 1 and 2 of the blind reconstruction and the count of bad boxes in the constructor's report.
2. **Lemma 2.2** compares means over a circle |z| = r with |G(0)|, not integrals over an annulus. The proof (normal families) is the same.
3. **Lemma 2.1** is proved with the Schwarz formula and Minkowski's inequality (the independent proof given in audit A), for all q at once, instead of Kolmogorov's inequality or subordination.
4. **Section 5** is the constructor's proof of part (b), in polar coordinates at the point 1/r.
5. **Section 6, Case 1** uses Fatou's lemma as in the blind reconstruction.
6. **Remark 4.1** (inequality in a half-plane; the functions −(1−iw)^{−a}, a ↓ α, for q ≥ 2+β) is not in the reports of the target.

## Literature not opened
The papers of Krushkal (1969), Reich–Strebel (1974) and Huang (1993), and the paper in Contemp. Math. 404; they are cited after Marshall–Smith, Reich's survey, Huang (1994) and Castillo–Ramos Fernández (2007). Hamilton's Theorem 1 was read by audit 2.
