Curated by Paata Ivanisvili

# N017, part B2: blind reconstruction of S1, S2, S3

Blind reconstructor, Wednesday 30 December 2026, started 09:42 PT. Read: `exchange/blind_inputs/n017_B2_blind_statements.md` (md5 164ba9f744679416e07e34384559f7dc, checked), the rules in `briefs/`, and my own first report `exchange/n017_B_blind_reconstruction.md` (quoted as [R1]). Nothing else of the project on N017 was opened. Theorem A of the statements file is used as a black box. *Finished 09:52 PT; no level 2 request was needed.*

| statement | verdict | level | main idea |
|---|---|---|---|
| S1 | **PROVED** | 1 | the tests give the quadratic A_p condition: far cubes in a cone where Omega is not 0, then the vector valued maximal inequality for the doubling measure; Theorem A |
| S2 | **PROVED** | 1 | [R1], (2.4), and the hypothesis on w give the usual A_2 conditions with tails; Theorem A for p = 2 (of the tests only q = 1 is then needed) |
| S3 | **PROVED** (the claim is true, for every beta > 0) | 1 | a tower of n levels on extremely different scales of t; sum r\|Vf\|^2 >= (n/4) int\|f\|^2, K = 64 . 2^beta |

## 0. Notation and standard facts

For a cube R with centre c and side l and k >= 0 let rho_k = 2^kl and B_k = 2^{k+1}R (centre c, side 2rho_k). For all x
 (0.1)  (l+|x-c|)^{-2n} <= 4^n sum_{k>=0} rho_k^{-2n}1_{B_k}(x).
[If x is in B_0, the left side is <= rho_0^{-2n}. If x is in B_k \ B_{k-1}, k >= 1, then |x-c| >= rho_k/2.] C denotes constants that depend on the allowed parameters only.
**Doubling.** Let w be doubling, w not 0. Then 0 < w(R) < oo for every cube R [w(2^jR) <= D^jw(R), and 2^jR contains a cube of positive measure for large j], and w(Q) <= C(D,n,L)w(P) if P is a cube, P in Q, l(Q) <= Ll(P). Let M_wg(x) = sup_{Q containing x} w(Q)^{-1}int_Q|g|dw. For 1 < s < oo
 (0.2)  ||(sum_i|M_wg_i|^2)^{1/2}||_{L^s(w)} <= C(n,s,D)||(sum_i|g_i|^2)^{1/2}||_{L^s(w)}.
This is the Fefferman-Stein inequality for doubling measures (for example Grafakos, Liu and Yang, Math. Scand. 104 (2009), 296-310); it also follows from the martingale version, which holds for every measure and every dyadic grid, since M_wg is at most C times the sum of the dyadic maximal functions of 3^n grids. We use it for g_i = a_i1_{P_i}, P_i cubes.
**Quadratic tests from norms.** Let T : L^p(sigma) -> L^p(w) be linear with norm B. For independent standard complex Gaussian variables gamma_i the sum of gamma_iz_i is Gaussian with variance sum|z_i|^2; so E|sum gamma_iz_i|^p = c_p(sum|z_i|^2)^{p/2}. Apply T to sum gamma_ia_i1_{R_i} and take expectations:
 (0.3)  ||(sum_i|a_i|^2|T1_{R_i}|^2)^{1/2}||_{L^p(w)} <= B||(sum_i|a_i|^21_{R_i})^{1/2}||_{L^p(sigma)}.

## 1. S1: PROVED

**1.1. "Only if"** is (0.3) for T_{a,b} and for T*_{a,b} : L^{p'}(w) -> L^{p'}(sigma), which has the same norm.

**1.2. Reductions.** k satisfies the estimates of the definitions (it is homogeneous of degree -n in x-y and smooth for x not y). Let the quadratic tests hold with K. By Theorem A it is enough to show the quadratic A_p condition (both parts) with A <= CK, C = C(n,p,Omega,D). *We may assume that w is doubling.* The kernel of T* is bar(k(x,y)) = Omega*((y-x)/|y-x|)|y-x|^{-n} with Omega*(theta) = bar(Omega(-theta)), again of the same kind, and the truncations are symmetric. So, if sigma is doubling, we exchange (T,sigma,w,p) and (T*,w,sigma,p'); the tests and the two parts of the A_p condition are only exchanged.
**1.3. A good cone.** Let Omega(theta_0) be not 0, c_0 = |Omega(theta_0)|/2, omega = bar(Omega(theta_0))/|Omega(theta_0)|. There is delta in (0,1) with Re(omega Omega(theta)) >= c_0 for |theta-theta_0| <= delta, theta in S^{n-1}. If z = s theta_0+e, s > 0, |e| <= delta s/4, then |z/|z|-theta_0| <= 2|e|/s <= delta. Fix M = 4n^{1/2}/delta. So, if x, y satisfy |x-y-M rho theta_0| <= n^{1/2}rho for some rho > 0, then
 (1.1)  Re(omega k(x,y)) >= c_0|x-y|^{-n} >= c_0(2M rho)^{-n},  (M/2)rho <= |x-y| <= 2M rho.
Hence for a finite number of such pairs of cubes there are a, b with k_{a,b} = k on all of them.

**1.4. The condition for (sigma,w,p).** Let R be a cube, c, l, rho_k, B_k as in Section 0, and Q_k the cube with centre c+M rho_k theta_0 and side rho_k. For x in Q_k, y in R: |x-y-M rho_k theta_0| <= n^{1/2}(rho_k+l)/2 <= n^{1/2}rho_k. So by (1.1), for suitable a, b,
 (1.2)  |T_{a,b}1_R(x)| >= Re(omega int_R k(x,y)dsigma(y)) >= c rho_k^{-n}sigma(R) for x in Q_k.
A point x lies in at most 3 of the cubes Q_k, since (M/2)rho_k <= |x-c| <= 2M rho_k there. B_k u Q_k lies in a cube of side C rho_k; so by doubling M_w(1_{Q_k}) >= c on B_k.
Now let R_i, a_i be a finite family, and use the index i for the objects that belong to R_i. By (0.1), restricted to k <= k_0, by (0.2) and (1.2), with a, b suitable for all i and k <= k_0,
 ||(sum_i|a_i|^2sigma(R_i)^2 sum_{k<=k_0}rho_{i,k}^{-2n}1_{B_{i,k}})^{1/2}||_{L^p(w)} <= C||(sum_{i,k<=k_0}|a_isigma(R_i)rho_{i,k}^{-n}|^2(M_w1_{Q_{i,k}})^2)^{1/2}||_{L^p(w)}
  <= C||(sum_{i,k<=k_0}|a_isigma(R_i)rho_{i,k}^{-n}|^21_{Q_{i,k}})^{1/2}||_{L^p(w)} <= C||(sum_i|a_i|^2|T_{a,b}1_{R_i}|^2)^{1/2}||_{L^p(w)} <= CK||(sum_i|a_i|^21_{R_i})^{1/2}||_{L^p(sigma)}.
Let k_0 -> oo. As sigma(R_i \ {x}) <= sigma(R_i), (0.1) gives the first part of the quadratic A_p condition with A = CK. (Only the tests for T and the doubling of w were used.)

**1.5. The condition for (w,sigma,p').** Now the measure of the cubes R_i is the doubling one and the points y are distributed by the arbitrary measure sigma. So we change the cube and not the point. Let R be a cube. Divide B_k into its 2^n half-open halves B_{k,s} of side rho_k, and let P_{k,s} = B_{k,s}+M rho_k theta_0. For x in P_{k,s}, y in B_{k,s}: |x-y-M rho_k theta_0| <= n^{1/2}rho_k. So by (1.1), for suitable a, b,
 (1.3)  |T*_{a,b}1_{P_{k,s}}(y)| = |int_{P_{k,s}} k(x,y)dw(x)| >= c rho_k^{-n}w(P_{k,s}) for y in B_{k,s}.
R u P_{k,s} lies in a cube Q~ of side C rho_k with w(Q~) <= Cw(P_{k,s}) (doubling); so
 (1.4)  w(R)/w(P_{k,s}) <= Cw(R)/w(Q~) <= CM_w1_R(x) for x in P_{k,s}.
For x in P_{k,s} (M/2)rho_k <= |x-c| <= 2M rho_k [|x-c-M rho_k theta_0| <= n^{1/2}rho_k]; so x lies in at most 3 of the sets P_{k,s}.
Let R_i, a_i be a finite family. For y in B_{i,k} there is exactly one s with y in B_{i,k,s}; so by (1.3)
 sum_i|a_i|^2w(R_i)^2 sum_{k<=k_0}rho_{i,k}^{-2n}1_{B_{i,k}}(y) <= C sum_{i,s,k<=k_0}|a_iw(R_i)/w(P_{i,k,s})|^2|T*_{a,b}1_{P_{i,k,s}}(y)|^2.
The quadratic test for T* and the finite family P_{i,k,s}, then (1.4) with the bounded overlap, then (0.2) with s = p' give
 || (left side)^{1/2} ||_{L^{p'}(sigma)} <= CK||(sum_{i,s,k<=k_0}|a_iw(R_i)/w(P_{i,k,s})|^21_{P_{i,k,s}})^{1/2}||_{L^{p'}(w)} <= CK||(sum_i|a_i|^2(M_w1_{R_i})^2)^{1/2}||_{L^{p'}(w)} <= CK||(sum_i|a_i|^21_{R_i})^{1/2}||_{L^{p'}(w)}.
With k_0 -> oo and (0.1) this is the second part of the quadratic A_p condition, A = CK. (Only the tests for T* and the doubling of w were used.)
**1.6. End.** Theorem A gives sup_{a,b}||T_{a,b}|| <= C(A+K) <= C(n,p,Omega,D)K. QED

*Order of the constants:* n, p, Omega, D; theta_0, delta, M; the constants C; then for a given finite family k_0, then a, b; at the end k_0 -> oo. *Extra hypotheses:* none. *Remark.* Smoothness of Omega is used only through Theorem A; for 1.3-1.5 it is enough that Omega is continuous and not 0 at one point. The proof uses one direction theta_0 only; that Omega may vanish elsewhere plays no role, because the doubling measure carries mass in every direction.

## 2. S2: PROVED

**2.1. What is needed.** Let p = 2. Squaring and summing, one sees that the quadratic tests for T, T* are the tests ||T_{a,b}1_R||^2_{L^2(w)} <= K^2sigma(R), ||T*_{a,b}1_R||^2_{L^2(sigma)} <= K^2w(R) (q = 1), and that the quadratic A_2 condition follows from
 (2.1)  sigma(R) int (l(R)+|x-c_R|)^{-2n}dw(x) <= A^2,   (2.2)  w(R) int (l(R)+|y-c_R|)^{-2n}dsigma(y) <= A^2  for all cubes R.
So by Theorem A it is enough to prove (2.1), (2.2) with A = C(n,c_1)K. We may assume w not 0; then c_1 <= 1/4, since |x_i-(c_R)_i| <= l(R)/2 on R (take R with w(R) > 0).
**2.2. The degenerate A_2 condition.** From [R1], (2.4): for k = (x_i-y_i)|x-y|^{-n-1}, that is P = x_i-y_i, N = n+1, r = 2, the tests on 1_Rq, q in span{1,x_i}, for T and T* give
 (2.3)  int_R int |x_i-y_i|^2(l(R)+|x-c_R|)^{-2n-2}dw(x)dsigma(y) <= C(n)K^2 for all cubes R.
[This is the second term of 𝒜_P^2. In [R1] only the constants p_j are used for (2.4); so exactly the functions q = alpha+beta x_i of S2 are needed.]
**2.3. Proof of (2.1).** *For every y in R^n and every cube R, with l = l(R), c = c_R,*
 (2.4)  int |x_i-y_i|^2(l+|x-c|)^{-2n-2}dw(x) >= c(n)c_1 int (l+|x-c|)^{-2n}dw(x).
Let R_k = 2^kR, k >= 0, and k(x) = min{k : x in R_k}. Then
 (2.5)  c(n)(l+|x-c|) <= 2^{k(x)}l <= 4(l+|x-c|)
[|x-c| <= n^{1/2}2^{k(x)}l/2; if k(x) >= 1, then |x-c| >= 2^{k(x)-1}l/2]. By the hypothesis on w, int_{R_k}|x_i-y_i|^2dw(x) >= c_1 4^kl^2w(R_k). Multiply by (2^kl)^{-2n-2} and sum over k. On the left we get int |x_i-y_i|^2 sum_{k>=k(x)}(2^kl)^{-2n-2}dw(x) <= C int |x_i-y_i|^2(l+|x-c|)^{-2n-2}dw(x), on the right c_1 int sum_{k>=k(x)}(2^kl)^{-2n}dw(x) >= c(n)c_1 int (l+|x-c|)^{-2n}dw(x), both by (2.5). This is (2.4).
Integrate (2.4) over y in R with respect to sigma and use (2.3): sigma(R) int (l+|x-c|)^{-2n}dw(x) <= C(n)c_1^{-1}K^2. This is (2.1).
**2.4. Proof of (2.2).** *(i)* By (2.1) sigma(Q)w(Q) <= C(n)c_1^{-1}K^2l(Q)^{2n} for every cube Q. *(ii) Reverse doubling.* Let Q' in Q be cubes with l(Q')^2 <= 2c_1l(Q)^2. With the number c = (c_{Q'})_i the hypothesis gives
 c_1l(Q)^2w(Q) <= int_Q|x_i-c|^2dw <= (l(Q')^2/4)w(Q')+l(Q)^2w(Q \ Q') <= (c_1/2)l(Q)^2w(Q)+l(Q)^2w(Q \ Q').
So w(Q') <= (1-c_1/2)w(Q). Let j be an integer with 4^{-j} <= 2c_1. Then w(R) <= (1-c_1/2)^{[k/j]}w(2^kR) for all k >= 0. *(iii)* By (2.5) (for y), (i), (ii)
 w(R) int (l+|y-c|)^{-2n}dsigma(y) <= C sum_{k>=0}(2^kl)^{-2n}w(R)sigma(R_k) <= C sum_k(1-c_1/2)^{[k/j]}(2^kl)^{-2n}w(R_k)sigma(R_k) <= C(n)c_1^{-1}K^2 . 2j/c_1.
This is (2.2) with A^2 = C(n,c_1)K^2. QED

*Extra hypotheses:* none. *Remarks.* (1) The hypothesis on w holds for every doubling measure, and it implies that w has no point masses and gives no mass to hyperplanes {x_i = const}. (2) It is used for (2.1), (2.2) only. For the tests of T and T* themselves only q = 1 is used; the function q = x_i is needed for (2.3). (3) By [R1], 5.2(b), for general w the tests with q = 1 alone, even together with 𝒜_P < oo, are not sufficient; S2 shows that the reason is the concentration of w near hyperplanes {x_i = c}.

## 3. S3: PROVED (the claim is true; in fact for every beta > 0)

**3.1. Reformulation.** For S in 𝒮 let E_S(t) = 1+sum_{P strictly larger than S}A_P(t-tau_P), an affine function of t; E_top = 1. We always choose kappa_ℓ = -E_{Q(ℓ)}(t_ℓ). As E_{Q(ℓ)} = E_S+sum_{S >= P > Q(ℓ)}A_P(t-tau_P),
 (3.1)  y^S_ℓ = -E_S(t_ℓ) for all S containing Q(ℓ).
X_ℓ(P) is the difference of y_ℓ at P and at the child of P that contains Q(ℓ). So by partial summation, with S' = the parent of S and f_{top'} := 0,
 (3.2)  Vf(ℓ) = sum_{S containing Q(ℓ)}(f_S-f_{S'})y^S_ℓ.
*Idea.* E_S is the "field from outside" on S. If the leaves below a cube have numbers t_ℓ in a very short interval around tau, all fields of the larger cubes are constants there. New coefficients A_P of the size 1/(length of this interval) change the constant c = E(tau) into -c on some subcubes and leave it on others. The change costs little in (b), if it is done along a long chain of nested cubes, and f is chosen such that the products in (3.2) have the same sign on all n levels.

**3.2. Parameters.** beta > 0, b = 2^{beta+1} >= 2, delta = 1/32, W_0 = 1. For l = 1, 2, ... choose an even number m_l >= max(32,W_{l-1}) and put W_l = W_{l-1}m_l^{-1}sum_{i=1}^{m_l}2^{beta i}. Let n >= 1 be the number of levels.

**3.3. Construction.** The cubes are dyadic intervals (in R^N use two of the 2^N children). A *node* of rank l is an interval D with a mass sigma(D), a sign c_D = 1 or -1 and a base point tau_D with E_D(tau_D) = c_D. *Start:* D_0 = [0,1), rank n, sigma(D_0) = 1, c = 1, tau = 0.
*Rank 0:* D is not divided; it carries one leaf ℓ with Q(ℓ) = D, r_ℓ = sigma(D), t_ℓ = tau_D.
*Rank l >= 1:* let m = m_l, P_1 = D, P_{i+1} = the left half of P_i, C_i = the right half of P_i, 1 <= i <= m (the left half of P_m gets no mass and is not used). sigma(C_i) = sigma(D)/m, so sigma(P_i) = sigma(D)(m-i+1)/m. Let e_D be the slope of E_D. Choose lambda_D > 0 so small that
 (L1) lambda_D <= lambda_{D'}/2, where D' is the node from whose chain D comes (if D is not D_0);
 (L2) |slope of E_S|lambda_D <= delta for all S in 𝒮 with S >= D;
 (L3) |A_P|lambda_D <= b^{-m(P)} for all P in 𝒮 strictly larger than D; m(P) is the number m of the node that has P in its chain.
These are finitely many conditions on quantities that are already fixed. Put a_0 = 0,
 a_i = -2c_Db^i/lambda_D-e_D for 1 <= i <= m/2,  a_i = a_{m/2} for i > m/2,  A_{P_i} = a_i-a_{i-1},  tau_{P_i} = tau_D.
C_i becomes a node of rank l-1: for i <= m/2 ("active") c_{C_i} = -c_D, tau_{C_i} = tau_D+lambda_Db^{-i}; for i > m/2 ("passive") c_{C_i} = c_D, tau_{C_i} = tau_D. *This is consistent:*
 (3.3)  E_{P_i}(t) = c_D+(e_D+a_{i-1})(t-tau_D),  E_{C_i}(t) = c_D+(e_D+a_i)(t-tau_D),
so E_{C_i}(tau_{C_i}) = c_D-2c_D = -c_D for active i and c_D for passive i. After n steps all nodes have rank 0. The intervals Q(ℓ) are disjoint, sum_{ℓ in S}r_ℓ = sigma(S), and (c) holds by definition.
*Range of t:* |t_ℓ-tau_D| <= lambda_D for ℓ in D, D of rank >= 1 (t_ℓ = tau_D for rank 0). Induction on the rank: |t_ℓ-tau_D| <= lambda_D/b+lambda_{C_i} <= lambda_D by (L1).

**3.4. Proof of (a).** If S is minimal, |y^S_ℓ| = 1. Otherwise S = P_i in the chain of a node D, and ℓ in C_{i'}, i' >= i. By (L2) for the node C_{i'}, |E_{P_i}(t_ℓ)-E_{P_i}(tau_{C_{i'}})| <= delta. By (3.3) E_{P_i}(tau_{C_{i'}}) is c_D for passive i', c_D(1-2b^{-(i'-i+1)}) for active i' and i >= 2, and c_D+e_Dlambda_Db^{-i'} for active i' and i = 1, where |e_D|lambda_D <= delta by (L2). So
 (3.4)  y^{P_i}_ℓ = -c_D+z with |z| <= 2b^{-(i'-i+1)}+delta if i >= 2 and i' is active, |z| <= 2delta in the other cases;
and |y^S_ℓ| <= 1+2delta <= 2 in all cases, because 0 <= 1-2b^{-j} <= 1 for j >= 1. Hence sum_{ℓ in S}r_ℓ|y^S_ℓ|^2 <= 4sigma(S).

**3.5. Proof of (b).** Only cubes P with A_P not 0 matter: P = P_i, i <= m/2, in the chain of a node D of rank l, m = m_l. We have |A_{P_i}| <= 3b^i/lambda_D [for i >= 2 it is 2(b^i-b^{i-1})/lambda_D; for i = 1 at most 2b/lambda_D+|e_D| <= (2b+delta)/lambda_D]. Let ℓ in C_{i'}, i' >= i. By (L3) for C_{i'} and |t_ℓ-tau_{C_{i'}}| <= lambda_{C_{i'}}
 |X_ℓ(P_i)| <= |A_{P_i}||tau_{C_{i'}}-tau_D|+b^{-m} <= 4b^{-(i'-i)},
for active i' and for passive i' (then the first term is 0, and i'-i <= m). Next, d(ℓ,P_i) = i'-i+1+d(ℓ,C_{i'}), and for every node D' of rank j
 (3.5)  sum_{ℓ in D'}2^{beta d(ℓ,D')}r_ℓ = W_jsigma(D')  [induction: d(ℓ,D') = i'+d(ℓ,C_{i'}) for ℓ in C_{i'}, a part of D'].
Hence, as sum_{j>=0}2^{beta j}b^{-2j} = sum_j 2^{-(beta+2)j} <= 2,
 sum_{ℓ in P_i}2^{beta d(ℓ,P_i)}r_ℓ|X_ℓ(P_i)|^2 <= sum_{i'>=i}2^{beta(i'-i+1)}16b^{-2(i'-i)}W_{l-1}sigma(D)/m_l <= 32 . 2^beta sigma(D) W_{l-1}/m_l <= 64 . 2^beta sigma(P_i),
because W_{l-1} <= m_l and sigma(P_i) >= sigma(D)/2 for i <= m/2. So (a), (b) hold with K = 64 . 2^beta, which does not depend on n.

**3.6. The function f.** For a node D of rank l >= 1 let phi_D = c_Dn^{-1/2}, and let f_l = phi_D on the active C_i, f_l = -phi_D on the passive C_i of D. Let f = f_1+...+f_n. f_l has the mean 0 on every node of rank l and is constant on every node of rank l-1. So the f_l are orthogonal, int|f|^2dsigma = sum_l n^{-1} = 1, and f_{D_0} = 0.
Fix a leaf ℓ. It lies in exactly one node D of every rank l = 1,...,n, and in one of its intervals C_i. In (3.2) the term S = D_0 is 0, and the other S are the intervals P_2,...,P_i, C_i of these n nodes, each once. We show that every node gives a contribution g_D >= n^{-1/2}/2.
*Averages.* On D only f_l changes the averages over the P_j and C_j: f_{C_j}-f_D = phi_D or -phi_D, and f_{P_j}-f_D = -gamma_jphi_D, where gamma_j = (j-1)/(m-j+1) for j <= m/2+1 [P_j contains m/2-j+1 active and m/2 passive intervals] and gamma_j = 1 for j > m/2+1. So 0 <= gamma_j <= 1, and gamma_j-gamma_{j-1} = m/((m-j+1)(m-j+2)) <= 4/m for 2 <= j <= m/2+1, = 0 for larger j.
*The contribution* is g_D = sum_{j=2}^i(f_{P_j}-f_{P_{j-1}})y^{P_j}_ℓ+(f_{C_i}-f_{P_i})y^{C_i}_ℓ. By (3.4) y^{P_j}_ℓ = -c_D+z_j and y^{C_i}_ℓ = -c_{C_i}+z', |z'| <= 2delta [(3.4) with i = 1 for the node C_i, or exactly -c_{C_i} if C_i is minimal]. The main part is
 -c_D(f_{P_i}-f_D)-c_{C_i}(f_{C_i}-f_{P_i}).
i active: c_{C_i} = -c_D, and the main part is c_Dgamma_iphi_D+c_D(1+gamma_i)phi_D >= c_Dphi_D = n^{-1/2}.
i passive: c_{C_i} = c_D, and the main part is -c_D(f_{C_i}-f_D) = c_Dphi_D = n^{-1/2}.
*The error.* i active: at most |phi_D|( (4/m)sum_{j=2}^i(2b^{-(i-j+1)}+delta)+2 . 2delta ) <= |phi_D|(8/m+2delta+4delta) <= |phi_D|(1/4+6/32) < |phi_D|/2 [sum_{j>=1}b^{-j} <= 1, i <= m/2, m >= 32]. i passive: f_{P_i} = f_{C_i}, and the error is at most |phi_D|(4/m)(m/2)2delta = 4delta|phi_D| < |phi_D|/2.
So g_D >= n^{-1/2}/2 for all n nodes, Vf(ℓ) >= n^{1/2}/2 for *every* leaf ℓ, and
 sum_ℓr_ℓ|Vf(ℓ)|^2 >= (n/4)sum_ℓr_ℓ = n/4 = (n/4)int|f|^2dsigma.
With n >= 4M the claim is proved. QED

**3.7. Test and remarks.** (1) The program `n017_B2_blind_reconstruction_code/s3_tower.py` builds the tower with 160 digits and computes y, X, Vf and the averages f_P from the definitions of the statement. For beta = 1/4 and n = 1,...,5 (m = 4, 4, 6, 10, 14; 13440 leaves for n = 5) the constants in (a) are at most 1.01, those in (b) 1.4, 2.3, 2.5, 2.8, 6.0 (proved bound 76), and sum r|Vf|^2/int|f|^2 = 1.23, 2.44, 3.77, 5.26, 6.84. For beta = 1, 1.9, 3 the cases n = 1, 2 were computed.
(2) *The condition beta < 2 is not needed.* It is natural if one takes b = 2 (t_ℓ-tau halves from generation to generation); then the geometric series in 3.5 converges only for beta < 2. As the t_ℓ are arbitrary numbers, one can take b larger.
(3) n grows only like an iterated logarithm of the number of generations (m_l >= W_{l-1}, and W_l is about 2^{beta m_l}). So for a fixed tree the loss is very small, but it is not bounded.
(4) *What the example uses.* The numbers t_ℓ are not tied to the position of Q(ℓ) in P: the levels live on scales lambda_D of t that decrease much faster than the lengths of the cubes, and A_P is as large as 1/lambda_D. In the analytic problem t is a coordinate of the point, so the t_ℓ in different subcubes are separated by the geometry, and the A_2 condition holds; this construction is not available there. So S3 does not contradict Theorem A; it says that testing (a), the size estimate (b) and the linear form (c) alone do not imply a bound for V.

## 4. What was not checked

Theorem A (black box, used in S1 and S2). [R1], (2.4), is my own result (its proof is complete in [R1], Section 2). Published result used: the Fefferman-Stein inequality for doubling measures, (0.2). S3 uses nothing.
