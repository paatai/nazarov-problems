# Curated by Paata Ivanisvili
# rigorous programs (python-flint needed); about 5 minutes on one core
export OMP_NUM_THREADS=1
for p in "prop22.py" "first_exclusion.py" "floor_all.py" "matrix_verify.py matrix_witnesses.txt" "tilt_facts.py" "harmonic.py 47 474 harmonic_results.csv" "large_n.py" "without_P.py" "appell_check.py" "identities.py"; do
  echo "== $p"; nice -n 10 python3 $p || echo "FAILED: $p"
done
