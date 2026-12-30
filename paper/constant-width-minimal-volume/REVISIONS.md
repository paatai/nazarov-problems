Curated by Paata Ivanisvili

# REVISIONS: "The smallest volume of bodies of constant width in high dimensions"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (04:50 PT, 22 December 2026) | 81225c3b2a2e849a8009b23e6e79c046 | read line by line by both paper auditors |
| **final** (05:37 PT, 22 December 2026) | 4590d17ec94350ee048de1a861011461 | this version |

These are all changes. A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md`, with their numbers.

| Place | Change | A1 | A2 |
|---|---|---|---|
| Section 7, (4) | the question whether M_n is the minimizer in its class is replaced by its negative answer and by the question for the minimizers in both classes, n ≥ 4 | M1 | 1 |
| Remark 6.5 (new) | proof of the negative answer for every n ≥ 2; merged from `code_audit1/optional_1.diff` and `code_audit2/optional_Mn.diff` | Section 5 | Section 4 |
| Section 1.3, after Theorem 1.5 | reference to Remark 6.5 | M1 | 1 |
| Abstract | "We prove that the limit exists, and that …"; the last sentence says how the question is answered and for which class | m1 | 13 |
| Section 1.1 | "up to congruence" (Meissner tetrahedra) | m7 | – |
| Section 1.2, after Theorem 1.2 | [AF25] calls Schramm's bound the best known one | m10 | 7 |
| Section 1.2, after Theorem 1.3 | "the best of these bounds are arbitrarily close to r_∞" | m2 | 13 |
| Section 1.2, w = π/2 | the case was a conjecture of Bezdek | – | 10 |
| Section 1.3, U_n | ½·abs(M_(n+1)) ≤ abs(U_n) ≤ ½(n+1)·abs(M_(n+1)), proved in [ABPR25] | m6 | 11 |
| Section 1.3, M_n | in which class M_n has the analogous property | m11 | 2 |
| Section 1.3 | reference [FM26] for the plane; "the question quoted above" | – | 8, 9 |
| Section 1.3, Danzer's conjecture | [Pry26, Corollary 2] and [Liu26] | m5 | 6 |
| Section 1.4, Theorem 1.5 | the normal is θ, the direction of the gradient of log gap_G; the set C is named | m9 | 3 |
| Proposition 3.2, proof | P has diameter exactly 2 | m4 | – |
| Remark 3.4, last sentence | "We do not know an explicit upper bound for r_n − r_∞ that tends to 0." | m3 | – |
| Remark 4.4 (2) | the centre of the smallest ball of M_n is not 0, but its distance from 0 is less than 2√(2/n); with the reason | – | 4 |
| Lemma 5.1, proof of (i) | [Las20, Theorems 2 and 3] | – | 5 |
| Proposition 6.2, proof | θ in place of w for the normal | m9 | – |
| Section 6.4 (c) | the group does not depend on the size of the simplex | m8 | – |
| Bibliography | new: [AF25], [AG11], [DZ26], [FM26]; full title of [Pul26]; date of [Wan26] | m10 | 7, 8, 12 |
| Lemma 2.2 | a tie, so that "2." does not stand alone on a line | – | – |

**Remark 6.5.** The two optional patches have the same proof: a small odd change of the support function on the normals with positive coordinates, where the boundary of M_n is a sphere of radius √2, and on the opposite ones, where it is a sphere of radius 2 − √2. The text follows audit 1; the sentence K_ε → M_n, the conclusion and the reference to Anciaux and Guilfoyle are from audit 2. One reference was added in the merge: Duan and Zhang, Theorem 4.2, the necessary condition for minimizers in all dimensions, next to Anciaux and Guilfoyle for n = 3. Both statements were compared with the sources.

**Not used:** `code_audit2/optional_short_c.diff` (see `STATUS.md`).

## 29 December 2026, 15:10 PT: a better lower bound for r_∞ by L. Eriksson; a credit to K. Bezdek; three references

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 5 (N122).

1. date line (line 33 of the text before)
   Old:
```tex
\date{22 December 2026}
```
   New:
```tex
\date{22 December 2026; notes added on 29 December 2026}
```

2. abstract (line 39 of the text before)
   Old:
```tex
so the limit is larger than Schramm's lower bound $\sqrt3-1=0.7320\ldots$. The known upper bound
```
   New:
```tex
so the limit is larger than Schramm's lower bound $\sqrt3-1=0.7320\ldots$. (Note added on 29~December 2026: a later text of L.~Eriksson has $r_\infty>0.85607$.) The known upper bound
```

3. text after Theorem 1.2 (line 85 of the text before)
   Old:
```tex
and we found no later improvement in high dimensions.
```
   New:
```tex
and we found no improvement in high dimensions that is older than this paper. (Note added on 29~December 2026: two later texts of L.~Eriksson, which are not refereed, have better bounds. The first one \cite{Er26a}, of 23~December 2026, has $|K|>\frac12\,0.8554^n\kappa_n$ for every body $K\subset\R^n$ of constant width $2$ and every $n$. The second one \cite[Theorem~1]{Er26b}, of 26~December 2026, has $r_\infty>0.85607$ and $|K|>2^{-1/2}r_\infty^n\kappa_n$. It also contains another proof of the existence of the limit and another formula for it.)
```

4. spherical bodies (line 112 of the text before)
   Old:
```tex
as Bezdek had conjectured (see \cite[Section~1]{HPS26})
```
   New:
```tex
as Bezdek had conjectured \cite[Conjecture~1.6]{Bez12} (see also \cite[Section~1]{HPS26})
```

5. open questions, item (1) (line 670 of the text before)
   Old:
```tex
We know $0.7919<r_\infty<0.8908$.
```
   New:
```tex
We know $0.7919<r_\infty<0.8908$ by the results above; the best lower bound now is $0.85607$ \cite{Er26b}.
```

6. new reference (line 695 of the text before)
   Inserted before
```tex
\bibitem[Bla15]{Bla15}
```
   the text
```tex
\bibitem[Bez12]{Bez12}
K.~Bezdek, \emph{Illuminating spindle convex bodies and minimizing the volume of spherical sets of constant width}, Discrete Comput. Geom. \textbf{47} (2012), no.~2, 275--287; arXiv:1102.1194.
```

7. new references (line 701 of the text before)
   Inserted before
```tex
\bibitem[FM26]{FM26}
```
   the text
```tex
\bibitem[Er26a]{Er26a}
L.~Eriksson, \emph{A volume lower bound for bodies of constant width in high dimensions}, unrefereed working paper, version~1, 23~December 2026, DOI 10.5281/zenodo.25660770.

\bibitem[Er26b]{Er26b}
L.~Eriksson, \emph{The limit of minimum effective radii for bodies of constant width}, unrefereed working paper ARR-2026-6ZP38XJ71V8SEVX8, version~1, 26~December 2026, \url{https://airr.science/papers/ARR-2026-6ZP38XJ71V8SEVX8/}.
```

md5 before: `main.tex` 4590d17ec94350ee048de1a861011461; after: `main.tex` 997d1a3c148f2d9945703951b908e26a, `main.pdf` 7694046dfb195f95c2cb124ac70eb335, 15 pages. Every old string occurred exactly once.
