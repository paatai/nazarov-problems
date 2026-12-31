Curated by Paata Ivanisvili

# N013 with Part E: vote of reader 5 (31 December 2026, 05:28 to 05:33 PT)

**Vote: STAYS GREEN** ("solved in the sense of the source, which asks an open-ended question"). **Odds 65:35.**
This changes my vote of this morning (back to half, 70:30). Condition: the first page contains the sentence below, and "it is not known which K occur" disappears from "Not settled". I have not read the other votes.

## Reasons

1. **What is asked.** Source: "what can be said about Z if it almost intertwines two singular unitary operators?", with "almost" = "up to a compact operator". Catalogue (P024-Q1): "describe the bounded Z with ZU1 − U2Z compact (or of rank one)". Both ask about Z, not about K.
2. **Rule 8, the class "compact".** This morning the sheet had only Z = c·J₂*J₁ with auxiliary operators. E(i) is an "if and only if" for every compact commutator in terms of Z, U₁, U₂ alone. E(ii) says exactly when this means "exact intertwiner plus compact". E(iii) shows that there is no further rigidity, not even for trace class K of arbitrarily small norm; so the answer is the same for "compact", for "trace class" and for anything smaller that allows infinite rank. For finite rank Part D gives the criterion to which the source points.
3. **Rule 9, the objections.**
   - Panel 3: "it moves the question to such pairs; it does not say which Z occur for given spectral measures". Removed by E(i).
   - Panel A, missing for a safer green: its remarks (a) and (b) "checked and printed on the sheet". These are E(iii) and E(i).
   - Panel B, missing: "Part D for compact K of infinite rank, or a proof that the tests do not suffice there". The second is Part D (v).
   - Panel C, if one asks which K occur, and my own objection of this morning: "a necessary and sufficient condition on the spectral measures for trace class commutators of infinite rank". **Such a condition is still not given.** E(iii) answers in another way: it would decide which sequences of arbitrary matrices are bounded. I accept this, as one accepts a proof that a classification problem is wild; and the source does not ask for this condition.
4. **What stays open** is neither a class of operators nor a precise question: tests for infinite rank on vectors that depend on K. (If the vector may depend on K in any way, one vector is enough, as the hostile audit remarks. So the question is only what a natural test is.)
5. **Would I defend it?** Yes: "Infinite rank: compact away from the diagonal, and no other restriction. Finite rank: your two-weight tests. Averages: past and future agree up to rank two, not from rank three on, and the measures for which they always agree are known." I expect the reply "infinite rank was hopeless anyway", not "you left it out".
6. **Why only 65.** The question is open-ended, so the label remains a judgement. E(i) is a lemma of 1975, and E(ii) to (iv) are simple. A strict reader can still say: the source points to criteria, and for infinite rank there is none of this kind.
7. I read the proofs of Theorem E line by line: correct. (iii) also tested numerically (one block, N = 8, 32, 128).

## The sentence for the first page

"For all unitary U₁, U₂, singular or not, a bounded Z has a compact commutator K = ZU₁ − U₂Z if and only if the blocks 1_F(U₂)Z1_E(U₁) are compact for all disjoint closed arcs E, F (Kasparov's lemma, 1975). For infinite rank there is no further restriction: if the essential spectra have a common point at which one of the spectra accumulates, every bounded sequence of matrices occurs as a sequence of blocks of such a Z, with K of trace norm as small as one likes, and a criterion for the trace class K that occur would decide which sequences of arbitrary matrices are bounded (Part E). For finite rank, tests on the two spectral measures decide which K occur (Part D). For infinite rank these tests are not sufficient (Part D, (v)); whether tests of another kind, on vectors that depend on K, can be sufficient is not known."

Also to change: "Not settled" (for every bounded K the existence of Z is equivalent to sup_n ‖Σ_{k<n} U₂^{−k−1}KU₁^k‖ < ∞, Lin and Sine, Badea; so "it is not known which K occur" is not correct as it stands); a dated line in `A1_bellman.md`, P024-Q1 (lines 278 and 279 end with "Not settled: … compact commutators of infinite rank"); line 21 of the same file ("so that no paper can settle them as stated: … P024-Q1").

## Own remark (optional; two numerical examples, checked by nobody else; the vote does not depend on it)

It completes E(iii) to a dichotomy for "which K occur". **If (b) of E(ii) holds, the answer is explicit for every bounded K:** σ(U₁) ∩ σ(U₂) is finite, and K = XU₁ − U₂X with a bounded X if and only if for each common point λ
1_{λ}(U₂)K1_{λ}(U₁) = 0, ∫_{ζ≠λ}|ζ−λ|^{−2} d(1_·(U₁)K*f, K*f) < ∞ for f ∈ ker(U₂−λ), ∫_{ζ≠λ}|ζ−λ|^{−2} d(1_·(U₂)Ke, Ke) < ∞ for e ∈ ker(U₁−λ).
*Proof.* A common accumulation point of both spectra violates (b). So the common points are finitely many, and each one is isolated in σ(U₁) or in σ(U₂). Take small closed arcs around them, with end points outside of the spectrum in which the point is isolated. All blocks except the blocks (λ,λ) have disjoint spectra, so there the equation has a unique bounded solution for every right side (Rosenblum). If λ is isolated in σ(U₂), the block (λ,λ) reads Y(U₁−λ) = 1_{λ}(U₂)K on the arc; a bounded Y exists if and only if K*f is in the range of (U₁−λ)* for all f ∈ ker(U₂−λ) (closed graph theorem), and this is the first integral; the second one is finite automatically. The other case is symmetric. ∎
So: either finitely many explicit conditions, or all sequences of matrices.
