Curated by Paata Ivanisvili

# Status audit, group 1: N180, N023, N019, N080, N147, N196, N068, N062, N151, N187, N144, N145

FINAL, 22 December 2026, 06:22 PT (work from 05:47 PT; first version 06:19 PT).

Read for every problem: the complete sheet, the entry in `problems.yaml`, the `AUDIT.md` of the target, the passage of the source, and the `STATUS.md` of the paper if a statement comes from the paper. The proofs were not checked again; the only exceptions are four short arguments, named below (N023, N147, N019, N187).

## Table

| Problem | Verdict | Why | Proposed change |
|---|---|---|---|
| N180 | **B** | "Construct L^∞ decaying solutions of (1.1) that are not small in H¹": done, with a criterion for the operator A. For the bilinear model only for solutions that are small in L^∞; large solutions (global manifold, heteroclinic orbits) are open | `short_title`: name the open part; `our_status`: two statements without blind reconstruction |
| N023 | **A** | The three questions (n = 1; n = 2; 1 < p < n/(n−2) for n ≥ 3) are answered with yes, for balls and for all symmetric convex bodies | none |
| N019 | **B** | "How one can bump general measures?" The source fixes no notion of bump. Solved in the form of the restatement on the sheet; whether there is a natural or best bump is not answered | sheet: one clause of the restatement does not agree with the theorem; `our_status`: checks; `short_title`: a hint |
| N080 | **A** | "The power 6 … is not the best possible": the best power is 2, and it is attained | none |
| N147 | **A** | The source is vague ("a similar question", "probably"), but every reading that I found is answered: power bound yes, ideal bound no, exact order in all cases, arbitrary harmonic part, area | sheet corrected (done); `our_status`: large δ, checks |
| N196 | **A** | "Does one exist?" and "this may be the only exception": complete characterization, for every generating set | `our_status`: say that Bowen–Kun–Sabok is not refereed |
| N068 | **B** | "Finite part" is not defined in the source. Finite sets of basins: there is a restriction. Finite subgraphs: there is none. Induced subgraphs: open | sheet: a second, open task stands inside the restated problem; `short_title` |
| N062 | **A** | (1.6) persists for all analytic f with f(0) = 0, for every sector | none |
| N151 | **A** | The general theorem of Beurling and Malliavin, for 1 ≤ p < ∞ and for p = ∞, has a real-variable proof; that the method in its original form cannot give it is also proved | none |
| N187 | **A** | An orthonormal basis of the Hilbert space itself, not of a perturbation; bounded on I, and on all of 3I this is impossible | none |
| N144 | **B** | "Results in that spirit" for combinations, products, quotients, derivatives: rules for all four. The source speaks of "(analytic) quotients", in which zeros may cancel; our rule needs a lower bound for the denominator | sheet corrected (done); `our_status`, `short_title` |
| N145 | **B** | "A certain invariance": in every class the degree of f∘φ is bounded by a function of that of f. For algebra weights and for monotone A(j)/j a linear bound holds exactly in the classes of analytic type; for other weights both answers occur, and a criterion is open | `our_status`: the two families of the source; `short_title` |

**No C.** No earlier complete solution was found for any of the 12 problems. No status has to change.

All proposals are written out below. They are also in `/tmp/coord/status_audit_1/`:
- `Nxxx.yaml` for N180, N019, N147, N196, N068, N144, N145, with complete new fields, tested on a copy of `problems.yaml` of 06:17 PT. Use `KEEP_RECORDED=1` with `apply_yaml.py`, because no result changes.
- `N019_sheet.diff` and `N068_sheet.diff` for the two sheets (`patch -p1` in the root of the repository, then `build_sheet.sh`). Both were compiled in a copy: 0 overfull, 0 undefined, the same numbers of pages.

## Details for B, with replacement texts

### N180
*Source* (arXiv:2203.14862, §5, p. 18): "An interesting remaining open problem is to construct L^∞ decaying solutions of (1.1) that are not small in H¹, i.e., backward extensions of the manifold of H¹ solutions constructed in [PZ1]. (Here, we showed that solutions that are eventually small in L^∞ in fact decay to this manifold, but did not produce any such.)" The quotation on the sheet is exact.

*Reading used:* produce such solutions, and say when they exist. In the framework (1.1), (1.2) of the source this is answered for all bounded solutions: they are all in H¹(0,∞) if and only if the positive part of A has closed range. For the bilinear model 𝒢(x) = B(x,x), which covers the steady Boltzmann equation, it is answered for solutions that are small in L^∞. If "not small in H¹" is read as "of finite, large H¹ norm", examples are easy; the sheet says so.

*Other reading:* solutions of the bilinear model that are large in L^∞, as for a global stable manifold or a heteroclinic orbit. Open; for them the criterion fails, by examples. The sheet and `our_status` say it, the `short_title` does not.

*Replacement for `short_title`* (214 characters):
> Degenerate evolution equation (Ax)′ = −x + 𝒢(x): small decaying solutions outside H¹(0,∞) exist exactly when the positive part of A has non-closed range (open: solutions of the bilinear model that are large in L^∞)

*Insertion in `our_status`,* after "(the same holds for every A whose spectrum accumulates at 0 from both sides).":
> The statement in brackets and the examples of large solutions mentioned below have no blind reconstruction; they were checked once in the target and again by two paper auditors.

### N019
*Source* (arXiv:1202.2406, §5.2, p. 22): "So the question arises, “how one can bump general measures?” The approach with Orlicz spaces, or any other function spaces works only for absolutely continuous measures." The quotation is exact.

*Reading used:* the restatement on the sheet, that is, some condition of bump type that makes sense for all measures and contains the known one. The sheet and `our_status` say that the source fixes no notion of bump, and that the answer is a short combination of published results. I agree with "solved" only because the words "in the form of the precise restatement" stand in the same sentence.

*Other reading:* a natural or best bump for singular measures. Not claimed; `our_status` says that all conditions fail for critical singular pairs.

*One clause of the restatement is not what is proved.* The Problem on the sheet asks for a condition "that reduces to an Orlicz bump condition of the type proved sufficient in [NRTV13] when μ, ν are absolutely continuous". Part (b) of the theorem proves "is implied by an Orlicz bump condition". `our_status`, the answer on the sheet and `AUDIT.md` say "contains". The hostile audit had asked for this word (fix F5); the change was made in the theorem, not in the restatement.

*Replacement in the Problem* (`N019_sheet.diff`):
> old: and that reduces to an Orlicz bump condition of the type proved sufficient in \cite{NRTV13} when $\mu,\nu$ are absolutely continuous.
> new: and that contains the Orlicz bump conditions proved sufficient in \cite{NRTV13}: absolutely continuous measures that satisfy one of these satisfy the new condition.

*Alternative, without a change of the Problem.* The old wording is true as well, for another choice of Λ_Q. If σ = s dx is absolutely continuous, put Λ_Q(σ) = ‖s‖_{L^Φ(Q)}/⟨σ⟩_Q, and Λ_Q(σ) = ψ(⟨σ⟩_Q) otherwise. By the inequality ⟨s⟩_Q² ≤ 4‖s‖_{L^Φ(Q)}‖s^{1/2}‖²_{L^A(Q)} in the proof of (b) the terms of the packing sum are at most 4|Q|‖s^{1/2}‖²_{L^A(Q)}, so Step 1 of the proof applies, and Steps 2 and 3 use nothing else. For two absolutely continuous measures the condition is then the Orlicz bump condition itself. This is a definition by cases and says nothing new; I prefer the change of the clause. (My argument, one reader.)

*Insertion in `our_status`,* after "and it is enough to bump one of the two measures.":
> (The exact condition on θ, the version for all p and the one-sided conditions come from the paper; each of them was checked line by line by at least two readers, but there was no blind reconstruction.)

*Replacement for `short_title`:* add at the end " (the source fixes no notion of bump)" (227 characters in all).

### N068
*Source* (arXiv:math/0510654v3, §12.4, printed p. 51): "Question 12.5. Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?" and arXiv:1003.4237, p. 14: "We do not know whether there are any …". Both quotations are exact.

*Reading used:* a finite part is a finite set of basins with the graph of their boundaries. Answer: yes, no vertex of degree one. The survey introduces the question as one on "the topology of our random partition of the plane", which supports this reading.

*Other readings.* (1) A finite subgraph without the information which faces are basins: no restriction at all (proved). (2) An induced subgraph, with all edges between its vertices: open. The sheet and `our_status` name all of them. So the answer "yes" is right only together with its reading, and it stands in the same sentence.

*The restated Problem on the sheet has two sentences.* The second one, "Describe the admissible configurations that occur as patches of 𝒮 with positive probability", is open. A problem with the status "solved" should not contain it. The source asks for a complete description only in the finite model on the sphere: "Question 12.6. Describe all possible skeletons of the gradient flow on Ĉ of the potential V that are realized with positive probability" (problem N069). I did not make this change myself, because it concerns the restated problem.

*Replacement* (`N068_sheet.diff`): the environment keeps only the first sentence, and after it comes
> \noindent A further task is to describe all admissible configurations that occur as patches of $\mathcal{S}$ with positive probability. The source asks for a complete description only in the finite model on the sphere (Question~12.6, problem N069). This task is open, see the end of this sheet.

*Replacement for `short_title`* (218 characters):
> Skeleton of the gradient flow of the Gaussian entire function: almost sure topological restrictions on finite parts (finite sets of basins: yes, no vertex of degree one; finite subgraphs: none; induced subgraphs: open)

`our_status` needs no change.

### N144
*Source* (arXiv:math/0208233, p. 5): "Recently, N. Roytvarf [R] and D. Novikov and S. Yakovenko [NYa] obtained useful estimates for the Bernstein degree of linear combinations, products, (analytic) quotients and derivatives of given functions. It seems to be interesting to get results in that spirit for the Bang degree." The quotation is exact.

*Reading used:* one rule for each of the four operations, with the additional information that is necessary (a lower bound for the denominator, the oscillation, the Wronskian). All four are given, with examples that something of this kind is needed.

*Other reading:* "(analytic) quotients" are quotients in which zeros of the denominator may cancel. Lemma 4 of Novikov and Yakovenko covers them, without a lower bound for the denominator. Our rule (2) assumes |g| ≥ b > 0. By the example on the sheet a bound in terms of 𝔫_f and 𝔫_g alone is impossible for Bang degrees; Remark 5.2 of the paper gives a rule with a lower bound for |g/P| if A(j)/j is nondecreasing; for the other classes closed under division this case is not treated. The hostile audit required to say this (F3). The sheet named the case only under "beyond the question of the source", which is not right, and `our_status` does not name it.

*On the sheet* (done): see "Changes made on sheets".

*Replacements in `our_status`:*
> old: whose constant depends on the class. Quotients,
> new: whose constant depends on the class. (In this form, for all classes and with absolute constants, both statements were proved by the paper auditors and checked line by line by a second reader; for regular classes weaker forms passed hostile audit and blind reconstruction.) Quotients,

> old: Open: constants, classes not closed under division
> new: Open: constants; quotients in classes not closed under division. The source speaks of “(analytic) quotients”, in which zeros of the denominator may cancel. A bound by 𝔫_f and 𝔫_g alone is impossible for them, too, by the example; if A(j)/j is nondecreasing, a rule of the same form holds with a lower bound for |g/P| in place of |g|, where P is the monic polynomial with the zeros of g (paper, Remark 5.2); for the other classes closed under division this case is not treated

*Replacement for `short_title`* (119 characters):
> Rules for the Bang degree of products, quotients (denominator bounded away from 0), derivatives and linear combinations

### N145
*Source* (the same page): "At last, it looks probable, that Bang's degree has a certain invariance under real analytic diffeomorphisms of the interval [0,1]." The quotation is exact.

*Reading used:* a linear bound for the degree of f∘φ in some admissible logarithmically convex class. For algebra weights, and whenever A(j)/j is bounded or tends to ∞, it holds if and only if A(j)/j is bounded. For the other weights both answers occur, and a criterion is open. *Weaker reading:* some bound by a function of 𝔫_f; it holds in every class. The sheet and `our_status` name both. What the reader does not see at once: the source names two families, "the real analytic class (A(s) = s) and the logarithmic classes (A(s) = s log^α(s + e))", and for them the answer is complete.

*Insertion in `our_status`,* after "(for A(j) = j log j the sharp exponent is exp(e(κ−1))).":
> This decides both families that the source names: A(s) = s (there is a linear bound) and A(s) = s log^α(s + e), 0 < α ≤ 1 (there is none).

*Replacement for `short_title`* (217 characters; the present one does not name the open part):
> Bang degree under real-analytic changes of variable: for algebra weights and for monotone A(j)/j a linear bound holds exactly in the classes of analytic type; for other weights both answers occur (a criterion is open)

## Remarks on A

**N147.** The readings: (1) a bound (cap E)^{c+ε} for δ ≥ δ₀, the analogue of the lemma of the source on the interval: yes. (2) The ideal bound (cap E)^c, also up to constants: no. (3) An exponent below 1 uniformly in δ: no. (4) u with an arbitrary harmonic part, as "subharmonic" in the problem for the interval would allow: no exponent below 1. (5) Area in place of capacity: exact order for fixed c and δ. (6) Sublevel sets in the whole plane in place of the disc: the lower bound holds a fortiori, and the ideal bound fails as well, because in the example of Theorem 2(b) one has u(z) = log|z| for |z| ≥ 1, so that the sets lie in the disc. (My remark, two lines; the sheet mentions the whole plane only for finitely atomic measures, where the ideal bound is true.)
*Replacements in `our_status`* (optional): the exact order is also known for large δ (Proposition 1.6 of the paper), and the statements that are only in version 2 of the paper have no blind reconstruction.
> old: for fixed δ and Λ → ∞, R ~ δ/Λ.
> new: for fixed δ and Λ → ∞, R ~ δ/Λ; for δ ≥ Λ it is comparable to min{1, e^((1−c)δ) cap E}.

> old: (this and the absolute constants in the exact order: version 2 of the paper)
> new: (this and the absolute constants in the exact order: version 2 of the paper; proofs by a paper auditor, checked by a second reader, no blind reconstruction)

**N196.** The case of bipartite graphs is a theorem of Bowen, Kun and Sabok, arXiv:2106.01988. I found no published version (Crossref; the last version on arXiv, of June 2022, has the comment "Final version"). The sheet says that it is a preprint and that the case used was checked; the paper of this project contains a complete version of the proof (Appendix A). `our_status` says nothing about it.
> old: bipartite graphs (Bowen–Kun–Sabok), abelian groups (Weilacher)
> new: bipartite graphs (Bowen–Kun–Sabok, as far as we know an unrefereed preprint; the case used here was checked, and the paper of this project contains a complete version of the proof), abelian groups (Weilacher)

The question of Borel perfect matchings, defined at every point, is a different one and is open in general; the sheet and `our_status` say it. The numbers of the question in the survey of Kechris and Marks (13.5 in the version cited by Bowen, Kun and Sabok, 14.5 in the version of October 2020) are right.

**N023.** "The inequality holds if and only if p < p₀(K)" needs that the set of exponents is open. This was proved in the blind reconstruction and checked by the recorder; it is on the sheet (proof in two lines), not in the paper. I went through the argument again: with g = M₀^N 1_E, the part of ∫g^p where g < e^{−CN} is at most |E| for a suitable C, by the bound of M₀ on L^{p₁}, 1 < p₁ < p; so the exponential growth persists for slightly larger exponents; the passage from sets to functions costs a factor CN, because for fixed x at most CN dyadic levels matter. It is correct. No change.

**N080.** That more may be true after an event of small probability is discarded is a remark of the source, not its question; it is named as open. The sentence on the thesis of 2013 is right (Section 6, p. 50: "Proving that the constant is strictly larger than 2 seems to be an interesting problem (in case it is true)"; "constant" means the power of the logarithm).

**N151.** The two readings, "a real-variable proof" and "the method of the source as it stands", have different answers, yes and no. Both are proved, and both are in `our_status`.

**N187.** The published version asks for an orthonormal basis of the Hilbert space or of a perturbation, the first version only for a perturbation. The theorem gives the stronger form. "Construction" is meant up to the choice of one real parameter; the sheet and `our_status` say it. The example with N^{1/4} (an inner product for which no orthonormal basis is bounded) was found in a blind reconstruction and checked in a hostile audit. I checked the order N^{1/4} again by a trace argument: for lacunary frequencies and the form with the matrix 3/2 + H/(2√N), H a symmetric Hadamard matrix with trace 0, a basis with Σ_k|u_k| ≤ L for all its elements gives N/4 ≤ N·L²/√N.

**N062.** Constants and their order as ε → 0 are not part of the question. The consequence for extremal dilatations rests on the theorem of Hamilton, Krushkal, Reich and Strebel, which is refereed and cited.

## The label "passed hostile audit and blind reconstruction"
For the main statement of each of the 12 problems it is true. The following sentences of `our_status` had other checks; proposals are above.

| Problem | Statement | Checks |
|---|---|---|
| N180 | no full stable manifold for every A with spectrum on both sides of 0; examples of large solutions | once in the target, two paper auditors |
| N019 | exact condition on θ, all p, one-sided conditions | writer or paper auditor, and at least one more reader |
| N147 | absolute constants in the exact order; area | paper auditor, second reader with an own proof |
| N144 | product rule and inequality of Remez type in every class, with absolute constants | paper auditors, second reader; weaker forms for regular classes: both checks |
| N023 | openness of the set of exponents | blind reader, recorder, and this audit |
| N151 | that the majorant is given by an explicit formula | hostile audit; in a simplified form two paper auditors (no change needed) |
| N187 | the example with N^{1/4} | blind reader, hostile audit, and this audit (no change needed) |

## Quotations and restatements
Compared with the sources; exact, omissions marked: arXiv:2203.14862v1 (N180, p. 18), the poster of 2013 in an archived copy of 2015 (N023), 1202.2406 (N019, p. 22), 1301.0529 (N080, p. 3), math/0301217 (N147, p. 15), 0911.0092v3 (N196, p. 2) and 2106.01988 (N196, Question 1.5), math/0510654v3 and 1003.4237 (N068), math/0410341 (N062, p. 3), St. Petersburg Math. J. 17 (2006), pp. 729–730 (N151), 0912.3010v1, p. 2, and the published version, p. 530 (N187), math/0208233 (N144, N145, p. 5). On N180 the label "[8]" of the print is replaced by "[PZ1]"; the sheet explains it. For N062 I also read Marshall and Smith (1999), pp. 94–96: the same question, posed there as equivalent to the conjecture of Ortel and Smith. The restatements are right, except for the clause on N019 and the second sentence on N068.

## Literature
Searches of 22 December 2026, 05:50–06:20 PT: arXiv, Crossref, DataCite with Zenodo, and in a citation index the papers that cite the 14 sources; one large index was not available. The third sweep of this night (`catalog/recheck/sweep3_A.md`, `sweep3_B.md`, `sweep3_C.md`) covers all twelve problems, without a hit.
- I found no text that answers one of the 12 questions, and no earlier partial answer that is missing on the sheets.
- Seen and without influence: arXiv:2610.35949 (separated Orlicz bumps; cited on N018 and N020–N022), 2611.35593 (cited on N150), 2612.10338 (S. Murray, 7 December 2026: bipartite Schreier graphs with two ends; cited in the paper on N196, not on the sheet, and not needed there), 2603.05382 (screened before), 2109.10752 (conformal maps only).

## House style
All 12 sheets: author line right (in the PDF directly under the title); the disclosure sentence exactly once; no other company, product, model or assistant name; no e-mail address. The PDFs correspond to the sources. The papers cited are final, with the numbers of pages and versions given on the sheets.

## Changes made on sheets (wording only, PDFs rebuilt, 0 overfull, 0 undefined)
- **N147** (1 place): in the head "the exact order of the best bound is determined up to a factor that depends only on c" is now "the exact order of the best bound is determined: on this sheet for δ ≤ log(1/cap E), up to a factor that depends only on c; in the paper named at the end for all δ > 0, up to absolute constants". The sheet itself does not determine the order for larger δ.
- **N144** (1 place): under "What remains open" the words "(beyond the question of the source)" are deleted, and quotients with cancelling zeros are an item of their own, which says that they belong to the question of the source, that (2) does not cover them, what is impossible, and what the paper proves.
