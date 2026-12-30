Curated by Paata Ivanisvili

# Revisions — paper/sparse-loss-one-weight

## Note of 29 December 2026, 20:18 PT (Section 14, item 6); the paper stays FINAL

1. `main.tex`, line 1685 (Section 14, item 6; inserted)
```
(Note added on 29~December 2026: it is proved in \cite{ML} for $p=2$ only that the order $(\log[w])^{1/2}$ is attained; the upper bound is proved for all $p>1$. If all functions carry the same weight, the best exponents of $[w]$ are found in the later companion paper \cite{MSW} for two natural families: the components $R_1^{(1)},\dots,R_1^{(m)}$, $n\ge2$, and, if $p\ge2$, all components of the $m$-linear Riesz transforms together.)
```
2. `main.tex`, line 1699 (references, new entry [MSW]; inserted)
```
\bibitem{MSW} Curated by Paata Ivanisvili, \emph{Multilinear sparse operators and multilinear Riesz transforms on a weighted space}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `d159529ce0aebef7dd215198f4ae29e9`, `main.pdf` md5 `d76c5608edea0494c5b5ab45b0b5f378`, 39 pages. The text before: `main.tex` md5 `e14eb6fa5f0f08f6e488d3eaa4bee674`, `main.pdf` md5 `2f15a6b22d2a8cd1d9c1728fcef0a69a`.

## Final version (22 December 2026): both paper audits merged, results of part 3 added

Before (draft 1, the audited text): `main.tex` md5 6fde1591d44f68f7a12b6b63d0d28cae, 26 pages, 26 references. After: `main.tex` md5 e14eb6fa5f0f08f6e488d3eaa4bee674, 39 pages, 31 references.
Audit 1: ACCEPT WITH FIXES, fatal 0, major 0, minor 4. Audit 2: ACCEPT WITH FIXES, fatal 0, major 2, minor 7. All points are applied.

### 1. Fixes of the audits

"1-1" is issue 1 of audit 1, "2-m1" is point m1 of audit 2.

| Request | Place | Change |
|---|---|---|
| 1-2, 2-M1 | §1.4, references | arXiv:2608.22988 was withdrawn on 25 August 2026 (checked again on arXiv at the merge): sentence and entry deleted. No statement and no proof used it |
| 2-M2 | Theorem 5, §9, §14 | Theorem 5 without the logarithm, `code_audit2/optional_A.diff`; see 2 |
| 1-1, 2-m1 | §14, item 1 | the sentence is gone, the question is answered (Theorems 1(d), 2(c)) |
| 1-3, 2-m6 | after Corollary 3 | Janson has real multipliers in place of real kernels |
| 1-4 | abstract, §1 | "in dimension n ≥ 2" for one Riesz transform |
| 2-m2 | §1.2 | the norm on L^p(w) is defined by bounded functions with compact support |
| 2-m3 | §1.4 | Proposition 3.4 of Nieraeth is for one operator |
| 2-m4 | §1.4 | the constant [w]′_{A_∞} is comparable to the expression with Riesz transforms, which is written out |
| 2-m5 | §1.5, references | result of Rutsky for p-convex and q-concave spaces |
| 2-m7 | §9 | superfluous assumption deleted |

### 2. The logarithms in Theorems 4 and 5

**Both proofs in the paper were checked line by line by me, the merger.** The logarithms were removed only after this check.

- *Theorem 5.* Proof in the paper: Section 9, from the hostile audit of part 2 (addition A3). I checked it for paper audit 2 (`AUDIT_paper_2.md`, Section 3). The blind reconstruction of part 2 has a second, independent proof (Section 10.4), read again by the recorder of N028.
- *Theorem 4(b), (c).* Proof in the paper: Section 8, from the hostile audit of part 2 (addition A2), with my remark that a zero of all Ω_j at one unit vector is enough (`code_audit2/optional_B.diff`). Audit 1 has the same remark (its Section 6). The blind reconstruction of part 2 found both improvements independently (Section 9), with another weight, homogeneous of degree 0. I checked that proof, too, at the merge: the four kinds of blocks, the sums over the diagonals and the lower bound on one cube are right.

### 3. New results (part 3 of the target, `targets/sparse-information-loss-3/`)

| Place | Content |
|---|---|
| Theorem 1(a), Sections 2.5, 3 | the bound with [w]^{θ_p} for every family, one-sided kernels included; no non-degeneracy condition. Section 3 is new and shorter: "cubes that see each other" in place of permutations and rotations; the lemma on random lattices moved from Section 5 to Section 2.5 and holds for every dilation factor t |
| Theorem 1(d), Lemma 4.4, Sections 11, 12.1, 12.2 | (J) and \|Z\| = 0: exponent μ_p, and the power 2 of the norm up to a logarithm |
| Theorem 2(c), Section 10 | a common zero: μ_p and the power 2 cannot be lowered |
| Corollary 3(a), (e), Section 11.4 | the best exponent for all real-analytic kernels; examples for μ_p |
| Theorem 6, Sections 12.3, 12.4 | real-analytic kernels in the plane |
| Theorem 7, Section 13 | common zeros of positive measure |

**Theorem 6 for exceptional families.** The statement is given in full, with proof, and with a clear remark after the theorem: which families are exceptional, that their case rests on the additional argument in Section 12.4, that this argument is used nowhere else, and that it has not been confirmed by a second independent proof.

**Part 4 (m-linear operators)** does not fit: other operators, other weights, another method. It is one remark with a reference to the target (Section 14, item 6), in the wording of the sheet.

### 4. Smaller changes at the merge

- Abstract, §1.1–1.4 and §1.6 rewritten for the three exponents; the set Z of common zeros is introduced in §1.2.
- §1.5: for real-analytic kernels in the plane the exponent 2 in the theorem of Nieraeth is correct up to a logarithm.
- §2.1: formula (2.2) for the odd part of a multiplier. It replaces the explicit multipliers in the proof of Theorem 4(c).
- After Theorem 2: sharpness for Λ-Carleson families with every Λ > 1 (Lerner and Nazarov, Lemma 6.6; remark of the recorder).
- After Theorem 5: the bound for the maximal function.
- Remark 9.3: the function Ψ under the hypotheses of Theorems 1(d) and 6.
- §14: open questions rewritten.
- New references: Brummelhuis 1989, Hytönen 2012, Lerner–Moen 2013, Sawyer 1982 (data checked with Crossref), and the report of part 4.

### 5. Numbers of statements

Unchanged: Theorems 1, 2, 4, 5, Corollary 3 (as a whole), Proposition 7.1, Remark 4.3, Sections 1–9. Corollary 3(a), (b), (c), (d) of draft 1 are now (b), (c), (d), (f). Remark 9.4 (Banach function spaces) is now Remark 9.3, and Remark 9.3 is Remark 9.2. Section 10 (open questions) is now Section 14. Lemmas 3.1–3.3 of draft 1 are replaced by Lemmas 3.1–3.4.
