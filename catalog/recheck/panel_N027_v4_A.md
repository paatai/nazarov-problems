Curated by Paata Ivanisvili

# N027, fourth round, member A (30 December 2026, 14:47 PT)

## Vote: STAYS HALF. About 60 to 40

Theorem 12 is the theorem that I named in the third round as sufficient. I still vote half and say below why.

**Status sentence:**

> partial. Question (a) is solved: an explicit supersolution of the sharp size Q log Q. Question (b), for dyadic intervals: there is no formula of the usual kind, neither for B_Q, for any Q > 1, nor for C(Q) as a function of Q > 1 (computer-assisted in two numbers). Both are characterized, and a recursion gives them with a proved error; the leading terms of C(Q) for Q → 1 and Q → ∞ are known. Open: an exact description of B_Q and C(Q) of another kind, like the one for all filtrations together, or a proof that there is none; a formula for C(Q) for large Q only.

## What is asked, and what is answered

(a) A function that gives "a sharp estimate from above"; "sharp" means the order (p. 1). (b) A task: "to find the function B, as it was done in the unweighted case, and then to find the constant we are interested in"; its "precise formula eludes us". The sheet says "Find B_Q explicitly", the catalogue "determine the exact five-variable Bellman function".

| Asked | State |
|---|---|
| (a) | answered |
| a formula for B_Q as in the unweighted case | answered: there is none, for every Q > 1 (Theorem 11) |
| B_Q itself, explicitly | only on a part of the domain (Theorem 2) |
| one formula for C(Q), Q > 1 | answered: there is none (Theorem 12) |
| C(Q) for a given Q, or for large Q | bounds with a proved error, leading terms; a formula for large Q is not excluded |

## Reasons

1. **"No formula" does not mean "cannot be found".** B\*_Q in Theorem 1 has no such formula either, and the sheet calls it "found explicitly". Three of the authors write "we know B exactly for x ≤ 1" of a function with corners on a dense set (arXiv:2204.01336, p. 4). That function is given by a recursion that reaches exact values on a dense set of points; the recursion in Theorem 5 only converges.
2. **A paper that gives B_Q as Theorem 1 gives B\*_Q would be called the solution of this problem.** No theorem of the sheet excludes it.
3. **Page 1 lists "An explicit description of B_Q" as not answered.** This is what the problem on the sheet asks for (rule 8). A green disk would contradict it.
4. **Theorem 12 works only near Q = 1.** The paper itself studies C(Q) for large Q (p. 3).

## The old votes, reason by reason (rules 4 and 9)

| Reason or condition | Removed? |
|---|---|
| No converging upper bounds (D, E, F); condition of E | **Yes**, Theorems 6 and 7 |
| No formula for C(Q), "and it is not proved that there is none" (B; C similar) | **Yes** for one formula for all Q > 1, Theorem 12. **No** for large Q |
| Conditions of A, B, C: Q ↦ C(Q) is not definable | **Met**, Theorem 12 |
| No equation or recursion for C(Q) without B_Q (A to D; condition of F) | **No.** None is known, and none is excluded |
| "To compute a constant is not to find it" (B; A, C similar); leading terms are not the constant (A, D, F) | **No**; but after Theorem 12 nobody can ask for one formula for all Q |
| "The function is determined, but not described" (D; A, E, F similar) | **No** |
| "Theorem 7 [now 11] is not a negative answer", because B\* has no formula either (F) | **No.** The same can be said of Theorem 12 |
| "The exact solution is for another class" (D; E, F similar) | **No**; a negative answer would not need it |

**My own condition.** I wrote that a recursion for C(Q) in functions of one variable would be enough, and: "A theorem that excludes it would also do, for example that Q ↦ C(Q) is not definable in any o-minimal expansion of the real field." The example was my mistake. This theorem does not exclude such a recursion; the sheet says so after Theorem 12. By the letter my vote would be green now, so I say openly what keeps it at half: reasons 1 and 3. They are old (reasons 2 and 3 of my last report, F's reason 4), and I had not made them decisive. Rules 8 and 9 give them this weight.

**Not reasons for me:** C(2) in closed form (for a single number this has no precise meaning); the two computer-assisted numbers (the auditor confirmed them with own programs and controlled rounding).

## The strongest objection against my vote

The authors ask for a formula. There is none, for any Q > 1; their boundary value problem leads to another function (Theorem 10); and three members named Theorem 12 as sufficient. For the equation of degree five, too, "no formula of the kind that worked before" is the answer, although it says nothing about single equations and other descriptions exist.

*My answer.* There the kind of formula was fixed in advance. Here it was not, and the authors themselves use "exactly" for a function without such a formula. But the objection is good; it is the reason for the 40.

## What is missing, as statements to prove or refute

1. *Positive form.* For every Q > 1 there is a recursion that gives exact values of B_Q, at least on a dense set of points, after finitely many steps, as (r) does for B\*_Q. With this I would vote green; C(Q) would follow as a limit.
2. *Negative form, two statements.* (i) For every Q > 1 the points of Ω near which B_Q is definable (in an o-minimal expansion of the real field) are not dense in Ω; then infinitely many pieces with formulas do not suffice either. (ii) C is not definable on any interval (Q₁,Q₂) ⊂ (1,∞). With both the answer "no" would be much stronger, and I would look at the label again.

## For the sheet

- Page 1, "the next term there oscillates", is not exact, nor is the sentence after Theorem 12. With L = log₂(1/(Q−1)) formula (b) gives C(Q) = 2Q + (1/6)(Q−1)²(L² − 2L log₂L + 2L·P(Λ) + o(L)). The next term does not oscillate; the one after it does.
- Page 1 should say that a formula with a periodic function of log(Q−1), for example a sine, is not excluded.
- In "What is not answered", replace C(2) by statement 2 (ii).
- If the panel decides for green, the label should say "no formula of the usual kind", not only "solved", and page 1 must keep the list of what is not answered.

## How I worked

Order: both sources (page images), four tests, sheet, catalogue, statements, closing remarks of the audits, the paper of 2022; own opinion, half, 65 to 35 (14:42 PT); then the six old reports. The task file names the main old reasons, so I knew these before. Not opened: the reports of B and C of this round, the printed article. Not checked: the proofs. If the running second proof of the second number finds an error, my vote stays, but the status sentence changes.
