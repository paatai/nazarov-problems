Code and outputs for the numerical evidence of Section 8 and the heuristic model of Section 9.1 of
"On gamma-uniform L-infinity bounds for a Fokker-Planck flow arising in chemotaxis-enhanced reactions"
by Paata Ivanisvili. Everything here is numerical evidence; no proof in the paper uses it.

Equation: d_t rho = Lap rho - div(rho grad H) in the plane, H the flat-top potential (4.11), r1 = 2^(-1/2).
Data: unit mass at radius ell, ell^2 = 1 + T (gamma - 8)/2 (so that E tau_1 = T), either uniform on the circle
("ring" data, radial) or at the point (ell, 0) ("point" data). s_T = standard deviation of tau_1,
s_T^2 = 32 (ell^4 - 1) / ((gamma - 16) (gamma - 8)^2), about 2 sqrt(2) T gamma^(-1/2).


REQUIREMENTS

python3 (tested with 3.12.3), numpy (2.5.5), scipy (1.18.1), numba (0.68.1).
numba compiles the kernels on first use and caches them in a directory __pycache__/ next to the scripts.
numpy may print RuntimeWarnings about overflow in x/expm1(x) at large x on standard error; they are harmless
(the computed value is the correct limit 0). The output files contain standard output only.


LAYOUT AND PROVENANCE

solver_I/   Solver (I) of Section 8: exact squared-Bessel arrival law outside |x| = 3/2, finite volumes with
            exponentially fitted fluxes and angular Fourier modes inside, BDF2 in time.
            inner_solver.py, extras.py and full_solver.py are unchanged copies of the scripts that produced the
            solver (I) numbers of the paper (they are also in targets/chemotaxis-bound/code_A/ of this repository).
            run_table1_I.py and run_refinement_I.py only call inner_solver.run with the settings of the reported runs.
solver_II/  Solver (II) of Section 8: direct solve of (5.1) on the disk |x| <= ell + 10 + 4 sqrt(T), written from
            scratch, independently of solver (I), during the audit of the result
            (targets/chemotaxis-bound/audit_hostile.md, Section 5). radial_fp.py, point_fp.py and inside_rim.py are
            unchanged copies of that solver; the run_*_II.py drivers only call them with the settings of the
            reported runs (listed at the top of each driver).
model/      model_check.py evaluates the heuristic model of Section 9.1 at finite gamma.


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

The first argument of run_table1_point_II.py and the second argument of run_mesh_study_II.py are numbers of
worker processes; the results do not depend on them.


WHERE THE NUMBERS OF THE PAPER COME FROM

Section 8, Table 1
  column "eq."                       solver_II/out_equilibrium_II.txt
  ring (I), point (I)                solver_I/out_table1_I.txt, lines with T=1
  ring (II)                          solver_II/out_table1_ring_II.txt
  point (II)                         solver_II/out_table1_point_II.txt
  ring/gamma^(1/4), point/gamma^(1/2) computed from the (I) values
Section 8, Table 2                   solver_II/out_table2_II.txt, first three blocks (window T/2 <= t <= T + 10 s_T)

Section 8, paragraph "Solvers"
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

Section 8, items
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

Section 9.1 (and 9.3)
  max F, c_rad, 1/(16 pi^(3/2)); the factors 1.36, 1.15, 1.07, 1.04 (ring); the 11-13% excess of the point model;
  the ratios 1.13, ..., 0.905 after Conjecture 9.1:
                                     model/out_model_check.txt
  Section 9.3, "its maximum grows at least like gamma^(1/2)": item (g).
