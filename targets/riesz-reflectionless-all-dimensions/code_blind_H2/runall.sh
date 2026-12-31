# Curated by Paata Ivanisvili
for g in B2 B3; do if [ $g = B2 ]; then ns=8; else ns=4; fi
for f in ${g}_0 ${g}_a ${g}_b ${g}_i; do if [ $f = ${g}_0 ]; then r=3; K=99; else r=1; K=131; fi
./verify2 /cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/blind_inputs/n047_H2_data/$f.txt 0 -100 -0.6875 $ns 0 $ns 1e-7 18 0.0625 99
./verify2 /cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/blind_inputs/n047_H2_data/$f.txt $r -40 -0.6875 $ns 0 $ns 1e-7 18 0.0625 $K
./verify2 /cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/blind_inputs/n047_H2_data/$f.txt 2 -0.75 40 $ns 0 $ns 1e-7 18 0.0625 99
done; done
echo FINISHED
