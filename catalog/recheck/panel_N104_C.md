Curated by Paata Ivanisvili

# Panel, member C: N104 (Bobkov, Nazarov 2007, Section 1, pp. 54–55)

29 December 2026, 21:51 PST. I did not open the reports of A and B. First opinion at 21:48, before the audit, the blind reconstruction and any earlier reading of N104. I knew the source from the vote on N105.

**Vote: STAYS HALF.** About 80 to 20.

**Status sentence.** "Partial. Both inequalities are theorems; the question is about a derivation of (1.3) from (1.1). For n = 1 there is one, by a change of scale. For n ≥ 2 none is known. Known is what cannot work: the formal properties of A ↦ A_δ (monotonicity, compatibility with affine maps) are not enough. With one more property of A_δ, on the prolongation of intervals, (1.1) implies (1.3) for every operation of this kind; but for A_δ itself this proof is the known proof of (1.3) by localization, in which (1.1) plays no role."

## What the source asks

A remark in half a sentence, no question: (1.3) "becomes (1.1) in the limit as n → ∞. Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn–Minkowski inequality and its log-concave variant."

| Words | What they are | State |
|---|---|---|
| "(1.1)", "(1.3)" | two statements about one operation, A ↦ A_δ; every n | both theorems, (1.3) in the same article |
| "go in the opposit direction" | a passage from (1.1) to (1.3); the means are not named | n = 1: yes. n ≥ 2: open |
| "very similar to … Brunn–Minkowski" | the model: there the passage is a change of scale, and it gives the exponent 1/n | not found for n ≥ 2 |

## Reasons

1. **The bare implication cannot be meant.** The authors prove (1.3) a few pages later, by localization, and still write "not clear". So a proof of (1.3) in which (1.1) does no work is not what they miss. This uses only the source, not the words "by homogeneity" in our restatement.
2. **In the case that the source names, (1.1) does no work.** The source speaks of A_δ only. For A_δ the one step of Theorem 4 that uses (1.1) gives back the definition of A_δ. Without this step a complete proof of (1.3) remains, Fradelizi's of 2009. The sheet says this itself.
3. **Even for the general operation (1.1) enters only to first order.** *Own check of the auditor's remark:* in Step 1 the hypothesis |A|/|K| ≥ 1 − δt − Ct², t = 1 − |A♭|/|K|, on long intervals and with any constant C, is enough: it gives |[x,y]∖A| ≤ δh + Ch²/R → δh. So the exponent 1/n does not come from (1.1). It comes from the 1/n-concavity of the volume, through localization.
4. **As a statement Theorem 4 is not new.** It follows from Theorem 3, on the sheet since 22 December with the label "partial", and the theorem of the source. New are the proof and one example.

## Earlier votes

No panel has voted on N104. The earlier reason for "partial" is in `reverse_audit_2.md`, missing: "For n ≥ 2: a derivation of (1.3) that applies (1.1) to other bodies and sets and does not repeat the proof by localization; or a theorem that there is none." Theorem 4 does **not** remove it: it applies (1.1) only to intervals and repeats that proof. The other half, "a theorem that there is none", is known only for arguments that use no more than the formal properties (Theorem 2, already on the sheet on 22 December).

*Compared with N105 (green, my own vote).* There the source asked whether some plan gives the sharp inequality. Monge's map is such a plan, and the information that it carries gives the inequality; that it is built from needles does not make it superfluous. Here the thing that is asked about, (1.1), can be deleted from the proof.

## Strongest objection against my vote

The source does not say which means are allowed. For the one operation A_δ the implication has no truth value of its own; a class of operations is the natural way to give it one. In this frame Theorem 4 is a true implication, (1.1) is really needed (without it A♭ = A is a counterexample), no assumption can be dropped, and by Theorem 3 no larger operation is possible. A more precise answer to half a sentence can hardly be expected.

*My answer.* The frame is ours, not the source's (rule 2). In this frame (1.1) serves only to show that A♭ is contained in A_δ; after that, the theorem of Bobkov and Nazarov is proved again without it. This explains well why the passage is hard to define. It does not show that one can go it.

## What would change my vote

- *To "solved":* for n ≥ 2 (n = 2 is enough to begin with) a derivation of (1.3) that applies (1.1), or (1.2), to other bodies, sets or measures built from K and A, and in which the exponent 1/n comes from this application.
- *To "disproved":* a theorem that excludes such derivations in a precise class of arguments that may use the definition of A_δ, and not only the properties in Theorem 2.

## Noticed

- The sheet should say that Step 1 uses (1.1) only to first order (reason 3). It makes the paragraph "What this says, and what it does not say" sharper.
- header_solved.tex contradicts itself in substance: it says "solved" and, two sentences later, that in the proof for A_δ "(1.1) plays no role".
- Our restatement adds "in the way … by homogeneity", which is not printed. This asks for more than the source. My vote does not use it.
- *Second reading of the example without monotonicity* (SHEET_READY: checked by the integrator only). I checked it by hand: compatibility with restrictions and liftings, (E), (1.1) on intervals, and that removing the points with a rational coordinate changes A♯ only by a null set. It is correct.
- I found no error. I also followed Steps 1 to 3 of the proof of Theorem 4 line by line and found no gap; this is not an audit.
