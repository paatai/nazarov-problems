Curated by Paata Ivanisvili

# N054: solved or partial? Vote of reader 3 of 3

FINAL, 22 December 2026, 09:08 PT. Read: the sheet; Jaye–Nazarov, arXiv:1409.8556, pp. 3–4; Melnikov–Poltoratski–Volberg (MPV), published version, pp. 290, 297, 306; the constructor's report, the supplement, the audit; verdicts and remarks of both reconstructions. Not opened: the other two votes, the logs. I take the mathematics as verified.

## Vote: PARTIAL. Certainty: about 65 %

| Class and source | Proved | Is the question answered? |
|---|---|---|
| Positive measures on a line. MPV p. 306: "Which comb-like domains correspond to reflectionless measures?" | Criterion (T) for the domain; a formula with one side condition (Theorem 3) | **Yes, completely** |
| Complex measures without atoms. MPV p. 290: "A full description of this class … remains an open problem" | A Borel set carries one if and only if it is not purely unrectifiable; they are the norm limits of explicit ones (Theorem 1, Corollary 2) | **Yes, in the sense of approximation**, and only with these words |
| Positive measures in the plane, atoms allowed. Jaye–Nazarov p. 4: "The full characterization of them is still unknown" (same page: "measure" means non-negative measure) | Without atoms: limits of positive explicit solutions after small motions of the plane (Theorem 5) | **Not fully**: which sets carry such a measure is not known |

The sheet quotes the third source, and its restatement covers all three classes. So the third line decides.

## Reasons

1. **The geometric part is missing.** C(ν) = 0 is a pair of real equations, and a positive density is one real unknown. On a line one equation holds automatically; off a line it is a condition on the set. Theorem 5 does not describe these sets: its explicit measures live on other sets, and this cannot be avoided (Proposition M of the audit, one check). The restatement on the sheet also asks which conditions force ν = 0. For complex measures without atoms this is known (a purely unrectifiable carrier); for positive ones it is the missing part.
2. **Specialists call such a theorem an approximation result.** Theorems 1 and 5 say that the solutions on finitely many arcs are dense, and that limits of solutions are solutions. Poltoratski, an author of MPV, and Remling have such a theorem for Jacobi matrices, also with "if and only if" (arXiv:1005.2149, Theorem 1.1); their title is "Approximation results …". From an answer MPV expect a "geometric description" (p. 306). They write "basically the full answer" once (p. 297), where a set of finite perimeter determines the measure.
3. **Equal treatment.** N010 ("How can one characterize measures …") is partial although there are criteria, because they need an auxiliary function. N060 ("full description of the reflectionless measures") is partial although product measures have a variational characterization. N157 and N167 are solved; there the criterion is a condition on the given object itself.

**Strongest objection.** Theorem 5, with Theorem 1(b) for atoms, is a necessary and sufficient condition for exactly the class of Jaye and Nazarov, without further hypotheses. The source does not say that it wants the sets, and the audit found no definite question in the literature that is still unanswered. The missing statement below is my wording.

**What would change my vote.** If the panel takes MPV p. 290 (complex measures) as the question of the sheet: SOLVED, in the sense of approximation. Otherwise a condition on the set, already for finite unions of C¹ arcs, or a proof that there is none.

## What must be named as open

* **Missing statement:** for which countably 1-rectifiable Borel sets E is there a positive g ∈ L¹(H¹|_E), g ≠ 0, with C(g H¹|_E) = 0 almost everywhere on {g > 0}? Known: sets of positive length on a line and their preimages under non-constant polynomials carry such a measure; on the boundary of a convex set it must lie on a line. (Own remark, checked by nobody else, not used for the vote: a real-analytic arc carries one only if it is a line segment; proof in `panel_N054_3_remark.md`.)
* No parametrization of the weights on a given set is known, except on a line and on one Lipschitz graph.
* Theorem 5 for positive measures with atoms has one check only (Remark A of the audit).

## Text for the sheet

*PARTIAL:* "Partial: settled for positive measures on a line (this answers the question of MPV, p. 306) and, in the sense of approximation, for complex measures; for positive measures in the plane there is a limit theorem, and it is open which rectifiable sets carry them."

*If the majority votes SOLVED,* I can accept this, both sentences in the same line: "Solved in the sense of approximation, not by a parametrization: a complex measure without atoms is a solution if and only if it is a norm limit of explicit algebraic solutions on finitely many arcs, and a positive one if and only if it is such a limit of positive explicit solutions after small Lipschitz motions of the plane. Which rectifiable sets carry positive solutions is open."

*Disclosure.* For the format I opened `panel_3.md` (earlier panel, twelve other problems, nothing on N054), although the rules name this file among those not to be read.
