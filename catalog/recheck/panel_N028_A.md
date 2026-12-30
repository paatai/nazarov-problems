Curated by Paata Ivanisvili

# Panel member A: N028 (what is lost when Calderón–Zygmund operators are replaced by sparse operators?)

29 December 2026, PT. Started 21:39; own opinion 21:40 (green, 60 to 40), before I opened the earlier votes; final 21:42. What panels 10 to 12 had named as missing I knew before, from `SHEET_READY.txt` and from lines seen while I compared for N149. Reports of B and C not opened.

## Vote: GREEN, solved. About 65 to 35. The vote does not depend on Claim 7

**Status sentence.** "Solved (open-ended question). For all Calderón–Zygmund operators together nothing is lost, for every m (known in substance). Against given operators, such as the Riesz transforms, a power of the characteristic of the weights is lost. In the setting of the source, m-linear operators with a different weight on each function, the best exponent against the components R₁⁽¹⁾,…,R₁⁽ᵐ⁾ of the m-linear Riesz transforms (n ≥ 2, target exponent p > 1) is 1/(mp + min(p−1, p/max p_i)). Against all components it is 1/(mp+2) if m ≥ 3 and p ≥ 2, up to logarithms. Not known: the exponent against all components for m = 2, n ≥ 2 (for p = 2, p₁ = p₂ = 4 it lies between 1/6 and 1/5), some cases with p < 2, and p ≤ 1."

The case m = 2, n = 1 can be added when Claim 7 has its second proof. The last sentence must stay next to the label.

## What the authors ask, word by word (Section 14, p. 42)

- *"when building the theory of weighted norm inequalities for Calderón-Zygmund operators"*: the setting. *"sparse operators A_{S,m}"*: every m. In their own Theorem 17.1 each function has its own weight.
- *"How much information will be lost on this way?"*: an open-ended question about an amount. No operator, no family and no measure of the loss is named.
- *"the fit is pretty tight but not perfectly tight"*: they expect a loss. So "nothing, for the whole class" is only a part of the answer.

## Reasons

1. **"How much" now has an exact answer in the setting of the source.** For one natural family, different weights, all m ≥ 2 and all p > 1 the exponent is known and attained (Theorem 13(a); audit and blind proof finished).
2. **For the other natural family**, all components, the exponent is known for one common weight (p ≥ 2, all m and n) and for different weights if m ≥ 3 and p ≥ 2. In the remaining cases with p > 1 there are bounds from both sides.
3. **For m = 1**, with which the authors go on, the loss is known: for one weight an exact power against natural finite families, and one logarithm against all operators with T1 = T*1 = 0; for two weights it can be infinite.
4. **The decisive facts are new**, as far as the project found.

## Earlier votes (panels 1–3 and 10–12: six times "partial")

| Named as missing | Removed? |
|---|---|
| Panels 1–3: results only for m = 1; "by which power of the characteristic" | **Yes** |
| One weight, one direction (10: M1, 11: M1, 12: M1) | **Yes**: 1/(2m+1) for p = 2 |
| One weight, all components (10: M2, 11: M2, 12: M1) | **Yes**: 1/(2m+2) for p = 2 |
| Different weights, "for this or another natural family" (10: M3; 12: M2) | One direction: **yes**, if p > 1. All components: yes for m ≥ 3, p ≥ 2; one check so far for m = 2, n = 1; **no** for m = 2, n ≥ 2. |

The three readers of panels 10–12 also said what would make them vote green:

- Panel 10: "A decision of (M3) up to ε in the exponent, for this or another natural family, would turn my vote to green." Met by Theorem 13(a), for p > 1.
- Panel 11: "With the exponent of one of these families for all m I would vote green". Met by Theorem 11.
- Panel 12: "If (M1) and (M2) are settled, I would vote GREEN". (M1) is settled, (M2) in part.

## Strongest objection against my vote

The most usual multilinear case, m = 2 in dimension n ≥ 2 with different weights, is open for the most natural test family, all Riesz components: 1/6 or 1/5? The family in one direction loses more only because it is blind to one direction. And the source's Theorem 17.1 allows p ≤ 1, where nothing is measured; no earlier panel said this, so it is a new reason. By rule 3 the weakest part decides.

My reply: the source has one question and no parts, and it names no family. That a power is lost, and how large it is, is answered exactly for one natural family in the full setting with p > 1. In the open case with m = 2 it is known that a power is lost, and between which bounds. The gap is a refinement of a list that we wrote ourselves (rule 2). The case p ≤ 1 is reached in the source by a reduction to p-th powers and is not the point of the remark.

## Does the vote depend on Claim 7?

No. My reasons 1 to 4 use only parts with both checks (Theorems 11, 13(a), 13(b)). If Claim 7 failed, no exact exponent would be known for m = 2 on the line with different weights. I would still vote green, at about 55 to 45. Until its second proof is finished, the case m = 2, n = 1 should not stand in the status line without its mark.

## What would change my vote

- *To "half":* an error in Theorem 13(a); or the decision that "how much" needs the exponent for all Riesz components in every dimension. Then exactly this is missing: for m = 2, n ≥ 2, p = 2, p₁ = p₂ = 4, is the best exponent 1/6?
- *To a safer green:* this exponent, or any exact result for p ≤ 1.

## For the sheet

(i) `header_solved.tex` should have "open-ended question" and "p > 1" in its first sentence. (ii) It speaks of "the few cases without an exact exponent". This is too mild, since m = 2, n ≥ 2 is the usual bilinear case; name it there. I noticed no error.
