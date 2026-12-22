Curated by Paata Ivanisvili

# AUDIT — target `quasiperiodic-halos` (N223; third run; 21–22 December 2026, PT)

**Question.** Nazarov's conjecture (E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2): L_N(W) ≥ c(W) ln^nN for every bounded W ⊂ ℝ^n that contains a ball. By item (i) of the sheet N223 the planar case is equivalent to a lattice statement: ‖R‖ ≥ c(C) ln²N whenever Q_N ⊂ R ⊂ [−CN,CN]².

## Verdict (21 December 2026, 23:35 PT): VERIFIED — the planar lattice statement holds for quasi-periodic halos with a Lipschitz profile and a Diophantine frequency
**Theorem.** Let F: ℝ² → [0,1] be Lipschitz with compact support, F = 1 on a disc, and θ ∈ ℝ² with dist(lθ,ℤ²) ≥ c_0l^{−s} for all l ≥ 1. Then R_N = {k ∈ ℤ² : {k·θ} < F(k/N)} satisfies ‖R_N‖ ≥ c (log N)² for N ≥ N_0.
Both checks have passed, with two different proofs. N223 stays **partial**, literature status STILL OPEN: no fixed set W is settled.

## Verdict (22 December 2026, 02:05 PT): VERIFIED — the conjecture for almost every superlevel set, in every dimension
**Theorem L.** Let n ≥ 1, F: ℝ^n → [0,∞) Hölder continuous with exponent a ∈ (0,1] and compact support, F ≢ 0, W_u = {F > u}. For almost every u ∈ (0, max F) there is N_0(F,u) with ‖ℤ^n∩(NW_u+y)‖ ≥ c(n,a) (log N)^n for all real N ≥ N_0 and all y ∈ ℝ^n. For all u outside a set of Hausdorff dimension 0 the same holds with a constant that may depend on F and u.
Both checks have passed, with two proofs (`lead_level_sets.md`, checked line by line in the audit; own proof in the blind reconstruction). N223 stays **partial**, literature status STILL OPEN: almost every member of each family {F > u} is settled, but no given set (N_0 depends on u). Item (vii) of the sheet, with proof.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 2ec452046a035422d101fe1449aaec2f (audited); f54605e171376589f94afed3725efc01 (now) | since the audit only the last section, "Errata after the audit", was added |
| `constructor_A2.md` | 0c4a9152e325d7f8a5097cf86984ce5d | clarification of (A3) for sequences on ℤ |
| `audit_hostile_A.md` | 3038fa8f3ecb98c5f35b9f448a77238e | hostile audit |
| `blind_statements_A.md` | b2f5ada48ef564b9803665ce50a4ef94 | statement given to the blind reconstruction |
| `blind_reconstruction_A.md` | 1809278c889739025a0eebcb27bdb23e | blind reconstruction, level 1 |
| `lead_level_sets.md` | a93b0c95fa08109b9019b1dd3ff103a6 | Theorem L with proof (constructor's text) |
| `audit_hostile_B.md` | 2fca1e19cbf4d4d2ce243c60931c4795 | hostile audit of Theorem L |
| `blind_statements_B.md` | 227e5bde7d9961e41e79989f56e57cf4 | statement given to the blind reconstruction B |
| `blind_reconstruction_B.md` | fbc5d194048e43224f8e9851861b1df4 | blind reconstruction B, level 1 |
| `constructor_B.md` | 728a1c82ab97eb65684ccd790780d320 | **not checked**: Theorems A–F; see "Constructor B" |
| `blind_statements_C.md` | cd0aae61abd9708a49feb07c19840c91 | statements of Theorems A–F for a blind reconstruction, level 1 |
| `blind_hints_C.md` | aef4ba2dac82947d8a8d707babea1874 | hints, level 2 |

`code_audit_A/`, `code_record/`, `code_audit_B/`, `code_blind_B/`: numerical tests, not used in any proof.

## Checks
- **Hostile audit A** (22:56–23:34 PT). Theorem 1, Lemmas 1–3, 5, Proposition 4 and the remark for ℤ^n VALID; no error in a proof. Fixes F1–F6 concern credits, scope and wording. F1: the cut-off and the linear perturbation in Proposition 4 are not new; they are in P. Ohrysko's proof of Kahane's conjecture (arXiv:2610.14981).
- **Blind reconstruction A** (level 1, from the statement only; proof written down 23:03, finished 23:19 PT). VALID, own complete proof, no correction. The proof is different and simpler: a primitive w ∈ ℤ² of length about N^{1−κ} with w·θ close to an integer; the inequality of McGehee, Pigno and Smith across the lines parallel to w and then on each line; few lines contain few points of R_N, by equidistribution. It needs only integer frequencies, and c depends only on s.
- **Third reading** (23:35–23:44 PT) by the recorder, who is the author of the hostile audit and opened the blind report only after his verdict was final: Lemmas 1–4, the exponents and Remarks 5, 6 were checked line by line; no gap. Test: `code_record/check_lines_large.py`, N = 10⁷ to 10¹⁰, three θ, four profiles: 1494 bad lines, no violation of (a) or (b) of Lemma 4; bad lines are at most 5.1 % of the non-empty ones. (`check_lines.py` at N ≤ 1600 says nothing about (a), (b), since ρ and λ are of order 1 there.)
- The proof on the sheet is the blind proof, shortened; the existence of w is quoted there from equidistribution and a sieve (Lemma 3 of the blind report).

- **Hostile audit B** (22 December, 00:50–02:05 PT; Theorem L). VALID, no gap, no fix in the proof. Remarks on the text: "W bounded" → "W bounded and non-empty" in the second corollary; the first corollary (increasing unions) has no content, because finite unions of cubes already do this; for n = 2 and Lipschitz F the theorem follows from item (ii) of the sheet; for F of class C^n much more is known.
- **Blind reconstruction B** (level 1; proofs on file 01:17, final 01:42 PT). VALID, both corollaries VALID; own complete proof, organized as a tree with ranks; stronger forms: uniform in translations, exceptional levels of Hausdorff dimension 0, a bound for the measure of the levels that are bad at some scale ≥ N.
- **Third reading** (02:06–02:16 PT) by the recorder, who is the author of audit B and opened the blind report only after the audit was final: Lemma 1, Proposition 2, Lemma 3 and Theorem L⁺ of the blind report were checked line by line; no gap. The proof on the sheet is the blind proof, shortened, with "a monotone function is differentiable almost everywhere" for the first claim.

## What was checked twice and what once
| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| **Theorem**, c and N_0 depending on F, c_0, s | VALID | VALID, own proof | (vi), with proof |
| c depends only on s; N_0 on F only through the Lipschitz constant, the support and the radius of the disc | checked in the third reading (the constructor's proof gives a c that depends on these data) | proved | in the theorem |
| F ≢ 0 instead of F = 1 on a disc | proved in the audit, 8.1, by the constructor's method | proved, Remark 6 | Remark (1) |
| Hölder continuous F, c depending on s and the exponent | checked in the third reading | proved, Remark 5 | Remark (1) |
| For θ = 0 the statement would be the conjecture for all bounded open sets | audit, Section 4 | Remark 3 | Remark (2) |
| **Theorem L**, almost every u, c(n,a) | VALID (audit B) | VALID, own proof (blind B) | (vii), with proof |
| Theorem L uniformly in all translations NW_u+y; all u outside a set of Hausdorff dimension 0, with c depending on u | proved in audit B, 3.4 | proved, Theorem L⁺ and 6.2 | (vii), with proof |
| Almost every neighbourhood {dist(x,E) < t} | VALID | VALID | (vii) |
| Every bounded open set is a superlevel set of a Lipschitz function | audit B, 3.3 | blind B, 6.1 (used in an example) | Remark (1) |
| n = 2, Lipschitz F: follows from (ii); F of class C^n: Sard and Liflyand–Ramm–Zaslavsky | audit B, 3.2 | not covered | Remark (2) |
| Measure of the levels that are bad at some scale ≥ N | not checked | proved, 6.2(3) | no |
| Conditional superlogarithmic growth for all W (arXiv:2612.03970, Theorem 3.15) | derivation VALID, theorem quoted correctly; its proof was not checked | not covered | was already in "Previous results" |

**One check only, not on the sheet:** the bound c (log N)² for the analogous sets in ℤ^n, n ≠ 2 (constructor, Section 8, item 5; audit); lower bound c (log N)² for *all* Beatty sequences of finite type and all large N (audit, 8.2; found by the auditor).

## Fixes
F1–F6 of `audit_hostile_A.md`: listed as errata at the end of `constructor_A.md`; applied on the sheet where they concern it.

## Known and new
- New as far as we can tell: the theorem. It was not found in arXiv listings, in the works citing Liflyand 2006 and the papers used here, or by web search (21 December 2026).
- New as far as we can tell: Theorem L, except for n = 2 and Lipschitz F (contained in item (ii) of the sheet) and for F of class C^n (Sard; Liflyand–Ramm–Zaslavsky). Two independent searches (22 December 2026) found nothing on level sets and no lower bound of order ln^nN for non-convex sets beyond polyhedra, corners and curved pieces.
- Known tools: McGehee–Pigno–Smith 1981; Hanson 2021, Theorem 1.2 (fibre inequality); Yudin 1979 (decomposition into fibres); Nazarov 1995 and Jaming–Kellay–Saba 2024 (real frequencies); Ohrysko 2026, preprint (mean values of ‖e(tφ)‖).
- Before: `lattice-lebesgue`, item (iv) of the sheet, treats quasi-periodic protrusions with an arbitrary concave profile and frequencies with condition (BA). It is not contained in the theorem.
- One-dimensional relatives: Wooley, arXiv:2508.13384, Theorem 2.3, and Chen, arXiv:2611.01494 (Beatty sequences).

## Open
The conjecture for a given W in general, already for n = 2 and for bounded open sets; frequencies that are not Diophantine; several frequencies; profiles with growing Lipschitz constant; order (log N)^n in dimension n ≥ 3 for quasi-periodic halos (claimed in `constructor_B.md`, Theorem F).

## Constructor B (not checked, not on the sheet)
`constructor_B.md` (22 December 2026): complete proofs, by the author of audit B, of the conjecture for all large N, all translations and in every dimension for: bounded sets with an interior corkscrew condition; bounded sets with uniform interior cones or horns (Lipschitz and Hölder boundaries, arbitrary unions of convex sets of inradius ≥ t, every neighbourhood of a bounded set); all bounded sets with one good locally exposed boundary point; all polyhedra; all bounded semialgebraic and subanalytic sets with interior points; stability under N^{n−ε} added or removed lattice points; L_N(W)/ln N → ∞ for all bounded domains without the inverse theorem of arXiv:2612.03970; quasi-periodic halos in ℤ^n with the order (log N)^n. It needs a hostile audit and a blind reconstruction (`blind_statements_C.md`, `blind_hints_C.md`). Section 10 of the file states what would remain open, Section 11 compares with the sheet.

## Statements in earlier papers that are now too weak (not changed)
`paper/lattice-lebesgue/main.tex`: line 1061 ("For a non-concave profile … this reduction is self-similar but does not close"), line 1064 (description of the open case), line 1449 (Problem `prob:density`: "Quasi-periodic test cases are … a non-concave profile, or … a frequency that does not satisfy (BA)"). For profiles that are Lipschitz on the scale N and Diophantine frequencies these cases are now settled.
After Theorem L: line 1479 (Problem `prob:higher`, an analogue of Theorem `thm:fat` for n ≥ 3) is not solved, but bad sections that are rare with a power rate are now known to be harmless. If `constructor_B.md` is confirmed, also lines 90, 175, 198–199 become outdated (see `audit_hostile_B.md`, Section 6).

## Recorded
21 December 2026, 23:50 PT: sheet N223 (item (vi), theorem with proof), index entry `/tmp/coord/yaml/N223.yaml`, `catalog/openness/ATT_attributed.md`.
22 December 2026, 02:20 PT: sheet N223 (item (vii), theorem with proof), index entry `/tmp/coord/yaml/N223.yaml`, `catalog/openness/ATT_attributed.md`.
