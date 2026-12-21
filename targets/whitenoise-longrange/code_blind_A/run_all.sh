#!/usr/bin/env bash
# Runs the three simulations of section 13 of blind_reconstruction_A.md on at most 2 cores at nice -n 10.
# Usage: bash run_all.sh [output_dir]   (default /tmp/wlrA_sim)
set -euo pipefail
OUT=${1:-/tmp/wlrA_sim}
mkdir -p "$OUT"
HERE=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
RUN="taskset -c 0,1 nice -n 10 python3 $HERE/sim_component_variance.py --N 2048 --samples 200 --levels 0 0.5 1.0"

# beta = 1.25: typical wavelength ~ 15 units, grid spacing 1, torus side 2048
$RUN --beta 1.25 --h 1.0 --sides 32 64 128 256 512 --seed 11 --out "$OUT/beta1.25.json" > "$OUT/beta1.25.log" 2>&1 &
# beta = 1.75: typical wavelength ~ 6.5 units, grid spacing 0.5, torus side 1024
$RUN --beta 1.75 --h 0.5 --sides 16 32 64 128 256 --seed 12 --out "$OUT/beta1.75.json" > "$OUT/beta1.75.log" 2>&1 &
wait
# beta = 3 (integrable kernel, short-range control): typical wavelength ~ 5 units
$RUN --beta 3.0 --h 0.5 --sides 16 32 64 128 256 --seed 13 --out "$OUT/beta3.0.json" > "$OUT/beta3.0.log" 2>&1
echo "all done"
