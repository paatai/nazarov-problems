Curated by Paata Ivanisvili

# Hostile audit A of `targets/ad-regular-zbar-kernel-2/constructor_A.md` (N053, fourth pass)

Tuesday 22 December 2026, Pacific time. Started 02:46, first version 03:11, final version 03:22.

**File audited.** md5 `2c344b9200e69bedc8f4c5529153802a` (header: "revised 02:48 PT").
The task named md5 `29e21d12b73678a072a67aa19a655b36`. The file was revised while the audit began; I compared both versions line by line. No claim changed. The changes are:
the last step of Theorem C now ends with direct estimates (5.12), (5.13) and David–Semmes (C3), instead of a T(1) theorem plus Mattila–Melnikov–Verdera; boundedness of T_K in Theorem A now comes from a regular curve;
"lambda' = 0" in B(c) is written out; the description of Huovinen's set is corrected (the old picture was wrong); one item of evidence on (Q) and some references. All verdicts below are for the new version.

I did not read the blind files of the target.

---

# 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| A (rings, constant (3-sqrt5)/2, general criterion) | VALID | new as far as we can tell |
| B (a), (b), (c) (conservation law) | VALID | new as far as we can tell |
| C (blow-up limit with constant h) | VALID WITH FIXES (two choices of constants, F1 and F2), for **every** AD-regular mu with T_K bounded on L^2(mu) | new as far as we can tell; the scheme "bounded => reflectionless limits" is Jaye–Nazarov's (F5) |
| D (constant h and locally a C^1 arc off a closed discrete set => line) | VALID WITH FIXES (one word, one sentence: F3) | new as far as we can tell |
| E, conditional statement and Huovinen's set | VALID | new as far as we can tell |
| E, "General form", and the same phrase in the status lines (D), (E) and in the proposed sheet text | VALID WITH FIXES: too broad as written; the restricted form in F4 is proved here | - |

The question of the sheet stays open. The right status is **partial**.

# 2. Answers to the questions of the task

**Is C proved for all AD-regular measures or only with an extra hypothesis?**
For all of them. The hypotheses are: mu AD-regular (bounded or unbounded support), T_K bounded on L^2(mu), mu not uniformly rectifiable. There is no hypothesis on separation, recurrence, density of blow-ups or self-similarity. The boundedness of T_K is used only through the test functions 1_R, R a cube of one of the adjacent dyadic systems ((5.2)).
The statement (H) in Section 5.4 is only the negation of the conclusion: the proof shows "(H) and T_K bounded => UR".
Two remarks on the meaning of the conclusion:
(1) The limits are taken along *moving* centres x_i in supp mu with scales s_i, s_i/diam -> 0. They are not tangent measures at a fixed point. If supp mu is unbounded, W(mu) contains mu itself and blow-downs.
(2) The conclusion gives one such limit. It does not say that every non-flat limit has constant h. Boundedness of T_K does not imply this: for the measure of Theorem A the blow-up limits at 0 are reflectionless, not flat, and h is not constant.

**Is there an ergodic theorem in C?** No. The averaging is an energy argument for a martingale: h_Q is bounded, and it is a martingale up to the drift -E_{j-1}(dU dV), whose sum is at most sigma V^{1/2}.
So the sum of E|dh|^2 over all scales is at most C(1+V^{1/2}), while a non-flat scale costs a fixed amount of the variation of h and U (compactness, Lemma 5.7). Hence V <= C(1+V^{1/2}), V bounded.

**What does "piecewise C^1" mean in D?** Exactly this: there is a closed discrete set X in the plane such that every point of supp nu outside X has a neighbourhood in which supp nu is an open C^1 arc (an embedded one-dimensional C^1 submanifold). There may be infinitely many pieces, and they may meet at points of X in any way.
Not covered: supports whose vertices or end points accumulate at a point of the plane. For instance, countable unions of horizontal and vertical segments with accumulating end points are not excluded by D.

**The constant in A.** With x = (3-sqrt5)/2 the condition is sum_{n>=1} x^n(1-2x^{2n}) = 1/2, that is x/(1-x) - 2x^3/(1-x^3) = 1/2. Exact computation in Q(sqrt5) gives the difference 0. By hand: x^2 = 3x-1, x^3 = 8x-3, so x/(1-x) = 1-x and 2x^3/(1-x^3) = (8x-3)/(2-4x), and the equation becomes 4(x^2-3x+1) = 0.

# 3. Required fixes

All are minor. No proof changes.

**F1 (Section 5.3, "Good scales").** Replace "an integer n_1 = n_1(eps) with s_{n_1} <= eps^2" by "an integer n_1 = n_1(eps) with s_{n_1} <= c_6 eps^2, where c_6 = c_6(C_0) > 0 is small".
Reason: the atoms have diameter up to 2A s_n. In Lemma 5.5, steps (1) and (5), they must be small compared with the discs of radius c s_l and c_5 s_l, l <= n-n_1; s_{n_1} <= eps^2 <= 1/100 does not give this, because A is not small. In (5.12) the text already says it.

**F2 (Lemma 5.7, "Passage to the limit").** Replace "Let rho > 4r_0" by "Let rho > 4r_0 + 8A".
Reason: f_i(0) is bounded through the mean over Q_i^*, a subset of B(0,2A) in scaled coordinates. This disc must lie in B(0,rho/2), where f_i is defined and its derivative is bounded.

**F3 (Theorem D).** In the statement write "supp nu is an open C^1 arc". Add at the end of the proof: "If end points of arcs are allowed outside X, nothing changes: near such an end point E is one straight segment, and the computation at a vertex with q = 1 contradicts sum conj a_i^3 = 0."

**F4 (Corollary E, "General form"; status lines (D), (E); proposed sheet text).** The sentence "the same argument works for every construction in which each curve of step k is replaced by N_k -> infinity small copies of patterns from a compact family of piecewise C^1 curves" is not proved, and false as a statement about blow-up limits:
two C^1 arcs of a pattern, or of two neighbouring copies, may touch along a Cantor set, and near a vertex of the previous curve the small copies on two branches may meet in any way. Then the limit is not locally an arc off a discrete set, and Theorem D does not apply. Replace it by Proposition R in Section 5 below (proof included), or delete it.
In the status lines and in the sheet text delete "this includes all constructions in which ...".

**F5 (credit).** Add to Section 8: B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability*, arXiv:1507.08329, Proposition 3.1: if every AD-regular reflectionless measure of an operator is flat ("AD-rigid"), then boundedness implies UR.
K is not AD-rigid (60-degree stars, and now rings). Theorem C replaces "every reflectionless measure" by "every reflectionless measure with constant h". This is the right comparison. The disc example in Section 7 is in part I, arXiv:1409.8556, and in arXiv:1307.3678, Lemma 3.1.

**F6 (Remark (ii) after Theorem A).** "The masses are determined by the recursion from inside; so there are infinitely many free parameters" is not an argument, since there is no innermost ring. The statement is true. Replace it by the remark with proof in Section 5 below, or mark it as heuristic.

# 4. Line-by-line check

## 4.1 Theorem B

* *K and c.* dbar K = p.v. z^{-2} and d c = -p.v. z^{-2}, no point masses: the coefficient at 0 is the mean of e^{-3it}e^{it}, respectively e^{-it}e^{-it}, over the circle, and both vanish. So dbar u = -dC, dbar C = pi nu. Correct.
* *Lemma 3.1.* Recomputed symbolically: 0. *(3.1)* correct; only the Lipschitz constant of phi is used. This matters later for psi in (5.8).
* *Lemma 3.2.* The point masses are right: for two points (pi/2)K(x-y) at x, (pi/2)K(y-x) at y; for three points (pi/3) times the bracket. Fubini holds, since all potentials are in L^p_loc for every finite p.
* *(3.2), (3.3).* Expanded by hand. In (3.3) the coefficient of C_1^2 is dbar g + f' = 0, that of C_1 is 2f(dbar g + f') = 0, that of f^2 is dbar u_1 + dC_1 = 0 and dbar g + f' = 0. The rest is as stated.
* *(a).* g is bounded on B(x,r) by testing (1) with one bump. Then |<Lam,phi>| <= Cr for |grad phi| <= 1/r. The partition of unity gives |<Lam,phi>| <= C int |phi| dnu. So Lam = -(2 pi^3/3) h nu, |h| <= C(C_0). T_K need not be bounded. Correct.
* *(b).* Blow-up at a common Lebesgue point of theta and h; convergence of potentials in L^p. On a line of direction 0 and density D: C = u = -+ i pi D, so uC^2 = C^3 = +- i pi^3 D^3, and dbar(uC^2)+(1/3)d(C^3) = (i/2)(2i pi^3 D^3)(1-1/3) = -(2/3)pi^3 D^3. So h_0 = D^2, and D^2 e^{-4i alpha} after rotation. Correct.
  Independent check by jump calculus on an arbitrary arc with density theta and principal values U, V: expression (1) is pi U nu, expression (2) is [2 pi U V - (2 pi^3/3) theta^2 e^{-4i alpha}] nu. With U = 0 this is (b).
* *(c).* The sums over periods, lambda' = 0, and the jump between y = +infinity and y = -infinity are right: u, C -> -+ i pi D, and uC^2 - C^3/3 tends to +-(2/3) i pi^3 D^3 for y -> +-infinity. So int_period h dnu = D^3.

## 4.2 Theorem A

* *Lemma 4.1.* K*sigma = 0 inside, (|z|^2-2r^2)/z^3 outside, principal value -r^2/(2z^3) on the circle. Recomputed by series and by quadrature.
* *Criterion.* (1/2)m_i r_i^2 = sum_{j>i} m_j (r_i^2-2r_j^2). Correct. The special case is the exact identity in Section 2.
* *Principal value at every point of the circles.* Correct: only one circle meets a small disc about such a point.
* *AD-regularity.* 0 is in the support, and mu(B(0,s)) is comparable with s. Correct.
* *Boundedness.* The curve "circle, segment, circle, ..." is a regular curve. David 1984 applies, K being smooth off 0, odd and homogeneous of degree -1. Correct.
* *Consistency.* The measure is rectifiable, as Huovinen's theorem on principal values requires. It is not a counterexample to N053; it refutes the first-pass conjecture that the K-reflectionless AD-regular measures are lines and 60-degree stars.
* With the definition used in the file (unbounded support) the reflectionless measure is the two-sided family |z| = x^i, i in Z. (1) holds also across 0: u and C are bounded near 0, so a cut-off at scale e costs O(e).

## 4.3 Theorem C

*Cubes (5.1).* Hytönen–Kairema, arXiv:1012.1985: the parameter condition 96 delta <= 1 holds for delta = 1/100; Theorem 4.1 gives finitely many adjacent systems with property (4.2) (every ball in a cube of comparable size). Generations k >= k_E, mu(Q) comparable with s_k, comparison of generation and radius in (iii): correct. *Lemma 5.1* correct.

*Atoms (5.2).* (5.1), (5.2) correct; sigma^2(R) <= C uses only the boundedness of T_K on L^2(mu), applied to the indicator of R.

*Lemma 5.2.* This is the main point, and it is right.
(a) (u^i)_Q = (v^i)_Q = 0 by oddness and (u^i v^i)_Q = (kappa^i)_Q by the triangle identity. So the only unbounded product drops out. In the remaining terms one factor is v^e - V_Q or u^e - U_Q, controlled by l(P) = 1 + log^+(s_j/d(P)), whose moments are bounded by Lemma 5.1.
I redid the two-case estimate (|w| <= max d/2 and |w| > max d/2). It is correct, and it does **not** use the boundedness of T_K. So h_Q is bounded for every AD-regular measure, although V_Q may be as large as log.
(b), (c), (d) correct; only (c) uses that T_K is bounded.

*Lemma 5.3.* E_{j-1}(h_j-h_{j-1}) = -E_{j-1}(dU dV), exactly. The energy identity and Cauchy–Schwarz give sum E|dh|^2 <= C(1+sigma V^{1/2}). The last term is h_P = -kappa(P), bounded. Correct.

*Lemma 5.4.* The permutation formula p = -c_M^2(1+8 cos cos cos) recomputed; p >= -2c_M^2 always, p >= 3c_M^2 if one angle is at least 3pi/4. So S <= (mu sigma^2+5F)/3. Correct.

*Lemma 5.5.* (3): in a fat triple the angle at an end point of the shortest side lies in [pi/8, 3pi/4), so the two sides at this vertex differ in direction by at least pi/8, and c_M <= 2/b. If all scales between are good, the total rotation of the best lines is at least c_3; as beta <= C eps, at least c_4/eps scales are needed.
(4): the pairs (y,z) with given scales have mass C s_i s_j, and c_M^2 <= C s_j^{-2}: factor delta^{i-j}. The sum over q = i-j+1 >= c_4/eps of q^2 delta^q tends to 0: this is omega(eps). (5), (6): standard, correct with F1. The absorption in *Corollary 5.6* is legitimate, since V(R) is finite.

*Lemma 5.7.*
- The negation: for each large i a scale with total cost < i^{-6}. The system t_i and the cube Q_i are chosen so that Q_i contains E in B(x_i, delta^{-(i-C)} s_{j_i}). This needs adjacent systems. Correct.
- (5.6): at most 2i steps of size i^{-3}. Correct.
- S_i -> 0 and J_i -> h_* int phi dnu: the average of (u-U_i)(v-V_i)-kappa over Q' is h_{Q'} + (U_{Q'}-U_i)(V_{Q'}-V_i), exactly; the second term tends to 0 because |V_{Q'}-V_i| <= C(1+m).
- (5.8): all terms redone. The product u^i v^i - kappa^i is summed with (3.1) for the Lipschitz function psi. Correct.
- Limit (5.9), (5.10): the kernels are bounded by C_phi, respectively C_phi/(longest side), so neighbourhoods of the diagonals are negligible uniformly in i. kappa disappears except through far atoms. Correct with F2.
- Identification: (3.2), (3.3), Lemma 3.2 give pi times (5.9) and 2 pi times (5.10). So -(2 pi^3/3) h_0 = 2 pi h_*, that is h_* = -(pi^2/3)h_0. I checked this constant numerically (Section 6).
- The number lambda is unique, so the constants for different r_0 agree. nu is not contained in a line because x_i, j_i is a non-flat scale. nu has unbounded support since s_{j_i}/diam E <= C delta^i. Correct.

*Section 5.5.* The bookkeeping of bad scales is right: scales near the ends, scales closer than 4s_l to E\R (Lemma 5.1), non-flat scales. For the last ones each cube Q' is used for boundedly many l and for x in one ancestor of Q'.
(5.11) closes, since all cubes R' have the generation of R and M_{n,k} is finite for fixed n, k. The bound does not depend on n and k. (5.12) and the passage from atoms to beta_mu are correct.
(5.13) is condition (C3) in David–Semmes, Astérisque 193, Section 1 (I read the statement in the numdam scan: beta_1(x,t)^2 dx dt/t is a Carleson measure; regular sets there are unbounded). Adding a line at distance diam E for bounded E is correct.

## 4.4 Theorem D and Corollary E

* By B(b), theta^2 e^{-4i alpha} = h_0 a.e. on the arcs, so h_0 is not 0, theta is constant, and alpha is locally constant mod pi/2. So the pieces are straight.
* Finitely many pieces near a vertex, by linear growth. The logarithm in u_pv forces sum conj a_i^3 = 0, so the directions come in opposite pairs: q = 2 or q = 4. For q = 4 the crossing line gives u_pv a jump 2 pi D at p along the first line. Correct.
* Parallel lines: u_pv on neighbouring lines differs by 2 i pi D e^{-3i alpha}. So N = 1. Correct.
* Corollary E: C and D together. Correct. The hypothesis is needed only for the reflectionless limits with constant h.
* Huovinen's set. With lambda_n the length of the segments of step n and m_n -> infinity very fast, all ratios of consecutive scales tend to infinity, so a blow-up sees at most one transition: a row of equal segments on a line or half-line, two parallel lines or half-lines, or one line or half-line. Correct.
  The shorter argument in the Remark is also correct: at each doubling step the averages of T_K 1 over the two copies differ from that over the parent by about pi D/2. So sum E|dU|^2 diverges, against sigma^2 <= C.
* Remark 7.1 (Cauchy transform across a half-plane) is correct: e^{2i beta}K(w) = 1/w - 2i e^{i beta} b/w^2, b = Im(e^{-i beta}w).

# 5. Supplements by the auditor

**Remark (ii) after Theorem A, with proof.** *Let r_i = x^i(1+e_i), i >= 0, |e_i| <= e_0 small, sum|e_i| < infinity. There are densities theta_i, bounded above and below, such that the sum of theta_i H^1 on |z| = r_i is AD-regular and has vanishing principal value a.e.*
Proof. With m_i = 2 pi r_i theta_i the criterion of Theorem A is theta_i = sum_{n>=1} p_{i,n} theta_{i+n}, where p_{i,n} = 2 rho(1-2rho^2), rho = r_{i+n}/r_i. For small e_0 we have rho < 1/sqrt2, so p_{i,n} > 0. Put s_i = sum_n p_{i,n}. For e = 0 we have s_i = 1; so |s_i-1| <= C sum_n x^n(|e_i|+|e_{i+n}|), and sum_i|s_i-1| < infinity.
Put theta_j^N = 1 for j > N and define theta_i^N by the formula for i = N, N-1, ..., 0. By induction prod_{k>=i} min(1,s_k) <= theta_i^N <= prod_{k>=i} max(1,s_k). A diagonal subsequence, N -> infinity, converges to a solution with the same bounds. QED

**Proposition R (replacement for "General form").** *Let G be a finite family of patterns; a pattern is a finite union Gamma of disjoint closed segments of total length 1 such that the translates Gamma+l, l in Z, are pairwise disjoint. Start with [0,1]. At step n replace every segment J = [p, p+|J|a] of step n-1 by the segments of p + (|J|/N_n) a (l+Gamma_n), l = 0,...,N_n-1, with Gamma_n in G, N_n >= N_*(G) for all n, and N_n -> infinity. Let E be the limit set and mu the measure that gives every segment its length. Then mu is AD-regular, E is purely unrectifiable, and T_K is unbounded on L^2(mu).*
Proof. The segments of step n from one parent J have length comparable with |J|/N_n, and by periodicity mutual distance at least c|J|/N_n. The part of E that comes from a segment J of step n lies within C|J|/N_{n+1} of J; so for N_* large the parts coming from different segments of one step stay separated. As lengths are preserved, mu is AD-regular, and it is uniformly distributed along J up to o(1), n -> infinity.
Let x_i in E, s_i -> 0, and let J_i be the last segment of the history of x_i with |J_i| > s_i, replaced at step n = n_i, t_i = |J_i|/N_{n}. The relatives of J_i have distance at least c|J_i| from it.
If s_i/|J_i| stays bounded below, pass to the parent of J_i; its period is comparable with |J_i|. So we may assume that s_i is comparable with t_i, or that t_i << s_i << |J_i|.
In the first case the limit is a row or half-row of translates of a pattern of G with uniform measure on each segment; in the second case it is uniform measure on a line or half-line. Both are locally segments off a closed discrete set. So by Corollary E boundedness of T_K would imply UR.
But E is purely unrectifiable: at mu-almost every point of a rectifiable part all blow-ups at this point would be uniform measures on a full line, while at every point of E the scales t = |J|/N_n (J the segments of its history) give rows of separated segments. QED
This contains the example "each segment is replaced by a row of N_k segments perpendicular to it".

# 6. Numerical checks (folder `code_audit_A/`, one core, each under 5 minutes)

* `aud1_identities.py`: exact constant of Theorem A; principal values on rings 0-5 below 2e-12; triangle identity, permutation formula, extremal values of cos cos cos (1/8 and -1/2); jump formulas for (1) and (2), exact;
  (1) and (2) on the rings with a non-radial test function, relative errors 2e-15 and 1e-12; B(c) for two arbitrary periodic rows (a graph, a row of closed curves), in the form int_P [2 pi U V-(2 pi^3/3)theta^2 e^{-4i alpha}] dnu = -(2 pi^3/3) D^3, agreement 1e-13.
* `aud2_martingale.py`: random four-corner type sets, depth 3-6: max |h_Q| <= 0.37 while V grows from 1.53 to 3.02 and max |v| from 2.1 to 4.2; martingale identities and the drift formula to rounding error; sum E|dh|^2 <= 0.03 (1+sigma V^{1/2}). Rings plus a segment with touching cells: h_Q bounded at all intermediate levels (at the level of atoms h_P = -kappa(P), which is large there only because centres of touching grid cells can be very close; this cannot happen for the cubes of 5.1). Lemma 5.4 on 260 points.
* `aud3_limit.py`: the constant h_* = -(pi^2/3) h_0 of Lemma 5.7 on a segment with random cells, on the rings and on the 60-degree star, errors 0.002-0.007 at the finest level, independent of the choice of atoms. Rings and star have non-constant h, as they must.
* `aud4_rings_perturbed.py`: Remark (ii): three random sequences of radii, principal values below 3e-12.
* `aud5_huovinen.py`: Huovinen's set after 1, 2, 3 double steps, exact integration over the segments. For K the mean square of the imaginary part of T1 grows linearly in the number of steps; the increase per doubling is 0.7, 1.6, 2.5 for m = 8, 32, 128 (limit (pi/2)^2 = 2.47).
  For the kernel x y^2/|z|^4, for which the set was made, E|T1|^2 stays below 0.03. So the description of the set in the new version is the right one, and the Remark after Corollary E is confirmed.

# 7. Literature and novelty

*Read:* Jaye–Nazarov, arXiv:1307.3678 ("Three revolutions in the kernel are worse than one"), 1307.1156, 1409.8556, 1507.08329; Chunaev–Mateu–Tolsa, 1607.07663 and 1803.02854 (statements); Jaye–Merchán, 2103.01155 (introduction); Hytönen–Kairema, 1012.1985; David–Semmes, Astérisque 193, Section 1.
Huovinen 2001: text of the construction through a search index, the publisher's page being closed; Huovinen's thesis only as quoted by Jaye and Nazarov.

* **Jaye–Nazarov 1307.3678.** Theorem 1.1: a purely unrectifiable measure with linear growth and T_K bounded; it is not AD-regular. They write that an AD-regular example "would be of interest" and that they could not construct one. Theorems A–E do not decide this. Corollary E removes one natural class.
* **Huovinen.** (i) Thesis, for K: AD-regular and principal values a.e. => rectifiable. Consistent with A. (ii) 2001: a purely unrectifiable AD-regular set for the kernel Re z/|z|^2 - (Re z)^3/|z|^4. Corollary E (or the shorter Remark after it) shows that T_K is unbounded on this set. I found no earlier statement of this.
* **Chunaev–Mateu–Tolsa.** Bounded <=> UR for (Re z)^3/|z|^4 + t Re z/|z|^2 with t in (-2,-sqrt2) (2016), and control of the Cauchy transform for t in (-t_0,0), t_0 < 3/4 (2018). Re K = 4 (Re z)^3/|z|^4 - 3 Re z/|z|^2 is the case t = -3/4, outside both ranges. No conflict, no overlap.
* **Jaye–Merchán** (Adv. Math. 2022), kernel z^k/|z|^{k+1}: principal values only.
* **December 2026.** I scanned the arXiv listings of November and December 2026 (up to 21 December) in math.CA, MG, AP, CV and FA by title (about 5300 entries with cross-lists), and made abstract searches for reflectionless measures, Huovinen, Menger curvature, odd kernels, David–Semmes. Nothing on K, on AD-regular examples or on an identity like (2).
  Nearest (abstracts read): M. Cao, arXiv:2612.21895 (David–Semmes problem in the Heisenberg group, Riesz kernels), Bate–Hyde–Schul, 2612.24157 (metric planes), Chen–Liu–Liu, 2609.32179 (rigidity of reflectionless Riesz measures under finite energy), Tolsa's survey 2607.16457 (Question 4.10: reflectionless measures of the Riesz transform; K is not mentioned). None is relevant for the claims.

**Novelty verdict:** A, B, C, D, E: NEW AS FAR AS WE CAN TELL, with the credits in F5.

# 8. Wording accepted for the sheet

\begin{itemize}
\item[(7)] \emph{A conservation law, and no example of Huovinen's type.} Let $\nu$ be AD-regular with unbounded support and reflectionless for $K$: in the weak sense $K*\nu$ is a constant $\lambda$ on $\nu$ (integrals normalized at infinity). Put $u=K*\nu-\lambda$ and $C=\frac1z*\nu$. Then $\bar\partial(uC^2)+\frac13\partial(C^3)=-\frac{2\pi^3}3h\nu$ with a bounded density $h$. Where the support is locally a $C^1$ arc with tangent angle $\alpha$ and $\nu=\theta\,\mathcal H^1$, one has $h=\theta^2e^{-4i\alpha}$ almost everywhere.
If $T_K$ is bounded on $L^2(\mu)$, $\mu$ is AD-regular and $\mu$ is not uniformly rectifiable, then some blow-up limit of $\mu$ (with moving centres) is reflectionless, has constant $h$, and is not contained in a line. The support of such a limit cannot be locally a $C^1$ arc off a closed discrete set.
Hence no AD-regular set all of whose blow-up limits have this form answers the question. In particular $T_K$ is unbounded on Huovinen's purely unrectifiable set.
\item[(8)] \emph{Compact balanced sets.} The circles $|z|=x^i$, $i\ge0$, $x=\frac{3-\sqrt5}2$, with arclength form a compactly supported AD-regular (and rectifiable) measure on which $T_K$ is bounded and whose principal value for $K$ vanishes almost everywhere. So reflectionless AD-regular measures are not only lines and $60^\circ$ stars.
\end{itemize}
\emph{Still open:} whether there is a reflectionless AD-regular measure with constant $h$ and unbounded support that is not contained in a line. If there is none, the answer to the question is no.

The sentence of the sheet that lists "Huovinen-type sets" as open must be replaced by this one.
