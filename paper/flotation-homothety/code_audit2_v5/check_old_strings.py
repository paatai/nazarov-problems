"""Auditor 2, version 5: count the occurrences in main.tex of every Old string proposed in AUDIT_paper_2_v5.md,
and check that each New string does not already occur. Run: python3 check_old_strings.py"""
import hashlib, sys

TEX = "/workspace/paper/flotation-homothety/main.tex"
src = open(TEX, encoding="utf-8").read()
print("main.tex md5", hashlib.md5(src.encode("utf-8")).hexdigest())

FIXES = {
    "R1 (Lemma 7.7 marker)": (
        r"\begin{lemma}[two-scale expansion estimates]\label{lem:twoscale}" "\n" r"Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$",
        r"\begin{lemma}[two-scale expansion estimates]\label{lem:twoscale}" "\n" r"\onepass\ Assume \eqref{eq:SA}, $f\in C^3(\T)$ and $d_3\le\eta_0$, and let $f=f_<+f_>$",
    ),
    "R2 (rule for constants)": (
        r"a constant counts as checked by both if each of them certified it or a smaller constant that implies it.",
        r"a constant counts as checked by both if each of them certified it or a better constant that implies it (a smaller upper bound, or a larger radius).",
    ),
    "R3 (dependence on Lemma 6.2)": (
        r"were checked by both verifications. Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale}, the constants",
        r"were checked by both verifications. Both checks of Proposition~\ref{prop:twoscale} take the identities of Lemma~\ref{lem:chordid2} as proved; these come from the fourth pass, in which only the hostile audit checked them (Lemma~\ref{lem:chordid2} is marked \onepass). Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale}, the constants",
    ),
    "R4a (fixed function, sec 1.4)": (
        r"the multiplier $m_k$ is a fixed function of $k\arcsin\lambda$;",
        r"the multiplier $m_k$ is a function of $k\arcsin\lambda$ that depends on $\lambda$ only through two parameters close to $1$;",
    ),
    "R4b (fixed function, sec 7.4)": (
        r"So on each residue class modulo $4$ the multiplier is a fixed function of $k\beta_0$, and this is what makes an inversion uniform in $\lambda$ possible.",
        r"So on each residue class modulo $4$ the multiplier is a function of $k\beta_0$ that depends on $\lambda$ only through the parameters $\cos\beta_0$ and $\varsigma$, which stay in fixed intervals near $1$ (Step~1 of the proof below); this is what makes an inversion uniform in $\lambda$ possible.",
    ),
    "R5 (gamma_u at kappa = 0.04, 0.08)": (
        r"also gives $\gamma_u\ge1.1\cdot10^{-8}$, $4.5\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.8\cdot10^{-7}$ for $\kappa=0.02$, $0.04$, $0.06$ and $0.08$",
        r"also gives $\gamma_u\ge1.1\cdot10^{-8}$, $4.4\cdot10^{-8}$, $1.0\cdot10^{-7}$ and $1.7\cdot10^{-7}$ for $\kappa=0.02$, $0.04$, $0.06$ and $0.08$",
    ),
    "R6a (K_4 in Remark 7.4, display)": (
        r"+1.2753\,d_1d_3+2.0620\,d_2^2 ,",
        r"+1.2753\,d_1d_3+2.0621\,d_2^2 ,",
    ),
    "R6b (K_4 in Remark 7.4, text)": (
        r"since $2.0620\,d_2^2\le2.0620\lambda_0d_2^2/\lambda$.",
        r"since $2.0621\,d_2^2\le2.0621\lambda_0d_2^2/\lambda$.",
    ),
    "O1 (it gives -> Theorem 1.5(b) gives)": (
        r"Combined with Corollary~\ref{cor:compact} and with \cite[Theorem~1.1]{ANRSY}, it gives the following two corollaries.",
        r"Combined with Corollary~\ref{cor:compact} and with \cite[Theorem~1.1]{ANRSY}, Theorem~\ref{thm:local}(b) gives the following two corollaries.",
    ),
    "O2 (case split in outline)": (
        r"Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies.",
        r"Together these give $\nrm f_{C^2}\le\frac12\nrm f_{C^2}+C'\lambda^2\nrm f_{C^3}$, and Proposition~\ref{prop:Cprime} applies. Proposition~\ref{prop:hf} needs $\lambda\le\sin(\kappa/16)$; for larger $\lambda$ the radius $\Gamma_3\lambda$ of Proposition~\ref{prop:rig3} is bounded below, and that proposition applies.",
    ),
    "O3 (Table 3 marker position)": (
        r"so the constants of Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale} and of Proposition~\ref{prop:twoscale} were checked only by these two computations \onepass.}",
        r"so \onepass\ the constants of Lemmas~\ref{lem:endpoint} and~\ref{lem:twoscale} and of Proposition~\ref{prop:twoscale} were checked only by these two computations.}",
    ),
    "O4 (three failures)": (
        r"the three failures are the two values $2.29935\cdot10^{-7}$ and $0.349066$ of the write-up,",
        r"the three failures are the two values $2.29935\cdot10^{-7}$ and $0.349066$ of the write-up (the second is tested twice, with $C_3=122.24$ and with the enclosed $C_3$),",
    ),
    "O5 (Below C^4 sentence)": (
        r"Below $C^4$ we obtain explicit neighbourhoods that shrink as $D\to\frac12$. The markers",
        r"Below $C^4$ we first obtain explicit neighbourhoods that shrink as $D\to\frac12$ (Theorem~\ref{thm:local3}), and then, in $C^3$, one that does not (Theorem~\ref{thm:uniform3}). The markers",
    ),
    "O6 (fifth version does this)": (
        r"must use the equation at the frequencies $|k|\gtrsim1/\lambda$. The fifth version of this paper does this in $C^3$.",
        r"must use the equation at the frequencies $|k|\gtrsim1/\lambda$. Theorem~\ref{thm:uniform3} below does this in $C^3$.",
    ),
    "O7 ((T2b) pi-periodic)": (
        r"and (T2b) only for $\kappa\le\frac12$ and $\lambda\le\sin(\kappa/16)$ (Proposition~\ref{prop:hf} applied to $G=g'''$)",
        r"and (T2b) only for $\pi$-periodic $g$, $\kappa\le\frac12$ and $\lambda\le\sin(\kappa/16)$ (Proposition~\ref{prop:hf} applied to $G=g'''$)",
    ),
    "O8 (why the identity is tame, sec 1.4)": (
        r"Two more derivatives of this identity, together with derivative formulas for the normal angles of $x^\mp$ (Lemma~\ref{lem:endpoint}), give the tame bound of Theorem~\ref{thm:tame}.",
        r"In the first variation \eqref{eq:firstvar} the radius of curvature appears under the integral, and differentiating that representation of the remainder three times produces fourth derivatives of $h_K$; in the direction $h_K'$ of the rotation the integrand $h_K'(h_K+h_K'')=\frac12(h_K^2+h_K'^2)'$ is exact, and the integral reduces to the values of $h_K^2+h_K'^2$ at the endpoints. Two more derivatives of this identity, together with derivative formulas for the normal angles of $x^\mp$ (Lemma~\ref{lem:endpoint}), give the tame bound of Theorem~\ref{thm:tame}.",
    ),
    "O9a (title order, \\title)": (
        r"uniform local rigidity in \texorpdfstring{$C^3$}{C3} and \texorpdfstring{$C^2$}{C2} limits as the density tends to one half}",
        r"\texorpdfstring{$C^2$}{C2} limits as the density tends to one half, and uniform local rigidity in \texorpdfstring{$C^3$}{C3}}",
    ),
    "O9b (title order, pdftitle)": (
        r"uniform local rigidity in C\textthreesuperior{} and C\texttwosuperior{} limits as the density tends to one half},",
        r"C\texttwosuperior{} limits as the density tends to one half, and uniform local rigidity in C\textthreesuperior{}},",
    ),
}
ok = True
for name, (old, new) in FIXES.items():
    n_old, n_new = src.count(old), src.count(new)
    print(f"{name}: Old occurs {n_old} time(s); New occurs {n_new} time(s)")
    ok &= (n_old == 1 and n_new == 0)
print("all Old strings unique and all New strings absent" if ok else "CHECK FAILED")
if ok and len(sys.argv) > 2 and sys.argv[1] == "--apply":
    patched = src
    for old, new in FIXES.values():
        patched = patched.replace(old, new, 1)
    open(sys.argv[2], "w", encoding="utf-8").write(patched)
    print("patched copy (all required and optional fixes) written to", sys.argv[2])
sys.exit(0 if ok else 1)
