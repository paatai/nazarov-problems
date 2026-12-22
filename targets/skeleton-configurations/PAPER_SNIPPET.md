Curated by Paata Ivanisvili

# Snippet for `paper/skeleton-topology`, version 3: finite subgraphs of the skeleton

22 December 2026, @@SNT@@ PT. The result is verified (hostile audit and blind reconstruction, `AUDIT.md` in this folder) and stands on the sheet N068 as Theorem D.

**State of the draft.** The draft of 01:16 PT (`main.tex`, md5 dfed55c1f2a7c59729148e664506fe34) already contains the theorem (`thm:sub`), a full proof (`sec:subgraphs`), both references, and the open question on induced subgraphs. I compared it with the record: the statement agrees with Theorem D. So only the points in Section 3 are left.

## 1. Statement (for comparison)
A *finite subgraph* of K is a finite nonempty set of vertices of K with finitely many edges of K between them; equivalence as for configurations, without marked faces.
```latex
Let $\Gamma$ be a finite plane multigraph and let $k\in\N$. With positive probability $K$ has a finite subgraph that is equivalent to $\Gamma$ and
each of whose bounded faces contains at least $k$ zeros of $f$. Almost surely, for all $\Gamma$ and $k$, $K$ has infinitely many pairwise disjoint
subgraphs with this property.
```
**Do not claim more.** The subgraph need not be induced. Exact numbers of zeros are not prescribed. Nothing follows for patches: in all known proofs the chosen vertices have a very large degree in K and the bounded faces contain many zeros.

## 2. Credit and places (all of this is in the draft)
- New as far as we can tell (searches of 22 December 2026: arXiv, Zenodo, web, titles of the citing works).
- Closest earlier results: Jongen, Jonker and Twilt 1991 (the graphs for log|h|, h rational, without the quadratic term); Auroux, Gayet and Mohsen 2001, Proposition 2 (skeleta near a given isotropic submanifold). That a local pattern can be realised with positive probability is the standard method for nodal sets.
- Places: abstract, Section 1 (after the question, and a separate subsection), the remark on readings `rem:readings`, methods and related work, open problems.

## 3. What is left
1. **Audit of the new proof.** The proof in `sec:subgraphs` sweeps the zeros out of a neighbourhood of Γ. It is an extended form of the third proof in the table of `AUDIT.md`, not of the two proofs that passed the checks of this target. Only its short form had a second reader (`skeleton-topology-2/check_additions_B.md`). So the paper audits have to read `sec:subgraphs` line by line. I read the draft of 01:16 PT once and found no error; this was not an audit.
2. **Optional remark** at the end of `sec:subgraphs`, on the other two proofs:
```latex
\begin{remark}
There are other proofs of Theorem~\ref{thm:sub}. One can glue two explicit potentials by taking their maximum; near a vertex of degree $d$ one of them is a
multiple of $-\frac12|\xi|^2+(\frac12-\varepsilon)\Re(1+\xi^d)^{2/d}$ in a scaled variable $\xi$. One can also leave the zeros near $\Gamma$. Let $g$ be a
polynomial with well separated zeros such that $\frac1N\log|g|-\frac12|z|^2$ is, in the mean, close to a function $\hat u$ with $\Delta\hat u\ge-2$. Where
$\nabla\hat u\ne0$, every critical point of $\log|g|-\frac N2|z|^2$ is a saddle at distance $O(1/N)$ from a zero. So a suitable closed disk around a
vertex contains only one local maximum, although it contains many zeros, and the ascending separatrices that enter this disk end there.
\end{remark}
```
3. **Optional figure.** `code_audit_A/end_to_end_check.py` computes such a subgraph (a triple edge, loops, nested components) for a polynomial with about 125 000 zeros. It uses the first of the two proofs in the remark. This is an illustration, not part of a proof.
4. **When version 3 is final,** the sheet N068 has to be updated: its list of earlier results quotes the numbers of version 2, and it says that the paper was written before Theorems A–D.
