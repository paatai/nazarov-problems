Curated by Paata Ivanisvili

## Version 4.3 (19:40 PT, 29 December 2026): the abstract says that Problem Q is answered; the paper stays FINAL

In the abstract the sentence "Whether e^{Cab} suffices is open; we give a partial answer." is replaced: the question was open when the paper was written, a companion paper has shown in the meantime that e^{Cab} suffices (`paper/semi-one-sided-sharp`, Theorem C; problem N134), and the reader is referred to the dated note in Section 1.2. The number 4.3 is used in the records only; the paper has no version line.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `6d448794259fbec441dcd4c29e0b8433`, `main.pdf` md5 `1d3811b169377c80fb490c598419a783`, 32 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `bbd33358215966c5f5e20b7c1ec81c56`, `main.pdf` md5 `eca9c17f25c6282fc69c01f2852760af`. The record of that text follows.

## Version 4.2 (18:40 PT, 29 December 2026): Problem Q is answered in a later paper; the paper stays FINAL

Dated notes in Sections 1.2 and 13: Problem Q has an affirmative answer (`paper/semi-one-sided-sharp`, Theorem C; problem N134), and the inequality of Statement (L*) is proved there for all sets F whose measure is close to 1 (Corollary B). New reference [SHARP]. The number 4.2 is used in the records only; the paper has no version line. The sentences "is open" (abstract) and "remains open" (Section 13) describe the state of 22 December 2026.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `bbd33358215966c5f5e20b7c1ec81c56`, `main.pdf` md5 `eca9c17f25c6282fc69c01f2852760af`, 32 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes.
The text before: `main.tex` md5 `60223a18ead7930fb73902ba67ede120`, `main.pdf` md5 `bee043945e21fc240a2ab73454a451b2`. The record of that text follows.

## Version 4.1 (19:35 PT, 22 December 2026): the best constants are known; the paper stays FINAL

Dated notes in Sections 1.2, 4 and 13: the best constants in Theorem A and in Theorem F for q = 1 are both equal to π², and π² itself is admissible (`paper/distributional-uncertainty-tail`, Corollary 4(ii), (iii)). New reference [SOU]. The number 4.1 is used in the records only; the paper has no version line.
No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `60223a18ead7930fb73902ba67ede120`, `main.pdf` md5 `bee043945e21fc240a2ab73454a451b2`, 32 pages.
The text before (commit 807d3bcb): `main.tex` md5 `8fa5288ac0c72b190b266bdc13015100`, `main.pdf` md5 `be77bac7c0ea6652c8f6eeee3a9fc3eb`. The record of that text follows.

# Status — paper/semi-one-sided, version 4

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

- Title: *On the logarithmic factor in Nazarov's semi-one-sided uniqueness theorem*; 32 pages, 29 references. Final version of version 4: 06:28 PT, 22 December 2026.
- Problem N134; the question stays open (partial result). Targets: `semi-one-sided` (versions 1 and 2), `semi-one-sided-2` (version 3), `semi-one-sided-4` (new in version 4).
- Version 3 (final, 24 pages) is in `version_3/` (`main.tex`, `main.pdf`, `STATUS.md` with the records of versions 1 and 2, `REVISIONS.md`). The audits and code of versions 1–3 stay in this folder.
- The draft of version 4 that both auditors read is `main_v4.tex` (31 pages, md5 8851d1101d89e3d1a9410813d02a705a), with `STATUS_v4.md`. All changes since then are in `REVISIONS.md`, section "Version 4, final".

| File | md5 |
|---|---|
| `main.tex` | 8fa5288ac0c72b190b266bdc13015100 |
| `main.pdf` (32 pages) | be77bac7c0ea6652c8f6eeee3a9fc3eb |
| `AUDIT_paper_v4_1.md` (fatal 0, major 0, minor 7) | 1796001d85dc62e62fe49c34e43ed8df |
| `AUDIT_paper_v4_2.md` (fatal 0, major 0, minor 3) | e2df55f2efee5bfc87b5969b2bd67f8c |
| `SECOND_CHECK_optional.md` (O1–O3 of audit 1) | 729eb80c7cd570301e0b0cfba5cd6b90 |
| `version_3/main.tex` | 98609c2c1706de8f09e42bdac34c0dfc |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or
underfull boxes; no auxiliary files left. The md5 of the PDF changes with every build. The disclosure sentence occurs exactly once. No git command that writes was run.

## Fixes of the two paper audits
All ten points are applied (audit 1: points 1–7; audit 2: F1–F3). They concern credits (Pourahmadi, Shapiro, Arutyunyan), one sentence on what is open, notation
(Y_* instead of Y_0; the index k in Step 2 of Theorem I; η in the abstract) and the wording of Remarks 11.3 and 12.1(c). No theorem and no proof was wrong.

The three optional items of audit 1 were checked completely by the author of audit 2 (`SECOND_CHECK_optional.md`, all VALID) and are used:
- **O1:** Remark 12.1(c) now has a self-contained proof and needs no near block; the theorem of Arutyunyan is only mentioned.
- **O2:** for the head {N − ⌊(3/2)^j⌋} the inequality of (L\*) holds for |F| > ¾ (before: |F| > ⅘).
- **O3:** Corollary H.1 is stated for every set of positive measure. It was Proposition 11.6 of the draft.

### Where the merge does not follow an audit word by word
- *Remark 12.1(c).* F2 of audit 2 is built into O1. The condition #B_i ≤ ω(min B_i) is needed, because without it the statement is trivial (one block [1,s], s → ∞).
  In O1 the numbers N_j are chosen after the degrees d_j, so this condition can always be satisfied. The clause "for j ≥ 2" was added.
- *Remark 11.3.* Point 1 of audit 1 and F3 of audit 2 change the same sentence; both are in.
- *Wording that became necessary through the optional items:* "Theorem H gives" for the head {N − 2^j}, after the inserted text of O2; "for large sets
  (Section 11.2)" in Remark 12.1(c); the abstract says that the method, not the bound of Theorem H, gives the uniqueness theorem on the circle.
- *Not used:* `code_audit2_v4/optional_12_1c.diff` (another construction for Remark 12.1(c), with an indicator function; same conclusion as O1, checked only once).

## New in version 4: source and checks
The paper writes η = 1/θ for the ratio of the reports, because θ is the Euler operator z d/dz in the whole paper. Then R(θ) of the reports is the least r with η^r < 1 − η.

| Statement | Source (`targets/semi-one-sided-4/`) | Checks |
|---|---|---|
| Lemma 11.1, Propositions 11.2 and 11.4, **Theorem H** | `constructor_A.md`; condition only for i > r: blind reconstruction | hostile audit, blind reconstruction (another proof), both paper audits |
| Remark 11.3 (Gram determinants, prediction) | second proof: blind reconstruction | both paper audits |
| ⌊(3/2)^j⌋: |F| > ⅘ (Theorem H) and |F| > ¾ (Section 11.2) | writer; audit 1 (O2) | both paper audits; O2: audit 1, second check |
| **Corollary H.1**, every set of positive measure | large sets: Corollary 5; all sets: blind reconstruction, Section 8 | two independent proofs (the other one: Theorem U, `audit_hostile_A.md`, Section 5), both paper audits |
| **Theorem I** | Theorem 4; proof and constants of the blind reconstruction | hostile audit, blind reconstruction, both paper audits |
| Remark 12.1(a), (b) | Section 5 and Proposition 6 | hostile audit, both paper audits |
| Remark 12.1(c) | audit 1 (O1), with F2 of audit 2 | audit 1, second check |

## Literature
*Read (original or full text) by the writer or by one of the auditors:* Douglas–Shapiro–Shields, Section 2.5 and p. 44; Jöricke 1983; Aleksandrov 1998 and 1997;
Abakumov, Theorem 2.1; Zygmund, Theorem 6; Bondon, Theorem 3.1 and Remark 3.1; Kozma–Olevskii, end of § 4 (quotation exact); Olevskii–Ulanovskii, Section 6;
Olevskii's survey (Russian Math. Surveys 40:3, 1985), Section 1, for the theorem of Arutyunyan.
*Only from reviews, abstracts or introductions:* Anderson–Clunie, Nakazi, Pourahmadi–Inoue–Kasahara, Kovrizhkin, Saucedo–Tikhonov; the original of Arutyunyan.

## Checks by computer (evidence only)
`code_v4/check_v4.py` (formulas of the draft; the statement called Proposition 11.6 there is now Corollary H.1), `code_v4/check_head_3_2.py` (Section 11.2, O2),
`code_audit1_v4/`, `code_audit2_v4/`. One sentence of Remark 10.4(d) states the result of a computation: `code/check_remark_10_4d.py`.

## Points that a referee should check first
1. Proposition 11.2, property (c): only the coefficients ψ̂(q) with p_i < q ≤ k_i occur in R_i, so no constant is lost in a step.
2. Theorem I, Step 1 (finite far part, the shift by λ) and Step 2 (one lattice point per interval; k_j ≤ η′k_{j+1} for large k).
3. Section 11.3: saturation of Γ for a fixed set F (Lemma 11.5, Step 1) and the four cases for the index n.
4. Remark 12.1(c): the construction of f and the order of the choices d_j, N_j.

## Not in the paper
- The extension of Corollary H.1 to functions of bounded characteristic (blind reconstruction, Section 8, Remark (3); hostile audit, Section 5, Remark (a)).
  It has nothing to do with the logarithm.
- The optional additions of the audits of version 3 (Privalov spectra; a few violations of (10.1)); see `version_3/STATUS.md`.
