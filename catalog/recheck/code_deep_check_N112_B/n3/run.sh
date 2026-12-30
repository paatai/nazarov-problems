# Curated by Paata Ivanisvili
# start with: bash run.sh
# complete check from scratch: compile, both verifiers on every certificate, region.  Results of earlier runs are ignored.
cd "$(dirname "$0")" || exit 1
rm -f cache_v4.txt cache_w4.txt out_v4.txt out_w4.txt
g++ -O2 -march=native -std=c++17 -frounding-math -ffp-contract=off -o v4fast v4.cpp || exit 1
g++ -O2 -march=native -std=c++17 -ffp-contract=off -o w4 w4.cpp || exit 1
python3 verall.py certificates.txt v4 100000
python3 cover3.py certificates.txt out_v4.txt | tee out_cover.txt
python3 verall.py certificates.txt w4 100000
python3 cover3.py certificates.txt out_w4.txt > out_cover_w4.txt && cmp out_cover.txt out_cover_w4.txt && echo "both verifiers accept the list, same region"
python3 controls.py v4; python3 controls.py w4
