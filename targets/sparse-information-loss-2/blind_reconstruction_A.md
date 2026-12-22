Curated by Paata Ivanisvili

# Blind reconstruction A (levels 1 and 2) of `blind_statements_A.md` (N028)

*Level 1* (Sections 1-7; 22 December 2026, first version 08:03 PT, the time 07:00 PT was missed): only the statements file (md5 5de09e9833d86dedd9d0656c278e6651) and the rules were read. *Level 2* (Sections 8-13): on request the hints file `blind_hints_A.md` (md5 1de42f170e6cc478e414d272cda8eba6) was opened at 08:17 PT for the statements 2(b), 4(b), 4(c), 5 (and 3(a), 3(c), which use 2(b)). No other file of the project was opened. Section 11 says which hints were used and where a hint is not sufficient. Sources of the quoted theorems: Section 0. Literature: Section 13, searched after the proofs were written.

## Verdicts

| Statement | Verdict | Level | Remark |
|---|---|---|---|
| 1(a) | VALID, proved | 1 | holds without (ND): it is enough that not all Omega_j vanish |
| 1(b) | VALID, proved | 1 | |
| 1(c), both inequalities | VALID, proved | 1 | |
| 2(a) | VALID, proved | 1 | |
| 2(b) | VALID, proved (Section 8) | 2 | all n >= 1, all p, all families; hint 8 leaves out one step, Section 11 |
| 3(a), 3(c) | VALID, proved | upper bounds 1, sharpness 2 | sharpness from 2(b) |
| 3(b) | VALID, proved | 1 | |
| 3(d) | VALID, proved | 1 | |
| 4(a) | VALID, proved | 1 | |
| 4(b), 4(c) | VALID, proved (Section 9) | 2 | stronger: true without the logarithms, and it is enough that all Omega_j vanish at one vector |
| 5 | VALID, proved (10.1-10.3) | 2 | stronger: the norm of A_S is <= C N^2, without the logarithm (10.4; the verdict does not use it); also the maximal operator has norm <= C N^2 on L^p(w) (10.2) |

Notation: A = [w]_{A_p}, N = N_p(w), alpha_P = <w>_P <sigma>_P^{p-1}. C may change; it depends on n, p, T, Lambda. T_j^* is the adjoint for the unweighted pairing; its kernel has Omega_j^*(u) = conj Omega_j(-u) and its multiplier is conj m_j. T_j^* on L^{p'}(sigma) has the norm of T_j on L^p(w). (E), (J) and "not all Omega_j = 0" pass to the family T^*. N >= max ||m_j||_infty > 0: dilate w about a Lebesgue point. By monotone convergence S is finite.

## 0. Imported facts

(I1) *Testing.* For S in one lattice, ||A_S||_{L^p(w)} <= C(t + t*), where t^p = sup_Q sigma(Q)^{-1} int_Q (sum_{P in S, P subset Q} <sigma>_P 1_P)^p w and t*^{p'} = sup_Q w(Q)^{-1} int_Q (sum_{P in S, P subset Q} <w>_P 1_P)^{p'} sigma (T. Hytonen, arXiv:1212.3840v1, Theorem 2.8, p. 7, for all coefficients lambda_Q >= 0 and any two weights; Lacey, Sawyer, Uriarte-Tuero, arXiv:0911.3437, Theorem 1.11, (1.12); both opened).
(I2) *Marcinkiewicz-Zygmund:* a linear operator T bounded on L^p(mu) satisfies ||(sum |T f_j|^2)^{1/2}||_{L^p(mu)} <= C_p ||T|| ||(sum |f_j|^2)^{1/2}||_{L^p(mu)}. *Proof.* For independent real Gaussian g_j, (sum |a_j|^2)^{p/2} is comparable with E|sum g_j a_j|^p; integrate |T(sum g_j f_j)|^p.
(I3) *Janson, Uchiyama:* (J) implies ||f||_{H^1} <= C(||f||_1 + sum_j ||T_j f||_1); quoted in the statement. This is A. Uchiyama, Acta Math. 148 (1982), 215-241, Corollary 2, p. 218 (opened): if sum_j |m_j(xi) - m_j(-xi)| != 0 on the sphere, then ||h||_1 + sum_j ||T_j h||_1 is comparable with ||h||_{H^1}. The necessity of (J) is S. Janson, Math. Scand. 41 (1977), 140-152, Theorem 5 (opened).
(I4) *Buckley:* ||M||_{L^r(u)} <= C [u]_{A_r}^{1/(r-1)}; it follows from T. Hytonen, C. Perez, arXiv:1103.5562, Corollary 1.13 (opened).
(I5) *Kolmogorov type:* if S is Carleson and 0 <= s < 1, then sum_{P in S, P subset Q} <h>_P^s |P| <= C_s <h>_Q^s |Q|.
(I7) a(w) <= C [w]_{A_infty} <= C [w]_{A_p} for the numbers a(w) of Section 1 (Fujii-Wilson constant; same paper, p. 2, the display after the definition of [w]'_{A_infty}, and Proposition 2.2).
(I6) For s >= 1 and a measure mu: int (sum_P l_P 1_P)^s dmu <= C_s sum_P l_P mu(P) b_P^{s-1}, b_P = mu(P)^{-1} sum_{P' subset P} l_{P'} mu(P') (Cascante, Ortega, Verbitsky). *Proof.* Let b^* = sup_{P containing x} b_P. For g >= 0, sum_P l_P mu(P) <g>^mu_P <= C int b^* M_mu g dmu (group the P by <g>_P ~ 2^k and take maximal cubes), so the left side is at most C int (b^*)^s dmu. If P_0 is maximal with b_{P_0} > 2^k, the P' in P_0 with b_{P'} <= 2^{k-1} contribute at most 2^{k-1} mu(P_0) to sum_{P' subset P_0} l_{P'} mu(P'); so 2^{ks} mu{b^* > 2^k} <= C 2^{k(s-1)} sum_{b_{P'} > 2^{k-1}} l_{P'} mu(P'). Sum over k.
(I8) *Burkholder:* the square function of a martingale is bounded on L^q, 1 < q < infinity (D. Burkholder, Ann. Math. Statist. 37 (1966), 1494-1504, Theorem 9; opened). *Three lattices:* A. Lerner, F. Nazarov, arXiv:1508.05639, Theorem 3.1 (opened); it gives M <= C sum_i M^{D_i} over finitely many dyadic lattices. *Carleson embedding:* arXiv:1103.5562, Theorem 4.5 (opened). Also used, standard: weak type (1,1) of R_1, the Fefferman-Stein inequality for M on L^p(l^2), Littlewood-Paley theory, the Borsuk-Ulam theorem, max-flow min-cut.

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
*Proof.* Consider sigma and Q. Let W be the maximal dyadic subcubes of Q with 5W subset Q. The 3W have bounded overlap. Every P in S, P subset Q, l(P) <= 2^{-s} l(Q) lies in some W (kappa >= 5). Let eta be a bump, 1_W <= eta <= 1_{2W}, g = eta sigma, f = g - (int g) psi with a bump psi on W, int psi = 1. Then ||f||_1 <= 2 sigma(2W); int_{3W} |T_j g| <= N sigma(2W)^{1/p} sigma(3W)^{1/p'} <= N sigma(3W); int_{3W} |T_j psi| <= C; and outside 3W |T_j f| is integrable with integral <= C ||f||_1, because int f = 0. f is in H^1, since sigma is locally in some L^r, r > 1, and int f = 0. By (I3) ||f||_{H^1} <= C N sigma(3W). For a nonnegative bump Phi, sup_{t <= l(W)} g*Phi_t <= sup_t |f*Phi_t| + C sigma(2W)/|W|. So int_W M(1_W sigma) <= C N sigma(3W) (local maximal function), and sum_{P in S, P subset W} sigma(P) <= C N sigma(3W). Sum over W.

## 3. Lower bounds under (E)

**Lemma 3.** Let (E) hold. There are numbers theta_i > 0, sum theta_i^2 < infinity, and K = 2^k such that for every cube P and almost every x in P
 <w>_P^2 <= C sum_j sum_{i >= 0} theta_i^2 sum_{G in G_i(P)} |T_j^*(w 1_G)(x)|^2,
where G_i(P) are the dyadic subcubes of P with side 2^{-r} K^{-i-1} l(P), r = r(T) fixed.
*Proof.* Let B_i be the cube with centre x and side C_0 K^{-i} l(P), C_0 = 2. As w(P cap B_i) -> 0, there is a first i with w(P cap B_{i+1}) <= w(P cap B_i)/2. Then the mass of P cap (B_i minus B_{i+1}) is at least 2^{-i-1} w(P). Divide it by the cubes of G_i(P), r large: some G carries c 2^{-i} w(P), all y in G have |x-y| <= C K^{-i} l(P), and the directions of x-y, y in G, vary little. By (E) and compactness some Omega_j^* is at least c in modulus and almost constant there. So |T_j^*(w 1_G)(x)| >= c 2^{-i} K^{in} <w>_P. Take theta_i = 2^i K^{-in}, K^n >= 8.

**Corollary 4.** (E) implies A <= C N^p.
*Proof.* By Lemma 3, (I2) for T_j^* on L^{p'}(sigma), and w^{p'} sigma = w:
 <w>_P^{p'} sigma(P) <= C N^{p'} int (sum_i theta_i^2 sum_G 1_G)^{p'/2} w <= C N^{p'} w(P).
So <w>_P^{p'-1} <sigma>_P <= C N^{p'}; raise this to the power p-1.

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
*A_S.* Let Q_0 be a dyadic cube that meets h = {x.xi_0 = 0} in its interior, and S the dyadic cubes R in Q_0 for which 3R meets h; S is C_n-Carleson. If x in R and l(R) >= |x.xi_0|, then R is in S; so A_S 1_{Q_0} >= log_2(1/|x.xi_0|) - C on Q_0. So ||A_S|| >= c delta^{-1}, by int_0^1 log(1/t)^p t^{-1+delta} dt ~ delta^{-p-1} and w(Q_0) ~ delta^{-1}.
*N <= C delta^{-1/2}.* Write x = (t, x'), t = x.xi_0, xi = (tau, eta). T' = T_j - m_j(xi_0) has the multiplier mu, homogeneous of degree 0, smooth off 0, mu(+-1, 0) = 0. Let Delta_k be Littlewood-Paley projections in x'. They act for fixed t, so their square function is bounded above and below on L^p(w) with constants that do not depend on w. The multiplier mu(tau, eta) psi(eta) of T' Delta_0 satisfies |d_tau^a d_eta^b| <= C (1+|tau|)^{-1-a}. So the kernel of T' Delta_k is at most 2^{kn} b(2^k t) (1+2^k|x'|)^{-n}, b(t) = C(1 + log^+ (1/|t|))(1+|t|)^{-2}. By the Fefferman-Stein inequality in x' it is enough to have, on R with v = |t|^{-1+delta} and B_k g = 2^k b(2^k .) * |g|,
 ||(sum |B_k g_k|^2)^{1/2}||_{L^p(v)} <= C delta^{-1/2} ||(sum |g_k|^2)^{1/2}||_{L^p(v)}.
For p = 2 this holds since ||B_k||_{L^2(v)} <= C [v]_{A_2}^{1/2}. For p > 2 let q = p/2 and h >= 0 in L^{q'}(v). Then int sum |B_k g_k|^2 h v <= C int sum |g_k|^2 M(h v), and by (I4) the norm of h -> M(hv)/v on L^{q'}(v) is that of M on L^{q'}(v^{1-q'}), at most C [v]_{A_q} <= C/delta.
Hence A^{1/2} N <= C/delta and N^2 <= C/delta. QED

## 7. Statements 3 and 4(a)

*3(b), 3(d).* For real K_j the odd part of m_j is i times a real odd continuous function on S^{n-1}. (J) says that these functions have no common zero. An odd continuous map S^{n-1} -> R^M \ {0} exists only if M >= n (Borsuk-Ulam). So M >= n, and for n >= 2 one real kernel violates (J). A complex single T gives an odd map into R^2, which has a zero if n >= 3. R_1 satisfies (ND), and 1(a), 2(a) give the best power.
*3(a), 3(c).* H and the family of all Riesz transforms satisfy (E) and (J), so the upper bounds follow from 1(c). By 2(b), ||A_S|| >= c [w]^{lambda_p} N and >= c N^{3/2} along weights with [w] -> infinity; there ||A_S|| -> infinity (Section 8), so N -> infinity by 1(c), and neither exponent can be lowered.
*4(a).* Let Omega_j(u_0) != 0 and Omega_k(-u_0) != 0, R' = R + L l(R) u_0. T_j(sigma 1_R) >= c <sigma>_R on R' gives <sigma>_R <w>_{R'} <= C N^2, and T_k(sigma 1_{R'}) on R gives <sigma>_{R'} <w>_R <= C N^2. Multiply, and use <w>_{R'} <sigma>_{R'} >= 1. QED

## 8. Statement 2(b) (level 2, hint 8)

**8.0. What is constructed.** Let 1 < q <= 2, nu = 2, 3, ..., kappa = nu^{3q/2-1}. I construct weights u, v = u^{1-q'} on R^n (so u = v^{1-q}), which depend on x_1 only and are bounded above and below, such that
 (i) ||T||_{L^q(u)} <= C nu for every T = p.v. K*, K(x) = Omega(x/|x|)|x|^{-n}, Omega smooth with mean zero (C depends on q, n, Omega);
 (ii) c kappa <= [u]_{A_q} <= C kappa;
 (iii) ||A_S||_{L^q(u)} >= c nu^{3/2} for some 8/7-Carleson family S.
*This gives 2(b).* For p <= 2 let q = p, w = u: [w]^{lambda_p} <= C nu^{(3p/2-1)/(3p-2)} = C nu^{1/2}. For p > 2 let q = p', w = v: [w]_{A_p} = [u]_{A_q}^{p-1} <= C nu^{(3p'/2-1)(p-1)} = C nu^{(p+2)/2}, so again [w]^{lambda_p} <= C nu^{1/2}; the norms of T_j and A_S on L^p(v) are those of T_j^* and A_S on L^q(u). In both cases N_p(w) <= C nu, so ||A_S|| >= c nu^{3/2} is at least c [w]^{lambda_p} N_p(w) and at least c N_p(w)^{3/2}. No hypothesis on T is used.

**8.1. Construction.** I = [a, a+l) has the children I^- = [a+l/4, a+5l/16), I^+ = [a+11l/16, a+3l/4). Gen_0 = {[0,1)}, Gen_{k+1} = the children of Gen_k; l_k = 16^{-k}; E_k = union of Gen_k; G_I = I minus (I^- u I^+); G_k = E_k minus E_{k+1} for 0 <= k < nu; G_{-1} = R minus [0,1). Let X = nu^{q/2}, delta = 2^{-6-X}, a = (1-1/X)/(q-1), rho_I(t) = max(delta, |t-z_I|/|I|) and
 v = 8^nu on E_nu;  v = (8^k/nu) rho_I^a on G_I, I in Gen_k;  v = 1/nu on G_{-1}.  So u = (8^k/nu)^{1-q} rho_I^{-1+1/X} on G_I.
The points z_I are chosen for k = nu-1, nu-2, ..., 0 in this order: h_k(t) = int_{E_{k+1}} v(s)/(t-s) ds depends only on the z of later generations, and z_I is the zero of h_k between I^- and I^+.
(8.1) 2^{-k} <= v(I) <= 2*2^{-k} for I in Gen_k, because v(G_I) <= 8^k l_k/nu = 2^{-k}/nu.
(8.2) *z_I exists, is unique, and dist(z_I, I^- u I^+) >= |I|/32.* h_k is strictly decreasing between I^- and I^+. Let |I| = 16 units, I = [0,16), m = 2^{-k-1}. At t = 5.5 the interval I^- contributes at least m/1.5, I^+ at least -2m/5.5, and the intervals outside I at most sum_{j>=1} 4m 2^{j-1}/(96*16^{j-1}) < 0.05m in modulus (the sibling of the (j-1)-st ancestor of I has the mass <= 4m 2^{j-1} and the distance 96*16^{j-1}). So h_k(5.5) > 0.25m > 0, and h_k(10.5) < 0 by the same estimate.
(8.3) u(G_I) is between c kappa 8^{-kq} 2^{-k} and C kappa 8^{-kq} 2^{-k}, and int_{G_I} rho_I^q u <= C nu^{q-1} 8^{-kq} 2^{-k}. (int_{G_I} rho_I^{-1+1/X} is comparable with X|I| by the choice of delta.)
Let C_I = {|t-z_I| <= |I|/64}, R_I = G_I minus C_I, C_k, R_k the unions over Gen_k. On R_k we have v ~ 8^k/nu, u ~ (8^k/nu)^{1-q}. Moreover dist(C_I, complement of G_I) >= |I|/64, dist(G_k, E_{k+2}) >= l_k/64, and different intervals of Gen_k have distance >= 6 l_k.
In R^n the same letters denote the sets times R^{n-1}; x = (x_1, x').

**8.2. Proof of (ii), (iii).** (ii) <u>_{[0,1)} <v>_{[0,1)}^{q-1} >= c kappa. For the upper bound let P be an interval. If |P| >= c, then <v>_P <= C(1/|P| + 1/nu), <u>_P <= C(kappa/|P| + nu^{q-1}), and the product is <= C kappa. If |P| < c meets G_{-1} and [0,1), or lies in G_{-1}, the weights are comparable with constants on P. Let P lie in [0,1) and I be the smallest interval of the construction that contains P, I in Gen_k. If |P| >= c|I|: <v>_P <= C 8^k and <u>_P <= C u(I)/|I| <= C 16^k sum_{j>=k} 2^{j-k} kappa 8^{-jq} 2^{-j} + (the part in E_nu, smaller) <= C kappa 8^{k(1-q)}; product <= C kappa. If |P| < c|I|: P lies in G_I and at most one adjacent G_{I'}, I' a child of I, and is near at most one of the points z; so the product is at most C times the A_q constant of max(|t|, delta')^{-1+1/X}, that is C X <= C kappa; or (k = nu-1) P lies in E_nu u R_I, and the product is <= C nu^{q-1} <= C kappa.
(iii) S = {I x J : I in Gen_k, J a dyadic cube of R^{n-1} with side l_k, 0 <= k < nu} lies in the standard lattice. A cube Q of S contains 2*16^{n-1} cubes of the next generation, of total measure |Q|/8; so S is 8/7-Carleson. Let Q_0 = [0,1)^n, f = v 1_{Q_0}. Then int |f|^q u = v(Q_0) <= 2, and A_S f >= <v>_{I x J} >= 8^k over G_I. So int (A_S f)^q u >= sum_k 2^k 8^{kq} c kappa 8^{-kq} 2^{-k} = c nu kappa = c nu^{3q/2}.

**8.3. Tools for (i).** Let g = v f; then ||g||_{L^q(u)} = ||f||_{L^q(v)}, and we need ||Tg||_{L^q(u)} <= C nu ||f||_{L^q(v)} for bounded f with compact support. For x_1 in G_I put x* = (z_I, x'). Let m_k = sum_{I in Gen_k} 2^{-k} delta_{z_I} x dx'.
(T1) For a ball B of radius r >= l_k: v(B n E_k) + m_k(B) <= C r^{n-1} min(1, r^{1/4}) and v(B n G_k) <= C nu^{-1} r^{n-1} min(1, r^{1/4}). (16^{-i/4} = 2^{-i}.) So int_{|x-y|>=s} |x-y|^{-n} dmu(y) <= C s^{-3/4} for s >= c l_k, mu = v 1_{E_k} or m_k, with an additional factor 1/nu for v 1_{G_k}. Note l_k^{-3/4} = 8^k. Schur's test: the operator with kernel |x-y|^{-n} 1_{|x-y|>=s} from L^q(mu_1) to L^q(mu_2) has norm <= a_1^{1/q'} a_2^{1/q}, if a_i are these bounds for mu_i.
(T2) If |Phi(x)| <= Phi*(x*) on G_k, then by (8.3) int_{G_k} |Phi|^q u <= C kappa 8^{-kq} ||Phi*||^q_{L^q(m_k)} and int_{G_k} rho_I^q |Phi|^q u <= C nu^{q-1} 8^{-kq} ||Phi*||^q_{L^q(m_k)}.
(T3) If u is comparable with one constant on A u B, then ||1_A T 1_B||_{L^q(u)} <= C.
(T4) ||1_{G_I} T 1_{G_I}||_{L^q(u)} <= C X. *Proof.* Let eps = 1/X, omega = max(|x_1|, r_0)^{-1+eps}, A_0 = {|x_1| <= r_0}, A_i = {r_{i-1} < |x_1| <= r_i}, r_i = 2^i r_0. If |i-j| <= 1, 1_{A_i} T 1_{A_j} is bounded by (T3). Otherwise its kernel is <= C(r + |x'-y'|)^{-n}, r = max(r_i, r_j), so its norm on L^q(dx) is <= C r_i^{1/q} r_j^{1/q'}/r, and on L^q(omega) it is <= C 2^{-(j-i) eps/q} for i < j and <= C 2^{-(i-j)/q'} for i > j. Sum over j-i.

**8.4. All terms except the main term.** f_j = f 1_{G_j}, g_j = v f_j.
(a) *G_j -> G_k, 0 <= j <= k+1.* If two parts of G_j and G_k have distance >= s, s = c l_j for j <= k-2 and s = c l_k for j >= k-1, then |T g_j(x)| <= C int_{|x*-y|>=s'} |x*-y|^{-n} |f_j| v dy, s' = c's, and (T1), (T2) give int |T g_j|^q u <= C kappa 8^{-kq} s^{-3q/4} nu^{1-q} ||f_j||^q <= C nu^{q/2} 8^{-(k-j)q} ||f_j||^q (norms in L^q(v)). This covers j <= k-2, different I, I' in Gen_k, and for |j-k| = 1 the pairs (C_j, G_k), (R_j, C_k). The pairs (R_j, R_k), |j-k| = 1, are covered by (T3), and the same I by (T4). Since X <= nu, the sum over j <= k+1 is bounded by C nu ||f|| in l^q(k).
(b) *G_{-1} -> [0,1).* For (R_0, G_{-1}) use (T3). Otherwise the distance is >= c, and |T g_{-1}(x)| <= C nu^{-1} Psi(x'), Psi(x') = int |f_{-1}(y)| (1+|y_1|+|x'-y'|)^{-n} dy. By Minkowski and Young ||Psi||_q <= C int (1+|y_1|)^{-1} ||f_{-1}(y_1, .)||_q dy_1 <= C ||f_{-1}||_{L^q(dy)} = C nu^{1/q} ||f_{-1}||_{L^q(v)}. As int_0^1 u dt <= C kappa, the q-th power of the norm is <= C kappa nu^{1-q} = C nu^{q/2}.
(c) *Target G_{-1}*, u = nu^{q-1}. From G_{-1} and from R_0: (T3). From the rest of [0,1): |Tg(x)| <= C int_{0<y_1<1} |f| v (1+|x_1|+|x'-y'|)^{-n} dy; by Hoelder in y_1 (v([0,1)) <= 2) and Young the q-th power of the norm is <= C nu^{q-1} int (1+|x_1|)^{-q} dx_1 <= C nu^{q-1}.
(d) *Target E_nu*, u = 8^{nu(1-q)}. From E_nu: (T3). From G_j (j < nu-1) and C_{nu-1}, distance >= c l_j: |B n E_nu| <= C 8^{-nu} r^{n-1} min(1, r^{1/4}) for r >= l_j, so Schur's test gives the q-th power 8^{nu(1-q)} (nu^{-1} 8^j)^{q-1} 8^{j-nu} = nu^{1-q} 8^{-(nu-j)q}. From R_{nu-1}: 8^{nu(1-q)} int_{R_{nu-1}} |f v|^q <= C nu^{1-q} ||f||^q.
(e) *E_{k+1} -> G_k, reduction to x*.* For k <= nu-2 write
 T(g 1_{E_{k+1}})(x) = [T(g 1_{E_{k+2}})(x) - T(g 1_{E_{k+2}})(x*)] + T(g 1_{E_{k+1}})(x*) - T g_{k+1}(x*) + T g_{k+1}(x).
The last two terms are treated in (a) (z_I has distance >= c l_k from G_{k+1}). The bracket is <= C rho_I(x_1) int_{|x*-y|>=c l_k} |x*-y|^{-n} |f| v 1_{E_{k+2}} dy: for x_1 in C_I by the mean value theorem, for x_1 in R_I trivially. By (T1), (T2) its q-th power is <= C nu^{q-1} 8^{-kq} 8^{kq} ||f||^q; the sum over k is <= C nu^q ||f||^q. For k = nu-1 the same holds on C_I with E_nu in place of E_{k+2}, and on R_I directly int_{R_{nu-1}} |T(g 1_{E_nu})|^q u <= C (8^nu/nu)^{1-q} int_{E_nu} |f v|^q <= C nu^{q-1} ||f||^q.
What remains is the main term sum_{k<nu} kappa 8^{-kq} ||T(g 1_{E_{k+1}})(z_I, x')||^q_{L^q(m_k)}.

**8.5. The main term.** *Cancellation.* k(t) = int_{R^{n-1}} K(t, x') dx' converges absolutely for t != 0 and is homogeneous of degree -1; k(1)+k(-1) = 0, because (k(1)+k(-1)) log 2 = int_{1<|x_1|<2} K dx = log 2 int_{S^{n-1}} Omega = 0. So k(t) = b/t, and
 (8.4) int K(x*-y) v(y) 1_{E_{k+1}}(y) dy = b h_k(z_I) = 0 for every T at the same points.
*Good points.* Take a random lattice in R^{n-1} with the cubes D'_j of side l_j, j in Z. Call x' k-good if dist(x', bd J) >= c_0 16^{-(k+j)/2} for all J in D'_j, j <= k. For small c_0 every x' is k-good with probability >= 1/2. So it is enough to bound, for each fixed lattice, the main term with the integration over k-good x'. (n = 1: nothing to do.)
*Martingale.* S_j = {I x J: I in Gen_j, J in D'_j} for 0 <= j <= nu, S_j = {[0,1) x J: J in D'_j} for j < 0. Averages are with respect to v dx. F_j = sum_{Q in S_j} <f>_Q 1_Q + f 1_{G_0 u ... u G_{j-1}}, F_{nu+1} = f 1_{[0,1)}, D_j = F_{j+1} - F_j. This is a martingale for v dx on [0,1) x R^{n-1}; D_j lives on E_j (j >= 0), has mean zero on every Q in S_j, and D_j is constant on the cubes of S_{j+1} for j < nu. By Burkholder ||(sum |D_j|^2)^{1/2}||_{L^q(v)} <= C ||f||_{L^q(v)}, and as q <= 2, Hoelder gives
 (8.5) sum_{0<=j<=nu} ||D_j||^q_{L^q(v)} <= C nu^{1-q/2} ||f||^q_{L^q(v)}.
*Claim:* for each k < nu, ||1_{good} T(g 1_{E_{k+1}})(x*)||_{L^q(m_k)} <= C 8^k sum_{i<=nu} 8^{-|k-i|/2} ||D_i||_{L^q(v)}.
Proof. Let x' be k-good and Q_j the cube of S_j that contains x* (j <= k), c = <f>_{Q_k}. By (8.4) we may replace f by f - c. On E_{k+1}, f - c = sum_{j=k+1}^{nu} D_j + (F_{k+1} - c). Let Pos_s be the positive operator with the kernel |x-y|^{-n} 1_{|x-y|>=s} with respect to v dy on E_{k+1}, or on E_k.
 - j >= k+1: D_j has mean zero on the cubes of S_j, whose diameter is C l_j, and |x*-y| >= l_k/32 on E_{k+1}. So |int K(x*-y) D_j v dy| <= C 16^{-(j-k)} Pos_{c l_k}|D_j|(x*), and by (T1) the norm in L^q(m_k) is <= C 16^{-(j-k)} 8^k ||D_j||.
 - F_{k+1} - c on Q_k is D_k: at most C 8^k ||D_k||.
 - y in E_{k+1}, y in Q_j minus Q_{j+1}, j < k. Then |x*-y| >= s_j := c 16^{-(k+j)/2}: if y_1 is in I minus I_{j+1}, I in Gen_j, it lies in the sibling of I_{j+1}, at distance >= 6 l_{j+1}; otherwise y' and x' are in different cubes of D'_{j+1} and x' is k-good. And F_{k+1}(y) - c = sum_{i=j}^{k} D_i(y) - sum_{i=j}^{k-1} D_i(x*). So this part of the integral is at most C sum_{i<=k} sum_{j<=min(i,k-1)} [Pos_{s_j}|D_i|(x*) + |D_i(x*)| Pos_{s_j}1(x*)], where the last term is present for i < k. By (T1) ||Pos_{s_j}|D_i| ||_{L^q(m_k)} <= C s_j^{-3/4} ||D_i|| and Pos_{s_j}1 <= C s_j^{-3/4} = C 8^{(k+j)/2}; ||D_i||_{L^q(m_k)} <= ||D_i||_{L^q(v)} for i < k, since D_i is constant on Q in S_{i+1} and m_k(Q) <= v(Q). The sum over j <= i is C 8^{(k+i)/2} = C 8^k 8^{-(k-i)/2}. (For almost every lattice any two points lie in a common cube.) QED
*End.* By the claim and Hoelder the main term is at most C kappa sum_i gamma_i ||D_i||^q, with gamma_i <= C, and gamma_i <= C 8^{-c|i|} for i < 0. The i < 0 contribute C kappa ||f||^q, the others by (8.5) C kappa nu^{1-q/2} ||f||^q = C nu^q ||f||^q. As q <= 2, kappa = nu^{3q/2-1} <= nu^q. So ||T||_{L^q(u)} <= C nu. QED

## 9. Statements 4(b), 4(c) (level 2, hint 9): true, and true without the logarithms

**Proposition 9.1.** Let n >= 2 and let e be a unit vector with Omega_j(-e) = 0 for all j (that is, (E) fails). For 0 < delta < 1/4 there is a weight w, delta^n <= w <= delta^{-n}, with N_2(w) <= C delta^{-1/2} and <w>_R <w^{-1}>_R >= c delta^{-2} for R = [-1,1]^n.
*So 4(b), 4(c) hold in the stronger form* [w]_{A_2} >= c N_2(w)^4, and the averaging operator over R has on L^2(w) the norm (<w>_R <w^{-1}>_R)^{1/2} >= c N_2(w)^2. Under (ND), N_2(w) -> infinity as delta -> 0 by 4(a). One vanishing direction -e is enough. Together with Corollary 4: for n >= 2, under (ND), [w]_{A_2} <= C N_2(w)^2 holds if (E) holds, and 4 is the best power if (E) fails.
*Proof.* x = s e + x^perp, theta = |x^perp|/|x|, theta_d = max(theta, delta); w = theta_d^n for s > 0, w = theta_d^{-n} for s <= 0, sigma = 1/w. (So w is homogeneous of degree 0; theta = 1 at s = 0.) Let Sigma_k = {2^k <= |x| < 2^{k+1}}, H^+ = {s > 0}, H^- = {s <= 0}. Since the area element of the sphere is comparable with theta^{n-2} d(angle),
 (9.1) w(H^- n Sigma_k) + sigma(H^+ n Sigma_k) <= C 2^{kn}/delta; w(H^+ n Sigma_k) + sigma(H^- n Sigma_k) <= C 2^{kn};
 (9.2) int_{H^- n Sigma_k} |x^perp|^2 w + int_{H^+ n Sigma_k} |x^perp|^2 sigma <= C 2^{k(n+2)}.
The cube R contains {-1/2 < s < -1/4, |x^perp| < delta/4}, where w = delta^{-n}; so <w>_R >= c/delta, and <sigma>_R >= c/delta in the same way.
Let T = T_j. The norm on L^2(w) is that of f -> T(sigma f) from L^2(sigma) to L^2(w). Let B_{kl} be the block from Sigma_l to Sigma_k. *Claim:* ||B_{kl}|| <= C delta^{-1/2} 2^{-n|k-l|/2}. Then the sum over the diagonals k-l = const gives ||T|| <= C delta^{-1/2}.
(1) *From H^+ to H^-, |k-l| >= 2, or |k-l| <= 1 with theta(x), theta(y) < 1/2.* Then |x-y| >= c 2^{max(k,l)}, and x-y = -(|s_x|+s_y) e + (x^perp - y^perp). Since Omega(-e) = 0 and Omega is Lipschitz, |K(x-y)| <= C (|x^perp|+|y^perp|) |x-y|^{-n-1}. By (9.1), (9.2) the square of the Hilbert-Schmidt norm is at most
 C 2^{-(2n+2)max(k,l)} [2^{k(n+2)} 2^{ln}/delta + 2^{kn} 2^{l(n+2)}/delta] <= C delta^{-1} 2^{-n|k-l|}.
(2) *All other pairs of half-spaces, |k-l| >= 2, and from {s<0, theta<1/2} to {s>0, theta<1/2}, |k-l| <= 1.* The kernel is <= C 2^{-n max(k,l)}, and at most one of the two masses in (9.1) is large: the square is <= C 2^{-2n max(k,l)} 2^{(k+l)n}/delta.
(3) *|k-l| <= 1, both points in {s <= 0} u {theta >= 1/2}.* By dilation k = 0. Here w is comparable with omega = max(|x^perp|, delta)^{-n}, |x^perp| <= 4. Let A_0 = {|x^perp| <= delta}, A_i = {2^{i-1} delta < |x^perp| <= 2^i delta}. For |i-i'| <= 1 the block from A_{i'} to A_i is bounded. Otherwise its kernel is <= C (2^{max(i,i')} delta + |s-s'|)^{-n}, its norm on L^2(dx) is <= C 2^{-|i-i'|(n-1)/2}, and on L^2(omega) it is <= C 2^{(i'-i)/2} for i < i' and <= C 2^{-(i-i')/2} for i > i'. Since 2^{i'-i} <= C/delta, the sum is <= C delta^{-1/2}.
(4) *|k-l| <= 1, both points in {s > 0} u {theta >= 1/2}:* (3) for T^* and sigma, by duality. The cases (1)-(4) cover all pairs. QED

*The example in 4(c).* On the circle x_1^3 = (3 cos t + cos 3t)/4 and x_1^2 x_2 = (sin t + sin 3t)/4 have mean zero, both vanish at (0, +-1), and Omega_1(+-1, 0) = +-1; so (E) fails and (ND) holds. The multiplier of p.v. e^{ikt}|x|^{-2} is (2 pi/|k|)(-i)^{|k|} e^{ik phi}. So m_1 = c (3 cos phi - (1/3) cos 3 phi) = 4c cos phi (1 - (1/3)cos^2 phi) and m_2 = c (sin phi - (1/3) sin 3 phi) = (4c/3) sin^3 phi, c != 0. They are odd and have no common zero: (J) holds. For one Riesz transform R_1, n >= 2, take e = e_2. The first inequality of (1c) fails without (E), as N^2 is not <= C N^{3/2}.

## 10. Statement 5 (level 2, hint 10)

n >= 2, N = ||R_1||_{L^p(w)} = ||R_1||_{L^{p'}(sigma)}, K(x) = c_n x_1 |x|^{-n-1}. By duality it is enough to bound t* for every p in (1, infinity). D is any dyadic lattice; no goodness of the families is used here.

**Lemma 10.1.** Let F in D be Lambda'-Carleson. Then sum_{P in F, P subset Q} w(P) <= C N^2 w(Q) for all Q in D, and int_Q (sum_{P in F, P subset Q} 1_P)^s w <= C_s N^{2s} w(Q) for every s > 0.
*Proof.* This is Lemma 1 for w, with the following change. If P subset Q, l(P) <= l(Q)/8, then one of the cubes P + 2l(P)e_1, P - 2l(P)e_1 lies in Q; call it P'. On P', |R_1(w 1_P)| >= c <w>_P. The rest of the proof is unchanged. The second inequality is Jensen's inequality for s <= 1; for s > 1 let g >= 0: sum_P w(P) <g>^w_P <= C N^2 int_Q (M^D_w g) w, by the Carleson property on the maximal cubes with <g>^w_P > t, and M^D_w is bounded on L^{s'}(w).

**Proposition 10.2.** ||M||_{L^{p'}(sigma)} <= C N^2 for every 1 < p < infinity. (M is the maximal operator over cubes that contain the point.)
*Proof.* M <= C sum of M^{D_i} over finitely many dyadic lattices D_i. Let tau^{p'} = sup_i sup_{Q in D_i} w(Q)^{-1} int_Q (M^{D_i}(w 1_Q))^{p'} sigma.
(0) ||M^D||_{L^{p'}(sigma)} <= C tau (Sawyer). *Proof.* Let h = f w >= 0 and let E_P be disjoint sets on which <h>_P >= M^D h/2. Then int (M^D h)^{p'} sigma <= C sum_P sigma(E_P) <w>_P^{p'} (<f>^w_P)^{p'}, the coefficients c_P = sigma(E_P) <w>_P^{p'} satisfy sum_{P subset Q} c_P <= tau^{p'} w(Q), and the dyadic Carleson embedding theorem for the measure w gives <= C tau^{p'} int f^{p'} w = C tau^{p'} int h^{p'} sigma.
So ||M|| <= C_2 tau. Here ||M|| < infinity, as w is in A_p. We show
 (10.1) int_Q (M^D(w 1_Q))^{p'} sigma <= [C(C_0) N^{2p'} + (2/C_0)^{p'} C ||M||^{p'}] w(Q) for every C_0 >= 1, the last C independent of C_0.
With C_0 large this gives tau <= C N^2 + tau/2, hence the proposition.
*Principal cubes.* Let F be the stopping family in D from Q: the children of F in F are the maximal dyadic F' in F with <w>_{F'} > 2 <w>_F. It is 2-Carleson. Let H_F = F minus its children. For a.e. x in Q: M^D(w 1_Q)(x) <= 2 <w>_F for the F with x in H_F. The sets H_F are disjoint. Write l = l(F). Let m_0, eps = 1/32, eta be constants, chosen in the order C_0, m_0, eta, and F^ = 2^{m_0} F. Split H_F = H^1 u H^2 u H^3:
 H^1: M(w 1_Q)(x) > C_0 <w>_F.
 H^2: x not in H^1 and w({y in Q n F^ : |y_1 - x_1| >= eps l}) >= eta w(F).
 H^3: the other points.
(1) *H^1.* sum_F <w>_F^{p'} sigma(H^1_F) <= C_0^{-p'} int_Q M(w 1_Q)^{p'} sigma <= C_0^{-p'} ||M||^{p'} w(Q), because int_Q w^{p'} sigma = w(Q).
(2) *H^2.* Let G(F) be the cubes G in D, G subset Q, with side 2^{-r} l <= eps l/2 that meet F^. For x in H^2_F some G in G(F) has w(G) >= c w(F), |y_1-x_1| >= eps l/2 with constant sign on G, and |y-x| <= C l; so |R_1(w 1_G)(x)| >= c <w>_F (c depends on C_0, m_0, eta). By (I2)
 sum_F <w>_F^{p'} sigma(H^2_F) <= C int (sum_F sum_{G in G(F)} |R_1(w 1_G)|^2)^{p'/2} sigma <= C N^{p'} int_Q (sum_F sum_{G in G(F)} 1_G)^{p'/2} w.
The inner sum is at most the sum of 1_{F~} over the cubes F~ in D, F~ subset Q, l(F~) = l, that meet F^. These F~ form a C(m_0)-Carleson family, and each comes from at most C(m_0) cubes F. By Lemma 10.1 the right side is <= C N^{p'} N^{p'} w(Q).
(3) *H^3, geometry.* Fix x^F in H^3_F, a = x^F_1. If x in H^3_F had |x_1 - a| >= 2 eps l, then every y in F would satisfy |y_1-x_1| >= eps l or |y_1-a| >= eps l, so w(F) < 2 eta w(F), impossible for eta <= 1/2. So H^3_F lies in the slab |x_1-a| < 2 eps l, and all of w 1_{Q n F^} except a mass < eta w(F) lies in Y = {y in Q n F^ : |y_1-a| < eps l}. Let F = F_1 x F', Z^+- = {z : +-(z_1-a) in [l/8, l/4], z' in F'}; |Z^+-| = |F|/8. For z in Z^+, R_1(w 1_Y)(z) >= c_1 <w>_F, for z in Z^-, R_1(w 1_Y)(z) <= -c_1 <w>_F, with c_1 = c_1(n) (use only Y n F for the size; the sign is constant on Y). For g >= 0 also |R_1(g sigma 1_{H^3_F})| >= c_1 <g sigma 1_{H^3_F}>_F on Z^+ u Z^-.
 *Far part.* As M(w 1_Q)(x^F) <= C_0 <w>_F, for z in Z^+-: |R_1(w 1_{Q minus F^})(z) - A_F| <= C sum_{i>=m_0-C} 2^{-i} C_0 <w>_F <= (c_1/8) <w>_F, A_F = R_1(w 1_{Q minus F^})(x^F), if m_0 is large.
 *Middle part.* By the weak type (1,1), |R_1(w 1_{(Q n F^) minus Y})| <= (c_1/8) <w>_F outside a set U_F with |U_F| <= C eta |F| <= |F|/16, if eta is small.
 *One side is free of cancellation.* If A_F >= 0 let Z_F = Z^+ minus U_F, otherwise Z_F = Z^- minus U_F. Then |R_1(w 1_Q)| >= (c_1/2) <w>_F on Z_F, |Z_F| >= |F|/16, Z_F subset 2F.
(4) *H^3, sum.* There are disjoint Z''_F subset Z_F with |Z''_F| >= c|F| (F in a finite subfamily): by the max-flow min-cut theorem this follows from sum_{F in A} |F| <= 2 |union_A F| <= C |union_A Z_F| for all subfamilies A; the last step holds since M(1_{union Z_F}) >= c on every F in A. Let g >= 0, int g^p sigma = 1. Then
 sum_F <w>_F int_{H^3_F} g sigma = sum_F |F| <w>_F <g sigma 1_{H^3_F}>_F <= C sum_F int_{Z''_F} |R_1(w 1_Q)| |R_1(g sigma 1_{H^3_F})| dz
 <= C int |R_1(w 1_Q)| (sum_F |R_1(g sigma 1_{H^3_F})|^2)^{1/2} dz <= C ||R_1(w 1_Q)||_{L^{p'}(sigma)} || (sum_F |R_1(g sigma 1_{H^3_F})|^2)^{1/2} ||_{L^p(w)}
 <= C N w(Q)^{1/p'} N ||g sigma||_{L^p(w)} = C N^2 w(Q)^{1/p'},
by (I2) and since the sets H^3_F are disjoint. So sum_F <w>_F^{p'} sigma(H^3_F) <= C N^{2p'} w(Q). With (1), (2) this is (10.1). QED

**10.3. Proof of Statement 5.** Let S in D be Lambda-Carleson, Q in D. Take the stopping family, pi(P), i(P) and b_P = e^{eps i(P)} as in Proposition 5 (from Q, with cubes of S), and L = C_1 log(e+N). For a.e. x in Q let F_0, ..., F_m be the stopping cubes that contain x; <w>_{F_k} <= 2^{-(m-k)} <w>_{F_m} and <w>_{F_m} <= M(w 1_Q)(x). For fixed k the P with pi(P) = F_k, x in P, have different i(P). Those with i(P) <= L + (m-k) contribute at most (L+m-k) 2^{1-(m-k)} <w>_{F_m}; for the others use Cauchy-Schwarz with b_P. Summation over k gives
 sum_{P in S, x in P subset Q} <w>_P <= C L M(w 1_Q)(x) + C (sum_{i(P)>L, x in P} b_P^2 <w>_P^2)^{1/2} =: I + II.
*I.* By Proposition 10.2, ||I||_{L^{p'}(Q, sigma)} <= C L N^2 w(Q)^{1/p'}.
*II.* T_2 = R_1^2 + (1/n) Id has the multiplier 1/n - xi_1^2/|xi|^2, so it is p.v. K_2* with Omega_2(u) = c (n u_1^2 - 1), c != 0, and ||T_2||_{L^p(w)} <= N^2 + 1/n <= C N^2. The pair (R_1, T_2) satisfies (E). By Lemma 3 for this pair and (I2)
 int_Q II^{p'} sigma <= C N^{2p'} int_Q (sum_{i(P)>L} b_P^2 1_P)^{p'/2} w.
It remains to show ||sum_{i(P)>L} b_P^2 1_P||_{L^s(Q, w)} <= C w(Q)^{1/s} for s >= 1 (for s < 1 use s = 1 and Jensen). Let h_i = sum_{i(P)=i} 1_P. For each stopping cube F the P with pi(P) = F, i(P) = i are disjoint, have w(P) <= 2 <w>_F |P| and total measure <= C e^{-ci} |F|. So h_i <= sum_F 1_F, and by Lemma 10.1 ||h_i||_{L^1(w)} <= C e^{-ci} sum_F w(F) <= C e^{-ci} N^2 w(Q), ||h_i||_{L^{2s}(w)} <= C N^2 w(Q)^{1/(2s)}. Hoelder: ||h_i||_{L^s(w)} <= C e^{-c'i} N^2 w(Q)^{1/s}. With eps small, sum_{i>L} e^{2 eps i} ||h_i||_s <= C e^{-c''L} N^2 w(Q)^{1/s} <= C w(Q)^{1/s}, if C_1 is large. QED
So t, t* <= C N^2 log(e+N) and Statement 5 follows from (I1). In this proof only the term I needs the logarithm. By-product: ||M||_{L^p(w)} <= C ||R_1||_{L^p(w)}^2 for all p and w, without a logarithm.

**10.4. Addition: Statement 5 holds without the logarithm.** ||A_S||_{L^p(w)} <= C N^2, N = ||R_1||_{L^p(w)}, n >= 2, 1 < p < infinity. (10.3 does not use this. By 2(a) this is sharp.)
*Imported:* for a sparse family S and A_{S,j} f = sum_{P in S} <f>_{2^j P} 1_P, sup_S ||A_{S,j}||_X <= c(n) j sup_S ||A_S||_X on Banach function spaces X (A. Lerner, arXiv:1202.2824, (3.2); opened). Lambda-Carleson families are finite unions of sparse ones (arXiv:1508.05639, Lemma 6.6; opened). Let Nmax be the supremum of ||A_S||_{L^p(w)} over all Lambda-Carleson families; Nmax < infinity, as w is in A_p.

**Lemma 10.5.** For ω >= 0 on R^{n-1} let a_ω(s, z') = int s (s^2+|z'-y'|^2)^{-(n+1)/2} dω(y'). Let U' = [0,1]^{n-1}, Z = [1/8, 1] x U'. For every C_1 there is tau > 0 such that |{z in Z : |a_ω(z) + B| < tau}| <= |Z|/10 for all real B and all ω with ω(U') >= 1/2, ω(B'(0,r)) <= C_1 r^{n+1/2} (r >= 1).
*Proof.* Otherwise there are ω_i, B_i and tau_i -> 0. The a_{ω_i} are uniformly bounded on Z (the tails are <= C R^{-1/2}), so the B_i are bounded. Pass to a vague limit ω, B_i -> B. ω satisfies the same conditions and a_{ω_i} -> a_ω uniformly on Z. So a_ω + B vanishes on a set of measure >= |Z|/10; it is real analytic for s > 0, so a_ω = -B for s > 0. But s a_ω(s, .) -> c ω vaguely as s -> 0, c > 0, because s^2 (s^2+|y'|^2)^{-(n+1)/2} is c times an approximate identity on R^{n-1}. So ω = 0, a contradiction.

*Proof of 10.4.* By (I1) and duality it is enough to show, for S in D, Q in D, g >= 0 on Q with int g^p sigma = 1, and every C_0 >= 1,
 (10.2) sum_{P in S, P subset Q} T_P <= [C(C_0) N^2 + (C/C_0) Nmax] w(Q)^{1/p'}, T_P = |P| <w>_P <g sigma>_P, the last C independent of C_0.
Then Nmax <= C(C_0) N^2 + (C/C_0) Nmax, and a large C_0 gives Nmax <= C N^2. Write f_1 = w 1_Q, f_2 = g sigma. Then ||f_1||_{L^{p'}(sigma)} = w(Q)^{1/p'}, ||f_2||_{L^p(w)} = 1.
(1) *Larger averages around P.* For the P with sum_{j>=1} 2^{-j/2} <f_i>_{2^j P} > C_0 <f_i>_P for i = 1 or i = 2 the sum of T_P is at most (1/C_0) sum_j 2^{-j/2} int [(A_{S,j} f_1) f_2 + f_1 (A_{S,j} f_2)] <= (C/C_0) Nmax w(Q)^{1/p'}. From now on both sums are <= C_0 <f_i>_P. So <f_i>_{2^j P} <= C_0 2^{j/2} <f_i>_P.
Constants are chosen in the order C_0, tau (Lemma 10.5 with C_1 = C C_0), m_0, eps, then eta, eta_1. For P let P* be a cube with 2^{m_0} P subset P* subset 2^{m_0+4} P from one of finitely many lattices D_i. Then f_1(P*) <= C f_1(P), f_2(P*) <= C f_2(P) (integrals), C = C(C_0, m_0). l = l(P). Call x in P* n Q good for P if int_{P*, |y_1-x_1| >= eps l} f_1 >= eta f_1(P*), otherwise bad.
(2) *The good sum:* V = sum_P <f_1>_{P*} 1_{good(P)} satisfies ||V||_{L^{p'}(Q, sigma)} <= C N^2 w(Q)^{1/p'}. *Proof.* Fix the lattice D_i. The cubes P* form a Carleson family (Lebesgue), and for Q* in D_i, sum_{P* subset Q*} f_1(P*) <= C sum_{P in S, P subset Q n Q*} w(P) <= C N^2 f_1(Q*), by Lemma 10.1 for the maximal P. So with the measure f_1 dx in place of w, the stopping family of the cubes P*, i(P*) and b are defined as in 10.3 and h_i = sum_{i(P*)=i} 1_{P*} satisfies ||h_i||_{L^s(f_1)} <= C e^{-c'i} N^2 w(Q)^{1/s}, s >= 1. As in 10.3, but with L = 1, V <= C M(w 1_Q) + C (sum_P b^2 <f_1>_{P*}^2 1_{good(P)})^{1/2}. The first term is bounded by Proposition 10.2. If x is good for P, some small cube G in P* has f_1(G) >= c f_1(P*) and |R_1(f_1 1_G)(x)| >= c <f_1>_{P*}. So by (I2) the second term is at most C N (int (sum b^2 1_{P*})^{p'/2} f_1 dx)^{1/p'} <= C N N w(Q)^{1/p'}.
(3) *P with f_2(good(P)) >= eta_1 f_2(P).* Then T_P <= C <f_1>_{P*} int_{good(P)} f_2, so the sum of these T_P is <= C int V f_2 <= C N^2 w(Q)^{1/p'}.
(4) *The other P.* There is a bad point; let a be its first coordinate. As in 10.2 (3) all bad points satisfy |x_1-a| < 2 eps l. So f_1 on P* lies in Y = {|y_1-a| < 2 eps l} up to the mass eta f_1(P*), and f_2 on P* lies in Y up to the mass eta_1 f_2(P). Let Z_P = {z : z_1-a in [l/8, l], z' in P'} (P = P_1 x P'), a subset of 3P. For i = 1, 2 and z in Z_P
 R_1 f_i(z) = [field of f_i 1_{P* n Y}] + [field of f_i 1_{P* minus Y}] + [field of f_i 1_{outside P*}].
The first bracket is c_n <f_i>_P a_ω((z_1-a)/l, z'/l) up to C eps C_0 <f_i>_P, where ω is the projection of f_i 1_{P* n Y}/f_i(P) to the hyperplane, in the units l; ω satisfies the conditions of Lemma 10.5 by (1). The second is <= c tau <f_i>_P outside a set of measure <= (C/tau)(eta + eta_1)|P|, by the weak type (1,1). The third is a constant up to C sum_{j>=m_0} 2^{-j} <f_i>_{2^j P} <= C 2^{-m_0/2} C_0 <f_i>_P. So by Lemma 10.5, for i = 1 and i = 2 at the same time, |R_1 f_i| >= c tau <f_i>_P on a subset of Z_P of measure >= |Z_P|/2. As in 10.2 (4) we choose in these sets disjoint Z''_P with |Z''_P| >= c|P|. Then
 sum T_P <= C tau^{-2} sum_P int_{Z''_P} |R_1 f_1| |R_1 f_2| <= C tau^{-2} ||R_1 f_1||_{L^{p'}(sigma)} ||R_1 f_2||_{L^p(w)} <= C tau^{-2} N^2 w(Q)^{1/p'}.
(1), (3), (4) give (10.2). QED
*Where the logarithm disappears:* in (4) both fields are those of the whole functions f_1, f_2, not of pieces that depend on P, so a long chain of cubes P with the same averages costs nothing.

## 11. The hints

* Opened: `blind_hints_A.md` (md5 1de42f170e6cc478e414d272cda8eba6), 08:17 PT, for 2(b), 4(b), 4(c), 5. Used: item 8 (for 2(b)), item 9 (for 4(b), 4(c)), item 10 (for 5: the last sentence in 10.2, the first one in 10.4). I found no false hint.
* *Item 8 leaves out one step.* It puts the mass of u near the zero of H gamma. But the dual mass in the gaps below an interval I is comparable with gamma(I) (each of the nu generations carries the part 1/nu), and its field at that point has to vanish up to C 8^k/nu as well: a field of size c 8^k there would give the power 3/2 again. I avoid the question: z_I is the zero of the field of all dual mass in E_{k+1}, chosen from the last generation upwards. (In the test of Section 12 the two choices give the same norms, so the zero of H gamma seems to be good too; I did not write out a proof.) For n >= 2 the Fourier transform orthogonal to e_1 is not needed: by (8.4) all T_j have the same zeros, and random lattices in x' do the rest.
* *Item 9 gives more than Statement 4 says.* With the cut-off proportional to |x| (w homogeneous of degree 0) no logarithm is lost.
* *Item 10.* For Statement 5 the absorption is done with the maximal operator instead of the bound for sum <f>_{2^m R} 1_R (Proposition 10.2); this also removes the points around which w is concentrated in small balls. The addition 10.4 uses the bound for sum <f>_{2^m R} 1_R as the hint says.

## 12. Numerical checks (`code_blind_A/`; no part of the proofs)

* `check_4b.py` (n = 2, R_1, the weight of Section 9, frequency 0 of the Mellin transform): delta^{1/2} times the norm is 0.890, 0.972, 1.003, 1.006 for delta = 2^{-2}, 2^{-4}, 2^{-8}, 2^{-12}, and (<w><1/w>)^{1/2} divided by the square of the norm tends to 0.626. Other frequencies (tested for delta = 2^{-4}) give smaller norms. So there is no sign of a logarithm.
* `check_2b_main_term.py` (n = 1, q = 2, the operator of Section 8.5): norm/nu is 5.9, 6.1, 5.8, 5.7 for nu = 2, 4, 8, 10. With z_I displaced by |I|/10 it grows: 9.3, 11.5, 13.6, 14.4.
* `check_2b.py` (n = 1, q = 2, Galerkin norms of the whole operators, nu <= 6; kernel 1/(x-y)): ||H||/nu = 10.5, 11.5, 12.0, 12.3, 12.5 and ||A_S||/nu^{3/2} = 1.32, 1.35, 1.35, 1.34, 1.33 for nu = 2, ..., 6. These nu are too small to separate the powers 1 and 3/2 for ||H||.

## 13. Literature (searched on 22 December 2026, 08:42 PT, after the proofs)

Four short searches; no result came from a copy of this project. Sections 8, 9, 10.1-10.3 were written before the search; the addition 10.4 was found after it (08:48 PT), when I already knew the claim of the paper named next, but it does not use that paper. *Closest result found:* Z. Nieraeth, The Muckenhoupt condition, arXiv:2405.20907, Theorem A: sup_S ||A_S||_X <= C ||T||_X^2 for every non-degenerate linear operator T (every single Riesz transform is named as an example) on an order-continuous Banach function space X with the Fatou property. For X = L^p(w) this is the power 2 of 1(b), and for R_1 it would be Statement 5 without the logarithm. Its proof goes through p = 2 and uses that (sup_Q <w>_Q <w^{-1}>_Q)^{1/2} <= C ||T||_{L^2(w)}. This holds under (E) (Corollary 4), so for such T the argument gives 1(b). But Proposition 3.4 of that paper gives only the square of the norm on the right side, and by 4(b) (Section 9) the inequality with the first power is false for one Riesz transform, n >= 2. So I do not count the bound C N^2 for R_1 as proved there. The bound itself is true for X = L^p(w) by 10.4. I found nothing on the powers lambda_p and 3/2, on 2(a), 2(b), or on 4(b). This is no proof that they are new.
