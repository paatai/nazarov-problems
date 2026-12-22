cd /agent/repos/nazarov-problems/paper/cantor-sums/code_audit1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 python3 my_return_set.py Q1 paper > /tmp/cs_q1.txt 2>&1
nice -n 10 python3 my_return_set.py Q0 dyadic > /tmp/cs_q0d.txt 2>&1
nice -n 10 python3 my_return_set.py Q1 dyadic > /tmp/cs_q1d.txt 2>&1
nice -n 10 python3 orbit_test.py /tmp/cs_Q0_paper.pkl /tmp/cs_Q1_paper.pkl > /tmp/cs_orbit.txt 2>&1
echo done > /tmp/cs_all_done
