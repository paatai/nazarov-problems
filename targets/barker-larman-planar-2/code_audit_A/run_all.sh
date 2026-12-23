# Curated by Paata Ivanisvili
# Hostile audit A, N116: final tables of the stage experiments (one process at a time).  Run with: bash run_all.sh
# Compile first: mkdir -p /tmp/auditA; g++ -O2 -std=gnu++17 -fext-numeric-literals -o /tmp/auditA/d1 d1_stages.cpp -lquadmath
cd "$(dirname "$0")"; X=/tmp/auditA; export PANELS=100 NODES=32
B="nice -n 10 $X/d1"
{ echo "Curated by Paata Ivanisvili"; for a in "0.15 1 0.05" "0.15 -1 0.04" "0.12 1 0.03" "0.12 -1 0.03"; do $B $a 3 6 0.4 1 1 1 1 1 1 1; echo; done; } > d1_single.txt
{ echo "Curated by Paata Ivanisvili"; for a in "0.12 1 0.03" "0.12 -1 0.03" "0.1 1 0.02" "0.1 -1 0.02"; do $B $a 5 10 0.2 1 1 1 1; echo; done; } > d1_paper_parameters.txt
{ echo "Curated by Paata Ivanisvili"; $B 0.17 1 0.08 3 6 0.4 2 1 1 1; echo; $B 0.17 -1 0.08 3 6 0.4 1 1 1 1; echo; $B 0.2 1 0.15 3 6 0.4 5 1; echo; $B 0.2 -1 0.1 3 6 0.4 2 1 1; echo; $B 0.25 -1 0.2 3 6 0.4 4 1; echo; echo "smallness condition violated on purpose:"; $B 0.2 -1 0.05 3 6 0.4 1 1 1; } > d1_multi.txt
{ echo "Curated by Paata Ivanisvili"; for a in "6 1 0.12 1" "6 1 0.12 -1" "8 1 0.12 1" "8 1 0.12 -1" "8 3 0.1 1" "8 3 0.12 -1" "10 1 0.1 -1" "40 1 0.1 1" "40 1 0.1 -1" "20 9 0.1 1" "20 9 0.1 -1"; do set -- $a; DISC_N=$1 DISC_P=$2 $B $3 $4 0.03 3 6 0.4 1 1 1 1 1; echo; done; } > d1_other_discs.txt
rm -f d1_long.txt; date > $X/run_all.done
