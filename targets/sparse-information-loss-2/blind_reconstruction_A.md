Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `blind_statements_A.md` (N028)

Read: only the statements file (md5 5de09e9833d86dedd9d0656c278e6651) and the rules. The hints were not opened. After Sections 1-7 were written, two sources were opened for (I1). No other source was opened and no literature search was made: (I2), (I4), (I5), (I7) and the theorem names in (I3), (I6) are quoted from memory, without exact places. First version 08:03 PT, 22 December 2026 (the time 07:00 PT for a first version was missed).

## Verdicts

| Statement | Verdict | Remark |
|---|---|---|
| 1(a) | VALID, proved | holds without (ND): it is enough that not all Omega_j vanish |
| 1(b) | VALID, proved | |
| 1(c), both inequalities | VALID, proved | |
| 2(a) | VALID, proved | |
| 2(b) | NOT RECONSTRUCTED | |
| 3(a), 3(c) | upper bounds proved; "neither exponent can be lowered" rests on 2(b), NOT RECONSTRUCTED | |
| 3(b) | VALID, proved | |
| 3(d) | VALID, proved | |
| 4(a) | VALID, proved | |
| 4(b), 4(c) | NOT RECONSTRUCTED | |
| 5 | NOT RECONSTRUCTED | proved only: the weaker bound C N^3, and by 2(a) the power 2 cannot be lowered |

Notation: A = [w]_{A_p}, N = N_p(w), alpha_P = <w>_P <sigma>_P^{p-1}. C may change; it depends on n, p, T, Lambda. T_j^* is the adjoint for the unweighted pairing; its kernel has Omega_j^*(u) = conj Omega_j(-u) and its multiplier is conj m_j. T_j^* on L^{p'}(sigma) has the norm of T_j on L^p(w). (E), (J) and "not all Omega_j = 0" pass to the family T^*. N >= max ||m_j||_infty > 0: dilate w about a Lebesgue point. By monotone convergence S is finite.

## 0. Imported facts

(I1) *Testing.* For S in one lattice, ||A_S||_{L^p(w)} <= C(t + t*), where t^p = sup_Q sigma(Q)^{-1} int_Q (sum_{P in S, P subset Q} <sigma>_P 1_P)^p w and t*^{p'} = sup_Q w(Q)^{-1} int_Q (sum_{P in S, P subset Q} <w>_P 1_P)^{p'} sigma (T. Hytonen, arXiv:1212.3840v1, Theorem 2.8, p. 7, for all coefficients lambda_Q >= 0 and any two weights; Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437, Theorem 1.11, (1.12); both opened).
(I2) *Marcinkiewicz-Zygmund:* a linear operator bounded on L^p(mu) has an extension to L^p(mu; l^2) with a norm at most C_p times as large.
(I3) *Janson, Uchiyama:* (J) implies ||f||_{H^1} <= C(||f||_1 + sum_j ||T_j f||_1); quoted in the statement.
(I4) *Buckley:* ||M||_{L^r(u)} <= C [u]_{A_r}^{1/(r-1)}.
(I5) *Kolmogorov type:* if S is Carleson and 0 <= s < 1, then sum_{P in S, P subset Q} <h>_P^s |P| <= C_s <h>_Q^s |Q|.
(I7) a(w) <= C [w]_{A_infty} <= C [w]_{A_p} for the numbers a(w) of Section 1 (Fujii-Wilson constant; standard).
(I6) For s >= 1 and a measure mu: int (sum_P l_P 1_P)^s dmu <= C_s sum_P l_P mu(P) b_P^{s-1}, b_P = mu(P)^{-1} sum_{P' subset P} l_{P'} mu(P') (Cascante, Ortega, Verbitsky). *Proof.* Let b^* = sup_{P containing x} b_P. For g >= 0, sum_P l_P mu(P) <g>^mu_P <= C int b^* M_mu g dmu (group the P by <g>_P ~ 2^k and take maximal cubes), so the left side is at most C int (b^*)^s dmu. If P_0 is maximal with b_{P_0} > 2^k, the P' in P_0 with b_{P'} <= 2^{k-1} contribute at most 2^{k-1} mu(P_0) to sum_{P' subset P_0} l_{P'} mu(P'); so 2^{ks} mu{b^* > 2^k} <= C 2^{k(s-1)} sum_{b_{P'} > 2^{k-1}} l_{P'} mu(P'). Sum over k.

## 1. Reduction to good families

*It is enough to bound A_S for families S in a lattice D with the property* (G): if P in S, Q in D, P subset Q and l(P) <= 2^{-s} l(Q), then kappa P subset Q. Here kappa is a constant of our choice and s = s(kappa, n).
Take a random lattice D^omega. A fixed cube R is good, that is dist(R, bd P) > l(R)^{1/2} l(P)^{1/2} for all P in D^omega with l(P) >= 2^r l(R), with probability >= 1/2 if r is large. So for f >= 0, A_S f <= 2 E_omega sum_{R in S good} <f>_R 1_R. For good R let P_R in D^omega be the cube with side 2^r l(R) (up to the ratio of the two scales) that contains R. Then <f>_R 1_R <= C <f>_{P_R} 1_{P_R}, the family {P_R} is C Lambda-Carleson, and it has (G), because R is far from the boundary of all larger cubes. The norm of A_S is at most C sup_omega of the norms for these families.

For a good family put a(w) = 1 + sup_{Q in D} w(Q)^{-1} sum_{P in S, P subset Q} w(P), and a(sigma) in the same way.

## 2. The numbers a(w), a(sigma)

**Lemma 1.** a(w) + a(sigma) <= C N^2, if not all Omega_j vanish.
*Proof.* By duality consider sigma. Let Omega_j(u_0) != 0, and for P let P' = P + L l(P) u_0. If L is large, |T_j(h 1_P)| >= c <h>_P on P' for h >= 0, since all directions x-y are close to u_0. Take kappa so large that P' subset kappa P. Fix Q. The P in S, P subset Q with l(P) > 2^{-s} l(Q) contribute at most s sigma(Q). For the others P' subset Q. By (I2) and Hoelder's inequality, with a = a(sigma),
 int_Q (sum_P |T_j(sigma 1_P)|^2)^{1/2} dx <= C N ( int (sum_P 1_P)^{p/2} sigma )^{1/p} sigma(Q)^{1/p'} <= C N a^{1/2} sigma(Q).
The last step is the John-Nirenberg inequality for Carleson families with respect to sigma (or Jensen if p <= 2). The left side is at least c int sup_P <sigma>_P 1_{P'} >= c' int sup_P <sigma>_P 1_P, because {sup c_P 1_P > t} lies in {M 1_{U} >= c}, U = union of the P' with c_P > t. By the Carleson condition this is at least c'' sum_P sigma(P). So a <= C + C N a^{1/2}, hence a <= C N^2.

**Lemma 2.** If (J) holds, then a(w) + a(sigma) <= C N.
*Proof.* Consider sigma and Q. Let W be the maximal dyadic subcubes of Q with 5W subset Q. The 3W have bounded overlap. Every P in S, P subset Q, l(P) <= 2^{-s} l(Q) lies in some W (kappa >= 5). Let eta be a bump, 1_W <= eta <= 1_{2W}, g = eta sigma, f = g - (int g) psi with a bump psi on W, int psi = 1. Then ||f||_1 <= 2 sigma(2W); int_{3W} |T_j g| <= N sigma(2W)^{1/p} sigma(3W)^{1/p'} <= N sigma(3W); int_{3W} |T_j psi| <= C; and outside 3W |T_j f| is integrable with integral <= C ||f||_1, because int f = 0. By (I3) ||f||_{H^1} <= C N sigma(3W). For a nonnegative bump Phi, sup_{t <= l(W)} g*Phi_t <= sup_t |f*Phi_t| + C sigma(2W)/|W|. So int_W M(1_W sigma) <= C N sigma(3W) (local maximal function), and sum_{P in S, P subset W} sigma(P) <= C N sigma(3W). Sum over W.

## 3. Lower bounds under (E)

**Lemma 3.** Let (E) hold. There are numbers theta_i > 0, sum theta_i^2 < infinity, and K = 2^k such that for every cube P and almost every x in P
 <w>_P^2 <= C sum_j sum_{i >= 0} theta_i^2 sum_{G in G_i(P)} |T_j^*(w 1_G)(x)|^2,
where G_i(P) are the dyadic subcubes of P with side K^{-i-1} l(P).
*Proof.* Let B_i be the cube with centre x and side C_0 K^{-i} l(P), C_0 = 2. As w(P cap B_i) -> 0, there is a first i with w(P cap B_{i+1}) <= w(P cap B_i)/2. Then the mass of P cap (B_i minus B_{i+1}) is at least 2^{-i-1} w(P). Divide it by dyadic cubes of side small with respect to K^{-i-1} l(P) (this changes only the number of indices i by a constant): some G carries c 2^{-i} w(P), all y in G have |x-y| <= C K^{-i} l(P), and the directions of x-y, y in G, vary little. By (E) and compactness some Omega_j^* is at least c in modulus and almost constant there. So |T_j^*(w 1_G)(x)| >= c 2^{-i} K^{in} <w>_P. Take theta_i = 2^i K^{-in}, K^n >= 8.

**Corollary 4.** (E) implies A <= C N^p.
*Proof.* Let p >= 2. By Lemma 3, (I2) for T_j^* on L^{p'}(sigma), and |w|^{p'} sigma = w:
 <w>_P^{p'} sigma(P) <= C N^{p'} int (sum_i theta_i^2 sum_G 1_G)^{p'/2} w <= C N^{p'} w(P).
So <w>_P^{p'-1} <sigma>_P <= C N^{p'}; raise this to the power p-1. For p <= 2 exchange w and sigma.

**Proposition 5.** Let p >= 2, let (E) hold and let S be good. Then t* <= C N a(w)^{1/2}.
*Proof.* Fix Q. Let F be the stopping family in S, started at Q: the children of F are the maximal P in S, P subset F, with <w>_P > 2 <w>_F. Let pi(P) be the smallest member of F that contains P, i(P) the number of P'' in S with P subset P'' and pi(P'') = pi(P), and b_P = e^{eps i(P)}, eps small.
(1) *Cost.* If pi(P) = F, then w(P) <= 2 <w>_F |P|, and the P with i(P) = i have together the measure <= C e^{-ci} |F|. So sum_{pi(P)=F} b_P^2 w(P) <= C w(F), and sum_{P in S or P = Q, P subset Q} b_P^2 w(P) <= C a(w) w(Q).
(2) *From l^1 to l^2.* For almost every x in Q let F_0, F_1, ..., F_m be the members of F that contain x; then <w>_{F_k} <= 2^{-(m-k)} <w>_{F_m}. (m is finite at Lebesgue points.) Split sum_{pi(P) = F_k, x in P} <w>_P at i(P) = C_1(m-k)+1. The first part is at most C(m-k+1) 2^{-(m-k)} <w>_{F_m}. By Cauchy-Schwarz the second part is at most C e^{-eps C_1 (m-k)} (sum_{pi(P)=F_k, x in P} b_P^2 <w>_P^2)^{1/2}. Summation over k gives
 sum_{P in S, x in P subset Q} <w>_P <= C (sum_{x in P} b_P^2 <w>_P^2)^{1/2}, the last sum over P in S, P subset Q, and P = Q.
(3) By (2), Lemma 3 and (I2) for T_j^* on L^{p'}(sigma),
 int_Q (sum_P <w>_P 1_P)^{p'} sigma <= C N^{p'} int (sum_P b_P^2 sum_i theta_i^2 sum_G 1_G)^{p'/2} w <= C N^{p'} int (sum_P b_P^2 1_P)^{p'/2} w.
As p'/2 <= 1, Jensen's inequality and (1) bound this by C N^{p'} (a(w) w(Q))^{p'/2} w(Q)^{1-p'/2}.

## 4. The mixed bound

**Lemma 6.** t <= C A^{1/p} a(sigma)^{1/p} and t* <= C A^{1/p} a(w)^{1/p'} for every p.
*Proof.* The second follows from the first by duality ([sigma]_{A_{p'}} = A^{p'-1}). For the first use (I6) with l_P = <sigma>_P, mu = w, s = p. If p <= 2, <sigma>_{P'} w(P') = alpha_{P'} <sigma>_{P'}^{2-p} |P'|, and (I5) gives b_P <= C A <sigma>_P^{2-p} |P| / w(P). If p >= 2, <sigma>_{P'} w(P') = alpha_{P'}^{1/(p-1)} <w>_{P'}^{(p-2)/(p-1)} |P'|, and b_P <= C A^{1/(p-1)} <w>_P^{(p-2)/(p-1)} |P| / w(P). In both cases <sigma>_P w(P) b_P^{p-1} <= C A sigma(P). Sum over P.

## 5. Proof of Statement 1

By duality let p >= 2 (then A is replaced by A^{p'-1} and lambda_p, (1/2)max(1,1/(p-1)) change accordingly: (1/(p-1)) lambda_{p'} = 1/(3p-2) for p <= 2). S is good.
(a) a(sigma) <= C N^2 by Lemma 1, so t <= C A^{1/p} N^{2/p} <= C A^{1/2} N, since 2/p <= 1, A >= 1 and N >= c. Also a(w) <= C A for p >= 2, and a(w)^{1/p'} = a(w)^{1/2} a(w)^{1/2-1/p} <= C N A^{1/2-1/p}; so t* <= C A^{1/2} N. Only Lemma 1 was used.
(b) Corollary 4 gives A^{1/p} <= C N. So t <= C N^{1+2/p} <= C N^2, and by Proposition 5 and Lemma 1 t* <= C N (N^2)^{1/2}.
(c) By Lemma 2, t <= C A^{1/p} N^{1/p} <= C N^{1+1/p} <= C N^{3/2} and t* <= C N^{3/2}. For the second inequality: t <= C A^{1/p} N^{1/p} <= C A^{1/(p+2)} N, because A^{2/(p(p+2))} <= C N^{2/(p+2)} <= C N^{1-1/p} (2p <= (p+2)(p-1) for p >= 2). With theta = p/(p+2), Proposition 5 and Lemma 6,
 t* <= C (N a^{1/2})^{1-theta} (A^{1/p} a^{1-1/p})^{theta} = C A^{1/(p+2)} N^{2/(p+2)} a^{p/(p+2)} <= C A^{1/(p+2)} N, a = a(w) <= C N. QED

## 6. Statement 2(a)

(J) fails: m_j(xi_0) = m_j(-xi_0) for all j and some unit vector xi_0; so n >= 2. By duality let p >= 2. Let w(x) = |x.xi_0|^{-1+delta}, delta -> 0. Then A ~ 1/delta.
*A_S.* Let S be the dyadic cubes in a cube Q_0 with centre near 0 that meet {x.xi_0 = 0}; S is C_n-Carleson, and A_S 1_{Q_0} >= c log(1/|x.xi_0|) - C. So ||A_S|| >= c delta^{-1}, by int log(1/t)^p t^{-1+delta} dt ~ delta^{-p-1}.
*N <= C delta^{-1/2}.* Write x = (t, x'), t = x.xi_0, xi = (tau, eta). T' = T_j - m_j(xi_0) has the multiplier mu, homogeneous of degree 0, smooth off 0, mu(+-1, 0) = 0. Let Delta_k be Littlewood-Paley projections in x'. They act for fixed t, so their square function is bounded above and below on L^p(w) with constants that do not depend on w. The multiplier mu(tau, eta) psi(eta) of T' Delta_0 satisfies |d_tau^a d_eta^b| <= C (1+|tau|)^{-1-a}. So the kernel of T' Delta_k is at most 2^{kn} b(2^k t) (1+2^k|x'|)^{-n}, b(t) = C(1 + log^+ (1/|t|))(1+|t|)^{-2}. By the Fefferman-Stein inequality in x' it is enough to have, on R with v = |t|^{-1+delta} and B_k g = 2^k b(2^k .) * |g|,
 ||(sum |B_k g_k|^2)^{1/2}||_{L^p(v)} <= C delta^{-1/2} ||(sum |g_k|^2)^{1/2}||_{L^p(v)}.
For p = 2 this holds since ||B_k||_{L^2(v)} <= C [v]_{A_2}^{1/2}. For p > 2 let q = p/2 and h >= 0 in L^{q'}(v). Then int sum |B_k g_k|^2 h v <= C int sum |g_k|^2 M(h v), and by (I4) the norm of h -> M(hv)/v on L^{q'}(v) is that of M on L^{q'}(v^{1-q'}), at most C [v]_{A_q} <= C/delta.
Hence A^{1/2} N <= C/delta and N^2 <= C/delta. QED

## 7. Statements 3 and 4(a)

*3(b), 3(d).* For real K_j the odd part of m_j is i times a real odd continuous function on S^{n-1}. (J) says that these functions have no common zero. An odd continuous map S^{n-1} -> R^M \ {0} exists only if M >= n (Borsuk-Ulam). So M >= n, and for n >= 2 one real kernel violates (J). A complex single T gives an odd map into R^2, which has a zero if n >= 3. R_1 satisfies (ND), and 1(a), 2(a) give the best power.
*3(a), 3(c).* H and the family of all Riesz transforms satisfy (E) and (J), so the upper bounds follow from 1(c). The sharpness needs 2(b).
*4(a).* Let Omega_j(u_0) != 0 and Omega_k(-u_0) != 0, R' = R + L l(R) u_0. T_j(sigma 1_R) >= c <sigma>_R on R' gives <sigma>_R <w>_{R'} <= C N^2, and T_k(sigma 1_{R'}) on R gives <sigma>_{R'} <w>_R <= C N^2. Multiply, and use <w>_{R'} <sigma>_{R'} >= 1. QED

## 8. What is missing

* **2(b).** Heuristics only. For p >= 2 the proof above shows where equality is needed: a chain of a ~ N nested cubes P_k of S with almost constant w(P_k), and alpha_{P_k} ~ N^{1+p/2}. The sigma-mass in P_k minus P_{k+1} must sit where all T_j^* w are small. As Omega_j has mean zero, a shell of w-mass around such a point can cancel the field of the inner mass. I have no construction with a proof that N_p(w) stays of the right size.
* **4(b), 4(c).** Only a candidate, no proof. Let e be a direction transversal to u in which the kernels change sign. Near a point take w = |x.u|^{-1+delta} |x.e|^{-1+eps} with eps = 1/log N, and the same for sigma near a point at distance 1 in the direction u, with w = sigma = 1 elsewhere. The mass is X ~ 1/(delta eps), it lies in |x.e| <= 1/N up to a constant factor, and one expects N ~ delta^{-1/2} eps^{-1}. This gives X ~ N^2/log N and [w]_{A_2} ~ X^2 ~ N^4/(log N)^2, and the average over the cube that contains both points has the norm ~ X. Missing: the upper bound for N_2(w), including the interaction of the two points, which should be of size X/N.
* **5.** The bound C N^2 log(e+N) is not proved. What I have is ||A_S|| <= C N^3 for every p. *Proof.* T_2 = R_1^2 + (1/n) I has the kernel with Omega_2(u) = c (n u_1^2 - 1), c != 0, so (R_1, T_2) satisfies (E), and its norm is at most C N^2. Let p >= 2. Corollary 4 and Proposition 5 for this pair, with a(w) + a(sigma) <= C N^2 from Lemma 1 for R_1 alone, give A^{1/p} <= C N^2, t* <= C N^2 N and, by Lemma 6, t <= C N^2 N^{2/p} <= C N^3. For p <= 2 use duality.
 For one chain of cubes the power 2 comes out as follows (p = 2, heuristic): if the w-mass sits at a point and the sigma-mass of P_k is seen from it in a direction orthogonal to e_1, go through a cube Z_k shifted by l(P_k) in the direction e_1. One function w 1 gives sum_k <w>_{P_k} <sigma>_{Z_k} <= C N^2, and <sigma>_{P_k} <w>_{Z_k} <= C N^2; so sum_k alpha_{P_k} <= C N^4. For general w the first sum has cancellation, and this is the gap.
