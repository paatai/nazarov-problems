Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (audit no. 2). No fatal issue, no major issue, no gap in a proof. 6 minor issues in the paper (M1–M4: comparison with the literature and credits; M5: one imprecise sentence of the abstract; M6: one incomplete remark), 6 minor ones on the sheet (S1–S6), 7 cosmetic ones. Every theorem is true as printed, with the printed quantifiers.

Read: `paper/sparse-information-loss-multilinear/main.tex`, md5 55b6d389a9a1c0b09b2bf111725dbe59 (28 pp.); `problems/N028-*/problem.tex`, md5 d2761208b60f6d0b076ddefca0f8eba8 (commit bfa29b24f). Started 29 December 2026, 6:47 PM PT. The report of the other auditor was not opened.

## 1. Table of statements (in the order of my reading, from the end)

| statement | verdict | remark |
|---|---|---|
| Section 9, item 1: consequences of (9.1); (9.2) gives (9.1) | VALID | derived, see 3.7 |
| Section 8.5: Theorem 1(c), Theorem 2(c), Corollary 4, cases 1 < Λ < 2 and Λ = 1 | VALID | quantifiers in 4; shorter argument in C5 |
| Section 8.4: (8.21), Theorem 3(d) | VALID | all powers of J, L, 2^k recomputed; p ≤ 2 is used three times |
| Section 8.3: Lemma 8.1, (8.14), Theorem 3(c) | VALID | also the power 1/(mp+s) of the logarithm |
| Section 8.2: (8.4)–(8.12), cubes Q_I | VALID | constants do not depend on J, L, i_0 |
| Section 8.1: (N1)–(N5), (8.2), (8.3) | VALID | |
| Section 7: (7.3)–(7.9), Proposition 7.1, Theorem 3(a), (b) | VALID | (a) for all 1 < p < ∞; also n = 1 |
| Section 6: Proposition 6.1, Theorem 1(a), (b) | VALID | first power of the logarithm is correct |
| Remark 6.2 | VALID WITH FIX | incomplete, M6 |
| Remark 6.3 | VALID | |
| Section 5: Lemmas 5.1, 5.2, Propositions 5.3, 5.4, Theorem 2(a), (b), Remark 5.5 | VALID | no logarithm for p > 2; second inequality of (b) |
| Section 4: Lemma 4.1, Proposition 4.2 | VALID | |
| Section 3: (3.2), (3.4), (3.5), Lemma 3.1 | VALID | |
| Section 2: (2.1)–(2.10), Lemmas 2.1, 2.2, 2.3 | VALID | |
| Section 1.4 (literature) | VALID WITH FIX | all quotations and numbers are right; M1–M4 |
| Abstract | VALID WITH FIX | M5 |
| Sheet: Theorem 11, outline of the proof | VALID WITH FIX | S6: dependence of C, normalization of the characteristic |
| Sheet: item (5) of the header, text before and after Theorem 11, "What remains open" | VALID WITH FIX | S1–S6 |

The statements that only the blind reader and the writer had read (STATUS.md) were derived with the same care: log(e+N) in Theorem 1(b); no logarithm in Theorem 2(a) for p > 2; second inequality in Theorem 2(b); (log)^{−1/(mp+s)} and the fourth inequality in Theorem 2(c); Theorem 3(a) for all p. All are correct.

## 2. Issues

**Fatal: none. Major: none.**

### 2.1 Paper, minor

**M1 (credit inside the project; Section 1.4, line 199).** "The other results of the present paper are new as far as we know" is not right as it stands. `targets/sparse-information-loss-4/constructor_A.md`, Theorem 3(b), has *both* inequalities of Theorem 3(a) (so also β ≥ 1+1/m), and Theorem 3(c) there has [w] ≤ CN^{p(m+1)/m} (here Lemma 2.3) and an upper bound for β. The paper mentions only the bounds for γ. Replace "For the family in Corollary ... as far as we know." by
```latex
The report also contains first results for equal weights \cite[Theorem~3]{ML}: both inequalities of Theorem~\ref{t:gen}(a), the bound $[w]\le CN(w)^{p(m+1)/m}$ with $N(w)$ as in Theorem~\ref{t:two}, and upper bounds. So for the family in Corollary~\ref{c:exp}(a) it was known that
\[
\frac1{(m+1)p-1}\le\gamma(\cT)\le\frac1{mp-1}\qquad\text{and}\qquad1+\frac1m\le\beta(\cT)\le1+\frac{p(m+1)}{m(mp-1)} .
\]
We give another proof of Theorem~\ref{t:gen}(a), and we show that the bound for $[w]$ needs only one component (Lemma~\ref{l:char}). The other results of the present paper are new as far as we know.
```
For the same reason, in line 193 write "Apart from the report \cite{ML} of this project, we do not know any earlier result that bounds ...".

**M2 (Section 1.4, line 193: "So the best power of the characteristic is the same ...").** This is said for equal weights ("In our case"), but the examples of Li, Moen and Sun (their Section 4) have w_2 = 1; so it does not follow from the quotation. It is true (derivation in 3.8). After "In our case the power is $\max(1,\frac m{mp-1})$." insert
```latex
In the examples of \cite{LMS} the weights are not equal, but this power is the best one also for equal weights, even for the operator $R_1^{(1)}$ alone. To see this, let $V$ be the set of all $x$ with $|x|\le1$ and nonpositive coordinates, and let $\eps\to0$. Take $w=|x|^{(n-\eps)(mp-1)}$ and $f_i=w^{-1/(mp-1)}\one_V$ for the second number, and $w=|x|^{\eps-n}$ and $f_i=\one_V$ for the first one.
```

**M3 (credit; Section 1.4, line 197: Cao "gives no relation between the bounds").** True for the statement of his Theorem 1.4. But his proof is quantitative. I followed the constants in version 2 of the preprint (derivation in 3.8): the proof uses only the components in the direction e_1 and gives ‖𝒜_{𝒮,m}‖ ≤ C·N_1^{6m/(m−1)}. A fair text says this, because the theorems of the paper are also about "one direction is enough" and about powers of the norm. Replace "(a preprint), which gives no relation between the bounds." by
```latex
(a preprint). The theorem states no relation between the bounds. Its proof uses only the components $R_1^{(1)},\dots,R_1^{(m)}$, and if one follows the constants there, one finds $\|\AS\|_w\le C\,N_1(w)^{6m/(m-1)}$.
```

**M4 (credit for constructions and arguments of the m = 1 papers; lines 208, 210, 460).** Sections 7 and 8 are m-linear versions of the examples for m = 1: core, N dyadic annuli and peaks in a direction of zeros is [OW, Section 10]; Cantor core with peaks at the zeros of its transform is [SIL, Theorem 6] and [OW, Section 7]. [OW, Section 1.4] itself credits the second idea to Lacey–Sawyer–Uriarte-Tuero and Reguera–Scurry, and so does the sheet. The paper says nothing about it. At the end of the paragraph "Lower bounds" (line 210) add
```latex
Both constructions are $m$-linear versions of examples for $m=1$, see \cite[Sections~7 and~10]{OW} and \cite[Theorem~6]{SIL}. The idea to put mass at the zeros of the Hilbert transform of a Cantor measure is due to Lacey, Sawyer and Uriarte-Tuero \cite{LSU} and to Reguera and Scurry \cite{RS}.
```
after "is large at least on one side." (line 208) add
```latex
(For $m=1$ and one Riesz transform such cubes are treated in \cite[Section~9]{OW}, by a compactness argument.)
```
Lemma 5.1, first part (line 460): argument and notation ("splits", R^♯, q(R), q′(R), (¾)^k, 3^k) are those of Step 1 in the proof of [OW, Lemma 4.2]; there is no reference. After "are separated in one of them." add
```latex
The first part of the next lemma is Step~1 in the proof of \cite[Lemma~4.2]{OW}; we repeat the short argument.
```
and in the bibliography, before `\bibitem{LS}` and before `\bibitem{ZK}`,
```latex
\bibitem{LSU} M.~T. Lacey, E.~T. Sawyer and I.~Uriarte-Tuero, \emph{A two weight inequality for the Hilbert transform assuming an energy hypothesis}, J.\ Funct.\ Anal.\ \textbf{263} (2012), no.~2, 305--363.

\bibitem{RS} M.~C. Reguera and J.~Scurry, \emph{On joint estimates for maximal functions and singular integrals on weighted spaces}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{141} (2013), no.~5, 1705--1717.
```

**M5 (abstract, line 48).** "So for p = 2 the largest losses are [w]^{1/(2m+1)} and [w]^{1/(2m+2)}." The first one is attained. For the second one Theorem 2(c) has the factor (log)^{−1/(2m+2)}, and Section 9, item 2, says that it is not known whether it can be omitted. So the exponent is exact, the size of the loss only up to this factor. Replace by
```latex
So for $p=2$ the largest losses are $[w]_{A_{2m}}^{1/(2m+1)}$ and, up to a power of a logarithm, $[w]_{A_{2m}}^{1/(2m+2)}$.
```

**M6 (Remark 6.2, line 755: "The assumption m ≥ 2 is used in three places").** It is used in two more places through mp > 2: in ϑ < 1/m (Proposition 6.1, needed in the proof of Theorem 1(b)), and in Step 4, where L^{r/2}(σ), its dual and (2.6) need r/2 > 1. For m = 1 and p ≤ 2 both fail. After "and in $\vartheta\le\theta$." insert
```latex
Moreover it gives $mp>2$, which is used for $\vartheta<\frac1m$ and for the exponent $\frac r2>1$ in Step~4.
```

### 2.2 Paper, cosmetic

- **C1 (line 120).** "For n = 1 it is stronger than Theorem 1": for m ≥ 3 the number N_2 contains more operators than N, so this needs Remark 5.5. Write `For $n=1$ it is stronger than Theorem~\ref{t:two}, since then the operators $R_1^{(1)}$ and $R_1^{(2)}$ suffice (Remark~\ref{r:few}).`
- **C2 (line 190).** The value 2 for the power of the norm is in Theorems 1(d) and 2(c) of [OW], not in Corollary 3. Write `\cite[Theorems~1 and~2, Corollary~3]{OW}`.
- **C3 (line 1027).** "maximal words I" can be misread (the longest words). Write `add over those words $I$ with $Q_I\subset Q$, $Q_I\in\cD^\iota$, for which $D_I$ is maximal.`
- **C4 (lines 208, 599).** "one thin slab": H_T has the width (3/8)ℓ(T), and "thin" is a technical term for families here. Write "one slab".
- **C5 (Section 8.5, line 1263).** The argument that the norms tend to infinity is correct but indirect. Replace "This is true. Otherwise they would be bounded ... up to a logarithm." by `This follows from $[w_k]\to\infty$ and Lemma~\ref{l:char}, because $R_1^{(1)}\in\cT$.`
- **C6 (line 176).** In Corollary 4(c) the infima are attained, too, whenever the two bounds agree (Theorem 2(b) has no logarithm). Write `The infimum $\gamma(\cT)$ in \textup{(a)}, all infima in \textup{(b)}, and in \textup{(c)} those for which the two bounds agree, are attained.`
- **C7 (line 179).** The table is separated from its sentence by a page break (pp. 3/4). Write the table as a display: replace `\begin{center}` and `\end{center}` (lines 180, 189) by `\[` and `\]`; LaTeX does not break a page before a display. (`\nopagebreak` does not help here.)

### 2.3 Sheet, minor

- **S1 (header, item (5), line 46).** "the loss against two such components is at most of order (log[w])^{1/2}, and for n ≥ 2 this is attained": Theorem 10(b) of the sheet and Theorem 2(b) of `targets/sparse-information-loss-4` prove this for p = 2 only. Write `and for $n\ge2$ and $p=2$ this is attained.`
- **S2 ("What remains open", line 589).** "then we know only the lower bound in Theorem 10(c)" is not right for odd kernels: Theorem 3(c) of the paper gives the exponent 1/(mp+2) for them, and this is larger than 1/((m+1)p−1) if p > 3. (Section 9, item 4, of the paper has the right restriction.) Write
```latex
(then we know only the lower bound in Theorem~\ref{t:mlin}(c) and, for odd kernels, the second lower bound $1/(mp+2)$ for the exponent, see the paper); target exponents $p\le1$.
```
- **S3 (line 329).** As M5: write `and, up to a power of a logarithm, $[w]_{A_{2m}}^{1/(2m+2)}$ against all components.`
- **S4 (line 308).** "The next theorem gives the exact power" is too strong: part (c) has no exact power if p < 2 and mp < 2+p′. Write
```latex
The next theorem gives the exact power for two natural families, except for all components together if $p<2$ and $mp<2+\frac p{p-1}$.
```
- **S5 (line 83).** As M3. Replace "he gives no relation between the bounds." by
```latex
he states no relation between the bounds (his proof uses only $R_1^{(1)},\dots,R_1^{(m)}$, and if one follows the constants there, one finds a bound by the power $6m/(m-1)$ of the largest norm).
```
and in the next sentence write "We found no earlier result that states a bound for the norms of $m$-linear sparse operators in terms of the norms of given $m$-linear singular integrals."
- **S6 (Theorem 11, line 311).** The theorem does not say on what C depends, and the sheet defines the characteristic only for A_2; in statements of the kind "cannot be lowered" both matter (there are other normalizations of [w]_{A_r}). Replace "and $w\in A_{mp}$. All norms are norms from" by
```latex
and $w\in A_{mp}$, where $[w]_{A_r}=\sup_Q\langle w\rangle_Q\langle w^{-1/(r-1)}\rangle_Q^{r-1}$. The constants $C$ depend only on $n$, $m$, $p$ and $\Lambda$. All norms are norms from
```

After the merge of the two audits the sentence "were checked by one further reader" (line 331), "28 pp.; draft, paper audit pending" (line 609) and STATUS.md have to be updated (with the fixes the paper has 29 pages).

All texts of 2.1–2.3 were inserted in private copies of `main.tex` and `problem.tex`; every old text occurs there exactly once, and both files compile without warnings, undefined references or overfull boxes.

## 3. Own derivations (short form; r = mp, r′ = r/(r−1), α(D) = |D|^{−r}w(D)σ(D)^{r−1})

**3.1 Section 8.1.** Radii: D_I ½ℓ_k, D_{I,ς,3} ⅛ℓ_k, B_I ℓ_k/16, D_{I,ς,L} ℓ_{k+1}, D_{Iς} ½ℓ_{k+1}; so child/parent ∈ {¼, ⅛, ½}. A point lies in at most J+1+J(L−2) ≤ 2JL ordinary nodes. Gaps for (N2): ⅛ℓ_k (D_{I,ς,3} to the complement of D_I), ℓ_k/16 (B_I to D_{I,ς,3}), 2^{−i−1}ℓ_k, ½ℓ_{k+1}. (N3): on level J−1 the maximum passes from the first entry (outside; needs JL ≤ λ^{−n}) to the second one at the core. (N5): factors 4ⁿ, 2ⁿ, and 2^{n−1} for D_{I,ς,L} → D_{Iς}. (8.3): ∫|v|^{−n} over ½λℓ_k ≤ |v| ≤ ℓ_k is ≈ L. (N4) also holds for w with the peaks, since "|I′| ≤ J−2" depends only on the length; this gives (8.13), (8.20).

**3.2 Section 8.2.** (8.7): in the mixed terms some |y_j| ≤ ⅜ and |x| ≥ ½, so |(x−y_1,…)| ≥ c(|x|+max|y_i|); Hardy in L^r(dx); w_∞ = Πw_∞^{p/r}. (8.8): mp/r′ = r−1. (8.10): a cube with ℓ(Q) < c_0ϱ_ν that is not covered by children (they have distances ≥ cϱ_ν, and Q is connected) meets E_ν, so Q ⊂ E_ν*. (8.12): ⟨Γ_I⟩_D ≤ C2^{in}δ^{−1}, sup Γ_I^{−b} ≤ C2^{−i(n+1)b}. Q_I ≠ Q_{I′} for I ≠ I′ (nested balls: sides ≤ 3λℓ_k < ℓ_k; others: disjoint), so 𝒮^ι is a set.

**3.3 Section 8.3.** χ = J^{1/s}, δ^{−1} ≈ χ^{r′}.
- Masses: σ(B_I)^{1/r′} ≈ [(JL2^kℓ_kⁿ)^{1/(r−1)}ℓ_kⁿδ^{−1}]^{1/r′} = (JL)^{1/r}2^{k/r}ℓ_kⁿχ, because 1/((r−1)r′) = 1/r; the moment (8.16) has no χ because r′ > 1.
- Lemma 8.1: Ψ ≤ C(JL)^{1/p}χ^{|𝒥|}Σt′_ν2^{k(ν)/p}b_ν, Σb_ν^p ≤ C, w(D_ν) ≤ C2^{−k(ν)}, Σt′_ν ≤ B with B = 2JL or CJ; so (JL)^{1/p}χ^{|𝒥|}B^{1−1/p} = JL or JL^{1/p}χ^{|𝒥|}. The weight t_ν is what removes a factor L^{1−1/p} and gives the better logarithm.
- List of the terms for x ∈ D_∅: exterior points; local; all in one peak ball (S_peak ≤ Cχ^m); some f_j^0 (≤ C(JL+JL^{1/p}χ^{m−1})); different peaks (gain λ^{n/2}); one peak and x ∉ D_{I±}: x ∈ Z_I (≤ CL^{1/p}χ^m by ω(Z_I) ≤ C2^{−k}/J), x ∈ E_ν with D_I ⊊ D_ν (≤ Cχ^m by ω(E_ν) ≤ C2^{−k(ν)}/(JL), k(ν) ≤ J−3), x in another child (gain λ^{n/2}); one peak and x ∈ D_{I±} (main term). The list is complete, and χ^m ≤ Jχ^{m−1}.
- Main term: errors J·L^{1/p}χ^{m−1} by Hölder over ≤ J levels. ℳ is a martingale with ≤ J−1 differences for w dx. Σ|q_I|^pw(D_I) ≤ CJLχ^{mp}. p ≥ 2: J^{1/2−1/p}(JL)^{1/p}χ^m = L^{1/p}J^{1/2}χ^m = N_* as χ = J^{1/2}; p < 2: (JL)^{1/p}χ^m = N_* as χ = J^{1/p′}.
- [w] ≈ JLχ^{mp}; ⟨f⟩_{Q_I} ≥ cL^{1/r}χ; J−1 balls over the core, where w = ω has mass ≥ c. Quotient ≥ cχ, χ^{mp+s} ≥ c[w]/L; power: (m+s)/(m−1+s).

**3.4 Section 8.4** (p ≤ 2, δ^{−1} ≈ J^{p/2}). w(B_I)ℓ_k^{−nr} ≈ (JL)^{r−1}J^{p/2}2^{k(r−1)}.
- w(D_∅) ≤ C(JL)^{r−1}J^{p/2} ≤ C(JL)^r (p ≤ 2); α(ordinary) ≤ C(JL)^{r−1}J^{p/2}; α(peak ball) ≤ C2^{−i}J^{p/2}.
- x ∉ 𝐁: (N5) makes Σ_{ν⊃ν(x)}(2^{−k(ν)}ϱ_ν^{−n})^m geometric; with w(E_ν) and (8.28) this is (JL)^{r−1}·JL.
- x ∈ B_I, some y in Z_I: the powers of 2^k are r−1−p/r′−p(m−1) = −(1−1/m), the powers of J are −p/r′+1/m′ = 1−p; Hölder with m, m′; total (JL)^{r−1}J^{1−p/2}. For ν = D_{I^−,ς,i} the factor 2^{−(L−i)mn} makes the sum over i finite. For ν ⊃ D_{I^−}: λ^{nr}.
- Main terms: Σ_ςK(−ςe) = Σ_ςK(ςe) (relabelling) = −Σ_ςK(−ςe), so it is 0 and U_1⋯U_m drops out. |Δ| = σ(D_{I+})|⟨φ⟩_+−⟨φ⟩_−| needs (8.20). Σ_k|𝔡_k|^p ≤ J^{1−p/2}(Σ|𝔡_k|²)^{p/2} needs p ≤ 2; Hölder with m factors in L^r(σ); total (JL)^{r−1}J. Errors: λ^pJ^{p/2}+1 by (8.24), where p > 1 is needed.
- Sparse form: Σ_I(2^{−k}ℓ_k^{−n})^rw(B_I) ≥ c(JL)^{r−1}J^{p/2}·J, so J^{m+1/2}L^{m−1/p}. Quotient J^{1/2}L^{−1/p}; r−1+p/2 = ½(2mp+p−2).

**3.5 Section 7.** (7.3): shells τ ≈ 2^{−l} have the measure ≈ 2^{−l(n−1)}; Σ2^{lq}((2^l/k)^{1/2}+2^{−l/2}) ≈ k^q; with θ^q the sum is bounded. n+(n−1/k)(r−1) = r(n−1/(kr′)). For cubes near 0 all powers of 2^i cancel: k^p·k^{r−1}, k·k^r. (7.6): exponents p−½ and (r′−½)(r−1) = (r+1)/2 > 0. So the sum over the ≤ C log k scales ρ ≤ c_3|x| is ≤ C log k+Ck, resp. C log k+Ck^m. The factor (kτ)^{−1/2}+τ^{1/2} in (7.2) is needed for the second integral in (7.3), which would be ≈ log k without it; in (7.6) it costs only ρ^{−1/2}.
Large scales, case (b): ‖2^{−j/(kr)}M_jf‖_{ℓ^r} ≤ Ck, ‖·M′_jf‖ ≤ C, one convolution with sum ≤ Ck: k·k^{m−1}. Case (a): k^{1/m}·k and k^{1/m}; w(A_i) decays, so no further factor: 1/m+(m−1)(1+1/m) = m; P_0: θ^p gives k^{−p}, and −1+m(1+1/m) = m. No step uses p ≤ 2 or n ≥ 2.
7.4: case (b): ck²/(k^{(1−r)/p}k^{1/p′}) = ck^{m+1}; case (a): Σα_{Q_j}σ(Q_j) ≥ k·k^{r+p−1}·k and ‖f‖^{mp} ≤ Ck, so k^{(r+p)/p} = k^{m+1}.

**3.6 Section 6.** (6.4): R bad ⟹ R ⊂ T ∈ 𝒯^ι with ⟨σ1_Q⟩_T ≥ cλ⟨σ⟩_R; (3.2) with T; 𝒯^ι is 2-Carleson because ¼Σ_{i′>i}b^{i+1−i′} ≤ ½; then (6.2).
(6.9), the decisive step: on J_T^± the difference of u is ≥ 2c_2−4·c_2/16−c_2/4 ≥ c_2 (in units of ⟨σ⟩_T^m) outside one common set Y_T. The unknown far field cancels in the difference, because |u_∞(x)−u_∞(x′)| ≤ Cλ^m/C_2; the terms with μ_2 *and* μ_1 are covered, since ϱ = max|x−y_i| ≥ ¼C_2ℓ(T) there. So |u| ≥ ½c_2 on one side, and c_2 does not depend on λ.
(6.10)–(6.13): F_T ⊂ 3T ⊂ 3Q may leave Q; only (6.12) feels this. (6.13): ps+p = rs+1 = (r−1)/(m−1) needs m ≥ 2. Hölder: N^{p(m+1)/m}, and 2^{a(1−1/r)}[w]^{1/r}N^{p/r}.
Step 4: 2^aϑ from κ_a^{p/2} with the trivial bound (3.4); (6.15) replaces 2^a by min(2^a,N^p).
Absorption: X < ∞ by (2.9); order of the constants A → c_2 → λ → C_2(λ) → ε_0(λ) → C_1 → C_3 → C_4, λ_a. (a): θ = p/(mp+p−1) from θ/m+p(m+1)(1−θ)/m = p; every summand carries (2^a/[w])^δ. (b): λ^r = 2C_3L_0; the loss (log)^C is paid by N^{p(1/m−ϑ)}; the only logarithm left is the number of the levels.

**3.7 Sections 2–5 and 9.**
- Lemma 2.1(b): D has the kernel (y_2−y_1)_1|·|^{−mn−1}; for y_1 ∈ supp u_R, y_2 ∈ supp v_R its sign is s_R for every x, and |x−y_1| or |x−y_2| is ≥ ½C_*^{−1}ℓ(R), so the integral representation holds at every x. E(ε_Rε_{R′}) removes the other pairs. Hölder for E: 1/r+1/p′ ≤ 1 in (a), 2/r ≤ 1 in (b). Finiteness: w ∈ A_r, truncation, monotone convergence.
- Lemma 2.3: a ≤ CN^p/α, b ≤ C(N^p/α)^{r′/p}, c/α ≤ ab^{r−1}, 1+r′(r−1)/p = 1+m.
- Lemma 3.1: G = ϖ(R) ⊂ π(R) ⟹ π(R) = π(G); P = π(R) ⊊ ϖ(R) ⟹ ϖ(R) = ϖ(P). Exponents of the classes: um in the first case; um−u(r−1)−u = −u(r−m) in the second one, r > m.
- Lemma 4.1: ∫u_P = ζ^{1−1/r}c_Pσ(P); ‖u‖^r = Σζ^{−1}c_P^rσ(F_P) = X. Proposition 4.2: (b) 1/(1+r/p′), r/p′ = m(p−1); (c) the product of (a)^m and (b)^{1+m(p−1)}.
- Lemma 5.1: not split ⟹ w(P∖3q_1) < ¼w(P), σ(P∖3q_2) < ¼σ(P), 3q_2 ⊂ 5q_1, and P∩5q_1 (at most 5 of 32 layers) lies in a cube of side ¼ℓ(P) in P; α grows by 3^r, so the process stops.
- Proposition 5.3: along the cubes T ∋ x with k(T) = k the averages at least double, so ℓ¹ ≤ C·max ≤ C·ℓ^{p/2} of the squares for every p; (4/3)3^{−mp} < 1. (2.6) needs r/2 > 1.
- Proposition 5.4: Step 1 needs p′ ≤ 2, Step 3 p/2 ≥ 1; c_P = ⟨σ⟩_P^{−1} gives c_P^rσ(P) = w(P)/α_P. Crossing: 2^a = N^{(mp+2)/(m+1)}, value N^{1/(m+1)}.
- Theorem 2(b): (1−1/p)/(1+m(p−1)) = 1/(mp+p′), (p−1)/(1+m(p−1)) = 1/(m−1+p′); crossing 2^a = N^{2p(r−1)/(2r−p)}, value N^{1/(2m−1)}.
- Section 9: let A = 2mp+p−2. If κ_a ≤ 2^{2a/A}, then (2^aκ_a)^{1/p} ≤ CNκ_a^{1/2} ≤ CN2^{a/A}. If κ_a > 2^{2a/A}, then N ≥ cκ_a^m by (9.1), and 2^{a/p}κ_a^{1/p−m} ≤ 2^{a/A}. (9.2) with f = σ1_Q: ∫_{2Q}|R|^{1/m} ≤ (N^pσ(Q))^{1/r}σ(2Q)^{1/r′}.

**3.8 For M2 and M3.** *M2.* U = {|x| ≤ 1, 0 < x_i ≤ x_1}. For x ∈ U, y_1 ∈ V: (x−y_1)_1 ≥ x_1 ≥ |x|/√n, so all contributions are ≥ 0. (A) w = |x|^{(n−ε)(r−1)}, σ = |x|^{ε−n}, [w] ≈ ε^{−(r−1)}: R_1^{(1)}(σ1_V,…) ≥ c(ε^{−1}|x|^{ε−n})^m on U, ∫_U|·|^pw ≥ cε^{−r−1}, Π‖f_i‖^p ≈ ε^{−1}; norm ≥ cε^{−m} = c[w]^{m/(mp−1)}. (B) w = |x|^{ε−n}, [w] ≈ ε^{−1}: R_1^{(1)}(1_V,…) ≥ c log(1/|x|) on U, ∫_U ≥ cε^{−p−1}; norm ≥ cε^{−1} = c[w].
*M3.* A_0 = max_j‖R_1^{(j)}‖. Cao (5.17): ‖Σa_Q1_{E_{P_Q}}‖ ≤ CA_0Π‖f_j‖; (5.19): ‖(Σa_Q²1_Q)^{1/2}‖ ≤ CA_0². Lemma 5.8 with r_1 = 1, r_2 = 2 needs k_0 = 2 steps, each costs CA_0²; so Lemma 5.16 holds with CA_0⁶. (5.27): ‖𝒜(f)‖ ≤ CA_0⁶‖𝒜(f)‖^{1/m}(Π‖f_j‖)^{1−1/m}, hence ‖𝒜‖ ≤ CA_0^{6m/(m−1)}.

## 4. "Best possible": the quantifiers

- *Class of the constants.* n, m, p, Λ are fixed, the infimum is over one constant C for all w ∈ A_{mp} and all Λ-Carleson 𝒮. Since [w] ≥ 1 and all norms in question are ≥ c (Lemma 2.3 for R_1^{(1)} ∈ 𝒯), the admissible γ and β form upward closed sets; so the infima make sense.
- *γ.* Lower bound for a sequence with [w_k] → ∞ and N(w_k) ≥ c > 0: enough. A power of log[w] does not change the infimum.
- *β.* One needs N(w_k) → ∞; true by Lemma 2.3. For the family {R_1^{(1)}, R_1^{(2)}} the lower bound with the larger number N_1 is the stronger one, so it passes to N.
- *Same weights* give both lower bounds in Theorem 1(c) and in each half of Theorem 2(c): yes, (7.1), (8.14), (8.21).
- *n.* Theorem 1(c) needs a direction orthogonal to e_1, so n ≥ 2; Theorem 2(c) holds for all n ≥ 1, because only oddness is used. For n = 1 Theorem 1 is true and not sharp (the paper says so).
- *p.* (a) of Theorem 3 beats (b) exactly for p < 2; min(1,p−1) is right, and both agree at p = 2. For p < 2 the two bounds for γ agree iff mp ≥ 2+p′ and those for β iff m ≥ p′; the first condition implies the second one, because (2+p′)/p > p′ for p < 2; so the sentence in the abstract is right.
- *Λ.* 2-Carleson examples pass to every Λ > 1 by [LN, Lemma 6.6]; for Λ = 1 the exponents are smaller, and the paper says so.
- *Norms.* Bounded functions with bounded support; unbounded test functions (σ1_Q) are always truncated or used only for positive operators. A priori finiteness: ‖R_j^{(i)}‖_w < ∞ by [LOPTT, Corollary 3.9], X < ∞ by (2.9). For w ∉ A_{mp} nothing is claimed.
- *Tightness* (exact arithmetic for 900 pairs (m,p)): inserted into Sections 4–6, the example 7(a) gives equality in both bounds of (6.8) in Theorem 1(b), and in Theorem 1(a) for p ≤ 2; 7(b) in Proposition 4.2(b), (c); 8.3 in Proposition 5.4(a) for p ≥ 2 and in Proposition 4.2(b) for p < 2; 8.4 in Proposition 5.3 and in (9.1). No bound is violated by an example.

## 5. Sources

Opened and compared (statement, hypotheses, number): Lerner–Nazarov (quotation in Section 14 verbatim; 2.1, 3.1, 3.2, 6.6, 13.2, 17.1); Li–Moen–Sun v4 (1.4, 3.2, Section 4, definition of the characteristic: it is [w]_{A_{mp}} for equal weights); Li–Sun v2 (1.1); Damián–Hormozi–Li v3 (3.6, Section 4); Conde-Alonso–Rey (Theorem B); Kakaroumpas–Nieraeth (6.13, 6.15, 6.19; [w] ≤ C‖T‖^{2p} is right in the normalization of the paper); Cao v2 (Theorem 1.4 with proof); Nieraeth v3 (Theorem A); Lerner–Ombrosi–Pérez–Torres–Trujillo-González (3.9, 3.10, 3.11); Meskhi (3.2, 3.4); [SIL], [OW], [ML] of this project. Bibliographic data of the 18 external entries: correct (Crossref for the published ones). Not opened: Grafakos–Torres, Damián–Lerner–Pérez, Zorin-Kranich, Lerner–Ombrosi, Hytönen–Pérez, Hytönen–Lacey, Burkholder, Fefferman–Stein (only standard facts are used). A short search found no other earlier result of this type.

## 6. Attempts to refute (own programs, evidence only, no proof depends on them)

1. *All exponents:* exact rational check of about 40 identities and inequalities for 3,822 pairs (m,p), 2 ≤ m ≤ 8, 1 < p ≤ 8: no failure.
2. *Section 7 for n = 1, m = 2, p = 2* (the writer tested n = 2 only). Alternating maximization with the true kernels. Case (a), kernel of R_1^{(1)}−R_1^{(2)}, which vanishes at (u,u): norm/k² = 1.31, 0.86, 0.62, 0.47 for k = 4, 8, 16, 32; R_1^{(1)}, which does not vanish: norm/k³ = 0.63, 0.41, 0.32, 0.28. Case (b), a kernel that vanishes on the quadrant z_1, z_2 > 0: norm/k² = 0.41, 0.35, 0.33, 0.32; R_1^{(1)}: norm/k³ = 1.31, 1.07, 0.98 (k = 4, 8, 16). This agrees with (7.1), and the zero is needed.
3. *Section 8.3, masses and characteristic, n = 1,* by the exact recursion over the levels: [w]/(JLχ^{mp}) stays between two constants up to J = 2^{20} (it oscillates because δ is rounded to a power of 2); the sparse form divided by JL^{1/p}χ^m is stable.
4. *Section 8, norms, n = 1, m = 2, complete weights* (all annuli, peaks, exterior; L = 4; separated part S). With N_* = JL^{1/p}χ^{m−1}, resp. (JL)^m:

| example, p | J | norm of R_1^{(1)} / N_* | the same with \|x−y_1\| in place of x−y_1 |
|---|---|---|---|
| 8.3, p = 2 | 2, …, 6 | 5.2, 6.9, 5.9, 5.2, 4.7 | 8.1, 10.5, 9.5, 8.8, 8.1 |
| 8.3, p = 3 | 2, …, 5 | 6.9, 5.5, 6.3, 5.8 | 8.6, 7.2, 9.8, 9.1 |
| 8.3, p = 3/2 | 2, …, 5 | 6.0, 5.6, 5.2, 6.9 | 8.9, 8.4, 7.9, 11.3 |
| 8.4, p = 3/2 | 2, …, 6 | 4.2, 3.6, 3.3, 3.2, 3.0 | 5.2, 6.0, 6.0, 6.0, 6.0 |
| 8.4, p = 2 | 2, …, 5 | 6.7, 5.9, 5.4, 5.1 | 7.7, 8.4, 8.3, 10.7 |

The norms of R_1^{(1)} do not grow faster than N_* (the jumps come from the rounding of δ). These J are too small to show the factor J^{1/2} between the two columns.

5. *Weights of one variable (the example that makes the analogue of Theorem 1(a) false for m = 1; most dangerous for p near 1).* Let n ≥ 2, w = |x_2|^{(r−1)(1−1/k)}, σ = |x_2|^{−1+1/k}; then [w] ≈ k^{r−1} and ‖𝒜_{𝒮,m}‖ ≈ k^m. Theorem 1(a) needs N ≥ c k^{m−(r−1)γ_1}. Test by hand for m = 2: at the frequencies ξ = (ξ_1, ξ_2) in the first coordinates the kernel of R_1^{(1)} is a multiple of iξ_1e^{−τ|ξ|}/τ, τ = |(x_2−s_1, x_2−s_2)|, that is, an average at the scale 1/|ξ|. Take f_1 = Σ_jε_je^{i2^jx_1}σ1_{|x_2|<2^{−j}} and f_2 = σ on the unit cube, j ≤ k. The output is ≈ (k/|x_2|)^2 in square mean, with the norm k^{m+1/p}; the inputs have the norms k^{1/2+1/r} and k^{1/r}. So N ≥ ck^{m−1/2}, and the loss is at most k^{1/2} = [w]^{1/(2mp−2)}. This is below [w]^{γ_1} exactly because 2mp−2 ≥ mp+min(1,p−1), i.e. ϑ ≤ θ; for m = 2 and p → 1 the two exponents become equal. So the theorem passes this test, but without room at the end point. For w = |x_2|^{−1+1/k} the two operators see the whole sum over the scales (two inputs with the same signs), N ≈ ‖𝒜_{𝒮,m}‖ ≈ k, and nothing is lost.
6. *Other heights of the peaks.* I put χ = J^x (0 ≤ x ≤ 2) in Section 8.3 and δ^{−1} = J^y (0 ≤ y ≤ 3p/2) in Section 8.4, for all p, also p > 2, and used the terms of the estimates there (background, errors, martingale, zone Z_I, peaks) as the size of N. In 79,800 cases (exact arithmetic, logarithms ignored) Theorem 2(a), (b) is never violated, and the printed heights χ = J^{1/s}, δ^{−1} = J^{p/2} are the best ones.

## 7. Formal points

Author line and pdfauthor "Curated by Paata Ivanisvili": yes. Sentence in the acknowledgments: as prescribed. No other product or company names, no e-mail addresses. 28 pages, 21 references, all cited, no undefined references, no warnings, no overfull boxes (own build). The sheet: 21 pages, builds without LaTeX warnings (one underfull line in an old bibliography entry).

## 8. Optional improvements

1. Section 1.5: one sentence saying that the examples give equality in (6.8), in Propositions 4.2(c), 5.3 and 5.4(a) (see Section 4 above); this shows the reader where the exponents come from.
2. Section 5.1: "P_1 need not be dyadic".
3. Section 1.5: write the dual sum as Σ⟨f⟩_P^m g_P w(P), as in (3.6); now it has ∫_P gw.
4. Letters with several meanings: λ (Sections 6 and 8), θ (5.1, 6, 7), s (Theorem 2, (2.4), Section 6), J (2.3, 7.3, 8).
5. Section 9, item 1: (9.1) would be sharp for the example of Section 8.4 (there κ_a ≈ J ≈ N^{1/m} up to logarithms); this supports the expectation stated there.

End of the audit: 29 December 2026, 7:27 PM PT.
