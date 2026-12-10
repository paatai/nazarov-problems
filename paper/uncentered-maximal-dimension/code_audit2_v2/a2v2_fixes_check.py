"""Required fixes F1-F8 of AUDIT_paper_2_v2.md as (old, new) pairs for main.tex.

Checks that every old string occurs exactly once in main.tex and that no new string occurs, then
writes a copy of main.tex with all fixes applied to the given output path (never to the repository).
Arguments: ../main.tex /tmp/<fresh dir>/main.tex
"""
import sys

FIXES = [
    ("F1a", 394,
     r"Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$ are cells of $V$. For $0\le\theta<1$ these are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$; for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$.",
     r"Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells and which of the open cells met by $Q_\theta$ are cells of $V$. The closed cells met by $Q_\theta$ have indices $i,j\in\{-1,0,\dots,m\}$ for $0\le\theta<1$ and $i,j\in\{-1,\dots,m+1\}$ for $\theta=1$; the open cells met by $Q_\theta$ have indices $i,j\in\{0,\dots,m-1\}$ for $\theta=0$ and $i,j\in\{0,\dots,m\}$ for $0<\theta\le1$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$; for $\mathcal A=\cQ(V)$ only the closed cells matter, and membership is the same for all $\theta\in[0,1)$."),
    ("F1b", 399,
     r"The closed cells met by $Q_\theta$ are those listed, and the open cells met by $Q_\theta$ are among them.",
     r"The closed and the open cells met by $Q_\theta$ are those listed."),
    ("F2a", 415,
     r"no violation; the largest value of $\Phi$ is $-865589/1051117748224\approx-8.23\cdot10^{-7}$",
     r"no violation; over squares of side at least $1$ the largest value of $\Phi$ is $-865589/1051117748224\approx-8.23\cdot10^{-7}$"),
    ("F2b", 415,
     r"no violation; the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$",
     r"no violation; over squares of side at least $1$ the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$"),
    ("F2c", 416,
     r"by category, the largest values of $\Phi$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.",
     r"by category, the largest values of $\Phi$ over squares of side at least $1$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$."),
    ("F3", 418,
     r"The hostile audit also ran unit tests and mutation tests: both independent checkers detect perturbations of a single cell value, including one of size $1.3\cdot10^{-7}$ that is visible only at an interior vertex \auditonly. Random squares with real and with rational corners, tested in floating point and in exact arithmetic by all three passes, gave no violation; the tightest squares lie about one rounding unit $2^{-20}$ below the bound.",
     r"The hostile audit also ran unit tests of its checker, and mutation tests of its checker and of the verifier of the construction: each mutation adds a multiple of $2^{-20}$ to a single cell value, and both programs detect every resulting violation, including one of size $1.3\cdot10^{-7}$ that is visible only at an interior vertex \auditonly. Random squares not restricted to lattice vertices gave no violation: with real corners in floating point (construction and hostile audit), and with rational corners in exact arithmetic (hostile audit, and the blind reconstruction for inside squares). Over squares of side at least $1$ the largest values of $\Phi$, $-8.23\cdot10^{-7}$ and $-4.92\cdot10^{-7}$, lie within one rounding unit $2^{-20}\approx9.54\cdot10^{-7}$ of the bound."),
    ("F4", 150,
     r"by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and (b) are at least $1+1.454\cdot10^{-5}$.",
     r"by Theorem~\ref{thmCE}(c),(d), for $n\ge2$ the best constants in (a) and in the first inequality of (b) are at least $1+1.454\cdot10^{-5}$, and by the proof of Theorem~\ref{thmCE}(e) the best constant in the second inequality of (b) is at least $1/(1-9\cdot10^{-6})$."),
    ("F5", 202,
     r"In its proof, weak duality (Lemma~\ref{lem:duality}), the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) and the finite reduction (Lemma~\ref{lem:finite}) are known in substance; the slicing of certificates (Lemma~\ref{lem:slicing}) uses routine methods and is new in this form.",
     r"In its proof, weak duality (Lemma~\ref{lem:duality}) and the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) are known in substance; the finite reduction (Lemma~\ref{lem:finite}) and the slicing of certificates (Lemma~\ref{lem:slicing}) use routine methods and are new in this form."),
    ("F6", 622,
     r"Does $|\{M_\cube\one_E>t\}|\ge|E|/t$ hold in the plane for $t\in(0.7506,1)$?",
     r"Does $|\{M_\cube\one_E>t\}|\ge|E|/t$ hold in the plane for $t\in(2^{19}/698525,1)$? For $t\le2^{19}/698525=0.75056\ldots$ it fails, by the proof of Theorem~\ref{thmCE}(e)."),
    ("F7", 423,
     r"For $n\ge3$, $k=n-2$ and $L>256$, take",
     r"For $n=2$ the first statement of (c) is (b). For $n\ge3$, $k=n-2$ and an integer $L>256$, take"),
    ("F8", 493,
     r"for other sets it fails, globally and locally, by Theorem~\ref{thmCE}(d),(e).",
     r"for other sets it fails, globally and locally, by Theorem~\ref{thmCE}(e)."),
]


def main(src, dst):
    text = open(src).read()
    lines = text.split("\n")
    ok = True
    for fid, line, old, new in FIXES:
        n_old, n_new = text.count(old), text.count(new)
        on_line = old in lines[line - 1]
        print(f"{fid}: old occurs {n_old}x, on line {line}: {on_line}; new occurs {n_new}x")
        ok &= (n_old == 1 and on_line and n_new == 0)
    fixed = text
    for fid, line, old, new in FIXES:
        fixed = fixed.replace(old, new, 1)
    assert fixed.count("\n") == text.count("\n")
    open(dst, "w").write(fixed)
    print("all old strings unique and on the stated lines, no new string present:", ok)
    print("fixed copy written to", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
