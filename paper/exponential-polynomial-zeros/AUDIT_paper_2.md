Curated by Paata Ivanisvili

# Paper audit 2 of `paper/exponential-polynomial-zeros` (N125)

- Audited file: `main.tex`, md5 `cc387a94b7eb6a11a18986758c6b3dd8` (399 lines, 8 pages), `main.pdf` md5 `3d3fedc8d95332e9aba4701b1d8e6711`. The md5 in the assignment (`27318d9e...`) belongs to an older version; the file was replaced at 05:51 PT, before the audit started.
- Time: Tuesday 22 December 2026, 05:51 to 06:15 PT.
- `AUDIT_paper_1.md` was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** 0 FATAL, 1 MAJOR, 8 MINOR.

Theorem 1 with C = 3500, Corollaries 2-4 and Proposition 5 are correct, and their proofs are complete as printed. I found no gap. The MAJOR item is one false sentence in the introduction ("For smaller r we do not know whether more than n-1 zeros are possible at all"). No theorem depends on it. It contradicts Remark 6.4 of the companion paper, which this paper cites.

All fixes are in `code_audit2/fixes.diff` (use `patch -p1` in the paper folder; md5 `6ad4329baeaf3dc11106c9e1dd126fe0`). Tested on a copy: three runs, no warnings, no overfull boxes, 9 pages (five references go to page 9); md5 of the result `c3725be2282cb5202fc08740e6eaedf8`.

## 2. Findings

Each old text occurs exactly once in `main.tex`.

### F1 (MAJOR). Section 1.3, "The term C Delta r": false sentence

Old:

```
For smaller $r$ we do not know whether more than $n-1$ zeros are possible at all; see Section~\ref{ss:open}.
```

"Smaller r" means r < pi(n-1)/(2 Delta). More than n-1 zeros are possible there, for every n >= 3.

*Proof for even n (Delta = 1).* Let n = 2m, nu = m-1/2 = (n-1)/2 and p(z) = z^nu J_nu(z).
1. p is in V_Q for Q(x) = (x^2+1)^m. Up to a constant, p(z) = z^(2m-1) ((1/z) d/dz)^(m-1) (sin z / z). By induction ((1/z) d/dz)^k (sin z/z) = z^(-2k-1) (A_k(z) sin z + B_k(z) cos z) with deg A_k, deg B_k <= k: one step gives A_(k+1) = -(2k+1)A_k + zA_k' - zB_k and B_(k+1) = -(2k+1)B_k + zB_k' + zA_k. With k = m-1, p = A_(m-1) sin z + B_(m-1) cos z, and the degrees are at most m-1.
2. p has a zero of order 2 nu = n-1 at 0, because J_nu(z) = z^nu (c + O(z^2)) with c > 0.
3. The first positive zero is j = j_(nu,1) = nu + O(nu^(1/3)) = n/2 + O(n^(1/3)).
4. So the closed disc with the diameter [0,j] contains n zeros. Its radius is j/2 = n/4 + O(n^(1/3)).

Numbers (`check_examples.txt`):

| n | radius of a disc with n zeros | pi(n-1)/2 |
|---|---|---|
| 4 | 2.247 | 4.712 |
| 10 | 4.091 | 14.14 |
| 100 | 28.30 | 155.5 |

For n = 10 the argument principle gives 10 zeros in the disc of radius 1.02 j/2 about j/2.

*All n >= 3.* The function sum_(k<n) exp(w^k z), w = exp(2 pi i/n), equals n sum_m z^(nm)/(nm)!. Put z^n = -x and g(x) = sum_m (-x)^m/(nm)!. Then g(0) = 1. For x = 3 n!/2 the terms decrease from m = 1 on, so g(x) <= 1 - 3/2 + (9/4)/binom(2n,n) < 0. So there are n distinct zeros with |z| < (3 n!/2)^(1/n), and this is less than pi(n-1)/2. Radii: 1.850 for n = 3, 2.221 for n = 4, asymptotically n/e.

The companion paper already contains both examples: Remark 6.4 (the Bessel function, with the zero of order n-1 at the centre) and the end of its Section 8 (rho_3 <= 1.8499, rho_4 < 2.2215).

New text in Section 1.3:

```
Smaller discs can also contain more than $n-1$ zeros: for even $n$ there are frequencies of modulus at most $\Delta$ and a function $p\in V_Q$ with $n$ zeros in a closed disc of radius $(\frac14+o(1))\,n/\Delta$. We do not know whether there is an absolute constant $\eps>0$ such that discs of radius $\eps n/\Delta$ always contain at most $n-1$ zeros; see Section~\ref{ss:open}.
```

Section 4.1 then states the consequence: the epsilon in the open question is at most 1/4. Old:

```
Theorem~\ref{thm:main} gives at most $(n-1)+C\eps n$ zeros. Our proof gives the bound $n-1$ only for small $r$; by \cite{ESZ} it holds for $r\le0.3358$.
```

New (the last sentence belongs to F3):

```
Such an $\eps$ is at most $\frac14$. Indeed, let $n=2m$ and $p(z)=z^{m-1/2}J_{m-1/2}(z)$, where $J_\nu$ is the Bessel function. Then $p(z)=P_1(z)\cos z+P_2(z)\sin z$ with polynomials $P_1,P_2$ of degree at most $m-1$, so $p\in V_Q$ with $Q(x)=(x^2+1)^m$. This function has a zero of order $2m-1=n-1$ at $0$, and its first positive zero is $j=\frac n2+O(n^{1/3})$; see \cite[Remark~6.4]{ESZ}. So the closed disc with the diameter $[0,j]$ has the radius $\frac n4+O(n^{1/3})$ and contains $n$ zeros of $p$.

Theorem~\ref{thm:main} gives at most $(n-1)+C\eps n$ zeros in discs of radius $\eps n$. Our proof gives the bound $n-1$ only for small $r$; by \cite{ESZ} it holds for $r\le0.3358$. For two frequencies of the same multiplicity, a theorem of Claeys and Wielonsky on rational interpolants of $e^z$ \cite[Theorem~1.1]{CW} implies the bound $n-1$ for discs of radius $cn^{1-\alpha}$, for all $c>0$, $0<\alpha\le1$ and $n\ge n_0(c,\alpha)$; they conjecture their theorem for radii $cn$ with a small constant $c$ \cite[Remark~1.3]{CW}.
```

### F2 (MINOR). Section 1.4: misquotation of van der Poorten, p. 28

The original page reads: "if sigma >= 4 then R <= 1/8 Omega implies n(F,R) <= sigma - 1".

- Old: `Voorhoeve showed the same for $\Delta r<\frac18$ and $n>4$.`
- New: `Voorhoeve showed the same for $\Delta r\le\frac18$ and $n\ge4$.`

### F3 (MINOR, credit). Section 4.1: a known partial result on the open question is missing

Claeys and Wielonsky (J. Approx. Theory 171 (2013), 1-32) treat two frequencies of the same multiplicity. The problem sheet cites them, the paper does not.

*Why the last sentence of the new text in F1 follows from their Theorem 1.1.* Let the function have order n = 2m+2. After multiplication by an exponential and a change of variable with a factor of modulus at most 2 the frequencies are -1/2 and 1/2, as in the theorem. Suppose that there are n zeros in a disc of radius c n^(1-alpha), for arbitrarily large n. Move one of these zeros to 0 and use the other 2m+1 as interpolation points. By part (iii) of the theorem, for large m the function is near 0 a zero-free factor times the product of the (z - z_j). So its order at 0 is the number of j with z_j = 0. This contradicts the additional zero at 0.

New bibliography item, before `\bibitem[dB]{dB}`:

```
\bibitem[CW]{CW}
T.~Claeys and F.~Wielonsky, \emph{On sequences of rational interpolants of the exponential function with unbounded interpolation points}, J. Approx. Theory \textbf{171} (2013), 1--32.
```

### F4 (MINOR, credit). Section 1.4: the case l = 1 of Problem 1 was known

The paper quotes Nazarov's remark that the problem "is unclear even for l=1", but does not say that Hayman's Theorem 7 (1973) settles this case.

- Old: `Hayman \cite[Theorem~7]{Ha} proved $N\le n-1$ for $\Delta r<0.025$.`
- New: the same, followed by `So the case $l=1$ of Problem~1 was known.`

### F5 (MINOR, credit). Section 1.4: Tijdeman states the (1+eps) bound himself

His Theorem 3 reads: N <= n(1+eps) if R Delta/n < exp(-6/eps).

- Old: `the second bound follows from his inequality (2.2) if one takes $s=t$ large.`
- New: `the second bound follows from his inequality (2.2) if one takes $s=t$ large; compare his Theorem~3, which gives $N\le(1+\eps)n$ for $\Delta r<e^{-6/\eps}n$.`

### F6 (MINOR). Remark 4.4: outdated description of the companion paper

Version 1.3 of the companion paper has a note of 22 December 2026 which says that Problem 1 is solved and cites this paper.

- Old: `The paper \cite{ESZ} contains partial results on Problem~1, which it calls open.`
- New: `The paper \cite{ESZ} was written before Theorem~\ref{thm:main} was known. It contains partial results on Problem~1, which its text calls open; a note added to it refers to the present paper.`

### F7 (MINOR). Source of the second quotation

"I do not know whether in our case one can prove ..." is verbatim from the English version of 1992 that was posted on the author's web page. The published Russian text says the same. I did not see the published English translation. The first quotation is marked as our translation, the second has no such remark.

- Old (item [Na2]): `English transl. in St. Petersburg Math. J. \textbf{5} (1994), no.~4, 663--717.`
- New: the same, followed by `Quoted from the English version of 1992 that was posted on the author's web page.`

### F8 (MINOR). Proof of Proposition 5(b): wrong reason

The bound (n-1) + (T/pi)(r+eps) for all eps > 0 gives the claim directly; that the number of zeros is an integer plays no role.

- Old: `The number of zeros is an integer, so we may let $\eps\to0$.`
- New: `Now let $\eps\to0$.`

### F9 (MINOR, wording). Section 1.1: "In other words" refers to the wrong sentence

- Old: `We answer both questions. In other words, Problem~1 asks, up to the value of $\delta$, whether every disc of radius $r$ contains at most $(n-1)+r/\delta$ zeros of $p$.`
- New: `Up to the value of $\delta$, Problem~1 asks whether every disc of radius $r$ contains at most $(n-1)+r/\delta$ zeros of $p$. We give a positive answer to both questions.`

## 3. Statements and proofs

### 3.1 The theorem and its corollaries (checked twice before; derived again here)

| Statement | Result |
|---|---|
| Lemma 2.1 | Correct. Theta(Qg) = 0 also for multiple roots; the simplex has mass 1/N!; the formula holds at w = z_j by continuity. |
| Lemma 2.2 | Correct. The contour integral is the remainder modulo Q. The bounds (n-k)M^(-k)(Q_+/Q_-) max of abs(G_w) and k! rho^(-k) B_+ H multiply to exactly S. |
| Lemma 2.3 | Correct (conditional Jensen inequality, E T = N+1). |
| Lemma 2.4 | Correct, also for n = 1 and for j = n-1. |
| Lemma 2.5 | Correct; see 3.3. |
| Normalization | Correct. The N chosen zeros need not be all zeros in the disc. |
| Step 1, Step 2, end | Correct; constants in 3.3. |
| Corollaries 2, 3, 4 | Correct, including s = 0 in Corollary 3 and d = 0 in Corollary 4(a). |

`check_lemmas.py` tests Lemmas 2.1-2.5 on random data (n <= 5, N <= n+5, 60 digits). The formula of Lemma 2.1 holds to 60 digits. The bounds of Lemmas 2.2, 2.3, 2.4 and 2.5 held in all trials. `check_contraction.py` tests the central step from the other side: for the true zeros of an exponential polynomial, S must be at least 1 for all M and rho. For seven zero sets (sin z, the function p_3, the Bessel example, the triangle of frequencies) the smallest S on a grid of 168 pairs (M, rho) is 51.9.

### 3.2 The seven statements that STATUS.md lists as not covered by the checks of the result

| Statement | Proof complete and correct? |
|---|---|
| Proposition 5(b), progressions | Yes. At most 1 + abs(b)r/pi points on a chord of length at most 2r, for each of at most n-1 roots of P. |
| Proposition 5(b), general case | Yes, given Langer's lemma as stated in [Na2, Lemma 1.3] (open strip; checked in the source). |
| Real frequencies, delta <= pi/2 for open discs, false for delta > pi/2 | Yes. |
| Lower bound (n-1) + Delta r/pi for r >= pi(n-1)/(2 Delta) | Yes: floor(x) >= x/2 for x >= 1. |
| C >= 1, and failure of Problem 1 for delta > 1 | Yes, given Polya's theorem. I know that theorem only from the review JFM 47.0303.04; it has the form used (rs/(2 pi) + O(log r) for a side of length s of the polygon of the conjugate frequencies). Numerically, for n = 3, 5, 8 and r = 200 the counts are 165, 185, 192 and the main terms 165.4, 187.1, 194.9. |
| Remark 4.1 | Yes. |
| "numerically better if Delta r >= n/1500" | Yes. The thresholds are (n-1)/1748 (Tijdeman), (n-1)/3495 (Waldschmidt), (n-1)/3498.7 (Voorhoeve). |
| Section 4.1, "matrix integral nonzero implies at most n-1 zeros" | Yes, by [ESZ, Theorem 4.3] with zeta = ir/n; multiple frequencies by approximation, with a slightly smaller epsilon. |

### 3.3 The points named in the assignment

- **Lemma 2.5.** The first sum runs over the n frequencies with the factor 2/M^2, the second over the N zeros. The linear terms vanish because both means are 0; only b_0 stays. All abs(b_j) are at most (N+1)/2, so (2.3) applies.
- **Step 1.** M^2 = beta n/r >= 16 and rho^2 = beta n r >= 16r^2. The terms are 480r, 240r + 240rq/n, beta, beta^2 and at most r/15; 480 + 240 + 1/15 = 720.07. 240rq/n <= q/4 because r/n <= 1/960. beta + beta^2 = 0.01694. log(4e/60) = -1.70805. log 60 - 1/4 = 3.8443. For r = 1/450 and q = 0: 721/450 - 1.69 = -0.088. For r > 1/450: 3.84*190 = 729.6 > 721.
- **Step 2.** M = 4, rho = 8r, 64e^4 = 3494.28. The total is at most -0.6872N + 3/4 < 0 for N >= 3, and N > 2n gives N >= 3.
- **End.** 190r + 1 <= 640r for r > 1/450; 2n <= (n-1) + 1920r for r > n/960; 64e^4 r <= 3495r.
- **Multiplicities.** Multiple roots of Q are covered by V_Q and Theta, multiple zeros by the confluent divided differences.
- **Very small r.** r <= min(1/450, n/960) gives n-1. For n = 1 or 2 and larger r, Step 2 applies.
- **Very large r.** Step 2 has no upper restriction on r.
- **Problem 1.** The translation of the 1992 text (pp. 119-120) is accurate, including the remarks "unclear even for l=1" and "quite sufficient". Corollary 2 covers open and closed discs. The scaling in the 1993 paper (frequencies of modulus at most n-1) is described correctly.

## 4. Sources

| Reference | What I read | Quoted correctly? |
|---|---|---|
| [Na1] | Russian original, pp. 117-123 | yes |
| [Na2] | published Russian text and the English version of 1992: Lemmas 1.3, 4.2, 4.3, Proposition 4.1, Section 4.1 | yes; F7 |
| [Ti] | text of the paper: Theorems 1-4, (2.2), (2.3) | yes; F5 |
| [vdP] | page 28 | (24), (25) and Voorhoeve's 4/pi: yes; F2 |
| [Vo] | pp. 282-284: Theorem 2, Corollary 2.1, Theorem 3 | yes; the rectangle bound gives 2(n-1) + (4/pi) Delta r |
| [KY] | Section 1.4, Theorem 2, Lemma 4, Sections 3.3 and 3.4 | yes |
| [Ha] | Theorem 7: the radius is max{0.025, 0.15 n^(-1/2)}/Delta | yes |
| [Br] | Theorem 1.2 (constant C(k,m)), Remark 1.4 | yes |
| [Fr] | Lemma B.1 | yes |
| [Nov] | (1.2), Theorem 1.2, Theorems 4.7 and 4.9, Section 4.7 | yes, a fair description |
| [Po] | review JFM 47.0303.04 only | as in the review |
| [ESZ] | version 1.3, compiled: Theorems D, 4.3, 5.8, 6.3, Remark 6.4, Proposition 8.1, (8.2), Question 8.2 | numbers correct; F1, F6. The radius 0.3358 is proved there for distinct frequencies; multiple ones follow by approximation, because the bound 0.99978 < 1 in its Theorem 5.8 leaves room |
| [CW] (new) | Theorem 1.1, Remark 1.3 | F3 |
| [La], [dB] | not opened; standard, [La] used in the form of [Na2, Lemma 1.3] | |

**Earlier work.** I looked for a bound (n-1) + O(Delta r) for general complex frequencies in the papers above, among the papers that cite Tijdeman, Voorhoeve, Khovanskii-Yakovenko or Hayman (71, 28, 36 and 87 titles read; the text, the abstract or a review of the relevant ones), and by searches in arXiv, zbMATH and the web. I found none. "As far as we know, ... are new" is justified. Not needed in the paper: Knab, Results Math. 7 (1984) (discs whose radius depends on the function), Voorhoeve's report of 1979 (measures on arcs), van der Poorten, Math. Slovaca 26 (1976) (3(n-1) + 6R Delta).

The bibliographic data agree with zbMATH or Crossref; [Na2] was compared with the other papers of the collection.

## 5. Form

Author line, pdfauthor and the Acknowledgments sentence are as required. No names of other project members, no e-mail addresses, no internal jargon. No undefined references, no reference that is never cited. The abstract claims no more than the theorems.

## 6. For the recorder (outside this paper)

The misquotation of F2 comes from the companion paper (`paper/exp-sum-zeros/main.tex`, abstract and list of known results: "n>4", "p. 29") and is also on the sheet N125 (three places). Correct are p. 28, n >= 4 and Delta r <= 1/8. The sheet can also mention that the epsilon of the open question is at most 1/4.

## 7. Files in `code_audit2/`

- `fixes.diff`: F1-F9.
- `check_lemmas.py`, `check_lemmas.txt`: Lemmas 2.1-2.5 on random data; constants of Steps 1 and 2.
- `check_contraction.py`, `check_contraction.txt`: S >= 1 for true zero sets.
- `check_examples.py`, `check_examples.txt`: the examples of F1 and the zero count for the regular n-gon.
