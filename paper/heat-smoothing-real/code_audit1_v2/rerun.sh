#!/usr/bin/env bash
# Paper audit 1 (v2): rerun of four existing scripts of code/ from a fresh /tmp copy.
# One thread, nice 10, per-run time caps. Outputs stay in /tmp; only the comparison summary is kept.
# Usage: bash rerun.sh [workdir]   (default /tmp/a1v2_rerun)
set -u
SRC="$(cd "$(dirname "$0")/../code" && pwd)"
W="${1:-/tmp/a1v2_rerun}"
rm -rf "$W" && mkdir -p "$W" && cp "$SRC"/* "$W"/ && cd "$W" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1

run() {  # run <cap seconds> <outfile> <command...>
  local cap="$1" out="$2"; shift 2
  local t0=$(date +%s.%N)
  timeout "$cap" nice -n 10 "$@" > "$out" 2> "$out.err"
  local rc=$?
  local t1=$(date +%s.%N)
  printf '%-55s exit=%s wall=%ss\n' "$*" "$rc" "$(awk -v a="$t0" -v b="$t1" 'BEGIN{printf "%.1f", b-a}')"
}

strip_t() { sed -E 's/ *\[[0-9.]+ ?s\]//; /^elapsed /d' "$1"; }

run 120 rr_r3r4r5.txt python3 r3_r4_r5_checks.py
diff <(grep -v -e RuntimeWarning -e 'return lhs / rhs' r3_r4_r5_checks.txt | strip_t /dev/stdin) <(strip_t rr_r3r4r5.txt) > /dev/null \
  && echo "  r3_r4_r5_checks.py: identical to r3_r4_r5_checks.txt (apart from the stored warning lines and the elapsed line)" \
  || echo "  r3_r4_r5_checks.py: DIFFERS"

run 120 rr_sym200b_p6.txt python3 hb_sym200b.py 200 6 2,4,8,16,24,32,48,64,80,100 16
diff <(strip_t hb_sym200b_p6.txt) <(strip_t rr_sym200b_p6.txt) > /dev/null \
  && echo "  hb_sym200b.py 200 6: identical to hb_sym200b_p6.txt (timing brackets removed)" \
  || echo "  hb_sym200b.py 200 6: DIFFERS"

run 400 rr_misc_P32_R2_S6.txt python3 hb_check_misc.py P32 R2 S6
diff <(sed -n '1,38p' hb_check_misc_1.txt) <(strip_t rr_misc_P32_R2_S6.txt) > /dev/null \
  && echo "  hb_check_misc.py P32 R2 S6: identical to lines 1-38 of hb_check_misc_1.txt" \
  || echo "  hb_check_misc.py P32 R2 S6: DIFFERS from lines 1-38 of hb_check_misc_1.txt"

run 400 rr_misc_L71_C31.txt python3 hb_check_misc.py L71 C31
diff <(strip_t hb_check_misc_2.txt) <(strip_t rr_misc_L71_C31.txt) > /dev/null \
  && echo "  hb_check_misc.py L71 C31: identical to hb_check_misc_2.txt" \
  || echo "  hb_check_misc.py L71 C31: DIFFERS from hb_check_misc_2.txt"
