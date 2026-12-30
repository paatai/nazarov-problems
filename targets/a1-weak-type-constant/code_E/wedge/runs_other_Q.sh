#!/bin/bash
# Curated by Paata Ivanisvili
# wedge certificates for several Q; 1.2000000001 > 6/5 (C(Q) does not decrease in Q)
cd /tmp/w/w4
go(){ Q=$1; CF=$2; a=$3; hc=$4; dt=$5; tag=$6; B=$7; C0=$(python3 -c "print(round($CF*256)/256)"); c=$(python3 -c "print(round($CF*256)/256+$8)"); G=$(python3 mesh2.py $a $hc $C0 $c $B)
 DP=0.015625 DT=$dt ./solve4d $Q q_$tag.bin $c $(python3 -c "print($dt/10)") 1.08 300 $G > q_$tag.txt 2>&1; ./verify q_$tag.bin $dt 25 > q_$tag.ver; echo "Q=$Q corner $c: $(tail -2 q_$tag.ver | tr '\n' ' ')" >> q_all.txt; }
go 1.2000000001 2.460523 0.015625 0.0009765625 2.5e-6 1p2 4 0.01171875
go 3 7.503413 0.015625 0.001953125 5e-6 3 11.5 0.046875
go 1.1 2.222095 0.015625 0.0009765625 2.5e-6 1p1 3.6 0.01171875
go 1.05 2.107784 0.015625 0.0009765625 2.5e-6 1p05 3.5 0.01171875
go 4 10.650504 0.015625 0.001953125 5e-6 4 16 0.09375
