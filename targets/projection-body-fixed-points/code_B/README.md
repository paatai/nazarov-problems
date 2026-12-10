# code_B — constructor B (second pass), target `projection-body-fixed-points`

Curated by Paata Ivanisvili

These scripts support `../constructor_B.md`. They need Python 3 with numpy, scipy and sympy, and use at most 2 cores. Run from this directory:

```bash
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 <script> [args]
```

**Notation.** The generating density of a zonoid of revolution is $g(v)=\psi(v_3^2)$, normalized so that $\Pi K=2\pi^2K$; the ball is $\psi\equiv1$. The scalar equation is $\psi(1-s)=U(s)W(s)$, with $W$ and $U$ the arcsine-type averages of `constructor_B.md` §3.

| Script (command) | What it does | Output | Key numbers |
|---|---|---|---|
| `scalar_eq.py` | Computes $W,U$ by Gauss–Jacobi quadrature. Checks: the ball; closed forms for ellipsoid zonoid densities; $U=W+2sW'$; $(sW^2)'=UW$. Compares one $\Pi$ step with constructor A's independent `../code_A/rev_zonoid.py` (`RevGrid.pi_step`) | `scalar_eq.json` | ball residual $10^{-16}$; ellipsoid errors $\le5\cdot10^{-12}$; vs RevGrid: max cell error $1.3\cdot10^{-3}$, cumulative error $\le3.6\cdot10^{-5}$ |
| `newton_search.py 40 200` | Chebyshev collocation of the scalar equation (class `Disc`); damped Newton from random starts; spectrum of the linearization at $\psi\equiv1$ | `newton_search_n40.json` | eigenvalues $=2P_{2k}(0)$ to $10^{-12}$. Of 200 starts: 136 ball, 20 zero, 25 not converged, 19 nonconstant (all sign-changing) |
| `signed_solution.py` | Refines the sign-changing solution $S_1$ ($n=40,80,160$); deflated Newton (400 starts) for further solutions | `signed_solution.json` | $S_1$: $\psi(0)=5.070034786528$, $\psi(1)=25.70525273661=\psi(0)^2$, negative on $(0.129,0.793)$. Also found $S_2$, $S_3$, and two spurious solutions (unstable in $n$) |
| `second_signed.py` | Refines $S_2$ ($n=48,64,96$) and records its Chebyshev coefficient decay | `second_signed.json` | $\psi(0)=-1.5250987175$, $\psi(1)=2.3259260981$; geometric decay, Bernstein $\rho\approx2.46$ |
| `jets_check.py` | Refines $S_1$, $S_2$ from the saved profiles ($n=80$) and tests the jet identities of Proposition 6.2 | `jets_check.json` | $\psi(1)-\psi(0)^2$, $\psi'(1)+\psi(0)\psi'(0)$, and the $\psi''$ identity hold to relative accuracy $10^{-10}$–$10^{-13}$ |
| `positive_search.py 40 400` | Searches for positive solutions with $\psi=e^f$: deflated Gauss–Newton/Levenberg–Marquardt in $f$ | `positive_search.json` | 388 of 400 starts reach the ball; 2 stall at residual 0.445; **no positive nonconstant solution** |
| `jensen_pair.py` | SLSQP: maximizes the oscillation of $\ell=\log\psi$ under the two pointwise consequences of Theorem 2.3, $\ell\ge2\mathcal T\ell$ and $e^{\ell/2}\le\mathcal Te^\ell$ | `jensen_pair.json` | oscillation 8 (the imposed box bound); constraints met to $10^{-13}$, so the pair is insufficient. Overflow RuntimeWarnings during the search are harmless |
| `NTH=640000 lemma_m_check.py` | Checks numerically the [col_2] projection identities used in Theorem 9.1. `NTH` is the number of angular nodes (default 40000) | `lemma_m_check.json` (saved with `NTH=640000`) | max discrepancy $5.3\cdot10^{-4}$, $1.3\cdot10^{-4}$, $3.3\cdot10^{-5}$ for $NTH=4,16,64\times10^4$, i.e. $\propto1/NTH$ |
| `saddle_check.py` | Second variation of $F(\mu)=\lvert Z(\mu)\rvert/\langle\mathcal C\mu,\mu\rangle^{3/2}$ at the ball along zonal harmonics $P_k$ ($k=2,4,6$), compared with the analytic prediction of §8 | `saddle_check.json` | coefficients $-0.15000$, $+0.0017363$, $-0.0029293$, matching the prediction to $10^{-6}$ relative: the ball is a saddle |
| `lemma_m_algebra.py` | Symbolic (sympy) check of the face-normal evaluation identities in Theorem 9.1 ([col_n]) and Proposition 9.3 ([np_n]) | `lemma_m_algebra.json` | both residuals are exactly 0 |

Each script finishes within a few minutes on 2 cores. No file here exceeds 1 MB.
