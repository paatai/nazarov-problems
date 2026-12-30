# Curated by Paata Ivanisvili
# usage: bash run_check4.sh   (one core; reproduces all check4_*_output.txt; up to rounding and the order of the runs)
g++ -O2 -march=native -o /tmp/check4b check4_coercivity.cpp -lquadmath || exit 1
R="nice -n 10 /tmp/check4b"
H="Curated by Paata Ivanisvili"
O=check4_coercivity_output.txt; echo "$H" > $O
for args in "line 1 1 80 0.3 18 400" "line 2 1 80 0.3 24 600" "line 2 1 160 0.3 12 600" "line 3 1 100 0.3 18 600" \
            "circle 2 1 60 0.4 18 400" "circle 3 1 60 0.4 24 600" "circle 4 1 60 0.4 18 600" \
            "circle 2 2 60 0.4 18 400" "circle 3 2 60 0.4 18 600" "circle 3 3 72 0.4 12 600"; do $R $args >> $O 2>&1; done
# circle, small amplitude (scaling regime)
O=check4_circle_small_output.txt; echo "$H" > $O
for args in "circle 3 1 70 0.1 12 400" "circle 2 2 70 0.1 12 400" "circle 3 2 70 0.1 12 400" "circle 3 3 72 0.1 8 400"; do $R $args >> $O 2>&1; done
# line, m=2: long search at length 80, then 2 and 3 copies of the best profile, then stretched profiles (continuum limit)
O=check4_line_m2_L80_output.txt; echo "$H" > $O
$R line 2 1 80 0.3 60 1500 /tmp/best_80.txt >> $O 2>&1
O=check4_line_m2_copies_output.txt; echo "$H" > $O
$R line 2 1 80 0.3 6 800 /tmp/best_160.txt /tmp/best_80.txt 2 1 >> $O 2>&1
$R line 2 1 80 0.3 4 800 /tmp/best_240.txt /tmp/best_80.txt 3 1 >> $O 2>&1
O=check4_line_m2_stretched_output.txt; echo "$H" > $O
python3 stretch_profile.py /tmp/best_80.txt /tmp/st_200.txt && $R line 2 1 80 0.3 3 500 /tmp/best_200.txt /tmp/st_200.txt 1 1 >> $O 2>&1
python3 stretch_profile.py /tmp/best_200.txt /tmp/st_400.txt && $R line 2 1 80 0.3 1 400 /tmp/best_400.txt /tmp/st_400.txt 1 1 >> $O 2>&1
