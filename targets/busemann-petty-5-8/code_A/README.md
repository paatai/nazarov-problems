# code_A: numerics for the fifth and eighth Busemann–Petty problems

Curated by Paata Ivanisvili

All results here are [numerical] evidence; none is a proof. Everything ran on one core at `nice -n 10`
(`OMP_NUM_THREADS=1`). Requirements: Python 3, numpy, scipy.

## Scripts and outputs

| script | what it does | output |
|---|---|---|
| `rev_tools.py` | Library for origin-symmetric convex bodies of revolution in $\mathbb R^n$ ($n$ may be real). `RevBody`: radial function on a uniform grid of 4001 polar angles $\psi\in[0,\pi/2]$, with boundary, support function (direct maximisation with parabolic refinement) and convexity test (relative gap to the convex hull of the boundary points). `section_function`: $A(s)=c_n\int_0^1 g(sx)(1-x^2)^{(n-4)/2}dx$, $g=\rho^{n-1}$ (formula (3.1) of `constructor_A.md`), by Gauss–Jacobi quadrature and normalised so the ball gives 1. `bp5_residual`, `polar_intersection` ($(IK)^\circ$), `normalise` (diagonal map with $\rho(0)=\rho(\pi/2)=1$). Example bodies: ellipse, superellipse, cylinder, double cone. | none |
| `test_rev.py` | Validation: (BP5) residual of ellipsoids for $n=2.5,3,4,5$; cylinder section function against closed forms; $(IE)^\circ$ is an ellipsoid. | `test_rev.json` |
| `rev_iterate.py` | Iterates the normalised map $K\mapsto(IK)^\circ$ for 40 steps from 15 starts, in $n=3,4$. | `rev_iterate_3_4.txt`, `rev_iterate_3.0_4.0.json` |
| `lyapunov_test.py` | Santaló functional $\Psi=\mathrm{vol}K\,\mathrm{vol}K^\circ/\kappa_n^2$ before and after $I$, and the Banach–Mazur-type distance $d_{rev}$ (over positions $\mathrm{diag}(1,\dots,1,\lambda)$), for 16 bodies in $n=3,4$. | `lyapunov_test.txt`, `lyapunov_test.json` |
| `santalo_random.py` | Conjecture S on 56 non-ellipsoidal bodies of revolution in $n=3,4,5,6$ (cylinder, cone, superellipsoids, capped balls, ice-cream cones, rounded discs, lenses, bumps, a band, 32 random polytope-like bodies), plus ellipsoid controls; records $q=\log\Psi(IK)/\log\Psi(K)$. | `santalo_random.txt`, `santalo_random.json` |
| `santalo_3d.py` | Conjecture S in $\mathbb R^3$ for bodies that are not of revolution: cube, octahedron, cuboctahedron, hexagonal prism, $\ell_p$ balls ($p=1.2,1.5,3,6$), six random polytopes, cylinder (cross-check), ball and ellipsoid (controls). Uses Fibonacci sphere grids: 6000 quadrature points and 40000 points for the support function of $IK$. | `santalo_3d.txt`, `santalo_3d.json` |

| `newton_rev.py` | Levenberg–Marquardt search for (BP5) bodies of revolution, which can also find solutions that repel under $K\mapsto(IK)^\circ$. Unknown: support function $1+\sum_{j\le8}c_j\cos2j\alpha$. Residual: (BP5) on 61 angles, a convexity penalty, and $h(0)=h(\pi/2)$. 15 random starts each in $n=3,4$. Non-converged runs were restarted, and the one stalled run was probed (true residual, $J=16$, $T$-iteration). | `newton_rev.txt`, `newton_rev.json`, `newton_rev_restart.txt` |

To reproduce, run each script from this folder, e.g. `nice -n 10 python3 santalo_random.py`. Run times are a few minutes each.

## Accuracy

- (BP5) residual of exact ellipsoids $\le10^{-7}$. The cylinder section function matches the closed form to $3\cdot10^{-9}$ where
  smooth, and to $3\cdot10^{-6}$ at the corner direction.
- Santaló values on bodies of revolution: ellipsoid controls are exact to $5.2\cdot10^{-9}$.
- 3D Santaló values: ball and ellipsoid controls are exact to $2.1\cdot10^{-4}$. The bias is upward, because the discrete maximum
  underestimates $h_{IK}$. A case is flagged OK only if its margin exceeds $2\cdot10^{-3}$. The cylinder agrees with the 1D code to
  $1.4\cdot10^{-4}$.
- The convexity test reports the relative gap between $\rho$ and the radial function of the convex hull of the boundary points.
  Every iterate in `rev_iterate_3_4.txt` is convex to $10^{-8}$.

## What the numerics show

1. The iteration $K\mapsto(IK)^\circ$, normalised, converges to the ball from every start in $n=3,4$. The rate is
   $|\mu_4|=3/(n+1)$ per step, the slowest ANRY multiplier. No non-ellipsoidal attracting fixed point was seen.
   The least-squares search, which can also find repelling solutions, reached the ball in 29 of 30 runs (one after a restart).
   The remaining run ($n=4$) stalls on the convexity boundary with residual $7.5\cdot10^{-3}$, also with 16 terms. The convex body it
   defines has residual $8.1\cdot10^{-3}$ and is iterated to the ball, so it is a penalty artifact, not a solution.
2. $\Psi(IK)>\Psi(K)$ in all 271 non-ellipsoidal cases: 32 + 224 bodies of revolution with $n=3$–$6$, and 15 general bodies in
   $\mathbb R^3$. The smallest margin is $7\cdot10^{-6}$, for a thin band at $n=3$, which is far above the error floor. The largest
   ratio $q$ is 0.613 (octahedron, $\mathbb R^3$).
3. The Banach–Mazur-type distance $d_{rev}$ increases under $I$ for thin equatorial bands and for one random body, so it is not a
   Lyapunov function.

No PDFs are stored here, and every file is under 1 MB.
