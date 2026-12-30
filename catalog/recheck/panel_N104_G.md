Curated by Paata Ivanisvili

# Panel, member G: N104 (Bobkov, Nazarov 2007, Section 1, pp. 54-55)

30 December 2026, 02:24 to 02:40 PT. Read first: the article (author's copy, pp. 54-60; the rest searched for later mentions), the sheet, the statements of `constructor_S.md`. **First opinion, 02:27 PT: half.** Read afterwards: verdicts and scope in the audit and the blind reconstruction, the votes of 29 December, the constructor's note and additions. Reports of H and I not opened.

## Vote: GREEN, solved. About 60 to 40.

**Status sentence.** "Solved in a precise sense (a remark about a method; both inequalities are theorems). From (1.1) to (1.3) one can go only through segments, and there (1.1) just returns the definition of A_δ: this is the known proof by localization (for n = 1 a change of scale). For n ≥ 2, applications of the dimension-free inequality to other convex bodies, log-concave measures and values of δ do not give (1.3): no finite list of them does, and infinitely many applications to one copy of A do only if some of them look like segments. Not covered: new cores that are not found from the definition of A_δ alone, unions of copies of A, infinite families with several copies, a technical case with δ near 0."

## What the source asks

A remark in half a sentence, with an implied question about a method: "Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn-Minkowski inequality and its log-concave variant." Named are every fixed n and a model, Brunn-Minkowski: there the weaker inequality is applied once, to other bodies. The means are not restricted, and the article does not come back to it. Our restatement adds "in the way ... by homogeneity". That is narrower than the printed words, so I looked at both readings.

## Reasons

1. **With the printed model the question is answered.** n = 1: yes. n ≥ 2: no finite list of applications suffices, in any dimension, with any log-concave measure, any δ′ and several copies of A (Theorem B). Larger families with one copy, also chosen after A, need members that look like segments (Theorem A(b), one technical case aside). One pair of sets for each n and δ is enough, because (1.3) is claimed for all pairs.
2. **Without restriction of the means one can go, through segments** (Theorem A(a), Theorem 4). The readers of 29 December called this "yes" empty, because (1.1) does no work in it. Theorem A(b) explains why: for this pair (1.1) contributes nothing except on segments, within the class.
3. **A "no" about the derivation of a theorem can only be a theorem about a class.** This class contains the model that the source prints, and it admits the definition of A_δ. The facts are new, and audit and blind reconstruction agree.

## The reasons of the earlier readers for "partial"

| Quoted | Removed? |
|---|---|
| 22 December: missing is a derivation "or a theorem that there is none. The second one needs a definition of 'derivation' first" | Yes: the definition and the theorem are there |
| A: "a definition of 'derivation' that admits the definition of A_δ and the Brunn-Minkowski argument, then a proof that no derivation exists for n ≥ 2" | Yes for finite lists. For infinite families derivations exist, but only through segments, which A did not count |
| B: "a theorem that no such proof exists, for a class of arguments that may also use the definition of A_δ on segments" | Yes |
| C: "a theorem that excludes such derivations in a precise class of arguments that may use the definition of A_δ" | Yes. C would then say "disproved"; I say "solved", since the source conjectures nothing |
| A, B, C: for A_δ itself Theorem 4 uses (1.1) only to get back the definition of A_δ, and "the authors had this proof" (A) | No, this stands. My vote does not rest on Theorem 4 |

## Why I left my first opinion

My reason for "half" was that natural derivations lie outside of the class. I tested the two that look most natural (own checks, no second reader).
- *Iteration, A_{δ₁} in the place of A.* It loses already for n = 1: if K∖A is one interval as near to C as the definition allows, C lies in (A_{δ₁})_{δ₂} only if δ₁δ₂ > δ (δ = 0.5, δ₁ = 0.8: product 0.533). So two steps give less than one.
- *Lower bounds for the size of the new core that hold for every A, without common points.* For K′ = K, uniform measure and δ′ < 1 the set A₀ shows that no such bound gives (1.3). For δ′ → 1 a bound that is good enough already contains the claim, since |A| ≥ |A_{δ′}|.

What is left outside looks technical to me. To vote "half" for it would replace a removed reason by a weaker one (rule 4).

## Strongest objection against my vote

The class is ours, and the sheet itself names derivations outside of it. A later derivation with unions, with many copies of A, or with a better hold on the new cores could reverse the "no"; theorems of this kind are usually called partial answers. My reply is reason 3; the step that the source names as its model is covered completely. A reader who asks for every conceivable derivation will vote half, and I would not call that wrong.

**What would bring me back to half:** for some n ≥ 2, one application outside of the class that is valid for all A with C ⊂ A_δ, sharp for A₀, and not concentrated near a line.

## Before the disk changes

1. *The status sentence of `problem_S.tex` is not correct as worded.* It says "no" for all derivations "that apply the dimension-free inequality to other bodies, sets and measures". Theorem A(a) on the same sheet applies it to intervals and gets the inequality for the pair, and unions of copies are not covered.
2. *Header of both versions:* "Finitely many such applications are never enough" holds for a list that is fixed before A. One application to a segment, chosen after A, is enough for the pair: if |K∖A| > |B₀|, then |{t : tω ∉ A}| > δ(1−s) on some ray, and (1.1) on (−R,1) with large R contradicts this. Proposed: "No finite list of such applications, chosen independently of A, is enough".
3. *Open part of `problem_S.tex`:* "It is not decided whether (1.3) can be derived from (1.1) ... in other ways" is almost the printed remark. Next to a green disk it reads as a contradiction; better: "Not covered by Theorems A and B are ...".
4. The label rests on the checked texts in `targets/dilation-self-improvement-2/`, not on the draft paper, whose audits are pending.

I noticed no error in the statements of the theorems. The proofs were not checked again.
