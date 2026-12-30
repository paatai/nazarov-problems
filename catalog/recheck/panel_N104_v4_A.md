Curated by Paata Ivanisvili

# N104, fourth round, member A (30 December 2026, 11:55 PT)

## Vote: GREEN, solved, the answer is yes. About 70 to 30

I voted "half" on 29 December (80 to 20). The condition that I set then is met now.

**Status sentence:**

> solved, as far as a remark about a method can be: yes, one can go from (1.1) to (1.3), for all n, all convex bodies, all Borel sets A and all δ. (1.1) for half-space cuts of convex bodies in all dimensions gives the log-concave form of the Brunn–Minkowski inequality for convex bodies; a change of scale gives the exponent 1/n; the rest is the known reduction to segments. For homogeneous measures on cones (1.1) in all dimensions is also necessary for the sharp inequality. *Limits:* for the volume alone one can quote the Brunn–Minkowski inequality instead of (1.1); (1.1) is used only for half-space cuts, not for A; no derivation without the reduction to segments is known.

## What the source asks

P. 55: (1.3) "becomes (1.1) in the limit as n → ∞. Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn–Minkowski inequality and its log-concave variant." An implied question about a method; volume, every n, all K, A, δ. No means are named. Sheet and catalogue name the same class (rule 8); all of it is covered. The sheet lists as open "a derivation in which (1.1) is really used, that is, in which it cannot be replaced by the definition of A_δ", or a proof that there is none. The first is there now.

## Reasons

1. **(1.1) does the work.** It is the only inequality that is used. If it is deleted, the Brunn–Minkowski inequality for convex bodies is missing, and the other steps do not prove (1.3).
2. **The exponent comes from a change of scale**, as in the model that the source names.
3. **The definition of A_δ cannot take its place.** It speaks of lengths on segments and holds whatever the measure is; but for homogeneous measures such as |x|^d dx the sharp inequality is false (Theorem 2). An input about the measure is needed, and (1.1) for caps is one.
4. Own check of Proposition 1 (from (1.1) to Brunn–Minkowski): by hand, and on an example with boxes in the plane, there with m → ∞ already carried out. Correct.

## The old objections, one by one (rule 9)

| Objection | Removed? |
|---|---|
| Review: "the derivation doesn't need the dimension-free inequality" | **Yes** for the new derivation (Theorem 1). For homogeneous measures the sharp inequality implies (1.1) in all dimensions (Theorem 2), so nothing weaker suffices. That Brunn–Minkowski can be quoted instead for the volume remains |
| A1, B1, C2: (1.1) only returns the definition of A_δ, and without this step a complete proof remains | **Yes**, Proposition 1, Theorem 2. Without the step the proof has a gap; who fills it by quoting Brunn–Minkowski has the known proof |
| Sheet, duality theorem: every bound for all A with C ⊂ A_δ is an average of the definition | **Yes**, but the theorem stays true, also for caps. It says that an average exists *if* the bound holds; it does not prove the bound |
| A3, B2, C3: the strength of (1.1) plays no role, first order is enough | **Yes**, Theorem 3(c): with the first-order form the conclusion is false for some homogeneous measures |
| A3, first half: the class of operations adds nothing | **Falls away**: the new derivation is for A_δ itself |
| B1, C3: the exponent 1/n does not come from (1.1) | **Yes**, Proposition 1 and the change of scale |
| A4, B4: only n = 1. H: "Whether (1.1) can do real work in a proof of (1.3) for n ≥ 2 is open" | **Yes**, Theorem 1, all n |
| C4: as a statement not new | **Yes**, the equivalence for homogeneous measures |
| A2, B3, C1: the authors had this proof | **In part.** The second half is theirs. That (1.1) contains Brunn–Minkowski is not said at any of the seven places where the article names that inequality |
| My condition: other bodies, and a proof "that breaks down if (1.1) is replaced by the weaker inequality" | **Met**, Proposition 1, Theorem 3(c) |
| B's condition: other bodies, also in higher dimensions; the exponent comes out | **Met** |
| C's condition: the same, with bodies "built from K and A" | **In part.** They are convex pieces of K; A decides only how K is cut |
| Reverse audit (22 December): not "the proof by localization" | **No.** The source does not ask for this; B wrote: "I do not object to localization as a means" |

*The known proof with an unnecessary hypothesis?* The second half is the known proof. The hypothesis stands where that proof quotes Brunn–Minkowski. Between two theorems a hypothesis can always be exchanged for another theorem, also in the model of the source; so for the volume alone "needed" has no truth value, and Theorem 2 is the substitute.

## The strongest objection against my vote

(1.1) is used only where the dilation plays no role, and A is never put into it. One goes from (1.1) to Brunn–Minkowski, and from there the authors' own proof goes on. A direct passage for the pair (A, A_δ) is not there.

My answer: the source asks whether one can go, and names no way. To a specialist I would say: (1.1) in all dimensions contains the log-concave Brunn–Minkowski inequality, so your comparison is exact. I would defend this (rule 10). The 30 stand for a reader who wants the direct passage.

## What must be printed, and what would bring me back

The three limits belong on page 1. For the volume, "(1.1) cannot be left out" must not be printed. Back to "half": an error in Proposition 1, or a silent use of Brunn–Minkowski in the reduction to segments (the audit found none).

## How I worked

Order: source (page images of the first round), tests, sheet, new theorems, audit, table of the blind proof; own opinion, green, 70 to 30; then the old reports (A, B, C in full; G, H, I the main points). The task file names the old objections; so I knew their gist earlier. Not opened: B and C of this round. Not checked: the proofs beyond Proposition 1.
