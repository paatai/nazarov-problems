Code and outputs for the numerical evidence of Section 11, the heuristic model of Section 12.1, and the numerical
remarks of Sections 7, 8, 9, 10 and 12 of version 8 of
"On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"
Curated by Paata Ivanisvili. Everything here is numerical evidence; no proof in the paper uses it. (The values
eps(100) and eps(400) quoted in Proposition 8.12 are evaluations of an explicit formula; see radial_bound/ below.)
Version 2 of the paper numbered the numerics Section 9 and the open problems Section 10. Version 4 inserts a new
Section 9 (general data); the half-time is now Section 10, the numerics Section 11 and the open problems Section
12. Outside the parts marked "version 4" the section numbers below are those of version 3: read Section 10 as
11, Section 11.x as 12.x (Conjecture 11.1 as 12.1, Problem 11.2 as 12.2, Section 11.4 as 12.4) and Section
10.2 as 11.2.
Version 5 keeps the section numbers of version 4 and adds Sections 9.4-9.7 (the exponent 1/2 for general data).
Inside Section 9, Theorem L of version 4 is now Theorem 9.4, and Lemma 9.4, Remarks 9.5 and 9.6 and Corollary
9.7 of version 4 are now Lemma 9.5, Remarks 9.6 and 9.7 and Corollary 9.15; Theorem L and Corollary M of
version 5 are new statements (the bound C gamma^(1/2) log gamma and the exponent 1/2).
Version 6 keeps the numbers of version 5 and adds Section 8.6 (Lemmas 8.19-8.21, Proposition 8.22, Remark 8.23:
hitting densities and the radial bound from the time 1/4 on) and Section 9.7 (Lemmas 9.15-9.18, Remark 9.19,
equations (29) and (30): Theorem N, the factor log gamma is needed). The delay for general data moves from
Section 9.7 to Section 9.8, Corollary 9.15 of version 5 is now Corollary 9.20, and equations (29) and (30) of
version 5 are now (31) and (32). Theorem L now holds for t >= 1, Corollary M of version 6 gives the exact order
gamma^(1/2) log gamma for t in [1, 2], and Problem 12.7 has new content (the order of N(gamma, T) for
2 < T <= gamma^(1/2)).
Version 7 keeps the numbers of version 6, except that Section 1.8 (two-sided bounds for the half-time: Theorems
O and P, Corollary Q) is new and Sections 1.8-1.10 of version 6 are now 1.9-1.11. Section 10 (the half-time) is
divided into Sections 10.1-10.6; Lemma 10.1 (with a new part (iii)), Remark 10.2 and equations (31) and (32) keep
their numbers, and Lemmas 10.3-10.5, Remark 10.6, Lemma 10.7, Proposition 10.8, Remarks 10.9 and 10.10,
Proposition 10.11, Remark 10.12 and equations (33)-(37) are new. Section 11 has a new item (h), and Problem 12.4
has new content (the half-time in the gap regime).
Version 8 keeps all numbers of version 7. Section 1.8 has three new statements (Theorems R and T and Corollary
S), and Section 10 has the new Sections 10.7-10.10 (Lemmas 10.13-10.17, Remark 10.18, Proposition 10.19, Example
10.20, Theorem 10.21, Proposition 10.22, Lemma 10.23, Remark 10.24, Corollary 10.25, Remark 10.26 and equations
(38)-(41): the reaction of the trapped mass and the half-time in the gap regime). Section 11 has a new item (i).
Theorem R answers Problem 12.4 of version 7, and Problem 12.4 has new content (unit windows without the factor
1/log gamma). The scripts of version 8 print the numbering of the write-ups of the eighth pass: "Lemma 3.1",
"Lemma 3.2", "Prop 3.3(a)", "Prop 3.3(c)", "Prop 3.6", "Proposition S" and "Example 3.7" are Lemma 10.15, Lemma
10.16, inequality (41), Theorem T(a), Theorem T(b), Proposition 10.19 and Example 10.20 of the paper, and "R1",
"R2" and "R5" of the blind reconstruction are Theorem T(a), Theorem T(b) and Proposition 10.19.

Equation: d_t rho = Lap rho - div(rho grad H) in the plane, H the flat-top potential (4.11), r1 = 2^(-1/2).
Data: unit mass at radius ell, ell^2 = 1 + T (gamma - 8)/2 (so that E tau_1 = T), either uniform on the circle
("ring" data, radial) or at the point (ell, 0) ("point" data). s_T = standard deviation of tau_1,
s_T^2 = 32 (ell^4 - 1) / ((gamma - 16) (gamma - 8)^2), about 2 sqrt(2) T gamma^(-1/2).
Radial kernel (Section 7): q_u(r, r') is the transition density of R = |X| with respect to m(dr) = r e^{H(r)} dr,
and D_u(r0, r) = e^{H(r)} q_u(r0, r).


REQUIREMENTS

python3 (tested with 3.12.3), numpy (2.5.5), scipy (1.18.1), numba (0.68.1), mpmath (1.3.0), and, for
radial_bound_indep/hc_constants.py only, python-flint (0.9.0; ball arithmetic).
numba is used by solver_I/, solver_II/ and radial_bound_indep/hc_return_part.py; in solver_I/ and solver_II/ it
compiles the kernels on first use and caches them in a directory __pycache__/ next to the scripts, while
hc_return_part.py compiles them at every run without caching. mpmath is used by radial_kernel/besq_density_sup.py,
radial_kernel/lemmaF_check.py, radial_bound/check_F2b.py and log_factor_indep/f2_arrival_density.py.
numpy may print RuntimeWarnings about overflow in x/expm1(x) at large x on standard error; they are harmless
(the computed value is the correct limit 0). The output files contain standard output only, except
radial_bound/iii_constants_out.txt, log_factor/out_check_234.txt and log_factor_indep/out_f3_logspace.txt,
whose original runs merged standard error (numpy and scipy warnings) into the file (see the rerun notes below).


LAYOUT AND PROVENANCE

solver_I/   Solver (I) of Section 10: exact squared-Bessel arrival law outside |x| = 3/2, finite volumes with
            exponentially fitted fluxes and angular Fourier modes inside, BDF2 in time.
            inner_solver.py, extras.py and full_solver.py are unchanged copies of the scripts that produced the
            solver (I) numbers of the paper (they are also in targets/chemotaxis-bound/code_A/ of this repository).
            run_table1_I.py and run_refinement_I.py only call inner_solver.run with the settings of the reported runs.
solver_II/  Solver (II) of Section 10: direct solve of (5.1) on the disk |x| <= ell + 10 + 4 sqrt(T), written from
            scratch, independently of solver (I), during the audit of the result
            (targets/chemotaxis-bound/audit_hostile.md, Section 5). radial_fp.py, point_fp.py and inside_rim.py are
            unchanged copies of that solver; the run_*_II.py drivers only call them with the settings of the
            reported runs (listed at the top of each driver).
model/      model_check.py evaluates the heuristic model of Section 11.1 at finite gamma.
radial_kernel/
            Scripts written with the results of Section 7 (unchanged copies of the files in
            targets/chemotaxis-bound/code_B/ of this repository, outputs included):
              rim_kernel.py        spectral computation of e^{H(0)} q_u(r1, r1) on a Gauss-Legendre grid;
              transit_green.py     the integral of a transit lemma of version 2 (Lemma 10.4 there), by
                                   quadrature of the Green function; version 3 no longer contains that lemma
                                   and does not cite this script;
              besq_density_sup.py  suprema of the squared Bessel density p_1 (Debye expansion of log I_mu,
                                   checked against mpmath). Version 2 quoted from its output the bound 0.1962 for
                                   sup sqrt(y) p_1, which is false: its grid does not reach large x = y.
                                   Version 3 corrects this in Remark 8.5 and takes its numbers from
                                   radial_bound/check_F2b.py instead; version 3 does not cite this script;
              lemmaF_check.py      the density of the hitting time T_{1/2} of Theorem J, by numerical Laplace
                                   inversion (Talbot's method; de Hoog's method with METHOD=dehoog).
radial_kernel_indep/
            Independent checks of Section 7, written from scratch during its audit (unchanged copies of the files
            in targets/chemotaxis-bound/code_hostile_B/ of this repository, outputs included):
              constants_check.py   the arithmetic of the constants of Sections 7 and 10.2;
              kernel_check.py      e^{H(0)} q_u(x, x) by eigenfunction expansion, against Theorems F and 7.5;
              hitting_check.py     backward equation for P_x(tau <= t) (BDF2, sparse LU): Lemmas 7.6 and 7.7;
              prop_a_check.py      the left side of Proposition 7.9 (imports hitting_check);
              e2e_check.py         sup_{t >= 1} D_t(r0, r1)/(2 pi) (imports kernel_check, hitting_check and
                                   prop_a_check).
            Because of these imports, running prop_a_check.py or e2e_check.py creates __pycache__/ in this
            directory.
radial_bound/
            Scripts written with the results of Section 8 (version 3), unchanged copies of the files in
            targets/chemotaxis-bound/code_C/ of this repository, outputs included:
              iii_constants.py     the constants of Lemmas 8.10 and 8.11 and eps(gamma) of Proposition 8.12 on a
                                   grid of gamma, and its monotonicity on the grid;
              check_F2b.py         suprema of p_1 and of sqrt(y) p_1 (Olver's uniform expansion of log I_mu,
                                   checked against mpmath): Remark 8.5;
              check_Fprime.py      e^{H(x)} q_u(x, x) on a uniform finite-volume grid out to r = 1.5, against
                                   Theorem F: Remark 7.4(d). It imports rim_kernel from ../code_B (its location in
                                   the original repository); here rim_kernel.py is in ../radial_kernel, so run it
                                   with PYTHONPATH=../radial_kernel (command below). It writes no __pycache__.
radial_bound_indep/
            Independent checks of Section 8, written from scratch during its audit (unchanged copies of the
            files in targets/chemotaxis-bound/code_hostile_C/ of this repository, outputs included):
              hc_constants.py      ball-arithmetic check of every constant of Section 8, including the bound
                                   51.37 for the supremum of eps on [100, 1e4];
              hc_return_part.py    the return part D_u(a, a) - D^tr_u of Sections 8.5 and 11.2 by an
                                   independent solver that records visits to a' = (r1 + a)/2; S(a) and the ratios
                                   -log S/Delta_a, -log S/delta_a, a^2 S(a) for gamma = 100, 200, 400;
              hc_return_large_a.py, hc_return_larger_a.py
                                   the same for gamma = 100 and a = 8, ..., 48 and a = 48, ..., 128 (they import
                                   hc_return_part; run with PYTHONDONTWRITEBYTECODE=1 to avoid __pycache__/).
general_data/ (version 4)
            Written during the blind reconstruction of the fourth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_blind_D/ of this repository, outputs included):
              radial_modes.py      the planar kernel p_2(x, y) at t = 2 by angular modes: for each l the radial
                                   kernel with killing rate l^2/r^2 (exponentially fitted finite volumes,
                                   backward Euler, sparse LU), summed with the weights of Lemma 9.1; it also
                                   evaluates the intermediate bound of Theorem 9.3 (column sup_y B) and, in
                                   mode "far", the radial kernel D_2 from far starts.
general_data_indep/ (version 4)
            Written during the audit of the fourth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_hostile_D/ of this repository, output included):
              constants_D.py       recomputes the constants of the write-up of the fourth pass and of the
                                   counterexample to the lemma (M2D) of Remark 12.8; it writes
                                   constants_D_out.txt next to itself and prints the same lines. Its one FAIL
                                   line is the hypothesis gamma >= 1e8 of the write-up at T = 2, corrected to
                                   gamma >= 4e8 in Corollary M of version 5 (Corollary B(a) at t = 2). Its last
                                   line uses the cruder factor e^(-1)
                                   in place of e^(-1/4) of Remark 12.8.
exponent/ (version 5)
            Written for the write-up of the fifth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_E/ of this repository, output included):
              constants_E.py       recomputes the displayed constants of the write-up of the fifth pass,
                                   among them 2.3 e^(1/4) <= 2.954 (Lemma 9.10) and the totals C = 4.3e3 and 776
                                   of Remark 9.14(b); it prints each check with the flag "ok" and ends with "ALL OK".
            Not copied: the write-up's run_peaks.py and its outputs, whose gamma = 1600 value is superseded
            (Remark 9.14(e)) and which the paper does not quote.
exponent_indep/ (version 5)
            Written during the audit of the fifth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_hostile_E/ of this repository, outputs included):
              e4_green.py          compares Lemma 9.11 (the write-up's bound (3.2)) with e times the exact
                                   angular-mode sum of radial resolvents, for gamma = 100 and 1600, V = 3/2,
                                   levels a1, 1.5, 3, alpha = 1e-1 ... 1e-6 (Remark 9.12(c)).
              peaks_bdf2.py        sup_y p_2(x, y) by angular modes with an independent scheme (vertex-centred
                                   finite volumes, Scharfetter-Gummel fluxes, BDF2 in time); arguments
                                   GAMMA DT r0 r0 ... (Remark 9.14(e)).
exponent_blind/ (version 5)
            Written during the blind reconstruction of the fifth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_blind_E/ of this repository, outputs included):
              r3_r4_check.py       mode "r3 GAMMA A": the left side of Lemma 9.11 for the shell [A - 4/gamma, A)
                                   against 1 + log+(V/alpha) (Remark 9.12(c)); mode "r4": P_c(tau_2c <= V) by a
                                   killed radial solver against the bound of Lemma 9.9 (after Lemma 9.9).
log_factor/ (version 6)
            Written for the write-up of the sixth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_F/ of this repository, outputs included):
              check_F.py           part 1: E_1 tau_{r1} = f(1) by quadrature, against the bound of Lemma 9.17;
                                   part 2: the minimum of x g_mu(x)/sqrt(mu) in the window of Lemma 9.16;
                                   part 3: eps_5(gamma) and C_5 of Lemma 8.20 on a grid of gamma; part 4: the
                                   first grid value of log10(gamma) from which each of (G2)-(G4) of the proof
                                   of Theorem N holds; part 5: sqrt(v) D_v(r1, rho) at the rim (Lemma 9.18) by
                                   the backward-Euler scheme of general_data/radial_modes.py. check_F.py looks
                                   for radial_modes.py in ../code_blind_D (its location in the original
                                   repository); here it is in ../general_data, so run part 5 with
                                   PYTHONPATH=../general_data (command below).
log_factor_indep/ (version 6)
            Written during the audit of the sixth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_hostile_F/ of this repository, outputs included):
              f2_arrival_density.py  s f(s)/gamma^(1/2) in the window of Lemma 9.16 for T = 1 and gamma = 100,
                                   400, 1600, by numerical Laplace inversion (Talbot's method);
              f3_f4_check.py       E_1 tau_{r1} by quadrature in the swapped order (gamma = 1e2, 1e3, 1e4), and
                                   sqrt(v) D_v(r1, rho) by an exact-in-time spectral solution of a conservative
                                   discretization of the radial generator (Lemmas 9.17 and 9.18);
              f3_logspace.py       E_1 tau_{r1} for gamma = 1e2, ..., 1e8, with exponents in ratio form;
              fit_peaks.py         fits of point/gamma^(1/2) of Table 1 (Section 11, item (c)).
log_factor_blind/ (version 6)
            Written during the blind reconstruction of the sixth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_blind_F/ of this repository, output included):
              check_R5_R6.py       E_1 tau_{r1} by quadrature; sqrt(v) D_v(r1, rho) on [r1 - 0.036 sqrt(v), r1]
                                   by implicit finite volumes; the constant of its window lemma; and C_16 of its
                                   form of Lemma 8.20 (Remarks 8.23(c) and 9.19(c)).
halftime_indep/ (version 7)
            Written during the audit of the seventh pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_hostile_G/ of this repository, outputs included):
              coupled_radial.py    the half-time tau_C of the radial system (1) of the paper: finite volumes for
                                   the radial mass density of rho_1, Scharfetter-Gummel fluxes for the drift
                                   grad Phi, implicit Euler steps with lagged drift, rho_2 by the exponential
                                   formula (S5); seven cases, with h = 0.005, dt = 2e-4, or with --fine
                                   h = 0.0025, dt = 1e-4 (Section 11, item (h)). The lines "Theorem A lower bound"
                                   print the lower bound of Theorem O (Theorem A of the write-up of the seventh
                                   pass), and "paper Thm D(ii)" that of Theorem D(ii);
              b2_trapping_ie.py    P(|X_u| < 1/2) for the starting radii 1, 1.5, 3 and gamma = 1e3, 4e3, 1e4, by
                                   implicit Euler steps of a Scharfetter-Gummel radial Fokker-Planck scheme
                                   (Remark 10.6(c)).
halftime_blind/ (version 7)
            Written during the blind reconstruction of the seventh pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_blind_G/ of this repository, outputs included):
              n1_trapping.py       min over u in [1/2, U] of P(|X_u| < 1/2) from the unit circle, and the
                                   equilibrium mass of B_{1/2}, for gamma = 16, 32, 64, 256, 1024 (Remark 10.6(c));
              n2_halftime.py       a radial solver for the half-time of (1): finite volumes for the radial mass
                                   density of rho_1, Scharfetter-Gummel fluxes, implicit Euler steps, rho_2
                                   multiplied by exp(-eps rho_1 dt) at each step; used by the next two scripts
                                   (n2_diffusive.py loads it with a finer far grid);
              n2_runs.py           tau_C gamma/L^2 for L = 8, 16 and gamma = 64, 256, 1024, 4096, a time-step check
                                   and a variant with eps = gamma (Section 11, item (h); Remark 10.10(a));
              n2_diffusive.py      the branch L^2/(4a): gamma = 64, L = 32, M_0 = 2 (gamma + 1) e^a for
                                   a = 20, 40, 80, 160 (Section 11, item (h)).
gap_regime/ (version 8)
            Written for the write-up of the eighth pass (unchanged copies of check_T.py, out_C.txt and out_D.txt
            in targets/chemotaxis-bound/code_H/ of this repository; parts A and B of check_T.py are not quoted in
            the paper, and their outputs are not included):
              check_T.py           radial grids, theta = 1, chi = gamma. Part C: gamma E J/theta for unit
                                   windows, for the linear flow in five static test potentials started at
                                   |x| = 1/2 and at x = 0, gamma = 100, 400, 1600 (Section 11, item (i); Problem
                                   12.4). Part D: the minimum over q of gamma int rho_2 dpi_Phi/theta for the
                                   thinned cores q 1_{B_rc} + rim, rc^2 (1 - q) = 1/2, gamma = 1e2, ..., 1e6
                                   (Section 11, item (i)).
gap_regime_indep/ (version 8)
            Written during the audit of the eighth pass (unchanged copies of the files in
            targets/chemotaxis-bound/code_hostile_H/ of this repository, outputs included, except arith_checks.py
            and its output, which check arithmetic of the write-up and are not quoted in the paper):
              coupled_check.py     the radial system (1): finite volumes for n = 2 pi r rho_1, Scharfetter-Gummel
                                   fluxes, implicit Euler steps; along the solution, the ratios of the two sides
                                   of Theorem T(a) with w = gamma/4 and of Theorem T(b), for six parameter sets
                                   (argument a: cases A-C, with a refined copy of case A; argument b: cases D-F)
                                   (Section 11, item (i));
              mc_identities.py     Euler-Maruyama particles for the linear flow in prescribed radial potentials
                                   with rho_2 nonincreasing in time, gamma = 100, w = 25, 4000 paths, dt = 5e-4:
                                   the identities of Lemma 10.16, the bound of Lemma 10.15 and (41), term by term
                                   (Section 11, item (i));
              mc_dt_check.py       the residual of the identity (40) for dt = 1e-3, 5e-4, 2.5e-4, on [0, 5]
                                   (Section 11, item (i)).
gap_regime_blind/ (version 8)
            Written during the blind reconstruction of the eighth pass (unchanged copies of coupled_pde.py,
            static_R5.py and their outputs in targets/chemotaxis-bound/code_blind_H/ of this repository; its
            other scripts, on the arithmetic of its constants and Monte Carlo checks of its identities, are not
            quoted in the paper and are not included):
              coupled_pde.py       a radial solver for (1): finite volumes, Scharfetter-Gummel fluxes, implicit
                                   Euler steps, exact exponential update of rho_2; L = 8, gamma = 200 and 1000;
                                   the minima over t of gamma (D(t+w) - D(t))/((1 - e^{-eps w}) M(1/2,t)) for
                                   w = gamma/4 (line "R1") and w = 1 (line "R2") (Section 11, item (i));
              static_R5.py         gamma int rho_2 dpi_Phi/theta for intact, eaten and partially eaten cores,
                                   300 random step profiles and a random descent, gamma = 1e2, 1e3, 1e4 (Section
                                   11, item (i)).


COMMANDS

Run each command from the directory named in the "cd" line before it. The times are wall-clock times on a shared
8-core machine.

cd solver_I
python3 run_table1_I.py all                    > out_table1_I.txt                 # about 5 min
python3 extras.py                              > out_extras_I.txt                 # about 3 min
python3 full_solver.py                         > out_full_solver_I.txt            # about 1 min
python3 run_refinement_I.py                    > out_refinement_I.txt             # about 1 min

cd ../solver_II
python3 run_equilibrium_II.py                  > out_equilibrium_II.txt           # seconds
python3 run_table1_ring_II.py 1e3 1e4 1e5 1e6  > out_table1_ring_II.txt           # about 42 min (38 min for gamma = 1e6)
python3 run_table1_point_II.py 3               > out_table1_point_II.txt          # about 13 min
python3 run_table2_II.py all                   > out_table2_II.txt                # about 11 min
python3 run_table2_windows_II.py               > out_table2_windows_II.txt        # about 9 min
python3 run_discrete_equilibrium_II.py         > out_discrete_equilibrium_II.txt  # seconds
python3 run_mesh_study_II.py small 2           > out_mesh_study_II.txt            # about 11 min with 2 processes
python3 run_mesh_study_II.py 1e6 2             > out_mesh_study_1e6_II.txt        # about 65 min with 2 processes

cd ../model
python3 model_check.py                         > out_model_check.txt              # seconds

cd ../radial_kernel
python3 rim_kernel.py                          > rim_kernel_output.txt            # seconds
python3 transit_green.py                       > transit_green_out.txt            # seconds
python3 besq_density_sup.py                    > besq_density_sup_out.txt         # seconds
(python3 lemmaF_check.py 100 30 0.005 0.01 0.02 0.05 0.2 1.0; python3 lemmaF_check.py 1000 30 0.0005 0.001 0.002 0.005 0.05 1.0; echo DONE) > lemmaF_out.txt   # about 2 min
(METHOD=dehoog NPTS=9 python3 lemmaF_check.py 10000 40 0.01 1.0; echo DONE) > lemmaF_out_1e4_b.txt   # about 6 min

cd ../radial_kernel_indep
python3 constants_check.py                     > constants_check_out.txt          # seconds
python3 kernel_check.py                        > kernel_check_out.txt             # about 10 s
python3 hitting_check.py                       > hitting_check_out.txt            # about 15 s
python3 prop_a_check.py                        > prop_a_check_out.txt             # about 25 s
python3 e2e_check.py                           > e2e_check_out.txt                # about 20 s

cd ../radial_bound
python3 iii_constants.py                       > iii_constants_out.txt            # 0.4 s
python3 check_F2b.py                           > check_F2b_out.txt                # 2.4 s
PYTHONPATH=../radial_kernel python3 check_Fprime.py > check_Fprime_out.txt        # 0.7 s

cd ../radial_bound_indep
python3 hc_constants.py                        > hc_constants_out.txt             # 0.3 s
(python3 hc_return_part.py; echo RETDONE)      > hc_return_part_out.txt           # about 4 min (225 s)
(python3 hc_return_large_a.py; echo LARGEDONE) > hc_return_large_a_out.txt        # 6 s
python3 hc_return_larger_a.py                  > hc_return_larger_a_out.txt       # 1.4 s

cd ../general_data
python3 radial_modes.py far                    > out_far.txt                      # 1.7 s
python3 radial_modes.py fourier 100            > out_fourier_100.txt              # 34 s
(python3 radial_modes.py fourier 400; echo DONE2) > out_fourier_400.txt           # 139 s
(python3 -c 'import radial_modes as m; m.fourier(400.0,[18.,19.,20.,21.,22.])'; echo DONE3) > out_fourier_400_refine.txt   # 7.5 s

cd ../general_data_indep
python3 constants_D.py                         > constants_D_stdout.txt           # 0.1 s (also writes constants_D_out.txt)

cd ../exponent
python3 constants_E.py                         > constants_E_out.txt              # 0.1 s

cd ../exponent_indep
python3 e4_green.py                            > e4_green_out.txt                 # 4.4 s
python3 peaks_bdf2.py 100 0.0005 7.5 8 8.5 9 9.5               > peaks_100_out.txt           # 4.0 s
python3 peaks_bdf2.py 400 0.00025 17 18 18.5 19 19.5 20 21     > peaks_400_out.txt           # 23.5 s
python3 peaks_bdf2.py 1600 0.00025 35 36 37 37.5 38 38.5 39 40 > peaks_1600_out.txt          # 59.6 s
python3 peaks_bdf2.py 1600 0.00025 39.25 39.5 39.75            > peaks_1600_refine_out.txt   # 30.6 s
python3 peaks_bdf2.py 1600 0.000125 39 39.5                    > peaks_1600_dt_out.txt       # 43.8 s

cd ../exponent_blind
(python3 r3_r4_check.py r3 100 1; python3 r3_r4_check.py r3 400 1; python3 r3_r4_check.py r3 100 2; python3 r3_r4_check.py r3 400 2) > out_r3.txt   # 45.4 s
(python3 r3_r4_check.py r4; echo DONE)        > out_r4.txt                       # 0.9 s

cd ../log_factor
python3 check_F.py 2 3 4                       > out_check_234.txt 2>&1           # 0.4 s
PYTHONPATH=../general_data PYTHONDONTWRITEBYTECODE=1 python3 check_F.py 1 5 > out_check_15.txt   # 1.0 s

cd ../log_factor_indep
python3 f2_arrival_density.py                  > out_f2.txt                       # 160 s
python3 f3_f4_check.py                         > out_f3_f4.txt                    # 5.7 s
python3 f3_logspace.py                         > out_f3_logspace.txt 2>&1         # 3.2 s
python3 fit_peaks.py                           > out_fit_peaks.txt                # 0.1 s

cd ../log_factor_blind
python3 check_R5_R6.py                         > check_R5_R6.out                  # 8.0 s

cd ../halftime_indep
(python3 coupled_radial.py; python3 coupled_radial.py --fine) > out_coupled_radial.txt   # 42 s (8.7 s + 32.9 s)
python3 b2_trapping_ie.py                      > out_b2_trapping_ie.txt           # about 5 min (305 s)

cd ../halftime_blind
python3 n1_trapping.py                         > n1_output.txt                    # 3.8 s
python3 n2_runs.py                             > n2_output.txt                    # 9.0 s
python3 n2_diffusive.py                        > n2b_output.txt                   # 1.2 s

cd ../gap_regime
(python3 check_T.py C; echo DONE_C)            > out_C.txt                        # 2.2 s
python3 check_T.py D                           > out_D.txt                        # 2.6 s

cd ../gap_regime_indep
python3 coupled_check.py a                     > out_coupled_a.txt                # 8.8 s
python3 coupled_check.py b                     > out_coupled_b.txt                # 16 s
python3 mc_identities.py 01                    > out_mc_01.txt                    # about 4 min (236 s)
python3 mc_identities.py 23                    > out_mc_23.txt                    # about 4 min (239 s)
python3 mc_dt_check.py                         > out_mc_dt.txt                    # 82 s

cd ../gap_regime_blind
python3 coupled_pde.py                         > coupled_pde.out                  # 5.6 s
python3 static_R5.py                           > static_R5.out                    # 1.9 s

The times for gap_regime/, gap_regime_indep/ and gap_regime_blind/ are those of the rerun of 2026-12-10 for
version 8 (one thread: OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMBA_NUM_THREADS set to 1,
PYTHONDONTWRITEBYTECODE=1, from a fresh copy of these directories). Every output file was reproduced byte for
byte, except that (i) the stored out_C.txt ends with the marker line DONE_C, which the original command appended
(the command above does the same), and (ii) the elapsed-time stamps such as "run 1.4s" in the header lines of
coupled_pde.out record wall-clock time (one of them was 1.5s in the rerun); the numbers are identical.

The times for halftime_indep/ and halftime_blind/ are those of the rerun of 2026-12-10 for version 7 (one thread:
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMBA_NUM_THREADS set to 1, PYTHONDONTWRITEBYTECODE=1,
from a fresh copy of these directories). Every output file was reproduced byte for byte, except that the stored
out_coupled_radial.txt begins with two comment lines that the script does not print (the run settings, and a
note that the printed loss of mass of rho_1 is meaningless for log(M0) = 30, 60 because of round-off, while the
consumed mass is computed from rho_2); the rest of the file is identical to the output of the command above.

The times for log_factor/, log_factor_indep/ and log_factor_blind/ are those of the rerun of 2026-12-10 for
version 6 (one thread: OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS set to 1, from a fresh copy of
these directories and of general_data/). Every output file was reproduced, with one kind of exception that does
not touch any number: out_check_234.txt and out_f3_logspace.txt contain warnings that the original runs wrote
to standard error and merged into the files, with the paths of the original locations of the scripts, and in
the rerun only these paths differ. The command for out_check_15.txt keeps standard error out of the file; there
it prints a harmless scipy IntegrationWarning.

The times for exponent/, exponent_indep/ and exponent_blind/ are those of the rerun of 2026-12-10 for version 5
(one thread: OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMBA_NUM_THREADS set to 1,
PYTHONDONTWRITEBYTECODE=1, from a fresh copy of these directories). Every output file was reproduced byte for
byte, except (i) the elapsed-time stamps such as "(23s)" in the progress lines "#   l=..." of the peaks runs,
and (ii) the stored peaks_100_out.txt, peaks_400_out.txt and peaks_1600_out.txt end with the "real/user/sys"
lines of the shell's time command, which the original runs appended; the numbers are identical.

The times for general_data/ and general_data_indep/ are those of the rerun of 2026-12-10 for version 4 (one
thread, PYTHONDONTWRITEBYTECODE=1, from a fresh copy of these directories). Every output file was reproduced
byte for byte, except the elapsed-time stamps such as "(31s)" at the end of the progress lines "#   l=..." of
the fourier runs, which record wall-clock time; constants_D_stdout.txt is identical to constants_D_out.txt and
is not stored.

The times for radial_bound/ and radial_bound_indep/ are those of the rerun of 2026-12-10 (one thread:
OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS and NUMBA_NUM_THREADS set to 1, PYTHONDONTWRITEBYTECODE=1,
from a fresh copy of this directory). Every output file was reproduced byte for byte, with two kinds of
exception that do not touch any number: the stored iii_constants_out.txt begins with the two lines of a numpy
RuntimeWarning (overflow in expm1, harmless) that the original run wrote to standard error and merged into the
file, with the path of the original location of the script; and the stored hc_return_part_out.txt and
hc_return_large_a_out.txt end with the marker lines RETDONE and LARGEDONE, which the original commands appended
(the commands above do the same). Apart from these lines the rerun outputs are identical.

The first argument of run_table1_point_II.py and the second argument of run_mesh_study_II.py are numbers of
worker processes; the results do not depend on them. The arguments of lemmaF_check.py are gamma, the number of
mpmath digits, and the values of T. On 2026-12-09 all commands in radial_kernel/ and radial_kernel_indep/ were
rerun; every output file was reproduced byte for byte. On 2026-12-10 radial_kernel/besq_density_sup.py was rerun
again, with the same result.


WHERE THE NUMBERS OF THE PAPER COME FROM

Section 7, Remark 7.4(d)
  ratio at most 0.241 to the bounds of Theorems F and 7.5 (gamma = 2, 20, 1e2, 1e4, 1e6; u = 1e-7, ..., 1e2):
                                     column "max ratio to bound" of radial_kernel_indep/kernel_check_out.txt
  sqrt(u) e^{H(0)} q_u(r1, r1) from 0.40 to about 0.8; spectral gap 29.26 for gamma = 1e6:
                                     rows "sqrt(u)*val" and "spectral gap" of radial_kernel/rim_kernel_output.txt
  ratio at most 0.217 to the bound of Theorem F at every radius (gamma = 1e2, 1e3, 1e4; x from 0.6 to 1.5;
  u = 1e-3, ..., 10):                last line of radial_bound/check_Fprime_out.txt
Section 7, Remark 7.10(c)
  0.595 gamma^(1/4) (gamma = 1e3) and 0.604 gamma^(1/4) (gamma = 1e4), maximized over the tested starts:
                                     radial_kernel_indep/prop_a_check_out.txt, lines T=1.0
  0.598 and 0.884 against 511.2 and 660.0:
                                     lines "worst over these starts" of radial_kernel_indep/e2e_check_out.txt
  maximum density of tau under P_1 (0.549, 0.451, 0.452, 0.471 gamma) and the mean of the computed density of tau (0.522, 0.451, 0.447,
  0.453 log(gamma)/gamma) for gamma = 35, 1e2, 1e3, 1e4:
                                     lines "from x=1" of radial_kernel_indep/hitting_check_out.txt (for gamma = 1e4
                                     the line with fine=0.01)
  mean of the computed density of tau, about 0.456 log(gamma)/gamma for gamma = 1e4 with the mesh width and the time step halved:
                                     the line "from x=1" of the block with fine=0.005 in
                                     radial_kernel_indep/hitting_check_out.txt
Section 7, constants of Lemmas 7.6-7.8, Propositions 7.9 and 7.12, Theorem 7.13 and Corollary H
                                     radial_kernel_indep/constants_check_out.txt (an independent check; the paper
                                     states the corrected constants 0.307 and 0.606 of the audit; the corrected
                                     constant 3.32 belonged to the transit lemma of version 2, which version 3
                                     no longer contains)

Section 8, Remark 8.5 (erratum)
  for mu = 12.5: max_y sqrt(y) p_1(x, y) = 0.198255, 0.199459, 0.199471 at x = 1e3, 1e5, 1e8;
  sqrt(mu) sup p_1 = 0.198146, 0.199338, 0.199458, 0.199470 for mu = 12.5, 125, 1250, 12500:
                                     radial_bound/check_F2b_out.txt (lines "x -> sup_y sqrt(y) p1(x,y)", the two
                                     mpmath lines, and lines "sqrt(mu) sup p1")
Section 8, Remark 8.8(a)
  values of max s f(s; y0)/gamma^(1/2) (0.048 ... 0.137 for gamma = 100, 0.047 ... 0.140 for gamma = 1000):
                                     radial_kernel/lemmaF_out.txt
  0.138 and 0.141 for gamma = 1e4, gamma T = 1e2 and 1e4:
                                     radial_kernel/lemmaF_out_1e4_b.txt (de Hoog's method; runs at smaller
                                     gamma T did not finish within their time limit, so this row covers
                                     gamma T >= 100 only)
Section 8, Lemma 8.10 and Proposition 8.12
  max_w w e^{w/2 - w^2/8} = 4.4079; Mbar(100) = 0.09149 gamma^2; v*(100) = 7.1213; eps(100) = 51.31,
  eps(400) = 0.0148 (printed 0.01475); eps decreasing on the grid of gamma:
                                     radial_bound/iii_constants_out.txt
  the same constants in ball arithmetic, and the rigorous bound 51.37 (printed [51.361369 +/- 1.95e-7]) for the
  supremum of eps on [100, 1e4], attained at gamma = 100:
                                     radial_bound_indep/hc_constants_out.txt, Section 3
  (the remaining constants of Section 8, e.g. C_F <= 0.655, 1.5271, A <= 7.76 gamma^(1/2), 66.9/(2 pi) <= 10.7,
  60.9/(2 pi) <= 9.7, are checked in Sections 1, 2, 4 and 5 of the same file)

Section 10, Table 1
  column "eq."                       solver_II/out_equilibrium_II.txt
  ring (I), point (I)                solver_I/out_table1_I.txt, lines with T=1
  ring (II)                          solver_II/out_table1_ring_II.txt
  point (II)                         solver_II/out_table1_point_II.txt
  ring/gamma^(1/4), point/gamma^(1/2) computed from the (I) values
Section 10, Table 2                  solver_II/out_table2_II.txt, first three blocks (window T/2 <= t <= T + 10 s_T)

Section 10, paragraph "Solvers"
  solver (I) stable to four digits under grid and time-step refinement:
                                     solver_I/out_refinement_I.txt (also more angular modes for point data);
                                     solver_I/out_full_solver_I.txt compares the hybrid scheme with a solve on the
                                     whole domain
  solver (II) mesh, fluxes, time steps and angular modes:
                                     build_faces, operator and simulate in radial_fp.py, point_peak in point_fp.py,
                                     and the settings at the top of run_table1_ring_II.py, run_table1_point_II.py
                                     and run_table2_II.py
  mass conserved to 1e-11            column |mass-1| of solver_II/out_table1_ring_II.txt
  0.35% and 1.3% too low with exponentially fitted fluxes everywhere (flux=sg), gamma = 1e4;
  changes of at most 0.02% when h_far is refined or the time step halved, gamma <= 1e5;
  0.15% and 0.21% lower with h_far = 2 gamma^(-1/2), gamma = 1e4 and 1e5:
                                     solver_II/out_mesh_study_II.txt
  gamma = 1e6, halving h_far or the time step:
                                     solver_II/out_mesh_study_1e6_II.txt against the gamma = 1e6 line of
                                     solver_II/out_table1_ring_II.txt
  peak windows of solver (II)        mask tt >= 0.5 T in radial_fp.simulate and point_fp.point_peak; end times
                                     t_end_sig = 30 (ring, simulate) and 10 (point, point_peak)

Section 10, items
  (a) agreement within 0.1%          Table 1
  (b) local exponents, ring/gamma^(1/4); the value 0.0771 is c_rad in model/out_model_check.txt
  (c) local exponent about 0.57      Table 1, point (I)
  (d) peak radius and time           columns r_peak and (t_peak-T)/s_T of solver_I/out_table1_I.txt (all lines with
                                     gamma >= 1e3, including the "extra" lines), solver_II/out_table1_ring_II.txt
                                     and solver_II/out_table1_point_II.txt; times t and radii r of the global peaks
                                     in solver_II/out_table2_II.txt. gamma = 400: first line of
                                     solver_I/out_table1_I.txt and first line of solver_II/out_equilibrium_II.txt
  (e) T-dependence                   lines with T=4 and T=16 of solver_I/out_table1_I.txt; block (1) of
                                     solver_I/out_extras_I.txt
  (f) delta = 0.3 suprema            Table 2; over T/2 <= t <= T + 30 s_T and T + 100 s_T: last two blocks of
                                     solver_II/out_table2_II.txt and solver_II/out_table2_windows_II.txt (six digits,
                                     with the time at which the supremum is attained); equilibrium level:
                                     solver_II/out_equilibrium_II.txt. Over the longer windows the delta = 0.3
                                     supremum levels off at the discrete equilibrium of the scheme, which exceeds
                                     the exact equilibrium by 3.6e-6 (gamma = 1e4) and 1.2e-6 (gamma = 1e5):
                                     solver_II/out_discrete_equilibrium_II.txt
  (g) I_1 values                     block (2) of solver_I/out_extras_I.txt

Section 11.1 (and 11.4)
  max F, c_rad, 1/(16 pi^(3/2)); the factors 1.36, 1.15, 1.07, 1.04 (ring); the 11-13% excess of the point model;
  the ratios 1.13, ..., 0.905 after Conjecture 11.1:
                                     model/out_model_check.txt
  Section 11.4, "the observed growth of max_t I_1(t) like gamma^(1/2)": item (g).

Section 11.2 (numerics after Problem 11.2), all for the solver of radial_bound_indep/
  gamma = 100, 1.25 <= a <= 4: -log S/delta_a in [1.21, 1.24]; gamma = 200 and 400, 1.5 <= a <= 4: about 1.10
  and 1.05; -log S/(H(0) - H(a)) = 0.79 at a = 1.25:
                                     radial_bound_indep/hc_return_part_out.txt (block "gamma = 100, h = 0.01" and
                                     the blocks for gamma = 200 and 400)
  gamma = 100, a = 8 ... 128: a^2 S(a) from 2.8e-7 to 6.4e-8; -log S/delta_a up to 1.53; -log S/(H(0) - H(a))
  down to 0.21:                      radial_bound_indep/hc_return_large_a_out.txt and
                                     radial_bound_indep/hc_return_larger_a_out.txt

Section 9, Remark 9.6(c) (Remark 9.5(c) of version 4)
  gamma = 100: max over starts of sup_y p_2 = 0.5731 (0.0573 gamma^(1/2)) at r0 = 8.5, target r = 0.7137;
  sup_y B up to 4.0978; sup_y p_2 about 0.04 for r0 >= 13:
                                     general_data/out_fourier_100.txt
  gamma = 400: 1.0786 (0.0539 gamma^(1/2)) at r0 = 19, target r = 0.7112; sup_y B 12.1065 (coarse grid) and
  12.6958 (refined grid); sup_y p_2 about 0.04 for r0 >= 26:
                                     general_data/out_fourier_400.txt and general_data/out_fourier_400_refine.txt
  The far-field table general_data/out_far.txt is not quoted in version 4.
Section 12.5, after Problem 12.7: the values 0.057 gamma^(1/2) and 0.054 gamma^(1/2) are those above, and
  0.055 gamma^(1/2) for gamma = 1600 is that of Remark 9.14(e) below.
Section 9, Remark 9.6(a), and Remark 12.8 (constants checked by the audit of the fourth pass):
                                     general_data_indep/constants_D_out.txt
Section 9, after Lemma 9.9 (version 5)
  gamma^(-1) log P_c(tau_2c <= V) between -0.1733 and -0.1588 for gamma = 100, 200, 400 and c, V in {1, 2};
  ratio to the proved bound at most 7.57e-6:
                                     exponent_blind/out_r4.txt
Section 9, Remark 9.12(c) (version 5)
  audit: ratio of e times the resolvent sum to the bound (3.2) of the write-up at most 0.0352 (column "ratio",
  all cases); slope towards 1.151 per decade on the circle; saturation inside the shell:
                                     exponent_indep/e4_green_out.txt
  blind reconstruction: ratio to 1 + log+(V/alpha) at most 0.2165 (gamma = 100, 400; a = 1, 2):
                                     exponent_blind/out_r3.txt
Section 9, Remark 9.14(b) (version 5)
  C = 4.3e3 (printed 4259, with 60 in place of 7.76) and 776 (with 7.76), write-up of the fifth pass:
                                     exponent/constants_E_out.txt
Section 9, Remark 9.14(e), and Section 11, item (c) (version 5)
  gamma = 100: 0.5743 at r0 = 9.0 (0.5738 at 8.5):          exponent_indep/peaks_100_out.txt
  gamma = 400: 1.0833 at r0 = 19:                            exponent_indep/peaks_400_out.txt
  gamma = 1600: 2.1984 at r0 = 39.25 (2.1977 at 39.5):       exponent_indep/peaks_1600_out.txt and
                                                             exponent_indep/peaks_1600_refine_out.txt
  gamma = 1600, dt halved: 2.1977 at r0 = 39.5, 2.1562 at 39: exponent_indep/peaks_1600_dt_out.txt
Section 9, Remark 9.19(d) (version 6): about 0.055 gamma^(1/2) for 100 <= gamma <= 1600: the values of
  Remarks 9.6(c) and 9.14(e) above.
Section 8, Remark 8.23(b) (version 6)
  C_5 about 1351 (printed 1350.7 at gamma = 308.3); eps_5(100) about 422; eps_5(3000) <= 6e-6:
                                     part (3) of log_factor/out_check_234.txt
Section 8, Remark 8.23(c) (version 6)
  C_16 about 982, near gamma = 290:  line "R4" of log_factor_blind/check_R5_R6.out
Section 9, proof of Theorem N (version 6)
  (G2), (G3), (G4) first hold at log10(gamma) = 26.25, 2, 6.25 on the grid:
                                     part (4) of log_factor/out_check_234.txt
Section 9, Remark 9.19(c) (version 6)
  E_1 tau = 0.4506, 0.4474, 0.4574, 0.4652, 0.4708, 0.4749, 0.4780 times log(gamma)/gamma, gamma = 1e2, ..., 1e8:
                                     part (1) of log_factor/out_check_15.txt (write-up);
                                     log_factor_indep/out_f3_logspace.txt and out_f3_f4.txt (audit);
                                     lines after "R6" of log_factor_blind/check_R5_R6.out (blind, gamma <= 1e6)
  sqrt(v) D_v(r1, rho) between 0.71 and 0.82 (write-up):
                                     part (5) of log_factor/out_check_15.txt
  between 0.728 and 0.820 on the range of Lemma 9.18(b), and sqrt(w) D_w(r1, r1) >= 0.659 (audit):
                                     log_factor_indep/out_f3_f4.txt (rows marked "v>=8/g" for the first, column
                                     sqrt(v)D(r1,r1) of all rows for the second)
  0.73 to 0.89 (blind):              lines after "R5" of log_factor_blind/check_R5_R6.out
  reflected value 0.798:             last line of log_factor_indep/out_f3_f4.txt
  min x g_mu(x)/sqrt(mu) between 0.2366 and 0.2420:
                                     part (2) of log_factor/out_check_234.txt
  s f(s)/gamma^(1/2) between 0.123 and 0.141:
                                     log_factor_indep/out_f2.txt
  window constant at least 0.0627 (blind):
                                     lines after "R1" of log_factor_blind/check_R5_R6.out
Section 11, item (c) (version 6)
  fits 0.0328 + 0.00766 log gamma (maximal residual 0.0018) and 0.0544 gamma^0.0687 (0.0003); slopes from 0.0059
  to 0.0089 on successive half-decades; 1/(16 pi^(3/2)) = 0.0112:
                                     log_factor_indep/out_fit_peaks.txt (its input, typed in fit_peaks.py, is the
                                     column point (I) of Table 1 divided by gamma^(1/2), to four digits)
Section 1.8, before Theorem P, and Section 10, Remark 10.6(c) (version 7)
  P(|X_u| < 1/2) = 0.4474, 0.4729, 0.4828 for gamma = 1e3, 4e3, 1e4, for every u in [0.5, 5] and the starting
  radii 1, 1.5, 3 (hence "between 0.44 and 0.49" in Section 1.8):
                                     halftime_indep/out_b2_trapping_ie.txt
  min over [1/2, U] = 0.1732, 0.2664, 0.3256, 0.4023, 0.4480 and equilibrium mass of B_{1/2} = 0.1729, 0.2670,
  0.3256, 0.4023, 0.4480 (gamma = 16, 32, 64, 256, 1024; U = 40, 40, 40, 20, 10, set in n1_trapping.py):
                                     columns 2 and 4 of halftime_blind/n1_output.txt
Section 10, Remark 10.10(a), and Section 11, item (h) (version 7)
  tau_C gamma/L^2 between 0.27 and 0.34 (L = 8, 16; gamma = 64, ..., 4096); tau_C = 0.0052 for L = 8,
  gamma = 4096:                      main table of halftime_blind/n2_output.txt
Section 11, item (h) (version 7)
  tau_C = 0.9189, 0.4545, 0.2229 (gamma = 20, log M0 = 15, 30, 60) and 2.3733, 2.3735 (gamma = 40, eps = 100,
  1e4); omega = 1.103; lower bounds 0.078 (Theorem O) and 0.031, 0.023 (Theorem D(ii)):
                                     cases 0-2, 5, 6 of the block "mesh h=0.0025" of
                                     halftime_indep/out_coupled_radial.txt
  at most 1.3% change under halving of h and dt (largest for case 2: 0.2200 against 0.2229):
                                     the blocks "mesh h=0.005" and "mesh h=0.0025" of the same file
  tau_C log(eps M0)/L^2 = 0.0538, 0.0533, 0.0522: computed from the values above (L = 16)
  tau_C a/L^2 = 0.030, 0.036, 0.039, 0.034 (a = 20, 40, 80, 160): halftime_blind/n2b_output.txt
Section 11, item (i) (version 8)
  ratio of the two sides of Theorem T(a), w = gamma/4, at least 23.2 (gamma = 100) and 43.8 (gamma = 400); of
  Theorem T(b) at least 9.2e3; mass balance to about 1e-12:
                                     lines "Prop 3.3(c)", "Prop 3.6" and "mass balance err" of
                                     gap_regime_indep/out_coupled_a.txt and out_coupled_b.txt (case A has no
                                     admissible window for w = gamma/4; in cases E and F, tau_C is infinite and
                                     the windows lie in [0, 80])
  identity of Lemma 10.16(a) to within 0.5%, mean of (40) to within 2.1%; max_u E|X_u|^2 <= 0.374;
  E J/(theta w/gamma) between 20.0 and 45.7:
                                     lines (a), (b), "Lemma 3.1" and "Prop 3.3(a)" of
                                     gap_regime_indep/out_mc_01.txt and out_mc_23.txt (the percentages compare
                                     the two sides printed in lines (a) and (b))
  the residual of (40) decreases as dt is halved:
                                     column "residual RHS-LHS" of gap_regime_indep/out_mc_dt.txt
  minima 52.7, 53.7, 96.4 (w = gamma/4) and 56.4, 56.5, 114.9 (w = 1) for the scheme of the blind
  reconstruction:                    lines "R1" and "R2" of gap_regime_blind/coupled_pde.out
  bounds from Theorem T(b): 0.0396/(1 + log(25 gamma)) = 0.0042, 0.0036 for gamma = 200, 1000 (computed)
  unit windows: minimum of gamma E J/theta = 23.2, 43.0, 78.8 for gamma = 100, 400, 1600, against the bounds
  0.0045, 0.0039, 0.0034:            gap_regime/out_C.txt (minimum over the five potentials and the two starts;
                                     the bounds are printed in the block headers)
  thinned cores: 20.08, 36.87, 50.62, 62.45, 73.41 for gamma = 1e2, ..., 1e6:
                                     gap_regime/out_D.txt
  search of the blind reconstruction: 20.0, 36.6, 43.7 for gamma = 1e2, 1e3, 1e4:
                                     line "random descent from best partial core" of
                                     gap_regime_blind/static_R5.out
Section 12, Problem 12.4 (version 8)
  gamma E J/theta at least 23.2, 43.0, 78.8 for gamma = 100, 400, 1600: gap_regime/out_C.txt, as for item (i)

Numbers of version 2 that version 3 no longer quotes
  0.19014, 0.19799, 0.19846, 0.19946 (region x > 2(mu+1)) and the false bound 0.1962 for sqrt(y) p_1
  (version 2, after Proposition 10.3): radial_kernel/besq_density_sup_out.txt; see Remark 8.5 of version 3
  maxima 1.32-1.55 and 4.0-4.5 (version 2, after Lemma 10.4):
                                     radial_kernel/transit_green_out.txt
