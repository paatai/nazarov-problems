Curated by Paata Ivanisvili

# NOTES_FROM_AUDIT_A2: second report on N193 (for the writer of this paper)

Written 08:25 PT, 22 December 2026, for `main.tex` with md5 d5da459501dd2bca76713a83376aa5f6. This file changes nothing in `main.tex`. Sources: `targets/fiid-colouring-2/constructor_A2.md` (with its errata), `audit_hostile_A2.md`, `AUDIT.md` (second part). The three proved statements of the second report are verified (hostile audit and blind reconstruction). They do not touch the theorems of this paper.

## 1. "Transitive group" (fix F1): only if Theorem 1 of the second report is added

- Line 55 defines Λ-FIID colourings for every group Λ that acts transitively on V. This definition is correct and can stay.
- But the theorem on two colour classes (Section 3 below) must be stated for Aut(T_d) and for Γ only, **not** for a transitive group Λ. It is false in general. Example: Λ is the stabilizer of an end of T_d, d ≥ 4, and a vertex gets the colour (level with respect to this end + U) mod 3, U uniform on {0,1,2}. This law is Λ-invariant, k = 3 ≤ 1 + d/2, and every component of two colour classes is a star with d vertices. The proof needs a unimodular group.
- Do not write that such colourings cannot be reached by exchanging two colours in finite sets. That sentence of the second report is false and withdrawn.

## 2. Densities of independent sets (fix F4)

If the paper gives an upper bound for the density of an FIID independent set (for instance to explain why the rule stops), do not take the table of Proposition 3 of the second report. That is the classical first moment bound. Published bounds for the independence ratio of random regular graphs are better, and they hold for Aut(T_d)-FIID independent sets, because local rules can be applied to random regular graphs. Values from Harangi's table:

| d | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| density less than | 0.33082 | 0.31193 | 0.29552 | 0.28111 | 0.26832 | 0.25686 |
| average degree of T_d∖I more than | 3.539 | 4.373 | 5.224 | 6.089 | 6.966 | 7.852 |

```latex
\bibitem{Har}
V.~Harangi, \emph{Improved replica bounds for the independence ratio of random regular graphs}, J. Stat. Phys. \textbf{190} (2023), no.~3, Paper No.~60; arXiv:2204.01353.
\bibitem{LO}
M.~Lelarge and M.~Oulamara, \emph{Replica bounds by combinatorial interpolation for diluted spin systems}, J. Stat. Phys. \textbf{173} (2018), no.~3--4, 917--940; arXiv:1708.02457.
```

## 3. Optional: a remark on two colour classes (verified; elementary)

```latex
\begin{remark}
Let $k\le1+\frac d2$, and let $\ph$ be a random proper $k$-colouring of $T_d$ whose law is invariant under $\Aut(T_d)$ or under $\Gamma$. Then there are two colours such that the subgraph induced by the vertices with these colours has an infinite component with positive probability (almost surely, if $\ph$ is an FIID colouring). In fact, every neighbour of a vertex $o$ belongs to exactly one pair of colours together with $o$. So the mean numbers of these neighbours have the sum $d$ over all pairs of colours, and the probabilities that $o$ has a colour of the pair have the sum $k-1$. Hence for some pair the mean degree of $o$ in the induced subgraph, given that $o$ belongs to it, is at least $\frac d{k-1}\ge2$. If all components were finite, this mean degree would be less than $2$ by the mass transport principle; see \cite[Exercise~8.10]{LP} and \cite{Hag,BLPS}. The same count shows that an acyclic $k$-colouring of a finite $d$-regular graph needs $k>1+\frac d2$ \cite{FGR}.
\end{remark}
```

```latex
\bibitem{BLPS}
I.~Benjamini, R.~Lyons, Y.~Peres and O.~Schramm, \emph{Group-invariant percolation on graphs}, Geom. Funct. Anal. \textbf{9} (1999), no.~1, 29--66.
\bibitem{FGR}
G.~Fertin, E.~Godard and A.~Raspaud, \emph{Acyclic and $k$-distance coloring of the grid}, Inform. Process. Lett. \textbf{87} (2003), no.~1, 51--58.
\bibitem{Hag}
O.~H\"aggstr\"om, \emph{Infinite clusters in dependent automorphism invariant percolation on trees}, Ann. Probab. \textbf{25} (1997), no.~3, 1423--1436.
\bibitem{LP}
R.~Lyons and Y.~Peres, \emph{Probability on Trees and Networks}, Cambridge University Press, 2016.
```

The number of the exercise is that of the authors' corrected online version (August 2026); compare it with the printed book. Fertin, Godard and Raspaud was not opened (abstract, and three papers that quote its Theorem 1).

## 4. "Open questions", item (1) (line 112)

- The sentence "In numerical experiments the rule of this paper … failed for degree 8 with four colours and for degree 11 with five colours" is correct and can stay, because it speaks of the rule of this paper. Do not extend it to "no such rule can work".
- The failure for degree 11 depends on how the colour is chosen. If a vertex takes the free colour that is free at the fewest of its uncoloured neighbours, and the first class is denser, then simulations with up to 3·10⁶ vertices show no failure for d = 11 with five colours (`audit_hostile_A2.md`, Section 2). This is numerical, by one author, and not proved. It should not be in the paper before it is checked.
- If you compare with the companion paper or with the limits of the greedy method: the limit theorem assumes that every chosen vertex takes a uniformly random free colour. Do not write "all rules that treat the colours alike".

## 5. For information

The same choice of the colour seems to work already in one phase for d = 7 and d = 10 (numerical, not proved). A proof would be shorter than the one in this paper. The coordinator decides whether this is worked out first.

## 6. Still to do from the first audit

Line 610: the largest spectral radius for (10,4) is about 0.976, not 0.973 (`targets/fiid-colouring-2/AUDIT.md`, first part, F1; also in `NOTE_STATUS.md`).
