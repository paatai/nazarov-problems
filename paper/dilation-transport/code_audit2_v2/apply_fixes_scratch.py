"""Apply the replacements proposed in AUDIT_paper_2_v2.md to a scratch copy of main.tex.

Checks that every old text occurs exactly once in main.tex, writes the patched file to
/tmp/audit2v2_fixed/main.tex (required fixes only) and /tmp/audit2v2_fixed_all/main.tex
(required fixes and the optional replacements O1-O5), and leaves main.tex untouched.
Compile the two copies with pdflatex afterwards.
"""
import hashlib
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "main.tex")

REQUIRED = {
    "R1a": (
        r"By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.",
        r"By Lemma~\ref{lem:I2reduction} and the proof of Theorem~\ref{thm:R}, the only information about $A$ that is used, besides Lemma~\ref{lem:core} (which makes $\Ac$ a closed source set and gives $\mu(A')=\mu(A)$, through the $\delta$-property of the points of $\Ac$ on short intervals centred at them), is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their transport segments that lie in the closures of the gaps.",
    ),
    "R1b": (
        r"the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.",
        r"apart from Lemma~\ref{lem:core}, which shows that $\Ac$ is closed and that $|\Ac\setminus A|=0$, the only information about $A$ that is used is the $\delta$-property of the endpoints of the gaps of $\Ac$ on the initial pieces of their own transport segments.",
    ),
    "R2": (
        r"By Corollary~\ref{cor:product}, \eqref{eq:HT} does not suffice for log-concave measures; the known cases are the product configurations of \S\ref{sec:single-knothe} and the planar class of Proposition~\ref{prop:K2}.",
        r"By Corollary~\ref{cor:product}, \eqref{eq:HT} does not suffice for log-concave measures. Positive results are known for the product configurations of \S\ref{sec:single-knothe}, under \eqref{eq:I2} at every point of $C$, and, with \eqref{eq:HT} at the boundary points of the core in place of \eqref{eq:I2}, for the planar class of Proposition~\ref{prop:K2}.",
    ),
    "R3": (
        r"If, for $\nu$-almost every needle $I$, the set $A\cap I$ satisfies \eqref{eq:I2} on $I$",
        r"Let $A\supset C$ be a Borel subset of $K$. If, for $\nu$-almost every needle $I$, the set $A\cap I$ satisfies \eqref{eq:I2} on $I$",
    ),
    "R4": (
        r"Nor can the estimate be carried by the Jacobian of the interpolations of the plan, even with times that depend on the point and are chosen with knowledge of $A$; an interval-certified example with one gap shows this.",
        r"Nor does Bobkov's Jacobian estimate along the interpolations of the plan give the sharp form, even with times that depend on the point and are chosen with knowledge of $A$; an interval-certified example with one gap shows this.",
    ),
}

OPTIONAL = {
    "O1": (
        r"The plan supplies all the information about $A$ that is used,",
        r"Apart from the elementary properties of the core, the plan supplies all the information about $A$ that is used,",
    ),
    "O2": (
        r"A positive answer would give a proof of \eqref{eq:main} in $\R^n$ by one transference plan, with compact sets $C\subset A_\delta$.",
        r"In dimension one the answer is yes: if \eqref{eq:I2} holds for $\mu_C$-almost every $x$, then, by the continuity of $T$, it holds at every point of the support of $\mu_C$ in $K$, a relatively closed subset of $C$ of the same measure with the same plan, and Theorem~\ref{thm:R} applies. A positive answer would give a proof of \eqref{eq:main} in $\R^n$ by one transference plan, with compact sets $C\subset A_\delta$.",
    ),
    "O3": (
        r"to the closed core of $A_\delta$ onto $\mu$",
        r"to the closed core of $A$, a closed set that contains $A_\delta$ and has the same measure, onto $\mu$",
    ),
    "O4": (
        r"If $\mu(\Ac)<1$, then $C=\Ac$ and the set $A\cup\Ac$ satisfy the hypotheses of Theorem~\ref{thm:R}",
        r"If $\mu(\Ac)=1$, then $\mu(A)=1$ by Lemma~\ref{lem:core}; if $\mu(\Ac)<1$, then $C=\Ac$ and the set $A\cup\Ac$ satisfy the hypotheses of Theorem~\ref{thm:R}",
    ),
    "O5": (
        r"Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705.",
        r"Anal. Geom. Metr. Spaces \textbf{9} (2021), no.~1, 219--253; arXiv:2104.04705. Remark numbers refer to the arXiv version.",
    ),
}


def patch(text, fixes):
    for key, (old, new) in fixes.items():
        n = text.count(old)
        print(f"{key}: occurrences of old text = {n}")
        assert n == 1, key
        text = text.replace(old, new)
        assert text.count(new) == 1, key
    return text


def main():
    src = open(SRC, encoding="utf-8").read()
    print("main.tex md5:", hashlib.md5(src.encode("utf-8")).hexdigest())
    req = patch(src, REQUIRED)
    both = patch(req, OPTIONAL)
    for d, t in (("/tmp/audit2v2_fixed", req), ("/tmp/audit2v2_fixed_all", both)):
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
            f.write(t)
        print("wrote", os.path.join(d, "main.tex"))
    print("main.tex md5 after (unchanged):", hashlib.md5(open(SRC, encoding="utf-8").read().encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
