# Curated by Paata Ivanisvili
# (number, class, place, reason, [(file, old, new)])
P='main.tex'; S='sheet_new.tex'
I=[]
I.append((1,'minor','Abstract',
r'''"The proof uses only directions for which it is known" is true for the sections only. The projections are used in all directions $u\in S(E)$: Theorem 1.1 assumes that $P_K$ is constant on all of $S(E)$, and Lemma 2.7 needs this.''',
[(P,r'''The proof uses only directions for which it is known.''',
r'''For the sections, the proof uses only directions for which it is known.''')]))
I.append((2,'minor','Section 1.1, last paragraph',
r'''Two older facts are missing. (i) No body of revolution is a counterexample; this is the simplest consequence of the argument with the mirror hyperplane, and the paper does not say it. (ii) The last sentence mentions a centre of symmetry, but the reader is not told why it matters: with a centre of symmetry constant $P_K$ alone is sufficient, by the projection theorem of Aleksandrov. Both sentences are in the companion paper [Sym, Section 1.1].''',
[(P,r'''So $c_1=c_2$, and $K$ is a ball. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.''',
r'''So $c_1=c_2$, and $K$ is a ball. In particular no body of revolution is a counterexample. If $K$ has a centre of symmetry and $P_K$ is constant, then $K$ is a ball by Aleksandrov's projection theorem \cite[Theorem~3.3.6]{Gar06}. The bodies in this paper have in general neither a mirror hyperplane nor a centre of symmetry.''')]))
I.append((3,'minor','Section 1.2, before Corollary 1.4',
r'''Corollary 1.4 does not use the new Theorem 1.1, because $\dim E=15>8$. For $d\le8$ the only irreducible factors with $-1\notin W$ are $SO(3)$ (dimension 5) and $SU(3)$ (dimension 8), and all others are covered by [Sym, Theorem 1.1]. So the corollary follows from [Sym] and the classification. The paper should say so; otherwise the reader takes it for a consequence of the new theorem.''',
[(P,r'''So Theorem~\ref{t:polar} has the following consequence.
''',r'''So Theorem~\ref{t:polar} has the following consequence. It does not need Theorem~\ref{t:main}: up to dimension $8$ the results of \cite{Sym} are sufficient.
''')]))
I.append((4,'cosmetic','Section 1.2, paragraph on polar actions, and References',
r'''For reducible actions the product structure of the orbits is Theorem 4 of [Dad85], and the reducible polar representations are classified by Bergmann. $G$ itself need not be a product (Dadok's example: $Spin(7)$ on $\mathbb R^7\oplus\mathbb R^8$).''',
[(P,r'''By a theorem of Dadok \cite[Proposition~6]{Dad85} there is a symmetric space''',
r'''By a theorem of Dadok \cite[Theorem~4 and Proposition~6]{Dad85} there is a symmetric space'''),
(P,r'''they matter only up to isometries and up to their orbits.''',
r'''they matter only up to isometries and up to their orbits. The group $G$ itself need not be a product; the reducible polar representations are classified in \cite{Ber01}.'''),
(P,r'''\bibitem[Bon26]{Bon26}''',
r'''\bibitem[Ber01]{Ber01}
I.~Bergmann, \emph{Reducible polar representations}, Manuscripta Math. \textbf{104} (2001), no.~3, 309--324.

\bibitem[Bon26]{Bon26}''')]))
I.append((5,'cosmetic','Section 7, (2)',
r'''The local statement is a theorem without a proof in this paper. The sentence should have a reference and say so.''',
[(P,r'''This method also shows that $K$ is $O(E)$-invariant if''',
r'''This method also shows, see \cite{N110} (we do not give the proof here), that $K$ is $O(E)$-invariant if''')]))
I.append((6,'cosmetic','Section 7, (3)',
r'''There are partial results near the ball; [Sym, Section 1.3] lists them.''',
[(P,r'''Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball.''',
r'''Bonnesen's question is open in every dimension $d\ge3$, also for bodies near the ball; for partial results near the ball see \cite[Section~1.3]{Sym}.''')]))
I.append((7,'cosmetic','Sheet N110, item (xvi), "What is excluded now, in short"',
r'''The same point as in issue 3.''',
[(S,r'''no counterexample is invariant under a non-trivial compact connected group with a polar action. In every''',
r'''no counterexample is invariant under a non-trivial compact connected group with a polar action; for this the results in (ix) are sufficient. In every''')]))
OPT=[('a',r'''Section 3.1: one sentence for the reader who wants to test $g$: it is not bounded.''',
r'''because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$.''',
r'''because $\Pi^2g=\Pi\Us$ is bounded on $S(\ft)$. (The function $g$ itself is not bounded on $S(E)$: by \eqref{e:g} it tends to $-\infty$ at the orbits of $\pm\frac1{\sqrt{12}}\diag(3,-1,-1,-1)$, where $X=Y=|Z|$.)''')]
