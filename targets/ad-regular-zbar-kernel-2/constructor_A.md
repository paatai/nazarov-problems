Curated by Paata Ivanisvili

# N053: the kernel conj(z)/z^2 on AD-regular sets. A conservation law, and rectifiability for all asymptotically piecewise smooth sets

Constructor A, second attack. Main problem of the task: N053 (N054 and N060 were not touched). Started Monday 21 December 2026, 22:24 PT; this report was written Tuesday 22 December 2026, 02:30-04:30 PT.

**Status: PARTIAL (the question of the sheet stays open).** Proved:
(A) there are compact AD-regular measures (concentric circles with radii in golden ratio squared) for which T_K 1 = 0 almost everywhere. So the plan "classify the AD-regular reflectionless measures as lines and 60-degree stars" of the first pass is not available.
(B) a conservation law for reflectionless measures: a bounded density h, equal to theta^2 e^{-4 i alpha} on rectifiable parts (theta = linear density, alpha = angle of the tangent), whose means are transported from one scale to all smaller scales.
(C) if T_K is bounded on an AD-regular mu which is not uniformly rectifiable, then some blow-up limit of mu is reflectionless, has CONSTANT h, and is not contained in a line.
(D), (E) such a limit is never piecewise C^1. Hence no AD-regular set all of whose blow-up limits are piecewise C^1 is an example for N053. This removes the class "sets of Huovinen type", which the sheet lists as open: every construction in which, at step k, each curve is replaced by N_k -> infinity small copies of piecewise C^1 patterns.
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

**Corollary E.** mu AD-regular; every nu in W(mu) is, off a closed discrete set, locally a C^1 arc. If T_K is bounded on L^2(mu), then mu is UR. The hypothesis holds for the sets of Huovinen (N_k -> infinity).

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem A | [proved] | David-Semmes: singular integrals are bounded on UR sets (for the boundedness only) |
| Theorem B | [proved] | nothing |
| Theorem C | [proved] | Hytonen-Kairema adjacent dyadic systems; Melnikov's identity; T(1) theorem; Mattila-Melnikov-Verdera |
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
With this normalization of u_nu the constant lambda is 0: test (1) with functions phi that depend only on y near the strip and equal 1 on it, averaged over a period; by oddness of the kernel the self-interaction of a period is 0, so pi(-lambda)D = 0.
Now take phi=chi(y), chi=1 near [-H,H], chi=0 for |y| large, and integrate over one period (use the periodization of a partition of unity in x). Then -int_0^1 int (uC^2 (i/2)chi' - (1/3)C^3(i/2)chi') dy dx. For y>H the bracket uC^2-(1/3)C^3 has x-mean (2/3)i pi^3D^3: all the functions are 1-periodic series in e^{2 pi i z} with coefficients polynomial in y and only non-negative powers, so only the constant terms contribute. For y<-H it is -(2/3)i pi^3D^3.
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
supp mu_* is UR: it satisfies the bilateral weak geometric lemma, because the pairs (z,s), z on the i-th circle, for which it is not eps-close to a line in B(z,s) have s >= c(eps)x^i, and the measure of the points of B(y,S) on the i-th circles with x^i<=CS, weighted with the number of dyadic scales between c(eps)x^i and S, is at most C(eps)S.
So T_K is bounded on L^2(mu_*) [DS1, DS2]. QED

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
*Proof of the second formula.* K(e^{i t}w)=e^{-3i t}K(w), so p is invariant under rigid motions; we may take x_i=rho u_i, |u_i|=1. With conj u=1/u, K(u_1-u_2) = -1/(u_1u_2(u_1-u_2)) and conj K(u_1-u_3) = -(u_1u_3)^2/(u_1-u_3) (since conj of u_1-u_3 is -(u_1-u_3)/(u_1u_3)).
So K(u_1-u_2)conj K(u_1-u_3) = u_1u_3^2/(u_2(u_1-u_2)(u_1-u_3)), and p rho^2 = (1/e_3) sum_i u_i^2(u_j^3+u_k^3)/((u_i-u_j)(u_i-u_k)), e_3=u_1u_2u_3. With p_3=sum u_i^3, u_j^3+u_k^3=p_3-u_i^3, and sum_i u_i^m/((u_i-u_j)(u_i-u_k)) is the complete symmetric polynomial h_{m-2}: 1 for m=2 and h_3 for m=5.
So p rho^2 = (p_3-h_3)/e_3. As p_3=e_1^3-3e_1e_2+3e_3 and h_3=e_1^3-2e_1e_2+e_3, this is 2-e_1e_2/e_3 = 2-|e_1|^2 (e_2/e_3 = conj e_1).
**Sign check and value.** For an equilateral triangle e_1=0 this would give +2/rho^2, while directly K(x_1-x_2)conj K(x_1-x_3) has argument -3(+-60 deg)=180 deg and p=-2c_M^2. (*) So a sign has to be corrected, see the next line.
