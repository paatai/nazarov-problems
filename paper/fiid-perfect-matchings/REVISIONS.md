Curated by Paata Ivanisvili

# Revisions: paper/fiid-perfect-matchings

## Version 1.1 (02:41 PT, 22 December 2026): Kun's question has a negative answer for free groups (Nie); the paper stays FINAL

Reason: Z. Nie, *Measurable perfect matchings in Schreier graphs of free groups*, preprint, version 2.0 (13 December 2026), Corollary 2.2. The proof was read line by line by two readers of this project (`catalog/recheck/sweep3_C.md`, Section 1.2; `catalog/recheck/second_reading_N196_Nie.md`). The old sentence is still correct for non-amenable groups in general, but it did not mention free groups.

1. Section 1.5, "Open questions". Old: "is open for non-amenable groups in general. For graphings" New: "is open for non-amenable groups in general. For free groups of finite rank at least~$2$ with the standard generators the answer is negative: Nie \cite[Corollary~2.2]{Nie} (unrefereed preprint) constructs a free ergodic measure preserving action whose graph has no measurable perfect matching. For graphings"
2. Bibliography, new entry [22], before Ornstein–Weiss: "\bibitem{Nie} Z.~Nie, \emph{Measurable perfect matchings in Schreier graphs of free groups}, preprint, version~2.0, 13~December 2026, \href{https://ghoulrabbit.github.io/matchings-rotation-factors/}{\texttt{ghoulrabbit.github.io/matchings-rotation-factors}}." The later references move by one number (32 references, before: 31).
3. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number of a statement changed. The theorems of the paper concern factors of i.i.d. labels and hyperfinite graphings; the new example is an action of a non-amenable group that is not a Bernoulli shift. **The new sentence was not read by the paper auditors.**

md5: `main.tex` 796cec5969692682ec45022036a84868, `main.pdf` b64e8d2b100f5f268e76ca5cf19c059a (21 pages). Version 1: `main.tex` b2b8e44682067c04c76f6407222ac78a, `main.pdf` 4ed9d6685a19f700097ebefcd7071d26. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
