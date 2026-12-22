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

**4.2 Consequences.** Let E(x,r)<delta_1. (a) Every y in G cap B(x,r/4) is regular (by (i)). So the set of regular points is relatively open in G, and the singular set S is closed. (b) By (ii) with theta small, G satisfies near x the hypothesis of Reifenberg's topological disk theorem (Reifenberg, Acta Math. 104 (1960)): there are r_2<=r (depending on the point) and, for the plane P of (y,rho)=(x,r_2), a homeomorphism tau of the closed ball D of P (radius 3r_2, centre 0) onto a subset of G with |tau(p)-(x+p)|<=C theta r_2 and G cap B(x,2r_2) subset tau(D). In particular G is a topological n-manifold near x. **(c) The C^1 property is not proved here**: (ii) gives planes P=P(y,rho) which vary slowly, but no rate, so the direction of the planes might still rotate without limit.

**4.3 Proposition.** *u is constant on G near a regular point x.*
*Proof.* By 4.1 (iii) and (ii), for y,y' in G near x with |y-y'|=rho small, |u(y')-u(y)|<=c gamma_n dist(y'-y,P)+theta rho<=C theta rho. So there is a nondecreasing function omega with omega(0+)=0 and

 |u(y)-u(y')|<=omega(|y-y'|)|y-y'| for y,y' in G cap B(x,r_3). (4.1)

(1) *u is constant along every rectifiable arc gamma in G cap B(x,r_3)*: in the arclength parametrisation, |u(gamma(s))-u(gamma(s'))|<=omega(|s-s'|)|s-s'|, so the derivative of u(gamma) is 0.
(2) *Claim: there is a constant K_0=K_0(d,n,c_0,C_0) such that for every kappa in (0,1/2), for y,y' in G cap B(x,r_4(kappa)) with |y-y'|=rho there is a rectifiable arc in G from a point a to a point b with |a-y|+|b-y'|<=K_0 kappa rho.* For n=1 this is clear, G is locally an arc with finite H^1 measure. Let n>=2. Let tau, D, P be as in 4.2(b) at the point y and scale rho (with theta<<kappa), and let g(p):=pi_P(tau(p)-y), pi_P the orthogonal projection onto P; so |g(p)-p|<=C theta rho on D, D of radius >=4rho. Let p_0=g-image of y' (|p_0|<=2rho); let l be the segment from 0 to p_0. For w in the (n-1)-dimensional ball W_kappa={w in P: w perp p_0, |w|<=kappa rho} let l_w:=l+w. Eilenberg's inequality [Federer, 2.10.25] for the map v->pi_{p_0^perp cap P}(v-y) gives

 int_{W_kappa} H^1(G cap B(y,3rho) cap {v: pi_P(v-y) in l_w+R p_0}) dw <= C H^n(G cap B(y,3rho)) <= C rho^n,

so there is w in W_kappa with H^1(G cap B(y,3rho) cap pi_P^{-1}(y+l_w))<=C kappa^{1-n}rho<infty. Let a_w,b_w be the endpoints of l_w. *The compact set g^{-1}(l_w) has a component that meets g^{-1}(a_w) and g^{-1}(b_w)*: otherwise, since components of compact sets are intersections of relatively clopen sets, g^{-1}(l_w)=M_1 u M_2 with disjoint compact sets, g^{-1}(a_w) subset M_1, g^{-1}(b_w) subset M_2. Choose an open O with M_1 subset O, closure of O disjoint from M_2 and from the boundary of D. Then g(partial O) does not meet l_w, so the Brouwer degree deg(g,O,.) is constant on l_w; it is 0 at b_w (no preimage in O) and at a_w equals deg(g,int D,a_w)=1, because all preimages of a_w are in O and g is close to the identity. Contradiction. So there is a continuum M in D with g(M)=l_w, and tau(M) subset G is a continuum in pi_P^{-1}(y+l_w) with finite H^1 measure, which contains points a,b with pi_P(a-y)=a_w, pi_P(b-y)=b_w. Continua of finite H^1 measure are arcwise connected by rectifiable arcs [Falconer 1985, Lemma 3.12]. By 4.1(ii), |a-y|<=kappa rho+C theta rho, |b-y'|<=C(kappa+theta)rho.
(3) Let M(rho):=sup{|u(y)-u(y')|: y,y' in G cap B(x,r_5), |y-y'|<=rho} (r_5 small, and allow the domain to shrink a little in each step). By (1),(2), |u(y)-u(y')|<=|u(y)-u(a)|+|u(b)-u(y')|, so M(rho)<=2M(K_0 kappa rho) for rho small. Choose kappa with K_0kappa<=1/4. Then M(rho)<=2^kM(4^{-k}rho)<=2^kC4^{-k}rho->0. So u is constant on G cap B(x,r_6). QED

(The proof gives more: u is constant on every connected component of the set of regular points, and 4.1(iii) shows that near a regular point y of G, u-u(y) is comparable to dist(.,G) off a thin neighbourhood of G.)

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

**6.2 The uniform case.** Not yet reconstructed.

## 7. Theorem D

Not yet reconstructed.
