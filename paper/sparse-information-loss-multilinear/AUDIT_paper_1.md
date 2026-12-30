Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** All theorems, lemmas and proofs are correct; no fatal and no major issue. (Only the wording of Theorem 2 has to be repaired: a quantifier, M6.) 8 minor issues (credits, one claim of novelty that needs a supplement, one quotation, the quantifier in Theorem 2, two places on the sheet) and 7 cosmetic ones. No estimate, exponent or constant has to be changed.

Read: `paper/sparse-information-loss-multilinear/main.tex`, md5 55b6d389a9a1c0b09b2bf111725dbe59 (own build: 28 pp., no warnings, same text as the PDF in the repository); `problems/N028-…/problem.tex`, md5 d2761208b60f6d0b076ddefca0f8eba8; commit bfa29b24f. Hostile paper auditor no. 1, 29 December 2026, start 18:47 PT, this version 29 December 2026, 19:51 PT. The report of the other auditor was not read. Constructor text, audit and blind reconstruction were opened only after my own reading of the whole paper.

## 1. Table of all statements

| Statement (line of main.tex) | Verdict | What was checked |
|---|---|---|
| (2.1)–(2.10) (219–260) | VALID | duality, Carleson embeddings with the power of B, thin sets from [LN, Lemma 6.6] |
| Lemma 2.1 (262) | VALID | signs in (b): kernel (y_2−y_1)_1, no x in the numerator, all terms ≥ 0 for every x; absolute convergence for every x; moments r, p' resp. r, r |
| Lemma 2.2, 2.3 (307, 328) | VALID | r'(r−1) = r, exponent 1+m; one component is enough |
| (3.1)–(3.5), Lemma 3.1 (373) | VALID | both families of stopping cubes, r > m; attacked numerically (Section 3) |
| Lemma 4.1, Prop. 4.2 (417, 432) | VALID | (a), (b), (c) derived again |
| **Lemma 5.1** (462) | VALID | 5q_1 has the side 5/32 < 1/4; factor 4^n·3/4 ≥ 3; process ends because α ≤ [w] |
| **Lemma 5.2** (482) | VALID | general h; truncation; Khintchine in L^p(w) and L^r(σ), p ≤ r; sum over j |
| **Prop. 5.3** (502) | VALID | averages double along a chain with the same k(T); 4/3 < 3^{mp}; (2.6) with s = r/2 > 1 and B = κ_a |
| **Prop. 5.4** (525) | VALID | Step 1: p'/2 ≤ 1, Hölder on U_t; Step 2: B = C2^aτ ≥ 1; Step 3: Jensen needs p ≥ 2, c_P = ⟨σ⟩_P^{−1} |
| **Theorem 2(a)**, no logarithm for p > 2 | VALID | crossing at 2^a = N^{(mp+2)/(m+1)}, value N^{1/(m+1)} |
| **Theorem 2(b)**, both inequalities | VALID | crossing of the two bounds in (5.2): N^{1+1/(2m−1)} |
| Remark 5.5 (593) | VALID | |
| Prop. 6.1 (610), (6.1)–(6.15) | VALID | constants of Step 3 do not depend on λ; J_T^± ∈ 𝒟, 5-Carleson (even 3.4); left-right argument; exponent s of b_T |
| **Theorem 1(a), (b)** (106), first power of the logarithm | VALID | absorption: X < ∞, order C_1, C_3, C_4, λ_a |
| Remarks 6.2, 6.3 (754, 758) | 6.2 VALID WITH FIX (C2) | |
| Prop. 7.1 (766), (7.1)–(7.9); **Theorem 3(a)**, (b) | VALID | all powers of k; (7.6); n = 1 as well |
| (N1)–(N5), (8.1)–(8.12) | VALID | every type of node, also n = 1, k = J−1, J |
| Lemma 8.1 (1071), (8.13)–(8.19), Theorem 3(c) | VALID | list of terms is complete; (8.13) holds for w; martingale for w dx |
| (8.20)–(8.29), Theorem 3(d) (wording for p = 2: C7) | VALID | kinds (1)–(4) are complete; U_1⋯U_m drops out; powers of 2^k and J |
| Theorem 1(c), 2(c) (all four inequalities) | VALID | power 1/(mp+s) of the logarithm |
| Corollary 4 (160), Section 8.5, case Λ = 1 | VALID | norms → ∞; 1 < Λ < 2 |
| Theorem 2, wording (122) | VALID WITH FIX (M6) | |
| Sheet: header (5), Theorem 11, outline, open points | VALID WITH FIX (M7, M8) | |

The statements that only two readers had seen before (STATUS.md) are in bold; I found no error in them.

## 2. Issues

**Fatal: none. Major: none.** All replacement texts below were compiled together in a private copy (paper: 29 pp.; sheet: 21 pp.; no warnings).

### Minor

**M1 (Section 1.4, line 197; the same on the sheet, lines 83 and 574). Cao's theorem is qualitative as printed, but its proof is quantitative.** The paper says only that the theorem "gives no relation between the bounds". I followed the constants in arXiv:2610.35364v2. Let A_0 be the largest norm of R_1^{(1)}, …, R_1^{(m)}. (5.13) and (5.14) are linear in A_0. So (5.17) gives Π‖g_j‖ ≤ CA_0Π‖f_j‖, and (5.19) holds with CA_0². Lemma 5.8 with r_1 = 1, r_2 = 2 needs k_0 = 2 iterations and costs the square of the constant in its hypothesis, that is CA_0⁴. So Lemma 5.16 holds with CA_0⁶. Then (5.27) reads ‖A_𝒮(f)‖ ≤ CA_0⁶‖A_𝒮(f)‖^{1/m}(Π‖f_j‖)^{1−1/m}, hence ‖A_𝒮‖ ≤ CA_0^{6m/(m−1)}. Moreover the proof uses only the direction e_1, that is, only R_1^{(1)}, …, R_1^{(m)}. So a bound of the sparse operators by a power of the norms of components in one direction is contained in that proof. The exponent is far from 1+1/m, and the results of the paper stay new, but the reader has to be told. Replace the clause "This is true even for products … between the bounds." by
```latex
This is true even for products of Banach function spaces, by a recent theorem of Cao \cite[Theorem~1.4]{Cao} (a preprint). No relation between the bounds is stated there. But the proof \cite[Lemmas~5.8, 5.12, 5.16 and (5.27)]{Cao} uses only the components $R_1^{(1)},\dots,R_1^{(m)}$, and if one keeps track of its constants, one obtains in our case $\|\AS\|\le C\,N_1(w)^{6m/(m-1)}$; compare the power $1+\frac1m$ in Theorem~\ref{t:two}(b).
```

**M2 (Section 1.4, line 193, last sentence). The claim "We do not know any earlier result …" needs a supplement.** Two results quoted in the same section give at once a bound by the norm of ONE operator: [w] ≤ C‖T‖^{2p} (Kakaroumpas–Nieraeth) and ‖A_𝒮‖ ≤ C[w]^{max(1,m/(mp−1))} (Li–Moen–Sun). For p = 2 this is ‖A_𝒮‖ ≤ C‖T‖⁴. Also [ML] is itself an earlier result. Replace the sentence by
```latex
Together with a lower bound for the norm of a singular integral they give a bound by a power of this norm. For instance, the bounds in \cite{LMS} and in \cite[Theorem~6.13]{KN} (see below) give $\|\AS\|\le C\,\|T\|_w^{2p\max(1,m/(mp-1))}$ for one non-degenerate $m$-linear operator $T$; for $p=2$ this is the power $4$. Apart from such combinations, from the proof in \cite{Cao} (see below) and from \cite{ML}, we do not know any earlier result that bounds the operators $\AS$, $m\ge2$, by the norms of given $m$-linear singular integrals.
```

**M3 (Section 1.4, line 193). "In our case the power is max(1, m/(mp−1)). So the best power of the characteristic is the same …".** The conclusion does not follow from Li–Moen–Sun: in their examples w_2 = 1, so the weights are not equal. The statement is true for equal weights. Proof: for w = |x|^{ε−n} take f_i = 1_V, V = {|y| ≤ 1, y_1 ≤ −|y|/2}; then Σ_iR_1^{(i)}(f,…,f)(x) ≥ c log(1/|x|) for x_1 ≥ |x|/2, |x| < 1, and the norm is ≥ cε^{−1−1/p}/ε^{−1/p} = c/ε ≈ [w]. For w = |x|^{(n−ε)(mp−1)} take f_i = σ1_V; the norm is ≥ cε^{−m} ≈ [w]^{m/(mp−1)}. (Checked numerically for n = 1, m = 2, p = 1.3, 2, 3.) Replace the two sentences by
```latex
In our case the power is $\max(1,\frac m{mp-1})$. The weights $|x|^{\eps-n}$ and $|x|^{(n-\eps)(mp-1)}$, $\eps\to0$, show that it is the best one for equal weights, too, both for the sparse operators and for the $m$-linear Riesz transforms.
```

**M4 (Section 1.4, line 199; Section 1.5, line 206). Credit to the earlier report [ML].** Its Theorem 3 contains more than the paper says: both inequalities of Theorem 3(a) (so also β ≥ 1+1/m), an upper bound for β, and [w] ≤ CN^{p(m+1)/m} (Lemma 2.3, with two components). The device of the two equal random signs with the kernel (y_2−y_1)_1|…|^{−mn−1} is used in [ML, Theorem 1] for functions without weight. So "The other results … are new" is not exact. Line 199: replace "it was known from \cite{ML} that … we give another proof here." by
```latex
it was known from \cite[Theorem~3]{ML} that $\frac1{(m+1)p-1}\le\gamma(\cT)\le\frac1{mp-1}$ and $1+\frac1m\le\beta(\cT)\le1+\frac{p(m+1)}{m(mp-1)}$. Both inequalities of Theorem~\ref{t:gen}(a), and Lemma~\ref{l:char} with the larger one of the norms of $R_1^{(1)}$ and $R_1^{(2)}$, are contained there; we give other proofs here.
```
Line 206, after "a heavy part of $\sigma$ in $P$." insert
```latex
(For functions without weight this was done in \cite[Theorem~1]{ML}.)
```

**M5 (Section 1.3, line 190). Quotation of [OW].** The powers 2 and 3/2 of the norm for m = 1 are in Theorems 1 and 2 of [OW]; Corollary 3 there has only the exponents of [w] (and 3/2 for the Hilbert transform and for all Riesz transforms). Replace \cite[Corollary~3]{OW} in "if there are no common zeros \cite[Corollary~3]{OW}" by
```latex
\cite[Theorems~1 and~2, Corollary~3]{OW}
```

**M6 (Theorem 2, line 123). The quantifier covers part (c).** "For every w ∈ A_{mp} and every Λ-Carleson family 𝒮 the following holds" is followed by (c), "There are weights …". Replace the sentence by
```latex
In \textup{(a)} and \textup{(b)} let $w\in A_{mp}$, let $\cS$ be a $\Lambda$-Carleson family, and let $N_2=N_2(w)$.
```

**M7 (abstract, line 48; sheet, line 329). "So for p = 2 the largest losses are …".** For all components the lower bound has a logarithm in the denominator (Theorem 2(c)), so only the exponent is known, not the size of the largest loss. Abstract:
```latex
So for $p=2$ the best exponents of $[w]_{A_{2m}}$ are $\frac1{2m+1}$ and $\frac1{2m+2}$.
```
Sheet, first sentence after Theorem 11:
```latex
\noindent For $p=2$ the best exponents of $[w]_{A_{2m}}$ are $\frac1{2m+1}$ against $R_1^{(1)},\dots,R_1^{(m)}$, $n\ge2$, and $\frac1{2m+2}$ against all components (the lower bound for all components has a power of $\log[w]_{A_{2m}}$ in the denominator).
```

**M8 (sheet).** (i) Line 329: "For one Riesz transform and m = 1 the exponent is 1/2" is false for n = 1, where the Riesz transform is H and the exponent is 1/4. Replace by
```latex
For $m=1$ and one Riesz transform in dimension $n\ge2$ the exponent is $\frac12$;
```
(ii) Line 83 (see M1, M2): replace "even for products of Banach function spaces; he gives no relation … singular integrals." by
```latex
even for products of Banach function spaces. No relation between the bounds is stated there, but the constants in his proof give the bound $C\,N^{6m/(m-1)}$, where $N$ is the largest norm of $R_1^{(1)},\dots,R_1^{(m)}$. A bound by a power of the norm also follows if one combines \cite{LMS14} with \cite[Theorem~6.13]{KN26}: for one weight and one non-degenerate operator $T$ the power is $2p\max(1,\frac m{mp-1})$. Apart from this we found no earlier result that bounds the norms of $m$-linear sparse operators by the norms of given $m$-linear singular integrals.
```
(iii) Line 574: replace "The qualitative form of the comparison, without exponents, is a theorem of Cao \cite{Cao26}." by
```latex
The qualitative form of the comparison is a theorem of Cao \cite{Cao26}; the constants in his proof give a power of the norm that is far from the best one (see Section~\ref{sec:prev}).
```

### Cosmetic

- **C1 (line 120).** "For n = 1 it is stronger than Theorem 1": for m ≥ 3 this needs Remark 5.5, since N_2 contains also R_1^{(3)}, …. Text: `For $n=1$ it is stronger than Theorem~\ref{t:two}, since only the norms of $R_1^{(1)}$ and $R_1^{(2)}$ are needed then (Remark~\ref{r:few}).`
- **C2 (Remark 6.2, line 755).** m ≥ 2 is used in more than three places: also as mp > 2 in ϑ < 1/m and for the norm of L^{r/2}(σ) in Step 4. Text: `The assumption $m\ge2$ is used in the following places: in Lemma~\ref{l:tests}(b), where two of the functions $f_1,\dots,f_m$ carry the random signs and $g$ is free; in the choice of $b_T$ in the proof of \eqref{e:D4}; in $\vartheta\le\theta$; and, in the form $mp>2$, in $\vartheta<\frac1m$ and in the norm of $L^{r/2}(\sigma)$ in Step~4 of the proof of Proposition~\ref{p:dirtwo}.`
- **C3 (line 195).** Example 6.19 of Kakaroumpas–Nieraeth has the denominator (Σ_i|x−y_i|)^{mn+1}, not the Euclidean norm; the argument is the same. After `$T=\sum_iR_1^{(i)}$` insert `(in \cite[Example~6.19]{KN} with $\sum_i|x-y_i|$ in place of the Euclidean norm)`.
- **C4 (line 176).** The infima in the last sentence of Corollary 4(c) are attained, too (Theorem 2(b) has no logarithm). Text: `The infimum $\gamma(\cT)$ in \textup{(a)}, all infima in \textup{(b)}, and the infima in the last sentence of \textup{(c)} are attained.`
- **C5 (lines 179–189).** In the PDF the sentence "For p = 2 the exponents are as follows." stands at the end of page 3 and its table on page 4. Enclose the sentence and the table in `\begin{samepage}` … `\end{samepage}`.
- **C6 (sheet, line 312).** Theorem 11 does not say on what C depends. Add at the end of the first paragraph: `The constants $C$ depend only on $n$, $m$, $p$ and $\Lambda$.` Line 609: number of pages and "draft, paper audit pending" have to be updated.
- **C7 (Theorem 3(d), line 154).** The assertion is made for p ≤ 2, but the second statement of Theorem 2(c) begins with "If p < 2", so for p = 2 it says nothing as printed (the proof covers p = 2). Replace the last sentence of (d) by `Then there are weights $w_J\in A_{mp}$ with $[w_J]\to\infty$ and $2$-Carleson families $\cS_J$ that satisfy the last two inequalities of Theorem~\ref{t:all}$($c$)$ with $N(w_J)$ in place of $N_2(w_J)$.`

### Optional improvements

- **O1 (Section 9, item 3).** A first upper bound for one component is known from what is quoted: [w] ≤ C‖R_1^{(1)}‖^{p(m+1)/m} and Li–Moen–Sun. Before "In the proof of Theorem~\ref{t:two} the direct part needs only this operator," insert `A first upper bound follows from \cite{LMS} and Lemma~\ref{l:char}: $\|\AS\|_w\le C\,[w]^{\delta}\,\|R_1^{(1)}\|_w$ with $\delta=\max(1,\frac m{mp-1})-\frac m{p(m+1)}$; for $p=2$ this is $\frac{m+2}{2m+2}$.`
- **O2 (hint for (9.2); a model only, own computation, read by nobody else).** Let f be a sum of waves with increasing frequencies and small amplitudes. Then u = f_{k−1} and B = R^{(1)}(f,…,f) behave like a martingale with du = dX, dB = u^{m−1}C^{1/2}dY (after normalization), where C ≥ 0 is an n×n matrix of trace 1 that can be chosen at every step. Put W(u,B) = uψ(|B|/u^m), ψ(0) = 0, ψ′(s) = (1+m²s²)^{−(m−1)/(2m)}∫_0^s min(1,t^{−1−1/m})dt. Then W_uu+u^{2m−2}⟨C,∇²_BW⟩ ≥ 1/u for all these C (radial direction: the terms with ψ′ cancel; tangential direction: ψ′/s is positive), and W ≤ C|B|^{1/m}. So E u_T log(u_T/u_0) ≤ C E|B_T|^{1/m}, the analogue of (9.2), holds in this model for all n and m. Sums of small waves cannot give a counterexample.

## 3. Checks (short log)

1. **Order of the work.** Main.tex and the PDF were read line by line, Section 5 first (after Sections 2–4, which it uses), then 6, 7, 8, 1, 9. Every inequality was derived again before the constructor text, the audit and the blind reconstruction were opened. The points 1–11 of STATUS.md were all examined; none of them hides an error.
2. **Exponents.** 2569 pairs (m,p), 2 ≤ m ≤ 8, 1 < p < 9, exact fractions: Lemma 2.3, Prop. 4.2, (5.2), Theorem 2 (all crossings), θ, ϑ, the exponent of b_T, all powers of k in Section 7, (8.14), (8.21), the thresholds mp ≥ 2+p′, m ≥ p′ (the first implies the second for p < 2), Λ = 1, the double use of (9.1). No violation.
3. **Lemma 3.1.** Dyadic model on [0,1), depth 12, random cascades and power weights, 160 weights, f and g improved by alternating maximization: Φ_a ≤ 1.4·(right side of (3.6) with C = 1).
4. **Section 7, n = 2.** (m,p) = (2,1.4), (2,2), (2,3), (3,1.5), k = 8, …, 64: α of a centred ball divided by k^{mp+p−1}, resp. k^{mp+1}, tends to a constant between 0.29 and 0.81; for the other cubes α_Q ≤ 1+(right side of (7.6)) with C = 1.
5. **Section 8, n = 1.** Exact masses along the tree, J ≤ 65536, p = 1.3, …, 5: sup_Iα(D_I) has the order of (8.14) and (8.21); the remaining oscillation is the rounding of δ to a power of 2.
6. **M3.** Norm of Σ_iR_1^{(i)} on the test functions, n = 1, m = 2: the local exponents of [w] tend to 1 and to m/(mp−1).
7. **Section 8, norms (evidence only).** n = 1, m = 2, kernel of R_1^{(1)}, L = 5; the norm of the separated part was estimated from below by alternating maximization over all f_1, f_2 (up to 2516 grid points). Example of 8.3, p = 2, J = 2, …, 6: ‖T‖/(JL^{1/p}χ^{m−1}) = 5.8, 7.4, 6.4, 5.8, 5.3; the sparse form divided by JL^{1/p}χ^m: 0.12, 0.34, 0.27, 0.23, 0.20. Example of 8.4, p = 3/2, J = 2, …, 5: ‖T‖/(JL)^m = 3.1, 3.8, 3.5, 2.8; the sparse form divided by J^{m+1/2}L^{m−1/p}: 0.90, 1.29, 1.20, 1.11. This agrees with (8.14) and (8.21); no hidden power of J is visible.

**Sources opened and compared.** Lerner–Nazarov (Definition 2.1, Theorem 3.1, Remark 3.2, Section 6, Theorem 13.2, Section 14: the quotation is verbatim; Theorem 17.1), Li–Moen–Sun v4 (Theorems 1.4, 3.2, Section 4), Cao v2 (Theorem 1.4 and its proof), Kakaroumpas–Nieraeth (Theorem 6.13, Example 6.19; journal data correct), Meskhi (journal PDF, Theorem 3.2, Corollary 3.4), Lerner–Ombrosi–Pérez–Torres–Trujillo-González (Corollary 3.9, Definition 3.10, Theorem 3.11), Conde-Alonso–Rey (Theorem B), Damián–Hormozi–Li v3 (Theorem 3.6, Section 4), Li–Sun v2 (Theorem 1.1), Nieraeth v3 (Theorem A), [OW] and [ML] (statements), [SIL] (abstract); of Damián–Lerner–Pérez, Lerner–Ombrosi, Zorin-Kranich, Hytönen–Lacey, Hytönen–Pérez only the abstract or the introduction (arXiv versions). All statements and numbers are quoted correctly, except for the points above. **Not opened:** Grafakos–Torres, Fefferman–Stein, Burkholder (the two theorems of Grafakos and Torres that are used are quoted in Lerner et al. 2009, (2.3), (2.4)).

**Formal points.** First page, pdfauthor and the acknowledgments sentence are as required; no other names of companies or products, no e-mail addresses; no undefined reference, no uncited entry.
