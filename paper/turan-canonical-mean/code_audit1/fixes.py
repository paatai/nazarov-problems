# Curated by Paata Ivanisvili
# Applies all proposed replacements to copies of both papers; every old text must occur exactly once.
# Usage: python3 fixes.py main.tex_of_paper_1 main.tex_of_paper_2 [output folder, default /tmp/n129_fixed]
import subprocess, os, re, sys
IN = {'cm': sys.argv[1], 'mp': sys.argv[2]}; OUT = sys.argv[3] if len(sys.argv) > 3 else '/tmp/n129_fixed'
CM = [
('1', r"says that a sum of $m+1$ exponentials with frequencies in $[-\sigma,\sigma]$ has at most $m$ zeros in every disc of radius $\kappa_*m/\sigma$. By the formula of Harish-Chandra, Itzykson and Zuber this is equivalent to the statement that",
      r"says that a sum of $m+1$ exponentials $e^{\nu_jz}$ with complex $\nu_j$, $|\nu_j|\le\sigma$, has at most $m$ zeros in every open disc of radius $\kappa_*m/\sigma$. This answers the question in \cite[Section~4.1]{L6}. By the formula of Harish-Chandra, Itzykson and Zuber the theorem is equivalent to the statement that"),
('1', r"for all $N$ and all diagonal matrices $A,B$ of norm at most $1$. This is Theorem~1.2 in a preprint of Novak \cite{No}. So the statement is not new. Our proof is independent",
      r"for all $N$ and all complex diagonal matrices $A,B$ of norm at most $1$. Novak states this in a preprint \cite[Theorem~1.2]{No}. The proof there is reduced to bounds for the Taylor coefficients in $z$. They are proved for the orders up to $N$; for larger orders a mechanism is described \cite[Section~4.7]{No}, and we could not complete this step, see \cite[Section~4.1]{L6}. Our proof is independent"),
('1', "\n\\bibitem[La]{La}\n", "\n\\bibitem[L6]{L6}\nCurated by Paata Ivanisvili, \\emph{The number of zeros of an exponential polynomial in a disc}, companion preprint, 2026.\n\n\\bibitem[La]{La}\n"),
('2', r"this is seen from the polynomials $(x-a)^{n-1}$ if $E$ is a short interval with the centre $a$.",
      r"this is seen from the polynomials $(x-a)^{n-1}$ if $E$ is a short interval at an end point of $I$ and $a$ is the centre of $E$."),
('3', r"Let $\mu_1,\dots,\mu_N$ be the elements of $\Lambda\setminus\Lambda'$, $1\le N\le\eta n$, and",
      r"If $\Lambda\setminus\Lambda'$ is empty, then $\HL\subset H_{\Lambda'}$, and the claim is the hypothesis with $\eta\le\eps$. Otherwise let $\mu_1,\dots,\mu_N$ be its elements, $1\le N\le\eta n$, and"),
('4', r"By \cite{S} there is a function $\mathcal B$ with",
      r"By \cite[Corollary~1.2]{S}, and by uniform limits for lists with multiple elements, there is a function $\mathcal B$ with"),
('5', r"The same scheme is used in \cite{L3,L5}. New are the canonical measure and the constants.",
      r"The same scheme is used in \cite{L3,L5}. Extensions of \eqref{eq:nazarov} in other directions are due to Fontes-Merz \cite{FM} (several variables) and to Friedland and Yomdin \cite{FY} (a geometric quantity in place of $|E|$). New are the canonical measure and the constants."),
('5', "\n\\bibitem[Fr]{Fr}\n", "\n\\bibitem[FM]{FM}\nN.~Fontes-Merz, \\emph{A multidimensional version of Tur\\'an's lemma}, J. Approx. Theory \\textbf{140} (2006), no.~1, 27--30.\n\n\\bibitem[Fr]{Fr}\n"),
('5', "\n\\bibitem[Go]{Go}\n", "\n\\bibitem[FY]{FY}\nO.~Friedland and Y.~Yomdin, \\emph{An observation on the Tur\\'an--Nazarov inequality}, Studia Math. \\textbf{218} (2013), no.~1, 27--39.\n\n\\bibitem[Go]{Go}\n"),
('6', r"The papers \cite{L1,L3,L4,L5,S} are companion papers. We use from them the exact statements that we quote.",
      r"The papers \cite{L1,L2,L3,L4,L5,L6,S} are companion papers. In the proofs we use from \cite{L3,L4,L5,S} the exact statements that we quote."),
]
MP = [
('1', r"For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know.",
      r"For arbitrary real frequencies Nazarov's constant $316$ is the best one in the literature that we know; in the companion paper \cite[Theorem~1.1]{L4} it is replaced by $9$."),
('2', r"Moreover, a small number of arbitrary additional frequencies does not matter, up to a factor $e^{o(n)}$ (Theorem~\ref{thm:adding}).",
      r"Moreover, $o(n)$ arbitrary additional frequencies do not matter, up to a factor $e^{o(n)}$, if the spread of all frequencies is $O(n/|I|)$ and $|E|/|I|$ is bounded from below (Theorem~\ref{thm:adding} and Corollary~\ref{cor:almost})."),
('3', r"\emph{The canonical mean and Tur\'an's lemma for measurable sets}, companion preprint, 2026.",
      r"\emph{The canonical mean and Tur\'an's lemma for measurable sets}, companion preprint, version~1, 2026."),
]
for name, L in (('cm', CM), ('mp', MP)):
    s = open(IN[name]).read()
    for k, a, b in L:
        assert s.count(a) == 1, (name, k, s.count(a)); s = s.replace(a, b)
    d = OUT+'/'+name; os.makedirs(d, exist_ok=True); open(d+'/main.tex', 'w').write(s)
    for _ in range(3): subprocess.run(['pdflatex', '-interaction=nonstopmode', 'main.tex'], cwd=d, stdout=subprocess.DEVNULL)
    log = open(d+'/main.log', errors='replace').read(); print(name, len(L), 'replacements;', re.search(r'Output written.*', log).group(0), '; bad boxes', len(re.findall('Overfull|Underfull', log)), '; warnings', len(re.findall('LaTeX Warning', log)))
