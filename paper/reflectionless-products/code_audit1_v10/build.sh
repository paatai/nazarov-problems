#!/bin/bash
# Four pdflatex passes of main.tex in a fresh /tmp directory, with a fixed SOURCE_DATE_EPOCH.
set -u
SRC=/workspace/paper/reflectionless-products
D=/tmp/refl_v10_audit1_build_$(date +%s)
mkdir -p "$D"
cp "$SRC/main.tex" "$D/"
cd "$D"
echo "build dir: $D"
md5sum main.tex
for i in 1 2 3 4; do
  SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.out" 2>&1
  echo "pass $i exit $?"
done
echo "errors (lines starting with '!'):"; grep -c '^!' main.log
echo "warnings:"; grep -ci 'warning' main.log
grep -i 'warning' main.log | head -20
echo "overfull/underfull:"; grep -ci 'overfull\|underfull' main.log
echo "undefined refs:"; grep -ci 'undefined' main.log
echo "multiply defined:"; grep -ci 'multiply' main.log
pdftotext main.pdf main.txt
echo "'??' in text:"; grep -c '??' main.txt
pdfinfo main.pdf | grep -E 'Pages|Author|Title|Creator|Producer'
md5sum main.pdf "$SRC/main.pdf"
echo BUILD_DONE
