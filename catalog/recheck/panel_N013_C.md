Curated by Paata Ivanisvili

# Panel, member C: N013 (Nazarov, Volberg 2002, Section 7, item 1)

29 December 2026, 21:17 PST. I did not open the reports of A and B. First opinion at 21:10, after the source and the sheet, before the text of the audits. Not fully independent: I knew the paragraphs of panels 1 and 3 on N013 from the votes on N105 and N010. The vote assumes that audit 2 ends as its preliminary verdict says.

**Vote: GREEN, solved.** About 70 to 30. The words "open-ended question" and the sentence on compact commutators must stand next to the label.

**Status sentence.** "Open-ended question, answered in the form to which the source points. If ZU₁ − U₂Z has finite rank, Z is an exact intertwiner plus a Cauchy transform between the spectral measures (Kapustin), and a joint Poisson-A₂ condition with tests on arcs decides which commutators occur: for rank one in the literature (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen), for every finite rank here. If ZU₁ − U₂Z is only compact, the form of Z is known (here), but not which commutators occur. The averages that replace the wave operators agree for past and future up to rank two (Kapustin, Bessonov), in general not from rank three on (here)."

## What the source asks (archived preprint, pp. 28–29; I did not see the printed pages)

| Words | What they are | State |
|---|---|---|
| "almost—meaning that they are intertwined up to a compact operator" | the general class | form of all Z: Part A(i) |
| "what can be said about Z" | an open-ended question, no target | form, existence, averages: see the status sentence |
| "Even if 'almost' means 'up to rank-one operator' the question is quite interesting" | the only special case | settled in the literature |
| "it leads again to two-weight Hilbert transform and to the critirea of its boundedness" | the kind of answer | rank one: literature; every finite rank: Part D |

## Reasons

1. **Part D is the kind of answer that the source wants.** Its introduction (p. 2) separates two kinds of criteria for the two-weight Hilbert transform. The one "of Helson-Szegö type has been found by Cotlar and Sadosky"; it asks for an analytic function. The one "of Hunt-Muckenhoupt-Wheeden type … is yet to be found". Part A(ii), "there is an analytic function F", is of the first kind, so it was right not to accept it as the end. Part D is of the second kind: conditions on the two measures.
2. **The measure of my vote on N010 is met.** There the kind of answer that the source uses was missing. Here it is given for every finite rank, and no unknown object remains in the criterion.
3. **The decisive facts are new for r ≥ 2.** My own search found only dyadic operators (Bickel, Culiuc, Treil, Wick) and scalar measures (arXiv:2612.32079, 2612.37913).

## Earlier votes (22 December, three times "partial")

- Panel 1, missing: "for rank r ≥ 2 a criterion in terms of the two spectral measures (testing conditions instead of the existence of an analytic function)". **Removed** by Part D(i).
- Panel 2, missing: "for r ≥ 2, conditions on the two matrix spectral measures (for instance a matrix Poisson-A₂ condition with testing conditions)". **Removed**, almost word for word.
- Panel 3, missing: "for singular U₁, U₂ and 2 ≤ r < ∞, a condition on the spectral measures … (of testing type, as for r = 1)". **Removed.** Its remark on Part A(i), "it moves the question to such pairs", stays true for infinite rank.

None of the three named infinite rank as missing, although panels 1 and 3 discuss the compact case. To keep "partial" for it now would be the replacement that rule 4 excludes. (`reverse_audit_1.md` had "NOTHING MISSING in a fair reading" already before Part D.)

## Strongest objection against my vote

The source defines "almost" as "up to a compact operator". For compact commutators of infinite rank there is no criterion, only the form of Z, and this form moves the question to other pairs. The only special case that the source names was settled by others.

*My answer.* The source points to the two-weight Hilbert transform; this is about finite rank, and it is enough for the vote. (For infinite rank the same answer seems to be false, see the own remark below.) The credit for rank one stands in the status sentence.

## What would change my vote

- An error in Part D(i) for r ≥ 2. Then the three old votes stand.
- Reading the question as "which compact commutators occur?". Then it stays half. Missing: a necessary and sufficient condition on the spectral measures for trace class commutators of infinite rank.

## Noticed

- **Own remark (sketch, checked by nobody; the vote does not rest on it).** C(r) in Part D is unbounded, and for infinite rank, even for trace class K, A₂ and the tests are *not* sufficient. Take a finite dyadic tree of arcs J, a very lacunary Cantor set on 𝕋 with equal masses s on its leaves, and σ = s⊗I_r. In the gap of J put a point c_J at the distance d_J from one half J′ of J, |J′| ≪ d_J ≪ |J|. Let w = Σ_J (d_J/s(J′))² A_J δ_{c_J} with matrices A_J > 0. Then ‖Tf‖² ≈ Σ_J ⟨A_J⟨f⟩_{J′}, ⟨f⟩_{J′}⟩. The direct tests become the Carleson condition Σ_{J⊂I} A_J ≤ C s(I); A₂ and the dual tests hold with absolute constants if the d_J, chosen after the A_J, decrease fast enough. So ‖T‖ is at least the constant of the matrix Carleson embedding, which is unbounded in r (Nazarov, Treil, Volberg 1997, the source of N010). Shrink such examples until the trace norms of their K_j are ≤ 2^(−j), and take the direct sum. *Test* (r ≤ 6, depth ≤ 5, random A_J): the norms of T and of the embedding agree up to 10⁻⁴; all tests are ≤ 1.5 if the Carleson constant is 1. This would settle a part of item (a) under "Open".
- **If the disk turns green,** the header is not the only place to change: Section 2, "Status", says "no theorem can settle it as stated". In header_solved.tex, "Refinements that are not settled" is too weak for infinite rank; better "Not settled".
- **Credit.** The sheet does not name Cotlar and Sadosky (1979). The source does, and their criterion is of the kind of Part A(ii) for r = 1.
- I found no error; I did not check the proofs again.
