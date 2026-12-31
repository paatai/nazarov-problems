Curated by Paata Ivanisvili

# N131, reflection to one evaluation point: blind reconstruction of Theorems P and J+

Input: `EX/blind_inputs/n131_POINT_REFLECTION.md` (md5 12bf32bfa0e224f83a56486a6771f9ff). Black box: Theorem Rw as stated there. No other text on the subject was opened, except my own earlier reports.
Started 2026-12-30 15:29 PST. Finished 2026-12-30 15:54 PST. Status: complete; no level 2 request.

## 0. Verdict table

| statement | verdict | level | remarks |
|---|---|---|---|
| Theorem P (both claims) | PROVED | 1 | determinant of the N parts: spectrum of length t\|Sigma\|; reflection of the N x N evaluation form (section 2) |
| Theorem J+, x = x_1 and x in N | PROVED | 1 | mirrors with 2c >= 1/2+x_1; at most two steps (section 3) |
| Theorem J+, x in (1/6,1/2] and mirror image | PROVED | 1 | the same with lambda = mu = 1/3 (section 3) |
| Corollary of J+ | PROVED | 1 | no uniformity in x is needed (Lemma 7, section 4) |

All verdicts are relative to the black box Theorem Rw, which is not proved here. Reading used in J+: the components of N lie in [-5/6,5/6] (section 3).

## 1. Tools

Notation: S is closed; Sigma_1,...,Sigma_N are the components of Sigma, Sigma_j = [a_j,b_j]; F_j = part of F in PW_{tSigma} with frequencies in tSigma_j; 1 = (1,...,1), so 1.F(y) = F(y) for the vector **F** = (F_1,...,F_N). X = Cauchy process, tau_G = exit time from int G; u_G(x) = E_x tau_G on R. (F3): if v is subharmonic in C, v <= C+pi sigma|Im z|, v <= phi on R\G, then v <= E_z phi(X_{tau_G})+pi sigma u_G. (N) (Nazarov): int_{R\S}|F|^2 >= c e^{-Ct}int|F|^2 for F in PW_{tSigma}, t >= 1, c, C depend on S, Sigma. S_s = S+[-s,s], l_s as in Theorem Rw (for x not in S_s only points x' not in S occur).

**1.1 Weighted classes.** For 0 <= s <= 1, t >= 1 let H_s be PW_{tSigma} with the norm ||F||_s^2 = int_{R\S_s}|F|^2e^{-2 pi t l_s}dx. If s <= s', then S_s in S_{s'}, l_s <= l_{s'}, so ||F||_{s'} <= ||F||_s <= ||F||_2; by (N) for S_1 and max l < infinity, ||F||_2^2 <= Ce^{Ct}||F||_s^2 with C independent of s. So H_s is a Hilbert space. For y in R, v in C^N put

    K_s(y)[v] = sup{|v.**F**(y)|^2 : F in PW_{tSigma}, ||F||_s <= 1}.

With E_y: H_s -> C^N, E_yF = **F**(y), this is a Hermitian form in v with the matrix E_yE_y^* (up to conjugation of v); it depends on t. It increases with s, and for all y in R, 0 <= s <= 1, t >= 1

    c_0|v|^2 <= K_s(y)[v] <= Ce^{Ct}|v|^2,   c_0 > 0.                                                  (1.1)

(Upper bound: |F_j(y)|^2 <= t|Sigma_j| ||F_j||_2^2. Lower bound: F^ = (t|Sigma_j|)^{-1/2}e(-y.)1_{tSigma_j} has ||F||_s <= 1, |F_j(y)|^2 = t|Sigma_j|.)

**1.2 Theorem Rw in this notation.** For s_0 > 0 every sequence t -> infinity has a subsequence and numbers s(t) in [s_0,2s_0] with K_{s(t)}(2c-x)[v] <= e^{o(t)}K_{s(t)}(x)[v] for every right-admissible c, x <= c, uniformly in v. The map F -> F(-.) carries (S,Sigma,l) to (-S,-Sigma,l(-.)) and left-admissible c to right-admissible -c; so the same is true for left-admissible c and x >= c, with a further subsequence and, possibly, other numbers s(t). (I do not use that s(t) is the same for both kinds, nor uniformity in x and c.)

**Lemma 1.** *Let s_0 > 0, 2^ns_0 <= 1. Every sequence t -> infinity has a subsequence such that: if y is carried to x_1 by at most n admissible steps, then K_{s_0}(y)[v] <= e^{o(t)}K_{2^ns_0}(x_1)[v] uniformly in v (o(t) may depend on y).*
Proof. Apply 1.2 with 2^{i-1}s_0 in place of s_0, i = 1,...,n, for both kinds of mirrors; pass to a common subsequence. Let y = y_0 -> y_1 -> ... -> y_m = x_1, m <= n. In the i-th step y_{i-1} = 2c_i-y_i, and with the number s_i in [2^{i-1}s_0,2^is_0] of 1.2 for the kind of this step
K_{2^{i-1}s_0}(y_{i-1}) <= K_{s_i}(y_{i-1}) <= e^{o(t)}K_{s_i}(y_i) <= e^{o(t)}K_{2^is_0}(y_i). Multiply these inequalities. QED

**Lemma 2 (off S).** *For 0 < a <= 1/4 there is C(a) with K_a(y)[1] <= C(a)exp(2 pi t(l_{2a}(y)+C a)) for all y in R\S_{2a}, t >= 1; C does not depend on a.*
Proof. Let ||F||_a <= 1. If |x-y| < a, then x is not in S_a and l_a(x) <= l_{2a}(y) =: m. So int_{|x-y|<a}|F|^2dx <= e^{2 pi tm}. Let |z-y| < a/2, 0 < |Im z| < a/2; the harmonic measure at z of the half disc {|zeta-y| < a} containing z has a density <= 1/(pi|Im z|) on the diameter and mass <= C|Im z|/a on the arc, and |F| <= Ce^{Ct} on the disc. By Jensen's inequality log|F(z)| <= pi tm+C+log^+(1/|Im z|)+Ct|Im z|/a. Now take the mean over |z-y| < a^2. QED

**Lemma 3 (determinants).** *Let F^(1),...,F^(N) be orthonormal in H_s and D(z) = det(F_j^(i)(z))_{i,j}. (a) |D(y)|^2 <= det K_s(y) for y in R, and for every y_0 there is an orthonormal N-tuple with equality at y_0. (b) For a finite union G and x in int G: log|D(x)| <= pi t|Sigma|u_G(x)+E_x log|D(X_{tau_G})|.*
Proof. (a) Let Phi: C^N -> H_s be the isometry with Phi e_i = F^(i). D(y) is the determinant of E_yPhi, so |D(y)|^2 = det(E_yPhi Phi^*E_y^*) <= det(E_yE_y^*), because Phi Phi^* <= 1. E_{y_0} has rank N by (1.1); if the range of Phi is the orthogonal complement of ker E_{y_0}, there is equality.
(b) D is a sum of products of N factors, one from each PW_{tSigma_j}. **Every product has its spectrum in t(Sigma_1+...+Sigma_N) = t[sum a_j, sum b_j], an interval of length t|Sigma|.** The F_j^(i) are bounded on R. So log|D(z)e(-c_*z)| <= C+pi t|Sigma||Im z| with c_* = the centre of this interval, and (F3) with the boundary values max(log|D|,-m), m -> infinity, gives (b). QED

**1.3 Limit s -> 0.** Let x_1 be an interior point of S. *u_{S_{2s}}(x_1) -> u_S(x_1), E_{x_1}l_{2s}(X_{tau_{S_{2s}}}) -> E_{x_1}l(X_{tau_S}) for s -> 0, and P_{x_1}(|X_{tau_{S_{2s}}}| > R_1) <= C/R_1 for s <= 1/2.* Proof. Almost surely X leaves int S by a jump to a point outside the closed set S; so for small s (depending on the path) tau_{S_{2s}} = tau_S. l_{2s}(y) decreases to l(y) for y not in S, because l is upper semicontinuous. Use dominated convergence (tau_{S_{2s}} <= tau_{S_1}, l bounded). The last claim: the density of the exit position from the hull of S_1 is O(y^{-2}). QED

## 2. Proof of Theorem P

Put B = |Sigma|u_S(x_1)+E_{x_1}l(X_{tau_S}). Let x = x_1, or let x in S be carried to x_1 by m_0 admissible steps (m_0 = 0 for x = x_1). Suppose that A^l_x(S,Sigma) <= B is false. Then there are eps > 0, t_k >= 1 and F_k in PW_{t_kSigma} with ||F_k||_0 <= 1 and |F_k(x)|^2 >= k exp(2 pi t_k(B+eps)). By (1.1) t_k -> infinity, and

    K_{s,t_k}(x)[1] >= K_{0,t_k}(x)[1] >= exp(2 pi t_k(B+eps))   for all s in [0,1].                    (2.1)
In the following t runs through t_k and through subsequences. Put

    L_s(t) = (1/2)log det K_{s,t}(x_1),     A_s(t) = (1/2)log K_{s,t}(x_1)[1],     0 <= s <= 1.

Both increase with s, and |L_s|, |A_s| <= C_2t by (1.1). By Helly's theorem we may assume that L_s(t)/t -> g(s) for all s in [0,1]; g is increasing and bounded.
*Choice of the parameters.* Let eta > 0. (i) R_1 so large that C_3C/R_1 <= eta, with C from 1.3 and C_3 = C_3(C_2,C,N) from (2.4) below. (ii) n = the larger one of m_0 and the bound for the number of steps for |y| <= R_1. (iii) s_0 in (0,1/8] with 2^ns_0 <= 1, pi C s_0 <= eta (C from Lemma 2), g(2^ns_0)-g(s_0) <= eta (possible, g(0+) exists), and |Sigma|u_G(x_1)+E_{x_1}l_{2s_0}(X_{tau_G}) <= B+eta for G := S_{2s_0} (possible by 1.3). Pass to the subsequence of Lemma 1. Write L_+ = L_{2^ns_0}, A_+ = A_{2^ns_0}, K_+ = K_{2^ns_0}. By (2.1) and Lemma 1 for y = x

    A_+ >= pi t(B+eps)-o(t).                                                                          (2.2)

*Reflection inequality for determinants.* Let y in R\G, |y| <= R_1. Then y is not in S, so y is carried to x_1 by at most n steps, and K_{s_0}(y)[v] <= e^{o(t)}K_+(x_1)[v] uniformly in v. Choose a basis v_1 = 1, v_2,...,v_N of C^N (depending on t) that is orthogonal for the positive definite form K_+(x_1); let W be the matrix with the rows v_j. By Hadamard's inequality for the form K_{s_0}(y)

    |det W|^2 det K_{s_0}(y) <= prod_j K_{s_0}(y)[v_j] <= K_{s_0}(y)[1] e^{o(t)} prod_{j>=2}K_+(x_1)[v_j] = K_{s_0}(y)[1] e^{o(t)} |det W|^2 det K_+(x_1)/K_+(x_1)[1].

With Lemma 2 (a = s_0):

    (1/2)log det K_{s_0}(y) <= pi t(l_{2s_0}(y)+Cs_0)+L_+-A_++o_y(t),   y in R\G, |y| <= R_1.          (2.3)

*Conclusion.* Choose by Lemma 3(a) an orthonormal N-tuple in H_{s_0} with |D(x_1)|^2 = det K_{s_0}(x_1). By Lemma 3(b) and (a)

    L_{s_0} <= pi t|Sigma|u_G(x_1)+E_{x_1}[(1/2)log det K_{s_0}(X_{tau_G})].

Let h_t(y) = t^{-1}[(1/2)log det K_{s_0}(y)-L_++A_+]. By (1.1)

    h_t(y) <= C_3   for all y in R, t >= 1.                                                            (2.4)

By (2.3) limsup h_t(y) <= pi l_{2s_0}(y)+eta for y in R\G, |y| <= R_1. Fatou's lemma gives limsup E_{x_1}h_t(X_{tau_G}) <= pi E_{x_1}l_{2s_0}(X_{tau_G})+eta+C_3P_{x_1}(|X_{tau_G}| > R_1). So

    limsup t^{-1}(L_{s_0}-L_++A_+) <= pi[|Sigma|u_G(x_1)+E_{x_1}l_{2s_0}(X_{tau_G})]+2eta <= pi B+(pi+2)eta.

The left side is >= pi(B+eps)-eta by (2.2) and the choice of s_0. For small eta this is a contradiction. QED   **Theorem P: PROVED** (level 1, with Theorem Rw as a black box).

*Why |Sigma| and not |hull Sigma|:* only the determinant of the N parts is estimated by its type, and its spectrum has the length t|Sigma|; the other N-1 directions cancel, because all of them are controlled by their values at the one point x_1.

## 3. Proof of Theorem J+

*Reading of the statement.* N consists of the components of T that lie in the closed 1/3-neighbourhood [-5/6,5/6] of K; all others (also those that only begin there) belong to F. What is used is T_0 = K u N contained in [-5/6,5/6]. (If a component of N could stick out of [-5/6,5/6], its mirror image under c = 1/6 would not lie in K.) Points outside K are written 1/2+s (right) and -1/2-u (left), s, u > 0. b_R, B_R, e_R, b_L, B_L, e_L are functions on (0,infinity); an empty maximum is 0; q_R = 0 if there are no right K_i. phi = +infinity on T_0, phi = l off T_0.

**3.1 The weights.** For lambda, mu in [1/3,1] let

    l_{lambda,mu}(1/2+s) = max{b_R(s),e_R(s),B_R(s+lambda+mu),B_L(s+mu)},   l_{lambda,mu}(-1/2-u) = max{b_L(u),e_L(u),B_L(u+lambda+mu),B_R(u+lambda)}   (off T_0).

The first weight of the theorem is (lambda,mu) = (1/2+x_1,1/2-x_1), the second one (lambda,mu) = (1/3,1/3), with K_R, K_L (the finite sets of the statement) for x_1 = 1/6. In both cases with this x_1

    every s in [1/2-x_1,2q_R] has a k in K_R with s <= k <= s+1/2-x_1,  every u in [1/2+x_1,2q_L] has a k in K_L with u <= k <= u+1/2+x_1.     (3.1)

**Lemma 4.** *(a) b_R <= B_R and e_R <= B_R; B_R is nonincreasing; the three functions vanish on (q_R,infinity). (b) e_R exists and is an upper semicontinuous step function with finitely many steps. The same for L. So l_{lambda,mu} is a weight as required in Theorem P, and l_{lambda,mu} >= beta_i on K_i.*
Proof. With sigma = k-s the condition on e_R reads e_R(sigma) >= max{b_R(k-sigma),e_R(k-sigma)} for k in K_R, 0 < sigma <= k/2. (a) B_R satisfies it, since k-sigma >= sigma; so the smallest solution is <= B_R. The rest is clear. (b) The smallest solution is e_R(sigma) = max of b_R(sigma_j), j >= 1, over all chains sigma = sigma_0, sigma_i = k_i-sigma_{i-1}, k_i in K_R, sigma_{i-1} <= k_i/2 (0 if there are none). Along a chain sigma_{i-1} <= sigma_i; repetitions can be omitted (except in the chain sigma_1 = sigma_0 = k_1/2 of length one), so the sigma_i increase strictly, and sigma_{i+1}-sigma_{i-1} = k_{i+1}-k_i is one of finitely many positive numbers. As only sigma_j <= q_R matter, the lengths of the chains are bounded. So e_R is the maximum of finitely many functions b_R(+-sigma+const) restricted to relatively closed intervals, and 0 elsewhere. b_R and B_R are upper semicontinuous, because the K_i are closed. QED

**Lemma 5 (mirrors).** *Let l = l_{lambda,mu}, lambda, mu in [1/3,1]. Right-admissible are (a) every c in [1/6,1/2] with 2c >= lambda; (b) every c = 1/2+k/2 with k in K_R or k >= max(2/3,2q_R). Left-admissible are (a') every c in [-1/2,-1/6] with -2c >= mu; (b') every c = -1/2-k/2 with k in K_L or k >= max(2/3,2q_L).*
Proof. The reflection x -> -x exchanges R and L, lambda and mu; so it is enough to prove (a) and (b). Let z > c; we show phi(2c-z) >= phi(z).
*From right to left.* Let z = 1/2+s' and 2c-z = -1/2-u with s', u > 0. Then **s'-u = 2c**. If 2c >= lambda, then s' >= u+lambda, and off T_0

    b_R(s'), e_R(s'), B_R(s'+lambda+mu) <= B_R(s') <= B_R(u+lambda),     B_L(s'+mu) <= B_L(u+lambda+mu),

so l(z) <= l(-1/2-u) (if 2c-z is in T_0, nothing is to be shown).                                        (3.2)
(a) If z <= 5/6, then 2c-z >= 1/3-5/6 = -1/2 and 2c-z < c <= 1/2, so 2c-z is in K and phi(2c-z) = infinity. If z > 5/6, then z is not in T_0, and 2c-z < 1/2; either 2c-z is in K, or (3.2) applies.
(b) c >= 5/6, so z = 1/2+s' with s' > k/2 >= 1/3 is not in T_0. If k/2 < s' < k, then 2c-z = 1/2+sigma, sigma = k-s' in (0,k/2). If it is in T_0, we are done. Otherwise B_R(sigma+lambda+mu) >= B_R(s'+lambda+mu) and B_L(sigma+mu) >= B_L(s'+mu), because sigma < s'; and max{b_R(s'),e_R(s')} <= e_R(sigma) if k is in K_R, while b_R(s') = e_R(s') = 0 if k >= 2q_R (s' > q_R). So l(2c-z) >= l(z). If k <= s' <= k+1, then 2c-z is in K. If s' > k+1, (3.2) applies, since 2c = 1+k > lambda. QED

**Lemma 6 (paths).** *Let l be the first weight and |x_1| <= 1/6, or the second weight and x_1 = 1/6. Every y in R\T_0 with |y| <= R_1 is carried to x_1 by at most two admissible steps with mirrors in a compact set (depending on R_1). Every x in N is carried to x_1 by one admissible step. For the second weight every x in (1/6,1/2] is carried to x_1 = 1/6 by one admissible step.*
Proof. *Direct step.* Let y = 1/2+s, 0 <= s <= 1/2-x_1, and c = (y+x_1)/2; then y >= c and 2c-y = x_1. We have 2c = 1/2+x_1+s in [1/3,1], so c is in [1/6,1/2]; and 2c >= 1/2+x_1 is >= lambda in both cases. By Lemma 5(a) the step is admissible. This covers the right half of N, where s <= 1/3 <= 1/2-x_1.
*Two steps.* Let y = 1/2+s, s > 1/2-x_1 (>= 1/3). There is k with s <= k <= s+1/2-x_1 as in Lemma 5(b): for s <= 2q_R by (3.1); for s > 2q_R take k = max(s,2/3) (2/3 <= s+1/2-x_1, because s+1/2-x_1 > 1-2x_1 >= 2/3). Let c = 1/2+k/2. Then y >= c, because k/2 <= s follows from k <= s+1/2-x_1 <= 2s; and 2c-y = 1/2+(k-s) with 0 <= k-s <= 1/2-x_1. A direct step carries this point to x_1.
*Left points* y = -1/2-u: the same after the reflection x -> -x, which replaces x_1 by -x_1 and lambda by mu (direct step for 0 <= u <= 1/2+x_1: -2c = 1/2-x_1+u >= mu).
*x in (1/6,1/2], second weight:* c = (x+1/6)/2 is in (1/6,1/3], and 2c = x+1/6 > 1/3 = lambda. QED

**Lemma 7 (uniformity is automatic).** *Let S be a finite union of closed intervals of positive length, J a component of S, B >= 0, and A_x(S,Sigma) <= B for almost every x in J. Then for every eps > 0 there is C with |F(x)|^2 <= Ce^{2 pi t(B+eps)}int_{R\S}|F|^2 for ALL x in J, t >= 1, F in PW_{tSigma}. If this is so for all components, then A(S,Sigma) <= B.*
Proof. Otherwise there are t_k, F_k, x_k in J with int_{R\S}|F_k|^2 = 1, |F_k(x_k)|^2 >= k exp(2 pi t_k(B+eps)); by (N) t_k -> infinity and |F_k(z)| <= Ce^{Ct_k(1+|Im z|)}. For a subsequence x_k -> x_* in J and the subharmonic functions t_k^{-1}log|F_k| converge to a subharmonic V in L^1_loc(C) and in L^1_loc(R), almost everywhere on R, and V(x_*) >= pi(B+eps) (Hartogs). [L^1_loc(R): the Riesz measures converge weakly, and zeta -> log|.-zeta| is continuous into L^1([-R,R]).] By hypothesis V <= pi B a.e. on J. Let D be a small disc about x_*. The harmonic measure of D\J is absolutely continuous on J, and that of dD at z tends to 0 for z -> x_* (Beurling; J is an interval that contains x_*, possibly as an end point). So limsup V(z) <= pi B for z -> x_*, z not in J, and by the mean value property V(x_*) <= pi B, a contradiction. The last claim: ||F||_2^2 <= (1+C|S|e^{2 pi t(B+eps)})int_{R\S}|F|^2. QED

**3.2 End of the proof of Theorem J+.** Let l be one of the two weights and H = u_{T_0}(x_1)+E_{x_1}l(X_tau) (exit from T_0). By Lemmas 4 and 6 Theorem P applies to S = T_0, Sigma = T', |T'| = 1: A^l_x(T_0,T') <= H for x = x_1, for x in N and, for the second weight, for x in (1/6,1/2]. Let F in PW_{tT'}, int_{R\T}|F|^2 <= 1. By Lemma 7 |F|^2 <= Ce^{2 pi t(beta_i+eps)} on K_i, and l >= beta_i on K_i, l >= 0. Hence int_{R\T_0}|F|^2e^{-2 pi tl}dx <= 1+sum_i C|K_i|e^{2 pi t eps} <= C'e^{2 pi t eps}, and |F(x)|^2 <= C'e^{2 pi t eps}C''e^{2 pi t(H+eps)}. So A_x(T,T') <= H for these x. The statement for x in [-1/2,-1/6) follows by the reflection x -> -x. QED   **Theorem J+: PROVED.**

## 4. The Corollary

"All these numbers" are: H for the first weight and every |x_1| <= 1/6, H for the second weight (x_1 = 1/6) and for its mirror image (x_1 = -1/6). If they and all beta_i are <= |T|/2, then A_x(T,T') <= |T|/2 for every x in T: for x in [-1/6,1/6] take x_1 = x; for x in N any x_1; for the rest of K the second weight; for x in K_i the hypothesis. By Lemma 7 (no uniformity in x or x_1 is needed) A(T,T') <= |T|/2 = |T||T'|/2. QED   **Corollary: PROVED.** (The proof shows that it is enough to have the bounds H <= |T|/2 for almost every x_1 in [-1/6,1/6].)

## 5. Attempts to refute (folder EX/n131_PR_blind_code)

* `refuteJ.py`: Theorem J+ with T' = an interval of length 1; then A_x(T,T') = u_T(x) and beta_i = max of u_T on K_i. 720 random sets T (up to 2 components of N and 3 far components on each side, random x_1 and random equally spaced K_R, K_L), u_T by a Chebyshev solver, E_{x_1}l(X_tau) from the exact harmonic measures of the single intervals. 51 of the sets had no far component (then l = 0, with equality at x = x_1). For the other 669 sets the largest ratios (left side)/(bound) are .31 for x in N, .997 for 1/6 <= x <= 1/2 and .99995 for x = x_1, all < 1. No counterexample. (Only T' = an interval was tested.)
* The mirror principle itself (Theorem Rw for S = an interval, l = 0) was tested with high precision for three sets Sigma of two intervals, see section 1 of `n131_BLOCKS_blind_reconstruction.md`; no contradiction.
