Curated by Paata Ivanisvili

# Paper audit 1 of version 2: `paper/factory-moments` (problem N186)

Start 23:30 PT, end 23:49 PT, Monday 21 December 2026.

| file | md5 |
|---|---|
| `main.tex` at the start and at the end | `d5a2bc6d09c96952235fed7fdb9b2325` |
| `main.pdf` (its text is identical to that of my own build) | `d3e46b59a597ba0cd254d6058dc5ecec` |
| `code_audit1_v2/fixes.diff` | `41ad859364b300731da3abf4e6a34460` |
| `main.tex` after `fixes.diff` | `ababd150115f3131c472d5579ce28c76` |

## 1. Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 5.** The fixes are editorial (Section 6; four of them in `fixes.diff`, the fifth is a question of house style in a separate diff).

Everything that is new in version 2 is correct. Propositions 5.5 and 7.3 have complete and correct proofs. Theorem 7.4 and all other quotations from Long's preprint state what the preprint proves, and I found no gap in the proofs of the quoted results. The credits to Hoeffding, Abraham/Berk, Farrell, Robbins-Siegmund, Le Cam and Taylor agree with the sources. No sentence states Conjecture D as a conjecture any more.

| new or changed | result |
|---|---|
| Proposition 5.5 | proof complete and correct |
| Sentence after it (Corollary C1 with (P) in place of (U)) | correct |
| Proposition 7.3 | proof complete and correct |
| Theorem 7.4 and the description of its proof | quotation exact; proof in the preprint checked line by line, correct |
| Inequality (1.6) with its proof | correct |
| Remarks 3.3, 5.4, 7.5; Sections 7.1, 7.3, 7.4 | correct |
| Abstract, Sections "Results", "Context", "Sequential tests", "Scope", "Novelty" | correct; F1 and F2 make two points more precise |

Comparison with version 1 (md5 `9ea6c89d47e929bfbb3892bbfb89e915`): Sections 2, 4 and 6 are byte-identical. In Section 3 only Remark 3.3 changed, in Section 5 only Remark 5.4 changed and Proposition 5.5 was added, in Section 7.2 nothing changed. So the statement that Theorems A, B, Proposition C, Corollary C1 and their proofs are unchanged is true. I read these parts once for consistency and did not prove them again; they passed two paper audits.

## 2. Proposition 5.5, line by line

- x_v^k(1-x_v)^{m-k} = 2^{-m}e^{(k-m/2)v}cosh(v/2)^{-m}: correct. The sum of the terms for v and -v gives the factor 2 cosh((k-m/2)v), and q(1/2) = 2^{-m} sum c_k. With 1 <= cosh u <= e^{u^2/2} and u = v/2 this is (5.1).
- P_p(N = m, output 0) has nonnegative coefficients c_k, because all words with k heads have the same probability and the fair tosses are independent.
- Summation over m <= n: the correction term is (v^2/4) sum_m m P_{1/2}(N = m, output 0), which is at most (v^2/4)E_{1/2}[N; N <= n].
- For 0 < v <= 1 one has x_v <= e/(1+e) = 0.7311 < 7/8. The two inequalities P(N <= n, output 0) <= 1 - f_0 and P_{1/2}(N <= n, output 0) >= 1 - f_0(1/2) - P_{1/2}(N > n) also hold if the algorithm does not stop with positive probability.
- x_v - 1/2 = (1/2)tanh(v/2) >= v (1/2)tanh(1/2) = 0.23106 v by concavity; v/5 is enough.
- With n = 2^j, v = 2^{-j/2}, the factor 2^{j alpha} turns the left side into the constant 2c 5^{-2 alpha}. The two geometric sums are bounded as printed (largest term below N^alpha, respectively at most N^{alpha-1}), and both use 0 < alpha < 1. So J + 1 <= C E_{1/2}N^alpha for all J. Complete.
- The proof uses only c > 0. The statement agrees with the general inequality that the target folder has verified, for a symmetric two-point measure.

## 3. Proposition 7.3, line by line

- *The function.* 0 <= g(p) <= p^d because k^{-beta} <= 1; at p = 1 the sum is the term k = 1, which belongs to S. Continuity at 0 follows from g <= p^d, d >= 1; elsewhere from uniform convergence. The values of f lie in [1/2, 3/4].
- *The algorithm.* P(R >= k) = k^{-beta} is a law on {1, 2, ...} (and infinity if beta = 0). The output is 1 with probability p^d sum_{k in S} p(1-p)^{k-1}k^{-beta} = g(p). The event T > d+n needs d heads, n tails and R >= n+1. This gives the printed tail, with exponent -beta.
- *The moment.* d+n+1 <= (d+1)(n+1) and alpha >= 1 give the bound for the difference; alpha - 1 - beta = d - 1; (n+1)^{d-1} <= (n+1)(n+2)...(n+d-1) = (d-1)! binom(n+d-1, d-1); the negative binomial series gives p^{-d}. So the bound does not depend on p. At p = 0 the first toss is tails. Correct.
- *The step to the model.* After the mixing step, P(T <= n, output 1) and 1 - P(T <= n, output 0) have the form (2.1) with coefficients in [0,1]. Condition (iv) holds because P(m < T <= n, output 1) has nonnegative coefficients of degree n; the same for output 0. (iii) holds because the output has probability f(p). The integrality condition (ii') is not needed in Proposition 2.5(a). So (U) follows from Lemma 2.2 and Proposition 2.5(a). Correct.
- *The scaling.* n^alpha (t/n)^{d+1} = t^{d+1}n^{beta-1}, so G_n is as printed. For n = 4^l and k >= 1, k is in S if and only if k/n is in U, also for the indices i < 0 (they contain no integer times 1/n). Dominated convergence: on ((k-1)/n, k/n] the integrand is at most e u^{-beta}e^{-tu}.
- *The limit.* F(4t) = 4^{d+beta}F(t) by substitution. A polynomial with this property is c_0 t^alpha with alpha an integer; then the Laplace transform of 1_U is c_0/t, which is impossible. F is analytic on (0, infinity), so it cannot agree with a polynomial on (0,1]. If eta_n -> 0 along a subsequence, the polynomials converge to F at every point of (0,1]; q+1 points are enough for the limit to be a polynomial. So n^alpha e_n(f;0) stays away from 0 along n = 4^l, for every q >= 1. Complete.

The statement is that of Long's Theorem 2.2, for all q with one function (this is also what the proof there gives). For integral alpha the example is the one of Long, for non-integral alpha the preprint uses g(p) = p^alpha. See F2.

## 4. Quotations from C. D. Long, *Stopping-time moments of Bernoulli factories* (2612.01357v1, 13 pages)

I compared every quotation with the preprint and read the proofs. The preprint counts the tosses of the p-coin and allows free auxiliary randomness; the paper counts rounds with one fair toss. Negative results carry over at once, because N is the number of p-tosses. Positive results carry over by rounding, with an additional tail of at most 2^{1-n} (Section 1.1 of the preprint; Proposition 2.5 of the paper).

| cited in the paper | content | proof |
|---|---|---|
| Theorem 1.1 | dual description of the attainable moment bounds by finitely many values of f | correct (finite games, separation, compactness) |
| Proposition 1.2 | one factory with all moments finite at every p; no uniform moment | correct |
| Theorem 2.1 | the sum over dyadic n of n^alpha E_q(f; [p - H Delta_n, p + H Delta_n]) is finite; the cusp fails (P) for all non-integral alpha | correct. I checked the likelihood step (z - p has at most three times the size of y - p), the absorption, \|P_m(z)\| <= s^m P_m(\|z\|/s) and the sum of the Taylor remainders |
| Theorem 2.2 | (U) does not imply (L), alpha >= 1 | correct |
| Proposition 2.3 | supremum inside the sum implies (B) | correct |
| Proposition 2.4 | (U) implies (L) for 0 < alpha < 1, on all of [0,1] | correct; near the endpoints the splitting at the first head uses alpha < 1 |
| Theorem 2.5, Lemma 2.6 | (L) does not imply (U), all alpha > 0 | correct, see below |
| Proposition 2.8 | both orders k^{-2 alpha} for a function with (U) and one without, all alpha > 0 | correct |
| Sections 2.4, 2.5 | (D2) and (D1) of version 1 are false as stated | correct; (D1) fails for M > 2 alpha, and version 1 stated it for all M >= 1 |

*Theorem 2.5.* The statement in the paper is the same, with (L) for the given q. Steps checked: the error of the degree q approximation at the scale w is O(K A L^{-(q+1-2 alpha)}); a point u with P_u(N > n_L) >= c_0 A; the bound P_u(N > n_0) <= C L A by convexity of the logarithm, or else the claim holds at once; the relative entropy of the first n_L tosses given survival is at most log(CL/c_0), and the chain rule distributes it over L blocks; the likelihood ratios with the sign chosen from the past have conditional mean at least e^{-C} and second moment at most L^{1/32}; truncation at L^{1/4}, Pinsker and Cauchy-Schwarz lose only O(L^{3/4}(log L)^{1/2}). So the sum over the 2(L+1) points is at least c L A, with c independent of K, L, n_0, z. In the tree, the charge of an edge depends only on L and j, the times on a path are distinct powers of 2, and the comparison of the expected moment with the expected charge gives the factor c(log L)^alpha. No gap.

*The description after Theorem 7.4* agrees with this proof (n_L = (Lw)^{-2}, ratio L^2, distance of order (log L)^{1/2}n_j^{-1/2}, factor (log L)^alpha). In Remark 7.5, log L is at most log log(1/w), because w^{-2} >= L^{2(L+1)}; so the sentence on the iterated logarithm is correct. The order |p - p_0|^{-2} of the sum in (L) for the step function is correct for q >= 2, which alpha = 1 requires.

## 5. Credits and literature

| credit | source | result |
|---|---|---|
| Hoeffding 1960, in the form of Simons (1.4) | Simons 1967, p. 1344, says that (1.4) is from Hoeffding's paper of 1960. For coins the integral of min(f_0,f_1,f_2) is 1 - (p_2 - p_1), and 1 - alpha - beta = f(p_2) - f(p_1). This is (1.6) | correct; the proof in parentheses is also correct (Wald's identity) |
| Abraham 1969, Berk 1975, Proposition 1 | a test with finite expected sample size at theta* has a power function that is differentiable at theta*; the assumptions hold for coins with 0 < p < 1 | correct |
| Farrell 1964, Theorem 1 | with error bounds 1/4: P_0(N = infinity) >= 1/2, the upper limits from both sides are at least 2 sigma^2 P_0(N = infinity), theta^2 E N tends to infinity, and a suitable test attains the order | correct |
| Robbins and Siegmund 1974, Section 5 | "a considerably simplified proof of Farrell's theorem" | correct |
| Le Cam 1955, Theorem 2, Lemmas 3, 4 | compactness of the set of decision functions; passage to the limit; minimax lemma for finitely many states | correct |
| Taylor, arXiv:2610.38964, Theorem 1.1, Proposition 4.3 | as quoted | correct |
| manuscript [An] | Theorem M: for a budget drawn in advance, finite r-th moment if and only if (B) with alpha = r; only input tosses are counted | correct |
| archive [TT] | theorem `bernoulli_power_target_logarithmic_endpoint`; first commit 12 October 2026 (UTC); beta not an integer, cost of order beta/2 at the end point | correct; "appears to contain" is the right wording, because the target there also has a linear term. Not compiled by me |
| online notes [Oc] | the quotation is also in the version of 16 December 2026 | see F3 |

Volume, number and pages of the six old papers agree with the registration data of the DOIs. The sentence "None of the theorems of this paper is contained in these works" is correct as far as I can tell from these sources. Hoeffding's paper itself could not be opened (only its abstract); it is cited through Simons.

*Consistency.* The words "conjecture", "open", "propose", "predict", "do not know" occur only in correct contexts: the conjecture always as a withdrawn statement of version 1, "remains open" only for a characterization by smoothness, "we do not know the exact cost" in Remark 7.5. All 19 references are cited, no reference is undefined. The paper agrees with the sheet N186 (items (5), (6) there contain Proposition 5.5).

*Form.* Four runs of the typesetting program: no error, no warning, no overfull or underfull box, 21 pages. Author line, metadata and the acknowledgment sentence are as prescribed.

## 6. Issues (all MINOR) and exact replacements

Each old text occurs exactly once in `main.tex`.

**F1. Abstract.** "False in both directions" is followed only by the negative statements; for 0 < alpha < 1 one direction is true (Section 7.3).
- old: `the condition is not necessary for $\alpha\ge1$, for which we give a short proof, and it is not sufficient for any $\alpha>0$.`
- new: `the condition is necessary for $0<\alpha<1$, but not for $\alpha\ge1$ (we give a short proof of the second statement), and it is not sufficient for any $\alpha>0$.`

**F2. Proof of Proposition 7.3, credit.** For integral alpha the printed example is Long's, and the whole argument follows the preprint.
- old: `(For non-integral $\alpha$ the function $g(p)=p^\alpha$ would also do; this is the example in \cite{Lon}.)`
- new: `(The proof follows \cite{Lon}. For integral $\alpha$ this is the example given there; for non-integral $\alpha$ the example there is the simpler function $g(p)=p^\alpha$. We use one formula for all $\alpha\ge1$.)`

**F3. Online notes [Oc].** The version of 16 December 2026, later than Long's preprint, still lists the question.
- old: `The online notes \cite{Oc} (version of 5 December 2026) list the following as open:`
- new: `The online notes \cite{Oc} (versions of 5 and 16 December 2026) list the following as open:`
- old: `online notes, version of 5 December 2026.`
- new: `online notes, versions of 5 and 16 December 2026.`

**F4. Before Proposition 5.5.** The proof also uses an upper bound for cosh, not only convexity.
- old: `the proof given here is different and uses only the convexity of the exponential function.`
- new: `the proof given here is different and uses only the elementary bounds $1\le\cosh u\le e^{u^2/2}$.`

**F5. House style, for the coordinator.** The addresses in [An] and [TT] print the name of a product, which the writing rule of the project excludes. `code_audit1_v2/optional_urls.diff` prints the names of the two repositories and keeps the links. It is not part of `fixes.diff`.

Both diffs were tested on copies, alone and in both orders: no warnings, 21 pages.

Optional, no text proposed: the fact that the cusp fails (P) for all non-integral alpha is stated four times (Section 1, Remark 5.4, Section 7.1, Section 7.4), and the list in Section 7.4 could be shortened.

## 7. Computations (`code_audit1_v2/`, one process, floating point; evidence only)

| script | content | result |
|---|---|---|
| `prop55_hoeffding.py` | (5.1), its sum over m <= n and (1.6) for 120 random algorithms with at most 11 tosses; the constant 1/5; the two geometric sums | no violation |
| `prop73.py` | alpha = 1, 1.5, 2, 2.7, 3: simulated output probability against g; exact alpha-th moment against the bound; G_n against F; eta_n for q = 1, 2, 3, 5 and n = 64, 256, 4096 by linear programming | all consistent; the moment equals the bound 2 for alpha = 1 and is below it otherwise; eta_n converges to the positive value for F in all 20 cases |
