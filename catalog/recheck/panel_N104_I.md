Curated by Paata Ivanisvili

# Panel member I: N104 (Bobkov, Nazarov 2007, pp. 54–55: from (1.1) to the sharp inequality (1.3))

30 December 2026, 02:24 to 02:32 PT. Order: source (pp. 54–57, PDF on the page of the first author), sheet, text of the new theorems, own first opinion (written down at 02:28), then the votes of A, B, C, the audit, the blind reconstruction, the note for the panel. The reports of G and H were not opened.

## Vote: GREEN solved. About 65 to 35

**Status sentence that I would print.** "Solved, in the sense in which a remark on a method can be solved. For n = 1 one can pass from (1.1) to (1.3), by a change of scale. For n ≥ 2 the step that works for Brunn–Minkowski fails: finitely many applications of (1.1) or (1.2) to other bodies, measures and sets made of affine copies of A never give (1.3), and infinitely many (one copy of A, the outside of K added) give it only if some of them look like segments, where (1.1) says no more than the definition of A_δ. Derivations of another kind are not excluded."

## What the source asks

A remark on a method in half a sentence, no precise question: (1.3) "becomes (1.1) in the limit as n → ∞. Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn–Minkowski inequality and its log-concave variant." It names one operation, A ↦ A_δ, every n, and one model. In the model the way back is one application of the weaker inequality to rescaled bodies with another parameter.

## Reasons

1. **The model is decided.** Theorem B covers this step: one or finitely many applications, any convex body, any dimension, any log-concave measure, any δ′, several affine copies of A. If the application is chosen after A, as for Brunn–Minkowski, where the parameter depends on the volumes, Theorem A(b) covers it for one copy of A, up to segments. For n ≥ 2 the answer is no, for n = 1 yes.
2. **The class is natural.** Arguments may use the definition of A_δ on all segments to find core points. Enlargements, restrictions, liftings and tensor powers are inside.
3. **The exception is not a loophole.** Applications to segments suffice (Theorem A(a)), but this is the localization proof. The authors give a proof of this kind in the same article and still write "not clear".
4. **The facts are new**, as far as the searches show, and checked: the audit finds both theorems valid (its fixes concern the description of the scope), and the blind reconstruction proves both from the statements alone.

## The earlier votes (A, B, C: half; 80 to 20, 85 to 15, 80 to 20)

| What they named as missing | Removed? |
|---|---|
| A: "first a definition of 'derivation' that admits the definition of A_δ and the Brunn–Minkowski argument, then a proof that no derivation exists for n ≥ 2" | Yes, for finite families; for infinite ones with one copy of A, up to segments. The definition of A_δ is admitted for core points that serve all A with C ⊂ A_δ. |
| B: "a theorem that no such proof exists, for a class of arguments that may also use the definition of A_δ on segments" | Yes, with the same remark. |
| C: "a theorem that excludes such derivations in a precise class of arguments that may use the definition of A_δ, and not only the properties in Theorem 2" | Yes. |

Their other reasons concern the older theorem on the implication (for A_δ it does not use (1.1)). They stay true, but this vote does not rest on that theorem.

## My first opinion, and what changed it

Before I read the votes I was undecided, slightly towards half, because "whether one can" is wider than any class. After reading them I think that this reason is the weaker one of rule 4: with it no negative answer could ever be accepted, and three readers had said beforehand what kind of theorem would be enough. I also looked at the ways that are left out:
- *Iteration through A_{δ₁}* loses already in the example of the source. For A = K∖B with B symmetric and δ = δ₁δ₂ the set (A_{δ₁})_{δ₂} is strictly smaller than A_δ, because (2/δ₁−1)(2/δ₂−1) > 2/(δ₁δ₂)−1.
- *Cutting K and inserting a slab*, the trick for n = 1: for n ≥ 2 the two pieces of a segment are in general no longer on one line of K, so C ⊂ A_δ says nothing on the second piece.
- *Cores that depend on A:* (1.2) then compares two unknown measures, and one needs another theorem about cores.

This is no proof that these ways fail. The auditor has proofs for cut-and-insert and for cones (finite families), and the constructor has one more addition; they have no second reader, and I do not use them.

## Strongest objection against my vote

The source asks whether one can, and the class of derivations is ours, not the source's (rule 2). The sheet itself says that other derivations are not excluded, among them cores that depend on A, where the key step of the proof is false. If somebody finds such a derivation, "solved" will look wrong. Who gives this more weight than the model of Brunn–Minkowski should vote half, and "partially solved" with the sentence of problem_P.tex would be accurate, too.

My reply: both inequalities are theorems, so a "no" can only be a "no" for a class. This class contains the only model that the authors name.

## If the vote is half: what would be missing

A theorem that also covers cores C′(A) that depend on A, and infinite families with several copies of A; or a derivation of (1.3) for n = 2 by one of these ways.

## For the sheet

1. **The status sentence of problem_S.tex is too strong.** "For n ≥ 2 it is no" for applications "to other bodies" contradicts Theorem A(a): segments are allowed (N = 1), and they give (1.3) for the pair. Add "unless they look like segments", as above.
2. The restatement ("in the way … by homogeneity") is narrower than the printed words. For a negative answer the sheet should say so.
3. "Solved" is the right word, not "disproved": the source conjectures nothing.
4. I noticed no error in the mathematics; I did not check the proofs.
