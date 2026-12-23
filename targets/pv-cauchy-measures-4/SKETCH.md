Curated by Paata Ivanisvili

# N054: which rectifiable sets carry a non-zero positive solution without atoms? Sketch and first decision

22 December 2026, 10:28 PT. "Solution" = finite nu >= 0 without atoms with C(nu)=0 nu-a.e. Main problem: N054 (only problem of this task).

## Ideas
1. *Duality (Farkas, Hahn-Banach).* For a FIXED carrier E' the condition C(g)=0 a.e. on E' is linear, and there is a clean dual statement. But a carrier may be any subset E' of E, and to get compactness one has to prescribe a bound 0<=g<=h with h in L^1. So the criterion reads "there is h in L^1(E) such that for all test functions ...", and h can be the solution itself. True, but it says little.
2. *Local criterion on tangents or curvature.* Impossible: each of the two arcs of a hyperbola carries nothing, both together carry a solution. More is true: a short circular arc, which carries nothing, can be completed to the carrier of a positive solution by countably many tiny arcs of total length < eps (idea 3). So there is no local obstruction.
3. *Opposite direction: there is no explicit criterion.* All arcs lie on concentric circles |z|=r. On a charged circle the normal part of the equation is n(x)=m/2+(1/2)int (r^2-|y|^2)/|x-y|^2 dnu(y). If no other charge accumulates at this circle, then n is real-analytic on the whole circle, so n=0; but its mean is nu(|y|<r)+nu(|y|=r)/2 > 0. So a charged circle needs charges that accumulate at it, these need further ones, and so on: a carrier has infinite depth. Conversely n can be cancelled step by step with small positive masses just outside or just inside the arc. With a tree T of choices this gives compact sets K_T of finite length such that K_T carries a positive solution if and only if T has an infinite branch. So the property is not Borel. SURVIVES, complete proof found.
4. *Real-algebraic curves.* The Schwarz reflections in the charged arcs extend to infinity along the gradient lines of the potential, as algebraic functions with finitely many branches. This should force nu to be the pull-back of a solution on the real line under a polynomial p. So a real-algebraic curve would carry a positive solution if and only if it contains p^{-1}(I) for a polynomial p and an interval I. Looks provable, longer.

## First decision
Main theorem: idea 3. Second theorem, if time permits: idea 4. Idea 1 only as a remark.
