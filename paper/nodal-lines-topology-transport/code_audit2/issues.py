# Curated by Paata Ivanisvili
# (number, class, place, reason, [(file, old, new)])
P='main.tex'; S='N091.tex'
I=[]
I.append((1,'minor (credit)','Section 1.5, "Merging of clusters"',
r'''The sentence attributes our argument to [HPS99]. In [HPS99, Section 7, Proposition 7.1] every vertex of an infinite cluster sends its mass to the only vertex of the cluster that is next to another infinite cluster (the "king"); the conclusion is that infinite clusters merge infinitely often. There is no "smaller partner in a merger" in that paper, and its clusters are infinite, while here all merging components are bounded. Common is only the principle.''',
[(P,r'''That mass transport excludes components which are never the smaller partner in a merger is an argument of H\"aggstr\"om, Peres and Schonmann \cite{HPS99} for percolation with increasing density on transitive graphs.''',
r'''An infinite component cannot send its mass to a finite distinguished part of it; with this principle H\"aggstr\"om, Peres and Schonmann \cite[Section~7]{HPS99} proved for percolation with increasing density on transitive unimodular graphs that infinite clusters merge infinitely often, in the phase in which there are infinitely many of them. Here the merging components are bounded, and the distinguished part consists of the points that are never in the smaller one of two merging components.''')]))
I.append((2,'minor (state of knowledge)','Section 1.1 after (1.1); Section 1.4 after (1.2), after Theorem 1.8 and after Corollary 1.9; References',
r'''The second companion paper (paper/nodal-four-arms-projective-2, same day, it cites this one) has explicit exponents: $\E N_R\ge c_\delta n^2R^{-7-\delta}$ (Theorem 1.1) and $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ for $r^{5/2+\delta}\le n$ and all large $n$, even or odd (Theorem 1.3). So "not explicit" in Section 1.1 and "before, for odd $n$ it was known only for $r\le n^{c_2}$" are out of date, and the sheet N091, (11)-(13), says more than the paper. With this theorem Corollary 1.9 holds with every $C>15$: for odd $n$ and $r^{5/2+\delta}\ge n$ we have $n^{-6-\delta}\ge r^{-(5/2+\delta)(6+\delta)}$, and for even $n$ $n^{-2}\ge r^{-5-2\delta}$.''',
[(P,r'''with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}.''',
r'''with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. In the lower bound every exponent $C>7$ is possible, with a constant $c$ that depends on it \cite[Theorem~1.1]{FPPb}.'''),
(P,r'''\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.''',
r'''The exponent $C_2$ is not explicit. By \cite[Theorem~1.3]{FPPb} for every $\delta>0$ there are $c_\delta>0$ and $n_\delta$ with $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ for all $n\ge n_\delta$, even or odd, and all $r\ge1$ with $r^{5/2+\delta}\le n$.

\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.'''),
(P,r'''before, for odd $n$ it was known only for $r\le n^{c_2}$.''',
r'''before, for odd $n$ such a bound was known only for $r\le n^{2/5-\delta}$, $\delta>0$ \cite{FPPb}.'''),
(P,r'''Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}
''',r'''Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}

If one uses \cite[Theorem~1.3]{FPPb} in place of the second bound in \eqref{eq:even}, the same proof gives every exponent $C>15$, with constants that depend on it: for $r^{5/2+\delta}\ge n$ we have $n^{-6-\delta}\ge r^{-(5/2+\delta)(6+\delta)}$.
'''),
(P,r'''\bibitem{MN17}
''',r'''\bibitem{FPPb}
Curated by Paata Ivanisvili, \emph{Four-arm saddles of random spherical harmonics and large nodal components, II}, companion paper, 2026.

\bibitem{MN17}
''')]))
I.append((3,'cosmetic','Section 1.3, after Corollary 1.5',
r'''[MRV23, Corollary 4.3] bounds the probability that there is a saddle with four long arms in a unit ball. The bound for the mean number, which is needed for $\chi$, is in its proof.''',
[(P,r'''$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Corollary~4.3]{MRV23}.''',
r'''$\chi(r,\ell_0)\le C/r$ for $r\ge1$, by the proof of \cite[Corollary~4.3]{MRV23}.''')]))
I.append((4,'cosmetic','Abstract, (4)',
r'''Theorem 1.7 needs $n\ge11$, Theorem 1.8(b) and Corollary 1.9 need large $n$.''',
[(P,r'''(4)~Let $n$ be odd. Almost every''',r'''(4)~Let $n\ge11$ be odd. Almost every'''),
(P,r'''For the random spherical harmonic of degree $n$ this gives four arms''',r'''For the random spherical harmonic of large odd degree $n$ this gives four arms'''),
(P,r'''we get a power bound at all scales and for all degrees.''',r'''we get a power bound at all scales and for all large degrees.''')]))
I.append((5,'cosmetic','(6.2) and proof of Lemma 6.4, Step 1',
r'''A set of measure at most $\frac N8$ could cover the interval $(\frac N8,\frac N4)$. A strict inequality is needed, and it is true for large $n$, because $\eta$ and $K$ are fixed.''',
[(P,r'''\qquad16K\eta\le\tfrac N{16}.''',r'''\qquad16K\eta<\tfrac N{16}.'''),
(P,r'''fill a set of measure at most $2K(2\rho+8\eta)\le\frac N8$.''',r'''fill a set of measure at most $2K(2\rho+8\eta)<\frac N8$.''')]))
I.append((6,'cosmetic','Sheet N091, item (13) and "Credit and checks of (11)--(16)"',
r'''The paper proves (13) for $n\ge11$. The credit to [HPS99] has the same defect as in issue 1.''',
[(S,r'''The new part is topological. Let $n\ge13$ be odd.''',r'''The new part is topological. Let $n\ge11$ be odd.'''),
(S,r'''The transport argument for merging components is that of H\"aggstr\"om, Peres and Schonmann \cite{HPS99}.''',
r'''The transport argument for merging components is similar to that of H\"aggstr\"om, Peres and Schonmann \cite{HPS99} for infinite clusters.''')]))
OPT=[('a',r'''Lemma 5.2: one sentence that shows that the changes at $y$ and at $-y$ do not interfere ($\gamma_2\ne-\gamma_1$).''',
r'''Hence $\gamma_1\ne\pm\gamma(g_+)$.''',
r'''Hence $\gamma_1\ne\pm\gamma(g_+)$. The curve $-\gamma_1\subset-(E\cup U_0)$ does not meet $U_0$, so $\gamma_2\ne-\gamma_1$.''')]
