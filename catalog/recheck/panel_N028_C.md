Curated by Paata Ivanisvili

# Panel, member C: N028 (Lerner, Nazarov 2019, Section 14)

29 December 2026, 21:42 PST. I did not open the reports of A and B. First opinion at 21:40, before the audits and before the text of panels 10 to 12. Not fully independent: I knew single sentences of older panels, and SHEET_READY lists what they missed.

**Vote: GREEN, solved.** About 65 to 35. The words "open-ended question" and the list of open cases must stand next to the label.

**Does the vote depend on Claim 7? No.** For n ≥ 2 the case of the source, different weights, is decided by Theorem 13(a) (Claims 1–3, both checks done). If Claim 7 failed, only the exponent for m = 2, n = 1 would join the open cases; I would still vote green, about 60 to 40.

**Status sentence.** "Open-ended question, answered for the natural classes of operators. For all m-linear Calderón–Zygmund operators together nothing is lost, for all weights (known in substance). Against given operators something is lost. For two weights and operators with cancellation the loss can be infinite. For one weight, and for different weights on the m functions (Theorem 17.1 of the source, p > 1), it is a power of the characteristic against the m-linear Riesz transforms, and the exponent is known (here) with these exceptions: all components together and different weights, if m = 2, n ≥ 2 (for p = 2, p₁ = p₂ = 4 it lies between 1/6 and 1/5) or if m ≥ 3 and min(p′,p₁,…,p_m) > 2; all components, one weight, n ≥ 2, in a range of p < 2. Target exponents p ≤ 1 are not treated."

## What the source asks (arXiv:1508.05639, p. 42)

"… when building the theory of weighted norm inequalities for Calderón-Zygmund operators, we can (at least, as a first approximation) … just consider sparse operators A_{S,m} instead. How much information will be lost on this way? This question is still awaiting its answer because the fit is pretty tight but not perfectly tight."

| Words | What they are | State |
|---|---|---|
| "weighted norm inequalities for Calderón-Zygmund operators" | the field; m-linear, each function with its own weight (Theorem 17.1) | – |
| "How much information will be lost" | an open-ended question about an amount; no operator, no measure | all operators together: nothing. Given operators: a power, or infinite |
| "pretty tight but not perfectly tight" | the authors expect a small loss | confirmed; exponents 1/(mp+2), 1/(mp+min(p−1, p/max p_i)) |

## Reasons

1. **The amount is now known in the setting of the source.** On 22 December it was measured only for linear operators. Theorem 11 (one weight) and Theorem 13 (different weights) give exact exponents for every m ≥ 2.
2. **I can name no statement that the source asks and that is undecided.** It names no family of operators. The two families on the sheet are the standard ones; one of them is settled for all m, n ≥ 2, all p_i with p > 1.
3. **What is missing is the last digit.** For the first open case the loss is a power, with an exponent between 1/6 and 1/5. The source prints no expected exponent. I used the same measure for N084 (green, a power without the exact exponent) and against N096 (half, exponent printed in the source).

## Earlier votes

*22 December, three times "partial".* Panel 3, missing: "for m ≥ 2 and the inequality (14.1) of the source, decide whether the sparse forms can be worse than one fixed m-linear operator … and by which power of the characteristic". Panel 2: "the comparison for m-linear operators, m ≥ 2". Panel 1: single operators only for m = 1. **Removed** for p > 1, with the exceptions above.

*29 December, three times "stays half", each with a condition for green:*

| Panel | Condition | Now |
|---|---|---|
| 10 | "A decision of (M3) up to ε in the exponent, for this or another natural family, would turn my vote to green." (M3: m = 2, different weights) | **met** by Theorem 13(a), n ≥ 2 |
| 11 | "With the exponent of one of these families for all m I would vote green; different weights could then stay on the list of open points." | **met** for both families: 1/(2m+1) and 1/(2m+2) for p = 2 |
| 12 | "If (M1) and (M2) are settled, I would vote GREEN" (M1: one weight; M2: the same for different weights) | (M1) **met**. (M2) met for one direction, and for all components if m ≥ 3, p ≥ 2; not for m = 2, n ≥ 2 |

What is left of (M2) is the old reason, not a new one. I think that it is too small now to carry the label.

## Strongest objection against my vote

Two functions, n ≥ 2 and different weights: this is the most ordinary case of Theorem 17.1, and exactly here the exponent against all Riesz transforms together is not known. "How much" asks for the amount, and the weakest part decides (rule 3). Theorem 17.1 also includes p ≤ 1, where no loss against given operators is measured.

*My answer.* The gap is a part of our second family, not of the source, which names none (rule 2). Even there the loss is known to be a power, between 1/6 and 1/5 in the example. For p ≤ 1 the answer for all operators together holds as well; the rest is open, and the status sentence says so.

## What would change my vote

- An error in Theorem 13(a), or in the upper bounds of Theorem 11(a), (b).
- Reading "how much" as "the exact exponent against all components, for all m, n and p > 1". Then it stays half. Missing: for m = 2, n ≥ 2, p ≥ 2 and every ε > 0 the bound ‖A_{S,2}‖ ≤ C_ε [w₁,w₂]^{1/(2p+2)+ε} max‖R_j^{(i)}‖, or a counterexample.

## Noticed

- The source itself measures by the best power of the joint characteristic (Theorem 17.1). In this measure nothing is lost for p ≥ 1 (Li, Moen, Sun). The sheet says this only in Section 2 and among the open points. It explains the words "pretty tight" and belongs on the first page.
- header_solved.tex lists p ≤ 1 under "Refinements that are not settled". But p ≤ 1 is a part of Theorem 17.1; better "Not settled".
- *Own check:* the exponents in Theorems 11 and 13 are compatible (equal weights as a special case of different ones, (b) and (c) against (d), one direction against all components; 200,000 random choices of m and p_i): no contradiction. I found no error and did not check the proofs again.
