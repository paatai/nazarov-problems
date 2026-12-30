Curated by Paata Ivanisvili

# Panel, member B, round 4: N054 (measures whose principal-value Cauchy transform vanishes almost everywhere)

30 December 2026, started 14:36 PT, finished 14:46 PT. Order: both sources (arXiv versions); the neutral sheet (tex md5 981a7a03…); the catalogue; the delta report R5 and both AUDIT.md; first opinion, 14:41 PT: "Half, about 60 to 40"; then all earlier votes and the review (their numbers I knew from the catalogue). The new reports of A and C were not opened. I did not check the proofs again and noticed no error; two small examples with atoms, recomputed, are right.

## Vote: STAYS HALF. About 70 to 30.

**Status sentence.** "Partial: solved for all finite measures without atoms, open at the atoms. The solutions without atoms, positive or complex, with any support, are exactly the measures given by a planar flat surface with a half-turn and at most one end, a sign of finite variation on it, and a conformal embedding; no equation is left. (The positive ones are also given by folded combs.) Every solution with atoms is given in the same way, but at every atom the equation itself remains. With two or more ends it is not known which surfaces have an embedding that satisfies it, and for purely atomic measures the theorem adds nothing to the definition."

## What the sources ask

Jaye and Nazarov (JN), p. 4, an open-ended remark on the finite measures with C(ν) = 0 ν-a.e.: "The full characterization of them is still unknown". A measure is non-negative there, and atoms are not excluded. Melnikov, Poltoratski and Volberg (MPV), p. 290, on complex measures without atoms: "A full description […] remains an open problem". The sheet and the catalogue ask for all finite measures, positive or complex.

## Reasons (questions 1 to 3)

1. **Without atoms Theorem 2 is a characterization,** for complex measures, too. Where the sign jumps, condition (S) is the equation, written as "the lines do not bend". But "almost every tangent is horizontal or vertical" is the equation in the same sense, and MPV call it the answer for rectifiable combs. What counts is the converse: surface and sign are chosen without ν, every connected surface with at most one end has an embedding (e), every choice gives a solution (a), and no solution is missing (b), (c). That the embeddings are not all described, and that no test for the sign is known, are limits that can stand next to a label.
2. **With atoms it is not.** The condition at an atom is C(ν)(x_j) = 0, the equation of the problem, and (d) shows that the surface does not decide it. This class is named, so it is a gap in the sense of rule 8. It is not a matter of taste, because fuller answers exist in special cases: for positive measures on a line the equation at an isolated atom is an explicit condition on the two sets of the list, (H)(c); for finitely many atoms with masses ±1, or −1 and 2, there are complete lists in the literature.
3. **The second sentence of the problem is answered,** by (4) and (I)(d), not by Theorem 2. Without atoms on a set E the equation forces ν = 0 exactly if E is purely unrectifiable; for all measures on E, up to one point mass, exactly if E has at most two points. For positive measures (E)(a) proves that no Borel condition on compact sets decides it.

## Earlier reasons for half, and the review (rule 9)

| Reason | Removed? |
|---|---|
| Review: "the proof covers only finite positive measures […] unless the complex case is proved and audited" | **Yes** without atoms, Theorem 2(b), (c), (e). With atoms as far as for positive measures |
| Round 3, B: missing is "a list for the complex solutions without atoms that are not carried by a line, a Lipschitz graph or finitely many filled arcs"; A and C similar | **Yes**, Theorem 2(c), (e) |
| 22 December: limits of explicit solutions are "an approximation result" (N054_2, _3; similar the others) | **Yes**, Theorems 1 and 2 |
| Rounds 1 and 2: a test for a given ν is not a description; "which folded combs with infinitely many foldings belong to solutions" | **Yes**, Theorem 1(a), (b), and Theorem 2 |
| 22 December: which sets carry positive solutions | In general there is no Borel condition, (E)(a). Arcs: (J), (L), some cases open. Not asked in print |
| Round 3: one cannot choose the embedding, "it contains the measure" | **In part**: existence (e), criterion for uniqueness (f). For me a limit, not a gap |
| Atoms. N054_2: "for purely atomic measures it characterizes nothing". Reader 5: missing is a condition "that is not the equation itself". Reader 6: a characterization "that does not assume the equation at the atoms" | **No.** Theorem 2(d) keeps exactly this equation. The later rounds wrote "not removed" and "not decisive". So this objection was outvoted, not removed |

## Strongest objection against my vote

The review asked for one thing, the complex case, and it is proved and audited. Its words "covers […] finite positive measures" count positive measures with atoms as covered, although the same equation remained there. MPV put atoms aside on their first page (examples "can also be constructed with little effort"). At an atom the equation is one number, and every description must contain it in some form. So the disk stays half because of a class in which the authors show no interest.
*My answer.* JN allow atoms, the sheet and the catalogue ask for all finite measures, and rule 9 does not let me outvote an old objection. The review put N104 back for a reason of this kind; there I had voted green. For the measures without atoms alone I would vote green, about 80 to 20.

## What exactly is missing

**A condition on the surface and the sign alone (for positive measures: on the comb) that holds if and only if some embedding satisfies the equation at all atoms; or a proof that no Borel condition does this.** Known: for a connected surface with exactly one end, isolated, the end can always become an atom at which the equation holds. If the embedding is unique up to Möbius maps, one point has to be the balance point of all ends (except of an end that lies at it), and the limits have to exist. Open: two or more ends with several embeddings, and atoms that are not isolated.
*First case, to be proved or refuted (own remark, checked by nobody; a numerical test on the exterior of a disc agrees).* Let a connected surface have exactly two ends, both isolated, at 0 and ∞ in one embedding, with the mass m at 0. The other embeddings are f∘Z with f(w) = w + cw² + … at 0 and f(∞) = ∞, up to a factor. Claim: the numbers c fill a closed disc, given by two slit maps, like P and Q in Theorem 1(f), on the double cover of X that is branched at the two ends. Then some embedding with the second end at ∞ satisfies the equation at the first one if and only if C(ν)(0)/m lies in this disc.
*What would change my vote:* such a condition for all surfaces with isolated ends. For finitely many atoms without density I would accept the algebraic equations as the answer.

## For the sheet

- "What is not decided": the gap begins with two ends (Theorem 5(c) in constructor_2). Say this.
- "Every part of both theorems has a hostile audit and a blind reconstruction": for the typical solutions in (f) this is true only when the running check has ended.
- If the majority votes green, "without atoms" and "at every atom the equation itself remains" belong in the label itself.
