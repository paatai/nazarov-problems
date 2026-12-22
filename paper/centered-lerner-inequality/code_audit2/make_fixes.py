# Curated by Paata Ivanisvili
# Paper audit 2: applies the proposed replacements to a copy of main.tex.
# usage: python3 make_fixes.py {main|optional|both} <main.tex> <fixed.tex>
# Every old text occurs exactly once in the audited file, and exactly once when it is replaced.
import sys

FIX = []
OPT = []


def fix(tag, old, new, where=FIX):
    where.append((tag, old, new))


# m1: the uniformity in K for n = 2 follows from Zbarsky's Theorem 1 by compactness
fix("m1",
    r"Theorem~\ref{thm:main} shows this for $n=2$. For $n=1$ there is nothing to show,",
    r"Theorem~\ref{thm:main} shows this for $n=2$. It also follows from his theorem by compactness: if $K_0\subset K\subset(1+\eta)K_0$, then $M_Kf\ge(1+\eta)^{-n}M_{K_0}f$ and $M_{K_0}f\ge(1+\eta)^{-n}M_Kf$. "
    r"So the best constant in \eqref{eq:lerner} is a continuous function of $K$. It does not change under linear maps, and modulo linear maps the symmetric convex bodies in $\R^n$ form a compact space. For $n=1$ there is nothing to show,")
fix("m1",
    r"This is known from work of P\'erez L\'azaro and of Zbarsky, for $n=2$ with a constant that depends on $K$.",
    r"This is known from work of P\'erez L\'azaro and of Zbarsky.")
# m1 (n = 2) and m1' (exponents close to 1 were known): the list of new results
fix("m1",
    r"the following is new: Theorem~\ref{thm:main} for $n\ge3$, the uniformity in $K$ for $n=2$, Theorem~\ref{thm:sets}, and Propositions~\ref{prop:general}(b), \ref{prop:product} and~\ref{prop:cylinder}.",
    r"the following is new: Theorem~\ref{thm:main} for $n\ge3$ (only exponents close to $1$ were covered before), Theorem~\ref{thm:sets}, and Propositions~\ref{prop:general}(b), \ref{prop:product} and~\ref{prop:cylinder}.")

# m2: related lower bounds
fix("m2",
    "Sets with a prescribed average of $f$, together with a covering lemma, are used in \\cite{IJN17,Zb}.\n",
    "Sets with a prescribed average of $f$, together with a covering lemma, are used in \\cite{IJN17,Zb}.\n\n"
    r"\emph{Other maximal operators.} Melas, Nikolidakis and Stavropoulos \cite{MNS} found sharp local lower bounds for dyadic maximal operators. "
    r"Pan and Dong \cite{PD} extended Lerner's inequality for the uncentered operator to a class of metric measure spaces. "
    r"Lerner \cite[Theorem~1.1]{Le26} proved that $|\{\mathcal M\one_E>\lambda\}|\ge\bigl(1+c_n\frac{1-\lambda}\lambda\bigr)|E|$ with some $c_n>0$ for $0<\lambda<1$ and all subsets $E$ of a cube $Q$ with $0<|E|\le\lambda|Q|$, "
    r"where $\mathcal M$ is the uncentered maximal operator over the cubes contained in $Q$. "
    r"Theorem~\ref{thm:sets} is an estimate of this kind for the iterates of $M_K$."
    "\n")
fix("m2",
    "\\bibitem{LV}\n",
    r"""\bibitem{Le26}
A.~K.~Lerner, \emph{On an improved restricted reverse weak-type bound for the maximal operator}, Bull. Lond. Math. Soc. \textbf{58} (2026), no.~6, Paper No.~e70419; arXiv:2601.19272.

\bibitem{LV}
""")
fix("m2",
    "\\bibitem{PL}\n",
    r"""\bibitem{MNS}
A.~D.~Melas, E.~N.~Nikolidakis and Th.~Stavropoulos, \emph{Sharp local lower $L^p$-bounds for dyadic-like maximal operators}, Proc. Amer. Math. Soc. \textbf{141} (2013), no.~9, 3171--3181.

\bibitem{PD}
W.-Y.~Pan and X.-H.~Dong, \emph{Lower bounds for uncentered maximal functions on metric measure space}, preprint, 2022, arXiv:2210.00526.

\bibitem{PL}
""")

# m3: direct references for the results attributed to Fiorenza and Koosis; the limit of the iterates for n <= 2
fix("m3",
    r"For $n\le2$ this was observed before by Fiorenza; see \cite[Remark~2.3]{KM}.",
    r"For $n\le2$ this was observed before by Fiorenza \cite{Fi}; see \cite[Remark~2.3]{KM}.")
fix("m3",
    r"who attribute a version for continuous functions in the plane to Koosis.",
    r"who attribute a version for continuous functions in the plane to Koosis \cite[p.~80]{Koo}. For $n\le2$ the limit is the constant $\|f\|_\infty$; see also Wang and Yan \cite{WY}.")
fix("m3",
    "\\bibitem{IJN13}\n",
    r"""\bibitem{Fi}
A.~Fiorenza, \emph{A note on the spherical maximal function}, Rend. Accad. Sci. Fis. Mat. Napoli (4) \textbf{54} (1987), 77--83.

\bibitem{IJN13}
""")
fix("m3",
    "\\bibitem{Ko}\n",
    r"""\bibitem{Koo}
P.~Koosis, \emph{La plus petite majorante surharmonique et son rapport avec l'existence des fonctions enti\`eres de type exponentiel jouant le r\^ole de multiplicateurs}, Ann. Inst. Fourier (Grenoble) \textbf{33} (1983), no.~1, 67--107.

\bibitem{Ko}
""")
fix("m3",
    "\\bibitem{Wu}\n",
    r"""\bibitem{WY}
Z.~Wang and D.~Yan, \emph{Iterated Hardy--Littlewood maximal function}, J. Univ. Chinese Acad. Sci. \textbf{35} (2018), no.~4, 433--437.

\bibitem{Wu}
""")

# m4: the remark after Lemma 3.1: psi has to be even, and both inequalities hold for almost every x
fix("m4",
    r"The number $S_J(x)$ is the expected number of visits to $E$ at the times $0,1,\dots,J$ of a random walk that starts at $x$ and has independent steps with density $\psi$. The probability of at least one visit is at least $S_J(x)/H$ by the strong Markov property, and for almost every $x$ it is at most $M^J\one_E(x)$.",
    r"If $\psi$ is even, then $S_J(x)$ is the expected number of visits to $E$ at the times $0,1,\dots,J$ of a random walk that starts at $x$ and has independent steps with density $\psi$. For almost every $x$ the probability of at least one visit is at least $S_J(x)/H$, by the strong Markov property, and at most $M^J\one_E(x)$.")

# m5: proof of the bound N <= C(n) Lambda^{2/n} stated after Theorem 3
fix("m5",
    r"So the quotient is at least $c_2s^{n-2}=c_2\delta^\gamma$ with some $c_2=c_2(n)>0$.",
    r"So the quotient is at least $c_2s^{n-2}=c_2\delta^\gamma$ with some $c_2=c_2(n)>0$, and $J(n,\delta)=2m\le10\,c_1^{-2}\delta^{-2/n}$.")

# m6: undefined s in the abstract
fix("m6",
    r"random walks with steps uniformly distributed in $sK$, and these are compared",
    r"random walks with steps uniformly distributed in a dilate of $K$, and these are compared")

# m7: the quotation can be checked in the archived copy of the poster
fix("m7",
    r"formerly at \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.",
    r"formerly at \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}; archived copy: \url{https://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.")

# m8: numbers of theorems were taken from the arXiv versions
fix("m8",
    r"\emph{Dimensions one and two.} For $n=1$, Ivanisvili and Zbarsky",
    r"The numbers of theorems and sections in \cite{IJN17,IZ,MS,PL,Zb} are those of the arXiv versions." "\n\n"
    r"\emph{Dimensions one and two.} For $n=1$, Ivanisvili and Zbarsky")

# m9: "center" and "centre" are mixed
fix("m9", r"be an ellipsoid with centre $0$, for example a ball", r"be an ellipsoid with center $0$, for example a ball")
fix("m9", r"Every $x\in F$ is the centre of a set", r"Every $x\in F$ is the center of a set")

# m10: Lemma 8.1 starts with its list and uses v_G without a hypothesis
fix("m10",
    "\\begin{lemma}\\label{lem:v}\n\\begin{enumerate}\n",
    "\\begin{lemma}\\label{lem:v}\nLet $K$, $G$, $M$ and $v_G$ be as above.\n\\begin{enumerate}\n")

# m11 (optional): two different statements are called Proposition 5 and Proposition 5.1
fix("m11", "\\newtheorem{proposition}[lemma]{Proposition}\n", "", OPT)
fix("m11", r"\begin{proposition}[local estimate]\label{prop:local}", r"\begin{lemma}[local estimate]\label{lem:local}", OPT)
fix("m11", r"\end{proposition}", r"\end{lemma}", OPT)
fix("m11", r"By Proposition~\ref{prop:local} the assumption of Lemma", r"By Lemma~\ref{lem:local} the assumption of Lemma", OPT)
fix("m11", r"By Proposition~\ref{prop:local} we can apply Lemma", r"By Lemma~\ref{lem:local} we can apply Lemma", OPT)
fix("m11", r"By Proposition~\ref{prop:local}, applied to $F$ and $Q=RK$", r"By Lemma~\ref{lem:local}, applied to $F$ and $Q=RK$", OPT)
fix("m11", r"As in the proof of Proposition~\ref{prop:local} we may assume", r"As in the proof of Lemma~\ref{lem:local} we may assume", OPT)
fix("m11", r"By Proposition~\ref{prop:local}, $M^J\one_E\ge c_2\eta^\gamma$", r"By Lemma~\ref{lem:local}, $M^J\one_E\ge c_2\eta^\gamma$", OPT)
fix("m11", r"As in the proof of Proposition~\ref{prop:local} it follows", r"As in the proof of Lemma~\ref{lem:local} it follows", OPT)

if __name__ == "__main__":
    which, src, dst = sys.argv[1:4]
    L = {"main": FIX, "optional": OPT, "both": FIX + OPT}[which]
    t = open(src, encoding="utf-8").read()
    t0 = t
    for tag, old, new in L:
        k0, k = t0.count(old), t.count(old)
        if k != 1 or k0 != 1:
            sys.exit("%s: old text occurs %d times (original file: %d): %r" % (tag, k, k0, old[:80]))
        t = t.replace(old, new)
    open(dst, "w", encoding="utf-8").write(t)
    print("%s: applied %d replacements" % (which, len(L)))
