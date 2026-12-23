Curated by Paata Ivanisvili

# N054: which rectifiable sets carry a positive measure whose principal-value Cauchy transform vanishes almost everywhere on it? There is no Borel criterion

Constructor A, target `pv-cauchy-measures-4`. Started Tuesday 22 December 2026, 09:06 PT.

**Status: PROVED (Theorems 1, 2 and Corollary 3): the question has no answer by an explicit criterion.** The set of all compact sets that carry a positive solution is analytic and not Borel, even among sets of finite length that consist of countably many arcs of concentric circles and a set of length zero. So no condition that is built with countably many operations from the set (tangents, curvature, densities, integrals, countable families of test functions) decides whether a rectifiable set carries a positive solution. An existential quantifier over an infinite object ("there is a measure, a subset, a density bound, ...") cannot be avoided. For complex solutions the situation is different: a set carries one if and only if it is not purely unrectifiable.
There is also no local obstruction: every short circular arc carries no positive solution, but it can be completed to the carrier of one by countably many tiny arcs of arbitrarily small total length and mass (Theorem 1).
Not claimed: anything about special classes of sets (subsets of one smooth curve, algebraic curves), where an explicit answer may exist.

---

# 1. Claims

**Notation.** All measures are finite Borel measures on C. For a measure nu and r>0 let C_r nu(x) = int_{|x-y|>r} dnu(y)/(x-y) and C(nu)(x) = lim_{r->0} C_r nu(x) (principal value). A *positive solution* is a measure nu >= 0, nu not 0, without atoms, such that C(nu)(x) exists and equals 0 for nu-almost every x. A Borel set E *carries* a positive solution if there is a positive solution nu with nu(C\E)=0. H^1 is length. A *c-arc* is a set {r e^{i theta}: alpha<=theta<=beta} with r>0 and 0<beta-alpha<2 pi; so all c-arcs lie on circles with the centre 0.

May be used without proof: a positive solution has the form g H^1|_E with a countably 1-rectifiable Borel set E and g in L^1(H^1|_E); so it does not charge sets of length zero.

**Theorem 1 (completion).** Let 0<eps<1. There is alpha_0>0 such that for every c-arc K_0={e^{i theta}: |theta|<=alpha}, 0<alpha<=alpha_0, there are countably many pairwise disjoint c-arcs l_1,l_2,..., disjoint from K_0, of total length <eps, contained in the eps-neighbourhood of K_0, and a positive solution nu that is carried by K_0 u l_1 u l_2 u ..., with nu(K_0)>=(1-eps)nu(C) and nu>=c H^1 on K_0 for some c>0.
On the other hand no finite union of c-arcs carries a positive solution.

**Trees.** N^{<N} is the set of finite sequences of natural numbers, including the empty sequence. A *tree* is a set T of finite sequences that contains the empty sequence and with each sequence all its initial segments. T is *ill-founded* if there is an infinite sequence all of whose finite initial segments are in T. The set Tr of all trees is a compact subset of the space of all subsets of N^{<N} (product topology).
K(C) is the space of the non-empty compact subsets of C with the Hausdorff metric.

**Theorem 2 (coding).** There are finite unions K_s of c-arcs, s in N^{<N}, contained in {1/2<|z|<2}, pairwise disjoint and of finite total length, such that for every tree T the closure K_T of the union of the sets K_s, s in T, has the following properties:
(a) H^1(K_T \ U_{s in T}K_s)=0; so K_T is a compact set of finite length, and H^1-almost all of it lies on countably many circles with the centre 0;
(b) K_T carries a positive solution if and only if T is ill-founded;
(c) the map T -> K_T from Tr to K(C) is Borel.

**Corollary 3 (no Borel criterion).** Let P be the set of all K in K(C) that carry a positive solution. P is analytic (a continuous image of a Borel set) and not Borel; it is complete for analytic sets with respect to Borel reductions. Moreover there is no Borel set Q in K(C) such that for all compact sets K of finite length that lie on countably many circles, up to a set of length zero: K carries a positive solution if and only if K is in Q.
(For comparison: such a set K carries a non-zero complex solution without atoms if and only if H^1(K)>0. This is known.)

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 1 | [proved] | inversion of the finite Hilbert transform; Fredholm alternative; weak type inequality for the Cauchy transform of measures on C^1 arcs (Mattila-Melnikov) |
| Theorem 2 | [proved] | the same; every positive solution is absolutely continuous with respect to length on a rectifiable set (pv-cauchy-measures-2; for positive measures Tolsa) |
| Corollary 3 | [proved] | the set of ill-founded trees is complete analytic (Kechris, Classical Descriptive Set Theory, Theorem 27.1) |
| one step of the construction, sign and size of the normal component | [numerical] | code_A/check_step.py |

---

# 3. Formulas on circles

For a finite real measure nu and x not 0 let A_nu(x) = x C(nu)(x) = p.v. int x/(x-y) dnu(y). We have x/(x-y) = 1/2 + (1/2)(x+y)/(x-y) and
  (3.1)  Re( x/(x-y) ) = 1/2 + (1/2)(|x|^2-|y|^2)/|x-y|^2,
because Re((x+y)(conj x - conj y)) = |x|^2-|y|^2. For x=re^{i theta}, y=re^{i phi} on the same circle (x+y)/(x-y) = -i cot((theta-phi)/2); so
  (3.2)  Re( x/(x-y) ) = 1/2,   Im( x/(x-y) ) = -(1/2)cot((theta-phi)/2).
For fixed y not on the circle |x|=r the mean over this circle of (r^2-|y|^2)/|x-y|^2 is 1 if |y|<r and -1 if |y|>r (Poisson kernel).

# 4. A charged circle needs charges that accumulate at it

**Lemma 4.1.** Let nu be a positive solution and r>0 with nu({|z|=r})>0. Then the circle {|z|=r} meets the support of the restriction of nu to {|z| not r}.
*Proof.* Let nu' be this restriction, nu''=nu-nu', m=nu(C). Suppose that supp nu' does not meet the circle. For x on the circle put
  n(x) = m/2 + (1/2) int (r^2-|y|^2)/|x-y|^2 dnu'(y).
This is a real-analytic function on the whole circle. By (3.1), (3.2) Re A_nu(x)=n(x) at every point of the circle at which C(nu)(x) exists (on the circle Re(x/(x-y)) is constant). So n(x)=0 for nu''-almost every x. As nu'' has no atoms, n vanishes on an uncountable set, and so n=0 on the circle. But the mean of n over the circle is
  m/2 + ( nu(|y|<r) - nu(|y|>r) )/2 = nu(|y|<r) + nu(|y|=r)/2 > 0.
This is a contradiction. QED

In particular no finite union of c-arcs, and no compact set that lies on finitely many circles with the centre 0, carries a positive solution. This is the last statement of Theorem 1.

# 5. The tangential problem

Let K be the union of finitely many pairwise disjoint c-arcs gamma_i = {r_i e^{i theta}: theta in I_i}, I_i=[alpha_i,beta_i]. K° is the union of the open arcs. A function g on K defines the measure g dtheta, the sum of the measures g(r_i e^{i theta})dtheta on gamma_i; we write A_g for its function A. Let w = ((theta-alpha_i)(beta_i-theta))^{1/2} on gamma_i, and let X_K be the space of the real functions g=q/w with q in C(K), ||g||_X = max|q|. C^1(K) refers to derivatives in theta. By (3.1) and (3.2), for g in X_K the function Re A_g on gamma_i is the sum of (1/2) int g dtheta over the arcs on the circle |z|=r_i and of an integral with a smooth kernel over the other arcs. So it extends to a real-analytic function on this circle, and
  (5.1)  Re A_g : X_K -> C(K) is bounded.
Let S g = Im A_g on K°.

**(5.2) Finite Hilbert transform.** Let b>0. For f in C^1[-b,b] and a real number m there is exactly one function G with (b^2-t^2)^{1/2}G in C[-b,b], p.v. int G(y)dy/(t-y) = f(t) on (-b,b) and int G = m. It is given by
  (b^2-t^2)^{1/2} G(t) = m/pi - pi^{-2} p.v. int_{-b}^{b} (b^2-y^2)^{1/2} f(y) dy/(t-y),
and the right side is at most |m|/pi + c_b ||f||_{C^1} (classical; see Tricomi, Integral Equations, Section 4.3). For b=1, c_1 is absolute. For f=-k_0 constant and m=0 the solution is k_0 y(b^2-y^2)^{-1/2}/pi.

**Lemma 5.1.** For every h in C^1(K) and all real m_i there is exactly one g in X_K with Sg=h on K° and int_{gamma_i} g dtheta=m_i for all i, and ||g||_X <= c_K( ||h||_{C^1(K)} + max|m_i| ).
*Proof.* (1) *One arc.* Let theta_0 be the midpoint of I, t=tan((theta-theta_0)/2), y=tan((phi-theta_0)/2), b=tan(|I|/4), G(y)=g. As tan((theta-phi)/2)=(t-y)/(1+ty) and 1+ty=(1+y^2)+y(t-y),
  (1/2)cot((theta-phi)/2)dphi = ( 1/(t-y) + y/(1+y^2) ) dy.
So Sg=h and int g=m mean: p.v. int G(y)dy/(t-y) = -h-k(G) with k(G)=int yG(y)dy/(1+y^2), and int 2G(y)dy/(1+y^2)=m. By (5.2) the first equation says G = c_0 E + P_h + k_0 yE/pi with E=(b^2-y^2)^{-1/2}, a constant c_0, the solution P_h for f=-h with int P_h=0, and k_0=k(G). Since k(E)=0, this requires k_0=k(P_h)+k_0 e, e=(1/pi)int y^2E/(1+y^2)dy. As 0<e<1, k_0 is determined, and then c_0 is determined by m, because int 2E/(1+y^2)>0 and yE is odd. All these quantities are bounded by c(||h||_{C^1}+|m|). The weights w and (b^2-t^2)^{1/2} differ by a smooth positive factor.
(2) *Several arcs.* Let D(h,m) be the solution of the k one-arc problems; D: C^1(K) x R^k -> X_K is bounded. The interaction Vg(x)=Im int_{K\gamma_i} x/(x-y) g dtheta, x in gamma_i, has a smooth kernel; so V: X_K -> C^1(K) is compact. The problem is equivalent to g + D(Vg,0) = D(h,m). By the Fredholm alternative it remains to show that g=0 if h=0 and m=0.
(3) *Uniqueness.* Let Sg=0 and int_{gamma_i}g=0 for all i, mu=g dtheta, U(x)=int log|x-y|dmu(y). As g is in L^{3/2}, U is continuous, and on K° dU/dtheta=Re(i A_g)=-Sg=0. So U is constant on each gamma_i, and int U dmu=0. Since mu(C)=0, int |grad U|^2 dA = -2 pi int U dmu = 0. So U is constant and mu=0. QED

A *balanced pair* (K,g) consists of a finite union K of pairwise disjoint c-arcs in {1/2<|z|<2} and a function g=q/w in X_K with q>0 on K and Sg=0 on K°. Then A_g = n_g := Re A_g on K°. So the measure g dtheta satisfies the tangential half of the equation, and n_g is what is left. By (5.1) n_g is bounded and real-analytic on K.

# 6. One step: the normal component is cancelled by small positive masses beside the arcs

**Lemma 6.1.** Let (K,g) be a balanced pair with |n_g| <= (pi/2) g on K, and 0<eta<1/8. There is delta_0>0 such that for all delta in (0,delta_0), except for finitely many values, and for every lambda>0 there are a finite union L of pairwise disjoint c-arcs, a function g' on K u L and a function 0<=chi<=1 on K such that (K u L, g') is a balanced pair and
 (i) every arc of L has the form {(1+delta)r_i e^{i theta}: theta in I'} or {(1-delta)r_i e^{i theta}: theta in I'} with I' in I_i; the radii of L are different from those of K; H^1(L)<lambda;
 (ii) |g' - ( g - chi|n_g|/pi )| <= eta g on K;
 (iii) |n_{g'}| <= (1-chi)|n_g| + eta on K, and |n_{g'}| <= eta g' on L;
 (iv) int_{K u L}|n_{g'}|dtheta <= eta, and int_L g' dtheta <= (1/pi) int_K |n_g| dtheta + eta.

*Proof.* Let n=n_g. C denotes constants that depend on (K,g) only. Let 0<eps_1<1; it will be chosen small, depending on (K,g) and eta.

*Step 1: densities.* Choose chi_1 in C_c^infinity(K°), 0<=chi_1<=1, such that chi=chi_1^2 satisfies int_K(1-chi)|n|dtheta<eps_1. Let
  a = (chi/2)( (n^2/pi^2+eps_1^2)^{1/2} + n/pi ),   b = (chi/2)( (n^2/pi^2+eps_1^2)^{1/2} - n/pi ).
These are non-negative functions in C_c^infinity(K°), and
  (6.1)  a-b = chi n/pi,   chi|n|/pi <= a+b <= chi|n|/pi + eps_1.

*Step 2: layers.* Let lambda_delta^+ be the image of the measure a dtheta under x->(1+delta)x, and lambda_delta^- the image of b dtheta under x->(1-delta)x. *Claim: as delta->0, in C^1(K)*
  (6.2)  A of lambda_delta^+ -> A_a - pi a,   A of lambda_delta^- -> A_b + pi b.
For the parts of the layers that come from arcs with a radius different from |x| the kernel x/(x-y) is smooth and the claim is clear. Consider all arcs of K on one circle |z|=r. There a and b define functions in C^infinity(R/2 pi Z) with Fourier coefficients a_k, b_k. For |x|=r, x=re^{i theta},
  int a(phi)dphi/(1-(1+delta)e^{i(phi-theta)}) = -2 pi sum_{k>=1}(1+delta)^{-k} a_k e^{ik theta},
  int b(phi)dphi/(1-(1-delta)e^{i(phi-theta)}) = 2 pi sum_{k>=0}(1-delta)^k b_{-k} e^{-ik theta}.
As delta->0 these functions converge, with all derivatives, to the same sums with delta=0. On the other hand p.v. int cot((theta-phi)/2)e^{ik phi}dphi = -2 pi i sgn(k)e^{ik theta}. So by (3.2)
  A_a = pi a_0 - pi sum_{k>=1}a_k e^{ik theta} + pi sum_{k>=1}a_{-k}e^{-ik theta},
and the same for b. Subtracting pi a, respectively adding pi b, gives the two limits. This proves (6.2).

*Step 3: point masses.* Let g_1 = g-(a+b), in X_K. By (6.2), on K°
  A_{g_1} + A of (lambda_delta^+ + lambda_delta^-) -> A_g - A_{a+b} + A_a - pi a + A_b + pi b = n - pi(a-b) = (1-chi)n
in C^1(K); more precisely, the difference of the two sides extends to a function in C^1(K) and tends to 0 there. We choose delta_0 such that for delta<delta_0 its norm is less than eps_1. Let delta<delta_0 be such that the numbers (1+delta)r, (1-delta)r, r in the set of the radii of K, are pairwise different and different from the radii of K; this excludes finitely many delta. For this delta the kernel x/(x-y) is smooth for x in K and y in the supports of the layers. So we can replace the layers by finitely many point masses: we divide the supports into short cells, drop the cells without mass, and put the mass m_j>0 of the j-th cell at a point p_j of the cell. For fine partitions the function A changes by less than eps_1 in C^1(K). As (1-chi)n is real, we get
  (6.3)  || Sg_1 + sum_j m_j Im( x/(x-p_j) ) ||_{C^1(K)} <= 2 eps_1,   sup_K | Re A_{g_1} + sum_j m_j Re( x/(x-p_j) ) - (1-chi)n | <= 2 eps_1,
  sum_j m_j = int_K (a+b)dtheta.

*Step 4: tangential correction.* By Lemma 5.1 there is g_2 in X_K with Sg_2 = -sum_j m_j Im(x/(x-p_j)) on K° and with the same masses on the arcs gamma_i as g_1; and ||g_2-g_1||_X <= C eps_1 by (6.3). By (5.1)
  (6.4)  sup_K | Re A_{g_2} + sum_j m_j Re( x/(x-p_j) ) - (1-chi)n | <= C eps_1.

*Step 5: from points to arcs.* From now on K, delta and the points p_j=|p_j|e^{i theta_j} are fixed. For small l>0 let l_j={|p_j|e^{i theta}: |theta-theta_j|<=l} and L the union of these arcs; they are pairwise disjoint and disjoint from K. Let g' in X_{K u L} be the function of Lemma 5.1 for K u L with h=0, with the masses of g_1 on the arcs gamma_i and with the mass m_j on l_j. Let w_j=(l^2-(theta-theta_j)^2)^{1/2}. *Claim: as l->0,*
  (6.5)  ||g'-g_2||_{X_K} -> 0,   sup_{l_j}|w_j g' - m_j/pi| -> 0,   Re A_{g'} -> Re A_{g_2}+sum_j m_j Re(x/(x-p_j)) uniformly on K,
*and |Re A_{g'}|<=F on L with a number F that does not depend on l.*
Let N = ||g'||_{X_K}+max_j sup_{l_j}|w_j g'|. In what follows O(.) is uniform in l; the constants may depend on K, delta and the p_j. On K the function A of the part of g' on l_j is m_j x/(x-p_j)+O(lN) in C^1(K). Since S g'=0 on K, Lemma 5.1 for K gives ||g'-g_2||_{X_K}=O(lN). On l_j the function A of the part of g' on all other arcs is O(N) together with its derivative. Put theta=theta_j+l t and G(t)=l g'(theta), so that w_j g'=(1-t^2)^{1/2}G(t). Since (1/2)cot(u/2)=1/u+O(u) with a smooth remainder, the equation S g'=0 on l_j says that p.v. int_{-1}^{1}G(y)dy/(t-y)=f(t) with ||f||_{C^1[-1,1]}=O(lN). By (5.2) with b=1, (1-t^2)^{1/2}G=m_j/pi+O(lN). Together N<=||g_2||_X+max m_j/pi+O(lN). So N is bounded as l->0, and the first two statements in (6.5) follow. The third one follows from (5.1). On l_j the function Re A_{g'} is half of the mass on the circle |z|=|p_j| plus the contribution of the other arcs, so it is O(N). This proves the claim.

*Step 6: conclusion.* Let q=wg>=q_0>0 on K. Since |n|/pi<=g/2, (6.1) gives w g_1>=q/2-C eps_1. So by Step 4 and (6.5) w g'>=q/2-C eps_1-o(1)>0 on K for small eps_1 and l, and w_jg'>0 on l_j for small l. So (K u L,g') is balanced. By (6.1), Step 4 and (6.5) |g'-(g-chi|n|/pi)|<=eps_1+(C eps_1+o(1))/w<=eta g if eps_1 and then l are small, since g=q/w>=q_0/w. By (6.4) and (6.5) |n_{g'}|<=(1-chi)|n|+C eps_1+o(1) on K. This gives (iii) on K and int_K|n_{g'}|dtheta<=C eps_1+o(1)<eta/2. On L |n_{g'}|<=F, while g'>=m_j/(2 pi l) on l_j for small l. So (iii) holds on L for small l, and int_L|n_{g'}|dtheta<=2lF#{j}<eta/2. Finally int_L g'dtheta=sum m_j=int_K(a+b)dtheta<=(1/pi)int_K|n|dtheta+C eps_1, and H^1(L)->0 as l->0. The order of the choices is: eps_1 (depending on K, g, eta), chi, delta_0, delta, the points p_j, l (depending also on lambda). QED

# 7. Iteration; proof of Theorem 1

**Admissible sequences.** Let (K_0,g_0) be a balanced pair with |n_{g_0}|<=(pi/8)g_0 on K_0. A sequence of balanced pairs (K_n,g_n), n>=0, is *admissible* if (K_{n+1},g_{n+1}) is obtained from (K_n,g_n) by Lemma 6.1, with a function chi_n and with numbers eta_n such that, with L_0=K_0, K_{n+1}=K_n u L_{n+1},
  (7.1)  0 < eta_n <= 2^{-n-5} min_{j<=n} min(1, inf_{L_j} g_j).
(The infima are positive, since g_j=q_j/w with q_j>0.)

**Lemma 7.1.** (a) In an admissible sequence, for all j<=n, on L_j:
  g_j/2 <= g_n <= 2g_j,   |n_{g_n}| <= (pi/4) g_j <= (pi/2) g_n.
So Lemma 6.1 can be applied again at every stage, with any eta_n as in (7.1).
(b) The measures nu_n=g_n dtheta on K_n converge in total variation to a positive solution nu that is carried by the union of the sets K_n, and nu>=(1/2)g_0 dtheta on K_0.
*Proof.* (a) Write n_k for n_{g_k}. Induction on n; the case n=j is clear for j=0, and for j>=1 |n_j|<=eta_{j-1}g_j<=(pi/8)g_j on L_j by Lemma 6.1(iii). Let the statement hold up to n and let x in L_j. By Lemma 6.1(ii) g_{k+1}<=(1+eta_k)g_k, so g_{n+1}<=2g_j. By Lemma 6.1(iii) chi_k|n_k|<=|n_k|-|n_{k+1}|+eta_k for j<=k<=n. Summation gives sum_{k=j}^n chi_k|n_k|<=|n_j|+sum_{k>=j}eta_k, and by (7.1) sum_{k>=j}eta_k<=g_j/16. So by Lemma 6.1(ii)
  g_{n+1} >= g_j - (1/pi) sum chi_k|n_k| - sum eta_k g_k >= g_j( 1 - 1/8 - 1/(16 pi) - 1/8 ) >= g_j/2,
and |n_{n+1}|<=|n_j|+sum eta_k<=(pi/8+1/16)g_j<=(pi/4)g_j.
(b) By Lemma 6.1(ii), (iv)
  ||nu_{n+1}-nu_n|| <= int_{K_n}|g_{n+1}-g_n|dtheta + int_{L_{n+1}}g_{n+1}dtheta <= (2/pi) int_{K_n}|n_n|dtheta + eta_n(1+nu_n(C)),
and int_{K_n}|n_n|dtheta<=eta_{n-1} for n>=1. So the masses nu_n(C) are bounded, and the series sum||nu_{n+1}-nu_n|| converges. Let nu be the limit. It is non-negative, it has no atoms, it is carried by the union of the K_n, and nu>=(1/2)g_0 dtheta on K_0 by (a). Fix j. For n>=max(j,1) we have A_{nu_n}=n_n on K_j, up to the end points, and int_{K_j}|n_n|dtheta<=eta_{n-1}->0. On the other hand K_j is a finite union of C^1 arcs; so C(nu-nu_n) exists almost everywhere on K_j and
  H^1({x in K_j: |C(nu-nu_n)(x)|>t}) <= c(K_j)||nu-nu_n||/t   (t>0)
by the weak type inequality of Mattila and Melnikov [MM]. Hence A_{nu_n}->A_nu in measure on K_j, and A_nu=0 almost everywhere on K_j. So C(nu)=0 almost everywhere on the union of the K_j, and nu is absolutely continuous with respect to length there. So C(nu)=0 nu-almost everywhere. QED

**Proof of Theorem 1.** The second statement was proved in Section 4. Let K_0={e^{i theta}:|theta|<=alpha}, b=tan(alpha/2), t=tan(theta/2). By part (1) of the proof of Lemma 5.1 the balanced density of mass 1 on K_0 is
  g_0 = (1/(2 pi)) (1+b^2)^{1/2}(b^2-t^2)^{-1/2} >= 1/(2 pi b),
and n_{g_0}=1/2 by (3.2). So |n_{g_0}|<=(pi/8)g_0 if b<=1/8. By Lemma 6.1 and Lemma 7.1(a) there is an admissible sequence that begins with (K_0,g_0). In the n-th step we take delta<2^{-n-3}eps and lambda<2^{-n-1}eps. Then all arcs lie in the eps-neighbourhood of K_0, and the new ones have a total length less than eps. They are pairwise disjoint: the arcs of L_{n+1} are pairwise disjoint and lie on circles that do not meet K_n. There are infinitely many of them, since no finite union of c-arcs carries a positive solution. By Lemma 7.1(b) we get a positive solution nu. By Lemma 7.1(a) and Lemma 6.1(iv)
  nu(C\K_0) <= 2 sum_n int_{L_{n+1}}g_{n+1}dtheta <= (2/pi)( int_{K_0}(1/2)dtheta + sum_{n>=1}eta_{n-1} ) + 2 sum_n eta_n <= 2 alpha/pi + 4 sum_n eta_n,
while nu(K_0)>=1/2. If alpha<=alpha_0(eps) and the eta_n are small, this gives nu(K_0)>=(1-eps)nu(C). QED

# 8. Coding of trees; proof of Theorem 2

For s in N^{<N} let |s| be its length; t<=s means that t is an initial segment of s, and t<s that moreover t is not s. Fix an enumeration s_0=(empty sequence), s_1, s_2,... of N^{<N} in which every sequence comes after its proper initial segments. For n>=1 let s_n^- be the initial segment of s_n of length |s_n|-1.
We construct finite unions of c-arcs K_{s_n} and balanced pairs (K^{(s)},g_s) with K^{(s)}=union of K_t over t<=s. Let R_n be the finite set of the radii of the circles that contain arcs of K_{s_n}. Let K_{s_0}=K_0 and g_{s_0}=g_0 be as in the proof of Theorem 1, with b<=1/8. Let n>=1 and let K_{s_m} be constructed for m<n, together with numbers rho_m>0 and kappa_m>0. We apply Lemma 6.1 to the pair (K^{(s)},g_s) with s=s_n^-, k=|s|, with numbers eta, delta=delta_n and lambda such that:
 (8.1) eta <= 2^{-k-5} min(1, inf of g_t on K_t) for all t<=s;
 (8.2) R_n does not meet R_m for m<n, and R_n does not meet the intervals [r-rho_m, r+rho_m], r in R_m, for those m<n for which s_m is not an initial segment of s_n;
 (8.3) delta_n <= 2^{-n-4} min(1, kappa_0,...,kappa_{n-1}), and lambda<=2^{-n-3}.
We put K_{s_n}=L and g_{s_n}=g'. Then we choose rho_n>0 such that the intervals [r-rho_n,r+rho_n], r in R_n, are pairwise disjoint and do not meet R_m for m<n, and kappa_n>0 such that V_n={z: dist(z,K_{s_n})<=kappa_n} can be covered by finitely many discs with the sum of their diameters at most 2^{-n}; this is possible for n>=1 because H^1(K_{s_n})<2^{-n-3} (an arc of length c lies in a disc of diameter 2c). For n=0 let kappa_0=1.
*Condition (8.2) can be satisfied.* By Lemma 6.1(i) R_n consists of numbers (1+-delta_n)r with r in R_l, s_l<s_n. If s_m is not an initial segment of s_n, then it is not an initial segment of s_l either. So r does not lie in an interval [r'-rho_m,r'+rho_m], r' in R_m: for l<m by the choice of rho_m, and for l>m by (8.2) for l. As there are finitely many such r and m, the first condition in (8.2) excludes finitely many delta_n, and the second one holds for all small delta_n.
By (8.3) all sets K_s lie in {1/2<|z|<2}. They are pairwise disjoint by (8.2), and their total length is finite.
For a tree T let K_T be the closure of the union of the sets K_s, s in T.

**(b), ill-founded trees.** Let all initial segments x|n of an infinite sequence x belong to T. By (8.1) the pairs (K^{(x|n)},g_{x|n}), n>=0, form an admissible sequence. So by Lemma 7.1 the union of the sets K_{x|n} carries a positive solution, and K_T contains it.

**(a).** By Lemma 6.1(i) every arc of K_{s_n} lies within the distance 2 delta_n of an arc of some K_t with t<s_n. Let z be a point of K_T that lies in no K_s, s in T. Let z=lim z_k with z_k in K_{t_k}, t_k in T. As the sets K_s are closed, we may assume that the t_k are pairwise different. Fix p>=0. For given k there is a chain t_k=u_0>u_1>...>u_I (with u_I the empty sequence) such that K_{u_{i-1}} lies within the distance 2 delta(u_{i-1}) of K_{u_i} near the points in question; that is, there are points y_0=z_k, y_i in K_{u_i} with |y_{i-1}-y_i|<=2 delta(u_{i-1}), where delta(s_n)=delta_n. The numbers of the sequences u_0, u_1,... in the enumeration decrease. Let i be the smallest index such that the number of u_i is at most p; for large k i>=1. Let q_k>p be the number of u_{i-1}. By (8.3)
  |z_k-y_{i-1}| <= sum_{n>q_k} 2 delta_n <= kappa_{q_k},   |z_k-y_i| <= sum_{n>=q_k} 2 delta_n <= 2^{-q_k}.
So z_k is in V_{q_k}. If q_k->infinity along a subsequence, then the second estimate shows that z belongs to one of the finitely many closed sets K_{s_n} with n<=p and s_n in T, which is excluded. So q_k takes a value q>p infinitely often, and z is in V_q. Therefore the set of all these z is contained in the union of the sets V_q, q>p, which is covered by discs with the sum of their diameters at most 2^{-p}. As p is arbitrary, H^1(K_T \ U_{s in T}K_s)=0.

**(b), well-founded trees.** Let T have no infinite branch, and suppose that nu is a positive solution carried by K_T. As nu does not charge sets of length zero, (a) shows that the set Sigma={s in T: nu(K_s)>0} is not empty. It contains an element s=s_n such that no t in Sigma satisfies s<t; otherwise T would have an infinite branch. Choose r in R_n such that the circle {|z|=r} is charged by nu restricted to K_s. Let t=s_m in Sigma, t not s. Then s is not an initial segment of t. If m<n, then R_m does not meet [r-rho_n,r+rho_n] by the choice of rho_n; if m>n, then the same holds by (8.2) for m. The other radii in R_n do not belong to this interval either. So the restriction of nu to {|z| not r} is carried by the closed set {| |z|-r |>=rho_n}, and its support does not meet {|z|=r}. This contradicts Lemma 4.1.

**(c).** The Borel sigma-algebra of K(C) is generated by the sets {K: K meets U}, U open; indeed, for closed F the set {K: K meets F} is the intersection of the sets {K: K meets F_n}, F_n={z: dist(z,F)<1/n}. For open U the set {T: K_T meets U} is the union of the open sets {T: s in T} over all s for which K_s meets U. So T->K_T is Borel. QED

# 9. Proof of Corollary 3

*P is analytic.* Let M be the space of the probability measures on C. The set of all pairs (K,nu) in K(C) x M for which nu(K)=1, nu has no atoms and C(nu)=0 nu-almost everywhere is Borel: the functions (nu,x)->C_r nu(x), r>0, are Borel, the limit r->0 can be taken along rational r, since r->C_r nu(x) is continuous from the right, and nu->nu{x: (nu,x) in B} is Borel for Borel sets B (Kechris, Theorem 17.25). P is the projection of this set.
*P is not Borel, and it is complete.* The set IF of the ill-founded trees is complete analytic (Kechris, Theorem 27.1), and by Theorem 2 IF={T: K_T in P}. So IF is reduced to P by a Borel map. If P were Borel, then IF would be Borel.
*The last statement.* If Q were a Borel set as in the corollary, then by Theorem 2(a), (b) IF={T: K_T in Q} would be Borel. QED

# 10. Bearing on the sheet; what stays open

The open item of the sheet is: "which rectifiable sets carry a non-zero positive solution without atoms?" Corollary 3 answers it in the negative direction: there is no Borel criterion, not even for countable unions of arcs of concentric circles with finite total length. In descriptive set theory this is the usual meaning of "a characterization by explicit conditions is impossible": conditions that are built by countably many operations from a description of the set define Borel sets. Two precedents: closed sets of uniqueness for trigonometric series (Kaufman, Solovay; see Kechris and Louveau, and the lectures of Kechris, where this consequence is spelled out), and conformally removable compact sets (Bishop, "Conformal removability is hard").
What a correct characterization can look like is thereby fixed: it must contain an existential quantifier over an infinite object. Such characterizations exist, and by Corollary 3 they are optimal in this respect:
* the definition itself (there is a density g);
* limits of positive elementary solutions after small motions of the plane (pv-cauchy-measures-3, Theorem 5);
* the dual form, for a set E of finite length: *E carries a positive solution if and only if there are h>=0 in L^1(H^1|_E), h not 0, such that for every test function phi with compact support K in {h>0}, phi and C(phi dw) bounded, there is a g with 0<=g<=h, int g dH^1=1 and Re int g C(phi dw)dH^1 >= 0.* (Hahn-Banach, because the set of these g is weakly compact, and by Section 5 of pv-cauchy-measures-3. In the direction "only if" one takes for h the solution. This is a remark only, and it says little.)
Theorem 1 says moreover that there is no local obstruction.

*Still open, and not touched by Corollary 3:* explicit answers for special classes of sets, for example subsets of one smooth arc, or real-algebraic curves. The sets K_T are not contained in one simple arc: by Lemma 4.1 the small arcs must accumulate at interior points of the others.

*A possible objection.* A set can be given by more data than its points (for instance, as a union of numbered arcs). This does not help: T->(K_s, s in T) is as explicit as possible, and the conclusion is the same for every Borel description of the sets K_T.

# 11. Literature and credit

*Searches* (22 December 2026): complexity of families of compact sets defined by Cauchy transforms, critical measures, S-property, reflectionless measures; non-Borel families in potential theory. Found: Bishop's paper on conformal removability, the work on sets of uniqueness, a survey of Matheron and Zeleny on families of compact sets. Nothing on carriers of measures with vanishing principal values. Verdict for Theorems 1, 2 and Corollary 3: NEW AS FAR AS WE CAN TELL.
*Credit.* The idea to prove that a characterization problem has no Borel solution is standard (Kaufman, Solovay, Kechris, Louveau; Bishop for a problem of complex analysis). That a sign or an analytic normal component forbids positive solutions on convex curves and analytic arcs was noticed in pv-cauchy-measures-2, Remark 9.5, and in the remarks of two readers of the sheet (22 December 2026); Lemma 4.1 is of this kind. The correction by small masses beside the curve is related to Section 5 of pv-cauchy-measures-3; here it is explicit.
*References.* [MM] P. Mattila, M. S. Melnikov, Existence and weak-type inequalities for Cauchy integrals of general measures on rectifiable curves and sets, Proc. Amer. Math. Soc. 120 (1994), 143-149. [Ke] A. S. Kechris, Classical Descriptive Set Theory, Graduate Texts in Mathematics 156, Springer 1995. [KL] A. S. Kechris, A. Louveau, Descriptive Set Theory and the Structure of Sets of Uniqueness, London Math. Soc. Lecture Note Series 128, Cambridge University Press 1987. [Bi] C. J. Bishop, Conformal removability is hard, EMS Surv. Math. Sci. (2026), published online, doi 10.4171/emss/123. [Tr] F. G. Tricomi, Integral Equations, Interscience 1957.

# 12. What an auditor should attack

1. Lemma 6.1, Step 2: the signs in (6.2), and the convergence in C^1 up to the end points of K (a and b have compact support in the open arcs).
2. Lemma 6.1, Step 5: uniformity as l->0, in particular that the norm N stays bounded.
3. Lemma 7.1(a): the telescoping sum; without it the density on a fixed arc could be used up.
4. Lemma 7.1(b): convergence in measure on each fixed K_j is enough.
5. Section 8: condition (8.2) is what separates a node from all nodes that do not extend it. The closure of the union adds only a set of length zero.
6. Lemma 4.1: the analytic function n lives on the whole circle, also outside the arcs.

# 13. Proposed text for the sheet (LaTeX)

*Progress line:* the last open item, which rectifiable sets carry positive solutions, has no answer by an explicit criterion: the family of these sets is analytic and not Borel. (Status after the audits only.)

```latex
\item[(10)] \emph{The sets that carry positive solutions: there is no explicit criterion.} Let $\mathcal P$ be the family of all compact sets $K\subset\C$ that carry a non-zero positive solution without atoms. In the space of compact sets with the Hausdorff metric $\mathcal P$ is analytic and not Borel (it is complete analytic). This is already so for compact sets of finite length that lie, up to a set of length zero, on countably many concentric circles. So no condition that is built from the set by countably many operations (tangents, curvature, densities, integrals, countable families of test functions) can decide whether a rectifiable set carries a positive solution; every characterization has to contain an existential quantifier over an infinite object, as the description by limits in (9) does. For complex solutions the situation is different, see (4). The proof assigns to each tree $T$ of finite sequences of natural numbers a compact set $K_T$, a union of small arcs of concentric circles, that carries a positive solution if and only if $T$ has an infinite branch. If a circle $|z|=r$ is charged and no other charge accumulates at it, then $\operatorname{Re}\,(x\,C(\nu)(x))$ is real-analytic on the whole circle and vanishes, but its mean is $\nu(|y|<r)+\frac12\nu(|y|=r)>0$; so finite trees and trees without infinite branches give nothing. Conversely this normal component can be cancelled by small positive masses on short arcs beside the given ones, the new error is smaller, and along an infinite branch the errors tend to zero. In particular every short circular arc, which alone carries no positive solution, becomes the carrier of one after adding countably many arcs of arbitrarily small total length.
```

*What remains (sheet):* explicit answers for special classes of sets (subsets of one smooth arc; algebraic curves).

---

# Errata after the audit (added by the recorder, 13:40 PT, 22 December 2026)

The text above is the audited version (md5 ec2ae517065da217c9180bdcc15eb6c6). Theorem 1, Theorem 2 and Corollary 3 passed the hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`, Sections 2–7, level 1, with a different construction). No proof was changed.

- F1 (header, Sections 10 and 13). "The last open item" is wrong: the solutions with atoms are a second open item, and nothing here concerns them.
- F2 (header, Sections 10 and 13, the consequence). Corollary 3 excludes *Borel* criteria for the *sets* that carry positive solutions. "No condition that is built with countably many operations from the set" is meant in this sense: such conditions define Borel sets of compact sets. The corollary says nothing about the measures; the positive solutions form a Borel set in the space of measures (Section 9). It does not exclude a characterization of the sets by the existence of a measure with a geometric property.
- F3 (Section 10, precedents). C. J. Bishop writes that his theorem "partially explain[s]" the difficulty of the characterization problem; he does not call it an answer. No more is claimed here.
- F4 (Section 10, "The sets K_T are not contained in one simple arc: by Lemma 4.1 the small arcs must accumulate at interior points of the others"). Lemma 4.1 gives accumulation at some points of the *circle* only. The reason is not correct as stated; the sentence is withdrawn.
- F5 (Section 10, "the dual form"). No proof is given and nobody has checked it. It is not part of the record.
- F6 (Section 13, sheet text). The sentence "Re (x C(nu)(x)) is real-analytic on the whole circle and vanishes, but its mean is ... > 0" describes the contradiction in the proof of Lemma 4.1. The sheet has another wording.
- F7 (Lemma 6.1, two conditions that are used and not written). delta_0 is so small that the new arcs stay in {1/2<|z|<2}, and l so small that I' is contained in I_i.
