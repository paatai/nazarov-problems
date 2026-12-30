Curated by Paata Ivanisvili

# Panel, member C: N054 (measures with vanishing principal-value Cauchy transform)

30 December 2026, 00:07 PST. I took no part in the work on N054 and have not opened the reports of the other members. Read first: Jaye and Nazarov (JN), pp. 1 to 5; Melnikov, Poltoratski and Volberg (MPV), introduction, Sections 3 and 5; the sheet (Sections 1 to 3). Not independent: I knew the first lines of panel_N054_1 (vote "partial"). My first opinion (23:59 PST) was green, 55 : 45, because of the word "characterization" and of MPV p. 306. I changed it after I had read the six earlier votes and both audits (both auditors would keep "partial"; the author of the sheet leans to S); reasons 1 and 2 say why.

## Vote: STAYS HALF, about 65 : 35. Version P.

**Status sentence that I would print.** "Partial (open-ended question). Every solution is a sum of point masses and of a density on a rectifiable set. For every finite measure there is a necessary and sufficient condition (positive measures: symmetry of the small level domains of the potential; complex measures: approximate limits of the square of the Cauchy transform); for densities and at atoms it is the equation in another form. On a line all positive solutions are described, which answers the question of MPV on p. 306. Open: a description of the positive solutions off a line that tells which measures there are."

## What the sources ask

JN, p. 4, on finite non-negative measures, atoms allowed: "The full characterization of them is still unknown". MPV, p. 290, on complex measures without atoms: "A full description of […] the (disjoint) class of reflectionless measures remains an open problem." Both are remarks on an open-ended question; that alone is no reason for "half" (N013, N019 are green). What the authors mean by the words can be seen where they have an answer:

| place | the answer there |
|---|---|
| MPV p. 297 (C(μ) = 1 in place of 0), "basically the full answer" | derivatives of the indicator functions of sets of finite perimeter |
| MPV p. 306, "would give a geometric description" | comb-like domains whose boundary is vertical or horizontal almost everywhere |
| JN, lecture notes (arXiv:1307.1156), p. 1, "a characterization of reflectionless measures" (another class) | Proposition 8.5: the measures c·ℋ¹ on lines |

Each of them tells which measures there are: a list, or objects that one can choose.

## Reasons

1. **Where the solutions live, the new criterion is the equation.** By the structure theorem only atoms and densities g on rectifiable sets can occur. For a density U(x+y) = U(x) + πg(x)·dist(y,ℓ) + Re(y·C(ν)(x)) + o(|y|) at almost every x (ℓ the tangent line), and (S) says that the linear term is 0. So (G) adds nothing to what was known about the solutions; its real content is about the other measures: symmetry forces structure. Criterion (3) was already an "if and only if" for every measure without atoms when six readers of six voted "partial"; reader 2 called it "the equation again".
2. **A test on the line.** For densities on ℝ (S) says U′ = 0 almost everywhere with respect to ν, and U′ = C(ν). This is the definition, and MPV still asked their question on p. 306. So a condition of this kind is not what they call a description.
3. **The kind of answer is missing off a line, and it is not excluded.** The sheet says so: no parametrization, and (E)(a) "does not show that no better description exists". This was my measure for N010 (half) and N013 (green).
4. **Atoms.** JN allow them. At the atoms (K) and (Q2) are the equation, as the sheet says; for purely atomic measures the criterion is the definition.

## Earlier votes (22 December, six times PARTIAL)

| missing for them | now |
|---|---|
| Reader 1: "a necessary and sufficient condition on E, or on the pair (E,g) […] which does not pass through approximation. First open case: E on two disjoint analytic arcs." | removed by the letter, (S); in the first case nothing is new |
| Readers 2 and 3: which sets carry positive solutions; for reader 3, for finite unions of C¹ arcs, "or a proof that there is none" | (E)(a): no Borel criterion for compact sets; it "says nothing about finite unions of arcs" |
| Reader 4: "an intrinsic description" that decides at least "which C¹ or real-analytic arcs, and which finite unions of smooth arcs, carry them" | not removed |
| Reader 5: (i) with atoms, a condition "that is not the equation itself"; (ii) without atoms, "a formula, a parametrization or a geometric criterion" | (i) not removed; (ii) removed by the letter |
| Reader 6: with atoms, a characterization "that does not assume the equation at the atoms"; without atoms, more than limits of explicit solutions | first not removed; second removed by the letter |

So a part of the reasons is gone, and what remains is enough: my reasons 1, 3 and 4 are theirs and not new.

## Strongest objection against my vote

The word is "characterization", and (G) is a necessary and sufficient condition for every measure of JN: on ν alone, without hypothesis, without limits, geometric. MPV miss just "criteria to recognize" (p. 306), and their own condition is also the equation, read off from a tangent. N019 is green because of a condition on the measures themselves.

*My answer.* The condition of MPV is about a domain. One can draw such domains, and each of them gives a solution. (S) is about U, and U is not easier to choose than ν. In N019 no precise statement was left; here there is one.

## What is missing, and what would change my vote

For positive solutions without atoms off a line, a description in the sense of p. 306. *A candidate (my sketch, not proved, checked by nobody).* Follow the lines of steepest descent of U from infinity. The line with the angle v ∈ ℝ/2πmℤ, m = ν(ℂ), ends on the support at the level H(v). Almost every point of the support is the end of two lines, v and τ(v), because the field has the same strength on both sides; so τ preserves length, and the pairs do not cross. On a line τ(v) = −v, and {u > H(v)} is the comb-like domain; in general one gets a folded comb. (Numerical test on the solution on the two arcs ±(t+i)^{1/2}, |t| ≤ 1, of a hyperbola: there τ(v) = −v or 2π−v.) For finitely many folds, uniformization should give exactly one solution, up to z ↦ az+b, for every such comb.

**The smallest theorem that would change my vote:** a condition on (H,τ), like (T) on a line, that decides which folded combs belong to positive solutions; or a theorem that excludes every description of this kind in a precise class.

If the question were only about complex measures without atoms (MPV), I would be undecided: there the sets are known exactly, and all solutions are limits of explicit ones in total variation.

## For the sheet

1. Version S prints "solved" and, in the same paragraph, "Still open: a description of the solutions by free data", while MPV ask for "a full description". Version P has no such conflict.
2. Part (G), "In which sense this is a characterization", should say for densities what part (I) says: there (S) is close to the equation, because it is the vanishing of the linear term of U. Now it says this only about the atoms.
3. "Free data" is our word; explain it by p. 297 and p. 306.
4. I noticed no error; I did not check the proofs again. One search of my own found no characterization in print.
