Curated by Paata Ivanisvili

# Blind reconstruction: measures close to m-planes in every dimension d (statements S1, S2, S3)

Started 30 December 2026, 20:12 Pacific time; finished 20:40. Level: 1 (no level 2 request).
Input: blind_inputs/N045_manifolds_blind_L1.md (md5 41f04e13…) and, as allowed there, targets/riesz-square-function/constructor_A.md, targets/riesz-null-forms-integer/constructor_A.md, constructor_A4.md of the repository. Nothing else about this subject was opened.

## 0. Verdicts

| Claim | Verdict | Level | Where |
|---|---|---|---|
| S1 (square function, pairs that are not planar) | PROVED | 1 | §1 |
| S2 (bounded operator, H^s(supp mu) < oo), with mu(F)=0 for C^1 submanifolds | PROVED | 1 | §2 |
| S3 (rectifiability for integer n) | PROVED, with a published theorem (Mayboroda–Volberg) as the last step | 1 | §3 |

**Sources.** [I] = targets/riesz-square-function/constructor_A.md, [A] = targets/riesz-null-forms-integer/constructor_A.md, [A4] = constructor_A4.md there. **Ideas.** S1: the three-point form of [A] in R^d is localized in log-scale, mollified, and compared with its projection to the plane T of a planar pair, where (A3) in dimension m gives positivity; all errors are small multiples of the energy itself and are absorbed. S2: S1 is applied not to mu|_F but to mu smoothed at the scale dist(.,F). S3: a kernel of the form I_3B' changes only by the factor 1+O(eps) under projections that change the distances by the factor 1+O(eps).

## 1. Proof of S1

**1.0. Conventions.** (s,m) is positive with the kernel B, normalized by c_B = 2(s-1); 1 < s < m <= d. C depends only on s, m, d (and B). For distinct x,y,z in R^d: p=|x-y|, q=|x-z|, r=|y-z|, omega=(y-x)/p, omega'=(z-x)/q, B_x(y,z)=B(p^2,q^2,r^2); (A1), (A2) do not depend on the dimension. With beta(t,c)=B(e^t,e^{-t},2cosh t-2c) and rho(t,c)=(2cosh t-2c)^{1/2}

(1.1) B_x(y,z)=(pq)^{-s}beta(log(p/q),omega.omega'), rho(log(p/q),omega.omega')=r(pq)^{-1/2}, |beta|<=C rho^{1-s} for |t|<=1, |beta|<=Ce^{-|t|} for |t|>=1 ([A,(2.4)]).

mu is finite with growth Lambda (so it has no atoms), delta>0, W_delta = int int_delta^oo theta(x,r)^2(dr/r)dmu(x). W_delta<oo, since theta<=min(Lambda,mu(R^d)r^{-s}).

**1.1. Lemma.** (a) For every x: int int_{p,q>delta}(pq)^{-s}min(p/q,q/p)^{1/2}dmu(y)dmu(z) <= C int_delta^oo theta(x,r)^2dr/r. (b) For 0<a<=1/2 and gamma in {0,2}: int int int_{p>delta, r<=ap}p^{-s-1}r^{1-s}(r/p)^gamma dmu^3 <= C a^{1+gamma}W_delta + C Lambda^2mu(R^d).

*Proof.* (a) p^{-s}<=C int_p^{2p}R^{-s}dR/R, the same for q, and min(p/q,q/p)<=2min(R/R',R'/R) for R in (p,2p), R' in (q,2q). So the left side is <= C int int_{R,R'>delta}min(R/R',R'/R)^{1/2}theta(x,R)theta(x,R')(dR/R)(dR'/R'); use Schur's test. (b) Fix y and write p^{-s-1-gamma} and r^{1-s+gamma} in the same way as integrals over R in (p,2p), R' in (r,2r); then R'<=2aR. The integral over x, z is <= C int_delta^oo int_0^{2aR}(R'/R)^{1+gamma}theta(y,R)theta(y,R')(dR'/R')(dR/R). The part R'>=delta is <= Ca^{1+gamma}int_delta^oo theta(y,R)^2dR/R by Schur's test; the part R'<delta is <= C Lambda^2 int_delta^oo(delta/R)^{1+gamma}dR/R <= C Lambda^2. Integrate over y. QED

**1.2. The form and the transform.** int int int_{p,q>delta}|B_x|dmu^3<oo and

(1.2) |int int int_{p,q>delta}B_x(y,z)dmu(y)dmu(z)dmu(x) - 2(s-1)int|R^s_delta mu|^2dmu| <= C Lambda^2mu(R^d).

*Proof* ([I,5.2], [A,Section 7]; no positivity, any dimension). On U={p,q,r>delta}, which is symmetric, (A1) gives int_U B_x = (1/3)2(s-1)int_U p_s = 2(s-1)int_U K(x-y).K(x-z). On {p,q>delta, r<=delta}, p/q is in [1/2,2] and |B_x|<=Cp^{-s-1}r^{1-s}, |K.K|<=Cp^{-2s}; both integrals are <= C(Lambda delta)(Lambda/delta)mu(R^d). QED

**1.3. The mollified kernel.** Let X_m=R x S^{m-1} with dt dsigma. For 0<kappa<=1/8 let P_kappa(X,X')=j_kappa(t-t')h_kappa(|omega-omega'|^2) be a smooth symmetric Markov kernel >=0, supported in |t-t'|<kappa, |omega-omega'|<kappa, bounded by C kappa^{-m}. It commutes with translations in t and with O(m), so on e^{i tau t}Y_{lm'} it acts as a real number mu_l^kappa(tau), |mu_l^kappa|<=1, and mu_l^kappa(tau)->1 as kappa->0, uniformly for |tau|<=T, l fixed. Let beta^kappa = P_kappa beta P_kappa (composition of kernels on X_m). It depends only on t-t' and c=omega.omega'; so beta^kappa(t,c) is a function on R x [-1,1]. With C independent of kappa:

(b1) |beta^kappa|<=C rho^{1-s} for |t|<=1, |beta^kappa|<=Ce^{-|t|} for |t|>=1. (If rho>=8kappa, rho changes at most by a factor on the supports; if rho<8kappa, the mean of rho^{1-s} is <= C kappa^{-m}int_{dist<C kappa}dist^{1-s} = C kappa^{1-s}, as s-1<m.)
(b2) beta^kappa is bounded and Lipschitz in (t, arccos c) with a constant C_kappa. (Differentiate P_kappa(X_2,X') and use sup_X int|beta(X,X_2)|dX_2<oo.)
(b3) For every a>0: sup_{rho>=a}|beta^kappa-beta|e^{|t|/2} -> 0 as kappa->0. (beta is uniformly continuous on {rho>=a/2,|t|<=T+1}; for |t|>T use (1.1), (b1).)
(b4) For a finite measure N>=0 on X_m with compact support, int int beta^kappa dN dN = Sum_{l,m'}int b_l(tau)mu_l^kappa(tau)^2|N^_{lm'}(tau)|^2dtau >= 0, N^_{lm'}(tau)=int e^{-i tau t}Y_{lm'}dN. (P_kappa N has a bounded density with compact support; apply (A3).)

For y,z in R^d put B_x^kappa(y,z)=(pq)^{-s}beta^kappa(log(p/q),omega.omega'); (b1), (b2) hold on R x S^{d-1} too, because the angle is a Lipschitz function there.

**1.4. Lemma.** For every eta>0 there is kappa_1(eta) with int int int_{p,q>delta}|B_x-B_x^kappa|dmu^3 <= eta W_delta + C Lambda^2mu(R^d) for kappa<=kappa_1; C does not depend on eta.
*Proof.* On {rho<a}, a<=1/4: |log(p/q)|<=a, r<=2ap, |B_x|+|B_x^kappa|<=Cp^{-s-1}r^{1-s}; Lemma 1.1(b) with gamma=0 gives CaW_delta+C Lambda^2mu(R^d). On {rho>=a} use (b3) and Lemma 1.1(a). Choose a first, then kappa. QED

**1.5. Localization.** Let chi in C_c^oo(-1,1), chi>=0, int chi^2=1, L>=1, chi_u(t)=L^{-1/2}chi((t-u)/L). Then int chi_u(t)chi_u(t')du = g((t-t')/L) with 0<=g<=1, g(0)=1, g even and smooth, so 0<=1-g(t/L)<=C min(1,t^2/L^2). Put

(1.3) Q_x^u = int int_{p,q>delta}B_x^kappa(y,z)chi_u(log p)chi_u(log q)dmu(y)dmu(z).

Then for kappa<=kappa_1(eta), with C independent of eta, L, kappa,

(1.4) int dmu(x)int_R Q_x^u du <= 2(s-1)int|R^s_delta mu|^2dmu + C Lambda^2mu(R^d) + (eta+CL^{-2})W_delta.

*Proof.* The left side is int int int_{p,q>delta}B_x^kappa g(L^{-1}log(p/q))dmu^3. By (1.2) and 1.4 it is enough to bound CL^{-2}int int int|B_x^kappa|min(L^2,t^2), t=log(p/q). If |t|<=1 and r<=p/2: |t|<=rho<=Cr/p, and Lemma 1.1(b) with gamma=2 applies. If |t|<=1, r>p/2: |B_x^kappa|<=C(pq)^{-s}. If |t|>1: |B_x^kappa|t^2<=C(pq)^{-s}e^{-|t|/2}. In the last two cases use Lemma 1.1(a). QED

**1.6. Planar pairs.** (N_eps is a Borel set: mu({y in B(x,r):dist(y,x+T)>eps r}) is lower semicontinuous in (x,r,T), hence so is its minimum over the compact set of all T.) For x in supp mu, u in R let R=R_u=e^{u+L}; on the support of chi_u(log p): e^{-2L}R<p<R. So Q_x^u=0 if R<=delta. C_3 denotes constants that depend also on kappa, L. By (b2)

(1.5) |Q_x^u| <= C_3 theta(x,R_u)^2.

Let (x,R_u) be eps-planar with T, eps<=e^{-2L}/4, G={y in B(x,R):dist(y,x+T)<=eps R}, pi the orthogonal projection to x+T, identified with R^m, x=0. For y in G in the window |pi y-x|>=3p/4. Let N=N_{x,u} be the image of chi_u(log p)p^{-s}1_{p>delta}1_G dmu(y) on X_m under y -> (log|pi y-x|,(pi y-x)/|pi y-x|), and q_{x,u}=int int beta^kappa dNdN>=0, see (b4). The points outside G have mass <=eps mu(B(x,R)); for y in G, log p and the direction omega change by at most Ce^{2L}eps. With (b2)

(1.6) 0 <= q_{x,u} <= Q_x^u + C_3 eps theta(x,R_u)^2 if (x,R_u) is not in N_eps.

**1.7. Square functions.** Let P_l be the Gegenbauer polynomials for R^m, P_l(1)=1, Sum_{m'}Y_{lm'}(omega)Y_{lm'}(omega')=c_l P_l(omega.omega'), c_l>0. Let F_l be the set of all real phi in C_c^oo(0,oo), with int phi(t)t^{s-1}dt=0 if l != 1. For phi in F_l, a measure nu on R^d, y in R^d, t>0 put

(1.7) S_nu^{l,phi}(y,t)=t^{-2s}int int phi(|z-y|/t)phi(|z'-y|/t)P_l(angle)dnu(z)dnu(z'), P_l(angle)=P_l((z-y).(z'-y)/(|z-y||z'-y|)).

|S_nu(y,t)|<=C_phi theta_nu(y,jt)^2 if supp phi is in (1/j,j). *If nu is carried by an affine m-plane through y, then* c_l S_nu = Sum_{m'}|t^{-s}int phi(|z-y|/t)Y_{lm'}dnu|^2 >= 0. For N on X_m let S_t(N)=int int k(log t-a)k(log t-a')P_l(omega.omega')dN(a,omega)dN(a',omega'), k(w)=e^{-sw}phi(e^{-w}).

**Lemma.** Let phi be in F_l. There is C_phi, and for every eta>0 a number kappa_2(phi,eta)>0, such that for kappa<=kappa_2 and all finite N>=0 with compact support

(1.8) int_0^oo S_t(N)dt/t <= C_phi int int beta^kappa dNdN + eta int int e^{-|a-a'|}dNdN.

*Proof.* By Plancherel the left side is (2 pi c_l)^{-1}int|f(tau)|^2Sum_{m'}|N^_{lm'}|^2dtau, f(tau)=int phi(t)t^{s+i tau}dt/t. f decreases rapidly and f(0)=0 if l != 1; so by (A3) |f|^2<=C_phi b_l for all tau. Choose T with |f|^2<=eta'(1+tau^2)^{-1} for |tau|>=T, and kappa_2 with mu_l^kappa(tau)^2>=1/2 for |tau|<=T, kappa<=kappa_2. The part |tau|<=T is <= C_phi int b_l(mu_l^kappa)^2 Sum|N^|^2; use (b4). For the other part, int(1+tau^2)^{-1}Sum_{m'}|N^_{lm'}|^2dtau = pi c_l int int e^{-|a-a'|}P_l dNdN <= C_l int int e^{-|a-a'|}dNdN. QED

**1.8. Proposition.** Let Phi be a finite set of pairs (l,phi), phi in F_l, supp phi in (1/j,j) for all of them, and eta_*>0. There are C_Phi (independent of eta_*), eps_1 in (0,1) and C_5 (both depending on Phi, eta_*) such that for all eps<=eps_1, all mu, delta (f_+ = max(f,0)):

(1.9) Sum_Phi int int_{j delta}^oo S_mu^{l,phi}(x,r)_+(dr/r)dmu(x) <= C_Phi(int|R^s_delta mu|^2dmu+Lambda^2mu(R^d)) + eta_*W_delta + C_5(eps)int int_delta^oo 1_{N_eps}(x,r)theta(x,r)^2(dr/r)dmu(x).

*Proof.* Fix x in supp mu, U_x={u:(x,R_u) not in N_eps}, L>=1+log j. *Step 1: for u in U_x, r>=j delta,*

(1.10) chi_u(log r)^2 S_mu(x,r)_+ <= S_r(N_{x,u})+E, E=C_phi L^{-2}theta(x,jr)^2 1_{|log r-u|<=2L}+C_3(phi)eps theta(x,R_u)^2 1_{|log r-u|<=3L, R_u>delta}.

Indeed, S_r(N_{x,u}) is a double integral over y,z in G with p,q>delta; the condition p>delta is automatic, since |pi y-x|>r/j implies p>delta. Replacing pi y, pi z by y, z and G by the whole window costs the second term of E (as in 1.6; k and P_l are Lipschitz). Then chi_u(log p)chi_u(log q) may be replaced by chi_u(log r)^2: |log p-log r|<=log j and |chi_u'|<=CL^{-3/2} give an error C_phi L^{-2}theta(x,jr)^2. So |S_r(N_{x,u})-chi_u(log r)^2S_mu(x,r)|<=E, and S_r(N_{x,u})>=0 gives (1.10).
*Step 2.* Let w_x(r)=int_{U_x}chi_u(log r)^2du in [0,1]. Integrate (1.10) over r>=j delta and u in U_x and use (1.8), (1.6); note int int e^{-|a-a'|}dN_{x,u}dN_{x,u}<=C int int_{p,q>delta}(pq)^{-s}min(p/q,q/p)chi_u(log p)chi_u(log q)dmu dmu, and the integral of this over u is <= C int_delta^oo theta(x,r)^2dr/r by Lemma 1.1(a). For u not in U_x use (1.5) in the form 0<=Q_x^u+C_3theta(x,R_u)^2. We get, with I_x=int_delta^oo theta(x,r)^2dr/r,

int_{j delta}^oo w_x(r)S_mu(x,r)_+dr/r <= C_phi int_R Q_x^u du + C_3 int_delta^oo 1_{N_eps}theta(x,r)^2dr/r + (C eta + C_phi L^{-1}+C_3(phi)eps)I_x.

Integrate over dmu(x) and use (1.4).
*Step 3: w_x(r)<1/2.* Let L>=4||chi||_oo^2 log j. Then the u outside U_x with |u-log r|<=L and R_u>=jr have measure >=c>0, for these jr<=R_u<=re^{2L} and theta(x,R_u)>=e^{-2Ls}theta(x,jr). So S_mu(x,r)_+<=C_phi theta(x,jr)^2<=C(L,phi)int_{jr}^{re^{2L}}1_{N_eps}(x,R)theta(x,R)^2dR/R, and the integral over r>=j delta is <= C(L,phi)int_delta^oo 1_{N_eps}theta(x,R)^2dR/R.
*Step 4: choice.* S_+<=2w_xS_++1_{w_x<1/2}S_+. Choose first L (so that C_phi L^{-1}, C_phi L^{-2} are small compared with eta_*), then eta, then kappa<=min(kappa_1(eta),kappa_2(phi,eta)), then eps_1. QED
(No measurable choice of T is needed: after (1.8), (1.6) the plane does not occur any more.)

**1.9. Compactness.** For each l let F'_l be a countable subset of F_l such that every phi in F_l is a uniform limit of functions of F'_l with supports in one compact subset of (0,oo) ([I,6.2]); let (l_i,phi_i), i=1,2,..., enumerate all pairs with phi_i in F'_{l_i}. Here s is not an integer.

**Lemma.** For A>=1 there is an integer N=N(s,m,d,A)>=2 such that for every measure nu on R^d with (i) nu(B(0,1))=1, (ii) nu(B(0,R))<=AR^{s+1/2} for R>=1, (iii) nu(G)>=1/2 for some Borel G in B(0,1) with nu(B(y,t))<=At^{s-1/2} for y in G, 1/N<=t<=1:

(1.11) int_{B(0,N)}int_{1/N}^N [Sum_{i<=N}S_nu^{l_i,phi_i}(y,t)_+ + 1_{N_{1/N}(nu)}(y,t)theta_nu(y,t)^2](dt/t)dnu(y) >= 1/N.

*Proof.* Otherwise there are nu_k with (i)–(iii) for N=k and with the left side <1/k. By (ii) nu_k -> nu weakly for a subsequence, nu(closed B(0,1))>=1. 
*(a) supp nu lies in an affine m-plane.* Let y in supp nu, t>0, 0<h<t/4. For large k, nu_k(B(y,h))>=c>0; for y' in B(y,h), t' in [t,t+h] the ball B(y',t') contains B(y,h), so theta_{nu_k}(y',t')>=c'>0. As the integral of 1_{N_{1/k}}theta^2 tends to 0, there are y_k in B(y,h) in supp nu_k and t_k in [t,t+h] such that (y_k,t_k) is 1/k-planar for nu_k with a plane T_k. Pass to limits y_k->y', t_k->t', T_k->T'. If an open ball O has its closure in B(y',t') and outside y'+T', then nu(O)<=liminf nu_k(O)<=liminf nu_k(B(y_k,t_k))/k=0. So nu(B(y',t')\(y'+T'))=0. With h->0 (and a convergent subsequence of the planes) nu(B(y,t)\(y+T_t))=0 for some T_t. Let t->oo along a sequence with T_t->T: supp nu is contained in y+T.
*(b) nu is a rigid measure.* For fixed i, S_{nu_k}^{l_i,phi_i}->S_nu^{l_i,phi_i} uniformly on compact subsets of R^d x (0,oo). Hence S_nu^{l_i,phi_i}(y,t)_+=0 for y in supp nu, t>0. By (a) and 1.7, S_nu>=0 and int phi_i(|z-y|)Y_{l_i m'}((z-y)/|z-y|)dnu(z)=0 for all i, m', y in supp nu (spherical harmonics of the plane y+T = R^m); by density this holds for all phi in F_l, all l. By [I, Lemma 6.1] in R^m (1<s<m), nu=a delta_{y_0}, because s is not an integer; |y_0|<=1, a>=1.
*(c)* Let 0<h<1/4. For large k nu_k(B(0,1)\B(y_0,h))<1/2, so by (iii) there is y_k in G_k with |y_k-y_0|<h, and nu_k(B(y_0,h))<=nu_k(B(y_k,2h))<=A(2h)^{s-1/2}. So a<=A(2h)^{s-1/2} for all small h, a contradiction. QED

**1.10. End of the proof of S1.** As in [I,6.4] call (x,r), x in supp mu, r>=delta, *upper bad* if theta(x,t)>A_0(t/r)^{1/2}theta(x,r) for some t>=r; *lower bad* if mu{y in B(x,r): theta(y,t)>A_0(r/t)^{1/2}theta(x,r) for some t in [delta,r]}>mu(B(x,r))/2; *normal* otherwise. [I,6.4] proves (only growth and coverings are used) that with A_0=A_0(s,d) the bad pairs contribute at most W_delta/2 to W_delta.
Let N=N(s,m,d,A_0) be the integer of Lemma 1.9, Phi={(l_i,phi_i):i<=N}, j as in 1.8 for Phi, N_1=Nj. Let (x,r) be normal, r>=N_1 delta, nu(F)=mu(x+rF)/mu(B(x,r)). As in [I,6.4], (i)–(iii) hold with A=A_0. Moreover S_nu(y,t)=S_mu(x+ry,rt)/theta(x,r)^2, theta_nu(y,t)=theta(x+ry,rt)/theta(x,r), and (y,t) is in N_eps(nu) if and only if (x+ry,rt) is in N_eps(mu). So (1.11) gives

N^{-1}theta(x,r)^2 <= mu(B(x,r))^{-1}int_{B(x,Nr)}int_{r/N}^{Nr}[Sum_Phi S_mu(y,t)_+ + 1_{N_{1/N}}(y,t)theta(y,t)^2](dt/t)dmu(y), where t>=r/N>=j delta.

Integrate over all normal pairs with r>=N_1 delta; by int_{B(y,Nr)}dmu(x)/mu(B(x,r))<=C(d)N^d [I,(6.2)] and Fubini, with C_6=C_6(N,d),

(1.12) W_delta <= W_delta/2 + log(N_1)Lambda^2mu(R^d) + C_6 Sum_Phi int int_{j delta}^oo S_mu(y,t)_+(dt/t)dmu(y) + C_6 int int_delta^oo 1_{N_{1/N}}theta^2(dt/t)dmu.

Let eta_*=1/(4C_6), let eps_1, C_5 be as in Proposition 1.8 for Phi and eta_*, and **eps := min(eps_1,1/N)**. An eps-planar pair is 1/N-planar, so N_{1/N} is contained in N_eps. By (1.9) and (1.12)

W_delta <= (3/4)W_delta + C(int|R^s_delta mu|^2dmu+Lambda^2mu(R^d)) + C int int_{N_eps}theta(x,r)^2(dr/r)dmu(x).

W_delta<oo, so W_delta <= 4C(...). All constants and eps depend only on s, m, d. Let delta->0 along a sequence that realizes the liminf, and use monotone convergence. QED **Verdict S1: PROVED.**

*Remarks.* (1) No assumption on the pair (s,d) is used. (2) For d=m every pair is planar, and S1 is [A, Theorem 2(i)]. (3) The kernel need only satisfy (A1)–(A3); derivative bounds are not used. (4) If S1 holds for eps, it holds for every smaller number (N_eps grows). (5) *Order of the constants:* A_0(s,d); N, the finite family Phi and j; C_6; eta_*=1/(4C_6); L; eta; kappa; eps. None of them depends on mu, Lambda or delta.

## 2. Proof of S2

Let eps in (0,1) be *any* number for which the inequality of S1 holds, with the constant C_0 (for example the one of Section 1). s<m<=d. N_0 = norm of R^s_mu on L^2(mu).

**2.1. Reduction.** Suppose that the claim is false. Then int_0^1 1_{N_{eps/2}}(x,r)theta(x,r)^2dr/r<oo on a subset of supp mu of positive measure, so there are A_1<oo and a compact F in supp mu with mu(F)>0 and

(2.1) int_0^1 1_{N_{eps/2}(mu)}(x,r)theta_mu(x,r)^2dr/r <= A_1 for all x in F.

*Why mu|_F is not used:* for x in F the ratio mu(F cap B(x,r))/mu(B(x,r)) tends to 1 for almost all x, but without any uniformity, and the pairs where it is small are not controlled. Instead mu is smoothed off F at the scale dist(.,F).

**2.2. The measure nu.** Let 0<a<=min(eps/8,1/20) (fixed in 2.6; it depends on s,d,eps,C_0 only), c_1=a/8, K=8/a, 0<delta<1, D(y)=dist(y,F), l(y)=c_1max(delta,D(y)) (Lipschitz with constant c_1), and let nu=nu_delta be the measure obtained by replacing the mass of mu at y by the uniform distribution on B(y,l(y)): int f dnu=int int_{|v|<1}f(y+l(y)v)dv/|B(0,1)| dmu(y). C_a denotes constants that depend on s,d,a, not on delta. If |z-y|<l(y), then l(y)/l(z) is in [1/2,2]. So nu has near z a density <= C l(z)^{s-d}Lambda, and with rho(z)=max(delta,D(z)), l(z)=c_1rho(z):

(2.2) theta_nu(z,r)<=C Lambda min(1,(r/l(z))^{d-s}); in particular nu has growth C Lambda, ||nu||=mu(R^d), and W(nu):=int int_0^oo theta_nu^2(dr/r)dnu<oo.

(For r>=l(z) the points y that contribute to nu(B(z,r)) lie in B(z,4r).)

**2.3. Riesz transform of nu.** *lim_{h->0}int|R^s_h nu|^2dnu <= C_a(N_0^2+Lambda^2)mu(R^d).* As nu has a bounded integrable density, R^s_h nu -> R^s nu uniformly. Let y_0 in supp mu, l_0=l(y_0), |z-y_0|<l_0. The mean of K(z-y-l(y)v) over |v|<1 is O(l(y)^{-s}), and if |y-y_0|>10l_0 (then l(y)<=l_0+c_1|y-y_0|<=|y-y_0|/5) it differs from K(y_0-y) by O((l_0+l(y))|y-y_0|^{-s-1}). If |y-y_0|<=10l_0, then l(y)>=l_0/2. Hence

|R^s nu(z)| <= |R^s_{10l_0}mu(y_0)| + C Lambda + CH(y_0), H(y_0)=int_{|y-y_0|>10l(y_0)}D(y)|y-y_0|^{-s-1}dmu(y).

By the Cotlar inequality of Nazarov, Treil and Volberg (Int. Math. Res. Not. 1998, 463–487) the maximal operator sup_h|R^s_h(f mu)| is bounded on L^2(mu) with norm C(N_0+Lambda); apply it to f=1. For H use duality: let g>=0 be in L^2(mu). If |y-y_0|>10l(y_0)>=10c_1D(y_0)>=10c_1(D(y)-|y-y_0|), then |y-y_0|>=5c_1D(y). So
int Hg dmu <= int D(y)int_{|y-y_0|>=5c_1D(y)}|y-y_0|^{-s-1}g(y_0)dmu(y_0)dmu(y) <= C_a Lambda int M_mu g dmu <= C_a Lambda mu(R^d)^{1/2}||g||_2,
M_mu the centred maximal operator, bounded on L^2(mu) (Besicovitch); used: r^{-s}int_{B(y,r)}g dmu<=Lambda M_mu g(y) for y in supp mu. So ||H||_{L^2(mu)}^2<=C_a Lambda^2mu(R^d). QED

**2.4. Comparison of balls.** Let z be in supp nu, r>K rho(z), x in F with |z-x|=D(z)<=r/K. If B(y,l(y)) meets B(z,r), then |y-x|<r+l(y)+r/K and l(y)<=c_1(delta+|y-x|), so |y-x|<3r/2, l(y)<=2c_1r and |y-x|<(1+a)r. If |y-x|<(1-a)r, then B(y,l(y)) lies in B(z,r). In the same way for radii r'>=r. Hence

(2.3) mu(B(x,(1-a)r)) <= nu(B(z,r)) <= mu(B(x,(1+a)r)), mu(B(x,r')) <= nu(B(z,(1+a)r')) for r'>=r.

*Claim: if (x,(1+a)r) is not in N_{eps/2}(mu) and mu(B(x,(1+a)r))<=2mu(B(x,(1-a)r)), then (z,r) is not in N_eps(nu).* Let T belong to (x,(1+a)r). A point of B(z,r) at distance >eps r from z+T comes from a point y in B(x,(1+a)r) with dist(y,x+T)>eps r-2c_1r-r/K>=(eps/2)(1+a)r (by the choice of a). So the nu-mass of these points is <= (eps/2)mu(B(x,(1+a)r)) <= eps mu(B(x,(1-a)r)) <= eps nu(B(z,r)). QED

**2.5. Lemma (jumps).** Let M:(0,oo)->[0,oo) be non-decreasing, 0<a<=1/20, J={r: M((1+a)r)>2M((1-a)r)}, R_0>0. Then int_{J, r>=R_0}M((1+a)r)^2r^{-2s}dr/r <= C(s)a int_{R_0}^oo M(r)^2r^{-2s}dr/r.
*Proof.* Let I=[b,2b), b=2^kR_0, J'=J cap I. Choose r_1 in J' with r_1>=(1-a)sup J', and, as long as the set is not empty, r_{i+1} in J' cap (0,r_i(1-a)/(1+a)] with r_{i+1}>=(1-a)sup of this set. The process ends, and every r in J' lies in one of the intervals (r_i(1-a)/(1+a),r_i/(1-a)], of logarithmic length <=4a, as a point that was still available in the i-th step. For such r: M((1+a)r)<=M(4b) if i=1, and (1+a)r<=(1-a)r_{i-1} if i>=2. As r_{i-1} is in J, M((1-a)r_{i-1})<M((1+a)r_{i-1})/2. By induction M((1+a)r)<=2^{1-i}M(4b) for available r in the i-th step. So int_{J'}M((1+a)r)^2dr/r<=Ca M(4b)^2, and b^{-2s}M(4b)^2<=C int_{4b}^{8b}M^2r^{-2s}dr/r. Sum over k. QED

**2.6. End of the proof.** *Pairs with r<=K rho(z):* by (2.2) int_0^{K rho(z)}theta_nu(z,r)^2dr/r<=C_a Lambda^2. *Pairs with r>K rho(z) in N_eps(nu):* by 2.4 either (x,(1+a)r) is in N_{eps/2}(mu), or r is in J for M(r)=mu(B(x,r)). By (2.3) theta_nu(z,r)<=2^s theta_mu(x,(1+a)r). The first kind contributes for fixed z at most CA_1+C int_{1/2}^oo(mu(R^d)r^{-s})^2dr/r=:A_2, by (2.1), since x is in F. The second kind contributes, by 2.5 and (2.3), at most Ca int_0^oo theta_nu(z,r)^2dr/r. So

int int_{N_eps(nu)}theta_nu^2(dr/r)dnu <= (C_a Lambda^2+A_2)mu(R^d)+C_7a W(nu), C_7=C_7(s,d).
S1 for nu (growth C Lambda), (2.2) and 2.3 give W(nu) <= C_0[C_a(N_0^2+Lambda^2)+A_2]mu(R^d)+C_0C_7a W(nu). Choose a with C_0C_7a<=1/2. As W(nu)<oo,

(2.4) W(nu_delta) <= A_3 with A_3 independent of delta.

Let y_0 be in F and |z-y_0|<l(y_0)=c_1delta (this part of nu has the mass mu(F)). For r>=K delta: if |y-y_0|<r, then l(y)<=c_1max(delta,r)<=c_1r, so B(y,l(y)) lies in B(z,(1+a)r) and mu(B(y_0,r))<=nu(B(z,(1+a)r)). By (2.4) int_F int_{K delta}^oo theta_mu(y_0,r)^2(dr/r)dmu(y_0) <= CA_3. Let delta->0:

int_F int_0^oo theta_mu(x,r)^2(dr/r)dmu(x)<oo.

So for mu-almost every x in F mu(B(x,r))=o(r^s) as r->0 ([I,6.7]: int_r^{2r}theta_mu(x,t)^2dt/t>=c theta_mu(x,r)^2). By the density theorem [Mattila 1995, Theorem 6.9(1)] and H^s(F)<=H^s(supp mu)<oo we get mu(F)=0. This contradicts mu(F)>0. So the integral over (0,1) is infinite for mu-almost every x. QED

**2.7. Submanifolds.** Let F be a C^1 submanifold of dimension k<=s+15 (if s>d, growth alone gives mu=0; so let s<d). F is a countable union of pieces, each of which is a graph over a ball in one of its tangent spaces; so let F be such a piece. Let m=k if k>s, and let m be the smallest integer >s if k<s. Then m<=d, m-s<=15 and (s,m) is positive. Let eps belong to s,m,d. For mu-almost every x in F cap supp mu, mu(B(x,r)\F)/mu(B(x,r))->0 (r->0) by the differentiation theorem for Radon measures. Let T contain the tangent space T_xF. As F is a C^1 graph near x, dist(y,x+T)<=o(r) for y in F cap B(x,r). So (x,r) is eps/2-planar for 0<r<r_x and int_0^1 1_{N_{eps/2}}theta^2dr/r<=Lambda^2 log(1/r_x)<oo. By the first part these x form a null set: mu(F)=0. QED **Verdict S2: PROVED** (for every eps that is admissible in S1; published theorem used: the Cotlar inequality of Nazarov–Treil–Volberg).

## 3. Proof of S3

**3.1. Kernels that are stable under projections.** Let n>=2 and k>n be integers, k-n<=15. The pair (n+3,k+3) has the same codimension k-n, so it is positive; let B' be its kernel, of order s'=n+3. By [A, Theorem 3(ii), Lemmas 3.3, 3.4] with j=3, **B:=I_3B' is a kernel for the pair (n,k)**: it satisfies (A1), (A2) and (A3)_k.

**Lemma.** Let x,y,z be distinct points of R^d, pi an orthogonal projection onto an affine subspace through x, x, pi y, pi z distinct, and (P,Q,R), (P',Q',R') the squared distances for (x,y,z), (x,pi y,pi z). If P'>=(1-eps)P, Q'>=(1-eps)Q, R'>=(1-eps)R, 0<=eps<=1/2, then |B(P',Q',R')-B(P,Q,R)| <= C eps M^{-n-1}mu^{1-n} (M, mu: largest and smallest distance for x,y,z).

*Proof.* By [A,(3.1)] with j=3, I_3G(p)=c int_Omega G(p+w)dw, c>0, where Omega is the open cone of all w=(a,b,g) for which a^{1/2},b^{1/2},g^{1/2} are the sides of a non-degenerate triangle. Under w -> [[a,(a+b-g)/2],[(a+b-g)/2,b]] Omega corresponds to the cone of positive definite 2x2 matrices, so Omega is convex and Omega+closure(Omega) lies in Omega. Let p=(P,Q,R), p'=(P',Q',R'). By Pythagoras h:=p-p' consists of the squared distances of the points 0, (y-x)-(pi y-x), (z-x)-(pi z-x); so h is in the closure of Omega. Hence I_3G(p)=c int_{h+Omega}G(p'+w)dw with h+Omega contained in Omega, and

|B(p')-B(p)| <= c int_{Omega\(h+Omega)}|B'(p'+w)|dw.

Let M', mu' belong to p'. As in the proof of [A, Lemma 3.2], (A2) for B' gives |B'(p'+w)|<=C G_0(w) for w in Omega, with G_0(a,b,g)=(M'^2+a)^{-(n+4)/2}(R'+g)^{-(n+2)/2}+(M'^2+a)^{-(n+4)/2}(Q'+b)^{-(n+2)/2}+(M'^2+b)^{-(n+4)/2}(P'+a)^{-(n+2)/2}. [The largest squared distance for p'+w is >=(M'^2+a)/2 and >=(M'^2+b)/2, and the smallest one is one of P'+a, Q'+b, R'+g.] So |B(p')-B(p)|<=C[int_Omega G_0(w)dw-int_Omega G_0(w+h)dw]. By [A,(3.3)] with J=3 these integrals are explicit: the first term of G_0 gives

C{M'^{-n-1}R'^{-(n-1)/2}-(M'^2+P-P')^{-(n+1)/2}(R'+R-R')^{-(n-1)/2}},

and the others are similar (n+4>3, n+2>3). Since P-P'<=eps P<=2eps P'<=2eps M'^2, and R-R'<=2eps R', etc., the braces are <= C eps M'^{-n-1}R'^{-(n-1)/2}<=C eps M'^{-n-1}mu'^{1-n}, and M', mu' are comparable with M, mu. QED

**3.2. Reduction to one graph.** It is enough to show that E cap F is n-rectifiable for each of the countably many submanifolds F, k=dim F<=n+15. If k<n, H^n(F)=0; if k=n, F itself is a C^1 manifold of dimension n. Let n<k<=n+15. F is a countable union of pieces, so let F be a bounded piece with: diam F<=r_0<=1, and with T_x=T_xF and pi_x the orthogonal projection to x+T_x, for all x,y,z in F

(3.1) |(y-z)-(pi_x y-pi_x z)| <= C_F max(|x-y|,|x-z|)^alpha |y-z| <= |y-z|/10.

(In a neighbourhood of a point F is a graph over each of its tangent spaces x+T_x, of a map with derivative 0 at x and derivative O(dist^alpha) near x, with uniform constants. This is the only place where C^{1,alpha} is used.) Let E_1 be a compact subset of E cap F with H^n(E_1)>0 and mu=H^n|_{E_1}. mu is finite, has no atoms, R^n_mu is bounded on L^2(mu) with a norm N_0 (restriction), and by [I,6.5] (only the antisymmetry of the kernel and n>1 are used) mu has growth Lambda<=2^nN_0. It is enough to show that H^n-almost all of E_1 is n-rectifiable (E cap F is exhausted by such sets up to a null set).

**3.3. The form.** Let B=I_3B' be the kernel of 3.1 for (n,k), c_B=2(n-1), 0<delta<1. By (1.2) (which uses only (A1), (A2))

(3.2) int dmu(x)int int_{p,q>delta}B_x(y,z)dmu dmu <= 2(n-1)int|R^n_delta mu|^2dmu+C Lambda^2mu(R^d) <= C(N_0^2+Lambda^2)mu(R^d).

For x in E_1 let nu_{x,delta} be the image of mu|_{|y-x|>delta} under pi_x, a measure on x+T_x=R^k. By (3.1) pi_x is bi-Lipschitz on F, so nu_{x,delta} has growth C Lambda, and it vanishes on B(x,delta/2). Let Q'_x(delta)=int int B_x dnu_{x,delta}dnu_{x,delta}=int int_{p,q>delta}B_x(pi_x y,pi_x z)dmu(y)dmu(z). By (3.1) the hypotheses of Lemma 3.1 hold for x,y,z in F with eps=C M^{2alpha} (P-P'=|(y-x)-(pi_x y-x)|^2, etc.). So

int|Q'_x(delta)-int int_{p,q>delta}B_xdmu dmu|dmu(x) <= C int int int M^{2alpha}M^{-n-1}mu_*^{1-n}dmu^3 <= C Lambda^2 mu(R^d),

mu_* the smallest distance: for fixed M in (2^{-i-1},2^{-i}] the triple integral is <= C Lambda^2 mu(R^d)2^{-2alpha i} (fix one of the two points at the distance mu_*; integrate first over the other one, int_{|y-z|<=t}|y-z|^{1-n}dmu(z)<=C Lambda t, then over the third point), and the sum over i>=0 converges. **For integer n this summation over the scales replaces the absorption of errors in Section 1.** Hence

(3.3) int Q'_x(delta)dmu(x) <= C(N_0^2+Lambda^2)mu(R^d), uniformly in delta.

**3.4. The square function.** Let Phi_0 in C_c^oo([0,oo)) be the bump of [I,6.8] (=1 on [0,1), support in [0,2), non-increasing), psi(u)=u Phi_0(|u|), and for a measure nu

V_t nu(x)=t^{-n}int psi((y-x)/t)dnu(y), S(nu)(x)^2=int_0^oo|V_t nu(x)|^2dt/t.

(n,k) is positive with the kernel B, nu_{x,delta} is a finite measure with growth on R^k that vanishes near x, and the components of psi, as a function on R^k, are of the form phi(|u|)Y(u/|u|) with deg Y=1. So [I,(5.4), (5.5)] (valid for positive pairs by [A, Theorem 2]) give

int_0^oo|V_t nu_{x,delta}(x)|^2dt/t <= C Q'_x(delta) for every x in E_1.

As delta->0, V_t nu_{x,delta}(x)->V_t(pi_{x*}mu)(x) for every t>0. By Fatou's lemma and (3.3), int int_0^oo|V_t(pi_{x*}mu)(x)|^2(dt/t)dmu(x)<=C(N_0^2+Lambda^2)mu(R^d). By (3.1) with z=x, |psi((y-x)/t)-psi((pi_x y-x)/t)|<=C_F'|y-x|^{1+alpha}/t for |y-x|<=3t, and both terms vanish for |y-x|>3t. So

|V_t mu(x)-V_t(pi_{x*}mu)(x)| <= C_F' t^alpha Lambda for t<=1, <= C mu(R^d)t^{-n-1} for t>=1,

which is square integrable with respect to dt/t. Hence int S(mu)^2dmu<oo; in particular **S(mu)(x)<oo for mu-almost every x**, where S is formed in R^d with the usual kernel (y-x)t^{-n-1}Phi_0(|y-x|/t).

**3.5. End of the proof.** supp mu is contained in E_1, so H^n(supp mu)<oo. The theorem of Mayboroda and Volberg (C. R. Math. Acad. Sci. Paris 347 (2009), 1051–1056, in the form quoted in [I,8.3] from Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), Section 1.6) says: *if mu is finite, H^s(supp mu)<oo and S(mu)<oo mu-a.e., then s is an integer and supp mu is s-rectifiable.* So E_1 is n-rectifiable up to an H^n-null set. QED

*Second route for 3.5* (as in [I,8.2, 8.3]): the theorem of Jaye–Nazarov–Tolsa [Theorem 3.2 there] turns int S(mu)^2dmu<oo and growth into int int beta_{mu,2}(x,r)^2 mu(B(x,r))r^{-n}(dr/r)dmu<oo, and Azzam–Tolsa (Geom. Funct. Anal. 25 (2015), Theorem 7.1 with p=1) gives rectifiability, because 0<limsup mu(B(x,r))r^{-n}<oo mu-a.e. (Erratum 3 of [I] mentions a variant that needs only Theorem 1.1 there.)

**Verdict S3: PROVED**, given the theorem of Mayboroda–Volberg (or Jaye–Nazarov–Tolsa and Azzam–Tolsa), that is, the same published last step as in [I, Theorem 5(b)].

## 4. What is used, checks, remarks

**Allowed facts used.** Positivity of (s,m) (S1, S2) and of (n+3,k+3), k-n<=15 (S3); [A, Theorem 3(ii), Lemmas 3.2–3.4, (3.1), (3.3), Section 7]; [I, (5.2)–(5.5), 6.1, 6.2, 6.4, 6.5, 6.7]. [A4] is used only through the list of positive pairs.
**Published theorems used.** S1: none beyond [I], [A]. S2: Cotlar inequality of Nazarov–Treil–Volberg; Besicovitch's covering theorem (maximal operator, differentiation); density theorem [Mattila 1995, 6.9]. S3: Mayboroda–Volberg 2009 (or Jaye–Nazarov–Tolsa 2018 and Azzam–Tolsa 2015). They are quoted, not checked here.

**Check (floating point, not used in the proofs).** Lemma 3.1 for n=2, B' = the kernel of order 5 of [I], B=I_3B' computed by quadrature: |B(p')-B(p)|/(eps M^{-3}mu^{-1}) stays bounded (at most 461) and converges as mu/M -> 0, for mu/M from 1 to 0.01, eps = 0.1, 0.01, 0.001 and several directions; B M^3 mu itself is between 24 and 73.

**Remarks.** (1) S2 holds for every eps for which S1 holds; the factor 1/2 in N_{eps/2} is used in the Claim of 2.4. (2) In S3 the exponent alpha may depend on the submanifold; what is needed is int_0^1 omega(r)^2dr/r<oo for the modulus of continuity omega of the tangent spaces. (3) S1 cannot give S3: for integer s the energy of n-planes is infinite, so errors cannot be absorbed; they are summed over the scales instead. (4) A direct restriction of mu to F in S2 (instead of the smoothing of 2.2) leaves the pairs with mu(F cap B(x,r))<mu(B(x,r))/2 uncontrolled; a text that restricts mu to F has to treat these pairs.
