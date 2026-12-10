"""Paper audit 1, version 2: check that every Old string of the required fixes occurs
exactly once in main.tex, apply all fixes to a copy, and write it to the given path.
Usage: python3 apply_fixes.py ../main.tex /tmp/dir/main.tex
"""
import sys

FIXES = [
    ("R1",
     r"and for the linear term (Lemma~\ref{lem:G-linear}) in place of its own; this gives $c=c_1/4$ with $c_1=0.044$.",
     r"and for the linear term (Lemma~\ref{lem:G-linear}) in place of its own; this gives $c=c_1/4$ with $c_1=0.044$."
     r" In the second blind reconstruction's proof of its own bound for the linear term, one intermediate inequality is"
     r" false for $|z|>2.07$; its final pointwise bound holds, because it contains the term $\frac12\delta z^2$, and it"
     r" is at most $13\delta(1+z^2)$ for the same affine approximation of $F(a+z)$ as in Lemma~\ref{lem:G-linear}. So"
     r" that reconstruction also covers Lemma~\ref{lem:G-linear}, and its proof of Theorem~\ref{thmG} is not affected."),
    ("R2",
     r"the lemmas of Section~\ref{sec:gauss} named above), the version given here is a blind reconstruction's.",
     r"the proof of Theorem~\ref{thmG}), the version given here is a blind reconstruction's; in particular"
     r" Lemmas~\ref{lem:G-pointwise}--\ref{lem:G-spikes}, \ref{lem:G-blowup} and Proposition~\ref{prop:G-global} are"
     r" steps of the second blind reconstruction's proof, and not all of them occur in the write-up. The exceptions are"
     r" Lemma~\ref{lem:G-affine}, Proposition~\ref{prop:G-meanzero} and Lemma~\ref{lem:G-linear}, which are given in"
     r" the write-up's version, as checked (for Lemma~\ref{lem:G-affine}, corrected) by the hostile audit."),
    ("R3",
     r"The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$, which gives $\delta_1$.",
     r"The conditions ``for small $\delta$'' depend only on $c_1$, $C_4$ and $\eps_2$; together with $\delta\le0.1$"
     r" and $\delta\le\delta_B$ they give $\delta_1$."),
]


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    ok = True
    for name, old, new in FIXES:
        n = text.count(old)
        print(f"{name}: Old occurs {n} time(s) in {src}")
        ok &= n == 1
    if not ok:
        sys.exit("some Old string does not occur exactly once")
    for name, old, new in FIXES:
        text = text.replace(old, new, 1)
    open(dst, "w", encoding="utf-8").write(text)
    print("all fixes applied; written to", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
