Curated by Paata Ivanisvili

# Hints for `blind_statements_A.md` (open only if needed, one at a time)

1. Regularize E first. Cut R into cells of length c|E|, with c a small constant depending on q, eta, kappa, and call a cell full if E has
   density more than 1-kappa in it. There are boundedly many full cells.
2. On a cell that is not full, a function with spectrum in q intervals of length b is, up to a tiny error, an exponential polynomial with
   q frequencies and polynomial coefficients; a Turan-type inequality for measurable sets transfers smallness from the complement
   of E to the whole cell. Choose c so that both the Turan constant and the Taylor error are of the form e^{small * b|E|} and
   e^{-large * b|E|}.
3. For Theorem A, separate the pieces of Sigma by smooth frequency cut-offs. The spread of their kernels in time, to precision
   e^{-C b|E|}, is about b|E|/(distance of the pieces) <= |E|/K, which is small against |E| since E* has boundedly many components.
4. Finish with the known case in which one of the two sets is an interval, applied to the largest part of f in one piece.
