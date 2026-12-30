Curated by Paata Ivanisvili

# Panel vote, member F, problem N027

**Vote: STAYS HALF.** 29 December 2026, 21:33 PT. First opinion (from the two sources, before SHEET_READY.txt): the same.
Read: arXiv:1506.04710 (Section 4) and arXiv:1612.03958 (Sections 1.3, 2.5, 3.1, 3.2), the new sheet with SHEET_READY.txt and header_solved.tex, the concluding judgments of the three hostile audits. Not opened: reports of D and E. No earlier panel has voted on N027 (no panel_*.md names it).

**What the authors ask.** (a) "It is left to find our B to have a sharp estimate from above in A_1 problem": a request for a function. (b) "It would be natural now to solve the corresponding boundary value problem for the Monge-Ampere equation, to find the function B, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q) = sup ... However for now this task is too difficult for us": a precise task with two results, the function B_Q and the constant C(Q). The case is named: dyadic intervals (d = 1). In the unweighted case "to find" meant an explicit formula (Theorem 2.4 there).

**Status sentence that I would print.** "Partial. Question (a) is solved. In question (b), for the dyadic intervals of the source, C(Q) is not known for any given Q > 1, and B_Q is known explicitly only on a part of its domain. Known are a characterization of B_Q with a convergent recursion, the proof that B_Q has no finite formula of the usual kind, and the leading behaviour of C(Q) for Q -> 1 and Q -> infinity. For arbitrary filtrations (all dimensions together) the function and the constant are found." The present header has the same content; I would put the case of the source first.

## Reasons
1. **The constant is not found (rule 3, weakest part).** The authors call C(Q) "the constant we are interested in". For d = 1 there is no formula and no equation for it for a single Q. Known are 2Q < C(Q) < C*(Q) and lower bounds that converge without a rate; there are no converging upper bounds, so not even a value with a guaranteed error follows. Two limits are good results, but they are not C(Q).
2. **The function is characterized, not found.** A Bellman function is by its nature a least solution of its main inequality. Theorem 5 orders this system and makes it computable up to the discretization of the plane. The pieces, their boundaries and the optimal jumps are not known.
3. **The project shows itself what an answer looks like.** For all filtrations together, B* and C* are found by formulas with one function r that has an explicit recursive equation (Theorem 1). Nothing comparable exists for d = 1, and B* is a different function for every Q > 1; the constants differ in the leading term (2 against 0.757).
4. **Theorem 7 is not a negative answer.** It excludes finite formulas of a certain kind, but by Theorem 7(c) the explicitly known B* has none either. So it does not show that B_Q cannot be described, and it says nothing about C(Q). Theorem 6 refutes the route that the authors had in mind, not the task.
5. An older record of the project (catalog/recheck/reverse_audit_1.md, 22 December) names as missing in (b): "B_Q in closed form and C(Q) for a given Q". The first half is now shown to be impossible in the usual sense; the second half is untouched. Two of the three auditors recommend "partial", the third writes "not yet B_Q found".

## Strongest objection against my vote
The authors hoped for a formula "as in the unweighted case". It is now proved that there is none for any Q > 1, and that their boundary value problem gives another function. If the expected kind of answer does not exist, then an exact characterization with a convergent recursion and an explicit error may be the best possible answer, and one should not ask for more than can exist. This is a serious argument for the function. It does not reach the constant, which is the declared aim of the passage.

## Remarks
- The sheet's "Precise restatement" ends with "or at least construct a supersolution as in (a)". Source (b) does not say this; the clause asks for less than the source and must not count in favour of green (rule 2).
- According to the sheet (21:12 PT) blind proofs are still missing for Theorem 3(a), (b), for Theorem 3(c) with d >= 2, and for Theorem 6. This does not influence my vote, but the header already states the behaviour for Q -> 1.

## What is missing for green
For d = 1: (1) C(Q) for every given Q, by an equation or an explicit recursion like the one for C*(Q); (2) a description of B_Q on its whole domain of the same kind as Theorem 1. With (1) and Theorem 5 as it is, I would vote green.
