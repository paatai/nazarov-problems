# Curated by Paata Ivanisvili
"""Audit 1.  OPTIONAL strengthening of Proposition 1.3(b): the same proof gives c_p >= (2/pi)^{4-3p}, not only T_p.
To be applied AFTER apply_fixes.py (or after fixes.diff).   usage: python3 apply_optional.py IN.tex OUT.tex"""
import sys

OPTIONAL = [
("O1", r"""\textup{(b)} $T_p\ge(2/\pi)^{4-3p}$ for $1<p\le\frac43$.""", r"""\textup{(b)} $T_p\ge c_p\ge(2/\pi)^{4-3p}$ for $1<p\le\frac43$."""),
("O2", r"""\E|Tg|^q\le\Bigl(\frac\pi2\Bigr)^{q-4}\E|g|^q\qquad(q\ge4,\ g\colon\Om_n\to\R).""",
 r"""|\E g|^q+\Bigl(\frac2\pi\Bigr)^{q-4}\E|Tg|^q\le\E|g|^q\qquad(q\ge4,\ g\colon\Om_n\to\R)."""),
("O3", r"""For $q=4$ this follows from Theorem~\ref{thm:quartic}. Let $q>4$""", r"""For $q=4$ this is Theorem~\ref{thm:quartic}. Let $q>4$"""),
("O4", r"""$|Tg|\le|Tg_0|+|Tg_1|\le|Tg_0|+\frac\pi2\lambda$. By Theorem~\ref{thm:quartic} for $g_0$,""",
 r"""$|Tg|\le|Tg_0|+|Tg_1|\le|Tg_0|+\frac\pi2\lambda$. Also $|\E g|\le|\E g_0|+\lambda$. By Theorem~\ref{thm:quartic} for $g_0$,"""),
("O5", r"""\E\bigl(|Tg|-\tfrac\pi2\lambda\bigr)_+^4\le\E|Tg_0|^4\le\E g_0^4=\E(|g|-\lambda)_+^4 .""",
 r"""(|\E g|-\lambda)_+^4+\E\bigl(|Tg|-\tfrac\pi2\lambda\bigr)_+^4\le(\E g_0)^4+\E|Tg_0|^4\le\E g_0^4=\E(|g|-\lambda)_+^4 ."""),
("O6", r"""With $c=\frac\pi2$ on the left side and $c=1$ on the right side we obtain \eqref{eq:qabove4}.""",
 r"""With $c=\frac\pi2$ for $|Tg|$ and $c=1$ for $|\E g|$ and $|g|$ we obtain \eqref{eq:qabove4}."""),
("O7", r"""Let $f\colon\Om_n\to\R$ with $\E f=0$, not identically $0$, and put $\psi=|f|^{p-2}f$ as before. Then $f\psi=|\psi|^q=|f|^p$. By Lemma~\ref{lem:duality}, H\"older's inequality and \eqref{eq:qabove4},
\[
\E|f|^p=\E\nabla f\cdot T\psi\le\|\nabla f\|_p\,\|T\psi\|_q\le\Bigl(\frac\pi2\Bigr)^{1-4/q}\|\nabla f\|_p\,\bigl(\E|f|^p\bigr)^{1/q} .
\]
We divide by $(\E|f|^p)^{1/q}$ and raise the result to the power $p$. Since $p\bigl(1-\frac4q\bigr)=p-4(p-1)=4-3p$, we get $\E|f|^p\le(\pi/2)^{4-3p}\,\E|\nabla f|^p$. For general $f$ we apply this to $f-\E f$.\qed""",
 r"""Let $f\colon\Om_n\to\R$ be not identically $0$, and put $\psi=|f|^{p-2}f$ as before, so that $f\psi=|\psi|^q=|f|^p$. Let $\varrho=(\frac\pi2)^{1-4/q}$, so that $\varrho^{-q}=(\frac2\pi)^{q-4}$. By Lemma~\ref{lem:duality}, H\"older's inequality as in \eqref{eq:holder} and \eqref{eq:qabove4},
\[
\E|f|^p\le\bigl(|\E f|^p+\varrho^p\,\E|\nabla f|^p\bigr)^{1/p}\bigl(|\E\psi|^q+\varrho^{-q}\,\E|T\psi|^q\bigr)^{1/q}\le\bigl(|\E f|^p+\varrho^p\,\E|\nabla f|^p\bigr)^{1/p}\bigl(\E|f|^p\bigr)^{1/q} .
\]
We divide by $(\E|f|^p)^{1/q}$ and raise the result to the power $p$. Since $p\bigl(1-\frac4q\bigr)=p-4(p-1)=4-3p$, we get $\E|f|^p-|\E f|^p\le(\pi/2)^{4-3p}\,\E|\nabla f|^p$, that is, $c_p\ge(2/\pi)^{4-3p}$. By \eqref{eq:trivial}, $T_p\ge c_p$.\qed"""),
]

if __name__ == "__main__":
    t = open(sys.argv[1], encoding="utf-8").read()
    for name, old, new in OPTIONAL:
        assert t.count(old) == 1, (name, t.count(old))
        t = t.replace(old, new)
    open(sys.argv[2], "w", encoding="utf-8").write(t)
    print(len(OPTIONAL), "optional replacements applied; every old text occurred exactly once")
