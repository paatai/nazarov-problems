Curated by Paata Ivanisvili

# Panel, member C: N010 (Nazarov, Treil, Volberg 1997, Section 4, item 4)

29 December 2026, 20:07 PST. I did not open the reports of A and B. My own opinion was written at 20:04, before I opened the votes on N054; the paragraphs on N013 I knew from the vote on N105.

**Vote: STAYS HALF.** About 80 to 20.

**What the source asks.** An open-ended question: "How can one characterize measures, which provide an embedding for analytic vector valued functions only?" The sheet quotes it exactly.

**"Only"** has two readings: the embedding is wanted for analytic functions only, or the measures embed the analytic functions but not the antianalytic ones (item 3, just before, asks for an example of this). The sheet takes the first reading and does not say so. It does not ask for less: the antianalytic embedding of μ is the analytic embedding of its mirror image, so a criterion for the first reading gives one for the second. My vote is the same for both.

## Reasons

1. **What the source itself counts as a characterization.** For dim H = 1 it has two: a condition on μ (Theorem A: μ(Q_J) ≤ C|J|) and a test on explicit functions (Corollary B: f = χ_J). It shows in the dyadic model that the first fails for dim H = ∞, and then asks its question. For dim H = ∞ the sheet gives nothing of either kind; Theorem 2(a) is a test, but on all bounded analytic functions and not on explicit ones.
2. **The authors were close to a criterion like Theorem 1 before they asked.** Theorem 1 needs an unknown bounded function. That such embeddings are vectorial Hankel operators is Treil's own remark of 1989 (he says so in arXiv:1201.0063, Section 3.1; I checked the identity for operator measures numerically), and Page's theorem of 1970 then gives at once "there are bounded analytic Θ_j …". Form (c) is new, but it is again the existence of a function. If this counted, the question would have been settled by known theorems when it was printed.
3. **The literature reads it in the same way.** For the closely related Hankel operators Rydhe (2017) calls the Nehari–Page description "of an abstract nature"; "finding concrete conditions" has "proven to be notoriously difficult". In his next paper (2018) he writes: "It is of interest to characterize the class of measures μ for which such embeddings are bounded."
4. **A special case counts as open.** The question contains the Carleson measures of H²(𝔻²). Chalmoukis and Dayan (2025): "a complete characterization … has yet to emerge". Theorem 1 applies to them, but it is not what is meant there.

## Strongest objection against my vote

The source does not print "checkable"; the word is ours. Theorem 1 is an "if and only if" for every μ in every dimension. Theorems 2 and 3 show that both kinds of the source must fail for dim H = ∞: conditions that are symmetric, and families of test functions that are fixed in advance and not enormous. So the sheet says how one can characterize and how one cannot. N019, also a "how" question, became green in a similar situation.

*My answer.* I do not use "checkable"; I use Theorem A and Corollary B. In N019 the answer is a condition computed from the averages of the measures, the kind that its source uses. Here this kind is missing and not excluded: tests on functions that depend on μ remain possible, as the sheet says. I used the same measure for N034; there the authors' own standard was met.

## Earlier votes on similar questions

- N013 (partial, 3 of 3): "a true 'if and only if', but it moves the question to such pairs" (reader 3). Theorem 1 has the same pattern.
- N054 (partial, 6 of 6): the criterion "gives no test easier than the equation" (reader 4). This fits, but two of the six votes cite the label of N010, so they are no independent support.

## The smallest theorem that would change my vote

Theorem 2(a) with explicit functions in place of *all* bounded analytic F: a formula that computes from the operators μ(Q_J), for every arc I and unit vector x, an analytic F_{I,x} with ‖F_{I,x}‖ ≤ 1 (not as the solution of an extremal problem), such that with an absolute constant C, for all μ and all H,

C(μ) ≤ C · sup_{I,x} |I|⁻¹ ∫_{Q_I} (dμ F_{I,x}, F_{I,x}).

A condition on the operators μ(Q_J) alone, with constants independent of dim H, would do as well; so would a theorem that excludes both in a precise class.

**Status sentence.** "Partial. μ embeds H²(H) if and only if a certain bounded analytic operator function exists (every dimension, absolute constants); this is a way to prove an embedding, not a test for a given μ. The two ways known from the scalar case fail for dim H = ∞: Carleson's condition, with every condition that does not distinguish μ from its transpose or mirror image, and every test on functions fixed in advance, unless the family is enormous. Open: a condition on μ, or a test on functions computed from μ, with constants independent of dim H, already for the Carleson measures of the bidisc."

## Noticed

- The sheet should say which reading of "only" it takes, and why nothing is lost.
- No error found; I did not check the proofs again. The paper of 2002 with Pisier, where the authors return to item 3, was not accessible to me.
