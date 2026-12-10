#!/bin/sh
# Hostile audit F: re-run every check (about 2 minutes); the outputs are written next to this file.
# Optional argument "model" also re-runs the exact discrete model (the constructor's copy of the hostile-E script,
# run from /tmp; it only prints).
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
: > hf_verify_output.txt
for c in cert_P5_free_homog cert_P5_free cert_P5_orbit cert_P6_orbit cert_P7_orbit cert_P8_orbit cert_P9_orbit; do
  python3 hf_verify.py ../code_F/$c.json >> hf_verify_output.txt
done
python3 hf_uniform.py 10 > hf_uniform_output.txt
python3 hf_crosscheck.py 11 9 > hf_crosscheck_output.txt
python3 hf_controls.py 5 > hf_controls_output.txt
python3 hf_homog.py > hf_homog_output.txt
python3 hf_remarks.py > hf_remarks_output.txt
if [ "$1" = "model" ]; then
  HERE=$(pwd)
  : > hf_model_runs_output.txt
  for args in "7 3 5 3 2" "9 4 4 3 2" "11 5 3 3 2" "15 6 3 2 2"; do
    echo "=== model_Pn_ext.py $args" >> hf_model_runs_output.txt
    (cd /tmp && python3 "$HERE/../code_F/model_Pn_ext.py" $args) >> hf_model_runs_output.txt 2>&1
  done
fi
grep -h "VERDICT\|ALL PASS\|CHECKS PASS\|FAIL\|CONFIRMED\|accepted" hf_*_output.txt
