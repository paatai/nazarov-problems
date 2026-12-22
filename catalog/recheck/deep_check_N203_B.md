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
