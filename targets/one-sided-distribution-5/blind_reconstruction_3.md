Curated by Paata Ivanisvili

# N130, third text: blind reconstruction (Theorems J, K, L, Corollary M)

Sources used: EX/blind_inputs/n130_C3_blind_statements.md (md5 9bb48ec6e532fc239700a5fec3205eaf) and my own reports EX/n130_5_blind_reconstruction.md (cited [BR1]) and EX/n130_5b_blind_reconstruction.md (cited [BR2]); the tools (T1), (C) as stated in the file.
Started 10:38, finished 10:45 Pacific time, 30 December 2026.

## Verdict table

| Claim | Verdict | Level |
|---|---|---|
| Theorem J | **PROVED** (sections 1-5, no project tool; norms <= e^{-0.44M}; a stronger form J+ is proved, see sections 1, 9) | 1 |
| Theorem K | **PROVED** (section 6; from J and the allowed (T1) as a black box) | 1 |
| Theorem L | **PROVED** (section 7; from J and the allowed (C) as a black box; c_L = (4C_1)^{-2}) | 1 |
| Corollary M | **PROVED** (section 8; from L; c(K) = min(1, (c_L/2)^{1/2}/K)) | 1 |

No hint was asked or received.

## Plan for Theorem J

1. S = |V f|^2 (Gaussian window), as in [BR1]. New: the gaps of E at distance r are of size M^3/r, so they shrink; no fixed lambda works. At the scale X_j = 2^j X_0 I average S with a kernel k_j whose Fourier transform lives in
   |y| <= const M^3/X_j and equals 1 near 0: Psi_j = (S restricted to a cross Z_j around the scale X_j) * (k_j tensor k_j). At this scale the two points t, t+y in E must have |y| < delta M/|t|; so Psi_j is close to a polynomial of degree theta M in each variable,
   on x in [-2X_j,-X_j], |xi| <= A X_j and conversely. This gives polynomials P_j(x,xi).
2. Neighbouring scales use different kernels. But k_j * k_{j+1} = k_{j+1} (the transform of k_j is 1 on the support of that of k_{j+1}), and a polynomial is not changed by k_{j+1} (all moments of order >= 1 vanish). So Psi_{j+1} = Psi_j * (k_{j+1} tensor k_{j+1}) up to tails,
   and P_j, P_{j+1} can be compared on the rectangle [-2X_{j+1},-X_{j+1}] x [-2X_j,-X_j].
3. Telescoping and the Liouville argument of [BR1]: the P_j are small, so S is small (positive kernel at the end), and F = (1-alpha(D/R))(1-alpha(x/R))f works as in [BR1].

(Details below.)

## 1. The statement that is proved; constants; kernels

**Hypothesis NL+(M,R).** 1. of NL; R >= C_5 M; 2+. if x,y in E and x <= -R/2, then |x-y| < delta M/|x| or |x-y| > C_4 M/|x|; 3+. the same for Sigma. (Hypothesis 4 is not needed, M^3 is replaced by C_4 M, M^2 by C_5 M; C_4, C_5 absolute.)
For M >= M_0, NL(M,R) implies NL+(M,R). **Theorem J+.** *NL+(M,R), M >= M_0, imply the conclusions of Theorem J for F := (1-alpha(D/R))[(1-alpha(./R))f], even with e^{-0.44M}.*

**Constants, in this order.** alpha: a fixed smooth function, 0 <= alpha <= 1, alpha = 1 on (-inf,-2], = 0 on [-1,inf), Gevrey class 2; C_a, c_a, C_2 as in [BR1, section 0]. A = 8, Lam = 4A+6 = 38, theta = 1/300, eta = 1/20.
delta = theta e^{-1/theta}/(4 pi e A) (larger than the delta of the text, so the text's hypothesis is contained). C_4 = 2*10^4, C_5 = max(100, 8/c_a). M_0 last. N := floor(theta M), n := ceil(M), V_0 := C_4M/160 (>= 100n for M >= M_0).

**Kernels.** s(v) := sin(pi v)/(pi v), k(x) := (3/4)s(3x/4) s(x/4n)^n. k^ is the convolution of 1_{[-3/8,3/8]} with a probability density supported in [-1/8,1/8] (n-fold convolution of densities on [-1/8n,1/8n]). So
(k1) k^ = 1 on [-1/4,1/4], k^ = 0 outside [-1/2,1/2].
(k2) |k(x)| <= min(3/4, 1/(pi|x|)) min(1,(4n/(pi|x|))^n), so L_k := ||k||_1 <= 2+log(4n).
(k3) For 1 <= B <= 22: int_{|v|>=V_0} (B(1+|v|/V_0))^N |k(v)|dv <= (2B)^N (2/pi)(4n/(pi V_0))^n int_{V_0}^inf (v/V_0)^{N-n}dv/v <= 44^N (4/(100 pi))^n <= e^{-3.5M}   (44^N <= e^{0.02M}, 4/(100 pi) < e^{-4}, N <= n/2).
(k4) int v^q k(v)dv = 0 for 1 <= q <= N (q < n: v^q k in L^1, and k^ is constant near 0).
Positive kernel: kap(x) := (1/2)k_+(x/2), k_+ the kernel of [BR1, 7.1]: kap >= 0, int kap = 1, kap^ = 0 outside [-1/4,1/4], int_{|v|>=V_0} kap <= 12e^{-2.28M} (V_0 >= 4n).

**Scales.** X_0 := 3R/5, X_j := 2^jX_0 (j >= 0), I_j := [-2X_j,-X_j], I_j^{(q)} := [-2X_j-q eta X_j, -X_j+q eta X_j] (q = 1,2,3); lambda_j := C_4M/(4X_j); k_j(x) := lambda_j k(lambda_j x), kap_j(x) := lambda_j kap(lambda_j x).
As k_j^ = 1 on [-lambda_j/4,lambda_j/4], which contains the supports of k_{j+1}^ (lambda_{j+1} = lambda_j/2) and of kap_j^:
  (1.1) k_j * k_{j+1} = k_{j+1},  k_j * kap_j = kap_j.
As eta X_j lambda_j = 2V_0, eta X_j lambda_{j+1} = V_0:
  (1.2) int_{|x|>=eta X_j}|k_j|, int_{|x|>=eta X_j}|k_{j+1}| <= e^{-3.5M},  int_{|x|>=eta X_j/2} kap_j <= 12e^{-2.28M}.

**The averaged densities.** S := |Vf|^2 (V as in [BR1, Lemma 2]; int int S = ||f||^2 <= 1). Z_j := {(z,zeta): z in I_j^{(3)} or zeta in I_j^{(3)}}. Since I_j^{(3)} = [-2.15X_j,-0.85X_j] and 2.15/0.85 < 4, a point lies in at most four of the crosses Z_j. Put
  S_j := S 1_{Z_j},  sigma_j := ||S_j||_{L^1(R^2)},  Psi_j := S_j * (k_j tensor k_j);   so  sum_j sigma_j <= 4,  ||Psi_j||_1 <= L_k^2 sigma_j.
(The crosses are introduced only to make all errors summable over j; without them the number of scales, i.e. hypothesis 4, would enter.)
Symmetry: with f* = conj(f^), S[f*](xi,x) = S[f](x,xi) and Z_j is symmetric, so Psi_j[f*](xi,x) = Psi_j[f](x,xi); NL+ for (f,E,Sigma) is NL+ for (f*,Sigma,E).

## 2. Polynomials at the scale X_j

**Proposition 2.1.** Assume NL+(M,R), M >= M_0. For every j >= 0 there are measurable p_j on I_j^{(1)} x R, p_j(x,.) a polynomial of degree <= N, and q_j on R x I_j^{(1)}, q_j(.,xi) a polynomial of degree <= N, such that with
  e_j := int_{x in I_j^{(1)}} int_{|xi|<=AX_j} |Psi_j-p_j| d xi dx + int_{xi in I_j^{(1)}} int_{|x|<=AX_j} |Psi_j-q_j| dx d xi   one has   sum_{j>=0} e_j <= eps_0 := 48 L_k^2 e^{-M}.
Proof. By the symmetry it is enough to construct p_j with half of the bound.
*Exact localisation.* f_0 := f1_{E cup [-R/2,inf)}, g_1 := g1_{[-M^{1/2},M^{1/2}]}, u_z(t) := f_0(t)g_1(t-z), S°(z,.) := |u_z^|^2. As in [BR1, Prop. 1, Step 1]: ||f-f_0|| <= e^{-M} and ||S-S°||_{L^1(R^2)} <= 4e^{-M}, int int S° <= 1.
*Splitting.* Let x in I_j^{(1)}. If |x'| <= eta X_j, then x-x' in I_j^{(2)}, so (x-x',zeta) in Z_j and S_j = S there for all zeta. Hence Psi_j(x,.) = h_x + r_x with
  h_x := int_{|x'|<=eta X_j} k_j(x') [S°(x-x',.) * k_j] dx',
  int_{I_j^{(1)}} ||r_x||_{L^1(R)}dx <= L_k^2 int int_{Z_j}|S-S°| + L_k e^{-3.5M} sigma_j      (second term: |x'| > eta X_j, (1.2)).
*Spectrum of h_x.* For z = x-x' in I_j^{(2)} = [-2.1X_j,-0.9X_j]: int (S°(z,.)*k_j)(xi) e^{2 pi i y xi}d xi = k_j^(-y) int u_z(t+y)conj(u_z(t))dt. It is 0 for |y| > lambda_j/2. Let |y| <= lambda_j/2 and u_z(t+y)conj(u_z(t)) != 0. Then t, t+y lie in [z-M^{1/2},z+M^{1/2}],
which is contained in [-2.15X_j,-0.85X_j] (M^{1/2} <= 0.05X_0), hence in (-inf,-R/2] (0.85X_0 = 0.51R); so t,t+y in E. Since |y| <= C_4M/(8X_j) < C_4M/|t|, condition 2+ gives |y| < delta M/|t| <= delta M/(0.85X_j) <= 2 delta M/X_j =: b_j.
So h_x^ = 0 outside [-b_j,b_j]; h_x is continuous and in L^1(R), int_{I_j^{(1)}}||h_x||_1dx <= L_k^2 int int_{Z_j}S°.
*Taylor.* p_j(x,.) := Taylor polynomial of degree N of h_x at 0. By [BR1, Lemma 3(c)] with L = AX_j, 2 pi b_jL = 4 pi A delta M:
  int_{|xi|<=AX_j}|h_x-p_j(x,.)| <= (4 pi A delta M)^{N+1}/(N+1)! ||h_x||_1 <= (4 pi e A delta/theta)^{N+1}||h_x||_1 = e^{-(N+1)/theta}||h_x||_1 <= e^{-M}||h_x||_1.
*Sum.* The first part of e_j is <= L_k^2 int int_{Z_j}|S-S°| + L_ke^{-3.5M}sigma_j + L_k^2e^{-M} int int_{Z_j}S°. Every point lies in at most four Z_j: the sum over j is <= 4L_k^2(4e^{-M}+e^{-3.5M}+e^{-M}) <= 24L_k^2e^{-M}. QED

**Two-variable polynomials.** Q_j := I_j^{(1)} x I_j^{(1)}; P_j := Pi^x Pi^xi (Psi_j restricted to Q_j), Pi = the projection of L^1(I_j^{(1)}) onto polynomials of degree <= N in [BR1, Lemma 3(a)]. Exactly as in [BR1, Prop. 2, (i),(ii)]
(I_j is contained in I_j^{(1)}; so growth from I_j, [BR1, Lemma 3(b)], may be used), with Gam := 11A(N+1)^6 Lam^N:
  (2.1) ||Psi_j-P_j||_{L^1(Q_j)} <= 4(N+1)^4 e_j,
  (2.2) int_{x in I_j^{(1)}} int_{|xi|<=AX_j}|Psi_j-P_j| <= Gam e_j,   int_{xi in I_j^{(1)}} int_{|x|<=AX_j}|Psi_j-P_j| <= Gam e_j.

## 3. Comparison of neighbouring scales

Let D_j := I_{j+1} x I_j (x in I_{j+1} = [-4X_j,-2X_j], xi in I_j), K_{j+1} := k_{j+1} tensor k_{j+1}, and e'_j := e_j+e^{-2M}sigma_j; so sum_j e'_j <= eps_0+4e^{-2M} <= 2eps_0.

**Proposition 3.1.** ||P_j-P_{j+1}||_{L^1(D_j)} <= 2L_k^2 Gam (e'_j+e'_{j+1}) for all j >= 0 (M >= M_0).
Proof. *P_{j+1}:* D_j is contained in {x in I_{j+1}^{(1)}, |xi| <= AX_{j+1}}; so ||Psi_{j+1}-P_{j+1}||_{L^1(D_j)} <= Gam e_{j+1} by (2.2).
*P_j:* By (k4), P_j * K_{j+1} = P_j (expand P_j(x-x',xi-xi') in powers of x', xi'). By (1.1), S_j * K_{j+1} = Psi_j * K_{j+1}. Hence
  Psi_{j+1}-P_j = (S_{j+1}-S_j)*K_{j+1} + (Psi_j-P_j)*K_{j+1}.                                          (3.1)
Let (x,xi) in D_j; call (x',xi') near if |x'|,|xi'| <= eta X_j, far otherwise.
(a) First term, near: (x-x',xi-xi') in I_{j+1}^{(1)} x I_j^{(1)}, which lies in Z_{j+1} cap Z_j, where S_{j+1} = S_j = S: the contribution is 0. Far: L^1-norm <= (sigma_j+sigma_{j+1}) 2L_ke^{-3.5M} by (1.2).
(b) Second term, near: xi-xi' in I_j^{(1)}, |x-x'| <= 4X_j+eta X_j <= AX_j; by (2.2) the L^1(D_j)-norm is <= L_k^2 Gam e_j. Far, part of Psi_j: <= ||Psi_j||_1 2L_ke^{-3.5M} <= 2L_k^3e^{-3.5M}sigma_j.
(c) Second term, far, part of P_j. Let mu_j := sup_{I_j x I_j}|P_j|. By Chebyshev's inequality in each variable |P_j(z,zeta)| <= mu_j(4|z|/X_j+6)^N(4|zeta|/X_j+6)^N for all real z,zeta (as [BR1, Lemma 3(b)], |s| <= 2|z|/X_j+3).
  For (x,xi) in D_j: 4|x-x'|/X_j+6 <= 22+4|x'|/X_j <= 22(1+|x'|/X_j), the same for xi. With v = lambda_{j+1}x', |x'|/X_j = |v|/(lambda_{j+1}X_j) = eta|v|/V_0 <= |v|/V_0, (k3) gives
  int_{|x'|>=eta X_j}(22(1+|x'|/X_j))^N|k_{j+1}(x')|dx' <= e^{-3.5M},   int_R (22(1+|x'|/X_j))^N|k_{j+1}(x')|dx' <= 44^N L_k+e^{-3.5M} <= 2*44^N L_k.
  By [BR1, Lemma 3(a)] and (2.1), mu_j <= (N+1)^4X_j^{-2}(||Psi_j||_1+4(N+1)^4e_j). As |D_j| = 2X_j^2, the L^1(D_j)-norm of this part is at most
  2X_j^2 mu_j * 2 * 2*44^N L_k e^{-3.5M} <= 8(N+1)^4 44^N L_k e^{-3.5M}(L_k^2 sigma_j+4(N+1)^4e_j) <= e^{-3M}(sigma_j+e_j)   for M >= M_0.
Sum: ||P_j-P_{j+1}||_{L^1(D_j)} <= Gam e_{j+1}+L_k^2Gam e_j+4L_k^3e^{-3.5M}(sigma_j+sigma_{j+1})+e^{-3M}(sigma_j+e_j) <= 2L_k^2Gam(e'_j+e'_{j+1}) for M >= M_0. QED

  (3.2) sup_{|x|<=AX_j, |xi|<=AX_j}|P_j-P_{j+1}| <= Gam' X_j^{-2}(e'_j+e'_{j+1}),  Gam' := L_k^2(N+1)^4Lam^{2N}Gam:
[BR1, Lemma 3(a),(b)] on I_{j+1} (variable x) and on I_j (variable xi), (X_jX_{j+1})^{-1} = X_j^{-2}/2.

## 4. Smallness

*The P_j are small.* sup_{[-AX_J,AX_J]^2}|P_J| <= Lam^{2N}mu_J <= const X_J^{-2} -> 0 as J -> inf (M, N fixed). So |P_i| <= sum_{j>=i}|P_j-P_{j+1}| on [-AX_i,AX_i]^2, and by (3.2)
  sum_i int_{[-AX_i,AX_i]^2}|P_i| <= 4A^2Gam' sum_i sum_{j>=i} 4^{-(j-i)}(e'_j+e'_{j+1}) <= 4A^2Gam'(4/3)2 sum_j e'_j <= 22A^2Gam'eps_0.
With (2.2):  sum_i int_{x in I_i^{(1)}} int_{|xi|<=AX_i}|Psi_i| <= Gam eps_0+22A^2Gam'eps_0 <= 23A^2Gam'eps_0, and the same with x and xi interchanged.                    (4.1)

*From Psi_i to S.* U_i := {x in I_i, |xi| <= (A-1)X_i}, U'_i := {dist(x,I_i) <= eta X_i/2, |xi| <= (A-1/2)X_i}, U^+_i := {x in I_i^{(1)}, |xi| <= AX_i}. By (1.1), S_i*(kap_i tensor kap_i) = Psi_i*(kap_i tensor kap_i). S_i,kap_i >= 0, S_i = S on U_i, and
int_{|x'|<=eta X_i/2}kap_i >= 1-12e^{-2.28M}; so
  (1/2) int int_{U_i}S <= int int_{U'_i} S_i*(kap_i tensor kap_i) = int int_{U'_i} Psi_i*(kap_i tensor kap_i) <= int int_{U^+_i}|Psi_i| + 24e^{-2.28M}L_k^2 sigma_i.
Summing over i (sum sigma_i <= 4) and using (4.1): sum_i int int_{U_i}S <= 50A^2Gam'eps_0; the same for the sets U_i^sym (x and xi interchanged).

**Proposition 4.1.** Let Omega := {x <= -X_0, xi <= (A-1)X_0} cup {xi <= -X_0, x <= (A-1)X_0}. Then int int_Omega |Vf|^2 <= e^{-0.9M}.
Proof. Omega is covered by the U_i and U_i^sym: let x <= -X_0, xi <= (A-1)X_0, x in I_i. If |xi| <= (A-1)X_i, then (x,xi) in U_i. Otherwise xi < 0 and |xi| > (A-1)X_i >= X_i; so xi in I_{i'}, i' >= i, |x| <= 2X_i <= (A-1)X_{i'}, (x,xi) in U_{i'}^sym. The other half is symmetric. So
  int int_Omega S <= 100A^2Gam'eps_0 = 100A^2 * 11A(N+1)^{10}Lam^{3N}L_k^2 * 48L_k^2e^{-M} = 52800 A^3L_k^4(N+1)^{10}Lam^{3N}e^{-M} <= e^{-0.9M},
because Lam^{3N} <= e^{0.0365M} (log 38 < 3.64, N <= M/300) and L_k <= 2+log(4n). QED

## 5. Proof of Theorem J+ (hence of Theorem J)

(5.1) || 1_{R_-}(D)[alpha(./R)f] || <= 2e^{-0.45M},  || 1_{R_-}(x) alpha(D/R)f || <= 2e^{-0.45M}.
Proof. f = V*Vf = f_1+h_1+h_2 with the parts of Vf on {x <= -X_0, xi <= R/2} (contained in Omega, since (A-1)X_0 = 4.2R), on {x > -X_0}, on {x <= -X_0, xi > R/2}. ||f_1|| <= e^{-0.45M} (Prop. 4.1).
alpha(./R) lives on (-inf,-R], at distance 0.4R from (-X_0,inf): ||alpha(./R)h_1|| <= e^{-pi(0.4R)^2} ([BR1, Lemma 2(b)]). h_2 = h'+h'', (h'')^ = 1_{(-inf,R/4)}h_2^: ||h''|| <= e^{-pi R^2/16}, and [BR1, Lemma 1(c)]:
||1_{R_-}(D)[alpha(./R)h']|| <= C_2e^{-c_aR/4} <= C_2e^{-2M} (R >= C_5M >= 8M/c_a). The sum is <= 2e^{-0.45M} for M >= M_0. The second inequality is the first one for f*.

F := (1-alpha(D/R))[(1-alpha_R)f], alpha_R := alpha(./R). As in [BR1, section 5]:
* ||F|| <= 1; f-F = alpha_Rf+alpha(D/R)f-alpha(D/R)alpha_Rf and alpha = 0 on [-1,inf) give ||f-F|| <= 2||f1_{(-inf,-R)}||+||f^1_{(-inf,-R)}||.
* F^ = (1-alpha(xi/R))(f^-(alpha_Rf)^) is 0 for xi <= -2R and <= |f^|+|(alpha_Rf)^| on (-2R,0)\Sigma: ||F^1_{R_-\Sigma_0}|| <= e^{-M}+2e^{-0.45M}.
* F = (1-alpha_R)f-alpha(D/R)f+alpha(D/R)alpha_Rf; on R_-\E_0 the first term is 0 for x <= -2R and <= |f| on (-2R,0)\E; alpha(D/R) = alpha(D/R)1_{R_-}(D). So ||F1_{R_-\E_0}|| <= e^{-M}+4e^{-0.45M}.
Both are <= 5e^{-0.45M} <= e^{-0.44M} <= e^{-M/6}. **Theorem J+ and Theorem J are proved.**

## 6. Theorem K

Fix B >= 1. For M large in the sequence let F be as in J, M' = M/6, a = 1+|E_0|, b = B(1+|Sigma_0|), J = 2+log_2(2R) <= 3+kappa log_2M. By J, int_{R_-\E_0}|F|^2, int_{R_-\Sigma_0}|F^|^2 <= e^{-M/3} = e^{-2M'}. E_0 lies in (-2R,0), so only indices i with 2^ia < 2R count: at most
1+log_2(2R) of them (a >= 1), and J is admissible. J log(2+M') <= C_kappa log^2M <= c_0M'; J ab log^2(2+M') <= C_kappa B log^3M M/log^5M <= c_0M' for M large. (T1): w = w_M with int_{-b}^{b}|(wF)^|^2 <= e^{-2c_1M'}, and c_1M'/b >= c_1log^5M/(6B) -> infinity, so w_M -> 1
pointwise. R >= M^2 -> infinity gives ||f-F|| -> 0, so w_MF -> f in L^2 and int_{-B}^{B}|f^|^2 = lim int_{-B}^{B}|(w_MF)^|^2 = 0. B is arbitrary, f = 0. **Theorem K is proved.**

## 7. Theorem L

**Lemma 7.1.** Let ||f|| <= 1, M_k -> inf, m_k >= M_k^{1/2}, S_k,T_k -> -inf, |S_k|,|T_k| <= log^3M_k, g_k in L^2, ||g_k|| <= 2, g_k^ = 0 a.e. on (-inf,S_k), ||g_k1_{(-inf,T_k)}|| <= 2e^{-m_k}, ||f-g_k|| -> 0. Then f = 0.
Proof. This is the second half of the proof of [BR2, Lemma 7.1] (from "So G_k(z) := ..."), where ||g_k|| <= 1. With ||g_k|| <= 2: 2log|G_k(x+iy)| <= omega log(4e^{-2m_k}/(pi y omega))+(1-omega)log(4/(pi y(1-omega))) <= log(8/(pi y))-2 omega m_k, the same bound as there; only
||g_k(.+iy_k)|| <= 2e^{2 pi} changes. QED

**Proof of Theorem L.** c_L := (4C_1)^{-2}. Let f and the sequence be as in L (NL contains ||f|| <= 1), F from J, a = 1+|E_0|, b = 1+|Sigma_0|, ab <= c_L log^2M, M_1 = M/6. Then C_1(1+(ab)^{1/2}) <= C_1+(1/4)log M, so for M large M_1 >= exp(C_1(1+(ab)^{1/2})) and
M' = M_1exp(-C_1(1+(ab)^{1/2})) >= e^{-C_1}M^{3/4}/6 >= M^{1/2}. The integrals of F are <= e^{-2M_1} by J. Use (C) with A_0 = 2000a+log M, B_0 = 2000b+log M: there are T,S with log M <= |T|,|S| <= 2200 c_L log^2M+log M <= log^3M (a,b <= ab) and F = g+h,
g^ = 0 on (-inf,S), ||g|| <= 2, ||g1_{(-inf,T)}|| <= 2e^{-M'}, ||h|| <= ||F1_{(-inf,T)}||+||F^1_{(-inf,S)}|| <= ||f1_{(-inf,T)}||+||f^1_{(-inf,S)}||+2||f-F|| -> 0, because T,S -> -inf and ||f-F|| -> 0 (R >= M^2 -> inf). So ||f-g|| <= ||f-F||+||h|| -> 0,
and Lemma 7.1 with m_k = M' gives f = 0. **Theorem L is proved.**

## 8. Corollary M

c = c(K) := min(1, (c_L/2)^{1/2}/K). Suppose that the conclusion fails for infinitely many M of the sequence. For these M put R := 2exp(M^c); so |x| >= exp(M^c) means |x| >= R/2, and there are no x,y in E and no x,y in Sigma with x <= -R/2, delta M/|x| <= |x-y| <= M^3/|x|: this is 2. and 3. of NL(M,R).
1. is assumed; R >= M^2 for M large; log_2(X/R) <= log_2X <= M^K <= e^{M/50}. So NL(M,R) holds. E_0 lies in (-2R,0), and 2^i < 2R means i < 2+M^c/log 2; hence |E_0| <= K+K sum_{1<=i<2+1.45M^c}1/i <= cK log M+4K, the same for Sigma_0, and
(1+|E_0|)(1+|Sigma_0|) <= (cK log M+4K+1)^2 = c^2K^2log^2M+O_K(log M) <= (c_L/2)log^2M+O_K(log M) <= c_L log^2M for M large. Theorem L (for this infinite subsequence) gives f = 0, a contradiction. **Corollary M is proved.**

## 9. Remarks; what was used, what was not checked

* *Stronger forms given by the proof.* (a) Theorem J+: hypothesis 4 is not needed, M^3/|x| may be replaced by C_4M/|x| and R >= M^2 by R >= C_5M, with absolute C_4, C_5. So E may be anything except that the distances between delta M/|x| and C_4M/|x| are forbidden:
  only a constant factor. (b) Theorems K and L hold with NL+(M,R) in place of NL(M,R) (their proofs use only J and R -> infinity; in K also R <= M^kappa). (c) Corollary M: the points x,y can be found with delta M/|x| <= |x-y| <= C_4M/|x|, and the assumption log_2X <= M^K can be dropped
  (|E_0|, |Sigma_0| are estimated by the blocks up to 2R only).
* *Where the hypotheses enter.* 2+ and 3+: only in "Spectrum of h_x" (Prop. 2.1). Smallness of delta: only in the Taylor step. The size of the gaps (C_4): only in (k3)/(1.2), that is, in the tails of k_j and k_{j+1} at the distance eta X_j. R >= C_5M: M^{1/2} <= 0.05X_0 and the cut-off errors in (5.1).
* *The three points that decide the validity:* (i) k_j*k_{j+1} = k_{j+1} together with P_j*K_{j+1} = P_j, which makes different smoothings at neighbouring scales comparable; (ii) the crosses Z_j: for x in I_j^{(1)} the full line {x-x'} x R of S is kept (needed for the exact spectrum), near D_j
  the functions S_j and S_{j+1} coincide, and the crosses have bounded overlap (summability); (iii) the polynomial growth (|x'|/X_j)^N of P_j is beaten by the decay (4n/(pi|v|))^n of k, because N <= M/300 and n >= M.
* *Black boxes:* (T1) for K, (C) for L and M; not checked. Theorem J uses no tool of the project except my own [BR1, Lemmas 1-3, 7.1 (kernel k_+)], which are proved there.
* *Standard facts:* Chebyshev's growth inequality, Bernstein's inequality in L^1, Young, Jensen, Parseval, log|G| <= Poisson integral for H^2.
* No numerical computation was used. The second reading was my own.
