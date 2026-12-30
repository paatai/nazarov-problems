# Curated by Paata Ivanisvili
for ab in "0.6 0.6" "0.8 0.8" "1.0 1.0" "1.2 1.2"; do for s in 0 1 2 3 4 5; do echo "$ab $s"; done; done | xargs -P 7 -L 1 bash -c 'python3 search.py 150 $0 $1 $2 60 > search_n150_$0_$1_s$2.txt 2>&1'
echo done > search_done.txt
