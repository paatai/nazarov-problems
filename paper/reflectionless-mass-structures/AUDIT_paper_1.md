Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 4 minor, 6 cosmetic. The mathematics is correct; every proof was derived again. With the ten changes of Section 5 the paper can be final.
Paper: `paper/reflectionless-mass-structures/main.tex`, md5 `fd2245209ad895a0a1ac661899c19f79` (743 lines, 17 pages), read in the commit aeb7eb4b7, which contains c817dcbb8.
Started Wed Dec 30, 01:04 PT; finished: see the last line. The report of auditor 2 was not opened.

# N060, paper "Reflectionless measures on the line and their ordered masses": paper audit 1

## 1. Statements

| Statement | Result |
|---|---|
| Definitions 1.1, 1.2; text after them | VALID WITH FIX (change 1: the last atom if I = (−∞,0)) |
| Theorem 1.3 (existence and uniqueness for each mass structure) | VALID, with the convention of change 1 |
| Corollary 1.4 (measures invariant along a hyperplane) | VALID |
| Corollary 1.5 (periodic structures) | VALID; change 7 for S = ∅ |
| Theorem 1.6 (growth and balance) | VALID, C = C₃ |
| Proposition 2.1 (quoted facts), Lemma 2.3 (vague limits) | VALID; change 5 for the hypothesis in 2.1(iv) |
| Lemma 3.1 (trap), 3.2 (response), 3.3 (monotone systems) | VALID |
| Lemma 3.4 (squeezing), 3.5 (relaxation) | VALID |
| Lemma 4.1 (balance), 4.2 (two inequalities), 4.3 (scale function) | VALID, also the constants C₁ and κ |
| Remark 4.4 (both examples), Corollary 4.5 | VALID |
| Proposition 5.1 (compactness), Theorem 5.2 (existence) | VALID |
| Lemma 6.1 (edge), 6.2 (comparison with a trap), 6.3, 6.4 | VALID; change 6 (mass axes (α,∞)) |
| Proposition 6.5, Theorem 6.6 (uniqueness on a half-line) | VALID; change 10 (statement of 6.5) |
| Remark 6.7 (second proof) | VALID |
| Proposition 7.1 (convex map) | VALID |
| Theorem 8.1 (rigidity), Steps 0–4 | VALID |
| Section 9 (proofs of 1.3, 1.4, 1.5) | VALID |
| Remarks 10.1, 10.3 | VALID |
| Remark 10.2 | statement of facts without proof; change 9 |

## 2. The deciding steps, derived again

1. *Response (3.1), (3.2).* For a mass at the distance u from the gap i: p' = g_iA_i(u' − uφ_i) − βpφ_i, because b(u+g)g = gA·u + βp with b(u) = βu^(−1−β). Summed over all masses this is (3.1); the pair (i, i+1) gives the term −β(w_i+w_{i+1})g_i^(−β)φ_i. Also confirmed by finite differences.
2. *Lemma 3.3.* The formula for d_i' is correct; the coefficients of d_m, m ≠ i, contain only l ≥ i+2 and l ≤ i−1, so Lemma 3.2(i) applies.
3. *Lemma 3.4.* K_i = R_i + (1+β)τ; the hypotheses of Lemma 3.3 hold with K_0 and K_i − K_0. The scaled gaps increase and h_i^(1+β) ≤ w_i + w_{i+1}, so the limit is the equilibrium in the trap.
4. *Lemma 3.5.* For i = 0 the term −βe on the left side changes L_0 into L_0 + βe/g_0. The gaps stay bounded because ρ ≠ 0.
5. *Lemma 4.2.* (a) left side ≤ Φ(v) + Ψ(u) ≤ 16N⁺y^(−β)/(1−β), right side ≥ β2^(−4−β) y a(y); this gives C₁ = 2^(8+β)/(β(1−β)). (b) ν((y,8y]) ≤ (8y)^(1+β)a(y). (c) the case y = d > 0 by continuity from the right.
6. *Lemma 4.3.* RΛ' = (1+β)R^(1+β)a(R) = (1+β)(Λ − N); κ and C₃ are correct.
7. *Proposition 5.1.* Step 1: |Q_n(s)| is bounded above and below, with (5.2) and Λ_n(1) ≥ v − u. Step 2: h_n(2y) ≤ 2^(−c)h_n(y) at the points of the support, for K disjoint intervals; so θ_n → 0 and no mass escapes. Step 4: two labels that are not in one element of S cannot merge, by Lemma 4.2(b) with a partition at the label s_0.
8. *Theorem 5.2.* The hypotheses (i)–(iii) hold for the trap configurations; existence on the whole line does not use half-lines.
9. *Lemma 6.1.* e_0 > 0 would give re_0/2 = o(r).
10. *Lemma 6.2.* The momentum identities (6.1), (6.2) are correct; all terms have the claimed signs since G_i ≤ z_i for i ≤ l and G_j ≥ z_j for j > l.
11. *Proposition 6.5, Step 1.* The claim q_0 → 0 holds also if 0 is not an atom: the outer force on the largest point below −u exceeds c by at least κ_0, so the points between −u and −h/2 would have to hold it back; but their mass tends to 0.
12. *Proposition 6.5, Step 3.* Both differences in Lemma 6.2 are ≥ 0 and have integrals ≤ θ_k and ≤ θ_kM_l. The strict monotonicity of f(x,·) gives the positions beyond s_*.
13. *Proposition 7.1.* F_1 − F_0 = c − f_0 ≥ 0 is the right sign for Lemma 3.5; y/z has nonincreasing ratios, so the map from ν' to ν is convex.
14. *Theorem 8.1.* Step 2: Λ(u) ≥ u^(1+β)a(z_*), and r_− ≥ c_5r_+. Step 3: one factor 1 − ε for the length x' − x, the other distances do not increase, and |T(t)| ≤ ϑ'|t| on the far left; so D ≤ CεH_0. The order of the constants is right: first η, then ε, then Y. Step 4: c_2/2 ≤ η(C_3 + η) is false for small η.
15. *Section 9.* The limit Q* does not depend on ν¹, ν²; Theorem 8.1 is applied with Q = Q* and Q̃ = Q^i. The labels of ν¹ and ν² are moved by the same translation, which is what Corollary 1.5 needs.

## 3. Own tests (`n060_mass_paper_audit1_code/`, numerical, no proof)

- `t1.py`: Lemmas 3.4 and 3.5 for 40 random blocks: the ratios are monotone in the claimed direction. Lemma 4.2 for 60 equilibria in a trap: a(y)y^(1+β)/(C₁n) ≤ 0.007, N/(a y^(1+β)) ≤ 2.2, N/n ≤ 2.6.
- `t2.py`: a half-line with random masses, 50 to 1600 masses in the trap: the normalized positions converge. Two-sided masses 1, 5, 1, 5, … are equally spaced; the masses 1, 2, 6, … have period 3. (3.1) against finite differences: 3·10⁻⁹.
- `t3.py`: two-sided random masses. The normalized gaps for six smaller windows (100 to 1200 masses on each side) differ by less than 0.4 per cent from those for the largest one. The map from the half-line measure that begins at the label −j to the two-sided one is convex for j = 5, 20, 80, 320, 600, and near 0 it approaches an affine map: the gap ratio at the label 3 is 1.074, 1.021, 1.005, 1.001, 1.0004. This is what Proposition 7.1 and Theorem 8.1 say.

## 4. Sources and credits

- *[RP], version 18.* Compared with the use: Theorems A, F, I, X, IP*, T*(iii), 19.13; Corollaries M*, V*, 21.7; Lemmas 3.4, 19.1, 23.1; Propositions B, 19.5; Remarks 2.9, 3.8. All say what is used. One hypothesis is quoted in a form that does not fit §6.2 literally (change 5).
- *[JNRT]* (arXiv source): the definitions of §3.5 and the quotation from §5 are correct, word for word; the three examples are there.
- *[GK]* (arXiv source): the theorem is quoted correctly, but the question is Benjamini's (change 3). *[Fe]*: 1 < σ ≤ 2, correct.
- *[PR]* (arXiv:0805.4439): the paper does not contain the parametrization by a point and a sign in each gap; the word "gap" does not occur in the source. The statement is Theorem 1.5 of another paper of the same authors (arXiv:1005.2149), and it needs a hypothesis: certain measures have no singular part on the spectrum. *[Cr]* (introduction and beginning of Section 5 read): coordinates (μ_j, σ_j) on a torus, if the lengths of the gaps have a finite sum. See change 2.
- *[RAD]*, Theorem 1.6(b) with k = 1, N = 2 and the product with R^(d−2): two orthogonal hyperplanes, one s; correct. *[UL]*: Theorems 1.1 and 1.3 of the draft; correct.
- *[Mc]* (author's copy): on the line the interpolation is the monotone one, and Proposition 1.2 is the convexity of the interaction energy; the credit is right (see also Section 6, 4). The bibliographic data of [Cr], [GK], [JNRT], [Mc], [PR] agree with Crossref.
- A search on 30 December 2026 found no earlier description of the equilibria for 0 < β < 1 by ordered masses. A note of 3 December 2026 on Zenodo (Z. He; the record answers 410, so I saw only the summary) concerns equal masses and summable forces; it does not touch this paper.

## 5. Necessary changes (each old text occurs exactly once; all changes together were built in a copy: 17 pages, no error, no overfull line)

**1. MINOR. Definition 1.2 (line 84): the last atom on the axis (−∞,0).** If I = (−∞,0) and the last mass is an atom, its interval is (s,0], and this is not a subset of I. So, read literally, Theorem 1.3(b) and the sentence "So the k-reflectionless measures are exactly …" omit all these measures, for instance the mirror image of a half-line sequence. The same convention is used in Section 5 for the label intervals (α_n, ω_n).
Old:
```latex
The \emph{mass structure} of $\nu$ is the family $S$ of the intervals $(s,s']$, one for each atom. If $I=\R$, it is defined up to a translation.
```
New:
```latex
The \emph{mass structure} of $\nu$ is the family $S$ of the intervals $(s,s']$, one for each atom. If $I=\R$, it is defined up to a translation. By convention, $(s,s']\subset I$ allows that $s'$ is the right end point of $I$; for $I=(-\infty,0)$ the interval of a last atom is $(s,0]$.
```

**2. MINOR. Section 1.3 (line 117): the parametrization in the logarithmic case.** It needs a hypothesis on the closed set, and [PR] is not the source.
Old:
```latex
There one prescribes the spectrum, a closed set, and parametrizes the reflectionless operators with this spectrum by a point, and a sign, in each of its gaps; see Craig \cite{Cr} and Poltoratski and Remling \cite{PR}.
```
New:
```latex
There one prescribes the spectrum, a closed set. Under suitable conditions on this set, the reflectionless operators with this spectrum are parametrized by a point, and a sign, in each of its gaps; see Craig \cite{Cr} and Poltoratski and Remling \cite[Theorem~1.5]{PR}.
```
Old:
```latex
\bibitem{PR} A.~Poltoratski and C.~Remling, \emph{Reflectionless Herglotz functions and Jacobi matrices}, Comm. Math. Phys. \textbf{288} (2009), no.~3, 1007--1021; arXiv:0805.4439.
```
New:
```latex
\bibitem{PR} A.~Poltoratski and C.~Remling, \emph{Approximation results for reflectionless Jacobi matrices}, Int. Math. Res. Not. IMRN 2011, no.~16, 3575--3617; arXiv:1005.2149.
```

**3. MINOR. Section 1.3 (line 119): credit for the question.** [GK] and [Fe] both attribute it to Benjamini.
Old:
```latex
For equal atoms on the whole line and forces that are summable, Georgakopoulos and Kolountzakis \cite{GK} asked whether all equilibria are arithmetic progressions, and proved it if some gap has the largest or the smallest length.
```
New:
```latex
For equal atoms on the whole line and forces that are summable, Benjamini asked whether all equilibria are arithmetic progressions. Georgakopoulos and Kolountzakis \cite{GK} studied this question for all decreasing forces, and proved that the answer is yes if some gap has the largest or the smallest length.
```

**4. MINOR. Section 1.3, last sentence (line 121): what is quoted.** Corollary 1.4 also uses [RP, Theorem A], and the case S = ∅ of Theorems 5.2, 6.6 and 1.3 uses [RP, Theorem I, Proposition B, Corollary V*]. These are not in Section 2.
Old:
```latex
We use these facts, which are listed in Section~\ref{sec:facts}, and give complete proofs of everything else.
```
New:
```latex
We use these facts, which are listed in Section~\ref{sec:facts}, the reduction to the line \cite[Theorem~A]{RP}, and, for measures without atoms, the examples $m_1$ and $t_+^{\beta/2}\,dt$ and their uniqueness \cite[Proposition~B, Theorem~I, Corollary~V$^*$]{RP}. We give complete proofs of everything else.
```

**5. COSMETIC. Proposition 2.1(iv) (line 154): hypothesis on the partitions.** In §6.2 the enumeration is that of S, not that of the atoms in Ω, so "the first n atoms of ν in Ω" is not literally satisfied by P_n(M). The new form follows from [RP, Proposition 19.5(c)] by passing to subsequences, and it is what §6.2 and Section 7 use.
Old:
```latex
Consider partitions $P_1,P_2,\dots$ such that the first $n$ atoms of $\nu$ in $\Omega$ (in a fixed enumeration) are intervals of $P_n$ and all other intervals of $P_n$ have length at most $1/n$.
```
New:
```latex
Consider partitions $P_1,P_2,\dots$ such that every atom of $\nu$ in $\Omega$ is an interval of $P_n$ for all large $n$, and all intervals of $P_n$ that are not atoms have length at most $1/n$.
```

**6. COSMETIC. Beginning of the subsection on good labels (line 523): shifted mass axes.** Lemma 6.3 speaks of mass axes (α,∞) before they are explained.
Old:
```latex
with $\{Q\le b\}=\{s\in I\colon s\le M\}$. Good labels are not interior to elements of $S$.
```
New:
```latex
with $\{Q\le b\}=\{s\in I\colon s\le M\}$. Good labels are not interior to elements of $S$. Here and below we also allow the mass axes $(\alpha,\infty)$ and $(-\infty,\alpha)$ with $\alpha\in\R$; they arise from $(0,\infty)$ and $(-\infty,0)$ by a translation of the labels.
```

**7. COSMETIC. Proof of Corollary 1.5 (line 709): S = ∅.** The form of the uniqueness that is used was proved for S ≠ ∅.
Old: `two quantile functions of $k$-reflectionless measures with the same family $S$ of label intervals differ by an affine map.`
New:
```latex
two quantile functions of $k$-reflectionless measures with the same family $S$ of label intervals differ by an affine map. (If $S=\emptyset$, both are affine functions of the label.)
```

**8. COSMETIC. Line 712: working note in the source.** Delete the line `% RESERVED for a section "Measures with (d-1)-dimensional symmetry": text R4, Theorems E and E'. In its checks; not included.`

**9. COSMETIC. Remark 10.2 (line 721): facts without proof or reference.** They are proved in the texts behind the items (30)–(32) of the sheet, which are in no paper.
Old: `The comparison with a trap in Lemma~\ref{lem:compare} takes its place.`
New:
```latex
The comparison with a trap in Lemma~\ref{lem:compare} takes its place. We do not use the first two facts, and we omit their proofs.
```

**10. COSMETIC. Proposition 6.5 (line 552): the statement is weaker than its use.** In the proof of Proposition 7.1 the good labels M_k have to be good for ν as well, and ν is not one of the "such measures" of Proposition 6.5. The proof of 6.5 gives what is needed, since Step 2 starts from arbitrary labels of Lemma 6.3; the statement should say so.
Old:
```latex
They can be chosen common to finitely many such measures with the same $S$, and each $n_k$ may be replaced by any larger number, after passing to a subsequence.
```
New:
```latex
For $M_k$ one can take a subsequence of any good labels as in Lemma~\ref{lem:goodlabels}. So $M_k$ and $n_k$ can be chosen common to finitely many such measures with the same $S$, and the $M_k$ can also be good for further measures. Each $n_k$ may be replaced by any larger number, after passing to a subsequence.
```

## 6. Optional

1. Section 1.3: [GK] credits Ulam (*Problems in Modern Mathematics*, Chapter VII, §4) with the remark that different masses have equilibria that are not equally spaced. One sentence would fit: "Ulam observed that for different masses there are equilibria that are not equally spaced; see [GK]." (I did not open Ulam's book.)
2. Remark 10.1: for alternating masses [RP, Proposition B] shows only that the equally spaced atoms are an equilibrium; that they are the only one is Theorem 1.3. Write "by \cite[Proposition~B]{RP} and Theorem~\ref{thm:main}".
3. Abstract: "If the total mass is finite, the measure is a single atom" holds for nonzero measures.
4. Section 1.3, McCann: his potentials are convex on the whole space. One may add "on the line convexity on each half-line suffices, since monotone maps keep the order".

## 7. Comparison with the sheet, item (36), and formal points

- The theorem of item (36) agrees with Theorem 1.3 and Corollaries 1.4, 1.5: same definition of the mass structure, same three axes, same uniqueness. The outline agrees with Lemmas 4.2, 4.3 and Sections 6–8. One difference: the outline gets existence on the whole line from half-lines (32); the paper gets all three axes directly from equilibria in a trap.
- *Sheet, same defect as change 1.* Old: `An atom of mass $w$ is an interval $(s,s']\subset I$ of length $w$ on which $Q$ is constant.` New: `An atom of mass $w$ is an interval $(s,s']\subset I$ of length $w$ on which $Q$ is constant; for $I=(-\infty,0)$ also $s'=0$ is allowed.`
- *Sheet, when the paper is final.* Old: `draft, not yet audited as a paper; it contains (36)`. New: `paper final, passed two independent paper audits; it contains (36)`.
- First line, author line, acknowledgment and PDF data are correct; no names of companies, no e-mail addresses. My build has the text of the stored PDF: 17 pages, no overfull line. All nine references are cited. [UL] is still a draft; its title should be compared again when it is final.

## 8. What was not checked

The proofs in [RP] (final paper) were not read again; I compared the statements. Ulam's book was not opened; [Cr], [Mc] and arXiv:1005.2149 were read only in the parts that are quoted. The numerical tests are no proofs.

Programs, their output, the changes as a diff and as a script: `n060_mass_paper_audit1_code/`. main.tex with all ten changes has the md5 `fc95998244bc167cd6ca4cccbb061b4d`.

Finished: Wed Dec 30 01:30:52 AM PST 2026
