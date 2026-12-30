Curated by Paata Ivanisvili

# Panel, member C: N058 (Jaye, Nazarov, Tolsa, Adv. Math. 2018, Section 1.4)

29 December 2026, 23:31 PST. I took no part in the work on N058 and have not opened the reports of A and B. First own opinion written at 23:21 PST, after Section 1 of the source (arXiv:1612.04754v1) and both versions of the sheet; known before: one table line of panel 2. Read afterwards: both audits, blind reconstruction 1, the constructor's text (Sections 1 to 3, 7), panels 1 to 3, reverse audit 1.

## Vote: GREEN (solved), about 70 : 30

**Status sentence that I would print.** "Solved in the sense of the source: for all 0 < s < d and all locally finite measures without atoms there is a proof of (iii) ⇒ (i), hence of (iii) ⇒ (ii) and of (ii) ⇒ (i), that does not use the energies (iv). For d ≥ 59, s > 14, d − s > 14 (up to some settled pairs) it uses compactness; if moreover s is not an integer, the quantity between (iii) and (i) is comparable to the Wolff energy. For all other pairs there is a proof without compactness, and the Riesz transform alone suffices in (ii)."

## What the source asks

A remark about a method (p. 6): "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial. (At least we do not know how to do that.)"

| words | meaning in the context | now |
|---|---|---|
| no case is named | Theorem 1.3: all locally finite measures without atoms, all 0 < s < d | all |
| "(iii) implies (ii) or (ii) implies (i)" | one of the two is enough | both |
| "without going through (iv)" | the only condition: (iv) is the Wolff energy condition (s ∉ ℤ) or the Jones energy condition (s ∈ ℤ) | (iv) is used at no step (both audits, blind reconstruction 1); for s < 1 see the end, no. 3 |
| not in the source | no compactness; explicit constants; the Riesz transform alone | open for the pairs named above |

## Reasons

1. **The only condition of the source is met for all pairs.** Inequality (E): the square function controls all averages with radial cancellation. Inequality (G): these control all odd kernels.
2. **The other conditions are ours (rule 2).** The source proves (iii) ⇒ (iv) itself with weak limits of measures (Sections 5 to 11), and it calls what these arguments give for regular measures "a new direct proof" (p. 3). The Riesz transform alone is a different question for the authors: "we do not make any progress on the Riesz transform question" (p. 3); here it belongs to N041.
3. **For integers s the way is really different.** On an s-plane with a density that is not constant the Jones energy is 0, the left side of (E) is not. A bound of the left side of (E) by the Jones energy plus Λ²ν(ℝ^d) would give, by (G), the theorem (iv) ⇒ (i) of Girela-Sarrión, which is proved with a corona decomposition. This deep step is avoided.
4. **For most pairs there is more:** Theorems 1 to 3, for every s if d ≤ 58, and for s ≤ 14 or d − s ≤ 14 in every dimension.
5. **Novelty.** The implications are old, the question is about the proof. The sheet reports three searches; two searches of my own found no earlier proof.

## Earlier votes

All three panels voted PARTIAL and named one missing piece, the range. Panel 1: "a direct proof for d ≥ 52, s > 13, d−s > 13, apart from some pairs". Panel 2: "a proof of (iii)⇒(ii), or of (ii)⇒(i), that does not use the energies of (iv), for s > 13, d−s > 13, d ≥ 52". Panel 3: "a proof of (iii) ⇒ (ii) or of (ii) ⇒ (i) without (iv)" for these pairs. **Removed by Theorem 5, word for word.** None of them asked for a proof without compactness.

Panel 1 did not count part A5 (now Theorem 4), because "it goes through the Wolff energy, which the source wants to avoid". Theorem 5 does not estimate this energy; what is left of the reason is the objection below. Panel 3 on s < 1: "I accept it, because the condition (iv) itself is not used." This measure accepts Theorem 5. Reverse audit 1 feared that a comparison with s-planes "leads back to β-numbers and may not count as direct". In Theorem 5 distances to a plane occur for one zoom at a time; no sum of them over the scales is estimated.

## Strongest objection against my vote

For s ∉ ℤ the left side of (E) is, for every single measure, the Wolff energy up to constants: A_ν(x,t) ≤ t^{−s}ν(B(x,t)), and the converse takes half a page (both audits). So (E) is contained in Theorem 3.1 of the source and is proved, as there, with weak limits: (iv) under a new name. By rule 3 the weakest part decides. I was strict in N104, where the ingredient that the source wants did no work.

*My answer.* (a) The averages were not chosen to hide the energy: definition and proof are the same for all s, while (iv) consists of two different conditions; that s is an integer comes out only at the end. (b) The comparison is not used, and (G) is new for non-integer s, too. (c) The objection touches only non-integer s > 14 with d − s > 14, d ≥ 59, and s < 1; the second case was accepted by panel 3, and remark 4 below removes it. For the other non-integer s the quantity in between is the Riesz transform of ν itself. (d) N104 asks how to use a named ingredient. Here the source names what must not be used, and this can be tested. The closest older case is N150 (panel 7: "A request, but success can be tested"), which is solved because "neither the first theorem nor the multiplier theorem is used".

## What would change my vote to "half"

A step that uses (iv) or one of Theorems 1.1, 1.2, 3.1, 3.2, B, D of the source; or a decision that a quantity comparable to the Wolff energy counts as (iv). In the second case exactly this is missing: for non-integer s > 14 with d − s > 14, d ≥ 59 (without the settled pairs) a proof of inequality (D) of the sheet that uses no such quantity.

## For the sheet (version S)

1. *Page 1* should say that for s ∉ ℤ the quantity in (E) is comparable to the Wolff energy (now only on pages 11 and 12). My vote assumes this clause.
2. *Page 12:* "this holds for every condition between (iii) and (i), because all of them are equivalent to (iv)" is weaker than the objection, which compares the quantities for each measure. Better: reason 3 above for integers, answers (a) to (c) for the other s.
3. *(G) for s ≤ 1* "has so far been read by its author only". I have read it line by line (growth, cancellation of ∫k dv, the constant 12R, truncation, R → ∞): correct; a small numerical test agrees. This matters for s < 1: the proof of Theorem 1 does estimate the integral of L^{−2s}, which is the Wolff energy up to a constant; (E) with (G) does not.
4. *A remark of mine (one reader so far).* The same product ν × dv, applied to Theorem 3 for the pair (s+1, d+1), which is positive because s+1 ≤ 2, gives (A) and (B) for all 0 < s ≤ 1 without compactness, curvature or L^{−2s}. For (A) take in ℝ^{d+1} the profile whose integral over v is φ (Abel's equation; it is ≥ 0 because φ decreases); the proof of (D) needs only m(0) > 0. When somebody has checked this, the exception for s < 1 in the status line can go; until then it should stay.
