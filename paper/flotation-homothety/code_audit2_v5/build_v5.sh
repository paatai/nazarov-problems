#!/usr/bin/env bash
# Auditor 2, version 5: four pdflatex passes of main.tex in a fresh /tmp directory, then log and PDF checks.
# Optional argument: a directory name (default /tmp/a2v5_build). With EPOCH=1 the writer's date settings are used.
set -u
SRC=/workspace/paper/flotation-homothety
B=${1:-/tmp/a2v5_build}
rm -rf "$B" && mkdir -p "$B" && cp "$SRC/main.tex" "$B/"
cd "$B"
if [ "${EPOCH:-0}" = 1 ]; then export SOURCE_DATE_EPOCH=1796909400 FORCE_SOURCE_DATE=1; echo "SOURCE_DATE_EPOCH=$SOURCE_DATE_EPOCH FORCE_SOURCE_DATE=1"; fi
for i in 1 2 3 4; do
  taskset -c 1 pdflatex -interaction=nonstopmode -halt-on-error main.tex > pass$i.out 2>&1
  echo "pass $i exit $?"
done
echo "errors (lines starting with '!'): $(grep -c '^!' main.log)"
echo "LaTeX/package/class/pdfTeX warnings: $(grep -c -E 'LaTeX Warning|Package [A-Za-z]+ Warning|Class [A-Za-z]+ Warning|pdfTeX warning' main.log)"
echo "undefined references/citations/control sequences: $(grep -c -i 'undefined' main.log)"
echo "overfull: $(grep -c 'Overfull' main.log)  underfull: $(grep -c 'Underfull' main.log)"
echo "rerun requests (Rerun to get / may have changed): $(grep -c -E 'Rerun to get|may have changed' main.log)"
pdftotext main.pdf main.txt
echo "'??' in PDF text: $(grep -c '??' main.txt)"
pdfinfo main.pdf | grep -E '^(Title|Author|Subject|Keywords|Creator|Producer|Pages|CreationDate|ModDate):'
echo "ack sentence in tex: $(grep -c 'This work was done with Grok Bot and Cursor agents\.' main.tex)"
echo "ack sentence in PDF text: $(tr '\n' ' ' < main.txt | grep -o 'This work was done with Grok Bot and Cursor agents\.' | wc -l)"
echo "md5 of fresh build: $(md5sum main.pdf | cut -d' ' -f1); working-tree main.pdf: $(md5sum "$SRC/main.pdf" | cut -d' ' -f1)"
