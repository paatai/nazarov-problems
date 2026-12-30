Curated by Paata Ivanisvili

# Paper audit 1: `paper/turan-measurable-progressions`, version 2.1, Section 12 (N129)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue; 7 minor and 4 cosmetic corrections (Section 7). All statements of Section 12 are true as printed and completely proved, with [L3, Theorem 1.7] as the only quoted result.

- md5 of the `main.tex` that I read: c628ab76a238a2b7eb4cad11c8be0505 (23 pages). Start: Wednesday 30 December 2026, 12:06 PM PT. End: 12:23 PM PT. Automated reader, not a referee.
- **Step 3(c) of Theorem 12.4:** no gap (Section 3.2). **Proposition 12.5:** the signs are right (Section 3.3). **Theorem 12.1:** unions with different periods and the case D = 2π/|I| are proved (Section 3.1).
- One sentence of the text is false (correction 4, "best possible" for unions), one remark is incomplete (correction 5), and one credit is missing (correction 6). None of them is used in a proof.
- The other corrections concern the abstract and Section 1.2 (the new result does not have the "short and elementary" proof of the others) and details.

## 1. Object

`EX/n129_paper_S12_audit_version/main.tex`, md5 c628ab76a238a2b7eb4cad11c8be0505 (23 pages). I compared it line by line with version 2 in the repository (md5 8691485ddfa16a0c65cb1ab2c782a51c). There are exactly five differences: one sentence in the abstract (line 35), the last paragraph of Section 1.2 (120), a label at the subsection "Additional frequencies" (754, nothing printed changes), Section 12 (794–935), the reference [Tr] (998–1000). The report of auditor 2 (`n129_AUDIT_paper_S12_2.md`) was not opened while I wrote this one.

## 2. Statements

| Statement | Verdict | Corrections |
|---|---|---|
| Theorem 12.1 | VALID (with [L3, Theorem 1.7], compared with the final version 1.1) | 9 |
| Proposition 12.2, Lemma 12.3, (12.1) | VALID | – |
| sentence "the number 2π/D_i is best possible" | FALSE for unions, true for one progression with N ≥ 2 | 4 |
| Theorem 12.4 with (12.2), (12.3) | VALID | 6 (credit), 11 (wording) |
| Proposition 12.5 | VALID | 10 (equal y_l) |
| Remark 12.6 | VALID WITH FIX (no proof is claimed) | 5 |

## 3. Proofs of Section 12

### 3.1 Real zeros: Lemma 12.3, Proposition 12.2, Theorem 12.1

| Place | What I derived | Result |
|---|---|---|
| Λ(K,D,N) | different numbers, because κ−κ′ ∈ (−D,D) is no multiple of D | correct |
| 𝒯 = c^{N−1}·(polynomials in t) | e^{ijx} = c^{N−1}(1+it)^a(1−it)^b, a+b = N−1, a−b = 2j | correct |
| κ = 0 | leading coefficient c^{−(N+1)+2N−(N−1)} = 1; the difference of the two operators has order < N and vanishes on 𝒯, whose Wronskian has no zero, so all coefficients are 0; Lf ≡ 0: some derivative is a constant ≠ 0, at most N−1 zeros | correct |
| (1) | P_xx = ¼(1+t²)²P″+½t(1+t²)P′, so the bracket is (1+t²)P″+(2t+4is)P′−M(M−1)P; coefficient r(r−1)+2r−M(M−1) | correct |
| (2) | ψ ≤ κ² < ¼; Sturm against cos(x/2); g″+ψg = g_0^{−1}(g_0²v′)′; two applications of Rolle on J′ (finitely many zeros there); J′ → J also if there are infinitely many zeros | correct |
| (3), (12.1) | leading coefficient 4^{−N}c^{−(N+1)}(4c²)^N c^{−(N−1)} = 1; A_N first, then A_{N−1},… | correct |
| Count | Lf ≡ 0: at most 2(N−1)+1 = ν−1 | correct (STATUS, point 1) |
| Proposition 12.2 | real operators, because the lists are symmetric; ν_1+…+ν_{j−1}+(ν_j−1) ≤ n−1; the interval is short enough for every D_i | correct |
| Theorem 12.1 | D_i < 2π/\|I\|: hypothesis of [L3, Theorem 1.7] with \|I\|+η ≤ 2π/max D_i; D_i = 2π/\|I\|: limit I′ → I with \|E∩I′\| → \|E\| | correct (point 2) |

### 3.2 Complex zeros for pairs: Theorem 12.4

| Place | What I derived | Result |
|---|---|---|
| Reduction | first element an integer: translate of Λ_n(ε); otherwise of Λ_n(1−ε) | correct |
| Step 1, (12.3) | upper side e^{iπε}, lower side e^{−iπε}; q(−t) = (−1)^n∏(t+r_i)^{n_i}; circles vanish for 0 < ε < 1 | correct |
| Step 2, common zeros | P(r) = Q(r) = 0; p_1 ∈ H_{Λ_{n−2}(ε)}; n = 2: P, Q constant; n = 3: Q = 0 | correct (point 3) |
| Step 2, otherwise | different r_i, since x_0 and x_0+2π are not both zeros; deg PQ* ≤ n−2; residues real; τ not real for ε ≠ ½; Q = 0, then q divides P | correct |
| Step 3(a), (b) | coefficient of e^{iλ_nζ} is ±Δ^{(n−1)}(x_1,…,x_{n−1}) ≠ 0 by (A_{n−1}), also for coinciding points, so Hurwitz applies; x_n is an inner point by Step 2 | correct |
| Step 3(c), factor | adding iy to all coordinates: factor e^{−yΣλ_j} | correct |
| (c), expansion | Laplace along the groups; each quotient det/(differences in the group) is e^{−y_gΣλ} times a continuous function at bounded points, for ε_k in a compact part of (0,1) | correct |
| (c), exponent | −Σλ·y(λ) is largest if y(λ) is nonincreasing; otherwise neighbours λ_i < λ_{i+1} with y(λ_i) < y(λ_{i+1}) exist, and their exchange gains (λ_{i+1}−λ_i)·(difference of the y) ≥ min(ε_k,1−ε_k)·min_g(y_{g+1}−y_g) | correct |
| (c), lower bound | a block μ+Λ_m has Δ = e^{iμΣx_l}Δ_{Λ_m}, so by (A_m), m < n, and compactness in (ε,x) the main number is ≥ c > 0 | correct; **no gap in the wording of the integrator** |

### 3.3 Proposition 12.5

| Place | What I derived | Result |
|---|---|---|
| Normalization | a translation of Λ multiplies both sides by ∏e^{−μy_l}; if two y_l coincide, the right side is 0 | correct; the second remark is not printed |
| (1) | first N_2 rows: k+j ≤ n−2; the other rows: ones for k+j = n−1, so ±1; vᵀM(1)v is (12.3) with F = (Σv_kz^k)², F(−t) ≥ 0; pencil with a definite matrix, μ_k real | correct |
| (2), signs | (−1)^{Σ of the columns} = (−1)^{number of columns}·(−1)^{number of even columns}; all minors positive; so ℱ(σ) ≠ 0 for σ < 0 | correct (point 4) |
| End | \|1+(σ−1)μ\|² = 1−2μ(1−μ)(1−Re σ) for \|σ\| = 1 | correct |

## 4. Numerical tests (own programs, `n129_AUDIT_paper_S12_1_code/`; they prove nothing)

| test | result | control |
|---|---|---|
| Proposition 12.2: sign of \(\det(f_i(x_k))\) for 18 random symmetric lists (one or more \(K_i\), different \(D_i\), \(N_i\)), points in intervals of length \(0.9999\cdot2\pi/\max D_i\) | always one sign | one progression, \(N=2,3,4\), length \(1.03\cdot2\pi/D\): both signs |
| the sentence "best possible" after Proposition 12.2: \(\{-\frac12,\frac12\}\) together with 3 or 6 frequencies of step \(0.02\) | one sign up to the length \(1.35\cdot2\pi/\max D_i\): the sentence is false for unions (correction 4) | – |
| Theorem 12.4: functions with \(n-1\) prescribed zeros in the strip (inside, on the lines, near the lines), \(n=2,\dots,8\), about 330 functions; every zero refined with 60 digits | never more than \(n-1\) | width \(1.25\cdot2\pi/D\): up to 2 zeros more |
| Proposition 12.5: \(\lvert\det\rvert\) against its value for \(y_l\) on one line | smallest quotient \(1+1.3\cdot10^{-5}\) | second line at another distance: 0.149 |
| Theorem 12.1 directly: \(\sup_I\lvert p\rvert/\sup_E\lvert p\rvert\) at an end point of \(I\), sets \(E\) of 2–3 intervals (also at the resonant distance), one progression and four families of clusters, \(n=3,4,6\) | the worst interval of the same measure is always worse (largest quotient 0.52); against the bound of the theorem at most 0.12 | \(D\lvert I\rvert>2\pi\): quotient 4.33 for one progression with \(n=3\) (as expected, near \(2^{n-1}\)); for the clusters at most 0.41, so for them this test does not see the condition \(D\le2\pi/\lvert I\rvert\) |

Remark on my first version of the third test. In double precision it seemed to find up to 3 zeros too many. The refinement with 50 digits showed that close zeros had been counted several times; the numbers above are those of the corrected program.

## 5. Quotations, credits, novelty

- **[L3, Theorem 1.7]:** compared with `paper/turan-constant-four-lists/main.tex` (final, version 1.1). The hypothesis (an open interval of length |I|+ε, zeros with multiplicities) and the constant agree: c_n(r) ≤ min{nρ(r)^(n−1), (49/60)^(1/2)(4r)^(n−1)}. There the steps of progressions are smaller than 2π/|I| (correction 8).
- **[L4, Theorem 1.1]:** part (b) gives the constant 4 without a factor for spread at most κ(n−1)/|I|. This supports the last sentence of Remark 12.6.
- **Theorem 11.1** in Remark 12.6: the step is D/b, so the condition is D|I| ≥ 2.8b. Right.
- **[Tr] (Troch):** the data agree with the registry of the publisher. The abstract says that the bounds depend only on the maximum eigenfrequency. I could not open the full text.
- **Sources C4 and C5:** Section 12 agrees with S1–S4 of `targets/turan-constant-four-C4`. The last sentences of Remark 12.6 are shorter than Theorem 1.1 of `targets/turan-constant-four-C5` (correction 5).
- **Novelty (short search, 30 December 2026; STATUS, point 6).** Proposition 12.2 is a lower bound for the critical length (length of disconjugacy) of a space of exponential sums. Known: general bounds by the largest frequency (Troch; similar "Haar intervals", J. Comput. Appl. Math. 1979, DOI 10.1016/0771-050X(79)90042-1); exact values for cycloidal spaces, for spaces of dimension 4, and for cos kx, sin kx, 1 ≤ k ≤ n (Carnicer, Mainar, Peña; Beccari, Casciola, Mazure, arXiv:1904.09253). I found no statement for translates of a cluster. For N = 2 and K = {±κ} one can compare: a function with two double zeros at a distance T exists only if |sin(DT/2)|/(DT/2) = |sin κT|/(κT), and this is impossible for T ≤ 2π/D. For Theorem 12.4 I found only the real case in the open strip (correction 6).

## 6. Abstract, Section 1.2, language, form

- Every sentence of the new text outside the proofs was read a second time after the proofs; corrections 1 to 5 and 8 come from this reading.
- First page, `pdfauthor` and the sentence on the generation of the proofs: as required, unchanged. No names of companies or products elsewhere, no e-mail addresses.
- Own build: 23 pages, no undefined reference, no overfull box. With all corrections: 23 pages, no warning, all 97 labels keep their numbers, abstract 1754 characters. I looked at the images of pages 19 to 22.
- `STATUS.md` and `code_section12/check12.py`: I ran the program; its output agrees with the file. It tests (12.1), (12.3) and Proposition 12.5, but not Proposition 12.2 and Theorem 12.4; for these see Section 4.

## 7. Corrections (lines of the `main.tex` above; every old text occurs exactly once)

**1** (minor). Abstract, line 35. The next sentences ("short and elementary. They use the concavity of the sine, …") are not true for the new result: it uses [L3, Theorem 1.7] and a count of real zeros. The word "consecutive" is missing (with holes the statement is not known, see also Remark 12.6). "Period" already means the period of the functions in the preceding sentence; for the lists the paper says "step".

Old:

```latex
The constant $4$ is also sufficient for translates of a symmetric cluster of frequencies with a period of at most $2\pi/|I|$. The proofs of the inequalities with the constant $4$ are short and elementary.
```

New:

```latex
The constant $4$ is also sufficient for consecutive translates of a symmetric cluster of frequencies with a step of at most $2\pi/|I|$; for this we count real zeros and use a theorem of a companion paper. The proofs of the other inequalities with the constant $4$ are short and elementary.
```

**2** (minor). Section 1.2, last paragraph, line 120. The same word is missing, and the quoted theorem should be named: the count of zeros alone does not give the inequality.

Old:

```latex
that consist of translates of one symmetric cluster of frequencies by the multiples of $D\le2\pi/|I|$, for example
```

New:

```latex
that consist of translates of one symmetric cluster of frequencies by consecutive multiples of a number $D\le2\pi/|I|$, for example
```

**3** (minor). Section 1.2, last paragraph, line 120. See correction 2.

Old:

```latex
The proof counts real zeros. For pairs we also count complex zeros
```

New:

```latex
The proof counts real zeros and uses a theorem from \cite{L3}. For pairs we also count complex zeros
```

**4** (minor). Section 12.1, text after Proposition 12.2, line 817. False for unions. Example: the union of Λ({0},1,2) = {−½,½} and Λ({0},s,3) = {−s,0,s} with a small s. For s → 0 the space tends to the span of 1, x, x², cos(x/2), sin(x/2), whose critical length is 4j_{3/2,1} = 17.97… (cycloidal spaces, Carnicer, Mainar and Peña; see arXiv:1904.09253, Theorem 4.6), so for small s the bound n−1 is true in intervals of length 2.8·2π. The sentence is true for one progression.

Old:

```latex
For $K_i=\{0\}$ and $N_i\ge2$ the number $2\pi/D_i$ is best possible.
```

New:

```latex
For a single progression, that is $K=\{0\}$, with $N\ge2$ the number $2\pi/D$ is best possible: the function $\sin^{N-1}\frac{Dx}2$ has zeros of order $N-1$ at $0$ and at $2\pi/D$.
```

**5** (minor). Remark 12.6, line 933. The source (`targets/turan-constant-four-C5`, Theorem 1.1) needs two conditions, (A1) and (A2), not only the bound for the argument, and its conclusion has the additional factor n.

Old:

```latex
For other lists it would be sufficient that the argument of a certain quotient has a modulus of at most $\frac\pi2$. We know this only for lists of small spread,
```

New:

```latex
For other lists the same argument would give the inequality \eqref{eq:nazarov} with $A=4$ and an additional factor $n$ on the right side under two conditions: in some open interval that contains the closure of $I$ no $p\not\equiv0$ in $H_\Lambda$ has $n$ zeros, and the argument of a certain quotient has a modulus of at most $\frac\pi2$. We do not prove this here. We know the two conditions only for lists of small spread,
```

**6** (minor). Section 12.2, text after Theorem 12.4, line 863. Two credits. (a) The bound for general lists is due to Langer; [Na2, Lemma 1.3] is in the bibliography. (b) For functions that are real on the middle line and for the open strip Theorem 12.4 is the classical count of zeros of linear forms with a Markov function. This is recorded in `targets/turan-constant-four-C4/AUDIT.md` ("Credits") and is missing in the paper. I checked that the classical argument gives n−1 for deg P = deg Q and for deg P = deg Q+1.

Old:

```latex
The bound for general lists is the number $n-1$ plus the quotient of the spread and $D$, so about $\frac32(n-1)$.
```

New:

```latex
The bound for general lists is the number $n-1$ plus the quotient of the spread and $D$ (Langer, see \cite[Lemma~1.3]{N2}), so about $\frac32(n-1)$. A part of the theorem is classical. Let $D=1$, $\alpha=0$, $z=e^{ix}$, and let $p$ be real on the line $\operatorname{Re}x=\pi$. Then, up to a factor without zeros, $p$ is a linear form $P_1(z)(-z)^{-\epsilon}+Q_1(z)$ with real polynomials $P_1,Q_1$. Since $(-z)^{-\epsilon}$ is a Markov function, the bound $n-1$ for the open strip follows with the method of \cite[Section~2]{LL}. For complex coefficients and for the closed strip we need another argument.
```

**7** (minor). References, after [Le], line 981. New reference for correction 6. The data agree with the pages of the publisher and of arXiv.

Old:

```latex
\emph{Which functions preserve Cauchy laws?}, Proc. Amer. Math. Soc. \textbf{67} (1977), no.~2, 277--286.
```

New:

```latex
\emph{Which functions preserve Cauchy laws?}, Proc. Amer. Math. Soc. \textbf{67} (1977), no.~2, 277--286.

\bibitem[LL]{LL}
G.~L\'opez Lagomasino, \emph{An introduction to multiple orthogonal polynomials and Hermite--Pad\'e approximation}, in: Orthogonal Polynomials: Current Trends and Applications, SEMA SIMAI Springer Ser., vol.~22, Springer, Cham, 2021, pp.~237--271; arXiv:1910.08548.
```

**8** (cosmetic). Section 12.1, text after Theorem 12.1, line 811. In [L3, Theorem 1.7] the steps are smaller than 2π/|I|; the case of equality is new here.

Old:

```latex
For $K_i=\{0\}$ the theorem is contained in \cite[Theorem~1.7]{L3}.
```

New:

```latex
For $K_i=\{0\}$ and $D_i<2\pi/|I|$ the theorem is contained in \cite[Theorem~1.7]{L3}.
```

**9** (cosmetic). Section 12.1, first sentence, line 798. The empty set should be excluded.

Old:

```latex
be a finite set with $K=-K$. Let
```

New:

```latex
be a finite non-empty set with $K=-K$. Let
```

**10** (cosmetic). Proof of Proposition 12.5, first sentence, line 911. The numbers y_l need not be different.

Old:

```latex
and that the numbers $r_l=e^{-y_l}$ satisfy $r_1<\dots<r_n$.
```

New:

```latex
and that the numbers $r_l=e^{-y_l}$ satisfy $r_1<\dots<r_n$; if two of them are equal, then the right side is $0$.
```

**11** (cosmetic). Proof of Theorem 12.4, Step 3(c), line 897. "In this order" can be read in two ways.

Old:

```latex
The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order.
```

New:

```latex
The exponent is largest if $\Lambda_h,\Lambda_{h-1},\dots,\Lambda_1$ are consecutive blocks in this order, so that $\Lambda_h$ contains the smallest elements.
```

## 8. Optional improvements

1. After Theorem 12.1: [L3, Theorem 1.7] gives more, namely the factor c_n(|I|/|E|) ≤ nρ(|I|/|E|)^(n−1) with ρ(r) = 2r−1+2(r²−r)^(1/2), and this is the exact rate of growth for every ratio (the sheet says so).
2. After Proposition 12.2: "In the theory of differential equations such intervals are called intervals of disconjugacy, and their largest length is the critical length", with the reference C. V. Beccari, G. Casciola, M.-L. Mazure, *Critical length: An alternative approach*, J. Comput. Appl. Math. 370 (2020), 112603.
3. After Theorem 12.4: the number n−1 is best possible, because n−1 zeros in the strip can be prescribed.
4. Remark 12.6: for |E| ≥ δ_0|I| and up to a factor e^(o(n)) only 2π < D|I| < 8π is open for pairs (`targets/turan-constant-four-C4`, Remark (3) in Section 1). This has had two readers only, so it should wait or be written with its proof.

## 9. Sheet N129

- Item (j) of Section 3.3, the two "proofs in brief" (clusters; complex zeros for pairs) and the remarks on pairs in "open parts" agree with Section 12. No error found.
- When version 2.1 is final, three places have to be changed: the row "(j) for clusters and pairs; complex zeros for pairs" of the table (third paper, Section 12, paper audits), the entry of the third paper in "Papers and records" (version 2.1, 23 pages, Section 12), and the paragraph "Not yet in a final paper" (only the theorem on the capacity and statement (5) remain there).
- The credit of correction 6 is missing on the sheet, too.
