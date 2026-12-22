Curated by Paata Ivanisvili

# Reverse status audit 1: what is missing for "solved"?

FIRST VERSION, 22 December 2026, 06:30 PT. Problems N010 N013 N017 N027 N028 N047 N051 N052 N053 N054 N055 N058 N060 N066 N069 N082 N084 N088 N089 N091 N093. Rules: `RULES_REVERSE.md`. No progress is claimed here. No sheet and no index entry was changed.

Grades: **A** = nothing missing in a fair reading; **B** = one lemma away, with a concrete idea; **C** = serious open problem, no idea; **K** = only constants or closed forms.

New files of today are used with their present state: "both checks" = hostile audit and blind reconstruction positive; "one check" = audit positive, reconstruction not finished; "unchecked" = constructor only.

## Table

| Problem | The source asks | Missing statement | Grade | Today? |
|---|---|---|---|---|
| N010 | "How can one characterize measures, which provide an embedding for analytic vector valued functions only?" | A quantity computed from μ alone, without an auxiliary operator function, that is comparable to the embedding constant with constants independent of dim H | **C** | no |
| N013 | "what can be said about Z if it almost intertwines two singular unitary operators?" (open-ended) | NOTHING MISSING in a fair reading, after the check of `averaged-wave-operators-2` | **A** | yes |
| N017 | "find a necessary and sufficient condition on the weights u and v such that a Calderón–Zygmund operator T: L^p(u) → L^p(v) is bounded" | A real-variable criterion for p ≠ 2, already for the Hilbert transform; for p = 2 one for a single Riesz transform and arbitrary measures | **C** | no |
| N027 | (a) "It is left to find our 𝔹 to have a sharp estimate from above"; (b) solve the Monge–Ampère boundary value problem, "find the function 𝐁" and the constant C(Q) | (a) nothing; (b) a closed form of 𝐁_Q and of C(Q) | **K** | no |
| N028 | "How much information will be lost on this way?" (programmatic) | NOTHING MISSING in a fair reading for linear operators, after the check of `sparse-information-loss-2`. Strict reader: the same for m-linear operators | **A** | yes |
| N047 | Conjecture 1.1: sup over ℝ^d of \|R^sμ\| ≤ C sup over supp μ | The inequality for s = 1 and for 4/3+η_d ≤ s < d−1 | **C** (B for s < 3/2) | part |
| N051 | Classification: is every good AD-regular n-reflectionless measure flat? | Flatness for 2 ≤ n ≤ d−2; first case n = 2, d = 4 | **C** | no |
| N052 | Question 1.2: (a) s ∉ ℤ: is μ = 0? (b) s ∈ ℤ, AD-regular: is μ flat? | (a) for non-integer s in [4/3+η_d, d−1); (b) for 2 ≤ s ≤ d−2 | **C** (B for part (a) if s < 3/2) | part |
| N053 | "it would be of interest to construct an AD-regular measure supported on an unrectifiable set for which the conclusion of Theorem 1.1 holds" | There is no (or: there is a) non-flat AD-regular measure that is reflectionless for z̄/z² with constant density h | **B** | maybe |
| N054 | "The full characterization of them is still unknown" (measures with C(ν) = 0 ν-a.e.) | A description of all densities g on a given rectifiable set E; which sets carry positive solutions | **B** (close to A) | part |
| N055 | Question 10.4: μ(B(0,R)) ≥ R^{s/2+ε} for all large R? | The bound for the s ∈ (1,d−1) outside three intervals, in particular for all integers s | **C** | no |
| N058 | "Proving that (iii) implies (ii) or (ii) implies (i) without going through (iv) appears to be non-trivial" | A direct proof for s > 13, d−s > 13, d ≥ 52 (after the check of parts A3, A4) | **B** | maybe |
| N060 | "If one could provide a full description of the reflectionless measures ..."; "an interesting open problem" | A description of the reflectionless measures that are not product measures | **C** | no |
| N066 | "Find the order of decay of P{N_z > N}" | −log P{N_z ≥ N} ≥ N^{7/5−o(1)}, or a cheaper construction | **B** | maybe |
| N069 | "Describe all possible skeletons ... realized with positive probability" | The list for N ≥ 4; that almost every configuration is Morse–Smale | **C** | no |
| N082 | "It remains unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential" | One admissible map h with ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖) for every F | **B** (weak) | no |
| N084 | (a) "What is the optimal bound for Vol({u>0}) in terms of its doubling exponent?"; (b) "It would be interesting to extend Theorem 1.4" to dimension ≥ 3 | (a) nothing (solved in the literature); (b) the bound a(log λ)^{1−n} for smooth metrics that are not real-analytic | **A** for (a), **C** for (b) | no |
| N088 | Bogomolny–Schmit: Var N(f_n) = (b+o(1))n², Gaussian fluctuations | (a), (b) for all components. For a disproof of (a): the coefficient of N(f_n) along h_n does not tend to 0 | **C** | no |
| N089 | "the sharp asymptotic upper bound is not known yet" | The value of κ_N; now 0.2510 ≤ κ_N < 1/j_{0,1} = 0.4158 | **C** | no |
| N091 | "Estimate the mean number of large components" | The order n^{2α+o(1)}; any nontrivial lower bound | **C** | no |
| N093 | (a) is vol(G₀) finite almost surely? (b) an efficient tail estimate | (a) for the random plane wave in the plane, for instance: four-arm probability at level 0 below c/K for infinitely many scales | **C** | no |

## Notes

(One paragraph per problem follows in the final version; the reasons for the grades A and B come first.)

**N013, grade A.** The question has no target: "what can be said about Z". For every compact commutator the operators Z are now described: up to a factor they are the overlaps J₂*J₁ of reducing subspaces of two unitary operators with compact difference, and conversely (both checks). In the rank-one case, which the source stresses, everything is known: Z is an exact intertwiner plus a two-weight Cauchy transform (Kapustin), and the boundedness of these transforms is characterized. The natural substitute for the wave operators, the averages of U₂^nZU₁^{−n}, is understood too: they converge for rank one, agree asymptotically for rank two, and in general they need not agree. The new target (unchecked, audit running) says exactly for which spectral measures past and future agree, and shows that both limits can exist and differ for every rank ≥ 3. The only open item on the sheet, testing conditions for rank ≥ 2, is our goal and not the source's.

**N028, grade A.** "How much information will be lost on this way?" The answers: for all operators together nothing; for two weights and operators with cancellation an unbounded amount; for one weight a logarithm against the whole class, the power 1/4 of [w] for the Hilbert transform, and the power 1/2 for one Riesz transform (one check), with a criterion (Janson–Uchiyama) that decides between the powers. The quantification asked for exists. A strict reader can say that the source speaks about m-linear operators; there only "nothing is lost for the whole class" is proved.

**N053, N054, N058, N066, N082, grade B.** See the final version.
