Curated by Paata Ivanisvili

# Status panel, report 7: N019, N094, N215, N150, N148, N002, N012, N182

22 December 2026, PT. Started 15:43, first version TIME_FIRST, **final TIME_FINAL**. Panel reports 8 and 9 were not opened, nor were the earlier panel reports. Read: the eight sheets, the audit records, `forward_audit_{1,7,12,13,17,20}.md`, and the sources of N019, N094, N215, N148, N182 (arXiv) and N002 (archived draft) at the place of the question. The proofs were not checked again here, except where this is said.

**Result: five may stay (N094, N215, N150, N012, N182), three should leave the count (N019, N148, N002). N182 should be `solved`, not `disproved`.** With these votes the count is 97 (80 solved, 17 disproved) instead of 100 (82, 18).

| Problem | What the author printed | Vote | Own earlier work of this reader |
|---|---|---|---|
| **N019** | open-ended question ("how one can bump general measures?") | **PARTIAL** | not on N019; blind reconstruction for N020/N021 (separated bumps), with claims about bumps by averages |
| **N094** | open problem with its own standard ("an asymptotic formula (or even a decent estimate)") | **KEEP, solved** (with the words "in the sense of the source") | none (blind reconstruction for N092, another question on nodal components) |
| **N215** | belief that a formula can be proved, under a hypothesis that is left open | **KEEP, solved** (small β, three classes of fields) | none |
| **N150** | request ("it would be interesting to find an approach") with a clear test of success | **KEEP, solved** | none |
| **N148** | request with two parts: another proof, and a sharp quantitative form | **PARTIAL** | none |
| **N002** | remark in brackets, no target named | **PARTIAL** | none |
| **N012** | two "we do not know" (necessary? sufficient?) for an interpretation that the source proposes | **KEEP, solved** | none |
| **N182** | question with a definite answer ("whether … can fail") | **KEEP**, label **solved** ("yes, it can fail") | not on N182; same source: blind reconstruction for N180, second paper audit for N181 |

The rule that I used: the printed sentence must be answered in the case that its author names. If the author names no case, the decisive facts must at least be new. Text that this project wrote (a restatement) does not count.

## N019 — PARTIAL
1. *Question.* The source fixes no notion of bump and says only that Orlicz norms need densities. There is no definite answer; our own openness file puts it among the questions that "no paper can settle as stated".
2. *Why not solved.* (a) "Solved" refers to our restatement, and this is not demanding. Check: if sup_Q ⟨μ⟩_Q⟨ν⟩_Q ψ₀(ℓ(Q))² < ∞ and Σ_k 1/ψ₀(2^k) < ∞, then all sparse forms are bounded, because the cubes of one size are disjoint and one adds the sizes. This "bump" by the side length, or the Orlicz bump for densities, together satisfy the restatement, and nobody would call that an answer. (b) The bump by the averages is due to Rahm and Spencer (2018). (c) At almost every point of a singular part of μ the averages tend to ∞; so our condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 there. The Orlicz bumps force nothing of this kind. The case for which the question is asked, singular pairs at the critical size, is not reached.
3. *Settled:* for arbitrary measures, A₂ with an additional power 1+ε of the logarithm of the averages is sufficient for all Calderón–Zygmund operators, and for functions of the larger average the exact condition is known. *Missing:* a condition for one cube at a time that is defined for all measures, contains the Orlicz bumps, and admits singular pairs whose A₂ product does not tend to 0; or a proof that there is none.
4. *Strongest objection to this vote:* the source asks only how one *can* bump, and a sufficient condition for all measures with an exact threshold is literally a way to do it.

## N094 — KEEP, solved in the sense of the source
1. *Question.* The variance of the number of nodal components for tame ensembles on compact manifolds, if the mean has the order L^m. The author himself accepts "even a decent estimate". The source has two examples (Section 2): trigonometric polynomials and Kostlan's ensemble.
2. *Why solved.* For both examples there is more than was asked: an asymptotic formula with a positive constant and a central limit theorem. For the other natural ensembles there are power bounds from both sides, and for the class of all tame ensembles it is proved that no better general bound than o(L^{2m}) exists.
3. *Status sentence:* "Solved in the sense of the source: for ensembles with bounded spectral density and square integrable correlations, among them both examples of the source, the variance is asymptotic to σ²L^m with σ² > 0, and a central limit theorem holds. For random spherical harmonics and monochromatic waves only upper and lower bounds with different powers are proved; the exact order is open (N096)."
4. *Strongest objection:* random spherical harmonics are the best known ensemble of this kind and are mentioned in the source (Section 1.6.3); for them the true order is not known, so a reader who expects one formula for all "such regimes" will call this partial. Without the second sentence the entry should not be in the count.

## N215 — KEEP, solved
1. *Question.* "We believe that a similar factorization formula can be proved in the fully continuous case", if the correlations "are decaying sufficiently fast". A belief with an open hypothesis; the size of β is not mentioned. The introduction of the source explains weak disorder as "d ≥ 3 and |β| is small".
2. *Why solved.* The belief is confirmed for small β and all σ < 1 under explicit hypotheses. They include every stationary field with an exponential moment and finite range in space and time, whatever its law is; this is the strongest form of "sufficiently fast". The two changes (mean in place of the heat kernel, a drift) are necessary and are covered by "similar".
3. *Status sentence:* "Solved for small β: in dimension d ≥ 3 the factorization formula holds in continuous space and time for |y−x| ≤ (t−s)^σ, every σ < 1, for three explicit classes of random fields with rapidly decaying correlations; the mean of the partition function replaces the heat kernel. Open: larger β for fields that are correlated in time, and general fields under a mixing condition alone."
4. *Strongest objection:* the discrete theorem of the source holds in the whole L² region, and for fields correlated in time we have only small β without an explicit bound; so one can say that the full analogue is proved only for noise that is independent in time.

## N150 — KEEP, solved
1. *Question.* An approach to admissibility that suits both classes of majorants: positive ones as in the first theorem of Beurling and Malliavin, and those that vanish on a discrete set as in the second. A request, but success can be tested: one proof for both theorems.
2. *Why solved.* One explicit formula gives both theorems in full, with the sharp condition on the density, and also their common generalization; neither the first theorem nor the multiplier theorem is used. According to the literature no proof of the second theorem without the multiplier theorem was known. Both classes that the author names are covered completely.
3. *Status sentence:* "Solved: one explicit construction proves both theorems of Beurling and Malliavin, with the sharp density condition, and the case of a positive majorant with prescribed zeros; it does not use the multiplier theorem. The source asks for an approach, not for a theorem, so this is a judgement; a criterion for arbitrary majorants in terms of the majorant alone is not claimed."
4. *Strongest objection:* as statements both theorems are classical, and whether a new proof is the "approach" that the authors wished for only they can say.

## N148 — PARTIAL
1. *Question.* Two requests: (a) another proof of Beurling's theorem by constructive function theory; (b) "its quantitative version in a sharp form".
2. *Why partial.* (a) is done, for all sequences. (b) is not: a two-sided bound for all levels is proved only for regular sequences. Beurling's theorem is a theorem on arbitrary sequences, for regular ones the qualitative statement is older (Bernstein, Mandelbrojt) and our upper bound was known in substance (part I of the source). The source paper itself is about very lacunary sequences (its Theorem A), and exactly there our sheet lists "the sharp rate in Theorem 4" under "What remains". One of two halves is partial by the rules.
3. *Settled:* a constructive proof for all sequences; a quantitative form for all sequences, sharp for regular ones up to a constant, and in general only among bounds that depend on the sum S(Λ) alone. *Missing:* for irregular sequences, first of all the very lacunary ones of Theorem A, a lower bound that matches the upper bound for small level sets.
4. *Strongest objection:* "sharp form" is not defined in the source, and the only yardstick that it names, Theorem A and Theorem B of part I, is reached.
5. *What would change my vote:* the additions S1, S2 (`beurling-sharp/audit_hostile_A.md`, Section 6; two readers) and R1, R2 (`forward_audit_17.md`, Appendix; one reader) give a two-sided form for two very different degrees. If they pass a blind reconstruction and go to the sheet, both classes for which the source has theorems are sharp, and "solved in the stated sense" can be defended.

## N002 — PARTIAL
1. *Question.* "(we do not know whether it is sufficient for anything there)": a remark in brackets, without a target.
2. *Why not solved here.* Read literally the answer is "yes" and takes two lines: ρ_t(x) ≥ |(x,y)|/ρ*_t(y) and duality give exp⟨log ρ_t(x)⟩_I ≥ C⁻¹⟨ρ⟩_{I,p}(x), so the scalar weights ρ_t(x)^p are A_∞ with constants that do not depend on the dimension. This is the reverse Hölder inequality of Volberg (1997), as the sheet says. Read as "sufficient for singular integrals or for the imbedding theorem", the answer is "no" and follows from the operator weights of Gillespie, Pott, Treil and Volberg (2001, 2004), as the sheet says too. So both decisive facts are known in substance. What is new and strong (the exact power N^β, the exponent for bases, the power growth in n) is not what the remark asks.
3. *Settled:* the condition gives a dimension-free part of the A_∞ theory, but not the imbedding theorem for which it was introduced; for p = 2 the exact loss is known. *Missing:* a natural estimate in L^p(W), beyond the scalar theory applied to ρ_t(x)^p, for which the condition is sufficient, or a proof that there is none among the usual ones (the weighted maximal function, for instance, is not treated); upper bounds for p ≠ 2; a description of the weights for which the imbedding theorem holds.
4. *Strongest objection:* the remark is a yes-or-no sentence, the sheet answers it in both directions, and nothing precise is left open. If the report gets a separate line "open-ended remarks, answered in a stated reading", N002 belongs there.

## N012 — KEEP, solved
1. *Question.* If the Bellman equation is interpreted in a way that is not trivial (the source proposes: the supremum is attained at a control ≠ 0), is its solvability necessary, is it sufficient? The source gives the reason for the doubt: B may not be smooth.
2. *Why solved.* Both halves have an answer for the reading of the source. Necessary: yes, if all moves inside the state space are admissible. Sufficient: yes on convex state spaces with additive gains, no in general; the counterexample is one of the five problems of the source itself (the inverse Hölder inequality with a given exponent), and the other four are decided positively. The non-smooth case is treated by viscosity solutions, which removes the reason for the doubt.
3. *Status sentence:* "Solved for the interpretation that the source proposes, in the viscosity sense: solvability of the equation is necessary for the estimate; it is also sufficient if the state space is convex and the gains are additive, but not in general. Open: for which non-convex state spaces it is sufficient."
4. *Strongest objection:* the notion of solution is partly ours; on the boundary of the state space the discrete inequality itself is a part of the definition, so with another notion the answer could change.

## N182 — KEEP, label `solved`
1. *Question.* "… an interesting preliminary question is whether backward uniqueness of small L^∞(0,+∞) solutions can fail for the same class of Lipschitz 𝒢 with small Lipschitz norm." A question with a definite answer.
2. *Label.* The answer is yes. "Disproved" would mean that it cannot fail; the row "Failure of backward uniqueness for Lipschitz 𝒢 — disproved" says the opposite of the theorem. I read the construction again: the norm decreases along the solution and controls the variation of the forcing, so the Lipschitz bound and the extension of 𝒢 are right.
3. *Status sentence:* "Solved: yes, backward uniqueness can fail, for Lipschitz constants and for solutions that are as small as one likes. It cannot fail if A ≤ 0 and the Lipschitz constant is less than 1."
4. *Strongest objection:* N181 and N182 are theorems of the same kind, and different labels may confuse; therefore the short titles should contain the answer.

**N181 for comparison.** Its source asks for "backward uniqueness of solutions of (1.1), i.e., whether L^∞(0,+∞) solutions agreeing on t ≥ t′ > 0 *must* agree on t > 0". The answer is no. So `disproved` is right there and should stay.
