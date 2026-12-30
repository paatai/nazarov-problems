Curated by Paata Ivanisvili

# Blind reconstruction of the statements n045_EK (Theorem 2, Theorem K*, Corollary K1, Lemma (pairs))

Input read: EX/blind_inputs/n045_EK_blind_statements.md (md5 8d52fe8d05abfdd0861dec0cd6f269ce) and EX/blind_inputs/n050_EL_blind_statements.md, nothing else on this subject.
Started: Wed Dec 30 09:49:59 AM PST 2026 (Pacific time). Level: 1 (no level 2 information was requested or used).

## Verdict table

| statement | verdict | level | where |
|---|---|---|---|
| Theorem K* | PROVED (reduction to Theorem 2) | 1 | Section 2 |
| Theorem 2 (Liouville) | PROVED | 1 | Section 3 |
| Corollary K1 | PROVED | 1 | Section 4 |
| Lemma (pairs) | PROVED (literally trivial; a version with content is proved) | 1 | Section 5, Lemma 3.6 |

Black boxes used: Theorem N, its uniform form for elements of Z, Theorem K(a), improvement of heights. The Proposition on measures on planes is not used.

## 1. Conventions, black boxes, compactness

p(y)=(1+|y|)^{-s-1}; B(x,r) open balls; c, C constants depending on s, d (and on what is indicated). For a measure lambda with int p dlambda<oo and x in R^d, t>0 with m_t(x)>0 put lambda^{x,t}=lambda(x+t.)/m_t(x). For a state S=(lambda,sigma): convergence S_j->S means int f p dlambda_j + int f dsigma_j -> int f p dlambda+int f dsigma for all f continuous on the ball compactification of R^d. So if S_j=(lambda_j,sigma_j)->(lambda,0), then int g dlambda_j->int g dlambda for all continuous g with |g|<=C p for which g/p has radial limits at infinity uniformly in the direction, and int_{|y|>R}p dlambda_j is small uniformly in j if R is large.

*Black boxes.* (N) Theorem N. (NZ) sup over (lambda,sigma) in Z of ∬_{|x|<R,|x-y|<r}|x-y|^{1-s}dlambda dlambda tends to 0 for r->0, for every R. (Ka) Theorem K(a). (P) the Proposition on measures on planes. (H) improvement of heights.

*The field identity.* For nu with int p dnu<oo and finite energies on balls let <R nu,psi>_R=(1/2)∬_{B_R^2}K(x-y).(psi(x)-psi(y))dnu dnu+int psi(x).int_{|y|>R}(K(x-y)-K(-y))dnu(y)dnu(x), supp psi in B_{R/2} (vector fields psi). If nu≠0 is reflectionless there is, for every R with nu(B_{R/2})>0, exactly one vector b with <R nu,psi>_R=b.int psi dnu for all Lipschitz psi with compact support in B_{R/2} (a linear functional vanishing on {int psi dnu=0}).

**Lemma 1.1 (limits).** Let S_j=(nu_j,0)->(lambda,0), nu_j nice, reflectionless, normalized (int p dnu_j=1), and lambda(B_{R/2})>0. Then lambda has finite energies on balls, <R nu_j,psi>_R -> <R lambda,psi>_R for psi Lipschitz with compact support in B_{R/2} (R with lambda(boundary of B_R)=0), and b_j->b with <R lambda,psi>_R=b.int psi dlambda. The same holds if S_j=(lambda_j,0) in Z.
*Proof.* By (NZ) pairs with |x-y|<r contribute at most Lip(psi) o(1), uniformly in j, for r->0; the integrand is bounded and continuous on |x-y|>=r, up to the boundary of B_R, which has lambda-measure 0; int_{|y|>R}(K(x-y)-K(-y))dnu_j(y) converges uniformly for x in supp psi, because |K(x-y)-K(-y)|<=C_R p(y) there and there is no mass at infinity in the limit (the part |y|>R' is small uniformly in j). Finite energy of lambda: lower semicontinuity. With psi=phi e, int phi dlambda=1, one gets b_j.e->b.e. An element (lambda_j,0) of Z is a limit of states of nice reflectionless measures, so a diagonal argument gives the last claim. QED

## 2. Theorem K* from Theorem 2

### 2.1 Points of the support do not leave the plane

**Lemma 2.1.** For F, G_0, eta>0 there is eps=eps(F,G_0,eta,s,d)>0 such that: let nu have finite energies on balls, nu(B_{1/2})<=eps, let n be a unit vector and G a continuous field on B_{3/8} with |G|<=G_0, G.n>=F and

    (1/2)∬_{B_{1/2}^2}K(x-y).(X(x)-X(y))dnu dnu = -int G.X dnu   for all Lipschitz X with compact support in B_{3/8}.   (2.1)

Then nu(B_{1/4})<=eta nu(B_{1/2}).
*Proof.* Let zeta_0 be the exponent called z_0 in Theorem N. Restrict nu to B_{1/2}; then all pairs have |x-y|<=1 and Theorem N applies with Omega=B_{3/8}. Let M=nu(B_{1/2})<=eps<=1 and E(rho)=∬_{B_rho^2}|x-y|^{1-s}dnu dnu<oo. C may depend on G_0. Let 1/4<=rho<rho'<=3/8, delta=rho'-rho, phi=1 on B_rho, phi=0 off B_{rho+delta/2}, |grad phi|<=2/delta. In N_0 the pairs with both points in B_{rho'} contribute <=C delta^{-2}E(rho'); in the other pairs one point is in B_{rho+delta/2} and the other one off B_{rho'}, |x-y|>=delta/2, they contribute <=C delta^{-s-1}M^2. So N_0<=C delta^{-s-1}(M+E(rho')), and Theorem N gives for 0<r<=1

    E(rho)<=int phi^2U_r dnu+r^{1-s}M^2<=C r^{zeta_0}delta^{-s-1}(M+E(rho'))+r^{1-s}M^2.               (2.2)

With r=(c delta^{s+1})^{1/zeta_0}, c small: E(rho)<=E(rho')/2+C M delta^{-q}, q=(s^2-1)/zeta_0. The usual iteration over radii rho_i=rho+(1-theta^i)(rho'-rho), theta^{-q}<2 (E is bounded) gives E(rho)<=C M(rho'-rho)^{-q}; so E(11/32)<=C M. Insert this in (2.2) with rho=5/16, rho'=11/32: E(5/16)<=C(r^{zeta_0}+eps r^{1-s})M for all r in (0,1], so E(5/16)<=o(1)M for eps->0 (depending on G_0, s, d only). Now X=phi n in (2.1), phi=1 on B_{1/4}, phi=0 off B_{9/32}, |grad phi|<=32: F nu(B_{1/4})<=int phi G.n dnu<=(1/2)∬|x-y|^{-s}|phi(x)-phi(y)|dnu dnu<=C E(5/16)+C M^2<=o(1)M (pairs with one point in B_{9/32} and the other off B_{5/16} have |x-y|>=1/32). QED

**Lemma 2.2 (no force on light points).** Let nu_j have finite energies on balls, x in R^d, h>0, eps_j:=nu_j(B(x,h/2))->0, and let E_j be continuous fields on B(x,h/4) with |E_j|<=G_1, E_j.n>=2F>0 (n a fixed unit vector) and

    (1/2)∬_{B(x,h/2)^2}K(y-y').(psi(y)-psi(y'))dnu_j dnu_j = -int E_j.psi dnu_j                 (2.3)

for all Lipschitz psi with compact support in B(x,h/4). Then nu_j(B(x,h/8))=0 for all large j.
*Proof.* *Claim:* for j>=j_0, all z in supp nu_j∩B(x,h/8), all i>=0: nu_j(B(z,2^{-i}h/8))<=2^{-i(d+2)}eps_j.   (2.4)
i=0 is clear. Let (2.4) hold for 0,...,i, put r=2^{-i}h/4, nu~=r^{-s}nu_j(z+r.). Use (2.3) for psi=X((.-z)/r), X supported in B_{3/8}; K is homogeneous of degree -s, so (2.1) holds for nu~ with
    G(u)=E_j(z+ru)+int_{B(x,h/2)\B(z,r/2)}K(z+ru-y)dnu_j(y).
For |u|<=3/8, |y-z|>=r/2 we have |z+ru-y|>=|y-z|/4, so by (2.4) the last integral is <=C h^{-s}eps_j(1+sum_{l<i}2^{-l(d+2-s)})<=C h^{-s}eps_j. Also nu~(B_{1/2})=r^{-s}nu_j(B(z,2^{-i}h/8))<=C h^{-s}2^{is-i(d+2)}eps_j<=C h^{-s}eps_j. So for j>=j_0 (independent of z, i) we have G.n>=F, |G|<=G_1+1, and nu~(B_{1/2}) is as small as we want; Lemma 2.1 with eta=2^{-d-2} gives nu_j(B(z,r/4))<=2^{-d-2}nu_j(B(z,r/2)), i.e. (2.4) for i+1.
By (2.4) nu_j(B(z,rho))<=C_j rho^{d+2} for z in supp nu_j∩B(x,h/8), rho<=h/8. This set is covered by <=C rho^{-d} such balls, so nu_j(B(x,h/8))<=C_j rho^2, rho->0. QED

**Lemma 2.3 (no stray points).** Let nu_j be nice and reflectionless, int p dnu_j=1, (nu_j,0)->(lambda,0), supp lambda in an affine k-plane W, x_j in supp nu_j, x_j->x. Then x is in W.
*Proof.* Suppose h=dist(x,W)>0. After a translation (nu_j^{w,1} with w in W) W is a linear subspace. Let n be the unit vector normal to W with x.n=h. Take R>2|x|+2h+2 with lambda(B_{R/2})>0, lambda(boundary of B_R)=0, and b_j->b from Lemma 1.1. Then b.n=0: test with phi n, int phi dlambda=1, and use K(y'-y).n=K(-y).n=0 for y, y' in W. Since lambda(B(x,h))=0, nu_j(B(x,h/2))->0. The field identity of nu_j gives (2.3) with
    E_j(z)=int_{B_R\B(x,h/2)}K(z-y)dnu_j(y)+int_{|y|>R}(K(z-y)-K(-y))dnu_j(y)-b_j,
and E_j(z).n -> int K(z-y).n dlambda(y)=(z.n)int|z-y|^{-s-1}dlambda(y) uniformly on B(x,h/4); the limit is >=4F>0 there for some F, because z.n>=3h/4 and lambda≠0. Also |E_j|<=G_1. By Lemma 2.2 nu_j(B(x,h/8))=0 for large j, which contradicts x_j in supp nu_j, x_j->x. QED

### 2.2 Proof of Theorem K* from Theorem 2

*Preparations.* (1) F_k is invariant under rotations T and (T,S)->fl_k(TS) is continuous on the compact space O(d) x states, with zeros only for S in F_k. So, making omega_1 smaller, Theorem 2 holds with any linear k-plane V in place of R^k.
(2) For a state S=(lambda,sigma) let Q(S)=int(1+|y|/2)^{-s-1}dlambda+2^{s+1}sigma(sphere). Q is continuous, Q=2^k on F_k, and Q((nu^{x,t},0))=m_{2t}(x)/m_t(x). Let e_0=(s+1-k)/2>0 and choose omega_2>0 such that fl_k(S)<=omega_2 implies Q(S)<=2^{k+e_0}.
(3) S->S^{x,t} is continuous in (S,x,t) at states S=(lambda,0), lambda≠0, and (c_kH^k|_V)^{x,t}=c_kH^k|_V for x in V.
Since the claim for some omega implies it for all larger ones, let omega<=min(omega_1,omega_2,d_1), and suppose it is false for omega. After scaling and translation there are nice reflectionless nu_j, int p dnu_j=1, with 0 in supp nu_j, fl_k((nu_j,0))->0, and x_j in supp nu_j∩B(0,1/2), 0<t_j<=1/2 with fl_k(nu_j^{x_j,t_j})>=omega. Along a subsequence (nu_j,0)->(c_kH^k|_V,0).

*Step 1.* For fixed tau in (0,1/2]: sup{fl_k(nu_j^{x,t}): x in supp nu_j∩B(0,3/4), tau<=t<=1/2}->0. Otherwise there are such x'_j->x, t'_j->t with fl_k>=c>0; x is in V by Lemma 2.3, so nu_j^{x'_j,t'_j}->c_kH^k|_V by (3), a contradiction. Hence there are tau_j->0, tau_j>0, such that fl_k(nu_j^{x,t})<omega for x in supp nu_j∩B(0,3/4), tau_j<=t<=1/2.

*Step 2 (selection).* Call (x,t) *bad* if x in supp nu_j∩B(0,3/4), 0<t<=1/2, fl_k(nu_j^{x,t})>=omega; then t<tau_j. Let A_j=tau_j^{-1/2}/16. Start with the bad pair (x^0,t^0)=(x_j,t_j); if there is a bad pair (x',t') with |x'-x^i|<=A_jt^i, t'>=2t^i, let it be (x^{i+1},t^{i+1}). The procedure stops because 2^it^0<=t^i<tau_j. Moreover |x^i-x^0|<=2A_jtau_j<=1/8 for large j. The last pair (z_j,s_j) is bad, |z_j|<5/8, s_j<tau_j, and

    fl_k(nu_j^{x,t})<omega for all x in supp nu_j with |x-z_j|<=A_js_j and all 2s_j<=t<=1/2.          (2.5)

*Step 3 (the limit).* Let (nu_j^{z_j,s_j},0)->S'=(lambda',sigma') in Z along a subsequence. Then fl_k(S')>=omega.
 (a) *sigma'=0.* By (2.5) and (2), m_{2t}(z_j)<=2^{k+e_0}m_t(z_j) for 2s_j<=t<=1/2, and always m_{2t}<=2^{s+1}m_t. So m_{2^is_j}(z_j)<=C2^{i(k+e_0)}m_{s_j}(z_j) for 2^is_j<=1. Since nu_j(B(z_j,rho))<=2^{s+1}m_rho(z_j) and int_{|y-z_j|>1/4}|y-z_j|^{-s-1}dnu_j<=C m_1(z_j), we get for R>=4
   int_{|y|>R}p dnu_j^{z_j,s_j}<=C sum_{2^i>=R/4}2^{-i(s+1)}2^{i(k+e_0)}+C s_j^{s+1}s_j^{-(k+e_0)}<=C(R^{-e_0}+s_j^{e_0}).
 So no mass escapes to infinity: sigma'=0, int p dlambda'=1, S'=(lambda',0), lambda'≠0.
 (b) *Flatness at scales t>=2.* Let x be in supp lambda' and t>=2. There are u_j in supp nu_j^{z_j,s_j} with u_j->x; z_j+s_ju_j is in supp nu_j and within A_js_j of z_j for large j, so by (2.5) and (3) fl_k((lambda',0)^{x,t})<=omega. In the same way (u_j=0) fl_k((lambda',0)^{0,t})<=omega for all t>=2.
 (c) *supp lambda' lies in a linear k-plane.* We have h((lambda,0))^2<=int|y|^2(1+|y|)^{-s-3}dlambda<=1 for every state. By (b) and (H), h((lambda',0)^{0,r_*t})<=h((lambda',0)^{0,t})/2 for t>=2 (r_*<1 is understood in (H)). With t=2r_*^{-i}, i=I,...,1: h((lambda',0)^{0,2})<=2^{-I} for all I, so it is 0. The affine k-planes W_l with int dist(y,W_l)^2(1+|y|)^{-s-3}dlambda'^{0,2}->0 meet a fixed ball (lambda'≠0), a subsequence converges, so supp lambda' lies in an affine k-plane W'. Lemma 2.3 for nu_j^{z_j,s_j} and the constant sequence 0 in supp nu_j^{z_j,s_j} gives 0 in W', so W' is linear.
 (d) By (b), (c), (1) and Theorem 2 (lambda',0) is in F_k, i.e. fl_k(S')=0. This contradicts fl_k(S')>=omega. QED

## 3. Theorem 2

**Idea.** The potential V of lambda, extended to the half space R^{k+1}_+, is stationary; this gives Almgren/Weiss type identities at every centre x in supp lambda, up to the error int_{B_r(x)}(V-V(x))dlambda. This error is antisymmetric, so it disappears after averaging over x with respect to lambda. The result is a "total defect <= boundary terms" inequality; since alpha>1, the boundary terms are too small if the average is taken over large balls.

Notation: a=k-alpha=s-1, x, z in R^k, X=(x,y), y>=0, points of R^k are identified with (x,0). B_r^+(x), S_r^+(x): the parts in {y>0} of the ball / sphere in R^{k+1} with centre (x,0). dw=y^{1-alpha}dX, and y^{1-alpha}dS on spheres. 𝒞=set of lambda≠0 with supp lambda in R^k and (c lambda,0) in Z for some c>0. C, c>0 depend on s, d only, if nothing else is said.

### 3.1 Potential and identities

For lambda in 𝒞 let

    V(X)=int[|X-z|^{1-s}-1_{|z|>1}(|z|^{1-s}+(s-1)(x.z)|z|^{-s-1})]dlambda(z)+l.x,   l in R^k.        (3.1)

For |z|>2|X|+1 the bracket is <=C|X|^2|z|^{-s-1}, so V is defined, finite for y>0, and in L^1_loc(lambda) on R^k (finite energies). |X|^{1-s}=|X|^{-(k-alpha)} is the fundamental solution of div(y^{1-alpha}grad .) in R^{k+1}, so

    div(y^{1-alpha}grad V)=0 for y>0,   -lim_{y->0}y^{1-alpha}d_yV=c_0 lambda (weakly),   c_0=(s-1)int_{R^k}(1+|u|^2)^{-(s+1)/2}du>0.

(Check: Lap|X|^{-m}+(1-alpha)y^{-1}d_y|X|^{-m}=m(m-k+alpha)|X|^{-m-2}=0 for m=s-1; and y^{2-alpha}(s-1)|X|^{-s-1} has integral c_0 over R^k for every y, because 2-alpha+k-s-1=0.)
Let lambda_e=lambda*eta_e, V_e=V*eta_e (radial mollifier in R^k, only in x). V_e is smooth in x up to y=0 and -y^{1-alpha}d_yV_e->c_0lambda_e locally uniformly.

*Choice of l.* Since grad|x|^{1-s}=-(s-1)K(x), for Lipschitz psi with compact support in B_{R/2}

    lim_{e->0}int grad_xV_e.psi dlambda_e=-(s-1)<R lambda,psi>_R+(const vector depending on R,l).int psi dlambda.

(Pairs in B_R: symmetrize, the kernel K(x-z).(psi(x)-psi(z)) is <=C|x-z|^{1-s} and continuous off the diagonal; ∬_{|x-z|<delta}|x-z|^{1-s}dlambda_e dlambda_e<=C∬_{|x-z|<delta+2e}|x-z|^{1-s}dlambda dlambda, as the averages of |.|^{1-s} over balls are <=C|.|^{1-s}. The rest is smooth on B_{R/2}.) By Lemma 1.1 <R lambda,psi>_R=b.int psi dlambda. So there is exactly one l such that

    lim_{e->0}int grad_xV_e.psi dlambda_e=0 for all Lipschitz psi:R^k->R^k with compact support.              (3.2)

V with this l is the *normalized potential* (unique up to a constant).

*Energy space.* V is in L^2_loc(dw), because int|X-z|^{1-s}|X-z'|^{1-s}dw(X) over bounded sets is <=C(1+|z-z'|^{3-s}) (<=C|z-z'|^{1-s} locally), and testing the equation of V_e with chi^2(V_e-m) gives a bound of int chi^2|grad V_e|^2dw by int|V_e-m|^2|grad chi|^2dw+int chi^2|V_e-m|dlambda_e. So grad V is in L^2_loc(closed half space, dw) and V_e->V in this sense.

*Identities.* For x in R^k with V(x)<oo and r>0 put, with d_r the radial derivative with respect to the centre x,

    D(x,r)=int_{B_r^+(x)}|grad V|^2dw,   H(x,r)=int_{S_r^+(x)}y^{1-alpha}(V-V(x))^2dS,   I(x,r)=int_{S_r^+(x)}y^{1-alpha}(V-V(x))d_rV dS,
    J(x,r)=int_{S_r^+(x)}y^{1-alpha}(d_rV)^2dS,   G(x,r)=int_{B_r(x)}(V-V(x))dlambda.

**Lemma 3.1.** For almost every r>0
 (A) D'=(a/r)D+2J (for every x in R^k);  (B) D=I+c_0G;  (C) H'=((a+1)/r)H+2I;  (Gauss) int_{S_r^+(x)}y^{1-alpha}d_rV dS=-c_0lambda(B_r(x)).
*Proof.* Let xi=X-(x,0), g in C_c^1([0,oo)), u=V_e. Because div(y^{1-alpha}grad u)=0,
    div[y^{1-alpha}(|grad u|^2g(|xi|)xi-2g(|xi|)(xi.grad u)grad u)] = y^{1-alpha}[a g|grad u|^2+|xi|g'(|xi|)(|grad u|^2-2(d_ru)^2)].
Integrate over {y>delta}, delta->0. Since |u_y|<=C y^{alpha-1}, only the second term gives a boundary term:
    int y^{1-alpha}[a g|grad u|^2+|xi|g'(|grad u|^2-2(d_ru)^2)]dX=-2c_0int g(|x'-x|)(x'-x).grad_xV_e(x')dlambda_e(x').
Let e->0; by (3.2) with psi=g(|.-x|)(.-x) the right side tends to 0. So int_0^oo[a g D'+r g'(D'-2J)]dr=0, i.e. int_0^oo g'(r)[r(D'-2J)-aD]dr=0 for all g in C_c^1([0,oo)); g' is an arbitrary element of C_c((0,oo)), hence (A). 
(B): test the equation of V_e with g(|xi|)(V_e-V(x)) and let e->0 (int gV_e dlambda_e->int gV dlambda as in 3.1): int_0^oo(gD'+g'I)dr=c_0int g(|x'-x|)(V(x')-V(x))dlambda(x')=-c_0int_0^oo g'G dr; and int gD'dr=-int g'D dr. (Gauss): test with g(|xi|) alone. (C): H(x,r)=r^{a+1}int_{S_1^+}theta_y^{1-alpha}(V(x+r theta)-V(x))^2dtheta, and V is in the energy space, so H is absolutely continuous on compact subsets of (0,oo) and may be differentiated. QED

*Mass at infinity.* If (lambda,sigma) is a state which is a limit of states with supports in R^k, put
    Q_sigma(X)=((s-1)/2)int[(s+1)(x.theta)^2-|X|^2]dsigma(theta).
It is the limit of the brackets in (3.1), multiplied by |z|^{s+1}, for z=|z|theta, |z|->oo. div(y^{1-alpha}grad Q_sigma)=0 with zero flux. If Q_sigma=0, then sigma=0 (coefficient of y^2).

### 3.2 Compactness and uniform estimates

Let 𝒮={lambda in 𝒞: int p dlambda=1, 0 in supp lambda}.

**Lemma 3.2.** Let lambda_j in 𝒮 with normalized potentials V_j. Along a subsequence (lambda_j,0)->(lambda_*,sigma_*) in Z, and for suitable constants V_j-m_j->V_* in L^2_loc(dw), grad V_j->grad V_* in L^2_loc(closed half space,dw). Here div(y^{1-alpha}grad V_*)=0 for y>0 with flux c_0lambda_*, and
 (a) if lambda_*≠0: V_*=[integral in (3.1) for lambda_*]+Q_{sigma_*}+l_*.x+const, and (3.2) holds for (V_*,lambda_*);
 (b) if lambda_*=0: V_*=Q_{sigma_*}+const with sigma_*≠0 (no linear term!).
*Proof.* Let V_j=V_j^0+l_j.x, V_j^0 the integral in (3.1), R>=2 generic. The part |z|>R of V_j^0 converges in C^1({|X|<=R/4}) to the same part for lambda_* plus Q_{sigma_*}. The part |z|<=R converges in L^2_loc(dw) up to constants and linear terms which converge: by 3.1 the contribution of |X-z|<delta has L^2(dw)-norm <=C delta(∬_{|z-z'|<2delta}|z-z'|^{1-s}dlambda_j dlambda_j)^{1/2}, which is small uniformly in j by (NZ); the rest has a continuous kernel.
 *l_j, case (a).* Take psi=chi e with int chi dlambda_*>0 in (3.2) for lambda_j. The pairs in B_R converge by (NZ) and weak convergence (as in Lemma 1.1), the far part converges in C^1 (it contains grad Q_{sigma_*} in the limit). So l_j converges, and (3.2) passes to the limit.
 *l_j, case (b).* Suppose |l_j|>=c_1>0 along a subsequence; let c_j=max(1,|l_j|), l_oo=lim l_j/c_j≠0 (subsequence), h in (0,1/4), F_j=V_j-int_{B_{h/2}}|X-z|^{1-s}dlambda_j. For psi supported in B_{h/4}, (3.2) says (1/2)∬_{B_{h/2}^2}K(x-z).(psi(x)-psi(z))dlambda_j dlambda_j=(s-1)^{-1}int grad_xF_j.psi dlambda_j. So nu_j=lambda_j/c_j satisfies (2.3) with E_j=-((s-1)c_j)^{-1}grad_xF_j (normal components of psi do not matter, as K(x-z) is in R^k). Since lambda_*=0, grad F_j/c_j->grad Q_{sigma_*}/lim c_j+l_oo uniformly near 0, and grad Q_{sigma_*}(0)=0. So for small h Lemma 2.2 applies (n=-l_oo/|l_oo|) and gives lambda_j(B_{h/8})=0 for large j, a contradiction to 0 in supp lambda_j. Hence l_j->0. Since int p dlambda_j=1, sigma_* has mass 1.
 *Gradients.* For v_j=V_j-m_j and chi in C_c^1: int chi^2|grad v_j|^2dw=-2int chi v_j grad chi.grad v_j dw+c_0int chi^2v_j dlambda_j. So grad v_j is bounded in L^2_loc(dw) and converges weakly to grad V_*; the first term on the right converges, and the second one by weak convergence and (NZ). The same identity holds for V_*. So the norms converge, and the convergence is strong. QED

*Scaling.* For lambda in 𝒞, x in supp lambda, r>0 let q(x,r)=r^{1-s}m_r(x). Then lambda^{x,r} is in 𝒮 with normalized potential V^{x,r}(X)=(V(x+rX)-V(x))/q(x,r) (up to a constant), and with D, H, ... for V^{x,r} at the centre 0 and radius t marked by a dash:
    D(x,rt)=r^aq(x,r)^2D'(t),  H(x,rt)=r^{a+1}q(x,r)^2H'(t),  I(x,rt)=r^aq(x,r)^2I'(t),  J(x,rt)=r^{a-1}q(x,r)^2J'(t).      (3.3)
Trivially m_{tr}<=t^{s+1}m_r for t>=1, m_r is nondecreasing in r, and lambda(B(x,r))<=2^{s+1}m_r(x). So

    q(x,tr)<=t^2q(x,r) (t>=1),   q(x,tr)<=t^{1-s}q(x,r) (t<=1),   lambda(B(x,r))<=C r^aq(x,r).                    (3.4)

**Lemma 3.3.** There are c, C, gamma>0 (depending on s, d) such that for lambda in 𝒞, x in supp lambda, r>0:
 (i) D(x,r)<=C r^aq(x,r)^2;   (ii) q(x,rho)<=C(rho/r)^gamma q(x,r) for 0<rho<=r;
 (iii) V is finite and continuous on {y>=0}, and |V(X)-V(x)|<=C q(x,2|X-x|) for all X;
 (iv) c r^{a+1}q(x,r)^2<=H(x,r)<=C r^{a+1}q(x,r)^2,   D(x,r)>=c r^aq(x,r)^2.
In Lemma 3.2 (with 0 in supp lambda_j) V_j-V_j(0)->V_*-V_*(0) locally uniformly on {y>=0}.
*Proof.* By scaling let x=0, r=1, lambda in 𝒮, q(0,1)=1.
(i) Otherwise D_j(0,1)->oo for some lambda_j in 𝒮, but D_j(0,1)->D_*(0,1) by Lemma 3.2.
(ii) Let Phi(r)=r^{-a}D(0,r). By (A) Phi'=2r^{-a}J>=0. *Claim: for every e>0 there is theta>0 with Phi(theta)<=e for all lambda in 𝒮.* Otherwise there are lambda_j in 𝒮, rho_j->0 with Phi_j>=e on [rho_j,1], and int_{rho_j}^1 2r^{-a}J_jdr<=Phi_j(1)<=C. So there are l_j->oo and tau_j with [tau_j/l_j,tau_jl_j] in [rho_j,1] and int_{tau_j/l_j}^{tau_jl_j}r^{-a}J_jdr->0. By (i) and (3.3) e<=Phi_j(tau_j)<=C q_j(0,tau_j)^2. Let V_* be a limit of the normalized potentials of lambda_j^{0,tau_j} (Lemma 3.2). By (3.3) and q_j(0,tau_j)>=c(e) we get d_rV_*=0 (centre 0). By (Gauss) lambda_*(B_r)=0 for all r, so lambda_*=0 and V_*=Q_{sigma_*}+const with Q_{sigma_*}≠0, which contradicts d_rV_*=0. This proves the claim.
 By (Gauss), averaged over (t,2t), and Cauchy-Schwarz: lambda(B_t)<=C t^{-1}D(0,2t)^{1/2}(int_{B_{2t}^+}dw)^{1/2}<=C t^aPhi(2t)^{1/2}. Hence, by dyadic shells,
   q(0,rho)=rho^{-a}int(1+|z|/rho)^{-s-1}dlambda<=C sum_{i>=0, 2^i rho<=1/2}2^{-2i}Phi(2^{i+1}rho)^{1/2}+C rho^2   (s+1-a=2).
 With the claim this is <=C e^{1/2}+C(rho/theta)^2, so there is theta_1 in (0,1) with q(0,theta_1)<=1/2=q(0,1)/2 for all lambda in 𝒮. Iterate, and use (3.4) between the scales.
(iii) Let |X|<=1/2. V(X)-V(0)=int_{B_2}(|X-z|^{1-s}-|z|^{1-s})dlambda+l'.X+O(1), where l' is bounded (l_j converges in Lemma 3.2). Let x' in supp lambda be a point nearest to X; then |x'-X|<=|X|, |X-z|>=|x'-z|/2 for z in supp lambda, |x'|<=1, so
   int_{B_2}|X-z|^{1-s}dlambda<=C int_{B_2}|x'-z|^{1-s}dlambda<=C sum_{i>=0}(2^{2-i})^{1-s}lambda(B(x',2^{2-i}))<=C sum_i q(x',2^{2-i})<=C sum_i2^{-i gamma}q(x',4)<=C.
 So |V(X)-V(0)|<=C for |X|<=1/2; scaling gives (iii). Continuity at points of supp lambda follows from (ii), (iii); elsewhere V is smooth in the interior and continuous up to y=0 since the kernel is.
 *Equicontinuity* on |X|<=M for lambda in 𝒮: let delta=|X_1-X_2|, let d_1 be the distance of X_1 to supp lambda. If d_1<=delta^{1/2}, compare both values with V(x'), x' in supp lambda nearest to X_1: the difference is <=C q(x',4delta^{1/2})<=C_M delta^{gamma/2}. If d_1>delta^{1/2}, use |grad V|<=C_M/d_1 near [X_1,X_2] (from |X-z|^{-s}<=C d_1^{-1}|X-z|^{1-s} and the bound just proved). This gives the last statement of the lemma.
(iv) H<=C follows from (iii). Suppose lambda_j in 𝒮 and D_j(0,1)->0 or H_j(0,1)->0; let V_* be a limit, V_*(0)=0. If D_*(0,1)=0, then V_*=0 on B_1^+. If H_*(0,1)=0: by (Gauss) M(r)=int_{S_1^+}theta_y^{1-alpha}V_*(r theta)dtheta is nonincreasing, M(0+)=0=M(1), so lambda_*(B_r)=0 for r<1; then G_*=0, I_*=D_*>=0 and H_*'>=0 on (0,1) by (B), (C), so H_*=0 on (0,1) and V_*=0 on B_1^+ again. V_* is real analytic in {y>0}, so V_*=0, hence lambda_*=0, and then V_*=Q_{sigma_*}≠0 by Lemma 3.2(b), a contradiction. QED

### 3.3 Averaging over the centre

Let theta(x,r)=r^{-k}m_r(x)=r^{-alpha}q(x,r). Fix lambda in 𝒞, R>0 and a weight phi:R^k->(0,1] with

    |phi(x)-phi(z)|<=A_0(|x-z|/R)phi(x) for |x-z|<=R,   int phi q(.,r)^2dlambda<oo for all r>0.              (3.5)

(Constants may depend on A_0.) Let 𝓓(r)=int phi(x)D(x,r)dlambda(x), and in the same way 𝓗, 𝓘, 𝓙, 𝓖. By (iv) 𝓗(r)~r^{a+1}int phi q(.,r)^2dlambda, 𝓓(r)~𝓗(r)/r. The point of the averaging is

    𝓖(r)=(1/2)∬_{|x-z|<r}(phi(x)-phi(z))(V(z)-V(x))dlambda(x)dlambda(z),   |𝓖(r)|<=(C/R)𝓗(r) for r<=R,         (3.6)

because |V(z)-V(x)|<=C q(x,r) for |z-x|<r (Lemma 3.3), lambda(B(x,r))<=C r^aq(x,r), |phi(x)-phi(z)|<=A_0(r/R)phi(x).

Let N(r)=r𝓓/𝓗 and N_1(r)=r𝓘/𝓗, so c<=N<=C and |N-N_1|<=C r/R for r<=R. Let 𝓡=𝓙-𝓘^2/𝓗. This is >=0 (Cauchy-Schwarz) and

    𝓡(r)=int phi(x)int_{S_r^+(x)}y^{1-alpha}(d_rV-(N_1(r)/r)(V-V(x)))^2dS dlambda(x).                          (3.7)

By (A), (C) and 𝓓=𝓘+c_0𝓖:  (log N)'=2𝓙/𝓓-2𝓘/𝓗=2𝓡/𝓓+(2𝓘/(𝓗𝓓))(𝓘-𝓓)=2𝓡/𝓓-2c_0𝓘𝓖/(𝓗𝓓), and |𝓘|<=C𝓓, so by (3.6)

    (log N)'>=2𝓡/𝓓-C_1/R    for a.e. r in (0,R).                                                             (3.8)

**Lemma 3.4.** N(0+)=lim_{r->0}N(r) exists and N(0+)>=alpha.
*Proof.* The limit beta exists by (3.8), beta>0. Suppose beta<alpha. By (3.8) int_0^R(𝓡/𝓓)dr<oo. So there are r_n->0, l_n->oo with l_nr_n->0, l_n^4int_{r_n/l_n}^{l_nr_n}(𝓡/𝓓)dr->0, and N_1->beta uniformly on these intervals. Put
   e_n(x)=int_{r_n/l_n}^{l_nr_n}r^{-a}int_{S_r^+(x)}y^{1-alpha}(d_rV-(N_1(r)/r)(V-V(x)))^2dS dr.
Since r^{-a}D(x,r) is nondecreasing and <=C q(x,l_nr_n)^2<=C l_n^4q(x,r_n)^2 on the interval, int phi e_n dlambda=int r^{-a}𝓡dr<=e'_n int phi q(.,r_n)^2dlambda with e'_n->0.
 *Covering.* int_{B(x,rho)}dlambda(z)/lambda(B(z,rho))<=C_k: cover B(x,rho) by C_k balls of radius rho/2; for z in such a ball b, b is in B(z,rho). With Fubini and phi(x)<=C phi(z): int phi(x)[lambda(B(x,rho))^{-1}int_{B(x,rho)}e_n dlambda]dlambda(x)<=C int phi e_n dlambda (rho<=R).
 Hence there are x_n in supp lambda with e_n(x_n)+sum_{l<=l_n}2^{-l}lambda(B(x_n,lr_n))^{-1}int_{B(x_n,lr_n)}e_n dlambda<=C e'_nq(x_n,r_n)^2.       (3.9)
 Let lambda_n=lambda^{x_n,r_n}, V_n=(V(x_n+r_n.)-V(x_n))/q(x_n,r_n); along a subsequence V_n->V_*, V_*(0)=0, (lambda_n,0)->(lambda_*,sigma_*) as in Lemmas 3.2, 3.3. By (3.9) d_rV_*=(beta/r)V_* (centre 0): V_* is homogeneous of degree beta; V_*≠0 by (iv).
 *lambda_*≠0*, since otherwise V_* is a quadratic form and beta=2>alpha. *sigma_*=0*: for the integral V^0 in (3.1) for lambda_* one has t^{-2}V^0(t.)->0 in L^1_loc(dX) for t->oo (dominated convergence: for |X|<=1 the bracket at tX, times t^{-2}, is <=C|z|^{-s-1} for |z|>2t+1, and its L^1(|X|<=1)-norm is <=C t^{-2}(t^{1-s}+|z|^{1-s}+t|z|^{-s}) for 1<|z|<=2t+1 and <=C t^{-2} for |z|<=1; all this is <=C(1+|z|)^{-s-1} and tends to 0 for fixed z). As beta<2, Q_{sigma_*}=0, so sigma_*=0. Hence (lambda_*,0) is in Z, and lambda_*, the flux of V_*, is homogeneous of degree k-alpha+beta>0; in particular 0 is in supp lambda_*.
 *Homogeneity about all points of the support.* Multiply (3.9) by 2^l lambda_n(B_l): the functions e_n(x_n+r_n.)/q(x_n,r_n)^2 tend to 0 in L^1(B_l,lambda_n). By the convergence in Lemmas 3.2, 3.3 their parts over r in (1/M,M) (scale r_n=1) converge locally uniformly in the centre to the corresponding continuous function for V_*, which therefore vanishes on supp lambda_*. So for x' in supp lambda_*
     (X-x').grad V_*=beta(V_*-V_*(x')) for y>0.                                                                (3.10)
 Let e in supp lambda_*, e≠0. Subtract (3.10) for x'=0 and x'=e: e.grad V_*=beta V_*(e)=:c_e is constant. If beta≠1, c_e=0 since grad V_* is homogeneous of degree beta-1; if beta=1, (3.2) with psi=chi e gives c_e int chi dlambda_*=0, so c_e=0. So V_* and lambda_* are invariant under the translations in L=span(supp lambda_*), and lambda_* is carried by L: lambda_*=c H^j|_L, j=dim L=k-alpha+beta<k. Finite energy on balls means j>s-1, and s-1>k-2, so j=k-1. Thus a multiple of H^{k-1} on a (k-1)-plane is an element of Z, which contradicts Theorem K(a). QED

### 3.4 The defect inequality

Let W(x,r)=r^{-k-alpha}(D(x,r)-alpha H(x,r)/r), Z(x,r)=2r^{-k-alpha}int_{S_r^+(x)}y^{1-alpha}(d_rV-(alpha/r)(V-V(x)))^2dS>=0 and 𝓠(x)=int_0^oo Z(x,r)dr (the *defect* at x). By (A), (B), (C) and a+2alpha=k+alpha

    dW/dr=r^{-k-alpha}[2J-2alpha D/r-2alpha I/r+2alpha^2H/r^2]=Z(x,r)-2alpha c_0r^{-k-alpha-1}G(x,r).         (3.11)

Scaling: W(x,rt)=theta(x,r)^2W'(t), 𝓠(x+ru)=theta(x,r)^2𝓠'(u) (dash: the quantities for lambda^{x,r}, at the centres 0 and u), dlambda=theta(x,r)r^kdlambda^{x,r}.

**Lemma 3.5.** Let lambda in 𝒞, phi as in (3.5), 𝓦(r)=int phi W(.,r)dlambda. Then
 (i) int phi theta(.,r)^2dlambda<=C int phi theta(.,R)^2dlambda for 0<r<=R;
 (ii) liminf_{r->0}𝓦(r)>=0;
 (iii) if limsup_{r->oo}𝓦(r)<=0, then
    int phi 𝓠 dlambda<=C ∬|phi(x)-phi(z)||V(x)-V(z)||x-z|^{-k-alpha}dlambda(x)dlambda(z).                       (3.12)
*Proof.* By (3.8) and Lemma 3.4 N(r)>=alpha e^{-C_1r/R}, so N(r), N_1(r)>=alpha-C r/R for r<=R. Let h(r)=r^{-k-alpha-1}𝓗(r)=r^{-a-1-2alpha}𝓗(r); by (iv) h(r)~int phi theta(.,r)^2dlambda. By (C) r h'/h=2(N_1-alpha)>=-C r/R, hence h(r)<=C h(R): (i). Next 𝓦=h(N-alpha)>=-C(r/R)h(R): (ii). Integrate (3.11) in x and r, r_1->0, r_2->oo along suitable sequences:
    int phi 𝓠 dlambda<=2alpha c_0 limsup int_{r_1}^{r_2}r^{-k-alpha-1}𝓖(r)dr,
insert (3.6) and int_{|x-z|}^oo r^{-k-alpha-1}dr=|x-z|^{-k-alpha}/(k+alpha). (If the right side of (3.12) is infinite there is nothing to prove.) QED

### 3.5 Defect balls and the Lemma (pairs)

From now on lambda is as in Theorem 2, E=supp lambda, fl(x,t)=fl_k((lambda,0)^{x,t}). A state supported in R^k with fl_k=0 is S_0=(c_kH^k|_{R^k},0); so by compactness states supported in R^k with small fl_k are close to S_0. Fix e in (0,1) small, depending on s, d only (e<=(alpha-1)/40 and e<=e_0/4 suffice). Choose omega_3=omega_3(e)>0 such that every state S=(lambda',0) with supp lambda' in R^k, fl_k(S)<=omega_3 satisfies
   (f1) 2^{k-e}<=Q(S)<=2^{k+e} (Q from 2.2(2));   (f2) lambda'(B(w,1/20))>=c for all w in R^k, |w|<=20.
We prove Theorem 2 with omega_1=omega_3. Constants c, C may now depend on e, omega_3, i.e. again only on s, d.

For x in E let rho(x)=inf{rho>0: fl(x,t)<=omega_3 for all t>=rho}; by assumption rho(x)<=2.
 (n1) For x in E and rho(x)<=t_1<=t_2, t_1>0: C^{-1}(t_2/t_1)^{-e}<=theta(x,t_2)/theta(x,t_1)<=C(t_2/t_1)^e, and lambda(B(x,t_1))>=c theta(x,t_1)t_1^k. (By (f1), (f2).)
 (n2) theta(x,t)<=C theta(z,t) if x, z in R^k, |x-z|<=t; and theta(x,t)<=C_Mtheta(x,Mt), M>=1. (Trivial.)
 (n3) If w in R^k\E, d_w=dist(w,E)=|w-x|, x in E, then rho(x)>=20d_w. (If t in [d_w/20,20d_w] and fl(x,t)<=omega_3, then (f2) gives lambda(B(w,t/20))>0, but B(w,t/20) does not meet E.)
Let E_1={x in E: rho(x)>0}. By Vitali there are disjoint balls B_i=B(c_i,rho_i), c_i in E_1, rho_i=rho(c_i)<=2, such that every B(x,rho(x)), x in E_1, is contained in some 5B_i=B(c_i,5rho_i) with rho_i>=rho(x)/2. Put theta_i=theta(c_i,rho_i).

**Lemma 3.6.** (p1) If w in R^k is in no 5B_i, then w is in E, rho(w)=0 and |V(z)-V(w)|=o(|z-w|) for z->w, z in R^k.
 (p2) The oscillation of V on 5B_i (even on 40B_i) is <=C theta_i rho_i^alpha.
 (p3) (pairs) For x, z in R^k |V(x)-V(z)| is at most the sum of the oscillations of V on those 5B_i that meet the segment [x,z].
 (p4) int_{B_i}𝓠 dlambda>=c theta_i^3rho_i^k.
*Proof.* (p1) If w is not in E, then w is in B(x,rho(x)) for the x in (n3), hence in some 5B_i. If w is in E_1, then w is in B(w,rho(w)). So w is in E\E_1, and by Lemma 3.3(iii), (n1) |V(z)-V(w)|<=C q(w,2|z-w|)=C(2|z-w|)^alpha theta(w,2|z-w|)<=C_w|z-w|^{alpha-e} with alpha-e>1.
 (p2) Lemma 3.3(iii), (ii), (3.4): |V(z)-V(c_i)|<=C q(c_i,80rho_i)<=C q(c_i,rho_i).
 (p3) Let f(t)=V(x+t(z-x)), t in [0,1]; f is continuous. Let T be the set of t for which x+t(z-x) is in no 5B_i. By (p1) f'(t)=0 for t in T, so f(T) has measure 0. The interval between f(0) and f(1) is contained in f([0,1]), so |f(0)-f(1)|<=|f([0,1]\T)|<=sum osc_{5B_i}V over the balls that meet the segment.
 (p4) By the scaling in 3.4 the integral is theta_i^3rho_i^k int_{B_1}𝓠'dlambda', lambda'=lambda^{c_i,rho_i}. For this state fl(0,1)=omega_3 (continuity of t->fl(c_i,t) and definition of rho_i) and fl(0,t)<=omega_3 for t>=1. Suppose int_{B_1}𝓠'_jdlambda'_j->0 for a sequence of such states in 𝒮, with limit (lambda_*,sigma_*), fl_k=omega_3. By (f1) no mass escapes to infinity (as in 2.2, Step 3(a)), so sigma_*=0; lambda_*(B_1)>0 by (f2). As in the proof of Lemma 3.4 (convergence of the centres) V_* satisfies (X-x').grad V_*=alpha(V_*-V_*(x')) for all x' in supp lambda_*∩B_1. Fix such an x'=x_1. So lambda_* is homogeneous of degree k about x_1. For another such point x_2, e'=x_2-x_1: e'.grad V_* is constant and grad V_* is homogeneous of degree alpha-1≠0 about x_1, so it is 0. So lambda_* is invariant under L=span{x_2-x_1}. By homogeneity supp lambda_* is in x_1+L. Hence lambda_*=c H^j on x_1+L with j=k (degree), so x_1+L=R^k and (lambda_*,0)=S_0, fl_k=0, a contradiction. QED

### 3.6 Large scales

Let 0 in E and theta(0,2)=1 (translate, multiply lambda by a constant).
 (g1) By (n1), (n2) with t=2+|x|: c(1+|x|)^{-2e}<=theta(x,2)<=C(1+|x|)^{2e} for x in E; hence c rho_i^e(1+|c_i|)^{-2e}<=theta_i<=C rho_i^{-e}(1+|c_i|)^{2e}.
 (g2) |V(x)-V(z)|<=C(1+|x-z|)^{1+2e}(1+|x|)^{2e} for x, z in R^k. *Proof.* Let l=|x-z|. For m>=-1 the disjoint balls B_i with 2^{-m-1}<rho_i<=2^{-m} for which 5B_i meets [x,z] lie in the 6*2^{-m}-neighbourhood of [x,z], so there are <=C(1+2^ml) of them. By (p2), (p3), (g1) |V(x)-V(z)|<=C(1+|x|+l)^{2e}sum_m(1+2^ml)2^{-m(alpha-e)}, and alpha-e>1.
 (g3) *If psi in C_c^oo(R^k), int psi dz=0, then int psi dlambda=c'int V(-Lap)^{alpha/2}psi dz* (c' depends on k, alpha only; this holds for every lambda in 𝒞 for which |V(z)|<=C(1+|z|)^{1+2e} on R^k). *Proof.* g=(-Lap)^{alpha/2}psi satisfies |g(z)|<=C(1+|z|)^{-k-alpha-1}, int g=0, int z g dz=0, and int|z-y|^{1-s}g(z)dz=psi(y)/c' since |z|^{1-s}=|z|^{-(k-alpha)}. Insert (3.1); Fubini is allowed: for |y|>1 the integral of |bracket||g| over |z|<|y|/2 is <=C|y|^{-s-1}int|z|^2|g|dz<=C|y|^{-s-1} (alpha>1), over |z|>=|y|/2 it is <=C|y|^{-alpha-s}=C|y|^{-k-1}<=C|y|^{-s-1}.
 (g4) theta(x,r)<=C(1+|x|)^{2e} for x in E, r>=2; so theta(x,r)<=C if moreover |x|<=30r, lambda(B_r)<=C r^k for r>=2. *Proof.* Let chi in C_c^oo(B_2), chi>=0, chi=1 on B_1. Apply (g3) to psi=r^{-k}chi((.-x)/r)-(2r)^{-k}chi((.-x)/2r): by (g2) |int psi dlambda|<=C int|V(z)-V(x)|r^{-k-alpha}(1+|z-x|/r)^{-k-alpha-1}dz<=C(1+|x|)^{2e}r^{1+2e-alpha}. Sum over r=2,4,8,...; at r=2 use (g1). So lambda(B(x,r))<=C(1+|x|)^{2e}r^k, and theta(x,r)<=C sum_i2^{-i(s+1)}r^{-k}lambda(B(x,2^ir)). The second claim follows with (n2) from theta(0,30r)<=C.
 (g5) *If V is constant on R^k, then lambda=c H^k* (by (g3): int psi dlambda=0 whenever int psi dz=0).
 (g6) For x in E: |W(x,r)|<=C(1+|x|)^{4e} for r>=2 and W(x,r)->0 for r->oo. *Proof.* |W(x,r)|<=C theta(x,r)^2 by (iv) and scaling. Let r_j->oo and let (lambda_*,sigma_*) be a limit of lambda^{x,r_j}; sigma_*=0 by (f1). Every x' in supp lambda_* is a limit of points x'_j with x+r_jx'_j in E, where rho(.)<=2; so fl_k((lambda_*,0)^{x',t})<=omega_3 for all t>0. Thus 3.5 applies to lambda_* with rho=0 on its support: there are no defect balls, by (p1) V_* has derivative 0 at every point of R^k, V_* is constant on R^k, lambda_*=c H^k. For H^k the potential V_*-V_*(0) is invariant under translations and rotations of R^k (up to constants), so it is a function of y, equal to -B y^alpha; hence G=0, D=I=alpha H/r and W=0. As W(x,r_j)=theta(x,r_j)^2W_j'(1) and theta(x,r_j) is bounded, W(x,r_j)->0.

### 3.7 End of the proof of Theorem 2

Let R>=4, phi(x)=(1+|x|/R)^{-kappa}, kappa=k+(alpha-1)/2, 𝓝=sum_i phi(c_i)theta_i^3rho_i^k. All constants are independent of R.
*Hypotheses.* |grad phi|<=(kappa/R)phi gives the first part of (3.5). lambda(B_t)<=C t^k (t>=2) and kappa>k+4e give int phi(1+|x|)^{4e}dlambda<oo; with (g4) and q(x,r)<=C q(x,2) for r<=2 this gives the second part. By (g6) and dominated convergence 𝓦(r)->0 for r->oo. So Lemma 3.5(iii) and (p4) (the B_i are disjoint, phi>=c phi(c_i) on B_i) give

    c𝓝<=int phi 𝓠 dlambda<=C𝓣,   𝓣=∬|phi(x)-phi(z)||V(x)-V(z)||x-z|^{-k-alpha}dlambda dlambda.              (3.13)

**Claim.** 𝓣<oo and 𝓣<=C(R^{-1}+R^{1+4e-alpha})𝓝.
If this is true then, as 1+4e<alpha, 𝓝=0 for large R, so there are no defect balls. By (p1) V has derivative 0 at every point of R^k, so V is constant on R^k and lambda=c H^k by (g5). This proves Theorem 2.

*Decomposition.* For dyadic r=2^m, m in Z, let S(r)=∬_{|x-z|<r}phi(x)|V(x)-V(z)|dlambda dlambda. As |phi(x)-phi(z)|<=C(r/R)phi(x) for |x-z|<r<=R, and <=phi(x)+phi(z) always,

    𝓣<=C sum_{r<=R}(r/R)r^{-k-alpha}S(r)+C sum_{r>R}r^{-k-alpha}S(r).                                            (3.14)

*Finiteness.* S(r)<=C int phi q(.,r)r^aq(.,r)dlambda=C r^{k+alpha}int phi theta(.,r)^2dlambda<=C_Rr^{k+alpha} for r<=R (Lemma 3.5(i)); S(r)<=C_Rr^{1+2e+k} for r>R by (g2), (g4). So 𝓣<oo.

*Tools.* For x in E let A(x,r)=int_{B(x,r)}|V(x)-V(w)|dw (Lebesgue measure!), and s_i(x)=min(1,(rho_i/|x-c_i|)^{k-1}).
 (t1) For |x-z|<r the ball B((x+z)/2,r/2) lies in B(x,r)∩B(z,r); averaging |V(x)-V(z)|<=|V(x)-V(w)|+|V(w)-V(z)| over w in it, |V(x)-V(z)|<=C r^{-k}(A(x,r)+A(z,r)).
 (t2) If all 5B_i that meet B(x,r) have rho_i<r, then A(x,r)<=C r^k sum_{i: rho_i<r, |x-c_i|<7r}theta_i rho_i^alpha s_i(x). [By (p2), (p3); the set of w in B(x,r) for which [x,w] meets 5B_i has measure <=C r^ks_i(x): the directions fill a cone of opening <=C rho_i/|x-c_i|.]
 (t3) K_i(t):=int_{B(c_i,7t)}s_i dlambda<=C(t/rho_i)^{1+e}theta_i rho_i^k for t>=rho_i. [Shells |x-c_i|~2^mrho_i: 2^{-m(k-1)}lambda(B(c_i,2^mrho_i))<=C2^{-m(k-1)}2^{m(k+e)}theta_i rho_i^k by (n1).] Only near-flatness seen from c_i is used here.
 (t4) int_{20B_i}theta(x,r)^2dlambda<=C theta_i^3rho_i^k for 0<r<=2rho_i. [Lemma 3.5(i) with 2rho_i in place of R and the weight (1+|x-c_i|/rho_i)^{-kappa'}, kappa'>3k+6: on |x-c_i|<=2^mrho_i one has theta(x,2rho_i)<=C2^{m(k+e)}theta_i and lambda(B(c_i,2^mrho_i))<=C2^{m(k+e)}theta_i rho_i^k.]

*Scales r<=R.* Let U=union of the balls 20B_i with rho_i>=r/2.
 Pairs with x in U or z in U (then phi(x)<=C phi(z)<=C phi(x)): since |V(x)-V(z)|<=C q(x,r) and lambda(B(x,r))<=C r^aq(x,r), they contribute at most C sum_{rho_i>=r/2}phi(c_i)int_{20B_i}r^{k+alpha}theta(x,r)^2dlambda<=C r^{k+alpha}sum_{rho_i>=r/2}phi(c_i)theta_i^3rho_i^k by (t4).
 Pairs with x, z not in U: if a ball 5B_i with rho_i>=r/2 meets B(x,r), then |x-c_i|<r+5rho_i<=7rho_i, so x is in U, a contradiction; so (t2) applies to x, and to z. By (t1), Fubini, lambda(B(x,r))<=C r^ktheta(x,r), then (t2), theta(x,r)<=C theta(c_i,7r)<=C(r/rho_i)^etheta_i and phi(x)<=C phi(c_i) for |x-c_i|<7r, and (t3), their contribution is
    <=C int_{E\U}phi(x)theta(x,r)A(x,r)dlambda(x)<=C r^k sum_{rho_i<r}theta_i rho_i^alpha phi(c_i)(r/rho_i)^etheta_i K_i(r)<=C r^k sum_{rho_i<r}phi(c_i)theta_i^3rho_i^{k+alpha}(r/rho_i)^{1+2e}.
 Multiply S(r) by (r/R)r^{-k-alpha} and sum over r<=R:
    (C/R)sum_i phi(c_i)theta_i^3rho_i^k[sum_{r<=2rho_i}r+sum_{rho_i<r<=R}r^{2+2e-alpha}rho_i^{alpha-1-2e}]<=C(R^{-1}+R^{1+2e-alpha})𝓝,
 because rho_i<=2, alpha-1-2e>0 and 2+2e-alpha>0.

*Scales r>R.* Now rho_i<=2<r/2 for all i, so (t2) applies to all x. By (t1), Fubini, (t2)
    S(r)<=C int P_r(x)A(x,r)dlambda(x)<=C r^k sum_i theta_i rho_i^alpha int_{B(c_i,7r)}P_r s_i dlambda,   P_r(x)=phi(x)theta(x,r)+r^{-k}int_{B(x,r)}phi dlambda.
 Note int phi dlambda<=C R^k by (g4).
 (a) |c_i|>=20r. For |x-c_i|<7r we have |x|>=2r, phi~phi(c_i) on B(x,r), so P_r(x)<=C phi(c_i)theta(x,r)<=C phi(c_i)(r/rho_i)^etheta_i. As before the contribution to S(r) is <=C r^kphi(c_i)theta_i^3rho_i^{k+alpha}(r/rho_i)^{1+2e}; times r^{-k-alpha} and summed over r>R it is <=C R^{1+2e-alpha}phi(c_i)theta_i^3rho_i^k.
 (b) |c_i|<20r. Let M=max(R,|c_i|). On B(c_i,7r) theta(x,r)<=C by (g4), and P_r(x)<=C(phi(x)+(R/r)^k). We have
    int_{B(c_i,7r)}s_i dlambda<=C(r/rho_i)^{1+e}theta_i rho_i^k   (t3),
    int phi s_i dlambda<=C phi(c_i)(M/rho_i)^{1+e}theta_i rho_i^k+C(rho_i/M)^{k-1}R^k:
 on |x-c_i|<=M/2 use phi(x)<=C phi(c_i) and (t3) (with t=M), elsewhere s_i<=C(rho_i/M)^{k-1} and int phi dlambda<=C R^k. Multiply by C r^{-alpha}theta_i rho_i^alpha and sum over dyadic r>R, r>|c_i|/20 (so r>=M/20). The contribution of c_i is at most C(b1+b2+b3),
    b1=theta_i^2rho_i^{k+alpha-1-e}R^kM^{1+e-alpha-k},  b2=theta_i^2rho_i^{k+alpha-1-e}phi(c_i)M^{1+e-alpha},  b3=theta_i rho_i^{k+alpha-1}R^kM^{1-k-alpha}.
 Since phi(c_i)>=c(M/R)^{-kappa}, theta_i^{-1}<=C rho_i^{-e}M^{2e} by (g1), and rho_i^{alpha-1-2e}<=C, we get
    b1<=C phi(c_i)theta_i^3rho_i^k R^{1+3e-alpha}(M/R)^{kappa-k+1-alpha+3e},  b2<=C phi(c_i)theta_i^3rho_i^k M^{1+3e-alpha},
    b3<=C phi(c_i)theta_i^3rho_i^k R^{1+4e-alpha}(M/R)^{kappa-k+1-alpha+4e}.
 As kappa-k+1-alpha+4e=-(alpha-1)/2+4e<0 and M>=R, each is <=C R^{1+4e-alpha}phi(c_i)theta_i^3rho_i^k. Sum over i. This proves the claim, and Theorem 2. QED

### 3.8 Remarks

1. *Where K(a) and the hypotheses enter.* K(a) is used only in Lemma 3.4, and it cannot be left out: for k=2 the equally spaced parallel lines lambda=sum_j H^1|_{R x {j}} in R^2 are force free by symmetry (in the sense of (3.2)), have finite energies (s<2) and are as flat as we want at large scales, but lambda is not c H^2; for them N(0+)=alpha-1. K(a) says that they are not in Z. Near-flatness at the scales t>=2 is used in 3.5-3.7, Theorem N only through Lemma 2.1 and (NZ). The Proposition on measures on planes is not needed.
2. *By-product.* Lemma 3.5(i) says that every lambda in 𝒞 is absolutely continuous on R^k with a density in L^3_loc.
3. *Numerical checks* (toy case k=1, 0<s<1, where unit or period-2 masses at the integers are force free; the identities are the same), folder EX/code_n045_EK_blind: identity_A_test.py: (A) holds for an arbitrary centre (agreement to 7 digits in four cases, 4e-3 in the fifth, s=0.7, where the quadrature near a mass is less accurate), and fails by a factor 2 for a configuration that is not force free; identity_B_test.py: (A) and (B) agree to 1e-5 or better with G≠0, including the constant c_0; averaged_frequency_test.py: the frequency averaged over the centres increases from alpha-1 to alpha, as in (3.8), while the frequency at a single centre is not monotone and exceeds alpha.

## 4. Corollary K1

Let eta>0. By compactness (2.2(2)) there is omega>0 such that fl_k(S)<omega implies Q(S)>=2^{k-eta}. Let w=w(omega,s,d) from Theorem K*. Let nu, z_0, r_0 be as in the Corollary, x in supp nu∩B(z_0,r_0/2), 0<r<=r_0/2. For r<=t<=r_0/2 Theorem K* gives fl_k(nu^{x,t})<omega, so m_{2t}(x)>=2^{k-eta}m_t(x). Iterate over t=r,2r,4r,... as long as t<=r_0/2; the last value 2t lies in (r_0/2,r_0], and m is nondecreasing in t:

    m_r(x)<=C(r/r_0)^{k-eta}m_{r_0}(x).

Now nu(B(x,r))<=2^{s+1}m_r(x), and since |x-z_0|<r_0/2

    m_{r_0}(x)<=C m_{r_0}(z_0)<=C[nu(B(z_0,r_0))+r_0^{s+1}int_{|y-z_0|>r_0}|y-z_0|^{-s-1}dnu]=C r_0^s(D+A)(z_0,r_0).

So D(x,r)=r^{-s}nu(B(x,r))<=C r^{-s}(r/r_0)^{k-eta}r_0^s(D+A)(z_0,r_0)=C(r/r_0)^{k-s-eta}(D+A)(z_0,r_0). QED

## 5. Lemma (pairs)

*Literal statement.* It holds for every function V on R^k: take a maximal family of disjoint balls B(c_i,2), c_i in R^k, i.e. rho_i=2. The balls B(c_i,5rho_i)=B(c_i,10) cover R^k, finitely many of them cover the segment [x,z]; go from x to z through consecutive balls which intersect on the segment: |V(x)-V(z)| is at most the sum of the oscillations of V on these balls.

*The version with content* is Lemma 3.6: the balls can be taken as the *defect balls* B_i=B(c_i,rho_i) of 3.5, i.e. c_i in supp lambda and rho_i=rho(c_i)<=2 is the first scale at which lambda is not omega_3-flat seen from c_i; V is the normalized potential (3.1), (3.2) (the linear term is chosen so that the gradient of V vanishes lambda-weakly); (p3) is the statement of the Lemma, and in addition osc_{5B_i}V<=C theta_i rho_i^alpha (p2), and all points outside the balls 5B_i are points of supp lambda at which V has derivative 0 (p1). For a potential with another linear term the version with defect balls is false (already for lambda=H^k), so the normalization belongs to the statement. PROVED in Section 3.5; it uses only Sections 2.1 and 3.1, 3.2.
(After Theorem 2 is proved there are no defect balls and V is constant on R^k.)

## Log
- Wed Dec 30 09:49:59 AM PST 2026: skeleton written.
- Wed Dec 30 10:44:37 AM PST 2026: all sections written; complete re-reading follows.
- Wed Dec 30 10:47:07 AM PST 2026: complete re-reading done, remarks and numerical checks added.
- Wed Dec 30 10:47:32 AM PST 2026: final version.
