#!/usr/bin/env bash
# Rebuild every problems/<id>-<slug>/problem.pdf and the root README.md index.
# Usage: scripts/build.sh            (all problems)
#        scripts/build.sh N007 N012  (only the listed problem ids; index always rebuilt)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
fail=0
for dir in problems/N*-*/; do
  id="$(basename "$dir" | cut -d- -f1)"
  if [ "$#" -gt 0 ] && [[ ! " $* " == *" $id "* ]]; then continue; fi
  [ -f "$dir/problem.tex" ] || continue
  if (cd "$dir" && latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet problem.tex >/dev/null 2>&1); then
    (cd "$dir" && latexmk -c -quiet >/dev/null 2>&1 || true)
  else
    echo "BUILD FAILED: $dir (see $dir/problem.log)"; fail=1
  fi
done
python3 scripts/build_index.py
echo "index rebuilt; failures=$fail"
exit $fail
