#!/usr/bin/env bash
# Compare the rerun outputs rr_*.txt (written by rerun_v3.sh into the /tmp copy of code/) with the
# stored *_output.txt files of code/, ignoring run times.  Usage: bash compare_rerun.sh RERUN_DIR CODE_DIR
set -u
RR=${1:-/tmp/a1v3/code_v3}
CODE=${2:-$(dirname "$0")/../code}
norm() { sed -E 's/[0-9]+\.[0-9]+ ?s\b/T s/g' "$1"; }
echo "rerun directory: $RR"
echo "stored outputs:  $CODE"
echo
cat "$RR/rr_summary.txt"
echo
status=0
for f in verify_F3 verify_all verify_cert_P4 cert_verify_hostile verify_independent writer_checks_v3; do
  if diff -q <(norm "$CODE/${f}_output.txt") <(norm "$RR/rr_${f}.txt") >/dev/null; then
    printf '%-24s identical to the stored output (apart from run times)\n' "$f"
  else
    printf '%-24s DIFFERS from the stored output\n' "$f"; status=1
  fi
done
if diff -q <(norm "$CODE/hv_cert_output.txt") <(norm "$RR/rr_hv_cert.txt") >/dev/null; then
  printf '%-24s identical to the stored output (apart from run times), all 7 certificates\n' "hv_cert"
else
  printf '%-24s DIFFERS from the stored output\n' "hv_cert"; status=1
fi
echo
for f in "$RR"/rr_*.txt; do
  case "$f" in *rr_summary.txt) continue;; esac
  printf '%-40s %s\n' "$(basename "$f")" "$(grep -E 'VERIFIED|PASSED|VERDICT' "$f" | tail -n 1)"
done
echo
[ $status -eq 0 ] && echo "ALL RERUN OUTPUTS AGREE WITH THE STORED OUTPUTS" || echo "SOME OUTPUTS DIFFER"
exit $status
