# Curated by Paata Ivanisvili
# Builds fixes.diff (a/main.tex -> b/main.tex) from a list of replacements; every old text must occur exactly once.
import difflib, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
src = (here.parent / "main.tex").read_text(encoding="utf-8")

R = [
 # M1: house style, unnumbered subsection
 (r"\section*{Acknowledgments}", r"\subsection*{Acknowledgments}"),
 # M2: c_k and vol_k are not defined
 (r"As in the proof of Lemma~\ref{lem:KR} the expectation of this number is at most" "\n\\[\n\\liminf_{\\epsilon\\to0}\\frac{c_k}{\\epsilon^k}",
  r"Let $c_k$ be the reciprocal of the volume of the unit ball of $\R^k$. As in the proof of Lemma~\ref{lem:KR} the expectation of this number is at most" "\n\\[\n\\liminf_{\\epsilon\\to0}\\frac{c_k}{\\epsilon^k}"),
 (r"the expression is at most $C\vol_k(\sigma^1)\le Cs^k$.", r"the expression is at most $Cs^k$."),
 # M3: earlier work on the fluctuations
 (r"(in dimension $m\ge3$ under an additional hypothesis on the decay of connection probabilities).",
  r"(in dimension $m\ge3$ under an additional hypothesis on the decay of connection probabilities). Beliaev, McAuley and Muirhead \cite[Theorem~1.2]{BMM24} proved a central limit theorem with the normalization $R^{m/2}$ for $F=q*W$ with an even smooth kernel $q$ that is, with its derivatives up to order two, $O(|x|^{-\beta})$ for some $\beta>9m$."),
 ("\\bibitem[BMR20]{BMR20}\n",
  "\\bibitem[BMM24]{BMM24}\nD.~Beliaev, M.~McAuley, and S.~Muirhead, \\emph{A central limit theorem for the number of excursion set components of Gaussian fields}, Ann. Probab. \\textbf{52} (2024), no.~3, 882--922; arXiv:2205.09085.\n\n\\bibitem[BMR20]{BMR20}\n"),
 # M4: bibliographic data of [TOS16]
 (r"IMA J. Numer. Anal., published online 2016, doi:10.1093/imanum/drw022; arXiv:1511.04530.",
  r"IMA J. Numer. Anal. \textbf{37} (2017), 861--904; arXiv:1511.04530."),
 # M5: unused macro
 ("\\newcommand{\\bnorm}[1]{\\bigl\\lVert#1\\bigr\\rVert}\n", ""),
]

new = src
for old, rep in R:
    n = src.count(old)
    if n != 1 or new.count(old) != 1:
        sys.exit(f"old text occurs {n} times: {old[:70]!r}")
    new = new.replace(old, rep)

diff = "".join(difflib.unified_diff(src.splitlines(True), new.splitlines(True), "a/main.tex", "b/main.tex"))
(here / "fixes.diff").write_text(diff, encoding="utf-8")
print(len(R), "replacements,", diff.count("\n@@") + diff.startswith("@@"), "hunks")
