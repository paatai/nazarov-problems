Curated by Paata Ivanisvili

# Problem N162 (Andrievskii-Nazarov), constructor B, fifth report, version 2: sets with small gaps, and the limit of all methods with an arbitrary external field

Folder leja-general-3. 30 December 2026. Version 2 of constructor_B5.md, prepared by the integrator: all fixes of the hostile audit are carried out (list in Section 9). It continues constructor_B4.md (criterion (S_e)) and constructor_B2.md (graphs).

**STATUS.** Hostile audit (audit_hostile_B5.md): Theorems 2, 3 and Proposition 4 VALID, Theorem 1 VALID WITH FIXES. Blind reconstruction (blind_reconstruction_B5.md): Theorems 2, 3 and Proposition 4 PROVED at level 1; Theorem 1 PROVED at level 2 (the reader received the statements of the key lemmas). Section 7 was added by the integrator and has no other reader.
The audited text also contains sketches and heuristics (its Sections 6.2 to 6.4, 7, 8 and 11). Nobody has checked them, and they are left out here. The results below concern subsets of finite unions of segments and weighted sequences. They do not decide for which other sets K the Lebesgue constants of Leja points grow at most polynomially.

## 1. Claims

*Notation.* A **greedy chain** consists of distinct points X_1,...,X_m in the plane and real numbers c_1,...,c_m with
    (G)   c_t - c_s <= ell + sum_{s<=l<t} log|X_t - X_l|     for 1 <= s < t <= m.
For w in C let Delta_{s,t}(w) = c_t - c_s - sum_{s<=l<t} log|w-X_l|. So (G) says Delta_{s,t}(X_t) <= ell. If (x_i) is a tau-Leja sequence of K, ell = log(1/tau), M_i = log max_K |w_i|, then X_i = x_{j+i}, c_i = M_{j+i} is a greedy chain, because
c_t - c_s - sum log|x_t-x_l| = [M_t - log|w_t(x_t)|] - [M_s - log|w_s(x_t)|] (indices shifted) <= ell - 0. If diam K <= 1, then D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i| <= Delta_{1,N-j}(x_j), since M_{j+1} <= M_j. This is all that the
methods of the reports B, B2, B3, B4 use: the history of the sequence enters only through (G) ("arbitrary external field").

> **Theorem 1 (gaps, nodes anywhere on a graph).** Let Gamma be a finite union of segments. There is C = C(Gamma,ell) such that D(j,N) <= C log(1/delta) for every tau-Leja sequence of a compact set K in Gamma and all j < N, if x_0,...,x_N have mutual distances >= delta, delta <= 1/2. The points need not lie on the outer boundary of K or Gamma.
> Consequently, for uniformly perfect K in Gamma: Lambda_n <= C n^C and |w_n'(x_k)| >= n^{-C}||w_n||_K for 0 <= k < n, n >= 2, where C depends only on Gamma, tau, diam K and the constant of uniform perfectness of K. Example: K_delta = (a square without an open interval of length delta) + (a segment, or a Cantor set
> on a segment, inside the square): C does not depend on delta.

> **Theorem 2 (limit of the method).** There are absolute constants C, c > 0 such that:
> (a) For every R >= 2 there are points x_0 = 0, x_1,...,x_N in the disc |z| <= R, N <= 96 R^2, with mutual distances >= 1/32, and a continuous function h >= 0 on C with h(x_0) = 0, such that for every compact set K containing the points
>     e^{-h(x_k)}|w_k(x_k)| = max_K e^{-h}|w_k|  for 0 <= k <= N,   but   |w_N'(x_0)| <= e^{-R/2} max_K e^{-h}|w_N| .                                  (1.1)
> (b) There is a continuum K_o that is equal to its outer boundary and satisfies length(K_o n B(z,r)) <= C r for all discs, and for arbitrarily large N there are points x_0,...,x_N in K_o with mutual distances >= N^{-3} and a continuous h >= 0 with h(x_0) = 0, such that the first part of (1.1)
> holds for K = K_o, but |w_N'(x_0)| <= exp(-c (log N)^2) max_{K_o} e^{-h}|w_N| .

*Meaning.* In the original problem the nodes x_0,...,x_{j-1} act on the later ones through the function h_j = M_j - log|w_j|, and the methods of the reports B, B2, B3, B4 use only that h_j >= 0 on K and h_j(x_j) <= ell. By Theorem 2 such a method cannot give the polynomial
bound for all uniformly perfect sets (every continuum is uniformly perfect), not even for Ahlfors regular ones. One has to use more about the earlier nodes. The theorem is about weighted sequences. It says nothing about the Lebesgue constants of Leja sequences without a weight.
The sequences are finite, and h depends on N; the theorem gives no single infinite weighted Leja sequence with superpolynomial loss.

> **Theorem 3 (it cannot be worse than (a)).** For every greedy chain X_1,...,X_m, m >= 2, and every y such that the points y, X_1,...,X_m have mutual distances >= delta and diameter <= 1,
>     Delta_{1,m}(y) <= 1 + ell + (ell + 2 lambda)(2 lambda m/log(2m-1))^{1/2},     lambda = log(8m/delta).
> So for delta >= m^{-A} every greedy chain in the plane satisfies Delta_{1,m}(y) <= C(A)(1+ell) m^{1/2} log m.

> **Proposition 4 (stages).** Let Q be a class of closed sets that is invariant under similarities, and suppose that the *stage increments* of Q (defined in Section 6) are bounded by H < infinity. Then Delta_{1,m}(y) <= (H+1)(1 + 2 log(L/d)), d = min |y-X_l|, L = |y-X_m|, for all Gamma in Q, all greedy chains with
> nodes on Gamma and all y in Gamma that are not nodes. So the polynomial bound holds for all tau-Leja sequences of compact sets K with Hoelder continuous g_K, if the nodes lie on a set of the class.

**Remark (why (S_e) does not give Theorem 1).** Let a compact set Gamma contain 0 and the arc a_delta = {e^{i theta}: delta/2 <= theta <= 2pi - delta/2}. If 0 < e <= 1 is fixed and delta is small, Gamma does not have the property (S_e) of constructor_B4.md. *Proof.* Let Z start at 0 and let S be the hitting time of a_delta; S <= T_X for all X
in a_delta. So E|Z_S-X|^e <= |0-X|^e = 1. Integrate over X with respect to the normalised arclength nu of a_delta: E p(Z_S) <= 1, p(w) = int |w-X|^e dnu(X). But for |w| = 1 and delta -> 0 p(w) tends uniformly to Gamma(1+e)/Gamma(1+e/2)^2 > 1. QED
So a uniform slack at all distances is impossible; the process of constructor_B2.md has slack only for the points on the edge of z, and this is enough.

## 2. Ledger

| Nr. | Statement | Hostile audit | Blind reconstruction |
|---|---|---|---|
| 1 | Theorem 1: D(j,N) <= C(Gamma,ell) log(1/delta) for nodes anywhere on a finite union of segments; constants independent of gaps. Uses constructor_B2.md with the repairs in Section 3 | valid with fixes (carried out) | level 2 |
| 2 | the same for finite unions of C^4 arcs (circle with a gap and a set inside) | only through the audit of constructor_B2_curved.md with its fixes C1 to C3; checked less carefully | none |
| 3 | Theorem 2(a), (b): the weighted statement is false, exp(-c N^{1/2}) in a disc, exp(-c log^2 N) on an Ahlfors regular continuum K_o which is its own outer boundary | valid | level 1 (with a simpler construction for (a): N <= 8R^2+1, distances >= 1/4) |
| 4 | Theorem 3: Delta <= C(1+ell) m^{1/2} log m for all greedy chains in the plane with polynomially separated points | valid | level 1 |
| 5 | Proposition 4: finite stage increments H imply the polynomial bound for all fields | valid | level 1 |
| 6 | (S_e) fails uniformly for almost closed curves with a point inside | valid | not asked |
| 7 | Section 7: size of the quotient I_tau for separated points of the plane | none (integrator only) | none |

## 3. Proof of Theorem 1: nodes on edges that do not face the unbounded component

This section lists the changes to constructor_B2.md (numbers of lemmas and formulas as there). That text was audited (audit_hostile_B2.md, Part 1: valid with fixes). The repairs that are needed here are given at the end of this section; the auditor of the present text checked that they hold word by word for inner edges. In that report Gamma is first reduced (Lemma 1 there) to a graph each point of which lies on the boundary of the unbounded component Omega of C \ Gamma. This was used at
one place only: to define the number a_z of (6.1) by int R_z dmu = 0 one needs mu' > 0; mu = equilibrium measure of Gamma. *We omit this reduction.* Let Gamma be any finite union of closed segments of positive length, diam Gamma <= 1, V the set of its
vertices. The *faces* are the components of the complement of Gamma in the sphere (they may be multiply connected). Each side of an edge faces the same face along the whole edge. An edge is *outer* if one of its sides faces Omega, and *inner* otherwise.

**Change 1 (definition of a_z).** On outer edges as before. For z on an inner edge put a_z = 3/c_*^2.

*Lemma 7 for z on an inner edge.* (i) is trivial. (ii) By Lemma 4(b) int f_X psi_z dw = R_z(X) - int R_z dmu, so we need int R_z dmu = 0. Now mu = 0 on the edge e(z), and S_z and 1-chi_z are supported on e(z). It remains to see that int chi_z q_z dmu = 0. For
zeta = z+s tau, |s| small, int log|X-zeta| dmu(X) = log cap Gamma, because the equilibrium potential has this value on the closure of every bounded face. The support of mu has positive distance from z, so we may differentiate twice with respect to s at s = 0 and obtain
- int q_z dmu = 0, and chi_z = 1 on the support of mu. So int R_z dmu = 0 for every value of a_z. (iii) The proof uses only that a_z >= 1/(2c_*^2) and that c_*, c_1 are small. (iv) The identity (6.6), A_0[chi_z q_z](w) = L[P(w,z+t tau)], was derived for a point
w' in an arbitrary face D from int log|X-zeta| domega_{w'}(X) = log|w'-zeta| (minus g(w') if D = Omega), which holds for all zeta in Gamma, whether zeta lies on the boundary of D or not. So (iv) follows as before.

**Change 2 (P may vanish).** P(z,w) > 0 if and only if some side of z and some side of w face the same face. Otherwise w is not on e(z), and the three parts of psi_z(w) vanish: A_0[chi_z q_z](w) = L[P(w,z+t tau)] = 0, A_0[chi_z S_z](w) = int S_z(X)P(X,w)dX = 0 and
A_0[1-chi_z](w) = int (1-chi_z(X))P(X,w)dX = 0 (S_z and 1-chi_z live on e(z)). So Lemma 7(iv) and J ~ P~ in Lemma 8(a) remain true in the form 0 = 0. All estimates of the kernel in Lemma 5(b), (c), (d), (f), (g) and in Lemma 6 are proved for each pair of sides that
face a common face, and the pairs are the same for all points of an edge.

**Change 3 (irreducibility).** Z hits every given point of Gamma_0 in finite time almost surely: the sphere without the finite set V is connected, so any two faces can be joined by a chain of faces in which neighbours have a common edge. Hence from every point
the process reaches every edge by a bounded number of jumps with probability >= c.

**Change 4 (Lemma 8(b)).** If |X-z| >= 2rho, then int f_X domega^u_z - f_X(z) = - g_{Gamma'}(z,infinity), which is 0 if z lies in a bounded component of C \ Gamma'. If |X-z| < 2rho, the middle term is still at most the Green function of the component of z with pole at X. So
the inequality A f_X(z) <= - c_2 d s_z(X), called (G) in constructor_B2.md, and (SM) hold.

*The other parts.* Lemma 2 uses only that the process stands on nodes at the times T_i, and h_i >= 0 at the nodes. Lemmas 9, 12, 13, 14 and 15 are local at a vertex or on an edge, and use this inequality, (SM), Lemma 5 and J ~ P~. At a vertex every sector belongs to a face and neighbouring
rays border a common sector, as before. Lemma 10 and Lemma 11 use (SM), Lemma 5(g) and Lemma 9, and at distances >= r_0 from v Change 3. So Proposition 3 of constructor_B2.md holds for every finite union of segments, and with it
    D(j,N) <= C(Gamma,ell) log(1/delta).                                                                          (3.1)
Only |x_i-x_k| >= delta, h_i >= 0 at the nodes and h_i(x_i) <= ell were used (and M_{i+1} <= M_i, because diam K <= 1). This is the first part of Theorem 1.

*Second part.* Let K in Gamma be uniformly perfect. Then g_K is Hoelder continuous with constants that depend only on the constant of uniform perfectness and on diam K, so delta >= c N^{-A} (separation lemma), and the bounds for Lambda_n and w_n' follow as in constructor_B2.md.
*The example.* Let Gamma be the boundary of the square [-1,1]^2 together with a closed segment I inside, and let K_delta in Gamma consist of the boundary of the square without an open interval of length delta on one side, and of L = I or a middle-third Cantor set L on I. Let the
annulus r < |z-a| < R separate two parts of K_delta. The outer part Q of K_delta is connected, so it lies in |z-a| <= r or in |z-a| >= R. In the first case the disc |z-a| <= r contains the four corners, so the whole square, and the annulus separates nothing. In the second case some p in L satisfies |p-a| <= r. One pair of
opposite sides is complete, so dist(p,Q) <= 1 and R <= r+1. If L lies in |z-a| <= r, then r >= diam(I)/2 and R/r <= 1+2/diam(I). Otherwise the annulus separates L; then L is the Cantor set, and R/r <= C. So the constant of uniform perfectness does not depend on delta. QED

*Circle.* For the circle with a gap of length delta and a segment, or a C^4 arc, inside, the same four changes apply to constructor_B2_curved.md (graphs of C^4 arcs; audit_hostile_B2.md, Part 2, with the fixes C1 to C3). This version was checked less carefully.

*Numerical check* (code_B/gap_test.py): circle and square, inner segment and inner Cantor set, delta = 0.3, 0.03, 0.003, 0.0003, tau = 1 and 0.3, N = 100 and 400, one run each: max_j D(j,N)/log N lies between 0.19 and 0.66, without a trend in delta. Only one or two of the
nodes lie inside in these runs. The hostile auditor made own tests with many nodes inside (audit_hostile_B5.md, Section 4-4).

**Repairs of constructor_B2.md** (from audit_hostile_B2.md; all three are local at a vertex v).

**(1a) Density of a re-entrance (after (SM), and "Entrance density" in Section 9 there).** The bound "<= C delta_1 P(z_1,w)" with one point z_1 is false at a branch point. Replace the sentence by:
> For every z in Gamma with |z-v| <= delta_1 the density of e_z at w, |w-v| >= 3delta_1, is comparable to delta_1 sum_e P(z_e,w), where e runs through all rays at v and z_e in e, |z_e-v| = delta_1. (Use (7.2) with Gamma n B(v,2delta_1) in place of J_r, Lemma 5(a) for s -> P(s,w) on each ray, and c <= g(z,s) <= C(1+log(2delta_1/|s-z|)) for |s-v| <= 3delta_1/2.)
> Lemma 5(g) holds for each z_e, hence for re-entrances. Moreover e_z gives a probability >= c to {w in e: 2delta_1 <= |w-v| <= 5delta_1/2} for every ray e.

In Section 9 replace "After a re-entrance ... int_{|z-v|<3delta_1} G(z)dz" by:
> After a re-entrance at v, for every ray e at v, Z stays with probability >= c for a time >= c delta_1 in {z in e: delta_1 < |z-v| < 3delta_1}, where it does not meet E_{i+1}. So the expected number n_v of re-entrances at v satisfies n_v delta_1 <= C int_{z in e, |z-v|<3delta_1} G(z)dz for every ray e, and n_v delta_1 sum_e P(z_e,w) <= C int_{|z-v|<3delta_1} G(z)P~(z,w)dz.

**(1b) Lemma 10.** The number of upward crossings of one level is infinite for a diffusion. Replace the text from "After tau the process crosses" to the end by:
> If o >= log r_0-C the lemma is trivial, since L <= 0. Let tau_0 = tau (tau_0 = 0 if L(z) <= o), sigma_k = inf{u >= tau_k: L(Z_u) >= o+1}, tau_{k+1} = inf{u >= sigma_k: L(Z_u) <= o}, and let N be the number of the k >= 0 with sigma_k < T. If tau_k <= T <= sigma_k, then (L(Z_T)-o)^+ <= 1, or T = sigma_k and the overshoot has a mean <= C.
> By the overshoot estimate E[(L(Z_{sigma_k})-o)^+ | F_{tau_k}, sigma_k < T] <= C, and by the first part, applied at sigma_k, E[(L(Z_T)-o)^+; T < tau_{k+1} | F_{sigma_k}] <= (L(Z_{sigma_k})-o)+C. So E(L(Z_T)-o)^+ <= (L(z)-o)^+ + C + C E N. Given sigma_k < T, we have L(Z_{sigma_k}) <= o+C with probability >= 1/2.
> From there Z reaches with probability >= c, by at most k(v)+1 jumps and always staying in {L > o}, a point w on the ray of e_0 with o+1/8 <= L(w) <= o+1/4 (proof of Lemma 9(a)), and then runs through e_0 before its next jump (Lemma 9(b), since |w-e_0| <= |w-v|/4). Since L(e_0) = o, this gives T <= tau_{k+1}. So P(N > k+1 | N > k) <= 1-c/2, and E N <= C. QED

**(1c) Lemma 15, definition of an attempt.** Replace "Call the part of the path between ... an attempt" and the next sentence by:
> An attempt begins at a time theta_m with Z_{theta_m} in W_N such that m = 0 or Z_{theta_{m-1}} not in W_N. It ends at the first theta_l, l > m, with Z_{theta_l} not in W_N, or earlier at T_i, at the first good event, or at the first jump into U. (So an exit from W_N inside of a step is ignored; during the steps of an attempt the path stays in W_{N+C_1'} except at the end of a step.)
> By (1), with probability >= c_9 the first step of an attempt contains T_i, a good event or a jump into U. So the mean number of attempts before the first of these events is <= 1/c_9.

**(2) Lemma 5(g), second claim, for bounded faces.** Add:
> If s <= r_0, the rays of S contribute at least c a^{kappa_S-1} s^{-kappa_S} to P(z,{|w-v| >= s}), because they have length >= 8r_0. If s > r_0 and us <= 1, then u <= 1/r_0, and P(z,{|w-v| >= us}) <= P(z,{|w-v| >= s}) <= r_0^{-kappa_min} u^{-kappa_min} P(z,{|w-v| >= s}); both sides may be 0, if the face of S is small.

## 4. Proof of Theorem 2: rings

**4.1 The weight.** Let x_0,...,x_N be distinct points, w_k = prod_{l<k}(z-x_l), w_0 = 1. A *path* is a sequence 0 = s_0 < s_1 < ... < s_r = t. Put g_0 = 0 and
    g_t = min over all paths from 0 to t of sum_{q=1}^r sum_{s_{q-1}<=l<s_q} log|x_{s_q}-x_l|,     h(z) = max_{0<=k<=N} ( log|w_k(z)| - g_k ).
h is continuous, as the maximum of finitely many continuous functions with values in [-infinity,infinity), one of which is 0 (the term k = 0); all g_k are finite, because the points are distinct. So h >= 0, and h(x_0) = 0, since w_k(x_0) = 0 for k >= 1. If we append t to a shortest path to k < t, we get g_t - g_k <= sum_{k<=l<t} log|x_t-x_l|, i.e. log|w_k(x_t)| - g_k <= log|w_t(x_t)| - g_t. Since w_k(x_t) = 0 for k > t, h(x_t) = log|w_t(x_t)| - g_t. So
log|w_k| - h <= g_k everywhere, with equality at x_k. This is the first property in (1.1), for every compact K that contains the points, and max_K e^{-h}|w_N| = e^{g_N}. With n(l) = the first index > l on the path,
    log( max_K e^{-h}|w_N| / |w_N'(x_0)| ) = min over the paths from 0 to N of  D(path) = sum_{0<=l<N} log|x_{n(l)}-x_l| - sum_{1<=l<N} log|x_0-x_l| .                     (4.1)

**4.2 The points.** For q = sum_i q_i 2^i, q_i in {0,1}, let rev(q) = sum_i q_i 2^{-i-1}, zeta_q = exp(2 pi i rev(q)) (van der Corput points on the unit circle), b(q) = sum_i q_i. Let n_s = 2^{p_s} be the power of 2 in [64s,128s), s = 1,...,R. The sequence is x_0 = 0, then
the points s zeta_q, 0 <= q < n_s, for s = 1, then for s = 2, ..., s = R, in each ring in the order of q. So N = sum n_s <= 64R(R+1) <= 96R^2. In ring s the mutual distances are >= 2s sin(pi/n_s) >= 4s/n_s >= 1/32; different rings have distance >= 1.

**Lemma 1.** Let P_m(z) = prod_{q<m}(z-zeta_q), c_0 = e^{-2}/2. (a) |P_m(zeta_m)| = 2^{b(m)} = max_{|z|=1}|P_m(z)|. (b) |P_m(z)| >= c_0 2^{b(m-1)}/s for m >= 1, s >= 1, |z| >= 1+1/s. (c) If n = 2^p, 0 <= y < n and |z| >= 1+1/s, then
|prod_{y<=q<n}(z-zeta_q)| >= c_0 2^{p-b(y)}/s.

*Proof.* Let m = 2^{a_1}+...+2^{a_r}, a_1 > ... > a_r, m_i = 2^{a_1}+...+2^{a_i}. For q < 2^{a_i} rev(m_{i-1}+q) = rev(m_{i-1})+rev(q), and rev(q) runs through the multiples of 2^{-a_i} in [0,1). So P_m(z) = prod_i ( z^{2^{a_i}} - zeta_{m_{i-1}}^{2^{a_i}} ).
Moreover 2^{a_i}(rev(m)-rev(m_{i-1})) = 1/2 + sum_{k>i} 2^{a_i-a_k-1} is 1/2 plus an integer, so zeta_{m_{i-1}}^{2^{a_i}} = - zeta_m^{2^{a_i}}. Hence
    |P_m(z)| = prod_i |u^{2^{a_i}}+1|,   u = z/zeta_m .                                                                (4.2)
This gives (a). (b) By (4.2) for m-1, |P_m(z)| = |u-1| prod_{a in A}|u^{2^a}+1|, u = z/zeta_{m-1}, A = set of the b(m-1) exponents of m-1. All zeros of P_m have modulus 1, so |P_m| increases along rays outside the unit disc, and we may take |u| = rho = 1+1/s. Let
f_a = |u^{2^a}+1|/2 > 0 and let k be the integer with 2^{k-1} <= s < 2^k. First, |u-1| prod_{a<k} f_a = |u^{2^k}-1|/2^k >= (rho^{2^k}-1)/2^k >= rho-1 = 1/s. For a < k f_a <= (rho^{2^a}+1)/2 <= rho^{2^a} <= exp(2^a/s), and sum_{a<k} 2^a/s < 2^k/s <= 2; so if we
omit the factors with a not in A, the product is still >= e^{-2}/s. For a >= k we have rho^{2^a} = (rho^s)^{2^a/s} >= 2^{2^{a-k}}, so f_a >= (rho^{2^a}-1)/2 is >= 1/2 for a = k and >= 3/2 for a > k. So |u-1| prod_{a in A} f_a >= e^{-2}/(2s). (c) For q < n
rev(q)+rev(n-1-q) = 1-1/n, so zeta_{n-1-q} = omega conj(zeta_q), omega = exp(-2 pi i/n). Hence the product in (c) has the modulus |P_{n-y}(omega conj(z))|; apply (b) with m = n-y and b(n-1-y) = p-b(y). QED

**4.3 Every path costs at least 1 per ring.** Fix a path from 0 to N. Let T_s be the sum of log|x_{n(l)}-x_l| - log s over all l < N in ring s. Since |x_l| = s there, D(path) = log|x_{n(0)}| + sum_s T_s, and |x_{n(0)}| >= 1.
*(i) s < R, no path node in ring s.* Then n(l) is the same for all l in the ring; with w = x_{n(l)}/s, |w| >= 1+1/s, T_s = log|w^{n_s}-1| >= log((1+1/s)^{64s}-1) >= log(2^{64}-1) > 1.
*(ii) s < R, path nodes at the positions q = y_1 < ... < y_a.* By Lemma 1(a) the terms with y_i <= q < y_{i+1} have the sum log|P_{y_{i+1}}(zeta_{y_{i+1}})| - log|P_{y_i}(zeta_{y_{i+1}})| >= (b(y_{i+1})-b(y_i)) log 2, and those with q < y_1 the sum b(y_1) log 2.
Together: >= b(y_a) log 2. For q >= y_a the next path node lies in a later ring, and Lemma 1(c) gives >= log( c_0 2^{p_s-b(y_a)}/s ). So T_s >= log(c_0 n_s/s) >= log(32 e^{-2}) > 1.
*(iii) s = R.* x_N is the last point of ring R and a path node, so as in (ii) T_R >= b(n_R-1) log 2 > 0.
Hence D(path) >= R-1 >= R/2 for every path, and Theorem 2(a) follows from (4.1). QED

**4.4 Proof of (b).** Let A_s = {2^{-s} e^{i theta}: 4^{-s} <= theta <= 2 pi}, s = 0,1,2,..., and let K_o be the union of [0,1] and all A_s. K_o is compact and connected. Its complement is connected: the ring domains 2^{-s-1} < |z| < 2^{-s} without the segment are connected, and neighbouring ones
are joined through the gap of A_s. So K_o is its own outer boundary, and length(K_o n B(z,r)) <= Cr. Let p >= 2, n = 2^p. The sequence is x_0 = 0, then the points 2^{-s} zeta_q, 0 <= q < n, for s = 2p, then for s = 2p-1, ..., s = p+1. They lie in K_o, since 4^{-s} < 2 pi/n for s >= p. N = p 2^p, and the
mutual distances are >= 4 * 2^{-2p}/n = 4 * 2^{-3p} >= N^{-3}. Take h from 4.1. In (4.1) the term l = 0 is >= -2p log 2. For every ring except the last one all later points have at least twice the modulus. So for the sum T_s over a ring, with its radius as unit, 4.3 (i), (ii) with "s = 1" give
T_s >= min( log(2^n-1), log(c_0 2^p) ), and T >= 0 for the last ring. Hence D(path) >= (p-1) log(c_0 2^p) - 2p log 2 >= c p^2 for large p, and p >= c log N. QED

So the loss is about log n for each dyadic scale at which there are n nodes in a bad order, not O(1).

**4.5 Remarks.** 1. A Leja sequence is a tau-Leja sequence for all tau <= 1. For ell > 0 one may add ell for every path node; exact values by dynamic programming (code_B/qstar_rings.py, n_s in [4s,8s) and [8s,16s)): for ell = 0 the minimum in (4.1) is
29.4 and 42.5 for R = 20, about log(n_s/s) per ring; for ell = 1 it is 57.6 and 71.5. For the points of 4.2 themselves (n_s in [64s,128s), ell = 0) the exact minimum was computed for R <= 7 (code_B/ring64.py); it is 9.0, 13.9, 18.3, 23.2, 27.8, 32.2 for R = 2,...,7. Lemma 1(b) was checked on a grid for m <= 512 (code_B/ring_lemma.py); there the best constant is 1, attained at m = 1. The order inside the rings is important: for random or cyclic
order the minimum is negative for large R.
2. By scaling, the rings fit into a disc in the interior of K. So for K = closed disc or closed square the polynomial bound is false with a general continuous h >= 0, although it is true for the Leja sequences of these K. With all points on a finite union of segments it is true for every h
(Theorem 1), and also with all points in a uniformly perfect, uniformly disconnected set (constructor_B3.md); in both cases the constant depends on the set.
3. *What this does not show.* The field of the real problem is h_j = M_j - log|w_j|, with the nodes x_0,...,x_{j-1}, which form a Leja sequence themselves. In the example the nodes x_i,...,x_N avoid the disc of radius c i^{1/2} around x_0, for all i. Theorem 2 says which information about h_j is not sufficient. It says nothing about the growth of Lambda_n.

## 5. Proof of Theorem 3: the bound m^{1/2} log m for all greedy chains

Let kappa = delta/(4m), D_j = closed disc of radius kappa about X_j, F_l = union of D_j, l <= j <= m. Let B be a planar Brownian motion from y, T_l the hitting time of F_l and W(l) the index of the disc that contains B_{T_l}. Then W(l) >= l, T_1 <= ... <= T_m < infinity, and T_l < T_{l+1} only if W(l) = l.
Let p_l = P(W(l) = l), so p_m = 1. Put s_1 = W(1), s_{k+1} = W(s_k+1) as long as s_k < m. Then the path s_1 < s_2 < ... < m consists of the l with W(l) = l, and for l < m the first path index > l is W(l+1). By (G) on the path (from 1 to s_1, if s_1 > 1, and from s_k to s_{k+1}),
    Delta_{1,m}(y) <= ell #(path) + sum_{1<=l<m} ( log|X_{W(l+1)}-X_l| - log|y-X_l| ).                                    (5.1)

*One term.* Fix l < m and let G be the Green function of the complement of F_{l+1}, g(.) the one with pole at infinity. Then E log|B_{T_{l+1}}-X_l| = log|y-X_l| + G(y,X_l) - g(y). By the strong Markov property at the hitting time of D_l, G(y,X_l) <= p_l max{G(w,X_l): |w-X_l| = kappa}. The Green function
of the complement of D_m is explicit:
    G_Omega(w,x) = log( |kappa^2-(w-X_m)conj(x-X_m)| / (kappa|w-x|) ),   Omega = C \ D_m .                                (5.2)
For |w-X_m|, |x-X_m| <= 1+kappa and |w-x| >= kappa it is at most 2 log(1/kappa)+3kappa+2kappa^2 <= 2 lambda, since log(1/kappa) = lambda - log 2 and kappa <= 1/8. So G(y,X_l) <= 2 lambda p_l. Finally |X_{W(l+1)}-X_l| <= |B_{T_{l+1}}-X_l|+kappa and |B_{T_{l+1}}-X_l| >= delta-kappa, so
log|X_{W(l+1)}-X_l| <= log|B_{T_{l+1}}-X_l| + 1/(4m-1). Taking the expectation in (5.1) we get
    Delta_{1,m}(y) <= 1 + ell + (ell + 2 lambda) sum_{l<m} p_l .                                                       (5.3)

*The sum of the p_l.* Let pi_l be the law of B_{T_l} and beta_l its restriction to D_l; beta_l has the mass p_l, and pi_{l+1} = pi_l - beta_l + (sweeping of beta_l onto F_{l+1}). For measures on Omega (mass on D_m does not count) let I(pi) = int int G_Omega dpi dpi. The measure beta_l has a bounded density on the boundary of D_l, so all energies in (5.4) are finite. All sets F_{l+1}, l < m, contain D_m, so the
G_Omega-potentials of beta_l and of the swept measure agree on F_{l+1}, and their difference is G^{beta_l}, the potential of beta_l with respect to the Green function G of the complement of F_{l+1}. Since G^{beta_l} = 0 on F_{l+1} and pi_l - beta_l lives on F_{l+1},
    I(pi_l) - I(pi_{l+1}) = 2 int G^{beta_l} dpi_l - int G^{beta_l} dbeta_l = int G^{beta_l} dbeta_l .                         (5.4)
If x, x' lie in D_l, on its boundary, then G(x,x') is at least the Green function of the disc of radius r = delta-kappa = (4m-1)kappa about X_l, which is >= log( (r^2-kappa^2)/(2 kappa r) ) >= log(2m-1). So the right side of (5.4) is >= p_l^2 log(2m-1). Summing over l < m, with I(pi_m) = 0,
    log(2m-1) sum_{l<m} p_l^2 <= I(pi_1) <= int G_Omega(x,y) dpi_1(x) <= 2 lambda,                                    (5.5)
because G_Omega^{pi_1} <= G_Omega(.,y), and by (5.2) (|x-y| >= delta-kappa >= kappa). By the Cauchy-Schwarz inequality sum_{l<m} p_l <= (2 lambda m/log(2m-1))^{1/2}. With (5.3) this is Theorem 3. QED

**Remarks.** 1. For delta >= m^{-A} the bound is C(A)(1+ell) m^{1/2} log m; the rings give at least c m^{1/2}. So for arbitrary fields in the plane the truth is m^{1/2} up to one logarithm. For the Leja sequences of uniformly perfect sets themselves this is weaker than the known bounds (exp(C log^4 n) for Lambda_n in the paper of the project).
2. (5.1)-(5.5) use a single process, the Brownian motion, for all chains. For chains on a finite union of segments a better process exists (Theorem 1).

## 6. Stages: proof of Proposition 4

**Stage increments.** Let Q be a class of closed sets that is invariant under similarities. H = H(Q,ell) is the supremum, over all Gamma in Q, z in Gamma, r > 0 and all greedy chains with nodes on Gamma, of 0 and the following numbers:
  (A) Delta_{1,m}(z), if |z-X_l| >= r for 1 <= l < m and |z-X_m| < 2r;
  (B) c_m - c_0 - sum_{1<=l<m} log|z-X_l| - log r for chains X_0,...,X_m with |z-X_0| < r, |z-X_l| >= r for 1 <= l < m, |z-X_m| < 2r.
Both numbers are invariant under similarities (c_t is replaced by c_t + t log(factor)).

*Proof of Proposition 4.* Let y in Gamma, d = min_l|y-X_l|, L = |y-X_m|. Let r_1 = d and let t_1 be the last index l with |y-X_l| < 2r_1. By (A) for X_1,...,X_{t_1}, Delta_{1,t_1}(y) <= H. If t_i < m, let r_{i+1} = min_{l>t_i}|y-X_l| >= 2r_i and let t_{i+1} be the last index l with
|y-X_l| < 2r_{i+1}. Since r_i <= |y-X_{t_i}| < 2r_i <= r_{i+1}, (B) for X_{t_i},...,X_{t_{i+1}} gives Delta_{t_i,t_{i+1}}(y) <= H + log(r_{i+1}/|y-X_{t_i}|) <= H + log(r_{i+1}/r_i). The radii at least double and are <= L, so there are at most 1+log_2(L/d) steps; Delta is additive in time. Hence
Delta_{1,m}(y) <= H(1+log_2(L/d)) + log(L/d) <= (H+1)(1+2 log(L/d)). QED

So H < infinity for a class Q implies the polynomial bound for all sequences on sets of the class, with an arbitrary field. The property (S_e) of constructor_B4.md implies H <= C(e)(1+ell) (outline only, not checked, not used). By Theorem 2(b) H = infinity for the class of all sets similar to K_o; otherwise the loss there would be <= C log N.

## 7. The quotient I_tau of Andrievskii and Nazarov (added in version 2; one reader)

For distinct points y_0,...,y_q of the plane and 0 < tau <= 1 let
    I_tau(y_0,...,y_q) = min over 0 = n_0 < n_1 < ... < n_m = q of  tau^{-m} prod_{i=0}^{m-1} prod_{n_i<=j<n_{i+1}} |y_{n_{i+1}}-y_j| / prod_{j=1}^q |y_0-y_j| .
It does not change under similarities.

**7.1 Weights and I_1.** Apply 4.1 to x_k = y_k, N = q. By (4.1) log I_1 = min D(path) - log|y_0-y_q|. So for *every* finite sequence of distinct points there is a continuous h >= 0 with h(y_0) = 0 and
    e^{-h(y_k)}|w_k(y_k)| = max_K e^{-h}|w_k|  (0 <= k <= q),      max_K e^{-h}|w_q| = |y_q-y_0| I_1(y_0,...,y_q) |w_q'(y_0)| ,
for every compact K that contains the points. A large I_1 and a large loss of a weighted Leja sequence at its first point are the same thing.

**7.2 Corollary.** Let y_0,...,y_q, q >= 2, have mutual distances >= Delta, and let |y_j-y_0| <= D for all j. Then log I_tau(y_0,...,y_q) <= C(1+ell)(D/Delta) log(eD/Delta), ell = log(1/tau), C absolute. For arbitrarily large D/Delta there are such points with log I_1 >= c D/Delta. In the continuum K_o of Theorem 2(b) there are such points with log I_1 >= c log^2(D/Delta), for arbitrarily large D/Delta.
*Proof.* Upper bound: we may assume that 2D = 1, so all distances are <= 1 and >= delta = Delta/(2D). Let c_0 = 0 and let c_t be the minimum over 0 = n_0 < ... < n_m = t of m ell + sum_i sum_{n_i<=j<n_{i+1}} log|y_{n_{i+1}}-y_j|. If we append t to a path to s, we see that y_1,...,y_q with these numbers is a greedy chain. Moreover log I_tau = c_q - sum_{1<=j<=q} log|y_0-y_j| and
c_1 = ell+log|y_1-y_0|, so log I_tau = Delta_{1,q}(y_0) + ell + log(|y_1-y_0|/|y_q-y_0|) <= Delta_{1,q}(y_0) + ell + log(1/delta). By packing q <= 9(D/Delta)^2, so lambda = log(8q/delta) <= C log(eD/Delta). In Theorem 3 (2 lambda q/log(2q-1))^{1/2} <= C D/Delta: for q >= (D/Delta)^{1/2} the quotient lambda/log(2q-1) is bounded, and for smaller q
the term is at most (2 lambda q)^{1/2}. Lower bounds: for the points of 4.2 D = R, Delta >= 1/32 and log I_1 >= R-1-log R. For the points of 4.4 D = 2^{-p-1}, Delta >= 4*2^{-3p}, and log I_1 >= c p^2. QED
So for separated points of the plane the Key Lemma fails as badly as possible, up to a logarithm in the exponent. (That it fails was known before in this project: targets/leja-complex, with points on circles of radii 3^k and log I_1 >= c log^2(D/Delta).)

## 8. Literature

Van der Corput points and Leja sequences on the circle: Bialas-Ciez and Calvi (structure of Leja sequences for the disc), Calvi and Phung (Lebesgue constants); formula (4.2) is the known product formula in a form for the exterior of the disc; the proof is given. Potential theory (sweeping, Green functions of non-connected or unbounded domains, planar Brownian motion): Ransford's and Doob's books; only elementary facts are used.
Andrievskii and Nazarov: the question and the quotient I_tau; Pouchol, arXiv:2607.01836, Section 3.1: random reference points on the line. The paper of the project: exp(C log^4 n) for all uniformly perfect sets. Weighted Leja sequences: subexponential growth is known for the weights exp(-|x|^alpha) on the line (Jantsch, Webster, Zhang, arXiv:1606.07093); for general weights the growth was stated as unknown (Narayan, Jakeman, arXiv:1404.5663).
A short search of the hostile auditor (30 December 2026) found no example of the kind of Theorem 2 and no bound like Theorem 3.

## 9. Changes against constructor_B5.md

1. Status lines and ledger: the state of the checks; constructor_B2.md is audited (Fix 3). 2. Section 3: the repairs (1a), (1b), (1c) of constructor_B2.md and the line on bounded faces (Fixes 1, 2); a corrected reason for the example K_delta (Fix 6). 3. Section 4.1: continuity of h; after Theorem 2: the sequences are finite (Fix 4). 4. Section 5: the energies are finite (Fix 5).
5. Left out, because nobody has checked them: Sections 6.2 to 6.4 (quasicircles, nested rings in a reduced model), 7 (remarks on a plan), 8, 10, 11 (texts for the audit and for the sheet). Remark 3 in 4.5 is shorter. 6. New: Section 7.
