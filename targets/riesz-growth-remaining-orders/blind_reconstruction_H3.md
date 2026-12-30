Curated by Paata Ivanisvili

# N055, blind reconstruction of the statements S1-S4 of the third report of constructor H

Blind reconstructor, level 1. Closed on Wednesday 30 December 2026, 06:10 PT at the request of the coordinator (another blind reader has complete proofs). **This report contains no proof of S1-S4.**

Sources read: blind_inputs/n055_H3_blind_statements.md; paper/reflectionless-growth-all-radii/main.tex ([ALL]); targets/reflectionless-square-function/constructor_A.md ([A]); paper/reflectionless-all-dimensions/main.tex ([DIM]).

## Verdicts

| claim | verdict | state |
|---|---|---|
| S1 | NOT DONE | route below; needs a stronger form of S4; its last steps are only sketched |
| S2 | NOT DONE | heuristic derivation of the exponent only |
| S3 | NOT DONE | only the positivity needed for it is proved (Lemma 1.1) |
| S4 | NOT DONE | route below; one step (improvement of flatness) has a gap that I could not close |

Nothing that I found speaks against the statements; both exponents come out of the scaling argument in A.

## A. Where the exponents come from (heuristic)

Notation of [ALL], Section 4: M=mu(B(0,T)), a=int_{|y|>T/8}|y|^{-s-1}dmu<=C/T, t=(M/a)^{1/(s+1)}, h=t^2/T, D(r)=r^{-s}mu(B(0,r)) plus the far part.
- Non-integer s, k=ceil(s). If the density does not decrease between h and t (Liouville theorem on the k-plane), D(h)<=T^eps a t. If below h it decreases at most like r^{-1-eps} (virial inequality with an exponent close to s-1), D(h)>=h^{-1-eps}.
  Together a t h>=T^{-eps}, which is g>=(2s-1)/3.
- Integer s. The plane L has dimension s+1. Let alpha_{s+1}=omega a be the largest tidal eigenvalue on L; then |alpha_i|<=s omega a on L. The cluster extends to t_omega with M t_omega^{-s}=a max(omega t_omega,t_omega^2/T). For omega=T^{-w} one gets g>=(2s-1)/3-w
  as long as the cluster is thin near an s-plane (w<=1/3), and g>=2(s-1)/3 at w=1/3 and beyond.

## B. What is proved below (Sections 1-5; not checked by a second reader)

1. Lemma 1.1: positivity of the form for the pair (s-kappa',s), kappa' close to 2, if s<=5, or s>=d-3, or d<=15. This is where the restrictions in S1-S3 come from.
2. Proposition 3.1: cubic estimate for this pair for every nice reflectionless mu, with constants that do not depend on the constant of niceness.
3. Proposition 4.3: limits of nice reflectionless measures whose constants of niceness are not bounded satisfy the equation (no energy is lost, because kappa'<2).
4. Proposition 5.1, Corollary 5.2: a measure on R^n, n-1<s<n+1, that satisfies the equation has int int_0(r^{-sigma'}nu(B(x,r)))^2dr/r dnu<infinity locally for all sigma'<n, if (for s<n) planes of dimension n-1 are excluded as blow-ups.

## C. The route for S4 and the exact gap

Let mu_j -> c H^m|_P. Niceness (s>m) forces the measures to leave the neighbourhood of m-planes at some small scale. Sample a point and a scale before this happens. The limit laws of the rescaled measures are scale invariant and unimodular and live on m-planes; Corollary 5.2 and an entropy count give that they are
uniform. For a contradiction one needs that the distance to m-planes *improves* from r to r/Lambda where the measure is nearly uniform.
**Gap.** The heights h over the plane (normalized) satisfy int(h(y)-h(x))|x-y|^{-s-1}dmu(y)=0 on the support. To pass to the limit equation (-Delta)^{(s+1-m)/2}h=0 with strong convergence one needs int |h|^p U_tau dmu -> 0 as tau->0, U_tau(x)=int_{|x-y|<tau}|x-y|^{1-s}dmu(y), p being the exponent in the definition of the
distance (p=1 or 2). Proposition 3.1 gives only int U_tau^2 dmu -> 0. I could not exclude that the heights concentrate on a set of very small measure on which U_tau is not small, at all scales; such a set would transport heights from large distances. A pointwise bound for U_tau on the support would be enough; the virial inequality gives it
only up to a factor (1/r_0)^eps, where r_0 is the scale at which niceness begins, and r_0 is not controlled in S4. *Any proof by improvement of flatness has to deal with this point; an auditor should look at it.*

## D. The route for S1 (conditional, not written out)

S4 is needed in a stronger form: D_{mu_j}(0,rho)<=C rho^{-lambda_0} and mu_j(B(0,rho))<=C rho^{m+eta_0} only for 1<=rho<=J_j -> infinity. Then: Proposition 5.1 on R^k; the Liouville theorem of [ALL], Section 6 (its condition A<1 seems to be used only for absolute convergence, for which finite energy is enough); the virial inequality at every centre
gives U(x)<=T^eps a t^2 on the support outside of a set of measure T^{-C}, so that the barrier argument of [ALL], Section 5, should work with losses T^eps. None of this was checked in detail.

---

# PROOFS OF THE AUXILIARY STATEMENTS LISTED IN B

## 1. Notation and standing hypothesis

K_a(v)=v|v|^{-a-1}, K=K_s. "Nice", "reflectionless" as in the statements. R(d) = set of all nice reflectionless measures mu in R^d for the exponent s. The constants of niceness never
enter the constants C, c below. B(x,r) open ball, theta(x,r)=r^{-s}mu(B(x,r)). chi is a radial smooth cut-off, 1 on B(0,1), 0 off B(0,2), chi_{x,R}=chi((.-x)/R). U_tau(x)=int_{|x-y|<tau}|x-y|^{1-s}dmu(y).

    M(x,r)=int (1+|y-x|/r)^{-s-1}dmu(y),      D(x,r)=r^{-s}M(x,r).

Elementary: mu(B(x,r))<=2^{s+1}M(x,r); M(x,r)<=M(x,br)<=b^{s+1}M(x,r) (b>=1); M(y,r)<=(1+|x-y|/r)^{s+1}M(x,r). D is comparable with the quantity called fD in [ALL], Section 3.

**The pair of exponents.** Let 3<s<d-1. For kappa' in (1,2) put s_1=s-kappa', sigma=(s+s_1)/2=s-kappa'/2. We use [A], Theorem 4 and (3.7), for the pair (s_1,kappa') in the roles of (s,kappa):
for bounded rho>=0 with compact support in R^d, int K_{s_1}*rho . K_s*rho drho = int Q_x(rho)drho(x), where Q_x is diagonal in the Mellin-spherical coefficients with multipliers beta_l(xi).

(POS) There is e_0 in (0,1/2) such that for every kappa' in [2-e_0,2): beta_l(xi)>0 for all l>=0, xi != 0.

*Lemma 1.1.* (POS) holds if s<=5, or s>=d-3, or d<=15.
Proof. In [A], 3.3, with these exponents, M=(s_1+1)/2, N=(d+1-s)/2, a_l=(l-1+kappa'/2)/2, and it is proved there that theta_l>0, and theta_l<pi if M<=2, or N<=2, or Psi(p)+Psi(q)>Psi(sigma_1)+Psi(sigma_2),
p=3/2+kappa'/4, q=(d+1)/2-kappa'/4, {sigma_1,sigma_2}={sigma/2,(d-sigma)/2}. If s<5, then M<=2 for kappa'>=s-3. If s>=d-3, then N<=2. Let s=5; then M=2+delta, delta=(2-kappa')/2. By [A], (3.5),
pi-theta_l >= [A_eta(a_l+M+N)-A_eta(a_l+N)]-[A_eta(a_l+2+delta)-A_eta(a_l+2)]. The derivative A_eta'(u)=sum_n eta/((u+n)^2+eta^2) is decreasing for u>0, and A_eta'(u+b)>=(1+b)^{-2}A_eta'(u) for u>=1, b>=0.
As a_l+2>=1, the difference is at least (M(1+M+N)^{-2}-delta)A_eta'(a_l+2)>0 if delta is small. Finally let d<=15, M>2, N>2. At kappa'=2 the condition is implied by Psi(2)+Psi(d/2)-2Psi(d/4)>0
(Psi is concave). The left side decreases in d (its derivative is (Psi'(d/2)-Psi'(d/4))/2), and for d=15 it is 2.36954...-2.36507...>0 [Psi(2)=1-gamma, Psi(15/2)=-gamma-2log2+2(1+1/3+...+1/13),
Psi(15/4)=-gamma+pi/2-3log2+4/3+4/7+4/11]. By continuity the strict inequality holds for kappa' close to 2. QED

As in [A], 3.4 (only one value of kappa is needed), beta_l(xi)>=c_l min(xi^2,|xi|^{-d}), and (3.7) of [A] holds.
**From now on (POS) is assumed**, and kappa' in [2-e_0,2), kappa'>3/2, is fixed so close to 2 that there is no integer in (s-1,sigma]. So s-1<sigma<s-3/4, sigma is not an integer, 1<s_1<s-3/2.
C, c depend on d, s, kappa' only, unless something else is said.

(The aim was to prove S1-S4 under (POS); see the verdicts above: this is not achieved.)

## 2. The trilinear form

For a finite measure omega with compact support let g_omega(x,r)=r^{-sigma}omega(B(x,r)), G_omega(x)^2=int_0^infty g_omega(x,r)^2 dr/r and

    H(omega)=int G_omega^2 domega,     F_omega=K_{s_1}*omega,     T(omega)=(1/2) int int K_s(x-y).(F_omega(x)-F_omega(y)) domega(x)domega(y).

For distinct x,y,z let m_- and m_+ be the smallest and the largest of the three distances, and m(x,y,z)=m_-^{1-s}m_+^{-s_1-1}.

(2.1) |K_s(x-y)||K_{s_1}(x-z)-K_{s_1}(y-z)| <= C m(x,y,z).
Proof. Let a=|x-y|, b=|x-z|, c=|y-z|. If b>=2a, the left side is at most Ca^{-s}ab^{-s_1-1}<=Cm. Let b<2a; the left side is at most a^{-s}(b^{-s_1}+c^{-s_1}). If a is the smallest side, all sides are comparable.
If b is the smallest, then c>=a/2 and m_+<=2a, and a^{-s}b^{-s_1}=b^{1-s}a^{-s_1-1}(b/a)^{kappa'-1}<=Cm because kappa'>1. The case that c is the smallest is the same. QED

(2.2) If H(omega)<infinity, then omega has no atoms and int int int m domega^3 <= C H(omega).
Proof. At an atom of mass a_0, G_omega^2>=int_0 (a_0r^{-sigma})^2dr/r=infinity. By symmetry we integrate over the triples with m_-=|x-y|; then |x-z|<=m_+. With g_i=2^{-i sigma}omega(B(x,2^{i+1})) the integral over y,z is at most
C sum_{l<=i}2^{l(1-s)}2^{-i(s_1+1)}2^{(l+i)sigma}g_lg_i = C sum_{l<=i}2^{-(i-l)(1-kappa'/2)}g_lg_i <= C sum g_i^2, since kappa'<2. QED

So T(omega) converges absolutely if H(omega)<infinity. F_omega(x) exists for omega-almost all x, because int|x-z|^{-s_1}domega(z)<=C int_0^infty g_omega(x,r)r^{kappa'/2}dr/r, and

(2.3) |F_omega(x)|<=C R^{kappa'/2}G_omega(x)  for x in B(0,2R), if supp omega is contained in B(0,2R).
Indeed the part r<=8R is estimated by the Cauchy-Schwarz inequality; for r>=4R we have omega(B(x,r))=omega(R^d)=:w, so the part r>=8R is at most CwR^{-s_1}, and G_omega(x)^2>=int_{4R}^{8R}(r^{-sigma}w)^2dr/r>=cw^2R^{-2sigma}. As -s_1=-sigma+kappa'/2, (2.3) follows.

**Lemma 2.1 (coercivity).** T(omega)>=c_1H(omega) for all finite measures omega with compact support in R^d and H(omega)<infinity.
Proof. *Bounded densities rho.* By [A], Theorem 4(a) and (3.7), T(rho)=int Q_x(rho)drho >= c sum_{i<=N} int int_0^infty |V^{psi_i}_r rho|^2r^{-kappa'}dr/r drho. By [A], Proposition 5.4, for the exponents (s_1,kappa'), for this one value kappa=kappa'
(its proof uses the condition (NI) only for the given kappa; sigma is not an integer), H(rho) is at most C times this sum: apply 5.4 to rho with the mollification parameter eps->0. There int_eps^infty Phi(r)r^{-kappa'}dr/r->H(rho), because (r^{-s_1}rho(B))^2r^{-kappa'}=g_rho^2, the square
functions of rho*phi_eps are bounded by CT(rho*phi_eps)->CT(rho), and the error eps^{-kappa'}int Phi(r)omega_{kappa'}(r/eps)dr/r tends to 0, because Phi(r)=O(r^{2(d-s_1)}) for r<=1, 2(d-s_1)>2>kappa' and a_{kappa'}>kappa'. (The normalization theta<=1 in 5.4 is only used for finiteness.)
*General omega.* Let omega_eps=omega*phi_eps. Then T(omega)=(1/6)int int int S domega^3, S = sum over the permutations (a,b,c) of K_s(x_a-x_b).K_{s_1}(x_a-x_c). As in the proof of (2.1), |S|<=Cm, and S is continuous off the set {m_-=0}, which has omega^3-measure 0. The mean value of m over
independent translations of the three points by vectors of length <=eps is at most Cm(x,y,z): this is clear for m_->=4eps; if m_-<4eps<=m_+/4, use that the mean of |x-y+v|^{1-s} over v is at most C max(|x-y|,eps)^{1-s}<=C|x-y|^{1-s}, because s-1<d;
if m_+<16eps, the mean is at most Ceps^{-s-s_1}<=Cm. By dominated convergence T(omega_eps)->T(omega). By Fatou's lemma H(omega)<=liminf H(omega_eps)<=C lim T(omega_eps). QED

Remark 2.2. The lemma is true in R^N for all exponents 1<s_1<s<N, 0<s-s_1<2, for which the multipliers are positive and sigma=(s+s_1)/2 is not an integer. This holds if s>=N-3. In particular it holds for measures omega carried by R^n, n-1<s<n+1, considered as measures in R^{n+1}.
(For s-s_1<1 the bound (2.1) has to be replaced by |S|<=C(m_-^{1-s}m_+^{-s_1-1}), and T is defined by the integral of S/6.)

## 3. The cubic estimate in R^d

Facts from [ALL], (F1) (that is [JN18], Lemma 7.1, (3.16), (3.18), (4.1)): for mu in R(d) and K_delta(v)=v max(|v|,delta)^{-s-1} there are bounded continuous maps S_delta:R^d->R^d with
S_delta-S_delta'=(K_delta-K_delta')*mu (the kernel vanishes off B(0,delta') for delta<=delta'), S_delta(x)-S_delta(z)=int[K_delta(x-y)-K_delta(z-y)]dmu(y), and int S_delta.X dmu->0 (delta->0) for Lipschitz X with compact support.
As |grad K_R|<=C max(|.|,R)^{-s-1}, we have |S_R(x)-S_R(z)|<=CD(z,R)|x-z|/R for |x-z|<=4R.

**Proposition 3.1.** Let mu in R(d), x in R^d, R>0.
(a) H(chi_{x,R}mu) <= C M(x,R)^3R^{-2sigma} (= C D(x,R)^3R^{s+kappa'}).
(b) |S_R(x)|^2 mu(B(x,R)) <= C M(x,R)^3R^{-2s}.
(c) If mu(B(x,bR))<=A_1b^{K_1}mu(B(x,R)) for all b>=1, then H(chi_{x,R'}mu)<=C'D(x,R)^2mu(B(x,R))R^{kappa'} for R<=R'<=4R, and |S_R(x)|<=C'D(x,R), where C' depends also on A_1,K_1.
(d) For 0<rho<=R: int_{B(x,R)}U_rho dmu <= C(rho/R)^{1-kappa'/2}M(x,R)^2R^{1-s} and int_{B(x,R)}U_rho^2dmu <= C(rho/R)^{2-kappa'}M(x,R)^3R^{2-2s}. In case (c), int_{B(x,R)}U_rho dmu<=C'(rho/R)^{1-kappa'/2}D(x,R)mu(B(x,R))R.
(e) If mu != 0, there are c_mu>0 and R_mu with H(chi_{0,R}mu)>=c_mu for R>=R_mu.

Proof. Let x=0, chi=chi_R, omega=chi mu, w=omega(R^d)>0, h(R)=H(omega), D=D(0,R). H(omega) is finite because mu is nice (g_omega<=C_mu r^{kappa'/2} for small r).
*Step 1.* For y in B(0,2R), U_R(y)/R<=(C/R)int_0^{2R}theta(y,r)dr. For r<=eta R we use theta=r^{sigma-s}g=r^{-kappa'/2}g and the Cauchy-Schwarz inequality, for r>=eta R the bound theta(y,r)<=C_eta D. So with g for chi_{4R}mu
(3.1) U_R(y)/R <= C eta^{1-kappa'/2}R^{-kappa'/2}G_{chi_{4R}mu}(y)+C_eta D   (y in B(0,3R), 0<eta<=1).
F=F_omega is Lipschitz on R^d, because |grad K_{s_1}|<=C|.|^{-s_1-1}, s_1+1<s and mu is nice. So int chi^2F.S_delta dmu->0. By the oddness of K_delta and dominated convergence, T(omega)=lim int F.K_delta*omega domega=lim int F.V_delta domega with V_delta=K_delta*omega-chi S_delta. For delta<R
V_delta(y)=int (K_delta-K_R)(y-z)(chi(z)-chi(y))dmu(z)+K_R*omega(y)-chi(y)S_R(y), so |V_delta|<=CU_R/R+CR^{-s}w+CD+|S_R(0)| on B(0,2R). With (2.3), Lemma 2.1, (3.1) and the inequality 2ab<=a^2+b^2 we get
(3.2) h(R) <= C eta^{2-kappa'}h(4R)+C_eta(D(0,R)^2+|S_R(0)|^2)wR^{kappa'}.
*Step 2.* Let Gamma>=4^{s+2}, R_i=4^iR, w_i=int chi_{R_i}dmu, and let j>=0 be the first index with mu(B(0,R_{j+1}))<=Gamma w_j; it exists because mu is nice. So w_i<=Gamma^{-(j-i)}w_j for i<=j. By the facts on S_delta
int S_{R_j}chi_{R_j}dmu=lim_delta (1/2)int int [K_{R_j}-K_delta](y-z)(chi_{R_j}(y)-chi_{R_j}(z))dmu dmu, which is at most (C/R_j)int_{B(0,3R_j)}U_{R_j}dmu. With (3.1) for R_j, the Cauchy-Schwarz inequality and mu(B(0,3R_j))<=Gamma w_j
(3.3) |S_{R_j}(0)|^2 <= C Gamma eta^{2-kappa'}R_j^{-kappa'}h(4R_j)/w_j + C_{Gamma,eta}D(0,R_j)^2.
Moreover |S_R(0)-S_{R_j}(0)|<=C int_R^{2R_j}theta(0,r)dr/r<=C sum_{i<=j}R_i^{-s}w_{i+1} (i<j) + CD(0,R_j) <= C sum_{i<j}4^{s(j-i)}Gamma^{-(j-i-1)}w_jR_j^{-s}+CD(0,R_j)<=C_Gamma D(0,R_j). As w<=Gamma^{-j}w_j and R^{kappa'}=4^{-kappa'j}R_j^{kappa'},
(3.4) |S_R(0)|^2wR^{kappa'} <= (4^{-kappa'}/Gamma)^j { C Gamma eta^{2-kappa'}h(4R_j)+C_{Gamma,eta}D(0,R_j)^2w_jR_j^{kappa'} }.
*Step 3.* Let L=L(s,K_1) be large, Gamma=4^{2L}. The sum Sigma=sum_i 4^{-Li}h(4^iR) is finite since h(R)<=C_mu R^{s+kappa'}. We insert (3.4) in (3.2), write the result for 4^iR, multiply by 4^{-Li} and sum. The terms with h give at most C_L eta^{2-kappa'}Sigma<=Sigma/2 for small eta=eta(L). So
(3.5) h(R)<=C_L sum_i 4^{-Li}D(0,4^iR)^2mu(B(0,2*4^iR))(4^iR)^{kappa'}.
As D(0,4^iR)<=4^iD(0,R) and mu(B(0,2*4^iR))<=C4^{i(s+1)}M(0,R), (a) follows. In case (c) use mu(B(0,2*4^iR))<=C'4^{iK_1}mu(B(0,R)) instead; and h(R')<=C'h-type sum for R' in [R,4R] is the same. (3.4) and (a) for 4R_j give (b) (Gamma is large); (3.3) with j=0 (possible if
Gamma>=A_14^{K_1+1}) and the bound for h(4R) give the second claim of (c). (d): U_rho(y)<=C int_0^{2rho}theta dr<=C rho^{1-kappa'/2}G_{chi_{x,4R}mu}(y); integrate and use (a) or (c). (e) is clear, since h(R) contains int_{B(0,R_0)}int_{2R_0}^{4R_0}(r^{-sigma}mu(B(0,R_0)))^2dr/r dmu. QED

## 4. The far field, and limits

**Lemma 4.1.** Let mu in R(d), R>0. For |x|<R/2 and 0<delta<R/2 put F(x)=S_delta(x)-int_{|y|<R}K_delta(x-y)dmu(y). F does not depend on delta,
(CE) (1/2)int int_{B(0,R)^2}K(x-y).(X(x)-X(y))dmu(x)dmu(y) = -int F.X dmu   for Lipschitz X with supp X in B(0,R/2),
|F(x)-F(z)|<=CD(0,R)|x-z|/R and |F(0)|<=|S_R(0)|+CD(0,R).
Proof. [ALL], Lemma 4.2 and Section 4.2 (with R for T/8, and without the assumption on s). F(x)-F(z)=int_{|y|>=R}[K(x-y)-K(z-y)]dmu(y), and S_delta(0)=S_R(0)+int_{|y|<R}[K_delta-K_R](-y)dmu(y), so F(0)=S_R(0)-int_{|y|<R}K_R(-y)dmu(y). QED

**Definition.** mu_j in R(d) is an *admissible sequence* if there are A, lambda>0 and J_j->infinity with D_{mu_j}(0,rho)<=A rho^{-lambda} for 1<=rho<=J_j. A measure nu on R^d is an *(E)-measure* if
(i) nu(B(0,rho))<=A'rho^{s-lambda} for rho>=1, some A'<infinity, lambda>0; (ii) H(chi_{0,rho}nu)<infinity for all rho; (iii) int int K(x-y).(X(x)-X(y))dnu dnu=0 for all Lipschitz X:R^d->R^d with compact support.
The integral in (iii) converges absolutely: near the diagonal by (ii) and int U_1dnu<=C int G+..., as in Proposition 3.1(d), and for large |y| by (i).

**Lemma 4.2.** Let mu_j be admissible with liminf mu_j(B(0,1))>0. For every R_1>=1 there is R_2 such that for all large j there is R in [R_1,R_2] with mu_j(B(0,R))>=c M_{mu_j}(0,R) and |S_R(0)|<=C A R^{-lambda} (S_R for mu_j).
Proof. Let b be so large that (2/(1+1/(1+b)))^{s+1}>=2^{s+3/4}, and (1-c_2)2^{3/4}>=2^{1/2}. If mu(B(0,bR))<c_2M(0,R), then, since (1+|y|/(2R))<=(1/2)(1+1/(1+b))(1+|y|/R) for |y|>=bR, M(0,2R)>=2^{s+3/4}(1-c_2)M(0,R)>=2^{s+1/2}M(0,R).
This cannot be true for all R=2^iR_1<=R_2/b, because M(0,R_1)>=c>0 and M(0,rho)<=A rho^{s-lambda}. So there is such an R with mu(B(0,bR))>=c_2M(0,R)>=c M(0,bR). For bR in place of R use Proposition 3.1(b): |S_{bR}(0)|^2<=CM^2(bR)^{-2s}=CD(0,bR)^2. QED

**Proposition 4.3.** Let mu_j be admissible and mu_j->nu vaguely. Then nu is an (E)-measure (with the same lambda), and for every rho>=1 and all large j
(4.1) int_{B(0,rho)}U_tau dmu_j <= C(rho)tau^{1-kappa'/2} (0<tau<=1),   int_{B(0,rho)}U_1^2dmu_j<=C(rho),   H(chi_{0,rho}mu_j)<=C(rho); the same holds for nu.
If mu in R(d) and D_mu(0,rho)<=A rho^{-lambda} for all rho>=1, then mu is an (E)-measure.
Proof. (4.1) for mu_j is Proposition 3.1(a),(d). H(omega)=(2sigma)^{-1}int int int max(|x-y|,|x-z|)^{-2sigma}domega^3 is lower semicontinuous, so H(chi_rho nu)<=C(rho), and the rest of (4.1) for nu follows as in 3.1(d). (i) is clear. If nu=0, nothing is left. Otherwise we may
assume, after a dilation, that liminf mu_j(B(0,1))>0. Let supp X be in B(0,rho_1). For given R_1>=4rho_1 let R be as in Lemma 4.2. By (CE), and since |F|<=CAR^{-lambda} on B(0,rho_1) (Lemmas 4.1, 4.2),
|int int_{B(0,R)^2}K(x-y).(X(x)-X(y))dmu_jdmu_j|<=C_XR_1^{-lambda}. For 2rho_1<=l<=R the part of the integral with |x|>=l or |y|>=l is at most C int|X|dmu_j sum_{2^i>=l}D(0,2^i)<=C_Xl^{-lambda}. The part with |x-y|<tau is at most C_X tau^{1-kappa'/2} by (4.1). In the remaining part, with smooth cut-off functions,
we can pass to the limit. The same bounds hold for nu. Let j->infinity, then R_1, l->infinity, tau->0. The last claim is the case of a constant sequence. QED

## 5. Regularity of (E)-measures on R^n

In this section n>=2, n-1<s<n+1, and nu is an (E)-measure on R^n: (i), (ii), (iii) of Section 4 with R^n in place of R^d (sigma is the fixed number of Section 1; K=K_s on R^n). For sigma' in (s-1,s+1) and a finite measure omega let
g(x,r)=r^{-sigma'}omega(B(x,r)), Phi(r)=int g(x,r)^2domega(x), H_{sigma'}(omega)=int_0^infty Phi(r)dr/r, H(eps)=int_eps^infty Phi dr/r. Fix 0<eta_0<1/8, and let sigma_* in [sigma,n), sigma_*+2eta_0<n (note n<s+1).

(NP) Condition on nu, needed only if there is an integer in (sigma,sigma_*]; by the choice of sigma this integer is then m=n-1<s: there are no x_i in supp nu, r_i->0, J_i->infinity, C_0 such that nu_i=nu(x_i+r_i .)/nu(B(x_i,r_i)) converges vaguely to c H^m|_P,
P an m-plane, c>0, and nu_i(B(0,rho))<=C_0rho^{m+2eta_0}, D_{nu_i}(0,rho)<=C_0rho^{m+2eta_0-s} for 1<=rho<=J_i. (We assume m+2eta_0<s.)

**Proposition 5.1.** Under (NP), H_{sigma'}(chi_{0,rho}nu)<infinity for all sigma' in [sigma,sigma_*] and all rho>0.

*Set-up.* Let omega=chi nu with chi(x)=(1-|x|^2/rho^2)_+^p, p>=4 large. We show H_{sigma'}(omega)<infinity; this is enough because rho is arbitrary. By (ii) it is true for sigma'=sigma. Put u=sigma'-s in (-1,1), s'=s+2u=2sigma'-s; so s'>1 and s'<n+1. The measure omega is carried by R^n in R^{n+1}. phi_eps are
the usual mollifiers in R^{n+1}, omega_eps=omega*phi_eps, T'(rho_0)=int K_s*rho_0.K_{s'}*rho_0 drho_0. By [A], Theorem 4 in R^{n+1}, for the pair (s,s') if u>0 and (s',s) if u<0, T'(rho_0)=int Q_x(rho_0)drho_0>=0, and (3.7) of [A] holds; the condition on the dimension is satisfied because the larger exponent is
at least s>n-1>(n+1)-3. The lower bounds for the multipliers are uniform for sigma' in [sigma,sigma_*], sigma' != s ([A], 3.4; the parameters stay in a compact set). varpi(t)=min(t,1/t)^{c_0} with a small c_0>0. C and c_0 below do not depend on eps and sigma', but C may depend on nu, rho, p.

*Step 1 (coercivity).* For sigma' in [sigma,sigma_*]\{s} and 0<eps<=1
(5.1) H(eps) <= C { T'(omega_eps)+int_0^infty Phi(r)varpi(r/eps)dr/r+1 }.
Proof. Let tau(x)=rho-|x|, q_1>(s+1)/(s+1-sigma_*-2eta_0), and call (x,r) a boundary pair if r>=tau(x)^{q_1} (r<=4rho). For these omega(B(x,r))<=C r^{p/q_1}nu(B(x,r)) and chi(x)<=Cr^{p/q_1}; if p is so large that 3p/q_1>=2(sigma_*-sigma), they contribute at most C H_sigma(chi_{0,8rho}nu)<=C to H(eps). The part r>=4rho is
at most C. For the other pairs we follow [A], 5.4. *Step 1 there* (replacing omega_eps by omega in the square functions) costs int_eps^infty Phi(r)(eps/r)^2dr/r. A pair is upper bad if g(x,t)>A_0(t/r)^{eta_0}g(x,r) for some t>=r, lower bad if omega(G')>omega(B(x,r))/2 for
G'={y in B(x,r): g(y,t)>A_0(t/r)^{-eta_0}g(x,r) for some t in [eps,r]}; as in [A] these pairs contribute at most H(eps)/2 for a suitable A_0. For good pairs with r>=N eps we need N, c>0 with
(5.2) sum_{i<=N} omega(B(x,r))^{-1}int_{B(x,Nr)}int_{r/N}^{Nr}|V^{psi_i}_t omega(y)|^2dt/t domega(y) >= c g(x,r)^2   (V normalized with t^{-sigma'}),
where psi_i=psi_i^{sigma'} are the functions of [A], 5.2, with moment condition at sigma'. Then (5.1) follows as in [A] by (5.2)[A] and (3.7)[A]. Suppose that (5.2) fails for all N. We get sigma_i'->sigma_infty in [sigma,sigma_*], N_i->infinity and good pairs (x_i,r_i), eps_iN_i<=r_i<tau(x_i)^{q_1}, for which the left side is <=N_i^{-1}g(x_i,r_i)^2.
Replacing N_i by a more slowly growing sequence we may assume r_iN_i^2<=tau(x_i) (r_i->0, or else tau(x_i)^{q_1} and r_i stay away from 0; in the latter case the limit below is a rescaled copy of omega, a finite measure, which cannot be a plane measure, and an atom is excluded as below). The measures lambda_i=omega(x_i+r_i .)/omega(B(x_i,r_i)) satisfy
lambda_i(B(0,R))<=A_0R^{sigma_i'+eta_0} for R>=1. A subsequence converges to a measure lambda != 0, and V^{psi_i}_t lambda=0 on supp lambda for all t and i. By [A], 5.1 and 5.3 lambda is an atom or sigma_infty is an integer and lambda=cH^{sigma_infty}|_P. The atom is excluded as in [A], 5.3, by the points outside of G'. So
sigma_infty=m and lambda is a plane measure. On B(x_i,N_ir_i) the function chi is comparable with chi(x_i), with ratio ->1. So nu_i=nu(x_i+r_i .)/nu(B(x_i,r_i)) has the same limit, and nu_i(B(0,R))<=2A_0R^{m+2eta_0} for 1<=R<=tau(x_i)/(2r_i). Since (x_i,r_i) is not upper bad (take t=4rho),
nu(B(x_i,r_i))>=omega(B(x_i,r_i))>=c r_i^{sigma_i'+eta_0}. Hence for R>=1
D_{nu_i}(0,R) <= C R^{m+2eta_0-s} + CR r_i^{s+1}tau(x_i)^{-s-1}/nu(B(x_i,r_i)) <= CR^{m+2eta_0-s}+CR r_i^{c'},   c'=s+1-sigma_*-2eta_0-(s+1)/q_1>0,
so both growth conditions in (NP) hold with J_i a small negative power of r_i. This contradicts (NP). QED (5.1)

*Step 2 (mollification).* Let F=K_{s'}*phi_eps*phi_eps*omega and J^0=(1/2)int int K_s(a-b).[F(a)-F(b)]domega domega. Then
(5.3) |T'(omega_eps)-J^0| <= C int_0^infty Phi(r)varpi(r/eps)dr/r.
Proof. This is (4.3) of [A]; there kappa=2u>0, here -2<2u<2, and we have to look at the weights again. With theta_r=r^{-s}omega(B(a,r))=r^ug_r the three parts (i), (ii), (iii) of [A], 4.2, are estimated there (without using kappa>0) by C int domega(a) times
int_eps^infty int_eps^infty (eps/t)min(1,t/r)r^{-2u}theta_ttheta_r dt/t dr/r,   theta_{4eps}int_eps^infty (eps/r)r^{-2u}theta_r dr/r,   [int_0^{8eps}theta_t t dt/t][int_eps^infty theta_r r^{-1-2u}dr/r].
In terms of g the weights are (eps/t)min(1,t/r)(t/r)^u, (eps/r)^{1+u} and (t/eps)^{1+u}(eps/r)^{1+u}. The first one is at most C(eps/t)^c(eps/r)^c, c=c(u)>0: for r<=t it is (eps/t)(t/r)^u<=(eps/t)^{1-u_+}(eps/r)^{u_+}<=(eps/t)^{(1-u_+)/2}(eps/r)^{(1-u_+)/2}; for r>=t it is (eps/t)(t/r)^{1+u}<=(eps/r)^{min(1,1+u)}
<=(eps/t)^{c}(eps/r)^{c} with 2c=min(1,1+u). As |u| stays away from 1, (5.3) follows from the Cauchy-Schwarz inequality with some c_0>0.

*Step 3 (boundary term).* There is delta_0>0, independent of sigma' in [sigma,sigma_*], such that for 0<delta<=delta_0
(5.4) |J^0| <= C_delta (1+H_{sigma'-delta}(chi_{0,8rho}nu)).
Proof. As in [A], 4.3: S_delta'(x)=K_delta'*nu(x) converges absolutely by (i), and int chi^2F.S_delta' dnu=(1/2)int int K_delta'(x-y).(chi^2F(x)-chi^2F(y))dnu dnu->0 (delta'->0) by (iii) and dominated convergence. So J^0=lim int F.V_delta'domega=lim (1/2)int int K^{eps eps}(x-z).[V_delta'(x)-V_delta'(z)]domega domega,
V_delta'(x)=int K_delta'(x-y)(chi(y)-chi(x))dnu(y), K^{eps eps}=K_{s'}*phi_eps*phi_eps. The computation for (4.5) in [A] gives for |x-z|=r'>=delta', x,z in B(0,rho): |V_delta'(x)-V_delta'(z)|<=Cr'[N(x,r')+N(z,r')], N(x,r')=int_{r'}^infty theta_nu(x,t)dt/t+(1/r')int_0^{6r'}theta_nu(x,t)dt; the terms with
S_delta'(z) cancel, and |S_{r'}(z)|<=C int_{r'}^infty theta_nu(z,t)dt/t. The pairs with |x-z|<delta' contribute nothing in the limit, because |V_delta'|<=C(1+U_1)in L^1(omega), K^{eps eps} is bounded and omega has no atoms. As |K^{eps eps}(v)|<=C(eps+|v|)^{-s'}, summation over dyadic shells gives (as in [A], 4.5)
|J^0| <= C int domega(x)int_0^{4rho} theta_omega(x,r)r^{1-2u}{ int_{r/4}^infty theta_nu(x,t)dt/t+(1/r)int_0^{6r}theta_nu(x,t)dt }dr/r.
Let g_+ be the function g for chi_{0,8rho}nu. The part t>=4rho is at most C. For the rest, theta=t^ug_+, and the weights are r^{1-u}t^u for t>=r/4 and r^{-u}t^{1+u} for t<=6r. Both are at most C r^{c_5}t^{c_5} for r,t<=4rho with c_5=(1-max|u|)/2: use t<=4rho if u>=0 and r<=4t in the first case, t<=6r in the second.
So |J^0|<=C int (1+int_0^{4rho}g_+(x,t)t^{c_5}dt/t)^2domega(x), and (5.4) follows with delta_0=c_5/2, because int(t^{-sigma'+delta}nu(B))^2dt/t=int g_+^2t^{2delta}dt/t.

*Step 4 (absorption, [A], Lemma 6.2).* Let sigma' in (sigma,sigma_*], sigma' != s, let 0<delta<=delta_1, where delta_1<=delta_0 will not depend on sigma', and suppose that H_{sigma'-delta}(chi_{0,rho}nu)<infinity for all rho. By (5.1), (5.3), (5.4) there are C, independent of delta, and B<infinity with
H(eps)<=C int_0^infty Phi(r)varpi(r/eps)dr/r+B for 0<eps<=1. Suppose H(0+)=infinity, and let eps_2 in (0,1] be such that H(eps)>2B for eps<=eps_2. Then H(eps)<=2C int Phi varpi(r/eps)dr/r. We multiply by eps^{2delta} and integrate over (0,eps_2) with respect to deps/eps. With
Xi=int_0^infty Phi(r)min(r,eps_2)^{2delta}dr/r, 0<Xi<infinity, the left side is Xi/(2delta), and the right side is at most C'Xi with C' independent of delta (if 4delta<=c_0). This is false for delta<=delta_1. So H_{sigma'}(omega)<infinity. Starting from sigma'=sigma we reach every sigma' in [sigma,sigma_*], sigma' != s,
after finitely many steps, and sigma'=s by monotonicity in sigma'. QED (Proposition 5.1)

**Corollary 5.2.** Let nu != 0 be an (E)-measure on R^m, m=floor(s)<s. Then for nu-almost all x and all sigma'<m: r^{-sigma'}nu(B(x,r))->0 as r->0.
Proof. There is no integer in (sigma,sigma_*] for sigma_*<m; so (NP) is not needed. If int_0^1(r^{-sigma'}nu(B(x,r)))^2dr/r<infinity, then r^{-sigma'}nu(B(x,r))->0. QED
