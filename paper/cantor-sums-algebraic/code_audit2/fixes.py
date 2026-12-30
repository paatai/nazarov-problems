# Curated by Paata Ivanisvili
# Paper audit 2 of paper/cantor-sums-algebraic: the fixes of the report as data.  Usage: python3 fixes.py REPOSITORY OUTPUT_FOLDER [optional]
# writes patched copies (paper.tex, s189.tex, s190.tex) to OUTPUT_FOLDER; every old text has to occur exactly once.  Nothing in the repository is changed.
import sys, glob
P, S9, S0 = 'paper', 's189', 's190'
REQ = [
('1a', P, r"This device occurs also in \cite{CFMZ1} for rational ratios and in \cite{CFMZ2,H3} for algebraic ratios, in each case for one series.",
 r"For one series this device is known: Bufetov and Solomyak \cite[proof of Proposition~5.5]{BS} use it for algebraic integers, Varj\'u and Yu \cite[proof of Lemma~3.1]{VY} for all algebraic ratios, and it occurs in the recent preprints \cite{CFMZ1} for rational ratios and \cite{CFMZ2,H3} for algebraic ratios. New is its use for two different bases."),
('1b', P, r"In the transport step Liouville's inequality at a second place replaces Matveev's bound, and no condition on $\lambda$ is needed.",
 r"In the transport step Liouville's inequality at a second place replaces Matveev's bound, and no condition on $\lambda$ is needed. (For one series, whose ratio is the inverse of an algebraic integer with a second conjugate outside the closed unit disc, the growth at this conjugate is used in a similar way in \cite[Proposition~5.5]{BS}.)"),
('1c', P, r"It concerns integer sequences that satisfy the recurrence of a minimal polynomial.",
 r"It concerns integer sequences that satisfy the recurrence of a minimal polynomial. Parts (i) and (ii) correspond to \cite[Lemma~3.1]{VY}; for algebraic integers and archimedean places the idea of part (iv) is in \cite[proof of Proposition~5.5]{BS}."),
('1d', P, "\\bibitem[CFMZ1]{CFMZ1}\n",
 "\\bibitem[BS]{BS}\nA.~I.~Bufetov and B.~Solomyak, \\emph{On the modulus of continuity for spectral measures in substitution dynamics}, Adv.\\ Math.\\ \\textbf{260} (2014), 84--129; arXiv:1305.7373 (the number of the proposition is that of the arXiv version).\n\n\\bibitem[CFMZ1]{CFMZ1}\n"),
('1e', P, "\n\\end{thebibliography}",
 "\n\\bibitem[VY]{VY}\nP.~P.~Varj\\'u and H.~Yu, \\emph{Fourier decay of self-similar measures and self-similar sets of uniqueness}, Anal.\\ PDE \\textbf{15} (2022), no.~3, 843--858; arXiv:2004.09358 (the number of the lemma is that of the arXiv version).\n\n\\end{thebibliography}"),
('1f', S9, r"this condition and the use of the minimal polynomial for rounding errors occur also in \cite{Hok4}, for one series.",
 r"this condition and the use of the minimal polynomial for rounding errors occur also in \cite{Hok4}, for one series. For one series the use of the minimal polynomial and of a further conjugate are older: \cite[Proposition~5.5]{BS14}, \cite[Lemma~3.1]{VY22}."),
('1g', S9, "\\bibitem{Bra26}", "\\bibitem{BS14} A.~I.~Bufetov, B.~Solomyak, \\emph{On the modulus of continuity for spectral measures in substitution dynamics}, Adv.\\ Math.\\ \\textbf{260} (2014), 84--129; arXiv:1305.7373.\n\\bibitem{VY22} P.~P.~Varj\\'u, H.~Yu, \\emph{Fourier decay of self-similar measures and self-similar sets of uniqueness}, Anal.\\ PDE \\textbf{15} (2022), no.~3, 843--858; arXiv:2004.09358.\n\\bibitem{Bra26}"),
('2a', P, r"if $a\notin E$ or $b\notin E$; the set $E$ is not explicit, it contains the reciprocals of all Pisot and Salem numbers, and we know of no number in closed form that is proved to lie outside $E$.",
 r"if $a\notin E$ or $b\notin E$. The theorem states only that such a set exists; in this paper $E$ always denotes the set that is constructed in its proof (the definition is repeated in \cite[(5.1)]{CS}). This set contains the reciprocals of all integers $\ge2$ and of all Pisot and Salem numbers \cite[Section~2.2]{Shm14}, and we know of no number in closed form that is proved to lie outside $E$."),
('2b', S9, r"\item \emph{The question itself} for pairs $a,b\in E$ with", r"\item \emph{The question itself} for pairs $a,b\in E$ (the set defined in subsection~A) with"),
('3a', P, r"What remains open are pairs of numbers of $E$ of which at least one is transcendental.",
 r"What remains open are pairs of numbers of $E$ of which at least one is transcendental; for the question on $|C_a+C_b|$ these are only the pairs with $(\frac1a-2)(\frac1b-2)>1$ outside a neighbourhood of a pair of Pourbarat \cite{Pou} in which $C_a+C_b$ contains an interval."),
('3b', P, r"(For $(\frac1a-2)(\frac1b-2)\le1$ the second question has the answer yes by the gap lemma.)",
 r"(The second question has the answer yes for $(\frac1a-2)(\frac1b-2)\le1$, by the gap lemma, and for all pairs in a neighbourhood of the pair of \cite{Pou}.)"),
('3c', S0, "The answer is yes if $a\\notin E$ or $b\\notin E$ \\cite{Shm14}, if $(\\frac1a-2)(\\frac1b-2)\\le1$ (gap lemma), and if $a$ and $b$ are algebraic (Theorem~E). So the\nremaining question is:",
 "The answer is yes if $a\\notin E$ or $b\\notin E$, where $E$ is the set in the proof of \\cite[Theorem~1.3]{Shm14} (defined in the sheet of problem N189, subsection~A), if $(\\frac1a-2)(\\frac1b-2)\\le1$ (gap lemma), if $(a,b)$ lies in\nPourbarat's open set $U$ or in the rectangle $Q$ of part~B (then $C_a+C_b$ contains an interval), and if $a$ and $b$ are algebraic (Theorem~E). So the\nremaining question is:"),
('3d', S0, r"\emph{Let $a,b\in E$, at least one of them transcendental, $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$ and $(\frac1a-2)(\frac1b-2)>1$. Is $\mathrm{Leb}(C_a+C_b)>0$?}",
 r"\emph{Let $a,b\in E$, at least one of them transcendental, $d_a+d_b>1$, $\log b/\log a\notin\mathbb Q$, $(\frac1a-2)(\frac1b-2)>1$ and $(a,b)\notin U\cup Q$. Is $\mathrm{Leb}(C_a+C_b)>0$?}"),
('4a', P, r"$(2+\sqrt3,3)$ & $1.157\ldots$ & Pisot numbers & algebraic\\", r"$(2+\sqrt3,3)$ & $1.157\ldots$ & $2+\sqrt3$ is a Pisot number & algebraic\\"),
('4b', P, r"$(1+\sqrt2,q)$, $5\le q\le25$ & $\ge1.001\ldots$ & Pisot numbers, $q\in\Z$ & algebraic\\", r"$(1+\sqrt2,q)$, $5\le q\le25$ & $\ge1.001\ldots$ & $q\in\Z$, $1+\sqrt2$ is a Pisot number & algebraic\\"),
('5', P, r"have the answer yes for every pair of algebraic numbers.", r"have the answer yes for every pair of algebraic numbers with $d_a+d_b>1$ and $\log b/\log a\notin\Q$."),
]
SAL = r" (A proof that there is none would answer the first problem in Salem's list in the negative, which asks for a transcendental number $\theta>1$ and a number $u>0$ with $\|u\theta^n\|\to0$, see \cite[Problems~1.1]{Ngu}: for such a $\theta$ all numbers $\theta^{-k}$, $k\ge1$, belong to $E$.)"
OPT = [
('O1a', P, r"it is not known to us whether $E$ contains a transcendental number.", r"it is not known to us whether $E$ contains a transcendental number." + SAL.replace(r'\|u\theta^n\|\to0$', r'\dz{u\theta^n}\to0$, where $\dz x$ is the distance from $x$ to the nearest integer')),
('O1b', S9, r"it is not known to us whether $E$ contains a transcendental number at all.", r"it is not known to us whether $E$ contains a transcendental number at all." + SAL),
('O2a', P, r"for all pairs with $d_a+d_b>1$. Jiang and Xi", r"for all pairs with $d_a+d_b>1$. If $\frac1a$ and $\frac1b$ are Pisot numbers (integers included) and $\log b/\log a\notin\Q$, then for every algebraic $\lambda\ne0$ the Fourier transform of $\nu^\lambda_{a,b}$ tends to $0$ at infinity, by a theorem of Nguyen \cite[Theorem~1.6]{Ngu}. Jiang and Xi"),
('O2b', P, "\\bibitem[PS]{PS}\n", "\\bibitem[Ng]{Ngu}\nK.~D.~Nguyen, \\emph{Algebraic numbers and Fourier analysis: Salem's third problem}, unrefereed preprint, arXiv:2604.18875 (20 April 2026).\n\n\\bibitem[PS]{PS}\n"),
('O5', P, r"The $L^{p_*}$ norm of $\widehat{\nu_\lambda}$ may depend on $\lambda$.", r"The $L^{p_*}$ norm of $\widehat{\nu_\lambda}$ may depend on $\lambda$. Under \textup{(NP)} all constants in the proof depend on $\lambda$ only through an upper and a lower bound for $|\lambda|$ (in the proof of Proposition~\ref{p:initial} one uses in addition that $f_m$ depends continuously on $\lambda$). So in this case the norm is bounded for $\lambda$ in every compact subset of $\R\setminus\{0\}$."),
('O3', S9, r"$(2+\sqrt3,3)$ and $(1+\sqrt2,q)$ with an integer $5\le q\le25$.", r"$(2+\sqrt3,3)$ and $(1+\sqrt2,q)$ with an integer $3\le q\le25$."),
]
def apply(repo, out, fixes):
    src = {P: repo+'/paper/cantor-sums-algebraic/main.tex', S9: glob.glob(repo+'/problems/N189*/problem.tex')[0], S0: glob.glob(repo+'/problems/N190*/problem.tex')[0]}
    txt = {k: open(v).read() for k, v in src.items()}
    for n, f, old, new in fixes:
        c = txt[f].count(old); print('fix', n, f, 'occurrences of the old text:', c, 'line', txt[f][:txt[f].find(old)].count('\n')+1); assert c == 1
        txt[f] = txt[f].replace(old, new)
    for k in txt: open(out+'/'+k+'.tex', 'w').write(txt[k])
if __name__ == '__main__':
    apply(sys.argv[1], sys.argv[2], REQ + (OPT if len(sys.argv) > 3 else []))
