Curated by Paata Ivanisvili

# No nonzero nice reflectionless measure for 1.3712 <= s <= 1.4012 (in particular s = 7/5), in EVERY dimension d >= 3

**Version 2** (30 December 2026): the audited text (`constructor_H2_audited.md`, md5 bbc3e420c2e0704dfaeed7fa471200eb) with the corrections of the hostile audit carried out by the integrator; list at the end.

Constructor H, 30 December 2026. Continuation of `constructor_H_v2.md` (= [H1]; its notation and its Lemmas 1 to 5 are used). New: instead of the H-term a potential of another degree, |y-z|^(-2Q) with Q = 2-s and weights |y|^(1-s)|z|^(1-s). It has its own constant c', so there are two constants, and a finite number of ratios c'/c has to be treated.

> **Theorem H2.** Let d >= 3 and 4/3 <= s <= 1.4012. Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

For s <= 1.3712 this is [H1]. Here 1.3712 <= s <= 1.4012 (certificates for [1.3712,1.3912] and [1.3912,1.4012]). Status: Sections 1 to 5 by hand, complete; Section 6: inequalities verified by interval arithmetic (`code_H2/verify_B.cpp`). Hostile audit: VALID; blind reconstruction: PROVED.

> **Corollary.** For every d >= 3 there is eta_d > 0 (not explicit) such that the same is true for 1 < s < 1.4012+eta_d.

(For s < 4/3 by [CI]; the set of the s in (1,2) for which every nice reflectionless measure in R^d is zero is open, [CI], end of the proof of Theorem 1. The maximum principle of Eiderman and Nazarov follows for these s, see problem N047.)

## 1. The form

(s',e) satisfy (1.1) of [H1]; q = (s'-1)/2, p = (s+1)/2, n_0 = p-q; 0 < Q < 1, dl < 0 real;
(1.1)  k(y) = sum_i C_i(|y-a_ie_1|^2+tau_i)^(-Q), C_i > 0, tau_i > 0;   al = s+s'+2dl-2Q.
For m = |y|^(-e)mu, u = phi*m, c = u(x), c' = int |z|^dl|z-x|^(-2Q)dm(z):
(1.2)  Q_x[m] = int{K(y-x).(-grad u)+n_0f_y u-n_0|y|^ef_y c}dm(y)+int int k(y)|y|^dl|z|^dl|y-z|^(-2Q)dm dm-c' int k#dm,   k#(y) = |y|^(e-al)k(y/|y|^2).
The first integral is the form of [H1] with H = 0. The second part is P_x.

**Lemma 7.** P_x is a term of type G_5 in the sense of Theorem R (reduction_R9_S3.md), and it satisfies condition (M), if with sg = (s+s')/2, 3D = s+s'+2e
(1.3)  2Q < sg,  e-dl < 3D-2s,  al-2Q < 3D-2s,  e-dl+2Q > s,  al > s.
For the limit values s' = 4-s, e = (3s-4)/2, Q = 2-s, dl = 1-s, 4/3 <= s < 3/2, all five inequalities are strict: sg = 2, 3D-2s = s, 2Q = 4-2s < 2, e-dl = (5s-6)/2 < s, al = 2, al-2Q = 2s-2 < s, e-dl+2Q = (s+2)/2 > s, al = 2 > s. So they hold for all (s',e,Q,dl) near these values.

Proof. For x != 0 put a(x,y) = |x|^(-al)|y|^(dl-e)sum_iC_i(|y/|x|-a_ix/|x||^2+tau_i)^(-Q) and
 Phi(x,y;z) = |z|^(dl-e){a(x,y)|y-z|^(-2Q)-a(y,x)|x-z|^(-2Q)}.
Phi is antisymmetric in (x,y), rotation invariant and homogeneous of degree 2(dl-e)-al-2Q = -(s+s'+2e) = -3D. For x = e_1 one has |y|^e a(y,e_1) = |y|^(e-al)k(y/|y|^2) = k#(y), because |e_1/|y|-a y/|y||^2 = |y/|y|^2-a e_1|^2; so int int Phi dmu dmu = P_x[m]. (M): a is C^1 on (R^d minus {0})^2. *(I)* All points at distance ~ R from 0 (up to constants), r the shortest side, r_2 the others. If r = |x-y|: |a(x,y)-a(y,x)| <= C R^(-al+dl-e-1)r and ||y-z|^(-2Q)-|x-z|^(-2Q)| <= C r r_2^(-2Q-1), so |Phi| <= C R^(2dl-2e-al)r_2^(-2Q)(r/r_2) <= C R^(-2e)r_2^(-2sg)(r/r_2), since 2dl-al = 2Q-2sg <= 0 and r_2 <= CR; this is <= C R^(-b)(r r_2)^(-sg)(r/r_2)^(1+sg), b = 2e. If r = |y-z| or |x-z|: |Phi| <= C R^(-2e+2Q-2sg)r^(-2Q) <= C R^(-b)(r r_2)^(-sg)(r/r_2)^(sg-2Q). *(IIa)* One small point, of modulus R_1: z small: (R/R_1)^(e-dl). y small: a(x,y) gives (R/R_1)^(e-dl), a(y,x) ~ |y|^(-al+2Q) gives (R/R_1)^(al-2Q). x small: antisymmetry. The singularities are |x-z|^(-2Q) etc., 2Q < sg. *(IIb)* z far: |Phi| <= C R^(-(e-dl)-2Q)R_2^(...)q, theta = e-dl+2Q; x far: the first part has theta = al, the second theta = e-dl+4Q; y far: antisymmetry; the dependence on the ratio of the two near points is as in (IIa). So (M) holds with tau = max(e-dl,al-2Q,0) < 3D-2s, e_0 = max(s,2Q) < sg and all theta > s. QED

Theorem R holds for k = 2 and every d >= 3, and condition (P) is needed only for rho >= 0 (`theorem_R_prime_all_d.md`). The certificate is b = Sym_{y,z}(G_2+Phi_0+Phi), where G_2 and Phi_0 are the two terms of [H1] for H = 0; they satisfy (M) by Sections 2 and 3 of that file, and Phi by Lemma 7 (each term with its own exponents). The integral of Phi_0 and of Phi over mu x mu x mu is 0 by antisymmetry, and (P) follows from the positivity of Q_x as in Section 4 there. So it suffices to find omega_0 > 0 with Q_x[m] >= omega_0u(x)^2 for all m = rho dy, 0 <= rho in C_c(R^d minus {0,x}).

With G_0 := n_0(|y|^e-1)f_y, K0 as in [H1] (1.6), phi_x(y) = phi(y-x), psi(y) = |y|^dl|y-x|^(-2Q):
(1.4)  Q_x[m] = A[m]-c int G_0dm-c' int k#dm,   A(y,z) = K0(y,z)+(1/2)(k(y)+k(z))|y|^dl|z|^dl|y-z|^(-2Q),   c = int phi_xdm, c' = int psi dm.
**A >= 0 in every dimension:** Lemma 1 of [H1] for K0; Lemma 2 of [H1] (exponent Q <= 1) for the measure |y|^dl nu for the second part. Test charges sigma in additional dimensions as in [H1], Section 3: A(y,zeta), A(zeta,zeta') with |zeta|^dl, |zeta|^2 = z_1^2+h^2.

## 2. Two constants

**Proposition B.** Let (g_0^j,g_1^j), j = 0,...,J, be vectors in [0,inf)^2 with increasing slopes from (1,0) to (0,1), so that every (c,c') in (0,inf)^2 is a combination with coefficients >= 0 of two consecutive ones. Let sigma_j be test charges and kp^j = (kp_1^j,kp_2^j) real numbers such that
(2.1)  S_j := 2A sigma_j-g_0^jG_0-g_1^jk#-kp_1^jphi_x-kp_2^jpsi >= 0  on R^d minus {0,x},  j = 0,...,J,
and for i = j-1 let the symmetric matrix M = M^(i,j),
(2.2)  M_11 = kp^i.g^i-A[sigma_i],  M_22 = kp^j.g^j-A[sigma_j],  M_12 = (1/2)(kp^i.g^j+kp^j.g^i)-A[sigma_i,sigma_j],
be strictly copositive (M_11, M_22 > 0 and M_12 > -(M_11M_22)^(1/2)), j = 1,...,J. Then Q_x[m] >= omega_0u(x)^2, omega_0 > 0, for all m >= 0 as above.

Proof. Given m, let (c,c') = al g^i+be g^j with al, be >= 0 (consecutive i, j), and sigma = al sigma_i+be sigma_j. Then Q_x[m] >= 2 int A sigma dm-A[sigma]-c int G_0dm-c' int k#dm = al int(S_i+kp_1^iphi_x+kp_2^ipsi)dm+be int(S_j+kp_1^jphi_x+kp_2^jpsi)dm-A[sigma] >= al(kp_1^ic+kp_2^ic')+be(kp_1^jc+kp_2^jc')-A[sigma] = M_11al^2+2M_12al be+M_22be^2 >= omega(al+be)^2 >= omega_0c^2. QED

We use J = 3: g^0 = (1,0), g^1 = (1,lam_a), g^2 = (1,lam_b), g^3 = (0,1), lam_a = 0.9, lam_b = 2. (The critical ratio c'/c is about 1.4 to 1.5: there min Q_x/c^2 is small; for the other ratios it is large.)

## 3. Explicit formulas and the ends (limit values s' = 4-s, e = (3s-4)/2, Q = 2-s, dl = 1-s)

p+q = 2, al = 2, k#(y) = |y|^(-s/2)sum_iC_i((1-a_iy_1)^2+a_i^2|y_perp|^2+tau_i|y|^2)^(-Q). sigma_j consists of finitely many rings (real weights), the tail at x with density w_Tdtau on (0,T_0) (now w_T of any sign), and, if g_1^j > 0, a tail at 0: rings (0,h_0r^k), k >= 0, with weights w_a(h_0r^k)^(a_2), a_2 = 2-s/2, w_a > 0. The K0-part of S_j is as in (4.1) of [H1]; the second part is
 |y|^dl{sum_kw_k|zeta_k|^dl(k(y)+k(zeta_k))D_k^(-2Q)+w_T int_0^(T_0)(k(y)+k(1,sqrt(tau)))(1+tau)^(dl/2)(X+tau)^(-Q)dtau}.
*At x:* X^qS_j = K_1+X^(q-p)B+X^qR-kp_2|y|^dlX^(q-Q), K_1 = (w_T/q)T_0^(q-1)-((1-q)/q)sum w_kT_k^(-p)-kp_1/(2q); B(x) = 0; q-Q = (s-1)/2 > 0. *At infinity:* W^qS_j -> K_inf = sum_kw_k|zeta_k|^dlk(zeta_k)+w_T int_0^(T_0)k(1,sqrt(tau))(1+tau)^(dl/2)dtau-kp_1/(2q)-kp_2, because |y|^(dl-2Q) = |y|^(-2q) = |y|^(s-3); k# and G_0 are smaller by |y|^(-(2-s)/2), |y|^(-s/2); the K_0-part of the rings is smaller by |y|^(-2(s-1)) and |y|^(-1), the terms with k(y) by |y|^(-2Q). *At 0, g_1 > 0:* |y|^(s/2)S_j = F_0(|y|)+O(|y|^(1-s/2)+|y|^(s-1)+|y|^(s/2)), F_0(v) = 2k(0)w_av^(s/2+dl)sum_(k in Z)(h_0r^k)^(a_2+dl)(v^2+(h_0r^k)^2)^(-Q)-g_1sum_iC_i, F_0(rv) = F_0(v); the tail contributes through the second part of A, the K0-part of the tail is O(|y|^(s-1)). *At 0, g_1 = 0:* |y|^(s-1)S_j -> sum_kw_k|zeta_k|^(dl-2Q)(k(0)+k(zeta_k))+w_T int...-kp_2 (value of the second part at y = 0). All error constants are computed in the program (modes X, I, O of endsB.h).
Energies: A[sigma_i,sigma_j] by (4.2) of [H1] without H and with the second part; |zeta|^dl-sums over the remainder of the tail at 0 are geometric series.

## 4. From the limit values to (1.1)

**Lemma 8.** If (2.1) holds for s' = 4-s, e = (3s-4)/2, Q = 2-s, dl = 1-s with positive lower limits of X^qS_j at x, |y|^(s/2)S_j (or |y|^(s-1)S_j for g_1^j = 0) at 0, |y|^(2q)S_j at infinity, S_j > 0 elsewhere, and if the matrices (2.2) are strictly copositive, then for all (s',e) close to these values, with Q = 2-s and dl := 2Q-2q, there are sigma_j with the same properties. (How close one has to be depends on s and on the certificate.)

Proof. As Lemma 6 of [H1]. The choice dl = 2Q-2q (= 1-s in the limit) keeps |y|^(dl-2Q) = |y|^(-2q), so the three terms with kp_1, kp_2 and the potential of sigma_j have the same decay at infinity. At 0: k# ~ |y|^(-j_0), j_0 = al-e-2Q -> s/2, and the tail at 0 gets the exponent a_2 = 2Q-2dl-j_0; the other terms are smaller by |y|^(dl+j_0), |y|^(a_2-2q+j_0), |y|^(j_0) with exponents near 1-s/2, s-1, s/2 > 0. At x the tail has the critical density (tau/T_0)^((p+q)/2-1). All limits are continuous in the parameters, all errors uniform. QED

## 5. Proof of Theorem H2

For 1.3712 <= s <= 1.4012 Section 6 gives (2.1), (2.2) at the limit values. By Lemma 8 they hold for some (s',e) with s' = 4-s-eta, e = (3s-4)/2+eta, which satisfy (1.1) of [H1] and (1.3). Proposition B and the reduction (Theorem R, Lemma 7) give the theorem. QED

## 6. Certificates and verification

k(y) = 0.075(|y-x|^2+4)^(-(2-s)) (one term). Files code_H2/B2_*.txt (s in [1.3712,1.3912]) and B3_*.txt (s in [1.3912,1.4012]); for each interval four test charges, nodes 0, a, b, i with g = (1,0), (1,0.9), (1,2), (0,1). Format: line 1 comment; s_m h_w; g_0 g_1 kp_1 kp_2; T_0 w_T h_0 r w_a; number of terms of k, C a tau; number of rings; c dx b=h^2 weight (at s = s_m). For general s the weights are w (c = 1), w|zeta|^(-(s-s_m)/2) (c = 0, |zeta| < 1), w|zeta|^(-(s-s_m)) (c = 0, |zeta| > 1). 869 rings.
Verified by verify_B.cpp, endsB.h, iv.h for ALL s in the intervals (method as in [H1], Section 8):
 [B] S_j > 0 for 2^(-34) <= max(|y_1-1|,r) <= 1/2 and 2^(-40) <= max(|y_1|,r) <= 2^(27) outside the square about x; [X], [O], [I]: the three ends (max(|y_1-1|,r) <= 2^(-34); max(|y_1|,r) <= 2^(-40); max(|y_1|,r) >= 2^(27)); [M]: the three matrices (2.2) are strictly copositive.
| interval | certificate | (g_0,g_1) | kp_1, kp_2 | X^qS >= near x | normalized S >= near 0 | W^qS >= near infinity |
|---|---|---|---|---|---|---|
| [1.3712, 1.3912] | B2_0 | (1, 0) | 3.55512138, -3.96564805 | 0.575282 | 2.998166 | 1.617294 |
| [1.3712, 1.3912] | B2_a | (1, 0.9) | 0.0267708818, 0.0285358208 | 0.001249 | 0.000412 | 0.014497 |
| [1.3712, 1.3912] | B2_b | (1, 2) | 0.0121327677, 0.0619896171 | 0.010808 | 0.026290 | 0.021231 |
| [1.3712, 1.3912] | B2_i | (0, 1) | -10.0917395, 5.39981105 | 5.505416 | 0.702573 | 0.804452 |
| [1.3712, 1.3912] | matrices (0,a), (a,b), (b,i) | | smallest diagonal entry | 0.000706, 0.000706, 0.001169 | | |
| [1.3912, 1.4012] | B3_0 | (1, 0) | 3.73252505, -4.15148124 | 0.594891 | 3.180301 | 1.668172 |
| [1.3912, 1.4012] | B3_a | (1, 0.9) | 0.031547071, 0.0261185805 | 0.038094 | 0.001994 | 0.015604 |
| [1.3912, 1.4012] | B3_b | (1, 2) | 0.0210469981, 0.0515290018 | 0.003660 | 0.038464 | 0.023283 |
| [1.3912, 1.4012] | B3_i | (0, 1) | -9.22917978, 4.95013033 | 5.093172 | 0.723771 | 0.805655 |
| [1.3912, 1.4012] | matrices (0,a), (a,b), (b,i) | | smallest diagonal entry | 0.000728, 0.000728, 0.000899 | | |
Runs: runB.sh B3 log_B3.txt 4 8: 215 tasks, all verified, no failure. runB.sh B2 log_B2.txt 5 8: 255 tasks, 252 verified; 3 tasks (nodes 0 and i, very small and very large scales) failed with only ONE subinterval of s (remainder in s too large) and were repeated with four subintervals: all 12 tasks verified (log_B2_extra.txt). The complete list of verified tasks for B2 is in `runB2.sh` (written by the hostile auditor): the three tasks (node 0, centre 1, scales -34..-13; node i, centre 0, scales -40..-20 and 11..26) with four subintervals of s, all other tasks as in `runB.sh`; 264 tasks.
Independent check: cmpB.py (numpy, separate formulas) agrees with the program for S_j at random points (differences < 2e-8; at small |y| rounding of numpy 1e-6) and for the matrices (6 digits).

**Numerical background** [numerical]: in infinite dimension min Q_x/u(x)^2 for this class is +0.0166 (s = 1.37), +0.0064 (1.40), +0.0023 (1.41); the class ends at about s = 1.415.

## 7. Credit and changes against the audited text

The idea to use several potentials with own constants was proposed before by constructor G (working notes of the group, not in this repository).

| Place | Change | Issue of the audit |
|---|---|---|
| Section 6, runs of B2 | exact list of the verified tasks; script `runB2.sh` added | 1 (reproducibility) |
| Lemma 7, end of the proof | exponent e_0 = max(s,2Q) named | 2 |
| Section 3, infinity | the other relative errors | 3 |
| Lemma 8 | how close (s',e) has to be to the limit values depends on s and on the certificate | 4 |
| Section 1, before (1.4) | reference to the complete text of the reduction for every d >= 3, and how it is applied to the sum of the terms (Step 1 of the audit, "Admissibility") | 5 |
| Section 2 | "about 1.4 to 1.5" in place of "about 1.4" | 6 |
| after Theorem H2 | corollary on slightly larger s | section 1 of the audit |
| Section 7 | credit | section 2 of the audit |

No formula, no certificate and no program was changed; the names of the folders are those of this repository.
