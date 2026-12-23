Curated by Paata Ivanisvili

# Constructor report A: averages of the fundamental polynomials of tau-Leja points on uniformly perfect sets (target `leja-complex-3`, problem N162)

Written 22 December 2026, 00:30-00:50 PT (Pacific time).
Status line: **PARTIAL; Theorems D, E and Proposition F PROVED** (complete proofs below).
- *Theorem D.* For every K with a Hoelder continuous Green function (in particular every uniformly perfect K in C) and every tau-Leja sequence of K: the geometric mean over k < n of ||L_{k,n}||_K is at most exp(C log^2 n)
  for every n, and at most n^{C/eps} for all n outside a set of upper density <= eps. For most pairs (k,n), k < n <= N, ||L_{k,n}||_K <= N^{C}.
- *Theorem E.* On the same sets, log|w_n| = n (g_K + log cap K) + O(log^2 n) on compact subsets of the outer domain, and the power sums of the nodes are n int t^m d mu + O(log^2 n).
- *Proposition F.* Polynomial growth of Lambda_n forces polynomial growth of ||w_n||_K/(cap K)^n; and polynomial growth of Lambda_n is equivalent to |w_n'(x_k)| >= n^{-C} ||w_n||_K for all k < n.
Not claimed: polynomial growth of Lambda_n itself for general uniformly perfect K (question N162 (ii) stays open; exact obstruction and list of open cases in `NOTE.md`).
Input: Theorem C and Lemmas 2, 3 of `targets/leja-complex-2/constructor_A.md` (hostile audit and blind reconstruction done, found correct).

---

## 1. Claims (self-contained)

**Setting.** K in C is an infinite compact set, ||f||_K = max_K |f|, c = cap K > 0, mu the equilibrium measure of K, Omega the unbounded component of C \ K, g_K the Green function of Omega with pole at infinity, extended by 0 to C \ Omega.
**(H)**: g_K(z) <= A dist(z,K)^b if dist(z,K) <= 1, with constants A >= 1, 0 < b <= 1. Every uniformly perfect compact set satisfies (H).
Let tau in (0,1]. A *tau-Leja sequence of K* is a sequence x_0, x_1, ... in K with |w_m(x_m)| >= tau ||w_m||_K for all m >= 1, w_0 = 1, w_m(z) = prod_{j<m}(z-x_j) (x_0 is arbitrary; the points are pairwise distinct).
L_{k,n}(z) = prod_{j<n, j!=k} (z-x_j)/(x_k-x_j) for k < n, Lambda_n = max_{z in K} sum_{k<n} |L_{k,n}(z)|, M_n = log(||w_n||_K/c^n) for n >= 1, M_0 = 0, and
a_n = (1/n) sum_{k<n} log ||L_{k,n}||_K (all terms are >= 0, since L_{k,n}(x_k) = 1). For a finite signed Borel measure lambda on K: |lambda| its total variation, U^lambda(x) = int log|x-t| d lambda(t).

> **Theorem D.** Let K satisfy (H). There is C, depending only on A, b, tau, cap K, diam K, such that for every tau-Leja sequence of K:
> 1. a_n <= M_n + C log n and a_n <= C log^2 n for all n >= 2. Hence for n >= 2 and eps in (0,1), at most eps n of the k < n satisfy ||L_{k,n}||_K > exp((C/eps) log^2 n).
> 2. sum_{n<=N} a_n <= C N log N for all N >= 2.
> 3. For eps in (0,1) and N >= 2, at most eps N^2 of the pairs (k,n), 0 <= k < n <= N, satisfy ||L_{k,n}||_K > N^{C/eps}.
> 4. For every eps in (0,1) there is a set E_eps of positive integers of upper density <= eps with a_n <= (C/eps) log n for all n >= 2, n not in E_eps. For these n and every eps' in (0,1), at most eps' n of the k < n satisfy ||L_{k,n}||_K > n^{C/(eps eps')}.
>
> **Theorem E.** Let K satisfy (H) and let (x_j) be a tau-Leja sequence of K.
> 1. For every compact F in Omega u {infinity} there is C_F with |log|w_n(z)| - n(g_K(z) + log c)| <= C_F log^2 n for all n >= 2 and z in F, z != infinity.
> 2. For every m >= 1 there is C_m with |sum_{j<n} x_j^m - n int t^m d mu(t)| <= C_m log^2 n for all n >= 2.
> 3. If lambda is a finite signed Borel measure on K with |lambda| <= B mu, then U^lambda is finite and continuous on K, and |sum_{m<=j<n} U^lambda(x_j) - (n-m) lambda(K) log c| <= 2B(M_m + M_n) for 0 <= m < n.
> (C_F and C_m depend also on K and tau.)
>
> **Proposition F.** Let K satisfy (H) and let (x_j) be a tau-Leja sequence of K.
> 1. M_n <= log(1 + Lambda_n) + log(diam K) + A + (1/b) log n for all n >= 1. So Lambda_n <= n^{C_1} for all n >= 2 implies ||w_n||_K <= c^n n^{C_2} for all n >= 2.
> 2. Lambda_n <= n^{C_1} for all n >= 2 and some C_1, if and only if |w_n'(x_k)| >= n^{-C_2} ||w_n||_K for all n >= 2, k < n and some C_2.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem D (1)-(4) | [proved], Section 4; uses Theorem C, Lemma 2 and Lemma 3 of leja-complex-2 |
| Theorem E (1)-(3) | [proved], Section 5; (1), (2) use Theorem C |
| Proposition F (1), (2) | [proved], Section 6 ((1) was already noted in the errata of leja-complex-2) |
| Numerical checks | [numerical], Section 7, not used |

References. [LC2] `targets/leja-complex-2/constructor_A.md`. [P] I. E. Pritsker, Ark. Mat. 49 (2011), 149-173, arXiv:1307.6076. [Si] J. Siciak, Colloq. Math. 16 (1967), 49-59, DOI 10.4064/cm-16-1-49-59.
[Po] C. Pouchol, arXiv:2607.01836. [St] S. Steinerberger, Mathematika 67 (2021), 553-568, arXiv:2006.10708. [R] T. Ransford, *Potential Theory in the Complex Plane*, Cambridge 1995.

## 3. Preliminaries

l0 = log(1/tau) >= 0, log^+ t = max(log t, 0). Known facts:
(P1) Bernstein-Walsh: |p(z)| <= ||p||_K e^{m g_K(z)} for polynomials p of degree <= m, z in C [R, Thm 5.5.7].
(P2) ||p||_K >= c^m for monic p of degree m [R, Thm 5.5.4]. So M_n >= 0 for all n >= 0.
(P3) Under (H) every point of the outer boundary dOmega is regular, g_K is continuous on C, and int log|z-t| d mu(t) = g_K(z) + log c for all z in C. In particular U^mu = log c on K.
(P4) mu is the harmonic measure of Omega u {infinity} at infinity (a domain of the sphere) [R, Section 4.3].

Facts proved in [LC2] for K with (H), C depending only on A, b, tau, c, diam K:
(LC-2) [LC2, Lemma 2] For distinct y_1, ..., y_q in K, q >= 1: sum_{i<j} log|y_i-y_j| <= (q^2/2) log c + (q/(2b)) log q + Aq/2.
(LC-3) [LC2, Lemma 3 with s = 0, M_0 = 0] sum_{j<m} M_j <= m L_m for m >= 1, L_m = l0 + (1/(2b)) log m + A/2 + (1/2) log^+ c. (With s = 0 this is an averaging argument of [St].)
(LC-C) [LC2, Theorem C] M_m <= C log^2 m for all m >= 2.

**Lemma 1.** Under (H), for a tau-Leja sequence, n >= 1 and k < n: ||L_{k,n}||_K <= e^A n^{1/b} ||w_n||_K / |w_n'(x_k)|.

*Proof.* w_n'(x_k) = prod_{j<n, j!=k}(x_k-x_j) != 0, and L_{k,n} = q/w_n'(x_k) with the polynomial q(z) = w_n(z)/(z-x_k). Let r = n^{-1/b} <= 1. If z in K and |z-x_k| >= r, then |q(z)| <= n^{1/b} ||w_n||_K.
If |z-x_k| < r, the maximum principle for q on the disc |zeta-x_k| <= r gives |q(z)| <= max_{|zeta-x_k|=r} |w_n(zeta)|/r. By (P1) and (H) (dist(zeta,K) <= |zeta-x_k| = r <= 1): |w_n(zeta)| <= ||w_n||_K e^{n A r^b} = e^A ||w_n||_K. QED

## 4. Proof of Theorem D

**Step 1 (the product of the derivatives).** For n >= 2
 sum_{k<n} log|w_n'(x_k)| = sum_{k<n} sum_{j<n, j!=k} log|x_k-x_j| = 2 sum_{0<=i<j<n} log|x_i-x_j| = 2 sum_{j=1}^{n-1} log|w_j(x_j)|.
By the tau-Leja property, log|w_j(x_j)| >= log||w_j||_K - l0 = j log c + M_j - l0 for j >= 1. Hence
 (1/n) sum_{k<n} log|w_n'(x_k)| >= (n-1) log c + (2/n) sum_{j=1}^{n-1} M_j - 2 l0.   (4.1)

**Step 2 (part 1).** By Lemma 1, log||L_{k,n}||_K <= A + (1/b) log n + log||w_n||_K - log|w_n'(x_k)|. Average over k < n and use (4.1) and log||w_n||_K = n log c + M_n:
 a_n <= A + (1/b) log n + log c + 2 l0 + M_n - (2/n) sum_{j=1}^{n-1} M_j.   (4.2)
Since M_j >= 0, a_n <= M_n + (1/b) log n + C_0 with C_0 = A + 2 l0 + log^+ c. For n >= 2 this is <= M_n + C log n, and by (LC-C) it is <= C log^2 n (log n >= log 2).
Let eps in (0,1), n >= 2. Since every log||L_{k,n}||_K is >= 0, the number of k < n with log||L_{k,n}||_K > T is at most n a_n / T. With T = (C/eps) log^2 n it is at most eps n.

**Step 3 (part 2).** a_1 = 0, because L_{0,1} = 1. By the bound a_n <= M_n + (1/b) log n + C_0 and (LC-3) with m = N+1, for N >= 2
 sum_{n<=N} a_n <= N((1/b) log N + C_0) + sum_{n=0}^{N} M_n <= N((1/b) log N + C_0) + (N+1) L_{N+1} <= C N log N.

**Step 4 (part 3).** Let C be the constant of part 2, eps in (0,1), N >= 2, T = (C/eps) log N. For n <= N, the number of k < n with log||L_{k,n}||_K > T is at most n a_n/T <= N a_n/T. Summing over n <= N, the number of pairs (k,n) with k < n <= N and ||L_{k,n}||_K > e^T = N^{C/eps} is at most (N/T) C N log N = eps N^2.

**Step 5 (part 4).** Let C be the constant of part 2 and C' = 8C. For eps in (0,1) let E_eps = {n >= 2 : a_n > (C'/eps) log n}. Let p >= 2. For 2^{p-1} < n <= 2^p we have log n >= (p-1) log 2 >= (1/2) log 2^p, so by part 2
 |E_eps n (2^{p-1}, 2^p]| <= sum_{n<=2^p} a_n / ((C'/(2 eps)) log 2^p) <= 2 C eps 2^p / C' = eps 2^p/4.
Summing over the dyadic intervals, |E_eps n [1, 2^p]| <= 2 + eps 2^p/2. For N >= 4 choose p with 2^{p-1} < N <= 2^p; then |E_eps n [1,N]| <= 2 + eps N. So the upper density of E_eps is at most eps.
If n >= 2, n not in E_eps, and eps' in (0,1), then at most n a_n / ((C'/(eps eps')) log n) <= eps' n indices k < n satisfy log||L_{k,n}||_K > (C'/(eps eps')) log n. Replace C by C' in the statement. QED

*Remarks.* (1) log Lambda_n >= a_n, because Lambda_n >= max_k ||L_{k,n}||_K. So a_n is a lower bound for log Lambda_n, and Theorem D bounds this lower bound, not log Lambda_n.
(2) Part 2 also gives: for every function omega(n) -> infinity there is a set of n of density 1 along which all but o(n) of the L_{k,n}, k < n, have norm <= n^{omega(n)}. Indeed let v(n) = inf_{m>=n} omega(m)^{1/2}, a nondecreasing function with v -> infinity. As in Step 5, the set {n : a_n > v(n) log n} has density 0
(in (2^{p-1}, 2^p] it has at most 2 C 2^p/v(2^{p-1}) elements), and for the other n at most n a_n/(omega(n) log n) <= n v(n)/omega(n) <= n/omega(n)^{1/2} indices k satisfy log||L_{k,n}||_K > omega(n) log n.

## 5. Proof of Theorem E

**Part 3.** Let nu be a positive measure on K with nu <= B mu. For x in C the function t -> log|x-t| is mu-integrable: it is bounded above on K, and int log|x-t| d mu(t) = g_K(x) + log c > -infinity. So U^nu(x) is finite. The logarithmic potential of a finite positive measure with compact support is upper semicontinuous on C. Since U^mu is continuous (P3),
U^nu = B U^mu - U^{B mu - nu} is also lower semicontinuous. So U^nu is continuous on C. This applies to lambda^+ and lambda^- (both <= B mu), so U^lambda is continuous. Also mu has no atoms, since U^mu is finite everywhere.
For n >= 0 put V_n(t) = log|w_n(t)| - n log c for t in K (V_0 = 0; V_n = -infinity at the nodes, a mu-null set). Then V_n <= M_n on K, and int V_n d mu = sum_{j<n} U^mu(x_j) - n log c = 0 by (P3), since x_j in K. Hence
 int |V_n| d mu = 2 int V_n^+ d mu - int V_n d mu <= 2 M_n.   (5.1)
By Fubini (finite sums), sum_{j<n} U^lambda(x_j) = int log|w_n(t)| d lambda(t), so sum_{j<n} U^lambda(x_j) - n lambda(K) log c = int V_n d lambda, and by (5.1) its absolute value is <= int |V_n| d|lambda| <= B int |V_n| d mu <= 2 B M_n. Subtract the same relation for m. QED

**Lemma 2 (balayage of a point).** Let z in Omega and let omega_z be the harmonic measure of Omega u {infinity} at z. Then U^{omega_z}(x) = log|z-x| - g_K(z) for all x in K.

*Proof.* By Harnack's inequality for the positive harmonic functions zeta -> omega_zeta(E) on Omega u {infinity} (E a Borel subset of dOmega), and by (P4), omega_z <= H mu with a constant H = H(z). By the argument in part 3, U^{omega_z} is continuous on C.
(i) Let x in K \ dOmega. Then x is not in the closure of Omega (K does not meet Omega). The function h(zeta) = log|zeta-x| - g_K(zeta) is continuous on the closure of Omega u {infinity} in the sphere (value log c at infinity, by (P3)) and harmonic in Omega u {infinity}, and g_K = 0 on dOmega.
Since all boundary points are regular, h(z) = int h d omega_z = int log|zeta-x| d omega_z(zeta) = U^{omega_z}(x).
(ii) Let x' in Omega, x' != z, and let g(.,x') be the Green function of Omega u {infinity} with pole x', extended by 0 to dOmega; it is continuous on the closure, away from x', by regularity. The function h(zeta) = log|zeta-x'| - g_K(zeta) + g(zeta,x') is harmonic in Omega u {infinity} (the logarithmic poles at x' cancel) and continuous on its closure, with boundary values log|zeta-x'|.
So U^{omega_z}(x') = log|z-x'| - g_K(z) + g(z,x').
(iii) Let x in dOmega, and x' -> x with x' in Omega. Then g(z,x') = g(x',z) -> 0 by regularity of x, and U^{omega_z}(x') -> U^{omega_z}(x) by continuity. So the claim holds at x. QED

**Part 1.** Let F be a compact subset of Omega u {infinity}. By Harnack's inequality and (P4) there is H = H(F) with omega_z <= H mu for all z in F. Let z in F, z != infinity. By Lemma 2, log|w_n(z)| = sum_{j<n} log|z-x_j| = sum_{j<n} U^{omega_z}(x_j) + n g_K(z).
Part 3 with lambda = omega_z (a probability measure, B = H) and m = 0 gives |log|w_n(z)| - n(g_K(z) + log c)| <= 2 H M_n <= C_F log^2 n for n >= 2, by (LC-C). QED
(The upper bound, with M_n instead of 2 H M_n, is (P1). A lower bound of this kind, with H depending on z, also follows from (LC-C) and Harnack's inequality for the harmonic function n g_K + log||w_n||_K - log|w_n| on Omega, see [Si, (2.12)].)

**Part 2.** Let R = 1 + max_K |t| and F = {|z| >= R} u {infinity}, a compact subset of Omega u {infinity}. For |z| >= R, expand in 1/z: log|w_n(z)| = n log|z| - Re sum_{m>=1} p_m(n)/(m z^m) with p_m(n) = sum_{j<n} x_j^m, and by (P3)
g_K(z) + log c = log|z| - Re sum_{m>=1} q_m/(m z^m) with q_m = int t^m d mu(t). So D(z) := log|w_n(z)| - n(g_K(z) + log c) = -Re sum_{m>=1} (p_m(n) - n q_m)/(m z^m) for |z| >= R. By part 1, |D| <= C_F log^2 n on |z| = R.
The coefficient of e^{-i m theta} in the Fourier series of D(R e^{i theta}) is -(p_m(n) - n q_m)/(2 m R^m), and its modulus is at most max_{|z|=R} |D|. Hence |p_m(n) - n q_m| <= 2 m R^m C_F log^2 n. QED

## 6. Proof of Proposition F

*Part 1.* Let T_n be a monic polynomial of degree n with minimal norm on K. T_n - sum_{k<n} T_n(x_k) L_{k,n} is monic of degree n and vanishes at the n distinct points x_0, ..., x_{n-1}, so it equals w_n. Hence ||w_n||_K <= (1 + Lambda_n) ||T_n||_K. (The same identity is used in [Po, (10)].)
Let y_1, ..., y_n in K maximize prod_{i<l} |y_i-y_l|; they are distinct, because K is infinite. Let F_n(z) = prod_i (z-y_i). For z in K and each i, replacing y_i by z does not increase the product, so prod_{l!=i} |z-y_l| <= prod_{l!=i} |y_i-y_l| = |F_n'(y_i)|, and |F_n(z)| <= diam(K) |F_n'(y_i)|. Taking the geometric mean over i,
||T_n||_K <= ||F_n||_K <= diam(K) (prod_i |F_n'(y_i)|)^{1/n} = diam(K) exp((2/n) sum_{i<l} log|y_i-y_l|) <= diam(K) c^n e^A n^{1/b} by (LC-2) with q = n.
So M_n <= log(1+Lambda_n) + log(diam K) + A + (1/b) log n. If Lambda_n <= n^{C_1} for n >= 2, the right side is <= C_2 log n for n >= 2. QED
*Part 2.* If |w_n'(x_k)| >= n^{-C_2} ||w_n||_K for all k < n, then Lemma 1 gives ||L_{k,n}||_K <= e^A n^{1/b + C_2} and Lambda_n <= n max_k ||L_{k,n}||_K <= n^{C_1} for n >= 2.
Conversely, let zeta in K with |w_n(zeta)| = ||w_n||_K > 0. Then zeta != x_k and |L_{k,n}(zeta)| = ||w_n||_K/(|zeta-x_k| |w_n'(x_k)|) >= ||w_n||_K/(diam(K) |w_n'(x_k)|). As |L_{k,n}(zeta)| <= Lambda_n <= n^{C_1}, |w_n'(x_k)| >= n^{-C_1} ||w_n||_K / diam K >= n^{-C_2} ||w_n||_K for n >= 2. QED

## 7. Edge cases and sanity checks

1. n = 1: a_1 = 0, and Prop. F.1 reads M_1 <= log 2 + log diam K + A, which is true: M_1 = log||z-x_0||_K - log c <= log diam K + A, because log c >= -A by (LC-2) with q = 1.
2. The constants in Theorem D do not depend on x_0, on the choices of the points, or on K beyond A, b, cap K, diam K. The nodes may lie in the interior of K (if tau < 1).
3. Theorem E.1 excludes z in K and in the bounded components of C \ K: there log|w_n(z)| can be -infinity or much smaller than n log c. In a bounded component, log|w_n| <= n log c + M_n by the maximum principle.
4. For K = the unit circle and tau = 1 with x_0 = 1, w_{2^p} = z^{2^p} - 1 for all p, so |log|w_n(z)| - n g_K(z)| is bounded along n = 2^p for fixed |z| > 1; Theorem E.1 is not sharp there.
5. Numerics (`code_A/checkD.py`, single process, circle and [-1,1] on grids of 6000 points, n <= 40 and every tenth n up to 300, tau = 1 (Leja), 0.5 (random choice among all points with |w_m| >= tau ||w_m||), 0.2 and 0.05 (adversary: nearest to the most crowded recent node)): inequality (4.2) (with 2(1-1/n) l0 in place of 2 l0),
   Prop. F.1, and Theorem E.3 on the circle with d lambda = cos theta d mu hold in all runs (largest left side minus right side: -1.69, -1.69, -0.92). At n = 300, a_n is between 0.06 and 2.15, while log Lambda_n is between 3.8 and 9.6. So in these runs the size of Lambda_n comes from few of the fundamental polynomials.
6. Theorem E.1 on K = [-1,1] at z = 2 (`code_A/checkE.py`, tau = 1, 0.5 (random choice), 0.1 and 0.02 (nearest to the last node), n <= 1000): with H = sup d omega_2/d mu = 1.73..., the ratio |log|w_n(2)| - n(g_K(2) - log 2)| / (2 H M_n) stayed below 0.13, and |sum_{j<n} x_j| (here int t d mu = 0) below 3.

## 8. Match with the sheet

Question N162 (precise restatement): for uniformly perfect K in C, prove polynomial growth of Lambda_n for Leja and tau-quasi Leja sequences.
- *Obtained.* For every uniformly perfect K, every tau and every starting point: polynomial bounds for most of the fundamental polynomials for most n (Theorem D.3, D.4), and a quasi-polynomial bound for their geometric mean for every n (D.1). So a failure of polynomial growth on some uniformly perfect K could only come from few fundamental polynomials or from few n:
  for every omega(n) -> infinity, along a set of n of density 1, all but o(n) of the L_{k,n} have norm <= n^{omega(n)} (Remark 2 in Section 4). Theorem E gives the off-K asymptotics of the Leja polynomials with a polylogarithmic error (before: O(n^{1/2} log n), [P, Theorem 2.2, Corollary 2.3]).
- *Not obtained.* A bound for max_k ||L_{k,n}||_K, that is, for Lambda_n, better than exp(C n^{1/2} log n) ([LC2, Theorem B]) for general uniformly perfect K. The obstruction (a local law for the nodes near a fixed node) and the exact list of open cases are in `NOTE.md`.

## 9. Literature

Read (relevant parts, arXiv or extracted texts): [Po], introduction and proof of Theorem 1.1 (its (10) is the first half of Prop. F.1; its (11)-(13) use the identity of Step 1 for a *lower* bound of Lambda_n; a text search found no upper bound for averages of ||L_{k,n}||); [Si], Section 2 with (2.12);
L. Bialas-Ciez, M. Kosek, M. Stawiska, arXiv:1709.06630v3, Theorem 3.19 (rate O(log n/n) for one suitably chosen fundamental polynomial per n, not for w_n); A. Irigoyen, arXiv:1411.5527, abstract and introduction (on the disc with tau = 1 all ||L_{k,n}|| are bounded, and most are close to 1); [St], abstract and Theorem 1 (discrepancy on the circle, O(log^2 N) on average over N);
[P], Theorem 2.2 and Corollary 2.3 as quoted in the errata of [LC2]. Searched on 22 December 2026 (five web searches, for example "average of fundamental Lagrange polynomials norms Leja points geometric mean", "Leja points asymptotics ... O(log^2 n)"),
in addition to the about 60 arXiv queries, zbMATH, Crossref, HAL and MathOverflow queries of the sweep of 21 December 2026.
- Theorem D: NEW AS FAR AS WE CAN TELL. The identity in Step 1 is classical (discriminant of the nodes); the averaging of M_n over n is Steinerberger's.
- Theorem E.1, E.2: NEW AS FAR AS WE CAN TELL as a rate; they are consequences of [LC2, Theorem C]. The Harnack argument for a lower bound off K is in [Si, (2.12)] (for any monic polynomials with zeros off Omega), and [P, Theorem 2.2, Corollary 2.3] has the rate O(n^{1/2} log n) for Leja points. Theorem E.3 uses the L^1(mu)-bound (5.1), which is elementary.
- Proposition F: part 1 is in the errata of [LC2], and its first half in [Po, (10)]; the bound for the Widom factors of sets with (H) (from Fekete points) is folklore as far as we know; part 2 is elementary.

## 10. Where an auditor should attack

1. The inputs from [LC2]: Theorem C and Lemma 3 (with s = 0) with constants that do not depend on n and on the sequence.
2. Lemma 1: the maximum principle is applied to q = w_n/(z-x_k) on a disc around x_k that may leave K, and (H) needs dist(zeta,K) <= 1.
3. Step 5: the passage from part 2 to upper density (the factor 8 and the boundary terms), and that E_eps is defined with a_n, not with Lambda_n.
4. Lemma 2 in Section 5 for points x of K on the outer boundary, in particular for K without interior (then every point of K lies on dOmega and only (ii), (iii) are used).
5. (5.1): int V_n d mu = 0 uses U^mu = log c at every node, which needs regularity of every point of K (true under (H)), not only quasi-everywhere.
6. Theorem E.2: the Fourier coefficient of D on |z| = R, including the factor 1/2.

## 11. Proposed sheet text (LaTeX)

```latex
\textbf{Averages of the fundamental polynomials (December 2026).} Let $K\subset\mathbb C$ be compact with a H\"older continuous Green function (for example, uniformly perfect), $\tau\in(0,1]$, and let $L_{k,n}$, $k<n$, be the fundamental Lagrange polynomials of a $\tau$-Leja sequence of $K$.

\noindent\textbf{Theorem D.} There is $C=C(K,\tau)$ such that $\frac1n\sum_{k<n}\log\|L_{k,n}\|_K\le C\log^2n$ for all $n\ge2$ and $\sum_{n\le N}\frac1n\sum_{k<n}\log\|L_{k,n}\|_K\le CN\log N$ for all $N\ge2$. Consequently, for all $\varepsilon\in(0,1)$ and $N\ge2$, all but at most $\varepsilon N^2$ of the pairs $(k,n)$ with $k<n\le N$ satisfy $\|L_{k,n}\|_K\le N^{C/\varepsilon}$.

\noindent\textbf{Theorem E.} If $w_n(z)=\prod_{j<n}(z-x_j)$ and $\mu$ is the equilibrium measure of $K$, then $\log|w_n(z)|=n(g_K(z)+\log\operatorname{cap}K)+O(\log^2n)$ uniformly on compact subsets of the unbounded component of $\mathbb C\setminus K$, and $\sum_{j<n}x_j^m=n\int t^m\,d\mu(t)+O_m(\log^2n)$ for every $m\ge1$.

\noindent\emph{Proof in brief.} The identity $\prod_{k<n}|w_n'(x_k)|=\prod_{1\le j<n}|w_j(x_j)|^2$ and the $\tau$-Leja property bound the geometric mean of $|w_n'(x_k)|$ from below by $(\operatorname{cap}K)^{n-1}\tau^2$. With $\|w_n\|_K\le(\operatorname{cap}K)^n\exp(C\log^2n)$ (previous theorem) and the averaging of $\log\|w_n\|_K$ over $n$ this gives Theorem~D. For Theorem~E one writes $\log|z-x|$, $x\in K$, as the potential of the harmonic measure at $z$ plus $g_K(z)$, and uses that the integral of $|\log|w_n|-n\log\operatorname{cap}K|$ against $\mu$ is at most $2\log(\|w_n\|_K/(\operatorname{cap}K)^n)$.

\noindent\emph{Remark.} Polynomial growth of $\Lambda_n$ implies $\|w_n\|_K\le(\operatorname{cap}K)^nn^{C}$; so the question for uniformly perfect sets contains the question whether the norms of the Leja polynomials are polynomial. Open: a polynomial bound for $\max_k\|L_{k,n}\|_K$ on general uniformly perfect $K\subset\mathbb C$.
```

## 12. Errata after the audit (22 December 2026; credit and wording; no statement and no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorems D, E and Proposition F correct as stated. The following texts complete the places named in them.

**F1 (Section 4, Step 1; Section 9).** C. Pouchol, arXiv:2607.01836, proof of Theorem 1.1, formula (12), is the product formula in the form prod_{k<n} |L_{k,n}(x_n)| = d_n^{n-1} / prod_{1<=k<n} d_k^2, d_k = |w_k(x_k)|/c^k. With d_k >= tau and d_n <= e^{M_n} it gives Theorem D.1 for the values |L_{k,n}(x_n)| in place of the norms, and
||L_{k,n}||_K <= C n^{1/b} |L_{k,n}(x_n)| by Lemma 1 and the tau-Leja property. Pouchol uses the formula for a lower bound of Lambda_n.

**F2 (Section 5, Theorem E.1, E.2).** Shorter proof of E.1: the function h = n g_K + log||w_n||_K - log|w_n| is harmonic and >= 0 on Omega u {infinity} by (P1), and h(infinity) = M_n; so 0 <= h <= H(z) M_n by Harnack's inequality. This is [Si, (2.12)] for Q_n = w_n; with (LC-C) it is E.1. Lemma 2 and part 3 are not needed for parts 1 and 2.
For Leja points the power sums were known with the error O((n log n)^{1/2}): [P, Corollary 2.5].

**F3 (Sections 8, 11).** Theorem D does not bound max_k ||L_{k,n}||_K and gives no new bound for Lambda_n, for any K or n. It is a short consequence of Theorem C of [LC2]. The proposed text of Section 11 is replaced by the text on the sheet N162.

**Additions (from the audit and the blind reconstruction).** (i) |a_n - M_n| <= C log n for n >= 2: the bound a_n <= M_n + C log n is (4.2), and from below a_n >= (1/n) log prod_{k<n} |L_{k,n}(x_n)| = (1-1/n) log|w_n(x_n)| - (2/n) sum_{1<=j<n} log|w_j(x_j)| >= M_n - C log n, by the formula in F1, the tau-Leja property, (LC-3) and (LC-C).
So a_n = O(log n) for all n if and only if M_n = O(log n). (ii) The constant in Theorem D does not depend on diam K: (4.2) does not contain it, and Theorem C of [LC2] has a proof without it (`blind_reconstruction_A.md`, Lemma 3).
