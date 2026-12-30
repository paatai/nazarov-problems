Curated by Paata Ivanisvili

Programs for the sixth part (n = 3, m = 2) of n028_more_blind_reconstruction.md. Needed: python3 with numpy, scipy, clarabel, python-flint, mpmath.

A. Part of the proof (Section 19: the inequality (3.2) for (n,m) = (3,2)).
- poly.py: the normalized form I_1 as a polynomial in the 10 data variables over an arbitrary ring; the table of the functions.
- sym.py: the constraints of K and the symmetric bases of the certificate (exact rational coefficients).
- solve.py, search.py: floating point search. `python3 search.py` (about one minute on 8 cores) writes nodes.npz (7 MB, not stored here): certificates at the 1025 nodes om = j/1024.
- check.py: rigorous check with balls of 128 bits, at the nodes and between them (`python3 check.py` after search.py, some seconds). Output: "intervals 1024 failed 0", residual bound 0.00052 (allowed 0.0035), gap of the linear coefficient 0.000568. The check does not depend on how nodes.npz was found.
- constants.py: exact pattern of the linear part, constants of the S-reduction.

B. Tests. form.py: I_1 directly from its definition (floating point). test_lemma1.py: Lemma 1 for a random polynomial U with 100 digits. test_scaling.py: I_1 against (2.2) for an explicit U. test_certificate.py: the certificate identity and the signs at random points of K. test_series.py: second derivatives in om. test_exact.py: some nodes in exact rational arithmetic (`python3 test_exact.py 0 136 512 1000 1024`).

C. Experiments of level 1, not part of any proof: conf.py (values of u, P, V, D, DF, grad u at (0,1) for sums of Gaussians), lp.py, adv.py, rotconf.py, flat.py, run4.py (linear programs for functions Phi(u,P,V)).
