"""Paper audit 2 (version 4): check that every Old string of the required fixes (R1-R7) and of the optional
suggestions with Old/New (O1-O5) occurs exactly once in main.tex, apply the required fixes in order to a copy in
/tmp/a2v4_fix/ (main.tex itself is not touched), and report.

Run: python3 fixes_check.py ; then build /tmp/a2v4_fix/main.tex with four pdflatex passes.
"""
import hashlib
import os

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'main.tex')
DST = '/tmp/a2v4_fix/main.tex'

REQUIRED = [
    ("R1",
     r"A $C^3$ neighbourhood that does not shrink would follow from a tame estimate for the third derivative of the nonlinear remainder, which remains open.",
     r"A $C^3$ neighbourhood that does not shrink would follow from an open tame estimate for the third derivative of the nonlinear remainder together with two further estimates that were only sketched."),
    ("R2",
     r"which we could not prove (Problem~\ref{prob:tame} and Remark~\ref{rem:conditional}).",
     r"which we could not prove, together with two further estimates that were only sketched (Problem~\ref{prob:tame} and Remark~\ref{rem:conditional})."),
    ("R3",
     r"Uniform $C^3$ rigidity remains conditional on the tame estimate of Problem~\ref{prob:tame} (Remark~\ref{rem:conditional}).",
     r"Uniform $C^3$ rigidity remains conditional on the tame estimate of Problem~\ref{prob:tame} and on the hypotheses (T1) and (T2b) of Remark~\ref{rem:conditional}, which were only sketched."),
    ("R4",
     r"Section~\ref{ss:obstruction} shows that such a result must use the equation at frequencies $|k|\gtrsim1/\lambda$.",
     r"Section~\ref{ss:obstruction} gives an obstruction at the quadratic level which indicates, heuristically, that such a result must use the equation at frequencies $|k|\gtrsim1/\lambda$."),
    ("R5",
     r"computes the quadratic part of $\Phi_\lambda$ at the disc and shows that a uniform $C^3$ result cannot be obtained by estimating the remainder through the output of the expansion step alone.",
     r"computes the quadratic part of $\Phi_\lambda$ at the disc and gives an obstruction, at the quadratic level, to obtaining a uniform $C^3$ result by estimating the remainder through the output of the expansion step alone."),
    ("R6",
     r"and $\xi_3'\le15.9295$ (computed from the unrounded enclosures); for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$.",
     r"and $\xi_3'\le15.9295$; for $\lambda_0=\frac12$ it gives $7.0782$, $1.9090$, $16.2878$ and $\xi_3'\le27.9884$. Both bounds for $\xi_3'$ are computed from the unrounded enclosures."),
    ("R7",
     r"with $\eta_0=\frac1{100}$; upper bounds are rounded up.",
     r"with $\eta_0=\frac1{100}$; upper bounds are rounded up from enclosures computed with unrounded intermediate values, so a product of rounded entries can slightly exceed the entry it bounds (for instance $C_SA_4'$ for $\lambda_0=\frac25$)."),
]

OPTIONAL = [
    ("O1",
     r"The markers \onepass\ and \numerical\ are explained in Section~\ref{ss:verification}.",
     r"The markers \onepass, \newinpaper\ and \numerical\ are explained in Section~\ref{ss:verification}."),
    ("O2",
     r"its diagonal part $f\,f(\cdot+\frac\pi2)-\frac12f'(\cdot+\frac\pi2)^2$ is the quadratic part of $\Phi_0(1+f)$.",
     r"half of its diagonal part, $f\,f(\cdot+\frac\pi2)-\frac12f'(\cdot+\frac\pi2)^2$, is the quadratic part of $\Phi_0(1+f)$."),
    ("O3",
     r"so the reason for the $\lambda$-average in Problem~\ref{prob:tame} is tameness and not regularity;",
     r"so the reason for working with $\Phi_\lambda$ rather than $\Phi_0$ in Problem~\ref{prob:tame} is tameness and not regularity;"),
    ("O4",
     r"which saw the statements of Theorem~\ref{thm:local3}(a)--(b), of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$, and of the fact",
     r"which saw the statements of Theorem~\ref{thm:local3}(a)--(b) (with the normalised form of Proposition~\ref{prop:rig3} for $\lambda_0=\frac25$), of Lemma~\ref{lem:E3} with the constants $1.635$ and $1.703$ and the claim that the order $\lambda$ cannot be improved, and of the fact"),
    ("O5",
     r"Proposition~\ref{prop:obstruction}(iv) and Problem~\ref{prob:tame} are evidence only",
     r"Proposition~\ref{prop:obstruction}(iv) and after Problem~\ref{prob:tame} are evidence only"),
]

text = open(SRC, encoding='utf-8').read()
print("main.tex md5:", hashlib.md5(text.encode('utf-8')).hexdigest())
ok = True
for tag, old, new in REQUIRED + OPTIONAL:
    n = text.count(old)
    print(f"{tag}: Old occurs {n} time(s) in main.tex; New occurs {text.count(new)} time(s)")
    ok &= (n == 1)
patched = text
for tag, old, new in REQUIRED:
    n = patched.count(old)
    if n != 1:
        print(f"{tag}: Old occurs {n} times in the partially patched text")
        ok = False
        continue
    patched = patched.replace(old, new)
both = patched
for tag, old, new in OPTIONAL:
    if both.count(old) != 1:
        print(f"{tag}: Old occurs {both.count(old)} times after the required fixes")
        ok = False
        continue
    both = both.replace(old, new)
os.makedirs(os.path.dirname(DST), exist_ok=True)
open(DST, 'w', encoding='utf-8').write(patched)
open(DST.replace('main.tex', 'main_with_optional.tex'), 'w', encoding='utf-8').write(both)
print("all Old strings unique and non-overlapping (required, then optional):", ok)
print("patched copy (required fixes only):", DST, "md5", hashlib.md5(patched.encode('utf-8')).hexdigest())
