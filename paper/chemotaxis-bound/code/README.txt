Code and outputs for the numerical evidence of Section 9, the heuristic model of Section 10.1, and the numerical
remarks of Sections 7 and 10.2 of
"On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"
Curated by Paata Ivanisvili. Everything here is numerical evidence; no proof in the paper uses it.

Equation: d_t rho = Lap rho - div(rho grad H) in the plane, H the flat-top potential (4.11), r1 = 2^(-1/2).
Data: unit mass at radius ell, ell^2 = 1 + T (gamma - 8)/2 (so that E tau_1 = T), either uniform on the circle
("ring" data, radial) or at the point (ell, 0) ("point" data). s_T = standard deviation of tau_1,
s_T^2 = 32 (ell^4 - 1) / ((gamma - 16) (gamma - 8)^2), about 2 sqrt(2) T gamma^(-1/2).
Radial kernel (Section 7): q_u(r, r') is the transition density of R = |X| with respect to m(dr) = r e^{H(r)} dr,
and D_u(r0, r) = e^{H(r)} q_u(r0, r).


REQUIREMENTS

python3 (tested with 3.12.3), numpy (2.5.5), scipy (1.18.1), numba (0.68.1), mpmath (1.3.0).
numba is used by solver_I/ and solver_II/ only; it compiles the kernels on first use and caches them in a
directory __pycache__/ next to the scripts. mpmath is used by radial_kernel/besq_density_sup.py and
radial_kernel/lemmaF_check.py only.
numpy may print RuntimeWarnings about overflow in x/expm1(x) at large x on standard error; they are harmless
(the computed value is the correct limit 0). The output files contain standard output only.


LAYOUT AND PROVENANCE

solver_I/   Solver (I) of Section 9: exact squared-Bessel arrival law outside |x| = 3/2, finite volumes with
            exponentially fitted fluxes and angular Fourier modes inside, BDF2 in time.
            inner_solver.py, extras.py and full_solver.py are unchanged copies of the scripts that produced the
            solver (I) numbers of the paper (they are also in targets/chemotaxis-bound/code_A/ of this repository).
            run_table1_I.py and run_refinement_I.py only call inner_solver.run with the settings of the reported runs.
solver_II/  Solver (II) of Section 9: direct solve of (5.1) on the disk |x| <= ell + 10 + 4 sqrt(T), written from
            scratch, independently of solver (I), during the audit of the result
            (targets/chemotaxis-bound/audit_hostile.md, Section 5). radial_fp.py, point_fp.py and inside_rim.py are
            unchanged copies of that solver; the run_*_II.py drivers only call them with the settings of the
            reported runs (listed at the top of each driver).
model/      model_check.py evaluates the heuristic model of Section 10.1 at finite gamma.
radial_kernel/
            Scripts written with the results of Section 7 (unchanged copies of the files in
            targets/chemotaxis-bound/code_B/ of this repository, outputs included):
              rim_kernel.py        spectral computation of e^{H(0)} q_u(r1, r1) on a Gauss-Legendre grid;
              transit_green.py     the integral of Lemma 10.4, by quadrature of the Green function;
              besq_density_sup.py  suprema of the squared Bessel density p_1 of Section 10.2 (Debye expansion of
                                   log I_mu, checked against mpmath);
              lemmaF_check.py      the density of the hitting time T_{1/2} of Conjecture 10.2, by numerical
                                   Laplace inversion (Talbot's method; de Hoog's method with METHOD=dehoog).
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

The first argument of run_table1_point_II.py and the second argument of run_mesh_study_II.py are numbers of
worker processes; the results do not depend on them. The arguments of lemmaF_check.py are gamma, the number of
mpmath digits, and the values of T. On 2026-12-09 all commands in radial_kernel/ and radial_kernel_indep/ were
rerun; every output file was reproduced byte for byte.


WHERE THE NUMBERS OF THE PAPER COME FROM

Section 7, Remark 7.4(d)
  ratio at most 0.241 to the bounds of Theorems F and 7.5 (gamma = 2, 20, 1e2, 1e4, 1e6; u = 1e-7, ..., 1e2):
                                     column "max ratio to bound" of radial_kernel_indep/kernel_check_out.txt
  sqrt(u) e^{H(0)} q_u(r1, r1) from 0.40 to about 0.8; spectral gap 29.26 for gamma = 1e6:
                                     rows "sqrt(u)*val" and "spectral gap" of radial_kernel/rim_kernel_output.txt
Section 7, Remark 7.10(c)
  0.595 gamma^(1/4) (gamma = 1e3) and 0.604 gamma^(1/4) (gamma = 1e4), maximized over the tested starts:
                                     radial_kernel_indep/prop_a_check_out.txt, lines T=1.0
  0.598 and 0.884 against 511.2 and 660.0:
                                     lines "worst over these starts" of radial_kernel_indep/e2e_check_out.txt
  maximum density of tau under P_1 (0.549, 0.451, 0.452, 0.471 gamma) and E_1 tau (0.522, 0.451, 0.447,
  0.453 log(gamma)/gamma) for gamma = 35, 1e2, 1e3, 1e4:
                                     lines "from x=1" of radial_kernel_indep/hitting_check_out.txt (for gamma = 1e4
                                     the line with fine=0.01)
Section 7, constants of Lemmas 7.6-7.8, Propositions 7.9 and 7.12, Theorem 7.13 and Corollary H
                                     radial_kernel_indep/constants_check_out.txt (an independent check; the paper
                                     states the corrected constants 0.307, 0.606 and 3.32 of the audit)

Section 9, Table 1
  column "eq."                       solver_II/out_equilibrium_II.txt
  ring (I), point (I)                solver_I/out_table1_I.txt, lines with T=1
  ring (II)                          solver_II/out_table1_ring_II.txt
  point (II)                         solver_II/out_table1_point_II.txt
  ring/gamma^(1/4), point/gamma^(1/2) computed from the (I) values
Section 9, Table 2                   solver_II/out_table2_II.txt, first three blocks (window T/2 <= t <= T + 10 s_T)

Section 9, paragraph "Solvers"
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

Section 9, items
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

Section 10.1 (and 10.3)
  max F, c_rad, 1/(16 pi^(3/2)); the factors 1.36, 1.15, 1.07, 1.04 (ring); the 11-13% excess of the point model;
  the ratios 1.13, ..., 0.905 after Conjecture 10.1:
                                     model/out_model_check.txt
  Section 10.3, "the observed growth of max_t I_1(t) like gamma^(1/2)": item (g).

Section 10.2
  values of max s f(s; y0)/gamma^(1/2) after Conjecture 10.2 (0.048 ... 0.137 for gamma = 100,
  0.047 ... 0.140 for gamma = 1000):  radial_kernel/lemmaF_out.txt
  0.138 and 0.141 for gamma = 1e4, gamma T = 1e2 and 1e4:
                                     radial_kernel/lemmaF_out_1e4_b.txt (de Hoog's method; runs at smaller
                                     gamma T did not finish within their time limit, so this row covers
                                     gamma T >= 100 only)
  0.19014, 0.19799, 0.19846, 0.19946 (region x > 2(mu+1)) and the bound 0.1962 for sqrt(y) p_1, after
  Proposition 10.3:                  radial_kernel/besq_density_sup_out.txt
  maxima 1.32-1.55 and 4.0-4.5 after Lemma 10.4:
                                     radial_kernel/transit_green_out.txt
