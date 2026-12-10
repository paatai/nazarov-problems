#!/usr/bin/env bash
# Paper audit 1 (version 4): four pdflatex passes of main.tex in a fresh /tmp directory, then log and PDF checks.
set -u
SRC=/workspace/paper/reflectionless-products
B=$(mktemp -d /tmp/audit1_v4_build_XXXXXX)
cp "$SRC/main.tex" "$B/"
cd "$B" || exit 1
echo "builddir: $B"
md5sum main.tex
for i in 1 2 3 4; do
  taskset -c 1 pdflatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.out" 2>&1
  echo "pass $i: rc=$?"
done
echo "--- log checks (final pass)"
echo "errors (lines starting with '!'): $(grep -c '^!' main.log)"
echo "LaTeX/Package/Class warnings: $(grep -c -E 'Warning' main.log)"
grep -n -E 'Warning' main.log | head -20
echo "undefined: $(grep -c -i 'undefined' main.log)"
echo "overfull: $(grep -c 'Overfull' main.log)  underfull: $(grep -c 'Underfull' main.log)"
echo "?? in log: $(grep -c '??' main.log)"
pdfinfo main.pdf | grep -E 'Pages|Title|Author|Creator|Producer'
pdftotext -layout main.pdf main.txt
echo "?? in PDF text: $(grep -c '??' main.txt)"
echo "md5 of built PDF: $(md5sum < main.pdf | cut -c1-32) (working-tree PDF: $(md5sum < "$SRC/main.pdf" | cut -c1-32))"
pdftotext -layout "$SRC/main.pdf" wt.txt
if cmp -s main.txt wt.txt; then echo "PDF text of fresh build IDENTICAL to working-tree PDF text"; else echo "PDF text DIFFERS from working-tree PDF"; diff main.txt wt.txt | head -20; fi
echo "pages of working-tree PDF: $(pdfinfo "$SRC/main.pdf" | grep Pages)"
echo "DONE"
