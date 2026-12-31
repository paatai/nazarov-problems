Curated by Paata Ivanisvili

# Strict re-reading of green disks, reader 4 (31 December 2026)

Started 05:13 PT. Problems: N162, N084, N019, N234. Finished 05:18 PT. Repository: commit 15d3af6b5. The other strict_*.md reports were not opened. Read in the source, in context: arXiv:2111.04607, math/0402412, 1202.2406. The archived page of problem 6 (N234) could not be opened (the archive refused the request); for it I used the quotation on the sheet. Proofs were not checked; I noticed no error.

| problem | vote | confidence | class or part that is not covered (quotation) | wording to change |
|---|---|---|---|---|
| N162 | **STAYS GREEN** | 75:25 | none of the classes in the question. Named openly as open: "polynomial growth for all quasicircles, all Lipschitz graphs and all curves with cusps" (first lines of the sheet; not named in the source or in the question) | openness entry P129-Q1, see (f) |
| N084 | **BACK TO HALF** | 65:35 | "(b) For a closed smooth Riemannian manifold (M^n,g), n >= 3, find the optimal lower bound, in terms of lambda" (Problem on the sheet): for smooth metrics only a power between lambda^(-c(n)) and lambda^(-(n-2)/4) is known | see (f) |
| N019 | **STAYS GREEN** | 60:40 | none of the classes named (all measures, also purely singular; all Calderon-Zygmund operators; all p); the question is open-ended | two sentences in `catalog/openness/A1_bellman.md`, see (f) |
| N234 | **STAYS GREEN** | 97:3 | none | none |

## N162 (Leja points in the plane)

*Source* (arXiv:2111.04607, p. 5): "it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." A remark on a technique, no conjecture.

*Classes named on the sheet and in the catalogue, and the theorem for each.*
- regular compact K in the plane, Leja and tau-quasi Leja, subexponential growth: yes, Totik 2023, all tau, all sets of positive capacity (literature, credited in the first lines).
- every uniformly perfect K, polynomial growth: no, Main Theorem (one fixed K, every Leja sequence, every power). Leja sequences are tau-quasi Leja for every tau, so the negative answer covers all tau in (0,1].
- the bound with exp(nG(delta)) to any power C: excluded by the same theorem, since G(delta) = O(delta^beta).
- "a substitute for the Key Lemma": none can give polynomial bounds for all these sets; the natural planar form is decided (log I between c D/Delta and C (D/Delta) log(eD/Delta)).
A universal question is answered by one counterexample in the class; no class in the question is left.

*Earlier objections.* (1) "polynomial part open", (2) "a fair reader will not accept less" than the bound for w_n'(x_k): both removed by the Main Theorem. (3) The strongest objection of all three members, "the set is totally disconnected; for connected sets everything is as before": removed by a theorem since 30 December (a continuum, all Leja sequences with |x_0| = max|z|, every power; also a rate). What remains of it are quasicircles, Lipschitz graphs and cusps; the source and the question do not name them.

*Open-ended?* The source gives a target: its Theorem 1 with its two consequences on the line. Both are decided in the plane. A specialist would also ask for a geometric criterion; this is a further question, and the first lines name it as open.

*(f) Wording.* `catalog/openness/E2_approx_fourier.md`, P129-Q1, still says "Extend ... For uniformly perfect K, prove polynomial growth". This statement is false. New text: "Do the bounds of Andrievskii-Nazarov hold for compact K in the plane: subexponential growth of the Lebesgue constants of Leja and tau-Leja sequences for regular K, polynomial growth for uniformly perfect K? Is there a substitute for the Key Lemma for complex points? (Our formulation; the source states no question.)"

## N084 (positivity sets, n >= 3)

*Source* (arXiv:math/0402412, Section 7.4, "What happens in higher dimensions?"): "It would be interesting to extend Theorem 1.4 and to explore the local asymmetry of the sign distribution for eigenfunctions on higher-dimensional manifolds. This problem has the following counterpart for harmonic functions ... What is the optimal bound for Vol({u>0}) in terms of its doubling exponent".

*Parts and classes.*
- harmonic functions, n >= 3, optimal bound: covered, (log beta)^(1-n) (Wang, preprint; later proof here).
- eigenfunctions, real-analytic metrics: covered, optimal order (log lambda)^(1-n) (Theorem 1).
- eigenfunctions, smooth metrics, "extend Theorem 1.4" with a logarithm: decided, no (Theorem 3).
- eigenfunctions, smooth metrics, *optimal lower bound*: **not covered**. The Problem on the sheet names this class and asks for "the optimal lower bound"; the openness entry asks for "the eigenfunction counterpart" of "find the order". Known is only 0 < c(n) <= alpha_n <= (n-2)/4, with an extremely small c(n) that was not computed. The sheet lists it under "Not proved".

*Earlier objections.* Of the three reasons of 22 December two are removed by Theorem 3 (the logarithmic bound and lambda^(-o(1)) are false). The third, "or the true order", is not removed. The panel of 29 December set it aside with the argument that the word "optimal" is printed only for harmonic functions and that our restatement does not count (old rule 2). Rule 8 now says that the statement on the sheet counts, and rule 9 that an objection has to be removed by a theorem. So the vote of 29 December does not stand under the present rules. All three members named this objection as the strongest one, one of them with the words "a strict reader will say that (b) is only half done".

*Would a specialist call it answered?* For harmonic functions yes. For eigenfunctions the source says "this problem has the following counterpart", and the counterpart asks for the optimal bound. After Theorem 3 he would call the smooth case a new and surprising fact, and he would ask at once for the exponent. *For green* speaks page 2 of the source: about a single nodal component the authors write "The rate of decay of the right hand side (a negative power of lambda) cannot be improved" and "The sharp value of the constant k is, however, still unknown"; so they separate the kind of decay from the exponent. This is why the vote is not clearer. But I would not defend "solved, both parts" against such a reader.

*What is missing for green:* the exponent alpha_n for the class of smooth metrics (already for n = 3, where 0 < alpha_3 <= 1/4).

*(f) Wording.* Label for half: "partial: (a) solved (Wang); (b) solved for real-analytic metrics; for smooth metrics Theorem 1.4 does not extend, the optimal power of lambda is open". If the disk is to stay green against this vote, the Problem (b) on the sheet must first be changed to what is printed ("Does Theorem 1.4 extend to dimension n >= 3, and how strong can the local asymmetry be?"), because its present text is open for smooth metrics. Even then I would be in doubt because of the word "counterpart", and rule 10 says half.

## N019 (bumping general measures)

*Source* (arXiv:1202.2406, Section 5.2, last lines): the measures "can be general measures, not necessarily absolutely continuous, they even can be purely singular. So the question arises, 'how one can bump general measures?' The approach with Orlicz spaces, or any other function spaces works only for absolutely continuous measures." Page 2 says what a bump is: "a natural way to get a sufficient condition" for all Calderon-Zygmund operators is to replace the averages by something stronger.

*Classes.* All locally finite measures, also purely singular: covered. All Calderon-Zygmund operators: covered. The source writes L^p: all 1 < p < infinity are covered (supplement on the sheet, hostile audit and blind reconstruction). The Problem on the sheet, including "contains the Orlicz bump conditions" (p = 2): covered by the second condition.

*Open-ended, but the source gives a target,* the sufficient condition of page 2 for measures without densities. It is reached, and in its own form: Phi(mu(Q)/|Q|) in place of the Orlicz norm works for all measures if and only if the integral of dt/Phi(t) converges, for Phi(t) = t theta(t), which is the condition of the source on Phi.

*Earlier objections (three votes "partial", 22 December).* (1) "Singular pairs whose A_2 product does not tend to 0 are not reached; or a proof that there is none": removed, every sufficient condition forces this decay. (2) "An exact bump, or a proof that there is none": removed, there is none. (3) "Not evidently the replacement for Orlicz norms" (invariance): removed for point masses and a Cantor measure, by a theorem; not for every singular measure. (4) "The restatement is not demanding; a bump by the side length satisfies it": **not removed**. It is an objection to our text, not a missing class, and the sheet says it openly. (5) "The positive part is due to Rahm-Spencer and Lerner for weights": true, a matter of credit, printed in the first lines.

*Would a specialist call it answered?* I think yes, with the words "in the sense of the source". The doubt (40) has two parts. A bump which sees only the mass of a cube is a modest answer, and its positive half is close to known results. And rule 9, read literally, counts objection (4), and the remark of panel 7 that an open question of this kind has "no definite answer", against green, because no theorem can remove them. I do not follow this reading, since neither of them names anything that is missing: I looked for a precise statement that the source asks for and that is open, and found none. If the coordinator reads rule 9 literally, N019 is half.

*(f) Wording.* `catalog/openness/A1_bellman.md` contradicts the green disk in two places. Line 21, "so that no paper can settle them as stated: ... P077-Q3": take P077-Q3 out and add "P077-Q3 is open-ended; answered by this project in the sense of the source since 29 December 2026". In the block P077-Q3, "no bump theory for singular measures": write "for singular measures: bumps by averages (this project; for weights and sparse operators Rahm-Spencer, Lerner, Rahm)".

## N234 (Turan's lemma with a small exceptional set)

*Source* (Nazarov's page, problem 6): a precise question with the answer yes or no. "Does there exist a function B(x) tending to 0 as x tends to 0 such that for any exponential polynomial ... which is a linear combination of n arbitrary purely imaginary exponents ... the maximum of |P| over the complement of E in I is at least e^{-B(|E|)n+o(n)} times the maximum over the entire I?"

*Classes.* Arbitrary real frequencies, arbitrary complex coefficients, every measurable E of small measure, all n: all covered by one theorem, with B(x) = C/log(1/x) and even without the term o(n). The title and the openness entry W001-Q6 name nothing else.

*Earlier objection* (reverse audit 3, grade C): "the central estimate for exceptional sets that reach the ends of the window" was missing. Removed by the theorem of 29 December, which has no condition on E.

*Open on the sheet and not asked:* the right power of x for n to infinity, a linear rate at the centre, complex exponents (the question says "purely imaginary"). The source asks only for existence of B. Nothing to change.
