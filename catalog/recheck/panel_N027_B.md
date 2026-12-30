Curated by Paata Ivanisvili

# Panel, member B: N027 (a Bellman function for the weighted weak-type estimate)

30 December 2026, first opinion 4:59 AM PT, report 5:05 AM PT. File: `problem_neutral.tex`, md5 0fe772af….

## Vote: STAYS HALF. About 70 to 30

The first opinion, written before I opened the reports D, E, F, was the same.

**Status sentence that I would print.** "Partial. Question (a) is solved: an explicit supersolution of the sharp size Q log Q. Question (b), for dyadic intervals and every Q > 1: the function B_Q has no formula with finitely many pieces as in the unweighted case; it is the least solution of an ordered system of obstacle problems, and a recursion gives it with an explicit error. The constant C(Q) can be computed with a proved error, and its leading terms for Q → 1 and Q → ∞ are known. Not known, for any single Q > 1: a formula for C(Q), or an equation for it that does not contain B_Q. For arbitrary filtrations, which are not the class of the source, function and constant are found."

## What the authors ask

(a) 2015, p. 17, a function: "It is left to find our 𝔹 to have a sharp estimate from above in A₁ problem."
(b) 2018, p. 16, a task with two goals, set aside as "too difficult for us": "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in", C(Q). The same page says what "find" means: "Ideally we would like to find the formula for 𝓑 (and therefore for 𝐁 …)". The case is named: dyadic intervals, every Q.

## Reasons

1. **The constant is not found, and the weakest part decides (rule 3).** For no Q > 1 is there a formula or a closed equation for C(Q), and it is not proved that there is none. Theorem 8 fits a concave function over U(·,Q), that is, over the unknown function itself.
2. **To compute a constant is not to find it.** New since the last vote are bounds as close to C(Q) as one likes, with a proved error (Theorems 6, 7). This is strong, but in common usage such a constant is still unknown. For the Grothendieck constant there is, for each η, "an explicit finite linear program, whose optimum is η-close" to it (Raghavendra and Steurer 2009, abstract). Pisier's survey mentions this work (Section 22) and says: "Its exact value is still unknown!" (arXiv:1101.4195, Section 4). Here C(2) is known up to 1 %.
3. **N033 and N034 are different.** In my report on N034 I used the measure "a characterization from which it can be computed exactly", and by the letter N027 is now close to it. But there the constant comes from an explicit iteration for one function of one variable (error of order 16⁻ⁿ, 45 proved decimals), the extremal splittings are described, and the source of N034 does not ask for a formula. Here every step is an obstacle problem in the plane, the relative error after K steps is of order K^(−1/2), the optimal jumps are not known, and the source wants the formula.
4. **The function alone would not keep me at half.** By Theorem 11 a formula "as in the unweighted case" exists for no Q > 1. This is a real answer, and I do not hold the missing formula against the label. But Theorem 11 says nothing about C(Q).

*Not "disproved":* by Theorem 10 the boundary value problem in differential form leads to another function. The authors do not claim the contrary; they speak of "many roadblocks on this path".

## The earlier votes (29 December: D, E, F, three times half)

| Reason | Removed? |
|---|---|
| "do not even give C(Q) with a prescribed accuracy" (D), "no enclosure that shrinks" (E), "no converging upper bounds" (F) | **Yes**, Theorems 6 and 7 |
| "There is no formula and no equation for it" (D; F the same) | **No.** The condition in Theorem 8 contains B_Q |
| "the optimal jumps are unknown" (D; similar E, F) | **No**; for me not decisive |
| "The exact solution is for another class" (D; similar E, F) | **No** |
| "𝐁_Q in closed form" (record of 22 December) | **Yes**, by Theorem 11, known at the last vote |

**The condition of E is met.** E asked for "at least upper bounds that converge to it with a proved error, for every Q > 1. With this I would vote green". I do not take this condition over: it is the wording of a reader and not of the source (rule 2), and reason 2 speaks against it. For D such bounds were only a reason to "look at the label again". F asked for "an equation or an explicit recursion like the one for C*(Q)"; this does not exist yet.

## Strongest objection against my vote

The wish of the authors is refuted as they printed it: their boundary value problem gives another function, and there is no formula as in the unweighted case. What they want to know about the constant, they say elsewhere: "we wish to understand the order of magnitude" (p. 3), "we are interested just in the dependence of 𝐁_Q on this parameter" (p. 14). This is answered at both ends, and for every Q to any accuracy. If there is no formula, nobody can do more.
My answer: page 16 separates the two things. To find C(Q) is "too difficult for us. So, we use the listed properties of 𝐁 to prove the following estimate from below". The size was the substitute, not the task. And whether C(Q) has a formula is open.

## What is missing, and what would change my vote

For dyadic intervals and every Q > 1, one of these two: (i) a closed equation or recursion for C(Q), with functions of one variable and without B_Q, like C*(Q) = lim r(m) in Theorem 1; (ii) the analogue of Theorem 11 for the function Q ↦ C(Q). With one of them, and Theorems 5 and 11 as they are, I would vote green. Not needed: the pieces of B_Q, sharper numbers.

## For the sheet

- Quote "Ideally we would like to find the formula …" (p. 16; E asked for this already) and, for the other side, the two sentences from pp. 3 and 14. None of them is on the neutral copy.
- The restatement still ends with "or at least construct a supersolution as in (a)". For source (b) this asks for less than the source (so D and F).
- The three upper bounds in the table have one audit only. Small test of my own: the recursion of Theorem 5 on a lattice (floating point; the values are lower bounds) gives C(1.5) ≥ 3.17, C(2) ≥ 4.52, C(3) ≥ 7.30. No conflict with the table.
- I noticed no error. The quotations from §§1.3, 3.2 and from 2015, §4, agree with the arXiv texts.

## How I worked

Order: both sources (TeX and PDF), the neutral sheet, first opinion, then D, E, F, `SHEET_READY.txt`, my report on N034, the check of N033, the two texts on the Grothendieck constant. I took no part in the work on N027. Not opened: the reports of A and C. Not checked: proofs, novelty.
