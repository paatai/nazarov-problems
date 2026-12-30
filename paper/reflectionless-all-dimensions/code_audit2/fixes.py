# Curated by Paata Ivanisvili
# Paper audit 2 of paper/reflectionless-all-dimensions: the fixes of the report as data.  Usage: python3 fixes.py REPOSITORY OUTPUT_FOLDER
# writes patched copies (paper.tex, s041.tex, s045.tex) to OUTPUT_FOLDER; every old text has to occur exactly once.  Nothing in the repository is changed.
import sys, glob
P, A, B = 'paper', 's041', 's045'
FIX = [
('1a', P, r"For integers $s$ the theorem is false; an example is $\cH^s$ on a disc.",
 r"For $d-1<s<d$ another quantitative form of Vihtil\"a's theorem is due to Jaye, Nazarov and Volberg \cite[Proposition~3.1]{JNV}: if $\mu$ is finite and $\|K*\mu\|_{L^\infty(\R^d)}\le1$, then for every ball $B(x_0,r_0)$ and every $q\in\N$ the points $x\in B(x_0,\frac{r_0}2)$ with $\mu(B(x,r))>\eps_0r^s$ for all $r\in[2^{-q}r_0,\frac{r_0}4]$ have measure at most $\frac1q\exp(C\eps_0^{-\beta})\,\mu(B(x_0,r_0))$, $\beta=\frac{s-d+2}{s-d+1}$. The constants of Theorem~\ref{thm:frequent} come from a compactness argument and are not explicit. For integers $s$ the theorem is false; an example is $\cH^s$ on a disc."),
('1b', P, r"and for non-integer $s$ this was done by Vihtil\"a \cite{Vih}.", r"and for non-integer $s$ this was done by Vihtil\"a \cite{Vih}. The proof of \cite[Proposition~3.1]{JNV} makes Vihtil\"a's argument quantitative and avoids limits of measures."),
('1c', P, "\\bibitem{LTh}\n", "\\bibitem{JNV}\nB.~Jaye, F.~Nazarov, and A.~Volberg, \\emph{The fractional Riesz transform and an exponential potential}, St. Petersburg Math. J. \\textbf{24} (2013), no.~6, 903--938, \\href{https://doi.org/10.1090/S1061-0022-2013-01272-6}{doi:10.1090/S1061-0022-2013-01272-6}; arXiv:1204.2135.\n\n\\bibitem{LTh}\n"),
('1d', A, r"(i) is a quantitative form of the theorem of Vihtil\"a \cite{Vih96}; the method is that of \cite{JN13,JN19}.", r"(i) is a quantitative form of the theorem of Vihtil\"a \cite{Vih96}; the method is that of \cite{JN13,JN19}. For $d-1<s<d$ another quantitative form, with an explicit dependence on $\varepsilon_0$, is \cite[Proposition~3.1]{JNV13}."),
('1e', B, r"the norm of $R^s_\mu$ does not enter $L$ and $c$.", r"the norm of $R^s_\mu$ does not enter $L$ and $c$. (For $d-1<s<d$ another quantitative form, with an explicit dependence on $\varepsilon_0$, is \cite[Proposition~3.1]{JNV13}.)"),
('2', P, r"although the same quadratic form is indefinite on signed measures if the dimension is large.", r"although for $s>7$ the same quadratic form is indefinite on signed measures if the dimension is large."),
('3a', P, r"For all large $R$ it gives nothing. In this form, for a sequence of radii, the question was answered before",
 r"For all large $R$ it gives nothing; in that case the answer is known to be yes for $1<s<\frac{1+\sqrt{97}}6$, for $2<s<\frac{1+\sqrt{17}}2$ and, if $d\le11$, for $3<s<\frac{5+\sqrt{217}}6$ \cite[Corollary~4(a)]{RM}, and for every $s>1$ one has $\mu(B(0,R))\ge cR^b$ for all large $R$ with some small $b=b(s)>0$ \cite[Theorem~1]{Gr}. For a sequence of radii the question was answered before"),
('3b', P, r"If $d\le19$ or $s\ge d-3$, then \cite[Theorem~3]{Gr} gives all $g<s-1$.",
 r"If $d\le19$ or $s\ge d-3$, then \cite[Theorem~3]{Gr} gives all $g<s-1$. For non-integer $s$ with $s\le3$, or $s\ge d-3$, or $d\le11$, the exponent $g=\frac23\lceil s\rceil$ is known \cite[Theorem~3]{RM}; it is larger than $s-1$ if $2<s<\frac{11}3$ or $4<s<\frac{13}3$."),
('3c', P, r"\emph{Question~10.4 of \cite{JN19} for all large $R$.} The proof", r"\emph{Question~10.4 of \cite{JN19} for all large $R$.} We do not know the answer for the $s\in(1,d-1)$ that are not covered by \cite[Corollary~4(a)]{RM}, in particular for integers $s\ge2$. The proof"),
('4', P, r"among them all with $d\le57$, or $s\le14$, or $d-s\le14$ \cite{SF,SFR}.", r"among them all with $d\le58$, or $s\le14$, or $d-s\le14$ \cite[Theorem~1.4]{SF}, \cite[Theorems~1.2 and~1.8(a)]{SFR}."),
('5a', P, r"So if $\nu$ is light in a ball, compared with the masses far away, then most of its mass in a smaller ball lies near a subspace of dimension at most $s+1$.",
 r"So if $\nu$ is light in the ball $B(x_0,Nr)$, compared with the masses far away, then all but a small fraction of the mass of this ball lies outside $B(x_0,r)$ or near an affine subspace of dimension at most $s+1$."),
('5b', P, r"We also show that the light parts of a reflectionless measure are nearly flat, that", r"We also show that the light parts of a reflectionless measure are concentrated near affine subspaces of dimension at most $s+1$, that"),
('6', P, r"In general \eqref{eq:mtp} means that $\nu$ is a Palm version of a stationary random measure, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite{LTh}.",
 r"In general, if $\P(\nu\ne0)=1$, then \eqref{eq:mtp} holds if and only if the law of $\nu$ is the Palm measure of a $\sigma$-finite stationary measure on $\cM$, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite[Section~2]{LTh}."),
('7', P, r"is bounded. So we may apply \eqref{eq:mtp} to $h$.", r"is bounded, also if the integrand in the definition of $h$ is replaced by its modulus. So we may apply \eqref{eq:mtp} to $h$, and Fubini's theorem can be used below."),
('8', P, r"The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. A more careful argument, with a computer-assisted check of inequalities for elementary functions, gives a constant that does not depend on $s$ either. We do not need this.",
 r"The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. We do not need a better one."),
('9', A, r"that is non-negative for positive measures in every dimension, but not for signed ones (sheet of problem N055).", r"that is non-negative for positive measures in every dimension; for large $s$ and $d$ it is not non-negative for signed ones (sheet of problem N055)."),
]
if __name__ == '__main__':
    repo, out = sys.argv[1:3]
    src = {P: repo+'/paper/reflectionless-all-dimensions/main.tex', A: glob.glob(repo+'/problems/N041*/problem.tex')[0], B: glob.glob(repo+'/problems/N045*/problem.tex')[0]}
    txt = {k: open(v).read() for k, v in src.items()}
    for n, f, old, new in FIX:
        c = txt[f].count(old); print('fix', n, f, 'occurrences:', c, 'line', txt[f][:txt[f].find(old)].count('\n')+1 if c else '-'); assert c == 1
        txt[f] = txt[f].replace(old, new)
    for k in txt: open(out+'/'+k+'.tex', 'w').write(txt[k])
