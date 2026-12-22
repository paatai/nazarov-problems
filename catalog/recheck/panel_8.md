Curated by Paata Ivanisvili

# Third status panel, reader 8: N002, N012, N019, N094, N148, N150, N182, N215

22 December 2026. Started 15:43 PT, first version @T1@.

**Own work:** none of the eight problems, and not N181.
**Read:** the nine sheets; the passages in the sources (arXiv:1202.2406, 1507.02017, 2107.12738, math/0301217, 2203.14862; the archived texts for N002 and N012; for N150 only the quotation on the sheet, which two earlier readers compared with the journal); the `AUDIT.md` files; forward audits 1, 7, 12, 13, 17, 20; status audits 1–3. The reports of the other two members were not opened.
**Rule applied:** the count stays if the printed sentence is answered in the case that the source itself names or treats. What goes beyond the printed sentence may stay open, but the status sentence must say so.

| Problem | What the source prints | Choice | Reason in one line |
|---|---|---|---|
| N002 | remark: "we do not know whether it is sufficient for anything there" | **KEEP (solved)** | the literal question is decided: yes for a part of the A_∞ theory, no for the theorem for which the condition was introduced |
| N012 | two unknowns: is solvability necessary, is it sufficient? | **KEEP (solved)** | both are decided for the interpretation that the source proposes, and for all five problems of the source |
| N019 | open-ended question: "how one can bump general measures?" | **PARTIAL** | for singular measures the bumps found exclude every critical pair; the Orlicz bumps do not do this for densities |
| N094 | open problem: "an asymptotic formula (or even a decent estimate)" | **KEEP (solved)**, only with the qualifier | formula for both examples of the source; for spherical harmonics only bounds |
| N148 | two requests: a constructive proof, and the quantitative version "in a sharp form" | **PARTIAL** | the first is done; the second is sharp for regular sequences, not for the lacunary ones that the source is about |
| N150 | request: "an approach … suitable for the two classes of majorants" | **KEEP (solved)** | one construction gives both classes, with the sharp condition |
| N182 | question: "whether backward uniqueness … can fail" | **KEEP, label `solved`** (not `disproved`) | the answer to the printed question is yes |
| N215 | belief: the formula "can be proved" if the correlations decay "sufficiently fast" | **KEEP (solved)** | proved under explicit decay conditions, in the regime of the source (small β) |
| *N181* | question: whether solutions that agree for t ≥ t′ "must agree on t > 0" | *`disproved` is right* | the answer to the printed question is no |

If this is followed, 98 problems are counted as solved (81 `solved`, 17 `disproved`), and N019 and N148 move to the partial results.

## N002: KEEP (solved)
*Status sentence.* "Answered (open-ended question): in infinite dimensions the strong (A_{p,0}) condition is sufficient for a dimension-free reverse Hölder inequality and for weighted Carleson estimates with scalar coefficients, but not for the imbedding theorem for which Nazarov and Treil introduced it; for p = 2 the exact power of the loss is determined. The two qualitative facts follow from published arguments (Volberg 1997; Gillespie, Pott, Treil and Volberg 2001); open are the exact power for p ≠ 2 and a description of the weights that admit the imbedding theorem."
*Why.* The source names no target. The only use that it makes of the condition is as hypothesis of the imbedding theorem, and this case is decided. Nothing in the printed sentence is left open, so "partial" would be wrong. The credit must be in the first lines of the entry.
*Strongest objection.* Every nontrivial consequence answers "sufficient for anything", and the one that is given can be read off from a paper of 1997; so it is doubtful that this is a problem solved here.

## N012: KEEP (solved)
*Status sentence.* "Answered for the interpretation proposed in the source (the supremum is 0 and is attained at a non-zero control, in the viscosity sense): solvability is necessary for the estimate if all moves inside the state space are admissible, but in general it is not sufficient, for example not for the inverse Hölder inequality of the source; for convex state spaces with additive gains it is necessary and sufficient, and the Bellman function is the least solution. Open: for which state spaces that are not convex a solution is sufficient."
*Why.* The source says "We do not know if it is necessary …, and we do not know if it is sufficient". Both unknowns are decided, in general and for each of its five problems.
*Strongest objection.* The precise meaning (viscosity sense, side conditions (P1)–(P4)) is ours; in general the Bellman function itself need not be a solution, and this is the point about which the source worries.

## N019: PARTIAL
*Status sentence.* "Partial: for arbitrary measures the A_2 condition with a bump that is a function of the averages is sufficient for all Calderón–Zygmund operators, and exactly the functions θ of the larger average with ∫ dt/(tθ(t)) < ∞ can be used (for densities and sparse operators such bumps were known: Rahm and Spencer, Lerner). Open: a bump for singular measures that also admits pairs for which ⟨μ⟩_Q⟨ν⟩_Q does not tend to 0 at the singular part."
*Why.* The source asks for the case that function spaces cannot treat: measures that "even can be purely singular". There the condition says little. If μ is singular, then ⟨μ⟩_Q → ∞ at almost every point of μ, hence θ → ∞, and the condition forces ⟨μ⟩_Q⟨ν⟩_Q → 0 at these points. For densities the Orlicz bumps do not have this defect: for w in A_2 and v = 1/w they hold with Φ(t) = t^{1+ε} (reverse Hölder inequality), although ⟨w⟩_Q⟨v⟩_Q ≥ 1 for all Q. The sheet itself names a singular pair with ⟨μ⟩_Q⟨ν⟩_Q bounded below for which the Hilbert transform is bounded and which no condition of this kind sees. In addition, our restatement is satisfied by a trivial bump (a function of the side length), as the hostile audit says in its Section 3.1.
*Strongest objection.* The source fixes no notion of bump and asks only "how one can"; an explicit bump for all measures, with the exact class of functions, is a literal answer.

## N094: KEEP (solved), only with the qualifier
*Status sentence.* "Solved in the sense of the source, which asks for 'an asymptotic formula (or even a decent estimate)': the variance is asymptotic to σ²L^m with σ² > 0, with a central limit theorem, for both examples of the source (trigonometric polynomials and Kostlan's ensemble) and for general ensembles with bounded spectral density under explicit conditions; for the class of all tame ensembles, with smooth kernels, o(L^{2m}) is true and nothing better. Open: the exact order for concentrated spectra; for random spherical harmonics only c·n^{m−1} ≤ Var ≤ C·n^{m+1} is proved (problem N096)."
*Why.* "Such regimes" are the tame ensembles with n_∞(X) > 0. The source works out two examples and says that they "should be already enough to convey its main message"; for both there is a formula. For the whole class the optimal statement is known. The words "or even a decent estimate" are in the source, so the qualifier is not our weakening.
*Condition.* The qualifier and the open case must be in the title or in the first sentence. Without room for them the problem should not be counted.
*Strongest objection.* Spherical harmonics are the ensemble with which the theory began, they belong to the class, and there the two bounds differ by the factor n²; a strict reader calls this partial.

## N148: PARTIAL
*Status sentence.* "Partial: the first request, a proof of Beurling's theorem by constructive function theory, is answered for all sequences. The second, a quantitative version in a sharp form, is answered for regular sequences and for bounds that hold for all sequences at once; for a given irregular sequence, in particular for the very lacunary sequences of the source, no sharp bound for small level sets is on record."
*Why.* These are two requests, and the open part lies inside the second one. The source paper treats approximation by polynomials "whose degrees belong to a given very lacunar sequence"; its main result is Theorem A. Our version of Theorem A (Theorem 4 of the sheet) is not sharp: Theorem 2 of the sheet with s = max(ℓ, 8en′m) gives log(1/m′) ≥ (β/24e)·min(n′/n, 1/m), which is better for n′/n ≥ 1/m (item S1 in Section 6 of `targets/beurling-sharp/audit_hostile_A.md`; I derived it again and tested it on random parameters).
*What would change my vote.* S1 together with S2 (an example, same section) makes the bound two-sided for very lacunary sequences, as iterated exponentials of the same height. S2 has two readers (its author and forward audit 17); I have not checked it. If S1 and S2 are put on the sheet after an independent reconstruction, both cases in which the source has theorems are sharp, and "solved in the stated sense" can be defended.
*Strongest objection.* The source does not define "sharp form", and its two yardsticks, Theorem A and Theorem B of part I, are reached by one inequality for all sequences.

## N150: KEEP (solved)
*Status sentence.* "Solved as far as a request for an approach can be solved: one construction, which uses neither the first Beurling–Malliavin theorem nor the multiplier theorem, gives for every Lipschitz function Ω ≥ 0 with finite logarithmic integral and every σ > D*(Λ) a non-zero function with spectrum in [0, σ] that vanishes on Λ and is bounded by e^{−Ω}. This contains both classes of majorants of the source. Not settled: the critical value σ = D*(Λ), and a criterion for arbitrary majorants in terms of the majorant alone."
*Why.* The source names exactly two classes, and both are covered completely, with the condition on σ that is sharp. It also names the defect of the known proof (Theorem BM1 enters "only in an indirect way"), and this defect is removed. What stays open is outside the request.
*Strongest objection.* As a statement the theorem follows from the two known theorems by multiplication; only the proof is new, and whether a proof is the "approach" that was wanted is a judgement.

## N182: KEEP, with the label `solved`; N181 stays `disproved`
*Status sentence (N182).* "Solved; the answer is yes: for every γ > 0 there are an operator A, a map 𝒢 with Lipschitz constant at most γ and an arbitrarily small bounded solution that vanishes from some time on, but not before; so backward uniqueness can fail. It cannot fail if A ≤ 0 and the Lipschitz constant is less than 1."
*Why.* The source prints "an interesting preliminary question is whether backward uniqueness … can fail". It states no conjecture that could be disproved, and "Can backward uniqueness fail? — disproved" reads as the opposite of the theorem. For N181 the source asks whether two solutions "must agree on t > 0"; the answer is no, so `disproved` is correct there. Simple rule: the label follows the answer to the printed question, or to a printed conjecture. By this rule N109 and N116 may stay `disproved`: besides "do there exist …?" there is an older question or conjecture of uniqueness, which is refuted.
*Also needed.* The short title "Failure of backward uniqueness for Lipschitz 𝒢" should be a full sentence, for example "Backward uniqueness can fail for Lipschitz 𝒢 with arbitrarily small Lipschitz constant".
*Strongest objection.* N181 and N182 then have different labels for the same phenomenon.

## N215: KEEP (solved)
*Status sentence.* "Solved in the form in which the source states its belief: for d ≥ 3 and small β the factorization formula holds in the fully continuous case, with a polynomial rate and for every σ < 1, if the correlations decay fast enough, namely for fields of finite range in time, for Gaussian fields and for functionals of a space-time noise with exponential decay in time, in each case with decay in space faster than |x|^{−2}; the mean of the partition function has to replace the heat kernel. Open: other mixing fields, decay in time like a power, and all β of the L² region for fields correlated in time."
*Why.* The sentence of the source is an existence statement: a "similar" formula "can be proved" under some assumption of fast decay. This is done, for noise that is correlated in time as well. The source itself describes weak disorder by "d ≥ 3 and |β| is small" and its theorem by "let β be so small that …". The changes in the formula are necessary (counterexample on the sheet).
*Strongest objection.* The theorem on the lattice covers the whole region α_dλ < 1, and the source speaks of the decay of correlations only; we need three special classes and a small β without an explicit bound.
