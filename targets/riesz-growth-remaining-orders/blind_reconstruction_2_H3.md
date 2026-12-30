Curated by Paata Ivanisvili

# N055, statements S1–S4 (constructor H, third report): blind reconstruction, second reader

Started 30 December 2026, 04:28 PT. Input: `blind_inputs/n055_H3_blind_statements.md` (md5 7b0b6ad3ad7045b190346eae12b0b4f9). The first reader's report and the forbidden files were not opened.

| Statement | Status | Level | Where |
|---|---|---|---|
| S1 (4 < s < 5, all d > s+1, every g < (2s-1)/3) | **PROVED** (even for g <= (2s-1)/3) | 1 | Theorem 9.5 |
| S2 (s = 5, d >= 7, every g < 8/3) | **PROVED** (it is R3-S1 for s = 5) | 1 | Section 1 |
| S3 (non-integer s in (3,d-1), integers s >= 5; condition s >= d-3 or d <= 15) | **PROVED** with the condition read for both parts; for 3 < s < 5 no condition is needed | 1 | Section 1, Theorem 9.5 |
| S3, if the condition is read for the integers only | **GAP** for non-integer s > 5 with d >= 16 and s < d-3: only the small gain (SG) is missing there (see Remark 1 in Section 10 for d <= 19) | - | 4.1 |
| S4 (no planes; 3 < s < 5, all d > s+1) | **PROVED** (with the weaker hypothesis sup_jG_j(0,1) < infinity) | 1 | Section 2 (3 < s < 4), Theorem 8.3 |

The wording of S3 should say that the condition covers the non-integers s > 5, too.

**Plan.** Section 2: a short proof of S4 for 3 < s < 4. Section 3: a short proof of S1, S3, S4 when d <= 11 or s >= d-3. In high dimension the positivity of the cubic form in R^d reaches only exponents sigma <= (s+3)/2 < 4 for 4 < s < 5, and 4-planes have finite energy there. So the general proof is different: Section 4 small gain and a flatness functional; Section 5 a limit measure that is flat at all large scales is contained in an m-plane (linear functions are harmonic for a non-local operator); Section 6 on R^m, m < s < m+1, solutions of (L3) with the small gain have densities in L^3 (the square function crosses the exponent m); Section 7 on R^m, nearly constant at large scales implies constant (linearization); Section 8 flatness goes down from scale to scale, which contradicts "nice": S4; Section 9 with S4 the square functions of the blow-up limit on R^{m+1} cross the exponent m, then the known Liouville theorem applies: S1, S3.

## 1. S2 and the integers in S3 (PROVED by quotation)

The statement R3-S1 (allowed as proved) says: if s >= 5 is an integer, d >= s+2, and s = 5 or s >= d-3 or d <= 15, then R^{-g}mu(B(0,R)) -> infinity for every nonzero nice reflectionless mu and every g < 2(s-1)/3. For s = 5, d >= 7 this is S2 (2(s-1)/3 = 8/3). For integers s >= 5 with s >= d-3 or d <= 15 it is the second half of S3 (s < d-1 means d >= s+2). For 3 < s < 4 the first half of S3 is the statement H2-S1.

## 2. S4 for 3 < s < 4, every d > s+1 (PROVED)

[H2] = the reconstruction n055_H2_blind_reconstruction.md; G(x,R) = int_R^infinity theta(x,r)(R/r)dr/r, theta(x,r) = r^{-s}mu(B(x,r)).

**[H2, Proposition 1.1], as it is used.** Let 0 < kappa < 2, s-kappa > 1, sigma = s-kappa/2 not an integer, and
(P) s-kappa <= 3, or s >= d-3, or d <= 11.
For nu = chi((.-x_0)/R)mu, mu nice and reflectionless, mu(B(x_0,R)) > 0:
(2.1) int int_0^infinity theta_nu(x,r)^2 r^kappa (dr/r) dnu(x) <= C q R^{s+kappa}G(x_0,R)^3, q = R^sG(x_0,R)/mu(B(x_0,R)), C = C(d,s,kappa).
(In [H2] it is stated for kappa >= s-3. The dimension enters only through the positivity of the multipliers in Theorem 4 of the verified text for the pair of orders (s-kappa,s), and part (c) of that theorem gives it under (P). The constant does not depend on the constant in "nice".)

**Proof of S4 for 3 < s < 4.** Here m = 3. Take kappa = s-3 in (0,1): then s-kappa = 3, sigma = (s+3)/2 in (3,7/2), and (P) holds for all d. Suppose mu_j -> cH^3|_P weakly, c > 0; translate so that 0 is in P. From mu_j(B(0,R)) <= AR^3 for R >= 1 we get G_j(0,1) <= A int_1^infinity r^{3-s-1}dr/r <= C, and mu_j(B(0,1)) >= c_0 > 0 for large j. By (2.1), with nu_j = chi mu_j,
(2.2) int int_0^1 theta_{nu_j}(x,r)^2 r^kappa (dr/r) dnu_j(x) <= C_1 for all large j.
Let phi be continuous, phi = 1 on [0,1/2], phi = 0 off [0,1], 0 <= phi <= 1, and f_j(x,r) = r^{-s}int phi(|x-y|/r)dnu_j(y) <= theta_{nu_j}(x,r). For 0 < eta < 1 the functions f_j converge, uniformly on compact sets of (x,r), eta <= r <= 1, to the same expression f for nu = chi cH^3|_P. So int int_eta^1 f^2r^kappa(dr/r)dnu <= C_1. But for x in P with |x| <= 1/2 and r <= 1/2, f(x,r) >= c_1r^{3-s}, and int_eta^{1/2} r^{2(3-s)+s-3}dr/r = int_eta^{1/2} r^{3-s}dr/r -> infinity for eta -> 0. This is a contradiction. QED

*The mechanism.* For a plane the left side of (2.1) is infinite exactly if sigma >= m. For a nice measure it is finite, and then bounded uniformly. So S4 holds for every s in (m,m+1) for which (P) is available with some kappa < 2(s-m), i.e. sigma > m.

## 3. A short proof in the range d <= 11 or s >= d-3

(Sections 4-9 do not need this section, except items 1-3 and 6 of the proof of (b).)

(P') : d <= 11 or s >= d-3. Under (P') the bound (2.1) holds for every kappa in (0,2) with s-kappa > 1 and s-kappa/2 not an integer.

**Theorem 3.1.** Let s in (3,d-1) be not an integer and let (P') hold. (a) S4 holds for s (with m = floor(s)). (b) If mu != 0 is nice and reflectionless in R^d, then R^{-g}mu(B(0,R)) -> infinity for every g < (2s-1)/3.
So S1 is proved for d <= 11 (for 4 < s < 5, s >= d-3 implies d <= 7), S4 for 4 < s < 5 and d <= 11, and the non-integer part of S3 for d <= 11 and for s >= d-3.

*Proof of (a).* Section 2 with m in place of 3 and kappa in (0,2(s-m)), sigma = s-kappa/2 in (m,s): the exponent of r at the end is 2(m-s)+kappa = 2(m-sigma) < 0.

*Proof of (b).* This is [H2, Sections 1-3] with k = ceil(s). I list what is used and what changes.
1. *Local energy* [H2, Cor. 1.2]: int int_{B(p,R)^2}|x-y|^{1-s}dmu dmu <= CR^{s+1}G(p,R)^2. Its proof uses only (2.1) for one kappa < 2.
2. *Small gain* [H2, Theorem S3]: theta(p,r) <= C(R/r)^{1-beta}G(p,R), beta > 0. For s < 5 nothing changes. For s > 5 only [H2, Lemma 2.1] has to be replaced (it needs s <= 5), in the proof of [H2, Prop. 2.2]. Use X(x) = |x-p|^{1-s}(x-p) and a cut-off psi that is 1 on B(p,R/2) minus B(p,2rho), 0 on B(p,rho) and off B(p,R). By R2-S1 (range s >= d-3 or d <= 15) for nu = psi mu,
 (1/2)int int K(x-y).(X(x)-X(y))dnu dnu >= c int_0^infinity(nu(B(p,r))r^{1-s})^2dr/r.
 The terms at |x-p| ~ R are estimated as in [H2]. The new terms at the inner cut-off are at most C rho^{2-s}mu(B(p,4rho))sup_x{rho^{-1}int_{|x-y|<rho}|x-y|^{1-s}dmu(y)+int_{rho<|x-y|<8R}|x-y|^{-s}dmu(y)} (x in B(p,4rho)) plus C mu(B(p,2rho))int_{4rho<|x-p|<R}|x-p|^{2-2s}dmu(x) (x outside, y in B(p,2rho)), together <= C_mu rho^2(1+log(R/rho)), because mu is nice; they tend to 0 for rho -> 0. So [H2, Prop. 2.2] holds with the same constant structure, and (a), (b) of the proof of Theorem S3 in [H2] do not change.
3. [H2, (3.1), Lemma 3.1, (3.2)] (field bound and thinness: supp mu near 0 lies in the C(t^2+|x|^2)/T-neighbourhood of a k-dimensional subspace, k = ceil(s) <= d-1) use only 1, 2, mass bounds and (k-s)/(k+1) > 0.
4. [H2, Prop. 3.2] (from one exponent to all, on R^k, any k >= 2) needs (L2)_{-kappa_1} for one kappa_1 in (0,2) with s-kappa_1/2 > k-1 and s-kappa_1 > 1. It works in R^{k+1}, where (P) holds because s > (k+1)-3.
5. [H2, Prop. 3.3] (theta(0,r) <= T^{delta'}at for wT^{delta'} <= r <= t): the only place where 3 < s < 4 was used is the choice kappa_1 = s-3. Now take kappa_1 in (0,2(s-k+1)), kappa_1 < 1; then s-kappa_1/2 > k-1, and (2.1) for kappa = kappa_1 (this needs (P')) gives (L2)_{-kappa_1} for the blow-up limit on R^k. By 4 the limit is 0, a contradiction.
6. [H2, Theorem S1, 3.5]: Cases A and B do not change; in Case A one needs (s-1+beta)(3-2beta)-(2s-1-beta(s-1)) = (s-2)+beta(4-s)-2beta^2 > 0, which is true for small beta (beta may be decreased). QED

## 4. Small gain and flatness

From now on s in (3,d-1) is not an integer, m = floor(s), k = m+1 <= d-1, alpha = s+1-m in (1,2), and
 (R) s < 5, or s >= d-3, or d <= 15.
[P] = paper/reflectionless-growth-all-radii/main.tex, [Ref] = constructor_A.md (as quoted in H2 and R3), [R3] = EX/n055_R3_blind_reconstruction.md. theta(p,r) = r^{-s}mu(B(p,r)), G(p,R) = int_R^infinity theta(p,r)(R/r)dr/r. Lip_0 = Lipschitz with compact support.

**4.1. Small gain.** Under (R) there are beta in (0,1) and C, depending only on d, s, such that for every nice reflectionless mu, p in R^d, R > 0:
(SG) theta(p,r) <= C(R/r)^{1-beta}G(p,R), 0 < r <= R;
(4.1) (1/2)int int_{B(p,4R)^2}K(x-y).(Y(x)-Y(y))dmu dmu + int F.Y dmu = 0 for Lipschitz Y with supp Y in B(p,2R), |F| <= C(1+q)G(p,R) on B(p,2R), q = R^sG(p,R)/mu(B(p,R)).
*Proof.* s < 5: [H2, Theorem S3 and (2.1)], all d (there |S_R| <= C(R^sG^2/mu(B(p,R))+G)). s > 5 and (P'): Section 3, proof of (b), 1 and 2. The remaining case is s > 5, 12 <= d <= 15, s < d-3. The multipliers for the orders (s-b,s) are positive with the bounds (3.6) of [Ref], if b < 2 is close to 2: [R3, 3.1(a)], case d <= 19; that s is an integer is not used there. Take such a b with s-b/2 not an integer. Then [H2, Prop. 1.1] holds with kappa = b, hence [H2, Cor. 1.2] (it needs only kappa < 2) and (4.1); and (SG) follows as in Section 3, (b) 2, since R2-S1 holds for d <= 15. QED

**4.2. Flatness.** Let vt(y) = (1+|y|^2)^{-(s+1)/2}, M(lambda;x,r) = int vt((y-x)/r)dlambda(y). M(lambda;x,Lr) <= L^{s+1}M(lambda;x,r) for L >= 1, and M(mu;x,r) is comparable with r^sG(x,r). So (SG) gives
(4.2) mu(B(p,rho)) <= C(r/rho)^{1-beta}(rho/r)^sM(mu;x,r) for |p-x| <= r, 0 < rho <= r.
Let d_w be a metric for vague convergence on the compact set {lambda >= 0: int vt dlambda <= 1}, c_0 = (int_L vt dH^m)^{-1} (L a linear m-plane), lambda^{[x,r]}(E) = lambda(x+rE)/M(lambda;x,r), and
 D(lambda;x,r) = min_L d_w(lambda^{[x,r]}, c_0H^m|_L), L linear m-planes.
(F1) *There is a function omega(delta) -> 0 (delta -> 0) such that D(lambda;x,r) <= delta, |x'-x| <= delta r, 1/8 <= t <= 8 imply |M(lambda;x',tr)/M(lambda;x,r)-t^m| <= omega(delta), D(lambda;x',tr) <= omega(delta), lambda(B(x,r)) >= (c-omega(delta))M(lambda;x,r).* Otherwise there are lambda_i with int vt dlambda_i = 1, lambda_i -> c_0H^m|_L, x_i' -> 0, t_i -> t, for which one of these fails. As int vt dlambda_i = 1 = c_0 int_L vt dH^m, no mass is lost: int_{|y|>R'}vt dlambda_i is small for large R', uniformly in i. So M(lambda_i;x_i',t_i) -> c_0 int_L vt(y/t)dH^m = t^m, and all three hold in the limit.
(F2) *If lambda_i -> lambda != 0 vaguely and int_{|y|>R'}vt dlambda_i -> 0 for R' -> infinity uniformly in i, then M(lambda_i;x,r) -> M(lambda;x,r) and D(lambda_i;x,r) -> D(lambda;x,r), locally uniformly in x in R^d, r > 0.* (Clear.)

## 5. Flat at all large scales implies planar

Let 0 < eta <= (s-m)/8. **Class L(C_2,eta):** measures lambda != 0 on R^d with
(5.1) M(lambda;0,R') <= C_2(R'/R)^{m+eta}M(lambda;0,R) for R' >= R >= 1;
(5.2) lambda(B(p,r)) <= C_2(R/r)^{1-beta}(r/R)^sM(lambda;0,R) for |p| <= R, 0 < r <= R, R >= 1;
(5.3) (L3): int int K(x-y).(X(x)-X(y))dlambda dlambda = 0 for all X in Lip_0(R^d;R^d).
(The integral converges absolutely: near the diagonal by (5.2), at infinity since int |y|^{-s} is finite for |y| > 1 by (5.1).) If lambda is in the class, so is lambda(R.), R >= 1.

**Lemma 5.1 (Liouville).** Let 0 < a < 2, g in L^1_loc(R^m), int_{B(0,rho)}|g| <= C rho^{m+tau} for rho >= 1, tau < a, and int g(-Delta)^{a/2}phi = 0 for all phi in C_c^infinity. Then g is a polynomial of degree <= tau. *Proof.* We may mollify g. By the Poisson formula for balls |D^jg(x)| <= C_jR^{-j}{mean of |g| over B(x,R) + R^a int_{|y-x|>R}|g(y)||y-x|^{-m-a}dy} <= C_{j,x}R^{tau-j}. Let R -> infinity for j > tau. QED

**Proposition 5.2.** There is delta_1 = delta_1(d,s,beta,C_2,eta) > 0: if lambda is in L(C_2,eta) and D(lambda;0,R) <= delta_1 for all large R, then supp lambda is contained in an affine m-plane.

*Proof. Setting.* (5.3) for X = phi e, e a constant vector, gives for every affine function l
(5.4) int int (l(x)-l(y))(phi(x)-phi(y))|x-y|^{-s-1}dlambda dlambda = 0, phi in Lip_0(R^d).
If the claim is false there are lambda_i, not planar, with D(lambda_i;0,R) <= delta_i for R >= R_0(i), delta_i -> 0. Let N_i(R)^2 = min_L int_{B(0,R)}dist(x,L)^2dlambda_i/(R^2lambda_i(B(0,R))), L affine m-planes. By (F1) sup_{R>=R_0(i)}N_i(R) -> 0, and N_i(R) > 0 for large R. Fix gamma in (0,(s-m)/4). Taking an almost maximal value of R^{-gamma}N_i(R) we find R_i >= R_0(i) with N_i := N_i(R_i) > 0 and N_i(rho R_i) <= 2rho^gamma N_i for rho >= 1. Let sigma_i = lambda_i(R_i.)/lambda_i(B(0,R_i)); for a subsequence sigma_i -> cH^m|_P, P a linear m-plane, c > 0. By (5.1), (5.2), with constants independent of i,
(5.5) sigma_i(B(0,rho)) <= C rho^{m+eta} (rho >= 1), sup_x int_{|x-y|<tau}|x-y|^{1-s}dsigma_i(y) <= C_rho tau^beta for |x| <= rho, tau <= 1.
Let L_i be the optimal plane for sigma_i in B(0,1), l_i^1,...,l_i^{d-m} orthonormal affine functions that vanish on L_i, h_i = l_i^a/N_i (a fixed). Consecutive optimal planes in B(0,2^j), B(0,2^{j+1}) differ on B(0,2^j) by at most C2^jN_i(2^{j+1}R_i), because sigma_i has mass >= c2^{jm} near m+1 points of B(0,2^j) in general position. Summation gives
(5.6) int_{B(0,rho)}h_i^2dsigma_i <= C rho^{m+2+2gamma+eta}, rho >= 1.
*(a) Energy.* Let psi be a cut-off, psi = 1 on B(0,rho), psi = 0 off B(0,2rho). (5.4) for l = l_i^a and phi = psi^2h_i, and the identity (h-h')(psi^2h-psi'^2h') = (psi h-psi'h')^2-hh'(psi-psi')^2 give
 int int (psi h_i-psi'h_i')^2|x-y|^{-s-1}dsigma_idsigma_i = int int h_ih_i'(psi-psi')^2|x-y|^{-s-1}dsigma_idsigma_i <= C_rho.
For |x-y| <= 1 use |hh'| <= (h^2+h'^2)/2, (psi-psi')^2 <= C|x-y|^2, (5.5), (5.6). For x in B(0,2rho) and |y| ~ 2^j large, by Cauchy-Schwarz int_{|y|~2^j}|h_i||y|^{-s-1}dsigma_i <= C2^{j(m+gamma+eta-s)}, a convergent sum.
*(b) No outliers.* For fixed tau in (0,1): int_{B(0,1), |l_i|>=tau}l_i^2dsigma_i = o(N_i^2), l_i = l_i^a. Let O = {x in B(0,4): |l_i(x)| >= tau/4}. Then sigma_i(O) -> 0, because sigma_i -> cH^m|_P and L_i -> P. Let zeta(t) = t chi_0(|t|/tau), chi_0 smooth, non-decreasing, 0 on [0,1/2], 1 on [1,infinity); zeta is non-decreasing and Lipschitz. Let psi be a cut-off, 1 on B(0,1), 0 off B(0,2), and phi = psi^2zeta(l_i) in (5.4). phi(x) != 0 implies x in O and |l_i(x)| >= tau/2. We split the domain of integration (l = l_i(x), l' = l_i(y)):
 - x in O, y in B(0,4)\O (and the symmetric part): phi(y) = 0, |l'| <= |l|/2, so the integrand is >= (1/2)psi^2 l zeta(l)|x-y|^{-s-1} >= 0. As sigma_i(B(0,4)\O) >= c, this part is >= c int_{B(0,1),|l_i|>=tau}l_i^2dsigma_i.
 - x, y in O: (l-l')(psi^2zeta-psi'^2zeta') = (1/2)(psi^2+psi'^2)(l-l')(zeta-zeta')+(1/2)(l-l')(zeta+zeta')(psi^2-psi'^2) >= -C|x-y|^2(|l|+|l'|). So this part is >= -C int_O|l_i|dsigma_i . sup_{x in O}int_O|x-y|^{1-s}dsigma_i(y). The supremum tends to 0, since sigma_i(O) -> 0 and (5.5) holds; and int_O|l_i|dsigma_i <= (4/tau)int_{B(0,4)}l_i^2dsigma_i <= C_tau N_i^2.
 - x in O, |y| >= 4 (and the symmetric part): (l-l')phi(x) >= -|l'||phi(x)|, so this part is >= -C int_O|l_i|dsigma_i . int_{|y|>=4}|l_i(y)||y|^{-s-1}dsigma_i(y) >= -C_tau N_i^2.N_i.
The sum is 0. This proves the claim.
*(c) The limit is affine.* By (5.6) h_isigma_i -> hcH^m|_P weakly (subsequence), h in L^2_loc(P). In (5.4) with l = l_i^a, divided by N_i, and phi in C_c^infinity: the part |x-y| < tau is at most (energy)^{1/2}(C int int_{|x-y|<tau}|x-y|^{1-s})^{1/2} <= C tau^{beta/2} by (a) and (5.5); the part of large |y| is small by (5.6); the rest converges. So int int_{P x P}(h(u)-h(u'))(phi(u)-phi(u'))|u-u'|^{-m-alpha}du du' = 0 [s+1 = m+alpha], and int_{B(0,rho)}|h| <= C rho^{m+1+gamma+eta/2} with 1+gamma+eta/2 < alpha. By Lemma 5.1 h is affine; we extend h to R^d by h(x) = h(pi_Px).
*(d) Strong convergence.* Claim: int_{B(0,1)}|h_i-h|^2dsigma_i -> 0. Let r > 0 be small and fixed and let <f>_r(x) be the mean of f with respect to the measure f_r((x-y)/r)dsigma_i(y), f_r a fixed smooth bump on B(0,1), f_r = 1 on B(0,3/4). If |x| <= 1 and dist(x,P) <= r/4, the mass of the bump is >= cr^m for large i, so |h_i(x)-<h_i>_r(x)|^2 <= Cr^{-m}int_{B(x,r)}|h_i(x)-h_i(y)|^2dsigma_i(y) <= Cr^alpha int_{B(x,r)}|h_i(x)-h_i(y)|^2|x-y|^{-s-1}dsigma_i(y), and by (a) the integral over these x is <= Cr^alpha. For i -> infinity <h_i>_r converges, uniformly for these x, to the mean of h over P with the same bump, and this differs from h(x) by at most Cr. The points of B(0,1) with dist(x,P) > r/4 satisfy max_a|l_i^a(x)| >= c r for large i; by (b) (for all a; where |l_i^a| >= tau, use |l_i^{a'}| <= 2 <= (2/tau)|l_i^a|) the integral of |h_i|^2 over them tends to 0, and their mass too. Let i -> infinity, then r -> 0.
*(e) End.* Let h^a be the limits for a = 1,...,d-m. The set L' = {x: l_i^a(x) = N_ih^a(x), a = 1,...,d-m} is an affine m-plane for large i, and dist(x,L')^2 <= C Sum_a|l_i^a(x)-N_ih^a(x)|^2. So by (d) int_{B(0,1)}dist(x,L')^2dsigma_i = o(N_i^2). But by the choice of L_i the minimum over all planes is N_i^2sigma_i(B(0,1)) = N_i^2, a contradiction. QED

## 6. Regularity on R^m for orders above the dimension

In this section all measures live on R^m, m >= 3, m < s < m+1. **Class N(C_1):** measures nu on R^m with (L3) for X in Lip_0(R^m;R^m) and
(6.1) nu(B(p,r)) <= C_1(rho/r)^{1-beta}(r/rho)^s rho^{m+eta} for |p| <= rho, 0 < r <= rho, rho >= 1, eta <= (s-m)/8.
With a' = s-m-eta > 0 this is (L1) of [H2, Section 3] with A = 1-beta; the class is closed under nu -> rho^{-m-eta}nu(rho .), rho >= 1. "C" depends only on m, s, beta, eta, C_1 (uniform for the class).
chi: cut-off, chi = 1 on B(0,1), chi = 0 off B(0,2); omega = chi nu; f_t = p_t*f (heat kernel p_t).

**Theorem 6.1.** There are kappa_* = kappa_*(m,s) in (0,1/8] and C = C(class) with ||grad omega_t||_{L^3(R^m)} <= C t^{-1/2+kappa_*/6} for 0 < t <= 1, all nu in N(C_1). Hence nu = n dx in B(0,1) with ||n||_{L^3(B(0,1))} <= C, and the set of these n is precompact in L^3(B(0,1)).
(The last sentence: ||omega_t-omega_t'||_3 <= C int_t'^t u^{-1/2}||grad omega_{u/2}||_3du <= C t^{kappa_*/6} for t' < t. By scaling the same holds on every ball, with constants that depend on the ball.)

The proof is that of [P, Section 5] and [R3, Section 2] for a different range of orders; the pair of orders is
 (s_1,s), s_1 = 2m-s+kappa', 0 < kappa' <= kappa_0 := min(1/8,(s-m)/2); so m-1 < s_1 < m < s, and (s_1+s)/2 = m+kappa'/2.
Notation: V[q] = K_s*q, W[q] = K_{s_1}*q (principal values), G(t) = ||grad omega_t||_3 (non-increasing), b(t) = t^{(1-kappa'/3)/2}G(t), T(q) = int V[q].W[q]q dx, I[q] = int_0^infinity t^{(3-kappa')/2}||grad q_t||_3^3dt/t.

**6.2. Step 1: exponents below m.** *For every zeta in (0,1): ||omega_t||_3 + ||(chi_{16}nu)_t||_3 <= C_zeta t^{-zeta} and G(t) <= C_zeta t^{-1/2-zeta} for 0 < t <= 1.* (chi_{16} = chi(./16).)
*Proof.* Let Phi(r) = int (r^{-s}omega(B(x,r)))^2domega(x). Claim: int_0^1Phi(r)r^{2(s-m)+zeta'}dr/r <= C_{zeta'} for every zeta' > 0. By (6.1) Phi(r) <= Cr^{-2(1-beta)}; so int_0^1Phi(r)r^{kappa_1}dr/r <= C for kappa_1 = 2-beta, that is for the exponent sigma_1 = s-kappa_1/2 = s-1+beta/2 > m-1. If sigma_1 >= m, the claim is clear. Otherwise we raise the exponent from sigma_1 to m-zeta'/2 by [H2, proof of Prop. 3.2] with the dimension m in place of k. That proof (coercivity (3.3), external term, induction with small steps) uses for e in [-kappa_1,-2(s-m)-zeta'] only: the pairs of orders (s-|e|,s) in R^{m+1}, where s < m+1, s-|e| >= s-2+beta > 1 and (P) holds since s >= (m+1)-3; that sigma = s+e/2 stays in a compact part [sigma_1,m-zeta'/2] of (m-1,m); (L1), (L3), and the bound for the start exponent; and that the class is closed under scaling. The relation s < k is used there only at the end (Claim 2).
Since omega(B(y,t)) is monotone in t, the claim gives int (r^{-m}omega(B(y,r)))^2domega(y) = r^{2(s-m)}Phi(r) <= C r^{-zeta'} for r <= 2. Hence int omega_t^3dx = int int p_t(x-y)omega_t(x)^2dx domega(y) <= C Sum_{l>=0}e^{-c4^l}4^{lm}int ((2^l t^{1/2})^{-m}omega(B(y,2^lt^{1/2})))^2domega(y) <= C t^{-zeta'/2}. The same for chi_{16}nu by scaling. G(t) <= Ct^{-1/2}||omega_{t/2}||_3. QED

**6.3. Step 2: positivity.** For v in the Schwartz space S(R^m), real, let w = (1-s)^{-1}|.|^{1-s}*v (so grad w = V[v]) and
 Q_x(v) = int [(y-x).grad w(y)-(1-(s-s_1)/2)(w(y)-w(x))]|y-x|^{-s_1-1}v(y)dy.
**Lemma 6.2.** (i) Q_x(v) = Qt_x(v)+v(x)I_x(v), where Qt_x(v) is the same integral with v(y)-v(x) in place of the last factor v(y), and I_x(v) = c_8 int (v(x)-v(y))|x-y|^{-m-kappa'}dy, c_8 >= c kappa'^2 > 0.
(ii) Qt_x(v) >= 0; and if phi in C_c^infinity(0,infinity), int_0^infinity phi(r)r^{m+kappa'/2-1}dr = 0, and Y is a spherical harmonic, then int_0^infinity|r^{-m}int phi(|y-x|/r)Y((y-x)/|y-x|)(v(y)-v(x))dy|^2r^{-kappa'}dr/r <= C_{phi,Y}Qt_x(v), uniformly for kappa' in (0,kappa_0].
(iii) With P_x(v) := Qt_x(v)+c_8 int (v(x)-v(y))^2|x-y|^{-m-kappa'}dy >= 0:
(6.2) int V[v].W[v]v dx = int P_x(v)v(x)dx, (6.3) int V[v].W[v]dx = int P_x(v)dx.
(iv) T(q) >= c_7I[q] for 0 <= q in S(R^m), with c_7 = c_7(m,s) > 0 independent of kappa' in (0,kappa_0].
*Proof.* (i) The integral converges absolutely, as the bracket is O(|y-x|) and s_1 < m. I_x(v) is the integral with last factor 1; it converges also at infinity, as s_1+1 > m. Let wb(r) be the mean of w(y)-w(x) over |y-x| = r; wb = O(r^2) at 0, bounded. Integration by parts (m-1 < s_1 < m) gives
 I_x = |S^{m-1}| int_0^infinity [r wb'-(1-(s-s_1)/2)wb]r^{m-s_1-2}dr = |S^{m-1}|((s+s_1)/2-m)int_0^infinity wb r^{m-s_1-2}dr = (kappa'/2) int (w(y)-w(x))|y-x|^{-s_1-1}dy.
The last integral is a negative multiple of (-Delta)^{(s_1+1-m)/2}w(x), and w is a negative multiple of (-Delta)^{-(m+1-s)/2}v. The orders add up to kappa'/2, so I_x = c kappa'(-Delta)^{kappa'/2}v(x), c > 0, and the singular integral for (-Delta)^{kappa'/2} has a constant >= c kappa'.
(ii) This is Steps 2 and 3 of the proof of [P, Prop. p:pos] with (s_1,s) in place of (s,s') there: since s > m, the integrals of |y-z|^{1-s}-|z|^{1-s} and K_s(y-z) over |z| < R' tend to 0, so Qt_0(v) = int int Theta(y,z)(v(y)-v(0))(v(z)-v(0))dydz with the symmetric kernel written there. Its majorant is integrable because s_1 < m and s-1 < m; over {l <= |y|+|z| <= 2l} the integral is <= C l^{-kappa'}, and |v(y)-v(0)| <= C min(1,|y|), so the double integral converges absolutely. Then one applies [Ref, Theorem 4, (3.7)] in R^{m+1} to thickenings; the orders (s_1,s) are admissible there: 1 < s_1, s < m+1, 0 < s-s_1 < 2, and (P) holds since s >= (m+1)-3. The parameters (s_1,s-s_1) stay in a compact part of the admissible set; the proof of (3.6) in [Ref, 3.4] uses only continuity in the parameters and that a_0 = -1/2+(s-s_1)/4 stays in a compact part of (-1,0); so the constants are uniform.
(iii) The second term of the bracket gives 0 in int Q_x(v)v(x)dx (antisymmetry), and int (y-x)|y-x|^{-s_1-1}v(x)dx = W[v](y). So int Q_x(v)v dx = int V[v].W[v]v dx. Insert (i) and symmetrize: int v^2I_x(v)dx = (c_8/2)int int (v(x)+v(y))(v(x)-v(y))^2|x-y|^{-m-kappa'}. This is (6.2). Both sides are cubic in v; the derivative in the direction z is, with the polar form P_x(v,z),
(6.4) int V[v].W[v]z dx + int (V[v].W[z]+V[z].W[v])v dx = int P_x(v)z dx + 2 int P_x(v,z)v dx, v, z in S(R^m).
Let z = z_R = zeta(./R), zeta an even radially decreasing cut-off, R -> infinity. |V[z_R]| <= CR^{m-s} -> 0; |W[z_R](x)| = R^{m-s_1}|W[zeta](x/R)| <= CR^{m-s_1-1}|x| -> 0, since W[zeta] is odd; |P_x(v,z_R)| <= (P_x(v)P_x(z_R))^{1/2} and P_x(z_R) = R^{-kappa'}P_{x/R}(zeta) -> 0. So (6.4) becomes (6.3).
(iv) By (6.2), T(q) = int Qt_x(q)q dx+(c_8/2)int int (q(x)^2-q(y)^2)(q(x)-q(y))|x-y|^{-m-kappa'}, c_8 >= c kappa'^2. This is [P, (eq:pos)], and (ii) is [P, (eq:sfq)]. The proof of [P, Prop. p:coer] for 0 < kappa' <= 1/4 (with [P, Lemma l:flat], in which s does not occur) now applies word for word. QED

**6.4. Step 3: the commutator.** Let v be a signed measure with compact support, |v|(B(x,r)) <= C r^{s-1+beta}; let om = v or om = 1+v (1 = Lebesgue measure). Put V.[Y] = Sum_jK_s^{(j)}*Y_j and
 <VV,Y> = (1/2)int int K_s(x-y).(Y(x)-Y(y))dv dv, and for om = 1+v add -int V.[Y]dv. (Formally <VV,Y> = int Y.V[v]dom; note V[1] = 0.)
As V[v_u] = V[v]_u, d/du e^{(t-u)Delta}(om_uV[v_u]) = -2e^{(t-u)Delta}(d_iv_u d_iV[v_u]) (sum over i). Integration over (delta,t) and delta -> 0 (|x-y|^{1-s} is uniformly integrable near the diagonal for |v_delta| x |v_delta|) give for bounded smooth fields X with bounded derivatives (for om = 1+v also |X(x)| <= C(1+|x|)^{-s_1})
(6.5) int om_tV[v_t].X dx = <VV,e^{t Delta}X> - 2 int_0^t int (d_iv_u d_iV[v_u]).e^{(t-u)Delta}X dx du.
For a field Z let B_Z(f_1,f_2) = (1/2)int int K_s(x-y).(Z(x)-Z(y))f_1(x)f_2(y)dxdy; it is symmetric, and int (d_iv_ud_iV[v_u]).Z dx = Sum_iB_Z(d_iv_u,d_iv_u).
**Lemma 6.3.** Let y_1, y_2 > 0, f_1 = d_lG_l, ||f_1||_3 <= A_1, ||G||_3 <= y_1^{1/2}A_1, ||f_2||_3 <= A_2, ||Z||_3 <= A_3, ||grad Z||_3 <= y_2^{-1/2}A_3. Then
 |B_Z(f_1,f_2)| <= C(m,s) y_2^{-(s-m)/2}min{1,(y_1/y_2)^{(m+1-s)/2}}A_1A_2A_3.
*Proof.* ||Z-Z(.+z)||_3 <= min(2,|z|y_2^{-1/2})A_3 and int |z|^{-s}min(2,|z|y_2^{-1/2})dz = Cy_2^{-(s-m)/2} (s-1 < m < s). This is the bound without gain. Let y_1 < y_2. Write 2B_Z = int int K_s(-z).(Z(x)-Z(x+z))f_2(x)f_1(x+z)dxdz and cut at |z| ~ y_1^{1/2} smoothly. |z| <= 2y_1^{1/2}: at most int_{|z|<=2y_1^{1/2}}|z|^{1-s}dz y_2^{-1/2}A_1A_2A_3 = Cy_1^{(m+1-s)/2}y_2^{-1/2}A_1A_2A_3. |z| >= y_1^{1/2}: f_1(x+z) = d_{z_l}G_l(x+z); integrate by parts in z. The derivative of the kernel gives |z|^{-s-1}|z|y_2^{-1/2}, the derivative of Z gives |z|^{-s}|grad Z(x+z)|; so this part is at most C int_{|z|>=y_1^{1/2}}|z|^{-s}dz y_2^{-1/2}y_1^{1/2}A_1A_2A_3 = Cy_1^{(m+1-s)/2}y_2^{-1/2}A_1A_2A_3. And y_1^{(m+1-s)/2}y_2^{-1/2} = y_2^{-(s-m)/2}(y_1/y_2)^{(m+1-s)/2}. QED
**Lemma 6.4.** There are C_8, c_9 > 0, depending only on m, s, such that for all kappa' in (0,kappa_0], t > 0 and X = W[v_t] the last term of (6.5) is at most
 C_8Theta(t), Theta(t) = int_0^infinity min(y/t,t/y)^{c_9}b(y)^3dy/y, b(y) = y^{(1-kappa'/3)/2}G(y), G(y) = ||grad v_y||_3.
*Proof.* e^{(t-u)Delta}X = W[v_{2t-u}] = -c_4 int_0^infinity z^{a-1}grad v_{2t-u+z}dz, a = (m+1-s_1)/2 in (0,1). The field Z = grad v_{y_2}, y_2 = 2t-u+z >= t, satisfies the hypothesis of Lemma 6.3 with A_3 = CG(y_2/2). Write d_iv_u = Sum_{j>=0}f_{2^ju}, f_y = d_i(v_y-v_{2y}) = -d_l int_y^{2y}d_id_lv_{y'}dy'; so ||f_y||_3 <= CG(y/2), f_y = d_lG_l, ||G_l||_3 <= Cy^{1/2}G(y/2). By Lemma 6.3 and symmetry, with y_1 = 2^ju, y_1' = 2^iy_1 (i, j >= 0), g(r) = min(1,r^{(m+1-s)/2}), the last term of (6.5) is at most
 C Sum_{i,j} int_0^t du int_0^infinity dz z^{a-1} y_2^{-(s-m)/2}g(y_1/y_2)G(y_1/2)G(y_1'/2)G(y_2/2).
The function of y_2 in the integral is non-increasing, so we may replace y_2 by t+z and then int_0^infinity z^{a-1}(...)dz by C int_{t/2}^infinity y_2^a(...)dy_2/y_2. Since a-(s-m)/2 = (1-kappa')/2 and G(y) = y^{-1/2+kappa'/6}b(y), the powers are
 u y_2^{(1-kappa')/2}(y_1y_1'y_2)^{-1/2+kappa'/6} = 2^{-j}2^{-i(1/2-kappa'/6)}(y_1/y_2)^{kappa'/3}.
So we have to bound C Sum_{i,j}2^{-j-i/3} int int_{y_1<=2^jt, y_2>=t/2}(y_1/y_2)^{kappa'/3}g(y_1/y_2)b(y_1/2)b(y_1'/2)b(y_2/2)dy_1/y_1 dy_2/y_2. Let c' = (m+1-s)/2 < 1/2. The weight (y_1/y_2)^{kappa'/3}g is <= (y_1/y_2)^{c'} for y_1 <= y_2 and <= 2^{(j+1)/24} for y_2 < y_1 <= 2^jt. Use b b'b'' <= b^3+b'^3+b''^3 and integrate over the other variables:
 weight of b(y_1/2)^3: <= C(y_1/t)^{c'} for y_1 <= t; for y_1 > t only 2^j >= y_1/t occur, so <= C(t/y_1)^{1/2}.
 weight of b(y_1'/2)^3: Sum_i2^{-i/3} times the previous weight at 2^{-i}y_1', at most C min(y_1'/t,t/y_1')^{c''}, 0 < c'' < min(c',1/3).
 weight of b(y_2/2)^3, y_2 >= t/2: <= C Sum_j2^{-j}min(1,2^jt/y_2)^{c'}+C Sum_{2^j>=y_2/t}2^{-j}2^{(j+1)/24}(1+j) <= C(t/y_2)^{c'}.
No constant depends on kappa'. QED
(If one uses ||grad V[v_u]||_3 as in [P, Lemma l:comm], the integral diverges for s > m; the antisymmetry in Lemma 6.3 is needed.)

**6.5. Step 4: the boundary term.** Let v = om = omega = chi nu, nu in N(C_1). *Then |<VV,W[omega_{2t}]>| <= C_12 for 0 < t <= 1, kappa' in (0,kappa_0], C_12 = C_12(class).*
*Proof.* Fix zeta = (m+1-s)/40 in 6.2. (a) (L3) for chi^2X and the identity chi chi'(X-X')-chi^2X+chi'^2X' = -(chi-chi')(chi X+chi'X') give <VV,X> = int X.V^chi domega, V^chi(x) = int K_s(x-y)(chi(y)-chi(x))dnu(y). V^chi is bounded and continuous (int_{|x-y|<r}|x-y|^{1-s}dnu(y) <= Cr^beta, and int_{|y|>1}|y|^{-s}dnu <= C), and O(|x|^{-s}) at infinity.
(b) *||grad(V^chi)_t||_3 <= C t^{-(s-m)/2-zeta}, 0 < t <= 1.* (V^chi)_t(x) = int k_t(x,y)dnu(y), k_t(x,y) = int p_t(x-z)K_s(z-y)(chi(y)-chi(z))dz. For |x| <= 4, |x-y| <= 12 we have |grad_xk_t(x,y)| <= C(t^{1/2}+|x-y|)^{-s} (for |x-y| <= 2t^{1/2} differentiate p_t, otherwise the second factor) <= C int_t^C u^{(m-s)/2}p_u(x-y)du/u. By 6.2 the L^3(B(0,4))-norm of this part is <= C int_t^C u^{(m-s)/2-zeta}du/u. The points |x-y| > 12 contribute O(1), and for |x| >= 4 |grad(V^chi)_t| <= C|x|^{-s-1} + a Gaussian term.
(c) *|int V^chi.grad omega_{2t}domega| <= C t^{-(s-m)/2-3zeta} for 0 < t <= 1, and <= C t^{-(m+1)/2} for t >= 1.* As for (6.5), (V^chi omega)_t = (V^chi)_t omega_t+2 int_0^t e^{(t-u)Delta}(d_i(V^chi)_u d_iomega_u)du. So the integral is
 -(1/2)int div(V^chi)_t omega_t^2dx + 2 int_0^t int (d_i(V^chi)_ud_iomega_u).grad omega_{2t-u}dxdu <= C||grad(V^chi)_t||_3||omega_t||_3^2+C G(t)int_0^t||grad(V^chi)_u||_3G(u)du.
By (b) and 6.2 the first term is <= Ct^{-(s-m)/2-3zeta}; the last integral is int_0^t u^{-(s-m)/2-1/2-2zeta}du, which converges since s-m < 1-4zeta, and we get the same bound. The case t >= 1 is clear.
(d) <VV,W[omega_{2t}]> = -c_4 int_0^infinity z^{a-1}(int V^chi.grad omega_{2t+z}domega)dz, a = (1+s-m-kappa')/2. By (c) this is bounded, because a-(s-m)/2-3zeta = (1-kappa')/2-3zeta > 0 and a < (m+1)/2. QED

**6.6. End of the proof of Theorem 6.1.** Let J(t) = int_t^infinity b(y)^3dy/y (b for v = omega). As I[omega_t] >= cJ(2t), Lemma 6.2 (iv), (6.5) with X = W[omega_t], Lemma 6.4 and 6.5 give for 0 < t <= 1
(6.6) J(2t) <= C_11Theta(t)+C_13, C_11 = C_11(m,s), C_13 = C_13(class), for every kappa' in (0,kappa_0].
Absorption [P, proof of Lemma l:reg]: there is g_0 = g_0(C_11,c_9) in (0,c_9/2) such that int_0^1y^{g_0}b(y)^3dy/y < infinity implies J(0) < infinity. (Otherwise J(2t) <= 2C_11Theta(t) for small t; multiply by t^{g_0}, integrate over t in (0,t_2); this gives 1/g_0 <= C C_11.) Now put kappa' = kappa_* := min(kappa_0,g_0). By 6.2 with small zeta, y^{g_0}b(y)^3 <= C_zeta y^{g_0-kappa_*/2-3zeta}, which is integrable at 0. So J(0) < infinity; then Theta(t) -> 0 for t -> 0, and (6.6) gives J(0) <= C_13. Since G is non-increasing, G(t) <= C t^{-1/2+kappa_*/6}. QED

## 7. Rigidity on R^m: nearly constant at large scales implies constant

**Theorem 7.1.** Let m >= 3, m < s < m+1, C_2 >= 1, 0 < eta <= (s-m)/8. There is delta_2 > 0 (depending on m, s, beta, C_2, eta) such that: if nu != 0 on R^m satisfies (L3), (5.1), (5.2) (for R^m in place of R^d) and nu^{[0,R]} is delta_2-close to c_0H^m|_{R^m} in d_w for all large R, then nu = cH^m with c > 0.

By (5.1), (5.2) the measures nu(R.)/M(nu;0,R), R >= 1, lie in N(C_1), C_1 = C_1(C_2). So nu has a density n in L^3_loc.

**7.1. A localized inequality.** Let nu = n dx be in N(C_1), u = n-1, rho >= 1, chi a smooth cut-off with chi = 1 on B(0,rho), 0 off B(0,2rho), v = chi u in L^3. Let kappa' = kappa_*/2 with kappa_* from Theorem 6.1 (for the ball B(0,2rho)); so with this v: b(y)^3 <= C y^{kappa_*/4} for y <= 1, and Theta(t) -> 0 for t -> 0. Let V^chi(x) = int K_s(x-y)(chi(y)-chi(x))u(y)dy.
**Proposition 7.2.** int int_{B(0,rho)^2}n(x)(n(x)-n(y))^2|x-y|^{-m-kappa'}dxdy <= C{||v||_2^2+int chi n|W[v]||V^chi|dx}, C = C(m,s,kappa',rho,chi).
*Proof. (a) A form of lower order.* For f in S(R^m) let DD(f) = int (V[f].W[f]-P_x(f))chi dx and ||f||_*^2 = int f^2(1+|x|)^{2m}dx (so ||f||_1 <= C||f||_*). *Claim: |DD(f)| <= C||f||_*^2.* By (6.4) with z = chi,
 DD(f) = 2 int P_x(f,chi)f dx - int fV[f].W[chi]dx - int fW[f].V[chi]dx.
 - int fV[f].Y dx with Y = W[chi] (bounded, bounded gradient) is (1/2)int int K_s(x-y).(Y(x)-Y(y))f(x)f(y); the kernel is <= C min(|x-y|^{1-s},|x-y|^{-s}), integrable since s-1 < m < s. So it is <= C||f||_2^2.
 - |W[f]| <= C N*|f|+C||f||_1, N = |.|^{-s_1}1_{|.|<=1} in L^1; V[chi] is bounded. So the third term is <= C||f||_*^2.
 - 2P_x(f,chi) = A_1+A_2+2c_8 int (f(x)-f(y))(chi(x)-chi(y))|x-y|^{-m-kappa'}dy, where (Lemma 6.2 (i), w_f = (1-s)^{-1}|.|^{1-s}*f, e_1 = 1-(s-s_1)/2)
 A_1(x) = int [(y-x).V[chi](y)-e_1(w_chi(y)-w_chi(x))]|y-x|^{-s_1-1}(f(y)-f(x))dy,
 A_2(x) = int [(y-x).grad w_f(y)-e_1(w_f(y)-w_f(x))]|y-x|^{-s_1-1}(chi(y)-chi(x))dy.
 The c_8-term has the integrable kernel C min(1,|x-y|)|x-y|^{-m-kappa'}. As |V[chi](y)| <= C(1+|y|)^{-s} and |w_chi(y)-w_chi(x)| <= C min(1,|x-y|), the kernel of A_1 is <= C{|x-y|^{-s_1}1_{|x-y|<=1}+|x-y|^{-s_1-1}1_{|x-y|>1}+(1+|y|)^{-s}}, integrable in y uniformly in x; so |int A_1f| <= C||f||_*^2. In A_2 integrate by parts, grad w_f(y) = grad_y(w_f(y)-w_f(x)): A_2(x) = int (w_f(y)-w_f(x))M(x,y)dy with |M| <= C{|x-y|^{-s_1}1_{|x-y|<=1}+|x-y|^{-s_1-1}1_{|x-y|>1}+|grad chi(y)|}. Since |w_f| <= C N'*|f|+C||f||_1, N' = |.|^{1-s}1_{|.|<=1} in L^1, also |int A_2f| <= C||f||_*^2. This proves the claim.
*(b) The field on supp nu.* For smooth Y with |Y|+|grad Y| <= C(1+|x|)^{-s_1} and om = 1+v:
(7.1) <VV,Y> = -int v V.[(1-chi)Y]dx + int chi nY.V^chi dx.
For smooth n (mollify: n^e, u^e = n^e-1, v^e = chi u^e) we have 1+v = (1-chi)+chi n and V[v] = chi V[u]+V^chi, so
 int (1+v)Y.V[v]dx = int (1-chi)Y.V[v]dx + int chi^2nY.V[u]dx + int chi nY.V^chi dx, and int chi^2nY.V[u]dx = (1/2)int int K_s(x-y).(X(x)-X(y))n(x)n(y)dxdy with X = chi^2Y (as V[1] = 0).
For e -> 0 every term converges (n in L^2_loc, |x-y|^{1-s} locally integrable, int_{|y|>1}|y|^{-s}n dy < infinity), and the last one tends to 0 by (L3).
*(c) The identity at time t.* v_t is in S(R^m). By (6.2), (6.3): int V[v_t].W[v_t](1+v_t)dx = int P_x(v_t)(1+v_t)dx. By (6.5) with X = W[v_t], (7.1) with Y = W[v_{2t}] and Lemma 6.4,
(7.2) int P_x(v_t)(1+v_t)dx = -int vV.[(1-chi)W[v_{2t}]]dx + int chi nW[v_{2t}].V^chi dx + O(Theta(t)).
Let f = W[v_t], so W[v_{2t}] = f_t. ||f||_2 <= C||v||_2 (the symbol of W is |xi|^{s_1-m} up to constants, 0 < m-s_1 < 1 < m/2, and ||v||_1 <= C||v||_2). Moreover int (1-chi)W[v_t].V[v_t]dx = -int vV.[((1-chi)f)_t]dx. So
 -int vV.[(1-chi)f_t]dx = int (1-chi)W[v_t].V[v_t]dx - int vV.[R_t]dx, R_t = (chi f)_t-chi f_t = int p_t(.-y)(chi(y)-chi(.))f(y)dy.
||R_t||_2 <= Ct^{1/2}||f||_2, ||grad R_t||_2 <= C||f||_2, and V. has order s-m in (0,1): ||V.[R_t]||_2 <= C||R_t||_2^{1-(s-m)}||grad R_t||_2^{s-m} <= Ct^{(m+1-s)/2}||v||_2. And by (6.3) int (1-chi)W[v_t].V[v_t]dx = int (1-chi)P_x(v_t)dx - DD(v_t). Insert this in (7.2). As 1+v_t-(1-chi) = chi+v_t = (chi n)_t+(chi-chi_t),
(7.3) int P_x(v_t)(chi n)_tdx = -DD(v_t)+int chi nW[v_{2t}].V^chi dx+int P_x(v_t)(chi_t-chi)dx+O(Theta(t))+O(t^{(m+1-s)/2}||v||_2^2).
*(d) t -> 0.* |chi_t-chi| <= Ct and int P_x(v_t)dx = int V[v_t].W[v_t]dx <= C int |xi|^{kappa'}|v_t^|^2 <= Ct^{-kappa'/2}||v||_2^2; so the third term tends to 0. |DD(v_t)| <= C||v_t||_*^2 <= C||v||_2^2. The second term converges to int chi nW[v].V^chi dx (n, v, V^chi in L^3_loc; the kernels |x|^{-s_1}, |x|^{1-s} are locally integrable). On the left P_x(v_t) >= c_8 int (v_t(x)-v_t(y))^2|x-y|^{-m-kappa'}dy; by Fatou's lemma (v_t -> v, (chi n)_t -> chi n a.e. for a sequence) the lower limit is at least c_8 int int chi n(x)(v(x)-v(y))^2|x-y|^{-m-kappa'}dxdy. On B(0,rho) chi = 1 and v(x)-v(y) = n(x)-n(y). QED

**7.2. Proof of Theorem 7.1: the normalized sequence.** Suppose that the theorem is false: there are nu_i with constants C_2, eta, not multiples of H^m, with nu_i^{[0,R]} delta_i-close to c_0H^m for R >= R_0(i), delta_i -> 0. By Theorem 6.1 (on all balls, uniformly) the densities of nu_i(R.)/M(nu_i;0,R), R >= 1, are precompact in L^3(B(0,rho)) for each rho; so for R >= R_0(i), i -> infinity, they converge to c_0 in L^3_loc, uniformly in R. Let e(nu,R)^2 = inf_{c>0} mean over B(0,R) of |n/c-1|^2. Then sup_{R>=R_0(i)}e(nu_i,R) -> 0, and e(nu_i,R) > 0 for large R. Fix gamma > 0 with 2gamma < s-m. As in Section 5 there is R_i >= R_0(i) with e_i := e(nu_i,R_i) > 0, e(nu_i,rho R_i) <= 2rho^gamma e_i for rho >= 1. We rescale by R_i and multiply by a constant such that the infimum for R = 1 is attained at c = 1; call the new densities n_i, u_i = n_i-1. So mean_{B(0,1)}u_i^2 = e_i^2, e_i -> 0, and n_i -> 1 in L^3_loc. Comparing the optimal constants for the radii 2^j and 2^{j+1} (their quotient is 1+O(e(nu_i,2^{j+1}R_i)), and e -> 0 uniformly) we get for large i
(7.4) int_{B(0,rho)}u_i^2dx <= C rho^{m+3gamma}e_i^2, rho >= 1; hence int_{|y|>1}|y|^{-s}|u_i|dy <= Ce_i (as 3gamma/2 < s-m).

**7.3. Uniform Sobolev bound.** *For every rho >= 1 and large i, H_i := n_i^{3/2}-1 satisfies*
(7.5) int_{B(0,rho)}H_i^2dx+int int_{B(0,rho)^2}(H_i(x)-H_i(y))^2|x-y|^{-m-kappa'}dxdy <= C_rho e_i^2.
*Proof.* Let L_i(r) = int_{B(0,r)}|u_i|^3; L_i(r) -> 0 for fixed r. As |a^{3/2}-b^{3/2}|^2 <= (9/4)max(a,b)(a-b)^2, Proposition 7.2 bounds the double integral E_i(rho) in (7.5) by C{e_i^2+J_i}, J_i = int chi n_i|W[v_i]||V_i^chi|. By (7.4), on B(0,2rho) both |W[v_i]| and |V_i^chi| are <= C N*(|u_i|1_{B(0,4rho)})+Ce_i with N(x) = |x|^{-m+a_0}1_{|x|<=8rho}, a_0 = min(m-s_1,m+1-s) > 0. By Young's inequality ||N*g||_3 <= C||g||_p for some p in [2,3), and ||g||_p <= ||g||_2^th ||g||_3^{1-th} with some th in (0,1]. With n_i = 1+u_i we get J_i <= C{e_i^2+e_i^{2th}L_i(4rho)^{1-2th/3}} (L_i(4rho) <= 1).
For t >= 0 we have |t-1|^3 <= C|t^{3/2}-1|^2 and |t^{3/2}-1| <= C(|t-1|+|t-1|^{3/2}). So L_i(rho) <= C int_{B(0,rho)}H_i^2, |mean of H_i| <= C(e_i+e_i^{3/2}), and by the Poincare inequality int_{B(0,rho)}H_i^2 <= C(E_i(rho)+e_i^2). Therefore
 L_i(rho)+E_i(rho) <= C{e_i^2+e_i^{2th}L_i(4rho)^{1-2th/3}}.
If L_i(4rho) <= Ce_i^a, 0 <= a <= 2, then L_i(rho) <= Ce_i^{a'}, a' = min(2,a+2th(1-a/3)), a' >= min(2,a+2th/3). We start with L_i(4^Nrho) <= 1, that is a = 0, and after N <= 1+3/th steps we have L_i(4rho) <= Ce_i^2, hence E_i(rho)+int_{B(0,rho)}H_i^2 <= Ce_i^2. QED

**7.4. End of the proof of Theorem 7.1.** By (7.5) H_i/e_i is bounded in H^{kappa'/2}(B(0,rho)), so precompact in L^2(B(0,rho)). Since u_i = (1+H_i)^{2/3}-1, we have |u_i-(2/3)H_i| <= C min(H_i^2,|H_i|) = C|H_i|min(|H_i|,1); H_i^2/e_i^2 is equi-integrable and H_i -> 0 in measure, so u_i/e_i-(2/3)H_i/e_i -> 0 in L^2(B(0,rho)). Hence, for a subsequence, g_i := u_i/e_i -> g in L^2_loc(R^m) strongly, and int_{B(0,rho)}|g| <= C rho^{m+3gamma/2} by (7.4).
*The equation.* Let X be in C_c^infinity(R^m;R^m). In (L3) for n_i = 1+u_i the part (1,1) is 0 (V[1] = 0), so with the notation of 6.4
 0 = -int u_iV.[X]dx+(1/2)int int K_s(x-y).(X(x)-X(y))u_i(x)u_i(y)dxdy.
Divide by e_i. The second term is e_i times a bounded number (near the diagonal |x-y|^{1-s} is locally integrable; far away use (7.4)). As V.[X] = O(|x|^{-s}) at infinity, int gV.[X]dx = 0. Take X = grad phi: V.[grad phi] = c(-Delta)^{alpha/2}phi, c != 0, alpha = s+1-m in (1,2). As 3gamma/2 < s-m < 1 < alpha, Lemma 5.1 shows that g is constant, g = c_1.
*Contradiction.* With the constant c = 1+e_ic_1: mean_{B(0,1)}|n_i/c-1|^2 = (1+e_ic_1)^{-2}e_i^2 mean_{B(0,1)}|g_i-c_1|^2 = o(e_i^2), but the infimum over c is e_i^2. So nu_i was a multiple of H^m. The constant is positive since nu != 0. QED

*Remark.* For s > m the constant density is a solution of (L3); so no Liouville theorem with conclusion 0 is possible on R^m. The coercive term c_8 int (v(x)-v(y))^2|x-y|^{-m-kappa'}dy in Lemma 6.2 vanishes for kappa' -> 0, that is when the exponent of the square function reaches m; the crossing of m in Section 6 is possible since C_11 in (6.6) does not depend on kappa'.

## 8. No planes: proof of S4

Let (R) of Section 4 hold (for S4 of the statement: 3 < s < 5, every d > s+1).

**Lemma 8.1.** There are delta_0 in (0,1) and a function omega_1(t) -> 0 (t -> 0), depending only on d, s, such that for every eps in (0,1) there is Lambda >= 1 with: if mu is nice and reflectionless in R^d and D(mu;x,r') <= delta_0 for all r' in [r,Lambda r], then there is x' with |x'-x| <= omega_1(D(mu;x,r))r and D(mu;x',r') <= eps for all r' in [r/4,4r].
*Proof.* Put eta = (s-m)/8. By (F1) there is delta_* such that D(mu;x,r') <= delta_* implies 2^{m-eta} <= M(mu;x,2r')/M(mu;x,r') <= 2^{m+eta} and mu(B(x,r')) >= cM(mu;x,r'). This and (4.2) fix the constant C_2 = C_2(d,s) in (5.1), (5.2); delta_0 <= delta_* is chosen small enough for Proposition 5.2 and Theorem 7.1 with this C_2 (see (3)). Suppose the claim fails for some eps. Then there are Lambda_i -> infinity and mu_i for which it fails with (x,r) = (0,1), M(mu_i;0,1) = 1 (translation, dilation, multiplication by constants), and D(mu_i;0,r') <= delta_0 for 1 <= r' <= Lambda_i.
(1) *Limit.* M(mu_i;0,R') <= C(R'/R)^{m+eta}M(mu_i;0,R) for 1 <= R <= R' <= Lambda_i. So int_{|y|>R'}vt dmu_i <= CR'^{-s-1}M(mu_i;0,R') <= CR'^{m+eta-s-1} for R' <= Lambda_i: the tails are uniformly small. By (F2), for a subsequence, mu_i -> lambda != 0 vaguely, M(mu_i;0,R) -> M(lambda;0,R), D(lambda;0,R) <= delta_0 for all R >= 1, and lambda satisfies (5.1), (5.2).
(2) *(L3) for lambda.* In (4.1) with p = 0, 1 <= R <= Lambda_i, we have q <= C, since mu_i(B(0,R)) >= cM(mu_i;0,R) >= cR^sG(0,R). So |F| <= CG(0,R) <= CR^{-s}M(mu_i;0,R) <= CR^{m+eta-s} on B(0,2R). Let X be in Lip_0 with support in B(0,rho_0), R >= rho_0, i -> infinity (near the diagonal |x-y|^{1-s} is uniformly integrable by (4.2)): |(1/2)int int_{B(0,4R)^2}K(x-y).(X(x)-X(y))dlambda dlambda| <= C_XR^{m+eta-s} for almost all R. R -> infinity gives (L3).
(3) *lambda is a plane.* By Proposition 5.2 supp lambda is in an affine m-plane P_1. Let z_1 be the point of P_1 nearest to 0; regard lambda as a measure nu on P_1 = R^m with origin z_1. It satisfies (L3) for tangential fields, and (5.1), (5.2) for R >= R_0(lambda) with a constant C(s)C_2 (M(lambda;z_1,R) and M(lambda;0,R) are comparable for R >= |z_1|); by a dilation we may take R_0 = 1. For large R, D(lambda;z_1,R) <= omega(delta_0) by (F1); as lambda lives on P_1, nu^{[0,R]} is close to c_0H^m|_{P_1} [a measure lambda' on a linear m-plane P' with int vt dlambda' = 1 and D(lambda';0,1) -> 0 tends to c_0H^m|_{P'}, uniformly, by compactness]; if delta_0 is small, it is delta_2-close. By Theorem 7.1 lambda = cH^m|_{P_1}.
(4) *The new centre.* Let omega_1(t) = 2 sup{dist(0,P'): P' an affine m-plane, c' > 0, M(c'H^m|_{P'};0,1) = 1, D(c'H^m|_{P'};0,1) <= 2t}. By compactness omega_1(t) -> 0 for t -> 0 (if dist(0,P') -> infinity, the normalized measures tend to 0 vaguely, and D stays away from 0). If D(lambda;0,1) > 0, then D(lambda;0,1) <= 2D(mu_i;0,1) for large i, so |z_1| <= omega_1(D(mu_i;0,1)); if D(lambda;0,1) = 0, then z_1 = 0. Finally D(lambda;z_1,r') = 0 for all r' > 0, so D(mu_i;z_1,r') -> 0 uniformly for r' in [1/4,4]. So x' = z_1 has the claimed properties for large i, a contradiction. QED

**Proposition 8.2.** Let mu_j be nice and reflectionless in R^d (constants of niceness may depend on j) with sup_jG_{mu_j}(0,1) < infinity. Then mu_j does not converge vaguely to cH^m|_P, for any affine m-plane P and c > 0.

*Proof.* Suppose it does. As G_{mu_j}(p,1) <= C_pG_{mu_j}(0,1), we may assume 0 in P. We may assume that omega and omega_1 are non-decreasing. Choose eps in (0,delta_0) with omega(max(eps,4omega_1(eps))) <= min(delta_0,2^{-m}-2^{-m-eta}), and let Lambda = Lambda(eps) be from Lemma 8.1.
*Start.* For 0 < r' <= 1 the part |y| > 1 contributes to M(mu_j;0,r') at most Cr'^{s+1}int_{|y|>1}|y|^{-s-1}dmu_j <= C'r'^{s+1}, C' independent of j, while int_P vt(y/r')cdH^m = (c/c_0)r'^m. So we can fix r_* in (0,1] so small that, for large j, D(mu_j;0,r') <= eps for all r' in [r_*/Lambda,r_*]. Fix such a j, mu = mu_j.
*Iteration.* Let r_l = 2^{-l}r_*/Lambda, x_0 = 0. We construct x_l, l >= 0, with
(8.1) D(mu;x_l,r') <= delta_0 for r' in [r_l,Lambda r_l], D(mu;x_l,r_l) <= eps.
For l = 0 this is the start. Given x_l, Lemma 8.1 gives x_{l+1} with |x_{l+1}-x_l| <= omega_1(eps)r_l and D(mu;x_{l+1},r') <= eps for r' in [r_l/4,4r_l]; this contains r_{l+1}. So |x_{l+1}-x_i| <= 2omega_1(eps)r_i for i <= l. We check the first part of (8.1) for l+1. Let r' be in [r_{l+1},Lambda r_{l+1}]. If r' <= 4r_l, it holds. If 4r_l < r' < 2r_0, take i <= l with r_i <= r' < 2r_i: D(mu;x_{i+1},r') <= eps and |x_{l+1}-x_{i+1}| <= 2omega_1(eps)r', so D(mu;x_{l+1},r') <= omega(max(eps,4omega_1(eps))) <= delta_0 by (F1). If r' >= 2r_0, then r' <= r_*, D(mu;x_0,r') <= eps, |x_{l+1}-x_0| <= 2omega_1(eps)r', and the same holds.
*End.* By (F1) and the choice of eps, M(mu;x_{l+1},r_{l+1}) >= 2^{-m-eta}M(mu;x_l,r_l). So mu(B(x_l,r_l)) >= cM(mu;x_l,r_l) >= c_mu 2^{-l(m+eta)} with c_mu > 0 for all l. But mu is nice, so mu(B(x_l,r_l)) <= C_mu 2^{-ls}, and s > m+eta. This is a contradiction for l -> infinity. QED

**Theorem 8.3 (S4).** S4 is true (for 3 < s < 5, s not an integer, all d > s+1); it is also true for all non-integer s in (3,d-1) with (R).
*Proof.* sup_jG_{mu_j}(0,1) <= sup_j int_1^infinity r^{-s-1}mu_j(B(0,r))dr/r <= C int_1^infinity r^{m-s-1}dr/r < infinity. Use Proposition 8.2. (Weak convergence is used only against C_c(R^d).) QED

## 9. S1 and S3

Let (R) hold, k = m+1 = ceil(s) <= d-1; R^k denotes a k-dimensional subspace of R^d. **Class K(C_1,a'), a' > 0:** measures nu on R^k with
(K1) nu(B(p,r)) <= C_1rho^{-a'}(rho/r)^{1-beta}r^s for |p| <= rho, 0 < r <= rho, rho >= 1;
(K2) (L3) for X in Lip_0(R^k;R^k);
(K3) nu is a vague limit of nice reflectionless measures lambda_j in R^d such that for every rho >= 1: G_{lambda_j}(0,rho) <= C_1rho^{-a'} for j >= j(rho).
The class is closed under nu -> nu^{(rho)} = rho^{-s+a'}nu(rho .), rho >= 1.

**Proposition 9.1.** If nu_inf is in K(C_1,a'), then nu_inf = 0.

*Proof.* We follow [H2, proof of Prop. 3.2]: chi a cut-off (1 on B(0,1), 0 off B(0,2)), nu = chi nu_inf, theta = theta_nu, Phi(r) = int theta(x,r)^2dnu(x), H_e(eps) = int_eps^infinity Phi(r)r^{-e}dr/r, sigma = s+e/2. We have to show H_e(0+) <= C(e) for every e < kappa_c = 2(k-s), uniformly for the class; then (L2)_e holds for all e < kappa_c and nu_inf = 0 by Claim 2 of G ([P, Theorem t:L]).
*Start.* For kappa_1 = 2-beta, (K1) gives Phi(r) <= Cr^{-2(1-beta)} for r <= 1, so H_{-kappa_1}(0+) <= C. No estimate in R^d is needed for this. The exponent is sigma_1 = s-1+beta/2 > k-2 = m-1.
*Induction.* In [H2] the interval [sigma_1,k-gamma/2] had to lie in (k-1,k). Now it may contain m = k-1. All other steps are valid for it: only pairs (s-|e|,s) and (s,s+e) in R^{k+1} occur, s-|e| >= s-2+beta > 1, s+e < k+1, and (P) holds since s > k-1 > (k+1)-3; the external term and the absorption are the same. The step length depends only on the constant C_0 in the coercivity [H2, (3.3)]
(9.1) H_e(eps) <= C_0{|J^0_{e,eps}|+int_0^infinity Phi(r)r^{-e}varpi_1(r/eps)dr/r+1}
(the additional 1 is harmless). C_0 is uniform as long as sigma stays away from the integers, by [Ref, 5.3, 5.4]. So the proposition follows from

**Lemma 9.2 (crossing).** Let iota = (1/4)min(1,s-m). (9.1) holds with one constant C_0 = C_0(class) for all sigma in [m-iota,m+iota] (so e = 2(sigma-s) < 0).
*Proof.* This is the proof of [Ref, 5.4] (its definitions of upper bad, lower bad and good pairs, with e in place of kappa there) with one more kind of pairs. The upper bad and lower bad pairs contribute at most (1/2)H_e(eps), if A_0 = A_0(d,s) is large. Pairs with r > 4 contribute <= C, since theta(x,r) <= Cr^{-s}. Call (x,r), r <= 4, *negligible* if theta(x,r) <= r^{beta/2}; these pairs contribute at most C int_0^4r^{beta-e}dr/r <= C, since e < 0. Good pairs with eps <= r <= N eps go into the error term. For the good pairs that are not negligible, N eps <= r <= 4, we use the following lemma in place of [Ref, 5.3]; the rest of the proof does not change.

**Lemma 9.3.** There are N, eta_0 > 0, depending only on d, s, A_0 and the class, such that the following holds. Let sigma be in [m-iota,m+iota], nu = chi nu_inf, nu_inf in K(C_1,a'), x in supp nu, 0 < r <= 4, theta_nu(x,r) >= r^{beta/2}, lambda(E) = nu(x+rE)/nu(B(x,r)). Suppose lambda(B(0,R')) <= A_0R'^{sigma+1/4} for R' >= 1, and that there is a Borel set E_0 in B(0,1) with lambda(E_0) >= 1/2 and lambda(B(y,t)) <= A_0t^{sigma-1/4} for y in E_0, 1/N <= t <= 1. Then Sum_{i<=N}int_{B(0,N)}int_{1/N}^N|V_t^{psi_i}lambda(y)|^2(dt/t)dlambda(y) >= eta_0, psi_i = psi_i^sigma as in [Ref, 5.2].
*Proof.* Otherwise there are sigma_i -> sigma_inf, N_i -> infinity and nu_i = chi nu_{inf,i}, x_i, r_i, lambda_i for which the sum is <= 1/i. As in [Ref, 5.3], lambda_i -> lambda vaguely (subsequence), lambda != 0, and by the rigidity [Ref, 5.1] lambda is a point mass or a multiple of the Hausdorff measure on an affine plane of the integer dimension sigma_inf. Point masses are excluded by the sets E_0, as there. The only integer in [m-iota,m+iota] is m. So lambda = cH^m|_L, L an affine m-plane in R^k, c > 0. 
*r_i -> 0.* Otherwise r_i >= c' > 0 for a subsequence, and supp lambda_i is in B(0,4/c'), so lambda has compact support, which is false for cH^m|_L.
*The cut-off is locally constant.* By (K1) (rho = 4) r_i^{s+beta/2} <= nu_i(B(x_i,r_i)) <= sup_{B(x_i,r_i)}chi . Cr_i^{s-1+beta}. So sup_{B(x_i,r_i)}chi >= cr_i^{1-beta/2}, and since |grad chi| <= C, also chi_i := chi(x_i) >= cr_i^{1-beta/2} for large i. Hence, with rho_i := c_2chi_i, c_2 small, chi_i/2 <= chi <= 2chi_i on B(x_i,4rho_i), rho_i/r_i >= cr_i^{-beta/2} -> infinity, and chi(x_i+r_iy)/chi_i -> 1 locally uniformly in y. Therefore also
 chi_i nu_{inf,i}(x_i+r_i.)/nu_i(B(x_i,r_i)) -> cH^m|_L vaguely.
*Nice reflectionless measures near cH^m|_L.* By (K3) choose for each i a nice reflectionless measure lambda^{(i)} in R^d, G_{lambda^{(i)}}(0,1) <= C_1, so close to nu_{inf,i} in the vague topology that, with Theta_i := theta_{nu_i}(x_i,r_i) >= r_i^{beta/2},
 mu_i(E) := chi_i lambda^{(i)}(x_i+r_iE)/nu_i(B(x_i,r_i)) satisfies mu_i -> cH^m|_L vaguely in R^d, and lambda^{(i)}(B(x_i,r)) <= nu_{inf,i}(B(x_i,2r))+r_i^{s+1} for r_i <= r <= 1
(for the second: finitely many radii suffice). mu_i is nice and reflectionless. We bound G_{mu_i}(0,1) = (chi_i/Theta_i)G_{lambda^{(i)}}(x_i,r_i) = (chi_i/Theta_i)int_{r_i}^infinity theta_{lambda^{(i)}}(x_i,r)(r_i/r)dr/r:
 - r_i <= r <= rho_i: nu_{inf,i}(B(x_i,2r)) <= (2/chi_i)nu_i(B(x_i,2r)), and by the growth of lambda_i theta_{nu_i}(x_i,2r) <= C A_0(r/r_i)^{sigma_i-s+1/4}Theta_i, where sigma_i-s+1/4 < 1/4 because iota < s-m. So this part of the integral is <= C Theta_i/chi_i+Cr_i, and it contributes at most C+C chi_ir_i^{1-beta/2} <= C.
 - rho_i <= r <= 1: by (SG) for lambda^{(i)}, theta_{lambda^{(i)}}(x_i,r) <= Cr^{-(1-beta)}G_{lambda^{(i)}}(x_i,1) <= Cr^{-(1-beta)}. The contribution is <= C(chi_i/Theta_i)r_irho_i^{-2+beta} <= Cr_i^{1-beta/2}rho_i^{-(1-beta)} <= Cr_i^{(1-beta/2)beta} -> 0, since rho_i = c_2chi_i >= cr_i^{1-beta/2}.
 - r >= 1: the contribution is (chi_i/Theta_i)r_iG_{lambda^{(i)}}(x_i,1) <= Cr_i^{1-beta/2} -> 0.
So sup_iG_{mu_i}(0,1) < infinity, and mu_i -> cH^m|_L. This contradicts Proposition 8.2. QED (Lemma 9.3, Lemma 9.2, Proposition 9.1)

**Proposition 9.4 (the density between w and t).** Notation of [H2, Section 3]: 0 in supp mu, T large, M = mu(B(0,T)), a = int_{|y|>=T/8}|y|^{-s-1}dmu, t = (M/a)^{1/(s+1)}, w = t^2/T. Let s in (3,d-1) be not an integer, with (R). For all eps_0, delta' in (0,1) there is T_0 such that for T >= T_0 with t <= T^{1-eps_0}: theta(0,r) <= T^{delta'}at for wT^{delta'} <= r <= t.
*Proof.* [H2, (3.1), Lemma 3.1, (3.2)] hold: they use (SG), the localized identity, mass bounds and (k-s)/(k+1) > 0 only. Now we argue as in [H2, Prop. 3.3]. If the claim fails for T_j -> infinity, one gets r_j, theta_j = theta(0,r_j), a' = delta'/4, with t_j/r_j >= T_j^c and G(0,rho r_j) <= C theta_j rho^{-a'} for 1 <= rho <= t_j/r_j. The measures lambda_j(E) = mu(r_jE)/(theta_jr_j^s) are nice and reflectionless, G_{lambda_j}(0,rho) = G(0,rho r_j)/theta_j <= C rho^{-a'}; a subsequence converges to some nu != 0, which lives on a k-dimensional subspace by (3.2). (K1) follows from (SG), (K2) is proved in [H2, Prop. 3.3], and (K3) holds by construction. By Proposition 9.1 nu = 0, a contradiction. (The bound (L2)_{-kappa_1} from [H2, Prop. 1.1], which needs an exponent above k-1, is not used any more.) QED

**Theorem 9.5 (S1, and S3 for non-integers).** Let s in (3,d-1) be not an integer, and s < 5, or s >= d-3, or d <= 15. Let mu != 0 be nice and reflectionless in R^d. Then R^{-g}mu(B(0,R)) -> infinity for every g < g_* = (2s-1-beta(s-1))/(3-2beta), beta = beta(d,s) from (SG); and g_* = (2s-1)/3+beta(s+1)/(3(3-2beta)) > (2s-1)/3.
*Proof.* [H2, 3.5] with Proposition 9.4 in place of [H2, Prop. 3.3]. The only other place where s < 4 was used is the inequality (s-2)+beta(4-s)-2beta^2 > 0 of Case A; it holds for small beta, and (SG) remains true if beta is decreased. QED
For 4 < s < 5 this is S1, in all dimensions d > s+1. Together with Section 1 (integers) it gives S3.

## 10. Self-check

**Quoted, not proved again.** [Ref]: Theorem 4, (3.6)-(3.8), 5.1-5.4 (as in H2, R3). [H2]: Prop. 1.1, Cor. 1.2, (2.1), Prop. 2.2, Theorem S3, (3.1), Lemma 3.1, (3.2), the proof of Prop. 3.2, Prop. 3.3 (choice of r_j, (L3) for the limit), 3.5. [R3]: 3.1(a). R2-S1, R3-S1 (statements). Claim 2 of G = [P, Theorem t:L]. [P]: Prop. p:pos (Steps 2, 3), Lemma l:flat, Prop. p:coer, the absorption argument in Lemma l:reg. Everything else is written out.
**Allowed files only.** The first reader's report, the audits, targets/riesz-growth-large-s/, n055_H4*, n055_H5* and the level 2 files were not opened.

**Points to attack.**
1. 6.2: [H2, Prop. 3.2] is used on R^m for an order s > m (there s < dimension). The proof uses the dimension only through R^{m+1}: s < m+1 and (P).
2. Lemma 6.2: for s > m the constant density is a zero of the form P_x; the identities (6.2), (6.3) are exact and P_x >= 0. The lower bound (iv) has a constant independent of kappa' (from [P, Lemma l:flat]); this is what allows the exponent to cross m.
3. Lemma 6.3: the gain comes from K_s(x-y).(Z(x)-Z(y)); a bound with ||grad V[v_u]||_3 fails for s > m.
4. (7.3): the cut-off is on u = n-1, not on n; the main part of the terms with 1-chi cancels exactly, and what remains is the form DD of order -(1-kappa'), bounded by (6.4).
5. 5(b): outliers are excluded because the plane repels them (monotone test function zeta(l)).
6. Lemma 8.1: the centre moves; its shifts sum up to 2 omega_1(eps)r_i after the scale r_i.
7. Lemma 9.3: the cut-off chi may be small at x_i; pairs with theta <= r^{beta/2} are removed first.
**Tests.** H^m on an m-plane satisfies (L3), (5.1), (5.2), and (K1), (K2) (for small beta and a' <= s-m), but not (K3), by Proposition 8.2; so Proposition 9.1 is false without (K3), and the nice approximating measures are really needed. For s < m+1 a half-space with density dist^{-(m+1-s)/2} solves the equation inside; it is excluded by (L3) for fields that cross the edge, and in the proof by Theorem 6.1/7.1.
**Numerical evidence (n055_H3_blind2_code/).** check_identity.py: for m = 3, 4, six pairs (s,kappa') and Gaussian v, c_8 is constant in x (relative error < 6e-3), Qt_x >= 0, (6.2) and (6.3) hold with relative errors < 2e-3. check_phase.py: for 12 <= d <= 15, 5 < s < d-3 (step 0.1), b in {1.8,...,1.99} the phases for (s-b,s) lie in (0,pi).
**Remarks.** (1) [B2, Theorem 1], as quoted in R3, has the range d <= 19; with it (R) and Theorem 9.5 hold for d <= 19. (2) For non-integer s > 5 in the remaining range only (SG) is missing. (3) Theorem 7.1 with Section 6 seems to give more (every solution on R^m with m < s < m+1 and (5.1), (5.2) could be constant), but this is not needed and not claimed.

Finished: 30 December 2026, 05:42 PT. Level 1 (no level 2 request was made; the level 2 files were not opened).
