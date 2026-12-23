Curated by Paata Ivanisvili

# N053: the kernel conj(z)/z^2 on AD-regular sets. A conservation law, and rectifiability for all asymptotically piecewise smooth sets

Constructor A, second attack. Main problem of the task: N053 (N054 and N060 were not touched). Started Monday 21 December 2026, 22:24 PT; first complete version Tuesday 22 December 2026, 02:27 PT; revised 02:48 PT (last step of Theorem C, uniform rectifiability in Theorem A, exact form of Huovinen's set; no claim changed).

**Status: PARTIAL (the question of the sheet stays open).** Proved:
(A) there are compact AD-regular measures (concentric circles with radii in golden ratio squared) for which T_K 1 = 0 almost everywhere. So the plan "classify the AD-regular reflectionless measures as lines and 60-degree stars" of the first pass is not available.
(B) a conservation law for reflectionless measures: a bounded density h, equal to theta^2 e^{-4 i alpha} on rectifiable parts (theta = linear density, alpha = angle of the tangent), whose means are transported from one scale to all smaller scales.
(C) if T_K is bounded on an AD-regular mu which is not uniformly rectifiable, then some blow-up limit of mu is reflectionless, has CONSTANT h, and is not contained in a line.
(D), (E) such a limit is never piecewise C^1. Hence no AD-regular set all of whose blow-up limits are piecewise C^1 is an example for N053. This removes the class "sets of Huovinen type", which the sheet lists as open: Huovinen's set itself, and every construction in which, at step k, each curve is replaced by N_k -> infinity small copies of piecewise C^1 patterns.
Not claimed: that a non-flat reflectionless AD-regular measure with constant h does not exist. This is exactly what is missing for a negative answer to N053 (Section 7).

---

# 1. Claims (self-contained; definitions first)

K(z) = conj(z)/z^2, c(z) = 1/z. dA = area, d = d/dz, dbar = d/d(conj z). Discs are open. mu is *AD-regular* if C_0^{-1} r <= mu(B(x,r)) <= C_0 r for x in E = supp mu, 0 < r <= diam E, r < infinity.
T_K is *bounded on L^2(mu)* if all truncations int_{|x-y|>eps} K(x-y)f(y)dmu(y) have norm <= C_1 on functions with bounded support.

For nu AD-regular with unbounded support:
    C_nu(z) = int [ 1/(z-w) + 1_{|w|>1}/w ] dnu(w),     u_nu(z) = int [ K(z-w) + 1_{|w|>1} conj(w)/w^2 ] dnu(w),
absolutely convergent for a.e. z and in L^p_loc(dA) for p < infinity; dbar C_nu = pi nu, dbar u_nu = - d C_nu.
nu is *reflectionless* if for one number lambda the function u = u_nu - lambda satisfies

    (1)   dbar(u C_nu) + (1/2) d(C_nu^2) = 0.

nu has *constant h* if moreover, for one number h_0 and the same u,

    (2)   dbar(u C_nu^2) + (1/3) d(C_nu^3) = -(2 pi^3/3) h_0 nu.

Both conditions are unchanged if a constant is added to C_nu (for (2) use (1) and dbar u + d C_nu = 0). lambda is unique, since dbar(lambda' C_nu) = pi lambda' nu.
W(mu) = weak limits of mu_{x_i,s_i}, mu_{x,s}(A) = s^{-1}mu(x+sA), x_i in E, s_i/diam E -> 0.

**Theorem A.** x = (3-sqrt5)/2. The sum mu_* of H^1 on the circles |z| = x^i, i >= 0, is AD-regular and compactly supported, T_K is bounded on L^2(mu_*), and p.v. K*mu_* = 0 mu_*-a.e.
General rings: radii r_0>r_1>... with r_{i+1} <= q r_i, q<1, uniform masses m_i>0, sum m_i < infinity: p.v. K*mu = 0 on all circles iff (1/2)m_i r_i^2 = sum_{j>i} m_j (r_i^2-2r_j^2) for all i.

**Theorem B.** nu AD-regular, unbounded support, reflectionless. (a) dbar(uC_nu^2)+(1/3)d(C_nu^3) = -(2pi^3/3) h nu with |h| <= C(C_0). (b) Where supp nu is a C^1 arc, nu = theta H^1 and h = theta^2 e^{-4i alpha} a.e. (c) If nu is 1-periodic, lies in a strip and has mass D per period, then the integral of h over a period is D^3; so for piecewise C^1 nu the mean of theta^2 e^{-4i alpha} is D^2 and ess sup theta >= D.

**Theorem C.** mu AD-regular, T_K bounded on L^2(mu), mu not uniformly rectifiable (UR). Then W(mu) contains a reflectionless nu with constant h whose support is not contained in a line.

**Theorem D.** nu AD-regular, unbounded support, reflectionless, constant h_0; X closed and discrete; every point of supp nu \ X has a neighbourhood in which supp nu is a C^1 arc. Then nu = D H^1|_L for a line L of direction e^{i alpha}, and h_0 = D^2 e^{-4i alpha}.

**Corollary E.** mu AD-regular; every nu in W(mu) is, off a closed discrete set, locally a C^1 arc. If T_K is bounded on L^2(mu), then mu is UR. The hypothesis holds for Huovinen's set [Huo01, Theorem 3.1], which is purely unrectifiable; so T_K is unbounded on it.

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem A | [proved] | David: singular integrals are bounded on regular curves (for the boundedness only) |
| Theorem B | [proved] | nothing |
| Theorem C | [proved] | Hytonen-Kairema adjacent dyadic systems; Melnikov's identity; David-Semmes: the geometric lemma (Carleson condition for beta_1) implies UR |
| Theorem D | [proved] | nothing |
| Corollary E | [proved] | Theorem C, D |
| identity (3.6) tested on closed curves, 1e-14; row of vertical segments, mean theta^2 = 1.00000; rings, 1e-12 | [numerical] | code_A/ |
| rows of ring beads with bounded densities | [failed] | excluded by Theorem B(c) |
| "a reflectionless AD-regular nu with constant h is a line" | [open] | would settle N053 (answer no) |

---

# 3. Identities; Theorem B

C, C', c_1,... are constants that depend only on C_0 (and C_1 when T_K is involved); they may change from line to line. |K(w)| = |c(w)| = 1/|w|; first derivatives are bounded by 3/|w|^2.
dbar K = p.v. w^{-2} and d c = -p.v. w^{-2} as distributions: both functions are homogeneous of degree -1, and there is no point mass because int e^{-3i t}e^{i t}dt = 0 and int e^{-i t}e^{-i t}dt = 0. dbar c = pi delta_0.

**Lemma 3.1 (triangle identity).** For distinct x,y,z in C the sum over the three vertices of K(x-y)c(x-z)+K(x-z)c(x-y) is 0.

*Proof.* Put a=x-y, b=y-z, e=z-x, so a+b+e=0. The terms at x, y, z are -(1/(ae))(conj a/a + conj e/e), -(1/(ab))(conj a/a + conj b/b), -(1/(be))(conj b/b + conj e/e).
Their sum is -(1/(abe)) [ (conj a/a)(b+e) + (conj b/b)(a+e) + (conj e/e)(a+b) ] = (1/(abe)) conj(a+b+e) = 0. QED

For phi in C_c^infinity(C) and distinct x_1,x_2,x_3 put s_phi(x_1,x_2,x_3) = sum_i phi(x_i)[K(x_i-x_j)c(x_i-x_k)+K(x_i-x_k)c(x_i-x_j)], {i,j,k}={1,2,3}.

**(3.1)** |s_phi| <= 8 ||grad phi||_inf / (longest side). *Proof.* Let x_1,x_2 be the end points of the shortest side a, let b be the third side at x_2 and e the longest side; b >= e/2. By Lemma 3.1 we may replace phi by phi-phi(x_1). The bracket at x_2 is at most 2/(ab), the one at x_3 at most 2/(b * |x_3-x_1|) with |x_3-x_1| >= e/2 as well.
So |s_phi| <= ||grad phi|| ( a*2/(ab) + |x_3-x_1| * 2/(b|x_3-x_1|) ) <= 8||grad phi||/e. QED

**Lemma 3.2.** Let sigma be a finite measure without atoms, supported in an AD-regular set E, sigma(B(z,r)) <= C r for all z, r. Let u_1=K*sigma, C_1=c*sigma. For phi in C_c^infinity:
(i) -int (u_1C_1 dbar phi + (1/2)C_1^2 d phi)dA = (pi/2) iint K(x-y)(phi(x)-phi(y)) dsigma dsigma;
(ii) -int (u_1C_1^2 dbar phi + (1/3)C_1^3 d phi)dA = (pi/3) iiint s_phi dsigma^3;
(iii) -int C_1^2 dbar phi dA = pi iint (phi(x)-phi(y))/(x-y) dsigma dsigma.

*Proof.* For fixed distinct points the functions K(z-x)c(z-y), etc. are locally integrable and smooth off the points. Off the points dbar[(1/2)(K(z-x)c(z-y)+K(z-y)c(z-x))]+(1/2)d[c(z-x)c(z-y)] = 0 because dbar K = -d c and dbar c = 0. At x the principal value parts of dbar K and d c cancel for the same reason, and dbar c gives (pi/2)K(x-y)delta_x; at y it gives (pi/2)K(y-x)delta_y.
For three points the function (1/3)sum_i K(z-x_i)c(z-x_j)c(z-x_k) and (1/3)prod c(z-x_i) give in the same way (pi/3) sum_i [K(x_i-x_j)c(x_i-x_k)+K(x_i-x_k)c(x_i-x_j)] delta_{x_i}. For (iii), dbar[c(z-x)c(z-y)] = pi c(x-y)(delta_x-delta_y).
Integrate in x,y,(x_3) and symmetrize. Fubini is allowed since int dsigma(w)/|z-w| <= C(1+log^+(C/dist(z,E))) is in L^p_loc(dA) for all p<inf: the area of {z in B(0,R): dist(z,E)<t} is at most C_R t, t<1. The sets where two points coincide have measure 0. QED

**Splitting.** Let nu be AD-regular with unbounded support, u = u_nu - lambda, C = C_nu. In a disc B(x,rho/2) we write u = u_1+g, C = C_1+f, where u_1=K*sigma, C_1=c*sigma, sigma = nu|_{B(x,rho)}. Then f is holomorphic, g is smooth, dbar g = -f', and |grad^m f|, |grad^m g| <= C_m rho^{-m} for m>=1. A computation with the product rule, using dbar u_1=-d C_1, dbar g=-f', dbar f=0, gives

(3.2) dbar(uC)+(1/2)d(C^2) = [dbar(u_1C_1)+(1/2)d(C_1^2)] + pi g sigma;
(3.3) dbar(uC^2)+(1/3)d(C^3) = [dbar(u_1C_1^2)+(1/3)d(C_1^3)] + 2f[dbar(u_1C_1)+(1/2)d(C_1^2)] + g dbar(C_1^2) + 2 pi f g sigma.

(In (3.3) the coefficients of C_1^2, 2fC_1, f^2 contain dbar g + f' = 0, and f^2(dbar u_1+dC_1)=0.)

**Proof of Theorem B(a).** Let x in E=supp nu, r>0, phi in C_c^infinity(B(x,r)), |grad phi| <= 1/r, and use the splitting with rho=4r. Adding a constant to C we may assume f(x)=0, so |f| <= C on B(x,r).
*g is bounded.* Take 0<=phi_0<=1 in C_c^infinity(B(x,r)), phi_0=1 on B(x,r/2), |grad phi_0|<=4/r. By (1), (3.2) and Lemma 3.2(i), pi int g phi_0 dnu = -(pi/2)iint_{B(x,4r)^2}K(y-y')(phi_0(y)-phi_0(y')), which is at most C r^{-1}r^2. As g varies by at most C on B(x,r) and int phi_0 dnu >= cr, |g| <= C on B(x,r).
On B(x,r) we have |u|+|C| <= C(1+log(8r/dist(z,E))) and area{z in B(x,r): dist(z,E)<tr} <= Ctr^2. So |int(uC^2 dbar phi+(1/3)C^3 d phi)dA| <= C r. Thus the distribution Lam = dbar(uC^2)+(1/3)d(C^3) satisfies |<Lam,phi>| <= Cr for such phi, and it is supported on E, since off E both terms are smooth and cancel.
Let now phi in C_c^infinity(C). For small r choose a partition of unity {chi_j} near E with supports in discs B(x_j,r), x_j in E, |grad chi_j|<=C/r, bounded overlap. Then phi chi_j = phi(x_j)chi_j+(phi-phi(x_j))chi_j, and |<Lam,(phi-phi(x_j))chi_j>| <= C r^2||grad phi||; there are at most C_phi/r relevant j. So |<Lam,phi>| <= C sum_j|phi(x_j)|nu(B(x_j,r)) + C_phi r, which tends to at most C int|phi|dnu. Hence Lam = (bounded density) nu. QED

**(b).** Let supp nu in U be the C^1 arc Gamma. The upper bound of AD-regularity gives nu <= C H^1 on Gamma, so nu = theta H^1, and the lower bound gives theta >= c. Let x be a point of Gamma that is a Lebesgue point of theta and of h (with respect to nu); this is nu-almost every x.
Put nu_r = r^{-1}nu(x+r.), u_r(z)=u(x+rz), C_r(z)=C(x+rz)-const(r). Then (1) and dbar(u_rC_r^2)+(1/3)d(C_r^3) = -(2pi^3/3)h(x+r.)nu_r hold. As r->0, nu_r -> nu_0 = theta(x)H^1|_L, L the line through 0 parallel to the tangent, and h(x+r.)nu_r -> h(x)nu_0 weakly.
For fixed rho split u_r, C_r as above on B(0,rho/2). By the argument of (a) the smooth parts g_r, f_r (with f_r(0)=0) are bounded with all derivatives; pass to a subsequence. The parts K*(nu_r|_{B(0,rho)}), c*(nu_r|_{B(0,rho)}) converge in L^p(B(0,rho/2)): cut the kernels at |z-w|=tau; the smooth parts converge uniformly and the rest is small in L^p uniformly in r.
So we get limits u_0,C_0 which satisfy (1) and (2) for nu_0 with h_0=h(x); u_0-u_{nu_0} and C_0-C_{nu_0} are constant (their derivatives are the convergent far integrals).
It remains to compute h_0 for nu_0 = D H^1|_L, L of direction e^{i alpha}. For alpha=0: C = -+ i pi D and u = -+ i pi D + const for +-Im z>0, and (1) forces const=0: the jump of uC+... gives dbar(uC)+(1/2)d(C^2) = pi const nu_0. Then uC^2 = C^3 = +- i pi^3D^3, and with dbar = (i/2)d_y, d = -(i/2)d_y on functions of y,
dbar(uC^2)+(1/3)d(C^3) = (i/2)(2i pi^3D^3)(1-1/3) H^1|_R = -(2/3)pi^3D^3 H^1|_R, so h_0=D^2.
For general alpha substitute z=e^{i alpha}z': C = e^{-i alpha}C', u = e^{-3i alpha}u', dbar = e^{i alpha}dbar', d = e^{-i alpha}d'. Hence h_0 = D^2e^{-4i alpha}. QED

**(c).** Sum over the periods symmetrically: sum_n c(z-n) = pi cot(pi z), sum_n K(z-n) = pi cot(pi z) - 2 pi^2 i y/sin^2(pi z) (y=Im z). So, up to constants, C_nu and u_nu are the integrals of these odd kernels over one period; they tend to -+ i pi D as y -> +-infinity, exponentially fast.
Write nu_P for nu restricted to a period strip P={0<=x<1}, K_per, c_per for these two odd kernels (dbar K_per=-d c_per, both 1-periodic), and u' = int K_per(z-w)dnu_P(w), C' = int c_per(z-w)dnu_P(w). So u = u'-lambda' for a number lambda', and we may take C = C'.
*lambda'=0.* Let phi=psi(x)chi(y), psi in C_c^infinity(R) with sum_n psi(x+n)=1, chi in C_c^infinity(R), chi=1 near [-H,H], where supp nu lies in |y|<H. By the computation of Lemma 3.2(i) and (3.2) for the periodic kernels, (1) tested with phi reads (1/2)iint_{P x P}K_per(w-w')(Phi(w)-Phi(w'))dnu dnu = lambda' int_P Phi dnu, Phi(w)=sum_nphi(w+n)=chi(y). As Phi=1 on supp nu, the left side is 0 and lambda' D=0.
Now test (2'): dbar(uC^2)+(1/3)d(C^3) = -(2pi^3/3)h nu with the same phi. uC^2 and C^3 are 1-periodic in x and sum_npsi'(x+n)=0, so the terms with psi' cancel, and the left side is -int_0^1 int (uC^2 (i/2)chi' - (1/3)C^3(i/2)chi') dy dx. For y>H the bracket uC^2-(1/3)C^3 has x-mean (2/3)i pi^3D^3: all the functions are 1-periodic series in e^{2 pi i z} with coefficients polynomial in y and only non-negative powers, so only the constant terms contribute. For y<-H it is -(2/3)i pi^3D^3.
As int_{y>H}chi'=-1 and int_{y<-H}chi'=1, the result is -(2/3)pi^3D^3. By (a) it equals -(2pi^3/3)int_period h dnu. So int_period h dnu = D^3. The other statements follow from (b), since |h|=theta^2 and nu(period)=D. QED

**(3.6) Remark (what is behind it).** For a finite measure theta H^1 on smooth closed curves the same computation gives int u_pv C_pv dmu = (pi^2/3) int theta^2 e^{-4i alpha} dmu (principal values). This was tested numerically to 1e-14 for non-reflectionless examples (`code_A/test_identity.py`).

# 4. Theorem A (rings)

**Lemma 4.1.** Let sigma be the uniform probability measure on |w|=r. Then K*sigma(z) = 0 for |z|<r and K*sigma(z) = (|z|^2-2r^2)/z^3 for |z|>r; for |z|=r the principal value of K*sigma(z) is -r^2/(2z^3), the mean of the two one-sided limits.

*Proof.* For |z|<|w|, K(z-w) = (conj z - conj w)w^{-2} sum_{n>=0}(n+1)(z/w)^n, and the means of w^{-2-n} and conj w w^{-2-n} = r^2w^{-3-n} over the circle vanish. For |z|>|w|, K(z-w) = (conj z-conj w)z^{-2}sum(n+1)(w/z)^n; the mean of w^n is 1 for n=0 and 0 for n>=1, the mean of conj w w^n is r^2 for n=1 and 0 otherwise. So the mean is conj z/z^2-2r^2/z^3.
For |z|=|w|=r: conj z-conj w = -r^2(z-w)/(zw), so K(z-w) = -r^2/(zw(z-w)). With w=ze^{it}, 1/(e^{it}(1-e^{it})) = e^{-it}+1/(1-e^{it}) = e^{-it}+1/2+(i/2)cot(t/2), whose symmetric principal value mean is 1/2. QED

**Proof of Theorem A.** By Lemma 4.1 the principal value on the circle |z|=r_i is z^{-3}[ sum_{j>i}m_j(r_i^2-2r_j^2) - (1/2)m_ir_i^2 ]; the circles j<i contribute 0. (The sums converge; r_{i+1}<=qr_i gives the convergence of the principal value of the whole measure at every point of the circles.) This is the general statement.
For r_i=x^i and m_i=2 pi x^i the condition is sum_{n>=1}x^n(1-2x^{2n}) = 1/2, that is x/(1-x)-2x^3/(1-x^3) = 1/2. For x^2=3x-1 we have x^3=8x-3. Let g=1-x; since x = (3-sqrt5)/2 = ((sqrt5-1)/2)^2 and g=(sqrt5-1)/2, x/(1-x)=g=1-x.
Also 2x^3/(1-x^3) = (16x-6)/(4-8x) = (8x-3)/(2-4x). The equation 1/2-x = (8x-3)/(2-4x) is (1-2x)^2 = 8x-3, i.e. 4x^2-12x+4=0, which holds.
AD-regularity: for z on the circle x^i and s <= x^i(1-x)/2 the disc B(z,s) meets only this circle, and mu_*(B(z,s)) is comparable with s; for larger s compare with mu_*(B(0,Cs)), which is comparable with s. The support contains 0, and mu_*(B(0,s)) is comparable with s, s<=1.
supp mu_* is contained in a regular curve: start at the point 1, run once around |z|=1, then along the real axis from 1 to x, once around |z|=x, along the axis from x to x^2, and so on, and end at 0. This curve has finite length, passes at most twice through every point, and by the above the length of its part in any disc of radius s is at most Cs.
K is smooth off 0, odd and homogeneous of degree -1. So T_K is bounded on L^2(mu_*) ([D84]; also [DS1, Section 1, Theorem, (C7) => (C1)]). QED

*Remarks.* (i) mu_* is not contained in a finite union of lines, so the conjecture "ML-" of the first pass (every AD-regular K-reflectionless measure is a line or an equal-weight 60-degree three-star) is false; the two-sided version (all i in Z) has unbounded support and satisfies (1).
(ii) For r_i given, the masses are determined by the recursion from inside; so there are infinitely many free parameters.
(iii) One could try to use rings as beads: replace every circle by a row of N_k small rings. Theorem B(c) shows that this cannot work with bounded densities: an exactly reflectionless row has ess sup theta >= D, and equality forces theta = D and e^{-4i alpha} = 1 almost everywhere, impossible for closed curves.

# 5. Theorem C

mu is AD-regular with support E, and T_K is bounded on L^2(mu). C depends on C_0 and C_1. delta = 1/100, s_k = delta^k.

## 5.1. Cubes
By Hytonen-Kairema [HK12, Theorem 4.1 (with Theorem 2.2)], applied to the metric space E, there are finitely many families D^t = union over k in Z of D^t_k, t=1,...,M, and constants 0<a<1<A such that
(i) each D^t_k is a partition of E, and each cube of D^t_{k+1} lies in one cube of D^t_k (its *parent*); (ii) every Q in D^t_k has a centre z_Q in Q with E∩B(z_Q,a s_k) ⊂ Q ⊂ B(z_Q,A s_k); (iii) for all x in E, r>0 there are t and Q in D^t with E∩B(x,r) ⊂ Q and diam Q <= A r.
If E is bounded let k_E be the largest k with a s_k > diam E; then D^t_k={E} for k<=k_E. If E is unbounded let k_E=-inf. *We only use generations k >= k_E.* Then mu(Q) is comparable with s_k for Q in D^t_k. If Q is not E, then diam Q >= c s_k (otherwise mu(Q)<=C diam Q would contradict mu(Q)>=c s_k), so the generation of the cube in (iii) satisfies C^{-1}r <= s_k <= C r for r<=diam E.
Centres of different cubes of D^t_k have distance at least a s_k.

**Lemma 5.1.** mu{x in Q: dist(x,E\Q) <= tau s_k} <= C tau^{eta_0} mu(Q) for Q in D^t_k, 0<tau<=1, with eta_0>0 depending on C_0.
*Proof.* Fix p with 2A s_{j+p} <= a s_j/2. If Q' in D^t_j, Q'⊂Q, let Q'' be the cube of D^t_{j+p} containing z_{Q'}; for x in Q'' the disc B(x,a s_j/2) lies in B(z_{Q'},a s_j), so dist(x,E\Q) >= a s_j/2. Start with G_0=Q and obtain G_{m+1} from G_m by removing Q'' from every Q' in D^t_{k+mp} contained in G_m; G_m is a union of cubes of generation k+mp, and mu(G_{m+1}) <= (1-c)mu(G_m).
The set in the lemma is contained in G_m as long as a s_{k+(m-1)p}/2 > tau s_k. QED

## 5.2. Atoms
Fix n. For R in D^t_k, k_E<=k<n, let P(R) be the set of P in D^t_n with P⊂R; m_P=mu(P), z_P the centre. For z in C and r>=a s_n: sum_{|z_P-z|<=r}m_P <= Cr. Hence
(5.1) sum_{|z_P-z|>=r} m_P|z_P-z|^{-2} <= C/r, and sum_{r<=|z_P-z|<=r'} m_P|z_P-z|^{-1} <= C(1+log(r'/r)).
For P in P(R) put, with w = z_P-z_{P'} and sums over P' in P(R), P' != P,
    u(P)=sum m_{P'}K(w),   v(P)=sum m_{P'}/w,   kappa(P)=sum m_{P'}^2 K(w)/w,   G=uv-kappa.
|kappa|<=C by (5.1) and m_{P'}<=Cs_n. For functions f on P(R) let Ef = mu(R)^{-1}sum m_Pf(P) and, for a cube Q of D^t of generation j in [k,n], Q⊂R, f_Q = mu(Q)^{-1}sum_{P⊂Q}m_Pf(P). Put
    U_Q=u_Q,  V_Q=v_Q,  h_Q=G_Q-U_QV_Q,   sigma^2(R)=E|u|^2,  V(R)=E|v|^2.
U_R=V_R=0 because K and c are odd. All these quantities depend on n and R; this is suppressed.
(5.2) For x in P in P(R): |u(P)-int_{y in R,|x-y|>4As_n}K(x-y)dmu(y)| <= C, and the same with v and c.
(For |w|>=8As_n compare K(z_P-z_{P'}) with K(x-y), y in P', and use (5.1); there are at most C other P', each contributes at most C.) So sigma^2(R) <= C, since T_K is bounded.

**Lemma 5.2.** (a) |h_Q|<=C. (b) If Q^ is the parent of Q, Q^⊂R, then |U_Q-U_{Q^}|+|V_Q-V_{Q^}|<=C. (c) (|u-U_Q|^2)_Q<=C. (d) If Q_1,Q_2⊂R are cubes of generations j_1,j_2 that lie in a disc of radius r>=max(s_{j_1},s_{j_2}), then |V_{Q_1}-V_{Q_2}|<=C(1+log(r/min(s_{j_1},s_{j_2}))).
*Proof.* Let Q have generation j. For P⊂Q let d(P)=min|z_P-z_{P'}| over P'⊂R\Q and l(P)=1+log^+(s_j/d(P)). Since d(P)>=as_n and dist(x,E\Q)<=As_n+d(P)<=Cd(P) for x in P, Lemma 5.1 gives (l^p)_Q<=C_p for p=1,2,4.
Write u=u^i+u^e, v=v^i+v^e on Q, with sums over P'⊂Q and over P'⊂R\Q. By (5.1), for P,P'⊂Q:
(5.3) |v^e(P)-v^e(P')| <= C(l(P)+l(P')); and <= C|z_P-z_{P'}|/d(P) if |z_P-z_{P'}|<=d(P)/2; the same for u^e.
(For the first bound split the sources at distance CAs_j from z_Q; for the far ones use the gradient.)
(u^i)_Q=(v^i)_Q=0. By Lemma 3.1 the sum of m_P m_{P'}m_{P''}K(z_P-z_{P'})c(z_P-z_{P''}) over distinct P,P',P''⊂Q is 0, so (u^iv^i)_Q=(kappa^i)_Q, where kappa^i is the part of kappa with P'⊂Q. Hence
    h_Q = -(kappa^e)_Q + (u^i(v^e-V_Q))_Q + ((u^e-U_Q)v^i)_Q + [(u^ev^e)_Q-(u^e)_Q(v^e)_Q].
The first term is bounded, the last one is a covariance and is at most C(l^2)_Q. By oddness (u^i(v^e-V_Q))_Q = (2mu(Q))^{-1}sum_{P,P'⊂Q}m_Pm_{P'}K(w)(v^e(P)-v^e(P')).
The pairs with |w|<=max(d(P),d(P'))/2 contribute at most C mu(Q)^{-1}sum_Pm_P sum_{|w|<=d(P)/2}m_{P'}/d(P)<=C; the other pairs at most C mu(Q)^{-1}sum_Pm_Pl(P)sum_{d(P)/2<|w|<=2As_j}m_{P'}/|w| <= C(l^2)_Q. The third term is similar. This proves (a).
(b): U_Q=(u^e)_Q. Sources in Q^\Q contribute at most C(l)_Q; the sources in R\Q^ give two averages, over Q and over Q^, of a function that satisfies (5.3) for Q^. (c): u^i is bounded in L^2(Q) by (5.2) for Q in place of R, and |u^e-U_Q| <= C(l+(l)_Q). (d): sources at distance more than 4r from the disc change by at most C over the disc; the sources P' with distance <=4r contribute to V_{Q_i}=(v^e)_{Q_i} at most C((l)_{Q_i}+log(r/s_{j_i})). QED

**Lemma 5.3.** Let h_j(P)=h_Q, U_j(P)=U_Q, V_j(P)=V_Q for P⊂Q, Q in D^t_j, k<=j<=n. Then
sum_{j=k+1}^n E|U_j-U_{j-1}|^2 = sigma^2(R) <= C, sum_j E|V_j-V_{j-1}|^2 = V(R), and sum_j E|h_j-h_{j-1}|^2 <= C(1+V(R)^{1/2}).
*Proof.* U_j,V_j and G_j (averages of G) are martingales for E with U_n=u, V_n=v, U_k=V_k=0; this gives the first two formulas. Let x=U_j-U_{j-1}, y=V_j-V_{j-1}. Then h_j-h_{j-1} = (G_j-G_{j-1})-U_{j-1}y-V_{j-1}x-xy. Let E_{j-1} be the conditional expectation on D^t_{j-1}; d_j := E_{j-1}(h_j-h_{j-1}) = -E_{j-1}(xy), N_j := h_j-h_{j-1}-d_j.
|d_j|<=C by Lemma 5.2(b), and with |h_{j-1}|<=C, E|h_j|^2 = E|h_{j-1}+d_j|^2+E|N_j|^2 >= E|h_{j-1}|^2-C E|d_j|+E|N_j|^2. Summing, sum E|N_j|^2 <= C+C sum E|d_j|, and sum_j E|d_j| <= sum_j E|x||y| <= sigma(R)V(R)^{1/2} by Cauchy-Schwarz. Finally E|h_j-h_{j-1}|^2=E|N_j|^2+E|d_j|^2 <= E|N_j|^2+CE|d_j|. QED

## 5.3. The Cauchy sums are controlled by the number of non-flat scales
For three distinct points let c_M be the Menger curvature (1/circumradius; 0 if collinear) and A_1,A_2,A_3 the angles. Then
(5.4) sum_i 2Re[c(x_i-x_j)conj c(x_i-x_k)] = c_M^2 (Melnikov),   p := sum_i 2Re[K(x_i-x_j)conj K(x_i-x_k)] = -c_M^2(1+8cosA_1cosA_2cosA_3).
*Proof of the second formula.* K(e^{i t}w)=e^{-3i t}K(w), so p is invariant under rigid motions; take x_i=rho u_i, |u_i|=1. With conj u=1/u one finds K(u_1-u_2) = -1/(u_1u_2(u_1-u_2)) and conj K(u_1-u_3) = (u_1u_3)^2/(u_1-u_3).
So K(u_1-u_2)conj K(u_1-u_3) = -u_1u_3^2/(u_2(u_1-u_2)(u_1-u_3)), and rho^2 p = -(1/e_3) sum_i u_i^2(u_j^3+u_k^3)/((u_i-u_j)(u_i-u_k)) with e_3=u_1u_2u_3. Here u_j^3+u_k^3=p_3-u_i^3, p_3=sum u_i^3, and sum_i u_i^m/((u_i-u_j)(u_i-u_k)) is the complete symmetric polynomial h_{m-2}, which is 1 for m=2 and h_3 for m=5.
So rho^2 p = (h_3-p_3)/e_3. As p_3=e_1^3-3e_1e_2+3e_3, h_3=e_1^3-2e_1e_2+e_3 and e_2/e_3=conj e_1, rho^2p = |e_1|^2-2. Finally |e_1|^2 = 3+2(cos2A_1+cos2A_2+cos2A_3) = 1-8cosA_1cosA_2cosA_3. (Checked symbolically: `code_A/perm_check.py`.) QED

(5.5) Always p >= -2c_M^2, since cosA_1cosA_2cosA_3 <= 1/8. If one angle is at least 3pi/4, then p >= 3c_M^2: say A_1>=3pi/4; then cosA_1<=-1/sqrt2 and cosA_2cosA_3 >= cos(A_2+A_3) = -cosA_1 >= 1/sqrt2, so the product is <= -1/2.
Call a triple *fat* if all its angles are < 3pi/4. (Collinear triples are not fat, and for them p=0=c_M^2.)

Let F(R) = sum of m_Pm_{P'}m_{P''}c_M^2(z_P,z_{P'},z_{P''}) over the unordered fat triples of atoms of P(R).

**Lemma 5.4.** V(R) <= C + 2F(R)/mu(R).
*Proof.* Expand mu(R)V(R) = sum_P m_P|v(P)|^2. The terms with P'=P'' give at most sum m_Pm_{P'}^2/|w|^2 <= C mu(R); the others give, by (5.4), S := sum over unordered triples of mmm c_M^2. In the same way mu(R)sigma^2(R) >= sum over unordered triples of mmm p >= 3(S-F)-2F. So S <= (mu(R)sigma^2(R)+5F)/3. QED

*Good scales.* Fix eps in (0,1/10] and an integer n_1=n_1(eps) with s_{n_1}<=eps^2. For an atom x=z_P, P in P(R), and an integer l we say that (x,l) is *good* if k<=l<=n-n_1, dist(x,E\R)>=4s_l, and there is a line L with dist(y,L)<=eps s_l for all y in E∩B(x,2s_l). Otherwise (x,l) is bad. Let C_2 be such that every distance between two atoms of P(R) lies in (s_{n+C_2+1},s_{k-C_2}], and let b(x) be the number of l in [k-C_2,n+C_2] for which (x,l) is bad; all l outside [k,n-n_1] are bad.

**Lemma 5.5.** F(R) <= C sum_Pm_Pb(z_P) + omega(eps)mu(R)V(R), where omega(eps)->0 as eps->0 and omega depends only on C_0.
*Proof.* For an atom x and l put beta(x,l)^2 = inf_L s_l^{-3}sum_{z_P in B(x,s_l)}m_Pdist(z_P,L)^2 and let L_{x,l} be a minimizing line.
(1) *If (x,l) is good, all z_P in B(x,s_l) have distance at most C eps s_l from L_{x,l}.* Let L be the line in the definition. Then beta(x,l)<=Ceps. By AD-regularity there are two discs B_1,B_2 with radius c s_l and mutual distance >=c' s_l such that the atoms in B_i∩B(x,s_l) have mass >=c''s_l; by Chebyshev each contains an atom at distance <=C beta(x,l)s_l from L_{x,l}, and at distance <=eps s_l from L. So L and L_{x,l} are C eps s_l-close in B(x,s_l).
(2) *If (x,l) and (x,l+1) are good, the angle between L_{x,l} and L_{x,l+1} is at most C(beta(x,l)+beta(x,l+1)).* The same argument with discs inside B(x,s_{l+1}).
(3) Let {x,y,z} be a fat triple of atoms, x,y the end points of the shortest side, a=|x-y|, b=|x-z|>=a. The largest angle lies in [pi/3,3pi/4), so c_M = 2 sin(largest angle)/(longest side) <= 2/b. The angle at z is the smallest one. If the angle at x were <pi/8, so would be the angle at z, and the angle at y would be >3pi/4. So the angle at x is in [pi/8,3pi/4), and the lines xy and xz make an angle >=pi/8.
Let s_{i+1}<a<=s_i, s_{j+1}<b<=s_j; then k-C_2<=j<=i<=n+C_2. Suppose (x,l) is good for all l in [j,i]. By (1) the line xy makes an angle <=C eps with L_{x,i}, and xz an angle <=Ceps with L_{x,j}. By (2), sum_{l=j}^i beta(x,l) >= c_3 if eps is small. As beta(x,l)<=Ceps, i-j+1 >= c_4/eps; and 1 <= c_3^{-2}(i-j+1)sum_{l=j}^ibeta(x,l)^2.
(4) Given x and j<=i, the pairs (y,z) with these scales have mass at most C s_is_j, and c_M^2<=C s_j^{-2}. So F(R) <= C sum_x m_x sum_{j<=i}delta^{i-j}[ 1{some (x,l), j<=l<=i, is bad} + 1{i-j+1>=c_4/eps}(i-j+1)sum_{j<=l<=i, good}beta(x,l)^2 ].
The first part is at most C sum_xm_xb(x), because sum_{j<=l<=i}delta^{i-j}<=C for each l. The second part is at most omega_1(eps)sum_xm_xsum_{l good}beta(x,l)^2, with omega_1(eps) = C sum_{q>=c_4/eps-1}(q+1)^2delta^q.
(5) *For good (x,l): beta(x,l)^2 <= C s_l^{-1} sum mmm c_M^2 over the ordered triples of atoms in B(x,3s_l) with mutual distances >= c_5s_l.* These atoms belong to P(R) because dist(x,E\R)>=4s_l. Let I be the sum. By AD-regularity there are three atoms p_1,p_2,p_3 in B(x,s_l) with mutual distances >=10c_5s_l, and the atoms in B_i=B(p_i,c_5s_l) have mass >=cs_l.
By Chebyshev there are atoms x_i in B_i with: for each pair i<i', sum_z m_zc_M^2(x_i,x_{i'},z) <= C s_l^{-2}I over the z in B(x,3s_l) with |z-x_i|,|z-x_{i'}|>=c_5s_l; and c_M^2(x_1,x_2,x_3)<=C s_l^{-3}I. Let L=L_{12} be the line through x_1,x_2, etc. Since c_M(x_i,x_{i'},z)=2dist(z,L_{ii'})/(|z-x_i||z-x_{i'}|), dist(z,L_{ii'})<=C s_l^2c_M(x_i,x_{i'},z) for z in B(x,s_l).
For z in B(x,s_l) at distance >=c_5s_l from x_1 and x_2 use L_{12}. If |z-x_1|<c_5s_l use L_{23}: dist(z,L_{12})<=dist(z,L_{23})+C dist(x_1,L_{23}), because both lines pass through x_2 and |x_1-x_2|>=8c_5s_l; and dist(x_1,L_{23})<=C s_l^2c_M(x_1,x_2,x_3). If |z-x_2|<c_5s_l use L_{13}. Summing, sum_{z in B(x,s_l)}m_zdist(z,L_{12})^2 <= C s_l^4(s_l^{-2}I+s_l s_l^{-3}I) = C s_l^2I. This is (5).
(6) Sum (5) over l and over x with weight m_x. A given triple with largest side D is used only for l with c_5s_l<=D<=6s_l and x at distance <=3s_l; so sum_xm_xsum_{l good}beta(x,l)^2 <= C S <= C mu(R)V(R), S as in Lemma 5.4. QED

**Corollary 5.6.** There is eps_0>0, depending on C_0, such that V(R) <= C(1+mu(R)^{-1}sum_Pm_Pb(z_P)) for eps=eps_0. *Proof.* Take eps_0 with 2omega(eps_0)<=1/2; V(R) is finite. QED

From now on eps=eps_0 is fixed.

## 5.4. The compactness lemma
Hypothesis (H): *every reflectionless nu in W(mu) with constant h is supported by a line.*

**Lemma 5.7.** Assume (H). There are an integer A_1 and eta>0 (depending on mu) with the following property. Let k>=k_E, let j, n be integers with k+A_1<=j<=n-A_1, and let x in E be such that no line L satisfies dist(y,L)<=eps_0s_j for all y in E∩B(x,2s_j). Then there are t and Q in D^t, x in Q, of a generation j' in [j-A_1,j], such that
    sum over the cubes Q'⊂Q of D^t of generations j'+1,...,j+A_1 of ( |h_{Q'}-h_{Q'^}|^2+|U_{Q'}-U_{Q'^}|^2 ) >= eta;
here Q'^ is the parent of Q', and h, U are computed with the atoms of generation n in the cube R' of D^t_k that contains x.

*Proof.* Suppose not. Then for every large i there are k_i, n_i, j_i, x_i as in the lemma with A_1=i, for which every (t,Q) gives a sum smaller than i^{-6}. By 5.1(iii) there are a_i>=i-C and t_i, Q_i in D^{t_i}, of generation j_i'>=j_i-i, with E∩B(x_i,s_{j_i-a_i})⊂Q_i. Passing to a subsequence, t_i=t. Let R_i' be the cube of generation k_i containing Q_i.
*Scaling.* We use the coordinates zeta=(z-x_i)/s_{j_i} and divide masses by s_{j_i}; this does not change u, v, kappa, U, V, h. Let mu_i be the scaled measure mu and mu_i^at the scaled atomic measure sum over P(R_i') of m_Pdelta_{z_P}. Every point of E at scaled distance less than delta^{-a_i} from 0 belongs to R_i', and the atoms have scaled diameter <=C delta^{n_i-j_i}->0.
As s_{j_i}/diam E<=C delta^i->0, a subsequence of mu_i converges weakly to some nu in W(mu), nu is AD-regular with unbounded support, and mu_i^at->nu as well. For every line L there are points y_i of supp mu_i in B(0,2) with dist(y_i,L)>eps_0; hence supp nu has a point at distance >=eps_0 from L. So supp nu is not contained in a line. *We show that nu is reflectionless with constant h; this contradicts (H).*

*Increments.* For Q'⊂Q_i of generation at most j_i+i (in D^t) all increments of U and h between Q' and Q_i are at most i^{-3}, and there are at most 2i of them; so
(5.6) |U_{Q'}-U_{Q_i}|+|h_{Q'}-h_{Q_i}| <= 4i^{-2}.
Let U_i=U_{Q_i}, h^{(i)}=h_{Q_i} (bounded; pass to a subsequence with h^{(i)}->h_*), and V_i=V_{Q^*_i}, where Q_i^* is the cube of D^t_{j_i} containing x_i.

*Test functions.* Fix phi in C_c^infinity(B(0,r_0)), r_0>=2, and an integer m>=0; C_phi may depend on phi and r_0, but not on m and i. For large i the cubes Q' of D^t of generation j_i+m that meet B(0,r_0+1) (scaled) are contained in Q_i. By Lemma 5.2(d)
(5.7) |V_{Q'}-V_i| <= C_phi(1+m).
Consider
    S_i(phi) = sum_P m_Pphi(z_P)(u(P)-U_i),    J_i(phi) = sum_P m_Pphi(z_P)[(u(P)-U_i)(v(P)-V_i)-kappa(P)]
(scaled masses and centres). *Claim:* S_i(phi)->0 and J_i(phi)->h_* int phi dnu.
Write phi(z_P) = phi(z_{Q'})+psi(P) for P⊂Q'; |psi|<=C_phi delta^m, and psi is Lipschitz with constant C_phi. The contribution of phi(z_{Q'}) to S_i is sum_{Q'}phi(z_{Q'})mu(Q')(U_{Q'}-U_i)->0 by (5.6). The contribution of psi is at most C_phi delta^m sum_{Q'}mu(Q')((|u-U_{Q'}|)_{Q'}+i^{-2}) <= C_phi delta^m by Lemma 5.2(c). Let i->inf and then m->inf.
For J_i: averaging over Q' gives ((u-U_i)(v-V_i)-kappa)_{Q'} = h_{Q'}+(U_{Q'}-U_i)(V_{Q'}-V_i), so the contribution of phi(z_{Q'}) is sum_{Q'}phi(z_{Q'})mu(Q')(h_*+o(1)), as i->inf. It remains to show
(5.8) |sum_{P⊂Q'}m_Ppsi(P)[(u-U_i)(v-V_i)-kappa]| <= C_phi(1+m)delta^m mu(Q') + o(1), i->inf.
Write u-U_i = (u-U_{Q'})+alpha, v-V_i = (v-V_{Q'})+beta, |alpha|<=4i^{-2}, |beta|<=C_phi(1+m).
The term with beta(u-U_{Q'}) is at most C_phi(1+m)delta^m mu(Q') by Lemma 5.2(c). Next, sum_{P⊂Q'}m_Ppsi v^i = (1/2)sum sum m_Pm_{P'}(psi(P)-psi(P'))/w is at most C_phi mu(Q')^2, and |v^e-V_{Q'}|<=C(l+(l)_{Q'}); so the terms with alpha are O_phi(i^{-2}(1+m)).
The main term is sum m_Ppsi[(u^i+u^e-U_{Q'})(v^i+v^e-V_{Q'})-kappa]. By Lemma 3.1 and (3.1) (for the Lipschitz function psi; only its Lipschitz constant is used in (3.1)), sum m_Ppsi(u^iv^i-kappa^i) = sum over unordered triples in Q' of mmm s_psi, at most C_phi sum mmm/(longest side) <= C_phi mu(Q')delta^m.
|sum m_Ppsi kappa^e|<=C_phi delta^m mu(Q'). With q=v^e-V_{Q'}: sum m_Ppsi u^iq = (1/2)sum sum m_Pm_{P'}K(w)(psi(P)q(P)-psi(P')q(P')), and |psi q-psi'q'|<=|psi||q-q'|+|psi-psi'||q'|; the first part is estimated as in the proof of Lemma 5.2(a), with the additional factor C_phi delta^m, the second one by C_phi sum sum m_Pm_{P'}|q(P')| <= C_phi mu(Q')^2. The term with (u^e-U_{Q'})v^i is similar, and the one with (u^e-U_{Q'})(v^e-V_{Q'}) is at most C_phi delta^m(l^2)_{Q'}mu(Q'). This proves (5.8) and the claim.

*Passage to the limit.* Let rho>4r_0 with nu(boundary of B(0,rho))=0. For |z|<rho/2 let g_i(z) = sum_{|z_P|>=rho}m_PK(z-z_P)-U_i, f_i(z) = sum_{|z_P|>=rho}m_P/(z-z_P)-V_i. f_i is holomorphic, dbar g_i=-f_i', and derivatives of order >=1 are bounded by constants depending on rho.
f_i(0) is bounded: the mean over Q_i^* of v is V_i, and the part of v that comes from the atoms in B(0,rho) has mean at most C(rho) over Q_i^* (as in Lemma 5.2(b)). g_i(0) is bounded: in S_i(phi_0), phi_0>=0 fixed with int phi_0dnu>0, the atoms in B(0,rho) contribute (1/2)iint K(y-y')(phi_0(y)-phi_0(y'))dmu_i^at dmu_i^at (off the diagonal), which is bounded, and S_i(phi_0)->0.
So for a subsequence f_i->f, g_i->g in C^infinity(B(0,rho/2)), f holomorphic, dbar g=-f'. Let sigma=nu|_{B(0,rho)}. Then
(5.9) 0 = lim S_i(phi) = (1/2)iint K(y-y')(phi(y)-phi(y'))dsigma dsigma+int phi g dsigma,
(5.10) h_*int phi dnu = lim J_i(phi) = (1/6)iiint s_phi dsigma^3+(1/2)iint K(y-y')((phi f)(y)-(phi f)(y'))dsigma dsigma+(1/2)iint ((phi g)(y)-(phi g)(y'))/(y-y')dsigma dsigma+int phi fg dsigma.
Indeed, the kernels are continuous off the diagonals and bounded by C_phi, respectively by C_phi/(longest side); for the pairs with |y-y'|<=tau and the triples with shortest side <=tau the integrals of these bounds with respect to mu_i^at are <=C_phi tau(1+log(1/tau)) for large i, and the sphere |y|=rho is a nu-null set. (kappa enters (5.10) only through the atoms outside B(0,rho), which give at most C_phi delta^{n_i-j_i}, because (sum over P in B(0,rho) of m_Pphi(u_1v_1-kappa_1)) is the sum of mmm s_phi over unordered triples.)
On B(0,rho/2) put u=K*sigma+g, C=c*sigma+f. By Lemma 3.2 and (3.2), (3.3), the identities (5.9), (5.10) say that for phi in C_c^infinity(B(0,r_0))
    <dbar(uC)+(1/2)d(C^2),phi> = 0,     <dbar(uC^2)+(1/3)d(C^3),phi> = 2 pi h_*int phi dnu.
[(3.2), Lemma 3.2(i): the left side of the first is pi times (5.9). For the second, (3.3) and Lemma 3.2 give (pi/3)iiint s_phi + pi iint K(y-y')((2 phi f)(y)-(2 phi f)(y'))/2 + pi iint((phi g)(y)-(phi g)(y'))/(y-y') + 2 pi int phi fg, which is 2 pi times (5.10).]
The derivatives of f and g are the limits of the far sums; since sum_{|z_P|>=r'}m_P|z-z_P|^{-2}<=C/r', they are the derivatives of the far parts of C_nu and u_nu. So u-u_nu and C-C_nu are constant on B(0,r_0). By the uniqueness of lambda in (1) the constant in u does not depend on r_0. Hence nu is reflectionless, and it has constant h with -(2pi^3/3)h_0=2pi h_*. This contradicts (H). QED

## 5.5. End of the proof of Theorem C
Assume (H). Let R in D^t_k, k_E<=k<n, and let b(x), x an atom of P(R), be as in 5.3 with eps=eps_0. Let A_1, eta be as in Lemma 5.7; we may take A_1>=n_1(eps_0)+2. An index l is counted in b(x) for one of the following reasons: l is outside [k+A_1,n-A_1] (at most C of them); dist(x,E\R)<4s_l, and by Lemma 5.1 the sum over l>=k of mu{x in R: dist(x,E\R)<Cs_l} is at most C mu(R); or l is in [k+A_1,n-A_1] and x satisfies the hypothesis of Lemma 5.7 with j=l.
In the last case choose t' and Q as in Lemma 5.7. Q lies in one of the cubes R' of D^{t'}_k that meet R; there are at most C of these for each t', and mu(R')<=C mu(R). A given cube Q' of D^{t'}, Q'⊂R', is used only for l with |gen(Q')-l|<=A_1 and for x in the ancestor of Q' that is 2A_1 generations higher, a set of measure <=C mu(Q') (C may now depend on A_1). Hence

sum_Pm_Pb(z_P) <= C mu(R) + (C/eta) sum_{t'} sum_{R'} sum_{Q'⊂R'} mu(Q')( |h_{Q'}-h_{Q'^}|^2+|U_{Q'}-U_{Q'^}|^2 ),

where for each R' the last sum is mu(R')sum_j E(|h_j-h_{j-1}|^2+|U_j-U_{j-1}|^2) and is at most C mu(R')(1+V(R')^{1/2}) by Lemma 5.3. With Corollary 5.6,

(5.11) V(R) <= C(1+max_{t',R'}V(R')^{1/2}), the maximum over cubes R' of the same generation k in all the families.

(Different families use different atoms. This is harmless: the estimate is applied to each R' with its own atoms.) For fixed n and k, V is bounded on all cubes of generation k, since |v|<=C(1+n-k). So M_{n,k}=sup V(R), R in any D^t_k, satisfies M<=C(1+M^{1/2}), hence M_{n,k}<=C_3 with C_3 independent of n and k.
*Conclusion.* By the proof of Lemma 5.4 the sum S=S(R) of m m m c_M^2 over the unordered triples of atoms of P(R) is at most mu(R)V(R) <= C_3mu(R), for all n>k>=k_E and all cubes R of generation k. Steps (5) and (6) of the proof of Lemma 5.5 use of a pair (x,l) only that dist(x,E\R)>=4s_l and k<=l<=n-n_1 (not the flatness), so
(5.12) sum_x m_x sum_l beta(x,l)^2 <= C mu(R), the inner sum over l in [k,n-n_1] with dist(x,E\R)>=4s_l.
For y in E, t>0 put beta_mu(y,t)^2 = inf_L t^{-3} int_{B(y,t)} dist(z,L)^2dmu(z). Let y in P, x=z_P, dist(y,E\R)>=5s_l, l in [k,n-n_1]. If n_1 is large enough (depending on A), then dist(x,E\R)>=4s_l and every P' that meets B(y,s_l/2) has z_{P'} in B(x,s_l), so beta_mu(y,s_l/2)^2 <= C beta(x,l)^2+C(s_n/s_l)^2.
Integrate over y in R, sum over l, use (5.12) and let n->infinity: int_R sum_{l>=k, 5s_l<=dist(y,E\R)} beta_mu(y,s_l/2)^2dmu(y) <= C mu(R).
Now let x_0 in E, 0<r<=diam E, r<infinity. By 5.1(iii), applied to B(x_0,10r), there is a cube R with E∩B(x_0,10r)⊂R whose generation k satisfies C^{-1}r<=s_k<=Cr (take k=k_E if R=E). If y in E∩B(x_0,r), then dist(y,E\R)>=9r>=5s_l for all l>=k with s_l<=r. As beta_mu(y,t)<=C beta_mu(y,s_l/2) for s_{l+1}<=2t<=s_l, and beta_mu<=C always (used for t>=cr),

(5.13) int_{B(x_0,r)} int_0^r beta_mu(y,t)^2 dt/t dmu(y) <= C r.

mu is comparable with H^1 on E, and by the Cauchy-Schwarz inequality the numbers beta_1 of [DS1] are at most C beta_mu. So (5.13) is condition (C3) of the theorem in [DS1, Section 1] (beta_1(y,t)^2dy dt/t is a Carleson measure), which is equivalent to the other conditions (C1)-(C7) there, and mu is UR.
(In [DS1] regular sets are unbounded. If E is bounded, add to E a line at distance diam E; as beta_1(y,t)<=C(diam E/t)^{3/2} for t>=diam E, the Carleson condition stays true.)
This proves: (H) and the boundedness of T_K imply UR, which is Theorem C. QED

# 6. Theorem D and Corollary E

**Proof of Theorem D.** Let E=supp nu, u=u_nu-lambda as in (1). On E\X we have nu=theta H^1 with theta^2e^{-4i alpha}=h_0 almost everywhere (Theorem B(b)). So h_0 is not 0, theta=D:=|h_0|^{1/2}, and e^{-4i alpha} is constant on a dense subset of E\X. As alpha is continuous along C^1 arcs, it is locally constant with values in alpha_0+(pi/2)Z.
Hence each component of the 1-manifold E\X is an open segment, a half-line without end point or a line, with nu=D H^1 on it; end points belong to X.
*Vertices.* Let p in X∩E. Choose r with B(p,2r)∩X={p}. A component of E\X that meets B(p,r) either has p as an end point or contains a segment of length >=r inside B(p,2r) (its end points, if any, are outside B(p,2r) or equal p). By local finiteness there are finitely many, and those that do not end at p have positive distance from p (their closures do not contain p).
So near p, E consists of q>=1 segments from p with directions a_1,...,a_q, a_i in e^{i alpha_0}{1,i,-1,-i}, all with density D (p is not isolated, by AD-regularity). The field of the segment p+(0,r)a at z is, with zeta=z-p,
D int_0^r (conj zeta-s conj a)(zeta-sa)^{-2}ds = D[ conj a^3 log(zeta) - conj a conj zeta/zeta ]+(continuous near p),  the branch of log(zeta) being cut along the segment
(use conj zeta-s conj a = conj a^2(zeta-sa)+(conj zeta-conj a^2 zeta)). By (1), for phi supported near an interior point of a segment, int phi u_pv dnu=0, where u_pv is the mean of the one-sided limits; so u_pv=0 on the segments.
As u_pv = D(sum_i conj a_i^3)log|zeta|+O(1), sum_i conj a_i^3=0. For a=e^{i alpha_0}i^m, conj a^3=e^{-3i alpha_0}i^m; so with a also -a is among the directions. If q=4, u_pv on the segments in the directions +-a_1 is, up to a continuous function, the field of the line through p with direction ia_1, which is constant and non-zero on both sides of this line, with opposite signs (see the proof of Theorem B(b): |u|=pi D). So u_pv would jump at p, a contradiction.
Hence q=2 and E is a straight segment near p. So E is a disjoint union of full lines, all parallel (two lines in different directions meet), and locally finite; by linear growth there are finitely many, N say. On the i-th line, counted from below, u_pv = const + i pi D e^{-3i alpha_0}((N-i)-(i-1)), with the same constant for all i. As u_pv=0 for all i, N=1.
Finally nu=D H^1|_L, and h_0=D^2e^{-4i alpha} by Theorem B(b). QED

**Proof of Corollary E.** By Theorem D every reflectionless nu in W(mu) with constant h is supported by a line. So (H) holds, and Theorem C applies. A purely unrectifiable AD-regular measure is not UR.
*Huovinen's set.* The construction in [Huo01, proof of Theorem 3.1] is: I_0={[0,1]}; for odd n every segment J of I_{n-1} is replaced by the two segments J and J+i|J|/m_n; for even n every segment J=[x,x+|J|] of I_{n-1} is replaced by the m_n segments x+|J|[(2l-1)/(2m_n), 2l/(2m_n)], l=1,...,m_n; (m_n) grows very fast. E is the limit of the unions E_n of the segments of I_n, and mu the natural measure; mu is AD-regular and E is purely unrectifiable.
Let lambda_n be the common length of the segments of I_n and d_n the minimal distance between two of them: d_n=lambda_n for even n, d_n=lambda_n/m_n for odd n. The numbers lambda_0=lambda_1, d_1, lambda_2=lambda_3, d_3, lambda_4,... decrease, and the quotients of consecutive ones tend to infinity. E lies within distance 2d_{n+1} of E_n, and near a segment J of I_n the measure mu is, up to a weak error of order d_{n+1}, a multiple (between 1/2 and 1) of the length on J.
Let x_i in E, s_i->0 and mu_{x_i,s_i}->nu. After passing to a subsequence, either s_i is comparable with some lambda_n, n even, and nu is uniformly distributed on a row of equal segments with equal gaps on a line or on a half-line; or s_i is comparable with some d_n, n odd, and nu is uniformly distributed on two parallel lines or half-lines; or s_i/lambda_n and s_i/d_n tend to 0 or infinity for all of them, uniformly, and nu is uniformly distributed on a line or a half-line. In all cases supp nu is locally a segment off a closed discrete set. So T_K is unbounded on L^2(mu).
*General form.* The same argument works for every construction in which each curve of step k is replaced by N_k->infinity small copies of patterns from a compact family of piecewise C^1 curves, for instance if each segment is replaced by a row of N_k segments perpendicular to it: the blow-up limits show at most one transition. QED

*Remark.* For Huovinen's set itself there is a shorter proof: two parallel lines with the same density are not reflectionless for K (u_pv takes two values), so every doubling step changes the averages of T_K1 by a fixed amount (the increments of U alone). The new point is that constructions with reflectionless transition measures, for instance rows of closed curves or of rings, are excluded as well.

# 7. Bearing on the question of the sheet; what stays open

*Settled here.* The sheet lists as open "AD-regular sets with non-uniform separation (Huovinen-type sets, whose patterns have unbounded size) and other non-Moran constructions". Corollary E answers the first item negatively for all constructions of this type: if the blow-up limits are piecewise C^1, T_K is unbounded unless mu is UR. The reason is an accounting of density: an exactly balanced transition from a line of density D to finer curves needs the mean of theta^2e^{-4i alpha} to be D^2, so |h| = theta^2 gains in the mean at every real transition, while AD-regularity bounds it.
Theorem A shows, on the other hand, that balanced AD-regular pieces are abundant, so the obstruction is not visible on one scale.

*What is missing for a negative answer to N053 (smallest missing lemma).*
**(Q)** *Let nu be AD-regular with unbounded support, T_K bounded, nu reflectionless with constant h. Is the support of nu a line?*
By Theorem C, "yes" implies that T_K bounded on an AD-regular mu forces UR, for all mu. Conversely, a purely unrectifiable nu as in (Q) would itself be an example for N053. By Theorem D a counterexample to (Q) is not piecewise C^1. If at nu-almost every point some tangent measure is flat, all these tangents have density |h_0|^{1/2} and directions alpha_0 or alpha_0+pi/2 mod pi.
*Evidence.* For: constancy of h is a strong condition. For a Cantor type measure it says that for every cell w (centre 0, mass and size normalized to 1), with outer field a z+b conj z+..., the number a-2b(a<z^2>+b<|z|^2>) is the same for all cells [heuristic, leading order]; per cell this gives more real equations than there are parameters. The self-similar and Moran sets with bounded patterns are excluded by the earlier passes.
Against: without the lower bound in the AD-regularity (Q) is false. For the area measure of a disc about 0 one has u=0 and C=pi conj z on the disc, and u, C are continuous across the circle; so this finite measure satisfies (1) and (2) with h_0=0. It is the building block of Jaye and Nazarov. So a proof of (Q) must use the lower bound, and no argument that uses only small errors can answer (Q).

**Remark 7.1 (mirror lemma) [proved].** *If T_K is bounded on L^2(mu), mu AD-regular, then for every open half-plane H the Cauchy transform is bounded from L^2(mu|_H) to L^2(mu|_{H^c}), with a norm that does not depend on H.*
Proof: let e^{i beta} be the direction of L = boundary of H. For z in H^c, w in H, e^{2i beta}K(z-w) = 1/(z-w) - 2i e^{i beta}Im(e^{-i beta}(z-w))/(z-w)^2, and |Im(e^{-i beta}(z-w))| = dist(z,L)+dist(w,L), both at most |z-w|. As int_{|z-w|>=dist(z,L)} dist(z,L)|z-w|^{-2}|f(w)|dmu(w) <= C Mf(z), M the maximal function of mu, the bilinear form of the error is at most C int |g|Mf dmu + C int |f|Mg dmu. QED
(So T_K and the Cauchy transform differ only through the interaction of pieces that are not separated by a line. Not used above.)

**Failed routes** (details in SKETCH.md): rows of ring beads with bounded densities (impossible by Theorem B(c)); hierarchical equilibria on the ternary tree (numerically solvable for 3 generations, then they break down, in accordance with the martingale property of h).

# 8. Literature and credit

*Read:* Jaye-Nazarov, arXiv:1307.3678 (source); Chunaev-Mateu-Tolsa, arXiv:1607.07663 and 1803.02854 (statements); Hytonen-Kairema, arXiv:1012.1985 (Theorem 2.2, 4.1); Huovinen [Huo01] (introduction and the construction in the proof of Theorem 3.1, in the text shown by a search index; the publisher's page was not accessible); David-Semmes [DS1] (Section 1, from the numdam scan); Jaye-Nazarov, arXiv:1307.1156 (Proposition 8.5, the Cauchy case). Searched: web and arXiv, "conj z/z^2", "AD-regular", "purely unrectifiable", "reflectionless", 2023-2026; also the openness check of 21 December 2026 in `catalog/recheck/sweep2_B.md`. No AD-regular example, no rectifiability theorem for this kernel, and no form of the identity (2) was found.
*Verdict:* Theorems A-D and Corollary E: NEW AS FAR AS WE CAN TELL.
*Credit.* The passage from bounded operators to reflectionless measures by compactness is due to Jaye and Nazarov. The use of permutations is due to Melnikov and Verdera; the formula p = -c_M^2(1+8 cos cos cos) is from the first pass of this project. For the Cauchy transform the analogous quadratic conservation law dbar(C^2) = 2 pi C nu is classical; (1) and (2) are its analogues for K, of degree two and three.
The cubic identity int u_pv C_pv = (pi^2/3) int theta^2e^{-4i alpha} is of the type of the Tolsa-Verdera formula for ||C mu||^2.

*References.* [HK12] T. Hytonen, A. Kairema, Systems of dyadic cubes in a doubling metric space, Colloq. Math. 126 (2012), 1-33, doi 10.4064/cm126-1-1. [Huo01] P. Huovinen, A nicely behaved singular integral on a purely unrectifiable set, Proc. Amer. Math. Soc. 129 (2001), 3345-3351, doi 10.1090/S0002-9939-01-05955-X.
[DS1] G. David, S. Semmes, Singular integrals and rectifiable sets in R^n: Au-dela des graphes lipschitziens, Asterisque 193 (1991). [D84] G. David, Operateurs integraux singuliers sur certaines courbes du plan complexe, Ann. Sci. Ecole Norm. Sup. (4) 17 (1984), 157-189.
The step "Menger curvature controls beta_2, so the set is UR" (Section 5.5) is known from P. Mattila, M. S. Melnikov, J. Verdera, The Cauchy integral, analytic capacity, and uniform rectifiability, Ann. of Math. 144 (1996), 127-136; the short proof is included because the estimates are needed in Lemma 5.5 anyway.

# 9. What an auditor should attack

1. Lemma 5.2(a): h_Q is bounded although V_Q is not. The decomposition of G_Q-U_QV_Q, and the role of kappa.
2. Lemma 5.3: the drift -E_{j-1}(xy), and that only sigma V^{1/2} appears.
3. Lemma 5.5(3): the angles of a fat triple; the exponential gain omega(eps), which is needed to absorb V.
4. Lemma 5.7: the choice i^{-6}; that Q_i contains a large disc around x_i (this is why adjacent dyadic systems are needed); (5.8); the identification of the limit (5.9), (5.10) with (1), (2).
5. (5.11): all cubes R' have the same generation as R, so the supremum closes on itself.
6. Theorem D: the end points, and q=4.

# 10. Proposed text for the sheet (LaTeX)

\begin{itemize}
\item[(7)] \emph{A conservation law, and no example of Huovinen type} (fourth pass). Let $\nu$ be AD-regular and reflectionless for $K$, $u=K*\nu$, $C=\frac1z*\nu$. Then $\bar\partial(uC^2)+\frac13\partial(C^3)=-\frac{2\pi^3}3h\nu$ with a bounded density $h$, and $h=\theta^2e^{-4i\alpha}$ where $\nu=\theta\,\mathcal H^1$ is carried by a $C^1$ arc with tangent angle $\alpha$.
If $T_K$ is bounded on $L^2(\mu)$, $\mu$ AD-regular, and $\mu$ is not uniformly rectifiable, then some blow-up limit of $\mu$ is reflectionless, has constant $h$, and does not lie on a line; such a limit is never piecewise $C^1$. Hence no AD-regular set all of whose blow-up limits are piecewise $C^1$ answers the question; this includes all constructions in which each curve is replaced by $N_k\to\infty$ small copies of piecewise $C^1$ patterns (sets of Huovinen type).
\item[(8)] \emph{Compact balanced sets} (fourth pass). The circles $|z|=x^i$, $i\ge0$, $x=\frac{3-\sqrt5}2$, with arclength form a compact AD-regular measure whose principal value for $K$ vanishes almost everywhere. So reflectionless AD-regular measures are not only lines and $60^\circ$ stars.
\end{itemize}
\emph{Proof in brief.} $\sum K(x-y)\frac1{x-z}+K(x-z)\frac1{x-y}=0$ over the vertices of a triangle. Hence the covariance of $T_K1$ and $T_C1$ on a cube is bounded, although $T_C1$ may be large, and it is a martingale up to an error controlled by $\|T_C1\|_2$. Fat triangles occur only near non-flat scales, so $\|T_C1\|_2^2$ is controlled by the number of non-flat scales; by compactness a non-flat scale costs a fixed amount of the variation of $h$ unless a limit with constant $h$ exists. So $V\le C(1+V^{1/2})$ for $V=\|T_C1\|_2^2$ (normalized), Menger's curvature controls the numbers $\beta_2$, and $\mu$ is uniformly rectifiable by the theorem of David and Semmes.
\emph{Still open:} whether a reflectionless AD-regular measure with constant $h$ that is not supported by a line exists. If not, the answer to the question is no.

---

# Errata after the audit (22 December 2026, 03:30 PT)

The text above is the audited version (md5 2c344b9200e69bedc8f4c5529153802a); it is unchanged. Hostile audit: `audit_hostile_A.md` (VALID WITH FIXES; F1-F6 below). Blind reconstruction of level 1: `blind_reconstruction_A.md` (Theorems A-D and Corollary E VALID, own proofs). No theorem and no proof changes, except that the "General form" of Corollary E is withdrawn and replaced (F4).

**F1 (Section 5.3, "Good scales").** Read "an integer n_1=n_1(eps) with s_{n_1} <= c_6 eps^2, where c_6=c_6(C_0)>0 is small" for "an integer n_1=n_1(eps) with s_{n_1}<=eps^2". The atoms have diameter up to 2A s_n. In steps (1) and (5) of the proof of Lemma 5.5 they must be small compared with the discs of radius c s_l and c_5 s_l, l<=n-n_1.

**F2 (proof of Lemma 5.7, "Passage to the limit").** Read "Let rho>4r_0+8A" for "Let rho>4r_0". The cube Q_i^* lies in B(0,2A) in the scaled coordinates, and it must lie in B(0,rho/2), where f_i is defined.

**F3 (Theorem D).** In the statement read "supp nu is an open C^1 arc". Add at the end of the proof: "If end points of arcs are allowed outside X, nothing changes: near such an end point E is one segment, and the computation at a vertex with q=1 contradicts sum conj a_i^3=0."

**F4 (Corollary E, "General form"; also the status lines (D), (E) at the top and item (7) in Section 10).** The sentence on "every construction in which each curve of step k is replaced by N_k->infinity small copies of patterns from a compact family of piecewise C^1 curves" is withdrawn. Nothing was proved about the blow-up limits of such constructions, and they need not be locally C^1 arcs off a closed discrete set: two arcs may touch along a Cantor set, and copies on two branches of a curve may meet near a vertex. In the status lines and in item (7) delete the words after "Huovinen's set itself", respectively the words "this includes all constructions in which ...". What remains is the conditional statement of Corollary E, Huovinen's set, and the following proposition.

**Proposition R.** *Let G be a finite family of patterns. A pattern is a finite union Gamma of disjoint closed segments of total length 1 such that the translates Gamma+l, l in Z, are pairwise disjoint. Start with [0,1]. At step n replace every segment J=[p,p+|J|a] of step n-1 by the segments of p+(|J|/N_n)a(l+Gamma_n), l=0,...,N_n-1, with Gamma_n in G, N_n>=N_*(G) for all n, and N_n->infinity. Let E be the limit set and mu the measure that gives every segment its length. Then mu is AD-regular, E is purely unrectifiable, and T_K is unbounded on L^2(mu).*
*Proof.* The segments of step n that come from one parent J have lengths comparable with |J|/N_n and, by periodicity, mutual distances >= c|J|/N_n. The part of E that comes from a segment J of step n lies within C|J|/N_{n+1} of J. So for N_* large the parts coming from different segments of one step stay separated, mu is AD-regular (lengths are preserved), and mu is uniformly distributed along J up to o(1), n->infinity.
Let x_i in E, s_i->0. Let J_i be the last segment of the history of x_i with |J_i|>s_i; it is replaced at step n=n_i; put t_i=|J_i|/N_n. The relatives of J_i have distance >= c|J_i| from it. If s_i/|J_i| stays bounded below, pass to the parent of J_i, whose period is comparable with |J_i|. So we may assume that s_i is comparable with t_i, or that t_i << s_i << |J_i|.
In the first case the limit is a row or half-row of translates of a pattern of G, with uniform measure on each segment. In the second case it is the uniform measure on a line or half-line. So every limit is locally a segment off a closed discrete set, and by Corollary E boundedness of T_K would imply UR. But E is purely unrectifiable: at almost every point of a rectifiable part of E all blow-ups at this point would be uniform measures on full lines, while at every point of E the scales |J|/N_n (J in the history of the point) give rows of separated segments. QED
*Example:* every segment of length l is replaced by a row of N_k equidistant segments of length l/N_k perpendicular to it, N_k->infinity.

**F5 (Section 8, credit).** Add: B. Jaye, F. Nazarov, Reflectionless measures for Calderon-Zygmund operators II: Wolff potentials and rectifiability, J. Eur. Math. Soc. 21 (2019), 549-583, doi 10.4171/JEMS/844, arXiv:1507.08329, Proposition 3.1: if the only AD-regular reflectionless measures of an operator are multiples of length on lines ("AD-rigid"), then boundedness on L^2 of an AD-regular measure implies UR.
K is not AD-rigid (three lines at 60 degrees, and now rings); Theorem C replaces "every reflectionless measure" by "every reflectionless measure with constant h". The disc example in Section 7 is in part I (J. Anal. Math. 135 (2018), 599-638, arXiv:1409.8556) and in arXiv:1307.3678, Lemma 3.1. The three lines at 60 degrees are the "spike measures" of B. Jaye, T. Merchan, Adv. Math. 400 (2022), 108297, arXiv:2103.01155.

**F6 (Remark (ii) after Theorem A).** "The masses are determined by the recursion from inside" is no argument, since there is no innermost ring. The statement is true in the following form. *Let r_i=x^i(1+e_i), i>=0, |e_i|<=e_0 small, sum|e_i|<infinity. There are densities theta_i, bounded above and below, such that the sum of theta_i H^1 on |z|=r_i is AD-regular and has vanishing principal value on all circles.*
*Proof.* With m_i=2 pi r_i theta_i the criterion of Theorem A is theta_i=sum_{n>=1}p_{i,n}theta_{i+n}, p_{i,n}=2rho(1-2rho^2), rho=r_{i+n}/r_i. For small e_0, rho<1/sqrt2 and p_{i,n}>0. Let s_i=sum_n p_{i,n}. As s_i=1 for e=0, |s_i-1|<=C sum_n x^n(|e_i|+|e_{i+n}|), so sum_i|s_i-1|<infinity. Put theta_j=1 for j>N and define theta_i by the formula for i=N,N-1,...,0. By induction prod_{k>=i}min(1,s_k) <= theta_i <= prod_{k>=i}max(1,s_k). Let N->infinity along a diagonal subsequence. QED

## Additions made with the record (used on the sheet)

**D+ (wider form of Theorem D).** *Let nu be AD-regular with unbounded support, reflectionless, with constant h_0; let E=supp nu and let X be closed and discrete. Suppose that every point of E\X has a neighbourhood in which E is a finite union of compact C^1 arcs, which may touch or cross in any way. Then nu=D H^1|_L for a line L.*
*Proof.* Near a point of E\X the set E is rectifiable with finite length, nu=theta H^1 with c<=theta<=C, and at almost every point y the tangent measure of nu is theta(y)H^1|_{e^{i alpha(y)}R}. The proof of Theorem B(b) uses only this. So theta^2e^{-4i alpha}=h_0 almost everywhere; in particular theta=D=|h_0|^{1/2}. At almost every point of an arc Gamma the approximate tangent of E is the tangent of Gamma. The tangent of Gamma is continuous, so alpha takes values in alpha_0+(pi/2)Z on all of Gamma, and Gamma is a segment (after shrinking the neighbourhood).
Hence near every point p of E\X the set E consists of finitely many segments from p with density D and directions in e^{i alpha_0}{1,i,-1,-i}. The computation at a vertex in the proof of Theorem D is local. It applies to p and leaves exactly two segments in opposite directions. So E is locally a segment outside X, and Theorem D applies. QED
(The first step is also in the blind reconstruction, end of Section 4(b).) So Corollary E holds if every nu in W(mu) is piecewise C^1 in this wider sense.

**H (T_K is unbounded on Huovinen's set; direct proof, without Theorem C).** This is the Remark at the end of Section 6, written out. Let mu be the natural probability measure on Huovinen's set E, and for J in I_n let J* be the part of E that comes from J; all J in I_n have the same mass. Suppose that all truncations of T_K have norm <=C on L^2(mu). Put U_J=mu(J*)^{-1} int_{J*} int_{E\J*}K(z-w)dmu(w)dmu(z). As K is odd, U_J is the mean over J* of the truncated T_K1 for all small truncations. So U_J, J in I_n, n=0,1,2,..., is a martingale and sum_{J in I_n}mu(J*)|U_J|^2<=C^2 for all n.
Let n be odd, J in I_{n-1}, d=|J|/m_n, J_-=J and J_+=J+id. Then J_+*=J_-*+id, and both have mass mu(J*)/2. The set E\J* has distance >=c|J| from J*; so it contributes at most Cd/|J|=C/m_n to U_{J_+}-U_{J_-}. The rest of this difference is 2a, a the mean over J_+* of int_{J_-*}K(z-w)dmu(w). As m_n->infinity and m_{n+1}/m_n->infinity, and as the density of mu along J is 1/2 on each copy, a->(1/2)int_R K(t+i)dt=-i pi/2.
Since U_J is the mean of U_{J_+} and U_{J_-}, |U_{J_+}-U_J|=|U_{J_-}-U_J|->pi/2. So every odd step adds at least pi^2/4-o(1) to sum mu(J*)|U_J|^2, a contradiction. QED (Only AD-regularity, m_n->infinity and m_{n+1}/m_n->infinity are used. Numerically: `code_audit_A/aud5_huovinen.py`.)

**L (measures on a line).** A reflectionless nu (AD-regular, unbounded support) whose support is contained in a line L is D H^1|_L with a constant D>0: `blind_reconstruction_A.md`, Lemma 6; the proof was read with the record and is correct. So "contained in a line" in Theorem C means: a constant multiple of length on a line.
