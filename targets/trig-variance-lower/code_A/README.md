Curated by Paata Ivanisvili

# code_A — numerics for constructor_A.md (evidence only; nothing here is used in a proof)

Requirements: Python 3 with numpy. Runtime: under one minute in total.

## two_jet.py — the 2-jet constant of Lemma 4.1

`gamma_L = min_{|A|_F=1} Var_{mu_L}(lambda^T A lambda)`, computed as the smallest eigenvalue of the covariance of
`psi(lambda) = (lambda_a^2 ; sqrt(2) lambda_a lambda_b)` under the uniform measure on `Lambda_L / L`.

Output (`python3 two_jet.py`):

```
m=2 cube: L=2:0.1750 L=3:0.1481 L=4:0.1337 L=6:0.1188 L=8:0.1113 L=12:0.1038 L=16:0.1001 L=24:0.0963 L=32:0.0945 L=64:0.0917 | L=400 (proxy for limit): 0.0893
m=2 ball: L=2:0.0385 L=3:0.0481 L=4:0.0411 L=6:0.0421 L=8:0.0403 L=12:0.0396 L=16:0.0409 L=24:0.0409 L=32:0.0415 L=64:0.0416 | L=400 (proxy for limit): 0.0417
m=3 cube: L=2:0.1750 L=3:0.1481 L=4:0.1337 L=6:0.1188 L=8:0.1113 L=12:0.1038 L=16:0.1001 L=24:0.0963 | L=80 (proxy for limit): 0.0911
m=3 ball: L=2:0.0238 L=3:0.0271 L=4:0.0210 L=6:0.0235 L=8:0.0223 L=12:0.0225 L=16:0.0227 L=24:0.0228 | L=80 (proxy for limit): 0.0228
```

So `gamma_L` stays bounded away from 0 for `L >= 2`, as Lemma 4.1 asserts (for the cube the value does not depend on `m`).

## bumps.py — the bumps and sites of Section 4.4 (m = 2)

`chi(lambda) = exp(-1/(1-(4|lambda|)^2))` on `|lambda| < 1/4`. For sites on the lattice `rho' Z^2 / 2 pi L Z^2` it prints the
minimum of the bump on the disc of radius 4, the diagonal Gram entry `G_ii`, the off-diagonal Gram row sum, and the tail
sum `sum_{j != i} sup_{|v|<=3} |Phi_j(c_i + v)|` (the `C^0` part of (H5)(iv)).

Output (`python3 bumps.py`, about 35 seconds; `tail` abbreviates the last column):

```
cube L=16  rho=8  J=144:  min_B4 Phi=0.936  G_ii=36.61  sum_j!=i |G_ij|=445.216  tail=14.1407
cube L=16  rho=16 J=36:   min_B4 Phi=0.936  G_ii=36.61  sum_j!=i |G_ij|=92.934   tail=2.6748
cube L=32  rho=8  J=625:  min_B4 Phi=0.936  G_ii=35.79  sum_j!=i |G_ij|=492.682  tail=16.9924
cube L=32  rho=16 J=144:  min_B4 Phi=0.936  G_ii=35.79  sum_j!=i |G_ij|=92.199   tail=3.0035
cube L=64  rho=8  J=2500: min_B4 Phi=0.936  G_ii=35.22  sum_j!=i |G_ij|=487.332  tail=17.2210
cube L=64  rho=16 J=625:  min_B4 Phi=0.936  G_ii=35.22  sum_j!=i |G_ij|=102.642  tail=3.5800
cube L=64  rho=32 J=144:  min_B4 Phi=0.936  G_ii=35.22  sum_j!=i |G_ij|=7.679    tail=0.4202
cube L=128 rho=32 J=625:  min_B4 Phi=0.936  G_ii=34.95  sum_j!=i |G_ij|=7.076    tail=0.4528
cube L=128 rho=64 J=144:  min_B4 Phi=0.936  G_ii=34.95  sum_j!=i |G_ij|=0.612    tail=0.0344
cube L=256 rho=64 J=625:  min_B4 Phi=0.936  G_ii=34.81  sum_j!=i |G_ij|=0.488    tail=0.0477
ball L=16  rho=8  J=144:  min_B4 Phi=0.936  G_ii=26.79  sum_j!=i |G_ij|=325.838  tail=14.1407
ball L=16  rho=16 J=36:   min_B4 Phi=0.936  G_ii=26.79  sum_j!=i |G_ij|=68.015   tail=2.6748
ball L=32  rho=8  J=625:  min_B4 Phi=0.936  G_ii=27.18  sum_j!=i |G_ij|=374.205  tail=16.9924
ball L=32  rho=16 J=144:  min_B4 Phi=0.936  G_ii=27.18  sum_j!=i |G_ij|=70.028   tail=3.0035
ball L=64  rho=8  J=2500: min_B4 Phi=0.936  G_ii=27.20  sum_j!=i |G_ij|=376.400  tail=17.2210
ball L=64  rho=16 J=625:  min_B4 Phi=0.936  G_ii=27.20  sum_j!=i |G_ij|=79.277   tail=3.5800
ball L=64  rho=32 J=144:  min_B4 Phi=0.936  G_ii=27.20  sum_j!=i |G_ij|=5.931    tail=0.4202
ball L=128 rho=32 J=625:  min_B4 Phi=0.936  G_ii=27.21  sum_j!=i |G_ij|=5.510    tail=0.4528
ball L=128 rho=64 J=144:  min_B4 Phi=0.936  G_ii=27.21  sum_j!=i |G_ij|=0.476    tail=0.0344
ball L=256 rho=64 J=625:  min_B4 Phi=0.936  G_ii=27.23  sum_j!=i |G_ij|=0.382    tail=0.0477
```

The bump stays above `1/2` on the disc of radius 4. At fixed spacing the Gram row sums and the tail sums are stable in `L`, and they
decay quickly as the spacing grows. This is the behaviour Lemma 4.3 and (H5)(ii)–(iv) assert. (The tail does not depend on the cutoff,
because the bump only involves frequencies with `|k| <= L/4`, which lie in both the cube and the ball.) The constants are large for
this particular `chi` (whose spectral support is a disc of radius `1/4`); that does not matter for the qualitative theorem.
