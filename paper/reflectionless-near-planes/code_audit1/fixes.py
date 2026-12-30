# Curated by Paata Ivanisvili
# N045, paper audit 1 of "Reflectionless measures near planes" (version 1.0).
# Applies the corrections of n045K_AUDIT_paper_1.md to a COPY of main.tex.
# usage: python3 fixes.py <path to main.tex> <path of the corrected copy> [ids to leave out]
import hashlib
import sys

MD5 = "27d3f4fc45f67134788596640769d00f"

F = []  # (issue, name, old text, new text)

# ---------------------------------------------------------------- issue 1
F.append(("1", "1a: Section 1.1, state of the two conjectures; range of [CI]; assumption of [PT15]",
r"""conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The answer to the question of Jaye and Nazarov is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s\le\frac43$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}. For the other $s$ it is open.""",
r"""conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The second conjecture, and with it the first one, is known for $0<s<1$ \cite{MPV05}, for $d-1<s<d$ \cite{JNRT20}, and for all non-integer $s\in(1,d)$ with $\min(s,d-s)\le14$ or $d\le58$ \cite{SQ}. For most of the other pairs $(s,d)$ both are open. These results do not answer the question of Jaye and Nazarov; what they say about it is explained after Corollary~\ref{cor:doubling}. The answer to this question is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}, where it is assumed that the $s$-Riesz transform is bounded on $L^2(\nu)$ (for nice reflectionless measures this is always so, see after Corollary~\ref{cor:doubling}). For the other $s$ it is open."""))

F.append(("1", "1b: after Corollary 1.3, for which pairs (1.5) can hold",
r"""are false, see Section~\ref{sec:remarks}. The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, then there is a random reflectionless measure""",
r"""are false, see Section~\ref{sec:remarks}.

\emph{For which pairs can \eqref{eq:recurrent} hold?} Let $\nu\ne0$ be a nice reflectionless measure. Its truncated $s$-Riesz transforms, suitably normalized at infinity, are uniformly bounded \cite[Lemma~7.1]{JN18}. So the $s$-Riesz transform is bounded on $L^2(\nu)$, by the $T(1)$ theorem of Nazarov, Treil and Volberg \cite{NTV03}. If $\min(s,d-s)\le14$ or $d\le58$, it follows by \cite[Theorems~1.2 and~1.8(a)]{SQ} that the integral in \eqref{eq:recurrent} is finite for $\nu$-almost every $z$. Hence for these pairs no nice reflectionless measure satisfies \eqref{eq:recurrent}, and Corollary~\ref{cor:doubling} is empty. It restricts a possible counterexample to the question of Jaye and Nazarov only if $d\ge59$ and $14<s<d-14$. For Theorems~\ref{thm:planes} and~\ref{thm:light} there is no such restriction.

The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, which again is possible only if $d\ge59$ and $14<s<d-14$ \cite{SQ}, then there is a random reflectionless measure"""))

F.append(("1", "1c: Section 1.4, what the results say",
r"""They restrict a possible counterexample $\nu$. If \eqref{eq:recurrent} holds, then $\nu$ is doubling,""",
r"""They restrict a possible counterexample $\nu$. If \eqref{eq:recurrent} holds, which is possible only if $d\ge59$ and $14<s<d-14$ (Section~\ref{ss:results}), then $\nu$ is doubling,"""))

F.append(("1", "1d: new reference JNRT20",
r"""\bibitem{MPV05} J.~Mateu,""",
r"""\bibitem{JNRT20} B.~Jaye, F.~Nazarov, M.~C.~Reguera and X.~Tolsa, \emph{The Riesz transform of codimension smaller than one and the Wolff energy}, Mem. Amer. Math. Soc. \textbf{266} (2020), no.~1293; arXiv:1602.02821.
\bibitem{MPV05} J.~Mateu,"""))

F.append(("1", "1e: new reference NTV03",
r"""\bibitem{Pat76} S.~J.~Patterson,""",
r"""\bibitem{NTV03} F.~Nazarov, S.~Treil and A.~Volberg, \emph{The $Tb$-theorem on non-homogeneous spaces}, Acta Math. \textbf{190} (2003), no.~2, 151--239.
\bibitem{Pat76} S.~J.~Patterson,"""))

F.append(("1", "1f: new reference SQ",
r"""(\path{paper/reflectionless-all-dimensions/main.pdf} in the same repository).
""",
r"""(\path{paper/reflectionless-all-dimensions/main.pdf} in the same repository).
\bibitem{SQ} Curated by Paata Ivanisvili, \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one}, companion paper, 2026 (\path{paper/square-function-riesz-all-odd-kernels/main.pdf} in the same repository).
"""))

# ---------------------------------------------------------------- issue 2
F.append(("2", "2: abstract, the sentence on doubling",
r"""Hence a reflectionless measure for which the integral of the squared density with respect to $dr/r$ diverges at almost every point is doubling, with a constant that depends only on $s$ and $d$.""",
r"""Hence such a measure is doubling, with a constant that depends only on $s$ and $d$, if the integral of its squared density with respect to $dr/r$ diverges at almost every point; by earlier results this is possible only for $d\ge59$."""))

# ---------------------------------------------------------------- issue 3
F.append(("3", "3a: Lemma 6.2, the vectors a_j depend on R",
r"""and $\supp Y\subset B(0,\frac R2)$ this says, after division by $h_j^2$, that with constant vectors $a_j$
""",
r"""and $\supp Y\subset B(0,\frac R2)$, $R\ge1$, this says, after division by $h_j^2$, that with constant vectors $a_j$, which depend on $R$,
"""))

F.append(("3", "3b: Lemma 6.2, what a_j contains (Fix 5 of the hostile audit)",
r"""The last inequality follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}.""",
r"""Here $a_j=h_j^{-1}\bigl(c_j^\perp-p_j\int_{|y|>R}J\,d\nu_j\bigr)$, where $c_j^\perp$ is the component of $c_j$ normal to $W_j$ and $p_j$ is the point of $W_j$ nearest to $0$; indeed, the component of $y$ normal to $W_j$ is $h_jv_j(y)+p_j$. This formula gives no bound for $a_j$ that is uniform in $j$; such a bound will follow from \eqref{eq:veq}. The inequality for $b_j$ follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}."""))

F.append(("3", "3c: Lemma 6.2(i), constants in the bound for a_j",
r"""$|a_j|\le C(\cD(q_0+1)^{1/2}+1)$, and with the inequality before, $|a_j|^2\le C\mathsf a(q_0+3)+C$.""",
r"""for $q\ge q_0$ we get $|a_j|\le C\cD(q_0+1)^{1/2}+C_q$, because by \eqref{eq:vL2} the pairs with $|x-y|>1$ contribute at most $C+C\int_{B_R}(1+|y|)^{-s-1}|v_j|\,d\nu_j\le CR$. With the same $R$ we have, as before, $\cD(q_0+1)\le C\mathsf a(q_0+3)+C_q(1+|a_j|)$. Hence $|a_j|^2\le C\mathsf a(q_0+3)+C_q$."""))

# ---------------------------------------------------------------- issue 4
F.append(("4", "4: Section 1.4, earlier results",
r"""For $1<s<d-1$ we know no earlier result on places at which a reflectionless measure is light, on the behaviour near planes, or on doubling. Jaye and Nazarov proved several general facts on reflectionless measures: weak limits, nowhere dense supports, and bounds at places at which the field of the outer masses is large \cite{JN18}. In \cite{RA} it is shown""",
r"""For non-integer $s\in(1,d-1)$ we know no earlier result on the behaviour of reflectionless measures near planes or on doubling. (For integers $s$ see the preprint of Chen, Liu and Liu \cite{CLL}: a nice reflectionless measure that agrees with a flat measure outside of a ball is flat.) Jaye and Nazarov proved several general facts on reflectionless measures. They studied weak limits, and they showed that the field of the outer masses is small at a point of the support near which the measure is light \cite[Section~8 and Lemma~6.4]{JN18}; for $s\le d-1$ the support is nowhere dense \cite[Section~9.2]{JN19}. In \cite{RA} it is shown"""))

F.append(("4", "4b: new reference CLL",
r"""\bibitem{ENV14} V.~Eiderman,""",
r"""\bibitem{CLL} L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, unrefereed preprint, arXiv:2609.32179 (2026).
\bibitem{ENV14} V.~Eiderman,"""))

F.append(("4", "4c: reference JN18, which numbers are quoted",
r"""no.~2, 599--638; arXiv:1409.8556.""",
r"""no.~2, 599--638; arXiv:1409.8556. (Numbers refer to the arXiv version.)"""))

# ---------------------------------------------------------------- issue 5
F.append(("5", "5: Section 1.4, credits for the tools",
r"""The heights over a plane are treated by the usual scheme of improvement of flatness. New, as far as we can tell, are Theorem~\ref{thm:energy}, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the entropy argument in Section~\ref{sec:flat}, the treatment""",
r"""The heights over a plane are treated by the usual scheme of improvement of flatness. That the component of $K$ normal to a plane gives a positive energy for the heights, and that the limit of the normalized heights solves an equation with a fractional Laplacian, was used for integers $s$ in \cite{UR26,CB}; a similar blow-up is in \cite[Section~11]{JNT18}. The inequality \eqref{eq:posdef}, the stress tensor of the small scales and the bound for its rank are from \cite[Lemma~2.3 and Section~3]{CB}, where all balls of the same radius have comparable masses. The tidal matrix of the distant masses was used in \cite[Theorem~1.5]{RA} and \cite[Lemma~4.2]{CB}. The stationary chain of cubes in Section~\ref{sec:flat} is a CP-chain in the sense of Furstenberg \cite{Fur08}, extended by the masses outside of the cube, and that a local dimension is an average of entropies is well known, see Hochman and Shmerkin \cite[Sections~4 and~7]{HS12}. New, as far as we can tell, are Theorem~\ref{thm:energy}, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the use of the chain of cubes for a bound on the number of scales that are not flat, the treatment"""))

F.append(("5", "5b: new references Fur08, HS12",
r"""\bibitem{JN13} B.~Jaye""",
r"""\bibitem{Fur08} H.~Furstenberg, \emph{Ergodic fractal measures and dimension conservation}, Ergodic Theory Dynam. Systems \textbf{28} (2008), no.~2, 405--422.
\bibitem{HS12} M.~Hochman and P.~Shmerkin, \emph{Local entropy averages and projections of fractal measures}, Ann. of Math. (2) \textbf{175} (2012), no.~3, 1001--1059; arXiv:0910.1956.
\bibitem{JN13} B.~Jaye"""))

F.append(("5", "5c: new reference UR26",
r"""\bibitem{Wei99} G.~S.~Weiss,""",
r"""\bibitem{UR26} \emph{Riesz transforms and uniform rectifiability in higher codimension}, unrefereed preprint dated 24 September 2026, released 6 October 2026, DOI 10.83295/x64v-efgw.
\bibitem{Wei99} G.~S.~Weiss,"""))

F.append(("5", "5d: new reference JNT18",
r"""\bibitem{MPV05} J.~Mateu,""",
r"""\bibitem{JNT18} B.~Jaye, F.~Nazarov and X.~Tolsa, \emph{The measures with an associated square function operator bounded in $L^2$}, Adv. Math. \textbf{339} (2018), 60--112; arXiv:1612.04754.
\bibitem{MPV05} J.~Mateu,"""))

# ---------------------------------------------------------------- issue 6
F.append(("6", "6: Section 3.2, the metric is invariant under orthogonal maps",
r"""is a compact metrizable space; $\sfd$ is a fixed metric on it.""",
r"""is a compact metrizable space; $\sfd$ is a fixed metric on it that is invariant under the orthogonal maps of $\R^d$ (from any metric $\sfd_0$ we get such a metric as the maximum of $\sfd_0(OS,OS')$ over the orthogonal maps $O$)."""))

# ---------------------------------------------------------------- issue 7
F.append(("7", "7: Section 1.3, source of the example on a half-space",
r"""the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure.
""",
r"""the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure, see \cite[Section~7.4]{RA}.
"""))

# ---------------------------------------------------------------- issue 8
F.append(("8", "8: display (6.3), the number stands on a line of its own",
r"""J(y)v_j(y)\bigr]d\nu_j(y),\qquad|b_j(x)|\le C(|v_j(x)|+|x|)\ \text{ for }|x|\le\tfrac R2 .
\end{split}""",
r"""J(y)v_j(y)\bigr]d\nu_j(y),\\
&|b_j(x)|\le C(|v_j(x)|+|x|)\quad\text{for }|x|\le\tfrac R2 .
\end{split}"""))


def main():
    src, dst = sys.argv[1], sys.argv[2]
    skip = set(sys.argv[3:])
    raw = open(src, "rb").read()
    md5 = hashlib.md5(raw).hexdigest()
    assert md5 == MD5, "another version of main.tex: " + md5
    t = raw.decode("utf-8")
    for issue, name, old, new in F:
        if issue in skip:
            print("left out  ", name)
            continue
        n = t.count(old)
        assert n == 1, "%s: found %d times" % (name, n)
        line = t[: t.index(old)].count("\n") + 1
        t = t.replace(old, new)
        print("applied   line %4d (running)  %s" % (line, name))
    open(dst, "w", encoding="utf-8").write(t)
    print("md5 of the corrected copy:", hashlib.md5(t.encode("utf-8")).hexdigest())


main()
