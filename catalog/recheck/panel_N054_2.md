Curated by Paata Ivanisvili

# Panel vote on N054, reader 2 of 3

Tuesday 22 December 2026, started 08:54 PT, final 09:03 PT. I have not read the votes of the other two readers and have not talked to them.
*Read:* the sheet, `constructor_A.md`, `supplement_A.md`, `audit_hostile_A.md`, the verdict tables of both blind reconstructions, the paragraph on N054 in `reverse_audit_1.md`. *Sources opened:* Jaye–Nazarov [JN] (arXiv version, end of Section 1, Section 2); Melnikov–Poltoratski–Volberg [MPV] (published version, pp. 289–291, 306); Tolsa–Verdera (published version, pp. 479–480); for comparison Poltoratski–Remling, arXiv:1005.2149 (Introduction). The proofs are taken as verified.

## Vote: PARTIAL. Certainty 70 %.

| Problem | What the source asks | Kind | Status | Exact missing statement | Strongest objection to my vote |
|---|---|---|---|---|---|
| N054 | A full characterization of the finite measures ν on ℂ with C(ν) = 0 ν-a.e. | open-ended, no yes/no question | **PARTIAL** (the question of [MPV, p. 306] alone: **SOLVED**) | Which countably rectifiable sets carry a non-zero *positive* solution without atoms? | For *complex* measures without atoms, the class of both papers that [JN] cite, Theorem 1 is an equivalence without hypotheses and the carriers are known exactly |

## Reasons

1. **The theorems say how solutions look, not which measures are solutions.** By Theorems 1 and 5 there is nothing beyond limits of algebraic solutions. But for a given measure off a line the only tests are still the equation and the jump condition for (𝒞ν)², which is the equation again. A closure theorem is the weakest form of a "full characterization", and the sources do not ask for that form. In [MPV] "description" means *geometric* description wherever it is explained: abstract ("a partial geometric description"), p. 291 ("we attempt a geometric description"), p. 306 ("An answer would give a geometric description").
2. **Specialists call such a theorem an approximation result.** The model on the line is from 2011: a Jacobi matrix is reflectionless on B if and only if it is a (weak) limit of periodic ones with spectra P_n, |B Δ P_n| → 0 (Poltoratski–Remling, Theorem 1.1). Poltoratski is also an author of [MPV]. The paper is called "Approximation results …", and the easy direction is stated "for completeness"; it is not presented as a characterization.
3. **The gap is in the literal class of the source.** In [JN] a measure is non-negative by convention. For complex measures without atoms the question "when does C(ν) = 0 force ν = 0?" (it is in the restatement on our sheet) has a final answer: exactly on purely unrectifiable sets. For positive measures there is none, and Theorem 5 cannot give one, because the motions remove the geometry of the carrier. That there is geometry to explain is shown by this remark (mine, checked by nobody else): let ν ≥ 0 be a solution without atoms on a compact subset of a real-analytic arc Γ with unit tangent τ. The function x ↦ ∫ Im(τ(x)/(x−y)) dν(y) is real-analytic on Γ and vanishes ν-a.e., so it vanishes on all of Γ. On the cubic y = x³ the kernel at x = (a,a³), y = (b,b³) has the sign of 2a+b. If |b| ≤ B on the support, with B minimal, then it is positive for B/2 < a < B. So no compact subset of the cubic carries a non-zero positive solution without atoms, although the cubic is not convex, while two arcs of a hyperbola carry one.
4. **The standard was fixed before.** This morning the sheet and the reverse audit listed two missing items: all densities on a given set, and the sets that carry positive solutions. The first is now done (Corollary 2; Theorem 4 on one graph). The second is not.

**What speaks for SOLVED.** Every definite question on this class that the audit lists is answered (atomic or not; dimension above one; comb-like domains; the conjecture of Martínez-Finkelshtein and Rakhmanov). On a line the positive solutions without atoms are described completely. If N054 were only about complex measures without atoms, I would vote SOLVED "as a closure theorem", with certainty 60 %. So more has been done than is missing, and the word "partial" must not hide that.

## What must be named as open

* (a) Which rectifiable sets carry positive solutions. There is no criterion, not even for smooth arcs. Known: sets of positive length on a line and their preimages under polynomials do; subsets of convex curves do not, unless they lie on a line.
* (b) Solutions with atoms. [JN] do not exclude them; [MPV] do. Theorem 1(b) keeps the equation at the atoms as a hypothesis, so for purely atomic measures it characterizes nothing, and Theorem 5 excludes atoms (Remark A of the audit has one check). This class is large even for positive measures: for all m_k > 0, k ∈ ℤ, with Σ m_k log(2+|k|) < ∞, a maximizer of Σ_{j<k} m_j m_k log|x_j−x_k| over the increasing sequences in [−1,1] gives a solution Σ m_k δ_{x_k} (my remark, checked by nobody else).

## Sentence for the sheet

"Partial: all solutions without atoms are known as limits of explicit algebraic ones (complex solutions in total variation, positive ones after small motions of the plane), and a set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. On a line the positive solutions without atoms are characterized completely, which answers the question of Melnikov, Poltoratski and Volberg (p. 306). Open: which rectifiable sets carry positive solutions, and a characterization of the solutions with atoms."

*If the majority votes SOLVED,* the only sense that I could sign: "Solved in the sense of an approximation theorem: a measure without atoms is a solution if and only if it is a limit of explicit algebraic solutions (complex: in total variation; positive: after motions of the plane that tend to the identity); on a line there are a formula and a geometric criterion. Open: which rectifiable sets carry positive solutions; solutions with atoms." The words "full characterization" should not appear without "as limits".
