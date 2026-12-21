# Which Cayley graphs admit a factor-of-i.i.d. perfect matching? (Lyons–Nazarov)

**Status: LARGELY SOLVED. The non-amenable case, the abelian case (every generating set) and the bipartite case are done. Non-bipartite Cayley graphs of amenable non-abelian groups (for example one-ended ones such as the kagome lattice) are OPEN.**

## Origin
R. Lyons, F. Nazarov, *Perfect matchings as IID factors on non-amenable groups*, European J. Combin. 32 (2011). They prove the result for bipartite non-amenable Cayley graphs and ask the general question. The question appears as Question 13.5 in the Kechris–Marks survey on descriptive graph combinatorics.

## Citing works
- E. Csóka, G. Lippner, *Invariant random perfect matchings in Cayley graphs*, Groups Geom. Dyn. 11 (2017). arXiv:1211.2374.
- M. Bowen, G. Kun, M. Sabok, *Perfect matchings in hyperfinite graphings*. arXiv:2106.01988.

## Attributing text (verbatim)
Bowen–Kun–Sabok, §1:
> "In [LN11] Lyons and Nazarov asked which Cayley graphs admit a.s. a factor of iid perfect matching. The question was popularized by Kechris and Marks in their survey [KM16, Question 13.5]. We use Corollary 1.2 to answer that question for bipartite Cayley graphs, extending the Lyons–Nazarov theorem."

> "The non-bipartite case is much more technical, similarly as for finite graphs. Csóka and Lippner [CL17] proved that every non-amenable Cayley graph a.s. admits a factor of iid perfect matching. We expect that this holds for amenable one-ended Cayley graphs.
> **Question 1.5.** Does every one-ended Cayley graph admit a factor of iid perfect matching a.s.?"

Csóka–Lippner, Theorem 1.1 and the remark after it:
> "Let \(\Gamma\) be a finitely generated non-amenable group ... Then there is a factor of IID on \(G\) that is almost surely a perfect matching. This extends the result of Lyons and Nazarov [7] who proved the same statement for bipartite non-amenable Cayley graphs."

## Restatement
Let \(G=\mathrm{Cay}(\Gamma,S)\) be a Cayley graph of a finitely generated group. Put i.i.d. uniform labels on the vertices.

Question: for which \((\Gamma,S)\) is there a \(\Gamma\)-equivariant measurable map from labellings to perfect matchings of \(G\) (a factor of i.i.d.)?

## Known results
- **Non-amenable \(\Gamma\):** always yes (Csóka–Lippner 2017).
- **Bipartite \(G\):** yes if and only if \(\Gamma\) is not of the form \(\mathbb Z\ltimes\Delta\) with \(\Delta\) a finite normal subgroup of odd order (Bowen–Kun–Sabok, Theorem 1.4).
- **Usual Cayley graph of \(\mathbb Z\):** no. **\(\mathbb Z^d\), \(d\ge2\):** yes (attributed to Timár by Lyons–Nazarov).
- **Abelian groups, every generating set:** settled by F. Weilacher, *Borel edge colorings for finite-dimensional groups*, Israel J. Math. 263 (2024), arXiv:2104.14646, Theorem 2 and Proposition 1. Free rank \(\ge2\): Borel, hence factor-of-i.i.d., perfect matchings for every generating set (e.g. the triangular lattice as a Cayley graph of \(\mathbb Z^2\)); \(\mathbb Z\times\Delta\): yes iff \(|\Delta|\) is even.
- **Open:** non-bipartite Cayley graphs of amenable non-abelian groups, in particular the one-ended case (Bowen–Kun–Sabok, Question 1.5); example: the kagome lattice, a Cayley graph of the wallpaper group \(\langle a,b\mid a^3=b^3=(ab)^3=1\rangle\) (Bencs–Hrušková–Tóth, Discrete Math. 347 (2024), give factor-of-i.i.d. Schreier decorations of it but no perfect matching).

## Assessment
The remaining case (BKS Question 1.5) is precise. Difficulty: hard, requiring descriptive-combinatorics and measurable-matching technology. Possibly tractable for special classes (for example amenable groups of polynomial growth), but I found no partial progress during this search.

## Status recheck (December 2026)
OpenAlex lists 19 works citing Bowen–Kun–Sabok since 2025, and none claims Question 1.5. The nearest are:
- Kun–Tóth, arXiv:2512.17071, and Bernshteyn–Bowen–Weilacher, *Measurable matchings in unbalanced graphs*, arXiv:2606.11558. No change to the Cayley-graph question.
- S. Murray, arXiv:2501.07352 (2025). Proves only the linear relaxation: Borel *fractional* perfect matchings exist on quasi-transitive amenable Borel graphs that admit fractional perfect matchings.
- Bowen–Girão–Jardón-Sánchez–Terlov, arXiv:2509.15000 (2025). Factor-of-i.i.d. one-ended spanning trees in one-ended hyperfinite graphs; not applied to matchings there.

A route from fractional perfect matchings, or from one-ended spanning trees, to integral factor-of-i.i.d. perfect matchings in one-ended amenable Cayley graphs would settle the question for those graphs.
