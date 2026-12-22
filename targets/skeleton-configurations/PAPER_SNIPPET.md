Curated by Paata Ivanisvili

# Snippet for `paper/skeleton-topology`, version 3: finite subgraphs of the skeleton

22 December 2026, 01:16 PT. Written for the draft `main.tex` with md5 6f8f25f356cebefbcb57d5da69115016 (00:59 PT); places are given by labels. The result is verified (hostile audit and blind reconstruction, `AUDIT.md` in this folder) and stands on the sheet N068 as Theorem D. The draft still calls this question unanswered.

## 1. Statement
Definition (it is already in `rem:readings`): a *finite subgraph* of K is a finite union of vertices and closed edges of K, with at least one vertex. Equivalence as in `def:config`, without marked faces.

```latex
\begin{theorem}[finite subgraphs]\label{thm:subgraphs}
Every finite plane multigraph $\Gamma$ is equivalent to a finite subgraph of $K$ with positive probability. Moreover, almost surely the following
holds for every finite plane multigraph $\Gamma$ and every $M\in\N$: $K$ has infinitely many pairwise disjoint finite subgraphs that are
equivalent to $\Gamma$ and have at least $M$ zeros of $f$ in each of their bounded faces.
\end{theorem}
```

**Do not claim more.** The subgraph need not be induced (K may have further edges between its vertices). Exact numbers of zeros are not prescribed. Nothing follows for patches: in the proof the vertices have a very large degree in K and the bounded faces contain many zeros.

## 2. Where it could go
| Place | Change |
|---|---|
| Section 1, after `thm:isthmus` | the theorem, with one sentence: the graph in Figure `fig:configs`(c) is excluded as a patch, but it occurs as a finite subgraph; the vertex inside the loop then has further edges in K |
| Section 1, sentence after `q:main` ("One may also forget which faces are basins ...") | replace, see (a) |
| Section on configurations, `rem:readings` | replace, see (b) |
| Abstract | optional sentence: "If one forgets which faces are basins, there is no restriction: every finite plane multigraph occurs as a finite subgraph of the skeleton." |
| Methods and related work | see (c), and two bibliography items |
| Open problems, item (1) | add: "Theorem~\ref{thm:subgraphs} does not help here, because the bounded faces in its proof contain many zeros." |
| New section after `sec:soft`, or an appendix | the proof, see Section 3 |

(a)
```latex
One may also forget which faces are basins and ask for restrictions on the finite subgraphs of $K$. The answer to this weaker question is different:
by Theorem~\ref{thm:subgraphs} there is no restriction. This does not contradict Theorem~\ref{thm:degree}, because a vertex of degree one of a finite
subgraph may have further edges in $K$.
```
(b)
```latex
\begin{remark}\label{rem:readings}
Question~12.5 speaks of finite parts of the skeleton. We read them as patches, which carry the information which faces are basins; in particular, a
patch shows all edges of $K$ at its interior vertices. The answer depends on this. If a finite part is only a finite subgraph of $K$, that is, a finite
union of closed edges and vertices of $K$, then there is no restriction by Theorem~\ref{thm:subgraphs}. For induced subgraphs, which contain all edges
of $K$ between their vertices, we know neither a restriction nor a proof that there is none.
\end{remark}
```
(c)
```latex
For the gradient flow of $\log|h|$ with a rational function $h$, that is, without the quadratic term, Jongen, Jonker and Twilt \cite{JJT91} determined
the plane graphs that occur; there loops are impossible. That the skeleton of a holomorphic section of a high power of a positive line bundle can be
forced to come close to a given isotropic submanifold was shown by Auroux, Gayet and Mohsen \cite[Proposition~2]{AGM01}.
```
```latex
\bibitem[AGM01]{AGM01}
D. Auroux, D. Gayet and J.-P. Mohsen, \emph{Symplectic hypersurfaces in the complement of an isotropic submanifold}, Math. Ann. \textbf{321} (2001), no.~4, 739--754.

\bibitem[JJT91]{JJT91}
H.~Th. Jongen, P. Jonker and F. Twilt, \emph{On the classification of plane graphs representing structurally stable rational Newton flows}, J. Combin. Theory Ser. B \textbf{51} (1991), no.~2, 256--270.
```

## 3. Which proof
There are three different proofs (table in `AUDIT.md`). Recommended: `blind_reconstruction_A.md`, Sections 2–9, five to six pages in the style of the paper; a one-page outline is on the sheet N068 under "Theorem D". What it needs in the paper:
- *Section 2* (normal form; the smoothing in Step 2 can be shortened). The paper allows arbitrary arcs as edges, so begin with tameness: every finite plane graph is mapped to a polygonal one by an orientation-preserving homeomorphism of the plane (E. E. Moise, *Geometric Topology in Dimensions 2 and 3*, Chapter 10).
- *Sections 3–8* as they are. Kato's inequality and the Riesz decomposition are not used.
- *Section 9* gives positive probability. *Section 10* (Theorem 3) is not needed.
- *Section 11* can be replaced by `lem:infinitely`, applied to g(z) = g_N(z/√N), R = T√N and any ε < η: for infinitely many k the function T_{3Rk}f has the properties (S0)–(S4) after rescaling, so K has the subgraph in D(3Rk,R). For all Γ at once: there are only countably many equivalence classes.
- `lem:persist` does not replace Section 6: (S1) says that a closed disc contains only one local maximum, although it contains many zeros and saddles.

The proof in `constructor_A.md` (with the errata in §15) has about the same length. It gives in addition that the separatrices follow a smooth drawing of Γ closely. If the paper wants this, use that proof. The third proof (`skeleton-topology-2/audit_hostile_A.md`, §7) is the shortest text, one page, but its estimates are given only in short form.
Optional figure: `code_audit_A/end_to_end_check.py` computes such a subgraph (triple edge, loops, nested components) for a polynomial with about 125 000 zeros. This is an illustration, not part of a proof.

## 4. Credit
New as far as we can tell (searches of 22 December 2026: arXiv, Zenodo, web, titles of the citing works). Realising a local pattern with positive probability is the standard method for nodal sets, as the paper already says. The two references in (c) are the closest earlier results.

## 5. After the paper is final
The sheet N068 quotes the numbers of version 2 in its list of earlier results; they have to be changed when version 3 replaces it.
