Curated by Paata Ivanisvili

# Panel, member H: N104 (sharp dilation inequality and the dimension-free one)

30 December 2026, started 02:24 PT, finished 02:36 PT. Read first: the printed introduction (Zapiski 351, pp. 54–57), then the sheet. First opinion (02:27 PT, before any earlier vote and before the note for the panel): "I lean to green only if that omission is not a natural way to go; this I have to check." (The omission: cores that depend on A.) The check decided against green, see reason 2. Reports of G and I not opened.

## Vote: STAYS HALF. About 75 to 25.

**Status sentence.** "Partial. The source has a remark about a method. For n = 1 one can pass from (1.1) to (1.3) by a change of scale: insert a long interval. For n ≥ 2, applications of (1.1) or (1.2) to other bodies and measures through affine maps, with core points that are known for all A with C ⊂ A_δ, do not give (1.3) unless some of them shrink to segments. For n ≥ 2 this class does not contain the analogue of the change of scale that is used for n = 1. Whether (1.1) can do real work in a proof of (1.3) for n ≥ 2 is open."

## What the author asks

Half a sentence, a remark: (1.3) "becomes (1.1) in the limit as n → ∞. Although it is not clear whether one can go in the opposit direction …". No means and no case are named; the paper never returns to it. Our restatement adds "by homogeneity"; so it asks for less than the source.

## Reasons

1. **The new theorems are real progress.** The class is precise, it may use the definition of A_δ, and it contains the Brunn–Minkowski step (one application, parameters chosen after A). What they prove is a "no" for this class, not for "going in the opposite direction".
2. **The class leaves out the step that the sheet counts as "yes" for n = 1, and this step works for the same pair (K,C) when n ≥ 2.** For n = 1 the sheet inserts an interval of length R at a point of A_δ. The same formula for n ≥ 2 inserts a ball at the apex. Let Σ be the set of directions of K, G = K∖A,
   K_R = {x in the cone: |x| < 1+R}, A_R = {|x| ≤ s+R} ∪ {|x| > s+R, (|x|−R)x/|x| ∈ A}.
   (1.1) for (K_R, A_R) gives in the limit R → ∞, as for n = 1, ∫_Σ|{r: rω ∈ G}|dω ≤ δ(1−s)|Σ|. As e ↦ ∫_{1−e}^1 r^{n−1}dr is concave, |G| ≤ |B_0| follows. This is (1.3) for the pair of Theorems A and B, with a measure (density |x|^{1−n} on K) that is not near any segment.
   *Proof of the core property.* Fix ε > 0. It is enough to treat G = a finite union of cubes, with δ+ε for δ (inner approximation by compact sets, then small cubes). Let x ∈ K_R, |x| ≤ s+R, y ∈ K_R, and let [e,y] be the part of [x,y] with |·| ≥ s+R, T = |e−y|. On [e,y] the function |·|−(s+R) is convex and increases from 0 to at most 1−s, so T ≤ C√R and the direction changes by at most C/√R. (i) If |x| ≤ s+R−1/δ, convexity gives T ≤ δ|x−y|. (ii) If the direction of e is not close to the null set of directions whose ray is tangent to a face of G or meets an edge, the set {r: rω ∈ G} is nearly constant along [e,y]; it fills at most the share δ+ε of every interval [s,s+ρ], and by convexity the part of [e,y] outside A_R is at most (δ+2ε)T. (iii) If x has such a good direction but e has not, then |x−y| ≥ cR ≫ T. So only points with |x| > s+R−1/δ and bad directions can fail; their share of the shell is as small as we like. ∎
   Numerical tests for n = 2 and 3 agree; there is no second reader yet. The map is not affine and the core depends slightly on A: both omissions are named on the sheet, and the hostile auditor counts both among "the most natural ones" (his Section 5, item 6).
3. **So "n = 1: yes, n ≥ 2: no" is not a fact about the question.** With one meaning of "derivation" for both cases the pair of the theorems gives "yes" twice. With the stricter meaning of the earlier panel ((1.1) has to do real work) the "yes" for n = 1 is in doubt as well, because there, too, (1.1) enters only to first order and gives nothing that the definition of A_δ does not give directly.
4. **Not "yes" either.** The insertion gives (1.3) only for such pairs, and (1.1) does no work in it.

## Earlier votes (A, B, C: half)

| Reason or missing item | Removed? |
|---|---|
| "a theorem that there is none", for a class that may use the definition of A_δ (A, B, C) | In its wording **yes**: Theorems A and B are such a theorem. I do not repeat this reason. |
| "a derivation that applies (1.1) to other bodies … and in which 1/n comes from this application" (B, C) | **No.** |
| *New reason:* the class excludes the step accepted for n = 1, and that step succeeds for the same pair | stated openly in 2 |

## Strongest objection against my vote

The three earlier members asked for exactly this kind of theorem, and it is there. The insertion supports its message: (1.1) gives nothing beyond the definition on segments. To half a sentence nobody will give a sharper answer.
*My answer.* The message is plausible, but it is not what the theorems say or what the label would print. A reader can contradict the printed "no" with the step from our own section on n = 1.

## What is missing

- *For "no":* a statement that survives the insertion, for instance that applications of (1.1) with certified cores never give more than averages of the definition over segments; or a pair for which also maps that are not affine and cores that depend on A fail.
- *For "yes":* for n = 2, all K and A, a proof of (1.3) in which (1.1) does more than return the definition.

## For the sheet and the draft paper

- "Other bodies do not help" (heading; title of the paper) is too strong: add "through affine maps". The first paragraph and "What is not covered" should mention the insertion of a ball, after a second reader has checked reason 2.
- problem_S.tex should not be printed as it is. "Disproved" would not fit in any case: the source makes no claim.
- I noticed no error in Theorems A and B; reason 2 does not contradict them.
