Curated by Paata Ivanisvili

# Panel member E: N027 (Bellman function of the weighted weak-type estimate)

Tuesday 29 December 2026, 21:38 PT. Sheet: `integration/n027`, md5 dd9a015c.... First opinion fixed at 21:33 PT, before any earlier opinion on N027 was looked for. `SHEET_READY.txt` also contains the auditors' recommendations ("partial"); I had seen these lines by then.

**VOTE: STAYS HALF.**

## 1. The source
Both sources were opened (arXiv:1506.04710, end of Section 4; arXiv:1612.03958, Sections 1.1, 1.3, 3.2); the quotations on the sheet are exact. **What the authors ask: an open task with two named goals.** Source (b): "to find the function **B**, as it was done in the unweighted case, and then to find the constant we are interested in: C(Q) = sup ...". The case is named: "a standard dyadic filtration [...] on R", so d = 1.

"As it was done in the unweighted case" means a formula. Not on the sheet, but in the same Section 3.2: "Ideally we would like to find the formula for 𝓑 (and therefore for 𝐁 [...])", where 𝓑 is **B** at x_2 = -1, x_5 = 1; and in Section 1.3: "whose precise formula eludes us".

Source (a), a supersolution of the sharp size, is solved. By rule 3 the label is that of (b).

## 2. Reasons for the vote
1. **The constant is not found, for no Q > 1.** It is the second goal, in the authors' words the one they "are interested in". For d = 1 the theorems give 2Q < C(Q) < C*(Q), that is 4 < C(2) < 6.77 (the second number computed, not certified), and the leading terms at both ends.
2. **Theorem 5(c) does not change this.** Lower bounds that converge to C(Q) without a rate follow from the definition: take the supremum over step functions of finite dyadic depth N and let N tend to infinity. New would be upper bounds that converge, or an equation. The sheet says that it has neither.
3. **The function is characterized, not described.** Theorem 5 is a strong result: least solution of an ordered system, two-sided error Q(Q-1)/K. But the optimal jump at a given point and the pieces are unknown outside the set of Theorem 2.
4. The complete answer (Theorem 1: function, optimal jumps, constant) is for all dimensions together. This is not the case that the source names, and the constants differ already in the leading term for large Q (2 against 0.757, times Q log Q).

**Comparison with N034**, which three members made green today without a closed formula. There the source did not ask for a formula; its own answer on [0,1] is a recursion; all extremal splittings were described; and values can be enclosed from both sides. Here the source asks for a formula, the optimal jumps are not described, and C(Q) has no enclosure that shrinks. Theorem 1 would pass the test of N034; the case d = 1 does not.

## 3. The strongest objection against my vote
Theorem 7 proves, for every Q > 1, that a formula "as in the unweighted case" does not exist, and Theorem 6 that the boundary value problem, taken literally, leads to another function. So the hope of the source is refuted, and an exact characterization with a convergent recursion is the best answer one can expect. For the *function* I find this nearly convincing; alone it might carry a green vote. But Theorem 7 says nothing about C(Q) (the sheet: "Nothing is said about C(Q)"). So a formula or an equation for the constant is not excluded; it is only not known.

## 4. Earlier opinions
No file `panel_*.md` mentions N027. The reverse audit of 22 December (`reverse_audit_1.md`) gives as missing in (b): "B_Q in closed form and C(Q) for a given Q".
- "B_Q in closed form": **removed** as a demand by Theorem 7. I do not replace it by a weaker one; point 3 above is only a supporting remark.
- "C(Q) for a given Q": **not removed.** My vote rests on this reason.

## 5. Status sentence that I would print
"partial --- Question (a) is solved. For all dimensions together the function and the constant are found. For the dyadic intervals of the source B_Q is characterized as the least solution of an ordered system, with a recursion of explicit error, and has no finite formula of the usual kind; the constant C(Q) is known only at both ends, not for a given Q."

The present header says this. The alternative header "solved" ends with: "An explicit description of the pieces of B_Q, and a formula for C(Q) for a given Q, are not known." This contradicts its first word.

## 6. What is missing for green
**The constant for d = 1:** an equation or recursion for C(Q), or at least upper bounds that converge to it with a proved error, for every Q > 1. With this I would vote green, with "no closed formula" in the label.

A possible way (a suggestion, not proved): in the coordinates of the sheet C(Q) is the first zero of c -> U(c,c,Q). A bound U(c,c,Q) >= delta (C(Q)-c)^2 for c < C(Q), with explicit delta(Q), together with Theorem 5(b) would give such upper bounds. For Q = 1 one has U(c,c,1) = (2-c)^2/4. For the function of Theorem 1 the formulas indicate a power between 1 and 2 (my heuristic computation; 1.54 for Q = 2), so such a bound looks plausible.

## 7. Remarks
- Blind proofs are still missing for Theorem 3(a),(b), Theorem 3(c) for d >= 2 and Theorem 6. My vote does not depend on them.
- Please quote the sentence "Ideally we would like to find the formula [...]" on the sheet; it says what "find" means.
- I did not check the proofs again and noticed no error. The reports of D and F were not opened.
