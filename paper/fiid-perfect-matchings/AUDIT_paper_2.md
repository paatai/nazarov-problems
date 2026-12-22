Curated by Paata Ivanisvili

# Paper audit 2: "Factor of i.i.d. perfect matchings in Cayley graphs"

- Audited: `main.tex`, md5 c2e87f7e3587f7f137460d8fe8976bb4 (draft 1, 21 pages); the md5 was the same at the end of the audit.
- Tuesday 22 December 2026, 00:09–00:52 PT.
- Read as a referee who does not know the reports of the target. The report of the other paper auditor was not opened.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 1, MINOR 11

(In the words of the request: 0 major, 1 medium, 11 minor points.)

All numbered statements are correct as printed. All proofs are complete, except for a half-sentence that is missing in the proof of Lemma 5.3 (minor point 6) and the word "Borel" in a definition in Section 7 (minor point 10). The MAJOR point concerns credit, not mathematics: a part of Theorem 4 was known, the relevant paper is not cited, and the sentence that calls Theorem 4 new has to be restricted. All corrections are in `code_audit2/fixes.diff`; with them the paper compiles without warnings and still has 21 pages.

## Statements without an earlier check: every line re-derived

| Statement | Proof |
|---|---|
| Theorem 4, with (6.1), (6.2), Proposition 6.1, the rounding step and the conclusion | complete and correct |
| Lemma 8.3 (windows) | complete and correct |
| Lemma 8.4, cases (a) and (b) | complete and correct |
| Proposition 8.2, both cases of T and the FIID construction | complete and correct |
| Remark 5.4 (components that are not isomorphic) | complete and correct; the hypotheses of [BKS, Corollary 1.2] are satisfied (there "bipartite" means "no odd cycles") |
| Remark 8.5 (Borel matchings, two ends) | complete and correct |
| Remark 10.1 (labels on the edges) | complete and correct |

**Theorem 4.**
- Reduction to 2 ≤ k ≤ d/2: complements of measurable k-factors are measurable (d−k)-factors. The hypothesis (4.1) is really not needed: only |∂A| ≥ d enters, through (6.1).
- (6.2): if A does not meet U(F), then k|A| = 2|F∩E(A)| + |F∩∂A|, so Ψ_{A,I}(1_F) ≡ k|A|+|I|.
- Proposition 6.1: η = 0 on U; off U the sum Σ(1_F−k/d) over E_x vanishes, which gives |η| ≤ d/R. The bound 1−z₀ ≥ t(1−k/d) ≥ δ/2 uses k ≤ d/2. Ψ_{A,I} is additive over the components of G[A] and affine in z. If A∩U = ∅, the loss is at most j((D+1)/R + bd/(2R)) ≤ δ ≤ τ. If A meets U, the slack 2 in (6.1) is used. The order of the constants (ε, δ, j, D_j, R) is right.
- Rounding: 2z(E(A))+2z(I) = k|A|+|I|−Ψ_{A,I}(z), with ∂A taken in 𝒢 and I in H; this is what Theorem A(b) needs. Schrijver's Theorem 33.2 was compared: same inequalities, same parity condition.
- Conclusion: μ(U(F′)) ≤ ∫(k−|F′∩E_x|)dμ ≤ 2kκ; ν = ε/(8d·b_R) does not depend on η.

**Lemma 8.4.**
- (8.2) counts the edges at Y; edges from Y to Γ∖K only help, and edges from O to Γ∖K number at most β.
- The claim after (8.2): if (1)–(3) fail for a window, all sets of 𝒞 that meet it are single points, and the window is bipartite, against Lemma 8.3. Windows with (1) number at most 2n₁, with (2) at most n₂, with (3) at most (d+1)Σ(|∂C|−d), because n−d ≥ n/(d+1) for n ≥ d+1. By (8.1) the bracket is less than β, so N > (d+1)β windows are enough.
- The two halves: a component C ≠ C₀ below the free window has all neighbours in T∖C inside Y₁, since gT starts above level a+c. The same holds above it with Γ∖gT. This gives |𝒞| ≤ |Y|+1.
- Case (b): both sub-cases are right. For W∩V₁ ⊂ Y one passes to Y′ = K₂∖N_K(Y), which misses c−2R ≥ 2R consecutive levels.

**Proposition 8.2.** The perfect matchings of G[T] and G[Γ∖T] exist in both cases. The colour count of T∖gT is 0 for even and for odd ℓ. The sets g_iT∖g_{i+1}T are finite and form a partition, and the construction is equivariant.

**Remark 8.5.** The cocycle identity holds, the auxiliary graph has bounded degree, a maximal independent set has gaps between ℓ₀ and 2ℓ₀ in both directions, and T_{z′} = φ_z(gT) with π(g) = λ(z,z′).

**Remark 10.1.** ω_s(x)+ω_{s⁻¹}(xs) does not depend on the choice of the endpoint, also if s² = 1. Different edges use disjoint sets of labels.

## The other statements

Lemma 3.1, Lemma 3.2, Corollary 3.3, Propositions 4.1–4.3, Theorem 2, Lemma 5.1, Proposition 5.2, Theorem 3, Proposition 7.1 (all three steps), Corollaries 5 and 6, Propositions 8.1 and 8.6, Section 9 (Theorem 1), Remarks 10.3 and 10.4, Proposition A.1, Lemmas A.2–A.5: complete and correct. Lemma 5.3: correct, see minor point 6. Remark 10.2: see minor point 7. The points named in STATUS.md were attacked first; none of them has a gap.

## Issues

### MAJOR

**M1. Theorem 4 is partly known (Section 1.3).** M. Bowen, C. T. Conley and F. Weilacher, *Measurable regular subgraphs* (arXiv:2408.09597; to appear in Proc. Amer. Math. Soc.), is not cited.
- Its Corollary 1.2 treats graphs that need not be bipartite. A hyperfinite one-ended graphing of degree 2m has a measurable balanced orientation [BKS, Corollary 3.8]. The orientation defines an m-regular bipartite graphing on two copies of X, and a j-factor of that graphing is a 2j-factor of the original one.
- They state a 2-factor for odd m and a 4-factor for even m. Their Theorem 1.1 gives 2j-factors for all j ≤ m such that m is odd or j is even, without transitivity.
- So the sentence "Theorems 2, 3 and 4 are new" is wrong for Theorem 4 if d = 2m, k = 2j and m is odd or j is even.
- Theorem 4 stays new, as far as I can tell, for odd k, for odd d, and for d ≡ 0, k ≡ 2 (mod 4). With k = 2 it answers a special case of their Question 1.
- FIID 2-factors of the kagome lattice and three other lattices are contained in Bencs, Hrušková, Tóth, Discrete Math. 347 (2024), 114056, Theorem 1.1.

The new text states exactly this. No theorem changes.

### MINOR

1. *Abelian groups.* The abstract credits the non-amenable and the bipartite case, but not Weilacher. His Theorem 2 also contains Corollary 5 for abelian groups, even with Borel sets (the union of k colour classes is a k-factor), and Borel perfect matchings for their free Borel actions, which Section 1.5 calls unknown for all groups of Corollary 5. For ℤ^d, equivariance under all automorphisms is in Bencs–Hrušková–Tóth (2024), Corollary 5.1.
2. *Corollary 5, even k.* This part is elementary: every s ∈ S with s² ≠ 1 gives a 2-factor, every s with s² = 1 a perfect matching. The paper should say so.
3. *Section 1.3.* "Every Cayley graph has a random perfect matching …" is false for finite groups of odd order. Insert "infinite".
4. *The paper of Conley, Gaboriau, Marks and Tucker-Drob is not an unrefereed preprint.* It is accepted by Trans. Amer. Math. Soc. (publication list of A. Marks; final version of May 2026, where Lemma 2.10 has the number 3.10). With it, Proposition A.1 contains [BKS, Corollary 1.2]; one sentence is added.
5. *Murray's edge colourings* are proved for all bipartite Schreier graphs of the groups in Proposition 8.6, but for those in Proposition 8.2 only if S∩Δ ≠ ∅.
6. *Proof of Lemma 5.3.* "it contains f_i^{-1}(U) for every i" needs f_i(x) in the component of x also for i > |C_x|. Add: f_i(x) = x for these i.
7. *Remark 10.2.* The hypothesis allows unmatched points just outside the ends of A. Then t is not δ on ∂A, and z(∂A) is about 6/4, not 6δ/4 (test (4): 1.48 against 0.15). New: M has exactly one unmatched point.
8. *Weilacher's results are quoted inaccurately.* Corollary 1 gives |S|+1 colours, hence no perfect matching; only Corollary 2 is relevant. Proposition 1 is about Baire measurable matchings.
9. *Remark 8.5.* [KST, Proposition 4.2] assumes a countable Borel chromatic number. Cite Propositions 4.2 and 4.5.
10. *Section 7.* The transversal X can be a P-null set if Aut(G) is not discrete. So an FIID set of edges has to be a Borel map for the converse in Proposition 7.1(c). Replace "measurable" by "Borel", and say that the factors of Timár are functions of the labelled rooted graph up to isomorphism, hence equivariant.
11. *Section 1.5.* "remains open" → "As far as we know, … is open". I found no answer up to December 2026.

## Citations compared with the sources

| Citation | Result |
|---|---|
| [LN] quotation in Section 1; Theorems 1.1, 2.4; Remark 2.5; attribution to Timár | exact |
| [CL] Theorem 1.1, Corollary 1.3, Lemmas 2.3, 2.6, Corollary 2.7 | correct (journal version); for Corollary 1.3 see minor point 3 |
| [BKS] Theorems 1.1, 1.4, Corollary 1.2, Questions 1.5 (quotation), 1.6, Example 3.1, Corollary 3.7, Lemma 4.2, Proposition 5.2, Lemma 5.3, Proposition 6.2, Theorem 6.4, Lemma 9.1, Proposition 9.7 | correct (version 2); still a preprint, as far as I can see |
| [BPZ] Theorem 4.7, Corollary 4.8 | correct (arXiv numbering); proofs only sketched there, as the paper says |
| [KM] Problem 14.5, Section 14 | correct (version of 9 October 2020) |
| [BHT] | correct (Corollary 3) |
| [We] Theorem 2, Corollaries 1, 2, Proposition 1 | numbers equal in v1 and v2; contents: minor points 1 and 8 |
| [Kun] Question 5.1 | correct (version 3) |
| [KL], [HST, Section 7] | correct |
| [Mu] | minor point 5 |
| [Ti1], [Ti2, Theorem 1.1] | correct; "Theorem 1.1" is the journal number (Theorem 1 on arXiv) |
| [CGMT, Lemma 2.10] | content and number correct for arXiv v1–v3; status: minor point 4 |
| [Sch] Corollary 25.1a, Theorem 33.2 | correct |
| [KST] 4.2, 4.6; [Ke] 12.16; [SW] 5.12 | correct, compared with quotations in other papers |
| Journal data of all published items | compared with the DOI records; correct |

Not opened: the texts of [AL], [BLPS], [CFW], [Ed], [Ek], [Ha], [OW], [Ph], [SoW], [St], [Tu], and Theorem 18.10 of [Ke]. They are used for standard facts only.

## Novelty

Searched: arXiv (20 keyword queries), the works citing [LN], [CL], [BKS], [BPZ], [BHT], [We], [Ti2] in a citation database, and web searches, up to 21 December 2026.
- No earlier result for perfect matchings in one-ended, non-bipartite, hyperfinite graphings was found. The claims for Theorems 2 and 3, and for Theorem 1 in the stated range, are supported.
- For Theorem 4 see M1.
- Works that come close but do not overlap: Bernshteyn–Bowen–Weilacher (arXiv:2606.11558, bipartite), Kun–Tóth (arXiv:2512.17071), Bérczi–Imolay–Schweitzer (arXiv:2608.16464), Murray (arXiv:2501.07352, fractional matchings).

## Comparison with the sheet N196

Theorems 1, 2, 3 and Corollary 6 (perfect matchings) agree with the sheet. Beyond the sheet are Theorem 4 with the k-factors in Corollaries 5 and 6, and Remark 5.4; STATUS.md explains both, and both are fully proved. Remark 8.5 is contained in item (B)(1) of the sheet. The abstract claims nothing beyond the theorems. Author line, pdfauthor and Acknowledgments are as required.

## Numerical tests (`code_audit2/`, one process)

- `check_two_ends.py`: 360 random Cayley graphs of ℤ⋉Δ with Δ of order 2, 4, 6, 8, 12 (all three cases of Proposition 8.2). In every case G[T∖gT] has a perfect matching for all large π(g) up to 14; the largest exception was π(g) = 10.
- `check_inequalities.py`: (1) the inequalities of Theorem A(b) give the exact maximum over k-matchings for 672 linear functions, and fail without the sets I; (2) the rounding identity and (6.2); (3) the functions z of Propositions 4.1 and 6.1 on a 16×16 torus of the triangular lattice: for k = 1 no odd set of the torus violates (ii) (Gomory–Hu tree), for k = 2, 3 none of the tested connected sets with at most 6 points; (4) Remark 10.2, see minor point 7.

These tests support the proofs and are not part of them.

## Optional diff (needs a second check before it is used)

`code_audit2/optional_components.diff`, to be applied after `fixes.diff`: a remark that the numbers c and L in Theorem 3 may depend on the component. Proof: divide X into countably many invariant Borel sets on which they are bounded, and apply the theorem to each of them. It compiles; 21 pages.

## Exact replacements in `fixes.diff`

Every old text occurs exactly once in `main.tex`.

**M1** (line 127)

old:
```
have Baire measurable perfect matchings \cite{KL} (unrefereed preprint). For graphings with large expansion
```
new:
```
have Baire measurable perfect matchings \cite{KL} (unrefereed preprint). Measurable $k$-factors with even $k$ are known in some cases. Every hyperfinite one-ended graphing whose degrees are even has a measurable balanced orientation, that is, an orientation of the edges for which the in-degree and the out-degree agree at almost every vertex \cite[Corollary~3.8]{BKS}. Bowen, Conley and Weilacher \cite[Corollary~1.2]{BCW} deduce that every $2m$-regular hyperfinite one-ended graphing has a measurable $2$-factor if $m$ is odd, and a measurable $4$-factor if $m$ is even. By \cite[Theorem~1.1]{BCW}, their argument gives measurable $2j$-factors for all $j\le m$ such that $m$ is odd or $j$ is even. For some lattices, for instance the kagome lattice, FIID $2$-factors are contained in \cite[Theorem~1.1]{BHTl}. For graphings with large expansion
```

**M1** (line 129)

old:
```
As far as we know, Theorems~\ref{thm:transitive}, \ref{thm:general} and~\ref{thm:factor} are new. The same holds for Theorem~\ref{thm:main} in the case of amenable groups that are not abelian and Cayley graphs that are not bipartite, apart from the special cases in \cite{We} and \cite{KM} that were mentioned above.
```
new:
```
As far as we know, Theorems~\ref{thm:transitive} and~\ref{thm:general} are new. So is Theorem~\ref{thm:factor}, except for the case mentioned above that $d=2m$ and $k=2j$, where $m$ is odd or $j$ is even; for $k=2$ it answers a special case of \cite[Question~1]{BCW}. As far as we know, Theorem~\ref{thm:main} is new for amenable groups that are not abelian and Cayley graphs that are not bipartite, apart from the special cases in \cite{We} and \cite{KM} that were mentioned above.
```

**M1** (line 125)

old:
```
Regular bipartite hyperfinite one-ended graphings also have $k$-factors \cite[Corollary~3.7]{BKS}.
```
new:
```
Regular bipartite hyperfinite one-ended graphings also have $k$-factors \cite[Corollary~3.7]{BKS}; without the assumption of one end this holds if $k$ is even or the degree is odd \cite[Theorem~1.1]{BCW}.
```

**M1** (line 800)

old:
```
\bibitem{BKS}
M.~Bowen, G.~Kun
```
new:
```
\bibitem{BCW}
M.~Bowen, C.~T.~Conley and F.~Weilacher, \emph{Measurable regular subgraphs}, Proc. Amer. Math. Soc., to appear; arXiv:2408.09597.

\bibitem{BKS}
M.~Bowen, G.~Kun
```

**M1** (line 797)

old:
```
\bibitem{BLPS}
I.~Benjamini
```
new:
```
\bibitem{BHTl}
F.~Bencs, A.~Hru\v{s}kov\'a and L.~M.~T\'oth, \emph{Factor-of-iid Schreier decorations of lattices in Euclidean spaces}, Discrete Math. \textbf{347} (2024), no.~9, Paper No.~114056; arXiv:2101.12577 (numbering as in the arXiv version).

\bibitem{BLPS}
I.~Benjamini
```

**minor 1** (line 55)

old:
```
and for bipartite Cayley graphs to Lyons and Nazarov and to Bowen, Kun and Sabok. The main new step
```
new:
```
and for bipartite Cayley graphs to Lyons and Nazarov and to Bowen, Kun and Sabok; for abelian groups the perfect matchings are due to Weilacher. The main new step
```

**minor 1** (line 123)

old:
```
(unrefereed preprint) in \cite[Section~1]{LN}. Weilacher \cite[Theorem~2]{We}
```
new:
```
(unrefereed preprint) in \cite[Section~1]{LN}; matchings that are equivariant under all automorphisms are constructed in \cite[Corollary~5.1]{BHTl}. Weilacher \cite[Theorem~2]{We}
```

**minor 1 and 8** (line 123)

old:
```
This contains the existence part of Theorem~\ref{thm:main} for abelian groups. Some finite extensions of abelian groups are treated in \cite[Corollaries~1 and~2]{We}.
```
new:
```
This contains the existence part of Theorem~\ref{thm:main} for abelian groups. It also contains Corollary~\ref{cor:actions} for abelian groups, even with Borel sets, because the union of $k$ colour classes is a $k$-factor. Some groups with a finite normal subgroup $\Delta$ and with generators in $\Delta$ are treated in \cite[Corollary~2]{We}.
```

**minor 1 and 11** (line 149)

old:
```
We do not know whether, for free Borel actions of the groups in Corollary~\ref{cor:actions}, there are Borel perfect matchings that cover every point. For non-amenable groups the question of Kun that is mentioned after Corollary~\ref{cor:actions} remains open.
```
new:
```
We do not know whether, for all free Borel actions of the groups in Corollary~\ref{cor:actions}, there are Borel perfect matchings that cover every point; for abelian groups there are, by \cite[Theorem~2]{We}. As far as we know, the question of Kun that is mentioned after Corollary~\ref{cor:actions} is open for non-amenable groups.
```

**minor 2** (line 110)

old:
```
For perfect matchings in bipartite graphs the corresponding statement is \cite[Corollary~1.2]{BKS}; see also
```
new:
```
For even $k$ the statement on $k$-factors is elementary: the edges $\{x,s^{\pm1}\cdot x\}$ form a $2$-factor if $s\in S$ and $s^2\ne1$, and the edges $\{x,s\cdot x\}$ form a perfect matching if $s\in S$ and $s^2=1$. For perfect matchings in bipartite graphs the corresponding statement is \cite[Corollary~1.2]{BKS}; see also
```

**minor 3** (line 121)

old:
```
Every Cayley graph has a random perfect matching whose law
```
new:
```
Every infinite Cayley graph has a random perfect matching whose law
```

**minor 4** (line 700)

old:
```
\cite[Lemma~2.10]{CGMT} (unrefereed preprint). We do not use this.
```
new:
```
\cite[Lemma~2.10]{CGMT}. So Proposition~\ref{prop:bks} contains \cite[Corollary~1.2]{BKS}, which is used after Corollary~\ref{cor:actions} and in Remark~\ref{rem:varying}. Theorem~\ref{thm:main} does not depend on this.
```

**minor 4** (line 806)

old:
```
\bibitem{CFW}
A.~Connes, J.~Feldman and B.~Weiss, \emph{An amenable equivalence relation is generated by a single transformation}, Ergodic Theory Dynam. Systems \textbf{1} (1981), no.~4, 431--450.

\bibitem{CGMT}
C.~T.~Conley, D.~Gaboriau, A.~S.~Marks and R.~D.~Tucker-Drob, \emph{One-ended spanning subforests and treeability of groups}, preprint, arXiv:2104.07431.
```
new:
```
\bibitem{CGMT}
C.~T.~Conley, D.~Gaboriau, A.~S.~Marks and R.~D.~Tucker-Drob, \emph{One-ended spanning subforests and treeability of groups}, Trans. Amer. Math. Soc., to appear; arXiv:2104.07431 (numbering as in the arXiv version).

\bibitem{CFW}
A.~Connes, J.~Feldman and B.~Weiss, \emph{An amenable equivalence relation is generated by a single transformation}, Ergodic Theory Dynam. Systems \textbf{1} (1981), no.~4, 431--450.
```

**minor 5** (line 125)

old:
```
Borel edge colourings for bipartite Schreier graphs of groups with two ends are constructed in \cite{Mu} (unrefereed preprint).
```
new:
```
Borel edge colourings with $|S|$ colours are constructed in \cite{Mu} (unrefereed preprint) for the bipartite Schreier graphs of the groups in Proposition~\ref{prop:dihedral} and for some of those of the groups in Proposition~\ref{prop:even}.
```

**minor 6** (line 422)

old:
```
such that $C_x=\{f_i(x):1\le i\le|C_x|\}$ for every $x$. Choose $j$
```
new:
```
such that $C_x=\{f_i(x):1\le i\le|C_x|\}$ for every $x$ and $f_i(x)=x$ for $i>|C_x|$. Choose $j$
```

**minor 7** (line 678)

old:
```
Let $M$ have exactly one unmatched point in a long interval $A$ with an odd number of points, let this point lie in the middle of $A$, and let $M\cap\partial A=\emptyset$.
```
new:
```
Let $M$ have exactly one unmatched point, let $A$ be a long interval with an odd number of points and with this point in the middle, and let $M\cap\partial A=\emptyset$.
```

**minor 8** (line 552)

old:
```
\cite[Lemma~9.1(i)]{BKS} and \cite[Proposition~1]{We}.
```
new:
```
\cite[Lemma~9.1(i)]{BKS} and, for Baire measurable matchings, \cite[Proposition~1]{We}.
```

**minor 9** (line 646)

old:
```
\cite[Proposition~4.2]{KST}
```
new:
```
\cite[Propositions~4.2 and~4.5]{KST}
```

**minor 10** (line 493)

old:
```
An \emph{$\cA$-FIID set of edges} is a measurable map $\Phi$ from
```
new:
```
An \emph{$\cA$-FIID set of edges} is a Borel map $\Phi$ from
```

**minor 10** (line 537)

old:
```
the theorem applies because $G$ is unimodular (Step~1 of the preceding proof), amenable and one-ended.
```
new:
```
the theorem applies because $G$ is unimodular (Step~1 of the preceding proof), amenable and one-ended, and the factors in \cite{Ti2} are functions of the labelled rooted graph up to isomorphism, so they are equivariant under $\cA$.
```

## Files

- `code_audit2/fixes.diff`, md5 2951b929d98b76e5c3b669e3b2042caf; gives `main.tex` with md5 e06a62a378e3fa9aab1f91cfba09685c
- `code_audit2/optional_components.diff`, md5 1c4a44f2ccf44bd02a8346074a2a2277
- `code_audit2/check_two_ends.py`, `code_audit2/check_two_ends_output.txt`
- `code_audit2/check_inequalities.py`, `code_audit2/check_inequalities_output.txt`
