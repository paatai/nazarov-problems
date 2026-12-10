"""Required fixes of AUDIT_paper_1_v2.md as exact (Old, New) pairs.

Usage: python3 fixes_v2.py [check|apply OUTDIR] [A|B]
  check        print the number of occurrences of every Old in ../main.tex (each must be 1)
  apply OUTDIR write OUTDIR/main.tex with all fixes applied (variant A or B of F5), never
               touching ../main.tex
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("F1", 722,
     r"then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)$, so $F(\frac34)=0$, equality holds in the affine isoperimetric inequality, $K$ is an ellipsoid, and the only ellipsoid with $\Pi E=\pi E$ is $B^3$. \onepass",
     r"then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)\le0$, so the convex function $F$ vanishes at $0$, $\alpha_0$ and $\frac34$, hence on $[0,\frac34]$; thus $F'(0)=0$, and $K=B^3$ by Theorem~\ref{thm:jensen}. \newinpaper"),
    ("F2a", 722,
     r"Granted it, $\langle f^{3/4}\rangle\le1$ \conditional; nothing else in this paper uses it.",
     r"Granted it, $\langle f^{3/4}\rangle\le1$ \conditional; this bound is used only as the hypothesis $F(\frac34)\le0$ in (c) and in the conditional remark after Lemma~S$^*$ in \S\ref{sec:open}."),
    ("F2b", 198,
     r"and the bounds of Remark~\ref{rem:moments}, which combine Minkowski's inequality, the affine isoperimetric inequality and \cite{MS26} or \cite{CFLXX26}.",
     r"and the bounds of Remark~\ref{rem:moments}(a),(b), which combine Minkowski's inequality and the affine isoperimetric inequality; the bound $\langle f^{3/4}\rangle\le1$ in (b) is conditional on the unrefereed preprints \cite{MS26,CFLXX26}, and (c) is elementary."),
    ("F3", 856,
     r"Equivalently, if $K=Z(g)$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.",
     r"In particular, if $K=Z(g)$ is a zonoid of revolution about $\R e_3$ with $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$."),
    ("F4", 936,
     r"is invertible, with eigenvalues $1-2P_{2k}(0)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number $15.7$.",
     r"is invertible, with eigenvalues $(-1)^k\big(1-2P_{2k}(0)\big)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian of the blind reconstruction has condition number $15.7$ at $N=40$ ($15.5$ to $16.2$ for $24\le N\le96$)."),
    ("F5.1", 948,
     r"&&& $2$ to a spurious solution ($\psi(0)$ changes by $86$ under $n\mapsto2n$)\\",
     {"A": r"&&& $2$ to an under-resolved $S_4$ ($\psi(0)=27.46$; $28.57$ at $n=80$)\\",
      "B": r"&&& $2$ to one unresolved solution ($\psi(0)=27.46$; $28.57$ at $n=80$)\\"}),
    ("F5.2", 949,
     r"second write-up, deflated Newton & $n=40$ & $400$ & $S_2$, $S_3$, and $2$ spurious solutions\\",
     {"A": r"second write-up, deflated Newton & $n=48$ & $400$ & $S_2$, $S_3$, under-resolved $S_4$, $1$ spurious\\",
      "B": r"second write-up, deflated Newton & $n=48$ & $400$ & $S_2$, $S_3$, $2$ unresolved solutions\\"}),
    ("F5.3", 961,
     r"The first three were found by all three passes, and $S_4$ by the blind reconstruction only \onepass.",
     {"A": r"The first three were found by all three passes. $S_4$ was resolved by the blind reconstruction only \onepass; searches of the second write-up reached it without resolving it (Table~\ref{tab:searches}), as did an interrupted oscillatory search of the blind reconstruction at $N=64$.",
      "B": None}),
    ("F6.1", 955,
     r"the rest stall at $\ge0.47$\\",
     r"the rest stall at $\ge0.46$\\"),
    ("F6.2", 956,
     r"none converges; none closer than $0.44$\\",
     r"none converges; none closer than $0.43$\\"),
    ("F7", 972,
     r"$S_3$ & $-10.98848329505889833098$",
     r"$S_3$ & $-10.988483295058898331$"),
    ("F8", 1019,
     r"differences of at most $10^{-13}$ in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt},",
     r"differences of at most $10^{-13}$ in \texttt{signed\_solution.json} and in the values of $\psi(0)$ in \texttt{r8\_refine\_N32\_seed0.txt}, whose round-off-dominated diagnostics $\psi(1)-\psi(0)^2$ and jet residuals at $N=256$ differ by up to $8\times10^{-13}$ and $1.4\times10^{-3}$ and are not used,"),
    ("F9", 689,
     r"The trace identity is due to Goodey and Weil \cite{GW92}, and the lemma is known in substance; see also \cite{Wei76}.",
     r"The trace identity is \cite[Proposition~2.1]{GW92}, where Goodey and Weil note that for $d=3$ it was observed by Blaschke; the lemma is known in substance; see also \cite{Wei76}."),
    ("F10.1", 106,
     r"Mielke-Sulz \cite{MS26} proved Petty's conjecture, with its equality cases, for bodies of revolution, and Chen, Feng, Li, Xi and Xu \cite{CFLXX26} proved it for $d=3$",
     r"Mielke-Sulz \cite{MS26} gives a proof of Petty's conjecture, with its equality cases, for bodies of revolution, and Chen, Feng, Li, Xi and Xu \cite{CFLXX26} give one for $d=3$"),
    ("F10.2", 991,
     r"The result of Mielke-Sulz \cite{MS26} identifies the minimizers of $P$ among bodies of revolution but does not settle Lemma~S",
     r"The main theorem of the preprint \cite{MS26} concerns the minimizers of $P$ among bodies of revolution and does not settle Lemma~S"),
]


def new_text(new, variant):
    return new[variant] if isinstance(new, dict) else new


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    src = open(TEX).read()
    lines = src.split("\n")
    ok = True
    for name, line, old, _ in FIXES:
        c = src.count(old)
        on_line = old in lines[line - 1]
        ok &= c == 1 and on_line
        print(f"{name:6s} l.{line:<5d} occurrences={c} on_stated_line={on_line}")
    print("all Old strings unique and on their stated lines:", ok)
    if mode == "apply":
        out = sys.argv[2]
        variant = sys.argv[3] if len(sys.argv) > 3 else "A"
        txt = src
        for name, line, old, new in FIXES:
            nt = new_text(new, variant)
            if nt is not None:
                txt = txt.replace(old, nt, 1)
        os.makedirs(out, exist_ok=True)
        assert os.path.abspath(out) != os.path.abspath(os.path.dirname(TEX))
        open(os.path.join(out, "main.tex"), "w").write(txt)
        print("wrote", os.path.join(out, "main.tex"), "variant", variant)


if __name__ == "__main__":
    main()
