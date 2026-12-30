Curated by Paata Ivanisvili

# Status panel, member D: N027 (the Bellman function 𝐁_Q of the weighted weak-type estimate)

29 December 2026, report of 21:44 PT. Read before my first opinion: `SHEET_READY.txt`; the two sources (a) arXiv:1506.04710, Sections 1, 3, 4, and (b) arXiv:1612.03958, Sections 1.3 and 3.1–3.3; Section 1 of the new sheet (md5 dd9a015c…). Read after it: the theorems on the sheet, `header_solved.tex`, `catalog/recheck/`, the judgements of the three auditors, and, for the standard used there, the panel reports on N034. No earlier panel voted on N027. I did not open the reports of E and F.

## Vote: STAYS HALF

**What the authors ask.** (a) A function: "It is left to find our 𝔹 to have a sharp estimate from above in A₁ problem." (b) A task with two named parts, for dyadic intervals and every Q: "to find the function 𝐁, as it was done in the unweighted case, and then to find the constant we are interested in", C(Q) = sup{…}. "However for now this task is too difficult for us."

**Status sentence that I would print.** "partial: question (a) is solved (an explicit supersolution of the sharp size Q log Q). In question (b) the function and the constant are found exactly for all dimensions together (arbitrary filtrations). For the dyadic intervals of the source, 𝐁_Q is characterized as the least solution of an ordered system of obstacle problems, with a recursion that converges to it with an explicit error, and it has no finite formula of the usual kind; the leading behaviour of C(Q) is found for Q→∞ (and for Q→1, as soon as the second proof exists). Open: C(Q) for a given Q>1, and a description of the pieces of 𝐁_Q."

## Reasons

1. **The constant is not found; this decides (rule 3).** For dyadic intervals C(Q) is not known for a single Q>1. There is no formula and no equation for it. The proved facts do not even give C(Q) with a prescribed accuracy: 2Q < C(Q) < C\*(Q), and lower bounds C_K → C(Q) without a rate; no upper bounds that converge (Theorem 5(c) and "What remains open").

2. **The behaviour at both ends is not what the authors set aside.** They separate the two things themselves: to find C(Q) is "too difficult for us. So, we use the listed properties of 𝐁 to prove the following estimate from below". The limits are the best form of such an estimate, not the constant.

3. **The function is determined, but not described.** Theorem 5 is a real step: 𝐁_Q is fixed on the whole domain, up to Q(Q−1)/K after K steps. By Theorem 7 there is no finite formula, so I do not hold the missing formula against the label. But Theorem 1 shows what an answer without a finite formula looks like: one equation for one function r of one variable, the optimal jump at every point, exact values after finitely many steps. For d = 1 the pieces, their boundaries and the optimal jumps are unknown.

4. **The exact solution is for another class.** Function and constant of Theorem 1 differ from those of the source for every Q>1, and already in the leading term (2 against 4/(8−e) = 0.757…).

5. **Comparison with N034**, which became green with "complete description, no closed formula". There the authors' own meaning of "exactly" was a dyadic recursion, all extremal splittings were described, the values had two-sided bounds, and no constant was asked. Here the authors mean a formula ("Ideally we would like to find the formula for B"), the optimal jumps are unknown, the constant has only lower bounds that converge, and the constant is asked explicitly.

*Not "disproved":* by Theorem 6 the boundary value problem in differential form does not lead to 𝐁_Q. But the authors never claimed that it does; they speak of "many roadblocks on this path".

## Strongest objection against my vote

The authors wanted a formula, and there is none. They named a route, and it leads to another function. Then a characterization with a convergent scheme is the best possible answer, and it is given. Moreover they write (p. 14): "in fact we are interested just in the dependence of B_Q on this parameter", and this is answered by the exact leading terms at both ends. For the function alone I could almost accept this. But Theorem 7 says nothing about C(Q), Theorem 1 shows that more than a characterization is possible, and a green disk would tell the reader that C(Q) is known. The proposed header "solved" itself ends with: "An explicit description of the pieces of 𝐁_Q, and a formula for C(Q) for a given Q, are not known." These are the two things that source (b) asks for.

## Earlier judgements (no panel)

| Reason for "partial" | Removed by the new results? |
|---|---|
| Reverse audit, 22 December (grade K): missing is "𝐁_Q in closed form" | **Yes**: no finite formula of the usual kind exists (Theorem 7). I do not use this reason. |
| The same: "and C(Q) for a given Q" | **No.** |
| Auditor 1: "For the source C(Q) is not known for a single Q > 1"; auditor 2: "open: an explicit (necessarily non-finite) description of 𝐁_Q for d = 1 and the exact C(Q)" | **No.** Theorem 5, found later, gives only lower bounds for C(Q) that converge, and no description. |
| Auditor 1: 𝐁_Q is known on the set of Theorem 1 [now Theorem 2], "not on the rest of Ω" | **In part**: now characterized and approximated on all of Ω, not described. |
| Auditor 3 (after Theorem 5): "It is not yet '𝐁_Q found'" | **No.** |

## What exactly is missing for green

1. C(Q) for dyadic intervals and every Q>1: a formula, or an equation like C\*(Q) = lim r(m) in Theorem 1. The least that would make me look at the label again are two-sided bounds for C(Q) that converge with a proved rate.
2. A description of 𝐁_Q at the level of Theorem 1: the optimal jump at every point and the boundaries of the pieces; infinitely many pieces are allowed.

*A hint for the bounds in item 1 (heuristic, not proved, not checked by anybody).* It would be enough to show U(0,−c,Q) ≥ ρ(Q)·(C(Q)−c)² for c < C(Q), with an explicit ρ(Q) > 0. Then Theorem 5(b) gives C(Q) ≤ C_K + (Q(Q−1)/(ρ(Q)K))^{1/2}. Why it should be true: −c·(d/dc)U(0,−c,Q) is the cost E|φ|ω of an extremal, and an extremal has to push the unused part of the weight from the level −c to a level below −C(Q), which costs at least const·(C(Q)−c). The step to be proved is that a fixed part of the weight stays unused.

## Remarks

- Rule 2: the restatement on the sheet ends with "or at least construct a supersolution as in (a)". For source (b) this asks for less than the source.
- State of the checks on the sheet (21:12 PT): Theorem 3(a), (b), Theorem 3(c) for d ≥ 2, and Theorem 6 have no blind proof yet. Until they have one, the status text should not count them as verified. My vote does not depend on them.
- No mathematical error noticed. The quotations (a), (b) and of Section 1.3 on the sheet agree with the arXiv texts.
