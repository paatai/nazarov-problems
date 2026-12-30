Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. Two minor issues in the paper (both are statements about the literature: lines 52/56 and 204), four cosmetic ones. In the text blocks for the sheet: four minor and three cosmetic corrections. All theorems, proofs and constants of the paper are correct as printed.
Read: main.tex, md5 905a66a8ae7c6b4348cc6f812db4b0cf (723 lines), and main.pdf, md5 f4711667c557fe9a1d5f93616435dcc8 (16 pages), completely.
Paper auditor 2. Started 29 December 2026, 17:57 PT; this version 29 December 2026, 18:32 PT. The report of the other auditor was not read.

# Audit of "The exact L² form of Turán's lemma and the constant 4" (N129)

## 1. Table of statements

| statement | verdict | how checked (besides reading and own derivation) |
|---|---|---|
| (1.3) and the bound T_{n−1}(2r−1) ≤ ½(4r)^{n−1} | VALID | leading coefficient 2^{2n−3} recomputed |
| Section 1.1, credit for (1.2) | VALID WITH FIX | issue 1 |
| (1.4), (1.5), κ_n(0,b) = n²/b | VALID | |
| Theorem 1.1: inequality, equality, distinct real frequencies | VALID | ball arithmetic, 6000 lists with n ≤ 7 (real, lower half-plane, mixed, clusters): sup ratio < 1 for n ≥ 2 |
| (1.7) and the case J = [−1,1] | VALID | |
| Theorem 1.2 and the sentence after it | VALID | own formula for q for every n (Section 3.2 below), 120 random p with n ≤ 6: every tail of q is at most the tail of p |
| Theorem 1.3, (1.9), (1.10) | VALID | 4000 random cases with complex λ_j and x left of J, right of J, inside J, at an end |
| (1.11) | VALID | |
| Corollary 1.4 (a), (b), (c) | VALID | |
| Theorem 1.5 (m ≥ −1, N ≥ n, |z_j| ≥ 1) | VALID | 5000 random cases, n ≤ 5: ratio ≤ 1 |
| Theorem 1.6 (a), (b), (c), (d) | VALID | random p, worst E = sublevel set of |p| |
| Corollary 1.7 | VALID | the same, grids up to 2·10⁵ points |
| Section 1.6: arcs (4/L, 2(1+L)/L), (1.17), equality in Zhang's problem, radiators | VALID | |
| Section 1.6: estimate of Tijdeman's type | VALID, credit missing | issue 2; eigenvalue test, 700 cases |
| Section 1.7 and the quotations from [P] | VALID | compared with paper/turan-constant, Sections 1, 8, Appendix A |
| Lemma 2.1 | VALID | cubature, n = 2, 3, 4, four functions W: 10⁻¹⁰ |
| Lemma 2.2 (i), (ii); Lemma 2.3; Proposition 2.4 | VALID | (ii) also numerically for n ≤ 4 |
| Remarks 3.1, 3.2, 3.3 | VALID | 3.1 derived for all n, tested for n = 2 |
| (4.1)–(4.5) | VALID | |
| (5.1), (5.2), Remarks 5.1–5.4 | VALID | (5.3), (5.4) in exact rational arithmetic, n ≤ 5, −1 ≤ m ≤ 5, n ≤ N ≤ n+5; factor π²/4 recomputed |
| Lemma 6.1, Lemma 6.2, (6.1)–(6.5), Remark 6.3 | VALID | second differences of f, 2·10⁵ cases of subadditivity |
| Section 7 | VALID | |

## 2. Issues in the paper

**Issue 1 (minor, fact and credit). Section 1.1, lines 52 and 56.** "Nazarov [N1, N2] proved that there is an absolute constant A such that (1.2)". In [N1] inequality (1.2) (there (∗)) is neither proved nor announced for complex frequencies: the note announces the case of real frequencies and, for complex ones, two weaker inequalities; (∗) is the goal ("The main obstacle for the proof of the best possible inequality …", "For the proof of (∗) it is sufficient to answer the following question in the affirmative"). The proof is in [N2]. The English translation has the footnote (p. 196) "Inequality (∗) is proved now!". As printed, the text also contradicts the quotation that follows it. The quotation itself is verbatim (I read pp. 195–196 of the translation).

Line 52, new:
```latex
with $A=4e$. Nazarov \cite{N2} proved that there is an absolute constant $A$ such that
```
Line 56, second sentence, new:
```latex
The note \cite{N1} is an announcement of \cite{N2} and contains \eqref{eq:nazarov} for real frequencies. For complex frequencies \eqref{eq:nazarov} was not yet proved at that time (a footnote in the English translation says that it is proved now), and the note introduces it with the words (p.~196 of the English translation; p.~119 of the Russian original):
```

**Issue 2 (minor, credit). Section 1.6, "The L² norm on both sides", line 204 (last sentence).** The exponent 2(n−1) is presented as an improvement of this paper. It is known. NOTE at the end of [Ti] (p. 362): "Mr. A. A. Balkema proved that the factor (δ/(2e(α−β+δ)))^{np} … can be replaced by the factor e^{−p}(δ/(2e(α−β+δ)))^{(n−1)p} and that this new exponent (n−1)p is best possible." New here are the base 4 and the absence of an additional factor. New last sentence:
```latex
By a note at the end of \cite{Ti} (p.~362), A.~A.~Balkema proved for disjoint intervals an estimate with the exponent $2(n-1)$ in place of $2n$ and with an additional constant factor, and this exponent is best possible. From Theorem~\ref{thm:main} we obtain for disjoint intervals, as in Section~\ref{ss:proofturan}, the estimate with the exponent $2(n-1)$, with $4$ in place of $2e$ and without an additional factor.
```

**Issue 3 (cosmetic). Section 1.2, line 75.** "Our main result says that this number is also the constant": "this number" refers to n²/b, the last number mentioned. New: `Our main result says that $\kappa_n(a,b)$ is also the constant for exponential sums.`

**Issue 4 (cosmetic). Theorem 1.6(c), line 171.** The proof uses the assumption on other intervals [0,T′] than the given one (by scaling this is no loss). New beginning: `Let $n$ be given. If \eqref{eq:X} is true, for all $T>0$ and all $E$, for all sums $p$ with $n$ terms and real frequencies in the case in which …`

**Issue 5 (cosmetic). Proof of Theorem 1.6(c), line 607.** (1.16) assumes |E| > 0, but δ′ = 0 can occur. After "δ′ is the measure of this part" insert `(if $\delta'=0$, there is nothing to prove)`.

**Issue 6 (cosmetic). Section 1.6, line 196.** Denisov's sentence ends "… with Fisher–Hartwig singularities [5]." The reference is omitted inside the quotation marks without a sign. New: `singularities~[5].''`

## 3. Main steps, derived by me

**3.1. Consequences.** For x ∈ I outside the interior of J the function e^{Bt}p(x+σt) has frequencies σλ_j − iB with Im ≤ 0; b ≤ |I| gives (b+a)/(b−a) = 2b/|J| − 1 ≤ 2r − 1 and the factor e^{2B|I|}. Inside J the two halves with κ_n(0,ℓ) = n²/ℓ add up to (4.4), and n² ≤ Σ(2k+1)P_k(2r−1)². Constants: c_0 = 1, c_1 = ¾, c_{k+1}/c_k = (2k+1)(2k+3)/(2k+2)², Σ_{i≥1}16^{−i} = 1/15, ¾ + 1/15 = 49/60. Lower bound: T_{n−1}(2r−1)r^{−(n−1)} → 2^{2n−3}. For n = 1 all statements are trivial or not claimed ((1.10), (1.11) need n ≥ 2). For n = 2, 3 the lower bound is attained (2 and 2√2). (c): 1 + 2a = cosh η gives sinh(η/2) = √a; the sentence "2 is best possible" follows by n → ∞ for fixed a and then a → 0.

**3.2. Main theorem.** Lemma 2.1 by comparing coefficients of (V−x)^{−n} and (1−xZ)^{−n}; Lemma 2.2(ii) by the contour integral of −1/(m_θ−t); (2.7) is used only on ℂ₊ and defines G elsewhere, so there is no circular argument. Independent confirmation of Theorem 1.2: for every h ∈ L²(0,b) (no moment condition) Sh = Π_j(d/dt+iλ_j)(e·Iⁿh) on (0,∞), Iⁿ the n-fold integral from 0. Integration by parts in (3.1) then gives q(x) = Σ_{l<n}c_l(b−x)^{n−1−l}/(n−1−l)! with c_l computed from p(b), p′(b), …; so q is a polynomial of degree ≤ n−1, and q(b) = e(b)p(b) for every n. Equality: the periods λ_j − λ_k are excluded both for real and for nonreal differences; the last step excludes Im λ < 0. Correct also for n = 1 and a = 0.

**3.3. Power sums.** Steps 1–4 checked for m = −1 and for N = n (then V = 0 or V constant for m = −1, 0). |z_j| > 1 is allowed because (5.2) is an identity between polynomials.

**3.4. Measurable sets.** f′(d) = q_d(1−d)² by the two one-sided difference quotients; the symmetrized bracket is ≤ ℓ_k(P_j−P_k) for j ≤ k. Lemma 6.2 needs only that ψ is 1-Lipschitz and ψ(τ) ≥ τ. In (b): |p_1(2z)| = 1 forces T < 2z ≤ π/y. In (c) and in Corollary 1.7 the number z depends only on p_i, so the limit T′ → T_i is harmless.

**3.5. Tijdeman's inequality.** For x ≤ α: |y(x)|² ≤ δ^{−1}(49/60)(4(α−x+δ)/δ)^{2(n−1)}e^{2|A|(α−x+δ)}∫_α^{α+δ}|y|² (n ≥ 2); integrate over [β, β+δ].

No statement could be refuted. Programs: own, not taken from the target folder.

## 4. Literature

**Compared with the source (statement and hypotheses agree, quotations verbatim unless an issue is named above):** Nazarov 1996 = translation of 1992 (pp. 195–196); Halász 1983 (pp. 259–260); Makai 1958, Dancs 1958, Makai 1959, de Bruijn 1960, Tijdeman 1970 (digitized volumes 9, 10, 11, 21 of Acta Math. Acad. Sci. Hungar.); Lorch–Russell 1988 (Corollary 2.1: exponent 2√(3λ_k)·log 2 = 3.28 for k_0 = 2, which covers 0 < a ≤ 1; "close to 3.3" is right); Denisov 2016 ((7), (8), Lemmas 3.1, 3.2, the two sentences quoted); Erdélyi arXiv v1 ((1.2), (1.5), sentence after (1.7), Theorem 4.1, Lemma 12.9) and the Russian journal text ("Наша гипотеза состоит в том, что …", so "conjecture" is right); Erdélyi 2007 (Lemma 3.4); Zhang v2 (Theorem 1.1, Section 1.2.4, (18)); Chen–Price (Remark 8.6); Erdélyi–Musco–Musco (Lemma 9); Friedland; Protasov (Conjecture 1); Elliott–Jury (arXiv); Carlson 1963 ((2.8)); Montgomery 2001 (p. 282); Dobrowolski 2017 and Lawton 1983 (Theorems 1.1 and 1); Ma 1965 (p. 1249); Kós 2008 (pp. 219–220); Boole 1857 (Articles 31–33; Art. 33, (2), is the theorem used in Remark 3.2). Abstract only: Parsons 1987, Gorbachev–Tikhonov 2026. Totik–Varjú 2007 through two later papers of Totik.
**Not opened:** Nazarov 1993 (316 and the case of complex exponents only through reviews), Letac 1977, Smith 1978, Littlewood 1925, Remez 1936, Turán 1953; formulas from Szegő, Section 2.8 were recomputed.

**Is the main result known?** Searches of 29 December 2026: exact L² extrapolation and Nikolskii constants for exponential sums, leverage scores of sparse Fourier sums, Erdélyi's and Denisov's question, Turán's lemma with constant 4, L² minimal polynomials with prescribed zeros on the circle, minimal energy control, noise gain of linear predictors, directivity of n radiators. Also read: Balkema–Tijdeman 1973 (Acta 24, 115–133; only N = n). I found no earlier proof of Theorem 1.1 for real frequencies or complex exponents, of Theorem 1.5 for N > n, or of an absolute constant below 2e for all n. The restriction of the novelty claims (real exponents; N = n; polynomials on measurable sets) is right.

**Introduction and abstract.** Apart from issues 1–3 every sentence follows from the theorems. The question of the source is quoted verbatim and answered in the case that its author names (two intervals); the open part (measurable sets, n ≥ 3) is stated as open in the introduction and in Section 7.

**Formal points.** First page and pdfauthor correct; acknowledgments sentence as required; no names of companies or products elsewhere; no e-mail addresses; three runs of pdflatex: 16 pages, no warnings, no undefined references. With the texts of issues 1–3 inserted: 16 pages, one overfull vbox of 1.6 pt.

## 5. Text blocks for the sheet (INTEGRATION.md, (a)–(c)) and AUDIT.md

Blocks 1, 3, 4, 6, the line (b), `our_status` and the bibliography are correct and agree with the paper. A scratch copy of the sheet with Blocks 1–4 and 6 compiles: 7 pages, no undefined citation, no overfull box; the yaml blocks parse. Corrections:

**S1 (minor). (a), `short_title`.** "it is 4 for two intervals, for every n" is false if read literally: for a fixed n the best constant is A_n < 4 (A_2 = 2). New:
```yaml
  short_title: 'Sharp constant in Turán''s lemma for exponential sums: for two intervals the best absolute constant is 4 (all n, all complex frequencies); open for measurable sets'
```

**S2 (minor). Block 5, no. 5.** The same mistake ("the constant for two intervals is $4$, for every $n$"). New: `With the results of this project $(*)$ holds for two intervals with $A=4$ for every $n$, and $4$ is the best absolute constant.`

**S3 (minor). Block 2, "Proof in brief", first sentence.** The reduction to a point outside J does not cover the points inside J. Insert after "for polynomials of degree $n-1$.": `(A point inside $J$ divides $J$ into two intervals; one adds the two inequalities with $a=0$.)`

**S4 (minor). Block 2, (ii), and the label of Erdélyi in `status_refs`.** The source is more careful about complex exponents ("for all f ∈ T_n or perhaps for all f ∈ E_n^+ at least with …"). New in Block 2:
```latex
Erd\'elyi conjectured it for these sums, ``or perhaps'' for all $f=\sum_ja_je^{\lambda_jt}$ with $\operatorname{Re}\lambda_j\ge0$, ``at least with $n$ replaced by $(1+\varepsilon_n)n$''.
```
Label: "… for sums of n exponentials with real frequencies, or perhaps for all exponents in the right half-plane; proved in this project (for all of them)".

**S5 (cosmetic). Block 2, headline.** New: `\item \emph{Two intervals: $(*)$ holds with $A=4$ for every $n$, and $4$ is the best absolute constant} (Theorem~E; …`

**S6 (cosmetic). Block 2.** "there is equality for polynomials of degree $n-1$" → `there is equality for suitable polynomials of degree $n-1$`.

**S7 (cosmetic). Block 2, (i).** f is not defined in this item, and λ_j has another meaning there. New: `for $f(x)=\sum_{j=1}^nb_je^{\lambda_jx}$ with $\operatorname{Re}\lambda_j\ge0$ and every $a>0$ we get …`

AUDIT.md: correct; in the list "Text of the paper that the two checkers did not read", item 5, add that the exponent 2(n − 1) in Tijdeman's inequality is due to Balkema (issue 2). INTEGRATION.md (e), no. 5 (N234): the rate (1+√x)/(1−√x) is correct.

## 6. Optional improvements

1. (1.10) holds with c = (3/4)^{1/2}, and this is what the L² inequality gives for n = 2: the zeros of P_k(2x−1) are symmetric about ½, so P_k(2r−1) ≤ C(2k,k)(r−½)^k; with Y = 16(r−½)² one gets 1 + ¾Σ_{k=1}^{n−1}Y^k ≤ ¾(16r²)^{n−1} by induction on n ≥ 2, because 16r² ≥ Y + 1.
2. Issue 2: the estimate is true for all α ≥ β (if the intervals overlap, divide [β, β+δ] at α; the two parts give at most (49/60)s + (16(1+s)²)^{−1} < 1 times the right side, s = (α−β)/δ < 1, n ≥ 2). Tested numerically.
3. Section 1.7: (1.12) also answers the question without a number after Question 8.1 of [P] (growth rate for a fixed ratio).
4. Remark 3.1: the formula for Sh with Iⁿh in place of w holds for every h ∈ L²(0,b), and q(b) = e(b)p(b) for every n.
5. "Arrays of radiators": some papers on antennas quote Parsons for arrays with arbitrary distances (e.g. Liberal, Ederra, Gonzalo, Ziolkowski, IEEE Trans. Antennas Propag. 2015, on "any 3D array"); his theorem, by its abstract, is about vanishing distances. Half a sentence would prevent a misunderstanding.
6. Remark 3.2: "the n intervals between them" includes two half-lines; better "the n intervals into which they divide the line".
