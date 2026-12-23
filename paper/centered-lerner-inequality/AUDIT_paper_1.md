Curated by Paata Ivanisvili

# Paper audit 1: `paper/centered-lerner-inequality` (problem N023)

Start 22:27 PT, end 23:12 PT, Monday 21 December 2026.

| file | md5 |
|---|---|
| `main.tex` at the start and at the end | `e0f2f53ac5cd7ba731a76cc012db224a` |
| `main.pdf` (its text is identical to that of my own build) | `61f1037d450bf5eac141236c702e8982` |
| `code_audit1/fixes.diff` | `c6f36e8c0cb2ddc8a1768849b955b567` |
| `main.tex` after `fixes.diff` | `f6cf8215ef1e0292d576ef73190d4f78` |
| `code_audit1/optional_section7.diff` | `4def2fcc5fdf282bb78bc629f2043715` |

## 1. Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 8** (all editorial; exact texts in Section 7, all in `code_audit1/fixes.diff`).

Every numbered statement is correct as printed, and every proof is complete. The proofs that nobody except the author had checked in this form (Lemma 4.1, Proposition 4(b), Proposition 6, Remark 7.2 for n <= 2) are correct. The paper claims nothing beyond its theorems, and the earlier work is credited correctly, with one small exception (M3).

| statement | result |
|---|---|
| Theorem 1 | correct; all n >= 1, all K, all 0 <= f in L^p; C depends only on n and p |
| Theorem 2 | correct, also at p = n/(n-2) |
| Theorem 3 and the two claims after it (N <= C(n) Lambda^{2/n}; the exponent is best possible) | correct |
| Propositions 4(a), 4(b), 5, 6 | correct; derived again below |
| Lemmas 2.1, 3.1, 4.1, 5.2, 6.1, 8.1, 8.2, 8.3, Proposition 5.1 | correct |
| Remarks 7.1, 7.2 | correct, 7.2 for all n >= 1 |

## 2. The new or shortened proofs

**Lemma 4.1.** Both bounds are invariant under K -> VK, so "no normalization" costs nothing; the question is only whether the constants are really uniform. I checked each line.
- (4.1): (3/4)z + (1/4)L is in L, has measure 4^{-n}|L|, and <x,theta> >= (3/4 - 1/4)h_L there. This gives 4^{-n}/4.
- Log-concavity: f(x) = |K|^{-j}|K_x| holds at every point (the convolution is defined everywhere), and (1-t)K_x + tK_{x'} is in K_{(1-t)x+tx'} coordinate by coordinate. Inequality (5.1) of Ball is exactly the multiplicative form that is used. The case of an empty K_x is trivial because 0 < t < 1.
- L is a convex body: bounded (f has support jK), closed and with interior points for j >= 2 because f is continuous; L = K for j = 1.
- (4.3): x/lambda is not in L for 1 <= lambda < q(x), so f(x) < f(0)e^{-lambda}. Correct, also if f(x) = 0.
- (4.4): 1 >= f(0)|L|/e and 1 <= e f(0) n!|L|. Correct.
- The chain for the second moment: the factor on the left is (1/(e n!))(1/e)4^{-n-1}, the factor on the right is e * n(n+1)! * e. With (4.2) this gives j h_K^2 <= 4^{n+1}e^2 n(n+1)! h_L^2 and h_L^2 <= e^2 n! 4^{n+1} j h_K^2. The number a^2 = 4^{n+1}e^2 n(n+1)! dominates both factors. So L lies between sqrt(j)K/a and a sqrt(j)K for every j >= 1 and every K, with a = a(n).
- C_1 = e a^n and c_1 = 1/(e^2 n! a^n) <= 1/a: correct, and c_1 <= 1 <= C_1.

**Remark 7.2, in particular n <= 2.** G_t = int |rB| (-d/dr G_t)(r) (|rB|^{-1} 1_{rB}) dr is an average, so M_H f <= M_B f everywhere; G_t*f -> f a.e.; M_H is monotone and sublinear, M_H f is lower semicontinuous, and G_t*(f(lambda .)) = (G_{lambda^2 t}*f)(lambda .). So Lemmas 2.1(c), (d), 3.1 and 6.1 hold for M_H. For E in B, |E| = delta|B|, t = delta^{2/n}: G_{jt}*1_E <= omega_n(4 pi j)^{-n/2} everywhere, and at least e^{-1} times this on B for j >= m, the smallest integer >= delta^{-2/n}. For n <= 2, Lemma 3.1 gives on B
M_H^J 1_E >= e^{-1} C S(m,J)/(1 + C S(1,J)), where S(i,J) is the sum of j^{-n/2} over i <= j <= J and C = omega_n(4 pi)^{-n/2}. Since S(1,J) -> infinity, this tends to 1/e, so it is at least 1/(2e) for some J = J(n,delta). Lemma 5.2 uses the operator only through the hypothesis, monotonicity and homogeneity (the covering uses the averages over balls), so it holds for M_H with b = 1/(2e). For small delta the factor b^p/(2*3^n delta) exceeds 2^p for every 1 < p < infinity. So the remark is correct for n = 1, 2 and all p, and for n >= 3 in the same way. The statement on Theorem 2 follows from f <= M_H f <= M_B f.

**Proposition 4(b)** and **Proposition 6**: see Section 4.

## 3. Theorems 1 to 3

- *Operator and class of functions.* The poster and arXiv:1602.05895, Section 1.1, take a compact convex symmetric K with non-empty interior, all sets S = x + rK, and M_0 f(x) = sup of the averages over the S with center x. This is M_K. Closed and open bodies give the same averages (the boundary is a null set). The operators M_{K,lambda} agree with those of the source, and M_{K,lambda}f >= M_K f is clear (take z = x).
- *Lemma 2.1.* Constants 3^n, 3^n and 3^n 2^p p/(p-1) are correct and do not depend on K.
- *Lemma 3.1.* The induction uses S_{i+1} = 1_E + psi*S_i, S_{i+1} <= S_J <= H a.e. on E, M^i 1_E = 1 a.e. on E, and psi*u <= Mu for u = M^i 1_E, 0 <= u <= 1. Complete.
- *(5.1), Proposition 5.1.* If x, y in K, then (x-y)/s is in (2/s)K, and 2/s <= c_1 sqrt(j) is the condition j >= 4/(c_1 s)^2. With s = delta^{1/n}: n >= 3, denominator <= 1 + 3C_1 (zeta(3/2) = 2.61...), numerator >= c_1 2^{-n/2} m^{-(n-2)/2}, m <= 5/(c_1 s)^2, quotient >= c_2 delta^{(n-2)/n}. For n <= 2 the quotient tends to c_1/C_1, and m and J depend only on n and delta. Correct.
- *Lemma 5.2.* r(x) exists because the density is continuous in r, tends to 1 at 0 and to 0 at infinity, and delta < 1. The density of E in the triples is less than delta because r(x_i) is maximal. Correct, factor (2*3^n delta)^{-1}.
- *Theorem 3.* delta = 1/(2 Lambda) gives 3^{-n} Lambda|E| and b >= c_2 Lambda^{-gamma}/2. N = 2m <= C(n) Lambda^{2/n} for n >= 3. If the exponent gamma_n could be replaced by g, the example u would give Lambda <= C Lambda^{gn/(n-2)} for all Lambda, so g >= (n-2)/n.
- *Theorem 1.* p gamma < 1 is exactly the assumption on p; the factor is c_2^p delta^{-(1-p gamma)}/(2*3^n). N depends only on n and p, and C = sum of kappa(n,p)^i. The passage to A = (1+C^{-p})^{1/p} is correct.
- *Theorem 2.* Newton's theorem gives A_r u <= u. For p = n/(n-2) one has epsilon = 0, the left side of (7.1) is at most n omega_n log 2 + C(n), and ||f_R||_p^p >= n omega_n log R. The invariance (2.1) gives ellipsoids. This agrees with Proposition 3.1 of the companion paper (ratio^p <= 1 + K_n/log(R/2)).
- *Remark 7.1.* Correct; in (7.1) the constant depends only on n because (n-1)/(n-2) <= p <= n/(n-2).

## 4. Propositions 4 to 6, second derivation

**4(a).** Exponents for which the inequality holds form an interval starting at 1 (Jensen with theta = q/p, constant A^{p/q}); exponents with a non-zero fixed point form an upper half-line, because v_K is a lower bound of every fixed point up to a factor and 0 < v_K <= 1; the two sets are disjoint. This is (a).

**4(b).** Put p_1 = n/(n-2) = 1/gamma. By Lemma 5.2(b), Lemma 6.1 and continuity in p it is enough to find one delta < 1 and one N with M^N 1_E >= C_0 delta^gamma a.e. on Q for all E of density delta in Q, where C_0^{p_1} = 3^n 2^{p_1+2}. Let E in K, |E| = s^n|K|, and look at E at the scale eta s.
- *Spread case, A_{eta s}1_E < eta everywhere.* The probability that the walk with steps in eta s K is in E after j steps is at most min(eta, C eta^{-n}j^{-n/2}). The two bounds cross at j of the order eta^{-2-2/n}, so the expected number of visits is at most C eta^{-1-2/n} for every starting point. For starting points in K it is at least c eta^{-n}(eta s)^{n-2} = c eta^{-2}s^{n-2}. The quotient is c eta^{-gamma}s^{n-2}, which is C_0 delta^gamma for small eta.
- *Concentrated case.* E has density >= eta in some x + eta s K with ||x||_K <= 2. Then M^J 1_E >= c_2 eta^gamma there, and further iterates reach (c_2/2)eta^gamma a(R) on K with R = 3/(eta s), in a number of steps that depends only on K and R (compactness; the sets are open and increase). Since s^{n-2} = (3/eta)^{n-2}R^{2-n}, this is C_0 delta^gamma as soon as R^{n-2}a(R) >= C(n,eta).
- *R^{n-2}a(R) is unbounded.* Otherwise Proposition 5.1, applied to F = {v > lambda} in RK, gives lambda c_2(|F|/|RK|)^gamma <= a(R/2) <= C R^{2-n}, that is |F| <= C lambda^{-p_1} for all R; so v is in L^q for all q > p_1 and q_0 <= p_1.

The order of the choices (eta, then R and s = 3/(eta R), then N) is right, N does not depend on E, and R^{n-2}a(R) is large for arbitrarily large R because it is bounded on bounded sets. All exponents of eta were also checked by computer algebra. The result is consistent with the stronger inequality 1 + (2/n)q_0 <= p_0 of the target folder.

**5.** Independent version with three regions. Let kappa > 0. For ||t|| <= l the integral of (M_K f_l)^p is at most (1+eps)^p l^k|K_2|. For l < ||t|| <= (1+kappa)l it is at most ((1+kappa)^k - 1)(1+eps)^p l^k|K_2|. For ||t|| > (1+kappa)l only r >= kappa l matter, and the integral is at most C(k,p) l^k|K_2| ||Phi_{kappa l}||_p^p, which is o(l^k). So the limit superior of the ratio is at most (1+eps)^p(1+kappa)^k. This confirms the statement; the printed integral over sigma is the same estimate in one formula and is correct (rho = l(1+sigma), power k-1, factor k). Theorem 2 gives the last claim.

**6.** *First inequality:* Proposition 5 with d = n-1 and Proposition 4(a). *Lemma 8.2:* correct; the minimum of w - U_eps is attained in the open set for small eps, and the covariance of rK is r^2 times the identity, so the second order term is eps n r^2. *Lemma 8.3:* ball condition rho <= 2<zeta,y>, density pi_d = 4 d lambda P(xi_1 > lambda), total mass d E xi_1^2 = 1, second moment 3/(2(d+2)), losses 0.0025/|y|^2 and at most 0.06, sqrt(D)b -> sqrt3 - z >= 0.232, interval length 2 sqrt3 |y|/sqrt(d+2): all correct. As an independent check I computed the limit: in the variable w = sqrt(D) tau/|y'| the interval for tau becomes the whole line, because |y'| is of the order d^{-1/2}. So A_r h(x) tends to theta (pi/6)^{1/2}e^{z^2/2}, uniformly for 1.1 <= z <= 1.5, where 0.9975 <= theta <= 1 is the loss at R_*. This is at least 1.3217. Numerical integration gives 1.3219 for d = 10^6 and values above 1.32 for all d >= 100 tested. So the bound 1.2 has a margin.
*Facts (i)-(iv):* (i) and (ii) are applications of Lemma 8.2 with correct boundary values; (iii) holds because v >= mu(R) on RB and M_K commutes with dilations; in (iv) the boundary function 1 + 0.2 chi lies below w R_*^{2-n} on the sphere, the kernel is |x|^{2-n} times the interior kernel at x/|x|^2, and at |x| = 2n the gain tends to 0.2 * 0.6065 * 0.1377 = 0.0167 > 0.01. *Conclusion:* mu(Gamma^k) >= Gamma^{-beta k}, v >= c|x|^{-beta}, q_0 >= n/beta, and n/beta > (n-1)/(n-3) is equivalent to (n-1)log(1.01)/log(Gamma) > 2. The gain per scale is of the order 1/log n, the required gain is 2/(n-1), so "n large" is enough. (The last inequality holds from n = 4000 on in my table.)

**The sentence on the cube and the cross-polytope** (Section 1.3) quotes Zbarsky, who only says "we have verified". I checked it: for |K|^{-1} int x_i^4 = m_4 and |K|^{-1} int x_i^2x_j^2 = m_22 the quartic term is (m_4 - 3m_22) times the sum of the fourth derivatives d_i^4 of |x|^{2-n}. This sum is c_n P(x)|x|^{-n-6} with P = sum x_i^4 - 3|x|^4/(n+2) and P(e_1) = (n-1)/(n+2). Moreover m_4 - 3m_22 = 9/5 - 3 = -6/5 for the isotropic cube, and m_4 = 6 m_22 for the cross-polytope. So the condition holds for both.

## 5. Abstract, introduction, credit, literature

Sources opened: the poster (archived copy), arXiv:1602.05895, 1807.04399 (also the printed first page), 1908.08425, 1908.08487, math/0409017, 2609.12440, 2610.10247, 2612.32660, Korry (printed version), Kinnunen and Martio (full text), Lerner 2010 (author's copy), Ball, Lovasz and Vempala (authors' copy), the companion paper.

| claim | result |
|---|---|
| quotation from the poster; Remark 1 there | word for word |
| Lerner: (p/(p-1))^{1/p} on the line, uncentered; question in higher dimensions | Lerner 2010, Section 4; arXiv:1602.05895, Section 1.1 |
| constant (1 + b_n/(p-1))^{1/p}; epsilon(n,p,lambda) tends to 0 in general | arXiv:1602.05895, Sections 2 and 1.1 |
| Ivanisvili-Zbarsky Theorem 1; Perez Lazaro Theorem 1.1; Zbarsky Theorem 1, Remark 2 (quotation), Theorem 3, Question 4 | correct; the quotation is word for word. The journal page of Zbarsky's paper shows the same number for Lemma 5 (one counter for all statements), so the numbering of the arXiv version is used there too |
| Korry Theorem 1; Fiorenza via Kinnunen-Martio Remark 2.3; Theorem 2.5 and Koosis; Martin-Soria Theorem 3.5 | correct |
| Ball (5.1); Lovasz-Vempala Theorem 5.14 | correct |
| journal data (volume, number, pages) | agree with the registration data of the DOIs |

Search for earlier work: the works that cite [6] ([13], [15] and a survey on fixed points of the uncentered operator; for the other papers the citation databases gave no answer today), five searches in the preprint listings, six web searches, and two recent related preprints (arXiv:2211.15147, 2601.19272: only the uncentered operator). Nothing on the range 1 < p < n/(n-2), n >= 3, beyond exponents close to 1. The list of new results in Section 1.4 is correct after M3. The abstract agrees with the theorems; its "if and only if" sentence is equivalent to Proposition 4(b) by Proposition 4(a).

Compared with the sheet N023: additional in the paper are ellipsoids in Theorem 2, Propositions 4 to 6, Remarks 7.1 and 7.2, and the two claims after Theorem 3. All have complete proofs in the paper, checked above.

## 6. Form

Three runs of the typesetting program: no error, no warning, no overfull or underfull box, 12 pages. Author line, metadata and the acknowledgment sentence are as prescribed. No undefined symbols except M4. All 15 references are cited. The text is short and clear.

## 7. Issues (all MINOR) and exact replacements

Each old text occurs exactly once in `main.tex`.

**M1. The poster [4]: unsupported year, dead link.** The poster has no date. The file of the archived copy is dated 14 April 2015, and the address given is dead. Two other papers of this project (`maximal-lower-bound`, `mini-observations`) already cite the archived copy as undated. The sheet N023 also says 2013.
- old: `poster, Michigan State University and Kent State University, 2013, formerly at \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.`
- new: `undated poster (PDF dated April 2015), Michigan State University and Kent State University, \url{https://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.`

**M2. The remark after Lemma 3.1.** Lemma 3.1 does not assume that psi is even; then psi^{*j}*1_E(x) belongs to the walk with step density psi(-.). Also H is an essential supremum, so the lower bound S_J(x)/H can fail at exceptional points x; both statements hold for almost every x.
- old: `has independent steps with density $\psi$. The probability of at least one visit is at least $S_J(x)/H$ by the strong Markov property, and for almost every $x$ it is at most $M^J\one_E(x)$.`
- new: `has independent steps with density $\psi(-\,\cdot\,)$; below, $\psi$ is even. For almost every $x$ the probability of at least one visit is at least $S_J(x)/H$, by the strong Markov property, and at most $M^J\one_E(x)$.`

**M3. The list of new results.** For n >= 3 and p close to 1 the inequality was known, as the same section says.
- old: `the following is new: Theorem~\ref{thm:main} for $n\ge3$, the uniformity`
- new: `the following is new: Theorem~\ref{thm:main} for $n\ge3$ in the whole range $1<p<\frac n{n-2}$, the uniformity`

**M4. Abstract: the letter s is not explained.**
- old: `random walks with steps uniformly distributed in $sK$, and these`
- new: `random walks with steps uniformly distributed in a multiple of $K$, and these`

**M5. Section 1.1: the quotation is from a panel of the poster.**
- old: `They asked \cite[``Conclusions and Questions'']{IJN13}:`
- new: `They asked \cite[panel ``Conclusions and Questions'']{IJN13}:`

**M6. Lemma 2.1(a): x_i and r_i are not introduced.**
- old: `Let $Q_i=x_i+r_iK$, $1\le i\le m$. There is`
- new: `Let $Q_i=x_i+r_iK$ with $x_i\in\R^n$ and $r_i>0$, $1\le i\le m$. There is`

**M7. Section 8.5, Conclusion: one step is missing.** The last inequality uses beta > 0.
- old: `and get $v(x)\ge\mu(\Gamma^k)\ge\Gamma^{-\beta}|x|^{-\beta}$.`
- new: `and get $v(x)\ge\mu(\Gamma^k)\ge\Gamma^{-\beta k}\ge\Gamma^{-\beta}|x|^{-\beta}$, because $\beta>0$.`

**M8. Spelling: "centre" next to "centered".**
- old: `an ellipsoid with centre $0$`, new: `an ellipsoid with center $0$`
- old: `is the centre of a set $Q_x=x+r_xK$`, new: `is the center of a set $Q_x=x+r_xK$`

All replacements together (`patch -p1` inside a copy of the paper folder) compile without warnings, 12 pages.

Optional, not in the diff: "Proposition 5" and "Proposition 5.1" are different statements; a reader may confuse them. "Bounded" in Lemma 8.2 is not needed.

**Optional improvement of Section 7 (`code_audit1/optional_section7.diff`).** The printed proof of Theorem 2 and Remark 7.1 are correct. A test function without truncation is simpler, treats all p >= n/(n-2) at once, and gives more in Remark 7.1: the best constant satisfies C >= c(n)/epsilon instead of C^p >= c(n)/epsilon, where epsilon = n - (n-2)p.
Take f_a = min(1,|x|^{-a}) with n-2 <= a <= b < n-1. By Newton's theorem the mean value of |y|^{2-n} over a sphere with center e, |e| = 1, is at most 1. The derivative of |y|^{-a} in a is at most |y|^{-b}log(1/|y|) for |y| < 1 and at most 0 for |y| >= 1. The normalized measure of {|y| < t} on the sphere is at most C(n)t^{n-1} for all radii and 0 < t <= 1, so the mean of |y|^{-b}log(1/|y|)1_{|y|<1} is bounded by C(n,b). Hence A_r|.|^{-a}(e) <= 1 + C(n,b)(a-n+2) for all r, and by homogeneity 0 <= Mf_a - f_a <= C(n,b)(a-n+2)f_a almost everywhere. For p >= n/(n-2) let a decrease to n-2. For p < n/(n-2) let a decrease to n/p; there n/p - (n-2) = epsilon/p.
The diff contains the complete text; it can be applied before or after `fixes.diff`, and both together compile without warnings on 12 pages. The text is new, so it needs a second reading if it is used.

## 8. Computations (`code_audit1/`, one process, floating point except for the first file; evidence only)

| script | content | result |
|---|---|---|
| `exponents.py` | computer algebra: all exponents and constants of Sections 2, 4, 6, 7, 8.3, 8.5 | all identities hold; 0.93(pi/6)^{1/2}e^{0.605} = 1.2323, P(1.1<\|Z\|<1.5) = 0.13772 |
| `lemma41.py` | (4.3), (4.4) and the comparison of L and K for cubes (n = 1, 2, 3), hexagon and disc, j <= 50 | hold; h_L/(sqrt(j)h_K) is between 0.40 and 0.90, a is between 15 and 369 |
| `lemma83.py` | law of \|y'\| against simulation; A_r h for 30 <= d <= 10^6; exterior Poisson kernel; fact (iv) | consistent; min A_r h = 1.3068 (d = 30), 1.3219 (d = 10^6) |
| `hitting_product.py` | Lemma 3.1 for the lattice operators on Z and Z^2; the inequality of Section 8.4 for d = k = 1, p = 2, 3 | hold |
| `powers.py` | optional improvement: (c_a - 1)/(a-n+2) for n = 3, 4, 6, where c_a = sup_r A_r\|.\|^{-a}(e) | bounded; 0.140, 0.250, 0.417 for a-n+2 = 0.001 |
| `local_cube3.py` | Proposition 5.1 for the cube in dimension 3 on a lattice | with 80 iterates the minimum over Q is at least 0.119 delta^{1/3} for delta down to 0.0017, while one iterate gives 0.002 delta^{1/3} (functions cut off outside a box, so these are lower bounds) |

Not checked: the journal versions of [5] and [13] (section and theorem numbers were compared with the arXiv versions).
