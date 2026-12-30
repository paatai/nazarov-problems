Curated by Paata Ivanisvili

# Paper audit dcs 1 (hostile referee 1): N017, "Two weights for Calderon-Zygmund operators: one doubling measure, and the condition of Cotlar and Sadosky"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 4 minor issues (1, 2: wording of the headline; 3, 4: credits) and 8 cosmetic ones (5-12). Every statement and every proof is VALID as printed; no constant changes. Finished 30 December 2026, 11:04 PT. main.tex md5 `5b9741ac7294dff3ba3d0ab716eff352`, main.pdf md5 `9f17b5eb195ef50bcf7bdaef562a0371`, commit 5e4da5c36. Started 30 December 2026, 10:43 PT.

## Table of statements

| No. | Statement (line of main.tex) | Verdict |
|---|---|---|
| 1.1 | one doubling measure, all p (119) | VALID |
| 1.2 | corollary (126) | VALID |
| 1.3 | one Riesz transform, p = 2, moment condition (132) | VALID |
| 1.4 | definition of an annihilator (162) | VALID |
| 1.5 | one multiplier operator (173) | VALID |
| 1.6 | vector of Riesz transforms (183) | VALID |
| 1.7 | systems in the plane (190) | VALID |
| 1.8 | Haar multipliers (196) | VALID |
| 1.9 | no criterion of this kind (199) | VALID |
| 2.1 | quoted theorem of [IT] (223) | quoted correctly from [IT, Theorem 1.2] |
| 3.1 | dyadic model, two arbitrary measures (332) | VALID |
| 4.1, 4.2 | lemmas on the Fourier transform (388, 398) | VALID |
| 5.1, 5.2 | remarks (442, 467) | VALID |
| 6.1 | all R_jR_k in R^3 (506) | VALID |

## Issues

**Section 2, result: no gap.** *Theorem 1.1, first half (2.1), derived again:* x in R^n, R = R_i, s = Lambda_0(l(R)+|x-c_R|); (1.2) at z = c_R gives x' with |k(x',c_R)| >= c_0 s^{-n}, at distance s to C_2 s; on Q' (centre x', side delta s) the kernel differs from this value by at most half of it, for all y in R, so there is no cancellation: |T1_R| >= (c_0/2)s^{-n}sigma(R) on Q'; zeros of k elsewhere do not matter, because w(Q') >= c w(Q) for the cube Q of side 4(C_2+1)s, which contains x. So the function in (2.1) is at most C M_w(T_{a,b}1_R)(x) at EVERY x, and (D3) with q = 2, r = p and (1.3) finish. *Second half (2.2):* s = 2^j l(R), (1.2) at z = y, small cubes S in G_{i,j}, factor lambda_{i,j} = w(R_i)/w(G_{i,j}) <= C 2^{-eps j}; the exponents q = 2(1-theta), r = p'(1-theta), (1-theta)/r = 1/p', r/q = p'/2 are right. Only the first line of (1.2) is used if w is doubling; both constants C_2 and the one pair (a,b) for a finite family and |x| <= rho_0 are right. (D1)-(D3) are right (R_1 in 4R, R in 8R_1).
*Proposition 1.3 with (1.5) only for cubes centred on the support (form R2 of the hostile audit), derived again:* the net of points of R (of A_j) in supp w with mutual distance l(R)/8 (2^{j-4}l(R)), cubes inside 2R (inside 2^{j+1}R minus 2^{j-2}R); one scale (2.7), first tail, reverse doubling with 4^{-m} <= c_1/2, S of side 2l(R) and 2^jS in 2^{j+2}R, second tail: all correct. Examples (doubling; line with v_i <> 0, c_1 = v_i^2/12): correct.

**Section 3, result: no gap.** Proposition 3.1 derived again: 2^beta lambda^{-2} = 2^{-2-beta} <= 1/4; (9/8)^2 (1/4)(4/3) = 0.42 <= 1/2; z <= (1+9/4)2^{-t}; 16*4/3 < 22; (3/8)^2 (4/3) = 3/16 >= 1/6. Tree built literally by a program (`prop31.py`, beta = 0.1, 0.5, 1, 2.5): constants of (3.1), (3.2) <= 0.30, <= 2.1; |Vf|^2/|f|^2 = 6.25 for beta = 0.1, M = 7.

**Sections 4 to 6, result: no gap.** *4.1:* signs and factors of (1.8) and of the form at (conj z, z) are right; the class h(x)(x+i)^{-2} in H^1(R) is the image of H^1(T) under the conformal map, because dx/(x+i)^2 = -(i/2)dz. *(4.1), n = 1:* A+D = 0, h = -2(A-iB) has spectrum in [0,infinity): right. *Lemmas 4.1, 4.2:* right. *Theorem 1.5:* limits t -> 0+, t -> infinity, connectedness, r = 1, all certificates (s = 0 and s <> 0) right; the cases are exclusive because Gamma is infinite. *Remark 5.1:* the four relations give Z_11 (m(xi)-m(-eta_0)) conj(m(xi+eta_0)-m(eta_0)) = 0: right. *Theorem 1.6, complete list:* derived again for r = 0, 1, 2; independent count of the polynomial solutions of (4.3) by a program (`annihilators.py`): n = 2: 6, 6, 6 (degree <= 1, 2, 3); n = 3: 10, 10; n = 4: 15, that is (n+1)(n+2)/2, the number of alpha affine, beta^o, L. Remark 5.2 agrees with the number of Killing fields of R^{n+1}. *Theorem 1.7:* right; linear independence over R is enough, because of m_j(-xi) = conj m_j(xi). *Theorem 1.8, Corollary 1.9:* right. *Proposition 6.1:* existence: cof G = G^2-(tr G)G+sigma_2, the coefficient (1-a)/2+(2/3)a = 1/2+a/6 > 0 for a > -3, boundary term delta^{3-a}: right. Non-existence: 21-15 = 6, polarized cof, Saint-Venant, G = pp^T -+ qq^T, and the cylinder (almost every line parallel to e_1 avoids 0, so Fubini applies): right.

### Issue 1 (minor, headline). Abstract, lines 78-79: which operators
Three generalizations go beyond the theorems. (a) "every homogeneous multiplier operator with a smooth symbol": for a constant symbol, T = c, there are many N (every N(x) with N(1,c).(1,c) = 0) and certificates for all v <= C'u; Theorem 1.5 needs "not constant". (b) "individual Haar multipliers": Theorem 1.8 is about the coefficients +-1 whose signs change infinitely often at almost every point; for other coefficients nothing is proved. (c) "For larger systems, for example ... such conditions are not trivial, but they are only sufficient" is proved for one system; for larger systems in the plane Theorem 1.7 says the contrary (v is bounded on bounded sets). Replace the text from "We determine" to the end of the abstract by
```latex
We determine all such quadratic forms for every homogeneous multiplier operator in $\R^n$, $n\ge2$, whose symbol is smooth and not constant, for the vector of the Riesz transforms, and for the Haar multipliers with coefficients $\pm1$ whose signs change infinitely often at almost every point. There are so few of them that the pointwise inequality holds only for trivial pairs of weights. So for these operators the criterion has no analogue of the same form, that is, with quadratic forms in $f$ and the images of $f$ under the given operators. For some larger systems this is different: for the system of all Riesz transforms of order two in $\R^3$ such conditions are not trivial, but they are only sufficient.
```

### Issue 2 (minor, headline). After Corollary 1.9, line 202, and Theorem 1.6, line 187: which form of the condition is excluded
In the cases (i), (ii) of Theorem 1.5, for example for one Riesz transform, there is no certificate even for u = v = 1, where the inequality is trivial (Plancherel). The reason is not the weights: (1.7) asks for an identity, and |m| is not constant. The text does not say this, and a reader will object that for one Riesz transform the other ones should be admitted as auxiliary operators (weight 0). For n = 2 this is in Theorem 1.7, for n >= 3 it is nowhere, although it follows from Theorem 1.6 with the same proof: the entries 00 and jj of the matrix give v <= -alpha <= Cu, and N = b diag(-1,1,...,1) is a certificate for weights v or 0. Corrections:
(a) line 187, replace the last sentence of Theorem 1.6 by
```latex
A certificate for $T$ and $u,v$ exists if and only if there are constants $b,C$ with $v\le b\le Cu$ a.e. This remains true if only some of the $R_j$, at least one, have the weight $v$, for example if $\diag(Cu,-v,0,\dots,0)$ is used in Definition~\textup{\ref{def:annihilator}(b)}.
```
(b) line 464, replace "give $v\le-\alpha\le Cu$ a.e." by
```latex
give $v\le-\alpha\le Cu$ a.e.; for this the entry of one $R_j$ with the weight $v$ is enough.
```
(c) line 202, insert after "not even for one weight $u=v$."
```latex
In the cases (i) and (ii) of Theorem~\ref{thm:one} there is no certificate even for $u=v=1$. This has a simple reason: the annihilators are constant, so a certificate with $v\ne0$ would express $\int|Tf|^2\,dx$ as a linear combination of $\int f^2\,dx$ and $\int f\,Tf\,dx$, and this is not possible. For one Riesz transform this defect disappears if the other Riesz transforms are admitted as auxiliary operators, but then, too, there is a certificate only for $v\le b\le Cu$ (Theorem~\ref{thm:riesz}). Certificates for one operator with further auxiliary operators are not excluded if $n\ge3$; see Section~\ref{ss:notexcluded}.
```

### Issue 3 (minor, credit). Section 1.3, line 208: Rellich identities
The sentence on Rellich identities has no reference, and the closest paper is missing although it is named in `literature_check_CS.md`: M. J. Carro, V. Naibo, M. Soria-Carro, "Rellich identities for the Hilbert transform", J. Funct. Anal. 286 (2024), 110271 (opened). Its Theorem 1.2 is exactly $\int\ip{NF}F\,dx=0$ with (1.8) and $h=1/\Phi'$, $\Phi$ conformal, and it is used there for weighted estimates of Helson-Szego type. Replace "The identities behind the annihilators in Theorem 1.6 are Rellich identities for the half-space (Remark 5.2)." by
```latex
The identities behind the annihilators in Theorem~\ref{thm:riesz} are Rellich identities \cite{Rel} for the half-space (Remark~\ref{rem:killing}). For the Hilbert transform the identities $\int\ip{NF}F\,dx=0$ with \eqref{eq:NH} and $h=1/\Phi'$, where $\Phi$ is a conformal map of the half-plane onto the domain above a Lipschitz graph, are proved in this way in \cite[Theorem~1.2]{CNS} and are used there for weighted estimates.
```
```latex
\bibitem[CNS]{CNS} M.~J.~Carro, V.~Naibo, and M.~Soria-Carro, \emph{Rellich identities for the Hilbert transform}, J. Funct. Anal. \textbf{286} (2024), no.~4, 110271, \doi{10.1016/j.jfa.2023.110271}; arXiv:2405.02725.
\bibitem[R]{Rel} F.~Rellich, \emph{Darstellung der Eigenwerte von $\Delta u+\lambda u=0$ durch ein Randintegral}, Math. Z. \textbf{46} (1940), 635--636, \doi{10.1007/BF01181459}.
```

### Issue 4 (minor, literature). Section 1.3, line 206: an earlier and stronger remark
D. Cruz-Uribe and C. Perez (Ann. Sc. Norm. Super. Pisa 2002, introduction; opened) write about the condition of Cotlar and Sadosky: "However, their results do not extend to higher dimensions or more general operators." This is five years older than [CMP] and says more (without proof); it is the closest statement to Corollary 1.9 and must be quoted. The quotations of [CMP], [CS75] and [S08] were compared with the sources: correct; [CS75] concerns one measure, and its words are "the most important question is to extend the above considerations to $L^p$ and $R^n$". Replace the first two sentences and the sentence on [CMP] by
```latex
\emph{What was known.} In a paper on one measure Cotlar and Sadosky call it ``the most important question'' to extend their results to $L^p$ and $\R^n$ \cite[Section~5, remark~(e)]{CS75}. We found no theorem that excludes a condition of this kind. Cruz-Uribe and P\'erez write in the introduction of \cite{CP} that the results of Cotlar and Sadosky ``do not extend to higher dimensions or more general operators''; no proof is given there. In the introduction of \cite{CMP} it is said that the condition ``does not readily extend to higher dimensions and general singular integrals''.
```
```latex
\bibitem[CP]{CP} D.~Cruz-Uribe and C.~P\'erez, \emph{On the two-weight problem for singular integral operators}, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) \textbf{1} (2002), no.~4, 821--849.
```
(The sentence on Sadosky [S08] stays, after these.)

### Issue 5 (cosmetic). Section 6.3, line 532
"By Theorem 1.5 there is none without auxiliary operators if $a\ne0$." There is none for a = 0 either: the symbol $-\xi_j\xi_k/|\xi|^2$ is real and not constant, so its values fill a segment of the real axis, this is the case (i), and v = 0 would follow. Replace by
```latex
By Theorem~\ref{thm:one} there is none without auxiliary operators, not even for $a=0$.
```

### Issue 6 (cosmetic). Section 1.3, line 204, and Section 6.3, line 505
"For larger systems in R^n, n >= 3, this rigidity fails": it does not fail for the vector of the Riesz transforms, which is larger than one operator. Line 204: "For some larger systems in $\R^n$, $n\ge3$, this rigidity fails, and certificates are of use." Line 505: "For systems of more operators in $\R^n$, $n\ge3$, there can be more annihilators, and they can be of use for weights."

### Issue 7 (cosmetic). Section 1.2, line 129
Proposition 12.4 of [IT] gives a sequence of pairs; one pair of measures is Remark 12.5(b) there (version 1.0). Replace `\cite[Proposition~12.4]{IT}` by `\cite[Proposition~12.4 and Remark~12.5(b)]{IT}`.

### Issue 8 (cosmetic). Section 1.3, line 193
"covers ... finite systems of iterated Riesz transforms": the hypothesis of linear independence can fail, for example for $(R_1^2,R_2^2)$, $R_1^2+R_2^2=-1$. Replace the end of the sentence, from "and finite systems", by
```latex
and finite systems of iterated Riesz transforms. (If $1,m_1,\dots,m_M$ are linearly dependent, one applies the theorem to a maximal linearly independent subsystem that contains an operator $T_j$, not a multiple of the identity, with the weight $v$: if one inserts the relations, a certificate becomes an annihilator $N'$ of the subsystem with $v\le N'_{jj}$.)
```

### Issue 9 (cosmetic). Section 3, line 326
In [IT, (6.1)] the sum is over all $\eta\in P$, in (3.1) over $Q(\eta)\subsetneq P$. The model statement is quoted; so it must have the hypothesis of the source. After "for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$" insert
```latex
(and with the sum over all $\eta\in P$, as in \cite[(6.1)]{IT})
```
(The counterexample is not affected: a leaf with $Q(\eta)=P$ occurs only for the cubes $P=R_M$, where one can take $A_P=0$.)

### Issue 10 (cosmetic). Section 6.3, step (2), line 526
"of the components of curl curl A" should be "of the components of the tensor $\operatorname{curl}(\operatorname{curl}A)^{\mathsf T}$" (one curl acts on the rows, one on the columns; this is the tensor in the lemma of Saint-Venant).

### Issue 11 (cosmetic). Section 1.2, line 145
"For one doubling measure there are two earlier results": "we know of two earlier results". "it needs smooth kernels, but no hypothesis": "it needs smooth kernels with \eqref{eq:WN}, but no hypothesis" ([LSU, Theorem 1.24] has no lower bound for the kernel). The rest of the paragraph agrees with the sources: [CM, Theorem 1.3] (weak type inequality, output measure doubling in one direction), [LSU, Theorem 1.24, (1.27) and the sentence after the remark on (4)], [Hyt21, (1.1)] (first line of (1.2)).

### Issue 12 (cosmetic). Abstract, line 78
"for $p=2$ these are the two usual tests": usually the output is restricted to the cube; here it is not. Write "for $p=2$ these are the two usual tests, with norms over all of $\R^n$".

## The sheet, Theorems 7 and 8 (problem.tex of the same commit)
Both agree with the paper and are correct, with the proofs in brief. Corrections: line 105 "The same is proved for individual Haar multipliers": "for Haar multipliers with coefficients $\pm1$ whose signs change infinitely often at almost every point" (Issue 1(b)); line 104 "one multiplier operator with a smooth symbol": "with a smooth symbol that is not constant"; after Theorem 8 "For larger systems and $n\ge3$ certificates are not trivial": "For some larger systems and $n\ge3$"; credits for Theorem 8, lines 446-447: add Cruz-Uribe and Perez (Issue 4) and, after "Rellich identities for the half-space", "(for the Hilbert transform see Carro, Naibo and Soria-Carro, J. Funct. Anal. 286 (2024), 110271, Theorem 1.2)" (Issue 3).

## Optional improvements (complete text; all of them are in the script named below, option `--optional`)
(a) *The necessity of the quadratic A_p condition is proved but not stated.* Line 129, before "The tests are global":
```latex
The proof shows more: under the hypotheses of the theorem the tests imply the quadratic $A_p$ condition \eqref{eq:Ap}, \eqref{eq:Apdual}. So this condition is necessary for the boundedness, although the kernel may vanish; without a doubling measure this is false, for example for one Riesz transform and $\sigma=w=$ surface measure on $\{x_i=0\}$, $n\ge2$.
```
(b) *Remark 5.1 gives the annihilators only for circles.* Line 443, before "So for the Beurling--Ahlfors transform":
```latex
For the line $\re(\beta z)=c$, $\beta\in\C$, $c\in\R$, they are given by $\ip{NF}F=b\,(2\re(\beta\,\overline f\,Tf)-2c|f|^2)$.
```
(c) *Section 6.3, (4), integration through the point 0.* Line 530, after "over the cylinder $\{\dots\}$": ", first in $x_1$; for almost all $(x_2,x_3)$ the line of integration avoids $0$."
(d) *All dimensions n >= 3 (mine; please check; `newton.py`).* The introduction speaks of n >= 3, the example is in R^3. After line 532:
```latex
\begin{remark}\label{rem:alln}
The first part of Proposition~\ref{prop:second} holds for all $n\ge3$: for the system of all $R_jR_k$ in $\R^n$ and $u=v=|x|^{-a}$, $-n<a<n-2$, there is a certificate. In the proof one replaces $\operatorname{cof}G$ by $N_2(G)=\sigma_2(G)\cdot1-(\operatorname{tr}G)\,G+G^2$, where $\sigma_2(G)=\frac12((\operatorname{tr}G)^2-|G|^2)$. This matrix is divergence free for $G=D^2g$, and it is $\operatorname{cof}G$ for $n=3$. If $\operatorname{tr}G=0$, then $-E:N_2(G)=|x|^{-a}\bigl(\frac{n-2-a}2|G|^2+a|Ge|^2\bigr)$, and $|Ge|^2\le\frac{n-1}n|G|^2$. The rest of the proof does not change.
\end{remark}
```
Proof of the bound: for 0 <= a < n-2 it is clear; for -n < a < 0 the coefficient is at least (n-2-a)/2+a(n-1)/n = ((n-2)/2)(1+a/n) > 0; |x|^{-a} is integrable near 0 and the boundary term is delta^{n-a}, because a < n.

## Test of the corrections
`n017_AUDIT_paper_dcs_1_code/apply_corrections.py` applies issues 1-12 (with `--optional` also (a)-(d)) to a copy of main.tex; every replaced text occurs exactly once. Both versions were compiled three times: no error, no undefined reference, no overfull box, 14 and 15 pages. Outputs of all programs: `logs.txt` in the same folder. The paper itself was not changed.

## Quoted results
Opened: [NTV08] (both quotations of Section 1.1 correct), [Hyt21], [CM], [LSU], [Ban, (2.7)] (correct), [S08, p. 134] (verbatim correct), [S98, Theorems 1.4, 3.5] (3.5 is for one weight; for two weights it refers to [CS90]), [CS75], [CMP], [L], [PZ] (the forms $uv-\sum R_juR_jv$ and $uR_jv+vR_ju$ are there), [IT] version 1.0 (Theorems 1.1, 1.2, 1.4(ii), Corollary 1.3, Section 12.4, (11.1), Propositions 6.1, 12.4: numbers and statements correct), [GK, Theorems 1.2(c), 1.4]. Not opened: [CS], [CS90], [GJ], [GLY], [CF], [J], [U], [W]. All DOIs, volumes and pages agree with Crossref; all 26 entries are cited.

## Formal points
First page, running head, pdfauthor, acknowledgment sentence: right. No e-mail addresses, no other product names, no undefined references, 14 pages, no layout problem seen.

## Log
- 10:50 PT: whole text read once; Sections 1.2 and 2 derived again, no gap.
- 10:55 PT: Sections 3 to 6 derived again, no gap; two programs.
- 11:04 PT: corrections tested in a compiled copy; report finished. The report of the second auditor (n017_AUDIT_paper_dcs_2) was not opened.
