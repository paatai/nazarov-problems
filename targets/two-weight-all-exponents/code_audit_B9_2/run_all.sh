# Curated by Paata Ivanisvili
export OMP_NUM_THREADS=1
echo "Curated by Paata Ivanisvili" > out_local_tests.txt; echo "Curated by Paata Ivanisvili" > out_grow.txt
python3 local_tests.py plane 12 1 1,1,0 2,2,0 3,3,0 3,3,2 4,4,0 4,4,4 >> out_local_tests.txt 2>&1
python3 local_tests.py flat 12 1 1,1,0 2,2,0 4,4,0 4,4,2 6,6,0 6,6,6 >> out_local_tests.txt 2>&1
for s in 1 2; do python3 grow.py flat 0 4 12 5 $s >> out_grow.txt 2>&1; python3 grow.py flat 1 4 12 5 $s >> out_grow.txt 2>&1; done
python3 grow.py plane 0 3 5 12 1 >> out_grow.txt 2>&1; echo finished >> out_grow.txt
