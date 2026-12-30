Curated by Paata Ivanisvili

# Panel, member C: N027 (Bellman function for the weighted weak-type estimate)

30 December 2026, 05:05 PST. Own opinion written at 04:59 PST (half, 70 : 30), after the arXiv versions of the sources (1612.03958v1, pp. 1–4 and 12–17; 1506.04710, pp. 16–17) and the neutral sheet (md5 0fe772af…). Then the reports of D, E and F, and the printed article (Anal. PDE 11 (2018), pp. 2090–2096). Not opened: the reports of A and B, audits, proofs. I took no part in the work on N027.

## Vote: STAYS HALF, about 60 : 40

**Status sentence that I would print.** "Partial. The question of the first source (an explicit supersolution of the sharp size) is solved. For the second one, with dyadic intervals: 𝐁_Q has no finite formula of the usual kind; it is characterized as the least solution of an ordered system and is the limit of a recursion with an explicit error. C(Q) is known to any accuracy, and to leading order for Q → 1 and Q → ∞. Open: a formula for C(Q), or an equation that does not contain 𝐁_Q; the pieces of 𝐁_Q."

## What the source asks, and a finding

*arXiv version, p. 16,* an open task with two goals: "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q) = sup{…}. However for now this task is too difficult for us. So, we use the listed properties of 𝐁 to prove the following estimate from below". "Find" means a formula: the weighted function is one "whose precise formula eludes us" (p. 4).

*Printed article.* **The quoted sentence is not in it.** Section 2B (p. 2095) says only: "Ideally we would like to find the formula for B", with "many roadblocks on this path". The constant appears as the aim of the method, "To find the 'optimal' C" (p. 2091), and the declared interest is its "order of magnitude" for large Q. The sheet gives the journal reference for the quotation and does not mention this.

| goal (d = 1) | state |
|---|---|
| supersolution, first source | solved |
| the function | a formula is excluded for every Q > 1; characterization and recursion instead |
| order of C(Q) for large Q | solved, with the exact leading constant |
| the constant C(Q) | computable with a proved error; no formula, no equation without 𝐁_Q; not excluded |

## Reasons

1. **The constant decides (rule 3).** The authors separate two things: to find C(Q), which was too difficult, and to estimate it. The new theorems give the best estimates one can ask for: 4.571 ≤ C(2) ≤ 4.613, any accuracy for every Q, both ends. But C(Q) is not found for a single Q > 1. (Grothendieck's constant, too, can be computed to any accuracy, and nobody calls it known.) The new characterization of C(Q) contains 𝐁_Q itself.
2. **The kind of answer is not excluded.** For the function it is, and I count this part as answered. For the constant the sheet says: "It is not proved that C(Q) has no formula."

## Earlier votes (29 December, D, E, F: three times half)

| Their reason | Now |
|---|---|
| No "C(Q) with a prescribed accuracy" (D); "no converging upper bounds" (F); "4 < C(2) < 6.77" (E) | **removed**: two-sided bounds with an explicit rate for every Q > 1, and finite certificates |
| "There is no formula and no equation for it" (D, similar F) | **not removed.** "An equation like C∗(Q) = lim r(m)" (D) does not exist; the new one contains 𝐁_Q |
| "The function is determined, but not described" (D), pieces and jumps unknown (E, F) | not removed; I do not use it, because a formula is excluded |
| The exact solution is for another class (D, E, F) | not removed; not needed for my vote |

E wrote that upper bounds "that converge to it with a proved error" would be enough for him. By this measure the label is green now. D would look at the label again. My vote rests on the second line of the table, which is an old reason and not a new one.

## Strongest objection against my vote

If a characterization with a recursion counts as an answer for 𝐁_Q, it should count for C(Q) too: the constant is the first zero of U(c,c,Q), and both are known with an explicit error. The authors care about the dependence on Q: "in fact we are interested just in the dependence of 𝐁_Q on this parameter" (arXiv, p. 14); this is known better than anybody asked. And in print they no longer ask for C(Q) itself, only for a formula for the function, and there is none. So everything in the printed article is answered.

*My answer.* This is why I am at 60 and no longer at 70. But for the function there is a reason why one cannot have more, and for the constant there is none. A nice constant can belong to a complicated function. A green disk would tell the reader that C(Q) is known.

## What would change my vote

One of these, for d = 1:
- an equation or recursion for C(Q) in functions of one variable, without 𝐁_Q;
- a theorem that the function Q ↦ C(Q) has no formula in the sense used for 𝐁_Q (not definable in an o-minimal expansion of the real field).

*A hint for the second one (heuristic, not proved, checked by nobody).* Near Q = 1 about log₂(1/(Q−1)) nested jumps are useful, and each one doubles a small coordinate. So the term after (1/6)(Q−1)²log₂²(1/(Q−1)) may contain a function that is periodic in log₂(1/(Q−1)). If this function is not constant, C(Q) is not definable. With this theorem I would vote green: "no formula, for the function and for the constant; both characterized and computable".

## For the sheet

1. Say that the passage (b) is in the arXiv version only, and quote p. 2095 of the printed article next to it.
2. Quote also "whose precise formula eludes us" (arXiv, p. 4); it says what "find" means. E asked for something similar.
3. The "Problem" ends with "or at least construct a supersolution". This is the first source; for the second one it asks for less than the authors do (D and F said so).
4. No error found. My own small program gives, after extrapolation, C∗(1.5) = 4.3636 and C∗(2) = 6.7664, as on the sheet; the lower bound for C(1.05) is close to the leading terms at Q = 1 (2.10778). I did not check the proofs.
