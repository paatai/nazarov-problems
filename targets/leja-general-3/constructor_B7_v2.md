Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, seventh report, version 2: |w_n'(x_k)| >= exp(-C log^3 n loglog n) ||w_n|| for every uniformly perfect set, and a bound of the same kind for every compact set

Folder leja-general-3. 30 December 2026. Version 2 of constructor_B7.md, prepared by the integrator: the seven cosmetic remarks of the hostile audit are carried out (list in Section 7). Self-contained.

**STATUS.** Hostile audit (audit_hostile_B7.md): Proposition 1, Theorems 1 and 2 VALID, seven cosmetic remarks. Blind reconstruction (blind_reconstruction_B7.md): Theorems 1 and 2 PROVED at level 1, Theorem 1 with log(2+log N) in place of log(2+L_N log N). The exact identities (Proposition 1) were checked numerically by the constructor (code_B/record_identities.py) and by the auditor (code_audit_B7).
A shorter proof of the stronger form is in paper/leja-all-compact-sets. It uses the identities of this text with another radius eps (delta^2/100 in place of delta/22, so that all self-energies lambda_s are comparable) and the counting argument of the blind reader.

## 1. Claims

K is an infinite compact set in the plane, diam K <= 1, 0 < tau <= 1, ell = log(1/tau). (x_i) is a tau-Leja sequence of K: x_0 in K is arbitrary, w_0 = 1, w_t(z) = prod_{i<t}(z-x_i), M_t = log max_K |w_t|, log|w_t(x_t)| >= M_t - ell for t >= 1. Let delta_N = min{ |x_i-x_l| : 0 <= i < l <= N } > 0.

> **Theorem 1.** For all N >= 2 and 0 <= j < N, with L_N = log(22/delta_N),
>     log( ||w_N||_K / |w_N'(x_j)| ) <= C(ell) * L_N * log^2 N * log( 2 + L_N log N ).
> C(ell) depends only on ell; one can take C(ell) = C(1+ell)^2 log(2+ell) with an absolute constant C (audit_hostile_B7.md, Section 3.3). Nothing else is assumed about K. (K may also be finite, if it has more than N points.)

> **Theorem 2.** Let K be uniformly perfect. Then for all n >= 3, 0 <= k < n
>     |w_n'(x_k)| >= exp( -C log^3 n loglog n ) ||w_n||_K   and   Lambda_n <= exp( C log^3 n loglog n ),
> C = C(K,tau) (it depends only on tau and on the constants in the Hoelder estimate of the Green function of K).

*What is new.* The bound known in the project before was exp(C log^4 n) for uniformly perfect sets. The proof below is independent of it and short. The factor L_N is the size of the self-energies lambda_s of the nodes; in the other places only log^2 N loglog N is lost.

*Idea.* D(j,N) = log(||w_N||/|w_N'(x_j)|) (up to ell) is computed exactly along a Markov chain j = s_1 < s_2 < ... < N of nodes ("records"): every visited node s costs its self-energy lambda_s. The same chain gives an exact formula for the mean of the level h_t = M_t - log|w_t| at the later positions.
Since the levels are bounded by the quantity D which we want to estimate, this formula says: if p_s is the probability that s is visited, then the mean of log_2 of the largest increase of p along the path, within a dyadic block of N-s or from one visited block to the next, is O(log(L_N log N)), averaged over the blocks; and p can stay in [2^{-a-1},2^{-a}] only for about (D/lambda)^{1/2} steps, in the mean. This gives a quadratic inequality for max D.

## 2. The chain and two exact identities

**2.1 Point charges with centres.** Let eps := delta_N/22, so |x_i-x_l| >= 22 eps for i != l, i,l <= N. Put k(i,l) = log 1/|x_i-x_l| (i != l) and k(i,i) = log 1/eps. All these numbers are >= 0 and <= log 1/eps, because diam K <= 1. For a set S of indices and u(z) = b + sum_{i in S} a_i log 1/|z-x_i| let u[i] = b + sum_{l in S} a_l k(l,i) (regularised value). D(z,r) is the open disc.

**Lemma 1.** If sum a_i <= 0 and u[i] >= 0 for all i in S, then u >= 0 outside the discs D(x_i,2eps), i in S.
*Proof.* Let -m < 0 be the infimum of u outside the discs. u is harmonic outside S, and at infinity it tends to b (if sum a_i = 0) or to +infinity. If u is constant, then u = u[i] >= 0. Otherwise -m is attained at a point z_0 with |z_0-x_i| = 2eps for some i. Write a = a_i, u = a log(1/|z-x_i|) + v, v harmonic near the closed disc of radius
R' = 20 eps about x_i (the other discs do not meet it, since 22eps-2eps = 20eps). Let W = v + m + a log(1/R'). On |z-x_i| = R' we have W = u+m >= 0, so W >= 0 in the disc; W(z_0) = -a log 10 and W(x_i) = u[i] + m - a log 20. So a <= 0. By Harnack's inequality W(z_0) >= ((20-2)/(20+2)) W(x_i), i.e.
|a| log 10 >= (9/11)(m + |a| log 20), and |a|( log 10 - (9/11) log 20 ) >= (9/11) m > 0. But log 10 = 2.303 and (9/11) log 20 = 2.451. Contradiction. QED

**Lemma 2.** Let S be a non-empty set of indices <= N and z a point outside the discs D(x_i,2eps), i in S. (a) There are unique numbers pi^z_i = pi^{z,S}_i (i in S) and c^S(z) with
    sum_i pi^z_i k(i,l) = log 1/|z-x_l| + c^S(z)  for all l in S,     sum_i pi^z_i = 1 ;                                           (2.1)
they satisfy pi^z_i >= 0, c^S(z) >= 0. (b) For z, y outside S let G^S(z,y) = log 1/|z-y| + c^S(z) - sum_i pi^z_i log 1/|x_i-y|. G^S(z,y) = G^S(y,z). If y is outside the discs D(x_i,22eps) and z != y is outside the discs D(x_i,2eps), then G^S(z,y) >= 0.
*Proof.* Let A be the symmetric matrix with the blocks (k,1;1^T,0). (2.1) says A(pi,-c)^T = (k_z,1)^T with k_z(l) = log 1/|z-x_l|. If A(a,b)^T = 0, then u = b + sum a_i log 1/|z-x_i| has sum a_i = 0 and u[i] = 0, so u = 0 outside the discs by Lemma 1 (for u and -u), hence a = 0, b = 0. So A is invertible and (a) follows, except for the signs.
pi^z_i = b + sum_l a_l log 1/|z-x_l|, (a,b) = row i of A^{-1}; A^{-1}A = 1 gives sum a_l = 0 and the regularised values delta_{il} >= 0 of this function; so pi^z_i >= 0 by Lemma 1. In the same way c^S(z) = b + sum a_l log 1/|z-x_l| with sum a_l = -1 and regularised values 0, so c^S >= 0.
(b) G^S(z,y) = log 1/|z-y| - (k_y,1)A^{-1}(k_z,1)^T is symmetric. As a function of z it is a combination of log 1/|z-.| with coefficient 1 at y and altogether -1 at S; its regularised values at S are 0, and at y (with a small radius eps_y in place of eps) it is log 1/eps_y + O(1) > 0. The proof of Lemma 1 works for these radii (the radius
at each centre is at most 1/22 of the distance to the other centres), so G^S(.,y) >= 0 outside the discs of S and D(y,2eps_y); let eps_y -> 0. QED

**Lemma 3 (adding a node).** Let m be an index not in S, S' = S u {m}, G(m,m) := log 1/eps + c^S(x_m) - sum_i pi^{x_m,S}_i log 1/|x_i-x_m|. Then G(m,m) >= log 20, and for z outside the discs D(x_i,22eps), i in S':
    pi^{z,S'}_m = G^S(z,x_m)/G(m,m),     pi^{z,S'}_i = pi^{z,S}_i - pi^{z,S'}_m pi^{x_m,S}_i  (i in S).
*Proof.* Insert the right-hand sides in (2.1) for S' (with the constant c^S(z) - pi^{z,S'}_m c^S(x_m)): at l in S one gets log 1/|z-x_l| + c^S(z) - pi_m( log 1/|x_m-x_l| + c^S(x_m) ) + pi_m log 1/|x_m-x_l|, as required; at m one gets sum_i pi^{z,S}_i log 1/|x_i-x_m| + pi_m( log 1/eps - sum_i pi^{x_m,S}_i log 1/|x_i-x_m| )
= log 1/|z-x_m| + c^S(z) - G^S(z,x_m) + pi_m( G(m,m) - c^S(x_m) ), as required. Now use the uniqueness. For the lower bound let v(z) = G^S(z,x_m) - log 1/|z-x_m|, harmonic in D(x_m,22eps), v(x_m) = G(m,m) - log 1/eps. On |z-x_m| = 20eps we have G^S >= 0 (Lemma 1 as in the proof of Lemma 2(b)), so v >= - log 1/(20eps) there, hence also at x_m. QED

**2.2 The record chain.** For 0 <= s < N let S_s = {s+1,...,N}, pi^s = pi^{x_s,S_s}, c_s = c^{S_s}(x_s) >= 0, G_s(l,l') = G^{S_s}(x_l,x_l') for l != l' <= s, and lambda_s = G(s,s) of Lemma 3 for S = S_s, m = s. By (2.1) c_s <= log 1/eps, so
    log 20 <= lambda_s <= Lam := 2 log(1/eps) .                                                                        (2.2)
Fix j < N. The *record chain* starts at j and jumps from s < N to i in S_s with probability pi^s_i; it ends at N. The visited indices are called records. Let nu_t be the law of the first record >= t (j <= t <= N), p_t = nu_t({t}) = P(t is a record). So nu_j = delta_j and
    nu_{t+1} = nu_t - p_t delta_t + p_t pi^t      (j <= t < N).                                                          (2.3)

**2.3 Levels.** For z in K put h_t(z) = M_t + sum_{i<t} log 1/|z-x_i| = M_t - log|w_t(z)|. So h_t >= 0 on K, h_0 = 0 and h_t(x_t) <= ell. For i >= t the number h_t(x_i) is finite. For j <= t <= N let y_t = sum_{i>=t} nu_t(i) h_t(x_i) >= 0 (the mean level at the position of the chain).
Let D(l,t) = M_t - M_l + sum_{l<i<t} log 1/|x_l-x_i| for l < t. Since M_l - ell <= log|w_l(x_l)| <= M_l,
    log( ||w_t||/|w_t'(x_l)| ) = D(l,t) + h_l(x_l)  is in  [D(l,t), D(l,t)+ell].                                            (2.4)

**Proposition 1.** Let j < N.
(a) P_{ts} := P(the chain started at t visits s) = G_s(x_t,x_s)/lambda_s for j <= t < s < N. (Here G_s(x_t,x_s) = G_s(t,s).)
(b) D(j,N) + log 1/eps = sum_{t=j}^{N-1} p_t ( lambda_t - (N-t) c_t - sum_i pi^t_i h_t(x_i) ) + h_N(x_N) + sum_{j<t<N} p_t h_t(x_t).
(c) For j <= t_0 < t_1 <= N
    sum_i nu_{t_1}(i) h_{t_0}(x_i) = y_{t_0} - sum_{t_0<=t<t_1} p_t h_t(x_t) + sum_{t_0<=t<t_1} p_t sum_i pi^t_i h_t(x_i) + sum_{t_0<=t<s<t_1} p_s ( G_s(t,s) - c_s ).

*Proof.* (a) By induction on s > t the law of the first record >= s of the chain started at t is pi^{x_t,S_{s-1}}: for s = t+1 this is the definition; if the first record >= s is s itself, the chain jumps with the law pi^s; so the next law is pi_i + pi_s pi^{x_s,S_s}_i (i > s), pi = pi^{x_t,S_{s-1}}, and this is pi^{x_t,S_s}_i by Lemma 3
(S = S_s, m = s). By Lemma 3, too, pi_s = G^{S_s}(x_t,x_s)/lambda_s.
For x = x_l, l < t, let u_t(l) = sum_i nu_t(i) log 1/|x_i-x_l|. By (2.3) and the definition of G_t
    u_{t+1}(l) - u_t(l) = p_t ( c_t - G_t(t,l) )  for l < t.                                                             (2.5)
For l > r >= j the node l is in S_r; by (2.1) the regularised potential sum_i nu_r(i)k(i,l) grows by p_r c_r when r is replaced by r+1. For l > j it is log 1/|x_j-x_l| for r = j. At the time l the mass p_l at x_l is replaced by p_l pi^l. Hence
    u_{l+1}(l) = log 1/|x_j-x_l| + sum_{j<=r<=l} p_r c_r - p_l lambda_l  (l > j),     u_{j+1}(j) = log 1/eps + c_j - lambda_j .              (2.6)
*Evolution of y_t.* h_{t+1}(x_i) = h_t(x_i) + M_{t+1} - M_t + log 1/|x_i-x_t| for i > t. With (2.3)
    y_{t+1} = y_t - p_t h_t(x_t) + p_t sum_i pi^t_i h_t(x_i) + M_{t+1} - M_t + u_{t+1}(t).                                       (2.7)
(b) Sum (2.7) over j <= t < N and insert (2.6); y_N = h_N(x_N), y_j = h_j(x_j), p_j = 1, and sum_{t=j}^{N-1} sum_{r<=t} p_r c_r = sum_r (N-r) p_r c_r.
(c) For i >= t_1: h_{t_0}(x_i) = h_{t_1}(x_i) - (M_{t_1}-M_{t_0}) - sum_{t_0<=t<t_1} log 1/|x_i-x_t|. So the left side of (c) is y_{t_1} - (M_{t_1}-M_{t_0}) - sum_{t_0<=t<t_1} u_{t_1}(t). Insert M_{t_1}-M_{t_0} from (2.7), summed over t_0 <= t < t_1: the left side is
y_{t_0} - sum p_t h_t(x_t) + sum p_t sum_i pi^t_i h_t(x_i) + sum_{t_0<=t<t_1} ( u_{t+1}(t) - u_{t_1}(t) ), and by (2.5) u_{t+1}(t) - u_{t_1}(t) = sum_{t<s<t_1} p_s( G_s(s,t) - c_s ). QED

**Lemma 4 (levels are bounded by losses).** For 0 <= t < i <= N: 0 <= h_t(x_i) <= Hmax := ell + max( 0, max_{0<=l<t<=N} ( D(l,t) + log 1/eps ) ).
*Proof.* Let t >= 1, S = {0,...,t-1}, z = x_i, and h_t[l] = M_t + sum_{l'<t} k(l',l) for l in S. By (2.1) sum_l pi^z_l h_t[l] = M_t + sum_{l'<t} ( log 1/|z-x_l'| + c^S(z) ) >= h_t(z). And h_t[l] = M_t - log|w_t'(x_l)| + log 1/eps <= D(l,t) + ell + log 1/eps by (2.4). QED

*Remark.* The formulas are exact. In (b) all terms with h_t(x_i), i > t, are gains. In (c) the double sum is the expected "occupation" of the nodes that have been passed. The hypothesis h_0 = 0 (no external field) is used only in Lemma 4; with an arbitrary external field Theorem 1 is false (constructor_B5.md, Theorem 2).

## 3. Proof of Theorem 1

**3.1 The inequality for a block.** We use (b) and (c) in the form (h >= 0, h_t(x_t) <= ell, y_{t_0} >= 0)
    D(j,N) + log 1/eps <= sum_{t=j}^{N-1} p_t ( lambda_t + ell - (N-t)c_t ),
    sum_{t_0<=t<s<t_1} p_s lambda_s P_{ts} <= Hmax + ell sum_{t_0<=t<t_1} p_t + sum_{t_0<=s<t_1} (s-t_0) p_s c_s .
If p_t > 0, then p_t P_{ts} = P(t and s are records). So the left side of the second line is at least
    E sum { lambda_s p_s/p_t : t < s records in [t_0,t_1) } .                                                              (3.1)
Let kap = 1 + [log_2 N], B_k = {s : j <= s < N, 2^k <= N-s < 2^{k+1}}, 0 <= k < kap. For k_2 <= k_1 the union of the blocks B_k, k_2 <= k <= k_1, is an interval [t_0,t_1), and s-t_0 <= 2^{k_1+1} <= 2^{k_1-k_2+1}(N-s) for s in it. Let
    V = sum_{t=j}^{N-1} p_t,   Gam = sum_{t=j}^{N-1} (N-t) p_t c_t,   V_k, Gam_k = the parts of these sums with t in B_k .
For the random variable X(k_1,k_2) = sum of lambda_s p_s/p_t over the pairs of records t < s in the union of these blocks we get
    E X(k_1,k_2) <= Hmax + ell V + 2^{k_1-k_2+1} Gam,      E X(k,k) <= Hmax + ell V_k + 2 Gam_k .                                  (3.2)

**3.2 One block along a path.** For a record s < N let a(s) = log_2(1/p_s) >= 0. The indices s < N with p_s < N^{-2} are called *rare*; the expected value of sum lambda_s over the rare records is <= N N^{-2} Lam = Lam/N. From now on "record" means a record < N that is not rare; so a(s) <= 2 log_2 N, and j is a record with a(j) = 0. (V, Q, Gam and the variables X contain the rare indices. If the rare records are left out, X becomes smaller, so (3.2) may be used for the remaining records.)
Let I_k be the number of different integers [a(s)], s a record in B_k. Consider the records t_1 < ... < t_n in B_k with one value of [a]. For r < q we have p_{t_q}/p_{t_r} >= 1/2. So with X' = the part of X(k,k) that belongs to pairs of these records, sum_q lambda_{t_q}(q-1) <= 2X'. For every integer m >= 1
    sum_q lambda_{t_q} <= m Lam + (1/m) sum_q lambda_{t_q}(q-1) <= m Lam + 2X'/m ;
m = 1 + [ (2X'/Lam)^{1/2} ] gives sum_q lambda_{t_q} <= Lam + 2(2 Lam X')^{1/2}. Add up over the I_k values of [a] and use the Cauchy-Schwarz inequality, first for the sum, then for the expectation, and finally for the sum over k. With
    Q = sum_{t=j}^{N-1} p_t lambda_t,    I = E sum_k I_k   (>= 1)
and (3.2), V <= Q, the result is
    Q <= Lam/N + Lam I + 2 ( 2 Lam I sum_k E X(k,k) )^{1/2} <= 2 Lam I + 2 ( 2 Lam I ( kap Hmax + ell Q + 2 Gam ) )^{1/2} .            (3.3)

**3.3 The number of values of a.** Let k(1) > k(2) > ... > k(r), r <= kap, be the blocks that contain records, and let f_i, e_i be the first and the last record in the i-th of these blocks. Let W_i >= 0 be the maximum of 0 and of all differences a(t) - a(s), t < s records, s in the i-th block, t in the i-th or in the (i-1)-th block.
Let a_i^+ and a_i^- be the maximum and the minimum of a on the records of the i-th block. Then a_i^+ <= a(e_i) + W_i and a_i^- >= a(f_i) - W_i, and a(f_i) >= a(e_{i-1}) - W_i for i >= 2. Since a(f_1) = a(j) = 0 and a(e_r) <= 2 log_2 N,
    sum_i ( a_i^+ - a_i^- ) <= sum_i ( a(e_i) - a(f_i) + 2W_i ) <= 2 log_2 N + 3 sum_i W_i ,
    sum_k I_k <= sum_i ( 2 + a_i^+ - a_i^- ) <= 2 kap + 2 log_2 N + 3 sum_i W_i .                                              (3.4)
2^{a(t)-a(s)} = p_s/p_t and lambda_s >= 1; so W_i <= log_2( 1 + X(k(i-1),k(i)) ) for i >= 2, and W_1 <= log_2( 1 + X(k(1),k(1)) ), where k(1) is the block of j.
For k_1 > k_2 let th(k_1,k_2) be the probability that B_{k_1}, B_{k_2} contain records and the blocks between do not. The logarithm is concave; so with L_0 = log_2( 1 + Hmax + ell V + Gam ) and (3.2)
    E sum_{i>=2} W_i <= sum_{k_1>k_2} th ( log_2(1/th) + log_2( 1 + E X(k_1,k_2) ) ) <= sum th log_2(1/th) + sum th ( k_1-k_2+1+L_0 ) .
Here sum th = E(r-1) <= kap, sum th (k_1-k_2) <= kap, and sum th log_2(1/th) <= kap (1+log_2 kap), because there are at most kap^2/2 pairs. Hence E sum W_i <= (kap+1)( 4 + log_2 kap + L_0 ) and
    I <= 6 kap ( 6 + log_2 kap + L_0 ) .                                                                                (3.5)

**3.4 End of the proof.** Let b = 1+ell, E_1 = Lam I. By 3.1 and lambda_t >= 1
    D(j,N) + log 1/eps <= b Q - Gam .                                                                                     (3.6)
In (3.3) use 2(2E_1 ell Q)^{1/2} <= Q/2 + 4 ell E_1:
    Q <= (4+8 ell) E_1 + 4 (2 E_1 kap Hmax)^{1/2} + 8 (E_1 Gam)^{1/2} .                                                       (3.7)
Since 8b(E_1 Gam)^{1/2} <= Gam/2 + 32 b^2 E_1, (3.6) gives
    D(j,N) + log 1/eps <= 40 b^2 E_1 + 6 b ( E_1 kap Hmax )^{1/2} - Gam/2 .                                                   (3.8)
C denotes constants that depend only on ell. By (3.7) Q <= C( E_1 + kap Hmax + Gam ), so L_0 <= C + log_2 kap + 2 log_2(1+Hmax) + 2 log_2(1+Gam) + log_2(1+E_1), and (3.5) reads
    E_1 <= C Lam kap ( 1 + log_2 kap + log_2(1+Hmax) + log_2(1+Gam) + log_2(1+E_1) ) .
An inequality y <= a( B + log_2(1+y) ) with a, B >= 1 implies y <= 2a( B + 4 + log_2(1+a) ). So, with Lf := log_2( 2 + Lam kap + Hmax ),
    E_1 <= C Lam kap ( Lf + log_2(1+Gam) ) .
Insert this in (3.8). The terms with log_2(1+Gam) are absorbed by Gam/2: C Lam kap log_2(1+Gam) <= Gam/4 + C Lam kap Lf, and A ( log_2(1+Gam) )^{1/2} <= Gam/4 + C A (log_2(2+A))^{1/2} for A = C kap ( Lam Hmax )^{1/2}. The result is
    D(j,N) + log 1/eps <= C ( Lam kap Lf + kap ( Lam Hmax Lf )^{1/2} ) .                                                      (3.9)
The same holds for D(l,t), 0 <= l < t <= N, in place of D(j,N): use the nodes x_0,...,x_t, the same eps and the same Hmax (Lemma 4 for t is contained in Lemma 4 for N, and kap for t is not larger), with t in place of N in the definitions of kap, B_k and "rare"; for t = 1 there is one block, and (3.5) holds because kap+1 <= 2kap. Take the maximum over l < t. With Lemma 4: Hmax <= ell + C( Lam kap Lf + kap (Lam Hmax Lf)^{1/2} ), hence Hmax <= C Lam kap^2 Lf, and then
Lf <= C log_2( 2 + Lam kap ). So
    max_{0<=l<t<=N} D(l,t) <= C(ell) Lam kap^2 log_2( 2 + Lam kap ),     Lam = 2 log( 22/delta_N ),  kap = 1+[log_2 N] .               (3.10)
With (2.4) and kap <= C log N this proves Theorem 1. QED

## 4. Proof of Theorem 2

Scaling K -> aK multiplies ||w_n||/|w_n'(x_k)| by |a| and does not change Lambda_n. So the statement is invariant up to a constant factor, and we may assume diam K <= 1. K is uniformly perfect; so its Green function g with pole at infinity satisfies g(z) <= C dist(z,K)^beta, beta > 0. For t <= n and rho := n^{-1/beta} the Bernstein-Walsh inequality gives |w_t| <= C||w_t|| at all points with distance <= rho from K.
*Separation.* Let l < t <= n. w_t(x_l) = 0, so by the Schwarz lemma |w_t(z)| <= C (|z-x_l|/rho) ||w_t|| for |z-x_l| <= rho. Since |w_t(x_t)| >= tau||w_t||, |x_t-x_l| >= c rho. Hence delta_n >= c n^{-1/beta} and L_n <= C log n. Theorem 1 gives the first claim.
*Lebesgue constants.* The fundamental polynomial L_k = w_n/(w_n'(x_k)(z-x_k)) is bounded on K by ||w_n||/(rho|w_n'(x_k)|) where |z-x_k| >= rho, and by C||w_n||/(rho|w_n'(x_k)|) in |z-x_k| <= rho (maximum principle in this disc). So Lambda_n <= n C n^{1/beta} max_k ||w_n||/|w_n'(x_k)|. QED

## 5. Remarks

1. *General compact sets.* If K is regular, G_K(d) = max{ g(z) : dist(z,K) <= d } and n G_K(d) <= 1, then delta_n >= c tau d as in Section 4. So Theorem 1 bounds log(||w_n||/|w_n'(x_k)|) by C l^3 log l with l = log(en/d), with an absolute constant for tau = 1.
2. *Where the logarithms come from.* (i) One factor kap^{1/2} from the number of the dyadic blocks of N-s and one factor (kap loglog)^{1/2} from the number of values of a(s) (Section 3.3); together they give log^2 N loglog N for max D after the quadratic inequality is solved. (ii) The factor Lam from the self-energies lambda_s.
With individual radii eps_i (conditions |x_i-x_l| >= 22 max(eps_i,eps_l)) the same proof works, and Lam can be replaced by the maximum of the corresponding lambda_s, which are about log( dist(x_s, later nodes)/eps_s ). If the nodes can be given radii such that all lambda_s <= C, for instance eps_s >= c dist(x_s, {x_{s+1},...,x_N}), then the bound is
C log^2 N loglog N. I expect that this is the right order of the upper bound in general; the obstacle are nodes that have near neighbours with smaller indices at many scales.
3. *Sharpness inside the method.* In (3.1) the pairs with p_s > p_t are expensive and the pairs with p_s << p_t are cheap. So a path along which p decreases by the factor 2 at each step is not excluded by (3.1); it has at most C log N steps, unless p increases again, and this is what Section 3.3 controls.
4. *External fields.* Proposition 1 is true for every initial field h_0 >= 0 on K. But Lemma 4 needs h_0 = 0, and for arbitrary fields only the bound C (N log)^{1/2} is true in general (constructor_B5.md, Theorems 2 and 3).
5. *Numerical check* (code_B/record_identities.py; circle, four arcs, planar Cantor set; N = 60, tau = 0.5, two seeds): Proposition 1(a),(b),(c) with errors <= 3e-14 for five pairs (t_0,t_1); the second line of 3.1 holds with a margin >= 1.3; all pi^s_i > 0.

## 6. Facts used, literature

Harnack's inequality, Schwarz lemma, Bernstein-Walsh inequality. Hoelder continuity of the Green function of uniformly perfect sets: L. Carleson, V. Totik, Acta Sci. Math. (Szeged) 70 (2004), 557-608, pp. 562-563 (this is the reference of Andrievskii and Nazarov). It follows from the capacity density condition cap(K n D(a,r)) >= cr of Ch. Pommerenke (Uniformly perfect sets and the Poincare metric, Arch. Math. 32 (1979), 192-199)
by iteration of max_{D(a,r/2)} g <= (1-q) max_{D(a,r)} g. Question: Andrievskii and Nazarov, J. Approx. Theory 275 (2022). The bound exp(C log^4 n) for uniformly perfect sets: paper/leja-planar-sets, Corollary 5. Subexponential growth without a rate for all sets of positive capacity: Totik, J. Approx. Theory 287 (2023). The hostile auditor searched for a published bound of the form of Theorems 1 and 2 (30 December 2026) and found none.

## 7. Changes against constructor_B7.md

1. Section 4, first line: scaling (remark 1 of the audit). 2. "Idea": what "p can hardly increase" means (2). 3. Theorem 1: the dependence on ell, and K may be finite (3, 7). 4. Section 3.2: rare indices (4). 5. Section 3.4: the pairs (l,t), t < N (5). 6. Section 6: references (6).
7. Status lines. Left out: the list for the auditor and the old text for the sheet (Sections 7 and 8 of the audited text). Remarks 2, 3 and 4 in Section 5 were not checked by the auditor; remark 2 contains an expectation, not a result.
