"""Audit 1 of version 6: string and build checks of the proposed replacements (no mathematics, no numerics).

For each replacement: Old must occur exactly once in main.tex, and New must not occur.  The required replacements are applied
in order to a copy of main.tex, which is built with four pdflatex passes in a fresh directory under /tmp; then the optional
replacements are applied on top and the copy is built again.  For each build the log is scanned for errors, warnings,
undefined references and overfull or underfull boxes, the text for '??', and pdfinfo for the page count and the author.

    python3 check_fixes.py
"""
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")
ACK = open(TEX).read().split("\\subsection*{Acknowledgments}\n", 1)[1].split("\n", 1)[0].strip()

REQUIRED = [
    ("RF1",
     r"and $C_1$ depends only on $\beta$, $c$ and $\nu$ outside $[p-\frac12,p+\frac12]$ (Remark~\ref{rem:gapbound})",
     r"and $C_1$ depends only on $\beta$, on $\nu$ outside $[p-\frac12,p+\frac12]$ and on the value on the support of the "
     r"field of the translate of $\nu$ that moves $p$ to $0$ (Remark~\ref{rem:gapbound})"),
    ("RF2",
     r"Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$",
     r"the inequality $\Psi(r)\ge wr^{-\beta}-c-C_F$, which implies Lemma~\ref{lem:window}(b) and is stronger here since $c<0$, "
     r"holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$"),
    ("RF3",
     r"it states that this happened after its own proofs had been derived and that nothing was taken from these lines.",
     r"it states that this happened after its proofs of Theorem~\ref{thm:IP} and of the gap bound had been derived and that "
     r"nothing was taken from these lines."),
]

OPTIONAL = [
    ("O1a", r"the margins in Lemma~\ref{lem:window}(b) are at least $34.0$",
     r"the margins in Lemma~\ref{lem:window}(b) are at least $33.9$"),
    ("O1b", r"the self-interaction of the window sums to at most $7.1\cdot10^{-15}$",
     r"the self-interaction of the window sums to at most $7.2\cdot10^{-15}$"),
    ("O1c", r"and the self-interaction sums to at most $7.1\cdot10^{-15}$",
     r"and the self-interaction sums to at most $7.2\cdot10^{-15}$"),
    ("O2", r"of slabs and half-spaces with continuous positive densities on their interiors",
     r"of slabs and half-spaces, or of the whole space, with continuous positive densities on their interiors"),
    ("O3", r"and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}) are used here",
     r"and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}(a)) are used here"),
    ("O4", r"the first statement of Corollary~\ref{cor:ACp} together with the conclusions of Theorem~\ref{thm:AC}",
     r"the absence of atoms in the interior of the support (Corollary~\ref{cor:ACp}) together with the conclusions of "
     r"Theorem~\ref{thm:AC}"),
]


def line_of(src, s):
    return src[:src.index(s)].count("\n") + 1


def apply(src, reps):
    for name, old, new in reps:
        n_old, n_new = src.count(old), src.count(new)
        print(f"  {name}: line {line_of(src, old)}; Old occurs {n_old} time(s), New occurs {n_new} time(s) before replacement")
        assert n_old == 1 and n_new == 0, name
        src = src.replace(old, new)
    return src


def build(src, label):
    d = tempfile.mkdtemp(prefix=f"a1v6_fix_{label}_", dir="/tmp")
    with open(os.path.join(d, "main.tex"), "w") as fh:
        fh.write(src)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=d, check=True)
    txt = open(os.path.join(d, "main.txt")).read()
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    author = re.search(r"Author:\s+(.*)", info).group(1).strip()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = len(re.findall(r"(LaTeX|Package|pdfTeX)( \w+)? [Ww]arning", log))
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"(Overfull|Underfull) \\[hv]box", log))
    qq = txt.count("??")
    ack = " ".join(txt.split()).count(ACK)
    print(f"  build [{label}] in {d}: errors {errors}, warnings {warnings}, undefined {undefined}, over/underfull {boxes}, "
          f"'??' {qq}, pages {pages}, author '{author}', acknowledgment {ack}x")
    shutil.rmtree(d)
    return errors == warnings == undefined == boxes == qq == 0 and ack == 1


if __name__ == "__main__":
    src = open(TEX).read()
    print(f"acknowledgment sentence (the line after the Acknowledgments heading): {len(ACK)} characters, "
          f"{src.count(ACK)} occurrence(s) in main.tex")
    print("unpatched:")
    ok0 = build(src, "unpatched")
    print("required replacements:")
    req = apply(src, REQUIRED)
    ok1 = build(req, "required")
    print("optional replacements on top of the required ones:")
    opt = apply(req, OPTIONAL)
    ok2 = build(opt, "required_optional")
    print("all clean:", ok0 and ok1 and ok2)
