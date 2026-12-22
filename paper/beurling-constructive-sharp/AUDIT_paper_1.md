Curated by Paata Ivanisvili

# Paper audit 1 of `paper/beurling-constructive-sharp/main.tex` (problem N148)

Monday 21 December 2026, started 17:42 PT. Version read: md5 `13ba01800c40783684f36121be6c239a` (62145 bytes, 14 pages). Frozen version: the same file, see Section 6. The report of the other auditor was not opened.

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 1 (credit and novelty wording). MINOR: 7. No mathematical error was found. Every numbered statement is correct as printed, with its hypotheses and quantifiers. All fixes are in `code_audit1/fixes.diff` (`patch -p1` inside the paper folder); the patched file compiles without a warning and without an overfull line.

| No. | Class | Place | Issue |
|---|---|---|---|
| M1 | MAJOR | Section 1.7, last paragraph and end of the second paragraph; bibliography | "New as far as we know", "What is new in Theorem 4"; the paper does not say that Beurling's lectures, Bernstein's book of 1926 and Mergelyan's memoir of 1951 were not seen, although the source quotes all three for exactly this class |
| m1 | MINOR | Section 1.7, first paragraph | Koosis proves only the "if" part of Beurling's general theorem; the theorem in the lectures is cited at second hand |
| m2 | MINOR (necessary) | Abstract | the hypothesis 1 >= e_n decreasing to 0 is missing; without it the printed sentence is false |
| m3 | MINOR | Abstract | the inequality between two level sets is proved by potential theory; the abstract does not say so |
| m4 | MINOR | Section 1.6, last item | Theorem 3 alone does not give Theorem A of the source; Corollary 7 also uses Theorem 1(a) |
| m5 | MINOR | Section 1.7, first paragraph | Mandelbrojt himself quotes de la Vallee Poussin and Bernstein 1926 for the same theorem under stronger conditions |
| m6 | MINOR | Section 2.1 | "It is known" without a reference |
| m7 | MINOR | Section 1.7, third paragraph | the comparison lemma of the source is about the interval; Theorem 3(a) is its analogue on the circle and does not contain it at the end points |

## 2. Issues with exact replacement texts

Each old text occurs exactly once in the file.

**M1 (MAJOR).** The source quotes three works for functions with E_n(f) <= e^{-beta n} along a subsequence: Bernstein's book of 1926, Beurling's lectures, and Mergelyan's memoir, Chapter VII. None of them was seen. The table of contents of Beurling's Collected Works I (seen) lists, in the chapter on quasi-analyticity, a section "Two remarks on the Bernstein class" (pp. 416-420), besides the pages 396-403 that the paper cites. In Beurling's terminology, as reported by A. Brudnyi (arXiv:1505.03322, (1.2) and p. 2), the Bernstein class is exactly the set of all f with sum n^{-2} log E_n(f) = -infinity; so this section is about the class of the present paper. Mandelbrojt (1935) says that Bernstein's book contains a theorem of the "if" type. So any of the three could contain a statement of the paper, and "new" is not justified. Also, the source says that a quantitative estimate can be extracted from Beurling's proof; the reader must be told that it was not compared with the first bound in (1.2).

(M1a) Old:
```
New as far as we know are the constructive proof of Beurling's theorem for arbitrary sequences, the first bound in \eqref{eq:main} together with its sharpness in the sense of (b) and (c), Theorem~\ref{thm:two} with its explicit threshold, the lower bound in Theorem~\ref{thm:lower}, and the rate in Theorem~\ref{thm:degrees}.
```
New:
```
\emph{What we have not found.} We have not found the following in the literature: a constructive proof of Beurling's theorem for arbitrary sequences, the first bound in \eqref{eq:main} and its sharpness in the sense of (b) and (c), Theorem~\ref{thm:two} with its explicit threshold, the lower bound in Theorem~\ref{thm:lower}, and the rate in Theorem~\ref{thm:degrees}. But we have not seen all works on functions of this kind that are quoted in \cite{BNS}, and some of these statements may be contained there. This concerns in particular Beurling's lectures \cite{Beu}, where a section has the title ``Two remarks on the Bernstein class'', Bernstein's book \cite{Ber2}, and Mergelyan's memoir \cite[Chapter~VII]{Mer}. The estimate that can be extracted from Beurling's proof is not written out in \cite{BNS}, and we have not compared it with \eqref{eq:main}.
```
(M1b) Old:
```
What is new in Theorem~\ref{thm:upper} is the proof, which does not use derivatives and starts from an inequality that holds for all sequences.
```
New:
```
Our proof of Theorem~\ref{thm:upper} is different: it does not use derivatives and starts from an inequality that holds for all sequences.
```
(M1c), (M1d) Two bibliography entries. Old: `\bibitem{Beu}` + newline + `A.~Beurling,`. New: the same, preceded by
```
\bibitem{Ber2}
S.~Bernstein, \emph{Le\c{c}ons sur les propri\'et\'es extr\'emales et la meilleure approximation des fonctions analytiques d'une variable r\'eelle}, Gauthier-Villars, Paris, 1926.
```
Old: `\bibitem{Nad}` + newline + `N.~Nadirashvili,`. New: the same, preceded by
```
\bibitem{Mer}
S.~N.~Mergelyan, \emph{Some questions of the constructive theory of functions}, Trudy Mat. Inst. Steklov. \textbf{37} (1951), 3--91 (Russian).
```
(Data: bibliography of the source; for Mergelyan also the volume page of the journal, pp. 3-91. The source quotes a fourth work of this kind, by Plesniak, 1977; the text says "in particular" for this reason.)

**m1.** Koosis, VII.B.3, states and proves: if the approximation index M(A) by functions analytic on one side of the arc satisfies "integral of M(A)/A^2 = infinity", then a function that vanishes on a set of positive measure is zero. There is no converse there. The truncation M*(r) = min(r, M(r)) is in VII.B.2 (checked). That Beurling's pages 396-403 contain the general theorem is known to the authors only from the source. Old:
```
The theorem quoted above is a special case of a theorem of Beurling \cite[pp.~396--403]{Beu}, in which polynomials are replaced by functions that are analytic on one side of the interval; a proof is in Koosis' book \cite[Sections~VII.B.2--3]{Koo}. The truncated sequence $\min(\lambda_n,n)$ occurs there.
```
New:
```
According to \cite[Section~6.1]{BNS}, the theorem quoted above is a special case of a theorem of Beurling \cite[pp.~396--403]{Beu}. Koosis' book \cite[Sections~VII.B.2--3]{Koo} contains a proof of the ``if'' part of the general theorem, in which polynomials are replaced by functions that are analytic on one side of the interval. The truncation that leads from $\lambda_n$ to $\min(\lambda_n,n)$ occurs there.
```

**m2.** Counterexample to the printed sentence: e_n = e^{-n} for n = 4^j, e_n = 1 for all other n. Then the sum of n^{-2}log(1/e_n) is finite, but by Bernstein's theorem no f in the class vanishes on a set of positive measure. The theorem needs e_n decreasing. The abstract also does not say where f lives. Old:
```
of a continuous function $f$ by polynomials of degree at most $n$. A theorem of Beurling says
```
New:
```
of a continuous function $f$ on $[-1,1]$ by polynomials of degree at most $n$, and let $1\ge e_n\downarrow0$. A theorem of Beurling says
```
(The bounds in the rest of the abstract hold on [-1,1] too, by Section 9.1.)

**m3.** The source asks for constructive function theory. Section 1.8 says honestly that Theorem 3 (and so Theorems 4 and 6) uses the equilibrium measure and the maximum principle. The abstract should say it as well. Old:
```
Then we prove an inequality between the measures of two level sets of $f$, again for arbitrary sequences.
```
New:
```
Then we use potential theory to prove an inequality between the measures of two level sets of $f$, again for arbitrary sequences.
```

**m4.** In the proof of Corollary 7 the fact that the measures tend to 0 comes from Theorem 1(a), not from Theorem 3. Old:
```
Theorem~\ref{thm:two} implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees}), and for regular sequences
```
New:
```
Theorem~\ref{thm:two}, together with Theorem~\ref{thm:all}(a), implies the first of these theorems, with a rate (Theorem~\ref{thm:degrees} and Corollary~\ref{cor:thmA}), and for regular sequences
```

**m5.** Mandelbrojt, p. 226: his Theorem II was proved by de la Vallee Poussin (cosine series) "avec des conditions plus restrictives", and Bernstein (book of 1926) has an analogous theorem, also "plus restrictif". Old:
```
Mandelbrojt \cite{Man} proved the corresponding theorem for Fourier series
```
New:
```
Mandelbrojt \cite{Man}, who quotes earlier results of de la Vall\'ee Poussin and of Bernstein \cite{Ber2}, proved the corresponding theorem for Fourier series
```

**m6.** Old: `We also need a version for the circle. It is known; we include a short proof.` New: `We also need a version for the circle. Inequalities of this form are known; we include a short proof.`

**m7.** On [-1,1] with Lebesgue measure Theorem 3(a) and Lemma 2.2(ii) lose a factor 2 in the exponent near the end points, so the comparison lemma of the source is not a special case. Old:
```
Theorem~\ref{thm:two}(a) is a quantitative form of the comparison lemma of \cite[Section~3]{BNS}. That lemma says
```
New:
```
Theorem~\ref{thm:two}(a) is a quantitative form, on the circle, of the comparison lemma of \cite[Section~3]{BNS} (for the interval see Section~\ref{s:interval}). That lemma says
```

## 3. Statement by statement

All steps were re-derived by hand; all numerical inequalities were checked in interval arithmetic (`check_constants.py`, no failure). There is no computer-assisted step in the paper.

| Statement | Result | What was checked |
|---|---|---|
| Lemma 2.1 | correct | theta_i in the closure of E (smallest / largest solution); both arcs long; each of 1..n twice; 3 sqrt3 pi e = 44.4 < 45 |
| Lemma 2.2 | correct | parity argument; 2u^2/pi^2 <= \|B\| <= u; sqrt2 pi < 5 |
| Lemma 3.1 | correct | remainder for complex P; bracket < e^{-2a}; e^{am} <= e^{mu/2}; the case m = 0; RI longer than the circle |
| Section 3.2 | correct | also for lambda_n = Lambda = infinity (contradiction), so m_n < infinity, which 3.3 needs |
| (alpha), (beta), (gamma), Lemma 3.2 | correct | 1175, 2920, 36.2/74 < 1/2, 74*81 <= 6000; RI is k-good, hence shorter than the circle; monotonicity G_k >= G_{k+1} |
| Lemma 3.3 | correct | type (b) telescopes; in one dyadic class D contracts by 3/4, levels of other classes in between only help; the bound is uniform in K', so K = infinity is allowed; 6000 pi + 5 < 19000 |
| Lemma 3.4 | correct | j <= k(n), q_j > 1/4; 8 + 6.4 <= 15 |
| Theorem 1(a), Remark 3.5 | correct | the equivalence with (1.3) in both directions |
| Theorem 1(b) | correct | n_0 >= 50, m_n < n; exactly M(k) numbers with a_jk >= e; sum a_j <= 1.4133 < pi/2; (4.1) for n = n_0 - 1; both cases, also lambda_n = infinity from some n on |
| Theorem 1(c) | correct | admissible for n_0 = 1; lambda_n = 2log(1/delta) >= 2log13 > 5 |
| Corollary 2 | correct | both alternatives (lambda_n <= n eventually or not); omega < 0; e_{n_0} <= e_n for n <= n_0 |
| Lemma 5.1 | correct | sign and direction at K (upper bound for U holds everywhere, no exceptional set), at the circle, and at y; quotient nonincreasing since Lambda - log2 >= s + 1.3 |
| Theorem 3(a), (b) | correct | p <= 1 separately; L_Lambda in F in L_s needs Lambda > s + 3; finitely many components; sum of p-th powers needs p >= 1; 2h 8^{-p} <= h/32 |
| Remark after Theorem 3 | correct | cos^{2n}(x/2), h = 1, excludes (1+eta)Lambda/s |
| Lemma 6.1 | correct | blocks N'(s_k) <= n < N'(s_{k+1}) cover all n with min(lambda_n,n) >= 5; last block extended; C_0 = 2048 is enough |
| Theorem 4 | correct | Step 1 also if no k exists; c_1, C(A) depend on A only, c and C' absolute; induction for (6.1); (1.5) in all cases |
| Theorem 5 | correct | this proof is not the one of the constructor, so it was checked with special care: S' <= 9B S; f_0(1-q) small everywhere; n - m >= n_0'; n <= 2l and (R'); one f for all Lambda; 2k >= 11 Lambda_1; numerical test of the printed construction for three sequences (`check_lower.py`) |
| Theorem 6 | correct | s <= Lambda/8 <= n'/4, h >= 2m^{1/2}, p >= Lambda/(3s) |
| Corollary 7 | correct | hypotheses as in Theorem A of the source; l_j nondecreasing; beta/8; passage to the interval costs only a factor 2 in the logarithm |
| Section 9 | correct | (c) on the interval with log 3; both examples recomputed |
| Section 1.6 | correct, except for the wording in m4 | S(5) > c(A) gives n_0 <= 10/c(A); the two inequalities for M*(s) |

Numerical tests (evidence only, `check_two_levels.py`): 1072 tests of Theorem 3(a) and 1284 of (b) for products of sines with clustered zeros, no violation; the functions of Theorem 1(b) for five sequences; Lemmas 3.4 and 6.1 for 3000 irregular sequences (S computed approximately; the largest quotients are 0.20 and 0.01, they must be at most 1).

## 4. The points that need special care

1. *Form of Beurling's theorem.* The quotation agrees word for word with the source (arXiv TeX and journal text). The class in Corollary 2 is that of the source. The source does not say whether n = 0 is included; the function g of the proof has E_0(g) <= e_{n_0} <= e_0, so both readings are covered.
2. *Constructive parts.* Theorem 1 and Corollary 2 use only Bernstein, Remez, Taylor and a convolution. Theorem 3, and with it Theorems 4 and 6 and Corollary 7, use the equilibrium measure and the maximum principle. Section 1.8 says so; the abstract did not (m3).
3. *Quantifiers.* Theorem 1(b): for every sequence. 1(c): the sequence depends on delta, and Section 1.6 says this. Theorem 5: one function for all Lambda. Theorems 4 and 5: Lambda_0 and Lambda_1 belong to different constants, and Section 1.6 does not claim that they are comparable. The abstract says "the best bound that depends on S(Lambda) only", which is what (a) and (c) give, also on the interval.
4. *Hypotheses on the degrees.* The body is correct everywhere. Only the abstract omits e_n decreasing (m2). Theorem A of the source is quoted with its hypotheses; the additional hypothesis m_f > 0 is really implicit there.
5. *Earlier work.* See M1, m1, m5, m7.
6. *Agreement with the sheet.* The paper claims nothing beyond the sheet. The only new step (Step 4 in Section 8, two ranges of Lambda) is correct.

## 5. Literature

Opened: the source (TeX, journal text of Section 6.1) and part I (TeX; (1.1), (1.6), Theorem B, Section 2, Corollary 5.5.1: all quoted correctly, numbering right); Koosis, VII.B.2-3; Bernstein 1924, pp. 407-410 (scan: theorem of Section 7 and the remark on p. 410 are quoted correctly; Bernstein even writes down the series of log E_n / n^2); Mandelbrojt 1935; Jaye-Mitkovski (hypothesis: log W(e^s) convex; route through part I); the two preprints of Rainer (abstracts, contents); table of contents of Beurling's Collected Works I; A. Brudnyi, arXiv:1505.03322 (quotes Beurling's theorem as Theorem 1 of the chapter; it estimates Hausdorff measures of the sets {f = c}, but gives no bound for |{|f| <= t}|). The derivation of Theorem 4 from Theorem B of part I, which the paper only indicates, was checked: the bound 3N(2bj)^j holds with 1.31 in place of 3. Bibliographic data of seven entries confirmed at Crossref. The title of the companion preprint is right. Not opened: Ransford (the numbers 3.3.4 for Frostman's theorem and 5.3.2(c) for cap K >= |K|/4 were confirmed in two independent works that cite them, with these statements), Nadirashvili, Remez, Hoeffding (bibliographic data only). Searches (web, arXiv) for a quantitative or constructive form of Beurling's theorem found nothing that the paper misses.

Writing: author line, metadata and acknowledgment are as required; no other forbidden mention; no overfull line; all bibliography entries are used.

Optional, not in `fixes.diff`:

(O1) Section 1.6 says "We do not claim that the rate in Theorem 6 is sharp". It is known that it is not. This is S1 in the audit of `targets/beurling-sharp`; I checked the proof again and it is correct, but the blind reconstruction does not cover it, so the decision is left to the coordinator. If the statement is wanted, replace in Section 1.6 `We do not claim that the rate in Theorem~\ref{thm:degrees} is sharp.` by `The rate in Theorem~\ref{thm:degrees} is not sharp in general; see Remark~\ref{rem:rate}.` and insert after the proof of Theorem 6 (compiled together with `fixes.diff`, no warning):
```
\begin{remark}\label{rem:rate}
The rate in Theorem~\ref{thm:degrees} is not sharp in general. Under the same hypotheses also $\log(1/m')\ge\frac\beta{24e}\min(n'/n,1/m)$, and this is better if $n'/n\ge1/m$ and $m$ is small. To see this, take $s=\max(\ell,8en'm)$ in the proof. Again $5\le s\le\Lambda/8\le n'/4$ and $h=s/(4n')\le\frac1{16}$. Now $h\ge2em$, so $|L_s(f)|\le m\le h/4$ and $2|L_s(f)|/h\le1/e$. Theorem~\ref{thm:two}(a) gives $m'\le e^{-p}$ with $p\ge\Lambda/(3s)$, and $\Lambda/s\ge\min(\beta n'/(2n),\beta/(8em))$.
\end{remark}
```
(O2) The letter c_1 has two meanings (Lemma 3.2 and Section 6.2); harmless.

## 6. Versions

- Version read (17:42 PT): md5 `13ba01800c40783684f36121be6c239a`.
- Frozen version: md5 `13ba01800c40783684f36121be6c239a`. The file was not changed after 17:34 PT; it was compared again after the end of the freeze period (17:56 PT) and last at 18:03 PT, and the `diff` is empty. If the writer changes the file later, only the changed lines have to be read again; `code_audit1/make_fixes.py` applies the replacements to a new version and reports every old text that does not occur exactly once.
- `fixes.diff`: 11 replacements. Tested on a copy in /tmp: `patch -p1` without offset, three runs of the compiler, no warning, no undefined reference, no overfull or underfull line; 15 pages, because of the two new bibliography entries.
