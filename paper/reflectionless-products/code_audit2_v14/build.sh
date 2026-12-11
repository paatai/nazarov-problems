#!/bin/bash
cd /tmp/refl_v14_audit2_2464975_1797000155
for i in 1 2 3 4; do SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex > pass$i.out 2>&1; echo "pass $i exit $?" >> passes.txt; done
md5sum main.pdf >> passes.txt
echo DONE >> passes.txt
