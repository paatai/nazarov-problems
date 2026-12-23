Curated by Paata Ivanisvili

# Hints for the second result (target `heat-smoothing-p4`, `blind_statements_A2.md`). Open only if you are stuck; say in your report which hints you used.

1. Write f = sum_n f_n (levels n), f_n = :<T_n, x^{tensor n}>: with symmetric tensors T_n. Wick's formula expresses E f_{n1} f_{n2} f_{n3} f_{n4} as a sum over pairing patterns k = (k_ij) (4 vertices, no pairs inside a vertex) of (prod n_i!/prod k_ij!) times a full contraction C_k.
   With K = sum k_ij, E f^3 Lf - λ E f^4 has the coefficients (K/2 - λ) prod n_i!/prod k_ij!. Since all four vertices carry tensors of the same f, only the coefficients of the S_4-orbits of patterns matter.
2. Squares: for a, b >= d and k contractions, T_a x_k T_b has p = a - k and q = b - k free slots, symmetric in each group. Put the first p slots on a p-subset S of {1,...,l}, l = p + q, and project the functions of S onto the irreducible representation of S_l of shape (l-j, j) (harmonic functions on j-subsets). The kernel is a function of |S cap S'| only, and the squared norm of a combination is a positive combination of contractions of patterns: k12 = k, k34 = k', k13 = |S cap S'|, k14 = p - k13, k23 = p' - k13, k24 = q - p' + k13.
3. Hence, for a given window and λ, a finite family of positive semidefinite matrices B_{l,j}, one linear equation per orbit and no dependence on m, is a proof for all m. This is a semidefinite program; it is feasible for the λ of the statement file.
4. To make it exact: rescale, solve with some slack, round to rationals, correct with an exact least-norm solution of the linear equations, and verify positive definiteness by exact elimination.
5. Data: rational certificates in `code_A/cert_d_D.json` (index triples (a,b,k) and matrices B for every (l,j)); an exact checker is `code_A/check_cert.py`. For the semigroup form differentiate E (S_t f)^4.
