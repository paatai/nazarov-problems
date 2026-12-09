#!/bin/bash
# Paper audit 1: rerun the scripts of code/ in a scratch copy under /tmp and compare with the stored outputs.
# Skipped: harmonic_search.py (long local searches) and weighted_injectivity.py (long; not rerun by the writer either).
# Usage: bash rerun_all.sh > rerun_all.txt 2>&1
SRC=/workspace/paper/central-section-perimeters/code
W=/tmp/audit1-rerun
rm -rf "$W"; mkdir -p "$W/code" "$W/out"; cp "$SRC"/* "$W/code/"
cd "$W/code" || exit 1
cmpres() { if cmp -s "$1" "$2"; then echo IDENTICAL; else echo "DIFFERENT ($(diff "$1" "$2" | grep -c '^[<>]') differing lines)"; fi; }
run() {  # run <stored output name> <script> [args...]
  out=$1; shift
  start=$(date +%s); timeout 3600 python3 "$@" > "$W/out/$out" 2>&1; ec=$?; end=$(date +%s)
  echo "$* : exit=$ec time=$((end-start))s vs stored $out: $(cmpres "$W/out/$out" "$SRC/$out")"
}
python3 --version; python3 -c "import numpy, scipy, sympy, mpmath; print('numpy', numpy.__version__, 'scipy', scipy.__version__, 'sympy', sympy.__version__, 'mpmath', mpmath.__version__)"
run writer_constants_check.txt writer_constants_check.py
run r1_multipliers_out.txt r1_multipliers.py
run r1_quadrature_check_out.txt r1_quadrature_check.py
run lemmaX_check.txt lemmaX_check.py
run h1_multipliers_constants.txt h1_multipliers_constants.py
run estimate_check.txt estimate_check.py
run stability_check.txt stability_check.py
run h2_theoremA_check.txt h2_theoremA_check.py
run r2_check_out.txt r2_check.py
run revolution_check.txt revolution_check.py
run r4_check_out.txt r4_check.py
run h3_fold_independent.txt h3_fold_independent.py
run h3b_fold_near_equator.txt h3b_fold_near_equator.py
run r5_constants_out.txt r5_constants.py
cp "$SRC/r5_profile_z0_0.5_eta_0.01.txt" "$W/stored_profile.txt"; rm -f r5_profile_z0_0.5_eta_0.01.txt
run r5_construct_out.txt r5_construct.py
echo "r5 profile written by r5_construct.py vs stored profile: $(cmpres r5_profile_z0_0.5_eta_0.01.txt "$W/stored_profile.txt")"
# revolution_branches.py: the seven runs listed in its stored output
: > "$W/out/revolution_branches.txt"
start=$(date +%s)
for args in "0.5 0.05 400" "0.5 0.05 1600" "0.3 0.01 1600" "0.5 0.01 1600" "0.8 0.01 1600" "0.5 0.002 1600" "0.5 0.1 1600"; do
  echo "== z_star len_minus N = $args" >> "$W/out/revolution_branches.txt"
  if [ "$args" = "0.5 0.05 1600" ]; then
    python3 revolution_branches.py $args "$W/fold.npz" >> "$W/out/revolution_branches.txt" 2>&1
  else
    python3 revolution_branches.py $args >> "$W/out/revolution_branches.txt" 2>&1
  fi
done
end=$(date +%s)
echo "revolution_branches.py (7 runs): time=$((end-start))s vs stored revolution_branches.txt: $(cmpres "$W/out/revolution_branches.txt" "$SRC/revolution_branches.txt")"
# fold_3d_check.py on the saved 0.5 0.05 1600 profile, M = 400000 and 1600000, with the stored header lines
start=$(date +%s)
{ echo "# profile: revolution_branches.py 0.5 0.05 1600; polygonal lengths with M points per circle (corner chords give O(1/M) error)"
  echo "== M=400000"; python3 fold_3d_check.py "$W/fold.npz" 400000
  echo "== M=1600000"; python3 fold_3d_check.py "$W/fold.npz" 1600000; } > "$W/out/fold_3d_check.txt" 2>&1
end=$(date +%s)
echo "fold_3d_check.py (2 runs): time=$((end-start))s vs stored fold_3d_check.txt: $(cmpres "$W/out/fold_3d_check.txt" "$SRC/fold_3d_check.txt")"
echo "--- diffs of non-identical outputs ---"
for f in "$W"/out/*; do b=$(basename "$f"); if ! cmp -s "$f" "$SRC/$b"; then echo "### $b"; diff "$SRC/$b" "$f" | head -20; fi; done
echo done
