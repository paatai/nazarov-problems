Curated by Paata Ivanisvili

# Second check: N040 (and N038), the bound Fav(K_n) <= C log^A(n+2)/n

Independent second check of the literature hit of batch A of the second sweep. Done on Monday 21 December 2026, 21:10–21:30 PT, read-only. The preprint, its TeX source and all scripts were kept in `/tmp`. The whole proof was read line by line **before** batch A's skeleton was opened. Sections 1–6 were written first; the comparison is in Section 7.

## Verdict: the proof is complete and correct

- **Proof read, no gap.** Every lemma, proposition and displayed estimate of Sections 1.2–1.4 and 2–7 of the preprint was checked. I found no mathematical gap. The terse places are listed in Section 4 with the missing details.
- **N040 is answered: yes.** Theorem 1.1 gives `Fav(K_n) <= C_p n^{-p}` for every `p < 1`, and the problem asks for one `p > 1/4`.
- **N038 is answered in part.** With the refereed lower bound `c log n/n` of Bateman and Volberg, `Fav(K_n) = n^{-1+o(1)}`, so the exponent is `p = 1`. The exact order (the power of the logarithm, between `1` and `A`) stays open; the exact asymptotics are still only claimed (Peng–Tang–Zheng).
- **Provenance.** Two human authors, the second one an established analyst with a long refereed record in this field. Unrefereed, one version, one day old, no reaction yet. The authors disclose in detail that an AI tool helped to develop the argument, to calculate, to write and to formalize an earlier version, and they take full responsibility. The proof is an ordinary readable text of about 30 pages. No step refers to a computation, to a computer certificate or to the formalization.
- **Suggested status.** Mathematically I would record N040 as SOLVED (preprint) and N038 as PARTIALLY SOLVED (preprint: exponent `1`). The project's policy treats "claims made only in AI-assisted unrefereed preprints" as UNCLEAR. This case differs from the earlier ones in the policy's own terms (established authors, readable proof, two independent line-by-line checks without a gap), but it is a decision for the coordinator. The sheet should mention the disclosed AI assistance either way.

## 1. The claim checked

- C. Marshall, I. Uriarte-Tuero, *The Favard Length of the Four-Corner Cantor Set*, arXiv:2612.32861v1 [math.CA; math.CO, math.MG], submitted 20 December 2026, 64 pages. Record DOI 10.48550/arXiv.2612.32861. The proof is on pp. 11–41; the rest is introduction, a history of the project, and the bibliography.
- **Theorem 1.1.** There are absolute constants `A, C > 0` with `Fav(K_N) <= C log^A(N+2)/N` for every `N >= 1`.
- Normalization: `C_0 = [0,1/3]`, `C_N = (C_{N-1} + {0,1})/4`, `K_N = C_N x C_N`, `Fav(A) = (1/pi) int_0^pi H^1(pi_theta(A)) d theta`.

## 2. The argument in my own words

Notation: `t` = tangent of the direction, `L_N(t) = |C_N + t C_N|`, `J = [1/4,1]`, `E = {t in J : L_N(t) > 6/K}`. The goal is `|E| <= (K/N) log^{O(1)} N` (Proposition 1.4); summing over dyadic `K` gives Theorem 1.1.
1. *Stopping.* Stop dividing a square when its projection first meets a stack of height `2K`. The counting function `g_t` of the stopped family has `||g_t||_2^2 <= C K` for every `t`, because the parent of a stopped square is not marked. For `t in E` a self-similarity argument shows that few squares are stopped in the first `n = N/log^{O(1)}N` generations: `p(t) <= 1/log^2 N` up to a constant. (The older proofs needed a bound for the unstopped function and lost powers of `K` here.)
2. *Salem's trick with a modified Riesz product.* The test weight `V_t` is a product of `M ~ log^{13} N` pairs of factors `1 + (1-a) cos`, `a = log^{-12} N`, so its value at the origin is smaller than the natural one by the factor `N^{-20}`, and its Fourier transform is still non-negative. A gap of `s` factors, `S = 4^s`, is left out.
3. *Angular transfer (the main new estimate).* In `L^1(dt)`, the product `P_2(tx)` may be replaced by its mean `1` against `P_1(x)`, with an error `C log(2+S)/S` that does not depend on the number of factors. The set `E` enters only at the end, so nothing about `E` is needed.
4. *Lower bound.* On a set of frequencies `U(t)` that carries at least `1/log N` of the mass, the modified product is at most `S log^{O(1)} N` times every partial canonical product. Restricting to the cells of the line that do not meet early stopped squares costs only `|E|/log^2 N`, because the two main terms carry the same constant.
5. *Upper bound.* On good cells only squares stopped after generation `j` differ between `f_{n,t}` and `g_t`. The Fourier transform of the descendants of a stopped square cancels against the corresponding factors, and the remaining factor `4^{r-k}` is compensated by the count of neighbours. Averaging over `j` gives the factor `1/n`.
6. The result is `|E| <= log^{O(1)} N (1/S + K S |E|/N)`; the choice `S ~ (N/(K|E|))^{1/2}` finishes the proof.

## 3. Verdict on every lemma

Numbers are those of arXiv v1. "Correct" means: I redid the computation, with all constants uniform in `K, S, k, j, t`.

| Item | Content | Verdict |
|---|---|---|
| Reduction of Theorem 1.1 to Prop. 1.4 (pp. 11–12) | symmetries, `t = tan theta`, dyadic sum over `K`; near the axis `L_N(4^{-h}t) <= 2^{-h} L_{N-h}(t)` | Correct |
| Reduction of Prop. 1.4 to (1.4) (p. 12) | choice of `S`; `1 <= S <= N/K` because `K/N <= |E| <= 1` | Correct |
| Lemma 2.3 | at most `16K` neighbours of a word with unmarked parent; `||g_t||_2^2 <= 32K/l_t` | Correct (closed intervals of equal length; for `r = 1` the empty word is unmarked and `F_0 = 1 < 2K`) |
| Lemma 2.4 | `p(t) <= 2n log K/N` for `t in E` | Correct. `floor(N/n) >= N/(2n)`; the covering argument gives (2.2), and `L_N > 6/K`, `l_t <= 2/3` leave `(1-p)^{a_0} > 6/K` |
| Lemma 2.5 | discarded cells have mass `<= C p(t)`; a good cell has mass `<= C K 4^{-j}` | Correct, with `31 p(t)` and `C <= 9` |
| End of Section 2.4 | for fixed `h`, the average over `j` of `p_{j+h}` is at most `p/#J` | Correct |
| (3.1) | `4^k |mu^_{k,t}(4^k z)|^2 = R_k(z) R_k(tz)` | Correct |
| Lemma 3.1 | mean one, `int_I P <= 2 sqrt|I|`, push-forward under `x -> 4^h x` | Correct |
| (3.3) | `V_pk/B <= 1/(S (N+2)^{20})` | Correct |
| Section 3.2 | the weights `omega` and `chi`; decay `exp(-c|w|^{1/2})` | Correct |
| (3.6) | `U_0/T <= d^2`, tail `<= exp(-c m^2)`; here `m ~ log^{13} N`, so the tail beats every power of `B N = 4^m N` | Correct |
| (3.8) and the lower bound for the factors `i > m` of `Psi` | `n - k > m`, `|z| <= B/2` | Correct |
| Lemma 3.3 | window identity | Correct (Plancherel in the cell position; also checked numerically to 10 digits) |
| Lemma 3.4 | stability of `A_l`, `Psi`, `Q_t` under shifts `<= d^2` | Correct. `|w_a'|/w_a <= C a^{-1/2}` everywhere |
| Section 3.4 | (3.11)–(3.14) imply (1.4) | Correct. `M_all` is finite, `KS <= N`, `N^{-10} <= 1/S` |
| (4.2) | digit counts, exponents `1/2` and `gamma = log_4(3/2) < 1/3` | Correct |
| Proposition 4.1 | angular transfer, error `log(2+S)/S` | Correct; see Section 4, item 1 |
| Lemma 4.2 | `||F_W||_1 <= C W^{-delta}`, `delta = (1-3 gamma)/4` | Correct; see Section 4, item 2 |
| (4.9), (4.10) | Wiener algebra version; version with `e((a+bt)x)` kept | Correct. `|Sn+a+bt| >= S|n|/3` for `n != 0`, `|a|,|b| <= S/3`, `t <= 1` |
| (5.3), (5.4) | total mass; reduction to one coordinate, also for `Y = tX` by `v = 1/t` (Jacobian `1/v`) | Correct |
| Section 5.2, (5.5) | cross terms vanish, diagonal terms `O(a^{6/5})`, so the loss is `log^{-7/5} N` | Correct |
| (5.6), (5.7), (5.8) | the gap: upper bound for `Z_s` by Markov, keeps the fraction `c/log N`; lower bounds for all `Z_p` by blocks of length `H ~ log log N` | Correct. The constant is `sqrt2 rho = cos(pi/8)` |
| Proposition 5.1 | one set `U_-(t)`, `U_+(t)` for all `k` and all cuts `l <= m` | Correct. Kept mass `c|E|/log N` against discarded mass `C|E|/log^{7/5} N` |
| (3.11), Section 6.1 | lower bound for all cells | Correct |
| Lemma 6.1 | radial replacement, `b^{-1} log^2(2+b)` | Correct. The partition `eta(y) = sum_D theta(y/D)` telescopes; (4.10) is used with gap `D`, `D = 1` included |
| Lemma 6.2 | `int_I int_J R_h(y) R_h(ty) <= C(b+h+1)` | Correct |
| Lemma 6.3 | `D <= D_can`, `int_E D_can <= |E| + log^{O(1)}/S` | Correct |
| (6.5) | Salem's trick on good cells, constant `c_chi - C xi` | Correct |
| (6.6) | all cells away from the origin, constant `c_chi` | Correct. The equality of the two constants is essential, and it holds |
| (6.7) | neighbourhood of the origin | Correct |
| (3.13), Section 6.5 | error of the product representation | Correct |
| (7.2)–(7.4) | decomposition along first marks | Correct |
| (7.5), (7.6) | row estimate with the neighbour count | Correct; see Section 4, item 5 |
| (7.8) | cost of a first mark at distance `l = r - k`, in both cases `l > m`, `l <= m` | Correct |
| Proposition 7.1 | summation over `r` and `j`; the term with `g_t` by disjointness of the frequency ranges | Correct |
| Remark 3.2, Formalization, Diary | not used in the proof | – |

## 4. Places where the text is terse, with the details

1. *Proposition 4.1, first estimate.* For `v = b + Sm` one has `|v| >= 2W/3`, more than the stated `W/3`. The number of `W = S 4^p <= S^{1/delta}` is `O(log(2+S))`. For `S = 1` only `W = 1` occurs in this range.
2. *Lemma 4.2.* If `S > V` then `B_1 = B_2 = 1` and `p_i ~ 1/V`; the bounds (4.6) hold trivially and (4.2) holds for `T_1, T_2`, whose frequencies are then multiples of `S/V`. The exponent count is `sum_i p_i sum_j q_j ||rho_ij||_1 <= C V^{(gamma-1)/2} V^{gamma} = C V^{(3 gamma - 1)/2}`. The step that makes it work is that for fixed `i` the points `s_ij z` are `~1`-separated in `j`, with the same `z = eta/x_i` for all `j`. I checked this, the order of summation, and that the derivative bounds are needed only up to order two in each variable.
3. *Section 5.3, Markov.* With `lambda = 2s + C_0 log log N`: kept mass `>= c_psi|E| - ((2s c_psi + C log log N)|E| + log^{O(1)}/S)/lambda`, which is `(C_0 c_psi - C) log log N |E|/lambda` minus the angular error.
4. *Uniformity in `k`.* The conditions that define `U_-(t)` contain no `k`, and every estimate of the discarded mass is uniform in `k`. This matters because `k = j + q` varies in the average.
5. *(7.5).* `|F^| <= F^(0) = int F <= D_can` because `F >= 0`. The points `4^k y_{w'}` in question lie in an interval of length `C(B^{-1} + 4^{-l})`; this interval is covered by `C(1 + 4^l/B)` intervals of length `l_t 4^{-l}`; two first marks in one of them have intersecting projections, so Lemma 2.3 applies. The total is `4^{k-2r} #P_r * C(1+4^l/B) * 16K * D_can = C K p_r (4^{-l} + B^{-1}) D_can`.
6. *Order of choices.* `a, M, d, U_0, T` depend only on `N` (and `m = s + M` on `S`). "N large" is uniform in `K` and `S`. `C_0`, `C_1` are absolute and are fixed before `N`.

I found no misprint that affects the argument.

## 5. Numerical sanity checks (scripts in /tmp, evidence only)

- *Angular transfer.* `Err = int_{1/4}^1 |int psi(x) R_m(Sx)(R_n(Stx) - 1) dx| dt`, stratified sampling in `t`, for `S = 4^0,...,4^6` and `m = n` up to 7. For fixed `S` the value saturates as `m = n` grows. The ratio `S Err/log(2+S)` (with `int psi = 1`) stays between 0.05 and 1.07 in all 27 runs.
- *Lemmas 2.3 and 2.5.* All words of length 6, `K = 2, 3`, 46 slopes (random, and `1, 1/2, 1/4, 2/3, 1/3, 3/4`), `j = 2, 3`: neighbours at most `0.25 * 16K`; `||g_t||^2 <= 0.07 * 32K/l_t`; discarded mass at most `0.9 p(t)`; mass of a good cell at most `2.5 K 4^{-j}`.
- *Lemma 3.1, Lemma 3.3, orthogonality in Section 5.2, the constant `cos(pi/8)`*: confirmed.
- *Normalization.* `L_N(1/2) = 1/2` and `L_N(1) = (2/3)(3/4)^N` are reproduced. `N Fav(K_N)` for `N = 1,...,9`: 0.35, 0.62, 0.84, 1.04, 1.21, 1.37, 1.51, 1.64, 1.76, compatible with growth like a power of `log N`.

## 6. Match with the sheets, and provenance

**N040.** The sheet asks for `p > 1/4`, `C < infty` with `Fav(K_n) <= C n^{-p}` for all `n >= 1`.
- The sheet's `C_n` uses the digits `{0,3}` and intervals of length `4^{-n}`. It is `3` times the paper's `C_n`. So `Fav(sheet K_n) = 3 Fav(paper K_n)`. The definitions of the Favard length agree (average over all directions, factor `1/pi`).
- `log^A(n+2)/n <= C_p n^{-p}` for every `p < 1`. So the answer is **yes, for every `p < 1`**; no larger range is possible, since `Fav(K_n) >= c log n/n`.
- The verbatim remark of the source says that a bound better than `n^{-1/4}` "would require new ideas". The new ideas are the stopped counting function, the angular transfer estimate and the modified Riesz product.

**N038.** The sheet asks (a) for an explicit `phi` with `c phi <= Fav(K_n) <= C phi`, (b) "in particular" whether `Fav(K_n) = n^{-p+o(1)}`, and for `p`.
- (b) is answered: `p = 1`. Upper bound: Theorem 1.1. Lower bound: M. Bateman, A. Volberg, Math. Res. Lett. 17 (2010), 959–967, refereed.
- (a) stays open between `log n/n` and `log^A n/n`. The authors do not optimize `A`; a formalized earlier version has `A = 26`. The claim `phi(n) = log n/n` of Peng–Tang–Zheng is not used, and the authors say that their work is independent of it.

**Authors.** I. Uriarte-Tuero (University of Toronto, formerly Michigan State University): papers in Acta Math. (2010, with Lacey and Sawyer), Duke Math. J. (2008, 2013, 2014), Amer. J. Math., Adv. Math., Rev. Mat. Iberoam. and others. C. Marshall (postdoctoral fellow, University of Toronto): joint work with I. Łaba on Favard length (*Vanishing sums of roots of unity and the Favard length of self-similar product sets*, arXiv:2202.07555; the preprint cites it as published in Discrete Analysis, 2022), and arXiv:2509.02882 (exponent `1/5`), which our sheets already cite.

**AI assistance.** Disclosed in the abstract, in a separate statement and in a long appendix that says idea by idea what came from the tool. According to the authors it contributed substantially to the angular estimate (Fourier transform in the slope), to the modified weight, to the logarithmic sums over the gap and to the summation over generations. The stopping-time view is attributed to the authors.

**Formalization.** The authors' public repository contains a machine-checked proof of an earlier version with `A = 26`. I read only its final statement: it uses the closed-interval recursion for `C_N` and the integral of the lengths of the projections over `(0, pi)`, divided by `pi`, with the bound `C (log(n+2))^{26}/n` for all `n >= 1`. This matches Theorem 1.1. I did not rebuild the project, and the verdict above does not depend on it.

**Reactions.** arXiv API (titles with "Favard length" since September 2026: 3 records; the arXiv number: no other record) and a web search for the title on 21 December 2026: no citing paper, no comment, no dispute found. Earlier records: D. Dabrowski's survey arXiv:2610.35502 (October 2026) still gives `n^{-(1/5-eps)}`.

## 7. Comparison with batch A's skeleton (`sweep2_A.md`, block N040)

Read only after Sections 1–6 were finished.
- **Same reading.** The six steps of the skeleton (stopping time, modified product, angular estimate, selection, equal main terms, descendants) agree with Sections 2–4 above, including the parameters, the exponents and the roles of `K`, `S`, `n`. The citation, the match with the sheets and the conclusion for N038 also agree.
- **The three points that batch A marks for a second look.**
  - (i) *`U(t)` does not depend on `k = j + q`.* Confirmed: the defining conditions involve only the gap and the active block, and the discarded mass is estimated uniformly in `k` (Section 4, item 4).
  - (ii) *The main terms in the two halves of Salem's trick are equal.* Confirmed: the diagonal average over the grid gives `int |chi|^2`, the integral over the frequency shift gives `int |chi^|^2`, and both multiply `int_E D(t) dt`. In the upper half the exponentials of the modified product are kept in the main term of Lemma 6.1, and `int eta(y) V_t(y-v) dy <= D(t)`.
  - (iii) *Lemma 2.3 for first marks of one generation `r < k`.* Confirmed. In (7.5) one takes `b = 0`; the transform of `F = a_B W_M` is supported in a ball of radius `C`, which is at most `C 4^{-l}` because `l = r - k < 0`. The interval in question is then covered by `O(1)` projections of generation `r`, and Lemma 2.3 is a statement about generation `r` only.
- **Numerics.** Batch A finds `0.04`–`0.08` for the normalized error of the angular estimate, I find `0.05`–`1.07` with another cut-off (integral one) and a wider range of `S`. Both show boundedness and no growth with the number of factors. The values of `n Fav(K_n)/log n` for `n = 5,...,9` agree (0.75, 0.76, 0.77, 0.79, 0.80).
- **Difference of emphasis.** None in the mathematics. On the status, batch A proposes SOLVED (preprint) and raises the same question of policy.

## 8. Proposed text for the sheets

- *N040, previous results.* "C. Marshall and I. Uriarte-Tuero (arXiv:2612.32861, 20 December 2026, unrefereed; AI assistance disclosed) prove `Fav(K_n) <= C log^A(n+2)/n` with absolute constants. So every exponent `p < 1` is admissible, and the answer is yes. The complete proof was checked line by line by two independent readers of this project; no gap was found."
- *N038, previous results.* "Together with the lower bound of Bateman and Volberg this gives `Fav(K_n) = n^{-1+o(1)}`, so `p = 1`. Open: the exact order between `log n/n` and `log^A n/n`; Peng, Tang and Zheng claim `log n/n`."
- *N038, line "Best known now".* The upper bounds `n^{-1/6+delta}`, `n^{-1/5+u}` and `n^{-0.2500912}` are superseded.
