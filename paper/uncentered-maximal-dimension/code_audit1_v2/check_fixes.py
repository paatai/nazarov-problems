"""Check that every 'Old' text of the required fixes in AUDIT_paper_1_v2.md occurs exactly once in main.tex,
apply all fixes to a copy in a fresh /tmp directory, and rebuild it (four passes, nonstop mode, halt on error)."""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("F1", r"""by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and (b) are at least $1+1.454\cdot10^{-5}$.""",
     r"""by Theorem~\ref{thmCE}, for $n\ge2$ the best constants in (a) and in the first inequality of (b) are at least $1+1.454\cdot10^{-5}$, and the best constant in the second inequality of (b) is at least $1/(1-9\cdot10^{-6})$."""),
    ("F2", r"""exceeds $|S|=L^k|V|$ only if $(1-2D/L)^k(1+\delta)>1$, where $\delta=\int w/|V|-1$, and by Bernoulli's inequality this holds whenever $L>2Dk(1+\delta)/\delta$. For $V_*$, with $D=128$, this means $L>1.7606\cdot10^7k$""",
     r"""exceeds $|S|=L^k|V|$ if and only if $(1-2D/L)^k(1+\delta)>1$, where $\delta=\int w/|V|-1$, and by Bernoulli's inequality this holds whenever $L>2Dk(1+\delta)/\delta$. For $V_*$, with $D=128$, this sufficient condition reads $L>1.7606\cdot10^7k$"""),
    ("F3a", r"""Inside: $2063876$ families $(P,\sigma,m)$, of which $65528$ are admissible for $\theta\in(0,1)$, $130012$ at $\theta=1$ and $64484$ at $\theta=0$; $7313$ interior vertices $\theta^*$; no violation; the largest value of $\Phi$ is""",
     r"""Inside: $2063876$ families $(P,\sigma,m)$ visited, of which $65528$ are admissible for $\theta\in(0,1)$ and $130012$ at $\theta=1$ (the $32503$ squares of integer side, once for each vertex); the $64484$ families with $m\ge1$ among the former are also tested at $\theta=0$, and every other admissible $Q_0$ is the square $Q_1$ of the family $m-1$; $7313$ interior vertices $\theta^*$; no violation; over the squares of side at least $1$ the largest value of $\Phi$ is"""),
    ("F3b", r"""no violation; the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$""",
     r"""no violation; over the squares of side at least $1$ the largest value is $-24797/50385125376\approx-4.92\cdot10^{-7}$"""),
    ("F3c", r"""by category, the largest values of $\Phi$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$.""",
     r"""by category, the largest values of $\Phi$ over the squares of side at least $1$ are $-4.92\cdot10^{-7}$, $-2^{-18}$ and $-2^{-20}$."""),
    ("F4", r"""Below that value, only the bounds of \cite{IJN} and Theorem~\ref{thmCov}(c) are known, and both decay exponentially in $n$.""",
     r"""Below that value, as far as we know, there is no lower bound independent of $n$: the gain over $1$ in the bound of \cite{IJN} is at most $\frac1{(p-1)2^n}$ (Remark~\ref{rem:besicovitch}), the bounds of \cite{PD} also go through the Besicovitch constant, Theorem~\ref{thmCov}(c) is non-trivial only for $p<\frac{2^{n/2}}{2^{n/2}-1}$, and the centered inequality is known only for $n\le2$ \cite{Zb} and for $p$ close to $1$ \cite[\S1]{IZ}."""),
    ("F5a", r"""hold in the plane for $t\in(0.7506,1)$?""",
     r"""hold in the plane for $t\in(2^{19}/698525,1)=(0.75056\ldots,1)$?"""),
    ("F5b", r"""which lies between $1/(2^{n/2}\lambda)$ and $(1-9\cdot10^{-6})/\lambda$ for $\lambda\le\frac34$?""",
     r"""which is at least $\max\{1/(2^{n/2}\lambda),\,1+\frac{1-\lambda}{B_n\lambda}\}$ and at most $(1-9\cdot10^{-6})/\lambda$ for $\lambda\le\frac34$?"""),
    ("F6", r"""In its proof, weak duality (Lemma~\ref{lem:duality}), the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) and the finite reduction (Lemma~\ref{lem:finite}) are known in substance; the slicing of certificates (Lemma~\ref{lem:slicing}) uses routine methods and is new in this form.""",
     r"""In its proof, weak duality (Lemma~\ref{lem:duality}) and the passage from a certificate to a failure of the level-set inequality (Lemma~\ref{lem:lsa}) are known in substance; the finite reduction (Lemma~\ref{lem:finite}) and the slicing of certificates (Lemma~\ref{lem:slicing}) use routine methods and are new in this form."""),
    ("F7", r"""The conjectured sharp value is not refuted, but this route to it is closed.""",
     r"""Whether the one-dimensional value is sharp for $n\ge2$ remains open, but this route to it is closed."""),
    ("F8a", r"""Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$ are cells of $V$. For $0\le\theta<1$ these are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$; for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$.""",
     r"""Whether $Q_\theta\in\mathcal A$ depends only on which of the closed cells met by $Q_\theta$, and which of the open cells met by $Q_\theta$, are cells of $V$. For $0\le\theta<1$ the closed cells met are the $(m+2)^2$ cells with indices $i,j\in\{-1,0,\dots,m\}$, and for $\theta=1$ the indices run over $\{-1,\dots,m+1\}$; the open cells met have indices in $\{0,\dots,m-1\}$ for $\theta=0$ and in $\{0,\dots,m\}$ for $0<\theta\le1$. In particular, membership in $\mathcal A$ is the same for all $\theta\in(0,1)$."""),
    ("F8b", r"""The closed cells met by $Q_\theta$ are those listed, and the open cells met by $Q_\theta$ are among them.""",
     r"""The closed and the open cells met by $Q_\theta$ are those listed."""),
]


SUGGESTIONS = [
    ("S1", r"""and about $0.99$ on the cells next to the holes.""",
     r"""and between $0.985$ and $0.995$ on the cells that share an edge with a hole and between $0.93$ and $0.96$ on the cells that share only a vertex with a hole."""),
    ("S2", r"""Both are nearly symmetric under $x_1\mapsto128-x_1$.""",
     r"""Both are nearly symmetric under $x_1\mapsto128-x_1$: the values on mirror cells differ by $2.4\cdot10^{-3}$ for $w$ and $1.2\cdot10^{-3}$ for $f$ on average, and by at most $0.24$ and $0.071$."""),
    ("S3", r"""The same construction works for $t\le1/W=0.75056$.""",
     r"""The same construction works for $t\le1/W=0.75056\ldots$."""),
    ("S4", r"""and squares that meet $\interior V_*$ and have side less than $128$ have $P\in[-128,256]^2$.""",
     r"""squares that miss $\interior V_*$ have $\Phi=-s^2$, and squares that meet $\interior V_*$ and have side less than $128$ have $P\in[-128,256]^2$."""),
    ("S6", r"""and if $C=1$ it violates the level-set inequality~(i) (Lemma~\ref{lem:lsa})""",
     r"""and it violates the level-set inequality~(i) with constant $C$ (Lemma~\ref{lem:lsa})"""),
    ("S7", r"""A blind reconstruction, given only the statements, reproved all of them, found none false, and wrote a third exact checker.""",
     r"""A blind reconstruction, given only the statements, reproved all of them, found none false, and wrote a third exact checker; the parts of Theorems~\ref{thmCE} and~\ref{thmCov} marked \auditonly{} or \newinpaper{} were not among these statements."""),
    ("S8", r"""$10$ & $1$ & $56$--$80$ & \\""",
     r"""$10$ & $1$ & $56,64,72,80$ & \\"""),
]


def build(text, label):
    d = tempfile.mkdtemp(prefix=f"a1v2_{label}_")
    with open(os.path.join(d, "main.tex"), "w") as fh:
        fh.write(text)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                           capture_output=True, text=True)
        print(f"  pass {i + 1}: exit {r.returncode}")
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    pages = re.search(r"Output written on main.pdf \((\d+) pages", log)
    print("  pages:", pages.group(1) if pages else "?")
    print("  undefined references:", len(re.findall(r"undefined", log, re.I)))
    print("  overfull boxes:", len(re.findall(r"Overfull", log)))
    print("  underfull boxes:", len(re.findall(r"Underfull", log)))
    print("  LaTeX warnings:", len(re.findall(r"LaTeX Warning", log)))
    txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
    print("  '??' in PDF text:", txt.count("??"))
    print("  build directory:", d)


def apply(src, items, out):
    ok = True
    for name, old, new in items:
        n = src.count(old)
        line = src[:src.find(old)].count("\n") + 1 if n else None
        print(f"{name}: old text occurs {n} time(s){'' if n != 1 else f', line {line}'}")
        ok &= n == 1
        out = out.replace(old, new)
    return ok, out


def main():
    src = open(SRC).read()
    ok, fixed = apply(src, FIXES, src)
    if not ok:
        sys.exit("some old text of a required fix is not unique")
    print("build with the required fixes:")
    build(fixed, "fixes")
    ok, both = apply(src, SUGGESTIONS, fixed)
    if not ok:
        sys.exit("some old text of a suggestion is not unique")
    print("build with the required fixes and the suggestions:")
    build(both, "fixes_and_suggestions")


if __name__ == "__main__":
    main()
