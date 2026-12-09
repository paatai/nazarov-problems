#!/bin/bash
# independent exact checks (hostile audit); single-threaded, nice 10
cd /workspace/targets/cantor-sums-measure/code_hostile_A
C=../code_A
export OMP_NUM_THREADS=1
{
echo "# indep_verify.py runs $(date -u)"
nice -n 10 python3 indep_verify.py $C/cert_02826_03755.json --radius
nice -n 10 python3 indep_verify.py $C/cert_0283_0375.json --radius
nice -n 10 python3 indep_verify.py $C/cert_02826_03755_m6.json --radius
nice -n 10 python3 indep_verify.py $C/cert_02826_03755_m6.json --box 1/10000000
echo "# pointwise checks of the m6 family at the 4 box corners and 3 interior points"
for P in "2825999/10000000 3754999/10000000" "2825999/10000000 3755001/10000000" "2826001/10000000 3754999/10000000" "2826001/10000000 3755001/10000000" "28260007/100000000 37549993/100000000" "28259996/100000000 37550008/100000000" "282600031/1000000000 375499917/1000000000"; do
  nice -n 10 python3 indep_verify.py $C/cert_02826_03755_m6.json --point $P
done
echo "# pointwise checks just outside the box (+-3e-7, where box bounds fail) and at +-1e-6 (float probe fails)"
for P in "2826003/10000000 3755003/10000000" "2825997/10000000 3754997/10000000" "2826010/10000000 3755010/10000000" "2825990/10000000 3755010/10000000"; do
  nice -n 10 python3 indep_verify.py $C/cert_02826_03755_m6.json --point $P
done
echo DONE
} > indep_verify.out 2>&1
