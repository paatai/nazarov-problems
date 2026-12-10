"""Paper audit 1 (version 3): every Old string of the required fixes occurs exactly once in main.tex,
and main.tex after all replacements still has each New string exactly once.
Run: python3 -B check_old_strings.py   (writes check_old_strings.txt next to this file)
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")
OUT = os.path.join(HERE, "check_old_strings.txt")

DHH14_OLD = (r"\bibitem[DHH14]{DHH14} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Realization spaces of arrangements "
             r"of convex bodies}, preprint, arXiv:1412.0371, 2014.")
DHH16 = (r"\bibitem[DHH16]{DHH16} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Regular systems of paths and families "
         r"of convex sets in convex position}, Trans. Amer. Math. Soc. \textbf{368} (2016), no.~5, 3271--3303; "
         r"doi:10.1090/tran/6437; arXiv:1307.0909.")
DHH17_NEW = (r"\bibitem[DHH17]{DHH17} M.~G.~Dobbins, A.~F.~Holmsen and A.~Hubard, \emph{Realization spaces of arrangements "
             r"of convex bodies}, Discrete Comput. Geom. \textbf{58} (2017), no.~1, 1--29; doi:10.1007/s00454-017-9869-8; "
             r"arXiv:1412.0371.")

FIXES = [
    ("R1a", r"\cite{DHH14,DHH16}", r"\cite{DHH16,DHH17}"),
    ("R1b", DHH14_OLD + "\n\n" + DHH16, DHH16 + "\n\n" + DHH17_NEW),
    ("R2", r"neither states the equality of the numbers of sign changes.",
     r"neither states the equality of the numbers of sign changes. A footnote in \S1.3 of \cite{DHH16} remarks, "
     r"without proof, that bounding the number of common boundary points of two convex bodies ``is implied by bounding "
     r"the number of common supporting tangents''; for bodies in general position with a common interior point this is "
     r"a finiteness form of one of the two inequalities of Lemma~\ref{lem:crossing}."),
    ("R3", r"For even $n=2k+2\ge6$, what is missing for smooth solutions are the $k-1$ moment identities",
     r"For even $n=2k+2\ge6$, what is missing for smooth solutions to have, as in $\R^4$, contact of infinite order "
     r"with $E_{R,Z}$ at the pole and the equator (Corollary~\ref{cor:contact}) are the $k-1$ moment identities"),
]


def main():
    raw = open(TEX, "rb").read()
    text = raw.decode("utf-8")
    lines = [f"main.tex md5 {hashlib.md5(raw).hexdigest()}"]
    ok = True
    new = text
    for name, old, rep in FIXES:
        c = text.count(old)
        lines.append(f"{name}: Old occurs {c} time(s) in main.tex")
        ok &= c == 1
        new = new.replace(old, rep)
    for name, old, rep in FIXES:
        c = new.count(rep)
        lines.append(f"{name}: New occurs {c} time(s) after all replacements")
        ok &= c == 1
    lines.append(f"remaining 'DHH14' after all replacements: {new.count('DHH14')}")
    ok &= new.count("DHH14") == 0
    lines.append("ALL OK" if ok else "PROBLEM")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
