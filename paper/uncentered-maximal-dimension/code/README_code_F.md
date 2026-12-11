Sixth pass (fixed lambda < 1, the outside mass), numerics. Evidence only, not proof. Section and result numbers refer to version 5
of the paper (Section 8; Section 8.4 summarises the outputs).

Out_lambda(U) is the outside mass of the lambda-transport, int_{R^n \ U} rho_{U,K,lambda} = int_U |S_lambda(c) \ U| / |S_lambda(c)| dc,
with S_lambda(c) = c + (delta(c)/lambda) K. Every script fixes its random seed.

Sixth write-up (`code_F/` of the sixth pass):
- `check_F1_outside_mass.py`: Monte Carlo estimates of Out_lambda(U)/|U| (c uniform in U, y uniform in S_lambda(c)) for the cube in
  the cube, the Euclidean ball, the cube norm with U a Euclidean ball, and cubes with cubic holes, and a test of Lemma 8.4 on random
  1-Lipschitz profiles. Output `check_F1_outside_mass_output.txt`; wall time in `check_F1_outside_mass_timing.txt` (renamed from
  `timing.txt`).

Hostile audit (`code_hostile_F/`; outputs renamed from `.out` to `.txt`):
- `irregular_2d.py`: the chain Lemma 8.3(iii), Lemma 8.5, Theorem 8.2, Corollary 8.7(a) on planar open sets (stars, a comb, holes, a
  thin frame, a needle) for five norms and five values of lambda, with exact distances and ray exits; only the integrals are Monte
  Carlo. Output `irregular_2d.txt`.
- `caps_highdim.py` (imports `irregular_2d.py`, so both files must be in the same directory): high-precision rerun of the tightest
  planar cases; extremal ratios for Lemma 8.4; Lemma 8.6(b) against the exact spherical caps; Lemma 8.6(c) by Monte Carlo; an
  unsymmetrised test of Lemma 8.6(a), superseded by `poly_caps_sym.py`; the outside mass in high dimension for the cube norm, the ball
  and the cross-polytope; the algebra of Theorem 8.11, the thresholds of Theorem 8.15 and the numbers of Corollary 8.14. Output
  `caps_highdim.txt`. Its section 6 also evaluates a formula for the cube in the cube taken from the unaudited fifth pass; the paper
  uses only the Monte Carlo values of that section.
- `poly_caps_sym.py`: Lemma 8.6(a) and the half-space step of its proof on 75 random symmetric polytopes in dimensions 2 to 6, with
  symmetrised samples and z-scores. Output `poly_caps_sym.txt`.
- `cube_lemmas.py`: Lemmas 8.18 and 8.19, Remark 8.20 and Proposition 8.21, with the separable formula for M_lambda 1_Q (cube norm).
  Output `cube_lemmas.txt`.
- `consistency_F4_Hb.py`: the explicit bound of Theorem 8.15(a) at n = ceil(n_0(p, lambda)), with A_0 = 1, against the upper bound of
  Theorem I(b). Output `consistency_F4_Hb.txt`.
The runner of the hostile audit appended a line `EXIT 0` to the stored outputs of the first four scripts.

Blind reconstruction (`code_blind_F/`):
- `check_ray_flow.py`: the one-dimensional inequalities of the flow argument of Remark 8.9 on 96000 random 1-Lipschitz profiles.
  Output `check_ray_flow_out.txt`.
- `mc_outside_mass.py`: Monte Carlo estimates of Out_{1/2}(U)/|U| with U the unit ball of the norm, for the Euclidean ball, the
  cross-polytope and the cube, n = 2, 10, 50, 200, 1000. Output `mc_outside_mass_out.txt`.

Reruns for version 5: the eight scripts were copied to a fresh directory and run one after another with
OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=NUMEXPR_NUM_THREADS=1, `nice -n 10`, `timeout 900` (Python 3.12.3, NumPy 2.5.5,
SciPy 1.18.1). All exited with status 0 and empty stderr; wall times about 20.7, 0.1, 14.9, 51.5, 29.2, 58.4, 72.1 and 9.1 s
(check_F1_outside_mass, consistency_F4_Hb, poly_caps_sym, cube_lemmas, irregular_2d, caps_highdim, check_ray_flow, mc_outside_mass),
about 256 s in total. The outputs `v5_rerun_*.txt` agree with the stored outputs, except for the `EXIT 0` lines.

Requires Python 3 with NumPy and SciPy.
