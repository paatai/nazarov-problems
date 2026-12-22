Curated by Paata Ivanisvili

# Paper audit 2: `paper/busemann-petty-8`

*The eighth Busemann–Petty problem in dimension three* (N113, N112), `main.tex` md5 a96e3dd03765a8202146db65e6e583cf, 16 pages, with `code/check_table.py` (c74cfb8149a9762e5f41008a7fe2cf29) and `code/borderline.py` (9128744e56fd17aa159d3d60d8209c79). Audit of 22 December 2026, 11:45–12:05 PT. `main.tex` did not change during the audit. The files of the other auditor were not opened.

*Independence.* I wrote the blind reconstruction of part A (dimension three). Section 3 of the paper uses that proof with other constants. So for Section 3 this is a second reading of my own argument, line by line and with new programs; the independent checks of the result are the hostile audit, which verified another proof, and paper audit 1. I had not seen part A2 (Section 4) before.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 6. All theorems, corollaries, propositions, lemmas and remarks are correct as printed, and all proofs are complete. The major point is one sentence of the abstract. All replacements are in `code_audit2/fixes.diff` (9 replacements; tested with `patch -p1`: 16 pages, no warnings).

Optional, to be applied after `fixes.diff`: `code_audit2/optional_critlocal.diff` (17 pages, no warnings) proves that the criterion of Proposition 2.4 holds near the ball in every dimension. The paper calls this only "expected". See Section 5; it needs a second reader.

## 2. What was checked

| Statement | Result |
|---|---|
| Theorem 1 | correct; proof complete (Theorem 2, Propositions 2.1 and 2.4) |
| Theorem 2, Lemmas 3.1–3.5 | correct, complete; see 3.1 |
| Theorem 3, Lemmas 4.1–4.7 | correct, complete; see 3.2 |
| Corollaries 4 and 5 | correct, complete |
| Proposition 2.1, both statements; Remark 2.2 | correct, complete |
| Lemma 2.3, Proposition 2.4 | correct, complete, also for densities without smoothness |
| **Remark 2.5** (writer only) | **correct**: I computed the expansion again, with the same three coefficients; at degree 2 it gives 2n−(n−1)−(n+1) = 0, for k ≥ 4 at least 3n+9−9/(n+1) |
| **Lemma 2.6 for all n** (two checks only for n = 3) | **proof complete and correct**: ∫t²D = 2h²\|K\|/((n+1)(n+2)) in (a); \|K\|³/(12A²) and n²\|K\|³/(2(n+1)(n+2)A²) in (b) |
| **Remark 3.6** (no hostile audit before) | **correct**. ψ > 2 on [1/Q, Q] was proved again without Sturm's theorem, by 23 intervals in exact arithmetic; w ≤ 20.706; V < 0.0934 |
| Remark 3.7 | correct: the limit is (4/9)J₃⁴/J₄³ = 0.7717 |
| **Lemma 4.6** (one reader before) | **proof complete and correct** |
| **Remark 4.8**, the number 2/5 (writer only) | **correct**: in units of the squared circumradius of the hexagons 𝔼G = 1/2 − 1/8 − 5/24 = 1/6 and ‖∇φ‖² = 5/12 |
| **Proposition 4.9 for all n** (one symbolic computation and the writer's program) | **correct**: formula (4.10), the two moment formulas, and the coefficient of t² checked by hand; γ_n confirmed by an own program in exact arithmetic for every 3 ≤ n ≤ 90 |

## 3. Details

1. **Dimension three.** 1/(1+Q) = 0.3539 ≥ 7/20; 1 + V + (7/20)(20V − 14E₁) = 1 + 8V − 4.9E₁; 10·(9/64) = 45/32, 10·(7/64) = 35/32; 3X − 2Y − Z = 𝔼[x²(18 − 2x − …)], so the linear part of ψ is 20 − 2t. All 35 numbers of the table are right, and T₂, T₃, T₄ are rounded up; the smallest exact difference is 0.3428. (`check_section3.py`, written without the paper's program.)
2. **The local theorem.** I checked in particular:
   - Lemma 4.2(b): e^{0.1}(0.71·π/2+1) = 2.34 ≤ 3.
   - Lemma 4.3: ⟨X,Y⟩⟨Y,u⟩/(p\|Y\|²) = 1 + p·tan²α/(4\|Y\|²); the monotonicity ⟨X₁−X₂, u₁−u₂⟩ ≥ 0 gives \|Y₁−Y₂\| ≥ ½\|X₁−X₂\|; ½(K+B) is ε-round.
   - Lemma 4.4(b): p(T) = log\|X\|; p″ ≤ 1 + e^{4ε} ≤ 3 in the sense of distributions; −½(1−3η) + 3η = −½(1−9η); t(s) = shT/(1−s+sh), t′(s) = hT/(1−s+sh)², and t(s) ≤ (1−η)T implies s ≤ 1−η/2; (1−9η)(1−η) ≥ 1−10η.
   - Lemma 4.5(b): the maps x_s are used only for s ≤ 1−η/2, where (4.2) has the constant (6/η)^{n−1}.
   - Section 4.4: with d₀ both cases f ≠ 0 and f = 0 are covered; 𝒟(K_j) > 0 for large j.
   - *A test of the difficulty that the paper describes:* for inscribed polytopes 𝔼G/‖∇φ‖² is about 0.62, for circumscribed ones about 0.42 (`check_local.py`). So both one-sided estimates are really needed.
3. **Dimensions 3 to 6, numerically** (sentence in Section 1.6): Φ ≥ 1.20, 1.69, 1.98, 2.25 for the cube, the cross-polytope and six random polytopes each, in isotropic position (`check_dim_n.py`). No violation.

## 4. Issues

**MAJOR**

* **M1 (abstract).** "The proof compares the affine isoperimetric inequality for K with the opposite inequality, which we prove for all origin-symmetric convex bodies in isotropic position in ℝ³". Read literally this is false: polytopes have affine surface area 0, so the opposite of the affine isoperimetric inequality fails for them. Theorem 2 is the opposite of the form that the inequality takes for solutions of (P8), with S(K), ∫A_K³ and ∫A_K⁴. Section 1.2 says this correctly. New text in `fixes.diff`.

**MINOR**

* m1. Section 1.5: the arc goes from u to the *direction* of the boundary point with the normal u.
* m2. Section 1.4 and [OMN26]: the bibliography names the folder `bp5-complex-polarity-rigidity`, but the text does not say what is proved there (solutions for which ρ_K^{n−1} is a polynomial on the sphere are ellipsoids). The notes disclose automated assistance; the entry should say so, as on the sheet N112.
* m3. End of Section 2.5: [Hen80] and [Fra99] are about sections, that is (b). For (a) I found no evidence that it is in these papers (I could not open them); it is proved in the same way.
* m4. Section 4.1: "ε-round" is defined for ε ≤ 1/10 only, but Lemmas 4.5 and 4.7 speak of sequences ε_j → 0. One sentence is added.
* m5. Lemma 4.2(c) and Lemma 4.3: the set S′ should be a Borel set.
* m6. Section 4.5: "Nothing else in this paper depends on it." The words "and for no other c" in the abstract do. Now: "No theorem or corollary".

## 5. Optional: the criterion near the ball (`optional_critlocal.diff`)

New Proposition 4.10 with a complete proof of half a page: for every n ≥ 3 there is δ > 0 such that log Φ(K) ≥ (n/8)‖∇log ρ_K‖² for all isotropic bodies K with d_BM(K,B) ≤ 1+δ. Consequences:

* The hypothesis of Proposition 2.4 is true near the ball, without smoothness. Remark 2.5 has only a formal computation.
* A second proof of the local theorem for Problem 8 in every dimension. It uses only Lemma 4.2(a), Lemma 2.6(c) and a Taylor expansion, because 1+\|∇log ρ_K\|² = (\|X\|/h_K(u))² is close to 1 for every convex body near the ball.
* A stability estimate: C₁A_K^{n+1} ≤ f_K ≤ C₂A_K^{n+1} implies ‖∇log ρ_K‖² ≤ 8 log(C₂/C₁) for isotropic K near the ball.

Numerically (n = 3, polytopes with 40, 120 and 400 vertices or facets) the quotient log Φ/‖∇log ρ_K‖² is between 1.46 and 1.50; the claim is ≥ 3/8. If a section on n = 4 is added, this proposition covers a neighbourhood of the ball there. **One reader only; please let another reader check it before it is used.**

## 6. Citations

The bibliographic data of all references with a DOI agree with Crossref or DataCite. Opened and compared with the text: Busemann–Petty (scan, pp. 91 and 92; both problems and the interpretation are quoted exactly), Alfonseca–Nazarov–Ryabogin–Yaskin 2021 (Sections 2, 4, 8, 9, Lemma 3), Fish–Nazarov–Ryabogin–Zvavitch (theorem, Section 2), Milman–Shabelman–Yehudayoff (Section 9.2, quotation exact), Balestro–Martini–Shonoda (Theorem 6.2; constant Minkowski curvature of the unit circle is (P8) for n = 2), Ivaki (Section 1), Spektor (Corollary 1.5), Fradelizi–Meyer–Zvavitch (Theorem 1), the abstracts of Fei and de Melo, the notes [OMN26], and the companion papers (Theorems A and H, Proposition D, Conjecture S, Remark 4.1; Theorems 1 and 2, Proposition 4, Lemma 2.1, Section 6: all numbers are right).
Not opened: [ANRY23], [ARSY25], [Bör10], [Bus49], [Day47], [Fra99], [Hen80], [Kol05], [Lut86], [Pet55], [Pet85], [Sch14] (the section numbers 10.5, 10.7, 10.12 and Theorem 7.2.1 agree with the table of contents as I know it).
*Priority.* Twelve searches in arXiv (22 December 2026, 11:51 PT) and the list of all folders of [OMN26] show no other proof of Problem 8 in ℝ³ and no global result for n ≥ 3.

## 7. Style

Author line, metadata and the Acknowledgments sentence are in order; there is no internal jargon. Title and abstract are accurate after M1. "As far as we know" is used where novelty is claimed.

## 8. Files

`code_audit2/`: `fixes.diff`, `optional_critlocal.diff`, `check_section3.py`, `check_borderline.py`, `check_borderline_all.py`, `check_local.py`, `check_dim_n.py`, each with its output.
