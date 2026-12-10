#!/bin/bash
# Rerun the version-3 verifiers of code/ from a fresh copy in /tmp (one thread, 15 minutes each).
# Usage: bash rerun_v3.sh [WORKDIR]   (default /tmp/a1v3/code_v3); never writes into code/.
set -u
SRC="$(cd "$(dirname "$0")/../code" && pwd)"
W="${1:-/tmp/a1v3/code_v3}"
rm -rf "$W" && cp -r "$SRC" "$W" && cd "$W" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() {  # run NAME CMD...
  local name="$1"; shift
  local t0=$(date +%s%N)
  timeout 900 "$@" > "rr_${name}.txt" 2>&1
  local rc=$?
  local t1=$(date +%s%N)
  local ms=$(( (t1 - t0) / 1000000 ))
  printf '%-34s rc=%s  %d.%03d s\n' "$name" "$rc" $((ms / 1000)) $((ms % 1000)) | tee -a rr_summary.txt
}
: > rr_summary.txt
run verify_F3            python3 verify_F3.py
run verify_all           python3 verify_all.py
run verify_cert_P4       python3 verify_cert.py cert_P4.json
run cert_verify_hostile  python3 cert_verify_hostile.py
: > rr_hv_cert.txt
for f in cert_P4.json cert_P4_slice.json cert_P5_slice_u1o10.json cert_P5_slice_u1o4.json \
         cert_P5_slice_u1o2.json cert_P5_slice_u1.json cert_P5_slice_u4o3.json; do
  run "hv_cert_${f%.json}" python3 hv_cert.py "$f"
  cat "rr_hv_cert_${f%.json}.txt" >> rr_hv_cert.txt
done
run verify_independent   python3 verify_independent.py
run writer_checks_v3     python3 writer_checks_v3.py
echo DONE | tee -a rr_summary.txt
