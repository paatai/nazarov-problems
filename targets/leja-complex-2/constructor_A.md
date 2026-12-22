Curated by Paata Ivanisvili

# Constructor report A: Lebesgue constants of tau-Leja sequences in the plane (target `leja-complex-2`, problem N162)

Written 21-22 December 2026 (Pacific time). Status line: **Theorems A, B, C PROVED** (complete proofs below).
- Theorem A: polynomial growth of Lambda_n for every tau-Leja sequence of every compact K with T in K in the closed unit disc, for every tau in (0,1] and every starting point; the exponent depends only on tau.
- Theorem B: Lambda_n <= exp(C n^{1/2} log n) for every K with a Hoelder continuous Green function (in particular for every uniformly perfect K), every tau.
- Theorem C: ||w_m||_K <= (cap K)^m exp(C log^2 m) for the same K.
Not claimed: polynomial growth for general uniformly perfect K, or for K with smooth outer boundary (another report).

---

## 1. Claims (self-contained)

**Setting.** K in C is an infinite compact set, ||f||_K = max_K |f|. For x_0, x_1, ... in K put w_0 = 1, w_m(z) = prod_{j<m}(z-x_j). The sequence is *tau-Leja* (0 < tau <= 1) if x_0 in K is arbitrary and |w_m(x_m)| >= tau ||w_m||_K for all m >= 1. The points are then
pairwise distinct. L_{k,n}(z) = prod_{j<n, j!=k} (z-x_j)/(x_k-x_j), Lambda_n = max_{z in K} sum_{k<n} |L_{k,n}(z)|. D = {|z|<1}, T = {|z|=1}, D^ = closed disc.
If cap K > 0, g_K is the Green function with pole at infinity of the unbounded component of C \ K, extended by 0. **(H)**: cap K > 0 and g_K(z) <= A dist(z,K)^b if dist(z,K) <= 1, with constants A >= 1, 0 < b <= 1.

> **Theorem A.** For every tau in (0,1] there is C_tau, depending only on tau, such that Lambda_n <= n^{C_tau} for all n >= 2, for every compact K with T in K in D^ and every tau-Leja sequence of K (x_0 in K arbitrary, points may lie in D).
>
> **Theorem B.** Let K satisfy (H). There is C, depending only on A, b, tau, cap K, diam K, such that Lambda_n <= exp(C n^{1/2} log n), n >= 2, for every tau-Leja sequence of K. In particular this holds for every uniformly perfect K.
>
> **Theorem C.** Under the hypotheses of Theorem B, with C depending on the same quantities: (cap K)^m <= ||w_m||_K <= (cap K)^m exp(C (log m)^2) for all m >= 2.

## 2. Claim ledger

| Claim | Tag |
|---|---|
| Theorem A | [proved], Section 6 |
| Theorem B | [proved], Section 5; uses [P, Theorem 2.1] and the known fact that uniformly perfect sets satisfy (H) |
| Theorem C | [proved], Section 4 |
| Growth of the constants with 1/tau, comparison with numerics | [numerical], Section 7, not used |

References. [AN] V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), 105699, arXiv:2111.04607 (Elementary Inequality 1 is used). [P] I. E. Pritsker, Ark. Mat. 49 (2011), 149-173, arXiv:1307.6076. [CT] L. Carleson, V. Totik, Acta Sci. Math. (Szeged) 70 (2004), 557-608.
[R] T. Ransford, *Potential Theory in the Complex Plane*, Cambridge 1995.

## 3. Preliminaries

l0 = log(1/tau) >= 0, c = cap K. Lambda_n <= n max_{k<n} ||L_{k,n}||_K. "C" denotes constants whose dependence is stated in each section.

(P1) Bernstein-Walsh [R, Thm 5.5.7]: for a polynomial p of degree <= m, |p(z)| <= ||p||_K e^{m g_K(z)} on C.
(P2) [R, Thm 5.5.4]: a monic polynomial p of degree m satisfies ||p||_K >= c^m.
(P3) Under (H), g_K(z) -> 0 as z -> K. So g_K is continuous on C, vanishes on K, and with the equilibrium measure mu of K: g_K(z) = int log|z-t| dmu(t) - log c for all z in C.

**Lemma 1 (separation; [AN, Lemma 1], which holds in C).** Let 0 < s <= 1/2 and G(s) = max{g_K(z) : dist(z,K) <= 2s}. For i < k: |x_i - x_k| >= tau s e^{-k G(s)}.

*Proof.* Let p = w_k, M = ||p||_K. By (P1) |p| <= M e^{kG(s)} on D(x_k, 2s), so by Cauchy's estimate |p'| <= (M/s) e^{kG(s)} on D(x_k, s). If |x_i - x_k| < tau s e^{-kG(s)} (< s), then |p(x_i)| > tau M - (tau s e^{-kG(s)})(M/s)e^{kG(s)} = 0,
contradicting p(x_i) = 0. QED

*Consequence under (H).* With s = n^{-1/b}/2 we have G(s) <= A n^{-1}, so for all i != k < n: |x_i - x_k| >= Delta_n := (tau/2) e^{-A} n^{-1/b}.  (3.1)

## 4. Proof of Theorem C

K satisfies (H); C depends on A, b, tau, c, diam K. Lower bound: (P2). Put M_m = log||w_m||_K - m log c >= 0, M_0 = 0.

**Lemma 2.** For distinct y_1, ..., y_q in K (q >= 1): sum_{i<j} log|y_i-y_j| <= (q^2/2) log c + (q/(2b)) log q + Aq/2.

*Proof.* (i) For 0 < r <= 1 let K_r = {z : dist(z,K) <= r}. Then cap K_r <= c e^{A r^b}. Indeed let U be the unbounded component of C \ K_r (it lies in the unbounded component of C \ K) and h = g_K - A r^b - g_{K_r} on U. h is harmonic on U with a removable singularity at infinity, where its value is
-log c - A r^b + log cap K_r. As z -> boundary of U, limsup h <= max_{K_r} g_K - A r^b <= 0, because g_K is continuous, g_K <= A r^b on K_r by (H), and g_{K_r} >= 0. By the maximum principle h <= 0, also at infinity.
(ii) Let s_i be normalized arc length on |z-y_i| = r and n = (1/q) sum s_i, a probability measure on K_r. Its energy I(n) = int int log(1/|z-w|) dn dn satisfies I(n) >= log(1/cap K_r) >= -log c - A r^b.
For i != j, int log(1/|z-w|) ds_i(z) = log(1/max(r,|w-y_i|)) <= log(1/|w-y_i|), and integrating in w over s_j: int int log(1/|z-w|) ds_i ds_j <= log(1/|y_i-y_j|). For i = j the value is log(1/r). So q^2 I(n) <= q log(1/r) - 2 sum_{i<j} log|y_i-y_j|, that is
2 sum_{i<j} log|y_i-y_j| <= q^2 log c + A q^2 r^b + q log(1/r). Take r = q^{-1/b} <= 1. QED

**Lemma 3 (block inequality).** Let L_q = l0 + (1/(2b)) log q + A/2 + (1/2) log^+ c > 0. For 0 <= s < m and q = m - s: (1/q) sum_{j=s}^{m-1} M_j <= M_s + L_q.

*Proof.* For every j >= 0, log||w_j||_K <= l0 + log|w_j(x_j)| (for j = 0 both sides are >= 0). And w_j(x_j) = w_s(x_j) prod_{s<=i<j}(x_j-x_i), |w_s(x_j)| <= ||w_s||_K. Summing over j = s, ..., m-1 and using Lemma 2 for x_s, ..., x_{m-1}:
sum_j log||w_j||_K <= q l0 + q log||w_s||_K + (q^2/2) log c + (q/(2b)) log q + Aq/2. Subtract sum_{j=s}^{m-1} j log c = qs log c + (q(q-1)/2) log c. QED

*Proof of Theorem C.* Fix m >= 2 and L = L_m (>= L_q for q <= m). For i >= 0 let a_i = 2iL, s_i = max{s : 0 <= s < m, M_s <= a_i} (exists since M_0 = 0), q_i = m - s_i >= 1. s_i is nondecreasing.
*Claim: q_{i+1} - 1 <= q_i/2.* By maximality M_j > a_i for s_i < j < m, and M_j > a_i + 2L for s_{i+1} < j < m. So by Lemma 3 at s = s_i (with L_{q_i} <= L)
 M_{s_i} + (q_i - 1) a_i + 2L (q_{i+1} - 1) <= sum_{j=s_i}^{m-1} M_j <= q_i M_{s_i} + q_i L,
and since M_{s_i} <= a_i, 2L(q_{i+1}-1) <= (q_i-1)(M_{s_i}-a_i) + q_i L <= q_i L. This proves the claim.
Hence q_i <= 2 + m 2^{-i}, so q_i <= 3 for i = ceil(log_2 m), and then q_{i+1} <= 5/2, that is q_{i+1} <= 2. So there is s in {m-2, m-1} with M_s <= 2(ceil(log_2 m)+1) L. Since ||w_{j+1}||_K <= diam(K) ||w_j||_K, M_{j+1} <= M_j + log^+(diam K/c).
So M_m <= 2(ceil(log_2 m)+1) L_m + 2 log^+(diam K/c) <= C (log m)^2 for m >= 2. QED

## 5. Proof of Theorem B

K satisfies (H); C depends on A, b, tau, c, diam K. n >= 2 is fixed. rho := Delta_n/2 with Delta_n from (3.1); so 2 rho <= (1/2) n^{-1/b} <= 1/2.

**The theorem of Pritsker** ([P, Theorem 2.1]). Let E be compact with cap E > 0, phi: C -> R continuous with compact support and finite Dirichlet integral D[phi] = int int (phi_x^2+phi_y^2), and Z = {z_1,...,z_n} in C, n >= 2. For every r > 0
|(1/n) sum phi(z_k) - int phi dmu_E| <= omega_phi(r) + (D[phi]/(2 pi))^{1/2} I^{1/2}, I = 2 m_E(Z) + ((n-1)/n) I^(Z) - V_E - (log r)/n + 2 max_{dist(z,E) <= 2r} g_E(z).
Here omega_phi is the modulus of continuity, V_E = log(1/cap E), m_E(Z) = (1/n) sum_k g_E(z_k) (so m_E(Z) = 0 if Z in E), and I^(Z) = -(2/(n(n-1))) sum_{j<k} log|z_j-z_k|.

**Step 1 (discrete energy).** sum_{j<k<n} log|x_j-x_k| = sum_{m=1}^{n-1} log|w_m(x_m)| >= sum_{m=1}^{n-1} (m log c - l0) = (n(n-1)/2) log c - (n-1) l0 by the tau-Leja property and (P2). Hence ((n-1)/n) I^(Z) - V_K <= 2 l0/n + |log c|/n for Z = {x_0,...,x_{n-1}}.

**Step 2 (equilibrium measure near a point).** For w in K and 0 < 2s <= 1: mu(D(w,s)) <= (A/log 2)(2s)^b. *Proof.* By (P3), the mean of g_K over |z-w| = 2s is int log max(2s,|t-w|) dmu(t) - log c = g_K(w) + int log^+(2s/|t-w|) dmu(t) >= log 2 mu(D(w,s)), and it is <= max_{|z-w|=2s} g_K <= A (2s)^b. QED
Hence for 0 < 2 rho <= 1: int log^+(rho/|t-w|) dmu(t) = int_0^rho mu(D(w,s)) ds/s <= C rho^b <= C/n.  (5.1)

**Step 3 (test functions).** For w in K let psi_w(t) = max{log|t-w|, log rho}, R_0 = 1 + diam K, and phi_w = min(psi_w, log R_0) - log R_0. On K, |t-w| < R_0, so phi_w = psi_w - log R_0 there. phi_w is continuous, vanishes for |t-w| >= R_0,
D[phi_w] = int_{rho<|t-w|<R_0} |t-w|^{-2} dA = 2 pi log(R_0/rho), and omega_{phi_w}(r) <= r/rho. Apply Pritsker's theorem with E = K, Z = {x_0,...,x_{n-1}}, r = rho/n. By Step 1 and (H) (2r <= 1),
I <= 2l0/n + |log c|/n + (1/n) log(n/rho) + 2A(2 rho/n)^b <= C log n / n, since log(1/rho) <= C + (1/b) log n and (2 rho/n)^b <= n^{-1-b}. So the right side of Pritsker's inequality is <= 1/n + (C log n)^{1/2} (C log n/n)^{1/2} <= C log n / n^{1/2}, uniformly in w in K.
The terms with log R_0 cancel (mu is a probability measure). By (P3) and (5.1), int psi_w dmu = int log|t-w| dmu(t) + int log^+(rho/|t-w|) dmu(t) = log c + g_K(w) + O(1/n) = log c + O(1/n) for w in K. Hence
 | sum_{j<n} psi_w(x_j) - n log c | <= C n^{1/2} log n for all w in K.  (5.2)

**Step 4 (conclusion).** Let k < n, x in K. Since psi_x(x_k) >= log rho, sum_{j!=k} log|x-x_j| <= sum_{j!=k} psi_x(x_j) <= sum_j psi_x(x_j) + log(1/rho) <= n log c + C n^{1/2} log n + log(1/rho).
By (3.1), |x_k-x_j| >= Delta_n > rho for j != k, so psi_{x_k}(x_j) = log|x_k-x_j| and sum_{j!=k} log|x_k-x_j| = sum_j psi_{x_k}(x_j) + log(1/rho) >= n log c - C n^{1/2} log n.
Hence log|L_{k,n}(x)| <= C n^{1/2} log n for all k < n, x in K, and Lambda_n <= n exp(C n^{1/2} log n). QED

*Uniformly perfect sets.* A uniformly perfect compact set satisfies (H): by Ch. Pommerenke, Arch. Math. 32 (1979), 192-199, it has the capacity density property cap(K n D^(a,r)) >= c_1 r for a in K, 0 < r <= diam K, and this implies Hoelder continuity of g_K (see [CT] and the references there). So Theorem B applies.

## 6. Proof of Theorem A

Throughout T in K in D^. All constants C depend only on tau unless stated otherwise ("absolute" is said explicitly). By the maximum principle ||p||_K = ||p||_T := max_T |p| for every polynomial p. Also cap K = 1 and g_K(z) = log^+|z|.

**Separation.** Lemma 1 with s = 1/n (n >= 2) and G(1/n) <= log(1+2/n) <= 2/n gives, for all i != k < n, |x_i - x_k| >= Delta_n := tau e^{-2}/n.  (6.1)
So |L_{k,n}| <= (2/Delta_n)^{n-1} on K, and for n below any bound n_0(tau) we have Lambda_n <= C(tau). It suffices to treat n >= n_0(tau); n_0 >= 4 is chosen in 6.9.

### 6.1 Interior nodes

For a in D let h_a be harmonic measure on T at a, g_D(z,a) = log|(1-conj(a)z)/(z-a)|, and rho(z,a) = e^{-g_D(z,a)} the pseudohyperbolic distance.

**Lemma 4.** If m >= 1 and x_m in D, then int_T (log||w_m||_T - log|w_m|) dh_{x_m} + sum_{i<m, x_i in D} g_D(x_m,x_i) <= l0. All terms are >= 0.

*Proof.* Poisson-Jensen formula for w_m (its zeros lie in D^; for a zero on T, log|z-x_i| is harmonic in D and equals the Poisson integral of its integrable boundary values): log|w_m(x_m)| = int_T log|w_m| dh_{x_m} - sum_{i<m, x_i in D} g_D(x_m,x_i).
Insert log|w_m(x_m)| >= log||w_m||_T - l0. QED

If tau = 1, no x_m with m >= 1 lies in D (a nonconstant polynomial does not attain its maximum over D^ inside D). Hence:
(a) any two nodes in D have pseudohyperbolic distance >= tau, so hyperbolic distance (metric 2|dz|/(1-|z|^2)) >= log((1+tau)/(1-tau)) >= 2 tau (if tau < 1), and every hyperbolic ball of radius 1 contains at most N = N(tau) nodes of D (N <= C tau^{-2}, by comparing areas; N = 1 if tau = 1).
(b) Let G_m = {X in T : |w_m(X)| >= tau^{100} ||w_m||_T} for m >= 1 and G_0 = T. If x_m in D, then h_{x_m}(T \ G_m) <= 1/100 (Chebyshev and Lemma 4).
(c) If x_m in T, then x_m in G_m, because |w_m(x_m)| >= tau ||w_m||_T.

### 6.2 Switching the reference point

**Lemma 5.** Let X_{n-1}, ..., X_0 in T with |w_n(X_{n-1})| = ||w_n||_T, and suppose that for 1 <= j <= n-1 either X_{j-1} = X_j or X_{j-1} in G_j. Let S be the number of j with X_{j-1} != X_j. Then ||w_n||_T <= tau^{-100 S} prod_{j<n} |X_j - x_j|.

*Proof.* |w_{j+1}(X_j)| = |X_j - x_j| |w_j(X_j)|. If X_{j-1} = X_j, the last factor is |w_j(X_{j-1})|. If X_{j-1} in G_j, then |w_j(X_j)| <= ||w_j||_T <= tau^{-100} |w_j(X_{j-1})|. Iterate from j = n-1 down to j = 0; w_0 = 1. QED

### 6.3 The main estimate and half-plane coordinates

**Proposition 6.** Let n >= 4, y_0 in T, and let k be an index < n or "none". Let P = w_n/(z-x_k) (P = w_n if k = none) and d = min{|y_0-x_j| : j < n, j != k}. If d > 0, then ||w_n||_T <= |P(y_0)| (4n/d)^{C_1}, C_1 = C_1(tau).

*Set-up of the proof.* Let zeta in T with |w_n(zeta)| = ||w_n||_T. If zeta = y_0, then |P(y_0)| >= ||w_n||_T/2 and we are done. So let zeta != y_0.
Choose p in T with |p + y_0| <= 4/n, |p-zeta| >= n^{-2} and |p-x_j| >= n^{-2} for all j < n. This is possible: the arc |p+y_0| <= 4/n has length >= 8/n; the points of T at distance < n^{-2} from a given point of D^ form an arc of length <= 2 pi n^{-2}, and (n+1) 2 pi n^{-2} < 8/n for n >= 4 (since 2 pi (n+1)/n <= 7.9).
Then |y_0-p| >= 2 - 4/n >= 1. Let phi(z) = |y_0-p| e^{i gamma}(z-y_0)/(z-p), gamma real chosen such that phi maps D onto the upper half-plane H; phi maps T \ {p} onto R and y_0 to 0.
A direct computation gives (X-y_0)(y-p) - (y-y_0)(X-p) = (X-y)(y_0-p), hence for X in T \ {p} and y in D^ \ {p, y_0}
 |X-y|/|y_0-y| = (|X-p|/|y_0-p|) |phi(X)-phi(y)|/|phi(y)|, and |X-p|/|y_0-p| <= 2/(2-4/n) <= 1+4/n.  (6.2)
Put z_j = phi(x_j), a point of H or of R; z_j is not 0 for j != k. From |z_j| = |y_0-p||x_j-y_0|/|x_j-p|: d/2 <= |z_j| <= 4n^2 for j != k.  (6.3)
Also xi* := phi(zeta) is real, not 0, and |xi*| <= 4n^2. If x_j in D and J in R is an interval, then h_{x_j}(phi^{-1}(J)) = omega(z_j, J) = theta/pi, where theta is the angle under which J is seen from z_j (conformal invariance).
Let X_{n-1} = zeta, ..., X_0 in T \ {p} satisfy the hypotheses of Lemma 5, and xi_j = phi(X_j). By Lemma 5, |X_k-x_k| <= 2, (6.2), (6.3) and (1+4/n)^n <= e^4:
 ||w_n||_T/|P(y_0)| <= 2 e^4 tau^{-100 S} exp( sum_{j!=k} log(|xi_j-z_j|/|z_j|) ).  (6.4)
So Proposition 6 follows if such X_j can be chosen with S + sum_{j!=k} log(|xi_j-z_j|/|z_j|) <= C(1+N) log(4n/d). (Then C_1 = C(1+N+l0) works, because 4n/d >= 8.) This is done in 6.4-6.8.

### 6.4 The function Phi

For a, b > 0 and z in the closed upper half-plane, z != 0, put
 Phi_{a,b}(z) = (b/(a+b)) log(|z+a|/|z|) + (a/(a+b)) log(|z-b|/|z|), A = max(a,b), m = min(a,b), z = r e^{it}, 0 <= t <= pi.
Phi is harmonic off {-a, 0, b} and symmetric under conjugation. Under the reflection z -> -conj(z) the roles of a and b are exchanged. Let lambda = 0.2456... be the positive root of e^{e^lambda}(e^lambda-1) = 1; e^{-lambda} < 0.783.
- (F1) [AN, Elementary Inequality 1]: Phi(x) <= 0 for real x outside (-e^{-lambda}a, e^{-lambda}b), x != -a, b.
- (F2) Phi(z) <= log(1+2m/|z|). *Proof.* By concavity of log, Phi <= log((b|z+a| + a|z-b|)/((a+b)|z|)) <= log(1 + 2ab/((a+b)|z|)), and ab/(a+b) <= m.
- (F3) If |z| >= 8A, then Phi(z) <= ab/|z|^2, and Phi(z) <= 0 if t <= 0.73 or t >= pi - 0.73.
 *Proof.* For |z| > A, Phi = Re sum_{i>=1} c_i z^{-i} with c_i = [(-1)^{i+1} b a^i - a b^i]/(i(a+b)). So c_1 = 0, c_2 = -ab/2, and |c_i| <= ab(a^{i-1}+b^{i-1})/(i(a+b)) <= ab A^{i-2}/i. For |z| >= 8A the terms i >= 3 sum to at most (ab/|z|^2)(1/3)(1/8)/(1-1/8) = ab/(21|z|^2).
 Hence Phi <= (ab/|z|^2)(1/21 - (1/2) cos 2t), and cos 2t > 2/21 for t <= 0.73.
- (F4) If t <= pi/3 and 8b <= |z| <= a/8, then Phi(z) < 0. (Mirror: t >= 2pi/3 and 8a <= |z| <= b/8.)
 *Proof.* log|1-b/z| <= -Re(b/z) + |b/z|^2/(2(1-|b/z|)) <= -b/(2r) + (4/7)(b/r)^2 <= -(3/7)(b/r), as Re(b/z) = (b/r) cos t >= b/(2r), b/r <= 1/8. And log|1+a/z| <= log(1+a/r) <= log(9a/(8r)). With v = a/r >= 8:
 Phi <= (b/(a+b)) [log(9v/8) - 3v/7], and the bracket is negative at v = 8 and decreasing for v >= 7/3.
- (F5) If |z-b| <= b/5, then Phi(z) <= 0. (Mirror: |z+a| <= a/5.)
 *Proof.* |z| >= 4b/5. (b/(a+b)) log(|z+a|/|z|) <= (b/(a+b)) a/|z| <= (5/4) a/(a+b), and (a/(a+b)) log(|z-b|/|z|) <= (a/(a+b)) log(1/4) < -1.38 a/(a+b).
- (F6) Let x be real, x not in (-e^{-lambda}a, e^{-lambda}b), and let D(x,s) contain none of -a, 0, b. Then Phi(x+iy) <= 4y^2/s^2 for 0 <= y <= s/2.
 *Proof.* Phi is harmonic in D(x,s) and symmetric about R, so its y-derivative vanishes on R. For points u of the segment, |u-c| >= s/2 for c in {-a,0,b}, and |d^2/dy^2 log|u-c|| <= |u-c|^{-2} <= 4/s^2, so |d^2 Phi/dy^2| <= 8/s^2. By Taylor and (F1), Phi(x+iy) <= Phi(x) + 4y^2/s^2 <= 4y^2/s^2.

### 6.5 Kept nodes

In H use the hyperbolic metric |dz|/Im z; phi carries the metric of D to it. Covering facts: (C1) a set {c_1 R <= |z| <= c_2 R, Im z >= c_3 R} is covered by C(c_1,c_2,c_3) hyperbolic balls of radius 1 (scaling, compactness). (C2) {x_0 <= Re z <= x_0+l, h/2 < Im z <= h}, l >= h,
is covered by <= C l/h such balls. So if every ball of radius 1 contains at most N points of a set, these sets contain at most CN and CN l/h of its points (absolute C).

**Lemma 7.** There is an absolute constant C_2 such that: let a, b > 0, let Z be a finite set in H u R, such that every hyperbolic ball of radius 1 contains at most N >= 1 points of Z n H, and suppose that every z = r e^{it} in Z satisfies one of
 (i) t <= pi/3 and r > 0.9 b; (ii) t >= 2pi/3 and r > 0.9 a; (iii) pi/3 < t < 2pi/3 and r > A.
Then sum_{z in Z} Phi_{a,b}(z) <= C_2 N.

*Proof.* A real point of Z satisfies z > 0.9b > e^{-lambda}b or z < -0.9a, so Phi(z) <= 0 by (F1) (or Phi(z) = -oo if z = b or -a). So consider only points of Z n H. y = Im z, x = Re z.
*1. |z| >= 8A.* By (F3), points with t outside (0.73, pi-0.73) contribute <= 0, the others at most ab/|z|^2 <= (A/|z|)^2. By (C1) the shell 2^i 8A <= |z| < 2^{i+1} 8A, 0.73 < t < pi-0.73, contains at most CN points, each contributing <= 4^{-i}/64. Sum <= CN.
*2. Case (iii), A < |z| < 8A.* At most CN points (C1), each <= log 3 by (F2).
*3. Case (i), 0.9b < |z| < 8A.*
 *Case a <= 512 b.* Then 8A <= 4096 b. Points with y >= b/50: at most CN by (C1), each <= log(1 + 20/9) by (F2) (m <= b). Points with y < b/50: x = (|z|^2-y^2)^{1/2} > 0.89 b. If |x-b| <= 0.18 b, then |z-b| <= b/5 and Phi(z) <= 0 by (F5). Otherwise D(x, b/10)
 contains none of -a, 0, b, and x > 0.89b > e^{-lambda}b, so (F6) with s = b/10 gives Phi(z) <= 400 (y/b)^2. By (C2) there are at most CN 2^i points with 2^{-i-1} b/50 < y <= 2^{-i} b/50 and 0.89b < x < 4096b; each contributes <= 0.16 * 4^{-i}. Sum over i >= 0: <= CN.
 *Case a > 512 b* (so A = a). The part 0.9b < |z| <= 64b is treated as in the case a <= 512b (with 64 for 4096; -a is far away, since x > 0). For 64b < |z| < a/8, Phi(z) < 0 by (F4). For a/8 <= |z| < 8a: points with y >= a/40: at most CN by (C1), each <= log(1+16b/a) < 1 by (F2).
 Points with y < a/40: x > ((a/8)^2 - (a/40)^2)^{1/2} > 0.12 a; D(x, a/20) contains none of -a, 0, b (x - b > 0.12a - a/512 > a/20), and x > 0.12a > e^{-lambda} b. (F6) with s = a/20 gives Phi(z) <= 1600 (y/a)^2. By (C2) at most CN 2^i points have 2^{-i-1} a/40 < y <= 2^{-i} a/40, 0.12a < x < 8a,
 and each contributes <= 4^{-i}. Sum <= CN.
*4. Case (ii), 0.9a < |z| < 8A.* The reflection z -> -conj(z) turns this into step 3 with a and b exchanged. QED

### 6.6 The switching rules

We process the nodes in the order j = n-1, ..., 0. The *state* is either a single real reference c != 0, written S(c), or a pair P(-a,b), a, b > 0. The first state is S(xi*). At j = k nothing is done. At j != k let z = z_j = r e^{it}, x = Re z; "old state" is the state before the rule.

*Rules for S(b), b > 0* (for S(-a) apply the mirror images under z -> -conj(z)):
(S1) x >= b/2: no change. (S2) x < b/2 and t <= pi/3: new state S(b'), b' in phi(G_j) n (r/8, 5x/4).
(S3) x < b/2, t > pi/3, r >= b/8: new state P(-a', b), -a' in phi(G_j) n (-4r, -r/8). (S4) x < b/2, t > pi/3, r < b/8: new state S(-a'), -a' in phi(G_j) n (-4r, -r/8).
*Rules for P(-a,b), A = max(a,b):*
(R) t <= pi/3, r <= 0.9b: b is replaced by b' in phi(G_j) n (r/8, 1.05 r). (L) t >= 2pi/3, r <= 0.9a: a is replaced by a', -a' in phi(G_j) n (-1.05 r, -r/8).
(U) pi/3 < t < 2pi/3, r <= A: each of a, b that is >= r is replaced, b by b' in phi(G_j) n (r/8, r/2), a by a' with -a' in phi(G_j) n (-r/2, -r/8). (At least the larger one is replaced.)
(K) otherwise: no change. Then z satisfies the hypothesis of Lemma 7.
Applications of (S2), (S3), (S4), (R), (L), (U) are called *events*, their number is E. The new references are finite real numbers, so they are images of points of T \ {p}.

**Lemma 8.** At every event the prescribed new references exist.

*Proof.* If x_j in T, then z_j is real and not 0, and z_j in phi(G_j) by 6.1(c) (for j = 0, G_0 = T). z_j lies in the target interval: (S2) and (R): z = r; (S3), (S4), (L): z = -r; (U) does not occur for t in {0, pi}.
If x_j in D, it suffices that omega(z_j, J) = theta/pi > 1/100 for each target interval J, because h_{x_j}(phi^{-1}(J)) > 1/100 >= h_{x_j}(T \ G_j) by 6.1(b). Let y = r sin t > 0.
- (R), J = (r/8, 1.05r), and (S2), J = (r/8, 5x/4), 0 < t <= pi/3: r/2 <= x < r, so x lies in J, y <= (3^{1/2}/2) r and theta >= arctan((x-r/8)/y) >= arctan((3/8)/(3^{1/2}/2)) > 0.4.
- (U), J = (r/8, r/2) (or its mirror image), pi/3 < t < 2pi/3: y >= (3^{1/2}/2) r > |J|, so theta < pi/2, and by the area of the triangle sin theta = |J| y/(|z-r/8| |z-r/2|) >= (3/8)(3^{1/2}/2)/((9/8)(3/2)) > 0.19.
- (S3), (S4), J = (-4r, -r/8), pi/3 < t < pi: theta = arg(z+r/8) - arg(z+4r). As x > -r, arg(z+4r) = arctan(y/(x+4r)) < arctan(1/3) < 0.33. The point -r/8 lies inside the circle |z| = r, so arg(z+r/8) increases with t; at t = pi/3 it is arctan((3^{1/2}/2)/(5/8)) > 0.94. So theta > 0.6.
- (L) and the mirrored rules follow by reflection. QED

**Lemma 9 (costs).** The *cost* of node j != k is log(|z_j-c|/|z_j|) if the old state is S(c), and Phi_{a,b}(z_j) if it is P(-a,b). Kept nodes in single states have cost <= 0. The cost of an event is at most log(old/new) + log 9, where old/new means: b/b' in (S2), (R); b/a' in (S4); a/a' in (L); 1 in (S3);
(a/a_new)(b/b_new) in (U), with a_new = a, b_new = b if not replaced.

*Proof.* (S1): |z-b|^2 = r^2 - 2bx + b^2 <= r^2. (S2): r <= 2x < b, so the cost is < log(2b/r), and b' < 5x/4 <= 5r/4. (S3): cost <= log((r+b)/r) <= log 9. (S4): cost < log(2b/r) and a' < 4r. (R): by (F2) and m <= b, cost <= log(1+2b/r) <= log(3b/r), and b' < 1.05r. (L): reflection.
(U): if r <= m, then by (F2) cost <= log(3m/r) and a' < r/2 gives m/r < a/(2a'), while b/b' > 2; if m < r, cost <= log 3 and the replaced one satisfies old/new > 2. QED

**Lemma 10.** E <= C log(4n/d), and the sum of the costs of all events is <= C log(4n/d) (absolute C).

*Proof.* Note 4n/d >= 8. Let Pi = log|c| in state S(c), Pi = log a + log b in state P(-a,b). Every event except (S3) decreases Pi by at least kappa = log(20/19): b'/b < 5/8 in (S2), a'/b < 1/2 in (S4), b'/b < 1.05 * 0.9 in (R), likewise in (L), and in (U) some reference >= r becomes < r/2. (S3) occurs at
most once (pairs never return to single states) and adds log a' <= log(16 n^2) to Pi, since a' < 4r and (6.3). References created at events are > r/8 >= d/16 by (6.3). d <= 2, so log(d/16) < 0.
*If |xi*| >= d/16*, all references are >= d/16 at all times, so Pi >= 2 log(d/16) always, and Pi starts at <= log(4n^2). So the decreases of Pi over all events sum to at most log(4n^2) + log(16n^2) + 2 log(16/d) <= C log(4n/d). This bounds E, and by Lemma 9 the costs.
*If |xi*| < d/16*, let xi* = b > 0 (the other case is the mirror image). In state S(b), (S2) would need r <= 2x < b and (S4) r < b/8, impossible because r >= d/2. So the first event is (S3), giving P(-a',b) with a' > d/16. Later b is never replaced, because (R) needs r <= 0.9b and (U) replaces b only if
b >= r. So all later events replace a, which stays >= d/16 and starts <= 16n^2. Hence E <= 1 + kappa^{-1} log(256 n^2/d) and the decreases of log a sum to <= log(256 n^2/d). QED

### 6.7 A random path; end of the proof of Proposition 6

In state P(-a,b) put alpha = b/(a+b), beta = a/(a+b). We define a random sequence of references (a *path*) that follows the states. In S(c) the reference is c. At (S2), (S4) it moves to the new reference. At (S3) it moves to -a' with probability b/(a'+b) and stays at b otherwise.
At (R), with old weights alpha, beta and new weights alpha' = b'/(a+b') < alpha, beta' = 1-alpha': a path at b moves to b'; a path at -a stays with probability alpha'/alpha and moves to b' otherwise. (L): mirror image. (U) with both replaced: it moves to -a' with probability b'/(a'+b'), to b' otherwise.
(U) with one replaced: as in (R) or (L). Otherwise there is no move. By induction, whenever the state is P(-a,b), the path is at -a with probability alpha and at b with probability beta (at (R): alpha * alpha'/alpha = alpha').
For j != k let X_j in T be the preimage under phi of the position of the path before the rule at node j (for j = k: its position at that time). Moves occur only at events, at most one per event, and only to points created at that event, which lie in phi(G_j). So Lemma 5 applies to every path, with S <= E.
(X_j != x_j always: |w_n(zeta)| > 0, and a reference X_{j-1} in G_j satisfies w_j(X_{j-1}) != 0, so X_{j-1} is none of x_0, ..., x_{j-1}.)
For j != k, the expectation of log(|xi_j-z_j|/|z_j|), xi_j = phi(X_j), is exactly the cost of node j: in P(-a,b) it is alpha log(|z_j+a|/|z_j|) + beta log(|z_j-b|/|z_j|) = Phi_{a,b}(z_j). Hence
 E[ sum_{j!=k} log(|xi_j-z_j|/|z_j|) ] = (costs of events) + (costs of kept nodes) <= C log(4n/d) + C_2 N (E+1) <= C(1+N) log(4n/d),
by Lemma 10, because kept nodes in single states cost <= 0, and by Lemma 7 the kept nodes between two consecutive events in a pair state cost at most C_2 N in total. Some path satisfies the same bound, and S <= E <= C log(4n/d). With (6.4) this proves Proposition 6. QED

### 6.8 End of the proof of Theorem A

Let k < n, P = w_n/(z-x_k), so w_n'(x_k) = P(x_k). Upper bound: |P| <= e n ||w_n||_T on D^. Indeed for |z-x_k| >= 1/n this is clear, and in D(x_k,1/n) use the maximum principle and |w_n| <= (1+1/n)^n ||w_n||_T <= e ||w_n||_T on the circle (Bernstein-Walsh, g = log^+|z|).
So it suffices to show |w_n'(x_k)| >= n^{-C} ||w_n||_T for n >= n_0(tau); then ||L_{k,n}||_K <= e n^{1+C} and Lambda_n <= n^{C'}.

(a) *1-|x_k| <= n^{-3}.* Let y_0 = x_k/|x_k|. For j != k, |y_0-x_j| >= Delta_n - n^{-3} >= Delta_n/2 if n^2 >= 2e^2/tau (6.1). Proposition 6 with the excluded index k and d >= Delta_n/2 gives |P(y_0)| >= ||w_n||_T n^{-C}.
And |x_k-x_j|/|y_0-x_j| >= 1 - n^{-3}/(Delta_n/2) >= 1 - 1/(2n) if n >= 4e^2/tau, so |P(x_k)| >= (1-1/(2n))^n |P(y_0)| >= |P(y_0)|/2.

(b) *h := 1-|x_k| > n^{-3}.* By the Poisson-Jensen formula for P at x_k, and because log|P| = log|w_n| - log|zeta-x_k| on T and int_T log|zeta-x_k| dh_{x_k}(zeta) = log(1-|x_k|^2) <= 0 (on T, |zeta-a| = |1-conj(a)zeta|):
 log|w_n'(x_k)| >= int_T log|w_n| dh_{x_k} - sum_{j!=k, x_j in D} g_D(x_k,x_j).
*First term.* For zeta in T, not a node, Proposition 6 without excluded index gives log|w_n(zeta)| >= log||w_n||_T - C_1 log(4n/delta(zeta)), delta(zeta) = min_j |zeta-x_j|. The density of h_{x_k} with respect to normalized length is <= 2/h < 2n^3, and {delta < u} is a union of at most n arcs of normalized length <= u each, so
h_{x_k}(delta < u) <= 2n^4 u and int log(4n/delta) dh_{x_k} <= log(4n) + int_0^oo min(1, 2n^4 e^{-v}) dv <= C log n. So the first term is >= log||w_n||_T - C log n.
*Second term.* By 6.1(a), rho_j := rho(x_k,x_j) >= tau, so g_D(x_k,x_j) = log(1/rho_j) <= (1-rho_j^2)/(2 tau^2). The points y_j = (x_j-x_k)/(1-conj(x_k)x_j) have |y_j| = rho_j and are as sparse as the x_j (Moebius invariance). The annulus 2^{-i-1} < 1-|y| <= 2^{-i} is covered by C 2^i hyperbolic balls of
radius 1, so it contains at most CN 2^i of the y_j, each with 1-|y_j|^2 <= 2^{1-i}. The annuli with i <= 4 log_2 n contribute <= CN log n; the remaining points, at most n, contribute <= 2 n^{-3}. So the second term is >= -C log n.
Hence |w_n'(x_k)| >= n^{-C} ||w_n||_T.

*Choice of n_0(tau)* : n_0 >= 4, n_0^2 >= 2e^2/tau, n_0 >= 4e^2/tau. For 2 <= n < n_0(tau), Lambda_n <= C(tau) <= n^{C}. All constants depend only on tau. QED

## 7. Edge cases and sanity checks

1. tau = 1: by the maximum principle x_m in T for m >= 1; only x_0 may lie in D. Then N = 1, and Lemma 4 is not needed for m >= 1. If moreover x_0 in T, all z_j are real, and the strategy of 6.6 is essentially that of [AN] on the line.
2. x_0 in D (also x_0 = 0) is allowed: 6.1(a)-(c) include x_0 (G_0 = T), and the constant does not depend on x_0.
3. Nodes on T that coincide with reference points do not occur (6.7); nodes z_j = 0 occur only for j = k.
4. K with T in K in D^ may be D^, T, an annulus, or T plus finitely many points; only ||p||_K = ||p||_T and cap K = 1 are used.
5. n < n_0(tau) is covered by (6.1); the bound Lambda_n <= n^{C} needs n >= 2, because Lambda_1 = 1 = 1^C.
6. Theorem B with K = D^ (A = b = 1) is weaker than Theorem A, and Theorem C with K = D^ gives ||w_m|| <= exp(C log^2 m), weaker than what follows from Theorem A.
7. Numerical checks (evidence only; single process): (F2)-(F6) and the four angle bounds of Lemma 8 hold on 3*10^6 random points (F3 in a cancellation-free form); earlier runs with adversarial tau-Leja choices in D^ (tau = 0.6, 0.3, 0.1; n <= 800) show -min_k log|w_n'(x_k)| growing by a constant
   per doubling of n, i.e. polynomially, with an exponent increasing with log(1/tau).

## 8. Match with the sheet

Verbatim question ([AN, Section 2]): "The disadvantage of our technique is that it is unclear how to generalize it to the complex setting. The main obstacle is that the Key Lemma (Lemma 2) fails for complex points and we do not know a good substitute for it." Precise restatement on the sheet: extend the bounds to compact
K in C: subexponential growth for regular K, polynomial growth for uniformly perfect K, and find a substitute for the Key Lemma.
- *Answered.* (1) On the closed unit disc (and every K with T in K in D^): polynomial growth for all tau in (0,1] and all starting points, with an exponent depending only on tau (Theorem A). The sheet lists "tau-Leja points (tau < 1) on the disc" as open; the project's earlier theorem covered tau = 1 with an exponent
  depending on the starting point. (2) A substitute for the Key Lemma on the disc: Proposition 6. The reference points are not nodes but points of T where |w_j| is nearly maximal; they exist near every interior node because of Lemma 4 and harmonic measure. (3) For all K with (H), in particular uniformly perfect K:
  the explicit bound exp(C n^{1/2} log n) (Theorem B) and quasi-polynomial norms of the Leja polynomials (Theorem C).
- *Not answered.* Polynomial growth of Lambda_n for general uniformly perfect K in C (even for smooth Jordan curves; another report treats that). Proposition 6 bounds a product with free reference points; it does not say that the quantity I_tau of [AN], where the references are nodes, is polynomial for configurations
  generated by tau-Leja sequences.

## 9. Literature

Searched in the sweep (21 December 2026): arXiv about 60 queries (for example all:"Leja" AND all:Lebesgue 11, all:"Leja sequences" 20, all:"greedy energy" 12), zbMATH "Leja points" 171, "Leja sequences Lebesgue constant" 5, Crossref 11, HAL 7, MathOverflow and Math.SE, citing papers of [AN], Taylor-Totik, Totik 2023, Pritsker,
Calvi-Phung; 28 web searches; new listings of 14-22 December 2026.
- Known: Lambda_n^{1/n} -> 1 for all K of positive capacity (V. Totik, J. Approx. Theory 287 (2023), 105863; no rate); Lambda_n <= n for tau = 1 on D^ started on T (M. Ounaies, J. Approx. Theory 213 (2017), 70-77); polynomial bounds on subsets of R ([AN]; C. Pouchol, arXiv:2607.01836) and of circles
  (this project's paper, Moebius transfer); images of disc Leja points under conformal maps (A. Irigoyen, Ann. Polon. Math. 119 (2017); K. P. Phung, thesis, Toulouse 2011), which are not Leja points of K. For the norms of Leja polynomials: averages over m on the circle (S. Steinerberger, Mathematika 67 (2021), 553-568) and
  log||w_m|| <= m log c + O(m^{1/2} log m) ([P], Corollary 2.3).
- Verdict: Theorems A, B, C NEW AS FAR AS WE CAN TELL. Credit: the two-sided switching strategy and (F1) are from [AN]; the test-function method in Section 5 is [P]'s; Lemma 3 with s = 0 is Steinerberger's averaging argument. New ingredients: the use of all s in Lemma 3 with the descent in Section 4; Lemma 4 and the harmonic
  measure argument of Lemma 8, which turn interior nodes into usable reference points; Lemma 7.

## 10. Where an auditor should attack

1. Lemma 7, step 3: the split at a = 512b, the use of (F4) between 64b and a/8, and (F6) with its hypothesis x outside (-e^{-lambda}a, e^{-lambda}b) (this is why the thresholds in (R), (L) are 0.9b, 0.9a and not e^{-lambda}b).
2. 6.7: the marginals of the random path, the order "pay node j with the old reference, then move", and that every move leads to a point of phi(G_j) with the same j.
3. Lemma 10 when |xi*| < d/16, and the bound d/2 <= |z_j| <= 4n^2 for j != k.
4. Lemma 8, (S3)/(S4) for t close to pi, and that G_j is defined with w_j, which has the interior nodes x_i, i < j, among its zeros (6.1(b)).
5. 6.8(b): the bound of the second term needs the separation of interior nodes and only n points in the last annuli.
6. Theorem B: the statement of [P, Theorem 2.1], in particular the discrete energy I^(Z), the factor (n-1)/n, and the term -(log r)/n with r = rho/n.

## 11. Proposed sheet text (LaTeX)

```latex
\textbf{Progress (after audit).} Let $K\subset\mathbb C$ be compact, $\tau\in(0,1]$, $\Lambda_n$ the Lebesgue constants of a $\tau$-Leja sequence of $K$.

\noindent\textbf{Theorem A.} If $\{|z|=1\}\subset K\subset\{|z|\le1\}$, then $\Lambda_n\le n^{C_\tau}$ for $n\ge2$, with $C_\tau$ depending only on $\tau$ (not on $K$ or on $x_0$).

\noindent\textbf{Theorem B.} If the Green function of $K$ is H\"older continuous (for example, if $K$ is uniformly perfect), then $\Lambda_n\le\exp(C\sqrt n\log n)$.

\noindent\textbf{Theorem C.} For such $K$: $(\operatorname{cap}K)^m\le\|w_m\|_K\le(\operatorname{cap}K)^m\exp(C\log^2m)$, where $w_m(z)=\prod_{j<m}(z-x_j)$.

\noindent\emph{Proof in brief.} (C) The $\tau$-Leja property and a discriminant bound give, for all $s<m$, that the mean of $\log(\|w_j\|/(\operatorname{cap}K)^j)$ over $s\le j<m$ is at most its value at $s$ plus $O(\log m)$; a halving argument in $s$ yields $O(\log^2m)$.
(B) Pritsker's equidistribution theorem for the test functions $\max(\log|t-w|,\log\rho)$, with $\rho$ below the separation of the nodes.
(A) As in Andrievskii--Nazarov, one bounds $\|w_n\|$ by a product of ratios $|X_j-x_j|/|y_0-x_j|$ in which the reference point $X_j$ may be changed. On the disc it may be changed to every point of the circle where $|w_j|\ge\tau^{100}\|w_j\|$, and by the Poisson--Jensen formula these points have
harmonic measure at least $99/100$ as seen from an interior node $x_j$. In the half-plane picture two references are kept on either side of $0$; a random choice between them with suitable weights makes the total loss logarithmic in $n$.

\noindent\emph{What remains.} Polynomial growth for general uniformly perfect $K\subset\mathbb C$.
```

## 12. Errata after the audit (22 December 2026; wording and credits; no statement and no proof is changed)

The hostile audit (`audit_hostile_A.md`) and the blind reconstruction (`blind_reconstruction_A.md`) found Theorems A, B and C correct as stated. The following texts replace or complete the places named in them.

**F1 (last lines of 6.3).** Replace "So Proposition 6 follows if such X_j can be chosen with S + sum_{j!=k} log(|xi_j-z_j|/|z_j|) <= C(1+N) log(4n/d)" by: "So Proposition 6 follows if such X_j can be chosen with the two bounds S <= C log(4n/d) and sum_{j!=k} log(|xi_j-z_j|/|z_j|) <= C(1+N) log(4n/d)." One bound for the sum of both is not enough,
because the second quantity may be very negative and S enters (6.4) with the factor 100 l0. Section 6.7 proves the two bounds separately (S <= E for every path, Lemma 10; the average over the paths for the sum), and C_1 = C(1+N+l0) is as stated.

**F2 (6.1(b)).** The statement on h_{x_m}(T \ G_m) follows from Chebyshev's inequality if l0 > 0, that is tau < 1. For tau = 1 it is empty when m >= 1, because then x_m lies on T, and G_0 = T for m = 0.

**F3 (Section 9, credits).** Sequences with |w_m(x_m)| >= M_m^{-1} ||w_m||_K, with points allowed inside K, are the pseudo Leja sequences of L. Bialas-Ciez and J.-P. Calvi, *Pseudo Leja sequences*, Ann. Mat. Pura Appl. (4) 191 (2012), 53-75, DOI 10.1007/s10231-010-0174-x; tau-Leja is the case M_m = 1/tau. They remark that the argument of Taylor and Totik
(IMA J. Numer. Anal. 30 (2010), 462-486) seems to give subexponential Lebesgue constants for constant M_m; V. Totik (J. Approx. Theory 287 (2023), 105863) proves this for all tau and all K of positive capacity, without a rate. For Theorem B: [P], Theorem 2.2 and Corollary 2.3, contain ||w_n||_K <= c^n exp(C n^{1/2} log n) for Leja sequences and two-sided bounds for |w_n| where g_K > 1/n;
added in Section 5 are the lower bound for |w_n'(x_k)|, by the truncated test function and the separation of the nodes, and the conclusion for Lambda_n.

**F4 (scope of Theorem C).** w_n is T_n minus its Lagrange interpolant at the nodes, where T_n is the monic Chebyshev polynomial of K; so ||w_n||_K <= (1+Lambda_n) ||T_n||_K. Under (H), ||T_n||_K <= n^C c^n (compare T_n with a Fekete polynomial F_n: log||F_n||_K <= (2/(n-1)) log V_n, V_n the maximal modulus of the Vandermonde determinant of n points of K, and use Lemma 2).
So polynomial growth of Lambda_n implies polynomial growth of ||w_n||_K / c^n, and Theorem C is of interest where polynomial growth of Lambda_n is not known.

**F5 (Section 11).** The proposed text is replaced by the text on the sheet N162. Proposition 6 takes the place of the Key Lemma only for sets K with T in K in D^: its reference points are points of T that need not be nodes, and it does not bound the quantity I_tau of [AN].

**Addition to Section 8 (from the audit).** For T in K in D^ one has G(delta) = log(1+2 delta), so diam(K) e^{nG(delta)}/(tau delta) >= 4n/tau for every delta > 0. Hence Theorem A is, up to the value of the exponent, the bound Lambda_n <= C n [diam(K) e^{nG(delta)}/(tau delta)]^C asked for on the sheet, with constants that depend only on tau.
