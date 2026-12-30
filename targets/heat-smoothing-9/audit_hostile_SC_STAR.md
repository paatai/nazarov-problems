Curated by Paata Ivanisvili

# N213, cube, general level d (constructor_SC.md, STAR_constructor_A.md): hostile audit

Audited files (folder `n213_SC_audit_version/`): `constructor_SC.md`, md5 6e9fa00818a9e5328e6eefc2397b1562; `STAR_constructor_A.md`, md5 e10d0c4a92d0cc9ebb31970420da4324. `constructor_D1.md` (md5 e9ad511940adb171c12569ae18d4e840) is only quoted there. Audit started 30 December 2026, 14:43 PT; first skeleton: 30 December 2026, 14:43 PT.
Independence: I audited the earlier claims W and W2 of N213 (Gauss space). No blind report and no other report on these two files was opened.

## 0. Verdict table (final, 30 December 2026, 14:57 PT)

| Claim | Verdict | Remarks |
|---|---|---|
| SC, Section 1 (sharp pointwise inequality and its consequence) | **VALID** | alpha = 1-2/p is best possible |
| SC, Theorem 2 (d <= C k_p(f) log(2\|\|f\|\|_oo/\|\|f\|\|_p), all finite product spaces, C absolute) | **VALID** | every constant recomputed; second proof for fixed p (3.1). Two sentences after the statement are wrong or misleading (issues 1, 2) |
| SC, Corollary 3, k_p >= c min(p,d) on the cube | **VALID** | reason for k >= c to be written (issue 4); no counterexample found |
| SC, Corollary 3, first inequality (norm of order Ck) | **VALID WITH FIXES** | the proof does not cover Ck < p; closed with the logarithmic Sobolev inequality (issue 3) |
| SC, Section 4 (decision trees) | **VALID WITH FIXES** | constants and T_(d-[d/2]) are right; depth limit wrong for odd d; last sentence must be restated (issues 6, 7) |
| STAR, Theorems 1, 2, 5 | **VALID** | factor p in Theorem 1 can be p/2 for p >= 3 |
| STAR, Theorem 3 (a), (b) | **VALID** | |
| STAR, Theorem 3 (c) | implication **VALID**, but **EMPTY** | the hypothesis is false for all 2 < p < q <= oo (3.4, needs a second reader) |
| STAR, Theorem 4 (fixed proportion) | **VALID** | explicit rate sigma^2/3, uniform in p, in 3.5 |

Fatal issues: none. Neither file proves the conjecture for any p > 2, and neither claims it.
Not checked: `constructor_D1.md` beyond the two lemmas used here (it is quoted as audited), the notes_P quoted in Section 1 of SC, the constructors' programs.

## 1. Step table

### constructor_SC.md

| Step | What I checked | Result |
|---|---|---|
| 1, reduction to c = 1, c = -1 | left side affine, right side convex in the cosine c; C = 1-alpha = theta | OK |
| 1, c = 1 | theta sinh((2-theta)v) >= (2-theta) sinh(theta v): sinh(x)/x increasing, 2-theta >= theta | OK |
| 1, c = -1 | (1/q)(A^q-B^q)^2 >= 4^(1-q)\|A-B\|^(2q); q <= 4^(q-1) | OK |
| 1, consequence | sum over j, E\|(1-E_j)R\|^2 = (1/4)E(R(x)-R(x^j))^2; equality to second order for small jumps | OK |
| 2, F(z) = P_z M_f P_z | P_(iy) unitary and commutes with P_t; F entire and bounded on strips (finite space); three lines: log Lambda convex; Lambda(t) > 0 | OK |
| 2 (a) | gh depends on at most \|A\|+\|B\| < d coordinates, so E fgh = 0, in every product space; Lambda(t) = O(e^(-dt)); a convex function below C-dt has slope <= -d everywhere | OK |
| 2 (b), test functions | f = sgn(X)\|X\|^a, u = \|Y\|^b, v = sgn(Z)\|Z\|^b, a+2b = 2; \|\|u\|\|_2 <= 1 | OK |
| 2 (b), claim for Phi | three cases recomputed; constants uniform in p; X = 0 and sign changes covered | OK |
| 2 (b), numbers | E\|X-Y\|^2 = 2<(1-P_t)R,R> <= 2tk; 60(2tk)^(1/2) <= 1/2 for t <= 1/(28800k) | OK |
| 2, remarks after the statement | "linear rate" and "functions of constant modulus on their support" | to be fixed (scope, flatness) |
| 3, hypercontractive step | 2q'-1 = (q+1)/(q-1) <= e^(2t) iff q >= coth t; Hoelder gives Lambda(t) <= \|\|f\|\|_q | OK |
| 3, choice of q | coth t_1 <= 1+1/t_1 = 1+57600k <= Ck needs k >= const | reason to be written |
| 3, first inequality | proof gives the norm of order max(p,Ck), the statement has order Ck | gap for Ck < p, can be closed |
| 3, k_p >= c min(p,d) | both cases recomputed | OK |
| 4 | additivity of the energies over children, mean number of queries <= d/4, Markov, T_(d-[d/2]) | OK for even d; stopping depth wrong for odd d; last sentence imprecise |

### STAR_constructor_A.md

| Step | What I checked | Result |
|---|---|---|
| Lemma 1, Lemma 2 | gradient inequality; identity for psi; g(beta) in the cases t > 1 and t <= 1 | OK |
| Theorems 1, 2 | exchange x, x^j; Gronwall; homogeneous case; values +-1 | OK |
| Theorem 3 (a), (b) | Russo formula, E_A f in T_d, tensor powers | OK |
| Theorem 3 (c) | interpolation, exponent (q-p)/(q-2) | implication OK; hypothesis never satisfied (3.4) |
| Lemma 3, Theorem 4 | (i)-(iii), composition over the coordinates, Schwarz lemma with the Green function | OK |
| Theorem 5 | change of variables u = x_1x_2 | OK |

## 2. Issues and exact text of the fixes (14:57 PT)

No fatal issue in Section 1, Theorem 2, the bound k_p >= c min(p,d), or STAR Theorems 1, 2, 3(a), 3(b), 4, 5.

**constructor_SC.md**
1. **To be fixed (after Theorem 2: "In particular the linear rate holds ...").** The theorem bounds k_p(f) for the given f. The flatness of e^(-tN)f is not controlled, so nothing follows for ||e^(-tN)f||_p at later times. *Text:* "In particular E|f|^(p-2)fNf >= (4(p-1)/p^2)(c/log(2M)) d E|f|^p for all f in T_d with ||f||_oo <= M||f||_p. This is a statement on f itself; the flatness of e^(-tN)f is not controlled, so no decay for all t follows."
2. **To be fixed (same sentence: "functions of constant modulus on their support up to a factor").** False: if |f| = 1 on a set of measure mu and f = 0 elsewhere, then ||f||_oo/||f||_p = mu^(-1/p). *Text:* "M = O(1), for instance, if m <= |f| <= Cm on a set of measure at least e^(-p) and |f| <= Cm elsewhere."
3. **To be fixed (Corollary 3, first inequality).** The proof gives ||f|| of order max(p,Ck), not Ck. *Text to add:* "If Ck < p, then q = p and d <= Ck log 2. By the logarithmic Sobolev inequality Ent(|f|^p) <= 2k E|f|^p, and Jensen's inequality gives ||f||_(Ck) >= e^(-2/C)||f||_p; so log(2||f||_(Ck)/||f||_p) >= (1/2) log 2 for C >= 6." (Details in 3.2.)
4. **To be fixed (Corollary 3, "k >= c by the case d = 1").** *Text:* "k >= 1/2: by Lemma 2 of constructor_D1.md (E R)^2 <= alpha^2 Var|R| <= alpha^2 <NR,R>, and E R^2-(E R)^2 <= <NR,R>." (This is in substance the argument of Heilman, Mossel and Oleszkiewicz for d = 1.)
5. **To be fixed (Corollary 3, last sentence).** *Text:* "So for p >= d: E|f|^(p-2)fNf >= c(d/p) E|f|^p and ||e^(-tN)f||_p <= e^(-c(d/p)t)||f||_p with an absolute c > 0; the order d/p is best possible (tensor powers of the extremal functions for d = 1). For a fixed p this concerns only the levels d <= p, where a linear rate with a constant c_p follows already from k >= 1/2; the point is the uniformity in p." (T_d is invariant, so here the decay for all t does follow.)
6. **To be fixed (Section 4, depth).** Replace "or if the depth is [d/2]" by "or if the depth is ceil(d/2)". For odd d the text as written is not correct (3.3).
7. **To be fixed (Section 4, last sentence).** Replace it by the reduction printed in bold in 3.3.
8. **Cosmetic.** Theorem 2: say that k > 0 (R constant would give f constant) and that Lambda(t) > 0 (P_t is invertible). The remark on 1 < p < 2 is true with an absolute C as well (b = 1-1/p in (0,1/2) gives derivatives <= 3X).

**STAR_constructor_A.md**
9. **To be fixed (Theorem 3(c)).** The implication is correct, but its hypothesis is false for all 2 < p < q <= oo (3.4). *Text:* "(c) (a closed route) If the norm of [T_d ∩ L^2, T_d ∩ L^q]_theta were at most K||.||_p on T_d(n), with K independent of n and d, then (*_c) would hold with c = (q-p)/(q-2). But no such K exists: the best constant is at least rho^(d/2) with rho = rho(p,q) > 1, for every even d and n >= 3d/2." Delete the last clause of Section 5 about this hypothesis.
10. **Improvement (Theorem 1).** For p >= 3 the factor p can be replaced by p/2 (3.6). Then (*) implies the sharp rate 2d/p, in agreement with the Gaussian theorem; with the factor p it gives only half of it.
11. **Improvement (Theorem 4).** gamma(p,sigma) >= sigma^2/3 for all p >= 2 (3.5). *The remark after Theorem 5 should read:* "So the whole question is the behaviour for sigma -> 0, where Theorem 4' gives sigma^2/3 instead of c sigma."
12. **To be added.** By Theorems 1 and 2, (*_c) for some c = c_p > 0 is equivalent to the conjecture for this p; so (*) is a reformulation, not a stronger or weaker statement, except for the constant.
13. **Cosmetic.** Setting, "any Hilbert space": in 3(b) use the tensor product of the Hilbert spaces, in Theorem 4 the complexification. Theorem 5 is the case n = 2 of the theorem for d = 1.

## 3. Own derivations (14:55 PT)

3.2 and 3.3 are repairs of the audited text. 3.4, 3.5, 3.6 are supplements of the auditor and **need a second reader**.
Notation: f* = |f|^(p-2)f, R = |f|^(p/2-1)f, q = p/2, alpha = 1-2/p, G_p(u,v) = (|u|^p+|v|^p)/2-|(u+v)/2|^p.

### 3.1 Theorem 2 of SC: a second proof for fixed p, and what is new
Let ||f||_p = 1. As in (b), E f* P_t f = E sgn(X)|X|^(2-2/p) sgn(Y)|Y|^(2/p) >= 1-12(2tk)^(1/2) >= 1/2 for t = t_0 = 1/(1152k) (same three cases, constant 6, uniform in p >= 2). On the other side, by Hoelder and the gap in L^2,
 E f* P_t f <= ||P_t f||_p <= ||P_t f||_2^(2/p) ||P_t f||_oo^(1-2/p) <= e^(-2dt/p) ||f||_oo^(1-2/p).
So d <= 576 p k log(2||f||_oo/||f||_p) in every product space. This confirms Theorem 2 independently for each fixed p, with C replaced by 576p. The Hoelder step is Proposition 1.8 of Domelevo et al. (Studia Math. 280 (2025), 161-174). **New in Theorem 2 is only that C does not depend on p**; it comes from the operator P_z M_f P_z, which decays with the exponent d and not 2d/p.

### 3.2 Corollary 3 of SC: the case Ck < p of the first inequality
The proof gives d <= 57600 k log(2||f||_Q/||f||_p) with Q = max(p, coth t_1), coth t_1 <= 1+57600k. If Ck >= p this is the claim. Let Ck < p. Then Q = p and d <= 57600 k log 2. By the logarithmic Sobolev inequality for R, D = |f|^p/||f||_p^p satisfies E D log D <= 2k, and by Jensen's inequality with respect to the measure D dP, for s = Ck < p,
 (||f||_s/||f||_p)^s = E D^(s/p) = E[D e^(-(1-s/p) log D)] >= e^(-2k), so ||f||_(Ck) >= e^(-2/C) ||f||_p.
For C >= 6 the logarithm log(2||f||_(Ck)/||f||_p) is >= (1/2) log 2, and the claim follows with C = 115200.
*k >= 1/2:* let E f = 0, r = |R|. Lemma 2 of `constructor_D1.md` gives (E R)^2 <= alpha^2 Var r <= alpha^2 <Nr,r> <= alpha^2 <NR,R>; with E R^2-(E R)^2 <= <NR,R> this is k >= 1/(1+alpha^2) >= 1/2.

### 3.3 Section 4 of SC, corrected
*Depth.* A leaf of depth < d/2 must have stopped because no influence is >= tau. With the limit [d/2] this is true for even d only. For odd d a leaf of depth [d/2] = (d-1)/2 < d/2 may have stopped at the limit. Example for the bookkeeping (no tail condition is used there), d = 5: R = 1 for x_1 = -1 and R = x_2x_3x_4/10 for x_1 = 1; k = 0.53, tau = 0.424; the leaves of depth 2 have influences 1. With the limit ceil(d/2) a leaf of depth < d/2 has not reached the limit, and everything else stays as it is: its depth is <= [d/2], so f is there in T_(d-[d/2]).
*Conclusion.* The influences of the leaf function g are bounded by 4k_p(f)/d, not by 4k_p(g)/d'. The correct reduction: **suppose there are eps, c' > 0 (they may depend on p) such that k_p(g) >= c'd' for all d' >= 1 and all g in T_(d') with I_i(g) <= eps for every i. Then k_p(f) >= min(eps/4, c'/8) d for all d and all f in T_d.** Proof: otherwise k = k_p(f) < cd, c = min(eps/4, c'/8). The weight of the leaves of depth < d/2 is >= 1/2, and the weight of the leaves with energy > 4k is <= 1/4; so there is a leaf of depth < d/2 with energy <= 4k. There g is in T_(d'), d' = d-[d/2] >= d/2, I_i(g) < 4k/d < eps, and k_p(g) <= 4k < 4cd <= 8cd' <= c'd', a contradiction.

### 3.4 STAR, Theorem 3(c): the hypothesis is never satisfied (14:56 PT)
**Proposition.** Let 2 < p < q <= oo and 1/p = (1-th)/2+th/q. There is rho = rho(p,q) > 1 such that for every even d and every n >= 3d/2 some f in T_d(n) has norm >= rho^(d/2)||f||_p in [T_d ∩ L^2, T_d ∩ L^q]_th. So no constant K independent of d exists.
*Proof.* Let m = d/2, first n = 3m, with m blocks of three coordinates; g = (x_1+x_2+x_3)/3^(1/2), G = product of the g(block i), w = product of all n coordinates, f = wG. The sets in the spectrum of f have 2m = d elements, so f is in T_d(n). Let F be analytic in the strip with values in T_d(n), F(th) = f, and ||F(iy)||_2, ||F(1+iy)||_q <= B. Then H = wF has degree <= n-d = m. Average H over the permutations inside the blocks and, with the sign of the flip, over the sign changes of whole blocks. This does not increase the two norms and fixes G. The average H~(z) is symmetric and odd in every block; a set in its spectrum meets every block in an odd number of points and has at most m elements, so exactly one point in every block. Hence H~(z) = phi(z)G with phi analytic, phi(th) = 1, and the three lines theorem gives B >= ||G||_2^(1-th) ||G||_q^th = (||g||_2^(1-th)||g||_q^th)^m. But ||f||_p = ||G||_p = ||g||_p^m, and rho = ||g||_2^(1-th)||g||_q^th/||g||_p > 1, because |g| takes the two values 3^(-1/2), 3^(1/2) (strict log-convexity of the norms). For n > 3m average F over the additional coordinates. QED
Examples: rho = 1.020 (p = 2.5, q = 4), 1.065 (p = 4, q = oo). The sheet has the analogous negative result for the K-functional of (L^2, L^oo), item (vii)(d).

### 3.5 STAR, Theorem 4 with an explicit rate, uniform in p
**Theorem 4'.** For p >= 2, 0 <= sigma <= 1, f in T_d(n): F_f(sigma) <= exp(-d sigma^2 (p-1)/(2(p-2)+sigma(p-1))) ||f||^p <= e^(-d sigma^2/3) ||f||^p.
*Proof.* (i) *Two points.* Let r = p+sigma(p-1)/2. For vectors u, v, a = (u+v)/2:  sigma|a|^r+(1-sigma)(|u|^r+|v|^r)/2 <= ((|u|^p+|v|^p)/2)^(r/p). Let the right side be 1, G = G_p(u,v) = 1-|a|^p. Let Z = |u|^p or |v|^p with probability 1/2; E Z = 1. For s = r/p in [1,2], z^s <= (2-s)z+(s-1)z^2, so E Z^s <= 1+(s-1)Var Z. By Section 1 of SC (1+alpha)(|u|^q-|v|^q)^2 <= 4G, and (|u|^q+|v|^q)^2 <= 4; so Var Z = (|u|^p-|v|^p)^2/4 <= 4G/(1+alpha) = 2pG/(p-1), and E Z^s <= 1+sigma G. Also |a|^r = (1-G)^s <= 1-G. The left side is <= sigma(1-G)+(1-sigma)(1+sigma G) = 1-sigma^2 G <= 1.
(ii) As r >= p, Minkowski's inequality gives the same for all coordinates: (E_A ||E_A f||_r^r)^(1/r) <= ||f||_p.
(iii) By Hoelder on (sets) x (cube), 1/p = (1-h)/2+h/r: F_f(sigma)^(1/p) <= ((1-sigma)^(d/2)||f||_2)^(1-h) ||f||_p^h, and p(1-h)/2 = (r-p)/(r-2) = sigma(p-1)/(2(p-2)+sigma(p-1)), as in the proof of Theorem 3(c). QED
This is Meyer's argument. For small sigma it is much stronger than the bound e^(-pdG) of the file, where G is exponentially small in 1/sigma.

### 3.6 STAR, Theorem 1 with the best constant for p >= 3
**Theorem 1'.** For p >= 3: sum_j(||f||^p-||E_jf||^p) <= (p/2) E<f*,Nf>. Hence (*_c) on T_d(n) gives ||e^(-tN)f|| <= e^(-2cdt/p)||f||; for c = 1 this is the best possible rate 2d/p.
*Proof.* In Lemma 1 put h(s) = (|a+sb|^p+|a-sb|^p)/2, so h'(1) = (p/2)<u*-v*,b> and the claim G_p(u,v) <= (p/8)<u*-v*,u-v> is h(1)-h(0) <= h'(1)/2. Along a line, |x|^p is (up to a factor) (t^2+beta)^m with m = p/2, and for beta = 1 its fourth derivative is 4m(m-1)(1+t^2)^(m-4)[3+(12m-18)t^2+(2m-1)(2m-3)t^4] >= 0 for m >= 3/2. So h'' is convex and even, hence nondecreasing on [0,1]; h' is convex with h'(0) = 0, h'(s) <= s h'(1), and integration gives the claim. QED (For u close to v there is equality in the limit, so p/2 is best. For 2 < p < 3 the best factor is larger than p/2, numerically at most 3/2.)
*Equivalence.* For every p >= 2: (4(p-1)/p^2)<NR,R> <= E<f*,Nf> <= sum_j(||f||^p-||E_jf||^p), and E<f*,Nf> <= 2<NR,R> (affine in the cosine; for real numbers use A^(p-1)B+AB^(p-1) >= 2(AB)^(p/2) and Young). So for fixed p the three statements "(C1) for some c", "(*_c) for some c > 0" and "k_p >= cd on T_d for some c > 0" are equivalent.
*Dual form.* Multiplication by w = x_1...x_n maps T_d(n) onto the polynomials of degree <= n-d and E_j to 1-E_j. So (*_c) says: sum_j ||(1-E_j)g||^p <= (n-cd)||g||^p for deg g <= n-d. For c = 1 and k = n-d: sum_j ||D_jg||^p <= k||g||^p for deg g <= k. (Item (vi) of the sheet has mk instead of k for p = 2m, m odd.)

## 4. Numerical tests (own programs in `n213_SC_audit_code/`; evidence only)

4.1 *Pointwise inequalities* (`pointwise.py`, 4*10^5 random pairs in R^2 for each p between 2 and 200): Section 1 of SC holds up to rounding (10^(-13)); with alpha+0.02 it fails, so alpha is sharp. Claim for Phi: the largest quotient found is 0.571 (p = 2) and 0.500 (p -> oo); the file has 10. STAR Lemmas 1, 2 hold.
4.2 *Theorem 2 and the hypercontractive step* (`operator_test.py`: cubes n = 6, 8; four 3-point factors with random weights; biased cube with probability 0.05; p = 2, 3, 6, 20, 100): log Lambda is convex, all slopes are <= -d, the lower bound for Lambda holds even with the constant 0.571, and log Lambda(t) <= log||f||_(coth t).
4.3 *Attempt to refute k_p >= c min(p,d)* (`min_k.py`). All functions, n <= 6, all d, p = 2, ..., 256, starts at dictator-like, majority-like, subcube and random functions: smallest value of k_p/min(p,d) found: 0.60. Symmetric functions, n = 12, 24, 48, 96, p = 2.5, ..., 400: 0.57. Nothing below 1/2 was found, also not for k_p/d; no counterexample.
4.4 *Trees* (`tree_star.py`, `tot_tree2.py`): the energy identity holds to 10^(-15); the example of 3.3 shows the wrong depth limit for odd d.
4.5 *Statements that are only conjectured in the files:* (*) with c = 1: no violation for n <= 6, p <= 100 (maximum n-d up to 10^(-14)). (TOT): minimum of the quotient by d is 1.0000 for n <= 6, p <= 60.
4.6 *Supplements:* two-point inequality of 3.5; Theorem 4' by direct maximisation of F_f(sigma) over T_d(n), n <= 5, 336 cases (`adversarial.py`): the true exponent is at least 1.015 times the claimed one (p = 2) and at least 2.6 times for p >= 2.3; best constant in Lemma 1 (`lemma1_sharp.py`): p/2 for p = 3, ..., 50; 1.136, 1.299, 1.427 for p = 2.2, 2.5, 2.8.

## 5. What the results give for N213; novelty and credit (14:57 PT)

**(1) Does this answer the question of the sheet?** No. The conjecture (linear rate with a constant c_p, for each fixed p > 2 and all d) stays open. Both files say so.
- *Theorem 2 of SC:* for fixed p a linear lower bound for k_p(f) for functions of bounded flatness; no statement on the decay for all t.
- *Corollary 3:* k_p >= c min(p,d), uniform in p. For p >= d this gives the optimal order d/p of the rate. For fixed p and d -> oo it gives only k_p >= cp, which is weaker than Cortooms' bound.
- *Section 4 and STAR:* reductions and reformulations. (*_c) is equivalent to the conjecture up to constants (3.6). The interpolation route of STAR 3(c) is closed (3.4).

**(2) Novelty and credit** (short search, 30 December 2026).
- Theorem 2 for a fixed p is in substance known: Hoelder's inequality in Proposition 1.8 of Domelevo, Durcik, Fragkiadaki, Klein, Oliveira e Silva, Slavikova, Wrobel (Studia Math. 280 (2025), 161-174) plus a perturbation argument (3.1). The absolute constant, and the operator P_z M_f P_z, I did not find anywhere.
- Lower bounds for k_p with an absolute constant: Cortooms, 2612.03357v2, formula (3): k_p(f) > d/(1024(1+[log_2 d])^2) for all p >= 2 on the cube. Corollary 3 removes the logarithms in the range p >= d. This comparison belongs in the text.
- d = 1: Heilman, Mossel, Oleszkiewicz (Trans. AMS 369 (2017), 4843-4863). Theorem 4': the method is Meyer's, see Mendel and Naor (Publ. IHES 119 (2014), Lemma 5.4).
- (*) in the dual form of 3.6 is an L^p version of "total influence <= degree". For ||g||_oo <= 1 and p >= 2 the bound sum_j||D_jg||_p^p <= deg g is elementary and noted by Filmus, Hatami, Keller, Lifshitz (arXiv:1404.3396). I found no source for the bound k||g||_p^p.

**(3) Suggested lines for the sheet** (after a second reader has confirmed 3.4 to 3.6): "For every p >= 2 the conjecture (C1) is equivalent to sum_j||E_jf||_p^p <= (n-cd)||f||_p^p on T_d for some c = c_p > 0; for p >= 3 the case c = 1 would give the best possible rate 2d/p. In general k_p(f) >= c min(p,d) with an absolute constant, where k_p(f) = <NR,R>/||R||_2^2, R = |f|^(p/2-1)f; so for d <= p the rate is of the exact order d/p. If A is a random set of coordinates of density sigma, then E||E_Af||_p^p <= e^(-d sigma^2/3)||f||_p^p."
