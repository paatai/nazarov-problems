Curated by Paata Ivanisvili

# N129, line M, third text: one induction step WITHOUT a condition on the base point (phase criterion), and the passage to finitely many frequencies

**Corrected copy (integrator, 30 December 2026).** The audited text is `constructor_M3_audited.md` (md5 180826aaf330334bb6a371dc3e1143e4). The corrections F1 to F6 of the hostile audit are carried out and marked. Sections 0-3 and 5 have passed both checks, see `AUDIT.md`. **Theorem 1 is a criterion and Theorem 2 is conditional on Z(s_1); neither hypothesis is proved in the range of interest.**

Status. PROVED here: Lemma 1 (exact formulas), Theorem 1 (phase criterion), Lemma 3, Theorem 2 (stability). NOT proved: the phase condition (Ph) for s <= 1.42 (numerical evidence in Section 4),
the zero count Z(s_1) for s_1 near 1. So (T4) for all lists is still not proved.

Notation (names in the repository): [C2] = `../turan-constant-four-C2/constructor_C2b.md` (its kappa_0 is not the kappa_0 of Z(s_1) below), [T] = `../turan-constant-four-T/constructor_T.md`, [Z] = `../turan-constant-four-Z/constructor_Z.md`, [A] = `../turan-exact-l2/constructor_A.md`.

## 0. Notation and inputs

Lists are finite lists of numbers with repetitions. H_Lambda as always; |Lambda| = m+1, m = order. I(Lambda;X), |X| = |Lambda|, is the normalised Harish-Chandra-Itzykson-Zuber function: entire, symmetric in both lists,
I(0;X) = 1, and I(Lambda;X) = 0 if and only if some p in H_Lambda, p != 0, is divisible by prod_{x in X}(z-x) ([T, 2.3]). For a list T of m numbers with I(Lambda;T,.) not identically 0 the space {p in H_Lambda : p vanishes on T}
(always with multiplicity) is spanned by q_{Lambda,T}(x) := I(Lambda;T,x)prod_k(x-t_k).
E in Efin(R) (finite union of disjoint closed intervals of positive length), b <= min E, L = max E - b, l = log(4L/|E|), w_E the canonical measure of E, D_E(q;b) = log|q(b)| - int log|q|dw_E. Used:
 (0.1) int log|x-t|dw_E(x) >= log(|E|/4) for every complex t ([C2, (0.1)]).
 (0.2) For every list Lambda with m+1 elements the maximum of D_E(q;b) over q in H_Lambda, q(b) != 0, is attained by some q with at least m zeros in E ([T, Lemma 3.6]).

## 1. Exact formulas

Let Lambda have m+1 >= 2 elements, lambda in Lambda, Lambda' = Lambda minus lambda, T = (t_1..t_m) real, T_k = T minus t_k, and suppose I(Lambda;T,t_k) != 0 for all k, I(Lambda';T) != 0. Put

  h_k(x) = [ I(Lambda';T_k,x)/I(Lambda';T) ] * [ I(Lambda;T,t_k)/I(Lambda;T,x) ],   R_k(x) = h_k(x)/(x-t_k).      (1.1)

h_k is meromorphic, h_k(t_k) = 1, and R_k is the function R_{k,lambda} of line P (residue 1 at t_k): if p in H_{Lambda'}, p != 0, vanishes on T_k, then p/q_{Lambda,T} = const*R_k.                     (1.2)

**Lemma 1.** Let q = q_{Lambda,T}. (a) q'/q - i lambda = sum_k R_k. (b) d/dtheta at theta = 1 of log I(theta Lambda;T,x) equals sum_k h_k(x) + i lambda x + C, C independent of x. So for real x, y (no zeros of I(Lambda;T,.) there)

  d/dtheta|_{theta=1} log| I(theta Lambda;T,x)/I(theta Lambda;T,y) | = Re sum_k ( h_k(x) - h_k(y) ).            (1.3)

*Proof.* (1.2): I(Lambda';T_k,.) is not identically 0 (its value at t_k is I(Lambda';T)), so p = c I(Lambda';T_k,x)prod_{j != k}(x-t_j). For (a), (b) both sides are continuous in Lambda, T, so let the t_k be different.
(a) q has simple zeros at the t_k, q'(t_k) != 0. Let p_k in H_{Lambda'} vanish on T_k, p_k(t_k) = 1. As I(Lambda';T) != 0, p_1..p_m is a basis of H_{Lambda'}, so (d/dx-i lambda)q = sum_k q'(t_k)p_k (values at the t_k). Divide by q; q'(t_k)p_k/q has the residue 1 at t_k, so it is R_k by (1.2).
(b) The space {p in H_Lambda : p = 0 on T_k} has dimension 2 and is spanned by q and p_k. Move t_k to t_k+eps: q_{Lambda,T(eps)} = a(eps)q+c(eps)p_k, a(0) = 1 (after a normalisation), c(0) = 0, and the zero at t_k+eps gives c'(0) = -q'(t_k). So d/dt_k log q_{Lambda,T}(x) = C_k - R_k(x).
As H_{theta Lambda} = {p(theta x)}, q_{theta Lambda,T}(x) = c(theta)q_{Lambda,theta T}(theta x). Hence d/dtheta|_1 log q_{theta Lambda,T}(x) = xq'(x)/q(x) - sum_k t_kR_k(x) + C = sum_k(x-t_k)R_k(x) + i lambda x + C by (a). The factor prod(x-t_k) does not depend on theta. QED
(Checked numerically with 60 digits, m = 4.) [F5, credit: formula (1.3) is Remark (3) at the end of Section 5 of `../turan-constant-four-C5/constructor_C5.md`; the proof and the additive term i lambda x + C are new here.] *Remark (dual sum rule, not used):* -i sum_{lambda in Lambda} d/dlambda log q_{Lambda,T}(x) = x + C.

## 2. The phase criterion

Fix E, b, S > 0. For m >= 0 let V_m = sup{ D_E(q;b) - m l : Lambda in [0,S]^{m+1}, q in H_Lambda, q(b) != 0 }. V_0 = 0. The goal is V_m <= 0 for all m; it gives (T4) without loss for all lists with spread <= S ([T, 3.7 (i)]).
The supremum is attained for some Lambda (compactness; int log|q|dw_E is continuous and log|q(b)| upper semicontinuous in (Lambda,q)), and then by some q with m zeros T in E, by (0.2). Such a pair (Lambda,T) is called a *maximal state of order m*. t_k > b because q(b) != 0.

**Definition (Ph).** The pair (Lambda,T), T in E, satisfies (Ph) if for some lambda in Lambda (the same for all k; it need not be an extreme element)
 (Ph1) I(Lambda;T,x) != 0 for x in E and x = b, and I(Lambda';T) != 0;
 (Ph2) for all k and x in E:  Re h_k(x) >= ((t_k-b)/L) cos^+(arg h_k(b)) |h_k(x)|,  that is cos arg h_k(x) >= ((t_k-b)/L) cos^+ arg h_k(b).
[F3: if h_k(b) = 0, put cos^+(arg h_k(b)) := 0.] Only the PHASES of the functions h_k occur; no bound for their moduli and no condition on b is needed.

**Theorem 1.** Let m >= 1. If every maximal state of order m satisfies (Ph), then V_m <= max(0,V_{m-1}). [F3: the proof uses (Ph) for ONE maximal state only. So it is enough that SOME maximal state of order m satisfies (Ph), for example one of smallest spread. (Ph1) excludes more than m zeros of q in E; this is a part of the hypothesis.]

*Proof.* Suppose V_m > V' := max(0,V_{m-1}). Let (Lambda,T) be a maximal state, q = q_{Lambda,T}, D_E(q;b) = ml+V_m, lambda as in (Ph).
*Step 1 (removal).* Let p_k in H_{Lambda'} vanish on T_k, p_k != 0; p_k/q = const*h_k/(x-t_k). If p_k(b) != 0, then D_E(p_k;b) <= (m-1)l+V' < D_E(q;b)-l, because Lambda' in [0,S]^m. In terms of h_k:
log|h_k(b)| - log(t_k-b) - int log|h_k|dw_E + int log|x-t_k|dw_E < -l, and by (0.1)
   |h_k(b)| < ((t_k-b)/L) exp int log|h_k|dw_E <= ((t_k-b)/L) int |h_k|dw_E.                                                     (2.1)
*Step 2 (phases).* By (2.1) and (Ph2), if h_k(b) != 0 and cos arg h_k(b) > 0,
   Re h_k(b) < ((t_k-b)/L) cos^+(arg h_k(b)) int|h_k|dw_E <= int Re h_k dw_E.                                                     (2.2)
In the other case Re h_k(b) <= 0, Re h_k >= 0 on E and h_k(t_k) = 1, t_k in E, so again Re h_k(b) < int Re h_kdw_E. Summation: Re sum_k h_k(b) < int Re sum_k h_k dw_E.
*Step 3 (contraction).* For theta in (0,1] let Lambda_theta = lambda+theta(Lambda-lambda), a list in [0,S]. Up to a factor e^{icx}, c real, and a constant, q_{Lambda_theta,T} is q_{theta Lambda,T}. By (Ph1) and continuity I(theta Lambda;T,x) != 0 on E and at b for theta near 1, and by (1.3)
   d/dtheta|_{theta=1} D_E(q_{Lambda_theta,T};b) = Re sum_k h_k(b) - int Re sum_k h_k dw_E < 0.
So D_E(q_{Lambda_theta,T};b) > D_E(q;b) = ml+V_m for theta < 1 near 1. This contradicts the definition of V_m. QED

**Remarks.** (1) The same proof works for every class of lists that is closed under translations, under contractions and under the removal of the element lambda used in (Ph), with compact sets of lists of m+1 elements and smallest element 0. Example: all lists with gaps <= g (lambda = an extreme element).
(2) V_m <= max(0,V_{m-1}) is ONE step at fixed S. The steps for different m may be proved by different methods: for SL >= 1.42m by the zero count (line P), for SL <= 1.42m by (Ph). One may also take the supremum over b <= min E in the definition of V_m (l depends on b); the proof does not change, after the following addition. So b need not be critical in the range SL <= 1.42m.
  [F2: the set of b is not compact; b -> -infinity must be excluded before a maximal state exists. Let W_m(b) = sup_{Lambda,q}(D_E(q;b)-m l(b)). Then limsup_{b -> -infinity} W_m(b) <= max(0, sup_b W_{m-1}(b)-0.13), so if sup_b W_m > max(0, sup_b W_{m-1}), the supremum is attained. Proof: take b_i -> -infinity, L_i = max E - b_i, maximisers q_i with m zeros in E, spreads S_i. If S_iL_i >= K(0.1)m for infinitely many i, [C2, Proposition B] gives D_E(q_i;b_i) <= D_E(q~_i;b_i)+l-0.13 with q~_i of order m-1. Otherwise S_iL_i <= K(0.1)m along a subsequence; map [b_i,max E] to [0,1]: E becomes a set that shrinks to the point 1, the lists converge (after a translation) to a list Lambda*, all m zeros tend to 1, and by (0.1) and |b-t_k| <= L_i the limit of D_E-ml is <= log|phi(1)|-log|phi(0)| <= 0, phi(r) = I(Lambda*;0^m,r) up to a phase, |phi| <= 1 = phi(0). For V_m <= 0 at every fixed b no supremum over b is needed.]
(3) At EVERY maximal state (any S, m) with (Ph1) one has the additional inequality  Re sum_k h_k(b) >= int Re sum_k h_kdw_E  besides the removal inequalities. It may be added to the constraints of all relaxed problems (in particular when b = min E is not critical).
(4) (Two-sided principle.) For fixed S, V_m <= 0 for m >= SL/kappa_1 by [T, Theorem S (iii)]. So if V := max_m V_m > 0, it is attained at some m, and at such a state, besides the removal inequalities D_E(p;b) <= D_E(q;b)-l for p in H_{Lambda minus lambda}, lambda in Lambda, also the
ADDING inequalities D_E(p;b) <= D_E(q;b)+l hold for all p in H_{Lambda u lambda'}, lambda' in [0,S]. A contradiction to any one of them proves (T4) for spread <= S. (In second order in s the element lambda' = mean of Lambda, with an additional zero at max E, gains l + (Var(Lambda)/m^2)(L^2-<(e-x)^2>) > l when all zeros are at e.)

## 3. What the phase condition means; sufficient conditions

**Lemma 2 (exact finite form of the macroscopic function v).** [F1: corrected hypotheses; the printed form is false if g is constant, see `AUDIT.md`.] Let Lambda = Lambda_0 u {alpha,beta}, T = T_0 u {y}, |T_0| = |Lambda_0|. Let phi_beta span {p in H_{Lambda minus alpha} : p = 0 on T_0}, let f in H_Lambda vanish on T_0, f not a multiple of phi_beta, and g = f/phi_beta. Then the function R of (1.1) for the zero y and the removed element alpha is
   R(x) = g'(y)/( g(x)-g(y) ),   h(x) = (x-y)g'(y)/( g(x)-g(y) ).
If alpha != beta and I(Lambda_0;T_0) != 0, one can take f = phi_alpha := q_{Lambda_0 u alpha,T_0}.
*Proof.* f(x)phi_beta(y)-f(y)phi_beta(x) lies in H_Lambda, vanishes on T and is not 0 (phi_beta(y) != 0 because I(Lambda minus alpha;T) != 0), so it is a multiple of q_{Lambda,T}; phi_beta is the element of H_{Lambda minus alpha} that vanishes on T_0. Divide and normalise the residue. If I(Lambda_0;T_0) != 0, no p != 0 in H_{Lambda_0} vanishes on T_0; so phi_alpha, phi_beta are unique up to factors, and they are not proportional, as H_{Lambda_0 u alpha} n H_{Lambda_0 u beta} = H_{Lambda_0} for alpha != beta. QED
(g depends on T_0 = T minus t_k. In the limit m -> infinity, as long as there are no other zeros, all these functions are affine functions of ONE univalent function v; checked numerically, singular values of (1,1/R_1,1/R_2,...) beyond the second are O(1/m).)
So (Ph2) is a statement on the argument of the difference quotients of g: arg h_k(x) = -arg[ (g(x)-g(t_k))/((x-t_k)g'(t_k)) ]. If alpha = max Lambda and the curve g([b,b+L]) is convex (positively oriented), then arg h_k decreases on [b,b+L] for all k.

**Lemma 3.** Let L = 1, b = 0 and let (Ph1) hold; let phi_k = arg h_k be the continuous argument on [0,1] with phi_k(t_k) = 0 (h_k has no zeros and no poles on [0,1]), |phi_k'| <= g, g <= 1. (i) (Ph2) holds for all k with t_k <= 1-g^2/5. (ii) (Ph2) holds for k if phi_k is monotone on [0,t_k].
*Proof.* Let t = t_k. For x >= t: |phi_k(x)| <= g(1-t), cos phi_k(x) >= 1-g^2(1-t)^2/2 >= t because (1-t)(1-g^2(1-t)/2) >= 0. Let x <= t, u = |phi_k(0)| <= a := gt <= 1. (ii): |phi_k(x)| <= u, so cos phi_k(x) >= cos u >= t cos u.
(i): |phi_k(x)| <= min(g(t-x), u+gx) <= (a+u)/2. With u = ra, 0 <= r <= 1,
cos((a+u)/2)-(1-a^2/5)cos u >= 1-(a+u)^2/8-(1-a^2/5)(1-u^2/2+u^4/24) >= a^2( 3/40 - r/4 + 3r^2/8 - a^2(r^4/24+r^2/10) ) >= a^2( 0.075-0.25r+0.275r^2-0.0417r^4 ) > 0 on [0,1] (minimum about .016 near r = .5). So cos phi_k(x) >= (1-a^2/5)cos u >= t cos u. QED
So only the zeros t_k very near to the far end max E matter, and for them only monotone phases are needed (for one lambda in Lambda). In second order in s: phi_k(x) = (lambda-mean(Lambda))(t_k-x)/m + O(s^2), so an extreme lambda is a good choice.

**The case m = 1.** Lambda = {0,S}, h(x) = (u/sin u)e^{+-iu}, u = S(x-t)/2. (Ph2) says cos(S|x-t|/2) >= t cos^+(St/2) (L = 1, b = 0) and holds for S <= pi: if |x-t| <= t it is clear; if |x-t| > t, then |x-t| <= 1-t and cos(S(1-t)/2) >= sin(pi t/2) >= t. QED
**All zeros at one point (limit m -> infinity, SL <= m).** T = (e,..,e), e = max E, y = e-x, N = limit of the frequencies/m on [l_-,l_+], l_+-l_- = s. Here h_k(x) = y(zeta-i lambda/m) up to sign, y = int dN(l)/(zeta-il), zeta = a+i beta, a^2+Var_w = a/y with the probability weights w = (a/y)/|zeta-il|^2, so l_- <= beta <= l_+, a >= 1/(2y) >= s/2, and Var_w <= (l_+-beta)(beta-l_-)
gives |beta-l_{+-}| <= a (t(s-t) decreases for t >= s/2). Put chi_l = arctan((beta-l)/a) in [-pi/4,pi/4], chi_+ = chi_{l_+} <= 0. Im y = 0 says int sin(2chi_l)dN = 0. As -zeta'(y) = 1/int dN/(zeta-il)^2 and |zeta-il| = a/cos chi_l, the phase chi_+ of zeta-il_+ decreases in y if and only if int cos^2(chi_l)sin(chi_+-2chi_l)dN <= 0.
Add (1/2)cos(chi_+) int sin(2chi_l)dN = 0; the integrand becomes cos(2chi_l)cos(chi_l)sin(chi_+-chi_l), which is <= 0 because chi_l >= chi_+. The same for l_-. So the phase condition holds in this case for all N and all s <= 1. (Computation in the limit; not used.)

## 4. Numerical evidence for (Ph2)  (`code_M/phase.py`, `code_M/phase_hc.py`; b = 0, L = 1, all x in [0,1], 60 digits; no proof)

Random lists (uniform, two clusters, cluster plus outlier), random zeros (spread, one group, two groups), m = 1..6; the best lambda in Lambda is taken. Number of cases / violations: s = S/m in [.1,.875): 557/0; [.875,1.375): 362/0; [1.375,1.625): 168/0; [1.625,1.875): 190/1 (margin -.006); [1.875,2.2): 233/5 (margin down to -1).
m = 8..12, s in [.7,1.6): 207 cases, no violation. Hill climbing for a violation at s = 1.42, m = 3,4,5,7: smallest margin +.012 (grid x >= .05). So (Ph2) is numerically true for s <= 1.6 and these m. Compare (UB): (Ph) needs no moduli, no critical b, and has the same numerical range.
*Where it must fail.* I(Lambda;X) = 0 for Lambda = (0^m,S), X = (0^{(m+1)/2},1^{(m+1)/2}), S = 2j_{m/2,1} (first zero of the Bessel function J_{m/2}): S/m = 1.99, 1.70, 1.43, 1.33, 1.17, 1.10 for m = 7, 11, 21, 31, 81, 161, and -> 1. So for SL <= 1.42m and m >= 23 there are pairs (Lambda,T) with an additional zero in [0,1], and near them (Ph) is false.
These T are balanced between both ends of [0,1]; there D_E(q;b) is much smaller than ml (half of the factors log(t_k/L) are large negative). For maximal states with V_m > 0 one has sum_k log(L/(t_k-b)) <= log|J(b)|-int log|J|dw_E, J = I(Lambda;T,.), and in second order in s no T satisfies this for s < 4.6 (heuristics).

## 5. The passage to finitely many frequencies

**Z(s_1):** there are kappa_0 in (0,1], m_0 such that for m >= m_0 and every list Lambda of m+1 COMPLEX numbers at distance <= kappa_0m from [0,s_1m] every p in H_Lambda, p != 0, has at most m zeros in N = {z : dist(z,[0,1]) < kappa_0}.
(True for small s_1: [T, Theorem Q]. False for s_1 >= 1: Section 4. [F6: also for s_1 = 1, since the list (0^m,S), S = 2j_{m/2,1} = m(1+O(m^{-2/3})), is within kappa_0m of [0,m] for large m.] Numerics and all examples suggest that it is true for every s_1 < 1.)

**Theorem 2 (stability).** Suppose Z(s_1). For delta_0, eps in (0,1) there is n_0 such that for m >= n_0, every list Lambda of m+1 real numbers with spread <= s_1m, E in Efin, E in [0,1], |E| >= delta_0, b in [0,1], q in H_Lambda, q(b) != 0:
  D_E(q;b) <= m( log(4/|E|) + eps ).   Hence sup_I|q| <= (4|I|/|E|)^{n-1}e^{eps n}sup_E|q| for all lists of n >= n_0 real numbers with S|I| <= s_1(n-1) and |E| >= delta_0|I|.
So for normalised spread <= s_1 the SHARP inequality follows from the zero count alone; no removal step and no relaxed problem is needed. (The sharp constant comes from the lists with few different frequencies.)

*Proof.* Let Lambda in [0,s_1m]. By (0.2) we may assume that q has m zeros T in E; by Z(s_1) these are all its zeros in N. Let 0 < kappa <= kappa_0/3, let lambda~_j be the point of kappa m Z nearest to lambda_j, Lambda~ = (lambda~_j), Lambda^w = Lambda+(w/kappa)(Lambda~-Lambda) for complex |w| < kappa_0. All elements of Lambda^w have the distance <= kappa_0m from [0,s_1m].
F(w,x) := I(Lambda^w;T,x) is holomorphic for |w| < kappa_0, x in N, and F != 0 there: otherwise some p != 0 in H_{Lambda^w} would have m+1 zeros in N. q_w := F(w,.)prod(x-t_k) lies in H_{Lambda^w}; q_0 = const*q.
*(i) |d/dx log F(w,x)| <= C_1m for |w| < kappa_0, x in [0,1], C_1 = C_1(kappa_0,s_1).* Crude growth: if |lambda_j| <= Am for all m+1 elements, then sup_{|z|<=3}|p| <= e^{C(A)m}sup_{[0,1]}|p| for p in H_Lambda. Indeed with Jf(z) = int_0^zf the function P = prod(1-i lambda_jJ)p is a polynomial of degree <= m,
sup_{[0,1]}|P| <= sum_k C(m+1,k)(Am)^k/k! sup_{[0,1]}|p| <= 2^{m+1}e^{Am}sup_{[0,1]}|p|, sup_{|z|<=3}|P| <= C^m sup_{[0,1]}|P| (Bernstein-Walsh), and p = prod(1-i lambda_jJ)^{-1}P gives sup_{|z|<=3}|p| <= sum_k C(m+k,k)(3Am)^k/k! sup_{|z|<=3}|P| <= 2^me^{6Am}sup_{|z|<=3}|P|.
Now fix w, let M = sup_{[0,1]}|q_w| = |q_w(y)|, y in [0,1], N' = {dist(z,[0,1]) < 3kappa_0/4}. On the boundary of N' |prod(z-t_k)| >= (3kappa_0/4)^m, so |F(w,.)| <= (3kappa_0/4)^{-m}e^{Cm}M on N' by the maximum principle, and |F(w,y)| >= M because |y-t_k| <= 1. So log sup_{N'}|F(w,.)|-log|F(w,.)| is a harmonic function >= 0 on N' (F != 0), <= C'm at y. By Harnack's inequality it is <= C''m on {dist(z,[0,1]) <= kappa_0/2} and its gradient is <= C_1m on [0,1].
*(ii)* For x in [0,1] let G_x(w) = int_b^x( d/dx' log F(w,x') - d/dx' log F(0,x') )dx'. G_x is holomorphic in |w| < kappa_0, G_x(0) = 0, |G_x| <= 2C_1m; by Schwarz' lemma |G_x(kappa)| <= 2C_1m kappa/kappa_0. As the factor prod(x-t_k) is the same for all w, |D_E(q_kappa;b)-D_E(q;b)| <= 2C_1m kappa/kappa_0.
*(iii)* q_kappa lies in H_{Lambda~}, Lambda~ is real, has at most s_1/kappa+2 different elements and spread <= (s_1+2)m. By [C2, Lemma D2] D_E(q_kappa;b) <= m(log(4/|E|)+eps/2) for m >= n_1(kappa,s_1,delta_0,eps). Choose kappa = min(kappa_0/3, eps kappa_0/(4C_1)). [F4: Lemma D1 of [C2] (few different frequencies) is enough here.]
The last statement follows from the first one as in [T, 3.7 (i)] (E measurable: approximate by finite unions; b = a maximum point of |q| on I. [F4: I need not be divided at b, because the first statement holds for every b in [0,1].]) QED

**Remark (identification of the limit).** In the situation of (i) the functions (1/m)d/dx log F form a normal family in (w,x). For small lists (|Lambda-c| <= kappa m, kappa small) the limits are given by the gluing of the x-disc and the zeta-disc to a sphere; so by analytic continuation in w along Lambda^w = c+w(Lambda-c) the macroscopic formulas (rational curves for atomic data) hold for all lists in the range of Z(s_1). No steepest descent is needed for this.
The curve solver `code_M/curve.py` agrees with finite m = 16, 32, 64 up to O(1/m).

## 6. What is missing for (T4) for all lists; proposals

(1) Range SL <= 1.42m: prove (Ph) for the maximal states (Theorem 1). By Lemma 3 this is only needed for the zeros near max E, as soon as the phases have a Lipschitz constant <= 1; there it is enough that arg h_k is monotone, i.e. Im( p_k'/p_k - q'/q ) has one sign on [b,t_k] for one lambda in Lambda (true for all zeros at one point and s <= 1; numerically true for lambda = max Lambda in all 371 random cases with s < .75 and in 317 of 319 cases with .75 <= s < 1.25).
    Observation (`code_M/mono_lam.py`): R_{k,lambda'}-R_{k,lambda} does not depend on x, and the numbers i m (R_{k,lambda'}-R_{k,lambda})/(lambda'-lambda) (= 1 for s -> 0) have positive real part in all cases with s < 1.1 (>= .86 for s < .875). So Im R_{k,lambda} decreases in lambda; a proof of this and of
    "Im R_{k,lambda*}(x) = 0 for some lambda* in the hull of Lambda" (reality of T and Lambda) would give Im R_{k,max} <= 0 <= Im R_{k,min}. In the one-point case both follow from the positive weights w of Section 3.
(2) Or prove Z(s_1) for s_1 close to 1 (Theorem 2) and (Ph) only for s_1m <= SL <= 1.42m.
(3) Range SL >= 1.42m: line P. The new inequality of Remark (3) in Section 2 holds at every maximal state and may close the case b = min E, where b is not critical.
