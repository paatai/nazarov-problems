Curated by Paata Ivanisvili

# N114 (constant perimeters of central sections): what the counterexample to N115 says about it

Constructor A, 22 December 2026, 05:02 PT. Status: **OBSTRUCTION; no theorem.** The question (is an origin-symmetric convex body in $\mathbb R^3$ whose central sections have equal perimeters a ball?) stays open.

1. *The mechanism of `constructor_A.md` does not give a counterexample near the ball.* It needs a body at which the linearization of the perimeter map has a kernel. At the ball the linearization is the Funk transform, which is injective on even functions; Theorem A of `targets/central-section-perimeters` gives uniqueness in a $C^2$ neighbourhood.

2. *Continuation of the pairs of N115 away from the bifurcation point does not reach the ball* [numerical, `code_A/branch_continuation.py`]. For the smoothed double cones of aspect ratio 3 the branch $K_2$ exists on the side of rounder bodies ($a>a_0$), that is, the bifurcation is subcritical. But $K_2$ stops being convex at $\max|h|\approx0.008$, and the branch turns back
at $a\approx0.1614$ ($a_0=0.15542$). On this branch the linearization at $K_2$, restricted to functions with the fourfold symmetry, stays invertible (sign $-1$). So non-uniqueness should persist under small perturbations of $K_1$ with this symmetry [numerical, not proved].

3. *Convex bodies with prescribed anisotropy* [numerical, `code_A/n114_convex_search.py`]. In the classes with the symmetry $D_{4h}$ (harmonics up to degree 14), and of the cube (degree 18), one coefficient $s$ of the gauge function (the zonal one of degree 2, respectively the cubic one of degree 4; mean value of the gauge function 1) was prescribed and the oscillation of $\log\mathrm{per}(K\cap u^\perp)$
was minimized over convex bodies (convexity is a linear condition on the gauge function). The minimum of the root mean square oscillation is at least $0.2\,|s|$ in all cases, with $|s|$ up to $0.29$ and radial ratios up to $2.8$; the minimizers lie on the boundary of the set of convex bodies. This points to a positive answer of N114 with linear stability. Without the convexity condition a random-start search
finds only the ball and wiggly non-convex near-solutions, in agreement with the non-convex examples of `targets/central-section-perimeters`.

4. *Smallest missing step.* An inequality $\|\log\mathrm{per}-\text{mean}\|\ge c\,\|\log\rho-\text{mean}\|$ (or any quantitative injectivity at the constant function) for convex bodies that are not $C^2$ close to the ball. By N115 such an inequality cannot come from injectivity of the linearized operator at every convex body, since that is false.
