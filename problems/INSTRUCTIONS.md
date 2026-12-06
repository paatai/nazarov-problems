# Instructions for writing problem PDFs

Repository root `/workspace`. **No git write commands.** Write only the folders `problems/<id>-<slug>/` assigned to you.
Never write company names (technology companies, AI labs, their products or email domains). No author line other than
"Nazarov problem collection".

For each assigned entry of `problems.yaml` (fields: id, slug, title, area, catalog_ids, source, literature_status, our_status,
openness_file):
1. Create `problems/<id>-<slug>/problem.tex` from `problems/template.tex` (keep its preamble; add packages only if needed and available
   in a standard TeX Live install: amsmath, amssymb, amsthm, hyperref, xcolor, geometry, enumitem, mathtools are fine).
2. Content (all mandatory):
   - Title `<id>. <short title>`; header lines: Area; Source (full citation of the paper(s) with arXiv id/DOI and the exact location:
     section / remark / question number / page) — for grouped twins list all sources; Literature status (exactly the yaml value);
     Our progress (exactly the yaml `our_status` value, e.g. "No progress yet.").
   - Section "Statement": (a) the VERBATIM statement copied from `catalog/papers/<Pid>.md` (the "Verbatim" quote; convert to valid
     LaTeX; keep the author's wording; if the quote uses private macros, expand them), inside a quote environment, with the citation;
     (b) a precise restatement with all notation defined (from the catalog "Restatement", improved if needed).
   - Section "Previous results": from the openness block (file `openness_file`, heading containing the catalog ids) and the catalog
     entry — what is known with citations (authors, title, journal/arXiv, year) and EXACT exponents/constants; for PARTIALLY SOLVED say
     precisely what remains; for UNCLEAR say what is claimed and by whom and why it is not counted as solved; include "most recent
     confirmation of openness" when available.
   - Section "Our progress": exactly the label from yaml; if a target folder exists for this problem (see `targets/*/NOTE.md`), the
     coordinator will fill this section later — write the label and one sentence only.
   - Bibliography (`thebibliography`) with every cited work.
3. Compile: `cd problems/<id>-<slug> && latexmk -pdf -interaction=nonstopmode -halt-on-error problem.tex` must succeed; then
   `latexmk -c`. Keep `problem.pdf`. Fix all errors (common pitfalls: unescaped `&`, `%`, `#`, `_` in text; `\(`/`\)` balance; unicode
   characters — replace by LaTeX commands, e.g. `\"o`, `--`, `\ldots`; do not use `\R` unless defined — the template defines
   `\R,\C,\Z,\N,\E,\P`).
4. Accuracy over length: 1–3 pages per problem. Do not invent results; everything must come from the catalog/openness files or sources
   you verify.

Final reply: list of ids done, any that failed to compile (with reason), any factual doubts noticed.

## Repository hygiene
Do not save third-party paper sources (arXiv TeX/PDF downloads) inside the repository except under data/src/ or data/pdf/ (git-ignored); put them in /tmp. Keep data files small (< 1 MB each); do not save large .npy/.npz arrays.
