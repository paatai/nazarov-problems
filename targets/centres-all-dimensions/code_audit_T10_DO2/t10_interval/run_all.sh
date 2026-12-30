# Curated by Paata Ivanisvili
# run with: bash run_all.sh
# python3 make_tables.py; g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -fno-fast-math -msse2 -mfpmath=sse -pthread -o own_t10 own_t10.cpp
echo "Curated by Paata Ivanisvili"
echo "# own_t10: arguments T1 T2 number of t-intervals threads"
for a in "0 0.02 1" "0.02 0.05 1" "0.05 0.1 2" "0.1 0.2 3" "0.2 0.4 4" "0.4 0.7 5" "0.7 0.9 4" "0.9 0.99 3"; do s=$(date +%s); ./own_t10 $a 8; echo "   ($(( $(date +%s)-s )) s)"; done
echo done
