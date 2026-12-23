Curated by Paata Ivanisvili

# Paper audit 2: `paper/large-nodal-components-lower` (N091, N093(a))

22 December 2026, 08:56–09:22 PT. Audited: `main.tex`, md5 ddb3d7dc4558f168a6412a1c1a456213 (14 pages; unchanged at the end). The other auditor's files were not opened.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 1, MINOR 12)

All numbered statements and both remarks are correct as printed, and all proofs are complete. The serious point is the literature: the paragraph on crossing probabilities at the level 0 is incomplete, and one citation there is wrong.
`code_audit2/fixes.diff` contains all fixes. It was applied to a copy with `patch -p1`: three runs of `pdflatex`, no warnings, 15 pages.

## Statements, line by line

I derived every step again. "Before" is the state of the checks according to `STATUS.md`.

| Statement | Before | Result |
|---|---|---|
| Lemma 2.1 (duality), remark on four arcs | twice | correct, complete |
| Lemma 2.2 (few modes), new constants 3, 1/16, 20(m+1), 15nρ | constants new | **correct**; see 1 below |
| Lemma 2.3 (stability) | twice | correct; `ρ₂ ≤ π/2` is needed for the curvature of the circles |
| Lemma 3.1, Proposition 3.2 | twice | correct; see 2 |
| Lemmas 4.1, 4.2 | twice | correct; the discs `D_γ` do not cover the sphere because `λr ≤ 1` |
| Theorem 1 without the factor `K` | proof in one report | **correct**: `K` enters only through discs of radius `Kr`; see 3 |
| Theorem 2, both parts | twice, constants new | correct: `m ≤ (8π+1)τ`, `m a ≤ 0.88`, `0.12/(1+m) ≥ 1/(300τ)`, `4τ+3 ≤ 7τ` |
| Corollary 3(a), hypothesis with one `τ ≤ n^ε` | new form | **correct** (three lines) |
| Corollary 3(b) | twice | correct |
| Theorem 4 | twice | correct |
| Proposition 5 | twice | correct; four zeros in the window, `v² ≥ 1/(1.62π)` between them |
| **Remark 1.1, Lemma 9.1, (9.1)** | one author, one reader | **proof complete and correct**; see 4 |
| Theorem 6 (plane), Lemma 7.1 | twice | correct; winding number and inclusions of the annuli checked |
| **Remark 1.2 (random plane wave)** | not checked | **correct**; see 5 |
| Proposition 7, form for events | derived for the paper | **correct** (`θ₁ ≤ π/6` holds because `2m/N ≤ 1/10`) |
| Section 1.8, exponents `3x/(2+x)` and `x/(2+x)` | first one new | **correct**: `β + x(1-β) = 3x/(2+x)` at `β = x/(2+x)` |

1. **Lemma 2.2.** All identities for `W`, `vv'`, `W/Q` and (2.4) verified; the numbers 0.22, 0.6, 0.066, 1.62, 0.64, 0.2, 0.88 recomputed. In (d), `en·2ρ ≤ (2e/15)m ≤ k/e` and the sum is at most `0.32 e^{-2m}`. Numerically (`n ≤ 800`, ten orders `k`): `μ_k(R)/R ≤ 0.44` for `R ≤ π/2` (for `R ≥ 1/3` the first bound in (2.2) is trivial), and `≥ 0.31` in the range of the second bound.
2. **Lemma 3.1, Proposition 3.2.** `Σ_i Var E[Z|Π_iξ] ≤ ‖T‖ Var Z` needs only one factor of each kernel. The norm bound is the point on which the paper rests, so I tested it with explicit rotation matrices (`check_norm.py`; `n` = 60, 120, 200, up to 5033 points, `S/ρ` from 1 to 78): `‖ΣΠ_{x,m}‖·ρ/S` stays between 5.4 and 6.7 for `S ≥ 4ρ`, while the number of points grows like `(S/ρ)²`.
3. **Theorem 1.** Order of the constants: `C₁` first (so that `C'/C₁ ≤ 1/16`), then `C`; `e^{-nρ₀} ≤ (η/2)^{C/C₁}`. The size of `G` is `Cη^{-2} ≤ C(nr)²`, and `C(nr)²e^{-nKr} ≤ η/16` because `nr ≥ (C/η)log(2/η)`.
4. **Section 9.** `∂_t u + ½Δu + ½|∇u|² = 0`; the drift of `D_t` is `½(|a|² - ϑΣ|∇u_i|²) ≤ 0`; all quantities are bounded after the approximation. (9.1): exponent `-(M/Λ)t²/2`. In (b), `log(2/η) ≤ 11 log n` for `n ≥ 2`, and `nρ₀ ≥ (C/(121C₁))log(2/η)`. In (c), `7η/(8K²r²) ≤ B` gives `η ≤ (8/7)BK²r²`.
5. **Remark 1.2.** `f_n → F` locally in `C¹`; on the event in question some closed nodal curve of `f_n` of diameter at least `ρ₀` lies in the disc for infinitely many `n`; as `{F=0}` is regular and transversal to the circle, the nodal sets in the closed disc are isotopic by maps close to the identity. For the second statement use the component of the nodal set in the disc of radius `(λ+2)R` that starts at a point of `B(0,λR)`; it has diameter at least `R` also if the whole component is unbounded.

## Issues

### M1. MAJOR: Section 1.6, crossing estimates at the level 0 and bounded nodal domains
- *Wrong citation.* "Planar Gaussian fields without positive correlations whose nodal domains are bounded are described in [MRV23, Mui22, NDB]." [MRV23] has no such field: Theorem 1.3 is about levels `u ≠ 0`, Section 4.2 about nodal lines that meet the boundary of a half-plane, and the level 0 is Conjecture 1.11. Muirhead calls the additive fields of [Mui22] "the first examples" of this kind.
- *Incomplete and out of date.* The text says that crossing estimates are known for positively correlated fields "with sufficiently fast decay". With the theorem of Köhler-Schindler and Tassion no decay is needed (their comment 1: the proof applies to level lines of random fields), and Muirhead, *Percolation of strongly correlated Gaussian fields II*, Ann. Probab. 52 (2024), Theorem 1.7, has the box-crossing property for nodal lines with slowly decaying correlations. His Corollary 1.8 bounds the probability of a nodal line from a unit disc to distance `R` from below by `c/R`, which is the order that Theorem 4(b) gives on average. Missing are also the results *without* positive correlations: [Mui22, Theorem 1.8] for additive fields and Beffara–Gayet, *Percolation without FKG* (arXiv:1710.10644v3) for lattice models.
- "So the hypothesis of Theorem 1 holds": Theorem 1 is about `f_n`; it is the analogue of the hypothesis.
- For nonnegative covariances the boundedness of all level lines, the subject of Theorem 6(b), is Alexander's theorem of 1996. It is not mentioned.

*Fix:* new version of the paragraph and of two sentences after it.

### MINOR
- **m1.** Proposition 5: Bayraktar and Kişisel (arXiv:2604.18350, Theorem 5.5) use the barrier method with a growing radius for random real algebraic curves. *Fix:* one sentence.
- **m2.** The question in the plane is Sodin's (*Lectures on random nodal portraits*, Question 3; boundedness for the random plane wave: Question 5). And Nazarov–Sodin 2016, Section 1.1.3, speaks of finite volume of the nodal domain of the origin, not of bounded domains. *Fix:* two sentences.
- **m3.** Theorem 6(c), first statement: it is elementary (an unbounded component of each sign exists almost surely and meets a large disc), so it should not be in the list of new results. *Fix:* this direct proof in place of the contraposition, and the sentence on novelty.
- **m4.** Section 1.3: positive association and spatial symmetry alone do not bound the probability of a circuit from below (subcritical percolation); the two signs must have the same law. *Fix:* this condition.
- **m5.** "also without positive association [Pis96, AP96]": both papers are about models with positive association. *Fix:* "it does not need positive association".
- **m6.** "For one fixed local observable … this is known": the two preprints treat particular observables, for instance the area of `{F>u}` for `u ≠ 0`, not the level 0. *Fix:* wording.
- **m7.** Lemma 9.1: the proof by the heat flow is known (Bennett, Carbery, Christ, Tao 2008, Section 2). *Fix:* reference.
- **m8.** Section 1.7: "whatever the functionals are" needs a bound for them. *Fix:* values in `[-1,1]`.
- **m9.** Section 1.8: the bound `e^{-CR}` for circuits holds in annuli of a fixed ratio only for large `R`, because the circles in Section 8 lie in a zone of width `4π/N`. *Fix:* this condition.
- **m10.** The labels [N091], [NDB] stand among authors with the letter I. *Fix:* [Iva26a], [Iva26b].
- **m11.** Remark 1.1 has a proof of one page, and (b) is the sharpest form of the main result. `STATUS.md` left it as a remark because it had one reader. The proof is correct. *Fix:* Theorem 6; the plane becomes Theorem 7, the last proposition Proposition 8.
- **m12.** Section 1.7, "all annuli in this disc": Lemma 4.1 says this for centres with `d(x,y) < λr/2`. *Fix:* this condition.

## Optional (needs a second check)
`code_audit2/optional.diff` (to be applied after `fixes.diff`): for `C ≤ R ≤ n/C` a given disc of radius `1/n` meets a nodal component of diameter at least `R/n` with probability at least `1/(CR)`. It follows from the proof of Theorem 4(b) by counting discs; the proof is in the diff.

## Sources opened
Nazarov–Sodin 2010 (Question 6.2: exact; Section 6.3.2), 2009 (Theorem 1.1, Remark 1.4, Claim 3.2), 2016 (Section 1.1.3); Muirhead–Rivera–Vanneuville (Theorem 1.3, Conjecture 1.11, Sections 1.4, 1.5, 2.4, 4.2; use of the box lemma: as described); Beliaev–Wigman (Theorem 1.1: as described); Muirhead 2022 and 2024; Muirhead–Wigman; Beffara–Gayet 2017 and 2026; Rivera–Vanneuville (Theorem 1.1); Beliaev–Muirhead–Wigman (Theorem 1.5); Beliaev–Muirhead–Rivera (Corollary 1.2); Köhler-Schindler–Tassion (Theorem 1); Eremenko–Jakobson–Nadirashvili (Section 1); Smirnov–Werner; Barthe; Bennett–Carbery–Christ–Tao; the preprints of Gass–Peccati–Stecconi, Beliaev–Hegde and Bayraktar–Kişisel; Sodin's lectures. For Gandolfi–Keane–Russo and Antal–Pisztora only the abstract, for Pisztora the publisher's summary; Alexander's theorem as quoted in the companion paper; the book of Azaïs and Wschebor was not opened.
Bibliographic data of the journal articles agree with Crossref; for Royen Crossref found only a later paper, and his arXiv version was opened. Five web searches for earlier lower bounds: nothing for `f_n` or the random plane wave.

## Style
Author line, `pdfauthor`, Acknowledgments sentence: as required. No internal jargon, no overfull lines. The abstract claims nothing beyond the theorems. Proposition 7 is not used in the paper, and the paper says so; it can stay.

## Corrections for other files
Sheet N091, "Other ensembles": the restriction to fast decay is out of date in the same way (issue M1). In its reference [KB26] the preprint names Bayraktar first.
