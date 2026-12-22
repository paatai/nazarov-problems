Curated by Paata Ivanisvili

# Paper audit 2: `paper/centres-of-convex-bodies` (N121)

Audited file: `main.tex`, md5 cbcfca89246f3fc5b3ab905144a42d47 (the same at 13:37 PT and at 14:03 PT, 22 December 2026), draft 1, 25 pages. Read: the whole paper, `STATUS.md`, the three programs in `code/`, the `AUDIT.md` files of the four targets `centroid-circumcentre`, `-2`, `-3`, `-diameter-large-d`, and the sheet N121. Of the other paper audit I saw only the file name; it was not opened before this report was saved.

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 0, MINOR 8. All theorems are correct as printed, and all proofs are complete (given the quoted results named in the paper and the computation). The fixes concern credits, one derivation in Section 9, and small points of form. `code_audit2/fixes.diff` contains all of them. It was tested: `patch -p1` inside the paper folder, three runs, no warnings, 25 pages; the patched program was run again with the same output.

## 1. Statements and proofs

Every proof was derived again by hand, line by line.

| Part | Result |
|---|---|
| Section 2: Lemmas 2.1–2.3, (2.3), (2.6), (2.7), contact normals | correct |
| Section 3: rows g,b (reduction and sharpness), g,i, b,i, i,o; Theorem 5(a) and its equality case | correct |
| Section 4: Propositions 4.1, 4.2, 4.4, 4.5, Lemma 4.3, all bodies in Section 4.5 | correct |
| Section 5: Theorem 5(b), Lemma 5.1, Propositions 5.2–5.4, Lemmas 5.5, 5.6, sharpness | correct |
| Section 6: the constant c_d, Lemma 6.1, Proposition 6.2, Lemma 6.3, the scaled and the uniform form, sharpness | correct, given (S1)–(S3) and (F) |
| Section 7: Lemmas 7.1–7.3, criterion (7.3), Section 7.2, both cases of Section 7.4, sharpness, the plane | correct, given the computation for 4 ≤ d ≤ 9 |
| Section 8: Proposition 8.1, the three lower bounds, Lemmas 8.2–8.4, Proposition 8.5, Theorem 4(b), (c) | correct; no computation |
| Section 9 | correct; for item 2 one step of the derivation should be written out (fix 6) |

**Parts that were not checked twice before** (list in `STATUS.md`):
* *Theorem 3 for d ≥ 10, Section 7.2: proof complete and correct.* The four integrals are right: √(1+a²)−1, log(1+√2)−2+√2, a−a/√(1+a²), 3−2√2. For a = 0.9 the lower bound of A_1(0) is 0.14619; A_1'(0) ≤ 0.03034 and > 0. So A_1 > 0.115 > 1/9 on [−1,1], and (7.1) and (7.3) give the claim. No computer is needed here.
* *Inequality (2.3) and Linhart's inequality, Lemma 2.2: proof complete and correct*, also the strict form at the beginning of Section 7 (for almost every θ the numbers ⟨p_j,θ⟩ are different, so only two antipodal contact points remain).
* *Lemma 8.2 by the divergence theorem: correct.* The flux of ψ(x)(x−p) is nonnegative because p ∈ K.
* *Upper end of the range of ρ in Case 2 from Theorem 2: correct*, ρ = (d+1)|g|/(d−1) < (d+1)c_d/(d−1).
* *Lemma 2.1(b) in the corrected form, and "Low points" in Section 6.1: correct*, both strict inequalities included.
* *Program for d = 7, 8, 9 (new values of d):* rerun, and confirmed by my own computation (Section 2 below).
* *Section 9, item 2: correct.* |K| < |∂K|(h_+ − ⟨b,u⟩) follows from (2.7) with c = u, and with Theorem 5(a) it gives the bound 1 − 1/(2d). The lower bound c_{d−1} by thin cylinders is right.

The points that `STATUS.md` recommends to a referee were read twice: Lemma 6.1, Case B, with the null vector w; Proposition 6.2, Steps 2–4; the uniform formulas of Section 6.4 against `circumradius_functions.py`, with \hatϱ and (6.10); Lemma 7.3; the two Lipschitz bounds; Proposition 8.5, Steps 3–6; Proposition 4.2 for h_− = 0 and the passage from polytopes.

## 2. Computations

* **Rerun of the three programs** (copies, 13:48–13:55 PT): the outputs agree with the files in `code/` in every line except the running times. The formulas of both classes `Fixed` and `Box`, the tail bounds for L_1 and L_2, the enclosures of the roots, the covering of 0 ≤ μ ≤ 1/5, and the logic of Cases 1 and 2 in `mean_width_verify.py` were compared with the text; they agree.
* **`check_circumradius.py`** (own program): (6.6) and (6.9) agree up to 5·10⁻²⁴ for d = 3, 4, 5, 10, 60, 125, 400. (S1)–(S3) hold. For d = 3 s_+ = 0.58891 and c_3 = 0.59708. F''(0) is between −1.247 (d = 3) and −0.924 (d = 14), all d ≤ 40 and seven larger values. The largest value of F for |q| ≥ 0.16 is −0.01007 (d = 12, q = 0.16; `scan16.py`). So the numerical remarks at the end of Section 6.5 are right.
* **`check_meanwidth.py`** (own program): φ_1 and φ_2 satisfy (7.2) on grids; J_{φ_2} by quadrature agrees with the closed form of the program up to 2·10⁻¹⁵; for 4 ≤ d ≤ 9 the best margins in (7.8) are between 0.016 and 0.091, and (7.7) holds with A_1(−0.95) = 0.2258 against 0.2013 for d = 4.
* **`check_bodies.py`** (own program): 6000 polytopes in ℝ³ and 2500 in ℝ⁴, many of them close to the extremal bodies, against all upper bounds of the table and Theorems 2, 3, 5. No violation. Largest quotients: 0.993 for |g−o|/(c_3R), 0.986 for the mean width in ℝ⁴, 0.9999 in Theorem 5(b).
* The constants c_2, c_3, c_4, c_5, c_10, D_2, D_3 are printed correctly.

## 3. Literature

Read: MRTY (arXiv:2611.11635), definition (2) of D_n and Theorem 1.1; NRY (arXiv:2305.15646), the quotation is verbatim; Eggleston 1969, first page; Sz.-Nagy 1949, Theorems I, II and Section 6; Böröczky–Hug, Theorem 1.4; González Merino–Marín Gimeno–Runge, remark at the end of Section 3; Franzsen, Lemma 3; the abstracts of Dutkevich and of Durocher–Kirkpatrick (1.1153, attained). All credits agree with the sources, apart from fixes 2–5. Journal data and DOIs agree with the publishers' records.

Eggleston's equation (2) with 2q = π/2 + α becomes sin α − α cos α = ½cos²α, and this is (1.2) for d = 2 with η = cos α. So Δ_2 = ½c_2 = 0.21393… is right, although he prints .2140.

A search for earlier results on the other pairs found nothing. The table and the open questions agree with the sheet N121; no claim goes beyond it, except the hand proof for d ≥ 10, which is a new proof of a recorded statement.

## 4. Issues and fixes

The exact old and new texts are in `code_audit2/fixes.diff`; each old text occurs exactly once.

**MINOR 1, before Section 9.** An internal comment ("% PLACE: …") is left in the source. *Fix:* delete it.

**MINOR 2 (credit), Section 1.6, first paragraph.** The entries D_d/γ_d and 2D_d of the first row are also in the older paper [Iva]. *Fix:* "see also [Iva]".

**MINOR 3 (credit), Section 1.6.** Sz.-Nagy states his inequality for d = 2, 3 and expects it in every dimension (his Section 6). Section 9, item 2, of the paper proves exactly this. *Fix:* say so in both places.

**MINOR 4 (accuracy), Section 1.6, "The Steiner point".** The older paper proves the lower bound (2d−3)/(2d−2) for the pair s, b in every dimension d ≥ 3; only the upper bound was left open, and only in its first version. *Fix:* new wording.

**MINOR 5 (source), Section 1.6, "The circumcentre".** The remark in [GMR] that is cited for Dekster's inequality does not give the number of the lemma. "Lemma 1.3" is in R. Brandenberg, B. González Merino, M. Runge, arXiv:2509.05028, Section 1. *Fix:* cite both.

**MINOR 6 (proof), Section 9, item 2.** The inequality |K| < |∂K|(h_+ − ⟨b,u⟩) is used without a reason. *Fix:* one line with (2.7); the last inequality "≤ 2d−1" is added; the sentence on sharpness (flat cones: the distance of b from the base tends to w/(2d)) is added; "it" in the next sentence is replaced.

**MINOR 7 (reproducibility), Section 6.5.** The language and the library of the programs are not named. *Fix:* one sentence (Python, Arb through `python-flint`).

**MINOR 8, `code/mean_width_verify.py`.** The first line of the other two programs is missing, and a comment uses r_d for f_d. *Fix:* first line added, comment changed. No command changes.

## 5. Form

Author line, `pdfauthor` and the Acknowledgments sentence are as prescribed; the sentence occurs once. No names of project members, no internal terms in the text (apart from the comment in MINOR 1). Novelty is claimed only with "as far as we know". No overfull boxes; the table and all pages are in order.

## 6. For the merge

The value of Δ_3 is announced in another target, which was not confirmed when this report was written. If it is confirmed, one remark after Theorem 4 with a reference to the target is enough, together with a change of the first item of Section 9. The table should keep its dash for d ≥ 4.
