Curated by Paata Ivanisvili

# Panel, member C: N027, fourth round

30 December 2026, 14:48 PST. Own opinion written at 14:42 PST (half, 55 : 45), after the two sources (arXiv versions and the printed article), the neutral copy (md5 ec46c098…) and the catalogue; I remembered the main reason of my last vote. Read afterwards: the verdicts and closing remarks of both hostile audits, the tables of both blind reconstructions, the six earlier votes. Not opened: the reports of A and B of this round, the proofs.

**Conflict of interest.** In my last report I named Theorem 12 as a theorem that would change my vote, and I gave the hint on a periodic term on which its proof rests. I took no part in the proof.

**What the sources ask.** (a) An explicit supersolution. (b) A task of construction with two goals, for dyadic intervals and every Q > 1 (arXiv version, p. 16): "to find the function **B**, as it was done in the unweighted case, and then to find the constant we are interested in", C(Q). "Find" means a formula; the function is one "whose precise formula eludes us" (p. 4). The statement on the sheet (rule 8): "Find **B**_Q explicitly […] and compute C(Q) from it"; in the catalogue: "determine the exact five-variable Bellman function".

## Vote: STAYS HALF, about 55 : 45

**Status sentence that I would print.** "Partial. Question (a) is solved. Question (b), dyadic intervals: for no Q > 1 does **B**_Q have a formula of the usual kind, and C(Q) as a function of Q has none on any interval (1,1+ε) (computer-assisted in two numbers). **B**_Q is the least solution of an ordered system; **B**_Q and C(Q) can be computed with a proved error for every Q, and the leading terms of C(Q) for Q → 1 and Q → ∞ are known. Open: an explicit description of **B**_Q (its pieces, the optimal jumps) and an equation for C(Q) that does not contain **B**_Q. For all dimensions together both are known."

## Question 1: is it answered?

(a) yes. For (b) there are three meanings of "find":

| Meaning | B_Q | C(Q) |
|---|---|---|
| a formula, as in the unweighted case | excluded for every Q > 1 (Theorem 11) | excluded as a function of Q (Theorem 12) |
| a well-posed problem and an algorithm | given (Theorem 5) | given (Theorems 6 and 8) |
| an explicit description of another kind | neither given nor excluded | neither given nor excluded |

**The third line decides my vote.** The sheet itself shows such a description. For all dimensions together it has "the exact function and the exact constant" (title of Section 3.1), by one function r of one variable, "where finitely many steps give exact values". This **B**∗ has no formula of the usual kind either (Theorem 11(c)), and still the sheet calls it "explicitly known". For d = 1 it says that an explicit description of the pieces "is not excluded; it is not known". Three of the four authors use the word in this sense, too: a Bellman function whose derivative jumps on a dense set "is calculated exactly" (arXiv:2204.01336, abstract; A quoted this). If somebody finds **B**_Q in this way, everybody will say that he has solved the problem of the source. So it is not solved now.

## Question 2: the old objections, one by one (rules 4 and 9)

| Objection | Removed by a theorem? |
|---|---|
| D: the facts "do not even give C(Q) with a prescribed accuracy" (similar E, F) | **Yes**, Theorems 6 and 7 |
| Record of 22 December: "B_Q in closed form" is missing | **Yes**, Theorem 11 |
| All six: no formula for C(Q), and it is not proved that there is none | **Yes** for a formula in Q, Theorem 12. Not for a formula that holds only for large Q |
| All six: no equation for C(Q) without B_Q (for E converging bounds were enough) | **No** |
| A: "The function is characterized, not described." (similar D, E, F) | **No** |
| F: B∗ "has none either. So it does not show that B_Q cannot be described" (similar A, D) | **No.** The same now holds for Theorem 12 and C(Q) |
| D, E, F: the exact solution is for another class | **No** |

*The conditions for green.* Those of A, B and C are met by Theorem 12, that of E by Theorems 6 and 7. Not met are those of D ("a formula, or an equation like C∗(Q) = lim r(m)", and a description of **B**_Q) and of F ("an equation or an explicit recursion like the one for C∗(Q)").

**My own word.** I wrote: "With this theorem I would vote green". The theorem is there, and I do not follow my word. I had put an "or" between the equation and the theorem, because I took the theorem for a proof that one cannot have more. That was a mistake. F's argument, which I had read and set aside, shows that it is no such proof, and rule 9, which is new, does not allow me to outvote it. By rule 2 alone I would vote green.

**What Theorem 12 means for (b).** (i) Q near 1 is enough to exclude one formula for all Q. A closed form of a single number such as C(2) is not what the source wants: "we are interested just in the dependence of **B**_Q on this parameter" (p. 14). (ii) It does not reach large Q, the range of the source's own Theorem 1.1 (Q ≥ 4). And it excludes only formulas without endless oscillation: 2Q + Qκ²(Λ + c₀ + c₁ sin 2πΛ)²/6 is not definable either, but it is a formula. I had accepted both limits when I wrote the hint, so they do not carry my vote. (iii) That two numbers are computer-assisted is no objection for me, if the label says so.

## Strongest objection against my vote

The authors want "the formula", "as it was done in the unweighted case". It is proved that there is none, for the function and for the constant. "Explicit in a wider sense" is not their word in this source, and no theorem can ever exclude it; so with my measure a negative answer would never count. And four of the six earlier readers, I among them, now have what they asked for.

*My answer.* A task of construction may stay half until somebody constructs. The wider sense is not mine: "explicitly" stands in the statement on the sheet, and the sheet uses the word for **B**∗. But the objection is good. Therefore I am only at 55, and by rule 10 a doubt of this size means half.

## Question 3: what is missing

For d = 1 and every Q > 1 an answer at the level of Theorem 1: explicit equations for finitely many functions of one variable, without **B**_Q, that can be solved step by step and give C(Q), as C∗(Q) = lim r(m), and the optimal jump at each point. The part on C(Q) is the decisive one, because the constant is what the authors are "interested in". For A, B and F it would be enough, with **B**_Q as it is now, and I expect that I would follow them.

On the negative side there is a precise statement that somebody could prove or refute: *C is not real-analytic on any interval in (1,∞).* It would exclude formulas with periodic terms, too, and for every range of Q; but it would not remove the objection of A, D and F.

*If the majority votes green,* the label must not be "solved" alone. It has to say "no formula of the usual kind", "computer-assisted in two numbers", and the three points of "What is not answered" in the same paragraph.

## Noticed

1. *State of the checks at 14:43 PT.* For the second number (P ≤ 1.26915) the blind reconstruction has the verdict "NOT DECIDED at this level" and asks for the data. This is no error, but Theorem 12 needs the number. Today it rests on the constructors' certificates and on the hostile auditor's own strict program.
2. Page 1 should say that formulas with a periodic term are not excluded. Now this stands only after Theorem 12.
3. The catalogue still lists as open whether Q ↦ C(Q) is definable.
4. I noticed no error.
