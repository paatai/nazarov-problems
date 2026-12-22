Curated by Paata Ivanisvili

# Hints (level 2) for `blind_statements_A2.md`: main steps, no proofs.

1. The quantity R(f) is invariant under f_[k] -> f_[k] o A^{-1}, A in GL(n). Use this to put f near 1 into the form a pi_A(1+h) with h orthogonal to the constants and to the harmonics of degree 2.
2. The eigenvalues of Lambda on harmonics of degree 2j are products; compare (q-1)(eigenvalue)^2 with p-1. Equality holds exactly for degree 2, and there is a gap for degree >= 4.
3. f is only small in L^p with p < 2, so h may be large on a small set. Split h = h 1_{|h|<=tau} + h 1_{|h|>tau}; use convexity inequalities for |1+t|^p (p < 2) and |1+t|^q (q > 2) with a sharp
   quadratic term. The bad terms are controlled because Lambda maps L^p into L^2 and into L^q (for the latter: the Fourier transform on weak L^p).
4. C2 from C1: compare the L^p distance of rho_K^{n-k} and rho_E^{n-k} with |K triangle E|.
5. C3 from C2: a compactness argument in isotropic position; the bathtub principle identifies the limit.
