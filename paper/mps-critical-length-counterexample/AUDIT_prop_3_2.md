Curated by Paata Ivanisvili

# Referee report on Proposition 3.2 ("Gaps close to one", Section 3.6)

## Verdict: VALID

Parts (a) and (b) are true. The printed proof is complete and correct, and every printed constant holds. I derived all of them again, including Lemmas 2.1, 2.2 and 3.1 and the proof of Theorem 1.3.

One sentence **outside** the proposition claims more than the proposition gives: the text after Question 5.3 includes the case Q = 1, which is not covered. It must be corrected (F1 in Section 7). F2-F6 are optional wording.

## 1. The modified block

L even, n >= 1, 0 < b <= 1/2, r >= 1 an integer, P = L+r-b, t = tau - 1/2, y = P tau + b/2.

**Kernel.** With mu(s) = min{n, n^-3 s^-4} we have |D_n(y)| <= mu(2y) on (0,1/2], int_0^oo mu = 1 + 1/3, int_0^oo s mu = 1/n, int_{2 eta}^oo mu <= 1/(24 (n eta)^3). This gives Lemma 2.1 as printed: 4/3, 4n/3, pi/(2n), 1/(24 (n eta)^3).

**Product formula.** (iP+l)/2 = (i(L+r)+l)/2 - ib/2 and L is even, so e(-(iP+l)/2) = (-1)^{ir+l} e(ib/2). The signs cancel exactly, and h(t) = sum_i c_i e(iy) * sum_l e(l tau) = D_n(y) E(tau).

**Symmetry.** y(1-tau) = (L+r) - y(tau), and L+r is an integer. |D_n| is even with period 1 and |E(1-tau)| = |E(tau)|. So |h|, |u| and |v| are exactly symmetric under tau -> 1-tau.

**Range of y.** y runs from b/2 to L+r-b/2. The integers 0 and L+r, where |E| is about L at the end points, are missed by b/2 on both sides. The integers 1,...,L+r-1 are passed.

**Bound for E''** (cut at r pi/2). L tau = y - b/2 - (r-b) tau, so |sin pi L tau| <= |sin pi y| + pi b/2 + r pi tau. Dividing by sin(pi tau) >= 2 tau gives |E| <= (|sin pi y| + pi b/2)/(2 tau) + r pi/2. Hence |E''| <= (|sin pi y| + pi b/2)/(2 tau) for 0 < tau <= 1/2, the same bound as for r = 1.

**u.** int|u|^2 <= (r^2 pi^2/4) * (L+r)/P * 4n/3. Here (L+r)/P <= 6/5, because L+r >= 3 and b <= 1/2. The result is (2 pi^2/5) r^2 n = 3.948 r^2 n < 4 r^2 n.

**v, end piece 0 <= tau <= 1/(2P).** |E''| <= L <= P, and y lies in [b/2, b/2+1/2], which is contained in [b/2, 1-b/2] because b <= 1/2. The contribution is at most 1/(3 (nb)^3).

**v, 1/(2P) <= tau <= 1/2.**
- On U_m we have 1/(2 tau) <= P/(2m-1), and y runs through one period. The contribution of U_m is at most (1/(2m-1)) (pi/(2n) + 2 pi b/3) <= (2 pi/3)(b+1/n)/(2m-1).
- Covering: with M' = floor((L+r)/2), the right end of U_{M'} is (L+r)/(2P) if L+r is odd and (L+r+1)/(2P) if L+r is even. Both are >= 1/2.
- Sum: sum_{m<=M'} 1/(2m-1) <= 1 + (1/2) log(L+r) <= 2 log(L+r), because L+r >= 3 > e^{2/3}.

**Total.** int|v| <= 2 [1/(3(nb)^3) + (4 pi/3)(b+1/n) log(L+r)], and 8 pi/3 = 8.378 < 9. This is the printed bound.

**Extreme cases.** L=2, r=1, b=1/2, n=1: P = 5/2, (L+r)/P = 6/5 exactly, and U_1 = [1/5,3/5] covers [1/5,1/2]. For r >= 2L/pi the cut is at least L, so v = 0 and u = h. No case needs a separate argument.

## 2. Gaps, ranks, constants, order of the choices

| Item | Derived | Printed |
|---|---|---|
| gap between two runs | (i+1)P - (iP+L-1) = r+1-b | same |
| after r-1 additional points | 1 + (1-b)/r < 1 + 1/r <= 1+delta | same |
| gap between two blocks | R_{k+1} - (R_{k+1}-1) = 1 | not repeated in the proof (F2) |
| elements of a block | (4n-3)L + (4n-4)(r-1) <= 4n(L+r-1) <= 8nL, as r <= 2^{k_0} <= L | same |
| rank in block k | <= sum_{i<=k} 8 n_i 2^i <= 16 n_k L_k | gives M/16 |
| moduli of block k in f | n_k^-1 * n_k L_k = L_k (additional ones: 0) | same |
| u-part, suitable signs | (sum n_k^-2 * 4 r^2 n_k)^{1/2} = 2 r M^{1/2} | same |
| v-part | log(L_k+r) <= 2k, so 9[2*(3/2)alpha + alpha/4] = 29.25 alpha | 32 alpha M |
| quotient | (16/M)(2 r M^{1/2} + 32 alpha M) | 32 r M^{-1/2} + 512 alpha |

The additional points lie strictly inside the gaps between the runs, so nothing coincides. All frequencies are rational. Zero coefficients are allowed, because Theorem 1.1 asks only for "not all zero".

**Order of the choices.** delta, then r >= 1/delta, then k_0 with 2^{k_0} >= r, then alpha with 512 alpha <= eps/2 (independent of r), then K, then the signs. For fixed r, k_0, alpha we have M >= (alpha^2/2) log((K+1)/k_0), which tends to infinity with K. There is no circularity.

## 3. Part (b)

The proof of Theorem 1.3 uses only the statement of Theorem 1.1, for the value eps = 2^{-nu}/(N_{nu-1}+1). Part (a) gives this for every eps and with delta = 1/nu. The additional frequencies are counted in N_nu and in the ranks, and N_{nu-1}+j <= (N_{nu-1}+1) j holds for them as well. The gaps inside f_nu lie in [1, 1+1/nu], and the gap between f_{nu-1} and f_nu is 1. So the gaps of the whole sequence tend to 1. They are also < 2 for nu = 1.

## 4. The known objection does not apply

**The objection is right for half jumps.** Take two runs of L/2 per period P = L+1-b, the second one shifted by theta = (1-b)/2 and multiplied by a factor w (its phase at t = -1/2 included). Then h = D_n(y) E_B(tau) with

E_B(tau) = E_{L/2}(tau) * (1 + w e((L/2+theta) tau)), and L/2+theta = P/2 exactly.

- Near tau = 0, at y = m: |E_B| is about |1-w|/(pi tau) for odd m, and bounded by O(1 + b/tau) for even m.
- Near tau = 1, at the m'-th integer from the right: |E_B| is about |1+w|/(pi(1-tau)) for odd m', because e(theta) is close to -1.
- |1-w| + |1+w| >= 2 for every complex w. So no choice of the coefficients repairs both ends. With w = 1 the left end is good, and the right end has the term 2/(pi(1-tau)) at every second lattice point. It adds about (2/(3 pi)) log L to the integral.

**It does not apply to Proposition 3.2,** for these reasons.

1. The additional frequencies have the coefficient 0, so they do not occur in h. They only change the ranks, by a factor of at most 2.
2. The function h has one run per period, and P = -b mod 1. From run to run the residue makes a full turn less b, not a half turn. At **every** lattice point near tau = 0 we have |E| = |sin pi(b/2+(r-b)tau)|/sin(pi tau) <= (pi b/2)/(2 tau) + r pi/2. By the exact symmetry of Section 1 the same holds near tau = 1. A term of order 1/(1-tau) without the factor b does not occur.
3. The price of the longer gap r+1-b is only the bounded term r pi/2. It goes into u and costs the factor r^2, with r fixed before K.

The zeros are not essential either. If the additional frequencies get coefficients g_s (-1)^{ir} c_i with |g_s| <= 1, then E changes by a function of modulus at most r-1, which can be put into u. The objection needs intermediate runs whose length grows with L.

## 5. Numerical tests

Programs: `check_block.py`, `check_sum.py`, `growth.py`, `check_halfjump.py`, `check_uses.py`. Full output: `numerics.txt`. Violations: 0.

**Exact arithmetic.** 1248 parameter sets (L <= 32, r = 1..11, 50, 101, n <= 5, b = 1/2, 1/3, 1/7, 1/100). The gaps, distinctness, number of elements, sum of the moduli, covering, harmonic sum and (L+r)/P <= 6/5 are all as claimed.

**Direct sums over the lists,** 21 parameter sets with L = 2..64. The largest |h - D_n E| is 3e-10 (rounding). Examples:

| L, r, n, b | int abs(u)^2 | 4r^2 n | end pieces of v, left / right | bound | rest of v, left / right | bound |
|---|---|---|---|---|---|---|
| 2, 1, 1, 1/2 | 1.580 | 4 | 0.0601 / 0.0601 | 2.667 | 0.0003 / 0.0003 | 6.90 |
| 16, 2, 8, 1/4 | 11.11 | 128 | 0.0010 / 0.0010 | 0.042 | 0.0334 / 0.0334 | 4.54 |
| 16, 3, 8, 1/4 | 16.23 | 288 | 0.0008 / 0.0008 | 0.042 | 0.0124 / 0.0124 | 4.63 |
| 64, 2, 12, 1/6 | 17.34 | 192 | 0.0011 / 0.0011 | 0.042 | 0.0664 / 0.0664 | 4.39 |
| 64, 3, 12, 1/6 | 25.70 | 432 | 0.0010 / 0.0010 | 0.042 | 0.0491 / 0.0491 | 4.40 |

The pointwise bound for E'' holds everywhere, and each single U_m uses at most 13% of its bound.

**Whole sums f** (r = 1/delta = 2, 3, 5; two to four blocks; up to 1752 frequencies; all signs). Gaps < 1+1/r, ranks <= 16 n_k L_k, the bound M/16 and the bound 2rM^{1/2} + 32 alpha M all hold. The quotients themselves are 1.6 to 2.9. They cannot be small in this range, because the bound needs a large M, and M is only of the order alpha^2 log K. So the tests confirm the lemmas; they do not show the smallness directly.

**Growth,** L = 2^k, b = alpha/k, n = ceil(k/alpha^2):

| r, alpha | quantity | k=10 | k=40 | k=100 | k=900 | limit (heuristic) |
|---|---|---|---|---|---|---|
| 2, 1/2 | int abs(u)^2 / n | 1.237 | 1.064 | 1.010 | 0.967 | (151/315) r = 0.959 |
| 2, 1/2 | int abs(v) / alpha | 0.19 | 0.37 | 0.42 | 0.46 | (2/3) log 2 = 0.462 |
| 3, 1/4 | int abs(u)^2 / n | 1.698 | 1.531 | 1.482 | 1.445 | 1.438 |
| 3, 1/4 | int abs(v) / alpha | 0.11 | 0.35 | 0.41 | 0.46 | 0.462 |

So int|u|^2 is of the order rn (the factor r^2 in the paper is not sharp, but it is harmless), and int|v| is of the order alpha, uniformly in k.

**Half jumps against Proposition 3.2** (same gaps 1 and 1+(1-b)/2; excess over the cut in [0,1/2] / [1/2,1]):

| block | L=8 | L=16 | L=32 | L=64 |
|---|---|---|---|---|
| Prop. 3.2, r=2 | 0.0005 / 0.0005 | 0.0026 / 0.0026 | 0.0196 / 0.0196 | 0.0418 / 0.0418 |
| half jumps | 0.0006 / 0.2096 | 0.0008 / 0.3409 | 0.0013 / 0.4834 | 0.0155 / 0.6273 |

For half jumps with L = 2^k, b = 1/(4k), the right end grows from 0.33 (k=4) to 2.08 (k=16). The slope in log L is 0.2119; the prediction is 2/(3 pi) = 0.2122. The block of the proposition stays below 0.03 at each end for k <= 16 and below 0.058 for k = 900.

## 6. The uses of the proposition

- **Last sentence of Section 3.6: right.** The first half is (a); with delta_nu = min(delta, 1/nu) in (b) it is even true for one infinite sequence. The second half is the theorem of McGehee, Pigno and Smith after a translation. F4 is a more precise version.
- **Section 1.2, both places: right.**
- **Section 4, answer to Question 9.4(b): right,** by (a) with delta = G-1. The preceding sentence on (4), (7), (8) is right too: the condition lambda_j - lambda_1 <= Qj holds with Q = 1+delta.
- **Text after Question 5.3: right only for Q > 1.** The question allows Q >= 1. For Q > 1 take delta <= Q-1. For Q = 1 the condition lambda_j - lambda_1 <= j forces sum(gap - 1) <= 1. In the proposition every block has sum(gap - 1) = (4n_k-4)(1-b_k) >= 6, so its sequences are not admissible (with r = 10 the condition fails first at j = 43). I do not know the answer for Q = 1. F1 is needed.
- **Abstract: right,** but see F5. With gaps in [1,1+delta] the constant C has to depend on delta.

## 7. Wording problems and replacements

Each old text occurs exactly once in `main.tex`. A temporary copy with all six replacements compiles without errors or overfull boxes (`check_fixes.py`).

### F1 (needed), after Question 5.3

Old:
```latex
Without a condition on the residues it is no, even if all gaps are close to $1$, by Proposition~\ref{prop:gaps}.
```
New (the second sentence is optional):
```latex
Without a condition on the residues it is no for every $Q>1$, even if all gaps are close to $1$, by Proposition~\ref{prop:gaps}(a) with $\delta\le Q-1$. The case $Q=1$ is not covered: then $\sum_{j<N}(\lambda_{j+1}-\lambda_j-1)\le1$, and the residues go around the circle at most once, which is not so in our examples.
```

### F2 (optional), proof of (a): start of the sum and distance of the blocks

R_k is defined from R_1 = 0 with the old P_k, k_0 = 0 is not excluded for r = 1 (b_0 is not defined), and the gap between the blocks is not mentioned.

Old:
```latex
with $P_k=L_k+r-b_k$, and only for $k_0\le k\le K$, where $2^{k_0}\ge r$. The $k$-th block has
```
New:
```latex
with $P_k=L_k+r-b_k$ and $R_{k_0}=0$, and only for $k_0\le k\le K$, where $k_0\ge1$ and $2^{k_0}\ge r$. As before, the gap between consecutive blocks is $1$. The $k$-th block has
```

### F3 (optional), proof of (a): "the rest of the proof"

In the last step of the old proof the sum runs over m <= L/2, so there L+r replaces L and not L+1.

Old:
```latex
The rest of the proof of Lemma~\ref{lem:block}(b), with $L+r$ in place of $L+1$, gives $h=u+v$ with
```
New:
```latex
We have $\frac{L+r}P\le\frac65$ and $\sum_{m\le(L+r)/2}\frac1{2m-1}\le1+\frac12\log(L+r)\le2\log(L+r)$. The rest of the proof of Lemma~\ref{lem:block}(b), with $L+r$ in place of $L+1$, gives $h=u+v$ with
```

### F4 (optional), last sentence of Section 3.6

A single finite sequence always has a positive constant, so the order of the quantifiers should be visible.

Old:
```latex
So \eqref{eq:mps} fails with every constant for sequences whose gaps are as close to $1$ as we like, although it is true if all gaps are equal to $1$.
```
New:
```latex
So for every $\delta>0$ there is no $c>0$ such that \eqref{eq:mps} holds for all finite sequences with all gaps in $[1,1+\delta]$, although \eqref{eq:mps} is true if all gaps are equal to $1$.
```

### F5 (optional), abstract

The sentence follows the one on gaps in [1,1+delta] and can be read as if C were independent of delta. That is false: for fixed N and delta -> 0 the gaps tend to 1, and one would get the bound C(log log N)^{-1/4} for N consecutive integers. For large N this contradicts (1.1) for integers.

Old:
```latex
With $N$ frequencies the quotient can be made as small as $C(\log\log N)^{-1/4}$.
```
New:
```latex
With $N$ frequencies and gaps in $[1,2)$ the quotient can be made as small as $C(\log\log N)^{-1/4}$ with an absolute constant $C$.
```

### F6 (optional), proof of (a): the coefficients 0

This answers the objection of Section 4 and the question whether zero coefficients are essential.

Old:
```latex
by $r-1$ additional frequencies, which get the coefficient $0$.
```
New:
```latex
by $r-1$ additional frequencies, which get the coefficient $0$. (They do not occur in $h$ and change only the ranks. At the end one can replace these coefficients by small numbers different from $0$, because both sides of \eqref{eq:mps} depend continuously on the coefficients.)
```

## 8. Not checked

- The companion papers [Iv] and [Iv2] are not in the folder. I could not compare the wording and the numbers of Question 9.4(b), Theorem 1.11 and the other results quoted from them.
- Theorem 1.2, the second example (Section 3.5) and the statements on the literature were not part of this task.
