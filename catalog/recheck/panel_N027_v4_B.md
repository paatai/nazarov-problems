Curated by Paata Ivanisvili

# Panel, member B: N027 (the function B_Q and the constant C(Q)), fourth round

30 December 2026, first opinion 2:42 PM PT, report 2:47 PM PT. File: `problem_neutral.tex`, md5 ec46c098….

## Vote: STAYS HALF. About 55 to 45

The first opinion, written before I opened the six earlier votes again, was the same. By the letter of my last report I should vote green; below I say why I do not.

**Status sentence that I would print.** "Partial. (a) is solved: an explicit supersolution of the sharp size Q log Q. (b), dyadic intervals: a formula of the kind known in the unweighted case does not exist, neither for the function B_Q (for any Q > 1) nor for Q ↦ C(Q) (already near Q = 1; computer-assisted in two numbers). Both can be computed for every Q > 1 with a proved error, and the leading terms of C(Q) for Q → 1 and Q → ∞ are known. Open: an exact description of another kind, as it is known for arbitrary filtrations (the optimal jump at each point; a recursion for C(Q) without B_Q), and whether C has a formula for larger Q only."

## What the authors ask

(a) An explicit function: answered. (b) arXiv, p. 16: "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in". "Find" means "find the formula" (pp. 4, 16). The printed article, which I had not read before, has only: "Ideally we would like to find the formula for B" (p. 2095).
The sheet (rule 8): "Find B_Q explicitly … and compute C(Q) from it."

## Reasons

1. **"No tame formula" does not mean "cannot be found".** Three of the authors write about a dyadic Bellman function with "jumps of the first derivative at a dense subset" that "it is calculated exactly" (arXiv:2204.01336, abstract). Such a function is not definable in any o-minimal structure. And our Theorem 1 finds B\*_Q and C\*(Q) by a recursion for one function, although B\*_Q has no usual formula (Theorem 11(c)). So Theorems 11 and 12 say what the answer does not look like. They do not show that there is none.
2. **The sheet lists as not answered what it asks for:** "An explicit description of B_Q: its pieces …, their boundaries, the optimal jump at each point." I could not defend "solved" above this line (rule 10).
3. **Theorem 12 lives near Q = 1.** It excludes a formula for all Q > 1. The authors are interested in large Q; there nothing is known about a formula.

*No reasons for half:* a single number such as C(2) (whether it has a "closed form" is no precise question); the computer (two certificates by different methods, and an auditor with controlled rounding).

## My own condition

A, C and I had all named this theorem. I wrote: "the analogue of Theorem 11 for the function Q ↦ C(Q)" would turn my vote, and "Not needed: the pieces of B_Q". It is there. I do not follow my own word for two reasons. (1) I had taken non-definability for a proof that one cannot have more. F had already written why this is wrong: "it does not show that B_Q cannot be described". I had his report before me and passed over it; that was my mistake. (2) Since then rule 9 is in force: the objections of D and F must be removed by a theorem. I had only called them "not decisive".

## The earlier objections (rule 9)

| Objection | Removed by a theorem? |
|---|---|
| No "prescribed accuracy" (D), "no converging upper bounds" (F; E) | **Yes**, Theorems 6, 7. E's condition for green is met since this morning |
| No formula for C(Q), and none excluded (all six) | **Yes** for Q ↦ C(Q), Theorem 12. **No** for larger Q only |
| No equation for C(Q) (all six) | Usual equations: **yes** near Q = 1, also implicit ones (C is continuous, so it would be one of finitely many definable branches). For "an equation like C\*(Q) = lim r(m)" (D): **no** |
| To compute C(Q) is not to find it (A, B, C) | Weaker now: there is a reason why nobody has a formula |
| "The function is determined, but not described" (D; similar A, E, F) | **No** |
| The theorem on formulas "does not show that an exact description is impossible" (A; F the same) | **No** |
| The exact solution is for another class (D, E, F) | **No**; it shows that more is possible |

## Strongest objection against my vote

The authors want the formula, and there is none: for B_Q at every Q > 1, for C as a function of Q. Their boundary value problem has another solution (Theorem 10). So the plan fails at every step by a theorem, and what can be had instead is given for every Q. "Find the formula" is solved by a proof that there is none, as for the equation of degree five. And a reader whose condition is met should not set a new one.
My answer: reasons 1 and 2, and rule 10. I would not call a green vote wrong.

## What is missing

A proof of one of these two statements would turn my vote (d = 1, every Q > 1):
- **(i) The constant.** C(Q) is given by a recursion or an equation for functions of one variable that does not contain B_Q, like C\*(Q) = lim r(m). (All six earlier votes named it.)
- **(ii) The function.** Up to a closed set without interior points, the square (0, C(Q))² consists of countably many open pieces, finitely many near each inner point. On each piece the best jump in Proposition 4 is a real-analytic function of the point, or no jump is needed; and a recursion gives each piece from earlier ones.

The simplest guess for (ii), "the best jump always doubles a coordinate", looks false. Own lattice test for Q = 2 (floating point, three grids): the best jumps from (a,b) to (a,b±e) have e/b between about 0.2 and 1.

## For the sheet and the label

1. **State of the checks.** The blind reader has closed the second number, P(log₂ 7/4) ≤ 1.26915, as "NOT DECIDED at this level" (file of 2:43 PM PT): no error, but no second proof. Theorem 12(a) needs this number. "It is in work" must be changed, and "passed blind reconstruction" may not be printed for Theorem 12.
2. Page 1 should say that formulas with sin or the integer part of an unbounded argument are not excluded. By Theorem 12(b) the second term at Q = 1 contains a periodic function of an unbounded argument.
3. Quote "calculated exactly" next to Theorem 11 (A asked for it).
4. If the majority votes green, the first words must be "no formula exists", not "found", and the open points above belong in the same sentence.

No error noticed.

## How I worked

Order: both sources and the printed article, statements on the sheet and in the catalogue, neutral sheet, closing remarks of the audits, verdicts of the reconstructions, first opinion; then A to F and the abstract of 2204.01336. Not blind: I voted this morning. Not opened: the reports of A and C of this round. I followed the step from two phases to "not definable" by hand. Not checked: the other proofs, novelty.
