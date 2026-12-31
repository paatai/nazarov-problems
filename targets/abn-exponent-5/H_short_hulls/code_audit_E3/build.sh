#!/bin/bash
# Curated by Paata Ivanisvili
cd "$(dirname "$0")"; run(){ nice -n 10 ./clos b $2 2e-4 $3 $4 $3 .9995 .45 > T_$1.txt 2> L_$1.txt && nice -n 10 ./clos v T_$1.txt > V_$1.txt 2>&1; }
(run 87_110 .790909090 1.03 .004; run 61_140 .435714285 1.03 .004)&
(run 91_105 .866666666 1.02 .003; run 68_135 .503703703 1.03 .004)&
(run 84_115 .730434782 1.03 .004; run 76_125 .607999999 1.03 .004)&
(run 81_120 .674999999 1.03 .004; run 72_130 .553846153 1.03 .004)&
wait; echo done > BUILD_DONE
