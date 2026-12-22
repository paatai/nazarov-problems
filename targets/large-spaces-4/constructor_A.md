Curated by Paata Ivanisvili

# Near-isometric coefficient bodies and the finite-dimensional core of N141 and N142 (constructor A)

Target large-spaces-4. Problems N141 (Nazarov's duality conjecture for large spaces) and N142 (largeness determined by finite subsystems). Task received 04:17 PT, 22 December 2026.

**Status: PARTIAL.** The core FD-Q3, hence N141 and N142, remains open. The report contains two new theorems with complete proofs (Theorem 1 on bodies with d(K) close to 1, Theorem 2 on lists of sign patterns), one structural statement about a possible counterexample (Proposition 3, which re-proves a known class), and an obstruction report with the smallest open case (Section 7).

## 1. Claims

**Definitions.** K is a compact convex symmetric subset of the Euclidean unit ball B_2^m of R^m; it may be lower-dimensional. |.|_2 is the Euclidean norm, h_K(x) = max{<x,v> : v in K} the support function, and for v in R^m, |v| = (|v_j|)_j. Put

- d(K) = min over b >= 0 with |b|_2 = 1 of max{ sum_j b_j |v_j| : v in K };
- L(K) = max over a >= 0 with |a|_2 = 1 of the least lambda >= 0 such that some v in lambda K has |v_j| >= a_j for all j.

Always d(K) <= 1 <= L(K). The condition (D) with constant c on the sheets says d(K) >= c, and FD-Q3 asks for a function phi with L(K) <= phi(d(K)) for all m and all K. Known: L(K) <= C(c) (ln em)^{gamma/2} for d(K) >= c, gamma = gamma(c) (large-spaces-3, Corollary 3).

**Theorem 1 (bodies with d(K) close to 1).** There are absolute constants 0 < c_0 < 1 < C with the following property. Let 0 < eps <= c_0 and d(K) >= 1 - eps. Then

(a) L(K) <= C ( 1 + ( ln(em) e^{-c_0/sqrt(eps)} )^kappa ), kappa = ln 2 / ln(3/2) = 1.7095...; in particular L(K) <= 2C whenever ln(em) <= e^{c_0/sqrt(eps)}.

(b) L(K) <= 1 + C eps^{1/8} whenever ln(em) <= exp( c_0 eps^{-1/4} ).

So near d(K) = 1 the loss is bounded, and even close to 1, in all dimensions m up to a doubly exponential function of a power of 1/eps. The logarithmic bound of large-spaces-3 is unbounded in this range. (In (a), kappa can be any number > 1, with C depending on kappa; see the remark after the proof.)

**Theorem 2 (signs cannot come from a bounded list).** For every eps in (0,1) and every N there are m and a compact convex symmetric K in B_2^m with d(K) = L(K) = 1 such that for all sign vectors tau^1, ..., tau^N in {-1,1}^m there is b >= 0, b != 0, with

h_K( tau^i b ) <= eps |b|_2 for all i <= N, where (tau b)_j = tau_j b_j.

(D) gives, for every b >= 0, signs s with h_K(s b) >= d(K)|b|_2. Theorem 2 says that these signs cannot be taken from a list of bounded length, even when d(K) = L(K) = 1.

**Proposition 3 (structure of a counterexample; known class re-proved).** Let N be a norm on R^m with N(x) <= |x|_2 and N(e_j) >= c for all j, 0 < c <= 1 (for example N = h_K with d(K) >= c), and let K be the body with h_K = N. Let Lambda >= 2/c and suppose L(K) > Lambda. Then there are a unit vector a >= 0, a filtration on a finite probability space, a bounded stopping time nu and a martingale W_0, W_1, ... with W_k = W_{min(k,nu)}, such that

- N(W_k) <= 4 for all k, and sum_k E N(W_{k+1} - W_k)^2 >= c^2 Lambda;
- W_k = Z_k - D_k, where Z_k has coordinates +-a_j, Z_{k+1} differs from Z_k in exactly one coordinate while k < nu, and D_k is predictable with N(D_k) <= 3.

Consequently, if (R^m, N) has martingale cotype 2 with constant M >= 1, that is sum_k E N(W_{k+1}-W_k)^2 <= M^2 sup_k E N(W_k)^2 for all martingales, then L(K) <= 16 M^2/c^2. By Pisier's theorem this is the case of 2-uniformly convex norms, item (ix)(b) of the N141 sheet; it is known, and only the proof is new.

## 2. Ledger

- New: Theorem 1, Theorem 2, the first statement of Proposition 3, and the proof of its second statement (the class in the second statement is known).
- Known and quoted: existence, for all n >= 2, k, g, of finite n-uniform hypergraphs with chromatic number > k and no Berge cycle of length <= g (Erdos-Hajnal 1966, Lovasz 1968); Pisier's theorem on martingale cotype 2, only in the comment to Proposition 3.
- Everything else is proved below. Constants are not optimized.

## 3. Proof of Theorem 1

Throughout K is as in Section 1.

**Lemma 3.1 (approximation).** Let d(K) >= 1 - eps and eta = sqrt(2 eps). For every b >= 0, b != 0, there is w in K with | |w| - b/|b|_2 |_2 <= eta.

Proof. Let b' = b/|b|_2. By the definition of d(K) there is w in K with sum_j b'_j |w_j| >= 1 - eps. Since |w|_2 <= 1, | |w| - b' |_2^2 = |w|_2^2 + 1 - 2 sum_j b'_j|w_j| <= 2 - 2(1 - eps) = 2 eps. QED

**Lemma 3.2 (one step).** Let 0 < eta <= 1/6 and suppose K has the property of Lemma 3.1 with this eta. Let a in R^m, a_j > 0 for all j; let r > 0, 0 <= r' < r and theta = r - r' >= 6 r eta. Put phi(mu) = min{ 1, ((r - mu)_+/theta)^2 } for mu >= 0 and Phi(v) = sum_j a_j^2 phi(|v_j|/a_j) for v in R^m. Let v in R^m, S = { j : |v_j| < r' a_j } and delta = sum_{j in S} a_j^2 > 0. Then there is u in K with

Phi( v + 3 r sqrt(delta) u ) <= Phi(v) - delta/2.

Proof. (i) For fixed j put g_j(t) = phi(|t|/a_j), t real. Then g_j(t) - t^2/(theta^2 a_j^2) is concave. Indeed g_j is continuous, equals 1 for |t| <= r' a_j, equals ((r - |t|/a_j)/theta)^2 for r' a_j <= |t| <= r a_j, and vanishes for |t| >= r a_j. On the open middle intervals g_j'' = 2/(theta^2 a_j^2), elsewhere g_j'' = 0. At |t| = r a_j the derivative is continuous, and at |t| = r' a_j (at t = 0 if r' = 0) it jumps down. Hence for all real t and p

(1) (1/2)( g_j(t+p) + g_j(t-p) ) <= g_j(t) + p^2/(theta^2 a_j^2).

(ii) Let b = a 1_S, so |b|_2^2 = delta, b' = b/sqrt(delta), and let w in K with |w| = b' + e, |e|_2 <= eta. Put p = 3 r sqrt(delta) w and v^+ = v + p, v^- = v - p. Since K is symmetric, w and -w are in K; so it is enough to show that the mean of Phi(v^+) and Phi(v^-) is at most Phi(v) - delta/2.

(iii) Coordinates in S. For j in S we have sqrt(delta)|w_j| = a_j + sqrt(delta) e_j. If 3 sqrt(delta)|e_j| <= a_j, then |v^+_j| and |v^-_j| are at least |p_j| - |v_j| >= 3r( a_j - sqrt(delta)|e_j| ) - r' a_j >= 3 r a_j - r a_j - r a_j = r a_j, so phi(|v^+_j|/a_j) = phi(|v^-_j|/a_j) = 0. The set T of the other j in S satisfies sum_{T} a_j^2 <= 9 delta sum_j e_j^2 <= 9 eta^2 delta <= delta/4. Since phi <= 1, sum_{j in S} a_j^2 phi(|v^+_j|/a_j) <= delta/4, and the same holds for v^-. For v itself: if j in S then |v_j|/a_j < r' = r - theta, so phi(|v_j|/a_j) = 1; hence sum_{j in S} a_j^2 phi(|v_j|/a_j) = delta.

(iv) Coordinates outside S. For j not in S we have b'_j = 0, hence |w_j| = e_j and p_j^2 = 9 r^2 delta e_j^2. By (1),
(1/2) sum_{j not in S} a_j^2 ( g_j(v^+_j) + g_j(v^-_j) ) <= sum_{j not in S} a_j^2 g_j(v_j) + sum_{j not in S} p_j^2/theta^2 <= sum_{j not in S} a_j^2 g_j(v_j) + 9 r^2 eta^2 delta/theta^2 <= sum_{j not in S} a_j^2 g_j(v_j) + delta/4,
because theta >= 6 r eta.

(v) Adding (iii) and (iv), (1/2)( Phi(v^+) + Phi(v^-) ) <= ( Phi(v) - delta ) + delta/4 + delta/4 = Phi(v) - delta/2. QED

**Lemma 3.3 (one scale).** Let eta, a, r, r', theta be as in Lemma 3.2 with r <= 2. Let v_0 in Lambda K, Lambda >= 0, and 0 <= Phi_0 <= 1 with sum over { j : |v_{0,j}| < r a_j } of a_j^2 <= Phi_0. Then there is v in ( Lambda + 6 r Phi_0^{1/4} ) K with sum over { j : |v_j| < r' a_j } of a_j^2 <= Phi_0^{3/2}.

Proof. If Phi_0 = 0 take v = v_0. Let Phi_0 > 0. Since phi <= 1 and phi = 0 on [r, infinity), Phi(v_0) <= Phi_0. Starting from v_0, as long as the current vector v has delta(v) := sum over { |v_j| < r' a_j } of a_j^2 > Phi_0^{3/2}, replace it by the vector v + 3 r sqrt(delta(v)) u of Lemma 3.2. Let delta_1, delta_2, ... be the values of delta(v) at the successive steps. Since Phi >= 0 and each step lowers Phi by at least delta_i/2, sum_i delta_i <= 2 Phi_0. As every delta_i > Phi_0^{3/2}, the number n of steps is at most 2 Phi_0^{-1/2}, so the process stops, and its last vector satisfies the claimed inequality. The multiple of K grows by at most 3 r sum_i sqrt(delta_i) <= 3 r ( n sum_i delta_i )^{1/2} <= 3 r ( 2 Phi_0^{-1/2} 2 Phi_0 )^{1/2} = 6 r Phi_0^{1/4}. QED

**Proof of Theorem 1(a).** Let 0 < eps <= 1/288, so eta = sqrt(2 eps) <= 1/12; Lemma 3.1 gives the property used in Lemma 3.2.

*Reduction.* Let a >= 0, |a|_2 = 1, and a'_j = 2^{-1/2} max(a_j, m^{-1/2}). Then |a'|_2 <= 1, a'_j^2 >= 1/(2m), and a <= sqrt(2) a'. If v in lambda K has |v_j| >= a'_j for all j, then sqrt(2) v in sqrt(2) lambda K has |sqrt(2) v_j| >= a_j. So it is enough to treat a', and we write a for it: |a|_2 <= 1 and a_j^2 >= 1/(2m).

*Start.* Take w from Lemma 3.1 for b = a. Since |a|_2 <= 1, |w| >= a + e coordinatewise with |e|_2 <= eta. Let v_0 = 4 w in 4K. If |e_j| <= a_j/2 then |v_{0,j}| >= 4(a_j - |e_j|) >= 2 a_j. Hence sum over { |v_{0,j}| < 2 a_j } of a_j^2 <= 4 |e|_2^2 <= 4 eta^2 <= 1/36.

*First phase, equal decrements.* Let J = floor(1/(12 eta)) >= 1 and r_i = 2 - 12 eta i for 0 <= i <= J; then 1 <= r_i <= 2. Lemma 3.3 with r = r_{i-1}, r' = r_i, theta = 12 eta >= 6 r_{i-1} eta gives successively v_1, ..., v_J with sum over { |v_{i,j}| < r_i a_j } of a_j^2 <= 36^{-(3/2)^i}, and v_J is in ( 4 + 12 sum_{i >= 0} 36^{-(3/2)^i/4} ) K, a multiple of K by an absolute constant C_1. Since (3/2)^J >= (2/3)(3/2)^{1/(12 eta)} and (2/3) ln 36 > 1, the last sum is at most e^{-X} with X = (3/2)^{1/(12 eta)} >= e^{1/(30 eta)}, because ln(3/2) > 2/5.

*Second phase, halving.* Let rho_i = 2^{-i}. As r_J >= 1 = rho_0, sum over { |v_{J,j}| < rho_0 a_j } of a_j^2 <= e^{-X}. Lemma 3.3 with r = rho_{i-1}, r' = rho_i, theta = rho_{i-1}/2 >= 6 rho_{i-1} eta (since eta <= 1/12) gives successively vectors with sum over { |v_j| < rho_i a_j } of a_j^2 <= e^{-X(3/2)^i}; the multiples of K increase by at most sum_{i >= 1} 6 rho_{i-1} = 12 in total. Let I >= 0 be the least integer with X (3/2)^I > ln(2m). For i = I the set { |v_j| < rho_I a_j } has a^2-mass < 1/(2m) <= min_j a_j^2, so it is empty. Thus some v in (C_1 + 12) K has |v_j| >= 2^{-I} a_j for all j. Here I = 0 if X > ln(2m), and I <= 1 + ln( ln(2m)/X )/ln(3/2) otherwise; so 2^I <= 2( 1 + (ln(2m)/X)^kappa ).

By the reduction, L(K) <= sqrt(2) (C_1 + 12) 2^I. Since ln(2m) <= ln(em) and X >= e^{1/(30 eta)} = e^{1/(30 sqrt(2) sqrt(eps))}, this is (a), with c_0 any number not larger than 1/288 (then also c_0 <= 1/(30 sqrt 2)). QED

*Remark on kappa.* If Lemma 3.3 is stopped at delta <= Phi_0^p instead of Phi_0^{3/2}, 1 < p < 2, the cost of a scale becomes at most 6 r Phi_0^{(2-p)/2}, which is still summable, and the number of halvings is at most ln(ln(2m)/X)/ln p + 1. So kappa can be replaced by ln 2/ln p, which is as close to 1 as we like, with C depending on p.

**Proof of Theorem 1(b).** Let eps <= c_0 with c_0 so small that eta = sqrt(2 eps) <= 1/144. Put y = eta^{-1/2} >= 12, beta = eta^{1/2} = 1/y, t = eta^{1/8}.

Let a >= 0, |a|_2 = 1, and a'_j = (1 + t^2)^{-1/2} max(a_j, t m^{-1/2}). Then |a'|_2 <= 1, a'_j^2 >= t^2/(2m) and a <= (1+t^2)^{1/2} a'. Write a for a'. Let v_0 = w in K be the vector of Lemma 3.1 for b = a. As before |w| >= a + e with |e|_2 <= eta, so |w_j| < (1 - beta) a_j only if |e_j| > beta a_j; hence sum over { |v_{0,j}| < (1 - beta) a_j } of a_j^2 <= eta^2/beta^2 = eta.

Let J = floor(y/6) >= 2 and r_i = 1 - beta - 6 eta i for 0 <= i <= J. Since 6 eta J <= eta y = beta, we have 0 < 1 - 2 beta <= r_i <= 1. Lemma 3.3 with r = r_{i-1}, r' = r_i, theta = 6 eta >= 6 r_{i-1} eta gives v_i with sum over { |v_{i,j}| < r_i a_j } of a_j^2 <= eta^{(3/2)^i}, and v_J is in ( 1 + 6 sum_{i >= 0} eta^{(3/2)^i/4} ) K, which is contained in ( 1 + C_2 eta^{1/4} ) K because eta <= 1/144.

Since (3/2)^J >= (2/3)(3/2)^{y/6} >= (2/3) e^{y/15} and ln(1/eta) >= ln 144 > 9/2, the last sum (for i = J) is at most exp( -(2/3) ln(1/eta) e^{y/15} ) <= exp( -3 e^{y/15} ). If ln(em) <= exp( c_0 eps^{-1/4} ) with c_0 <= 2^{-1/4}/15, then ln(2m) <= ln(em) <= e^{y/15}, because y = (2 eps)^{-1/4}. Also ln(1/t^2) = (1/2) ln y <= e^{y/15} for y >= 12. So ln(2m/t^2) <= 2 e^{y/15} < 3 e^{y/15}, that is exp(-3 e^{y/15}) < t^2/(2m) <= min_j a_j^2, and the set { |v_{J,j}| < r_J a_j } is empty. Hence v_J in (1 + C_2 eta^{1/4}) K has |v_{J,j}| >= (1 - 2 beta) a_j for all j, and

L(K) <= (1 + t^2)^{1/2} (1 + C_2 eta^{1/4}) (1 - 2 beta)^{-1} <= 1 + C_3 eta^{1/4} <= 1 + C eps^{1/8},

since t^2 = eta^{1/4} and beta = eta^{1/2} <= 1/12. QED

## 4. Proof of Theorem 2

Fix n >= 4/eps^2 and let H be a finite n-uniform hypergraph with vertex set V = [m], chromatic number > 2^N, and no Berge cycle of length <= 4n/eps^2 (Erdos-Hajnal; Lovasz). A Berge cycle of length k >= 2 consists of distinct vertices v_1, ..., v_k and distinct edges E_1, ..., E_k with v_i, v_{i+1} in E_i (indices mod k); in particular two different edges have at most one common vertex. Chromatic number > 2^N means: every map from V to a set of 2^N colours is constant on some edge.

**Lemma 4.1.** For every b >= 0 with |b|_2 = 1 there is a sign vector s^b in {-1,1}^V with | sum_{j in E} s^b_j b_j | <= eps sqrt(n) for every edge E of H.

Proof. Let W = { j : b_j > eps/(2 sqrt n) }. Since sum_j b_j^2 = 1, |W| < 4n/eps^2. For every edge E, sum_{j in E \ W} b_j <= n eps/(2 sqrt n) = eps sqrt(n)/2. Let T be the family of sets E cap W with |E cap W| >= 2, E an edge. A cycle in the bipartite incidence graph between W and T would be a Berge cycle of H whose vertices are distinct elements of W, so its length would be at most |W| < 4n/eps^2; hence this incidence graph is a forest. Root every component of it that contains a set of T at a vertex of W, and assign signs going away from the roots: the root gets the sign +. When a set F in T is reached, exactly one of its elements (its parent) already has a sign; give signs to the other elements of F one after another, always opposite to the sign of the current partial sum of s_j b_j over the elements of F signed so far (or + if this sum is 0). Then every partial sum over F has absolute value at most max_{j in F} b_j <= 1. All remaining vertices get the sign +. For an edge E we get | sum_{j in E cap W} s_j b_j | <= 1 (trivially if |E cap W| <= 1), so | sum_{j in E} s_j b_j | <= 1 + eps sqrt(n)/2 <= eps sqrt(n), because eps sqrt(n) >= 2. QED

Let K be the closed convex hull of { s^b b, -s^b b : b >= 0, |b|_2 = 1 }. K is a compact convex symmetric subset of B_2^m. For b >= 0, |b|_2 = 1, the vector v = s^b b in K has sum_j b_j|v_j| = |b|_2^2 = 1, so d(K) >= 1, and d(K) <= 1 always. For a >= 0, |a|_2 = 1, the vector s^a a in K has |v_j| = a_j, so L(K) <= 1; and if v in lambda K has |v_j| >= a_j for all j then lambda >= |v|_2 >= 1. So d(K) = L(K) = 1.

Let tau^1, ..., tau^N be sign vectors. The map j -> (tau^1_j, ..., tau^N_j) uses at most 2^N values, so it is constant on some edge E. Let b = 1_E; |b|_2 = sqrt(n). For each i, tau^i is constant on E, so by the definition of K

h_K(tau^i b) = sup over c >= 0, |c|_2 = 1, of | sum_{j in E} tau^i_j s^c_j c_j | = sup_c | sum_{j in E} s^c_j c_j | <= eps sqrt(n) = eps |b|_2. QED

## 5. Proof of Proposition 3

Since L(K) > Lambda, there is a >= 0, |a|_2 = 1, such that no v in Lambda K has |v_j| >= a_j for all j. Coordinates with a_j = 0 impose no condition. Replace R^m by the coordinate subspace of the others and K by its projection onto it; its support function is the restriction of N, and the hypotheses are kept. So assume a_j > 0 for all j. Note a_j <= 1.

*Step 1: a vector for each sign pattern.* Let tau in {-1,1}^m. The compact convex set Lambda K and the closed convex set Q = { v : tau_j v_j >= a_j for all j } are disjoint, so there is x != 0 with Lambda N(x) = max_{Lambda K} <x,.> < inf_Q <x,.>. The infimum is finite only if tau_j x_j >= 0 for all j; so x = tau b with b >= 0, b != 0, and inf_Q <x,.> = sum_j a_j b_j > 0. After scaling, sum_j a_j b^tau_j = 1 and N(tau b^tau) < 1/Lambda.

*Step 2: a random walk.* Put sigma_tau = sum_j b^tau_j/a_j. Since a_j <= 1, sigma_tau >= sum_j a_j b^tau_j = 1, so t_tau := 1/sigma_tau is in (0,1]. Let tau^(0) be any sign vector; from the state tau, change the sign of coordinate j with probability b^tau_j/(a_j sigma_tau). Let Z_k = tau^(k) a, so Z_k has coordinates +-a_j and N(Z_k) <= |Z_k|_2 = 1. Given tau^(k) = tau,

E[ Z_{k+1} - Z_k ] = - (2/sigma_tau) sum_j tau_j b^tau_j e_j = -2 t_tau tau b^tau, of N-norm < 2 t_tau/Lambda;
E[ N(Z_{k+1} - Z_k)^2 ] = sum_j ( b^tau_j/(a_j sigma_tau) ) 4 a_j^2 N(e_j)^2 >= 4 c^2 t_tau.

*Step 3: the martingale.* Let t_k = t_{tau^(k)}, let nu be the least k with t_0 + ... + t_{k-1} >= Lambda, and D_k = sum_{i < min(k,nu)} E[ Z_{i+1} - Z_i | tau^(i) ]. Since the finitely many numbers t_tau are positive, nu is bounded, and t_0 + ... + t_{nu-1} < Lambda + 1. The process W_k = Z_{min(k,nu)} - D_k is a martingale (a stopped martingale), D_k is predictable, and N(D_k) <= (2/Lambda)(Lambda + 1) <= 3, so N(W_k) <= 4. For k < nu put d = W_{k+1} - W_k and D = E[ Z_{k+1} - Z_k | tau^(k) ]. From N(Z_{k+1} - Z_k)^2 <= 2 N(d)^2 + 2 N(D)^2,

E[ N(d)^2 | tau^(k) ] >= 2 c^2 t_k - 4 t_k^2/Lambda^2 >= ( 2 c^2 - 4/Lambda^2 ) t_k >= c^2 t_k,

because t_k <= 1 and Lambda >= 2/c. Summing, sum_k E N(W_{k+1} - W_k)^2 >= c^2 E( t_0 + ... + t_{nu-1} ) >= c^2 Lambda. This proves the first statement (Z changes exactly one coordinate at each step before nu).

*Step 4: martingale cotype 2.* If L(K) > 16 M^2/c^2 (which is >= 2/c since M >= 1 >= c), apply the first statement with some Lambda in ( 16 M^2/c^2, L(K) ). We get c^2 Lambda <= M^2 sup_k E N(W_k)^2 <= 16 M^2, a contradiction. QED

## 6. Relation to the sheets

- N141: by the reduction on the sheet, N141 is equivalent to FD-Q3 together with N142. For d(K) >= 1 - eps, Theorem 1 gives a bound that does not depend on m only for ln(em) <= e^{c_0/sqrt(eps)}. For a fixed eps the bound of Theorem 1(a) tends to infinity with m, so it does not give a positive answer for any class of infinite systems. N141 is open.
- N142: Theorem 1 does not contribute; it gives no bound that is uniform over all finite subsystems of an infinite system with a fixed eps. N142 is open.
- Bodies with d(K) >= 1 - eps and L(K) > 2C exist only in dimensions with ln(em) > e^{c_0/sqrt(eps)}. By Proposition 3, a family of bodies with d(K) >= c and unbounded L(K) needs norms h_K with unbounded martingale cotype 2 constants, and the witnesses are martingales whose steps are +-2 a_j e_j up to a bounded drift.
- Theorem 2 does not concern L itself. It excludes a natural strategy for FD-Q3 (sign patterns chosen from a bounded list, before the target a is known).

## 7. Obstruction report

**The smallest open case.** (ML) There are c_1 < 1 and C_1 < infinity such that L(K) <= C_1 for every m and every compact convex symmetric K in B_2^m with d(K) >= c_1.

(ML) is weaker than FD-Q3, and it seems to contain the main difficulty: for a fixed c_1 < 1 and m -> infinity, the arguments known so far (the logarithmic theorem and the proof of Theorem 1) work through about lnln m scales and lose a factor > 1 at each scale beyond the first eps^{-1/2} or so.

**Where the proof of Theorem 1 stops.** For d(K) = c fixed, Lemma 3.1 only gives | |w| - b' |_2^2 <= 2(1 - c). The part of w off the support of b can then have square norm of constant order, and after multiplication by 3 r sqrt(delta) it is comparable to the mass delta of the failing set. In step (iv) of Lemma 3.2 this part has to be paid by the decrease delta of the potential on S. In this argument that forces theta >= C(c) r, so the threshold drops by a fixed factor at every scale. Since in one scale the failing mass decreases only from Phi to Phi^p with p < 2, about lnln m scales are needed, and the product of the factors is a power of ln m. For d(K) = 1 - eps the square norm of the part of w off the support is at most 2 eps, so theta can be as small as 12 sqrt(2 eps). Then about eps^{-1/2} scales can be passed with a total drop of the threshold at most 1, and after them the failing mass is at most exp(-exp(c eps^{-1/2})). This is the content of Theorem 1.

**Ideas tried.**
1. *One sign pattern, or a bounded list of sign patterns, for all b* (a fixed point or minimax argument on the group of signs). Impossible by Theorem 2, even if d(K) = L(K) = 1.
2. *Product maximization* (the method of the complex plank theorem): a maximizer v* over K of sum_j ln|v_j| satisfies sum_j v_j/v*_j <= m for all v in K. In a complex Hilbert space the second-order condition at the maximum gives a lower bound for |v*| at every coordinate (this is the complex plank theorem). For general K there is no smoothness and no second-order information of this kind; our attempts gave at most estimates for the size of the level sets { |v*| < s }.
3. *Bang's lemma for non-symmetric matrices.* Side question: is there an absolute R such that for every real m x m matrix M with unit diagonal some x in [-R,R]^m has |(Mx)_j| >= 1 for all j? For symmetric M, R = 1 (Bang). The matrices M = sum_{k<m} q^k P^k, P a cyclic shift with one sign change (P^m = -1), need R = (1+q)/(1+q^m), and the maximum over q tends to 2 as m grows; local numerical searches in dimensions m <= 6 found no matrix that needs more than the maximum of this family for the same m. (Related: Ball's theorem for non-symmetric matrices is the version with sum |x_j| <= 1 and lower bounds w_j with sum w_j = 1.) A negative answer would not by itself give a counterexample to FD-Q3: a linear image of a cube need not satisfy (D) for weights b concentrated on few coordinates.
4. *Random walks on sign patterns.* This gives Proposition 3; it gives no bound for norms without martingale cotype 2.
5. *Random selections.* A body with d(K) >= c contains the convex hull of vectors +-v_b, b >= 0, where v_b has the component c b' s_b with some signs s_b and some error of norm at most sqrt(1 - c^2) orthogonal to it. For signs and errors chosen independently at random, many b with nearly the same sign pattern can be averaged and their errors cancel; so random selections do not seem to give counterexamples (heuristic, not proved).

**Evidence.** For a positive answer: all known classes (unconditional bodies, ellipsoids, images of L^p balls, 2-uniformly convex norms, subspaces of L^1), the logarithmic theorem, and Theorem 1. For a negative answer: none; no body with an L(K) that grows with m at a fixed d(K) was found.

## 8. Literature

Search on 22 December 2026: Nazarov, St. Petersburg Math. J. 9 (1998), 407-419; Verreault's survey of plank theorems, arXiv:2203.05540 (version of October 2025); Ball, arXiv:math/9201218; the paper arXiv:2201.08823 on Bang's lemma for pairs of vectors, which gives the symmetrized inequality only. No statement about coefficient bodies with d(K) close to 1, and nothing like Theorem 2 in this setting, was found. Hypergraphs: P. Erdos, A. Hajnal, On chromatic number of graphs and set-systems, Acta Math. Acad. Sci. Hungar. 17 (1966), 61-99; L. Lovasz, On chromatic number of finite set-systems, ibid. 19 (1968), 59-67. Martingales: G. Pisier, Martingales with values in uniformly convex spaces, Israel J. Math. 20 (1975), 326-350.

## 9. How to attack this report

- Lemma 3.2: the concavity of g_j(t) - t^2/(theta^2 a_j^2) including the corners; the use of both signs in (iii) and (iv); the factor 3r and the condition theta >= 6 r eta.
- Lemma 3.3: the number of steps and the Cauchy-Schwarz estimate of the cost.
- Theorem 1: the reduction to a_j^2 >= 1/(2m) (resp. t^2/(2m)); the passage from the first to the second phase; the constant in X; in (b) the inequality ln(2m/t^2) < 3 e^{y/15}.
- Theorem 2: the exact definition of girth for hypergraphs (cycles of length 2 included) and the existence theorem; the forest argument in Lemma 4.1; that h_K is computed on the generating vectors.
- Proposition 3: the stopping time and the bound t <= 1; the constant in the martingale cotype inequality (no term for W_0 is used).
- Code: `code_A/check_near_isometric.py` tests Lemma 3.2 and the whole procedure with an adversarial oracle for the vectors w (output `check_near_isometric.txt`); `code_A/check_lin_facts.py` checks the numbers in Section 7, item 3.

## 10. Text for the sheets (LaTeX)

For N141, "Our progress" (use the next free item numbers in place of (x) and (xi)):

```latex
\item[(x)] \emph{Bodies with $d(K)$ close to $1$.} There are absolute constants $c_0,C>0$ such that $d(K)\ge1-\varepsilon$ with $0<\varepsilon\le c_0$ implies $L(K)\le C\bigl(1+(e^{-c_0/\sqrt\varepsilon}\ln(em))^{\kappa}\bigr)$, $\kappa=\ln2/\ln\frac32$, and $L(K)\le1+C\varepsilon^{1/8}$ if $\ln(em)\le\exp(c_0\varepsilon^{-1/4})$. So, for $d(K)\ge1-\varepsilon$, $L(K)$ is bounded by an absolute constant in all dimensions with $\ln(em)\le e^{c_0/\sqrt\varepsilon}$; the bound of the logarithmic theorem is not bounded in this range.
\item[(xi)] \emph{Signs cannot be chosen from a bounded list.} For every $\varepsilon>0$ and $N$ there is a body $K$ with $d(K)=L(K)=1$ such that for any $N$ sign vectors $\tau^1,\dots,\tau^N$ some $b\ge0$, $b\ne0$, has $\max_{v\in K}\langle\tau^ib,v\rangle\le\varepsilon|b|_2$ for all $i\le N$. The proof uses hypergraphs with large chromatic number and large girth (Erd\H{o}s--Hajnal, Lov\'asz).
```

For the paragraph "Still open" of N141 and N142:

```latex
The core FD-Q3 is open even for bodies with $d(K)\ge c_1$ for some fixed $c_1<1$ (is $L(K)$ then bounded?). A counterexample needs norms $h_K$ with unbounded martingale cotype $2$ constants: if $L(K)>\Lambda\ge2/c$ and $h_K(e_j)\ge c$, then for some unit $a\ge0$ there is a martingale in $(\mathbb R^m,h_K)$, bounded by $4$, whose steps are $\pm2a_je_j$ up to a total drift of norm at most $3$, with $\sum_k\mathbf E\,h_K(W_{k+1}-W_k)^2\ge c^2\Lambda$.
```
