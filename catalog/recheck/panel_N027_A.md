Curated by Paata Ivanisvili

# N027, status panel, member A (30 December 2026, 05:01 PT)

## Vote: STAYS HALF. About 65 to 35

**Status sentence:**

> partial. Question (a) is solved: an explicit supersolution of the sharp size Q log Q. Question (b), for dyadic intervals: B_Q is the least solution of an ordered system of obstacle problems, and a recursion gives B_Q and C(Q) with an explicit error; C(Q) = (4/(8−e)+o(1)) Q log Q for Q → ∞, and the leading terms for Q → 1 are known. For no Q > 1 does B_Q have a formula with finitely many pieces. Open: C(Q) for a given Q > 1, by a formula or by an equation that does not contain B_Q; an exact description of B_Q (the optimal jump at each point). For all filtrations together both are known.

## What the source asks

(a) "It is left to find our B to have a sharp estimate from above": a function. (b) A task with two named goals: "to find the function B, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q)". The model has a formula for the function and the constant 2. "Ideally we would like to find the formula for B" (p. 16).

## Reasons

1. **The constant is not found, and it decides (rule 3).** The characterization of C(Q) contains B_Q. Its part (c), C = 2Q + 2C² Var(φ′), is no equation for C: it is true for every c and φ with the first conditions. What is new is an algorithm with an explicit error. That is good, but an algorithm is not a value. Raghavendra and Steurer (2009) compute Grothendieck's constant to any accuracy and write in the same paper that its value "remains unknown".
2. **The function is characterized, not described.** Every Bellman function is a least solution of its main inequality; the new order by the slope makes it computable. The pieces and the optimal jumps are not known.
3. **More than this is possible.** For all filtrations B\* and C\* are given by one function r of one variable with a recursive equation. And three of the authors call a dyadic Bellman function whose derivative jumps on a dense set "calculated exactly" (arXiv:2204.01336, abstract). So the theorem on formulas does not show that an exact description is impossible, and it says nothing about C(Q).
4. The leading terms answer the question of growth completely. The authors keep this apart: they turn to estimates because the exact task "is too difficult for us".

## The earlier votes (D, E, F: three times "half")

| Reason or condition | Now |
|---|---|
| D: "two-sided bounds for C(Q) that converge with a proved rate", the least to look at the label again | **Met** |
| E: "at least upper bounds that converge to it with a proved error […] With this I would vote green" | **Met** |
| F: C(Q) "by an equation or an explicit recursion like the one for C\*(Q)" | Not met: the recursion runs over functions on the plane and only approximates |
| D, F: a description of B_Q like that of B\* | Not met |
| "B_Q in closed form" (22 December) | Impossible in the usual sense |

So E's reason is removed, and this must be said. I do not follow E. Before I opened the sheet I had written down that two-sided bounds are not "find the constant"; I had not thought of converging ones, but reason 1 holds for them, too.

## The strongest objection against my vote

The formula that the authors hoped for does not exist, and their boundary value problem leads to another function. They write "in fact we are interested just in the dependence of B_Q on this parameter" (p. 14), and C(Q) can be computed for every Q and is known at both ends. Then this may be the best possible answer. My reply: nobody has proved that it is the best possible one, and B\* shows more. A green disk would tell the reader that C(Q) is known; the sheet lists it as not known.

## What would change my vote

For d = 1 and every Q > 1: C(Q) from an equation or a recursion for functions of one variable that does not contain B_Q, like C\*(Q) = lim r(m). With this, and B_Q as it is now, I would vote green. A theorem that excludes it would also do, for example that Q ↦ C(Q) is not definable in any o-minimal expansion of the real field.

## For the sheet

1. After the characterization of the constant: say that C = 2Q + 2C² Var(φ′) is an identity and not an equation for C.
2. At the theorem on formulas: quote "calculated exactly" from the paper of 2022, so that nobody reads it as "no exact description is possible".

## How I worked

Order: both sources; first opinion with three tests; the neutral sheet; second opinion, half, 70 to 30; the paper of 2022; the reports D, E, F (in the repository `panel_N027_D.md` and so on). Quotations checked in the papers; for Raghavendra and Steurer only search results. Not opened: the reports of B and C. Not checked: the proofs. I noticed no error on the sheet.
