# code_A — numerics for `projection-body-fixed-points` (constructor A)

Curated by Paata Ivanisvili

Everything here is evidence only ([numerical]); no proof in `constructor_A.md` depends on it. All runs: `nice -n 10`,
`OMP_NUM_THREADS=2`, Python 3 + NumPy/SciPy, each well under a minute (the ring×ring tables of `RevGrid` use $N^2\cdot N_\varphi$ memory;
keep `sub=1`).

## Model
A zonoid of revolution about $e_3$ is stored as $(A,B,m)$. Here $A$ is the mass of the atom at $\pm e_3$ (segment $A[-e_3,e_3]$), $B$
is the equator mass (disc of radius $2B/\pi$), and $m$ gives the masses of $N$ polar cells on $(0,\pi/2)$ (rings, uniform in
azimuth, the diffuse part). $\Pi$ is computed from the exact pair formula $\nu=2\Phi_\#(|v\times w|\,\mu\otimes\mu)$ (`constructor_A.md` (Z4)):
- singular parts in closed form, $A'=4B^2/\pi$ and $B'=4A(B+\int\sin\theta\,dm)$;
- the ring×equator and ring×ring terms by azimuthal quadrature ($N_\varphi$ points) and binning of the polar angle of $v\times w$.

The normalised map applies $T^{-1}$, $T=\mathrm{diag}(a,a,b)$ with $a=h_{\Pi K}(e_1)$, $b=h_{\Pi K}(e_3)$, via $T\star$ with
cloud-in-cell rebinning. A fixed point of the normalised map is a solution of (FP) within bodies of revolution.

## Files
| file | content | output |
|---|---|---|
| `rev_zonoid.py` | `RevGrid` (discretised $\Pi$, $T\star$, normalised step), ball and cylinder measures | — |
| `test_rev.py` | sanity checks: $h_{\Pi B^3}\approx\pi$ (error $\le3\cdot10^{-4}$); the cylinder $B^2\times[-1,1]$ maps to $(1,\pi/2,0)$ with $(a,b)=(4,\pi)$ | stdout |
| `cyl_linear.py` | matrix of the linearisation $L$ at the cylinder in the diffuse direction ($Lm=T_0^{-1}\star[4B\cdot\mathrm{EQ}(m)]$, $T_0=\mathrm{diag}(4,4,\pi)$); Perron eigenvalue and second eigenvalue; Perron vector; left eigenvector range | `cyl_linear.json` |
| `rev_iterate.py` | 40 normalised $\Pi$-steps from 13 starting bodies (ball–cylinder mixtures $t\in\{0.02,0.1,0.3,0.6,0.9\}$, ball+disc, ball+segment, cylinder$+10^{-3}$ball, 3 random smooth, spindle, lens); records $\max_\psi|h(\psi)-1|$, the singular fraction $(A+B)/\text{mass}$ and $(a,b)$ per step | `rev_iterate.json` |
| `rev_newton.py` | damped least squares (`scipy.optimize.least_squares`, TRF) for zeros of $R(x)=\log F(e^x)-x$ (strictly convex class, $A=B=0$, $N=60$), 6 random starts | `rev_newton.json` |
| `zonotope_checks.py` | (1) prism formula with constant 4 against direct projection areas; (2) number of generator directions of $Z,\Pi Z,\Pi^2Z$ for several zonotopes | `zonotope_checks.json` |

## Results
- `cyl_linear.json`: Perron eigenvalue $1.41731$ ($N=60$), $1.41587$ ($N=120$), $1.41522$ ($N=200$). Extrapolated
  $\approx1.4144$, consistent with $r(L)=\sqrt2$; the bounds $\sqrt2\le r(L)\le\pi/2$ are proved (Prop. 4.2). The Perron vector
  concentrates in the polar cell next to the pole more and more as $N$ grows (pole↔equator 2-cycle), so the top of the spectrum is
  probably not an isolated eigenvalue. Second eigenvalue $\approx1.29\to1.32$.
- `rev_iterate.json`: all 13 orbits converge to the ball. $\max|h-1|$ reaches the discretisation floor $\approx1.2\cdot10^{-4}$, and
  the singular fraction tends to $0$. The cylinder$+10^{-3}$ball orbit stays near the cylinder for a while, departs (as predicted
  by $r(L)>1$), then converges to the ball.
- `rev_newton.json`: all 6 searches, started up to a factor $e^{\pm3}$ away from the ball in log-mass, end at the discrete ball
  (residual $\approx2\cdot10^{-14}$, log-distance $\approx4\cdot10^{-13}$).
- A first undamped Newton–Krylov version overflowed (NaN) [failed]; the damped solver replaced it.
- `zonotope_checks.json`: prism formula relative error $4.5\cdot10^{-16}$. Direction counts: cube $[3,3,3]$, hexagonal prism
  $[4,4,4]$, rhombic dodecahedron $[4,6,7]$, random 5 generators $[5,10,20]$, prism + one extra generator $[5,6,7]$ — constant
  exactly for prisms (Thm 2.2).

## Caveats
- Only bodies of revolution are explored. A non-ellipsoidal strictly convex fixed point without rotational symmetry would be
  invisible here.
- Discretisation error: about $10^{-4}$ in support functions at $N=120$. Polar binning smears measures concentrated near the
  pole or the equator, which is exactly where the cylinder's singular parts sit.
