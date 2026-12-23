Curated by Paata Ivanisvili

# Blind reconstruction A (target `disc-capacity-2`): sublevel sets of potentials in the disc, logarithmic capacity

Level 1, blind. The only file of the repository that was opened is `blind_statements_A.md` (version 2, 21 December 2026, 22:10 PT). Work started 21 December 2026, 22:22 PT; report finished 21 December 2026, 22:46 PT.

## 0. Verdicts

| Claim | Verdict | Constant obtained | Proof |
|---|---|---|---|
| Theorem 1 | **VALID** | C_0 = log 60 | Section 3 |
| Theorem 2 | **VALID** | k = exp(-(C_0 + 1 + log 2 + 1/e)) | Section 4 |
| Consequence of Theorem 2 (exponent c + eps) | **VALID** | k' depends only on eps and delta_0 | Section 4 |
| Theorem 3(a) | **VALID** | k = exp(-(C_0 + 1/2 + log 2 + 1/e)) | Section 5 |
| Theorem 3(b) | **VALID** | C = e^2 | Section 6 |
| Closing remarks after Theorem 3 (1-c is optimal in Theorem 2; no bound k (cap E)^c) | **VALID** | | Section 6 |

No correction of the statements is needed. One small strengthening came out: in the range c delta >= R_* the factor C/c in Theorem 3(b) can be replaced by the absolute constant 5 (end of Section 6).

**Route.**
1. The mass bound mu(C) <= 1 gives u <= log^+|z| on C, so u <= R on the larger disc |z| < 1+R, and E has distance at least R from its boundary.
2. On that disc u is compared with the equilibrium potential p of (a compact subset of) E. This gives {z in D : p(z) <= -s} in A_{c delta} with s = c Lambda + (1-c) log(1/R) + (R/delta)(Lambda - log(1/R)).
3. The set S = {p <= -s} in C has capacity exactly e^{-s}, but it may stick out of D. A folding lemma (reflection in a circle, component by component) shows that the part of S inside D still has capacity at least e^{-s}/60. This is Theorem 1.
4. Theorems 2 and 3(a) are Theorem 1 with R = (1-c) min{1/2, delta/Lambda} and R = (1-c) R_*/2.
5. For Theorem 3(b), u = -(R/2) (Green function of D with pole 1-R). All its sublevel sets are discs. The Poisson kernel of the point 1-R is at most 2/R, so u is the potential of a positive measure of total mass 1.

## 1. Conventions and imported facts

D_r = {|z| < r}, D = D_1, T = {|z| = 1}, V(K) = log(1/cap K), "area" is planar Lebesgue measure, dm = d theta/(2 pi) on T. All measures are positive, finite, with compact support. u = U_mu - M is upper semicontinuous on C, so each A_t is a Borel set. If t' <= t then A_t is contained in A_{t'}; since c < 1, always E is contained in A_{c delta}, hence

(1.0)  log(1/cap A_{c delta}) <= Lambda.

Imported facts (section numbers refer to T. Ransford, *Potential Theory in the Complex Plane*).

- **(F1) Maximum principle** (Section 2.3). If v is subharmonic on a bounded open set G and limsup_{z -> zeta} v(z) <= 0 for every zeta in the boundary of G, then v <= 0 on G.
- **(F2) Potentials** (Sections 3.1, 3.7). U_nu is subharmonic on C, harmonic off supp nu, and Delta U_nu = 2 pi nu as distributions. In particular, if U_nu is constant on an open set G, then nu(G) = 0.
- **(F3) Frostman's theorem** (Theorem 3.3.4). Let K be compact with cap K > 0 and let nu be its equilibrium measure (a probability measure on K of energy V(K)). Then U_nu >= -V(K) on C, and U_nu = -V(K) on K outside a Borel polar set. A Borel polar set has zero area, because area measure restricted to a compact set of positive area has finite energy. So the equality holds at almost every point of K.
- **(F4) Connected sets** (Theorem 5.3.2(a)). A compact connected set Q of diameter d has cap Q >= d/4. (Take a, b in Q with |a-b| = d. The map z -> |z-a| is 1-Lipschitz and maps Q onto a set containing [0,d]. A 1-Lipschitz map does not increase capacity (Theorem 5.3.1), and cap [0,d] = d/4.)
- **(F5) Topology.** In a compact metric space the connected component of a point is the intersection of all relatively clopen sets that contain the point.

*Where the wording was checked.* The book itself was not accessible to me. (F1), (F2) and (F3) were checked in the open survey E. B. Saff, *Logarithmic potential theory with applications to approximation theory* (arXiv 1010.3760), Theorem 2.5, formula (2.10) and Theorem 1.12, which treat the function -U_nu. The book's Theorems 3.3.4 and 5.3.2 are quoted with these numbers in an open thesis (hdl.handle.net/10138/44698, Theorem 3.9 and the list after Theorem 4.16), and Theorem 5.3.1 is quoted with this number in arXiv 2407.04962, Theorem 2.5. (F1)-(F5) are used only in the form stated here.

## 2. Two lemmas

**Lemma 1 (this is the only place where mu(C) <= 1 is used).** If u = U_mu - M, mu(C) <= 1 and u <= 0 on D, then u(z) <= log^+|z| for all z in C.

*Proof.* Let |z_0| >= 1, 0 < r < 1, eta > 0. On the annulus r < |z| < N put v(z) = u(z) - (1+eta) log(|z|/r). It is subharmonic there. If |zeta| = r then limsup_{z -> zeta} v(z) <= u(zeta) <= 0, since zeta is in D. If N >= 2 is so large that supp mu is in D_{N/2}, then for |zeta| = N we have u(zeta) <= mu(C) log(3N/2) - M <= log(3N/2) + |M|, while (1+eta) log(N/r) >= (1+eta) log N. So limsup v <= 0 also on |z| = N if N is large. By (F1), v(z_0) <= 0 for all large N. Let eta -> 0 and then r -> 1. QED

**Lemma 2 (folding).** Let 1/2 <= r < 1. Let K be a nonempty compact subset of the closed disc cl D_r with finitely many connected components, and let nu be a probability measure on K whose potential p = U_nu is finite and continuous on C. Let s >= log 2 and suppose that p < -s on K. Put S = {z in C : p(z) <= -s}. Then S intersected with cl D_r is compact and

  cap(S intersected with cl D_r) >= e^{-s}/60.

*Proof.*

**(a) Position of S.** S is closed. If z is in S then int log|z-w| dnu(w) <= -s, so some w in K has |z-w| <= e^{-s} <= 1/2. Hence |z| <= r + 1/2 <= 2r on S, and S is compact. Since p is continuous and p < -s on K, K is contained in the interior int S. Again by continuity, p = -s on the boundary of S.

**(b) cap S = e^{-s}.** Since int S is not empty, cap S > 0. Let sigma be the equilibrium measure of S and V = V(S). By (F3), U_sigma >= -V on C with equality at almost every point of S. If z is in int S, the area mean of U_sigma over a small disc centred at z and contained in S equals -V, so U_sigma(z) <= -V by the submean property. Thus U_sigma = -V on int S. By (F2), sigma(int S) = 0, so sigma lives on the boundary of S, where p = -s. Also nu lives on K, which is contained in int S. By Fubini's theorem

  -V = int U_sigma dnu = int U_nu dsigma = int p dsigma = -s.

(Fubini is allowed since the logarithmic kernel is bounded above on compact sets.) So V = s and

(2.1)  sigma is a probability measure on S and U_sigma >= -s on C.

**(c) Every component of S meets K.** Suppose that a component Q of S does not meet K. By (F5) and the compactness of K there is a relatively clopen subset Q' of S that contains Q and does not meet K (finite intersections of relatively clopen sets are relatively clopen). The sets Q' and S \ Q' are disjoint, compact and nonempty (S \ Q' contains K). Let 0 < eta < dist(Q', S \ Q') and N = {z : dist(z, Q') < eta}. Then N is open and bounded, the closure of N meets S only in Q', and the boundary of N, on which dist(z,Q') = eta, does not meet S. So p > -s on the boundary of N. Since p is harmonic on N (N does not meet K) and continuous on the closure, the minimum principle gives p > -s on N. This contradicts p <= -s on Q'.

Each component of K lies in exactly one component of S. So S has finitely many components S_1, ..., S_n. They are compact, connected and pairwise disjoint. Choose kappa_j in S_j intersected with K and put d_j = diam S_j. Since kappa_j is in int S, S_j contains a disc around kappa_j, so d_j > 0.

**(d) The folding map.** For |z| >= r put z* = r^2/conj(z). If |z| >= r and |w| <= r then

(2.2)  |z* - w| <= (r/|z|) |z - w| <= |z - w|,

because |z*-w| = |r^2 - conj(z) w|/|z| and r^2 |z-w|^2 - |r^2 - conj(z) w|^2 = (|z|^2 - r^2)(r^2 - |w|^2) >= 0. Define phi(z) = z for |z| <= r and phi(z) = z* for |z| >= r. This is a continuous map of C into cl D_r. Taking logarithms in (2.2) and integrating against nu gives p(z*) <= p(z) for |z| >= r. Hence phi(S) is contained in S intersected with cl D_r. Put S_j' = phi(S_j). It is a compact connected subset of S intersected with cl D_r. We have phi(kappa_j) = kappa_j, and (2.2) with w = kappa_j gives

(2.3)  |w' - kappa_j| <= d_j for all w' in S_j'.

Moreover

(2.4)  diam S_j' >= d_j/5.

To see this, let z_1, z_2 be in S_j. If both lie in cl D_r, then |phi(z_1) - phi(z_2)| = |z_1 - z_2|. If |z_1|, |z_2| >= r, then |phi(z_1) - phi(z_2)| = r^2 |z_1-z_2|/(|z_1||z_2|) >= |z_1-z_2|/4, because |z| <= 2r on S. If |z_1| <= r <= |z_2|, then by connectedness some zeta in S_j has |zeta| = r, and phi(zeta) = zeta. The two previous cases give |z_1-z_2| <= |z_1-zeta| + |zeta-z_2| <= diam S_j' + 4 diam S_j'. This proves (2.4).

**(e) A measure on phi(S).** Let m_j = sigma(S_j), so that the sum of the m_j is 1. For m_j > 0 let tau_j be the equilibrium measure of S_j'. By (F4) and (2.4), cap S_j' >= d_j/20. Claim: for every z in C and every j with m_j > 0,

(2.5)  int_{S_j} log|z-w| dsigma(w) <= m_j (U_{tau_j}(z) + log 60).

- If |z - kappa_j| >= 2 d_j: for w in S_j we have |z-w| <= |z-kappa_j| + d_j <= (3/2)|z-kappa_j|, and for w' in S_j' we have |z-w'| >= |z-kappa_j| - d_j >= (1/2)|z-kappa_j| by (2.3). So the left side is at most m_j log((3/2)|z-kappa_j|), while U_{tau_j}(z) >= log((1/2)|z-kappa_j|). Hence (2.5) holds even with log 3.
- If |z - kappa_j| < 2 d_j: for w in S_j we have |z-w| < 3 d_j, so the left side is at most m_j log(3 d_j). By (F3), U_{tau_j}(z) >= log cap S_j' >= log(d_j/20). Hence (2.5) holds.

Let tau be the sum of m_j tau_j over all j with m_j > 0. This is a probability measure on phi(S). Summing (2.5) and using (2.1) gives U_tau >= U_sigma - log 60 >= -s - log 60 on C. So the energy of tau is -int U_tau dtau <= s + log 60, that is, cap phi(S) >= e^{-s}/60. Since phi(S) is contained in S intersected with cl D_r, the lemma is proved. QED

*Remark.* The estimate must use the components of S. The map phi alone is a contraction, and for a general set F it can decrease the capacity by much more than a constant factor. (Example: if F is a small disc of radius h inside cl D_r together with its mirror image, the capacity drops from the order h^{1/2} to h.) What helps is that each component of the sublevel set S reaches into cl D_r.

## 3. Proof of Theorem 1, with C_0 = log 60

Let (u, E, delta) be admissible, 0 < c < 1 and 0 < R <= min{1/2, (1-c) delta}. Put

  L = Lambda - log(1/R),  q = c + R/delta.

Then 0 < q <= 1, and the claimed bound is

(3.1)  log(1/cap A_{c delta}) <= log(1/R) + q L + C_0.

**Step 0 (trivial cases).** By (1.0), log(1/cap A_{c delta}) <= Lambda = log(1/R) + L. If L <= 0 or q = 1, then L <= q L and (3.1) holds with C_0 = 0. From now on L > 0 and q < 1.

**Step 1 (a good compact set).** Let 0 < eps < delta be so small that

  q_eps := (R + c delta)/(delta - eps) < 1.

This is possible since q < 1. It implies -delta + eps < -c delta. Choose a compact K_0 in E with log(1/cap K_0) <= Lambda + eps. The set O = {z in D : u(z) < -delta + eps} is open because u is upper semicontinuous, and it contains E. Cover K_0 by finitely many closed discs of positive radius contained in O, and let K be the union of these discs. Then K is compact with finitely many components, K_0 is in K, K is in O, and O is in A_{c delta}. Put Lambda_K = log(1/cap K), so Lambda_K <= Lambda + eps. If Lambda_K <= log(1/R), then log(1/cap A_{c delta}) <= Lambda_K <= log(1/R) and (3.1) holds. So let

  L_K := Lambda_K - log(1/R) > 0.

**Step 2 (the equilibrium potential of K).** Let nu be the equilibrium measure of K and p = U_nu. Claim: p >= -Lambda_K on C, p = -Lambda_K at *every* point of K, and p is continuous on C.

The first statement is (F3). As in part (b) of the proof of Lemma 2, p = -Lambda_K on int K, hence nu(int K) = 0. Let zeta be in K. It lies in a closed disc B contained in K, with centre b and radius beta > 0. If zeta is an interior point of B, there is nothing to prove. If |zeta - b| = beta, let z_t = zeta + t(b - zeta), 0 < t < 1. This point is in int B and has distance t beta = |z_t - zeta| from the complement of int B. So for w outside int B we have |zeta - w| <= |zeta - z_t| + |z_t - w| <= 2|z_t - w|, that is,

  log|z_t - w| >= log|zeta - w| - log 2 for nu-almost all w.

The right side is nu-integrable because p(zeta) >= -Lambda_K > -infinity. For the same reason nu({zeta}) = 0. Also log|z_t - w| is bounded above on K. By dominated convergence p(zeta) = lim_{t -> 0} p(z_t) = -Lambda_K. Finally, p is harmonic off K. At zeta in K, p is continuous because p >= -Lambda_K = p(zeta) everywhere and p is upper semicontinuous.

**Step 3 (comparison on the disc D_{1+R}).** Put g(z) = -p(z) - log(1/R). Claim:

(3.2)  u <= R - ((delta - eps)/L_K) g on D_{1+R}.

Let G = D_{1+R} \ K, a bounded open set, and v = u - R + ((delta-eps)/L_K) g. The function v is subharmonic on G.
- If zeta is in the boundary of K, then g(zeta) = L_K and g is continuous, and u(zeta) < -delta + eps because K is in O. So limsup_{z -> zeta} v(z) <= u(zeta) - R + delta - eps < 0.
- If |zeta| = 1+R, then |zeta - w| >= 1 + R - |w| > R for w in K. So -p(zeta) <= log(1/R), that is, g(zeta) <= 0. By Lemma 1, u(zeta) <= log(1+R) <= R. So limsup_{z -> zeta} v(z) <= 0.

By (F1), v <= 0 on G. On K itself u < -(delta-eps) = -((delta-eps)/L_K) g. This proves (3.2).

**Step 4 (conclusion).** Put s = log(1/R) + q_eps L_K. Since 0 < q_eps < 1 and L_K > 0,

  log 2 <= log(1/R) < s < Lambda_K.

So p = -Lambda_K < -s on K. Let S = {p <= -s}. If z is in S intersected with D, then g(z) >= s - log(1/R) = q_eps L_K, and (3.2) gives

  u(z) <= R - (delta-eps) q_eps = R - (R + c delta) = -c delta.

So S intersected with D is contained in A_{c delta}. Choose r in [1/2, 1) with K in cl D_r. By Lemma 2, A_{c delta} contains a compact set of capacity at least e^{-s}/60. Hence

  log(1/cap A_{c delta}) <= s + log 60 = log(1/R) + q_eps L_K + log 60 <= log(1/R) + q_eps (L + eps) + log 60.

For each small eps, either this holds or log(1/cap A_{c delta}) <= log(1/R) (Step 1). Let eps -> 0. Then q_eps -> q, and (3.1) follows with C_0 = log 60. QED

## 4. Theorem 2 and its consequence

**Case Lambda < 1.** By (1.0), cap A_{c delta} >= e^{-Lambda} > 1/e, while (cap E)^c min{1, delta/Lambda}^{1-c} <= 1. So every k <= 1/e works.

**Case Lambda >= 1.** Put R = (1-c) min{1/2, delta/Lambda}. Then R <= 1/2 and R <= (1-c) delta/Lambda <= (1-c) delta, so Theorem 1 applies. We have

- (R/delta)(Lambda - log(1/R)) <= R Lambda/delta <= 1;
- (1-c) log(1/R) = (1-c) log(1/(1-c)) + (1-c) log max{2, Lambda/delta} <= 1/e + log 2 + (1-c) log max{1, Lambda/delta}.

Hence log(1/cap A_{c delta}) <= c Lambda + (1-c) log max{1, Lambda/delta} + C_0 + 1 + log 2 + 1/e. This is Theorem 2 with k = exp(-(C_0 + 1 + log 2 + 1/e)) < 1/e. QED

**Consequence.** Let delta >= delta_0. The number min{1, delta/Lambda} is at least min{1, delta_0/Lambda}, which is in (0,1], so min{1, delta/Lambda}^{1-c} >= min{1, delta_0/Lambda}. Since k min{1, delta_0/Lambda} e^{eps Lambda} -> infinity as Lambda -> infinity, there is Lambda_0 = Lambda_0(eps, delta_0) such that k min{1, delta_0/Lambda} >= e^{-eps Lambda} for Lambda >= Lambda_0. With k' = e^{-Lambda_0}, Theorem 2 gives cap A_{c delta} >= (cap E)^{c+eps} whenever cap E <= k'. QED

## 5. Theorem 3(a)

Let 0 < delta <= Lambda, R_* = R_*(delta, Lambda) and L_* = Lambda - log(1/R_*) = delta/R_* > 0. Note that cap E = e^{-Lambda} = R_* e^{-L_*}.

**Case L_* <= 1.** Then cap E >= R_*/e. By (1.0), cap A_{c delta} >= cap E = (cap E)^c (cap E)^{1-c} >= e^{-1} (cap E)^c R_*^{1-c}.

**Case L_* > 1.** Then R_* = delta/L_* < delta. Put R = (1-c) R_*/2. So R <= 1/2 and R <= (1-c) delta, and Theorem 1 applies. We have

- (R/delta)(Lambda - log(1/R)) <= (R/delta) L_* = R/R_* <= 1/2, because R <= R_*;
- (1-c) log(1/R) = (1-c) log(1/R_*) + (1-c) log 2 + (1-c) log(1/(1-c)) <= (1-c) log(1/R_*) + log 2 + 1/e.

Hence log(1/cap A_{c delta}) <= c Lambda + (1-c) log(1/R_*) + C_0 + 1/2 + log 2 + 1/e. This is Theorem 3(a) with k = exp(-(C_0 + 1/2 + log 2 + 1/e)). QED

## 6. Theorem 3(b) with C = e^2, and the closing remarks

Let 0 < c < 1 and 0 < delta <= Lambda.

**Case delta >= Lambda/2.** Let mu be the point mass delta/Lambda <= 1 at 0 and M = 0. Then u(z) = (delta/Lambda) log|z| <= 0 on D. Let E = {|z| <= e^{-Lambda}}. Then u <= -delta on E and log(1/cap E) = Lambda. We have A_{c delta} = {|z| <= e^{-c Lambda}}, so cap A_{c delta} = (cap E)^c. Since R_* >= delta/Lambda >= 1/2, cap A_{c delta} <= 2 (cap E)^c R_*^{1-c}, which is less than the claimed bound.

**Case delta < Lambda/2.** For 0 <= a < 1 let R = 1 - a be in (0,1], let P_a(zeta) = (1-a^2)/|zeta-a|^2 be the Poisson kernel on T, and let G_a(z) = log|(1-az)/(z-a)| be the Green function of D with pole a. Put

  mu = (R/2) (unit mass at a) + (1 - (R/2) P_a) dm on T,  M = 0.

*Admissibility.* P_a <= (1+a)/(1-a) <= 2/R, so mu >= 0. The total mass is R/2 + 1 - R/2 = 1. For z in D we have int log|z-zeta| dm(zeta) = 0. Also int log|z-zeta| P_a(zeta) dm(zeta) = log|1-az|, because w -> log|1 - conj(z) w| is harmonic near cl D and equals log|w-z| on T. Therefore

  u = U_mu = (R/2)(log|z-a| - log|1-az|) = -(R/2) G_a <= 0 on D.

*Sublevel sets.* For t > 0, A_t = {z in D : |z-a| <= rho |1-az|} with rho = e^{-2t/R} < 1. The condition z in D can be dropped, because |z-a|^2 - |1-az|^2 = (|z|^2-1)(1-a^2) >= 0 for |z| >= 1. Completing the square shows that A_t is the closed disc with centre a(1-rho^2)/(1-rho^2 a^2) and radius rho (1-a^2)/(1-rho^2 a^2). So with

  rho = e^{-2 delta/R},  kappa = (1-a^2)/(1-rho^2 a^2),  kappa_c = (1-a^2)/(1-rho^{2c} a^2),  E := A_delta,

we have cap E = rho kappa and cap A_{c delta} = rho^c kappa_c.

*Choice of a.* The function a -> rho kappa is continuous on [0,1). At a = 0 it equals e^{-2 delta} > e^{-Lambda}. As a -> 1 it tends to 0, since kappa <= 1 and rho -> 0. So we can fix a in (0,1) with cap E = e^{-Lambda}. Then (u, E, delta) is admissible with log(1/cap E) = Lambda.

*Step 1: R <= 2 R_*.* Let psi(x) = x (Lambda - log(1/x)). It increases on [e^{-Lambda}, 1], and psi(R_*) = delta. Since kappa >= 1 - a^2 = R(1+a) >= R, we get e^{-Lambda} = rho kappa >= rho R, that is, Lambda <= 2 delta/R + log(1/R), that is, psi(R) <= 2 delta. If R > 2 R_*, then e^{-Lambda} < 2 R_* < R <= 1, and psi(R) > psi(2R_*) = 2 R_* (Lambda - log(1/R_*) + log 2) > 2 delta, a contradiction.

*Step 2: kappa <= e^2 R_*.* If 2 delta/R <= 2, then kappa = e^{-Lambda}/rho <= e^2 e^{-Lambda} <= e^2 R_*. If 2 delta/R > 2, then rho < e^{-2}, so kappa <= (1-a^2)/(1-e^{-4}) <= 2R/(1-e^{-4}) <= 4 R_*/(1-e^{-4}) < e^2 R_*.

*Step 3: kappa_c <= kappa/c.* Let y = rho^2 a^2, a number in [0,1). Since a^2 <= a^{2c}, rho^{2c} a^2 <= y^c. By concavity of x -> x^c, y^c <= 1 - c(1-y). So 1 - rho^{2c} a^2 >= 1 - y^c >= c (1-y) = c (1 - rho^2 a^2).

*Conclusion.* cap A_{c delta} = rho^c kappa_c <= (1/c) rho^c kappa = (1/c) (rho kappa)^c kappa^{1-c} <= (1/c) (cap E)^c (e^2 R_*)^{1-c} <= (e^2/c) (cap E)^c R_*^{1-c}. QED

**Closing remarks of the statement.** By (a) and (b), for delta <= Lambda the infimum of cap A_{c delta} lies between k (cap E)^c R_*^{1-c} and (C/c) (cap E)^c R_*^{1-c}. Fix delta and c and let Lambda -> infinity. Since R_* >= delta/Lambda,

  R_* = delta/(Lambda - log(1/R_*)) <= delta/(Lambda - log(Lambda/delta)) <= 2 delta/Lambda as soon as log(Lambda/delta) <= Lambda/2.

So the triples of (b) satisfy cap A_{c delta} <= (2C/c) (cap E)^c (delta/Lambda)^{1-c} with cap E = e^{-Lambda} -> 0. This excludes, for every fixed delta, any bound k (cap E)^c with k > 0, and any bound k (cap E)^c (delta/Lambda)^b with b < 1-c, even if k may depend on c and delta. Both remarks are correct.

**Strengthening for c delta >= R_*.** In this range the factor 1/c in (b) is not needed. If delta >= Lambda/2, this was shown above (constant 2). If delta < Lambda/2, then R <= 2R_* gives 2c delta/R >= c delta/R_* >= 1. So rho^{2c} <= e^{-2} and kappa_c <= 2R/(1-e^{-2}). Together with kappa >= R this gives

  cap A_{c delta} = (cap E)^c kappa^{-c} kappa_c <= (2/(1-e^{-2})) (cap E)^c R^{1-c} <= (4/(1-e^{-2})) (cap E)^c R_*^{1-c} <= 5 (cap E)^c R_*^{1-c}.

For fixed c and delta the condition c delta >= R_* holds as soon as cap E is small enough. So for small cap E the infimum is known up to an *absolute* factor. For c delta < R_* I did not determine the correct dependence on c.

## 7. Special and degenerate cases, role of the hypotheses

- mu = 0, u = -M with M >= delta: A_{c delta} = D, capacity 1. Consistent.
- u = log|z|, E = {|z| <= e^{-delta}}: Lambda = delta, R_* = 1, cap A_{c delta} = (cap E)^c. Theorems 2 and 3(a) hold with equality for k = 1. So the exponent c cannot be lowered, even for delta = Lambda.
- Lambda = 0 (for example E = D): Theorem 1 is in the trivial case of Step 0, and Theorem 2 says cap A_{c delta} >= k, which is true by (1.0).
- c -> 1: all bounds tend to a constant times cap E, as they should, because E is contained in A_{c delta}.
- Large delta: if (1-c) delta >= Lambda + log 3, then A_{c delta} = D. Indeed, let nu be the equilibrium measure of a compact subset K of E with cap K > 0, and Lambda_K = log(1/cap K). For z in D, u(z) - int u dnu = int (log|z-w| - U_nu(w)) dmu(w), and the integrand is at most Lambda_K + log 3 (for |w| < 2 use U_nu >= -Lambda_K, for |w| >= 2 use (|w|+1)/(|w|-1) <= 3). Since int u dnu <= -delta, we get u <= -delta + Lambda_K + log 3 on D, and Lambda_K can be taken arbitrarily close to Lambda. So for large delta Theorem 2 is true but far from sharp. The statements file claims sharpness only for delta <= Lambda.
- The statement is not trivially true: the trivial bound is (1.0), cap A_{c delta} >= cap E, which is much weaker as cap E -> 0.
- The hypothesis mu(C) <= 1 cannot be dropped. Let u = -(delta/log 2) G_a and E = {G_a >= log 2}. Then rho = 1/2 in the notation of Section 6, and Step 3 there gives cap A_{c delta} <= (2/c) cap E for all a in (0,1), while cap E = (1/2)(1-a^2)/(1-a^2/4) -> 0 as a -> 1. So no bound k (cap E)^b with b < 1 holds for these functions. They are the functions of Section 6 multiplied by 2 delta/((1-a) log 2), so their total mass tends to infinity.
- The hypothesis R <= (1-c) delta in Theorem 1 cannot be dropped. If u = -delta, Lambda < log 2, R = 1/2 and delta -> 0, the right side of Theorem 1 tends to -infinity, while the left side is >= 0.

## 8. Numerics (evidence only; folder `code_blind_A/`, one process)

- `check_examples.py`: 42600 parameter triples (c, delta, Lambda) with Lambda from 10^{-3} to 10^5. The formulas of Section 6 agree with quadrature. Largest R/R_* is 2.000, largest kappa/R_* is 4.000, largest c cap A_{c delta}/((cap E)^c R_*^{1-c}) is 1.061, smallest cap A_{c delta}/((cap E)^c R_*^{1-c}) is 1.000. For c delta >= R_* the largest cap A_{c delta}/((cap E)^c R_*^{1-c}) is 4.472 (proved: at most 5).
- `check_folding.py`: 1500 random cases of Lemma 2 with atomic nu. The smallest value of cap(S inside)/e^{-s} is 0.447 (proved: at least 1/60).
- `check_theorem1.py`: 6000 random admissible triples with up to 24 point masses near T. The inequality of Theorem 1 holds in all of them even with C_0 = 0.

## 9. Literature

- The question comes from Section 6.2 of A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic functions*, Math. Scand. 95 (2004), 44-58 (arXiv math/0301217). They ask it for the interval and length, and add: "One can also ask a similar question replacing the unit interval by the unit disk. In this case, probably, one should deal with capacity instead of linear measure."
- **Verdict: no published answer for the disc and capacity was found** (short web search, about ten queries, 21 December 2026, PT). A short search cannot exclude an answer that is hard to find.
- Related, but different: Remez-type inequalities in terms of capacity (V. V. Andrievskii, Complex Variables 2001 and J. Approx. Theory 2002) bound the maximum of a potential from the capacity of one sublevel set. D. S. Lubinsky (Proc. Amer. Math. Soc. 1999) gives upper bounds for capacities of sublevel sets. Propagation of smallness (E. Malinnikova, Proc. Edinb. Math. Soc. 2004, and the earlier work of N. S. Nadirashvili and S. Vessella described there) gives bounds on compact subsets of the domain. In the abstracts and texts I could open, none of them compares the capacities of two sublevel sets up to the boundary.
- The tools used here (growth of potentials outside the disc, comparison with the equilibrium potential, capacity of connected sets) are classical.

## 10. What is and is not proved

Every claim of the statements file is proved above. The black boxes are exactly (F1)-(F5). Not determined: the correct dependence on c in Theorem 3(b) when c delta < R_*, which is not claimed in the statements file.
