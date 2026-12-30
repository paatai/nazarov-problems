Curated by Paata Ivanisvili

# Panel member A: N034 (the Bellman function 𝔹 of the Chang–Wilson–Wolff theorem on (1,√3))

29 December 2026, PT. Started 19:13; own first opinion 19:17, before other records on N034 were looked up; final 19:21. Reports of members B and C not opened. No earlier panel voted on N034.

## Vote: GREEN solved

Confidence about 85 to 15. The words "computer-assisted", "no closed formula" and the credit to Eriksson must stand in the status text.

**Status sentence.** "Solved: 𝔹 is determined at every point of (1,√3). There are disjoint intervals ("arcs") with dense union, labelled by the dyadic numbers s > 0. On each arc 𝔹(x) is the maximum of ½(𝔹(a)+𝔹(b)) over the pairs a < b with M(a,b) = x whose end points lie in the two neighbouring arcs; for an integer s, a lies in the arc before it (or a = 1) and b > √3, where 𝔹 = cΦ. This describes all extremal splittings. At the other points there is none, and 𝔹 is the limit of the same recursion with error at most C·16^(−n). It is a construction of the same kind as the suspension bridge of the source on [0,1], and no closed formula. The proof is computer-assisted. The constant c and infinitely many values were found first by L. Eriksson (working paper, 26 December 2026)."

**What the authors write.** A remark on the state of knowledge, with one named case, the interval: "we know B exactly for x ≤ 1, know it up to an absolute constant factor for x ≥ √3 and do not have any clear idea about what B may be between 1 and √3" (arXiv:2204.01336, p. 4, end of Level 1).

## The four points

1. **What "exactly" means in the source.** On [0,1] the function is "calculated exactly" (abstract). There 𝔹 = 1 − A⁻¹, where A is defined on the dyadic numbers by A(t) = M[A(t⁻),A(t⁺)] and then extended by continuity. So explicit values and extremal functions are given only at countably many points x; everywhere else 𝔹(x) is a limit. Theorem A has this form and gives more: explicit rules on whole intervals, uniqueness of the splittings, and a proof that there are no others. The project has used the same standard for N033: there "a characterization from which it can be computed exactly", a limit with error 16^(−n), counts as solved.
2. **The points outside all arcs.** They are the majority: the arcs cover only about 4–5 % of (1,√3) (numerically). 𝔹 is determined there. It equals sup_s H_s(x), where the functions H_s are built by the recursion on larger intervals, without knowing the arcs. It is also computable: the error is at most C·16^(−n). C is absolute but not computed; this is a gap in convenience, not in the description. *Own test*, with a program that I wrote from the statements only (floating point, evidence only), at x = 1.05, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, all outside the arcs: level 1 is already correct to about 10⁻⁵, the corrections shrink by a factor of 7 or more per level (16 on average), and level 6 agrees with the table of the constructor to 10⁻¹¹.
3. **The computer.** The source's own theorem on [0,1] is computer-assisted. Theorem A rests on inequalities certified in ball arithmetic. The constructor, the auditor and the blind reader each wrote their own programs; I compared the main ones, and they share practically no lines. For the main part all three use the same ball library (Arb); the four-point inequality was also certified without it. The blind reader's proof takes another route at two central steps (the four-point inequality and the global inequality), so the theorem does not hang on the fixes F1–F12 of the audit. From the source it uses only facts proved there without a computer.
4. **The constant c.** The remark is about 𝔹 between 1 and √3; c is N033. Theorem A needs c and has its own proof of the value (item 6). Eriksson has priority for c, the contact points a_i and the majorant. He writes that he leaves "the full pointwise identification of B between the contact levels open"; this is what Theorem A adds. I found no newer text on it (his page and a web search, today).

## Earlier reasons for "partial" (sheet and log; no panel)

| Reason | Do the new results remove it? |
|---|---|
| Sheet: "No formula for 𝔹 on (1,√3) is obtained." | **Yes**, in the sense of the source (point 1). A closed formula is still missing, as it is on [0,1]. |
| Sheet: open is "a rigorous description of the extremal splittings there" | **Yes**, completely (items 2 and 3). |
| Sheet: open is "part (C) without the computer-assisted identity" | Not needed: (C) is an older two-sided bound. Theorem A does not use the identity on [0,1]. |
| Log, 29 December, 09:20: "between the points it is open, so the sheet stays partial" | **Yes.** |

The restatement on the sheet ("give a formula, or describe the extremal splittings") does not ask for less than the source; its second form is answered in full.

## Strongest objection against my vote

The authors might not accept the proof by their own standard. They "allow only algebraic symbolic manipulation of rational functions and basic integer arithmetic" (p. 2), and at the end they reject a numerical comparison because it "doesn't hold up to our declared standards" (p. 38). Our certificates contain logarithms and the error function. They may also find the rule less transparent than theirs: every step needs a maximum, and the end points of the arcs have no formula. My reply: this concerns the kind of proof and its elegance. Ball arithmetic gives rigorous bounds, not approximate values, and no part of the interval is left undescribed.

## If the panel decides "half"

I can name no definite statement of the source that is still undecided. Missing could only be a closed formula, which the source does not have on [0,1] either, or a proof without certified computation, which it does not ask for.

## Before the disk changes

(i) The sheet still says "partial answer: no formula" and lists the splittings as open; header, answer and "Open" must be rewritten. (ii) The credits of the audit (F11) must be on the sheet: Eriksson's weights P and R, the contact chain, c, the limit ratios; the source's induction on dyadic levels. (iii) Only the positions of the first three integer arcs are certified; the digits of the other end points are numerical. (iv) The paper is not finished; the status text should say so. I did not check the proofs again and noticed no error.
