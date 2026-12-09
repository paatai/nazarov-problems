"""Paper audit 1, version 3: the required fixes of AUDIT_paper_1_v3.md as (id, old, new).

Checks that every old string occurs exactly once in main.tex, applies all fixes to a copy in /tmp/pa1v3fix,
and compiles the copy (four pdflatex passes). main.tex itself is not modified.
Output: fix_strings_check.txt next to this file.
"""
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("R1", r"(b) For a set $\Xi$ of $N$ points, \eqref{eq:BE} says that $K_{\one_{3I}}(x,x)\le N$ for $x\in I$, so by",
     r"(b) For a set $\Xi$ of $N$ points, \eqref{eq:BE} holds with the constant $1$; this is the first step of the proof in \cite{BE}, while the theorem of \cite{BE} as stated gives, for $p=2$, the additional factor $2^{1/2}$. We include the argument. The space $\cH(\Xi)$ is $N$-dimensional and invariant under translations, and no nonzero element of it vanishes on an interval. Let $(v_k)$ be an orthonormal basis of $\cH(\Xi)$ in $L^2([-\frac12,\frac12])$. Since $\int_{-1/2}^{1/2}\sum_k|v_k|^2=N$, there is $y_0\in[-\frac12,\frac12]$ with $\sum_k|v_k(y_0)|^2\le N$, that is, $|v(y_0)|^2\le N\int_{-1/2}^{1/2}|v|^2$ for $v\in\cH(\Xi)$. Applied to $v(\cdot+x-y_0)\in\cH(\Xi)$, this gives $|v(x)|^2\le N\int_{x-1}^{x+1}|v|^2\le N\int_{3I}|v|^2$ for $x\in I$; an affine change of variables gives \eqref{eq:BE} for every interval. Hence $K_{\one_{3I}}(x,x)\le N$ for $x\in I$, so by"),
    ("R2", r"Part~(b) is the only place where \eqref{eq:BE} enters our proofs. It is used for finitely many $n$ (depending on $m$) in the proofs of Theorems~\ref{thm:F}--\ref{thm:H}.",
     r"Among the proofs of the theorems, part~(b) is the only place where \eqref{eq:BE} enters; it is used for finitely many $n$ (depending on $m$) in the proofs of Theorems~\ref{thm:F}--\ref{thm:H}. Elsewhere \eqref{eq:BE} is used only in remarks and in the kernel bound of Section~\ref{sec:open}."),
    ("R3", r"is known (Muldoon \cite{Mu}, Landau \cite[Theorem~2]{La2}; Remark~\ref{rem:monotone}).",
     r"is known: it follows from a theorem of Landau \cite[Theorem~2]{La2}, which extends a result of Muldoon \cite{Mu} for equal order and argument (Remark~\ref{rem:monotone})."),
    ("R4a", r"The constants $8.88$ and $5266$ were checked by the audit only.",
     r"The constants $8.88$ and $5266$ were checked by the audit only. The other constants obtained by the reconstruction and quoted here ($177$, $10.72$, $2190$, and $T_i\le2.62,\ 13.39,\ 18.57$) are reported as independent checks; their proofs are not part of this paper, and we do not claim them."),
    ("R4b", r"An independent proof (Section~\ref{subsec:verification}) gives $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$.",
     r"The independent reconstruction of Section~\ref{subsec:verification} reports $T_i\le2.62,\ 13.39,\ 18.57$ and the constant $2190$; its proofs are not reproduced here, and we do not claim these values."),
    ("R5", r"The results were checked in three passes, each consisting of an adversarial audit,",
     r"The results were checked in three audited passes (in the project record they are the first, second and fourth passes; the third recorded pass was not audited, and nothing from it is used here), each consisting of an adversarial audit,"),
    ("R6a", r"By Theorem~\ref{thm:H}(b) the essential case is $m\asymp n$.",
     r"By Theorem~\ref{thm:H}(b) what remains open is the case in which both $n$ and $m$ are large; we discuss $m\asymp n$, which contains Problem~\ref{prob:two}."),
    ("R6b", r"through a quantity that degrades exponentially in $m$:",
     r"through a quantity that, numerically, degrades roughly geometrically in $m$:"),
    ("R6c", r"\emph{Cancellation is needed.} Write the degree-order Gram--Schmidt basis of $V$ as $u_j=\sum_{k\ge n}Q_{kj}U_k$. For $m=n$ the coefficient norms $\max_j\sum_k|Q_{kj}|$ grow with $n$, roughly like $n^{1/2}$ in the range computed:",
     r"\emph{Cancellation appears to be needed (numerical evidence).} Write the degree-order Gram--Schmidt basis of $V$ as $u_j=\sum_{k\ge n}Q_{kj}U_k$. For $m=n$ the coefficient norms $\max_j\sum_k|Q_{kj}|$ were computed only for $n=32$ and $n=64$; they increase by factors between $1.29$ and $1.39$, which is compatible with growth like $n^{1/2}$ but does not determine a rate:"),
    ("R6d", r"(the mean of $|Q_{n+j,j}|^2$ is between $0.01$ and $0.15$)",
     r"(the mean of $|Q_{n+j,j}|^2$ is between $0.007$ and $0.153$)"),
    ("R6e", r"is off by a factor that grows with $n$, and a proof for $m\asymp n$ must use cancellation in",
     r"is off by a factor that increases from $n=32$ to $n=64$; if this persists, a proof for $m\asymp n$ has to use cancellation in"),
    ("R6f", r"So the method of Proposition~\ref{prop:HDm} cannot be uniform in $m$, and neither can the bound through $\lambda_{\min}(G)$ above the switching point.",
     r"So, numerically, neither the method of Proposition~\ref{prop:HDm} nor the bound through $\lambda_{\min}(G)$ above the switching point gives a constant uniform in $m$."),
    ("R7a", r"gives $C\le649.49$", r"gives $C\le649.50$"),
    ("R7b", r"are at most $0.560$ and $2.054$", r"are at most $0.561$ and $2.055$"),
    ("R7c", r"$\sup_{|t|\le1/3}|r_l|\le1.168$", r"$\sup_{|t|\le1/3}|r_l|\le1.169$"),
    ("R7d", r"numerically the bases of the proofs are bounded on $I$ by $1.69$ for all computed $m\le8$, giving good-pair constants at most $1.50$",
     r"numerically the bases of the proofs are bounded on $I$ by $b_{1.24}=1.6912$ for all computed $m\le8$, giving good-pair constants at most $1.503$"),
    ("R7e", r"the corresponding good-pair constants are at most $1.50$.",
     r"since the Chebyshev block itself comes close to $b_{1.24}$, the corresponding good-pair constants are at most $b_{1.24}(m_{1.24}M_{1.24})^{1/4}<1.503$."),
]

if __name__ == "__main__":
    src = open(SRC).read()
    lines = []
    ok = True
    for fid, old, new in FIXES:
        c = src.count(old)
        lines.append(f"{fid}: occurrences of old text in main.tex = {c}")
        ok &= c == 1
    fixed = src
    for fid, old, new in FIXES:
        fixed = fixed.replace(old, new, 1)
    for fid, old, new in FIXES:
        if new not in fixed:
            ok = False
            lines.append(f"{fid}: new text missing after applying all fixes")
    d = "/tmp/pa1v3fix"
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    open(os.path.join(d, "main.tex"), "w").write(fixed)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                           capture_output=True, text=True)
    log = open(os.path.join(d, "main.log"), errors="replace").read()
    warn = [l for l in log.splitlines() if ("Warning" in l or "Overfull" in l or "undefined" in l)]
    pages = subprocess.run(["pdfinfo", os.path.join(d, "main.pdf")], capture_output=True, text=True).stdout
    pages = [l for l in pages.splitlines() if l.startswith("Pages")]
    lines.append(f"all old strings unique: {ok}")
    lines.append(f"patched copy: pdflatex exit {r.returncode}; {pages}; warnings/overfull lines: {len(warn)}")
    lines += ["   " + w for w in warn]
    open(os.path.join(HERE, "fix_strings_check.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
