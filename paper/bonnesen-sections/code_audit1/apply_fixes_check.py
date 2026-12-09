"""Auditor 1: check that each required fix of AUDIT_paper_1.md has an old text occurring exactly once in main.tex,
apply all fixes to a scratch copy under /tmp (main.tex itself is not touched), rebuild with pdflatex three times,
and report errors, warnings and the page count."""
import hashlib, os, re, shutil, subprocess, sys

SRC = "/workspace/paper/bonnesen-sections/main.tex"
W = "/tmp/bonnesen-audit1-fixcheck"

FIXES = [
    ("R1a", r"The remaining step near the ball is the uniqueness statement",
            r"At second order the question reduces to the uniqueness statement"),
    ("R1b", r"The missing step is the following uniqueness statement.",
            r"The missing step at second order is the following uniqueness statement."),
    ("R2", r"Lemma~V would remove the polynomial hypothesis from Corollary~\ref{corE} (Remark~\ref{rem:conditional});",
           r"Lemma~V would remove the polynomial hypothesis from Corollary~\ref{corE} for families that are smooth into $C^\infty(\Sp)$, and Lemma~V for odd $C^3$ functions would remove it for all families as in Corollary~\ref{corE} (Remark~\ref{rem:conditional});"),
    ("R3", r"among odd functions with harmonics of degrees $3$ to $19$ we found no approximate solution with derivative weights, and approximate minimizers stay concentrated in degree $3$.",
           r"over odd functions with harmonics of degrees $3$ to $L$, the computed minima of the two residual functionals with derivative weights decrease slowly (up to $L=19$ and $L=17$), with minimizers keeping $82\%$ and $98\%$ of their energy in degree $3$, while the minima of the unweighted functional decrease steadily (up to $L=15$) and its minimizers keep only about $45\%$ of their energy in degree $3$ (\S\ref{sec:numerics})."),
    ("R4", r"by L-BFGS from six random starts and a warm start from the previous $L$.",
           r"by L-BFGS from six random starts (four for $s=1$, $L=17,19$) and a warm start from the best minimizer for $L-2$."),
    ("R5", r"Proposition~\ref{prop:brightness} and the exact projection formula (Lemma~\ref{lem:projection}) are known.",
           r"Proposition~\ref{prop:brightness} is known in substance, and the exact projection formula (Lemma~\ref{lem:projection}) is known."),
    ("R6", r"the relation $CK\subset\interior\Pi K$, i.e.\ $M_K<P_K$ everywhere, holds",
           r"the relation $CK\subset\interior\Pi K$, which implies $M_K<P_K$ everywhere, holds"),
    ("R7", r"or in Gardner's update \cite{Gar26}, which lists Bonnesen's problem as open without special cases.",
           r"or in Gardner's update \cite{Gar26}, whose report on the related Problem~8.9 of \cite{Gar06} mentions only the non-uniqueness examples of \cite{NRZ13}."),
    ("R8", r"R.~J.~Gardner and A.~Giannopoulos, \emph{$p$-cross-section bodies}, Indiana Univ. Math. J. \textbf{48} (1999), 593--614.",
           r"R.~J.~Gardner and A.~A.~Giannopoulos, \emph{$p$-cross-section bodies}, Indiana Univ. Math. J. \textbf{48} (1999), 593--613."),
    ("R9", r"\bibitem[RYZ12]{RYZ12} D.~Ryabogin, V.~Yaskin and A.~Zvavitch, \emph{Harmonic analysis and uniqueness questions in convex geometry}, in: Recent Advances in Harmonic Analysis and Applications, Springer Proc. Math. Stat., Springer, New York, 2012, 327--337.",
           r"\bibitem[RYZ13]{RYZ12} D.~Ryabogin, V.~Yaskin and A.~Zvavitch, \emph{Harmonic analysis and uniqueness questions in convex geometry}, in: Recent Advances in Harmonic Analysis and Applications (D.~Bilyk, L.~De Carli, A.~Petukhov, A.~M.~Stokolos and B.~D.~Wick, eds.), Springer Proc. Math. Stat. \textbf{25}, Springer, New York, 2013, 327--337."),
]

OPTIONAL = [
    ("O1", r"is the support function of a unique convex body \cite[Thm.~1.7.1]{Sch14}.",
           r"is the support function of a unique non-empty compact convex set \cite[Thm.~1.7.1]{Sch14}."),
    ("O2", r"for a spherical polynomial $\varphi$ of either parity only if",
           r"for an arbitrary spherical polynomial $\varphi$ (not necessarily odd or even) only if"),
    ("O3", r"The quantity that degenerates is",
           r"The quantity that may degenerate is"),
    ("O4", r"as a local cubic-order equation plus one non-local term",
           r"as a local quadratic equation of third order plus one non-local term"),
    ("O5", r"There are $\eps_1>0$ and $C$ such that, if $f\in C^3(\Sp)$",
           r"There are $\eps_1\in(0,c_0]$, with $c_0$ as in Lemma~\ref{lem:sections}, and $C$ such that, if $f\in C^3(\Sp)$"),
    ("O6", r"$\min J_0$ decreases towards $0$, with",
           r"$\min J_0$ decreases steadily (by a factor of about $7$ from $L=3$ to $L=15$), with"),
    ("O7", r"$\min J_2$ decreases by $1$--$2\%$ per step for $L\ge11$,",
           r"$\min J_2$ decreases by about $1$--$2\%$ per step for $L\ge11$ ($0.8\%$, $2.1\%$, $1.0\%$),"),
    ("O8", r"Statements marked \newinpaper{} are new in this write-up and await audit;",
           r"The proofs of Propositions~\ref{prop:tensorFunk} and~\ref{prop:mean} given here, and the last sentence of Proposition~\ref{prop:mean}, are new in this write-up. Statements marked \newinpaper{} are new in this write-up and await audit;"),
    ("O9", r"\emph{Geometric Tomography, Second Edition: Corrections and Update}, Version 3.0, September 14, 2026.",
           r"\emph{Geometric Tomography, Second Edition: Corrections and Update}, Version 3.0, September 14, 2026, \texttt{https://faculty.gardner.wwu.edu/Update\%20Version\%203\_0.pdf}."),
    ("O10", r"every hyperplane containing $\ell$ is a mirror hyperplane.",
            r"every hyperplane containing $\ell$ is a mirror hyperplane, because $SO(d-1)$ acts transitively on each sphere in $\ell^\perp$ centred at $0$ ($d-1\ge2$), so $K$ is also invariant under the reflections of $\ell^\perp$."),
]


def main():
    tex = open(SRC, encoding="utf-8").read()
    print("main.tex md5:", hashlib.md5(tex.encode()).hexdigest())
    ok = True
    for tag, old, new in FIXES + OPTIONAL:
        n = tex.count(old)
        print(f"{tag}: old text occurs {n} time(s) in main.tex" + ("" if n == 1 else "  <-- NOT UNIQUE/ABSENT"))
        ok &= n == 1
    if not ok:
        sys.exit(1)
    shutil.rmtree(W, ignore_errors=True)
    os.makedirs(W)
    for label, fixes in [("required", FIXES), ("required+optional", FIXES + OPTIONAL)]:
        t = tex
        for tag, old, new in fixes:
            t = t.replace(old, new)
        d = os.path.join(W, label.replace("+", "_"))
        os.makedirs(d)
        open(os.path.join(d, "main.tex"), "w", encoding="utf-8").write(t)
        for _ in range(3):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                               cwd=d, capture_output=True, text=True)
        log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
        errors = len(re.findall(r"^! ", log, re.M))
        warns = re.findall(r"(LaTeX Warning: .*|Package \S+ Warning: .*)", log)
        pages = re.search(r"Output written on main\.pdf \((\d+) pages?", log)
        print(f"[{label}] pdflatex exit {r.returncode}; errors {errors}; warnings {len(warns)}"
              f"{': ' + '; '.join(sorted(set(warns))) if warns else ''}; pages {pages.group(1) if pages else '?'}")


if __name__ == "__main__":
    main()
