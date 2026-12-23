Curated by Paata Ivanisvili

# Deep check A: N062, the angular mass inequality for the Bergman space (claimed earlier solution)

**Verdict: VALID, both texts.** The first text is a complete, correct, human-readable proof of the statement asked on the sheet: for every eps in (0,pi) there is c > 0 with int_{f^{-1}(Sigma_eps)} |f| dA >= c int_D |f| dA for all f in A^1 with f(0) = 0. I re-derived every step (Section 4). No gap, no repair needed. The second text proves the version with |f|^p (1-|z|^2)^alpha, with the sharp condition 2p(1-eps/pi) < 2+alpha; also correct and complete (Section 5).

First version: 22 December 2026, 16:52 PT. Final version: 16:54 PT. Reader A; started 16:45 PT.

## 1. What was read, and what I knew

- Read completely, line by line: `ortel-smith-bergman-angular-mass.md` (83 lines, md5 b50123aa6823421ea96760431084a5e6) and `ortel-smith-bergman-sharp-weighted-angle.md` (79 lines, md5 99c933df962dcbeafc0dcbb26996117c), both by A. Vázquez (Vázquez Velasco).
- I had no part in this project's proof of N062, and I had not read it before the first version of this verdict (16:52 PT); afterwards I read the sheet, for Section 8. Not opened at all: the report of the other reader, `targets/` and `paper/` on N062. Of the sheet I read, before the first version of this verdict, only the head, the statement and the beginning of the section on previous results. A word search in `catalog/recheck/` showed me two lines of a sweep report on N062 (bibliography and a proposed sentence on credit); my derivation was finished before that.

## 2. Provenance (read from the code host, 16:45-16:52 PT)

| Text | Commit | Push, time recorded by the host |
|---|---|---|
| first text | `28440f42b028534dbdfe44bb82d70b2729019552` | **18 December 2026, 05:47:15 PT** |
| second text | `c87e2f54e301dad08f990bbba14335750f3fae86` | **18 December 2026, 05:48:09 PT** |

- Public repository `aadrianvv/kiwi-math-slopdrop`, branch `dot-research`, folder `research/major-open-problems-2026-12-16/analysis/`. The dates written into the commits agree with the host's push log to the second. The log of this branch (18 December, 02:38 PT, to its last entry on 19 December, 15:20 PT) has no forced push.
- **Was it public then?** Yes, as far as this can be checked. An independent public archive of events shows public pushes to the same branch on 17 December, 21:24, 21:29 and 22:05 PT (the last one is an ancestor of the commit with the first text), and the host lists public events from 18 December, 12:58 PT, on. The push of 05:47 PT itself is not in the archive, which has large gaps at these hours.
- The files were never changed: the copies that I read have the same content ids as the files in every branch that contains them today (`dac7f730...`, `b5fda3e4...`). A further branch has them under the same short path. On the default branch they appeared on 22 December 2026, 07:56 PT, in `results/analysis-probability-and-optimization/s0449-ortel-smith-angular-mass/`; there the second text is called `PROOF.md`.
- Status: research draft, not refereed; automated assistance disclosed by the author (first lines of the description of the collection). The collection has its own short review note of 22 December (positive; it says that it is not specialist refereeing). No erratum, withdrawal or objection found (issues and pull requests of the repository; one web search, which also showed no other proof).

## 3. Match with the question

- *Sheet (Nazarov and Sodin 2004, p. 3):* "It remains an open question whether (1.6) persists for arbitrary analytic functions f in D vanishing at the origin", (1.6) being the lower bound for the mass of |f| over f^{-1}S, for any sector S of opening alpha, with a constant that depends only on alpha. *Text, (1):* the same for all sectors Sigma_eps, all f in A^1, f(0) = 0. Other directions of the sector: replace f by e^{-i theta} f. **Nothing stays open.**
- *Range of eps.* The proof is written for 0 < eps < pi/2. For larger eps the statement follows, since Sigma_eps increases with eps.
- *Functions outside A^1.* Not in the text, but immediate: (1) for f(rz), r -> 1, shows that the mass over f^{-1}(Sigma_eps) is infinite if int |f| is infinite.
- *Sources opened.* Marshall and Smith 1999, p. 94, call exactly this "an open problem"; W. Smith, Oberwolfach Report 36/2005, p. 2084, states exactly (1) as a conjecture. Marshall and Smith, pp. 95-96, deduce the conjecture of Ortel and Smith (1988) from (1); I checked this direction (subtract f_n(0) -> 0 first). So the first text proves that conjecture as well, as it says.

## 4. The first text: my derivation

Notation of the text: 0 < eps < pi/2, 1/2 < p < pi/(2(pi-eps)), q = 1/p in (1,2), k0 = cos(p(pi-eps)) > 0.

| Statement | Verdict | What I checked |
|---|---|---|
| (2) exact omission: int_P \|F\| >= b K^{2-q} int_{B_K} \|F\| | VALID | derived with explicit constants, Step 1 |
| (3) | VALID | Step 1 |
| lower bound for harmonic measure | VALID | the proof of the text, and a second proof of my own, Step 1 |
| (4) stability by compactness | VALID | Step 2 |
| (5), partition, overlap, factor e^2, (6) | VALID | Step 3 |
| last step, also int\|f\| <= C(\|f(0)\| + mass over the sector) | VALID | Step 4 |

**Step 1.** Let F be holomorphic on Q_K, omit Sigma_eps, F not identically 0. If F(w0) = 0, then F is not constant and F(Q_K) contains a disc around 0, which meets Sigma_eps. So F has no zeros, and |Arg(-F)| = pi-|Arg F| <= pi-eps < pi. Hence (-F)^p = exp(p Log(-F)) is holomorphic with |argument| <= p(pi-eps) < pi/2, and u = Re (-F)^p is positive and harmonic with k0|F|^p <= u <= |F|^p, that is u^q <= |F| <= k0^{-q}u^q.
*Bottom.* The disc of radius 9/(10K) around (x0,y_i), x0 = 3/(2K), lies in 0.6/K <= x <= 2.4/K, |y| <= 1/2+0.9/K, so in Q_K. The cell of B_K is within 1/(sqrt(2)K) of the centre; the ratio of the radii is 5 sqrt(2)/9 = 0.786, so u <= 8.34 u_i there. This gives int_{B_K}|F| <= (8.34/k0)^q K^{-2} sum u_i^q, which is (3). On the part {x0} x J_i of the left side the ratio is 5/9, so u >= (2/7)u_i.
*Harmonic measure.* The closed rectangle [x0,3] x [-2,2] lies in Q_K, since x0 > 1/(2K). The density of the harmonic measure of (x0,3) x (-2,2) on the left side is
(1/2) sum_{n>=1} sin(n pi(y+2)/4) sin(n pi(y'+2)/4) sinh(n pi(3-x)/4)/sinh(n pi(3-x0)/4).
For 0 <= x0 <= 3/8, 1 <= x <= 2, |y|, |y'| <= 1/2 the series converges uniformly, since x-x0 >= 5/8. So it is continuous on a compact set, and it is positive by Hopf's lemma. Hence it is >= h0 > 0 for all K >= 4 and all w in P (numerically h0 = 0.060). The probabilistic proof of the text is also correct: the tube around the path t -> x, then x-3(t-1), has its upper edge at 2.25 < 3, stays above 3/4 > x0 up to time 1 and ends below -3/4; and 1/2+sqrt(2) < 2.
*Top.* For w in P: u(w) >= h0 (2/7) K^{-1} sum u_i. As q >= 1 and u_i >= 0, (sum u_i)^q >= sum u_i^q. The area of P is 1. So int_P|F| >= (2h0/7)^q K^{-q} sum u_i^q >= b K^{2-q} int_{B_K}|F| with b = (2 h0 k0/(7 * 8.34))^q, independent of K and F. The exponent is right: K^{-q} at the top against K^{-2} at the bottom.

**Step 2.** Fix eps, K, L. If no eta works, there are F_j not identically 0 with total mass <= L, sector mass <= 1/j and top mass < (b/2)K^{2-q}, after division by the bottom mass (a positive number, so the sector is preserved). The bound of the mass on Q_K gives |F_j(w)| <= L/(pi r^2) at distance > r from the boundary, so a subsequence converges locally uniformly on Q_K. B_K and P are compact subsets of Q_K, so the limit F has bottom mass 1 and top mass <= (b/2)K^{2-q}. If F(w0) were in the open sector, then on a small disc around w0 all F_j with large j would be in the sector with |F_j| >= m > 0, against sector mass -> 0. So F omits the sector on all of Q_K and is not 0; (2) gives top mass >= b K^{2-q}, a contradiction. The mass on Q_K itself need not converge, and this is not used. eta depends on eps, K, L only.

**Step 3.** z = e^{-(x+iy)} maps (0,infinity) x R/2piZ onto the punctured disc, dA = e^{-2x}dx dy, and g(w) = f(e^{-w}) is holomorphic. h_n = 2 pi 2^{-n} divides the circle into 2^n intervals; 4a <= 1 means n0 >= 5. The enlarged boxes have angular width 5h_n <= 5/4 < 2 pi, so they are embedded in the cylinder. All masses scale by h_n^2, so (4) holds with the same eta for every box and every f; this gives (5) in each of the three cases. Top boxes [h_n,2h_n] x I tile 0 < x < 2a, bottom boxes [h_n/K,2h_n/K] x I tile 0 < x < 2a/K. A point is in an enlarged box of level n only if x/4 < h_n < 2Kx, at most ceil(log2(8K)) levels, and in at most 5 boxes per level; so D_K in the text is large enough. On 0 < x < 4a <= 1: dA <= dx dy <= e^2 dA. All sums are finite, since f is in A^1. Summation gives
int_{|z|>e^{-2a/K}} |f| dA <= e^2 (D_K/L + 2 b^{-1}K^{-(2-q)}) int|f| dA + e^2 D_K eta^{-1} int_{f^{-1}(Sigma_eps)}|f| dA.
First K (possible because q < 2 and b does not depend on K), then L, then eta: this is (6). No circle.

**Step 4.** If int|f| <= C(|f(0)| + sector mass) failed for every C, there would be f_j with norm 1, f_j(0) -> 0 and sector mass -> 0. A locally uniform limit f omits the sector (as in Step 2) and f(0) = 0, so f = 0 by the open mapping theorem. Then the mass of f_j on |z| <= e^{-2a/K} tends to 0, but by (6) its lower limit is >= 1/2. So (1) holds for every f in A^1 with f(0) = 0.

## 5. The second text

| Statement | Verdict | What I checked |
|---|---|---|
| positive range: 2p(1-eps/pi) < 2+alpha | VALID | q with max{1, 2p(1-eps/pi)} < q < 2+alpha exists as alpha > -1; t = p/q gives t(pi-eps) < pi/2 and \|F\|^p comparable to u^q; amplification K^{2+alpha-q}; compactness for \|F\|^p (subharmonic for every p > 0), weight bounded above and below on Q_K; scaling h_n^{2+alpha}; (1-e^{-2x})^alpha e^{-2x} comparable to x^alpha on (0,1]; last step as before. Every eps in (0,pi) directly |
| failure for 2p(1-eps/pi) >= 2+alpha, equality included | VALID | f_r = -z/(1-rz)^s, s = (2+alpha)/p <= 2(1-eps/pi) < 2: bounded, starlike since Re(z f'/f) > 1-s/2 > 0; total mass >= c log(1/(1-r)); f_r in Sigma_eps near z = 1 forces s(pi/2-\|arg(1-rz)\|) < \|y\| < delta, so 1-r+x <= C delta \|y\| and the sector mass is <= C_delta + C' delta^{1+alpha} log(1/(1-r)); r -> 1, then delta -> 0 |

## 6. Attempts to refute (all failed)

1. *Zeros of f near the boundary, or values in the sector.* The omission is never assumed for f. Boxes where it fails are paid by the term M_Sigma/eta, with one eta for all boxes because of the scaling.
2. *p > 1 without weight.* Marshall and Smith (Example 4.3) show failure for small eps. The method then needs 2p(1-eps/pi) < q < 2, which is impossible for small eps, as it must be.
3. *eps -> 0.* q -> 2, the gain K^{2-q} disappears and the constants degenerate. No uniformity in eps is claimed.
4. *f(0) not 0.* f = -1 violates (1) but not the inequality with |f(0)|, as the text says.
5. *Extreme F in (2).* -F = G^s with Re G > 0, s = 2(1-eps/pi), up to K poles on the left side of Q_K, eps = 0.6, K = 8, 32, 128, 512: the quotient int_P|F|/(K^{2-q} int_{B_K}|F|) was never below 0.26 (evidence only).
6. *Critical angle in the second text.* p = 1, alpha = -0.5, eps = pi/4: the share of the sector for f_r is 0.166, 0.109, 0.078, 0.060 for 1-r = 10^{-2}, 10^{-4}, 10^{-6}, 10^{-8}, a decay like 1/log; for eps = pi/4+0.2 it stays at 0.27 (evidence only).

## 7. Weakest points, and why they hold

1. (4) is not quantitative: c is not explicit. The argument is short but complete; the order K, L, eta is right.
2. The harmonic measure must be bounded below uniformly in K although the rectangle depends on K: Step 1, two proofs.
3. (2) is needed on the open rectangle Q_K only; F may be unbounded at its boundary. Harnack discs and the rectangle [x0,3] x [-2,2] are compact subsets.
4. The overlap of the enlarged boxes grows like log K. It does not compete with the gain K^{2-q}: it is multiplied by 1/L only, and L is chosen after K.

*Wording (no repair needed):* "it suffices to fix eps < pi/2" is used without the reason (monotonicity in eps); "at most six" boxes per level can be five.

## 8. Comparison with the theorems on the sheet (the rest of the sheet was opened after the first version of this verdict)

| Sheet | In the two texts? |
|---|---|
| Theorem 1 | yes, first text (for f outside A^1 see Section 3) |
| Theorem 2 (a), (b) | yes, second text: p(2-2eps/pi) = 2p(1-eps/pi), beta = alpha, same functions f; failure for univalent functions and at equality in both |
| the conjecture of Ortel and Smith | yes, first text, with Marshall and Smith, pp. 95-96 |
| the questions of Pérez-González and Ramos Fernández that the sheet names | yes, second text (all f in the positive part, univalent counterexamples) |
| Corollary 3 for the whole circle {\|w\| = k} | no |
| upper bound 24 eps^2 for the best constant; explicit constants for wide sectors | no |

- **Method.** The plan is the same as on the sheet: a power of -f has positive real part; stability by normal families; a sum over all scales near the circle; normal families at the end. The details differ: boxes, Harnack, harmonic measure and (sum u_i)^q >= sum u_i^q in the text; subordination, discs and an average over translations and dilations on the sheet. So "by another method" would be too strong.
- **Dates.** The texts: 18 December. The sheet was recorded on 22 December 2026, 00:19 PT (index). I did not check whether our proof was found without knowledge of the texts; the constructor should state it.
- *Credit missing in the second text.* According to the sheet, the failure for p >= 1 in the same range of eps was stated without details by Pérez-González and Ramos Fernández in 2004 (p. 18; not opened by me).
- *Sentences on the sheet that become false:* the literature status; "In the literature we found no answer"; "New, as far as we can tell: Theorem 1, Theorem 2(a) and Corollary 3". New would remain Corollary 3 for the whole circle and the bounds for the constant. I did not open our two papers; their sentences on novelty need the same check.

## 9. Proposed text for the sheet (only if the other reader agrees, for both texts)

`\textbf{Literature status:} SOLVED (preprint; see Section~\ref{sec:prev}); automated assistance disclosed by the author.`

`\item \emph{Solution.} A.~V\'azquez \cite{Vaz26a} proves the inequality for every $\eps\in(0,\pi)$ and all $f\in L^1_a$ with $f(0)=0$; by \cite[pp.~95--96]{MS99} this proves the conjecture of Ortel and Smith. In \cite{Vaz26b} he shows that with $|f|^p(1-|z|^2)^\beta$ in place of $|f|$ the inequality holds if and only if $2p(1-\eps/\pi)<2+\beta$; the counterexamples are bounded and univalent. (Research drafts of 18~December 2026, not refereed; both proofs checked independently twice by this project.) These texts are earlier than Theorems~1 and~2 below and contain them; the plan of the proofs is the same. They do not contain Corollary~3 for the whole circle and the bounds for $\delta(\eps)$.`

`\bibitem{Vaz26a} A.~V\'azquez Velasco, \emph{The Ortel--Smith angular mass conjecture for the Bergman space}, research draft (not refereed; automated assistance disclosed by the author), 18~December 2026, 05:47~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/28440f42b0/research/major-open-problems-2026-12-16/analysis/ortel-smith-bergman-angular-mass.md}.`

`\bibitem{Vaz26b} A.~V\'azquez Velasco, \emph{The sharp angular threshold in every power-weighted Bergman space}, research draft (as above), 18~December 2026, 05:48~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/c87e2f54e3/research/major-open-problems-2026-12-16/analysis/ortel-smith-bergman-sharp-weighted-angle.md}.`
