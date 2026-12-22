Curated by Paata Ivanisvili

# SKETCH: N104 (main problem), then N105 (Problem 11.3 of the paper)

Started 02:14 PT, this version 04:41 PT, 22 December 2026. (LC) = the dimension-free inequality mu(A) >= mu(A_delta)^delta for log-concave mu; (1.3) = the sharp inequality in dimension n.

**What "derive" can mean.** Earlier passes excluded linear derivations only (averages of instances of (LC)). New formulation, which allows every nonlinear use of the instances and every dimension:
fix K, A and a set D inside A (it plays the role of A_delta) and suppose nu(A) >= nu(D)^delta for EVERY log-concave probability measure nu on K. This class of triples (K,A,D) contains all (K,A,A_delta) and is stable
under affine maps, restriction to convex subsets, liftings to any dimension, limits. Question: what is the best lower bound for |A| in terms of |D| and |K| in dimension n?

**Idea 1 (positive, by a homogeneity trick as for Brunn-Minkowski).** For n=1 it works if K may be changed: cut K at a core point, insert a long interval that belongs to A, let its length tend to infinity; (1.1) becomes |K\A| <= delta |K\A_delta|, which is (1.3)
for n=1. But this uses that the condition at a core point does not see K beyond this point; together with (LC) this property gives back the definition of A_delta, so it is not a derivation from (LC). For n>=2 polar coordinates at a core point lose by Minkowski's inequality.
**Idea 2 (homogeneous measures).** A p-homogeneous measure on a cone that satisfies (LC) on all convex subsets need not be 1/p-concave (perturbation, p>n); for p=n it is forced to be Lebesgue measure. Survives, but says less than idea 3.
**Idea 3 (negative, chosen).** A linear program for K=(0,1), D=(0,u): the largest |K\A| allowed by all log-affine instances is exactly 1-u^delta. So (LC) in all its instances gives nothing better than (1.1), in every dimension.
Mechanism: the set A with density alpha(r) = u^delta E[X^{-1}; X>r], X = 1-(1-u)T, T with the law Beta(delta,1-delta); identity E[1/(Ta+(1-T)b)] = a^{-delta} b^{-(1-delta)}; x/int_0^x f is convex for every log-concave f.
**Then:** the operation A -> A^# (largest set justified by (LC) on segments) has the formal properties of A -> A_delta and satisfies (LC) for all log-concave measures in all dimensions, but no better inequality in any dimension.

**Added 05:09 PT.** (1) Idea 1 is now part of the result: without the extension property (E) there is no derivation (idea 3), with (E) there is one; for n=1 it is direct, by a change of scale. (2) N105: Problem 11.3 is already answered in version 3 of paper/dilation-transport (Proposition 7.3), by a stronger statement than the one that I had; nothing was written on it here.
