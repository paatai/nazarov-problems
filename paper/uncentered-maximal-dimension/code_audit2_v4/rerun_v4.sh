#!/bin/bash
# Audit 2 (version 4): rerun the seven fourth-pass scripts one after another, one thread, in a fresh /tmp directory,
# and record exit code, wall time and the diff against the stored outputs in code/.
set -u
SRC=/workspace/paper/uncentered-maximal-dimension/code
W=${1:?work dir}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "$W"
for pair in "check_scalar_steps.py:check_scalar_steps.txt" "check_D2_1d.py:check_D2_1d_out.txt" "check_r4_slab.py:check_r4_slab.txt" \
            "check_chain_1d.py:check_chain_1d.txt" "lemma_D3_markov.py:lemma_D3_markov_out.txt" "chain_2d.py:chain_2d_out.txt" \
            "cube_coverage.py:cube_coverage_out.txt"; do
  s=${pair%%:*}; o=${pair##*:}
  t0=$(date +%s%N)
  nice -n 10 timeout 300 python3 "$s" > "out_$s.txt" 2> "err_$s.txt"; ec=$?
  t1=$(date +%s%N)
  echo "== $s exit=$ec wall=$(( (t1 - t0) / 1000000 )) ms stderr_bytes=$(stat -c %s err_$s.txt) md5=$(md5sum < out_$s.txt | cut -c1-32) stored_md5=$(md5sum < $SRC/$o | cut -c1-32)"
  diff "out_$s.txt" "$SRC/$o" > "diff_$s.txt"; echo "   diff lines: $(wc -l < diff_$s.txt)"
done
