Curated by Paata Ivanisvili

> **Note after the checks (30 December 2026).** Hostile audit: VALID (`audit_hostile_R.md`). Blind reconstruction: PROVED (`blind_reconstruction_R.md`). The result is contained in `constructor_R2.md`; the text is kept because R2 and the blind reports refer to it. The text below is the audited text, unchanged (md5 697cb1d951c54cafed18528270e910a2). The paper `paper/reflectionless-growth-all-radii` contains the proof with all fixes.

# N055: growth for all large radii, non-integer s beyond 1+2k/3 (constructor R)

30 December 2026. It continues `targets/riesz-growth-all-radii/constructor_G.md` ([G], audited: VALID); all notation is that of [G], and "[G, x.y]" refers to its sections. [Ref] = `targets/reflectionless-square-function/constructor_A.md`.

**Status: complete first version; nobody else has checked it.** [G] proves the lower bound for all large radii for non-integer s < 1+2k/3, k = ceil(s) (under the condition (P) of [Ref]: s <= 3, or d <= 11, or s >= d-3). The restriction s < 1+2k/3 came from pointwise bounds of the potential int|x-y|^{1-s}dmu(y). Here it is removed.

## 1. Claims

d >= 3, 1 < s < d-1, s not an integer, k = ceil(s), "nice" and "reflectionless" as on the sheet of N055. Put
g_1(s) = [3s+(3s-2k)(s-1)]/[3+2(3s-2k)],  g_2(s) = 2k/(3s-2k),  s_*(k) = [k+(k^2+12k)^{1/2}]/3.

**Theorem R1.** Let s >= 1+2k/3 and let (P) hold. Let mu != 0 be nice and reflectionless for the s-Riesz transform in R^d. Then for every g < min(g_1(s),g_2(s))
 lim_{R -> infinity} R^{-g}mu(B(0,R)) = infinity.
Here 2g_1(s)-s = (4k-3s)/(3+6s-4k) > 0, and g_2(s) > s/2 if and only if s < s_*(k); s_*(4) = 4, s_*(5) = 4.7398..., s_*(6) = 5.4641..., s_*(7) = 6.1775..., and s_*(k) < k-1 for k >= 8.

**Corollary.** With [G] and the sheet, the answer to Question 10.4 is YES for all non-integer s in (1,3) in every dimension d > s+1, for all s in (3,4) if 5 <= d <= 11, and under (P) also for 4 < s < 4.7398, 5 < s < 5.4641, 6 < s < 6.1775.

## 2. Claim ledger

| No. | Statement | Status |
|---|---|---|
| R1.1 | estimates with an arbitrary centre, first potential bound (Section 3) | [proved] |
| R1.2 | Liouville theorem on R^k without the pointwise hypothesis (Section 4) | [proved], modification of [G, Section 7] |
| R1.3 | flat scales have almost no density growth, every centre (Section 5) | [proved], modification of [G, 8.1] |
| R1.4 | thinness by downward induction (Section 6) | [proved], modification of [G, Section 6] |
| R1.5 | end of the proof, the case "far field too weak" (Section 7) | [proved] |

## 3. Scales, arbitrary centres, first potential bound

*Parameters.* A = (s-kappa_0)/3 with kappa_0 < 2(k-s) close to 2(k-s); so A > s-2k/3 >= 1 and A -> s-2k/3. As in [G], theta <= 1, 0 in supp mu, D(rho) = D_0(rho), and for x in R^d
 D_x(rho) = sum_{j>=0}2^{-j}theta(x,2^jrho),  h_x(R) = h(chi((.-x)/R)mu).
**3.1.** [G, 4.1 and 4.2(a), (b)] are translation invariant and do not use A < 1. So for all x and all 0 < r <= R, p in B(x,R):
(3.1) h_x(R) <= CD_x(R)^3R^{s-kappa_0},  theta(p,r) <= CD_x(R)(R/r)^A;
and 4.2(c): D(R)^3R^{s-kappa_0} >= c for R >= R_mu.
**3.2 (integrability).** Let nu be a measure with h(nu) < infinity. For 0 < tau <= 1 and every Borel set E,
(3.2) int_Eint_{|x-y|<tau}|x-y|^{1-s}dnu(y)dnu(x) <= Cint_Eint_0^{2tau}theta_nu(x,r)dr dnu(x) <= Ctau^{1+kappa_0/2}h(nu)^{1/2}nu(E)^{1/2}, theta_nu(x,r) = nu(B(x,r))r^{-s},
by the Cauchy-Schwarz inequality; the inner integrals are in L^2(nu). Moreover int theta_nu(x,r)^2dnu(x) <= Cr^{kappa_0}h(nu) for all r > 0.
**3.3 (scales).** Let g < min(g_1,g_2) and suppose mu(B(0,T)) <= C_*T^g for a sequence T -> infinity; M, a, t, q, F, **A** (the matrix) are as in [G, 5.1, 5.2]:
 M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu <= C/T, t = (M/a)^{1/(s+1)}, al := at = Mt^{-s}.
g_1 <= 2k/3 because 3s-2k <= 3s/2. So the case t >= T^{1-eps_0} is impossible as in [G, 5.1]; from now on t < T^{1-eps_0}, al <= Ct/T <= CT^{-eps_0}. eps_1 = eps_0(s-1)/(2s) and T_1 = T^{1-eps_1} as in [G]; the numbers eps_2, eps_3 of [G] are replaced by eps_2 = eps_0/12, eps_3 = eps_2/2, t_+ = T^{eps_2}t (unchanged).
For |x| <= T/4, B(x,rho) is contained in B(0,T) for rho <= T/2, so as in (5.1) of [G]
(3.3) D_x(rho) <= C(Mrho^{-s}+a rho), 0 < rho <= T/16;  D_x(rho) <= Cal(t/rho)^s for rho <= t.
**3.4 (first potential bound).** For |x| <= T/8 let p(x) = int_{|x-y|<T/8}|x-y|^{1-s}dmu(y). Then
(3.4) p(x) <= Ct al^{1/A}.
Proof. p(x) <= Cint_0^{T/4}theta(x,rho)drho. For rho >= t, theta(x,rho) <= Mrho^{-s}, which contributes <= CMt^{1-s} = Ct al. For rho <= t, (3.1) with R = t and (3.3) give theta(x,rho) <= min(1,Cal(t/rho)^A); since A > 1 the integral is <= Ct al^{1/A}. As al <= C and A > 1, al <= Cal^{1/A}. QED
**3.5 (lower bound for al).** 4.2(c) at R = t and (3.3): al >= ct^{-A}, that is M >= ct^{s-A}.   (3.5)

## 4. The Liouville theorem on R^k without a pointwise hypothesis at small scales

k-1 < s < k, and kappa_0^* = kappa_0^*(k,s) is the number of [G, Proposition 7.1].

**Proposition 4.1.** Let kappa_0^* <= kappa_0 < 2(k-s), a' > 0, and let nu be a measure on R^k with
(L1') nu(B(0,rho)) <= C_1rho^{s-a'} for rho >= 1;  (L2) h(chi_rho nu) <= C_1rho^{s-kappa_0-3a'} for rho >= 1;
(L3) (1/2)int int K(x-y).(X(x)-X(y))dnu(x)dnu(y) = 0 for all X in Lip_0(R^k;R^k).
Then nu = 0. (The integral converges absolutely: near the diagonal by (3.2) and (L2), far away by (L1').)

Proof. This is [G, 7.1] with (L1) replaced by the weaker (L1'), and with no condition on A. The proof in [G, 7.2-7.9] uses (L1) at small scales, or A < 1, only in the places listed now; everything else is used as it stands. omega = chi nu has no atoms, because h(omega) < infinity.
(i) *A limit used three times.* Let J(z,y) be a kernel on R^k x R^k, continuous off the diagonal, |J(z,y)| <= C|z-y|^{1-s}, let phi be bounded and continuous, and L_u(x',y) = int int phi(x)p_u(x-x')p_u(x-z)J(z,y)dz dx. Then int int L_u domega dnu_1 -> int int phi(x')J(x',y)domega(x')dnu_1(y) as u -> 0, for nu_1 = omega or chi_4nu. Indeed L_u -> phi(x')J(x',y) for x' != y, and |L_u| <= C(p_{2u}*|.|^{1-s})(x'-y) <= Cmin(|x'-y|^{1-s},u^{(1-s)/2}), as s-1 < k. The part |x'-y| < u^{1/2} contributes <= Cint u^{1/2}theta(x',u^{1/2})domega -> 0, the part u^{1/2} <= |x'-y| < tau contributes <= Ctau^{1+kappa_0/2}, both by (3.2); outside use dominated convergence.
(ii) *[G, 7.4], line after (7.5):* the convergence of int omega_deltaV_delta.e^{(tau-delta)Delta}X dx to <VV,e^{tau Delta}X> for delta -> 0. After symmetrization the kernel is K(x-y).(X(x)-X(y)); use (i) instead of "A < 1".
(iii) *[G, 7.5(a), (b)]:* V^chi(x) = int K(x-y)(chi(y)-chi(x))dnu(y) converges absolutely for omega-almost all x and for Lebesgue-almost all x (s-1 < k), and |V^chi(x)| <= C+Cint_{|x-y|<1}|x-y|^{1-s}dnu(y), which is in L^2(omega) by (3.2). This replaces "V^chi is bounded and continuous"; it suffices for 7.5(a) and for the case sigma >= 1 of 7.5(c). The bounds for ||omega_sigma||_3, g(sigma) and ||grad V^chi||_{L^3(R^k)} in 7.5(b) use only (L2), s < k and, for |x-y| >= 1, (L1'). (The weak gradient of V^chi is int[grad K(x-y)(chi(y)-chi(x))-K(x-y) (x) grad chi(x)]dnu(y), of modulus <= Cint_{|x-y|<=12}|x-y|^{-s}dnu(y)+C for |x| <= 4.)
(iv) *[G, 7.5(c)]:* the formula Z_sigma = V^chi_sigma omega_sigma+2int_0^sigma e^{(sigma-u)Delta}(d_iV^chi_u d_iomega_u)du for Z = V^chi omega needs V^chi_uomega_u -> V^chi omega weakly for u -> 0; this is (i) with J(z,y) = K(z-y)(chi(y)-chi(z)). The estimates that follow involve only ||grad V^chi||_3, ||omega_sigma||_3 and g.
(v) *[G, 7.8]:* "V^chi_tau -> V^chi uniformly" is replaced by "in L^3_loc", which holds since V^chi is in W^{1,3}_loc; it is used only in int G_delta(omega_tau)(phi div V^chi_tau+grad phi.V^chi_tau)dx with 0 <= G_delta <= 1, and there it suffices.
(vi) *Scaling and end.* nu^rho(F) = rho^{a'-s}nu(rho F), rho >= 1, satisfies (L1'), (L2), (L3) with the same constants, as needed in 7.8; and 7.9 uses only the masses nu(B(0,2^iR_0)) of large balls, that is (L1'). QED

## 5. At flat scales the density hardly grows inwards, for every centre

**Proposition 5.1.** Let eps_4, eps_5 > 0 and a' in (0,1). For all large T of the sequence in 3.3 the following holds. Let r in [t,T/64], x in supp mu, |x| <= 2r, 0 < w <= T^{-eps_5}t, and let P be an affine k-plane such that every point of supp mu cap B(x,t) has a distance <= w from P. Then
(5.1) D_x(rho) <= T^{eps_4}al(t/rho)^{a'} for T^{eps_5}w <= rho <= t.

Proof. Suppose that this fails for T = T_j -> infinity, with x_j, w_j, P_j. Choose r_j in [T^{eps_5}w_j,t] with D_{x_j}(rho)rho^{a'} <= 2D_{x_j}(r_j)r_j^{a'} for all rho in [T^{eps_5}w_j,t]. As in [G, 8.1], (3.3) gives t/r_j -> infinity. Let nu_j(E) = mu(x_j+r_jE)/(r_j^sD_{x_j}(r_j)) and J_j = t/r_j. For 1 <= rho <= J_j, D_{x_j}(rho r_j) <= 2rho^{-a'}D_{x_j}(r_j), so by (3.1), after scaling,
(5.2) nu_j(B(0,rho)) <= Crho^{s-a'},  h(chi_rho nu_j) <= Crho^{s-kappa_0-3a'},  int_{|y|>=rho}|y|^{-s-1}dnu_j <= Crho^{-1-a'},
and nu_j(B(0,rho_0)) >= c for a fixed rho_0, as in [G, 8.1]. The support of nu_j in B(0,J_j) lies within the distance w_j/r_j <= T^{-eps_5} -> 0 of the plane (P_j-x_j)/r_j, whose distance from 0 is <= w_j/r_j, because x_j in supp mu. After rotations and passing to a subsequence, nu_j -> nu weakly, nu is a measure on R^k, nu != 0. (L1') and (L2) of Proposition 4.1 follow from (5.2); h is lower semicontinuous ([G, 8.1]).
*(L3).* Let X in Lip_0(R^k;R^k), supp X in B(0,rho_1), X^(x',x'') = X(x')chi(x''). As in [G, 8.1], for 4rho_1+8 <= n <= J_j,
(1/2)int int_{B(0,n)^2}K(x-y).(X^(x)-X^(y))dnu_jdnu_j = -int(q_j^n+F_j^n).X^dnu_j, |F_j^n| <= Crho_1n^{-1-a'}.
By (3.2) and (5.2), the part |x-y| < tau of the left side is <= Ctau^{1+kappa_0/2} uniformly in j, and the part |x-y| >= 1 is <= C sum_i2^{-is}nu_j(B(0,2^{i+2})) <= C. So the left side is bounded, hence (X = fe with int f dnu > 0) the vectors q_j^n are bounded, and the left side converges for j -> infinity to the same expression for nu, because its integrand is continuous off the diagonal and the part near the diagonal is uniformly small. Let n -> infinity: there is q in R^k with (1/2)int int K(x-y).(X(x)-X(y))dnu dnu = -q.int X dnu for all X.
*q = 0.* [G, 4.1] with the centre x_j reads after scaling, for R >= 1 and lambda >= s+4,
h(chi_Rnu_j) <= C sum_{i>=0}4^{-lambda i}D_{nu_j}(4^iR)^2nu_j(B(0,2.4^iR))(4^iR)^{-kappa_0}, D_{nu_j}(rho) := D_{x_j}(rho r_j)/D_{x_j}(r_j);
for 4^iR <= J_j, D_{nu_j}(4^iR) <= 2(4^iR)^{-a'}, and the terms with 4^iR > J_j tend to 0 as j -> infinity if lambda is large (D_{nu_j}(4^iR) <= C(4^iR/J_j), masses <= C(4^iR/J_j)^{s+1}J_j^s). So
(5.3) h(chi_Rnu) <= C sum_{i>=0}4^{-lambda i}(4^iR)^{-2a'-kappa_0}nu(closure of B(0,2.4^iR)).
Given R_0 >= 1 choose R >= R_0 with nu(B(0,rho))rho^{-s-1} <= 2nu(B(0,R))R^{-s-1} for all rho >= R_0 (possible, since the left side tends to 0 as rho -> infinity and is positive for large rho). Then nu(B(0,lam R)) <= 2lam^{s+1}nu(B(0,R)) for lam >= 1, and (5.3) at the radius 8R gives h(chi_{8R}nu) <= CR^{-2a'-kappa_0}nu(B(0,R)). Take X = fe, |e| = 1, f = 1 on B(0,R), 0 off B(0,2R), with Lipschitz constant 1/R. By (3.2) (scaled, tau = R) the pairs |x-y| < R contribute at most
 CR^{-1}(R^{2+kappa_0}h(chi_{8R}nu)nu(B(0,4R)))^{1/2} <= CR^{-a'}nu(B(0,R)),
and the pairs |x-y| >= R at most C sum_i(2^iR)^{-s}nu(B(0,2^{i+2}R))nu(B(0,2R)) <= CR^{-a'}nu(B(0,R)). Hence |q|nu(B(0,R)) <= CR^{-a'}nu(B(0,R)), and with R_0 -> infinity q = 0.
So nu satisfies (L1'), (L2), (L3), and Proposition 4.1 gives nu = 0, a contradiction. QED

## 6. Thinness by downward induction

The splitting R^d = L_0+N, dim L_0 <= k, the number eta and b in N, **A**b = -q_N, are those of [G, 6.1]; Y(r) = sup{|x_N-b| : x in supp mu, |x| <= r}, Z(r) = Y(r)r^{-2}. Put
 lam_0 = al^{1/A}/(aT),
and assume in this section
(NS) lam_0 <= T^{-eps_S}, eps_S > 0 fixed, eps_0 much smaller than eps_S.
Let eps_6 = min(eps_2,eps_S/2) and consider for t_+ <= r <= T_1 the hypothesis
(H_r) p(x) <= T^{-eps_6}a r^2 for all x in supp mu with |x| <= 4r (p as in 3.4).

**Lemma 6.1.** Let (H_r) hold, T large. (a) |q| <= T^{-c}a r, |b| <= T^{-c}r with c = c(eps_2,eps_6) > 0. (b) For every eta' > 0: |x_N-b| <= eta'r for x in supp mu, |x| <= 2r, if T >= T(eta'). (c) If moreover r <= T_1/4, then
(6.1) Y(2^{-8}r) <= 2^{-19}sup_{2r<=rho<=T_1}(2r/rho)^2Y(rho)+Cr^2/T.
Proof. (a) Let rho_0 = T^{-eps_7}r, eps_7 = min(eps_6,eps_2)/(2s), rho_i = 2^irho_0, and let i be the first index with mu(B(0,2rho_i)) <= T^{eps_7/2}mu(B(0,rho_i)); i <= C/eps_7. As in [G, 5.2], with the potential bound (H_r) in place of (5.3),
|q|mu(B(0,rho_i)) <= C{T^{-eps_6}a r^2/rho_i+Mrho_i^{-s}+a rho_i}mu(B(0,2rho_i)),
and each term in braces is <= CT^{-eps_7}a r, because Mrho_i^{-s} <= a r(t/r)^{s+1}T^{s eps_7}. So |q| <= CT^{-eps_7/2}a r, and |b| <= |q|/(eta a).
(b) This is [G, 6.2]. In part (i) there the brace is now <= Ca r(T^{-eps_6}+(t/r)^{s+1}) by (H_r); in part (ii) the field of the charges in B(0,T/8) outside B(p,varrho/2) on B(p,varrho/4) is <= Mvarrho^{-s}C <= Ca r(t/r)^{s+1}, without (5.2). Everything else is unchanged.
(c) This is (6.2) in the proof of [G, 6.3] (m = 8). There (5.3) is used only in (i), where the pairs in B(0,2r)^2 now contribute >= -CY(2r)^2r^{-2}int f p dmu >= -Ca Y(2r)^2T^{-eps_6}int f dmu; |q|/(a r) and |b|/r are small by (a), and Y(2r) <= r/8 by (b). QED

**Proposition 6.2.** Under (NS), for T large, Y(r) <= C_7T^{eps_1-1}r^2 for t_+ <= r <= T_1, C_7 = C_7(d,s). In particular supp mu cap B(0,t_+) lies in {|x_N-b| <= w}, w = C_7T^{eps_1+2eps_2-1}t^2.
Proof. (1) *Large r.* Let r_# = (tT)^{1/2}T^{-eps_S/8}. If r >= max(r_#,t_+), then by (3.4) p <= Ct al^{1/A} = Clam_0a tT <= CT^{-eps_S+eps_S/4}a r^2, so (H_r) holds.
(2) *Small r.* Let t_+ <= r < r_# and suppose Y(rho) <= C_7T^{eps_1-1}rho^2 for 4r <= rho <= T_1. Let x in supp mu, |x| <= 4r. Then B(x,t) is contained in B(0,5r), so all points of supp mu in B(x,t) have a distance <= w_r := CT^{eps_1-1}r^2 from an affine k-plane (containing b+L_0), and w_r <= CT^{eps_1-eps_S/4}t <= T^{-eps_5}t. Proposition 5.1 gives D_x(rho) <= T^{eps_4}al(t/rho)^{a'} for w_+ := T^{eps_5}w_r <= rho <= t.
By (3.1) with R = w_+, theta(x,rho) <= min(1,CD_x(w_+)(w_+/rho)^A) for rho <= w_+, and D_x(w_+) <= T^{eps_4+a'}al. Hence
p(x) <= C{int_t^{T/4}Mrho^{-s}drho+int_{w_+}^tT^{eps_4}al(t/rho)^{a'}drho+w_+D_x(w_+)^{1/A}} <= C{T^{eps_4}al t+T^{eps_5+eps_4+a'}w_ral^{1/A}}.
Here al t = at^2 <= T^{-2eps_2}a r^2 and w_ral^{1/A} = CT^{eps_1}lam_0a r^2 <= CT^{eps_1-eps_S}a r^2. So (H_r) holds if eps_4 < eps_2/2 and eps_1+eps_4+eps_5+a' < eps_S/4.
(3) *Induction.* Let C_7 >= 2^{12} be larger than twice the constant C in (6.1). For 2^{-12}T_1 <= rho <= T_1, Z(rho) <= 2/rho <= C_7T^{eps_1-1} (|b| <= rho by (a)). Suppose that Z <= C_7T^{eps_1-1} on [rho_0,T_1] with t_+ <= rho_0 <= 2^{-12}T_1. By (1), (2), (H_r) holds for all r in [max(rho_0/4,t_+),T_1/4], and (6.1) gives Z(2^{-8}r) <= 2^{16-19+2}sup_{[2r,T_1]}Z+2^{16}C/T <= C_7T^{eps_1-1} for r in [rho_0,T_1/4] and T large. So the bound holds on [2^{-8}rho_0,T_1] cap [t_+,T_1]. Finitely many steps give the claim. The last statement follows as in [G, 6.3], with |b| <= Y(t_+) because 0 in supp mu. QED

## 7. End of the proof of Theorem R1

*Choice of the parameters.* Given g < min(g_1,g_2), choose kappa_0 >= kappa_0^* so close to 2(k-s) that g < (s-A)/A (which tends to g_2) and the last fraction of [G, 8.2] with a' = 0 is > g; then eps_S > 0 with g < (1-eps_S)(s-A)/A; then eps_0 << eps_S; eps_1, eps_2 depend on eps_0; then a', eps_4, eps_5 << eps_0; then T.
**7.1. Case lam_0 > T^{-eps_S} (the far field is too weak).** As aT = alT/t, this says al^{1-1/A} < T^{eps_S-1}t, that is al < (T^{eps_S-1}t)^{A/(A-1)}. With (3.5), al >= ct^{-A}, so (T^{1-eps_S})^{A/(A-1)} <= Ct^{A+A/(A-1)} = Ct^{A^2/(A-1)} and t >= cT^{(1-eps_S)/A}. By (3.5) again M >= ct^{s-A} >= cT^{(1-eps_S)(s-A)/A}, against M <= C_*T^g for large T.
**7.2. Case (NS).** By 6.2, supp mu cap B(0,t) lies within w = CT^{eps_1+2eps_2-1}t^2 <= T^{-eps_0/2}t of an affine k-plane. Proposition 5.1 with x = 0: D(rho) <= T^{eps_4}al(t/rho)^{a'} for h_+ := T^{eps_1+3eps_2-1}t^2 <= rho <= t. Let h_1 = max(h_+,R_mu). By 4.2(c) at the radius h_1,
c <= CT^{3eps_4}al^3(t/h_1)^{3a'}h_1^{s-kappa_0}.   (7.1)
If h_+ <= R_mu, the right side is <= CT^{3eps_4+3a'-3eps_0} (al <= CT^{-eps_0}), a contradiction. If h_+ > R_mu, (7.1) is the inequality (8.2) of [G], and the computation in [G, 8.2] applies: M = T^{g'}, t = T^{tau}, tau >= (g'+1)/(s+1)-o(1), and
E(tau) = 3(g'-s tau)+3a'(1-tau)+(s-kappa_0)(2tau-1) >= -C(eps_0+eps_4)-o(1)
is decreasing in tau (the derivative is -3s-3a'+2(s-kappa_0) < 0, also for A >= 1). So g' >= [3(1-a')s+(s-kappa_0)(s-1)]/[3(1-a')+2(s-kappa_0)]-C(eps_0+eps_4)-o(1) > g+c, a contradiction. This proves Theorem R1. QED

## 8. Remarks

1. *What replaces (5.3) of [G].* The bound of the potential p(x) = int|x-y|^{1-s}dmu at a point x of the cluster at height r is obtained from the thinness at the height 4r: above the width w_r the cluster is flat near x and Proposition 5.1 applies with the centre x; below w_r the cubic estimate from the scale w_r is used. The resulting bound is small compared with a r^2 exactly if lam_0 is small, and then the thinness at the height r follows.
2. *The case 7.1* is the only source of the restriction s < s_*(k). There aT <= (t/T)^{1/(A-1)-o(1)}: the density at the scale T is very small. An improvement of the exponent A in (3.1) improves g_2 = (s-A)/A.
3. For s < 1+2k/3 nothing changes: [G] applies.

## 9. Steps an auditor should attack

1. (3.4): the use of theta <= 1 below the radius t al^{1/A}; A > 1.
2. Section 4: that (L1) at small scales is really not needed elsewhere in [G, Section 7]; point (i) (uniform integrability of the mollified kernels).
3. Proposition 5.1: compactness with moving centres x_j; the bounds (5.2) for all rho <= J_j; the step q = 0 with (5.3).
4. Proposition 6.2: no circularity (thinness at heights >= 4r gives (H_r), which gives thinness at 2^{-8}r); the constants C_7 do not grow in the induction; order of the parameters eps_S >> eps_0 >> a', eps_4, eps_5.
5. 7.1: the arithmetic with A > 1. 7.2: monotonicity of E for s-kappa_0 >= 3.

## 10. Proposed sheet text (LaTeX)

\item[(R1)] \emph{All large radii for non-integer $s>3$.} Let $s\in(1,d-1)$ be not an integer, $k=\lceil s\rceil$, and suppose that $s\le3$, or $s\ge d-3$, or $d\le11$. If $s<s_*(k)=\frac13(k+\sqrt{k^2+12k})$, then there is $\varepsilon>0$ with $\mu(B(0,R))\ge R^{s/2+\varepsilon}$ for all large $R$, for every nonzero nice reflectionless $\mu$. Here $s_*(k)>k$ for $k\le3$, $s_*(4)=4$, $s_*(5)=4.739\ldots$, $s_*(6)=5.464\ldots$, $s_*(7)=6.177\ldots$. So the answer to Question~10.4 is yes for all non-integer $s\in(1,3)$ in every dimension, and for all $s\in(3,4)$ if $5\le d\le11$.
