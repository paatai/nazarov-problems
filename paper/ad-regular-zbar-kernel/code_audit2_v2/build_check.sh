#!/usr/bin/env bash
# Paper audit 2 (version 2), N053: clean build of main.tex in a scratch copy under /tmp,
# PDF metadata, comparison with the working-tree main.pdf, and the formal checks.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
P="$HERE/.."
B=/tmp/n053_audit2_v2_build
OUT="$HERE/build_check.txt"
rm -rf "$B" && mkdir -p "$B" && cp "$P/main.tex" "$B/"
{
  echo "main.tex md5: $(md5sum < "$P/main.tex" | cut -d' ' -f1)   main.pdf (working tree) md5: $(md5sum < "$P/main.pdf" | cut -d' ' -f1)"
  echo "main.tex at commit 94d66df4 md5: $(git -C "$P" show 94d66df4:paper/ad-regular-zbar-kernel/main.tex | md5sum | cut -d' ' -f1)"
  cd "$B"
  for i in 1 2 3; do nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.log" 2>&1; echo "pdflatex pass $i exit $?"; done
  echo "undefined references/citations: $(grep -c -E "(Reference|Citation) .* undefined" main.log)"
  echo "rerun requests in final log: $(grep -c "Rerun to get" main.log)"
  grep -E "Overfull" main.log
  pdfinfo main.pdf | grep -E "^(Title|Author|Creator|Producer|Pages):"
  pdftotext -layout main.pdf scratch.txt; pdftotext -layout "$P/main.pdf" wt.txt
  if diff -q scratch.txt wt.txt > /dev/null; then echo "extracted text identical to working-tree main.pdf"; else echo "extracted text DIFFERS from working-tree main.pdf"; fi
  echo "--- formalities (main.tex)"
  grep -n '\\author' "$P/main.tex"
  grep -n -o 'pdfauthor={[^}]*}' "$P/main.tex"
  grep -n -A1 'subsection\*{Acknowledgments}' "$P/main.tex"
  echo "running heads with 'Curated by Paata Ivanisvili' in PDF text: $(grep -c 'Curated by Paata Ivanisvili' scratch.txt)"
  echo "company/product/contact names (excluding the prescribed acknowledgment line):"
  grep -n -i -E "openai|anthropic|google|deepmind|x\.ai|\bxai\b|cursor|grok|microsoft|chatgpt|claude|gemini|\bgpt|\bllm\b|language model|@|https?:|www\.|\\\\thanks|\\\\address|\\\\email|\\\\urladdr" "$P/main.tex" | grep -v "This work was done with Grok Bot and Cursor agents." || echo "  none"
} > "$OUT" 2>&1
cat "$OUT"
