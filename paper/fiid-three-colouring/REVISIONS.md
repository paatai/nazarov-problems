Curated by Paata Ivanisvili

# Revisions: paper/fiid-three-colouring

## Note of 22 December 2026, 19:35 PT: a note on question (2)

1. `main.tex`, line 137
   - Old:
```
… values is right for $7\le d\le12$? One can let the …
```
   - New:
```
… values is right for $7\le d\le12$? (\emph{Note added on 22 December 2026:} for $d=7$ and $d=10$ it is the smaller one, that is, $\chif(T_7)=4$ and $\chif(T_{10})=5$, and both chromatic numbers in Corollary~\ref{c:free} are $5$ for $n=5$ \cite[Theorem~1.1 and Corollary~1.2]{TP}. For the other four values of $d$ the question is open.) One can let the …
```
2. `main.tex`, line 568 (inserted)
```
\bibitem{TP}
Curated by Paata Ivanisvili, \emph{Factor of i.i.d.\ colourings of the regular trees of degree $7$ and $10$}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `01922547d2cfa688465cb4c5458adf32`, `main.pdf` md5 `b062852e06ae65caee29590e98e54318`, 13 pages.

## Final version (00:40 PT, 22 December 2026)

Audited version: `main.tex` 8fd20217b7ea4d0ccdc6e99b76ad5ce5, 12 pages. Final version: `main.tex` 04aaae7dd6634bfa250ea3216bee0326, 13 pages. "A1" is `AUDIT_paper_1.md`, "A2" is `AUDIT_paper_2.md`. The numbering of statements and equations is unchanged. The numbers of the references have changed, because two references were added.

| Place | Change | Source |
|---|---|---|
| Abstract | the bound d ≤ 1 + k log k is "an explicit form of an asymptotic bound of Bernshteyn"; the rule is "a variant of a known greedy algorithm for random graphs" | writer, after A1 F1, F2 and A2 1, 2 |
| 1.1 | log is the natural logarithm | A1 F3 |
| 1.1 | Problem 6.61 of Kechris and Marks also asks for the approximate number | A1 F4, A2 3 |
| 1.2, large degree | Bernshteyn's Theorem 3.9 (Invent. Math. 2023) gives (1+o(1)) d/log d for the full group Aut(T_d); how it is applied; "is known" | A1 F1a, A2 1a |
| 1.2, random regular graphs | the greedy algorithm with forced colours is due to Achlioptas and Molloy; their range k log k − 3k/2; exact statement of the results of Achlioptas and Moore; Thornton adapts the argument of the latter | A1 F2a, A2 2a; facts checked in the sources |
| 1.3, after Theorem 1.2 | the sentence that presented the asymptotic bound for Aut(T_d) as a gain is removed; the theorem "contains the asymptotically optimal upper bound, which is due to Bernshteyn, in an explicit form for every d"; same leading term as Achlioptas and Molloy | A1 F1b, A2 1b |
| 1.3, after Corollary 1.4 | the number in Problem 1.2 of the list of the American Institute of Mathematics is also 3 | A1 F5 |
| Theorem 1.5 | the integers d ≥ 3 and k ≥ 1 are introduced | A1 F6 |
| 1.4 | the rule is "a variant of the algorithm of" Achlioptas and Molloy | writer |
| 1.4 | the mean number (1−t)g′(x(t)) "follows from (2.2) by a short computation" | A1 F7 |
| 1.5 | questions of Thornton related to (3) and (4) | A1 F8, A2 4 |
| Remark 2.5 | numbers of the simulations instead of "suggest" | A2 5, with the runs of A1 |
| Remark 2.6 | hypothesis (1.2) is stated | A2 6 |
| Proposition 3.5 | the step from (3.4) to z/3 and z/4 is written out | A1 F9, A2 7 |
| Section 5 | the actions are free outside a null set; the Bernoulli shifts have this property; "the measurable chromatic number is" instead of "this number is" | A1 F10a, F10b |
| References | Achlioptas and Molloy 1997; Bernshteyn 2023 (both checked against the registry) | A1 F1c, F2b, A2 1c, 2b |
| Preamble | two unused macros removed | A1, Section 8 |

Not applied: `code_audit2/optional.diff` (optional; one reader).

## Draft 1 (23:27 PT, 21 December 2026)
First complete version, 12 pages, md5 of `main.tex` 8fd20217b7ea4d0ccdc6e99b76ad5ce5.
