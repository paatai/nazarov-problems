Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): AD-regular reflectionless measures in higher codimension

Final version (22 December 2026; first version saved 01:58, complete proofs of all claims 03:45 Pacific time).

## 0. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Potential: existence of the Lipschitz function u, uniqueness, A well defined | **VALID** | Section 3 |
| Regular points: E(x,r)<eps_1 for one r implies x regular, G a C^1 submanifold near x, u constant on it | **VALID** (even C^{1,alpha}) | Section 4 |
| Theorem A | **VALID** | Section 2 |
| Theorem B (all pairs n<d) | **VALID** | Section 6 |
| Theorem C | **VALID** | Section 5 |
| Theorem D(a)-(e) (good pairs) | **VALID**, given Theorems 2 and 2' of `riesz-square-function/constructor_A.md` | Section 7 |
| Good pairs: all n if d<=11, all d if min(n,d-n)<=3 | consistent with a numerical check for d<=40 (`code_blind_A2/good_pairs.py`); contained in Theorem 1 of the quoted file | - |

Black boxes used: Theorems 1 and 2 of `blind_statements_A.md` (codimension one; eps-flat at infinity), for D the quoted square-function identity with its positivity, for B Kirchheim-Preiss, for C and D standard facts on flat chains mod 2 (listed in 5.0).

**Route.** *Potential*: antisymmetry shows that A is well defined, and comparison of F(x) with the weak value on a bump of size dist(x,G) gives |F-A|<=C. *Regular points*: compactness and Theorem 2 give flatness at all small scales; the reflectionless identity tested with the height function gives a Caccioppoli inequality in H^{1/2}, the blow-ups solve (-Delta)^{1/2}h=const and are affine, so the excess decays like a power. *Theorem B*: by compactness mu is uniformly distributed; then the mean curvature vector H(x) at a smooth point satisfies H(x).grad g_s(x)=4s^2int|pi_{N_x}(x-y)|^2e^{-s|x-y|^2}dmu(y) for all Gaussian averages g_s, and integration over s contradicts the reflectionless condition unless G is in x+T_xG. *Theorem C and D(d),(e)*: u is subharmonic on (n+1)-dimensional minimal surfaces; testing the first variation of a minimal filling V of a level cycle with X=h(u)grad u gives the flux inequality H^n(M cap Omega)<=C M(D) (Proposition 5.2) for every level set M of u which is closed up by a chain D. With D=0 this is Theorem C; for non-compact level cycles it gives lower n-regularity, hence u has finitely many values on G and D(b) applies. *Theorem D(a)-(c)*: the square function at x equals int|x-y|^{-n-1}(u(x)-u(y))dmu(y) up to bounded errors; where this is bounded, tangent measures are conical, and conical measures have constant u on G and vanishing square function about every point.

## 1. Conventions and preliminaries

mu is always n-AD-regular with constants c_0,C_0; G=supp mu; C,c>0 are constants that depend only on d,n,c_0,C_0 (c also denotes levels of u; this will be clear from the context). "Limits" of measures are weak limits (convergence against functions in C_c(R^d)). For x in R^d, r>0 let mu_{x,r}(A):=r^{-n}mu(x+rA).

**1.0 (Black boxes).** *Theorem 1* (`blind_statements_A.md`): a (d-1)-AD-regular reflectionless measure on R^d, d>=2, is flat. *Theorem 2* (same file): there is eps=eps(d,n,c_0,C_0)>0 such that an n-AD-regular reflectionless measure with constants c_0,C_0 and liminf_{R->infty}E(x_0,R)<eps for one x_0 in G is flat. Nothing else from that file is used except the definitions.

**1.1 (Size estimates).** mu(B(x,r))<=2^nC_0r^n for all x,r; for beta<n, int_{B(x,r)}|x-y|^{-beta}dmu(y)<=C r^{n-beta}; for beta>n, int_{|x-y|>=r}|x-y|^{-beta}dmu(y)<=C r^{n-beta} (dyadic annuli). By a Vitali covering argument, H^n(G cap B(x,r))<=C r^n (lower bound c_0r^n), so G has Lebesgue measure 0, and H^{n+1}(G)=0.

**1.2 (The pairing does not depend on the truncation).** Let f be Lipschitz with compact support and int f dmu=0. For a bounded Borel set W with dist(supp f,W^c)>0 put

 I_W(f):=(1/2)int_W int_W K(x-y)(f(y)-f(x))dmu(x)dmu(y) + int_{W^c} int K(x-y)f(y)dmu(y) dmu(x).

Both integrals converge absolutely: the first integrand is bounded by Lip(f)|x-y|^{1-n}; in the second, for |x| large, int K(x-y)f(y)dmu(y)=int(K(x-y)-K(x))f(y)dmu(y)=O(|x|^{-n-1}). If W subset W', then I_{W'}-I_W consists of pairs with at least one point in W'\W, where f=0; pairs with both points in W'\W give 0, the two kinds of mixed pairs give together int_{W'\W}int K(x-y)f(y)dmu(y)dmu(x), which cancels the change of the second term. So I_W does not depend on W; for W=B(0,N) it equals <R(f mu),1> (since int f dmu=0, the term K(x) in the definition does not contribute for fixed x). In particular the definition of "reflectionless" does not depend on the choice of the origin, and:

**1.3 (Invariance).** If mu is reflectionless, so is mu_{x,r}, with the same constants c_0,C_0, and E_{mu_{x,r}}(0,rho)=E_mu(x,r rho). The same holds for images under rotations.

**1.4 (Compactness).** Let mu_j be n-AD-regular with constants c_0,C_0 and reflectionless, 0 in supp mu_j. Then a subsequence converges to a measure mu, which is n-AD-regular with the same constants and reflectionless; supp mu_j converges to supp mu locally in the Hausdorff distance; and for r,t>0

 E_mu(0,r) <= (1+t)^{(n+2)/2} liminf E_{mu_j}(0,(1+t)r), limsup E_{mu_j}(0,r) <= (1+t)^{(n+2)/2} E_mu(0,(1+t)r). (1.1)

*Proof.* Weak compactness gives a limit mu along a subsequence. If x in supp mu, then dist(x,supp mu_j)->0 (otherwise mu(B(x,s))<=liminf mu_j(B(x,s))=0 for a subsequence and small s); if x_j in supp mu_j, x_j->x, then mu(closed B(x,s))>=limsup mu_j(closed B(x,s))>=limsup mu_j(B(x_j,s-|x-x_j|))>=c_0s^n, so x in supp mu. This gives the Hausdorff convergence, the lower bound mu(B(x,r))>=c_0r^n, and the upper bound follows from mu(B(x,r))<=liminf mu_j(B(x,r))<=liminf mu_j(B(x_j,r+|x-x_j|)). Reflectionless: let f be a test function for mu, h Lipschitz with compact support and int h dmu=1, f_j:=f-(int f dmu_j/int h dmu_j)h. Then f_j->f uniformly, with bounded Lipschitz constants, and I_{B(0,N)}(f_j)=0 for mu_j. Choose N with mu({|x|=N})=0. The first integral converges because its integrand is continuous off the diagonal and bounded by C|x-y|^{1-n}, whose integral over {|x-y|<s}, x,y in B(0,N), is O(s) uniformly in j; in the second, the kernel K(x-y)-K(x) is continuous on {|x|>=N} times supp f and O(|x|^{-n-1}), with uniformly small tails. So <R(f mu),1>=0.
(1.1): let chi in C_c(B(0,(1+t)r)), 1_{B(0,r)}<=chi<=1. Minimal planes for mu_j on B(0,(1+t)r) can be chosen in a compact set of planes (planes at distance >=C r from 0 are not competitive with planes through 0, since mu_j(B(0,r))>=c_0r^n). For a subsequence they converge to a plane P, int chi dist(.,P_j)^2dmu_j->int chi dist(.,P)^2dmu by uniform convergence of the integrands, which gives the first inequality; for the second use a minimal plane of mu. QED

## 2. Theorem A

**Theorem A is VALID.** *Proof.* Let G be contained in an affine (n+1)-plane P. By 1.2 we may translate and assume 0 in P, so P is a linear space, isometric to R^{n+1}. For x,y in G, x-y in P and K(x-y) in P. For x in G the ball B(x,r) meets P in the ball of P, and mu lives on P, so mu is an n-AD-regular measure on P with the same constants. Let g be a Lipschitz function on P with compact support and int g dmu=0. Extend it to a compactly supported Lipschitz function f on R^d (f(x)=g(pi_Px)chi(|x-pi_Px|)). The numbers in I_W(f) only involve values of f on G, so <R(f mu),1>, computed in R^d, is the vector of P computed in P with the kernel K(x)=x/|x|^{n+1}, which is the (d'-1)-Riesz kernel of R^{d'}, d'=n+1>=2. So mu is reflectionless in R^{d'}, and Theorem 1 gives mu=cH^n|_L with an affine n-plane L of P. QED

(For n=d-1 the statement is Theorem 1. Conversely, a flat measure lies in many (n+1)-planes.)

## 3. The potential

Let K_1(y):=1_{|y|>=1}K(y), F(x):=int[K(x-y)+K_1(y)]dmu(y) for x not in G (absolutely convergent, since K(x-y)+K(y)=K(x-y)-K(-y)=O(|x||y|^{-n-1}) for |y|>=2|x|), and for Lipschitz vector fields X with compact support let Lambda(X) be the left side of the formula in the statement that defines A.

**3.1 (A is well defined).** *Lambda(X) does not depend on N, and Lambda(X)=A.int X dmu with A_j:=Lambda(he_j), where h is any Lipschitz function with compact support and int h dmu=1.* Proof. Passing from N to N'>N changes the first term by int X(x).int_{N<=|z|<N'}K(x-z)dmu dmu (both kinds of mixed pairs), the second by -int X.int_{N<=|z|<N'}(K(x-z)+K(z)) and the third by int X.int_{N<=|z|<N'}K(z): total 0. Lambda is linear. If X=fe with int f dmu=0, then the term with int_{1<=|z|<N}K vanishes, int f(x)int_{|z|>=N}K(z)=0, and with the substitution (x,z)->(z,x) and K(-v)=-K(v),

 Lambda(fe)=-e.<R(f mu),1>=0.

For general X=sum f_je_j write f_j=(f_j-(int f_jdmu)h)+(int f_jdmu)h. QED

**3.2 (Boundedness).** *|F(x)-A|<=C for all x not in G.* Proof. Let delta=dist(x,G), x' in G with |x-x'|=delta, phi(y):=eta((y-x')/delta)/int eta((.-x')/delta)dmu with a fixed bump eta in C_c^infty(B(0,1)), eta=1 on B(0,1/2). So int phi dmu=1, supp phi subset B(x',delta), 0<=phi<=C delta^{-n}, Lip(phi)<=C delta^{-n-1}. Let W:=B(x',4delta), N large. By 3.1, A_j=Lambda(phi e_j). The pairs in Lambda(phi e_j) with exactly one point in W contribute int phi(y)int_{|z|<N,z not in W}K(y-z)dmu(z)dmu(y); so

 F(x)-A = int_W K(x-z)dmu(z) - (1/2)int_W int_W K(y-z)(phi(y)-phi(z))dmu(z)dmu(y) + int phi(y) int_{W^c}[K(x-z)-K(y-z)]dmu(z)dmu(y). (3.1)

First term: |K(x-z)|<=delta^{-n} on G, mu(W)<=C delta^n. Second: <=C delta^{-n-1}int_W int_W|y-z|^{1-n}<=C. Third: for z not in W and y in supp phi, |K(x-z)-K(y-z)|<=C delta|z-x'|^{-n-1}, with integral <=C. QED

**3.3 (Existence and uniqueness).** Let phi_n(z):=|z|^{1-n}/(1-n) (n>=2), phi_1(z):=log|z|; grad phi_n=K. Put

 U(x):=int_{|y|<1}phi_n(x-y)dmu(y)+int_{|y|>=1}[phi_n(x-y)-phi_n(-y)+x.K(y)]dmu(y).

The integrand of the second integral is O(|x|^2|y|^{-n-1}) for |y|>=2|x| (Taylor, grad phi_n(-y)=-K(y)), so U(x) is finite for every x by 1.1 (integrable singularity at y=x), and U is continuous (the singularity is uniformly integrable). As a distribution on R^d, grad_x of the integrand is K(x-y)+K_1(y): grad phi_n=K holds in the sense of distributions because K in L^1_loc and |phi_n(z)||z|^{d-1}->0 (n<d). By Fubini (int_B|K(x-y)|dx<=C, and the tails are O(|y|^{-n-1})), grad U=F as distributions; F is defined a.e. because G is a null set. By 3.2, F is bounded, so U is Lipschitz. Then u:=U-A.x is Lipschitz with grad u=F-A on R^d minus G. If u_1,u_2 are Lipschitz with the same gradient off G, then grad(u_1-u_2)=0 a.e., so u_1-u_2 is constant. **The claim on the potential is VALID.** By 3.2, u is Lipschitz with constant C.

**3.4 (Scaling, flat measures, convergence).** (a) The function F-A is the "value of R mu minus its weak value on G", so it is invariant: F_{mu_{x,r}}(z)-A_{mu_{x,r}}=F_mu(x+rz)-A_mu, and the potential of mu_{x,r}, normalised by the value 0 at 0, is (u(x+rz)-u(x))/r. (Both sides have the same gradient off the support.)
(b) If mu=cH^n|_P, P an n-dimensional linear space, then the normalised potential is u(z)=c gamma_n dist(z,P), gamma_n:=int_{R^n}(1+|w|^2)^{-(n+1)/2}dw. Indeed by the symmetries of mu (translations along P and rotations fixing P) F-A is a function of the normal component t in P^perp, parallel to t, and int_P K(z-w)dw has normal component t gamma_n/|t|, while the tangential part vanishes by symmetry; similarly A=0.
(c) If mu_j->mu as in 1.4 and u_j,u are the potentials normalised by 0 at 0, then u_j->u locally uniformly. Proof: for x not in G choose p in G and W=B(p,R), R>=4(|x-p|+1), with mu(partial W)=0; formula (3.1) holds with W and a bump phi of radius 1 at p (same proof). All three terms converge (the integrands are continuous for large j because dist(x,supp mu_j)>=dist(x,G)/2, the double integral has an integrable singularity as in 1.4, the tails are uniformly small). So grad u_j->grad u pointwise off G. The u_j are uniformly Lipschitz; every subsequence has a subsequence converging locally uniformly to a Lipschitz function with gradient grad u off G, vanishing at 0, that is to u. As D^2u_j(x)=int D^2phi_n(x-y)dmu_j(y) off supp mu_j (absolute convergence), also D^2u_j->D^2u and grad u_j->grad u locally uniformly off G. QED

## 4. Regular points

Let eps:=eps(d,n,c_0,C_0) be the number of Theorem 2.

**4.1 Proposition.** There are delta_1>0 and, for every theta in (0,1), a number s=s(theta) in (0,1/8), depending only on d,n,c_0,C_0 (and theta), such that the following holds. Let mu be reflectionless (with constants c_0,C_0), x in G, E(x,r)<delta_1. Then for all y in G cap B(x,r/4) and 0<rho<=s r there are an n-dimensional linear space P and a number m in [c,C] such that

 (i) E(y,rho)<=theta; (ii) G cap B(y,8rho) is contained in {y+z: dist(z,P)<=theta rho}, and every point of (y+P) cap B(y,4rho) has distance <=theta rho from G;
 (iii) |u(y+z)-u(y)-m gamma_n dist(z,P)|<=theta rho for |z|<=8rho.

*Proof.* Fix eta_0 with 2^{(n+2)/2}eta_0<eps/2. Step 1: there is delta_1 such that E(x,r)<delta_1 implies E(y,rho)<eta_0 for all y in G cap B(x,r/2), 0<rho<=r/2. Suppose not. By 1.3 there are mu_j with 0 in G_j, E_j(0,1)->0 (note E(y,r/2)<=2^{(n+2)/2}E(x,r)) and rho_j<=1 with E_j(0,rho_j)>=eta_0. Let sigma_j be the supremum of such rho_j; then E_j(0,rho)<eta_0 for sigma_j<rho<=1, and there is tau_j in [sigma_j/2,sigma_j] with E_j(0,tau_j)>=eta_0. As E(0,tau)<=(1/tau)^{(n+2)/2}E(0,1), sigma_j->0. A subsequence of (mu_j)_{0,tau_j} converges to a reflectionless nu (1.4) with E_nu(0,R)<=2^{(n+2)/2}eta_0<eps for R>=3 (by (1.1) with t=1), so nu is flat by Theorem 2, hence E_nu(0,.)=0; but E_nu(0,2)>=2^{-(n+2)/2}limsup E_j(0,tau_j)>0. Contradiction.
Step 2: suppose the proposition fails for this delta_1 and some theta. Then there are mu_j, x_j, r_j, y_j in G_j cap B(x_j,r_j/4), rho_j with rho_j/r_j->0, for which (i), (ii) or (iii) fails for all P,m. The measures (mu_j)_{y_j,rho_j} have E(0,R)<eta_0 for 1<=R<=r_j/(4rho_j)->infty (Step 1), so a subsequence converges to a flat measure m H^n|_P (Theorem 2), 0 in P, with m in [c,C] by AD-regularity. By (1.1), the Hausdorff convergence of the supports, and 3.4(b),(c), (i)-(iii) hold for this P, m and large j. Contradiction. QED

**4.2 Consequence.** If E(x,r)<delta_1, then every y in G cap B(x,r/4) is regular, by (i). So the set of regular points is relatively open in G and S is closed. We put eps_1:=delta_1. It remains to prove the C^1 property and that u is constant on G near x.

**4.3 Lemma (decay of the excess).** For x in G, r>0 let Ex(x,r):=sup_{k>=0}2^{-k/2}E(x,2^kr) (finite, since E<=C). *There is e_0>0, depending only on d,n,c_0,C_0, such that with tau:=2^{-n-5}: Ex(x,r)<=e_0 implies Ex(x,tau r)<=(1/2)Ex(x,r).*

*Proof.* Let x=0, r=1. If 2^k tau>=1, choose i>=0 with 2^i<=2^k tau<2^{i+1}; then 2^{-k/2}E(0,2^k tau)<=tau^{1/2}2^{-i/2}2^{(n+2)/2}E(0,2^{i+1})<=2^{(n+3)/2}tau^{1/2}Ex(0,1)<=(1/2)Ex(0,1). So it is enough to show E(0,rho)<=(1/2)Ex(0,1) for tau<=rho<=1. Suppose that this fails for every e_0: there are reflectionless mu_j (constants c_0,C_0), 0 in G_j, e_j:=Ex_j(0,1)->0, e_j>0, and rho_j in [tau,1] with E_j(0,rho_j)>e_j/2.

(1) *Set-up.* As E_j(0,R)->0 for every R, by 1.4 and Theorem 2 a subsequence converges to a flat measure mu_0=cH^n|_P, P linear. Let P_j be a minimizing plane for E_j(0,1); P_j->P, and after rotations tending to the identity P_j=a_j+P with a_j in P^perp, a_j->0. Put h_j(y):=(pi_{P^perp}(y)-a_j)/e_j in P^perp, so |h_j(y)|=dist(y,P_j)/e_j. We have

 int_{B(0,R)}|h_j|^2dmu_j <= C R^{n+3} for all R>=1. (4.2)

Indeed, let Q_i be a minimizing plane for E_j(0,2^i), Q_0=P_j. An n-AD-regular measure gives measure <=C eta rho^n to the eta rho-neighbourhood of an (n-1)-plane in a ball B(0,rho); so there are n+1 points of G_j cap B(0,2^i) which span a simplex of volume >=c2^{in} and, by Chebyshev's inequality, may be chosen with distances <=C2^i.2^{i/2}e_j from both Q_i and Q_{i+1}. Hence |dist(y,Q_i)-dist(y,Q_{i+1})|<=C2^k2^{i/2}e_j for |y|<=2^k, k>=i (trivially if 2^{i/2}e_j>=c). Summing over i<k, dist(y,P_j)<=dist(y,Q_k)+C2^{3k/2}e_j for |y|<=2^k, and (4.2) follows from E_j(0,2^k)<=2^{k/2}e_j.

(2) *The equation.* Let X be a Lipschitz map R^d->P^perp with compact support in the interior of the bounded set W and int X dmu_j=0. For v in P^perp, K(y-z).v=e_j(h_j(y)-h_j(z)).v|y-z|^{-n-1}. So 1.2, applied to the components of X, gives after division by e_j

 (1/2)int_Wint_W(h_j(y)-h_j(z)).(X(y)-X(z))|y-z|^{-n-1}dmu_jdmu_j+int_{W^c}int(h_j(y)-h_j(z)).X(y)|y-z|^{-n-1}dmu_j(y)dmu_j(z)=0. (4.3)

In the second integral we may add h_j(z)|z|^{-n-1} to the factor of X(y), since int X dmu_j=0.

(3) *Caccioppoli inequality.* For all R>=1: int_{B(0,R)}int_{B(0,R)}|h_j(y)-h_j(z)|^2|y-z|^{-n-1}dmu_jdmu_j<=C(R). (4.4)
Let eta in C_c^infty(B(0,2R)), 0<=eta<=1, eta=1 on B(0,R), xi in C_c^infty(B(0,R/2)), xi>=0, xi=1 on B(0,R/4), W=B(0,4R), X:=eta^2h_j-xi w_j with w_j in P^perp such that int X dmu_j=0; by (4.2), |w_j|<=C(R). Let J:=int_Wint_W|eta h_j(y)-eta h_j(z)|^2|y-z|^{-n-1}, a finite number as h_j is Lipschitz. The identity (a-a').(t^2a-t'^2a')=|ta-t'a'|^2-(t-t')^2a.a' shows that the first integral in (4.3) for the part eta^2h_j is at least J/2-C(R)int_W|h_j|^2dmu_j. In the part with xi w_j only pairs with one point in B(0,R/2) contribute; if the other point is in B(0,R), h_j=eta h_j at both points and the contribution is at most C(R)|w_j|intint|eta h_j(y)-eta h_j(z)||y-z|^{-n}<=C(R)|w_j|J^{1/2} (Cauchy-Schwarz, int_Wint_W|y-z|^{1-n}<infty), otherwise |y-z|>=R/2 and it is at most C(R)|w_j|int_W|h_j|dmu_j. In the second integral, for |y|<=2R, |z|>=4R, |(h_j(y)-h_j(z))|y-z|^{-n-1}+h_j(z)|z|^{-n-1}|<=C|h_j(y)||z|^{-n-1}+CR|h_j(z)||z|^{-n-2}, and by (4.2) int_{|z|>=1}|h_j(z)||z|^{-n-2}dmu_j<=C sum_k2^{-k(n+2)}2^{kn/2}2^{k(n+3)/2}=C sum_k2^{-k/2}<=C. So J<=C(R)(1+J^{1/2}), which gives (4.4).

(4) *Strong convergence.* By (4.2) a subsequence of the vector measures h_jmu_j converges weakly to h mu_0 with h in L^2_loc(mu_0), int_{B(0,R)}|h|^2dmu_0<=CR^{n+3}. Moreover, for every continuous g and every R: int_{B(0,R)}|h_j-g|^2dmu_j->int_{B(0,R)}|h-g|^2dmu_0. (4.5) Proof: let rho_delta(y)=rho(y/delta), rho in C_c(B(0,1)), rho>=0, rho=1 on B(0,1/2), and let A_j(y), g_delta(y) be the averages int rho_delta(y-z)h_j(z)dmu_j(z)/int rho_delta(y-z)dmu_j(z) and the same with h,mu_0. By Jensen and (4.4), int_{B(0,R)}|h_j-A_j|^2dmu_j<=C delta^{-n}intint_{|y-z|<delta}|h_j(y)-h_j(z)|^2<=C(R+1)delta. For fixed delta, sup_{G_j cap B(0,R)}|A_j-g_delta|->0 as j->infty (uniform convergence of numerators and denominators, which are equicontinuous; the denominators are >=c delta^n on G_j), and g_delta->h in L^2(mu_0|_{B(0,R)}) as delta->0. This gives (4.5).

(5) *Limit equation.* Let f in C_c^infty(R^d), int f dmu_0=0, v in P^perp, f_j:=f-t_jxi_0 with a fixed xi_0 in C_c^infty, int xi_0dmu_0=1, and t_j->0 such that int f_jdmu_j=0. Use X=f_jv in (4.3), with the added term. The part |y-z|<delta of the first integral is <=C(W)delta^{1/2} by (4.4) and Cauchy-Schwarz; the rest converges by weak convergence of h_jmu_j and mu_j; the part |z|>R' of the second integral is <=CR'^{-1/2} as in (3). So (4.3) holds for h, mu_0, X=fv. Writing this out (mu_0=cH^n|_P), int_P h.v Lf dH^n=0 for all f in C_c^infty(P) with int f=0, Lf(y)=p.v.int_P(f(y)-f(z))|y-z|^{-n-1}dz=c'(-Delta)^{1/2}f; here Lf=O((1+|y|)^{-n-2}) since int f=0, and int|h|(1+|y|)^{-n-2}<infty. By approximation in the Schwartz space the same is true for Schwartz functions f with hat f=0 near 0, so hat h (a tempered distribution) vanishes on all functions in C_c^infty(R^n minus 0). So h is a polynomial, and by its growth h is affine.

(6) *Contradiction.* The graph P_j':={y: pi_{P^perp}(y)=a_j+e_jh(pi_P(y))} is an n-plane, dist(y,P_j')<=e_j|h_j(y)-h(pi_Py)|, so by (4.5) with g=h composed with pi_P, E_j(0,rho_j)^2<=tau^{-n-2}e_j^2int_{B(0,1)}|h_j-h(pi_P)|^2dmu_j=o(e_j^2). This contradicts E_j(0,rho_j)>e_j/2. QED

**4.4 Proposition.** *If E(x,r)<delta_1, then G is an n-dimensional C^{1,alpha'} submanifold near x (in a ball of radius c r), with alpha'>0, c>0 depending only on d,n,c_0,C_0.*
*Proof.* Take theta:=e_0 in 4.1, s=s(e_0). For y in G cap B(x,r/4) we have E(y,rho)<=e_0 for rho<=sr and E<=C always; so Ex(y,r_1)<=e_0 for r_1:=2^{-k_0}sr with C2^{-k_0/2}<=e_0. Iterating 4.3, E(y,rho)<=C(rho/r)^alpha for all rho<=r, alpha=log2/log(1/tau). Let P_{y,rho} be the direction of a minimizing plane for E(y,rho). As in step (1) of 4.3, |P_{y,rho}-P_{y',rho'}|<=C(rho/r)^alpha (distance of the orthogonal projections) for |y-y'|<=rho/4, rho/2<=rho'<=rho. So T_y:=lim_{rho->0}P_{y,rho} exists, |T_y-P_{y,rho}|<=C(rho/r)^alpha, |T_y-T_{y'}|<=C(|y-y'|/r)^alpha. If z in G cap B(y,rho/2) has distance D from the minimizing plane, then the ball B(z,D/2) has measure >=cD^n and contributes >=cD^{n+2} to the integral, so D<=C rho E(y,rho)^{2/(n+2)}. The same holds for z=y. With alpha'=2alpha/(n+2) this gives

 |pi_{T_y^perp}(z-y)|<=C|z-y|(|z-y|/r)^{alpha'} for y in G cap B(x,r/4), z in G, |z-y|<=r/4. (4.6)

Let pi(y):=pi_{T_x}(y-x). For y,y' in G cap B(x,c_2r), c_2 small, |pi_{T_x^perp}(y-y')|<=|pi_{T_y^perp}(y-y')|+|T_x-T_y||y-y'|<=(1/4)|y-y'|. So G cap B(x,c_2r) is the graph over a set A in T_x of a Lipschitz function psi. A contains T_x cap B(0,c_3r) for small c_3: otherwise let w_0, |w_0|<c_3r, be a point outside the compact set A'=pi(G cap closed B(x,c_2r/2)), let pi(y_1) be a nearest point of A' and t:=|w_0-pi(y_1)|<=c_3r. By 4.1(ii) for (y_1,t) (with theta small and s(theta)>=c_3) and since the plane there is close to T_{y_1} and to T_x, there is z in G with |z-y_1-(w_0-pi(y_1))|<=t/2, hence |pi(z)-w_0|<=t/2 and z in B(x,c_2r/2), a contradiction. By (4.6) psi is differentiable at every point of T_x cap B(0,c_3r), the tangent plane of the graph at y is T_y, and it is Hölder continuous. QED

**4.5 Proposition.** *If E(x,r)<delta_1, then u is constant on G near x.*
*Proof.* Let y,y' in G near x, |y-y'|=rho<=s(theta)r. By 4.1(iii) and (ii) for (y,rho), |u(y')-u(y)|<=m gamma_n dist(y'-y,P)+theta rho<=C theta rho. So |u(y')-u(y)|=o(|y-y'|) uniformly, and u has derivative 0 along C^1 curves in the C^1 graph of 4.4. QED

**So the claim on regular points is VALID** (with C^{1,alpha'} instead of C^1).

**4.6 Compact sets of regular points.** If M' is a compact subset of G minus S and theta>0, then there is rho_0>0 such that 4.1(i)-(iii) hold for all y in M' and all rho<=rho_0: every point y of M' has a ball B(y,r_y) with E(y,4r_y)<delta_1, and finitely many balls B(y,r_y/4) cover M'.

## 5. A flux inequality for the levels of u; Theorem C

In this section n<=d-2 (for n=d-1 all theorems follow from Theorem 1).

**5.0 Facts on chains.** "Chain" means flat chain mod 2 (Fleming, Trans. AMS 121 (1966); Federer, Geometric Measure Theory, 4.2.26 with nu=2); M is the mass, ||T|| the mass measure. Used facts: (F1) k-chains T_j with supports in a fixed ball and bounded M(T_j)+M(∂T_j) (∂=boundary) are precompact in the flat norm; M is lower semicontinuous, ∂ and push-forwards by Lipschitz maps are continuous for flat convergence. (F2) A chain of finite mass is rectifiable: T=[[R]], ||T||=H^k|_R with R countably k-rectifiable, H^k(R)=M(T); each such R defines a chain. (F3) A k-cycle Gamma (k>=1) with compact support and finite mass bounds a (k+1)-chain of least mass; it has compact support and mass <=C M(Gamma)^{(k+1)/k}. Among all k-chains with a given boundary there is one of least mass. (F4) (Constancy) A k-chain of finite mass in R^k is a set E of finite measure; if ∂[[E]]=0 in a connected open set U, then E cap U or U minus E is a null set. (F5) (Slicing) If M(T)+M(∂T)<infty locally, then for every p and a.e. r, T|_{B(p,r)} is a chain, and ∂(T|_{B(p,r)})-(∂T)|_{B(p,r)} is supported in spt T cap boundary of B(p,r) and has mass <=(d/dr)||T||(B(p,r)). (F6) If Q is a k-chain of least mass for its boundary, then ||Q|| is stationary off spt ∂Q, and the monotonicity formula gives ||Q||(B(x,rho))>=omega_krho^k for x in spt Q, rho<dist(x,spt ∂Q). All notions are used also locally (chains with locally finite mass).

**5.1 The chains [[M]].** Let M be a subset of G minus S that is relatively open in G. By 4.4, M is an n-dimensional C^1 submanifold of R^d with H^n(M cap B(x,r))<=Cr^n; [[M]] is the chain (locally finite) with multiplicity one on M. The set Sigma_M:=closure(M) minus M is closed, and ∂[[M]]=0 off Sigma_M.

**Lemma 5.1.** *Let Sigma be a closed set such that ∂[[M]]=0 off Sigma (for example Sigma=Sigma_M). If H^{n-1}|_Sigma is locally finite, then ∂[[M]] has locally finite mass and ||∂[[M]]||<=C H^{n-1}|_Sigma. In particular ∂[[M]]=0 if H^{n-1}(Sigma)=0.*
*Proof.* Let O be bounded and open, h:=H^{n-1}(Sigma cap closure(O)), 0<e<1. Cover the compact set Sigma cap closure(O) by finitely many balls B(x_i,r_i), r_i<e, sum r_i^{n-1}<=C(h+e). As int_{r_i}^{2r_i}H^{n-1}(M cap boundary B(x_i,r))dr<=H^n(M cap B(x_i,2r_i))<=Cr_i^n, there are r_i' in (r_i,2r_i) such that for O_e:=O minus the union of the closed balls B(x_i,r_i') the chain [[M cap O_e]] has in O a boundary of mass <=C sum r_i^{n-1}<=C(h+e) (F5). H^n(M cap O minus O_e)<=C sum r_i^n<=Ce(h+e)->0. By lower semicontinuity, ||∂[[M]]||(O)<=Ch. Apply this to open neighbourhoods O of compact sets. QED

**Proposition 5.2 (flux inequality).** *There is C_1=C_1(d,n,c_0,C_0) such that the following holds. Let c be real, M a subset of (G minus S) cap {u=c}, relatively open in G, Omega an open ball, or Omega=R^d if M is bounded. If D is a chain with compact support and finite mass such that [[M cap Omega]]+D is a cycle, then H^n(M cap Omega)<=C_1M(D).*

*Proof.* (1) We may assume that D has least mass among the chains with the same boundary. spt ∂D is contained in Sigma_M u boundary(Omega), so it does not meet M cap Omega; by (F6) the density of ||D|| is >=1 on spt D minus spt ∂D, so H^n(M cap Omega cap spt D)<=C M(D). Hence it is enough to show H^n(M')<=C M(D) for every compact M' contained in (M cap Omega) minus spt D.

(2) Let N:=[[M cap Omega]]+D, V an (n+1)-chain of least mass with ∂V=N. For X in C_c^1(R^d;R^d), with T=T_xV and div_VX=tr_TDX,

 |int div_VX d||V||| <= int|X|d||N||. (5.1)

Indeed, if phi_t is the flow of X, then phi_{t#}V plus the homotopy chain between N and phi_{t#}N has boundary N, so M(V)<=M(phi_{t#}V)+|t|int|X|d||N||+o(t); let t->0+ and t->0-. As ||V||<<H^{n+1}, ||V||(G)=0.

(3) *u is subharmonic along V.* For an (n+1)-dimensional linear space T and z not 0, tr_TD^2phi_n(z)=(n+1)|z|^{-n-1}(1-|pi_T(z/|z|)|^2)>=0. As n+1<d, D^2phi_n is in L^1_loc(R^d) and is the distributional Hessian, so D^2u=int D^2phi_n(.-y)dmu(y) as distributions, and the mollifications u_sigma=u*rho_sigma satisfy tr_TD^2u_sigma>=0 everywhere, for all T. Let s>0, let zeta in C^infty(R) be nondecreasing, 0<=zeta<=1, zeta=0 on (-infty,1/8], zeta>=1/8 on [1/4,infty), zeta'>=1 on [1/4,1/2], and h(t):=s zeta((t-c)/s). Use (5.1) with X=h(u_sigma)grad u_sigma (multiplied by a cutoff equal to 1 near spt V u spt N):

 int[h'(u_sigma)|pi_T grad u_sigma|^2+h(u_sigma)tr_TD^2u_sigma]d||V|| <= C int h(u_sigma)d||N|| <= C s M(D)

for small sigma, because u=c on M, |u_sigma-u|<=C sigma, so h(u_sigma)=0 on M. Let sigma->0. Off G, u_sigma->u in C^2 locally, and ||V||(G)=0; Fatou's lemma gives, with A_s:={x not in G: c+s/4<=u(x)<=c+s/2},

 int_{A_s}[|pi_T grad u|^2+(u-c)tr_TD^2u]d||V|| <= C s M(D). (5.2)

(4) *The integrand is bounded below near M'.* Claim: there are theta_2,kappa_1,c_1>0, depending only on d,n,c_0,C_0, such that if y in G, E(y,rho)<=theta_2 for all rho<=rho_0, and |x-y|=dist(x,G) in (0,kappa_1rho_0], then |pi_T grad u(x)|^2+(u(x)-u(y))tr_TD^2u(x)>=c_1 for all (n+1)-dimensional T. (5.3) If not, there are mu_j,y_j,x_j,T_j and rho_{0,j} with E(y_j,rho)<=1/j for rho<=rho_{0,j}, t_j:=|x_j-y_j|<=rho_{0,j}/j. By 1.4 and Theorem 2 the measures (mu_j)_{y_j,t_j} converge (subsequence) to a flat measure c'H^n|_P, 0 in P, c'>=c, and (x_j-y_j)/t_j->z with |z|=1=dist(z,P), so z is orthogonal to P. By 3.4 (the first and second derivatives of the potentials converge locally uniformly off P, being given by absolutely convergent integrals), (u(x_j)-u(y_j))/t_j->c'gamma_n, grad u(x_j)->c'gamma_nz, t_jD^2u(x_j)->c'gamma_n D^2dist(.,P)(z)=c'gamma_n(pi_{P^perp}-z tensor z). If T_j->T, the left side of (5.3) converges to (c'gamma_n)^2(|pi_Tz|^2+tr(pi_Tpi_{P^perp})-|pi_Tz|^2)=(c'gamma_n)^2tr(pi_Tpi_{P^perp})>=(c'gamma_n)^2((n+1)-n). So (5.3) holds with a suitable c_1.

(5) *V has enough area near M'.* Let a_0>0 be a lower bound for the numbers m gamma_n in 4.1(iii), depending only on d,n,c_0,C_0, and theta<min(a_0/4,theta_2). By 4.6 and 4.4 there is rho_1>0 such that for y in M' and rho<=rho_1: 4.1(i)-(iii) hold for all points of G cap B(y,8rho) and all radii <=2rho/kappa_1; B(y,8rho) is contained in Omega, does not meet spt D, and G cap B(y,8rho) is contained in M; with P=P(y,rho), G cap B(y,rho') is for rho'<=2rho a C^1 graph over an open subset of y+P (small slope), which for rho'>=rho contains all y+w, |w|<rho/2. Fix such a rho, put s:=a_0rho/4, U:={(w,t) in P x R: |w|<rho/2, |t|<s}, and Psi(x):=(pi_P(x-y),u(x)-c), a Lipschitz map R^d->P x R with constant C. Choose rho' in (rho,2rho) as in (F5) for V: ∂(V|_{B(y,rho')})=[[M cap B(y,rho')]]+Z, spt Z in the sphere of radius rho'. If |x-y|=rho' and |pi_P(x-y)|<rho/2, then dist(x-y,P)>=(3/4)^{1/2}rho and u(x)-c>=a_0(3/4)^{1/2}rho-theta rho>s. So Psi(spt Z) does not meet U. As u=c on M, Psi_#[[M cap B(y,rho')]]=[[P x {0}]] in U. So Psi_#(V|_{B(y,rho')})=[[E]] with ∂[[E]]=[[P x {0}]] in U, and by (F4) (for the symmetric difference of E and {t>0}) E coincides in U up to a null set with {t>0} or with {t<0}. By 4.1(iii), u-c>=-theta rho>-s in B(y,rho'), so it is {t>0}. Hence by the area formula omega_n(rho/2)^ns/4=|E cap {|w|<rho/2, s/4<t<s/2}|<=C||V||(B(y,2rho) cap A_s), that is

 ||V||(B(y,2rho) cap A_s)>=c_2rho^ns. (5.4)

(6) *End.* Let y_1,...,y_m be a maximal subset of M' with mutual distances >=4rho. The balls B(y_i,2rho) are disjoint. For x in B(y_i,2rho) minus G the nearest point of G is in B(y_i,4rho), where u=c, so (5.3) applies. By (5.4), (5.3), (5.2): m c_2rho^ns<=sum_i||V||(B(y_i,2rho) cap A_s)<=C s M(D). So H^n(M')<=sum_iH^n(G cap B(y_i,4rho))<=C m rho^n<=C M(D). QED

**5.3 Theorem C is VALID.** *Proof.* For n=d-1, G is a hyperplane by Theorem 1. Let n<=d-2 and let Z be a nonempty compact, relatively open subset of G with H^{n-1}(Z cap S)=0. Then mu(Z)>0 and mu(Z cap S)=0, so there is p_0 in Z minus S. Let c:=u(p_0), M:={y in Z minus S: u(y)=c}. By 4.5, M is relatively open in G; it is bounded. If y in closure(M), then y in Z and u(y)=c, so y in M or y in S; so Sigma_M is contained in Z cap S and H^{n-1}(Sigma_M)=0. By Lemma 5.1, [[M]] is a cycle, and Proposition 5.2 with Omega=R^d, D=0 gives H^n(M)=0. But p_0 in M and M is relatively open in G. Contradiction. QED

**5.4 Closed levels.** For real c let M_c:=(G minus S) cap {u=c}; by 4.5 it is relatively open in G, and Sigma_{M_c} is contained in S cap {u=c}. We call c a *closed level* if M_c is not empty and ∂[[M_c]]=0.

**Lemma 5.3.** *Let n>=2. If c is a closed level, p in M_c and r>0, then H^n(M_c cap B(p,r))>=c_3r^n. There are at most N_0=N_0(d,n,c_0,C_0) closed levels.*
*Proof.* Let m(r):=H^n(M_c cap B(p,r))>0. For a.e. r the cycle ∂([[M_c]]|_{B(p,r)}) has mass <=m'(r) and bounds a chain D_r with M(D_r)<=Cm'(r)^{n/(n-1)} (F3). By 5.2 with Omega=B(p,r), m(r)<=Cm'(r)^{n/(n-1)}, i.e. (m^{1/n})'>=c>0 a.e.; as m^{1/n} is nondecreasing, m(r)^{1/n}>=cr. If c_1,...,c_N are different closed levels and p_i in M_{c_i}, then for R larger than all |p_i-p_1|, Nc_3R^n<=sum_iH^n(M_{c_i} cap B(p_i,R))<=H^n(G cap B(p_1,2R))<=CR^n. QED

## 6. Theorem B

**6.1 Reduction.** *Theorem B is equivalent to: every reflectionless mu with mu(B(x,r))=r^n for all x in G, r>0 is flat.*
"=>" is clear. "<=": suppose Theorem B is false. After multiplication by constants there are reflectionless non-flat mu_j with constants 1 and 1+1/j. Let eps:=eps(d,n,1,2) from Theorem 2. For x_j in G_j we have liminf_{R->infty}E_{mu_j}(x_j,R)>=eps, so there is R_j with E_{mu_j}(x_j,R_j)>=eps/2. A subsequence of (mu_j)_{x_j,R_j} converges to nu (1.4). For x in supp nu, nu(B(x,r))>=r^n and nu(B(x,r))<=liminf(1+1/j)(r+o(1))^n=r^n. By (1.1), E_nu(0,2)>=2^{-(n+2)/2}eps/2>0, so nu is not flat. QED

**6.2 The uniform case.** *Let mu be reflectionless and mu(B(x,r))=r^n for all x in G, r>0. Then mu is flat.* (All pairs 1<=n<d.)

*Step 1 (a smooth piece).* By Kirchheim-Preiss (Math. Scand. 90 (2002), Theorem 1.4), the support G of the uniformly distributed measure mu is an analytic variety, and there are an integer m, a constant c' in (0,infty) and an open set O such that G cap O is an m-dimensional analytic submanifold, mu(R^d minus O)=0 and mu=c'H^m|_G. Here m=n by 1.1 (0<H^n(G cap B(x,r))<infty for x in G), and c'=omega_n^{-1}, since H^n(G cap B(x,r))/(omega_nr^n)->1 for x in G cap O. So there are a point x_0 in G and a ball B_0 centred at x_0 such that M:=G cap B_0 is a connected n-dimensional analytic submanifold and mu=omega_n^{-1}H^n on M. (If one only wants to use that G is an analytic variety, this follows from the stratification of analytic sets.) For x in M let T_x be the tangent space, N_x:=T_x^perp, and H(x) in N_x the mean curvature vector (trace of the second fundamental form), so that for g in C^2(R^d)

 Delta_M(g|_M)(x)=tr_{T_x}D^2g(x)+H(x).grad g(x). (6.1)

*Step 2 (Gaussian averages).* For s>0 let g_s(x):=int e^{-s|x-y|^2}dmu(y), a smooth function on R^d. On G it is constant, equal to I(s)=int_0^infty e^{-st^2}d(t^n)=Gamma(n/2+1)s^{-n/2}; and int|x-y|^2e^{-s|x-y|^2}dmu(y)=-I'(s)=nI(s)/(2s) for x in G. Consequently grad g_s(x) in N_x for x in M, and by (6.1) with Delta_M(g_s|_M)=0, D^2e^{-s|z|^2}=(4s^2z tensor z-2s Id)e^{-s|z|^2},

 H(x).grad g_s(x)=int(2sn-4s^2|pi_{T_x}(x-y)|^2)e^{-s|x-y|^2}dmu(y)=[2snI(s)-4s^2.nI(s)/(2s)]+4s^2int|pi_{N_x}(x-y)|^2e^{-s|x-y|^2}dmu(y),

that is **H(x).grad g_s(x)=4s^2 int|pi_{N_x}(x-y)|^2e^{-s|x-y|^2}dmu(y)>=0** for all x in M, s>0.

*Step 3 (truncated Riesz transform).* For 0<sigma<1 let K_sigma(z):=c_nint_sigma^{1/sigma}z e^{-s|z|^2}s^{(n+1)/2}ds/s, c_n:=1/Gamma((n+1)/2). Then K_sigma->K pointwise on R^d minus 0, |K_sigma|<=|K|, |grad K_sigma(z)|<=C|z|^{-n-1}. Let R_sigma(x):=int K_sigma(x-y)dmu(y) (absolutely convergent). Since int(x-y)e^{-s|x-y|^2}dmu(y)=-grad g_s(x)/(2s), we have R_sigma(x)=-(c_n/2)int_sigma^{1/sigma}grad g_s(x)s^{(n-1)/2}ds/s. So for x in M: R_sigma(x) in N_x, and

 H(x).R_sigma(x)=-D_sigma(x), D_sigma(x):=2c_nint_sigma^{1/sigma}s^{(n+3)/2}int|pi_{N_x}(x-y)|^2e^{-s|x-y|^2}dmu(y)ds/s>=0, (6.2)

and D_sigma(x) increases when sigma decreases.

*Step 4 (use of the reflectionless condition).* Claim: R_sigma(x)-R_sigma(x_0)->0 as sigma->0 for all x in M_0:=G cap (1/2)B_0 (B_0 small enough, M_0 connected). First, for a Lipschitz f with compact support, int f dmu=0, W=B(0,N) containing supp f in its interior,

 int f R_sigma dmu=(1/2)int_Wint_W K_sigma(x-y)(f(x)-f(y))dmudmu+int_{W^c}int K_sigma(x-y)f(x)dmu(x)dmu(y)

(antisymmetry of K_sigma, absolute convergence). By dominated convergence (in the second term K_sigma(x-y) may be replaced by K_sigma(x-y)-K_sigma(-y)=O(|x||y|^{-n-1})) the limit is -<R(f mu),1>=0. Second, R_sigma(x)-R_sigma(x_0) converges uniformly for x in M_0: the part of y outside B_0 converges by dominated convergence (|K_sigma(x-y)-K_sigma(x_0-y)|<=C|x-x_0||y-x_0|^{-n-1}); for the part y in M, |int_M(x-y)e^{-s|x-y|^2}dmu(y)|<=Cs^{-(n+2)/2} for s>=1, x in M_0, since M is a C^2 manifold with smooth density (the first moment of a C^2 graph over its tangent plane at scale rho is O(rho^{n+2})), and int_1^infty s^{-(n+2)/2}s^{(n+1)/2}ds/s<infty. So the limit L is continuous on M_0, and int fL dmu=0 for all Lipschitz f supported in M_0 with int f dmu=0; so L is constant, L=L(x_0)=0.

*Step 5 (end).* Let N:=intersection of N_x over x in M_0; it is the intersection of finitely many N_{x_1},...,N_{x_m}, and dist(a,N)<=C sum_i dist(a,N_{x_i}) for a in R^d. By Step 4 and R_sigma(x_i) in N_{x_i}, dist(R_sigma(x_0),N_{x_i})->0, so R_sigma(x_0)=a_sigma+o(1) with a_sigma in N. If v in N, then y->v.y has zero gradient along M_0, it is constant on M_0, and (6.1) gives v.H(x_0)=0. So D_sigma(x_0)=-H(x_0).R_sigma(x_0)=-H(x_0).o(1)->0 as sigma->0. As D_sigma(x_0)>=0 increases when sigma decreases, D_sigma(x_0)=0 for all sigma, that is pi_{N_{x_0}}(x_0-y)=0 for mu-a.e. y: G is contained in the n-plane L:=x_0+T_{x_0}. On L, mu(B(x,r))=r^n for x in G gives dmu/dH^n=omega_n^{-1} on G, so mu=omega_n^{-1}H^n|_G, and then mu(B(x_0,r))=r^n shows that G is dense in L; so mu=omega_n^{-1}H^n|_L. QED

**Theorem B is VALID**, for all pairs 1<=n<d, by 6.1 and 6.2.

## 7. Theorem D

Let (n,d) be good. If n=d-1, then mu is flat by Theorem 1, S is empty, and nothing is to be proved. So let 2<=n<=d-2.

**7.0 The black box.** From Theorems 2 and 2' of `riesz-square-function/constructor_A.md` (with s=n): let nu be a finite measure with nu(B(y,r))<=Lambda r^n, whose support does not contain x. Then Q_x(nu):=intint B_x(y,z)dnu(y)dnu(z) converges absolutely and, as (n,d) is good,

 Q_x(nu)=sum_{l,m} int_R b_l(tau)|int|y-x|^{-n-i tau}Y_{lm}((y-x)/|y-x|)dnu(y)|^2dtau >= 0, (7.1)

where the b_l are continuous, b_l>0 on R minus 0, and b_1(0)>0. (Theorem 2' with delta<dist(x,supp nu).)

**7.1 The kernel k.** Let x=0, p=|y|, q=|z|, r=|y-z| and k(y,z):=p^{-n-1}(r^{1-n}-q^{1-n})+(n-1)K(y).K(y-z). Then B_0(y,z)=k(y,z)+k(z,y), k is homogeneous of degree -2n, and

 |k|<=C p^{1-n}q^{-n-1} if q>=2p; |k|<=C p^{-n-1}q^{1-n} if q<=p/2; |k|<=C p^{-n}r^{-n} if p/2<q<2p. (7.2)

(For q>=2p, r^{1-n}-q^{1-n}=(n-1)y.K(z)+O(p^2q^{-n-1}) and K(y-z)=-K(z)+O(pq^{-n-1}), so the leading terms cancel.) The same bounds hold, uniformly in delta>0, for

 k_delta(y,z):=(1-n)p^{-n-1}[phi_delta(y-z)-phi_delta(z)-y.K_delta(y-z)], phi_delta(z):=phi_n((|z|^2+delta^2)^{1/2}), K_delta:=grad phi_delta,

and k_delta->k as delta->0. Also |k_delta(y,z)+k_delta(z,y)|<=C p^{-n-1}r^{1-n} for p/2<q<2p, since |K(y)-K(z)|<=Cp^{-n-1}r.

Functions of log|y|: for omega(y)=omega~(log|y|), |omega~(t)-omega~(t')|<=lambda|t-t'|, (7.2) and 1.1 give

 int|omega(z)-omega(y)||k(y,z)|dmu(z)<=C lambda|y|^{-n}, int(omega(z)-omega(y))^2|k(y,z)|dmu(z)<=C lambda^2|y|^{-n}, (7.3)

(near z=y use |omega(z)-omega(y)|<=C lambda r/p; the annuli |z|~2^i|y| contribute C lambda|i|2^{-|i|}|y|^{-n}, resp. C lambda^2i^2 2^{-|i|}|y|^{-n}), and if omega~ is constant on (log|y|-D,log|y|+D), D>=1, the first integral is <=C lambda e^{-D/2}|y|^{-n}. If omega~' has compact support, then Z_0(omega):=intint(omega(z)-omega(y))k(y,z)dmu(z)dmu(y) converges absolutely. For x in R^d, Q_x, k^x, Z_x denote the same objects with the origin moved to x.

**7.2 Lemma (identity).** *Let mu be reflectionless, x in R^d, chi(y)=chi~(log|y-x|), chi~ Lipschitz with compact support, values in [0,1]. Then*

 Q_x(chi mu)=2(n-1)int chi(y)^2|x-y|^{-n-1}(u(x)-u(y))dmu(y)+Z_x(chi^2)-intint(chi(z)-chi(y))^2k^x(y,z)dmudmu. (7.4)

*Proof.* Let x=0. By symmetry and dominated convergence Q_0(chi mu)=lim_{delta->0}2intint chi(y)chi(z)k_delta(y,z)dmudmu. For delta>0 write chi(y)chi(z)=chi(y)^2+chi(y)(chi(z)-chi(y)); the second part converges, as delta->0, to 2intint chi(y)(chi(z)-chi(y))k=intint(chi(z)^2-chi(y)^2)k-intint(chi(z)-chi(y))^2k. For the first part let

 U_delta(y):=int[phi_delta(y-z)-phi_delta(z)+1_{|z|>=1}y.K(z)]dmu(z), grad U_delta(y)=int[K_delta(y-z)+1_{|z|>=1}K(z)]dmu(z)

(absolutely convergent). Then int k_delta(y,z)dmu(z)=(1-n)|y|^{-n-1}[U_delta(y)-y.grad U_delta(y)]. As delta->0, U_delta->U-U(0) locally uniformly. For a Lipschitz field X with compact support, antisymmetry of K_delta shows that int X.grad U_delta dmu is the left side of the formula that defines A, with K(x-z) replaced by K_delta(x-z); so by dominated convergence it tends to A.int X dmu. With X(y)=chi(y)^2|y|^{-n-1}y we obtain 2intint chi(y)^2k_delta dmudmu -> 2(1-n)int chi^2|y|^{-n-1}(U(y)-U(0)-A.y)dmu=2(n-1)int chi^2|y|^{-n-1}(u(0)-u(y))dmu. QED

For real a<=b-2 let chi_{a,b} be given by the trapezoid chi~=1 on [a+1,b-1], chi~=0 off [a,b], linear in between. By (7.3) the last two terms in (7.4) are bounded by C (only the parts log|y-x| near a and b contribute). So

 |Q_x(chi_{a,b}mu)-2(n-1)int chi_{a,b}^2|x-y|^{-n-1}(u(x)-u(y))dmu(y)|<=C. (7.5)

**7.3 Moments.** For g in the Schwartz space of R, l>=0, m, put

 F_{g,l,m}(x,t;mu):=int g(t-log|y-x|)|y-x|^{-n}Y_{lm}((y-x)/|y-x|)dmu(y).

The integral converges absolutely, uniformly (the annuli |y-x|~2^i have mass <=C2^{in} and g decays fast), so F is continuous in (x,t,mu) (weak convergence of n-AD-regular measures with fixed constants), and F(x,t;mu_{x_0,R})=F(x_0+Rx,t+log R;mu). We only use g with hat g in C_c^infty(R minus 0) if l is not 1, and hat g in C_c^infty(R) if l=1; let Fam be a countable set of such triples (g,l,m) such that for every (l,m) the functions hat g are dense in C_c^infty(R minus 0), resp. C_c^infty(R) (uniform convergence of all derivatives, supports in a fixed compact set). If F_{g,l,m}(x,.;nu)=0 for all triples in Fam, then this holds for all admissible g.

**Lemma 7.1.** *If nu is n-AD-regular and F_{g,l,m}(x,.;nu)=0 for all triples in Fam, then nu is conical about x: nu(x+rho E)=rho^nnu(x+E).*
*Proof.* Let x=0 and let lambda_{lm} be the signed measure on R, int f dlambda_{lm}=int f(log|y|)|y|^{-n}Y_{lm}(y/|y|)dnu(y). Its variation on intervals of length 1 is bounded, and g*lambda_{lm}=0. So the Fourier transform of lambda_{lm} is supported in {0}, lambda_{lm} is a polynomial times dt, hence a constant times dt. As the functions f(t)Y_{lm}(theta) span a dense subspace of C_c(R x S^{d-1}), the measure |y|^{-n}dnu is invariant under t->t+const in the coordinates (t,theta)=(log|y|,y/|y|). QED

**Lemma 7.2.** *For (g,l,m) in Fam there is C_g such that for all x: int_a^b|F_{g,l,m}(x,t;mu)|^2dt<=C_g(Q_x(chi_{a,b}mu)+1). If chi_L(y)=eta(log|y-x|/L) with eta in C_c^infty(-1,1), 0<=eta<=1, eta=1 on [-1/2,1/2], then int_{-L/4}^{L/4}|F_{g,l,m}(x,t;mu)|^2dt<=C_g(Q_x(chi_Lmu)+1/L) for L>=1.*
*Proof.* |hat g|^2<=C_gb_l. With lambda_{lm} as above (for mu and x), Plancherel and (7.1), int_R|g*(chi~lambda_{lm})|^2dt<=C_gint b_l|hat{chi~lambda_{lm}}|^2dtau<=C_gQ_x(chi mu). And |g*lambda_{lm}(t)-g*(chi~lambda_{lm})(t)|<=C_{g,N}(1+dist(t,{chi~ not 1}))^{-N}. QED

**Lemma 7.3.** *If nu is n-AD-regular and conical about every point of a dense subset of supp nu, then nu is flat.*
*Proof.* The set of points about which nu is conical is closed, so it contains supp nu. For x,x' in supp nu the composition of the dilation about x with factor rho and the dilation about x' with factor 1/rho is the translation by (1/rho-1)(x-x'). So nu is invariant under translations by all real multiples of x-x'. Hence supp nu=x+V with V=span(supp nu-supp nu), and nu is translation invariant on x+V, a multiple of the Hausdorff measure; dim V=n by AD-regularity. QED

**7.4 Theorem D(c), first part: mu(S)=0.** Let x_0 in G, R>0. There is R' in [R,2R] with int_{B(x_0,R')}(1+log(R'/(R'-|x-x_0|)))dmu(x)<=CR^n (average over R'). Let B:=B(x_0,R'), b:=log R', a<b-2. In int_Bint chi_{a,b}^2|x-y|^{-n-1}(u(x)-u(y))dmu(y)dmu(x) (chi_{a,b} a function of |x-y|) the part y in B vanishes by antisymmetry, and the part y not in B is at most C int_Bint_{y not in B,|x-y|<=R'}|x-y|^{-n}dmu(y)dmu(x)<=CR^n, as |u(x)-u(y)|<=C|x-y|. By (7.5), int_BQ_x(chi_{a,b}mu)dmu(x)<=CR^n, and by Lemma 7.2 with a->-infty

 int_{B(x_0,R)}int_{-infty}^{log R}|F_{g,l,m}(x,t;mu)|^2dtdmu(x)<=C_gR^n for (g,l,m) in Fam. (7.6)

Let H_rho(x):=int_{-infty}^{log rho}|F_{g,l,m}(x,t;mu)|^2dt. By (7.6), H_rho in L^1_loc(mu) and H_rho->0 mu-a.e. as rho->0. By Lebesgue's differentiation theorem (mu is doubling), for mu-a.e. x_0, limsup_{R->0}R^{-n}int_{B(x_0,MR)}H_{MR}dmu<=CM^nH_{1/j}(x_0) for all integers M,j and all triples in Fam, so this limsup is 0. Let x_0 be such a point and nu=lim mu_{x_0,R_j}, R_j->0. By scaling and continuity of F, int_{B(0,M)}int_{-infty}^{log M}|F(x,t;nu)|^2dtdnu(x)<=liminf_jR_j^{-n}int_{B(x_0,2MR_j)}H_{2MR_j}dmu=0 for all M. So F(x,t;nu)=0 for all x in supp nu, t in R and all triples. By Lemmas 7.1 and 7.3, nu is flat. So all tangent measures of mu at x_0 are flat, and by (1.1) E(x_0,R)->0, i.e. x_0 is regular. Hence **mu(S)=0**, also H^n(S)=0, and G minus S is dense in G. QED

**7.5 Lemma.** *If mu is reflectionless, x in R^d, 0<a<b, then |int_{a<=|y-x|<b}K(x-y)dmu(y)|<=C.* (All pairs.)
*Proof.* As n<d, every ball B(x,rho) contains a point at distance >=c rho from G. Choose such points p in B(x,a/2), p' in B(x,b/2) (for the radii a/2, b/2). By 3.2, |F(p)-F(p')|<=C. In F(p)-F(p')=int[K(p-y)-K(p'-y)]dmu(y) the following parts are bounded by C: K(p-y) over |y-x|<a; K(p'-y) over |y-x|<b; K(p-y)-K(x-y) over a<=|y-x|<b (it is <=Ca|x-y|^{-n-1}); K(p-y)-K(p'-y) over |y-x|>=b (it is <=Cb|x-y|^{-n-1}). What remains is the integral in question. QED

**7.6 Theorem D(a).** *Lemma 7.4. Let nu be reflectionless and conical about 0, with potential u_nu=u_nu(0) on supp nu. If omega~ is Lipschitz and omega~' has compact support, then Z_0(omega)=0 (computed with nu).*

*Proof.* Write nu=rho^{n-1}drho dsigma(theta) with a finite measure sigma on S^{d-1}. By 7.5, log(b/a)|int theta dsigma|<=C for all a<b, so int theta dsigma(theta)=0. (7.7)
*Step 1.* In polar coordinates y=e^t theta, z=e^tw, homogeneity of k and Fubini (absolute convergence by (7.2)) give

 Z_0(omega)=(omega~(infty)-omega~(-infty))kappa, kappa:=int int log|w| k(theta,w)dnu(w)dsigma(theta),

because int_R(omega~(t+a)-omega~(t))dt=a(omega~(infty)-omega~(-infty)). We show kappa=0. For 0<e<1/2 let kappa_e:=int int((|w|^e-1)/e)k(theta,w)dnu(w)dsigma(theta); by dominated convergence kappa_e->kappa as e->0.
*Step 2.* Fix f in C_c^infty((0,infty)), f>=0, not 0, c_f:=int f(rho)rho^{e-1}drho>0. By homogeneity D:=intint f(|y|)(|z|^e-|y|^e)k(y,z)dnu(z)dnu(y)=e c_f kappa_e, and D=lim_{delta->0}D_delta, where k is replaced by k_delta. Put

 G_delta(y):=int|z|^e[phi_delta(y-z)-phi_delta(z)+y.K_delta(z)]dnu(z), H_delta(y):=int[phi_delta(y-z)-phi_delta(z)+1_{|z|>=1}y.K_delta(z)]dnu(z).

These are C^1 functions (absolute convergence, since e<1), and by the definition of k_delta

 D_delta=(1-n)int f(|y|)|y|^{-n-1}[G_delta-y.grad G_delta-|y|^e(H_delta-y.grad H_delta)]dnu(y).

As delta->0, G_delta->G and H_delta->H locally uniformly, where G,H are given by the same formulas with phi_n,K. G is homogeneous of degree 1+e. H=U_nu-U_nu(0) is homogeneous of degree 1, because of (7.7). Integration by parts along the rays: int f|y|^{-n-1}y.grad G_delta dnu=-int int(f(rho)/rho)'G_delta(rho theta)drho dsigma(theta) -> -int int(f/rho)'rho^{1+e}G(theta)drho dsigma=(1+e)c_fint G dsigma, while int f|y|^{-n-1}G_delta dnu->c_fint G dsigma. The same computation for H (degree 1) gives 0. So D=(1-n)(1-(1+e))c_fint G dsigma=(n-1)e c_fint G dsigma, that is kappa_e=(n-1)int G dsigma.
*Step 3.* Let e->0. By (7.7), int_{|z|<1}|z|^ey.K(z)dnu(z)=0, so G->H uniformly on S^{d-1} by dominated convergence. Hence kappa=(n-1)int(U_nu(theta)-U_nu(0))dsigma(theta)=(n-1)int(u_nu(theta)-u_nu(0))dsigma+(n-1)A_nu.int theta dsigma=0. QED

*Proof of (a).* Let mu be conical about 0. If 0 is regular, then E(0,r), which does not depend on r, is 0, and mu is flat by Theorem 2. In general G minus S is invariant under dilations, since mu_{0,r}=mu. If x in G minus S, x not 0, then the ray {rho x: rho>0} is contained in G minus S, where u is locally constant (4.5); so u(rho x)=u(x), and rho->0 gives u(x)=u(0). By 7.4, G minus S is dense, so **u=u(0) on G**.
Let x in G minus S. We show that mu is conical about x. Take chi_L as in Lemma 7.2, omega:=chi_L^2, omega~(t)=eta(t/L)^2. In (7.4) the first term is 0, and the last one is O(1/L) by (7.3). Let zeta_i(y):=zeta~_i(log|y-x|), zeta~_i(t):=min(1,max(0,t-i)) for integers i. The piecewise linear interpolation of omega~ at the integers is sum_i(omega~(i+1)-omega~(i))zeta~_i; its difference to omega~ has Lipschitz constant <=CL^{-2} and support in [-L-1,L+1], so by (7.3)

 Z_x(chi_L^2)=sum_{|i|<=L+1}(omega~(i+1)-omega~(i))Z_x(zeta_i)+O(1/L), |omega~(i+1)-omega~(i)|<=C/L.

By homogeneity, Z_x(zeta_i) is the number Z_0(zeta_0) of the measure mu_{x,e^i}, and nu->Z_0(zeta_0) is continuous for weak convergence of n-AD-regular measures with fixed constants (uniformly integrable singularities, uniformly small tails by (7.2)). As i->-infty, all limits of mu_{x,e^i} are flat, since x is regular; as i->+infty, mu_{x,e^i}(E)=mu(e^{-i}x+E) converges to mu. For flat measures (potential m gamma_n dist(.,P)) and for mu (u=u(0) on G) Lemma 7.4 gives Z_0(zeta_0)=0. So Z_x(zeta_i)->0 as |i|->infty, and Z_x(chi_L^2)->0 as L->infty. So Q_x(chi_Lmu)->0, and by Lemma 7.2 F_{g,l,m}(x,.;mu)=0 for all triples in Fam; by Lemma 7.1 mu is conical about x. This holds for all x in the dense set G minus S, so mu is flat by Lemma 7.3. QED

**7.7 Theorem D(b).** Let u(y)>=l(y)=l_0+b.y on G. Fix x in G, h_0:=u(x)-l(x)>=0. Then u(x)-u(y)<=h_0+b.(x-y) for y in G, so by (7.5), for 0<=a<=b'-2,

 Q_x(chi_{a,b'}mu)<=2(n-1)[h_0int_{|x-y|>=1}|x-y|^{-n-1}dmu(y)+b.int chi_{a,b'}^2K(x-y)dmu(y)]+C<=C(h_0+|b|+1);

the second integral is an average over s in (0,1) of the integrals over the annuli {chi^2>s}, which are bounded by 7.5. By Lemma 7.2, int_0^infty|F_{g,l,m}(x,t;mu)|^2dt<infty for all triples in Fam. Let R_j->infty, mu_{x,R_j}->nu. Then for T>0, int_{-T}^T|F(0,t;nu)|^2dt=lim_jint_{log R_j-T}^{log R_j+T}|F(x,t;mu)|^2dt=0. So nu is conical about 0 (Lemma 7.1); it is n-AD-regular and reflectionless, so it is flat by (a). By (1.1) E(x,R_j/2)->0, and mu is flat by Theorem 2. QED

**7.8 Theorem D(c), second part.** Let y in G and u(z)>=u(y)+b.(z-y)-C'|z-y|^{1+g} for z in G, |z-y|<=rho_0. As in 7.7, for all a<log rho_0-2, Q_y(chi_{a,log rho_0}mu)<=2(n-1)[C|b|+C'int_{|z-y|<=rho_0}|z-y|^{g-n}dmu(z)]+C, which is bounded independently of a. So int_{-infty}^{log rho_0}|F(y,t;mu)|^2dt<infty for all triples, all tangent measures of mu at y are conical, hence flat by (a), and E(y,r)->0 by (1.1). QED

**7.9 Theorem D(e).** Let T:=[[G minus S]] and ∂T=0. For real t the set (G minus S) cap {u<t} is relatively open in G; let T_t be its chain. Near a point q of S with u(q)<t (u(q)>t) we have T_t=T (T_t=0), so ∂T_t=0 off the closed set S cap {u=t}. As H^n(S)=0 (7.4), Eilenberg's inequality [Federer 2.10.25] gives H^{n-1}(S cap {u=t})=0 for a.e. t, so ∂T_t=0 for a.e. t by Lemma 5.1 (with Sigma=S cap {u=t}). Let c be a value of u on G minus S, and t_k increasing to c, t_k' decreasing to c, all of them from this set of full measure. The cycles T_{t_k'}+T_{t_k} are the chains of the sets (G minus S) cap {t_k<=u<t_k'}, which decrease to M_c. So they converge to [[M_c]] in mass on every ball, and ∂[[M_c]]=0. So every value of u on G minus S is a closed level, and by Lemma 5.3 u takes at most N_0 values on G minus S. As G minus S is dense in G (7.4) and u is continuous, u takes finitely many values on G. So u is bounded below on G by a constant, and mu is flat by (b). QED

**7.10 Theorem D(d).** *First condition.* Let H^{n-1}(S cap {u=c})=0 for all c. By 5.4 and Lemma 5.1 ∂[[M_c]]=0 for all c, so again every value of u on G minus S is a closed level, and mu is flat as in 7.9.

*Second condition.* Let H^{n-1}(S cap B) be finite for every ball B. By 5.4 and Lemma 5.1, ||∂[[M_c]]||<=C H^{n-1}|_{S cap {u=c}} for every c. There are at most countably many c with M_c nonempty, these sets M_c are a partition of G minus S, and T=sum_c[[M_c]], ∂T=sum_c ∂[[M_c]] converge locally in mass. If ∂T=0, then mu is flat by (e). Suppose that ∂T is not 0. By (F2), ∂T=[[R]] with a countably (n-1)-rectifiable set R contained in S, 0<H^{n-1}(R), and H^{n-1}-a.e. point of R lies in {u=c} for one of these countably many c. So there is c such that R_c:=R cap {u=c} has positive measure. For H^{n-1}-a.e. y in R_c: the upper density of H^{n-1}|_S at y is finite, R minus R_c has density 0 at y, and there is an (n-1)-dimensional C^1 submanifold N_1 through y such that the symmetric difference of R and N_1 has density 0 at y. Fix such a y and put W:=T_yN_1 (a linear space). Let r_j->0 be such that mu_j:=mu_{y,r_j} converges to nu, and let T_j be the image of T under z->(z-y)/r_j, i.e. T_j=[[G_j minus S_j]].

(i) ∂T_j->[[W]] (locally in the flat norm), and u_nu=0 on W, where u_nu(0)=0: every w in W is a limit of points (y_j-y)/r_j with y_j in R_c, where u(y_j)=c=u(y), and 3.4(c) applies.
(ii) By (F1), (F5), a subsequence of T_j converges locally in the flat norm to a chain T' with locally finite mass, ∂T'=[[W]], and T' is supported in G_nu. Let q in G_nu minus S_nu. For a suitable radius rho, and j large, E_{mu_j}(q_j,rho)<delta_1 for points q_j in G_j, q_j->q (1.1); by 4.1 and 4.4 the sets G_j and G_nu are near q graphs of functions with small Lipschitz constants over the same ball of an n-plane, and these functions converge uniformly. So T'=[[G_nu minus S_nu]] near q. As H^n(S_nu)=0 by 7.4 for nu, and T' is rectifiable with support in G_nu, T'=T_nu:=[[G_nu minus S_nu]].
(iii) So ∂T_nu=[[W]], and u_nu=0 on W. Let t<0. The chain of (G_nu minus S_nu) cap {u_nu<t} has no boundary off S_nu cap {u_nu=t}: near a point with u_nu<t it equals T_nu, and this point is not in W. As in 7.9 it is a cycle for a.e. t<0. In the same way the chain of (G_nu minus S_nu) cap {u_nu>t} is a cycle for a.e. t>0. As in 7.9 all values c' not 0 of u_nu on G_nu minus S_nu are closed levels. So by Lemma 5.3 (for nu) u_nu has at most N_0+1 values on the dense subset G_nu minus S_nu of G_nu, it is bounded below on G_nu, and nu is flat by (b). By (1.1), E_mu(y,r_j/2)->0, so E_mu(y,r)<delta_1 for some r, and y is regular by 4.2. But y in R is a point of S. This contradiction shows ∂T=0. QED

*Smooth supports.* If G is a C^1 submanifold of dimension n, then for x in G all tangent measures at x are supported in T_xG, so they have E=0 and are flat by Theorem 2. So E(x,r)->0, S is empty, and mu is flat by the first condition. QED

**Theorem D is VALID** (all parts), given the quoted Theorems 2 and 2' of `riesz-square-function/constructor_A.md`.

**7.11 Remark (stronger forms of (b) and (c)).** Let (n,d) be good, n<=d-2. (b') *If for one b in R^d, u(y)>=b.y-o(|y|) as |y|->infty, y in G, then mu is flat.* (c') *If y_0 in G and for one b in R^d, u(z)>=u(y_0)+b.(z-y_0)-o(|z-y_0|) as z->y_0, z in G, then y_0 is regular.* Proof of (c'): let w(r)->0 be the modulus in the hypothesis. As in 7.8, Q_{y_0}(chi_{a,b_0}mu)<=C(1+|b|)+C int_a^{b_0}w(e^t)dt=o(|a|) as a->-infty, so int_a^{b_0}|F(y_0,t;mu)|^2dt=o(|a|) for every triple in Fam. Hence for every T, every finite set of triples and every e>0 there are arbitrarily small t with int_{t-T}^{t+T}sum|F(y_0,.;mu)|^2<e. A diagonal sequence t_j->-infty gives a tangent measure lim mu_{y_0,exp(t_j)} which is conical (Lemma 7.1), so flat by (a). So E(y_0,r)<delta_1 for some r, and y_0 is regular by 4.2. (b') is proved in the same way with t_j->infty and Theorem 2. In other words: if mu is not flat, then for every b there are e>0 and points y_j in G, |y_j|->infty, with u(y_j)<b.y_j-e|y_j|; and at a singular point y_0, for every b there are e>0 and points z_j->y_0 in G with u(z_j)<u(y_0)+b.(z_j-y_0)-e|z_j-y_0|.

**7.12 Remark.** Proposition 5.2 and Lemma 5.3 hold for all pairs n<=d-2 (n>=2 in 5.3), good or not. The positivity is used only for mu(S)=0, (a), (b), (c); (d) and (e) follow from mu(S)=0 and (b).

## 8. Checks

`code_blind_A2/good_pairs.py`: the digamma condition for all integer pairs d<=40; no pair with d<=11 and no pair with min(n,d-n)<=3 fails; the first pair that is not good is (6,12). `check_uniform_cone.py`: the identity of 6.2, Step 2, on the Kowalski-Preiss cone x_4^2=x_1^2+x_2^2+x_3^2 (n=3, d=4), which is uniformly distributed and not flat: both sides agree to 10 digits for s=0.3,...,30 and are positive; so this cone is not reflectionless, in agreement with Theorem B. `check_kappa.py`: the formula kappa=(n-1)int(U-U(0))dsigma in the proof of Lemma 7.4 for n=2: value 0 for a plane, and 2 pi=gamma_2 per point of the unit circle for the pair of orthogonal planes in R^4 (where u is not constant on G). `check_identity_flat.py`: for a flat measure (n=2, x on the plane, u=0) the identity (7.4) and the quoted sum of squares (7.1) must define the same multiplier in the logarithmic variable; both agree to 5 digits at tau=0.3, 1, 2.5, 6 for d=3,4,5 (this tests the signs and the normalisation in Section 7 and the black box). `positivity.py` (not used in the proofs): sign of Im k_l for l<=6, d<=30; for the pairs with d<=17 that are not good only the radial multiplier l=0 changes sign on the grid.

## 9. Literature (searched after the proofs were written, from 03:52 Pacific time)

Searches on arXiv for "reflectionless" with "Riesz", "measures", "rectifiability", for "uniformly distributed measures" and for flat chains, and reading of the papers below. No text from an older copy of this repository was met.

* The question whether every n-AD-regular reflectionless measure is flat is Question 1.2(b) of Jaye-Nazarov, *Reflectionless measures for Calderón-Zygmund operators II* (arXiv:1507.08329), and Question 4.10 of Tolsa's survey for ICM 2026 (arXiv:2607.16457), which states that only n=1 is known (Jaye-Nazarov, arXiv:1307.1156). I found none of Theorems B, C, D, nor the claims on the potential and on regular points, in the literature.
* Chen-Liu-Liu, *Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs* (arXiv:2609.32179, 26 September 2026) prove flatness if the energy of the component of x-y orthogonal to an n-plane P, intint|pi_{P^perp}(x-y)|^2|x-y|^{-n-1}dmudmu, is finite, for Lipschitz graphs with finite H^{1/2}-energy, and if mu is flat outside a compact set. These theorems do not contain the claims above and are not contained in them. The test with the coordinates orthogonal to a plane (used here in localized form in 4.3) goes back to Section 10 of arXiv:1507.08329.
* Kirchheim-Preiss, *Uniformly distributed measures in Euclidean spaces* (Math. Scand. 90 (2002), 152-160): checked in the source; Theorem 1.4 contains everything that is used in 6.2, Step 1 (definition there with closed balls, which makes no difference for mu(B(x,r))=r^n). That the Gaussian averages g_s are constant on G is the starting point of that paper (Corollary 1.2, Theorem 1.3).
* Flat chains mod 2: Fleming (Trans. AMS 121 (1966), 160-186), Federer 4.2.26; rectifiability of chains of finite mass with coefficients in a finite group is quoted and proved again in White, *Rectifiability of flat chains* (Ann. of Math. 150 (1999), arXiv:math/9907209), whose Section 1 lists the facts on mass, restriction and push-forward used here. I did not have access to Fleming's paper; (F1)-(F6) are the standard facts permitted by the statement.

## 10. Corrections to the statements

None are necessary. Small additions: G is even C^{1,alpha} near a regular point (4.4); (b) and (c) hold with an error o(|x|) instead of an exact affine minorant, resp. O(|x-y|^{1+g}) (7.11); for d-n>=2 the bound for the number of closed levels of u (Lemma 5.3) holds for all pairs.
