Curated by Paata Ivanisvili

# Code for `constructor_A.md` (target cube-poincare-even-exponents, problems N207 and N205)

Part of the proof of Theorem 1 (exact arithmetic, about one second each):
- `certificate_q8.json`, `certificate_q6.json`: the numbers c_{kl}, the vector v and the matrix G of Lemma 3.1. Only q = 8 is needed for Theorem 1.
- `verify_gauss_1.py` (standard library only): coefficients of forms in (g,m,z,b), and exact LDL^T pivots.
- `verify_gauss_2.py` (needs sympy): symbolic differentiation of s, expansion in (g,m,b,x), and leading principal minors by the Bareiss algorithm.
Run them without the option `-O`, which would disable the assertions.

Evidence only (floating point):
- `numerics.py`: sanity checks of Theorems 1 and 2 and of the critical exponent in Gauss space. Output: `numerics.txt`.
- `two_block_search.py`: gradient ascent for the dual inequality on large cubes, functions of one, two or three block weights. Output: `two_block_search.txt`.
- `gaussian_limit_sdp.py` (needs clarabel): the semidefinite programs of section 7 in the central limit regime. Output: `gaussian_limit_sdp.txt`.
- `cube_meanzero_sdp.py` (imports the previous file): the semidefinite program of section 7 on the cube, for mean-zero g and q = 6. It appears to have no solution (not certified). Output: `cube_meanzero_sdp.txt`.
