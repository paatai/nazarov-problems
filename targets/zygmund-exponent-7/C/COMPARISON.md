Curated by Paata Ivanisvili

# Comparison of the three proofs of the local theorem (written after constructor_C.md was complete; 29 Dec 20:24 PT; only the first parts of the texts of A and B were read)

* Statement. A: loss C(n rho+1) log^17 n. B: C_eps n^eps (n rho+1), middle fifth. C: A(theta) n^theta (n rho+1) at the centre. A is the strongest; C and B are of the same strength.
* Mechanism. A and B follow one typical point through all scales and sum the costs of the steps (a linear Remez lemma for solid exceptional sets replaces the quadratic one). B uses the same inequality for n^{1-delta/2} terms.
  C uses ordinary induction on n and only ONE cut of the frequency set (first scale at which no cluster has more than (1-t_0)n terms). The multi-scale work is hidden in the induction hypothesis; what is needed from the scales before the cut
  is only that the heights are small off a set of measure (1+eps)|H|. This is shown with profiles (distribution functions of the heights), a dichotomy (upper block / lower block) and a potential = sum of the profile at dyadic measures.
* Tools. C uses only Nazarov's Turan lemma (sup form); no L^2 uncertainty principle, no Remez lemma with linear measure dependence. Common to all three: random shifts and the projection onto the space of linear relations; the two-sided stable recurrence.
* Reduction. A works with sublevel sets of f; C iterates directly and replaces the local structure lemma by column subset selection (volume sampling): f(x+t) = k-term exponential sum in t with frequencies from spec f, up to a polynomial factor.
* What could be merged in a paper: C's reduction (Section 4, one page) with any of the three local theorems; C's local proof as an independent second proof (about 4 pages).
