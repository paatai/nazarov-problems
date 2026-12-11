"""Count the occurrences in main.tex of the old strings of the optional suggestions."""
SRC = "/workspace/paper/reflectionless-products/main.tex"

OPTIONAL = [
    r"with the sharp constant $\kappa_\beta$ (Lemma~\ref{lem:riemann})",
    r"Lemma~\ref{lem:riemann} is elementary, with a sharp constant.",
    r"a linear lower bound $\kappa_\beta\nu(\{a\})$ for both gaps",
    r"the strict convexity and the symmetry $\psi(1-z)=\psi(z)$ of $\log\psi$",
    r"a continuity argument in the configuration.",
    r"A proof of \eqref{eq:LG} has to quantify this depletion",
    r"whether the mass on these hyperplanes can be singular with respect to the Lebesgue measure",
]

if __name__ == "__main__":
    text = open(SRC, encoding="utf-8").read()
    for old in OPTIONAL:
        print(text.count(old), old)
