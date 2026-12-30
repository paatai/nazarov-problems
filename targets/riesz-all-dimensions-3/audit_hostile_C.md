Curated by Paata Ivanisvili

# N041/N045/N050/N055/N058/N060 – hostile audit of `riesz-all-dimensions-3/constructor_C.md`

Target: `EX/riesz-all-dimensions-3/constructor_C.md`, md5 46b67c5984487c3c15a1c8483a12514a (19:24 PT); statements `blind_statements_C.md`, md5 7c0e845a0445356c17fc1ee7bd67e494; programs `code_C/`.
Start of the audit: Tuesday 29 December 2026, 19:37 PT. No other report on this target was read.
Versions: at 19:41 PT the constructor replaced the text by a second version, md5 36d6f606947c04d24ca1c3929f95f02a, with a stronger Theorem 3 and a new Section 4.6. I had read the first version completely before that. This report audits the first version (Sections 2–8) and, in Section 9, the new Section 4.6 of the second version; the other sections of Section 4 are the same in both, as far as I can compare.

## 0. VERDICT
| Claim | Verdict |
|---|---|
| Theorem 1 (i), (ii) | VALID. The computer-assisted inequality (4.5) was confirmed with an own ball-arithmetic program |
| Theorem 2, s>3 | VALID |
| Theorem 2, 1<s<=3 | VALID WITH FIX F1 (strong convergence of R_eps nu_R in L^2(nu_R) is used, not proved; proof in Section 7). The assumption "Lambda-nice" can be removed (A1) |
| Theorem 3, first version | VALID as a statement on the upper limit; for 2<s<7 not better than the sheet |
| Theorem 3, second version (exponents s-1, (s+3)/2, (3s-1)/4) | VALID (Section 9); this version should be used |
| Theorem 4 | VALID WITH FIX F2 (atoms of the limit measure; three lines) |
| Lemmas 7, 8 | VALID |
| Status lines, novelty | small corrections F3, F4, F7, F8 |
No fatal error was found. N041, N045, N050, N058 are not settled by the text, and it does not claim that; N055 as printed (all large R) and N060 are not answered either. Interim verdict written at 19:57 PT, final version see the end.

## 1. Claims in one line each
T1: Q_p(mu)>=eta E_p(mu) for the field (x-p)|x-p|^{-kappa}: signed measures for kappa<=4, positive measures for kappa=(s+1)/2, s>=7, eta independent of d. T2: reflectionless and finite Wolff energy imply nu=0. T3: limsup R^{-g}nu(B(0,R))=infinity for g<g_s, some g_s>s/2, s>2. T4: if N041(a) fails, there is a random reflectionless measure with (I1), (I2), (I3).

## 2. Steps checked
| Step | What I checked | Result |
|---|---|---|
| 4.1, (4.1), (4.2) | X_p·(x-y), the powers of the product of the moduli, q=cosh(hu)P+sinh(hu)P_u/lambda; 20000 random pairs in dimensions 2–11 | correct |
| Lemma 1 | binomial series, transform of (2cosh u)^{-N}, monotonicity of the modulus of Gamma(a+iy); the passage rho->1; the diagonal is a null set because finite energy excludes atoms | correct |
| Domination | c>=0 and c<0 separately, u in [-2L,2L] only (compact support in the logarithm of the distance to p) | correct |
| Lemma 2 | multiplier cos(tau v)<=1; positivity of m is needed for Fatou, since P(u-v,c) is singular at u=v, c=1 | correct |
| Lemma 3 | transform of uP_l' is -P_l^-tau(P_l^)'; monotonicity in tau>0 | correct |
| (4.3), kappa=4 | r_l=[gA(A+2)+tau^2(2A+2-g)]/(lambda(A^2+tau^2))>=g/lambda (g=gamma); formula (4.3) compared with quadrature, error 2e-12 | correct |
| (4.3), 0<kappa<4 | phase between -arctan(tau/g) and arctan(tau/(A+2)); Stirling bound uniform, because Re(z-h/2)>=g/2>0; the three cases at infinity | correct |
| 4.3, splitting | Z, N, T increasing, T<=z/3, T<1, g is C^1 and convex, Omega=(15/4)c_0/sqrt 8=0.30494 | correct |
| Lemma 4, Steps 1–4 | own derivation, Section 3 | correct |
| (4.5) | program run (14766 boxes); own program; tails (b), (c), (d) recomputed | correct |
| Lemma 5 | the functional X->B°(X) vanishes on the kernel of X->∫X dnu, so it is V_0·∫X dnu; test with V_0 times the cut-off at R | correct |
| Lemma 6 | algebraic identity for psi^2X_p; scales R and epsilon; exponents d-kappa>0, 2d+1-kappa-s>0; C does not depend on p, R | correct (at the exponent d+1-kappa-s=0 a logarithm is missing, harmless) |
| (W1)–(W3) | own computation; omega(R)->0 by dominated convergence | correct |
| Theorem 2, s>3 | kappa>=1+s/3, kappa<s-1, kappa<4 for s<9; E_1, E_2->0; monotone in R | correct |
| Theorem 2, s<=3 | source: Proposition "finiteW" and (sfW) in `paper/riesz-square-function/main.tex`; good pairs contain all s<=3, integers included | correct after F1 |
| Theorem 3 | (4.6), recursion for A, contradiction; second reading in Section 5 | correct |
| Theorem 4 | scaling, choice of delta_j, (4.7)–(4.9), Lemma 9, limit of the pairings, 0 in supp nu, (I1), (I2), (I3) | correct after F2 |
| Lemma 7 | kernel = Hessian of the (3-s)-th power of the norm over (s-1)(3-s); its transform is a positive multiple of a projection, no point mass at 0 as s>1 | correct |
| Lemma 8 (not used) | finite parts, convergence at 0 needs s<k+1 and at infinity s>k-1 | correct |

## 3. Theorem 1: the points that decide
**3.1 Where positivity enters.** With m the image of |x-p|^{-h-lambda}mu in the coordinates (log|x-p|, direction): Q_p=∬q dm dm, q=(P+theta uP_u)+Z. For kappa<=4 all multipliers of q-eta P in the expansion in powers of c=cos(angle) are >=0; powers of an inner product of unit vectors are positive definite in every dimension, so mu may be signed and eta does not see d. For kappa=(s+1)/2>4 some multipliers of q are negative, and the proof uses mu>=0 twice (Z>=-N, N<=F) and in Fatou's lemma. In all applications the form is taken at psi nu with psi>=0, so this is enough.

**3.2 Diagonal and atoms.** Finite energy ∬|x-y|^{1-s}dmu dmu (s>1) excludes atoms, so u=0, c=1 is a null set. |uP_u| and |sinh(hu)P_u| are at most C_L P for u in [-2L,2L]; all splittings are of absolutely convergent integrals.

**3.3 Own derivation of Lemma 4.** Let u>0, y=2-2c in (0,4], sigma=2cosh u-2, z=hu, w(v)=h g(hv) convex. Reflecting v about u: ∫_0^{2u}w(v)P(u-v)dv=∫_0^u[w(u+r)+w(u-r)]P(r)dr>=w(u)∫_{-u}^uP=:w(u)J. Hence F>=w(u)J/2=h g(z)J/2, and N<=F follows from N/(J/2)<=h g(z).
Since 4sinh^2(r/2)<=sigma r^2/u^2 for r<=u: J>=y^{-lambda}∫_{-u}^u(1+(sigma/y)r^2/u^2)^{-lambda}dr>=y^{-lambda}u(pi/(lambda sigma/y))^{1/2}erf((lambda sigma/y)^{1/2}).
With q_0=y/D^2 and 2sinh u=sigma coth(u/2) one has D^{-2}(2T sinh u-D^2)=M(1-q_0)-1, M=T coth(u/2); so N=y^{-lambda}q_0^lambda(cosh z-1)(M(1-q_0)-1)^+. Put v=M(1-q_0)-1>0, tau=1/M: q_0=1-tau-tau v, sigma/y=(1-q_0)/q_0>=tau, and
 N/(J/2)<=(2/u)(cosh z-1)(lambda/pi)^{1/2}v q_0^{lambda-1/2}(1-q_0)^{1/2}/erf((lambda tau)^{1/2}).
q_0^{lambda-1/2}<=(1-tau)^{lambda-1/2}e^{-av}, a=(lambda-1/2)tau/(1-tau); (1-q_0)^{1/2}<=tau^{1/2}(1+v/2); sup v e^{-av}=1/(ea), sup v^2e^{-av}=4/(ea)^2. With 2/u=2h/z this is h·B(z,lambda), B as in the text. The substitutions x=1/(lambda+1), t=zx, (lambda+1/2)t=z-t/2, (lambda+1/2)=(z/t)(1-x/2), lambda^{1/2}/(lambda-1/2)=x^{1/2}c(x) give exactly the function ghat of the text. No restriction on c was used; c=1 is trivial (J=infinity since 2lambda>=1), c=-1 is included.

**3.4 The computer-assisted part.** `check_weight.py` works in ball arithmetic, not in floating point, on [1/2,40]x[0,1/4]; x=0 (lambda=infinity) and x=1/4 (lambda=3, s=7) are included. Only the end points t=z x are rounded without direction (relative error 1e-16; F5). My program `own_check_weight.py` rounds outward everywhere and for x>=1/64 bounds B itself, not ghat: verified (54042+1160 boxes; ghat again on the full rectangle: 5416 boxes). `tails_and_maximum.py`: sup of ghat/g is 0.254 on (0,1/2], 0.9604 at z=10.03, x=0, and 0.919 on [40,infinity) (limit 0.2076/0.23=0.902). Direct quadrature of F: max N/F=0.90 (lambda up to 1e6). So the inequality is true with about 4% room in the text's majorant.

**3.5 End points.** kappa=4 needs s>5; kappa=(s+1)/2=4 at s=7 is covered by (i) and (ii). eta_s=1/2-1/(s-1)-0.305>=0.0283 for s>=7. kappa=s-1 is never used.

**3.6 Room and limits [numerical, not used].** On equally spaced arrays of equal clusters (`limit_of_positivity*.py`, limit of large d) the minimum of Q_p/E_p for kappa=(s+1)/2 is 1-kappa/(s-1); this suggests that the loss Omega is an artefact of the proof. For larger kappa: for s<=13 the arrays stay positive for all kappa<s-1; for s=21, 41, 101, 401 they become negative at kappa/(s-1)=0.92, 0.81, 0.71, 0.61. So for positive measures and large s the form cannot be coercive in all dimensions beyond kappa=s/2+O((s log s)^{1/2}) (two clusters at log-distance u with cosine near e^{-u} show this: log((e^u+1)/2)-kappa u/(s-1) is negative for small u if kappa>(s-1)/2), and the exponents of Theorem 3 for large s are close to the limit of this method; for s<=13 an improvement to all kappa<s-1 is conceivable.

## 4. Theorem 2: the points that decide
Order of the constants: s -> kappa -> eta -> C(s,kappa) -> p (almost every point) -> epsilon->0 -> R->infinity. No constant depends on a later choice.

**4.1 The test field.** X_p is neither compactly supported nor (at p) Lipschitz. The text uses psi^2X_p, psi=phi_{p,R}(1-phi(|x-p|/epsilon)), which is Lipschitz with compact support, so the definition applies. The scale epsilon costs at most C_p(eps^{d-kappa}+eps^{2d+1-kappa-s}+eps^d log(1/eps))->0 for almost every p, because nu and U_1nu are Radon measures and have finite upper d-density at almost every p; kappa<s-1<d-1.

**4.2 The condition ∫X dnu=0.** psi^2X_p does not satisfy it. Lemma 5 removes it: B°(X)=V_0·∫X dnu for all X, and with X=V_0phi(|x|/R) one gets |V_0|<=nu(B(0,R))^{-1}∫_{B(0,2R)}a_R dnu, whose lower limit is 0. This needs ∫(1+|x|)^{-s}dnu<infinity, which follows from W<infinity: nu(B(p,r))^3(4r)^{-2s}log 2<=∫∫_{2r}^infinity theta^2, so nu(B(p,r))=o(r^{2s/3}). Then the tail K(x-y)-K(-y) can be replaced by K(x-y), and the constant ∫K(-y)dnu over the far region is absorbed in V_0. Correct.

**4.3 Own computation of the error.** 0=2B°(psi^2X_p)=Q_p(psi nu)+E, |E|<=2∬|psi(x)-psi(y)||x-y|^{-s}psi(x)|x-p|^{1-kappa}. If |x-p|>=R/2: at most CR^{1-kappa}∫_{B(p,2R)}a_R dnu. With theta(x,r)=nu(B(x,r))r^{-s}: a_R(x)<=C∫theta(x,r)min(1,r/R)dr/r. Scales r<=R: Cauchy–Schwarz gives omega(R)^{1/2}nu(B(p,2R))^{1/2}, omega(R)=∫∫_0^R theta^2(r/R)dr/r dnu->0. Scales r>R: theta(x,r)<=C eps(R)r^{-s/3}. So E_1<=CR^{1-kappa+s/3}(omega^{1/2}eps^{1/2}+eps^2)->0 if kappa>=1+s/3. If |x-p|<R/2: E_2<=C_p(1+R^{1-kappa+2s/3})eps(R)R^{-s/3}->0 for the same kappa. The needed kappa: 1+s/3<s-1 iff s>3; 1+s/3<4 iff s<9; (s+1)/2>=1+s/3 iff s>=3. So s>3 is covered, with (i) for s<9 and (ii) for s>=9. Theorem 1 is applied to the positive measure psi nu with compact support off p and finite energy. E_p(phi_{p,R}nu) increases with R, so it is 0 for every R, hence nu=0. No growth bound is used for s>3.

**4.4 The case s<=3.** By Lemma 5 for phi_R^2X the weak limit of R_eps nu_R in L^2(nu_R) is f_R(x)=∫K(x-y)(phi_R(y)-phi_R(x))dnu(y), |f_R|<=a_R, and ∫_{B(0,2R)}a_R^2dnu<=C omega(R)+C eps(R)^3->0. The identity controls the square functions by lim∫|R_eps nu_R|^2dnu_R. To replace this number by ∫|f_R|^2dnu_R one needs strong convergence; weak convergence gives only the wrong inequality. The text asserts the convergence without proof. It is true: F1 in Section 7. The rest is correct: Fatou as R->infinity, continuity in x and r, rigidity lemma of the paper (point mass or c H^s on an s-plane), both with infinite Wolff energy.

**4.5 Tests.** m_d, H^{d-1} on hyperplanes, parallel hyperplanes, sums of spheres and (x_d)_+^{beta/2}m_d (sheet N060, d-1<s<d), and s-planes for integers s are reflectionless and have W=infinity, at small scales (dimension <=s) or at large scales. The equilibrium measure of a ball has finite energy and zero field in the interior, but it is not reflectionless (Jaye–Nazarov, Proposition 10.2). No contradiction.

## 5. Theorem 3 (first version): the points that decide
**5.1 What is assumed for the contradiction.** nu(B(0,R))<=C_0R^g for ALL R>=1. So the result is exactly: for no C_0 does this hold, that is, limsup R^{-g}nu(B(0,R))=infinity. The assumption at all scales is used (a) for ∫(1+|x|)^{-s}dnu<infinity and Lemma 5 (no constant field V_0), (b) for the tails sum_i(2^iR)^{-s}nu(B(0,2^iR))<=CR^{g-s} in a_R and E_2, (c) for every radius rho of the recursion.

**5.2 Constants.** s,g -> kappa -> beta=(s-1+kappa)/2, delta=s-beta=(s+1-kappa)/2>1 -> C(s,d,Lambda,C_0,g,kappa) -> rho -> (x_0,r_0) -> p with |p-x_0|<r_0 -> epsilon->0. The point p depends on rho, but the constant of Lemma 6 does not depend on p, and near p only nu(B(p,r))<=Lambda r^s is used, not C_p. A(rho) is finite by niceness and bounded below by a_0>0 for rho>=rho_0. No circular choice.

**5.3 The recursion.** Lower bound: x,y in B(x_0,r_0) subset B(p,2r_0) subset B(p,R), R=2rho, so E_p>=(2r_0)^{-kappa-(s-1)}nu(B(x_0,r_0))^2>=cA(rho)^2, because kappa+s-1=2beta. E_1<=CR^{1-kappa}·R^g·R^{-1}(1+A(6rho)^{1/delta}): for |x-p|<=2R one has |x|<=6rho, and ∫_0^infinity min(Lambda,A r^{-delta})dr=C A^{1/delta} needs delta>1, that is kappa<s-1. E_2<=CR^{(g/s)(s+1-kappa)}R^{g-s} needs 1<kappa<s+1 and gives R^{g-kappa} exactly under (4.6), i.e. kappa^2-(2s+1)kappa+s^2>=0; for kappa=(s+1)/2 this is s^2-4s-1>=0 (s>=4.24). So A(rho)^2<=C rho^{g-kappa}(1+A(6rho)^{1/delta}). Since A>=a_0, A(6rho)>=c rho^{delta(kappa-g)}A(rho)^{2delta}>=A(rho)^{2delta} for large rho, and A(6^j rho_1) grows doubly exponentially in j, against A(rho)<=Lambda rho^delta. Correct.

**5.4 Exponents.** g_s>s/2 for every s>2: (s+1)/2>(s+1/4)^{1/2} iff s>2, and 4>s/2 for s<8. For 2<s<7 the g_s of this version is smaller than the exponents that the sheet already has (s-1 for s<=5, 4+epsilon for s>5); the condition (4.6) is not needed (the sheet estimates E_2 with A(rho) instead of Lambda). New in this version are only: g<(s+1)/2 for s>7 and all d, hence an exponent above s/2 for the s in (8,d-7) that were open.

**5.5 What is missing for Question 10.4 as printed (all large R).** One would have to start from nu(B(0,R_j))<=R_j^g for one sequence R_j->infinity. Then the far mass is only bounded by Lambda|y|^s, and two terms appear that the energy does not control: the renormalized constant c·∫phi^2X_p dnu, and the tidal field of the far mass, of size (Lambda/R)|x-p| on B(p,R), tested with X_p. Both can be estimated; this gives for all large R smaller exponents, see Section 10. The exponent s/2 is not reached, and problem N055 as printed stays open.

## 6. Theorem 4: the points that decide
Order of limits: j->infinity with a, b, L, X fixed; then a->0, b->infinity; then L->infinity; then a countable family of X. Correct.

**6.1 Choice of mu_j, delta_j.** Failure of (a) with Lambda=1: for every j a finite mu_j with growth 1 and W(mu_j)>j(liminf∫|R_eps mu_j|^2+mu_j(R^d)); so the lower limit is finite. Along eps_k with ∫|R_{eps_k}mu_j|^2->liminf the truncated energy ∫∫_{eps_k}^infinity theta^2 increases to at least W(mu_j) (possibly infinity). So delta_j exists; W_j<infinity, since theta(x,r)<=min(2^s,mu_j(R^d)r^{-s}). Correct.

**6.2 Why the weight theta^2 works.** With nu=nu_{x,r}: R^{(delta/r)}nu(y)=R_delta mu(x+ry)/theta(x,r), and the law has the density theta(x,r)^2/W. So the factor theta^2 cancels exactly, and E_j[1_G|∫X^nu·R^{(delta/r)}nu dnu|^2]=W^{-1}∫∫_G|∫psi_{x,r}·R_delta mu dmu|^2dmu dr/r<=C(X,L)W^{-1}∫|R_delta mu|^2dmu<=2C/j. I checked Lemma 9: row sums for r'<=r use |x-x'|<=2Rr, mean value 0 of the smaller function and the Lipschitz bound of the larger one (sum <=RL^2); for r'>r a cover by balls of radius r'/2 and m(x',r')>=mu(B(x',r')) (sum <=C(d,R)L). m>0 at mu-almost every x. Correct.

**6.3 Tightness, no loss of mass.** E_jnu(B(0,R))<=R^s for R>=1, so the laws are tight in the vague topology, and theta_nu(0,1)=1 is a closed condition (eta is continuous with compact support). E_P theta_nu(0,rho)^2<=1 by Fatou; equality is not taken from uniform integrability but from the involution S_{1/rho}S_rho=id: the inequality for rho and for 1/rho together give equality. I checked theta_{S_rho nu}(0,1/rho)=1/theta_nu(0,rho) and the cocycle identity. It needs theta_nu(0,rho)>0 P-almost surely, i.e. 0 in supp nu, which is proved before (P_j{theta_nu(0,rho)<eps}<=C_rho eps; the cover argument is correct, r>delta suffices for theta(x,8r)).

**6.4 Limits are reflectionless.** B'_nu (kernel cut off near 0 and infinity) is continuous on {∫chi dnu>=1}, because ∫X dnu and ∫chi dnu are. Near pairs: (4.9), factor a. Far pairs: antisymmetry and ∫X^nu dnu=0, factor 1/b by (4.8) (take k with |grad k|<=C/b on [b,2b]). The event {r<=delta/a} has probability ->0 by (4.7); as min(1,·) is used, no integrability is needed there. Correct. The class of X is separable in the sense needed.

**6.5 Atoms (F2).** (4.9) concerns only pairs at distance >delta/r. In the limit such closer pairs could form atoms, and then nu would not be admissible. This is excluded by the estimate two lines before (4.9), see F2.

**6.6 (I2).** For fixed r exchange x and y'=x+ry in ∫∫G dmu dmu: theta(y',r)=theta(x,r)theta_nu(y,1), nu_{y',r}=tau_y nu, (x-y')/r=-y. Both sides have the same cut-off r>delta, so the identity is exact for every j. Left side: continuous integrand, dominated by C nu(B(0,R)), which has bounded second moments. Right side: Fatou. Equality from tau_{-y}tau_y=id. Both sides are locally finite measures on M x R^d, so continuous G suffice. Correct.

**6.7 (I3)** follows from Theorem 2, for s>3 as stated; with A1 below for all 1<s<d. The normalized limits need not be Lambda-nice (their density at other scales is unbounded), so the version of Theorem 2 for nice measures would not suffice; the text respects this.

**6.8 Sanity test.** For an integer s the inequality (a) fails, and P = point mass at c H^s on an s-plane satisfies (I1), (I2), (I3). For c m_d, (I1) with G=1 fails (theta_nu(0,rho)=rho^{d-s}), as it must for d-1<s<d, where N041 is known.

## 7. Issues and complete fixes
None is fatal. F1, F2: to be fixed (the statements stay). F3–F8: wording, credit, program. A1: improvement.

**F1 (Section 4.5, s<=3): strong convergence.** Insert: *Lemma. Let 1<s<d and let sigma be a finite measure with W(sigma)<infinity. Then R_eps sigma converges in L^2(sigma) as eps->0.*
Proof. Let theta(x,r)=sigma(B(x,r))r^{-s}. As theta(x,rho)^2<=C∫_rho^{2rho}theta(x,r)^2dr/r, ∫theta(x,rho)^2dsigma->0 for rho->0, and sigma has no atoms. Let chi be smooth, 0<=chi<=1, chi=0 on [0,1], chi=1 on [2,infinity), K_eps(z)=K(z)chi(|z|/eps). Then |R_eps sigma-K_eps*sigma|<=C theta(x,2eps)->0 in L^2(sigma). Let 0<eps'<eps and k=K_{eps'}-K_eps: k is odd, |k(z)|<=|z|^{-s}, |grad k(z)|<=C|z|^{-s-1}, k(z)=0 for |z|>=2eps, C independent of eps, eps'. We bound ∫|k*sigma|^2dsigma=∭k(x-y)·k(x-z).
(1) Triples with |x-z|/3<=|x-y|<=3|x-z|: both distances are comparable and at most 6eps, so they contribute at most C∫∫_0^{64eps}theta^2dr/r dsigma.
(2) Triples with |x-y|>3|x-z| (the case |x-z|>3|x-y| is the same after exchanging y and z). Then |z-y|>2|x-z|. The set V={|x-y|>2|x-z|, |z-y|>2|x-z|} contains them, is symmetric in x and z, and differs from them only by triples of type (1). As k is odd, ∭_V k(x-y)·k(x-z)=(1/2)∭_V k(x-z)·[k(x-y)-k(z-y)]; on V the bracket is at most C|x-z||x-y|^{-s-1} by the mean value theorem, and it is multiplied by 0 or vanishes unless |x-y|<=4eps. With theta_j(x)=2^{-js}sigma(B(x,2^{j+1})) the integral is at most C∫sum_{j<=i,2^i<=4eps}2^{j-i}theta_j theta_i dsigma<=C∫∫_0^{64eps}theta^2dr/r dsigma.
Since W(sigma)<infinity, the bounds tend to 0 with eps. ∎ Consequence: R_eps nu_R->f_R in L^2(nu_R) and lim∫|R_eps nu_R|^2dnu_R=∫|f_R|^2dnu_R<=∫_{B(0,2R)}a_R^2dnu.

**F2 (Section 4.7, after (4.9)): no atoms.** Insert: Let 0<rho<1. By the estimate before (4.9), E_j[1{rho r>delta}∬_{B(0,R)^2}1{|y-z|<=rho}dnu dnu]<=rho^sE_j∫_{B(0,R)}theta_nu(y,rho)1{rho r>delta}dnu<=R^s rho^s. With (4.7) and lower semicontinuity E_P sum_{|y|<R}nu({y})^2<=R^s rho^s for every rho. So P-almost surely nu has no atoms, and (4.9) for P (pairs with y≠z) gives the finite local energy that admissibility requires.

**A1: "Lambda-nice" can be dropped in Theorem 2 for 1<s<=3.** Let sigma be finite, W(sigma)<infinity, J(sigma)=∭B_x(y,z)dsigma^3. (a) ∭|B|dsigma^3<=CW(sigma): the proof in the paper (Proposition finiteW) uses only dyadic sums. (b) 2(s-1)lim_{delta->0}∫|R_delta sigma|^2dsigma=J(sigma): the difference in (trunc) is the integral of B-2(s-1)K·K over E_delta={|x-y|>delta,|x-z|>delta,|y-z|<=delta}. The part with B tends to 0 by (a). The other one is at most C∫theta(y,delta)h_delta(y)dsigma, h_delta(y)=∫_delta^infinity(delta/r)^s theta(y,r)dr/r, and ∫theta(y,delta)^2dsigma->0, ∫h_delta^2dsigma<=C∫∫_delta^infinity(delta/r)^s theta^2dr/r dsigma->0. (c) Let F_M={x: theta(x,r)<=M for all r}. As sup_r theta(x,r)^2<=C∫_0^infinity theta^2dr/r<infinity almost everywhere, sigma(F_M^c)->0; sigma_M=sigma|F_M has growth 2^sM and W(sigma_M)<=W(sigma). By (sfW) (its derivation holds for all good pairs, integer s included, with a constant independent of the growth constant) ∬|V^g_r sigma_M|^2dr/r dsigma_M<=C(g)J(sigma_M). Let M->infinity: Fatou on the left, dominated convergence on the right. (d) With sigma=nu_R the argument of 4.4 goes through, and the rigidity lemma holds for all Radon measures. So: *for all 1<s<d no nonzero reflectionless measure has finite Wolff energy, without any growth assumption*, and (I3) holds for all s.

**F3 (wording, status lines, title of Theorem 4, Section 5).** "The exact class of random reflectionless measures that has to be excluded" and "which random measures decide N041": only one implication is proved, namely "if (a) fails, such a P exists". It is not proved that a P with (I1)–(I3) makes (a) fail. Replace by: "a class of random reflectionless measures whose emptiness implies N041 is identified". Section 5.2 is correctly marked as heuristic; "So Theorem 2 is a necessary condition for both conjectures" should read "So one expects Theorem 2 to be a necessary condition".

**F4 (wording, header, 5.1, 7, C11).** The sheet of N055 says that, along a sequence of radii, s=2 (d>=4) and a part of 8<s<d-7 for d>=23 were open, not "8<=s<d-7, d>=20": for s=8 the exponent 4+epsilon exceeds s/2, and Remark 14.23 of the growth paper covers d=20, 21, 22. Replace in all four places.

**F5 (program).** In `check_weight.py` form t0=arb(z0)*arb(x0), t1=arb(z1)*arb(x1) (now floating-point products). The header says "Lemma 5", it is Lemma 4.

**F6 (first version of Theorem 3, 2<s<7).** The exponents are smaller than those of the sheet; they must not replace them. Settled by the second version.

**F7 (credit).** Missing: P. Balodis, A. Córdoba, Adv. Math. 214 (2007), 1–39: a quadratic form with the Riesz transform and radial weights about a fixed centre, indefinite for functions of variable sign (negative multipliers in degree 1), positive for functions of constant sign. This is the same phenomenon as in Theorem 1(ii), with another kernel and another proof; it is already cited on the sheet of N041. For Lemma 7: the positive semidefinite interaction stress tensor of Riesz energies, whose trace is a multiple of the energy, is known in the literature on Euler–Riesz systems (N. J. Alves, A. E. Tzavaras, arXiv:2611.03215, (1.7)–(1.9); N. J. Alves, L. Grafakos, A. E. Tzavaras, Anal. PDE 19 (2026), 823–846). The upper bound of Lemma 7 (tensor at most trace/(s-1)) I did not find there.

**F8 (wording, 5.1).** "Finite Wolff energy means g<2s/3" describes only the behaviour at infinity. At small scales finite Wolff energy is the stronger condition (H^s on a disc has finite Riesz energy and infinite Wolff energy), so Theorem 2 does not contain Proposition 10.2 of Jaye–Nazarov II; the two results complement each other.

**F9 (cosmetic).** MAIN_READY, claim (2), omits "Lambda-nice for s<=3" (correct with A1). Ledger: "log (Section 8)" is Section 11. The empty headings 4–7 inside the log should go. Lemma 6: at kappa+s=d+1 the error at scale epsilon has a factor log(1/epsilon).

## 8. The sheets and the literature
**8.1 N055.** Sentences that change (with the exponents of the second version, Section 9):
* Head: "Along a sequence of radii ... except possibly for s=2 (when d>=4) and for 8<s<d-7 (when d>=23)" -> "... except possibly for s=2 (when d>=4)".
* Second Theorem: keep (i) (g<s-1 if s<=5, or s>=d-3, or d<=19). Replace (ii), (iii) by: g<(s+3)/2 if 5<s<7, and g<(3s-1)/4 if s>=7, for all d. (With the first version only: replace the hypothesis of (iii) by "s>=3".)
* "If 2<s<=8, or if s>2 and s>=d-7, or ..." -> "If s>2, then one of these exponents is larger than s/2"; "the integers 3<=s<=8" -> "all integers s>=3".
* "For kappa>4 the positivity fails if d is large; so for s>8 and large d this method gives no exponent above s/2" -> "For signed measures and kappa>4 the positivity fails if d is large; for positive measures and kappa=(s+1)/2, s>=7, it holds in every dimension".
* "What remains open", second item: only s=2, d>=4. The first and third items (all large R; the strong form) stay. The question as printed is NOT answered for any new s. If the addition A2 (Section 10) passes an audit, the sentence "For all large R and all other s ... we have only smaller exponents" can be sharpened (exponents up to (s-1)/2 instead of b(s)<1/2).
**8.2 N060.** No sentence changes. The growth theorems need mu(B(x,r))<=Lambda r^s, and for d-1<s<d such measures vanish anyway. New and possible as one remark: every nonzero diffuse reflectionless measure with restricted growth has infinite Wolff energy (Theorem 2 for s>3, with A1 for all s). All examples on the sheet agree with this.
**8.3 N041, N045, N050, N052, N058.** Status lines do not change. N041/N045: the proposed two sentences are correct after F3 (add "one implication only"). The sentence "kernels whose form is non-negative only for positive measures ... are not excluded" can point to Theorem 1(ii) as a first example, with a fixed centre and not sharp for planes. N052: to "infinite energy" one can add "and infinite Wolff energy". N050, N058: nothing.
**8.4 Published literature.**
* Jaye–Nazarov II (arXiv:1507.08329). Proposition 10.2: no nonzero reflectionless measure of finite Riesz energy, every s (test field x). Theorem 2 is the analogue for finite Wolff energy; it uses a singular radial field and is a different statement (F8). Proposition 3.3 there: no nonzero nice reflectionless measure for d-1<s<d, so for these s Theorems 2 and 3 are empty for nice measures. Lemma 10.1 is the model of Lemma 5. Question 10.4 is stated for all large R.
* Eiderman–Nazarov–Volberg (2014): for d-1<s<d a measure with H^s(supp mu)<infinity and bounded R^s vanishes; variational argument plus maximum principle. No statement on growth or Wolff energy of reflectionless measures; for 1<s<d-1 nothing.
* Jaye–Nazarov–Reguera–Tolsa (Memoirs 2020): Theorem 4.1 (Wolff energy bound for d-1<s<d). Their blow-up uses one limit measure and an energy density that is chosen cube by cube; the random limit with the weight (density)^2 and the identities (I1), (I2) are not there.
* Nazarov–Tolsa–Volberg (2014, s=d-1), Dabrowski–Tolsa (arXiv:2106.00303), Tolsa (arXiv:2106.00680): L^2-boundedness and beta-numbers in codimension 1, integer s; no overlap with Theorems 1–4.
* Tolsa (arXiv:2512.14534, Corollary 1.4, s=d-1): a reflectionless measure of dimension at most s+eps_s is rectifiable on the set of positive upper density, and this set is dense in the support. He remarks that it is not known whether a reflectionless measure can have upper density 0 on a set of positive measure. Theorem 2 adds that such a measure has infinite Wolff energy. This paper should be cited on the sheets of N052 and N055.
* Tolsa's ICM survey (arXiv:2607.16457), Question 4.10 (flatness for integer s, growth s): open; Theorem 3 gives a growth bound along a sequence for all integers s>=3.
* Chen–Liu–Liu (arXiv:2609.32179): integer s, finite orthogonal energy and an assumed lower growth bound. No overlap.
* Eilertsen (2000, 2001): positivity of the form for kappa=s-1 for signed functions, and its failure in high dimensions. Balodis–Córdoba (2007): F7.
I found no source with Theorem 1(ii), Theorem 2 for 1<s<=d-1, Theorem 3 for 8<s<d-7, or Theorem 4 (search of 29 December 2026, about 8 queries and the articles above).

## 9. Second version, Section 4.6 (md5 36d6f606…): Theorem 3 with g_s=s-1 (2<s<=5), (s+3)/2 (5<s<7), (3s-1)/4 (s>=7)
**Verdict: VALID.** Contradiction hypothesis as before: nu(B(0,R))<=C_0R^g for all R>=1, g<g_s=(s-1+kappa_s)/2. Own check, step by step:
* *Exponents.* beta=(s-1+kappa)/2, delta=(s+1-kappa)/2>1, 2delta-1=s-kappa>1, g<beta<s-1, kappa<s-1. kappa=4 needs s>5; for s>=7 kappa=(s+1)/2 (positive measures); for s<=5 any kappa<s-1. Consistent.
* *Step 1, (4.7').* X_R=E_p(phi_{p,R}nu) is finite for typical p (E_1, E_2 finite) and nondecreasing in R; X_R>=c rho^{-2beta}nu(B(p,rho))^2 for rho<=R. First factor of E_2: sum of r^{1-kappa+beta}=r^delta, delta>0, so <=CX_R^{1/2}R^delta; second factor <=CR^{g-s} for |p|<=R. So E_2<=CX_R^{1/2}R^{g-beta}, absorbed by Young's inequality (allowed since X_R<infinity). The condition (4.6) of the first version is no longer needed. Correct, constant independent of p.
* *Step 2.* 2(g-beta)<=g-kappa iff g<=s-1: true. For L=limsup log A/log rho in [0,delta] one gets (2-1/delta)L<=g-kappa. If g<kappa: contradiction with L>=0 (simpler than the iteration). If g>=kappa: L/delta<=(g-kappa)/(s-kappa). Then U<=C(1+A(R)^{1/delta}) on B(0,R), because the tail sum (2^iR)^{1-s+g} converges for g<s-1. (4.10') correct.
* *Step 3.* a_R<=U/R gives E_1<=CR^{-kappa}m(B(p,2R)); X_R>=X_{R_0}>0 and R^{2(g-beta)}->0; so m(B(p,2R))>=cR^kappa. Correct.
* *Step 4.* X=Phi(x)(x-p), DX=Phi I-a⊗a. Third-order Taylor formula at the midpoint: the first-order terms of a(x), a(y) cancel, all remainders are O(|z|^4/r^2) for |z|<=r and O(|z|^2) otherwise. With 2B°(X)=0: H(r)<=∬(a(x)·z)(a(y)·z)|z|^{-s-1}+C∫q_r dnu<=(s-1)^{-1}∫|a|^2dm+C∫q_r dnu by Lemma 7 (sign checked: Lemma 7 is an upper bound, as needed), and ∫|a|^2dm=rH'(r). Numerical test of the Taylor inequality in `sanity_checks.py`. Correct.
* *Step 5.* ∫_{B(p,2r)}q_r dnu<=eps_1^2m(B(p,2r))+C(eps_1)r^{1-s+2g}, m(B(p,2r))<=H(2r), 1-s+2g<kappa, H(2r)>=cr^kappa: absorption correct. Integration of (r^{-sigma}H)' with the substitution 2r: the terms over [2r_1,R] cancel, the rest is -eps∫_R^{2R}, at least -eps R^{-sigma}H(2R), since H is nondecreasing. So H(2R)>=cR^{s-1-eps}. Correct.
* *Step 6.* g+(g-kappa)/(s-kappa)<beta+(beta-kappa)=s-1, since s-kappa>1 and beta-kappa=(s-1-kappa)/2=s-1-beta. Contradiction with (4.10'). Correct.

*Remarks.* (1) For every kappa<s-1 for which the form is positive the same proof gives all g<(s-1+kappa)/2; so for s>=d-3 or d<=19 one gets s-1, as on the sheet. (2) (ii) and (iii) of the second Theorem on the sheet of N055 are contained in the new statement. (3) The order of quantifiers is as in Section 5; again only the upper limit is treated.

## 10. What the method gives for ALL large R (auditor's addition A2; not part of the target; needs its own audit)
**Proposition.** Let 2<s<d, let nu≠0 be Lambda-nice and reflectionless. Let 1<kappa<s-1, kappa≠2, be such that Q_p(mu)>=c_0 sup_t(t^{-beta}mu(B(p,t)))^2 for all p and all positive finite nice mu with compact support, beta=(s-1+kappa)/2, delta=(s+1-kappa)/2. Put G=beta/(2delta) if kappa>2 and G=min(beta/(2delta),kappa-1) if kappa<2. Then lim_{R->infinity}R^{-g}nu(B(0,R))=infinity for every g<G.
With Theorem 1, in every dimension: G=s-2 (2<s<=3), (s-1)/2 (3<=s<=5), (s+3)/(2(s-3)) (5<s<=7), (3s-1)/(2(s+1)) (s>=7). If s>=d-3 or d<=19 (positivity for all kappa<s-1, sheet of N055): G=(s-1)/2 for all s>=3. Always G<s/2, so Question 10.4 is not answered; but for integers s>=3 and for the large (s,d) the sheet has only exponents below 1/2 for all large R (0.0105 for s=3, 0.0033 for s=4; now 1 and 1.5).

*Proof.* Suppose nu(B(0,R_j))<=C_0R_j^g, R_j->infinity, g<G. Fix a small eps>0; C may depend on eps, not on j.
(1) *Scale.* A(rho)=sup{r^{-beta}nu(B(x,r)): |x|<=rho, 0<r<=rho}; a_0<=A(rho)<=Lambda rho^delta for rho>=rho_0. For large j there is rho in [R_j^{1-eps},R_j/200] with A(100rho)<=HA(rho), H=100^{2delta/eps}; otherwise A(R_j)>=cR_j^{2delta}. Put A=A(rho), M=nu(B(0,20rho))<=C_0R_j^g<=C_0rho^{g'}, g'=g/(1-eps).
(2) *Centre.* Choose |x_0|<=rho, r_0<=rho with nu(B(x_0,r_0))>=Ar_0^beta/2. Niceness gives r_0^delta>=a_0/(2Lambda), so nu(B(x_0,r_0))>=c>0. The points x of this ball with nu(B(x,1))<rho^{-d-1} have total mass at most C/rho. So there is p in B(x_0,r_0) with nu(B(p,1))>=rho^{-d-1}. Let S=B(p,8rho), phi=phi_{p,2rho}. For x in S, r<=16rho: nu(B(x,r))<=min(Lambda r^s,HAr^beta); so ∫_S|x-y|^{1-s}dnu(y)<=CA^{1/delta}.
(3) *The constant.* For Lipschitz X with support in B(p,4rho) let B^p(X)=(1/2)∬_{SxS}K(x-y)·(X(x)-X(y))dnu dnu+∫X(x)·∫_{S^c}[K(x-y)-K(p-y)]dnu(y)dnu(x). It vanishes if ∫X dnu=0, so B^p(X)=c·∫X dnu with a vector c. Testing with (c/|c|)phi_{p,t}, 1<=t<=rho: |c|<=C (nu(B(p,2t))/nu(B(p,t)))·(A^{1/delta}/t+At^{-delta}+Lambda t/rho). As rho^{-d-1}<=nu(B(p,1)) and nu(B(p,rho))<=C rho^s, every interval [t_1,t_1rho^eps] in [1,rho] contains a t with quotient <=C. With t_1=min{(rho A^{1/delta})^{1/2}rho^{-eps},rho^{1-eps}} we get |c|<=C rho^{(delta+1)eps}(A^{1/delta}/rho)^{1/2}.
(4) *Test with phi^2X_p.* (For nice nu every p is admissible in Lemma 6: the errors at scale e near p are O(e^{s-kappa}+e^{s+1-kappa}).) As B(x_0,r_0) lies in B(p,2r_0) and phi=1 on B(p,2rho),
 c_1A^2<=Q_p(phi nu)<=C(E_1+E_2+T+|c|F), where
 E_1<=C rho^{-kappa}MA^{1/delta} (pairs in S, |x-p|>=rho); E_2<=C rho^{-s}MF (pairs in S, |x-p|<rho, |y-p|>2rho);
 F=∫_{B(p,4rho)}|x-p|^{1-kappa}dnu<=C min{A rho^delta, M^{delta/beta}A^{(kappa-1)/beta}};
 T=C Lambda rho^{-1}∫_{B(p,4rho)}|x-p|^{2-kappa}dnu (tidal field), at most C rho^{-1}M^{(delta+1)/beta}A^{(kappa-2)/beta} if kappa>2 and C rho^{1-kappa}M if kappa<2.
The bounds for F and T are dyadic sums of r^{1-kappa}min(HAr^beta,M) and r^{2-kappa}min(HAr^beta,M); note beta+1-kappa=delta>0, kappa>1.
(5) *Conclusion.* One of the four terms is at least c_1A^2/(4C). This means
 E_1: A^{2-1/delta}<=C rho^{g'-kappa}; E_2: A<=C rho^{g'-beta}; T: A^{2-(kappa-2)/beta}<=C rho^{g'(delta+1)/beta-1}, or A^2<=C rho^{g'+1-kappa} if kappa<2; |c|F: A^{2-1/(2delta)-(kappa-1)/beta}<=C rho^{(delta+1)eps-1/2+g'delta/beta}.
All powers of A on the left are positive (delta>1, kappa-1<beta) and A>=a_0. So each line is impossible for large j if g'<min(kappa,beta), g'<beta/(delta+1) (or g'<kappa-1) and g'<beta/(2delta)-eps(delta+1)beta/delta. As beta/(2delta) is smaller than beta/(delta+1) and beta, and at most kappa if 2<=kappa<=s-1, all conditions hold for g<G and small eps. ∎
(`exponents_all_R.py` checks the relations between the exponents numerically and prints a table.)

*What stops the method at (s-1)/2.* The two terms T and |c|F: a tidal field of size Lambda|x-p|/R and a constant field of size (A^{1/delta}/R)^{1/2} of the far mass, about which only niceness is known. If c=0 were known, the exponent for s>=7 would rise to beta/(delta+1)=(3s-1)/(s+5). For s/2 one needs information on the far mass beyond niceness.

## 11. Final paragraphs
**(1) Does the text answer the questions of the sheets?** N055, Question 10.4 as printed asks for mu(B(0,R))>=R^{s/2+eps} for all sufficiently large R. The text proves this only along a sequence R_j->infinity, but now for all s>2, integer or not, in every dimension; before, a part of 8<s<d-7 (d>=23) was open. For a sequence only s=2 (d>=4) is left. For all large R nothing is proved in the text (Section 10 gives exponents up to (s-1)/2<s/2); the strong form eps=s/2 is untouched. N041, N045 (open for d>=58, s>14, d-s>14, up to some settled pairs): Theorem 2 removes one possible obstruction, Theorem 4 turns the problem into the exclusion of a class of random reflectionless measures with infinite Wolff energy; neither decides a new pair (s,d). N050, N058: no change. N060: no change; a remark on infinite Wolff energy is possible.

**(2) Novelty and credit.** As far as a short search shows, new are: Theorem 1(ii) (coercivity for positive measures by splitting off a pointwise positive kernel and dominating the rest by translates in log|x-p|), Theorem 2 for 1<s<=d-1, Theorem 3 for 8<s<d-7 and with larger exponents for 5<s<d-3, d>=20, and the random limit with the cocycle (density)^2. To be credited: Jaye–Nazarov I, II (definition, Lemma 10.1, Proposition 10.2, blow-up method), Eilertsen and Maz'ya (diagonalization, signed functions), Balodis–Córdoba (positivity only for functions of constant sign), Chousionis–Prat–Tolsa and Jaye–Nazarov–Tolsa for the square functions behind the case s<=3, Tolsa 2025/26 for reflectionless measures in codimension 1, Alves–Tzavaras and Alves–Grafakos–Tzavaras for the interaction stress tensor. The case s<=3 of Theorem 2 rests on a paper of this project (`paper/riesz-square-function`), not on a refereed source.

**Not checked.** Sections 5.2, 5.3, 6, 10 and the log (heuristics, not used in proofs) were read, not verified; the numbers of `sanity_positive_measures.py` were reproduced, but they are only a test. The positivity statements of the sheet of N055 for s>=d-3 or d<=19 are used only in Section 10 and were not re-proved.

End of the audit: Tuesday 29 December 2026, 20:07 PT. Programs: `n041C_audit_code/` (own_check_weight.py, sanity_checks.py, tails_and_maximum.py, limit_of_positivity.py, limit_of_positivity_2.py, exponents_all_R.py).
