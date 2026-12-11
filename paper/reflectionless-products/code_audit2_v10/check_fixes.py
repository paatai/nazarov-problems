"""Auditor 2 (v10): each old string of the required fixes must occur exactly once in main.tex.
Writes the patched file to the path given as argv[2] (scratch build only)."""
import sys

FIXES = [
    ("R1a",
     r"Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence.",
     r"\onepass\ Let $n\ge2$, $q\in\Omega_n$, $\rho\in\bar\Omega_n$ and $D_\sigma=\rho_\sigma-q_\sigma$, an $n$-periodic sequence."),
    ("R1b",
     r"Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$.",
     r"\onepass\ Let $q$ be an equilibrium for $c$, $n\ge2$, let $s$ be an index, and let $\rho\in\Omega_n$ with $\rho_s=q_s$."),
    ("R1c",
     r"Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$ with",
     r"\onepass\ Let $a_1,\dots,a_M>0$, $\rho_1>\rho_2>\dots>\rho_M$, and $h\in\R^M$ with"),
    ("R1d",
     r"So Lemma~\ref{lem:equilibria}, the comparison principle with Corollaries~\ref{cor:barrier} and~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging}, \ref{lem:logconvex} and~\ref{lem:tworows}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks. Corollaries~\ref{cor:reflection} and~\ref{cor:mergestab} as stated,",
     r"So Lemma~\ref{lem:equilibria}, Corollary~\ref{cor:uniqueness}, Lemmas~\ref{lem:riemann}, \ref{lem:merging} and~\ref{lem:logconvex}, Theorems~\ref{thm:HM}, \ref{thm:stretch} and~\ref{thm:gap}, Corollary~\ref{cor:DG} and Theorem~\ref{thm:NSfalse} were confirmed by both checks; the proofs of Corollary~\ref{cor:uniqueness}, Lemma~\ref{lem:merging} and Theorem~\ref{thm:HM} given here use the comparison principle, Corollary~\ref{cor:barrier} and Lemma~\ref{lem:tworows}, but the reconstruction proved these three statements without them, so they carry no marker. The comparison principle, Corollaries~\ref{cor:barrier}, \ref{cor:reflection} and~\ref{cor:mergestab} and Lemma~\ref{lem:tworows} as stated,"),
    ("R1e",
     r"with a proof confirmed by both checks of the twelfth pass; the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}.",
     r"and both checks of the twelfth pass confirmed these statements: the audit checked the proof given here, and the blind reconstruction proved them by convexity, as in the proof of Theorem~\ref{thm:discreteunique}."),
    ("R1f",
     r"exist and are unique up to translation, and a comparison principle holds (Lemmas~\ref{lem:equilibria} and~\ref{lem:comparison} and Corollary~\ref{cor:uniqueness}).",
     r"exist and are unique up to translation (Lemma~\ref{lem:equilibria} and Corollary~\ref{cor:uniqueness}), and \onepass\ a comparison principle holds (Lemma~\ref{lem:comparison})."),
    ("R2",
     r"a linear lower bound $\kappa_\beta\nu(\{a\})$ for both gaps next to every atom $a$",
     r"a linear lower bound $\kappa_\beta^2\nu(\{a\})/M_\star$ for both gaps next to every atom $a$"),
    ("R3a",
     r"with the sharp constant $\kappa_\beta$ (Lemma~\ref{lem:riemann})",
     r"(Lemma~\ref{lem:riemann}; \onepass\ the constant $\kappa_\beta$ is sharp)"),
    ("R3b",
     r"Lemma~\ref{lem:riemann} is elementary, with a sharp constant.",
     r"Lemma~\ref{lem:riemann} is elementary; \onepass\ its constant is sharp."),
    ("R4",
     r"and it recomputed every suspicious double-precision value with $40$ to $80$ digits",
     r"and it recomputed the worst and a sample of the other suspicious double-precision values with $40$ to $80$ digits"),
    ("R5a",
     r"\onepass\ By Lemma~\ref{lem:unique}, every minimizer of $\cI$ gives a translate of $\nu$",
     r"\newinpaper\ By \onepass\ Lemma~\ref{lem:unique}, every minimizer of $\cI$ gives a translate of $\nu$"),
    ("R5b",
     r"The consequence for product measures in $\R^d$ after Theorem~\ref{thm:NSfalse}, by Theorem~\ref{thm:A}, was added in writing; neither check saw it.",
     r"The consequence for product measures in $\R^d$ after Theorem~\ref{thm:NSfalse}, by Theorem~\ref{thm:A}, and the extension of Theorem~\ref{thm:NSfalse} to every minimizer by Lemma~\ref{lem:unique} were added in writing; neither check saw them."),
]

src = open(sys.argv[1], encoding="utf-8").read()
ok = True
for name, old, new in FIXES:
    k = src.count(old)
    print(f"{name}: old occurs {k} time(s); new occurs {src.count(new)} time(s) before patch")
    ok &= (k == 1)
patched = src
for name, old, new in FIXES:
    patched = patched.replace(old, new, 1)
for name, old, new in FIXES:
    if patched.count(new) != 1:
        ok = False
        print(f"{name}: new string occurs {patched.count(new)} times after patch")
print("ALL OLD STRINGS UNIQUE" if ok else "PROBLEM")
if len(sys.argv) > 2:
    open(sys.argv[2], "w", encoding="utf-8").write(patched)
