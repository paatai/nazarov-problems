Curated by Paata Ivanisvili

# SKETCH: N150 (P038-Q1), one method for both Beurling-Malliavin theorems

Continuation of the target `beurling-malliavin-real-variable` (N151, main problem of the task, finished 23:05 PT, 21 December 2026).
Sketch written 23:25 PT, 21 December 2026.

Question (source, Section 3.3): find an approach to the admissibility problem that suits both classes of majorants, the positive ones (Theorem BM1) and those that vanish on a
discrete set Lambda (hard half of Theorem BM2); in all known proofs BM2 uses BM1 or the multiplier theorem.

## The common scheme (from N151)
(1) a function u >= 0 in L^1(P) whose Hilbert transform is controlled from below: (hu)' >= -eta + (what is prescribed);
(2) the formula f = exp(F + i hF), F = -u - (log terms) - h(saw-tooth).
For zeros one wants (hu)' >= pi * sum_{lambda} delta_lambda - eta, eta < pi sigma, and takes the saw-tooth of the phase minus pi n_Lambda.

## Ideas, and how they fail or survive

**Idea 1 (duality, as in N151).** The function u exists iff int phi (pi dn_Lambda - eta dx) <= K t for all phi >= 0 with (H phi)' <= t P. One can prove this from E(x phi) <= (int phi + t)^2 and
the density condition after smoothing n_Lambda on a partition into comparable intervals. SURVIVES (not written out; the explicit construction is shorter).

**Idea 2 (explicit caps with one scale).** u = sum_lambda Phi((x - lambda)/r): works when Lambda has uniform upper density < sigma; the scale r must be large compared with the scale at which the density is
attained. FAILS for the Beurling-Malliavin density, where this scale depends on the place and is unbounded.

**Idea 3 (caps with a variable scale).** r = r(lambda) = L * ell(lambda), ell = slowly varying function that is at least the length of the maximal heavy dyadic cell at lambda (heavy: more than d|c| points).
Heavy cells form a short family, so int ell/(1+x^2) < infinity, so u is in L^1(P). After filling every cell of a regularized partition up to mass exactly d|a|, the charges that neutralize the caps have density
pi d + O(d/L). SURVIVES. This is the proof. It uses neither BM1 nor the multiplier theorem.

**Idea 4 (opposite direction).** Is there a reason why BM2 cannot be separated from BM1? BM2 implies the multiplier theorem for functions with real zeros, so a proof of BM2 must contain the substance of BM1. No
obstruction to a direct proof: here BM1, the energy theorem and BM2 come from the same two steps. FAILS as an obstruction.

**Idea 5 (common criterion).** For zeros the condition is: maximal cells with too many points are short. For positive majorants the same holds if "too many points" is replaced by "the least mass of a logarithmic
potential that majorizes Omega on the cell is >= delta|c|". SURVIVES, and it is necessary and sufficient (up to the usual regularization). P. Koosis (1983) asked for a condition expressed directly by the weight.

## Numerical sanity check
Smoothed density of the neutralizing charges divided by pi d on a random example: between 0.90 and 1.02 for L = 8 and Lipschitz constant 0.003 of ell; it approaches 1 when ell varies more slowly.
