Curated by Paata Ivanisvili

**30 December 2026, 06:16 PT: a note after the proof of Theorem 5.3; the paper stays FINAL.** It is enough that the sections by initial intervals are uniformly large, even for infinitely many of them only: Theorem 4(a) of `paper/coefficient-problem-finite-subsystems` (draft, two paper audits running; problem N142, `targets/finite-subsystems-3/AUDIT.md`). One reference added. No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 47defef19d37bfaf86998216fc32fc56 (before: 0a53a1ed89705ba7784e039bd3d14de2), `main.pdf` 13 pages.

## Dated note (30 December 2026, 01:20 PT); the paper stays FINAL

New: a dated note at the end of Section 7 and two entries of the bibliography. The question on finite subsystems can be omitted in the equivalence of Theorem 1.5(a) (`paper/coefficient-problem-reduction`, Theorem 2), and L(K) ≤ C d(K)⁻⁶ ln(em) (`paper/coefficient-problem-martingales`, Corollary 4). Both statements passed a hostile audit and a blind reconstruction; both papers are final (version 1.1 each). **The new sentences were not read by the paper auditors.** No theorem, proof or number of a statement changed. Exact text: `REVISIONS.md`.
13 pages. `main.tex` md5 `0a53a1ed89705ba7784e039bd3d14de2`, `main.pdf` md5 `b39cee7e6a3d233676e7875d175da26f`; no errors, no undefined references, no overfull boxes. Before this note: `5341fdf615ea214489b2efb49e10a5d2`, `c5cfd98a481fad661d50a210f4224116`; the record of that version follows.

## Version 1.1 (04:18 PT, 22 December 2026): U(𝕋) is large; further positive cases; the paper stays FINAL

The last sentence of Section 1.1 said only that the question on U(𝕋) was left open by Nazarov; it now gives the answer. New: a dated note at the end of Section 7 with further positive cases of Questions 1.2 and 1.3; in general the three questions are still open, and the note says so. New: the version line and one entry of the bibliography ([CP]).
No theorem, proof or number of a statement changed. The author line is unchanged, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Acknowledgments: standard acknowledgment sentence.
13 pages. `main.tex` md5 `5341fdf615ea214489b2efb49e10a5d2`, `main.pdf` md5 `c5cfd98a481fad661d50a210f4224116`. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The version before: `main.tex` md5 `d51fde1a2981cac50511f04126dbdc5f`, `main.pdf` md5 `ca04f0f18074ad8188f29d0ecc47c6a4`; its record follows.

# Status — paper/large-spaces

- Target: large-spaces (P014-Q3, P014-Q4; problems N141, N142). Nazarov's duality conjecture and his finite-subsystem question
  from *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287; quoted verbatim from the
  English draft `data/pdf/arch_coe.tex` (identical to the archived copy of 22 March 2023 cited in the paper): conjecture in
  Part 1, lines 70–100 (the passage from the middle of line 86 to the end of line 96 omitted and summarized); finite-subsystem
  question in Part 3, lines 622–637; definition of
  "large" in Part 1, lines 48–53. **Both questions remain open**; the paper says so in the abstract, in §1.3 and in §7.
- Paper: `main.tex` / `main.pdf`, **13 pp.**, "On two questions of Nazarov about large spaces in the coefficient problem",
  author line "Curated by Paata Ivanisvili" (amsart, `\NoCaseChange`); PDF Author "Curated by Paata Ivanisvili", Creator and
  Producer empty. Three pdflatex passes, with no warnings, no undefined references and no over- or underfull boxes; auxiliary
  files removed with `latexmk -c`. The only mention of companies or software agents is the required last line before the
  bibliography.
- Written from `targets/large-spaces/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`,
  `blind_reconstruction.md`). All fixes F1–F8 of `audit_hostile.md` and all precisions of `blind_reconstruction.md` are applied
  (see the last column). The wrong assessment of Nazarov's example (constructor_A §6.4) is not repeated; Theorem 1.6(b) states
  the correct facts.

## Contents and status of the results
Numbering as in the compiled paper. Questions 1.2, 1.3, 1.4 are the target's Q3 (Banach reading), Q4 and FD-Q3.

| Item | Statement | Status |
|---|---|---|
| Def. 1.1, Questions 1.2–1.4 | C-large, (D_c) with ‖f‖ = 1 (attained form), finitely C-large; Q1.2 for Banach X and orthonormal systems; Q1.3 with I infinite; Q1.4: L(K) ≤ φ(d(K)) for compact convex symmetric K ⊂ B_2^m | as locked in `NOTE.md`; Banach reading justified from the source (lines 37–39, 148–150, 630–631) and by Prop. 3.7 |
| Lemma 2.1, Cor. 2.2 | large ⟹ C-large (Nazarov, Part 1, lines 58–68; series started at k = 1); C-large ⟹ (D_{1/C}) | KNOWN, credited to Nazarov |
| Remark 2.3 | sign form of (D); s_K ≥ c lies between (D_c) and (D_{c′}), c′ < c | elementary (F1) |
| Lemma 2.4, Remark 2.5 | realization on an orthonormal system; Bessel → orthonormal via the quotient norm of Φ(X); same answers for both | standard (F2) |
| Lemma 3.1 | (D) ⟺ c·a dominated by convex combinations of \|v\|, v ∈ K; exact in finite dimensions (Carathéodory), up to ℓ²-closure for infinite I | known in substance (Nazarov, lines 79–82) (F8) |
| Lemma 3.2 | φ*(c) = sup{L(K) : d(K) ≥ c} is nonincreasing, ≥ 1/c; Q1.4 ⟺ φ* finite | elementary (F3) |
| Lemmas 3.3–3.4, Props. 3.5–3.6, Thm. 1.5 | finitely C-large ⟹ (D_c) for all c < 1/C; φ*(c) < ∞ and (D_c) ⟹ finitely C-large for all C > φ*(c); gluing of finite blocks (reflexive, L²-closed ball, ℓ²-sum); **Q1.2 ⟺ Q1.3 ∧ Q1.4**; a Q1.3 counterexample is a Q1.2 counterexample; Q1.4 ⟺ Q1.2 for L²-closed balls | NEW as far as we can tell (elementary); verified (`AUDIT.md`, `audit_hostile.md`, F4, F5) |
| Prop. 3.7 | Q1.2 and Q1.3 fail for incomplete normed X (span of an infinite orthonormal system) | NEW as far as we can tell, trivial |
| Remark 3.8 | one scale of the de Leeuw–Kahane–Katznelson decomposition (‖h‖₂ ≤ Δ₀ < 1, ‖g‖ ≤ A₀) gives (D_c), c = (1 − Δ₀)/A₀ | elementary; written for the paper |
| Thm. 1.6 (§4) | (a) unconditional: L = 1/d = 1/inradius; (b) ellipsoids: L ≤ d^{-2}; two-dimensional example with d = (2/m)^{1/2} exactly and L ≥ (2√2/π)d^{-2} (at the flat vector, λ_a d² = √2/(m sin(π/2m)) exactly, decreasing to 2√2/π); (c) images of L^p-balls, 2 ≤ p ≤ ∞: L ≤ (3π/2)^{1−2/p}d^{-2} ≤ 5d^{-2} | (a) folklore; (b), (c) consequences of Nazarov's theorem, credited; the example is Nazarov's Remark 1 (Part 2, lines 335–370) (F7) |
| (4.3) and the remark after Thm. 1.6(c) | φ*(c) ≥ (√2/π)c^{-2}; for L^p, (D) ⟺ inf‖ψ_j‖_q > 0 (cotype 2 of L^q) | elementary |
| Prop. 5.1 | finitely C-large ⟺ cl K large (constants C, C′ > C); K closed (L²-closed ball, ℓ²-sum of finite blocks) ⟹ C-large; C(T) example | standard weak compactness (compare Ball's Handbook survey §3.2) (F5) |
| Prop. 5.2 | solid coefficient body ("lattice norm") ⟹ C′-large for all C′ > C, and every ℓ² sequence is a coefficient sequence | folklore; proof via the quotient norm |
| Thm. 5.3 | sections principle: uniformly M-large sections of cl K by **all** finite intervals ⟹ M′-large for every M′ > M | NEW as far as we can tell; constant improved from 8M (constructor_A Thm. 5.1) to (1+ε)(1+5ε)M by an adaptive target a + \|c^k\|; this proof is new in the paper and should be checked by the paper audits (F6: cut points renamed N_k) |
| Cor. 5.4 | coordinate projections with P_N(cl K) ⊂ M₁ cl K ⟹ C′-large for every C′ > 2M₁C | NEW as far as we can tell (constant improved from 16M₁C) |
| Prop. 6.1, Remark 6.2 | if Q1.4 has a positive answer, every Banach space of cotype 2 has the property asked about by K. Ball (Handbook survey, 2001, §3.4, quoted verbatim); the cotype-2 case is a special case of Q1.2 for L²-closed balls | NEW as far as we can tell; written for the paper, not covered by the target audits |
| §7 | Q1.2, Q1.3, Q1.4 open; φ*(c) < ∞ for some c < 1 unknown (φ*(1) = 1 trivially); initial-interval version of Thm. 5.3 unknown | — |

## References
Seven items, bibliographic data checked against the sources (kept in `/tmp`, not in the repository): [Ba1] Ball, Invent. Math.
104 (1991); [Ba2] Ball, Handbook of the Geometry of Banach Spaces I (2001), 161–194, quoted from the author's posted version
(archived copy of 15 October 2008; the archived file is byte-identical to the copy read); [Bg] Bang, Proc. AMS 2 (1951);
[dLKK] C. R. Acad. Sci. Paris Sér. A-B 285 (1977); [Ki] Kislyakov, Ann. Inst. Fourier 38 (1988) (definition of massive sets
checked); [Na] Nazarov, Algebra i Analiz 9 (1997) / St. Petersburg Math. J. 9 (1998), locations by part and line number of
`coe.tex`, no page numbers (printed translation not compared); [Ve] Verreault, Bull. Lond. Math. Soc. 58 (2026), no. 1, e70230,
DOI 10.1112/blms.70230 (volume, issue and article number checked on Crossref), arXiv:2203.05540 (§5.3 discusses Nazarov's
theorem, not the two questions). [LP] Lust-Piquard, J. Funct. Anal. 149 (1997), 352–376, DOI 10.1006/jfan.1997.3111 (Nazarov's reference [4]): read by the
literature re-check of 2026-12-20 (`catalog/recheck/F.md`) and cited since then: last section, Example (c), Proposition 15, question (ii)
of "The general coefficient problem" and the Observation. It partly anticipates the framework (condition (D) as ℓ² ⊂ E₀(X); the per-space
form of the finite-dimensional question; the unconditional case up to constants), not the reduction theorem, the construction or Prop. 1.8.

## Status
**FINAL** (passed two independent paper audits; both re-reviews PASS on main.tex md5 67e6abac…, main.pdf md5 25ac8d82…).
Credit correction of 2026-12-20 (no mathematical change, not re-audited): [LP] cited and positioned in the paragraph on novelty after
Proposition 1.8's statement; acknowledgment replaced by the Grok Build sentence. Now main.tex md5 d51fde1a…, main.pdf md5 ca04f0f1… (13 pp.).

## Audits
- 2026-12-06 16:49 PT: paper audit 1 (bc-bd907f0f…) and paper audit 2 (bc-a43cc06f…) launched; both asked to check the (1+ε)M sections proof (derived independently by the blind
  reconstruction, now proved in the paper) and the Ball cotype-2 link.
- 2026-12-06 16:57 PT: paper audit 1 finished (`AUDIT_paper_1.md`): **PASS WITH MINOR REVISIONS**. Every claim correct; the (1+ε)M sections proof
  and the Ball link check out; quotations verbatim; build and metadata correct. Required: R1 — in the proof of Prop. 5.1(b), add the δ-perturbation and
  weak-compactness step that gives domination on J from C-largeness (the statement is true); R2 — the quotation note should say 'omitting the end of
  line 86 and lines 87–96'; R3 — say 'L(K)d(K) ≥ 1 when d(K) > 0'. Revisions wait for paper audit 2.
- 2026-12-06 16:58 PT: paper audit 2 finished (`AUDIT_paper_2.md`): **PASS WITH MINOR REVISIONS**. No mathematical error: the reduction, the gluing
  construction, the (1+ε)(1+5ε)M sections principle and the Ball cotype-2 link re-derived from the definitions; numerics (m = 2, 3, 4) agree with Theorem 1.6.
  One required change: the conjecture quotation includes the start of line 86, so the locator 'omitting lines 86–96' must be reworded (main.tex l. 64, 75);
  same point as audit 1's R2.
- 2026-12-06 17:12 PT: revisions applied (`REVISIONS.md`): audit 1 R1–R3 and audit 2 required change 1 (locator checked word by word against a fresh copy of
  the archived `coe.tex`); optional O1 (DOI, checked on Crossref), O3, O4, O5 and audit 2 optional 1–4 (including the exact flat-vector value, with proof)
  applied, O2 declined; `main.tex` 528 lines (md5 67e6abac…), `main.pdf` 13 pp. (md5 25ac8d82…), clean three-pass build.
- 2026-12-06 17:14 PT: re-reviews requested from both paper auditors (audit 1 also re-derives the new flat-vector value blind before reading its proof).
- 2026-12-06 17:16 PT: paper audit 2 re-review **PASS** (main.tex md5 67e6abac…, main.pdf md5 25ac8d82…): locator matches a fresh coe.tex; audit 1's R1 proof correct, R3 applied; the flat-vector value and the limit 2√2/π checked line by line and numerically; [Ve] matches Crossref; clean rebuild, PDF current. Its optional §7 wording nit ('adding to v' → 'combining v with') is not applied, so the audited version stays final. Paper audit 1 re-review pending.
- 2026-12-06 17:18 PT: paper audit 1 re-review **PASS** (same version): R1–R3 applied correctly, locator matches a fresh coe.tex, no new errors, [Ve] DOI confirmed on Crossref; its blind derivation and numerics give λ_a = 1/(√2 sin(π/2m)) for the flat vector, matching the new proof; clean 3-pass rebuild identical to the committed PDF. Status: **FINAL** (passed two independent paper audits).
- 2026-12-20 20:27 PT: credit correction after the literature re-check (batch F): Lust-Piquard (JFA 1997) cited and positioned; acknowledgment now "The proofs in this paper were generated using Grok Bot using Grok Build." No statement or proof changed; clean 3-pass build (no warnings, no boxes, no '??'), 13 pp.
