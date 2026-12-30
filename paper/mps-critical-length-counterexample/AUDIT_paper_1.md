Curated by Paata Ivanisvili

# Paper audit 1 — N138, "The McGehee–Pigno–Smith inequality for real frequencies fails at the critical length"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 1 (no theorem is wrong; a question that the paper, the sheet and a pointer call open is answered by the paper's own proof). Minor: 4. Cosmetic: 5.

- main.tex read: md5 b478be5ad78bf0424b4457f4b9b4b961; main.pdf 35949fb6dc2034420c6ba2aa511bcb9b (rebuilt from main.tex: same text, 9 pages, no warnings).
- Sheet problem.tex read: md5 8429ae705ba3a59d7693b222c8c17564.
- Time: 29 December 2026, 18:14–18:57 PT. The report of the other auditor was not read.

**Main answer.** Lemmas 2.1, 2.2, 3.1 and Theorems 1.1, 1.2(a), (b), (c), 1.3 are true and are completely proved AS PRINTED, with the printed constants and ranges. The shorter proof (h = u + v, exponent 1/4), so far read only by its author, has no gap. Every line was derived again.

## 1. Table of statements

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1 | VALID | proof complete as printed |
| Remarks after it (γT > 1; integers with gaps ≥ q on an arc of length 1/q) | VALID | |
| Theorem 1.2(a), (b), (c); c(Δ) → 0 | VALID | proof complete as printed; ranges N ≥ 3, m ≥ 2, Δ ≤ 21/20 are right |
| Lower bounds after Theorem 1.2 | VALID | agree with (1.3), [Iv, Cor. E], [Iv2, Cor. 1.2] |
| Theorem 1.3 | VALID | proof complete as printed |
| Text after Theorem 1.3 | VALID WITH FIX | "upper density", issue 2 |
| Section 1.3 (informal) | VALID WITH FIX | the L² claim for h is false, issue 3 |
| Section 1.4 | VALID WITH FIX | one sentence, issue 6 |
| Lemma 2.1(a), (b), (c) | VALID | also for n = 1 |
| Lemma 2.2(a), (b), (2.2), (2.3) | VALID | |
| Lemma 3.1(a), (b), (c), (3.3), (3.4) | VALID | |
| Section 3.5 (sketch) | VALID as a sketch | every sentence is supported by the blind reconstruction |
| Section 4, (1)–(8) | VALID | all theorems of [Iv], [Iv2] quoted correctly |
| Section 4, answers to Questions 9.1, 9.4(b), 9.5 of [Iv] | VALID, but 9.4(b) incomplete | issue 1 |
| Section 5, bounds after Question 5.1 | VALID | |
| Section 5, "every exponent less than 1/3" | VALID | derived: the power 2p of the kernel and s = 1/(2p−1) give 1/(3+s) |
| Questions 5.1, 5.2, 5.3(a), 5.5 | I see no quick answer | |
| Question 5.3(b), 1 < G < 2 | NOT OPEN | the answer is no for every G > 1, issue 1 |
| Text after Question 5.4 | VALID WITH FIX | issue 2 |
| Sheet: Main Theorem, proof, rates, one sequence, second example, items A–F, (B), (G), (i)–(vi) | VALID | two sentences depend on issue 1 (issue 5) |
| short_proof_integrator.md | VALID | also its other proof of the one-sequence statement |
| Pointer patches | apply and compile | one sentence to change, issue 4 |

## 2. Derivation record (constants recomputed)

- **Lemma 2.1.** |D_n(y)| ≤ μ(2y) on (0, ½]; ∫μ = 4/3, ∫sμ = 1/n; factor π/2 in (b); 1/(3n³(2η)³) = 1/(24(nη)³) in (c).
- **(2.2).** e(−½(iP+l)) = (−1)^{i(L+1)+l} e(½ib), and this is (−1)^{i+l} e(½ib) because L is even. For odd L the formula fails (tested).
- **u.** (π²/4)(6/5)(4/3)n = 3.948n < 4n; L+1 ≤ (6/5)P holds exactly for L ≥ 2 when b = ½.
- **v, τ ≤ 1/(2P).** b/2 ≤ y ≤ b/2+½ ≤ 1−b/2 holds iff b ≤ ½. So the peak y = 0 is not met; bound 1/(24(nb/2)³) = 1/(3(nb)³).
- **v, τ ≥ 1/(2P).** πLτ = πy − B with 0 ≤ B ≤ πb/2+πτ. Division by sin πτ ≥ 2τ turns πτ into π/2, the level of the truncation. So (2.3) holds on all of [1/(2P), ½]. The right end of U_{L/2} is (L+1)/(2P) ≥ ½. The sum over m is ≤ 1+½log L ≤ 2log L iff L ≥ e^{2/3} = 1.95. Doubling gives 8π/3 = 8.38 < 9 and 2/3 < 9.
- **Lemma 3.1.** Ranks ≤ Σ4n_iL_i ≤ 8n_kL_k; moduli of block k add up to L_k; 9(3/2+1/4) = 15.75 ≤ 16; 8·2 = 16, 8·16 = 128. The mean over the signs is pointwise in t, so it does not matter that the u_k are not trigonometric polynomials.
- **Theorem 1.2.** 64√2+64 = 154.5 ≤ 160. (a) ≤ 2^{C₁K} frequencies, zero coefficients on top, κ_N ≤ 1. (b) Σ8k/α² ≤ 128K²(log K)^{1/2}. (c) K ≥ 3 since 2^{−4} > 1/20; 1/S ≤ 256(log K)^{−1/2}.
- **Theorem 1.3.** N_{ν−1}+j ≤ (N_{ν−1}+1)j; f_ν has weight 1 and integral ≤ 2^{−ν}.

## 2b. The ten points of STATUS.md

1. |E″| ≤ (|sin πy|+πb/2)/(2τ) holds on all of [1/(2P), ½] (even on (0, ½]), and U_1, …, U_{L/2} cover this interval. Right.
2. b/2 ≤ y ≤ 1−b/2 on 0 ≤ τ ≤ 1/(2P). Right; it is equivalent to b ≤ ½.
3. (2.2) needs exactly L even and P+b = L+1. Right.
4. Ranks ≤ 8n_kL_k. Right (n_k is non-decreasing, Σ_{i≤k}2^i < 2·2^k; inside a block the bound counts all its elements).
5. Mean over the signs. Right, it is pointwise in t.
6. From K to N, m and Δ. Right. Added zero coefficients give the monotonicity of κ_N; the small ranges are covered by κ ≤ 1 and by log log 3 > 0, log 2 > 0; for Δ ≤ 21/20 one has K ≥ 3 and log log 20 > 1.
7. Factor N_{ν−1}+1. Right.
8. Section 3.5. Every sentence is supported (Lemmas 1, 3, 4, 5, 6, Theorems A, B of the reconstruction). The Gamma integral and its modulus were recomputed: |Γ(1−σ−iβ)|·e^{−πβ/2} ≤ Cβ^{1/2}e^{−πβ}. The remark on the frequencies n+(β/π)log n is right, too (stationary point y = β(1−2u)/(2πu), size ≈ β^{1/2}/(u log(1/u))).
9. Section 4. All quotations are right. c(q, 0, ½) → 0 and c(2, γ) → 0 are right, because the classes grow with q and with 1/γ.
10. Section 5. Question 5.3(b) is not open (issue 1). For the first case of Question 5.2 see Section 5, item 3, of this report.

## 3. Numerical tests (own code; evidence only)

| Test | Result |
|---|---|
| Lemma 2.1, n ≤ 100, 84 values of η | largest left/right: (a) 0.75, 0.75; (b) 0.41; (c) 0.32 |
| (2.2), complex values, 60 random (L, n, b), direct sum over the frequencies | error < 1e−10; false for odd L, as it must be |
| (2.3) pointwise on [1/(2P), ½] | always satisfied |
| Lemma 2.2(b), L ≤ 16384, n ≤ 100, 0.002 ≤ b ≤ ½ | ∫\|u\|²/(4n) ≤ 0.395; ∫\|v\|/bound ≤ 0.055 |
| b = α/k, n = ⌈k/α²⌉, L = 2^k, k ≤ 22 | ∫\|v_k\|/α converges like 1/k: 0.299, 0.326, 0.336 for k = 16, 20, 22 (α = ½), extrapolated limit about 0.44, bound 16; for fixed b = ½ and n = 16 the integral of \|v\| grows by 0.21 per doubling of L |
| Whole construction, exact rational lists, all signs, direct sums (N ≤ 1478); product formula up to N = 3,096,614 | gaps, ranks, W ≥ M/8 (true W/M = 0.38–0.60) and ∫\|f\| ≤ 2M^{1/2}+16αM hold with large margins |

The quotient itself is 1.1–1.6 for these parameters and still grows slowly. This is no objection: M < 1 here, and the gain M^{1/2} against M starts only for M ≫ 1, that is, for log K ≫ α^{−2}. The smallness rests on the proof.

## 4. Issues

### Issue 1 — MAJOR (completeness). Question 5.3(b) is not open: the answer is NO for every G > 1

**Places.** main.tex line 298 ("For every G ≥ 2 …"), lines 320–327 (Question 5.3(b) and the text after it); sheet lines 222 and 228; pointer_mps-inequality.diff line 27; AUDIT.md line 79 ("sets with all gaps ≤ G < 2"); INTEGRATION.md line 113.

**What is wrong.** Let r ≥ 1 be an integer. Take the period P = L+r−b in place of L+1−b, and put r−1 more frequencies with the coefficient 0 into every gap r+1−b between two runs. Then all gaps are 1 or 1+(1−b)/r, so they lie in [1, 1+1/r). The proof of Lemma 2.2 works word for word if E is cut at rπ/2: P+b = L+r is an integer, Lτ = y−b/2−(r−b)τ, so πτ in (2.3) becomes rπτ, and the bound for |E″| does not change. Zero coefficients are allowed in (1.1), and the paper uses them itself in the proof of Theorem 1.2(a); very small ones do as well.

Checked: by hand, line by line; ∫|u|² ≤ 4r²n and ∫|v| ≤ 9[(b+1/n)log(L+r)+(nb)^{−3}] for r = 1, 2, 3, 4, 6, 10 (largest quotients 0.395 and 0.055); ∫|v_k|/α behaves for r = 2, 3, 5 as for r = 1 (r = 3: 0.303 at k = 22); exact rational lists for r = 2, 3, 4 with gaps in [1, 1+1/r). No positive theorem of [Iv], [Iv2] is contradicted. The text below was compiled in a private copy of the paper (10 pages, no warnings).

**(1a)** Preamble, after line 9: `\newtheorem{proposition}[theorem]{Proposition}`

**(1b)** New subsection before line 263 (`\subsection{A second example}`):

```latex
\subsection{Gaps close to one}\label{ss:gaps}
The gaps between the runs of the example are close to $2$. This is not essential.

\begin{proposition}\label{prop:gaps}
Let $\delta>0$.
\begin{enumerate}
\item[(a)] In Theorem~\ref{thm:main} the frequencies can be chosen such that $1\le\lambda_{j+1}-\lambda_j\le1+\delta$ for $1\le j<N$.
\item[(b)] In Theorem~\ref{thm:one} the frequencies can be chosen such that $\lambda_{j+1}-\lambda_j\to1$ as $j\to\infty$.
\end{enumerate}
\end{proposition}

\begin{proof}
(a) Let $r\ge\frac1\delta$ be an integer. In \eqref{eq:h} we take $P=L+r-b$ in place of $L+1-b$, and the signs $(-1)^{ir+l}$ in place of $(-1)^{i+l}$. Since $\frac12(iP+l)=\frac12\bigl(i(L+r)+l\bigr)-\frac12ib$ and $L$ is even, \eqref{eq:product} remains true with $y=P\tau+\frac b2$ and the same $E$. We cut $E$ at $\frac{r\pi}2$ in place of $\frac\pi2$. Now $P(1-\tau)+\frac b2=(L+r)-y$ and $L\tau=y-\frac b2-(r-b)\tau$. So in \eqref{eq:sine} the term $\pi\tau$ is replaced by $r\pi\tau$, and the bound for $|E''|$ does not change. The intervals $U_m$ with $m\le\frac12(L+r)$ cover $[\frac1{2P},\frac12]$. The rest of the proof of Lemma~\ref{lem:block}(b), with $L+r$ in place of $L+1$, gives $h=u+v$ with
\[
\int_I|u|^2\dd\le4r^2n,\qquad\int_I|v|\dd\le9\Bigl[\Bigl(b+\frac1n\Bigr)\log(L+r)+\frac1{(nb)^3}\Bigr].
\]
The gaps between the runs of $L$ consecutive frequencies are now equal to $r+1-b$. We divide each of them into $r$ equal parts by $r-1$ additional frequencies, which get the coefficient $0$. After this all gaps of the block are equal to $1$ or to $1+\frac{1-b}r$, and they lie in $[1,1+\delta)$.

Let $f$ be the sum \eqref{eq:f} formed with these blocks, with $P_k=L_k+r-b_k$, and only for $k_0\le k\le K$, where $2^{k_0}\ge r$. The $k$-th block has at most $4n_k(L_k+r-1)\le8n_kL_k$ elements, the additional ones included, and $\log(L_k+r)\le\log2^{k+1}\le2k$. With $M=\sum_{k=k_0}^K\frac1{n_k}$ we get as in the proof of Lemma~\ref{lem:sum}, for suitable signs,
\[
\sum_j\frac{|a_j|}j\ge\frac M{16},\qquad\int_I|f|\dd\le2r\,M^{1/2}+32\,\alpha M .
\]
So the quotient of the two sides of \eqref{eq:mps} is at most $32\,r\,M^{-1/2}+512\,\alpha$. We choose first $\alpha$ and then $K$, as in the proof of Theorem~\ref{thm:main}.

(b) In the proof of Theorem~\ref{thm:one} we choose the sum $g$ by part (a) with $\delta=\frac1\nu$.
\end{proof}

So \eqref{eq:mps} fails for sequences whose gaps are as close to $1$ as we like, although it is true if all gaps are equal to $1$.
```

**(1c)** Line 69, first sentence. Replace "So the answer to Nazarov's question is negative, also for real coefficients and for frequencies with bounded gaps." by

```latex
So the answer to Nazarov's question is negative, also for real coefficients. The gaps can even be required to lie in $[1,1+\delta]$ with an arbitrary fixed $\delta>0$ (Proposition~\ref{prop:gaps}); if all gaps are equal to $1$, then \eqref{eq:mps} is true.
```

**(1d)** Line 298. Replace "not even for frequencies with gaps less than $2$." by `not even if all gaps lie in $[1,1+\delta]$ with an arbitrarily small $\delta>0$, by Proposition~\ref{prop:gaps}.` and the sentence "For every $G\ge2$ … this is Question~9.4(b) for $G\ge2$." by

```latex
For every $G>1$ there is no positive constant in \eqref{eq:mps} for all $1$-separated sequences with $\lambda_{j+1}-\lambda_j\le G$, by Proposition~\ref{prop:gaps}; this is Question~9.4(b).
```

**(1e)** Lines 320–327. Replace Question 5.3 and the text after it by

```latex
\begin{question}[residues in an arc]\label{q:arc}
Let $\frac12\le\eta<1$ and $Q\ge1$. Is there a constant $c(\eta,Q)>0$ such that \eqref{eq:mps} holds for all $1$-separated sequences with $\lambda_j-\lambda_1\le Qj$ whose residues modulo $1$ lie in an arc of length $\eta$?
\end{question}

For $\eta<\frac12$ the answer is yes \cite[Theorem~1.11]{Iv2}. Without a condition on the residues it is no, even if all gaps are close to $1$, by Proposition~\ref{prop:gaps}. The residues of a finite set lie in an arc of length less than $1$. So a positive answer for all $\eta<1$ would also give a positive answer to Question~\ref{q:cosets}.
```

**(1f)** Abstract, line 35 (recommended), before "With $N$ frequencies": `The gaps can even be required to lie in $[1,1+\delta]$ with any fixed $\delta>0$.` (1,197 characters in all.)

**(1g)** AUDIT.md line 79: delete "and sets with all gaps ≤ G < 2"; add the proposition to the table of new statements (it needs one more reader). In INTEGRATION.md line 113 use the text of issue 4.

### Issue 2 — MINOR. "Upper density" is not defined, and with the usual meaning the statement is false

**Places.** main.tex line 90 (last sentence) and line 333. [Iv2, Corollary 1.3] uses the upper UNIFORM density. For the ordinary upper density the statement contradicts the paper: in the proof of Theorem 1.3 place the sums f_ν very far from each other; the ranks do not change, the sequence has density 0, and the inequality still fails with every constant.

Line 90, replace the last sentence by

```latex
On $I$ there is one for every separated sequence whose upper uniform density $\lim_{r\to\infty}\sup_{x\in\R}\frac1r\#\{j:x\le\lambda_j\le x+r\}$ is less than $1$ \cite[Corollary~1.3]{Iv2}. For the ordinary upper density this is false: in the proof of Theorem~\ref{thm:one} the sums $f_\nu$ can be placed so far from each other that the sequence has the density $0$.
```

Line 333: replace "the upper density of the sequence" by `the upper uniform density of the sequence`.

### Issue 3 — MINOR. Section 1.3, line 93: "∫_I|h|² ≲ n" is false for h

The bound holds for u, not for h. Near the end points v has a large L² norm: for α = ½ the parts 0 ≤ τ ≤ 1/(2P) and 1−1/(2P) ≤ τ ≤ 1 alone give ∫_I|h_k|² ≥ 2.9n_k, 1.1·10⁴n_k, 3·10⁶n_k for k = 20, 32, 40. No proof uses the sentence, but it hides the reason for the decomposition. Replace "What remains is a function $h$ on $I$ that is spread evenly, with …" by

```latex
What remains on $I$ is a function $h$ which, up to a part with a small integral, is spread evenly, with $\int_I|h|\lesssim1$ and $\int_I|h|^2\lesssim n$, although $h$ is a sum of about $nL$ exponentials with coefficients of order $1$. (The small part, called $v$ in Lemma~\ref{lem:block}, can have a large $L^2$ norm.)
```

### Issue 4 — MINOR. pointer_mps-inequality.diff, line 27 (also INTEGRATION.md, Section 4, item 3)

"… Question 9.4(b) for 1 < G < 2 remain open" is wrong by issue 1. And [Iv] names two open cases of Question 9.4(a), not only θ = ½ (also arbitrary θ without a bound for (λ_j−λ_1)/j). Replace the last two sentences of the new paragraph by

```latex
So the answer is no to the first part of Question~\ref{q:runs}, to Question~\ref{q:interleaved}(b) for every $G>1$, and to Question~9.5. The second part of Question~\ref{q:runs} and the two open cases of Question~\ref{q:interleaved}(a) that are named below remain open.
```

### Issue 5 — MINOR. Sheet, lines 147, 222, 228 (consequence of issue 1; compiled, still 11 pages)

After the paragraph "One sequence" (line 147) add

```latex
\smallskip
\noindent\emph{Gaps close to one.} In the Main Theorem one can even require that all gaps lie in $[1,1+\delta]$, for any fixed $\delta>0$. Let $r\ge\frac1\delta$ be an integer. We replace $P=L+1-b$ by $P=L+r-b$, the signs $(-1)^{i+l}$ by $(-1)^{ir+l}$, and the level $\frac\pi2$ at which $E$ is cut by $\frac{r\pi}2$. As $P+b$ is an integer and $L\tau=y-\frac b2-(r-b)\tau$, the proof of \eqref{eq:uv} gives $\int_I|u|^2\le4r^2n$ and $\int_I|v|\le9[(b+\frac1n)\log(L+r)+(nb)^{-3}]$. The gaps between the runs are now $r+1-b$, and $r-1$ additional frequencies with the coefficient $0$ divide each of them into $r$ equal parts of length $1+\frac{1-b}r<1+\delta$. If one takes only the blocks with $L_k\ge r$, the bounds for the ranks grow by the factor $2$ at most, and the rest of the proof is as before. In the same way one gets an infinite sequence as in the last paragraph whose gaps tend to $1$.
```

Line 222: replace "Question~9.4(b) for $G\ge2$ (no constant for all 1-separated sets with gaps at most $G$)" by `Question~9.4(b) (for no $G>1$ is there a constant for all 1-separated sets with gaps at most $G$)`.
Line 228: replace the last sentence by `Open as well: Theorem~F for arcs of length $\frac12\le\eta<1$. (A bound for the gaps does not help, see \emph{Gaps close to one} above.)`

If (1b) is inserted as proposed, the second example becomes Section 3.6 of the paper. Then change "Section~3.5 of the paper" on the sheet (line 150) and in STATUS.md, AUDIT.md and INTEGRATION.md. (Or insert (1b) after the second example; then nothing is renumbered.)

### Cosmetic

- **Issue 6.** Line 106: "The lower bounds quoted above are proved by duality, with test functions of the kind introduced by McGehee, Pigno and Smith" is not right for Ingham's inequalities and for Hudson–Leckband (reduction to integers). Write `The lower bounds with the weights $\frac1j$ that are quoted above go back to the duality argument of McGehee, Pigno and Smith and to their test functions.`
- **Issue 7.** Section 3.5. Line 272: write `So the quotient is small if we choose first $\beta$ and then $R$ large.` Line 274: K is the number of blocks elsewhere in Section 3; write $B$ for $K$ in this paragraph (8 times).
- **Issue 8.** Line 318: in [Iv2, Section 10] the gaps of the first family are 5/2 and 3/2 in turn, not all 3/2. After `compare \cite[Section~10]{Iv2}` add `, where in the first case the gaps are $\frac52$ and $\frac32$ in turn`.
- **Issue 9.** Line 23: the macro `\rk` is not used; delete the line.
- **Issue 10.** Sheet, line 35: the title of the author's English file reads "Some remarks on the Smith-Pinio-McGehee proof of Littlewood's conjecture" (so quoted in [Iv]); the sheet prints "Pigno". Quote it literally, with [sic].

## 5. Optional improvements

1. **Exponent 3/10 at no cost.** With the same kernel take n_k = ⌈kα^{−4/3}⌉ in (3.1). Then (n_kb_k)^{−3} ≤ α, ∫|v_k| ≤ 27α, M ≥ ½α^{4/3} log K, and the quotient is ≤ 16M^{−1/2}+216α ≤ 170(log K)^{−3/10} for α between ¼ and ½ times (log K)^{−3/10}. So 1/4 can be replaced by 3/10 in all of Theorem 1.2. This is the case p = 2 of the remark after Question 5.1. If 1/4 is kept, mention it there.
2. The rates of Theorem 1.2 also hold within the class of sequences with gaps in [1, 1+δ], with C depending on δ (same proof as in issue 1).
3. Question 5.2, "The first open cases": the work log constructor_A2.md announces a positive result for {0, ½}. Its state should be checked before the paper is published (I did not audit it).
4. To the text after Question 5.3 one can add (compiled): `If the constants $c(\eta,Q)$ exist for all $\eta<1$ and $Q>1$ is fixed, then they tend to $0$ as $\eta\to1$, because the frequencies in Proposition~\ref{prop:gaps}(a) are finitely many.`
5. Section 1.1 could also quote the author's own English: "(unfortunately I don't know whether it is possible to take Δ = 1)".

## 6. Sources, formal points

- **Opened:** arXiv:2311.17714 (Question 2, Section 2.2, Theorem 4.2) and the published version (p. 73: the second remark is there), arXiv:2303.10919, 2409.07093, 0711.0676; [Iv] version 5, [Iv2] version 2; the author's English TeX file of [Na] (web archive). All quotations and theorem numbers agree. Bibliographic data of [BR], [In1], [In2], [JKS], [JKSW] agree with Crossref.
- **Not opened:** the Russian original of [Na] (Math-Net.Ru could not be reached from this machine; page 107 and the Russian wording rest on the earlier readers), [HL], [In1], [In2], [Ko], [MPS] (compared with the survey and with [JKSW] only).
- **Priority:** two web searches on 29 December 2026: no earlier answer to the question. The question is quoted correctly and is answered in exactly the case that its author names.
- **Formal points:** first page, pdfauthor and the acknowledgments sentence are right; no other product names in the paper; no e-mail addresses; no undefined references. The md5 sums in AUDIT.md agree with the files.
