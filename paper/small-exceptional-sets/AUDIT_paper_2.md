Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 9 minor (6 in the paper, 3 in the sheet and the records), 7 cosmetic.
md5 of the main.tex that was read: b05abce96bbc80cb1209eb3828df458e (main.pdf 4828b443aedf1e15c85131d49089c45b; sheet problem.tex 4cff5c91150d7a71c2ab309f8d927a11). Finished 29 December 2026, 18:45 PT.

# Hostile audit 2 of paper/small-exceptional-sets (N234)

**Summary.** All theorems, propositions, lemmas and corollaries of the paper are correct as printed, with the printed constants; every step was derived again, and all inequalities between constants were recomputed. The answer to the question of the source is yes, in the form asked and without the term o(n). The quotations were compared with the originals (the Internet Archive answered this time, see the log). The most important remark concerns the *rate*: the function B of Corollary 1.2 must satisfy B(x) >= c/log(1/x) (Nazarov's preprint of 1995, second concluding remark; proof below). So Theorem 1.1 is sharp up to the factor (log log 1/x)^2 in the form in which it is stated, and "between 2 sqrt x and this function" (sheet, records) is not the state of knowledge for this B. For n <= |E|^{-c} the order 1/log(1/|E|) is even exact (O7). The paper should say so (Issue 1).

## Table of statements

| Statement | Verdict | Remark |
|---|---|---|
| Question, quotation of the source | VALID | verbatim (captures of 2008 and 2010 opened) |
| Theorem 1.1 (all n, all measurable E, rate) | VALID | from Prop. 8.1; e/beta <= y needs (log log 10)^2 >= e/4: 0.6957 >= 0.6796 |
| Corollary 1.2 | VALID | |
| Theorem 1.3 (L^q) | VALID | both cases; uniform in n, x; more is true, see O1 |
| Remarks after Theorem 1.3 (n-1, scaling, null sets) | VALID | |
| (1.4) lower bound, L^q version | VALID | not the best for this B: Issue 1 |
| Section 1.2, literature | VALID WITH FIX | Issues 2, 3, 5, C2, C3 |
| Section 1.3, idea | VALID (informal) | C5 |
| (2.1) | VALID | |
| Text before Lemma 2.1 | VALID WITH FIX | Issue 4 |
| Lemma 2.1, Corollary 2.2 | VALID | also a = 0, n = 1; tested with Gram matrices |
| Lemma 2.3, (2.3), Lemma 2.4 | VALID | |
| (2.5), (2.6), Lemma 2.5 | VALID | |
| Lemma 2.6 | VALID | |
| Constants of Section 2.5, (2.9), (2.10) | VALID | 60 digits, 4000 random (beta, A) |
| (3.2)-(3.6), construction of P_j, M_j, lambda_j | VALID | continuity of Delta, smallest zero: correct |
| Lemma 3.1 (i)-(iv), (3.7), Remark 3.2 | VALID | |
| Lemma 4.1 (step lemma), Remark 4.2 | VALID | cases l = -1, 0 <= l < j, l = j; small X |
| Section 5, (5.2), Lemma 5.1 | VALID | three sets, each <= beta n/16 |
| Proposition 6.1 | VALID | |
| Lemma 7.1, Proposition 7.2 | VALID | also J = 0 |
| Proposition 8.1 (read by one reader before) | VALID | all n >= 1; C_5, C_6, C_4 absolute; see O4 |
| Section 9.1, both implications without proof | VALID | for B_infinity; Issue 1 for B |
| Section 9.2, (9.1) implies O(x^{1/3}) | VALID WITH FIX | Issue 6 |
| Sections 9.3, 9.4 | VALID | |
| Sheet: theorem, L^q, open problems | VALID | |
| Sheet: header, circle, "expected bound", outline of the proof | VALID WITH FIX | Issues 7, 8, 9 |

## Issues

Line numbers are those of main.tex (md5 above). Equation numbers are those of the PDF.

### Issue 1 (minor, but the most useful change) - the lower bound for the B of Corollary 1.2; Section 1.2, lines 102-106, and Section 9.1, line 731
(1.4) is true, but for small x it is far from the best known lower bound for *this* B (all n >= 1, no error term). In [Na95], Section 3, second remark, Nazarov states without proof: on the circle and for q = infinity a bounded quotient sup_T|p|/sup_E|p| for all p with n characters requires mu(T\E) <= e^{-const n}. The examples have integer frequencies, so they live on I. Consequence: B(x) >= c/log(1/x). So the rate of Theorem 1.1 is **sharp up to (log log 1/x)^2**, and B(x) = O(x^c) is impossible without an error term. For B_infinity (n to infinity) nothing changes: the examples have about log(1/x) terms. Section 9.1 speaks of B_infinity and is correct, but a reader will think that the gap for Theorem 1.1 is between 2 sqrt x and the upper bound.
I proved the bound and tested it (Monte Carlo, n = 4,...,32): log 2 * log(1/x)/n = 0.17-0.18. For n <= |E|^{-c} the order 1/log(1/|E|) is also the true upper bound (O7), so the factor (log log 1/x)^2 concerns only n > |E|^{-c}. For the L^q norms, 2 < q < infinity, the same remark of [Na95] (bounded quotient only if mu(T\E) <= Const n^{-q/2}) gives the lower bound c_q x^{2/q} for all n without error term; for q > 4 it is larger than sqrt x.

Insert after line 106 (end of the paragraph *A lower bound*):

```latex
For small $x$ and for the inequality in Corollary~\ref{cor:B}, which holds for all $n$ without an error term, more is true: there is an absolute constant $c>0$ with
\begin{equation}\label{eq:lowerlog}
B(x)\ \ge\ \frac c{\log\frac1x}\qquad\Bigl(0<x\le\frac12\Bigr).
\end{equation}
So the rate in Theorem~\ref{thm:main} is sharp up to the factor $(\log\log\frac1x)^2$. For integer frequencies on the circle this is contained, without proof, in the second concluding remark of \cite{Na95}. Here is a proof. Let $P(t)=\sum_{k=1}^ne^{2\pi iN^kt}$ with an integer $N$. If $a\in\Z^n\setminus\{0\}$ and $N>2\max_k|a_k|$, then $\sum_ka_kN^k\ne0$, so $\int_I\exp\{2\pi i\sum_ka_kN^kt\}\dd t=0$. Hence, as $N\to\infty$, the joint distribution of the functions $e^{2\pi iN^kt}$, $1\le k\le n$, on $I$ converges to that of independent random variables $\xi_1,\dots,\xi_n$ with the uniform distribution on $\T$. If $|\sum\xi_k|\ge\frac n2$, then one of the four sums $\pm\sum\re\xi_k$, $\pm\sum\operatorname{Im}\xi_k$ is at least $\frac n{2\sqrt2}$. The mean value of $e^{s\re\xi_k}$ is $\sum_{i\ge0}\frac{(s/2)^{2i}}{(i!)^2}\le e^{s^2/4}$; with $s=\frac1{\sqrt2}$ we see that the probability of this event is at most $4e^{-n/8}$. So for large $N$ the set $E_0=\{t\in I:|P(t)|\ge\frac n2\}$ has measure at most $5e^{-n/8}$, while $P(0)=n$. Given $x$, let $n$ be the smallest integer with $5e^{-n/8}\le x$, and let $E\supset E_0$ be a measurable subset of $I$ with $|E|=x$. Then $e^{B(x)n}\ge2$ and $n\le C\log\frac1x$, which gives \eqref{eq:lowerlog}.
```

Section 9.1, line 731, insert before "For $0<x<1$ and $n\ge1$ let":

```latex
For the inequality in Theorem~\ref{thm:main}, for all $n$ and without an error term, the best rate is known up to the factor $(\log\log\frac1x)^2$, by \eqref{eq:lowerlog}; we do not know whether this factor is necessary. The examples for \eqref{eq:lowerlog} have about $\log\frac1x$ terms. For fixed $x$ and large $n$ much more may be true.
```

Abstract, optional, after the sentence with the rate: `For all $n$ at once this rate is sharp up to the factor $(\log\log\frac1x)^2$.`

### Issue 2 (minor) - the theorem on the circle is false as printed; Section 1.2, *The circle*, line 116
With the norm of L^q(T\E, mu), as printed, constants are counterexamples: for n = 1, p = 1, 0 < q <= 2 the inequality says 1 <= mu(T\E)^{1/q}. For n = 2 let p = 1 + eps z, eps -> 0: the quotient tends to (1-mu(E))^{-1/q}, which is not bounded by e^{A mu(E)} for small q; so also n >= 2 does not help, because A does not depend on q. (For q = 0, with exp of the integral over T\E, multiply p by a large constant.) The slip is in the source (definition of the norms in its introduction); Nazarov's proof (preprint, Section 2: int_E|p|^q >= mu(E)^{2Aq(n-1)+1} int_T|p|^q) gives the inequality with *normalized* norms on the large set. Second, the restriction q <= 2 matters for the comparison: the introduction of the preprint says that for q > 2 the inequality fails if mu(T\E) is essentially smaller than (log n)/n. Replace the first and the fourth sentence:

```latex
For trigonometric polynomials $p(z)=\sum_{k=1}^nc_kz^{m_k}$ with integers $m_k$, Nazarov \cite{Na00} proved a ``complete version'' of Tur\'an's lemma: if $0\le q\le2$ and $\mu(E)\le\frac23$, where $\mu$ is the normalized measure on the circle $\T$, then $\|p\|_{L^q(\T)}\le e^{A(n-1)\mu(E)}\|p\|_{L^q(\T\setminus E)}$ with an absolute constant $A$. Here the norm on the right side has to be taken with respect to the probability measure $\mu/\mu(\T\setminus E)$ on $\T\setminus E$; otherwise constant functions are counterexamples.
```
```latex
Theorems~\ref{thm:main} and~\ref{thm:Lq} give an estimate of this kind for all $0<q\le\infty$, but with a weaker rate than on the circle for $q\le2$. (For $q>2$ the inequality on the circle fails if $\mu(E)$ is much smaller than $\frac{\log n}n$ \cite[Section~0]{Na95}.)
```

### Issue 3 (minor) - "the right side of (1.4)"; Section 1.2, line 106 (last sentence) and line 118
(1.4) has two members on the right. Read literally, the right side is 2 sqrt x, and then both sentences are false: the exact rate is the middle member. Line 106:
```latex
By the inequality of Remez \cite{Re}, $\log\frac{1+\sqrt x}{1-\sqrt x}$ is the exact rate for polynomials and all measurable sets $E$.
```
Line 118: replace "the right side of \eqref{eq:lower} is the exact rate" by
```latex
the middle member of \eqref{eq:lower}, with $x=|E|$, is the exact rate
```

### Issue 4 (minor) - Lemma 2.1 does not contain Zhang's theorem for distant points; Section 2.1, line 155
Zhang's Theorem 1.1 is |g(x)| <= C k exp(4k arcosh x) ||g|| for all x >= 1, which grows like a power of x. Lemma 2.1 has e^{C n sqrt a}, which for large a is much larger than (Ca)^{Cn}. "Up to the constants" is correct only for points at bounded distance (his formula (3)). Replace "the inequality of Zhang \cite[Theorem~1.1]{Zh}" by
```latex
the inequality of Zhang \cite[Theorem~1.1, formula~(3)]{Zh} for points whose distance from the interval is at most half its length
```

### Issue 5 (minor) - "The rates in these papers are better"; Section 1.2, line 118 (also STATUS.md, Section 4)
Not true in the whole of these classes. If m|E| tends to 0 slowly, for example like 1/log log(1/|E|), then (m|E|)^{1/3} is larger than the rate of Theorem 1.1; the exponent of [Iv2, Theorem 1.5] is not even small if Lambda|E|^2 is comparable with n. Replace the sentence by
```latex
In large parts of these classes the rates in these papers are better, however (powers of $|E|$ in place of powers of logarithms), and these rates are not contained in it.
```

### Issue 6 (minor) - what is known about (9.1); Section 9.2, line 744
"This is known ... for sets X that keep away from the ends of [-1,1], for example for X in [-1/5,1/5] [Iv3]": the statement (vii)(b) of [Iv3] covers only the middle fifth; its proof needs only X in [-1/2,1/2]. If X keeps a distance d from the ends, the method (lattice inequality with N about n/d, random dilation) gives a constant that depends on d, while (9.1) asks for an absolute C. Replace by
```latex
This is known for real exponents \cite{BE00}, and for sets $X\subset[-\frac12,\frac12]$; the latter is what the proof of \cite[item~(vii)(b)]{Iv3} gives. (For sets $X$ at a distance $\delta$ from the ends of $[-1,1]$ the same method gives a constant that depends on $\delta$.) For intervals $X$ with centre $0$ it was expected by Hal\'asz \cite[p.~260]{Hal}.
```

### Issue 7 (minor) - sheet, outline of the proof, items (2) and (3) (problem.tex, lines 177 and 180)
Item (2) states the step lemma for every critical step and every mu. This is more than Lemma 4.1: the lemma needs the growth condition (4.1) on the coarser levels, and the choice of mu in (3) has to provide it. In (2), after "where $\vartheta$ is a power of $\beta$", insert
```latex
, provided that the coarser levels do not grow too fast: $\lambda_{j-i}+Cz_{j-i}\le\mu+2^iDM_j$ for $0\le i\le j$, and $n\le2^jDM_j$, where $D$ is bounded by a power of $1/\beta$ (small intervals at the ends of $I$ are neglected here)
```
and in (3), after "steps are critical,", insert "for which this growth condition holds at each of them,".

### Issue 8 (minor) - sheet and records: "between 2 sqrt x and this function"
Sheet, line 42: "The best order of $B$ remains open; it lies between $2\sqrt x$ and this function" speaks of the B for all n without o(n); for this B see Issue 1. Replace by
```latex
For all $n$ at once, without a term $o(n)$, this is sharp up to the factor $(\log\log\frac1x)^2$, because $B(x)\ge c/\log\frac1x$ is necessary (second concluding remark of Nazarov's preprint of 1995). If a term $o(n)$ is admitted, the best order of $B$ is open; it lies between $2\sqrt x$ and this function.
```
Sheet, line 294 (item *The best order of $B$*): add the first sentence above.
Sheet, lines 133-135 (*Most recent confirmation of openness*): "the expected bound $e^{A(n-1)\sqrt\varepsilon}$ ... That expected bound is still not proved." For the sup norm, for all n and without a further factor, this bound is **false**: the sums of Issue 1 have $n\approx8\log\frac5\varepsilon$ terms and quotient at least 2, while $e^{A(n-1)\sqrt\varepsilon}\to1$. Replace the last sentence by
```latex
For all $n$ at once and without a further factor this bound is false (sums of about $\log\frac1\varepsilon$ independent exponentials; second concluding remark of \cite{Naz95}). With an additional factor $e^{o(n)}$ it is still not proved.
```
The same correction is needed in INTEGRATION.md, Section 3: "the expected bound e^(A(n−1)√ε) is not proved" (block W001-Q6), and "The Remez-type rate √ε is not proved. Remark (ii) is not touched" (block P017; for q = infinity remark (ii) excludes this rate for all n at once, for 2 < q < infinity it excludes everything below ε^{2/q}); the older remark in catalog/openness/E1_uncertainty.md ("the right target is e^{A(n−1)√ε}") needs the same addition. 
INTEGRATION.md, Section 2 (field `our_status` of problems.yaml): "Open: the best order of B, between 2√x ... and the function above; it is not even known whether B(x) = O(x^c) for some c > 0" is **false** for the B defined there (all n >= 1, no error term): B(x) = O(x^c) is impossible. Write: "Open: the factor (log log(1/x))² (B(x) ≥ c/log(1/x) is necessary for all n at once); for n → ∞ the best order, between 2√x and the function above, where not even O(x^c) is known". The same in AUDIT.md, *What stays open*.

### Issue 9 (minor) - sheet, *Periodic analogue* (lines 90-94)
The same slip as in Issue 2: add "(with the normalized norm $(\frac1{\mu(E)}\int_E|p|^q\,d\mu)^{1/q}$ on the right side)". The consequence for q = 2 that is drawn there stays correct. The older papers of the project quote the inequality in the same form.

### Cosmetic
- **C1.** Line 731: "By \eqref{eq:lower} and Theorem 1.1": (1.4) is a statement on B, not on B_infinity. Write "By the example after \eqref{eq:lower} and by Theorem~\ref{thm:main}".
- **C2.** Line 100: Friedland-Yomdin: "a larger geometric quantity" -> "a geometric quantity that is at least $|G|$". Yu-Huang: add "with a constant that also depends on the spread of the frequencies".
- **C3.** Line 118: for E in [2/5,3/5] the inequality of [Iv3] has the factor Cn as well; write "the exponent is linear, $Cn|E|$, with the additional factor $Cn$".
- **C4.** Bibliography [Na95] (line 788), sheet lines 95, 157, 432: the remarks in Section 3 of the preprint are not numbered, and the remark in question is the first of two, not the last. Write "Section~3, first remark" (sheet: "contains, in its concluding section, a remark on ...").
- **C5.** Section 1.3, *The step lemma* (line 137): add after "A higher peak is not changed much by some further filters": ", if the levels of the coarser sums do not grow too fast; for most $\mu$ this is true at all critical steps".
- **C6.** code/check_tools.py: comments and output use old numbers (Lemma 2.2, 2.4, Section 2.4; now Lemma 2.1, 2.3, Section 2.3). It ran here for more than 280 s.
- **C7.** Sheet, line 41: "The same holds for the $L^q$ norms": add "with a constant that depends on $q$" (or use O1).

## Optional improvements

- **O1.** Theorem 1.3 holds with a constant that does **not** depend on q, for all 0 <= q <= infinity, if the norm over I\E is normalized, and with n-1 in place of n. This is the exact analogue of the theorem on the circle and answers the remark of 1995 for every q in [0, infinity], as it is asked there. For q = 0 the rate is even linear in |E|. The proof is as long as the present one; see the appendix below. Without normalization it gives C_q <= C(1+1/q), and the order 1/q is necessary (n = 1).
- **O2.** Quote the introduction of [Na95], where the expected estimate is described: $\|p\|_{L^q(\T)}\le B(\mu(E))^{n-1}\|p\|_{L^q(E)}$ "where $B(\mu)\to 1$ when $\mu\to 1-$". This makes "an estimate of this kind" precise.
- **O3.** State Proposition 8.1 in the introduction as the form of the theorem in terms of beta: sup_I|P| <= e^{beta n} sup_{I\E}|P| if |E| <= exp{-C beta^{-1} log^2(e/beta)}.
- **O4.** After Proposition 8.1: condition (8.1) is sharp up to the factor (log e/beta)^2. In fact, with the sums of Issue 1 and n about (log 2)/(4 beta) the quotient is 2 >= e^{4 beta n}, while |E| <= 5e^{-n/8} = e^{-c/beta}.
- **O5.** For the sup norm on the circle, [Na00] and the Cauchy-Schwarz inequality give the factor $\sqrt n\,e^{A(n-1)\mu(E)}$ (it is on the sheet); one sentence in Section 1.2 would show the reader what is known for q = infinity in the periodic case.
- **O6.** The letter m has five meanings (integer in b_m, multipliers m_j, L^2 norm in Lemma 2.1, level in Section 3.2, L^q norm in Section 8), h has three.
- **O7.** For n <= e^{1/beta} the condition (8.1) can be weakened to |E| <= e^{-C/beta}, by the argument with powers of P alone (better choice of k, proof below; tested: C = 12 is enough for A = 316). So for 1 <= n <= |E|^{-c} one has sup_I|P| <= exp{Cn/log(1/|E|)} sup_{I\E}|P|, and by Issue 1 this order is attained (for n about log(1/|E|)). The factor (log log)^2 in Theorem 1.1 is needed, if at all, only for larger n.

## Appendix 1: proof of O1

Let $\psi(x)=(\log\log\frac1x)^2/\log\frac1x$, $G=I\setminus E$, $|E|\le x\le\frac1{10}$, $P\ne0$, $S=\sup_I|P|$, $a=\log(2eA)$, and for $0<q<\infty$ let $N_q=(\frac1{|G|}\int_G|P|^q)^{1/q}$, $N_0=\exp\{\frac1{|G|}\int_G\log|P|\}$. **Claim:** $(\int_I|P|^q)^{1/q}\le e^{C\psi(x)(n-1)}N_q$ with an absolute $C$, and $\exp\int_I\log|P|\le e^{a|E|(n-1)}N_0$.
For n = 1 both sides are equal. Let n >= 2.
1. *Geometric means.* By (1.3) the set $\{t\in G:|P(t)|\le e^{-s}S\}$ has measure at most $\min\{|G|,Ae^{-s/(n-1)}\}$. Integration over s > 0 gives $\log S-\log N_0\le(n-1)(\log\frac A{|G|}+1)\le a(n-1)$. So $S\le e^{a(n-1)}N_0\le e^{a(n-1)}N_q$, and $\int_I\log|P|\le|G|\log N_0+|E|\log S\le\log N_0+a|E|(n-1)$.
2. *Reduction.* $\int_I|P|^q\le|G|N_q^q+|E|S^q\le N_q^q\,(1+x((S/N_q)^q-1))$. Let $y=aq(n-1)$.
3. *Case* $y\le\frac12\log\frac1x$. By 1, $(S/N_q)^q\le e^y$, and $1+x(e^y-1)\le1+xye^y\le1+y\sqrt x\le e^{y\sqrt x}$. The q-th root is at most $e^{a\sqrt x(n-1)}$, and $\sqrt x\le C\psi(x)$.
4. *Case* $y>\frac12\log\frac1x$. As in the paper, $E'=\{t\in G:|P|>x^{-1/q}N_q\}$ has measure at most x, and Theorem 1.1 (for $x\le\frac1{20}$) or (1.3) gives $S\le e^{C\psi(x)n}x^{-1/q}N_q$. So $\int_I|P|^q\le2e^{Cq\psi(x)n}N_q^q$. Since $\frac1q<\frac{2a(n-1)}{\log(1/x)}\le C\psi(x)(n-1)$, the factor $2^{1/q}$ is at most $e^{C\psi(x)(n-1)}$, and $n\le2(n-1)$.
(In step 2, $|G|N_q^q+|E|S^q=N_q^q+|E|(S^q-N_q^q)$ and $S\ge N_q$.) For q = infinity this is Theorem 1.1. Read by me only.

## Appendix 2: proof of O7

Let $T_k=\binom{n+k-1}{n-1}$; then $T_k\le\min\{(e(1+\frac kn))^n,(e(1+\frac nk))^k\}$. As in the second part of the proof of Proposition 8.1, it is enough to find $k\ge1$ with $8C_*^2T_k^3\le\min\{e^{2\beta kn},e^{C/\beta}\}$: then $|P|\le e^{-\beta n}$ on $I\setminus E$ and $\sup_I|P|=1$ imply $|E|\ge e^{-C/\beta}$. Let $u=\beta n$, and let $U_0$, $C'$ be large absolute constants, $U_0$ chosen first.
- $u\le U_0$: let k be the smallest integer with $k\ge C'\beta^{-1}L$, $L=\log\frac{eU_0}u\ge1$. Then $\frac kn\le\frac{(C'+1)L}u$ and $\log T_k\le C(1+\log C')\,nL$, while $2\beta kn\ge2C'nL$. Moreover $nL=\beta^{-1}u\log\frac{eU_0}u\le U_0\beta^{-1}$.
- $u>U_0$, $n\le e^{1/\beta}$: let k be the smallest integer with $k\ge(\beta\log(eu))^{-1}$. Then $\frac nk\le u\log(eu)$, so $\log T_k\le k(C+2\log u)$, while $2\beta kn=2ku$. Moreover $k\le1+(\beta\log(eu))^{-1}$ and $\log u\le\log n\le\beta^{-1}$, so $\log T_k\le C\beta^{-1}$. Read by me only.

## How it was checked

1. Order: statement; Theorem 1.1 and Proposition 8.1; Theorem 1.3; Section 7; Sections 6, 5, 4, 3, 2; examples; literature; sheet. Every inequality was derived on paper from the printed hypotheses; then Lemma 4.1 and Lemma 5.1 a second time.
2. Points of STATUS.md, Section 3: all twelve were attacked; none gives a gap. In particular: M = M_j is the same number in the decay, the penalty and the loss; R(t) in Step 3 compares with |t-s| in all three cases, because X <= 2^l(C_3+16)DM also for l = j (second half of (4.1)) and for l = -1; no constant depends on n, J, P, the centre or rho; the number N+1 of critical steps includes j_*.
3. Own programs (in /tmp, not needed): constants (60 digits, 4000 random (beta, A)); Lemma 4.1, Steps 2-4 (60000 random admissible data, all cases); Lemma 5.1 with small parameters (5554 random sequences; the exceptional sets reach 53, 49, 17 percent of the bounds); Lemmas 2.1, 2.3, 2.5, (2.6); no violation.
4. Difficult examples: alternating search for bad pairs (P,E), n = 16 and 32, |E| = 0.1, 0.03, 0.01, ten systems of frequencies (clusters at one, two, three scales, Cantor sets 4^j, progressions, quadratic, lacunary) and six kinds of starting sets (end interval, middle, dust, logarithmic concentration, Cantor type). Never more than the polynomials: log T_{n-1}((1+x)/(1-x))/(n-1) per term. The only other effect found is that of Issue 1 (sums of independent exponentials, n about log(1/x)).
5. Sources opened: the problem page (2008, 2010) and the preprint of 1995 (Internet Archive, addresses with `id_` after the time stamp), Zhang v2, Friedland, Yu-Huang, Erdelyi 2017, Borwein-Erdelyi 2000, Lorch-Russell 1988 (Corollary 2.1: e^{3.2 n sqrt a}), abstract of Nazarov 2000; bibliographic data through Crossref. Not opened: Nazarov 1993 and 2000 (full text), Halasz 1983, Remez, Turan. Nazarov's Theorem 1.5 with 316 and exponent n-1 is confirmed by a conference talk of August 2026 and by Friedland's Corollary 1.3 (unspecified constant).
6. Formal points: first page, pdfauthor, acknowledgment sentence, no company names or e-mail addresses in paper and sheet beyond the sentences that the project uses on all sheets; three runs of pdflatex here: no warnings, text identical with main.pdf. The LaTeX blocks of Issues 1-6, C1 and C5 were inserted into a copy of main.tex; it compiles without warnings (16 pages). Reports of other readers on the paper were not read.
7. New search (three queries): no earlier result with B(0+) = 0 for all measurable sets and all real frequencies.

## Log of the checks
- [29 December 2026, 18:01 PT] Whole main.tex read once; line-by-line verification begins.
- [29 December 2026, 18:05 PT] First derivation from the end to the beginning finished (Theorem 1.1, Corollary 1.2, Theorem 1.3, Propositions 8.1 and 7.2, Lemmas 7.1, 5.1, 4.1, 3.1, 2.1-2.6): no gap found so far. Constants recomputed by hand. Next: independent numerical recomputation of the constants, stress tests, second hostile pass on Lemma 4.1 and Lemma 5.1, then literature and sheet.
- Source page: the Internet Archive answers 429 (too many requests) to this machine, as STATUS.md says; the quotation was compared with the copy in catalog/papers/W001.md and in paper/turan-small-sets (identical up to typesetting).
- [29 December 2026, 18:07 PT] Opened: Zhang arXiv:2607.10501v2 (Theorem 1.1, Section 3), Erdelyi arXiv:1602.02315 (Theorem 2.3), Friedland arXiv:2606.24823 (Theorem 1.2, Corollary 1.3), Yu-Huang arXiv:2607.17505 (Theorem 1.2). Bibliographic data of Yu-Huang, Friedland-Yomdin, Borwein-Erdelyi, Halasz, Erdelyi confirmed through Crossref.
- Preliminary issue list: (a) minor, Section 2.1 before Lemma 2.1: "contains ... the inequality of Zhang [Zh, Theorem 1.1]" is false for points far from the interval (Zhang: exp(4n arcosh x), Lemma 2.1: exp(C n sqrt a)); (b) minor, Section 1.2: "the right side of (1.4)" is ambiguous ((1.4) has two members on the right; the exact rate is the middle one, not 2 sqrt x), occurs twice; (c) cosmetic, Yu-Huang: the bound also contains the spread of the frequencies.
- [29 December 2026, 18:09 PT] Companion papers compared with Section 1.2: Theorems A, B of [Iv1], Corollary 1.4, Theorems 1.5, 1.7 of [Iv2], item (vii) of [Iv3] are described correctly (one detail of item (vii) in Section 9.2 still to be checked). Second derivation of Lemma 4.1 (all constants, l = -1, 0 <= l < j, l = j) and Lemma 5.1: no gap.
- [29 December 2026, 18:13 PT] Own programs (kept in /tmp, not needed by the paper): all inequalities between the constants of Section 2.5 checked with 60 digits for 4000 random (beta, A), beta from 1e-12 to 1, A from 2 to 2e6: no failure; equality cases are exactly the intended ones. Lemma 2.1 tested through Gram matrices (n up to 12, a from 0 to 3, polynomial-like, progression, random, multi-scale frequencies): quotient left/right at most 0.28. (2.6), Lemma 2.3 (300 random sums, zeros on the line included), Lemma 2.5: no violation.
- PDF read page by page: 15 pages, no "??", no overprint, metadata "Curated by Paata Ivanisvili", acknowledgment sentence present, no company names or e-mail addresses.
- [29 December 2026, 18:15 PT] Local search for bad pairs (P,E): n = 16, 32; |E| = 0.1, 0.03, 0.01; ten systems of frequencies (one, two, four clusters, clusters at scales 6^j, Cantor 4^j, progressions, quadratic, lacunary, mixed degrees) and six starting sets (end interval, middle, dust, logarithmic concentration, Cantor type); alternating optimisation of P (Lawson) and E (top level set). No pair beats the polynomials: the largest exponent per term is always log T_(n-1)((1+x)/(1-x))/(n-1); multi-scale systems give 30-70 percent of it. Consistent with the theorem (and with the order sqrt x).
- Sheet (new version) read completely; outline of the proof agrees with the paper. Detail: Section 9.2 of the paper says that the linear central bound is known "for sets X that keep away from the ends"; [Iv3, (vii)(b)] states it only for the middle fifth (its proof covers X in [-1/2,1/2]).
- [29 December 2026, 18:16 PT] Also opened: Lorch-Russell 1988 (scan; Corollary 2.1 on p. 302: factor 2^{-g n sqrt(a/d)} with g near 4.62 for large k_0, i.e. e^{3.2 n sqrt a} against e^{6 n sqrt a} of Halasz: the sentence in Section 1.2 is right), Borwein-Erdelyi 2000 (author's copy; statement at 0 for s in (0,1/2]: right). Not opened: Nazarov 1993 and 2000, Halasz 1983, Remez, Turan (not accessible from this machine).
- Constructor's text compared with Section 4: the paper merges the cases A <= D_1 M and A > D_1 M; the merged argument was derived again independently and is complete.
- [29 December 2026, 18:17 PT] Web search (three queries: small exceptional sets, sharp Remez for exponential sums, analogue of the complete version on an interval): no earlier result with B(0+) = 0 for all measurable E and all real frequencies found. The abstract of Nazarov 2000 (publisher's page) confirms the statement on the circle as quoted (mu(E) >= 1/3, 0 <= q <= 2).
- [29 December 2026, 18:24 PT] Blind reconstruction B (level 2) and constructor's text compared with the paper: no statement lost or strengthened without proof. Observation for an optional improvement: the proof of Theorem 1.3 gives C_q <= C(1+1/q) with an absolute C (so one constant for all q >= 1), and the case q = 0 (geometric means), which Nazarov's remark of 1995 includes, has even a linear rate by the geometric-mean form of (1.3). Both verified by hand.
- [29 December 2026, 18:25 PT] main.tex compiled here three times: no warning, no undefined reference, no overfull box, text identical with main.pdf. Sheet compiles without warnings. Programs of the integrator: check_constants and check_levels reproduce their output (except for the title line); check_tools needs more than 280 s and its comments use old numbers (Lemma 2.2, 2.4, Section 2.4 instead of Lemma 2.1, 2.3, Section 2.3).
- New minor point: Section 1.2 "The rates in these papers are better" is not true in the whole of these classes (for example [Iv2, Corollary 1.6] with a slowly decreasing psi, or m|E| tending to 0 slowly).
- [29 December 2026, 18:29 PT] Two more own tests: (1) Lemma 5.1 with small artificial parameters, 5554 random sequences: the three exceptional sets reach 53, 49 and 17 percent of the bounds of the proof, never more (so here the bounds are really exercised); (2) Lemma 4.1, Steps 2-4: 60000 random admissible (beta, A, n, j, M, X), all three cases l = -1, 0 <= l < j, l = j: (4.5), (4.6), (2.4), |t-s|+8R <= 2^{-j-2}r and <= C_beta R hold in every case.
- Sheet, outline of the proof: item (2) states the step lemma for every critical step, without the growth condition on the coarser levels ((4.1) of the paper); as written the sentence claims more than Lemma 4.1. The idea in Section 1.3 of the paper has the same omission (informal text).
- [29 December 2026, 18:32 PT] SOURCES OPENED AFTER ALL (Internet Archive, addresses with "id_" after the time stamp): the problem page (captures of 28 August 2008 and 16 June 2010, identical) and turan2.tex (capture of 22 March 2023). Both quotations in the paper are verbatim. BUT the preprint has two consequences for the text: (A) the inequality on the circle is true only for normalized norms over T\E (p = 1 is a counterexample as printed); (B) its second concluding remark (q = infinity: bounded quotient only if mu <= e^{-const n}) gives, for the function B of Corollary 1.2 (all n, no error term), the lower bound B(x) >= c/log(1/x), much larger than 2 sqrt x. So Theorem 1.1 is sharp up to (log log 1/x)^2 in the form in which it is stated. Proof (sums of independent exponentials, large deviations) is being checked now.
- [29 December 2026, 18:36 PT] Point (B) proved and checked: P = sum_{k<=n} exp(2 pi i N^k t), N large: sup_I|P| = n, |{|P| >= n/2}| <= 5 exp(-n/16) (independence in the limit and Hoeffding), so exp(B(x) n) >= 2 with n <= C log(1/x), i.e. B(x) >= c/log(1/x) for every B as in Corollary 1.2. Monte Carlo (n = 4,...,32; independent phases and exact lacunary arithmetic with N = 13): log 2 * log(1/x)/n = 0.17-0.18; the optimal threshold gives B(x) >= (0.208+o(1))/log(1/x). Better than 2 sqrt x for x below about 1e-4. No effect on B_infinity (n -> infinity). Point (A) proved: p = 1 (n = 1) and p = 1 + eps z (n = 2, q small) contradict the printed inequality; Nazarov's Section 2 proves it for normalized norms.
- [29 December 2026, 18:45 PT] Report assembled; all LaTeX blocks compiled in a copy; O1 and O7 proved (read by me only); second reading of the report; Issue 8 extended (the "expected bound" of the sheet is false for all n at once).
