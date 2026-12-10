"""Old/New pairs of the confirmation round (version 2, revision 1) of paper audit 1.

R1: Table 1, the n = 80 value that only an audit script produces (R1a: drop it; R1b: cite the copied script, with R1a not applied).
R2: line 978 and section 9, the source of "only the 11 digits shown are reliable" for S4 (R2a.1 + R2a.2: cite the
    copied 40-digit outputs; R2b instead: drop the clause).
C1: an optional wording change at line 198.

Usage:
  python3 -B fixes_v2r1.py check                 occurrence count of each Old in ../main.tex and its line
  python3 -B fixes_v2r1.py apply OUTDIR [KEYS]   write OUTDIR/main.tex with the pairs named in KEYS applied
                                                 (comma-separated, e.g. R1a,R2a); OUTDIR must not be the paper folder
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
TEX = os.path.join(PAPER, "main.tex")

FIXES = [
    ("R1a", 948,
     r"&&& $2$ to one unresolved solution ($\psi(0)=27.46$; $28.57$ at $n=80$)\\",
     r"&&& $2$ to one unresolved solution ($\psi(0)=27.46$)\\"),
    ("R1b", 1022,
     r"the exact saddle coefficients and the numbers $b_k$.",
     "the exact saddle coefficients and the numbers $b_k$.\n"
     r"\item \texttt{check\_spurious\_n40.py}, output \texttt{check\_spurious\_n40.txt} (this paper). The two starts of the "
     r"$n=40$ Newton search of \texttt{newton\_search.py} that reach the unresolved solution of Table~\ref{tab:searches}, "
     r"re-solved at $n=80$."),
    ("R2a.1", 978,
     r"but only the $11$ digits shown in Table~\ref{tab:signed} are reliable.",
     r"but a $40$-digit refinement of $S_4$ (\S\ref{sec:code}) shows that only the $11$ digits shown in Table~\ref{tab:signed} are reliable."),
    ("R2a.2", 1026,
     r"the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients, and the jet identities to order $6$.",
     r"the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients, and the jet identities to order $6$. "
     r"For this paper \texttt{r8\_highprec.py} was also run on the stored solution $S_4$ "
     r"(\texttt{r8\_search\_osc\_N96\_seed22\_sol1\_N320.npy}) at $N=256$, $320$ and $384$, with outputs "
     r"\texttt{r8\_highprec\_S4\_N256\_N320.txt} and \texttt{r8\_highprec\_S4\_N384.txt} (about three and four minutes on one thread); "
     r"it gives $\psi(0)=28.58014789312917$ at $N=320$ and $N=384$, so the double-precision value of $S_4$ is correct to $11$ digits."),
    ("R2b", 978,
     r"; in double precision $\psi(0)$ of $S_4$ is stable to $13$ digits between $N=256$ and $N=320$, but only the $11$ digits shown in Table~\ref{tab:signed} are reliable.",
     r"."),
    ("C1", 198,
     r"and (c) is elementary and was written for this paper.",
     r"and (c) is elementary; its present argument was written for this paper."),
]


def check():
    tex = open(TEX).read()
    lines = tex.split("\n")
    for name, line, old, _ in FIXES:
        print(f"{name}: count={tex.count(old)} on_line_{line}={old in lines[line - 1]}")


def apply(outdir, keys):
    outdir = os.path.abspath(outdir)
    assert os.path.normpath(outdir) != PAPER, "refusing to write into the paper folder"
    tex = open(TEX).read()
    for name, _, old, new in FIXES:
        if name in keys:
            assert tex.count(old) == 1, name
            tex = tex.replace(old, new)
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "main.tex"), "w") as f:
        f.write(tex)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    else:
        apply(sys.argv[2], set(sys.argv[3].split(",")))
