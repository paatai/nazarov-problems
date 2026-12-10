"""Paper audit 1, v5: check that each Old string of the proposed fixes occurs exactly once in main.tex,
apply the fixes to a copy in a temporary directory, and build it with four pdflatex passes.
Usage: python3 check_fixes.py [path/to/main.tex]"""
import os, re, subprocess, sys, tempfile

TEX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "main.tex")

REQUIRED = [
    ("R1a", r"+1.2753\,d_1d_3+2.0620\,d_2^2 ,",
            r"+1.2753\,d_1d_3+2.0621\,d_2^2 ,"),
    ("R1b", r"since $2.0620\,d_2^2\le2.0620\lambda_0d_2^2/\lambda$",
            r"since $2.0621\,d_2^2\le2.0621\lambda_0d_2^2/\lambda$"),
    ("R2", r"\gamma_u\ge1.1\cdot10^{-8}$, $4.5\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.8\cdot10^{-7}$",
           r"\gamma_u\ge1.1\cdot10^{-8}$, $4.4\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.7\cdot10^{-7}$"),
    ("R3", r"Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$ with $f_<\in C^4(\T)$ $\pi$-periodic. Then",
           r"\onepass\ Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$ with $f_<\in C^4(\T)$ $\pi$-periodic. Then"),
    ("R4a", r"on the frequencies above $\kappa/\lambda$ the linearisation $\cL_\lambda$ can be inverted with a constant independent of $\lambda$ (Proposition~\ref{prop:hf})",
            r"for $\lambda\le\sin(\kappa/16)$ and on the frequencies above $\kappa/\lambda$ the linearisation $\cL_\lambda$ can be inverted with a constant independent of $\lambda$ (Proposition~\ref{prop:hf})"),
    ("R4b", r"Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies.",
            r"Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies; for $\lambda>\sin(\kappa/16)$, Proposition~\ref{prop:rig3} applies directly."),
    ("R5a", r"together with the one-line strategy of the write-up (``Poisson summation and Carlson's inequality on the classes modulo $4$'') as a hint",
            r"together with the one-line strategy of the write-up (``Neumann series plus Bohr--Favard above $|k|\beta_0=3$; on the band, the classes $k\equiv0,2\pmod4$, Poisson summation and the Carlson inequality'') as a hint"),
    ("R5b", r"which was given the strategy ``Poisson summation and Carlson's inequality on the classes modulo $4$'' as a hint",
            r"which was given the one-line strategy of the write-up as a hint"),
]

OPTIONAL = [
    ("O1", r"on an inversion of the linearisation at the disc on the modes $|k|>\kappa/\lambda$ with a constant independent of $\lambda$,",
           r"on an inversion of the linearisation at the disc on the modes $|k|>\kappa/\lambda$, for $\lambda\le\sin(\kappa/16)$, with a constant independent of $\lambda$,"),
    ("O2", r"the multiplier $m_k$ is a fixed function of $k\arcsin\lambda$;",
           r"the multiplier $m_k$ is, up to the factors $\cos\beta_0$ and $\beta_0/\lambda$, a fixed function of $k\beta_0$, $\beta_0=\arcsin\lambda$;"),
    ("O3", r"is then bounded on $C(\T)$ uniformly in $\lambda$ by",
           r"is then bounded on $C(\T)$ uniformly in $\lambda\le\sin(\kappa/16)$ by"),
    ("O4", r"$C_L(\kappa)=36.95\,\kappa^{-2}(1+O(\kappa^2))+O(\kappa^{-1/4})$; the leading coefficient $36.9515$ was computed",
           r"$C_L(\kappa)=c_L\kappa^{-2}(1+O(\kappa^2))+O(\kappa^{-1/4})$ with $c_L=36.9515\ldots$; this leading coefficient was computed"),
    ("O5", r"certified it or a smaller constant that implies it",
           r"certified it or a better constant that implies it"),
    ("O6", r"It prints values rounded to the nearest digit: the lines",
           r"Its bounds on the constants are rounded outward, but some lines print values rounded to the nearest digit: the lines"),
]


def main():
    src = open(TEX, encoding="utf-8").read()
    out, ok = src, True
    for group, fixes in (("required", REQUIRED), ("optional", OPTIONAL)):
        for tag, old, new in fixes:
            n = src.count(old)
            print("%-8s %-4s occurrences of Old in main.tex: %d %s" % (group, tag, n, "OK" if n == 1 else "NOT UNIQUE"))
            ok &= n == 1
            out = out.replace(old, new, 1)
    d = tempfile.mkdtemp(prefix="a1v5_fixed_")
    open(os.path.join(d, "main.tex"), "w", encoding="utf-8").write(out)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, capture_output=True, text=True)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = sum(1 for line in log.splitlines() if re.search(r"[Ww]arning", line) and "infwarerr" not in line)
    boxes = len(re.findall(r"(Overfull|Underfull) \\[hv]box", log))
    pages = re.search(r"Output written on main.pdf \((\d+) pages", log)
    print("build of the fixed copy in %s: rc=%d errors=%d warnings=%d over/underfull=%d pages=%s"
          % (d, r.returncode, errors, warnings, boxes, pages.group(1) if pages else "?"))
    print("ALL OLD STRINGS UNIQUE" if ok else "SOME OLD STRING NOT UNIQUE")


if __name__ == "__main__":
    main()
