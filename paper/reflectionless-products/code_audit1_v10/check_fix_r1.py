"""Revision 1: check that the old string of the remaining fix occurs exactly once in main.tex, apply it to a copy,
and write the copy to the directory given as the first argument (for a test build)."""
import sys

SRC = "/workspace/paper/reflectionless-products/main.tex"
OLD = r"for $0<W\le1$ and $0\le t\le1-W$, (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp), shows"
NEW = r"for $0<W\le1$ and $0\le t\le1-W$ (Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp), shows"

if __name__ == "__main__":
    text = open(SRC, encoding="utf-8").read()
    print("old occurs", text.count(OLD), "time(s); new occurs", text.count(NEW), "time(s)")
    if len(sys.argv) > 1:
        open(sys.argv[1] + "/main.tex", "w", encoding="utf-8").write(text.replace(OLD, NEW, 1))
        print("fixed copy written to", sys.argv[1] + "/main.tex")
