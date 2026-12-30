Curated by Paata Ivanisvili

# N213, Task D1: report of the hostile auditor

Target: n213_D1_audit_version/constructor_D1.md (md5 e9ad511940adb171c12569ae18d4e840, "the text") with chkD1.py (md5 21c8d8180105ec110d1778845d1f70db). No blind reconstruction and no other audit of this target was opened. Notation as in the text; q = p/2, kappa = 1-1/q = 1-2/p.

## 0. Verdicts
| Claim | Verdict |
|---|---|
| Lemma 1 | VALID. It is even true with kappa in place of kappa^2, and kappa is optimal (Section 3, D1) |
| Lemma 2 | VALID; the constant kappa^2 is optimal |
| Theorem 1 (finite Omega) | VALID |
| Corollary (uniform measure on the cube, all n, all p >= 2) | VALID, with the exact constants |
| "every reversible Markov chain with a spectral gap" | VALID WITH FIXES (F1): correct for finite chains; for infinite chains (P) must hold for all h, otherwise false |
| Section 3, inequality (3) and the reduction of (STAR) to (KEY_d) | VALID WITH FIXES (F2): (3) and the implication are correct, but the condition (KEY_d) with the exact d is FALSE for d = 3 (explicit example); replace it by the weaker condition with kappa |

No fatal error. New is the constant 1, not the fact that such an inequality holds with some c_p > 0 (Section 6).

## 1. Table: step - what I checked - result
| Step | What I checked | Result |
|---|---|---|
| (P) for Hilbert valued h | f has finitely many values: finite dimensional span, sum over coordinates | correct |
| Cube satisfies (P) | (h(x)-h(x^j))^2/4 = (D_jh)^2, mean of the sum = sum_S abs(S) h^(S)^2; K(x,x^j) = 2^{-n} counted once for each ordered pair | correct, equality in degree 1 |
| Lemma 1, form (1) | 4G_p = 2A^{2q}+2B^{2q}-4^{1-q}abs(a+b)^{2q}; <h_0(a),h_0(b)> = A^qB^qc also if A or B = 0 | correct |
| Reduction to c = +-1 | left side affine, right side convex in c because A^2+B^2+2ABc >= 0 and q >= 1; so (left-right) is concave and its minimum is at an end point | correct |
| c = 1 | C = theta(2-theta); derivative; sinh((2-theta)v) >= ((2-theta)/theta) sinh(theta v); (2-theta)^2 >= 2-2theta+theta^2 | correct |
| A or B = 0 | both sides of (1) are continuous on [0,oo)^2; the inequality becomes 1-kappa^2 >= 4^{1-q}, the same as for c = -1 | correct |
| c = -1 | superadditivity of s^q; (2q-1)4^{q-1}/q^2 = 1 at q = 1, logarithmic derivative >= log 4-2/3 > 0 (2q^2-4q+3 has negative discriminant) | correct |
| q -> 1, q -> oo | q = 1: equality for all a,b; q -> oo: 1-kappa^2 ~ 2/q against 4^{1-q} | no problem |
| Lemma 2, exchange | independence gives E[b a^{q-1}X] = E abs(X) E h_0(X), E[b^qX] = E[b^q]E X = 0; the integrand is antisymmetric up to u -> u' (u = u(X), the same function for X') | correct |
| Lemma 2, atoms at 0 | if a = 0 or b = 0, all integrands are 0 whatever unit vector is chosen; ab<u,u'> = <X,X'> always; q = 1: both sides 0 | correct |
| Lemma 2, pointwise step | (ab = r^2) reduces to sinh(kappa z) <= kappa sinh z, z = qw | correct |
| Theorem 1 | Var h_0(f) + Var h_1(f) = E abs(f)^p - abs(E h_0(f))^2 + kappa^2 Var(abs(f)^q); this is where E f = 0 enters | correct |
| rho A'(rho) | A = sum_B rho^{abs(B)}(1-rho)^{n-abs(B)}a(B); rho_j dA/drho_j = E[1(j in B)(a(B)-a(B-j))], since 1(j in B) is independent of B-j; a(B-j) = norm(E_jf_B)_p^p. Verified in exact rational arithmetic, too | correct |
| B = empty; rho = 0 | f_empty = E f = 0; A(0) = 0 | correct |
| (3) | sum K abs(h(x)-h(y))^2/4 = <Nh,h>, N = sum of the D_j; abs(R) = abs(f)^q | correct |
| (KEY_d) => (STAR) | <NR,R> = d norm(R)^2+<(N-d)_+R,R>-<(d-N)_+R,R> and min(N,d) <= N; d = 1 is Lemma 2 | correct |
| chkD1.py | tests c = +-1 (enough) and real X only; the "hyperbolic form 0" in the output comes from the branch q >= 10 and says nothing; Step 2 is printed, not asserted | harmless; my own tests in Section 4 |

## 2. Issues and complete fixes

**F1 (to be fixed, if infinite chains are meant; last sentence of Section 0).** *The problem.* For infinite Omega "reversible chain with a spectral gap" gives (P) only for h in the domain of the Dirichlet form, and this is not enough. *Example.* Omega = {1,2,...} x {+,-}, pi(k,+-) = 2^{-k-1}, weights K = 4^k on the edges (k,s)-(k+1,s), s = +-. The sum of 4^{-k} is finite, so every h of finite energy has limits h(oo,+), h(oo,-). Glue the two ends: domain = {h of finite energy, h(oo,+) = h(oo,-)}. This is the form of a conservative irreducible reversible chain with a positive spectral gap (abs(h(k,s)-h(oo))^2 <= C energy(h)); multiply K by a constant to get (P) on the domain. For f = +1 on the first branch and -1 on the second one E f = 0 and sum K G_p(f(x),f(y)) = 0, but E abs(f)^p = 1. (Here (P) fails for h = f, which is not in the domain.)
*Fix.* Replace the sentence by: "Let (Omega,pi) be a probability space and K a symmetric sigma-finite measure on Omega x Omega whose marginals are absolutely continuous with respect to pi, such that (P) holds for all bounded real h (the left side may be infinite). Then Theorem 1 holds for all f in L^p(pi;H) with E f = 0. In particular, for a reversible Markov chain X_0, X_1, ... in discrete time with spectral gap g (that is, <Ph,h> <= (1-g) norm(h)^2 for E h = 0)
 E abs((f(X_0)+f(X_1))/2)^p <= (1-g/2) E abs(f)^p, p >= 2, E f = 0."
*Proof.* (P) extends to h in L^2(pi) by truncation at +-M (differences do not increase, the variance converges), and to vector valued h by summation over an orthonormal basis of the separable space in which f lies a.s. As f is in L^p, h_0(f) and abs(f)^q are in L^2, and all means in the proof of Lemma 2 are finite (E ab^q = E abs(X) E abs(X)^q). The rest is unchanged. For the chain take K = (2/g) pi(dx)P(x,dy): the left side of (P) is <(1-P)h,h>/g. QED
Reversibility is not needed if K is symmetrized: G_p is symmetric.

**F2 (to be fixed; Section 3, the condition (KEY_d)).** (3) and "(KEY_d) implies (STAR)" are correct, but (KEY_d) with the exact d is false.
*Example.* n = 5, d = 3, f = e_3(x_1,...,x_5) (sum of all products of three variables). abs(f) = 10 if all x_j are equal (probability 1/16), else abs(f) = 2; f is odd. R has the level-1 coefficients (10^q-5*2^q)/16 (five of them), so <(3-N)_+R,R> = 10(10^q-5*2^q)^2/256; abs(R) = 2^q+(10^q-2^q)1(all equal) has coefficients (10^q-2^q)/16 at the 10 sets of size 2 and the 5 sets of size 4, so <min(N,3)abs(R),abs(R)> = 35(10^q-2^q)^2/256. The quotient of the two sides of (KEY_3) is
 (2/7) ((5^q-5)/(kappa(5^q-1)))^2 = 1.0445 for p = 2.5, and > 1 for 2 < p < 2.7207 (limit 1.156 for p -> 2).
Checked by full enumeration with 40 digits. (STAR) itself holds for this f, with room.
*For large d (KEY_d) fails for every p > 2*, if Theorem 5 of B. Cortooms (preprint cited on the sheet, not refereed, not checked by me) is right: there are real f in T_d with E abs(f)^{p-2}f Nf <= (2/p+o(1))d E abs(f)^p. By Stroock-Varopoulos <NR,R> <= (p^2/(4(p-1)))(2/p+o(1))d norm(R)^2, and <N abs(R),abs(R)> <= <NR,R>. So the right side of (3) is at most (1+kappa^2)(p/(2(p-1))+o(1))d norm(R)^2 = ((p^2-2p+2)/(p^2-p)+o(1))d norm(R)^2, which is less than d norm(R)^2. (The variant of the text with cd in place of d is not excluded by this for c < (p^2-2p+2)/(p^2-p).)
*Fix.* By D1 below, (3) holds with kappa in place of kappa^2:
 (3') sum_j(norm(f)_p^p-norm(E_jf)_p^p) >= <NR,R>+kappa <N abs(R),abs(R)>.
So (STAR) with cd follows from the weaker condition
 (KEY'_D) <(D-N)_+R,R> <= <(N-D)_+R,R>+kappa <N abs(R),abs(R)> for f in T_d, D = cd.
In the computation above (1+kappa)p/(2(p-1)) = 1 exactly: kappa is the critical constant, and (KEY'_D) with D = (1-o(1))d is not contradicted. In my small tests (n <= 5, d = 2, 3) the left side was at most 0.6 times the right side, even with min(N,d) in place of N. This is no proof.

**F3 (cosmetic).** Define in Section 3: N = sum_j D_j (number operator), T_d = functions without Fourier coefficients of level < d, (STAR): sum_j(norm(f)_p^p-norm(E_jf)_p^p) >= d norm(f)_p^p. In Lemma 2 say that u is a fixed unit vector where X = 0. In chkD1.py assert the second step and drop the branch "if q<10 else 0".

**F4 (credit).** Name the source of the scheme (Section 6): Heilman-Mossel-Oleszkiewicz, Lemmas 2.3, 2.4, Theorem 1.18.

## 3. The deciding points, own derivation

**D1 (Lemma 1 with the optimal constant).** *For p >= 2 and a, b in H:* abs(h_0(a)-h_0(b))^2+kappa(abs(a)^q-abs(b)^q)^2 <= 4G_p(a,b), *and kappa cannot be replaced by a larger number.*
*Proof.* As in the text one has to show, with A = abs(a), B = abs(b), <a,b> = ABc,
 A^{2q}+B^{2q}+2A^qB^qc-kappa(A^q-B^q)^2 >= 4^{1-q}(A^2+B^2+2ABc)^q,
and since the left side is affine and the right side convex in c, only for c = +-1. *c = -1:* the left side is (1/q)(A^q-B^q)^2 >= (1/q)abs(A-B)^{2q}, and 1/q >= 4^{1-q}, because 4^{q-1} >= 1+(q-1)log 4 >= q. *c = 1:* let A = e^w, B = e^{-w}, v = qw, theta = 1/q. The claim is 1+theta sinh^2 v >= cosh(theta v)^{2/theta}. Both sides are 1 at v = 0; comparing the logarithmic derivatives one needs theta sinh((2-theta)v) >= (2-theta)sinh(theta v), which is true because sinh(z)/z increases and 2-theta >= theta. *Optimality:* c = 1, w -> 0: (1-kappa')q^2w^2 >= qw^2+O(w^4) forces kappa' <= 1-1/q. (B = 0 by continuity.) QED
The proof is shorter than the one in the text. *Consequence:* the proof of Theorem 1 gives, for E f = 0,
 sum K G_p(f(x),f(y)) >= E abs(f)^p + (2(p-2)/p^2) Var(abs(f)^{p/2}).
*Case of equality for p > 2:* abs(f) is constant, say 1; then abs((f(x)+f(y))/2)^p <= abs((f(x)+f(y))/2)^2 = 1-abs(f(x)-f(y))^2/4, so equality forces f(y) = +-f(x) on the support of K and equality in (P). On the cube: exactly f = u x_j, u in H.

**D2 (Lemma 2).** Put X = au, X' = bu'. Then ab(a^{q-1}-b^{q-1})u = bh_0(X)-b^qX pointwise (all terms vanish if a = 0 or b = 0). Taking means, E abs(X) E h_0(X) = E[ab(a^{q-1}-b^{q-1})u]; the factor in front of u changes its sign when X and X' are exchanged, so this is half of E[ab(a^{q-1}-b^{q-1})(u-u')]. With ab abs(a^{q-1}-b^{q-1}) <= kappa(ab)^{1/2}abs(a^q-b^q) and Cauchy-Schwarz the bound is (kappa/2)(2(E abs(X))^2-2abs(E X)^2)^{1/2}(2Var(abs(X)^q))^{1/2}. This is the claim. For a real X with two values a, -b the lemma *is* the pointwise inequality; a/b -> 1 shows that kappa^2 is optimal. The hypothesis E X = 0 is used twice (E[b^qX] = 0 and the first factor).
*Relation to the literature:* with abs(E h_0(X)) <= E abs(X)^q Lemma 2 gives abs(E h_0(X))^2 <= (kappa^2/(1+kappa^2))E abs(X)^p, and kappa^2/(1+kappa^2) = 1-p^2/(2(p^2-2p+2)): this is Lemma 2.3 of Heilman-Mossel-Oleszkiewicz with the same constant. So Lemma 2 is a refinement of a known lemma.

**D3 (vector values).** Theorem 1 for H = R implies it for H = R^m: apply it to <f,v> and average over the unit vectors v (all three terms of G_p get the same factor). So only c = +-1 is needed at all; this is an independent check of the reduction in Lemma 1.

**D4 (scope: the Corollary is a statement about the uniform measure).** For biased bits, with E_j = mean over the j-th coordinate, the analogue is false. Exact example: n = 2, p = 4, P(x_j = 1) = 1/8 independently, f(0,0) = 5, f(0,1) = f(1,0) = -16, f(1,1) = -21. Then E f = 0 and norm(E_1f)_4^4+norm(E_2f)_4^4 = 19153.6 > 17853.3 = norm(f)_4^4 (exact rational arithmetic); numerically it also fails for p = 2.2, 3, 8. So also E abs(f(eps x))^4 > rho E abs(f)^4 for rho close to 1. Theorem 1 is not contradicted: it contains (f(x)+f(y))/2 for pairs, and only for fair bits is this the conditional mean. The text does not claim more, but the phrase "the same theorem holds for every chain" should not be read as a statement on product spaces.

## 4. Numerical tests (own programs, folder n213_D1_audit_hostile_code)
| Test | Result |
|---|---|
| Lemma 1, 60 digits, q from 1+10^{-30} to 10^5, B/A from 0 to 1 (also 1-10^{-12}), c = +-1 and random c, c close to +-1 | minimum of right minus left = 0 (q = 1); with kappa in place of kappa^2: no negative value beyond rounding (10^{-60}) |
| largest admissible constant at c = 1, w = 10^{-3} | 0.33333344 (q = 1.5), 0.50000025 (q = 2), 0.8000012 (q = 5): it is kappa |
| Lemma 2, 220 digits, laws on 2 to 7 points in R^1, R^2, R^3, with atoms at 0, with nearly constant modulus, q from 1+10^{-7} to 400 | no violation; infimum of the quotient = 1. (In double precision one sees false violations, because Var abs(X)^q is of the size of the rounding error.) |
| Theorem 1: random pi, K on 2 to 5 points, K normalized to the exact constant 1 in (P), values in R and R^2, minimization over f, p = 2, 2.2, 3, 4, 6, 12 | minimum 1.000000 (p = 2), 1.00006, 1.0010, 1.0080, 1.0039, 1.0035; with the extra term of D1 also >= 1 |
| Corollary, n = 2, 3, 4, p = 2.5, 3, 4, 8 | minimum of sum_j(norm(f)^p-norm(E_jf)^p)/norm(f)^p = 1.000000 |
| second claim and derivative formula, random rational f, n <= 4, p = 2, 4, 6, exact arithmetic | correct |
| (KEY_3) for e_3 on 5 variables; biased bits | see F2, D4 |

## 5. Does it answer the question of the sheet?
No. The open part of N213 is p > 2 and levels d -> oo. The case d = 1 has been known since Heilman-Mossel-Oleszkiewicz (all 1 < p < oo). D1 does not improve their rate: by Jensen's inequality the Corollary gives norm(P_tf)_p <= e^{-t/p}norm(f)_p, theirs is e^{-(2p-2)t/(p^2-2p+2)} (p = 4: 0.25 against 0.6). The value of D1 is the exact constant in the case d = 1 of (STAR). (STAR) with c_p d for all d would imply the conjecture (same differential inequality: E abs(f(eps x))^p <= rho^{cd}E abs(f)^p, then Jensen). Conversely the conjecture implies (STAR) with some c_p d, because G_p(a,b) and <abs(a)^{p-2}a-abs(b)^{p-2}b,a-b> are both comparable with abs(h_0(a)-h_0(b))^2; so (STAR) is a fair form of the open problem. For it the text has only a sufficient condition, and this must be corrected (F2).

## 6. Novelty and credit (short search)
*Constant in Theorem 1.2 of S. Heilman, E. Mossel, K. Oleszkiewicz (Trans. Amer. Math. Soc. 369 (2017), arXiv:1406.7855):* norm(P_tf)_p <= exp(-(2p-2)t/(p^2-2p+2))norm(f)_p for E f = 0, 1 < p < oo; the same for every finite symmetric Markov semigroup with a Poincare constant C (t/C; Theorems 1.17, 1.18), improved in their Remark 3.2 (p = 4: 2/3; p = 6: 4/9), Euclidean values in Remark 3.1.
*What was known or follows in a few lines from known results, for p >= 2:*
- The scheme (apply the Poincare inequality to abs(f)^{p/2-1}f, control the mean of this function by E f = 0) is theirs. Their Lemma 2.3 and the h_0-part of Lemma 1 give Theorem 1 with p^2/(2p^2-4p+4) (between 1/2 and 1) in place of 1; their Corollary 3.3 gives 8/9 for p = 4.
- Their Section 4 (interpolation, after F. Nazarov), applied to f -> f(eps x) and to f -> (E_jf)_j, gives the Corollary with 1-2^{2-p}(1-rho) in place of rho and n-2^{2-p} in place of n-1.
- For 1 < p <= 2 and f >= 0 the corresponding statement sum_j H(E_jf) <= (n-1)H(f), H(f) = E f^p-(E f)^p, is the tensorization property of R. Latala and K. Oleszkiewicz (2000); S. Boucheron, O. Bousquet, G. Lugosi, P. Massart, Ann. Probab. 33 (2005), 514-560, Section 3.1; it holds for all product spaces and fails for p > 2 (1/phi'' must be concave, Appendix A.1 there). S. Bobkov and P. Tetali (J. Theoret. Probab. 19 (2006), (4.1)) and W. Beckner have p <= 2 and positive f. So none of these contains D1.
- P. Cattiaux, A. Guillin, C. Roberto (2010, arXiv:1003.0784): L^p decay for diffusions with a spectral gap, constants not sharp.
*What seems to be new:* (i) the constant 1 in Theorem 1, for every p >= 2 and every finite reversible structure; hence the exact constants n-1 and rho on the cube, exactly in the range p > 2 where tensorization fails; (ii) Lemma 2 as a bound by the variance of abs(X)^q (it contains Lemma 2.3 of HMO); (iii) Lemma 1, a midpoint version of the Stroock-Varopoulos inequality with the second function abs(a)^q, which is what turns the constant into 1. I found no source for (i)-(iii); the search was short (arXiv and general web, about ten queries) and proves nothing. Not checked: the proof of Theorem 5 of Cortooms, used only in F2.

## Working log
- 12:31 PST: first full pass of the text: every line of Lemma 1, Lemma 2, Theorem 1, the Corollary and (3) recomputed by hand; no error found. High precision check (60 digits) of Lemma 1: min slack 0. NEW (mine): Lemma 1 remains true with kappa in place of kappa^2 in front of (|a|^q-|b|^q)^2, and kappa is optimal; so (3) and (KEY_d) can be improved. Source HMO (arXiv 1406.7855) opened: Theorem 1.2 has the rate (2p-2)/(p^2-2p+2) for the semigroup, Lemma 2.3 is the weaker form of Lemma 2; Section 4 (interpolation, Nazarov) gives the Corollary with 2^{2-p} in place of 1.
- 12:33 PST: own numerics: Theorem 1 with random (pi,K) normalised to the constant 1 in (P), p = 2 ... 12, vector valued f, minimisation over f: minimum >= 1 (= 1 only for p = 2). Cube n = 2, 3, 4: minimum exactly 1 (f = x_1). A first run in double precision gave a ratio -0.03 in Lemma 2 (rounding: Var|X|^q ~ 1e-17); repeated with 80 digits.
- 12:41 PST: Lemma 2 with 80 digits: no violation, infimum of the ratio = 1 (two-point laws with nearly equal moduli), so kappa^2 there is sharp. FINDING on Section 3: the hypothesis (KEY_d) is FALSE as displayed for d = 3: f = e_3(x_1,...,x_5), ratio <(3-N)_+R,R>/(kappa^2<min(N,3)|R|,|R|>) = (2/7)((5^q-5)/(kappa(5^q-1)))^2 = 1.0445 at p = 2.5 (> 1 for 2 < p < 2.72). The reduction itself is correct. With kappa in place of kappa^2 (allowed by the better Lemma 1) no violation was found.
- 12:42 PST: counterexample to (KEY_3) confirmed by full enumeration with 40 digits (p = 2.5: 1.0445295; threshold p = 2.7208). Literature: tensorisation of E phi(f) - phi(E f), phi = x^p, holds for 1 < p <= 2 only (Latala-Oleszkiewicz; Boucheron-Bousquet-Lugosi-Massart, Section 3.1 and A.1); Bobkov-Tetali (4.1): positive f, 1 < p <= 2. No source with the constant 1 for p > 2 found so far.
- 12:45 PST: Sections 0 to 6 written.
- 12:46 PST: report re-read, wording of F1, F2, D4 and Section 5 made exact; quoted constants of HMO recomputed (final_checks.py). FINAL.
