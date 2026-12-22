Curated by Paata Ivanisvili

# Independent proof of claims S1-S4 of `supplement_statements.md` (made from the statements only)

Verdicts: S1 VALID, S2 VALID, S3 VALID, S4 VALID. S1 and S2 are proved from scratch (S1 uses only textbook
facts on the L^2-semigroup of a regular Dirichlet form; S2 uses nothing). S3 = S2 + blow-up + H^1 facts.
S4 = S2 + S3 + (for (iii)) the quoted Jaye-Nazarov Prop. 3.3.

## 0. Notation, elementary estimates, the pairing as a Dirichlet form

u(x) = <x,e> (possibly plus a constant), J(x,y) = |x-y|^{-s-1}. Then <K(x-y),e> = (u(x)-u(y)) J(x,y) and
|u(x)-u(y)| <= |x-y|. B(x,r) = open ball. C = constants depending only on s and the mass constants.

(G) mu(B(x,r)) <= C r^s for all x in R^d, r > 0. (S1: hypothesis. AD-regular case: if B(x,r) meets E at x',
then B(x,r) is contained in B(x',2r), so C = 2^s C_0.)

Dyadic shells and (G) give, for all y and rho > 0,

(0.1) int min(1,|x-y|^2/rho^2) J(x,y) dmu(x) <= C/rho,  int_{|x-y|<rho} |x-y|^{1-s} dmu(x) <= C rho,
      int_{|x-y|>=rho} J(x,y) dmu(x) <= C/rho.

(0.2) If 0 <= phi <= 1 and Lip(phi) <= 1/rho, then Gamma(phi)(x) := int (phi(x)-phi(y))^2 J(x,y) dmu(y) <= C/rho.

E(g,h) := (1/2) iint (g(x)-g(y))(h(x)-h(y)) J dmu dmu whenever absolutely convergent; E(g) := E(g,g).
eta_{z,r}(x) := min(1,(2-|x-z|/r)_+): equal to 1 on B(z,r), 0 off B(z,2r), Lip <= 1/r.

Identities (w = w(x), w' = w(y), etc.; checked symbolically):
(0.3) (w-w')(w phi^2 - w' phi'^2) = (w phi - w' phi')^2 - w w' (phi-phi')^2.
(0.4) (u chi - u' chi')(f-f') - (u-u')(chi f - chi' f') = (chi-chi')(u' f - u f').
(0.5) (a-b)(log a - log b) >= 4 (sqrt a - sqrt b)^2, a,b > 0.

**Lemma 0.** Let f in Lip_0, int f dmu = 0, z in R^d, psi_N = eta_{z,N}. Then P_e(f) = - lim_{N->inf} A_N(f),
A_N(f) := (1/2) iint (u(x)-u(y))(f(x)-f(y)) J psi_N(x) psi_N(y) dmu dmu.
If iint |u(x)-u(y)||f(x)-f(y)| J dmu dmu < inf for every f in Lip_0, then P_e(f) = -E(u,f) for mean-zero f, and
reflectionlessness in direction e is equivalent to: E(u,f) = kappa int f dmu for all f in Lip_0, with one constant kappa.

Proof. Use psi = psi_N in the definition. For |x-z| large, mean zero gives
|int <K(x-y),e> f(y) dmu(y)| = |int [<K(x-y),e>-<K(x-z),e>] f(y) dmu(y)| <= C_f |x-z|^{-s-1}, so the second term of
P_e is <= C_f/N by (0.1). In the first term psi_N = 1 on supp f, so f(y)psi_N(x)-psi_N(y)f(x) =
psi_N(x)psi_N(y)(f(y)-f(x)); it equals -A_N(f). The second statement is dominated convergence plus linear algebra
(a linear functional on Lip_0 vanishing on the kernel of f -> int f dmu is a multiple of it). QED

## 1. Claim S1 (slabs, weak mass assumptions): VALID

Hypotheses: (G), mu(B(x_0,r)) >= a_0 r^s for r >= r_0, reflectionless in direction e, 0 <= u <= M on E
(M = osc_E u, after subtracting a constant). Suppose M > 0. Constants may depend on a_0. chi_R := eta_{x_0,R}.

**1.1 Equation, and kappa = 0.** D(x) := int (u(x)-u(y))^2 J dmu(y) <= int min(|x-y|^2,M^2) J dmu(y) <= C M by (0.1).
For f in Lip_0: iint |u(x)-u(y)||f(x)-f(y)|J <= 2 int_{supp f} (D Gamma(f))^{1/2} dmu < inf. So Lemma 0 applies:
E(u,f) = kappa int f dmu. With f = chi_R, R >= r_0:
|kappa| a_0 R^s <= |E(u,chi_R)| <= int_{B(x_0,2R)} (D Gamma(chi_R))^{1/2} dmu <= C R^s (M/R)^{1/2}. Let R -> inf: kappa = 0.

(1.1) E(u,f) = 0 for all f in Lip_0.

**1.2 The heat flow.** (E,Lip_0) is finite by (0.1), closable in L^2(mu) by Fatou, and Markovian; let F be the
closure and P_t the symmetric Markov semigroup. Textbook facts (Fukushima-Oshima-Takeda, Ch. 1):
(a) 0 <= f <= A implies 0 <= P_t f <= A, and ||P_t f||_1 <= ||f||_1;
(b) t -> P_t f is in C([0,inf);L^2) and C^1((0,inf);L^2), P_t f in F for t>0, (d/dt)(P_t f,q) = -E(P_t f,q), q in F;
(c) if Theta is Lipschitz, Theta(0)=0, g in F then Theta(g) in F. Hence for Phi in C^{1,1}, Phi(0)=Phi'(0)=0:
    (d/dt) int Phi(P_t f) dmu = -E(P_t f, Phi'(P_t f)).
Also (d): E(u, chi q) = 0 for q in F, chi in Lip_0. Indeed for h in F vanishing off a ball B,
|E(u,h)| <= C (int_B D dmu)^{1/2} E(h)^{1/2}; take p_k in Lip_0, p_k -> q in F, so chi p_k in Lip_0 and chi p_k -> chi q in F
(E(chi g) <= 2 E(g) sup chi^2 + 2 int g^2 Gamma(chi) dmu), and use (1.1).

Fix f_0 >= 0 bounded by A, supported in B(x_0,R_0), int f_0 dmu = 1, and f_t = P_t f_0.

**1.3 Entropy bound.** For eps > 0 let Phi(tau) = (tau+eps) log(1+tau/eps) - tau >= 0, so Phi' = log(1+tau/eps),
0 <= Phi'' <= 1/eps, and Phi(tau) <= tau log(1+tau/eps). By (c) and (0.5),
(d/dt) int Phi(f_t) = -E(f_t, log(f_t+eps)) <= -4 E(sqrt(f_t+eps)). Hence

(1.2) int_0^T E(sqrt(f_t+eps)) dt <= (1/4) log(1+A/eps).

**1.4 Flux bound.** For chi = chi_R and eps := R^{-s}, writing |f-f'| = |sqrt(f+eps)-sqrt(f'+eps)|(sqrt(f+eps)+sqrt(f'+eps))
and using Cauchy-Schwarz,
(1/2) iint |chi-chi'||f_t-f_t'| J <= sqrt2 E(sqrt(f_t+eps))^{1/2} (int (f_t+eps) Gamma(chi) dmu)^{1/2},
and int f_t Gamma(chi) <= C/R, eps int Gamma(chi) <= R^{-s} C R^{s-1} = C/R. Integrate in time with (1.2):

(1.3) int_0^T (1/2) iint |chi_R-chi_R'||f_t-f_t'| J dt <= C (T/R)^{1/2} [log(1+A R^s)]^{1/2}.

Since (d/dt) int chi_R f_t = -E(chi_R,f_t), for R >= R_0:

(1.4) int_{B(x_0,2R)} f_T dmu >= 1 - C (T/R)^{1/2} [log(1+A R^s)]^{1/2}.  In particular int f_T dmu = 1.

**1.5 int u f_T dmu = int u f_0 dmu.** By (0.4) and (d), (d/dt) int u chi_R f_t = -E(u chi_R,f_t)
= -(1/2) iint J (chi-chi')(u' f_t - u f_t'), and u'f-uf' = u'(f-f') - (u-u')f'. So the modulus is at most
M (1/2) iint |chi-chi'||f_t-f_t'|J + (1/2) int f_t (D Gamma(chi_R))^{1/2} dmu. Integrated over [0,T] this is at most
C M (T/R)^{1/2} [log(1+AR^s)]^{1/2} + C T (M/R)^{1/2} -> 0 as R -> inf (T fixed).

**1.6 L^1-decay (this is where the lower bound at the single point x_0 enters).** Let f_0, f_0^* be two such densities,
g_t = P_t(f_0-f_0^*). int g_t = 0 by (1.4), and ||g_t||_1 is nonincreasing; suppose ||g_t||_1 >= delta > 0 for all t.
Let S_eps(tau) = max(-1,min(1,tau/eps)) and Phi_eps its primitive. By (c), int Phi_eps(g_{t1}) - int Phi_eps(g_{t2}) =
int_{t1}^{t2} E(g_t,S_eps(g_t)) dt. Let eps -> 0 (monotone convergence on the left, Fatou on the right, integrand >= 0):

(1.5) ||g_{t1}||_1 - ||g_{t2}||_1 >= int_{t1}^{t2} Q(t) dt,
Q = (1/2) iint (g-g')(sgn g - sgn g') J >= max{ iint_{g(x)>0>=g(y)} g(x) J , iint_{g(x)<0<=g(y)} |g(x)| J }.

Put R = R(t) = Lambda t log t. For t >= t_0(Lambda,A) we have log(1+AR^s) <= C log t, so by (1.4) the mass of f_t and of
f_t^* outside B := B(x_0,2R) is <= C Lambda^{-1/2} <= delta/8 for Lambda fixed large. As int (g_t)_+ = int (g_t)_- >= delta/2 and
(g_t)_+ <= f_t, (g_t)_- <= f_t^*, both int_B (g_t)_+ and int_B (g_t)_- are >= 3 delta/8. One of {g_t<=0}, {g_t>=0} fills at least
half of the mass of B, which is >= a_0 R^s; and J >= (4R)^{-s-1} on B x B. So
Q(t) >= (4R)^{-s-1} (3 delta/8)(a_0 R^s/2) >= c delta/R(t) = c delta/(Lambda t log t).
int^inf dt/(t log t) = inf contradicts ||g_t||_1 <= 2. Hence ||g_t||_1 -> 0.

**1.7 Conclusion.** |int u (f_0-f_0^*) dmu| = |int u g_t dmu| <= M ||g_t||_1 -> 0 for all pairs f_0, f_0^*. So u is constant
mu-a.e., and by continuity on E = supp mu. QED

Remarks. (i) No lower mass bound near points of E is used, hence no Sobolev/Nash/Faber-Krahn inequality and no quoted Harnack or
Hoelder theorem (their hypotheses, volume doubling, are NOT available here). (ii) The logarithmic loss R ~ t log t is harmless
exactly because int dt/(t log t) diverges. (iii) The Lipschitz bound on u is used only for D <= CM.

## 2. Claim S2 (half-space theorem): VALID, for every s > 0 (s = d allowed)

mu is s-AD-regular, inf_E u = 0 after subtracting a constant, u >= 0 on E. u may be unbounded.

**2.1 Finite tail.** Claim: for y_0 in E and r > 0, r >= u(y_0),

(2.1) int_{|x-y_0|>=4r} u(x) |x-y_0|^{-s-1} dmu(x) <= C_1 = C_1(s,c_0,C_0).

Proof. Let eta_r = eta_{y_0,r}, psi_N = eta_{y_0,N}, N >= 4r. In A_N(eta_r) split pairs into (i) both points in B(y_0,4r):
contribution <= C r^{-1} int_{B(y_0,4r)} int_{|x-y|<8r} |x-y|^{1-s} <= C r^s; (ii) y in B(y_0,2r), |x-y_0| >= 4r: contribution
int eta_r(y) int_{|x-y_0|>=4r} (u(y)-u(x)) J psi_N(x) dmu(x) dmu(y). Here u(y) <= u(y_0)+2r <= 3r and int_{|x-y_0|>=4r} J <= C/r, so
the u(y)-part is O(r^s). In the u(x)-part |J(x,y)-|x-y_0|^{-s-1}| <= C r |x-y_0|^{-s-2} and u(x) <= u(y_0)+|x-y_0| <= 2|x-y_0|, so
replacing J by |x-y_0|^{-s-1} costs O(1) per unit of eta_r-mass. With T_{r,N} := int_{|x-y_0|>=4r} u |x-y_0|^{-s-1} psi_N dmu and
int eta_r dmu >= c_0 r^s:

(2.2) A_N(eta_r)/int eta_r dmu = -T_{r,N} + O(1), O(1) uniform in y_0, N and r >= u(y_0).

For R >= r the function f = eta_r/int eta_r - eta_R/int eta_R has mean zero, so A_N(f) -> 0 by Lemma 0, and (2.2) gives
int_{4r<=|x-y_0|<4R} u|x-y_0|^{-s-1} dmu = T_{r,N}-T_{R,N} (N >= 4R) <= C_1. Let R -> inf. QED
(This is the only place where a possibly infinite "constant" could hide: T_{r,N} may a priori diverge like log N; the
nonnegativity of u and the comparison of two scales exclude it.)

**2.2 The constant is zero.** By (2.1), int_E u(x)(1+|x|)^{-s-1} dmu < inf, so E(u,f) converges absolutely for f in Lip_0
(near the diagonal the integrand is <= C|x-y|^{1-s}; far away it is <= C(u(x)+u(y))J), and Lemma 0 gives E(u,f) = kappa int f dmu.
Fix y_0, tau(R) := int_{|x-y_0|>=4R} u|x-y_0|^{-s-1} dmu -> 0. Then for R_1 < R,
R^{-s-1} int_{B(y_0,4R)} u <= R^{-s-1} int_{B(y_0,4R_1)} u + C tau(R_1), so int_{B(y_0,4R)} u dmu = o(R^{s+1}).
Take f = eta_R and 0 < theta < 1. Pairs with |x-y| <= theta R contribute <= C R^s (theta R)/R = C theta R^s. Pairs with |x-y| > theta R
contribute <= int_{y in B(y_0,2R)} int_{|x-y|>theta R} (u(x)+u(y)) J <= C (theta R)^{-1} int_{B(y_0,4R)} u dmu + C R^s tau(R) = o_theta(R^s).
So E(u,eta_R) = o(R^s), while |kappa| int eta_R >= |kappa| c_0 R^s. Hence kappa = 0:

(2.3) E(u,f) = 0 for all f in Lip_0(R^d).

All test functions below are of the form (u-k)_{+/-} phi^2 with phi in Lip_0, so they are in Lip_0(R^d) (u is linear): no form domain needed.

**2.3 Faber-Krahn.** If g is bounded, Lipschitz, G = {g != 0} is bounded, then

(2.4) E(g) >= c mu(G)^{-1/s} ||g||_{L^2(mu)}^2.

Proof. E(g) >= int_G g(x)^2 int_{E\G} J dmu(y) dmu(x). For x in G cap E choose r with c_0 r^s = 2 mu(G): mu(B(x,r)\G) >= mu(G), J >= r^{-s-1}
there, so the inner integral is >= mu(G) r^{-s-1} = c mu(G)^{-1/s}. QED

**2.4 Weak Harnack with tail.** For z in E, R > 0 let A_R := R int u(x)(R+|x-z|)^{-s-1} dmu(x) < inf. Then

(2.5) A_R <= C_2 inf_{E cap B(z,R)} u.

Proof. Let k > 0, w = (k-u)_+, v = (u-k)_+, u-k = v-w, vw = 0. Since E(v,w phi^2) = -iint v(x) w(y) phi(y)^2 J, (2.3) with f = w phi^2 and
(0.3) give, for 0 <= phi <= 1,

(2.6) E(w phi) + iint v(x) w(y) phi(y)^2 J dmu dmu = (1/2) iint w(x)w(y)(phi(x)-phi(y))^2 J <= k^2 int_{{u<k} cap {phi>0}} Gamma(phi) dmu.

(No tail appears on the right because 0 <= w <= k on all of E; this uses u >= 0 globally only through w <= k.)

Step A (measure). phi = eta_{z,2R}: right side <= C k^2 R^{s-1}. For y in B(z,2R), J(x,y) >= c (R+|x-z|)^{-s-1}, so
int v(x) J(x,y) dmu(x) >= c int (u(x)-k)(R+|x-z|)^{-s-1} dmu(x) >= c (A_R - C k)/R >= c' A_R/R if k = delta A_R, delta <= delta_0. Thus
(A_R/R) int_{B(z,2R)} w dmu <= C k^2 R^{s-1}, and since w >= k/2 on {u<k/2}: mu({u < delta A_R/2} cap B(z,2R)) <= C delta R^s.

Step B (De Giorgi). l := delta A_R/2, k_j = (l/2)(1+2^{-j}), R_j = R(1+2^{-j}), phi_j = 1 on B(z,R_{j+1}), 0 off B(z,R_j), Lip <= 2^{j+1}/R,
A_j = {u<k_j} cap B(z,R_j), a_j = R^{-s} mu(A_j). (2.6): E(w_j phi_j) <= C l^2 2^j R^{-1} mu(A_j), w_j = (k_j-u)_+. On A_{j+1},
w_j phi_j >= k_j-k_{j+1} = l 2^{-j-2}. With (2.4): l^2 4^{-j-2} mu(A_{j+1}) <= C mu(A_j)^{1/s} l^2 2^j R^{-1} mu(A_j), i.e.
a_{j+1} <= C 8^j a_j^{1+1/s}. So a_j -> 0 once a_0 <= nu(s,c_0,C_0), and a_0 <= C delta by Step A; fix delta small. Then u >= l/2 mu-a.e. on
B(z,R), hence on E cap B(z,R) by continuity. QED

**2.5 Upper bound.** For z in E, R > 0:

(2.7) S(R) := sup_{E cap B(z,R)} u <= C_3 [ (R^{-s} int_{B(z,2R)} u^2 dmu)^{1/2} + A_R ].

Proof. k >= A_R, k_j = k(1-2^{-j}), v_j = (u-k_j)_+, R_j = R(1+2^{-j}), B_j = B(z,R_j), R_j' = (R_j+R_{j+1})/2, phi_j = 1 on B_{j+1}, 0 off B(z,R_j'),
Lip <= 2^{j+2}/R. (2.3) with f = v_j phi_j^2 and E((k_j-u)_+, v_j phi_j^2) <= 0 give E(v_j,v_j phi_j^2) <= 0, i.e. by (0.3)
E(v_j phi_j) <= (1/2) iint v_j(x)v_j(y)(phi_j(x)-phi_j(y))^2 J.
Pairs in B_j x B_j: <= (1/2) int_{B_j} v_j^2 Gamma(phi_j) <= C 2^j R^{-1} ||v_j||^2_{L^2(B_j)}.
Pairs y in B(z,R_j'), x not in B_j: |x-z| <= 2^{j+3}|x-y|, so the contribution is <= C 2^{j(s+1)} (A_R/R) int_{B_j} v_j dmu, and for j >= 1
int_{B_j} v_j <= (2^j/k) ||v_{j-1}||^2_{L^2(B_{j-1})}; also mu({u>k_j} cap B_j) <= 4^j k^{-2} ||v_{j-1}||^2_{L^2(B_{j-1})}.
With b_j = R^{-s}k^{-2}||v_j||^2_{L^2(B_j)} (nonincreasing) and (2.4): b_{j+1} <= C L^j b_{j-1}^{1+1/s}, L = L(s). So b_j -> 0 if
b_0 = R^{-s}k^{-2} int_{B(z,2R)} u^2 <= nu', i.e. for k = A_R + (nu'^{-1} R^{-s} int_{B(z,2R)} u^2)^{1/2}; then u <= k on E cap B(z,R). QED

**2.6 Conclusion.** Let m(R) = inf_{E cap B(z,R)} u, nonincreasing in R. R^{-s} int_{B(z,2R)} u dmu + A_R <= C A_{2R} <= C m(2R) by (2.5), and
int_{B(z,2R)} u^2 <= S(2R) int_{B(z,2R)} u. So (2.7) gives S(R) <= C (S(2R) m(2R))^{1/2} + C m(2R) <= S(2R)/4 + C_4 m(2R). Iterate, using
m(2^i R) <= m(2R) and the trivial linear growth S(2^n R) <= u(z)+2^n R:
S(R) <= 4^{-n}(u(z)+2^n R) + (4/3) C_4 m(2R), n -> inf. Thus

(2.8) sup_{E cap B(z,R)} u <= C_5 inf_{E cap B(z,2R)} u for all R > 0.

As R -> inf the right side tends to C_5 inf_E u = 0 while the left side is nondecreasing. So u = 0 on E. QED

Cross-check by quotation (not needed): given (2.3) and the finite tail, 2.3-2.6 may be replaced by the two-sided heat kernel bound
p_t(x,y) ~ min(t^{-s}, t|x-y|^{-s-1}), all t > 0 (Chen-Kumagai 2003 for stable-like processes on d-sets; also Chen-Kumagai-Wang), whose hypotheses
hold: E closed, mu AD-regular at all scales (so VD and RVD), J = |x-y|^{-s-alpha}, alpha = 1 in (0,2). Then u = P_t u and
p_t(x,.) <= C p_t(x',.) for t >= |x-x'| give u(x) <= C u(x').

## 3. Claim S3 (no holes): VALID

**3.1 Stability.** Let mu_k be s-AD-regular with constants c_0, C_0, reflectionless in direction e, mu_k -> nu weakly (against C_c). Then nu is
AD-regular with the same constants and reflectionless in direction e, and limits of points of supp mu_k lie in supp nu.
The regularity is standard. Let f in Lip_0, int f dnu = 0, phi in Lip_0 with int phi dnu = 1, alpha_k = int f dmu_k/int phi dmu_k -> 0,
f_k = f - alpha_k phi (mean zero for mu_k), psi = 1 near supp f and supp phi. First term of the pairing: integrand continuous off the
diagonal, bounded by C|x-y|^{1-s}, compactly supported; the part |x-y| < eps is <= C eps uniformly, so it converges. Second term:
the part |x| > N is <= C/N uniformly (mean zero), the rest has a continuous compactly supported integrand (x stays away from supp f_k).
So 0 = P_e^{mu_k}(f_k) -> P_e^{nu}(f). QED

**3.2 supp mu = R^n.** Suppose p is not in E. Let rho = dist(p,E) > 0, y_0 in E with |p-y_0| = rho, e = (y_0-p)/rho, so B(p,rho) misses E.
mu_r(A) := r^{-n} mu(y_0+rA) is n-AD-regular with the same constants and reflectionless (K is homogeneous). A subsequence r -> 0 converges
weakly to nu. If <x,e> < 0 then |y_0+rx-p|^2 = rho^2 + 2 r rho <x,e> + r^2|x|^2 < rho^2 for small r, locally uniformly; so nu has no mass in
{<x,e> < 0}, and 0 is in supp nu. S2 (its proof never uses s < d; or embed R^n in R^{n+1}, which changes nothing in the pairing for e in R^n)
gives supp nu in {<x,e> = 0}. But an (n-1)-plane carries no n-AD-regular measure: cover B(0,1) cap supp nu by C r^{-(n-1)} balls of radius r,
each of mass <= C r^n; so c_0 <= nu(B(0,1)) <= C r -> 0. Contradiction.

**3.3 mu = c Lebesgue.** Now c_0 r^n <= mu(B(x,r)) <= C_0 r^n for all x in R^n, so mu = h dx with c <= h <= C a.e. Let f in Lip_0, int f h = 0, F = fh:
bounded, compactly supported, mean zero, so F is in H^1(R^n). Truncating |x-y| > eps, using antisymmetry and L^2-convergence of truncated Riesz
transforms, the two terms of the pairing add up to P_{e_j}(f) = int h psi R_jF + int h (1-psi) R_jF = int h R_jF dx, R_j = p.v. convolution with
x_j/|x|^{n+1}. So int h R_jF dx = 0. Such F are dense in {G in L^2: supp G in a ball, int G = 0} in the L^2-norm with uniformly bounded supports
(for G bounded take f = mollified G/h, corrected by a small multiple of a fixed bump to restore mean zero), hence in H^1-norm; so
int h R_jG dx = 0 for all G in H^1, all j. For Phi in C_c^inf take G = R_j d_kPhi in H^1 and sum over j: sum_j R_j^2 = -c_n^2 I gives
int h d_kPhi dx = 0 for all k, Phi. So h is constant. QED

## 4. Claim S4 (convex hull): VALID

(0) Dimension count: if E lies in an affine m-plane and mu is s-AD-regular then m >= s (cover by C r^{-m} balls of mass C r^s).

(i) Let C = closed convex hull of E and V = aff(E). If C != V pick p in V\C and separate strictly inside V: a unit e in V-V with
<p,e> < inf_C <x,e>. By S2, <x,e> is constant on E, hence on aff(E) = V, contradicting 0 != e in V-V. So C = V.

(ii) s = n. By (0), dim V >= n. If dim V = n, then mu is n-AD-regular on V = R^n and reflectionless there (K(x-y) in V-V, test functions on V extend to
R^d), so mu = c H^n|_V, c > 0, by S3. n = d-1 and E in a half-space: S2 puts E in a hyperplane, so dim V = n. E within bounded distance of an n-plane
L: for each e orthogonal to L, <x,e> is bounded on E, hence constant (S2 or S1); so V lies in a translate of L and dim V = n.

(iii) m-1 < s < m, m = floor(s)+1. By (0), dim V >= m. If dim V = m, then mu is a nonzero measure on R^m, mu(B(x,r)) <= C r^s, reflectionless for the
s-Riesz transform, contradicting Jaye-Nazarov Prop. 3.3. So dim V >= m+1 = floor(s)+2. QED

## 5. What is quoted

- S1: basic L^2 theory of regular symmetric Dirichlet forms and their Markov semigroups (hypotheses: closability, Markov property; checked in 1.2).
- S2: nothing (De Giorgi's fast geometric convergence lemma for a_{j+1} <= C b^j a_j^{1+beta} is elementary). Chen-Kumagai is only a cross-check.
- S3: weak-* compactness; R_j bounded H^1 -> H^1 and H^1 -> L^1; mean-zero L^2 functions supported in a ball are in H^1; sum R_j^2 = -c_n^2 I.
- S4(iii): Jaye-Nazarov Prop. 3.3, as allowed by the brief.
- Volume-doubling Harnack/Hoelder theorems do NOT apply to S1 as stated (no doubling), and are not used there.
