# Curated by Paata Ivanisvili
( for s in 0 1 2 3 4 5; do echo "250 1.6 1.6 $s 40"; done; for s in 0 1 2; do echo "200 2.4 0.6 $s 40"; done ) | xargs -P 7 -L 1 bash -c 'python3 search.py $0 $1 $2 $3 $4 > search_n$0_$1_$2_s$3.txt 2>&1'
echo done > search2_done.txt
