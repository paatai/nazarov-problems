Curated by Paata Ivanisvili

# N203 (sample complexity of worst-case trace reconstruction): second deep reading, reader B

Started 21 December 2026, 22:35 PT; verdict on file 21 December 2026, 23:08 PT (small corrections of wording at 23:09 PT, still before the first report was opened). Sections 0-8 were written before the first report was opened. The comparison is in Section 9.

## 0. Verdict

| Source | Statement | Verdict |
|---|---|---|
| (1) lower bound, 42 pages | `T(n) >= n^{c log log n}` for every fixed `q in (0,1)`, every success probability `s in (0,1]`, every `c < 1/(4 log 2)`, all large `n` | **VALID.** Complete proof read line by line, every display recomputed. No gap and no repair needed. |
| (2) upper bound, 46 pages | `T(n) <= exp(p^{-7/3} (log_2 n)^C)` for every retention probability `p = 1-q in (0,1]`, `C` absolute | **VALID WITH FIXES.** Complete proof read line by line. All fixes are routine; they are written out in Section 4. |

Question of the sheet: "is T(n) bounded by a polynomial in n?" is answered: **no, for no fixed q in (0,1)**. "Determine the growth of T(n)" is answered only up to a quasipolynomial factor; the exact order stays open.

## 1. Sources, versions, reception

1. "Quantitative lower bounds for trace reconstruction", manuscript without named human authors, 24 September 2026, 42 pages, DOI 10.83295/x4x9-capg (registered 6 October 2026; the record states that automated tools were used). One version: PDF md5 dd72be93e07fb391c1ece0a733101865; PDF and TeX are identical in all states of the public repository from 6 October to 20 December 2026; the DOI record has only v1.
2. A. Burudgunte, P. Valiant, H. Wang, "Quasipolynomial trace reconstruction", arXiv:2607.04073v1 (5 July 2026), the only version; PDF md5 34021c1887c751cee568a36594ce0196, TeX md5 12e9caa0e3d67d067ba008c4deea30cc.

Search on 21 December 2026 (web, arXiv listing, DOI record, issue pages of the public repositories): no later version, erratum, withdrawal or objection for either source. No published independent human check of (1) was found. A machine-checked formalization of the statements of (1) is public; it was not used here.

## 2. Match with the question

Theorem 1.1 of (1), verbatim: "Fix s in (0,1] and 0 < c < 1/(4 log 2). Along every sequence of instances (n,q) with n -> infinity, q in (0,1), and q^3 log n -> infinity, T_{q,s}(n) >= n^{c log(q^3 log n)} eventually. All logarithms are natural. In particular, for each fixed deletion probability q in (0,1) and fixed positive success probability s, the required sample number is n^{Omega(log log n)}." Here `T_{q,s}(n)` is "the least nonnegative integer m for which an estimator, given n,q and m independent complete traces, recovers every x in {0,1}^n with probability at least s" (randomized estimators allowed).

Theorem 43 of (2), verbatim: "There exists a constant c>0 such that for any retention probability p>0, trace reconstruction on n>1 bit strings can be done from e^{p^{-7/3}(log_2 n)^c} traces." (Success probability 2/3, Definition 2.)

| Item of the sheet | Source |
|---|---|
| `T(n,q,delta)`, success `>= 1-delta` for every `x` | (1) with `s = 1-delta`: every `delta in (0,1)`. (2): success 2/3; repetition and a plurality vote give `1-delta` at the cost of a factor `O(log(1/delta))`. |
| Strings of length exactly `n` | (1): yes, for every large integer `n`; both words are padded with the same known tail. (2): yes. |
| All `q in (0,1)` | (1): yes, also `q < 1/2` and `q` near 1. The construction runs at `min(q,1/2)`; for `q > 1/2` extra deletion of the trace (data processing) transfers the bound. (2): every `q < 1`. |
| Dependence of `c` on `q` | (1): none. Every `c < 1/(4 log 2) = 0.3607` works for every `q`; only the threshold `n_0(q,s,c)` depends on `q`. (2): `C` is absolute, `q` enters through `(1-q)^{-7/3}`. |
| "bounded by a polynomial?" | No, for every fixed `q in (0,1)`. |
| "Determine the growth" | Open between `n^{c log log n}` and `exp((log n)^C)`: `log T(n)` lies between a multiple of `(log n)(log log n)` and a power of `log n`. |

## 3. Source (1): what was checked

"Recomputed" means that I redid the computation myself while reading.

| Item | Verdict | What was checked |
|---|---|---|
| Distances, channel reduction (1.3) | VALID | `TV <= H <= sqrt(2 TV)`, `H^2 <= chi^2`, tensorization; `(1-delta)(1-(q-delta)/(1-delta)) = 1-q`; `log(delta^3 log n) = log(q^3 log n)+O(1)` with error at most `log 8`. |
| Lemma 2.1 (scale margins) | VALID | Product of the contraction factors: `prod a_0(b_i) >= 2^{-BD}(1-2^{-3B-100})`, so `log N_0 >= c_B Lambda H^zeta`. All later "`N^{o(eps)}`" terms are uniform in the level, since each is a quantity `<= C (D+1)^h Lambda` divided by `eps log N_0`. |
| Lemma 3.1 (multilinear moments) | VALID | Scalar inequality with constant 3: for `t|v| <= |b|` the moment is `<= 1+(e-2)t^2(v/b)^2`; otherwise triangle inequality. Induction over variables gives even `(C t)^{r/2} h^r`. Only centering and a `t`-th moment are used. |
| Lemma 3.2 (lifting overlap) | VALID | Tail count is an integer; flags are independent of labels; given flags and visible labels the outputs have one law; total variation of adjacent hypergeometric laws equals `max t(v)p_m(v)` (log-concavity); total cost `O(1/sqrt(C omega))`. Numerically, `C omega = 60` gives 0.177, uniformly in `omega` and `P`. |
| Paired hiding | VALID | `omega^2 U x U` lies below both product laws; the flag is independent of the bit; hence the bit is fair given "hidden" and both outputs. |
| Lemma 3.3 (clipping) | VALID | `(2 N_i^{-rho})^{r_i} <= Delta^{1000}`; mass under the second law by Cauchy-Schwarz; factor `2^{r_i-1}` disappears after the `r_i`-th root; the margin `.01` absorbs the constant 3. |
| Proposition 4.1 (seed) | VALID | See the next five rows. Word lengths, unique parsing, exact projection, `X = K/2+O(J+1)`; exact enumeration in rational arithmetic confirms the projection to the trace law and expansion (4.3) for small cases. |
| Lemma 4.2 (rank kernel) | VALID | Kernel formula, elimination of the largest gap, tilting bound for `P(Bin=Bin')` (also when the two gaps are very different), sum over both tuples. Computation for all `1 <= r <= u` in 30 cases: the maximum over `r` of the normalized `r`-th root stays between 0.45 and 1.57. |
| Common mass of `W_0^k`, `W_0^{k+1}` | VALID | Second moment `exp(C delta^{-3})`, Paley-Zygmund, positive correlation of increasing events, count overlap `exp(-C delta^{-3})`. This is where the condition `q^3 log n -> infinity` comes from (`omega = exp(-C delta^{-3})`). |
| Lemma 4.3 (finite differences) | VALID | Power of `delta` is `-(2v'+r)`; length powers recomputed by Parseval. Ratios to the bound are stable for `m = 20,...,160`. |
| Lemma 4.4, signed arrays | VALID | Near-orthogonality of different tag tuples (regions of radius `m/8`, discarded part `exp(-c m/K)`), gap sums, multiplier norms. `T^b = 1+b^2V+bD` is exact for `b in {-1,0,1}`; only odd numbers of `D` survive. |
| Seed exponents | VALID | Nonlinear term `N^{-9/4+4 eta} = N^{-2.234}`, singleton `N^{-3.394}`, comparison with the pure word `N^{-1.49}`. Direct computation of the degree-2 array: at fixed `K` the nonlinear part decays like `m^{-4}` as predicted (ratio 525 to 597, saturating). |
| Section 5, sizes | VALID | All identities for `a_j`, `kappa_j`; `t_j`, `J` between `N^{eps-o(eps)}` and `O(N^eps)`; `S_b in [N/2,N]`; count bound `C^{2Bi+M_B}`. |
| Lemma 5.2, Lemma 5.3, bound (5.13) for depth-two blocks | VALID | Replacement cost `(h_j+1) L H^2`; margins `a_0 d-a_1 = .05`, `2a_0 d = 1.10`, `a_0 d >= 1+2.2*2^{-B}` before corrections of order `eps d`; single-window comparison recomputed. |
| Section 6.1-6.2 (layout) | VALID | Prefix formula, plateau of the global offset for `T/4 < u <= 3T/4`, integrality and nonnegativity of fillers. Program test with words built letter by letter: all 961 fitting layouts of depth 2 and 3 agree exactly; with windows that are too small 590 of 600 layouts fail, so the test has power. |
| Lemma 6.1 (projection) | VALID | Hoeffding exponent `2kappa_j-kappa_{j+1}-eps = eps`; on the fit event no motif leaves its window and all side pieces are pure, also across unit boundaries. |
| Section 6.4 (hidden bits after the report) | VALID | The surrogate uses pure side laws for every orientation, hence one law of `D_0`; hidden bits stay independent and fair. The fit event is never conditioned on. |
| Lemma 7.1, high degrees | VALID | At most `L prod_{j>=2} T_j` negative leaves; `lambda_d > 0` for both phases (exact check). |
| Lemma 7.1, parity expansion | VALID | Recursion recomputed. Independent brute-force test in an idealized model with uniform offsets: all coefficients of degree `< 2^b` vanish exactly (`b = 2,3`), degree `2^b` survives. |
| Singleton terms | VALID | `H_I` occurs in no other relative argument; conditional on all other bits the factor is `sigma*pi`; `eps s_* >= 100(d_D+r_*+B+10)` pays for all label sums. |
| Forced subtree, anchor sums (7.8)-(7.15) | VALID | Extra leaves cost `L` each at fixed bits, extra vertices `(prod_{j>=2}T_j)^e`; joint kernel bounded without assuming independence of siblings; recursion over levels. For a depth-2 block the sum times `T_2^{1/2} t_1` is constant (0.105 to 0.111), so the gain is exactly as claimed. |
| Exponent gain and closure | VALID | `eps/2+sum 2^{b-j-1}(kappa_{j+1}/2+eps)+2^b a_0 d > d'+.03`. All exponent inequalities of Sections 2, 5, 7 were checked in exact rational arithmetic for `B = 2,...,6` at every level up to `D = 2000`. |
| Lemma 8.1, Theorem 1.2 | VALID | Error `sqrt(m n^{-d_D})+2mn(D+1)Delta`; `d_D -> infinity`. |
| Theorem 1.1 | VALID | `d_D = alpha log(delta^3 log n)+O_B(1)` with `alpha > c_+ > c`; two-point bound; for small `s`, `g` independent gadgets with `(2/3)^g < s`: the posterior factorizes, so the optimal joint success is the product. |

External facts used in (1): Stirling, Chernoff-Hoeffding, Parseval, Paley-Zygmund, positive correlation of increasing functions of independent real variables, zero of order `s` of the sign polynomial at 1. All are textbook facts or proved in the text. No cited theorem of the trace-reconstruction literature is used as a black box. The numerical tests above are sanity checks only; the proof uses no computation.

## 4. Source (2): what was checked, and the repairs

| Item | Verdict | What was checked |
|---|---|---|
| Lemma 5 (shift by a binomial) | VALID | Coupling; convention that invalid positions give 0. |
| Lemmas 6-8 | not used | Motivation and quotation only. |
| Lemma 9 (three-point linearity) | VALID | All counting steps; final error `(12 gamma-7)delta`. |
| Lemmas 10-12 | VALID | Angle bound `(pi/2)D/m`; total error `0.25 tau+0.603 tau < tau`. For frequencies outside `S` the conclusion is trivial since both values are `< tau/2`. |
| Lemma 13 (abrupt start) | VALID | Convexity on the annulus, location of `z_0`, harmonic measure of a strip of width `2u` (rederived), Markov step. |
| Lemma 14, Lemma 15 | VALID WITH FIXES | R1. `|1-p+pe^{i xi}| <= e^{-p xi^2/5}` checked. |
| Corollary 16 | VALID | Uses nonnegativity of the sequences; constant `1.8*0.75 >= 1`. |
| Lemmas 17-23 | VALID | Union of queried positions, decomposition at the first `j` bits, support, generating function, projection formula. |
| Lemma 24 | VALID WITH FIXES | R2. Wrap-around case recomputed (angle `>= pi/3-1/6`, constant `0.2592 >= 1/4`); 4 million random tests, no violation. |
| Lemma 25 | VALID | Harmonic measure of a symmetric arc is at most 1/2 for all angles `>= eps`. |
| Lemmas 26, 27 | VALID WITH FIXES | R3 (rounding); the sign of `xi` in one inversion formula and the symbol `N` in one sum are misprints. |
| Lemmas 28-32, Corollary 33 | VALID | All constants (`0.7`, `1.3`, `e^3`, `300`, `2.5`, `9`, `11`). |
| Lemma 34 | VALID | Convolution on the circle. |
| Lemma 35 | VALID WITH FIXES | R4 (product of two terms). Tail `e^{-1.49(I_+ +sigma)}`; number of statistics. |
| Lemmas 37-39, Proposition 36 | VALID WITH FIXES | R3; one sign (see Misprints). Order of constants `c, c', c'', c_f, R`: no circularity. `R' >= 12c'' R^{1.2}`. |
| Fact 40 | VALID | Compared with Borwein-Erdelyi, Indiana Univ. Math. J. 46 (1997), Corollary 3.2: complex coefficients, `|a_0| = 1`, `|a_j| <= 1`, arc of length `a`. |
| Lemmas 41, 42 (base case) | VALID | Both tails; the terms `C'/p` are at most `C' d^{1/3}p^{-1/3}/4` because `p >= 8d^{-1/2}`. |
| Theorem 43 | VALID WITH FIXES | R3. Compatibility of input and output of the induction step; `b = ceil(log_{1.1} log_2 n)` steps; padding with zeros on the left is simulated; passage from pairs to all strings with `O(n)` more traces. |
| Lemmas 44-46 | VALID | For `m >= 2`, which is all that is used. |

**R1 (Lemma 15, passage to discrete frequencies).** Let `T = R^2 gamma/pi`. The lemma gives at least `.95T-(3R+1)` good integers, while the interval contains up to `T+1` integers. For `R >= 250` one has `3R+1 <= .032T` and `T >= 2R`, so the number is at least `.918T >= .9(T+1)`.

**R2 (Lemma 24, no wrap-around).** The text says that each of the three vectors has argument of size at most `|xi|+tau`; this alone does not bound the argument of the sum if `|xi| > pi/2`. Let `xi >= 0` and `eta = xi-3 arg(y)`, `|eta| <= tau/3` by Lemma 23. The three arguments are `(xi-eta)/3`, `(2xi+eta)/3`, `xi`. They lie in `[-tau/9, xi+tau/9]` and differ by at most `2pi/3+tau/9 < pi`. So the vectors lie in a cone of opening less than `pi`, and the sum has its argument in the same interval.

**R3 (integers).** Take `w` on `{ceil(.6Rp),...,floor(1.4Rp)}` with smoothing length `ceil(.3Rp)`: the sum stays `<= 1/2`, and `w = 1/(Rp)` on `[.91Rp,1.09Rp]`, which suffices. Shift by `floor(Rp)`: the condition on `l` has slack at least `R^{.1} log(2Rp)/(4 sqrt p) > 1`, because `tau` is replaced by `tau/(2Rp)`. In Lemma 26 use smoothing length `floor(2I_-/3)`; the bound changes by a factor below 1.07. Take for `R'` the largest integer `<= c''R^2p/log(1/tau)` with the parity of `R`, so that `R_next = (R+R')/2` is an integer. All these factors are absorbed by the powers of `tau`.

**R4 (Lemma 35, two factors).** The remark "one may use an empty third statistic" does not give the upper bound for the support of `A`: bits kept only by the third trace are not counted. The other proposal of the text, a two-trace version, works. Put `P_2 = 1-(1-p)^2 in [p,2p]`. Lemmas 17-22 hold with two traces, with support `min(j_1,j_2) <= j <= j_1+j_2`. The analogue of Lemma 24: let `xi_1+xi_2 = xi` mod `2pi`, `|xi| <= pi`, `y = e^{i xi_1}+e^{i xi_2} = ±|y|e^{i xi/2}`, `z = ((1-p)y+pe^{i xi})/(2-p)`. With the sign `+`, both vectors have arguments between 0 and `xi`, and `|arg z| <= |xi|`. With the sign `-`, the angle between them is `pi-|xi|/2 >= pi/2`, so `|z|^2 <= (4(1-p)^2+p^2)/(2-p)^2 = 1-4p(1-p)/(2-p)^2 <= 1-3p/4`, and `|z| <= 1-3p/8 <= 1-tau/4`. Then Lemmas 26 and 27 follow word for word with `lambda = 2I_+ +j_1+j_2`.

**Misprints.** `bin(n,j,p)` must have the exponent `n-j`; the base constant is written once with `2(C^*)^2` and once with `(2C^*)^2` (both are large enough); in Lemma 38, Conclusion 2, the exponent in the definition of `A(j)` has the wrong sign (the absolute value of the sum is the same, since all other factors are real).

## 5. Weakest points, and why they hold

1. **The seed of (1) must have exponent above 2.** Depth-two blocks need `d/4 > 1/2`. The earlier pairs (`n^{3/2}`) would not start the induction. The new seed changes the position of the defect in many periods with Thue-Morse signs, which removes all first-order terms; what remains has exponent `9/4-4 eta`. This was recomputed and confirmed by direct computation of the arrays.
2. **Fairness of the hidden bits after everything else is reported.** It rests on the common part `omega^2 U x U` and on using pure side laws also for layouts that do not fit. Conditioning happens only afterwards, on an event of probability `1-o(Delta)`.
3. **The gain 1/4 per halving of the exponent.** It comes from the offset shared by two siblings and must be used jointly for both. The bound (7.12) does this correctly, and the depth-2 computation shows that it is sharp.
4. **The number of scales grows like log log n.** Constants do not accumulate: the overlap returns to `2/3-o(1)` in every block, the copy counts grow by `C^{2B}` per block, in total `exp(O(D Lambda)) = N_0^{o(eps)}`, and the projection error is additive per unit length.
5. **In (2), nothing may be lost in the smoothing-deconvolution step except constants.** Corollary 33 loses only a constant in the radius, so `tau' = tau^{c_f}` with universal `c_f`, and `log log n` steps give a power of `log n`.

## 6. Attempts to refute the lower bound

- Strings at edit distance `k` can be distinguished with `n^{O(k)}` traces (Sima-Bruck, arXiv:2102.05372). No contradiction: the hard pair has unboundedly many changes, at most `exp(O((log log n)^3))`, while the exponent is `O(log log n)`.
- Polynomial upper bounds for small deletion rates need `q <= n^{-1/3-eps}` (arXiv:2012.02844), outside `q^3 log n -> infinity`.
- Upper bounds `exp(C n^{1/5} log^5 n)` (Chase) and Theorem 43 of (2) are far above `n^{c log log n}`. The structure agrees: (2) uses `log log n` squarings of the window and triples the order of the statistic each time; in (1) each squaring of the length doubles the number of factors of the old score that must be used.
- Lower bounds: `n^{5/4}/sqrt(log n)` (Holden-Lyons) and `n^{3/2}/log^7 n` (Chase) are improved. The seed alone gives `n^{2.2}` for large `n`. For moderate `n` the formula is weak: at `q = 1/2` it exceeds the exponent `3/2` only for `n > e^{512}`.
- Average case: by Proposition 4.1 of Holden-Lyons (hypothesis checked, its proof not repeated), (1) gives a lower bound `(log n)^{c log log log n}` for random strings, consistent with the upper bound `exp(O~(log^{1/5} n))` (Rubinstein, arXiv:2207.11489; quoted, not checked).

## 7. What was not checked

The two companion manuscripts that claim `exp(O(log^3 n (log log n)^6))` traces (5 October 2026), the machine-checked formalization, and the running-time remarks in (2).

## 8. Proposed text for the sheet

```
\item \textbf{The polynomial question: the answer is no} (preprint; proof checked independently twice by this project).
A manuscript without named human authors \cite{QLB} (24 Sep 2026) proves: for every fixed $q\in(0,1)$, every $\delta\in(0,1)$ and
every $c<1/(4\log2)$, $T(n)\ge n^{c\log\log n}$ for all $n\ge n_0(q,\delta,c)$. So $T(n)$ is not bounded by a polynomial for any $q$.
\item \textbf{Quasipolynomial upper bound} (preprint; proof checked independently twice by this project, with routine repairs) \cite{BVW}:
$T(n)\le\exp\bigl((1-q)^{-7/3}(\log_2n)^{C}\bigr)$ for every $q<1$, success probability $2/3$, with $C$ absolute.
\item \textbf{What remains open.} The order of growth: $\log T(n)$ lies between a multiple of $(\log n)\log\log n$ and a power of $\log n$.

\bibitem{QLB} \emph{Quantitative lower bounds for trace reconstruction}, manuscript without named human authors, 24 Sep 2026, DOI 10.83295/x4x9-capg.
\bibitem{BVW} A.~Burudgunte, P.~Valiant, H.~Wang, \emph{Quasipolynomial trace reconstruction}, arXiv:2607.04073v1 (5 Jul 2026).
```

Suggested status of the sheet: PARTIALLY SOLVED. The question about polynomial growth is solved (answer: no; preprint, two independent readings); the order of growth is open.

These lines replace the item "Claims only in ... preprints (not counted)" of the sheet. That item also needs a correction of fact: there are three manuscripts of this family, not two. The one of 24 September 2026 contains the lower bound; the two of 5 October 2026 contain only upper bounds.

## 9. Comparison with the first report

The first report was opened at 23:09 PT on 21 December 2026, after the verdict above was on file.

**Agreement.** The two reports agree in substance on every item: (1) has no gap and needs no repair; (2) is complete up to the same routine repairs (two factors in Lemma 35, integers and the parity of `R'`, frequencies outside `S` in Lemma 12). Both answer the question about polynomial growth with "no", and both leave the order of growth open. Both find that everything in (1) rests on the seed exponent being above 2.

**Independent numbers agree.** The leading degree-4 sum of a depth-2 block, normalized by `J^{-1/2}(T_2 t_1)^{-1/2}t_1^{-1/2}`, is 1.98 to 2.03 in the first report and 2.00 to 2.08 with my program. Both find the predicted decay `m^{-4}` (at fixed `K`) of the second-order seed array.

**Differences.**
- Labels only: the first report marks Lemmas 15, 24, 27 and Theorem 43 as valid and mentions the needed remark in the text; I count them as "valid with fixes" and write the fixes out (R1-R3). For Lemma 12 it is the other way round.
- The first report lists the wrong sign in Lemma 38, Conclusion 2. I had passed over it as harmless while reading; I checked it again and added it to the misprints.
- The first report gives its own short proof of the arc bound (Fact 40); I compared the hypotheses with the original paper instead.
- The first report has extra numerical tests on genuine traces (pairs of Holden-Lyons and of Chase, all pairs with `n <= 13`). I did not repeat them. I have extra tests of the layout, of the vanishing below degree `2^b`, and exact checks of all exponents.
- The first report also contains one reading of the companion manuscript with the bound `exp(O(log^3 n (log log n)^6))` and finds no gap. I did not read that manuscript. So this better upper bound has only one reading, and the sheet should not use it yet.

**Changes after the comparison:** separate row for Lemma 34, the sign in Lemma 38, the words "independently twice" for (2) in Section 8, the overall status in one line, and the remark on the number of manuscripts. No verdict was changed.


---

# Part 2. The upper bound exp(O((log n)³(log log n)⁶)): second complete reading (22 December 2026)

Part 1 above is the report of another reader on the lower bound and on the first quasipolynomial bound; I did not change it. Part 2 is by a reader who had not seen Part 1, the first report (`deep_check_N203_A.md`) or any other file of this project on this manuscript when Sections 10 to 16 were written (verdict on file: 02:50 PT). The comparison is in Section 17.

## 10. Source and verdict

*A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction*, manuscript without named human authors, 5 October 2026, version 1, DOI 10.83295/argy-99np, 15 pages (one page of summary, 14 pages of text). Read: the TeX file of the text (md5 911049984866d60293bcba3df7efc9cf, identical with the file that is public today) and the PDF (md5 cdb4c686dcddd6e9715ac9c24980dd1f). The text has one theorem and no numbered lemmas; the proof is complete and self-contained.

**Theorem 1 (verbatim, formulas restored).** "For integer n ≥ 2 and 0 < p ≤ 1, worst-case trace reconstruction of binary strings is possible in this channel with at most exp(O(p⁻¹(log n)³(1+log log(2n))⁶)) traces, with an absolute constant. Write q = 1−p. More finely, when q > 0, setting 𝒳 = 1 + log n/(1+log(1/q)), the logarithm of the required sample budget is at most O(p⁻¹(log n)𝒳²(1+log 𝒳)⁶) with an absolute constant. In particular for fixed ε > 0 and 0 ≤ q ≤ n^{−ε} the number of traces can be polynomial in n [...]. The same asymptotic bounds also suffice for strings with general symbols [...]. This concerns sample complexity, not computational efficiency."

**Verdict: VALID.** I checked every step and recomputed every estimate. I found no gap and no error; no repair is needed.

## 11. Table

Notation of the manuscript: ℓ_* = 1+log(1/q), b = ⌈log₂(1+log n/ℓ_*)⌉, L_h = 2^{b−h}, M_h = 4^{b−h}, D = 10¹⁴, a_{h+1} = t_h = DqL_h a_h², R_h = Dq(h+1)²M_h a_h², B_j = 10¹⁰⁰ℓ_*8^j(b+1)³, f(u) = e^{u²/20}. A *probe* is a sum over increasing tuples of positions with bit tests, some gaps fixed to be 1 ("exact") and damped complex weights ("masks") on the other gaps; H is the difference of its generating functions for the two words, in powers of the last position minus d, where d is the first place of disagreement.

| Step | Verdict | What I checked |
|---|---|---|
| Reductions: bounded n, p < 1/n, q < 1/n; padding by n zeros | VALID | Waiting for a full trace costs exp(O(1/p)), exp(O(p⁻¹log n)), O(1). Doubling n changes 𝒳 and log n by bounded factors |
| Parameters | VALID | With v_h = DqL_h a_h: v_{h+1} = v_h²/2, so a_b = D⁻¹(q/2)^{2^b−1}e^{−10¹⁶·2^b} ≤ e^{−10¹⁶}/n. log(1/a_h) ≤ 10¹⁸(b+2^h)ℓ_*. ℓ_*(b+1) → ∞ uniformly, since ℓ_*2^b ≥ log n. Hence log Z_j+log Z_{j+1}+log(1/a_j)+log(1/t_j) ≤ 10⁻⁶⁰B_j |
| Bound Z_j for the coefficients | VALID | Every loose gap is damped by at least e^{−εa_jΔ}; at most 4^j masks, each bounded by 2; at most 4^j−1 loose gaps |
| Start (j = 0): a word of length 2P_0 without a period < P_0 | VALID | If both one-letter extensions had short periods p₁, p₂, the common part (length 2P_0−1 ≥ p₁+p₂) would have the period gcd(p₁,p₂), and two positions would have to carry different last letters. H = ±(1−ηz^u+Σ_{m≥P_0}c_mz^m); harmonic measure of the arc is ≥ c·a_0/v; loss O(b²) = o(B_0) |
| Smooth cut-off v(m), arrays f_x, f_y, polynomial J | VALID | 1−v is a Poisson tail, ≤ e^{−2E} for m ≤ 3E/a; log Y ≤ 10⁻⁸E; \|J\| ≤ 2 on the circle, \|J\| ≥ e^{−1.0005E} at the pivot |
| 𝒢+Q ≤ 1.003 | VALID | Poisson's inequality for log\|J_⋄\| at the pivot; the density in x = φ/a is ≥ (1−2a)/(π(1+(x−v₀)²)); the deficit is nonnegative on the whole circle; Riemann sums: O(H_*) intervals, error O(H_*h) = o(1) |
| Table of S, M, J_* and the inequalities for T_lim | VALID | Recomputed in interval arithmetic for w = 1,…,5; the smallest margin is 0.29 (w = 3: 7.228 against 6.937) |
| Weight of vertex covers ≥ M | VALID | Rounding with one uniform threshold; on a path the best cover is one of the two parity classes, because the weights decrease outwards; Poisson summation gives ½−(2/π)arctan e^{−π/d'}. Compared with exact dynamic programming: the bound holds in all cases |
| Witness s and reference pairs | VALID | Q ≥ (T_0−2R)(J_*−2𝒢/T_0); the minimum over 𝒢 is T_0[J_*−(1+2J_*/M)²M/16] > 1.004. A pair with g-sum > R for all pairs of shift j would give a cover lighter than M |
| Phase argument: some product of 2, 3 or 4 factors differs by more than e^{−6B} | VALID | Section 12 |
| Expansion into merged probes; number of order types | VALID | The type determines the merged tuple, and every increasing tuple with the merged exact gaps occurs. log P = O(4^j b) = o(B). k' ≤ 4k, A' ≤ 4A, masks of level h: ≤ 4·4^{j−h−1}. Each loose gap is covered by an old mask or by the new one. Tested by enumeration (578 types) |
| Fourier expansion, (1)–(3) | VALID | Section 13 |
| Next pivot: B → 8B | VALID | Section 13 |
| Compactification (4)–(6) | VALID | Section 14 |
| End of the induction, (7), (8) | VALID | Section 15 |
| Interpolation (9), statistic T, sample size | VALID | Section 15 |
| General symbols | VALID | p⁻¹log(12n) samples show every symbol of the word with probability ≥ 11/12; each pair is projected to bits at its first disagreement; the union bound over ≤ nⁿ rivals costs a factor O(log n) in the sample size |
| Comparison with Burudgunte, Valiant and Wang | correct | Their Theorem 43 has p^{−7/3}(log₂n)^c with an unspecified c; the proof uses ⌈log_{1.1}log₂n⌉ steps and 3^{−b}min(p,¼), so that proof gives no c below (7/3)log_{1.1}3 = 26.9 |

## 12. The phase argument, re-derived

Let F, G be the transforms of the two arrays on the grid of angles alh. Put m_l = max(|F(l)|,|G(l)|) = e^{−g_lE}, |F(l)−G(l)| = 2m_le^{−q_lE}, and suppose that all products over 2, 3 or 4 indices in the window with |Σl_i| ≤ 1 agree up to Λ = e^{−6B}, B = fE.
1. The pair (l,−l) gives ||F(l)|−|G(l)|| ≤ Λ/m_l. If 2g_l < T_0 = 6f−0.1, then Λ/m_l² ≤ e^{−0.1E}, so both moduli are ≥ m_l/2 and U(l) = arg F(l)−arg G(l) is defined.
2. For j = 0,…,s let (e_j,e_j+j) be a pair with g-sum ≤ R = 𝒢/M, and d_j = U(e_j+j)−U(e_j). The four indices e_j+j, −e_j, −(e_{j−1}+j−1), e_{j−1} have the sum 1, so |d_j−d_{j−1}| ≤ 100Λe^{2RE}. As d_0 = 0, |d_s| ≤ 100NΛe^{2RE}.
3. The three indices e_s+s, −e_s, −s have the sum 0, so |U(s)−d_s| ≤ 100Λe^{(R+g_s)E}.
4. Hence |F(s)−G(s)|/m_s ≤ Λ/m_s²+100Λ(e^{(R+g_s)E}+Ne^{2RE}). By the choice of the witness, 2R+q_s < T_0 and 2g_s+q_s < T_0, so the sum is at most (100N+101)e^{−0.1E}e^{−q_sE}, and log N ≤ 10⁻⁸E. This is less than e^{−q_sE}, against |F(s)−G(s)|/m_s = 2e^{−q_sE}.

A shift of one array against the other does not change products with Σl_i = 0; it changes those with Σl_i = ±1 by a factor e^{±2πi·shift/N}. So the sums ±1 are needed, and the factor 1/N is harmless because log N = o(E).

## 13. Fourier expansion and the next pivot

With z = (Y−ḡ)√r/σ and ρ = tσ/√r one gets formula (2) by completing the square and shifting the contour by −iu'. I confirmed (2) by direct integration with 80 digits (relative error below 10⁻⁵⁸ in 20 random cases). From |p_ℓ(w)| ≤ ζ^{−ℓ}e^{ζ|w|²/2} and Σ_s|(X−iu')/√r−d_s|² = X²+u'²+𝒬/σ² follows (3). As g_r = 0, 𝒬 ≥ rḡ²/(r−1), and the total exponent is at most
(2.4B/(2(1−ζ)r))((1+rε)²(r−1)+1)+rℓlog(1/ζ)+O(1) ≤ 1.20009B for r = 2, 3, 4. This gives (1).

The damping e^{−tY} thus costs e^{1.203B}. The part |ω+θ_sum| > 5t contributes at most e^{(1.2031−7.470)B} = e^{−6.267B}. If every merged probe with |u| ≤ 5 failed the target e^{−8B/f(u)}, the rest would contribute at most
e^{1.203B}·C√B·max_u exp(−B(8e^{−u²/20}+0.3(1−ζ)v²)) ≤ e^{(1.203−7.4+o(1))B},
because min_x(7.8e^{−x}+6x) = 6(1+log 1.3) = 7.574. Both are o(e^{−6B}), also after multiplication by the number P = e^{o(B)} of types. So some merged probe reaches the target with B_{j+1} = 8B_j. The new phases satisfy |θ_s| ≤ 10⁴a_j, as required for masks.

## 14. Compactification

(5): for g_s ≤ W/2, 1−U ≤ 2e^{−RW/8} and RW ≥ H_0B; for some g_s > W/2, 𝒬 ≥ W²/(4r) and W²/σ² = (H_0²/2.4)B. (6): for g = x−iy the exponent in (2) changes by O(t|y|+|y|²/σ²) and Re 𝒬(x−iy) = 𝒬(x)−𝒬(y); the Gaussian cut-off gives e^{y²/(2τ²)}. With R²τ² = RW, W/τ = √(RW), τ²/σ² ≤ H_0/2.4 and t ≤ R all terms are absorbed, and y = τ²λ/(2C_5) gives |Ĵ(λ)| ≤ τ^{d'}exp(C_5RW−τ²|λ|²/(4C_5)). So the mass beyond |λ| = C_3R is ≤ exp(C_5RW−cC_3²RW) and the total mass is ≤ exp(C_2RW), RW = H_0(R/t)B. The constants do not depend on the stage, since each mask is built once and then only copied. Test for r = 2, ℓ = 0 with the closed form of the transform (B = 2, H_0 = 60): the error is e^{−16B} for C_3 = 4 and e^{−27B} for C_3 = 6.

## 15. End of the proof

*(7).* At most 4^{j−h−1} masks of level h, R_h/t_h = (h+1)²2^{b−h}: Σ_h4^{j−h−1}(h+1)²2^{b−h}·8^h(b+1)³ ≤ 8^b(b+1)³Σ_{h<b}(h+1)² = O(8^b(b+1)⁶).
*(8).* For a loose gap with z* = e^{−η+iφ}: η = ΣR_h > 0, the frequencies from the representation add up to ≤ Cη, and (Σβ)² ≤ ηΣ(10⁴a_h)²/R_h = O(η/q), because there are at most 3·4^{j−h−1} ≤ M_h coverings of level h. So (1−|z*|²)/|1−z*|² ≥ c_0q.
*(9).* z_e(ς) is the image of α_eς+iδ_e under the inverse Cayley transform. For exact gaps 1/(1−|z_e|) ≤ |1+ς|²/(2Re ς) ≤ |1+ς|² for Re ς ≥ ½. So |G| ≤ 2 on the strip ½ ≤ Re ς ≤ S = 4/(pc_0), and the three-lines theorem with the weight ½/(S−½) at ς = 1 gives the factor p⁻¹. On the right line all arguments lie in the disc |y−q| ≤ p, by 1/κ(uv) ≤ 1/κ(u)+1/κ(v).
*Statistic.* E_xT−E_yT = p^kz_0^{d−k+1}Π_{loose}z_e^{−1}G(ς). I confirmed this identity, |T| ≤ 1 and |λ_e| ≤ 1 by complete enumeration of all deletion patterns for 25 random configurations (n = 8, k = 3; relative error below 10⁻¹³). Since k = O(8^b), the gap is ≥ exp(−O(p⁻¹ℓ_*8^b(b+1)⁶)). Hoeffding's inequality and the union bound over fewer than 2ⁿ rivals finish the proof; 2^b ≤ 2𝒳 and ℓ_*𝒳 ≤ 1+2log n give the form in the theorem.

## 16. Weakest points; attempts to refute; provenance

1. *Accumulation of constants over log log n steps.* Everything that is lost at a step is charged to B_j, which grows exactly by the factor 8, or is o(B_j) uniformly. The masks are not re-estimated later, so no constant is raised to the power b.
2. *The factor 8.* Two exponents must exceed 6+1.2031 = 7.2031: the minimum of 8e^{−u²/20}+0.3(1−ζ)v² for |u| ≤ 5, |u−v| < 0.01, which is at least 7.69, and the tail exponent 7.47 (worst case r = 4). The margins are 0.49B and 0.26B; the remaining errors are o(B).
3. *The table.* The contradiction 1.004 against 1.003 is numerical. It holds in interval arithmetic with room; the constants 1.0006 and 1.0025 before it are asymptotic and are reached because B_0 → ∞.
4. *Exact gaps.* A probe of order k = O(8^b) with fixed gaps cannot be estimated from traces directly. The interpolation in ς relaxes the exact and the loose gaps at the same time; the normalisation (1+ς)^{−2(k−A)} costs only O(8^b).
5. *Small q.* For q near 1/n the induction has a single step (b = 1) and B_0 is of order log n; all estimates remain uniform. For q ≤ n^{−ε} the bound is polynomial.

*Attempts to refute.* (a) Lower bounds: n^{c log log n} for fixed q (Part 1) and Ω̃(n^{3/2}) are far below the bound. (b) The lower bound exp(Ω(n^{1/3})) for single-bit statistics does not apply, because T tests O((log n)³) bits. (c) For p → 0 the bound contains e^{1/p}; it is not claimed to be sharp. (d) The limiting case of two shifted arrays is discussed in Section 12.

*Not used:* any formalization or computation. The only numerical input of the proof is the table with five rows.

*Provenance.* Manuscript without named human authors; automated assistance is disclosed. Not refereed. Version 1 is the only version (registry entry of 31 October 2026, date of issue 6 October 2026); the public files have not changed since 6 October 2026. A machine-checked formalization exists only for the lower bound of the same family. On 22 December 2026 I found no erratum, no objection and no published human check of this manuscript.

## 17. Comparison with the first report (opened after the verdict)

The verdict in Section 10 was on file at 02:50 PT. Only then did I open `deep_check_N203_A.md`, Section 10. **The verdicts agree in all nine parts: no gap, no repair.** The numbers agree too: minimum 7.574 of the exponent for the next pivot, tail exponent 7.47, base constant below 1.203B (1.2002B there, 1.2001B here), all five rows of the table. Differences without consequence: the first report tested the product inequality for κ at 10⁶ random points; I tested the vertex-cover bound, the final identity for the statistic T (25 cases by complete enumeration), formula (2) and the compactification. The status under the project's rule is now: complete proof read independently twice, no gap. This supersedes the two remarks in Part 1 (Sections 7 and 9) that this bound had only one reading and should not be used.

## 18. The companion with the algorithm: first complete reading

*Uniform quasipolynomial-time trace reconstruction*, manuscript without named human authors, 5 October 2026, version 1, DOI 10.83295/wutv-gb4e, 29 pages; automated assistance disclosed, not refereed. I read all sections with proofs (TeX sources; PDF md5 f69078be61b3b9ab551ffb272f3d2bdb). Theorem 1 (shortened): for rational p there is one randomized machine that requests at most ⌈exp(C p⁻¹(log n)𝒳²(1+log 𝒳)⁶)⌉ traces, returns every x ∈ {0,1}ⁿ with probability ≥ 2/3, and halts within (n + L + number of traces)^c bit operations; L is the binary length of p.

**Verdict: VALID (one reading; I found no gap).** The proof is self-contained and does not use the manuscript of Sections 10–17.

| Part | What was checked |
| --- | --- |
| Moment arrays of order 2D that fix a wrong prefix; Δ[P] = E[P] − P(x) | \|m_J\| ≤ 1; positivity on polynomials of degree ≤ D; Δ vanishes on monomials before the place d |
| Gaussian window, interior signal, ∫Λ dμ ≤ 1.001E | tilting identity, both tails, Cauchy density as the lift of the Poisson kernel |
| Cauchy matching | the unused density is (2/r)τ(1−τ²)cos a/(1−2τ²cos 2a+τ⁴) ≥ 0, τ = e^{−π/r}; covered mass 1−(4/π)arctan τ ≥ 0.739 for r ≤ 2 (also numerically) |
| Frequencies | mass 0.4211 > 0.418, so 2.40E; pairs 2·1.001/0.733 = 2.7313 < 2.74 |
| Gram chain | \|⟨v_J,v_0⟩−1\| ≤ 2J²ξ; the chain has neighbours with total frequency ≤ b; 7.94−2·2.75 = 2.44 > 2.40 |
| Bent Gaussian contour | with ρ = 1/2.002 one has 4ρ² = 0.998 < 1, so the quadratic form stays negative; s′ = b+ρ\|Ω\|, \|Ω\| ≤ 2.002s′; identity tested numerically for one and two factors |
| Interleavings | every merged gap is crossed; distinct edges for distinct gaps (nonzero determinant); H_{f′} ≤ H_f⁴(1+1/b)³ |
| Scales | S_h ≤ 1/n after ⌈log₂Y⌉+H steps; the cost of a step, O(4^j(j+A_0)), is absorbed because 4 < 7.98 |
| Products of parameters | a ≥ γ min(\|θ\|, D_*θ²) for each factor and at most D_* factors give Re((1+z)/(1−z)) ≥ cγ (Cauchy–Schwarz; 3·10⁵ random tests) |
| Transfer to traces | (∏Z_r)G(u) = p^kF(Z), Z_r = q+pu_r (tested by enumeration, n = 7, k ≤ 3); half-plane Re w ≥ q/p; left boundary, division by (2+v)^{2k}, weight 1/(2R+1) |
| Decoder | Chebyshev: failure ≤ 1/32; a correct prefix has slack ζ/8 (mixture with independent uniform signs), a wrong one is infeasible; relaxation steps gain λ²/2 each; exact rational test of positivity; integer parameters |

The new idea is the use of positivity: the evaluation at a second word y is replaced by any positive moment functional that fixes a wrong prefix. This replaces the phase argument of Section 12 and makes the test computable (semidefinite feasibility of polylogarithmic degree). If the functional is the evaluation at y, one gets **a second, different proof of the upper bound for T(n)**.

**Remark (mine; not stated in either manuscript).** The estimates of the companion give more than its theorem. With Y ≤ 2𝒳, the logarithm of the inverse separation is at most C p⁻¹(log n)Y^{t+α−1}(1+log Y) + C p⁻¹(log n)Y², where t+α = log₂7.98+0.001 < 2.998. So the factor 1+log Y is absorbed, and the bound is C p⁻¹(log n)𝒳². The number D_* of tested bits is at most CY², so the union bound has the same size. Hence exp(O(p⁻¹(log n)𝒳²)) traces suffice, that is **log T(n) ≤ C_q (log n)³ for fixed q**, without a power of log log n. (The manuscript displays the bound with 1+log Y and then replaces it by the weaker budget of its theorem.) This needs a second reader before the sheet uses it.

## 19. Match with the question, status, text for the sheet

*Question* (Nazarov–Peres, p. 1): "Given δ>0, how many samples are needed so that there is a choice of X̂ that satisfies P_x[X̂=x] ≥ 1−δ for every x ∈ {0,1}ⁿ?" The deletion probability q and δ are fixed; the question is the growth of T(n) = T(n,q,δ).

- *Answered (no):* is T(n) polynomial? T(n) ≥ n^{c log log n} for every fixed q, δ ∈ (0,1), every c < 1/(4 log 2) and large n (Part 1).
- *Answered up to a power:* log T(n) ≤ C_q (log n)³(log log n)⁶ (Theorem 1; it gives success probability 2/3, and a smaller δ costs a factor O(log(1/δ)) by repetition and plurality vote).
- *Open:* the order of log T(n) between (log n) log log n and (log n)³(log log n)⁶.

**Status: PARTIALLY SOLVED** (unchanged). Text for the sheet:

> *Literature status: PARTIALLY SOLVED.* T(n) is not bounded by a polynomial in n, for any fixed q ∈ (0,1) [QLB], but log T(n) ≤ C_q (log n)³(log log n)⁶ for large n [UB1]; the first quasipolynomial bound is due to Burudgunte, Valiant and Wang [BVW]. All three texts are unrefereed; each proof was checked independently twice by this project.
> **Theorem** ([UB1, Theorem 1]). There is an absolute constant C such that for 0 ≤ q < 1 and n ≥ 2 every x ∈ {0,1}ⁿ can be recovered with probability ≥ 2/3 from exp(C(1−q)⁻¹(log n)³(1+log log(2n))⁶) traces.
> *Open:* the order of growth of log T(n).

[QLB] *Quantitative lower bounds for trace reconstruction*, manuscript without named human authors, 24 September 2026, DOI 10.83295/x4x9-capg. [BVW] A. Burudgunte, P. Valiant, H. Wang, *Quasipolynomial trace reconstruction*, arXiv:2607.04073v1. [UB1] *A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction*, manuscript without named human authors, 5 October 2026, DOI 10.83295/argy-99np. [UB2] *Uniform quasipolynomial-time trace reconstruction*, same kind, DOI 10.83295/wutv-gb4e.

*Reception, 22 December 2026:* an arXiv query (three search strings, newest first) shows no later paper on the worst-case problem; arXiv:2607.04073 is still at version 1.

*Final version of Part 2: 03:09 PT, 22 December 2026.*
