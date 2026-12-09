#!/bin/bash
# Reruns every v2 script of code/ in this scratch copy; outputs go to *.rerun, stderr to *.err
set -u
cd "$(dirname "$0")"
start=$(date +%s)
cd radial_kernel
( time python3 rim_kernel.py > rim_kernel_output.txt.rerun 2> rim_kernel.err ) 2> rim_kernel.time
( time python3 transit_green.py > transit_green_out.txt.rerun 2> transit_green.err ) 2> transit_green.time
( time python3 besq_density_sup.py > besq_density_sup_out.txt.rerun 2> besq_density_sup.err ) 2> besq.time
cd ../radial_kernel_indep
( time python3 constants_check.py > constants_check_out.txt.rerun 2> constants_check.err ) 2> constants.time
( time python3 kernel_check.py > kernel_check_out.txt.rerun 2> kernel_check.err ) 2> kernel.time
( time python3 hitting_check.py > hitting_check_out.txt.rerun 2> hitting_check.err ) 2> hitting.time
( time python3 prop_a_check.py > prop_a_check_out.txt.rerun 2> prop_a_check.err ) 2> propa.time
( time python3 e2e_check.py > e2e_check_out.txt.rerun 2> e2e_check.err ) 2> e2e.time
cd ../radial_kernel
( time (python3 lemmaF_check.py 100 30 0.005 0.01 0.02 0.05 0.2 1.0; python3 lemmaF_check.py 1000 30 0.0005 0.001 0.002 0.005 0.05 1.0; echo DONE) > lemmaF_out.txt.rerun 2> lemmaF.err ) 2> lemmaF.time
( time (METHOD=dehoog NPTS=9 python3 lemmaF_check.py 10000 40 0.01 1.0; echo DONE) > lemmaF_out_1e4_b.txt.rerun 2> lemmaF_1e4.err ) 2> lemmaF_1e4.time
cd ../model
( time python3 model_check.py > out_model_check.txt.rerun 2> model_check.err ) 2> model.time
cd ../solver_II
( time python3 run_equilibrium_II.py > out_equilibrium_II.txt.rerun 2> eq.err ) 2> eq.time
( time python3 run_discrete_equilibrium_II.py > out_discrete_equilibrium_II.txt.rerun 2> deq.err ) 2> deq.time
echo "ALL V2 DONE in $(( $(date +%s) - start )) s"
