#!/usr/bin/env bash
# Paper audit 2, confirmation round for version 2, revision 1 (N053): identifiers, clean build of
# main.tex in a scratch copy under /tmp, comparison with the working-tree main.pdf, formalities,
# and presence of the key phrases of the required fixes (R1-R4 of this audit, F7 of audit 1).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
P="$HERE/.."
B=/tmp/n053_audit2_v2r1_build
OUT="$HERE/confirm_v2r1.txt"
rm -rf "$B" && mkdir -p "$B" && cp "$P/main.tex" "$B/"
{
  echo "--- identifiers"
  echo "main.tex (working tree) md5:  $(md5sum < "$P/main.tex" | cut -d' ' -f1)   expected a00ba68e432a8d7efa58491dc889ed3f"
  echo "main.tex at 98a16640 md5:      $(git -C "$P" show 98a16640:paper/ad-regular-zbar-kernel/main.tex | md5sum | cut -d' ' -f1)"
  echo "main.pdf (working tree) md5:  $(md5sum < "$P/main.pdf" | cut -d' ' -f1)   expected 1efab8b75216524b6c07f6cf21518222"
  echo "--- build in $B"
  cd "$B"
  i=0
  while :; do
    i=$((i+1))
    nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.log" 2>&1
    echo "pdflatex pass $i exit $?"
    if [ "$i" -ge 3 ] && ! grep -q "Rerun to get" main.log; then break; fi
    if [ "$i" -ge 6 ]; then echo "still requesting reruns after 6 passes"; break; fi
  done
  echo "errors (lines starting with '!'): $(grep -c '^!' main.log)"
  echo "LaTeX/package warnings: $(grep -c -E '(LaTeX|Package [A-Za-z]+) Warning' main.log)"
  echo "undefined references/citations: $(grep -c -E "(Reference|Citation) .* undefined" main.log)"
  echo "rerun requests in final log: $(grep -c "Rerun to get" main.log)"
  echo "overfull boxes:"; grep -E "^Overfull" main.log || echo "  none"
  echo "underfull boxes:"; grep -E "^Underfull" main.log || echo "  none"
  echo "page shipped out after the underfull vbox: $(awk '/^Underfull/{found=1} found && match($0,/\[[0-9]+/){print substr($0,RSTART+1,RLENGTH-1); exit}' main.log)"
  pdfinfo main.pdf | grep -E "^(Title|Author|Creator|Producer|Pages):"
  pdftotext -layout main.pdf scratch.txt; pdftotext -layout "$P/main.pdf" wt.txt
  if diff -q scratch.txt wt.txt > /dev/null; then echo "extracted text identical to working-tree main.pdf"; else echo "extracted text DIFFERS from working-tree main.pdf"; fi
  echo "unresolved '??' or '[?]' in PDF text: $(grep -c -E '\?\?|\[\?\]' scratch.txt)"
  echo "--- formalities"
  grep -n '\\author' "$P/main.tex"
  grep -n -o 'pdfauthor={[^}]*}' "$P/main.tex"
  grep -n -A1 'subsection\*{Acknowledgments}' "$P/main.tex"
  pdftotext main.pdf - | tr -s ' \n' '  ' > flat.txt
  echo "PDF text: 'Curated by Paata Ivanisvili' occurrences (title page and running heads): $(grep -o 'Curated by Paata Ivanisvili' flat.txt | wc -l)"
  echo "PDF text: prescribed acknowledgment present: $(grep -c -F 'This work was done with Grok Bot and Cursor agents.' flat.txt)"
  echo "company/product/contact names in main.tex (excluding the prescribed acknowledgment line):"
  grep -n -i -E "openai|anthropic|google|deepmind|x\.ai|\bxai\b|cursor|grok|microsoft|chatgpt|claude|gemini|\bgpt|\bllm\b|language model|@|https?:|www\.|\\\\thanks|\\\\address|\\\\email|\\\\urladdr" "$P/main.tex" | grep -v "This work was done with Grok Bot and Cursor agents." || echo "  none"
  echo "company/product names in PDF text outside the acknowledgment sentence:"
  hits=$(sed 's/This work was done with Grok Bot and Cursor agents\.//' flat.txt | grep -o -i -E "openai|anthropic|google|deepmind|x\.ai|\bxai\b|cursor|grok|microsoft|chatgpt|claude|gemini|\bgpt|\bllm\b" | sort | uniq -c)
  echo "${hits:-  none}"
  echo "--- key phrases of the required fixes in main.tex (count of lines containing each)"
  while IFS='|' read -r tag phrase; do
    [ -z "$tag" ] && continue
    echo "$tag: $(grep -c -F -- "$phrase" "$P/main.tex")  [$phrase]"
  done <<'EOF'
R1a|provided in the latter case that no Moran set given by a limit of shifts of the sequence of patterns lies in a line
R1b|For the whole span we obtain them for uniformly separated Moran sets whose sequence of patterns has a periodic sequence in its orbit closure
R2a|Their proofs apply to every admissible twisted kernel (Section~\ref{sec:moran}); since every kernel in $\cK$ is odd, they give the conclusions for every $k\in\cK\setminus\{0\}$ when all linear parts $L^a_j$ are $\pm\mathrm{id}$
R2b|and the problem concerns patterns with other linear parts.
R3a|since Wang \cite{Wan97} extended Schief's theorem \cite{Sch94} to graph-directed sets
R3b|So Theorem~\ref{thm:G} holds under the graph-directed open set condition.
R3c|\bibitem{Wan97} J. Wang, \emph{The open set conditions for graph directed self-similar sets}, Random Comput. Dynam. \textbf{5} (1997), no.~4, 283--305.
R4a|\emph{Full independent reconstruction and audit:} the unboundedness of $T_K$ in Theorem~\ref{thm:E}
R4b|the pure unrectifiability in Theorem~\ref{thm:E} rests on Lemma~\ref{lem:touchpu}, see the next item, and its divergence almost everywhere is covered by the last item
R4c|the divergence almost everywhere in Theorem~\ref{thm:A} for infinite $G$ (Section~\ref{subsec:everyG}) and in Theorem~\ref{thm:E} (through Lemma~\ref{lem:morandich})
R4d|the proof for Theorem~\ref{thm:E} combines the transport argument of Lemma~\ref{lem:morandich}, which the blind reconstruction gave under the assumption of boundedness but which does not use it, with the reconstructed proof that $B<\infty$
F7a|conditioning on the vertex at time $0$, which replaces $\hat\PP_{\hat\zeta}$, multiplies probabilities by at most $1/\min_v\pi_v$
F7b|$S_0$ in Lemma~\ref{lem:touchlivsic}(d) is chosen with $\eps(S_0)<\min_v\pi_v/2$
EOF
} > "$OUT" 2>&1
cat "$OUT"
