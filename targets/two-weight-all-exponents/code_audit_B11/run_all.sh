# Curated by Paata Ivanisvili
export OMP_NUM_THREADS=1
echo "Curated by Paata Ivanisvili" > out_line_tests.txt
python3 line_tests.py 5 7 1,1,1 2,3,3 3,6,6 >> out_line_tests.txt 2>&1; echo finished >> out_line_tests.txt
