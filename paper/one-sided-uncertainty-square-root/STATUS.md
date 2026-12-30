Curated by Paata Ivanisvili

# STATUS: `paper/one-sided-uncertainty-square-root/` (problem N130, fourth paper)

Status: DRAFT, paper audit pending

**Version 0.9 (draft)**, 30 December 2026, 01:11 PT. "A one-sided uncertainty principle for decay in distribution, II: induction over corners". 13 pages, 14 references, one figure (LaTeX `picture`, no package), `amsart`. Target: `targets/one-sided-distribution-4B/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | e551d4ba2022dc0fb9f46b33a9dea891 |
| `main.pdf` (contains a time stamp, changes with every build) | c99d71dd16772da36ea9e112976f5cc6 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes; auxiliary files removed.

## Relation to `paper/one-sided-uncertainty-distribution` (final, md5 of main.tex 0b00d8ca85c58d2d621a73ab05340cc0)

That paper has log M (Theorem 1.2) and exp(exp(Cab)) (Theorem 1.1); here it is log²M and exp(exp(C√(ab))). The new paper does not use the results of the first one: the tools and the two estimates at a sparse point are proved again, the first one with a different end of the proof. So the new paper can be read alone. The first paper stays correct and stays final.

## Theorems, and where the proofs come from

| Paper | Name on the sheet | Proof taken from | Checks before the paper audit |
|---|---|---|---|
| Theorem 1.4 (clean corners), Section 4 | Theorem C | the blind reader (`blind_reconstruction_B.md`, Sections 1 to 4), with one simplification from the constructor: only the corners (T′,S) and (T,S′) are needed, not (T′,S′) | hostile audit VALID and blind reconstruction PROVED for the claim with A₀ ≥ 2000a, B₀ ≥ 2000b; the form for all A₀, B₀ ≥ 0 by the blind reader, read line by line by the integrator |
| Theorem 1.2, Section 5 | Theorem B, second form | the blind reader (Section 5, Proposition 8) | both checks |
| Theorem 1.1 | Theorem B, first form | deduced from Theorem 1.2 | both checks |
| Corollary 1.3 (a) | Corollary D | constructor, Section 7 | both checks |
| Corollary 1.3 (b), border case 1/p+1/q = 2 | not on the sheet | optional addition in the hostile audit | **one reader only (auditor = integrator)** |
| Proposition 3.1 | none | Steps 1 to 4 as in the first paper; Steps 5 and 6 as in Proposition 5 of the constructor (duality, outer function φ of the right half-line), with a vertical line in place of a ray | both checks for each source; the combination is new |
| Proposition 3.2 | none | first paper, Proposition 4.1 | final paper |
| Theorem 1.5 (removal, with √(ab)) and Lemma 3.3 | not on the sheet | **new in the integration** | **one reader only (integrator)**, and a small numerical test that looks for errors |

## Points that a paper auditor should attack

1. **Theorem 1.5 and Lemma 3.3** (new): the contour in the half-strip of height 6a, the factor e^{12πas}, no hypothesis on Σ near 0. Is the first norm at (T, 0) really a consequence of the second norm at (T, S), S ≥ −17b?
2. **Proposition 3.1, Steps 5 and 6:** ‖P₋(uφ)‖ is small although u is not small on ℝ₊; the identity in Theorem 2.4 on the real line; 1/φ is unbounded near ℝ₊ but at most ε^{−1/2} in the left quarter-plane; the point 0 in Lemma 2.3.
3. **Proposition 4.2, case (A):** the function v = P_{>S′}(f 1_{(T′,∞)}) with sharp cuts in x and ξ; estimate (4.2) with only two earlier corners; T′ = −∞ and S′ = −∞.
4. **The induction (Section 4.5):** δ_k controls all corners with index sum at most k; the condition M_{k−1} ≥ 3200ab; the order of the constants C₃, C₁, C₂.
5. **Lemma 4.3** for sets with infinitely many pieces, and with A₀ = 0.
6. **Proposition 5.1:** the multipliers m_k; the sequences T_k, S_k go to −∞ only like log²M_k.
7. **Corollary 1.3 (b)**, and Remark 6.3 (wave packet with a low frequency).
8. The comparison with the literature in Section 1.3; Remarks 6.1 and 6.2 are comments, not theorems.

## Checks so far

- See `AUDIT.md` of the target. All numerical constants of the paper were recomputed by the integrator.
- No paper audit yet.
