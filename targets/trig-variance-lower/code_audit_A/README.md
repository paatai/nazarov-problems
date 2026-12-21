Curated by Paata Ivanisvili

# trig-variance-lower — numerics of hostile audit A (evidence only)

Nothing here is used in a proof. All runs: `nice -n 10`, one thread per process (`OMP_NUM_THREADS=1`), at most two processes,
Python 3 with NumPy/SciPy. Raw output is in `jets_out.txt`, `bumps_out.txt` and `mc_out.txt`.

## `jets.py` — Lemma 4.1 (2-jet) and Lemma 4.2 (two points), $m=2$

`python3 jets.py`

*Part 1.* The covariance of the 2-jet $(F,\nabla F,\nabla^2F)$ is built directly from the spectral sum over $\Lambda_L/L$ (not
from the moment formula of the constructor); the Schur complement of the Hessian block given the 1-jet is taken in
Frobenius-orthonormal coordinates of $\mathrm{Sym}_2$. Its smallest eigenvalue $\gamma_L$:

| $L$ | 2 | 3 | 4 | 5 | 6 | 8 | 12 | 16 | 24 | 32 | 48 | 64 | 128 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cube | .1750 | .1481 | .1337 | .1248 | .1188 | .1113 | .1038 | .1001 | .0963 | .0945 | .0926 | .0917 | .0903 |
| ball | .0385 | .0481 | .0411 | .0463 | .0421 | .0403 | .0396 | .0409 | .0409 | .0415 | .0414 | .0416 | .0416 |

The Schur complement agrees with $\operatorname{Cov}_{\mu_L}(\psi)$, $\psi=(\lambda_1^2,\sqrt2\lambda_1\lambda_2,\lambda_2^2)$, to $5\cdot10^{-16}$: the identity of
Lemma 4.1 holds, and the values match `code_A` (cube $0.092$ at $L=64$; ball between $0.038$ and $0.048$).

*Part 2.* $\min\det\operatorname{Cov}(U(0),U(w))$, $U=(F,\nabla F)$, over a polar grid of $r\le|w|\le3$ in the sector $0\le\arg w\le\pi/4$
(60 radii, 25 angles) / over $|w|\ge3$ on a grid of spacing $\pi/2$:

| | $L=2$ | 3 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| cube, $r=1/16$ | 3.1e-18 / 1.3e-2 | 1.5e-18 / 7.7e-3 | 9.8e-19 / 5.5e-3 | 4.4e-19 / 3.0e-3 | 2.7e-19 / 2.1e-3 | 2.1e-19 / 1.7e-3 |
| cube, $r=1/4$ | 3.2e-12 | 1.6e-12 | 1.0e-12 | 4.5e-13 | 2.8e-13 | 2.2e-13 |
| cube, $r=1$ | 2.4e-6 | 1.2e-6 | 7.9e-7 | 3.6e-7 | 2.3e-7 | 1.8e-7 |
| ball, $r=1/16$ | 8.3e-21 / 5.9e-4 | 2.2e-20 / 4.5e-4 | 1.2e-20 / 2.8e-4 | 1.3e-20 / 2.4e-4 | 1.5e-20 / 2.6e-4 | 1.6e-20 / 2.7e-4 |
| ball, $r=1/4$ | 8.6e-15 | 2.3e-14 | 1.2e-14 | 1.4e-14 | 1.5e-14 | 1.6e-14 |
| ball, $r=1$ | 7.5e-9 | 2.0e-8 | 1.1e-8 | 1.2e-8 | 1.3e-8 | 1.4e-8 |

Positive at every fixed $r$, and stable in $L$ (the cube values decrease slowly towards their $L=\infty$ limit). The near-diagonal
scaling $\det\propto|w|^{10}$ is visible ($c(r)\to0$ as $r\to0$, which Lemma 4.2 allows).

## `bumps_check.py` — Lemma 4.3 and (H5), $m=2$, with a different cutoff

`python3 bumps_check.py`

$\chi(\lambda)=\psi(\lambda_1)\psi(\lambda_2)$, $\psi(s)=e^{-1/(1-64s^2)}$ on $|s|<\frac18$ (support inside $\{|\lambda|\le\frac14\}$; the constructor used a
radial $\chi$). Everything factorizes, and the Gram matrix of the bumps at the sites $\rho'\mathbb Z^2/2\pi L\mathbb Z^2$ is a 2-D circulant, so its
operator norm is computed exactly by a DFT.

- Exactness of Poisson summation (Lemma 4.3(a)): the finite trigonometric sum and the periodized Fourier transform agree to
  $4.5\cdot10^{-4}$, $1.9\cdot10^{-7}$, $1.1\cdot10^{-13}$ at $L=16,64,256$ (the residual is the truncation of the periodization and of the
  quadrature; it decays as $L$ grows, as it must).
- Cube: $\|G\|=1093,1198$ ($\rho=16$; $L=32,64$), $276,297$ ($\rho=32$; $L=64,128$), $142,144$ ($\rho=64$; $L=128,256$); diagonal $G_{ii}\approx117$.
  Ball: $\|G\|=830,925$; $213,231$; $111,112$; $G_{ii}\approx89$–$92$. Stable in $L$ at fixed $\rho$, decreasing in $\rho$.
- $C^3$ tail sum of (H5)(iv) (upper bound, sup over a square): $9.9,12.6$ ($\rho=16$), $1.6,2.0$ ($\rho=32$), $0.24,0.32$ ($\rho=64$): it drops
  by a factor of about $6.2$–$6.6$ per doubling of $\rho$ in this range. This range is pre-asymptotic (this $\chi$ is of Gevrey class, so
  $\hat\chi$ decays like $e^{-c|y|^{1/2}}$); as $\rho\to\infty$ the decay is faster than any power, which is more than
  $\varepsilon(\rho)=O(\rho^{-m-1})$.
- Site sum of (H5)(iii): $8.5$–$10.5$ ($\rho=16$), $2.9$–$3.0$ ($\rho=32$), $1.1$–$1.2$ ($\rho=64$); $\int_{\mathbf M_L}|\Phi_c|\approx2330$–$2618$, bounded in $L$.
- $\min_{|v|\le4}\Phi_c(c+v)=0.980$ for all runs (Lemma 4.3(d) needs $\ge\frac12$).
- The bump $\Phi_c$ is the same function for both cutoffs (Lemma 4.3(a)); only the Gram prefactor $D/S_L^2$ differs.

## `mc_var.py` — Monte Carlo of $\operatorname{Var}N(f_L)/L^2$ and of $V-N$ on $\mathbb T^2$

`python3 mc_var.py cutoff L samples grid_factor seed` (grid $n=\text{grid\_factor}\cdot L$ points per side).

The counter was first checked on explicit functions: $\cos x_1$ gives $(N,V)=(2,2)$; $\cos x_1+\cos x_2-1.5$ gives $(1,2)$;
$\sin(x_1+x_2)$ gives $(2,2)$; $\cos2x_1+0.3$ gives $(4,4)$.

| cutoff | $L$ | grid | samples | $\mathbb EN/L^2$ | $\operatorname{Var}N/L^2$ (± s.e.) | values of $V-N$ | fraction $V-N=1$ |
|---|---|---|---|---|---|---|---|
| cube | 4 | 80 | 1000 | 0.264 | 0.158 ± 0.007 | {0, 1} | 0.59 |
| cube | 8 | 160 | 1000 | 0.192 | 0.143 ± 0.006 | {0, 1} | 0.63 |
| cube | 16 | 320 | 1000 | 0.169 | 0.135 ± 0.006 | {0, 1} | 0.63 |
| cube | 16 | 512 | 1000 | 0.167 | 0.135 ± 0.006 | {0, 1} | 0.62 |
| cube | 32 | 640 | 1000 | 0.160 | 0.128 ± 0.006 | {0, 1} | 0.62 |
| cube | 64 | 1024 | 300 | 0.158 | 0.110 ± 0.009 | {0, 1} | 0.58 |
| cube | 64 | 1280 | 500 | 0.157 | 0.129 ± 0.008 | {0, 1} | 0.67 |
| ball | 4 | 80 | 1000 | 0.187 | 0.090 ± 0.004 | {0, 1} | 0.59 |
| ball | 8 | 160 | 1000 | 0.132 | 0.093 ± 0.004 | {0, 1} | 0.63 |
| ball | 16 | 320 | 1000 | 0.120 | 0.090 ± 0.004 | {0, 1} | 0.61 |
| ball | 32 | 640 | 1000 | 0.118 | 0.095 ± 0.004 | {0, 1} | 0.64 |
| ball | 64 | 1024 | 300 | 0.117 | 0.096 ± 0.008 | {0, 1} | 0.61 |

Reading: $\operatorname{Var}N/L^2$ stays bounded away from $0$ (cube about $0.13$ for $16\le L\le64$, slowly decreasing from $L=4$;
ball about $0.09$–$0.10$), consistent with Theorem A and with the sheet's numerics. In every sample $V-N\in\{0,1\}$, and both values
occur with positive frequency, consistent with Lemma 5.1 and its sharpness. The grid check at $L=16$ (grid $320$ vs $512$) and the two
runs at $L=64$ agree within the statistical error.
