Curated by Paata Ivanisvili

# N132: paper audit 1 of paper/zygmund-union-transfer

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 7 (issues 1-7; issue 1 must be changed: a sentence of the introduction is not proved by the proposition that it cites), cosmetic 3 (issues 8-10). All theorems, corollaries, lemmas and propositions are true as printed, and their proofs are complete.

Remark on the task: the paper has no theorem of its own for arbitrary pairs and mu(E) > 1/2; it quotes this from the second paper (Section 1.1). Theorems A, B, C of the sheet are Theorems 1.2, 1.5, 1.7.
main.tex read: md5 7677f061cb5e843ad86e1790b678326b (version 1.0; commit a2d32bbda is contained in the checkout ef30cee9b); main.pdf md5 dec27ef2543b0a1f7f9b65c74729e740; sheet problem.tex md5 c0d86244000fdacb35dba55749fd28f2.
Started: Wed Dec 30 02:19:30 AM PST 2026
Rules: briefs/PAPER_AUDIT_BRIEF.md. The second auditor's report was not opened.

## Table of statements
| Statement | Verdict |
|---|---|
| Definition 1.1 and the remarks after it | VALID (issue 8: which form of the question) |
| Lemma 2.1 | VALID (Step 1 is new against the fourth paper; derived again) |
| Lemma 2.2, Remark 2.3 | VALID |
| Lemma 3.1, Theorem 1.5, Corollary 1.6 | VALID |
| Theorem 1.7 | VALID |
| Proposition 5.1 | VALID (all constants recomputed) |
| Lemma 6.1 | VALID |
| Theorem 1.2 | VALID |
| Theorem 1.2, J = 2 with (b) for (1,2) only | VALID |
| Corollaries 1.3, 1.4 | VALID |
| Corollary 1.8 | VALID |
| Corollary 1.9 | VALID |
| Proposition 8.1 | VALID; but Theorem 1.7 applies to its pairs (issue 1) |
| Lemma 8.3, Proposition 8.2 | VALID (own proof check and own program for q = 3, 4, 5, 7) |
| Section 8.3 (three spectra) | VALID (own proof check; 60 random examples) |
| Introduction, comparison, abstract | ONE SENTENCE NOT PROVED BY ITS REFERENCE (issue 1); credits and list of known results incomplete (issues 3-7, 10) |
| References and credits | data and quoted numbers correct; credits: issues 3, 4, 5, 9; quotation of Bonami: issue 7 |
| Sheet N132 | AGREES with the paper; its comparison is correct (it speaks of Theorem A only); credit S1, addition S2 |

## Section notes
### Section 2 - derived again
- Lemma 2.1: d(m) <= N(m)-1; Step 1: psi_n <= sigma_n^{1/2} off a set of measure sigma_n^{1/2}, N^2 sigma_n^{1/2} < 1 gives the translations; x in F_n-t_i means x+t_j in F_n-(t_i-t_j), so the integral is psi_n(t_i-t_j); Gram matrix -> unit matrix; mu(E*) >= 1-N sigma_n >= 1/2; contradiction with (2.1) for m = 1/2. No condition on R is used.
  Step 2: as in the fourth paper, Lemma 2.2; delta <= (b-b^2)/2 makes the choice of t_n possible, b' = b+delta/2 < 1. Correct.
- Lemma 2.2: Chebyshev, constants correct, also sigma = 0. Remark 2.3: c_M nondecreasing, M in M*, c_{M*} = c_M. Correct.
### Section 3 - derived again
- Theorem 1.5: every k not in Gamma_j has at most jT representations in H_j; hat H_j(0) = p_j because the sets are disjoint; (3.4) with K = (2/m)c_M(m/2)^{-1/2}; s > s_* and (JT/N)^{1/2} <= s_*/2 give eps > s_*^2/4. Heredity clear. Case J = 1: K = (2/m)^{3/2}. Correct.
### Section 4 - derived again
- Theorem 1.7: W has the squared norm <= K/N; |P_alpha gamma_l| = |e_{-s}P_alpha gamma_l|; N >= 4K/c^2. Correct.
### Section 5 - derived again
- Proposition 5.1: S -> S u (-S), h real, |h| <= 1+2L; psi depends on c and M_1 only; upper bound t+eta_0+c/32 = 3c/32+eta_0; mu(E minus E'') <= 4 eta_0/t = m/2 exactly for eta_0 = cm/128; components of J+1 points contain two points of one Lambda^(j) with difference in S^(J); c/4-3c/32-c/128 = 19c/128 > 3q_0/N for N >= 96q_0/c. eta_0 does not depend on L or R. Correct.
### Section 6 - derived again
- Lemma 6.1: Hall; #(Y_r n Y_r') <= R; I eps_1-I^2R/(2N) >= 3/2; classes: lambda in Lambda^(j) assigned => lambda' in Y_r^j, lambda' in Lambda^(j) assigned => lambda in Y_{-r}^j; |w|^2 <= 2J y o(r), sum o(r) <= 2d. Both bounds correct.
- 6.2: u: JR/N, v: J(J-1)T/N; ||h||^2 <= 1+4Jd; translations: at most q^L classes, |e_r(t)-e_r(t')| <= 2 pi/q; mu(B') >= m^2 mu(B)/2; (6.3), (6.4) with Lemma 2.2 for m^2/2; Jensen for chi; Parseval: #S_2 <= 8q^L/m^2; (6.6) recomputed; order eps_1, q, N, eps is possible; eps <= eta_0 gives the hypothesis of Proposition 5.1. Correct.
- 6.3: int_E |H| <= eps^{1/2}; K_+ in Gamma is enough because only W in L^2_Gamma is used; return to rho: (2R/N)^{1/2}+2(sigma_1+2 zeta)+2(R/N)^{1/2} <= 2(sigma_1+2 zeta)+4(R/N)^{1/2}. Correct.
### Section 8.1, 8.2 - derived again, with own programs
- 8.1: #L = #H = p^2(p+1), #I = p^3(p+1)^2, R = 1, M = p on I: correct (program for p = 2, 3, 5). (a): JR+J^2T, 4dp^3(p+1), one sign, n_H: correct, also for the weaker condition with J = 2. (b): 2 delta+2 delta+K^{-1/2} = 5K^{-1/2}: correct.
  *Observation:* the sets C_x = r_x+{s_L : x in L} u {t_H : x in H}, x in V, are clusters with R(C_x) <= 1, and every r != 0 has at most 2 representations by points of different clusters. So all these pairs belong to C(Z_1,2), and Theorem 1.7 applies to them (proof in issue 1; program for p = 2, 3).
- 8.2: Lemma 8.3 agrees with [RRT, Construction 15, Theorem 16]; Steps 1 to 5 correct; duality with the trace-dual basis; N odd, two intervals with at most (N+1)/2 integers, differences in an interval of N integers. Program for q = 3, 4, 5, 7: R(A_G) = 3, R(B_G) = 1, #K_G = q^2+q+1, R(K_G) = 3, (8.1) holds.
### Section 7 and Section 8.3 - derived again
- Corollary 1.3(b): at most d #(A n Lambda_1) special pairs, M(r) <= T for a difference with a non-special pair; reduction to disjoint sets does not increase M. 1.4(a), (b): correct, the sets contain 0. 1.9: both statements correct, also for sets that are not disjoint. (1.4): k = 0 for growth >= 3; sums of four: equal numbers of terms. 1.8(a): J^2R; (b): R+2, 2R+2K_0; (c): 2n; (d): R = 1, T = 1, d = 2. Correct.
- 8.3: all cases (#e, #f, #P, #Q) checked; the only repeated differences with a common part are special or belong to two edges. Correct.
### References
Crossref: [BSZ], [Bo], [Mi], [RRT], [Si] correct. [Zy1]: Zbl 0032.06301, correct. [RRT] (arXiv version) read: Construction 15 and Theorem 16 are the construction and the proof of Lemma 8.3. [BSZ] (arXiv version) read: (14) in Section 5 is the property (8.2), and there the name Sidon space is introduced. All numbers quoted from the five earlier papers were compared with their main.tex: correct. Not opened: Nazarov 1993, Zygmund, Mikheev, Bonami, Singer; the quotation from Nazarov agrees with the sheet and the earlier papers.
### Build and formal points
Compiled (three runs): 15 pages, no undefined reference, no overfull or underfull box; the text of the PDF in the repository is identical. Author line, pdfauthor and acknowledgments sentence correct; no other product or company name, no e-mail address.
### Programs (folder n132_AUDIT_paper_transfer_1_code; evidence only)
baer.py (Proposition 8.2, q = 3, 4, 5, 7), matrices.py (Proposition 8.1 and the clusters C_x), three.py (Section 8.3), lemma61.py (Lemma 6.1, random data): no contradiction.

## Issues: necessary changes
Every old text occurs exactly once in main.tex. The file with all ten changes compiles (16 pages); no number of a statement or formula changes.

**1. minor, unproved sentence (must be changed)** - Section 1.3, line 177.
Proposition 8.1 is about Theorem 1.2 only. Theorem 1.7 does apply to its pairs, with M = Z_1 and K = 2: take the clusters C_x = {r_x+s_L : x in L} u {r_x+t_H : x in H}, x in V. So the reference does not prove the sentence for "our theorems", and for repeated applications of the theorems it is not known. For one application of each theorem the statement is true; the complete proof is in issue 2. (Short alternative: write "Theorem~\ref{thm:main} with $\cM=\cZ_{R'}$ and fixed parameters does not contain" and omit issue 2; then the paper should at least say that Theorem 1.7 applies to these pairs.)
Old text:
```latex
On the other hand, our theorems with a family $\cM=\cZ_{R'}$ and fixed parameters do not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}).
```
New text:
```latex
On the other hand, none of our three theorems, applied once with $\cM=\cZ_{R'}$ and with fixed parameters, contains the results in (v) and (vi) (Proposition~\ref{prop:notin} and the remarks after its proof).
```

**2. minor (belongs to issue 1)** - end of Section 8.1, before the next subsection (line 535).
Proof for Theorems 1.5 and 1.7, and the fact that Theorem 1.7 applies to the pairs of Proposition 8.1. No number changes.
Old text:
```latex
\subsection{Popular differences that form large grids}\label{ss:baer}
```
New text:
```latex
\emph{The other two theorems.} The pairs of Proposition~\ref{prop:notin} satisfy the hypotheses of Theorem~\ref{thm:clusters} with $\cM=\cZ_1$ and $K=2$. For $x\in V$ let $C_x$ be the set of all $r_x+s_L$ with $x\in L$ and all $r_x+t_H$ with $x\in H$. The elements of $C_x-r_x$ are some of the numbers $s_L$, $t_H$, so $R(C_x)\le1$. A difference of an element of $C_x$ and an element of $C_y$, $x\ne y$, has the form $r_x-r_y+e-e'$, where $e$ and $e'$ are among the numbers $s_L$, $t_H$. It determines $x$ and $y$, and also $e$ and $e'$ if $e\ne e'$. If $e=e'$, then $e$ belongs to the only set in $\mathbf L$ or to the only set in $\mathbf H$ that contains $x$ and $y$. So every $r\ne0$ has at most two representations by elements of different clusters $C_x$.

But Theorem~\ref{thm:clusters} with $\cM=\cZ_{R'}$ and fixed $R'$, $K$ does not contain (v) and (vi) either. Take the pairs in Corollary~\ref{cor:cases}(d) for the incidence graphs of finite projective planes, with positive numbers $r_v$ that grow by factors of at least $10$. Then $M(k)\le1$ for all $k<0$ \cite[Example~5.2]{Iv4}, so they satisfy (v) and (vi). On the other hand $\Lambda_1\cup\Lambda_2\in\cC(\cZ_{R'},K)$ is possible only if the average degree of the graph is at most $R'+2K$ \cite[Theorem~3(a)]{Iv2}.

For Theorem~\ref{thm:transfer} with $\cM=\cZ_{R'}$ and fixed $J,T,R'$ we use the pairs of Proposition~\ref{prop:notin} again. Suppose that $\Lambda_1\cup\Lambda_2$ is a disjoint union of sets $\Lambda^{(1)},\dots,\Lambda^{(J)}$ with $\Gamma_1,\dots,\Gamma_J\in\cZ_{R'}$ as in Theorem~\ref{thm:transfer}, and let $p>J^2T$. Let $(L,H)\in\mathbf I$ and $k=s_L-t_H$. There are $i,j$ such that $a\in\Lambda^{(i)}$ and $b\in\Lambda^{(j)}$ for more than $T$ of the $p$ pairs $(a,b)\in\Lambda_1\times\Lambda_2$ with $a-b=k$. So $k\in\Gamma_i$ if $j\le i$, and $-k\in\Gamma_j$ if $i<j$. Hence there are $\sigma\in\{1,-1\}$ and $l\le J$ with $\sigma(s_L-t_H)\in\Gamma_l$ for at least $\frac1{2J}\#\mathbf I$ of the pairs $(L,H)\in\mathbf I$. As in part (a) of the proof it follows for large $p$ that there are $L\ne L'$ and at least $(p+1)/(8J^2)$ sets $H$ for which this holds for $(L,H)$ and for $(L',H)$. So $R'\ge R(\Gamma_l)\ge(p+1)/(8J^2)$, which is false for large $p$.

\subsection{Popular differences that form large grids}\label{ss:baer}
```

**3. minor (credit)** - Section 1.3, line 175.
The estimate behind Theorem 1.7 is Lemma 5.1 of the first paper, which is stated there for arbitrary clusters: if every cluster satisfies the inequality on E' with the constant c, and N'(r) <= K, then int_{E'}|g|^2 >= (c/2)||g||^2 outside a space of dimension <= 4K m'(1-m')/c^2, m' = mu(E'). With c = c_M(m') this is (N2) of Proposition 3.4 there. (N1) follows too: if 1/2 <= mu_* < 1 and 4K(1-mu_*) < c_M(1/2)^2, the dimension is 0 for mu(E') >= mu_*. So Proposition 3.4 gives Theorem 1.7 with an explicit bound. Only the general formulation is new.
Old text:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters}. For example,
```
New text:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and the general form of Theorem~\ref{thm:clusters}. The estimate behind Theorem~\ref{thm:clusters} is not new: by \cite[Lemma~5.1]{Iv1} only few orthogonal functions can be small on $E$ if the spectrum splits into such clusters, and together with \cite[Proposition~3.4]{Iv1} this lemma gives another proof of the theorem, with a bound that is explicit in terms of $c_\cM$ and $K$. On the real line the splitting into parts with a small interaction is in \cite[\S3.5]{N93}. For example,
```

**4. minor (credit)** - Section 1.3, line 175, last sentence.
Both parts of the proof of Corollary 1.6 are those of Nazarov's proof, as the paper itself says in Sections 2 and 3.1: his count of functions that are small on E (Lemma 3.1), and the enlargement of E by translations (Lemma 2.1). Only the compactness argument in the second part is different.
Old text:
```latex
The proof of Corollary~\ref{cor:naz} is also new as far as we can tell; it gives no explicit bound.
```
New text:
```latex
The proof of Corollary~\ref{cor:naz} has the two parts of Nazarov's proof, a count of the orthogonal functions that are small on $E$ and an enlargement of $E$ by translations. As far as we can tell, the compactness argument in the second part is new (Lemma~\ref{lem:red} and \cite[Lemma~2.2]{Iv4}); it gives no explicit bound.
```

**5. minor (belongs to issue 4)** - abstract, line 49.
The same.
Old text:
```latex
The proofs are short and include a new proof of the theorem for one set, without an explicit bound.
```
New text:
```latex
The proofs are short; for one set they give a version of Nazarov's proof without an explicit bound.
```

**6. minor** - Section 1.3, line 173.
The list is not complete: bounds for all unions in special classes of sets E (first and third paper) and for mu(E) > 1/3 (fourth paper) are missing, so the last sentence is misleading.
Old text:
```latex
There are also bounds for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}. We know of no other uniform bounds for unions of spectra.
```
New text:
```latex
There are also bounds that hold only for certain sets $E$: for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}, or if $E$ belongs to a fixed class of sets that are not rough, for example if $E$ is a union of a bounded number of arcs \cite[Theorem~1.5]{Iv1}, \cite[Theorem~1.2]{Iv3}; and for the unions of two sets from $\cZ_R$ with $\min\{M(k),M(-k)\}\le R$ for all $k\ge1$ if $\mu(E)>\frac13$ \cite[Theorem~1.3]{Iv4}. We know of no other bounds in terms of $\mu(E)$ for unions of spectra.
```

**7. minor (quotation)** - Section 1.3, line 164.
Bonami's theorem is about sums of exactly d terms with ratios at least 3 (so it is quoted in the second paper and on the sheet), not about every lacunary sequence.
Old text:
```latex
for sums of a bounded number of terms of a lacunary sequence it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```
New text:
```latex
for the set of all sums $\pm N_{j_1}\pm\dots\pm N_{j_d}$ with $j_1>\dots>j_d$, where $N_{j+1}\ge3N_j>0$ for all $j$, it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```

**8. cosmetic** - after Definition 1.1, line 82.
This is the strong form of the question; its equivalence with the form for single pairs should be quoted.
Old text:
```latex
and his question is whether the unions of two sets from $\cZ_R$ form a uniform family.
```
New text:
```latex
and his question is whether the unions of two sets from $\cZ_R$ form a uniform family for every $R$. (The question whether there is, for every pair of sets with $R<\infty$, a bound in terms of $\mu(E)$ that may depend on the pair is equivalent to this one \cite[Theorem~1.1]{Iv1}.)
```

**9. cosmetic (credit)** - Section 3.2, line 282.
The functions H_j and the order j = J, ..., 1 are those of the proof of Proposition 5.1 in the fourth paper (there G_j).
Old text:
```latex
so that $p_1+\dots+p_J=1$. By \eqref{eq:gAB}
```
New text:
```latex
so that $p_1+\dots+p_J=1$. We use the same functions as in the proof of \cite[Proposition~5.1]{Iv4}. By \eqref{eq:gAB}
```

**10. cosmetic** - Section 1.5, line 191.
Theorem 1.1 of the fourth paper gives the condition on the number of scales on both sides of 0; Theorem 1.3 is about mu(E) > 1/3 only.
Old text:
```latex
More necessary conditions are in \cite[Theorem~1.3]{Iv4} and \cite[Corollary~1.8]{Iv5}.
```
New text:
```latex
More necessary conditions are in \cite[Theorems~1.1, 1.3]{Iv4} and \cite[Corollary~1.8]{Iv5}.
```

## Sheet N132
Items "Theorem A, B, C", their relation to the numbered items, the outline and the open part are correct.
**S1 (credit, as issues 3 and 4), lines 237-238.** Old:
```latex
B and~C and the proof of Nazarov's theorem without
explicit bound are new.
```
New:
```latex
B, the general form of Theorem~C and the compactness argument in (1) are new. The estimate behind Theorem~C is Lemma~5.1 of the first paper; with Proposition~3.4 there it gives another proof of Theorem~C, with an explicit bound.
```
**S2 (addition, as issue 2), line 613.** Old: `the pairs of Proposition~8.1 of the sixth paper, by (xx)(b), and those` New: `the pairs of Proposition~8.1 of the sixth paper, by (xx)(b) or by Theorem~C with $\mathcal M=\mathcal Z_1$ and $K=2$, and those`
After the merger: "version~1.0, paper audits pending" (line 650).

## Optional improvements
1. Abstract: "We prove that the unions of $J$ sets with $R\le R_0$ with the following property form a uniform family: after the removal of pairs ..." (the printed "form a uniform family if" can be read as a statement on all unions).
2. Section 1.1: after \cite{Zy,Zyg} add "; see also \cite[\S3.4]{N93}" (the general form with R < infinity is quoted from there in the first paper).
3. Section 8.4: explicit bounds are possible for all three theorems. (2.1) says that fewer than N(m) orthonormal functions are small, which is (N2) of \cite[Proposition~3.4]{Iv1}; Step 1 of Lemma 2.1 gives (N1) with explicit constants, because it only uses N(1/2) and eps(1/2). So the restriction to unions of a bounded number of sets from \cZ_R is not needed.
4. Corollary 1.8(d): "distinct nonzero" can be omitted; (1.4) implies that the r_v are different, and r_v \ne 0 is not used.
5. Section 1.3: say that the numbers "Construction 15, Theorem 16" are those of the arXiv version of [RRT], if the journal version differs.

Finished: Wed Dec 30 02:27:56 AM PST 2026
