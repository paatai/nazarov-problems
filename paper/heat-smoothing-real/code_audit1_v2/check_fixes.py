"""Paper audit 1 (v2): check that every Old string of the report occurs exactly once in main.tex,
apply all fixes to a copy in /tmp and report.  Usage: python3 check_fixes.py [path/to/main.tex] [out.tex]"""
import sys

REQUIRED = [
    ("R1",
     r"$r_1$ is between $0.61\sqrt{k/n}$ and $0.65\sqrt{k/n}$ for $k\le16$",
     r"$r_1$ is between $0.60\sqrt{k/n}$ and $0.66\sqrt{k/n}$ for $k\le16$"),
    ("R2",
     r"$1.15$ ($p=1.5$, $k\le100$) and $1.26$ ($p=1.25$, $k\le100$)",
     r"$1.14$ ($p=1.5$, $k\le100$) and $1.25$ ($p=1.25$, $k\le100$)"),
    ("R3",
     r"for $1<p<2$ an unrefereed 2026 note claims that it fails",
     r"for $1<p<2$ a 2026 note, not journal-refereed, claims that it fails"),
    ("R4",
     r"Israel J. Math. \textbf{214} (2016); arXiv:1404.3396.",
     r"Israel J. Math. \textbf{214} (2016), no.~1, 167--192; arXiv:1404.3396."),
    ("R5a",
     r"the checks of the verification passes were rerun for this paper,",
     r"the checks of the verification passes of the original write-up were rerun for this paper,"),
    ("R5b",
     r"The optimizations of \S\ref{sec:numerics} were not rerun; their stored outputs are included.",
     r"The optimizations of the original write-up in \S\ref{sec:numerics} were not rerun; their stored outputs are included."),
]

OPTIONAL = [
    ("O1",
     r"(for instance, Theorem~2.3, Corollary~3.1, Proposition~3.2, Conjecture~4.1 and Lemma~7.1 there are Theorem~\ref{thmH}, Corollary~\ref{corI}, Proposition~\ref{propJ}, Conjecture~\ref{conj:infl} and Lemma~\ref{lem:loc} here)",
     r"(for instance, Lemma~2.1, Theorem~2.3, Corollary~3.1, Proposition~3.2, Conjecture~4.1 and Lemma~7.1 there are Lemma~\ref{lem:oddpow}, Theorem~\ref{thmH}, Corollary~\ref{corI}, Proposition~\ref{propJ}, Conjecture~\ref{conj:infl} and Lemma~\ref{lem:loc} here)"),
    ("O2",
     r"with $\eps$ replaced by $\eps/m$. Section",
     r"with $\eps$ replaced by $\eps/m$ \onepass. Section"),
    ("O3",
     r"with constant $\frac1p$ at all levels for every $p\ge2$, and a localization",
     r"with constant $\frac1p$ at all levels for every $p\ge2$ \onepass, and a localization"),
    ("O4",
     r"$g=\sum_ix_i$ has $\sum_i\|D_ig\|_p^p=n$ and $\|g\|_p^p\le\|g\|_2^p=n^{p/2}$ \newinpaper.",
     r"$g=\sum_ix_i$ with $n\ge2$ has $\sum_i\|D_ig\|_p^p=n$ and $\|g\|_p^p\le\|g\|_2^p=n^{p/2}<n$ \newinpaper."),
    ("O5",
     r"far below the bound $(3k/n)^{1/6}$ of Theorem~\ref{thmH}",
     r"below the bound $\min\{3k/n,1\}^{1/6}$ of Theorem~\ref{thmH}, and far below it for small $k$"),
    ("O6",
     r"Without Theorem~\ref{thmH}, the largest range of (C1) at $p=6$ obtained here is $n-d\le(n/20)^{1/\alpha_6}$ (Theorem~\ref{thmE}(b)), that is, $n-d=o(n)$.",
     r"Without Theorem~\ref{thmH}, the ranges of (C1) at $p=6$ obtained here (Theorem~\ref{thmE}(b) and~(c)) have $n-d=o(n)$."),
    ("O7",
     r"also $n\le10$ with $k=1$, and $n=3$ with $k\le3$",
     r"also $n\in\{3,4,5,6,8,10\}$ with $k=1$, and $n=3$ with $k\le3$"),
]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "main.tex"
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/a1v2_fixed/main.tex"
    s = open(src).read()
    ok = True
    for tag, old, new in REQUIRED + OPTIONAL:
        c = s.count(old)
        print(f"{tag}: Old occurs {c} time(s); New occurs {s.count(new)} time(s) before the change")
        ok &= (c == 1)
    t = s
    for tag, old, new in REQUIRED + OPTIONAL:
        t = t.replace(old, new, 1)
    for tag, old, new in REQUIRED + OPTIONAL:
        if t.count(new) != 1:
            print(f"{tag}: New occurs {t.count(new)} time(s) after all changes")
            ok = False
    open(out, "w").write(t)
    print("all Old strings unique:", ok, "; patched copy written to", out)


if __name__ == "__main__":
    main()
