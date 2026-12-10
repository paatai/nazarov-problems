"""Paper auditor 1: check that every Old string proposed in AUDIT_paper_1.md occurs exactly once in main.tex,
apply all fixes (required and optional) to a copy in /tmp, compile the copy four times with pdflatex and report
errors, warnings, undefined references/citations and overfull boxes. main.tex itself is only read."""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")

FIXES = [
    # required
    ("R1",
     r"and reran the numerical checks;",
     r"and checked the original and the corrected example of Remark~\ref{rem:growth} numerically;"),
    ("R2",
     r"Theorems~\ref{thmA} and~\ref{thmB} are therefore verified by both passes (for Theorem~\ref{thmA}, the blind "
     r"reconstruction proved the existence of such weights with its own examples, and the particular weight of "
     r"Theorem~\ref{thmA} was checked by the hostile audit);",
     r"Theorems~\ref{thmA} and~\ref{thmB} are therefore verified by both passes, with these qualifications: for "
     r"Theorem~\ref{thmA}, the blind reconstruction proved the existence of such weights with its own examples, and "
     r"the particular weight of Theorem~\ref{thmA} was checked by the hostile audit for $0\le\eps\le1$ (the extension "
     r"to $\eps>1$ is \newinpaper, see the end of its proof); for Theorem~\ref{thmB}, the blind reconstruction treated "
     r"$0<\beta<1$ only, and the case $\beta=1$, which reduces to Theorem BM1 (Remark~\ref{rem:known}), was checked by "
     r"the hostile audit only;"),
    ("R3a",
     r"a 2026 preprint on radial Beurling--Malliavin multipliers in $\R^d$, and Vasilyev's multidimensional papers.",
     r"a 2026 preprint on radial Beurling--Malliavin multipliers in $\R^d$ \cite{Wei26}, and Vasilyev's "
     r"multidimensional papers \cite{Va22,Va25}."),
    ("R3b",
     r"\bibitem[Va24]{Va24}",
     r"\bibitem[Va22]{Va22} I.~Vasilyev, \emph{On the multidimensional Nazarov lemma}, Proc. Amer. Math. Soc. "
     r"\textbf{150} (2022), no.~4, 1601--1611; DOI 10.1090/proc/15805." "\n\n" r"\bibitem[Va24]{Va24}"),
    ("R3c",
     r"arXiv:2203.16674. (Numbering of the arXiv version.)",
     r"arXiv:2203.16674. (Numbering of the arXiv version.)" "\n\n"
     r"\bibitem[Va25]{Va25} I.~Vasilyev, \emph{The Beurling and Malliavin theorem in several dimensions}, Math. Ann. "
     r"\textbf{391} (2025), no.~4, 6057--6072; DOI 10.1007/s00208-024-03071-9." "\n\n"
     r"\bibitem[Wei26]{Wei26} L.~Wei, \emph{Radial Beurling--Malliavin multipliers: a characterization and sharp "
     r"logarithmic criteria}, preprint, 2026, arXiv:2611.35593."),
    ("R4",
     r"the script's message says $20$, an earlier constant",
     r"the script's message tests the weaker bound $20$"),
    ("R5",
     r"Let $\Om\ge0$ be measurable. Suppose that for every $j\ge j_0$",
     r"\newinpaper\ (In this generality; see the paragraph after the proof.) Let $\Om\ge0$ be measurable. Suppose "
     r"that for every $j\ge j_0$"),
    ("R6a",
     r"There is an absolute constant $A_0\ge1$ with the following property.",
     r"\onepass\ There is an absolute constant $A_0\ge1$ with the following property."),
    ("R6b",
     r"Let $\Om\ge0$, $\Om\in L^1(P)\cap L^\infty_{\mathrm{loc}}$, with $N_\delta(\Om)<\infty$ for every "
     r"$\delta\in(0,1]$.",
     r"\onepass\ Let $\Om\ge0$, $\Om\in L^1(P)\cap L^\infty_{\mathrm{loc}}$, with $N_\delta(\Om)<\infty$ for every "
     r"$\delta\in(0,1]$."),
    # optional
    ("O1",
     r"$-hM=s+\mathrm{const}\equiv\phi\equiv\pi\sigma x+h\Om_1\pmod\pi$",
     r"$-hM=s+\mathrm{const}\equiv\phi+\mathrm{const}\equiv\pi\sigma x+h\Om_1+\mathrm{const}\pmod\pi$"),
    ("O2",
     r"\cite[Theorem~1]{Va24} (numbering of the arXiv version).",
     r"\cite[Theorem~1]{Va24} (the same number in the arXiv and journal versions)."),
    ("O3",
     r"the proofs written here are those of the original write-up, with the fixes above, and were checked line by "
     r"line by the hostile audit.",
     r"the proofs written here are those of the original write-up, with the fixes above (the proof of "
     r"Lemma~\ref{lem:N} uses the normalization of the blind reconstruction), and were checked line by line by the "
     r"hostile audit, except where marked."),
    ("O4",
     r"and the rest of the proof is unchanged.",
     r"and the rest of the proof applies to $\Om_1$ itself, with $\Om_1^+$ in place of $\Om_2$ and "
     r"$y_j=H_j/(4C_1)$; only the constants change."),
    ("O5",
     r"The zeros of the resulting $f$ sit at the centres $x_j$, with multiplicity $\lceil\theta_j\rceil$.",
     r"The resulting $f$ vanishes at each centre $x_j$ with $j>n_0$ to order at least $\lceil\theta_j\rceil$."),
    ("O6a", r"$K_0=8\pi^2/c$", r"$K_*=8\pi^2/c$"),
    ("O6b", r"$\theta=\delta s/(K_0A_1)$", r"$\theta=\delta s/(K_*A_1)$"),
    ("O6c", r"$\theta/(\delta s)=1/(K_0A_1)$", r"$\theta/(\delta s)=1/(K_*A_1)$"),
    ("O6d", r"8\pi^2H'|I|/K_0", r"8\pi^2H'|I|/K_*"),
    ("O7",
     r"A \emph{blind reconstruction}, given only the hypotheses and the claimed conclusions of Theorems~\ref{thmA} "
     r"and~\ref{thmB},",
     r"A \emph{blind reconstruction}, given only the statements (no proofs) of an existence form of "
     r"Theorem~\ref{thmA} for $\eps=0$ and of a form of Theorem~\ref{thmB},"),
    ("O8",
     r"(Numbering of the arXiv version.)",
     r"(Page references are to the arXiv version; its theorem and lemma numbers agree with the journal version.)"),
    ("O11",
     r"The survey \cite{BeHa15} and the papers \cite{HM03a,HM03b} were not checked against their full text.",
     r"The papers \cite{HM03a,HM03b} were not checked against their full text; the survey \cite{BeHa15} was checked "
     r"in its arXiv version."),
]

PROPOSED = FIXES


def main():
    text = open(SRC, encoding="utf-8").read()
    ok = True
    print("Occurrences of each Old string in main.tex (must be 1):")
    for fid, old, new in PROPOSED:
        n = text.count(old)
        print(f"  {fid}: {n}")
        ok &= (n == 1)
    work = tempfile.mkdtemp(prefix="bm-audit1-fixcheck-")
    t = text
    for fid, old, new in PROPOSED:
        n = t.count(old)
        if n != 1:
            print(f"  {fid}: occurs {n} times after earlier fixes")
            ok = False
            continue
        t = t.replace(old, new)
    open(os.path.join(work, "main.tex"), "w", encoding="utf-8").write(t)
    print("patched copy:", work)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    for k in range(4):
        r = subprocess.run(["nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, env=env, capture_output=True, text=True, timeout=300)
        print(f"  pdflatex pass {k + 1}: rc={r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errs = len(re.findall(r"^! ", log, re.M))
    warns = re.findall(r"^(?:LaTeX|Package \w+) Warning.*$", log, re.M)
    over = re.findall(r"^Overfull .*$", log, re.M)
    under = re.findall(r"^Underfull .*$", log, re.M)
    pages = re.findall(r"Output written on main.pdf \((\d+) pages", log)
    print(f"  errors={errs} warnings={len(warns)} overfull={len(over)} underfull={len(under)} pages={pages}")
    for w in warns + over:
        print("   ", w)
    r = subprocess.run(["pdftotext", "-layout", "main.pdf", "-"], cwd=work, capture_output=True, text=True)
    print("  '??' in PDF text:", "??" in r.stdout)
    print("  new citations present in PDF text:", all(s in r.stdout for s in ["Wei26", "Va22", "Va25"]))
    print("ALL OLD STRINGS UNIQUE" if ok else "SOME OLD STRING NOT UNIQUE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
