Curated by Paata Ivanisvili

# Sketch (target bang-degree-2, constructor A)

Main problem of this folder: the proofs of the claims on N144 and N145 formulated on 21 December. They are complete, see `constructor_A.md`.

Ideas used
1. Exact recursion for flat points: the majorants phi_j <= e^{-1} Psi_j gain a factor e over Bang's lemma; the same recursion runs along a path through zeros of f, f', f'', ... (zeros on both sides of the maximum).
2. Products: Remez inequality with the unrounded degree. Quotients: almost increasing (M_k/k!)^{1/k}. Linear combinations: Cramer's rule and Landau's inequality.
3. Compositions from below: (i) powers of a sine at frequency A(j)/j (factor kappa/e for every j and every weight); (ii) Jensen's formula for the coefficients of exp(iB phi) as polynomials in B (factor q < kappa if A(j)/j is large); (iii) iteration of a map with a repelling fixed point (any weight, some j).
4. Compositions from above: jets and Cauchy's estimate. If the weight is very small before a long critical window, the loss is only j! s^{-j}, and a linear bound survives.

Ideas that fail
- A criterion in terms of sup A(j)/j or sup (M_k/k!)^{1/k} for all log-convex weights: impossible for every phi (Theorems 9 and 10).
- [NSV], Theorem A, for an interior maximum by Rolle's theorem and the bounds |f^{(j)}| <= M_j only: gives (1+d)e instead of e.
