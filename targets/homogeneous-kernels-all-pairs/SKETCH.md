Curated by Paata Ivanisvili

# N056 (all homogeneous odd CZOs bounded => Wolff energy bound), all pairs: sketch

Main problem of this task: **N056**. Written 07:55 PT, 22 December 2026 (work from 06:58 PT).

## Ideas

1. *Linear programming with more kernels* (the lead of `catalog/recheck/reverse_audit_3.md`): positive semi-definite kernels whose vertex sum is a combination of the forms (pq)^{-s}cos^m, m = 1, 3, 5, 7. Works numerically for s = 15, 21, 31, but the margin shrinks fast; no structure for all s was visible. Kept as the fallback (not needed in the end).
2. *Area powers* (survives, complete). Let B^(sigma) be the kernel of `targets/riesz-square-function` of a low order sigma <= 3; it is positive in every dimension. Multiply it by (2 area)^{-(s-sigma)}. The area is symmetric in the three points, so the vertex sum is known: the forms of the singular weight G(c) = 2(sigma-1)c(1-c^2)^{-(s-sigma)/2}, c the cosine of the angle. The factor is a positive semi-definite kernel about every vertex (binomial series in cos^2), so positivity is preserved: **one explicit kernel for every pair (s,d)**.
3. *The singular weight.* G is not bounded, so its form is not controlled by the hypothesis directly. Two facts help: (a) on nearly collinear triangles the vertex sum tends to -infinity (this uses sigma > 1); (b) the measure has growth s > 1, so it charges nearly collinear triples little. So G can be replaced by a smooth odd function H (which is a combination of forms of bounded operators), with an error that is at most a small multiple of the Wolff energy. For non-integer s the Wolff energy is controlled by the square functions (the compactness argument of `riesz-square-function`), and the small multiple is absorbed. Positivity of the measure is used here: the comparison is pointwise on triangles.
4. *Opposite direction: a dual object for large s.* The dual certificates that rule out the Riesz kernel alone (`riesz-null-forms-integer/constructor_A2.md`) vanish at frequency 0 in degree 1. For all homogeneous kernels a dual certificate would have to vanish at frequency 0 in every odd degree. Pairing it with the kernel of item 2 shows that no such certificate exists (the vertex sum of that kernel has only odd degrees at frequency 0). So there is no obstruction of the known kind, for any s.

## State
Items 2 and 3 give the answer YES for all non-integer s in (1,d) and every d; proofs in `constructor_A.md`. Numerical checks: `code_A/check_kernel.py` (vertex sum, multipliers), `code_A/check_domination.py` (the pointwise bounds of item 3).
