# Curated by Paata Ivanisvili
# usage: bash run.sh
# complete verification of the case n=4 (about 6 + 4 minutes of CPU time on one core); needs python-flint and g++
cd "$(dirname "$0")"
( echo "Curated by Paata Ivanisvili"; python3 verify_exact.py --text certificates.jsonl ) > out_exact.txt 2>&1
g++ -O2 -std=c++17 -ffp-contract=off -o verify_interval verify_interval.cpp
python3 conv.py certificates.jsonl certificates.txt > /dev/null
( echo "Curated by Paata Ivanisvili"; ./verify_interval certificates.txt ) > out_interval.txt 2>&1
rm -f certificates.txt verify_interval
( echo "Curated by Paata Ivanisvili"; python3 cover.py certificates.jsonl ) > out_cover.txt 2>&1
tail -n 1 out_exact.txt out_interval.txt out_cover.txt
