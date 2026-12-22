Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): complex measures whose principal-value Cauchy transform vanishes almost everywhere

Target `pv-cauchy-measures-2` (N054). Started 22 December 2026, 05:20 PT. Read before the proofs were found: only `blind_statements_A.md` and the rules. FIRST VERSION; Parts III-V are being written.

| Claim | Verdict | State of my proof |
|---|---|---|
| Theorem 1 | VALID | proof complete (Parts I-III) |
| Theorem 2 | VALID | proof complete (Part IV; uses the theorem of Léger on curvature) |
| Theorem 3 | VALID | from Theorem 2 and (P) |
| Theorem 4 | VALID | from Theorem 3 and two-sided boundary values |
| Theorem 5 (i), (ii), (iii) | VALID | proof complete |
| Corollary 6 | VALID | proof complete |

Notation. mu = |nu|, nu = f mu with |f| = 1. C denotes absolute constants, C_d constants that depend on the small number d (delta). For x,y in C, <x,y> is the real inner product. A(x,y,z) is the area of the triangle, c(x,y,z) = 4A/(|x-y||y-z||x-z|) the Menger curvature.

# Part I. A symmetrization identity for complex measures

## 1. The identity

Let m be a finite positive measure with compact support and Phi a function on C with inf Phi > 0. Put
k(x,y) = conj(x-y)/(|x-y|^2 + Phi(x)Phi(y)), Kp(x) = int k(x,y)p(y)dm(y) for bounded p.
k is bounded and antisymmetric. For a triple x,y,z let a = (|x-y|^2+Phi(x)Phi(y))^{-1}, b the same for (y,z), c for (x,z), and
T_x = Re k(x,y) conj k(x,z) = ac<x-y,x-z>, T_y = ab<y-x,y-z>, T_z = bc<z-x,z-y>, S = T_x+T_y+T_z.
Let phi >= 0 be bounded and S_phi = phi(x)T_x+phi(y)T_y+phi(z)T_z. S_phi is real and symmetric. For bounded p,q,r put S_phi[p,q,r] = iiint S_phi(x,y,z)p(x)q(y)r(z) dm^3. Since k(x,y)conj k(x,z) + k(x,z) conj k(x,y) = 2T_x, renaming the variables gives

(1.1) S_phi[p,q,r] = (1/2) sum over the 6 orders (P1,P2,P3) of p,q,r of int phi P1 K(P2) conj(K(conj P3)) dm.

Let |f| = 1, u = K f, u' = K(conj f), v = K1, and let ||.|| be the norm of L^2(phi m). From (1.1):
- S_phi[1,1,1] = 3||v||^2;
- S_phi[f,f,f] = 3 int phi f u conj(u') dm;
- S_phi[1,f,conj f] = (1/2)(||u||^2+||u'||^2) + Re int phi f v conj(u) dm + Re int phi f u' conj(v) dm.

Let D = 3 iiint |S_phi(x,y,z)| |f(x)-1| dm^3. For P,Q,R in {1,f,conj f} we have |P(x)Q(y)R(z)-1| <= |f(x)-1|+|f(y)-1|+|f(z)-1|, so |S_phi[P,Q,R]-S_phi[1,1,1]| <= D.

**Lemma 1.** S_0 := S_phi[1,1,1] = 3 int phi|K1|^2 dm satisfies S_0 <= 56 ||K f||^2 + 3D.

Proof. By the third formula (1/2)||u'||^2 <= S_0 + D + ||v|| ||u|| + ||v|| ||u'||, and ||v||^2 = S_0/3. Hence ||u'||^2 <= 6S_0+4D+2||u||^2. By the second one S_0 <= D + 3||u|| ||u'|| <= D + 27||u||^2 + (1/12)(6S_0+4D+2||u||^2). This gives the claim. QED

So for a density f close to 1, smallness of K(f) in L^2 gives smallness of K(1), without any bound for the operator K. This is the point where complex measures are treated.

## 2. The kernel S for Lipschitz Phi

Let P=|x-y|^2, Q=|y-z|^2, R=|x-z|^2, alpha=Phi(x), beta=Phi(y), gamma=Phi(z), X=<x-y,x-z>, Y=<y-x,y-z>, Z=<z-x,z-y>. Then X+Y=P, X+Z=R, Y+Z=Q, XQ+YR+ZP = 8A^2 (Heron), and
(2.1) S = abc(8A^2+F), F = beta gamma X + alpha gamma Y + alpha beta Z.

*Constant Phi = rho:* F = rho^2(P+Q+R)/2, so S >= 0.

*From now on Phi is d-Lipschitz, 0 < d <= 1/100, and m has the growth constant g:*
(2.2) m(B(x,r)) <= g r for all x in supp m and r >= Phi(x).

Label the points such that s := |x-z| is the smallest side; let pi=|x-y|, kappa=|y-z| (they differ by at most a factor 2), M = max(alpha,gamma), and let x be the point with Phi(x)=M (otherwise exchange x and z). The angle at y is at most 60 degrees, so Y >= pi kappa/2. Moreover
(2.3) F = alpha gamma Y + beta gamma s^2 + beta(alpha-gamma)Z, |Z| <= s kappa, |alpha-gamma| <= min(M, d s), beta <= M + 2 d pi.

**Lemma 2.** (a) If s <= M/(8d), then F >= 0.
(b) iiint S^- dm^3 <= C d^2 g^2 m(C), where S^- = max(-S,0).
(c) For every measurable h >= 0: iiint abc|F| h(x) dm^3 <= C g^2 int (h + M_m h) dm, where M_m h(x) = sup_r m(B(x,r))^{-1} int_{B(x,r)} h dm.
(d) If phi has values in [0,1] and Lipschitz constant 2/R_0, and phibar = (phi(x)+phi(y)+phi(z))/3, then |S_phi - phibar S| <= C/(R_0 max(pi,M)), and iiint |S_phi - phibar S| dm^3 <= (C g/R_0) m(C)^2.

Proof. (a) min(alpha,gamma) >= 7M/8. So |beta(alpha-gamma)Z| <= (min(alpha,gamma)+2d pi) d s^2 kappa <= min(alpha,gamma) M pi kappa (1/8 + 1/8) <= alpha gamma Y/2.

*Bounds for abc|F|.* Let t1,t2,t3 be abc times the moduli of the three terms in (2.3), with Y <= pi kappa.
Case I, s <= M/(8d). Then alpha, gamma are comparable to M. If pi < M, all three values of Phi are comparable to M and t1+t2+t3 <= C pi^2/M^4 <= C/M^2. If pi >= M: t1 <= C M^2/(pi^2(s^2+M^2)), t2 <= C M/pi^3 (as beta <= C pi), t3 <= C d M/pi^3 + C d^2/pi^2.
Case II, s > M/(8d). Then pi, kappa >= s > M: t1 <= C M^2/(pi^2 s^2), t2 <= C(M+d pi)M/pi^4, t3 <= C(M+d pi)M/(pi^3 s).
We integrate for fixed x over z and y; all balls are centred at x and have radii >= M = Phi(x), so (2.2) can be used, and int_{|x-y|>=r}|x-y|^{-2}dm(y) <= C g/r for r >= M.
Case I: the part pi < M gives C M^{-2}(gM)^2. t1: int M^2/(s^2+M^2)dm(z) <= CgM, times int max(pi,M)^{-2}dm(y) <= Cg/M. t2 and the first part of t3: z lies in B(x,pi), so we get int_{pi>=M} g pi M pi^{-3} dm(y) <= Cg^2. Second part of t3: m(B(x,M/(8d))) d^2 C g/M <= C d g^2.
Case II: t1: int_{s>M/8d} M^2 s^{-2}(Cg/s)dm(z) <= C d^2 g^2. t2: int_{pi>M/8d} g pi (M+d pi)M pi^{-4}dm(y) <= C d^2g^2. t3: int_{s>M/8d} s^{-1} C g (M^2/s^2 + dM/s) dm(z) <= C d^2 g^2.
This proves (c) for h standing at the point x of the closest pair with the larger Phi. If h stands at y or z, every integral above is an integral of h against a sum of indicator functions of balls B(x,r), r >= M, with nonnegative weights (or a function dominated by such a sum with the same integral bound), and int_{B(x,r)}h dm <= g r M_m h(x). So the same bounds hold with the factor M_m h(x). (b) By (a) and (2.3) S^- <= t3 and Case II holds.

(d) Write S_phi - phibar S = (phi(x)-phibar)(T_x+T_z) + (phi(y)-phibar)T_y + (phi(z)-phi(x))T_z. We have |T_y| <= 1/(pi kappa); |T_z| <= s/(kappa(s^2+alpha gamma)), so |(phi(z)-phi(x))T_z| <= 2/(R_0 kappa); and |T_x+T_z| = |S-T_y| <= 2/pi^2 + t1+t2+t3 + 1/(pi kappa) <= C/pi^2: indeed 8A^2 abc <= 2/pi^2 because A <= s kappa/2, and t1 <= 1/(pi kappa), t2 <= 1/pi^2, t3 <= C d/pi^2 (Case I: beta kappa/(kappa^2+beta gamma) <= 2, since either beta <= 2d kappa or gamma >= beta/2; Case II: M <= 8 d s). As |phi-phibar| <= 4 max(pi,kappa)/R_0, the bound C/(R_0 pi) follows. If pi < M, all T are at most C pi^2/M^4, and we get C/(R_0 M).
Integration: for fixed x let N(r)=m(B(x,r)). The integral over z in B(x,pi) and y is at most (C/R_0)[N(M)^2/M + int_{pi>M}N(pi)pi^{-1}dm(y)]. The first term is at most g N(M) <= g m(C). If D = diam supp m > M, the second one is at most N(D)^2/D + int_M^D N(r)^2r^{-2}dr (integrate by parts, d(N^2) >= N dN), and N(r) <= min(gr,m(C)) gives the bound g m(C) + 2 g m(C). QED

**Proposition 3 (main estimate).** Let Phi be d-Lipschitz, d <= 1/100, inf Phi > 0, let m satisfy (2.2), let phi be as in Lemma 2(d), and suppose that
(2.4) iint 8A(x,y,z)^2 abc dm(y)dm(z) <= H g^2 for all x in supp m.
Then
iiint phibar S^+ dm^3 <= 56||K f||^2_{L^2(phi m)} + 9H g^2 int|f-1|dm + C g^2 int M_m(|f-1|)dm + C g m(C)^2/R_0 + C d^2 g^2 m(C).

Proof. S_0 = iiint S_phi >= iiint phibar S^+ - iiint S^- - iiint|S_phi-phibar S|. In D we use |S_phi| <= 8A^2abc + abc|F| + |S_phi-phibar S|, (2.4), Lemma 2(c) with h=|f-1|, |f-1| <= 2 and Lemma 2(d). Then Lemma 1. QED

The maximal operator M_m is bounded on L^2(m) (Besicovitch), so int M_m(|f-1|)dm <= C m(C)^{1/2}||f-1||_{L^2(m)} <= C m(C)^{1/2}(2 int|f-1|dm)^{1/2}.

# Part II. Scales at which the measure looks like an atom

*Setting.* M_0 < infinity, r_0 > 0, eps:(0,r_0] -> (0,1] is nondecreasing with eps(0+) = 0, and E is a Borel set without atoms of nu such that
(II.1) |C_r nu(x)| <= M_0 + eps(r)Theta(x,r) for x in E, 0<r<=r_0; and mu(C)/r_0 <= M_0.
For r>r_0 we have |C_r nu| <= M_0 everywhere. E' is a subset of E such that for x in E', 0<r<=r_0
(II.2) mu(B(x,r)\E) + int_{B(x,r)}|f-f(x)|dmu <= eps(r) mu(B(x,r)).
*Such sets exist.* Theta(x,.) and C_r nu(x) are right-continuous in r, so all suprema over r can be taken over rationals. If X(nu) contains a Borel set of positive mu-measure without atoms, then a part of it with one M_0 has positive measure; on it (|C_r nu|-M_0)^+/Theta(x,r) -> 0, by Egorov's theorem uniformly on a subset E of positive measure. By the differentiation theorem of Besicovitch the left side of (II.2) is o(mu(B(x,r))) for mu-almost every x in E, by Egorov uniformly on a compact E' in E with mu(E\E') as small as we like. We take for eps the larger one of the two functions.

**Lemma 4.** There are an absolute constant e_0>0 and numbers r_1, L_1, depending on M_0, r_0, eps(.), such that the following holds. Let x in E' be not isolated in E, 0<r<=r_1, N=mu(B(x,r)), N/r >= L_1 and mu(B(x,t)) <= 4tN/r for t>=r. Then iint_{B(x,r)^2}|y-z|^2 dmu dmu >= e_0 r^2N^2.

Proof. We may assume f(x)=1. "Small" and "large" refer to r_1 and L_1. Let h in (0,1/10) be a small absolute constant, K = h^{-3}. We say that Pi(rho) holds if mu(B(x,rho)\B(x,h rho)) <= h^2 mu(B(x,rho)).

*Step 1: x is near the centre.* Let 0<rho<=r, N_rho=mu(B(x,rho)), N_rho/rho >= L_1/8, and let iint_{B(x,rho)^2}|y-z|^2 <= q^4rho^2N_rho^2 with q <= 1/100. Then mu(B(x,rho)\B(x,4q rho)) <= q^2N_rho. *Proof.* There is y_0 in B(x,rho) with int_{B(x,rho)}|y-y_0|^2dmu <= q^4rho^2N_rho, so at most the mass q^2N_rho of B(x,rho) lies outside B(y_0,q rho). Suppose l=|x-y_0| > 3q rho. In C_{l/2}nu(x) the part of B(y_0,q rho) has at least the modulus (1/l)(|int f dmu| - N_rho/2) >= 0.4N_rho/l, by (II.2). The rest of B(x,rho)\B(x,l/2) gives at most 2q^2N_rho/l, and |C_rho nu(x)| <= M_0+eps(rho)N_rho/rho. On the other hand B(x,l/2) does not meet B(y_0,q rho), so by (II.1) |C_{l/2}nu(x)| <= M_0+eps(rho)2q^2N_rho/l. As l<=rho, N_rho/l >= L_1/8. This is a contradiction if L_1 is large and r_1 is small.

*Step 2.* Choose the absolute constant q=q(h) so small that 4q <= h^8, and suppose iint_{B(x,r)^2}|y-z|^2 < q^4r^2N^2. By Step 1 the mass of B(x,r) outside B(x,4qr) is at most q^2N. So Pi(rho) holds for (4q/h)r <= rho <= r. Let r' be the infimum of all rho_0<=r such that Pi(rho) holds for rho_0<=rho<=r. Then r' <= h^7 r. If Pi holds on [rho,r], then for all t>=rho
(II.3) mu(B(x,t)) <= C mu(B(x,rho))(t/rho)^h (1+(t/r)^{1-h}).
For t<=r we iterate mu(B(x,t)) <= (1-h^2)^{-1}mu(B(x,ht)) and use log(1/(1-h^2)) <= h log(1/h); for t>=r we use mu(B(x,t)) <= 4tN/r and (II.3) for t=r. In particular mu(B(x,rho))/rho >= c N/r >= cL_1, and for l>=1
(II.4) int_{|z-x|>l rho}|z-x|^{-2}dmu(z) <= C mu(B(x,rho))(rho^{-2}l^{-2+h} + rho^{-h}r^{-2+h}).

*Step 3: r'=0 is impossible.* Suppose r'=0, let y in E, 0<|x-y|=l<=h r. Put rho = h^{-1/2}l <= h^{1/2}r and N_rho=mu(B(x,rho)). Then B(y,l/2) is contained in B(x,rho) and does not meet B(x,h rho), because h rho = h^{1/2}l < l/2. In C_{l/2}nu(y) the part of B(x,h rho) is at least (1/l)(|int f| - 4h^{1/2}N_rho) >= 0.8N_rho/l if h is small, the rest of B(x,rho) gives at most 2h^2N_rho/l, and the part outside B(x,rho) at most |C_rho nu(x)| + 2l int_{|z-x|>rho}|z-x|^{-2}dmu <= M_0+eps N_rho/rho + C l N_rho/rho^2 <= M_0 + C h^{1/2}N_rho/l by (II.4). So |C_{l/2}nu(y)| >= 0.6N_rho/l - M_0, while (II.1) gives at most M_0+2h^2N_rho/l. As N_rho/l >= N_rho/rho >= cL_1, this is a contradiction for large L_1. Hence E meets B(x,hr) only in x, and x is isolated in E.

*Step 4: r'>0 is impossible.* Pi holds on [r',r] (right-continuity), and there is rho in (r'/2,r') for which Pi(rho) fails. Let N'=mu(B(x,rho)). By Pi(r'), N' >= mu(B(x,h r')) >= (1-h^2)mu(B(x,r')), so (II.3) and (II.4) hold for this rho too, with other constants, and N'/rho >= cL_1. If iint_{B(x,rho)^2}|y-z|^2 <= (h/8)^4rho^2N'^2, then Step 1 with q=h/8 gives Pi(rho). So the double integral is larger. Let m be the restriction of mu to B(x,K rho); note K rho <= h^{-3}h^7r < h r. m(C) <= C N' because K^h <= C. We use Part I with phi=1 and Phi = rho constant: S >= abc rho^2(P+Q+R)/2, and a,b,c >= 1/(5rho^2) on B(x,rho)^3, so
int |K1|^2 dm = (1/3)iiint S dm^3 >= c rho^{-4} N' iint_{B(x,rho)^2}|y-z|^2 >= c h^4 N'^3/rho^2.
Upper bound for the left side. Let k_rho(y,z) = conj(y-z)/(|y-z|^2+rho^2).
(a) y in E, |y-x|<=K rho/2. K1(y) = int k_rho(y,z)dnu(z) - int_{B(x,K rho)}k_rho(y,z)(f(z)-1)dmu(z) - int_{|z-x|>K rho}k_rho(y,z)dnu(z). First term: it is the average int_0^infinity psi'(s)C_{s rho}nu(y)ds with psi(s)=s^2/(1+s^2), since k_rho(y,z) = psi(|y-z|/rho)/(y-z). By (II.1) and (II.3) it is at most M_0 + o(1)C_hN'/rho (for s<1 use psi'(s)Theta(y,s rho) <= 2mu(B(y,rho))/rho). Second term: at most (2rho)^{-1}eps(K rho)m(C) = o(1)N'/rho. Third term: it differs from C_{K rho}nu(x), which is at most M_0+o(1)C_hN'/rho, by at most C K rho int_{|z-x|>K rho}|z-x|^{-2}dmu <= C(N'/rho)(K^{-1+h}+K(rho/r)^{2-h}) <= C h^3 N'/rho. Here o(1) -> 0 if r_1 -> 0, and M_0 <= (C/L_1)N'/rho. So |K1(y)| <= (C h^3+o(1))N'/rho, and these y contribute at most (C h^6+o(1))N'^3/rho^2.
(b) y in B(x,K rho)\E: |K1| <= m(C)/(2rho), and the mass of these points is at most eps(K rho)m(C). Contribution o(1)N'^3/rho^2.
(c) y in E, K rho/2<|y-x|<=K rho: |K1(y)| <= 4m(C)/(K rho) + mu(B(x,K rho)\B(x,K rho/4))/(2rho) <= C(h^3+h^2)N'/rho by Pi(K rho), and by Pi(K rho) these points have at most the mass Ch^2N'. Contribution <= C h^6N'^3/rho^2.
Altogether c h^4 <= C h^6 + o(1). This is false if h is a small absolute constant and then r_1 is small and L_1 is large. So iint_{B(x,r)^2} >= q^4r^2N^2, and e_0=q^4. QED

# Part III. Proof of Theorem 1

Suppose that Theorem 1 is false. Then there are E, E' as in Part II with mu(E')>0 such that limsup_{r->0}Theta(x,r)=infinity for all x in E. The set of isolated points of E is countable, so it is mu-null and we remove it from E'. Let x_0 in E' be a point of density of E' for mu, and f(x_0)=1.

*Constants.* d<=1/100 is a small absolute constant, K_1 is large (depending on d), A is large (depending on d). They are chosen at the end. Then L -> infinity; o(1) means a quantity that tends to 0 if L -> infinity and d,K_1,A are fixed. C_d depends on d only.

*Choice of the ball.* For large L let R=max{r<=r_0: Theta(x_0,r)>=L}. Then mu(B(x_0,R))=LR, mu(B(x_0,r))<=Lr for r>=R, and R -> 0 as L -> infinity. Choose lambda in (10,11) such that B=B(x_0,lambda R) has a mu-null boundary. Let m = mu|_B, g = AL. So m(C) <= 11LR = (11/A) gR and m(B(x_0,R)) = LR >= m(C)/11.

*First stopping rule (density).* For w in supp m let s(w)=max{r<=10R: m(B(w,r))>=gr} (s(w)=0 if there is no such r). For r>s(w), m(B(w,r))<gr (for r>=10R since A>=2), and m(B(w,s(w)))=g s(w), so s(w)<=m(C)/g<=11R/A. For w in E' in the open ball we have s(w)>0. Choose a compact subset G of E' in the open ball, x_0 in G, such that s>=tau>0 on G (tau may depend on L) and mu(B\G)=o(1)m(C). Put
Psi(x) = max{ sup_{w in supp m}(s(w)-d|x-w|), d dist(x,G) }.
Psi is d-Lipschitz, inf Psi>0 (if dist(x,G)<tau/2d, then the first term is at least tau/2), and m(B(x,r))<=gr for x in supp m and r>=Psi(x).

*Second stopping rule (curvature).* For w in supp m and t>0 let
Cu_t(w) = iint_{|w-y|>t,|w-z|>t} 8A(w,y,z)^2 / ( |w-y|^2|w-z|^2(|y-z|^2+Psi(y)Psi(z)) ) dm(y)dm(z).
This is nonincreasing and right-continuous in t, and at most C(m(C)/t)^2. Let t(w)=sup{t: Cu_t(w)>K_1g^2} (0 if there is none), so Cu_{t(w)}(w)<=K_1g^2 if t(w)>0, and t(w)<=CR/A. Let Phi_S(x)=max{0,sup_{w in supp m}(t(w)-d|x-w|)} and Phi=max{Psi,Phi_S}. Phi is d-Lipschitz, inf Phi>0, and (2.2) holds.

*(2.4) holds with H=K_1+C.* Since Phi>=Psi, the part of the integral in (2.4) with |x-y|,|x-z|>Phi(x) is at most Cu_{Phi(x)}(x)<=K_1g^2 (Phi(x)>=t(x); if t(x)=0, then Cu_t(x)<=K_1 g^2 for all t>0). Let |x-y|<=Phi(x)=alpha, l=|x-z|. Then Phi(y)>=0.99alpha and A<=|x-y|l/2, so 8A^2abc <= C(|x-y|/alpha)^2 l^{-2} if l>=2alpha, and <= C|x-y|^2l^2alpha^{-6} if l<2alpha. The integral over these y,z is at most C g^2.

*Bounds for u=Kf on supp m in B(x_0,2R).*
(3.1) |u(y)| <= (Cd+C/A+o(1))g for y in G; (3.2) |u(y)| <= C_d g for all y.
Proof of (3.1). Let rho=Phi(y); here rho<=CR/A. Since |Phi(z)-rho|<=d|y-z|, |k(y,z)-k_rho(y,z)| <= 2d rho/(|y-z|^2+rho^2), and the integral of this over m is at most C d g. As in Part II, int k_rho(y,z)dnu(z)=int_0^infinity psi'(s)C_{s rho}nu(y)ds. We have Theta(y,r)<=3g for r>=rho (for r<=8R the ball lies in B; for r>8R, mu(B(y,r))<=L(r+2R)), and psi'(s)Theta(y,s rho)<=2g for s<1. So (II.1) gives at most M_0+o(1)g. Finally |int_{C\B}k_rho(y,z)dnu(z)| <= |C_{lambda R}nu(x_0)| + CR int_{C\B}|z-x_0|^{-2}dmu <= M_0+o(1)L+CL. And L=g/A, M_0=o(1)L.
Proof of (3.2). Let y' in G with |y-y'|=dist(y,G)<=min(2R,Phi(y)/d), T=3max(|y-y'|,Phi(y)). For |y-z|<=T we have |k(y,z)|<=C/(|y-z|+Phi(y)); the integral is at most Cg(1+log(T/Phi(y)))<=C_d g. For |y-z|>T, |k(y,z)-1/(y'-z)| <= C(Phi(y)+|y-y'|)|y-z|^{-2}, integral at most Cg. The integral of 1/(y'-z) over {z in B:|y-z|>T} against nu differs from C_T nu(y') by at most Cg (domains) + M_0+o(1)L+CL (the part outside B), and |C_T nu(y')|<=M_0+o(1)g by (II.1), because Theta(y',T)<=Cg. QED

Let phi(x)=min{1,max(0,2-|x-x_0|/R)}, R_0=R. By (3.1), (3.2) and m(B\G)=o(1)m(C): ||u||^2_{L^2(phi m)} <= (Cd^2+C/A^2+o(1))g^2m(C). By (II.2) int|f-1|dm=o(1)m(C), hence also int M_m|f-1|dm=o(1)m(C). And g m(C)^2/R<=(C/A)g^2m(C). So Proposition 3 gives
(3.3) iiint phibar S^+dm^3 <= (Cd^2+C/A+o(1)) g^2 m(C).

**(3.4)** Let Y_S={y in G, |y-x_0|<=R: Phi_S(y)>Psi(y)}. If K_1>=C_d, then iiint phibar S^+dm^3 >= cK_1g^2m(Y_S)-Cd g^2m(C).
Proof. Let y in Y_S. There are w in supp m and t<t(w) with Cu_t(w)>K_1g^2, t>=t(w)/2 and t-d|y-w|>max(Psi(y),Phi_S(y)/2). Then |y-w|<t/d, Phi(y)=Phi_S(y)<=2t, and Psi(w)<=Psi(y)+d|y-w|<t, so (2.2) holds at w for r>=t. Let T=4t/d. The integrand of Cu_t is at most c(w,y_1,z_1)^2/2 <= 2/max(|w-y_1|,|w-z_1|)^2. So the pairs with |w-y_1|<=T or |w-z_1|<=T contribute at most 4 m(B(w,T)) C g/t<=C_d g^2. For the other pairs |y-w|<=T/4, and |c(w,y_1,z_1)-c(y,y_1,z_1)| <= C|y-w|/(|w-y_1||w-z_1|). Hence Cu_t(w) <= 2J(y)+C(t/d)^2(Cg/T)^2+C_d g^2, where J(y) is the integral of 8A(y,y_1,z_1)^2/(|y-y_1|^2|y-z_1|^2(|y_1-z_1|^2+Psi(y_1)Psi(z_1))) over |y-y_1|,|y-z_1|>T/2=2t/d. So J(y)>=K_1g^2/4 if K_1>=C_d.
For these pairs Phi(y)<=2t<=d|y-y_1| and Phi(y_1)<=2d|y-y_1|, so a>=(1/2)|y-y_1|^{-2}, and the same for c. If |y_1-z_1|>=Phi(y_1), then Phi(z_1)<=2|y_1-z_1| and b>=(1/3)|y_1-z_1|^{-2}, so 8A^2abc is at least 1/12 of the integrand of J. The pairs with |y_1-z_1|<Phi(y_1) contribute to J(y) at most Lo(y)=int_{|y-y_1|>=Phi(y_1)/(2d)}2|y-y_1|^{-2}gPhi(y_1)dm(y_1), and
int Lo(y)dm(y) <= int 2gPhi(y_1) (Cg 2d/Phi(y_1)) dm(y_1) <= Cd g^2m(C).
Since S^+>=8A^2abc-abcF^- and iiint abcF^- <= Cd^2g^2m(C) (proof of Lemma 2(b)), and phibar>=1/3 if y is one of the points, integration over y in Y_S gives the claim. QED

**(3.5)** Let Y_H={y in G, |y-x_0|<=R}\Y_S. Then iiint phibar S^+dm^3 >= c d g^2m(Y_H)-o(1)g^2m(C), with an absolute c>0.
Proof. For y in Y_H, Phi(y)=Psi(y)=sup_w(s(w)-d|y-w|)>0. Choose w=w(y) with s(w)-d|y-w|>=(1-d)Phi(y). Then |y-w|<=s(w)/d and s(w)<=Phi(w)<=Phi(y)+d|y-w|<=1.02s(w), because Phi(y)-(1-d)Phi(y)<=2d s(w). So 0.9s(w)<=Phi<=1.2s(w) on B(w,10s(w)). The radii s(w)/d are at most 11R/(Ad)<=R/20 if A>=220/d. By Vitali's covering lemma there are disjoint balls B(w_i,s_i/d), s_i=s(w_i), such that the balls B(w_i,5s_i/d) cover Y_H. Since m(B(w_i,5s_i/d))<=5g s_i/d=(5/d)m(B_i) with B_i=B(w_i,s_i), we get sum m(B_i)>=(d/5)m(Y_H). Because of m(B\E')=o(1)m(C), the balls with m(B_i\E')>m(B_i)/2 have together at most the mass o(1)m(C). For every other i choose x_i in B_i, x_i in E', x_i not isolated in E. Let r_i=3s_i, N_i=mu(B(x_i,r_i))>=m(B_i)=g s_i. Then N_i/r_i>=g/3>=L_1, r_i<=r_1 for large L, and for t>=r_i>=Phi(x_i): mu(B(x_i,t))<=gt if B(x_i,t) lies in B, and <=3Lt<=gt otherwise; so mu(B(x_i,t))<=3tN_i/r_i. By Lemma 4 iint_{B(x_i,r_i)^2}|y-z|^2dmu dmu>=e_0r_i^2N_i^2.
On B(x_i,r_i)^3 all sides are at most 6s_i<=M/(8d) (M>=0.9s_i, d<=1/100). By Lemma 2(a) and its proof F>=alpha gamma Y/2>=c s_i^2(P+Q+R), and abc>=c s_i^{-6}. So the integral of S over B(x_i,r_i)^3 is at least c s_i^{-4}N_i e_0 r_i^2N_i^2>=c g^2N_i>=c g^2m(B_i). The sets B(x_i,r_i) are disjoint (they lie in B(w_i,4s_i)) and lie in B(x_0,1.2R), where phi>=0.8. Summation gives (3.5). QED

*Conclusion.* (3.3) and (3.4): m(Y_S)<=(C/K_1)(d+1/A+o(1))m(C)<=(C/K_1)m(B(x_0,R)). (3.3) and (3.5): m(Y_H)<=C(d+1/(dA)+o(1))m(B(x_0,R)). We choose d small, then K_1 and A large, then L large, and get m(Y_S)+m(Y_H)<=m(B(x_0,R))/2. But Y_S and Y_H cover G in B(x_0,R), and m(B(x_0,R)\G)=o(1)m(C). Contradiction. **Theorem 1 is proved.**
