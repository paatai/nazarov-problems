Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 6 (four in the paper, two on the sheet), cosmetic 6. All theorems and all proofs are correct. In Proposition 5.2 the definition of the prediction error has to be corrected (a square root); the other fixes concern a condition n ≥ 1 that is missing in two side remarks, two credits, and two points of the sheet.
`main.tex` md5 `1c8a8db3cb182b5216c5d73ffab73f48` (compiled PDF read, 23 pages); sheet `problem.tex` md5 `cf9af5a596db0f4473c27eb3ad9c71c2`. Paper auditor 1, started 17:56 PT, final version 18:30 PT, 29 December 2026. Not read: `n134_AUDIT_paper_2.md`.

# Hostile audit no. 1 of the paper on N134 (paper/semi-one-sided-sharp) and of the sheet

## 1. Table of statements

| Statement | Verdict | What was done |
|---|---|---|
| Lemma 3.1 (growth), Lemma 3.2 (Turán), (3.1), (3.2) | VALID | rederived; Theorem 1.4 of [Na1] compared with the source |
| Prop. 4.1 ⇒ Theorem A (induction) | VALID | rederived, also f_1 = 0, c_k = 0, n = 0 |
| Section 4.2, (4.3)–(4.5) | VALID | rederived, also D_0 = 0 |
| **Lemma 4.2 (main lemma)** | **VALID** | all five steps rederived; constants in interval arithmetic |
| **Prop. 4.1, Theorem A (main proof)** | **VALID** | three cases rederived |
| Remarks 4.3, 4.4, 4.5 (integrator only) | VALID | rederived |
| Corollary B | VALID | rederived |
| Prop. 5.1 (integrator only), Corollary D | VALID | rederived; the identity f^(0) = −1 also tested numerically |
| Prop. 5.2 (integrator only) | VALID WITH FIX | proof correct; "mean square error" is wrong by a square root (issue 1) |
| Corollary E, Remark 5.3 | VALID | rederived |
| Lemma 6.1, Lemma 6.2, Prop. 6.3 | VALID | rederived, all constants |
| **Theorem C, C > 32 C_A²** | **VALID** | rederived |
| Corollary C.1 (integrator only) | VALID | rederived |
| Lemmas A.1–A.4, Prop. A.5, Remark A.6 | VALID | rederived |
| Lemmas A.7–A.10, end of the second proof, C'_A ≈ 8·10¹¹ | VALID | rederived; Lemma A.10 also tested numerically |
| Section 1.1 (question, quotation) | VALID | verbatim; answered in the case that the author names |
| Section 1.3 (literature) | VALID WITH FIX | wrong credit (issue 2), missing credit (issue 4) |
| Sections 1.4 and 7 | VALID WITH FIX | n ≥ 1 is missing (issue 3) |
| Section 2, Appendix A.1 (ideas) | VALID | one interval is imprecise (issue 8) |
| Sheet N134, new text and changed lines | VALID WITH FIX | issues 5, 6 |

## 2. Issues (lines of `main.tex`; every new text was compiled in a patched copy, no warnings)

### Minor, paper

**1. Section 5.2, l. 525, and Section 1.2, l. 152: "mean square error".** The least mean square error of the prediction from the full past is exp(∫log w); σ = exp(½∫log w) is its square root, and σ_K (by the proof of Prop. 5.2 the infimum of (∫|p|²w)^{1/2}) is a square root as well. As printed, the sentence on Szegő's theorem is false if ∫log w ≠ 0, and "the error is the number cost_μ(K)" in Section 1.2 contradicts the word "mean square". Replace in l. 525 `By Szeg\H{o}'s theorem, the least mean square error of the prediction of $X_0$ by linear combinations of the $X_{-k}$, $k\ge1$, is $\sigma=\exp\bigl(\frac12\int_\T\log w\bigr)$. For a finite set $K$ of positive integers let $\sigma_K$ be the error of the prediction` by
```latex
By the \emph{error} of a prediction we mean the square root of its mean square error. By Szeg\H{o}'s theorem, the least error of the prediction of $X_0$ by linear combinations of the $X_{-k}$, $k\ge1$, is $\sigma=\exp\bigl(\frac12\int_\T\log w\bigr)$. For a finite set $K$ of positive integers let $\sigma_K$ be the least error of the prediction
```
and in l. 152 `then the least mean square error of the linear prediction of one term from the past is $1$.` by
```latex
then the least error (the square root of the mean square error) of the linear prediction of one term from the past is $1$.
```

**2. Section 1.3, l. 173: wrong credit.** The theorem with O(e^{−δ√q}) is not Shamoyan's. The introduction of [Sh] quotes it with the words "[1] установлена Теорема", and [1] is H. S. Shapiro (1966). The same credit is in A. Bourhim, O. El-Fallah, K. Kellay, Indiana Univ. Math. J. 53 (2004), p. 348. Shamoyan's own result is the exact condition Σ n^{−3/2} log α_n = ∞ for regular bounds 1/α_n. Replace `Shamoyan \cite{Sh} proved the following: if $f$ is analytic and of bounded characteristic … then $\hat f(-q)=0$ for all $q\ge1$.` by
```latex
If $f$ is analytic and of bounded characteristic in $\D$ with boundary values in $L^1(\T)$, and if $\hat f(-q)=O(e^{-\delta\sqrt q})$ for some $\delta>0$, then $\hat f(-q)=0$ for all $q\ge1$. This is a theorem of H.~S.~Shapiro \cite{Shp}, see the introduction of \cite{Sh}; Shamoyan \cite{Sh} found the exact condition on the rate for regular sequences.
```
and add before `\bibitem[Sh]{Sh}`
```latex
\bibitem[Shp]{Shp}
H.~S.~Shapiro, \emph{Weighted polynomial approximation and boundary behavior of analytic functions}, in: Contemporary Problems in Theory of Analytic Functions (Internat.\ Conf., Erevan, 1965), Nauka, Moscow, 1966, 326--335.
```

**3. Section 1.4, l. 182, and Section 7, l. 665: the condition n ≥ 1 is missing.** For n = 0 the inequality |ĥ(N)| ≤ Cⁿρ^ϑ is false for every C and every ϑ > 0 (N = 0, h = 1, |F| = ½, ρ = 2^{−1/2}), so the "open question" in Section 7 has a trivial negative answer as printed, and "Corollary B proves this inequality for |F| ≥ 1 − β_0" is not true for n = 0. Statement (L*) of [SOS] has "n ≥ 1". With n ≥ 1 both passages are correct (e^{C_A(n+1)} ≤ e^{2C_An}; for (1.3) the factor √2 is absorbed by Cⁿ). In l. 182 replace `in the situation of Corollary~B for all sets $F$ with $|F|\ge\frac12$.` by
```latex
in the situation of Corollary~B for all $n\ge1$ and all sets $F$ with $|F|\ge\frac12$.
```
and in l. 665 `with absolute constants $C$ and $\vartheta>0$ for all sets $F$ with $|F|\ge\frac12$?` by
```latex
with absolute constants $C$ and $\vartheta>0$ for all $n\ge1$ and all sets $F$ with $|F|\ge\frac12$? (For $n=0$ the function $h=1$ shows that it is false.)
```

**4. Section 1.3, l. 177: missing credit.** Theorem 3.1 of [Bo] is a formula for the random variable X_0 − X̂_0. The formula for its mean square, which is the quantity that the paper estimates, was derived before by Pourahmadi (1994); Bondon says so in his introduction and in Remark 3.1(a), and [SOS] has this credit. Replace `in the case of finitely many missing observations \cite[Theorem~3.1]{Bo}.` by
```latex
in the case of finitely many missing observations \cite[Theorem~3.1]{Bo}; the formula for its mean square is due to Pourahmadi (1994), see \cite[Section~1 and Remark~3.1(a)]{Bo}.
```

### Minor, sheet (lines of `problem.tex`)

**5. l. 78: the size of the constant.** The proof printed on the sheet has C_A = 1.7·10^{16}, so it gives 32C_A² = 9.6·10^{33}. The number 10^{25} belongs to the second proof, which is only mentioned. Replace `The proof gives a constant of the size $10^{25}$; no attempt was made to make it small.` by
```latex
The proof below ($C_A\approx2\cdot10^{16}$) gives a constant of the size $10^{34}$, and the second proof of Theorem~A ($C_A\approx8\cdot10^{11}$) one of the size $10^{25}$; no attempt was made to make it small.
```

**6. l. 119, 128, 139, 148: relations between the constants.** The outline uses 8Dq^{−2} ≤ ⅛c_1D_0, that is, 64q^{−2} ≤ c_1/8, and in the case D_0 ≤ C'm also 8C'c_2 ≤ 1. Neither is stated, and the first one is not a matter of course, because c_1 depends on q (it is of the order 1/q). Replace `Let $q$ be a large absolute constant, $N_i=q^{-i}\max K$, let` by
```latex
Let $q=3\cdot10^8$, $c_1=1/(4\cdot10^5q)$, $c_2=c_1/72$ and $C'=256$; so $64q^{-2}\le\frac18c_1$ and $8C'c_2\le1$. Let $N_i=q^{-i}\max K$, let
```
then `There are absolute constants $c_1>0$ and $C'$ such that, if $D_0>C'm$, then` by `If $D_0>C'm$, then`; `Hence $D_0\le C''m+\frac25D_0$` by `Hence $D_0\le50m+\frac25D_0$`; `and this is (A.1) with $c_2=c_1/72$.` by `and this is (A.1).`

### Cosmetic, paper

**7. Lemma 4.2, Step 3, l. 383.** The majorant A_0 + D((y−y_0)/(Y−y_0) + 2ω) is not continuous at the two lower corners of 𝓡. This does no harm, because log|Φ| ≤ A_0 there, but it should be said. Before `As $\log|\Phi|$ is subharmonic, the same is true in $\mathcal R$.` insert
```latex
(At the two lower corners, where $\omega$ is not continuous, $\log|\Phi|\le A_0$.)
```

**8. Section 2.3, l. 216.** Harnack's inequality gives no bound for v near y = 0 (and v can be large there). Replace `around the segment $x=x_0$, $0<y\le Y$.` by
```latex
around the segment $x=x_0$, $y_0\le y\le Y$, where $y_0$ is a small multiple of $D_0$.
```

**9. Section 7, l. 665.** "One block" is meant as in Section 1.3 (next to N); only for this case the inequality of Beauzamy and Enflo is applied. Replace `if these coefficients form one block.` by
```latex
if these coefficients lie in a block of $n$ positions next to $N$.
```

**10. Section 5.2, l. 522.** The reason for "not empty" is missing. Replace `because the conditions define a closed convex set in $H^2$ that is not empty.)` by
```latex
because the conditions define a closed convex set in $H^2$ that is not empty; it contains the Taylor polynomials of $1/\delta_\mu$ of large degree.)
```

**11. Section 5.2, l. 495.** For general λ the function δ is not bounded and δv need not have boundary values in L², so the hat has to be explained. Replace `with $v(0)=1$ and $\widehat{\delta v}(k)=0$ for all $k\in K$.` by
```latex
with $v(0)=1$ and $\widehat{\delta v}(k)=0$ for all $k\in K$; here $\widehat{\delta v}(k)$ is the Taylor coefficient of the analytic function $\delta v$ in $\D$.
```

**12. Section 1.1, l. 85.** z is used on 𝕋 (z^{−N}h, c_kz^{−k}), but z = e^{ix} is never written. Replace `We identify a function in $H^2$ with its boundary values on $\T$.` by
```latex
We write $z=e^{\ii x}$ on $\T$ and identify a function in $H^2$ with its boundary values.
```

## 3. Optional improvements

1. The printed Russian original says "так как скорее всего лишним является даже логарифмический множитель" ("because most likely even the logarithmic factor is superfluous"). One could quote it in Section 1.1; it is stronger than "might have been superfluous".
2. Section 1.3: Kozma and Olevskii add that the question on −Q ∪ ℤ⁺ "was considered by F. Nazarov in the early 90s in an unpublished work"; this fits here.
3. Abstract: "a uniqueness theorem for functions on the circle that vanish on a large set and whose negative Fourier coefficients …".
4. Section 1.2, after Theorem C: give the sizes, 10^{34} with (3.1) and 2·10^{25} with the appendix.
5. Section 3.3: "The only condition on it is that it is large" is not quite exact, since the number 256 in Lemma 4.2 needs log(896q²) + log 3 + 2 < 0.6·256 (true for all q up to e^{70}).

## 4. Sources

*Opened (full text or the quoted passage):* Nazarov 1993, the author's file (md5 347f6f8b717c4c5e0c658726c2e49bb3, the same as in STATUS.md; file date 28 December 1992) and the Math-Net text of the Russian original; Shamoyan 1995 (Math-Net text, introduction and references); Volberg–Jöricke (introduction, Theorem 1); Malman (Theorem A; "to appear in Amer. J. Math." confirmed by the journal's list); Kulikov–Nazarov–Sodin (introduction); Kozma–Olevskii (end of §4); Olevskii–Ulanovskii (Section 6); Pourahmadi–Inoue–Kasahara (Section 1); Bondon (introduction, Theorem 3.1, Remark 3.1); Beauzamy 1992 (Lemma 3.2); Bourhim–El-Fallah–Kellay 2004 (pp. 347–349); the companion papers [SOS], [EXT], [OSM], [SOU] in the repository. *Only abstracts:* Jaming; Nazarov 2000. All 20 DOIs agree with Crossref.
*Not opened:* Amrein–Berthier, Benedicks, Morgan, Volberg 1982, Beauzamy–Enflo 1985, Beauzamy 1995, Demange, Jöricke, Douglas–Shapiro–Shields, Aleksandrov, Garnett, H. S. Shapiro 1966 (credit from two later papers).

Quotations from Nazarov: Theorem 1.4 (14/μ(E), sum of the moduli, μ(𝕋) = 1), Theorem 2.2 (130, 66), Corollary 2.3, the number 33, Lemma 2.5 (hypothesis G(f) ≤ G ≤ 1), the condition 1/p + 1/q < 1, "we know much less", §§2.1, 2.4, 2.5: all correct. Two short searches found no earlier version of Theorem A or Theorem C.

## 5. Log of the checks (from 17:56 PT; end time see the first block)

**Lemma 4.2.** Step 1: M ≤ max(3, 41.5·Y/y) ≤ 83·1024q = 84992q < 10⁵q; v is the half-plane Poisson integral of its boundary function without a linear term, because v → v(0) as y → ∞. Step 2: the discs stay in the rectangle, since r ≤ Y/2; the exponents are 11/32 ≤ 3/8 at the bottom and 1/4 + 96/q² ≤ 3/8 on 𝓡; the operator bound uses |κ| ≤ 1 and p! ≤ m^p < r^p. Step 3: Y/(Y−y_0) + 1/π = 1.3184 < 2. Step 4: I differentiated the formula for φ_{i−1}: φ′_{i−1} − κ_iφ_{i−1} = φ_i, correct; κ_i − α ≥ α = 1/(4q); factor 1 + 4q(8q)^{l−i} ≤ (8q)^{l−i+1}; α(Y−y_0) ≥ D. Step 5: k_0 ∈ K_a, (k_0−k′)/N ≥ 1/(2q); log(896q²) + log 3 + 2 = 48.94 ≤ 50; D_0 ≤ 83.4m.
**Section 4.4.** Case 0: 2048c_2 = 2.4·10^{−13}; Case 1: c_1/8 ≥ 8c_2; Case 2: measures ¼ + ¼ < ½, gain ¼c_1D_0, loss ⅛c_1D_0, c_1/8 = 9c_2, t ≤ 9D_0. **Section 4.2:** Σ_{i<j}2^{i−j} < 1, 1 + 1 + 2 + 4 = 8.
**Section 6.** The three expectations, |S| ≥ 1/(4P), σ² = 8ε²/P, X/σ = (√2ε)^{−1}, 4C_APb = 8C_A²ab, (8P)^{1/2} = 4(C_Aa)^{1/2}; C/4 > 8C_A²; the shift by ξ_0 for both signs; Lebesgue points. Lemma 6.1 also for f*(a) = 0. C.1: ab = u/(B^{1/p}B′^{1/p′}).
**Section 5.** Prop. 5.1: p_k has leading coefficient 1, K = ∅ allowed, truncation in L¹, weak limits. Prop. 5.2: X_{−k} ↔ z^k, Ω outer, change of finitely many coefficients. Cor. E: c(1 − C_Aβ) = C_A.
**Appendix.** (A.2): 8.876 < 9; 1.00556 < 1.03448; 1.034001 < 1.034483; 3279.1 < 3500. 181.84 ≤ 182. Lemma A.4: mean value k/λ_i ≤ 4; the two contributions come from disjoint subsets of K_j ∪ … ∪ K_i. Step A: 2 + log 969 per term; Harnack with |s′−s| ≤ δ_0 Im s. Step B: 9W + 9W, 2 log 2 < 2, 8 − 1 = 7. Step C: 7 + ¼ = 29/4, −½ + ¼ = −¼, 29(γ^r − 1). Lemma A.7(c) with t_0 = 0; Lemma A.10: 1/32 > η_1, S > 2ℓ_j in (ii), final factor 1.00458 ≥ 1.00202. C′_A = 799 091 458 049.
**Sections 1.4 and 7.** Compared with [SOS] (Theorems A–I, (L*), Prop. 8.1(c), Corollaries), [EXT] (reduction with |E| = β, A < (1−β)/β: C_A works for β < 1/(1+C_A)), [OSM], [SOU] (the two questions, Corollary 4(ii)–(iv)). The bound e^{2√(2Mk)} rederived.
**Sheet.** Compiled; all new text and all lines that differ from the version in the repository were read, the unchanged proofs of the items (7)–(13) only in samples. The consequences (i)–(iii), the note at (4) (C = e^{2C_A}, ϑ = ½, n ≥ 1), the note at (11)(b) and the condition β < 1/(C_A+1) are correct.
**Numerical tests (evidence only).** (1) Prop. 5.1: f^(0) = −1 and no forbidden frequency, errors < 10^{−14}, 200 cases. (2) Theorem A: 10 366 random multi-scale cases (n ≤ 13, frequencies ≤ 400): log|f^(−k)|/(n + ∫log⁺|f|) ≤ 0.91. (3) Prop. 4.1: in 1407 nearly extremal cases the inequality (4.1) holds for suitable N′, ρ, t even with c_2 = ½. (4) Lemma A.10: 144 functions D, no violation; in the 20 cases with Γ < η_1Λ one has Λ′/Λ ≥ 1 + 0.70ε_2.
**Formal points.** 23 pages, 27 references, no undefined references, no warnings; PDF text identical with my own compilation; pdfauthor and first page "Curated by Paata Ivanisvili"; the acknowledgment sentence is there once; no other product names, no e-mail addresses.
**Attack list of STATUS.md.** Points 1–11: each of them checked, no error found (1: 83, 1024q, 10⁵q, c_1; 2: r > m, the discs, products of some of the operators; 3: all four sides, α = 1/(4q); 4: direction, κ_i > 2α, e^{−D}; 5: E is fixed before x_0 is chosen, index k_0; 6: maximum of 2^{−i}d_i, D_0 = 0; 7: ¾ + ¾ − 1, equal means, three blocks because of (3.2); 8: ρ^{−k} ≥ 1; 9: the three expectations, 8C_A²; 10: f^(0) = −1, conventions, density; 11: (A.8), (A.9), the chain, Case 2). Point 12: issues 2, 3, 4.
**Notes in INTEGRATION.md, (f) and (g)** (sheets N130, N133, four older papers): read; the proposed sentences are correct.
