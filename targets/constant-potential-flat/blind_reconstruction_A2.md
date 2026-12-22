Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): AD-regular reflectionless measures in higher codimension

Version 1 (22 December 2026, about 02:30 Pacific time). Work in progress; Sections 6 and 7 are incomplete.

## 0. Verdict table (version 1)

| Claim | Verdict |
|---|---|
| Potential: existence of the Lipschitz function u, uniqueness, A well defined | **VALID**, complete proof (Section 3) |
| Regular points: E(x,r)<eps_1 for one r implies x regular, G a C^1 manifold near x, u constant on G near x | **PARTLY RECONSTRUCTED**: proved (Section 4): x and all points of G near x are regular, with uniform rates that depend only on d,n,c_0,C_0; G is a topological n-manifold near x; u is constant on G near x. **Not reconstructed**: the C^1 property |
| Theorem A | **VALID**, complete proof (Section 2), immediate from Theorem 1 |
| Theorem B | reduced to the case mu(B(x,r))=r^n (x in G, r>0) (Section 6); the uniform case is not yet reconstructed |
| Theorem C | **VALID**, complete proof (Section 5); it does not need the C^1 property |
| Theorem D | not yet reconstructed (Section 7) |

## 1. Conventions and preliminaries

mu is always n-AD-regular with constants c_0,C_0; G=supp mu; C,c>0 are constants that depend only on d,n,c_0,C_0. "Limits" of measures are weak limits (convergence against functions in C_c(R^d)). For x in R^d, r>0 let mu_{x,r}(A):=r^{-n}mu(x+rA).

**1.1 (Size estimates).** mu(B(x,r))<=2^nC_0r^n for all x,r; for beta<n, int_{B(x,r)}|x-y|^{-beta}dmu(y)<=C r^{n-beta}; for beta>n, int_{|x-y|>=r}|x-y|^{-beta}dmu(y)<=C r^{n-beta} (dyadic annuli). By a Vitali covering argument, H^n(G cap B(x,r))<=C r^n (lower bound c_0r^n), so G has Lebesgue measure 0, and H^{n+1}(G)=0.

**1.2 (The pairing does not depend on the truncation).** Let f be Lipschitz with compact support and int f dmu=0. For a bounded Borel set W with dist(supp f,W^c)>0 put

 I_W(f):=(1/2)int_W int_W K(x-y)(f(y)-f(x))dmu(x)dmu(y) + int_{W^c} int K(x-y)f(y)dmu(y) dmu(x).

Both integrals converge absolutely: the first integrand is bounded by Lip(f)|x-y|^{1-n}; in the second, for |x| large, int K(x-y)f(y)dmu(y)=int(K(x-y)-K(x))f(y)dmu(y)=O(|x|^{-n-1}). If W subset W', then I_{W'}-I_W consists of pairs with at least one point in W'\W, where f=0; pairs with both points in W'\W give 0, the two kinds of mixed pairs give together int_{W'\W}int K(x-y)f(y)dmu(y)dmu(x), which cancels the change of the second term. So I_W does not depend on W; for W=B(0,N) it equals <R(f mu),1> (since int f dmu=0, the term K(x) in the definition does not contribute for fixed x). In particular the definition of "reflectionless" does not depend on the choice of the origin, and:

**1.3 (Invariance).** If mu is reflectionless, so is mu_{x,r}, with the same constants c_0,C_0, and E_{mu_{x,r}}(0,rho)=E_mu(x,r rho).

**1.4 (Compactness).** Let mu_j be n-AD-regular with constants c_0,C_0 and reflectionless, 0 in supp mu_j. Then a subsequence converges to a measure mu, which is n-AD-regular with the same constants and reflectionless; supp mu_j converges to supp mu locally in the Hausdorff distance; and for r,t>0

 E_mu(0,r) <= (1+t)^{(n+2)/2} liminf E_{mu_j}(0,(1+t)r), limsup E_{mu_j}(0,r) <= (1+t)^{(n+2)/2} E_mu(0,(1+t)r). (1.1)

*Proof.* Weak compactness gives a limit mu along a subsequence. If x in supp mu, then dist(x,supp mu_j)->0 (otherwise mu(B(x,s))<=liminf mu_j(B(x,s))=0 for a subsequence and small s); if x_j in supp mu_j, x_j->x, then mu(closed B(x,s))>=limsup mu_j(closed B(x,s))>=limsup mu_j(B(x_j,s-|x-x_j|))>=c_0s^n, so x in supp mu. This gives the Hausdorff convergence, the lower bound mu(B(x,r))>=c_0r^n, and the upper bound follows from mu(B(x,r))<=liminf mu_j(B(x,r))<=liminf mu_j(B(x_j,r+|x-x_j|)). Reflectionless: let f be a test function for mu, h Lipschitz with compact support and int h dmu=1, f_j:=f-(int f dmu_j/int h dmu_j)h. Then f_j->f uniformly, with bounded Lipschitz constants, and I_{B(0,N)}(f_j)=0 for mu_j. Choose N with mu({|x|=N})=0. The first integral converges because its integrand is continuous off the diagonal and bounded by C|x-y|^{1-n}, whose integral over {|x-y|<s}, x,y in B(0,N), is O(s) uniformly in j; in the second, the kernel K(x-y)-K(x) is continuous on {|x|>=N} times supp f and O(|x|^{-n-1}), with uniformly small tails. So <R(f mu),1>=0.
(1.1): let chi in C_c(B(0,(1+t)r)), 1_{B(0,r)}<=chi<=1. Minimal planes for mu_j on B(0,(1+t)r) can be chosen in a compact set of planes (planes at distance >=C r from 0 are not competitive with planes through 0, since mu_j(B(0,r))>=c_0r^n). For a subsequence they converge to a plane P, int chi dist(.,P_j)^2dmu_j->int chi dist(.,P)^2dmu by uniform convergence of the integrands, which gives the first inequality; for the second use a minimal plane of mu. QED

## 2. Theorem A

**Theorem A is VALID.** *Proof.* Let G be contained in an affine (n+1)-plane P. By 1.2 we may translate and assume 0 in P, so P is a linear space, isometric to R^{n+1}. For x,y in G, x-y in P and K(x-y) in P. For x in G the ball B(x,r) meets P in the ball of P, and mu lives on P, so mu is an n-AD-regular measure on P with the same constants. Let g be a Lipschitz function on P with compact support and int g dmu=0. Extend it to a compactly supported Lipschitz function f on R^d (f(x)=g(pi_Px)chi(|x-pi_Px|)). The numbers in I_W(f) only involve values of f on G, so <R(f mu),1>, computed in R^d, is the vector of P computed in P with the kernel K(x)=x/|x|^{n+1}, which is the (d'-1)-Riesz kernel of R^{d'}, d'=n+1>=2. So mu is reflectionless in R^{d'}, and Theorem 1 gives mu=cH^n|_L with an affine n-plane L of P. QED

(For n=d-1 the statement is Theorem 1. For n<=d-2 the converse direction is of course false: flat measures lie in (n+1)-planes.)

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
(c) If mu_j->mu as in 1.4 and u_j,u are the potentials normalised by 0 at 0, then u_j->u locally uniformly. Proof: for x not in G choose p in G and W=B(p,R), R>=4(|x-p|+1), with mu(partial W)=0; formula (3.1) holds with W and a bump phi of radius 1 at p (same proof). All three terms converge (the integrands are continuous for large j because dist(x,supp mu_j)>=dist(x,G)/2, the double integral has an integrable singularity as in 1.4, the tails are uniformly small). So grad u_j->grad u pointwise off G. The u_j are uniformly Lipschitz; every subsequence has a subsequence converging locally uniformly to a Lipschitz function with gradient grad u off G, vanishing at 0, that is to u. QED

## 4. Regular points

Let eps:=eps(d,n,c_0,C_0) be the number of Theorem 2.

**4.1 Proposition.** There are delta_1>0 and, for every theta in (0,1), a number s=s(theta) in (0,1/8), depending only on d,n,c_0,C_0 (and theta), such that the following holds. Let mu be reflectionless (with constants c_0,C_0), x in G, E(x,r)<delta_1. Then for all y in G cap B(x,r/4) and 0<rho<=s r there are an n-dimensional linear space P and c in [c,C] such that

 (i) E(y,rho)<=theta; (ii) G cap B(y,8rho) is contained in {y+z: dist(z,P)<=theta rho}, and every point of (y+P) cap B(y,4rho) has distance <=theta rho from G;
 (iii) |u(y+z)-u(y)-c gamma_n dist(z,P)|<=theta rho for |z|<=8rho.

*Proof.* Fix eta_0 with 2^{(n+2)/2}eta_0<eps/2. Step 1: there is delta_1 such that E(x,r)<delta_1 implies E(y,rho)<eta_0 for all y in G cap B(x,r/2), 0<rho<=r/2. Suppose not. By 1.3 there are mu_j with 0 in G_j, E_j(0,1)->0 (note E(y,r/2)<=2^{(n+2)/2}E(x,r)) and rho_j<=1 with E_j(0,rho_j)>=eta_0. Let sigma_j be the supremum of such rho_j; then E_j(0,rho)<eta_0 for sigma_j<rho<=1, and there is tau_j in [sigma_j/2,sigma_j] with E_j(0,tau_j)>=eta_0. As E(0,tau)<=(1/tau)^{(n+2)/2}E(0,1), sigma_j->0. A subsequence of (mu_j)_{0,tau_j} converges to a reflectionless nu (1.4) with E_nu(0,R)<=2^{(n+2)/2}eta_0<eps for R>=3 (by (1.1) with t=1), so nu is flat by Theorem 2, hence E_nu(0,.)=0; but E_nu(0,2)>=2^{-(n+2)/2}limsup E_j(0,tau_j)>0. Contradiction.
Step 2: suppose the proposition fails for this delta_1 and some theta. Then there are mu_j, x_j, r_j, y_j in G_j cap B(x_j,r_j/4), rho_j with rho_j/r_j->0, for which (i), (ii) or (iii) fails for every P,c. The measures (mu_j)_{y_j,rho_j} have E(0,R)<eta_0 for 1<=R<=r_j/(4rho_j)->infty (Step 1), so a subsequence converges to a flat measure c H^n|_P (Theorem 2), 0 in P, with c in [c,C] by AD-regularity. By (1.1), the Hausdorff convergence of the supports, and 3.4(b),(c), (i)-(iii) hold for this P, c and large j. Contradiction. QED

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
*Proof.* Let y,y' in G near x, |y-y'|=rho<=s(theta)r. By 4.1(iii) and (ii) for (y,rho), |u(y')-u(y)|<=c gamma_n dist(y'-y,P)+theta rho<=C theta rho. So |u(y')-u(y)|=o(|y-y'|) uniformly, and u has derivative 0 along C^1 curves in the C^1 graph of 4.4. QED

**So the claim on regular points is VALID** (with C^{1,alpha'} instead of C^1).

**4.6 Compact sets of regular points.** If M' is a compact subset of G minus S and theta>0, then there is rho_0>0 such that 4.1(i)-(iii) hold for all y in M' and all rho<=rho_0: every point y of M' has a ball B(y,r_y) with E(y,4r_y)<delta_1, and finitely many balls B(y,r_y/4) cover M'.

## 5. Theorem C

**Theorem C is VALID.** For n=d-1, Theorem 1 says that G is a hyperplane, which has no nonempty compact relatively open subset. Let n<=d-2 (then d>=3). Suppose that Z is a nonempty compact subset of G, relatively open in G, with H^{n-1}(Z cap S)=0.

**5.1 Stationary varifolds and u.** Let A be compact and let V be an (n+1)-rectifiable varifold with multiplicity one in R^d minus A, with compact support in R^d, locally finite mass, stationary in R^d minus A: int div_VX d||V||=0 for X in C_c^1(R^d minus A;R^d), div_VX=tr_{T_xV}DX. Then ||V||(B(x,r))<=C(V,B)r^{n+1} for x in a ball B with closure in R^d minus A, r small (monotonicity formula).

**Lemma 5.1.** *For 0<=psi in C_c^infty(R^d minus A): int nabla_V psi.(F-A) d||V|| <= 0 (nabla_V = tangential gradient).* Here F-A=grad u is defined ||V||-a.e., since ||V||(G)=0 (||V||<<H^{n+1}, 1.1).
*Proof.* For y in R^d and s>0 let phi^s(z):=phi_n(z) for |z|>=s and phi^s(z):=a_s+|z|^2/(2s^{n+1}) for |z|<s, with a_s chosen so that phi^s is C^{1,1}. For an (n+1)-dimensional linear space T and |z|>s, tr_T D^2phi_n(z)=|z|^{-n-1}[(n+1)-(n+1)|pi_T(z/|z|)|^2]>=0; for |z|<s, tr_T D^2phi^s=(n+1)s^{-n-1}>0. After a mollification, the first variation of X=psi grad phi^s(.-y) gives int nabla_V psi.grad phi^s(x-y)d||V||(x)=-int psi tr_{T_xV}D^2phi^s(x-y)d||V||<=0. Let s->0: |grad phi^s(x-y)|<=|x-y|^{-n} is ||V||-integrable on supp psi, uniformly, by the mass bound, so int nabla_V psi.K(x-y)d||V||(x)<=0 for every y. Also int nabla_V psi.b d||V||=0 for constant vectors b (test X=psi b). Integrate over y in B(0,N) with respect to mu (Fubini, int_{supp psi}|x-y|^{-n}d||V|| is bounded), add the constant vector int_{1<=|y|<N}K dmu - A, and let N->infty; the tails int_{|y|>=N}[K(x-y)+K(y)]dmu(y) tend to 0 uniformly on supp psi. QED

**Lemma 5.2 (maximum principle).** *If u<=m on A, then u<=m on supp||V||.* Proof. Let e>0, let h in C^infty(R) be nondecreasing with h=0 on (-infty,m+e/2], h>0 on (m+e,infty). Let u_s:=u*rho_s (mollification); for small s, h(u_s)=0 near A. Multiply h(u_s) by a cutoff equal to 1 near supp V. By Lemma 5.1, int h'(u_s) pi_V(grad u_s).pi_V(F-A)d||V||<=0. As s->0, grad u_s->F-A ||V||-a.e. (at points off G) and boundedly, so int h'(u)|pi_V(F-A)|^2d||V||<=0, i.e. h'(u)pi_V(F-A)=0 ||V||-a.e. Now test the stationarity with X=h(u_s)x: int [(n+1)h(u_s)+h'(u_s)pi_V(grad u_s).x]d||V||=0; in the limit int h(u)d||V||=0. So h(u)=0 on supp||V||, i.e. u<=m+e. QED

**Lemma 5.3 (no thin slabs).** *Let V be stationary in the open ball B(q,t), P an n-dimensional linear space, p a point, and |pi_{P^perp}(x-p)|<=theta t for x in supp||V|| cap B(q,t), with theta<(n+1)^{-1/2}. Then q is not in supp||V||.* Proof. Put w(x):=|pi_{P^perp}(x-p)|^2-|x-q|^2/(n+1), a polynomial. For every (n+1)-dimensional T, tr_T D^2w=2tr(pi_Tpi_{P^perp})-2>=2((n+1)-n)-2=0. Choose theta t (n+1)^{1/2}<s<t. On supp||V|| with s<=|x-q|<t, w<=theta^2t^2-s^2/(n+1)=:-m_0<0, while w(q)>=0. Let h be smooth, nondecreasing, h=0 on (-infty,-m_0/2], h>0 on (-m_0/2,infty), and let zeta in C_c^infty(B(q,t)) be 1 on B(q,s). On supp||V|| the function zeta h(w) equals h(w). Testing with X=zeta h(w)grad w gives int h'(w)|nabla_Vw|^2+h(w)tr_TD^2w d||V||=0, so h'(w)nabla_Vw=0 a.e. Testing with X=zeta h(w)(x-q) gives int (n+1)h(w)d||V||=0. So h(w)=0 on supp||V||; as h(w(q))>0, q is not in supp||V||. QED

**5.2 The cycle.** By 4.2(a), Z minus S is relatively open in G and a topological n-manifold; it is dense in Z, because H^n(Z cap S)=0 and mu(B(x,r))>=c_0r^n. By 4.3 u is locally constant on Z minus S. Choose p_0 in Z minus S, c:=u(p_0), M:={x in Z minus S: u(x)=c}, A:=closure of M. Then M is open in G, A is compact, A subset {u=c}, and A minus M is contained in Z cap S, so H^{n-1}(A minus M)=0 and the covering dimension of A minus M is at most n-2 (Szpilrajn). For Cech homology with coefficients in Z_2, H_n(A)->H_n(A,A minus M) is an isomorphism (the long exact sequence and H_n(A minus M)=H_{n-1}(A minus M)=0), and H_n(A,A minus M) is the Borel-Moore homology of the n-manifold M, which contains the fundamental class. Let [A] in H_n(A) be the corresponding class: for every p in M its image in H_n(A,A minus {p})=Z_2 is the generator.

**5.3 The minimal surface.** Let E be the class of compact sets E containing A such that [A]->0 in H_n(E;Z_2). It is non-empty with finite (n+1)-measure: the cone over A with any vertex is contractible, and H^{n+1}(cone)<=C diam(A)H^n(A)<infty. By Reifenberg's theorem (Acta Math. 104 (1960); Almgren, Ann. of Math. 87 (1968)) there is E in the class with minimal H^{n+1}(E minus A), and we may take E=A u supp(H^{n+1}|_{E minus A}); E minus A is (n+1)-rectifiable and, by minimality with respect to Lipschitz deformations, the associated varifold V (multiplicity one) is stationary in R^d minus A.

**5.4 Conclusion.** By Lemma 5.2, u<=c on supp||V||. By 4.1 applied near p_0 (a regular point; E(p_0,r)<delta_1 for some r), with theta small, there is r_1>0 such that all points p of G cap B(p_0,2r_1) lie in M, and for t<=r_1 there is P with

 u(p+z)>=c+c_1dist(z,P)-theta t for |z|<=2t, c_1=c_1(d,n,c_0,C_0)>0. (5.1)

Suppose q in supp||V|| minus A, |q-p_0|<r_1/2. As G cap B(p_0,2r_1) subset M subset A, t:=dist(q,G)>0; let p in G, |p-q|=t. For q' in supp||V|| cap B(q,t) subset B(p,2t): u(q')<=c, so by (5.1) dist(q'-p,P)<=(theta/c_1)t. B(q,t) does not meet A, so V is stationary there. If theta/c_1<(n+1)^{-1/2}, Lemma 5.3 gives q not in supp||V||, a contradiction. So E cap B(p_0,r_1/2)=A cap B(p_0,r_1/2)=M cap B(p_0,r_1/2). By excision, H_n(E,E minus {p_0})=H_n(A,A minus {p_0}), so the image of [A] in H_n(E,E minus {p_0}) is not 0; but it factors through H_n(E), where [A] is 0. Contradiction. QED

(Lemma 5.2 also shows in general: a compact stationary (n+1)-varifold whose boundary lies in {u<=m} lies in {u<=m}.)

## 6. Theorem B

**6.1 Reduction.** *Theorem B is equivalent to: every reflectionless mu with mu(B(x,r))=r^n for all x in G, r>0 is flat.*
"=>" is clear. "<=": suppose Theorem B is false. After multiplication by constants there are reflectionless non-flat mu_j with constants 1 and 1+1/j. Let eps:=eps(d,n,1,2) from Theorem 2. For x_j in G_j we have liminf_{R->infty}E_{mu_j}(x_j,R)>=eps, so there is R_j with E_{mu_j}(x_j,R_j)>=eps/2. A subsequence of (mu_j)_{x_j,R_j} converges to nu (1.4). For x in supp nu, nu(B(x,r))>=r^n and nu(B(x,r))<=liminf(1+1/j)(r+o(1))^n=r^n. By (1.1), E_nu(0,2)>=2^{-(n+2)/2}eps/2>0, so nu is not flat. QED

**6.2 The uniform case.** *Let mu be reflectionless and mu(B(x,r))=r^n for all x in G, r>0. Then mu is flat.* (All pairs 1<=n<d.)

*Step 1 (a smooth piece).* By Kirchheim-Preiss, G is a real analytic variety. By 1.1, 0<H^n(G cap B(x,r))<infty for x in G. By the structure theorem for real analytic sets (Lojasiewicz stratification, see Krantz-Parks, A Primer of Real Analytic Functions, Section 6.3), G is locally a finite disjoint union of analytic submanifolds (strata), and the frontier of each stratum lies in the union of strata of lower dimension. The largest dimension of a stratum near a given point of G is n, since 0<H^n<infty. A point of an n-dimensional stratum is not in the closure of another stratum of dimension <=n. So there are a point x_0 in G and a ball B_0 centred at x_0 such that M:=G cap B_0 is a connected n-dimensional analytic submanifold. As H^n(M cap B(x,r))/(omega_nr^n)->1 for x in M, differentiation of measures gives mu=omega_n^{-1}H^n on M. For x in M let T_x be the tangent space, N_x:=T_x^perp, and H(x) in N_x the mean curvature vector (trace of the second fundamental form), so that for g in C^2(R^d)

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

Not yet reconstructed.
