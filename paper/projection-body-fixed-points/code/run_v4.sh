#!/bin/sh
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
: > hf_verify_output.txt
for c in cert_P5_free_homog cert_P5_orbit cert_P6_orbit cert_P7_orbit cert_P8_orbit cert_P9_orbit; do
  s=$(date +%s.%N); timeout 900 python3 hf_verify.py $c.json >> hf_verify_output.txt 2>&1; rc=$?; e=$(date +%s.%N)
  echo "TIMING $c rc=$rc $(python3 -c "print(round($e-$s,2))") s" >> timings.txt
done
s=$(date +%s.%N); timeout 900 python3 hf_uniform.py 10 > hf_uniform_output.txt 2>&1; rc=$?; e=$(date +%s.%N)
echo "TIMING hf_uniform rc=$rc $(python3 -c "print(round($e-$s,2))") s" >> timings.txt
s=$(date +%s.%N); timeout 900 python3 writer_checks_v4.py > writer_checks_v4_output.txt 2>&1; rc=$?; e=$(date +%s.%N)
echo "TIMING writer_checks_v4 rc=$rc $(python3 -c "print(round($e-$s,2))") s" >> timings.txt
echo DONE >> timings.txt
