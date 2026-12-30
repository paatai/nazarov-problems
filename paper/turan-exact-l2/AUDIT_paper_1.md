Curated by Paata Ivanisvili

**Paper audit 1 of `paper/turan-exact-l2` (problem N129, "The exact L² form of Turán's lemma and the constant 4"): ACCEPT WITH FIXES.**
Fatal: 0. Major: 0. Minor: 5 in the paper (P1–P5), 5 in the text blocks for the sheet (S1–S5). Cosmetic: 5 (C1–C4, S6).
Read: `integration/n129_exact/paper/turan-exact-l2/main.tex`, md5 905a66a8ae7c6b4348cc6f812db4b0cf (723 lines); `main.pdf`, md5 f4711667c557fe9a1d5f93616435dcc8 (16 pp.); `INTEGRATION.md`, md5 a003ad1d2f9b1067699da54ed5ef76e1; `AUDIT.md`, md5 5cce957ffefe9f582ffad105959c8dd7.
Tuesday 29 December 2026; started 17:57 PT, final version 18:40 PT. The report of the other auditor was not read.
(Equation numbers are those of the PDF.)

In one paragraph: every theorem, lemma, corollary and numbered remark of the paper was derived again, line by line; I found no gap and no wrong constant in a proof. All theorems are true as printed. The statements that only the integrator had read are correct as well, except the last sentence of Remark 6.3 and one sentence of Section 7. The five fixes of the paper concern sentences outside of the proofs: one false sentence on what is known for A_n (Section 7), one wrong statement on the published version of Erdélyi's paper, one missing hypothesis in a remark, and two attributions. All quotations from Nazarov, Halász, Denisov, Erdélyi, Zhang and Friedland were compared with the sources and are verbatim.

## 1. Table of statements

| Statement | Verdict | What was done |
|---|---|---|
| (1.4), (1.5), κ_n(0,b) = n²/b | VALID | derived |
| Theorem 1.1, inequality (1.6) | VALID | derived; 420 random lists Λ, n ≤ 7, real / Im λ < 0 / imaginary, 400 digits: ratio ≤ 1 |
| Theorem 1.1, equality iff λ_1 = … = λ_n ∈ ℝ (new text) | VALID | derived, Section 4, no. 5 |
| Theorem 1.1, best constant for distinct real λ_j | VALID | derived; ratio → 1 for clustered λ_j |
| (1.7), any point outside of J | VALID | derived |
| Theorem 1.2, one q for all a; monotone weights; sentence after it | VALID | derived; q computed for n ≤ 6 from the operator S (Section 7) |
| Theorem 1.3, (1.9), (1.10), (1.11) | VALID | derived; (1.9) on a grid of x ∈ I with frequencies on both sides of ℝ |
| Corollary 1.4 (a), (b), (c), with "exact up to 2n" and "2 is best possible" | VALID | derived; n = 1 and r = 1 included |
| Theorem 1.5, m ≥ −1, N ≥ n | VALID | derived; 600 random cases |
| Theorem 1.6 (a), (b), (c), (d) | VALID | derived; (b) against sublevel sets, 3000 cases |
| Corollary 1.7 | VALID | derived; same 3000 cases |
| Lemma 2.1 | VALID | derived; n = 3 by quadrature, half-plane rotated |
| Lemma 2.2 (i), (ii) | VALID | derived |
| Lemma 2.3 (contraction, causality) | VALID | derived |
| Proposition 2.4 | VALID | derived, with multiplicities |
| Remark 3.1 (formula for Sh; q for n = 2) | VALID | derived; checked for n = 3 with complex λ_j; it is true for all h (Section 6, no. 1) |
| Remarks 3.2, 3.3 | VALID | derived; [EMM, Lemma 9] opened |
| (4.1), (4.2), (4.4), c_k, 49/60 | VALID | recomputed |
| Remark 5.1, (5.3), (5.4) | VALID | exact rational arithmetic, n ≤ 5, m ∈ {−1,0,1,3} |
| Remark 5.2 | VALID | derived; Halász' bound checked in a later paper of Totik |
| Remark 5.3 | VALID | derived; [De, (7), (8), Lemma 3.1] opened; factor π²/4 recomputed |
| Remark 5.4 | VALID | derived |
| Lemma 6.1 (convexity), Lemma 6.2 | VALID | derived; f and f′ checked for n ≤ 8 |
| Remark 6.3 | VALID WITH FIX | last sentence, P3 |
| Section 1.6 (literature) | VALID WITH FIX | P2, P4, P5; the claims on arcs, Tijdeman, radiators are correct |
| Section 1.7 (earlier paper) | VALID | all numbers compared with `paper/turan-constant` |
| Section 7 | one sentence FALSE | P1 |
| INTEGRATION.md (a), (b), (c) | VALID WITH FIX | S1–S5 |

## 2. Issues in the paper

**P1 (minor, must be fixed: the sentence is false).** Section 7, second paragraph, main.tex l. 642: "For $n\ge4$ we know only the two bounds in \eqref{eq:An}." The factor of Makai and de Bruijn, from which the sentence before takes $A_3=2\sqrt2$, gives better upper bounds than (1.11) for n = 4, 5, 6: 3.302, 3.615, 3.839 against 3.867, 3.900, 3.920. Derivation: by (A.3) of [P], M_n(r) ≤ P_{k−1,n} with k = ⌈(n−1)(r−1)⌉ ≥ 1, r > 1, P_{m,n} = Σ_{j<n}2^jC(m+j,j); here k + n − 2 < (n−1)r. For n = 4: P_{k−1,4} = (4/3)k³ + 6k² + (20/3)k + 1 < (4/3)(k+2)³ < 36r³. In the same way, 2^{n−1}(k+n−2)^{n−1}/(n−1)! − P_{k−1,n} has only positive coefficients for n = 5, 6 (checked exactly for 3 ≤ n ≤ 12). For n ≥ 7 the bound (1.11) is the better one. Replace the sentence by:

```latex
For $n\ge4$ we know only bounds. The lower bound is the one in \eqref{eq:An}. For $n=4,5,6$ the best constant $P_{m,n}=\sum_{j<n}2^j\binom{m+j}j$ of Makai and de Bruijn gives a better upper bound than \eqref{eq:An}. Indeed, $M_n(r)\le P_{k-1,n}$ for $r>1$ and $k=\lceil(n-1)(r-1)\rceil$ by \cite[(A.3)]{Old}, we have $k+n-2<(n-1)r$, and a comparison of the coefficients of the powers of $k$ gives $P_{k-1,n}<\frac{2^{n-1}}{(n-1)!}(k+n-2)^{n-1}$ for $n=4,5,6$ and $k\ge1$. So $A_4\le36^{1/3}<3.31$, $A_5\le4\,(2/3)^{1/4}<3.62$ and $A_6\le5\,(4/15)^{1/5}<3.84$.
```

**P2 (minor, must be fixed: wrong statement about a source).** Section 1.6, "Evaluation at an endpoint", l. 196: "In the published version this is stated as a conjecture." I opened both published versions (math-net). The English one, Sb. Math. 208 (2017), p. 436, after (1.7), has word for word the sentence of the arXiv version ("We suspect that the above inequality holds …"). Only the Russian text of Mat. Sb. says "Наша гипотеза состоит в том, что …". Replace the sentence by:

```latex
The published English version has the same sentence; in the Russian version it is called a conjecture.
```

**P3 (minor: false without a further hypothesis).** Remark 6.3, last sentence, l. 635: "if $h$ vanishes outside of $E$, we know only that $Sh$ vanishes outside of the convex hull of $E$." To the left of E this is Lemma 2.3, but to the right of E it needs the moment conditions of Proposition 2.4. Example: n = 2, λ_1 = 1, λ_2 = −1, h = 1 on (0,1) and 0 elsewhere. Then (Sh)(t) = cos t for 0 < t < 1 and (Sh)(t) = t^{−2}cos t − t^{−3}sin t ≠ 0 for t > 1 (from the formula in Section 6, no. 1; checked against the mean of ĥ(m_θ)). Replace the sentence by:

```latex
This is also the reason why the operator $S$ does not give \eqref{eq:X}: if $h$ vanishes outside of $E$ and satisfies the assumption of Proposition~\ref{prop:transplant}, we know only that $Sh$ vanishes outside of the convex hull of $E$.
```

**P4 (minor: claim on a published question is a little too wide).** Section 1.6, "The questions of Halász", l. 190: "Corollary 1.4(c) answers both questions." The first quotation asks for the accurate factor "in this **and related results**"; Corollary 1.4(c) gives it for the inequality that he recalls, not for the related ones (his first main theorem for long ranges of ν, the second main theorem). Moreover p. 260 of the same paper (opened) states a further expectation: for the maximum over a ≤ |x| ≤ a+1 on the right side "√a can probably be replaced by a". It is not answered by this paper. Replace the sentence by:

```latex
For the inequality between $|f(0)|$ and $\max_{[a,a+1]}|f|$ Corollary~\ref{cor:consequences}(c) answers both questions.
```

and, if you wish, add at the end of the paragraph (the question was settled in this project, `targets/halasz-gap-inequality/AUDIT.md`, sheet N234, item (vii); the bibliography entry is [Iv2] of `paper/turan-small-sets-2`):

```latex
Hal\'asz \cite[p.~260]{Ha} also considers the maximum over $a\le|x|\le a+1$, and there he expects that $\sqrt a$ can be replaced by $a$. This is not covered by our results; it is true with an unspecified constant in the exponent, see \cite{Iv2}.
```

**P5 (minor: attribution).** Section 1.1, l. 52: "Nazarov \cite{N1,N2} proved that there is an absolute constant $A$ such that [(1.2)]". The note [N1] contains no proofs, and it does not claim (1.2) for complex frequencies: the quoted sentence itself says what is missing for its proof, and only a footnote of the English translation (p. 196) adds "Inequality (∗) is proved now!". The result is Theorem I of [N2] (opened). Replace in l. 52 and l. 56:

```latex
Nazarov \cite[Theorem~I]{N2} proved that there is an absolute constant $A$ such that
```

```latex
In the note \cite{N1}, an announcement of \cite{N2} in which \eqref{eq:nazarov} was still an open problem for complex frequencies, he introduces \eqref{eq:nazarov} with the words (p.~196 of the English translation; p.~119 of the Russian original):
```

**C1 (cosmetic).** l. 196 and l. 212 cite Erdélyi 2017 by the numbers of the arXiv version only. In the journal: Theorem 4.1 is Theorem 2.12, Lemma 12.9 is Lemma 3.9 (opened). Write `\cite[Theorem~2.12; Theorem~4.1 of the arXiv version]{Er}` and `\cite[Lemma~3.9; Lemma~12.9 of the arXiv version]{Er}`. The numbers (1.2) and (1.5) are the same in both.

**C2 (cosmetic, credit).** Section 4.1, l. 434–441: to add the two one-sided estimates at an interior point is the argument of Erdélyi's proof of his Theorem 2.3. Add after "The sum of these inequalities is": `(this step is as in \cite[proof of Theorem~2.3]{Er})`.

**C3 (cosmetic).** Section 1.6, "Two intervals", l. 188: after "see \cite[Appendix~A]{Old}" add ", and also Section~\ref{s:open} for $n=4,5,6$" (consequence of P1).

**C4 (cosmetic, credit).** Section 1.6, "Evaluation at an endpoint", l. 196: the lower bound (no factor smaller than n is possible in (1.17)) is Theorem 2.6 of Erdélyi 2017 (same number in both versions). Add after "with $n$ itself.":

```latex
That no factor smaller than $n$ is possible was observed in \cite[Theorem~2.6]{Er}.
```

## 3. Issues in the text blocks for the sheet (INTEGRATION.md)

The six LaTeX blocks compile in the sheet (test build), all \cite keys exist. The mathematics of the blocks agrees with the paper. To be changed:

**S1 (minor: false if read literally).** "4 … for every n". For every fixed n the best constant is smaller than 4 (A_2 = 2, A_3 = 2√2, (1.11)). Three places:
- (a) `short_title`: write `'Sharp constant in Turán''s lemma for exponential sums: for two intervals the best absolute constant is 4 (all n, all complex frequencies); open for measurable sets'`
- Block 2, heading: write

```latex
\item \emph{Two intervals: $(*)$ holds with $A=4$ for every $n$, and no smaller absolute constant is possible} (Theorem~E; Theorems~1.1--1.3 of the second paper below).
```

- Block 5, no. 5: write `With the results of this project $A_n<4$ for every $n$, and $\sup_nA_n=\lim_nA_n=4$, for two intervals.`

**S2 (minor).** Block 2: "there is equality for polynomials of degree $n-1$" is false for a general polynomial. Write `there is equality for a suitable polynomial of degree $n-1$`.

**S3 (minor; see P2).** Erdélyi wrote "We suspect … or perhaps for all f ∈ ℰ_n^+", not "conjecture", in the arXiv and in the published English version.
- (a) `status_refs`, label: `'T. Erdélyi, Inequalities for exponential sums, Sb. Math. 208 (2017), 433–464 — suspected that |f(0)| ≤ n‖f‖ in L²[0,1] holds for sums of n exponentials with real frequencies, perhaps also for exponents with nonnegative real parts, at least with (1+ε_n)n (in the Russian text: a conjecture); proved in this project'`, locator `'Section 1, after (1.7); p. 436'`.
- Block 2, (ii): replace "Erd\'elyi conjectured it also for" by `Erd\'elyi suspected it, ``perhaps'', also for`.

**S4 (minor; see P4).** Block 5, no. 4: write `For this inequality both questions are answered by Theorem~E in the section \emph{Our progress}.`

**S5 (minor: disagrees with the paper).** Block 2, "Power sums": "for $N>n$ we found nothing in the literature". The paper says (correctly) that there are estimates which are not sharp. Write `for $N>n$ we found only estimates that are not sharp`.

**S6 (cosmetic).** Block 3: after "for algebraic polynomials" add `of degree at most $n-1$`. Block 4, (2): after P1 one can add `(for example $3.17<A_4<3.31$)`.

(a) `our_status`, (b) the openness line, Blocks 1 and 6 are correct. The corrected title of Remez' paper (Block 5, no. 8) agrees with the bibliography of Gorbachev and Tikhonov.

## 4. The points that decide the validity (own derivation, short)

1. **Mean over the simplex.** For Re v_j > 0, ∏v_j^{−1} = ∫_{(0,∞)^n}e^{−Σx_jv_j}dx = 𝔼[(Σθ_jv_j)^{−n}]; the simplex is flat, so the cone measure in (2.1) is the uniform one. With v_j = 1/ζ_j − x and v_j = 1 − xζ_j the two generating functions have the same coefficients C(n+l−1, l), hence 𝔼[m_θ^{n+l}] = ∏ζ_j·𝔼[(Σθ_jζ_j)^l]. Both sides have degree n + l also under complex scaling, so every half-plane is allowed. In (2.7) the points ζ_j = s − λ_j lie in ℂ_+; this uses Im λ_j ≤ 0. The right side of (2.7) is entire in s, the left side only makes sense on ℂ_+; the paper defines G by the right side. Correct.

2. **Norm.** For fixed θ and t the function g = −1/(m_θ − t) has Im g > 0 and g = −1/s + O(|s|^{−2}), because Σθ_j = 1 and |s − λ_j| ≥ Im s. The arc of the half-disc contributes −iπ, so ∫Im g(x+iy)dx = π for every y > 0. With the Poisson integral this is ‖F∘m_θ‖ ≤ ‖F‖. No regularity of F on the line is used.

3. **Support.** Left end: |e^{ia(m_θ(s)−s)}| ≤ 1, which uses a ≥ 0 and Im m_θ ≥ Im s. Right end: |G(s)| ≤ C(1+|s|)^ne^{b|s|} on ℂ and G ∈ L²(ℝ) by Fatou; Rudin 19.3 with type b + ε, then ε → 0. The left and the right end are independent, and only the right end needs the moment conditions (compare P3).

4. **Theorem 1.2.** h ↦ ∫_0^b(Sh)p is bounded on L²(0,b), so q exists in L²(0,b); it is the same q for all a. The functions h with ∫ht^k = 0, 1 ≤ k ≤ n − 1, have the annihilator span{t, …, t^{n−1}}; hence q − p(0) is in this span. For h ∈ L²(a,b) no moment condition is needed. Correct also for n = 1.

5. **Equality.** If equality holds in (1.6) for p ≠ 0, then ‖Sh‖ = ‖h‖ for the extremal h. The variance identity 𝔼|F_θ − G|² = 𝔼|F_θ|² − |G|², integrated over Im s = y, has a left side that does not decrease as y ↓ 0 and a right side with limit 0. So F_θ = G for almost all, then for all θ, and at the vertices F(s − λ_j) = F(s − λ_k). A period τ ≠ 0 is impossible, since F → 0 as Im z → ∞ and F ∈ L²(ℝ), F(0) = 1. The remaining case λ_1 = … = λ_n = λ, Im λ < 0 is strict because of the factor e^{−2t Im λ} > 1. Correct; the degenerate case a = 0 is included.

6. **From L² to the constant 4.** b ≤ |I| and (b+a)/(b−a) = 2b/|J| − 1 ≤ 2r − 1; for x inside J the two one-sided estimates are added. c_{n−1} ≤ 3/4 for n ≥ 2, Σ_{i≥1}16^{−i} = 1/15, 3/4 + 1/15 = 49/60. Lower bound: T_{n−1}(2r−1)r^{−(n−1)} → 2^{2n−3}. Correct.

7. **Measurable sets.** f′(d) = (Σ_1/Σ_2)²(2/d − 1) (envelope argument, f is differentiable), Σ_1/Σ_2 is nonincreasing because P_{k−1} ≤ P_k and P′_{k−1}/P_{k−1} ≤ P′_k/P_k on [1,∞). In Lemma 6.2 the inequality |1 − t/τ| ≥ |1 − ψ(t)/ψ(τ)| needs only ψ(τ) ≥ τ and that ψ is a contraction. In Theorem 1.6(b) T < 2z follows from |p_1(2z)| = 1; z depends only on p_i, so the limit T′ → T_i in Corollary 1.7 is harmless. Correct.

## 5. Sources

**The published questions.**
| Source | Opened | Wording | Answered by the paper? |
|---|---|---|---|
| Nazarov 1992 (translation 1996, p. 196) | page image | quotation verbatim; the constant is the absolute constant A of (∗), "unknown even for the case of two intervals" | yes, for two intervals: A = 4 |
| Halász 1983, pp. 259–260 | page images | both quotations verbatim; (1) and Theorem 1 (30n²e^{6n√a}, 0 < a ≤ 1, Re λ_j ≥ 0) quoted correctly | yes for the inequality (1); see P4 |
| Denisov 2016 | text of the article | both quotations verbatim (after Lemma 3.2, where a reference number is omitted; after (8)); (7), (8), Lemmas 3.1, 3.2 used correctly | yes ("optimal constant 1"); (7): exact supremum over the points |
| Erdélyi 2017 | arXiv v1, author's version, published English and Russian texts | quotation verbatim; see P2 for the word "conjecture"; (1.2), (1.5), Theorem 4.1, Lemma 12.9 as used | yes, on the whole class ℰ_n^+, with n itself |
| Zhang, v2, Section 1.2.4 | yes | quotation verbatim; Theorem 1.1 and (18) (Laguerre weight) described correctly; the supremum is not attained for n ≥ 2, since no list Λ of distinct frequencies gives equality | yes |

**Also opened and in agreement with the text:** Nazarov 1993 (Theorem I, Theorem 1.5, Section 4.1); Erdélyi 2007, Lemma 3.4; Lorch–Russell 1988 (Corollary 2.1: the exponent is 2√(3A_k)·log 2, that is 3.282 for k = 2, which covers 0 < a ≤ 1, and it tends to 3.204 as a → 0; "close to 3.3" is right); Makai 1958 and 1959, Dancs 1958, de Bruijn 1960 (Section 3), Tijdeman 1970 ((1.6), page image), Kós 2008 (first two pages of each); Montgomery 2001, p. 282; Erdélyi–Musco–Musco, Lemma 9 (at the center of J it gives 2n/|J|); Friedland (quotation verbatim); Elliott–Jury; Protasov, Conjecture 1; Boole 1857, Art. 32 and Art. 33, (2.); Carlson 1963, (2.8); Dobrowolski 2017, Theorem 1.1 (it states Lawton's Theorem 1); Ma 1965, p. 1249; Gorbachev–Tikhonov (abstract page); Totik 2012, which restates (1) and Theorem 1 of Totik–Varjú.
**Only abstract or record:** Parsons 1987, Smith 1978. **Not opened by me:** Rudin (Theorems 19.2 and 19.3 are the two Paley–Wiener theorems in the form in which they are used), Turán 1953, Totik–Varjú 2007 itself, Letac 1977, Littlewood 1925, Szegő (formulas of Remark 5.1 checked by exact arithmetic), Remez 1936, Lawton 1983 itself.
Volume, year and pages of the entries that Crossref has were compared: no error.

**Novelty.** Searches of 29 December 2026 (web, arXiv, the December 2026 preprints on sparse Fourier sums, Remez inequalities in L^p, sharp discrete Sobolev inequalities; antenna theory; controllability Gramians): no earlier proof of Theorem 1.1 for real frequencies and none of Theorem 1.5 for N > n. The restrictions made in "What is new" (real exponents; N = n; polynomials) are correct and sufficient.

**Claims of Section 1.6 that need a small deduction (all correct).** Arcs: a point outside of J has distance at most (1−L)/2 from J, so |I| ≤ (1+L)/2 and (4|I|/L)^{n−1} ≤ (2(1+L)/L)^{n−1}. Tijdeman: for x ∈ [β, β+δ] ⊂ (−∞, α] the function e^{|A|t}y(x+t) has exponents with real parts ≥ 0, b = α+δ−x ≤ α−β+δ, so |y(x)|² ≤ δ^{−1}(4b/δ)^{2(n−1)}e^{2|A|b}∫_α^{α+δ}|y|²; integrate over x. Radiators: the mean over the sphere is ½∫_{−1}^1|p|²du, and (1.7) with J = [−1,1], x = 1 gives n².

## 6. Optional improvements (not required)

1. **Remark 3.1 holds for every h ∈ L²(0,∞).** Let w be the n-fold integral of h with w(0) = … = w^{(n−1)}(0) = 0. Then ĥ(z) = (−iz)^n∫_0^∞w(t)e^{izt}dt on ℂ_+, and Lemma 2.1 with W(z) = e^{itz} gives 𝔼[m_θ(s)^ne^{itm_θ(s)}] = ω(s)e(t)e^{ist}. Hence Sh = ∏_j(d/dt + iλ_j)(e w) for all h. This contains the formula of the remark, because ∏_j(d/dt + iλ_j) annihilates e(t)t^{n−1} on (0,∞), and it shows the causality of S without the Hardy space.
2. **Introduction, after (1.11):** say already here that A_n for a fixed n ≥ 4 is not known (Section 7). A reader who sees only the introduction may think that the constant is known for every n.
3. **(1.16) for an interior point x** is not sharp for n ≥ 2 (in Section 6.3 (a) the two extremal polynomials cannot be glued). For the supremum norm the problem at a fixed point was treated by B. Eichinger and P. Yuditskii, *Pointwise Remez inequality*, Constr. Approx. 54 (2021), no. 3, 529–554.
4. **Section 7:** if (1.16) holds for all n and all measurable sets, then sup_I|p| ≤ n((1+√x)/(1−√x))^{n−1}sup_{I∖X}|p| for |X| = x|I|; this would answer Nazarov's question on small exceptional sets (sheet N234). It is a good reason for the interest in (1.16).
5. **An equivalent form of (1.6) for a = 0:** for real λ_j and G_T = (∫_0^Te^{i(λ_j−λ_k)t}dt)_{j,k} the quotient det G_T / T^{n²} is nonincreasing in T, since (log det G_T)′ is the extremal value in (1.6) and is at most n²/T.
6. **Theorem 1.5 for m = −1, N = n** is trivial (κ° = 1, and 1 is the best constant for every choice of distinct z_j ≠ 0). One clause would avoid the impression that this case has content.

## 7. Programs used for this report (own programs, not saved in the exchange folder)

Gram matrices with 50 to 400 digits for (1.6), (1.7), (1.9) (random lists, clustered lists, two controls: Im λ > 0 and an interior point, both violate the inequality as Remark 3.3 says); quadrature over the simplex for Lemma 2.1 and Remark 3.1 (n = 3); power series for S on (0,1), n ≤ 6, 72 random p, double frequencies included: the components of q of degree ≥ n vanish up to 4·10^{−31}, q(0) = p(0), and ∫_a^b|q|² ≤ ∫_a^b|p|² for 42 values of a; exact rational arithmetic for (5.3), (5.4); Gram matrices for Theorem 1.5 (|z_j| up to 30); sublevel sets for Theorem 1.6 (b) and Corollary 1.7; Tijdeman's inequality with 4 and 2(n−1), 150 cases; polynomial coefficients for P1. Test build of main.tex: 16 pages, no warnings, text identical with the PDF; a second test build with P1–P5 and C1–C3 inserted also has 16 pages and no warnings; no undefined references; first page, pdfauthor and acknowledgment as prescribed; no other names of companies or products, no e-mail address.
