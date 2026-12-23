# Curated by Paata Ivanisvili
# usage: python3 make_fixes.py main.tex out.tex fixes.diff
# Every old text must occur exactly once in main.tex.
import sys
import difflib

src, out, diff = sys.argv[1:4]
t = open(src, encoding='utf8').read()

FIX = []

# M1: novelty wording, sources that were not seen
FIX.append(("M1a", r"""New as far as we know are the constructive proof of Beurling's theorem for arbitrary sequences, the first bound in \eqref{eq:main} together with its sharpness in the sense of (b) and (c), Theorem~\ref{thm:two} with its explicit threshold, the lower bound in Theorem~\ref{thm:lower}, and the rate in Theorem~\ref{thm:degrees}.""",
r"""\emph{What we have not found.} We have not found the following in the literature: a constructive proof of Beurling's theorem for arbitrary sequences, the first bound in \eqref{eq:main} and its sharpness in the sense of (b) and (c), Theorem~\ref{thm:two} with its explicit threshold, the lower bound in Theorem~\ref{thm:lower}, and the rate in Theorem~\ref{thm:degrees}. But we have not seen all works on functions of this kind that are quoted in \cite{BNS}, and some of these statements may be contained there. This concerns in particular Beurling's lectures \cite{Beu}, where a section has the title ``Two remarks on the Bernstein class'', Bernstein's book \cite{Ber2}, and Mergelyan's memoir \cite[Chapter~VII]{Mer}. The estimate that can be extracted from Beurling's proof is not written out in \cite{BNS}, and we have not compared it with \eqref{eq:main}."""))
FIX.append(("M1b", r"""What is new in Theorem~\ref{thm:upper} is the proof, which does not use derivatives and starts from an inequality that holds for all sequences.""",
r"""Our proof of Theorem~\ref{thm:upper} is different: it does not use derivatives and starts from an inequality that holds for all sequences."""))
FIX.append(("M1c", r"""\bibitem{Beu}
A.~Beurling,""",
r"""\bibitem{Ber2}
S.~Bernstein, \emph{Le\c{c}ons sur les propri\'et\'es extr\'emales et la meilleure approximation des fonctions analytiques d'une variable r\'eelle}, Gauthier-Villars, Paris, 1926.

\bibitem{Beu}
A.~Beurling,"""))
FIX.append(("M1d", r"""\bibitem{Nad}
N.~Nadirashvili,""",
r"""\bibitem{Mer}
S.~N.~Mergelyan, \emph{Some questions of the constructive theory of functions}, Trudy Mat. Inst. Steklov. \textbf{37} (1951), 3--91 (Russian).

\bibitem{Nad}
N.~Nadirashvili,"""))

# m1: Beurling's theorem in the sources
FIX.append(("m1", r"""The theorem quoted above is a special case of a theorem of Beurling \cite[pp.~396--403]{Beu}, in which polynomials are replaced by functions that are analytic on one side of the interval; a proof is in Koosis' book \cite[Sections~VII.B.2--3]{Koo}. The truncated sequence $\min(\lambda_n,n)$ occurs there.""",
r"""According to \cite[Section~6.1]{BNS}, the theorem quoted above is a special case of a theorem of Beurling \cite[pp.~396--403]{Beu}. Koosis' book \cite[Sections~VII.B.2--3]{Koo} contains a proof of the ``if'' part of the general theorem, in which polynomials are replaced by functions that are analytic on one side of the interval. The truncation that leads from $\lambda_n$ to $\min(\lambda_n,n)$ occurs there."""))

# m2: hypotheses in the abstract
FIX.append(("m2", r"""of a continuous function $f$ by polynomials of degree at most $n$. A theorem of Beurling says""",
r"""of a continuous function $f$ on $[-1,1]$ by polynomials of degree at most $n$, and let $1\ge e_n\downarrow0$. A theorem of Beurling says"""))

# m3: the second part is not constructive
FIX.append(("m3", r"""Then we prove an inequality between the measures of two level sets of $f$, again for arbitrary sequences.""",
r"""Then we use potential theory to prove an inequality between the measures of two level sets of $f$, again for arbitrary sequences."""))

# m4: Theorem A needs also Theorem 1(a)
FIX.append(("m4", r"""Theorem~\ref{thm:two} implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees}), and for regular sequences""",
r"""Theorem~\ref{thm:two}, together with Theorem~\ref{thm:all}(a), implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees} and Corollary~\ref{cor:thmA}), and for regular sequences"""))

# m5: credit for regular sequences
FIX.append(("m5", r"""Mandelbrojt \cite{Man} proved the corresponding theorem for Fourier series""",
r"""Mandelbrojt \cite{Man}, who quotes earlier results of de la Vall\'ee Poussin and of Bernstein \cite{Ber2}, proved the corresponding theorem for Fourier series"""))

# m6: "It is known" without reference
FIX.append(("m6", r"""We also need a version for the circle. It is known; we include a short proof.""",
r"""We also need a version for the circle. Inequalities of this form are known; we include a short proof."""))

# m7: the comparison lemma of the source concerns the interval
FIX.append(("m7", r"""Theorem~\ref{thm:two}(a) is a quantitative form of the comparison lemma of \cite[Section~3]{BNS}. That lemma says""",
r"""Theorem~\ref{thm:two}(a) is a quantitative form, on the circle, of the comparison lemma of \cite[Section~3]{BNS} (for the interval see Section~\ref{s:interval}). That lemma says"""))

s = t
for name, old, new in FIX:
    c = t.count(old)
    if c != 1:
        print("PROBLEM", name, "occurs", c, "times in the original")
    if s.count(old) != 1:
        print("PROBLEM", name, "occurs", s.count(old), "times in the partially changed text")
    s = s.replace(old, new)
open(out, 'w', encoding='utf8').write(s)
d = difflib.unified_diff(t.splitlines(True), s.splitlines(True), 'a/main.tex', 'b/main.tex', n=3)
open(diff, 'w', encoding='utf8').write(''.join(d))
print(len(FIX), "replacements")
