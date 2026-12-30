Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 5 in the paper, 3 on the sheet. Cosmetic: 4 in the paper, 2 on the sheet. No statement and no number of the paper changes.

Paper audit 1 of `paper/a1-weak-type-exact` (N027, version 3, commit babe29bbb). md5 of the main.tex read: `c64aac485a3e6ef1573ce55bab8fcb91`. Sheet: `problems/N027-.../problem.tex` of the same commit. Start 30 December 2026, 6:01 AM PST; end 7:01 AM PST. The report of the other auditor was not opened.

## Method

Every proof was derived again line by line, with all constants. First the parts with one reader only: Section 3, Section 2.10, Remark 2.15, the certificate for the upper bounds; then all other sections. The points 1-13 of STATUS.md were attacked in this order of priority. Short own programs (list below) tried to refute Sections 3, 5, 9, 10, 11.

## Table of all statements

| Statement | Verdict | Remarks |
|---|---|---|
| Theorems 1.1, 1.2, 1.3 (finite trees, C*) | VALID | Sections 5, 6; lattice solution for Q = 2 agrees with (1.11) from below, C*(1.5), C*(2), C*(5) recomputed |
| Theorem 1.4 (a), (b) | VALID | Section 7 |
| Theorem 1.5 (a), (b), (c) | VALID | Section 4 and end of 5.7 |
| Theorem 1.6 (a), (b), (c) | VALID | Sections 8, 9; θ₁, θ₂, θ₃ recomputed |
| Theorem 1.7 (a), (b), (c), Remark 2.9 | VALID | all K steps, the shift (2.8), all s, recursion from above |
| Theorem 1.8 (a), (b), (c), Lemmas 2.10, 2.11 | VALID | Steps 1-4; λ, μ, z_*; children on the boundary |
| Theorem 1.9 (a), (b), (c), (d), Lemmas 2.12-2.14 | VALID | the eight corners, the ends for b_+; e_1+Q/K+h = ρQ; e_0 ≤ Q²/K; box, 4^{-N}; slopes at the nodes |
| **Theorem 1.10** (sheet: Theorem 8), every d ≥ 1 | VALID | 2.10: λ' = q², errors e_k, taut string; 3.4: Lemma 3.12, equality at b = C, (1.20), uniqueness, existence, case b_∞ = C |
| **Theorem 1.11** (a), (b) (sheet: Theorem 9), every d ≥ 1, all step weights | VALID | Section 3; the proof gives 66 in place of 486 |
| Theorem 1.12 | VALID | Section 10 |
| Theorem 1.13 (a), (b), (c) | VALID | Section 11 |
| Lemma 2.1 (a), (b), (c) | VALID |  |
| Lemma 2.1 (d), (e) | VALID WITH FIX | issues 2 and 1 (only the class ε_J = ±1 is concerned) |
| Remark 2.2, Lemmas 2.3-2.6, Proposition 2.7, Lemma 2.8 | VALID |  |
| **Remark 2.15** (C(Q) computable for rational Q) | VALID | upper: rational tables, Theorem 1.9(b); lower: rational points are dense in the polyhedron of the data on a fixed tree |
| Lemma 3.1 | VALID | continuity: issue 9 |
| Lemma 3.2 (a), (b), n finite and n = ∞ | VALID | Step 1 (M ≥ 1, order), Step 2 (y(t) ≤ 0), Step 3 (vertex of the simplex, d ≥ 2) |
| Lemma 3.3 | VALID | (b) is the step from pairs to all step weights |
| Lemma 3.4 | VALID | C_0 = 2Q, D_0, g_0 recomputed |
| Propositions 3.5, 3.6 | VALID | limit value κ²/63, so 66 is enough |
| Lemmas 3.7, 3.8, 3.9 | VALID | (3.12): 1+κQ = Q, no loss |
| Propositions 3.10, 3.11 | VALID | all numbers |
| Lemma 3.12 | VALID | also q = 0 |
| Section 4 | VALID |  |
| Lemmas 5.1-5.7, 5.9, 5.11, Propositions 5.10, 5.12, Remark 5.13 | VALID |  |
| Remark 5.8 and (1.21) | VALID WITH FIX | a = b, issue 6 |
| Lemmas 6.1-6.3 | VALID |  |
| Lemmas 7.1-7.4, Proposition 7.5, Lemmas 7.6, 7.7 | VALID |  |
| Theorem 8.1, Lemmas 8.2-8.6, (A), (B), (C) | VALID |  |
| Lemmas 9.1-9.7 | VALID |  |
| Lemmas 10.1, 10.2, Proposition 10.3, Sections 10.3, 10.4 | VALID |  |
| Lemmas 11.1-11.6 | VALID |  |
| Section 12, table of lower bounds | VALID | hypotheses of Theorem 1.9(c) checked again in rational arithmetic; the values of U at the nodes were not computed again |
| Section 12, three upper bounds (not proved in the paper) | logic VALID; reference: issue 3 | see the section on the certificate |

## The points that only the integrator had read

1. **Lemma 3.2 (data of order ≤ n).** The multiplier M = (Q-(1-ϖ)s_-)/(ϖs_+) is ≥ 1, and the order of the joined data is ≤ n. In Step 2, Θ(t) ≤ h(tz) where y(t) ≤ 0, because then ĝ_{n-1} ≤ g_{n-1} ≤ h and X_{y/Q}[h] = h; so the supremum may be taken over all t, and Jh is ray-convex. In Step 3 the maximum over the m_i > 1 is linear programming in the variables m_i s_i: all the excess goes to the child with the largest T_i/s_i, also for 2^d children. The mean z_- of the other children is on the same admissible line, so one triple is enough for every d.
2. **From pairs to all step weights (Lemma 3.3(b)).** A step weight with at most n increases is data of order ≤ n; a pair (w,m) at a leaf is a step weight on the leaf with one more increase. So C_{n-1} ≤ C_{[n]} ≤ C_n. Correct for every d.
3. **Lemma 3.4, Propositions 3.5, 3.6.** All identities for D̂, P̂, ĝ recomputed; the slopes at b = C', a, c_1. Numbers of 3.6: first bracket ≥ (4/9)κs, second ≤ (28/9)s, zero of the bound at κ²s/63 > κ²s/66.
4. **Lemma 3.9.** On M' one has X_{y/Q}[g] ≤ g+κy ≤ η-Λ|a-b|+κQη = X̃ exactly, because y ≤ Qη. No slack is needed.
5. **Theorem 1.10 for d ≥ 2.** Section 2.10 uses only concavity in a and in b, g(0,b) = Q-b/2, g(b,b) ≥ 0 and Lemma 2.13, all true for every d. Lemma 3.12: e_i ≤ max(e_{i-1},0)+v_i, Σv_i ≤ δq_*². Existence: the case b_∞ = C gives ρ = 0 near 0, then p(C+v) = O(v), against p ≥ cζ^{1-ε'}.
6. **Remark 2.15.** Correct as written.

## The certificate for C(3/2) ≤ 3.251067, C(2) ≤ 4.612177, C(3) ≤ 7.711651

Read: `n027_E2_audit_version.md` (md5 54617a4c…), Sections 2-5, and `code_E/verify.cpp` line by line against the text. The data files were not computed again.

- **Theorem 2** (conditions (K0)-(K6) imply U ≤ F+δs): VALID. Step 1 (concavity in the box, across the diagonal, across a = B with (K3)), Step 2 (order in p), Step 3 (F/s), Step 4 (affine in w, both ends), Step 5 (obstacle with (K4), induction on the depth, the outside by scaling).
- **Section 3** ((K6) is finite): VALID. Reduction to vertices (i)-(iv), error of the extension, Lemma 1 with E and with E_T after a change of sign, the criterion √R_0+√R_1 ≥ √E, contact.
- **Lemma 3 and (4.2):** VALID; C(Q) < ∞ is known (Theorem 1.3). The finite form of the hypothesis is correct.
- **Program:** `load` (contact and convex hull in p: (K0), (K5) exact), `basic` ((K1)-(K4), the modified values C_k(j) still satisfy both bounds of (K2)), outer nodes and `ERR`, `split` (list of vertices with the diagonal point, corners of the boxes, contact only for z_- in the box, R, E, T rounded to the safe side, factor t in the strip j = 0), final bound with δ = δ_0+ε: all agree with the text. In the exact version every comparison is between rational numbers.
- So the three bounds rest on: this logic (now two readers), the constructor's program in rational arithmetic, and the program of the first auditor (other method, balls). The sentence of Section 12 is right except for the reference (issue 3).

## Issues in the paper

**Issue 1** (minor), Lemma 2.1(e), proof, line 429.

For the multipliers $\pm1$ the function $U$ is concave only on horizontal and vertical segments of the $(a,b)$-plane (Lemma 2.1(c)), and the segment with fixed $y$ is neither. So "for fixed $y$, $U$ is concave in $x$" is not available for this class. The conclusion is true: with $a+b=2c$, $U(c,b,s)\ge\frac12U(a,b,s)+\frac12U(b,b,s)$, $U(c,a,s)\ge\frac12U(a,a,s)+\frac12U(b,a,s)$, $U\ge0$ on the diagonal, and then concavity in the second variable at $c$.

Old:
```latex
For fixed $y$, $U$ is even and concave in $x$, so $x=0$ is the worst case; and $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).
```
New:
```latex
Here $x=0$ is the worst case: if $a+b=2c$ in the coordinates \eqref{eq:ab}, then concavity in $a$ and in $b$, symmetry and $U\ge0$ on the diagonal give $U(c,c,s)\ge\frac12U(c,a,s)+\frac12U(c,b,s)\ge\frac12U(a,b,s)$. Moreover $0\le U(0,-c,s)\le\frac sQU(0,-c,Q)$ by (b), (d).
```

**Issue 2** (minor), Lemma 2.1(d), proof, line 423.

The choice $\varepsilon=0$ is not allowed in the class $\varepsilon_J=\pm1$. It is not needed: if $\psi<0$ on $J$, the gain of $J$ was 0, and the construction in (b) keeps the cost for every choice of the signs.

Old:
```latex
use the construction in (b), with $\eps=0$ if $\psi<0$ on $J$.
```
New:
```latex
use the construction in (b); if $\psi<0$ on $J$, the signs can be chosen arbitrarily, because the gain of $J$ was $0$ and the cost does not change.
```

**Issue 3** (minor), Section 12, upper bounds in decimals, line 2638.

Lemma 3.9 works with $U(\cdot,Q)$ only and gives $C\le a_0+C\eta/(2\Lambda)$, that is, $c_1(1-\eta/\theta)^{-1}$ in the present notation, without the factor $Q$. The bound with $Q$ needs the hypothesis for all $s$ and the barrier $\frac\eta QV(\nu(z-p),w,m)$ of Section 2.7.

Old:
```latex
As in the proof of Lemma~\ref{lem:rescaled}, a bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$.
```
New:
```latex
A bound of this form for $U$ gives $C(Q)\le c_1\bigl(1-\frac\eta{Q\theta}\bigr)^{-1}$. Indeed, let $p=(c_1,c_1)$, $\nu=\frac{Q\theta}\eta$ and $L(z,w,m)=\frac\eta Q\,V(\nu(z-p),w,m)$. If $\min(a,b)\le c_1\le\max(a,b)$, then $L=\frac wQ\eta-\theta m|x|\ge V$. In a splitting of a point with $a,b>c_1$ every child has a coordinate larger than $c_1$; so Step~4 of the proof of Theorem~\ref{thm:const}(a) applies without Step~3.
```

**Issue 4** (minor), Section 1.9, credits, line 370.

The order $Q\log Q$ from below was first proved for the Hilbert transform by Lerner, Nazarov and Ombrosi (Anal. PDE 13 (2020), 1939-1954); [IV17] says in its abstract that it follows their ideas, and the printed [NRVV18] cites them (Remark 2.4 there). The paper does not name them.

Old:
```latex
Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, and $\liminf
```
New:
```latex
Lower bounds: $\frac1{515}Q(\log Q)^{1/3}$ for $Q\ge4$ in \cite{NRVV18}, the order $Q\log Q$ in \cite{IV17}, following the ideas of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform, and $\liminf
```

**Issue 5** (minor), Bibliography, line 2661.

New entry for issue 4.

Old:
```latex
\bibitem[LOP]{LOP}
```
New:
```latex
\bibitem[LNO]{LNO} A.~K. Lerner, F.~Nazarov, and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal. PDE \textbf{13} (2020), no.~6, 1939--1954, \href{https://doi.org/10.2140/apde.2020.13.1939}{doi:10.2140/apde.2020.13.1939}; arXiv:1710.07700.
\bibitem[LOP]{LOP}
```

**Issue 6** (cosmetic), Remark 5.8 (and (1.21) for $a=b$), line 1411.

(1.21) is stated for $0<a\le b$, the reason is given for $a<b$ only. For $a=b<c^*$ formula (5.13) gives the same, and for $a=b\ge c^*$ one has $U^*(b,b,s)=0$ for all $s$, and both sides are 0.

Old:
```latex
(for $a<b$ by the proof of Proposition~\ref{prop:foliation}).
```
New:
```latex
(for $a<b$ by the proof of Proposition~\ref{prop:foliation}; for $a=b<c^*$ in the same way, and for $a=b\ge c^*$ both numbers are $0$).
```

**Issue 7** (cosmetic), Section 2.10, taut string, line 870.

The mesh $h$ is not used.

Old:
```latex
let $0<s_1<\dots<s_M=C'$ be nodes with the mesh $h$.
```
New:
```latex
let $0<s_1<\dots<s_M=C'$ be finitely many nodes.
```

**Issue 8** (cosmetic), Section 12, lower bounds, line 2631.

The stored number for $Q=1.2$ is $1.2-4.4\cdot10^{-17}$; the text names only 1.05 and 1.1. The bound holds by monotonicity.

Old:
```latex
For $Q=1.05$ and $1.1$ the computation was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```
New:
```latex
For $Q=1.2$ the computation was made with a number $Q'<Q$, $Q-Q'<10^{-16}$, and $C(Q)\ge C(Q')$. For $Q=1.05$ and $1.1$ it was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```

**Issue 9** (cosmetic), Section 3, first paragraph (used in Lemma 3.1(b)), line 878.

Lemma 3.1(b) uses that $f$ is continuous. The text says "continuous if it is locally bounded", but a lower bound for $f$ is not mentioned. It is automatic: on a rectangle a separately concave function is at least the minimum over the four corners.

Old:
```latex
A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$; it is then continuous if it is locally bounded.
```
New:
```latex
A function on $\R^2$ is called \emph{separately concave} if it is concave in $a$ and in $b$. On a rectangle it is at least the minimum of its values at the four corners; so it is continuous if it is locally bounded above.
```

Each old text occurs exactly once. All replacements were applied to a copy and compiled three times: 60 pages, no undefined reference, no overfull box.

## Issues on the sheet

**Issue S1** (minor), Theorem 8 (t:char), definition of T(c), line 294.

"continuous" is missing (the paper has it). A concave function on $[0,c]$ may jump down at $c$; then $\int\phi'^2$ does not see the jump, and the first step of the proof, $g(c,c)\le\phi(c-)^2=0$, fails.

Old:
```latex
let $\mathcal T(c)$ be the set of all concave, nonincreasing functions $\phi$ on $[0,c]$
```
New:
```latex
let $\mathcal T(c)$ be the set of all continuous, concave, nonincreasing functions $\phi$ on $[0,c]$
```

**Issue S2** (minor), Section 2, first item (size of $C(Q)$), line 133.

Credit as in issue 4; the bibliography entry LNO as in issue 5.

Old:
```latex
$C(Q)\gtrsim Q\log Q$ (\cite{IV17}, preprint; one of its authors is the curator of this collection)
```
New:
```latex
$C(Q)\gtrsim Q\log Q$ (\cite{IV17}, preprint, following the ideas of Lerner, Nazarov and Ombrosi \cite{LNO} for the Hilbert transform; one of its authors is the curator of this collection)
```

**Issue S3** (minor), Bibliography of the sheet, line 511.

New entry for S2.

Old:
```latex
\bibitem{IV17}
```
New:
```latex
\bibitem{LNO} A.~K. Lerner, F.~Nazarov and S.~Ombrosi, \emph{On the sharp upper bound related to the weak Muckenhoupt--Wheeden conjecture}, Anal.\ PDE \textbf{13} (2020), no.~6, 1939--1954; DOI 10.2140/apde.2020.13.1939; arXiv:1710.07700.
\bibitem{IV17}
```

**Issue S4** (cosmetic), Numbers after Theorem 7, line 289.

As issue 8.

Old:
```latex
For $Q=1.05$ and $1.1$ the computation was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```
New:
```latex
For $Q=1.2$ the computation was made with a number $Q'<Q$, $Q-Q'<10^{-16}$, and $C(Q)\ge C(Q')$. For $Q=1.05$ and $1.1$ it was made with a number $Q'>Q$, $Q'-Q<10^{-16}$.
```

**Issue S5** (cosmetic), Section 3.6 (Credit and novelty), line 471.

The product name stands a second time, outside the disclosure sentence.

Old:
```latex
were made by automated readers ([product name]), not by human referees.
```
New:
```latex
were made by automated readers, not by human referees.
```

Applied to a copy and compiled: 19 pages, no undefined reference. Otherwise the sheet agrees with the paper (Theorems 1-11 and Proposition 4 of the sheet compared with 1.2-1.13 and 2.7). For the merger: "draft" and "paper audit pending" (lines 147 and 473), and in "State of the checks" the sentence "The remark on rational Q after Theorem 7 is new and has not been audited".

## Optional improvements

1. Theorem 1.11(a): the proof gives κ²/66. One could state 66 in place of 486 (line 302, and line 1050 "with 66 in place of 486"; sheet: Theorem 9 and its outline).
2. Section 1.9: after "is due to Lerner, Ombrosi and Pérez [LOP]" add "(see [NRVV18, Theorem 1.2])"; [LOP] is about Calderón-Zygmund operators.
3. Remark 2.15: add that each upper bound of Theorem 1.9(a) from a rational table is an algebraic number, so it can be compared with rational numbers.

## Sources

- Opened: [NRVV18], arXiv TeX file (compiled: quotation on p. 16, Theorem 2.4, Remark 2.5, Lemma 3.1, seven properties, 1/515 for Q ≥ 4, the two lemmas that are commented out) and the printed article (p. 2095: "Ideally we would like to find the formula for B, and therefore for B", "there are many roadblocks on this path"; the passage "too difficult for us" is not there); [NRVV15] and [IV17], arXiv TeX files; [MTS], Theorem 3 (equality of the Bellman functions, as used here). All quotations are exact.
- DOI data of all other entries compared with the Crossref records, arXiv numbers with arXiv: correct.
- Not opened: [Os21] (closed; the constant 1/432 is taken from the records of the project, Theorem 1.1 there), [Os17], [BL], [HJ], and the articles on o-minimal structures. The facts used from them (analytic cell decomposition for R_an,exp and for the Pfaffian closure; monotonicity theorem) are standard.

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: exact. No company names or e-mail addresses. No undefined references, no unused bibliography entries, no overfull boxes.

## Programs (folder `n027_paper1_audit_code`)

| Program | What it does | Result |
|---|---|---|
| `vertex_test.cpp` | g_0, …, g_n, g on a lattice from Lemma 3.2(b), d = 1 (Q = 2, 4) and d = 2 (Q = 2) | C_n increases; g_n(·,b) is affine on [C_{n-1},b] up to 1e-14; p increases and p/ζ decreases in ζ; local exponents of D between 1.2 and 1.6 away from the lattice scale |
| `phi_test.py` | (1.20) on these data | φ concave, ∫φ'² = 0.499 (h = 1/16), equality at b = C, (i) up to the lattice error |
| `lower_table_check.py` | hypotheses of Theorem 1.9(c) for the seven files, rational arithmetic | all hold, printed digits correct |
| `cstar.py`, `finite_trees_test.py` | r from (1.8); lattice solution for finite trees, Q = 2 | values of Section 12 confirmed; the lattice solution increases to (1.11) |
| `star_test.cpp` | (11.5) and convexity of Λ_α, d = 1, 2, 3, 113-bit arithmetic | 7.3 million cases, no violation |
| `jump_inf_test.cpp` | Lemma 9.7 and (C4), d = 1, 2, 3 | 5.9 million cases, no violation |
| `loc_test.py` | the function T of Section 10.2 | no violation |
