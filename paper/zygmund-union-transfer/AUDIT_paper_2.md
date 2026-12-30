Curated by Paata Ivanisvili

# N132, paper `zygmund-union-transfer` (version 1.0): paper audit, auditor 2

**Verdict: ACCEPT WITH FIXES.** All theorems, propositions, lemmas and corollaries are VALID as printed; no constant has to be changed. One sentence of the comparison in Section 1.3 is not justified: the pairs of Proposition 8.1 are covered by the paper's own Theorem 1.7 (issue 1, major, only the text). Four minor issues concern credits and the list of known bounds, three are cosmetic.

Read: `paper/zygmund-union-transfer/main.tex` at commit a2d32bbda, md5 7677f061cb5e843ad86e1790b678326b, 647 lines, and the compiled PDF, 15 pages. Work from Wed Dec 30 02:14 AM PST 2026 to 02:32 AM PST. Automated reader. The report of auditor 1 was not opened. No git write command.

*Names.* "Theorems A, B, C" are the names on the sheet; in the paper they are Theorems 1.2, 1.5, 1.7. The bound for arbitrary pairs and μ(E) > 1/2 is not proved in this paper; it is quoted from [Iv2, Theorem 1] (Sections 1.1 and 1.3), and the quotation is correct.

## 1. Table of statements

Every proof was derived again from the text; "degenerate" lists the special cases I looked at.

| Statement | Checked | Result |
|---|---|---|
| Definition 1.1 and the paragraph after it | the largest c exists (closed condition, also for an empty family or Γ = ∅); subset of measure m; {{0}}: c(m) = m | VALID |
| Theorem 1.2, J general (6.2) | decomposition u, v, w, g; norms JR/N, J(J-1)T/N, 4Jdε_1; Bohr set of measure >= q^{-L}; mean of μ((E-t)∩(E-t')) >= m^2; Lemma 2.2 with m^2/2; ζ = 4σ_2m^{-2}c(m^2/4)^{-1/2}; average over B' by Jensen; #S_2 <= 8q^L/m^2; (6.6) recomputed; order ε_1, q, (L, L_2), N, ε(m); degenerate: S = ∅, Γ without 0, Γ = ∅, empty Λ^(j) | VALID |
| Theorem 1.2, J = 2 with (b) only for (1,2) (6.3) | H = N^{-1}ΣP_1γ_l conj γ_l; ∫_E abs H <= ε^{1/2}; abs of the constant term <= 1; return to the density: 2(σ_1+2ζ)+(2+√2)(R/N)^{1/2} <= ...+4(R/N)^{1/2}; N_0(2,R,m,2(L+L_2)) | VALID |
| Corollary 1.3 (a), (b) | disjoint reduction; b ≠ a is needed and is there; symmetry a <-> b | VALID |
| Corollary 1.4 (a), (b) | K_T does not grow when Λ_2 is replaced by Λ_2∖Λ_1; r = 0; iteration M_{i-1} = L(M_i,1,T_i) | VALID |
| Theorem 1.5 (3.2) | Ĥ_j(0) = p_j; at most jT representations; order J, ..., 1; s_* from K, J; T, N enter only through (JT/N)^{1/2} | VALID |
| Corollary 1.6 | K = (2/m)^{3/2} | VALID; for the word "new" see issue 4 |
| Theorem 1.7 (Section 4) | N >= 4K/c^2; translates; finite Λ | VALID; for the credit see issue 3 |
| Corollary 1.8 (a)-(d) | J^2R; R+2, 2R+2K_0; 2n; (d): R(Λ_1), R(Λ_2) <= 1, M(x-y) = 1 for w not in {u,v}, also if r_u+r_v is some r_w (then b ≠ a excludes it); (1.4) for ratio 3 (strict inequality) and for sums of four | VALID |
| Corollary 1.9 | negation for infinitely many n; pairs that disappear; X_n = ∅ | VALID |
| Lemma 2.1 | Step 1: N(1/2) translations, σ_n > 0, Gram matrix, E^* of measure >= 1/2; Step 2: b < 1, constants δ, b' < 1 | VALID |
| Lemma 2.2, Remark 2.3 | σ = 0; monotonicity of c_M; M^* | VALID |
| Lemma 3.1, (3.1)-(3.3) | projection matrix; Cauchy-Schwarz | VALID |
| Proposition 5.1 | S ∪ (-S); t = c/16; 4η_0/t = m/2; q_0; components <= J points; 32-12-1 = 19 of 128; N_0 = 96q_0/c; η_0 independent of L, R | VALID |
| Lemma 6.1 | Hall; Bonferroni with exactly I sets: I ε_1 - I^2R/(2N) >= 3/2; 2J classes, in one class the assigned points are different; Σo(r) <= 2d | VALID |
| Proposition 8.1 (a), (b) | see section 1.1 | VALID |
| Proposition 8.2, Lemma 8.3 | see section 1.1 | VALID |
| Section 8.3 (three spectra) | all types (3,3), (3,2), (3,1), (2,2), (2,1), (1,1); disjoint reduction; d = 3 | VALID |
| Section 8.4 | only a remark | VALID |

### 1.1 Statements that only the integrator had read

- **Proposition 8.1.** Derived again: #L = #H = p^2(p+1), #I = p^3(p+1)^2, R(Λ_1), R(Λ_2) <= 1, M = p exactly on the numbers s_L-t_H. (a): of the p pairs at most JR lie inside one set, at most J^2T are not special (for J = 2 with one-sided (b) one uses k and -k); 4dp^3(p+1) <= ½#I for p+1 >= 8d; Cauchy-Schwarz gives (p+1)/32. (b): 2δ+2δ+K^{-1} <= 5K^{-1/2}. The hypotheses of [Iv5, Theorem 1.2(b)] and [Iv4, Corollary 1.2(b)] are satisfied as claimed. Own program `prop81_graphs.py`, p = 2, 3. **But see issue 1.**
- **Lemma 8.3.** Derived again (norm of c_0, number of reducible polynomials < q^3, injectivity of p -> p-c_0p^q, passage to (8.2)). It is Construction 15 and Theorem 16 of [RRT] with k = 3.
- **Proposition 8.2.** Steps 1 to 5 derived again: τ, θ, four eigenvectors in dimension 3; M_G in {1,q+1}; #K_G = q^2+q+1; duality for U^*; integers modulo N (differences lie in an interval with at most N integers); (8.1) with n_0(q+1)^2 >= n_0^2; #A >= n_0/4. The remark n/K >= q+1 is right for q >= 3 (2q^2 >= (q+1)^2). Own program `prop82.py` (written without looking at the integrator's programs), q = 3, 4, 5, 7: R(A_G) = R(K_G) = 3, R(B_G) = 1, all claims hold for the integers.
- **Section 8.3.** All six types of pairs of sets checked; also the reduction to disjoint sets. Own program with 4 to 16 triples: R(Λ_2) <= R, R(Λ_1), R(Λ_3) <= 1, one representation by non-special pairs.
- **Section 1.3 (comparison).** Compared with the five companion papers, statement by statement: section 3 and issues 1 to 6.

Programs and outputs: `EX/n132_AUDIT_paper_transfer_2_code/` (`prop81_graphs.py`, `clusters_prop81.py`, `prop82.py`, `lemma61.py`). The random test of Lemma 6.1 (300 trials, `lemma61_output.txt`) shows no violation.

## 2. Issues

Every old text occurs exactly once in main.tex. All new texts were inserted together in a copy; it compiles without errors, undefined references or overfull boxes (16 pages). The replacements are also in `EX/n132_AUDIT_paper_transfer_2_code/replacements.py` (run it in a copy of the paper folder; it writes `patched.tex`).

**Issue 1 (major; Section 1.3, line 177, and Section 8.1, line 515).** "Our theorems with a family Z_{R'} and fixed parameters do not contain the results in (v) and (vi) (Proposition 8.1)" does not follow from Proposition 8.1. That proposition treats only the family L_* of Theorem 1.2. *Its pairs are contained in Theorem 1.7 with M = Z_1 and K = 2:* let C_x = {r_x+s_L : x in L} u {r_x+t_H : x in H}, x in V. These clusters lie in translates of {s_L} u {t_H}, a set with R = 1, and r_x-r_y+u-u' with x ≠ y determines x, y, u, u' if u ≠ u', while r_x-r_y has at most two representations across clusters (one L and one H contain both x and y). Checked by program for p = 2, 3 (`clusters_prop81.py`): R({s_L} u {t_H}) = 1, at most 2 representations across clusters. No theorem is affected. For Theorem 1.7 the statement is true for another reason, which is in the companion papers: [Iv2, Theorem 3(a)] with [Iv4, Example 5.2].

Line 177, old:
```latex
On the other hand, our theorems with a family $\cM=\cZ_{R'}$ and fixed parameters do not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}).
```
new:
```latex
On the other hand, Theorem~\ref{thm:main} with a family $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) (Proposition~\ref{prop:notin}). Neither does Theorem~\ref{thm:clusters}: if the numbers $r_v$ in Corollary~\ref{cor:cases}(d) grow by factors of at least $10$, then these unions belong to the first class in (v) \cite[Example~5.2]{Iv4}, but for graphs of large average degree they have no decomposition into clusters as in Theorem~\ref{thm:clusters} with $\cM=\cZ_{R'}$ and fixed $R'$ and $K$ \cite[Theorem~3(a)]{Iv2}.
```
Line 515, old:
```latex
So Theorem~\ref{thm:main} with $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) of Section~\ref{ss:known}.
```
new:
```latex
So Theorem~\ref{thm:main} with $\cM=\cZ_{R'}$ and fixed parameters does not contain the results in (v) and (vi) of Section~\ref{ss:known}. Theorem~\ref{thm:clusters}, however, applies to these pairs, with $\cM=\cZ_1$ and $K=2$. In the notation of the following proof the clusters are the sets $C_x=\{r_x+s_L:x\in L\}\cup\{r_x+t_H:x\in H\}$, $x\in V$. They lie in translates of the set $\{s_L:L\in\mathbf L\}\cup\{t_H:H\in\mathbf H\}$, which belongs to $\cZ_1$. Let $\lambda=r_x+u$ and $\lambda'=r_y+u'$ be in different clusters, so $x\ne y$. If $u\ne u'$, then $\lambda-\lambda'$ determines $x,y,u,u'$. If $u=u'$, then $\lambda-\lambda'=r_x-r_y$ determines $x$ and $y$, and $u$ is the number of a set in $\mathbf L$ or in $\mathbf H$ that contains $x$ and $y$; there is at most one of each kind. This gives another proof of (b).
```

**Issue 2 (minor; Section 1.3, line 173).** "We know of no other uniform bounds for unions of spectra" is not correct. The companion papers contain bounds for all pairs and special sets E ([Iv1, Theorem 1.5]; [Iv3, Theorem 1.2(b)]), a bound for μ(E) > 1/3 ([Iv4, Theorem 1.3], quoted in Section 1.5 of this paper) and bounds for μ(E) >= m under a condition that depends on m ([Iv5, Theorem 1.2(a), Corollary 1.5]). [Iv4] and [Iv5] list the first ones themselves.

Line 173, old:
```latex
There are also bounds for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}. We know of no other uniform bounds for unions of spectra.
```
new:
```latex
There are also bounds that hold only for some of the sets $E$: for all unions of $J$ sets from $\cZ_R$ if $\mu(E)>1-\frac1J$ \cite[Theorem~1]{Iv2}, or if $E$ belongs to a fixed class of sets that are not too rough, for example if $E$ is a union of at most $n$ arcs \cite[Theorem~1.5]{Iv1}, \cite[Theorem~1.2(b)]{Iv3}; and, under conditions on the popular differences of two sets from $\cZ_R$, for $\mu(E)>\frac13$ \cite[Theorem~1.3]{Iv4} and for $\mu(E)\ge m$, where the condition depends on $m$ \cite[Theorem~1.2(a), Corollary~1.5]{Iv5}. We know of no other uniform bounds for unions of spectra.
```

**Issue 3 (minor, credit; Section 1.3, line 175).** Theorem 1.7 is called new without a word on its method. Splitting the spectrum into clusters, an estimate in every cluster and a Hilbert-Schmidt bound for pairs from different clusters is the method of [Iv1, Lemma 5.1 and proofs of Theorems 1.2, 1.3]; according to [Iv1, Section 1.4] it is Nazarov's [N93, §3.5], where it is used on the real line. The scheme of Section 3.2 (functions H_j, order j = J, ..., 1) is that of [Iv4, proof of Proposition 5.1]. New is the generality.

Line 175, old:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters}. For example,
```
new:
```latex
Theorem~\ref{thm:transfer}, in which $R(\Lambda^{(j)})=\infty$ is allowed, and Theorem~\ref{thm:clusters} in this generality. The method of Theorem~\ref{thm:clusters}, an estimate in every cluster and a Hilbert--Schmidt bound for the pairs from different clusters, is known: Nazarov used it on the real line \cite[\S3.5]{N93}, and for sets of integers it is \cite[Lemma~5.1]{Iv1}, from which the results in (ii) were derived. New are the clusters from an arbitrary uniform family, and that $\Lambda$ need not be a union of boundedly many sets from $\cZ_R$. The functions $H_j$ and the order $j=J,\dots,1$ in the proof of Theorem~\ref{thm:transfer} are those in the proof of \cite[Proposition~5.1]{Iv4}. For example,
```

**Issue 4 (minor, credit; abstract, line 49, and Section 1.3, line 175).** The proof of Corollary 1.6 is not new in substance: it consists of Lemma 3.1, which the paper itself calls Nazarov's count, and of Lemma 2.1, whose idea it credits to Nazarov. The case J = 1, D = 0 of [Iv4, Theorem 1.1] already gives a proof by compactness.

Line 49, old:
```latex
The proofs are short and include a new proof of the theorem for one set, without an explicit bound.
```
new:
```latex
The proofs are short. For one set they give a version of Nazarov's proof by compactness, without an explicit bound.
```
Line 175, old:
```latex
The proof of Corollary~\ref{cor:naz} is also new as far as we can tell; it gives no explicit bound.
```
new:
```latex
The proof of Corollary~\ref{cor:naz} follows Nazarov's proof: it consists of his count (Lemma~\ref{lem:sparse}) and of his argument with translations, here in a version by compactness (Lemma~\ref{lem:red}). It is short, but it gives no explicit bound. The case $J=1$ of \cite[Theorem~1.1]{Iv4} contains such a proof, too.
```

**Issue 5 (minor; Section 1.3 (vi), line 171).** The clusters of consecutive blocks are Corollary 1.7 of [Iv5], not Theorem 1.6. In Theorem 1.2 only (b) and (c) give uniform families; in (a) the condition depends on m.

Line 171, old:
```latex
with popular differences only between neighbouring blocks \cite[Theorems~1.2, 1.6]{Iv5}.
```
new:
```latex
with popular differences only between neighbouring blocks \cite[Theorem~1.2(b),~(c), Corollary~1.7]{Iv5}.
```

**Issue 6 (cosmetic; Section 1.3 (i), line 166).** Nazarov's bound is not explicit: the dependence of B(ε,R) on R is not given (see [Iv1, proof of Theorem 1.3]).

Line 166, old:
```latex
\item[(i)] $\cZ_R$, by Nazarov's theorem, which gives an explicit bound \cite[Theorem~3.6]{N93}.
```
new:
```latex
\item[(i)] $\cZ_R$, by Nazarov's theorem, which gives $C(E,\Lambda)\le\exp\{B\,\mu(E)^{-2-\eps}\}$ for every $\eps>0$, where $B$ depends only on $\eps$ and $R(\Lambda)$ \cite[Theorem~3.6]{N93}.
```

**Issue 7 (cosmetic; Section 1.3, line 164).** Bonami's Theorem 5 of Chapter IV (opened, p. 399) is about sums of exactly k different terms ±λ_n with λ_{n+1} >= 3λ_n.

Line 164, old:
```latex
for sums of a bounded number of terms of a lacunary sequence it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```
new:
```latex
for the sums $\pm n_{i_1}\pm\dots\pm n_{i_k}$ of $k$ different terms of a sequence with $n_{i+1}\ge3n_i$ it is due to Bonami \cite[Chapter~IV, Theorem~5]{Bon}, without a condition on $R$.
```

**Issue 8 (cosmetic; proof of Lemma 2.1, line 214).** "then so is" compares one difference with a family of independent variables.

Line 214, old:
```latex
If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then so is $t_i-t_j$ for $i\ne j$.
```
new:
```latex
If $t_1,\dots,t_N$ are independent and uniformly distributed on $\T$, then $t_i-t_j$ is uniformly distributed for $i\ne j$.
```

## 3. References and credits

| Reference and use | Checked | Result |
|---|---|---|
| [Na] Nazarov 1993/94: question (§3.4, after Corollary 3.7), Theorem 3.6, count, translations | **not opened:** the author's page answers with a browser check, the archived copy was not reachable from my machine. The quotation agrees word for word with the sheet N132 and with [Iv3, Section 1.3], which both give it as verbatim; volume and pages agree with the MathSciNet entry | OK, second hand |
| [Zy1] Zygmund 1948 | opened (scan of the volume), pp. 52-69: lacunary series and sums of m lacunary series (Theorem 6), one set E. The form with R(Λ) < ∞ is not stated there | OK for the method; optional item 2 |
| [Zy2] Trigonometric Series | not opened | - |
| [Bo] Bonami 1970, Chapter IV, Theorem 5 | opened (Numdam), p. 399 | OK after issue 7 |
| [Mi] Mikheev 1975 | bibliographic data and abstract (Math-Net.Ru); the statement on Λ(p)-sets was not compared with the text | data OK |
| [BSZ] | opened (arXiv v2): (14) in Section 5 is exactly (8.2); volume, number, pages OK | OK |
| [RRT] | opened (arXiv): Construction 15 and Theorem 16, q >= 3, n = 2k; data OK | OK |
| [Si] Singer 1938 | opened (AMS): perfect difference sets from lines; data OK | OK |
| [Iv1] Theorems 1.2, 1.3 for (ii) | text at a2d32bbda | OK |
| [Iv2] Theorem 1; Theorems 4, 5 for (iii); Sections 2.2, 2.3 | same | OK |
| [Iv3] Theorems 1.1, 1.2, Corollary 1.5 for (iv) | same; Theorem 1.2 is used in part (a) | OK |
| [Iv4] Theorem 1.1, Corollary 1.2 for (v); (b) for Proposition 8.1; Lemmas 2.2, 3.1; Theorem 1.3 | same | OK; see issues 2 to 4 |
| [Iv5] (1.3), Theorem 1.2(a)-(c), Corollaries 1.3, 1.4, 1.8 | same (md5 a980ac1c...) | OK; see issue 5 |
| "Corollary 1.3 for two spectra is contained in [Iv5, Corollary 1.3]", "it also contains Corollary 1.8(d)" | (a) and (b) of Corollary 1.3 give thinness on one side with Q = d, K = T | OK |
| "[Iv5, Corollary 1.4] follows from Theorem 1.7 and (v)" | clusters in the family of unions of at most J blocks; at most 2R+2K representations across clusters | OK |

## 4. Sheet N132 (problem.tex at a2d32bbda)

Theorems A, B, C agree with Theorems 1.2, 1.5, 1.7; the quotation, the special cases, the outline (1)-(4), "Relation to the numbered items" and the necessary condition (2) are correct. The false sentence of issue 1 is *not* on the sheet: it says "Theorem A ... does not contain (xvi) and (xx)", which is right. Changes needed:

**S1 (minor, credit; line 237).** Old:
```latex
As far as we can tell, Theorems~A (for $J\ge3$ or $\mathcal M\ne\{\{0\}\}$), B and~C and the proof of Nazarov's theorem without
explicit bound are new.
```
new:
```latex
As far as we can tell, Theorems~A (for $J\ge3$ or $\mathcal M\ne\{\{0\}\}$), B and~C are new. The method of Theorem~C, an estimate in every cluster and a Hilbert--Schmidt bound between the clusters, is that of (ii) and (iii) and goes back to
\cite[\S3.5]{N93}; the proof of Nazarov's theorem without explicit bound is a version of his proof by compactness.
```
**S2 (minor; line 592).** The list of hypotheses that give a bound for all E omits Theorem C. It is not a case of Theorem A with M = Z_{R'} and fixed parameters: by issue 1 the pairs of Proposition 8.1 satisfy Theorem C with M = Z_1, K = 2. Old:
```latex
the popular differences lie in a member of a uniform family (Theorem~A); the popular differences lie, on one side of $0$, in boundedly
```
new:
```latex
the popular differences lie in a member of a uniform family (Theorem~A); the union splits into clusters from a uniform family such that every $r\ne0$ has boundedly many representations by elements of different clusters (Theorem~C); the popular differences lie, on one side of $0$, in boundedly
```
**S3 (cosmetic; line 613).** "the pairs of Proposition~8.1 of the sixth paper, by (xx)(b)": write "by Theorem~C with $\mathcal M=\mathcal Z_1$, $K=2$, or by (xx)(b)".
**S4 (cosmetic; line 213).** (xx)(a) and (xxi)(c) are conditions that depend on m and do not define uniform families. Replace "(xvi) and (xx)--(xxii) below" by "(xvi), (xx)(b), (c), (xxi)(a), (b) and (xxii) below".

## 5. Formal points

First page and `pdfauthor`: "Curated by Paata Ivanisvili". Acknowledgments sentence present and in the required form; no other product or company names; no e-mail address. My own build (three runs): no errors, no undefined references, no overfull boxes, 15 pages, text identical with the PDF in the repository. The numbers of equations and theorems used in the text agree with the PDF. All 13 references are cited.

## 6. Optional items

1. Proposition 8.1(a) is also true for the family of Theorem 1.5 with M = Z_{R'}. Proof: for (L,H) in I at least p/J^2 of the p pairs (a,b) with a-b = k = s_L-t_H lie in one product Λ^(i) x Λ^(j); if p > J^2T, then k in Γ_i (j <= i) or -k in Γ_j (i < j). So for one j and one sign at least #I/(2J) pairs have ±(s_L-t_H) in Γ_j, and as in (a) R' >= (p+1)/(8J^2) for large p. One sentence would complete the comparison.
2. Section 1.1: after "[Zy1, Zy2]" add "see also [Na, §3.4]" (as in the fifth paper); for finite unions of lacunary sequences and one set E, up to finitely many frequencies, the result is Theorem 6 of [Zy1] and could be named at the beginning of Section 1.3.
3. Lemma 2.1: Nazarov states the expansion step with the count as a hypothesis in his preprint of 1995 ("Main lemma", see [Iv1, Section 1.4]); this is the closest older form of the lemma.
4. Section 8.2, Step 5: after the translation of A the set X consists of the k that belong to K_G modulo N *before* the translation; one word would help.
