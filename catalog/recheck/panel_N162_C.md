Curated by Paata Ivanisvili

# Panel, member C: N162 (Lebesgue constants of Leja points in the plane)

30 December 2026, 09:46 PST. Own opinion written at 09:40 PST (the same vote, 80 : 20), after the source, the statement and the literature on the sheet, and the statement of Theorem 12. Read afterwards: hostile audit 1, the table and the last parts of blind reconstruction 2, the older records, and my own reports on N093, N104 and N010. Not opened: the reports of A and B, and the two checks of Theorem 12 that are still running. The vote assumes that they find no error.

**What the source asks.** A remark on an open-ended question, no conjecture (arXiv version, p. 5): "The disadvantage of our technique is that it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." Nothing else in the paper speaks about the complex setting.

## Vote: GREEN, "solved, the answer is no in general", about 80 : 20

**Status sentence that I would print.** "Solved (open-ended question). The answer is no: the bound does not extend to the plane, whatever the exponent. There is a uniformly perfect compact set K ⊂ ℂ such that for every Leja sequence of K and every A we have Λ_n ≥ n^A for infinitely many n. True in the plane: Λ_n is subexponential for every compact set of positive capacity (V. Totik 2023, not a result of this project); Λ_n ≤ exp(C log⁴n) for every uniformly perfect K; polynomial growth for large classes, for example if K is uniformly perfect and its outer boundary lies in a finite union of segments or of disjoint C^{1,α} curves and arcs. Open: polynomial growth for connected sets in general, already for quasicircles and curves with cusps; the exact growth for uniformly perfect sets."

## Reasons

1. **Every class of sets that the source names on the line now has an answer in the plane:**

| On the line (source) | In the plane |
|---|---|
| regular K: Λ_n subexponential | true (Totik), for all τ-Leja sequences |
| uniformly perfect K: polynomial growth | **false** (Theorem 12); exp(C log⁴n) is true (here) |
| its examples: finite unions of intervals, the classical Cantor set | true for finite unions of segments and of disjoint C^{1,α} curves and arcs, and for all quasiconformal images of the Cantor set (here) |
| Theorem 1: the bound with the exponent 9/8 | false for every exponent, also if it depends on K: take δ = n^{−1/β} |
| Theorem 2: τ-quasi Leja sequences | the same answers: Totik's theorem holds for all τ, and every Leja sequence is τ-quasi Leja |
| Key Lemma: a power of D/Δ | no such bound for the Leja points of all uniformly perfect sets. The proof of the Separation Lemma does not use K ⊂ ℝ; so both lemmas together would give polynomial growth |

2. **The failure is one in substance.** Λ_n exceeds every power, for every Leja sequence of one fixed set, and the hypothesis on K is the source's own.
3. **What replaces the bound is known up to a gap:** exp(C log⁴n) for all these sets.
4. **Specialists read the remark in the same generality.** Pouchol (arXiv:2607.01836, July 2026): "an extension to more general regular compact sets K ⊂ ℂ requires significantly new ideas."

**"Solved", not "disproved".** The source claims and expects nothing, and I know of no conjecture in print that the growth is polynomial for all these sets in the plane. What Theorem 12 refutes is the second half of our own restatement. N053 has the same form ("solved, answer NO").

**Part 1 (Totik).** It is not a result of the project, and the label has to say so in the same sentence. It does not hold the disk back: by rule 3 the weakest part counts, both parts are decided, and the part that was open when the project began is decided here. The literature status stays "partially solved".

## Earlier reasons for "partial"

No panel has voted on N162. The reasons in the two older records are removed:

- Openness record (6 December): "The subexponential part is solved; the polynomial part is open." **Removed:** the polynomial part is decided, the answer is no.
- Reverse audit 3, missing: "For every uniformly perfect K there is C with |w_n'(x_k)| ≥ n^(−C)‖w_n‖_K for all n ≥ 2, k < n." And: "A fair reader will not accept less, because squares are not covered." **Removed:** squares are covered since 29 December, and the missing statement is false.

*My own earlier votes.* N093 stayed half although an artificial example gave the answer "no" for the whole class. There the source itself named fields for which its sentence was still true, and most of the "no" was known. Here the source names no planar set, and the answer is new. N010 stayed half because the wanted kind of answer was neither given nor excluded; here it is excluded.

## Strongest objection against my vote

The source asks "how", not "whether". The set of Theorem 12 is made for the purpose, and it is totally disconnected (audit 1, F6). One more natural hypothesis, K connected, excludes it, and then the question is where it was: for quasicircles, Lipschitz graphs, curves with cusps and continua in general nobody knows whether the growth is polynomial. These are the sets on which one interpolates in the plane.

*My answer.* Connectedness is not a hypothesis of the source; it would also exclude the source's own example, the Cantor set. The theorem on the line holds for all uniformly perfect sets, and the remark asks whether and how it extends. It does not. "For which plane sets is it true?" is a new question, which only Theorem 12 makes necessary. It has to be printed as open, but it does not keep the old one open.

## What stays open and has to be printed

1. Polynomial growth for connected K, already for quasicircles, Lipschitz graphs and curves with cusps.
2. The largest growth for uniformly perfect K, between every power (for infinitely many n; Theorem 12 gives no rate) and exp(C log⁴n).
3. A geometric condition on K that is equivalent to polynomial growth.

## What would bring me back to half

- An error in Theorem 12 (then the panel is void), or a proof only for sets that depend on A. Then polynomial growth with a constant C(K) would not be excluded.
- A sentence in the journal version that names a smaller class of sets. I could open only its abstract, which agrees with arXiv. Somebody with access should compare the paragraph after Theorem 1.

## For the sheet

1. In the restatement "prove polynomial growth" must become a question, marked as our formulation. The head line and "Still open" call the general case open; this is now wrong.
2. Say next to Theorem 12 that K is totally disconnected and that the statement is about infinitely many n.
3. I found no earlier example of this kind (arXiv and web, today; short search). I read Section 7 of the proof (one set for all powers, every Leja sequence) and the step to Λ_n, and noticed no error. Sections 1 to 6 I did not check.
