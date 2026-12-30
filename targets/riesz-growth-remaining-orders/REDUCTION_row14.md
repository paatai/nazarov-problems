Curated by Paata Ivanisvili

# N055, row 14: from S4-thin to Theorem S1 of the fifth report, written out

30 December 2026, 7:16 AM PT. Integrator of the package n055v3.

This page is written by the integrator, not by a blind reader. It contains the two passages of row 14 (non-integer s > 5, all d > s+1; needed for s in (5,d-3), d >= 20) that no blind report contained when it was written: S4-thin => L7, and the three lemmas H4-L4, H4-L5, H4-L6 that the reduction "S1 from L7" quotes. It is a combination of statements that are proved in the blind reports. (Added at 7:36 AM PT: since then both passages have been proved by blind readers, n055_L7_blind_reconstruction.md and n055_S1fromL7_blind_reconstruction.md.) In paper II the same passages are Lemmas 8.1, 8.2, 10.13, 10.14, Proposition 10.1 and Section 11 (hostile audit of H5, two paper audits).

**Notation** of n055_H5_level2.md: m = floor(s), k = m+1, g = s-m, R = class of nice reflectionless measures, theta, E_mu, D_p, D_T, FF, "eps-flat". Theta(r) = (r^{-s-1}E_mu(B(0,r)))^{1/2}. So FF(r) = D_T(r)+ar+Theta(r).

**Given facts and where they are proved.**
- [S4] S4-thin: three blind proofs (n055_H5_blind_reconstruction.md; n055_S4thin_blind_reconstruction_1.md; n055_H5_blind_reconstruction_2.md, Section 10).
- [L2] weak limits: n055_H5_blind_reconstruction.md, 2.2; n055_H5_blind_reconstruction_2.md, Section 3. (They rest on S2 of H5 and on S2 of H4.)
- [H3] n055_H3_blind_reconstruction_2.md, Section 9: Proposition 9.1 and Lemmas 9.2, 9.3.
- [R4] n055_R4_blind_reconstruction.md: Lemma U, (P1), (A0), A1, B7.
- [V] paper reflectionless-all-dimensions, Theorem 1.3(a), Corollary 3.6 (the form with kappa = 4, s > 5, all d).

## 1. The crossing lemma without a small gain

**1.1. The class.** Let 0 < a' < 1 and let nu != 0 be a measure on a k-dimensional subspace R^k of R^d that is the weak limit of mu_j in R, 0 in supp mu_j, such that for some T_j -> infinity, J_j -> infinity, c_0 in (0,1), C_0 >= 1, C_1:
(a) sup theta_{mu_j} <= T_j^{C_0}, and supp mu_j cap B(0,T_j^{c_0}) lies in the T_j^{-c_0}-neighbourhood of an affine k-plane;
(b) mu_j(B(0,rho)) <= C_1rho^{s-a'}, E_{mu_j}(B(0,rho)) <= C_1rho^{s+1-2a'} for 1 <= rho <= J_j, and int_{|y|>=J_j}|y|^{-s-1}dmu_j -> 0.
By [L2] (al = a'): E_{mu_j}(B) -> E_nu(B) if nu(dB) = 0, also for slightly moving centres; nu has zero field; and with beta = beta(s) in (0,1), C_2 = C_2(s)
(1.1) theta_nu(p,r) <= C_2D_p(R)(R/r)^{1-beta}, E_nu(B(p,R)) <= C_2D_p(R)^2R^{s+1} (p in R^k, 0 < r <= R).
For rho >= 1 let nu^rho(F) = rho^{a'-s}nu(rho F). It is the limit of rho^{a'-s}mu_j(rho .), and these measures satisfy (a), (b) for large j with c_0/2, C_0+1 in place of c_0, C_0, with the same C_1, and with J_j/rho. So everything below holds for all nu^rho, rho >= 1, with the same constants. Let KK be the set of these nu^rho. By (b), D_p(rho) <= C(s)C_1rho^{-a'} for |p| <= rho, rho >= 1, and so by (1.1)
(K1) nu'(B(p,r)) <= C_3rho^{-a'}(rho/r)^{1-beta}r^s for nu' in KK, |p| <= rho, 0 < r <= rho, rho >= 1.

**1.2. Lemma.** *Lemma 9.3 of [H3] holds for the class KK, for every s as above (no condition on d).*
*Proof.* The proof there is by contradiction. Up to the paragraph "The cut-off is locally constant" (included) it uses only (K1) and the rigidity of the square functions. It gives nu_i = chi nu_{inf,i}, nu_{inf,i} in KK, x_i in supp nu_i (so |x_i| <= 2), r_i -> 0, sigma_i -> m, sigma_i <= m+g/4, with
 F_i := nu_i(B(x_i,r_i)), Theta_i := r_i^{-s}F_i >= r_i^{beta/2}, chi_i := chi(x_i) >= c r_i^{1-beta/2}, rho_i := c_2chi_i, rho_i/r_i -> infinity, chi_i/2 <= chi <= 2chi_i on B(x_i,4rho_i),
 nu_i(B(x_i,r)) <= A_0F_i(r/r_i)^{sigma_i+1/4} for r >= r_i, and chi_iF_i^{-1}nu_{inf,i}(x_i+r_i.) -> cH^m|_L weakly, L an affine m-plane, c > 0.
So
(1.2) nu_{inf,i}(B(x_i,r)) <= (2A_0/chi_i)F_i(r/r_i)^{sigma_i+1/4} for r_i <= r <= 4rho_i; nu_{inf,i}(B(x_i,r)) <= Cr^{s-1+beta} for r <= 4; <= Cr^{s-a'} for r >= 4.
Here sigma_i+1/4 <= s+1/4 < s+1.

*Choice of approximating measures.* nu_{inf,i} is the limit of measures in R with (a), (b) (constants c_0/2, C_0+1, C_1). For every i we take one of them, lambda_i, with its numbers T_i, J_i, so far out in the sequence that T_i >= i, T_i >= r_i^{-8/c_0}, J_i >= i, the tail in (b) is <= 1, and
- mu_i(F) := chi_iF_i^{-1}lambda_i(x_i+r_iF) satisfies mu_i -> cH^m|_L weakly in R^d;
- lambda_i(B(x_i,r)) <= nu_{inf,i}(B(x_i,2r))+r_i^{s+1} for the finitely many r = 2^lr_i, l >= 0, r <= 2;
- E_{lambda_i}(B(x_i,Rr_i)) <= E_{nu_{inf,i}}(B(x_i,2Rr_i))+(F_i/chi_i)^2r_i^{1-s} for the finitely many R = 2^l, 1 <= R <= 1/r_i.
mu_i is in R. We check the hypotheses of S4-thin for mu_i, T_i.
(1) sup theta_{mu_i} = (chi_i/Theta_i) sup theta_{lambda_i} <= r_i^{-beta/2}T_i^{C_0+1} <= T_i^{C_0+2}.
(2) For y in supp mu_i, |y| <= T_i^{c_0/8}, the point x_i+r_iy is in supp lambda_i cap B(0,T_i^{c_0/2}). So y lies in the neighbourhood of an affine k-plane of width T_i^{-c_0/2}/r_i <= T_i^{-c_0/4}.
(3) *Tail.* chi_ir_i^{s+1}/F_i = chi_ir_i/Theta_i <= chi_ir_i^{1-beta/2}, and int_{|y|>=1}|y|^{-s-1}dmu_i is at most
 (chi_i/F_i)r_i^{s+1}{Sum_{r=2^lr_i<=1}r^{-s-1}lambda_i(B(x_i,2r))+int_{|x-x_i|>=1}|x-x_i|^{-s-1}dlambda_i}.
 - r <= rho_i: by (1.2) the terms are <= 2A_0 4^{s+1}2^{l(sigma_i+1/4-s-1)}, summable, sum <= C(s,A_0); the additions r_i^{s+1} give <= C r_i/Theta_i -> 0.
 - rho_i < r <= 1: the sum is <= C(chi_ir_i/Theta_i){rho_i^{beta-2}+1/rho_i} <= C r_i^{1-beta/2}chi_i^{beta-1} <= C r_i^{(1-beta/2)beta} -> 0, because chi_i >= c r_i^{1-beta/2} and r_i <= rho_i.
 - |x-x_i| >= 1: by (b) the integral is <= C(C_1) for large i, and the factor is <= r_i^{1-beta/2} -> 0.
 *Energies.* Let R = 2^l be fixed, i large, u = 2Rr_i. By (1.1) E_{mu_i}(B(0,R)) = (chi_i/F_i)^2r_i^{s-1}E_{lambda_i}(B(x_i,Rr_i)) <= C_2(2R)^{s+1}((chi_i/Theta_i)D)^2+1, where D = D_{x_i}(u) for nu_{inf,i}. By (1.2) the terms 2^{-l'}theta(x_i,2^{l'}u) with 2^{l'}u <= 4rho_i contribute to (chi_i/Theta_i)D at most 2A_0 Sum 2^{-l'}(2^{l'+1}R)^{sigma_i+1/4-s} <= C(A_0)R, since sigma_i+1/4-s <= 1/4; the others at most C(R)(chi_i/Theta_i)r_i(rho_i^{beta-2}+1) -> 0, as above. So the energies are bounded for every R.
By [S4] mu_i does not converge weakly to cH^m|_L. This is a contradiction. QED

**1.3. Consequence: nu = 0.** The proofs of Lemma 9.2 and of Proposition 9.1 in [H3] now hold for the class KK. They use (K1), zero field, the invariance of the class under nu -> nu^rho, Lemma 9.3, and the positivity of the forms with the orders (s-|e|,s), (s,s+e) in R^{k+1}, which holds because s > k-1 > (k+1)-3. (In [H3] the condition on (s,d) and the small gain (SG) are used only for (K1) and in Lemma 9.3.) So (L2)_e holds for all e < 2(k-s), and the Liouville theorem on R^k (paper reflectionless-growth-all-radii, Theorem 1.2) gives nu = 0. This contradicts nu != 0. *Hence there is no measure nu != 0 as in 1.1.*

## 2. L7 (growth on flat scales)

**L7.** Let eps, eps_4 > 0, al in (0,1); 1 <= h <= t' <= T^{1-eps}, all scales in [h,t'] eps-flat over a subspace L, dim L <= k. Then FF(h) <= T^{eps_4}FF(t')(t'/h)^{al} for large T.
*Proof.* Suppose that this fails for T_j -> infinity. Choose r_j in [h,t'] with FF(r)r^{al} <= 2FF(r_j)r_j^{al} for all r in [h,t']. Then
(2.1) FF(t') <= 2T_j^{-eps_4}(r_j/t')^{al}FF(r_j).
As FF(r_j) <= C(t'/r_j)^sFF(t') (every term of FF has this property), J_j := t'/r_j >= c T_j^{eps_4/s} -> infinity. Let mu_j(F) = mu(r_jF)/(r_j^sFF(r_j)). It is in R, and 0 is in its support.
- (b) with a' = al: for 1 <= rho <= J_j, mu_j(B(0,rho)) = rho^stheta(0,rho r_j)/FF(r_j) <= 2rho^{s-al}, and the energy in B(0,rho) is rho^{s+1}Theta(rho r_j)^2/FF(r_j)^2 <= 4rho^{s+1-2al}. The tail is r_jFF(r_j)^{-1}int_{|x|>=t'}|x|^{-s-1}dmu <= C r_jFF(r_j)^{-1}{D_T(t')/t'+a} <= C J_j^{-1}FF(t')/FF(r_j) -> 0.
- (a): FF(r_j) >= (1/2)FF(t') >= (1/2)theta(0,t') >= c_mu T_j^{-s}, so sup theta_{mu_j} <= T_j^{s+1} for large j; and since r_j is eps-flat, |x_N-b_0/r_j| <= T_j^{-eps} for x in supp mu_j, |x| <= T_j^{eps/4}. So (a) holds with c_0 = eps/4, C_0 = s+1 (if dim L < k, take a larger subspace).
By [L2] a subsequence converges to a measure nu on a k-dimensional subspace. *nu != 0:* 1 = D_T(r_j)/FF(r_j)+ar_j/FF(r_j)+E_{mu_j}(B(0,1))^{1/2}. The second term is <= J_j^{-1}FF(t')/FF(r_j) -> 0. In the first one the radii 2^ir_j >= t' contribute at most C J_j^{-1}D_T(t')/FF(r_j) -> 0, and the others Sum 2^{-i}theta_{mu_j}(0,2^i), where the terms with 2^i > R are <= C R^{-1}. So if nu = 0, the right side would tend to 0. This contradicts 1.3. QED

## 3. The three lemmas that are quoted in "S1 from L7"

Section 2 of n055_H5_blind_reconstruction_2.md derives S1 from L7, from the first level of thinness (B7 of [R4]), and from H4-L4, H4-L5, H4-L6 of n055_H4_level2.md. Here are proofs of these three lemmas for every s > 5, integer or not, and every d > s+1, in the form that is used there. Notation of [R4]: theta_mu <= 1, 0 in E = supp mu, (LE) with q and F, |F(x)| <= Ca|x|, M = mu(B(0,T)), t = (M/a)^{1/(s+1)}, p, P(r) = supremum of int f p dmu/int f dmu over the admissible f, Lam the exponent there; c_mu > 0 depends on mu only; T is large. t^{s+1} >= cMT -> infinity.

**3.1. A bound for P(r) without a condition on t.** *Let 0 < eps <= 1/4 and T^eps <= r <= T^{1-eps}. Then*
(3.1) P(r) <= T^{s eps}M r^{1-s}+T^{-eps/8}ar^2, |q| <= T^{2s eps}M r^{-s}+C a r, E_mu(B(0,r/2)) <= C P(r)M.
*Proof.* Let f be admissible for r. Use Lemma U with l = h/2 >= T^{-eps/8}r/2, R_* = T^{-eps/4}r, eps' = eps/16. By (P1) H_1 = CMR_*^{1-s} = CT^{(s-1)eps/4}Mr^{1-s}. On supp f |y| <= 3r, so H_2 = T^{-eps/4}(|q|r+4ar^2). In (A0) the pairs with |v| >= T/8 contribute at most CT^{-s}M int f dmu; so the proof of A1 gives, without a condition on t, |q| <= C T^{eps/100}P(r)/r+Car+CMT^{-s}. Together
 P(r) <= CT^{eps/16}{T^{(s-1)eps/4}Mr^{1-s}+T^{eps/100-eps/4}P(r)+T^{-eps/4}(ar^2+MrT^{-s})}+CT^{-2s}.
P(r) is finite, and its factor on the right tends to 0; we absorb it. MrT^{-s} <= Mr^{1-s} and T^{-2s} <= Mr^{1-s}. This is the first bound, and the second follows. For the third, f_{0,r} >= (3/4)^Lam on B(0,r/2), so E_mu(B(0,r/2)) <= int_{B(0,r/2)}p dmu <= C P(r)mu(B(0,r)). QED

**3.2. H4-L5.** *For 1 <= R <= T/2^{10}: E_mu(B(0,1))^{1/2} <= C(d,s)R^{(s-3)/2}(FF(4R)+|Q_R|), Q_R = q+int_{4R<=|y|<T/8}K(-y)dmu(y).*
*Proof.* Let N(x) = (1+|x|^2)^{1/2}, Y = N^{-4}x, phi a cut-off (1 on B(0,R), 0 off B(0,2R), Lipschitz constant 1/R), nu = phi mu, EE = int int(N(x)N(y))^{-2}|x-y|^{1-s}dnu dnu. By [V] c EE <= (1/2)int int K(x-y).(Y(x)-Y(y))dnu dnu. As
 phi(x)phi(y)(Y(x)-Y(y)) = [phi^2Y(x)-phi^2Y(y)]+phi(x)Y(x)(phi(y)-phi(x))-phi(y)Y(y)(phi(x)-phi(y)),
(LE) with X = phi^2Y shows that the right side is -int(q+F).phi^2Y dmu+int phi Y.V dmu, V(x) = int_{|y|<T/8}K(x-y)(phi(y)-phi(x))dmu(y). In V the points with |y| >= 4R give -phi(x)int_{4R<=|y|<T/8}K(-y)dmu(y) up to C D_T(4R). The points with |y| < 4R give at most C theta(0,4R) if |x| < R/2, and at most R^{-1}int_{|y|<4R}|x-y|^{1-s}dmu(y) if R/2 <= |x| <= 2R; there |Y| <= CR^{-3}. Hence
 c EE <= C(|Q_R|+aR+D_T(4R))int phi N^{-3}dmu+CR^{-4}E_mu(B(0,4R)).
For 1 <= r <= 2R we have EE >= c r^{-4}r^{1-s}nu(B(0,r))^2, so nu(B(0,r)) <= C r^{(s+3)/2}EE^{1/2} and int phi N^{-3}dmu <= C Sum_r r^{(s-3)/2}EE^{1/2} <= CR^{(s-3)/2}EE^{1/2}. The last term is CR^{s-3}Theta(4R)^2. So EE^{1/2} <= CR^{(s-3)/2}(|Q_R|+FF(4R)), and EE >= E_mu(B(0,1))/4. QED

**3.3. H4-L6.** *Let mu(B(0,T)) <= C_*T^{(s+1)/2} and 0 < eps_0 <= 1/(s+4). Then t < T^{1-eps_0} for large T.*
*Proof.* Suppose t >= r := T^{1-eps_0}. Let R = r/8, 0 < eps < eps_0. Since ar^{s+1} <= at^{s+1} = M, (3.1) gives |q|+ar <= CT^{2s eps}Mr^{-s} and E_mu(B(0,r/2)) <= CT^{s eps}M^2r^{1-s}, so Theta(4R) <= CT^{s eps/2}Mr^{-s}. Also D_T(4R) and int_{4R<=|y|<T/8}|y|^{-s}dmu are <= CMr^{-s}. By 3.2 c_mu <= C r^{(s-3)/2}T^{2s eps}Mr^{-s}, that is M >= c T^{(1-eps_0)(s+3)/2-2s eps}. As (1-eps_0)(s+3)/2 > (s+2)/2, this is false for small eps and large T. QED

**3.4. H4-L4 (the scale t).** *Let t < T^{1-eps_0}, 0 < eps <= eps_0/8. For large T FF(t) <= T^{(s+4)eps}at and |q| <= T^{(2s+1)eps}at.*
*Proof.* Take r = T^eps t in (3.1). Mr^{1-s} <= Mt^{1-s} = at^2 and ar^2 = T^{2eps}at^2, so P(r) <= 2T^{(s+2)eps}at^2 and E_mu(B(0,t)) <= CP(r)M <= T^{(s+3)eps}(at)^2t^{s+1}. So Theta(t) <= T^{(s+3)eps}at; and D_T(t) <= CMt^{-s} = Cat. The bound for q is the second one in (3.1). QED
With |Q_h| <= |q|+int_{4h<=|y|<T/8}|y|^{-s}dmu this gives the two estimates in 2.3 of that report, with C_7 = 2s+2.

## 4. Result

S4-thin, L2, both statements S2, Theorem B of the R4 report and Section 9 of the second H3 report imply S1 of the fifth report for all non-integer s > 5 and all d > s+1, with every exponent g < s/2+3/(2(s-2)). The blind parts are named at the top. Sections 1, 2, 3 of this page are the connection; they have the same content as Lemmas 10.13, 10.14, Proposition 10.1 and Lemmas 8.1, 8.2 of paper II.
